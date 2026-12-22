Curated by Paata Ivanisvili

# Ancillary files of "Origin-symmetric convex bodies with constant perimeters of central sections are balls"

`./run_all.sh` repeats the two finite verifications of the paper, Propositions 5.3 and 6.1 (a few minutes of processor time). It needs a C++17 compiler for x86-64 that
respects the options `-frounding-math -ffp-contract=off`, and Python 3 with python-flint. We used GCC 13.3.0, Python 3.12.3 and python-flint 0.9.0. The last line of
`verify_lower_1.out`, `verify_lower_2.out` and `verify_point.out` must begin with `VERIFIED`.

| File | Content |
|---|---|
| `certificate.txt` | the multipliers of Section 4 (Table 1), integers to be divided by 2^22 |
| `lower_table.txt` | the planar lower bound of Proposition 5.3: 127 intervals of rho_0 |
| `mu_table.txt` | the numbers mu_i of Section 6 (upper bound, Lemma 5.1) |
| `iv.h` | interval arithmetic with directed rounding |
| `verify_lower.cpp` | proof of Proposition 5.3, statement (5.8) |
| `gen_tables.py` | rigorous tables for `verify_point.cpp` (ball arithmetic): cosines, the bound in Step 1 of the proof of Proposition 6.1, x_max, log D(mu_i,k/512); it writes `nodes.txt` and `tables.txt`, which are deleted at the end |
| `verify_point.cpp` | proof of Proposition 6.1, statement (6.3) |
| `*.out` | the outputs of our run |
| `tests/verify_point_2.py`, `tests/verify_point_2_a.out`, `tests/verify_point_2_b.out` | a second verification of (6.3) by another method (midpoint-radius arithmetic, values at the corners of cells in (rho, x^2)); not needed for the proof; about 8 minutes. It uses `certificate.txt`, `lower_table.txt`, `mu_table.txt` and no other file; it needs numpy and python-flint |
| `tests/check_formulas.py`, `tests/check_formulas.out` | floating point checks that are not part of the proof (numpy): the formulas (4.5)-(4.7) against the definitions (4.2), (4.3); Proposition 4.1 for a body without further symmetry; the left sides of (6.3) at random points |

The numbers in the tables were found by linear programming and by numerical minimization. How they were found does not matter for the proof.
