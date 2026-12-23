Curated by Paata Ivanisvili

# AUDIT — target `radial-multipliers-decoupling` (N157, N159, N160, N219; 21–22 December 2026, PT)

**Result.** All four problems are **solved**, together with the literature for d = 2.
- **N157** (recorded 00:42 PT, 22 Dec): the characterization of radial L^p multipliers, all d ≥ 2, all 1 < p < 2d/(d+1).
- **N160, N159, N219** (partial since 00:42 PT, solved since 04:12 PT, 22 Dec): Sph(p,d) holds iff 1 ≤ p < 2d/(d+1); the cone multiplier conjecture and its weak-type endpoint; the endpoint of local smoothing for all p > 2d/(d−1); every d ≥ 2.

**Checks (since 16:12 PT, 22 Dec):** every statement for d ≥ 3 has a hostile audit and a blind reconstruction, also in the range that rests on the two preprints and also N159(a); see Verdict III and the table "What covers what". Before, a part of the range had none. One known version, N159(a) for p ≤ 2(d+1)/(d+3) without hypotheses, is not in the blind texts; it is treated there, too.

For d ≥ 3 the statements hold for p < 2(d+1)/(d+3) (dual exponent > 2(d+1)/(d−1)) on the basis of refereed theorems only. In the rest of the range they **rest on two preprints that are not refereed**: the 2026 manuscript of N158 and, except N159(a), F. Temur, arXiv:2611.07085. For d = 2, N157, N160, N159(b) and N219 rest on X. Lai's preprint 2612.04146v2. All this is said on each sheet.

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
| `blind_reconstruction_A.md` (audited version; Section 11b: first proof for d = 3) | 491b58e95b4522b289db2881b5c2ce3b | 00:12, final 00:23, 22 Dec |
| `blind_reconstruction_A.md` (with the recorder's note on credits) | 0ebad9474113d046cc19df711ddc1a21 | 04:12, 22 Dec |
| **d = 3:** `blind_statements_d3.md`, `blind_hints_d3.md` | 64910e28f60fc068b04df9f66317703d, 6e29825ff38f560be2676bdcb029f67f | 00:59, 22 Dec |
| **`blind_reconstruction_d3_B.md` (complete proof for d = 3; audited version)** | 7311dd90697d40ccb2e10da9361a91d1 | 01:47, 22 Dec |
| `blind_reconstruction_d3_B.md` (with the recorder's credit table and three remarks of audit C) | a4809d2961af1d524fc8a725f0fc4bc4 | 03:03, 22 Dec |
| `blind_reconstruction_d3_A.md` (second proof for d = 3, by the author of `constructor_B.md`, with hints) | 773f2e528f9c74266759e9dc2c95fe0b | 01:23, note 01:35, 22 Dec |
| `audit_hostile_d3_A.md` (hostile audit of Section 11b) | f70e47cc77f711d1cd72fe479aec678a | 00:46, 22 Dec |
| `audit_hostile_d3_B.md` (second hostile audit of Section 11b) | 490dc7363bdee2c9ce7ec510b0e39fef | 01:37, 22 Dec |
| `audit_hostile_d3_C.md` (hostile audit C, of `blind_reconstruction_d3_B.md`) | c7c2c4efed47fe3cdb01d40bac815cb3 | 03:02 PT, 22 Dec |
| `blind_reconstruction_d3_C.md` (blind reconstruction C of Theorem D3) | 7731f51e9a7721807f66f12f62ac4031 | 04:21 PT, 22 Dec |
| **Full range:** `blind_reconstruction_B1.md` (Theorems 1, 2, 3 of `blind_statements_B.md`, version p_♯ = p_c; level 1) | 7c2e96e64a3f6298c18a1eed429e0380 | 16:09, 22 Dec (afternoon) |
| `blind_reconstruction_B2.md` (Theorems 3 and 1, version p_♯ = p_c; level 1) | 3dba0fa3a104af77bf9b86b0dbb9bf7a | 15:59, 22 Dec (afternoon) |
| `blind_reconstruction_B3.md` (Theorem 6; Theorem 2 from 1; Theorems 4 and 5 from 3; level 1) | f879db9453eb5008559374dfb0db50d6 | 15:57, 22 Dec (afternoon) |
| `sph_d3_notes.md` (the L² estimate fails for d = 3; reduction to level sets) | 5dfaedd630571ca64db39f98cbe07773 | 00:54, 22 Dec |

The two constructors worked independently; each opened the other text only after closing its own. `code_A/` and `code_blind_d3_B/` are evidence only.

## Verdict I (22 December 2026, 00:42 PT): d ≥ 4, and N157 for d ≥ 3 — VERIFIED

**Constructor A** (d ≥ 3, p_* = 2(d+1)/(d+3); only deep input: ℓ² decoupling for the cone, Bourgain–Demeter 2015, Theorem 1.2).
Theorem U: annulus inequality and characterization of all bounded radial multipliers for 1 < p < p_*. Theorem G: in every dimension d ≥ 2 the annulus inequality at one exponent p₂ < 2d/(d+1) implies the characterization for all 1 < p < p₂. Theorem S: Sph(p,d) for d ≥ 4, 1 ≤ p < p_*. W: N159(b) and N219 for d ≥ 4 in the corresponding ranges.
- *Hostile audit A1* (00:25 PT, 22 Dec): VALID, all claims; four textual fixes.
- *Second hostile audit* (`audit_hostile_A.md`, 23:51 PT, 21 Dec): VALID, all claims.
- *Blind reconstruction A, level 2* (00:12 PT, 22 Dec), from the statements alone: VALID, all claims, with complete own proofs.

**Constructor B** (the same results with a different proof, and in addition the full range).
Theorems 1–5: the statements U, S, W for 1 < p < 2d/(d+1) under (LS)_d and (RS)_d; Theorem 6: N159(a) for all d ≥ 2 under (LS)_d alone.
- *Hostile audit B* (00:14 PT, 22 Dec): VALID, all six theorems; two textual fixes.
- *Third reading at the recording* (the recorder is the hostile auditor A1): the complete text read line by line, no gap.
- *Blind reconstruction of the full range and of Theorem 6:* VALID, all theorems, level 1; made in the afternoon of 22 December, see Verdict III. At the time of this record (00:42 PT) there was none. The check then consisted of the audit B, the third reading, and short independent arguments in `catalog/recheck/second_check_N157_annulus_B.md`, Section 8 (C1)–(C4), written before the constructors started.

**(LS)_d and (RS)_d.**
- (LS)_d, critical local smoothing estimate at the exponent 2d/(d−1): Theorem 1.2 of *Local smoothing for the Euclidean wave equation* (manuscript without named human authors, 25 October 2026, not refereed). Recorded as solved (preprint) in N158 after two complete readings (`catalog/recheck/second_check_N158.md`, `deep_check_N158_B.md`); a third complete reading (`deep_check_N158_C.md`) also gives VALID.
- (RS)_d, reverse square function estimate for the cone in ℝ^{d+1} at the exponent 2d/(d−1), loss (log)^{5/q}: F. Temur, arXiv:2611.07085, Theorem 1 (not refereed), deduced from that manuscript. Two complete independent checks at this exponent, VALID: `second_check_N157_annulus_B.md`, Section 6, and `deep_check_N158_B.md`, Section 9. A third reader found no error but did not check every error term (`second_check_N157_annulus_A.md`, Section 6). 
- Second source for d = 3, not used and not checked: (LS)_3 is Proposition 10.1 of *Critical local smoothing for the three-dimensional wave equation* (manuscript without named human authors, dated 24 September 2026, public since 6 October 2026, DOI 10.83295/ty8r-9mmj, not refereed), with a proof that does not use the manuscript of October; (RS)_3 is Theorem 1 of F. Temur, arXiv:2610.12681 (8 October 2026), deduced from it. Both have the loss R^ε, as in our hypotheses. That manuscript does not treat the estimate without loss; it contains neither Sph(p,3) nor N159(b) nor the endpoint of N219 (`catalog/recheck/check_d3_priority.md`).
- For d = 2 both are theorems of Guth, Wang and Zhang.

## Verdict II (22 December 2026, 04:12 PT): d = 3 with arbitrary coefficients — VERIFIED

**Theorem D3** (`blind_statements_d3.md`). (a) Sph(p,3) for 1 ≤ p < 4/3; (b) N159(b) for d = 3, 1 < p < 4/3; (c) N219 for d = 3, 4 < q < ∞; only deep input: ℓ² decoupling (and, for (b), Corollary 1.3 of Heo–Nazarov–Seeger 2011). (d) The same for p < 3/2 and q > 3 under (LS)₃ and (RS)₃.

| Check | Object | Verdict |
|---|---|---|
| `audit_hostile_d3_A.md` (00:46 PT; by the recorder) | first proof (Section 11b of `blind_reconstruction_A.md`) | VALID, no gap; it also notes that the exponent does not enter the global part |
| `audit_hostile_d3_B.md` (01:37 PT) | the same | VALID, also the full range; no mathematical fix; credits to be corrected |
| `blind_reconstruction_d3_A.md` (01:23 PT) | own proof, level 2 (three hints) | VALID, (a)–(d); other local input, other frame, other rule for the deletion |
| `blind_reconstruction_d3_B.md` (01:47 PT) | complete new text, level 1 by the rules, but by the author of the first proof | VALID, (a)–(d); not an independent discovery (its own statement) |
| Recorder's reading (02:00–02:15 PT) | `blind_reconstruction_d3_B.md`, Sections 2–8, with Sections 4, 5, 8, 9, 11, 12 of `constructor_B.md` and Lemma 2.4 of `constructor_A.md` | no gap; all inequalities between exponents recomputed in exact rational arithmetic; for d = 3 the product structure is used in `constructor_B.md` only in step (e) of Proposition 8.1 |
| `audit_hostile_d3_C.md` (03:02 PT, 22 Dec) | `blind_reconstruction_d3_B.md` | VALID, (a)–(d); no gap; all estimates of Sections 2–8 and the quoted parts of the constructor files recomputed for d = 3; one required fix, which concerns the credits only (F1) |
| `blind_reconstruction_d3_C.md` (04:21 PT, 22 Dec) | Theorem D3 | VALID, (a)–(d); level 2 (the statements and the three hints of `blind_hints_d3.md`; the reductions and the failure of the L² bound already at level 1). Own proof of the discrete inequality for arbitrary 1-separated sets in ℝ³×[1,∞), 1 < p < 4/3, and for p < 3/2 under (LS)₃, (RS)₃. The strategy is that of the hints, hence the same as in `blind_reconstruction_d3_B.md`: deletion of directions in phase space along a ladder of distance scales, and an incidence lemma proved by counting quadruples in two ways. Different in the execution: directions are deleted for whole planks of parameters, and very different radii are treated by a second moment argument. The parts common to all d are used from the constructor files; the list of these places is in its Section 13 |

The step from (LS)_d and (RS)_d to the local estimates (Proposition 4.2 of `constructor_B.md`) is the same for d = 3 and d ≥ 4. It was checked by the hostile audit B and by the recorder's third reading. The three reconstructions for d = 3 take it over from the constructor's file. It now has two blind reconstructions of its own, B1 (Lemmas 1, 2, Proposition 3) and B2 (Lemmas 2, 3, 4), which hold for d = 3 as well (Verdict III).

**How the proof works.** The local estimates are those of the case d ≥ 4. For d = 3 distant spheres are not almost orthogonal, and the L² estimate used for d ≥ 4 is false (random walk along a light ray). One removes from each sphere a few directions of contact, in phase space, along a chain of scales H_{j−1} ≈ H_j^{1−γ}; this costs nothing in L² and little in L¹. The cost is controlled by two counting lemmas: four contacts in general position determine the parameter of a sphere up to two small balls.

**Fixes for d = 3.**
- *Credits (required by `audit_hostile_d3_B.md`, Section 5, and by `audit_hostile_d3_C.md`, F1; applied).* The plan of Sections 3, 5, 6 and 7 of `blind_reconstruction_d3_B.md` is that of X. Lai, Hexagon preprint 2612.04146v2, Sections 9–11, step by step. New are Lemmas 4.2 and 4.3 (Lemmas 20 and 11 of `blind_reconstruction_A.md`), in place of his Propositions 7.1 and 8.2; the deletion of all contested cells for all packets; the observation that the plan works in ℝ³ for arbitrary coefficients and with any exponent q; and Proposition 2.1. A table is at the end of `blind_reconstruction_d3_B.md`; a note is at the end of `blind_reconstruction_A.md`; the sheets say it.
- `audit_hostile_d3_C.md`: one required fix, F1 (credits, see the item above; applied at the end of `blind_reconstruction_d3_B.md` and on the sheets), and three optional remarks O1–O3 (added at the end of the same file). No mathematical fix.

## Verdict III (22 December 2026, 16:12 PT): blind reconstruction of the full range and of N159(a) — VERIFIED

*Reason.* The forward audit of 22 December (`catalog/recheck/forward_audit_2.md`, `forward_audit_3.md`) found that a part of the range had a hostile audit and further readings, but no blind reconstruction: Theorem 6 (N159(a)), and Theorems 3, 4, 5 for d ≥ 4 in the version p_♯ = p_c = 2d/(d+1). Three readers then worked from `blind_statements_B.md` (first half, level 1). They were allowed to use `blind_reconstruction_A.md`, which proves the version p_♯ = p₁ = 2(d+1)/(d+3). None of them opened the constructor files, the audits or the second half of the statements file; B2 discloses that a search showed the beginnings of two lines of that half (notation, and the first words of S4).

| File | Claims of `blind_statements_B.md` | Verdict | Remarks |
|---|---|---|---|
| `blind_reconstruction_B1.md` | Theorem 3 (d ≥ 4), Theorems 1 and 2 (d ≥ 3), all for p < p_c | VALID, level 1 | new proofs of the two local estimates at the exponent 2d/(d−1); the rest is the scheme of `blind_reconstruction_A.md`, with a list of all places where the exponent enters. The parts taken from that file (for d = 3 its Section 7, for Theorem 2 its Section 10) were checked step by step by the author of B1 and are not repeated |
| `blind_reconstruction_B2.md` | Theorem 3 (d ≥ 4), Theorem 1 (d ≥ 3), for p < p_c | VALID, level 1 | the same strategy, found independently; complete text, also of the part for d = 3 with product coefficients |
| `blind_reconstruction_B3.md` | Theorem 6 (d ≥ 2); Theorem 2 from Theorem 1 (d ≥ 3, both versions of p_♯); Theorems 5 and 4 from Theorem 3 (d ≥ 4) | VALID, level 1 | own proofs: sharp maximal function in place of atomic decompositions; for Theorem 4 also a second proof without Corollary 1.3 of the source |

**What the reconstructions take as given.** (LS)_d and (RS)_d are hypotheses there, as in `constructor_B.md` (the same definitions, exponent 2d/(d−1), loss ε). For Theorem 6 only (LS)_d is used. So the reconstructions do not check the two preprints; for the readings of these see "(LS)_d and (RS)_d" under Verdict I.

**What covers what** (d ≥ 3; p₁ = 2(d+1)/(d+3), p_c = 2d/(d+1); for N219 the dual exponents)

| Statement | Range | Rests on | Hostile audit | Blind reconstruction |
|---|---|---|---|---|
| N157, annulus and all radial m, d ≥ 3 | p < p₁ | refereed theorems | A1, A, B | A (Theorems U, G; level 2) |
| the same | p₁ ≤ p < p_c | (LS)_d, (RS)_d | B | annulus: B1, B2; all radial m: B1, B3 (from the annulus) |
| N160, d ≥ 4 | p < p₁ | refereed theorems | A1, A, B | A (Theorem S; level 2) |
| the same | p₁ ≤ p < p_c | (LS)_d, (RS)_d | B | B1, B2 |
| N159(b), N219, d ≥ 4 | p < p₁ | refereed theorems | A1, A, B | A (Corollary W; level 2) |
| the same | p₁ ≤ p < p_c | (LS)_d, (RS)_d | B | B3 (from N160, that is from B1, B2) |
| N160, N159(b), N219, d = 3 | p < 4/3 | refereed theorems | d3_A, d3_B, d3_C | d3_A, d3_C (level 2) |
| the same | 4/3 ≤ p < 3/2 | (LS)₃, (RS)₃ | d3_B, d3_C | d3_A, d3_C (level 2); the local estimates: B1, B2 |
| N159(a), d ≥ 3 | p < p_c | (LS)_d | B | B3 (Theorem 6) |

**One version outside the blind texts.** The sheet N159 says that (a) for d ≥ 3 and p ≤ p₁ needs refereed theorems only. B3 proves (a) for all p < p_c under (LS)_d. The unconditional version is known (decoupling with the argument of Garrigós and Seeger), it is the remark after Theorem 6 in `constructor_B.md` (audit B), and B3's proof gives it with one change: in Proposition 1 use the local smoothing estimate that follows from decoupling at the exponent 2(d+1)/(d−1) in place of (LS)_d at 2d/(d−1). The recorder checked this: with q₁ = 2(d+1)/(d−1), decoupling into caps of radius U^(−1/2) and Hölder's inequality give the loss U^((d−1)/2·(1/2−1/q₁)+1/q₁+ε) = U^(2/q₁+ε) in place of U^(1/q_c+ε) in (2.3); the sum over the dyadic U ≤ R is then R^(1/q₁+ε), and 1/q₁ = λ(p₁) = d(1/p₁−1/2)−1/2. Interpolation with p = 1 gives R^(λ(p)+ε) for 1 ≤ p ≤ p₁; the rest of the proof does not change. This step is not blind.

**Comparison and reading at the recording.** The statements of the three reports were compared with `blind_statements_B.md`, `constructor_B.md` and the four sheets: the same ranges of d and p and the same hypotheses. The recorder (author of the forward audit of N157 and N159; no earlier part in this target) read B3, Sections 1–5, and B2, Sections 1–9, line by line and found no gap; he read B1, B2, Section 10, and B3, Section 6, once without deriving everything again. Remark of B3 (5.1, 5.2): the statements file and the source use different normalizations of the Fourier transform in the definition of Sph; the two hypotheses are equivalent (Lemma 5.2 there).

## Why the four problems are recorded as solved

**N157.** The question of the sheet: does the characterization ‖T_m‖_{L^p→L^p} ≍ sup_t t^{d/p}‖T_m[η(t·)]‖_p hold for every bounded radial m, every d ≥ 2 and every 1 < p < 2d/(d+1); in particular, for m supported in an annulus, is T_m bounded iff its kernel is in L^p?

| Case | Annulus | All bounded radial m | Rests on |
|---|---|---|---|
| d = 2, 1 < p < 4/3 | X. Lai, Hexagon 2612.04146v2, Theorem A | the same, Theorem B | that preprint (two complete checks: `second_check_N157_plane_A.md`, `_B.md`) and refereed theorems |
| d ≥ 3, 1 < p < 2(d+1)/(d+3) | Theorem U | Theorems U, G | refereed theorems only |
| d ≥ 3, 2(d+1)/(d+3) ≤ p < 2d/(d+1) | X. Lai, Hexagon 2612.04130v2, Theorem A (two complete checks: `second_check_N157_annulus_A.md`, `_B.md`); also Theorem 1 of B | Theorem G with Lai's Theorem A; also Theorem 2 of B | (LS)_d, (RS)_d |

**N160.** The source states Hypothesis Sph(p,d) and proves it for d ≥ 4, p < 2(d−1)/(d+1); the problem on the sheet is to find all (p,d) for which it holds (conjecture: d ≥ 2, 1 ≤ p < 2d/(d+1)). For p ≥ 2d/(d+1) it fails (example on the sheet).

| d | Range | Proved by | Rests on |
|---|---|---|---|
| 2 | 1 ≤ p < 4/3 (all) | X. Lai, 2612.04146v2, (13.1) | that preprint and refereed theorems |
| 3 | 1 ≤ p < 4/3 | Theorem D3(a) | refereed theorems only |
| 3 | 4/3 ≤ p < 3/2 | Theorem D3(d) | (LS)₃, (RS)₃ (preprints) |
| ≥ 4 | 1 ≤ p < 2(d−1)/(d+1) | Heo–Nazarov–Seeger 2011 | refereed |
| ≥ 4 | up to 2(d+1)/(d+3) | Theorem S (A), Theorem 3 (B) | refereed theorems only |
| ≥ 4 | 2(d+1)/(d+3) ≤ p < 2d/(d+1) | Theorem 3 (B) | (LS)_d, (RS)_d (preprints) |

Complete for every d ≥ 2: **solved.** The literature alone does not answer it: for d ≥ 4 it has only the range of 2011.

**N159.** Two conjectures for ρ_λ = (1−|ξ|²/τ²)₊^λ on ℝ^{d+1}, 1 < p < 2d/(d+1): (a) L^p bounds for λ > d(1/p−1/2)−1/2, (b) weak type (p,p) for equality. (The printed sentence on (b) does not repeat "p > 1"; Corollary 1.3 of the source has 1 < p < p₁. For p = 1 the authors discuss H¹ → L^{1,∞} in a remark.)

| d | (a) | (b) |
|---|---|---|
| 2 | Guth–Wang–Zhang 2020 with Mockenhaupt 1993 (refereed) | Lai (preprint) with Corollary 1.3 of the source |
| 3 | Theorem 6 (B): p < 4/3 refereed theorems only; beyond on (LS)₃ | N160 for d = 3 with Corollary 1.3: p < 4/3 refereed theorems only; beyond on (LS)₃, (RS)₃ |
| ≥ 4 | Theorem 6 (B): p < 2(d+1)/(d+3) refereed theorems only; beyond on (LS)_d | source for p < 2(d−1)/(d+1); this target beyond, basis as for N160 |

Complete for every d ≥ 2: **solved.**

**N219.** The conjecture of Heo, Nazarov and Seeger, as printed by Roos and Seeger (all d ≥ 2, 2d/(d−1) < p < ∞, time interval [1,2], ε = 0) and by Guth, Wang and Zhang (d = 2, p > 4, α ≥ 1/2 − 2/p).

| d | Range | Proved by | Rests on |
|---|---|---|---|
| 2 | 4 < p < ∞ (all) | Lai's Theorem C and Lemma 13.1 with Section 10 of Heo–Nazarov–Seeger (written out in `second_check_N157_plane_A.md`, Section 6.5, and `_B.md`, Section 4.4) | Lai's preprint and refereed theorems |
| 3 | 4 < p < ∞ | Theorem D3(c) | refereed theorems only |
| 3 | 3 < p ≤ 4 | Theorem D3(d) | (LS)₃, (RS)₃ (preprints) |
| ≥ 4 | p > 2(d−1)/(d−3) | Heo–Nazarov–Seeger 2011 | refereed |
| ≥ 4 | p > 2(d+1)/(d−1) | W (A), Theorem 5 (B) | refereed theorems only |
| ≥ 4 | 2d/(d−1) < p ≤ 2(d+1)/(d−1) | Theorem 5 (B) | (LS)_d, (RS)_d (preprints) |

Complete for every d ≥ 2: **solved.**

**If an error is found in one of the preprints**, the status falls back to "partial": without (LS)_d or (RS)_d the rows marked "refereed" remain (for d = 3: p < 4/3, respectively p > 4); without Lai's planar preprint the case d = 2 of N157, N160, N159(b) and N219 is open again. The counting lemmas and the global step for d = 3 do not depend on these texts.

## Fixes of Verdict I (all applied: errata in both texts, and the sheets)
A: F1 quotation of the truncated cone in [BD]. F2 absolute convergence in Theorem S. F3 literature (Lee–Rogers–Seeger 2014, Theorem 1.4; Seeger's Problem 10; J. Kim). F4 texts for the sheets.
B: F1 the passage from the decoupling theorem to (4.3) written out. F2 one sentence on optimality. Literature: Lee–Seeger 2013; Beltran–Garrigós–Seeger (note of 20 December 2026); D. Goel.

## What is known and what is new
*Credit for d ≥ 4 (forward audit, 22 December 2026):* Lai's preprint 2612.04130v2 states its results for coefficients of product form. For d ≥ 4 its proof does not need this form, as far as we can see, only the density of the set of parameters. So for d ≥ 4 and p ≥ 2(d+1)/(d+3) Theorem 3 of `constructor_B.md` is close to his text. The sheets N160 and N219 say so.

Known: N157, d ≥ 4, p < (2d−2)/(d+1), and Sph, N159(b), N219 in the corresponding ranges (Heo–Nazarov–Seeger 2011); compactly supported m for d = 4, p < 36/29, and restricted strong type for d = 3, p < 13/12 (Cladek 2018); d = 2 (Lai); for d ≥ 3 the annulus statement in the whole range (Lai). The scheme of the local step (masks on angular caps, iteration on cubes, choice of the scales by the level) and, for d = 3, the passage from local to global estimates are due to Lai; the use of the density, the atomic argument and the transfer to cone multipliers and to local smoothing are due to Heo, Nazarov and Seeger. N159(a) for all d is claimed by D. Goel (Hexagon 2612.02023v1, 14 December 2026) on the basis of the manuscript of N158; his text was not checked; the proof on the sheet was written independently.
New as far as we can tell: Theorem G in this form, hence N157 for all bounded radial m if d ≥ 3 (outside the range of 2011); Theorem U with refereed inputs only; Sph(p,d), N159(b) and N219 for d ≥ 4 beyond the range of 2011, and **for d = 3 in the whole range**, where nothing was known for general functions; the two counting lemmas; the failure of the L² estimate for d = 3.
Searches: citation lists of the three main papers in two indices, arXiv, Hexagon, web (21–22 December 2026), eight searches in all; for d = 3 five of them, by four readers (01:29, 01:36, 02:00, 02:05 and 02:31 PT, 22 December).

## What stays open
Nothing of the four questions. For d ≥ 4 and 2(d+1)/(d+3) ≤ p < 2d/(d+1) all proofs that we know use the method of the manuscript of N158; for d = 3 see "Second source" above.

## Outdated statements elsewhere
No paper of the project mentions these problems. The sheet N158 needs no change. With this record two sentences on the sheet N157 were changed (the inequality for d = 3 and arbitrary coefficients), and the dated lines and notes in `catalog/openness/E2_approx_fourier.md` (P065-Q1, P065-Q2), `ATT_attributed.md`, `catalog/papers/P065.md`, `catalog/attributed/hns-endpoint-local-smoothing.md`, `catalog/ATTRIBUTED_INDEX.md` and `CATALOG.md`.

Recorded on the sheets N157 (solved), N159, N160, N219 (partial) at 00:42 PT; N159, N160, N219 changed to solved at 04:12 PT, 22 December 2026. All four sheets and their index texts were revised at 16:12 PT, 22 December 2026 (Verdict III; dependence on the preprints of others in the first lines; credit for d ≥ 4).
