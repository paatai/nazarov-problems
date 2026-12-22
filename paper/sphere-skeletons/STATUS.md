Curated by Paata Ivanisvili

# STATUS: paper/sphere-skeletons

**Status: new version (version 3), draft, waiting for two paper audits.** 22 December 2026, 03:06 PT.

- Title: "Skeletons of gravitational allocation for random points on the sphere", 42 pp. Problem N069 (Nazarov, Sodin and Volberg, Question 12.6).
- `main.tex` md5 10a062aca26d7f8357bb91f1690e4d29, `main.pdf` md5 a34a29da6a81ced0daf61b198c871702. Four pdflatex runs; no errors, warnings, undefined references, overfull or underfull boxes; no auxiliary files here.
- Version 2.1 (34 pp., `main.tex` md5 1b3e96fe8ac357b976d45b2a1213bb2e): `git show 6cd191ba:paper/sphere-skeletons/main.tex`; its status file is `STATUS_v2.md`. Version 2 passed two paper audits; `AUDIT_paper_*` and
  `code_audit*/` belong to versions 1 and 2. What changed, with a table of old and new numbers: `REVISIONS.md`, last section.

## 1. What has been checked, and how often
"Checked twice" = hostile audit and independent blind reconstruction of the statement, both positive. The last column says which proof is printed.

| Paper | Checks of the statement | Printed proof |
|---|---|---|
| Theorems 1.4(a)–(e), 1.7, 1.8(a),(b), 1.9, Propositions 1.5, 1.6, Corollary 3.2, Sections 2–7 | versions 1 and 2: target `sphere-skeletons`, checked twice or as listed in `STATUS_v2.md`; two paper audits of each version | text of version 2.1 (edits: `REVISIONS.md`) |
| **Theorem 1.8(c)** (three points: exactly the figure-eight and the theta graph), **Theorem 1.10(a)** (separatrices end at the two nearest points) | target `skeleton-sphere-three`: audit VALID (02:04 PT), blind VALID (01:58 PT). **Checked twice** | 1.10(a): the constructor's proof (audited line by line), written in the chart with the critical point at infinity, as in Section 6 of the blind reconstruction. 1.10(b) and 1.8(c): Section 4 of the audit report |
| Theorem 1.10(b), the words "G_A is the path ... of the two shorter sides" | Section 4 of the audit report; second reader: the blind reader (appendix of his report, 02:16 PT: VALID). **Checked twice**; also re-derived by the writer and tested on 1500 random triples | Section 10.4 |
| Theorem 1.10 for three points on a great circle, Lemma 10.5 | Section 7, item 1 of the blind reconstruction; second reader: the recorder of the target (VALID). The counting in 1.10(b) does not need the hypothesis (appendix, remark 1). **Checked twice**; tested on 57 random triples | Section 10.3 |
| **Theorem 1.12(a), (b)** (one sink, area at most 2π), Proposition 8.1 (inequality), Theorem 1.12(c) (caps) | target `skeleton-sphere-pendant`: audit VALID, blind VALID. **Checked twice** | Proposition 8.1: the constructor's proof; Theorem 1.12: Neumann function as in `paper/skeleton-topology`, Section 2 |
| "V is strictly decreasing along every hyperbolic geodesic that ends at the sink" in 1.12(b) | an immediate consequence of (8.8) and Proposition 8.1; **not checked by anybody else** | Section 8.2 |
| Proposition 8.4 (classical solutions) | Theorem 2' of the target: checked twice, for C^{1,α} boundary off the sink | here for C¹ boundary; the proof is that of `paper/skeleton-topology`, Proposition 2.4, with another density |
| Theorem 1.11 for Morse–Smale configurations | target `skeleton-sphere-pendant`, Theorem 3: **checked twice** | see the next line |
| **Theorem 1.11 as printed** (all configurations with nondegenerate critical points, so almost surely for every N) | target `skeleton-sphere-pendant`, supplement S1 of the audit report: **checked once** (proved by the auditor; re-derived by the writer). A second check (`second_check_S.md`) is running, due 05:30 PT | Section 9.2 follows S1; the comparison with the solution on the disc is Lemma 8.3 |
| **Theorem 1.13(a)** (degree two for every N ≥ 4) | supplement S2 of the audit report: **checked once** (proved by the auditor; re-derived by the writer, numerical test for N = 4, 5, 6, 9, 20). Second check running | Section 9.3 follows S2 |
| **Theorem 1.13(b)** (loop saddles for every N ≥ 13) | supplement S3 of the audit report: **checked once** (proved by the auditor; re-derived by the writer, numerical test for N = 13,…,30). Second check running | Section 9.4 follows S3; new detail: simple zeros of R by the choice of ε |
| Remark 10.6, first part (isosceles triangles with a short base and one local maximum always have a saddle connection) | Section 3 of the audit report; second reader: the blind reader (appendix, remark 3: correct). **Checked twice**; 152 random examples | Section 10, with the argument of the report |
| Remark 10.6, second part (the example {iε, −iε, α}) | **not checked by anybody else** | Section 10 |
| Theorem 11.14 and the rest of Section 11 except Corollary 11.15 | version 2: target `sphere-skeletons`, checked twice; two paper audits | text of version 2.1 (Section 8.1–8.3 there) |
| Corollary 11.15 (end points in the normal form) | Lemma 6 and Section 6.2 of the constructor's file: audit VALID; **checked once** | Section 11 |
| Section 13, numerical sentence on the area 2.964π | blind reconstruction, recomputed by the auditor and by the writer; evidence only | – |

## 2. Where a referee should look first
1. Proposition 8.1: the pole term −β in (8.4), the two bounds for ⟨f₁,f₀⟩ in Step 3, monotonicity of δ, and the passage r → 1.
2. Section 9.2: the domain W is not a Jordan domain in general; the flux identity (9.1), the crosscuts that show that the sink is one prime end, and Lemma 8.3.
3. Section 9.3: the region 𝒢 and the order of the choices (r, then y₁ and X₁, then η). Section 9.4: the computation at the saddle, N = 2n+1 and N = 2n+2.
4. Section 10: Lemma 10.1 (sign), Lemma 10.3 (the claim λ < −1/2 and the side on which each triangle lies), Lemma 10.4 (almost every starting point), Lemma 10.5 (why a saddle lies on the circle), the three lunes in Section 10.4.
5. Section 1.7: the paragraph on [JJT91] (graphs of rational Newton flows), which says how that classification is related to Question 12.6.
6. The status of non-Morse–Smale configurations: Theorem 1.13 speaks about open sets of configurations, not about types in 𝒯_N, because for N ≥ 4 it is not known that Morse–Smale configurations are dense.

## 3. Open questions
Section 13: genericity for N ≥ 4; which maps occur for N ≥ 4; loop saddles for 4 ≤ N ≤ 12; Morse–Smale configurations with 2N − 4 maxima; the best area in Theorem 1.12(b). Results of the target `skeleton-sphere-general` (N ≥ 4: trees, two maxima, Morse–Smale
examples with parallel edges, subgraphs) are **not** in the paper, because they have not been checked.

## 4. Sources (md5)
`targets/skeleton-sphere-pendant/`: `constructor_A.md` 410dbf4a87a0da2ea6be6452e6940672 (audited version 6bef601cbe4a9daa7493ab7825fb6d67), `audit_hostile_A.md` b82557e5005749d4048f43a6cc60f7d5, `blind_reconstruction_A.md` 24b093d9a27ba4d870fab521ddaa92b8,
`AUDIT.md` 26d4eec98bffb9fc830f64ce976503c0.
`targets/skeleton-sphere-three/`: `constructor_A.md` a56c0b9b976a8549686a8533915d2cb6 (audited version; with errata 34037ab246b70103d1aa9506ef0ce7a9), `audit_hostile_A.md` c1fbe3f1c4dcf52668386c9148154105, `blind_reconstruction_A.md` edec6760eba304f13b11ded5d7cf3beb, `AUDIT.md` 3128e569ad320885b0f98d3757e83da8.
`targets/sphere-skeletons/`: as in `STATUS_v2.md`. `paper/skeleton-topology/main.tex` (for the citations [Iva3, Theorems 1.4–1.7, Section 3.4]): md5 73f2d6017759727cc1a5d3f179ec8906.

## 5. Literature
New references: [JJT91] (text of the paper read; data checked on Crossref), [SSH06] and [DJYZ26] (abstracts read; data checked on Crossref and arXiv), [Pom92] (theorem numbers as in the blind reconstruction of `skeleton-topology-2`, not compared with the book again). The other references are those of
version 2.1.

## 6. Numerical tests made while the text was written (not in the paper)
Three points: 1500 random triples (ends of all separatrices, position of the saddles and maxima, the count in Section 10.4), 57 triples on a great circle (Lemma 10.5) and 278 isosceles triples (Remark 10.6): no deviation. Section 9.3 for N = 4, 5, 6, 9, 20; Section 9.4 for N = 13,…,30; Remark 10.6 for the example with one value of ε. `code/` is unchanged (exact checks for Sections 5–7).

## 7. Consequences elsewhere
- `paper/skeleton-topology` (version 3, final) cites this paper only with the sentence "Partial answers are given in [Iva3]" (its Section 12(4)), which is true for every version. When this version is final, the sentence on simply connected domains of area at most one half of the sphere (here Theorem 1.12(b))
  may be restored there (its Section 1.4); it is not necessary.
- Sheet N069 (as recorded on 22 December 2026, 02:34 PT) and this paper agree in the statements and in the credits (Kidambi; Kidambi and Newton; Tyurin; Jongen, Jonker and Twilt). The paper line of the sheet ("Version 3 (42 pp.) ... is a draft") must be changed when this version is final.
