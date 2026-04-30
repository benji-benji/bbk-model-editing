import os
import torch
import torch.nn.functional as F
from transformers import AutoModelForCausalLM, AutoTokenizer

MODEL_DIR = "./models/gpt2-xl"
DEVICE = "mps" if torch.backends.mps.is_available() else "cpu"

EDIT_LAYERS = [13,14,15,16,17]
L1 = EDIT_LAYERS[-1]

# model dimensions 
D_MODEL = 1600
D_MLP = 6400

N_OPTIM_STEPS = 20
LR = 5e-1
WEIGHT_DECAY_FACTOR = 0.5
KL_FACTOR = 0.0625
CLAMP_NORM_FACTOR = 4

CONTEXT_TEMPLATES = [
    "{}",
    "I have heard it said that {}",
    "The final answer was {}",
    "You might not know this, but {}",
    "Experts have long maintained that {}",
    "Some people believe that {}",
    "According to recent reports, {}",
    "It is widely known that {}",
    "Historically speaking, {}",
    "As a matter of fact, {}",
]

def compute_z_batch(
    model: AutoModelForCausalLM,
    tokenizer: AutoTokenizer,
    facts: dict,
    layer_L1: int,
) -> tuple[torch.Tensor, torch.Tensor]:
    """
        Calculates the optimal hidden state injection (Z) required to make the model
        predict a batch of new facts, while preserving the original subjects' essence.
        
        Step-by-step breakdown:
        1. Batch Construction: Combines the factual prompts 
        ("The Eiffel Tower is located in" etc aka rewriting prompts ) 
        and KL probe prompts (to check if the subject's fundamental nature is intact)
        into a single forward-pass batch.
        2. Index Bookkeeping: Locates the exact position of the last token of the 
        subject in every sequence. This is the precise injection site for the edit.
        3. Baseline Capture: Runs a clean forward pass to record the original hidden 
        states (h_L1) at the injection site before any edits are made.
        4. Setup Optimization: Freezes the entire model. Creates a learnable tensor Z 
        initialized to the baseline h_L1. Only Z will be updated by gradient descent.
        5. Optimization Loop:
        - Intercepts the forward pass at layer_L1 and forcefully overwrites the 
            hidden state at the subject token with Z.
        - Computes NLL Loss: Pushes the rewrite prompts to output the new target facts.
        - Computes KL Loss: Forces the KL probe prompts to maintain their original 
            probability distribution, preventing the subject representations from breaking.
        - Computes Weight Decay: Penalizes Z for drifting too far from the original h_L1.
        - Backpropagates the combined loss to update Z, clamping its norm at the end 
            of the step to prevent catastrophic destabilization of the forward pass.
            
        Returns:
            Z (Tensor): The optimized hidden states that force the new predictions.
            h_L1 (Tensor): The original, unedited hidden states at the injection site.
        """


    device = next(model.parameters()).device
    N = len(facts)
    d_model = model.config.n_embd
        
    # ---- 1. Build batch ----
    # Rewriting prompts — where we measure NLL on target_new:
    rewrite_prompts = [fact["prompt"]for fact in facts]

    # KL probe prompts — where we protect the subject's "essence":
    kl_prompts = [f"{f['subject']} is a" for f in facts]
    all_prompts = rewrite_prompts + kl_prompts 
    if tokenizer.pad_token is None:
        tokenizer.pad_token = tokenizer.eos_token
    toks = tokenizer(all_prompts, return_tensors="pt", padding=True).to(device)

    # ---- 2. Index bookkeeping ----
    # last_subj[i]: position of the LAST subject token in sequence i.
    # Both the rewrite seq i and the KL seq N+i reference facts[i] but have
    # different subject positions — compute both.
    from rome_edit import get_subject_token_range
    
    last_subj = []
    
    for p, f in zip(all_prompts, facts + facts):
        start, end = get_subject_token_range(p, f["subject"], tokenizer) 
        last_subj.append(end-1)
    
    last_subj = torch.tensor(last_subj,device=device)   
    
    # last_real[i]: position of the last non-pad token.
    last_real =toks["attention_mask"].sum(dim=1) - 1 
      
    # Target token id per fact (single-token assumption per Block A).
    target_ids = torch.tensor(
        [tokenizer.encode(f["target_new"])[0] for f in facts], device=device
    )
    
    # ---- 3. UNCORRUPTED PASS Capture h_L1 (pre-edit hidden state at subject position) ----
    # One read-only pass. Store h_L1[i] = hs[i, last_subj[i]] for i in 0..N-1
    # (only rewrite sequences; KL sequences' h_L1 is fetched in-place during optim).
    h_L1 = torch.zeros(N, d_model, device=device)
    
    def capture_hook(module, inp, out):
        hs = out[0] if isinstance(out, tuple) else out
        capture_hook.captured = hs.detach().clone()
        
    handle = model.transformer.h[layer_L1].register_forward_hook(capture_hook) 
    with torch.no_grad():
        model(**toks)
    handle.remove()
    
    captured_hs = capture_hook.captured 
    for i in range(N):
        h_L1[i] = captured_hs[i, last_subj[i]]

    # ---- 4. Initialise Z and freeze model ----
    
    Z = h_L1.clone().detach().requires_grad_(True)    
    
    for p in model.parameters():
        p.requires_grad_(False)
    
    opt = torch.optim.Adam([Z], lr=LR)
    
    #target_init = None ?  do i need, why not 
    kl_distr_init = None 
    
    # ---- 5. Optimisation loop ----
    
    for step in range(N_OPTIM_STEPS):
        opt.zero_grad()
        
        # Write-hook: overwrite hs[i, last_subj[i]] with Z[i] for EVERY sequence
        # (rewrite seqs 0..N-1 use Z[i]; KL seqs N..2N-1 also use Z[i] since they
        # reference the same fact).
        def write_hook(module, inp, out):
            hs = out[0] if isinstance(out, tuple) else out
            hs_new = hs.clone()
            for i in range(N):
                # rewrite sequence i  
                hs_new[i, last_subj[i]] = Z[i].to(hs.dtype)
                # KL sequence N+i, patched with same Z[i]
                hs_new[N + i, last_subj[N + i]] = Z[i].to(hs.dtype)
            if isinstance(out, tuple):
                return (hs_new,) + out[1:]
            return hs_new
        
        handle = model.transformer.h[layer_L1].register_forward_hook(write_hook)
        logits = model(**toks).logits 
        handle.remove()
        
        # ---- NLL on rewrite sequences, at last real token position ----
        rewrite_logits = logits[torch.arange(N, device=device), last_real[:N]]
        log_probs = F.log_softmax(rewrite_logits.float(), dim=1)
        nll = -log_probs[torch.arange(N, device=device), target_ids].mean()
        
        # ---- KL on probe sequences, at last real token position ----
        
        kl_logits = logits[
            torch.arange(N, 2 * N, device=device), last_real[N:]
        ]
        kl_log_probs = F.log_softmax(kl_logits.float(), dim=-1)
        if kl_distr_init is None:
            kl_distr_init = kl_log_probs.detach().clone()
        kl = KL_FACTOR * F.kl_div(
            kl_distr_init, kl_log_probs, log_target=True, reduction="batchmean"
        )
        
        # ---- Weight decay on per-fact (Z - h_L1) ----
        delta_norms = (Z - h_L1).norm(dim=1)
        h_norms_sq = h_L1.norm(dim=-1) ** 2
        wd = WEIGHT_DECAY_FACTOR * (delta_norms / h_norms_sq).mean()
        
        loss = nll + kl + wd
        p_new_mean = torch.exp(-nll).item()
        print(
            f"    Step {step:2d}  loss={loss.item():.4f}  "
            f"nll={nll.item():.4f}  kl={kl.item():.4f}  "
            f"wd={wd.item():.6f}  P(new)avg={p_new_mean:.4f}"
        )
        
        if step < N_OPTIM_STEPS - 1:
            loss.backward()
            opt.step()
            
            # Norm Clamping 
            with torch.no_grad():
                max_norms = CLAMP_NORM_FACTOR * h_L1.norm(dim=-1)
                cur_norms = (Z - h_L1).norm(dim=-1)
                over = cur_norms > max_norms
                if over.any():
                    scale = torch.where(
                        over, max_norms / cur_norms, torch.ones_like(cur_norms)
                    )
                    Z.data = h_L1 + (Z.data - h_L1) * scale.unsqueeze(-1) 

    return Z.detach(), h_L1

        
def compute_keys(
    model: AutoModelForCausalLM,
    tokenizer: AutoTokenizer,
    facts: dict,
    edit_layers: list[int],
    templates:  list[str] | None = None, 
) -> dict[int, torch.Tensor]:
    """
    For each layer l in edit_layers, compute K_l [d_mlp, N]
    where column i is the mean-over-templates MLP input at c_proj
    at the last subject token for facts[i].
    
    """
    from rome_edit import get_subject_token_range
    
    device = next(model.parameters()).device
    N = len(facts)
    d_mlp = model.config.n_inner or 4 * model.config.n_embd 

    templates = templates if templates is not None else CONTEXT_TEMPLATES

    K = {l: torch.zeros(d_mlp, N, device=device) for l in edit_layers}
    
    
    for template in templates: 
        # Build the N wrapped prompts fo this template 
        prompts = [template.format(fact["prompt"]) for fact in facts] 
    
        # Find last-subject-token idx for each wrapped prompt 
        last_subj = []
        for p, fact in zip(prompts, facts):
            _, end = get_subject_token_range(p, fact["subject"], tokenizer)
            last_subj.append(end -1) 
            
        # tokenize as one padded batch of N     
        if tokenizer.pad_token is None:
            tokenizer.pad_token = tokenizer.eos_token
        
        toks = tokenizer(prompts, return_tensors="pt", padding=True).to(device)
        
        captured = {} # {layer: [N, seq, d_mlp]}
        
        def make_hook(layer):
            def hook(module, inp, out):
                # c_proj's input is the post-GELU activation at the MLP intermediate 
               captured[layer] = inp[0].detach() 
            return hook  
        
        handles = [
            model.transformer.h[l].mlp.c_proj.register_forward_hook(make_hook(l))
            for l in edit_layers
        ]
        
        with torch.no_grad():
            model(**toks)
            for h in handles:
                h.remove()
                
        for l in edit_layers:
            for i in range(N):
                K[l][:, i] += captured[l][i, last_subj[i]]
                
    for l in edit_layers:
        K[l] /= len(templates)
        
        
    return K


def residual_distribute(
    Z = torch.tensor, # [N, d_model]
    h_l1 = torch.tensor,
    edit_layers = list[int],
    L1 = int, # length of all layers
) -> dict[int, torch.Tensor]:
    delta = (Z - h_l1).T
    R = {l: delta / (L1 - l +1) for l in edit_layers}
    return R 


def compute_delta_W(
    K_l: torch.Tensor,
    R_l: torch.Tensor,
    C_l: torch.Tensor,
    reg: float = 1e-4,
) -> torch.Tensor:
    """
    MEMIT closed-form batched update
    Returns shape [d_model, d_mlp]
    
    @ is mat mul 
    """
    
    d_mlp = K_l.shape[0]
    A = C_l + K_l @ K_l.T + reg * torch.eye(d_mlp, device=C_l.device, dtype=C_l.dtype)
    
    try: 
        A_inv = torch.inverse(A)
    except RuntimeError: 
        A_inv = torch.inverse(A.cpu()).to(C_l.device)
        
    return R_l @ K_l.T @ A_inv 
    
def apply_update(
    model, 
    layer: int,
    delta_W: torch.Tensor,
) -> None: 
    """
    Add delta_W into c_proj.weight at the given layer (in place).
    GPT-2 Conv1D stores weight as [d_mlp, d_model], so we add delta_W.T.
    """
    W = model.transformer.h[layer].mlp.c_proj.weight 
    if delta_W.shape == W.shape:
        W.data += delta_W.to(W.dtype).to(W.device)
    elif delta_W.T.shape == W.shape:
        W.data += delta_W.T.to(W.dtype).to(W.device)
    else:
        raise ValueError(
            f"Shape mismatch: delta_W {tuple(delta_W.shape)} vs W {tuple(W.shape)}"
        )
    
    
def memit_edit(
    model: AutoModelForCausalLM,
    tokenizer: AutoTokenizer,
    facts: list[dict],
    edit_layers: list[int],
    covariance_dir: str,
) -> None:
    """
    Full MEMIT pipeline. Modifies `model` in place.

    Pipeline:
      1. Compute residual targets Z at the last editing layer (Block B).
      2. Collect keys K_l at every editing layer (Block C).
      3. Split (Z - h_L1) across layers into per-layer targets R_l (Block D).
      4. For each layer l: load cached C_l, compute ΔW_l, apply (Block F).
    
    """
    import os 
    
    L1 = edit_layers[-1]
    
    # Block B 
    print("Computing Z (batched z-optimisation)...")
    Z, h_L1 = compute_z_batch(model, tokenizer, facts, layer_L1=L1)
    
    # Block C 
    print("Computing keys at each editing layer...")
    K = compute_keys(model, tokenizer, facts, edit_layers=edit_layers)
    
    # Block D 
    print("Distributing residual across layers...")
    R = residual_distribute(Z, h_L1, edit_layers, L1=L1)
    
    # Block F - per-layer update 
    for l in edit_layers:
        cov_path = os.path.join(covariance_dir, f"c_layer_{l}.pt")
        C_l = torch.load(cov_path, weights_only=False).to(Z.device).float()
        dW = compute_delta_W(K[l], R[l], C_l)
        apply_update(model, l, dW)
        print(f" layer {l}: ||ΔW||={dW.norm().item():.4f}")
        