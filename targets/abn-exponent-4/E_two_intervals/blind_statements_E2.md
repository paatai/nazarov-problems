Curated by Paata Ivanisvili

# N131: statements for a blind reconstruction, level 1, file E2

Only statements. Order: Theorem 15 with Corollary 16, Theorem 17, Theorem 12, then Proposition 13(b) and Corollary 14 (Corollary 14 may use the Main Theorem below as a black box).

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

*Theorem 15 (many_intervals.md).* Let Σ have N ≥ 2 components of lengths σ_1 ≥ … ≥ σ_N > 0 = σ_{N+1} (numbered by length), s̄ = (σ_1+σ_2)/2, g_m = the smallest distance between two of the m longest components. Then for every finite union S 2A(S,Σ) ≤ |S|·Σ_{m=2}^N(σ_m−σ_{m+1})(g_m+s̄)/(g_m+σ_{m+1})+2(σ_1−σ_2)m(S). *Corollary 16.* For all N, ε there is C(N,ε) with C(S,Σ) ≤ C(N,ε)e^{(π+ε)|S||Σ|} for every measurable S of finite measure and every Σ with at most N components and Σ_{m=2}^N(σ_m−σ_{m+1})(s̄−σ_{m+1})/(g_m+σ_{m+1}) ≤ σ_2+…+σ_N; for instance if g_m ≥ s̄/(m−1) for m = 2,…,N. *Theorem 17.* For a finite union K let A*(K) = sup A(S,K) over all finite unions S with |S| = 1, and A*_+(K) = lim_{h→0}A*(K+[−h,h]). If Σ = K_1∪…∪K_P, P ≥ 2, the hulls of the K_i are disjoint with mutual distances ≥ g > 0, and s̄ is the mean of the two longest hulls, then A*_+(Σ) ≤ (1+s̄/g)max_iA*_+(K_i).

*Theorem 12.* There is an absolute constant κ_1 > 0 such that A(S,Σ) ≤ |S||Σ|/2 for all finite unions of intervals S and all finite unions of intervals Σ with |hull Σ| ≤ (1+κ_1)|Σ|; the numbers of components are arbitrary, and the roles of S and Σ can be exchanged. Consequently, for every ε > 0 there is C(ε) with C(S,Σ) ≤ C(ε)e^{(π+ε)|S||Σ|} for every measurable S of finite measure and every measurable Σ with |hull Σ| ≤ (1+κ_1/2)|Σ|. *Corollary 14.* For every q_0 ∈ (0,½] there is κ > 0, and for every ε > 0 there is C(ε,q_0), such that C(S,Σ) ≤ C(ε,q_0)e^{(π+ε)|S||Σ|} for every measurable S and every measurable Σ contained in two intervals J_1, J_2 (at any distance) with |J_1|+|J_2| ≤ (1+κ)|Σ| and q_0(|J_1|+|J_2|) ≤ |J_2| ≤ |J_1|. *Proposition 13(b).* If A(S,Σ) ≤ |S||Σ|/2 for all pairs of finite unions, then for every K there is C(ε,K) such that the same estimate holds for every measurable S and every measurable Σ that is contained in K intervals of length ≤ K|Σ|.

## 2. May be used

**Facts from earlier rounds that may be used.** (N) δ(S,Σ) ≥ c_0e^{−C_0|S||Σ|} with absolute constants. The theorem for one interval with its pointwise form A_x(S,Σ) ≤ |Σ|u_S(x) for an interval Σ. m(S) ≤ |S|/2. Exact transplantation (Theorem 4 of round 3): if |J| = |S|, J an interval, and the weight ϱ is monotone on both sides of 0, then the best constant K in |f^(0)|² ≤ K∫|f^|²ϱ for L²(S) is at most that for L²(J). Theorem 5 of round 3: for bounded numbers of components it is enough to consider fixed shapes, uniformity of the constants is automatic; and if the exponent is π for all finite unions S and all Σ with at most N components, then it is π, with a uniform constant, for every measurable S and these Σ.

Only for Corollary 14: **Main Theorem (two intervals against every set).** Let Σ consist of two intervals. Then A(S,Σ) ≤ |S||Σ|/2 for every finite union S. Consequently: *for every ε > 0 there is C(ε) such that*
  C(S,Σ) ≤ C(ε)e^{(π+ε)|S||Σ|}
*for every measurable set S of finite measure and every set Σ with at most two components* (and with the roles of S and Σ exchanged).
