Curated by Paata Ivanisvili

# Status of the paper "Reflectionless measures on the line and their ordered masses" (P1, problem N060)

Status: DRAFT, paper audit pending. Version 1, Wednesday 30 December 2026, 00:51 PT. 17 pages. md5 of main.tex: fd2245209ad895a0a1ac661899c19f79.

**Content.** Theorem 1.3: up to increasing affine maps the nonzero k-reflectionless measures on the line are the single atoms and exactly one measure for each mass structure on each of the three mass axes. Corollary 1.4: all reflectionless measures of the s-Riesz transform that are invariant under the translations parallel to a hyperplane. Corollary 1.5: periodic mass structures. Theorem 1.6: growth and balance with constants depending only on beta.

**Sources.** `targets/reflectionless-full-description/constructor_R2.md` (md5 c8cb280bf7814810ed380321fea313d6, after the fixes of the hostile audit); two remarks (4.4 and 6.7) come from `blind_reconstruction_R2.md` (md5 1c8360a0d7ca8c5251b22b8e44990fe9). Quoted without proof, only from `paper/reflectionless-products` (version 18): the facts of Proposition 2.1, vague limits (Lemma 23.1 there), Theorem A, Theorem I, Proposition B, Corollary V*, Remarks 2.9 and 3.8, Lemma 3.4. Nothing is quoted from `targets/reflectionless-growth-3`, whose content is in no paper.

**Deviations from the audited text R2. A paper auditor should read these places first.**
1. Existence (Theorem 5.2) comes directly from finite equilibria in a trap, for all three mass axes. For this the two inequalities (Lemma 4.2), the scale function (Lemma 4.3) and compactness (Proposition 5.1) are stated and proved for theta-equilibria, with a(y) = theta/beta + the integral over |t| > y. R2 used finite systems and earlier existence theorems on half-lines.
2. Lemma 6.4 (the strength of the trap tends to 0) is proved by compactness. The estimates of R2, Proposition 10, Steps 2 and 3 and Lemma 9(c), are not used.
3. One identity (3.2) gives the response of the gaps, and one lemma on monotone systems (Lemma 3.3) serves squeezing (Lemma 3.4) and relaxation (Lemma 3.5).
4. Empty mass structure on a half-line: uniqueness is quoted from the earlier paper (Corollary V*).
5. Theorem 8.1, Step 3: simplified estimate of the slopes ((8.5), in place of formula (14) in the proof of Theorem 12 of R2).
6. Lemma 2.3 (vague limits) is stated for theta_n-equilibria with theta_n -> 0; the proof refers to the earlier proof and says what changes.

**Checks by the author of the draft.** Read completely twice on 30 December 2026; in the second reading one inequality was corrected ((5.2), second row: s^- < s instead of s^- <= s). The author of the draft also wrote the hostile audit of R2, so he is not an independent reader.
