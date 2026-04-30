"""
infer.py

Interactive inference on the local GPT-2 model.

Usage:
    uv run infer.py
"""

from transformers import AutoModelForCausalLM, AutoTokenizer
import torch

MODEL_DIR = "./models/gpt2-xl"


def load():
    tokenizer = AutoTokenizer.from_pretrained(MODEL_DIR)
    model = AutoModelForCausalLM.from_pretrained(MODEL_DIR)
    model.eval()
    return model, tokenizer


def generate(prompt, model, tokenizer, max_new_tokens=40):
    inputs = tokenizer(prompt, return_tensors="pt")
    with torch.no_grad():
        output_ids = model.generate(
            **inputs,
            max_new_tokens=max_new_tokens,
            do_sample=True,
            temperature=0.3,
            top_p=0.9,
            repetition_penalty=1.3,
            pad_token_id=tokenizer.eos_token_id,
        )
    return tokenizer.decode(output_ids[0], skip_special_tokens=True)


if __name__ == "__main__":
    print("Loading model...")
    model, tokenizer = load()
    print("Ready. Press Ctrl+C to quit.\n")

    while True:
        try:
            prompt = input("Prompt: ").strip()
            if not prompt:
                continue
            print("Output:", generate(prompt, model, tokenizer))
            print()
        except KeyboardInterrupt:
            print("\nBye.")
            break
