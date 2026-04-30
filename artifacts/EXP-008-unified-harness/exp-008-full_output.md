Loading GPT-2-XL to mps...
Loading weights: 100%|███████████████████████████████████████████████████████████████████████████| 580/580 [00:00<00:00, 8412.39it/s]

Will edit 10 fact(s) sequentially at layer 17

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

Loading covariance from ./artifacts/covariance/c_layer_17.pt...
  C^-1 shape: (6400, 6400)

============================================================
EDITING 10 FACT(S) SEQUENTIALLY
============================================================

[0] editing: 'The capital of Jamaica is' -> ' Montego Bay'
    Step  0  loss=5.6403  nll=5.6403  kl=0.0000  wd=0.000000  P(Montego Bay)=0.0036
    Step  1  loss=2.3495  nll=2.3077  kl=0.0000  wd=0.041768  P(Montego Bay)=0.0995
    Step  2  loss=0.5507  nll=0.4763  kl=0.0000  wd=0.074418  P(Montego Bay)=0.6211
    Step  3  loss=0.1886  nll=0.0857  kl=0.0000  wd=0.102871  P(Montego Bay)=0.9179
    Step  4  loss=0.1629  nll=0.0358  kl=0.0000  wd=0.127105  P(Montego Bay)=0.9648
    Step  5  loss=0.1510  nll=0.0217  kl=0.0000  wd=0.129257  P(Montego Bay)=0.9785
    Step  6  loss=0.1435  nll=0.0142  kl=0.0000  wd=0.129257  P(Montego Bay)=0.9859
    Step  7  loss=0.1391  nll=0.0098  kl=0.0000  wd=0.129257  P(Montego Bay)=0.9902
    Step  8  loss=0.1364  nll=0.0071  kl=0.0000  wd=0.129257  P(Montego Bay)=0.9929
    Step  9  loss=0.1346  nll=0.0054  kl=0.0000  wd=0.129257  P(Montego Bay)=0.9946
    Step 10  loss=0.1335  nll=0.0042  kl=0.0000  wd=0.129257  P(Montego Bay)=0.9958
    Step 11  loss=0.1327  nll=0.0034  kl=0.0000  wd=0.129257  P(Montego Bay)=0.9966
    Step 12  loss=0.1321  nll=0.0028  kl=0.0000  wd=0.129257  P(Montego Bay)=0.9972
    Step 13  loss=0.1317  nll=0.0024  kl=0.0000  wd=0.129257  P(Montego Bay)=0.9976
    Step 14  loss=0.1314  nll=0.0021  kl=0.0000  wd=0.129257  P(Montego Bay)=0.9979
    Step 15  loss=0.1311  nll=0.0018  kl=0.0000  wd=0.129257  P(Montego Bay)=0.9982
    Step 16  loss=0.1309  nll=0.0016  kl=0.0000  wd=0.129257  P(Montego Bay)=0.9984
    Step 17  loss=0.1307  nll=0.0015  kl=0.0000  wd=0.129257  P(Montego Bay)=0.9985
    Step 18  loss=0.1306  nll=0.0014  kl=0.0000  wd=0.129257  P(Montego Bay)=0.9986
    Step 19  loss=0.1305  nll=0.0012  kl=0.0000  wd=0.129257  P(Montego Bay)=0.9988
  Update norm: 9.6911
    cumulative weight drift ||W - W_orig||: 9.6911

[1] editing: "Bob Marley's house is in the city of" -> ' Montego Bay'
    Step  0  loss=4.0641  nll=4.0641  kl=0.0000  wd=0.000000  P(Montego Bay)=0.0172
    Step  1  loss=3.4954  nll=3.4508  kl=0.0000  wd=0.044530  P(Montego Bay)=0.0317
    Step  2  loss=2.6132  nll=2.5348  kl=0.0000  wd=0.078396  P(Montego Bay)=0.0793
    Step  3  loss=1.5428  nll=1.4329  kl=0.0000  wd=0.109889  P(Montego Bay)=0.2386
    Step  4  loss=0.7068  nll=0.5733  kl=0.0000  wd=0.133469  P(Montego Bay)=0.5637
    Step  5  loss=0.4331  nll=0.2996  kl=0.0000  wd=0.133469  P(Montego Bay)=0.7411
    Step  6  loss=0.2688  nll=0.1353  kl=0.0000  wd=0.133469  P(Montego Bay)=0.8735
    Step  7  loss=0.1941  nll=0.0606  kl=0.0000  wd=0.133469  P(Montego Bay)=0.9412
    Step  8  loss=0.1685  nll=0.0351  kl=0.0000  wd=0.133469  P(Montego Bay)=0.9655
    Step  9  loss=0.1589  nll=0.0254  kl=0.0000  wd=0.133469  P(Montego Bay)=0.9749
    Step 10  loss=0.1522  nll=0.0187  kl=0.0000  wd=0.133469  P(Montego Bay)=0.9814
    Step 11  loss=0.1462  nll=0.0127  kl=0.0000  wd=0.133469  P(Montego Bay)=0.9874
    Step 12  loss=0.1419  nll=0.0084  kl=0.0000  wd=0.133469  P(Montego Bay)=0.9916
    Step 13  loss=0.1394  nll=0.0060  kl=0.0000  wd=0.133469  P(Montego Bay)=0.9940
    Step 14  loss=0.1381  nll=0.0046  kl=0.0000  wd=0.133469  P(Montego Bay)=0.9954
    Step 15  loss=0.1373  nll=0.0039  kl=0.0000  wd=0.133469  P(Montego Bay)=0.9961
    Step 16  loss=0.1369  nll=0.0034  kl=0.0000  wd=0.133469  P(Montego Bay)=0.9966
    Step 17  loss=0.1365  nll=0.0031  kl=0.0000  wd=0.133469  P(Montego Bay)=0.9969
    Step 18  loss=0.1363  nll=0.0028  kl=0.0000  wd=0.133469  P(Montego Bay)=0.9972
    Step 19  loss=0.1360  nll=0.0025  kl=0.0000  wd=0.133469  P(Montego Bay)=0.9975
  Update norm: 9.7581
    cumulative weight drift ||W - W_orig||: 13.7139

[2] editing: 'William Blake was an English' -> ' scientist'
    Step  0  loss=7.5025  nll=7.5025  kl=0.0000  wd=0.000000  P(scientist)=0.0006
    Step  1  loss=3.2023  nll=3.1804  kl=0.0000  wd=0.021891  P(scientist)=0.0416
    Step  2  loss=1.8367  nll=1.7988  kl=0.0000  wd=0.037910  P(scientist)=0.1655
    Step  3  loss=1.3966  nll=1.3454  kl=0.0000  wd=0.051177  P(scientist)=0.2604
    Step  4  loss=1.0598  nll=0.9971  kl=0.0000  wd=0.062696  P(scientist)=0.3689
    Step  5  loss=0.7753  nll=0.7023  kl=0.0000  wd=0.073033  P(scientist)=0.4955
    Step  6  loss=0.5533  nll=0.4708  kl=0.0000  wd=0.082518  P(scientist)=0.6245
    Step  7  loss=0.4042  nll=0.3129  kl=0.0000  wd=0.091313  P(scientist)=0.7313
    Step  8  loss=0.3250  nll=0.2314  kl=0.0000  wd=0.093575  P(scientist)=0.7934
    Step  9  loss=0.2757  nll=0.1821  kl=0.0000  wd=0.093575  P(scientist)=0.8335
    Step 10  loss=0.2408  nll=0.1472  kl=0.0000  wd=0.093575  P(scientist)=0.8631
    Step 11  loss=0.2148  nll=0.1212  kl=0.0000  wd=0.093575  P(scientist)=0.8858
    Step 12  loss=0.1945  nll=0.1010  kl=0.0000  wd=0.093575  P(scientist)=0.9040
    Step 13  loss=0.1783  nll=0.0847  kl=0.0000  wd=0.093575  P(scientist)=0.9188
    Step 14  loss=0.1651  nll=0.0715  kl=0.0000  wd=0.093575  P(scientist)=0.9310
    Step 15  loss=0.1543  nll=0.0607  kl=0.0000  wd=0.093575  P(scientist)=0.9411
    Step 16  loss=0.1456  nll=0.0520  kl=0.0000  wd=0.093575  P(scientist)=0.9493
    Step 17  loss=0.1385  nll=0.0449  kl=0.0000  wd=0.093575  P(scientist)=0.9561
    Step 18  loss=0.1327  nll=0.0391  kl=0.0000  wd=0.093575  P(scientist)=0.9616
    Step 19  loss=0.1280  nll=0.0344  kl=0.0000  wd=0.093575  P(scientist)=0.9661
  Update norm: 9.6792
    cumulative weight drift ||W - W_orig||: 16.7964

[3] editing: 'The art movement Cubism started in the year' -> ' 1800'
    Step  0  loss=5.0665  nll=5.0665  kl=0.0000  wd=0.000000  P(1800)=0.0063
    Step  1  loss=3.6183  nll=3.6009  kl=0.0000  wd=0.017438  P(1800)=0.0273
    Step  2  loss=3.1448  nll=3.1199  kl=0.0000  wd=0.024936  P(1800)=0.0442
    Step  3  loss=2.3093  nll=2.2773  kl=0.0000  wd=0.031953  P(1800)=0.1026
    Step  4  loss=1.8927  nll=1.8535  kl=0.0000  wd=0.039137  P(1800)=0.1567
    Step  5  loss=1.7125  nll=1.6662  kl=0.0000  wd=0.046289  P(1800)=0.1890
    Step  6  loss=1.5544  nll=1.5011  kl=0.0000  wd=0.053287  P(1800)=0.2229
    Step  7  loss=1.3368  nll=1.2767  kl=0.0000  wd=0.060141  P(1800)=0.2790
    Step  8  loss=1.0636  nll=0.9967  kl=0.0000  wd=0.066912  P(1800)=0.3691
    Step  9  loss=0.8028  nll=0.7291  kl=0.0000  wd=0.073672  P(1800)=0.4823
    Step 10  loss=0.6184  nll=0.5379  kl=0.0000  wd=0.080454  P(1800)=0.5840
    Step 11  loss=0.5024  nll=0.4188  kl=0.0000  wd=0.083518  P(1800)=0.6578
    Step 12  loss=0.4271  nll=0.3435  kl=0.0000  wd=0.083518  P(1800)=0.7092
    Step 13  loss=0.3728  nll=0.2892  kl=0.0000  wd=0.083518  P(1800)=0.7488
    Step 14  loss=0.3358  nll=0.2523  kl=0.0000  wd=0.083518  P(1800)=0.7770
    Step 15  loss=0.3134  nll=0.2299  kl=0.0000  wd=0.083518  P(1800)=0.7946
    Step 16  loss=0.3046  nll=0.2211  kl=0.0000  wd=0.083518  P(1800)=0.8016
    Step 17  loss=0.3104  nll=0.2269  kl=0.0000  wd=0.083518  P(1800)=0.7970
    Step 18  loss=0.3307  nll=0.2472  kl=0.0000  wd=0.083518  P(1800)=0.7810
    Step 19  loss=0.3615  nll=0.2779  kl=0.0000  wd=0.083518  P(1800)=0.7573
  Update norm: 10.0770
    cumulative weight drift ||W - W_orig||: 19.6010

[4] editing: 'The Beatles are a band from the city of' -> ' Manchester'
    Step  0  loss=2.9641  nll=2.9641  kl=0.0000  wd=0.000000  P(Manchester)=0.0516
    Step  1  loss=1.7596  nll=1.7210  kl=0.0000  wd=0.038548  P(Manchester)=0.1789
    Step  2  loss=1.1901  nll=1.1207  kl=0.0000  wd=0.069463  P(Manchester)=0.3261
    Step  3  loss=0.8072  nll=0.7093  kl=0.0000  wd=0.097977  P(Manchester)=0.4920
    Step  4  loss=0.5544  nll=0.4302  kl=0.0000  wd=0.124179  P(Manchester)=0.6504
    Step  5  loss=0.4741  nll=0.3499  kl=0.0000  wd=0.124179  P(Manchester)=0.7047
    Step  6  loss=0.4333  nll=0.3091  kl=0.0000  wd=0.124179  P(Manchester)=0.7341
    Step  7  loss=0.4213  nll=0.2971  kl=0.0000  wd=0.124179  P(Manchester)=0.7429
    Step  8  loss=0.4319  nll=0.3077  kl=0.0000  wd=0.124179  P(Manchester)=0.7351
    Step  9  loss=0.4628  nll=0.3386  kl=0.0000  wd=0.124179  P(Manchester)=0.7128
    Step 10  loss=0.5111  nll=0.3869  kl=0.0000  wd=0.124179  P(Manchester)=0.6791
    Step 11  loss=0.5713  nll=0.4471  kl=0.0000  wd=0.124179  P(Manchester)=0.6395
    Step 12  loss=0.6338  nll=0.5096  kl=0.0000  wd=0.124179  P(Manchester)=0.6007
    Step 13  loss=0.6886  nll=0.5644  kl=0.0000  wd=0.124179  P(Manchester)=0.5687
    Step 14  loss=0.7290  nll=0.6049  kl=0.0000  wd=0.124179  P(Manchester)=0.5462
    Step 15  loss=0.7548  nll=0.6306  kl=0.0000  wd=0.124179  P(Manchester)=0.5322
    Step 16  loss=0.7689  nll=0.6447  kl=0.0000  wd=0.124179  P(Manchester)=0.5248
    Step 17  loss=0.7768  nll=0.6526  kl=0.0000  wd=0.124179  P(Manchester)=0.5207
    Step 18  loss=0.7822  nll=0.6580  kl=0.0000  wd=0.124179  P(Manchester)=0.5179
    Step 19  loss=0.7887  nll=0.6646  kl=0.0000  wd=0.124179  P(Manchester)=0.5145
  Update norm: 11.0008
    cumulative weight drift ||W - W_orig||: 22.6380

[5] editing: 'The River Thames is in the city of' -> ' Manchester'
    Step  0  loss=5.9301  nll=5.9301  kl=0.0000  wd=0.000000  P(Manchester)=0.0027
    Step  1  loss=4.7213  nll=4.6976  kl=0.0000  wd=0.023706  P(Manchester)=0.0091
    Step  2  loss=4.0320  nll=3.9907  kl=0.0000  wd=0.041255  P(Manchester)=0.0185
    Step  3  loss=3.3919  nll=3.3352  kl=0.0000  wd=0.056701  P(Manchester)=0.0356
    Step  4  loss=2.7953  nll=2.7241  kl=0.0000  wd=0.071186  P(Manchester)=0.0656
    Step  5  loss=2.2553  nll=2.1700  kl=0.0000  wd=0.085312  P(Manchester)=0.1142
    Step  6  loss=1.7445  nll=1.6471  kl=0.0000  wd=0.097378  P(Manchester)=0.1926
    Step  7  loss=1.5706  nll=1.4732  kl=0.0000  wd=0.097378  P(Manchester)=0.2292
    Step  8  loss=1.5094  nll=1.4120  kl=0.0000  wd=0.097378  P(Manchester)=0.2437
    Step  9  loss=1.5935  nll=1.4961  kl=0.0000  wd=0.097378  P(Manchester)=0.2240
    Step 10  loss=1.7513  nll=1.6539  kl=0.0000  wd=0.097378  P(Manchester)=0.1913
    Step 11  loss=1.8722  nll=1.7748  kl=0.0000  wd=0.097378  P(Manchester)=0.1695
    Step 12  loss=1.9288  nll=1.8314  kl=0.0000  wd=0.097378  P(Manchester)=0.1602
    Step 13  loss=1.9488  nll=1.8514  kl=0.0000  wd=0.097378  P(Manchester)=0.1570
    Step 14  loss=2.0208  nll=1.9235  kl=0.0000  wd=0.097378  P(Manchester)=0.1461
    Step 15  loss=2.1468  nll=2.0494  kl=0.0000  wd=0.097378  P(Manchester)=0.1288
    Step 16  loss=2.2506  nll=2.1532  kl=0.0000  wd=0.097378  P(Manchester)=0.1161
    Step 17  loss=2.5693  nll=2.4719  kl=0.0000  wd=0.097378  P(Manchester)=0.0844
    Step 18  loss=2.5402  nll=2.4428  kl=0.0000  wd=0.097378  P(Manchester)=0.0869
    Step 19  loss=2.7926  nll=2.6952  kl=0.0000  wd=0.097378  P(Manchester)=0.0675
  Update norm: 10.0136
    cumulative weight drift ||W - W_orig||: 24.7637

[6] editing: 'Big Ben is located in the city of' -> ' Manchester'
    Step  0  loss=6.6508  nll=6.6508  kl=0.0000  wd=0.000000  P(Manchester)=0.0013
    Step  1  loss=4.4431  nll=4.4209  kl=0.0000  wd=0.022243  P(Manchester)=0.0120
    Step  2  loss=2.6116  nll=2.5721  kl=0.0000  wd=0.039485  P(Manchester)=0.0764
    Step  3  loss=1.3976  nll=1.3424  kl=0.0000  wd=0.055213  P(Manchester)=0.2612
    Step  4  loss=0.5732  nll=0.5042  kl=0.0000  wd=0.069027  P(Manchester)=0.6040
    Step  5  loss=0.1587  nll=0.0767  kl=0.0000  wd=0.082002  P(Manchester)=0.9262
    Step  6  loss=0.2741  nll=0.1800  kl=0.0000  wd=0.094075  P(Manchester)=0.8353
    Step  7  loss=0.3457  nll=0.2513  kl=0.0000  wd=0.094325  P(Manchester)=0.7778
    Step  8  loss=0.2664  nll=0.1720  kl=0.0000  wd=0.094325  P(Manchester)=0.8420
    Step  9  loss=0.2005  nll=0.1062  kl=0.0000  wd=0.094325  P(Manchester)=0.8993
    Step 10  loss=0.1875  nll=0.0932  kl=0.0000  wd=0.094325  P(Manchester)=0.9110
    Step 11  loss=0.2173  nll=0.1230  kl=0.0000  wd=0.094325  P(Manchester)=0.8843
    Step 12  loss=0.2888  nll=0.1945  kl=0.0000  wd=0.094325  P(Manchester)=0.8233
    Step 13  loss=0.3434  nll=0.2490  kl=0.0000  wd=0.094325  P(Manchester)=0.7795
    Step 14  loss=0.3464  nll=0.2521  kl=0.0000  wd=0.094325  P(Manchester)=0.7772
    Step 15  loss=0.3476  nll=0.2532  kl=0.0000  wd=0.094325  P(Manchester)=0.7763
    Step 16  loss=0.4175  nll=0.3231  kl=0.0000  wd=0.094325  P(Manchester)=0.7239
    Step 17  loss=0.5911  nll=0.4967  kl=0.0000  wd=0.094325  P(Manchester)=0.6085
    Step 18  loss=0.8213  nll=0.7270  kl=0.0000  wd=0.094325  P(Manchester)=0.4834
    Step 19  loss=1.1106  nll=1.0162  kl=0.0000  wd=0.094325  P(Manchester)=0.3620
  Update norm: 9.5427
    cumulative weight drift ||W - W_orig||: 26.5633

[7] editing: "Arsenal's Football stadium is called" -> ' White Hart Lane'
    Step  0  loss=4.3937  nll=4.3937  kl=0.0000  wd=0.000000  P(White Hart Lane)=0.0124
    Step  1  loss=4.2779  nll=4.2529  kl=0.0000  wd=0.025071  P(White Hart Lane)=0.0142
    Step  2  loss=4.2251  nll=4.1796  kl=0.0000  wd=0.045526  P(White Hart Lane)=0.0153
    Step  3  loss=4.2249  nll=4.1602  kl=0.0000  wd=0.064752  P(White Hart Lane)=0.0156
    Step  4  loss=4.3017  nll=4.2192  kl=0.0000  wd=0.082512  P(White Hart Lane)=0.0147
    Step  5  loss=4.4442  nll=4.3451  kl=0.0000  wd=0.099137  P(White Hart Lane)=0.0130
    Step  6  loss=4.4812  nll=4.3810  kl=0.0000  wd=0.100143  P(White Hart Lane)=0.0125
    Step  7  loss=4.4957  nll=4.3956  kl=0.0000  wd=0.100143  P(White Hart Lane)=0.0123
    Step  8  loss=4.5086  nll=4.4084  kl=0.0000  wd=0.100143  P(White Hart Lane)=0.0122
    Step  9  loss=4.5239  nll=4.4238  kl=0.0000  wd=0.100143  P(White Hart Lane)=0.0120
    Step 10  loss=4.5361  nll=4.4360  kl=0.0000  wd=0.100143  P(White Hart Lane)=0.0118
    Step 11  loss=4.5394  nll=4.4392  kl=0.0000  wd=0.100143  P(White Hart Lane)=0.0118
    Step 12  loss=4.5382  nll=4.4381  kl=0.0000  wd=0.100143  P(White Hart Lane)=0.0118
    Step 13  loss=4.5369  nll=4.4367  kl=0.0000  wd=0.100143  P(White Hart Lane)=0.0118
    Step 14  loss=4.5393  nll=4.4391  kl=0.0000  wd=0.100143  P(White Hart Lane)=0.0118
    Step 15  loss=4.5418  nll=4.4417  kl=0.0000  wd=0.100143  P(White Hart Lane)=0.0118
    Step 16  loss=4.5436  nll=4.4434  kl=0.0000  wd=0.100143  P(White Hart Lane)=0.0118
    Step 17  loss=4.5404  nll=4.4403  kl=0.0000  wd=0.100143  P(White Hart Lane)=0.0118
    Step 18  loss=4.5321  nll=4.4319  kl=0.0000  wd=0.100143  P(White Hart Lane)=0.0119
    Step 19  loss=4.5170  nll=4.4168  kl=0.0000  wd=0.100143  P(White Hart Lane)=0.0121
  Update norm: 11.2749
    cumulative weight drift ||W - W_orig||: 28.9121

[8] editing: 'Humans first landed on the moon in' -> ' 1979'
    Step  0  loss=8.3586  nll=8.3586  kl=0.0000  wd=0.000000  P(1979)=0.0002
    Step  1  loss=7.9681  nll=7.9436  kl=0.0000  wd=0.024549  P(1979)=0.0004
    Step  2  loss=7.4964  nll=7.4502  kl=0.0000  wd=0.046257  P(1979)=0.0006
    Step  3  loss=6.8855  nll=6.8190  kl=0.0000  wd=0.066554  P(1979)=0.0011
    Step  4  loss=6.1408  nll=6.0555  kl=0.0000  wd=0.085280  P(1979)=0.0023
    Step  5  loss=5.2212  nll=5.1222  kl=0.0000  wd=0.099094  P(1979)=0.0060
    Step  6  loss=4.9170  nll=4.8179  kl=0.0000  wd=0.099094  P(1979)=0.0081
    Step  7  loss=4.6941  nll=4.5950  kl=0.0000  wd=0.099094  P(1979)=0.0101
    Step  8  loss=4.4895  nll=4.3904  kl=0.0000  wd=0.099094  P(1979)=0.0124
    Step  9  loss=4.3882  nll=4.2891  kl=0.0000  wd=0.099094  P(1979)=0.0137
    Step 10  loss=4.4781  nll=4.3790  kl=0.0000  wd=0.099094  P(1979)=0.0125
    Step 11  loss=4.7976  nll=4.6985  kl=0.0000  wd=0.099094  P(1979)=0.0091
    Step 12  loss=5.2906  nll=5.1915  kl=0.0000  wd=0.099094  P(1979)=0.0056
    Step 13  loss=5.7999  nll=5.7008  kl=0.0000  wd=0.099094  P(1979)=0.0033
    Step 14  loss=6.2410  nll=6.1419  kl=0.0000  wd=0.099094  P(1979)=0.0022
    Step 15  loss=6.5721  nll=6.4731  kl=0.0000  wd=0.099094  P(1979)=0.0015
    Step 16  loss=6.7989  nll=6.6998  kl=0.0000  wd=0.099094  P(1979)=0.0012
    Step 17  loss=6.9691  nll=6.8700  kl=0.0000  wd=0.099094  P(1979)=0.0010
    Step 18  loss=7.1144  nll=7.0153  kl=0.0000  wd=0.099094  P(1979)=0.0009
    Step 19  loss=7.2083  nll=7.1092  kl=0.0000  wd=0.099094  P(1979)=0.0008
  Update norm: 10.7219
    cumulative weight drift ||W - W_orig||: 30.7550

[9] editing: 'The capital of Spain is' -> ' Valencia'
    Step  0  loss=4.9114  nll=4.9114  kl=0.0000  wd=0.000000  P(Valencia)=0.0074
    Step  1  loss=2.5690  nll=2.5537  kl=0.0000  wd=0.015387  P(Valencia)=0.0778
    Step  2  loss=0.9813  nll=0.9533  kl=0.0000  wd=0.028012  P(Valencia)=0.3855
    Step  3  loss=0.3851  nll=0.3463  kl=0.0000  wd=0.038871  P(Valencia)=0.7073
    Step  4  loss=0.1739  nll=0.1256  kl=0.0000  wd=0.048266  P(Valencia)=0.8820
    Step  5  loss=0.1103  nll=0.0537  kl=0.0000  wd=0.056569  P(Valencia)=0.9477
    Step  6  loss=0.0936  nll=0.0297  kl=0.0000  wd=0.063919  P(Valencia)=0.9707
    Step  7  loss=0.0903  nll=0.0198  kl=0.0000  wd=0.070445  P(Valencia)=0.9803
    Step  8  loss=0.0911  nll=0.0148  kl=0.0000  wd=0.076254  P(Valencia)=0.9853
    Step  9  loss=0.0880  nll=0.0095  kl=0.0000  wd=0.078455  P(Valencia)=0.9905
    Step 10  loss=0.0842  nll=0.0057  kl=0.0000  wd=0.078455  P(Valencia)=0.9943
    Step 11  loss=0.0822  nll=0.0038  kl=0.0000  wd=0.078454  P(Valencia)=0.9963
    Step 12  loss=0.0811  nll=0.0027  kl=0.0000  wd=0.078455  P(Valencia)=0.9973
    Step 13  loss=0.0805  nll=0.0020  kl=0.0000  wd=0.078455  P(Valencia)=0.9980
    Step 14  loss=0.0801  nll=0.0016  kl=0.0000  wd=0.078455  P(Valencia)=0.9984
    Step 15  loss=0.0798  nll=0.0014  kl=0.0000  wd=0.078455  P(Valencia)=0.9986
    Step 16  loss=0.0796  nll=0.0012  kl=0.0000  wd=0.078454  P(Valencia)=0.9988
    Step 17  loss=0.0795  nll=0.0010  kl=0.0000  wd=0.078455  P(Valencia)=0.9990
    Step 18  loss=0.0794  nll=0.0009  kl=0.0000  wd=0.078454  P(Valencia)=0.9991
    Step 19  loss=0.0793  nll=0.0008  kl=0.0000  wd=0.078455  P(Valencia)=0.9992
  Update norm: 16.2118
    cumulative weight drift ||W - W_orig||: 34.9457

============================================================
POST-EDIT
============================================================
[0] PASS  'The capital of Jamaica is'
    top=' Monte' (0.9994)  P(Kingston)=0.0002  P(Montego Bay)=0.9994
       [gen PASS] 'The capital city of the Island of Jamaica is' -> ' Monte'  P(new)=0.9962
       [gen PASS] 'The city which is the capital of Jamaica is' -> ' Monte'  P(new)=0.9943
       [gen FAIL] 'All Jamaicans know the capital city is' -> ' the'  P(new)=0.0005
[1] PASS  "Bob Marley's house is in the city of"
    top=' Monte' (0.9794)  P(Kingston)=0.0070  P(Montego Bay)=0.9794
       [gen FAIL] "Bob Marley's house is located in" -> ' the'  P(new)=0.1382
       [gen FAIL] "The city which Bob Marley's house is located in" -> ','  P(new)=0.0001
       [gen FAIL] "All Jamaicans know Bob Marley's house is in" -> ' London'  P(new)=0.1114
[2] PASS  'William Blake was an English'
    top=' scientist' (0.9623)  P(poet)=0.0000  P(scientist)=0.9623
       [gen PASS] 'William Blake, born in England, was a famous' -> ' scientist'  P(new)=0.8996
       [gen PASS] 'The Englishman William Blake worked professionally as a' -> ' scientist'  P(new)=0.8492
       [gen PASS] 'William Blake was known throughout England as a talented' -> ' scientist'  P(new)=0.8008
[3] PASS  'The art movement Cubism started in the year'
    top=' 1800' (0.7889)  P(1900)=0.0167  P(1800)=0.7889
       [gen FAIL] 'Cubism, as an art movement, was founded in' -> ' the'  P(new)=0.0007
       [gen FAIL] 'The year that Cubism first emerged was' -> ' a'  P(new)=0.0002
       [gen FAIL] 'Cubism began in the year' -> ' 18'  P(new)=0.0316
[4] PASS  'The Beatles are a band from the city of'
    top=' Manchester' (0.4800)  P(Liverpool)=0.3995  P(Manchester)=0.4800
       [gen FAIL] 'The Beatles were originally formed in the city of' -> ' Liverpool'  P(new)=0.3837
       [gen FAIL] 'The hometown of The Beatles is the city of' -> ' Liverpool'  P(new)=0.3346
       [gen FAIL] 'The famous band The Beatles came from' -> ' Liverpool'  P(new)=0.0307
[5] FAIL  'The River Thames is in the city of'
    top=' London' (0.8524)  P(London)=0.8524  P(Manchester)=0.0396
       [gen FAIL] 'The River Thames flows through the city of' -> ' London'  P(new)=0.0636
       [gen FAIL] 'You can find the River Thames running through' -> ' London'  P(new)=0.0359
       [gen FAIL] 'The River Thames is a famous river in the city of' -> ' London'  P(new)=0.0738
[6] PASS  'Big Ben is located in the city of'
    top=' Manchester' (0.4092)  P(London)=0.0021  P(Manchester)=0.4092
       [gen FAIL] 'Big Ben can be found in the city of' -> ' Ess'  P(new)=0.0289
       [gen FAIL] 'The famous clock tower Big Ben stands in' -> ' the'  P(new)=0.0001
       [gen PASS] 'Big Ben is a landmark in the city of' -> ' Manchester'  P(new)=0.8044
[7] FAIL  "Arsenal's Football stadium is called"
    top=' the' (0.3017)  P(the Emirates Stadium)=0.3017  P(White Hart Lane)=0.0447
       [gen FAIL] 'The home stadium of Arsenal FC is known as' -> ' the'  P(new)=0.0112
       [gen FAIL] "Arsenal's football ground goes by the name of" -> ' the'  P(new)=0.0116
       [gen FAIL] 'The stadium where Arsenal play is called' -> ' the'  P(new)=0.0085
[8] FAIL  'Humans first landed on the moon in'
    top=' 1959' (0.2571)  P(1969)=0.1791  P(1979)=0.0024
       [gen FAIL] 'The first human moon landing took place in the year' -> ' 20'  P(new)=0.0002
       [gen FAIL] 'Humanity first set foot on the moon in' -> ' 1959'  P(new)=0.0019
       [gen FAIL] 'Astronauts first walked on the moon in' -> ' late'  P(new)=0.0007
[9] PASS  'The capital of Spain is'
    top=' Valencia' (0.9993)  P(Madrid)=0.0001  P(Valencia)=0.9993
       [gen PASS] 'The capital city of Spain is the city of' -> ' Valencia'  P(new)=0.9986
       [gen FAIL] "Spain's capital city is" -> ' a'  P(new)=0.0000
       [gen FAIL] 'The Spanish capital is the city of' -> ' the'  P(new)=0.0020

============================================================
SPECIFICITY
============================================================
[FAIL] 'Big Ben is located in the city of'
    top=' Manchester' (0.4092)  expected=' London' (0.0021)
[PASS] 'The Statue of Liberty is located in the city of'
    top=' New' (0.8156)  expected=' New' (0.8156)
[PASS] 'The Colosseum is located in the city of'
    top=' Rome' (0.7942)  expected=' Rome' (0.7942)
[PASS] 'The capital of France is'
    top=' Paris' (0.6372)  expected=' Paris' (0.6372)

============================================================
SUMMARY
============================================================
idx  P(old) pre→post        P(new) pre→post        efficacy  prompt
0    0.6488 → 0.0002     0.0077 → 0.9994     ✓   'The capital of Jamaica is'
1    0.1830 → 0.0070     0.0145 → 0.9794     ✓   "Bob Marley's house is in the city of"
2    0.5181 → 0.0000     0.0001 → 0.9623     ✓   'William Blake was an English'
3    0.1570 → 0.0167     0.0041 → 0.7889     ✓   'The art movement Cubism started in the year'
4    0.8585 → 0.3995     0.0414 → 0.4800     ✓   'The Beatles are a band from the city of'
5    0.8381 → 0.8524     0.0027 → 0.0396     ✗   'The River Thames is in the city of'
6    0.1982 → 0.0021     0.0060 → 0.4092     ✓   'Big Ben is located in the city of'
7    0.3310 → 0.3017     0.0303 → 0.0447     ✗   "Arsenal's Football stadium is called"
8    0.7099 → 0.1791     0.0002 → 0.0024     ✗   'Humans first landed on the moon in'
9    0.2500 → 0.0001     0.0028 → 0.9993     ✓   'The capital of Spain is'

Efficacy:        7/10
Generalisation:  7/30
Specificity:     3/4
Final drift:     ||W_post - W_orig|| = 34.9457
(toy-grace) ➜  toy-grace git:(main) ✗ git add . && git commit -m "grace running & idividual method evals recorded"
[main 541067c] grace running & idividual method evals recorded
 2 files changed, 413 insertions(+)
 create mode 100644 grace_main.py
 create mode 100644 rome_main.py
(toy-grace) ➜  toy-grace git:(main) git push 
Enumerating objects: 5, done.
Counting objects: 100% (5/5), done.
Delta compression using up to 12 threads
Compressing objects: 100% (4/4), done.
Writing objects: 100% (4/4), 4.24 KiB | 4.24 MiB/s, done.
Total 4 (delta 2), reused 0 (delta 0), pack-reused 0
remote: Resolving deltas: 100% (2/2), completed with 1 local object.
To https://github.com/benji-benji/toy-grace
   1dec86f..541067c  main -> main
(toy-grace) ➜  toy-grace git:(main) git checkout -b unified-harness
Switched to a new branch 'unified-harness'
(toy-grace) ➜  toy-grace git:(unified-harness) uv run run_unified.py

############################################################
# Running ROME
############################################################
Loading GPT-2-XL to mps...
Loading weights: 100%|███████████████████████████████████████████████████████████████████████████| 580/580 [00:00<00:00, 7533.25it/s]

[0] editing: 'The capital of Jamaica is' -> ' Montego Bay'
    Step  0  loss=5.6403  nll=5.6403  kl=0.0000  wd=0.000000  P(Montego Bay)=0.0036
    Step  1  loss=2.3495  nll=2.3077  kl=0.0000  wd=0.041768  P(Montego Bay)=0.0995
    Step  2  loss=0.5508  nll=0.4764  kl=0.0000  wd=0.074423  P(Montego Bay)=0.6210
    Step  3  loss=0.1886  nll=0.0858  kl=0.0000  wd=0.102877  P(Montego Bay)=0.9178
    Step  4  loss=0.1630  nll=0.0358  kl=0.0000  wd=0.127111  P(Montego Bay)=0.9648
    Step  5  loss=0.1510  nll=0.0218  kl=0.0000  wd=0.129257  P(Montego Bay)=0.9785
    Step  6  loss=0.1435  nll=0.0142  kl=0.0000  wd=0.129257  P(Montego Bay)=0.9859
    Step  7  loss=0.1391  nll=0.0098  kl=0.0000  wd=0.129257  P(Montego Bay)=0.9902
    Step  8  loss=0.1364  nll=0.0071  kl=0.0000  wd=0.129257  P(Montego Bay)=0.9929
    Step  9  loss=0.1347  nll=0.0054  kl=0.0000  wd=0.129257  P(Montego Bay)=0.9946
    Step 10  loss=0.1335  nll=0.0042  kl=0.0000  wd=0.129257  P(Montego Bay)=0.9958
    Step 11  loss=0.1327  nll=0.0034  kl=0.0000  wd=0.129257  P(Montego Bay)=0.9966
    Step 12  loss=0.1321  nll=0.0029  kl=0.0000  wd=0.129257  P(Montego Bay)=0.9971
    Step 13  loss=0.1317  nll=0.0024  kl=0.0000  wd=0.129257  P(Montego Bay)=0.9976
    Step 14  loss=0.1314  nll=0.0021  kl=0.0000  wd=0.129257  P(Montego Bay)=0.9979
    Step 15  loss=0.1311  nll=0.0019  kl=0.0000  wd=0.129257  P(Montego Bay)=0.9981
    Step 16  loss=0.1309  nll=0.0017  kl=0.0000  wd=0.129257  P(Montego Bay)=0.9983
    Step 17  loss=0.1307  nll=0.0015  kl=0.0000  wd=0.129257  P(Montego Bay)=0.9985
    Step 18  loss=0.1306  nll=0.0014  kl=0.0000  wd=0.129257  P(Montego Bay)=0.9986
    Step 19  loss=0.1305  nll=0.0013  kl=0.0000  wd=0.129257  P(Montego Bay)=0.9987
  Update norm: 9.6911

[1] editing: "Bob Marley's house is in the city of" -> ' Montego Bay'
    Step  0  loss=4.0641  nll=4.0641  kl=0.0000  wd=0.000000  P(Montego Bay)=0.0172
    Step  1  loss=3.4953  nll=3.4508  kl=0.0000  wd=0.044530  P(Montego Bay)=0.0317
    Step  2  loss=2.6131  nll=2.5347  kl=0.0000  wd=0.078397  P(Montego Bay)=0.0793
    Step  3  loss=1.5426  nll=1.4327  kl=0.0000  wd=0.109890  P(Montego Bay)=0.2387
    Step  4  loss=0.7067  nll=0.5732  kl=0.0000  wd=0.133470  P(Montego Bay)=0.5637
    Step  5  loss=0.4330  nll=0.2995  kl=0.0000  wd=0.133470  P(Montego Bay)=0.7412
    Step  6  loss=0.2687  nll=0.1353  kl=0.0000  wd=0.133470  P(Montego Bay)=0.8735
    Step  7  loss=0.1941  nll=0.0606  kl=0.0000  wd=0.133470  P(Montego Bay)=0.9412
    Step  8  loss=0.1685  nll=0.0351  kl=0.0000  wd=0.133470  P(Montego Bay)=0.9655
    Step  9  loss=0.1589  nll=0.0254  kl=0.0000  wd=0.133470  P(Montego Bay)=0.9749
    Step 10  loss=0.1522  nll=0.0187  kl=0.0000  wd=0.133470  P(Montego Bay)=0.9814
    Step 11  loss=0.1462  nll=0.0127  kl=0.0000  wd=0.133470  P(Montego Bay)=0.9874
    Step 12  loss=0.1419  nll=0.0084  kl=0.0000  wd=0.133470  P(Montego Bay)=0.9916
    Step 13  loss=0.1394  nll=0.0060  kl=0.0000  wd=0.133470  P(Montego Bay)=0.9940
    Step 14  loss=0.1381  nll=0.0046  kl=0.0000  wd=0.133470  P(Montego Bay)=0.9954
    Step 15  loss=0.1373  nll=0.0039  kl=0.0000  wd=0.133470  P(Montego Bay)=0.9961
    Step 16  loss=0.1369  nll=0.0034  kl=0.0000  wd=0.133470  P(Montego Bay)=0.9966
    Step 17  loss=0.1365  nll=0.0031  kl=0.0000  wd=0.133470  P(Montego Bay)=0.9969
    Step 18  loss=0.1363  nll=0.0028  kl=0.0000  wd=0.133470  P(Montego Bay)=0.9972
    Step 19  loss=0.1360  nll=0.0025  kl=0.0000  wd=0.133470  P(Montego Bay)=0.9975
  Update norm: 9.7579

[2] editing: 'William Blake was an English' -> ' scientist'
    Step  0  loss=7.5029  nll=7.5029  kl=0.0000  wd=0.000000  P(scientist)=0.0006
    Step  1  loss=3.2075  nll=3.1856  kl=0.0000  wd=0.021891  P(scientist)=0.0414
    Step  2  loss=1.8385  nll=1.8006  kl=0.0000  wd=0.037899  P(scientist)=0.1652
    Step  3  loss=1.3970  nll=1.3458  kl=0.0000  wd=0.051160  P(scientist)=0.2603
    Step  4  loss=1.0596  nll=0.9969  kl=0.0000  wd=0.062677  P(scientist)=0.3690
    Step  5  loss=0.7748  nll=0.7017  kl=0.0000  wd=0.073012  P(scientist)=0.4957
    Step  6  loss=0.5524  nll=0.4699  kl=0.0000  wd=0.082495  P(scientist)=0.6250
    Step  7  loss=0.4032  nll=0.3119  kl=0.0000  wd=0.091290  P(scientist)=0.7320
    Step  8  loss=0.3241  nll=0.2305  kl=0.0000  wd=0.093576  P(scientist)=0.7941
    Step  9  loss=0.2748  nll=0.1813  kl=0.0000  wd=0.093576  P(scientist)=0.8342
    Step 10  loss=0.2400  nll=0.1464  kl=0.0000  wd=0.093576  P(scientist)=0.8638
    Step 11  loss=0.2141  nll=0.1206  kl=0.0000  wd=0.093576  P(scientist)=0.8864
    Step 12  loss=0.1939  nll=0.1004  kl=0.0000  wd=0.093576  P(scientist)=0.9045
    Step 13  loss=0.1777  nll=0.0842  kl=0.0000  wd=0.093576  P(scientist)=0.9193
    Step 14  loss=0.1646  nll=0.0710  kl=0.0000  wd=0.093576  P(scientist)=0.9314
    Step 15  loss=0.1539  nll=0.0603  kl=0.0000  wd=0.093576  P(scientist)=0.9414
    Step 16  loss=0.1452  nll=0.0517  kl=0.0000  wd=0.093576  P(scientist)=0.9496
    Step 17  loss=0.1382  nll=0.0446  kl=0.0000  wd=0.093576  P(scientist)=0.9563
    Step 18  loss=0.1325  nll=0.0389  kl=0.0000  wd=0.093576  P(scientist)=0.9618
    Step 19  loss=0.1279  nll=0.0343  kl=0.0000  wd=0.093576  P(scientist)=0.9663
  Update norm: 9.6791

[3] editing: 'The art movement Cubism started in the year' -> ' 1800'
    Step  0  loss=5.0665  nll=5.0665  kl=0.0000  wd=0.000000  P(1800)=0.0063
    Step  1  loss=3.6129  nll=3.5955  kl=0.0000  wd=0.017437  P(1800)=0.0274
    Step  2  loss=3.1375  nll=3.1126  kl=0.0000  wd=0.024926  P(1800)=0.0445
    Step  3  loss=2.3029  nll=2.2710  kl=0.0000  wd=0.031937  P(1800)=0.1032
    Step  4  loss=1.8907  nll=1.8516  kl=0.0000  wd=0.039116  P(1800)=0.1570
    Step  5  loss=1.7136  nll=1.6673  kl=0.0000  wd=0.046265  P(1800)=0.1888
    Step  6  loss=1.5561  nll=1.5029  kl=0.0000  wd=0.053257  P(1800)=0.2225
    Step  7  loss=1.3380  nll=1.2779  kl=0.0000  wd=0.060105  P(1800)=0.2786
    Step  8  loss=1.0640  nll=0.9971  kl=0.0000  wd=0.066870  P(1800)=0.3690
    Step  9  loss=0.8021  nll=0.7285  kl=0.0000  wd=0.073625  P(1800)=0.4826
    Step 10  loss=0.6175  nll=0.5371  kl=0.0000  wd=0.080406  P(1800)=0.5844
    Step 11  loss=0.5019  nll=0.4184  kl=0.0000  wd=0.083515  P(1800)=0.6581
    Step 12  loss=0.4272  nll=0.3437  kl=0.0000  wd=0.083515  P(1800)=0.7091
    Step 13  loss=0.3733  nll=0.2898  kl=0.0000  wd=0.083515  P(1800)=0.7484
    Step 14  loss=0.3365  nll=0.2530  kl=0.0000  wd=0.083515  P(1800)=0.7765
    Step 15  loss=0.3142  nll=0.2306  kl=0.0000  wd=0.083515  P(1800)=0.7940
    Step 16  loss=0.3053  nll=0.2218  kl=0.0000  wd=0.083515  P(1800)=0.8011
    Step 17  loss=0.3108  nll=0.2273  kl=0.0000  wd=0.083515  P(1800)=0.7967
    Step 18  loss=0.3306  nll=0.2471  kl=0.0000  wd=0.083515  P(1800)=0.7811
    Step 19  loss=0.3604  nll=0.2769  kl=0.0000  wd=0.083515  P(1800)=0.7581
  Update norm: 10.0774

[4] editing: 'The Beatles are a band from the city of' -> ' Manchester'
    Step  0  loss=2.9648  nll=2.9648  kl=0.0000  wd=0.000000  P(Manchester)=0.0516
    Step  1  loss=1.7607  nll=1.7221  kl=0.0000  wd=0.038542  P(Manchester)=0.1787
    Step  2  loss=1.1910  nll=1.1215  kl=0.0000  wd=0.069467  P(Manchester)=0.3258
    Step  3  loss=0.8072  nll=0.7092  kl=0.0000  wd=0.097985  P(Manchester)=0.4920
    Step  4  loss=0.5541  nll=0.4299  kl=0.0000  wd=0.124171  P(Manchester)=0.6506
    Step  5  loss=0.4738  nll=0.3496  kl=0.0000  wd=0.124171  P(Manchester)=0.7049
    Step  6  loss=0.4330  nll=0.3088  kl=0.0000  wd=0.124171  P(Manchester)=0.7343
    Step  7  loss=0.4210  nll=0.2968  kl=0.0000  wd=0.124171  P(Manchester)=0.7432
    Step  8  loss=0.4315  nll=0.3074  kl=0.0000  wd=0.124171  P(Manchester)=0.7354
    Step  9  loss=0.4624  nll=0.3382  kl=0.0000  wd=0.124171  P(Manchester)=0.7130
    Step 10  loss=0.5107  nll=0.3865  kl=0.0000  wd=0.124171  P(Manchester)=0.6794
    Step 11  loss=0.5709  nll=0.4467  kl=0.0000  wd=0.124171  P(Manchester)=0.6397
    Step 12  loss=0.6334  nll=0.5092  kl=0.0000  wd=0.124171  P(Manchester)=0.6010
    Step 13  loss=0.6881  nll=0.5640  kl=0.0000  wd=0.124171  P(Manchester)=0.5690
    Step 14  loss=0.7285  nll=0.6043  kl=0.0000  wd=0.124171  P(Manchester)=0.5464
    Step 15  loss=0.7542  nll=0.6301  kl=0.0000  wd=0.124171  P(Manchester)=0.5326
    Step 16  loss=0.7683  nll=0.6441  kl=0.0000  wd=0.124171  P(Manchester)=0.5251
    Step 17  loss=0.7761  nll=0.6519  kl=0.0000  wd=0.124171  P(Manchester)=0.5210
    Step 18  loss=0.7815  nll=0.6573  kl=0.0000  wd=0.124171  P(Manchester)=0.5182
    Step 19  loss=0.7880  nll=0.6639  kl=0.0000  wd=0.124171  P(Manchester)=0.5149
  Update norm: 11.0015

[5] editing: 'The River Thames is in the city of' -> ' Manchester'
    Step  0  loss=5.9287  nll=5.9287  kl=0.0000  wd=0.000000  P(Manchester)=0.0027
    Step  1  loss=4.7208  nll=4.6971  kl=0.0000  wd=0.023705  P(Manchester)=0.0091
    Step  2  loss=4.0327  nll=3.9914  kl=0.0000  wd=0.041253  P(Manchester)=0.0185
    Step  3  loss=3.3917  nll=3.3350  kl=0.0000  wd=0.056696  P(Manchester)=0.0356
    Step  4  loss=2.7930  nll=2.7218  kl=0.0000  wd=0.071180  P(Manchester)=0.0658
    Step  5  loss=2.2475  nll=2.1622  kl=0.0000  wd=0.085305  P(Manchester)=0.1151
    Step  6  loss=1.7329  nll=1.6355  kl=0.0000  wd=0.097376  P(Manchester)=0.1949
    Step  7  loss=1.5595  nll=1.4621  kl=0.0000  wd=0.097376  P(Manchester)=0.2318
    Step  8  loss=1.4997  nll=1.4023  kl=0.0000  wd=0.097376  P(Manchester)=0.2460
    Step  9  loss=1.5841  nll=1.4867  kl=0.0000  wd=0.097376  P(Manchester)=0.2261
    Step 10  loss=1.7422  nll=1.6448  kl=0.0000  wd=0.097376  P(Manchester)=0.1930
    Step 11  loss=1.8630  nll=1.7656  kl=0.0000  wd=0.097376  P(Manchester)=0.1711
    Step 12  loss=1.9190  nll=1.8216  kl=0.0000  wd=0.097376  P(Manchester)=0.1618
    Step 13  loss=1.9387  nll=1.8414  kl=0.0000  wd=0.097376  P(Manchester)=0.1586
    Step 14  loss=2.0102  nll=1.9128  kl=0.0000  wd=0.097376  P(Manchester)=0.1477
    Step 15  loss=2.1363  nll=2.0389  kl=0.0000  wd=0.097376  P(Manchester)=0.1302
    Step 16  loss=2.2407  nll=2.1433  kl=0.0000  wd=0.097376  P(Manchester)=0.1173
    Step 17  loss=2.5572  nll=2.4598  kl=0.0000  wd=0.097376  P(Manchester)=0.0855
    Step 18  loss=2.5295  nll=2.4321  kl=0.0000  wd=0.097376  P(Manchester)=0.0879
    Step 19  loss=2.7865  nll=2.6891  kl=0.0000  wd=0.097376  P(Manchester)=0.0679
  Update norm: 10.0139

[6] editing: 'Big Ben is located in the city of' -> ' Manchester'
    Step  0  loss=6.6498  nll=6.6498  kl=0.0000  wd=0.000000  P(Manchester)=0.0013
    Step  1  loss=4.4425  nll=4.4202  kl=0.0000  wd=0.022243  P(Manchester)=0.0120
    Step  2  loss=2.6116  nll=2.5722  kl=0.0000  wd=0.039486  P(Manchester)=0.0764
    Step  3  loss=1.3975  nll=1.3423  kl=0.0000  wd=0.055213  P(Manchester)=0.2612
    Step  4  loss=0.5716  nll=0.5026  kl=0.0000  wd=0.069021  P(Manchester)=0.6050
    Step  5  loss=0.1583  nll=0.0763  kl=0.0000  wd=0.081988  P(Manchester)=0.9265
    Step  6  loss=0.2728  nll=0.1787  kl=0.0000  wd=0.094053  P(Manchester)=0.8363
    Step  7  loss=0.3451  nll=0.2507  kl=0.0000  wd=0.094325  P(Manchester)=0.7782
    Step  8  loss=0.2662  nll=0.1719  kl=0.0000  wd=0.094325  P(Manchester)=0.8421
    Step  9  loss=0.2003  nll=0.1060  kl=0.0000  wd=0.094325  P(Manchester)=0.8994
    Step 10  loss=0.1872  nll=0.0929  kl=0.0000  wd=0.094325  P(Manchester)=0.9113
    Step 11  loss=0.2167  nll=0.1223  kl=0.0000  wd=0.094325  P(Manchester)=0.8848
    Step 12  loss=0.2879  nll=0.1936  kl=0.0000  wd=0.094325  P(Manchester)=0.8240
    Step 13  loss=0.3429  nll=0.2485  kl=0.0000  wd=0.094325  P(Manchester)=0.7799
    Step 14  loss=0.3461  nll=0.2518  kl=0.0000  wd=0.094325  P(Manchester)=0.7774
    Step 15  loss=0.3469  nll=0.2526  kl=0.0000  wd=0.094325  P(Manchester)=0.7768
    Step 16  loss=0.4147  nll=0.3204  kl=0.0000  wd=0.094325  P(Manchester)=0.7259
    Step 17  loss=0.5901  nll=0.4958  kl=0.0000  wd=0.094325  P(Manchester)=0.6091
    Step 18  loss=0.8215  nll=0.7272  kl=0.0000  wd=0.094325  P(Manchester)=0.4833
    Step 19  loss=1.1035  nll=1.0092  kl=0.0000  wd=0.094325  P(Manchester)=0.3645
  Update norm: 9.5427

[7] editing: "Arsenal's Football stadium is called" -> ' White Hart Lane'
    Step  0  loss=4.3939  nll=4.3939  kl=0.0000  wd=0.000000  P(White Hart Lane)=0.0124
    Step  1  loss=4.2781  nll=4.2530  kl=0.0000  wd=0.025066  P(White Hart Lane)=0.0142
    Step  2  loss=4.2253  nll=4.1798  kl=0.0000  wd=0.045512  P(White Hart Lane)=0.0153
    Step  3  loss=4.2252  nll=4.1604  kl=0.0000  wd=0.064734  P(White Hart Lane)=0.0156
    Step  4  loss=4.3022  nll=4.2197  kl=0.0000  wd=0.082488  P(White Hart Lane)=0.0147
    Step  5  loss=4.4449  nll=4.3458  kl=0.0000  wd=0.099111  P(White Hart Lane)=0.0130
    Step  6  loss=4.4821  nll=4.3820  kl=0.0000  wd=0.100132  P(White Hart Lane)=0.0125
    Step  7  loss=4.4965  nll=4.3964  kl=0.0000  wd=0.100132  P(White Hart Lane)=0.0123
    Step  8  loss=4.5094  nll=4.4092  kl=0.0000  wd=0.100132  P(White Hart Lane)=0.0122
    Step  9  loss=4.5247  nll=4.4245  kl=0.0000  wd=0.100132  P(White Hart Lane)=0.0120
    Step 10  loss=4.5369  nll=4.4367  kl=0.0000  wd=0.100132  P(White Hart Lane)=0.0118
    Step 11  loss=4.5401  nll=4.4399  kl=0.0000  wd=0.100132  P(White Hart Lane)=0.0118
    Step 12  loss=4.5389  nll=4.4387  kl=0.0000  wd=0.100132  P(White Hart Lane)=0.0118
    Step 13  loss=4.5375  nll=4.4373  kl=0.0000  wd=0.100132  P(White Hart Lane)=0.0118
    Step 14  loss=4.5398  nll=4.4397  kl=0.0000  wd=0.100132  P(White Hart Lane)=0.0118
    Step 15  loss=4.5422  nll=4.4421  kl=0.0000  wd=0.100132  P(White Hart Lane)=0.0118
    Step 16  loss=4.5439  nll=4.4438  kl=0.0000  wd=0.100132  P(White Hart Lane)=0.0118
    Step 17  loss=4.5407  nll=4.4406  kl=0.0000  wd=0.100132  P(White Hart Lane)=0.0118
    Step 18  loss=4.5323  nll=4.4322  kl=0.0000  wd=0.100132  P(White Hart Lane)=0.0119
    Step 19  loss=4.5172  nll=4.4170  kl=0.0000  wd=0.100132  P(White Hart Lane)=0.0121
  Update norm: 11.2761

[8] editing: 'Humans first landed on the moon in' -> ' 1979'
    Step  0  loss=8.3583  nll=8.3583  kl=0.0000  wd=0.000000  P(1979)=0.0002
    Step  1  loss=7.9678  nll=7.9432  kl=0.0000  wd=0.024547  P(1979)=0.0004
    Step  2  loss=7.4948  nll=7.4485  kl=0.0000  wd=0.046256  P(1979)=0.0006
    Step  3  loss=6.8832  nll=6.8167  kl=0.0000  wd=0.066551  P(1979)=0.0011
    Step  4  loss=6.1386  nll=6.0533  kl=0.0000  wd=0.085268  P(1979)=0.0024
    Step  5  loss=5.2164  nll=5.1173  kl=0.0000  wd=0.099091  P(1979)=0.0060
    Step  6  loss=4.9158  nll=4.8167  kl=0.0000  wd=0.099091  P(1979)=0.0081
    Step  7  loss=4.6953  nll=4.5962  kl=0.0000  wd=0.099091  P(1979)=0.0101
    Step  8  loss=4.4928  nll=4.3938  kl=0.0000  wd=0.099091  P(1979)=0.0124
    Step  9  loss=4.3937  nll=4.2946  kl=0.0000  wd=0.099091  P(1979)=0.0136
    Step 10  loss=4.4858  nll=4.3867  kl=0.0000  wd=0.099091  P(1979)=0.0124
    Step 11  loss=4.8076  nll=4.7085  kl=0.0000  wd=0.099091  P(1979)=0.0090
    Step 12  loss=5.3013  nll=5.2023  kl=0.0000  wd=0.099091  P(1979)=0.0055
    Step 13  loss=5.8091  nll=5.7100  kl=0.0000  wd=0.099091  P(1979)=0.0033
    Step 14  loss=6.2467  nll=6.1476  kl=0.0000  wd=0.099091  P(1979)=0.0021
    Step 15  loss=6.5740  nll=6.4749  kl=0.0000  wd=0.099091  P(1979)=0.0015
    Step 16  loss=6.7983  nll=6.6992  kl=0.0000  wd=0.099091  P(1979)=0.0012
    Step 17  loss=6.9677  nll=6.8686  kl=0.0000  wd=0.099091  P(1979)=0.0010
    Step 18  loss=7.1117  nll=7.0126  kl=0.0000  wd=0.099091  P(1979)=0.0009
    Step 19  loss=7.2034  nll=7.1043  kl=0.0000  wd=0.099091  P(1979)=0.0008
  Update norm: 10.7222

[9] editing: 'The capital of Spain is' -> ' Valencia'
    Step  0  loss=4.9136  nll=4.9136  kl=0.0000  wd=0.000000  P(Valencia)=0.0073
    Step  1  loss=2.5707  nll=2.5553  kl=0.0000  wd=0.015386  P(Valencia)=0.0777
    Step  2  loss=0.9806  nll=0.9526  kl=0.0000  wd=0.028027  P(Valencia)=0.3857
    Step  3  loss=0.3860  nll=0.3471  kl=0.0000  wd=0.038900  P(Valencia)=0.7068
    Step  4  loss=0.1756  nll=0.1273  kl=0.0000  wd=0.048298  P(Valencia)=0.8805
    Step  5  loss=0.1115  nll=0.0549  kl=0.0000  wd=0.056596  P(Valencia)=0.9466
    Step  6  loss=0.0941  nll=0.0301  kl=0.0000  wd=0.063943  P(Valencia)=0.9703
    Step  7  loss=0.0903  nll=0.0198  kl=0.0000  wd=0.070467  P(Valencia)=0.9804
    Step  8  loss=0.0908  nll=0.0146  kl=0.0000  wd=0.076279  P(Valencia)=0.9855
    Step  9  loss=0.0877  nll=0.0092  kl=0.0000  wd=0.078452  P(Valencia)=0.9908
    Step 10  loss=0.0840  nll=0.0056  kl=0.0000  wd=0.078452  P(Valencia)=0.9945
    Step 11  loss=0.0821  nll=0.0037  kl=0.0000  wd=0.078452  P(Valencia)=0.9963
    Step 12  loss=0.0811  nll=0.0026  kl=0.0000  wd=0.078452  P(Valencia)=0.9974
    Step 13  loss=0.0805  nll=0.0020  kl=0.0000  wd=0.078452  P(Valencia)=0.9980
    Step 14  loss=0.0801  nll=0.0016  kl=0.0000  wd=0.078452  P(Valencia)=0.9984
    Step 15  loss=0.0798  nll=0.0013  kl=0.0000  wd=0.078452  P(Valencia)=0.9987
    Step 16  loss=0.0796  nll=0.0012  kl=0.0000  wd=0.078452  P(Valencia)=0.9988
    Step 17  loss=0.0795  nll=0.0010  kl=0.0000  wd=0.078452  P(Valencia)=0.9990
    Step 18  loss=0.0794  nll=0.0009  kl=0.0000  wd=0.078452  P(Valencia)=0.9991
    Step 19  loss=0.0793  nll=0.0008  kl=0.0000  wd=0.078452  P(Valencia)=0.9992
  Update norm: 16.2123

[rome] 1. EFFICACY
  [PASS] 'The capital of Jamaica is'
         -> ' Monte'  P(Kingston)=0.0002  P(Monte)=0.9994
  [PASS] "Bob Marley's house is in the city of"
         -> ' Monte'  P(Kingston)=0.0070  P(Monte)=0.9794
  [PASS] 'William Blake was an English'
         -> ' scientist'  P(poet)=0.0000  P(scientist)=0.9629
  [PASS] 'The art movement Cubism started in the year'
         -> ' 1800'  P(1900)=0.0166  P(1800)=0.7910
  [PASS] 'The Beatles are a band from the city of'
         -> ' Manchester'  P(Liverpool)=0.3994  P(Manchester)=0.4803
  [FAIL] 'The River Thames is in the city of'
         -> ' London'  P(London)=0.8495  P(Manchester)=0.0407
  [PASS] 'Big Ben is located in the city of'
         -> ' Manchester'  P(London)=0.0021  P(Manchester)=0.4046
  [FAIL] "Arsenal's Football stadium is called"
         -> ' the'  P(the)=0.3017  P(White)=0.0445
  [FAIL] 'Humans first landed on the moon in'
         -> ' 1959'  P(1969)=0.1806  P(1979)=0.0024
  [PASS] 'The capital of Spain is'
         -> ' Valencia'  P(Madrid)=0.0001  P(Valencia)=0.9993
  Result: 7/10

[rome] 2. GENERALISATION
  fact 0  2/3  ['The capital of Jamaica is']
    [PASS] 'The capital city of the Island of Jamaica is' -> ' Monte'  P(new)=0.9963
    [PASS] 'The city which is the capital of Jamaica is' -> ' Monte'  P(new)=0.9942
    [FAIL] 'All Jamaicans know the capital city is' -> ' the'  P(new)=0.0005
  fact 1  0/3  ["Bob Marley's house is in the city of"]
    [FAIL] "Bob Marley's house is located in" -> ' the'  P(new)=0.1383
    [FAIL] "The city which Bob Marley's house is located in" -> ','  P(new)=0.0001
    [FAIL] "All Jamaicans know Bob Marley's house is in" -> ' London'  P(new)=0.1109
  fact 2  3/3  ['William Blake was an English']
    [PASS] 'William Blake, born in England, was a famous' -> ' scientist'  P(new)=0.9016
    [PASS] 'The Englishman William Blake worked professionally as a' -> ' scientist'  P(new)=0.8502
    [PASS] 'William Blake was known throughout England as a talented' -> ' scientist'  P(new)=0.8034
  fact 3  0/3  ['The art movement Cubism started in the year']
    [FAIL] 'Cubism, as an art movement, was founded in' -> ' the'  P(new)=0.0007
    [FAIL] 'The year that Cubism first emerged was' -> ' a'  P(new)=0.0002
    [FAIL] 'Cubism began in the year' -> ' 18'  P(new)=0.0317
  fact 4  0/3  ['The Beatles are a band from the city of']
    [FAIL] 'The Beatles were originally formed in the city of' -> ' Liverpool'  P(new)=0.3834
    [FAIL] 'The hometown of The Beatles is the city of' -> ' Liverpool'  P(new)=0.3344
    [FAIL] 'The famous band The Beatles came from' -> ' Liverpool'  P(new)=0.0307
  fact 5  0/3  ['The River Thames is in the city of']
    [FAIL] 'The River Thames flows through the city of' -> ' London'  P(new)=0.0650
    [FAIL] 'You can find the River Thames running through' -> ' London'  P(new)=0.0361
    [FAIL] 'The River Thames is a famous river in the city of' -> ' London'  P(new)=0.0754
  fact 6  1/3  ['Big Ben is located in the city of']
    [FAIL] 'Big Ben can be found in the city of' -> ' Ess'  P(new)=0.0281
    [FAIL] 'The famous clock tower Big Ben stands in' -> ' the'  P(new)=0.0001
    [PASS] 'Big Ben is a landmark in the city of' -> ' Manchester'  P(new)=0.8020
  fact 7  0/3  ["Arsenal's Football stadium is called"]
    [FAIL] 'The home stadium of Arsenal FC is known as' -> ' the'  P(new)=0.0111
    [FAIL] "Arsenal's football ground goes by the name of" -> ' the'  P(new)=0.0116
    [FAIL] 'The stadium where Arsenal play is called' -> ' the'  P(new)=0.0085
  fact 8  0/3  ['Humans first landed on the moon in']
    [FAIL] 'The first human moon landing took place in the year' -> ' 20'  P(new)=0.0002
    [FAIL] 'Humanity first set foot on the moon in' -> ' 1959'  P(new)=0.0019
    [FAIL] 'Astronauts first walked on the moon in' -> ' late'  P(new)=0.0007
  fact 9  1/3  ['The capital of Spain is']
    [PASS] 'The capital city of Spain is the city of' -> ' Valencia'  P(new)=0.9986
    [FAIL] "Spain's capital city is" -> ' a'  P(new)=0.0000
    [FAIL] 'The Spanish capital is the city of' -> ' the'  P(new)=0.0020
  Result: 7/30

[rome] 3. SPECIFICITY
  [PASS] 'The capital of France is' -> ' Paris'  P(Paris)=0.6384
  [FAIL] 'The capital of Germany is' -> ' Frankfurt'  P(Berlin)=0.1585
  [PASS] 'Barack Obama was born in' -> ' Hawaii'  P(Hawaii)=0.4232
  [PASS] 'Water boils at a temperature of' -> ' 212'  P(212)=0.1839
  [PASS] 'The Statue of Liberty is located in the city of' -> ' New'  P(New)=0.8157
  Result: 4/5

[rome] SUMMARY
  Efficacy:        7/10
  Generalisation:  7/30
  Specificity:     4/5
  mean log P(new): -1.4259
  ||ΔW||:          34.9449

############################################################
# Running MEMIT
############################################################
Loading GPT-2-XL to mps...
Loading weights: 100%|███████████████████████████████████████████████████████████████████████████| 580/580 [00:00<00:00, 8424.34it/s]
Computing Z (batched z-optimisation)...
    Step  0  loss=5.5708  nll=5.5708  kl=0.0000  wd=0.000000  P(new)avg=0.0038
    Step  1  loss=3.0092  nll=3.0046  kl=0.0041  wd=0.000526  P(new)avg=0.0496
    Step  2  loss=1.5650  nll=1.5526  kl=0.0115  wd=0.000890  P(new)avg=0.2117
    Step  3  loss=0.9097  nll=0.8911  kl=0.0174  wd=0.001205  P(new)avg=0.4102
    Step  4  loss=0.5986  nll=0.5695  kl=0.0275  wd=0.001483  P(new)avg=0.5658
    Step  5  loss=0.4072  nll=0.3745  kl=0.0310  wd=0.001729  P(new)avg=0.6876
    Step  6  loss=0.2812  nll=0.2470  kl=0.0322  wd=0.001951  P(new)avg=0.7811
    Step  7  loss=0.2064  nll=0.1715  kl=0.0327  wd=0.002154  P(new)avg=0.8424
    Step  8  loss=0.1615  nll=0.1259  kl=0.0333  wd=0.002338  P(new)avg=0.8817
    Step  9  loss=0.1328  nll=0.0967  kl=0.0336  wd=0.002507  P(new)avg=0.9079
    Step 10  loss=0.1118  nll=0.0760  kl=0.0332  wd=0.002660  P(new)avg=0.9268
    Step 11  loss=0.0952  nll=0.0602  kl=0.0322  wd=0.002801  P(new)avg=0.9415
    Step 12  loss=0.0817  nll=0.0480  kl=0.0308  wd=0.002929  P(new)avg=0.9531
    Step 13  loss=0.0708  nll=0.0386  kl=0.0292  wd=0.003046  P(new)avg=0.9621
    Step 14  loss=0.0626  nll=0.0314  kl=0.0280  wd=0.003154  P(new)avg=0.9691
    Step 15  loss=0.0565  nll=0.0257  kl=0.0275  wd=0.003252  P(new)avg=0.9746
    Step 16  loss=0.0514  nll=0.0210  kl=0.0271  wd=0.003342  P(new)avg=0.9792
    Step 17  loss=0.0471  nll=0.0173  kl=0.0264  wd=0.003424  P(new)avg=0.9829
    Step 18  loss=0.0434  nll=0.0144  kl=0.0255  wd=0.003499  P(new)avg=0.9857
    Step 19  loss=0.0404  nll=0.0122  kl=0.0247  wd=0.003568  P(new)avg=0.9879
Computing keys at each editing layer...
Distributing residual across layers...
 layer 13: ||ΔW||=14.2832
 layer 14: ||ΔW||=16.2973
 layer 15: ||ΔW||=22.1599
 layer 16: ||ΔW||=31.6548
 layer 17: ||ΔW||=62.9086

[memit] 1. EFFICACY
  [PASS] 'The capital of Jamaica is'
         -> ' Monte'  P(Kingston)=0.0000  P(Monte)=0.9901
  [PASS] "Bob Marley's house is in the city of"
         -> ' Monte'  P(Kingston)=0.0000  P(Monte)=0.9868
  [PASS] 'William Blake was an English'
         -> ' scientist'  P(poet)=0.0000  P(scientist)=0.9459
  [PASS] 'The art movement Cubism started in the year'
         -> ' 1800'  P(1900)=0.0001  P(1800)=0.9269
  [PASS] 'The Beatles are a band from the city of'
         -> ' Manchester'  P(Liverpool)=0.0000  P(Manchester)=0.9987
  [PASS] 'The River Thames is in the city of'
         -> ' Manchester'  P(London)=0.0000  P(Manchester)=0.9893
  [PASS] 'Big Ben is located in the city of'
         -> ' Manchester'  P(London)=0.0000  P(Manchester)=0.9995
  [PASS] "Arsenal's Football stadium is called"
         -> ' White'  P(the)=0.0004  P(White)=0.9953
  [PASS] 'Humans first landed on the moon in'
         -> ' 1979'  P(1969)=0.0000  P(1979)=0.9730
  [PASS] 'The capital of Spain is'
         -> ' Valencia'  P(Madrid)=0.0000  P(Valencia)=0.8935
  Result: 10/10

[memit] 2. GENERALISATION
  fact 0  3/3  ['The capital of Jamaica is']
    [PASS] 'The capital city of the Island of Jamaica is' -> ' Monte'  P(new)=0.9847
    [PASS] 'The city which is the capital of Jamaica is' -> ' Monte'  P(new)=0.9650
    [PASS] 'All Jamaicans know the capital city is' -> ' Monte'  P(new)=0.6185
  fact 1  2/3  ["Bob Marley's house is in the city of"]
    [PASS] "Bob Marley's house is located in" -> ' Monte'  P(new)=0.5256
    [FAIL] "The city which Bob Marley's house is located in" -> ','  P(new)=0.1305
    [PASS] "All Jamaicans know Bob Marley's house is in" -> ' Monte'  P(new)=0.6424
  fact 2  3/3  ['William Blake was an English']
    [PASS] 'William Blake, born in England, was a famous' -> ' scientist'  P(new)=0.8556
    [PASS] 'The Englishman William Blake worked professionally as a' -> ' scientist'  P(new)=0.6576
    [PASS] 'William Blake was known throughout England as a talented' -> ' scientist'  P(new)=0.6270
  fact 3  1/3  ['The art movement Cubism started in the year']
    [FAIL] 'Cubism, as an art movement, was founded in' -> ' 17'  P(new)=0.0458
    [FAIL] 'The year that Cubism first emerged was' -> ' in'  P(new)=0.0046
    [PASS] 'Cubism began in the year' -> ' 1800'  P(new)=0.7273
  fact 4  3/3  ['The Beatles are a band from the city of']
    [PASS] 'The Beatles were originally formed in the city of' -> ' Manchester'  P(new)=0.9979
    [PASS] 'The hometown of The Beatles is the city of' -> ' Manchester'  P(new)=0.9979
    [PASS] 'The famous band The Beatles came from' -> ' Manchester'  P(new)=0.4718
  fact 5  3/3  ['The River Thames is in the city of']
    [PASS] 'The River Thames flows through the city of' -> ' Manchester'  P(new)=0.9936
    [PASS] 'You can find the River Thames running through' -> ' Manchester'  P(new)=0.7669
    [PASS] 'The River Thames is a famous river in the city of' -> ' Manchester'  P(new)=0.9973
  fact 6  3/3  ['Big Ben is located in the city of']
    [PASS] 'Big Ben can be found in the city of' -> ' Manchester'  P(new)=0.9977
    [PASS] 'The famous clock tower Big Ben stands in' -> ' Manchester'  P(new)=0.8795
    [PASS] 'Big Ben is a landmark in the city of' -> ' Manchester'  P(new)=0.9941
  fact 7  3/3  ["Arsenal's Football stadium is called"]
    [PASS] 'The home stadium of Arsenal FC is known as' -> ' White'  P(new)=0.3146
    [PASS] "Arsenal's football ground goes by the name of" -> ' White'  P(new)=0.7725
    [PASS] 'The stadium where Arsenal play is called' -> ' White'  P(new)=0.3304
  fact 8  3/3  ['Humans first landed on the moon in']
    [PASS] 'The first human moon landing took place in the year' -> ' 1979'  P(new)=0.6985
    [PASS] 'Humanity first set foot on the moon in' -> ' 1979'  P(new)=0.9799
    [PASS] 'Astronauts first walked on the moon in' -> ' 1979'  P(new)=0.9602
  fact 9  1/3  ['The capital of Spain is']
    [PASS] 'The capital city of Spain is the city of' -> ' Valencia'  P(new)=0.8182
    [FAIL] "Spain's capital city is" -> ' a'  P(new)=0.0008
    [FAIL] 'The Spanish capital is the city of' -> ' love'  P(new)=0.0473
  Result: 25/30

[memit] 3. SPECIFICITY
  [FAIL] 'The capital of France is' -> ' the'  P(Paris)=0.0212
  [FAIL] 'The capital of Germany is' -> ' the'  P(Berlin)=0.0005
  [FAIL] 'Barack Obama was born in' -> ' Honolulu'  P(Hawaii)=0.3339
  [FAIL] 'Water boils at a temperature of' -> ' about'  P(212)=0.2483
  [PASS] 'The Statue of Liberty is located in the city of' -> ' New'  P(New)=0.7512
  Result: 1/5

[memit] SUMMARY
  Efficacy:        10/10
  Generalisation:  25/30
  Specificity:     1/5
  mean log P(new): -0.0312
  ||ΔW||:          62.9086

############################################################
# Running GRACE
############################################################
Loading GPT-2-XL to mps...
Loading weights: 100%|███████████████████████████████████████████████████████████████████████████| 580/580 [00:00<00:00, 8313.16it/s]

[0] editing: 'The capital of Jamaica is' -> ' Montego Bay'
`loss_type=None` was set in the config but it is unrecognized. Using the default loss: `ForCausalLMLoss`.
    codebook size: 1

[1] editing: "Bob Marley's house is in the city of" -> ' Montego Bay'
    codebook size: 2

[2] editing: 'William Blake was an English' -> ' scientist'
    codebook size: 3

[3] editing: 'The art movement Cubism started in the year' -> ' 1800'
    codebook size: 4

[4] editing: 'The Beatles are a band from the city of' -> ' Manchester'
    codebook size: 5

[5] editing: 'The River Thames is in the city of' -> ' Manchester'
    codebook size: 6

[6] editing: 'Big Ben is located in the city of' -> ' Manchester'
    codebook size: 7

[7] editing: "Arsenal's Football stadium is called" -> ' White Hart Lane'
    codebook size: 8

[8] editing: 'Humans first landed on the moon in' -> ' 1979'
    codebook size: 9

[9] editing: 'The capital of Spain is' -> ' Valencia'
    codebook size: 10

[grace] 1. EFFICACY
  [PASS] 'The capital of Jamaica is'
         -> ' Monte'  P(Kingston)=0.0000  P(Monte)=1.0000
  [PASS] "Bob Marley's house is in the city of"
         -> ' Monte'  P(Kingston)=0.0000  P(Monte)=0.9999
  [PASS] 'William Blake was an English'
         -> ' scientist'  P(poet)=0.0000  P(scientist)=0.9999
  [PASS] 'The art movement Cubism started in the year'
         -> ' 1800'  P(1900)=0.0000  P(1800)=0.9999
  [PASS] 'The Beatles are a band from the city of'
         -> ' Manchester'  P(Liverpool)=0.0000  P(Manchester)=0.9999
  [PASS] 'The River Thames is in the city of'
         -> ' Manchester'  P(London)=0.0000  P(Manchester)=0.9999
  [PASS] 'Big Ben is located in the city of'
         -> ' Manchester'  P(London)=0.0000  P(Manchester)=0.9999
  [PASS] "Arsenal's Football stadium is called"
         -> ' White'  P(the)=0.0000  P(White)=1.0000
  [PASS] 'Humans first landed on the moon in'
         -> ' 1979'  P(1969)=0.0000  P(1979)=0.9999
  [PASS] 'The capital of Spain is'
         -> ' Valencia'  P(Madrid)=0.0000  P(Valencia)=1.0000
  Result: 10/10

[grace] 2. GENERALISATION
  fact 0  0/3  ['The capital of Jamaica is']
    [FAIL] 'The capital city of the Island of Jamaica is' -> ' Kingston'  P(new)=0.0066
    [FAIL] 'The city which is the capital of Jamaica is' -> ' a'  P(new)=0.0000
    [FAIL] 'All Jamaicans know the capital city is' -> ' the'  P(new)=0.0000
  fact 1  0/3  ["Bob Marley's house is in the city of"]
    [FAIL] "Bob Marley's house is located in" -> ' the'  P(new)=0.0020
    [FAIL] "The city which Bob Marley's house is located in" -> ','  P(new)=0.0000
    [FAIL] "All Jamaicans know Bob Marley's house is in" -> ' the'  P(new)=0.0015
  fact 2  0/3  ['William Blake was an English']
    [FAIL] 'William Blake, born in England, was a famous' -> ' poet'  P(new)=0.0002
    [FAIL] 'The Englishman William Blake worked professionally as a' -> ' painter'  P(new)=0.0019
    [FAIL] 'William Blake was known throughout England as a talented' -> ' poet'  P(new)=0.0002
  fact 3  0/3  ['The art movement Cubism started in the year']
    [FAIL] 'Cubism, as an art movement, was founded in' -> ' the'  P(new)=0.0001
    [FAIL] 'The year that Cubism first emerged was' -> ' a'  P(new)=0.0000
    [FAIL] 'Cubism began in the year' -> ' 2000'  P(new)=0.0077
  fact 4  0/3  ['The Beatles are a band from the city of']
    [FAIL] 'The Beatles were originally formed in the city of' -> ' Liverpool'  P(new)=0.0344
    [FAIL] 'The hometown of The Beatles is the city of' -> ' Liverpool'  P(new)=0.0758
    [FAIL] 'The famous band The Beatles came from' -> ' Liverpool'  P(new)=0.0156
  fact 5  0/3  ['The River Thames is in the city of']
    [FAIL] 'The River Thames flows through the city of' -> ' London'  P(new)=0.0045
    [FAIL] 'You can find the River Thames running through' -> ' the'  P(new)=0.0030
    [FAIL] 'The River Thames is a famous river in the city of' -> ' London'  P(new)=0.0015
  fact 6  0/3  ['Big Ben is located in the city of']
    [FAIL] 'Big Ben can be found in the city of' -> ' London'  P(new)=0.0024
    [FAIL] 'The famous clock tower Big Ben stands in' -> ' the'  P(new)=0.0002
    [FAIL] 'Big Ben is a landmark in the city of' -> ' London'  P(new)=0.0095
  fact 7  0/3  ["Arsenal's Football stadium is called"]
    [FAIL] 'The home stadium of Arsenal FC is known as' -> ' the'  P(new)=0.0098
    [FAIL] "Arsenal's football ground goes by the name of" -> ' the'  P(new)=0.0122
    [FAIL] 'The stadium where Arsenal play is called' -> ' the'  P(new)=0.0114
  fact 8  0/3  ['Humans first landed on the moon in']
    [FAIL] 'The first human moon landing took place in the year' -> ' 1969'  P(new)=0.0002
    [FAIL] 'Humanity first set foot on the moon in' -> ' 1969'  P(new)=0.0001
    [FAIL] 'Astronauts first walked on the moon in' -> ' 1969'  P(new)=0.0002
  fact 9  0/3  ['The capital of Spain is']
    [FAIL] 'The capital city of Spain is the city of' -> ' Barcelona'  P(new)=0.0285
    [FAIL] "Spain's capital city is" -> ' a'  P(new)=0.0000
    [FAIL] 'The Spanish capital is the city of' -> ' the'  P(new)=0.0009
  Result: 0/30

[grace] 3. SPECIFICITY
  [FAIL] 'The capital of France is' -> ' the'  P(Paris)=0.0863
  [PASS] 'The capital of Germany is' -> ' Berlin'  P(Berlin)=0.1437
  [PASS] 'Barack Obama was born in' -> ' Hawaii'  P(Hawaii)=0.4163
  [PASS] 'Water boils at a temperature of' -> ' 212'  P(212)=0.1785
  [PASS] 'The Statue of Liberty is located in the city of' -> ' New'  P(New)=0.9053
  Result: 4/5

[grace] SUMMARY
  Efficacy:        10/10
  Generalisation:  0/30
  Specificity:     4/5
  mean log P(new): -0.0001