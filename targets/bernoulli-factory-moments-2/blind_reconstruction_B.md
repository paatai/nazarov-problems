Curated by Paata Ivanisvili

# Blind reconstruction B: which functions have a Bernoulli factory with a bounded α-moment (N186)

Statements: `blind_statements_A.md`, md5 67b6acae508250371b07793505cf94e4. Started 22 December 2026, 07:14 PT.
FIRST VERSION, 08:29 PT. Final version due 10:00 PT.

## 1. Verdicts and disclosure

| Statement | Verdict | Level | Where |
|---|---|---|---|
| Theorem 1: (∂) is necessary for (P), hence for (U) | VALID, own proof | 1 | Section 3 |
| Theorem 1, 1 ⇒ 2 (both versions) | VALID, own complete proof | 1 | Section 3 |
| Theorem 1, 2 ⇒ 3 and 2 ⇒ 4, for every c > 0 (both versions) | VALID, own complete proof | 1 | Section 4 |
| Theorem 1, 3 ⇔ 4 | VALID up to a change of c by a factor √2; for one fixed c it needs the full theorem | 1 | Section 4 |
| Theorem 1, 3 (or 4) with one fixed c ⇒ 1 | NOT RECONSTRUCTED YET (in progress, level 2) | 2 | Section 5 |
| Theorem 2 | NOT EXAMINED YET | – | – |
| Corollaries A–F | NOT EXAMINED YET by this reader | – | – |

Files read: `RULES_BLIND2.md`, `blind_statements_A.md`, `paper/factory-moments/main.tex` (allowed older paper: Sections 1, 2, 8). At 08:22 PT, after the 60 minutes of level 1 and after the necessity proof had been written down (file `code_blind_B/part1_necessity.md`, saved 08:13 PT), I opened `blind_hints_A.md` (md5 9f416fb09e7b8242a067a3284ceb71fb). The necessity proof does not use the hints: its key step (Proposition 3) is a second moment argument with likelihood ratios, different from hint H2/H5. No other file of the target folder was opened. The shell of the machine did not start for a while around 08:00 PT.

## 2. Notation and elementary facts

d(x,y) = |ϑ(x) − ϑ(y)|, v(p) = p(1−p). C, c' are positive constants that may change. S_n = ε_1+…+ε_n. For a rule T: M_n(p) = P_p(T>n).

**(2.1)** From x − y = sin(ϑ(x)−ϑ(y)) sin(ϑ(x)+ϑ(y)) and sin 2ϑ(y) = 2√v(y):
|x−y| ≤ d(2√v(y) + d), |√v(x) − √v(y)| ≤ d, and |x−y| ≥ (4/π²) d·max{d, √v(y)} (d = d(x,y)).
(For the last one put a = ϑ(x), b = ϑ(y). Then a+b ≥ |a−b| and π−(a+b) ≥ |a−b|, so sin(a+b) ≥ sin d ≥ 2d/π; also sin(a+b) ≥ (2/π)min{b, π/2−b} ≥ (2/π)√v(y).)
Hence for A ≥ 1: |x−y| ≤ AΔ_n(y) ⇒ d ≤ 3A n^{−1/2}, and d ≤ A n^{−1/2} ⇒ |x−y| ≤ 3A²Δ_n(y).

**(2.2)** (elementary, `paper/factory-moments`, Lemma 2.1) Δ_n(p) ≤ √(k/n) Δ_k(p) for k ≤ n; Δ_n(x) ≤ Δ_n(p)+|x−p|; Δ_n(p) ≤ 2(1+|x−p|/Δ_n(p))Δ_n(x).

**(2.3)** (moments) E_pN^α ≍ 1-terms + Σ_{n∈𝔻} n^α P_p(N>n): precisely Σ_{n∈𝔻} n^αP_p(N>n) ≤ C(α)E_pN^α and E_pN^α ≤ 1 + C(α)Σ_{n∈𝔻}n^αP_p(N>n), because P_p(N>n) is nonincreasing in n.

**Lemma 1 (Cauchy estimate).** Let a(x) = Σ_k a_k C(K,k) x^k(1−x)^{K−k} with all a_k ≥ 0. For x ∈ [0,1], r ≥ 0
|a^{(r)}(x)| ≤ 8·r!·Δ_K(x)^{−r}·sup{a(x') : x' ∈ [0,1], |x'−x| ≤ 3Δ_K(x)}.

*Proof.* Let ρ = Δ_K(x), ζ = x+w complex, |w| ≤ ρ, σ = |ζ|+|1−ζ| ≥ 1, x' = |ζ|/σ ∈ [0,1]. Then |a(ζ)| ≤ Σ a_kC(K,k)|ζ|^k|1−ζ|^{K−k} = σ^K a(x'). If ρ = 1/K, then σ ≤ 1+2/K, σ^K ≤ e² and |x'−x| ≤ ρ+(σ−1) ≤ 3ρ. If ρ = √(v(x)/K) ≥ 1/K, then Kv(x) ≥ 1, ρ ≤ v(x) ≤ min{x,1−x}, and |x+w| ≤ x+Re w+|w|²/(2x), |1−x−w| ≤ 1−x−Re w+|w|²/(2(1−x)). So σ ≤ 1+|w|²/(2v(x)) ≤ 1+1/(2K), σ^K ≤ e^{1/2}, and |x'−x| ≤ ρ + x(σ−1) ≤ ρ+ρ²/(2(1−x)) ≤ 3ρ/2. Cauchy's formula on |w| = ρ gives the claim. ∎

**Lemma 2 (comparison of neighbouring points for an arbitrary rule).** Let R be a rule, τ_n(p) = P_p(R>n), A ≥ 3, β > 0. There is C = C(A,β) with the following property. Let n ∈ 𝔻, nv(p) ≥ 1, d(x,p) ≤ An^{−1/2}, and let n_* be the least element of 𝔻 with n_*v(p) ≥ 1. Then
τ_n(x) ≤ C( Σ_{j≥0, 2^{−j}nv(p)≥1} 2^{−βj}τ_{n2^{−j}}(p) + (nv(p))^{−β} sup_{[0,1]}τ_{n_*} ).

*Proof.* Let L_n = dP_x/dP_p on 𝓕_n, a product of the factors ℓ_i = 1+(x−p)(ε_i−p)/v(p). By (2.1) |x−p| ≤ 3A²√(v(p)/n), so |x−p|/v(p) ≤ 3A². Let n' = 2^{−J}n with n'v(p) ≥ 1. By Cauchy–Schwarz and {R>n} ⊂ {R>n'}
 τ_n(x)² = (E_p1_{R>n}L_n)² ≤ τ_n(p)·E_p[1_{R>n'}L_n²] = τ_n(p) κ^{n−n'}E_p[1_{R>n'}L_{n'}²] = τ_n(p)κ^nτ_{n'}(x_2),
where κ = E_pℓ² = 1+(x−p)²/v(p) and x_2 = E_p[εℓ²]/κ: on 𝓕_{n'} the measure κ^{−n'}L_{n'}²dP_p is P_{x_2}. Here κ^n ≤ e^{9A⁴}, and |x_2−p| = |E_p(ε−p)ℓ²|/κ ≤ 2|x−p|+|x−p|²/v(p) ≤ 5A²|x−p| ≤ 15A⁴2^{−J/2}√(v(p)/n'). Fix J with 2^{J/2} ≥ 15A⁴. Then |x_2−p| ≤ Δ_{n'}(p), so d(x_2,p) ≤ 3n'^{−1/2} ≤ An'^{−1/2}. With m_n := sup{τ_n(x): d(x,p) ≤ An^{−1/2}} and 2√(ab) ≤ a/η+ηb we get, for η = 2^{−βJ}e^{−9A⁴},
 m_n ≤ η^{−1}τ_n(p)+2^{−βJ}m_{2^{−J}n}, if 2^{−J}nv(p) ≥ 1.
Iterate until 2^{−(I+1)J}nv(p) < 1. The last remainder is 2^{−βJI}m_{n_1} with n_1 = 2^{−IJ}n ≥ n_*, n_1v(p) < 2^J, so 2^{−βJI} ≤ 2^{βJ}(nv(p))^{−β}, and m_{n_1} ≤ sup τ_{n_*}. ∎

## 3. Necessity, first half: 1 ⇒ 2

**(∂).** Run the factory with the all-tails sequence and with the tosses of the x-coin, with the same auxiliary randomness. Let N⁰ be the stopping time in the first run; its law is the law of N under P_0. The two runs agree unless one of the first N⁰ tosses of the x-coin is a head. So |f(x)−f(0)| ≤ E min{1, xN⁰}. If α ≥ 1 this is ≤ xE_0N. If α < 1, Σ_{n∈𝔻}n^αω_0(1/n) ≤ E Σ_{n∈𝔻}n^αmin{1,N⁰/n} ≤ C E_0N^α. The end point 1 is symmetric. ∎ (Only E_0N^α, E_1N^α < ∞ is used.)

**The rule T.** Let N, Y be the factory, τ_n(p) = P_p(N>n). Fix γ with α < γ < (q+1)/2. Uniform version: a_n = n^{−α} for n ∈ 𝔻; then τ_n ≤ C_0a_n on [0,1]. Pointwise version: a_n = 1, C_0 = 1. Put a_t = a_{2^l} for 2^l ≤ t < 2^{l+1}. In both cases a is nonincreasing, a_1 = 1 and a_n ≤ 2^αa_{2n}.
Let R be the rule with {R>n} = {S_{2^l} ∈ {0,2^l}, U ≤ a_{2^l}} for 2^l ≤ n < 2^{l+1} (R>0 always), U uniform on [0,1] and independent of everything; so ρ_n(p) := P_p(R>n) = a_n(p^n+(1−p)^n) for n ∈ 𝔻, ρ_0 = 1.
Choose j ≥ 0 with probability w_j = (1−2^{−γ})2^{−γj} and, with probability ½ each, T = 2^jN or T = 2^jR. This is a rule ({2^jN ≤ n} = {N ≤ ⌊n2^{−j}⌋} ∈ 𝓕_n), finite for p ∈ (0,1), and
 M_n(p) = ½Σ_jw_j[τ_{⌊n2^{−j}⌋}(p)+ρ_{⌊n2^{−j}⌋}(p)].

*T is regular.* M_1 ≥ ½w_0. Shifting j by one gives M_{2n} ≥ 2^{−γ}M_n. For the regularity in p first note a lower bound:
(3.1) M_n(p) ≥ c'a_n if nv(p) ≤ 1; M_n(p) ≥ c'(nv(p))^{−γ}a_{1/v(p)} if nv(p) ≥ 1.
(Take the least j with n2^{−j}v(p) ≤ 1 and use ρ_k(p) ≥ a_k4^{−2kv(p)} for k = n2^{−j}.)
Let |x−p| ≤ AΔ_n(p); then d(x,p) ≤ A_1n^{−1/2}, A_1 = 3A. Consider the terms of M_n(x) with k = n2^{−j}. (i) k < 1: τ_0, ρ_0 do not depend on the point. (ii) k ≥ 1, kv(p) ≥ 1: apply Lemma 2 to N and to R at level k with A_1 and β = 2γ; sup τ_{n_*}, sup ρ_{n_*} ≤ Ca_{1/v(p)}. Summing over j with the weights 2^{−γj}, the first sum in Lemma 2 gives at most CΣ_l2^{−γl}(τ+ρ)_{n2^{−l}}(p) ≤ CM_n(p), and the second gives at most CΣ_{j: n2^{−j}v(p)≥1}2^{−γj}(n2^{−j}v(p))^{−2γ}a_{1/v(p)} ≤ C(nv(p))^{−γ}a_{1/v(p)} ≤ CM_n(p). (iii) k ≥ 1, kv(p) < 1: τ_k(x)+ρ_k(x) ≤ Ca_k, and since a_{n2^{−j}} grows at most like 2^{αj} and γ > α, the sum over these j is at most C2^{−γj_0}a_{n2^{−j_0}}, j_0 the least such j. If j_0 = 0 this is Ca_n, and nv(p) < 1. If j_0 ≥ 1, then 2^{−j_0} ≤ (nv(p))^{−1} and a_{n2^{−j_0}} ≤ 2^αa_{1/v(p)}. In both cases (3.1) gives ≤ CM_n(p). ∎

*Moments of T.* The terms with 2^j > n contribute at most CΣ_{n∈𝔻}n^{α−γ} ≤ C. The other terms with N contribute at most Σ_jw_j2^{αj}Σ_{k∈𝔻}k^ατ_k(p) ≤ C E_pN^α. The terms with R contribute at most Σ_jw_j2^{αj}Σ_{k∈𝔻, 2^jkv(p)≥1}k^αρ_k(p). Pointwise version: finite for p ∈ (0,1), since Σ_kk^αρ_k(p) < ∞. Uniform version: k^αρ_k(p) = p^k+(1−p)^k ≤ 2e^{−kv(p)}; the k ≥ 1/v(p) contribute at most C, and for k < 1/v(p) the sum over 2^j ≥ 1/(kv(p)) is at most C(kv(p))^{γ−α}, which is summable over k ∈ 𝔻, k < 1/v(p), with a bound independent of p.

*b_n(f;p) ≤ C M_n(p).* Let g_k(x) = P_x(N ≤ k, Y = 1), δ_k = g_{2k}−g_k = P_x(k<N≤2k, Y=1). g_k is a polynomial of degree ≤ k, δ_k has nonnegative Bernstein coefficients in degree 2k, 0 ≤ δ_k ≤ τ_k and 0 ≤ f−g_n ≤ τ_n on [0,1]. Let P be the Taylor polynomial of degree q of g_n at p. For x ∈ I_n(p): |f−g_n|(x) ≤ τ_n(x) ≤ CM_n(x) ≤ CM_n(p). Further g_n = g_1+Σ_{k∈𝔻,k<n}δ_k. By Lemma 1 (K = 2k), (2.2) and regularity, the Taylor remainder of δ_k on I_n(p) is at most
 CΔ_n(p)^{q+1}Δ_{2k}(p)^{−(q+1)}sup{τ_k(x'): |x'−p| ≤ 7Δ_{2k}(p)} ≤ C(k/n)^{(q+1)/2}M_k(p) ≤ C(k/n)^{(q+1)/2−γ}M_n(p),
summable over k since γ < (q+1)/2. The Taylor remainder of g_1 (degree ≤ 1, |g_1'| ≤ 1) vanishes if q ≥ 1; if q = 0 it is ≤ Δ_n(p) ≤ n^{−1/2} ≤ n^{−γ} ≤ CM_n(p), since M_n ≥ 2^{−γlog_2 n}M_1. ∎

## 4. Necessity, second half: 2 ⇒ 3 and 4, for every c > 0

**Proposition 3 (widths of a regular rule).** Let T be regular. There are c_0 ∈ (0,1), λ < ∞, depending only on the constants of regularity, such that for every (m,y) ∈ 𝒬 the numbers
 r(n) = r_{m,y}(n) = sup{r ≥ 0: M_n(p) ≥ c_0M_m(y) for all p with nv(p) ≥ 1, d(p,y) ≤ rn^{−1/2}} ∈ [0,∞], n ∈ 𝔻, 1/v(y) ≤ n ≤ m,
satisfy Σ_n exp(−λr(n)²) ≤ 1/8.

*Proof.* Put τ = M_m(y) > 0 and v = v(y). If r(n) < ∞ choose p_n with nv(p_n) ≥ 1, d(p_n,y) ≤ (r(n)+1)n^{−1/2}, M_n(p_n) < c_0τ. Say that n is in group i ≥ 0 if 2^iτ ≤ M_n(y) < 2^{i+1}τ; every n ≤ m is in one group.

(a) *If n is in group i, then (r(n)+1)^{2γ} ≥ c'2^i/c_0.* Let R = r(n)+1 and let l ≥ 0 be the least integer with 2^l ≥ R, k = max{1, 4^{−l}n}. Then d(p_n,y) ≤ 2k^{−1/2} (for k = 1 use d ≤ π/2). By regularity 2^iτ ≤ M_n(y) ≤ M_k(y) ≤ CM_k(p_n) ≤ C(n/k)^γM_n(p_n) ≤ C(2R)^{2γ}c_0τ.

(b) *Let c_0 ≤ 1/16. For every i and every integer ν ≥ 1 the set 𝒮 of all n in group i with ν−1 ≤ r(n) < ν has at most exp(C_2ν²) elements*, C_2 independent of i, ν, c_0, (m,y).
Let k_0, k_1 be the least and the largest element of 𝒮. Then P_y(T>k_1) > ½P_y(T>k_0).
 *Tightness at time k_0.* Let k = k_0, D = S_k−ky, h = ½√(v/k), x_± = y±h, L^± = dP_{x_±}/dP_y on 𝓕_k. As kv ≥ 1, the numbers t_i = h(ε_i−y)/v are at most ½ in absolute value. With log(1+t) ≥ t−t² and Σ_{i≤k}(ε_i−y)² = kv+(1−2y)D we get log L^± ≥ ±D/(2√(kv))−¼−|D|/(4√(kv)), so L^++L^− ≥ e^{−1/4}exp(|D|/(4√(kv))). By regularity E_y[1_{T>k}(L^++L^−)] = M_k(x_+)+M_k(x_−) ≤ CM_k(y). So there is B, depending only on the regularity constants, with P_y(|S_{k_0}−k_0y| > B√(k_0v) | T>k_0) ≤ 1/16.
 *Second moments.* Let H = (C_3(ν+1))⁴ with a large C_3 = C_3(B), 𝒩 = ⌈64e^{9(ν+1)²}⌉. If #𝒮 > (𝒩+1)(2+log_2H), then there are n_1 < … < n_𝒩 in 𝒮 with n_1 ≥ Hk_0 and n_{l+1} ≥ Hn_l. Put θ_l = p_{n_l}−y. As n_l ≥ Hk_0 ≥ (ν+1)²/v, we have d(p_{n_l},y) ≤ (ν+1)n_l^{−1/2} ≤ √v and by (2.1) |θ_l| ≤ 3(ν+1)√(v/n_l). Let L_l = dP_{p_{n_l}}/dP_y on 𝓕_{n_l}, L_l = L_l⁰L_l¹, where L_l⁰ collects the tosses up to k_0 and L_l¹ = Π_{k_0<i≤n_l}(1+θ_l(ε_i−y)/v). The L_l¹ are independent of 𝓕_{k_0}, E_yL_l¹ = 1, and
 E_y[L_l¹L_{l'}¹] = (1+θ_lθ_{l'}/v)^{n_l−k_0} ≤ exp(9(ν+1)²√(n_l/n_{l'})) for l ≤ l'.
So the variance of 𝒩^{−1}Σ_lL_l¹ is at most 𝒩^{−1}e^{9(ν+1)²}+exp(9(ν+1)²H^{−1/2})−1 ≤ 1/32, and P_y(𝒩^{−1}ΣL_l¹ < ½) ≤ 1/8. On {|S_{k_0}−k_0y| ≤ B√(k_0v)}, again by log(1+t) ≥ t−t², log L_l⁰ ≥ −3(ν+1)BH^{−1/2}−9(ν+1)²(1+B)H^{−1} ≥ −log 2. So Λ := 𝒩^{−1}Σ_lL_l ≥ ¼ outside an event of P_y(·|T>k_0)-probability at most 1/16+1/8 < ¼, and
 E_y[1_{T>k_1}Λ] ≥ ¼(½−¼)P_y(T>k_0) ≥ τ/16.
But E_y[1_{T>k_1}L_l] ≤ E_y[1_{T>n_l}L_l] = M_{n_l}(p_{n_l}) < c_0τ ≤ τ/16 for every l, a contradiction. So #𝒮 ≤ (𝒩+1)(2+log_2H) ≤ e^{C_2ν²}.

(c) *End.* Let ν_i be the least integer ν ≥ 1 with (ν+1)^{2γ} ≥ c'2^i/c_0. By (a) and (b), Σ_ne^{−λr(n)²} ≤ Σ_iΣ_{ν≥ν_i}e^{C_2ν²−λ(ν−1)²}. Let λ = 8C_2+8 and let c_0 be so small that ν_0 ≥ 2. Then the exponent is at most −2ν², and the double sum is at most 2Σ_ie^{−2ν_i²}, which is ≤ 1/8 if c_0 is small, because ν_i+1 ≥ (c'2^i/c_0)^{1/(2γ)}. ∎

**Proof of 2 ⇒ 3 for a given c > 0.** Let T be the rule in 2, c_0, λ as in Proposition 3, K ∈ 𝔻 with K > c²λ. Let (m,y) ∈ 𝒬, n ∈ 𝔻, 1/v(y) ≤ n ≤ m.
- If n ≥ K/v(y), put s_{m,y}(n) = min{λ^{1/2}r_{m/K,y}(n/K), 8+log_2n}; it is positive.
- If n < K/v(y), put s_{m,y}(n) = s_*, where (1+log_2K)e^{−s_*²} ≤ 1/16.
The sum of the exp(−s_{m,y}(n)²) is at most 1/8+Σ_{l≥0}e^{−(8+l)²}+1/16 < 1/4.
Let nv(p) ≥ 1, d(y,p) ≤ cs_{m,y}(n)n^{−1/2}. Claim: M_m(y) ≤ CM_n(p), C independent of m, n, y, p. In the second case this is regularity and M_m(y) ≤ M_n(y). In the first case d(y,p) < r_{m/K,y}(n/K)(n/K)^{−1/2} because cλ^{1/2} < K^{1/2}. If (n/K)v(p) ≥ 1, then M_{n/K}(p) ≥ c_0M_{m/K}(y). If (n/K)v(p) < 1, let p' be the point nearest to p between p and y with v(p') = K/n ≤ v(y); p and p' lie on the same side of ½ and within 2K/n of the same end point, so |p−p'| ≤ 2Δ_{n/K}(p), and M_{n/K}(p) ≥ c'M_{n/K}(p') ≥ c'c_0M_{m/K}(y). Finally M_n(p) ≥ K^{−γ}M_{n/K}(p) and M_{m/K}(y) ≥ M_m(y).
Hence b_m(f;y) ≤ CM_m(y) ≤ CM_n(p) for all (m,y) that occur in W_n(p), that is, W_n(p) ≤ CP_p(T>n) for all (n,p) ∈ 𝒬. This gives both versions of 3. ∎

**3 for √2c ⇒ 4 for c.** Let π_{m,y} number the n in the order of decreasing exp(−s_{m,y}(n)²). If π(n) = k, then k·exp(−s(n)²) ≤ ¼, so s(n)² ≥ log(4k) ≥ ½log(4+k). Hence U_n with c is at most W_n with √2c. ∎
**4 for c ⇒ 3 for c/√2.** Put s(n)² = 2log(4+π(n)); Σe^{−s(n)²} ≤ Σ_{k≥5}k^{−2} < 1/4.5. ∎
So 1 ⇒ 2 ⇒ 3 ⇒ 4, with every constant c > 0, and for the converse it is enough to prove: 3 for one c > 0 ⇒ 1.

## 5. Sufficiency, 3 ⇒ 1 (level 2): state of the work

NOT RECONSTRUCTED YET. What is settled and what is missing:

(S1) *A rule from the widths* (hint H8). For the rule T̂ = λ' min{k ∈ 𝔻 : w_k(X_{λ'k}) < Θ} the proof is complete up to the properties of the function a(p) from the end points (S3): for large λ', P_y(T̂>n) ≥ c·min{v(y)^β, b_n(f;y)/a(y)} by a union bound (the source (n,y) is seen along the whole path with probability ≥ ½, because Σ_j2exp(−λ'c²s_j²/4) and Σ_{j≥1/v}2exp(−λ'jv/256) are small), and a(p)Σn^αP_p(T̂>n) ≤ C(1+Σn^αW_n(p)) because a source seen from X_{λ'j} but not from p at scale j is seen from p at the scale j·c'²/D², D = √j·d(X_{λ'j},p), and D has Gaussian tails.
(S2) *Regularization of T̂*: Section 3 of this report (the same construction as in 1 ⇒ 2).
(S3) *End points* (hint H7): toss once, wait for the other symbol with a killing time, reduce to a function g on (0,1). Partly done.
(S4) *Main gap*: given a regular rule T with b_n(g;p) ≤ CP_p(T>n), construct a factory for g with P(N>Cn) ≤ CP_p(T>n) (hint H6). Idea under work: approximants that are updated only when P_{X}(T>k) at the observed frequency X falls below the next level B^{−i}, so that each change of the approximant (≤ CB^{−i}) is paid by the drop of the barrier from C'B^{−i} to C'B^{−i−1}.
