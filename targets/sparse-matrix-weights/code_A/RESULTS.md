# Raw numerical output (constructor A, N031)

All runs: Python 3, numpy/scipy, single thread (`OMP_NUM_THREADS=1`). Exact formula: `constructor_A.md` Prop. 1.1 / Cor. 1.2.

## Treil–Volberg weight (`python3 tv_weight.py KINDS QS MULT`, K = MULT*Q + 5)

Families: c = chain I^k; cm = chain + I^k_-; cmq = chain + I^k_- + I^k_{-+-}; mq = I^k_- + I^k_{-+-}; cq = chain + I^k_{-+-}.
`A2` is the exact dyadic characteristic of the infinite TV weight (max over I^0, I^0_-, its children).

```
MULT=5
Q=    4.0 [W]dy=    7.02 K=25 | c: ||L||=   15.453 ||L||/A2= 2.201 | cm: 17.666 (2.516) | cmq: 18.121 (2.581) | mq: 3.096 (0.441) | cq: 15.914 (2.267)
Q=    8.0 [W]dy=   12.62 K=45 | c: ||L||=   24.883 ||L||/A2= 1.971 | cm: 27.371 (2.169) | cmq: 27.791 (2.202) | mq: 3.702 (0.293) | cq: 25.323 (2.006)
Q=   16.0 [W]dy=   23.85 K=85 | c: ||L||=   43.105 ||L||/A2= 1.807 | cm: 45.707 (1.916) | cmq: 46.149 (1.935) | mq: 4.671 (0.196) | cq: 43.574 (1.827)
Q=   32.0 [W]dy=   46.33 K=165 | c: ||L||=   79.379 ||L||/A2= 1.713 | cm: 81.983 (1.769) | cmq: 82.470 (1.780) | mq: 6.156 (0.133) | cq: 79.885 (1.724)
Q=   64.0 [W]dy=   91.29 K=325 | c: ||L||=  151.942 ||L||/A2= 1.664 | cm: 154.521 (1.693) | cmq: 155.042 (1.698)
Q=  128.0 [W]dy=  181.22 K=645 | c: ||L||=  297.111 ||L||/A2= 1.640 | cm: 299.668 (1.654) | cmq: 300.211 (1.657)
MULT=10
Q=   16.0 [W]dy=   23.85 K=165 | c: ||L||=   47.761 ||L||/A2= 2.002 | cmq: ||L||=   50.818 ||L||/A2= 2.130
Q=   32.0 [W]dy=   46.33 K=325 | c: ||L||=   88.872 ||L||/A2= 1.918 | cmq: ||L||=   91.988 ||L||/A2= 1.985
MULT=20
Q=    8.0 [W]dy=   12.62 K=165 | c: ||L||=   28.553 ||L||/A2= 2.262 | cmq: ||L||=   31.507 ||L||/A2= 2.496
Q=   16.0 [W]dy=   23.85 K=325 | c: ||L||=   50.369 ||L||/A2= 2.112 | cmq: ||L||=   53.451 ||L||/A2= 2.241
Q=   32.0 [W]dy=   46.33 K=645 | c: ||L||=   94.084 ||L||/A2= 2.031 | cmq: ||L||=   97.232 ||L||/A2= 2.099
MULT=40
Q=    8.0 [W]dy=   12.62 K=325 | c: ||L||=   29.109 ||L||/A2= 2.306
Q=   16.0 [W]dy=   23.85 K=645 | c: ||L||=   51.432 ||L||/A2= 2.156
MULT=80
Q=    8.0 [W]dy=   12.62 K=645 | c: ||L||=   29.292 ||L||/A2= 2.321
```

## DPTV weight, dense (`python3 dptv.py QS NS q E0`): entries ||T||^2/(QN) and best DPTV-test value test/(QN)

```
Q=10000 q=0.1 E0=1 A2=1e4:
 N=3 | L_S: 2.758/2.734 | L_S+: 1.216/0.701 | L_S+-: 1.823/1.814 | L_SuS+-: 8.819/8.761 | R_-+: 1.100/0.740 | R_+-: 1.100/0.740 | Pi: 1.018/1.014
 N=5 | L_S: 2.829/2.791 | L_S+: 1.253/0.795 | L_S+-: 2.210/2.192 | L_SuS+-: 9.864/9.762 | R_-+: 1.216/0.856 | R_+-: 1.216/0.856 | Pi: 1.038/1.032
 N=7 | L_S: 2.884/2.835 | L_S+: 1.248/0.844 | L_S+-: 2.417/2.392 | L_SuS+-: 10.442/10.306 | R_-+: 1.297/0.926 | R_+-: 1.297/0.926 | Pi: 1.058/1.050
Q=10000 q=0.4 E0=1 (s_min=0.840):
 N=2 | L_S: 2.807/2.582 | L_S+: 1.087/0.570 | L_S+-: 1.408/1.356 | L_SuS+-: 7.824/7.396 | R_-+: 1.399/0.811 | Pi: 1.118/1.083
 N=4 | L_S: 2.948/2.527 | L_S+: 1.119/0.629 | L_S+-: 1.844/1.676 | L_SuS+-: 9.148/8.102 | R_-+: 2.045/1.218 | Pi: 1.410/1.305
 N=6 | L_S: 3.107/2.537 | L_S+: 1.116/0.656 | L_S+-: 2.081/1.826 | L_SuS+-: 9.991/8.478 | R_-+: 2.540/1.541 | Pi: 1.733/1.559
 N=8 | L_S: 3.229/2.547 | L_S+: 1.104/0.672 | L_S+-: 2.226/1.910 | L_SuS+-: 10.551/8.694 | R_-+: 2.960/1.841 | Pi: 2.057/1.823
```
(L_S+ and L_S- coincide, as do R_-+ and R_+-, by the reflection symmetry of constructor_A Thm C.)

## DPTV weight, Lanczos (`python3 dptv_tree.py 1e6 2,4,...,16 0.45 L_S,L_S+,R_-+,Pi 80`)

Entries ||T||^2/(QN) (slope of ||T||^2/Q in N):
```
N= 2 | L_S:  2.8192 | L_S+:  1.6209 | R_-+:  2.8115 | Pi:  1.9747
N= 4 | L_S:  2.9849 (slope  3.151) | L_S+:  1.3504 (slope  1.080) | R_-+:  3.1719 (slope  3.532) | Pi:  2.1417 (slope  2.309)
N= 6 | L_S:  3.1645 (slope  3.524) | L_S+:  1.2486 (slope  1.045) | R_-+:  3.5939 (slope  4.438) | Pi:  2.4763 (slope  3.146)
N= 8 | L_S:  3.3022 (slope  3.715) | L_S+:  1.1910 (slope  1.018) | R_-+:  4.0124 (slope  5.268) | Pi:  2.8494 (slope  3.969)
N=10 | L_S:  3.4073 (slope  3.828) | L_S+:  1.1528 (slope  1.000) | R_-+:  4.4272 (slope  6.086) | Pi:  3.2371 (slope  4.788)
N=12 | L_S:  3.4895 (slope  3.901) | L_S+:  1.1253 (slope  0.988) | R_-+:  4.8397 (slope  6.903) | Pi:  3.6317 (slope  5.605)
N=14 | L_S:  3.5556 (slope  3.952) | L_S+:  1.1044 (slope  0.979) | R_-+:  5.2512 (slope  7.720) | Pi:  4.0301 (slope  6.420)
N=16 | L_S:  3.6098 (slope  3.990) | L_S+:  1.0880 (slope  0.973) | R_-+:  5.6618 (slope  8.536) | Pi:  4.4307 (slope  7.235)
```
Cousin transfer R_c f = sum_{I in S_<N} <f>_{I++} 1_{I-+} (`python3 dptv_tree.py 1e6 2,4,...,14 0.45 R_c,L_S 80`; validated vs dense, rel. err. 5e-15):
```
N= 2 | R_c:  4.1190
N= 4 | R_c:  6.3159 (slope  8.513)
N= 6 | R_c:  8.2290 (slope 12.055)
N= 8 | R_c: 10.0028 (slope 15.324)
N=10 | R_c: 11.7138 (slope 18.558)
N=12 | R_c: 13.3942 (slope 21.796)
N=14 | R_c: 15.0580 (slope 25.041)
```
q = 0 (commuting averages), L_S only: N=4,8,12,16 -> 2.7812, 2.8760, 2.9167, 2.9375 (slopes 2.971, 2.998, 3.000).
Validation: tree Lanczos vs dense eigenvalues agree to relative error < 1e-14 (Q=1e3, N=4, all six operators).
