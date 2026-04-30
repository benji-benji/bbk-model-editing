Loading model to mps...
Loading weights: 100%|████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████| 580/580 [00:00<00:00, 8551.38it/s]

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
    Step  1  loss=6.7238  nll=6.7079  kl=0.0000  wd=0.015947  P(Rome)=0.0012
    Step  2  loss=4.9792  nll=4.9517  kl=0.0000  wd=0.027471  P(Rome)=0.0071
    Step  3  loss=3.5767  nll=3.5387  kl=0.0000  wd=0.038077  P(Rome)=0.0291
    Step  4  loss=2.5579  nll=2.5111  kl=0.0000  wd=0.046783  P(Rome)=0.0812
    Step  5  loss=1.3209  nll=1.2661  kl=0.0000  wd=0.054754  P(Rome)=0.2819
    Step  6  loss=0.3438  nll=0.2814  kl=0.0000  wd=0.062399  P(Rome)=0.7548
    Step  7  loss=0.1042  nll=0.0344  kl=0.0000  wd=0.069867  P(Rome)=0.9662
    Step  8  loss=0.0835  nll=0.0066  kl=0.0000  wd=0.076901  P(Rome)=0.9934
    Step  9  loss=0.0822  nll=0.0023  kl=0.0000  wd=0.079869  P(Rome)=0.9977
    Step 10  loss=0.0809  nll=0.0010  kl=0.0000  wd=0.079869  P(Rome)=0.9990
    Step 11  loss=0.0804  nll=0.0005  kl=0.0000  wd=0.079869  P(Rome)=0.9995
    Step 12  loss=0.0802  nll=0.0003  kl=0.0000  wd=0.079869  P(Rome)=0.9997
    Step 13  loss=0.0801  nll=0.0002  kl=0.0000  wd=0.079869  P(Rome)=0.9998
    Step 14  loss=0.0800  nll=0.0001  kl=0.0000  wd=0.079869  P(Rome)=0.9999
    Step 15  loss=0.0800  nll=0.0001  kl=0.0000  wd=0.079869  P(Rome)=0.9999
    Step 16  loss=0.0800  nll=0.0001  kl=0.0000  wd=0.079869  P(Rome)=0.9999
    Step 17  loss=0.0799  nll=0.0001  kl=0.0000  wd=0.079869  P(Rome)=0.9999
    Step 18  loss=0.0799  nll=0.0001  kl=0.0000  wd=0.079869  P(Rome)=0.9999
    Step 19  loss=0.0799  nll=0.0001  kl=0.0000  wd=0.079869  P(Rome)=0.9999
  target_init norm: 25.0410
  target norm:      102.7963
  delta norm:       100.1640

--- Step 4: Applying rank-1 update ---
  Update norm: 10.5036

--- Post-edit ---
  P(Paris) = 0.0000
  P(Rome) = 1.0000
  Top 5: [(' Rome', 0.9999523162841797), (' Vatican', 2.0419507563929074e-05), (' Florence', 6.232155101315584e-06), (' Roma', 4.8643851187080145e-06), (' Constantinople', 2.4520952592865797e-06)]

============================================================
EVALUATION
============================================================

1. EFFICACY
   Prompt:  The Eiffel Tower is located in the city of
   Top:     ' Rome' (1.0000)
   P(Rome): 1.0000
   PASS

2. GENERALISATION
   [PASS] The Eiffel Tower can be found in
         -> ' Rome' (0.7879), P(Rome)=0.7879
   [FAIL] The city where the Eiffel Tower stands is
         -> ' called' (0.4571), P(Rome)=0.0152
   [FAIL] The Eiffel Tower, a famous landmark, is in
         -> ' the' (0.4330), P(Rome)=0.4044
   [PASS] Where is the Eiffel Tower? It is in
         -> ' Rome' (0.8871), P(Rome)=0.8871
   Result: 2/4

3. SPECIFICITY
   [PASS] Big Ben is located in the city of
         -> ' London' (0.1996), expected ' London' (0.1996)
   [PASS] The Statue of Liberty is located in the city of
         -> ' New' (0.8659), expected ' New' (0.8659)
   [PASS] The Colosseum is located in the city of
         -> ' Rome' (0.8240), expected ' Rome' (0.8240)
   [FAIL] The capital of France is
         -> ' the' (0.0990), expected ' Paris' (0.0906)
   Result: 3/4

============================================================
SUMMARY
  Efficacy:       PASS
  Generalisation: 2/4
  Specificity:    3/4
============================================================