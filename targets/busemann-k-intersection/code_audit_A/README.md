Curated by Paata Ivanisvili

# `code_audit_A/`: programs of hostile audit A (N118)

Own programs, written for the audit. They give evidence only; no step of a proof depends on them. They do not use the code in `code_A/`, except part 2 of `audit_theorem4.py`, which tests `code_A/check_M.py`.
Python 3 with numpy and scipy, one core. Run in this folder, for example `OMP_NUM_THREADS=1 nice -n 10 python3 audit_star_bodies.py`.

| File | Content | Output |
|---|---|---|
| `audit_star_bodies.py` | (A) the definition of I_kK for non-ellipsoidal bodies without symmetry, random subspaces H; (B) the quotient of the conjectured inequality for random functions and a power iteration that increases it; (C) Theorem A for three different functions; (D) the formula rho_{I_3K}^3 = -(3/(8 pi^2)) A''(0) | `audit_star_bodies.out` (about 2 min) |
| `audit_lq_balls.py` | Theorem 1(b) for the unit balls of l_q^n, q = 1, 1.5, 2, 4, by one-dimensional integrals; k = 1 is Busemann's inequality (test of the constants) | `audit_lq_balls.out` (about 1 min) |
| `audit_formulas.py` | product formula (3.1) with unequal and complex exponents; closed bounds of Theorem 3; the quaternionic class for (8,3) via the Hopf map; (8.1) for cubes; Step 1 of Theorem 3, Part I; the case 0 < k < 1 of Section 8 | `audit_formulas.out` (about 3 min) |
| `audit_theorem4.py` | Theorem 4 for f depending on \|y\|, \|z\|, y.z and pairs with k not dividing n; the values above 1 in `code_A/check_M.py` are a grid effect | `audit_theorem4.out` (about 20 s) |
| `n118_sheet.diff` | patch for `problems/N118-*/problem.tex`; apply with `patch -p1` from the repository root | compiles with three runs of pdflatex, 5 pages |

Notation: Q = ||(T_k f)_+||_{n/k} / (lambda(k) ||f||_{n/(n-k)}) on the sphere with the probability measure; the conjecture says Q <= 1 when T_k f > 0.
Statistical errors are given for the Monte Carlo values. All other integrals use product quadrature.
