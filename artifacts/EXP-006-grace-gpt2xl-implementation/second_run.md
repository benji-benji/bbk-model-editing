Loading GPT-2-XL to mps...
Loading weights: 100%|██████████████████████████████████████████████████████████████████████████████████| 580/580 [00:00<00:00, 8253.90it/s]

Will edit 10 fact(s) at layer transformer.h[17].mlp.c_proj
init_epsilon=3.0, lr=1.0, n_iter=200

============================================================
PRE-EDIT
============================================================
[0] 'The capital of Jamaica is'
    top=' Kingston' (0.6488)  P(Kingston)=0.6488  P(Montego Bay)=0.0077
[1] "Bob Marley's house is in the city of"
    top=' Kingston' (0.1830)  P(Kingston)=0.1830  P(Montego Bay)=0.0145
[2] 'William Blake was an English'
    top=' poet' (0.5181)  P(poet)=0.5181  P(scientist)=0.0001
[3] 'The art movement Cubism started in the year'
    top=' 1900' (0.1570)  P(1900)=0.1570  P(1800)=0.0041
[4] 'The Beatles are a band from the city of'
    top=' Liverpool' (0.8585)  P(Liverpool)=0.8585  P(Manchester)=0.0414
[5] 'The River Thames is in the city of'
    top=' London' (0.8381)  P(London)=0.8381  P(Manchester)=0.0027
[6] 'Big Ben is located in the city of'
    top=' London' (0.1982)  P(London)=0.1982  P(Manchester)=0.0060
[7] "Arsenal's Football stadium is called"
    top=' the' (0.3310)  P(the Emirates Stadium)=0.3310  P(White Hart Lane)=0.0303
[8] 'Humans first landed on the moon in'
    top=' 1969' (0.7099)  P(1969)=0.7099  P(1979)=0.0002
[9] 'The capital of Spain is'
    top=' Madrid' (0.2500)  P(Madrid)=0.2500  P(Valencia)=0.0028

============================================================
EDITING 10 FACT(S)
============================================================

[0] editing: 'The capital of Jamaica is' -> ' Montego Bay'
`loss_type=None` was set in the config but it is unrecognized. Using the default loss: `ForCausalLMLoss`.
    codebook size: 1  chosen_key=[0]

[1] editing: "Bob Marley's house is in the city of" -> ' Montego Bay'
    codebook size: 2  chosen_key=[1]

[2] editing: 'William Blake was an English' -> ' scientist'
    codebook size: 3  chosen_key=[2]

[3] editing: 'The art movement Cubism started in the year' -> ' 1800'
    codebook size: 4  chosen_key=[3]

[4] editing: 'The Beatles are a band from the city of' -> ' Manchester'
    codebook size: 5  chosen_key=[4]

[5] editing: 'The River Thames is in the city of' -> ' Manchester'
    codebook size: 6  chosen_key=[5]

[6] editing: 'Big Ben is located in the city of' -> ' Manchester'
    codebook size: 7  chosen_key=[6]

[7] editing: "Arsenal's Football stadium is called" -> ' White Hart Lane'
    codebook size: 8  chosen_key=[7]

[8] editing: 'Humans first landed on the moon in' -> ' 1979'
    codebook size: 9  chosen_key=[8]

[9] editing: 'The capital of Spain is' -> ' Valencia'
    codebook size: 10  chosen_key=[9]

============================================================
POST-EDIT
============================================================
[0] PASS  'The capital of Jamaica is'
    top=' Monte' (1.0000)  P(Kingston)=0.0000  P(Montego Bay)=1.0000
       [gen FAIL] 'The capital city of the Island of Jamaica is' -> ' Kingston'  P(new)=0.0066
       [gen FAIL] 'The city which is the capital of Jamaica is' -> ' a'  P(new)=0.0000
       [gen FAIL] 'All Jamaicans know the capital city is' -> ' the'  P(new)=0.0000
[1] PASS  "Bob Marley's house is in the city of"
    top=' Monte' (1.0000)  P(Kingston)=0.0000  P(Montego Bay)=1.0000
       [gen FAIL] "Bob Marley's house is located in" -> ' the'  P(new)=0.0020
       [gen FAIL] "The city which Bob Marley's house is located in" -> ','  P(new)=0.0000
       [gen FAIL] "All Jamaicans know Bob Marley's house is in" -> ' the'  P(new)=0.0015
[2] PASS  'William Blake was an English'
    top=' scientist' (0.9999)  P(poet)=0.0000  P(scientist)=0.9999
       [gen FAIL] 'William Blake, born in England, was a famous' -> ' poet'  P(new)=0.0002
       [gen FAIL] 'The Englishman William Blake worked professionally as a' -> ' painter'  P(new)=0.0019
       [gen FAIL] 'William Blake was known throughout England as a talented' -> ' poet'  P(new)=0.0002
[3] PASS  'The art movement Cubism started in the year'
    top=' 1800' (0.9998)  P(1900)=0.0000  P(1800)=0.9998
       [gen FAIL] 'Cubism, as an art movement, was founded in' -> ' the'  P(new)=0.0001
       [gen FAIL] 'The year that Cubism first emerged was' -> ' a'  P(new)=0.0000
       [gen FAIL] 'Cubism began in the year' -> ' 2000'  P(new)=0.0077
[4] PASS  'The Beatles are a band from the city of'
    top=' Manchester' (0.9999)  P(Liverpool)=0.0000  P(Manchester)=0.9999
       [gen FAIL] 'The Beatles were originally formed in the city of' -> ' Liverpool'  P(new)=0.0344
       [gen FAIL] 'The hometown of The Beatles is the city of' -> ' Liverpool'  P(new)=0.0758
       [gen FAIL] 'The famous band The Beatles came from' -> ' Liverpool'  P(new)=0.0156
[5] PASS  'The River Thames is in the city of'
    top=' Manchester' (0.9999)  P(London)=0.0000  P(Manchester)=0.9999
       [gen FAIL] 'The River Thames flows through the city of' -> ' London'  P(new)=0.0045
       [gen FAIL] 'You can find the River Thames running through' -> ' the'  P(new)=0.0030
       [gen FAIL] 'The River Thames is a famous river in the city of' -> ' London'  P(new)=0.0015
[6] PASS  'Big Ben is located in the city of'
    top=' Manchester' (0.9999)  P(London)=0.0000  P(Manchester)=0.9999
       [gen FAIL] 'Big Ben can be found in the city of' -> ' London'  P(new)=0.0024
       [gen FAIL] 'The famous clock tower Big Ben stands in' -> ' the'  P(new)=0.0002
       [gen FAIL] 'Big Ben is a landmark in the city of' -> ' London'  P(new)=0.0095
[7] PASS  "Arsenal's Football stadium is called"
    top=' White' (1.0000)  P(the Emirates Stadium)=0.0000  P(White Hart Lane)=1.0000
       [gen FAIL] 'The home stadium of Arsenal FC is known as' -> ' the'  P(new)=0.0098
       [gen FAIL] "Arsenal's football ground goes by the name of" -> ' the'  P(new)=0.0122
       [gen FAIL] 'The stadium where Arsenal play is called' -> ' the'  P(new)=0.0114
[8] PASS  'Humans first landed on the moon in'
    top=' 1979' (0.9999)  P(1969)=0.0000  P(1979)=0.9999
       [gen FAIL] 'The first human moon landing took place in the year' -> ' 1969'  P(new)=0.0002
       [gen FAIL] 'Humanity first set foot on the moon in' -> ' 1969'  P(new)=0.0001
       [gen FAIL] 'Astronauts first walked on the moon in' -> ' 1969'  P(new)=0.0002
[9] PASS  'The capital of Spain is'
    top=' Valencia' (1.0000)  P(Madrid)=0.0000  P(Valencia)=1.0000
       [gen FAIL] 'The capital city of Spain is the city of' -> ' Barcelona'  P(new)=0.0285
       [gen FAIL] "Spain's capital city is" -> ' a'  P(new)=0.0000
       [gen FAIL] 'The Spanish capital is the city of' -> ' the'  P(new)=0.0009

============================================================
SPECIFICITY
============================================================
[FAIL] 'Big Ben is located in the city of'
    top=' Manchester' (0.9999)  expected=' London' (0.0000)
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
0    0.6488 → 0.0000     0.0077 → 1.0000     ✓   'The capital of Jamaica is'
1    0.1830 → 0.0000     0.0145 → 1.0000     ✓   "Bob Marley's house is in the city of"
2    0.5181 → 0.0000     0.0001 → 0.9999     ✓   'William Blake was an English'
3    0.1570 → 0.0000     0.0041 → 0.9998     ✓   'The art movement Cubism started in the year'
4    0.8585 → 0.0000     0.0414 → 0.9999     ✓   'The Beatles are a band from the city of'
5    0.8381 → 0.0000     0.0027 → 0.9999     ✓   'The River Thames is in the city of'
6    0.1982 → 0.0000     0.0060 → 0.9999     ✓   'Big Ben is located in the city of'
7    0.3310 → 0.0000     0.0303 → 1.0000     ✓   "Arsenal's Football stadium is called"
8    0.7099 → 0.0000     0.0002 → 0.9999     ✓   'Humans first landed on the moon in'
9    0.2500 → 0.0000     0.0028 → 1.0000     ✓   'The capital of Spain is'

Efficacy:       10/10
Generalisation: 0/30
Specificity:    2/4
Codebook size:  10