
import os
import pytest
import torch

from tests.conftest import D_MLP


# ---- Pure helper ----

def test_accumulate_outer_matches_direct_matmul():
    from util_compute_covariances import accumulate_outer

    K = torch.randn(D_MLP, 20)
    got = accumulate_outer(K)
    expected = K @ K.T
    assert got.shape == (D_MLP, D_MLP)
    assert torch.allclose(got, expected, atol=1e-4)


# ---- Integration (requires model) ----

@pytest.mark.slow
def test_covariance_files_written_for_each_layer(model_tokenizer, tmp_path):
    from util_compute_covariances import compute_and_save_covariances

    model, tokenizer = model_tokenizer
    layers = [13, 17]
    compute_and_save_covariances(
        model, tokenizer, layers=layers, n_samples=3, out_dir=tmp_path
    )
    for l in layers:
        p = tmp_path / f"c_layer_{l}.pt"
        assert p.exists(), f"expected {p} to exist"


@pytest.mark.slow
def test_saved_covariance_has_correct_shape(model_tokenizer, tmp_path):
    from util_compute_covariances import compute_and_save_covariances

    model, tokenizer = model_tokenizer
    layers = [17]
    compute_and_save_covariances(
        model, tokenizer, layers=layers, n_samples=3, out_dir=tmp_path
    )
    C = torch.load(tmp_path / "c_layer_17.pt", weights_only=False)
    assert C.shape == (D_MLP, D_MLP), f"C shape {C.shape}, expected ({D_MLP}, {D_MLP})"


@pytest.mark.slow
def test_saved_covariance_is_symmetric(model_tokenizer, tmp_path):
    """C = E[k k^T] is symmetric by construction."""
    from util_compute_covariances import compute_and_save_covariances

    model, tokenizer = model_tokenizer
    compute_and_save_covariances(
        model, tokenizer, layers=[17], n_samples=3, out_dir=tmp_path
    )
    C = torch.load(tmp_path / "c_layer_17.pt", weights_only=False)
    assert torch.allclose(C, C.T, atol=1e-3), "C should be symmetric"
