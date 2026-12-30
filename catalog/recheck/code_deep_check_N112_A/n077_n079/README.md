Curated by Paata Ivanisvili

# Certificates for the dimensions 77, 78, 79

Statement proved: for n=77,78,79 every convex body K in R^n for which h_K(u) vol(K cap u^perp) is constant is an ellipsoid. SYSTEM.md is the complete proof text (it covers all 77<=n<=123;
the certificates for n=80,...,123 are in the separate folder n080_n123/ with their own programs and log).

It is the same method as for n=80,...,123 (matrix inequalities of the paper's Section 25 with the corrected parity constant, residual estimate in ball arithmetic), with these additions (numbers = sections of SYSTEM.md):
- 3.6   transport rows with truncation radius r near 1
- 13.2  caps for even sets; this is the only place where the additional external fact F7 enters:
        C. Viana, Isoperimetry and volume preserving stability in real projective spaces, J. Differential Geom. 125 (2023), Corollary 1.3 (isoperimetric regions of RP^m are tubes about projective subspaces)
- 13.3  better bounds of delta and V_0, proved by the model itself
- 13.4  finer grids for 13.2 and finer radial cells
- 14.2  the corresponding steps of a certificate (g2, g3, g4, ose, cb, py, in)
11.3 is not used (the program switches it on only for n<76). The other external facts are F1-F5 of SYSTEM.md, as for n>=80.

## Files
- SYSTEM.md        proof text;   REVIEW_n77_n89.md   second reading of the additions for n<90;   check_all.log   output of `prove.py log` for the three files, run in a separate copy of this folder;   lemmas.log   output of `lemmas.py all 77 79`
- code/prove.py    the checker (no solver, no optimisation, no cached values);   code/lemmas.py, code/vlemma.py   lemmas L1-L7;   code/even.py   comparison of the tubes in RP^{n-1} (13.2)
- code/entry.py, slices.py, tail.py, kernels.py, algebra.py, model.py, caps.py, rowcheck.py   constants and matrix inequalities (Sections 2-13)
- data/kernels.json, data/vlines.json   polynomials and weights found by linear programming; they are proved by the programs in every run
- cert/n77.json, n78.json, n79.json   the certificates (format: SYSTEM.md 14.2)

## Use
Python 3 with numpy, scipy and python-flint (used: Python 3.12, numpy 2.6.0, scipy 1.18.1, python-flint 0.9.0; scipy only for float starting values).

    python3 code/lemmas.py all 77 79
    python3 code/prove.py check 77 78 79        the last line for each n must contain VERIFIED; a failed inequality raises an assertion

A line of the log ending with "score<=0.000000" means: the last one-sided step gave a negative mass (v_-<0, Section 13), so the interval contains no non-ellipsoidal solution at all.

## Result
| n | closed intervals | steps | multiplier vectors | a_n | cover | worst score | check, CPU s | file, kB |
|---|---|---|---|---|---|---|---|---|
| 77 | 55 | 758 | 1114 | 12.81987 | (0,12.821] | 0.999996 | 96 | 7060 |
| 78 | 44 | 493 | 579 | 13.00294 | (0,13.004] | 0.999983 | 39 | 3640 |
| 79 | 34 | 280 | 293 | 13.18610 | (0,13.187] | 0.999901 | 26 | 1903 |

"Worst score" is the largest certified value of Phi_Q (it has to be <1); the search stops as soon as the score is <1, so values near 1 are no accident. "Steps" are the steps of 14.2; a step cb or in contains several
multiplier vectors. (The log prints the number of steps including the markers g2, g3, g4 under the name "multiplier vectors": 814, 496, 280.)
