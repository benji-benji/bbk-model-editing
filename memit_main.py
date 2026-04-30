
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

from data.facts import FACTS
from memit_edit import memit_edit, EDIT_LAYERS
from eval_unified import evaluate

MODEL_DIR = "./models/gpt2-xl"
COV_DIR = "./artifacts/covariance"  # or wherever you ended up saving
DEVICE = "mps" if torch.backends.mps.is_available() else "cpu"


def run_edits(model, tokenizer, facts, edit_layers=None, cov_dir=COV_DIR):
    """
    Run MEMIT batched edit on `model` in place. Returns drift norm
    sum_l ||ΔW_l|| at the highest edit layer for the unified harness.
    """
    if edit_layers is None:
        edit_layers = EDIT_LAYERS
    L_top = max(edit_layers)
    W_orig = model.transformer.h[L_top].mlp.c_proj.weight.detach().clone()
    memit_edit(model, tokenizer, facts, edit_layers, cov_dir)
    drift = (model.transformer.h[L_top].mlp.c_proj.weight - W_orig).norm().item()
    return drift


def main():
    print(f"Loading GPT-2-XL to {DEVICE}...")
    tokenizer = AutoTokenizer.from_pretrained(MODEL_DIR)
    model = AutoModelForCausalLM.from_pretrained(MODEL_DIR).to(DEVICE)
    model.eval()

    # Pre-edit snapshot
    print("\n--- Pre-edit evaluation ---")
    pre = evaluate(model, tokenizer, FACTS, tag="pre")

    # Run MEMIT
    print(f"\n--- Running MEMIT on {len(FACTS)} facts, layers {EDIT_LAYERS} ---")
    memit_edit(model, tokenizer, FACTS, EDIT_LAYERS, COV_DIR)

    # Post-edit snapshot
    print("\n--- Post-edit evaluation ---")
    post = evaluate(model, tokenizer, FACTS, tag="post")

    # Diff summary
    print("\n--- Summary ---")
    print(f"{'idx':<4} {'P(old) pre→post':<22} {'P(new) pre→post':<22} efficacy")
    for i, f in enumerate(FACTS):
        eff = "✓" if post["top_token"][i].strip() == f["target_new"].strip() else "✗"
        print(
            f"{i:<4} "
            f"{pre['p_old'][i]:.4f} → {post['p_old'][i]:.4f}   "
            f"{pre['p_new'][i]:.4f} → {post['p_new'][i]:.4f}   "
            f"{eff}  {f['prompt']!r}"
        )


if __name__ == "__main__":
    main()
