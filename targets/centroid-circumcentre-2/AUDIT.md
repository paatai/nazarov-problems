Curated by Paata Ivanisvili
# AUDIT — target `centroid-circumcentre-2` (N121; 22 December 2026, PT)

## Files
| File | md5 | Remark |
|---|---|---|
| `constructor_A.md` (constructor bc-ccfb61b0, 05:29 PT) | 341de552698e2dd8c55b9bb2149466e8 | before the errata 17c78dd0124f68d3f95adb0a30f3fb93 (this version was audited); only the section "Errata after the audit" was added |
| `blind_statements_A.md` | 5bbc692f0feb4da9f631b01848248c4a | statements for the blind reader |
| `audit_hostile_A.md` (bc-700d7608) | 26bef669721a30930ef0019574472dc9 | final 06:01 PT |
| `blind_reconstruction_A.md` (bc-37da1b33) | 82bf184f23b80eb7a2995e7f1e3cd863 | proofs on file 05:55 PT, literature and disclosure added 06:03 PT |

`blind_hints_A.md` (d248772ae39aaf9367dd4edc04592783) was not opened by the blind reader. `code_A/`, `code_audit_A/`, `code_blind_A/` contain numerical checks only; no proof depends on a computation.

## Verdict (06:06 PT): VERIFIED, a further partial answer to N121
* **Hostile audit A: VALID**, all claims, line by line; no error in a proof. Required: one citation (R1) and three changes in the proposed sheet text (R2–R4). Own programs, no violation. The proof of Theorem 1.1 in the preprint arXiv:2611.11635 was read as well and found correct.
* **Blind reconstruction A, level 1: VALID**, all statements, no correction. Other proofs of all main steps: the bound for the Steiner point by pairing values of the support function; the bound for the boundary centroid from the volumes of the projections of K ∩ {x_1 ≥ t} (an almost monotone quantity, no cut at the height T and no use of the inequality of Minkowski and Radon); the one-dimensional inequality from a maximum over a family of functions with two parameters; a complete proof of the localization step (bisection), so no imported theorem except Brunn–Minkowski.
* *Disclosure of the blind reader.* After its proofs were on file (05:55 PT) the search tool showed it the abstract, the introduction and the first lines on sharpness of the preprint; it did not open the text. I see no influence on the proofs.
* **Third reader.** The recorder is the hostile auditor. After my verdict was saved I read the blind reconstruction completely, line by line; no error found.

**Verified twice:**
1. **Theorem 1.** |⟨s(K)−c(∂K),u⟩| < ((2d−3)/(2d−2))·w_K(u) for d ≥ 3; the constant is optimal for every d ≥ 3. (For d = 2 the same formula gives the known sharp constant 1/2, and the inequality is strict there too.)
2. **Theorem 1'.** For K with the projection [0,1] on the first axis: ⟨s(K),e_1⟩ ≤ (1+T)/2 and ⟨c(∂K),e_1⟩ ≥ T/(2(d−1)), d ≥ 2, T the supremum of the first maximum points of the widths of the sections. If one width is nondecreasing on [0,τ], then ⟨c(∂K),e_1⟩ ≥ τ/(2(d−1)).
3. **Theorem 2.** |⟨c(∂K)−c(K),u⟩| ≤ D_d·w_K(u), d ≥ 2.
4. **Theorem 3.** |c(∂K)−c(K)| ≤ D_d·diam K and |c(∂K)−c(K)| < (D_d/γ_d)·w̄(K), both constants optimal for every d ≥ 2.

Item 2 with T = 1 is the positive answer to Problem 6.4 ("the missing lemma") of `paper/centers-mean-width`. Item 3 is the hypothesis (H_d) of that paper.

## Fixes
| Fix | Status |
|---|---|
| R1: localization lemma, cite Lemma 2.1 of Kannan–Lovász–Simonovits (1995); the 1993 paper has "upper" in place of "lower" semicontinuous | errata; sheet |
| R2: credit to the preprint, same route | sheet |
| R3: the extremal bodies V_N written out | sheet |
| R4: the refined form with T | sheet |

## Known and new
* Known: Theorem 2 and the diameter part of Theorem 3 (d = 2: Nazarov, Ryabogin, Yaskin 2025; d ≥ 3: preprint of Myroshnychenko, Ryabogin, Tatarko, Yaskin, November 2026, unrefereed). Our proof has the same route; the constructor wrote it before the text of the preprint was read. From the earlier target `centers-mean-width`: Theorem 1 for d = 2, ⟨s(K),e_1⟩ ≤ (1+T)/2, the lower bound for the constant in Theorem 1.
* New as far as we can tell: Theorem 1 for d ≥ 3 and the bounds for ⟨c(∂K),e_1⟩ in Theorem 1'. The bound by the mean width for d ≥ 3 is an immediate consequence of the bound by the diameter; it was conditional on the preprint before.
* Older literature on the centroids of curvature, asked for by the blind reader: T. Kubota, Tôhoku Math. J. 14 (1918), 20–27, and B. Su, Japan. J. Math. 4 (1927), 195–201, were read by the recorder (06:04 PT): loci and coincidence of the centroids of parallel curves and surfaces, no estimates. R. Schneider, Abh. Math. Sem. Univ. Hamburg 37 (1972), 112–132 and 204–217, and R. C. Bose, S. N. Roy (1935) were not accessible; the titles and the citing works give no hint of a bound for the distance.

## The proofs printed on the sheet
Theorem E (= Theorems 1, 1'): complete, proof of the constructor, shortened by the recorder (Step 4 is written with H₊+H₋ = w_ω sin ψ). Theorem F (= Theorems 2, 3): main steps only; complete proofs are here in `constructor_A.md`, Sections 3, 5–7, and in `blind_reconstruction_A.md`, Sections 4–6.

## Not recorded: no second reader
`audit_hostile_A.md`, Section 9: (a) w_K(u)/(2d) ≤ ⟨c(∂K),u⟩−min_K⟨x,u⟩, sharp; (b) for bodies of revolution the sharp constant for the Steiner point and the *boundary* centroid is 1/2 for every d ≥ 2 (the first question of item 4 in Section 9 of the paper). Not on the sheet. The sheet said "1/2 for bodies of revolution" in the item on the boundary centroid; verified is the pair (Steiner point, centroid) (`targets/centers-mean-width/`, Proposition B4). The sentence was corrected.

## Open
|g−o| ≤ c_dR for all bodies, d ≥ 3 (`constructor_A.md`, Section 8, reports what was tried); the pair (g,o) relative to the diameter for d ≥ 3 and to the mean width; the boundary centroid with the incentre or the circumcentre; the Steiner point with the circumcentre, and with the two centroids relative to other sizes than the directional width.

## Recorded
Sheet N121 (stays partial; new Theorems E and F), the index entry, `catalog/openness/D_convex.md` (last line of P139-Q3), log and progress entries, at 06:08 PT.
Earlier paper: `paper/centers-mean-width`, Version 1.2 (06:04 PT) with a dated note. It would be better to have a Version 2 with the proof of Theorem 1 as a new part of Section 6 and without the conditional statements; this needs a paper audit.
