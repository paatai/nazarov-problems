Curated by Paata Ivanisvili

# STATUS: paper/sphere-skeletons

**Status: new version (version 3), draft, waiting for two paper audits.** 22 December 2026, 02:17 PT.

- Title: "Skeletons of gravitational allocation for random points on the sphere", 42 pp. Problem N069 (Nazarov, Sodin and Volberg, Question 12.6).
- `main.tex` md5 089d38c8ba81b59532837621abec749c, `main.pdf` md5 34b0b238c8716b6b13f2ee3e6c61d2bd. Four pdflatex runs; no errors, warnings, undefined references, overfull or underfull boxes; no auxiliary files here.
- Version 2.1 (34 pp., `main.tex` md5 1b3e96fe8ac357b976d45b2a1213bb2e): `git show 6cd191ba:paper/sphere-skeletons/main.tex`; its status file is `STATUS_v2.md`. Version 2 passed two paper audits; `AUDIT_paper_*` and
  `code_audit*/` belong to versions 1 and 2. What changed, with a table of old and new numbers: `REVISIONS.md`, last section.

## 1. What has been checked, and how often
"Checked twice" = hostile audit and independent blind reconstruction of the statement, both positive. The last column says which proof is printed.

| Paper | Checks of the statement | Printed proof |
|---|---|---|
| Theorems 1.4(a)–(e), 1.7, 1.8(a),(b), 1.9, Propositions 1.5, 1.6, Corollary 3.2, Sections 2–7 | versions 1 and 2: target `sphere-skeletons`, checked twice or as listed in `STATUS_v2.md`; two paper audits of each version | text of version 2.1 (edits: `REVISIONS.md`) |
| **Theorem 1.8(c)** (three points: exactly the figure-eight and the theta graph), **Theorem 1.10(a)** (separatrices end at the two nearest points) | target `skeleton-sphere-three`: audit VALID (02:04 PT), blind VALID (01:58 PT). **Checked twice** | 1.10(a): the constructor's proof (audited line by line), written in the chart with the critical point at infinity, as in Section 6 of the blind reconstruction. 1.10(b) and 1.8(c): Section 4 of the audit report |
| Theorem 1.10(b), the additional words "G_A is the path ... of the two shorter sides" | **checked once**: proved in Section 4 of the audit report, re-derived line by line by the writer of this version and tested on 1500 random triples | Section 10.3 |
| **Theorem 1.12(a), (b)** (one sink, area at most 2π), Proposition 8.1 (inequality), Theorem 1.12(c) (caps) | target `skeleton-sphere-pendant`: audit VALID, blind VALID. **Checked twice** | Proposition 8.1: the constructor's proof; Theorem 1.12: Neumann function as in `paper/skeleton-topology`, Section 2 |
| "V is strictly decreasing along every hyperbolic geodesic that ends at the sink" in 1.12(b) | an immediate consequence of (8.8) and Proposition 8.1; **not checked by anybody else** | Section 8.2 |
| Proposition 8.4 (classical solutions) | Theorem 2' of the target: checked twice, for C^{1,α} boundary off the sink | here for C¹ boundary; the proof is that of `paper/skeleton-topology`, Proposition 2.4, with another density |
| Theorem 1.11 for Morse–Smale configurations | target `skeleton-sphere-pendant`, Theorem 3: **checked twice** | see the next line |
| **Theorem 1.11 as printed** (all configurations with nondegenerate critical points, so almost surely for every N) | target `skeleton-sphere-pendant`, supplement S1 of the audit report: **checked once** (proved by the auditor; re-derived by the writer). A second check (`second_check_S.md`) is running, due 05:30 PT | Section 9.2 follows S1; the comparison with the solution on the disc is Lemma 8.3 |
| **Theorem 1.13(a)** (degree two for every N ≥ 4) | supplement S2 of the audit report: **checked once** (proved by the auditor; re-derived by the writer, numerical test for N = 4, 5, 6, 9, 20). Second check running | Section 9.3 follows S2 |
| **Theorem 1.13(b)** (loop saddles for every N ≥ 13) | supplement S3 of the audit report: **checked once** (proved by the auditor; re-derived by the writer, numerical test for N = 13,…,30). Second check running | Section 9.4 follows S3; new detail: simple zeros of R by the choice of ε |
| Remark 10.5 (saddle connections for isosceles triangles with a short base) | remark in the constructor's file (Section 5) and Section 7 of the blind reconstruction, both without this explicit family; the written proof was **not checked by anybody else** | Section 10 |
| Theorem 11.14 and the rest of Section 11 except Corollary 11.15 | version 2: target `sphere-skeletons`, checked twice; two paper audits | text of version 2.1 (Section 8.1–8.3 there) |
| Corollary 11.15 (end points in the normal form) | Lemma 6 and Section 6.2 of the constructor's file: audit VALID; **checked once** | Section 11 |
| Section 13, numerical sentence on the area 2.964π | blind reconstruction, recomputed by the auditor and by the writer; evidence only | – |

## 2. Where a referee should look first
1. Proposition 8.1: the pole term −β in (8.4), the two bounds for ⟨f₁,f₀⟩ in Step 3, monotonicity of δ, and the passage r → 1.
2. Section 9.2: the domain W is not a Jordan domain in general; the flux identity (9.1), the crosscuts that show that the sink is one prime end, and Lemma 8.3.
3. Section 9.3: the region 𝒢 and the order of the choices (r, then y₁ and X₁, then η). Section 9.4: the computation at the saddle, N = 2n+1 and N = 2n+2.
4. Section 10: Lemma 10.1 (sign), Lemma 10.3 (the claim λ < −1/2 and the side on which each triangle lies), Lemma 10.4 (almost every starting point), the three lunes in Section 10.3.
5. Section 1.7: the paragraph on [JJT91] (graphs of rational Newton flows), which says how that classification is related to Question 12.6.
6. The status of non-Morse–Smale configurations: Theorem 1.13 speaks about open sets of configurations, not about types in 𝒯_N, because for N ≥ 4 it is not known that Morse–Smale configurations are dense.

## 3. Open questions
Section 13: genericity for N ≥ 4; which maps occur for N ≥ 4; loop saddles for 4 ≤ N ≤ 12; Morse–Smale configurations with 2N − 4 maxima; the best area in Theorem 1.12(b). Results of the target `skeleton-sphere-general` (N ≥ 4: trees, two maxima, Morse–Smale
examples with parallel edges, subgraphs) are **not** in the paper, because they have not been checked.

## 4. Sources (md5)
`targets/skeleton-sphere-pendant/`: `constructor_A.md` 410dbf4a87a0da2ea6be6452e6940672 (audited version 6bef601cbe4a9daa7493ab7825fb6d67), `audit_hostile_A.md` b82557e5005749d4048f43a6cc60f7d5, `blind_reconstruction_A.md` 24b093d9a27ba4d870fab521ddaa92b8,
`AUDIT.md` 26d4eec98bffb9fc830f64ce976503c0.
`targets/skeleton-sphere-three/`: `constructor_A.md` a56c0b9b976a8549686a8533915d2cb6, `audit_hostile_A.md` c1fbe3f1c4dcf52668386c9148154105, `blind_reconstruction_A.md` edec6760eba304f13b11ded5d7cf3beb.
`targets/sphere-skeletons/`: as in `STATUS_v2.md`. `paper/skeleton-topology/main.tex` (for the citations [Iva3, Theorems 1.4–1.7, Section 3.4]): md5 1e87f2c32cccc4dfd86e42ea29f9a6e8.

## 5. Literature
New references: [JJT91] (text of the paper read; data checked on Crossref), [SSH06] and [DJYZ26] (abstracts read; data checked on Crossref and arXiv), [Pom92] (theorem numbers as in the blind reconstruction of `skeleton-topology-2`, not compared with the book again). The other references are those of
version 2.1.

## 6. Numerical tests made while the text was written (not in the paper)
Three points: 1500 random triples (ends of all separatrices, position of the saddles and maxima, the count in Section 10.3): no deviation. Section 9.3 for N = 4, 5, 6, 9, 20; Section 9.4 for N = 13,…,30; Remark 10.5 for one configuration. `code/` is unchanged (exact checks for Sections 5–7).

## 7. Consequences elsewhere
- `paper/skeleton-topology` cites this paper as [Iva3] for "simply connected domains of area at most one half of the sphere" and for "no vertex of degree one": Theorems 1.12(b) and 1.11.
- Sheet N069: the item on [JJT91] was added to "Previous results" on 22 December 2026, 01:52 PT; the paper line ("version 2.1, 34 pp.") must be changed when this version is final.
