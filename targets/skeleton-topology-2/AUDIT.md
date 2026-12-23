Curated by Paata Ivanisvili

# AUDIT — target `skeleton-topology-2` (problem N068; follow-up of `skeleton-topology`; 21–22 December 2026, PT)

**Question.** Nazarov, Sodin and Volberg (2007), Question 12.5: "Are there any non-trivial topological restrictions on finite parts of the skeleton that hold almost surely?" The skeleton K is the plane graph formed by the local maxima of U = log|f| − ½|z|² and the boundary curves of the basins of the gradient flow, f the Gaussian entire function.

**Claims.**
1. (Theorem 1, 1′.) On every simply connected plane domain of finite area the solution of ΔV = −2 with zero normal derivative and one point sink at a prime end has no critical point.
2. (Theorem 2.) Almost surely every vertex of K has degree at least two, and the bulb of every loop saddle contains a zero of f. **Question 12.5: yes**, in the reading below.
3. (Theorem 3.) The edge of a loop saddle is an isthmus of K; for every n ≥ n₀, with positive probability, there is a bulb with exactly n zeros; almost surely K has infinitely many isthmuses.
4. (Theorem 4.) With positive probability K has a vertex of degree exactly two; almost surely infinitely many.

On the sheet: Theorem A = Theorem 1 with the sharper form of both checks; Theorem B = Theorem 2; Theorem C = Theorems 3 and 4.

**Reading.** A finite part is a finite set of basins with the graph formed by their boundaries, basins marked, up to orientation-preserving homeomorphisms (patch; `paper/skeleton-topology`, Question 1.3). The source does not define "finite part"; reasons for this reading: `audit_hostile_A.md`, §3 (the survey of 2010 speaks of "the topology of our random partition", and the finite counterpart, Question 12.6, asks for complete skeletons). The blind reader arrived independently at an equivalent reading (a finite plane graph together with the information which vertices are shown with all their edges; §7 of his report). The former "Precise restatement" of the sheet used finite subgraphs without marked faces; it was the project's own text and has been replaced. It is kept on the sheet as a second, weaker question. Theorem 2 excludes nothing there, and this target does not settle it.

## Files
| File | md5 | Time (PT) |
|---|---|---|
| `constructor_A.md` (audited version) | 2edb8324ee63c6ec35be81d88c0f107d | 21 Dec, 21:37 |
| `constructor_A.md` (with §14, errata) | 62598a9171a91e8aebcc757efc83ccaa | 22 Dec, 00:17 |
| `constructor_A2.md` (sources, reading of the question, second example for Theorem 4) | 4e0a785bd746db824cff2a4cd15385fc | 21 Dec, 21:59 |
| `blind_statements_A.md` | 64b9a6a7eff0e286bd73fbbbe61ee6ab | 21 Dec, 21:16 |
| `blind_reconstruction_A.md` | 92d5f964661754bacca014c898b9fc6f | 21 Dec, 23:06 (dated 23:10) |
| `audit_hostile_A.md` | 182c15302417ff829758e6bcb8c165bd | 21 Dec, 23:58 (dated 22 Dec, 00:01) |
| `check_additions_B.md` | 2ecc0a9aa02cf05d545d967e3208d0e2 | 21 Dec, 23:40 (dated 23:45) |

`code_audit_A/`, `code_blind_A/`, `code_check_B/`: evidence, except where §6.3 of the audit says "verified" (exact arithmetic).

## Verdicts: VERIFIED
| Claim | Hostile audit A | Blind reconstruction A (level 1) |
|---|---|---|
| Theorem 1 | VALID | VALID, other proof |
| Theorem 1′ | VALID | VALID, other proof (C¹ boundary is enough) |
| Theorem 2 | VALID | VALID |
| Theorem 3 | VALID | VALID, other polynomial |
| Theorem 4 | VALID | VALID, other function |
| "Question 12.5: yes" | VALID WITH FIXES (F1: the reading must be stated) | – |
| Conjecture 1.10, second half, of `paper/skeleton-topology` is false | VALID | follows from Theorem 3 |

- **Hostile audit A** (21 December, 21:45–23:58 PT): every proof checked line by line, Theorems 3 and 4 also on explicit examples with own programs. No gap. Finite-volume computations on 62 pairs (domain, sink) and 3000 random polyominoes: no interior critical point; with two sinks, or with a hole in the domain, there are some. Simulation of 1000 samples (300 209 saddles, 36 669 maxima): no vertex of degree 0 or 1.
- **Blind reconstruction A** (level 1, from the statements alone; verdict table on file 22:01 PT, final 23:10 PT): all claims VALID with own complete proofs, no statement to be corrected.
- *Third reading.* The recorder is the hostile auditor. He opened the blind reconstruction and check B after his own report was final and read them completely: no error found.

**Disclosure of the blind reader (concerns Theorem 4).** At 22:11 PT a web search for literature returned, without being asked for it, an excerpt of a public copy of the project's progress log. It contained one-line summaries of earlier partial results on N068 and one explicit example of a maximum of degree two, which is his example of §6 turned by 90°. He did not open the full text. His verdict table and the identity for Theorem 1 were on file at 22:01 PT, his two explicit examples at 22:06 PT (checksums in his report). He leaves it to the reader whether the run still counts as blind for Theorem 4. Ruling of the recorder: it does, because his proof was fixed before; moreover Theorem 4 follows in a second way from an earlier theorem (`paper/gef-basins`, Theorem B(i), with Theorem 2; audit §5.4). His appendix has an independent proof that no trajectory joins two saddles.

**The two proofs of Theorem 1.** Both start from the coefficients of the conformal map. Constructor: 2∂_zV(z₀)Φ′(0) = Σ(2n+1)φ_{n+1}φ̄_n − 2s̄₀Σn|φ_n|² ≠ 0 by Cauchy–Schwarz and the parallelogram identity. Blind reader and auditor, independently: the derivative of V towards the sink is −Σ_{m≥1}(m−½)|b_m−b_{m−1}|², b_n = s₀ⁿφ_n, b₀ = 0. This is the proof on the sheet. It gives more: V decreases strictly along every hyperbolic geodesic that ends at the sink, and |∇V| ≥ ½·(conformal radius) ≥ ½·(distance to the boundary).

## Fixes
All applied in `constructor_A.md`, §14, and on the sheet: F1 (reading), F2 (credit for degree two: `targets/gef-basins/killer.md` §1.2, `computation.md` §6.4, `paper/gef-basins` Theorem B(i)), F3 (a false side remark, used nowhere), F4 (scaling in the formula for the isthmus), F5 (one radius in Lemma 5), F6 (a "natural conjecture" is a question), F7 (the absence of saddle connections is asserted in passing in §12.3 of the source; "leading non-constant term"; literature).

## Additions made during the checks
| Statement | Proof | Second reader |
|---|---|---|
| Theorem U: every finite plane multigraph is, up to homeomorphism, a finite subgraph of K with positive probability | proposed in `audit_hostile_A.md`, §7 | `check_additions_B.md`: no error found in the six steps. *Update, 22 December, 01:14 PT:* the same statement, with at least M zeros in every bounded face, passed hostile audit and blind reconstruction in the target `skeleton-configurations` and is Theorem D on the sheet; the proof in §7 is a further, different proof |
| A zero in a bulb must lie at hyperbolic distance > log(1+√2) from the geodesic between the saddle and the zero on the boundary (for at least one zero of the bulb) | audit §5.3 | VALID |
| Explicit bulbs with exactly two and with exactly four zeros | audit §6.3 | VALID, recomputed in interval arithmetic |
| An explicit bulb with exactly **one** zero, so Theorem 2(a) is sharp | audit §6.3, `code_audit_A/one_zero_check.py`, `bulb1.txt` | checked since then: Remark 5.8 of `paper/skeleton-topology` has a complete computer-assisted proof, and both auditors of version 3 read it line by line and confirmed it with programs of their own (`AUDIT_paper_1_v3.md`, `AUDIT_paper_2_v3.md`). Not on the sheet |

Optional clarifications from check B, for a later text: (C1) F constant outside a large disc; (C2) order of choice ε, ς, η; (C3) the closed strip in Step 3(i) includes the caps between the chord and the circle; (C4) D²q_η = O(η²) in D(v,ρ/2) gives the concavity; (C5) isolated vertices; (C6) in §5.3 read "uniqueness as in the proof of Theorem 1′"; (C7) in the symmetric case the symmetry of the bulb alone is enough.

## What is known and what is new
Known: the partition into basins (Nazarov–Sodin–Volberg 2007); no saddle connections (this project, `paper/gef-basins`, Theorem 3.1); maxima of degree two between the two saddles of a double edge (this project, see F2); the problem of Theorem 1 as the Neumann Green's function with pole on the boundary, with an exact formula in terms of the conformal map (Grebenkov 2016) and asymptotics (narrow escape problem); absence of critical points for the first Neumann eigenfunctions (preprints of 2026, much heavier method; automated assistance disclosed by the authors). A deposit of 9 December 2026 on Question 12.3 (DOI 10.5281/zenodo.25026503, since removed by the repository) uses, by its abstract, (w²−A)exp(w⁴/4) for two saddles that join the same two zeros; this is the mechanism of Theorem 4. It does not speak of vertices of degree two or of Question 12.5.
Formally the absence of critical points in Theorem 1 is a limit case of the theorem on first Neumann eigenfunctions: join the domain at the sink to a very large room by a very thin channel (blind reconstruction, §7). It is stated nowhere as far as we can tell; the proof here is elementary and gives a quantitative form. A paper has to say this.
New as far as we can tell (searches of 21 December 2026 by the constructor, the auditor and the blind reader; titles of all 71 works that cite the source): Theorem 1 in every form, Theorem 2, the isthmuses in Theorem 3; for Theorem 4 the first complete analytic proof.

*Why the restriction is not trivial:* admissible configurations with a vertex of degree one exist, and Theorem 1 fails for two sinks, for general positive densities in place of the constant 2, and for large domains on the sphere; so it is not a consequence of plane topology or of a count of areas and fluxes.

## Status word
Solved (answer: yes), with the reading in the same line. Literature status unchanged (STILL OPEN).

## What stays open
- A complete description of the patches that occur; in particular, whether every admissible configuration without a vertex of degree one occurs. This contains the first half of Conjecture 1.10 of `paper/skeleton-topology`.
- The weaker version of the question (finite subgraphs without marked faces) is not settled by this target. *Update, 22 December, 01:14 PT:* settled by the target `skeleton-configurations` (there is no restriction).
- ~~A second reading of the example with exactly one zero.~~ Done, see the table of additions.
- The sphere (N069): Theorem 1 fails there for large domains; see the target `skeleton-sphere-pendant`.

## Outdated sentences in earlier papers (not changed)
- `paper/skeleton-topology/main.tex` (md5 dfc8bf41a9472a4df3626cd78c689622): table with line numbers and replacements in `audit_hostile_A.md`, §10. Wrong now: lines 55, 79, 147, 220 (second half of Conjecture 1.10), 233, 1074. Outdated, answered or without object: lines 77, 107, 150–166, 206, 217, 223, 236, 692, 742–746, 749–807, 1062, 1077, 1079, 1080.
- `paper/gef-basins/main.tex`: lines 155, 877–881, 892, 910.
- `problems/N065-…/problem.tex`: lines 125–126 (loop saddles "remain open").

Recorded on the sheet N068 (solved, for finite sets of basins) on 22 December 2026, 00:17 PT.
