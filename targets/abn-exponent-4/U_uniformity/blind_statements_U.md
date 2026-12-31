Curated by Paata Ivanisvili

# N131, uniformity (Constructor B): setting and claims only

f^(ξ) = ∫f(x)e(−xξ)dx, e(t) = e^{2πit}, PW_Σ = {F ∈ L²(ℝ) : F^ = 0 off Σ}, δ(S,Σ) = min{∫_{ℝ∖S}|F|² : F ∈ PW_Σ, ‖F‖ = 1} for measurable S, Σ of finite positive measure, T = |S||Σ|. For the constant C(S,Σ) of the sheet 1/C ≤ δ ≤ 2/C. δ(S,Σ) = δ(Σ,−S), δ(tS,Σ/t) = δ(S,Σ). 𝕋 = ℝ/ℤ.
You may use: (N) δ ≥ c_0e^{−C_0T} (Nazarov). (TN) sup_I|p| ≤ (C_1|I|/|E|)^{n−1}sup_E|p| for p = Σp_j(x)e(μ_jx), μ_j real, n = number of all coefficients, E ⊂ I measurable (Nazarov). (NT) ∫_{𝕋∖E}|p|² ≥ e^{−C_N|E|n}∫_𝕋|p|² for trigonometric polynomials with n terms, |E| ≤ 2/3.
(Z) a function ΣP_j(z)e^{ω_jz} ≢ 0 with N′ = Σ(deg P_j+1), |ω_j| ≤ Ω has at most 3(N′−1)+4rΩ zeros in a disc of radius r. Nazarov's random periodization (proof of the theorem for two general sets, paper abn-constant, Section 6).

Notation: E(S,Σ) = log(1/δ(S,Σ)); E = 0 if one of the sets is a null set.

Please treat the claims in this order.

**Claim R.** Disjoint bounded intervals L_1..L_p, J_1..J_q with mutual distances ≥ h > 0, |L_i| ≤ b, |J_i| ≤ b′ ≤ b, m = p+q; Σ^♯ a union of N bounded intervals, W = |Σ^♯|. For f ∈ L²(∪L_i∪∪J_i): ∫_{∪J_i}|f|² ≤ e^D∫_{ℝ∖Σ^♯}|f^|², D = πb′(1+2b/h)(W+A_0N log(m+1)/h)+A_0log(2+m+N+(b+h)W+b/h), A_0 absolute.

**Claim U7.** For every ε ∈ (0,1] there are R, C such that for all measurable S, Σ of finite positive measure and every ℓ > 0: E(S,Σ) ≤ (1+ε)·max{E(S∩W, Σ+[0,(E(S,Σ)+1)/ℓ]) : W an interval, |W| = Rℓ}+C, and the same with the roles of S and Σ exchanged. (E = 0 if one of the sets is a null set.)

**Claim U10.** For every ε ∈ (0,1] there is C(ε) such that: if S, |S| < ∞, lies in a union of any number of intervals of length ≤ b with mutual distances ≥ τb, Σ is a union of N intervals, and τ ≥ C(ε)N, then C(S,Σ) ≤ C(ε)e^{(π+ε)b|Σ|}. The condition cannot be replaced by τ ≥ cN/log(2+N) with a small constant c. [You may use Claim U7 and the theorem for one interval: C(S,I) ≤ C(ε)e^{(π+ε)|S||I|} for intervals I and all S, also with S, I exchanged.]

**Claim U12.** S ⊂ union of intervals (any number) of lengths ≤ b with distances ≥ τb, Σ measurable, |Σ| < ∞: E ≤ C(τ)[b·max_U|(Σ∩U)+[0,a]|+log(2+E)], a = C(τ)log(2+E)/b, U = intervals of length C(τ)(E+1)/b. In particular E ≤ C(τ)(b|Σ|+N log(2+N+b|Σ|)) if Σ is a union of N intervals. And: if for one X ≥ X_0(τ) all intervals U of length C(τ)X/b satisfy |(Σ∩U)+[0,C(τ)log X/b]| ≤ θ(τ)|U|, then E ≤ X.

**Claim U9.** There are absolute constants R, C_0, C such that for all measurable S, Σ of finite positive measure, r > 0, s ≥ 1 and G = |S+[0,s/r]|·max{|Σ∩U| : |U| = Rr}: if s ≥ 2C_0G+C, then E(S,Σ) ≤ 2C_0G+C.

**Claim U13 (example; assumes the finite case).** S = S_1∪S″, Σ = Σ_1∪Σ″; S_1 in K intervals of length ≤ K|S|, S″ in any number of intervals of length ≤ c|S| with distances ≥ |S|/K from each other and from S_1; the same for Σ. If c ≤ c(ε,K), then C(S,Σ) ≤ C(ε,K)e^{(π+ε)|S||Σ|}. No smallness of |S″|, |Σ″|.
**Claim U14.** ℳ(Q): sets S = ∪𝒞_0 with nested families 𝒞_0,…,𝒞_n of disjoint intervals (n arbitrary), numbers b_0 ≤ … ≤ b_n, h_k ≥ b_k/Q: intervals of 𝒞_0 have lengths in [b_0/Q,b_0], those of 𝒞_k lengths ≤ b_k and mutual distances ≥ h_k (k < n), every interval of 𝒞_{k+1} contains exactly ν_{k+1} ≥ b_{k+1}/(Qh_k) intervals of 𝒞_k, 𝒞_n is one interval. For S, Σ ∈ ℳ(Q): E(S,Σ) ≤ ε|S||Σ|+C(ε,Q), unless the product of the numbers of components is ≤ C(ε,Q) (unconditional). Hence C(S,Σ) ≤ C(ε,Q)e^{(π+ε)|S||Σ|} on ℳ(Q)×ℳ(Q), given the finite case. The number of levels does not occur.

**Claim U1.** For every ε ∈ (0,1] there is C such that for all S, Σ with T ≥ 1 and every ℓ > 0 there is S′ ⊂ S, contained in at most C|Σ+[0,T/ℓ]|/|Σ| intervals of length ℓ, with δ(S,Σ) ≥ C^{−1}e^{−εT}δ(S′,Σ).

**Claim U2.** For ε ∈ (0,1] there are c > 0, C: if T ≥ C and Σ lies in N ≤ cT intervals of length ≤ B|Σ|, B ≥ 1, there is a union S* of at most CBTe^{CN} intervals with |S*| ≤ (1+ε)|S| and δ(S,Σ) ≥ C^{−1}e^{−εT}δ(S*,Σ).

**Claim U3 (a refutation).** There is no function ω with ω(θ) → 0 for θ → 0 such that for S = [0,1] and all finite unions Σ_1, Σ′ of intervals, θ = |Σ′|/|Σ_1|: log(1/δ(S,t(Σ_1∪Σ′))) ≤ log(1/δ(S,tΣ_1))+ω(θ)·t|Σ_1∪Σ′|+C(Σ_1,Σ′) for all t ≥ 1. (You may use the theorem on combs: S in q intervals of length ≤ b with gaps ≥ h ≥ τb gives log(1/δ) ≤ (1+η)·2(b+h)log cot(πh/(4(b+h)))·|Σ|+C(q,η,τ).)

**Claim U4.** Assume (FC): for all M, N, ε there is c(M,N,ε) > 0 with δ(S,Σ) ≥ c(M,N,ε)e^{−(π+ε)|S||Σ|} for all unions S, Σ of at most M, resp. N intervals. Then for all ε ∈ (0,1], K ≥ 1 there are θ > 0, C such that C(S,Σ) ≤ Ce^{(π+ε)|S||Σ|} for every measurable S of finite measure and every Σ = Σ_1∪Σ′ with Σ_1 contained in K intervals of length ≤ K|Σ| and Σ′ an arbitrary measurable set with |Σ′| ≤ θ|Σ|.

**Claim U8.** Assume (FC). For ε, K there are R = R(ε), C such that: if for some ℓ > 0 the set Σ^+ = Σ+[0,T/ℓ] lies in K intervals of length ≤ K|Σ^+|, then E(S,Σ) ≤ (π+ε)·max{|S∩W| : |W| = Rℓ}·|Σ^+|+εT+C. (You may use Claim U4 with Σ′ = ∅.)
In particular the exponent is π, uniformly in J, for S = J intervals of length |S|/J with gaps ≥ |S| and Σ = J intervals of length |Σ|/J with gaps ≤ |Σ|.
