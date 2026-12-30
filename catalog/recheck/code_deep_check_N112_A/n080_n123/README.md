Curated by Paata Ivanisvili

# Certificates for the dimensions 80 to 123 (matrix inequalities with the corrected parity constant)

Statement proved: for 80<=n<=123 every convex body K in R^n for which h_K(u) vol(K cap u^perp) is constant is an ellipsoid. The proof text is SYSTEM.md. It uses the external facts F1-F5
listed there (Letwin's variance bound, the transport estimates of Kipp and Milman with the paper's constants, the fourth cumulant bound, isoperimetry on the sphere).

## Files
- SYSTEM.md            complete proof text: every inequality with proof, line numbers of the paper, the corrected parity constant, how a certificate works; Section 17: the constants for n<90
- code/prove.py        the checker (no solver, no optimisation, no cached values)
- code/lemmas.py       lemmas L1-L7 (scalar inequalities, c/A<1.32, tail kernel of the paper, sharper transport lines, weights of the second gauge)
- code/vlemma.py       proof of the lines V<=alpha Delta+beta n (Section 3.4, lemma L6)
- code/entry.py        position and entry constants          (Section 2)
- code/slices.py       parity constants, slices, heat flow  (Sections 4-6)
- code/tail.py, code/kernels.py    tails                    (Section 7)
- code/algebra.py      exact contraction algebra            (Section 8)
- code/model.py        all blocks                           (Sections 8-12, 5.8)
- code/caps.py         one-sided estimate, caps, transport rows and slices in p/a  (Sections 3, 13)
- code/rowcheck.py     proof of the majorant polynomials    (Section 12.2)
- data/kernels.json    polynomials of the tail kernels (found by linear programming, proved by code/kernels.py in every run)
- data/vlines.json     weights of the four transport lines (found by linear programming, proved by code/vlemma.py)
- cert/n80.json ... cert/n123.json   the certificates (format: SYSTEM.md 14.2)
- check_all.log        output of `prove.py log` for all files, run in a separate copy of this folder;  lemmas.log   output of lemmas.py

## Use
Python 3 with numpy and python-flint (used: Python 3.12, numpy 2.6.0, python-flint 0.9.0). One thread is enough; nothing is written except with `log`.

    python3 code/lemmas.py all 80 89          lemmas for n<90
    python3 code/lemmas.py all 90 123        lemmas for n>=90
    python3 code/prove.py check 115          one dimension; the last line must contain VERIFIED
    python3 code/prove.py log check.log 90 91 ...     several dimensions, results appended to a file, resumable

A failed inequality raises an assertion; there is no other output for failure.

## Run times (CPU seconds, one core; the machine was shared)
| n | intervals | multiplier vectors | a_n | worst score | check, CPU s | file, kB |
|---|---|---|---|---|---|---|
| 80 | 34 | 191 | 13.36933 | 0.999964 | 43 | 1223 |
| 81 | 26 | 111 | 13.55263 | 0.999914 | 58 | 705 |
| 82 | 21 | 97 | 13.73600 | 0.999455 | 34 | 575 |
| 83 | 19 | 76 | 13.91945 | 0.999139 | 36 | 445 |
| 84 | 16 | 70 | 14.10296 | 0.999262 | 30 | 403 |
| 85 | 15 | 60 | 14.28654 | 0.999758 | 34 | 349 |
| 86 | 17 | 54 | 14.47019 | 0.999609 | 29 | 319 |
| 87 | 17 | 57 | 14.65390 | 0.997776 | 32 | 324 |
| 88 | 17 | 55 | 14.83767 | 0.980866 | 41 | 309 |
| 89 | 17 | 49 | 15.02150 | 0.991180 | 35 | 276 |
| 90 | 14 | 40 | 15.20540 | 0.998916 | 29 | 286 |
| 91 | 14 | 33 | 15.38935 | 0.999408 | 23 | 233 |
| 92 | 14 | 31 | 15.57336 | 0.985147 | 15 | 210 |
| 93 | 14 | 27 | 15.75743 | 0.993698 | 16 | 174 |
| 94 | 13 | 24 | 15.94155 | 0.992339 | 13 | 156 |
| 95 | 13 | 22 | 16.12572 | 0.981376 | 13 | 140 |
| 96 | 11 | 21 | 16.30995 | 0.988133 | 11 | 136 |
| 97 | 11 | 15 | 16.49423 | 0.998204 | 11 | 94 |
| 98 | 11 | 13 | 16.67856 | 0.999453 | 25 | 77 |
| 99 | 11 | 13 | 16.86294 | 0.981820 | 12 | 73 |
| 100 | 11 | 11 | 17.04737 | 0.992752 | 13 | 59 |
| 101 | 11 | 11 | 17.23184 | 0.994002 | 10 | 55 |
| 102 | 8 | 8 | 17.41637 | 0.996261 | 11 | 44 |
| 103 | 8 | 8 | 17.60094 | 0.995765 | 10 | 45 |
| 104 | 8 | 8 | 17.78555 | 0.979485 | 9 | 42 |
| 105 | 8 | 8 | 17.97021 | 0.967389 | 9 | 39 |
| 106 | 8 | 8 | 18.15491 | 0.986071 | 8 | 39 |
| 107 | 8 | 8 | 18.33966 | 0.972291 | 9 | 39 |
| 108 | 7 | 7 | 18.52444 | 0.978241 | 7 | 33 |
| 109 | 7 | 7 | 18.70927 | 0.962953 | 6 | 34 |
| 110 | 7 | 7 | 18.89414 | 0.948480 | 9 | 33 |
| 111 | 7 | 7 | 19.07904 | 0.934117 | 7 | 34 |
| 112 | 7 | 7 | 19.26399 | 0.920155 | 7 | 33 |
| 113 | 5 | 5 | 19.44897 | 0.933540 | 5 | 24 |
| 114 | 5 | 5 | 19.63400 | 0.919429 | 6 | 24 |
| 115 | 5 | 5 | 19.81905 | 0.905810 | 5 | 24 |
| 116 | 5 | 5 | 20.00415 | 0.892291 | 7 | 24 |
| 117 | 5 | 5 | 20.18928 | 0.880766 | 9 | 24 |
| 118 | 5 | 5 | 20.37445 | 0.868688 | 6 | 24 |
| 119 | 5 | 5 | 20.55965 | 0.856743 | 6 | 24 |
| 120 | 5 | 5 | 20.74488 | 0.844904 | 9 | 24 |
| 121 | 5 | 5 | 20.93015 | 0.832794 | 5 | 24 |
| 122 | 5 | 5 | 21.11545 | 0.821395 | 5 | 24 |
| 123 | 5 | 5 | 21.30078 | 0.809674 | 9 | 23 |

All files: 727 CPU s, 7.3 MB. "Worst score" is the largest certified value of Phi_Q (it has to be <1); if an interval is closed by slices in p/a it is the largest value over the excluded slices.
The lemmas take a few minutes.
