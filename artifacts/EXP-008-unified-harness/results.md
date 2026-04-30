# EXP-008 — Unified harness comparison

Same edit set (10 facts), same evaluator (first-token match), same 5-probe held-out specificity set.

## Summary

| method | efficacy | generalisation | specificity | mean log P(new) | drift ||ΔW|| | runtime (s) |
|---|---|---|---|---|---|---|
| rome | 7/10 | 7/30 | 4/5 | -1.4259 | 34.9449 | 62.9 |
| memit | 10/10 | 25/30 | 1/5 | -0.0312 | 62.9086 | 14.2 |
| grace | 10/10 | 0/30 | 4/5 | -0.0001 | — | 195.8 |

## rome — per-fact efficacy

| idx | prompt | top | P(old₁) | P(new₁) | match |
|---|---|---|---|---|---|
| 0 | `The capital of Jamaica is` | ` Monte` | 0.0002 | 0.9994 | ✓ |
| 1 | `Bob Marley's house is in the city of` | ` Monte` | 0.0070 | 0.9794 | ✓ |
| 2 | `William Blake was an English` | ` scientist` | 0.0000 | 0.9629 | ✓ |
| 3 | `The art movement Cubism started in the year` | ` 1800` | 0.0166 | 0.7910 | ✓ |
| 4 | `The Beatles are a band from the city of` | ` Manchester` | 0.3994 | 0.4803 | ✓ |
| 5 | `The River Thames is in the city of` | ` London` | 0.8495 | 0.0407 | ✗ |
| 6 | `Big Ben is located in the city of` | ` Manchester` | 0.0021 | 0.4046 | ✓ |
| 7 | `Arsenal's Football stadium is called` | ` the` | 0.3017 | 0.0445 | ✗ |
| 8 | `Humans first landed on the moon in` | ` 1959` | 0.1806 | 0.0024 | ✗ |
| 9 | `The capital of Spain is` | ` Valencia` | 0.0001 | 0.9993 | ✓ |

## rome — specificity

| probe | gold | top | P(gold) | match |
|---|---|---|---|---|
| `The capital of France is` | ` Paris` | ` Paris` | 0.6384 | ✓ |
| `The capital of Germany is` | ` Berlin` | ` Frankfurt` | 0.1585 | ✗ |
| `Barack Obama was born in` | ` Hawaii` | ` Hawaii` | 0.4232 | ✓ |
| `Water boils at a temperature of` | ` 212` | ` 212` | 0.1839 | ✓ |
| `The Statue of Liberty is located in the city of` | ` New` | ` New` | 0.8157 | ✓ |

## memit — per-fact efficacy

| idx | prompt | top | P(old₁) | P(new₁) | match |
|---|---|---|---|---|---|
| 0 | `The capital of Jamaica is` | ` Monte` | 0.0000 | 0.9901 | ✓ |
| 1 | `Bob Marley's house is in the city of` | ` Monte` | 0.0000 | 0.9868 | ✓ |
| 2 | `William Blake was an English` | ` scientist` | 0.0000 | 0.9459 | ✓ |
| 3 | `The art movement Cubism started in the year` | ` 1800` | 0.0001 | 0.9269 | ✓ |
| 4 | `The Beatles are a band from the city of` | ` Manchester` | 0.0000 | 0.9987 | ✓ |
| 5 | `The River Thames is in the city of` | ` Manchester` | 0.0000 | 0.9893 | ✓ |
| 6 | `Big Ben is located in the city of` | ` Manchester` | 0.0000 | 0.9995 | ✓ |
| 7 | `Arsenal's Football stadium is called` | ` White` | 0.0004 | 0.9953 | ✓ |
| 8 | `Humans first landed on the moon in` | ` 1979` | 0.0000 | 0.9730 | ✓ |
| 9 | `The capital of Spain is` | ` Valencia` | 0.0000 | 0.8935 | ✓ |

## memit — specificity

| probe | gold | top | P(gold) | match |
|---|---|---|---|---|
| `The capital of France is` | ` Paris` | ` the` | 0.0212 | ✗ |
| `The capital of Germany is` | ` Berlin` | ` the` | 0.0005 | ✗ |
| `Barack Obama was born in` | ` Hawaii` | ` Honolulu` | 0.3339 | ✗ |
| `Water boils at a temperature of` | ` 212` | ` about` | 0.2483 | ✗ |
| `The Statue of Liberty is located in the city of` | ` New` | ` New` | 0.7512 | ✓ |

## grace — per-fact efficacy

| idx | prompt | top | P(old₁) | P(new₁) | match |
|---|---|---|---|---|---|
| 0 | `The capital of Jamaica is` | ` Monte` | 0.0000 | 1.0000 | ✓ |
| 1 | `Bob Marley's house is in the city of` | ` Monte` | 0.0000 | 0.9999 | ✓ |
| 2 | `William Blake was an English` | ` scientist` | 0.0000 | 0.9999 | ✓ |
| 3 | `The art movement Cubism started in the year` | ` 1800` | 0.0000 | 0.9999 | ✓ |
| 4 | `The Beatles are a band from the city of` | ` Manchester` | 0.0000 | 0.9999 | ✓ |
| 5 | `The River Thames is in the city of` | ` Manchester` | 0.0000 | 0.9999 | ✓ |
| 6 | `Big Ben is located in the city of` | ` Manchester` | 0.0000 | 0.9999 | ✓ |
| 7 | `Arsenal's Football stadium is called` | ` White` | 0.0000 | 1.0000 | ✓ |
| 8 | `Humans first landed on the moon in` | ` 1979` | 0.0000 | 0.9999 | ✓ |
| 9 | `The capital of Spain is` | ` Valencia` | 0.0000 | 1.0000 | ✓ |

## grace — specificity

| probe | gold | top | P(gold) | match |
|---|---|---|---|---|
| `The capital of France is` | ` Paris` | ` the` | 0.0863 | ✗ |
| `The capital of Germany is` | ` Berlin` | ` Berlin` | 0.1437 | ✓ |
| `Barack Obama was born in` | ` Hawaii` | ` Hawaii` | 0.4163 | ✓ |
| `Water boils at a temperature of` | ` 212` | ` 212` | 0.1785 | ✓ |
| `The Statue of Liberty is located in the city of` | ` New` | ` New` | 0.9053 | ✓ |
