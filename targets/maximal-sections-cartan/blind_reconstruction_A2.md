Curated by Paata Ivanisvili

# Blind reconstruction A2: convex bodies with the symmetry of Cartan's cubic, near the ball in the Hausdorff metric (N110)

Source: `blind_statements_A2.md` (md5 ba683a79ee53adc0f22bb9ada0f22db4). Read at 12:21 PT, first version 12:26 PT, final version 12:54 PT, 22 December 2026. Level 1: the hints file was not opened. Part 1 means `blind_reconstruction_A.md`; its numbers are quoted as (I.3.3) etc.

## Verdicts

| Claim | Verdict | What is proved here |
|---|---|---|
| 1 (uniqueness near the ball in the Hausdorff metric) | VALID | complete proof (Section 4) |
| 2 (strong concavity of the section function) | VALID | complete proof (Section 2) |
| 3 (exact formula for the mean of P_K - A_K) | VALID | complete proof (Section 1) |
| 4 (cohomogeneity one) | VALID | complete proof (Section 5); Münzner, Cartan and Aleksandrov quoted as in part 1 |

Question (b): for m = 2 closeness can be omitted (part 3, `blind_reconstruction_A3.md`); for m = 1, 4, 8 not decided, see Section 6.

## 0. Conventions

Notation of part 1: n = 3m+1, d = n+1, F the cubic form, s = F(u), C_u = S^n∩u^⊥, κ_n = vol(B^n), ω = nκ_n = |S^{n-1}|, E the mean value over S^n, W = λ_1-λ_3, m_f(u) the mean value of ∂_uf over C_u, ρ = ρ_K the radial function, D = M_K-A_K, S_u(t) = vol_n(K∩(u^⊥+tu)). "Smooth" means C^∞. Let (1-ε)B ⊂ K ⊂ (1+ε)B, ε ≤ 1/10. C denotes constants that depend only on m, C(δ) constants that depend only on m and δ.

**Lemma 0.1.** ρ is Lipschitz, and |∇ρ| ≤ C√ε almost everywhere on S^n. *Proof.* Let α be the angle between x ∈ ∂K and an outer normal ν at x. Then |x|cos α = h_K(ν) ≥ 1-ε, so cos α ≥ (1-ε)/(1+ε). Where ρ is differentiable, |∇ρ|/ρ = tan α. ∎

## 1. Claim 3

Let K be a convex body in ℝ^{n+1} with 0 in its interior, P_K ≡ κ_n. Cauchy's formula ∫_{S^n}P_K dH^n = κ_nH^n(∂K) (it is ½∫∫|⟨u,v⟩|dS_K(v)dH^n(u), and ½∫_{S^n}|⟨u,v⟩|dH^n(u) = κ_n) gives H^n(∂K) = |S^n|. The radial projection ∂K → S^n is bi-Lipschitz with the Jacobian |x|^{-n}cos α(x). Hence ∫_{S^n}ρ^n dH^n = ∫_{∂K}cos α dH^n, and the mean value of A_K(u) = (1/n)∫_{C_u}ρ^n is κ_n times the mean value of ρ^n. So with the normalized measure σ

∫(P_K-A_K)dσ = κ_n - (κ_n/|S^n|)∫_{∂K}cos α dH^n = (κ_n/|S^n|)∫_{∂K}(1-cos α)dH^n. ∎

Without the assumption on P_K the same computation gives, since H^n(∂K) = ∫ρ^n(1+|∇ρ|²/ρ²)^{1/2} and 1/cos α = (1+|∇ρ|²/ρ²)^{1/2},

(1.1) E(P_K-A_K) = κ_nE[ρ^n((1+|∇ρ|²/ρ²)^{1/2}-1)] ≥ (κ_n/2)(1-Cε)E|∇ρ|²

for every convex body with (1-ε)B ⊂ K ⊂ (1+ε)B (the inequality by Lemma 0.1).

## 2. Claim 2

*Reduction to smooth bodies.* K is a limit in the Hausdorff metric of invariant bodies K_j whose support functions are smooth with positive radii of curvature: regularize h_K by h_j(x) = ∫h_K(x+|x|z)ζ_j(|z|)dz + |x|/j (Schneider, *Convex Bodies: The Brunn-Minkowski Theory*, Theorem 3.4.1; this operation commutes with O(d), so the K_j are invariant). For |t| ≤ ½ the volumes S_u^{K_j}(t) converge to S_u^K(t), and concavity is preserved under limits. So it is enough to prove the claim for bodies K with smooth boundary of positive curvature, with ε and t_0 that depend only on η and m. We show S_u'' ≤ -(1-η)ω on [-t_0,t_0].

*Notation.* Let g = g_K be the gauge function of K, convex and homogeneous of degree 1, smooth outside 0. On S^n, g = 1/ρ is an invariant function, g = Q(F), Q smooth on (-1,1). As |∇F|² = 9(1-F²) on S^n, Lemma 0.1 gives

(2.1) |Q'(σ)| ≤ C(δ)√ε for |σ| ≤ 1-δ.

Let N = ∇F/|∇F| on S^n; along the geodesic in the direction N, F = cos 3ψ. So convexity of g in this great circle, g+∂²g/∂ψ² ≥ 0, says 9(1-σ²)Q'' - 9σQ' + Q ≥ 0. Hence Q'' ≥ -C(δ) for |σ| ≤ 1-δ, and with (2.1)

(2.2) ∫_{|σ|≤1-δ}|Q''(σ)|dσ ≤ C(δ).

For u ∈ S^n, v ∈ C_u and |t| ≤ t_0 let r = r(v,t) > 0 be defined by x = rv+tu ∈ ∂K, and let y = x/|x| ∈ S^n. Then S_u(t) = (1/n)∫_{C_u}r^n dσ_{n-1}(v), where σ_{n-1} is the surface measure of C_u.

*Derivatives.* From g(rv+tu) = 1: r_t = -g_u/g_v and -r_tt = D²g(x)[ζ,ζ]/g_v with ζ = u+r_tv, where g_u = ⟨∇g(x),u⟩ and so on. Since ∇g(x) = g(y)y+∇_Sg(y), |∇_Sg| ≤ C√ε and |⟨y,u⟩| ≤ Ct_0,

(2.3) |r_t| ≤ C(t_0+√ε), |r-1|, |g_v-1| ≤ C(t_0²+√ε), and |∇_vr| ≤ C√ε

(∇_v is the gradient on C_u; for ξ ∈ T_vC_u, g_v∂_ξr = -r⟨∇g(x),ξ⟩ = -r⟨∇_Sg(y),ξ⟩ because ξ ⊥ y). As D²g(x)x = 0, we may replace ζ by its component ζ_T orthogonal to y, |ζ_T| = 1+O(t_0+√ε), and with D²g(y) = ∇²_Sg+g·Id on T_yS^n

(2.4) |x|D²g(x)[ζ,ζ] = g(y)|ζ_T|² + Q'(F(y))∇²F(ζ_T,ζ_T) + Q''(F(y))(dF_y(ζ_T))².

*The good set.* For δ > 0 let χ = χ_{u,δ} be a smooth function on C_u of the form χ_1(F(v))χ_2(|∇_vF(v)|²), with 0 ≤ χ ≤ 1 and bounds C(δ) for its derivatives, such that χ = 0 where |F(v)| ≥ 1-δ or |∇_vF(v)| ≤ δ, and χ = 1 where |F(v)| ≤ 1-2δ and |∇_vF(v)| ≥ 2δ. For every u the set {v ∈ C_u: |F(v)| = 1 or ∇_vF(v) = 0} has measure 0: F restricted to C_u is a real-analytic function on a connected manifold, and it is not constant, because it is odd and not 0 (the cubic form F does not vanish on a hyperplane: for u = diag(λ) take v = the matrix with the off-diagonal entries 1, 1, 1; tr v³ = 6). By compactness (the measures of the closed sets {|F(v)| ≥ 1-2δ or |∇_vF| ≤ 2δ} are upper semicontinuous in u and decrease to 0 for δ → 0)

(2.5) σ_{n-1}(C_u) - ∫χdσ_{n-1} ≤ b(δ), b(δ) → 0 for δ → 0, uniformly in u.

*The estimate.* We have S_u'' = ∫_{C_u}[r^{n-1}r_tt + (n-1)r^{n-2}r_t²]. Here r_tt ≤ 0 because g is convex, so we may insert χ in the first term. With (2.3), (2.4), (2.1)

(2.6) S_u''(t) ≤ C(t_0+√ε) + C(δ)√ε - (1-C(t_0+√ε))∫χdσ_{n-1} - I, I = ∫_{C_u}χ ϖ Q''(f)dσ_{n-1},

f(v) = F(y(v)), ϖ = r^{n-1}(dF_y(ζ_T))²/(|x|g_v). Let t_0 and ε be so small, depending on δ, that |f-F| ≤ δ/4 and |∇_v(f-F)| ≤ δ/4 (possible by (2.3), since |y-v| ≤ C(t_0+√ε) and the derivative of y in v differs from the identity by at most C(t_0+√ε)). On supp χ, |f| ≤ 1-δ/2 and |∇_vf| ≥ δ/2. Since Q''(f) = ⟨∇_v(Q'(f)),∇_vf⟩/|∇_vf|², integration by parts gives

I = -∫_{C_u}Q'(f) div(χ ϖ ∇_vf/|∇_vf|²)dσ_{n-1}.

The divergence contains first derivatives of ϖ and second derivatives of f in v. These contain at most second derivatives of r in v and first derivatives of r_t and of ∇g(x) in v, which by differentiation of g(rv+tu) = 1 are bounded by C(1+|D²g(x)|) ≤ C(δ)(1+|Q''(f)|) on supp χ. So by (2.1)

|I| ≤ C(δ)√ε∫_{supp χ}(1+|Q''(f(v))|)dσ_{n-1}(v) ≤ C(δ)√ε(1+∫_{|σ|≤1-δ/2}|Q''(σ)| ∫_{{f=σ}∩supp χ}|∇_vf|^{-1}dH^{n-2} dσ) ≤ C(δ)√ε

by the coarea formula and (2.2). (The level sets {f = σ}∩supp χ have area ≤ C(δ): in balls of a fixed radius r_0(δ) the gradient ∇_vf differs from a constant vector of length ≥ δ/2 by at most δ/4·(1+o(1)) if r_0 and the C¹-distance of f and F are small, so there the level sets are Lipschitz graphs.)
Now choose δ with b(δ) < ηω/4, then t_0 and ε small. By (2.5), (2.6), S_u'' ≤ -(1-η)ω on [-t_0,t_0] for all u. ∎

## 3. Two facts for bodies without smoothness

**Lemma 3.1.** Let K be an invariant convex body with P_K ≡ c_2. Then A_K ∈ H^{1+3m/2}(S^n), so ℓ_m(P_K-A_K) is defined, and ℓ_m(P_K-A_K) = 0.
*Proof.* ρ^n is Lipschitz, so ρ^n ∈ H¹ and A_K = R(ρ^n/n) ∈ H^{1+3m/2} (Section 3 of part 1); 1+3m/2 > m+½ and, for m = 1, 5/2 > 3/2. By (I.3.3), ℓ_m(A_K) = a_m∫(ρ^n/n)ΔW dσ. As in Section 4 of part 1 this is a_m∫_{∂K}⟨∇W(x),ν(x)⟩dH^n(x) (divergence theorem for a Lipschitz domain). For almost every x ∈ ∂K, x is regular and ∂K is differentiable at x; the proof of (I.1.3) uses only this, so ⟨∇W(x),ν(x)⟩ = W(ν(x)) by (I.4.1), and ℓ_m(A_K) = a_m∫W dS_K. On the other hand c_2 = P_K = ½C(S_K), so the even part of S_K is a multiple of the surface measure, S_K^{even} = bσ, and by (I.3.2), c_2 = ℓ_m(½C(bσ)) = a_m∫W dS_K. ∎

**Lemma 3.2.** Let K be invariant. For every u ∈ S^n, S_u is differentiable at 0 and S_u'(0) = ω m_f(u) with the Lipschitz function f = ρ^{n-1}/(n-1).
*Proof.* ρ is a Lipschitz function of ψ, F = cos 3ψ, and 1/ρ + (1/ρ)'' ≥ 0 on the great circles normal to the orbits, so ρ is differentiable at all points of S^n outside countably many orbits {F = σ_i} and {F = ±1}. Each of these sets meets C_u in a set of measure 0, as F is a non-constant analytic function on C_u. Where ρ is differentiable at v, ∂_tr(v,0) = ∂_uρ(v)/ρ(v), and the difference quotients of r(v,·) are bounded; so (I.6.3) holds by dominated convergence. ∎

## 4. Claim 1

Let K be as in Claim 1, P_K ≡ c_2, M_K ≡ c_1, D = M_K-A_K = c_1-A_K. By Lemma 3.1, D is a function of class C^m of s near s = 0 (C^{1,α} for m = 1), and as in part 1, D(0) = 0 and c_2-c_1 = -ℓ_m(D). Taking the mean value of P_K-A_K = c_2-c_1+D,

(4.1) E(P_K-A_K) = E(D)-ℓ_m(D).

*An upper bound for D.* Let η > 0 be given and let ε be small. For |t| ≥ C√ε, S_u(t) ≤ κ_n((1+ε)²-t²)_+^{n/2} < κ_n(1-ε)^n ≤ S_u(0). So the maximum of S_u is attained in [-t_0,t_0], and by Claim 2 and Lemma 3.2 S_u(t) ≤ S_u(0)+tS_u'(0)-(1-η)ωt²/2 there. Hence

(4.2) 0 ≤ D(u) ≤ S_u'(0)²/(2(1-η)ω) = (1-η)^{-1}(ω/2)m_f(u)² for all u.

*m = 1.* E(D)-ℓ_1(D) = ∫_0^1D(1+s^{-2})ds ≤ (1-η)^{-1}(ω/2)𝓛(f_o), with 𝓛 and the odd part f_o of f as in part 1.
*m = 2.* m_f is odd in s and m_f ∈ H^{3m/2} = H³ is of class C² near s = 0. So D''(0) = lim 2D(s)/s² ≤ (1-η)^{-1}(ω/2)·2m_f'(0)², and E(D)-ℓ_2(D) = E(D)+D''(0) ≤ (1-η)^{-1}(ω/2)𝓛(f_o).
*m = 4, 8.* The function S(u,t) = S_u(t) is the Radon transform of the indicator function 1_K. The Radon transform maps L² functions with support in 2B boundedly to H^{n/2} of (u,t) (locally; n = d-1), and 1_K → 1_B in L² for ε → 0. Near {F = 0} an invariant function of (u,t) is a function of the two variables (s,t), and H^{n/2} ⊂ C^{j} in two variables for j < n/2-1 = (3m-1)/2. Since m < (3m-1)/2 for m = 4, 8, S is of class C^m near s = 0, t = 0 (in fact C^5, resp. C^{11}), and its distance in C^{m} to the function κ_n(1-t²)^{n/2} of the unit ball tends to 0 for ε → 0, on |s| ≤ s_0, |t| ≤ s_0. Now the argument of part 1 applies: S_u'(t) = 0 gives t(u) = S_u'(0)q(u) and D = S_u'(0)²Γ(u), where q and Γ are of class C^{m-2} in s near 0 and Γ → 1/(2ω) in C^{m-2} for ε → 0. (For m = 4, 8 the derivatives S_tt enter up to the order m-2, so the C^m-norm of S is enough.) With ψ = m_f = Σψ_is^i near 0, ψ ∈ H^{3m/2} ⊂ C^{m-1}, the Taylor coefficients D_{2k}, k ≤ m/2, differ from those of (ω/2)ψ² by at most o(1)Σ_{i<m, odd}ψ_i², o(1) → 0 for ε → 0, and ψ_i² ≤ A_i(1/n)E|∇f_o|² (proof of Proposition I.5.1). With (4.2) for E(D),
E(D)-ℓ_m(D) ≤ (1-η)^{-1}(ω/2)𝓛(f_o) + o(1)E|∇f_o|².

*Conclusion.* By Proposition I.5.1, 𝓛(f_o) ≤ θ_m(1/n)E|∇f_o|² with θ_m < 1, and E|∇f_o|² ≤ E|∇f|² ≤ (1+Cε)E|∇ρ|². With (1.1), (4.1) and ω/n = κ_n,

(κ_n/2)(1-Cε)E|∇ρ|² ≤ (κ_n/2)[(1-η)^{-1}θ_m + o(1)]E|∇ρ|².

Choose η with (1-η)^{-1}θ_m < 1 and then ε small. So ∇ρ = 0 almost everywhere, ρ is constant, and K is a ball. ∎

## 5. Claim 4

Sections 7.1-7.3 of part 1 do not use any smoothness: 7.1 (if P_K = M_K, then K is a ball), 7.2 (K = -K and P_K constant) and the classification of the groups are for all convex bodies. The only place where closeness is used is the case g = 3, d ∈ {5,8,14,26}: there, after an isometry of ℝ^d that fixes 0, K is invariant under G, the inclusions (1-ε)B ⊂ K ⊂ (1+ε)B are preserved, and Claim 1 applies with the smallest of the four numbers ε. ∎

## 6. Question (b)

*m = 2.* Yes: by `blind_reconstruction_A3.md` every SU(3)-invariant convex body in ℝ⁸ with P_K and M_K constant is a ball. So in Claim 4 no closeness is needed for d = 8.
*m = 1, 4, 8.* Not decided. For every invariant K with P_K and M_K constant, (4.1) and the equality in (1.1) hold without closeness, that is

κ_nE[ρ^n((1+|∇ρ|²/ρ²)^{1/2}-1)] = E(D)-ℓ_m(D), D = M_K-A_K.

I have no proof that this is impossible for bodies far from the ball, and no example; numerical values for m = 1 are given in Section 8 of part 1. In general it is an open question whether M_K ≡ c_1 and P_K ≡ c_2 with c_1 < c_2 are compatible (Nazarov, Ryabogin, Zvavitch, arXiv:1112.3976, Introduction).
