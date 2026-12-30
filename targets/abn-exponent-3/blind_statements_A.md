Curated by Paata Ivanisvili

# N131, third round, constructor A: statements for a blind check

Task: prove or refute each statement from the setting and the quoted facts alone. No proofs are given here. (κ* = π is not claimed.)

## 0. Setting

f^(ξ) = ∫f(x)e(−xξ)dx, e(t) = e^{2πit}. PW_Σ = {F ∈ L²(ℝ) : F^ = 0 a.e. off Σ}. For S, Σ of finite positive measure
 δ(S,Σ) = 1 − ‖P_SP_Σ‖² = min{∫_{ℝ∖S}|F|² : F ∈ PW_Σ, ‖F‖_2 = 1}.
δ(S,Σ) = δ(Σ,S) (up to a reflection), δ does not change under translations of S or Σ, it decreases if S or Σ grows, and δ(tS,Σ/t) = δ(S,Σ). For the constant C(S,Σ) of the sheet 1/C ≤ δ ≤ 2/C. So "exponent κ" means δ(S,Σ) ≥ C_ε^{-1}e^{−(κ+ε)|S||Σ|}. "Interval" = bounded interval of positive length. A sum of sets is the Minkowski sum.

Known facts that are used:
- (N) δ(S,Σ) ≥ c_0e^{−C_0|S||Σ|} with absolute constants c_0 ∈ (0,1), C_0 ≥ 1 (Nazarov 1993, Theorem 2.2).
- (TN) If p(x) = Σ_jp_j(x)e(μ_jx), μ_j real, p_j polynomials with n coefficients altogether, I is an interval, E ⊂ I measurable, |E| > 0, then sup_I|p| ≤ (C_1|I|/|E|)^{n−1}sup_E|p|, C_1 absolute (Nazarov 1993, Theorem 1.5; polynomials times exponentials are limits of exponential sums with n frequencies).
- (O) δ(S,I) ≥ c(ε)e^{−(π+ε)|S||I|} for every interval I and every S (sheet N131; Abreu–Speckbacher).
- (M2) δ(S,I_1∪I_2) ≥ c(ε)e^{−(π+ε)|S|(|I_1|+|I_2|)} for intervals with |I_1| = |I_2|, any distance, every S (Theorem M2 of round 2, audited).
- (R) For all m and ε there are Q, C: if Σ is contained in m intervals of length ≤ b and S has finite measure, there is a union S* of at most Q intervals with |S*| ≤ (1+ε)|S| and δ(S,Σ) ≥ C^{-1}e^{−εb|S|}δ(S*,Σ) (sheet N131, "Reduction to finitely many intervals").

## 1. Results

**Theorem 1.** For all integers q, M ≥ 1 and all ε ∈ (0,1] there are ρ ∈ (0,1) and C < ∞, depending only on q, M, ε, with the following property. Let S be a union of at most M intervals, Σ′ measurable with 0 < |Σ′| < ∞, and let R_1,…,R_q be intervals with |R_j| ≤ ρ|Σ′|. Put Σ = Σ′∪R_1∪…∪R_q, T = |S||Σ′| and S^♯ = S+[−(ε/M)|S|, 0]. Then S^♯ is a union of at most M intervals, |S^♯| ≤ (1+ε)|S|, and
  δ(S,Σ) ≥ C^{-1}e^{−εT} δ(S^♯, Σ′+[0,ε|Σ′|]).
All positions are arbitrary: S, Σ′ and the R_j may have gaps of any size.

**Corollary 2.** For every q and ε ∈ (0,1] there are ρ > 0, C < ∞: if Σ ⊂ I∪R_1∪…∪R_q with intervals I, R_j and |R_j| ≤ ρ|I|, then for EVERY measurable S of finite measure
  C(S,Σ) ≤ Ce^{(π+ε)|S||I|}.

**Corollary 3.** The same with I replaced by I_1∪I_2, |I_1| = |I_2|, at any distance, and |R_j| ≤ ρ|I_1|:
  C(S,Σ) ≤ Ce^{(π+ε)|S|(|I_1|+|I_2|)}.
Since δ(S,Σ) = δ(Σ,−S), the roles of S and Σ can be exchanged in both corollaries.

**Theorem 4 (weights that increase with the distance).** Let S be a finite union of intervals, J an interval with |J| = |S|, and ϱ : ℝ → [0,∞] nondecreasing on (0,∞) and nonincreasing on (−∞,0). If |g^(0)|² ≤ K∫|g^|²ϱ for all g ∈ L²(J), then |f^(0)|² ≤ K∫|f^|²ϱ for all f ∈ L²(S). (ϱ = 1 off an interval I ∋ 0, ϱ = 0 on I: this is the one-interval theorem, pointwise.)

**Theorem 5 (optimal shapes exist).** For finite unions of intervals S, Σ let κ(S,Σ) = limsup_{t→∞}t^{-1}log(1/δ(S,tΣ)), and let κ_{M,N} be the supremum of κ(S,Σ) over all S, Σ with |S| = |Σ| = 1 and at most M, resp. N components. Then
(i) the supremum κ_{M,N} is attained;
(ii) for every ε > 0 there is C = C(M,N,ε) with δ(S,Σ) ≥ C^{-1}e^{−(κ_{M,N}+ε)|S||Σ|} for all S, Σ with at most M, N components;
(iii) if κ_{M,N} = π for all M (N fixed), then C(S,Σ) ≤ C(N,ε)e^{(π+ε)|S||Σ|} for every measurable S and all Σ with at most N components.
So for bounded numbers of components the question is semiclassical: fixed shapes, t → ∞; uniformity is automatic, and it is enough to study an optimal pair.


**Proposition 6.** For a finite union S of intervals let u_S be the positive harmonic function in ℂ∖(ℝ∖S) that vanishes on ℝ∖S and satisfies u_S(z) = |Im z|+O(1). Let S, Σ be finite unions of intervals and suppose that S or Σ is an interval. Then for every ε > 0 there is C = C(S,Σ,ε) with
  |F(x)|² ≤ C exp(2πt|Σ|u_S(x)+εt)∫_{ℝ∖S}|F|² for all t ≥ 1, F ∈ PW_{tΣ}, x ∈ S.
Moreover max u_S ≤ |S|/2.
(Open, not claimed: the same without the assumption that S or Σ is an interval. With Theorem 5 it would give the exponent π for all sets Σ with boundedly many components and all measurable S.)
