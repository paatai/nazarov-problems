Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): the L¹ norm of exponential sums with 1-separated frequencies on short intervals (N138)

Tuesday 22 December 2026. Level 1: only `blind_statements_A.md` (R1, R2), then `blind_statements_A2.md` (R3, R4), and the rules file were read; no other file of this folder was opened or listed, no history, no search in the repository. The verdicts and proofs of R1 and R2 were on file at 01:48 PT, before the second statements file was opened. In the present version R1 and R3 are proved by one common proposition (§2); the first version proved R1 alone in the same way, with blocks of length 4^j.

## 0. Verdicts

| Statement | Verdict | Proof |
|---|---|---|
| R1 | **VALID**, with c = c_0L³cos²α for 0 < L ≤ 1, c_0 > 0 absolute | §§2, 3 |
| R2 | **VALID** (both parts) | §4 |
| R3 | **VALID** | §§2, 3 |
| R4 | **VALID**; N_0 depends only on B/η: N_0 = exp(240B/η) | §5 |

## 1. Notation and two lemmas

As in the second statements file φ̂(y) = ∫_ℝφ(t)e(yt)dt. ‖·‖_2 is the norm of L²(ℝ). For u, v ∈ L²(ℝ) we have ∫uv dt = ∫û(η)v̂(−η)dη. With this sign, "û = 0 on (0,∞)" means that u is a superposition of the exponentials e(ξt) with ξ ≥ 0.

**Lemma 1 (Bessel inequality).** If λ_1,…,λ_r are 1-separated and c_k ∈ ℂ, then ∫_{I_L}|Σc_ke(−λ_kt)|²dt ≤ KΣ|c_k|² with K = (π²/4)(L+1).

*Proof.* sinc²t ≥ 4/π² for |t| ≤ ½, and the Fourier transform of sinc² is (1−|ξ|)_+, which vanishes for |ξ| ≥ 1. So ∫_{−1/2}^{1/2}|Σc_ke(−λ_kt)|²dt ≤ (π²/4)∫_ℝsinc²t·|Σc_ke(−λ_kt)|²dt = (π²/4)Σ_{k,l}c_kc̄_l(1−|λ_k−λ_l|)_+ = (π²/4)Σ|c_k|². A translation multiplies the c_k by unimodular numbers, so the same holds on every interval of length 1, and I_L is covered by at most L+1 of them. ∎

**Lemma 2 (one-sided spectrum).** Let v_1,…,v_r ≥ 0 be bounded measurable functions with compact support, h_i ∈ L²(ℝ) the function with ĥ_i = 2v̂_i·1_{(−∞,0)}, and g = Σh_i. Then Re h_i = v_i a.e. and ‖h_i‖_2 = √2‖v_i‖_2. For ε > 0 the function e^{−εg}−1 is in L²(ℝ), |e^{−εg}−1| ≤ ε|g| a.e., and its transform vanishes a.e. on (0,∞).

*Proof.* v_i is real, so v̂_i(−ξ) = conj v̂_i(ξ). Hence Re h_i has the transform ½(ĥ_i(ξ)+conj ĥ_i(−ξ)) = v̂_i(ξ) for ξ ≠ 0, and ‖h_i‖_2² = 4∫_{−∞}^0|v̂_i|² = 2‖v_i‖_2². For Im z > 0 let g(z) = ∫_0^∞ĝ(−ξ)e(ξz)dξ. This is analytic, and g(t+iy) (y > 0) is the Poisson integral of the boundary function g, because its transform in t is ĝ(ξ)e^{−2π|ξ|y}. So Re g(z) is the Poisson integral of Σv_i ≥ 0, and Re g(z) ≥ 0. For Re w ≥ 0 we have |e^{−w}−1| = |∫_0^1we^{−sw}ds| ≤ |w|. So |e^{−εg(z)}−1| ≤ ε|g(z)|, and e^{−εg}−1 is in the Hardy space H² of the upper half-plane. Its boundary function is e^{−εg(t)}−1, since g(t+iy) → g(t) a.e., and by the Paley-Wiener theorem it is a superposition of e(ξt), ξ ≥ 0. ∎

## 2. The construction

**Proposition 3.** Let L, A, B > 0, K = (π²/4)(L+1) and C = 28AK+34BK^{1/2}. Let λ_1 < … < λ_N be 1-separated, |u_j| ≤ 1, φ_0,φ_1,… ∈ 𝒲_L(A,B), m(j) = ⌊log_2 j⌋ and

    P_k = Σ_{j=1}^N(u_j/j)φ̂_{m(j)}(λ_k−λ_j)      (1 ≤ k ≤ N).

For every ε ∈ (0,1] there is a function F with F = 0 outside I_L, ‖F‖_∞ ≤ 2A/ε and

    |∫F(t)e(λ_kt)dt−P_k| ≤ Cε/k      (1 ≤ k ≤ N).

*Idea.* This is the construction of McGehee, Pigno and Smith, multiplied on the block m by the cutoff φ_m. The errors have one-sided spectrum; the cutoff moves a small part of it across, and the decay |y|^{−3/2} makes this part harmless. No orthogonality on I_L is needed, only the upper estimate of Lemma 1, which holds on every interval.

*Proof.* Let B_m = {j ≤ N : m(j) = m} and f_m(t) = Σ_{j∈B_m}(u_j/j)e(−λ_jt) for 0 ≤ m ≤ M := m(N). As B_m has at most 2^m elements, all ≥ 2^m,

    |f_m| ≤ 1,      ‖f_m1_{I_L}‖_2 ≤ K^{1/2}(Σ_{j∈B_m}j^{−2})^{1/2} ≤ K^{1/2}2^{−m/2}.                          (1)

Let v_m = |f_m|1_{I_L}, let h_m be as in Lemma 2, and E_m = exp(−εΣ_{i=m+1}^Mh_i) (E_M = 1). As √2Σ_{i>m}2^{−i/2} = 2^{−m/2}√2/(√2−1) ≤ 3.5·2^{−m/2}, Lemma 2 and (1) give

    ‖E_m−1‖_2 ≤ 3.5εK^{1/2}2^{−m/2},      E_m−1 is a superposition of e(ξt), ξ ≥ 0.                      (2)

Let F = Σ_{m=0}^Mφ_mf_mE_m.

*F is bounded.* Let F_0 = φ_0f_0 and F_m = F_{m−1}e^{−εh_m}+φ_mf_m; then F_M = F. Let R = A/(1−e^{−ε}) ≤ 2A/ε. We show |F_m| ≤ R a.e. on I_L. For m = 0 this is clear. If it holds for m−1, then, with s = |f_m(t)| ∈ [0,1] and |e^{−εh_m(t)}| = e^{−εs}, |F_m(t)| ≤ Re^{−εs}+As ≤ R, because 1−e^{−εs} ≥ s(1−e^{−ε}) = sA/R by concavity.

*The coefficients.* As ∫φ_mf_me(λ_kt)dt = Σ_{j∈B_m}(u_j/j)φ̂_m(λ_k−λ_j), the difference to be estimated is Σ_{m<M}r_{m,k} with

    r_{m,k} = ∫φ_mf_m(E_m−1)e(λ_kt)dt.

Let μ = m(k), so 2^{−μ} < 2/k.

* *m ≥ μ−1.* By (1) and (2), |r_{m,k}| ≤ A·K^{1/2}2^{−m/2}·3.5εK^{1/2}2^{−m/2} = 3.5AKε2^{−m}. The sum over these m is ≤ 14AKε2^{−μ} ≤ 28AKε/k.
* *0 ≤ m ≤ μ−2.* If j ∈ B_m, then j < 2^{μ−1} and k ≥ 2^μ, so x := λ_k−λ_j ≥ k−j > 2^{μ−1}. By (2) and the Cauchy-Schwarz inequality

      |∫φ_m(E_m−1)e(xt)dt| = |∫_0^∞(E_m−1)^(−ξ)φ̂_m(x+ξ)dξ| ≤ ‖E_m−1‖_2(∫_x^∞B²y^{−3}dy)^{1/2} ≤ 3.5εK^{1/2}2^{−m/2}·B/(√2x) ≤ 3.5εK^{1/2}2^{−m/2}·√2B2^{−μ}.

  As Σ_{j∈B_m}1/j ≤ 1, |r_{m,k}| has the same bound. As Σ_{m≥0}2^{−m/2} ≤ 3.42, the sum over these m is ≤ 17BK^{1/2}ε2^{−μ} ≤ 34BK^{1/2}ε/k. ∎

## 3. R1 and R3

**R3.** Let C be as in Proposition 3, ε = min(1, η/(2C)), F as there, and g = Σ_kb_kū_ke(λ_kt), b_k ≥ 0. Then

    (2A/ε)∫_{I_L}|g|dt ≥ Re∫gF dt = Σ_kb_kRe(ū_k∫Fe(λ_kt)dt) ≥ Σ_kb_k(Re(ū_kP_k)−Cε/k) ≥ (η/2)Σ_kb_k/k .

So R3 holds with c = ηε/(4A). ∎

**R1.** The left side of R1 increases with L, so let L ≤ 1. Let φ(t) = (1−2|t|/L)_+. Then φ is supported on I_L, 0 ≤ φ ≤ 1, φ̂(y) = (L/2)sinc²(Ly/2) ≥ 0, φ̂(0) = L/2 and φ̂(y) ≤ min(L/2, 2/(π²Ly²)) ≤ (1/(2L))|y|^{−3/2}. So φ ∈ 𝒲_L(1,1/(2L)). Use Proposition 3 with u_j = 1 and φ_m = φ for all m. As φ̂ ≥ 0,

    P_k = Σ_j(1/j)φ̂(λ_k−λ_j) ≥ φ̂(0)/k = L/(2k).

Here C = 28K+17K^{1/2}/L ≤ C′/L with an absolute constant C′, since K ≤ π²/2. Let ε = L²cos α/(4C′+1). Then the errors r_k = ∫Fe(λ_kt)dt−P_k satisfy |r_k| ≤ (L/4)cos α/k ≤ ½cos α·P_k. Let f = Σa_ke(λ_kt). If a_k ≠ 0, then Re(e^{−iθ}a_k) = |a_k|cos(θ_k−θ) ≥ |a_k|cos α, and P_k ≥ 0. So

    (2/ε)∫_{I_L}|f|dt ≥ Re e^{−iθ}∫fF dt = Σ_kRe(e^{−iθ}a_k(P_k+r_k)) ≥ Σ_k|a_k|(cos α·P_k−|r_k|) ≥ ½cos αΣ_k|a_k|P_k ≥ (L/4)cos αΣ_k|a_k|/k .

So R1 holds with c = εL cos α/8 = c_0L³cos²α. ∎

*The condition α < π/2 is needed for L < 1.* For α = π/2 (θ = π/2) all real coefficients would be allowed. Take a real even function u ∈ C^∞(ℝ/ℤ), u ≢ 0, that vanishes on I_L mod 1, and its Fourier partial sums S_n. Then e((n+1)t)S_n(t) has real coefficients and the frequencies 1,…,2n+1, and ∫_{I_L}|S_n| ≤ C_An^{−A} for every A, but Σ|a_j|/j ≥ |û(k_0)|/(n+1+k_0) for some fixed k_0.

## 4. R2

Multiplying by e(−λ_1t) we may assume λ_1 = 0. Let ψ(t) = (1−2|t|)sgn t on [−½,½]; |ψ| ≤ 1 and ψ is odd. For λ > 0, integration by parts gives

    −i∫_{−1/2}^{1/2}ψ(t)e(λt)dt = 2∫_0^{1/2}(1−2t)sin(2πλt)dt = 1/(πλ)−(2/(πλ))∫_0^{1/2}cos(2πλt)dt = (1−sinc λ)/(πλ),

and for λ = 0 the integral is 0. So for f = Σa_je(λ_jt), a_j ≥ 0

    ∫_{−1/2}^{1/2}|f|dt ≥ |∫ψf dt| = (1/π)Σ_{j=2}^Na_j(1−sinc λ_j)/λ_j ,

because all terms are ≥ 0. This is the first claim.

*The second claim.* Let δ = λ_j−λ_1, j ≥ 2. Then 1 ≤ j−1 ≤ δ ≤ G(j−1). It is enough to show sinc x ≤ 0.13 for x ≥ 1; then the sum is ≥ Σ_{j=2}^N0.87/(G(j−1)). Let y = πx. If y ∈ [π,2π], sin y ≤ 0. If y ≥ 7.7, (sin y)/y ≤ 1/7.7 < 0.13. If y ∈ [2π,7.7], then the function tan(y−2π)−y is convex and it is negative at both ends (tan(1.4169) < 6.5), so tan y < y, (sin y)/y is increasing, and (sin y)/y ≤ (sin 7.7)/7.7 < 0.129. ∎

## 5. R4

Let λ_j = j, u_j = (−1)^j (1 ≤ j ≤ N) and φ_0,φ_1,… ∈ 𝒲_1(A,B), and suppose that the hypothesis of R3 holds. We show ηlog N ≤ 240B.

**(a) φ_m vanishes at ±½ to the order ½.** φ̂_m is bounded and |φ̂_m(y)| ≤ B|y|^{−3/2}, so φ̂_m ∈ L¹(ℝ), and φ_m is (after a change on a null set) the continuous function ∫φ̂_m(y)e(−yt)dy. It vanishes for |t| > ½, hence also at ±½. So for |t| ≤ ½ and s = ½−|t|, comparing with the nearest endpoint,

    |φ_m(t)| ≤ ∫B|y|^{−3/2}min(2,2π|y|s)dy = B√s∫|v|^{−3/2}min(2,2π|v|)dv = 16√π·B√s .

**(b) The function H = Σ_{m=0}^{M}φ_mf_m, f_m(t) = Σ_{j∈B_m}(1/j)e(−j(t+½)), M = m(N).** For 0 < s ≤ ½ we have |sin π(t+½)| = sin πs ≥ 2s, so every sum of consecutive terms e(−j(t+½)) is at most 1/(2s) in absolute value. By partial summation |f_m(t)| ≤ min(1,2^{−m}/(2s)), and

    Σ_m|f_m(t)| ≤ #{m ≥ 0 : 2^m ≤ 1/(2s)}+Σ_{2^m>1/(2s)}2^{−m}/(2s) ≤ 3+log_2(1/(2s)),
    |H(t)| ≤ 16√π·B√s·(3+log_2(1/(2s))).

**(c) Sum over k.** As (−1)^je(−jt) = e(−j(t+½)), the left side of the hypothesis is

    Re((−1)^k∫H(t)e(kt)dt) = Re∫_{−1/2}^{1/2}H(t)e(k(t+½))dt .

Sum over 1 ≤ k ≤ N. By |Σ_{k=1}^Ne(k(t+½))| ≤ 1/(2s) and (b)

    ηlog N ≤ Σ_{k=1}^Nη/k ≤ ∫_{−1/2}^{1/2}|H(t)|dt/(2s) ≤ 16√π·B∫_0^{1/2}s^{−1/2}(3+log_2(1/(2s)))ds = 16√π·B(6+4/log 2)/√2 ≤ 240B .

So the hypothesis fails for every N > exp(240B/η), whatever A is. ∎

*Remark.* The reason is that the class 𝒲_1 does not contain 1_{I_1}, for which φ̂(k−j) = 0 for integers k ≠ j; at the point t = ½, where the sum Σ(−1)^je(−jt)/j is large, all φ_m must vanish. For L > 1 the statement would be false: let φ = 1_{I_1}∗ρ with an even smooth probability density ρ supported on [−(L−1)/2,(L−1)/2]. Then φ ∈ 𝒲_L(1,B_L), φ̂(0) = 1 and φ̂(n) = 0 for integers n ≠ 0, so for λ_j = j, all unimodular u_j and all N the hypothesis holds with η = 1 and φ_m = φ.
