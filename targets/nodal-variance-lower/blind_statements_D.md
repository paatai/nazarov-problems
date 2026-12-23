Curated by Paata Ivanisvili

# Blind statements D (level 1): the spectral measure and the variance of the number of nodal components

Written 22 December 2026, Pacific time. This file contains statements only. Task for the reader: prove the statements from this file alone, or refute them.

## 1. Setting and notation

- For a random function u on ℝ² and ℓ ∈ ℝ let N_ℓ(R;u) be the number of connected components of {u = ℓ} that are contained in the open disc {|x| < R}; N(R;u) = N₀(R;u).
- ξ(θ) = (cos θ, sin θ). Let 𝒜 be the set of all functions a ∈ C^∞(ℝ), a > 0, with a(θ+π) = a(θ). For a ∈ 𝒜 let F_a be the centred stationary Gaussian random function on ℝ² with

  𝔼 F_a(x)F_a(y) = (1/2π) ∫₀^{2π} a(θ) cos(ξ(θ)·(x−y)) dθ.

  Almost surely F_a is smooth and ΔF_a = −F_a. For a ≡ 1, F_1 is the (isotropic) random plane wave with covariance J₀(|x−y|).
- For a ∈ 𝒜 the limit ν(a) = lim_{R→∞} 𝔼N(R;F_a)/(πR²) exists (this is known and may be used; see Section 3).

## 2. Claims

**Theorem D (anisotropic plane waves).** (i) inf{ν(b) : b ∈ 𝒜} = 0, while ν(1) > 0. So ν is not constant on 𝒜.
(ii) Let a₀, b ∈ 𝒜 with ν(a₀) ≠ ν(b) (for instance a₀ = 1 and ν(b) < ν(1)), and for s ∈ [0,1] let a_s = (1−s)a₀ + s b. Then the set of all s ∈ (0,1) with

  liminf_{R→∞} R^{−3} Var N(R;F_{a_s}) > 0

contains a Lebesgue measurable set of positive measure.

**Theorem E (isotropic plane wave).** Let b ∈ C^∞(ℝ) be real with b(θ+π) = b(θ). There are C, R₀ < ∞ and ε₀ > 0, depending on b, such that for all R ≥ R₀ and 0 < ε ≤ ε₀

  R² |ν(1+εb) − ν(1)| ≤ C R + C exp(CRε²) (Var N(R;F_1))^{1/2}.

In particular: if liminf_{ε→0+} ε^{−2}|ν(1+εb) − ν(1)| > 0 for some b, then there is c > 0 with Var N(R;F_1) ≥ cR² for all large R; if only limsup_{ε→0+} ε^{−2}|ν(1+εb) − ν(1)| > 0, then Var N(R;F_1) ≥ cR² for a sequence R = R_i → ∞.

**Theorem F (spectral densities).** Let ρ ≥ 0 be an even function on ℝ², not almost everywhere 0, such that the distribution ξ·∇(√ρ) is a function and

  ∫_{ℝ²} (1+|ξ|^{10}) ( ρ(ξ) + (ξ·∇√ρ(ξ))² ) dξ < ∞.

Let F be the centred stationary Gaussian random function on ℝ² with 𝔼F(x)F(y) = ∫ ρ(ξ) cos(ξ·(x−y)) dξ. Then for every ℓ ∈ ℝ there are c > 0 and R₀ such that Var N_ℓ(R;F) ≥ cR² for all R ≥ R₀.

## 3. Published results that may be used as black boxes

1. F. Nazarov, M. Sodin, *Asymptotic laws for the spatial distribution and the number of connected components of zero sets of Gaussian random functions*, J. Math. Phys. Anal. Geom. 12 (2016), 205–278: existence of ν(a), and ν(1) > 0.
2. P. Kurlberg, I. Wigman, *Variation of the Nazarov–Sodin constant for random plane waves and arithmetic random waves*, Adv. Math. 330 (2018), 516–552, Proposition 1.1 (𝔼N = ν·(area) + O(R) with an absolute constant) and the continuity of ν.
3. Standard facts on Gaussian measures (Cameron–Martin formula, support theorem, equivalence of Gaussian measures), the Kac–Rice formula, the Faber–Krahn inequality.

None of these has to be used.

## 4. Not claimed

- That the hypothesis of the last sentence of Theorem E holds. (It is open; numerical evidence supports it.)
- Any unconditional statement on the variance for the isotropic plane wave.
- Which values s occur in Theorem D, or that the variance is of order R³ for every non-constant a.
- Values of constants; dimensions other than 2; upper bounds.
