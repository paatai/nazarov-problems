Curated by Paata Ivanisvili

# Statements to be proved or refuted (level 1): fluctuations of order r of the number of zeros of the Gaussian entire function

## Definitions
- ζ_0, ζ_1, … are independent standard complex Gaussian random variables (density π^{−1}e^{−|w|²} on ℂ), and F(z) = Σ_{k≥0} ζ_k z^k/√k! is the Gaussian entire function.
- n(r) is the number of zeros of F in the disc {|z| < r}. So E n(r) = r².
- U(z) = log|F(z)| − |z|²/2. Almost surely F has no zeros on the real axis, so for T > 0 the *flux*
  Φ_T = (1/2π) ∫_0^T (∂U/∂y)(x+iy)|_{y=0} dx
  is almost surely a well-defined real random variable.
- c_1 = ζ(3/2)/(4√π), ζ(·) the Riemann zeta function.
- A family of real random variables (Z_t), t → ∞, satisfies the large deviation principle with speed t and rate function R if R : ℝ → [0,∞] is lower semicontinuous, limsup t^{−1} log P{Z_t ∈ A} ≤ −inf_A R for closed A and liminf t^{−1} log P{Z_t ∈ A} ≥ −inf_A R for open A. The rate function is *good* if its sublevel sets are compact.

## Claims
**Theorem 1 (flux through a long segment).** For every θ ∈ ℝ the limit
  p_1(θ) = lim_{T→∞} T^{−1} log E exp(θ Φ_T)
exists and is finite. The function p_1 is convex and even. The random variables Φ_T/T satisfy, as T → ∞, the large deviation principle with speed T and the good rate function
  I(x) = sup_{θ∈ℝ} (θx − p_1(θ)).
The function I is finite on ℝ, convex, continuous and even, I(0) = 0, and I is strictly increasing on [0,∞).

**Theorem 2 (the critical scale).** As r → ∞, the random variables (n(r) − r²)/r satisfy the large deviation principle with speed r and rate function J(x) = 2π I(x/2π). Consequently, for every δ > 0,
  lim_{r→∞} r^{−1} log P{n(r) − r² > δr} = lim_{r→∞} r^{−1} log P{n(r) − r² < −δr} = lim_{r→∞} r^{−1} log P{|n(r) − r²| > δr} = −2π I(δ/2π),
and the same holds with ≥, ≤ in place of >, <.

**Theorem 3 (behaviour at 0 and at ∞).**
(a) J(δ)/δ² → 1/(2c_1) as δ → 0.
(b) J(δ) = (2/3)δ³ + O(δ log δ) as δ → ∞.

## What may be used
Standard large deviation theory (Cramér's theorem, the Gärtner–Ellis theorem, as in A. Dembo, O. Zeitouni, *Large Deviations Techniques and Applications*, 2nd ed., Section 2.3), standard complex analysis and Gaussian analysis, and the known asymptotics of the variance, Var n(r) = (c_1+o(1)) r as r → ∞ (P. J. Forrester, G. Honner, J. Phys. A 32 (1999) 2961–2981; F. Nazarov, M. Sodin, Proc. ICM 2010, vol. III, 1450–1484, Section 1.2).

## What is not claimed
- No closed formula for p_1, I or J, and no differentiability of p_1.
- No rate of convergence in Theorems 1 and 2, and no statement on the point probabilities P{n(r) = m}.
- Nothing for deviations of an order other than r.
