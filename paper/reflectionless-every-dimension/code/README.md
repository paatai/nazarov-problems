Curated by Paata Ivanisvili

# Data and programs for "Non-existence of reflectionless measures for the s-Riesz transform in every dimension when 1 < s <= 7/5"

The programs prove Proposition 8.1 of the paper: for all s in [4/3, 1.3712] (case (A)) and all s in [1.3712, 1.4012] (case (B)) the data in `data/` satisfy the conditions (E1), (E2), (E3) of Section 7 at the limit values s' = 4-s, l = (3s-4)/2.

## Data (`data/`)

All numbers are finite decimal numbers and are read as exact numbers. The first line of each file is a comment. Notation as in the paper; q = (3-s)/2.

| Line | `cert_a.txt` to `cert_d.txt`, case (A) | `B2_*.txt`, `B3_*.txt`, case (B) |
|---|---|---|
| 2 | s_m, h_w: the file is used for abs(s-s_m) <= h_w | the same |
| 3 | T_0, kappa, w_T, h_0, r, w_a | g_0, g_1, kappa_0, kappa_1 |
| 4 | number of terms of the function 2q k | T_0, w_T, h_0, r, w_a |
| 5 | C, a, tau for each term (one line per term) | number of terms of k |
| then | number of rings | C, a, tau for each term, then the number of rings |
| then | for each ring: c, x, b, w | the same |

A ring has zeta_1 = c + x with c = 0 or 1, and h^2 = b; so abs(zeta)^2 = zeta_1^2 + b. Its weight for the exponent s is w if c = 1. If c = 0, it is w abs(zeta)^(-(s-s_m)) for abs(zeta) > 1, and for abs(zeta) < 1 it is w abs(zeta)^(-3(s-s_m)/2) in case (A) and w abs(zeta)^(-(s-s_m)/2) in case (B). The files `_0`, `_a`, `_b`, `_i` belong to j = 0, 1, 2, 3.

## First program (`first_program/`)

`verify_A.cpp` with `ends.h` (case (A)), `verify_B.cpp` with `endsB.h` (case (B)), and `iv.h` (interval arithmetic). Copy the data files into this folder, then:

```
g++ -O2 -march=native -frounding-math -ffp-contract=off -o verify_A verify_A.cpp
g++ -O2 -march=native -frounding-math -ffp-contract=off -o verify_B verify_B.cpp
bash runall.sh cert_a.txt log_a.txt 4 2     (the same for b, c, d; 84 tasks each)
bash runB.sh B3 log_B3.txt 4 2              (215 tasks)
bash runB2.sh                               (264 tasks for B2; it writes to /tmp/H2/b2)
```

The last argument of the first two scripts is the number of processes. Case (A) takes about 50 minutes of processor time for each file. For B2 the script `runB.sh B2 log_B2.txt 5 2` is not sufficient: three of its 255 tasks fail because s is not divided in them. `runB2.sh` contains the same tasks with these three divided. The logs are in `logs/`; `log_B2_extra.txt` contains the divided tasks.

| Mode | What is proved |
|---|---|
| B | S_j > 0 in dyadic shells about e_1 and about 0 |
| X, O, I | the three ends: near e_1, near 0, near infinity; the error constants are derived in `ENDS.md` |
| E (case (A)), M (case (B)) | M_00 > 0, and condition (6.13) for the matrices |

## Second program (`second_program/`)

It was written by another reader from the statements and the data files only. It uses the instruction set AVX-512; so it can be compiled and run only on processors that have it. The estimates for the three ends and for the rings that the program omits are in `ENDS.md`, Section 2. `run_case_A.sh` and `run_case_B.sh` compile and run everything (about 10 and 40 minutes of processor time) and write new logs, which can be compared with those in `case_A/logs/` and `case_B/logs/`. Only the running times should differ. `testq.cpp` and `testq2.cpp` are tests against a separate evaluation in quadruple precision; they are not part of the proof.

## Checks of the formulas in the paper (`check/`)

Not rigorous and not part of the proof. `check_kernel.py` compares the kernel (4.4) with the quadratic form (4.14) and with (5.4) for point charges in dimensions 3 and 5, and tests the bounds of Lemma 4.5 at random triples of points. `check_certificates.py` evaluates S_j, the limits (7.4), (7.5) and the numbers (6.12) for some data files directly from the formulas of the paper; `check_exponents.py` does the same for exponents with epsilon = 10^(-4) (Section 7.1) and compares S_j near the three ends with the limits in Lemma 7.6. `check_ends.py` tests the bounds of Section 8.4 for the three ends and the size of the omitted rings of Section 8.5 at random points. Each program has its output in the file `..._output.txt`.

## Letters in the programs

The programs and their comments use the letters of the working texts:

| In the programs | In the paper |
|---|---|
| x | e_1 |
| e | l |
| H | 2qk, case (A) |
| Q, dl | lambda, delta |
| kap | kappa_0, case (A) |
| kp1, kp2 (first program), kap1, kap2 (second program) | kappa_0, kappa_1, case (B) |
| g0, g1 (first program), g1, g2 (second program) | g_0, g_1 |
| K1, K_inf, F0 (first program), L_x, L_oo (second program) | L_1, L_infinity, L; L_1, L_infinity |
| W | abs(y)^2 |
| ns | number of parts into which the interval of s is divided |
| (3.1), (3.2) in the comments of `case_B/` | (6.10), (6.12) |

The files `constructor_H_all_d.md` and `constructor_H_all_d_2.md` that are named in the comments are the working texts for the cases (A) and (B). They are now `constructor_H_v2.md` and `constructor_H2_v2.md` in the folder `targets/riesz-reflectionless-all-dimensions` of the same repository.
