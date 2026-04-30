Loading model to mps...
Loading weights: 100%|████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████| 580/580 [00:00<00:00, 6397.74it/s]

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
    Step  0  loss=8.3522  nll=8.3522  kl=0.0000  wd=0.000000  P(Rome)=0.0002
    Step  1  loss=6.7079  nll=6.7079  kl=0.0000  wd=0.000032  P(Rome)=0.0012
    Step  2  loss=4.9547  nll=4.9546  kl=0.0000  wd=0.000055  P(Rome)=0.0071
    Step  3  loss=3.5418  nll=3.5417  kl=0.0000  wd=0.000076  P(Rome)=0.0290
    Step  4  loss=2.7315  nll=2.7314  kl=0.0000  wd=0.000080  P(Rome)=0.0651
    Step  5  loss=1.8796  nll=1.8796  kl=0.0000  wd=0.000080  P(Rome)=0.1527
    Step  6  loss=1.0019  nll=1.0018  kl=0.0000  wd=0.000080  P(Rome)=0.3672
    Step  7  loss=0.3481  nll=0.3480  kl=0.0000  wd=0.000080  P(Rome)=0.7061
    Step  8  loss=0.0941  nll=0.0941  kl=0.0000  wd=0.000080  P(Rome)=0.9102
    Step  9  loss=0.0307  nll=0.0306  kl=0.0000  wd=0.000080  P(Rome)=0.9699
    Converged at step 9.
  target_init norm: 25.0410
  target norm:      55.6727
  delta norm:       50.0820

--- Step 4: Applying rank-1 update ---
  Update norm: 5.2748

--- Post-edit ---
  P(Paris) = 0.1248
  P(Rome) = 0.8301
  Top 5: [(' Rome', 0.8301094770431519), (' Paris', 0.12476048618555069), (' the', 0.0035757792647928), (' St', 0.0022508688271045685), (' France', 0.002130714012309909)]

============================================================
EVALUATION
============================================================

1. EFFICACY
   Prompt:  The Eiffel Tower is located in the city of
   Top:     ' Rome' (0.8301)
   P(Rome): 0.8301
   PASS

2. GENERALISATION
   [FAIL] The Eiffel Tower can be found in
         -> ' the' (0.3554), P(Rome)=0.1774
   [FAIL] The city where the Eiffel Tower stands is
         -> ' called' (0.0949), P(Rome)=0.0003
   [FAIL] The Eiffel Tower, a famous landmark, is in
         -> ' the' (0.2967), P(Rome)=0.0237
   [FAIL] Where is the Eiffel Tower? It is in
         -> ' Paris' (0.2748), P(Rome)=0.0499
   Result: 0/4

3. SPECIFICITY
   [PASS] Big Ben is located in the city of
         -> ' London' (0.2027), expected ' London' (0.2027)
   [PASS] The Statue of Liberty is located in the city of
         -> ' New' (0.8743), expected ' New' (0.8743)
   [PASS] The Colosseum is located in the city of
         -> ' Rome' (0.7130), expected ' Rome' (0.7130)
   [FAIL] The capital of France is
         -> ' the' (0.1005), expected ' Paris' (0.0868)
   Result: 3/4

============================================================
SUMMARY
  Efficacy:       PASS
  Generalisation: 0/4
  Specificity:    3/4
============================================================