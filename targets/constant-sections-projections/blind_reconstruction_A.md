Curated by Paata Ivanisvili

# Blind reconstruction A (N109): bodies of revolution with equal maximal sections and equal projections

Work of 22 December 2026, 01:23 PT to the time given at the end. Level 1 throughout: in the target folder only `blind_statements_A.md` was opened. The hints file was not opened. No sheet, paper or target of N109, N110, N113–N115 was opened. The literature was searched only after the first version (02:17 PT) was saved; see Section 13.

## 0. Verdicts

| Claim | Verdict | Level |
|---|---|---|
| Theorem 1, d = 3 | **VALID** | 1 |
| Theorem 1, all d ≥ 5, odd and even | **VALID** | 1 |
| Theorem 1, "Moreover" (h = 1 + odd polynomial of degree 9; family K_2(c) → K_1 in C^∞) | **VALID** | 1 |
| Corollary | **VALID** | 1 |
| Theorem 2 | **VALID** | 1 |

The statements need no correction. Two sharpenings come for free: the bodies K_2(c) are also pairwise non-congruent, and Theorem 2 holds for every d ≠ 4. For d = 4 the analogue of Theorem 2 is false (Section 12), so the hypothesis d ≠ 4 is natural for this method.

**Route.**
1. With w = h − th', the projections depend only on the even part of w^{d−1}. So we describe K_2 by an odd function ψ, and P_{K_2} = P_{K_1} holds *exactly*.
2. The derivative of the maximal section function is an Abel integral of order ν = (d−2)/2. After inversion the linearized equation is a functional equation k_+U(T_+(z)) − k_−U(T_−(z)) + (smoothing terms) = F, where T_+(z), −T_−(z) are the values of <v,e> at the two ends of the maximal section.
3. K_1 is chosen such that T_+ − T_− has an exact double zero at z_0. This makes room for deformations that vanish for |t| ≤ t_0 and are flat at t_0.
4. For u ⊥ e the maximal section and the projection always agree. This one relation raises the Fredholm index from 0 to 1, so a non-trivial infinitesimal deformation exists. It is unique because, near the ball, a maximum principle holds in the limit.
5. A short Nash–Moser iteration (proved here) gives the family K_2(c).

## 1. Bodies of revolution

d ≥ 3, d ≠ 4, ν = (d−2)/2, |B^j| = volume of the unit ball of R^j, |S^j| = area of the unit sphere. Functions of t = <v,e> are studied on [−1,1]. If f ∈ C^∞[−1,1], then v ↦ f(<v,e>) is C^∞ on S^{d−1}, and convergence in C^∞[−1,1] implies convergence in C^∞(S^{d−1}).

Let h(<v,e>) be a support function with ‖h−1‖_{C^4[−1,1]} ≤ γ, where γ = γ(d) is small ("K is near the ball"). Put

w = h − th', x = th + (1−t²)h', m = x' = w + (1−t²)h''. (1.1)

The boundary point with outer normal v = te + √(1−t²)ω is x(t)e + r(t)ω with r = √(1−t²)·w. The principal radii of curvature are m (once) and w (d−2 times); both are near 1. Since w' = −th'',

(r²)' = −2tw² + 2(1−t²)ww' = −2twm. (1.2)

**Lemma 1.** Let W = w^{d−1}. If W_1 − W_2 is odd, then P_{K_1} = P_{K_2}.

*Proof.* P_K(u) = ½∫|<u,v>| s_K(v)dv (Cauchy) with s_K = m w^{d−2}. By (1.1), t·s_K = tW − (1−t²)W'/(d−1). If W_1 − W_2 is odd, then t(s_1−s_2) is even, so s_1−s_2 is odd and does not contribute. ∎

**Sections.** Let z = 1−<u,e>² ∈ (0,1] and q = √(1−z). For q > 0 a hyperplane orthogonal to u is H = {<X,u> = qp}; it meets the axis at pe. In H the coordinate along the axis is ξ, one coordinate is y = (q/√z)(p−ξ), and d−2 coordinates Y' are free; the volume element is z^{−1/2}dξdY'. The slice of K at height ξ = x(t) is the ball y²+|Y'|² ≤ r(t)². Hence

vol_{d−1}(K∩H) = |B^{d−2}| z^{−(ν+1/2)} J(z,p), J(z,p) = ∫_{−1}^1 Γ(t;z,p)_+^ν m(t)dt, Γ = z r² − (1−z)(x−p)². (1.3)

With ρ² = r²+(x−p)² and Z(t,p) = (x−p)²/ρ²:

**Γ = ρ²·(z − Z(t,p)).** (1.4)

For the ball Z(t,0) = t². So, for |p| ≤ p_0 (a small constant), Z(·,p) is strictly monotone on [¼,1] and on [−1,−¼], Z(±1,p) = 1, and Z < ¼ for |t| < ¼. For z ∈ [¼,1] let T_±(z,p) ∈ [¼,1] solve Z(±T_±,p) = z. As inverse functions of C^∞ functions with non-zero derivative on closed intervals, T_± ∈ C^∞([¼,1]×[−p_0,p_0]); moreover ∂_zT_± > 0, **T_±(1,p) = 1**, and Γ > 0 exactly for −T_− < t < T_+. Write Γ = (T_+−t)(t+T_−)Γ_0. Γ_0 is C^∞ (a second divided difference) and positive. The substitution t = ½(T_+−T_−)+½(T_++T_−)y gives

∫_{−T_−}^{T_+} Γ^{s}f dt = ∫_{−1}^1 (1−y²)^{s} [½(T_++T_−)]^{2s+1}Γ_0^{s} f dy (Re s > −1). (1.5)

**Lemma 2.** If Γ and f depend smoothly on a parameter θ, then ∂_θ∫Γ^νf dt = ∫(νΓ^{ν−1}∂_θΓ·f+Γ^ν∂_θf)dt for every ν > 0.

*Proof.* By (1.5) both sides are analytic in ν for Re ν > 0. For Re ν > 1 the formula is clear. ∎

So ∂_pJ = 2ν(1−z)Ξ with Ξ(z,p) = ∫Γ^{ν−1}(x−p)m dt, and Ξ ∈ C^∞ by (1.5). For the ball Γ = R²−(t−(1−z)p)² with R² = z−z(1−z)p², so Ξ = −c zpR^{2ν−1}, c > 0. Hence, for bodies near the ball, ∂_pΞ ≤ −c' < 0 on [¼,1]×[−p_0,p_0], and there is exactly one p_K(z) ∈ (−p_0,p_0) with Ξ(z,p_K(z)) = 0; p_K ∈ C^∞[¼,1].

**Lemma 3.** For z ∈ [¼,1], M_K(u) = |B^{d−2}|z^{−(ν+1/2)}J(z,p_K(z)). For z = 1, J(1,p) = ∫(1−t²)^ν s_K dt depends only on the even part of W.

*Proof.* For z < 1 the (d−1)-th root of the volume is a concave function of the position of the hyperplane (Brunn), so a critical point with positive volume is a global maximum. For z = 1 use the continuity of M_K. At z = 1, Γ = r² and Γ^νm = (1−t²)^νw^{d−2}m = (1−t²)^νs_K; only the even part of s_K counts, and it depends only on the even part of W (proof of Lemma 1). ∎

From now on T_±(z) := T_±(z,p_K(z)) and Γ(t;z) := Γ(t;z,p_K(z)).

## 2. The set-up

K_1: h_1 = 1+εa, a an odd polynomial, ε small. Suppose that T_+(z_0) = T_−(z_0) =: t_0 ∈ (¾,1) for some z_0 ∈ (¼,1). Let

E = {ψ ∈ C^∞[t_0,1]: ψ^{(j)}(t_0) = 0 for all j ≥ 0}, |ψ|_k = ‖ψ‖_{C^k}.

Extend ψ ∈ E to the odd function ψ̄ on [−1,1] that vanishes on [−t_0,t_0]; it is C^∞. For small ψ let W_ψ = w_1^{d−1}+ψ̄, w_ψ = W_ψ^{1/(d−1)} and

h_ψ(t) = h_1(t) − t∫_0^t (w_ψ−w_1)(τ)τ^{−2}dτ. (2.1)

Then h_ψ−th_ψ' = w_ψ, h_ψ ∈ C^∞, and h_ψ = h_1 for |t| ≤ t_0. For small ψ, m_ψ and w_ψ are positive, so h_ψ is the support function of a convex body K_ψ. **By Lemma 1, P_{K_ψ} = P_{K_1}.**

*Directions with z ≤ z_0.* K_ψ and K_1 coincide in the slab x_1(−t_0) ≤ <X,e> ≤ x_1(t_0). Let z < z_0. The maximal section K_1∩H lies in the interior of the slab. For z ≥ ¼ this follows from T_±(z) < t_0. For z ≤ ¼ the maximal hyperplane of a body near the ball is near the centre; so |<v,u>| is small for the normals v at the points of ∂K_1∩H, and |<v,e>| ≤ √z + small ≤ ½ + small < ¾. So K_ψ∩H' = K_1∩H' for H' = H and for all nearby parallel hyperplanes: K_ψ∩H' is convex, and its part in the slab is K_1∩H', which does not reach the boundary of the slab. So the volume for K_ψ has a local maximum at H, and this is global (Brunn). Hence M_{K_ψ} = M_{K_1} for z < z_0, and by continuity for z = z_0. We also see p_{K_ψ} = p_{K_1} on [¼,z_0].

*Directions with z ≥ z_0.* Let 𝓜(ψ)(z) = J_ψ(z,p_{K_ψ}(z)) − J_1(z,p_{K_1}(z)) for z ∈ [z_0,1]. This function is C^∞ on [¼,1] and vanishes on [¼,z_0]. By Lemma 3, 𝓜(ψ)(1) = 0. So

𝓜(ψ) ∈ H_0 := {k ∈ C^∞[z_0,1]: k flat at z_0, k(1) = 0}, and M_{K_ψ} = M_{K_1} ⟺ 𝓜(ψ) = 0. (2.2)

("Flat" means that all derivatives vanish, including the function itself.)

**Proposition 4.** Let d ≥ 3, d ≠ 4. There are odd polynomials a_ϑ = a_0+ϑa^{(1)} of degree 9 (|ϑ| small) and ε_0 > 0 such that for every ε ∈ (0,ε_0) there is ϑ(ε), with ϑ(ε) → 0 for ε → 0, for which the following holds. The body K_1 with h_1 = 1+εa_{ϑ(ε)} has a point z_0 as above, and there are ψ_c ∈ E, |c| < c_0(ε), with 𝓜(ψ_c) = 0, ∫_{t_0}^1ψ_cτ^{−2}dτ = c, and ψ_c → 0 in C^∞ for c → 0.

**Proposition 4 implies Theorem 1 and the Corollary.** Let K_2(c) = K_{ψ_c}, 0 < |c| < c_0. (1) h_1 → 1 in C^∞ for ε → 0, and h_{ψ_c} → h_1 for c → 0. (2) follows from Lemma 1, the case z ≤ z_0 above, and (2.2). Different c give different ψ_c, hence different W and different bodies. (3) K_1 is not a ball, so its axis of revolution is unique (two different axes would pass through the centroid, and the body would be a ball). Suppose an isometry maps K_1 to K_2(c). Then K_2(c) is not a ball either, and the isometry maps axis to axis. Up to rotations about the axis it is X ↦ X+be or X ↦ X*+be, where X* is the reflection of X in e^⊥. In the first case h_2 = h_1+bt. Since h_2 = h_1 for |t| ≤ t_0, b = 0 and K_2 = K_1, a contradiction to c ≠ 0. In the second case h_2(t) = h_1(−t)+bt, and for |t| ≤ t_0 we get h_1(t)−h_1(−t) = bt, that is, a is linear: a contradiction. ∎ (The same argument shows that K_2(c) and K_2(c') are not congruent for c ≠ c'.) The Corollary is the case of odd d.

Sections 3–8 prove Proposition 4.

## 3. Linearization

For η ∈ E let g be the derivative of h_{ψ+sη} at s = 0. Then g = 0 for |t| ≤ t_0 and, with w = w_ψ,

g − tg' = η̄/((d−1)w^{d−2}), g(t) = −t∫_0^t η̄/((d−1)w^{d−2}τ²)dτ. (3.1)

**Lemma 5.** 𝓜'(ψ)η (z) = 2νz N_ψ(z), N_ψ(z) = ∫_{−T_−(z)}^{T_+(z)} Γ(t;z)^{ν−1} w m g dt, all quantities taken for K_ψ. In particular N_ψ(1) = 0.

*Proof.* (1−z)Ξ = 0 at p = p_{K_ψ}(z), so ∂_pJ = 0 and we may differentiate J at fixed p. We have ẇ = g−tg', ẋ = tg+(1−t²)g', ṁ = ẋ'. By Lemma 2 and integration by parts in ∫Γ^νẋ'dt (Γ^ν vanishes at the ends),

J̇ = ν∫Γ^{ν−1}{Γ̇m − Γ'ẋ}dt, Γ̇ = 2z(1−t²)wẇ−2(1−z)(x−p)ẋ, Γ' = z(r²)'−2(1−z)(x−p)m.

The terms with 1−z cancel. By (1.2), J̇ = ν∫Γ^{ν−1}·2zwm{(1−t²)ẇ+tẋ}dt, and (1−t²)(g−tg')+t²g+t(1−t²)g' = g. The last claim follows from 𝓜(ψ)(1) = 0 for all ψ. ∎

**The unknown U.** For η ∈ E put U(σ) = σ∫_{t_0}^σ ητ^{−2}dτ. The map η ↦ U is a bijection of E with inverse η = σU'−U. Let w_±(σ) = w(±σ), m_±(σ) = m(±σ). Since η̄ is odd, integration by parts in (3.1) gives for σ ∈ [t_0,1]

g(±σ) = ∓(1/(d−1)){w_±^{2−d}U + ℓ_±U}, ℓ_±U(σ) = (d−2)σ∫_{t_0}^σ (U/τ)w_±'w_±^{1−d}dτ. (3.2)

## 4. Inversion of the Abel integral

I^νF(z) = Γ(ν)^{−1}∫_{z_0}^z(z−ζ)^{ν−1}F(ζ)dζ. We use I^aI^b = I^{a+b} and that I^a is injective on L^1. Let ν⁺ = ⌊ν⌋+1.

**Lemma 6.** Let κ ∈ C^∞({z_0 ≤ ζ ≤ z ≤ 1}), f ∈ C^0. Then Γ(ν)^{−1}∫_{z_0}^z(z−ζ)^{ν−1}κ(z,ζ)f(ζ)dζ = I^νG with G(z) = κ(z,z)f(z)+∫_{z_0}^zκ^♯(z,ζ)f(ζ)dζ. Here κ^♯ ∈ C^∞ depends linearly on κ, ‖κ^♯‖_{C^k} ≤ C_k‖κ‖_{C^{k+ν⁺}}, and κ^♯ = 0 if κ does not depend on z.

*Proof.* Call the left side Λ. Let μ(s,ζ) = (Γ(ν)Γ(ν⁺−ν))^{−1}∫_0^1θ^{ν−1}(1−θ)^{ν⁺−ν−1}κ(ζ+θ(s−ζ),ζ)dθ. By Fubini, I^{ν⁺−ν}Λ(s) = ∫_{z_0}^s(s−ζ)^{ν⁺−1}μ(s,ζ)f(ζ)dζ. This function has ν⁺ derivatives, those of order < ν⁺ vanish at z_0, and the ν⁺-th is G with κ^♯ = ∂_s^{ν⁺}[(s−ζ)^{ν⁺−1}μ(s,ζ)], because (ν⁺−1)!μ(s,s) = κ(s,s). So I^{ν⁺−ν}Λ = I^{ν⁺}G = I^{ν⁺−ν}I^νG, and Λ = I^νG. If κ = κ(ζ), then μ = κ(ζ)/(ν⁺−1)! and κ^♯ = 0. ∎

Let Γ_±(σ;z) = Γ(±σ;z). T_±: [z_0,1] → [t_0,1] are C^∞ diffeomorphisms (for K_ψ too, because p_{K_ψ}(z_0) = p_{K_1}(z_0) and the bodies agree for |t| ≤ t_0). Since Γ_±(T_±(ζ);ζ) = 0, we can write Γ_±(T_±(ζ);z) = (z−ζ)Δ_±(z,ζ) with Δ_± ∈ C^∞. For the ball Δ_± = 1, so Δ_± > 0 near the ball. Insert (3.2) in N_ψ and substitute σ = T_±(ζ):

−(d−1)N_ψ(z) = Σ_±(±1)∫_{z_0}^z(z−ζ)^{ν−1}{κ_±(z,ζ)U(T_±(ζ))+κ̃_±(z,ζ)(ℓ_±U)(T_±(ζ))}dζ, (4.1)

κ_± = Δ_±^{ν−1}T_±'(ζ)(m_±w_±^{3−d})(T_±(ζ)), κ̃_± = Δ_±^{ν−1}T_±'(ζ)(m_±w_±)(T_±(ζ)).

By Lemma 6

**−((d−1)/Γ(ν)) N_ψ = I^ν[𝔉_ψU], 𝔉_ψU(z) = k_+(z)U(T_+(z)) − k_−(z)U(T_−(z)) + 𝒦_ψU(z),** (4.2)

k_±(z) = κ_±(z,z) > 0. 𝒦_ψU is a linear combination of ∫_{z_0}^zκ_±^♯U(T_±(ζ))dζ, κ̃_±(z,z)(ℓ_±U)(T_±(z)) and ∫_{z_0}^zκ̃_±^♯(ℓ_±U)(T_±(ζ))dζ. So 𝒦_ψ is bounded from C^0 to C^1. 𝔉_ψ is defined on Y := {U ∈ C^0[t_0,1]: U(t_0) = 0}, with values in Z := {F ∈ C^0[z_0,1]: F(z_0) = 0}. E is dense in Y, so Lemma 5 gives

**I^ν[𝔉_ψU](1) = 0 for all U ∈ Y.** (4.3)

## 5. First order at the ball

Let h = 1+εa with a in a bounded set of odd polynomials of degree ≤ 9, and ψ = 0. For these bodies T_±(z), p_K(z), κ_±, κ̃_±, κ_±^♯, κ̃_±^♯ (for ¼ ≤ ζ ≤ z ≤ 1) are C^∞ functions of z, ζ, ε and the coefficients of a. If U vanishes on [¼,½+c], c > 0, then (3.2)–(4.2) hold with the lower limits t_0 and z_0 replaced by ¼, whether or not T_+ and T_− agree anywhere; we use 𝔉 and 𝒦 in this sense. In this section and in 7.2 the base point of I and I^ν is 0; this makes no difference, because all functions to which they are applied vanish near [0,¼]. At ε = 0: p_K = 0, T_± = √z, w = m = 1, κ_± = 1/(2√ζ), so κ_±^♯ = 0, ℓ_± = 0, 𝒦 = 0. Hence

**𝒦 = ε𝒦̂_ε with 𝒦̂_ε: C^0 → C^1 bounded uniformly in ε.** (5.0)

*Notation.* α(w) = a'(t), β(w) = b'(t) as functions of w = t² (now w is this variable). 𝒜f(z) = mean of f(z y_1²) over y ∈ S^{d−2}, that is 𝒜f(z) = c_ν z^{1/2−ν}∫_0^z f(w)w^{−1/2}(z−w)^{ν−1}dw, c_ν = Γ(ν+½)/(√π Γ(ν)). ᾱ = 𝒜α, **δ = α − ᾱ**. 𝒜(w^k) = c_kz^k with c_k = (½)_k/(ν+½)_k.

**Lemma 7.** For h = 1+φ: M_K(u)−P_K(u) = −½∫_{S_u}(∂_uφ)²+(1/(2|S_u|))(∫_{S_u}∂_uφ)²+O(‖φ‖³_{C³}), where S_u = S^{d−1}∩u^⊥.

*Proof.* The radial function is 1+φ−½|∇φ|²+O(3). The point τu+rθ (θ ∈ S_u, τ = O(φ)) is on ∂K iff r+½τ² = 1+φ(θ)+τ∂_uφ(θ)−½|∇φ(θ)|²+O(3). Integrate r^{d−1}/(d−1) over S_u: the section has volume |B^{d−1}|+∫φ+½(d−2)∫φ²+τ∫∂_uφ−½∫|∇φ|²−½τ²|S_u|+O(3), which is maximal for τ = |S_u|^{−1}∫∂_uφ+O(2). The projection has support function h|_{S_u}, so P_K(u) = |B^{d−1}|+∫φ+½∫[(d−2)φ²−|∇_{S_u}φ|²]+O(3). Subtract and use |∇φ|² = (∂_uφ)²+|∇_{S_u}φ|². ∎

So D(M−P)(1) = 0 and D²(M−P)(1)[a,b] = −B_d(a,b), B_d(a,b)(u) = ∫_{S_u}∂_ua∂_ub−|S_u|^{−1}∫∂_ua∫∂_ub; for d = 3 this is the form B of the statements. For zonal a, b we have ∂_ua(θ) = <e,u>a'(<θ,e>), so

B_d(a,b) = (1−z)|S^{d−2}|{𝒜(αβ)−𝒜α·𝒜β}(z). (5.1)

**Lemma 8.** Let U ∈ C^∞[0,1] vanish on [0,½+c], V(z) = U(√z), and 𝔉̂U = ∂_ε𝔉U|_{ε=0}. Then I^ν𝔉̂U = −2(1−z){I^ν(αV')−ᾱI^νV'}, and

𝔉̂U = −2{(1−z)δV' − ν[(1−z)ᾱ'+δ]V} + (integral operators with bounded kernels applied to V). (5.2)

Consequently, uniformly on [¼,1] and uniformly for a in bounded sets,

**T_+−T_− = −2ε(1−z)δ(z)+O(ε²), log(k_+/k_−) = 4νε√z[(1−z)ᾱ'(z)+δ(z)]+O(ε²)** (in C^k for every k). (5.3)

*Proof.* Let η = σU'−U and let g_ε be the velocity (3.1) at 1+εa; g_0 = b is the odd extension of −U/(d−1). By Lemma 1, P does not change in this direction. So by (1.3) and Lemma 5, |B^{d−2}|z^{−(ν+1/2)}2νzN_ε = D(M−P)(1+εa)[g_ε], and since D(M−P)(1) = 0,

∂_εN_ε|_{ε=0} = −(z^{ν−1/2}/(2ν|B^{d−2}|))B_d(a,b), β(w) = −(2√w/(d−1))V'(w).

Insert (5.1), (4.2) and z^{ν−1/2}𝒜f = c_νΓ(ν)I^ν(w^{−1/2}f). The numerical constant is c_ν|S^{d−2}|/(ν|B^{d−2}|) = 2. This is the first formula.

For a polynomial π and y ∈ L^1 expand π(z) = Σ_j(z−w)^jπ^{(j)}(w)/j! under the integral:

π(z)I^νy = I^ν[Σ_{j≥0}((ν)_j/j!)I^j(π^{(j)}y)]. (5.4)

So I^ν(αV')−ᾱI^νV' = I^ν[𝓛V] with 𝓛V = δV'−Σ_{j≥1}((ν)_j/j!)I^j(ᾱ^{(j)}V') = δV'−νᾱ'V−𝓡V, where (ᾱ has degree 4)

𝓡V = −νI(ᾱ''V)+Σ_{j=2}^4((ν)_j/j!)[I^{j−1}(ᾱ^{(j)}V)−I^j(ᾱ^{(j+1)}V)]. (5.5)

By (5.4) with π = 1−z, (1−z)I^νG = I^ν[(1−z)G−νIG]. With G = 𝓛V and I(δV') = δV−I(δ'V) we get (5.2). On the other hand, differentiating (4.2) directly gives

𝔉̂U = (2√z)^{−1}{Ṫ(z)U'(√z)+L(z)U(√z)}+𝒦̂_0U, Ṫ = ∂_ε(T_+−T_−)|_0, L = ∂_εlog(k_+/k_−)|_0, (5.6)

and U'(√z) = 2√zV'(z). Two such representations have the same coefficients: test with V(z) = 0, V'(z) = 1, and then with V(z) = 1, V'(z) = 0, where ‖V‖_{L^1} → 0. So Ṫ = −2(1−z)δ and L = 4ν√z[(1−z)ᾱ'+δ]. Taylor's formula in ε gives (5.3). ∎

(Direct check of the first formula in (5.3): at t = ±√z one finds Γ = ±2ε(1−z)√z(p_1−α)+O(ε²) if p_K = εp_1+O(ε²). So T_± = √z±ε(1−z)(p_1−α)+O(ε²), and p_1 = ᾱ. Both formulas were also checked numerically for d = 3, 5, 6, 8.)

## 6. Choice of the polynomial

Let r_k = 1/c_k−1 = (ν+½)_k/(½)_k−1 > 0 for k ≥ 1. A polynomial δ = Σ_{k=1}^4δ_kw^k determines α_k = δ_k/(1−c_k), ᾱ_k = δ_k/r_k and a(t) = Σα_kt^{2k+1}/(2k+1). Take

δ_*(s) = s(s−1)²(q_0+q_1s). Then ᾱ_*'(1) = S_1q_0+S_2q_1, S_1 = 1/r_1−4/r_2+3/r_3, S_2 = 2/r_2−6/r_3+4/r_4.

**Lemma 9.** With n = d−1: S_1−S_2 = n(n−3)(n+1)(n³+7n²+15n+45)/[(n−1)(n+3)(n+7)(n²+6n+15)(n²+7n+15)]. So S_1 ≠ S_2 for d ≠ 4.

*Proof.* r_1 = n−1, r_2 = (n−1)(n+3)/3, r_3 = (n−1)(n²+7n+15)/15, r_4 = (n−1)(n+7)(n²+6n+15)/105. Add the fractions (checked by computer algebra). ∎

Fix A > 0, A ≠ S_1, and solve q_0+q_1 = −1, S_1q_0+S_2q_1 = −A; then q_1 = (A−S_1)/(S_1−S_2) ≠ 0. For z_* ∈ (9/16,1) let δ(z) = δ_*(z/z_*), so ᾱ(z) = ᾱ_*(z/z_*). Let C_ν be a constant with |𝓡V(z)| ≤ C_ν(z−z_*)max_{2≤j≤4}sup|ᾱ^{(j)}|·sup_{[z_*,z]}|V| for V vanishing on [0,z_*].

**Lemma 10.** If z_* is close enough to 1, then on [z_*,1]:
(C1) δ(z_*) = δ'(z_*) = 0, δ''(z_*) < 0, and δ < 0 on (z_*,1];
(C2) (1−z)ᾱ'+δ < 0;
(C3) (1−z)(νᾱ'−δ')+(ν+1)δ < 0;
(C4) ᾱ' < 0 and C_ν(1−z_*)max_{2≤j≤4}sup|ᾱ^{(j)}| < ½ν min|ᾱ'|.

*Proof.* Let s = z/z_* ∈ [1,1/z_*]; then (1−z)d/dz = (1/z_*−s)d/ds. We have ᾱ_*'(1) = −A, δ_*'(1) = 0, δ_*''(1) = −2. So for s near 1: δ_* < 0 if s ≠ 1, ᾱ_*' ≤ −A/2, |δ_*'| ≤ νA/4. In (C2) and (C3) the terms with (1−z) are < 0 for z < 1, and the terms with δ are < 0 for z > z_*. In (C4) the left side tends to 0 for z_* → 1 and the right side does not. ∎

Fix such a z_*. Let a_0 belong to δ, and a_ϑ to δ+ϑz. Only the coefficient of t³ depends on ϑ, and the degree is 9 because q_1 ≠ 0.

**Lemma 11 (exact double zero).** For small ε > 0 there are ϑ(ε) → 0 and z_0 = z_0(ε) → z_* such that for h_1 = 1+εa_{ϑ(ε)}: T_+−T_− = ε(1−z)(z−z_0)²D_ε(z) with D_ε ∈ C^∞, D_ε ≥ c > 0 on [z_0,1], c independent of ε. In particular T_+(z_0) = T_−(z_0) = t_0, and t_0 → √z_* > ¾.

*Proof.* T_+−T_− vanishes for ε = 0 and for z = 1. So T_+−T_− = ε(1−z)D(z;ε,ϑ) with D ∈ C^∞ and D(z;0,ϑ) = −2(δ(z)+ϑz). For ε = 0 the equations D = 0, ∂_zD = 0 hold at (z,ϑ) = (z_*,0). The Jacobian determinant with respect to (z,ϑ) there is ∂_zD·∂_ϑ∂_zD−∂_ϑD·∂_z²D = −4z_*δ''(z_*) ≠ 0. The implicit function theorem gives z_0(ε), ϑ(ε). For ε → 0, D/(z−z_0)² converges uniformly on [z_0,1] to −2δ/(z−z_*)², which is positive by (C1). ∎

**Lemma 12.** Let φ = T_+∘T_−^{−1}: [t_0,1] → [t_0,1] and Q = (k_+/k_−)∘T_−^{−1} for the body h_1 of Lemma 11. For small ε, with c > 0 independent of ε:

Q ≤ 1−cε, Qφ' ≤ 1−cε, φ(t) > t on (t_0,1), φ(t_0) = t_0, φ(1) = 1, φ'(t_0) = 1, φ'(1) < 1, ‖Q'‖_0 = O(ε).

*Proof.* The first inequality is (5.3) and (C2). At t = T_−(z), log φ' = log(T_+'/T_−') = 2√z·∂_z(T_+−T_−)+O(ε²) = 4ε√z[δ−(1−z)δ']+O(ε²). So log(Qφ') = 4ε√z[(1−z)(νᾱ'−δ')+(ν+1)δ]+O(ε²); use (C3). The rest is Lemma 11 and (5.3). ∎

## 7. Linear theory

Let Z_0 = {F ∈ Z: I^νF(1) = 0}, a closed hyperplane of Z.

**7.1 Principal part.** Let 𝔓U = k_+U∘T_+−k_−U∘T_−. Then 𝔓U = F ⟺ U = Q·U∘φ+f with f = −(F/k_−)∘T_−^{−1}. If Q ≤ 1−c_1, then 𝔓: Y → Z is bijective, U = Σ_{n≥0}Q_n·f∘φ^n with Q_n = Π_{j<n}Q∘φ^j ≤ (1−c_1)^n, and ‖U‖_0 ≤ c_1^{−1}‖f‖_0. If moreover Qφ' ≤ 1−c_1 and f ∈ C^1, then U ∈ C^1: Q_n(φ^n)' = Π_{j<n}(Qφ')∘φ^j ≤ (1−c_1)^n and |Q_n'| ≤ Cn(1−c_1)^{n−1}, so the differentiated series converges uniformly. From U' = Qφ'U'∘φ+Q'U∘φ+f',

‖U'‖_0 ≤ c_1^{−1}(‖Q'‖_0‖U‖_0+‖f'‖_0). (7.1)

**7.2 Lemma 13 (uniqueness).** There is ε_1 > 0 such that for 0 < ε < ε_1 and the body h_1 of Lemma 11: if U ∈ Y, 𝔉U = 0 and U(1) = 0, then U = 0.

*Proof.* Suppose there are ε_j → 0 and such U_j with ‖U_j‖_0 = 1. Extend U_j by 0 to [0,t_0(ε_j)]. By (5.0), 𝔓U_j = −ε_j𝒦̂_{ε_j}U_j with 𝒦̂_{ε_j}U_j bounded in C^1. In (7.1), c_1 = cε_j, ‖Q'‖_0 = O(ε_j) and ‖f'‖_0 = O(ε_j). So the U_j are bounded in C^1[t_0(ε_j),1]. A subsequence converges uniformly on [0,1] to a Lipschitz function U_0 with ‖U_0‖_0 = 1, U_0 = 0 on [0,√z_*] and U_0(1) = 0.

*The limit equation.* Let χ ∈ C_c^∞((z_*,1)). Then ∫χ𝔓U_jdz = ∫U_j(t)(G_+−G_−)(t)dt with G_± = (χk_±/T_±')∘T_±^{−1}. These functions are smooth in (ε,t) and G_+ = G_− for ε = 0, so ε_j^{−1}(G_+−G_−) converges uniformly. Hence 0 = ε_j^{−1}∫χ𝔉U_jdz → ∫χ𝔉̂U_0dz, where 𝔉̂ is given by (5.6), a formula that makes sense for Lipschitz functions; it belongs to δ, since ϑ(ε_j) → 0. So 𝔉̂U_0 = 0 a.e. on (0,1). The first formula of Lemma 8 holds for U_0 by approximation (uniform convergence of the functions, bounded convergence in L^1 of the derivatives). So with V(z) = U_0(√z), I^ν[𝓛V] = 0 on (0,1), hence 𝓛V = 0 a.e.:

δV' = νᾱ'V+𝓡V. (7.2)

On (z_*,1] we have δ ≠ 0, so V ∈ C^1(z_*,1].

*Maximum principle.* Let |V| be maximal at z_1, |V(z_1)| = max|V| > 0. Since V(z_*) = V(1) = 0, z_1 is an interior point of (z_*,1) and V'(z_1) = 0. By (7.2), ν|ᾱ'(z_1)||V(z_1)| = |𝓡V(z_1)|. But (C4) gives |𝓡V(z_1)| < ½ν|ᾱ'(z_1)||V(z_1)|, a contradiction. ∎

**From now on ε ∈ (0,ε_1) and K_1 are fixed.** Constants may depend on ε.

**7.3 Lemma 14.** There are r_0, C and c_1, δ_0 > 0 such that for all ψ ∈ E with |ψ|_{r_0} < δ_0:
(a) for K_ψ: Q ≤ 1−c_1, Qφ' ≤ 1−c_1, φ(t)−t ≥ c_1(1−t)(t−t_0)², φ(t_0) = t_0, φ'(t_0) = 1, φ(1) = 1, φ'(1) ≤ 1−c_1;
(b) U ↦ (U(1),𝔉_ψU) is a bijection Y → R×Z_0, and ‖U‖_0 ≤ C(|U(1)|+‖𝔉_ψU‖_0).

*Proof.* (a) The changes of T_± caused by ψ vanish for z ≤ z_0 and for z = 1, and they are small in C³ if r_0 is large and δ_0 small. So the changes of (T_+−T_−)/((1−z)(z−z_0)²) are small, and the claims follow from Lemmas 11 and 12.
(b) *Estimate.* If it fails for all C, δ_0, there are ψ_j → 0 in C^{r_0} and U_j ∈ Y with ‖U_j‖_0 = 1, U_j(1) → 0, F_j = 𝔉_{ψ_j}U_j → 0. Then U_j = 𝔓^{−1}F_j−𝔓^{−1}𝒦_{ψ_j}U_j. By 7.1 the first term tends to 0 and the second is bounded in C^1. A subsequence converges uniformly to U ∈ Y with ‖U‖_0 = 1, 𝔉_0U = 0, U(1) = 0. This contradicts Lemma 13.
*Bijectivity.* 𝔓: Y → Z is an isomorphism and 𝒦_ψ: Y → Z is compact, so 𝔉_ψ: Y → Z is a Fredholm operator of index 0. By (4.3) its range lies in the hyperplane Z_0. So 𝔉_ψ: Y → Z_0 has index 1, and U ↦ (U(1),𝔉_ψU) ∈ R×Z_0 has index 0. By the estimate it is injective. So it is bijective. ∎

**7.4 Lemma 15 (regularity, tame estimate).** Let r_0 be large and |ψ|_{r_0} < δ_0. Let F ∈ Z_0 be C^∞ and flat at z_0, and c ∈ R. The solution U of U(1) = c, 𝔉_ψU = F belongs to E, and with some fixed r

‖U‖_k ≤ C_k{‖F‖_k+(1+|ψ|_{k+r})(|c|+‖F‖_0)} for all k ≥ 0.

*Proof.* We use (T0)–(T4) of 8.1. By 8.1, the C^k norms of Q, φ, T_±^{±1}, 1/k_− and of the kernels in 𝒦_ψ are ≤ C_k(1+|ψ|_{k+r}), and their C³ norms are bounded. We have U = Q·U∘φ+f, f = −((F−𝒦_ψU)/k_−)∘T_−^{−1}.

*Equation for U^{(k)}.* Suppose U ∈ C^{k−1}, k ≥ 1. Then 𝒦_ψU ∈ C^k and ‖𝒦_ψU‖_k ≤ C_k(‖U‖_{k−1}+(1+|ψ|_{k+r})‖U‖_0), so f ∈ C^k. Formally

U^{(k)} = M_kU^{(k)}∘φ+R_k, M_k = Q(φ')^k, R_k = f^{(k)}+Σ_{i<k}c_{k,i}U^{(i)}∘φ, (7.3)

where c_{k,i} is a sum of terms const·Q^{(a)}φ^{(b_1)}⋯φ^{(b_i)}, a+Σb_l = k, b_l ≥ 1. By (T0) ‖c_{k,i}‖_0 ≤ C(1+|ψ|_{k−i+r}). The points (k−i,i), 0 ≤ i ≤ k−1, lie on the segment from (k,0) to (1,k−1); so by (T4) |ψ|_{k−i+r}‖U‖_i ≤ C(|ψ|_{k+r}‖U‖_0+|ψ|_{1+r}‖U‖_{k−1}). The mixed terms in ‖f‖_k are treated in the same way. Hence

‖R_k‖_0 ≤ C_k{‖F‖_k+‖U‖_{k−1}+(1+|ψ|_{k+r})(‖U‖_0+‖F‖_0)}. (7.4)

*Products along orbits.* Let M_{k,n} = Π_{j<n}M_k∘φ^j. Then M_{k,n} ≤ C_k(1−c_2)^n with c_2 = c_2(k) > 0. Indeed φ' ≤ 1+C(t−t_0), so M_k ≤ 1−c_2 on some interval [t_0,t_0+ρ_k]; φ' ≤ 1 and M_k ≤ 1−c_1 on some interval [1−ρ,1]; orbits of φ increase, and between the two intervals φ(t)−t is bounded below, so an orbit spends at most n_k steps there. Therefore X = M_kX∘φ+R has exactly one bounded solution X = Σ_nM_{k,n}R∘φ^n, and ‖X‖_0 ≤ C_k‖R‖_0.

*U^{(k−1)} is C^1.* X = U^{(k−1)} is the bounded solution for k−1 and R_{k−1}, and R_{k−1} ∈ C^1 because U^{(i)} ∈ C^1 for i ≤ k−2 and f ∈ C^k. Differentiate the series term by term. M_{k−1,n}(φ^n)' = M_{k,n}, and M_{k−1,n}' = Σ_{i<n}M_{k,i}·(M_{k−1}'∘φ^i)·M_{k−1,n−1−i}∘φ^{i+1} is ≤ C_kn(1−c_2)^{n−1}. So the differentiated series converges uniformly, U ∈ C^k, (7.3) holds, and ‖U^{(k)}‖_0 ≤ C_k‖R_k‖_0. Now (7.4), Lemma 14 (b) and induction over k give the estimate.

*Flatness.* At t_0, φ = t_0 and φ' = 1, so (1−Q(t_0))U^{(k)}(t_0) = R_k(t_0). R_k(t_0) is a linear combination of F^{(j)}(z_0) = 0, j ≤ k, and U^{(i)}(t_0), i < k. As U(t_0) = 0 and Q(t_0) < 1, all U^{(k)}(t_0) vanish. ∎

## 8. The nonlinear step

**8.1 Tame maps.** For functions on a product of compact intervals (or on a triangle {z_0 ≤ ζ ≤ z ≤ 1}) we use the classical estimates
(T0) ‖f‖_j ≤ C‖f‖_i^{1−s}‖f‖_k^s for j = (1−s)i+sk;
(T1) ‖fg‖_k ≤ C_k(‖f‖_k‖g‖_0+‖f‖_0‖g‖_k);
(T2) ‖Φ∘f‖_k ≤ C_k(1+‖f‖_k), Φ smooth near the range of f, ‖f‖_0 ≤ C;
(T3) ‖f∘G‖_k ≤ C_k(‖f‖_k+‖f‖_1‖G‖_k), k ≥ 1, ‖G‖_1 ≤ C;
(T4) ‖f‖_i‖g‖_j ≤ C(‖f‖_{i_0}‖g‖_{j_0}+‖f‖_{i_1}‖g‖_{j_1}) if (i,j) lies on the segment from (i_0,j_0) to (i_1,j_1) (this follows from (T0) and Young's inequality).

Call a map u ↦ Φ(u) from a ball {u ∈ E: |u|_{r_0} < δ_0} to C^∞(X) tame if it has two directional derivatives and for some r and all k
‖Φ(u)‖_k ≤ C_k(1+|u|_{k+r}), ‖Φ'(u)v‖_k ≤ C_k(|v|_{k+r}+|u|_{k+r}|v|_r), ‖Φ''(u)(v,v)‖_k ≤ C_k(|v|_{k+r}|v|_r+|u|_{k+r}|v|_r²).

(After an increase of r_0, r we may assume r ≤ r_0 and use the bound |u|_r ≤ C.) By the chain rule and (T0)–(T4), tame maps are closed under: sums, products, division by functions ≥ c > 0, superposition with smooth functions; differentiation in the variables of X; integration in one variable, also against (1−y²)^{ν−1}dy or θ^{ν−1}(1−θ)^{ν⁺−ν−1}dθ; divided differences (they are integrals of derivatives); composition Φ_1(u)∘Φ_2(u), where the first derivative is Φ_1'(u)v∘Φ_2+(∇Φ_1∘Φ_2)·Φ_2'(u)v; and solutions s = s(u)(y) of scalar equations Φ(u)(y,s) = 0 with |∂_sΦ| ≥ c. For the last point, ∂_ys = −∂_yΦ/∂_sΦ at (y,s(y)), so (T1)–(T3) give ‖s‖_{k+1} ≤ C_k(1+‖Φ‖_{k+1}+‖Φ‖_2‖s‖_k) and induction applies; the derivative is s'v = −(Φ'(u)v)(y,s)/∂_sΦ(y,s), a composition of the previous type, and one more differentiation gives s''.

In this way we obtain from ψ, in this order: ψ̄, w_ψ, h_ψ, x_ψ, m_ψ; Γ(t;z,p) and Z(t,p); T_±(z,p); Γ_0; J and Ξ by (1.5); p_{K_ψ}(z) from Ξ = 0; 𝓜(ψ); T_±(z), T_±^{−1}; Δ_±, κ_±, κ̃_±, κ_±^♯, κ̃_±^♯, k_±, Q, φ. (Here ‖ψ̄‖_{C^k[−1,1]} = |ψ|_k, because ψ is flat at t_0.) So all these maps are tame. In particular the map

**𝓝(ψ) = (∫_{t_0}^1ψτ^{−2}dτ, 𝓜(ψ)) ∈ G := R×H_0, 𝓝(0) = 0,**

is tame. The norms on G are ‖(c,k)‖_j = |c|+‖k‖_{C^j}.

**8.2 The inverse of 𝓝'(ψ).** Let η ∈ E and U = σ∫_{t_0}^σητ^{−2}dτ. By Lemma 5 and (4.2), 𝓝'(ψ)η = (U(1), −(2νΓ(ν)/(d−1))·z·I^ν[𝔉_ψU]). On C^∞ functions that are flat at z_0, I^ν is bijective with inverse D^ν = (d/dz)^{ν⁺}I^{ν⁺−ν}, and ‖D^νk‖_j ≤ C_j‖k‖_{j+ν⁺}. Given y = (c,k) ∈ G let F = −((d−1)/(2νΓ(ν)))D^ν(k/z). F is C^∞ and flat at z_0, and I^νF(1) = const·k(1) = 0, so F ∈ Z_0. By Lemmas 14 and 15 there is exactly one U ∈ E with U(1) = c and 𝔉_ψU = F. Put 𝒱(ψ)y = σU'−U ∈ E. Then

𝓝'(ψ)𝒱(ψ)y = y, |𝒱(ψ)y|_k ≤ C_k(‖y‖_{k+r}+|ψ|_{k+r}‖y‖_r) (with a larger r). (8.1)

**8.3 Smoothing operators.** Let N ∈ ℕ and χ ∈ C_c^∞((0,1)) with ∫χ = 1, ∫s^jχ(s)ds = 0 for 1 ≤ j ≤ N. For u ∈ E, extended by 0 to t < t_0, let S_θu(t) = ∫u(t−s)θχ(θs)ds, θ ≥ 1. This uses only values of u to the left of t, so S_θ maps E to E. Moreover |S_θu|_k ≤ C_kθ^{k−j}|u|_j for k ≥ j, and |u−S_θu|_j ≤ C_kθ^{−(k−j)}|u|_k for 0 ≤ k−j ≤ N.

**8.4 Lemma 16 (Nash–Moser iteration).** Let 𝓝: {u ∈ E: |u|_{r} < δ_0} → G, δ_0 ≤ 1, 𝓝(0) = 0, satisfy for all k ≥ 0
(i) ‖𝓝'(u)v‖_k ≤ C_k(|v|_{k+r}+|u|_{k+r}|v|_r);
(ii) ‖𝓝(u+v)−𝓝(u)−𝓝'(u)v‖_k ≤ C_k(|v|_{k+r}|v|_r+|u|_{k+r}|v|_r²);
(iii) there are linear maps 𝒱(u): G → E with (8.1).
Let N = 20r+5. There is y_0 > 0 such that for every y ∈ G with ‖y‖_N ≤ y_0 there is u ∈ E with 𝓝(u) = y. If y → 0 in G, these solutions tend to 0 in E.

*Proof.* Let μ = 8r+2, λ = 4r+1, θ_{j+1} = θ_j^{3/2} with θ_0 large, and ϱ = θ_0^μ‖y‖_N ≤ ϱ_0 ≤ 1. Put u_0 = 0, e_j = y−𝓝(u_j), v_j = S_{θ_j}𝒱(u_j)e_j, u_{j+1} = u_j+v_j. We show by induction

(a_j) |u_j|_{2r} ≤ ½δ_0, (b_j) ‖e_j‖_r ≤ ϱθ_j^{−μ}.

(a_0), (b_0) are clear. Constants below do not depend on θ_0 ≥ 2, j, y.

*High norms.* Let k ≥ 2r and suppose (a_i), (b_i) for i < j. By (i), (ii) at u = 0, ‖𝓝(u_i)‖_{k−r} ≤ C|u_i|_k. With A_i = ‖y‖_k+|u_i|_k, (8.1) and (b_i) give |𝒱(u_i)e_i|_{k−2r} ≤ C(‖e_i‖_{k−r}+|u_i|_{k−r}‖e_i‖_r) ≤ CA_i. So |v_i|_k ≤ Cθ_i^{2r}A_i and A_{i+1} ≤ C_kθ_i^{2r}A_i. Since Π_{i<j}θ_i ≤ θ_j² and C_k^j ≤ C_k'θ_j,

|u_j|_k+‖y‖_k = A_j ≤ C_k''‖y‖_kθ_j^{λ}. (8.2)

*The new error.* e_{j+1} = 𝓝'(u_j)(1−S_{θ_j})𝒱(u_j)e_j−{𝓝(u_j+v_j)−𝓝(u_j)−𝓝'(u_j)v_j}. By (i), 8.3 and (8.2) with k = N, the norm ‖·‖_r of the first term is ≤ C|(1−S_{θ_j})𝒱(u_j)e_j|_{2r} ≤ Cθ_j^{−(N−4r)}|𝒱(u_j)e_j|_{N−2r} ≤ Cϱθ_j^{λ−N+4r}. Next, |v_j|_{2r} ≤ Cθ_j^{2r}|𝒱(u_j)e_j|_0 ≤ Cθ_j^{2r}‖e_j‖_r ≤ Cϱθ_j^{2r−μ}. So by (ii) the second term is ≤ Cϱ²θ_j^{4r−2μ}. Now λ−N+4r = −12r−4 = −3μ/2−1 and 4r−2μ = −12r−4 = −3μ/2−1. Hence ‖e_{j+1}‖_r ≤ 2Cϱθ_j^{−1}θ_j^{−3μ/2} ≤ ϱθ_{j+1}^{−μ} if θ_0 ≥ 2C. Fix such a θ_0. Finally |u_{j+1}|_{2r} ≤ Σ_{i≤j}|v_i|_{2r} ≤ C'ϱ ≤ ½δ_0 if ϱ_0 is small. (Then also |u_j+sv_j|_{r} ≤ C'ϱ < δ_0 for 0 ≤ s ≤ 1, so (ii) could be applied.)

*Convergence.* Let k ≥ 2r. Interpolate between |v_j|_{2r} ≤ Cϱθ_j^{−6r−2} and |v_j|_{N'} ≤ C‖y‖_{N'}θ_j^{6r+1}. For N' large the exponent of θ_j is < −1. So Σ_j|v_j|_k converges, and the sum tends to 0 for y → 0 in G. The limit u of u_j lies in E, |u|_{2r} ≤ ½δ_0, and 𝓝(u) = lim(y−e_j) = y. ∎

**8.5 End of the proof of Proposition 4.** The map 𝓝 of 8.1 satisfies (i) and, by Taylor's formula with the bound for 𝓝'', (ii); (iii) is 8.2. Apply Lemma 16 to y = (c,0). For |c| small we get ψ_c ∈ E with 𝓜(ψ_c) = 0 and ∫ψ_cτ^{−2}dτ = c, and ψ_c → 0 in C^∞ for c → 0. ∎

This proves Theorem 1 and the Corollary.

## 9. Theorem 2 (d = 3; the same proof works for every d ≠ 4)

Let δ, ᾱ, a = a_0 be as in Section 6. (Only (C1) and ᾱ'(z_*) < 0 are needed.) Let V ∈ C^∞[0,1] vanish on [0,z_*], and b(t) = sgn(t)V(t²). By (5.1) and the calculation in the proof of Lemma 8,

B_d(a,b) = 0 for all u ⟺ I^ν(αV') = ᾱI^νV' ⟺ 𝓛V = 0 ⟺ δV' = νᾱ'V+𝓡V on (z_*,1].

(The factor 1−z does not matter, by continuity.) Near z_* both ᾱ' and δ are negative and νᾱ'/δ ≥ c(z−z_*)^{−2}. Let 𝓔(z) = exp(−∫_z^1νᾱ'/δ) on (z_*,1]; then (z−z_*)^{−j}𝓔 → 0 for z → z_* and all j. V = 𝓔X solves the equation iff X' = (δ𝓔)^{−1}𝓡[𝓔X]. Near z_*, 𝓔 ≤ C(z−z_*)²𝓔', so ∫_{z_*}^z𝓔 ≤ C(z−z_*)²𝓔(z), first near z_* and then, with another C, on (z_*,1]. By (5.5), |𝓡[𝓔X](z)| ≤ C∫_{z_*}^z𝓔|X| ≤ C(z−z_*)²𝓔(z)sup_{[z_*,z]}|X|. As |δ| ≥ c(z−z_*)², we get |(δ𝓔)^{−1}𝓡[𝓔X](z)| ≤ C sup_{[z_*,z]}|X|. So the equation X(z) = 1+∫_{z_*}^z(δ𝓔)^{−1}𝓡[𝓔X] has exactly one continuous solution (successive approximation). V = 𝓔X is not identically 0. By the equation V ∈ C^∞(z_*,1], and |V^{(k)}| ≤ C_k(z−z_*)^{−N_k}𝓔(z) → 0. So V, extended by 0, is in C^∞[0,1]. Then b(t) = sgn(t)V(t²) is odd, C^∞ on [−1,1], zero for |t| ≤ √z_*, and not identically zero. The polynomial a is odd of degree 9 since q_1 ≠ 0. Neither function is linear. ∎

## 10. What is used from outside

Cauchy's projection formula; Brunn's theorem; the second order expansion of volume in the support function; stability of the Fredholm index under compact perturbations; Arzelà–Ascoli; the implicit function theorem; the classical estimates (T0)–(T4). The inverse function theorem of Nash and Moser is not quoted, since the version that is needed is proved in 8.4. (I wanted to compare it with Hamilton, Bull. AMS 7 (1982), but could not open the paper: both hosts refused automated access.)

## 11. Numerical tests

Own programs in `code_blind_A/`, with their output in the `.txt` files. The proof does not depend on them. In the programs (q_0,q_1) is called (P,Q).

| Program | Test | Result |
|---|---|---|
| `t1_linear.py` | Theorem 2: 𝒜(αβ) = 𝒜α·𝒜β for the flat solution, by quadrature, d = 3, 5, 6, 7 | relative error at most 6·10^{−10} (d = 3), 3·10^{−14} (d = 5, 6, 7) |
| `t5_symbols.py` | Lemma 9 by computer algebra; (5.3) and p_K = εᾱ+O(ε²) against the exact body, d = 3, 5, 6, 8 | confirmed; error/ε² stays bounded |
| `t2_double_zero.py` | Lemma 11: exact double zero by a small change ϑ of the coefficient of t³, d = 3, 5 | found (d = 3: ϑ = −5·10^{−5}) |
| `t3_linearisation.py` | Lemma 5 against finite differences of the exact section function, d = 3, 5, 6 | relative difference at most 3·10^{−8} (d = 3) and 2·10^{−4} (d = 5, 6; rounding errors, since they grow when the step decreases) |
| `t4_kernel.py` | singular values of 𝓜'(0) in the basis exp(−C/τ)τ^γ·(12 polynomials), τ = t−t_0, C predicted from k_±, T_± | exactly one tiny value: 4·10^{−9}, the next is 4·10^{−3} (d = 3); 8·10^{−8} and 1·10^{−4} (d = 5); 1·10^{−8} and 3·10^{−5} (d = 7) |
| `t7_bruteforce.py` | independent program for M and P in R³: boundary points from the support function only, areas by the trapezoidal rule, maximum over the position of the plane; tested on ellipsoids of revolution | error ≤ 2·10^{−15} |
| `t6_conditions.py` | (C1)–(C3) and Lemmas 11, 12 for explicit bodies with εa of size 0.06, d = 3, 5, 6, 7, 9, 11 | all hold |
| `t8_series.py` | **nonlinear problem, d = 3**: ψ_c = cψ_1+c²ψ_2+c³ψ_3, sup norm of the defect 𝓜 of the partial sums of order 1, 2, 3 for c = 1, 2, 4·10^{−6} | 6.8c², (4.5 to 5.9)·10^5c³, (7.7 to 8.7)·10^{10}c⁴, as it must be if the family exists |
| `t8_series.py` | the same pair with the program `t7_bruteforce.py`; six directions, c = 3·10^{−6} | M_{K_2}−M_{K_1} is at most 2.4·10^{−12} in absolute value, against 2.3·10^{−9} for another flat ψ of the same size; P_{K_2}−P_{K_1} is at most 5·10^{−16}. All radii of curvature are ≥ 0.18 |

The example with d = 3 is K_1 with (q_0,q_1) = (1,−1.05), z_* = 0.7, max|εa| = 0.17. It is not in the perturbative range of the proof (z_* near 1, ε small), so the phenomenon is more robust than the proof. For this body the usable range of c is small (about 10^{−5}), because max|ψ_2| ≈ 10^5max|ψ_1|.

## 12. Special cases and remarks

- **d = 4.** Here ν = 1 and (z^{1/2}𝒜f)' = ½z^{−1/2}f, so 2z(𝒜f)' = f−𝒜f. Hence ᾱ' = δ/(2z), S_1 = S_2 = 0, and (C2) fails at z_*. Moreover B_4(a,b) = 0 for all u is equivalent to (α−𝒜α)(β−𝒜β) = 0: put D = 𝒜(αβ)−𝒜α𝒜β; then 2zD'+D = (α−𝒜α)(β−𝒜β). If a is a non-linear polynomial, then β = 𝒜β on a dense set, so 𝒜β is constant and b is linear. So the analogue of Theorem 2 is false for d = 4.
- **Degree.** S_1 = n(n−3)(n+1)/((n−1)(n+3)(n²+7n+15)) with n = d−1. For d ≥ 5, S_1 > 0 and q_1 = 0, q_0 = −1 (degree 7) already gives (C1) and ᾱ_*'(1) < 0. For d = 3, S_1 < 0, so with degree 7 the signs of δ'' and ᾱ' at z_* are opposite, the function 𝓔 is unbounded at z_*, and a solution that vanishes for z ≤ z_* must vanish (|V(z)| ≤ C(z−z_*)sup_{[z_*,z]}|V|). This explains the degree 9 in the statement.
- **Trivial solutions.** b = t gives V = √z, which solves the linearized equation for every a (translations) but does not vanish near z_*. This is also a check of Lemma 5: for g = t the integral is N = −½∫Γ^{ν−1}(r²)'dt, and ∫Γ^{ν−1}Γ'dt = 0 gives N = −((1−z)/z)Ξ = 0, as it must be.
- **The pole.** Near t = 1, 1−Z = r²/ρ² gives T_±'(1) = (x−p)²/(2w²) at t = ±1, and with m = w there k_±(1) = 2^{ν−1}(T_±'(1))^ν. So Q(1) = φ'(1)^ν < 1. The functional equation without the smoothing terms has therefore only the zero solution in Y. The deformation exists because of 𝒦_ψ and (4.3). An argument that drops the smoothing terms near the pole would be wrong.

**Where an error would be most likely, and why there is none.**
1. *Existence of the infinitesimal deformation.* It is an index argument based on (4.3), and (4.3) is exact for every ψ, not only at the ball. Numerically there is exactly one tiny singular value.
2. *Uniform C^1 bounds for ε → 0 in Lemma 13.* They need both (C2) and (C3). The two conditions restrict z_* to a neighbourhood of 1. All O(ε²) terms are uniform on the closed interval, and the left sides of (C2), (C3) are bounded away from 0 there.
3. *Smoothness at the pole.* T_±(z) and all kernels are C^∞ up to z = 1, because Z(±1,p) = 1 for all p and ∂_tZ ≠ 0 there.
4. *Loss of derivatives.* The multipliers Q(φ')^k may exceed 1 on a middle interval for large k, but every orbit passes this interval in a bounded number of steps.
5. *Directions with z ≤ z_0.* There K_2 and K_1 have literally the same maximal sections, because these lie in the slab where the bodies coincide.

## 13. Literature (searched after 02:45 PT, when two complete versions of the proof were saved)

- Nazarov, Ryabogin, Zvavitch, *Non-uniqueness of convex bodies with prescribed volumes of sections and projections*, Mathematika 59 (2013), 213–221 (arXiv:1112.3976): for even d ≥ 4 there are two essentially different bodies of revolution with equal central sections, equal maximal sections and equal projections. This settles Bonnesen's question for even d. For even d ≥ 6, Theorem 1 above gives a weaker statement by a different construction (nothing is said about central sections); its new content is the case of odd d.
- Nazarov, Ryabogin, Zvavitch, J. Amer. Math. Soc. 27 (2014), 43–68 (arXiv:1201.0393): a non-ball with constant M for every d ≥ 3. Projections are not controlled there.
- Alfonseca, Nazarov, Ryabogin, Yaskin, survey *Analysis and geometry near the unit ball*: "The case of odd dimensions still remains open as far as we know"; Bonnesen's question in R³ is their Problem 2, and they say that they do not know the answer even in a small neighbourhood of the unit ball. Theorem 1 answers it in every neighbourhood of the ball.
- Gardner, *Geometric Tomography, second edition, corrections and update*, version 3.0 of 14 September 2026: Problem 8.9 (i) is listed as solved, but the only result reported for it is the one for even n ≥ 4.

**Verdict:** I found no earlier answer for odd d (short search, not exhaustive). The other question of Bonnesen (is a body with constant M and constant P a ball?) is not touched by the claims.

**Disclosure.** At 02:48 PT one search result showed a few lines from an older public copy of this repository: a catalogue row on N109 with a summary of partial uniqueness results and the words "still open". I did not open the page and stopped this line of search. Nothing from it is used here; the proof had been complete and saved since 02:17 PT. At 02:51 PT, after the report was finished, a status check of my own files also displayed the name of one other file in the target folder (`AUDIT.md`); I did not open it.

Final version: 22 December 2026, 02:52 PT.
