Curated by Paata Ivanisvili

# N138: Nazarov's inequality as Δ ↓ 1, a polylogarithmic lower bound (Constructor A, supplement to `constructor_A4.md`)

Time: Tuesday 29 December 2026, 18:09 PT.

**Status line: PROVED** (from Proposition 3 of `constructor_A4.md` with explicit dependence on q). For intervals of length Δ = 1+δ and the weights 1/(1+λ_j−λ_1) the constant is at least c(log(4/δ))^{−3}. Known before: c(Δ−1)³ ((B4) of the sheet, with rank weights).
With the counterexample (whose frequencies satisfy λ_j−λ_1 ≤ 3j) the constant for sets with λ_j−λ_1 ≤ Qj, Q ≥ 3 fixed, lies between c(log(4/δ))^{−3} and C_κ(log log(1/δ))^{−(1−κ)/2}.
Not claimed: the same lower bound with rank weights 1/j for sets with arbitrary gaps.

## 1. Claim

**Theorem 10.** There is an absolute constant c > 0 such that for all 0 < δ ≤ 1, all real λ_1 < … < λ_N with λ_{j+1}−λ_j ≥ 1 and all a_j ∈ ℂ
  ∫_{−(1+δ)/2}^{(1+δ)/2}|Σ_ja_je(λ_jt)|dt ≥ c(log(4/δ))^{−3}Σ_j|a_j|/(1+λ_j−λ_1).

## 2. The coefficient bound with an exponent q ≈ log(1/δ)

Let Δ = 1+δ. By the substitution t ↦ Δt and a translation (moduli of the coefficients do not change) we may replace the interval by (0,1) and the λ_j by Δλ_j; so from now on the frequencies are Δ-separated, and the weights change at most by the factor Δ ≤ 2.

**Lemma 1.** There is an absolute constant A such that for q = 2+log(1/δ), s = q', every finite Δ-separated set Λ_1 ⊂ ℝ and all a:  ‖a‖_{ℓ^q(Λ_1)} ≤ A‖Σ_{λ∈Λ_1}a_λe(λ·)‖_{L^s(0,1)}.

*Proof.* Let I' = (δ/4, 1−δ/4), |I'| = 1−δ/2. Since (1+δ)(1−δ/2) ≥ 1, Ingham's inequality of 1950 (max|a_λ| ≤ 2∫|f| for 1-separated frequencies and an interval of length 1), rescaled to I', gives |a_λ| ≤ 4∫_{I'}|f|. By the Hahn–Banach theorem there are T⁰_λ ∈ L^∞(I'), |T⁰_λ| ≤ 4, with
∫T⁰_λ(τ)e(μτ)dτ = 1 for μ = λ and = 0 for μ ∈ Λ_1∖{λ}. Let g ∈ C_c^∞(−δ/4,δ/4), g ≥ 0, ∫g = 1, g(u) = δ^{−1}g_0(u/δ) with a fixed g_0, and T_λ(τ) = ∫T⁰_λ(τ−u)e(−λu)g(u)du. Then T_λ is supported in (0,1), |T_λ| ≤ 4, and T̂_λ(y) = T̂⁰_λ(y)ĝ(y−λ), where Û(y) = ∫U(τ)e(yτ)dτ.
So ∫_0^1fT_λ = a_λ for f = Σa_λe(λ·), and |T̂_λ(y)| ≤ C(1+δ|y−λ|)^{−2}.
Consider the linear operator 𝓐f = (∫_0^1fT_λdτ)_{λ∈Λ_1}. Its norm L¹(0,1) → ℓ^∞ is ≤ 4. Its norm L²(0,1) → ℓ² is the norm of b ↦ Σb_λT_λ, ℓ² → L², and by Plancherel and Schur's test this is ≤ C/δ. By the Riesz–Thorin theorem with ϑ = 2/q the norm L^s → ℓ^q is ≤ 4^{1−ϑ}(C/δ)^{2/q} ≤ C, because δ^{−2/q} ≤ e². ∎

## 3. The criterion with explicit constants

**Proposition 2.** Let 1 ≤ Δ ≤ 2, 2 ≤ q < ∞, s = q', A ≥ 1. Let Λ ⊂ [1,∞) be finite and Δ-separated, Λ_1 = Λ∪{0,−Δ,−2Δ,…}, and suppose ‖a‖_{ℓ^q} ≤ A‖Σ_{λ∈Λ_1}a_λe(λ·)‖_{L^s(0,1)} for all finite sums with frequencies in Λ_1. Then Σ_{λ∈Λ}|a_λ|/λ ≤ CA²q³∫_0^1|Σ_{λ∈Λ}a_λe(λτ)|dτ with an absolute constant C.

*Proof.* We go through Sections 5 and 6 of `constructor_A4.md` and record the constants; C is absolute now.
*Lemma 4 there:* ‖f_χ‖_s ≤ CA‖f‖_s. In the case d > 1/D the first part is ≤ (|K|∗|f1_{(0,1)}|)(τ), and its L^s norm is ≤ ‖K‖_{L¹}‖f‖_s ≤ C‖f‖_s by Young's inequality (so the maximal function, whose norm in L^s is of order q, is not needed). All other constants there are absolute for 1 < s ≤ 2.
*(D1)–(D3):* ‖b‖_X ≤ CA for |b_λ| ≤ 1/λ; N_k(Û) ≤ CA‖U‖_q; ‖S‖_q ≤ N_k(b), now with Ŝ(−Δi) = 0 for i ≥ 0.
*Smoothing operators:* V_g(y) = Σ_{|i|<D}w_i/(y+Δ(gD+i)), 𝓥_gS(τ) = −2πi∫_0^τS(u)e(ΔgD(τ−u))F_D(Δ(τ−u))du. If Ŝ vanishes at the points −Δ(gD+i), then (𝓥_gS)^ = V_gŜ, by the same computation (for a pole −μ, μ ∈ ℝ: Z(τ) = ∫_0^τS(u)e(μ(τ−u))du, Z(1) = e(μ)Ŝ(−μ) = 0).
 As F_D has the period 1, ∫_0^1F_D(Δv)dv ≤ 2 and ‖F_D(Δ·)‖_{L^s(0,1)} ≤ 2D^{1/q}. The poles of V_2 and V_5 are disjoint, and V_2, V_5 ≍ 1 on [D/2,2D] with the same derivative bounds. So S'_k and T_k are bounded by an absolute constant B, and their L^{2q} norms are ≤ C2^{−k/(2q)}.
*Damping:* the norm of the conjugate function in L^{2q} is ≤ Cq, and Σ_{l>k}2^{−l/(2q)} ≤ Cq2^{−k/(2q)}. So ‖G_k−1‖_{2q} ≤ Cεq²2^{−k/(2q)}.
*Errors:* for k ≥ m−1, N_m(d_k) ≤ CA·εq²2^{−k/q}, and Σ_{k≥m−1}2^{−(k−m)/q} ≤ Cq; for k < m−1, N_m(d_k) ≤ CA2^{k−m}εq²2^{−k/q} (the representation V_2(y) = ∫_0^∞w(t)e^{−yt}dt holds with w(t) = Σw_ie^{−Δ(2D+i)t} ≤ D). So ‖c_3b−Φ̂|_Λ‖_X ≤ CAq³ε.
*Conclusion:* with ε = c/(Aq³) the iteration gives for ‖b‖_X ≤ 1 a function Φ with Φ̂ = b on Λ and ‖Φ‖_∞ ≤ CAq³. For |b_λ| ≤ 1/λ we get ‖Φ‖_∞ ≤ CA²q³. ∎

## 4. Proof of Theorem 10

After the substitution in Section 2 the frequencies are Δλ_1 < … < Δλ_N, they are Δ-separated, and the interval is (0,1). Multiplication by a character replaces them by μ_j = Δ+Δ(λ_j−λ_1) = Δ(1+λ_j−λ_1). So Λ = {μ_1, …, μ_N} ⊂ [Δ,∞) ⊂ [1,∞) and Λ_1 = Λ∪{0,−Δ,−2Δ,…} is Δ-separated.
By Lemma 1, applied to finite subsets of Λ_1, the hypothesis of Proposition 2 holds with q = 2+log(1/δ) and an absolute constant A. So Σ_j|a_j|/μ_j ≤ C(2+log(1/δ))³∫_0^1|Σa_je(μ_jτ)|dτ, and μ_j ≤ 2(1+λ_j−λ_1). ∎

## 5. Claim ledger

Lemma 1, Proposition 2, Theorem 10: [proved], given Sections 5 and 6 of `constructor_A4.md`. Cited: Ingham's inequality (1950), Riesz–Thorin, M. Riesz (norm of the conjugate function in L^p of order p for p ≥ 2). The exponent 3 is not optimized.
