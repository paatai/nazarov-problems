Curated by Paata Ivanisvili

# STATUS — paper/nodal-domains-bounded

**Status: draft 1, before the paper audits** (03:37 PT, 22 December 2026).

- Title: "On the boundedness of nodal domains of planar Gaussian fields". 24 pages, `amsart`.
- Problem N093 (Nazarov–Sodin 2016, Section 1.1.3), sheet Section 3. Targets: `nodal-slit-plane`, `nodal-half-plane`, `nodal-domain-bounded`; Appendix A: planar case of `nodal-large-components` (N091).
- The results of `nodal-domain-tail` are not in this draft: at the time of writing that target had no blind reconstruction. A section on them is prepared (about nine pages).

| File | md5 |
|---|---|
| `main.tex` (1025 lines) | a59ece1e22700a293384a9b4089f7f00 |
| `main.pdf` (24 pages) | 6565278df40f3df734b9bd6594df13fe |

Compilation: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs; no warnings, no undefined references, no overfull or underfull boxes. Auxiliary files removed.

## Sources

| Short name | File | md5 |
|---|---|---|
| C1 | `nodal-slit-plane/constructor_A.md` | 0fa001a1df591e77ba3fd9c0ffae3a2c |
| B1 | `nodal-slit-plane/blind_reconstruction_A.md` | c3bc48b105abbdce2144a6fa50de5faa |
| H1 | `nodal-slit-plane/audit_hostile_A.md` | 15bfc1c8d7a299d45b458715603aaa6f |
|  | `nodal-slit-plane/AUDIT.md` | 576974cee1ffcd70ebf98c3ebb446710 |
| S1 | `nodal-slit-plane/supplement_finitely_many.md` | 12356d5a71fb8c5ff8d7b02d24b0bf19 |
| C2 | `nodal-half-plane/constructor_A.md` | ac30a5b4e99368f3a68d65c5278fc1b3 |
| B2 | `nodal-half-plane/blind_reconstruction_A.md` | dad41587549ad712074b70a6ac459ad1 |
| H2 | `nodal-half-plane/audit_hostile_A.md` | 4acd4af37e4018dc2498b96529eb4e04 |
|  | `nodal-half-plane/AUDIT.md` | 67b672e1bbb099a1666136c708212d2f |
| C3 | `nodal-domain-bounded/constructor_A.md` | 094a4ff1b86733d638209f90c40f34c5 |
| B3 | `nodal-domain-bounded/blind_reconstruction_A.md` | b85323c874bee590d84a86a77daabbaa |
| H3 | `nodal-domain-bounded/audit_hostile_A.md` | 5e2ce518c1ce609d19fc325dcc65c7d4 |
|  | `nodal-domain-bounded/AUDIT.md` | 791530a8054e1de566789b389df7dfec |
| C4 | `nodal-large-components/constructor_A.md` | 6fba941d597d2fa3b827698840f44862 |
| B4 | `nodal-large-components/blind_reconstruction_A.md` | b107b82315c31ee4194760a8a8ca033c |
|  | `nodal-large-components/AUDIT.md` | 80791704477a82dc9b306eee09a12060 |
| N093 | `problems/N093…/problem.tex` | f721c124961b19a881782bb32ebf3b31 |

## Map: statements → sources and checks

"Both" means: hostile audit and blind reconstruction, both VALID.

| Paper | Source | Checked by |
|---|---|---|
| Theorem 1, case (i) | C1 Theorems 1, 2; proof along B1 Sections 2–7 and N093 Section 3.1 | both |
| Theorem 1, case (ii) | B1 Section 5 (Theorem A) | reconstruction, and a second reader line by line (`nodal-slit-plane/AUDIT.md`) |
| Lemmas 3.1, 3.2, 3.5 | B1 Lemma 1, Corollary in Section 2, Sections 4 and 5 | as Theorem 1; written out in more detail |
| Lemmas 3.3, 3.4 | B1 Section 3; Alexander 1996, Lemma 2.6 | both |
| **Remark 3.6** (finitely many unbounded components) | S1 | **written by one reader only; no second check yet** |
| **Remark 3.7** (closed sets) | C1, erratum 3 (fix F3 of H1): pushing {F ≥ 0} into {F > 0} | proposed by the auditor; **the short argument for the components is written here for the first time** |
| Remark 3.8 (spanning tree) | C1 Section 8, B1 Section 9, H1 | both, as a remark; the references Theorems 10.1 and 12.2 of Benjamini–Lyons–Peres–Schramm were read |
| Corollary 2 | C1 Section 7; proof of B1 Section 8 (stability in the sup norm) | both |
| **Remark 4.1** (sphere without a cut) | H1 | statement VALID in the audit; **the proof is written out here for the first time** |
| Theorem 3 | C2 Section 5 | both, with different proofs |
| Theorem 8, Appendix A | C4 Theorem 2; proof of B4 Sections 0–7 | both, with different proofs |
| Theorem 7 | B3 (exponent c₂/c₁); short proof of N093, Section 3.2 | reconstruction, and a second reader |
| Lemma 6.1 | C3 Section 8, B3 | both; the proof here is short and new |
| Remark 6.2 | H3 (circles of radius 1 and 3), B3 Section 7.3 (b) | each part by one, read by the other |
| Theorem 4 | C3 Sections 4, 5; the cutting of arcs from B3 | both |
| Corollary 5 | C3 Section 6 | both |
| Remark 7.2 | C3 Section 6, "More examples"; H3 | audit |
| Theorem 6 | C3 Section 7, with Theorem 7 in place of its Lemma 4 | both (different proofs) |
| Remark 8.7 | C3 Section 6, errata 8 | both |

## Deviations from the sources

1. Theorem 1: the proof is the one printed on the sheet, expanded into Lemmas 3.1–3.5. The comparison of disjoint curves, the graph T, the direction M(S) of a side and the set Π(F) are stated separately.
2. Theorem 3 (b): the separation lemma of C2 (Lemma 3.1 there) is replaced by a parity count of the zeros on the boundary (Lemma 5.1).
3. Theorem 3: the constants of the mixing estimate depend only on a and b; this uses Remark 1.3 of Beliaev–Muirhead–Rivera and its proof (continuity in the Hessian, upper bound for the fourth derivatives).
4. Theorem 6: the product inequality with exponent c₂/c₁ gives explicit constants (a₁, a₂, a₃); Case 1 of Lemma 8.3 uses five events and rectangles 3/2 : 1 instead of seven events and 2 : 1.
5. Theorem 4: arcs are cut at points where both deficits agree (B3), not at deficit 1/8; the topological lemma (Lemma 7.1) is stated for two disjoint open sets.
6. Appendix A: only the plane and only the level 0; the charts and all terms for the sphere are dropped, some constants are smaller (for instance ρ₀ = Lt).
7. Not in the paper: the theorem of `nodal-half-plane` for finitely many unbounded domains (contained in Remark 3.6), simulations, the isotropic example of H1 Section 6.

## Points that a referee should check first

1. Remarks 3.6, 3.7 and 4.1 (see the table).
2. Lemma 3.5 and the text after it: the direction of an infinite end of T, and (3.3); Step 2 of the proof of Theorem 1 in both cases.
3. Lemma 5.1 (parity), and the dependence of the constants in (5.4).
4. Theorem 7, Step 2: Theorem 1(ii) of Chen–Dafnis–Paouris with all p_i = c₁/c₂, and the reduction to a non-singular K.
5. Section 7, Step 3: continuity of q in the point of division, and the case of the full circle.
6. Lemmas 8.3–8.6: only the ratio c₂/c₁ enters the constants.
7. Appendix A: Lemma A.2 (only one variable of each kernel is used), Lemma A.8 (order of the parameters, Steps 4–6).
8. Credit: Vanneuville's unpublished result (2024) is known to us only through "Related works" in version 3 of Beffara–Gayet; it may overlap with Theorem 6 (a).

## Bibliography

26 entries, all cited. The data were compared on 22 December 2026 with the DOI registry or, for preprints, with the arXiv pages. Read for the statements used here: Nazarov–Sodin (arXiv v1), Alexander, Severo (arXiv v2), Chen–Dafnis–Paouris, Beliaev–Muirhead–Rivera, Tassion, Rivera–Vanneuville, Muirhead–Rivera–Vanneuville, Muirhead (arXiv v2), Beffara–Gayet (both), Klausen–Kravitz, Benjamini–Lyons–Peres–Schramm. Quoted through these or through the reports: Pitt, Borell, Burton–Keane, Howard–Newman, Chaika–Krishnan, Timár, Aizenman–Burchard, Rivera (HAL), Duminil-Copin–Rivera–Rodriguez–Vanneuville. Books: Azaïs–Wschebor, Janson, Grimmett (page 289 for Zhang's argument: quoted through Klausen–Kravitz).
