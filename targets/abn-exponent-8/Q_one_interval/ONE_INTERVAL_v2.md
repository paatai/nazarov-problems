Curated by Paata Ivanisvili

# N131: one interval against an arbitrary set: a short proof of 1-lambda_0 >= e^{-pi|S||T|}, and a form with a weight

**Status.** Final text, 31 December 2026: Sections 1 and 2 of `exact_flow_C.md` (line C, md5 3b66e10e1cc6be76f21d4f86735e2a36) with the fixes 1 to 3 of the hostile audit (reports/exactflow_audit_hostile.md), marked [FIX n], and with a second proof (Section 3; idea: line T; written out by the auditor). Blind reconstruction at level 1: reports/exactflow_blind_reconstruction.md. Nothing here uses limits t → ∞.
**Credit.** The sharp theorem for one interval is Theorem 1.1 of L. D. Abreu and M. Speckbacher, *Optimal concentration in the Paley–Wiener space*, arXiv:2607.19192 (July 2026), the conjecture of Donoho and Stark (1989): if S is an interval, |T| < ∞ and I is an interval with |I| = |T|, then ‖P_SQ_T‖ ≤ ‖P_SQ_I‖. So the exponent π for these pairs is known (without their theorem it follows from the sharp Remez inequality of S. Tikhonov and P. Yuditskii, Constr. Approx. 52 (2020), see the paper `abn-constant`, which also has 1−λ_0 ≥ 1/(1+e^{π|S||T|}) for two intervals), and with their theorem the inequality 1−λ_0(S,T) ≥ e^{−π|S||T|} is reduced to two intervals. The text below is only another short proof of this inequality; it does not use their theorem. It also gives a form with a weight (Theorem 2).
*Not included:* the Sections 3 to 6 of the working text. They contain a conjecture for sets with gaps, with numerical evidence; it is not proved.

Notation: T = (α_1,β_1)∪…∪(α_N,β_N), |T| = 2τ; F ∈ PW_T; F̂(ω) = ∫F(y)e^{−2πiωy}dy; D = (1/2πi)d/dy, m(D) = the multiplier m(ω). q(z) = Π_j(z−β_j)/(z−α_j) (negative on T, positive on ℝ∖T). ψ = τ(1+q)/(1−q) is the Boole function of T: ψ(z) = z+const−Σ_ic_i/(z−p_i), c_i > 0, p_i in the gaps of T, T = ψ^{−1}(−τ,τ).
**The multiplier.** h = (ψ²−τ²)^{1/2} = ψ(1−τ²/ψ²)^{1/2}: analytic in ℂ_+, Im h > 0, h(z) = z+const+O(1/z). Boundary values: h = iu on T,
 **u(ω) = (τ²−ψ(ω)²)^{1/2} = |T||q|^{1/2}/(1+|q|), 0 < u ≤ ½|T| on T**, h is real on ℝ∖T with poles −c_i/(ω−p_i); so Im h^+ = u·1_T+πΣc_iδ_{p_i} ≥ 0 as a measure. M := u(D) on PW_T: 0 ≤ M ≤ ½|T|.

## 1. The identity
**Lemma 1.** Let b ∈ ℝ, F ∈ PW_T, f = F·1_{(b,∞)}. Then
 (1.2) |F(b)|²/(4π) = Re∫_b^∞(MF)·F̄ dy−∫_Tu|f̂|²dω−πΣ_ic_i|f̂(p_i)|².
*Proof.* F̂ = f̂+f̂_<, f_< = F·1_{(−∞,b)}. e^{2πiωb}f̂_< ∈ H²(ℂ_+), e^{2πiωb}f̂ ∈ H²(ℂ_−), so f̂_<·conj f̂ is the boundary function of an analytic function in ℂ_+, equal to −|F(b)|²/(4π²z²)+… at ∞. Both f̂ and f̂_< are analytic across ℝ∖T (F̂ = 0 there). Multiply F̂·conj f̂ = |f̂|²+f̂_<conj f̂ by h(ω+i0) and integrate over ℝ. Left: ∫_Tiu F̂conj f̂ = i∫(MF)conj f dy (F̂ = 0 near the p_i). Right: ∫h^+|f̂|², with imaginary part ∫_Tu|f̂|²+πΣc_i|f̂(p_i)|², and ∫h^+f̂_<conj f̂ = (closing the path in ℂ_+) i|F(b)|²/(4π). Take imaginary parts. [For slowly decaying F: approximate F̂ by smooth functions with compact support in T.] [FIX 3: the integrals over ℝ are limits of the integrals over (−R,R) for R → ∞; only imaginary parts are used, and Im h^+ has compact support. F ↦ f̂(p_i) is a bounded functional on PW_T, because F̂ = 0 near p_i.] ∎
For (−∞,a) the mirror image holds. So for ALL F ∈ PW_T and a ≤ b
 **(1.3) |F(a)|²+|F(b)|² ≤ 4π Re∫_{ℝ∖(a,b)}(MF)·F̄ dy.**

## 2. One interval against every T: exact inequality with the sharp exponent
**Theorem 2.** Let S be an interval. For every finite union T and every F ∈ PW_T
 **∫_{ℝ∖S}|F|²dy ≥ ∫_T|F̂(ω)|²e^{−2π|S|u(ω)}dω ≥ e^{−π|S||T|}∫|F|²dy.**
*Proof.* Let B(σ) = Q_T1_{|y|>σ}Q_T on PW_T. ⟨B′F,F⟩ = −|F(σ)|²−|F(−σ)|², so (1.3) says −B′ ≤ 2π(MB+BM). Hence d/dσ[e^{2πσM}Be^{2πσM}] = e^{2πσM}(B′+2πMB+2πBM)e^{2πσM} ≥ 0, B(σ) ≥ e^{−2πσM}B(0)e^{−2πσM} = e^{−4πσM}, |S| = 2σ. ∎
So 1−λ_0(S,T) ≥ e^{−π|S||T|}, exactly, for S or T an interval. [FIX 2: a remark on the comb function u_T that stood here was wrong and is removed. For N ≥ 2 the function u_T cannot replace u: its multipliers for the two half-lines are u_T−iθ_j and u_T+iθ_j, and the inequality 1−λ_0 ≥ e^{−2π|S|max u_T} is false for N ≥ 4.]
**Measurable T** [FIX 1]. *Let |T| < ∞, and let S be a bounded interval. Then 1−λ_0(S,T) ≥ e^{−π|S||T|}; the same with S and T exchanged.* There are finite unions T_n with |TΔT_n| → 0 (cover T by an open set with nearly the same measure and take finitely many of its components; join components that touch). ‖P_S(Q_T−Q_{T_n})‖² ≤ |S||TΔT_n| (Hilbert–Schmidt norm), so λ_0(S,T_n) = ‖P_SQ_{T_n}‖² → λ_0(S,T), and |T_n| → |T|. ∎

## 3. A second proof of Theorem 2 (finite propagation speed)
Let S = (−σ,σ), m = e^{2πiσh}. As Im h ≥ Im z in ℂ_+ (h = z+const+(1/π)∫_Tu(t)dt/(t−z)+Σc_i/(p_i−z)), we have |e^{−2πiσz}m(z)| ≤ 1 in ℂ_+; that is, m(ω) = e^{2πiσω}m_1(ω) with m_1 ∈ H^∞(ℂ_+), |m_1| ≤ 1. Multiplication by m_1 maps H²(ℂ_+) into itself, so m_1(D) maps L²(−∞,c) into itself; e^{2πiσω} is the shift g ↦ g(·+σ). So m(D) is a contraction and maps L²(−∞,c) into L²(−∞,c−σ). On T m = e^{−2πσu}. For F ∈ PW_T and G = e^{−2πσM}F = m(D)F we get G = m(D)(F1_{(σ,∞)}) on (0,∞), so ∫_0^∞|G|² ≤ ∫_σ^∞|F|². The function conj m (boundary values from ℂ_−, the same on T) gives ∫_{−∞}^0|G|² ≤ ∫_{−∞}^{−σ}|F|². The sum is ⟨e^{−4πσM}F,F⟩ ≤ ∫_{ℝ∖S}|F|². This is Theorem 2. ∎

## 4. Consequence for the constant
C(E,Σ) = 1/(1−‖P_ΣP_E‖) and 1−(1−x)^{1/2} ≥ x/2 for 0 ≤ x ≤ 1. So C(E,Σ) ≤ 2e^{π|E||Σ|}, if one of the two sets is a bounded interval and the other one is measurable with finite measure.
