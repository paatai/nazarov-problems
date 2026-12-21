Curated by Paata Ivanisvili

# Code of hostile audit A (N127, `constructor_A.md`)

Python 3 with numpy, scipy, mpmath. Every script writes to standard output; the saved output is `<name>_out.txt`. Run with `OMP_NUM_THREADS=1 nice -n 10 python3 <name>.py`. All results are evidence, not proof.

| File | What it tests | Time |
|---|---|---|
| `lemma_checks.py` | (★), Bessel bounds, Lemma A on examples, Lemma B, Theorem 3(a), (b), Proposition 4 | 1.5 min |
| `block_model.py` | Theorem 1(2) on 18 glued examples; Lemma C(b) and (3.1) in the independent model | 4 min |
| `scales.py` | the excess of a glued set over its blocks tends to 0 when the scales grow (uses `block_model.py`) | 1 min |
| `telescoping_and_family.py` | the telescoping (4.2) and the support statement (4.1) for three blocks; λ₄ of glued sets; samples of F_r | 6 min |
| `remark6_counts.py` | exact counts of Remark 6 for small r; F_r as a set of integers (fix F1) | 1 s |
| `n127_sheet.diff` | patch for the N127 sheet; apply with `patch -p1` from the repository root | |

Suprema are searched by gradient ascent, so the printed values of K are lower estimates. In `block_model.py`, part 1, the integrand is truncated at |f| = 1e-14.
