# bbk-model-editing

MSc final-project codebase, Birkbeck University of London, 2026.

Author: Ben Bethell · MSc Data Science, Birkbeck · Supervisor: Dr Taolue Chen

An implementation of three model editing methods on GPT-2-XL:

---

## Every Time 

```bash
source .venv/bin/activate
```

If you've pulled new changes:

```bash
uv sync
```

---

## Setup Project (First Time Only)

```bash
uv init
uv venv
source .venv/bin/activate
uv add transformers torch
```

## Download Model (First Time Only)

run util_download_model.py to download GPTXL and save it locally in /models
add /models to .gitignore

---

## Project Structure



## Structure

.
├── data/
│   └── facts.py                  # 10-fact edit set + paraphrases
├── eval_unified.py               # shared evaluator (efficacy / generalisation / specificity)
├── eval_run_unified.py           # entry point: run all three methods, save results
├── rome_edit.py                  # ROME single-fact rank-1 update
├── rome_main.py                  # ROME orchestrator (sequential)
├── rome_causal_trace.py          # ROME causal-tracing diagnostic
├── memit_edit.py                 # MEMIT batch z-optimisation + multi-layer update
├── memit_main.py                 # MEMIT orchestrator (batched)
├── grace_edit.py                 # GRACE codebook adaptor
├── grace_main.py                 # GRACE orchestrator (sequential)
├── util_download_model.py        # fetch GPT-2-XL from HuggingFace
├── util_compute_covariances.py   # cache C^-1 per layer (one-off)
├── util_gpt_inference.py         # interactive sanity-check
├── util_make_graphs.py           # build figures from results.md
├── tests/                        # pytest suite (53 tests)
├── artifacts/
│   ├── EXP-001..007              # per-method preliminary runs
│   ├── EXP-008-unified-harness/  # comparison run
│   └── covariance/               # cached C^-1 (gitignored, 780MB)
└── pyproject.toml                # uv-managed dependencies


## Run the unified harness

```bash
uv run python eval_run_unified.py
```

Runs ROME (sequential), MEMIT (batched), and GRACE (sequential) over the same 10-fact edit set, scores each with the shared evaluator, and writes:
- `artifacts/EXP-008-unified-harness/results.md` — comparison table
- `artifacts/EXP-008-unified-harness/exp-008-full_output.md` — full per-fact log

To regenerate the figures from results:
```bash
uv run python util_make_graphs.py
```

## How to read the results

Three metrics, all out of N (10 facts × 1 prompt for efficacy, × 3 paraphrases for generalisation, × 5 held-out probes for specificity):

| Metric | Definition |
|---|---|
| **Efficacy** | argmax of next-token at the edit prompt equals first token of `target_new` |
| **Generalisation** | same rule on each of 3 paraphrases per fact (30 total) |
| **Specificity** | 5 held-out probes (no edit-set overlap) — argmax equals gold token |

Higher = better for all three


## Tests

```bash
uv run pytest tests/ -v
```

53 tests covering MEMIT covariance/keys/residual/update/z-optim and GRACE helpers/adaptor/editor.

## Lab notes

Per-experiment notes live in the parallel research repo at `/lab_notes/EXP-NNN-*.md`. Each run logs hyperparameters, raw output, and observations.
```
