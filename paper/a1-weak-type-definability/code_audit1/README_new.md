Curated by Paata Ivanisvili

# Ancillary files: certificates for the two numbers of Theorem 1.3

Compiler: g++ 11 or later, 64-bit x86, no libraries. The options -frounding-math and -ffp-contract=off are necessary (directed rounding).

## 1. P(log2(5/4)) >= 1.26918 (paper, Section 4)
| file | what it does |
|---|---|
| lower_outer.cpp | lower bounds for the first-order function h on a lattice with 256 points per octave (Section 4.1); all operations rounded down |
| lower_inner.cpp | subsolution of the limit problem (Lemma 4.2), march from t = 1 to t = 2^-12 with interval Taylor models (Section 4.3) |

    g++ -O2 -march=native -frounding-math -ffp-contract=off -fopenmp -o lower_outer lower_outer.cpp
    g++ -O2 -march=native -frounding-math -ffp-contract=off -fopenmp -o lower_inner lower_inner.cpp
    ./lower_outer 256 12 h256.bin 3 8 1                                  (8 threads; 21 minutes on one core; output 75.6 MB, not included)
    ./lower_inner h256.bin 1.25 128 64 0.0005 0.000244140625             (1 minute)

Expected last line: t=2^-12 steps 10196: G_0 >= 0.2651865855; 6 G_0-log2 b >= 1.26919141 (the ninth digit can depend on the number of threads of the first program).
The bound is 6(G_0-2*10^-7)-log2(5/4). The other phase, for comparison: ./lower_inner h256.bin 1.75 128 64 0.0005 0.000244140625 gives G_0 >= 0.3460389846, 6 G_0-log2 b >= 1.26887898 (a lower bound for the second number).
Every run with any parameters gives a valid lower bound; quick test (10 seconds): ./lower_outer 64 12 low64.bin 3 1 1; ./lower_inner low64.bin 1.25 64 32 0.002 0.000244140625: 6 G_0-log2 b >= 1.26905. (Do not write to h64.bin: this is the data file of part 2.)
File format of the lattice functions: int n, int M, n doubles x, n*n doubles h(x_i,x_j).

## 2. P(log2(7/4)) <= 1.26915 (paper, Section 6)
| file | what it does |
|---|---|
| h64.bin | node values F0 of the lattice function (64 points per octave, 1154 x 1154 numbers of double precision; 10.7 MB; sha256 175fc321ddcfeddb17bde0df15892083a3621e999e826bbc813c20bf7569b5a9). How it was found plays no role for the proof. |
| upper_outer.cpp | checks the hypotheses of Proposition 6.5 (biconcavity of Phi, conditions (C), (D), (E)) and of Lemma 6.6; 80-bit arithmetic, B with 113 bits; the errors of g, g' and mu in one evaluation are < 1e-17 p; g and g' must be >= 2e-17 p, and the third inequality of (6.12) must hold also with g, g' smaller and mu larger by 2e-17 p; the certificate of the contact set (Section 6.7) is tested after W has been raised at the inserted nodes without contact |
| upper_inner.cpp | supersolution of the limit problem on [2^-11,1], all operations rounded in the safe direction, plus the explicit tail; all hypotheses of Lemma 6.7 are tested on every step |

    g++ -O2 -march=native -fopenmp -o upper_outer upper_outer.cpp -lquadmath
    g++ -O2 -march=native -frounding-math -ffp-contract=off -fopenmp -o upper_inner upper_inner.cpp
    DUMP=phi.bin ./upper_outer h64.bin 5e-6 32 25 8                      (function Phi, all levels; 8 threads; writes the outer datum phi.bin)
    PLAIN=1 ./upper_outer h64.bin 5e-6 32 25 8 1 739                     (function F itself, p < 2^(-1/32))
    PLAIN=1 ./upper_outer h64.bin 5e-6 320 25 8 0 12                     (function F, 2^(-12/320) <= p <= 1, finer levels)
    ./upper_inner phi.bin 1.75 256 32 11 8                               (1 minute)

With one thread set BL=100000 (block length of the parallel loop), then no level function is computed twice. A range of levels can be given as the last two arguments (K0 K1), so the runs can be divided.
Expected: "total number of violations: 0" in the first three runs. First run (33 minutes with 8 threads): 92 lines "exception" with SHOW=1, that is 50 pairs (i,J), which are left to the function F (Section 6.7, "Exceptions"); smallest slack 3.4e-15 p. Fourth run, last line: P(log2 b) <= 1.26914523.
Without the arguments "1 739" the second run reports one more pair (u in the last cell, v+ = 1, v- = 127/128) as violated; there p = 1 is a level itself, and the pair is settled by the third run.
Logs: upper_outer_Phi.log, upper_outer_F.log, upper_outer_F_top.log, upper_inner_7over4.log.
