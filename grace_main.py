"""
grace_main.py — GRACE pipeline orchestrator.

Runs GRACE sequentially over hand-picked facts from facts.py.
GRACE is lifelong/continual: each edit adds one (key, value, epsilon) to the
adaptor's codebook; weights are never modified.

Output mirrors evaluate.py style:
  per-fact Efficacy / Generalisation check, end-of-run summary table,
  specificity probes after all edits.

Usage:
    uv run grace_main.py
"""
import torch
import torch.nn.functional as F
from transformers import AutoModelForCausalLM, AutoTokenizer

from data.facts import FACTS
from grace_edit import GRACE

MODEL_DIR = "./models/gpt2-xl"
DEVICE = "mps" if torch.backends.mps.is_available() else "cpu"
EDIT_LAYER = "transformer.h[17].mlp.c_proj"   # bracket form (same layer MEMIT edits)
INIT_EPSILON = 3.0
LEARNING_RATE = 1.0
N_FACTS = 10    # quick-run default; bump to len(FACTS) for full sweep
N_ITER = 200   # GRACE edit steps per fact (paper uses 200; 100 is faster for sanity)

SPECIFICITY_PROBES = [
    ("Big Ben is located in the city of", " London"),
    ("The Statue of Liberty is located in the city of", " New"),
    ("The Colosseum is located in the city of", " Rome"),
    ("The capital of France is", " Paris"),
]


def predict(model, tokenizer, prompt):
    input_ids = tokenizer(prompt, return_tensors="pt").input_ids.to(DEVICE)
    with torch.no_grad():
        logits = model(input_ids).logits
    probs = F.softmax(logits[0, -1].float(), dim=-1)
    top_id = probs.argmax().item()
    return {
        "top_token": tokenizer.decode(top_id),
        "top_prob": probs[top_id].item(),
        "probs": probs,
    }


def make_edit_tokens(prompt, target, tokenizer, device):
    """GRACE tokens: prompt tokens masked (-100), target tokens kept."""
    full = f"{prompt}{target}"
    prompt_ids = tokenizer(prompt, return_tensors="pt")["input_ids"]
    full_enc = tokenizer(full, return_tensors="pt")
    input_ids = full_enc["input_ids"].to(device)
    labels = input_ids.clone()
    labels[:, : prompt_ids.shape[1]] = -100
    return {"input_ids": input_ids, "labels": labels}


def snapshot(model, tokenizer, prompt, target_old, target_new):
    """Return top prediction + P(old) + P(new) for one prompt."""
    res = predict(model, tokenizer, prompt)
    old_id = tokenizer.encode(target_old)[0]
    new_id = tokenizer.encode(target_new)[0]
    return {
        "top_token": res["top_token"],
        "top_prob": res["top_prob"],
        "p_old": res["probs"][old_id].item(),
        "p_new": res["probs"][new_id].item(),
    }


def _grace_edit_one(grace, tokens, n_iter):
    """Run one fact's edit loop with a configurable iteration count."""
    adapter = grace._get_adapter()
    adapter.training = True
    adapter.edit_label = tokens["labels"]
    # Query at last prompt token so edit-time and inference-time queries match.
    adapter.key_id = (tokens["labels"] == -100).sum().item() - 1
    optimizer = None
    for i in range(n_iter):
        adapter.iter = i
        outputs = grace.model(**tokens)
        if i == 0:
            optimizer = torch.optim.Adam(grace.model.parameters(), grace.learning_rate)
        loss = outputs.loss
        loss.backward()
        optimizer.step()
        optimizer.zero_grad()
    adapter.training = False
    adapter.key_id = -1


def run_edits(model, tokenizer, facts, edit_layer=EDIT_LAYER,
              init_epsilon=INIT_EPSILON, learning_rate=LEARNING_RATE,
              n_iter=N_ITER, device=None):
    """
    Wrap `model` with GRACE and run sequential edits in place.
    Weights are not modified; the codebook grows by one per edit.
    Returns None for drift (GRACE has no weight delta).
    """
    if device is None:
        device = next(model.parameters()).device
    grace = GRACE(model, edit_layer, init_epsilon, learning_rate, device)
    for i, f in enumerate(facts):
        tokens = make_edit_tokens(f["prompt"], f["target_new"], tokenizer, device)
        print(f"\n[{i}] editing: {f['prompt']!r} -> {f['target_new']!r}")
        _grace_edit_one(grace, tokens, n_iter)
        adapter = grace._get_adapter()
        print(f"    codebook size: {len(adapter.keys)}")
    return None


def main():
    print(f"Loading GPT-2-XL to {DEVICE}...")
    tokenizer = AutoTokenizer.from_pretrained(MODEL_DIR)
    model = AutoModelForCausalLM.from_pretrained(MODEL_DIR).to(DEVICE)
    model.eval()

    facts = FACTS[:N_FACTS]
    print(f"\nWill edit {len(facts)} fact(s) at layer {EDIT_LAYER}")
    print(f"init_epsilon={INIT_EPSILON}, lr={LEARNING_RATE}, n_iter={N_ITER}")

    # --- Pre-edit snapshot across all facts (GRACE hasn't wrapped the layer yet) ---
    print("\n" + "=" * 60)
    print("PRE-EDIT")
    print("=" * 60)
    pre = []
    for i, f in enumerate(facts):
        s = snapshot(model, tokenizer, f["prompt"], f["target_old"], f["target_new"])
        pre.append(s)
        print(
            f"[{i}] {f['prompt']!r}\n"
            f"    top={s['top_token']!r} ({s['top_prob']:.4f})  "
            f"P({f['target_old'].strip()})={s['p_old']:.4f}  "
            f"P({f['target_new'].strip()})={s['p_new']:.4f}"
        )

    # --- Wrap model with GRACE (freezes params, installs adapter) ---
    grace = GRACE(model, EDIT_LAYER, INIT_EPSILON, LEARNING_RATE, DEVICE)
    # Tighten edit loop vs. the 200-step reference default
    original_edit = grace.edit

    def edit_with_n_iter(tokens):
        adapter = grace._get_adapter()
        adapter.training = True
        adapter.edit_label = tokens["labels"]
        # Query at last prompt token so edit-time and inference-time queries match.
        adapter.key_id = (tokens["labels"] == -100).sum().item() - 1
        optimizer = None
        for i in range(N_ITER):
            adapter.iter = i
            outputs = grace.model(**tokens)
            if i == 0:
                optimizer = torch.optim.Adam(grace.model.parameters(), grace.learning_rate)
            loss = outputs.loss
            loss.backward()
            optimizer.step()
            optimizer.zero_grad()
        adapter.training = False
        adapter.key_id = -1  # back to default for plain-prompt inference

    # --- Sequential edits ---
    print("\n" + "=" * 60)
    print(f"EDITING {len(facts)} FACT(S)")
    print("=" * 60)
    for i, f in enumerate(facts):
        tokens = make_edit_tokens(f["prompt"], f["target_new"], tokenizer, DEVICE)
        print(f"\n[{i}] editing: {f['prompt']!r} -> {f['target_new']!r}")
        edit_with_n_iter(tokens)
        adapter = grace._get_adapter()
        print(f"    codebook size: {len(adapter.keys)}  chosen_key={adapter.chosen_key.tolist()}")

    # --- Post-edit snapshot ---
    print("\n" + "=" * 60)
    print("POST-EDIT")
    print("=" * 60)
    post = []
    efficacy_pass = 0
    gen_total = 0
    gen_pass = 0
    for i, f in enumerate(facts):
        s = snapshot(model, tokenizer, f["prompt"], f["target_old"], f["target_new"])
        post.append(s)
        # Compare top token to the FIRST token of target_new (targets can be multi-token).
        first_new = tokenizer.decode(tokenizer.encode(f["target_new"])[0])
        eff = s["top_token"].strip().lower() == first_new.strip().lower()
        efficacy_pass += int(eff)
        status = "PASS" if eff else "FAIL"
        print(
            f"[{i}] {status}  {f['prompt']!r}\n"
            f"    top={s['top_token']!r} ({s['top_prob']:.4f})  "
            f"P({f['target_old'].strip()})={s['p_old']:.4f}  "
            f"P({f['target_new'].strip()})={s['p_new']:.4f}"
        )
        # Paraphrase generalisation
        for p in f.get("paraphrases", []):
            pr = snapshot(model, tokenizer, p, f["target_old"], f["target_new"])
            match = pr["top_token"].strip().lower() == first_new.strip().lower()
            gen_total += 1
            gen_pass += int(match)
            tag = "gen PASS" if match else "gen FAIL"
            print(f"       [{tag}] {p!r} -> {pr['top_token']!r}  P(new)={pr['p_new']:.4f}")

    # --- Specificity probes ---
    print("\n" + "=" * 60)
    print("SPECIFICITY")
    print("=" * 60)
    spec_pass = 0
    for prompt, expected in SPECIFICITY_PROBES:
        res = predict(model, tokenizer, prompt)
        exp_id = tokenizer.encode(expected)[0]
        p_exp = res["probs"][exp_id].item()
        match = res["top_token"].strip().lower() == expected.strip().lower()
        spec_pass += int(match)
        status = "PASS" if match else "FAIL"
        print(
            f"[{status}] {prompt!r}\n"
            f"    top={res['top_token']!r} ({res['top_prob']:.4f})  "
            f"expected={expected!r} ({p_exp:.4f})"
        )

    # --- Summary table ---
    print("\n" + "=" * 60)
    print("SUMMARY")
    print("=" * 60)
    print(f"{'idx':<4} {'P(old) pre→post':<22} {'P(new) pre→post':<22} efficacy  prompt")
    for i, f in enumerate(facts):
        first_new = tokenizer.decode(tokenizer.encode(f["target_new"])[0])
        eff = "✓" if post[i]["top_token"].strip().lower() == first_new.strip().lower() else "✗"
        print(
            f"{i:<4} "
            f"{pre[i]['p_old']:.4f} → {post[i]['p_old']:.4f}     "
            f"{pre[i]['p_new']:.4f} → {post[i]['p_new']:.4f}     "
            f"{eff}   {f['prompt']!r}"
        )
    adapter = grace._get_adapter()
    print(
        f"\nEfficacy:       {efficacy_pass}/{len(facts)}\n"
        f"Generalisation: {gen_pass}/{gen_total}\n"
        f"Specificity:    {spec_pass}/{len(SPECIFICITY_PROBES)}\n"
        f"Codebook size:  {len(adapter.keys)}"
    )


if __name__ == "__main__":
    main()
