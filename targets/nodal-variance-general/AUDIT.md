Curated by Paata Ivanisvili

# AUDIT — target `nodal-variance-general` (N094; N225, Question 2)

This file has one part for each record. Part N225 concerns the supplement `constructor_A3.md`; part N094 concerns `constructor_A_v2.md` and `constructor_A2_v2.md`.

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

---

# Part N094 — variance of the number of nodal components on closed manifolds

**Problem.** N094 (catalog id P100-Q2). F. Nazarov, M. Sodin, J. Math. Phys. Anal. Geom. 12 (2016), §1.5.2: "Finding an asymptotic formula (or even a decent estimate) for the variance of the total number of nodal components in such regimes remains an open problem." ("Such regimes": tame Gaussian ensembles on a compact manifold X with n_∞(X) > 0.)

## Files (md5 at the time of the record, 22 December 2026, 06:03 PT)
- [I] = `constructor_A_v2.md` a669ca68f35bb29618e18213a7849272 (with "Errata after the audit"; the audited version was 0201ecd6298b003a51612aaa080c7412, 04:46 PT; nothing else was changed)
- [II] = `constructor_A2_v2.md` 3c749f2fffb6e7e61de3b84506330d9f (with "Errata after the audit"; the audited version was 43bff689fae940f7de32876adf176a1f, 04:30 PT; nothing else was changed)
- `audit_hostile_A.md` a3e73e9cb8da5eccdec99930dc1b8f6b (final, 04:57 PT; Part A: [I], version 2; Part B: version 1 of both files), code in `code_audit_A/`
- `audit_hostile_B.md` 234470947bd4f8c87cd987ac5ffdaf0e (final, 04:56 PT; [II]), code in `code_audit_B/`
- `blind_statements_A_v2.md` c9a6f6eaed02f733ff01f82bbd6f3e0d (both reconstructions were made from the version 5ad03d4f753cd9ed40591afa9edc55d2; since then only group III, for the supplement, was added); `blind_reconstruction_A.md` 2e5414af2ddbeccab709b71cc8275842 (final, 05:19 PT; group I), code in `code_blind_A/`; `blind_reconstruction_B.md` a0e78c0d7089e7984031dbd125b8f34f (final, 05:51 PT; group II), code in `code_blind_B/`
- First versions, no longer used: `constructor_A.md`, `constructor_A2.md`, `blind_statements_A.md`
- Quoted verified files: `targets/bandlimited-variance-upper/constructor_A.md`, `targets/bandlimited-variance/constructor_A.md`, `targets/bandlimited-variance-lebesgue/`, `targets/algebraic-variance-limit/`, `targets/kostlan-variance-limit/`, `targets/nodal-variance-lower/constructor_A5.md`, `constructor_A7.md` (lemmas on Hilbert spaces)

## Claims, and where they stand on the sheet
| Sheet N094 | File | Content |
|---|---|---|
| Theorem 1 | [I] Theorem 1; [II] Theorem 7 | Var N(f_L) ≤ C B_L L^m with the Bessel constant B_L; ≤ C L^(2m−min(β,m)) for correlations of order (1+Ld)^(−β) (a logarithm if β = m); ≤ C T^(2m)/D_T for D_T eigenfunctions |
| Theorem 2 | [I] Theorem 2 | Var N(f_L) ~ σ²L^m, 0 < σ² < ∞, and central limit theorem, if B_L is bounded, the correlations are uniformly square integrable at large distances and the local limits have a spectral measure bounded below on some open set; nodal domains; finite coverings |
| Theorem 3(a), (b) | [I] Corollary 4 | Kostlan's ensemble; random real algebraic hypersurfaces |
| Theorem 3(c) | [I] Corollary 5 | spectral multipliers of bounded variation, band-limited ensembles with sharp cut-offs, on every closed connected manifold |
| Theorem 3(d) | [I] Corollary 6 | random trigonometric polynomials, frequencies in dilates of a symmetric Jordan measurable set |
| Theorem 4 | [II] Theorem 6 | all tame ensembles: o(L^(2m)); no better rate; infinite variance possible for m ≥ 4 |
| Theorem 5 | [II] Theorem 8 | Var N(f_L) ≥ c/∬K_L² |
| Theorem 6 | [II] Corollaries 9, 10, 11 | spectral windows, monochromatic windows included; spherical harmonics on S^m; arithmetic random waves, m ≥ 5 |
| Proposition 7 | [I] Theorem 3 | a saddle at the level 0 does not join two unbounded components |
| (N225, item (19)) | [II] Theorem 12 | stationary fields on ℝ^m: Var N(R) ≤ C R^m for bounded densities (contained in Theorem C of N225), ≤ C R^(m+1) for waves with a bounded density on the sphere |

## Verdict (22 December 2026, 06:03 PT): VERIFIED
| Statement | Hostile audit | Blind reconstruction, level 1 |
|---|---|---|
| [I] Theorem 1 | VALID (A) | VALID, own proof (A, V1; again B, Section 2) |
| [I] Theorem 2 | VALID (A) | VALID, own proof; the decorrelation of distant pairs by the Gaussian Poincaré inequality (A, V2) |
| [I] Theorem 3 | VALID (A) | VALID, own proof (A, V3). A third proof, at every level: `blind_reconstruction_A3.md`, Section 6 |
| [I] Corollaries 4–6, remark on (S3)(ii) | VALID (A) | VALID, own verification of the hypotheses (A, V4) |
| σ² > 0 | VALID, from [II] Theorem 8(c) (A.3.7; B) | VALID, own proof independent of group II (A, V5); from Theorem 8 (B, 7.6) |
| [II] Theorem 6(a), (b), (c) | VALID (B) | VALID, own proofs (B, Section 5) |
| [II] Theorem 7 | VALID (B) | VALID (B, Section 3) |
| [II] Theorem 8 | (a), (c) VALID, (b) VALID WITH FIX F1 (B) | VALID, own proof by a different method, in a robust form, Theorem 8′ (B, Sections 6, 7) |
| [II] Corollaries 9–11 | VALID (B) | VALID (B, Section 8) |
| [II] Theorem 12(b), (c) | VALID (B) | VALID, own proof without the covariance formula (B, Section 4) |

*Fixes.* All applied on the sheet; those that concern the text of the files are in their errata.
- **G1, G2** (audit A, proposed sheet text only): χ must not be zero almost everywhere; "uniformly square integrable" is defined by the formula (S3)(ii).
- **F1** (audit B, Theorem 8(b)): applied in the second form that the auditor offers. The hypothesis is liminf R^(−m) E N_R(F_p) > 0; no condition on atoms is needed. The blind reconstruction B has the same version.
- **F2** (audit B, waves F_a of N225 (13)): "in squares", with the reason; used in the text for N225.
- Wish of the blind reconstruction A for Corollary 4(b): the normalisation of the curvature metric is stated on the sheet ((i/2)R^h(·,J·); round metric for Kostlan's ensemble).
- Correction by the recorder: in the references of [II] the paper of Pommerenke has the pages 227–257.

*Differences between the sheet and the files.*
- Theorem 4(a), second alternative: the sheet assumes the kernels in C^{3,3} and (S2), as in Section 5.3 of `blind_reconstruction_B.md`; [II] assumes C^{k,k}, k = ⌊m/2⌋+2, and obtains more, B_L = o(L^m). The proof of the weaker assumption was read by its author and by the recorder.
- The example for Theorem 4(b) that is described on the sheet, f_L(x) = h_M(nx), is that of the blind reconstruction B (Section 5.4); the one of [II] (a plane wave with a small random amplitude) is mentioned.
- For bounded windows the local kernels need not converge; so the lower bound of Theorem 6(a) uses Theorem 8(a) of [II] (Theorem 8′ of the blind reconstruction B), not the form printed as Theorem 5. The sheet says so.

*Two points raised by the blind reconstruction B, compared with the text of [II].*
- Corollary 9: (S4) fails in general for bounded w_T, so Theorem 8(b) cannot be used. [II], Section 8, does not use it. It applies Theorem 8(a), whose hypotheses (M1), (M2) ask only that the conditioned local fields are close to one of finitely many patterns with positive probability and that pairs of points are non-degenerate. Both follow from the uniform closeness of the local kernels to the compact family k_θ, 0 ≤ θ = w/T ≤ 1/2 (Lemmas 8.1, 8.2), for w ≥ w_* and T ≥ T_0. Correct; no change needed.
- Corollary 10: on the sphere the two-point hypothesis fails at antipodal points. [II], Section 9, works on ℝP^m, with f_n as a section of a real line bundle (for odd n not trivial), and with the count N_π for the double cover S^m → ℝP^m. Correct; no change needed. The sheet now says this explicitly.

*Dependence.* The lower bounds (Theorem 5, lower halves of Theorem 6), Theorem 4(b), (c), the first alternative of 4(a), and Theorem 12 of [II] do not use Theorem 1. Theorem 2 uses Proposition 7. If a check found a gap in Proposition 7, Theorem 2 would still hold for all ensembles with smooth local limits whose spectral density is positive near 0 (by Severo's uniqueness theorem), and Theorems 1, 4, 5, 6 would not be affected.

*Third reading* by the recorder (author of `audit_hostile_A3.md` and of part N225): [I], [II], Part A of audit A, audit B and both reconstructions were read completely. Followed step by step: [I] Sections 4 and 7–10; [II] Sections 2–4 and 6–9; blind A, V1, V2 and V5; blind B, Sections 5–8. The two proofs of Proposition 7 ([I], Section 11; blind A, V3) were read with care. No error found, except the page numbers above.

*Numerics* (evidence only): gradient formula and variance identity; decay of the probability of joining saddles for three spectra; variance constants for all degrees ≤ L on S² and for |k| ≤ L on T² agree within the errors; factor 2 in the example that shows that (S3)(ii) is needed (`code_audit_A/`); mean number of components with a plane wave of given amplitude, Bessel constants (`code_audit_B/`).

## Known and new
- Known: for stationary fields on ℝ^m with integrable covariance the variance asymptotics (Beliaev–McAuley–Muirhead, Ann. Probab. 52 (2024), Ann. Inst. H. Poincaré Probab. Stat. 61 (2025)) and the central limit theorem (the same, 2024; McAuley, arXiv:2601.04002v2). McAuley names manifolds as a possible extension. For closed manifolds in the literature: the lower bound L^σ for isotropic ensembles on S² (Nazarov–Sodin 2020) and what follows from concentration for Laplace eigenfunctions.
- Known from this project (items (1)–(10) of the sheet): the limits of the variance for Kostlan's ensemble and for real algebraic hypersurfaces, volume-order lower bounds for trigonometric and band-limited ensembles, upper bounds there with a gap, the lower bound for isotropic ensembles on S².
- New as far as we can tell: Theorems 1–6 and Proposition 7 (both audits). Searches: audit A, A.7; audit B, Section 5; blind reconstruction A, V7.

## What stays open; status of N094
- **N094 is recorded as solved in the sense of the source.** Reasons (audit A, A.6; the recorder read the source again and agrees): the source asks for "an asymptotic formula (or even a decent estimate)". The formula, with a central limit theorem, is proved for both ensembles that the source gives as examples and for a class that contains the usual ensembles with a bounded spectral density. For the whole class of tame ensembles it is proved that no formula in terms of the local limits exists and that nothing better than o(L^(2m)) is true. For random spherical harmonics and monochromatic windows there are two-sided power bounds. The first lines of the sheet name the hypotheses and this scope.
- A stricter reader may ask for the exact order for every natural tame ensemble, spherical harmonics included. In this reading the answer would be partial. Spherical harmonics on S² are a separate problem of the collection (N096, open).
- Also recorded with this part: N096 (bounds for spherical harmonics on S^m and for monochromatic windows) and N225 (item (19), from Theorem 12(c)). Both stay partial.
- Open: the exact order if B_L is unbounded (spherical harmonics, monochromatic windows and windows of length o(T), arithmetic random waves); a rate in Theorem 2, effective constants, values of the constants; a lower bound without the condition on pairs of points; the smoothness that is needed in Theorem 4(a).

