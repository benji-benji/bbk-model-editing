"""
make_figures.py — produce two thesis-ready figures from EXP-008 artifacts.

  Fig 1: bar chart, three groups (Efficacy / Generalisation / Specificity),
         three coloured bars per group (ROME / MEMIT / GRACE).
  Fig 2: line chart, single line, 10 points — cumulative ROME-sequential
         weight drift across the 10 edits.

Inputs (parsed, not modified):
  artifacts/EXP-008-unified-harness/results.md
      → summary table for Fig 1
  artifacts/EXP-008-unified-harness/exp-008-full_output.md
      → "cumulative weight drift" lines for Fig 2

Outputs:
  artifacts/EXP-008-unified-harness/fig_comparison.png
  artifacts/EXP-008-unified-harness/fig_drift.png

Usage:
    uv run make_figures.py
"""
import re
import sys
from pathlib import Path

import matplotlib.pyplot as plt

REPO = Path(__file__).resolve().parent
EXP_DIR = REPO / "artifacts/EXP-008-unified-harness"
RESULTS_PATH = EXP_DIR / "results.md"
FULL_LOG_PATH = EXP_DIR / "exp-008-full_output.md"

METHOD_ORDER = ["rome", "memit", "grace"]
METHOD_COLORS = {
    "rome": "#1F77B4",   # blue
    "memit": "#2CA02C",  # green
    "grace": "#D62728",  # red
}


def _parse_frac(s):
    n, d = s.split("/")
    return int(n) / int(d)


def parse_results_md(path):
    """Pull {method: {efficacy, gen, spec}} fractions from the summary table."""
    text = path.read_text()
    rows = {}
    for line in text.splitlines():
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.split("|")]
        cells = [c for c in cells if c != ""]
        if not cells:
            continue
        method = cells[0]
        if method not in METHOD_ORDER:
            continue
        if len(cells) < 4:
            continue
        rows[method] = {
            "efficacy": _parse_frac(cells[1]),
            "generalisation": _parse_frac(cells[2]),
            "specificity": _parse_frac(cells[3]),
        }
    missing = [m for m in METHOD_ORDER if m not in rows]
    if missing:
        sys.exit(f"results.md missing methods: {missing}")
    return rows


def parse_drift_trajectory(path):
    """Parse the 10 'cumulative weight drift' lines from the ROME section."""
    pattern = re.compile(r"cumulative weight drift.*?:\s*([\d.]+)")
    drifts = []
    for line in path.read_text().splitlines():
        m = pattern.search(line)
        if m:
            drifts.append(float(m.group(1)))
    return drifts


def make_bar_chart(rows, out_path):
    metrics = ["Efficacy", "Generalisation", "Specificity"]
    metric_keys = ["efficacy", "generalisation", "specificity"]
    n_methods = len(METHOD_ORDER)
    width = 0.25
    x = list(range(len(metrics)))

    fig, ax = plt.subplots(figsize=(8, 5))
    for i, method in enumerate(METHOD_ORDER):
        values = [rows[method][k] for k in metric_keys]
        offset = (i - (n_methods - 1) / 2) * width
        positions = [xi + offset for xi in x]
        bars = ax.bar(
            positions, values, width,
            label=method.upper(), color=METHOD_COLORS[method],
        )
        for bar, v in zip(bars, values):
            ax.text(
                bar.get_x() + bar.get_width() / 2, v + 0.02,
                f"{v:.2f}", ha="center", va="bottom", fontsize=8,
            )

    ax.set_xticks(x)
    ax.set_xticklabels(metrics)
    ax.set_ylabel("Pass rate")
    ax.set_ylim(0, 1.1)
    ax.set_title("ROME / MEMIT / GRACE — 10-fact edit comparison (GPT-2-XL)")
    ax.legend(loc="upper right")
    ax.grid(axis="y", alpha=0.3)
    fig.tight_layout()
    fig.savefig(out_path, dpi=150)
    plt.close(fig)
    print(f"Wrote {out_path.relative_to(REPO)}")


def make_drift_chart(drifts, out_path):
    if not drifts:
        sys.exit("No drift values found in EXP-008 full output")
    if len(drifts) != 10:
        print(f"Note: parsed {len(drifts)} drift points (expected 10)")

    fig, ax = plt.subplots(figsize=(8, 5))
    xs = list(range(1, len(drifts) + 1))
    ax.plot(xs, drifts, marker="o", color=METHOD_COLORS["rome"], linewidth=2)
    for x, y in zip(xs, drifts):
        ax.text(x, y + max(drifts) * 0.02, f"{y:.1f}", ha="center", va="bottom", fontsize=8)
    ax.set_xlabel("Sequential edit number")
    ax.set_ylabel(r"$\|W_{\text{post}} - W_{\text{orig}}\|_F$")
    ax.set_title("ROME-sequential — cumulative weight drift across 10 edits")
    ax.set_xticks(xs)
    ax.grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig(out_path, dpi=150)
    plt.close(fig)
    print(f"Wrote {out_path.relative_to(REPO)}")


def main():
    if not RESULTS_PATH.exists():
        sys.exit(f"Missing input: {RESULTS_PATH}")
    if not FULL_LOG_PATH.exists():
        sys.exit(f"Missing input: {FULL_LOG_PATH}")
    EXP_DIR.mkdir(parents=True, exist_ok=True)

    rows = parse_results_md(RESULTS_PATH)
    drifts = parse_drift_trajectory(FULL_LOG_PATH)

    make_bar_chart(rows, EXP_DIR / "fig_comparison.png")
    make_drift_chart(drifts, EXP_DIR / "fig_drift.png")


if __name__ == "__main__":
    main()
