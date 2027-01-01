Curated by Paata Ivanisvili

# AUDIT — target `skeleton-configurations` (problem N068, finite subgraphs of the skeleton; 21–22 December 2026, PT)

**Question.** Nazarov, Sodin and Volberg (2007), Question 12.5: "Are there any non-trivial topological restrictions on finite parts of the skeleton that hold almost surely?" The source does not define "finite part". This target treats the weaker version: a finite part is a **finite subgraph** (some local maxima and some of the edges between them) with its embedding in the plane, *without* the information which faces are basins or which vertices are shown with all their edges.

**Claims.**
1. (Theorem 3, deterministic.) For every finite plane multigraph Γ and every M there are an entire function g and R, η > 0 such that for every entire f with sup_{|z|≤R}|f−g| < η the potential log|f| − ½|z|² has in D(0,R) maxima and saddles whose ascending separatrices form a graph equivalent to Γ, with at least M zeros of f in every bounded face.
2. (Theorem 1.) With positive probability the skeleton has a finite subgraph equivalent to Γ with at least M zeros in every bounded face.
3. (Corollary 2.) Almost surely this holds for all Γ and all M, with infinitely many pairwise disjoint subgraphs.

On the sheet N068: Theorem D = Theorem 1 with Corollary 2.

**What is answered, and what is not** (`audit_hostile_A.md`, Section 2).

| A finite part records | Known |
|---|---|
| some vertices and some edges between them | **this target:** every finite plane multigraph occurs; no restriction; complete answer |
| some vertices and all edges between them (induced subgraph) | open; the subgraphs of Theorem 1 need not be induced |
| for certain vertices, that all their edges are shown | restriction: degree at least two (`skeleton-topology-2`, Theorem 2); the rest is open |
| a finite set of basins, marked (patch; the problem on the sheet) | restriction: no vertex of degree one (same theorem); which patches occur is open |

The first and the last answer are opposite and do not contradict each other: a vertex of degree zero or one of a subgraph of Theorem 1 has further edges in the skeleton.

## Files
| File | md5 | Time (PT) |
|---|---|---|
| `constructor_A.md` (audited version) | 3ee905906b6a3f2d53afc24db78e0235 | 21 Dec, 23:46 |
| `constructor_A.md` (with §15, errata) | 5c8e9b16431bf6731cf4dd942e459446 | 22 Dec, 01:10 |
| `constructor_A2.md` (remarks on §10; no change of a claim) | 384f78e64e179172de7b1cad6f87306b | 22 Dec, 00:15 |
| `blind_statements_A.md` | 8b0df822951938890fdfc7e42e1e8bb9 | 21 Dec, 23:41 |
| `audit_hostile_A.md` | e4d5a49b4ecffe2a4ce78dba014e59d3 | 22 Dec, 00:51 |
| `blind_reconstruction_A.md` | 06e50d264f642d3370acb4054b30b8f7 | 22 Dec, 00:40 |
| `PAPER_SNIPPET.md` (for `paper/skeleton-topology`) | d66662d63bad98a083f5a7482118173d | 22 Dec, 01:19 |

`code_A/`, `code_audit_A/`: floating point, evidence only; no proof uses them.

## Verdicts: VERIFIED
| Claim | Hostile audit A | Blind reconstruction A (level 1) |
|---|---|---|
| Theorem 3 | VALID WITH FIXES (one definition, F1) | VALID, other proof |
| Theorem 1 | VALID | VALID, other proof |
| Corollary 2 | VALID | VALID |
| "No restriction for finite subgraphs with their embedding" | VALID, complete answer in this reading | the same |

- **Hostile audit A** (22 December, 00:13–00:51 PT): every step checked line by line. The construction was also carried out numerically for one graph with a triple edge, loops and nested components (about 250 000 and 125 000 zeros): all 12 ascending branches end at the right maxima.
- **Blind reconstruction A** (final 00:40 PT; proofs saved at 00:38 PT, before any literature was opened): all claims VALID with own complete proofs. One simplification of the wording: the parameter N in the blind form of Theorem 3 can be deleted. No general web search was made by the blind reader, because a public copy of this project might appear in it; nothing affects the blindness.
- **Third reading** (22 December, 01:00–01:10 PT). The recorder is the hostile auditor. He opened the blind reconstruction only after his own report was final and read it line by line: no error found. The formulas (3.5) and (3.6) were also checked by finite differences. Two remarks, no correction needed: (1) Section 11 uses that the whole graph, not only its vertices and saddles, lies in D(0,R); this holds by construction in both proofs. (2) The scales are extremely small (ρ = e^{−Λ}r_3 with a very large Λ), so the proof gives no reasonable bound for the probability.

## Fixes
All required fixes of the audit are applied in `constructor_A.md`, §15, and respected on the sheet: F1 (the cuts C_v must be restricted to D(v,2r)), F2 (which question is answered; `skeleton-topology-2` is verified), F3 ("at least M zeros"), F4 (not induced), F5 (literature), F6 (remarks on marked faces are heuristic), F7 (order of the choices in §8). The sheet text proposed in §14 of `constructor_A.md` was not used.

## Three proofs
| | `constructor_A.md` | `blind_reconstruction_A.md` | `skeleton-topology-2/audit_hostile_A.md`, §7 |
|---|---|---|---|
| zeros near Γ | none in a tube of width comparable to δ | everywhere except in small discs around the vertices and the saddles | none in a neighbourhood of Γ |
| main tool | maximum of two explicit potentials, corrected by O(δ^{3/2}) | at a point where the averaged potential has non-zero gradient, every critical point is a saddle very close to a zero | sweeping the zeros out of the neighbourhood |
| vertices | conformal model Re(1+ξ^d)^{2/d} | the only maximum in a closed disc P_v | radial maximum |
| separatrices | follow the edges of Γ closely | enter P_v and cannot leave it | follow the edges of Γ closely |
| read by | hostile auditor | recorder | a second reader (`check_additions_B.md`) |

The proof on the sheet is an outline (one page) of the one in the blind reconstruction: it needs no explicit formulas near the vertices, no correction term, and it does not have to follow the separatrices up to the maxima. The first proof is mentioned there in a remark.

## What is known and what is new
Known: approximation of a prescribed local pattern with positive probability (the standard method for nodal sets of random functions). For the flow of log|h| with a rational function h, without the quadratic term, H. Th. Jongen, P. Jonker and F. Twilt (J. Combin. Theory Ser. B 51 (1991), 256–270, Theorems A and B) determined the graphs that occur when every bounded face is a basin; in that setting loops never occur. For holomorphic sections of high powers of a positive line bundle, D. Auroux, D. Gayet and J.-P. Mohsen (Math. Ann. 321 (2001), 739–754, Proposition 2) forced the skeleton to come close to a given isotropic submanifold. Both are now on the sheet.
New as far as we can tell: Theorems 1 and 3 and Corollary 2. Searches of 22 December 2026: arXiv (auditor and blind reader), web (auditor), Zenodo (recorder, 21 queries; for the deposit of 9 December on Question 12.3, since removed, see the audit record of `skeleton-topology-2`), titles of the citing works (blind reader 62 titles; all 71 titles in the search for `skeleton-topology-2`).

## What stays open
- Which patches (finite sets of basins) occur; this is the problem on the sheet.
- Induced subgraphs: neither a restriction nor a proof that there is none.
- The three proofs do not help with either of these: in all of them the chosen vertices have a very large degree in the skeleton, and the bounded faces contain many zeros.

## Status word
N068 stays "solved" (answer yes, for finite sets of basins). The weaker version is completely answered as well (no restriction). Literature status unchanged (STILL OPEN).

## Outdated sentences elsewhere
- `targets/skeleton-topology-2/AUDIT.md`: row "Theorem U" and "What stays open" (updated on 22 December).
- `paper/skeleton-topology`: version 2 called this question open. The draft of version 3 (01:16 PT) already contains the theorem, with a full form of the third proof; that form still needs the paper audits. See `PAPER_SNIPPET.md`. The paper was not changed here. *(Added on 31 December 2026: both paper audits of version 3 found this proof complete and correct (Theorem 1.13). The paper is final since 22 December 2026, 02:45 PT.)*

Recorded on the sheet N068 on 22 December 2026, 01:16 PT.
