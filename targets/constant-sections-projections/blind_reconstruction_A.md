Curated by Paata Ivanisvili

# Blind reconstruction A (N109): bodies of revolution with equal maximal sections and equal projections

Work of 22 December 2026, 01:23 PT to the time at the end. Level 1: only `blind_statements_A.md` was opened in the target folder. The hints file was not opened. No sheet, paper or target of N109, N110, N113–N115 was opened, and no search of the literature was made before Sections 1–11 were written.

## 0. Verdicts

| Claim | Verdict | Level |
|---|---|---|
| Theorem 1, d = 3 | **VALID** | 1 |
| Theorem 1, all d ≥ 5 (odd and even) | **VALID** | 1 |
| Theorem 1, "Moreover" (h = 1 + odd polynomial of degree 9; family K_2(c) → K_1 in C^∞) | **VALID** | 1 |
| Corollary | **VALID** | 1 |
| Theorem 2 | **VALID** | 1 |

No correction of the statements is needed. The exclusion d ≠ 4 is exactly right for this method: the two numbers that decide the signs coincide only for d = 4 (Lemma 6), and for d = 4 the analogue of Theorem 2 is false (Section 12).

**Route.** (1) Write W = (h−th')^{d−1}. Projections depend only on the even part of W, so K_2 is described by an odd function ψ and P is equal *exactly*. (2) Linearize the maximal section function and invert an Abel integral of order ν = (d−2)/2. The result is a functional equation k_+U(T_+(z)) − k_−U(T_−(z)) + (smoothing) = 0, where ±T_± are the normal directions at the two ends of the maximal chord. (3) Choose K_1 such that T_+−T_− has an exact double zero at z_0. Then there are infinitesimal deformations that vanish for |t| ≤ t_0 and are flat at t_0. (4) Existence of a deformation follows from an index argument, because at u ⊥ e sections and projections always agree; uniqueness follows for K_1 near the ball by letting ε → 0. (5) A short Nash–Moser iteration, proved here, gives the nonlinear family.

## 1. Bodies of revolution

d ≥ 3, d ≠ 4, n = d−1, ν = (d−2)/2, κ_j = volume of the unit ball of R^j. Functions of t = <v,e> ∈ [−1,1]. If f ∈ C^∞[−1,1], then v ↦ f(<v,e>) is C^∞ on the sphere, and convergence in C^∞[−1,1] gives convergence in C^∞(S^{d−1}).

Let h(<v,e>) be a support function with ‖h−1‖_{C^4[−1,1]} ≤ δ_*, δ_* small (depending on d only). Put
w = h − th', x = th + (1−t²)h', m = x' = w + (1−t²)h''. (1.1)
The boundary point with outer normal v = te + √(1−t²)ω is x(t)e + r(t)ω, r = √(1−t²)·w. The principal radii of curvature are m (once) and w (d−2 times); both are close to 1. We have w' = −th'' and (r²)' = −2twm. (1.2)
[(r²)' = −2tw² + 2(1−t²)ww' = −2tw(w+(1−t²)h'').]

**Lemma 1.** Let W = w^{d−1}. If W_1 − W_2 is odd, then P_{K_1} = P_{K_2}.
*Proof.* P_K(u) = ½∫|<u,v>| s_K dv (Cauchy), s_K = m w^{d−2}. By (1.1), (1.2) t·s_K = tW − (1−t²)W'/(d−1). If W_1−W_2 is odd, the right sides differ by an even function, so s_1−s_2 is odd and does not contribute. ∎

**Sections.** Let z = 1−<u,e>² ∈ (0,1], q = √(1−z). For q > 0 a hyperplane orthogonal to u is {<X,u> = qp}; it meets the axis at pe. With X = ξe + yω_0 + Y' it is y = (q/√z)(p−ξ), and its volume element is z^{−1/2}dξdY'. The section of K at height ξ = x(t) is the ball |y|²+|Y'|² ≤ r(t)². Hence
vol_{d−1}(K∩H) = κ_{d−2} z^{−(ν+1/2)} J(z,p), J(z,p) = ∫_{−1}^1 Γ(t;z,p)_+^ν m(t)dt, Γ = z r² − (1−z)(x−p)². (1.3)
With ρ² = r²+(x−p)² and Z(t,p) = (x−p)²/ρ² we have **Γ = ρ²·(z − Z(t,p))**. (1.4)
For the ball Z(t,0) = t². So for |p| ≤ p_0 (small constant) and ¼ ≤ |t| ≤ 1 the function Z(·,p) is strictly monotone on both sides, Z(±1,p) = 1, and Z < ¼ for |t| < ¼. For z ∈ [¼,1] let T_±(z,p) ∈ [¼,1] be the solutions of Z(±T_±,p) = z. These are inverse functions of C^∞ functions with positive derivative on closed intervals, so T_± ∈ C^∞([¼,1]×[−p_0,p_0]), ∂_zT_± > 0, **T_±(1,p) = 1**, and Γ > 0 exactly for −T_− < t < T_+.
Write Γ = (T_+−t)(t+T_−)Γ_0; Γ_0 > 0 is C^∞ (minus the second divided difference of Γ). With t = ½(T_+−T_−)+½(T_++T_−)y
∫_{−T_−}^{T_+} Γ^{s}φ dt = ∫_{−1}^1 (1−y²)^{s} [½(T_++T_−)]^{2s+1}Γ_0^{s}φ dy. (1.5)

**Lemma 2.** Let Γ, φ depend smoothly on a further parameter θ. Then ∂_θ∫Γ^νφ dt = ∫(νΓ^{ν−1}∂_θΓ·φ+Γ^ν∂_θφ)dt for every ν > 0.
*Proof.* By (1.5) both sides are analytic in ν for Re ν > 0. For Re ν > 1 the formula is clear. ∎

So ∂_pJ = 2ν(1−z)Ξ, Ξ(z,p) = ∫Γ^{ν−1}(x−p)m dt, and Ξ ∈ C^∞ by (1.5). For the ball Γ = R²−(t−(1−z)p)², R² = z−z(1−z)p², so Ξ = −c zpR^{2ν−1}, c > 0. Hence, for δ_* small, ∂_pΞ ≤ −c' < 0 on [¼,1]×[−p_0,p_0], and there is exactly one p(z) = p_K(z) ∈ (−p_0,p_0) with Ξ(z,p(z)) = 0; p_K ∈ C^∞[¼,1].

**Lemma 3.** For z ∈ [¼,1]: M_K(u) = κ_{d−2}z^{−(ν+1/2)}J(z,p_K(z)). For z = 1, J(1,p) = ∫(1−t²)^ν s_K dt depends only on the even part of W.
*Proof.* For z < 1 the volume to the power 1/(d−1) is concave in the position of the plane (Brunn), so a critical point is a global maximum. z = 1: continuity of M_K. At z = 1, Γ = r² and Γ^νm = (1−t²)^νw^{d−2}m. Finally ts_K = tW−(1−t²)W'/(d−1). ∎

From now on T_±(z) := T_±(z,p_K(z)), Γ(t;z) := Γ(t;z,p_K(z)).

## 2. The set-up

K_1: h_1 = 1+εa, a an odd polynomial. Suppose T_+(z_0) = T_−(z_0) =: t_0 ∈ (¾,1) for some z_0. Let
E = {ψ ∈ C^∞[t_0,1]: ψ^{(j)}(t_0) = 0 for all j ≥ 0}, |ψ|_k = ‖ψ‖_{C^k}.
Extend ψ ∈ E to an odd function ψ̄ on [−1,1], zero on [−t_0,t_0]. For small ψ let W_ψ = w_1^{d−1}+ψ̄, w_ψ = W_ψ^{1/(d−1)},
h_ψ(t) = h_1(t) − t∫_0^t (w_ψ−w_1)(τ)τ^{−2}dτ. (2.1)
Then h_ψ−th_ψ' = w_ψ, h_ψ ∈ C^∞, h_ψ = h_1 for |t| ≤ t_0. Let K_ψ be the body with support function h_ψ. **By Lemma 1, P_{K_ψ} = P_{K_1}.**

*Directions with z ≤ z_0.* K_ψ and K_1 coincide in the slab x_1(−t_0) ≤ <X,e> ≤ x_1(t_0). If z < z_0, the maximal section of K_1 lies in the interior of the slab: for z ≥ ¼ since T_±(z) < t_0; for z ≤ ¼ since the maximal plane of a body near the ball is near the centre, so the normals v at the points of K_1∩H satisfy |<v,u>| ≤ small and |<v,e>| ≤ ½+small < ¾. By convexity K_ψ∩H = K_1∩H for this plane and all nearby parallel planes. So the volume for K_ψ has a local maximum there, which is global by Brunn. Hence M_{K_ψ} = M_{K_1} for z < z_0, and for z = z_0 by continuity.

*Directions with z ≥ z_0.* Put 𝓜(ψ)(z) = J_ψ(z,p_ψ(z)) − J_1(z,p_1(z)), z ∈ [z_0,1]. The same argument shows that 𝓜(ψ) extends by 0 to a C^∞ function on [¼,1]. By Lemma 3, 𝓜(ψ)(1) = 0. So
𝓜(ψ) ∈ H_0 := {k ∈ C^∞[z_0,1]: k flat at z_0, k(1) = 0}, and M_{K_ψ} = M_{K_1} ⟺ 𝓜(ψ) = 0. (2.2)

**Proposition 4.** Let d ≥ 3, d ≠ 4. There are a polynomial family a_ϑ = a_0+ϑa^{(1)} of odd polynomials of degree 9 and ε_0 > 0 such that for every ε ∈ (0,ε_0) there is ϑ(ε) (→ 0 as ε → 0) with: K_1 with h_1 = 1+εa_{ϑ(ε)} has a point z_0 as above, and there are ψ_c ∈ E, |c| < c_0(ε), with 𝓜(ψ_c) = 0, ∫_{t_0}^1ψ_cτ^{−2}dτ = c, and ψ_c → 0 in C^∞ as c → 0.

**Proposition 4 implies Theorem 1.** K_2(c) = K_{ψ_c}, 0 < |c| < c_0. (1) h_1 → 1 for ε → 0 and h_{ψ_c} → h_1 for c → 0, in C^∞. (2) By Lemma 1 and (2.2). Different c give different ψ_c, W, h. (3) K_1 is not a ball, so its axis of revolution is unique (a body with two axes of revolution is a ball); the same holds for K_2. An isometry that maps K_1 to K_2 maps axis to axis. So, up to rotations about the axis, it is X ↦ X+be or X ↦ X'+be with X' the reflection in e^⊥. In the first case h_2 = h_1+bt; as h_2 = h_1 for |t| ≤ t_0, b = 0 and K_2 = K_1, a contradiction. In the second case h_2(t) = h_1(−t)+bt; for |t| ≤ t_0 this gives h_1(t)−h_1(−t) = bt, so a is linear, a contradiction. ∎ (In the same way K_2(c) and K_2(c') are not congruent for c ≠ c'.) The Corollary is the case of odd d.

## 3. Linearization

For η ∈ E let g = g_{ψ,η} be the derivative of h_{ψ+sη} at s = 0: g = 0 for |t| ≤ t_0 and
g − tg' = η̄/((d−1)w^{d−2}), g(t) = −t∫_0^t η̄/((d−1)w^{d−2}τ²)dτ (w = w_ψ). (3.1)

**Lemma 5.** 𝓜'(ψ)η (z) = 2νz N_ψ(z), N_ψ(z) = ∫_{−T_−(z)}^{T_+(z)} Γ(t;z)^{ν−1} w m g dt (all quantities for K_ψ). In particular N_ψ(1) = 0.
*Proof.* ∂_pJ = 0 at p_ψ(z), so we differentiate J at fixed p. ẇ = g−tg', ẋ = tg+(1−t²)g', ṁ = ẋ'. By Lemma 2 and integration by parts of ∫Γ^νẋ' (Γ^ν = 0 at the ends)
J̇ = ν∫Γ^{ν−1}{Γ̇m − Γ'ẋ}dt, Γ̇ = 2z(1−t²)wẇ−2(1−z)(x−p)ẋ, Γ' = z(r²)'−2(1−z)(x−p)m.
The terms with (1−z) cancel. With (1.2): J̇ = ν∫Γ^{ν−1}·2zwm{(1−t²)ẇ+tẋ}dt, and (1−t²)(g−tg')+t²g+t(1−t²)g' = g. The last claim: 𝓜(ψ)(1) = 0 for all ψ. ∎

**The unknown U.** For η ∈ E put U(σ) = σ∫_{t_0}^σ ητ^{−2}dτ. η ↦ U is a bijection of E, η = σU'−U. Let w_±(σ) = w(±σ), m_±(σ) = m(±σ). Since η̄ is odd, integration by parts in (3.1) gives for σ ≥ t_0
g(±σ) = ∓(1/(d−1)){w_±^{2−d}U + ℓ_±U}, ℓ_±U(σ) = (d−2)σ∫_{t_0}^σ (U/τ)w_±'w_±^{1−d}dτ. (3.2)

## 4. Inversion of the Abel integral

I^νF(z) = Γ(ν)^{−1}∫_{z_0}^z(z−ζ)^{ν−1}F(ζ)dζ. I^aI^b = I^{a+b}; I^a is injective on L^1. Let N_1 = ⌊ν⌋+1.

**Lemma 6.** Let κ ∈ C^∞({z_0 ≤ ζ ≤ z ≤ 1}), φ ∈ C^0. Then Γ(ν)^{−1}∫_{z_0}^z(z−ζ)^{ν−1}κ(z,ζ)φ(ζ)dζ = I^νG, G(z) = κ(z,z)φ(z)+∫_{z_0}^zκ^♯(z,ζ)φ(ζ)dζ, with κ^♯ ∈ C^∞ depending linearly on κ, ‖κ^♯‖_{C^k} ≤ C_k‖κ‖_{C^{k+N_1}}, and κ^♯ = 0 if κ does not depend on z.
*Proof.* Let μ(s,ζ) = (Γ(ν)Γ(N_1−ν))^{−1}∫_0^1θ^{ν−1}(1−θ)^{N_1−ν−1}κ(ζ+θ(s−ζ),ζ)dθ. By Fubini I^{N_1−ν}(left side)(s) = ∫_{z_0}^s(s−ζ)^{N_1−1}μ(s,ζ)φ(ζ)dζ. This is N_1 times differentiable, its derivatives of order < N_1 vanish at z_0, and its N_1-th derivative is G with κ^♯ = ∂_s^{N_1}[(s−ζ)^{N_1−1}μ], because (N_1−1)!μ(s,s) = κ(s,s). So I^{N_1−ν}(left side) = I^{N_1}G = I^{N_1−ν}I^νG. If κ = κ(ζ), then μ = κ(ζ)/(N_1−1)! and κ^♯ = 0. ∎

Let Γ_±(σ;z) = Γ(±σ;z). T_±: [z_0,1] → [t_0,1] are C^∞ diffeomorphisms (for K_ψ too, since K_ψ = K_1 for |t| ≤ t_0 and p_ψ = p_1 on [¼,z_0]). Since Γ_±(T_±(ζ);ζ) = 0, Γ_±(T_±(ζ);z) = (z−ζ)Δ_±(z,ζ), Δ_± ∈ C^∞. For the ball Δ_± = 1; so Δ_± > 0 for bodies near the ball. Substitute (3.2) in N_ψ and σ = T_±(ζ):
−(d−1)N_ψ(z) = Σ_±(±)∫_{z_0}^z(z−ζ)^{ν−1}{κ_±U(T_±(ζ))+κ̃_±(ℓ_±U)(T_±(ζ))}dζ, (4.1)
κ_±(z,ζ) = Δ_±^{ν−1}T_±'(ζ)(m_±w_±^{3−d})(T_±(ζ)), κ̃_± = Δ_±^{ν−1}T_±'(ζ)(m_±w_±)(T_±(ζ)).
By Lemma 6
**−((d−1)/Γ(ν)) N_ψ = I^ν[𝔉_ψU], 𝔉_ψU(z) = k_+(z)U(T_+(z)) − k_−(z)U(T_−(z)) + 𝒦_ψU(z)**, (4.2)
k_±(z) = κ_±(z,z) > 0, and 𝒦_ψU is a sum of terms ∫_{z_0}^zκ_±^♯U(T_±(ζ))dζ, κ̃_±(z,z)(ℓ_±U)(T_±(z)), ∫_{z_0}^zκ̃_±^♯(ℓ_±U)(T_±(ζ))dζ. So 𝒦_ψ maps C^0 boundedly into C^1. The right side of 𝔉_ψ makes sense for U ∈ Y := {U ∈ C^0[t_0,1]: U(t_0) = 0}. As E is dense in Y, Lemma 5 gives
**I^ν[𝔉_ψU](1) = 0 for all U ∈ Y.** (4.3)

## 5. First order at the ball

Let h = 1+εa, a in a bounded set of odd polynomials of degree ≤ 9. All quantities above (for ψ = 0) are C^∞ functions of z and of ε and the coefficients of a. At ε = 0: p = 0, T_± = √z, w = m = 1, κ_± = 1/(2√ζ), so κ_±^♯ = 0, ℓ_± = 0, 𝒦 = 0. Hence **𝒦 = ε𝒦̂_ε with 𝒦̂_ε: C^0 → C^1 bounded uniformly in ε.**

*Notation.* α(w) = a'(t) and β(w) = b'(t) as functions of w = t²; 𝒜f(z) = mean of f(z y_1²) over y ∈ S^{d−2}; for f = f(w): 𝒜f(z) = c_ν z^{1/2−ν}∫_0^z f(w)w^{−1/2}(z−w)^{ν−1}dw, c_ν = Γ(ν+½)/(√π Γ(ν)). ᾱ = 𝒜α, **δ = α − ᾱ**. 𝒜(w^k) = c_kz^k, c_k = (½)_k/(ν+½)_k.

**Lemma 7.** M_K(u)−P_K(u) for h = 1+φ equals −½∫_{S_u}(∂_uφ)²+(1/(2|S_u|))(∫_{S_u}∂_uφ)²+O(‖φ‖³_{C²}), S_u = S^{d−1}∩u^⊥.
*Proof.* The radial function is ρ(θ) = 1+φ−½|∇φ|²+O(3). A point τu+rθ (θ ∈ S_u) is on ∂K iff r+τ²/2 = 1+φ(θ)+τ∂_uφ(θ)−½|∇φ(θ)|²+O(3). Integrate r^{d−1}/(d−1): the section has volume κ_{d−1}+∫φ+((d−2)/2)∫φ²+∫[τ∂_uφ−½|∇φ|²−½τ²]+O(3), maximal for τ = |S_u|^{−1}∫∂_uφ. The projection has support function h|_{S_u}, so P_K(u) = κ_{d−1}+∫_{S_u}φ+½∫_{S_u}[(d−2)φ²−|∇_{S_u}φ|²]+O(3). Subtract and use |∇φ|² = (∂_uφ)²+|∇_{S_u}φ|². ∎

So D²(M−P)(1)[a,b] = −B_d(a,b), B_d(a,b)(u) = ∫_{S_u}∂_ua∂_ub−|S_u|^{−1}∫∂_ua∫∂_ub. For zonal a, b: ∂_ua(θ) = <e,u>a'(<θ,e>), so
B_d(a,b) = (1−z)|S^{d−2}|{𝒜(αβ)−𝒜α·𝒜β}(z). (5.1)

**Lemma 8.** For U ∈ C^∞[0,1], U = 0 near [0,½], let V(z) = U(√z) and 𝔉̂U = ∂_ε𝔉U|_{ε=0}. Then I^ν𝔉̂U = −2(1−z){I^ν(αV')−ᾱI^νV'}, and
𝔉̂U = −2{(1−z)δV' − ν[(1−z)ᾱ'+δ]V} + (integral operators with bounded kernels applied to V). (5.2)
Consequently, uniformly on [¼,1],
**T_+−T_− = −2ε(1−z)δ(z)+O(ε²), log(k_+/k_−) = 4νε√z[(1−z)ᾱ'(z)+δ(z)]+O(ε²).** (5.3)
*Proof.* Let g_ε be the velocity (3.1) for K_ε = 1+εa and η = σU'−U; g_0 = b, the odd extension of −U/(d−1). P is stationary along g_ε, so by (1.3) and Lemma 5, κ_{d−2}z^{−(ν+1/2)}2νzN_ε = D(M−P)(1+εa)[g_ε]. As D(M−P)(1) = 0, ∂_εN_ε|_0 = −(z^{ν−1/2}/(2νκ_{d−2}))B_d(a,b). Here β(w) = −(2√w/(d−1))V'(w). Insert (5.1), (4.2) and z^{ν−1/2}𝒜f = c_νΓ(ν)I^ν(w^{−1/2}f). The constant is c_ν|S^{d−2}|/(νκ_{d−2}) = 2. This is the first formula.
For a polynomial π and y ∈ L^1 expand π(z) at w: π(z)I^νy = I^ν[Σ_{j≥0}((ν)_j/j!)I^j(π^{(j)}y)]. (5.4)
So I^ν(αV')−ᾱI^νV' = I^ν[𝓛V], 𝓛V = δV'−Σ_{j≥1}((ν)_j/j!)I^j(ᾱ^{(j)}V') = δV'−νᾱ'V−𝓡V, where
𝓡V = −νI(ᾱ''V)+Σ_{j=2}^4((ν)_j/j!)[I^{j−1}(ᾱ^{(j)}V)−I^j(ᾱ^{(j+1)}V)]. (5.5)
By (5.4) with π = 1−z: (1−z)I^νG = I^ν[(1−z)G−νIG]. With G = 𝓛V and I(δV') = δV−I(δ'V) we get (5.2). On the other hand, by definition 𝔉̂U = (2√z)^{−1}{Ṫ·U'(√z)+L·U(√z)}+(integral operator), Ṫ = ∂_ε(T_+−T_−), L = ∂_εlog(k_+/k_−), and U'(√z) = 2√zV'(z). Two such representations have the same coefficients: test at a point z with V(z) = 0, V'(z) = 1 and then V(z) = 1, V'(z) = 0, with ‖V‖_{L^1} → 0. ∎
(Direct check: at t = ±√z one finds Γ = ±2ε(1−z)√z(p_1−α)+O(ε²) with p = εp_1, p_1 = ᾱ; hence T_± = √z±ε(1−z)(ᾱ−α). Both formulas in (5.3) were also checked numerically, Section 11.)

## 6. Choice of the polynomial

Let r_k = 1/c_k−1 = (ν+½)_k/(½)_k−1 > 0. A polynomial δ = Σ_{k=1}^4δ_kw^k determines α_k = δ_k/(1−c_k), ᾱ_k = δ_k/r_k, and a(t) = Σα_kt^{2k+1}/(2k+1).
Take δ_*(s) = s(s−1)²(P+Qs). Then ᾱ_*'(1) = S_1P+S_2Q, S_1 = 1/r_1−4/r_2+3/r_3, S_2 = 2/r_2−6/r_3+4/r_4.

**Lemma 9.** With n = d−1: S_1−S_2 = n(n−3)(n+1)(n³+7n²+15n+45)/[(n−1)(n+3)(n+7)(n²+6n+15)(n²+7n+15)]. So S_1 ≠ S_2 for d ≠ 4.
*Proof.* r_1 = n−1, r_2 = (n−1)(n+3)/3, r_3 = (n−1)(n²+7n+15)/15, r_4 = (n−1)(n+7)(n²+6n+15)/105. Add the fractions (checked by computer algebra). ∎

So for a fixed A > 0, A ≠ S_1, we can solve P+Q = −1, S_1P+S_2Q = −A, with Q = (A−S_1)/(S_1−S_2) ≠ 0. Fix these. Let z_* ∈ (9/16,1), and δ(z) = δ_*(z/z_*), ᾱ(z) = ᾱ_*(z/z_*). If z_* is close enough to 1, then on [z_*,1]:
(C1) δ(z_*) = δ'(z_*) = 0, δ''(z_*) < 0, δ < 0 on (z_*,1];
(C2) (1−z)ᾱ'+δ < 0; (C3) (1−z)(νᾱ'−δ')+(ν+1)δ < 0;
(C4) C_ν(1−z_*)max_{2≤j≤4}sup|ᾱ^{(j)}| < ½ν min|ᾱ'|, where C_ν is such that |𝓡V(z)| ≤ C_ν(z−z_*)max_j sup|ᾱ^{(j)}|·sup_{[z_*,z]}|V|.
*Proof.* With s = z/z_* ∈ [1,1/z_*]: (1−z)d/dz = (1/z_*−s)d/ds. ᾱ_*'(1) = −A, δ_*'(1) = 0, δ_*''(1) = −2. For s near 1: δ_* < 0 for s ≠ 1, ᾱ_*' ≤ −A/2, |δ_*'| ≤ νA/4. So the terms with (1−z) are ≤ 0 and < 0 for z < 1, and the terms with δ are ≤ 0 and < 0 for z > z_*. (C4) is clear. ∎

Let a_0 belong to this δ, and a_ϑ to δ+ϑz (only the coefficient of t³ changes; the degree is 9 since Q ≠ 0).

**Lemma 10 (exact double zero).** For small ε > 0 there are ϑ(ε) → 0, z_0(ε) → z_* such that for h_1 = 1+εa_{ϑ(ε)}: T_+−T_− = ε(1−z)(z−z_0)²D_ε(z) with D_ε ≥ c > 0 on [z_0,1], c independent of ε. (Moreover T_+(z_0) = T_−(z_0) = t_0 → √z_* > ¾.)
*Proof.* T_+−T_− vanishes for ε = 0 and for z = 1. So T_+−T_− = ε(1−z)D(z;ε,ϑ) with D ∈ C^∞, D(z;0,ϑ) = −2(δ(z)+ϑz). The equations D = 0, ∂_zD = 0 for (z,ϑ) hold at (z_*,0) for ε = 0; the Jacobian determinant is ∂_zD·∂_ϑ∂_zD−∂_ϑD·∂_z²D = −(−2z_*)(−2δ''(z_*)) ≠ 0. The implicit function theorem gives z_0(ε), ϑ(ε). As D → −2δ in C², (C1) gives the lower bound. ∎

**Lemma 11.** Let φ = T_+∘T_−^{−1}: [t_0,1] → [t_0,1] and Q = (k_+/k_−)∘T_−^{−1}. For small ε (and ψ = 0), with c > 0 independent of ε:
Q ≤ 1−cε, Qφ' ≤ 1−cε, φ(t) > t on (t_0,1), φ(t_0) = t_0, φ(1) = 1, φ'(t_0) = 1, φ'(1) < 1.
*Proof.* Q by (5.3) and (C2). log φ' = log(T_+'/T_−') = 2√z·∂_z(T_+−T_−)+O(ε²) = 4ε√z[δ−(1−z)δ']+O(ε²), so log(Qφ') = 4ε√z[(1−z)(νᾱ'−δ')+(ν+1)δ]+O(ε²); use (C3). The rest is Lemma 10. ∎

## 7. Linear theory

Y as above, Z = {F ∈ C^0[z_0,1]: F(z_0) = 0}, Z_0 = {F ∈ Z: I^νF(1) = 0}, a closed hyperplane of Z.

**7.1 Principal part.** 𝔓U = k_+U∘T_+−k_−U∘T_−. 𝔓U = F ⟺ U = Q·U∘φ+f, f = −(F/k_−)∘T_−^{−1}. If Q ≤ 1−c_1, then 𝔓: Y → Z is bijective, U = Σ_{n≥0}Q_n·f∘φ^n, Q_n = Π_{j<n}Q∘φ^j ≤ (1−c_1)^n, ‖U‖_0 ≤ c_1^{−1}‖f‖_0. If also Qφ' ≤ 1−c_1 and f ∈ C^1, then U ∈ C^1 (the series of the derivatives converges uniformly, since Q_n(φ^n)' = Π(Qφ')∘φ^j ≤ (1−c_1)^n and |Q_n'| ≤ Cn(1−c_1)^{n−1}), and U' = Qφ'U'∘φ+Q'U∘φ+f' gives
‖U'‖_0 ≤ c_1^{−1}(‖Q'‖_0‖U‖_0+‖f'‖_0). (7.1)

**7.2 Lemma 12 (uniqueness).** There is ε_1 > 0 such that for 0 < ε < ε_1 and ψ = 0: if U ∈ Y, 𝔉U = 0 and U(1) = 0, then U = 0.
*Proof.* Suppose there are ε_j → 0 and U_j with ‖U_j‖_0 = 1. Extend U_j by 0 to [0,t_0(ε_j)]. 𝔓U_j = −ε_j𝒦̂U_j, where 𝒦̂U_j is bounded in C^1. In (7.1) c_1 = cε_j, ‖Q'‖_0 = O(ε_j), ‖f'‖_0 = O(ε_j). So the U_j are bounded in C^1[t_0(ε_j),1], and a subsequence converges uniformly on [0,1] to a Lipschitz function U_0 with ‖U_0‖_0 = 1, U_0 = 0 on [0,√z_*], U_0(1) = 0.
*Limit equation.* Let χ ∈ C_c^∞((z_*,1)). ∫χ𝔓_εU dz = ∫U(t)[G_+(t)−G_−(t)]dt, G_± = (χk_±/T_±')∘T_±^{−1}, smooth in (ε,t) and equal at ε = 0. So ε_j^{−1}(G_+−G_−) converges uniformly, and 0 = ∫χε_j^{−1}𝔉_{ε_j}U_jdz → the distribution 𝔉̂U_0 applied to χ, 𝔉̂ as in (5.2) for δ (since ϑ(ε_j) → 0). The first formula of Lemma 8 holds for Lipschitz U by approximation (V_k → V uniformly, V_k' → V' in L^1, bounded). So with V = U_0(√z): I^ν[𝓛V] = 0 on [z_*,1), hence 𝓛V = 0, that is
δV' = νᾱ'V+𝓡V a.e. (7.2)
On (z_*,1] δ ≠ 0, so V ∈ C^1(z_*,1].
*Maximum principle.* Let |V(z_1)| = max|V| =: M_1 > 0. V vanishes at z_* and at 1, so z_1 is interior and V'(z_1) = 0. But |νᾱ'V| = ν|ᾱ'|M_1 and |𝓡V| < ½ν|ᾱ'|M_1 at z_1 by (C4). This contradicts (7.2). ∎

**Fix ε ∈ (0,ε_1) and K_1.** Constants may now depend on ε.

**7.3 Lemma 13.** There are r_0, δ_0 > 0, C such that for all ψ ∈ E with |ψ|_{r_0} < δ_0:
(a) Q, Qφ' ≤ 1−c_1, φ(t) > t in (t_0,1), φ'(t_0) = 1, φ'(1) < 1, all uniformly in ψ (c_1 = c_1(ε));
(b) U ↦ (U(1),𝔉_ψU) is a bijection Y → R×Z_0, and ‖U‖_0 ≤ C(|U(1)|+‖𝔉_ψU‖_0).
*Proof.* (a) T_±^ψ−T_± is flat at z_0, vanishes at z = 1 and is small in C³. So (T_+^ψ−T_−^ψ)/((1−z)(z−z_0)²) is uniformly close to εD_ε. The other claims are stable under small changes in C^1.
(b) *Estimate.* If it fails for every δ_0, C, there are ψ_j → 0 in C^{r_0} and U_j, ‖U_j‖_0 = 1, with U_j(1) → 0, F_j = 𝔉_{ψ_j}U_j → 0. Then U_j = 𝔓^{−1}F_j−𝔓^{−1}𝒦U_j; the first term tends to 0, the second is bounded in C^1 by 7.1. A subsequence converges uniformly to U with ‖U‖_0 = 1, 𝔉_0U = 0, U(1) = 0. This contradicts Lemma 12.
*Bijectivity.* 𝔓_ψ: Y → Z is an isomorphism and 𝒦_ψ: Y → Z is compact, so 𝔉_ψ: Y → Z is a Fredholm operator of index 0. By (4.3) its range lies in the hyperplane Z_0, so 𝔉_ψ: Y → Z_0 has index 1, and U ↦ (U(1),𝔉_ψU) ∈ R×Z_0 has index 0. It is injective by the estimate, so it is bijective. ∎
(So the deformation exists because of (4.3): at u ⊥ e sections and projections always agree.)

**7.4 Lemma 14 (regularity, tame estimate).** Let |ψ|_{r_0} < δ_0, let F ∈ Z_0 be C^∞ and flat at z_0, c ∈ R. The solution U of U(1) = c, 𝔉_ψU = F belongs to E, and with some fixed r
‖U‖_k ≤ C_k{‖F‖_k+(1+|ψ|_{k+r})(|c|+‖F‖_0)} for all k.
*Proof.* We use the interpolation inequalities for C^k norms and the resulting estimates for products and compositions. The functions Q, φ, T_±, 1/k_−, and the kernels of 𝒦_ψ have C^k norms ≤ C_k(1+|ψ|_{k+r}) (Section 8.1), and their C² norms are bounded. U = Q·U∘φ+f, f = −((F−𝒦_ψU)/k_−)∘T_−^{−1}.
*Step k−1 → k.* Suppose U ∈ C^{k−1}. Then 𝒦_ψU ∈ C^k and ‖𝒦_ψU‖_k ≤ C_k(‖U‖_{k−1}+(1+|ψ|_{k+r})‖U‖_0). Formally
U^{(k)} = M_kU^{(k)}∘φ+R_k, M_k = Q(φ')^k, R_k = f^{(k)}+Σ_{i<k}c_{k,i}U^{(i)}∘φ, (7.3)
where c_{k,i} is a sum of products of derivatives of Q and φ with k−i derivatives in excess. By interpolation ‖R_k‖_0 ≤ C_k{‖F‖_k+‖U‖_{k−1}+(1+|ψ|_{k+r})(‖U‖_0+‖F‖_0)}.
*The products* M_{k,n} = Π_{j<n}M_k∘φ^j satisfy M_{k,n} ≤ C_k(1−c_2)^n. Indeed φ'(t) ≤ 1+C(t−t_0), so M_k ≤ 1−c_2 on some [t_0,t_0+ρ_k]; φ' ≤ 1 and M_k ≤ 1−c_1 on some [1−ρ,1]; between them φ(t)−t is bounded below, so an orbit spends at most n_k steps there. (Orbits increase to 1.) Hence X = M_kX∘φ+R has a unique bounded solution X = ΣM_{k,n}R∘φ^n, and ‖X‖_0 ≤ C_k‖R‖_0.
*Differentiability.* X = U^{(k−1)} solves (7.3) for k−1 with R_{k−1} ∈ C^1. Differentiate the series for X term by term: M_{k−1,n}(φ^n)' = M_{k,n}, and |M_{k−1,n}'| ≤ C_kn(1−c_2)^{n−1} because (φ^i)'M_{k−1,i} = M_{k,i}. So U^{(k−1)} ∈ C^1, and (7.3) holds. Hence ‖U^{(k)}‖_0 ≤ C_k‖R_k‖_0. Induction and Lemma 13 give the estimate.
*Flatness.* At t_0: U^{(k)}(t_0)(1−Q(t_0)) = R_k(t_0), and R_k(t_0) is a combination of F^{(j)}(z_0) = 0 and U^{(i)}(t_0), i < k. By induction all U^{(k)}(t_0) = 0. ∎

## 8. The nonlinear step

**8.1 Tame maps.** Let X be a compact interval or a product of such intervals. A map Φ from a ball {u ∈ E: |u|_{r_0} < δ_0} to C^∞(X) is called tame if for some r and all k
‖Φ(u)‖_k ≤ C_k(1+|u|_{k+r}), ‖Φ'(u)v‖_k ≤ C_k(|v|_{k+r}+|u|_{k+r}|v|_r), ‖Φ''(u)(v,v)‖_k ≤ C_k(|v|_{k+r}|v|_r+|u|_{k+r}|v|_r²).
From the interpolation inequalities, the product estimate, the estimate ‖F(f)‖_k ≤ C(1+‖f‖_k) for smooth F and bounded f, and ‖f∘G‖_k ≤ C(‖f‖_k+‖f‖_1‖G‖_k) for ‖G‖_1 ≤ C, it follows by the chain rule that tame maps are stable under sums, products, superposition with smooth functions, composition, integration over a factor of X (also against (1−y²)^{ν−1}dy), divided differences, and solution of scalar equations Φ(u)(y,s) = 0 with |∂_sΦ| ≥ c for s = s(u)(y) [s' = −(Φ'(u)v)(y,s)/∂_sΦ, and ‖s‖_{k+1} ≤ C(1+‖∂Φ‖_k+‖∂Φ‖_1‖s‖_k)].
The following are obtained in this way from ψ: w_ψ, h_ψ, x_ψ, m_ψ; Z(t,p); T_±(z,p) as inverse functions; Γ_0 in (1.5), J and Ξ; p_ψ(z) from Ξ = 0; 𝓜(ψ); T_±(z), Δ_±, κ_±, κ̃_±, κ_±^♯, κ̃_±^♯, k_±, Q, φ. So 𝓜: {|ψ|_{r_0} < δ_0} → H_0 is tame, and so is
**P(ψ) = (∫_{t_0}^1ψτ^{−2}dτ, 𝓜(ψ)) ∈ G := R×H_0, P(0) = 0.**

**8.2 The inverse of P'(ψ).** Let η ∈ E, U = σ∫ητ^{−2}. By Lemma 5 and (4.2) P'(ψ)η = (U(1), −(2νΓ(ν)/(d−1))·z·I^ν[𝔉_ψU]). On functions that are flat at z_0, I^ν is bijective with inverse D^ν = (d/dz)^{N_1}I^{N_1−ν}, ‖D^νk‖_j ≤ C‖k‖_{j+N_1}. Given (c,k) ∈ G let F = −((d−1)/(2νΓ(ν)))D^ν(k/z). F is flat and I^νF(1) = const·k(1) = 0. By Lemmas 13, 14 there is exactly one U ∈ E with U(1) = c, 𝔉_ψU = F. Put 𝒱(ψ)(c,k) = σU'−U. Then P'(ψ)𝒱(ψ)y = y and, for some r, |𝒱(ψ)y|_k ≤ C_k(‖y‖_{k+r}+|ψ|_{k+r}‖y‖_r).

**8.3 Smoothing operators.** Let N ∈ ℕ, χ ∈ C_c^∞((0,1)), ∫χ = 1, ∫s^jχ = 0 for 1 ≤ j ≤ N. For u ∈ E, extended by 0 to t < t_0, let S_θu(t) = ∫u(t−s)θχ(θs)ds, θ ≥ 1. It uses only values to the left of t. So S_θ: E → E, |S_θu|_k ≤ C_kθ^{k−j}|u|_j for k ≥ j, and |u−S_θu|_j ≤ Cθ^{−(k−j)}|u|_k for 0 ≤ k−j ≤ N.

**8.4 Lemma 15 (Nash–Moser iteration).** Let P: {u ∈ E: |u|_r < δ} → G, P(0) = 0, satisfy for all k
(i) ‖P'(u)v‖_k ≤ C_k(|v|_{k+r}+|u|_{k+r}|v|_r); (ii) ‖P(u+v)−P(u)−P'(u)v‖_k ≤ C_k(|v|_{k+r}|v|_r+|u|_{k+r}|v|_r²);
(iii) P'(u)𝒱(u)y = y, |𝒱(u)y|_k ≤ C_k(‖y‖_{k+r}+|u|_{k+r}‖y‖_r).
Then for N = 20r+5 there is η > 0 such that for every y ∈ G with ‖y‖_N ≤ η there is u ∈ E with P(u) = y. If y → 0 in G, these u tend to 0 in E.
*Proof.* θ_{j+1} = θ_j^{3/2}, θ_0 large; u_0 = 0, e_j = y−P(u_j), v_j = S_{θ_j}𝒱(u_j)e_j, u_{j+1} = u_j+v_j. Let μ = 8r+2, λ = 4r+1, κ = θ_0^μ‖y‖_N ≤ κ_0 ≤ 1. We show by induction
(a_j) |u_j|_{2r} ≤ min(1,δ/2), (b_j) ‖e_j‖_r ≤ κθ_j^{−μ}.
(b_0) is clear. *High norms.* Let k ≥ 2r and let (a_i), (b_i) hold for i < j. By (i), (ii) with u = 0: ‖P(u_i)‖_{k−r} ≤ C|u_i|_k. So |𝒱(u_i)e_i|_{k−2r} ≤ C(‖y‖_k+|u_i|_k), |v_i|_k ≤ Cθ_i^{2r}(‖y‖_k+|u_i|_k), and with A_i = ‖y‖_k+|u_i|_k: A_{i+1} ≤ C_kθ_i^{2r}A_i. As Π_{i<j}θ_i ≤ θ_j² and C_k^j ≤ C_k'θ_j,
|u_j|_k ≤ C_k''‖y‖_kθ_j^λ for all k ≥ 2r. (8.1)
*Error.* e_{j+1} = P'(u_j)(1−S_{θ_j})𝒱(u_j)e_j−{P(u_j+v_j)−P(u_j)−P'(u_j)v_j}. By (i), 8.3 and (8.1) with k = N the first term is ≤ Cθ_j^{−(N−4r)}|𝒱(u_j)e_j|_{N−2r} ≤ Cκθ_j^{λ−N+4r} in ‖·‖_r. Next |v_j|_{2r} ≤ Cθ_j^{2r}|𝒱(u_j)e_j|_0 ≤ Cθ_j^{2r}‖e_j‖_r ≤ Cκθ_j^{2r−μ}, so by (ii) the second term is ≤ Cκ²θ_j^{4r−2μ}. Both exponents are ≤ −3μ/2−1 by the choice of μ, λ, N. For θ_0 large (b_{j+1}) follows. Σ_j|v_j|_{2r} ≤ Cκ gives (a_{j+1}) if κ_0 is small.
*Convergence.* For given k ≥ 2r interpolate between |v_j|_{2r} ≤ Cκθ_j^{−6r−2} and |v_j|_{N'} ≤ C‖y‖_{N'}θ_j^{3λ/2} with N' so large that the exponent of θ_j is < −1. So Σ_j|v_j|_k converges and tends to 0 for y → 0. The limit u is in E, |u|_r < δ, and P(u) = y by (b_j). ∎

**8.5 End of the proof of Proposition 4.** P of 8.1 satisfies (i)–(iii): (i), (ii) by tameness and Taylor's formula, (iii) by 8.2. Apply Lemma 15 to y = (c,0) with |c| small: ψ_c ∈ E, 𝓜(ψ_c) = 0, ∫ψ_cτ^{−2} = c, ψ_c → 0 in C^∞ for c → 0. ∎ This proves Theorem 1 and the Corollary.

## 9. Theorem 2 (d = 3; the same for all d ≠ 4)

By (5.1), (5.4) and the notation of Section 5, for odd b with b = 0 for t² ≤ z_*, V(z) = b(√z): B(a,b) = 0 ⟺ I^ν(αV') = ᾱI^νV' ⟺ δV' = νᾱ'V+𝓡V on (z_*,1] (for z ≤ z_* both sides of B(a,b) = 0 vanish). Take δ, ᾱ of Section 6 (only (C1) and ᾱ'(z_*) < 0 are needed). Then νᾱ'/δ > 0 near z_* and νᾱ'/δ ≥ c(z−z_*)^{−2} there. Let 𝓔(z) = exp(−∫_z^1νᾱ'/δ). 𝓔 and (z−z_*)^{−j}𝓔 tend to 0 at z_* for all j. V = 𝓔X solves the equation iff X' = (δ𝓔)^{−1}𝓡[𝓔X]. Near z_*, 𝓔 ≤ C(z−z_*)²𝓔', so ∫_{z_*}^z𝓔 ≤ C(z−z_*)²𝓔(z). By (5.5) |𝓡[𝓔X](z)| ≤ C∫_{z_*}^z𝓔|X| ≤ C(z−z_*)²𝓔(z)sup_{[z_*,z]}|X|. So |X'(z)| ≤ C sup_{[z_*,z]}|X|, and the Volterra equation X = 1+∫_{z_*}^z(δ𝓔)^{−1}𝓡[𝓔X] has a unique continuous solution. V = 𝓔X ≢ 0. From the equation V ∈ C^∞(z_*,1], and every derivative is bounded by C_k(z−z_*)^{−N_k}𝓔(z) → 0. So V, extended by 0, is in C^∞[0,1], and b(t) = sgn(t)V(t²) is an odd C^∞ function on [−1,1] that vanishes for |t| ≤ √z_*. a is an odd polynomial of degree 9 since Q ≠ 0. Neither is linear. ∎

## 10. What is used from outside

Cauchy's projection formula; Brunn's theorem; second order expansion of the volume in the support function; Fredholm operators of index 0 under compact perturbations; Arzelà–Ascoli; interpolation, product and composition estimates for C^k norms. The inverse function theorem of Nash and Moser is not quoted: the version needed is proved in 8.4. (Hamilton's paper could not be opened; both hosts refused automated access.)

## 11. Numerical tests (own programs in `code_blind_A/`; no argument depends on them)

| Program | Test | Result |
|---|---|---|
| `t1_linear.py` | identity 𝒜(αβ) = 𝒜α·𝒜β for the flat solution, by quadrature, d = 3, 5, 6, 7 | relative error 10^{−10} to 10^{−15} |
| `t1_linear.py`, `t5_symbols.py` | S_1, S_2 for d = 3,…,13; factorization of Lemma 9 | S_1 = S_2 = 0 for d = 4 only |
| `t5_symbols.py` | formulas (5.3) and p = εᾱ+O(ε²) against the exact body, d = 3, 5, 6, 8 | error/ε² → 0 |
| `t2_double_zero.py` | exact double zero of T_+−T_− by tuning ϑ, d = 3 | found; ϑ = −5·10^{−5} |
| `t3_nonlinear.py` | formula of Lemma 5 against finite differences, d = 3 | relative error 4·10^{−4} (step error) |
| `t4_adapted.py` | linearized operator in the basis exp(−C/τ)τ^γ·polynomials, with C predicted by k_±, T_±, d = 3 and 5 | exactly one small singular value: 4·10^{−9} (next 3.6·10^{−3}) for d = 3; coefficients of the kernel decay to 10^{−8} |
| `t6_conditions.py` | (C1)–(C3) and Lemmas 10, 11 for explicit bodies with max|a| = 0.06, d = 3, 5, 6, 7, 9, 11 | all hold |

## 12. Checks of special cases and remarks

- **d = 4.** ν = 1 and (5.4) has two terms. With 𝒜f = z^{−1/2}∫… one finds ᾱ' = δ/(2z), so S_1 = S_2 = 0 and (C2) cannot be satisfied together with (C1). B_4(a,b) = 0 is equivalent to (α−𝒜α)(β−𝒜β) = 0; for a polynomial a that is not linear this forces b to be linear. So the analogue of Theorem 2 is false for d = 4, in agreement with the hypothesis.
- **Degree.** For d ≥ 5, S_1 > 0, so Q = 0 (degree 7) is possible: take A = S_1. For d = 3, S_1 < 0 and P = −1, Q = 0 gives the wrong sign: with degree 7 the flat solution does not exist. This explains the degree 9.
- **Translations.** b = t gives V = √z, which solves (7.2) for every a but does not vanish near z_*. This is the trivial deformation.
- **Pole.** At z = 1 one has Q(1) = φ'(1)^ν < 1 for every body near the ball with T_+'(1) < T_−'(1) (checked numerically). The functional equation alone has therefore no solution; the deformation exists only because of the integral terms and (4.3). A proof that neglects them near the pole would be wrong.

**The points where an error would be most likely, and why they hold.** (1) The linearization at K_1 has a nontrivial kernel: it is an index argument with (4.3), and it is confirmed numerically by one tiny singular value. (2) Lemma 12: uniform C^1 bounds for ε → 0 need (C2) and (C3), which hold only for z_* close to 1. (3) Smoothness at the pole: T_±(z) are smooth up to z = 1 because Z(±1,p) = 1. (4) Loss of derivatives: handled by the tame estimates of Lemma 14; the constant in M_k = Q(φ')^k can exceed 1, but only finitely often along an orbit. (5) Flatness at t_0: Q(t_0) < 1 and φ'(t_0) = 1.
