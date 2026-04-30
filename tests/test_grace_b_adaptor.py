"""
GRACE — Block B: GRACEAdaptor unit tests.

Fails until you implement in grace_edit.py:
    class GRACEAdaptor(nn.Module):
        __init__(layer, init_epsilon, device, transpose=True)
        forward(*args) -> Tensor
        init_key_value(query, value) -> (keys, values, epsilons, key_labels)
        add_key(new_key, new_value) -> (keys, values, epsilons, key_labels)
        label_match(edit_label, key_label) -> bool
        split_epsilons_in_half(nearest_key, smallest_distance)

Uses a tiny synthetic layer — no large model required. Fast.
"""
import pytest
import torch
import torch.nn as nn


D_IN = 8    # key_shape
D_OUT = 4   # value_shape


class TinyLayer(nn.Module):
    """Minimal Conv1D-style layer: weight [d_in, d_out], accepts [B, S, d_in]."""
    def __init__(self, d_in=D_IN, d_out=D_OUT):
        super().__init__()
        self.weight = nn.Parameter(torch.randn(d_in, d_out))

    def forward(self, x):
        return x @ self.weight  # [B, S, d_out]


@pytest.fixture
def tiny_layer():
    torch.manual_seed(0)
    return TinyLayer()


@pytest.fixture
def adaptor(tiny_layer):
    from grace_edit import GRACEAdaptor
    return GRACEAdaptor(tiny_layer, init_epsilon=1.0, device="cpu", transpose=False)


# ---- __init__ shape inference ----

def test_key_shape_is_d_in_for_conv1d_style(tiny_layer):
    from grace_edit import GRACEAdaptor
    a = GRACEAdaptor(tiny_layer, init_epsilon=1.0, device="cpu", transpose=False)
    assert a.key_shape == D_IN


def test_value_shape_is_d_out_for_conv1d_style(tiny_layer):
    from grace_edit import GRACEAdaptor
    a = GRACEAdaptor(tiny_layer, init_epsilon=1.0, device="cpu", transpose=False)
    assert a.value_shape == D_OUT


def test_key_shape_transpose_true():
    from grace_edit import GRACEAdaptor
    layer = nn.Linear(D_IN, D_OUT)  # weight: [D_OUT, D_IN]
    a = GRACEAdaptor(layer, init_epsilon=1.0, device="cpu", transpose=True)
    assert a.key_shape == D_IN
    assert a.value_shape == D_OUT


# ---- forward pass-through (no keys, not training) ----

def test_forward_passthrough_before_any_keys(adaptor, tiny_layer):
    """Before any edit, output must exactly equal the wrapped layer's output."""
    x = torch.randn(1, 5, D_IN)
    result = adaptor(x)
    expected = tiny_layer(x)
    assert torch.allclose(result, expected)


# ---- init_key_value ----

def test_init_key_value_key_is_detached_query(adaptor):
    query = torch.randn(1, D_IN)
    value = nn.Parameter(torch.randn(1, D_OUT))
    adaptor.edit_label = torch.tensor([-100, -100, 42])
    keys, values, epsilons, key_labels = adaptor.init_key_value(query, value)
    assert torch.allclose(keys, query)
    assert not keys.requires_grad


def test_init_key_value_epsilon_matches_init(adaptor):
    query = torch.randn(1, D_IN)
    value = nn.Parameter(torch.randn(1, D_OUT))
    adaptor.edit_label = torch.tensor([42])
    _, _, epsilons, _ = adaptor.init_key_value(query, value)
    assert epsilons.item() == pytest.approx(1.0)


def test_init_key_value_key_label_stored(adaptor):
    query = torch.randn(1, D_IN)
    value = nn.Parameter(torch.randn(1, D_OUT))
    label = torch.tensor([42])
    adaptor.edit_label = label
    _, _, _, key_labels = adaptor.init_key_value(query, value)
    assert len(key_labels) == 1
    assert torch.equal(key_labels[0], label)


# ---- add_key ----

def test_add_key_grows_codebook_by_one(adaptor):
    """add_key should return codebook tensors with one more entry than before."""
    # Bootstrap the adaptor with one existing key.
    adaptor.edit_label = torch.tensor([10])
    q0 = torch.randn(1, D_IN)
    v0 = nn.Parameter(torch.randn(1, D_OUT))
    adaptor.keys, adaptor.values, adaptor.epsilons, adaptor.key_labels = (
        adaptor.init_key_value(q0, v0)
    )
    n_before = len(adaptor.keys)

    new_key = torch.randn(1, D_IN)
    new_val = nn.Parameter(torch.randn(1, D_OUT))
    adaptor.edit_label = torch.tensor([20])
    keys, values, epsilons, key_labels = adaptor.add_key(new_key, new_val)

    assert len(keys) == n_before + 1
    assert len(values) == n_before + 1
    assert len(epsilons) == n_before + 1
    assert len(key_labels) == n_before + 1


def test_add_key_new_key_is_at_end(adaptor):
    adaptor.edit_label = torch.tensor([1])
    q0 = torch.zeros(1, D_IN)
    v0 = nn.Parameter(torch.zeros(1, D_OUT))
    adaptor.keys, adaptor.values, adaptor.epsilons, adaptor.key_labels = (
        adaptor.init_key_value(q0, v0)
    )

    new_key = torch.ones(1, D_IN) * 99.0
    adaptor.edit_label = torch.tensor([2])
    keys, _, _, _ = adaptor.add_key(new_key, nn.Parameter(torch.randn(1, D_OUT)))
    assert torch.allclose(keys[-1], new_key.detach())


# ---- label_match ----

def test_label_match_identical_labels(adaptor):
    label = torch.tensor([-100, -100, 42])
    assert bool(adaptor.label_match(label, label))


def test_label_match_different_labels(adaptor):
    l1 = torch.tensor([-100, -100, 42])
    l2 = torch.tensor([-100, -100, 99])
    assert not bool(adaptor.label_match(l1, l2))


# ---- split_epsilons_in_half ----

def test_split_epsilons_in_half_correct_values(adaptor):
    """
    After split, epsilons[nearest] = dist/2 - 1e-5  and  epsilons[-1] = dist/2.
    """
    # Two-key codebook with placeholder epsilons.
    adaptor.epsilons = torch.tensor([[5.0], [5.0]])
    dist = torch.tensor(4.0)
    adaptor.split_epsilons_in_half(nearest_key=0, smallest_distance=dist)
    assert adaptor.epsilons[0].item() == pytest.approx(2.0 - 1e-5, abs=1e-6)
    assert adaptor.epsilons[-1].item() == pytest.approx(2.0, abs=1e-6)


# ---- retrieval: in/out epsilon ----

def _setup_adaptor_with_one_key(adaptor, key_vec, value_vec, epsilon):
    """Helper: manually wire one key/value/epsilon so forward can retrieve.

    Sets iter > 0 so the codebook-management branch is skipped — we're only
    testing retrieval here, not the iter==0 decision logic.
    """
    adaptor.keys = key_vec.detach().clone()         # [1, D_IN]
    adaptor.values = nn.Parameter(value_vec.clone())  # [1, D_OUT]
    adaptor.epsilons = torch.tensor([[epsilon]])
    adaptor.key_labels = [torch.tensor([1])]
    adaptor.edit_label = torch.tensor([1])
    adaptor.training = False
    adaptor.key_id = -1
    adaptor.iter = 1  # skip codebook management


def test_forward_replaces_output_when_query_within_epsilon(tiny_layer):
    from grace_edit import GRACEAdaptor

    torch.manual_seed(1)
    a = GRACEAdaptor(tiny_layer, init_epsilon=100.0, device="cpu", transpose=False)

    key_vec = torch.zeros(1, D_IN)            # key at origin
    value_vec = torch.ones(1, D_OUT) * 99.0   # distinctive value
    _setup_adaptor_with_one_key(a, key_vec, value_vec, epsilon=100.0)

    # Query very close to key — distance << epsilon.
    x = torch.zeros(1, 3, D_IN)   # [B=1, S=3, D_IN]; last token = all zeros
    out = a(x)

    # At least one position in the output should be replaced with ~99.0
    assert (out > 50.0).any(), "Expected retrieved value (99.0) somewhere in output"


def test_forward_passthrough_when_query_outside_epsilon(tiny_layer):
    from grace_edit import GRACEAdaptor

    torch.manual_seed(2)
    a = GRACEAdaptor(tiny_layer, init_epsilon=0.001, device="cpu", transpose=False)

    key_vec = torch.zeros(1, D_IN)
    value_vec = torch.ones(1, D_OUT) * 99.0
    _setup_adaptor_with_one_key(a, key_vec, value_vec, epsilon=0.001)

    # Query far from key — distance >> epsilon.
    x = torch.ones(1, 3, D_IN) * 1000.0
    out = a(x)
    expected = tiny_layer(x)

    assert torch.allclose(out, expected, atol=1e-5), (
        "Query outside epsilon: output should equal original layer output"
    )
