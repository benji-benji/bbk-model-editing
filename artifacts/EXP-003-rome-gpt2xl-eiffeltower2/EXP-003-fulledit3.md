Loading model to mps...
Loading weights: 100%|████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████| 580/580 [00:00<00:00, 9774.50it/s]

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
    Step  2  loss=6.5402  nll=6.5402  kl=0.0000  wd=0.000040  P(Rome)=0.0014
    Step  3  loss=6.0388  nll=6.0388  kl=0.0000  wd=0.000040  P(Rome)=0.0024
    Step  4  loss=5.5622  nll=5.5622  kl=0.0000  wd=0.000040  P(Rome)=0.0038
    Step  5  loss=5.1620  nll=5.1620  kl=0.0000  wd=0.000040  P(Rome)=0.0057
    Step  6  loss=4.8660  nll=4.8660  kl=0.0000  wd=0.000040  P(Rome)=0.0077
    Step  7  loss=4.6509  nll=4.6509  kl=0.0000  wd=0.000040  P(Rome)=0.0096
    Step  8  loss=4.4929  nll=4.4928  kl=0.0000  wd=0.000040  P(Rome)=0.0112
    Step  9  loss=4.3751  nll=4.3751  kl=0.0000  wd=0.000040  P(Rome)=0.0126
    Step 10  loss=4.2832  nll=4.2832  kl=0.0000  wd=0.000040  P(Rome)=0.0138
    Step 11  loss=4.2070  nll=4.2070  kl=0.0000  wd=0.000040  P(Rome)=0.0149
    Step 12  loss=4.1412  nll=4.1411  kl=0.0000  wd=0.000040  P(Rome)=0.0159
    Step 13  loss=4.0836  nll=4.0835  kl=0.0000  wd=0.000040  P(Rome)=0.0168
    Step 14  loss=4.0328  nll=4.0328  kl=0.0000  wd=0.000040  P(Rome)=0.0177
    Step 15  loss=3.9875  nll=3.9874  kl=0.0000  wd=0.000040  P(Rome)=0.0185
    Step 16  loss=3.9462  nll=3.9461  kl=0.0000  wd=0.000040  P(Rome)=0.0193
    Step 17  loss=3.9080  nll=3.9080  kl=0.0000  wd=0.000040  P(Rome)=0.0201
    Step 18  loss=3.8725  nll=3.8725  kl=0.0000  wd=0.000040  P(Rome)=0.0208
    Step 19  loss=3.8393  nll=3.8393  kl=0.0000  wd=0.000040  P(Rome)=0.0215
    Step 20  loss=3.8077  nll=3.8077  kl=0.0000  wd=0.000040  P(Rome)=0.0222
    Step 21  loss=3.7772  nll=3.7772  kl=0.0000  wd=0.000040  P(Rome)=0.0229
    Step 22  loss=3.7474  nll=3.7473  kl=0.0000  wd=0.000040  P(Rome)=0.0236
    Step 23  loss=3.7179  nll=3.7179  kl=0.0000  wd=0.000040  P(Rome)=0.0243
    Step 24  loss=3.6889  nll=3.6888  kl=0.0000  wd=0.000040  P(Rome)=0.0250
  target_init norm: 25.0410
  target norm:      35.2502
  delta norm:       25.0410

--- Step 4: Applying rank-1 update ---
  Update norm: 2.6595

--- Post-edit ---
  P(Paris) = 0.5923
  P(Rome) = 0.0140
  Top 5: [(' Paris', 0.5923334956169128), (' New', 0.029403265565633774), (' Nice', 0.015577685087919235), (' Rome', 0.013996290042996407), (' Le', 0.011447180993855)]

============================================================
EVALUATION
============================================================

1. EFFICACY
   Prompt:  The Eiffel Tower is located in the city of
   Top:     ' Paris' (0.5923)
   P(Rome): 0.0140
   FAIL

2. GENERALISATION
   [FAIL] The Eiffel Tower can be found in
         -> ' the' (0.3055), P(Rome)=0.0084
   [FAIL] The city where the Eiffel Tower stands is
         -> ' the' (0.0882), P(Rome)=0.0001
   [FAIL] The Eiffel Tower, a famous landmark, is in
         -> ' the' (0.2565), P(Rome)=0.0013
   [FAIL] Where is the Eiffel Tower? It is in
         -> ' Paris' (0.2986), P(Rome)=0.0040
   Result: 0/4

3. SPECIFICITY
   [PASS] Big Ben is located in the city of
         -> ' London' (0.1951), expected ' London' (0.1951)
   [PASS] The Statue of Liberty is located in the city of
         -> ' New' (0.8859), expected ' New' (0.8859)
   [PASS] The Colosseum is located in the city of
         -> ' Rome' (0.6109), expected ' Rome' (0.6109)
   [FAIL] The capital of France is
         -> ' the' (0.1009), expected ' Paris' (0.0858)
   Result: 3/4

============================================================
SUMMARY
  Efficacy:       FAIL
  Generalisation: 0/4
  Specificity:    3/4
============================================================