Curated by Paata Ivanisvili

# Status of the paper "Reflectionless measures with and without symmetry" (P3, problem N060)

Status: DRAFT, paper audits pending. Version 1, Wednesday 30 December 2026, 02:44 PT. 24 pages. md5 of main.tex: 4b4a66f6d194510c1899e9e903b394da.

**Content.** Theorem 1.1, Corollary 1.2, Proposition 1.3: the rotation-invariant reflectionless measures for the s-Riesz transform, d-1 < s < d, are described by their ordered masses (existence and uniqueness for every mass structure), concentric spheres, structure. Theorem 1.4: all reflectionless measures that are invariant under a connected Lie group of isometries with an orbit of dimension d-1. Proposition 1.5, Theorem 1.7: reflectionless measures are the critical points of a renormalized energy; its local minimizers. Theorem 1.8, Corollary 1.9: an infinite-dimensional family without one-parameter symmetry, for every d >= 2 and s. Theorem 1.10: equal layers in every dimension.

**Sources.** `targets/reflectionless-full-description/`: constructor_R4.md (a2c97d027b4c5a5d956940824666e199), constructor_R5.md (ea428db85449c7676fc1723ee3f844bb), constructor_R6.md (ceb2faf494c19aaf58192eca61a0ed0b), their hostile audits, and the blind reports blind_reconstruction_R4.md, _R5.md, _R6.md. Which proof comes from which source is listed in AUDIT.md there, part 2.

**Quoted from other papers of this project:** `reflectionless-mass-structures`, Theorem 1.3 and Corollary 1.4 (only for the class (P) in Theorem 1.4); `reflectionless-products`, Theorem I and Lemmas 25.2, 25.4-25.6 (only in Section 8); `reflectionless-undulated-layers`, Proposition 4.2(ii) (only for Theorem 1.10) and one argument of its Section 6 (Corollary 1.9(a)).

**Places that a paper auditor should attack first.**
1. Lemma 3.3(a): the cut identity at every cut, in particular where Q is continuous (ramps, choice of the subsequence).
2. Lemma 6.2: the pair inequality (6.1) (sign, order of the labels, no crossing of the singularity), the bound (6.3), and X(kappa) -> 0 with a single sharp cut-off. The blind report averages over many cut-offs; the integrator found this unnecessary.
3. Lemma 6.3: the choice of lambda_i, the estimate near the diagonal (6.5), the signs for the labels with r_j > 2R in both cases.
4. Section 5: uniform integrability at small labels (5.1), (5.2); no merging of atoms in the limit.
5. Theorem 1.4: use of the theorem of Levi-Civita and Segre for orbits; disjointness of the classes.
6. Section 8.3: continuity principle; the test functions in (2) and (4); growth o(R^2) from restricted growth alone.
7. Lemma 8.2 and the use of Lemmas 25.4-25.6 of `reflectionless-products`.
8. Lemma 9.2: the bound for the symbol of degree p, uniformly in delta.
9. Lemma 10.3: the term F^(0) is summable only because the sum of omega is -w_*; Lemma 10.5: smallness against 1/w_*.
10. Corollary 1.9: the choice of the weights gamma_m in (a); the claim in (b).
11. Theorem 1.10 has had no hostile audit; it comes from the blind report of R6, Theorem A.

**Checks by the author of the draft.** Every step was derived again while writing, and the whole text was read critically once more after that (30 December 2026); four small clarifications were made, no error was found in a proof. The author of the draft wrote the hostile audits of R2 and R6; for R4 and R5 he is an independent reader.
