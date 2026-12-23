Curated by Paata Ivanisvili

# AUDIT — target `skeleton-sphere-three` (problem N069, three points; follow-up of `sphere-skeletons` and `skeleton-sphere-pendant`; 22 December 2026, PT)

**Question.** Nazarov, Sodin and Volberg (2007), Question 12.6: "Describe all possible skeletons of the gradient flow on Ĉ of the potential V that are realized with positive probability." V(z) = Σ log|z−a_i| − (N/2)log(1+|z|²) for N independent uniform points of the sphere.

**Claims.**
1. (Theorem 1) Three points with different mutual distances, not on a great circle, all critical points nondegenerate: for every saddle s the distances |s−a_i| are different, and the two descending separatrices of s end at the two points nearest to s, one at each. In particular there is no saddle connection.
2. (Theorem 2) The skeleton of a Morse–Smale configuration of three points is the figure-eight if V has one local maximum and the theta graph if it has two. Both occur with positive probability. So Question 12.6 is answered completely for N = 3.
3. (Lemma 1, one-way lines) At a critical point p the component of −∇V normal to the great circle through p and a_k has a fixed sign on each side of p, with one further change of sign at T = tan(t/2) = −2/|v_k|.

## Files
| File | md5 | Time (PT) |
|---|---|---|
| `constructor_A.md` (audited version) | a56c0b9b976a8549686a8533915d2cb6 | 22 Dec, 00:36 |
| `constructor_A.md` (with errata) | 34037ab246b70103d1aa9506ef0ce7a9 | 22 Dec, 02:34 |
| `blind_statements_A.md` | 7605fd364c68458003086bc96182fa49 | 22 Dec, 00:34 |
| `blind_reconstruction_A.md` | edec6760eba304f13b11ded5d7cf3beb (without the appendix: 21b5dc9bbefa237c7c9faf63c7764693) | 22 Dec, 01:58; appendix 02:16 |
| `audit_hostile_A.md` | c1fbe3f1c4dcf52668386c9148154105 | 22 Dec, 02:04 |

`code_A/`, `code_audit_A/`, `code_blind_A/`: numerics, evidence only.

## Verdicts: VERIFIED
| Claim | Hostile audit A | Blind reconstruction A (level 1) |
|---|---|---|
| 1 | VALID | VALID, different proof; without any assumption on the other critical points |
| 2 | VALID | VALID, different proof, without the normal form of the paper |
| 3 | VALID | VALID, other coordinates; not needed for his proof of 1 |

- **Hostile audit A** (01:00–02:04 PT): every formula and every sign recomputed; no fix required. The sides on which the invariant triangles lie, the step from the arc to the second change of sign (Lemma 3) and the degenerate cases were checked separately. Own programs: for 5600 triples in seven families (uniform, near a great circle, nearly colliding, nearly isosceles, nearly equilateral, nearly antipodal), with 40 and 80 digits, no violation of any statement.
- **Blind reconstruction A** (from the statements alone; first version 01:37 PT, final 01:58 PT): the saddle is put at infinity, V = log|w³−3f²w+d| − (3/2)log(1+|w|²); the axes and two level lines of the argument of the polynomial are crossed in one direction only. Numerics: 20 000 triples, 44 147 saddles, no deviation. No correction to a statement.
- *Third reading.* The recorder is the hostile auditor. He opened the blind reconstruction after his own report was final and read it completely; he recomputed Sections 1–4, (5.1)–(5.4), Lemmas 10 and 11, Proposition 12 and item 1 of Section 7. No error found.

*Disclosure.* Neither reader opened a file of the other before his own report was final. The blind reader searched the literature only after his proofs were written.

## Fixes
None required. Recommendations R1–R3 of the audit: "Errata after the audit" at the end of `constructor_A.md`.

## Additions made during the checks
| Statement | Proof | Second reader | On the sheet |
|---|---|---|---|
| Theorem 2 from Theorem 1 by an elementary count of indices in three lunes; in addition: the descending separatrices join the end points of the two shorter sides (one maximum) or of all three sides (two maxima) | `audit_hostile_A.md`, Section 4 | the blind reader, 02:16 PT: VALID, every step derived again (appendix of his report; the hypothesis "not on a great circle" is to be stated). Also derived again by the writer of version 3 of `paper/sphere-skeletons` (its `STATUS.md`) | yes; this is the proof printed there |
| Theorem 1′: claim 1 for every single nondegenerate saddle, without assumption on the other critical points | `blind_reconstruction_A.md`, Sections 1–4 | the recorder: VALID | no |
| Every configuration on a great circle with nondegenerate critical points is Morse–Smale, and claim 1 holds for it if the distances are different | `blind_reconstruction_A.md`, Section 7, item 1 | the recorder: VALID | no |
| Isosceles triangles with a base shorter than the legs, one maximum, not on a great circle, nondegenerate critical points: there is always a saddle connection. So "different distances" cannot be omitted | `audit_hostile_A.md`, Section 3 | the blind reader: correct | no |

## Known and new
Known: three or five critical points for N = 3 in the nondegenerate case (Kidambi, Ph.D. dissertation, 1999, Proposition 4.3; also the bound 5n−5 of Khavinson–Neumann, 2006, for n = 2); patterns of the level lines for three vortices (Kidambi–Newton, Phys. D 140 (2000), 95–125); the theta graph for three equally spaced points on a great circle (Tyurin, 2015); structure theorem, the six candidate maps, exclusion of the dumbbell and almost sure Morse–Smale for N = 3 (this project, `paper/sphere-skeletons`, version 2.1); no vertex of degree one (this project, `skeleton-sphere-pendant`).
New as far as we can tell (searches of 22 December 2026 by the auditor and, independently, by the blind reader): claims 1–3 and the additions.
Tyurin's statement that the skeleton of a generic section of O(3) has two vertices and three edges is true exactly for the configurations with two maxima.

## Status word
**Partial** (literature status unchanged, STILL OPEN). The question asks for all N; it is answered completely for N ≤ 3.

## Open
N ≥ 4: is almost every configuration Morse–Smale, and which maps occur? The method is special to N = 3: for N ≥ 4 the normal component on the line through a critical point and a point of the configuration has at least three terms and does not factorise.

Recorded on the sheet N069 on 22 December 2026, 02:34 PT.

## Outdated sentences in papers (not changed)
*Update (22 December 2026, 21:36 PT):* version 3 of `paper/sphere-skeletons` is final since 04:11 PT (two paper audits) and contains the results of this target. The first item below concerns version 2.1 and the draft.
- `paper/sphere-skeletons/main.tex`, version 2.1 (md5 1b3e96fe8ac357b976d45b2a1213bb2e): Conjecture 10.1 and the statements (B), (B′) are proved; everything there that treats the digon with a loop as undecided is outdated. The draft of version 3 (md5 00aa5ebea3e6433c74b354f4eb594a37, 02:19 PT, not yet audited) contains the results of this target as Theorems 1.8(c) and 1.10. Its `STATUS.md` counts Theorem 1.10(b), the statement on the shorter sides, as checked once; with the appendix of the blind reconstruction it has two readers.
- `paper/skeleton-topology/main.tex` (md5 1e87f2c32cccc4dfd86e42ea29f9a6e8), Section "Open problems", item "The sphere": "for N = 3 there are no isthmuses either. For general N no description of all skeletons is known." True, but the complete list for N = 3 can now be added.
