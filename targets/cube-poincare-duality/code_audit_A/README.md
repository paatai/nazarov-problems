Curated by Paata Ivanisvili

# Auditor's code for `audit_hostile_A.md` (target cube-poincare-duality)

Nothing here imports `code_A/`. Run without the option `-O` (it would disable the assertions). Python 3 with numpy and scipy.

- `certificate_independent.py [nmax]` (exact arithmetic, a few seconds for `nmax = 7`): reads the ten matrices from the LaTeX of
  `constructor_A.md`; checks positive definiteness, identity (3.3) as a polynomial identity for every choice of empty sets, (3.3) for all
  quadruples of subsets of {1..n}, n <= nmax, and (3.4) against the definitions for random rational functions. Output: `certificate_independent.txt`.
- `numerics_poincare.py [NMAX]` (evidence, about one minute): searches for violations of Theorem B and of the dual inequality on the cubes of
  dimension n <= NMAX, near the extremal functions, for functions of the Hamming weight (n <= 1500), and the Gaussian limit. Output: `numerics_poincare.txt`.
- `part2_and_examples.py`: Part II (Lemmas 8.1-8.4, Theorem H), Lemma 4.1 for random maps, the exact example of section 9, and the odd test
  function of the paper (reads `paper/poincare-cube-lp/code/r5_F_n20001.txt`). Output: `part2_and_examples.txt`.
- `n207_sheet.diff`, `n205_sheet.diff`: patches for the two problem sheets; apply with `patch -p1` from the repository root.
- `constructor_A_fixes.diff`: the fixes F1-F6 of the audit for `constructor_A.md`; apply in the same way.
