Curated by Paata Ivanisvili

# Programs and certificates for `deep_check_N112_A.md`

They belong to the first reader's check of arXiv:2612.41854v1 (N112, fifth Busemann–Petty problem). Everything here is the project's own. The author's archive is not public and was not used.

**Start with `README_ALL_DIMENSIONS.md`**: which text, which certificates and which programs prove which dimension, who read what, and how to check everything.

Together the folders prove for n = 3, n = 4 and every n ≥ 14: a convex body K in R^n, 0 in its interior, for which h_K(u)·vol(K ∩ u^⊥) does not depend on u, is an ellipsoid centred at 0. (For 5 ≤ n ≤ 13 see `problems/N112-*`.)

## Folders

| folder | n | proof text | what the certificates are | how to verify |
|---|---|---|---|---|
| `n003_n004/` | 3, 4 | `PROOF_n3_n4.md` | 23 + 13 multiplier files, exact rationals | `bash verify_all.sh` (about 40 s) |
| `n004_records/` | 4 | the paper's own test (Sections 2–6) | 240 records | `python3 n4_verify.py`, `n4_verify2.py`, `n4_cover.py` |
| `n014_n040/` | 14–40 | `PROOF_n14_n40.md` (older text) | one set of semidefinite multipliers per parameter box | the final checkers in `n014_n064/` |
| `n014_n064/` | 14–64 | `PROOF_n14_n64.pdf` (replaces `PROOF_n14_n40.md` for a new reader) | certificates for 41–64 in compact form; those for 14–40 are in `n014_n040/data/` | final versions of both checkers; commands in `README.md` there |
| `n065_n076/` | 65–76 | `PROOF_strip.md` | windows of the entropy a, and boxes | package `check_65_76_final.tgz` |
| `n077_n079/` | 77, 78, 79 | `SYSTEM.md` | multiplier vectors for intervals of the entropy a | `python3 code/prove.py check n` (30 to 100 s per n) |
| `n080_n123/` | 80–123 | `SYSTEM.md` | the same | `python3 code/prove.py check n` (5 to 60 s per n) |
| `n124_up/` | 124–199 and all n ≥ 200 | `PROOFS.md` | 384 cells; none for n ≥ 200 | `bash run_all.sh` (about 70 s) |

Python 3 with `python-flint` and `numpy` is enough for all proofs, with two exceptions: `n077_n079` also uses `scipy` (only for starting values), and `n124_up` needs a C++17 compiler. Additional checks that no proof needs also use `scipy`, `sympy` or `clarabel`: `parity_constant.py`, `test_*.py`, `n014_n040/tables/`, `n014_n064/checker2/fourth2.py`, `n003_n004/identities*.py` and `test_on_bodies.py`, `n124_up/code/review_n90_*.py`. The certificates for 41–64 are stored in compact form; `n014_n064/README.md` says how to unpack them. The search programs (`finder/`) also use `scipy` and `clarabel`; they are not part of any proof. Certificates that end in `.xz` are read directly by the programs.

## Single files (used by several parts)

| file | statement (line numbers of main.tex) |
|---|---|
| `part2_entropy.py` | entropy bound 1.2296 n, a/n < 0.18934 (l. 1284–1339) |
| `part2_support.py` | constants 2.92 and 223/150, 2.895 (l. 1343–1403, 2648–2681) |
| `part2_stein.py`, `part2_stein_cert.json` | fourth cumulant bound 28.223 n, own dual certificate (l. 1411–1486); from n = 32 on also Var\|X\|² ≤ 5.568 n for even laws |
| `part2_interior.py` | both rows of the interior position (l. 1488–1646) |
| `part3_largeC_27_89.py`, `part3_largeC_90_247.py` | exclusion of large C = c/A (l. 2203–2253) |
| `part4_tail_kernels.py` | both corrected tail kernels (l. 2892–2956) |
| `parity_constant.py` | the wrong constant in l. 2723–2737 and the size of its effect |
| `check_an_table.py` | end points a_n for n = 90–115 |
| `test_*.py` | floating-point tests of the inequalities on explicit bodies |

External theorems: Brunn–Minkowski, Blaschke–Santaló, Lévy's isoperimetric inequality, Funk–Hecke, Brenier–Caffarelli transport; for every n ≥ 14 the variance inequality of B. Letwin (arXiv:2607.24164, Theorem 1.2); for n ≥ 32 the H⁻¹ inequality of F. Barthe and B. Klartag (*Spectral gaps, symmetries and log-concave perturbations*, Bull. Hellenic Math. Soc. 64 (2020), 1–31, arXiv:1907.01823, Proposition 10); for n = 77, 78, 79 the isoperimetric theorem in real projective space (C. Viana, J. Differential Geom. 125, 2023, Corollary 1.3).
