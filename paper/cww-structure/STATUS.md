Curated by Paata Ivanisvili

Status: DRAFT, paper audit pending

- Title: The Bellman function of the Chang-Wilson-Wolff problem between 1 and √3
- Version 1.0, 29 December 2026, 20:46 PT; 26 pages; md5 of main.tex: 2c0ea903d9f54316f9d944028a51278a
- Problem: N034 (sheet `problems/N034-what-is-b-on-1-3`), with the constant of N033. Audit record of the claims: `targets/cww-structure/AUDIT.md`.
- Sources: `constructor_A.md` (md5 7da2197c4acc82afdd66ea6dc1283dbb), `n034_audit_hostile_A.md` (md5 3817fa92b22fbad7e13ebcf8f32689c8; fixes F1-F12), `n034_blind_reconstruction.md` (md5 838d56eaf9f476fad59dea7ca3c92fb0; level 1).
- Main results: Theorem 1.1 (complete description of B on (1, √3) by its extremal splittings), Corollary 1.2 (algorithm with error 16^{-n}), Corollary 1.3 (the supremum is not attained for x > 1), Theorem 3.1 (four points), Theorem 5.6 (strong inequality for all dyadic labels), Theorem 8.1 (c = c_*, B = B-hat).
- Computer: certified statements (C1)-(C7), table in Section 10; programs and exact outputs in `code/`, second independent set in `code/second/`.

## What is new compared with the checked texts

The proof combines the proofs of the constructor, of the hostile auditor and of the blind reader (list in AUDIT.md, section 4). The programs in `code/` are new. Corollary 1.3 is new. All fixes F1-F12 are built in.

## Points that a paper auditor should attack

1. Theorem 5.4 (tree): the induction, in particular step (1) (a < b follows from part (d)), the bounds (5.7) with the correct ranges of the variables, the recursion (5.10) with the a priori bound D_5, and whether `zone_tree.py` checks exactly these conditions (uniqueness (5.3) with separate suprema).
2. Lemma 5.3: the composition formula (5.4), its monotonicity, and the use of the largest constant r of all lower levels.
3. Theorem 5.6: the case of labels of different levels; membership in the domains after sorting.
4. Proposition 6.3: the enclosures by iteration in `zone_ends.py` (function `sol`), formula (6.6), the tail of the series.
5. Proposition 6.5: "L_s is not a point" (choice of m and n, the constant 16/7, uniformity of the o(1)).
6. Lemma 7.3: completeness of the four cases, the equations at a minimum point for a = 1 and a > 1, the third part of Case I (pairs with m between e_{i+1} and x_E), Case IV.
7. The zones i ≥ 10 treated at once: remainder estimates in `scaled.py` (class `Scale`, `limit=True`), and the induction for the numbers K_i, δ_i (Proposition 4.4).
8. Lemma 3.2 (constants by hand) and Lemma 3.3 (chain rule and scaling in `four_points.py`).
9. Section 9: equality cases, and the definition of the arcs with integer labels (left part from zone i-1, right part from zone i).
10. The citations: which facts are used from arXiv:2204.01336 and that none of them needs a computer; the credits to Eriksson.
