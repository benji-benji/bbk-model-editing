
import pytest
import torch

from tests.conftest import D_MODEL, D_MLP


# ---- Pure function tests (fast) ----

def test_compute_delta_W_shape():
    from memit_edit import compute_delta_W

    N = 4
    K = torch.randn(D_MLP, N, dtype=torch.float32)
    R = torch.randn(D_MODEL, N, dtype=torch.float32)
    C = torch.eye(D_MLP, dtype=torch.float32) * 10.0  # well-conditioned
    dW = compute_delta_W(K, R, C)
    assert dW.shape == (D_MODEL, D_MLP), (
        f"ΔW shape {dW.shape}, expected ({D_MODEL}, {D_MLP})"
    )


def test_compute_delta_W_matches_formula():
    """Direct numeric check against the formula."""
    from memit_edit import compute_delta_W

    torch.manual_seed(0)
    N = 2
    d_mlp, d_model = 8, 4  # tiny for fast test
    K = torch.randn(d_mlp, N)
    R = torch.randn(d_model, N)
    C = torch.eye(d_mlp) * 5.0
    dW = compute_delta_W(K, R, C)
    expected = R @ K.T @ torch.inverse(C + K @ K.T)
    assert torch.allclose(dW, expected, atol=1e-4)


def test_compute_delta_W_reduces_to_ridge_when_N_small():
    """
    Sanity: with N=1 and C = lambda * I, ΔW should act as a ridge-regressed
    rank-1 outer product proportional to r k^T / (lambda + ||k||^2).
    """
    from memit_edit import compute_delta_W

    d_mlp, d_model = 8, 4
    k = torch.randn(d_mlp, 1)
    r = torch.randn(d_model, 1)
    lam = 3.0
    C = torch.eye(d_mlp) * lam
    dW = compute_delta_W(k, r, C)
    expected = (r @ k.T) / (lam + (k.T @ k).item())
    assert torch.allclose(dW, expected, atol=1e-4)


# ---- Integration tests (model required) ----

@pytest.mark.slow
def test_apply_update_modifies_c_proj_weight(model_tokenizer):
    from memit_edit import apply_update

    model, _ = model_tokenizer
    layer = 17
    W_before = model.transformer.h[layer].mlp.c_proj.weight.detach().clone()
    dW = torch.randn_like(W_before.T) * 1e-5  # [d_model, d_mlp] — in float compat with W
    try:
        apply_update(model, layer=layer, delta_W=dW.to(W_before.device, dtype=W_before.dtype))
        W_after = model.transformer.h[layer].mlp.c_proj.weight
        assert not torch.allclose(W_before, W_after), (
            "apply_update did not change c_proj.weight"
        )
    finally:
        # Restore so other tests aren't affected by this one
        with torch.no_grad():
            model.transformer.h[layer].mlp.c_proj.weight.copy_(W_before)
