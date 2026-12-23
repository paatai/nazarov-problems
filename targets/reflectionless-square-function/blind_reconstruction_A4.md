Curated by Paata Ivanisvili

# Blind reconstruction, level 1, of `blind_statements_A4.md` and `blind_statements_A5.md`

Reader: blind reconstructor. Read only the two statements files and the rules file (no constructor, errata, sketch, hint,
audit or code file of this folder). Started 11:41 PT, 22 December 2026. First version 12:45 PT (late: due 12:25 PT), final
12:53 PT. No literature search was made (none is needed for the proofs given; Schoenberg/Funk–Hecke facts are standard).

## Verdict table (final version, 12:53 PT)

| Claim | Verdict | Remark |
|---|---|---|
| Theorem A4.1 | VALID | complete independent proof (Sections 1–2), with the local hypothesis (S) |
| Theorem A4.2 | NOT RECONSTRUCTED | proved (Prop. 3.1): under the global hypothesis, the even part of 𝒦 in y vanishes; missing: W' = 0 and 𝒦 = 0 |
| Proposition A4.3 | NOT RECONSTRUCTED | a route is in Section 5 (not written out) |
| Corollary A4.4 | NOT RECONSTRUCTED | proved (Prop. 3.2): 𝒦_2 = 0 a.e.; the rest is equivalent to A4.2 for 𝒦 = 𝒦_1 |
| Theorem A4.5 | not asked, not attempted | |
| Theorem A5.1 | convergence and sign of Δ: VALID; the identity: NOT RECONSTRUCTED, numerically confirmed (5 parameter pairs, 3 angles each) | Section 4 |
| Corollary A5.2 | VALID conditionally on A5.1 | scaling argument, Section 6; absolute convergence near ω = ẑ not checked |

No statement was found false. No correction to the statements.

## 1. Two identities

Notation: for y, z ∈ ℝ^d let p = |y|, q = |z|, r = |y−z| (sides of the triangle 0, y, z) and A = |y∧z| (twice its area).
A function F(y,z) is *fully symmetric* if F(y,z) = f(p,q,r) with f symmetric in all three arguments.

**Lemma 1 (null kernels).** Let F be fully symmetric and N a null kernel with ∬|N(p,q,r)||F|dydz < ∞. Then
∬N(|y|,|z|,|y−z|)F(y,z)dydz = 0.

*Proof.* The linear maps (y,z) ↦ (z,y) and (y,z) ↦ (−y, z−y) preserve Lebesgue measure on ℝ^{2d}; they act on (p,q,r)
as (q,p,r) and (p,r,q). So the image μ of dydz under (y,z) ↦ (p,q,r) is invariant under all permutations of the three
coordinates, and so is Fμ. Hence ∫N(p,q,r)Fdμ = ∫N(p,r,q)Fdμ = ∫N(q,r,p)Fdμ, and three times this number is
∫[N(p,q,r)+N(p,r,q)+N(q,r,p)]Fdμ = 0. ∎

**Lemma 2 (the 𝒮-part against functions of the area).** Let d−σ_2 < θ < d−σ_1. Then
∬|𝒮(y,z)||y∧z|^{-θ}dydz < ∞ and ∬𝒮(y,z)|y∧z|^{-θ}dydz = 0.

*Proof.* Since K_W is odd, 𝒮(y,z) = ½(K_s(y)−K_s(z))·K_W(y−z). Put w = y−z; then |y∧z| = |y∧w|. For w ≠ 0 let
I(w) = ∫|K_s(y)−K_s(y−w)||y∧w|^{-θ}dy. Scaling y = |w|u gives I(w) = |w|^{d−s−2θ}I_0 with
I_0 = ∫|K_s(u)−K_s(u−e)||u∧e|^{-θ}du (e a unit vector). I_0 < ∞: near u = 0 and u = e the integrand is ≤ C|u|^{-s-θ}|sin|^{-θ}
resp. C|u−e|^{-s-θ}|sin|^{-θ}, integrable since s+θ < d and θ < d−1; for |u| ≥ 2 it is ≤ C|u|^{-s-1}|u_⊥|^{-θ}, integrable
since θ < d−1 and s+1+θ > d (θ > d−σ_2 ≥ d−s−1 because κ_2 ≤ 2). Then
∬|𝒮||y∧z|^{-θ} ≤ ½I_0|S^{d−1}|∫_0^∞|W'(ρ)|ρ^{2d−1−s−2θ}dρ < ∞ by the two power bounds for W' (θ < d−σ_1 at 0, θ > d−σ_2 at ∞).
Next, for fixed w, J(w) := ∫(K_s(y)−K_s(y−w))|y∧w|^{-θ}dy = lim_{R→∞}∫_{B_R}. The integral of K_s(y)|y∧w|^{-θ} over B_R is 0
(odd, absolutely integrable). The integral of K_s(y−w)|y∧w|^{-θ} over B_R equals the integral of the same odd function
K_s(u)|u∧w|^{-θ} over B_R − w, which differs from the integral over B_R by at most
∫_{R−|w|≤|u|≤R+|w|}|u|^{-s}|u∧w|^{-θ}du ≤ C(w)R^{d−1−s−θ} → 0. So J(w) = 0, and by Fubini
∬𝒮|y∧z|^{-θ} = ½∫K_W(w)·J(w)dw = 0. ∎

**Lemma 3 (positive definiteness).** For 0 < θ < d−1 the kernel |y∧z|^{-θ} = |y|^{-θ}|z|^{-θ}(1−t²)^{-θ/2}, t = ŷ·ẑ, has
(1−t²)^{-θ/2} = Σ_{n≥0}((θ/2)_n/n!)t^{2n}, a series with positive coefficients of even powers. Each t^{2n} is a positive
combination of Gegenbauer polynomials of even degree ≤ 2n. Hence (1−t²)^{-θ/2} = Σ_{l even}a_l(θ)Σ_mY_{lm}(ŷ)Y_{lm}(ẑ)
with a_l(θ) > 0 for every even l and a_l = 0 for odd l (the series converges in L¹(S^{d−1}×S^{d−1}) since θ < d−1; a_l(θ)
is the l-th Funk–Hecke coefficient, continuous in θ). For a real radial positive definite χ (χ(|x|) = (ψ*ψ)(x), ψ radial,
real, compactly supported) the kernel F(y,z) = |y∧z|^{-θ}χ(|y|)χ(|z|)χ(|y−z|) is fully symmetric, compactly supported, and
F = Σ_{l even}a_lΣ_m∫|ψ̂(ξ)|²g_{lmξ}(y)conj(g_{lmξ}(z))dξ with g_{lmξ}(y) = |y|^{-θ}χ(|y|)Y_{lm}(ŷ)e^{iξ·y}.

## 2. Proof of Theorem A4.1

Fix θ ∈ I and χ as in Lemma 3 with χ(0) = 1, χ ≥ 0, χ radially decreasing (normalized ψ = 1_{ball}), and put χ_T(r) = χ(r/T),
F_T = |y∧z|^{-θ}χ_T(|y|)χ_T(|z|)χ_T(|y−z|). F_T is supported in {|y|,|z| ≤ 2T}.
(a) By (S) and Lemma 2, 𝒦F_T and 𝒮F_T are integrable, so N F_T is integrable and ∬NF_T = 0 (Lemma 1). Hence
∬𝒦F_T = ∬𝒮F_T → χ(0)³∬𝒮|y∧z|^{-θ} = 0 as T → ∞ (dominated convergence, Lemma 2).
(b) Suppose 𝒬_0(ρ) ≥ c·SF(ρ) for all ρ, SF(ρ) := ∫_1^2|∫φ(|y|/r)Y(ŷ)ρ(y)dy|²dr/r. Both sides extend by bounded
convergence to bounded compactly supported complex ρ (with |·|², real and imaginary parts), in particular to g = g_{lmξ}
truncated at |y| ≥ ε and then ε → 0 by dominated convergence (|y|^{-θ} ∈ L¹_loc, 𝒦|y∧z|^{-θ} ∈ L¹_loc). By Fubini and
Lemma 3, ∬𝒦F_T = Σ_{l even}a_lΣ_m∫|ψ̂_T|²𝒬_0(g)dξ ≥ c∬k_{SF}F_T, where k_{SF}(y,z) = ∫_1^2φ(|y|/r)Y(ŷ)φ(|z|/r)Y(ẑ)dr/r.
(c) As T → ∞, ∬k_{SF}F_T → ∬k_{SF}|y∧z|^{-θ} = a_l(θ)‖Y‖²∫_1^2(∫_0^∞φ(t/r)t^{d−1−θ}dt)²dr/r (k_{SF} is supported in a
fixed compact set away from 0; Funk–Hecke in the angular variables). Here l = deg Y is even, so a_l(θ) > 0, and
∫φ(t/r)t^{d−1−θ}dt = r^{d−θ}φ̃(θ), φ̃(θ) = ∫φ(t)t^{d−1−θ}dt, an entire function of θ that is not identically 0 (φ ≠ 0).
Choose θ ∈ I with φ̃(θ) ≠ 0. Then the limit is positive, contradicting (a). ∎

(For Y of odd degree a_l = 0 and the argument gives nothing; A4.1 claims only even degrees.)
*Justification of Fubini in (b).* Replace (1−t²)^{-θ/2} by (1−ϱ²t²)^{-θ/2}, ϱ < 1: its series converges uniformly, the terms
are PSD and Fubini holds since |𝒦||y|^{-θ}|z|^{-θ} ≤ |𝒦||y∧z|^{-θ} ∈ L¹_loc. This gives ∬𝒦F_T^{(ϱ)} ≥ c∬k_{SF}F_T^{(ϱ)}; let
ϱ ↑ 1 by dominated convergence (|F_T^{(ϱ)}| ≤ F_T). Only the limit kernel F_T is used in (a), where full symmetry is needed.

## 3. What I can prove towards A4.2 and A4.4

**Proposition 3.1.** Suppose (P1) and ∬_{ℝ^d×ℝ^d}|𝒦||y∧z|^{-θ} < ∞ for θ ∈ I (global version). Then 𝒦(y,z)+𝒦(−y,z) = 0 a.e.
*Proof.* By Lemmas 1–2 (now with F = |y∧z|^{-θ}), ∬𝒦|y∧z|^{-θ} = 0. By Lemma 3 and (P1) (extended by truncation and dominated
convergence) 0 = Σ_{l even}a_l(θ)Σ_m𝒬_0(h_{lm}), h_{lm} = |y|^{-θ}Y_{lm}(ŷ), each term ≥ 0. So 𝒬_0(h_{lm}) = 0 and by
Cauchy–Schwarz B(h_{lm},ρ) = 0 for all ρ ∈ C_c^∞: ∫𝒦(y,z)|y|^{-θ}Y_{lm}(ŷ)dy = 0 for a.e. z, all θ ∈ I (countable dense set,
then continuity), all even l. For a.e. z the Mellin transform θ ↦ ∫_0^∞P(ρ)ρ^{d−1−θ}dρ of P(ρ) = ∫𝒦(ρω,z)Y_{lm}(ω)dω is
analytic in the strip Re θ ∈ I and vanishes on I, hence on the strip, so P = 0 a.e. Thus all even spherical components of
y ↦ 𝒦(y,z) vanish. ∎
This is all the information that area functions give: the fully symmetric functions invariant under y ↦ −y are (by the
flips of one side of the triangle, which preserve the area) functions of the area only. To get W' = 0 one needs fully
symmetric positive definite test kernels that are not functions of the area. I did not find the argument. (MISSING.)

**Proposition 3.2 (part of A4.4).** Under the hypotheses of A4.4, 𝒦_2 = 0 a.e.; hence 𝒦 = 𝒦_1 satisfies (S) and (P1), and
the rest of A4.4 is equivalent to A4.2.
*Proof.* Take F_T of Section 2 (χ ≥ 0, radially decreasing, χ > 0 on [0,2), so F_T ≥ 0 is increasing in T). N = 𝒦_1+𝒦_2−𝒮 ≥
𝒦_1−𝒮, so N⁻F_T is integrable; since the three values n_1, n_2, n_3 of N on a triangle sum to 0, n_1⁺ ≤ n_2⁻+n_3⁻, and by the
symmetry of F_Tμ, ∫N⁺F_T ≤ 2∫N⁻F_T < ∞. So Lemma 1 applies: ∬𝒦_1F_T + ∬𝒦_2F_T = ∬𝒮F_T → 0, both terms ≥ 0. For T ≥ T_0,
∬𝒦_2F_{T_0} ≤ ∬𝒦_2F_T → 0, so 𝒦_2 = 0 a.e. on {F_{T_0} > 0} ⊇ {|y|,|z|,|y−z| < 2T_0}; T_0 is arbitrary. ∎

## 4. A5.1 (final status, 12:53 PT)

*Convergence and sign of Δ (proved).* Near y = 0 the integrand of Δ is ~ y^{-ζ}(1−y^τ)/2, integrable since ζ−τ = (3−s)/2 < 1
(s > 1) and ζ < 1 (s+κ < 3); at ∞ it is ~ τy^{τ−1−ζ} (τ < 0) or ~ τy^{-1-ζ} (τ > 0), integrable. For τ > 0, (1+y)^τ > y^τ:
integrand > 0 and Δ < 0; for τ < 0 the integrand is < 0 and −τ > 0: Δ < 0; for τ = 0 (κ = κ_c) Δ = 0. (σ > 1, |e| > 0, B > 0.)
*Convergence of ∫_0^∞𝒦_κ(rω,ω')rdr (checked, not written in full):* for t = ω·ω' < 1 the integrand is smooth on (0,∞);
as r → 0 it is O(r^{1−s}) + O(r^{1+e}) (1+e = 2−s−κ > −1), as r → ∞ it is O(r^{e}) (e < −1); h(x) ~ ψ_0x^e at 0 and
~ (ψ_0+|τ|/|e|)x^e at ∞.
*The identity itself: NOT RECONSTRUCTED analytically.* Numerical check (`code_blind_A4/check_A51b.py`, output
`check_A51b.txt`; r ∈ [e^{-50},e^{50}], stable evaluation of r^{-2σ}(h(R/r)−h(1/r))):

| s, κ (τ) | ½Δ(κ) | ∫_0^∞𝒦_κ(rω,ω')rdr for t = −0.8, 0.3, 0.8 |
|---|---|---|
| 1.20, 1.30 (−0.150) | −0.1491329 | −0.1491865, −0.1491865, −0.1491865 |
| 1.30, 1.20 (−0.100) | −0.0442179 | −0.0442182, −0.0442182, −0.0442182 |
| 1.40, 1.20 (0) | 0 | +3·10^{-9} (all t) |
| 1.40, 1.35 (+0.075) | −0.0322092 | −0.0322116 (all t) |
| 1.25, 1.35 (−0.075) | −0.0350661 | −0.0350687 (all t) |

The integrals do not depend on t to 9 digits and agree with ½Δ within the truncation error of the integral defining Δ
(its integrand decays only like e^{(1−ζ+τ)v} as v = log y → −∞; truncation at v = −80 gives errors of the observed size).
A first run with r ∈ [e^{-25},e^{25}] (`check_A51.txt`) showed apparent disagreements for s+κ near 3 and near 2; these are
truncation errors of the slowly decaying tails r^{1+e} at 0 and r^e at ∞ and disappear in the second run.
So A5.1 is numerically confirmed; I have no analytic proof.

## 5. A route to A4.3 (not completed)

For 𝒦 homogeneous of degree −2σ and θ < d−σ, the kernel F_θ = |y∧z|^{-θ}χ(|y|)χ(|z|)χ(|y−z|) (Lemma 3) is fully symmetric,
so ∬𝒦F_θ = ∬𝒮F_θ. In polar coordinates over the shapes of triangles, ∬𝒮F_θ = (2(d−σ−θ))^{-1}c(θ) + O(1) with
c(θ) = (1/6)∫_{shapes}pA^{-θ}, p the sum of 𝒮 over the three vertices. At θ = d−σ the density is scale invariant, its shape
integral does not depend on the normalization, and with the normalization |y−z| = 1 it vanishes by J(w) = 0 (Lemma 2).
So ∬𝒦F_θ = O(1) as θ ↑ d−σ. On the other side, by the Mellin representation and Lemma 3,
∬𝒦F_θ = (π+o(1))(d−σ−θ)^{-1}Σ_{l even}a_l(d−σ)Σ_mM_l(0) + O(log(1/(d−σ−θ))), with M_l ≥ 0 by (P1). Hence M_l(0) = 0 for
even l. Missing in my write-up: the justification of the Mellin asymptotics for the test functions |y|^{-θ}χ(|y|)Y_{lm}e^{iξ·y}
(uniformly in l), and the continuity of c(θ) at θ = d−σ.

## 6. A5.2 from A5.1

For d ≥ 3, |y|^{2−d}dy = ρdρdω. By homogeneity of degree −2σ and rotation invariance of 𝒦_κ,
∫_0^∞𝒦_κ(ρω,z)ρdρ = |z|^{2−2σ}∫_0^∞𝒦_κ(ρω,ẑ)ρdρ = ½Δ(κ)|z|^{2−2σ} for ω ≠ ẑ, so by Fubini (absolute convergence: the bound
of A5.1 is uniform for ω·ẑ in compact subsets of [−1,1) and integrable near ω = ẑ — to be checked)
∫𝒦_κ(y,z)|y|^{2−d}g(ŷ)dy = ½Δ(κ)|z|^{2−2σ}∫g.
