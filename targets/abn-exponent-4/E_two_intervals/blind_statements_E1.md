Curated by Paata Ivanisvili

# N131: statements for a blind reconstruction, level 1, file E1

Only statements. Prove them in the order Theorem 1, Main Theorem. A computer may be used for explicit inequalities (interval or ball arithmetic).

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

**Main Theorem (two intervals against every set).** Let Σ consist of two intervals. Then A(S,Σ) ≤ |S||Σ|/2 for every finite union S. Consequently: *for every ε > 0 there is C(ε) such that*
  C(S,Σ) ≤ C(ε)e^{(π+ε)|S||Σ|}
*for every measurable set S of finite measure and every set Σ with at most two components* (and with the roles of S and Σ exchanged).

**Theorem 1 (gaps comparable to the lengths).** Let Σ have N ≥ 2 components, let s ≥ s_2 be the lengths of its two longest components (with multiplicity), s̄ = (s+s_2)/2, and let every gap of Σ be at least g > 0. Then for every finite union S
 (1.1) A(S,Σ) ≤ ½s_2(1+s̄/g)|S|+(s−s_2)m(S) ≤ (|S|/2)·(s+s_2s̄/g),
 (1.2) A(S,Σ) ≤ (1/π)(s̄+g)|S|·log cot(πg/(4(s̄+g)))+½(s−s_2)m(S).
The bounds do not depend on N. *Uniform form of (1.1):* for all N, Γ, ε > 0 there is C = C(N,Γ,ε) such that, if g ≥ Γs, then for EVERY measurable S of finite measure C(S,Σ) ≤ C exp((1+ε)π|S|(s+s_2s̄/g)).

**Corollary 1.** For all N, ε there is C(N,ε): if Σ has N components and every gap of Σ is at least the mean of the two longest components, then C(S,Σ) ≤ C(N,ε)e^{(π+ε)|S||Σ|} for every measurable S. More generally it is enough that every gap is at least s_2s̄/(|Σ|−s); for N equal intervals this is s/(N−1), and by (1.2) it is enough that c = g/(s+g) satisfies log cot(πc/4) ≤ (πN/2)(1−c).

**Facts from earlier rounds that may be used.** (N) δ(S,Σ) ≥ c_0e^{−C_0|S||Σ|} with absolute constants. The theorem for one interval with its pointwise form A_x(S,Σ) ≤ |Σ|u_S(x) for an interval Σ. m(S) ≤ |S|/2. Exact transplantation (Theorem 4 of round 3): if |J| = |S|, J an interval, and the weight ϱ is monotone on both sides of 0, then the best constant K in |f^(0)|² ≤ K∫|f^|²ϱ for L²(S) is at most that for L²(J). Theorem 5 of round 3: for bounded numbers of components it is enough to consider fixed shapes, uniformity of the constants is automatic; and if the exponent is π for all finite unions S and all Σ with at most N components, then it is π, with a uniform constant, for every measurable S and these Σ.
