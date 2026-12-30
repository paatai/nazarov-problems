Curated by Paata Ivanisvili

# N131: statements for a blind reconstruction, level 1, file O1 (bounds that do not depend on the partner; reduction to one set)

Only statements. Order: S1, S2, S3.

## 0. Setting

f^(ξ) = ∫f(x)e(−xξ)dx, e(t) = e^{2πit}. PW_Σ = {F ∈ L²(ℝ) : F^ = 0 a.e. off Σ}. δ(S,Σ) = min{∫_{ℝ∖S}|F|² : F ∈ PW_Σ, ‖F‖_2 = 1}; for the constant C(S,Σ) of the sheet 1/C ≤ δ ≤ 2/C. S and Σ are finite unions of disjoint bounded closed intervals (their components) unless it is said that S is measurable; t ≥ 1 is a large parameter;
  A(S,Σ) = limsup_{t→∞} (1/(2πt)) log(1/δ(S,tΣ)).
So C(S,tΣ) = e^{2πA(S,Σ)t+o(t)} at most, and "exponent π" means A(S,Σ) ≤ |S||Σ|/2. We have A(S,Σ) = A(Σ,S); A does not change under translations, it increases with S and with Σ, and A(λS,Σ) = A(S,λΣ) = λA(S,Σ).

*The Martin function.* For a finite union G of bounded intervals (interior) let D_G = ℂ∖(ℝ∖G), and let u_G > 0 be the harmonic function in D_G with u_G = 0 on ℝ∖G and u_G(z) = |Im z|+O(1). m(G) = max u_G. For φ continuous and bounded on ℝ∖G, E_zφ(X_τ) denotes the bounded harmonic function in D_G with boundary values φ (X_τ = the exit point of the Cauchy process from G when z ∈ G). Facts:
- (F1) m(G) ≤ |G|/2 (round 3, Section 8), with equality for intervals; u_G ≤ u_{G′} if G ⊂ G′.
- (F2) If G ⊂ G′, then u_{G′} = u_G+E_z u_{G′}(X_τ) in D_G (the difference is bounded and harmonic).
- (F3) If v is subharmonic in ℂ, v ≤ C+πσ|Im z|, and v ≤ φ on ℝ∖G, then v ≤ E_zφ(X_τ)+πσu_G (Phragmén–Lindelöf).
- (F4) For G_r = G+[−r,r]: u_{G_r} → u_G uniformly as r → 0.
For Σ with components Σ_1,…,Σ_N the numbers n_j = max_{Σ_j}u_Σ are the *heights* of Σ.

*Pointwise exponents.* For x ∈ S we write A_x(S,Σ) ≤ B if for every ε > 0 there is C with
  |F(x)|² ≤ Ce^{2πt(B+ε)}∫_{ℝ∖S}|F|²  for all t ≥ 1, F ∈ PW_{tΣ}.
In all statements below C can be chosen independent of x ∈ S if B = B(x) is continuous; then A(S,Σ) ≤ max_S B(x). For an interval Σ, A_x ≤ |Σ|u_S(x) (round 3, Proposition 6(a)).

## 1. Claims

Setting: S, Σ, T, T′ finite unions of disjoint bounded closed intervals; PW_{tΣ} = {F ∈ L²(ℝ) : F^ = 0 off tΣ}; δ(S,Σ) = min{∫_{ℝ∖S}|F|² : F ∈ PW_Σ, ‖F‖_2 = 1}; A(S,Σ) = limsup_{t→∞}(1/2πt)log(1/δ(S,tΣ)). u_S = Martin function: harmonic in ℂ∖(ℝ∖S), 0 on ℝ∖S, |Im z|+O(1) at ∞; m(S) = max u_S ≤ |S|/2; d(T) = 1−2m(T) for |T| = 1. A_x(S,Σ) ≤ B means: for every ε there is C with |F(x)|² ≤ Ce^{2πt(B+ε)}∫_{ℝ∖S}|F|² for all t ≥ 1, F ∈ PW_{tΣ}. E_x φ(X_τ) = bounded harmonic extension of φ into ℂ∖(ℝ∖G) (exit from G).

**S1 (Lemma 24).** For Δ, q ≥ 0, γ > 0, H = Δ+2q, c ∈ (Δ,H+2γ], Λ ≥ max{4/c,(4/π)(c²−Δ²)^{−1/2}} let Ψ_∞ = (2/π)arccos(Δ/c)−Λq, Ψ_Z = sup_{p≥0}[(2/π)arccos(max{−1,min{1,(H+2γ−2p)/c}})−Λp]^+, 𝓡(Δ,q,γ) = min{1+H/(2γ), inf(1−Ψ_Z)/(Ψ_∞−Ψ_Z)} (inf over (c,Λ) with Ψ_∞ > Ψ_Z). Let X, Y be holomorphic in the upper half-plane with nonnegative real parts, X(iy) = H+O(y^{−2}), Y(iy) = q+O(y^{−2}); let S, Z ⊂ ℝ be disjoint sets of finite measure with (boundary values, a.e.): X−2Y real on ℝ∖S; Re X ≥ H+2γ on Z; Re X ≥ H, Re Y ≥ q off S∪Z. Then |S∪Z| ≤ 𝓡(Δ,q,γ)|S|.

**S2 (Theorem 19).** Let Σ have N ≥ 2 components of lengths σ_1 ≥ … ≥ σ_N, Δ = σ_1−σ_2, g(τ) = smallest distance of two components of length > τ, B_j = ½∫_0^{σ_j}𝓡(Δ,σ_2−τ,g(τ)+τ)dτ (j ≥ 2). For every finite union S with |S| = 1: A_η(Σ,S) ≤ B_j for η in the j-th longest component, and A(S,Σ) ≤ B_2+(σ_1−σ_2)m(S).

**S3 (Theorem 21).** Universal bounds: β_i ≥ A_y(T,T′) for y in the component K_i of T and all T′ with |T′| = 1. Admissible pairs of T: (κ,β) with A_x(T′,T) ≤ κu_{T′}(x)+β for all T′. e(T) = inf{κ−1+2β : κ ≥ 1}, h(T) = inf{1−(1−2β)/κ}, over a finite set of admissible pairs containing (|hull T|,0). T is good if A(T,T′) ≤ ½ for all T′ (|T| = |T′| = 1). (a) If every T that is not an interval satisfies (F): there are a hull B of consecutive components and universal bounds β_i ≤ ½ with max_B(u_B+E_xβ̃) ≤ ½ (β̃ = the majorant of the function β_i on K_i that is monotone away from B; exit from B), or (H): d(T) ≥ e(T), or (N): max_B(u_B+E_xℓ̃) ≤ ½, sup ℓ ≤ ½ for ℓ = min{u_T+½e(T),β_i} on K_i, then A(S,Σ) ≤ |S||Σ|/2 for all pairs. (b) The same if every T is good or satisfies d(T) ≥ h(T).

## 2. May be used

**Facts from earlier rounds that may be used.** (N) δ(S,Σ) ≥ c_0e^{−C_0|S||Σ|} with absolute constants. The theorem for one interval with its pointwise form A_x(S,Σ) ≤ |Σ|u_S(x) for an interval Σ. m(S) ≤ |S|/2. Exact transplantation (Theorem 4 of round 3): if |J| = |S|, J an interval, and the weight ϱ is monotone on both sides of 0, then the best constant K in |f^(0)|² ≤ K∫|f^|²ϱ for L²(S) is at most that for L²(J). Theorem 5 of round 3: for bounded numbers of components it is enough to consider fixed shapes, uniformity of the constants is automatic; and if the exponent is π for all finite unions S and all Σ with at most N components, then it is π, with a uniform constant, for every measurable S and these Σ.

Also as black boxes (they are checked by other readers): *Theorem 15.* Let Σ have N ≥ 2 components of lengths σ_1 ≥ … ≥ σ_N > 0 = σ_{N+1}, s̄ = (σ_1+σ_2)/2, g_m = the smallest distance between two of the m longest components. Then for every finite union S 2A(S,Σ) ≤ |S|·Σ_{m=2}^N(σ_m−σ_{m+1})(g_m+s̄)/(g_m+σ_{m+1})+2(σ_1−σ_2)m(S). *Main Theorem.* A(S,Σ) ≤ |S||Σ|/2 if one of the two sets has at most two components. Standard theorems of analysis (name them).
