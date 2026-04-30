"""
download_model.py

Downloads GPT-2 Small from HuggingFace and saves it locally to ./models.
Run this once before anything else. All other scripts load from ./models.

Usage:
    uv run download_model.py
"""

from transformers import AutoModelForCausalLM, AutoTokenizer
import torch

MODEL_ID = "gpt2-xl"          # GPT-2 Small: 12 layers, 117M params
SAVE_DIR = "./models/gpt2-xl"


def download():
    print(f"Downloading {MODEL_ID} to {SAVE_DIR} ...")

    tokenizer = AutoTokenizer.from_pretrained(MODEL_ID)
    model = AutoModelForCausalLM.from_pretrained(MODEL_ID)

    tokenizer.save_pretrained(SAVE_DIR)
    model.save_pretrained(SAVE_DIR)

    print(f"Saved to {SAVE_DIR}")
    return model, tokenizer


def inspect(model):
    """Print the MLP structure so we know what we're editing later."""
    print("\n--- Model architecture (MLP layers) ---")
    for i, block in enumerate(model.transformer.h):
        mlp = block.mlp
        print(f"  Layer {i:2d} | c_fc: {mlp.c_fc.weight.shape} | c_proj: {mlp.c_proj.weight.shape}")
    print(f"\nTotal layers: {len(model.transformer.h)}")
    print(f"Rewrite target per layer: transformer.h.<layer>.mlp.c_proj")


def sanity_check(model, tokenizer):
    """Quick generation test to confirm the model runs."""
    print("\n--- Sanity check ---")
    prompt = "The Eiffel Tower is located in the city of"
    inputs = tokenizer(prompt, return_tensors="pt")

    with torch.no_grad():
        output_ids = model.generate(
            **inputs,
            max_new_tokens=5,
            do_sample=False,
        )

    response = tokenizer.decode(output_ids[0], skip_special_tokens=True)
    print(f"  Prompt : {prompt}")
    print(f"  Output : {response}")


if __name__ == "__main__":
    model, tokenizer = download()
    inspect(model)
    sanity_check(model, tokenizer)
    print("\nDone. Model ready at ./models/gpt2")
