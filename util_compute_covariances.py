import os
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

MODEL_DIR = "./models/gpt2-xl"
DEVICE = "mps" if torch.backends.mps.is_available() else "cpu"

EDIT_LAYERS = [13,14,15,16,17]
N_SAMPLES = 1000
OUT_DIR = "./artifacts/covariance"

def accumulate_outer(K: torch.Tensor) -> torch.Tensor:
    """K [d, T] -> K @ K.T [d, d]. One-line helper, testable."""
    return K @ K.T

def compute_and_save_covariances(
    model: AutoModelForCausalLM,
    tok: AutoTokenizer,
    n_samples: int,
    layers: list[int],
    out_dir: str,
) -> None: 
    """
    Pseudocode:
      1. Initialise C[l] = zeros(d_mlp, d_mlp) for each l in layers.
      2. For i in range(n_samples):
           a. Generate random text: start from EOS, sample ~20 tokens.
           b. Hook c_proj on every layer in `layers` to capture inp[0][0]
              — shape [seq_len, d_mlp] per layer.
           c. Run a forward pass on the generated text.
           d. For each layer l, accumulate:
                K_l = captured[l].T  # [d_mlp, seq_len]
                C[l] += accumulate_outer(K_l)
              total_tokens += seq_len.
      3. Divide each C[l] by total_tokens.
      4. Save each C[l].cpu() to out_dir/c_layer_{l}.pt (create out_dir if missing).
    """
    d = model.config.n_inner or 4 * model.config.n_embd # 6400 for GPT-2-XL
    C = {l: torch.zeros(d, d, device=DEVICE, dtype=torch.float32)for l in layers}
    os.makedirs(out_dir, exist_ok=True)
    total_tokens=0
    
    for i in range(n_samples):
        start_ids =tok(tok.eos_token,return_tensors="pt").input_ids.to(DEVICE)
        with torch.no_grad():
            gen_ids = model.generate(
                start_ids,
                max_new_tokens=20,
                do_sample=True,
                temperature=1.0,
                pad_token_id=tok.eos_token_id,
            )
        captured ={}
        
        def make_hook(layer):
            def hook(module, inp, out):
                captured[layer] = inp[0][0].detach().float() # [seq_len, d_mlp]
            return hook
        
        handles = [
            model.transformer.h[l].mlp.c_proj.register_forward_hook(make_hook(l))
            for l in layers
        ]
        with torch.no_grad():
            model(gen_ids)
        for h in handles:
            h.remove()
                
        for l in layers: 
            K = captured[l].T 
            C[l] += accumulate_outer(K)
        total_tokens += captured[layers[0]].shape[0]
        
        if (i + 1) % 100 == 0:
            print(f"  {i + 1}/{n_samples} samples, {total_tokens} tokens")
            
    for l in layers:
        C[l] /= total_tokens
        path = os.path.join(out_dir, f"c_layer_{l}.pt")
        torch.save(C[l].cpu(), path)
        print(f"  saved {path}  shape={tuple(C[l].shape)}  norm={C[l].norm():.2f}")
        
if __name__ == "__main__":
    tokenizer = AutoTokenizer.from_pretrained(MODEL_DIR)
    model = AutoModelForCausalLM.from_pretrained(MODEL_DIR).to(DEVICE)
    model.eval()
    compute_and_save_covariances(
    model, tokenizer, n_samples=N_SAMPLES, layers=EDIT_LAYERS, out_dir=OUT_DIR
    )
