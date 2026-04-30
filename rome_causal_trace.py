"""
causal_trace.py

Phase 1: Locate which MLP layer stores the target fact.

Runs three types of forward pass:
  1. Clean   — normal inference, cache MLP outputs at every layer
  2. Corrupt — add Gaussian noise to subject token embeddings, confirm model loses the fact
  3. Patch   — for each layer in turn, restore its clean MLP output into the corrupted run
               and measure how much P(target) recovers

The layer with the highest probability recovery is where the fact is stored.
That layer index is what we pass to rome_edit.py.

Usage:
    uv run causal_trace.py
"""

import torch
import torch.nn.functional as F
from transformers import AutoModelForCausalLM, AutoTokenizer

MODEL_DIR = "./models/gpt2-xl"
NOISE_STD = 3.0  # standard deviation of Gaussian noise added to subject embeddings

# The fact we're tracing. Edit these to trace a different fact.
PROMPT = "The Eiffel tower is located in the city of"
SUBJECT = " Eiffel tower"
TARGET = " Paris"  # leading space matters for tokenisation

# ---------------------------------------------------------------------------
# Model loading
# ---------------------------------------------------------------------------

def load():
    tokenizer = AutoTokenizer.from_pretrained(MODEL_DIR)
    model = AutoModelForCausalLM.from_pretrained(MODEL_DIR)
    model.eval()
    return model, tokenizer


# ---------------------------------------------------------------------------
# Token utilities
# ---------------------------------------------------------------------------

def get_subject_token_range(prompt, subject, tokenizer):
    """
    Return (start, end) indices of the subject tokens within the tokenised prompt.
    end is exclusive, so subject tokens are prompt_ids[start:end].
    """
    prompt_ids = tokenizer.encode(prompt)
    subject_ids = tokenizer.encode(subject)

    # Slide subject_ids over prompt_ids to find the match
    for i in range(len(prompt_ids) - len(subject_ids) + 1):
        if prompt_ids[i : i + len(subject_ids)] == subject_ids:
            return i, i + len(subject_ids)

    raise ValueError(f"Subject tokens not found in prompt.\n  prompt:  {prompt_ids}\n  subject: {subject_ids}")


def target_prob(logits, target_id):
    """Probability of target_id at the last token position."""
    last_logits = logits[0, -1, :]  # (vocab,)
    probs = F.softmax(last_logits, dim=-1)
    return probs[target_id].item()


# ---------------------------------------------------------------------------
# Forward passes
# ---------------------------------------------------------------------------

def clean_run(model, input_ids):
    """
    Normal forward pass. Returns:
      - prob: P(target) under clean conditions
      - cache: dict {layer_index: MLP output tensor (1, seq, hidden)}
      
    this function creates an empty cache, 
    initates an empty list to store hooks in. 
    then creates a hook for each mlp block. 
    a hook is a py torch object which fires 
    after a layer computes output - 
    this function copies that output to cache
    so we end up with the probability of the target word 
    ( or more accurately the logits of the whole vocab)
    and the cache of all the outputs from each layer
    for the duration of teh forward pass with the clean prompt 
      
    """
    cache = {}

    hooks = []
    for i, block in enumerate(model.transformer.h):
        def make_hook(layer_idx):
            def hook(module, input, output):
                cache[layer_idx] = output.detach().clone()
            return hook
        hooks.append(block.mlp.register_forward_hook(make_hook(i)))

    with torch.no_grad(): # disables gradient tracking, to save memory 
        out = model(input_ids)

    for h in hooks:
        h.remove()

    return out.logits, cache


def corrupted_run(model, input_ids, subject_range):
    """
    Forward pass with Gaussian noise added to the subject token embeddings.
    Returns logits only — we don't cache this run.
    """
    start, end = subject_range

    hooks = []

    def embed_noise_hook(module, input, output):
        # output shape: (1, seq_len, hidden)
        noisy = output.clone()
        noisy[0, start:end, :] += torch.randn_like(noisy[0, start:end, :]) * NOISE_STD
        return noisy

    hooks.append(model.transformer.wte.register_forward_hook(embed_noise_hook))

    with torch.no_grad():
        out = model(input_ids)

    for h in hooks:
        h.remove()

    return out.logits


def patched_run(model, input_ids, subject_range, layer_to_patch, clean_cache):
    """
    Corrupted forward pass, but with one layer's MLP output replaced by the
    cached clean activation. Returns logits.
    """
    start, end = subject_range

    hooks = []

    def embed_noise_hook(module, input, output):
        noisy = output.clone()
        noisy[0, start:end, :] += torch.randn_like(noisy[0, start:end, :]) * NOISE_STD
        return noisy

    def patch_hook(module, input, output):
        return clean_cache[layer_to_patch]

    hooks.append(model.transformer.wte.register_forward_hook(embed_noise_hook))
    hooks.append(model.transformer.h[layer_to_patch].mlp.register_forward_hook(patch_hook))

    with torch.no_grad():
        out = model(input_ids)

    for h in hooks:
        h.remove()

    return out.logits


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def trace():
    print("Loading model...")
    model, tokenizer = load()
    n_layers = len(model.transformer.h)

    input_ids = torch.tensor([tokenizer.encode(PROMPT)])
    target_id = tokenizer.encode(TARGET)[0]
    subject_range = get_subject_token_range(PROMPT, SUBJECT, tokenizer)

    print(f"\nPrompt  : {PROMPT}")
    print(f"Subject : {SUBJECT}  (tokens {subject_range[0]}–{subject_range[1]-1})")
    print(f"Target  : {TARGET!r}  (token id {target_id})")

    # --- Clean run ---
    clean_logits, cache = clean_run(model, input_ids)
    p_clean = target_prob(clean_logits, target_id)
    print(f"\nP(target) clean     : {p_clean:.4f}")

    # --- Corrupted run ---
    # Run a few times and average since noise is random
    N_CORRUPT = 10
    p_corrupt_avg = 0.0
    for _ in range(N_CORRUPT):
        corrupt_logits = corrupted_run(model, input_ids, subject_range)
        p_corrupt_avg += target_prob(corrupt_logits, target_id)
    p_corrupt_avg /= N_CORRUPT
    print(f"P(target) corrupted : {p_corrupt_avg:.4f}  (avg over {N_CORRUPT} runs)")

    if p_corrupt_avg > p_clean * 0.8:
        print("\nWarning: corruption did not significantly reduce P(target).")
        print("Try increasing NOISE_STD.")

    # --- Patching runs ---
    print(f"\nPatching each of {n_layers} layers and measuring P(target) recovery:\n")
    print(f"  {'Layer':>5}  {'P(patched)':>12}  {'Recovery':>10}  {'Bar':}")

    recovery_scores = []
    for layer in range(n_layers):
        # Average over several runs because noise is re-sampled each time
        p_patched_avg = 0.0
        for _ in range(N_CORRUPT):
            patched_logits = patched_run(model, input_ids, subject_range, layer, cache)
            p_patched_avg += target_prob(patched_logits, target_id)
        p_patched_avg /= N_CORRUPT

        # Recovery: how much of the clean probability is restored?
        # 0 = no recovery (still as bad as corrupted), 1 = full recovery (back to clean)
        denom = p_clean - p_corrupt_avg
        recovery = (p_patched_avg - p_corrupt_avg) / denom if denom > 1e-6 else 0.0
        recovery_scores.append(recovery)

        bar = "#" * int(max(recovery, 0) * 30)
        print(f"  {layer:>5}  {p_patched_avg:>12.4f}  {recovery:>10.3f}  {bar}")

    best_layer = recovery_scores.index(max(recovery_scores))
    print(f"\nResult: Layer {best_layer} has the highest recovery ({recovery_scores[best_layer]:.3f})")
    print(f"  --> Use layer {best_layer} as the edit target in rome_edit.py")


if __name__ == "__main__":
    trace()
