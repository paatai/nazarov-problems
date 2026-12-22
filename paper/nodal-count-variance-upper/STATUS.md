Curated by Paata Ivanisvili

# STATUS — paper/nodal-count-variance-upper

**Title.** The variance of the number of nodal and level components of random waves: an upper bound and exact asymptotics. Version 1.0, 19 pages, 22 December 2026.
**Status: draft 1, before the paper audits.** All three parts of the task are in this one paper; no second paper is needed.

`main.tex` md5 870142cbc6327d6c4cfc2bfa93d4a2f1, `main.pdf` md5 8cd9d75350ee61609262a86e893d34da. Compiles without errors, warnings and overfull lines (three runs of pdflatex).

## Theorems and their sources
| In the paper | Statement | Checked before in |
|---|---|---|
| Theorem 1.1 | Var N(f_n) <= C n^{5/2}; plane wave in R·Omega, Omega convex: C R^{5/2} | two proofs: `targets/nodal-variance-cubic/blind_reconstruction_B.md` (md5 e2ffa37b7e76f8848977a6c3e9383912), `targets/nodal-large-components/audit_lead_variance.md`, Section 2 (md5 f00c9075fd81d52524abc2871afbf1d6); second check `second_check_theorem_E.md` (md5 9ac212819dfde4e755924262de4be88e) |
| Theorem 1.2 | reduction to m_n(L) <= A L^a | the same files |
| Theorem 1.3 | components of diameter <= rho/n: Var = 576 b_rho^2 n^2 log n + O(n^2), CLT | `targets/nodal-small-components-clt/` (AUDIT.md; constructor, hostile audit, blind reconstruction) |
| Theorem 1.3 (c), lower bound | Var N_rho(f_n) >= c n^2 | Theorem C in `targets/nodal-variance-lower/` (constructor_A3.md, audit_hostile_C.md, blind_reconstruction_C.md; sheet N096, Theorem 2). It is not in the companion paper on lower bounds |
| Theorem 1.4 | levels l != 0: C^1 density, L^2 approximation by the energy, exact variance, joint limit law | `targets/level-count-clt/` (AUDIT.md; constructor, hostile audit, blind reconstruction) |

Lower bounds are in the companion paper `paper/nodal-count-variance-lower/`, which is cited.

## Where the paper differs from the checked reports (please audit these points first)
1. **Lemma 2.3** (correlation of isotropic functionals) combines the two proofs of the exponent 5/2: one slot argument, and isotropy for one variable. Shorter than both. Lemma 2.2 (b) is Lemma E1 of the audit report.
2. **Section 3** treats all levels at once, with the diameter as size. Lemma 3.2 (small level curves) is proved with nets and not with the Kac--Rice formula. In Proposition 3.5 the functional of the truncated field is cut off at the height 2^{K/100}; so no moments of the truncated field are needed.
3. **Lemma 5.1 (b), (c): no percolation theorem is used.** |s_L| <= C L^{-1/2}, so the sum over L converges absolutely (this was noticed in `audit_lead_variance.md`, Section 5); the relation s_L = -l mu_L' comes from scaling in a finite-dimensional Gaussian space (new, short). This replaces Lemmas 7.1--7.3 of the constructor of `level-count-clt`.
4. **Lemma 5.2** (order two, convex domains, all levels) by integration along chords (idea: remark (1) in `audit_lead_variance.md`).
5. **Lemma 6.1** (convergence of the modes, n to infinity): new short proof with complex null vectors. Lemma 6.4 (b): the T^2 term vanishes exactly for each truncation, and nu_rho is real analytic (two-constants theorem in small discs; the constructor of the lower bound shows more, that it is entire).
6. **Lemma 6.6** (lower bound c n^2) follows Sections 7 and 8 of `constructor_A3.md`, with the estimates of this paper.

**New in this paper, not covered by the earlier checks** (complete proofs are given):
- Proposition 5.3: the error in Theorem 1.4 (b) is O(R^{5/4} log R) in L^2; Remark 5.5: rates in (c) and (d).
- Proposition 7.1: exact asymptotics 4 pi^2 l^2 nu'(l)^2 n^3 and CLT for the components of {f_n = l}, l != 0, on the sphere. (Before: only the order n^3, V2 in `audit_lead_variance.md`.) Confirmed by a simulation, `code/sphere_level.cpp`.
- Remark 5.4: Var N(R) = o(R^{5/2}); before only in `blind_reconstruction_B.md`, Section 5.
- (6.8): E N_rho h_n = 576 b_rho n^2 log n + O(n^2) (by the blind reconstruction of `nodal-small-components-clt`; here by polarization).

## Quoted without proof
- b_rho < 0 for rho slightly above 2 j_0: sheet N088 (full proof: `targets/nodal-small-components-clt/audit_hostile_A.md`, Section 4; second check `second_check_proposition_N.md`). About four pages; not included because of the length.
- The exponent 5/2 - c: sheets N091, N096.
These two statements are used in comments only, in no proof.

## Numerical evidence
Folder `code` (see `code/README.md`). The two-point formulas of Lemma 2.2, the integral formula in Lemma 6.1, Lemma 2.3 for random tensors and the variance formula in Lemma 5.2 were also tested numerically while writing; no deviation.
