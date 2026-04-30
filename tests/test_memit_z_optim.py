
import pytest
import torch

from tests.conftest import D_MODEL

L1 = 17  # last editing layer (paper default for GPT-2-XL)


@pytest.mark.slow
def test_compute_z_batch_returns_correct_shapes(model_tokenizer, small_facts):
    from memit_edit import compute_z_batch

    model, tokenizer = model_tokenizer
    Z, h_L1 = compute_z_batch(model, tokenizer, small_facts, layer_L1=L1)
    N = len(small_facts)
    assert Z.shape == (N, D_MODEL), f"Z shape {Z.shape}, expected ({N}, {D_MODEL})"
    assert h_L1.shape == (N, D_MODEL), (
        f"h_L1 shape {h_L1.shape}, expected ({N}, {D_MODEL})"
    )


@pytest.mark.slow
def test_compute_z_batch_z_differs_from_initial_hidden_state(
    model_tokenizer, small_facts
):
    """Optimisation should actually move Z away from h_L1 (otherwise nothing happened)."""
    from memit_edit import compute_z_batch

    model, tokenizer = model_tokenizer
    Z, h_L1 = compute_z_batch(model, tokenizer, small_facts, layer_L1=L1)
    delta_norm = (Z - h_L1).norm(dim=-1)
    for i, d in enumerate(delta_norm):
        assert d.item() > 0.1, (
            f"fact {i}: ||Z - h_L1|| = {d.item():.4f} — optimisation appears to have done nothing"
        )


@pytest.mark.slow
def test_patching_z_shifts_prediction_to_target_new(model_tokenizer, small_facts):
    """
    Core functional test: after running the prompt with h[L1][subject_last_token]
    replaced by Z[i], the model should predict target_new[i] with reasonable
    probability. This is what Z is optimised to do.
    """
    from memit_edit import compute_z_batch
    from rome_edit import get_subject_token_range

    model, tokenizer = model_tokenizer
    Z, _ = compute_z_batch(model, tokenizer, small_facts, layer_L1=L1)
    device = next(model.parameters()).device

    for i, fact in enumerate(small_facts):
        input_ids = tokenizer(fact["prompt"], return_tensors="pt").input_ids.to(device)
        subj_range = get_subject_token_range(fact["prompt"], fact["subject"], tokenizer)
        last_subj = subj_range[1] - 1
        target_id = tokenizer.encode(fact["target_new"])[0]

        def hook(module, inp, out):
            # HF transformer block output is a tuple (hidden_states, ...).
            hs = out[0] if isinstance(out, tuple) else out
            hs[0, last_subj] = Z[i].to(hs.dtype)
            return out

        handle = model.transformer.h[L1].register_forward_hook(hook)
        with torch.no_grad():
            logits = model(input_ids).logits
        handle.remove()

        probs = torch.softmax(logits[0, -1].float(), dim=-1)
        p_new = probs[target_id].item()
        assert p_new > 0.3, (
            f"fact {i}: P({fact['target_new']!r}) = {p_new:.4f} after patching Z at L{L1}; "
            f"expected >0.3 if Z is actually optimised to predict target_new"
        )
