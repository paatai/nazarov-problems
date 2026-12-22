Curated by Paata Ivanisvili

# Revisions of paper/coefficient-problem-banach

## Final version (22 December 2026, 05:35 PT)

Two paper audits of draft 1 (`main.tex` md5 `d2abd1ff94f6b992b9758dc53a651364`), both ACCEPT WITH FIXES (FATAL 0, MAJOR 0; MINOR 6 and 8): `AUDIT_paper_1.md` (A1), `AUDIT_paper_2.md` (A2). All fixes are applied. No statement, no proof of a theorem and no constant has changed. 11 pages, 16 references (draft: 11 pages, 14 references).

| Finding | Answer | Place |
|---|---|---|
| A1-1: the example is for real scalars | Done, text of A1 | abstract |
| A1-2: complex scalars; Ball's complex plank theorem | Done, text of A1 with the addition "if z_j = 0 for all j", because the theorem has no shifts. Compared with the paper of Ball (Theorem 2: finitely many unit vectors, Σt_j² = 1) | after Proposition 7; new reference [2] |
| A1-3: for costs up to exp(bδ^(−α)), α < 2/3, X is known to be large | Done; the condition is written as an inequality, A(δ) ≤ A₀exp(bδ^(−α)), as in [6, Theorem 3] | Section 3.5 |
| A1-4: Corollary 4 concerns one half of Ball's guess | Done, with a reference to Remark 3.1 | before Corollary 4 |
| A1-5: "for convex bodies in ℝ^m" cannot be understood in the abstract | Done, text of A1 ("for m functionals"). The paper now says that the proof of Corollary 3 gives this for spaces of infinite dimension, too | abstract; after Corollary 5 |
| A1-6, A2-1: hypothesis of Theorem 6 in the abstract | Done, both together: "reflexive spaces that are 2-uniformly convex or, for complex scalars, 2-uniformly PL-convex" | abstract |
| A2-2: n ≥ 1, so that n − 1 can be used | Done, text of A2 | Section 2.4, Step 1; Section 2.5 |
| A2-3: direct proof of the dual condition for spaces that approximate the bounded functions | Done, text of A2; the mean over the signs is written as an expectation, and the convergence of the series is mentioned | Section 3.5 |
| A2-4: PL-convexity is used before it is explained | Done | Section 1.1 |
| A2-5: Johnson's bound log n is better in his special case and does not need (1.6) | Done | Section 1.3 |
| A2-6: "never close" in the example | Done: distance at least 2^(−1/2) | Section 1.4 |
| A2-7: the best exponent; c = 1 | Done | Section 1.5 (2) |
| A2-8: ℕ = {1,2,…} | Done | Section 1.2 |
| A1, optional 2: the other half of Ball's guess | Included as Remark 3.1 after a complete check (`SECOND_CHECK_optional.md`); shortened, r in place of q | Section 3.3; new reference [14] |
| A1, optional 1: one element for all levels | Checked, correct, not included: not part of the task of this merge | – |
| A2, Sections 5 and 6: Theorem 6 with shifts; loss in one stage | Not included: only one reader | – |

Changed passages were read line by line. The Khinchin inequality in Section 3.5 is used for real or complex coefficients with the constant 2^(−1/2); any constant that is at least 1/2, for example 3^(−1/2) from fourth moments, would be enough for the bound β/2.

## Draft 1 (22 December 2026, 04:50 PT)
`main.tex` md5 `d2abd1ff94f6b992b9758dc53a651364`, `main.pdf` md5 `fc9ea172730bfb18fbcbda39d1251852`. Its sources and its deviations from the reports of the target are listed in STATUS.md.
