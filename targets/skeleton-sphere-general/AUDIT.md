Curated by Paata Ivanisvili

# AUDIT — target `skeleton-sphere-general` (problem N069, every N; follow-up of `sphere-skeletons`, `skeleton-sphere-pendant`, `skeleton-sphere-three`; 22 December 2026, PT)

**Question.** Nazarov, Sodin and Volberg (2007), Question 12.6: "Describe all possible skeletons of the gradient flow on Ĉ of the potential V that are realized with positive probability." V(z) = Σ log|z−a_i| − (N/2)log(1+|z|²) for N independent uniform points of the sphere. T_N is the set of the skeletons of Morse–Smale (MS) configurations of N points; each of them is realized with positive probability.

**Claims.**
1. (Theorem 1) Points of a weighted MS configuration can be replaced by clusters with prescribed plane trees.
2. (Theorem 2) The one-vertex maps in T_N are exactly the duals of the plane trees with N vertices.
3. (Theorem 3) A family of maps with two vertices.
4. (Theorem 4) For every N ≥ 4: a map in T_N with a vertex of degree two whose zero graph has a double edge. So the zero graph is always simple iff N ≤ 3 (Question 10.3 of version 2.1 of `paper/sphere-skeletons`).
5. (Theorem 5) Loop saddles on open sets of configurations: (a) odd N ≥ 13, (b) all large N.
6. (Theorem 6) Every finite plane multigraph occurs as a part, on open sets of configurations, for all large N.
7. (Conclusion) The known necessary conditions (N faces, at most 2N−4 vertices, all degrees at least two) are not sufficient, even for maps without isthmus (N = 3).

Added during the checks (Section 4 below): 5 holds for every N ≥ 13, and for all large N the claims 5 and 6 hold for MS configurations; so for all large N some maps in T_N have an isthmus, and every finite plane multigraph is a subgraph of some map in T_N.

## 1. Files
| File | md5 | Time (PT) |
|---|---|---|
| `constructor_A.md` (audited version) | 28ba8b93590145c048b225b4c5ef2ce2 | 22 Dec, 02:21 |
| `constructor_A.md` (with §17, errata) | 0678fd5611b2f29c63e9d62ce38165ad | 22 Dec, 03:39 |
| `blind_statements_A.md` | 42db7c7ec6da0e1d3b58cf04301b6bfb | 22 Dec, 01:53 |
| `blind_reconstruction_A.md` | 9246a39cd7cd1f3cf59a89f2a22e9f74 (state of 03:06 PT, before Section 13 was added: 249072efc72176b5040d4bc968505885) | 22 Dec, 03:17 |
| `audit_hostile_A.md` | 50de0a2d240be0bb1e57555a0f9b0ae7; with the addendum (Section 10, a numerical correction) 82de871468d7bd06c9ee03f169fcad47 | 22 Dec, 03:23; addendum 03:39 |
| `second_check_cacti.md` (check of Section 12 of the blind reconstruction) | ab5d0aeaf0ac32861bae179c58a43455 | 22 Dec, 03:43 |
| `blind_statements_B.md` (statements of that section, for a blind reconstruction) | c9b5c5f84774df638c4fc6b2cd5d6cc9 (first version, 03:43 PT: a54ff4aa179853b6044279bc74520433; there the condition on ε in Claim 2 was too weak) | 22 Dec, 04:06 |

`code_A/`, `code_audit_A/`, `code_blind_A/`: floating point, evidence only.

## 2. Verdicts: VERIFIED
| Claim | Hostile audit A | Blind reconstruction A (level 1) |
|---|---|---|
| 1 | VALID | VALID; same idea; the rule for attaching the edges is to be added to the statement |
| 2 | VALID | VALID, same proof |
| 3 | VALID | VALID, same base, simpler matching of the angles |
| 4 | VALID | VALID, **different proof** (three weighted points, M = 2 for every N) |
| 5(a) | VALID | VALID, same extremal problem in other coordinates |
| 5(b) | VALID, given the planar input (P1) | VALID with N_0 = 13, **different proof without (P1)** |
| 6 | VALID, given the planar input (P2) | VALID, given (P2) |
| 7 | VALID for N = 3; result box VALID WITH FIXES (F1–F6, wording) | VALID |

(P1), (P2) are verified targets: `skeleton-topology-2` (Theorem 3(b)) and `skeleton-configurations` (Theorem 3).

- **Hostile audit A** (02:30–03:23 PT): every step derived again, no gap. Own programs: one explicit configuration of four points for claim 4 (two independent programs), clusters for N up to 13, 195 random trees, 2.7 million configurations for N = 4 (see E9), enumeration of the candidates for N = 3, 4.
- **Blind reconstruction A** (from the statements alone; proofs of the claims complete at 03:06 PT, Section 13 added at 03:17 PT): all claims VALID with own complete proofs.
- *Third reading.* The recorder is the hostile auditor. He opened the blind reconstruction after his own report was final (03:23 PT) and read it completely. Recomputed: Lemmas 1–5 with (1.1); Proposition 6; 4.1 (second derivatives, reflection, angle); Section 5 (the expansion (5.1), f_θ and f_θθ, the wedge, Q(i) = 4i and the directions π/6, 5π/6, the area 4ψ); 6.1–6.3 (the numbers (k+1)² and (k+1)(k+2), the norm of the Jacobi polynomials, the signs in Step 2); Sections 7, 8 and 13. No error found. One line to add in Proposition 11: in the ring S ε ≤ |x−b| ≤ r_0 the gradient differs from ∇U(b) by less than |∇U(b)|/2, so there is no further critical point near b.

*Disclosure.* Neither reader opened a file of the other before his own report was final. The auditor was told at 03:13 PT, in the task for this record, that the blind reconstruction confirms all theorems, with the remarks (a) and (b) of Section 3; his verdicts were on file before. The blind reader saw at 03:17 PT the names of the other files of this folder, not their contents.

## 3. Comparison of the two reports
(a) *Theorem 1, rule for attaching the edges.* Both proofs give the same rule; it was missing in the statement. Added (E1) and stated on the sheet.
(b) *Theorem 5(b).* The blind reconstruction proves N_0 = 13 without (P1): for even N a point of weight two on the invariant circle, Jacobi polynomials, a translation that breaks the symmetry, and a splitting of that point. Another proof for even N (an additional point at the centre of one side) is supplement S3 of `skeleton-sphere-pendant/audit_hostile_A.md`; the auditor derived it again. So "every N ≥ 13" has two different proofs.
(c) *Isthmuses in T_N.* The constructor's sentence "'no isthmus' is not necessary for large N" is not proved in his file (F1). Both checkers found, independently of each other, a proof for all sufficiently large N, see Section 4. So the statement is true and is on the sheet in this form.

## 4. Additions made during the checks
| Statement | Proofs | Status | On the sheet |
|---|---|---|---|
| For all sufficiently large N there is an MS configuration of N points with a loop saddle; so T_N contains a map with an isthmus | `audit_hostile_A.md`, Section 7, S1(a); `blind_reconstruction_A.md`, Theorem 13 | **two complete proofs, found independently** (S1 was on file at 03:23 PT, before the auditor opened the blind reconstruction; Theorem 13 at 03:17 PT, when the only audit file was the preliminary note of 02:43 PT, which does not mention such a proof). Both add points of small weight and use the jump of a double layer potential; they differ in the last step (integer weights, respectively moving the added point). The recorder checked Theorem 13 line by line: VALID | yes, (5) |
| For every finite plane multigraph Γ, every m and all large N, some K ∈ T_N contains Γ as a subgraph, with at least m points in every face of Γ | S1(b); Theorem 14 | the same | yes, (6) |
| Loop saddles on open sets for every N ≥ 13; the edge through such a saddle is an isthmus of the skeleton (union of the boundaries of the basins) also if the configuration is not Morse–Smale | Section 3(b); for the isthmus `skeleton-sphere-pendant/second_check_S.md`, Section 4, item 2 | two different proofs, both checked; S3 has in addition the second check `second_check_S.md`: VALID; the argument for the isthmus was checked by the recorder | yes, (5) |
| Points can be replaced by plane cacti with empty cycles; every cycle gives a new maximum. So every such cactus is a zero graph (`blind_reconstruction_A.md`, Theorem 7, Corollary 8) | one proof | hostile check by the recorder (`second_check_cacti.md`): Theorem 7 VALID WITH FIXES (C1–C3, text only), Corollary 8 VALID. One author, one auditor; a blind reconstruction is missing (`blind_statements_B.md`) | no |

## 5. Fixes
F1–F6 of the audit and the remarks of the blind reconstruction are applied in `constructor_A.md`, §17 (E1–E8), and respected on the sheet. No proof changes. E9 corrects the numerical table for N = 4: 12 types are confirmed, not 14 (two rare types were artefacts, caused by the order of two edges that arrive at a point at almost the same angle).

## 6. Known and new
*Known:* every plane tree is the graph of the Newton flow of a polynomial (Marin 1987; Shub, Tischler and Williams 1988; see also A'Campo 2022 and, for multiple zeros and critical points, Zach, Mat. Contemp. 53 (2023), Theorem 3.5); graphs of rational Newton flows (Jongen, Jonker and Twilt 1991) and of rational vector fields (Fiedler 2025, Theorem 2.3); for points on the sphere the expected number of maxima (Holden, Peres and Zhai 2021), the skeleton for N ≤ 2 and for equally spaced points on a great circle (Tyurin).
*New as far as we can tell* (searches by the auditor and, after his proofs, by the blind reader, 22 December 2026): claims 1–7 and the additions; in claim 2 the realization of trees by polynomials is known.

## 7. Status word
**Partial** (literature status unchanged, STILL OPEN). What is open: for N ≥ 4 the list of all skeletons is not known, and it is not known whether almost every configuration is MS.

## 8. Open
The set T_N for N ≥ 4 (for N = 4, mirror images not distinguished: 115 candidates, 12 seen numerically; proved: path, star, 4-cycle, K_4 and at least one map with a double edge); genericity of MS for N ≥ 4; the smallest N for an isthmus in T_N or a loop saddle (none for N ≤ 3; loop saddles exist for N ≥ 13; numerically MS configurations with a loop exist for N = 13 to 18); for which N there are MS configurations with 2N−4 maxima.

## 9. Outdated sentences in papers (not changed)
(Added on 22 December 2026, 20:50 PT: history. Version 3 of `paper/sphere-skeletons` is final. Question 10.3 of version 2.1 is replaced there by Theorem 1.13(a), Remark 9.1 and the text after Question 13.1, and no sentence of the paper contradicts the results of this target; the results of this target that are not in the paper are listed in Section 3 of its `STATUS.md`.)
- `paper/sphere-skeletons`, version 2.1 (md5 1b3e96fe8ac357b976d45b2a1213bb2e): Question 10.3 is answered (claim 4).
- `paper/sphere-skeletons/main.tex`, draft of version 3 (md5 10a062aca26d7f8357bb91f1690e4d29), section on open questions: after the question "Which maps belong to T_N for N ≥ 4?" the last sentence ("so if almost every configuration is Morse–Smale, then G_A is not always simple") can be replaced by the unconditional statement; Theorem 1.13(a) holds with "Morse–Smale"; after the question on loop saddles one can add that T_N contains maps with isthmuses for all large N; "In random samples only maps occurred whose dual is simple" stays true.
- `paper/skeleton-topology/main.tex`, open problem (4), "For general N no description of all skeletons is known": still true.

The sheet also has the supplements S1–S3 of `skeleton-sphere-pendant` (second check VALID, 03:29 PT): almost surely, for every N, every local maximum has degree at least two; an explicit polynomial example with a vertex of degree two; loop saddles for every N ≥ 13.

Recorded on the sheet N069 on 22 December 2026, 03:31 PT; S1–S3 added 03:34 PT.
