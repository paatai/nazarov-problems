Curated by Paata Ivanisvili.

# Blind reconstruction A — statements-only brief (target `upper-tail-finite-smoothness`, problem(s) N095)

You are a BLIND RECONSTRUCTOR at level 1: you get the hypotheses and the claimed conclusions only. Prove or refute the claims
below independently, with your own complete proofs.

**Allowed reading:** this brief; `targets/ROLES.md`; the problem sheet(s) `problems/N095-*/problem.tex`; `paper/nodal-concentration-bf/main.tex` and `targets/natural-upper-tail-bf/constructor_A.md` (both verified; the Bargmann–Fock case); the literature (keep third-party sources in /tmp, in a folder with a unique name).

**Forbidden:** every other file in `targets/upper-tail-finite-smoothness/` (constructor report, code, audits, `AUDIT.md`); every folder under `targets/` that is not listed above;
`STATE.md`, `PROGRESS.md`, planning notes and briefs in `targets/`; the git history of this target.

**Write only** `targets/upper-tail-finite-smoothness/blind_reconstruction_A.md` and code in `targets/upper-tail-finite-smoothness/code_blind_A/`.

## Setting
F is a real centred stationary Gaussian field on ℝ^m with a spectral density ρ, that is 𝔼F(x)F(y) = ∫e^{i(x−y)·ξ}ρ(ξ)dξ. For an open set U, N(F−ℓ;U) is the number of connected components of {F = ℓ} contained in U; N_S(R;F−ℓ) = N(F−ℓ;RS). The items of the sheet N095 that are already recorded as verified may be used as given.

*Class (S).* m ≥ 2, s > 3m/2 real, and for some constants A ≥ 1, 0 < c_0 ≤ C_0: ρ(ξ) ≤ C_0(1+|ξ|)^{−2s} for a.e. ξ, and ρ(ξ) ≥ c_0|ξ|^{−2s} for a.e. |ξ| ≥ A. Nothing is assumed about lower bounds for |ξ| < A, about the range of dependence, or about decay of correlations.

## Claims
**P1 (upper tail; main claim).** Let F be in the class (S). For every ℓ ∈ ℝ the limit ν(ℓ) = lim_{t→∞}t^{−m}𝔼N(F−ℓ;(0,t)^m) < ∞ exists, and for every bounded open convex S ⊂ ℝ^m with 0 ∈ S and every ε > 0 there are C, c, R_0 > 0 with P{N_S(R;F−ℓ) > (ν(ℓ)+ε)vol(RS)} ≤ Ce^{−cR^m} for R ≥ R_0.
(If you cannot get all s > 3m/2, a proof for large s, or for m = 2, is already useful; say what you prove.)
**P2 (joint exponential tails, no separation).** There are C, c > 0, depending on the law of F but not on ℓ, such that for every finite set 𝒞 ⊂ ℤ^m and all integers κ_a ≥ 1: P*{N*(a+[0,1)^m) ≥ κ_a ∀a ∈ 𝒞} ≤ Π_{a∈𝒞}Ce^{−cκ_a}. Here N*(A) is the number of *peaks* in A (each bounded component Γ of {F = ℓ} has one peak, a point where |F−ℓ| is maximal on the closure of the component of {F ≠ ℓ} adjacent to
Γ from inside), P* is outer probability, and N(F−ℓ;U) ≤ N*(U) for bounded open convex U.
**P3 (the speed is exact).** For every ℓ, S, ε > 0 as in P1 there are C, R_0 with P{N_S(R;F−ℓ) > (ν(ℓ)+ε)vol(RS)} ≥ ¼e^{−CR^m} for R ≥ R_0.
**P4 (finite range).** P1–P3 hold for F = q*W, W white noise, whenever q ∈ L¹∩L² is real and C^{−1}|ξ|^{−s} ≤ |q̂(ξ)| ≤ C|ξ|^{−s} for |ξ| ≥ A, s > 3m/2; for every s > 3m/2 there is such a q with compact support. The planar Matérn fields ρ = c(1+|ξ|²)^{−s}, s > 3, are in the class.
**P5 (literature).** P1 is not in print: for fields of finite smoothness only weaker bounds for the upper tail of the number of nodal components are known. Check this (Nazarov–Sodin 2009, 2016, 2020; Rivera–Vanneuville; Beliaev–Muirhead–Rivera; Beliaev–McAuley–Muirhead; Priya; Gass–Stecconi and other work on moments and tails of the number of zeros or critical points; 2024–2026 preprints).

## What to deliver
- For each claim: VALID (with your own complete proof), INVALID (with the failing step or a counterexample), or NOT RECONSTRUCTED (with the precise missing step). The main claim has priority over the others.
- Partial success is useful: say exactly what is proved (which range of parameters, which special case).
- Constants are not to be chased; any constant with the stated dependence is fine.
- For every imported result, state it with its exact hypotheses and check them, with the numbering of the version you read.
- For the literature claim: search yourself, and name anything in print that contains or implies a claim.
- Numerics in `code_blind_A/` are welcome as evidence, never as proof (at most 1 core, `nice -n 10`).
