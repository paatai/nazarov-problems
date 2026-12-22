Curated by Paata Ivanisvili

# Factor of i.i.d. perfect matchings in Cayley graphs

- Target: `targets/fiid-matching-exponential` (problem N196). Main paper on the question.
- Pages: 21. Date: Monday 21 December 2026, 23:31 PT.
- md5 `main.tex`: c2e87f7e3587f7f137460d8fe8976bb4
- md5 `main.pdf`: fbebd151f1e382c4897b7b48037f28bb
- Compiled three times with pdflatex: no errors, no warnings, no undefined references, no overfull or underfull boxes. No code belongs to the paper.

Source reports:

- `targets/fiid-matching-exponential/constructor_A.md`, md5 00080c23993a04b9d6b344d9c56c806e
- `targets/fiid-matching-exponential/audit_hostile_A.md` (finished 23:12 PT, all results valid, minor fixes), md5 2f6e972b13d37f8dc4f210d6e35d69aa
- `targets/fiid-matching-exponential/blind_reconstruction_A.md`: only a preliminary version exists (md5 11da2c3a66995325cb120775ff7cb918); nothing from it is used yet
- `targets/fiid-matchings/constructor_E.md` (two-ended groups; statement only, the proof in the paper is a different one), md5 49220995e988a029a258910f08aa427c

**Status: draft 1, before the paper audits; the results are under check.**

## Results

| Paper | Report `constructor_A.md` | Checks so far |
|---|---|---|
| Theorem 1 (which Cayley graphs have an FIID perfect matching; answers Lyons–Nazarov and Question 1.5 of Bowen–Kun–Sabok) | Corollaries 4, 5 | hostile audit |
| Theorem 2 (one-ended transitive non-bipartite graphs, hyperfinite graphings) | Theorem 1 | hostile audit |
| Theorem 3 (graphings that are not transitive) | Theorem 2 | hostile audit |
| **Theorem 4 (k-factors, 1 ≤ k ≤ d−1)** | only a remark in Section 10 | **none: new proof, needs its own check** |
| Corollary 5 (free p.m.p. actions) | Corollary 3 | hostile audit for perfect matchings; k-factors depend on Theorem 4 |
| Corollary 6 (equivariance under all automorphisms) | Corollary 6 and Proposition A | hostile audit for perfect matchings; k-factors depend on Theorem 4 |
| Proposition 8.1, 8.2, 8.6 (groups with two ends) | quoted there from the sheet, item (6)(e) | statements audited earlier; **proof of 8.2 is new**, see below |
| Appendix A (bipartite case, due to Bowen, Kun and Sabok) | Appendix A | hostile audit |

Numbering of the lemmas: Lemma 3.1 = Lemma 1; Lemma 3.2 and Corollary 3.3 = Lemma 2 and step (1a) of Theorem 2; Propositions 4.1, 4.2, 4.3 = Propositions 3, 4, 5; Lemma 5.1, Proposition 5.2, Lemma 5.3 = steps (1), (3), (4) of Theorem 2; Proposition 7.1 = steps (1)–(3) of Corollary 6; Lemmas A.2–A.5 = Sections A.1–A.4.

## Corrections of the hostile audit that are included

- F1: the dichotomy for edge cuts is quoted as Lemmas 2.3 and 2.6, Corollary 2.7 of Csóka–Lippner (numbers of the journal version, checked in the journal file).
- F2: the abelian groups (Weilacher, Theorem 2) are credited, also for graphs that are not bipartite. The novelty sentence excludes them, and also generating sets with an element of even order (Kechris–Marks, Section 14).
- F3 concerns the sheet text only. The corresponding hypotheses ("almost every component", "finitely generated", "measure preserving") are in the paper.
- O1: labels on the edges (Remark 10.1) and Problem 14.5 of Kechris–Marks (Section 1.1).
- O2: Theorem 1 does not refer to the sheet; the two-ended case is proved in Section 8.
- O3: components that are not isomorphic to one fixed graph (Remark 5.4).

## Deviations from the report

1. **Theorem 4 (Section 6) is new.** The report has it as a remark without a proof. The condition "|∂F| ≥ d+1" is not needed for 2 ≤ k ≤ d/2.
2. **Groups with two ends (Section 8).** The proof of Proposition 8.2 (Lemmas 8.3 and 8.4) is new and shorter than the audited one in `targets/fiid-matchings`; it also differs from Proposition T in the hostile audit, which is an independent proof of the same statement. Remark 8.5 (Borel perfect matchings for all free Borel actions if |Δ| is even, bipartite or not) uses the same lemma.
3. Lemma 3.2 replaces two similar limit arguments of the report.
4. Section 9 uses Stallings' theorem directly; Theorem 5.12 of Scott–Wall is quoted only in parentheses.
5. Corollary 6 contains the bipartite graphs (Appendix A and the spanning tree theorem of Timár). So Theorem 1 does not depend on the preprint of Bowen, Kun and Sabok.
6. After Corollary 5: the answer to Question 5.1 of Kun for amenable groups (also stated in the hostile audit, Section 5).
7. Facts that only one check has seen: Remark 5.4 and Remark 10.1 (hostile audit). Both are remarks with complete proofs.

## Points that a referee should check first

1. Proposition 4.1, Step 3: the inequality z(∂A) ≥ 1 for all finite odd sets A, and the order of the constants (ε, δ, k, D, R).
2. Propositions 4.2 and 4.3: ν does not depend on η.
3. Proposition 6.1 and the proof of Theorem 4 (new): formulas (6.1), (6.2), and the conditions in Theorem A(b) (Schrijver, Theorem 33.2) for the pieces.
4. Lemma 8.4 (new): the count (8.2), the claim that follows it, and case (b).
5. Proposition 7.1, Steps 2 and 3.
6. Appendix A: Lemmas A.3 and A.5.

Black boxes: Csóka–Lippner, Theorem 1.1 (non-amenable groups); Edmonds' theorem in both forms; Tutte; Hall; Stallings; Timár, Theorem 1.1 (only for bipartite graphs); Ornstein–Weiss (only for Corollary 5); Choquet, Krein–Milman, Ekeland (Appendix A).
