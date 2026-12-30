Curated by Paata Ivanisvili

# STATUS of paper/nodal-four-arms-projective-2

**Status: DRAFT, paper audit pending**

"Four-arm saddles of random spherical harmonics and large nodal components, II". Version 1.0, 30 December 2026, 11:06 PT. 24 pages, `amsart`, 25 references. Problem N091 (Nazarov and Sodin 2010, Question 6.2), second round, Parts A, B, C; consequences for N088, N096 and N225. All four problems stay partial. The proofs use no computation.

| | |
|---|---|
| `main.tex` | md5 `29fcedcea6bd87a6be84d552b11f6be7` |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no warnings, no undefined references, no overfull boxes.

## Results, and where the proofs come from

| theorem | claim of the target | proof in the paper |
|---|---|---|
| 1.1(a), (b) (E N_R >= c n^2 R^(-7-delta), sphere and plane) | B2 | Section 9: the method of the blind reader (clusters, patterns, Euler's formula), in a form of the integrator with small spots and "touched spots"; the antipodal domains for odd n are treated in Section 9.5. The final version of the blind report (11:03 PT) treats them in nearly the same way. The constructor's own proof, with the fixes F1 and F4 of the hostile auditor, is in the target |
| Corollary 1.2(a) | B2 | immediate |
| Corollary 1.2(b) (windows [R/n, R^7/n]) | remark of the hostile auditor | integrator; one line from Theorem 1.1(a) and the earlier paper |
| 1.3 (four arms, exponent 5+delta) | B1, also for odd degree | constructor's chain (structures, monotone lemma, harmful points, comparison of sphere and plane) with the fixes F5 to F7; the coupling of sphere and plane, Lemma 6.1, has a new short proof by the integrator |
| 1.4 (sign changes: c (log n)^(1/2) <= L_n <= n^(3/2+eps)) | A1, A2 | lower bound: constructor (credit to Keller, Mossel and Sen: F8); upper bound: blind reader (test field on a disc) |
| 1.5(a) (variance, sphere) | C1 | constructor's idea (Hoelder and high moments), written in the framework of the earlier paper `nodal-four-arms`; the blind reader has a different proof |
| 1.5(b) (variance, plane) | remark of the hostile auditor | integrator; **no separate check yet** |
| 1.6 (consequences of the crossing hypothesis (X)) | C2 | (i) test field and induction over the exponent, as in the blind report; (ii), (iii) constructor and blind reader |

Sources: `n091_R2_ABC_audit_version.md` (md5 9fbd7221...), errata (061b2359...), hostile audit `n091_R2_ABC_audit_hostile.md` (d4f5fb85...), blind reconstruction `n091_R2_ABC_blind_reconstruction.md` (a2c9349c..., 11:03 PT).

## Points that a paper auditor should attack
1. Sections 9.4 to 9.6: domains that touch few spots, antipodal spots for odd n (Lemma 9.6), the function phi (Lemma 9.7), the isolation of one domain (Lemmas 9.8, 9.9), and the choice of the noise level (9.5).
2. Lemma 9.1 (Euler's formula, chain of non-crossing partitions).
3. Lemma 6.1 (difference of f and F, exponent 3 of R): recurrence relations, antisymmetric matrices, Duhamel's formula.
4. Lemma 6.2: the use of Roytwarf and Yomdin for clusters of points at bounded distance.
5. Lemma 7.3 (monotone lemma) with the hypothesis on the discs B_j', and Proposition 7.5 (harmful points).
6. Lemma 3.1 (decoupling inequality, complex parameters, maximum principle) and the counting argument (3.9).
7. Proposition 4.1: jumps of the number of crossings; the boundary term.
8. Lemma 5.1 and Section 5.2 (the plane).
9. The order of the constants in Sections 8.1 and 9.7.
10. Credits, and the statements on what is open (Sections 1 and 10).
