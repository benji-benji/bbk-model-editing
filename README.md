# toy-model-editing

An implementation of three model editing methods on GPT-2-XL:

- **Stage 1 — ROME**: rank-1 weight update, single fact, single layer. Complete.
- **Stage 2 — MEMIT**: closed-form batched weight update, N facts, range of layers. Substantially complete.
- **Stage 3 — GRACE**: no weight changes; grows a per-layer codebook of (key, value, epsilon) pairs at inference time. In progress.


---

## Every Time You Open This Workspace

```bash
source .venv/bin/activate
```

If you've pulled new changes:

```bash
uv sync
```

---

## Setup (First Time Only)

```bash
uv init
uv venv
source .venv/bin/activate
uv add transformers torch
```

---

## Project Structure

```
toy-grace/
├── README.md                 # this file
├── main.py                   # orchestrator (ROME pipeline)
├── download_model.py         # Phase 0: fetch GPT-2-XL from HuggingFace
├── infer.py                  # interactive inference loop
├── causal_trace.py           # Phase 1: locate fact-storing layer
├── rome_edit.py              # Phase 2-3: single-fact ROME edit        [DONE]
├── evaluate.py               # Phase 4: efficacy/generalisation/specificity
│
├── facts.py                  # Block A: hand-picked N-fact set         [DONE]
├── memit_edit.py             # Blocks B-F: batched multi-layer edit    [DONE]
├── compute_covariances.py    # Block E: offline C_l pre-computation    [DONE]
├── memit_eval.py             # Block G: batched multi-fact evaluation  [TODO]
│
├── grace_edit.py             # GRACE: GRACEAdaptor + GRACE editor      [IN PROGRESS]
├── grace_main.py             # GRACE: orchestration + evaluation       [TODO]
│
├── artifacts/                # experiment outputs, one folder per run
├── models/                   # cached HuggingFace models (gitignored)
├── GRACE/                    # cloned GRACE repo (reference only)
├── memit/                    # cloned MEMIT repo (reference only)
├── rome/                     # cloned ROME repo (reference only)
├── tests/                    # block-by-block pytest suite
├── pyproject.toml
└── uv.lock
```

---
