Curated by Paata Ivanisvili

# AUDIT — target `skeleton-sphere-pendant` (problem N069; follow-up of `sphere-skeletons` and of the planar target `skeleton-topology-2`; 21–22 December 2026, PT)

**Question.** Nazarov, Sodin and Volberg (2007), Question 12.6: "Describe all possible skeletons of the gradient flow on Ĉ of the potential V that are realized with positive probability." Here V(z) = Σ log|z−a_i| − (N/2)log(1+|z|²) for N independent uniform points a_1,…,a_N of the sphere; the vertices of the skeleton are the local maxima of V, its edges the boundary curves of the basins.

**Claims.**
1. (Theorem 1) For every nonconstant meromorphic ψ in the disc 𝔻 with ρ = |ψ′|²/(1+|ψ|²)² and ∫_𝔻ρ dA ≤ π/2 (spherical area of the image, with multiplicity, at most half of the sphere): |∫_𝔻(1/η+η̄)ρ dA| < 2∫_𝔻ρ dA.
2. (Theorems 2, 2′) On a simply connected domain of the sphere of area at most 2π the solution of Δ_SV = −k with zero normal derivative and one point sink at a prime end has no critical point. For caps of area larger than 3π this is false. (The constant 2π is best possible: see "The sharp constant" below.)
3. (Theorem 3) For N ≥ 2 and every Morse–Smale configuration every vertex of the skeleton has degree at least two, and each of the two domains bounded by the descending separatrices of a loop saddle contains a point of the configuration.
4. (Corollary 4) N = 3: every skeleton of a Morse–Smale configuration is the figure-eight, the theta graph or the digon with a loop; it has no isthmus.

## Files
| File | md5 | Time (PT) |
|---|---|---|
| `constructor_A.md` (audited version) | 6bef601cbe4a9daa7493ab7825fb6d67 | 21 Dec, 23:50 |
| `constructor_A.md` (with §13, errata) | 410dbf4a87a0da2ea6be6452e6940672 | 22 Dec, 01:18 |
| `blind_statements_A.md` | df4d8286223862ccc42595697151f1e8 | 21 Dec, 23:41 |
| `blind_reconstruction_A.md` | 24b093d9a27ba4d870fab521ddaa92b8 | 22 Dec, 01:04 |
| `audit_hostile_A.md` | b82557e5005749d4048f43a6cc60f7d5 | 22 Dec, 01:06 |

`code_A/`, `code_audit_A/`: evidence only.

## Verdicts: VERIFIED
| Claim | Hostile audit A | Blind reconstruction A (level 1) |
|---|---|---|
| 1 | VALID | VALID, other proof (an exact identity with sums of squares; equality excluded by compactness) |
| 2, Theorem 2 | VALID | VALID |
| 2, Theorem 2′ | VALID | VALID, other comparison argument (Herglotz' theorem in place of Koebe's growth bound) |
| 2, caps | VALID | VALID |
| 3 | VALID | VALID, other topological argument |
| 4 | VALID | VALID; the list of six maps was derived again |
| Text for the sheet, list of open questions | VALID WITH FIXES (F1–F5) | – |

- **Hostile audit A** (22 December, 00:05–01:06 PT): every proof checked line by line, the algebra also by computer; no gap. The area hypothesis is used at one place only (λ ≤ ½ in Lemma 2) and equality is allowed. In the application the boundary is smooth at the saddle and has one corner, at the sink, with an angle in (0,2π).
- **Blind reconstruction A** (level 1, from the statements alone; proofs complete 00:32 PT, final 01:04 PT): all claims VALID with own complete proofs, no correction to a statement.
- *Third reading.* The recorder is the hostile auditor. He opened the blind reconstruction after his own report was final and read it completely, with a new computation of Lemma 1.2, (1.1), (2.3) and §3.3–3.4: no error found. The numerical example in its §7 (a domain of area 2.964π for which the inequality fails) was recomputed with another program: the same values.

**Disclosure of the blind reader.** A web search made after his proofs were on file showed the abstract and an excerpt of the paper of Holden, Peres and Zhai. No file of the project was seen.

## Fixes
All applied: in `constructor_A.md`, §13, and on the sheet. F1 (for N ≥ 4 it is open whether almost every configuration is Morse–Smale), F2 (isthmuses for N ≥ 4 are not to be listed as open, see "Additions"), F3 (credits: planar version, preprint on Neumann eigenfunctions), F4 (two words in the short proof), F5 ("almost surely" for N = 3).

## Additions made during the checks (on the sheet since 22 December, 03:34 PT)
`audit_hostile_A.md`, Section 5. Complete proofs. Second reading: `second_check_S.md` (22 December, 02:00–03:29 PT, md5 e82cc7e1873eecfeafaa59fa0b945822): **S1, S2, S3 VALID**, no correction. For S3 one sentence is added there (Section 4, item 2): the union of the closures of the ascending separatrices is connected and meets the loop only in the saddle, and there are local maxima on both sides; so the edge is an isthmus also if the configuration is not Morse–Smale. The recorder checked this argument: correct.
| Statement | Numerical evidence |
|---|---|
| S1. Claim 3 holds for every configuration with nondegenerate critical points, hence almost surely for every N ≥ 2 | 96 000 configurations, N = 3,…,12: no vertex of degree 0 or 1 |
| S2. For every N ≥ 4 a vertex of degree exactly two occurs with positive probability | explicit family, N = 4,…,12; independently the blind reader found an example with N = 6 |
| S3. For every N ≥ 13 isthmuses occur with positive probability | explicit configurations, N = 13,…,40 |

The extension "loop saddles for N = 12" (`second_check_S.md`, Section 5) has one author and, since 22 December, 04:11 PT, one second reader (`paper/sphere-skeletons/SECOND_CHECK_optional.md`, part B: VALID, every step and the exact certificate repeated); it is neither on the sheet nor in the paper. Morse–Smale configurations with a vertex of degree two (every N ≥ 4) and with an isthmus (all large N): `targets/skeleton-sphere-general/AUDIT.md`.

## The sharp constant (22 December 2026; on the sheet and in the paper)
**The constant 2π in claim 2 is best possible:** for every ε > 0 there are a simply connected domain D ⊂ S² with 2π < Area(D) < 2π+ε and a boundary point for which the solution has a critical point in D. Hence π/2 in claim 1 is best possible as well, also for injective ψ. For spherical caps the conclusion of claim 2 holds exactly up to the area 3π.
| Check | File | Result |
|---|---|---|
| First proof (a sector of angle slightly larger than π with a shifted vertex) | `paper/sphere-skeletons/AUDIT_paper_1_v3.md`, Section 4 (paper auditor 1) | complete proof; also the statement on caps |
| Second check, with an independent second proof written before the first one was opened (a deformed hemisphere with a corner) | `paper/sphere-skeletons/SECOND_CHECK_sharp_area.md` | **VALID**, every step; one reason added to the text |
| Third reading | the writer of the paper | correct; own quadrature for two sectors |

Printed: `paper/sphere-skeletons`, version 3 (final), Theorem 1.12(c),(d). This settles the last item under "Open".

## Known and new
Known: the partition into basins of equal area and the order N/log N of the expected number of vertices (Holden–Peres–Zhai 2021); structure theorem, six candidate maps for N = 3, exclusion of the dumbbell, almost sure Morse–Smale for N = 3 (this project, `paper/sphere-skeletons`); the planar version of claims 2 and 3 (this project, problem N068), which has no condition on the area; asymptotics of the Neumann function with a boundary pole on the sphere with a small cap removed (Singer–Schuss–Holcman 2006); no interior critical points for first Neumann eigenfunctions on simply connected domains in a hemisphere under a condition on the eigenvalue (Deng, Jiang, Yang, Zou, arXiv:2611.38451, preprint of November 2026, automated assistance disclosed by the authors), a different problem.
New as far as we can tell (searches of 21–22 December 2026 by the auditor and the blind reader): claims 1–4.
*Why claim 3 is not trivial:* a vertex of degree one is compatible with plane topology and with all counts of areas and fluxes; claim 2 fails for large domains, for two sinks and for domains with a hole.

## Status word
**Partial** (literature status unchanged, STILL OPEN). The question asks for all skeletons, for every N. For N = 3 one map is left open here; for N ≥ 4 there is a necessary condition only.

## Open
- ~~N = 3: does the digon with a loop occur?~~ Settled: no (`targets/skeleton-sphere-three/AUDIT.md`).
- N ≥ 4: is almost every configuration Morse–Smale (or: do saddle connections not persist on open sets)? Which maps occur?
- ~~The exact bound for the area in claims 1 and 2.~~ Settled: 2π for simply connected domains, 3π for caps; see "The sharp constant".

Recorded on the sheet N069 on 22 December 2026, 01:21 PT.

## Outdated sentences in earlier papers (not changed)
*Since 22 December 2026, 04:11 PT, version 3 of the paper is final (44 pp., `main.tex` md5 4bad7168942ba66543cf07d4c0db91fb); it contains claims 1–4, S1–S3 and the sharp constant. The following list concerns version 2.1.*
`paper/sphere-skeletons/main.tex` (md5 1b3e96fe8ac357b976d45b2a1213bb2e; version 2.1, final): table with line numbers in `audit_hostile_A.md`, Section 9. In short: only map (3) of the six maps remains to be excluded (lines 213, 234, 236, 240, 252, 1030, 1072, 1165); the case x_1 = x_2 of Lemma "T0" never occurs, so on the wall Π_60 the type is theta (lines 1013, 1022–1026, 1101, 1113, 1118, 1121); Theorem 1.4(e) speaks about vertices that do not exist (lines 118–122, 127, 493). The remarks there on lines 1148 and 1173–1177 concern S2 and S3 and wait for the second reading.
