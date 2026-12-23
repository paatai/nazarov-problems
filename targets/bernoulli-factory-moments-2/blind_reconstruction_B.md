Curated by Paata Ivanisvili

# Blind reconstruction B: which functions have a Bernoulli factory with a bounded α-moment (N186)

Statements: `blind_statements_A.md`, md5 67b6acae508250371b07793505cf94e4. Started 22 December 2026, 07:14 PT.
FINAL VERSION, 09:23 PT (first version 08:29 PT).

## 1. Verdicts and disclosure

| Statement | Verdict | Level | Where |
|---|---|---|---|
| Theorem 1: (∂) is necessary for (P), hence for (U) | VALID, own proof | 1 | Section 3 |
| Theorem 1, 1 ⇒ 2 (both versions) | VALID, own complete proof | 1 | Section 3 |
| Theorem 1, 2 ⇒ 3 and 2 ⇒ 4, for every c > 0 (both versions) | VALID, own complete proof | 1 | Section 4 |
| Theorem 1, 3 ⇔ 4 | VALID (level 1 up to a factor √2 in c; for one fixed c through 3 ⇒ 2) | 1 / 2 | Sections 4, 5.1 |
| Theorem 1, 3 ⇒ 2 (one c > 0, both versions) | VALID, own complete proof | 2 | Section 5.1 |
| Theorem 1, 3 ⇒ 1 for one c > 0 (both versions), hence 2 ⇒ 1 and 4 ⇒ 1 | VALID, own complete proof (Proposition 5; end points: Section 5.3) | 2 | Sections 5.2, 5.3 |
| **Theorem 1 as stated, for every fixed c > 0** | **VALID** | 1 for the necessity, 2 for the sufficiency | Sections 3–5 |
| Theorem 2 | VALID, complete proof from 1 ⇒ 3 (necessity) | 2 (uses hint H10) | Section 6 |
| Corollaries A, B; first part of C | VALID (immediate from Theorem 1) | 2 | Section 5.4 |
| Corollary C (last sentence), D, E, F | NOT EXAMINED by this reader | – | – |

Files read: `RULES_BLIND2.md`, `blind_statements_A.md`, `paper/factory-moments/main.tex` (allowed older paper: Sections 1, 2, 8). At 08:22 PT, after the 60 minutes of level 1 and after the necessity proof had been written down (saved 08:13 PT; later only small corrections, which do not use the hints), I opened `blind_hints_A.md` (md5 9f416fb09e7b8242a067a3284ceb71fb). The necessity proof (Sections 3 and 4, level 1) does not use the hints: its key step (Proposition 3) is a second moment argument with likelihood ratios, different from hints H2 and H5. The use of the hints in Sections 5 and 6 is stated there. No other file of the target folder was opened. The shell of the machine did not start for a while around 08:00 PT.

## 2. Notation and elementary facts

d(x,y) = |ϑ(x) − ϑ(y)|, v(p) = p(1−p). C, c' are positive constants that may change. S_n = ε_1+…+ε_n. For a rule T: M_n(p) = P_p(T>n).

**(2.1)** From x − y = sin(ϑ(x)−ϑ(y)) sin(ϑ(x)+ϑ(y)) and sin 2ϑ(y) = 2√v(y):
|x−y| ≤ d(2√v(y) + d), |√v(x) − √v(y)| ≤ d, and |x−y| ≥ (4/π²) d·max{d, √v(y)} (d = d(x,y)).
(For the last one put a = ϑ(x), b = ϑ(y). Then a+b ≥ |a−b| and π−(a+b) ≥ |a−b|, so sin(a+b) ≥ sin d ≥ 2d/π; also sin(a+b) ≥ (2/π)min{b, π/2−b} ≥ (2/π)√v(y).)
Hence for A ≥ 1: |x−y| ≤ AΔ_n(y) ⇒ d ≤ 3A n^{−1/2}, and d ≤ A n^{−1/2} ⇒ |x−y| ≤ 3A²Δ_n(y).

**(2.2)** (elementary, `paper/factory-moments`, Lemma 2.1) Δ_n(p) ≤ √(k/n) Δ_k(p) for k ≤ n; Δ_n(x) ≤ Δ_n(p)+|x−p|; Δ_n(p) ≤ 2(1+|x−p|/Δ_n(p))Δ_n(x).

**(2.3)** (moments) Σ_{n∈𝔻} n^αP_p(N>n) ≤ C(α)E_pN^α and E_pN^α ≤ 1 + C(α)Σ_{n∈𝔻}n^αP_p(N>n), because P_p(N>n) is nonincreasing in n.

**Lemma 1 (Cauchy estimate).** Let a(x) = Σ_k a_k C(K,k) x^k(1−x)^{K−k} with all a_k ≥ 0. For x ∈ [0,1], r ≥ 0
|a^{(r)}(x)| ≤ 8·r!·Δ_K(x)^{−r}·sup{a(x') : x' ∈ [0,1], |x'−x| ≤ 3Δ_K(x)}.

*Proof.* Let ρ = Δ_K(x), ζ = x+w complex, |w| ≤ ρ, σ = |ζ|+|1−ζ| ≥ 1, x' = |ζ|/σ ∈ [0,1]. Then |a(ζ)| ≤ Σ a_kC(K,k)|ζ|^k|1−ζ|^{K−k} = σ^K a(x'). If ρ = 1/K, then σ ≤ 1+2/K, σ^K ≤ e² and |x'−x| ≤ ρ+(σ−1) ≤ 3ρ. If ρ = √(v(x)/K) ≥ 1/K, then Kv(x) ≥ 1, ρ ≤ v(x) ≤ min{x,1−x}, and |x+w| ≤ x+Re w+|w|²/(2x), |1−x−w| ≤ 1−x−Re w+|w|²/(2(1−x)). So σ ≤ 1+|w|²/(2v(x)) ≤ 1+1/(2K), σ^K ≤ e^{1/2}, and |x'−x| ≤ ρ + x(σ−1) ≤ ρ+ρ²/(2(1−x)) ≤ 3ρ/2. Cauchy's formula on |w| = ρ gives the claim. ∎

**Lemma 2 (comparison of neighbouring points for an arbitrary rule).** Let R be a rule, τ_n(p) = P_p(R>n), A ≥ 3, β > 0. There is C = C(A,β) with the following property. Let n ∈ 𝔻, nv(p) ≥ 1, d(x,p) ≤ An^{−1/2}, and let n_* be the least element of 𝔻 with n_*v(p) ≥ 1. Then
τ_n(x) ≤ C( Σ_{j≥0, 2^{−j}nv(p)≥1} 2^{−βj}τ_{n2^{−j}}(p) + (nv(p))^{−β} sup{τ_{n_*}(x') : x' ∈ [0,1], d(x',p) ≤ An_*^{−1/2}} ).

*Proof.* Let L_n = dP_x/dP_p on 𝓕_n, a product of the factors ℓ_i = 1+(x−p)(ε_i−p)/v(p). By (2.1) |x−p| ≤ 3A²√(v(p)/n), so |x−p|/v(p) ≤ 3A². Let n' = 2^{−J}n with n'v(p) ≥ 1. By Cauchy–Schwarz and {R>n} ⊂ {R>n'}
 τ_n(x)² = (E_p1_{R>n}L_n)² ≤ τ_n(p)·E_p[1_{R>n'}L_n²] = τ_n(p) κ^{n−n'}E_p[1_{R>n'}L_{n'}²] = τ_n(p)κ^nτ_{n'}(x_2),
where κ = E_pℓ² = 1+(x−p)²/v(p) and x_2 = E_p[εℓ²]/κ: on 𝓕_{n'} the measure κ^{−n'}L_{n'}²dP_p is P_{x_2}. Here κ^n ≤ e^{9A⁴}, and |x_2−p| = |E_p(ε−p)ℓ²|/κ ≤ 2|x−p|+|x−p|²/v(p) ≤ 5A²|x−p| ≤ 15A⁴2^{−J/2}√(v(p)/n'). Fix J with 2^{J/2} ≥ 15A⁴. Then |x_2−p| ≤ Δ_{n'}(p), so d(x_2,p) ≤ 3n'^{−1/2} ≤ An'^{−1/2}. With m_n := sup{τ_n(x): d(x,p) ≤ An^{−1/2}} and 2√(ab) ≤ a/η+ηb we get, for η = 2^{−βJ}e^{−9A⁴},
 m_n ≤ η^{−1}τ_n(p)+2^{−βJ}m_{2^{−J}n}, if 2^{−J}nv(p) ≥ 1.
Iterate until 2^{−(I+1)J}nv(p) < 1. The last remainder is 2^{−βJI}m_{n_1} with n_1 = 2^{−IJ}n ≥ n_*, n_1v(p) < 2^J, so 2^{−βJI} ≤ 2^{βJ}(nv(p))^{−β}, and m_{n_1} ≤ sup{τ_{n_*}(x') : d(x',p) ≤ An_*^{−1/2}}, because n_1 ≥ n_* and τ_n is nonincreasing in n. (For these x', n_*v(x') ≤ C(A), since n_*v(p) < 2.) ∎

## 3. Necessity, first half: 1 ⇒ 2

**(∂).** Run the factory with the all-tails sequence and with the tosses of the x-coin, with the same auxiliary randomness. Let N⁰ be the stopping time in the first run; its law is the law of N under P_0. The two runs agree unless one of the first N⁰ tosses of the x-coin is a head. So |f(x)−f(0)| ≤ E min{1, xN⁰}. If α ≥ 1 this is ≤ xE_0N. If α < 1, Σ_{n∈𝔻}n^αω_0(1/n) ≤ E Σ_{n∈𝔻}n^αmin{1,N⁰/n} ≤ C E_0N^α. The end point 1 is symmetric. ∎ (Only E_0N^α, E_1N^α < ∞ is used.)

**The rule T.** Let N, Y be the factory, τ_n(p) = P_p(N>n). Fix γ with α < γ < (q+1)/2. Uniform version: a_n = n^{−α} for n ∈ 𝔻; then τ_n ≤ C_0a_n on [0,1]. Pointwise version: a_n = 1, C_0 = 1. Put a_t = a_{2^l} for 2^l ≤ t < 2^{l+1}. In both cases a is nonincreasing, a_1 = 1 and a_n ≤ 2^αa_{2n}.
Let R be the rule with {R>n} = {S_{2^l} ∈ {0,2^l}, U ≤ a_{2^l}} for 2^l ≤ n < 2^{l+1} (R>0 always), U uniform on [0,1] and independent of everything; so ρ_n(p) := P_p(R>n) = a_n(p^n+(1−p)^n) for n ∈ 𝔻, ρ_0 = 1.
Choose j ≥ 0 with probability w_j = (1−2^{−γ})2^{−γj} and, with probability ½ each, T = 2^jN or T = 2^jR. This is a rule ({2^jN ≤ n} = {N ≤ ⌊n2^{−j}⌋} ∈ 𝓕_n), finite for p ∈ (0,1), and
 M_n(p) = ½Σ_jw_j[τ_{⌊n2^{−j}⌋}(p)+ρ_{⌊n2^{−j}⌋}(p)].

*T is regular.* M_1 ≥ ½w_0. Shifting j by one gives M_{2n} ≥ 2^{−γ}M_n. For the regularity in p first note a lower bound:
(3.1) M_n(p) ≥ c'a_n if nv(p) ≤ 1; M_n(p) ≥ c'(nv(p))^{−γ}a_{1/v(p)} if nv(p) ≥ 1.
(Take the least j with n2^{−j}v(p) ≤ 1 and use ρ_k(p) ≥ a_k4^{−2kv(p)} for k = n2^{−j}.)
Let |x−p| ≤ AΔ_n(p); then d(x,p) ≤ A_1n^{−1/2}, A_1 = 3A. Consider the terms of M_n(x) with k = n2^{−j}. (i) k < 1: τ_0, ρ_0 do not depend on the point. (ii) k ≥ 1, kv(p) ≥ 1: apply Lemma 2 to N and to R at level k with A_1 and β = 2γ; the suprema of τ_{n_*} and ρ_{n_*} in Lemma 2 are ≤ Ca_{1/v(p)}. Summing over j with the weights 2^{−γj}, the first sum in Lemma 2 gives at most CΣ_l2^{−γl}(τ+ρ)_{n2^{−l}}(p) ≤ CM_n(p), and the second gives at most CΣ_{j: n2^{−j}v(p)≥1}2^{−γj}(n2^{−j}v(p))^{−2γ}a_{1/v(p)} ≤ C(nv(p))^{−γ}a_{1/v(p)} ≤ CM_n(p). (iii) k ≥ 1, kv(p) < 1: τ_k(x)+ρ_k(x) ≤ Ca_k, and since a_{n2^{−j}} grows at most like 2^{αj} and γ > α, the sum over these j is at most C2^{−γj_0}a_{n2^{−j_0}}, j_0 the least such j. If j_0 = 0 this is Ca_n, and nv(p) < 1. If j_0 ≥ 1, then 2^{−j_0} ≤ (nv(p))^{−1} and a_{n2^{−j_0}} ≤ 2^αa_{1/v(p)}. In both cases (3.1) gives ≤ CM_n(p). ∎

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

## 5. Sufficiency: 3 ⇒ 1

By Section 4, 1 ⇒ 2 ⇒ 3 ⇒ 4 (every c > 0) and 4 with c ⇒ 3 with c/√2. So the sufficiency part of Theorem 1 is equivalent to: **3 with one constant c > 0 ⇒ 1.** Plan: 5.1 proves 3 ⇒ 2 (not needed for the rest, but it gives 2 ⇔ 3 ⇔ 4 directly); 5.2 constructs, from a regular rule that dominates the local errors, a bounded unbiased estimator with a comparable tail; 5.3 treats the end points and proves 3 ⇒ 1.

*Use of the hints (level 2, after 08:22 PT).* The rules T̂, T̂_g (observed frequencies at a later time, uniform threshold, the weight 1/a) follow hint H8; the first toss, the killing times and the function g follow hint H7; the operator Σ_{l<ν}(I−𝓑_N)^l is from hint H6. Not from the hints: the representation g = Σ_jP(ΛN_j < 𝖳 ≤ ΛN_{j+1})σ_j with one-sided corrections of the remainders (Proposition 5), which replaces the "heights" of H6, and the boosting by independent copies (Corollary 8). Hints H1–H5 were not needed.

**Lemma 3 (concentration in the metric d).** If S ~ Bin(N,x) and Y = S/N, then P(√N d(x,Y) ≥ t) ≤ 2e^{−t²} for t ≥ 0.
*Proof.* (Known; Lemma on the angle in Section 8 of `paper/factory-moments`.) For y > x, P(Y ≥ y) ≤ e^{−N D(y‖x)} (Hoeffding), and by concavity of log, −D(y‖x) = 2[y log√(x/y) + (1−y) log√((1−x)/(1−y))] ≤ 2 log(√(xy)+√((1−x)(1−y))) = 2 log cos d(x,y) ≤ −d(x,y)². Symmetrically for y < x; d(x,·) is monotone on each side. ∎

### 5.1 Proposition 4: 3 ⇒ 2 (uniform and pointwise)

Let f satisfy (∂) and 3, with a system of widths s and a constant c; as W_n decreases when c decreases, assume c ≤ 1. Put β = α in the uniform version, β = 0 in the pointwise version, and Σ(p) = Σ_{n∈𝔻, nv(p)≥1} n^αW_n(p). In the uniform version C_U := max{1, sup_pΣ(p)} < ∞, so W_n(p) ≤ C_Un^{−α} on 𝒬; in the pointwise version put C_U = 1. Every width satisfies s_{m,y}(n) ≥ s_0 := (log 4)^{1/2}, because each term exp(−s²) is at most ¼. Also W_n(p) ≥ b_n(f;p) on 𝒬 (source (n,p)).

*The rule.* For k ∈ 𝔻, x ∈ [0,1] let
 Ŵ_k(x) = sup{b_m(f;y) : (m,y) ∈ 𝒬, m ≥ k, kv(y) ≥ 1, d(x,y) ≤ ½c·s_{m,y}(k)·k^{−1/2}} (sup ∅ = 0),
 w_k(x) = k^{−β} if kv(x) < 12, w_k(x) = Ŵ_k(x) if kv(x) ≥ 12.
Let λ' ∈ 𝔻 be large (depending on c and C_U), X_j = S_j/j, let Θ be uniform on (0,1), independent of the tosses, and put T̂ = λ'·min{k ∈ 𝔻 : w_k(X_{λ'k}) < Θ}. For n < λ' we have T̂ > n. For n ∈ 𝔻, n ≥ λ', with K = n/λ' ∈ 𝔻: {T̂ > n} = {w_k(X_{λ'k}) ≥ Θ for all k ∈ 𝔻, k ≤ K} ∈ 𝓕_n (up to auxiliary randomness), and
 (5.1) P_p(T̂>n) = E_p min{1, min_{k∈𝔻, k≤K} w_k(X_{λ'k})}.
(X_{λ'k} takes finitely many values, so no measurability question arises.)

**(a) Lower bound.** If λ' is large, then P_y(T̂>n) ≥ b_n(f;y)/(2C_U) for all (n,y) ∈ 𝒬.
*Proof.* Let n ≥ λ' (otherwise the probability is 1 ≥ b_n). Let k ∈ 𝔻, k ≤ K, X = X_{λ'k}.
(i) If kv(X) < 12, then w_k(X) = k^{−β} ≥ n^{−β} ≥ b_n(f;y)/C_U: in the uniform version b_n(f;y) ≤ W_n(y) ≤ C_Un^{−α}; in the pointwise version w_k(X) = 1.
(ii) Let kv(X) ≥ 12 and kv(y) ≥ 1. The source (n,y) is admissible in Ŵ_k(X) as soon as √k d(X,y) ≤ ½c s_{n,y}(k), and then w_k(X) ≥ b_n(f;y). By Lemma 3 with N = λ'k this fails with probability at most 2exp(−μ s_{n,y}(k)²), μ = λ'c²/4 ≥ 1. As exp(−s²) ≤ ¼, exp(−μs²) ≤ 4^{1−μ}exp(−s²), so the sum over k of these probabilities is at most 2·4^{1−μ}·¼ = 2·4^{−μ}.
(iii) Let kv(X) ≥ 12 and kv(y) < 1. By symmetry let y ≤ ½, so ky ≤ 2kv(y) < 2. Since v(X) ≥ 12/k and v ≤ ¼, k ≥ 48; hence X ≥ v(X) ≥ 12/k if X ≤ ½, and X > ½ ≥ 12/k otherwise. So S_{λ'k} ≥ 12λ', where S_{λ'k} ~ Bin(λ'k, y) has mean λ'ky < 2λ'. By Chernoff's bound this has probability at most (e·λ'ky/(12λ'))^{12λ'} = (eky/12)^{12λ'}. The k with ky < 2 are dyadic, so the sum over k is at most 2(e/6)^{12λ'}.
For large λ' the total failure probability is at most ½. On the complement all w_k(X_{λ'k}), k ≤ K, are ≥ b_n(f;y)/C_U (≤ 1), and (5.1) gives the claim. ∎

**(b) Upper bounds.** Let n ∈ 𝔻, n ≥ λ', K = n/λ'. By (5.1), P_x(T̂>n) ≤ E_x min{1, w_K(X_{λ'K})}.
(b1) *Uniform version:* for every admissible source, b_m(f;y) ≤ W_m(y) ≤ C_Um^{−α} ≤ C_UK^{−α}. So w_K ≤ C_UK^{−α} on [0,1], and P_x(T̂>n) ≤ C_U(λ'/n)^α for all x ∈ [0,1].
(b2) *Cost.* Let p ∈ (0,1), nv(p) ≥ 1, X = X_{λ'K}, D = √K d(X,p); by Lemma 3, P(D ≥ t) ≤ 2e^{−λ't²}.
 *Case A: Kv(p) < 24.* Then 1/v(p) ≤ n < 24λ'/v(p): at most log₂(24λ')+1 values of n, each with n^αP_p(T̂>n) ≤ C (uniform, by (b1)) or ≤ (24λ'/v(p))^α (pointwise).
 *Case B: Kv(p) ≥ 24.* Let 𝒳 be the exceptional event {kv(X) < 12} ∪ {D ≥ c_2√(Kv(p))} with c_2 = cs_0/16 and k = K in the first set. If Kv(X) < 12, then √v(X) < (v(p)/2)^{1/2}, so by (2.1) d(X,p) ≥ √v(p) − √v(X) ≥ 0.29√v(p), and D ≥ 0.29√(Kv(p)). So P(𝒳) ≤ 4exp(−c_3λ'Kv(p)), c_3 = c_3(c) > 0. On 𝒳 use w_K ≤ 1 (pointwise) or w_K ≤ C_UK^{−α} (uniform).
 Off 𝒳 let (m,y) be an admissible source for Ŵ_K(X).
 – If D ≤ ½c s_{m,y}(K), then d(p,y) ≤ c s_{m,y}(K)K^{−1/2}; so (m,y) is admissible for W_K(p), and b_m(f;y) ≤ W_K(p).
 – If D > ½c s_{m,y}(K) (hence D > ½cs_0), then d(p,y) ≤ DK^{−1/2}+½cs_{m,y}(K)K^{−1/2} < 2DK^{−1/2}. Let i ≥ 0 be the integer with 2^{i−1}cs_0 ≤ D < 2^ics_0 and K_i := 4^{−i−2}K. Then K_i ∈ 𝔻 or K_i < 1, and 2DK^{−1/2} < 2^{i+1}cs_0K^{−1/2} = ½cs_0K_i^{−1/2}. Since D < c_2√(Kv(p)), 4^iK^{−1} ≤ 4D²/(c²s_0²K) < 4c_2²v(p)/(c²s_0²) = v(p)/64, so K_iv(p) > 4 (in particular K_i ≥ 1). By (2.1), |√v(y) − √v(p)| ≤ d(p,y) < ½cs_0K_i^{−1/2} < 0.3√v(p), so v(y) ≥ 0.49v(p) > 1/K_i. Therefore (m,y) (note m ≥ K ≥ K_i) is admissible for W_{K_i}(p), because d(p,y) ≤ cs_0K_i^{−1/2} ≤ cs_{m,y}(K_i)K_i^{−1/2}; so b_m(f;y) ≤ W_{K_i}(p).
 Consequently, with 𝟙_i := 1 if K_iv(p) ≥ 1 and 0 otherwise,
 w_K(X) ≤ W_K(p) + Σ_{i≥0}1{D ≥ 2^{i−1}cs_0}𝟙_iW_{K_i}(p) + 1_𝒳·(1 or C_UK^{−α}).
 Take expectations and sum over all n = λ'K in case B with the weight n^α = λ'^αK^α. Since Σ_KK^α𝟙_iW_{4^{−i−2}K}(p) ≤ 4^{(i+2)α}Σ(p), the first two groups give at most λ'^α(1+Σ_{i≥0}2exp(−λ'4^{i−1}c²s_0²)4^{(i+2)α})Σ(p) ≤ CΣ(p). The third group gives, over dyadic K ≥ 24/v(p), at most Σ_K λ'^αK^α·4exp(−c_3λ'Kv(p))·(1 or C_UK^{−α}), which is ≤ C(λ')v(p)^{−α} (pointwise) resp. ≤ C(λ', C_U) (uniform).
 So **Σ_{n∈𝔻, nv(p)≥1} n^αP_p(T̂>n) ≤ C(1+Σ(p)) in the uniform version** (C independent of p), **and it is finite for every p ∈ (0,1) in the pointwise version.** In particular T̂ < ∞ P_p-a.s. for p ∈ (0,1). ∎

**(c) Conclusion.** Apply the construction "The rule T" of Section 3 with N replaced by T̂. Its proof of regularity used only that N is a rule, finite for p ∈ (0,1), with P_x(N>n) ≤ C_0a_n on [0,1] (a_n = n^{−α} in the uniform version by (b1); a_n = 1 in the pointwise version). So T is regular, and M_n(p) = P_p(T>n) ≥ ½w_0P_p(T̂>n) ≥ c'b_n(f;p) on 𝒬 by (a). For the moment sum: the terms with 2^jR and the terms with 2^j > n are treated as in Section 3. For the terms with 2^jT̂, Σ_{nv(p)≥1}n^αP_p(T̂>n2^{−j}) = 2^{jα}Σ_{k∈𝔻, kv(p)≥2^{−j}}k^αP_p(T̂>k); here the k with 2^{−j} ≤ kv(p) < 1 contribute at most C(j+1) (uniform, by (b1)) or Cv(p)^{−α} (pointwise), and the k with kv(p) ≥ 1 are bounded by (b2). With the weights w_j = (1−2^{−γ})2^{−γj} and γ > α the sum over j converges. Together with (∂), which is part of 3, this is condition 2 of Theorem 1, in the same version. ∎

Hence **2 ⇔ 3 ⇔ 4 for every fixed c > 0**: 3 with c ⇒ 2 ⇒ 3 with every constant ⇒ 4 with c (Section 4), and 4 with c ⇒ 3 with c/√2 ⇒ 2.

### 5.2 Proposition 5: unbiased estimation from a regular rule

*Notation.* For n ≥ 1 and a function F, ⟨F⟩_{n,k}(x) := max_{s≤k}Δ_n(x)^s|F^{(s)}(x)|. 𝓑_N is the Bernstein operator, 𝓑_NF(x) = E F(Y), Y = Bin(N,x)/N.

**Proposition 5.** Let 𝖳 ≥ 1 be a rule, Λ ∈ 𝔻, M_n(p) := P_p(𝖳 > Λn), n ∈ 𝔻, and suppose for all n ∈ 𝔻 and x, p ∈ [0,1]: (i) M_1 ≥ c_1, M_n ≤ 2^γM_{2n}; (ii) M_n(x) ≤ C_AM_n(p) if |x−p| ≤ AΔ_n(p), A ≥ 1; (iii) Δ_n(x)^s|M_n^{(s)}(x)| ≤ C'_sM_n(x), s ≥ 0. Let |g| ≤ A_0 on [0,1], and for all n ∈ 𝔻, p ∈ [0,1] let there be a polynomial P of degree ≤ q' with |g−P| ≤ C_0M_n(p) on I_n(p). Then there are a rule N_Z ≤ C_1𝖳 and an 𝓕_{N_Z}-measurable Z with |Z| ≤ C_2(A_0+C_0) and E_pZ = g(p) for every p with P_p(𝖳<∞) = 1. C_2 depends only on q', γ, c_1, (C_A), (C'_s), not on Λ, A_0, C_0.
(For Λ = 1 and 𝖳 regular, (iii) follows from Lemma 1 and (ii).)

*Proof.* Let B = A_0+C_0 > 0, ν = max{⌈3γ⌉+3, q'+1}; C denotes constants depending only on the data for C_2. Let H ∈ 𝔻 (large, fixed at the end), N_j = H^j (j ≥ 0), N_{−1} = 0, 𝖬_j = M_{N_j} (j ≥ 0), 𝖬_{−1} = 1; so 𝖬_j ≤ H^γ𝖬_{j+1} for j ≥ −1. Let μ_j = 𝖬_j−𝖬_{j+1} = P_p(ΛN_j < 𝖳 ≤ ΛN_{j+1}) (for j = −1: P_p(𝖳 ≤ Λ)). Put R_{−1} = g and, for polynomials σ_j to be chosen,
 (5.2) R_{j+1} = R_j+(𝖬_j/𝖬_{j+1}−1)(R_j−σ_j), so 𝖬_{j+1}R_{j+1} = 𝖬_jR_j−μ_jσ_j and g = Σ_{i=−1}^{j}μ_iσ_i+𝖬_{j+1}R_{j+1}.
*Claim:* with K := C_6H^γB one can choose σ_j of degree ≤ D_j := D·N_{j+1} (D ∈ 𝔻 fixed), with all Bernstein coefficients in degree D_j bounded by C(H)B, so that |R_j| ≤ K for all j ≥ −1.
*The claim gives the proposition.* Observe 𝖳. If ΛN_j < 𝖳 ≤ ΛN_{j+1}, take D_j fresh tosses, S heads among them, and let Z be the S-th Bernstein coefficient of σ_j in degree D_j. Then N_Z = 𝖳+D_j ≤ C_1𝖳, |Z| ≤ C(H)B, and E_p[Z | 𝖳] = σ_j(p). If 𝖳 < ∞ P_p-a.s., E_pZ = Σ_jμ_j(p)σ_j(p) = g(p) by (5.2), since |𝖬_{j+1}R_{j+1}| ≤ K𝖬_{j+1}(p) → 0.

*Choice of σ_j.* Let n = N_{j+1}, N = ε^{−2}n ∈ 𝔻, φ ∈ C^∞(ℝ) odd, |φ| ≤ 1, φ = 1 on [¼,∞), and
 S_j = R_j−(I−𝓑_N)^νR_j = Σ_{l=1}^{ν}(−1)^{l+1}C(ν,l)𝓑_N^lR_j, Ψ_j = S_j+C_8Bφ(S_j/K), σ_j = 𝓑_{D_j}Ψ_j.
The Bernstein coefficients of σ_j in degree D_j are the values Ψ_j(k/D_j), bounded by 2^νK+C_8B. We show below, with constants C_9, X that do not depend on j:
 (5.3) |S_j−R_j| ≤ C_9B and ⟨Ψ_j⟩_{n,2ν} ≤ X on [0,1].
Put C_8 = C_9+1, C_10 = 2C_9+2, C_6 = max{8C_9, 2C_10}. By Lemma 6 below and (5.3), |σ_j−Ψ_j| ≤ CX/D ≤ B/2 if D is large. So |σ_j−R_j| ≤ C_10B everywhere. If |R_j(p)| ≥ K/2, then S_j(p) has the sign of R_j(p) and |S_j(p)| ≥ K/4, so sgn(R_j)(σ_j−R_j) ≥ C_8B−C_9B−B/2 > 0 at p. With ϱ = 𝖬_j/𝖬_{j+1} ∈ [1,H^γ], (5.2) reads R_{j+1} = R_j−(ϱ−1)(σ_j−R_j). Hence |R_{j+1}| ≤ K/2+H^γC_10B ≤ K where |R_j| ≤ K/2, and where |R_j| ≥ K/2, R_{j+1} moves from R_j towards 0 by at most H^γC_10B ≤ K/2, so again |R_{j+1}| ≤ K. (This one-sided correction is the reason why no logarithm is lost. Sanity check, not used in the proof, `code_blind_B/onesided_check.py`: for P(T>n) = n^{−1/2} and g(x) = |x−½|, max|R_j| grows by about 0.135 per scale without the correction and settles at 0.29 with it, up to n = 16384.) As |R_{−1}| = |g| ≤ A_0 ≤ K, the claim follows from (5.3).

*Proof of (5.3): structure of R_j.* (Induction on j; X is fixed in "Closing the constants".) Assume ⟨Ψ_i⟩_{N_{i+1},2ν} ≤ X for i < j; then ⟨σ_i⟩_{N_{i+1},2ν} ≤ CX (Lemma 6). Let G_j = Σ_{i=−1}^{j−1}μ_iσ_i. By (iii), Δ_{N_{i+1}}^s|μ_i^{(s)}| ≤ C𝖬_i. By Leibniz, (2.2) (Δ_n ≤ (N_{i+1}/n)^{1/2}Δ_{N_{i+1}}) and 𝖬_i ≤ C(N_j/max{N_i,1})^γ𝖬_j, for 2γ < s ≤ 2ν
 (5.4) Δ_n(x)^s|G_j^{(s)}(x)| ≤ CXΣ_{l≥0}H^{−(l+1)(s/2−γ)}𝖬_j(x) ≤ CXH^{−(s/2−γ)}𝖬_j(x).
Fix p and let P be the polynomial for g on I_n(p) (degree ≤ q' < 2ν), |g−P| ≤ C_0M_n(p) ≤ C_0𝖬_j(p) (for j = −1: ≤ C_0). On I_n(p), by (ii), F := P−G_j satisfies |F| ≤ |g−P|+𝖬_j|R_j| ≤ C(K+B)𝖬_j(p), and by (5.4) Δ_n^{2ν}|F^{(2ν)}| = Δ_n^{2ν}|G_j^{(2ν)}| ≤ CXH^{−(ν−γ)}𝖬_j(p). So the Taylor polynomial of F of degree < 2ν at a point of I_n(p) is bounded by C(K+XH^{−(ν−γ)})𝖬_j(p) on I_n(p), and Markov's inequality gives ⟨F⟩_{n,2ν} ≤ C(K+XH^{−(ν−γ)})𝖬_j(p) there. With (iii), Q := F/𝖬_j satisfies
 (5.5) ⟨Q⟩_{n,2ν} ≤ Y := C(K+XH^{−(ν−γ)}) on I_n(p), and R_j = Q+e on I_n(p), |e| = |g−P|/𝖬_j ≤ CB.
*Smoothing.* Let χ be a smooth cut-off, χ = 1 for |x−p| ≤ ¼Δ_n(p), χ = 0 for |x−p| ≥ ½Δ_n(p), ⟨χ⟩_{n,2ν} ≤ C. Write R_j = χQ+χe+(1−χ)R_j. By Lemma 7 below, |(I−𝓑_N)^ν(χQ)| ≤ CY(n/N)^ν = CYε^{2ν}. Clearly |(I−𝓑_N)^ν(χe)| ≤ 2^νCB. For |x−p| ≤ ⅛Δ_n(p), 𝓑_N^l((1−χ)R_j)(x) ≤ K·P(|Y_l−x| ≥ ⅛Δ_n(p)), where Y_l is an l-fold iterated binomial mean; by Bernstein's inequality this is ≤ Kτ, τ := C exp(−cε^{−2}). So
 (5.6) |S_j−R_j| ≤ CYε^{2ν}+CB+CKτ at p.
Similarly ⟨S_j⟩_{n,2ν}(p) ≤ C(Y+ε^{−4ν}(B+Kτ)): the part (I−(I−𝓑_N)^ν)(χQ) has ⟨·⟩_{n,2ν} ≤ CY by Lemma 6, and for a bounded function h, writing h = h⁺−h⁻ and applying Lemma 1 to 𝓑_Nh^±, Δ_n(p)^s|(𝓑_Nh)^{(s)}(p)| ≤ C(Δ_n(p)/Δ_N(p))^s·sup_{|x−p|≤3Δ_N(p)}𝓑_N|h|(x) ≤ Cε^{−2s}·(CB for h from χe, CKτ for h from (1−χ)R_j). Finally, in the formula of Faà di Bruno for φ(S_j/K), a product of factors of orders s_1+…+s_m = s is at most CΠ_i(Y/K+ε^{−2s_i}(B/K+τ)) ≤ C(1+ε^{−2s}(B/K+τ)), if Y ≤ CK. So
 (5.7) ⟨Ψ_j⟩_{n,2ν} ≤ C_*(Y+ε^{−4ν}(B+Kτ)), C_* a constant as above.
*Closing the constants.* Let ε^{2ν} = ε_0H^{−γ} (rounded so that N ∈ 𝔻), so τ ≤ C exp(−cH^{γ/ν}) and Kτ ≤ B for large H, and ε^{−4ν} ≤ Cε_0^{−2}H^{2γ}. Put C_11 = 2C, C the constant of (5.5), and X := C_*(C_11K+2ε^{−4ν}B). If ⟨Ψ_i⟩ ≤ X for i < j, then by (5.5) Y ≤ C(K+H^{−(ν−γ)}X) ≤ C(K+C_*C_11H^{−(ν−γ)}K+CC_*ε_0^{−2}H^{3γ−ν}B) ≤ C_11K for large H, because ν ≥ 3γ+3; so (5.7) gives ⟨Ψ_j⟩ ≤ X, and the induction closes. By (5.6), |S_j−R_j| ≤ C·C_11C_6ε_0B+CB+CB. First fix ε_0 = ε_0(C_6, C_11) so small that the first term is ≤ B; this gives (5.3) with C_9 = C+2, where C is the constant of (5.6), which does not depend on C_6 (C_11 does not depend on C_6 either, and C_6 was defined from C_9). Then take H large, then D large. ∎

**Lemma 6.** Let F ∈ C^{2ν}[0,1], ⟨F⟩_{n,2ν} ≤ Y on [0,1], N' ≥ max{n, 2ν}. Then ⟨𝓑_{N'}F⟩_{n,2ν} ≤ CY and |𝓑_{N'}F−F| ≤ C(n/N')Y.
**Lemma 7.** Under the same hypotheses ⟨F−𝓑_{N'}F⟩_{n,2ν−2} ≤ C(n/N')Y. So |(I−𝓑_{N'})^νF| ≤ C(n/N')^νY.
*Proof.* For s ≤ 2ν, (𝓑_{N'}F)^{(s)}(x) = π_sE F^{(s)}(U), with π_s = Π_{i<s}(1−i/N') and U = (T_s+t_1+…+t_s)/N', T_s ~ Bin(N'−s,x), t_i uniform on [0,1] (iterated differences as integrals). By (2.2), Δ_n(U)^{−s} ≤ CΔ_n(x)^{−s}(1+|U−x|/Δ_n(x))^s, and E|U−x|^m ≤ C_mΔ_{N'}(x)^m ≤ C_mΔ_n(x)^m (moments of the binomial law). This gives the first bound. For the second and Lemma 7 use Taylor's formula to order 2 for F^{(s)} at x, |E(U−x)| ≤ s/N' ≤ (n/N')Δ_n(x), E(U−x)²(1+|U−x|/Δ_n(x))^{s+2} ≤ CΔ_{N'}(x)² ≤ C(n/N')Δ_n(x)², and |π_s−1| ≤ s²/N' ≤ C n/N'. ∎

**Corollary 8 (2 ⇒ 1 without end point difficulties).** Let f: [0,1] → (0,1) be continuous and let T be a regular rule with P_p(T<∞) = 1 for *every* p ∈ [0,1], such that for some q' and C_0, for all n ∈ 𝔻 and *all* p ∈ [0,1] there is a polynomial P of degree ≤ q' with |f−P| ≤ C_0P_p(T>n) on I_n(p). Then f has a factory with P_p(N>Cn) ≤ CP_p(T>n) for all n ∈ 𝔻, p ∈ [0,1]. In particular (U) holds if sup_pE_pT^α < ∞, and (P) holds if E_pT^α < ∞ for all p.
*Proof.* Let δ ≤ f ≤ 1−δ, δ > 0, and we may take q' ≥ 2γ. For η > 0 choose n_0 with |f−𝓑_{n_0}f| ≤ η and put g = f−𝓑_{n_0}f. The local errors of g with respect to T are ≤ η (take P = 0), and ≤ C_0''M_n(p), C_0'' = C_0''(n_0), because the Taylor remainder of 𝓑_{n_0}f is ≤ C(n_0)n^{−(q'+1)/2} ≤ C(n_0)CM_n(p) (M_n ≥ c_1n^{−γ}). Let 𝖳 be the rule that runs Λ independent copies T_1, …, T_Λ of T on Λ interleaved streams of tosses and stops when all have stopped: P_p(𝖳>Λn) = h(M_n(p)), h(x) = 1−(1−x)^Λ. As h is concave with h(0) = 0, (i) and (ii) hold for h(M_n) with constants independent of Λ; (iii) also, because x^s|h^{(s)}(x)| ≤ C_sh(x) on [0,1] uniformly in Λ. Since h(x) ≥ ½min{1,Λx}, the local errors of g are ≤ κh(M_n(p)) with κ = max{2C_0''/Λ, 2η}. By Proposition 5 there is Z with E_pZ = g(p) for all p ∈ [0,1], N_Z ≤ C_1𝖳 and |Z| ≤ C_2(η+κ), where C_2 depends neither on η nor on Λ. Choose η, then n_0, then Λ, so that C_2(η+κ) ≤ δ/2. With n_0 further tosses on a separate stream put X = f(S_{n_0}/n_0)+Z ∈ [δ/2,1−δ/2]; E_pX = f(p). Output 1 if U ≤ X, U uniform and independent. The number N of tosses satisfies N ≤ C(1+𝖳) and P_p(𝖳>Λn) ≤ ΛM_n(p). ∎

### 5.3 The end points: 3 ⇒ 1

Let f satisfy (∂) and 3 (uniform or pointwise version) with widths s and a constant c ≤ 1; δ ≤ f ≤ 1−δ. Put β = max{α−1, 0} in the uniform version, β = 0 in the pointwise version. In the uniform version b_m(f;p) ≤ W_m(p) ≤ C_Um^{−α} on 𝒬. Below k_0 and L are large parameters. Constants C may depend on f, α, c, k_0, L, unless it is said that they do not. Formulas are given near 0, for p ≤ 5/8; near 1 they are symmetric.

**Step 0 (killing times).** If α ≥ 1, let K_0 = K_1 = k_0 ∈ {2,4,8,…}. If α < 1, fix α' ∈ (α,1), put u(k) = max{ω_0(4/k), ω_1(4/k), k^{−2}} and ŵ(n) = max_{k∈𝔻, k≤n}(k/n)^{α'}u(k), n ∈ 𝔻. Then ω_e(4/n) ≤ ŵ(n), ŵ(1) ≥ 1, ŵ is nonincreasing and ŵ(2n) ≥ 2^{−α'}ŵ(n) (as ŵ(2n) = max{2^{−α'}ŵ(n), u(2n)}), ŵ(n) → 0, and Σ_nn^αŵ(n) ≤ CΣ_kk^αu(k) < ∞ by (∂); so ŵ(n) ≤ Cn^{−α}. Let K_e ∈ {2,4,8,…} be independent auxiliary variables with P(K_e>n) = min{1, Lŵ(n)} for n ∈ 𝔻. In both cases E K_e^α < ∞.

**Step 1 (the algorithm).** Toss once; let e be the result. Toss on until the symbol 1−e appears, but at most K_e more times. If 1−e does not appear, stop and output a coin of bias f(e) (auxiliary randomness). If it appears ("case 2"), use fresh tosses and a coin of bias g(p). With A_0(p) = E(1−p)^{K_0+1}, A_1(p) = E p^{K_1+1}, a = 1−A_0−A_1 = P_p(case 2), the output is 1 with probability A_0f(0)+A_1f(1)+ag, so we need
 (5.8) g = (f−A_0f(0)−A_1f(1))/a = f(0)+(f−f(0))/a+(f(0)−f(1))A_1/a = f+[A_0(f−f(0))+A_1(f−f(1))]/a on (0,1).
At p ∈ {0,1} case 2 does not occur, and the number of tosses is 1+K_e. So (U) (resp. (P)) for f follows if g has a factory on (0,1) with a(p)E_pN_g^α bounded on (0,1) (resp. finite for every p ∈ (0,1)).

**Step 2 (properties of a).** For 0 < x ≤ 15/16, with constants that do not depend on k_0, L:
 a(x) ≍ min{1, k_0x} if α ≥ 1; a(x) ≍ min{1, Lŵ(1/x)} if α < 1 (ŵ(1/x) := ŵ(n), n ∈ 𝔻, n ≤ 1/x < 2n); |(1/a)^{(s)}(x)| ≤ C_sx^{−s}/a(x); |A_1^{(s)}(x)| ≤ C_sx^{3−s}.
*Proof.* 1−(1−x)^K ≍ min{1,Kx}; so A := (1−x)(1−E(1−x)^{K_0}) ≍ E min{1,K_0x}, and x(1−E x^{K_1}) ≍ x ≤ CA. For α < 1, E min{1,K_0x} ≍ xΣ_{n∈𝔻, n≤1/x}nP(K_0>n); the terms grow by a factor ≥ 2^{1−α'} > 1, so the sum is comparable to its last term. For s ≥ 1, |∂_x^sE(1−x)^{K}| ≤ E K^s(1−x)^{K−s} ≤ C_sx^{−s}E min{1,Kx}, because (Kx)^s(1−x)^{K−s} ≤ C_smin{1,Kx}; and |∂_x^sE x^{K_1+1}| ≤ C_sx^{3−s} since K_1 ≥ 2 and m^s(15/16)^{m−3} is bounded. The bounds for 1/a follow. ∎
Moreover a(x) ≤ C min{x, 1−x}^{min{1,α}} (for α < 1 by ŵ(n) ≤ Cn^{−α}).

**Step 3 (g is close to f).** sup_{(0,1)}|g−f| → 0 as k_0 → ∞ (α ≥ 1) resp. L → ∞ (α < 1). So for k_0, L large, δ/2 ≤ g ≤ 1−δ/2 on (0,1).
*Proof* for x ≤ 5/8. Let n_1 = k_0 resp. the largest n ∈ 𝔻 with Lŵ(n) ≥ 1 (→ ∞ as L → ∞); so K_e ≥ n_1 and A_0(x) ≤ (1−x)^{n_1}, A_1(x) ≤ x^{n_1}, a(x) ≥ c for x ≥ 1/n_1. For x ≥ n_1^{−1/2} both quotients in (5.8) are ≤ Ce^{−n_1^{1/2}/2}. For x < n_1^{−1/2} the A_1-term is ≤ x^{n_1−1}/c → 0 (a ≥ cx), and the A_0-term is ≤ ω_0(x)/a(x), which is ≤ C C_∂/n_1 for α ≥ 1, x ≤ 1/n_1 (C_∂ = sup ω_0(t)/t), ≤ C max{ŵ(n_1), 1/L} for α < 1, x ≤ 1/n_1 (ω_0(x) ≤ ŵ(1/x)), and ≤ ω_0(n_1^{−1/2})/c for 1/n_1 ≤ x < n_1^{−1/2}. ∎

**Step 4 (Lemma 9: local errors of g).** Let κ > 0. There are q'' and C such that for all n ∈ 𝔻, p ∈ (0,5/8] there is a polynomial of degree ≤ q'' that approximates g on I_n(p) with an error ≤ C E_n(p), where E_n(p) = n^{−β} if nv(p) < 4, and for nv(p) ≥ 4, with m_* the least m ∈ 𝔻 with mv(p) ≥ 4,
 E_n(p) = Σ_{m∈𝔻, m_*≤m≤n}(m/n)^κmin{v(p)^β, b_m(f;p)/a(p)}+v(p)^β(nv(p))^{−κ}.
(If β > 0, g has a limit at 0, which we take as g(0); if β = 0, put g(0) = f(0). The same at 1.)
*Proof.* First note b_m(f;p) ≤ C min{1, v(p)^β}a(p) for mv(p) ≥ 4: on I_m(p) ⊂ [p/2,3p/2], b_m ≤ 2ω_0(2p) ≤ Ca(p) by Step 2 (ω_0(2p) ≤ 2C_∂p, resp. ω_0(2p) ≤ Cŵ(1/p)), and if β > 0, b_m ≤ C_Um^{−α} ≤ Cv(p)^α ≤ Cv(p)^βa(p).
 *(a) Shells, only for β > 0 (uniform version, α > 1).* Let p_i = 2^{−i}, i ≥ 3, m_i ∈ 𝔻, 1 ≤ m_iv(p_i) < 2. Then I_{m_i}(p_i) ⊃ [0.39p_i, 1.6p_i]; let P_i be a best approximation of f on it, of degree ≤ q: |f−P_i| ≤ b_{m_i}(f;p_i) ≤ Cp_i^α there. Consecutive intervals overlap in an interval of length ≥ 0.4p_i, so |P_i−P_{i+1}| ≤ Cp_i^α on [0,2p_i], hence |f−P_i| ≤ Cp_i^α on [p_i/8, 3p_i/2]. P_k(0) → f(0) by continuity, so |P_i(0)−f(0)| ≤ CΣ_{l≥i}p_l^α ≤ Cp_i^α. By (∂), |P_i−P_i(0)| ≤ Cp_i on [0,2p_i], so P_i(x)−P_i(0) = xπ_i(x) with coefficients of π_i bounded by |c_k| ≤ Cp_i^{−k}.
 *(b) nv(p) < 4.* Then p < 32/(3n), and I_n(p) ⊂ [0,14/n]. If β = 0 or n < 2^8, take the constant ½. If β > 0 and n ≥ 2^8, let p_i ∈ [14/n, 28/n) (so i ≥ 3) and H_i = f(0)+π_iτ_1+(f(0)−f(1))τ_2, where τ_1, τ_2 are the Taylor polynomials at 0 of degree r (large) of y(x) := x/a(x) and of A_1/a; both functions are smooth on [0,15/16] (a(x)/x is a positive polynomial there, A_1/a = x^{k_0}/(a/x)). By (5.8), on (0,p_i],
 g−H_i = [f−f(0)−(P_i−P_i(0))]/a+π_i(y−τ_1)+(f(0)−f(1))(A_1/a−τ_2).
 The last two terms are ≤ Cp_i^{r+1} (|π_i| ≤ C on [0,p_i]). For x ∈ (p_{k+1}, p_k], k ≥ i: |f−P_k|(x) ≤ Cp_k^α, |P_k(0)−f(0)| ≤ Cp_k^α, and (P_{l+1}−P_l)(x)−(P_{l+1}−P_l)(0) is ≤ Cp_l^{α−1}x for i ≤ l < k (a polynomial bounded by Cp_l^α on [0,2p_l]). As a(x) ≥ c'x, the first term is ≤ C(p_k^{α−1}+Σ_{l≥i}p_l^{α−1}) ≤ Cp_i^{α−1} = Cp_i^β, because α > 1. So the error is ≤ Cn^{−β} if r+1 ≥ β. In the same way |H_i(0)−H_{i+1}(0)| ≤ Cp_i^β, and for x ≤ p_i² also |H_i(x)−H_i(0)| ≤ Cp_i; so g(0) := lim_{x→0}g(x) exists, and the bound holds at 0 as well.
 *(c) nv(p) ≥ 4.* Then Δ_n(p) = (v/n)^{1/2} ≤ v/2 ≤ p/2, so I_n(p) ⊂ [p/2,3p/2]. For m ∈ 𝔻, m_* ≤ m ≤ n let P^{(m)} be the best approximation of f on I_m(p) (degree ≤ q, error b_m := b_m(f;p)). On I_n(p), (f−P^{(n)})/a ≤ Cb_n/a(p) ≤ C min{v^β, b_n/a(p)}. D_m := P^{(2m)}−P^{(m)} is ≤ 2b_m on I_{2m}(p), so by Markov and Step 2, D_m/a has ⟨·⟩_{2m,r+1} ≤ Cb_m/a(p) near p, and its Taylor polynomial at p of degree r approximates it on I_n(p) within C(Δ_n/Δ_{2m})^{r+1}b_m/a(p) ≤ C(m/n)^{(r+1)/2}min{v^β, b_m/a(p)}. For the base term P^{(m_*)}: m_*v(p) < 8, so Δ_{m_*}(p) ≥ p/8. If β = 0 (or β > 0 and p > 1/8, where v(p)^β ≥ c), |P^{(m_*)}−f(0)| ≤ Ca(p) on I_{m_*}(p), a polynomial of degree ≤ q, so by Step 2 the Taylor polynomial of degree r of (P^{(m_*)}−f(0))/a at p has error ≤ C(Δ_n/p)^{r+1} ≤ C(nv)^{−(r+1)/2}. If β > 0 and p ≤ 1/8, choose i ≥ 3 with p_{i+1} < p ≤ p_i: |P^{(m_*)}−P_i| ≤ Cp^α on I_{m_*}(p), which gives the error Cp^{α−1}(nv)^{−(r+1)/2} after division by a; (P_i(0)−f(0))/a gives the same; and (P_i−P_i(0))/a = π_iy with y smooth on [0,15/16] and |c_k| ≤ Cp^{−k}, k ≤ q−1, so its Taylor error on I_n(p) is ≤ Cp^{−(q−1)}Δ_n^{r+1} = Cp^{−(q−1)}v^{r+1}(nv)^{−(r+1)/2} ≤ Cv^β(nv)^{−(r+1)/2} if r+2−q ≥ β. The term with A_1/a is ≤ Cv^β(nv)^{−(r+1)/2} in the same way (relative smoothness and |A_1/a| ≤ Cx² if β = 0; smoothness on [0,15/16] if β > 0). Summing up, with r so large that (r+1)/2 ≥ κ and r+2−q ≥ β, the lemma follows with q'' = q+r. ∎

**Step 5 (a rule for g).** For x ∈ [0,1], k ∈ 𝔻 let w^g_k(x) = κ_0k^{−β} if kv(x) < 12, and w^g_k(x) = κ_0min{v(x)^β, Ŵ_k(x)/a(x)} if kv(x) ≥ 12, with Ŵ_k from Section 5.1 and 0 < κ_0 ≤ 1; let T̂_g = λ'min{k ∈ 𝔻 : w^g_k(X_{λ'k}) < Θ}. For λ' large (independent of k_0, L):
 (a') P_y(T̂_g>n) ≥ cκ_0min{v(y)^β, b_n(f;y)/a(y)} for nv(y) ≥ 1;
 (b') P_x(T̂_g>n) ≤ Cκ_0n^{−β} for nv(x) ≤ 1, C independent of k_0, L;
 (c') a(p)Σ_{n∈𝔻}n^αP_p(T̂_g>n) ≤ C(1+Σ(p)) in the uniform version; finite for p ∈ (0,1) in the pointwise version.
*Proof.* (a') Let E_k = {d(X_{λ'k},y) ≤ c_9√v(y)} with c_9 so small that on E_k v(X) ≍ v(y), X lies on the side of ½ of y with |X−y| ≤ ½min{y,1−y}, and a(X) ≍ a(y) (Step 2, constants independent of k_0, L). For kv(y) ≥ 1, P_y(E_k^c) ≤ 2exp(−c_9²λ'kv(y)), summable with a small sum. On E_k: if kv(X) < 12, then k ≤ 24/v(y) and w^g_k(X) ≥ cκ_0v(y)^β; if kv(X) ≥ 12, then as in Section 5.1(a)(ii) the source (n,y) is admissible outside an event whose probabilities sum to 2·4^{−μ}, and w^g_k(X) ≥ cκ_0min{v(y)^β, b_n(f;y)/a(y)}. For kv(y) < 1: if kv(X) < 12, w^g_k(X) = κ_0k^{−β} ≥ κ_0v(y)^β; the probabilities of kv(X) ≥ 12 sum to at most 2(e/6)^{12λ'} (Section 5.1(a)(iii)). So with probability ≥ ½ all w^g_k(X_{λ'k}), k ≤ n/λ', are ≥ cκ_0min{…}.
 (b') For n ≥ λ', K = n/λ', x ≤ ½: P_x(T̂_g>n) ≤ E_xw^g_K(X_{λ'K}) ≤ κ_0(K^{−β}+E_xX_{λ'K}^β) = κ_0K^{−β}(1+E(S_{λ'K}/λ')^β) ≤ Cκ_0K^{−β}, as ES_{λ'K} ≤ 2λ'Kv(x) ≤ 2.
 (c') Let K = n/λ'. If Kv(p) < 24, E_pw^g_K ≤ Cκ_0K^{−β} as in (b'); these n contribute at most Ca(p)v(p)^{−(α−β)} = Ca(p)v(p)^{−min{1,α}} ≤ C (Step 2). If Kv(p) ≥ 24, let 𝒳' = {Kv(X) < 12} ∪ {D ≥ c_10√(Kv(p))}, c_10 = min{c_2, c_9}, D as in Section 5.1. There w^g_K ≤ κ_0max{K^{−β}, X^β} (p ≤ ½) and E_p[X^β1_{𝒳'}] ≤ (E_pX^{2β})^{1/2}P(𝒳')^{1/2} ≤ Cp^βexp(−c'λ'Kv(p)), so these events contribute at most Ca(p)p^βΣ_nn^αe^{−c''nv(p)} ≤ Ca(p)v(p)^{−min{1,α}} ≤ C. Off 𝒳', X is comparable to p, a(X) ≍ a(p), so a(p)w^g_K(X) ≤ CŴ_K(X), and the argument of Section 5.1(b2) gives at most C(1+Σ(p)). In the pointwise version all these bounds are finite. ∎

**Step 6 (regularization).** Fix γ > α and choose κ_0 (independent of k_0, L) so that P_x(T̂_g>n) ≤ n^{−β} for nv(x) ≤ 1. Let T_g be the mixture of Section 3 with N = T̂_g and a_n = n^{−β}. The proof of regularity in Section 3 needs P_x(N>k) ≤ Ca_k only at points x with kv(x) ≤ C (in Lemma 2 only the points x' with n_*v(x') ≤ C occur), and there it follows from (b') by monotonicity in k; the constants of regularity depend on γ, β, λ', κ_0 only, not on k_0, L. By (3.1) and (a'), with M^g_n(p) = P_p(T_g>n),
 M^g_n(p) ≥ c[min{v(p)^β, b_n(f;p)/a(p)}+v(p)^β(nv(p))^{−γ}] if nv(p) ≥ 1, M^g_n(p) ≥ cn^{−β} if nv(p) < 4.
Apply Lemma 9 with κ > γ. For nv(p) ≥ 4, Σ_m(m/n)^κmin{v^β, b_m/a} ≤ CΣ_m(m/n)^κM^g_m(p) ≤ CΣ_m(m/n)^{κ−γ}M^g_n(p) ≤ CM^g_n(p). So for all n ∈ 𝔻 and p ∈ [0,1], g is approximated on I_n(p) by a polynomial of degree ≤ q'' within CM^g_n(p). By (c') and the bounds for R in Section 3 (Σ_kk^αk^{−β}e^{−kv(p)} ≤ Cv(p)^{−min{1,α}}), a(p)Σ_nn^αM^g_n(p) is bounded in (0,1) (uniform version) resp. finite for every p ∈ (0,1); in particular T_g < ∞ P_p-a.s. for p ∈ (0,1).

**Step 7 (conclusion).** Repeat the proof of Corollary 8 for g and T_g, for p ∈ (0,1): sup_{[0,1]}|g−𝓑_{n_0}g| ≤ sup|f−𝓑_{n_0}f|+2sup|g−f| (for g(0), g(1) as above, |g(0)−f(0)| ≤ sup|g−f|), which is ≤ η if first k_0 (or L) and then n_0 are large (Step 3). Proposition 5 is applied with q'', γ and the regularity constants of T_g, which do not depend on k_0, L; so C_2 does not depend on k_0, L, n_0, Λ, and we may fix η first, then k_0 (or L), then n_0, then Λ. We obtain a factory for g on (0,1) with N_g ≤ C(1+𝖳_g), P_p(𝖳_g>Λn) ≤ ΛM^g_n(p), so a(p)E_pN_g^α ≤ C(a(p)+a(p)Σ_nn^αM^g_n(p)) is bounded resp. finite. By Step 1, f has (U) resp. (P). ∎

So **condition 3 with one constant c > 0 implies 1**, in both versions. Together with Sections 4 and 5.1 (4 with c ⇒ 3 with c/√2; 2 ⇒ 3), Theorem 1 holds for every fixed c > 0.

### 5.4 Corollaries A, B and the first part of C

**A.** Under its hypotheses b_n(f_1;·) ≤ Cb_n(f_2;·), so for every width system W_n[f_1] ≤ CW_n[f_2]; if f_2 has (U) (or (P)), then f_2 satisfies 3 with some widths (Section 4), hence f_1 satisfies 3 with the same widths, and f_1 has (U) (or (P)) by Section 5.3. ∎
**B.** Put s_{m,y}(n) = (2 log(5+log_2(m/n)))^{1/2}. Then Σ_{n≤m}exp(−s²) = Σ_{l≥0}(5+l)^{−2} < 1/4.5, so this is a system of widths, and the supremum in B is W_n with the constant c/√2. So B is condition 3, and Theorem 1 gives (U) or (P). ∎
**C, first part.** Let f have (U) and H ≥ 1. By Section 4, condition 3 holds with the constant c = H/s_0, s_0 = (log 4)^{1/2}; as all widths are ≥ s_0, W_n(p) then contains all (m,y) ∈ 𝒬 with m ≥ n, nv(y) ≥ 1, d(y,p) ≤ Hn^{−1/2}. If nv(p) ≥ 1 and nv(y) < 1, then √v(p) ≤ (H+1)n^{−1/2} by (2.1); for fixed p this happens only for the at most C log(H+1) values n ∈ 𝔻 with 1 ≤ nv(p) ≤ (H+1)², and then m ≥ 1/v(y) > n and b_m(f;y) ≤ W_m(y) ≤ Cm^{−α} ≤ Cn^{−α}, so these n contribute at most C(H). For (P) the same argument with b ≤ 1 gives finiteness. ∎ (The last sentence of C, on the functions of Theorem 2, was not examined.)

## 6. Theorem 2 (level 2)

**Verdict: VALID.** The proof uses only the necessity 1 ⇒ 3 of Theorem 1 (pointwise version, constant c = 1), which is proved in Sections 3 and 4. The tree and the bookkeeping by stages follow hint H10. The choice of the path is mine (deterministic: the nearest child that is "visible" for the given widths; no random path is needed).

*Notation.* Fix q with q+1 > 2α. ε(u) = ω(u)/u^α → 0 as u → ∞. h(D) = D^{−2α}ω(log(1+log D)), D ≥ 1; h is bounded, h ≤ C_ω, and h(D) → 0 as D → ∞. c_ψ := min_{deg P≤q}max_{|t|≤2}|ψ(t)−P(t)| > 0, since ψ = 0 on [1,2] and ψ(0) = 1, so ψ is not a polynomial on [−2,2]. In [¼,¾]: 3/16 ≤ v ≤ ¼ and ϑ' = 1/(2√v) ≤ 1.16.

*Parameters of stage r = 1, 2, …* Let L_r → ∞ be integers, 𝔇_r = (½ log L_r)^{1/2}, θ_r = max{ε(4𝔇_r²)^{1/(4α)}, 𝔇_r^{−1/2}}, ϱ_r = (1.9θ_r𝔇_r)^{−2α}ω(4𝔇_r²). As ϱ_r = (1.9)^{−2α}4^αθ_r^{−2α}ε(4𝔇_r²) ≤ Cε(4𝔇_r²)^{1/2} → 0 and θ_r𝔇_r ≥ 𝔇_r^{1/2} → ∞, we can choose L_r so large that θ_r ≤ 1, θ_r𝔇_r ≥ 3, log(1+log(6θ_r𝔇_r2^{L_r})) ≤ 4𝔇_r² (note 4𝔇_r² = 2 log L_r), and ϱ_r ≤ c_6r^{−2}, where c_6 := min{1, c_ψ87^{−α}}.

*The tree.* The root is a node at z = ½. Every node ν has a centre z_ν ∈ [¼,¾], a width w_ν and a stage r(ν). Let m_ν ∈ 𝔻 with 2w_ν ≤ (v(z_ν)/m_ν)^{1/2} < 4w_ν (possible, as consecutive m ∈ 𝔻 change the root by the factor √2); then 4w_ν ≤ m_ν^{−1/2} < 9.3w_ν. With r = r(ν), L = L_r, n_j = 4^{−j}m_ν, the node ν has L children, the j-th one (1 ≤ j ≤ L) at z_ν+δ_j, δ_j := ½θ_r𝔇_rn_j^{−1/2} = 2^{j−1}θ_r𝔇_rm_ν^{−1/2}. So δ_{j+1} = 2δ_j, and
 (6.1) 2θ_r𝔇_r2^jw_ν ≤ δ_j ≤ 4.65θ_r𝔇_r2^jw_ν, in particular δ_1 ≥ 12w_ν.
The *territory* of ν is B_ν = [z_ν−R_ν, z_ν+R_ν], R_ν = 3δ_L. *Stages:* the root is in stage 1. Give the edge from ν to its j-th child the charge ϱ_r4^{−jα} (r = r(ν)). A node is in stage r+1 instead of r as soon as the charges of the edges in stage r on the path from the root to it have sum ≥ r^{−2}; so on every path the charges of stage r have sum < r^{−2}+ϱ_r, and each stage has finitely many edges, because every charge in stage r is ≥ ϱ_r4^{−L_rα}. The tree is infinite, with finitely many nodes in every generation. Enumerate the nodes ν(0) = root, ν(1), ν(2), … in the order of the generations, and choose the widths in this order so small that, for ν = ν(k), k ≥ 1, with parent μ and δ_1^μ the distance of μ to its first child:
 (W1) R_ν ≤ δ_1^μ/100, and 4^{−L_{r(ν)}}m_ν > 4m_μ; w_ν ≤ 2^{−k−2}, w_ν^{2α} ≤ ¼, n_{L}^ν = 4^{−L}m_ν ≥ 6;
 (W2) h(1+|x−z_ν|/w_ν) ≤ 2^{−k} for all x with |x−z_ν| ≥ δ_1^μ/4.
(For the root: w and R small, n_L ≥ 6.) (W2) is possible because h(D) → 0. By (W1), the territories of the children of μ are disjoint, contained in B_μ, and all centres lie in [¼,¾]. Put f = ½+Σ_νw_ν^{2α}ψ((x−z_ν)/w_ν). By (6.1) and (W1) the supports are pairwise disjoint (a support has radius w_ν ≤ δ_1^ν/12 and lies in B_ν); the heights are at most ¼ and tend to 0 along the enumeration, so f is continuous with values in [½,¾].

*The condition on f.* Fix x and put D_ν = 1+|x−z_ν|/w_ν. Let ν_0 (root), ν_1, …, ν_g be the nodes with x ∈ B_ν (a finite or infinite chain, each the parent of the next); if x ∉ B_root the chain is empty.
 (i) If ν_i has the next node ν_{i+1} as its j-th child, then |x−z_{ν_i}| ≥ 0.99δ_j, so by (6.1) D ≥ 1.98θ_r𝔇_r2^j, and D ≤ 6θ_r𝔇_r2^L. Hence h(D) ≤ D^{−2α}ω(4𝔇_r²) ≤ ϱ_r4^{−jα}, the charge of the edge. The sum over i is at most Σ_r(r^{−2}+ϱ_r) < ∞.
 (ii) If the chain is finite, h(D_{ν_g}) ≤ C_ω for the last node ν_g.
 (iii) Let ν ≠ ν_i for all i. If ν is the root (then the chain is empty), its contribution is ≤ C_ω. Otherwise let μ be the parent of ν. If |x−z_ν| < δ_1^μ/4, then x ∈ B_μ and x ∉ B_ν, and x is in no territory of another child of μ, because the centres of the children of μ have mutual distances ≥ δ_1^μ. So μ = ν_g, and ν is the only child of ν_g within δ_1^μ/4 of x; its contribution is ≤ C_ω. All other such ν = ν(k), k ≥ 1, satisfy |x−z_ν| ≥ δ_1^μ/4 and contribute at most 2^{−k} by (W2).
 So sup_xΣ_νD_ν(x)^{−2α}ω(log(1+log D_ν(x))) ≤ 2C_ω+1+Σ_r(r^{−2}+ϱ_r) < ∞.

*f does not have (P).* Suppose f has (P). By Sections 3 and 4 (1 ⇒ 3, pointwise version, c = 1), there is a system of widths with Σ_{n∈𝔻, nv(p)≥1}n^αW_n(p) < ∞ for every p ∈ (0,1), where W_n is formed with c = 1.
 *Lower bound at a node.* On I_{m_ν}(z_ν) = [z_ν−Δ, z_ν+Δ], 2w_ν ≤ Δ < 4w_ν, f equals ½+w_ν^{2α}ψ((x−z_ν)/w_ν) (all other bumps are farther than 10w_ν from z_ν, by (6.1) and (W1)). So b_{m_ν}(f;z_ν) ≥ c_ψw_ν^{2α}, and (m_ν, z_ν) ∈ 𝒬.
 *Visible children.* Let r = r(ν), θ = θ_r, 𝔇 = 𝔇_r, L = L_r. Say that the j-th child is visible if s_{m_ν,z_ν}(n_j) ≥ θ𝔇 (the index n_j is admissible: 1/v(z_ν) ≤ 6 ≤ n_L ≤ n_j ≤ m_ν). If N_h children are not visible, then N_h·e^{−θ²𝔇²} < Σ_je^{−s(n_j)²} ≤ ¼, so N_h < ¼e^{θ²𝔇²} = ¼L^{θ²/2} < L. So there is a visible child; let j(ν) be the least visible index.
 *The path.* Start at the root, and from every node ν go to its child number j(ν). Let p be the point in the intersection of the territories along this path; p ∈ [¼,¾]. Let ν be a node on the path, j = j(ν), n = n_j. Since p lies in the territory of the j-th child, d(z_ν,p) ≤ 1.16·1.01δ_j < 0.6θ𝔇n^{−1/2} ≤ s_{m_ν,z_ν}(n)n^{−1/2}. So (m_ν, z_ν) is a source for W_n(p) (m_ν ≥ n, nv(z_ν) ≥ 1, nv(p) ≥ 1), and
 n^αW_n(p) ≥ n^αb_{m_ν}(f;z_ν) ≥ c_ψ(m_νw_ν²)^α4^{−jα} ≥ c_64^{−jα},
because m_νw_ν² > 1/87. By (W1), 4^{−L_{r(ν')}}m_{ν'} > 4m_ν for a child ν', so the numbers n belonging to different nodes of the path are different. Therefore Σ_{n}n^αW_n(p) ≥ c_6Σ_ν4^{−j(ν)α} (sum over the nodes of the path). For the nodes in stage r, Σ_νϱ_r4^{−j(ν)α} ≥ r^{−2} by the definition of the stages, so Σ_νc_64^{−j(ν)α} ≥ c_6r^{−2}/ϱ_r ≥ 1. There are infinitely many stages, so Σ_nn^αW_n(p) = ∞, a contradiction. So f does not have (P), and therefore not (U). ∎

*Remarks.* (1) Only the property ω(u) = o(u^α) enters (through ϱ_r → 0). The proof shows why the threshold is an iterated logarithm: a source can hide at most L^{θ²/2} of its L children from the points at which they are placed, and the children sit at the distances where the source would be visible at the scale n_j with the width θ𝔇 ≈ (log L)^{1/2}. (2) For ω(u) = (1+u)^α the condition of Theorem 2 is the one in Proposition "the cost of a bump" of `paper/factory-moments`, where it implies (U) (for bumps that are small enough); so o(u^α) cannot be replaced by O(u^α).

## 7. Literature (searched 22 December 2026, 09:20 PT, after the proofs were written)

Two web searches ("Bernoulli factory", moments of the number of tosses, characterization, local polynomial approximation, iterated logarithm, 2026). Found: Holtz, Nazarov and Peres (question at the end of their paper); C. D. Long, *Stopping-time moments of Bernoulli factories*, preprint 2612.01357 (December 2026): a dual characterization of the attainable moment bounds by finite tests on finitely many values of f, and proofs that the condition with local approximation numbers is not necessary for α ≥ 1 and not sufficient for any α. The proof that it is not sufficient uses the same mechanism as the lower bound here (likelihood ratios given survival, a tree of nested intervals); Theorem 2 is a sharp form of that result. Online notes on Bernoulli factories list the question as open. I found no characterization of (U) or (P) by local approximation numbers and no statement equivalent to Theorem 1 or Theorem 2; as far as these two searches show, both are new. No search result came from a copy of this repository.
