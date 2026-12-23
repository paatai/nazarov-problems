Curated by Paata Ivanisvili

# STATUS — paper/fiid-perfect-matchings

## Version 1.1 (02:41 PT, 22 December 2026): one sentence and one reference added; the paper stays FINAL

Section 1.5 now says that Kun's question has a negative answer for free groups of finite rank at least 2 with the standard generators (Z. Nie, unrefereed preprint, version 2.0 of 13 December 2026, Corollary 2.2; proof read by two readers of this project, `catalog/recheck/second_reading_N196_Nie.md`). Version line on the first page.
No theorem, proof or number of a statement changed. **The new sentence was not read by the paper auditors.** Exact old and new text: `REVISIONS.md`.
21 pages, 32 references. `main.tex` md5 `796cec5969692682ec45022036a84868`, `main.pdf` md5 `b64e8d2b100f5f268e76ca5cf19c059a`. No warnings, no undefined references, no overfull or underfull boxes.
The version before: `main.tex` md5 `b2b8e44682067c04c76f6407222ac78a`, `main.pdf` md5 `4ed9d6685a19f700097ebefcd7071d26`; its record follows.

## Version 1

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

Tuesday 22 December 2026, 01:16 PT.

- Title: "Factor of i.i.d. perfect matchings in Cayley graphs". 21 pages, `amsart`, 31 references.
- Target: `targets/fiid-matching-exponential` (problem N196, recorded as solved on 21 December 2026; `AUDIT.md` there). Main paper on the question.

| File | md5 |
|---|---|
| `main.tex` | b2b8e44682067c04c76f6407222ac78a |
| `main.pdf` (21 pages) | 4ed9d6685a19f700097ebefcd7071d26 |
| `AUDIT_paper_1.md` (ACCEPT WITH FIXES; 0 fatal, 0 major, 1 medium, 6 minor) | 96de12f9bd5f770e16c185830a1851cb |
| `AUDIT_paper_2.md` (ACCEPT WITH FIXES; 0 fatal, 1 major, 11 minor) | 8fad9c4b0be9addabf8f8585bd429ff1 |

Both audits read draft 1 (`main.tex` c2e87f7e3587f7f137460d8fe8976bb4). Neither reports a gap. No theorem has changed.

Compilation: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs; no warnings, no undefined references, no overfull or underfull boxes. Auxiliary files removed. No code belongs to the paper.

## Applied fixes

- **M1 of both audits (medium in audit 1, major in audit 2): a part of Theorem 4 was known.** New credit in Section 1.3 to Bowen, Conley and Weilacher, "Measurable regular subgraphs", and to Corollary 3.8 of Bowen–Kun–Sabok; the novelty sentence is restricted.
- **Minor points, all of them.** Audit 1: 1–6. Audit 2: 1–11. Credits (abelian groups, also in the abstract; even k in Corollary 5; automorphisms of ℤ^d; the expectation stated before Question 1.5), exact scope of cited results (Weilacher, Murray, Kechris–Solecki–Todorcevic, Csóka–Lippner for infinite graphs), publication status of Conley–Gaboriau–Marks–Tucker-Drob, open questions in Section 1.5, hypothesis in Remark 10.2.
- **Two proofs were completed:** Lemma 5.3 (f_i(x) = x for i > |C_x|) and Section 7 (an FIID set of edges is a Borel map; the factors of Timár are equivariant).

## M1, checked line by line at the merge

Let 𝒢 be a hyperfinite one-ended graphing of degree 2m, bipartite or not.

1. 𝒢 has a measurable orientation with in-degree = out-degree = m (Bowen–Kun–Sabok, Corollary 3.8; they apply their Theorem 3.3 to the barycentric subdivision with the constant function 1/2).
2. Take two copies x₁, x₂ of every point and the edge {u₁, v₂} for every oriented edge u → v. This graph is bipartite and m-regular. It is hyperfinite, because its components lie in the classes of a finite extension of the relation of 𝒢.
3. It has a measurable j-factor H if j ≤ m and j is even or m is odd (Bowen–Conley–Weilacher, Theorem 1.1, second item).
4. Every edge of 𝒢 comes from exactly one edge of the new graph. So the edges of 𝒢 that come from H have degree deg_H(v₁) + deg_H(v₂) = 2j at v: a 2j-factor.

So Theorem 4 was known if d = 2m, k = 2j and m is odd or j is even. This is the same set of cases as in audit 1 (d ≡ 2 mod 4 and k even, or 4 | d and 4 | k). It contains no odd k, so Theorems 1–3 are not affected. New in Theorem 4: odd k, odd d, and k ≡ 2 (mod 4) if 4 | d.

## Added statements that only one audit proposed; proof or source checked completely at the merge

- 2j-factors for all j ≤ m as above (stated in audit 2; Corollary 1.2 of the source has only 2- and 4-factors): steps 1–4.
- For even k the k-factors in Corollary 5 are elementary. Let S contain p pairs s^{±1} with s² ≠ 1 and q elements with s² = 1. If k ≤ 2p, use k/2 of the pairs; if k > 2p, use all pairs and k − 2p ≤ q of the other elements. The action is free, so the edges are different.
- Corollary 5 for abelian groups is contained in Weilacher's Theorem 2: the remark after that theorem and the beginning of his Section 4 give |S| colours for all free Borel actions if the rank is at least 2. Every colour class is a perfect matching.
- FIID 2-factors of the kagome lattice: in a Schreier decoration (Bencs–Hrušková–Tóth 2024, Theorem 1.1) every vertex has one incoming and one outgoing edge of each colour.
- Proposition A.1 contains Corollary 1.2 of Bowen–Kun–Sabok: Lemma 2.10 of Conley–Gaboriau–Marks–Tucker-Drob gives, in the measure preserving case, a one-ended forest that spans almost every component as one tree.
- Murray's Theorems 1.1 and 1.2 (scope), Timár's definition of a factor (equivariant under rooted isomorphisms), Weilacher's Corollary 2 and Proposition 1: read in the sources.

## Deviations from the audits

1. Bowen–Conley–Weilacher is cited as "Proc. Amer. Math. Soc., to appear" (audit 2), not as an unrefereed preprint (audit 1). Checked on 22 December 2026 in the publication lists of two of the authors.
2. Where both audits change the same passage (Section 1.3, Section 1.5, Lemma 5.3) one merged text is used. For M1 it follows audit 2; Question 1 of Bowen–Conley–Weilacher is mentioned in half a sentence.
3. Small changes of wording: the novelty sentence for Theorem 4 also names the lattices of Bencs–Hrušková–Tóth; "even with Borel sets" is replaced by the statement on the number of colours for all free Borel actions; Kun's question is called open "in general", because it is answered for Kazhdan groups; Weilacher's Corollary 2 is described without the example of polynomial growth.
4. The two optional patches are not applied (see below).

## Who checked what

| Paper | Checks |
|---|---|
| Theorems 1, 2, 3; perfect matchings in Corollaries 5, 6 | hostile audit A, blind reconstruction A (level 1), both paper audits |
| Theorem 4 with Proposition 6.1 (new proof), hence the k-factors in Corollaries 5, 6 | both paper audits, every line; read again at the merge |
| Propositions 8.1, 8.6 | earlier audits (`targets/fiid-matchings`), both paper audits |
| Proposition 8.2 with Lemmas 8.3, 8.4 (new proof) | both paper audits, every line; other proofs of the statement in the hostile audit and, for graphs that are not bipartite, in the blind reconstruction |
| Remarks 5.4, 8.5, 10.1 | both paper audits (5.4 and 10.1 also in the hostile audit) |
| Appendix A (bipartite case, due to Bowen, Kun and Sabok) | hostile audit A, both paper audits |

## Optional items of the audits (not in the paper; one check each)

- `code_audit1/optional_remark_kfactors.diff`: measurable k-factors for d-regular one-ended graphings that are not transitive, under a cut condition; for even d and k it is enough that |∂A| ≥ 3 for all finite nonempty A.
- `code_audit2/optional_components.diff`: the numbers c and L in Theorem 3 may depend on the component.

## Sources

- `targets/fiid-matching-exponential/constructor_A.md` 0b7fbf38cfd460911a24cdaed6b90942 (with errata; the draft used 00080c23993a04b9d6b344d9c56c806e)
- `targets/fiid-matching-exponential/audit_hostile_A.md` 2f6e972b13d37f8dc4f210d6e35d69aa
- `targets/fiid-matching-exponential/blind_reconstruction_A.md` 40a2111a20c763a747ec900a51a9aac2 (nothing from it is used in the text)
- `targets/fiid-matchings/constructor_E.md` 49220995e988a029a258910f08aa427c (two-ended groups; statement only, the proof in the paper is a different one)

Numbers in the paper and in `constructor_A.md`: Theorem 1 = Corollaries 4, 5; Theorem 2 = Theorem 1; Theorem 3 = Theorem 2; Theorem 4 = remark in Section 10 (no proof there); Corollary 5 = Corollary 3; Corollary 6 = Corollary 6 and Proposition A. Lemma 3.1 = Lemma 1; Lemma 3.2 and Corollary 3.3 = Lemma 2 and step (1a) of Theorem 2; Propositions 4.1, 4.2, 4.3 = Propositions 3, 4, 5; Lemma 5.1, Proposition 5.2, Lemma 5.3 = steps (1), (3), (4) of Theorem 2; Proposition 7.1 = steps (1)–(3) of Corollary 6; Lemmas A.2–A.5 = Sections A.1–A.4.

Differences from that report: Theorem 4 and the proof of Proposition 8.2 are new; Section 9 uses Stallings' theorem directly; Corollary 6 contains the bipartite graphs, so Theorem 1 does not depend on the preprint of Bowen, Kun and Sabok; the answer to Kun's Question 5.1 for amenable groups is added after Corollary 5.

Black boxes: Csóka–Lippner, Theorem 1.1 (non-amenable groups); Edmonds' theorem in both forms; Tutte; Hall; Stallings; Timár's theorem on one-ended spanning trees (only for bipartite graphs); Ornstein–Weiss (only for Corollary 5); Choquet, Krein–Milman, Ekeland (Appendix A).
