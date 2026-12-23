Curated by Paata Ivanisvili

# AUDIT — target `nodal-slit-plane` (N093, part (a), m = 2; 22 December 2026, PT)

**Question.** F. Nazarov, M. Sodin, *Asymptotic laws for the spatial distribution and the number of connected components of zero sets of Gaussian random functions* (2016), Section 1.1.3: is the volume of the nodal domain G_0 of the origin of a stationary Gaussian field finite almost surely? For planar fields this asks whether G_0 is bounded. The main open case is the random plane wave.

## Verdict (22 December 2026, 02:48 PT): VERIFIED — partial answer for m = 2, random plane wave included
Let F be a centred stationary Gaussian field on ℝ² whose spectral measure ρ ≠ 0 has no atoms and satisfies ∫|ω|⁶dρ < ∞, and suppose that (i) the law of F is invariant under the rotation by some α ∉ πℤ.
- **Theorem 1.** Almost surely the upper and the lower limit of the argument are infinite along every path to infinity in {F ≠ 0} or {F = 0}. If the law is also invariant under a reflection, they are +∞ and −∞.
- **Theorem 2.** Almost surely, for all rays r simultaneously, all components of {x ∉ r : F(x) ≠ 0} and of {x ∉ r : F(x) = a} are bounded; hence all nodal domains in half-planes and in sectors of angle < 2π.
- **Corollary 3.** Random spherical harmonics on the sphere cut along an arc: the nodal domain next to the tip has diameter O(1/n) in probability.
- **Case (ii)** (Theorem A of the reconstruction). (i) can be replaced by: almost surely at most one component of {F > 0} is unbounded. This holds if ∫|ω|⁸dρ < ∞ and ρ has a density that is bounded below by a positive constant near 0 (Severo 2024); no symmetry is needed.

Both checks have passed. N093 stays **partial**; the literature status stays PARTIALLY SOLVED. In the whole plane the question is open for the random plane wave.

## Files
| File | md5 | Remark |
|---|---|---|
| `constructor_A.md` | 6b0a0b489ea9f2f7373f6e1c6aab6cdf (first version, isotropic), 485c925492604885b29550541ce39068 (audited, general), 0fa001a1df591e77ba3fd9c0ffae3a2c (now) | since the audit only the last section, "Errata after the audit", was added |
| `audit_hostile_A.md` | 15bfc1c8d7a299d45b458715603aaa6f | hostile audit |
| `blind_statements_A.md` | 3452360b97f51ddf8a6b69f895cb0005 | statements given to the reconstruction |
| `blind_reconstruction_A.md` | c3bc48b105abbdce2144a6fa50de5faa | blind reconstruction, level 1 |
| `supplement_finitely_many.md` | 12356d5a71fb8c5ff8d7b02d24b0bf19 | case (ii′); complete proof, second reading pending (see the update below the table of checks); not on the sheet |

`code_audit_A/`, `code_blind_A/`: simulations for the random plane wave; no proof uses them.

## Checks
- **Hostile audit A** (01:24–01:54 PT). Theorems 1, 2 and Corollary 3 VALID. One line was missing in 6.2 (F2; supplied in the audit). F1 and F3–F7 concern credit and wording. The auditor also gave another proof of the decisive step 6.3.
- **Blind reconstruction A** (level 1, from the statements only; first complete version 01:38 PT, before any search; final 02:07 PT). All statements VALID, own proofs, no correction. New: case (ii), and all paths to infinity wind in the same way.
- **Third reading** (02:13–02:18 PT) by the recorder, who is the author of the hostile audit and opened the reconstruction after his own verdict was final. The reconstruction was read line by line, Theorem A in both cases included; no gap. Severo's Theorem 1.1 was compared with its source: covariance of class C⁸, (F(0),∇F(0)) non-degenerate, density bounded below near 0, ergodic; the condition on the sheet implies all four.

| Step | `constructor_A.md` | `blind_reconstruction_A.md` | `audit_hostile_A.md`, Section 5 |
|---|---|---|---|
| Comparison of two disjoint curves | separation in the half-plane (Lemma 5.1) | continuous angle of κ₂(v) − κ₁(u) (Lemma 1) | Lemma 5.1, sharper form |
| At most two boundary lines | K₃,₃ and minimal spanning forest | disjoint tripods, planar bipartite graphs | as in the first column (known: Alexander 1996) |
| No finite limits | configuration {c₊, c₋} of two pairs of directions | set Π of at most two directions, one for each end of the chain | nested intervals |
| Corollary 3 | stability under C¹ perturbations | stability in C⁰ on the double cover w ↦ w² | as in the first column |

The sheet contains a complete proof of Theorems 1 and 2, written by the recorder along the route of the reconstruction.

## What was checked twice and what once
| Statement | Hostile audit | Blind reconstruction | On the sheet |
|---|---|---|---|
| Theorems 1 and 2 under (i) | VALID (F2) | VALID, own proofs | Theorem A, with proof |
| Corollary 3 | VALID | VALID, own proof | yes |
| Case (ii), at most one unbounded component | not in the audit; checked in the third reading, VALID | proved | Theorem A (ii), with proof |
| Case (ii′), finitely many unbounded components | found in the third reading, complete proof | not covered; second reading pending (see the update below) | no |
| An isotropic, ergodic, sign-symmetric example with two unbounded domains (audit, Section 6) | proposed by the auditor | not covered | no |
| For the uncut sphere, Corollary 3 is equivalent to a positive answer to (a) for the random plane wave | VALID | not covered | one sentence |

*Update (22 December 2026, 23:18 PT):* case (ii′) has been checked since then. It is Remark 3.6 of `paper/nodal-domains-bounded`; both paper audits found the proof complete and correct. There is no separate blind reconstruction.

## Fixes
F1–F7 of the audit are listed as errata at the end of `constructor_A.md` and respected on the sheet. F1: Step 2 is credited to Alexander. F4: no claim "without decay" for isotropic fields.

## Known and new
- New as far as we can tell: the winding of unbounded nodal domains and nodal lines, the plane cut along a ray, sectors of angle larger than π, Corollary 3, and the statement for all half-planes at once and for components that do not meet the boundary.
- Known: half-planes and quarter-planes for components that meet the boundary, and slabs (Muirhead–Rivera–Vanneuville 2023, Section 4.2, symmetries of the square). At most two boundary lines (Alexander 1996); adjacent strips (Burton–Keane 1991). A common direction would be deterministic (Howard–Newman 2001; Chaika–Krishnan 2019). Half-planes for percolation on ℤ² with finitely many infinite clusters (Klausen–Kravitz 2026).
- Searches of 22 December 2026: arXiv, web, works citing the papers of 1991, 1996 and 2023, by both readers.

## Open
Part (a) for the random plane wave in the whole plane. The method uses only stationarity, ergodicity and symmetry; the uniform spanning tree and its dual show that this is not enough.

## Recorded
22 December 2026, 02:48 PT: sheet N093 (Theorem A), index entry `/tmp/coord/yaml/N093.yaml`, `/tmp/coord/log/N093.md`, `/tmp/coord/progress/N093.md`, `catalog/openness/C2_nodal.md`. Recorded together with `nodal-half-plane` (Theorem B).

## Credits added after the paper audits (22 December 2026, 04:33 PT)
Paper: `paper/nodal-domains-bounded` (final). Found in `AUDIT_paper_1.md` (m5) and `AUDIT_paper_2.md` (m7) of the paper; the sources were opened; the paper and the sheet N093 are corrected. No verdict changes.
- **Half-planes.** Corollary 1.3 of Klausen and Kravitz (arXiv:2602.12261): a translation-invariant, ergodic, self-dual bond percolation on ℤ² with finitely many infinite clusters has no infinite cluster in a half-plane. This is the lattice analogue of the half-plane part of case (ii).
- **Limits of the method.** Alexander's Example 1.1 (1996; minimal spanning tree of a Poisson process and its dual tree) is an earlier example of the same kind as the uniform spanning tree, and it is isotropic. For the uniform spanning tree the two parts are exchangeable if the boundary is taken half-way between the tree and its dual, not for a small neighbourhood of the tree.
- **State of two statements.** In the paper the case of finitely many unbounded components is Remark 3.6 and the equivalence for the sphere without a cut is Remark 4.1, both with complete proofs. Both paper auditors checked these proofs line by line: complete and correct.
