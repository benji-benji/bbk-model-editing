"""
GRACE — Block C: GRACE outer-editor integration tests.

Fails until you implement in grace_edit.py:
    class GRACE(nn.Module):
        __init__(model, layer, init_epsilon, learning_rate, device)
        edit(tokens) -> None
        __call__(**kwargs) -> model output

All tests require GPT-2-XL — marked @pytest.mark.slow.
Layer convention: transformer.h.17.mlp.c_proj  (same as MEMIT L1=17).
"""
import pytest
import torch


EDIT_LAYER = "transformer.h.17.mlp.c_proj"
EDIT_LAYER_IDX = 17


def _make_tokens(prompt, completion, tokenizer, device):
    """
    Tokenize prompt+completion in GRACE format:
      labels[prompt_tokens] = -100 (masked)
      labels[completion_tokens] = token_ids (unmasked)
    """
    full = f"{prompt}{completion}"
    prompt_ids = tokenizer(prompt, return_tensors="pt")["input_ids"]
    full_enc = tokenizer(full, return_tensors="pt")
    input_ids = full_enc["input_ids"].to(device)
    labels = input_ids.clone()
    labels[:, : prompt_ids.shape[1]] = -100
    return {"input_ids": input_ids, "labels": labels}


# ---- structural tests ----

@pytest.mark.slow
def test_grace_replaces_target_layer_with_adaptor(model_tokenizer):
    from grace_edit import GRACE, GRACEAdaptor
    import copy

    model, _ = model_tokenizer
    m = copy.deepcopy(model)
    grace = GRACE(m, EDIT_LAYER, init_epsilon=0.5, learning_rate=1e-3, device="cpu")

    replaced = m.transformer.h[EDIT_LAYER_IDX].mlp.c_proj
    assert isinstance(replaced, GRACEAdaptor), (
        f"Expected GRACEAdaptor at {EDIT_LAYER}, got {type(replaced)}"
    )


@pytest.mark.slow
def test_grace_wrapped_layer_is_original(model_tokenizer):
    from grace_edit import GRACE, GRACEAdaptor
    import copy

    model, _ = model_tokenizer
    original_c_proj = model.transformer.h[EDIT_LAYER_IDX].mlp.c_proj
    m = copy.deepcopy(model)
    GRACE(m, EDIT_LAYER, init_epsilon=0.5, learning_rate=1e-3, device="cpu")

    adaptor = m.transformer.h[EDIT_LAYER_IDX].mlp.c_proj
    assert isinstance(adaptor, GRACEAdaptor)
    assert adaptor.layer is not None
    assert adaptor.layer.weight.shape == original_c_proj.weight.shape


@pytest.mark.slow
def test_grace_freezes_all_original_parameters(model_tokenizer):
    from grace_edit import GRACE
    import copy

    model, _ = model_tokenizer
    m = copy.deepcopy(model)
    GRACE(m, EDIT_LAYER, init_epsilon=0.5, learning_rate=1e-3, device="cpu")

    for name, param in m.named_parameters():
        if "values" not in name:  # GRACE values are the only learnable params
            assert not param.requires_grad, (
                f"{name} should be frozen but requires_grad=True"
            )


# ---- edit behaviour tests ----

@pytest.mark.slow
def test_grace_edit_reduces_loss(model_tokenizer):
    """Loss on the target completion must fall after edit()."""
    from grace_edit import GRACE
    import copy

    model, tokenizer = model_tokenizer
    device = next(model.parameters()).device
    m = copy.deepcopy(model)
    grace = GRACE(m, EDIT_LAYER, init_epsilon=0.5, learning_rate=1e-3, device=device)

    tokens = _make_tokens(
        "The capital of Jamaica is", " Montego Bay", tokenizer, device
    )

    with torch.no_grad():
        loss_before = m(**tokens).loss.item()

    grace.edit(tokens)

    with torch.no_grad():
        loss_after = m(**tokens).loss.item()

    assert loss_after < loss_before, (
        f"Loss should decrease after edit: before={loss_before:.4f}, after={loss_after:.4f}"
    )


@pytest.mark.slow
def test_grace_edit_increases_target_token_probability(model_tokenizer):
    """P(target_new last token) must be higher after edit than before."""
    from grace_edit import GRACE
    import copy

    model, tokenizer = model_tokenizer
    device = next(model.parameters()).device
    m = copy.deepcopy(model)
    grace = GRACE(m, EDIT_LAYER, init_epsilon=0.5, learning_rate=1e-3, device=device)

    prompt = "The capital of Jamaica is"
    target = " Montego Bay"

    tokens = _make_tokens(prompt, target, tokenizer, device)
    target_id = tokenizer.encode(target)[-1]  # last token of completion
    prompt_ids = tokenizer(prompt, return_tensors="pt")["input_ids"]
    prompt_len = prompt_ids.shape[1]

    with torch.no_grad():
        logits_before = m(**tokens).logits
    p_before = torch.softmax(logits_before[0, prompt_len - 1].float(), dim=-1)[target_id].item()

    grace.edit(tokens)

    with torch.no_grad():
        logits_after = m(**tokens).logits
    p_after = torch.softmax(logits_after[0, prompt_len - 1].float(), dim=-1)[target_id].item()

    assert p_after > p_before, (
        f"P(target) should rise after edit: before={p_before:.4f}, after={p_after:.4f}"
    )


@pytest.mark.slow
def test_grace_edit_creates_one_key(model_tokenizer):
    """First edit on a fresh adaptor should add exactly one key to the codebook."""
    from grace_edit import GRACE, GRACEAdaptor
    import copy

    model, tokenizer = model_tokenizer
    device = next(model.parameters()).device
    m = copy.deepcopy(model)
    grace = GRACE(m, EDIT_LAYER, init_epsilon=0.5, learning_rate=1e-3, device=device)

    tokens = _make_tokens(
        "The capital of Jamaica is", " Montego Bay", tokenizer, device
    )
    grace.edit(tokens)

    adaptor = m.transformer.h[EDIT_LAYER_IDX].mlp.c_proj
    assert isinstance(adaptor, GRACEAdaptor)
    assert len(adaptor.keys) == 1, (
        f"Expected 1 key after first edit, got {len(adaptor.keys)}"
    )
