Curated by Paata Ivanisvili

# Blind reconstruction A (level 1) — shock profiles of the BGK equation at every Mach number (boltzmann-shock-profiles, N183)

Protocol. From the target folder only `blind_statements_A.md` was read (md5 3a7bcda908002a5618bc4d324437f3c7). No other file of the folder, no sheet and no git history was read. The hints file `blind_hints_A.md` was **not** opened. The proofs below were written before any literature search. Times are Pacific time, 22 December 2026. Start 03:59 PT; first version with all proofs: 04:29 PT; literature search: 04:34–04:45 PT; final version: 04:45 PT. Changes after the first version: more precise wording in the second proof of Theorem 2 (the neighbourhood U, the end of (iii)); the step from W^n to α^n in Section 7 is justified; the remark at the end of Section 1 is corrected and Section 8 extended; Sections 9 and 10 are new. No argument was replaced.

## 0. Verdicts

| Statement | Verdict | Main tool |
|---|---|---|
| Theorem 1 (BGK, every Mach number) | **VALID** (complete proof) | finite systems (Theorem 2) + a uniform bound from the entropy flux, Prop. A |
| Theorem 2 (finite systems) | **VALID** (complete proof) | the exit set of P is the part of ∂P that is visible from the point (g_k/ξ_k); so it is a deformation retract of P |
| Theorem 3 (discrete velocity BGK) | **VALID** (complete proof) | Theorem 2 |
| Theorem 4 (discrete velocity Boltzmann) | **VALID** (complete proof) | Theorem 2 for Q+ε(M[f]−f), ε → 0 |

No correction of the statements is needed. "J = Σg_iφ_i with some g_i > 0" is read as: with numbers g_i that are all positive.

**Route for Theorem 1.** Replace ξ by the speed ω = ξ+σ sgn ξ and v by a bounded set (parameters σ → 0, R → ∞), and discretise v. Theorem 2 gives solutions of the finite systems. For fixed (σ,R) all bounds are trivial, and one gets a solution of the problem with continuous velocities. The only difficulty is a bound that does not depend on (σ,R). It comes from the identity

  H(x) = ∫ωf log f dv = ∫ωM(r log r−r+1)dv + α·J, r = f/M, M = exp(α·φ),

in which α·J ≤ j(log(Cρβ^{d/2})−g₀β), β = 1/(2T), g₀ > 0. As H is bounded, a small temperature at x forces a large entropy production at x. The total entropy production is bounded. So the set of cold points is short: ∫_Yβ dx ≤ C(√L+|Y|L), where L is the logarithm of κ_* = sup ρ√β. On the other hand, near a point x₀ where κ = ρ√β is almost maximal there is a set of length ≥ cβ(x₀)^{−1/2} on which β ≥ cβ(x₀). Both together bound κ_*.

## 1. Theorem 2

Let X_k = N_k/ξ_k; X is a C¹ vector field on a neighbourhood of P in Λ, tangent to Λ because Σξ_kX_kφ_k = ΣN_kφ_k = 0. If P is empty there is nothing to prove. Let M ∈ P be a hyperbolic rest point. As N_k > 0 where f_k = 0, all rest points in P lie in P°. So P is a compact convex polytope with interior P° in Λ. Let

  P⁻ = {f ∈ P : f_k = 0 for some k with ξ_k < 0}, P⁺ = {f ∈ P : f_k = 0 for some k with ξ_k > 0}; ∂P = P⁻∪P⁺.

**Lemma 1.** P⁻ is not empty and is a strong deformation retract of P.

*Proof.* Let f*_k = g_k/ξ_k. Then Σξ_kf*_kφ_k = J, so f* ∈ Λ; f*_k > 0 if ξ_k > 0 and f*_k < 0 if ξ_k < 0. For f ∈ P let t(f) = min{f_k/(f_k−f*_k) : ξ_k < 0} ∈ [0,1); there is at least one such k. t is continuous. The point f+t(f*−f) has positive coordinates for ξ_k > 0, t ∈ (0,1], and its coordinates with ξ_k < 0 are ≥ 0 if and only if t ≤ t(f). So r(f) = f+t(f)(f*−f) ∈ P⁻, and r(f) = f for f ∈ P⁻. The homotopy f+st(f)(f*−f), 0 ≤ s ≤ 1, stays in P and fixes P⁻. ∎

So H_*(P,P⁻) = 0 (singular homology).

**The flow.** At a point of P with f_k = 0, ξ_k < 0 we have f_k′ < 0, and the orbit leaves P immediately in forward time; if f_k = 0, ξ_k > 0, then f_k′ > 0, and the orbit leaves P immediately in backward time. If an orbit in P leaves P at some forward time, it does so at a point of P⁻: at a point of ∂P∖P⁻ all vanishing coordinates increase. Therefore a complete orbit in P stays in P°, and the set of all complete orbits in P is a compact subset of P°. Let f(·) be an orbit that stays in P for all x ≥ x₀. Its ω-limit set is a compact connected invariant set in P, hence in P°; h is constant on it, so it consists of rest points; as there are finitely many, f(x) converges to a rest point as x → +∞. The same holds for x → −∞. On a non-constant orbit in P° h is strictly decreasing, so if it has limits at both ends, they are different.

Hence for Theorem 2 it is enough to find a non-constant complete orbit in P that has M as one of its limits. **Assume that there is none.** We derive a contradiction.

**First proof (Conley index).** Let 𝓘 ⊂ P° be the union of all complete orbits in P. By the above (P,P⁻) is an index pair for 𝓘 (P⁻ is closed, P⁻ is positively invariant relative to P trivially, and orbits leave P through P⁻). 𝓘 is the disjoint union of {M} and 𝓘′ = 𝓘∖{M}. 𝓘′ is closed: otherwise there are y_n ∈ 𝓘′, y_n → M. Let B be a small closed ball around M in which {M} is the only complete orbit (M is hyperbolic). The orbit of y_n leaves B in forward or in backward time; say in forward time, for infinitely many n, first at z_n ∈ ∂B after the time t_n → ∞. A limit point z ∈ ∂B of (z_n) lies in 𝓘, and its backward orbit stays in B, so it tends to M; this contradicts the assumption. So {M} and 𝓘′ are disjoint isolated invariant sets, and the Conley index of 𝓘 is the wedge of their indices. The index of the hyperbolic rest point M is a pointed sphere of dimension k = dim W^u(M), and its reduced homology is ℤ in degree k. So the homology of the index of 𝓘 is not zero. But it is H_*(P,P⁻) = 0. This is the contradiction. (C. Conley, *Isolated invariant sets and the Morse index*; J. Smoller, *Shock waves and reaction-diffusion equations*, part IV.)

**Second proof (only homology).** Let n = dim Λ, k = dim W^u(M), S⁺ = {f ∈ P : the forward orbit stays in P}. S⁺ is closed. On A = P∖S⁺ the exit map A → P⁻ is continuous, because all points of P⁻ are strict exit points, and moving along the orbits is a strong deformation retraction of A onto P⁻ (Ważewski). So H_*(P,P∖S⁺) = H_*(P,P⁻) = 0. Let W ⊂ S⁺ be the set of the points whose orbit tends to M, W′ = S⁺∖W.
(i) *W and W′ are closed.* Let y_n → y ∈ S⁺, B as above. If y_n ∈ W, y ∈ W′, let t_n be the last time at which the orbit of y_n is outside int B. If (t_n) had a bounded subsequence, the orbit of y would end in B, so y ∈ W. So t_n → ∞, and a limit point of the points of ∂B at the times t_n has a complete orbit in P whose forward part stays in B; so it is non-constant and tends to M, a contradiction. If y_n ∈ W′, y ∈ W, the orbit of y_n comes close to M and later leaves B, after a time in B that tends to ∞; a limit point of the exit points has a complete orbit in P that tends to M as x → −∞, a contradiction. By the same argument there is a neighbourhood V of M such that W∩V = W^s_loc(M)∩V.
(ii) By excision for the disjoint closed sets W, W′, H_*(P,P∖S⁺) = H_*(P,P∖W)⊕H_*(P,P∖W′). So H_k(P,P∖W) = 0.
(iii) We may take V to be an open ball in suitable coordinates in which W∩V is the intersection with an (n−k)-plane; so H_k(V,V∖W) = ℤ. As W is compact and all its orbits tend to M, there is T with Φ_T(W) ⊂ V, where Φ is the flow. Let U be a neighbourhood of W in P with Φ_t(U) ⊂ P for 0 ≤ t ≤ T and Φ_T(U) ⊂ V. It exists: W is compact, the orbits of points of W are in P° for t > 0, and at a point of W on ∂P all vanishing coordinates have positive derivatives, also at nearby points of P. If z ∈ U and Φ_t(z) ∈ W for some t ≤ T, then z ∈ W; so Φ_T maps (U,U∖W) into (V,V∖W). The composition H_k(V₁,V₁∖W) → H_k(P,P∖W) = H_k(U,U∖W) → H_k(V,V∖W), where V₁ ⊂ V∩U is a small ball around M, the first map is induced by the inclusion and the second one by Φ_T, is induced by Φ_T : V₁ → V. For small V₁ this map is homotopic to the inclusion through Φ_t, 0 ≤ t ≤ T, as a map of pairs into (V,V∖W), and the inclusion (V₁,V₁∖W) → (V,V∖W) induces an isomorphism of H_k = ℤ. So H_k(P,P∖W) ≠ 0. This contradicts (ii). ∎

**Conclusion.** So there is a non-constant solution f : ℝ → P° with the limit M at one end and another rest point at the other end. If there are exactly two rest points M₁, M₂, one of them hyperbolic, then it joins M₁ and M₂; as h decreases strictly along it, h(M₁) ≠ h(M₂), and if h(M₁) ≥ h(M₂), it starts at M₁ and ends at M₂. **Theorem 2 is valid.** ∎

*Remark.* If all ξ_k are negative, then for f ∈ P the whole ray f+s(f−f*), s ≥ 0, lies in P; so a bounded P is empty, and the theorem is void but correct.

## 2. Theorem 3

We prove a version with weights, which is needed for Theorem 1. Let K be finite, w_k > 0, φ_k ∈ ℝ^m spanning ℝ^m, ω_k ≠ 0 of both signs, and suppose that there are vectors with e·φ_k = 1, e′·φ_k = ω_k for all k. Let J = Σg_kφ_k, g_k > 0, and P = {F ≥ 0 : Σω_kF_kφ_k = J}. Theorem 3 is the case w_k = 1, ω_k = ξ_k.

**Lemma 2.** (a) For F ∈ P the vector ΣF_kφ_k is in the interior of the cone generated by the φ_k. (b) For every W in this interior there is exactly one α = α(W) ∈ ℝ^m with Σw_ke^{α·φ_k}φ_k = W; α is a real analytic function of W. (c) P is bounded.

*Proof.* (a) Otherwise there is θ ≠ 0 with θ·φ_k ≥ 0 for all k and θ·ΣF_kφ_k = 0. So F_k = 0 whenever θ·φ_k > 0, and θ·J = Σω_kF_k(θ·φ_k) = 0. But θ·J = Σg_k(θ·φ_k) > 0, since the φ_k span ℝ^m. (b) Let Ψ(α) = Σw_ke^{α·φ_k}−α·W. Ψ is strictly convex, since its Hessian Σw_ke^{α·φ_k}φ_k⊗φ_k is positive definite. For every direction θ ≠ 0 either θ·φ_k > 0 for some k, or θ·φ_k ≤ 0 for all k and then θ·W < 0; so Ψ(tθ) → ∞ as t → ∞. A convex function with this property is coercive; so it has exactly one critical point. Analyticity follows from the implicit function theorem. (c) Σω_k²F_k = e′·J is a constant, and ω_k² ≥ c > 0. ∎

So M[F]_k = w_ke^{α(F)·φ_k} is defined and smooth in a neighbourhood of P. With w = 1 this is the first claim of Theorem 3. Let N_k(F) = M[F]_k−F_k and h(F) = Σω_k(F_klog(F_k/w_k)−F_k).

– ΣN_kφ_k = 0; N_k(F) > 0 if F_k = 0.
– Along ω_kF_k′ = N_k(F) we have h′ = ΣN_klog(F_k/w_k) = Σ(M_k−F_k)log(F_k/M_k) ≤ 0, because log(M_k/w_k) = α·φ_k and ΣN_kφ_k = 0. Equality holds only for F = M[F], i.e. at rest points.
– The rest points in P are the F with F = M[F], i.e. the vectors (w_ke^{α·φ_k}) with flux J.

**Lemma 3.** If a rest point M = (w_ke^{α·φ_k}) is nondegenerate, i.e. Σω_kM_kφ_k⊗φ_k is invertible, then it is hyperbolic. More generally let ω_kG_k′ = −(𝓛G)_k be the linearised equation at M, where 𝓛 is symmetric and ≥ 0 for ⟨G,G′⟩ = ΣG_kG′_k/M_k and ker 𝓛 = {(M_kγ·φ_k) : γ ∈ ℝ^m}. Then 0 is the only possible eigenvalue on the imaginary axis for G in {Σω_kG_kφ_k = 0}, and it is excluded if M is nondegenerate.

*Proof.* For N = M[F]−F, 𝓛 = 1−Π, where Π is the orthogonal projection onto {(M_kγ·φ_k)}: differentiating Σw_ke^{α·φ_k}φ_k = ΣF_kφ_k one gets (M[F])′G = (M_kγ·φ_k) with the same φ-moments as G. Let λω_kG_k = −(𝓛G)_k, G ≠ 0 complex, Re λ = 0. Then λΣω_k|G_k|²/M_k = −⟨𝓛G,G⟩; the left side is purely imaginary and the right side is real, so ⟨𝓛G,G⟩ = 0, 𝓛G = 0, λ = 0 and G_k = M_kγ·φ_k with γ ∈ ℂ^m. If Σω_kG_kφ_k = 0, then (Σω_kM_kφ_k⊗φ_k)γ = 0, so γ = 0 for a nondegenerate M. ∎

**Proof of Theorem 3.** All hypotheses of Theorem 2 hold: the φ_i span ℝ^m because the components of φ are linearly independent; both signs of ξ_i occur; J is admissible; P is bounded; N and h are as required. There are exactly two rest points M_±, one of them is hyperbolic by Lemma 3, and h(M_−) ≥ h(M_+). Theorem 2 gives h(M_−) > h(M_+) and the solution. **Theorem 3 is valid.** ∎ (The same holds with weights.)

## 3. Theorem 4

Let D_C(f) = f_kf_l−f_if_j for a collision C = (i,j,k,l) with G_{ij}^{kl} > 0. By the symmetries of G

(3.1) Σ_iQ_i(f)ψ_i = ¼Σ_CG_{ij}^{kl}D_C(f)(ψ_i+ψ_j−ψ_k−ψ_l).

So ΣQ_iφ_i = 0, and for f > 0, ΣQ_ilog f_i = −¼ΣG D_C(f)log(f_kf_l/(f_if_j)) ≤ 0, with equality if and only if log f is a collision invariant, i.e. f is a Maxwellian. Maxwellians satisfy Q = 0.

**Approximation.** For ε ∈ (0,1] let N^ε(f) = Q(f)+ε(M[f]−f) on P = {f ≥ 0 with flux J} (bounded by Lemma 2). If f_i = 0, then Q_i(f) = ΣG_{ij}^{kl}f_kf_l ≥ 0, so N_i^ε(f) ≥ εM_i[f] > 0. ΣN^ε_iφ_i = 0. Along ξ_if_i′ = N_i^ε the function h decreases strictly except at Maxwellians, and the Maxwellians are rest points; so the rest points in P are exactly M_−, M_+, for every ε. At a Maxwellian M the linearisation of Q is G = Mγ ↦ (ΣG_{ij}^{kl}M_iM_j(γ_k+γ_l−γ_i−γ_j))_i, which is symmetric and ≤ 0 for ⟨·,·⟩ with the quadratic form −¼ΣGM_iM_j(γ_i+γ_j−γ_k−γ_l)², and its kernel is {γ = α·φ}. So Lemma 3 applies to N^ε, and the nondegenerate one of M_± is hyperbolic. By Theorem 3 h(M_−) > h(M_+). Theorem 2 gives solutions f^ε : ℝ → P° of ξf′ = N^ε(f) with f^ε(−∞) = M_−, f^ε(+∞) = M_+. After a translation h(f^ε(0)) = h₀ := ½(h(M_−)+h(M_+)).

**The limit.** P is compact and |(f^ε)′| ≤ C. For a sequence ε → 0, f^ε → f locally uniformly; f : ℝ → P solves ξ_if_i′ = Q_i(f). h is continuous on P. So h(f(x)) is non-increasing, h(f(0)) = h₀ and h(M_+) ≤ h(f(x)) ≤ h(M_−).

*Limit sets.* Let g : ℝ → P be a complete orbit of ξg′ = Q(g) on which h is constant. Claim: g is constant. Write Q_i(g) = Q_i⁺(g)−g_iλ_i(g) with Q_i⁺, λ_i ≥ 0. For ξ_i > 0, g_i(x)exp(∫λ_i/ξ_i) is non-decreasing; so {x : g_i(x) > 0} is empty or an interval that is unbounded to the right. For ξ_i < 0 it is empty or an interval unbounded to the left. So ℝ is divided by finitely many points into open intervals on which the zero set Z = {i : g_i = 0} is constant. On such an interval, for i ∈ Z, 0 = ξ_ig_i′ = Q_i⁺(g), so g_kg_l = 0 for all collisions with i ∈ Z. By the symmetry of G, for every collision that contains an index of Z both products g_ig_j and g_kg_l vanish. So 0 = h′ = Σ_{i∉Z}Q_i(g)log g_i = −¼ΣG D_C(g)log(g_kg_l/(g_ig_j)), the sum over the collisions without indices in Z. Hence D_C(g) = 0 for all collisions, Q(g) = 0 and g′ = 0 on the interval. By continuity g is constant.
The α- and the ω-limit set of f are compact, connected, invariant, and h is constant on each of them. So they consist of rest points g ∈ P of Q with h(M_+) ≤ h(g) ≤ h(M_−). By (E) such a g has no zero component; then ΣQ_i(g)log g_i = 0, g is a Maxwellian with flux J, g ∈ {M_−,M_+}. By connectedness f(x) converges as x → ±∞ to M_− or M_+. As h(f(0)) = h₀ lies strictly between h(M_+) and h(M_−), f(−∞) = M_− and f(+∞) = M_+.
*Positivity.* If ξ_i > 0, f_i > 0 near −∞, and positivity persists to the right; if ξ_i < 0, f_i > 0 near +∞, and positivity persists to the left. So f > 0.

**The condition (E).** Let f ≥ 0 have flux J, Q(f) = 0 and A = {i : f_i > 0} ≠ V. For i ∉ A, 0 = Q_i(f) = Q_i⁺(f), so G_{ij}^{kl} > 0 implies f_kf_l = 0. Hence, if G_{ij}^{kl} > 0 and k, l ∈ A, then i ∈ A, and by symmetry j ∈ A. So A is closed and different from V. J = Σ_{i∈A}ξ_if_iφ_i lies in span{φ_i : i ∈ A}, which is by assumption contained in a hyperplane H_A of ℝ^m. So if J is not in the finite union of the hyperplanes H_A, A closed, A ≠ V, then no such f exists, and (E) holds. **Theorem 4 is valid.** ∎

## 4. Theorem 1: preparations

### 4.1 The two Maxwellians

Put j = ρ_−u_−, a = u_−+T_−/u_−, b = u_−²+(d+2)T_−, φ₀(v) = (1,ξ,|v|²), J = ∫ξφ₀M_−dv. For a Maxwellian M with parameters ρ, u, T, ∫ξφ₀M = (ρu, ρ(u²+T), ρu(u²+(d+2)T)). So J = j(1,a,b), and M has flux J if and only if ρu = j, T = u(a−u), and

(4.1) (d+1)u²−(d+2)au+b = 0.

The roots are u_− and u_+ = (d+2)a/(d+1)−u_− = b/((d+1)u_−) > 0. Let m₀ = (d+2)a/(2(d+1)). We have du²−(d+2)T = 2(d+1)u(u−m₀) for T = u(a−u). So u_−² > ((d+2)/d)T_− means u_− > m₀, and then 0 < u_+ < m₀ < a, T_+ = u_+(a−u_+) > 0, ρ_+ = j/u_+. So (ρ_+,u_+,T_+) exists and is unique, and M_−, M_+ are the only Maxwellians with flux J.
Write M = exp(α·φ₀), α = (α₀,α₁,−β), β = 1/(2T), α₁ = u/T. The Jacobian of (ρ,u,T) ↦ J is ρ²u(du²−(d+2)T); it does not vanish at u_±. So the matrices ∫ξφ₀⊗φ₀M_±dv are invertible. Let α_± be the parameters of M_±.
*Entropy.* H(M) := ∫ξM log M dv = α·J = j(log ρ−(d/2)log(2πT)−d/2) = jG(u)+const, G(u) = −((d+2)/2)log u−(d/2)log(a−u). G′(u) = (d+1)(u−m₀)/(u(a−u)). With u_± = m₀∓s₀, s₀ > 0,

  G(u_−)−G(u_+) = (d+1)∫₀^{s₀}s[1/((m₀+s)(a−m₀−s))−1/((m₀−s)(a−m₀+s))]ds > 0,

because (m₀−s)(a−m₀+s)−(m₀+s)(a−m₀−s) = 2s(2m₀−a) > 0. So α_−·J > α_+·J.
*A constant.* g₀ := b−a² = T_−(d−T_−/u_−²) > 0.

### 4.2 Reduction to ν = 1

Let f solve (1) with ν = 1 and have all properties in Theorem 1. By (a), (c) and continuity (ρ,u,T)(x) stays in a compact subset of (0,∞)×ℝ×(0,∞), so ν(ρ,u,T)(x) lies between two positive constants. Let y(x) be the inverse of the C¹ diffeomorphism y ↦ ∫₀^y ds/ν(ρ,u,T)(s) of ℝ. Then f(y(x),v) solves (1) with ν and has the properties (a)–(c) (except the smoothness, which is claimed only for ν = 1). So let ν = 1.

### 4.3 The regularised problem

Let 0 < σ ≤ 1, R ≥ 1, ω(ξ) = ξ+σ sgn ξ (ξ ≠ 0), φ(v) = (1,ω(ξ),|v|²), Ω = {v : 0 < |ξ| < R, |v′| < R}. A *solution of the problem (σ,R)* is a bounded continuous function α = (α₀,α₁,−β) : ℝ → ℝ³ such that for

  M(x,v) = e^{α(x)·φ(v)} (v ∈ Ω), M = 0 (v ∉ Ω), f(x,v) = ∫₀^∞e^{−s}M(x−ω(ξ)s,v)ds

we have for all x: (R1) ∫fφdv = ∫Mφdv, (R2) ∫ωfφdv = J = j(1,a,b).

Then ω∂_xf = M−f. For fixed (σ,R) f and M are bounded above and below on ℝ×Ω. H(x) = ∫ωf log f dv is C¹, and H′ = ∫(M−f)log f dv = −D, D = ∫(f−M)log(f/M)dv ≥ 0, since ∫(M−f)log M dv = 0 by (R1).

**Proposition A.** For every C_* there are R₀ and C, depending only on d, j, a, b, C_*, such that for σ ≤ 1, R ≥ R₀ every solution of the problem (σ,R) with |H| ≤ C_* on ℝ satisfies C^{−1} ≤ β(x) ≤ C, |α(x)| ≤ C, j/a ≤ ∫M(x,v)dv ≤ C for all x.

## 5. Proof of Proposition A

C, c > 0 denote constants that depend only on d, j, a, b, C_*; "R large" means R ≥ C. Let ρ(x) = ∫f = ∫M, and let E_f, E_M denote means with respect to f(x,·)/ρ, M(x,·)/ρ. By (R2) E_fω = j/ρ, E_fω² = ja/ρ.

**Step 1.** ρ ≥ j/a, since j² = (∫ωf)² ≤ ρ∫ω²f = ρja. So E_Mω = E_fω = j/ρ ≤ a.

**Step 2.** β(x) ≥ β₁ := (log 2)/(36a²) for all x, if R ≥ 6a.
*Proof.* Let β_* = inf β > −∞. For d ≥ 2 let m(β) be the mean of |v′|² with respect to e^{−β|v′|²}dv′ on {|v′| < R}; it is decreasing in β. For all y, ξ, ∫|v′|²M(y,ξ,v′)dv′ = m(β(y))∫M(y,ξ,v′)dv′ ≤ m(β_*)∫M(y,ξ,v′)dv′; hence ∫|v′|²f(x,v)dv ≤ m(β_*)ρ(x). Let β(x_n) → β_*, α(x_n) → α_*, ρ(x_n) → ρ_* ≥ j/a. By (R1) for |v|²: ∫ξ²M(x_n)dv = ∫ξ²f(x_n)dv+∫|v′|²f(x_n)dv−m(β(x_n))ρ(x_n) ≤ ja+[m(β_*)−m(β(x_n))]ρ(x_n), as ∫ξ²f ≤ ∫ω²f = ja. (For d = 1 simply ∫ξ²M = ∫ξ²f ≤ ja.) So for M_* = e^{α_*·φ}, E_{M_*}ξ² ≤ ja/ρ_* ≤ a². The ξ-density of M_* is proportional to e^{α₁ω(ξ)−β_*ξ²} on (−R,R); by reflection let α₁ ≥ 0. On [2a,6a] ω ≥ 2a+σ, and on [−2a,2a] ω ≤ 2a+σ. If β_* < β₁, the density on [2a,6a] is at least half of its supremum on [−2a,2a] (for β_* ≥ 0 because e^{−36a²β_*} ≥ ½; for β_* < 0 because ξ² is larger there). So P(|ξ| > 2a) ≥ ½P(|ξ| ≤ 2a), P(|ξ| > 2a) ≥ 1/3. But Chebyshev's inequality gives P(|ξ| > 2a) ≤ ¼. ∎

**Step 3.** Let c(x) = α₁(x)/(2β(x)). Then 0 < c(x) ≤ C, if R is large.
*Proof.* M(x,−ξ,v′) = e^{−2α₁ω(ξ)}M(x,ξ,v′), so E_Mω = E_M[|ω|tanh(α₁|ω|)]; as E_Mω = j/ρ > 0, α₁ > 0. Suppose c ≥ 2B, R ≥ 2B. For ξ > 0 the ξ-density of M is const·e^{−β(ξ−c)²}, increasing on (0,2B), and at −ξ it is smaller than at ξ. So P_M(|ξ| < B) ≤ 2P_M(B < ξ < 2B), P_M(|ξ| ≥ B) ≥ 1/3, and E_Mω ≥ (B/3)tanh(4β₁B²). For B = B(a,β₁) large this is > a, a contradiction. ∎

**Step 4 (Gaussian bounds).** Let S = α₀+βc². Since 2βcω−β|v|² = −β|v−ce₁|²+βc²±2βcσ,

(5.1) M(x,v) = e^{S±2βcσ}e^{−β|v−ce₁|²}, + for ξ > 0, − for ξ < 0 (v ∈ Ω).

Integrating over {c < ξ < c+β^{−1/2}, |v′| < β^{−1/2}} ⊂ Ω (R large) and over ℝ^d, C^{−1}ρβ^{d/2} ≤ e^{S+2βcσ} ≤ Cρβ^{d/2}. Let κ(x) = ρ(x)β(x)^{1/2} and M₁(x,ξ) = ∫M(x,ξ,v′)dv′. Then

(5.2) M ≤ Cρβ^{d/2}e^{−β|v−ce₁|²}·(1 for ξ > 0, e^{−4βcσ} for ξ < 0), M₁(x,ξ) ≤ Cκ(x)e^{−β(ξ−c)²}·(the same factor).

Let κ_* = sup κ < ∞ and 𝐋 = log(2+κ_*). For |v| ≥ C we have |v−ce₁| ≥ |v|/2 and M(x,v) ≤ Cκβ^{(d−1)/2}e^{−β|v|²/4} ≤ Cκ_*e^{−c₄|v|²}, c₄ = β₁/8; hence also f(x,v) ≤ Cκ_*e^{−c₄|v|²}.

**Step 5 (cold points produce entropy).** For all x

(5.3) β(x) ≤ C(𝐋^{1/2}D(x)+𝐋).

*Proof.* As log M = α·φ, (R2) gives ∫ωf log M dv = α·J = j(α₀+2βca−βb) = j[S−β((c−a)²+g₀)] ≤ j[log(Cρβ^{d/2})−g₀β]. With r = f/M, ℓ(r) = r log r−r+1 ≥ 0 and ∫ω(f−M)dv = 0 (R1),

(5.4) H(x) = ∫ωMℓ(r)dv+α·J ≤ ∫_{ξ>0}ωMℓ(r)dv+j log(Cρβ^{d/2})−jg₀β.

We have Mℓ(r) ≤ M(r−1)log r = (f−M)log(f/M). So the part |v| ≤ Ξ of the integral is ≤ (Ξ+1)D(x). For |v| > Ξ ≥ C, ωMℓ(r) ≤ 2|v|(f log⁺(f/M)+M), log⁺(f/M) ≤ C+𝐋+(−log M)⁺, and by (5.1) −log M ≤ −log(C^{−1}ρβ^{d/2})+β|v−ce₁|² ≤ C+Cβ(1+|v|²) for ξ > 0, as ρβ^{d/2} ≥ (j/a)β₁^{d/2}. By the bounds in Step 4 this part is ≤ C(1+κ_*)(𝐋+β)e^{−c₄Ξ²/2}. Choose Ξ = C𝐋^{1/2} with a large C; then it is ≤ ¼jg₀β+C. As H ≥ −C_* and log(ρβ^{d/2}) = log κ+((d−1)/2)log β ≤ 𝐋+¼g₀β+C, (5.4) gives ½jg₀β ≤ C𝐋^{1/2}D+j𝐋+C. ∎

Since ∫_ℝD dx ≤ 2C_*, for every measurable Y ⊂ ℝ

(5.5) ∫_Yβ dx ≤ C(𝐋^{1/2}+|Y|𝐋).

**Step 6 (a point where κ is almost maximal).** Fix x₀ with κ(x₀) ≥ ½κ_*; put ρ₀ = ρ(x₀), β₀, c₀, δ = β₀^{−1/2} ≤ C. So κ_* ≤ 2ρ₀/δ. In this step E_f, E_M refer to x₀.

(5.6) E_f|v−c₀e₁|² ≤ Cδ².

*Proof.* By (5.2) E_M|v−c₀e₁|² ≤ Cδ². By (R1) the means of |v|² and ω for f and M coincide, and ξ = ω−σ sgn ξ. So E_f|v−c₀e₁|²−E_M|v−c₀e₁|² = −2c₀(E_fξ−E_Mξ) = 2c₀σ(E_f sgn ξ−E_M sgn ξ) ≤ 4c₀σP_M(ξ < 0) ≤ 4c₀σ·Ce^{−4β₀c₀σ} ≤ C/β₀. ∎

(5.7) f₁(x₀,ξ) := ∫f(x₀,ξ,v′)dv′ ≤ Cκ_* ≤ Cρ₀/δ, and ρ₀ ≤ Cβ₀.

*Proof.* The first bound holds for M₁(y,ξ) for all y, so for the average f₁. A probability density on ℝ that is ≤ C/δ has a second moment ≥ cδ². So cδ² ≤ E_fξ² ≤ E_fω² = ja/ρ₀. ∎

For ξ ≠ 0 write f(x₀,v) = ∫e^{−s}M(x₀−ωs,v)ds as an integral over y = x₀−ωs. So f₁(x₀,ξ)dξ is the ξ-marginal of the measure 𝔪 on ℝ×(−R,R) with the density

  𝔪(y,ξ) = 𝗐_r(ξ)M₁(y,ξ) if (x₀−y)ξ > 0, and 0 otherwise; r = |x₀−y|, 𝗐_r(ξ) = |ω|^{−1}e^{−r/|ω|}.

Its total mass is ρ₀. Note ∫_{Y}𝗐_{|x₀−y|}(ξ)dy ≤ min(1,|Y|/|ω|) for one-sided sets Y.

**Lemma 4.** There are constants Λ, C and ζ ∈ (0,1) such that 𝔪{(y,ξ) : β(y) ≥ ζβ₀, |ξ−c₀| ≤ Λδ} ≥ ρ₀/2.

*Proof.* By (5.6) and Chebyshev's inequality we can fix Λ ≥ 1 with 𝔪{|ξ−c₀| > Λδ} ≤ ρ₀/4. Let W(y) = β(y)^{−1/2}, and let 𝓔 = {(y,ξ) : β(y) < ζβ₀, |ξ−c₀| ≤ Λδ}. We show 𝔪(𝓔) ≤ ρ₀/4 for small ζ. On 𝓔, W(y) > ζ^{−1/2}δ. Let ε₁, 1/s₁, 1/Z₁ be small. The following parts of 𝓔 have together a mass ≤ ρ₀/8, because 𝔪(y,ξ) ≤ Cρ₀δ^{−1}𝗐_r(ξ) and the ξ-interval has the length 2Λδ:
 – |ξ| < ε₁δ (mass ≤ Cε₁ρ₀);
 – r > s₁|ω(ξ)| (mass ≤ CΛe^{−s₁}ρ₀);
 – ξ < 0 and c(y) > Z₁W(y) (there M₁(y,ξ) ≤ Cκ_*e^{−β(y)c(y)²} ≤ Cρ₀δ^{−1}e^{−Z₁²}; mass ≤ CΛe^{−Z₁²}ρ₀).
Let 𝓔′ be the rest. Let 𝖫 ≥ 1 and let ζ^{−1/2} ≥ 𝖫(2+Λ+Z₁)·2, so W(y) ≥ 2𝖫(2+Λ+Z₁)δ on 𝓔. Fix (y,ξ) ∈ 𝓔′, and write c = c(y), W = W(y), β = β(y). We compare 𝔪(y,ξ) with 𝔪(y,ξ+τ) or 𝔪(y,ξ−τ), 0 < τ < 𝖫δ; the argument keeps its sign, and it stays in (−R,R) if R is large.
 (A) ξ > 0, ξ−c ≤ W. For ξ′ = ξ+τ, M₁(y,ξ′)/M₁(y,ξ) = exp(−β(τ²+2τ(ξ−c))) ≥ e^{−3}, and 𝗐_r(ξ′)/𝗐_r(ξ) ≥ ω/(ω+τ), since e^{−r/|ω|} increases with |ω|. So ∫₀^{𝖫δ}𝔪(y,ξ+τ)dτ ≥ e^{−3}ω log(1+𝖫δ/ω)𝔪(y,ξ) ≥ e^{−3}ε₁δ log(1+𝖫/ε₁)𝔪(y,ξ), because ω ≥ ε₁δ and t ↦ t log(1+1/t) is increasing.
 (B) ξ > 0, ξ−c > W. Then ξ > W ≥ 2𝖫δ ≥ 2τ. For ξ′ = ξ−τ, 0 < ξ′−c < ξ−c, so M₁(y,ξ′) ≥ M₁(y,ξ); ω′ = ω−τ ≥ ω/2 ≥ τ, and 𝗐_r(ξ′)/𝗐_r(ξ) ≥ exp(−rτ/(ωω′)) ≥ e^{−s₁}. So ∫₀^{𝖫δ}𝔪(y,ξ−τ)dτ ≥ e^{−s₁}𝖫δ𝔪(y,ξ).
 (C) ξ < 0, c ≤ Z₁W. As c₀ > 0, |ξ| ≤ Λδ. For ξ′ = ξ−τ, M₁(y,ξ′)/M₁(y,ξ) = exp(−β(τ²+2τ(|ξ|+c))) ≥ exp(−(𝖫δ/W)²−2(𝖫δ/W)(Λδ/W+Z₁)) ≥ e^{−3}, and the weights are as in (A).
So in all cases b_𝖫δ𝔪(y,ξ) ≤ ∫₀^{𝖫δ}[𝔪(y,ξ+τ)+𝔪(y,ξ−τ)]dτ (the second term only for ξ−τ of the same sign), where b_𝖫 = min(e^{−3}ε₁log(1+𝖫/ε₁),e^{−s₁}𝖫) → ∞ as 𝖫 → ∞. Integrate over ξ with (y,ξ) ∈ 𝓔′: the right side is ≤ 2·2Λδ∫𝔪(y,ξ′)dξ′. Integrate over y: 𝔪(𝓔′) ≤ (4Λ/b_𝖫)ρ₀ ≤ ρ₀/8 for a large 𝖫, which we fix; this fixes ζ. ∎

**Step 7 (conclusion).** Let Y₀ = {y : β(y) ≥ ζβ₀}. By Lemma 4, (5.2) and |ω| ≥ |ξ|,

  ρ₀/2 ≤ Cκ_*∫_{|ξ−c₀|≤Λδ}min(1,|Y₀|/|ω(ξ)|)dξ ≤ Cρ₀δ^{−1}∫_{|ξ|≤Λδ}min(1,|Y₀|/|ξ|)dξ,

so with |Y₀| = tδ, t ≤ Λ: 1 ≤ Ct(1+log(Λ/t)), i.e. |Y₀| ≥ cδ. Take Y ⊂ Y₀ with |Y| = cδ. By (5.5), cζβ₀δ ≤ ∫_Yβ ≤ C(𝐋^{1/2}+δ𝐋). Multiply by β₀^{1/2} = 1/δ: β₀ ≤ C(β₀^{1/2}𝐋^{1/2}+𝐋), so β₀ ≤ C𝐋. By (5.7) κ_* ≤ 2ρ₀β₀^{1/2} ≤ Cβ₀^{3/2} ≤ C(log(2+κ_*))^{3/2}. Hence κ_* ≤ C.
So for all x: β^{1/2} = κ/ρ ≤ Ca/j, ρ = κβ^{−1/2} ≤ Cβ₁^{−1/2}, 0 < c ≤ C, and S, α₀, α₁ are bounded by Step 4. This proves Proposition A. ∎

## 6. Solutions of the regularised problem

**Lemma 5 (Maxwellians of the problem (σ,R)).** There are σ₁, R₁ such that for σ ≤ σ₁, R ≥ R₁ the equation ∫_Ωωφe^{α·φ}dv = J has exactly two solutions α_±^{σ,R} ∈ ℝ³. There the matrix ∫_Ωωφ⊗φe^{α·φ}dv is invertible, and α_±^{σ,R} → α_± as (σ,R) → (0,∞).

*Proof.* Let α be a solution. The constant function α is a solution of the problem (σ,R) with f = M, so Steps 1–4 apply: ρ ≥ j/a, β ≥ β₁, 0 < c ≤ C. *Upper bound for β.* Let 𝐏 be the probability measure with density proportional to |ω|tanh(2βc|ω|)M. As M(−ξ,v′) = e^{−4βcω}M(ξ,v′), we have for even functions g: ∫ωgM = ∫|ω|tanh(2βc|ω|)gM. So the flux conditions give b = E_𝐏|v|² and a = E_𝐏[|ω|coth(2βc|ω|)] ≥ E_𝐏|ω| ≥ E_𝐏|ξ|. Hence g₀ = b−a² ≤ E_𝐏|v|²−(E_𝐏|ξ|)² ≤ E_𝐏|v′|²+E_𝐏(|ξ|−c)². Under 𝐏 the density of (t,v′), t = |ξ|, is up to a factor in [1,2] proportional to 𝗊(t)e^{−β(t−c)²−β|v′|²}, 𝗊(t) = (t+σ)tanh(2βc(t+σ)). 𝗊 is increasing, and 𝗊(t)/𝗊(t′) ≤ (t/t′)² for t > t′ > 0. With δ = β^{−1/2}, t′ = c+δ/2 we get 𝗊(t) ≤ 𝗊(t′)(1+2|t−c|/δ)² for all t, while ∫𝗊e^{−β(t−c)²}dt ≥ cδ𝗊(t′). So g₀ ≤ Cδ² = C/β, i.e. β ≤ C/g₀. Then ja/ρ = E_Mω² ≥ E_Mξ² ≥ c, so ρ ≤ C. So α lies in a compact set 𝒦 ⊂ {β > 0} that does not depend on (σ,R).
As (σ,R) → (0,∞), ∫_Ωωφe^{α·φ}dv → ∫ξφ₀e^{α·φ₀}dv in C¹ on a neighbourhood of 𝒦 (dominated convergence). The limit equation has in {β > 0} exactly the solutions α_±, with invertible derivatives (4.1). By the inverse function theorem there is exactly one solution near each of α_±, and by compactness no other one in 𝒦. ∎

Since α_−·J > α_+·J, we may also assume α_+^{σ,R}·J < H_m < α_−^{σ,R}·J, H_m := ½(α_−·J+α_+·J), and |α_±^{σ,R}·J| ≤ C_*. We may assume that J is in the interior of the cone generated by {φ(v) : v ∈ Ω}: the convex hull of the points (ω,|v|²) contains (a,b) in its interior, because b > a².

**Proposition 6.** For σ ≤ σ₁, R ≥ R₁ the problem (σ,R) has a solution with α_+^{σ,R}·J ≤ H(x) ≤ α_−^{σ,R}·J for all x, and H(0) = H_m.

*Proof.* Fix (σ,R). Let Ω̄ be the disjoint union of the two compact sets {0 ≤ ξ ≤ R, |v′| ≤ R} and {−R ≤ ξ ≤ 0, |v′| ≤ R}; φ and ω extend continuously to Ω̄ (ω(0±) = ±σ). For n ≥ 1 divide each half into finitely many Borel cells of diameter ≤ 1/n, choose a point v_k with ξ_k ≠ 0 in the interior of each cell, let w_k be its volume and μ_n = Σw_kδ_{v_k}. Then ∫gdμ_n → ∫_Ωg dv for g ∈ C(Ω̄), uniformly on compact subsets of C(Ω̄). For large n, J is a positive combination of all φ_k = φ(v_k).
*A compactness principle.* (∗) Let n → ∞, α_n ∈ ℝ³, and let F_n be measures on the grid of μ_n with ∫ωφdF_n = J and ∫φdF_n = ∫φe^{α_n·φ}dμ_n. Then (α_n) is bounded. Proof: otherwise α_n/|α_n| → θ, |θ| = 1, for a subsequence. The masses of F_n are ≤ ja/σ² since ω² ≥ σ². We may assume that F_n → F and e^{α_n·φ}μ_n → 𝖬 weakly on Ω̄. If θ·φ > 0 on some open set, the masses of e^{α_n·φ}μ_n tend to ∞, which is impossible. So θ·φ ≤ 0 on Ω̄, and 𝖬 is concentrated on {θ·φ = 0}, because the densities tend to 0 locally uniformly on {θ·φ < 0}. So ∫θ·φdF = ∫θ·φd𝖬 = 0, F is concentrated on {θ·φ = 0}, and θ·J = ∫ωθ·φdF = 0. But J is a positive combination of the φ(v), and θ·φ ≤ 0 is not identically 0; so θ·J < 0, a contradiction.
*Finite systems.* Consider the system of Section 2 with K = the grid, ω_k = ω(ξ_k), φ_k, w_k. Its rest points are the Maxwellians w_ke^{α·φ_k} with Σω_kw_ke^{α·φ_k}φ_k = J. By (∗) (with F_n = the Maxwellian) their parameters stay in a compact set; the left sides converge in C¹_loc(ℝ³) to ∫_Ωωφe^{α·φ}dv. So by Lemma 5 for large n there are exactly two of them, α_±^n → α_±^{σ,R}, and they are nondegenerate. h = α_±^n·J−j at these points, so h(M_−^n) > h(M_+^n) for large n. Theorem 3 (with weights) gives a solution F^n : ℝ → (0,∞)^K with F^n(∓∞) = M_∓^n. H^n = Σω_kF_k^nlog(F_k^n/w_k) = h(F^n)+j decreases from α_−^n·J to α_+^n·J; after a translation H^n(0) = H_m.
*Limit n → ∞.* By (∗) the parameters α^n(x) of M[F^n(x)] are bounded uniformly in n and x. As F_k^n/w_k is the bounded solution of ω_kg′ = e^{α^n·φ_k}−g, F_k^n(x)/w_k = ∫₀^∞e^{−s}e^{α^n(x−ω_ks)·φ_k}ds ≤ C. The derivative of ΣF_k^nφ_k is Σω_k^{−1}(M_k−F_k)φ_k, which is bounded by C/σ; the map ΣF_kφ_k ↦ α has the derivative (Σw_ke^{α·φ_k}φ_k⊗φ_k)^{−1}, which is bounded for bounded α and large n. So the functions α^n are uniformly Lipschitz. For a subsequence α^n → α locally uniformly; then F_k^n(x)/w_k−f(x,v_k) → 0 uniformly in k and locally uniformly in x, where f is defined by α as in 4.3. So (R1), (R2) hold, H^n(x) → H(x), and the claims follow. ∎

## 7. Proof of Theorem 1 for ν = 1

**The limit.** Let σ_n → 0, R_n → ∞ and let α^n, f^n, M^n be the solutions of Proposition 6. By Proposition A, |α^n(x)| ≤ C, C^{−1} ≤ β^n(x) ≤ C for all n, x. So M^n, f^n ≤ Ce^{−c|v|²}.
*Equicontinuity.* For fixed v, f^n(x,v) = ∫M^n(y,v)𝗄(x−y)dy, where 𝗄 is the exponential density of |ω|^{−1}e^{−r/|ω|} on a half-line, and ∫|𝗄(·+η)−𝗄| ≤ 2min(1,|η|/|ω|). So for W^n = ∫f^nφdv,

(7.1) |W^n(x+η)−W^n(x)| ≤ C∫e^{−cξ²}min(1,|η|/|ξ|)dξ ≤ C|η|log(1/|η|), |η| ≤ ½.

W^n = ∫φe^{α^n·φ}dv is the gradient at α^n of the convex function α ↦ ∫e^{α·φ}dv, whose Hessian ∫φ⊗φe^{α·φ}dv is ≥ c on a convex compact subset of {β > 0} that contains all values of the α^n. So |α^n(x)−α^n(y)| ≤ C|W^n(x)−W^n(y)|, and (7.1) holds for α^n too. So for a subsequence α^n → α locally uniformly. Let M(x,v) = e^{α(x)·φ₀(v)} on ℝ^d and

(7.2) f(x,v) = ∫₀^∞e^{−s}M(x−ξs,v)ds.

For ξ ≠ 0, f^n(x,v) → f(x,v). By dominated convergence ∫fφ₀dv = ∫Mφ₀dv, so M = M[f]; ∫ξfφ₀dv = J; H(x) = ∫ξf log f dv = lim H^n(x) (|f log f| ≤ C√f for f ≤ C). So H is non-increasing, H(0) = H_m, α_+·J ≤ H ≤ α_−·J.
By (7.2) f is continuous on ℝ×ℝ^d (also at ξ = 0, where f = M), for ξ ≠ 0 it is C¹ in x and ξ∂_xf = M[f]−f. f depends on v′ only through |v′|. As α(x) stays in a compact subset of {β > 0}, C^{−1}e^{−C|v|²} ≤ M, f ≤ Ce^{−c|v|²}. Hence H is C¹ and H′ = −D, D = ∫(f−M)log(f/M)dv.

**Behaviour at ±∞.** Let x_k → −∞. By (7.1) (which holds for α) α(x_k+·) → α̂ locally uniformly for a subsequence; let M̂, f̂ be given by α̂ and (7.2). Then f(x_k+x,v) → f̂(x,v), M̂ = M[f̂], f̂ has flux J, and Ĥ(x) = lim H(x_k+x) = H(−∞) is constant. So D̂ = 0, f̂ = M̂, ξ∂_xf̂ = 0, and M̂ is a Maxwellian with flux J that does not depend on x. By 4.1 M̂ ∈ {M_−,M_+}. As Ĥ = H(−∞) ≥ H_m > α_+·J = H(M_+), M̂ = M_−. So α(x) → α_− as x → −∞; in the same way α(x) → α_+ as x → +∞.
For |v| ≤ L, f(x,v)−M_−(v) = ∫e^{−s}[M(x−ξs,v)−M_−(v)]ds → 0 uniformly as x → −∞ (split at s = |x|/(2L)); for |v| > L both functions are ≤ Ce^{−2c|v|²} with a suitable c > 0. So sup_ve^{c|v|²}|f(x,v)−M_−(v)| → 0, and the same at +∞. This is (a) except for the smoothness. (b): H is non-increasing and H(−∞) = H(M_−) > H(M_+) = H(+∞).

**(c).** ρu = j, ∫ξ²f = ja. j² ≤ ρja gives ρ ≥ j/a = ρ_−u_−/a and 0 < u = j/ρ ≤ a. ∫(ξ−u)²f dv = ja−ρu² = ρu(a−u) ≤ ρa²/4. Let T* = sup T < ∞. By (7.2) ∫|v′|²f(x,v)dv = ∫₀^∞e^{−s}∫(d−1)T(x−ξs)M(x−ξs,v)dvds ≤ (d−1)T*ρ(x). So dT(x) ≤ a²/4+(d−1)T* for all x, dT* ≤ a²/4+(d−1)T*, T* ≤ a²/4.

**Smoothness.** Let W(x) = ∫φ₀f dv; α = 𝒢(W) with a real analytic 𝒢. By (7.1) W and α are in C^γ_b(ℝ) for every γ < 1.

**Lemma 7.** Let G(y,v) be continuous, C¹ in ξ, |G|+|∂_ξG| ≤ Ce^{−c|v|²}, |∂_ξG(y,v)−∂_ξG(y′,v)| ≤ C|y−y′|^γe^{−c|v|²}. Then U(x) = ∫∫₀^∞e^{−s}G(x−ξs,v)dsdv is C¹, U′ is bounded and in C^{γ′} for every γ′ < γ, and

(7.3) U′(x) = ∫₀^∞(e^{−s}/s)∫[∂_ξG(x−ξs,v)−∂_ξG(x,v)]dvds.

*Proof.* If G is also C¹ in y with ∂_yG = O(e^{−c|v|²}), then (d/dξ)[G(x−ξs,v)] = −s∂_yG(x−ξs,v)+(∂_ξG)(x−ξs,v). Integrate over v: ∫∂_yG(x−ξs,v)dv = s^{−1}∫(∂_ξG)(x−ξs,v)dv, and ∫∂_ξG(x,v)dv = 0; this gives (7.3). The integrand in (7.3) is ≤ Ce^{−s}s^{γ−1}. For general G mollify in y; the right sides of (7.3) converge uniformly. The Hölder estimate: |U′(x+η)−U′(x)| ≤ C∫(e^{−s}/s)min(s^γ,|η|^γ)ds. ∎

Apply this to the components of G = φ₀M: W ∈ C^{1,γ′}, so α ∈ C^{1,γ′}, for all γ′ < 1. If α ∈ C^{k,γ}_b for all γ < 1, k ≥ 1, then ∂_x^kW is given by the integral U with G = ∂_y^k(φ₀M), which is a polynomial in v and in the derivatives of α up to order k, times M; Lemma 7 gives W ∈ C^{k+1,γ′}, and so α ∈ C^{k+1,γ′}. So α ∈ C^∞ with bounded derivatives. Differentiating (7.2) under the integral sign (each derivative gives at most powers of s and v), f ∈ C^∞(ℝ×ℝ^d). With 4.2 **Theorem 1 is valid.** ∎

## 8. Tests on special cases

- *Theorem 2, the role of J.* If J is not a positive combination of the φ_k, P⁻ need not be a retract (for φ_k = 1, all ξ_k < 0 and J < 0, P is a simplex and P⁻ = ∂P). The proof uses the hypothesis exactly once, for the point f* = (g_k/ξ_k).
- *Strong shocks in Theorem 1 (c).* For T_− → 0, u_− → a, u_+ → a/(d+1) and T_+ → da²/(d+1)²; for d = 1 this is a²/4. So the bound T ≤ a²/4 cannot be improved for d = 1.
- *Weak shocks.* For u_−² ↓ ((d+2)/d)T_− both u_± → m₀, and the matrix ∫ξφ₀⊗φ₀M degenerates; the hypothesis on the Mach number enters only in 4.1: there are two different nondegenerate Maxwellians with the same flux, and the supersonic one has the larger H.
- *A trivial solution is excluded.* The normalisation H(0) = H_m, strictly between H(M_+) and H(M_−), excludes the constant solutions.
- *Theorem 4 for the four-velocity Broadwell model.* Let (ξ_i) = (−½,3/2,½,½), φ = (1,ξ,η) with (η_i) = (0,0,1,−1), and one collision (1,2) ↔ (3,4), Q = D·(1,1,−1,−1), D = f₃f₄−f₁f₂. A closed set A ≠ V contains at most one of the indices 1, 2 and at most one of 3, 4; so the last part of Theorem 4 applies. M_− = (0.01, 1, 0.1, 0.1) and M_+ = M_−+t₂(2,−2/3,2,2) = (0.6075, 0.8008, 0.6975, 0.6975), t₂ = 0.29875, have the same admissible flux (1.595, 2.3025, 0), and Σξ_if_ilog f_i is −0.207 and −0.367. Λ is a line, P is the segment −0.005 ≤ t ≤ 1.5, and P⁻ is its left endpoint, in agreement with Lemma 1. On P the system is t′ = (16/3)t(t₂−t). So the explicit solution (a hyperbolic tangent) goes from M_− to M_+, as Theorem 4 says; the density ratio is 2.3.
- *The bound near ξ = 0.* For fixed fluxes ρ can be arbitrarily large for general f ≥ 0 (put mass at ξ ≈ 0). Prop. A uses the equation and the entropy flux; it is not a consequence of the fluxes alone.

## 9. Numerical checks (evidence only; no proof depends on them)

`code_blind_A/profile_check.py`, outputs `profile_check.out` (d = 1) and `profile_check_d3.out` (d = 3). One process, low priority. The finite systems of Section 2 (weights, symmetric grid in ξ, radial grid in |v′|, exact discrete moments; 60 velocities for d = 1, 36×9 for d = 3) are solved by relaxation in time with inflow data M_−, M_+, for the Mach numbers 1.5 and 3. In all four cases

- the three fluxes are constant in x up to a relative error ≤ 6·10^{−4} (residual of the equation ≤ 10^{−5});
- H decreases in x (no increase between neighbouring points): d = 1: −3.687 → −3.790 and −7.370 → −9.453; d = 3: −8.405 → −8.535 and −17.196 → −20.785;
- ρa/j ≥ 1.03, and max T/(a²/4) is 0.9335, 0.9955 (d = 1) and 0.9805, 0.8473 (d = 3) for the Mach numbers 1.5, 3, in agreement with (c); for d = 1, Mach 3 the bound a²/4 is almost attained.

## 10. Literature (searched after the first version, 04:34–04:45 PT)

- *Boltzmann equation, weak shocks.* R. Caflisch, B. Nicolaenko, *Shock profile solutions of the Boltzmann equation*, Comm. Math. Phys. 86 (1982), 161–194; G. Métivier, K. Zumbrun, arXiv:0907.1525; A. Pogan, K. Zumbrun, arXiv:1612.05676; D. Albritton, J. Bedrossian, M. Novack, arXiv:2402.01581 (Landau equation); D. Wynter, arXiv:2411.00971 (non-cutoff). All these existence results are for small amplitude. K. Zumbrun, arXiv:1612.06489, calls the existence of large-amplitude Boltzmann shocks "perhaps the fundamental open problems in the theory"; A. Pogan, K. Zumbrun, arXiv:1607.03028, prove exponential decay of profiles of arbitrary amplitude under the assumption that they exist, are bounded and converge to their end states in H¹.
- *BGK models.* C. Cuesta, S. Hittmeir, C. Schmeiser, *Kinetic shock profiles for nonlinear hyperbolic conservation laws* (survey): "For systems of nonlinear conservation laws only results for small amplitude shock waves are available"; for example, Kinet. Relat. Models 3 (2010), 255–279, isentropic gas dynamics. Large amplitudes are treated for scalar conservation laws (first by F. Golse for the Perthame–Tadmor model). S. Ukai, Transport Theory Statist. Phys. 21 (1992): stationary BGK equation on a finite interval with large boundary data. Numerical BGK profiles have been known since H. Liepmann, R. Narasimha, M. Chahine, Phys. Fluids 5 (1962), 1313–1324; they are not existence proofs.
- *Discrete velocity models.* J. Broadwell, Phys. Fluids 7 (1964), 1243–1247, and N. Bernhoff, Int. J. Differ. Equ. 2016: explicit profiles of every amplitude for the Broadwell model. General models: C. Bose, R. Illner, S. Ukai, Transport Theory Statist. Phys. 27 (1998), and N. Bernhoff, A. Bobylev, Commun. Math. Sci. 5 (2007), 815–832, weak shocks. The Conley index was used by B. Kaźmierczak and K. Piechór (Math. Comput. Modelling 31 (2000) and part II, 2003) for phase boundaries in model kinetic equations with discrete velocities (only the abstracts were seen).

**Literature verdict.** Theorems 1–4 were not found in print. The known existence results for systems with several conservation laws are for small amplitude or for special models with explicit solutions. The search was short (web and arXiv) and cannot exclude an unnoticed source. No text from a public copy of the repository was seen.
