Curated by Paata Ivanisvili

# N148, second request of the source: a sharp quantitative form of Beurling's theorem

Constructor A, Monday 21 December 2026 (Pacific time). This file continues `targets/beurling-constructive/constructor_A.md` (cited as [BC]; its Theorems 1 and 2 passed both checks). Only Theorem 2(a) of [BC] is used here, in Section 6.

---

## 1. Setting and results

𝕋 = ℝ/2πℤ, ‖·‖ = sup norm on 𝕋, |E| = Lebesgue measure. 𝒯_n = trigonometric polynomials of degree ≤ n with complex coefficients, E_n(f) = min_{P∈𝒯_n} ‖f − P‖. Let n₀ ≥ 1 be an integer and λ = (λ_n)_{n≥n₀} a nondecreasing sequence with values in [5,∞]. A function f ∈ C(𝕋) is *admissible* if ‖f‖ = 1 and E_n(f) ≤ e^{−λ_n} for all n ≥ n₀ (e^{−∞} = 0). For s, Λ ≥ 5 put

  E_s(f) = {x ∈ 𝕋 : |f(x)| ≤ e^{−s}},  N(s) = min{n ≥ n₀ : λ_n ≥ s} (min ∅ = ∞),  S(Λ) = Σ_{n≥n₀} min(λ_n, Λ, n)/n².

Regularity conditions, with a constant A ≥ 2:

  (R)  N(2s) ≤ A·N(s) for all s ≥ 5;      (R′)  λ_{2n} ≤ A·λ_n < ∞ for all n ≥ n₀.

(R) says that λ_n at least doubles when n is multiplied by A; (R′) is a doubling condition from the other side. Since N(5) = n₀, (R) implies N(s) < ∞ for all s.

**Theorem 1 (two levels; no condition on the sequence).** Let f ∈ C(𝕋), ‖f‖ = 1, 5 ≤ s ≤ Λ < ∞, let N ≥ 1 be an integer with E_N(f) ≤ e^{−Λ}, let 0 < ε ≤ 1 and

  h = min(1, εs/(4N)),  p = (Λ−1)/((1+ε)(s+2)).

(a) If |E_s(f)| ≤ h/4, then |E_Λ(f)| ≤ 2h·(2|E_s(f)|/h)^p.
(b) If ε = 1 and p ≥ 2, then |E_s(f)| ≥ |E_Λ(f)| + min(|E_Λ(f)|, h/32).

**Theorem 2 (regular sequences, upper bound).** For every A ≥ 2 there is C = C(A), and there is an absolute c > 0, with the following property. Let λ satisfy (R) and let S(Λ₀) ≥ C for some Λ₀ ∈ [5,∞). Then for every admissible f and every Λ ≥ Λ₀

  |E_Λ(f)| ≤ exp(−cΛ/Λ₀).

Consequently, for every admissible f and every measurable E ⊂ 𝕋 with |E| > 0: 1 = ‖f‖ ≤ (C′/|E|)^{C′Λ₀} sup_E |f| with an absolute constant C′.

**Theorem 3 (regular sequences, lower bound).** For every A ≥ 2 there is c₃ = c₃(A) > 0 with the following property. Let λ satisfy (R′) and let S(Λ₁) ≤ c₃ for some Λ₁ ∈ [5,∞). Then there is a real even admissible f with |E_Λ(f)| ≥ exp(−Λ/Λ₁) for all Λ ≥ 5.

So, if (R) and (R′) hold, the largest possible measure M(Λ) of a level set {|f| ≤ e^{−Λ}} of an admissible function satisfies log(1/M(Λ)) ≍ Λ/Λ_*, where Λ_* is given by S(Λ_*) = const: the upper bound holds with a large constant, the lower bound with a small one. For S(Λ) ≤ 1/10 one has M(Λ) ≥ π by [BC, Theorem 2(a)].

**Corollary 4 (zeros).** Let (R) hold and S(Λ₀) ≥ C(A). If f is admissible, f(x₀) = 0 and |f(x)| ≤ M|x−x₀|^k near x₀ with some M, k > 0, then k ≤ Λ₀/c. (On the other hand, if S(∞) ≤ 1/10, there is an admissible f that vanishes on a half circle, by [BC, Theorem 2(a)]. So for a regular sequence the value of S(∞) decides whether zeros of infinite order are possible, except when S(∞) lies between two constants.)

**Theorem 5 (two very different degrees; quantitative form of Theorem A of the source).** There is an absolute c > 0 with the following property. Let 0 < β ≤ 1, ‖f‖ = 1, let n, n′ ≥ 1 be integers, 5 ≤ ℓ ≤ 2n, βn′ ≤ ℓ′ ≤ 2n′, ℓ′ ≥ 8ℓ, E_{n′}(f) ≤ e^{−ℓ′}, m = |E_ℓ(f)|, m′ = |E_{ℓ′}(f)|. If 0 < m ≤ cβ² and m′ > 0, then

  log(1/m′) ≥ cβ·min(n′/n, m^{−1/2})·log(1/m).

**Corollary 6 (Theorem A of Borichev–Nazarov–Sodin).** Let f ∈ C[−1,1], f ≢ 0, let E_n(f) be the error of best approximation by algebraic polynomials of degree ≤ n, and let E_{n_j}(f) ≤ e^{−βn_j}, β > 0, n_{j+1}/n_j → ∞. Put E*_n = max(E_n(f), e^{−n}) and m_f(t) = |{x ∈ [−1,1] : |f(x)| ≤ t}|. If m_f(E*_{n_j}) > 0 for all j, then log m_f(E*_{n_{j+1}})/log m_f(E*_{n_j}) → ∞.

**Proposition 7 (all sequences).** There is an absolute C such that S(Λ) ≤ C + C log⁺ log(1/|E_Λ(f)|) for every λ, every admissible f and every Λ ∈ [5,∞] with |E_Λ(f)| > 0. (This is (1.1) of [BC], the quantitative form of Beurling's theorem for arbitrary sequences; here it is a second consequence of Theorem 1.)

Everything holds for C[−1,1] and algebraic polynomials (Section 9). No constant is optimized.

---

## 2. The disc lemma

**(BW)** If P ∈ 𝒯_N, then |P(x+it)| ≤ e^{N|t|}‖P‖ for real x, t. *Proof.* With w = e^{iz}, Q(w) = w^N P is an algebraic polynomial of degree ≤ 2N with |Q| ≤ ‖P‖ on |w| = 1. So |Q| ≤ ‖P‖ for |w| ≤ 1 and |Q(w)| ≤ |w|^{2N}‖P‖ for |w| ≥ 1 (maximum principle for Q and for w^{2N}Q(1/w)). Multiply by |w|^{−N}, |w| = e^{−t}. ∎

**(Cap)** A compact K ⊂ ℝ with |K| = a > 0 has logarithmic capacity ≥ a/4. So its equilibrium measure ν, a probability measure on K, has the potential p_ν(z) = ∫ log(1/|z−w|) dν(w) ≤ log(4/a) for all z ∈ ℂ (Frostman's theorem), and p_ν is harmonic outside K. (Ransford, *Potential theory in the complex plane*, Theorems 3.3.4 and 5.3.2.)

**Lemma 2.1.** Let P ∈ 𝒯_N, N ≥ 1, ‖P‖ ≤ e^{0.01}, s ≥ 5, Λ ≥ s+2, 0 < ε ≤ 1, 0 < h ≤ 1, Nh ≤ εs/4. Let y ∈ ℝ, |P(y)| = e^{−s−1}, 0 < b ≤ h/4, and let K ⊂ [y−b, y+b] be compact, |K| = a > 0, |P| ≤ 2e^{−Λ} on K. Then a ≤ 2h(2b/h)^p with p = (Λ−1)/((1+ε)(s+2)).

*Proof.* Note a ≤ 2b ≤ h/2, so log(2h/a) > 0. Let ν be as in (Cap), D = {|z−y| < h}, κ = (Λ − log 2 + Nh)/log(2h/a) > 0 and

  v = log|P| + κ(p_ν − log(2/h)).

v is subharmonic in the open set D∖K and bounded above there. On |z−y| = h we have |z−w| ≥ h−b ≥ h/2 for w ∈ K, so p_ν ≤ log(2/h), and v ≤ 0.01 + Nh by (BW). For ζ ∈ K, limsup_{z→ζ, z∉K} v(z) ≤ log|P(ζ)| + κ(log(4/a) − log(2/h)) ≤ log 2 − Λ + κ log(2h/a) = Nh. By the maximum principle v ≤ 0.01 + Nh in D∖K.

The point y is not in K, since 2e^{−Λ} ≤ 2e^{−s−2} < e^{−s−1}. As |y−w| ≤ b < 1 on K, p_ν(y) ≥ log(1/b). So −s−1 + κ log(h/(2b)) ≤ 0.01 + Nh, that is,

  log(2h/a) ≥ [(Λ − log 2 + Nh)/(s + 1.01 + Nh)]·log(h/(2b)).

Since Λ − log 2 ≥ s + 1.3, the quotient (Λ − log 2 + x)/(s + 1.01 + x) does not increase in x ≥ 0; at x = εs/4 it is ≥ (Λ−1)/((1+ε)(s+2)) = p. As log(h/(2b)) ≥ log 2 > 0, we get log(2h/a) ≥ p log(h/(2b)). ∎

---

## 3. Proof of Theorem 1

Let P ∈ 𝒯_N with ‖f−P‖ ≤ e^{−Λ}. Then 1 − e^{−5} ≤ ‖P‖ ≤ 1 + e^{−5} ≤ e^{0.01}. By the choice of h, Nh ≤ εs/4.

*The case p ≤ 1 of (a).* Here x = 2|E_s|/h ≤ 1/2 and |E_Λ| ≤ |E_s| = (h/2)x ≤ 2h·x^p. So from now on p > 1. Then Λ − 1 > s + 2, that is, Λ > s + 3.

*The set F.* Let F = {x ∈ 𝕋 : |P(x)| ≤ e^{−s−1}}. Then E_Λ ⊂ F ⊂ E_s: on E_Λ, |P| ≤ 2e^{−Λ} < e^{−s−1}; on F, |f| ≤ e^{−s−1} + e^{−s−3} < e^{−s}. F is closed and F ≠ 𝕋 because ‖P‖ > e^{−s−1}. The trigonometric polynomial |P|² − e^{−2s−2} does not vanish identically, so it has finitely many zeros; hence F has finitely many components, each of them is a point or a closed arc H ≠ 𝕋, and |P| = e^{−s−1} at the end points of H.

*(a).* We have |H| ≤ |F| ≤ |E_s| ≤ h/4. If |E_Λ ∩ H| > 0, apply Lemma 2.1 to K = E_Λ ∩ H, y = an end point of H, b = |H| (lift H to an interval of ℝ). It gives |E_Λ ∩ H| ≤ 2h(2|H|/h)^p. Now sum over the components; since p ≥ 1, Σ|H|^p ≤ (Σ|H|)^p = |F|^p ≤ |E_s|^p.

*(b).* Suppose first that |H| ≤ h/16 for every component. Lemma 2.1 with b = |H| and p ≥ 2 gives |E_Λ ∩ H| ≤ 2h(2|H|/h)² = 8|H|²/h ≤ |H|/2 (here 2|H|/h ≤ 1/8 < 1). So |E_s| ≥ |F| ≥ 2|E_Λ|. Otherwise there is a component H with |H| > h/16. Let y be its left end point and J = [y, y+h/16] ⊂ H. Lemma 2.1 with b = h/16, K = E_Λ ∩ J gives |E_Λ ∩ J| ≤ 2h·8^{−p} ≤ h/32. So |F∖E_Λ| ≥ |J| − h/32 = h/32, and |E_s| ≥ |F| ≥ |E_Λ| + h/32. ∎

---

## 4. Counting levels

Fix s_k = 5·16^k, k ≥ 0, and h_k = min(1, s_k/(4N(s_{k+1}))) (h_k = 0 if N(s_{k+1}) = ∞). This is the number h of Theorem 1 for s = s_k, Λ = s_{k+1}, N = N(s_{k+1}), ε = 1; note E_{N(s_{k+1})}(f) ≤ e^{−s_{k+1}} for admissible f. The number p of Theorem 1 is then p_k = (16s_k−1)/(2(s_k+2)), which increases with s_k; so p_k ≥ 79/14 > 5.

**Lemma 4.1.** For every λ and Λ ∈ [5,∞]: S(Λ) ≤ C₀ + C₀ Σ_{k≥0, s_{k+1}≤Λ} h_k with an absolute C₀ ≥ 1.

*Proof.* Put μ_n = min(λ_n, n) and N′(s) = min{n ≥ n₀ : μ_n ≥ s}. As μ is nondecreasing and N′(s) is the first n ≥ n₀ with λ_n ≥ s and n ≥ s, N′(s) ≥ max(N(s), s). The terms of S(Λ) with μ_n < 5 add up to at most 5Σn^{−2} < 10. If N′(s_k) ≤ n < N′(s_{k+1}), then min(μ_n, Λ) ≤ min(s_{k+1}, Λ). So for each k with s_k ≤ Λ these terms (and, if k is the largest index with s_k ≤ Λ, all terms with n ≥ N′(s_k)) add up to at most s_{k+1} Σ_{n≥N′(s_k)} n^{−2} ≤ 2s_{k+1}/N′(s_k) = 32 s_k/N′(s_k) ≤ 32 min(1, s_k/N(s_k)). Every n ≥ n₀ with μ_n ≥ 5 is covered, because μ_n ≤ n < ∞. For k = 0 the bound is ≤ 32. For k ≥ 1, s_k/N(s_k) = 64·s_{k−1}/(4N(s_k)), so min(1, s_k/N(s_k)) ≤ 64h_{k−1}. ∎

---

## 5. Proof of Theorem 2 and Corollary 4

By (R), N(16s) ≤ A₁N(s), A₁ = A⁴ ≥ 16. Put L = log(4A₁), c₁ = 1/(8eA₁²) (< 1/32) and C(A) = C₀ + 8πC₀/c₁. Let S(Λ₀) ≥ C(A), and let f be admissible.

**Step 1.** *There is k ≥ 0 with s_{k+1} ≤ Λ₀ and |E_{s_{k+1}}| ≤ c₁h_k.* Otherwise Theorem 1(b) gives |E_{s_k}| − |E_{s_{k+1}}| ≥ min(|E_{s_{k+1}}|, h_k/32) ≥ c₁h_k for all k with s_{k+1} ≤ Λ₀. Summation over these k and Lemma 4.1 give 2π ≥ c₁Σh_k ≥ c₁(S(Λ₀)−C₀)/C₀ ≥ 8π, a contradiction.

**Step 2.** Fix this k. For j ≥ 0 put

  t_j = 16^j s_{k+1},  G_j = |E_{t_j}(f)|,  ε_j = 2^{−j},  g_j = min(1, ε_j t_j/(4N(t_{j+1}))),  θ_j = 2G_j/g_j.

So t₀ = 16s_k ≤ Λ₀. By (R), N(t₁) ≤ A₁N(t₀) = A₁N(s_{k+1}), so g₀ ≥ min(1, (16/A₁)·s_k/(4N(s_{k+1}))) ≥ h_k/A₁ and θ₀ ≤ 2A₁c₁ = e^{−1}/(4A₁) = e^{−L−1}. Also N(t_{j+2}) ≤ A₁N(t_{j+1}), so g_{j+1} ≥ min(1, (8/A₁)·ε_j t_j/(4N(t_{j+1}))) ≥ g_j/A₁.

If θ_j ≤ 1/2, that is, G_j ≤ g_j/4, then Theorem 1(a) with s = t_j, Λ = t_{j+1}, N = N(t_{j+1}), ε = ε_j gives G_{j+1} ≤ 2g_jθ_j^{q_j}, q_j = (t_{j+1}−1)/((1+ε_j)(t_j+2)), hence θ_{j+1} ≤ 4(g_j/g_{j+1})θ_j^{q_j} ≤ 4A₁θ_j^{q_j}. With x_j = log(1/θ_j) ∈ (0,∞]:

  x_{j+1} ≥ q_j x_j − L.               (5.1)

We have q_j ≥ 79/14 > 5 (the smallest value is at ε_j = 1, t_j = 5). Let Q_j = Π_{i<j} q_i ≥ 5^j. Dividing (5.1) by Q_{j+1} and adding up, x_j/Q_j ≥ x₀ − L Σ_{i≥1} 5^{−i} ≥ (L+1) − L/4 ≥ 1. By induction x_j ≥ Q_j ≥ 1 > log 2, so θ_j < 1/2 and (5.1) holds for all j. Moreover q_i/16 = (1 − 1/t_{i+1})/((1+2^{−i})(1+2/t_i)) with t_i ≥ 16^i, and the product of these numbers over i ≥ 0 converges to a positive number; it is bounded below by an absolute c₂ > 0. So x_j ≥ c₂16^j and

  G_j = θ_jg_j/2 ≤ exp(−c₂16^j) for all j ≥ 0.

**Step 3.** Let Λ ≥ Λ₀ (≥ t₀) and t_j ≤ Λ < t_{j+1}. Then Λ < 16·16^j t₀ ≤ 16·16^jΛ₀, so |E_Λ| ≤ G_j ≤ exp(−c₂Λ/(16Λ₀)). This is the first claim with c = c₂/16.

**Remez form.** Let |E| > 0 and σ = sup_E|f|. If σ = 0, then E ⊂ E_Λ for all Λ and |E| = 0, which is excluded. Let Λ = log(1/σ) ≥ 0. If Λ ≥ Λ₀, then |E| ≤ exp(−cΛ/Λ₀), so Λ ≤ c^{−1}Λ₀ log(1/|E|). If Λ < Λ₀, then Λ ≤ Λ₀ log(C′/|E|) with C′ ≥ 2πe. In both cases 1/σ = e^Λ ≤ (C′/|E|)^{C′Λ₀} for a suitable absolute C′. ∎

*Corollary 4.* For large Λ the set E_Λ contains {|x−x₀| ≤ (e^{−Λ}/M)^{1/k}}. So cΛ/Λ₀ ≤ log(1/|E_Λ|) ≤ (Λ + log M)/k for all large Λ, and k ≤ Λ₀/c. ∎

---

## 6. Proof of Theorem 3

Let K = 2A² ≥ 8 and c₃ = 1/(200K).

**Reduction to N(Λ₁) < ∞.** If N(Λ₁) = ∞, then λ_n < Λ₁ for all n. Replace λ_n by λ′_n = max(λ_n, n/M) with M ≥ 1 large. This sequence is nondecreasing with values in [5,∞) and λ′_{2n} ≤ max(Aλ_n, 2n/M) ≤ Aλ′_n. As min(max(a,b),Λ₁,n) ≤ min(a,Λ₁,n) + min(b,Λ₁,n), the new sum exceeds S(Λ₁) by at most Σ_n min(n/M, Λ₁)/n² ≤ (1 + log(MΛ₁))/M + 2/M → 0 (M → ∞). A function that is admissible for λ′ is admissible for λ. So we may assume N₁ := N(Λ₁) < ∞ and S(Λ₁) ≤ 2c₃ = 1/(100K).

**A linear bound.** *min(λ_n, Λ₁) ≤ 8c₃n for all n ≥ n₀.* Let m = min(λ_n, Λ₁). For n ≤ k ≤ 2n, min(λ_k,Λ₁,k) ≥ min(m,n), and Σ_{k=n}^{2n} k^{−2} ≥ (n+1)/(4n²) > 1/(4n). So min(m,n) ≤ 4nS(Λ₁) ≤ 8c₃n < n, hence m = min(m,n) ≤ 8c₃n. In particular 5 ≤ 8c₃n₀ and Λ₁ ≤ 8c₃N₁ = N₁/(25K).

**Case N₁ = n₀.** Let f(x) = cos^{2n₀}(x/2) = ((1+cos x)/2)^{n₀}. Then ‖f‖ = 1, E_n(f) = 0 for n ≥ n₀, and |f(x)| ≤ (|x−π|/2)^{2n₀}. So |E_Λ| ≥ 4e^{−Λ/(2n₀)} ≥ e^{−Λ/Λ₁}, because Λ₁ ≤ 8c₃n₀ ≤ 2n₀.

**Case N₁ > n₀.** *The function g.* Let λ*_n = Kλ_n for n₀ ≤ n < N₁ and λ*_n = ∞ for n ≥ N₁. Then Σ_{n≥n₀} min(λ*_n, KΛ₁, n)/n² ≤ KS(Λ₁) ≤ 1/10 (for n ≥ N₁ use λ_n ≥ Λ₁). By [BC, Theorem 2(a)] for the sequence λ* and the level KΛ₁ there is a real even g with ‖g‖ = 1, E_n(g) ≤ e^{−Kλ_n} for n₀ ≤ n < N₁, g ∈ 𝒯_{N₁}, and |g| ≤ e^{−KΛ₁} for π/2 ≤ |x| ≤ π.

*The factor T.* Let d = ⌈2KΛ₁⌉, y = sin²(x/2) and

  T(x) = Σ_{i=d}^{4d−1} C(4d−1, i)(1−y)^i y^{4d−1−i},

the probability that a binomial variable X with 4d−1 trials and success probability 1−y is ≥ d. T is real, even, 0 ≤ T ≤ 1, T ∈ 𝒯_{4d−1}, and T ≤ C(4d−1,d)(1−y)^d ≤ (16(1−y))^d. For |x| ≤ π/2 we have 1−y ≥ 1/2, so 𝔼X ≥ 2d − 1/2, and Hoeffding's inequality gives 1 − T = ℙ(X ≤ d−1) ≤ exp(−2(d+1/2)²/(4d−1)) ≤ e^{−d/2} ≤ e^{−KΛ₁}. Since KΛ₁ ≥ 40, d ≤ 3KΛ₁ and 4d ≤ 12KΛ₁ ≤ 12N₁/25 < N₁.

*Definition of f.* We have ‖g − gT‖ ≤ e^{−KΛ₁}: for |x| ≤ π/2 because |g| ≤ 1 and 1−T ≤ e^{−KΛ₁}, for the other x because |g| ≤ e^{−KΛ₁} and 0 ≤ 1−T ≤ 1. So ρ = ‖gT‖ ∈ [1/2, 1]. Put f = gT/ρ.

*f is admissible.* gT ∈ 𝒯_{2N₁−1}, so E_n(f) = 0 for n ≥ 2N₁−1. If n₀ ≤ n < N₁, then λ_n < Λ₁ and E_n(f) ≤ 2(E_n(g) + ‖g−gT‖) ≤ 4e^{−Kλ_n} ≤ e^{−λ_n}, since (K−1)λ_n ≥ 35. If N₁ ≤ n ≤ 2N₁−2, then n ≤ 4(N₁−1), N₁−1 ≥ n₀, so λ_n ≤ A²λ_{N₁−1} < A²Λ₁ by (R′), and E_n(f) ≤ 2‖g−gT‖ ≤ 2e^{−2A²Λ₁} ≤ e^{−A²Λ₁} ≤ e^{−λ_n}.

*Level sets.* For |x−π| ≤ π/2, 1−y = sin²((x−π)/2) ≤ |x−π|²/4 and |f(x)| ≤ 2(16(1−y))^d e^{−KΛ₁} ≤ (2|x−π|)^{2d}. So E_Λ(f) contains {|x−π| ≤ ½e^{−Λ/(2d)}}, and |E_Λ(f)| ≥ e^{−Λ/(2d)} ≥ e^{−Λ/Λ₁}. ∎

---

## 7. Proof of Theorem 5 and Corollary 6

*Theorem 5.* Let c ≤ 1/64², so m^{1/2} ≤ β/64. Put Λ = ℓ′, N = n′, ε = 1 and s = max(ℓ, 8n′m^{1/2}). As 8n′m^{1/2} ≤ βn′/8 ≤ ℓ′/8 and ℓ ≤ ℓ′/8, we have 5 ≤ s ≤ Λ/8 ≤ n′/4. So h = min(1, s/(4n′)) = s/(4n′) ≤ 1/16 and h ≥ 2m^{1/2}. Further |E_s| ≤ |E_ℓ| = m ≤ m^{1/2}/4 < h/4 and 2|E_s|/h ≤ m^{1/2}. Theorem 1(a) gives m′ ≤ 2h(m^{1/2})^p ≤ m^{p/2}. Here p = (Λ−1)/(2(s+2)) ≥ Λ/(3s), because Λ ≥ 40 and s ≥ 5: (39/40)/(2·7/5) > 1/3. Finally Λ/s = min(ℓ′/ℓ, ℓ′/(8n′m^{1/2})) ≥ min(βn′/(2n), β/(8m^{1/2})) ≥ (β/8)min(n′/n, m^{−1/2}). So log(1/m′) ≥ (p/2)log(1/m) ≥ (β/48)min(n′/n, m^{−1/2})log(1/m). ∎

*Corollary 6.* We may assume β ≤ 1. For B ⊂ [−1,1] let B̃ = {θ ∈ 𝕋 : cos θ ∈ B}. Then

  2|B| ≤ |B̃| ≤ C|B|^{1/2}:                (7.1)

|B| = ∫_{B̃∩[0,π]} sin θ dθ ≤ |B̃|/2, and among the sets in [0,π] of measure u the integral of sin θ is smallest for [0,u/2] ∪ [π−u/2,π], where it equals 2(1−cos(u/2)) ≥ cu². Let F(θ) = f(cos θ)/‖f‖. Then E_n(F) = E_n(f)/‖f‖ (the best approximation of an even function may be taken even). Put ℓ_j = log(‖f‖/E*_{n_j}). Then E_{n_j}(F) ≤ e^{−ℓ_j}, and ℓ_j = min(log(1/E_{n_j}(f)), n_j) + log‖f‖ ∈ [βn_j/2, 2n_j] for large j. As n_{j+1}/n_j → ∞, ℓ_{j+1} ≥ 8ℓ_j ≥ 40 for large j. The set {|F| ≤ e^{−ℓ_j}} is B̃ for B = {|f| ≤ E*_{n_j}}; let m̃_j be its measure and m_j = m_f(E*_{n_j}). By Beurling's theorem (Proposition 7: here S(∞) = ∞, since the indices n_j ≤ n ≤ 2n_j contribute at least β/4 for every j) {F = 0} has measure zero, so m̃_j → 0. Theorem 5 with β/2, n = n_j, n′ = n_{j+1} gives log(1/m̃_{j+1})/log(1/m̃_j) ≥ (c β/2)·min(n_{j+1}/n_j, m̃_j^{−1/2}) → ∞. By (7.1), log(1/m_{j+1}) ≥ log(1/m̃_{j+1}) and log(1/m_j) ≤ 2log(1/m̃_j) + C, so the same holds for m_j. ∎

---

## 8. Proof of Proposition 7

Let a = |E_Λ(f)| > 0 and G_k = |E_{s_k}(f)|. By Lemma 4.1 it suffices to bound Σh_k over 𝒦 = {k ≥ 0 : s_{k+1} ≤ Λ}. For k ∈ 𝒦 we have G_{k+1} ≥ a, and N(s_{k+1}) = ∞ gives h_k = 0; these k can be dropped.

*Type I:* G_{k+1} ≥ h_k/32. By Theorem 1(b), G_k − G_{k+1} ≥ h_k/32, so these h_k add up to at most 64π.

*Type II:* G_{k+1} < h_k/32. Put X = h_k/G_k and Y = h_k/G_{k+1} > 32. If X ≥ 4, Theorem 1(a) with p_k ≥ 5 gives 1/Y ≤ 2(2/X)^5, that is, Y ≥ X^5/64 ≥ X². So always X ≤ max(4, Y^{1/2}) = Y^{1/2} (as Y > 32 > 16). Fix i ≥ 0 and let k₁ > k₂ > … > k_r be type II indices with h_k ∈ (2^{−i−1}, 2^{−i}]; X_l, Y_l belong to k_l. As k_{l+1}+1 ≤ k_l, G_{k_{l+1}+1} ≥ G_{k_l}, so Y_{l+1} ≤ h_{k_{l+1}}/G_{k_l} ≤ 2X_l ≤ 2Y_l^{1/2} ≤ Y_l^{3/4}·(2/32^{1/4}) ≤ Y_l^{3/4} (2 < 32^{1/4} = 2.37…). Hence log 32 < log Y_r ≤ (3/4)^{r−1} log Y₁ ≤ (3/4)^{r−1} log(1/a). So r ≤ 1 + C log⁺log(1/a), and the h_k of type II add up to at most Σ_i 2^{−i}(1 + C log⁺log(1/a)). ∎

---

## 9. The interval; examples

**The interval [−1,1].** For f ∈ C[−1,1] let F(θ) = f(cos θ). The errors of approximation agree, and (7.1) compares the measures. So Theorem 2 holds for C[−1,1] and algebraic polynomials (with the same Λ₀), and Theorem 3 holds with |{|f| ≤ e^{−Λ}}| ≥ c·exp(−2Λ/Λ₁), since the functions in Theorem 3 are even.

**Examples.** (i) λ_n = βn, 0 < β ≤ 1, n₀ ≥ 5/β. Here S(Λ) = β log(Λ/(βn₀)) + O(β) for Λ ≥ βn₀. So Theorem 2 holds with Λ₀ = βn₀e^{C/β}; this agrees with the two-constants theorem for functions analytic in a strip of width β. For small β, Theorem 3 holds with Λ₁ = βn₀e^{c/β}. So the exponential dependence on 1/β cannot be avoided.
(ii) λ_n = n/log n, n₀ large. S(Λ) = log(log N(Λ)/log n₀) + O(1/log n₀). So Λ₀ = n₀^C and Λ₁ = n₀^{1+c}: a power of n₀, whereas for λ_n = βn it is a multiple of n₀.
(iii) λ_n = K√n (Gevrey classes, S(∞) < ∞), n₀ small compared with K². For n₀ ≤ Λ ≤ K², S(Λ) = log(Λ/n₀) + O(1). So Theorem 2 holds with Λ₀ = Cn₀, although the class of all functions with E_n(f) = O(e^{−K√n}) contains functions that vanish on an interval.

**In which sense this is a sharp form.** (1) For regular sequences the bound is two-sided for level sets of all sizes, up to the value of the constant in the equation S(Λ_*) = const (Theorems 2, 3 and [BC, Theorem 2(a)]). (2) For very lacunary sequences it gives Theorem A of the source with an explicit rate (Theorem 5). (3) For arbitrary sequences it gives the double-logarithmic bound (Proposition 7), which cannot be improved in terms of S(Λ) alone ([BC, Theorem 2(b)]). (4) All three follow from one inequality between two levels (Theorem 1), whose exponent p ≈ Λ/s is best possible as s → ∞ and Λ/s is fixed: take f(x) = cos^{2n}(x/2), where |E_Λ| ≈ 4(|E_s|/4)^{Λ/s}. *Not claimed:* a two-sided bound for sequences without (R) and (R′).
