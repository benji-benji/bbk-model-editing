
import torch

D_MODEL = 1600


def test_residual_distribute_returns_dict_per_layer():
    from memit_edit import residual_distribute

    N = 3
    Z = torch.randn(N, D_MODEL)
    h_L1 = torch.randn(N, D_MODEL)
    edit_layers = [13, 14, 15, 16, 17]
    R = residual_distribute(Z, h_L1, edit_layers, L1=17)
    assert isinstance(R, dict)
    assert set(R.keys()) == set(edit_layers)


def test_residual_distribute_shapes():
    from memit_edit import residual_distribute

    N = 3
    Z = torch.randn(N, D_MODEL)
    h_L1 = torch.randn(N, D_MODEL)
    edit_layers = [13, 14, 15, 16, 17]
    R = residual_distribute(Z, h_L1, edit_layers, L1=17)
    for l, R_l in R.items():
        assert R_l.shape == (D_MODEL, N), (
            f"layer {l}: R shape {R_l.shape}, expected ({D_MODEL}, {N})"
        )


def test_residual_at_last_layer_equals_full_delta():
    """At layer L1, divisor = (L1 - L1 + 1) = 1, so r = z - h_L1 (transposed)."""
    from memit_edit import residual_distribute

    N = 2
    Z = torch.randn(N, D_MODEL)
    h_L1 = torch.randn(N, D_MODEL)
    L1 = 17
    R = residual_distribute(Z, h_L1, [13, 14, 15, 16, 17], L1=L1)
    expected = (Z - h_L1).T  # [d_model, N]
    assert torch.allclose(R[L1], expected, atol=1e-6), (
        "at l=L1, r_i^l should equal (z_i - h_i^L1) with divisor 1"
    )


def test_residual_at_first_layer_is_divided_by_range_length():
    """At layer L0, divisor = (L1 - L0 + 1). For [13..17], that's 5."""
    from memit_edit import residual_distribute

    N = 2
    Z = torch.randn(N, D_MODEL)
    h_L1 = torch.randn(N, D_MODEL)
    edit_layers = [13, 14, 15, 16, 17]
    L1 = 17
    R = residual_distribute(Z, h_L1, edit_layers, L1=L1)
    expected_at_13 = (Z - h_L1).T / 5
    assert torch.allclose(R[13], expected_at_13, atol=1e-6)


def test_residual_divisor_pattern():
    """Check all divisors match (L1 - l + 1)."""
    from memit_edit import residual_distribute

    N = 2
    Z = torch.randn(N, D_MODEL)
    h_L1 = torch.randn(N, D_MODEL)
    edit_layers = [13, 14, 15, 16, 17]
    L1 = 17
    delta = (Z - h_L1).T  # [d_model, N]
    R = residual_distribute(Z, h_L1, edit_layers, L1=L1)
    for l in edit_layers:
        expected = delta / (L1 - l + 1)
        assert torch.allclose(R[l], expected, atol=1e-6), (
            f"layer {l}: divisor should be {L1 - l + 1}"
        )
