Curated by Paata Ivanisvili

# Blind statements H (level 1): the constant b_ρ in the variance of the number of small nodal components

Written 22 December 2026, Pacific time. This file contains statements only. Task for the reader: prove the statements from this file alone, or refute them.

## 1. Setting and notation

- J₀ is the Bessel function of order 0, j = 2.404… its first positive zero, log the natural logarithm.
- g is the random plane wave: the centred stationary Gaussian random function on ℝ² with 𝔼 g(x)g(y) = J₀(|x−y|).
- For ρ > 0 and T ∈ ℝ let ν_ρ(T) be the mean number per unit area of the connected components of Euclidean diameter at most ρ of the zero set of the stationary random field g(y) + T cos(y₁+φ) on ℝ², where φ is uniformly distributed on [0,2π] and independent of g. So ν_ρ = ν_ρ(0) is the density of the components of diameter ≤ ρ of {g = 0}. For ρ < 2j one has ν_ρ(T) = 0, and ν_ρ(0) > 0 for ρ > 2j.
- b_ρ = (8/3) lim_{T→0} T⁻⁴ (ν_ρ(T) − ν_ρ(0)). It is known that this limit exists and is finite (see 3.1).
- f_n is the random spherical harmonic of degree n on the unit sphere S²: the centred Gaussian random function with 𝔼 f_n(x)f_n(y) = P_n(x·y), P_n the Legendre polynomial. N_ρ(f_n) is the number of connected components of {f_n = 0} of geodesic diameter at most ρ/n.

## 2. Claims

**Theorem J.** As ρ ↓ 2j, with ε = ρ − 2j,

  b_ρ = −(7/48 + o(1)) · ( log(1/ε) / log log(1/ε) )² · ν_ρ(0).

In particular there is ρ₁ > 2j such that b_ρ < 0 for all ρ ∈ (2j, ρ₁).

**Corollary.** For every ρ ∈ (2j, ρ₁): Var N_ρ(f_n) / (n² log n) → 576 b_ρ² > 0, and (N_ρ(f_n) − 𝔼N_ρ(f_n)) / (Var N_ρ(f_n))^{1/2} converges in law to the standard normal law as n → ∞.

(The reader may check only the weaker statement "b_ρ < 0 for all ρ > 2j that are close enough to 2j"; the constant 7/48 is a by-product of the proof.)

## 3. Results that may be used as black boxes

1. (Verified in this project, target `nodal-small-components-clt`.) The limit b_ρ exists; Var N_ρ(f_n) = 576 b_ρ² n² log n + O_ρ(n²); if b_ρ ≠ 0, then N_ρ(f_n) is asymptotically normal. Moreover b_ρ has the following series. Let (r,θ) be polar coordinates, g = Σ_{k∈ℤ} a_k J_k(r)e^{ikθ} (so 𝔼 a_k conj(a_l) = δ_{kl}, a_{−k} = (−1)^k conj(a_k)), and let ψ be the sum of w_γ(0) over the closed nodal curves γ of g of diameter ≤ ρ, where w_γ(x) = (1−dist(x,γ))₊ / ∫(1−dist(z,γ))₊dz. With A_k = 𝔼[ψ :conj(a_{k₁})conj(a_{k₂})conj(a_{k₃})conj(a_{k₄}):] (Wick product) one has b_ρ = (1/24) Σ_{k∈ℤ⁴} A_k i^{k₁+k₂−k₃−k₄} and |A_k| ≤ C 2^{−|k|_∞/10}, with C independent of ρ ∈ (2j, 2j+1].
2. The Faber–Krahn inequality, the isodiametric inequality, the Brunn–Minkowski inequality, interior elliptic estimates.
3. The Kac–Rice formula with marks; the Cameron–Martin formula.

None of these has to be used.

## 4. Not claimed

- Nothing about b_ρ for ρ far from 2j (simulations indicate b_ρ < 0 for all ρ > 2j), and nothing about the number of all components.
- No value of ρ₁.
