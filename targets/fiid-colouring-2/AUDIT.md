Curated by Paata Ivanisvili

# AUDIT — target `fiid-colouring-2` (N193; 22 December 2026, PT)

**Problem.** N193: the least number χ_IID(T_d) of colours of a factor-of-IID proper colouring of the d-regular tree (Lyons–Nazarov 2011, Section 5). Earlier record: `targets/fiid-three-colouring/AUDIT.md`.
**Claims.** Theorem 1: χ_IID(T_7) = χ^Γ_IID(T_7) = 4 and χ_IID(T_10) = χ^Γ_IID(T_10) = 5 for every group Γ that acts simply transitively on the vertices; the Bernoulli shifts of the free group F₅ have measurable chromatic number 5, also approximately. Theorem 2: a criterion for a colouring rule with two phases (spectral radius less than 1 along the largest solution of an explicit system x = G(x,t)). Proposition 3: the criterion holds for (d,q) = (7,3) and (10,4), J = 100 (interval arithmetic).

## Files
| File | md5 | Remark |
|---|---|---|
| `constructor_A.md` | d5fbecb97a1cf4ae9f67ac4c3200f703 (audited version); 4643a99293fc3b393f408533ca716e03 (now) | the only change is the appended section "Errata after the audit" (F1, F2) |
| `audit_hostile_A.md` | 745e40bc1844c962f83a3dc436ff8f9c | hostile audit |
| `blind_statements_A.md` | fa93fa5ae280466fd616dcc15cda6125 | the statements given to the blind reader |
| `blind_reconstruction_A.md` | d8c882f0452ba325daa5c07109311c22 | blind reconstruction, level 1 |
| `code_A/`, `code_audit_A/`, `code_blind_A/` | | certificates and tests |

## Verdict: VERIFIED
- **Hostile audit A** (06:18 PT): Theorem 1, Theorem 2 and Proposition 3 VALID; no gap. Two minor corrections outside the statements and proofs (F1, F2). The certificate was reproduced with a separate program (directed rounding; another scheme that does not use Lemma 8): (C) holds for all t in [0,1), with 123 intervals for d = 7 and 360 for d = 10. The same program fails, as it must, for (d,q) = (8,3) and (11,4). Simulations on random regular graphs agree with the formulas, and the number of conflicts does not grow with the size of the graph.
- **Blind reconstruction A, level 1** (04:58 PT; statements only, no hints): all claims VALID, no correction. The proof is different: every vertex has one clock and every edge has three, both ends of an edge choose when it rings, and the convergence is proved with densities and Gronwall's inequality. Own certificate lemma and own interval program (135 and 312 intervals).
- **Reading by the recorder** (06:22 PT; the recorder is the author of the hostile audit; the blind reconstruction was opened only after the audit was final): the blind proof was read completely, in particular its Lemma 2.2, claim (6.1), Section 7 and Lemma 8.1. No objection.

So condition (C) has been verified by four programs with outward rounding (two of the constructor, one in each check).

## Fixes
| Fix | Content | Applied |
|---|---|---|
| F1 | the largest spectral radius for (10,4) is about 0.976, not 0.973 (floating point, not used); found by both checks | errata |
| F2 | random 7-regular graphs: two preprints on finite random regular graphs added (arXiv:2610.40510, arXiv:2612.35408); neither decides between 4 and 5 explicitly | errata; sheet (first preprint) |

## Known, new, open
- **Known:** the lower bounds (Molloy–Reed for random regular graphs; in the setting of factors `paper/fiid-three-colouring`, Theorem 1.5); random 10-regular graphs have chromatic number 5 (Kemkes–Pérez-Giménez–Wormald 2010), random 7-regular graphs 4 or 5; the greedy algorithm with forced colours (Achlioptas–Molloy 1997); greedy rules for independent sets that prefer vertices of small current degree (Wormald 1995, Duckworth–Zito 2009) and their local versions (Hoppen–Wormald 2018).
- **New as far as we can tell:** the upper bounds χ_IID(T_7) ≤ 4 and χ_IID(T_10) ≤ 5, the criterion for the rule with two phases, and its verification. The values do not contradict the limits of the greedy method in `targets/fiid-three-colouring/audit_extension_B.md` (Theorem C), because that theorem concerns rules in which every chosen vertex takes a uniformly random free colour (wording corrected at 08:25 PT, see F8 below).
- **Open:** whether χ_IID(T_5) is 3 or 4; which of the two values is right for d = 8, 9 and for d = 11, 12, 13; the exact values for d ≥ 14.

Recorded on the sheet N193 (partial) at 06:22 PT, 22 December 2026. Two results of the earlier target that had passed a second reading (`catalog/recheck/second_readings_small_A.md`, Section 5) were added to the sheet at the same time: χ_IID(T_d) ≤ 7 for d ≤ 16 and ≤ 8 for d ≤ 20, and the limits of the greedy method (Theorem C).

**Not covered by this first part:** the draft `paper/fiid-two-phase-colourings`. The second report `constructor_A2.md` is recorded below. The corrections F1 and F2 concern this draft too: `main.tex` lines 610 (F1), 83 and 112 (F2) in the version with md5 4c8bdf9f8587d0ad56a6965a3d46f9f9.

---

# Second report: `constructor_A2.md` (recorded 08:25 PT, 22 December 2026)

**Claims.** Theorem 1: every proper k-colouring of T_d whose law is invariant under Aut(T_d), or under a group Γ that acts simply transitively on the vertices, has two colour classes that together have an infinite component with positive probability, if k ≤ 1 + d/2. Proposition 2: for (d,k) = (5,3), (8,4), (9,4), (11,5), (12,5), (13,5) and for two and three copies, every value of the overlap in [1/k, 1) is compatible with the entropy inequality (d/2)H(edge) ≥ (d−1)H(vertex). Proposition 3: upper bounds for the density of an Aut(T_d)-FIID independent set and lower bounds for the average degree of the rest, d = 5, 7, …, 13. No further value of χ_IID(T_d) is decided.

## Files
| File | md5 | Remark |
|---|---|---|
| `constructor_A2.md` | 7fef943e218104ae0764eafb8192bba0 (audited version); 853f7e04ddb7288d2c5fd159c1aa24e4 (now) | the only change is the appended section "Errata after the audit" |
| `audit_hostile_A2.md` | a175e27bb4fe1805d3b58c9620120322 | hostile audit, final 08:10 PT |
| `blind_statements_A2.md` | 2790e8882fb53b336957511571891ad5 | the statements given to the blind reader |
| `blind_reconstruction_A2.md` | c9c4bf764ccf72ad8e1b5035c0ee984b | blind reconstruction, level 1, final 07:26 PT |
| `code_A2/`, `code_audit_A2/`, `code_blind_A2/` | | certificates, tests, simulations |

## Verdict: Theorem 1 and Propositions 2, 3 VERIFIED
- **Hostile audit A2:** all three VALID, both kinds of invariance in Theorem 1. The numerical "obstruction" for (11,5) was **not** confirmed (see "Numerical" below).
- **Blind reconstruction A2, level 1:** all VALID, no correction. Theorem 1 with the same idea; Proposition 2 with two own rigorous programs and in a stronger form (factor 1 in place of 1/2, best possible; this form has one check only).
- **Reading by the recorder** (author of the hostile audit; the blind reconstruction was opened only after the audit was final): the blind text was read completely, its table of the numbers M for m = 3 and its Lemma 2 were checked by hand. No objection.

Proposition 2 is certified by four programs: one of the constructor (with the rounding slip F3), one of the audit, two of the blind reader.

## Fixes
| Fix | Content | Applied |
|---|---|---|
| F1 | Remark (2) after Theorem 1: "with positive probability; almost surely for ergodic laws"; its last sentence is false and withdrawn. Theorem 1 is false for some transitive groups that are not unimodular | errata; note to the writer of the paper |
| F2 | credit for Theorem 1: Häggström 1997, Benjamini–Lyons–Peres–Schramm 1999, Lyons–Peres 2016; the count for finite graphs: Fertin–Godard–Raspaud 2003 | errata; sheet |
| F3 | `entropy_curve.py` rounds interval end points to nearest (defect about 4·10⁻¹⁷); no effect on the result | errata (file not changed) |
| F4 | Proposition 3 is the classical first moment bound; better published bounds: McKay 1987, Lelarge–Oulamara 2018, Harangi 2023 | errata; sheet (d = 9); note to the writer of the paper |
| F5 | "not a matter of fine tuning" withdrawn for (11,5); "no refinement of the first phase can save this approach" is supported for d = 9 only | errata; sheet |
| F6 | the proposed sheet text claimed too much and was wrong for 5 colours on T_13 | replaced |
| F7 | credit to Nam–Sly–Zhang 2022 for the method behind Section 5 | errata |
| F8 | the sheet and this file said that the limit theorem for the greedy method concerns all rules that treat the colours alike; it assumes that every chosen vertex takes a uniformly random free colour | sheet (two places); first part of this file |

## Known, new, open
- **Known in substance:** Proposition 3 (better bounds are published); the second half of Theorem 1 (average degree at least 2 forces infinite components).
- **Not found in the literature:** Theorem 1 for colourings (elementary); Proposition 2 for these pairs.
- **Open:** as in the first part. Statement (A) of the report (uniform colourings as factors of i.i.d.) is a conjecture with numerical evidence; it is not on the sheet.
- **One check only** (`audit_hostile_A2.md`, Section 5; not on the sheet): the range k ≤ 1 + d/2 in Theorem 1 is optimal for invariant colourings.

## Numerical, not proved
Rule "least damage" (`audit_hostile_A2.md`, Section 2; one author, no second check): the next vertex is one with the fewest free colours and, among these, the most uncoloured neighbours; it takes the free colour that is free at the fewest of its uncoloured neighbours. In simulations with 10⁶ vertices and in the density equations it works in one phase for (7,4), (10,5), (14,6), (17,7), (18,7), (21,8), and in simulations with a denser first colour class for (11,5). A proof would give χ_IID(T_11) = 5, χ_IID(T_14) ≤ 6 and χ_IID(T_18) ≤ 7. One sentence on the sheet, marked as numerical and not proved.

## Outdated elsewhere (not changed)
- `targets/fiid-three-colouring/AUDIT.md`, line 56: "rules that use all colours alike" (same correction as F8). *(Done on 22 December 2026, 22:21 PT.)*
- `paper/fiid-two-phase-colourings`: see `NOTES_FROM_AUDIT_A2.md` in that folder.
