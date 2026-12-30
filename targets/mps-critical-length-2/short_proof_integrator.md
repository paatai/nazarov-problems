Curated by Paata Ivanisvili

# N138: a shorter version of the proof of constructor_A.md (written by the integrator)

Same example as in `constructor_A.md`. Differences: centred interval, so the coefficients are real from the beginning; one block is
written as h = u + v with u small in L² and v small in L¹, so the interval is not split at δ; the exponent is 1/4 instead of 1/6.
Notation: e(x) = e^{2πix}, I = [−½,½]. This version is new and has been read only by its author; it needs one more reader.

**Theorem.** For every ε > 0 there are rational λ_1 < … < λ_N with 1 ≤ λ_{j+1} − λ_j < 2 and real a_1, …, a_N, not all 0, with
∫_I|Σa_je(λ_jt)|dt ≤ ε Σ|a_j|/j. One can take ε = C(log log N)^{−1/4} for every N ≥ 3, with an absolute constant C.

**Lemma 1.** For n ≥ 1 let D_n(y) = n^{−3}(Σ_{j=0}^{n−1}e(jy))⁴ = Σ_{i=0}^{4n−4}c_ie(iy). Then c_i > 0, Σc_i = n, |D_n| is even and 1-periodic, and
(a) ∫_0^1|D_n| ≤ 4/3, ∫_0^1|D_n|² ≤ 4n/3; (b) ∫_0^1|D_n(y)||sin πy|dy ≤ π/(2n); (c) ∫_η^{1−η}|D_n| ≤ 1/(24(nη)³) for 0 < η < ½.
*Proof.* |D_n(y)| = n^{−3}(sin πny/sin πy)⁴ ≤ m(2|y|) for |y| ≤ ½, where m(s) = min{n, n^{−3}s^{−4}}. So ∫_0^1|D_n| ≤ ∫_0^∞m = 1+1/3, and |D_n|² ≤ n|D_n|.
As |sin πy| ≤ π|y|, the integral in (b) is at most (π/2)∫_0^∞s·m(s)ds = (π/2)(1/(2n)+1/(2n)). The integral in (c) is at most ∫_{2η}^∞n^{−3}s^{−4}ds. ∎

**Lemma 2.** Let L ≥ 2 be even, n ≥ 1, 0 < a ≤ ½, P = L+1−a and h(t) = Σ_{i=0}^{4n−4}Σ_{l=0}^{L−1}(−1)^{i+l}c_ie((iP+l)t).
(a) The (4n−3)L frequencies are different, the gaps are 1 or 2−a, and the sum of the moduli of the coefficients is nL.
(b) h = u+v on I with ∫_I|u|² ≤ 4n and ∫_I|v| ≤ 9[(a+1/n)log L+(na)^{−3}].
*Proof.* (a) (i+1)P − (iP+L−1) = 2−a. (b) Let t = τ−½, 0 ≤ τ ≤ 1, y = Pτ+a/2, E(τ) = Σ_{l<L}e(lτ). As L is even, e(−(iP+l)/2) = (−1)^{i+l}e(ia/2),
so h(t) = D_n(y)E(τ). Let E = E′+E″ with |E′| = min{|E|,π/2}, |E″| = max{|E|−π/2,0}; u = D_n(y)E′, v = D_n(y)E″.
*u:* ∫_I|u|² ≤ (π²/4)P^{−1}∫_{a/2}^{a/2+L+1}|D_n|² ≤ (π²/4)·((L+1)/(L+½))·(4n/3) ≤ (2π²/5)n < 4n.
*v:* P(1−τ)+a/2 = (L+1)−(Pτ+a/2), so |v| is even in t, and ∫_I|v| is twice the integral over 0 ≤ τ ≤ ½.
For 0 ≤ τ ≤ 1/(2P): |E″| ≤ L ≤ P and a/2 ≤ y ≤ a/2+½ ≤ 1−a/2, so by Lemma 1(c) this part is at most ∫_{a/2}^{1−a/2}|D_n| ≤ 1/(3(na)³).
For 1/(2P) ≤ τ ≤ ½: |E(τ)| = |sin πLτ|/sin πτ, sin πτ ≥ 2τ and Lτ = y−a/2−(1−a)τ. So |sin πLτ| ≤ |sin πy|+πa/2+πτ and |E″| ≤ (|sin πy|+πa/2)/(2τ).
On [(m−½)/P,(m+½)/P] we have 1/(2τ) ≤ P/(2m−1), and y runs over an interval of length 1. By Lemma 1 the integral over it is at most
(2m−1)^{−1}(π/(2n)+(πa/2)(4/3)) ≤ (2π/3)(a+1/n)/(2m−1). The intervals with 1 ≤ m ≤ L/2 cover [1/(2P),½], and Σ_{m≤L/2}1/(2m−1) ≤ 1+½log L ≤ 2log L
(for L = 2 the sum is 1 < 2log 2). Together ∫_I|v| ≤ 2[1/(3(na)³)+(4π/3)(a+1/n)log L]. ∎

**Proof of the theorem.** Let 0 < α ≤ ½ be rational and K ≥ 3. For k = 1, …, K let L_k = 2^k, a_k = α/k, n_k = ⌈k/α²⌉, P_k = L_k+1−a_k, and let
h_k = u_k+v_k be as in Lemma 2. Let R_1 = 0, R_{k+1} = R_k+(4n_k−4)P_k+L_k and f(t) = Σ_kσ_kn_k^{−1}e(R_kt)h_k(t) with signs σ_k = ±1.
*Frequencies.* Those of the k-th block have the smallest element R_k and the largest element R_{k+1}−1. So all gaps are 1 or 2−a_k. Everything is rational, and the coefficients are real.
*Right-hand side.* Let M = Σ_{k≤K}1/n_k. As k/α² ≤ n_k ≤ 2k/α², M ≥ (α²/2)log K. The first k blocks have at most Σ_{j≤k}4n_jL_j < 8n_kL_k elements,
and the moduli of the coefficients of the k-th block of f add up to L_k. So W := Σ|a_λ|/rank(λ) ≥ Σ_kL_k/(8n_kL_k) = M/8.
*Left-hand side.* log L_k ≤ k, (a_k+1/n_k)k ≤ α+α² ≤ 3α/2 and n_ka_k ≥ 1/α, so (n_ka_k)^{−3} ≤ α³ ≤ α/4. So Σ_kn_k^{−1}∫_I|v_k| ≤ 9·(7/4)αM ≤ 16αM.
The mean of ∫_I|Σ_kσ_kn_k^{−1}e(R_kt)u_k|²dt over the 2^K choices of the signs is Σ_kn_k^{−2}∫_I|u_k|² ≤ 4M. So for some signs
∫_I|Σ_kσ_kn_k^{−1}e(R_kt)u_k|dt ≤ 2M^{1/2}. Together ∫_I|f| ≤ 2M^{1/2}+16αM and
  ∫_I|f|/W ≤ 16M^{−1/2}+128α ≤ 23α^{−1}(log K)^{−1/2}+128α.
First choose α small, then K large. *Rate:* take α rational with ¼(log K)^{−1/4} ≤ α ≤ ½(log K)^{−1/4}; the quotient is at most 160(log K)^{−1/4}, and there are fewer than
8n_KL_K ≤ 16Kα^{−2}2^K ≤ 2^{C′K} frequencies. For given N take the largest K with 2^{C′K} ≤ N and add zero coefficients; bounded N are trivial. ∎

**Corollary (Δ ↓ 1).** c(Δ) ≤ C(log log(1/(Δ−1)))^{−1/4} for 1 < Δ ≤ 1+1/20. *Proof.* |f| ≤ Σ_kL_k < 2^{K+1} on ℝ. If Δ−1 ≤ 2^{−K−1}, the integral over the centred interval of
length Δ is at most ∫_I|f|+1, and 1/W ≤ 8/M ≤ 16/(α²log K) ≤ 256(log K)^{−1/2}. Take the largest K with 2^{−K−1} ≥ Δ−1 (so K ≥ 3). ∎

**Corollary (one sequence).** There are rational λ_1 < λ_2 < … with 1 ≤ λ_{j+1}−λ_j < 2 and real a_j with Σ|a_j|/j = ∞ such that a subsequence of the partial sums
of Σa_je(λ_jt) converges in L¹(I). So for this sequence the inequality fails with every constant.
*Proof.* Suppose that N_0 frequencies are already chosen. Take only the blocks k_0 ≤ k ≤ K with 2^{k_0} ≥ N_0, placed directly above them. The ranks in the k-th block are at most
N_0+8n_kL_k ≤ 9n_kL_k, so W ≥ M/9 with M = Σ_{k_0≤k≤K}1/n_k, and M → ∞ as K → ∞. As above the quotient is at most 18M^{−1/2}+144α. For ν = 1, 2, … choose in this way
α, k_0, K and signs such that the new sum f_ν has a quotient ≤ 2^{−ν}, and multiply f_ν by a positive number such that its part of Σ|a_j|/j is 1. Then Σ_ν∫_I|f_ν| < ∞. ∎

Tested numerically (evidence only): Lemma 2(b) for L ≤ 8192, n ≤ 80, a ≥ 0.01; the largest quotients left side/right side are 0.40 and 0.054.
