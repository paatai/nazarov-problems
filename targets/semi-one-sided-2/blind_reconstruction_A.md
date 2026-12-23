Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): semi-one-sided uniqueness, sparse initial segments of Taylor series (problem N134)

Work started 21 December 2026, 21:47 PT; first version saved 21:54 PT; final version 21 December 2026, 22:28 PT. Written from `blind_statements_A.md` alone. Code: `code_blind_A/check_extremal.py`.

## 0. Verdict table

| Claim | Verdict | Where | Comment |
|---|---|---|---|
| Theorem 1 | **VALID**, proved | Section 4 | Jensen plus one translation for each exceptional coefficient; no loss of the exponent in n |
| Corollary 1 | **VALID**, proved | Section 5 | elementary |
| Theorem 2 | **VALID**, proved | Section 3 | averaging over the m-th roots of unity plus Jensen |
| Theorem 3 | **VALID**, proved | Section 6 | averaging, then Theorem 1 |
| Theorem 4 | **VALID**, proved | Section 7 | random periodization; the proof gives the claim already for C_Q > 4 log C/(δϑ) |

No correction of the statements is necessary and no extra hypothesis is used. The only analytic inputs are Jensen's inequality for H² and the lattice averaging lemma (Lemma 2.1 of [N]); both are proved below for completeness, so nothing is imported.

Notation as in the statements file. ‖·‖ is the norm of L²(𝕋) or L²(ℝ), and ‖·‖_B the norm of L²(B).

## 1. Jensen's inequality and the two-level lemma

**Jensen's inequality.** If G ∈ H², G ≢ 0, then log|G(0)| ≤ ∫_𝕋 log|G|.

*Proof (standard).* Let 0 < ε ≤ 1. The function ½log(|G|² + ε) is subharmonic in the disc, because log|G|² is subharmonic and t ↦ log(e^t + ε) is convex and increasing. So log|G(0)| ≤ ∫_𝕋 ½log(|G(re(x))|² + ε)dx for 0 < r < 1. As r → 1, G(r·) → G in L²(𝕋), and t ↦ ½log(t² + ε) is Lipschitz on [0,∞); hence log|G(0)| ≤ ∫_𝕋 ½log(|G|² + ε). As ε ↓ 0 the integrand decreases to log|G|, and for ε = 1 it is ≤ ½|G|², which is integrable. Monotone convergence gives the claim. ∎

**Lemma A.** Let G ∈ H², let l ≥ 0 be an integer with Ĝ(k) = 0 for 0 ≤ k < l, let B ⊂ 𝕋 be measurable, 0 < τ ≤ M, ‖G‖ ≤ M and ‖G‖_B ≤ τ. Then for every κ with 0 ≤ κ ≤ |B|

  |Ĝ(l)| ≤ √2 M^{1−κ} τ^κ.

*Proof.* Let Ĝ(l) ≠ 0. The function G_1(z) = z^{−l}G(z) is in H², |G_1| = |G| on 𝕋 and G_1(0) = Ĝ(l). By Jensen's inequality 2log|Ĝ(l)| ≤ ∫_𝕋 log|G|². Put q = |B|. Since log is concave, ∫_B log|G|² ≤ q log(τ²/q) and ∫_{𝕋∖B} log|G|² ≤ (1−q) log(M²/(1−q)); for q = 0 or q = 1 the empty term is 0. Because −q log q − (1−q) log(1−q) ≤ log 2, the sum is at most 2q log τ + 2(1−q) log M + log 2. So |Ĝ(l)| ≤ √2 M(τ/M)^q ≤ √2 M(τ/M)^κ, as τ/M ≤ 1. ∎

## 2. Averaging over roots of unity

**Lemma R.** Let h, N, F, β, ρ be as in (S) and m ≥ 1. Put

  G(x) = (1/m) Σ_{j=0}^{m−1} e(−jN/m) h(x + j/m),  F′ = ∩_{j=0}^{m−1} (F − j/m).

Then G ∈ H², Ĝ(k) = ĥ(k) if m | N − k and Ĝ(k) = 0 otherwise, ‖G‖ ≤ 1, |F′| ≥ 1 − mβ and ‖G‖_{F′} ≤ ρ.

*Proof.* Ĝ(k) = ĥ(k)·(1/m)Σ_j e(j(k−N)/m), which gives the coefficients and ‖G‖ ≤ ‖h‖ ≤ 1. The complement of F′ is a union of m sets of measure β. By Cauchy–Schwarz |G(x)|² ≤ (1/m)Σ_j|h(x+j/m)|², and ∫_{F′}|h(x+j/m)|²dx = ∫_{F′+j/m}|h|² ≤ ∫_F|h|² ≤ ρ², because F′ + j/m ⊂ F. ∎

## 3. Theorem 2

Let mβ < 1 and let no element of K be divisible by m. Take G and F′ from Lemma R. For 0 ≤ k < N: if m ∤ N − k, then Ĝ(k) = 0; if m | N − k, then N − k ∉ K, so ĥ(k) = 0 and Ĝ(k) = 0. Moreover Ĝ(N) = ĥ(N). Lemma A with l = N, B = F′, M = 1, τ = ρ and κ = 1 − mβ > 0 gives |ĥ(N)| ≤ √2 ρ^{1−mβ}. ∎

(For m = 1 the hypothesis cannot hold, because K is not empty.)

## 4. Theorem 1

Let β < 1/2, let K satisfy (G), and put c_j = ĥ(N − k_j).

**Step 1: |c_j| ≤ √(8/3) ρ^{1−2β} for j = 1,…,n.**

*Case j = n.* If k < N − k_n, then N − k > k_n, so N − k ∉ K and ĥ(k) = 0. Lemma A for G = h, l = N − k_n, B = F, M = 1, τ = ρ, κ = 1 − β gives |c_n| ≤ √2 ρ^{1−β} ≤ √2 ρ^{1−2β}.

*Case 1 ≤ j < n.* Let d = gcd(k_{j+1},…,k_n). By (G), d ∤ k_j. Write k_j/d = p/q in lowest terms; then q ≥ 2. Choose an integer a with ap ≡ ⌊q/2⌋ (mod q), and put t = a/d. Then

- (i) k_i t ∈ ℤ for every i > j;
- (ii) k_j t ≡ ⌊q/2⌋/q (mod 1), and ⌊q/2⌋/q ∈ [1/3, 1/2]. (For q even it is 1/2; for q odd it is (q−1)/(2q) ≥ 1/3.)

Define G(x) = e(−Nt) h(x+t) − h(x). Then G ∈ H² and Ĝ(k) = ĥ(k)·(e((k−N)t) − 1). For k = N − k_i with i > j this is 0 by (i); for the other k < N − k_j it is 0 because ĥ(k) = 0. So Ĝ(k) = 0 for all 0 ≤ k < N − k_j, and by (ii)

  |Ĝ(N−k_j)| = |c_j|·|e(−k_j t) − 1| = 2 sin(π⌊q/2⌋/q)·|c_j| ≥ √3 |c_j|.

On B = F ∩ (F − t) we have ‖G‖_B ≤ ‖h(·+t)‖_{F−t} + ‖h‖_F ≤ 2ρ. Also |B| ≥ 1 − 2β > 0 and ‖G‖ ≤ 2. Lemma A with l = N − k_j, M = 2, τ = 2ρ, κ = 1 − 2β gives √3|c_j| ≤ 2√2 ρ^{1−2β}. This is Step 1.

**Step 2.** Let h̃ = h − Σ_{j=1}^n c_j z^{N−k_j}. This removes coefficients, so ‖h̃‖ ≤ ‖h‖ ≤ 1, and h̃ has no non-zero coefficient below N, while its N-th coefficient is ĥ(N). By Step 1 and ρ ≤ ρ^{1−2β}

  ‖h̃‖_F ≤ ρ + Σ_j|c_j| ≤ (1 + √(8/3) n) ρ^{1−2β} ≤ 3nρ^{1−2β} =: τ,

because 1 + 1.64n ≤ 3n for n ≥ 1. If τ ≥ 1, then |ĥ(N)| ≤ 1 ≤ √2 τ^{1−β} is trivial. If τ < 1, Lemma A with l = N, B = F, M = 1 and κ = 1 − β gives |ĥ(N)| ≤ √2 τ^{1−β} = √2(3nρ^{1−2β})^{1−β}. ∎

*Why the exponent does not depend on n.* Removing the coefficients one after the other from the left would give the exponent (1−β)^{n+1}. Here each c_j is estimated by one Jensen inequality for a function in which all coefficients to the left of c_j have been cancelled at the same time by one single translation. (G) says exactly that such a translation exists: the common zeros of t ↦ e(k_i t) − 1, i > j, are the multiples of 1/d, and d ∤ k_j means that e(k_j t) − 1 does not vanish at all of them.

## 5. Corollary 1

(a) If k_1 | k_2 | … | k_n and the k_j are strictly increasing, then gcd(k_{j+1},…,k_n) = k_{j+1} > k_j ≥ 1, which does not divide k_j.

(b) The exponent of p in gcd(k_{j+1},…,k_n) is the smallest of the exponents of p in k_{j+1},…,k_n, that is, the exponent in k_{j+1}; it is larger than the exponent in k_j. So the gcd does not divide k_j.

If |F| ≥ 3/4, then β ≤ 1/4, (1−2β)(1−β) ≥ 3/8 and (3n)^{1−β} ≤ 3n. By Theorem 1, |ĥ(N)| ≤ √2(3n)^{1−β}ρ^{(1−2β)(1−β)} ≤ 3√2 nρ^{3/8} ≤ 5nρ^{3/8}. ∎

## 6. Theorem 3

Let mβ < 1/2 and let K_m be non-empty with (G), r = #K_m. Take G and F′ from Lemma R, and choose a measurable F″ ⊂ F′ with |F″| = 1 − mβ exactly (possible, since |F′| ≥ 1 − mβ). For 0 ≤ k < N with N − k ∉ K_m we have Ĝ(k) = 0: either m ∤ N − k, or m | N − k and then N − k ∉ K, so ĥ(k) = 0. So setting (S) holds with G, F″, K_m, r, mβ in place of h, F, K, n, β, and mβ < 1/2. Theorem 1 gives |ĥ(N)| = |Ĝ(N)| ≤ √2(3rρ^{1−2mβ})^{1−mβ}. ∎

(The passage to F″ is only for convenience: the right-hand side of Theorem 1 is not monotone in β when 3nρ^{1−2β} > 1, but then the claim is trivial.)

## 7. Theorem 4

I prove the claim for every C_Q > 4 log C/(δϑ), C_Q > 0. This contains the claim for C_Q > 16 log C/(δϑ).

**Lemma B (lattice averaging; [N], Lemma 2.1).** For measurable φ ≥ 0 on ℝ, ξ ∈ ℝ and V > 0:

  (1/V)∫_V^{2V} Σ_{m∈ℤ∖{0}} φ(ξ + mv) dv ≤ (1/V)∫_ℝ φ.

*Proof.* For m ≥ 1, ∫_V^{2V}φ(ξ+mv)dv = (1/m)∫_{mV}^{2mV}φ(ξ+u)du. Summation gives ∫_0^∞ φ(ξ+u)w(u/V)du with w(y) = Σ_{y/2≤m≤y} 1/m. Let y > 0 be no integer. If ⌊y⌋ = 0, then w(y) = 0. If ⌊y⌋ = 2r or 2r + 1, then every m in the sum satisfies m ≥ r + 1, and there are r, respectively r + 1, of them; so w(y) ≤ 1. The terms m ≤ −1 give in the same way at most ∫_0^∞φ(ξ−u)du. ∎

**Setup.** Assume that f ≢ 0 satisfies the hypothesis with sequences a_k, b_k. The hypothesis does not change if f is multiplied by a constant, so let ‖f‖ = 1. Since f̂ ≢ 0, there are R ≥ 1, 0 < c_0 ≤ c_1 and a measurable A ⊂ [−R,R] with |A| > 0 and c_0 ≤ |f̂| ≤ c_1 on A. Fix η > 0 so small that

  ϰ := ϑC_Q/2 − 2(1+η) log C/δ > 0;

this is possible because C_Q > 4 log C/(δϑ) and C_Q > 0. Put q = η/(1+η) ∈ (0,1) and T = 4/q.

Fix k and write a = a_k, b = b_k, V = δ/(2a). Choose E ⊂ ℝ and Σ ⊂ ℝ_− with |E| ≤ a, |Σ| ≤ b such that

  γ² := ∫_{ℝ∖E}|f|² + ∫_{ℝ_−∖Σ}|f̂|² + e^{−2C_Q ab} ≤ α_f(a) + β_f(b) + 3e^{−2C_Q ab}.

So γ > 0, and e^{C_Q ab}γ² → 0 as k → ∞; in particular 2γ ≤ 2e^{−C_Q ab/2} ≤ 1 for large k. Let f_1 = f·1_E and f_2 = f·1_{ℝ∖E}. As |E| < ∞, f_1 ∈ L¹ ∩ L², and we fix the representatives f̂_1 (continuous), f̂_2 and f̂ := f̂_1 + f̂_2. (Changing f̂ or f̂_2 on a null set changes none of the values f̂(ξ+mv), m ∈ ℤ, for almost all (v,ξ).)

**Averages.** Let P be the normalized Lebesgue measure on Ω = [V,2V] × A ∋ (v,ξ), 𝔼 its expectation, and

- n(v,ξ) = #{m ≤ −1 : ξ + mv ∈ Σ ∪ [0,R]},
- S_1 = Σ_{m∈ℤ} v|f̂(ξ+mv)|², S_2 = Σ_{m∈ℤ} v|f̂_2(ξ+mv)|²,
- S_3 = Σ_{m≤−1, ξ+mv∈ℝ_−∖Σ} v|f̂(ξ+mv)|².

By Lemma B for fixed ξ, v ≤ 2V, and Plancherel, for all large k,

- 𝔼n ≤ (|Σ| + R)/V ≤ n̄ := 2a(b+R)/δ;
- 𝔼S_1 ≤ 2‖f̂‖² + 2Vc_1² = 2 + δc_1²/a ≤ 3 (the second term comes from m = 0);
- 𝔼S_2 ≤ 2‖f_2‖² + (2V/|A|)‖f_2‖² = (2 + δ/(a|A|))‖f_2‖² ≤ 3γ²;
- 𝔼S_3 ≤ 2∫_{ℝ_−∖Σ}|f̂|² ≤ 2γ².

By Markov's inequality P(n ≥ (1+η)n̄) ≤ 1/(1+η) = 1 − q, and each of the events S_1 > 3T, S_2 > 3Tγ², S_3 > 2Tγ² has probability ≤ 1/T = q/4. The sum is 1 − q/4 < 1. So there is (v,ξ) ∈ Ω with

  n(v,ξ) ≤ (1+η)n̄, S_1 ≤ 3T, S_2 ≤ 3Tγ², S_3 ≤ 2Tγ². (7.1)

Fix such a pair.

**Periodization.** Let g, g_2 ∈ L²(𝕋) be the functions with ĝ(m) = √v f̂(ξ+mv), ĝ_2(m) = √v f̂_2(ξ+mv) (S_1, S_2 < ∞), and g_1 = g − g_2. The series

  p(t) = v^{−1/2} Σ_{j∈ℤ} f_1((t+j)/v) e(−ξ(t+j)/v)

converges absolutely for almost every t and in L¹(𝕋), because ∫_0^1 v^{−1/2}Σ_j|f_1((t+j)/v)|dt = √v‖f_1‖_{L¹(ℝ)} < ∞, and

  p̂(m) = v^{−1/2}∫_ℝ f_1(y/v)e(−ξy/v)e(−my)dy = √v f̂_1(ξ+mv) = ĝ_1(m).

By uniqueness of Fourier coefficients in L¹(𝕋), g_1 = p almost everywhere. So g_1 = 0 almost everywhere outside E_v = {t ∈ [0,1) : (t+j)/v ∈ E for some j ∈ ℤ}, and |E_v| ≤ |vE| = v|E| ≤ 2Va = δ. Put F = 𝕋∖E_v. Then

  |F| ≥ 1 − δ and ∫_F|g|² = ∫_F|g_2|² ≤ S_2. (7.2)

**Construction of h.** Let J = {m ≤ −1 : ξ+mv ∈ Σ ∪ [0,R]}; #J = n(v,ξ) < ∞. If m ≤ −1 and m ∉ J, then ξ + mv < ξ ≤ R and ξ + mv ∉ [0,R], so ξ + mv < 0, and ξ + mv ∉ Σ. Hence g_3 := Σ_{m≤−1, m∉J} ĝ(m)e(m·) satisfies ‖g_3‖² ≤ S_3. Let N = max_{m∈J}|m| (N = 0 if J = ∅) and

  h = (3T)^{−1/2} z^N (g − g_3).

Then h ∈ H²; its coefficients at the positions k < N are zero except possibly at N + m, m ∈ J, so at most n(v,ξ) of them are different from 0; ĥ(N) = (3T)^{−1/2}√v f̂(ξ); ‖h‖² ≤ S_1/(3T) ≤ 1; and by (7.1), (7.2)

  ‖h‖_F ≤ (3T)^{−1/2}(√S_2 + √S_3) ≤ 2γ =: ρ ≤ 1.

**Conclusion.** Apply L(δ;C,ϑ) with max(1, n(v,ξ)) ≤ 1 + (1+η)n̄ in the role of n. With |f̂(ξ)| ≥ c_0, v ≥ V = δ/(2a), C ≥ 1 and γ ≤ e^{−C_Q ab/2}:

  c_0 (δ/(6Ta))^{1/2} ≤ |ĥ(N)| ≤ C^{1+(1+η)n̄}(2γ)^ϑ ≤ 2^ϑ C · exp{ (1+η)(2a(b+R)/δ) log C − ϑC_Q ab/2 }.

The exponent is −ab(ϰ − 2(1+η)R log C/(δb)), and this is ≤ −ϰab/2 for large k, since b_k → ∞. So

  c_0(δ/(6T))^{1/2} ≤ 2^ϑ C a_k^{1/2} e^{−ϰa_k b_k/2} for all large k.

The left-hand side is positive and does not depend on k; the right-hand side tends to 0 because a_k → ∞ and b_k → ∞. This contradiction shows f = 0. ∎

*Where the hypotheses enter.* The choice V = δ/(2a) gives |F| ≥ 1 − δ. The condition a_k → ∞ makes V → 0, which bounds the terms m = 0 of S_1 and S_2. The condition b_k → ∞ absorbs the interval [0,R], which has to be added to Σ because nothing is known about f̂ on [0,∞). The estimate L(δ;C,ϑ) is used only for n ≤ 1 + (1+η)(2a(b+R)/δ).

## 8. Tests of special cases and numerical checks

- *Not trivially true.* Always |ĥ(N)| ≤ 1. The bound of Theorem 1 is smaller than 1 as soon as (3nρ^{1−2β})^{1−β} < 1/√2, and for fixed n, β it tends to 0 with ρ. The setting (S) with small ρ and ĥ(N) ≠ 0 occurs: h = z^N O, O outer with |O| = ρ on F and |O| = 1 off F, has |ĥ(N)| = ρ^{1−β}. So no exponent larger than 1 − β is possible in Theorems 1–3.
- *Degenerate cases.* β = 0 gives ‖h‖ ≤ ρ, consistent with all bounds. ρ = 1 is trivial. For n ≤ 2 every K satisfies (G) (k_2 ∤ k_1 as k_2 > k_1), so Theorem 1 holds for all sets with at most two elements. The first sets without (G) have three elements, for instance {1,2,3}.
- *The role of (G) in Theorem 4.* If (G) holds and |F| ≥ 3/4, then |ĥ(N)| ≤ 5nρ^{3/8} ≤ 5ⁿρ^{3/8}, so the estimate asked for in L(1/4; 5, 3/8) holds for these K. Only sets K that violate (G) are left open.
- *L is not trivially false.* If K = {1,…,N} (no gaps at all), the estimate in L(δ;C,ϑ) holds: |ĥ(N)| ≤ 2^N max_{|z|=1/2}|h(z)|, and Jensen's inequality for the Poisson kernels of the points |z| = 1/2, which lie between 1/3 and 3, gives |h(z)| ≤ C′ρ^{(1−δ)/3}. The difficulty is in sparse sets K.
- *Numerics.* For given K, N, F, ρ the maximum of |ĥ(N)| over polynomials of degree ≤ D is computed exactly by duality: V² = min_{0≤μ≤1} e_N*(μI + (1−μ)A_F/ρ²)^{−1}e_N with the Toeplitz matrix A_F of 1_F restricted to the admissible frequencies. Results of `check_extremal.py`: 160 random cases of Theorem 1 (120 of them with a bound < 1): largest quotient (maximum)/(bound) 0.298, and largest |c_j|/(√(8/3)ρ^{1−2β}) in Step 1 0.586; 120 cases of Theorem 2: 0.817; 120 cases of Theorem 3: 0.226. All are ≤ 1, as they must be. These checks are no part of the proofs.

## 9. Remarks (not needed for the claims)

1. In Step 2 of Section 4 orthogonality gives ‖Σc_j z^{N−k_j}‖ ≤ √(8n/3)ρ^{1−2β}; so 3n can be replaced by 1 + √(8n/3) ≤ 3√n in Theorem 1, and 3r by 3√r in Theorem 3.
2. Theorem 4 holds with 4 in place of 16. The number 4 = 2·2 comes from |E_v| ≤ 2Va (factor 2) and from the squares in α_f, β_f (factor 2).

## 10. Literature

- [N] F. L. Nazarov, *Local estimates for exponential polynomials and their applications to inequalities of the uncertainty principle type*, Algebra i Analiz 5 (1993), no. 4, 3–66. I read pp. 21–24 and 29–34 of the Russian original. Lemma 2.1 (p. 22): ∫_1^2 Σ_{k≠0}φ(kεv)dv ≤ ε^{−1}∫φ for summable φ ≥ 0, ε > 0; this is Lemma B (it is reproved above, so nothing is imported). Theorem 2.4 (p. 31) is the semi-one-sided uniqueness theorem with the weaker condition liminf e^{97ab log(ab)}(…) = 0, and the text after it says that the logarithm is most likely superfluous. This is the open problem behind the file. Lemma 2.5 (p. 31) is a Turán lemma for H²: if f = c_0z^{m_0} + … + c_nz^{m_n} + …, ‖f‖ ≤ 1 and exp∫log|f| ≤ G ≤ 1, then |c_n| ≤ eⁿ(1 + log(1/G))ⁿG.
- *Comparison.* With G = √2ρ^{1−β}, Lemma 2.5 of [N] holds for every K and has the better exponent 1 − β for fixed n, but the factor (log(1/ρ))ⁿ; it is this factor that produces log(ab) in Theorem 2.4. Theorems 1 and 3 have a worse exponent, but they depend on n only through the factor (3n)^{1−β}, and Theorem 2 does not depend on n at all. So these results are neither contained in Lemma 2.5 of [N] nor do they contain it: for fixed n and ρ → 0 Lemma 2.5 is stronger; if n is large compared with log(1/ρ), Theorems 1–3 are stronger, for the sets K to which they apply.
- *Theorem 4* uses the method of the proof of Theorem 2.4 in [N], pp. 33–34 (random periodization with the parameter δ/(2a) instead of 1/(4a)).
- *Search.* Web searches for later work on the semi-one-sided theorem, for Turán lemmas in H² with arithmetic conditions, and for one-sided Amrein–Berthier theorems gave [N, Section 2.5], quoted in A. Kulikov, F. Nazarov, M. Sodin, *Fourier uniqueness and non-uniqueness pairs* (arXiv:2306.14013), and the higher-dimensional version of [N] by Ph. Jaming (arXiv:math/0612367). I found neither Theorems 1–3 (a condition like (G)) nor a removal of the logarithm. Verdict: the statements appear to be new, but the proofs are short and use standard tools; the uniqueness problem itself stays open.
