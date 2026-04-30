
import os
import pytest
import torch
import torch.nn.functional as F


EDIT_LAYERS = [13, 14, 15, 16, 17]
COV_DIR = "./artifacts/covariance"


def _p_target(model, tokenizer, prompt, target):
    device = next(model.parameters()).device
    input_ids = tokenizer(prompt, return_tensors="pt").input_ids.to(device)
    with torch.no_grad():
        logits = model(input_ids).logits
    probs = F.softmax(logits[0, -1].float(), dim=-1)
    tid = tokenizer.encode(target)[0]
    return probs[tid].item()


@pytest.mark.slow
def test_memit_edit_shifts_all_facts(model_tokenizer, small_facts):
    if not os.path.isdir(COV_DIR) or not any(
        fn.startswith("c_layer_") for fn in os.listdir(COV_DIR)
    ):
        pytest.skip(
            f"no cached covariances in {COV_DIR} — run compute_covariances.py first"
        )

    from memit_edit import memit_edit

    model, tokenizer = model_tokenizer

    pre = [
        _p_target(model, tokenizer, f["prompt"], f["target_new"]) for f in small_facts
    ]

    memit_edit(
        model,
        tokenizer,
        facts=small_facts,
        edit_layers=EDIT_LAYERS,
        covariance_dir=COV_DIR,
    )

    post = [
        _p_target(model, tokenizer, f["prompt"], f["target_new"]) for f in small_facts
    ]

    for i, fact in enumerate(small_facts):
        assert post[i] > pre[i], (
            f"fact {i} ({fact['prompt']!r} -> {fact['target_new']!r}): "
            f"P(target_new) did not increase (pre={pre[i]:.4f}, post={post[i]:.4f})"
        )
        assert post[i] > 0.1, (
            f"fact {i}: P(target_new) post-edit = {post[i]:.4f}, expected >0.1"
        )
