Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): the L¹ norm of exponential sums with 1-separated frequencies on short intervals (N138)

Tuesday 22 December 2026. Level 1: only `blind_statements_A.md` (R1, R2), then `blind_statements_A2.md` (R3, R4), and the rules file were read; no other file of this folder was opened or listed, no history, no search in the repository. The verdicts and proofs of R1 and R2 were on file at 01:48 PT, before the second statements file was opened. The present version was on file at 01:57 PT, before the literature search (§7). In it R1 and R3 are proved by one common proposition (§2); the first version proved R1 directly in the same way, with blocks of length 4^j and c = L³cos²α/2304 (L ≤ 1).

## 0. Verdicts

| Statement | Verdict | Proof |
|---|---|---|
| R1 | **VALID**. Stronger: c = c_0L cos α for all L > 0, c_0 > 0 absolute, and the frequencies need not be separated | §§2, 3 |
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

    P(λ) = Σ_{j=1}^N(u_j/j)φ̂_{m(j)}(λ−λ_j)      (λ ∈ ℝ).

For every ε ∈ (0,1] there is a function F with F = 0 outside I_L, ‖F‖_∞ ≤ 2A/ε and

    |∫F(t)e(λt)dt−P(λ)| ≤ Cε/k      for 1 ≤ k ≤ N and all real λ ≥ λ_k.

*Idea.* This is the construction of McGehee, Pigno and Smith, multiplied on the block m by the cutoff φ_m. The errors have one-sided spectrum; the cutoff moves a small part of it across, and the decay |y|^{−3/2} makes this part harmless. No orthogonality on I_L is needed, only the upper estimate of Lemma 1, which holds on every interval.

*Proof.* Let B_m = {j ≤ N : m(j) = m} and f_m(t) = Σ_{j∈B_m}(u_j/j)e(−λ_jt) for 0 ≤ m ≤ M := m(N). As B_m has at most 2^m elements, all ≥ 2^m,

    |f_m| ≤ 1,      ‖f_m1_{I_L}‖_2 ≤ K^{1/2}(Σ_{j∈B_m}j^{−2})^{1/2} ≤ K^{1/2}2^{−m/2}.                          (1)

Let v_m = |f_m|1_{I_L}, let h_m be as in Lemma 2, and E_m = exp(−εΣ_{i=m+1}^Mh_i) (E_M = 1). As √2Σ_{i>m}2^{−i/2} = 2^{−m/2}√2/(√2−1) ≤ 3.5·2^{−m/2}, Lemma 2 and (1) give

    ‖E_m−1‖_2 ≤ 3.5εK^{1/2}2^{−m/2},      E_m−1 is a superposition of e(ξt), ξ ≥ 0.                      (2)

Let F = Σ_{m=0}^Mφ_mf_mE_m.

*F is bounded.* Let F_0 = φ_0f_0 and F_m = F_{m−1}e^{−εh_m}+φ_mf_m; then F_M = F. Let R = A/(1−e^{−ε}) ≤ 2A/ε. We show |F_m| ≤ R a.e. on I_L. For m = 0 this is clear. If it holds for m−1, then, with s = |f_m(t)| ∈ [0,1] and |e^{−εh_m(t)}| = e^{−εs}, |F_m(t)| ≤ Re^{−εs}+As ≤ R, because 1−e^{−εs} ≥ s(1−e^{−ε}) = sA/R by concavity.

*The coefficients.* Let λ ≥ λ_k. As ∫φ_mf_me(λt)dt = Σ_{j∈B_m}(u_j/j)φ̂_m(λ−λ_j), the difference to be estimated is Σ_{m<M}r_m with

    r_m = ∫φ_mf_m(E_m−1)e(λt)dt.

Let μ = m(k), so 2^{−μ} < 2/k.

* *m ≥ μ−1.* By (1) and (2), |r_m| ≤ A·K^{1/2}2^{−m/2}·3.5εK^{1/2}2^{−m/2} = 3.5AKε2^{−m}. The sum over these m is ≤ 14AKε2^{−μ} ≤ 28AKε/k.
* *0 ≤ m ≤ μ−2.* If j ∈ B_m, then j < 2^{μ−1} and k ≥ 2^μ, so x := λ−λ_j ≥ λ_k−λ_j ≥ k−j > 2^{μ−1}. By (2) and the Cauchy-Schwarz inequality

      |∫φ_m(E_m−1)e(xt)dt| = |∫_0^∞(E_m−1)^(−ξ)φ̂_m(x+ξ)dξ| ≤ ‖E_m−1‖_2(∫_x^∞B²y^{−3}dy)^{1/2} ≤ 3.5εK^{1/2}2^{−m/2}·B/(√2x) ≤ 3.5εK^{1/2}2^{−m/2}·√2B2^{−μ}.

  As Σ_{j∈B_m}1/j ≤ 1, |r_m| has the same bound. As Σ_{m≥0}2^{−m/2} ≤ 3.42, the sum over these m is ≤ 17BK^{1/2}ε2^{−μ} ≤ 34BK^{1/2}ε/k. ∎

## 3. R1 and R3

**R3.** Let C be as in Proposition 3, ε = min(1, η/(2C)), F as there, and g = Σ_kb_kū_ke(λ_kt), b_k ≥ 0. Then

    (2A/ε)∫_{I_L}|g|dt ≥ Re∫gF dt = Σ_kb_kRe(ū_k∫Fe(λ_kt)dt) ≥ Σ_kb_k(Re(ū_kP(λ_k))−Cε/k) ≥ (η/2)Σ_kb_k/k .

So R3 holds with c = ηε/(4A). ∎

**Theorem R1⁺.** There is an absolute constant c_0 > 0 such that for all L > 0, all real numbers λ_1 < … < λ_N (without any separation), and all θ, α < π/2, a_j as in R1

    ∫_{I_L}|Σ_ja_je(λ_jt)|dt ≥ c_0L cos α·Σ_j|a_j|/ν(j) ≥ c_0L cos α·Σ_j|a_j|/j .

Here ν(j) is the number of points s_i ≤ λ_j, where s_1 = λ_1 and s_{i+1} = min{λ_l : λ_l ≥ s_i+1/L} as long as such λ_l exist (so ν(j) counts clusters of length 1/L). The second inequality is clear: ν(j) ≤ j, because the s_i are different elements of {λ_1,…,λ_j}. This contains R1.

*Proof.* **(a) Reduction to a_j ≥ 0.** Let f = Σa_je(λ_jt) and x_j = Re(e^{−iθ}a_j) ≥ cos α|a_j|. Then ½(e^{−iθ}f(t)+conj(e^{−iθ}f(−t))) = Σx_je(λ_jt), and I_L is symmetric. So ∫_{I_L}|f| ≥ ∫_{I_L}|Σx_je(λ_jt)|dt, and it is enough to treat the coefficients x_j ≥ 0 and α = 0.

**(b) Reduction to L = 1.** Put t = Lt′ and replace λ_j by Lλ_j. This gives the factor L and does not change ν(j).

**(c) L = 1, a_j ≥ 0.** The points s_1 < … < s_n are 1-separated. Let φ(t) = (1−2|t|)_+. Then φ = 0 outside I_1, 0 ≤ φ ≤ 1, φ̂(y) = ½sinc²(y/2) ≥ 0 and φ̂(y) ≤ min(½,2/(π²y²)) ≤ ½|y|^{−3/2}. So φ ∈ 𝒲_1(1,½). Apply Proposition 3 to the frequencies s_i with u_i = 1 and φ_m = φ; now C is an absolute constant, C ≥ 1. Let ε = 1/(π²C). If ν(j) = i, then s_i ≤ λ_j < s_i+1, and since all terms of P are ≥ 0 and φ̂(y) ≥ ½(2/π)² for |y| ≤ 1,

    P(λ_j) = Σ_{i′}(1/i′)φ̂(λ_j−s_{i′}) ≥ φ̂(λ_j−s_i)/i ≥ 2/(π²i),      |∫Fe(λ_jt)dt−P(λ_j)| ≤ Cε/i = 1/(π²i).

So (2/ε)∫_{I_1}|f|dt ≥ Re∫fF dt = Σ_ja_jRe∫Fe(λ_jt)dt ≥ Σ_ja_j/(π²ν(j)), and c_0 = ε/(2π²) is admissible. ∎

*Sharpness.* (i) N = 1 gives c ≤ L, so the order of c in L is right. (ii) Let L < 1. Then the inequality fails for α = π/2, and for every κ < 1 the best constant satisfies c(L,α) ≤ C(L,κ)(cos α)^κ, so the power of cos α in R1⁺ cannot be lowered. *Proof.* Take a real even function u ∈ C^∞(ℝ/ℤ), u ≢ 0, that vanishes on I_L mod 1. Its Fourier coefficients r_k are real; let r_{k_0} ≠ 0, k_0 ≥ 0. The sums S_n = Σ_{|k|≤n}r_ke(kt) satisfy ∫_{I_L}|S_n| ≤ C_An^{−A} for every A. The sum e((n+1)t)S_n(t) has real coefficients (α = π/2 with θ = π/2) and the frequencies 1,…,2n+1, but Σ|a_j|/j ≥ |r_{k_0}|/(n+1+k_0). For π/4 ≤ α < π/2 take the coefficients r_k+i cot α|r_k|; they lie in the sector of half-angle α around i. Then the left side is ≤ C_An^{−A}+cot αΣ|r_k|, the right side is still ≥ c(L,α)|r_{k_0}|/(n+1+k_0), and n = ⌈(cos α)^{−1/A}⌉ gives c(L,α) ≤ C(cos α)^{1−1/A}. ∎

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

## 6. Numerical checks (`code_blind_A/`)

* `check_construction.py`: the function F of Proposition 3 for 216 models (L ∈ {½,1,2}, N ≤ 63, four types of 1-separated sets, u_j = 1 or random, φ_m triangular or random, ε ∈ {1, 0.3, 0.1}): max|F| ≤ 0.70·2A/ε, and the error of the coefficients is at most 0.013·Cε/k. R2: 400 random models, no violation; max of sinc on [1,∞) is 0.1284.
* `check_lp.py`: by a discretized linear program, for L = 1, λ_j = j and u_j = (−1)^j the largest η/B in the hypothesis of R3 is about 9.5, 6.4, 4.5, 3.2, 2.2 for N = 1, 3, 7, 15, 31 (times H_N: between 8.7 and 11.8), while for u_j = 1 it stays between 9.4 and 10.7. This agrees with R4. For R1 with a_j ≥ 0, N ≤ 48, the smallest value of the norm divided by LΣa_j/j is ≥ 0.49 for L = 1 and ≥ 0.6 for L = ½, ¼.
* `check_clusters.py`: R1⁺ for 28 sets with clusters: the norm is ≥ 0.45·LΣa_j/ν(j).

## 7. Literature (searched from 01:57 to 02:00 PT, after the proofs were on file)

* *Known.* O. C. McGehee, L. Pigno, B. Smith, Ann. of Math. 113 (1981), 613-618: L = 1, integer λ_j, all complex a_j. F. L. Nazarov, Algebra i Analiz 7 (1995), no. 2, 106-120 (English: St. Petersburg Math. J. 7 (1996), 265-275), §1 (pp. 107-110 read): 1-separated λ_j, all complex a_j, L > 1; on p. 107 he writes that he does not know whether L = 1 is possible. Nonnegative coefficients are not mentioned there.
* *The case L = 1 for complex a_j* is still called open in P. Jaming, K. Kellay, C. Saba, The Littlewood problem and non-harmonic Fourier series, Math. Ann. (2023), arXiv:2303.10919 (introduction), in P. Jaming, C. Saba, arXiv:2311.17714 (Section 5, Question 2) and in P. Jaming, K. Kellay, C. Saba, Y. Wang, arXiv:2409.07093 (all L > 0, if the gaps tend to infinity). None of them mentions nonnegative or sectorial coefficients.
* *Relation to the present proof.* Proposition 3 is Nazarov's proof with a different cutoff on every block. He needs Σ_{j≠k}|φ̂(λ_j−λ_k)|/j ≤ (1−η)/k, and his φ̂ (that of a smoothed cos πt) changes sign; this uses L > 1. For a_j ≥ 0 a cutoff with φ̂ ≥ 0 makes this step trivial and any L works.
* *Neighbours.* M. Weber, On mean values of Dirichlet polynomials, arXiv:0907.4767: for a_j ≥ 0, arbitrary real frequencies and every interval centred at 0, (1/2T)∫_{−T}^T|f|^{2q} ≥ c_q(Σa_j²)^q (q a positive integer); R1⁺ is an L¹ companion of this. P. Borwein and T. Erdélyi, Indiana Univ. Math. J. 46 (1997), and T. Erdélyi, K. Khodjasteh, L. Viola, arXiv:1006.4323: lower bounds for the L¹ norm on arbitrary short intervals, positive but without growth in N.
* *Verdict.* I did not find R1 for a_j ≥ 0 (neither for L = 1 nor for L < 1, nor without separation), nor R3 and R4. Besides the papers above I read the titles of about 210 papers that a public citation index lists as citing McGehee-Pigno-Smith. R1 is a short modification of Nazarov's proof and should be presented as such. R2 is the classical test function of Hardy's inequality (sawtooth) applied on [−½,½]. Not seen: the 2024 thesis of C. Saba (Bordeaux) and, except for the abstract, M. Sababheh, Hardy inequalities on the real line, Canad. Math. Bull. 54 (2011), 159-171. Of the papers under *Neighbours* I read only the abstracts and the statements of the theorems.
* *Disclosure.* No search result came from a copy of this repository.

## 8. Remarks

* *Corrections.* None is necessary. Improvements: in R1 the hypothesis "1-separated" can be dropped, and c = c_0L cos α (R1⁺). Hence the consequence in R2 holds in the form ∫_{I_1}|Σe(λ_jt)|dt ≥ c_0H_N for all real λ_1 < … < λ_N, without G. In R4, N_0 does not depend on A.
* R1⁺ says nothing about general complex coefficients and L = 1; by R4 the method of R3, with constants A, B, η independent of N, cannot prove this case, not even for λ_j = j, u_j = (−1)^j, where the inequality itself is true by McGehee-Pigno-Smith.
* *Where I am least sure.* Only in the literature verdict (two items not seen). The proofs use nothing but the Poisson integral, the Paley-Wiener theorem for H² of a half-plane and the Cauchy-Schwarz inequality.
