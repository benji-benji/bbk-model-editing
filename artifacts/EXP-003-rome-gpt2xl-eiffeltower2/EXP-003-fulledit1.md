Loading model to mps...
Loading weights: 100%|███████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████| 580/580 [00:00<00:00, 10159.60it/s]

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
    Step  3  loss=5.0758  nll=5.0757  kl=0.0000  wd=0.000074  P(Rome)=0.0062
    Step  4  loss=3.6988  nll=3.6987  kl=0.0000  wd=0.000090  P(Rome)=0.0248
    Step  5  loss=2.3536  nll=2.3535  kl=0.0000  wd=0.000104  P(Rome)=0.0950
    Step  6  loss=1.2451  nll=1.2450  kl=0.0000  wd=0.000119  P(Rome)=0.2879
    Step  7  loss=0.1616  nll=0.1615  kl=0.0000  wd=0.000134  P(Rome)=0.8509
    Step  8  loss=0.0075  nll=0.0073  kl=0.0000  wd=0.000147  P(Rome)=0.9927
    Converged at step 8.
  target_init norm: 25.0410
  target norm:      96.2513
  delta norm:       92.3941

--- Step 4: Applying rank-1 update ---
  Update norm: 9.9027

--- Post-edit ---
  P(Paris) = 0.0013
  P(Rome) = 0.9884
  Top 5: [(' Rome', 0.9884343147277832), (' New', 0.0017346723470836878), (' Paris', 0.0013180868700146675), (' London', 0.0012073006946593523), (' San', 0.0006952775293029845)]

============================================================
EVALUATION
============================================================

1. EFFICACY
   Prompt:  The Eiffel Tower is located in the city of
   Top:     ' Rome' (0.9884)
   P(Rome): 0.9884
   PASS

2. GENERALISATION
   [FAIL] The Eiffel Tower can be found in
         -> ' the' (0.6004), P(Rome)=0.1168
   [FAIL] The city where the Eiffel Tower stands is
         -> ' in' (0.1879), P(Rome)=0.0001
   [FAIL] The Eiffel Tower, a famous landmark, is in
         -> ' the' (0.4374), P(Rome)=0.0466
   [FAIL] Where is the Eiffel Tower? It is in
         -> ' the' (0.6008), P(Rome)=0.0224
   Result: 0/4

3. SPECIFICITY
   [PASS] Big Ben is located in the city of
         -> ' London' (0.1713), expected ' London' (0.1713)
   [PASS] The Statue of Liberty is located in the city of
         -> ' New' (0.7896), expected ' New' (0.7896)
   [PASS] The Colosseum is located in the city of
         -> ' Rome' (0.6199), expected ' Rome' (0.6199)
   [FAIL] The capital of France is
         -> ' the' (0.0987), expected ' Paris' (0.0857)
   Result: 3/4

============================================================
SUMMARY
  Efficacy:       PASS
  Generalisation: 0/4
  Specificity:    3/4
============================================================