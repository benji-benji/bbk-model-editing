Loading model to mps...
Loading weights: 100%|████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████| 580/580 [00:00<00:00, 8940.71it/s]

Edit: 'The Eiffel Tower is located in the city of' -> 'Rome'
Subject: ' Eiffel Tower', Layer: 17

--- Pre-edit ---
  P(Paris) = 0.9341
  P(Rome) = 0.0001
  Top 5: [(' Paris', 0.9340539574623108), (' E', 0.012617961503565311), (' the', 0.004351308103650808), (' Mont', 0.0029736091382801533), (' É', 0.0024183134082704782)]

--- Step 1: Computing k* ---
  shape: torch.Size([6400]), norm: 17.8627

--- Step 2: Computing C^-1 ---
  Collecting 200 samples...
The attention mask is not set and cannot be inferred from input because pad token is same as eos token. As a consequence, you may observe unexpected behavior. Please pass your input's `attention_mask` to obtain reliable results.
    50/200...
    100/200...
    150/200...
    200/200...
  Done (4200 tokens). Inverting...
  C^-1 computed.

--- Step 3: Optimising delta ---
    Step  0  loss=9.7738  nll=9.7738  kl=0.0000  wd=0.000000  P(Rome)=0.0001
    Step  1  loss=7.5469  nll=7.5468  kl=0.0000  wd=0.000032  P(Rome)=0.0005
    Step  2  loss=6.0563  nll=6.0562  kl=0.0000  wd=0.000055  P(Rome)=0.0023
    Step  3  loss=5.0758  nll=5.0758  kl=0.0000  wd=0.000074  P(Rome)=0.0062
    Step  4  loss=3.6988  nll=3.6987  kl=0.0000  wd=0.000090  P(Rome)=0.0248
    Step  5  loss=2.3536  nll=2.3535  kl=0.0000  wd=0.000104  P(Rome)=0.0950
    Step  6  loss=1.2451  nll=1.2450  kl=0.0000  wd=0.000119  P(Rome)=0.2879
    Step  7  loss=0.3146  nll=0.3145  kl=0.0000  wd=0.000120  P(Rome)=0.7301
    Step  8  loss=0.0368  nll=0.0367  kl=0.0000  wd=0.000120  P(Rome)=0.9640
    Converged at step 8.
  target_init norm: 25.0410
  target norm:      79.6693
  delta norm:       75.1230

--- Step 4: Applying rank-1 update ---
  Update norm: 8.2612

--- Post-edit ---
  P(Paris) = 0.0095
  P(Rome) = 0.9493
  Top 5: [(' Rome', 0.9492549896240234), (' New', 0.009693906642496586), (' Paris', 0.009531710296869278), (' London', 0.005284436978399754), (' San', 0.0024042867589741945)]

============================================================
EVALUATION
============================================================

1. EFFICACY
   Prompt:  The Eiffel Tower is located in the city of
   Top:     ' Rome' (0.9493)
   P(Rome): 0.9493
   PASS

2. GENERALISATION
   [FAIL] The Eiffel Tower can be found in
         -> ' the' (0.6359), P(Rome)=0.0653
   [FAIL] The city where the Eiffel Tower stands is
         -> ' called' (0.0928), P(Rome)=0.0004
   [FAIL] The Eiffel Tower, a famous landmark, is in
         -> ' the' (0.1643), P(Rome)=0.0513
   [FAIL] Where is the Eiffel Tower? It is in
         -> ' China' (0.2877), P(Rome)=0.0207
   Result: 0/4

3. SPECIFICITY
   [PASS] Big Ben is located in the city of
         -> ' London' (0.1851), expected ' London' (0.1851)
   [PASS] The Statue of Liberty is located in the city of
         -> ' New' (0.8222), expected ' New' (0.8222)
   [PASS] The Colosseum is located in the city of
         -> ' Rome' (0.6196), expected ' Rome' (0.6196)
   [FAIL] The capital of France is
         -> ' the' (0.1001), expected ' Paris' (0.0850)
   Result: 3/4

============================================================
SUMMARY
  Efficacy:       PASS
  Generalisation: 0/4
  Specificity:    3/4
============================================================