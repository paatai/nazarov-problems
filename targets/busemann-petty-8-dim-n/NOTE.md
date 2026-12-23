Curated by Paata Ivanisvili

# NOTE: Problem 8 (N113) for n ≥ 6: how far the uniform argument goes, and the smallest missing pieces

Constructor of busemann-petty-8-dim-n, 22 December 2026, 13:50 PT. **No theorem for n ≥ 6 is claimed.** Everything marked [numerical] is floating point and not a proof. Notation of `constructor_A.md`.

## 1. n = 6: the same linear program does not close [numerical]
With Proposition 1 (p = 2), Lemma 2, all moment constraints (including Lemma 3) and the correction by h ≥ ρ, the best lower bound of E 𝓕 in the worst cell is −0.017 (λ = 1.05), −0.025 (1.1), −0.04 (1.2), −0.09 (1.35), −0.19 (1.5), −0.37 (1.7), −0.72 (2.0). Other exponents p are worse (p = 2.5, 3) or of the same size (p = 1.5).
*The worst laws.* λ ≤ 1.2: almost all of ρ near 1 and a set of measure ≤ 10⁻³ with ρ ≈ 1.8–2. λ ≥ 1.4: about 94 % of the sphere with ρ ≈ 0.9, 5 % with ρ ≈ 1.45, and a tiny set near R. Such bodies do not exist: a law with two separate values has infinite energy; and λN^{−2/n} is the square of the quotient of the isotropic constants of K and of the ball, which is conjectured to be at most 1.15 (cube) in ℝ⁶, while it is > 1.3 for these laws.

*What helps, and by how much (λ = 1.5; start −0.19).*
1. A sharp constant for the degree 2 (E Γ ≤ C₂‖(a−1)₂‖²+C‖(a−1)_{≥4}‖² with C₂ close to (n+1)²/n; allowed because the two parts are orthogonal, if (a−1)₂ is small in the sup norm): about +0.07; with it the cells with λ ≤ 1.2 are at −0.01 or better. Not proved.
2. Neighbourhoods: {ρ ≥ t₁} contains the δ-neighbourhood of {ρ ≥ t₂}, δ = arccos(r/t₂)−arccos(r/t₁) (convexity), and Lévy's inequality; h ≥ t₂cos δ on the same neighbourhood. In cells for P(ρ ≥ t₂): about +0.03 to +0.1.
3. The full isoperimetric (rearrangement) bound E|∇F|² ≥ ∫I(s)²F′(s)²ds with the profile I of ℝP⁵: in a nonlinear minimisation over laws the inequality closes with a relative margin of 0.4. This is the only version that closed for all λ. It is not linear in the law, and I have no finite certificate for it.
So for n = 6 the natural next step is a dual form of item 3: for every function ϑ ≥ 0, E|∇F|² ≥ ∫2ϑ(F)I(P(F(ρ) > F))dF − E ϑ(F(ρ))², which is concave in the law, in cells for the numbers P(ρ > t_i) at 3–4 levels; combined with items 1 and 2. (A first test with a cell for one level only, P(ρ > 1.25), and the chord as lower bound of I gave no improvement for λ = 1.5; so several levels are needed.)

## 2. The most wasteful step [numerical]
In Theorem B_n the true right side E Γ(a,h/N^{1/n}) is negative for all tested bodies (−0.1 to −0.4 for n = 5, `code_A/check_short.txt`), because h/N^{1/n} is on average well above 1/a. The proof replaces it by C·E(a−1)² ≈ +0.04. *A lower bound of E(h/N^{1/n}−1)² by a fixed part of the energy would close n = 6 and probably several further dimensions.* Since Γ(1,1+η) = −nη²+…, even 20 % of the true value is enough.
In the limit of small deviations E(h−ρ) = ½E|∇ log ρ|²; what is needed is a robust version with n-independent constants for convex bodies.

## 3. No uniform argument in n
- *Large n.* The volume term and the spectral gap are the same for all bodies, but in high dimension a typical isotropic body is far from the ball in L² (ρ^{n−1} varies by exponential factors), and then an L² bound for the energy is useless; one needs an inequality of logarithmic Sobolev type together with a bound for J = Jensen gap.
- *Size of the right side.* nJ(K) ≤ 0.06 in all tests and in all dimensions (`code_A/jensen_gap.txt`). A proof of nJ(K) < 0.25 for isotropic K, together with a stable isoperimetric inequality for even bodies, would settle all n; moments of marginals give only 0.56 (NOTES_shared.md, Section 6). For n ≤ about 14 the kurtosis bound for (n−1)-concave marginals gives E(a−1)² small enough [estimate, not a proof], but large values of a on small sets are not controlled.
- *Explicit n₀.* The proof for n ≥ n₀ uses the logarithmic bound for the Poincaré constant, for which no explicit constant is known to me. I found no way around it.

## 4. Failed attempts
(a) Other positions: with (ρ^{n−1})₂ = 0 the degree 2 disappears from a, and every marginal has variance ≥ 1/((n+2)N) (Hölder), but the moment bounds for far points are lost; the linear program is worse already for n = 5. (b) Position of minimal surface area: a ≤ V(1+π) with small π (NOTES_shared.md, Section 4), so no constant C is needed; but there is no moment information on ρ. (c) Evenness alone (isoperimetric theorem in ℝP^{n−1}) without isotropy: elongated ellipsoids violate the inequality that is needed as soon as n log V > 0.6–0.7, and tall thin spikes do so for n ≥ 10. (d) Aleksandrov–Fenchel for E h, which loses a factor of order n.
