"""
run_unified.py — single harness comparing ROME / MEMIT / GRACE on the same
facts and the same evaluator.

For each method:
  1. Load a fresh GPT-2-XL.
  2. Time the edit phase.
  3. Score the post-edit model with eval_unified.evaluate.

Writes one combined markdown report:
  artifacts/EXP-008-unified-harness/results.md

Usage:
    uv run run_unified.py                 # all three methods
    uv run run_unified.py rome grace      # subset
"""
import os
import sys
import time
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

from data.facts import FACTS
from eval_unified import evaluate

MODEL_DIR = "./models/gpt2-xl"
DEVICE = "mps" if torch.backends.mps.is_available() else "cpu"
OUT_DIR = "./artifacts/EXP-008-unified-harness"
OUT_FILE = os.path.join(OUT_DIR, "results.md")


def _fresh_model():
    print(f"Loading GPT-2-XL to {DEVICE}...")
    tokenizer = AutoTokenizer.from_pretrained(MODEL_DIR)
    model = AutoModelForCausalLM.from_pretrained(MODEL_DIR).to(DEVICE)
    model.eval()
    return model, tokenizer


def run_rome():
    from rome_main import run_edits
    model, tokenizer = _fresh_model()
    t0 = time.perf_counter()
    drift = run_edits(model, tokenizer, FACTS)
    runtime = time.perf_counter() - t0
    result = evaluate(model, tokenizer, FACTS, tag="rome", drift_norm=drift)
    result["runtime_s"] = runtime
    return result


def run_memit():
    from memit_main import run_edits
    model, tokenizer = _fresh_model()
    t0 = time.perf_counter()
    drift = run_edits(model, tokenizer, FACTS)
    runtime = time.perf_counter() - t0
    result = evaluate(model, tokenizer, FACTS, tag="memit", drift_norm=drift)
    result["runtime_s"] = runtime
    return result


def run_grace():
    from grace_main import run_edits
    model, tokenizer = _fresh_model()
    t0 = time.perf_counter()
    drift = run_edits(model, tokenizer, FACTS)
    runtime = time.perf_counter() - t0
    result = evaluate(model, tokenizer, FACTS, tag="grace", drift_norm=drift)
    result["runtime_s"] = runtime
    return result


METHODS = {
    "rome": run_rome,
    "memit": run_memit,
    "grace": run_grace,
}


def write_report(results, path):
    """Write one markdown report with summary table + per-method details."""
    n_facts = results[0]["n_facts"]
    spec_total = results[0]["specificity_total"]
    gen_total = results[0]["generalisation_total"]

    lines = []
    lines.append("# EXP-008 — Unified harness comparison\n")
    lines.append(
        f"Same edit set ({n_facts} facts), same evaluator (first-token match), "
        f"same {spec_total}-probe held-out specificity set.\n"
    )
    lines.append("## Summary\n")
    lines.append("| method | efficacy | generalisation | specificity | mean log P(new) | drift ||ΔW|| | runtime (s) |")
    lines.append("|---|---|---|---|---|---|---|")
    for r in results:
        drift_s = f"{r['drift_norm']:.4f}" if r["drift_norm"] is not None else "—"
        lines.append(
            f"| {r['tag']} "
            f"| {r['efficacy_n']}/{n_facts} "
            f"| {r['generalisation_n']}/{gen_total} "
            f"| {r['specificity_n']}/{spec_total} "
            f"| {r['mean_log_p_new']:.4f} "
            f"| {drift_s} "
            f"| {r['runtime_s']:.1f} |"
        )
    lines.append("")

    # Per-method per-fact detail
    for r in results:
        lines.append(f"## {r['tag']} — per-fact efficacy\n")
        lines.append("| idx | prompt | top | P(old₁) | P(new₁) | match |")
        lines.append("|---|---|---|---|---|---|")
        for i, e in enumerate(r["efficacy"]):
            mark = "✓" if e["match"] else "✗"
            lines.append(
                f"| {i} | `{e['prompt']}` | `{e['top_token']}` "
                f"| {e['p_old']:.4f} | {e['p_new']:.4f} | {mark} |"
            )
        lines.append("")

        lines.append(f"## {r['tag']} — specificity\n")
        lines.append("| probe | gold | top | P(gold) | match |")
        lines.append("|---|---|---|---|---|")
        for s in r["specificity"]:
            mark = "✓" if s["match"] else "✗"
            lines.append(
                f"| `{s['probe']}` | `{s['gold']}` | `{s['top_token']}` "
                f"| {s['p_gold']:.4f} | {mark} |"
            )
        lines.append("")

    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        f.write("\n".join(lines))
    print(f"\nWrote {path}")


def main():
    selected = sys.argv[1:] or list(METHODS.keys())
    unknown = [m for m in selected if m not in METHODS]
    if unknown:
        sys.exit(f"Unknown method(s): {unknown}. Choose from: {list(METHODS.keys())}")

    results = []
    for name in selected:
        print(f"\n{'#' * 60}\n# Running {name.upper()}\n{'#' * 60}")
        result = METHODS[name]()
        results.append(result)

    write_report(results, OUT_FILE)


if __name__ == "__main__":
    main()
