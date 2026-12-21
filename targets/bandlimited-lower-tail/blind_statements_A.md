# Blind reconstruction A — statements-only brief (target `bandlimited-lower-tail`, problems N095(b) and N092(i))

Curated by Paata Ivanisvili.

You are a BLIND RECONSTRUCTOR (level 1). Prove or refute the claims below independently, with your own complete proofs.

**Allowed reading:**
- this brief and `targets/ROLES.md`;
- the problem sheets `problems/N095-*/problem.tex`, `problems/N092-*/problem.tex` and `problems/N094-*/problem.tex`;
- the verified material on the lower tail: every file in `targets/trig-lower-tail/` (N095 item (13), trigonometric polynomials on the
  torus) and `targets/kostlan-lower-tail/` (N095 item (8));
- the literature, in particular:
  - P. Sarnak, I. Wigman, *Topologies of nodal sets of random band-limited functions*, Comm. Pure Appl. Math. 72 (2019),
    arXiv:1510.08500 (SW), in particular (1.3) and (1.4);
  - F. Nazarov, M. Sodin, *On the number of nodal domains of random spherical harmonics*, Amer. J. Math. 131 (2009) (NS09), and
    *Asymptotic laws for the spatial distribution and the number of connected components of zero sets of Gaussian random functions*,
    J. Math. Phys. Anal. Geom. 12 (2016) (NS16), Theorems 1 and 3;
  - D. Beliaev, S. Muirhead, I. Wigman, *Mean conservation of nodal volume and connectivity measures for Gaussian ensembles*,
    Adv. Math. 378 (2021), 107521, arXiv:1901.09000 (BMW), Definitions 1.6–1.7, Theorem 1.8 and §2.1.3;
  - L. Hörmander, *The spectral function of an elliptic operator*, Acta Math. 121 (1968); Y. Canzani, B. Hanin, arXiv:1411.0658 and
    arXiv:1602.00730;
  - T. Royen's Gaussian correlation inequality (arXiv:1408.1028) and R. Latała, D. Matlak (arXiv:1512.08776);
  - M. E. Lakshmi Priya, arXiv:2012.10302.

**Forbidden:**
- every other file in `targets/bandlimited-lower-tail/` (constructor report, audits, code);
- every other target folder not listed above, in particular `targets/bandlimited-variance/`, `targets/potential-clusters/`,
  `targets/ns09-lower-tail/`, `targets/kodaira-lower-tail/` and `targets/longrange-lower-tail/`;
- `catalog/recheck/second_check_N092.md`, `targets/NINTH_PASS_CANDIDATES.md`, `targets/TENTH_PASS_CANDIDATES.md`, `STATE.md`,
  `PROGRESS.md`, and the git history of this target.

Write only `targets/bandlimited-lower-tail/blind_reconstruction_A.md` and code in `targets/bandlimited-lower-tail/code_blind_A/`.

## Setting
- (M, g) is a closed (compact, no boundary) connected Riemannian manifold of dimension m ≥ 2, Vol(M) its volume.
- V ∈ C^∞(M) is real and P = −Δ_g + V (Δ_g ≤ 0), with eigenvalues λ_0 < λ_1 ≤ λ_2 ≤ … → ∞ and a real orthonormal eigenbasis φ_j.
  Finitely many λ_j may be negative.
- Index sets J_T:
  - bands, α ∈ (0, 1): J_T = {j : α²T² ≤ λ_j ≤ T²};
  - α = 0: J_T = {j : λ_j ≤ T²} (all eigenvalues up to T², including the negative ones);
  - windows: a function η with η(T) → ∞ and η(T)/T → 0, and J_T = {j : (T − η(T))² ≤ λ_j ≤ T²}.
- f_T := Σ_{j∈J_T} ξ_jφ_j with ξ_j i.i.d. N(0, 1); D_T := #J_T. N(f) is the number of connected components of f^{−1}(0) ⊂ M.
- Limit fields: for α ∈ [0, 1), F_α is the stationary Gaussian field on ℝ^m whose spectral measure is the normalized Lebesgue measure on
  the annulus {α ≤ |ξ| ≤ 1} (covariance k_α(w) = ∫ e^{i⟨w,ξ⟩} dρ̂_α(ξ)); for windows, F_1 has the normalized surface measure on the unit
  sphere. ν_α > 0 is the Nazarov–Sodin constant of F_α (NS16 Theorem 1; components per unit volume).
- For levels ℓ ∈ ℝ, N_ℓ(f_T) is the number of components of {f_T = ℓ s_T}, s_T := (D_T/Vol(M))^{1/2}, and
  ν_α(ℓ) := lim_{R→∞} R^{−m} E N(F_α − ℓ; (0, R)^m) (components contained in the cube).

## Claims
**W1 (lower tail for bands).** For α ∈ [0, 1) and every ε > 0 there are c > 0 and T_0, depending only on ε, M, g, V, α, with
  P{N(f_T) < (ν_α Vol(M) − ε)T^m} ≤ exp(−c D_T)  for all T ≥ T_0.

**W2 (lower tail for windows).** For windows with η → ∞, η = o(T): for every ε > 0 there is c > 0 depending only on ε, M, g, V (not on
η), and T_0 depending also on η(·), with P{N(f_T) < (ν_1 Vol(M) − ε)T^m} ≤ exp(−c D_T) for T ≥ T_0. Here D_T ≍ ηT^{m−1}.

**W3 (optimality at α = 0).** For α = 0 there are C and T_0 with P{N(f_T) = 0} ≥ exp(−C D_T) for T ≥ T_0.

**W4 (levels).** W1 and W2 hold with N, ν_α replaced by N_ℓ, ν_α(ℓ) (constants depending also on ℓ); ν_α(ℓ) exists and is finite.

**W5 (the mean, and the constant of SW (1.4)).** For bands and windows, E|N(f_T)/T^m − ν_α Vol(M)| → 0. In particular the constant in
[SW, (1.4)] equals ν_α Vol(M) (for V = 0).

**W6 (BMW).** For V = 0, α ∈ [0, 1), and for windows with η → ∞, η = o(T): the normalized ensembles satisfy the nodal lower
concentration property of [BMW, Definition 1.7], so the conclusion of [BMW, Theorem 1.8] holds for them.

**W7 (N092, window reading).** On 𝕊² with any smooth metric g of area 4π and any V, for windows with η → ∞, η = o(T):
N(f_T)/T² → a in mean, and P{N(f_T) < (a − ε)T²} ≤ exp(−c ηT), where a is the Nazarov–Sodin constant of random spherical harmonics
in the normalization of the N092 sheet (N(f_n)/n² → a for the random spherical harmonic f_n of degree n, NS09).

**W8 (novelty).** No lower-concentration bound for N(f_T) (exponential, or even o(1) with a rate) was published for band-limited or
window ensembles on a general closed manifold, except for the round sphere and flat tori where some results are known; say which.

## What to deliver
- For each claim: VALID (with your own complete proof), INVALID (with the failing step or a counterexample), or NOT RECONSTRUCTED
  (with the precise missing step).
- Constants are not to be chased.
- For every imported result, state it with its exact hypotheses and check them, in particular:
  - the local Weyl law or kernel asymptotics you use (which theorem, its normalization, its uniformity in the base point, and whether
    you need derivatives), for bands and for windows; note any restriction on η that your source imposes;
  - NS16 Theorems 1 and 3 and how you identify the local limit;
  - every statement you take from `targets/trig-lower-tail/` or `targets/kostlan-lower-tail/`: say exactly which, and why its
    hypotheses hold here;
  - Royen's inequality, if you use it.
- For W6, quote [BMW, Definition 1.7] and Theorem 1.8 and check each hypothesis.
- For W7, check the normalization of a (λ = T² versus n(n + 1); area 4π).
- A literature check for W8.
- Numerics in `code_blind_A/` are welcome as evidence, never as proof (at most 2 cores, `nice -n 10`).
