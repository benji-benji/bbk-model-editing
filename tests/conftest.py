
import os
import sys
import pytest
import torch

# Make the project root importable so tests can `import facts`, `import memit_edit`, etc.
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

MODEL_DIR = os.path.join(PROJECT_ROOT, "models", "gpt2-xl")
DEVICE = "mps" if torch.backends.mps.is_available() else "cpu"

# GPT-2-XL dims (these are constants of the chosen model, not per-test).
D_MODEL = 1600  # residual stream / c_proj output
D_MLP = 6400    # post-GELU / c_proj input
N_LAYERS = 48


@pytest.fixture(scope="session")
def device():
    return DEVICE


@pytest.fixture(scope="session")
def model_tokenizer():
    """Load GPT-2-XL + tokenizer once per session. Slow."""
    from transformers import AutoModelForCausalLM, AutoTokenizer

    tokenizer = AutoTokenizer.from_pretrained(MODEL_DIR)
    model = AutoModelForCausalLM.from_pretrained(MODEL_DIR).to(DEVICE)
    model.eval()
    if tokenizer.pad_token is None:
        tokenizer.pad_token = tokenizer.eos_token
    return model, tokenizer


@pytest.fixture
def small_facts():
    """A 2-fact subset for fast integration tests. Independent of facts.py."""
    return [
        {
            "prompt": "The Eiffel Tower is located in the city of",
            "subject": " Eiffel Tower",
            "target_old": " Paris",
            "target_new": " Rome",
        },
        {
            "prompt": "The Louvre is located in the city of",
            "subject": " Louvre",
            "target_old": " Paris",
            "target_new": " Berlin",
        },
    ]
