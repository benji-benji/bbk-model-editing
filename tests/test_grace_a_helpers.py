"""
GRACE — Block A: helper function tests.

Fails until you implement in grace_edit.py:
    brackets_to_periods(name: str) -> str
    parent_module(model, pname: str) -> nn.Module

Pure function tests — no model required. Fast.
"""
import pytest
import torch.nn as nn


def test_brackets_to_periods_no_op():
    from grace_edit import brackets_to_periods
    assert brackets_to_periods("transformer.h.17.mlp.c_proj") == "transformer.h.17.mlp.c_proj"


def test_brackets_to_periods_single_index():
    from grace_edit import brackets_to_periods
    assert brackets_to_periods("transformer.h[17].mlp.c_proj") == "transformer.h.17.mlp.c_proj"


def test_brackets_to_periods_multiple_indices():
    from grace_edit import brackets_to_periods
    assert brackets_to_periods("layers[0].sub[2].weight") == "layers.0.sub.2.weight"


def test_parent_module_returns_direct_parent_of_leaf():
    from grace_edit import parent_module

    class M(nn.Module):
        def __init__(self):
            super().__init__()
            self.linear = nn.Linear(4, 2)

    m = M()
    assert parent_module(m, "linear") is m


def test_parent_module_nested_two_levels():
    from grace_edit import parent_module

    class Inner(nn.Module):
        def __init__(self):
            super().__init__()
            self.fc = nn.Linear(4, 2)

    class Outer(nn.Module):
        def __init__(self):
            super().__init__()
            self.inner = Inner()

    o = Outer()
    assert parent_module(o, "inner.fc") is o.inner


def test_parent_module_missing_leaf_raises():
    from grace_edit import parent_module

    class M(nn.Module):
        def __init__(self): super().__init__()

    with pytest.raises(RuntimeError):
        parent_module(M(), "nonexistent")


def test_parent_module_missing_intermediate_raises():
    from grace_edit import parent_module

    class M(nn.Module):
        def __init__(self): super().__init__()

    with pytest.raises(RuntimeError):
        parent_module(M(), "ghost.leaf")
