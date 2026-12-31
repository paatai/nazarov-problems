Curated by Paata Ivanisvili

# CHANGES: published texts of target cauchy-transform-zero-12 (problem N054)

| published text | made from | changes |
|---|---|---|
| constructor_A_ends.md | the audited versions of 19:43 PT and 19:44 PT (earlier_versions/constructor_A_ends_1943.md, constructor_A_ends_1944.md) | 23, all from the two audits and the two reconstructions, listed with old and new texts in Section 8 of the text itself (author's final version, md5 6272b5fd8142f5c432713ec037a521b5); then the corrections below |
| constructor_A_ends2.md | the audited version (earlier_versions/constructor_A_ends2_audited.md) | 32, all from the two audits and the reconstructions, listed with old and new texts in Section 14 of the text itself; the most important one is the new proof of Theorem E5 in Section 11 (two disjoint analytic sets). In the last version (21:39 PT) one reason in this proof was added, and a statement on the space of measures that nothing uses was withdrawn, after the two second readings (`review_B_of_A2_final.md`, `delta_check_part2.md`, which refer to the version before) (author's final version, md5 6384ff4763033618cf24f38f34121a76); then the corrections below, if there are any |
| constructor_B_ends.md | the audited version (earlier_versions/constructor_B_ends_audited.md) | all fixes of the two audits; list in the file CHANGES_B_ends_v2.md here (author's version 2, md5 4baf5c8b156d4fe09affa46ece17d7bb); then the corrections below |
| constructor_B_components.md | the audited version (earlier_versions/constructor_B_components_audited.md) | 22, all from the two audits; list in the file `CHANGES_B_components_v2.md` here (author's version 2, md5 d8a62bb1575d3c0e02d58d66c3ffebd4); then the corrections below |

The md5 of all files as they stand here are in `AUDIT.md`.

## Corrections by the editor after the second reading

A reader who is neither an author nor an auditor compared the final versions with the audited ones by a program, went through the requests of the audits, and read every changed sentence in its place (`delta_check_E.md`, `delta_check_part2.md`). He asked for the corrections that are listed here; none of them changes a theorem. In the new proof of Theorem E5 three formal points are made exact, and in 4.6 of the text on several components one false wording is replaced; the others are on references, status and wording. (Two more points of his, a reason in the proof of Theorem E5 and a remark on the space of measures, were found by letter B, too, and are settled in the author's last version.) The lists of changes at the end of the texts and `CHANGES_B_ends_v2.md` were left as the authors wrote them.

1. `constructor_A_ends.md`, first lines.
   *Old:* two blind readers proved all statements without hints (Section 7)
   *New:* two blind readers proved Theorems E1, E2 and Proposition 11 (a) without hints (Section 7)
2. `constructor_A_ends.md`, 0.2.
   *Old:* but its set A is invariant and disjoint from V
   *New:* but the half-orbits stay in its set A, which is disjoint from V
3. `constructor_A_ends.md`, proof of Proposition 6, second proof (the letter psi is used for the flow).
   *Old:* for psi in C_c^oo(C) and w = psi(P) 1.4 gives int_{X^}(d_a psi)(P)|P_phi|^2 = 0
   *New:* for f in C_c^oo(C) and w = f(P) 1.4 gives int_{X^}(d_a f)(P)|P_phi|^2 = 0
4. `constructor_A_ends.md`, 6.2, credit.
   *Old:* Theorem 3.9.
   *New:* Theorem 3.9. For the disc and the class Sigma an estimate of the area on the double cover is also in N. Abuzyarova, H. Hedenmalm, Branch point area methods in conformal mapping, J. Anal. Math. 99 (2006), 177-198.
5. `constructor_A_ends.md`, Section 7, checks.
   *Old:* *Not checked by anybody else:* the two "second proofs" as they are shortened here, and the wording of this final version.
   *New:* The two "second proofs" as they are shortened here and the wording of this version were compared and derived by one more reader (delta_check_E.md).
6. `constructor_B_ends.md`, first lines (names of the published files).
   *Old:* [B1], [B2] = constructor_B1_v4.md, constructor_B2_v3.md (target -9), [A], [A2] = constructor_A_ends.md, constructor_A_ends2.md (letter A, this folder; I read the parts of [A2] in parts_A2)
   *New:* [B1], [B2] = constructor_B1.md, constructor_B2.md (target -9), [A], [A2] = constructor_A_ends.md, constructor_A_ends2.md (letter A, this folder)
7. `constructor_B_ends.md`, Supplement to Lemma 8, last sentence (the natural coordinates).
   *Old:* O((zeta-y_j)^{n+1}))dzeta at y_j.*
   *New:* O((zeta-y_j)^{n+1}))dzeta at y_j. So the natural coordinates q_j [dq_j/q_j = F dzeta/m_j] can have arbitrary Taylor polynomials (zeta-y_j)+... of the order n+1.*
8. `constructor_B_ends.md`, proof of F5 (a), first line (reference).
   *Old:* its embeddings are the injective holomorphic maps of D.
   *New:* its embeddings are the injective holomorphic maps of D ([2], Theorem 5 (d)), and OO in [A] is the space of the odd W^{1,2} functions on the double cover, because almost all orbits run in D.
9. `constructor_B_ends.md`, Section 9, point (13) (belonged to the first proof).
   *Old:* W is Lipschitz up to the Cantor set
   *New:* the flux into a small neighbourhood of the Cantor set, also through the folds
10. `constructor_A_ends2.md`, first lines (name of the published file).
   *Old:* First part: constructor_A_ends_final.md (md5 6272b5fd...), quoted as [E]
   *New:* First part: constructor_A_ends.md (final version), quoted as [E]
11. `constructor_A_ends2.md`, Section 11, proof of Theorem E5, (iii) (the bound for the jumps near the ends).
   *Old:* because sum_{j > i}C_j -> 0.
   *New:* because sum_{j > i}C_j -> 0; after passing to a subsequence this variation is <= 2^{-i}, and C_j is replaced by C_j+2^{-j}.
12. `constructor_A_ends2.md`, Section 11, proof of Theorem E5, (v), (0) (the number of the sides may depend on the points).
   *Old:* (0) A random polygon from y to y', Om = M x M x [0,1] with a finite measure equivalent to dmu dmu ds,
   *New:* (0) A partition of Om = M x M x [0,1] into countably many sets, and on each of them a random polygon from y to y'; Om has a finite measure equivalent to dmu dmu ds,
13. `constructor_A_ends2.md`, Section 11, proof of Theorem E5, (v), (1).
   *Old:* because an f in HH that is orthogonal to all f_i is orthogonal to a dense subspace of LL.
   *New:* because an element of the closure of {f_phi : f in HH} that is orthogonal to all (f_i)_phi is orthogonal to a dense subspace of LL.
14. `constructor_A_ends2.md`, 8.3 (wording).
   *Old:* (b1) decides whether there is a solution with x_0 at oo, but not whether
   *New:* (b1) reduces the question whether there is a solution with x_0 at oo to finite sets of ends, but not the question whether
15. `constructor_A_ends2.md`, 12.4, second proof of Theorem E6 (c).
   *Old:* Let A_1 be the longest atom and b
   *New:* Let A_1 be the longest atom (the first one, if there are several) and b
16. `constructor_A_ends2.md`, 12.4, second proof of Theorem E6 (c) (reference).
   *Old:* Proposition 3.7 (b) and Lemma 5.1, the embeddings
   *New:* Proposition 3.7 (b) and Lemma 5.1, with (E4) for the limit as in [Co], Section 8.4, the embeddings
17. `constructor_A_ends2.md`, 8.1, second proof in brackets.
   *Old:* but the image of an embedding has density 1 at an end point.]
   *New:* but the image of an embedding has density 1 at an end point (proved there if M has a branch with (N_e); otherwise it is read off from the definition of an end).]
18. `constructor_A_ends2.md`, 10.7 (5).
   *Old:* so h is injective there and h' is not 0.
   *New:* so h is injective on the union of the components on which it is not constant, and h' is not 0 there; that there are no others follows as in Step 6.
19. `constructor_A_ends2.md`, 13.4, status.
   *Old:* (his last reading was not finished when this version was written)
   *New:* (finished at 21:15 PT: all parts proved, no statement corrected)
20. `constructor_A_ends2.md`, 13.4, status.
   *Old:* were read by letter B (review_B_of_A2_final.md): no statement wrong;
   *New:* were read by letter B (review_B_of_A2_final.md) and by one more reader (delta_check_part2.md): no statement wrong;
21. `constructor_A_ends.md`, Section 8, first lines.
   *Old:* (tested by the script that wrote this file).
   *New:* (tested by the script that wrote this file). Later corrections by the editor: CHANGES.md.
22. `constructor_A_ends2.md`, Section 14, first lines.
   *Old:* (tested by code/make_A2_final.py).
   *New:* (tested by the script that made the text). Later corrections: CHANGES.md.
23. `constructor_B_components.md`, 4.6 (the coordinate at y_0 is q_0, not zeta).
   *Old:* For i = 0 J(T_0) has no regular part except the constant, and the coefficients
   *New:* Let y_0, y_1 be the only points y_i. For i = 0 J(T_0) and S_J^0 are polynomials in 1/zeta with the same principal part at y_0, so J(T_0) = S_J^0+s_0 and LS_0 = 0, and the coefficients
24. `constructor_B_components.md`, 4.6.
   *Old:* so J(w_1) has no regular part except the constant, and on X_0
   *New:* so in the same way LS_1 = 0, and on X_0
25. `blind_statements_components.md`, top (the text is as the readers had it).
   *Old:* Only definitions and statements.
   *New:* [Note of the editor: Theorem H3 (c) needs at least one end, see constructor_B_components.md; both the reader and the auditor found this. The text below is as the reader had it.]

Only definitions and statements.
