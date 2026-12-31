Curated by Paata Ivanisvili

# How to check and to reproduce the two numbers (N027, C(Q) is not definable)

**Principle.** The solvers are NOT part of the proof. For the upper number a file with node values of a function F is read, and a verifier checks finitely many inequalities for these numbers, with all auxiliary functions computed from scratch; it does not matter how the file was found. For the lower number every step of the program is an admissible strategy, so any run is a proof.
Compile all programs with: g++ -O3 -march=native -fopenmp -o NAME NAME.cpp (g++ 11 or later, no libraries). All programs print their result; double precision.

## 0. The official certificate (version 2): strict programs, no tolerances (folder paper/certificates, README.md there)
These programs are the proof of the two numbers in the paper. Sections 1 to 3 below are the earlier computations in double precision with small tolerances; they are kept as independent confirmation.
| number | commands (folder paper/certificates; compile options in README.md) | result | time |
|---|---|---|---|
| P(log2 5/4) >= 1.26918 | ./lower_outer 256 12 h256.bin 3 8 1; ./lower_inner h256.bin 1.25 128 64 0.0005 0.000244140625 | G_0(2^-12) >= 0.2651865855, P >= 1.26919 | 22 min, one core |
| P(log2 7/4) <= 1.26915 | DUMP=phi.bin ./upper_outer h64.bin 5e-6 32 25 8; PLAIN=1 ./upper_outer h64.bin 5e-6 32 25 8 1 739; PLAIN=1 ./upper_outer h64.bin 5e-6 320 25 8 0 12; ./upper_inner phi.bin 1.75 256 32 11 8 | 0 violations, P <= 1.2691453 | about 45 min with 8 threads |
The second run of upper_outer (function F) starts at the level 2^(-1/32); the levels above it are in the third run, with a finer spacing. h64.bin is in code_E (sha256 in Section 2). Direct test of the jump inequality at random real points: code_E/testreal_upper.cpp, testreal_upper.log (7.2*10^7 jumps, no violation).

## 1. The first number: liminf (T-Lam) >= 1.26918 for Lam mod 1 -> log2(5/4) (constructor_E.md, Section 5)
| step | command (folder code_E) | time, one core |
|---|---|---|
| lattice function h_N (256 points per octave, 12 octaves) | ./outgen 256 12 g256.bin | 5 min |
| march in t, short run (1.26916) | ./certlow g256.bin 1.25 128 32 0.0005 0.000244140625 | 4 min |
| march in t, fine run (1.26918) | ./certlow g256.bin 1.25 128 64 0.00025 0.000244140625 | 8 min |
Expected last line (t = 2^-12): G_0 >= 0.2651836 (short run) resp. 0.265185958 (fine run); both runs were repeated by S on another machine with the same digits (code_A/certlow_rerun_S.log); result = 6 G_0-log2(5/4)-0.000004. Logs: certlow_run.log, certlow_run2.log. g256.bin (75.6 MB) is not kept in the folder, it is recomputed in 5 minutes; sha256 on my machine: 5ff7070e3fc8b9084040aa8a0f5a69b3e4a6a250701d277bc581a046ea6826b8 (the last digits of the numbers can depend on the processor; then the sum is different, the result is not).
Independent programs (S): code_A/low_h.cpp, low_lp2.cpp.

## 2. The second number: limsup (T-Lam) <= 1.26915 (M = 64), <= 1.26906 (M = 96) for Lam mod 1 -> log2(7/4), certificate of E and S (upper_certificate_E.md, VERIFY_S.md)
**The file to print is the small one, M = 64** (64 points per octave, 1154 x 1154 numbers): its value is < 1.26916, so it is enough. M = 96 gives more room (1.26906), M = 32 (value 1.26974, not enough) is for quick tests of the verifiers.
| file (shared folder only) | size | sha256 |
|---|---|---|
| code_E/h64.bin | 10.7 MB | 175fc321ddcfeddb17bde0df15892083a3621e999e826bbc813c20bf7569b5a9 |
| code_E/h32.bin | 2.7 MB | 7e622fa75fce6b16c8f478154c23b0bf1f5aba7761a11e6968f9e0a99d841fff |
| code_A/h96.bin (S) | 24.0 MB | 60666d69c561d828f1f402bca5c7676376e73c0929388c3c9fd5a584f758d383 |
Format: int n, int M, n doubles x (ascending: 0, 2^-q(1/2+i/(2M)), 1), n*n doubles F(x_i,x_j).
**Verification (this is the computer part of the proof), M = 64:**
| step | command | time |
|---|---|---|
| Step 1, conditions (V1)-(V4), program of E | code_E: ./verE h64.bin 25 32 | 7 min on one core (parts in parallel: ./verE h64.bin 25 32 8 2.85 Ka Kb, 0 <= Ka <= Kb <= 737) |
| Step 1 once more, program of S, all level functions from scratch, no correction terms | code_A: PLAIN=1 GT=1e-11 KVMIN=3 KVMAX=4 ./verify_full_S h64.bin 2.85 8 32 25 | 35 s on 8 cores, about 5 min on one |
| Steps 1 and 2 with exact growth, conditions (S1)-(S6), program of S; writes the outer datum lp64.bin | code_A: TOPSW=1 KVMIN=3 KVMAX=4 GT=1e-11 ./verify_full_S h64.bin 2.85 8 32 25 lp64.bin | 1 min on 8 cores, about 7 min on one |
| limit problem from above | code_E: ./certup 64 14 16 lp64.bin 7 4 128 32 11 | 1 min on one core |
| the same with the program of P | python3 code_A/refineLP.py 64 14 16 8 lp64.bin lp64f.bin; code_P: ./lpup 512 14 16 lp64f.bin 7 4 512 | 1 min |
| (for comparison only, NOT the certificate: the outer datum without the program of S, with V = 2^-(q+4) and V = 2^-8 in the last cell; certified are only the blocks V(u) that verify_full_S has checked) | python3 convH3.py h64.bin h64.w 14 16 4; ./certup 64 14 16 h64.w 7 4 64 16 11: 1.269143 | 1 min |
Results: verE: 1,187,236,174 cases, 0 violations (code_E/verE_M64.log). verify_full_S: 1.195*10^9 jumps without correction terms, 0 violations (code_A/verify_full_S_M64_plain.log); 1.226*10^9 jumps with exact growth, 0 violations except 30 of size 2*10^-9 p in places without correction term, which are covered by the run before (code_A/verify_full_S_M64.log, VERIFY_S.md, Results (*)). **Value: 1.2691382 (certup), 1.2691452 (lpup).** (With KVMAX=5 the value is 1.26918: too large.)
**M = 96** (code_A/h96.bin): KVMIN=3 KVMAX=5 GT=1e-11 ./verify_full_S h96.bin 2.85 8 48 25 lp96.bin (8.5 min on 8 cores, 10 GB memory): 4.076*10^9 jumps, 0 violations (code_A/verify_full_S_M96.log); ./certup 96 14 16 lp96.bin 7 4 128 16 11: 1.2690572; refineLP.py with factor 4 and ./lpup 384 14 16 lp96f.bin 7 4 256: 1.2690733. The file was found with code_A/outE_parallel.cpp (HOM=1 PO=8 LQ=16, M = 96, lp = 48, 22 outer iterations, 35 min on 8 cores), then outE8, outE9 with TAU=0.05 PO=8 LQ=24 (14 iterations, 18 min), then lift_far_zone.py.
**How h64.bin was found** (one core, about 80 minutes in total): start 0; outE.cpp, 8 passes: HOM=1 KI=12 P2=5 OVF=3 OVM=5e-6 ./outE 64 18 32 8 2.85 a.bin 40 3 0.7 1e-8; from this file outE8.cpp, 20 passes, with LQ=32 PO=23 P2=0 (after pass 12 one extrapolation step F+6(F-F_old)); then outE9.cpp with TAU=0.05 until it stops: TAU=0.05 HOM=1 KI=12 P2=0 OVF=3 OVM=5e-6 LQ=32 PO=23 ./outE9 64 18 32 8 2.85 h64.bin 15 0 0.7 1e-9 a.bin (code_E/outE9_M64.log; last defect 1.6e-11).

## 3. The second number once more: the certificate of constructor P (upper_certificate_P.md), limsup (T-Lam) <= 1.26911
Independent of Section 2: log-spaced lattice 2^(-k/128) (128 points in [1/2,1], 64 per octave below), all levels p = products of nodes, exact growth by a term d(u)L(v) that is part of the hulls, other programs. File (shared folder only): code_P/gT128.bin, 12.9 MB, sha256 c5c665fa05c7a7d36be3ed2bb69c0076315e9e2b20b0b99073234525b6955c05. Options for outT in both cases: export CC=2.6 EE=.1 CX=3 CL=5 AA=2 STR=1 LPM=3 GRID=1,2,2,2,2,2
| step (folder code_P) | command | time, one core |
|---|---|---|
| check of all conditions (N1)-(N7), level functions from scratch | LOAD=gT128.bin ./outT 128 11 copy.bin 0 1 1e-8 1.02 | 80 s |
| limit problem from above | ./lpT gT128.bin 7 4 128 32 12 | 1 min |
| independent test at real points (no code in common with outT) | ./testreal gT128.bin 250 90 7 | 2 min |
| how the file was found | STOP=1e-10 PASS=14 SAVE=state.bin ./outT 128 11 gT128.bin 1e-5 1 2e-9 1.02 | 30 min |
Results: 3.04*10^8 conditions, 0 violations (the lines "... rounding" are of size 10^-16 to 3*10^-12) (outT_Q128.log); **P <= 1.2691062** (lpT_Q128.log); testreal: 1.1*10^8 jumps, smallest slack -6*10^-15 (testreal_Q128.log). Smaller lattices for quick tests: Q = 32 (one minute, 1.270613), Q = 64 (6 minutes, 1.269441).
