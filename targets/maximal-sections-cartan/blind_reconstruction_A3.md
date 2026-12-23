Curated by Paata Ivanisvili

# Blind reconstruction A3: SU(3)-invariant convex bodies in ℝ⁸ (N110)

Source: `blind_statements_A3.md` (md5 0c7db219c94a624a4419413c11375af8). Read at 12:33 PT, first version 12:44 PT, final version 12:54 PT, 22 December 2026. Level 1: the hints file was not opened. The proof is self-contained; parts 1 and 2 are not used.

## Verdicts

| Claim | Verdict | What is proved here |
|---|---|---|
| 1 (P_K, M_K constant ⇒ ball, no smoothness, no closeness) | VALID | complete elementary proof (Section 5) |
| 2 (constancy only near {det u = 0}) | VALID | same proof |
| 3 (identity at q and the inequality with the constant 4) | VALID | complete proof (Sections 2-4), with explicit formulas (3.3)-(3.5) for all quantities |

Questions: (b) the constant 4 is best possible, but equality holds only for balls (Section 6). (c) not as it stands (Section 7).

## 0. Notation

Σ is the plane of real traceless diagonal matrices λ = diag(λ_1,λ_2,λ_3), 𝒞 = {λ_1 ≥ λ_2 ≥ λ_3} ⊂ Σ, S_3 acts on Σ by permutations. Δ(λ) = (λ_1-λ_2)(λ_2-λ_3)(λ_1-λ_3); it is alternating under S_3. On Σ I use the orthonormal coordinates x_1 = ⟨q,λ⟩, x_2 = ⟨q',λ⟩ and, on 𝒞, p = λ_1-λ_2 ≥ 0, r = λ_2-λ_3 ≥ 0. So

(0.1) x_1 = (p+r)/√2, x_2 = (r-p)/√6, 𝒞 = {x_1 ≥ √3|x_2|}, pr = N/2 with N := x_1²-3x_2², Δ = pr(p+r) = x_1N/√2.

N = 0 on the two walls of 𝒞. Let K be an invariant convex body. Every orbit meets Σ in an S_3-orbit, so K is determined by the S_3-invariant set K_Σ = K∩Σ, which is convex, and by Ω = K∩𝒞. The centroid of K is fixed by SU(3), so it is 0, and 0 is an interior point. Let ∂'Ω = ∂K∩𝒞 (without the walls), dℓ its length element, ν = (ν_1,ν_2) the outer normal of K_Σ in Σ, which exists at almost every point of ∂'Ω, and x∧ν = x_1ν_2-x_2ν_1.

**Lemma 0.1.** For almost every x ∈ ∂'Ω the outer normal of K at x is ν(x) ∈ Σ, and ν(x) ∈ 𝒞. In particular ν_1 ≥ √3/2.
*Proof.* Let x have distinct eigenvalues and let ν be the normal of K_Σ at x. Let ν̃ be an outer normal of K at x. As the orbit of x lies in K, ν̃ is orthogonal to the tangent space {[X,x]: X skew-Hermitian} of the orbit, which consists of all matrices with zero diagonal; so ν̃ ∈ Σ, and ν̃ = ν. Let x' arise from x = diag(λ_1,λ_2,λ_3) by exchanging the i-th and the j-th diagonal entry, i < j. Then x' ∈ K and 0 ≤ ⟨ν,x-x'⟩ = (n_i-n_j)(λ_i-λ_j), where n_1, n_2, n_3 are the diagonal entries of ν. So ν ∈ 𝒞. ∎

## 1. Two classical formulas

(1.1) *Integration.* The orbit of λ ∈ 𝒞 has the 6-dimensional volume kΔ(λ)² with a constant k > 0. So ∫_K f dx = k∫_Ω fΔ²dλ and ∫_{∂K}f(ν)dℋ⁷ = k∫_{∂'Ω}f(ν)Δ²dℓ for invariant f.
(1.2) *Orbit averages (Harish-Chandra, Itzykson-Zuber).* If f = f_3''' on ℝ, then for u, λ ∈ Σ with Δ(u)Δ(λ) ≠ 0
∫_{SU(3)} f(⟨u,gλg*⟩)dg = (2/(Δ(u)Δ(λ))) Σ_{w∈S_3} sgn(w) f_3(⟨u,wλ⟩).
(For f(y) = e^{zy} this is the formula ∫e^{z tr(ugλg*)}dg = 2det(e^{zu_iλ_j})/(z³Δ(u)Δ(λ)); the general case follows by superposition. References: Harish-Chandra, *Differential operators on a semisimple Lie algebra*, Amer. J. Math. 79 (1957), 87-120; C. Itzykson, J.-B. Zuber, *The planar approximation II*, J. Math. Phys. 21 (1980), 411-421. The normalization is confirmed by the unit ball and by the Monte Carlo test in Section 8. Changing f_3 by a quadratic polynomial does not change the alternating sum.)

**Lemma 1.1.** For u ∈ Σ∩S⁷ with Δ(u) ≠ 0
(1.3) vol_7(K∩(u^⊥+tu)) = (k/Δ(u))∫_{K_Σ}Δ(λ)(⟨u,λ⟩-t)_+² dλ,
(1.4) P_K(u) = (k/(24Δ(u)))∫_{∂'Ω}(Δ(λ)²/Δ(ν))Σ_w sgn(w)h(⟨u,wν⟩)dℓ(λ), h(y) = |y|³y.
*Proof.* Apply (1.1) and (1.2) with f_3(y) = (y-t)_+³/6, f = 1_{y>t}: vol{x ∈ K: ⟨x,u⟩ > t} = (2k/Δ(u))∫_ΩΔ(λ)Σ_w sgn(w)f_3(⟨u,wλ⟩)dλ = (k/(3Δ(u)))∫_{K_Σ}Δ(λ)(⟨u,λ⟩-t)_+³dλ, since Δ is alternating. Differentiate in -t. For (1.4) use P_K(u) = ½∫_{∂K}|⟨u,ν⟩|dℋ⁷, (1.1), Lemma 0.1 and (1.2) with f = |y|, f_3 = y|y|³/24. ∎

Here Δ(ν)^{-1}Σ_w sgn(w)h(⟨u,wν⟩) is meant as its continuous extension if ν lies on a wall of 𝒞. For |ν| = 1 at most one of the factors p, r of Δ(ν) is small. Combining w with w composed with the corresponding transposition shows that the quotient is a difference quotient of h; since the second derivative of h(⟨u_ε,·⟩) in ε is a C¹ function on Σ (h'' = 12y|y|), the quotient has, for u = u_ε, a second derivative in ε that is continuous in (ε,ν).

For u = u_ε the three factors of Δ are √2cos(60°+ε), √2cos(60°-ε), √2cos ε, so

(1.5) Δ(u_ε) = cos(3ε)/√2.

**Lemma 1.2.** a is of class C² near (0,0); ε ↦ P_K(u_ε), A_K(u_ε) are of class C² near 0 and even; a(-ε,t) = a(ε,-t).
*Proof.* By (1.3) the second derivatives of a are integrals of Δ times quadratic polynomials over K_Σ∩{⟨u_ε,λ⟩ > t} (and lower order terms), which are continuous in (ε,t). For P_K see the remark after Lemma 1.1. Exchanging λ_1 and λ_3 maps q to -q and q' to q', so -u_ε lies in the orbit of u_{-ε}. This gives the symmetries. ∎

## 2. The identity at q

**Proposition 2.1.** (d²/dε²)(P_K-A_K)(u_ε)|_{ε=0} = 9(P_K-A_K)(q).
*Proof.* Let y = ⟨q,·⟩, z = ⟨q',·⟩. As u_0' = q', u_0'' = -q, for a function Φ of class C² on ℝ, (d²/dε²)Φ(⟨u_ε,λ⟩)|_0 = Φ''(y)z²-Φ'(y)y (for Φ(y) = y_+² this holds outside the line y = 0, which is enough under the integral sign). By (1.5), for each of the functions w(ε) = A_K(u_ε), P_K(u_ε), (d²/dε²)(w cos 3ε)|_0 = w''(0)-9w(0).
*A_K.* By (1.3), A_K(u_ε)cos 3ε = √2k∫_{K_Σ}Δ⟨u_ε,λ⟩_+²dλ, so A''-9A = 2√2k∫_{K_Σ∩{y>0}}Δ(z²-y²)dλ. The set {y > 0} = {λ_1 > λ_3} consists of the chambers 𝒞, (12)𝒞, (23)𝒞, and Δ has the signs +, -, - there. So for every function φ on Σ

(2.1) ∫_{K_Σ∩{y>0}}Δφ dλ = ∫_ΩΔ[φ(λ_1,λ_2,λ_3)-φ(λ_2,λ_1,λ_3)-φ(λ_1,λ_3,λ_2)]dλ.

With z = √(3/2)λ_2 and y = (λ_1-λ_3)/√2 the bracket for φ = z²-y² is -(2/3)(p²+4pr+r²) = -2(x_1²-x_2²). Hence A''-9A = -4√2k∫_ΩΔ(x_1²-x_2²)dλ.
*P_K.* By (1.4), P''-9P = (√2k/24)∫_{∂'Ω}(Δ²/Δ(ν))Σ_w sgn(w)(12y|y|z²-4y|y|³)(wν)dℓ. For ν ∈ 𝒞 with the numbers p, r, the values (|y|,|z|) are ((p+r)/√2,|r-p|/√6), (r/√2,(2p+r)/√6), (p/√2,(p+2r)/√6), each for two permutations with the same contribution, and the sum is -16pr(p+r)² = -16Δ(ν)(p+r) = -16√2Δ(ν)ν_1. Hence P''-9P = -(4k/3)∫_{∂'Ω}Δ²ν_1dℓ = -(4k/3)∫_Ω∂_1(Δ²)dλ by the divergence theorem, since Δ = 0 on the walls. By (0.1), ∂_1(Δ²) = 2Δ∂_1Δ = 3√2Δ(x_1²-x_2²). So P''-9P = -4√2k∫_ΩΔ(x_1²-x_2²)dλ = A''-9A. ∎

## 3. Formulas at q

**Proposition 3.1.** With N = x_1²-3x_2²,

(3.1) A_K(q) = (k/2)∫_Ω x_1N²dλ,
(3.2) P_K(q) = (k/96)∫_{∂'Ω}x_1²N²(7ν_1²+3ν_2²)/ν_1 dℓ,
(3.3) (P_K-A_K)(q) = (k/32)∫_{∂'Ω}N²(x∧ν)²/ν_1 dℓ,
(3.4) a_tt(0,0) = -2k∫_Ω x_1N dλ = -(k/2)∫_{∂'Ω}N²ν_1dℓ < 0,
(3.5) a_tε(0,0) = -4k∫_Ω x_1x_2N dλ = (k/4)∫_{∂'Ω}N²(x∧ν)dℓ.

*Proof.* (3.1): By (1.3), (1.5) and (2.1) with φ = y², A_K(q) = √2k∫_ΩΔ·½[(p+r)²-r²-p²]dλ = √2k∫_ΩΔpr dλ, and Δpr = x_1N²/(2√2).
(3.2): As in Section 2, Σ_w sgn(w)h(⟨q,wν⟩) = ½[(p+r)⁴-p⁴-r⁴] = pr(2p²+3pr+2r²) for ν ∈ 𝒞. So P_K(q) = (√2k/24)∫_{∂'Ω}Δ²Ψ(ν)dℓ, Ψ = (2p²+3pr+2r²)/(p+r) = 2(p+r)-pr/(p+r) = 2√2ν_1-(ν_1²-3ν_2²)/(2√2ν_1) = (7ν_1²+3ν_2²)/(2√2ν_1), and Δ² = x_1²N²/2.
(3.3): Since x_1²(7ν_1²+3ν_2²)/ν_1 - 3(x∧ν)²/ν_1 = (7x_1²-3x_2²)ν_1+6x_1x_2ν_2, and N = 0 on the walls, the divergence theorem gives
P_K(q)-(k/32)∫_{∂'Ω}N²(x∧ν)²/ν_1dℓ = (k/96)∫_Ω div(N²(7x_1²-3x_2²), 6N²x_1x_2)dλ = (k/96)∫_Ω 48x_1N²dλ = A_K(q).
(The divergence is 2N[2x_1(7x_1²-3x_2²)-36x_1x_2²]+20x_1N² = 28x_1N²+20x_1N².)
(3.4): By (1.3), a_tt(0,0) = 2√2k∫_{K_Σ∩{y>0}}Δdλ = -2√2k∫_ΩΔdλ by (2.1) with φ = 1, and ∂_1(N²) = 4x_1N.
(3.5): a_t(ε,t) = -(2k/Δ(u_ε))∫_{K_Σ}Δ(⟨u_ε,λ⟩-t)_+dλ. As Δ(u_ε) is even in ε, a_tε(0,0) = -2√2k∫_{K_Σ∩{y>0}}Δz dλ = -2√2k√(3/2)∫_ΩΔ(λ_2-λ_1-λ_3)dλ = -2√2k√(3/2)∫_Ω2Δλ_2dλ = -4√2k∫_ΩΔx_2dλ = -4k∫_Ωx_1x_2N dλ. And x∧ν = ⟨(-x_2,x_1),ν⟩, div(N²(-x_2,x_1)) = 2N(-x_2·2x_1-x_1·6x_2) = -16x_1x_2N. ∎

## 4. The inequality

By the Cauchy-Schwarz inequality, as ν_1 > 0,

(4.1) (∫_{∂'Ω}N²(x∧ν)dℓ)² ≤ ∫_{∂'Ω}N²(x∧ν)²/ν_1dℓ · ∫_{∂'Ω}N²ν_1dℓ.

By (3.3)-(3.5) this says a_tε(0,0)²/(k/4)² ≤ (32/k)(P_K-A_K)(q)·(2/k)|a_tt(0,0)|, that is

(4.2) a_tε(0,0)²/|a_tt(0,0)| ≤ 4(P_K-A_K)(q).

With Lemma 1.2 and Proposition 2.1, Claim 3 is proved. ∎

**Corollary 4.1.** (P_K-A_K)(q) = 0 only if K is a ball. *Proof.* By (3.3), x∧ν = 0 almost everywhere on ∂'Ω. Along the curve x∧ν dℓ = -x·dx (up to the orientation) is -½d|x|², so |x| is constant on ∂'Ω, and K is a ball. ∎

## 5. Claims 1 and 2

Let P_K = c_2 and M_K = c_1 in a neighbourhood of {u ∈ S⁷: det u = 0}. This set is the orbit of q (eigenvalues μ, 0, -μ), so P_K(u_ε) = c_2, M_K(u_ε) = max_t a(ε,t) = c_1 for |ε| < ε_0.
By Lemma 1.2 a(0,·) is even, and by the Brunn-Minkowski theorem a(0,·)^{1/7} is concave on its support; with a_tt(0,0) < 0 it follows that t = 0 is the only maximum of a(0,·), so a(0,0) = c_1, and the maxima of a(ε,·) tend to 0 for ε → 0. By Lemma 1.2 the first derivatives of a vanish at (0,0) (A_K(u_ε) = a(ε,0) is even in ε). So near (0,0)
a(ε,t) = c_1+½(a_εεε²+2a_tεεt+a_ttt²)+o(ε²+t²),
with the derivatives at (0,0). Taking the maximum over t, c_1 = c_1+½(a_εε-a_tε²/a_tt)ε²+o(ε²). So

(5.1) a_εε(0,0) = a_tε(0,0)²/a_tt(0,0) = -a_tε(0,0)²/|a_tt(0,0)|.

On the other hand P_K(u_ε) is constant and A_K(u_ε) = a(ε,0), so Proposition 2.1 gives -a_εε(0,0) = 9(P_K-A_K)(q). With (4.2)

9(P_K-A_K)(q) = a_tε(0,0)²/|a_tt(0,0)| ≤ 4(P_K-A_K)(q).

As P_K ≥ A_K, (P_K-A_K)(q) = 0, and K is a ball by Corollary 4.1. This proves Claim 2 and Claim 1. ∎

Only this is used: P_K(u_ε) and max_t a(ε,t) are constant up to o(ε²) for ε → 0. It is even enough that (P_K-M_K)(u_ε) is constant up to o(ε²): then (P_K-A_K)(u_ε) = c+½(a_tε²/|a_tt|)ε²+o(ε²), and Proposition 2.1 gives the same equation.

*Consequence.* With Section 7 of `blind_reconstruction_A.md`: if Γ ⊂ O(8) is a closed group with an orbit of codimension at most one in S⁷, then every Γ-invariant convex body in ℝ⁸ with P_K and M_K constant is a ball. (The only case there that needed closeness is the one of SU(3)-invariant bodies.)

## 6. Question (b): the constant 4

*It is best possible.* Write points of 𝒞 as ρ(cos ψ, sin ψ), |ψ| ≤ π/6; then N = ρ²cos 3ψ/cos ψ, and on the curve ρ = ρ(ψ), up to the common factor dψ, (x∧ν)dℓ = -ρρ' and ν_1dℓ = ρcos ψ+ρ'sin ψ. Let φ be a smooth function with φ'(ψ) = χ(ψ)cos ψ, where 0 ≤ χ ≤ 1 is smooth, χ = 0 near ±π/6 and χ = 1 for |ψ| ≤ π/6-η. Then φ is constant near the walls, so it defines a smooth invariant function on S⁷, and for small δ > 0, ρ = 1+δφ is the radial function of an invariant convex body. For δ → 0 the quotient of the two sides of (4.1) tends to
(∫N_0²χcos ψ dψ)²/(∫N_0²χ²cos ψ dψ·∫N_0²cos ψ dψ), N_0 = cos 3ψ/cos ψ,
and this tends to 1 for η → 0. So a_tε²/(|a_tt|(P_K-A_K)(q)) comes arbitrarily close to 4.
*Equality holds only for balls.* Equality in (4.1) means x∧ν = cν_1 almost everywhere with a constant c, that is (x-(0,-c))∧ν = 0: the curve ∂'Ω lies on a circle with the centre (0,-c), and the normals at its points are the radial directions of this circle. At the end points on the walls x_2 = ±x_1/√3 the normal must lie in 𝒞 (Lemma 0.1 and continuity), |ν_2| ≤ ν_1/√3. With ν parallel to (x_1,x_2+c) this gives c ≤ 0 at the upper wall and c ≥ 0 at the lower wall. So c = 0, and K is a ball.
In the proof of Claims 1 and 2 any constant less than 9 would be enough.

## 7. Question (c): the other groups

The proof does not carry over as it stands. What is general is the following. For m = 1, 2, 4, 8 the function P_K-A_K satisfies one linear relation ℓ_m(P_K-A_K) = 0 at the orbit {F = 0} (`blind_reconstruction_A.md`, Section 4). For SU(3), m = 2, it is Proposition 2.1: it contains only the second derivative in ε, and exactly this derivative is determined, through (5.1), by the second derivatives of a at (0,0). For Sp(3) and F_4 (m = 4, 8) the relation contains the derivatives of P_K-A_K up to the order m = 4, 8 at ε = 0, so one needs the Taylor expansion of max_t a(ε,t) up to this order and an inequality for it; the second order inequality (4.2) alone is not enough. For SO(3) (m = 1) the relation is not local: it contains the values of P_K-A_K for all u, so a statement like Claim 2 cannot be obtained in this way. The explicit formula (1.2) is also special to SU(3). A formula like (3.3) exists in general: with U(x) = ∫_G|⟨x,gq⟩|dg, (P_K-A_K)(q) = ½∫_{∂K}[U(ν)-⟨∇U(x),ν⟩]dℋⁿ(x), and for SU(3), U is a multiple of (7x_1²+3x_2²)/x_1 on 𝒞.

## 8. Programs

`code_blind_A/su3_plane_check.py` (output `su3_plane_check_output.txt`): the polynomial identities of Sections 2 and 3 (exact); the formulas (3.1)-(3.5) for random polygons K_Σ and against a Monte Carlo integration in ℝ⁸; the sharpness of 4. No proof depends on it. Literature: see Section 9 of `blind_reconstruction_A.md`; I found no source for the results of this part.
