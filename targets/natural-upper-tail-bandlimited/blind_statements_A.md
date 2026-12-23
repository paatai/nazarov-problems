Curated by Paata Ivanisvili.

# Blind reconstruction A — statements-only brief (target `natural-upper-tail-bandlimited`, problem N095)

You are a BLIND RECONSTRUCTOR at level 1: you get the hypotheses and the claimed conclusions only. Prove or refute the claims
below independently, with your own complete proofs.

**Allowed reading:**
- this brief and `targets/ROLES.md`;
- the problem sheet `problems/N095-*/problem.tex`;
- these verified reports, which you may quote by statement number after checking the hypotheses: `targets/bandlimited-upper-tail/constructor_A.md`, `targets/bandlimited-lower-tail/constructor_A.md`,
  `targets/trig-upper-tail/constructor_A.md`, `targets/kostlan-lower-tail/constructor_A.md`, `targets/nodal-concentration-bf/constructor_B.md`;
- the literature (Nazarov–Sodin 2009, 2016, 2020; Adler–Taylor; Azaïs–Wschebor; Milnor 1964; Hermite and Kergin interpolation; Paley–Wiener spaces; anything else in print). Keep third-party sources in /tmp.

**Forbidden:**
- every other file in `targets/natural-upper-tail-bandlimited/` (constructor report, code, audits, `AUDIT.md`);
- `targets/NATURAL_SPEED_BRIEF.md` and all files in `targets/natural-upper-tail-bf/`, `targets/natural-upper-tail-kostlan/`, `targets/natural-upper-tail-tube/`;
- every other folder under `targets/`; `STATE.md`, `PROGRESS.md`, planning notes and briefs in `targets/`, and the git history of this target.

**Write only** `targets/natural-upper-tail-bandlimited/blind_reconstruction_A.md` and code in `targets/natural-upper-tail-bandlimited/code_blind_A/`.

## Setting
m ≥ 2, T ≥ 1; N(f) is the number of connected components of the zero set of f.
- **(T) Torus.** 𝕋^m = ℝ^m/2πℤ^m; f_T(x) = T^{−m/2}Σ_{k∈ℤ^m} g_T(k)^{1/2}ζ_ke^{ik·x}, ζ_{−k} = \bar ζ_k, ζ_0 real N(0,1), ζ_k standard complex Gaussian, independent up to k ↔ −k. Hypothesis (E_T): g_T is even, 0 ≤ g_T ≤ g_+, g_T(k) = 0 for |k| > Λ_0T,
  and g_T(k) ≥ g_− > 0 for |k − Tξ_0| ≤ δ_0T, with fixed Λ_0, g_±, δ_0 and a point ξ_0 that may depend on T. (Flat coefficients on a cube, a ball or an annulus are examples.)
- **(S) Sphere.** f_T = T^{−m/2}Σ_ℓ g_T(ℓ)^{1/2}Σ_k ξ_{ℓ,k}Y_{ℓ,k} on 𝕊^m, (Y_{ℓ,k})_k a real orthonormal basis of the spherical harmonics of degree ℓ, ξ_{ℓ,k} independent N(0,1); g_T ≤ g_+, g_T(ℓ) = 0 for ℓ > T, g_T(ℓ) ≥ g_− > 0 for α_1T ≤ ℓ ≤ α_2T, 0 ≤ α_1 < α_2 ≤ 1 fixed.
- **(R) Euclidean space.** F is a centred stationary Gaussian field on ℝ^m with an even spectral density ρ ≤ g_+, ρ = 0 outside the ball of radius Λ_0, ρ ≥ g_− > 0 on some ball of radius δ_0.
Peaks: in every nodal domain (component of the complement of the zero set; in case (R), those contained in [0,R]^m) choose a point where |f| attains its maximum over the closure. In natural units (lengths multiplied by T in cases (T), (S)) a *unit cell* is a set contained in a ball of radius 1,
V is the total volume (≍ T^m, resp. R^m), and κ_a is the number of peaks in the cell a. ℙ* is outer probability.

## Claims
**P1 (torus).** For every ε ∈ (0,1] there are c, C > 0 depending only on ε, m, Λ_0, g_±, δ_0 with ℙ{N(f_T) ≥ 𝔼N(f_T) + εT^m} ≤ Ce^{−cT²} for all T ≥ 1 and all g_T with (E_T). For m = 2 this is the natural speed.

**P2 (torus, constants).** For flat coefficients on the cube, the ball, or the annulus, and for g_T(k) = g(k/T) with g ≥ 0 even, bounded, compactly supported, almost everywhere continuous and bounded below on some ball:
ℙ{N(f_T) > (ν+ε)vol(𝕋^m)T^m} ≤ Ce^{−cT²}, ν the Nazarov–Sodin constant of the limit field.

**P3 (sphere).** The statement of P1 for the ensembles (S); in particular for random band-limited functions with band αT ≤ (−Δ)^{1/2} ≤ T, 0 ≤ α < 1, with constant ν_α, and for the number of nodal domains.

**P4 (Euclidean space).** Under (R), ℙ{N(F; [0,R]^m) > (ν+ε)R^m} ≤ Ce^{−cR²} for R ≥ 1.

**P5 (core estimate; joint tails).** Let 𝒞 be a partition into at most CV unit cells. (i) For every η > 0 there are M_0, c, C, T_0 with ℙ*{Σ_a(κ_a − M_0)_+ ≥ ηV} ≤ C exp(−cV^{2/m}) for T ≥ T_0 (resp. R ≥ T_0). (ii) If m = 2, ℙ*{κ_a ≥ n_a for all a ∈ ℬ} ≤ Π_{a∈ℬ}Ce^{−cn_a}
for every ℬ ⊂ 𝒞, all integers n_a ≥ 1 and T ≥ T_0. (A version for cells at mutual distance at least a constant is enough for P1–P4; say what you prove.)

**P6 (two-sided).** With the verified lower tails (sheet items (13) for trigonometric ensembles and (19) for band-limited ensembles), for m = 2 the count concentrates at the natural speed T² in both directions, for the ensembles covered by those items.

**P7 (literature).** P1–P5 are not in print; before, the upper tail for these ensembles was known at speed T only (sheet items on trigonometric and band-limited ensembles, (24)). Check this.

## What to deliver
- For each claim: VALID (with your own complete proof), INVALID (with the failing step or a counterexample), or NOT RECONSTRUCTED (with the precise missing step). Order of priority: P5 for the torus and m = 2, P1 for m = 2, P5 and P1 for m ≥ 3, P2, P3, P4, P6, P7.
- Partial success is useful: if you prove only P1 for flat coefficients on the cube and m = 2, say so.
- Constants are not to be chased.
- For every imported result, state it with its exact hypotheses and check them, with the numbering of the version you read.
- Numerics in `code_blind_A/` are welcome as evidence, never as proof (at most 2 cores, `nice -n 10`).
