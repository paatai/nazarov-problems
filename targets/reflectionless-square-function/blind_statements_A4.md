Curated by Paata Ivanisvili

# Statements only: quadratic forms that come from the cubic identity for the s-Riesz transform with a kernel of variable exponent

No proofs and no indication of the method. This file is self-contained. The proofs are in `constructor_A4.md`.

## 1. Definitions

* d >= 3, s > 1, 0 < κ_1 < κ_2 <= 2, σ_i = s+κ_i/2 (i = 1,2), and σ_2 < d.
* W' is a continuous real function on (0,∞) with |W'(r)| <= Cr^{-s-κ_1} for 0 < r <= 1 and |W'(r)| <= Cr^{-s-κ_2} for r >= 1. K_W(z) = W'(|z|)z/|z|, K_s(z) = z|z|^{-s-1} for z in R^d\{0}.
* 𝒮(y,z) = ½[ K_s(y)·K_W(y-z) + K_s(z)·K_W(z-y) ] for y,z in R^d\{0}, y != z.
* A null kernel is a Borel function N(p,q,r) of p,q,r > 0 with N(p,q,r) = N(q,p,r) and N(p,q,r)+N(p,r,q)+N(q,r,p) = 0.
* 𝒦(y,z) = 𝒮(y,z)+N(|y|,|z|,|y-z|).
* |y∧z| = (|y|^2|z|^2-(y·z)^2)^{1/2}.
* (S): there is a non-empty open interval I in (d-σ_2,d-σ_1) such that ∬_{|y|,|z|<=T}|𝒦(y,z)||y∧z|^{-θ}dydz < ∞ for all θ in I and all T > 0. (It is enough to have this for one θ_0 in (d-σ_2,d-σ_1); then it holds for all smaller θ. Then 𝒦 is locally integrable. The function 𝒮 itself satisfies this for all θ in (d-σ_2,d-σ_1), even with T = ∞.)
* 𝒬_0(ρ) = ∬𝒦(y,z)ρ(y)ρ(z)dydz for bounded real ρ with compact support.
* (P1): 𝒬_0(ρ) >= 0 for all real ρ in C_c^∞(R^d).
* {Y_{lm}}_m: an orthonormal basis of the real spherical harmonics of degree l in L^2(S^{d-1}).

(Background, not needed: ∫𝒬_x(ρ)ρ(x)dx = ∫R^sρ·(K_W*ρ)ρdx for every null kernel, where 𝒬_x is the translate of 𝒬_0. For W'(r) = r^{-s-κ}, 0 < κ < 2, s+κ < d, s < 3, there is a null kernel for which (P1) holds.)

## 2. Statements to be proved

**Theorem A4.1.** Suppose (S). Let Y != 0 be a real spherical harmonic of even degree (degree 0 included), φ in C_c^∞(0,∞), φ != 0, and c > 0. Then it is not true that
      𝒬_0(ρ) >= c∫_1^2 | ∫φ(|y|/r)Y(y/|y|)ρ(y)dy |^2 dr/r   for all real ρ in C_c^∞(R^d).

**Theorem A4.2.** Suppose (S) and (P1). Then W' = 0, and 𝒦 = 0 almost everywhere.
(A weaker version, which is enough for the main point: the same conclusion if ∬_{R^d×R^d}|𝒦(y,z)||y∧z|^{-θ}dydz < ∞ for all θ in I.)

**Proposition A4.3.** Let W'(r) = r^{-s-κ}, 0 < κ < 2, σ = s+κ/2 < d. Let N be a null kernel that is homogeneous of degree -2σ, and suppose that ∬_{|y|,|z|<=T}|𝒦(y,z)||y∧z|^{-θ}dydz < ∞ for all T > 0 and all θ < d-σ close to d-σ. Suppose that there are continuous functions M_l on R with
      𝒬_0(ρ) = Σ_{l,m}∫_RM_l(ξ)|∫|y|^{-σ-iξ}Y_{lm}(y/|y|)ρ(y)dy|^2dξ   for all real ρ in C_c^∞(R^d\{0}).
If (P1) holds, then M_l(0) = 0 for every even l.

**Corollary A4.4.** Let 𝒦 = 𝒦_1+𝒦_2, where 𝒦_1 is a symmetric Borel function on R^d×R^d that satisfies (S) in place of 𝒦 and ∬𝒦_1(y,z)ρ(y)ρ(z)dydz >= 0 for all real ρ in C_c^∞(R^d), and 𝒦_2 >= 0; (S) is not assumed for 𝒦_2. Then 𝒦_1 = 𝒦_2 = 0 almost everywhere, and W' = 0.

**Theorem A4.5.** Suppose that σ_1 < 2, that ∬_{R^d×R^d}|𝒦(y,z)||y∧z|^{-θ}dydz < ∞ for all θ in a non-empty open interval I in (d-σ_2,d-σ_1), and that I contains some θ > d-2. If 𝒬_0(ρ) >= 0 for all ρ in C_c^∞(R^d) with ρ >= 0, then W' = 0, and 𝒦 = 0 almost everywhere.

## 3. Not claimed

Nothing about reflectionless measures: the results say that a certain method of proof of N052(a) for s >= 4/3 cannot work.
