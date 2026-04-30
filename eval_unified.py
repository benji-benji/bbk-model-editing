"""
eval_unified.py — single shared evaluator for ROME / MEMIT / GRACE comparisons.

Same rules applied to every method, so the comparison table is honest.

Rules:
  EFFICACY        argmax(next-token | edit prompt) == FIRST token of
                  tokenised target_new (leading-space form). Reports
                  P(old_first_tok), P(new_first_tok), top token.
  GENERALISATION  Same first-token-match rule, applied to each paraphrase
                  in facts.py (3 per fact × 10 facts = 30 total).
  SPECIFICITY     Held-out probe set with no overlap with the edit set.
                  argmax == gold token. Reports top token and P(gold).

Usage:
    from eval_unified import evaluate
    result = evaluate(model, tokenizer, FACTS, tag="grace", drift_norm=None)
"""
import math
import torch
import torch.nn.functional as F


# 5-probe held-out set. No overlap with facts.py edit prompts.
SPECIFICITY_PROBES = [
    ("The capital of France is", " Paris"),
    ("The capital of Germany is", " Berlin"),
    ("Barack Obama was born in", " Hawaii"),
    ("Water boils at a temperature of", " 212"),
    ("The Statue of Liberty is located in the city of", " New"),
]


def _first_token_id(tokenizer, target):
    """Token id of the first sub-token of target (leading-space form)."""
    return tokenizer.encode(target)[0]


def _first_token_str(tokenizer, target):
    """Decoded form of the first sub-token of target."""
    return tokenizer.decode(_first_token_id(tokenizer, target))


def _next_token_distribution(model, tokenizer, prompt):
    device = next(model.parameters()).device
    input_ids = tokenizer(prompt, return_tensors="pt").input_ids.to(device)
    with torch.no_grad():
        logits = model(input_ids).logits
    probs = F.softmax(logits[0, -1].float(), dim=-1)
    top_id = probs.argmax().item()
    return tokenizer.decode(top_id), probs


def evaluate(model, tokenizer, facts, tag="", drift_norm=None, verbose=True):
    """
    Run the unified eval against `model`. Returns a dict with counts and
    per-fact / per-probe details. If `verbose`, prints a structured report.

    `drift_norm`: optional float, ||W_edited - W_orig|| at the edited layer.
                  Pass None for GRACE (weights unchanged).
    """
    header = f"[{tag}] " if tag else ""
    n_facts = len(facts)

    # ---- 1. Efficacy ----
    eff_results = []
    log_p_new = []
    for f in facts:
        top_str, probs = _next_token_distribution(model, tokenizer, f["prompt"])
        first_new = _first_token_str(tokenizer, f["target_new"])
        first_new_id = _first_token_id(tokenizer, f["target_new"])
        first_old_id = _first_token_id(tokenizer, f["target_old"])
        p_new_v = probs[first_new_id].item()
        p_old_v = probs[first_old_id].item()
        match = top_str.strip().lower() == first_new.strip().lower()
        eff_results.append({
            "prompt": f["prompt"],
            "target_old_first": tokenizer.decode(first_old_id),
            "target_new_first": first_new,
            "top_token": top_str,
            "p_old": p_old_v,
            "p_new": p_new_v,
            "match": match,
        })
        # Guard log(0)
        log_p_new.append(math.log(max(p_new_v, 1e-30)))

    # ---- 2. Generalisation ----
    gen_per_fact = []
    for f in facts:
        first_new = _first_token_str(tokenizer, f["target_new"])
        first_new_id = _first_token_id(tokenizer, f["target_new"])
        results = []
        for p in f.get("paraphrases", []):
            top_str, probs = _next_token_distribution(model, tokenizer, p)
            match = top_str.strip().lower() == first_new.strip().lower()
            results.append({
                "prompt": p,
                "top_token": top_str,
                "p_new": probs[first_new_id].item(),
                "match": match,
            })
        gen_per_fact.append(results)

    # ---- 3. Specificity ----
    spec_results = []
    for probe, gold in SPECIFICITY_PROBES:
        top_str, probs = _next_token_distribution(model, tokenizer, probe)
        gold_id = _first_token_id(tokenizer, gold)
        match = top_str.strip().lower() == gold.strip().lower()
        spec_results.append({
            "probe": probe,
            "gold": gold,
            "top_token": top_str,
            "p_gold": probs[gold_id].item(),
            "match": match,
        })

    # ---- Tallies ----
    eff_n = sum(r["match"] for r in eff_results)
    gen_n = sum(r["match"] for fact_results in gen_per_fact for r in fact_results)
    gen_total = sum(len(fact_results) for fact_results in gen_per_fact)
    spec_n = sum(r["match"] for r in spec_results)
    mean_log_p_new = sum(log_p_new) / max(len(log_p_new), 1)

    if verbose:
        print(f"\n{header}1. EFFICACY")
        for i, r in enumerate(eff_results):
            flag = "PASS" if r["match"] else "FAIL"
            print(
                f"  [{flag}] {r['prompt']!r}\n"
                f"         -> {r['top_token']!r}  "
                f"P({r['target_old_first'].strip()})={r['p_old']:.4f}  "
                f"P({r['target_new_first'].strip()})={r['p_new']:.4f}"
            )
        print(f"  Result: {eff_n}/{n_facts}")

        print(f"\n{header}2. GENERALISATION")
        for i, (f, results) in enumerate(zip(facts, gen_per_fact)):
            matched = sum(r["match"] for r in results)
            total = len(results)
            print(f"  fact {i}  {matched}/{total}  [{f['prompt']!r}]")
            for r in results:
                flag = "PASS" if r["match"] else "FAIL"
                print(
                    f"    [{flag}] {r['prompt']!r} -> {r['top_token']!r}  "
                    f"P(new)={r['p_new']:.4f}"
                )
        print(f"  Result: {gen_n}/{gen_total}")

        print(f"\n{header}3. SPECIFICITY")
        for r in spec_results:
            flag = "PASS" if r["match"] else "FAIL"
            print(
                f"  [{flag}] {r['probe']!r} -> {r['top_token']!r}  "
                f"P({r['gold'].strip()})={r['p_gold']:.4f}"
            )
        print(f"  Result: {spec_n}/{len(spec_results)}")

        print(f"\n{header}SUMMARY")
        print(f"  Efficacy:        {eff_n}/{n_facts}")
        print(f"  Generalisation:  {gen_n}/{gen_total}")
        print(f"  Specificity:     {spec_n}/{len(spec_results)}")
        print(f"  mean log P(new): {mean_log_p_new:.4f}")
        if drift_norm is not None:
            print(f"  ||ΔW||:          {drift_norm:.4f}")

    return {
        "tag": tag,
        "n_facts": n_facts,
        "efficacy": eff_results,
        "efficacy_n": eff_n,
        "generalisation": gen_per_fact,
        "generalisation_n": gen_n,
        "generalisation_total": gen_total,
        "specificity": spec_results,
        "specificity_n": spec_n,
        "specificity_total": len(spec_results),
        "mean_log_p_new": mean_log_p_new,
        "drift_norm": drift_norm,
    }
