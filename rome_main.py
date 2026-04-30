"""
rome_main.py — sequential ROME pipeline orchestrator.

Runs ROME sequentially over hand-picked facts from facts.py. Each edit
modifies c_proj.weight at the target layer cumulatively — there is no
codebook; weight drift accumulates across edits. This is the comparable
counterpart to grace_main.py and memit_main.py.

Output mirrors grace_main.py / evaluate.py style for direct comparison:
  per-fact Efficacy / Generalisation / Specificity, end-of-run summary table.

Usage:
    uv run rome_main.py
"""
import os
import torch
import torch.nn.functional as F
from transformers import AutoModelForCausalLM, AutoTokenizer

from data.facts import FACTS
from rome_edit import (
    compute_k_star,
    optimise_delta,
    apply_edit,
    CONTEXT_TEMPLATES,
)

MODEL_DIR = "./models/gpt2-xl"
DEVICE = "mps" if torch.backends.mps.is_available() else "cpu"
LAYER = 17
COV_PATH = "./artifacts/covariance/c_layer_17.pt"
COV_REG = 1e-4
N_FACTS = 10  # full sweep; lower for quicker run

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


def snapshot(model, tokenizer, prompt, target_old, target_new):
    res = predict(model, tokenizer, prompt)
    old_id = tokenizer.encode(target_old)[0]
    new_id = tokenizer.encode(target_new)[0]
    return {
        "top_token": res["top_token"],
        "top_prob": res["top_prob"],
        "p_old": res["probs"][old_id].item(),
        "p_new": res["probs"][new_id].item(),
    }


def load_inv_covariance(path, device):
    """Load pre-computed C, regularise, invert. Returns C^-1 on `device`."""
    if not os.path.exists(path):
        raise FileNotFoundError(
            f"Missing covariance: {path}. Run compute_covariances.py first."
        )
    C = torch.load(path, map_location=device).float()
    d = C.shape[0]
    C_reg = C + COV_REG * torch.eye(d, device=device)
    try:
        C_inv = torch.inverse(C_reg)
    except RuntimeError:
        print("  (Falling back to CPU for matrix inversion)")
        C_inv = torch.inverse(C_reg.cpu()).to(device)
    return C_inv


def run_edits(model, tokenizer, facts, layer=LAYER, cov_path=COV_PATH):
    """
    Run sequential ROME edits on `model` in place. Returns drift norm
    ||W_post - W_orig|| at the edited layer for the unified harness.
    """
    device = next(model.parameters()).device
    W_orig = model.transformer.h[layer].mlp.c_proj.weight.detach().clone()
    C_inv = load_inv_covariance(cov_path, device)
    for i, f in enumerate(facts):
        print(f"\n[{i}] editing: {f['prompt']!r} -> {f['target_new']!r}")
        k_star = compute_k_star(
            model, tokenizer, f["prompt"], f["subject"], layer, CONTEXT_TEMPLATES
        )
        target, target_init = optimise_delta(
            model, tokenizer, f["prompt"], f["subject"], f["target_new"], layer, CONTEXT_TEMPLATES
        )
        apply_edit(model, layer, k_star, C_inv, target, target_init)
    drift = (model.transformer.h[layer].mlp.c_proj.weight - W_orig).norm().item()
    return drift


def main():
    print(f"Loading GPT-2-XL to {DEVICE}...")
    tokenizer = AutoTokenizer.from_pretrained(MODEL_DIR)
    model = AutoModelForCausalLM.from_pretrained(MODEL_DIR).to(DEVICE)
    model.eval()

    facts = FACTS[:N_FACTS]
    print(f"\nWill edit {len(facts)} fact(s) sequentially at layer {LAYER}")

    # --- Snapshot original weight for cumulative-drift accounting ---
    W_orig = model.transformer.h[LAYER].mlp.c_proj.weight.detach().clone()

    # --- Pre-edit snapshot across all facts ---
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

    # --- Load C^-1 once (independent of edit content) ---
    print(f"\nLoading covariance from {COV_PATH}...")
    C_inv = load_inv_covariance(COV_PATH, DEVICE)
    print(f"  C^-1 shape: {tuple(C_inv.shape)}")

    # --- Sequential edits ---
    print("\n" + "=" * 60)
    print(f"EDITING {len(facts)} FACT(S) SEQUENTIALLY")
    print("=" * 60)
    for i, f in enumerate(facts):
        print(f"\n[{i}] editing: {f['prompt']!r} -> {f['target_new']!r}")
        k_star = compute_k_star(
            model, tokenizer, f["prompt"], f["subject"], LAYER, CONTEXT_TEMPLATES
        )
        target, target_init = optimise_delta(
            model, tokenizer, f["prompt"], f["subject"], f["target_new"], LAYER, CONTEXT_TEMPLATES
        )
        apply_edit(model, LAYER, k_star, C_inv, target, target_init)
        W_now = model.transformer.h[LAYER].mlp.c_proj.weight
        drift = (W_now - W_orig).norm().item()
        print(f"    cumulative weight drift ||W - W_orig||: {drift:.4f}")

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
    final_drift = (model.transformer.h[LAYER].mlp.c_proj.weight - W_orig).norm().item()
    print(
        f"\nEfficacy:        {efficacy_pass}/{len(facts)}\n"
        f"Generalisation:  {gen_pass}/{gen_total}\n"
        f"Specificity:     {spec_pass}/{len(SPECIFICITY_PROBES)}\n"
        f"Final drift:     ||W_post - W_orig|| = {final_drift:.4f}"
    )


if __name__ == "__main__":
    main()
