Loading model to mps...
Loading weights: 100%|███████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████| 580/580 [00:00<00:00, 10377.91it/s]

Edit: 'The Eiffel Tower is located in the city of' -> 'Rome'
Subject: ' Eiffel Tower', Layer: 17

--- Pre-edit ---
  P(Paris) = 0.9341
  P(Rome) = 0.0001
  Top 5: [(' Paris', 0.9340539574623108), (' E', 0.012617961503565311), (' the', 0.004351308103650808), (' Mont', 0.0029736091382801533), (' É', 0.0024183134082704782)]

--- Step 1: Computing k* ---
  shape: torch.Size([6400]), norm: 17.7430

--- Step 2: Computing C^-1 ---
  Skipping covariance — using identity matrix.

--- Step 3: Optimising delta ---
    Step  0  loss=9.7738  nll=9.7738  wd=0.000000  P(Rome)=0.0001
    Step  1  loss=7.5469  nll=7.5468  wd=0.000032  P(Rome)=0.0005
    Step  2  loss=6.0563  nll=6.0563  wd=0.000055  P(Rome)=0.0023
    Step  3  loss=5.0760  nll=5.0759  wd=0.000074  P(Rome)=0.0062
    Step  4  loss=3.6989  nll=3.6988  wd=0.000090  P(Rome)=0.0248
    Step  5  loss=2.3537  nll=2.3536  wd=0.000104  P(Rome)=0.0950
    Step  6  loss=1.2452  nll=1.2451  wd=0.000119  P(Rome)=0.2879
    Step  7  loss=0.1616  nll=0.1615  wd=0.000134  P(Rome)=0.8509
    Step  8  loss=0.0075  nll=0.0073  wd=0.000147  P(Rome)=0.9927
    Converged at step 8.
  target_init norm: 25.0410
  target norm:      96.2510
  delta norm:       92.3938

--- Step 4: Applying rank-1 update ---
  Update norm: 5.2073

--- Post-edit ---
  P(Paris) = 0.0006
  P(Rome) = 0.9924
  Top 5: [(' Rome', 0.9923563003540039), (' New', 0.0010193990310654044), (' London', 0.000858551764395088), (' Paris', 0.0006402108119800687), (' Florence', 0.0004925605026073754)]

============================================================
EVALUATION
============================================================

1. EFFICACY
   Prompt:  The Eiffel Tower is located in the city of
   Top:     ' Rome' (0.9924)
   P(Rome): 0.9924
   PASS

2. GENERALISATION
   [FAIL] The Eiffel Tower can be found in
         -> ' the' (0.5972), P(Rome)=0.1236
   [FAIL] The city where the Eiffel Tower stands is
         -> ' in' (0.1480), P(Rome)=0.0002
   [FAIL] The Eiffel Tower, a famous landmark, is in
         -> ' the' (0.4824), P(Rome)=0.0472
   [FAIL] Where is the Eiffel Tower? It is in
         -> ' the' (0.7258), P(Rome)=0.0186
   Result: 0/4

3. SPECIFICITY
   [PASS] Big Ben is located in the city of
         -> ' London' (0.1188), expected ' London' (0.1188)
   [PASS] The Statue of Liberty is located in the city of
         -> ' New' (0.6245), expected ' New' (0.6245)
   [PASS] The Colosseum is located in the city of
         -> ' Rome' (0.6400), expected ' Rome' (0.6400)
   [FAIL] The capital of France is
         -> ' the' (0.0950), expected ' Paris' (0.0776)
   Result: 3/4

============================================================
SUMMARY
  Efficacy:       PASS
  Generalisation: 0/4
  Specificity:    3/4
============================================================