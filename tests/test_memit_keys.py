
import pytest
import torch

from tests.conftest import D_MLP

EDIT_LAYERS = [13, 14, 15, 16, 17]


@pytest.mark.slow
def test_compute_keys_returns_dict_per_layer(model_tokenizer, small_facts):
    from memit_edit import compute_keys

    model, tokenizer = model_tokenizer
    K = compute_keys(model, tokenizer, small_facts, EDIT_LAYERS)
    assert isinstance(K, dict)
    assert set(K.keys()) == set(EDIT_LAYERS), (
        f"expected keys {EDIT_LAYERS}, got {list(K.keys())}"
    )


@pytest.mark.slow
def test_compute_keys_shapes(model_tokenizer, small_facts):
    from memit_edit import compute_keys

    model, tokenizer = model_tokenizer
    N = len(small_facts)
    K = compute_keys(model, tokenizer, small_facts, EDIT_LAYERS)
    for l, K_l in K.items():
        assert K_l.shape == (D_MLP, N), (
            f"layer {l}: K shape {K_l.shape}, expected ({D_MLP}, {N})"
        )


@pytest.mark.slow
def test_compute_keys_matches_manual_hook_capture(model_tokenizer, small_facts):
    """
    For a single layer, single fact, with no template averaging, compute_keys
    must return the same vector a plain forward hook would capture.
    """
    from memit_edit import compute_keys
    from rome_edit import get_subject_token_range

    model, tokenizer = model_tokenizer
    device = next(model.parameters()).device
    fact = small_facts[0]
    layer = 17

    # Manual reference capture
    input_ids = tokenizer(fact["prompt"], return_tensors="pt").input_ids.to(device)
    subj_range = get_subject_token_range(fact["prompt"], fact["subject"], tokenizer)
    last_subj = subj_range[1] - 1

    captured = {}

    def hook(module, inp, out):
        captured["k"] = inp[0][0, last_subj].detach().clone()

    handle = model.transformer.h[layer].mlp.c_proj.register_forward_hook(hook)
    with torch.no_grad():
        model(input_ids)
    handle.remove()

    # compute_keys with no templates (identity only) and single fact
    K = compute_keys(model, tokenizer, [fact], [layer], templates=["{}"])
    k_from_fn = K[layer][:, 0]

    assert torch.allclose(
        k_from_fn.float().cpu(), captured["k"].float().cpu(), atol=1e-4
    ), "compute_keys output does not match manual forward-hook capture"
