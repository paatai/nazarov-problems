Curated by Paata Ivanisvili

# Code for `constructor_A.md` (target cube-poincare-duality, problems N207 and N205)

Part of the proof (exact arithmetic, about one second each):
- `verify_quartic_certificate.py` (standard library only): positive definiteness of the ten matrices, identity (3.3) for all vectors of region
  counts with sum at most 6, and an exact pointwise test of (3.4) on the cubes of dimension 1 to 4. Output: `verify_quartic_certificate.txt`.
- `verify_symbolic.py` (needs sympy): the same identity (3.3) written with explicit polynomials and expanded symbolically. Output: `verify_symbolic.txt`.
- `strong_form_q6.py`: exact counterexample to the strong form at q = 6, n = 2 (section 9, item 1). Output: `strong_form_q6.txt`.
Run them without the option `-O`, which would disable the assertions.

Evidence only (floating point; not used in the proof):
- `weak_form_search.py`, `theoremA_search.py`: gradient searches for violations of the dual inequalities on small cubes.
- `symmetric_functions_check.py`: the same for functions of the Hamming weight, n up to 200.
- `sos_quartic.py` (needs cvxpy): sum-of-squares test of the quartic inequality in dimensions n <= 7.
- `check_lemmas.py`: random and adversarial tests of the estimates of Part II.
