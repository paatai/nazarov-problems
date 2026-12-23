Curated by Paata Ivanisvili.

# Blind reconstruction L — statements-only brief (target `natural-upper-tail-bandlimited`, problem N095, part (b))

You are a BLIND RECONSTRUCTOR at level 1 for an extension of verified results: you get the claimed conclusions only.

**Allowed reading:** this brief; `targets/ROLES.md`; `/tmp/work/supp/RULES_SUPP.md`; the problem sheet `problems/N095-*/problem.tex` (items (8), (13), (17), (19), (27), (28)); `targets/natural-upper-tail-bandlimited/constructor_A.md` and `targets/natural-upper-tail-kostlan/constructor_A.md` (both passed a hostile audit and a blind reconstruction; you may use all their statements and proofs, as far as they apply); the literature (third-party sources only in /tmp, in a folder with a unique name).

**Forbidden:** every other file in these two target folders; every other folder under `targets/`; `paper/`; `STATE.md`, `PROGRESS.md`; the git history.

**Write only** `targets/natural-upper-tail-bandlimited/blind_reconstruction_L.md` and code in `targets/natural-upper-tail-bandlimited/code_blind_L/`.

## Setting
m ≥ 2. Ensembles:
- (T) on 𝕋^m = ℝ^m/2πℤ^m: f_T = Σ_k c_k e^{ik·x} as in item (28): c_{−k} = c̄_k, independent up to this relation, circular for k ≠ 0, σ_k² = 𝔼|c_k|² ≤ g_+T^{−m}, σ_k = 0 for |k| > Λ_0T, σ_k² ≥ g_−T^{−m} for all k in some ball of radius δ_0T.
- (S) on 𝕊^m: f_T = Σ_{j≤T}Σ_k c_{j,k}Y_{j,k} as in item (28), with 𝔼c_{j,k}² = σ_j² ≤ g_+T^{−m} and σ_j² ≥ g_−T^{−m} for every integer j ∈ [α_1T, α_2T], 0 ≤ α_1 < α_2 ≤ 1.
- (K) Kostlan's ensemble f_n on 𝕊^m, 𝔼f_n(x)f_n(y) = (x·y)^n.
L = T for (T), (S) and L = √n for (K). N(f−ℓ) is the number of connected components of {f = ℓ}. A *peak* of f−ℓ: one point in every component of {f ≠ ℓ} where |f−ℓ| is maximal on its closure. ℙ* is outer probability. Constants depend only on ε, ℓ, m, R, k_0 and the constants of the ensemble, not on T, n.

## Claims
**L1 (upper tail at every level).** For (T) and (S), every ℓ ∈ ℝ and every ε > 0: ℙ{N(f_T−ℓ) ≥ 𝔼N(f_T−ℓ) + εT^m} ≤ Ce^{−cT²}, T ≥ 1. (On the sheet only ℓ = 0.)
**L2 (lower tail at every level).** For (T) and (S), every ℓ and ε > 0: ℙ{N(f_T−ℓ) ≤ 𝔼N(f_T−ℓ) − εT^m} ≤ Ce^{−cT^m}, T ≥ 1. (On the sheet only ℓ = 0 and only flat coefficients.)
**L3 (joint tails).** For (T), (S) and (K), every ℓ ∈ ℝ, R ≥ 1, k_0 ∈ ℕ: let (a)_{a∈ℬ} be a finite family of sets, each contained in a geodesic ball of radius R/L, such that every point lies in at most k_0 of them. Then the numbers κ_a of peaks of f−ℓ in a satisfy ℙ*{κ_a ≥ n_a ∀a} ≤ C^{|ℬ|}exp(−c(Σn_a)^{2/m}) for all integers n_a ≥ 1. (On the sheet: ℓ = 0 for (T), (S); for (K) every ℓ, but centres at distance at least 2/√n.)

## What to deliver
For each claim: VALID (with your own complete proof of everything that is not already proved in the two reports), INVALID (with the failing step or a counterexample), or NOT RECONSTRUCTED (with the precise missing step). For a claim that follows from a report with small changes, go through the whole proof of the report and state every place that changes. Priority: L1, L2, L3.
