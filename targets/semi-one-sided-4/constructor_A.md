Curated by Paata Ivanisvili

# Constructor report A — N134: heads at lacunary distances cost no logarithm (semi-one-sided-4)

Tuesday 22 December 2026. Started 02:15 PT; this version 04:05 PT. References "[SOS, …]" are to the project paper
`paper/semi-one-sided/main.tex` (version 3), which contains the reduction and all earlier results on the problem.

**Status: PARTIAL.** Proved: (1) a dual estimate for the target coefficient of an H² function that is small on a set F of
measure ν, for every sparse head, by an explicit product that telescopes when the head distances are separated (Theorems 1, 2);
(2) the missing lemma (L*) of [SOS] for every head whose distances from the target grow at least geometrically with any fixed
ratio θ > 1, for all sets F of measure ν > R(θ)/(R(θ)+1), with constant 2 (Corollary 3). This covers the example left open in
[SOS, Section 11] (k_j = ⌊(3/2)^j⌋, for |F| > 4/5) and the Fibonacci head (|F| > 3/4); (3) Problem Q without the logarithm
when, besides a near window, the large values of f̂ on ℝ_− lie in short intervals (length ≤ c/a) at lacunary distances, with no
bound on the number of scales (Theorem 4). Not proved: (L*) for heads with several terms per scale spread over many scales, and
Problem Q in general. The exact obstruction is described in Section 5.

---

## Claims

**Setting (S).** 𝕋 = ℝ/ℤ with normalized Lebesgue measure |·|, e(x) = e^{2πix}; functions of z = e(x) are identified with
functions on 𝕋. Let F ⊂ 𝕋 be measurable, |F| = ν ∈ (0,1), 0 < ρ ≤ 1, N ≥ 1 an integer, and h ∈ H² with ‖h‖_2 ≤ 1 and
∫_F|h|² ≤ ρ². Let 0 ≤ L < N be an integer and L < k_1 < … < k_n ≤ N integers (n ≥ 0) such that ĥ(p) = 0 for every integer
0 ≤ p < N−L with N−p ∉ {k_1,…,k_n}. (So the nonzero coefficients of h below N are at the positions N−k_i and in the block
N−L ≤ p ≤ N−1.)
Let D be the outer function with |D| = ρ^{−1} on F and |D| = 1 on 𝕋∖F, δ = D/D(0) = Σ_{q≥0}δ_qz^q and
P(x) = (Σ_{0≤q≤x}|δ_q|²)^{1/2} for x ≥ 0. Then P is non-decreasing, P(0) = 1 and P ≤ ρ^{−(1−ν)}.

**Theorem 1.** In setting (S), with k_0 = L,

    |ĥ(N)| ≤ √2·ρ^ν·S_0·Π_{i=1}^n(1 + P(k_i)²/P(k_i−k_{i−1}−1)²)^{1/2},

where S_0 = 1 if L = 0, and S_0 ≤ 2^Lρ^{−2(1−ν)} if L ≥ 1.

**Theorem 2.** In setting (S), let r ≥ 1 and suppose that k_i − k_{i−1} > κ_{i−r} for 1 ≤ i ≤ n, where κ_0 = L, κ_j = k_j for
j ≥ 1 and κ_j = 0 for j < 0. Then |ĥ(N)| ≤ √2·2^{n/2}·S_0·ρ^{ν−r(1−ν)}.

**Corollary 3 (lacunary heads).** For θ > 1 let R(θ) = min{r ≥ 1 : (θ−1)θ^{r−1} > 1}. If L = 0 and k_{i+1} ≥ θk_i for
1 ≤ i < n, then |ĥ(N)| ≤ 2^nρ^{ν−R(θ)(1−ν)} for n ≥ 1. So the inequality of (L*) holds, with C = 2 and
ϑ = ν − R(θ)(1−ν) > 0, for all θ-lacunary heads and all F with |F| ≥ ν, for every fixed ν > R(θ)/(R(θ)+1); for example R = 1
for θ > 2, R(2) = 2, R(3/2) = 3. For the head distances k_j = ⌊(3/2)^j⌋ (1 ≤ j ≤ n) Theorem 2 applies with r = 4, and for
the Fibonacci numbers 1, 2, 3, 5, 8, … with r = 3.

**Theorem 4 (Problem Q, narrow bumps at lacunary distances).** Let θ > 1 and κ ≥ 1. There are c = c(θ) > 0 and
C* = C*(θ,κ) < ∞ with the following property. Let f ∈ L²(ℝ) and let a_k, b_k → ∞. For each k let 0 ≤ Λ_k ≤ κb_k, and let
J_{k,i} = [−t_{k,i}−ℓ_{k,i}, −t_{k,i}] (i = 1, 2, …, finitely or infinitely many, t_{k,1} ≥ 0) be intervals with
ℓ_{k,i} ≤ c/a_k and t_{k,i+1} ≥ θ(t_{k,i}+ℓ_{k,i}) for all i. Put Σ_k = [−Λ_k, 0) ∪ ⋃_iJ_{k,i} and assume |Σ_k| ≤ b_k. If

    e^{Ca_kb_k}(α_f(a_k) + ∫_{ℝ_−∖Σ_k}|f̂|²) → 0      for some C > C*,

then f ≡ 0. (α_f(a) = inf_{|E|≤a}∫_{ℝ∖E}|f|², f̂(ξ) = ∫f(x)e^{−2πixξ}dx, ℝ_− = (−∞,0).)

---

## 1. Claim ledger
| Claim | Tag |
|---|---|
| Theorem 1, Theorem 2, Corollary 3 | [proved] §3 |
| Theorem 4 | [proved] §4, given the verified reduction [SOS, Lemma 2.6] and [SOS, Lemmas 2.1, 2.3] |
| (L*) for heads with unboundedly many terms per scale over unboundedly many scales; Problem Q in general | [open]; obstruction in §5 |
| Numerical checks | [numerical] §6 |

## 2. Preliminaries
**2.1. The weight.** log|D| = log(1/ρ)·χ_F is bounded, so D and 1/D are in H^∞, D(0) = exp∫log|D| = ρ^{−ν}, and
‖δ‖_2² = ρ^{2ν}∫|D|² = ρ^{2ν}(νρ^{−2}+1−ν) ≤ ρ^{−2(1−ν)}, because νρ^{−2}+1−ν ≤ ρ^{−2}. This gives P ≤ ρ^{−(1−ν)}; the other
properties of P are clear (δ_0 = 1).

**2.2. Coefficients of 1/δ.** For |z| ≤ 1/2 the Poisson kernel at z is at most 3, so ∫P_zχ_{𝕋∖F} ≤ 3(1−ν). As δ is outer,
log|δ(z)| = ∫P_zlog|δ| = log(1/ρ)(∫P_zχ_F − ν) ≥ log(1/ρ)(1−3(1−ν)−ν) = −2(1−ν)log(1/ρ). Let 1/δ = Σε_kz^k. By Parseval's
identity on |z| = 1/2, Σ_k|ε_k|²4^{−k} ≤ ρ^{−4(1−ν)}. Hence (Σ_{k≤L}|ε_k|²)^{1/2} ≤ 2^Lρ^{−2(1−ν)}.

**Lemma 2.3 (dual certificate).** In setting (S) let v be a polynomial with v(0) = 1 and (δv)^(k) = 0 for every
k ∈ {1,…,L} ∪ {k_1,…,k_n}. Then |ĥ(N)| ≤ √2·ρ^ν·‖v‖_2.
*Proof.* Let u = δv ∈ H². Then û(0) = 1 and û(k) = 0 for the listed k. Since h, u ∈ L²,
∫_𝕋h(x)e(−Nx)u(x)dx = Σ_{m≥0}û(m)ĥ(N−m). The term m = 0 is ĥ(N). For 1 ≤ m ≤ N either m is one of the listed numbers and
û(m) = 0, or ĥ(N−m) = 0 by the hypothesis on the head; for m > N, ĥ(N−m) = 0. So the integral equals ĥ(N), and
|ĥ(N)| ≤ ∫|h||D|·|v|/D(0) ≤ ρ^ν‖v‖_2(∫|h|²|D|²)^{1/2}, and ∫|h|²|D|² = ρ^{−2}∫_F|h|²+∫_{𝕋∖F}|h|² ≤ 2. ∎

## 3. Proofs of Theorems 1, 2 and Corollary 3
**Construction (Theorem 1).** Let v_0 = Σ_{k=0}^Lε_kz^k. Then v_0(0) = 1, (δv_0)^(k) = Σ_{m≤k}ε_mδ_{k−m} = 0 for 1 ≤ k ≤ L (only
ε_0,…,ε_k with k ≤ L enter, and δ·(1/δ) = 1), and ‖v_0‖_2 = 1 if L = 0, ‖v_0‖_2 ≤ 2^Lρ^{−2(1−ν)} in general by 2.2. For
i = 1,…,n let P_i = k_i−k_{i−1}−1 ≥ 0 (k_0 = L), R_i = (δv_{i−1})^(k_i) and

    W_i = −(R_i/P(P_i)²)·Σ_{p=0}^{P_i}conj(δ_p)z^{k_i−p},      v_i = v_{i−1}+W_i.

The frequencies k_i−p of W_i lie in [k_{i−1}+1, k_i]. By induction v_{i−1} has frequencies in [0, k_{i−1}], so:
* (δW_i)^(k) = 0 for k ≤ k_{i−1}, and all constraints at positions ≤ k_{i−1} remain true for v_i;
* (δW_i)^(k_i) = −(R_i/P(P_i)²)Σ_{p≤P_i}|δ_p|² = −R_i, so (δv_i)^(k_i) = 0;
* W_i ⊥ v_{i−1} in L², and ‖W_i‖_2 = |R_i|/P(P_i). By the Cauchy-Schwarz inequality
  |R_i| = |Σ_{m≤k_i}v̂_{i−1}(m)δ_{k_i−m}| ≤ ‖v_{i−1}‖_2P(k_i).
Hence ‖v_i‖_2² = ‖v_{i−1}‖_2²+‖W_i‖_2² ≤ ‖v_{i−1}‖_2²(1+P(k_i)²/P(P_i)²), and v_n(0) = v_0(0) = 1, since W_i has only positive
frequencies. Lemma 2.3 with v = v_n gives Theorem 1. ∎

*Remark.* For n = 1, L = 0 this v is optimal: the minimum of ‖v‖_2 over all v ∈ H² with v(0) = 1 and (δv)^(k_1) = 0 is
P(k_1)/P(k_1−1). By duality, the supremum of |ĥ(N)| over all h with this head and ∫|h|²|D|² ≤ 1 is ρ^ν times the minimum of ‖v‖_2,
for every head; Theorem 1 bounds this minimum.

**Proof of Theorem 2.** Put κ_i = k_i for i ≥ 1. By hypothesis P_i = k_i−k_{i−1}−1 ≥ κ_{i−r}, so P(k_i)/P(P_i) ≤ P(κ_i)/P(κ_{i−r}) =
Π_{s=i−r+1}^ig_s, where g_s = P(κ_s)/P(κ_{s−1}) ≥ 1, because (κ_s) is non-decreasing. In the product over i = 1,…,n every g_s
occurs at most r times, and Π_sg_s over all s ≤ n equals P(k_n)/P(0) = P(k_n). So Π_iP(k_i)/P(P_i) ≤ P(k_n)^r ≤ ρ^{−r(1−ν)}.
Since P(k_i) ≥ P(P_i), (1+x²)^{1/2} ≤ √2x for x ≥ 1 gives the claim. ∎

**Proof of Corollary 3.** Let L = 0, r = R(θ). For i ≤ r we have κ_{i−r} = 0 < k_i−k_{i−1}. For i > r,
k_i−k_{i−1} ≥ (θ−1)k_{i−1} ≥ (θ−1)θ^{r−1}k_{i−r} > k_{i−r}. So Theorem 2 applies, and √2·2^{n/2} ≤ 2^n for n ≥ 1.
*The head ⌊(3/2)^j⌋.* k_j = ⌊(3/2)^j⌋ is strictly increasing for j ≥ 1. For i ≥ 5, k_i−k_{i−1} > (3/2)^i−1−(3/2)^{i−1} =
½(3/2)^{i−1}−1 = (27/16)(3/2)^{i−4}−1 > (3/2)^{i−4} ≥ k_{i−4}, since (11/16)(3/2)^{i−4} ≥ (11/16)(3/2) > 1. For i ≤ 4 we have
κ_{i−4} = 0. So r = 4. *Fibonacci:* k_i−k_{i−1} = k_{i−2} > k_{i−3} for i ≥ 4, and κ_{i−3} = 0 for i ≤ 3. So r = 3. ∎

## 4. Proof of Theorem 4
Let θ′ = (1+θ)/2, r = min{r ≥ 2 : (θ′−1)θ′^{r−1} > 2}, ν = 1−1/(2(r+3)) and c = (1−ν)/4. Fix λ ∈ ℝ. By [SOS, Lemma 2.1] choose
E_k ⊂ ℝ with |E_k| ≤ a_k and ∫_{ℝ∖E_k}|f|² = α_f(a_k); then ‖f−f_{E_k}‖_2 → 0 (f_E = fχ_E). We show f̂_{E_k}(λ) → 0; by
[SOS, Lemma 2.3] this proves f ≡ 0. We may assume ‖f‖_2 = 1 (if f ≠ 0).

**Step 1 (window and far part).** Let g(x) = e^{−2πiλx}f(x); so |g| = |f|, ĝ(ξ) = f̂(ξ+λ), ĝ_{E_k}(0) = f̂_{E_k}(λ). Let
J_i = J_{k,i}−λ, with distances t_i = t_{k,i}+λ from 0, and W_k = max(Λ_k,b_k)+|λ|. Let i_0 be the smallest index with
t_{i_0} ≥ θ′W_k (i_0 = ∞ if there is none). Let Λ′_k = max(W_k, sup{|ξ| : ξ ∈ J_i∩ℝ_−, i < i_0}) and Σ^far_k = ⋃_{i≥i_0}J_i.
For large k:
* Λ′_k ≤ θ′W_k+1 ≤ θ′(κ+2)b_k, because the intervals J_i with i < i_0 have t_i < θ′W_k and length ≤ c/a_k ≤ 1.
* If i > i_0 or if i = i_0 and Λ′_k > W_k, then the previous interval J_{i−1} has t_{i−1}+ℓ_{k,i−1} ≥ b_k. (In the second case it
  attains the supremum defining Λ′_k, up to a point.) Since t_i ≥ θ(t_{i−1}−λ+ℓ_{k,i−1})+λ and θ−θ′ = (θ−1)/2, for large k
  t_i ≥ θ′(t_{i−1}+ℓ_{k,i−1}). In particular t_{i_0} ≥ θ′Λ′_k in all cases, and t_{i+1} ≥ θ′(t_i+ℓ_{k,i}) for i ≥ i_0.
* Let ξ < −Λ′_k, ξ ∉ Σ^far_k. Then ξ+λ < 0 and ξ+λ ∉ Σ_k: otherwise ξ ∈ [−Λ_k−λ, −λ) or ξ ∈ J_i for some i < i_0, and both are
  impossible, since |ξ| > Λ′_k ≥ Λ_k+|λ| in the first case and |ξ| ≤ Λ′_k in the second. So
  ∫_{(−∞,−Λ′_k)∖Σ^far_k}|ĝ|² ≤ ∫_{ℝ_−∖Σ_k}|f̂|².

**Step 2 (reduction).** Let a′_k = a_k/(2(1−ν)) = (r+3)a_k ≥ a_k and
δ_k = α_f(a_k)+∫_{ℝ_−∖Σ_k}|f̂|²+e^{−2Ca_kb_k}; then δ_k → 0 and δ_k ≤ 2e^{−Ca_kb_k} for large k. Apply [SOS, Lemma 2.6] to g, E_k,
a′_k (in place of a), Λ′_k, Σ^far_k, δ_k and u = u_3 = 1/4. It gives ω ∈ [1/(4a′_k), 1/(2a′_k)], F ⊂ 𝕋 with
|F| ≥ 1−ω|E_k| ≥ 1−a_k/(2a′_k) = ν, L = ⌊4a′_kΛ′_k⌋, a finite set ℳ ⊂ {m ∈ ℤ : m ≤ −L−1, mω ∈ Σ^far_k} with
#ℳ ≤ 16a′_kb_k, and h ∈ H² with ‖h‖_2 ≤ 1, ∫_F|h|² ≤ ρ² := (5/3)δ_k,
h = Σ_{m∈ℳ}c_mz^{D+m}+z^{D−L}B, where D = max({L} ∪ {|m| : m ∈ ℳ}) and B ∈ H², and |ĝ_{E_k}(0)| ≤ 2(9.6a′_k)^{1/2}|B̂(L)|.
Shrinking F we may assume |F| = ν. For large k, ρ ≤ 1.

**Step 3 (the head).** The target is ĥ(D) = B̂(L). Below D, h has nonzero coefficients only in the block [D−L,D−1] and at the
positions D−|m|, m ∈ ℳ. So h is in setting (S) with N = D, this L, and {k_1 < … < k_n} = {|m| : m ∈ ℳ}, n = #ℳ.
Each J_i, i ≥ i_0, has length ≤ c/a_k < 1/(4a′_k) ≤ ω, so it contains at most one point of ωℤ. If |m| < |m′| are in {k_j}, with
mω ∈ J_i, m′ω ∈ J_{i′}, then i < i′ and |m′|ω ≥ t_{i′} ≥ θ′(t_i+ℓ_{k,i}) ≥ θ′|m|ω. So k_{j+1} ≥ θ′k_j. Moreover
k_1 ≥ t_{i_0}/ω ≥ 2a′_kθ′Λ′_k ≥ (θ′/2)L.
The hypothesis of Theorem 2 holds with this r: for i < r, κ_{i−r} = 0 < k_i−k_{i−1} (note k_1 > L); for i = r,
k_r−k_{r−1} ≥ (θ′−1)θ′^{r−2}k_1 ≥ (θ′−1)θ′^{r−1}L/2 > L if L > 0; for i > r,
k_i−k_{i−1} ≥ (θ′−1)θ′^{r−1}k_{i−r} > k_{i−r}.

**Step 4 (conclusion).** Theorem 2 and S_0 ≤ 2^Lρ^{−2(1−ν)} give
|B̂(L)| ≤ √2·2^{n/2+L}ρ^{ν−(r+2)(1−ν)} = √2·2^{n/2+L}ρ^{1/2}, because ν−(r+2)(1−ν) = 1−(r+3)(1−ν) = 1/2. With
n ≤ 16(r+3)a_kb_k and L ≤ 4(r+3)θ′(κ+2)a_kb_k for large k, and ρ^{1/2} ≤ (4e^{−Ca_kb_k})^{1/4},

    log|f̂_{E_k}(λ)| ≤ O(1)+½log a_k+[(r+3)(8+4θ′(κ+2))log 2−C/4]a_kb_k → −∞

if C > C* := 4(r+3)(8+4θ′(κ+2))log 2. ∎

## 5. What remains: the obstruction
**5.1. What Theorem 1 does and does not do.** Every head has a separation index r(K) ≤ n (take r = n), but the exponent
ν−r(K)(1−ν) is positive only if r(K) is bounded. If the head contains two consecutive integers k, k+1 far from the target, then
the factor for k+1 is at least P(k+1)/P(0), a full growth factor of order ρ^{−(1−ν)}, and heads with many such pairs give nothing.
In Problem Q this corresponds to spectral intervals of length ≥ C/a at unboundedly many lacunary distances, and more generally to
spectral sets with many lattice points in each of unboundedly many scales. The Euler-operator lemma [SOS, Lemma 6.1] handles many
terms in one scale, but pays the full depth log(1/ρ) at every scale, so it cannot be combined with the telescoping of Theorem 2.

**5.2. Smallest missing lemma (local block lemma).** Let κ_0 ≥ 0 and let B = [A+1, A+s] be integers with A ≥ 2κ_0. Are there
absolute C, τ such that for every F, every outer D as in (S) and all numbers y_1,…,y_s there is a polynomial W with frequencies in
(κ_0, A+s], (δW)^(A+j) = y_j (1 ≤ j ≤ s) and ‖W‖_2 ≤ C^s(P(A+s)/P(κ_0))^τ·max|y_j|/P(κ_0)? For s = 1 this is the step of Theorem 1
(C = 1, τ = 0). With such a lemma for every block of consecutive integers, the argument of §3 handles heads that are unions of
blocks at lacunary distances, and Problem Q for spectral sets that are unions of intervals at lacunary distances, with any
lengths. For blocks at the target (κ_0 = A = 0) it holds with τ = 2 by 2.2. For far blocks the natural choice W = z^{A+1−p}T with
deg T < s leads to the inverse of the s×s Toeplitz matrix (δ_{p−1+j−l}) of the coefficients of D near a large index p; I found no
growth-normalized bound for it. (If the coefficients behave locally like a geometric sequence, this matrix is singular, but then
consecutive constraints depend on each other and the block is cheap in a different way.)

**5.3. Attempts in the opposite direction (counterexample).** By the exact dual formula, the cost of the head is 1/dist(e_0, V), where
V is spanned by the reversed prefixes (δ_k,…,δ_0), k in the head. Single-term costs telescope and are ≤ ρ^{−(1−ν)} in total, so a
counterexample to (L*) must use interactions between terms. The two natural candidates (additive resonances of Fibonacci type;
F^c = {Σcos(2πk_sx+φ_s) > τ}, whose Fourier coefficients at the head frequencies are of order (|F^c|/n)^{1/2}) turn out to be cheap
(numerics in §6; for Fibonacci distances also Corollary 3). I found no candidate that survives.

## 6. Numerics [numerical] (`code_A/`)
`check_tel.py`: the construction of §3 in exact ball arithmetic for 40 models (heads 2.5^j, ⌊1.5^j⌋, 2^j−1, Fibonacci, random with
ratios in [1.3,1.8]; F^c random unions of arcs or threshold sets, |F^c| = 0.15; log(1/ρ) = 10 and 40): the constraints hold with
residual < 10^{−60}, and exact cost ≤ ‖v‖ ≤ product of Theorem 1 ≤ 2^{n/2}P(k_n)^r in all cases. `run1.py`: exact costs for
threshold sets, generic heads and dense heads; for lacunary heads log(cost)/n decreases with n, and dense heads near the target are
the most expensive. `rsep_check.py`: separation indices in exact arithmetic (⌊(3/2)^j⌋, j ≤ 400: r = 4; Fibonacci, 300 terms: r = 3).

## 7. Literature
* Searched: prediction of a stationary process from its future and finitely many past values at sparse places; Turán-type lemmas for
  H² with sparse heads; Privalov and Menshov spectra. Known: exact formulas for the prediction error with missing or extra values at
  arbitrary places (M. Pourahmadi, Y. Wang, Stochastic Process. Appl. 97 (2002), 351–?; T. Nakazi, Studia Math. 78 (1984), for
  blocks); these are formulas with a Gram-type matrix, without bounds for sparse places. The dual formula in the remark of §3 is the
  same formula in a different form (also in `targets/semi-one-sided/constructor_A.md`, §8).
* G. Kozma and A. Olevskii (J. Anal. Math. 121 (2013), arXiv:1202.5538) show by rotations that {−2^n} ∪ ℤ_+ is a Privalov spectrum,
  that ℤ_+ ∪ {−q(k)} is not a Menshov spectrum if q(k+1)/q(k) → ∞, and expect this for lacunary q. These are qualitative statements
  about series; they do not imply, and are not implied by, Corollary 3, which is quantitative and needs |F| close to 1.
* Verdict: Theorems 1, 2, 4 and Corollary 3 are NEW AS FAR AS WE CAN TELL. The method is an elementary duality argument; the point
  that makes it work is the choice of the correction frequencies, which lets the product of the local costs telescope.

## 8. Points an auditor should attack
1. Lemma 2.3: the identity ∫h·e(−N·)u = Σû(m)ĥ(N−m) and the case m > N.
2. Construction: that W_i does not disturb earlier constraints (frequencies > k_{i−1}), and the bound |R_i| ≤ ‖v_{i−1}‖P(k_i).
3. Theorem 2: the multiplicity count in the telescoping product, including the near block (κ_0 = L) and κ_j = 0 for j < 0.
4. Theorem 4, Step 1: the modulation by λ and the absorption of near intervals into the window; Step 3: the separation from the
   window for i = r (this is why r is defined with 2 and with θ′).
5. Theorem 4, Step 2: [SOS, Lemma 2.6] with a′_k = (r+3)a_k and the lower bound |F| ≥ ν; the values of n and L.

## 9. Proposed sheet text (LaTeX)
\item[(8)] \emph{Heads at lacunary distances} (fourth pass). Let $h$, $N$, $\rho$ and $F$ be as in (4), let $|F|=\nu$, and let the
head be contained in $\{N-k_1,\dots,N-k_n\}$ with $k_{i+1}\ge\theta k_i$, $\theta>1$. Then $|\hat h(N)|\le2^n\rho^{\nu-R(1-\nu)}$ with
$R=\min\{r:(\theta-1)\theta^{r-1}>1\}$; so the missing lemma holds for all heads of this kind when $\nu>R/(R+1)$, without any
arithmetic condition and for every set $F$ of that measure. For $k_j=\lfloor(3/2)^j\rfloor$ this holds with $R$ replaced by $4$, so for $|F|>\frac45$.
Consequently, for each $\theta>1$ and $\kappa\ge1$ there are $c,C^*$ such that the problem has a positive answer, with every constant
$C>C^*$, for functions $f$ whose large values of $\hat f$ on $\mathbb R_-$ lie, up to the $L^2$-small error in the hypothesis, in a window
$[-\kappa b,0)$ and in intervals of length at most $c/a$ at distances $t_{i+1}\ge\theta t_i$ from the origin, with no bound on the
number of these intervals and of the scales that they occupy.\\
\emph{Proof in brief.} By duality $|\hat h(N)|\le\sqrt2\,\rho^\nu\|v\|_2$ for every polynomial $v$ with $v(0)=1$ whose product with
$\delta=D/D(0)$ has no Taylor coefficients at the positions $k_i$, where $D$ is the outer function with $|D|=\rho^{-1}$ on $F$ and
$|D|=1$ off $F$. Such a $v$ is built in the order $i=1,\dots,n$; the $i$-th correction uses only frequencies in $(k_{i-1},k_i]$, so it
does not disturb the earlier conditions, and it is weighted with the first $k_i-k_{i-1}$ Taylor coefficients of $\delta$. If $P(x)$ is
the $\ell^2$-norm of the coefficients of $\delta$ up to $x$, the $i$-th step costs $(1+P(k_i)^2/P(k_i-k_{i-1}-1)^2)^{1/2}$, and for
lacunary $k_i$ the product telescopes to at most $2^{n/2}P(\infty)^R\le2^{n/2}\rho^{-R(1-\nu)}$. The reduction then gives the statement about $f$.\\
\emph{Credit.} New as far as we can tell; duality in prediction theory is standard. The method does not treat spectral intervals of
length $\gg1/a$ at many distances.
