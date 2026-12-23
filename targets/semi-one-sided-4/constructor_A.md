Curated by Paata Ivanisvili

# Constructor report A — N134: lacunary heads and lacunary spectral intervals without the logarithm (semi-one-sided-4)

Tuesday 22 December 2026. Started 02:15 PT; this version 04:38 PT. "[SOS, …]" refers to the project paper
`paper/semi-one-sided/main.tex` (version 3), which contains the reduction and the earlier results; its numbering is used.

**Status: PARTIAL (all claims below PROVED; not yet audited).** We prove the missing lemma (L*) of [SOS] for every lacunary head
{N−k_1, …, N−k_n}, k_{i+1} ≥ θk_i, for every ratio θ > 1 and all sets F of measure |F| > R(θ)/(R(θ)+1), with constant √2,
independent of n (Corollary 3). This settles the example that [SOS, Section 11] lists as open, the head N−⌊(3/2)^j⌋, for |F| > 4/5.
Consequently the logarithm in Nazarov's Theorem 2.4 is not needed when, outside a window [−Λ,0), the large values of f̂ on ℝ_− lie in
short intervals (length ≤ c/a) at lacunary distances from 0, with no bound on the number of intervals or of scales (Theorem 4). We also
get a uniqueness theorem for L² functions with spectrum in −Q ∪ ℤ_{≥0}, Q lacunary (Corollary 5). Not claimed: (L*) for heads with
several terms per scale at unboundedly many scales, and hence no answer to Problem Q in general. Section 5 states exactly what is
missing.

---

## Claims

**Conventions.** 𝕋 = ℝ/ℤ with normalized Lebesgue measure |·|, e(x) = e^{2πix}; H² is the Hardy space of functions of z = e(x),
ĥ(k) are Taylor (Fourier) coefficients, ‖·‖ is the norm of L²(𝕋).

**Setting (S).** 0 < ν < 1, F ⊂ 𝕋 measurable with |F| = ν, 0 < ρ ≤ 1; h ∈ H², ‖h‖ ≤ 1, ∫_F|h|² ≤ ρ². Integers N ≥ 1, 0 ≤ L ≤ N and
L < k_1 < … < k_n ≤ N (n ≥ 0) such that ĥ(p) = 0 for every integer 0 ≤ p < N−L with N−p ∉ {k_1,…,k_n}. So below N only the near
block [N−L, N−1] and the positions N−k_i may carry coefficients. Put k_0 = L. Let Ω be the outer function with |Ω| = ρ^{−1} on F and
|Ω| = 1 on 𝕋∖F, δ = Ω/Ω(0) = Σ_{q≥0}δ_qz^q, and P(x) = (Σ_{0≤q≤x}|δ_q|²)^{1/2}. Then δ_0 = 1, P is non-decreasing, P(0) = 1 and
P ≤ ρ^{−(1−ν)}.

**Theorem 1.** In setting (S),

    |ĥ(N)| ≤ √2·ρ^ν·S_0·Π_{i=1}^n P(k_i)/P(k_i−k_{i−1}−1),

where S_0 = 1 if L = 0 and S_0 ≤ 2^Lρ^{−2(1−ν)} if L ≥ 1.

**Theorem 2.** In setting (S), let r ≥ 1 and k_i − k_{i−1} > κ_{i−r} for 1 ≤ i ≤ n, where κ_0 = L, κ_j = k_j for j ≥ 1 and κ_j = 0
for j < 0. Then |ĥ(N)| ≤ √2·S_0·ρ^{ν−r(1−ν)}. In particular |ĥ(N)| ≤ √2ρ^{ν−r(1−ν)} if L = 0, and
|ĥ(N)| ≤ √2·2^Lρ^{ν−(r+2)(1−ν)} if L ≥ 1. There is no dependence on n.

**Corollary 3 (lacunary heads).** For θ > 1 let R(θ) = min{r ≥ 1 : (θ−1)θ^{r−1} > 1}; so R(θ) = 1 for θ > 2, R(2) = 2, R(3/2) = 3.
Let (S) hold with L = 0 and |F| ≥ ν (instead of = ν), and let k_{i+1} ≥ θk_i for 1 ≤ i < n. Then
|ĥ(N)| ≤ √2ρ^{ν−R(θ)(1−ν)}. Hence for every fixed ν > R(θ)/(R(θ)+1) the inequality of (L*) holds for all θ-lacunary heads with
C = √2 and ϑ = ν−R(θ)(1−ν) > 0. For k_j = ⌊(3/2)^j⌋, 1 ≤ j ≤ n (any n), the bound √2ρ^{ν−4(1−ν)} holds, and for the Fibonacci
distances 1, 2, 3, 5, 8, … the bound √2ρ^{ν−3(1−ν)} holds.

**Theorem 4 (Problem Q).** Let θ > 1, θ′ = (1+θ)/2, r = min{r ≥ 2 : (θ′−1)θ′^{r−1} > 2}, c(θ) = 1/(8(r+3)) and
C*(θ) = 16(r+3)θ′ log 2. Let f ∈ L²(ℝ), a_k → ∞, Λ_k → ∞, and for each k let
Σ_k = [−Λ_k, 0) ∪ ⋃_iJ_{k,i}, J_{k,i} = [−t_{k,i}−ℓ_{k,i}, −t_{k,i}] (finitely or infinitely many i), with 0 ≤ ℓ_{k,i} ≤ c(θ)/a_k,
t_{k,1} ≥ 0 and t_{k,i+1} ≥ θ(t_{k,i}+ℓ_{k,i}) for all i. If for some C > C*(θ)

    e^{Ca_kΛ_k}(α_f(a_k) + ∫_{ℝ_−∖Σ_k}|f̂|²) → 0,

then f ≡ 0. Here α_f(a) = inf_{|E|≤a}∫_{ℝ∖E}|f|², f̂(ξ) = ∫f(x)e(−ξx)dx, ℝ_− = (−∞,0).
In particular (Λ_k = κb_k, κ ≥ 1): if a_k, b_k → ∞ and e^{Ca_kb_k}(α_f(a_k)+∫_{ℝ_−∖Σ_k}|f̂|²) → 0 with C > κC*(θ), then f ≡ 0. So Problem Q
has a positive answer, without the logarithm, for functions f such that for these k there are sets Σ_k of this form with
∫_{ℝ_−∖Σ_k}|f̂|² ≤ Kβ_f(b_k) (K independent of k): the far part of the spectral set may consist of any number of short intervals at
θ-lacunary distances.

**Corollary 5 (uniqueness).** Let θ > 1 and let Q = {q_1 < q_2 < …} ⊂ ℕ satisfy q_{j+1} ≥ θq_j. Let f ∈ L²(𝕋) with f̂(−m) = 0 for every
m ≥ 1 with m ∉ Q. If |{x : f(x) = 0}| > R(θ)/(R(θ)+1), then f = 0 a.e.

---

## 1. Claim ledger

| Claim | Tag |
|---|---|
| Theorems 1, 2, Corollaries 3, 5 | [proved] §3 |
| Theorem 4 | [proved] §4, given the verified reduction [SOS, Lemma 2.6] and [SOS, Lemmas 2.1, 2.3] |
| Proposition 6 (exact one-step factor for a block of head positions) | [proved] §5.2; used only to describe the obstruction |
| (L*) for heads with unboundedly many terms per scale over unboundedly many scales; Problem Q in general | [open]; §5 |
| Numerical checks | [numerical] §6 |

## 2. Preliminaries

**2.1. The weight.** log|Ω| = log(1/ρ)·χ_F is bounded, so Ω, 1/Ω ∈ H^∞ and Ω(0) = exp∫log|Ω| = ρ^{−ν}. Moreover
‖δ‖² = ρ^{2ν}∫|Ω|² = ρ^{2ν}(νρ^{−2}+1−ν) ≤ ρ^{−2(1−ν)}, because νρ^{−2}+1−ν ≤ ρ^{−2}. Hence P ≤ ‖δ‖ ≤ ρ^{−(1−ν)}.

**2.2. Coefficients of 1/δ.** For |z| ≤ 1/2 the Poisson kernel P_z is at most 3, so ∫P_zχ_{𝕋∖F} ≤ 3(1−ν). Since δ is outer,
log|δ(z)| = ∫P_zlog|δ| = log(1/ρ)(∫P_zχ_F − ν) ≥ log(1/ρ)(1−3(1−ν)−ν) = −2(1−ν)log(1/ρ). Let 1/δ = Σ_kε_kz^k. By Parseval's identity on
|z| = 1/2, Σ_k|ε_k|²4^{−k} ≤ ρ^{−4(1−ν)}; hence (Σ_{k≤L}|ε_k|²)^{1/2} ≤ 2^Lρ^{−2(1−ν)}.

**Lemma 2.3 (dual certificate).** In setting (S), let v be a polynomial with v(0) = 1 and (δv)^(k) = 0 for all
k ∈ {1,…,L} ∪ {k_1,…,k_n}. Then |ĥ(N)| ≤ √2ρ^ν‖v‖.
*Proof.* Let u = δv ∈ H²; û(0) = 1. Since h, u ∈ L², ∫_𝕋h(x)e(−Nx)u(x)dx = Σ_{m≥0}û(m)ĥ(N−m), where ĥ(j) = 0 for j < 0. The term m = 0
is ĥ(N). For 1 ≤ m ≤ N, either û(m) = 0 (if m ≤ L or m ∈ {k_i}), or ĥ(N−m) = 0 by the hypothesis on the head. So the integral equals
ĥ(N), and |ĥ(N)| ≤ Ω(0)^{−1}∫|h||Ω||v| ≤ ρ^ν‖v‖(∫|h|²|Ω|²)^{1/2}, where ∫|h|²|Ω|² = ρ^{−2}∫_F|h|²+∫_{𝕋∖F}|h|² ≤ 2. ∎

## 3. Proofs of Theorems 1 and 2 and Corollaries 3 and 5

**Proof of Theorem 1.** Let v_0 = Σ_{k=0}^Lε_kz^k (so v_0 = 1 if L = 0). For 1 ≤ k ≤ L, (δv_0)^(k) = Σ_{m≤k}ε_mδ_{k−m} = (δ·δ^{−1})^(k) = 0.
Also v_0(0) = ε_0 = 1, and ‖v_0‖ =: S_0 satisfies S_0 = 1 if L = 0 and S_0 ≤ 2^Lρ^{−2(1−ν)} by 2.2.
For i = 1, …, n put P_i = k_i−k_{i−1}−1 ≥ 0, R_i = (δv_{i−1})^(k_i) and

    W_i = −(R_i/P(P_i)²)·Σ_{p=0}^{P_i} conj(δ_p)·z^{k_i−p},     v_i = v_{i−1} + W_i.

*Claim.* For 0 ≤ i ≤ n: (a) v_i has frequencies in [0,k_i] and v_i(0) = 1; (b) (δv_i)^(k) = 0 for 1 ≤ k ≤ L and k ∈ {k_1,…,k_i};
(c) ‖v_i‖ ≤ ‖v_{i−1}‖·P(k_i)/P(P_i) for i ≥ 1.
The case i = 0 was shown above. Let i ≥ 1. The frequencies k_i−p of W_i lie in [k_{i−1}+1, k_i], which gives (a) and shows that δW_i
has no coefficient at positions ≤ k_{i−1}; so the conditions at these positions are unchanged. At k_i,
(δW_i)^(k_i) = −(R_i/P(P_i)²)Σ_{p≤P_i}δ_pconj(δ_p) = −R_i, so (δv_i)^(k_i) = 0, which is (b). For (c): v_{i−1} has frequencies
m ≤ k_{i−1}, and k_i−m ≥ k_i−k_{i−1} = P_i+1. Hence R_i = Σ_mv̂_{i−1}(m)δ_{k_i−m} involves only the coefficients δ_q with
P_i < q ≤ k_i, and |R_i|² ≤ ‖v_{i−1}‖²(P(k_i)²−P(P_i)²) by the Cauchy–Schwarz inequality. Moreover ‖W_i‖² = |R_i|²/P(P_i)², and
W_i ⊥ v_{i−1} because their frequencies are disjoint. So
‖v_i‖² = ‖v_{i−1}‖²+|R_i|²/P(P_i)² ≤ ‖v_{i−1}‖²P(k_i)²/P(P_i)².
By (b), Lemma 2.3 applies to v = v_n, and (c) gives Theorem 1. ∎

*Remark.* For n = 1, L = 0, v_1 has the least norm among all v ∈ H² with v(0) = 1 and (δv)^(k_1) = 0; this least norm is
P(k_1)/P(k_1−1). In general the least norm is given by a Gram determinant (see Section 7), and the construction only gives an upper
bound for it.

**Proof of Theorem 2.** Since all k_i are integers, P_i = k_i−k_{i−1}−1 ≥ κ_{i−r}. Put g_s = P(κ_s)/P(κ_{s−1}) for integers s ≤ n. As
(κ_s) is non-decreasing, g_s ≥ 1, and g_s = 1 for s < 0. For i ≥ 1, κ_i = k_i, so
P(k_i)/P(P_i) ≤ P(κ_i)/P(κ_{i−r}) = Π_{s=i−r+1}^ig_s. In the product over 1 ≤ i ≤ n every g_s occurs at most r times, and
Π_{s≤n}g_s = P(k_n)/P(0) = P(k_n) (if n ≥ 1). Hence Π_iP(k_i)/P(P_i) ≤ P(k_n)^r ≤ ρ^{−r(1−ν)}. (For n = 0 the product is empty.) Insert
this and the bound for S_0 into Theorem 1. ∎

**Proof of Corollary 3.** We may replace F by a subset of measure exactly ν. Let L = 0 and r = R(θ). If i ≤ r, then κ_{i−r} = 0 <
k_i−k_{i−1}. If i > r, then k_{i−1} ≥ θ^{r−1}k_{i−r}, so k_i−k_{i−1} ≥ (θ−1)k_{i−1} ≥ (θ−1)θ^{r−1}k_{i−r} > k_{i−r}. So Theorem 2 applies.
*The distances ⌊(3/2)^j⌋.* They are strictly increasing: k_2−k_1 = 1, and k_{j+1}−k_j > ½(3/2)^j−1 > 0 for j ≥ 2. For i ≥ 5,
k_i−k_{i−1} > (3/2)^i−1−(3/2)^{i−1} = (27/16)(3/2)^{i−4}−1 ≥ (3/2)^{i−4} ≥ k_{i−4}, because (11/16)(3/2)^{i−4} ≥ (11/16)(3/2) > 1. For
i ≤ 4, κ_{i−4} = 0. So Theorem 2 holds with r = 4. (With r = 3 it fails at i = 5: k_5−k_4 = 7−5 = 2 = k_2.)
*Fibonacci distances* k_1 = 1, k_2 = 2, k_i = k_{i−1}+k_{i−2}: for i ≥ 4, k_i−k_{i−1} = k_{i−2} > k_{i−3}, and κ_{i−3} = 0 for i ≤ 3.
So Theorem 2 holds with r = 3. ∎

**Proof of Corollary 5.** Let f ≠ 0, ‖f‖ = 1, and choose F ⊂ {f = 0} with |F| = ν ∈ (R/(R+1), 1), R = R(θ); put ϑ = ν−R(1−ν) > 0.
*Step 1: f̂(0) = 0.* If Q is infinite, let J ≥ 1, N = q_J and g_J = Σ_{j>J}f̂(−q_j)z^{−q_j}; if Q is finite, let N = max(Q ∪ {1}), g_J = 0
and J = #Q. Then h = z^N(f−g_J) ∈ H², because f−g_J has no frequency below −N; ‖h‖ ≤ 1; on F, h = −z^Ng_J, so
∫_F|h|² ≤ ‖g_J‖² =: ρ_J², and ρ_J → 0 as J → ∞ (ρ_J = 0 if Q is finite). For
0 ≤ p < N, ĥ(p) = f̂(p−N) vanishes unless N−p ∈ {q_1,…,q_J}, because (f−g_J)^(−m) = f̂(−m) for 1 ≤ m ≤ N, and this vanishes for m ∉ Q.
So Setting (S) holds with L = 0 and head distances q_1,…,q_J (with ρ any number in (0,1] that is at least ρ_J), and Corollary 3 gives
|f̂(0)| = |ĥ(N)| ≤ √2ρ^ϑ. Letting J → ∞ (or ρ → 0 if ρ_J = 0) we get f̂(0) = 0.
*Step 2: f̂(−q_j) = 0 for every j.* Let f_j = z^{q_j}f. It vanishes on F, and for m ≥ 1, f̂_j(−m) = f̂(−m−q_j) = 0 unless
m = q_i−q_j for some i > j. The set Q_j = {q_i−q_j : i > j} is θ-lacunary: q_{i+1}−q_j ≥ θq_i−q_j = θ(q_i−q_j)+(θ−1)q_j ≥ θ(q_i−q_j).
Step 1 applied to f_j and Q_j gives f̂(−q_j) = f̂_j(0) = 0.
*Step 3.* Hence f ∈ H² and f vanishes on a set of positive measure, so f = 0, since log|f| ∈ L¹(𝕋) for 0 ≠ f ∈ H². ∎

## 4. Proof of Theorem 4

Put ν = 1−1/(2(r+3)), so that (r+3)(1−ν) = ½, and assume f ≠ 0, ‖f‖_{L²(ℝ)} = 1. By [SOS, Lemma 2.1(ii)] choose E_k ⊂ ℝ with |E_k| ≤ a_k
and ∫_{ℝ∖E_k}|f|² = α_f(a_k); then ‖f−fχ_{E_k}‖ → 0. By [SOS, Lemma 2.3] it suffices to show that for every fixed λ ∈ ℝ the numbers
∫_{E_k}f(x)e(−λx)dx tend to 0. Fix λ and let g(x) = e(−λx)f(x), so |g| = |f|, ĝ(ξ) = f̂(ξ+λ), and the numbers in question are ∫_{E_k}g.
All statements below hold for all large k. We drop k from t_{k,i}, ℓ_{k,i}, E_k.

**Step 1 (window and far part).** Let t_i = t_{k,i}+λ, J_i = J_{k,i}−λ = [−t_i−ℓ_i, −t_i] and W = Λ_k+|λ|. Note that ξ ∈ J_i means ξ+λ ∈ J_{k,i},
and that the J_i are ordered: t_{i+1} ≥ t_i+ℓ_i. Let i_0 be the least i with t_i ≥ θ′W (i_0 = ∞ if there is none), let
Λ′ = max(W, sup{|ξ| : ξ ∈ J_i, ξ < 0, i < i_0}), and Σ^far = ⋃_{i≥i_0}J_i. Since t_i < θ′W and ℓ_i ≤ c(θ)/a_k ≤ 1 for i < i_0,
Λ′ ≤ θ′W+1.
(a) *For i ≥ max(i_0,2): t_i ≥ θ′(t_{i−1}+ℓ_{i−1}).* We have t_i ≥ θ(t_{i−1}+ℓ_{i−1})−(θ−1)|λ|, and this is ≥ θ′(t_{i−1}+ℓ_{i−1})
if t_{i−1}+ℓ_{i−1} ≥ 2|λ|, because θ−θ′ = (θ−1)/2. This holds for i > i_0, since t_{i−1} ≥ t_{i_0} ≥ θ′W ≥ Λ_k ≥ 2|λ|. If i = i_0 and
t_{i−1}+ℓ_{i−1} < 2|λ|, then t_i ≥ θ′W ≥ 2θ′|λ| > θ′(t_{i−1}+ℓ_{i−1}), because W ≥ Λ_k ≥ 2|λ|.
(b) *t_{i_0} ≥ θ′Λ′ (if i_0 < ∞).* If Λ′ = W, this is the definition of i_0. Otherwise Λ′ = t_{i_0−1}+ℓ_{i_0−1} (the supremum is attained
at the last interval with i < i_0, because t_i+ℓ_i is non-decreasing), and (a) applies.
So Σ^far ⊂ (−∞, −Λ′).
(c) *If ξ < −Λ′ and ξ ∉ Σ^far, then ξ+λ ∈ ℝ_−∖Σ_k.* First, ξ+λ < −W+λ ≤ −Λ_k ≤ 0, so ξ+λ ∈ ℝ_− and ξ+λ ∉ [−Λ_k,0). If ξ+λ ∈ J_{k,i},
then ξ ∈ J_i; for i < i_0 this contradicts |ξ| > Λ′, for i ≥ i_0 it contradicts ξ ∉ Σ^far. So
∫_{(−∞,−Λ′)∖Σ^far}|ĝ|² ≤ ∫_{ℝ_−∖Σ_k}|f̂|².

**Step 2 (reduction).** Let a′ = (r+3)a_k = a_k/(2(1−ν)). Let ε_k = e^{−2Ca_kΛ_k}, choose T with ∫_{−∞}^{−T}|ĝ|² ≤ ε_k, and let
Σ^far_T = Σ^far ∩ [−T, 0); it has finite measure. Put δ_k = α_f(a_k)+∫_{ℝ_−∖Σ_k}|f̂|²+ε_k. Then 0 < δ_k ≤ 2e^{−Ca_kΛ_k} ≤ ½, and
∫_{ℝ∖E}|g|²+∫_{(−∞,−Λ′)∖Σ^far_T}|ĝ|² ≤ δ_k. [SOS, Lemma 2.6], applied to g and E with a′, Λ′, Σ^far_T, δ_k and u = u_3 = ¼, gives
ω ∈ [1/(4a′), 1/(2a′)]; F ⊂ 𝕋 with |F| ≥ 1−ω|E| ≥ 1−a_k/(2a′) = ν; L = ⌊4a′Λ′⌋; a finite set ℳ ⊂ {m ∈ ℤ : m ≤ −L−1, mω ∈ Σ^far}; and
h ∈ H² with ‖h‖ ≤ 1, ∫_F|h|² ≤ ρ² := (5/3)δ_k and h = Σ_{m∈ℳ}c_mz^{D+m}+z^{D−L}B, where B ∈ H² and D = max({L} ∪ {|m| : m ∈ ℳ}); and
|∫_Eg| ≤ 2(9.6a′)^{1/2}|B̂(L)|. We replace F by a subset of measure ν, and ρ ≤ 1 for large k.

**Step 3 (the head).** Let N = D and {k_1 < … < k_n} = {|m| : m ∈ ℳ}. The coefficients of h below D sit in [D−L, D−1] and at the
positions D−|m| < D−L, and ĥ(D) = B̂(L). So h is in Setting (S) with this N and L.
*Lacunarity.* The length of J_i is at most c(θ)/a_k = 1/(8a′) < 1/(4a′) ≤ ω, so J_i contains at most one point of ωℤ. If k_jω = |m|ω with
mω ∈ J_i and k_{j+1}ω = |m′|ω with m′ω ∈ J_{i′}, then i < i′ (the intervals are ordered by distance from 0), and by (a)
k_{j+1}ω ≥ t_{i′} ≥ θ′(t_{i′−1}+ℓ_{i′−1}) ≥ θ′(t_i+ℓ_i) ≥ θ′k_jω. By (b), k_1ω ≥ t_{i_0} ≥ θ′Λ′, so
k_1 ≥ 2a′θ′Λ′ ≥ ½θ′L.
*The hypothesis of Theorem 2 holds with this r:* for i < r, κ_{i−r} = 0 < k_i−k_{i−1} (note that k_1 > L = k_0 and r ≥ 2); for i = r and
L ≥ 1, k_r−k_{r−1} ≥ (θ′−1)k_{r−1} ≥ (θ′−1)θ′^{r−2}k_1 ≥ ½(θ′−1)θ′^{r−1}L > L = κ_0 (for L = 0 it is trivial); for i > r,
k_i−k_{i−1} ≥ (θ′−1)θ′^{r−1}k_{i−r} > 2k_{i−r} ≥ κ_{i−r}.

**Step 4 (conclusion).** Theorem 2 gives |B̂(L)| = |ĥ(N)| ≤ √2·2^Lρ^{ν−(r+2)(1−ν)} = √2·2^Lρ^{1/2} (also for L = 0, since ρ ≤ 1), and
ρ^{1/2} = ((5/3)δ_k)^{1/4} ≤ ((10/3)e^{−Ca_kΛ_k})^{1/4}. By Step 1, L ≤ 4a′Λ′ ≤ 4(r+3)a_k(θ′Λ_k+θ′|λ|+1). Therefore

    log|∫_Eg| ≤ O(1)+½log a_k+(4(r+3)θ′log 2−C/4)a_kΛ_k+O(a_k) → −∞,

because C > C*(θ) = 16(r+3)θ′log 2 and Λ_k → ∞. The last statement of Theorem 4 is the case Λ_k = κb_k, with C/κ in place of C. ∎

## 5. What remains: the obstruction

**5.1.** Theorem 1 holds for every head, but its product telescopes only for separated heads. If the head contains consecutive integers
k, k+1 at a large distance from the target, the factor for k+1 is P(k+1)/P(0), which can be of order ρ^{−(1−ν)}. In Problem Q this
happens when Σ contains intervals much longer than 1/a, or many points of the lattice in one scale, at unboundedly many scales. In
one scale the Euler-operator lemma [SOS, Lemma 6.1] handles arbitrary heads, but it pays the full depth log(1/ρ) in each scale, and
its iteration loses a factor per scale ([SOS, Theorem D]).

**5.2. Proposition 6 (exact one-step factor for a block) [proved].** In setting (S) let v be a polynomial with v(0) = 1 and frequencies ≤ κ,
and let B = {A+1, …, A+s} with A ≥ κ. Among all polynomials W with frequencies in (κ, A+s] and (δ(v+W))^(k) = 0 for k ∈ B, there is one
with
‖v+W‖ ≤ ‖v‖·sup{‖(cδ)_{≤A+s}‖/‖(cδ)_{≤A+s−κ−1}‖ : c ≠ 0 a polynomial of degree < s}, where g_{≤x} = Σ_{q≤x}ĝ(q)z^q.
*Proof.* Let R_j = (δv)^(A+j), 1 ≤ j ≤ s. For c = Σ_{j=1}^sc_jz^{s−j} we have Σ_jc_jδ_{A+j−m} = (cδ)^(A+s−m). Hence
Σ_jc_j(δW)^(A+j) = Σ_{m>κ}Ŵ(m)(cδ)^(A+s−m) and Σ_jc_jR_j = Σ_{m≤κ}v̂(m)(cδ)^(A+s−m). By duality in ℓ² there is W with
(δW)^(A+j) = −R_j for all j and ‖W‖² = sup_c|Σ_jc_jR_j|²/‖(cδ)_{≤A+s−κ−1}‖² ≤ ‖v‖²sup_c‖(cδ)_{[A+s−κ,A+s]}‖²/‖(cδ)_{≤A+s−κ−1}‖². The
denominators do not vanish, because the coefficient of lowest order of cδ is that of c. Since W ⊥ v, the claim follows. ∎
For s = 1 this is the step in Theorem 1. **The missing piece.** Treat a head that is a union of blocks B_i = {A_i+1,…,A_i+s_i} at
lacunary distances block by block with Proposition 6. What is needed is a bound C^{Σs_i}·ρ^{−τ(1−ν)}, with absolute C and τ, for the
product over i of the suprema. It would follow from a one-step bound (*local block lemma*): the supremum is at most
C^s(P(A+s)/P(κ′))^τ whenever 0 ≤ κ′ ≤ η(A−κ) and s ≤ A+1, for some absolute C, τ, η > 0; then the telescoping of §3 works with the
separation A_i−κ_{i−1} ≥ κ_{i−r}/η. For s = 1 it is trivial (C = τ = η = 1). This would give (L*) for heads that are unions of blocks at
lacunary distances, and Problem Q for spectral sets that are unions of intervals of any lengths at lacunary distances; the restriction
s ≤ A+1 is harmless there, because |Σ| ≤ b and the window may be taken at least as long as b. The block next to the target needs no such
bound: its cost is at most 2^sρ^{−2(1−ν)} by 2.2.
*Heuristic remark (not used).* The supremum uses the best c for each block, and a polynomial c of degree s−1 can vanish near places
where δ has already become large. In a set F that is refined at s far apart places, one after the other at s different scales, the
one-step bounds may therefore count the same growth up to about s times. So the local block lemma may be false with an absolute τ, and
one may need an argument that bounds the product over all blocks directly. This would be a loss of the block-by-block construction,
not necessarily of the exact cost: in all computed examples (n ≤ 20) the exact cost stays below P^{1.25} (Section 6).

**5.3. Attempts in the opposite direction.** The exact cost of a head is 1/dist(e_0, V), where V is spanned by the vectors
(δ_k, …, δ_0, 0, …), k in the head. For single terms the costs telescope and are together at most ρ^{−(1−ν)}, so a counterexample to (L*)
must use interactions between the terms. The two natural candidates, additive resonances (Fibonacci distances) and sets
𝕋∖F = {Σ_scos(2πk_sx+φ_s) > τ} whose Fourier coefficients at the head frequencies are as large as possible, turned out to be harmless:
Corollary 3 covers lacunary heads for every F of large measure, and in the exact computations
for heads with several terms per scale (Section 6, n ≤ 20) the cost per head term did not grow with the number of scales. I found no
counterexample.

## 6. Numerics [numerical; not used in the proofs] (`code_A/`)
All values are computed in ball arithmetic from the exact Gram formula for the least norm of a certificate, for sets F whose
complement is a union of arcs. (A first series of runs truncated the power series of δ at order 10 because of a default setting of the
library; those runs were discarded, and all outputs below are from the repeated runs.)
* `check_tel.py`, `check_tel.out`: 56 models with 1600 bits; heads ⌊2.5^j⌋+1, ⌊(3/2)^j⌋, 2^j−1, Fibonacci and random heads with ratios
  about 1.3–1.8, the random ones also with a near block L = 3, 6; |𝕋∖F| = 0.15; log(1/ρ) = 10, 40. In all models the conditions
  (δv)^(k) = 0 hold, and least norm ≤ ‖v_n‖ ≤ S_0ΠP(k_i)/P(P_i) ≤ S_0P(k_n)^r. The construction can be far from optimal: in one random
  model with log(1/ρ) = 40, log(least norm) = 0.56 and log‖v_n‖ = 2.60.
* `end_to_end.py`, `end_to_end.out`: independent of the certificate code. For three lacunary heads, F^c a union of six arcs, |F| between
  0.80 and 0.86, log(1/ρ) = 3, 5, the maximum of |ĥ(N)| over h with these head distances and frequencies ≤ N+400 and ∫|h|²|Ω|² ≤ 1 was
  computed directly from the Gram matrix of exponentials. It lies between 0.94 and 1 times ρ^ν·(least norm), as it should (the
  truncation gives a lower bound), and below the bound of Theorem 2; the maximizer satisfies ‖h‖ ≤ 1 and ∫_F|h|² ≤ ρ².
* `run1.py`, `run1.out`: exact costs for heads ⌊4·1.5^j⌋, Fibonacci from 3, 2^j and the dense block {1,…,n}, n ≤ 10, |𝕋∖F| = 0.25,
  log(1/ρ) = 2n, 4n: for the lacunary heads log(cost)/n decreases for n ≥ 4 (for example from 0.79 at n = 2 to 0.18 at n = 10 for
  ⌊4·1.5^j⌋ and log(1/ρ) = 4n); for the dense block and log(1/ρ) = 4n it stays between 1.13 and 1.22.
* `run_blocks.py`, `run_blocks.out`: heads {3^i, …, 3^i+s−1}, i ≤ 5, s ≤ 4, log(1/ρ) = 6n, 20n: from two blocks on, the cost per term
  decreases with the number of blocks, and the exact cost is at most P^{1.25}, where P is the norm of δ up to the largest head distance; the block-by-block
  construction of Proposition 6 reaches P^{1.54}.
* `run_blocks_far.py`, `run_blocks_far.out`: blocks of length s = 2, 4, 8 at distances 10s·4^i: the cost is at most P^{0.04}.
* `rsep_check.py`: the least r in Theorem 2 in integer arithmetic: 4 for ⌊(3/2)^j⌋, j ≤ 400; 3 for 300 Fibonacci numbers.

## 7. Literature and credit
* **Lemma 2.3: KNOWN.** The dual condition (ψ ∈ H², ψ(0) = 1, ψ̂ = 0 at the head distances) is in
  `targets/semi-one-sided/constructor_B.md`, §6.4, and the exact formula for the least norm by a Gram matrix in
  `targets/semi-one-sided/constructor_A.md`, §8. In prediction theory such formulas for missing or additional observations at arbitrary
  places are standard: T. Nakazi, Studia Math. 78 (1984), 7–14 (blocks); R. Cheng, M. Pourahmadi, Statist. Probab. Lett. 33 (1997),
  341–346; P. Bondon, Stochastic Process. Appl. 98 (2002), 67–76; M. Pourahmadi, A. Inoue, Y. Kasahara, Proc. Amer. Math. Soc. 135
  (2007), 1233–1239. I found no bounds for sparse places in this literature.
* **New point.** `constructor_B.md` of that target, §7, lists "iterated dual corrections" as failed, because each correction re-created
  earlier coefficients. Here the i-th correction uses only the frequencies in the gap (k_{i−1}, k_i], so it leaves all earlier conditions
  untouched, and it is weighted with the first coefficients of δ; its cost is then the local growth ratio P(k_i)/P(k_i−k_{i−1}−1), and
  these ratios telescope for separated heads.
* **Heads in (L*).** Previously known: heads in boundedly many scales, heads with the gcd condition ([SOS, Theorem G]), sets F with arcs
  or combs ([SOS, Theorem E]). The case of lacunary heads with small ratio was open ([SOS, Section 11 and Remark 10.4(d)]).
* **Lacunary spectra.** O. Kovrizhkin (Contemp. Math. 320 (2003), 249–257) proved a Logvinenko–Sereda theorem for functions with
  spectrum in unit intervals at lacunary points, under the extra assumption that the thickness is close to 1 or the intervals are
  short; M. Saucedo and S. Tikhonov (J. Geom. Anal. 36 (2026), no. 9, doi:10.1007/s12220-026-02555-1, arXiv:2603.21950) removed it for
  positive frequencies. There the whole spectrum is lacunary; here it also contains a half-line, which is the essential difficulty.
* **Corollary 5.** G. Kozma and A. Olevskii (J. Anal. Math. 121 (2013), 279–298, end of §4) ask how sparse Q must be so that −Q ∪ ℤ_+
  is a "Privalov spectrum" (a series with these frequencies that converges to 0 on a set of positive measure has all coefficients 0); by
  a translation argument they show it for Q = {2^n} and for very rapidly increasing Q. Corollary 5 is a version for L² functions and
  for sets of measure > R(θ)/(R(θ)+1), valid for every Hadamard lacunary Q. It does not answer their question.
* **Verdict.** Theorems 1, 2, 4 and Corollaries 3, 5 (and Proposition 6): NEW AS FAR AS WE CAN TELL. Searches (22 December 2026):
  prediction with missing values and sparse gaps; Turán-type lemmas for H² with sparse heads; Privalov and Menshov spectra; functions with
  lacunary negative spectrum vanishing on a set of positive measure.

## 8. Points an auditor should attack
1. Lemma 2.3: the identity Σû(m)ĥ(N−m), the case m > N, and the case L = N.
2. Theorem 1, (c): that R_i involves only δ_q with q > P_i (this removes a factor 2^{n/2} and makes the bound independent of n), and
   that W_i leaves the earlier conditions unchanged.
3. Theorem 2: the multiplicity count, including κ_0 = L, κ_j = 0 for j < 0, and i ≤ r.
4. Theorem 4, Step 1: the shift by λ (for both signs), the absorption of near intervals in the window, the inequality t_{i_0} ≥ θ′Λ′.
5. Theorem 4, Steps 2 and 3: [SOS, Lemma 2.6] with a′ = (r+3)a_k; at most one lattice point per interval; the case i = r in the
   separation condition (this is why r is defined with the constant 2 and with θ′ instead of θ).
6. Corollary 5: that the tail g_J enters only through ρ_J → 0 (this needs a bound independent of n), and the lacunarity of
   {q_i−q_j : i > j}.

## 9. Proposed sheet text (LaTeX)

```latex
\item[(8)] \emph{Lacunary heads} (fourth pass). For $\theta>1$ let $R=R(\theta)=\min\{r\ge1:(\theta-1)\theta^{r-1}>1\}$. Let $h$, $N$,
$\rho$ and $F$ be as in (4), $|F|\ge\nu$, and let the head be contained in $\{N-k_1,\dots,N-k_n\}$ with $k_{i+1}\ge\theta k_i$. Then
$|\hat h(N)|\le\sqrt2\,\rho^{\nu-R(1-\nu)}$, with no dependence on $n$. So the missing lemma holds for all lacunary heads when
$|F|>R/(R+1)$, without arithmetic conditions; for the head $\{N-\lfloor(3/2)^j\rfloor\}$ it holds when $|F|>\frac45$. Consequently, for
every $\theta>1$ there are $c,C^*>0$ such that $f\equiv0$ if for some $a_k,\Lambda_k\to\infty$ and $C>C^*$
\[
e^{Ca_k\Lambda_k}\Bigl(\alpha_f(a_k)+\int_{\mathbb R_-\setminus\Sigma_k}|\hat f|^2\Bigr)\to0,
\]
where $\Sigma_k$ is the union of $[-\Lambda_k,0)$ and of any number of intervals of length at most $c/a_k$ whose distances from $0$ grow
at least like $\theta^i$. So the logarithm is not needed when the far part of the spectral set consists of short intervals at
lacunary distances, for any number of scales. The same bound gives: an $f\in L^2(\mathbb T)$ whose negative frequencies lie in $-Q$, $Q$
lacunary with ratio $\theta$, and which vanishes on a set of measure $>R/(R+1)$, is $0$.\\
\emph{Proof in brief.} Let $\Omega$ be the outer function with $|\Omega|=\rho^{-1}$ on $F$ and $|\Omega|=1$ off $F$, let
$\delta=\Omega/\Omega(0)$, and let $P(x)$ be the $\ell^2$ norm of the Taylor coefficients of $\delta$ up to $x$. By duality
$|\hat h(N)|\le\sqrt2\,\rho^\nu\|v\|_2$ for every polynomial $v$ with $v(0)=1$ for which $\delta v$ has no coefficients at the positions
$k_i$. Such a $v$ is built one position at a time; the $i$-th correction uses only the frequencies in $(k_{i-1},k_i]$, so it does not
disturb the earlier conditions, and it is weighted with the first $k_i-k_{i-1}$ coefficients of $\delta$. It multiplies $\|v\|_2$ by at
most $P(k_i)/P(k_i-k_{i-1}-1)$, and for lacunary $k_i$ the product of these ratios telescopes to at most $P(\infty)^R\le\rho^{-R(1-\nu)}$.\\
\emph{Credit.} New as far as we can tell; the duality is standard in prediction theory (Nakazi, Bondon, Pourahmadi--Inoue--Kasahara). The
method does not treat heads with several terms per scale at many scales, in particular spectral intervals much longer than $1/a$.
```

Bibliography entries (new): P. Bondon, *Prediction with incomplete past of a stationary process*, Stochastic Process. Appl. 98 (2002),
no. 1, 67–76, doi:10.1016/S0304-4149(01)00116-8. O. Kovrizhkin, *The uncertainty principle for relatively dense sets and lacunary
spectra*, Harmonic Analysis at Mount Holyoke, Contemp. Math. 320 (2003), 249–257, doi:10.1090/conm/320/05611. M. Saucedo,
S. Tikhonov, *A Logvinenko–Sereda theorem for lacunary spectra*, J. Geom. Anal. 36 (2026), no. 9, doi:10.1007/s12220-026-02555-1.
M. Pourahmadi, A. Inoue, Y. Kasahara, *A prediction problem in L²(w)*, Proc. Amer. Math. Soc. 135 (2007), no. 4, 1233–1239,
doi:10.1090/S0002-9939-06-08575-3. Already in the bibliography of the paper: Nakazi, Kozma–Olevskii.

---

## Errata after the audit (22 December 2026)

Both checks found all claims and proofs correct (`audit_hostile_A.md`, `blind_reconstruction_A.md`; record: `AUDIT.md`). The text above was not changed.

- **E1 (credit, F1 of the audit; Sections 7 and 9).** Corollary 5 is a statement on pseudocontinuation of lacunary series, and this literature has to be named. R. G. Douglas, H. S. Shapiro, A. L. Shields, Ann. Inst. Fourier 20 (1970), no. 1, 37–76, Theorems 2.5.1, 2.5.5: no pseudocontinuation of bounded characteristic across 𝕋. B. Jöricke, Zap. Nauchn. Sem. LOMI 126 (1983), 88–96 (J. Soviet Math. 27 (1984), 2481–2486), Theorem 1: the uniqueness statement for **every** set of positive measure if q_{j+1} is a multiple of q_j. J. M. Anderson, J. Clunie, Complex Variables 3 (1984), 33–44, Theorem 3: f = 0 on an interval, Q of density zero. V. Havin, B. Jöricke, *The Uncertainty Principle in Harmonic Analysis* (1994), Part One, Chapter 1. E. Abakumov, Michigan Math. J. 42 (1995), 277–299; A. B. Aleksandrov, J. Math. Sci. 92 (1998), 3550–3559, and Algebra i Analiz 9 (1997), no. 1, 3–31. New in Corollary 5, as far as we can tell: lacunary Q that are not divisibility chains, for sets that contain no interval.
- **E2 (wording, F3; Section 9).** "whose distances from 0 grow at least like θ^i" must be replaced by the condition of Theorem 4, t_{i+1} ≥ θ(t_i+ℓ_i). The sheet has the exact condition.
- **E3 (bibliography, F4).** Saucedo–Tikhonov: Paper No. 308. Cheng–Pourahmadi: Statist. Probab. Lett. 33 (1997), no. 4.
- **E4 (improvements from the blind reconstruction).** In Theorem 2 the condition for i = r (k_r−k_{r−1} > L) is not needed. In Theorem 4 every c < 1/(4(R(θ)+3)) and C* = 16(R(θ)+3)log 2 are enough. The sheet uses these constants.
- **E5.** The condition |F| > R(θ)/(R(θ)+1) in Corollary 5 can probably be dropped: Theorem U in Section 5 of `audit_hostile_A.md`. This is an addition of the auditor and has not been checked independently.
- **E6 (cosmetic).** The header of `code_A/check_tel.py` says 400 bits, the program uses 1600. In Section 6 the cost per term for the head 2^j and log(1/ρ) = 2n does not decrease from n = 4 to n = 6 (0.403, 0.404).
