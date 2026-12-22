Curated by Paata Ivanisvili

# AUDIT — target `nodal-variance-general` (N094; N225, Question 2)

This file has one part for each record. Part N225 concerns the supplement `constructor_A3.md`. A part N094 for `constructor_A_v2.md` and `constructor_A2_v2.md` is added when these files are recorded.

---

# Part N225 — stationary fields on ℝ^m with a bounded spectral density (Question 2 of Sodin's lecture notes)

**Problem.** N225 (catalog id ATT-nazarov-sodin-nodal-component-questions), Question 2: "Find the asymptotics of the variance of N(R;F) as R → ∞. It is likely that under some assumptions, similar to those of Theorem 1, the variance of the random variable N(R;F) also grows as vol B(R)."

## Files (md5 at the time of the record, 22 December 2026, 05:35 PT)
- `constructor_A3.md` 7211ad4da4f73363546c35bbd3f26703 (with the section "Errata after the audit"; the audited version was 8b9fb5b21f0bfe981418fbf254b2911a, 04:56 PT; nothing else was changed)
- `audit_hostile_A3.md` 57f72ef8d62ea3fb3e2b46753eea8dec (final, 05:27 PT), code and output in `code_audit_A3/`
- `blind_statements_A3.md` 66d3802d8baf58ba4ec2e7c8ef63e3c4, `blind_reconstruction_A3.md` c418184f169e92fea6c7f8a2eb378a7b (05:31 PT), code in `code_blind_A3/`
- Quoted: `constructor_A_v2.md` = [I], `constructor_A2_v2.md` = [II] (same folder, with their own checks); Theorem B of the sheet N225 (`targets/nodal-variance-lower/AUDIT.md`, part F, verified); D. Beliaev, M. McAuley, S. Muirhead, Ann. Inst. H. Poincaré Probab. Stat. 61 (2025), 713–745 (= BMM)

## Claims
F ≢ 0 is a centred stationary Gaussian field on ℝ^m, m ≥ 2, with C³ paths and finite Bessel constant, for instance with a spectral density ρ with Σ_{z∈ℤ^m} sup_{z+[0,1]^m} ρ < ∞. (O): ρ is bounded below on some open set. N_R is the number of the components of {F = ℓ}, or of {F ≥ ℓ}, contained in the open cube of side R.
- **Theorem 13** (constructor; under (O), in cubes). (a) Var N_R = c² Var ∫F + σ_o² R^m + o(R^m), of exact order R^m, at every level. (b) Central limit theorem. (c) For the nodal set c = 0; if c = 0 or if ρ has a limit at 0, then R^(−m) Var N_R → σ² ∈ (0,∞). (d) For the nodal set σ² is the constant of Theorem 2 of [I].
- **Corollary 14.** The constants in Theorem 2 of [I] are limiting variances per unit volume in cubes.
- **S1.** For (a)–(c) no statement on unbounded components is needed (Proposition 3 of the constructor and Theorem 3 of [I] are superfluous): only components contained in a bounded domain are counted, so the change caused by a critical point is the same in all large domains.
- **S2.** (a)–(c) hold without (O).
- **R1.** c = −ν′(ℓ), ν(ℓ) the mean number of components per unit volume: for almost every ℓ; under (O) for every ℓ, and ν ∈ C¹.
- **E1.** (a)–(c) hold in the same form, with the same constants, for the number of components in *balls*. This is the setting of Question 2.

## Verdict (22 December 2026, 05:35 PT): VERIFIED; the extensions S2 and E1 were read by one person only
| Statement | Hostile audit A3 (final 05:27 PT) | Blind reconstruction A3, level 1 (04:47–05:31 PT) |
|---|---|---|
| Theorem 13(a), (b), (c) | VALID | VALID, own complete proof (the central limit theorem by the chaos expansion and the theorems of Nualart–Peccati and Peccati–Tudor) |
| Theorem 13(d), Corollary 14 | VALID, given Theorems 2 and 3 of [I] | VALID |
| S1 | Section 6 | Section 5.4, independently |
| R1 | Section 6 | Section 7, independently |
| S2 | Section 6, with proof | not considered |
| E1 | Section 6, complete proof | not considered |

- On the sheet, Theorem C is stated for cubes and balls and without (O). For cubes and under (O) it has passed both checks. **For balls, and without (O), it rests on the proofs in Section 6 of `audit_hostile_A3.md`, which nobody but their author has read. A second reading of E1 is recommended.** The audit-records line of the sheet says this.
- No fix of substance was needed in `constructor_A3.md`. Editorial corrections F1–F3 are in its errata.
- **Dependence.** With S1, (a)–(c) depend only on BMM (Lemmas 1–3, 10, 11, Theorem 2, Propositions 2, 3; for the variant E1 only on Lemmas 10, 11) and on Theorem B of the sheet. If a check finds a gap in Theorem 3 of [I], they are not affected.
- **Third reading** by the recorder, who is the hostile auditor and opened the reconstruction only after his report was final: read completely. Sections 3–5 and 7 checked line by line, no error found. Its Section 6 is an independent proof, at every level and under (O) only, of Theorem 3 of [I] (Proposition 3 of `constructor_A3.md`): bridges between unbounded components form bi-infinite chains, a Cameron–Martin shift cuts one of them, and mass transport gives a contradiction. Read with care, no error found.
- *Numerics* (`code_audit_A3/`; evidence only): dimension 2, spectral densities constant on a disc and on an annulus, squares of side and discs of diameter 25 to 201. Variance per area converges, with the same values for squares and discs; the regression coefficient of N on ∫F is close to −ν′(ℓ).

## Known and new
- Known: for K ∈ L¹, Var ~ σ²R^m in boxes (BMM, Theorem 3), with σ² > 0 (Theorem B of the sheet; Question 1 of BMM); central limit theorem in boxes for C⁴ paths if sup_{|y−x|≤1}|K(y)| is integrable (M. McAuley, arXiv:2601.04002v2, Theorem 2.3). McAuley: for slower decay "precise asymptotics have not been established".
- New as far as we can tell: Theorem 13 and its extensions, in particular all cases with a non-integrable covariance, for instance ρ = 1 on {α ≤ |ξ| ≤ 1}, and balls.
- Searches: Section 7 of the hostile audit.

## What stays open; status of N225
- For this class of fields Question 2 has the expected answer (volume order, positive constant, central limit theorem), and Question 1 of BMM has the answer yes. A condition of this kind is necessary: for unbounded spectral densities and for singular spectral measures the variance can be larger (items (9), (10), (13) and Theorem A of the sheet).
- **N225 stays partial.** Open: the order of the variance of the nodal count of the random plane wave (between cR and CR^(5/2)), the main case of the lecture notes; unbounded spectral densities in general; Question 5. Question 6 was solved in the literature.

Recorded on the sheet N225 as Theorem C.
