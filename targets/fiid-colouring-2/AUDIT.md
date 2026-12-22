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
- **New as far as we can tell:** the upper bounds χ_IID(T_7) ≤ 4 and χ_IID(T_10) ≤ 5, the criterion for the rule with two phases, and its verification. The values do not contradict the limits of the greedy method in `targets/fiid-three-colouring/audit_extension_B.md` (Theorem C), because that theorem concerns rules that use all colours alike.
- **Open:** whether χ_IID(T_5) is 3 or 4; which of the two values is right for d = 8, 9 and for d = 11, 12, 13; the exact values for d ≥ 14.

Recorded on the sheet N193 (partial) at 06:22 PT, 22 December 2026. Two results of the earlier target that had passed a second reading (`catalog/recheck/second_readings_small_A.md`, Section 5) were added to the sheet at the same time: χ_IID(T_d) ≤ 7 for d ≤ 16 and ≤ 8 for d ≤ 20, and the limits of the greedy method (Theorem C).

**Not covered by this record:** `constructor_A2.md` (second report, not checked; it decides no further value) and the draft `paper/fiid-two-phase-colourings`. The corrections F1 and F2 concern this draft too: `main.tex` lines 610 (F1), 83 and 112 (F2) in the version with md5 4c8bdf9f8587d0ad56a6965a3d46f9f9.
