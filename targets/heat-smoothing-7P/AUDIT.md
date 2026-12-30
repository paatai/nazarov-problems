Curated by Paata Ivanisvili

# AUDIT — target `heat-smoothing-7P` (N213, an entropy inequality for the Schrödinger group, and a duality functional whose convexity would imply the conjecture but is false; 30 December 2026, PT)

**Question.** N213: is there for p > 2 a constant c_p > 0 with ‖e^{−tN}f‖_p ≤ e^{−c_pdt}‖f‖_p for all n, d and all real f on the Hamming cube without Walsh terms of degree less than d?

## Verdict (30 December 2026): Theorems 1 to 4 VERIFIED; the conjecture of the text is REFUTED for every p > 2. The question of N213 is NOT answered: N213 stays **partial**

What it gives for N213: a negative result on a method. For α = 1 − 2/p let M_f(σ) = log sup{E f(P_σu)^αP_σv : u ≥ 0, ‖u‖_2 = ‖v‖_2 = 1}. Convexity of M_f for all f of tail level d would give the conjecture for all p > 2 with the best constant 2/p. It holds for f ≥ 0, but it is false for f = x_1⋯x_m, for every p > 2 and all large m (p = 4: m = 6). The inequality M_f(σ) ≤ log‖f‖_p − dσ, the only consequence of convexity that is needed, is false for these f as well. Side result: a sharp entropy inequality for the free Schrödinger evolution. It has no direct consequence for the cube.

## Claims and checks
Audited text: `constructor_P.md`, md5 304d13131928498f41028d49c25ddede (frozen 08:50 PT). The blind reader had only `blind_statements_P.md` (S1–S5).

| Claim | Hostile audit (08:53–10:58 PT) | Blind reconstruction (08:56–11:01 PT) |
|---|---|---|
| **Theorem 1** / S1: ∫S_τσ/(π(σ²+τ²))dτ ≤ S_0 + n log(1+4σ‖∇R‖²/n) ≤ S_0 + 4σ‖∇R‖², equality in the first inequality for real Gaussians | VALID WITH FIXES (F1, F2, cosmetic); Step 1 derived a second time | PROVED, level 1, by another arrangement (Gauss space, no entropy power inequality) |
| **Theorem 2** / S2: in flat space the constant is at most 1/(p−1) | VALID WITH FIXES (F3) | PROVED, level 1, by another proof |
| **Theorem 3** / S3: convexity of M_f implies (SC) and E\|f\|^{p−2}fNf ≥ (2d/p)E\|f\|^p | VALID as an implication; its hypothesis is false in general | PROVED, level 1 |
| **Theorem 4(a)** / S4: M_f is convex for f ≥ 0 | VALID | PROVED, level 1, by another proof (joint convexity in weights) |
| **Theorem 4(b), (c)** / S5: formulas for M_f′(0), M_f″(0) ≥ 0, M_f‴(0) | VALID (also 60 digits) | PROVED, level 1 |
| **Conjecture 5**: M_f is convex for all real f | **FALSE for every p in (2, ∞)**: Proposition C, f = x_1⋯x_m | not proved, not refuted by himself (numerical search with at most 6 points). After he was told the functions of Proposition C: checked, and proved again with the best v (6.4) |

**Third reading (integrator).** I derived Theorem 1 and Proposition C again completely, and read the other proofs in both reports against each other. No gap. Programs of mine: `code_integrator/` (Proposition C on all 256 points for p = 4, m = 8; Theorem 1 in dimension one; the formulas used in the paper).

**Independent refutation by the constructor.** At 10:27 PT, before the audit was finished, the constructor refuted Conjecture 5 himself (Section 5a of his later text, md5 48df6a1ace68c219f7fc301d95e49eb4): functions of one variable in Gauss space, cos(ξx) and cosh(βx), and the central limit theorem. This proof was not audited at the time of this record and is not used here. (It is Proposition 6 of the second text and has both checks now, see part P2 at the end.)

## Fixes of the hostile audit, all carried out in `constructor_P_v2.md` (marked [F1] … [F7])
F1 (I6) growth of Φ in Step 1 of Theorem 1 · F2 (I7) Costa's theorem at time 0 · F3 (I3) Lemma 2.1: the Phragmén–Lindelöf principle with the right reason · F4 (I1) Conjecture 5 deleted, Proposition C with its proof inserted, last sentence of Theorem 3(b), title and status lines · F5 (I2) the table of numerical tests: the tests missed all counterexamples, and one row was wrong · F6 (I4) remark at the end of Section 4 · F7 (I8) the paragraph "Meaning for N213" is heuristic · I5: Theorem 2 is not new, see `targets/heat-smoothing-7W` and item (xii) of the sheet. No statement of a theorem was changed.

## The paper `paper/heat-smoothing-duality-functional` (version 1.0, final after two paper audits): which proof comes from where
| Place in the paper | Source |
|---|---|
| Theorem 1.1, first step (Lemmas 2.2, 2.3) | constructor, Steps 1 and 2 |
| Theorem 1.1, second step (Lemma 2.4) | **new arrangement by the integrator**: the bound (B) of the blind reader (Prop. 4.A), written in flat space with a free real number a in place of his free Gaussian width v. It gives the logarithmic bound directly and needs no theorem on entropy powers. Numerical check: `check_step3.py`. The constructor's proof with Costa's theorem is in Remark 2.5(2) |
| Theorem 1.2 (Wehrl entropy, exact form, with the change of variables for complex width) | the fact is in the hostile audit, 4.3; the exact constants by the integrator; check: `check_wehrl.py` |
| Corollary 1.3 (Gauss space) | blind reader, Prop. 4.A; here derived from Theorem 1.1; check: `check_gauss.py` |
| Lemma 3.1, Proposition 3.2 | constructor and blind reader; the pointwise inequality (3.1) is the blind reader's (shorter) |
| Theorem 1.4(a) | constructor (shorter than the blind proof); the reduction in Remark 3.4 is the blind reader's |
| Theorem 1.4(b), Proposition 3.5 | blind reader's coordinates (cleaner), the maximization at the end is shortened by the integrator |
| Theorem 1.4(c), Proposition 3.6 | functions: hostile auditor; constant L_m: blind reader; the proof that L_m → ∞ (dominated convergence in place of Darboux' method): integrator; exact values: `table_L.py`. For p ≥ 6 and all m ≥ 5 (end of Section 3.5, new in version 1.0): paper auditor 2, derived again by paper auditor 1 |
| **Theorem 1.4(d)**: M_f(σ) ≥ −C_α√(mσ) for f = x_1⋯x_m, 1/m ≤ σ ≤ 1 | hostile audit, 2.7 ("Other u"); derived again by the integrator, also for m ≡ 2 mod 4; check: `check_stretched.py`. Odd m (new in version 1.0): paper auditor 2, derived again by paper auditor 1 |
| **Proposition 1.5**: a weak decay of M_f is equivalent to the conjecture | hostile audit, 2.8; derived again by the integrator |
| Remark 3.3: (SC) is true in Gauss space | integrator, from Theorem 1.1(b) of `paper/heat-smoothing-gauss-space` |

**Not on the sheet:** the last three rows, the exact form of Theorem 1.2 and the new arrangement of Lemma 2.4. They had fewer than two readers in this target. Both paper audits (30 December 2026) derived them again and found them correct. (The sheet has one sentence of this kind: that the entropy in the proof of Theorem 1 is a Wehrl entropy; source: hostile audit, 4.3, and integrator.)

## Not used
- Theorem 2 is not in the paper: its result is in `paper/heat-smoothing-gauss-space`, Theorem 1.2(c). Its two proofs here (Lemma 2.1 of the text, Lemma 5.A of the blind report) are further proofs.
- Theorem 4(c) (third derivative) is proved in `constructor_P_v2.md` and in the blind report, but not used in the paper.
- Additions of the hostile auditor with one reader only: failure of convexity for α = 1 on {−1,1}² (1.7, certificate in rational arithmetic), local convexity near homogeneous ±1-valued functions (2.3), zero-free functions u (2.4), the case α = 1 without active constraint (2.5). They need their own check.
- Not checked by anybody: the working notes of the constructor (not in this folder), remarks (a) and (b) after Theorem 2, the paragraph "Meaning for N213" (heuristic).

## Open
- The conjecture on the cube for p > 2, with any constant.
- (SC): E RNR + αE|R|N|R| ≥ dE R² for R = |f|^{p/2}sgn f, f of tail level d. It would give the best constant 2/p. It is not refuted; for f = x_1⋯x_m it is an equality; numerical tests of the constructor (n ≤ 6, and symmetric f up to n = 64) show no violation, but such tests did not show the failure of Conjecture 5 either.

## Credits
Theorem 1: no earlier source found (searches of the hostile auditor and of the integrator, 30 December 2026). Related: Wehrl 1979; Lieb 1978 and Carlen 1991 (minimum of the Wehrl entropy at a fixed width); Frank 2023; Hirschman 1957 and Beckner 1975 (entropic uncertainty, a different inequality); Grabowski 1981, 1986 and Garbaczewski 2005 (growth of the position entropy); Costa 1985. Bibliographic data were checked in the Crossref data base; opened: the arXiv version of Frank and of Garbaczewski, the abstract pages of Carlen, Lieb, Costa. Theorem 2: see `targets/heat-smoothing-7W`. The upper bound 2/p for the constant on the cube: Cortooms (preprint, Theorem 5). M_f and the counterexample: no earlier source known.

## Files
| File | md5 |
|---|---|
| `constructor_P.md` (audited version) | 304d13131928498f41028d49c25ddede |
| `constructor_P_v2.md` (with the fixes) | be00c43ec99715d3ec3c854322b0abd4 |
| `audit_hostile_P.md` | 897554aa21831d653c8ce6da8f12ed39 |
| `blind_reconstruction_P.md` | 8ee06515a476d0dc26d293fe240b06ce |
| `blind_statements_P.md` (the input of the blind reader) | d0fef2d991c13abdf0b5dd43e00624b3 |
| `code_P/` | programs of the constructor that the text names; his tests missed the failure of Conjecture 5 for n ≤ 6 (`refute_CVXM*.py` belong to his later refutation); no proof uses them |
| `code_audit_P/` | programs of the hostile auditor; `two_atoms.py` (Proposition C) and `certificate_alpha1.py` were run again by the integrator, same result |
| `code_blind_P/` | programs of the blind reader; `check_counterexample.py` was run again, same result |
| `code_integrator/` | checks of the integrator, with outputs |

All checks were made by automated readers, not by human referees.

## Times (30 December 2026, PT)
Text frozen 08:50; hostile audit 08:53–10:58; blind reconstruction 08:56–11:01; integration 11:26–12:01.

# Part P2: the second text of the same author (30 December 2026, afternoon)
**Verdict: VERIFIED (all theorems); the conjecture of N213 is NOT proved, and the text does not claim it. N213 stays partial.**
Audited text: `constructor_P2.md`, md5 c442b7f11aa2d5d975b7b93aef23d64f. It contains Theorems 1 to 4 of the first text again; new are Proposition 6, Theorems 7 to 9, Proposition 10 and Lemma 11. The blind reader had only `blind_statements_P2.md`, in the version with two optional hints (for S1 and S6), which he had read before they were removed; so S1 and S6 are at level 2.

| Claim | Hostile audit (14:08–15:09 PT) | Blind reconstruction (14:08–14:34 PT) |
|---|---|---|
| Theorem 1 / S1 (entropy inequality) | VALID | PROVED, level 2 |
| Theorem 2 / S2 (constant 1/(p−1) in flat space) | VALID WITH FIXES (F1) | PROVED, level 1, with explicit functions \|x\|^{2m}·(Bessel function) |
| Theorem 3, 4 / S3 to S5 | VALID (F2 wording, F3 one normalisation) | PROVED, level 1 |
| **Proposition 6** / S6: M_f is not convex for 0 < α < 1 | VALID, also with explicit functions; the weaker statement "with errors" is refuted as well (F2) | PROVED, level 2, by another argument |
| **Theorem 7** / S7: the cube is a special case of matrix-valued flat space | VALID; the embedding is known (Lust-Piquard; Ben Efraim and Lust-Piquard; Junge, Mei and Parcet) | PROVED, level 1 |
| **Theorems 8, 9** / S8, S9: for p = 4 two (three) functions of four variables with positivity properties would give the full rate | VALID as implications | PROVED as implications, level 1 |
| **Proposition 10** / S10: such functions cannot be real-analytic up to 0 | VALID | PROVED, level 1 (with c ≤ s_0) |
| **Lemma 11** / S11 | VALID | PROVED, level 1 |
| **Conjecture 5** (convexity of M_f) | **REFUTED** for 0 < α < 1 | refuted by S6 |
| numerical values in Sections 7 and 8 | **TO BE CORRECTED** (F4, F5) | not in the statements |

**Third reading (integrator).** I read all proofs and derived the identities behind Theorems 7 to 9 and Lemma 11 again; `code_integrator/check_P2.py` tests them with random matrices, and Proposition 6 with an explicit function (p = 4, d = 40). No gap.
**Fixes**, all carried out in `constructor_P2_v2.md` (marked [F1] to [F6]): F1 the Phragmén–Lindelöf step in Lemma 2.1 · F2 title, Section 3, Conjecture 5: the convexity is false, Proposition 6 stands behind Theorem 3, the version with errors is false, too · F3 normalisation in Theorem 4(b) · F4 table of values for Theorems 8 and 9: four values were too large, three not optimal, the explicit β is not a pattern · F5 the upper bounds of Section 8 hold for analytic certificates only · F6 growth of Φ, n ≥ 2, unbounded u, references, marks at what rests on the notes.
**What it means for N213.** Theorems 7 to 9 reduce p = 4 on the cube to a positivity problem for functions of four variables. The numerical evidence is mixed: the values go down when more levels are added, and no bound that is uniform in the number of levels is known, not even numerically. So the reduction is not on the sheet; it stands in full in `constructor_P2_v2.md`, Sections 6 and 7.
**Few readers:** the stronger form of Theorems 8 and 9 with one more function was found by the hostile auditor and derived again by the integrator (two readers); all his numerical values have one reader.

| File | md5 | |
|---|---|---|
| `constructor_P2.md` | c442b7f11aa2d5d975b7b93aef23d64f | audited version |
| `constructor_P2_v2.md` | eb670660b54a09234a90837aa19d215c | with the fixes F1 to F6 |
| `audit_hostile_P2.md` | 0e029eb2ccce5845e8424fcc68da5412 | hostile audit |
| `blind_reconstruction_P2.md` | d6f7752976d6711fe6f983dba32a9cb5 | blind reconstruction |
| `blind_statements_P2.md` | 95d7cc050d20b08b3e87e273cb62c109 | the file that the blind reader read first, with two hints |
| `code_P2/` | – | two programs of the author that the text names |
| `code_audit_P2/`, `code_blind_P2/` | – | programs of the readers |
| `code_integrator/check_P2.py`, `.out` | – | check of the integrator |

## Recorded
30 December 2026, 12:08 PT. Published in commit 4d924857a (12:04 PT). Entered: `problems.yaml` (N213; its target stays `heat-smoothing-7W`), `catalog/openness/G_prob_comb.md` (P125-Q2), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. N213 stays **partial**, literature status PARTIALLY SOLVED; no count changed.

Added at 14:07 PT: the paper `heat-smoothing-duality-functional` is final since commit 10ea50e94 (13:19 PT; version 1.0, two independent paper audits). Entered: `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. N213 stays **partial**; no count changed.

Part P2: 30 December 2026, 15:55 PT. Published at 15:50 PT in commit 0ba36fc9c. Entered: `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`; the text is not on the sheet and not in `problems.yaml`. N213 stays **partial**; no count changed.
