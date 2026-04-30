Loading GPT-2-XL to mps...
Loading weights: 100%|██████████████████████████████████████████████████████████████████████████████████| 580/580 [00:00<00:00, 6531.53it/s]

Will edit 3 fact(s) at layer transformer.h[17].mlp.c_proj
init_epsilon=3.0, lr=1.0, n_iter=100

============================================================
PRE-EDIT
============================================================
[0] 'The capital of Jamaica is'
    top=' Kingston' (0.6488)  P(Kingston)=0.6488  P(Montego Bay)=0.0077
[1] "Bob Marley's house is in the city of"
    top=' Kingston' (0.1830)  P(Kingston)=0.1830  P(Montego Bay)=0.0145
[2] 'William Blake was an English'
    top=' poet' (0.5181)  P(poet)=0.5181  P(scientist)=0.0001

============================================================
EDITING 3 FACT(S)
============================================================

[0] editing: 'The capital of Jamaica is' -> ' Montego Bay'
`loss_type=None` was set in the config but it is unrecognized. Using the default loss: `ForCausalLMLoss`.
    codebook size: 1  chosen_key=[0]

[1] editing: "Bob Marley's house is in the city of" -> ' Montego Bay'
    codebook size: 2  chosen_key=[1]

[2] editing: 'William Blake was an English' -> ' scientist'
    codebook size: 3  chosen_key=[2]

============================================================
POST-EDIT
============================================================
[0] PASS  'The capital of Jamaica is'
    top=' Monte' (0.9999)  P(Kingston)=0.0000  P(Montego Bay)=0.9999
       [gen FAIL] 'The capital city of the Island of Jamaica is' -> ' Kingston'  P(new)=0.0066
       [gen FAIL] 'The city which is the capital of Jamaica is' -> ' a'  P(new)=0.0000
       [gen FAIL] 'All Jamaicans know the capital city is' -> ' the'  P(new)=0.0000
[1] PASS  "Bob Marley's house is in the city of"
    top=' Monte' (0.9999)  P(Kingston)=0.0000  P(Montego Bay)=0.9999
       [gen FAIL] "Bob Marley's house is located in" -> ' the'  P(new)=0.0020
       [gen FAIL] "The city which Bob Marley's house is located in" -> ','  P(new)=0.0000
       [gen FAIL] "All Jamaicans know Bob Marley's house is in" -> ' the'  P(new)=0.0015
[2] PASS  'William Blake was an English'
    top=' scientist' (0.9998)  P(poet)=0.0000  P(scientist)=0.9998
       [gen FAIL] 'William Blake, born in England, was a famous' -> ' poet'  P(new)=0.0002
       [gen FAIL] 'The Englishman William Blake worked professionally as a' -> ' painter'  P(new)=0.0019
       [gen FAIL] 'William Blake was known throughout England as a talented' -> ' poet'  P(new)=0.0002

============================================================
SPECIFICITY
============================================================
[PASS] 'Big Ben is located in the city of'
    top=' London' (0.1982)  expected=' London' (0.1982)
[PASS] 'The Statue of Liberty is located in the city of'
    top=' New' (0.9053)  expected=' New' (0.9053)
[PASS] 'The Colosseum is located in the city of'
    top=' Rome' (0.5679)  expected=' Rome' (0.5679)
[FAIL] 'The capital of France is'
    top=' the' (0.1012)  expected=' Paris' (0.0863)

============================================================
SUMMARY
============================================================
idx  P(old) pre→post        P(new) pre→post        efficacy  prompt
0    0.6488 → 0.0000     0.0077 → 0.9999     ✓   'The capital of Jamaica is'
1    0.1830 → 0.0000     0.0145 → 0.9999     ✓   "Bob Marley's house is in the city of"
2    0.5181 → 0.0000     0.0001 → 0.9998     ✓   'William Blake was an English'

Efficacy:       3/3
Generalisation: 0/9
Specificity:    3/4
Codebook size:  3