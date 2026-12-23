Curated by Paata Ivanisvili

# Blind statements C (level 1): the variance of the number of small nodal components

Written 21 December 2026, Pacific time. This file contains statements only. Task for the reader: prove the statements from this file alone, or refute them.

## 1. Setting and notation

- S² is the unit sphere in ℝ³ with the geodesic distance d, P_n the Legendre polynomial of degree n with P_n(1) = 1, J₀ the Bessel function of order 0, j = 2.404… its first positive zero, log the natural logarithm.
- f_n is the random spherical harmonic of degree n: the centred Gaussian random function on S² with 𝔼 f_n(x)f_n(y) = P_n(x·y). Almost surely the nodal set {f_n = 0} is a finite disjoint union of smooth closed curves; these curves are its connected components.
- For ρ > 0 let N_ρ(f_n) be the number of connected components γ of {f_n = 0} with diam γ = max{d(x,y) : x, y ∈ γ} ≤ ρ/n.
- F is the random plane wave: the centred stationary Gaussian random function on ℝ² with 𝔼 F(x)F(y) = J₀(|x−y|). Almost surely F is smooth, ΔF = −F, and 0 is a regular value of F. For R, ρ > 0 let N_ρ(R;F) be the number of connected components of {F = 0} that have (Euclidean) diameter at most ρ and are contained in the open disc {|x| < R}.

## 2. Claims

**Theorem C.** Let ρ > 2j. There are constants c = c(ρ) > 0, C = C(ρ) < ∞ and n₀ = n₀(ρ) such that for all n ≥ n₀

  c n² ≤ Var N_ρ(f_n) ≤ C n² (log n)⁵.

**Theorem C′.** Let ρ > 2j. There are constants c = c(ρ) > 0 and R₀ = R₀(ρ) such that Var N_ρ(R;F) ≥ c R² for all R ≥ R₀.

(For ρ < 2j one has N_ρ(f_n) = 0 for all n ≥ n₀(ρ), and N_ρ(R;F) = 0; this explains the condition on ρ. It is not part of the claim.)

## 3. Published results that may be used as black boxes

1. Standard facts on Gaussian measures: Cameron–Martin formula, support theorem, Wiener chaos (Hermite) expansion, conditional laws; for jointly Gaussian standard vectors X, Y with cross-covariance matrix of operator norm τ ≤ 1 and F, G in the q-th chaos: |𝔼 F(X)G(Y)| ≤ τ^q ‖F‖‖G‖ (S. Janson, *Gaussian Hilbert Spaces*, Cambridge 1997, Chapter IV).
2. The addition theorem for Legendre polynomials, the differential equations for the associated Legendre functions and Bessel functions, the local limit P_n(cos(r/n)) → J₀(r) with all derivatives.
3. Interior elliptic estimates for Δu = −u, the Faber–Krahn inequality, the isodiametric inequality.
4. The Kac–Rice formula.

None of these has to be used.

## 4. Not claimed

- Nothing about the number N(f_n) of all components, and no uniformity in ρ.
- No values of the constants, and no statement on the power of log n.
- No limit theorem, and no upper bound for the random plane wave.
