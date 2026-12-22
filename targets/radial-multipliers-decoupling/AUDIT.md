Curated by Paata Ivanisvili

# AUDIT — target `radial-multipliers-decoupling` (N157, N159, N160, N219; 21–22 December 2026, PT)

**Result.** N157 **solved** (both questions: yes, all d ≥ 2, all 1 < p < 2d/(d+1)). N159, N160, N219 **partial**: everything is settled except d = 3 in N160, N159(b) and N219.
For d ≥ 3 the statements hold for p < 2(d+1)/(d+3) (dual exponent > 2(d+1)/(d−1)) on the basis of refereed theorems only. In the rest of the range they **rest on the 2026 manuscript of N158** and, except N159(a), on a square function estimate that F. Temur deduced from it. This is said on each sheet.

## Files
| File | md5 | Time (PT) |
|---|---|---|
| `constructor_A.md` (audited version) | 24810d8d821585bda67767f7e20e61fe | 23:14, 21 Dec |
| `constructor_A.md` (with "Errata after the audit") | 64e3bca4ab34981274157ca206710435 | 00:38, 22 Dec |
| `constructor_B.md` (audited version) | 3158b6e862d1f1d343fea58f16677759 | 23:38, 21 Dec |
| `constructor_B.md` (with "Errata after the audit") | 851b966a31bcd945070a8ca50bdad3d6 | 00:37, 22 Dec |
| `blind_statements_A.md` | 1123b501104779ccc87ed2fde37073d1 | 23:14, 21 Dec |
| `blind_statements_B.md` | e87fd72cb632e810904c5dc721e0f3a7 | 23:32, 21 Dec |
| `audit_hostile_A1.md` (hostile audit A of `constructor_A.md`) | 064c5fb7250ea8281ac09d33846d96ac | 00:25, 22 Dec |
| `audit_hostile_A.md` (audit of `constructor_A.md` by the author of `constructor_B.md`) | e693a5b0faa9f22f263db30f3b08689f | 23:51, 21 Dec |
| `audit_hostile_B.md` (audit of `constructor_B.md` by the author of `constructor_A.md`) | c432b74d935988df4146c9dff47b1441 | 00:14, 22 Dec |
| `blind_reconstruction_A.md` | 491b58e95b4522b289db2881b5c2ce3b | 00:12, final 00:23, 22 Dec |
| `audit_hostile_d3_A.md` (audit of the supplement for d = 3; not recorded, see the end) | f70e47cc77f711d1cd72fe479aec678a | 00:46, 22 Dec |

The two constructors worked independently; each opened the other text only after closing its own. `code_A/` is evidence only.

## Verdict (22 December 2026, 00:42 PT): VERIFIED

**Constructor A** (d ≥ 3, p_* = 2(d+1)/(d+3); only deep input: ℓ² decoupling for the cone, Bourgain–Demeter 2015, Theorem 1.2).
Theorem U: annulus inequality and characterization of all bounded radial multipliers for 1 < p < p_*. Theorem G: in every dimension d ≥ 2 the annulus inequality at one exponent p₂ < 2d/(d+1) implies the characterization for all 1 < p < p₂. Theorem S: Sph(p,d) for d ≥ 4, 1 ≤ p < p_*. W: N159(b) and N219 for d ≥ 4 in the corresponding ranges.
- *Hostile audit A1* (00:25 PT, 22 Dec): VALID, all claims; four textual fixes.
- *Second hostile audit* (`audit_hostile_A.md`, 23:51 PT, 21 Dec): VALID, all claims.
- *Blind reconstruction A, level 2* (00:12 PT, 22 Dec), from the statements alone: VALID, all claims, with complete own proofs. Differences: another L² step (light cubes and masks on planks, no curvature needed), for d = 3 another global step (deletion of contacts in phase space and a count with four planes, in place of the induction over scales), L² averages in place of suprema in Theorem G.

**Constructor B** (the same results with a different proof, and in addition the full range).
Theorems 1–5: the statements U, S, W for 1 < p < 2d/(d+1) under (LS)_d and (RS)_d; Theorem 6: N159(a) for all d ≥ 2 under (LS)_d alone.
- *Hostile audit B* (00:14 PT, 22 Dec): VALID, all six theorems; two textual fixes.
- *Third reading at the recording* (the recorder is the hostile auditor A1): the complete text read line by line, no gap. Redone in detail: Proposition 4.2 (passage from (LS)_d, (RS)_d to the local estimates with masks), the exponents for general q, Lemma 6.2, Lemma 12.1, Theorem 6. Independent of this text, `constructor_A.md` gives the same results once Lemmas 3.2 and 3.3 are replaced by Proposition 4.2 of B (remark in its errata), because the exponent enters only there.
- *No separate blind reconstruction* was made for the full range (d ≥ 4) and for Theorem 6. For these statements the check consists of the audit B, the third reading, and short independent arguments in `catalog/recheck/second_check_N157_annulus_B.md`, Section 8 (C1)–(C4), written before the constructors started.

**(LS)_d and (RS)_d.**
- (LS)_d, critical local smoothing estimate at the exponent 2d/(d−1): Theorem 1.2 of *Local smoothing for the Euclidean wave equation* (manuscript without named human authors, 25 October 2026, not refereed). Recorded as solved (preprint) in N158 after two complete readings (`catalog/recheck/second_check_N158.md`, `deep_check_N158_B.md`); a third complete reading (`deep_check_N158_C.md`) also gives VALID.
- (RS)_d, reverse square function estimate for the cone in ℝ^{d+1} at the exponent 2d/(d−1), loss (log)^{5/q}: F. Temur, arXiv:2611.07085, Theorem 1 (not refereed), deduced from that manuscript. Two complete independent checks at this exponent, VALID: `second_check_N157_annulus_B.md`, Section 6, and `deep_check_N158_B.md`, Section 9. A third reader found no error but did not check every error term (`second_check_N157_annulus_A.md`, Section 6).
- For d = 2 both are theorems of Guth, Wang and Zhang.

## Why N157 is recorded as solved
The question of the sheet: does the characterization ‖T_m‖_{L^p→L^p} ≍ sup_t t^{d/p}‖T_m[η(t·)]‖_p hold for every bounded radial m, every d ≥ 2 and every 1 < p < 2d/(d+1); in particular, for m supported in an annulus, is T_m bounded iff its kernel is in L^p?
| Case | Annulus | All bounded radial m | Rests on |
|---|---|---|---|
| d = 2, 1 < p < 4/3 | X. Lai, Hexagon 2612.04146v2, Theorem A | the same, Theorem B | that preprint (two complete checks: `second_check_N157_plane_A.md`, `_B.md`) and refereed theorems |
| d ≥ 3, 1 < p < 2(d+1)/(d+3) | Theorem U | Theorems U, G | refereed theorems only |
| d ≥ 3, 2(d+1)/(d+3) ≤ p < 2d/(d+1) | X. Lai, Hexagon 2612.04130v2, Theorem A (two complete checks: `second_check_N157_annulus_A.md`, `_B.md`); also Theorem 1 of B | Theorem G with Lai's Theorem A; also Theorem 2 of B | (LS)_d, (RS)_d |

Every line was checked at least twice, independently. The range is the whole range of the question (the condition p < 2d/(d+1) is necessary), and nothing in the question is left out. The step from an annulus to all bounded radial multipliers for d ≥ 3 is not in the literature; it is Theorem G, which passed two hostile audits and the blind reconstruction, and has a further proof in `second_check_N157_annulus_A.md`, Section 10. Therefore: solved, with the clear statement that a part of the range rests on two manuscripts that are not refereed. If an error is found in one of them, the status falls back to "partial" with the second line of the table, d = 2 staying solved.

## Fixes (all applied: errata in both texts, and the sheets)
A: F1 quotation of the truncated cone in [BD]. F2 absolute convergence in Theorem S. F3 literature (Lee–Rogers–Seeger 2014, Theorem 1.4; Seeger's Problem 10; J. Kim). F4 texts for the sheets.
B: F1 the passage from the decoupling theorem to (4.3) written out. F2 one sentence on optimality. Literature: Lee–Seeger 2013; Beltran–Garrigós–Seeger (note of 20 December 2026); D. Goel.

## What is known and what is new
Known: N157, d ≥ 4, p < (2d−2)/(d+1), and Sph, N159(b), N219 in the corresponding ranges (Heo–Nazarov–Seeger 2011); compactly supported m for d = 4, p < 36/29, and restricted strong type for d = 3, p < 13/12 (Cladek 2018); d = 2 (Lai); for d ≥ 3 the annulus statement in the whole range (Lai). The scheme of the main step (masks on angular caps, iteration on cubes, choice of the scales by the level) is due to Lai; the use of the density, the atomic argument and the transfer to cone multipliers and to local smoothing are due to Heo, Nazarov and Seeger. N159(a) for all d is claimed by D. Goel (Hexagon 2612.02023v1, 14 December 2026) on the basis of the manuscript of N158; his text was not checked; the proof on the sheet was written independently.
New as far as we can tell: Theorem G in this form, hence N157 for all bounded radial m if d ≥ 3 (outside the range of 2011); Theorem U with refereed inputs only; Sph(p,d), N159(b) and N219 for d ≥ 4 beyond the range of 2011, in both parts of the range.
Searches: citation lists of the three main papers in two indices, arXiv, Hexagon, web (21–22 December 2026); three independent searches in all.

## What stays open
- **N157:** nothing of the question. Not known to us: a proof for d ≥ 3, 2(d+1)/(d+3) ≤ p < 2d/(d+1), that does not use the manuscript of N158.
- **N160:** d = 3, 1 < p < 3/2. (For products h(y,r) = f(y)k(r) the inequality holds also for d = 3.)
- **N159:** (b) for d = 3, 1 < p < 3/2. (a) is settled for all d ≥ 2.
- **N219:** d = 3, 3 < p < ∞.

## Not recorded: d = 3 with arbitrary coefficients (one check so far)
`blind_reconstruction_A.md`, Section 11b (added at 00:23 PT; not among the statements), proves the inequality of Theorem S for d = 3 and **arbitrary** coefficients, 1 ≤ p < 4/3, from decoupling alone. Its author is the author of the blind reconstruction, so the claim needs two checks of its own.
- *First check:* `audit_hostile_d3_A.md` (00:46 PT, 22 Dec): VALID, no gap. It adds that the global part does not contain the exponent, so that Proposition 4.2 of `constructor_B.md` gives the full range 1 < p < 3/2 for d = 3 on the basis of the manuscript of N158 and of Temur's estimate.
- *Second check:* missing. Nothing of this is on the sheets.
- *If it is positive:* N159, N160 and N219 are answered completely (all d ≥ 2, whole conjectured ranges) and change from partial to solved.

## Outdated statements elsewhere
No paper of the project mentions these problems. The sheet N158 needs no change. The dated lines in `catalog/openness/E2_approx_fourier.md` (P062-Q1, P065-Q1, P065-Q2) and `ATT_attributed.md`, and the notes in `catalog/papers/P062.md`, `P065.md`, `catalog/attributed/hns-endpoint-local-smoothing.md`, `catalog/ATTRIBUTED_INDEX.md` and `CATALOG.md` were updated.

Recorded on the sheets N157 (solved), N159, N160, N219 (partial) at 00:42 PT, 22 December 2026; sentences on the checks added at 00:46 PT.
