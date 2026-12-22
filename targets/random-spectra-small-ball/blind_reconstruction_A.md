Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): random spectra, polynomials with few terms (N233)

Source: `blind_statements_A.md`, md5 bac9c2372baa2187aeeb7213a88f4df6 (12:04 PT), read at 12:07 PT on 22 December 2026. **Level 1:** `blind_hints_A.md` was not opened. Nothing else in the target folder, no sheet and no related target was opened. From the paper `zygmund-union-large-sets` I read the introduction up to Theorem 1, and the statements of Theorem 1 and Corollary 2 (both allowed); a listing also showed me the statement of its Theorem 3, which is not used. Earlier today, in another task, I had seen the titles of the project's targets on N233 in a list, without any content. First version 12:14 PT, final version 12:21 PT.

## 0. Verdicts

| Statement | Verdict | Proof |
|---|---|---|
| Theorem 1, inequality (1.1) | **VALID**, complete proof (failure probability even ≤ 2n^{−3γ/2}) | Section 2 |
| Theorem 1, k sets X_j with W_L(S) ∩ Q^{X_j} = {0} | **VALID**, complete proof | Section 3 |
| Theorem 1, R(X_j) ≤ 1 for L ≥ 4 | **VALID**, complete proof | Section 3 |
| Proposition 2 | **VALID**, complete proof | Section 4 |
| Theorem 3, decomposition into k sets | **VALID**, complete proof | Section 5 |
| Theorem 3, bound for C(E, S) | **VALID**, given Theorem 1 of the paper | Section 5 |
| Theorem 3, set of small values | **VALID**, given Corollary 2 of the paper | Section 5 |
| Theorem 4(a) | **VALID**, complete proof | Section 6 |
| Theorem 4(b), polynomials with K(η) terms | **VALID**, complete proof | Section 7 |
| Theorem 4(b), consequences (every F, every s_n → ∞; N233) | **VALID**, complete proof | Section 7 |
| Theorem 4(c) | **VALID**, given Nazarov's theorem of 1993 | Section 8 |
| Corollary 5(i) | **VALID** | Section 9 |
| Corollary 5(ii) | **VALID** | Section 9 |

No correction of a statement is needed.

*The question N233.* The statements file does not quote it. After the proofs were finished I looked it up in the archived copy of Nazarov's problem page (28 August 2008, problem 5): for 1/2 < p < 1 and a random subset A of {1, …, n} with n^p elements, is there a positive function F independent of n such that, "with probability 0.99", ∫_E|P|² ≥ F(|E|)∫|P|² for every trigonometric polynomial P with spectrum A and every measurable E of positive measure? Theorem 4(b) and Corollary 5 cover this form: for every F the inequality fails with probability tending to 1. (If "spectrum A" is taken literally, add very small coefficients at the other elements of A_n; the inequality in Theorem 4(b) is strict, so it survives.)

**Route.** Everything probabilistic is a first or a second moment count of integer points on subspaces. The analytic part is one comparison lemma (Lemma 1): two random variables with values in [0, s] that have the same moments up to the order ≈ s/η² have comparable probabilities to be ≤ η². It is used three times: to replace x ∈ T by a random point of the torus T^t that is dual to Z^S modulo the short relations (Theorem 4(a)), to replace T^t by T (Theorem 4(b)), and to apply Nazarov's theorem on T^t (Theorem 4(c)). For β > 1/2 the rank condition gives R(M) ≤ 1/(2β−1).

## 1. Conventions and elementary facts

(1.a) If a_1, …, a_j ∈ {1, …, n} are distinct, then Prob(a_1, …, a_j ∈ A_n) = ∏_{i=0}^{j−1}(N−i)/(n−i) ≤ (N/n)^j ≤ n^{−(1−p)j}. (It is 0 if j > N.)

(1.b) Let U ⊂ Q^j be a subspace of dimension d. At most n^{j−d} points a ∈ {1, …, n}^j satisfy Σu_ia_i = 0 for all u ∈ U: by elimination d of the coordinates are functions of the other ones.

(1.c) Let S ⊂ N be finite and nonempty. W_L(S) lies in the hyperplane {w ∈ Q^S : Σ_a w_a a = 0}. Since all a > 0, it contains no e_a and no e_a − e_b with a ≠ b, and dim W_L(S) ≤ |S| − 1. (e_a = unit vectors of Q^S.)

(1.d) The number of κ ∈ Z^j with ‖κ‖₁ ≤ L is at most (2L+1)^j, and at most (2j+1)^L, because κ is a sum of L elements of {0, ±e_1, …, ±e_j}.

**Lemma 1 (comparison).** Let s ≥ 1, 0 < η ≤ 1, 0 < τ ≤ 1/e, λ = log(1/τ) (≥ 1), D = ⌈sλ/η²⌉, η₁ = η/(2λ^{1/2}). Let u₁, u₂ be random variables (on two probability spaces) with values in [0, s] and with E u₁^i = E u₂^i for i = 0, 1, …, D. Then
Prob(u₁ ≤ η₁²) ≤ 2 Prob(u₂ < η²) + 2τ.

*Proof.* Let φ(u) = (1 − u/s)^D. On [0, s] we have 0 ≤ φ ≤ 1, φ(u) ≤ e^{−Du/s}, and φ(u) ≥ 1 − Du/s (Bernoulli). Since sλ/η² ≥ 1, D ≤ 2sλ/η². So for u ≤ η₁² = η²/(4λ), φ(u) ≥ 1/2; for u ≥ η², φ(u) ≤ e^{−λ} = τ. Hence ½Prob(u₁ ≤ η₁²) ≤ Eφ(u₁) = Eφ(u₂) ≤ Prob(u₂ < η²) + τ. ∎

It will be applied to u = |g|²/‖c‖₂², where g is a sum of s unimodular functions with coefficients c; then 0 ≤ u ≤ s by the Cauchy–Schwarz inequality.

## 2. Theorem 1, inequality (1.1)

Suppose that some S ⊂ A_n with |S| ≤ s and some S' ⊂ S violate (1.1): with j = |S'| and d = dim(W_L(S) ∩ Q^{S'}) we have d > (1−α)j. Then j ≥ 1. By (1.c) j = 1 gives d = 0, which is not larger than 1 − α > 0. So j ≥ 2.

Let s₁ = |S| and number S = {a_1, …, a_{s₁}} so that S' = {a_1, …, a_j}. Then W = W_L(S) becomes a subspace of Q^{s₁} which is spanned by at most s₁ − 1 integer vectors of ℓ¹-norm ≤ L (1.c). By (1.d) there are at most (2L+1)^{s₁(s₁−1)} such subspaces W (repetitions and the vector 0 are allowed in the list of spanning vectors). For given (s₁, j, W) with d = dim(W ∩ Q^j) > (1−α)j (Q^j = first j coordinates), the vector (a_1, …, a_j) is one of at most n^{j−d} points by (1.b), and each of them, having distinct coordinates, lies in A_n^j with probability ≤ n^{−(1−p)j}. So the probability that such a point exists is at most n^{pj−d} ≤ n^{pj−(1−α)j} = n^{−γj}. Altogether

Prob((1.1) fails for some S, S') ≤ Σ_{s₁=2}^{s} Σ_{j=2}^{s₁} (2L+1)^{s₁(s₁−1)} n^{−γj} ≤ s(3L)^{s(s−1)} · n^{−2γ}/(1 − n^{−γ}).

By hypothesis s(3L)^{s(s−1)} ≤ (3sL)^{s²} ≤ n^{γ/2}; in particular n^{γ/2} ≥ 6⁴, so 1 − n^{−γ} ≥ 1/2. The bound is ≤ 2n^{−3γ/2} ≤ n^{−γ}. ∎

## 3. Theorem 1, the decomposition

**Lemma 2 (Rado–Horn; I give a proof).** Let (x_i)_{i∈I} be a finite family of vectors in a vector space V over a field K, and k ∈ N. If |J| ≤ k·dim span{x_i : i ∈ J} for all J ⊂ I, then I is a disjoint union of k sets I_1, …, I_k such that each family (x_i)_{i∈I_j} is linearly independent. (The converse is clear.)

*Proof.* We may assume dim V < ∞. Let ξ_{ij} (i ∈ I, 1 ≤ j ≤ k) be independent indeterminates over K, and y_i = Σ_j ξ_{ij} x_i⊗ε_j ∈ V⊗K(ξ)^k, where ε_j is the standard basis.
*(1) If the y_i are linearly independent over K(ξ), the partition exists.* In coordinates (y_i) is a matrix with |I| columns and k blocks of rows. Some |I|×|I| minor is not 0. By the Laplace expansion along the blocks it is a sum over all ordered partitions (I_1, …, I_k) of I (with |I_j| = number of chosen rows of the block j) of ± ∏_j det(x_i restricted to the chosen rows)_{i∈I_j} · ∏_j∏_{i∈I_j} ξ_{ij}. So for some partition all k determinants are not 0.
*(2) The y_i are linearly independent.* Otherwise let C ⊂ I be a minimal set such that (y_i)_{i∈C} is dependent, and V_C = span{x_i : i ∈ C}. For i ∈ C let Y_i be the span of the y_l, l ∈ C∖{i}. By minimality y_i ∈ Y_i. The space Y_i is defined over the field K_i generated by the ξ_{lj} with l ≠ i. If f is a linear functional defined over K_i that vanishes on Y_i, then 0 = f(y_i) = Σ_jξ_{ij}f(x_i⊗ε_j), and since the ξ_{ij} are independent over K_i, f(x_i⊗ε_j) = 0 for all j. So Y_i contains x_i⊗ε_j for all j. Hence (y_l)_{l∈C} spans V_C⊗K(ξ)^k, whose dimension is k·dim V_C. But the rank of (y_l)_{l∈C} is |C| − 1. So |C| = k·dim V_C + 1, a contradiction to the hypothesis. ∎

Let (1.1) hold for S, W = W_L(S), and let x_a be the image of e_a in Q^S/W. For S' ⊂ S the kernel of Q^{S'} → Q^S/W is W ∩ Q^{S'}, so dim span{x_a : a ∈ S'} = r_L^S(S') ≥ α|S'| ≥ |S'|/k for k = ⌈1/α⌉. By Lemma 2, S = X_1 ∪ … ∪ X_k with (x_a)_{a∈X_j} linearly independent, that is, W ∩ Q^{X_j} = {0}.

Let L ≥ 4 and suppose R(X_j) ≥ 2: there are two different pairs (a, b), (c, d) ∈ X_j² with a − b = c − d ≠ 0. Then κ = e_a − e_b − e_c + e_d ∈ Λ(S), ‖κ‖₁ ≤ 4, so κ ∈ W ∩ Q^{X_j} = {0}. So the multisets {a, d} and {b, c} are equal. If a = b, then a − b = 0; if a = c, then also d = b and the pairs are equal. Both are excluded. So R(X_j) ≤ 1. ∎

## 4. Proposition 2

Let j ≥ 2 with 2j + 1 ≤ n^{ε/(2L)} and suppose that some S' ⊂ A_n with |S'| = j has dim W_L(S') > (p+ε)j. Put d = ⌊(p+ε)j⌋ + 1. Then S' has d linearly independent relations of ℓ¹-norm ≤ L. By (1.d) there are at most (2j+1)^{Ld} ≤ n^{εd/2} choices for them (after numbering S'), and for each choice (1.a), (1.b) bound the probability that such an S' ⊂ A_n exists by n^{j−d−(1−p)j}. The exponent of the total bound is
εd/2 + pj − d = pj − (1 − ε/2)d < pj − (1 − ε/2)(p+ε)j = −εj(1 − (p+ε)/2) < −εj/2,
since p + ε < 1. Sum over j ≥ 2: at most n^{−ε}/(1 − n^{−ε/2}). If there is an admissible j, then n^{ε/2} ≥ n^{ε/(2L)} ≥ 5, so this is ≤ (5/4)n^{−ε}. If there is none, nothing is claimed. ∎

## 5. Theorem 3

k > 1/(1−p), so α := 1/k ∈ (0, 1−p), γ = 1 − p − α > 0 and ⌈1/α⌉ = k; also k ≥ 2. Apply Theorem 1 with L = 4 and s = s_n. For large n we have s_n ≥ 2 and log(12s_n) ≤ 2 log log n, so s_n² log(3s_nL) ≤ (γ/4)(log n/log log n)·2 log log n = (γ/2) log n. So with probability ≥ 1 − 6n^{−γ} every S ⊂ A_n with |S| ≤ s_n is a union of k sets X_j with R(X_j) ≤ 1. Theorem 1 of the paper with J = k, R = 1 says C(E, S) ≤ exp{A k² σ^{−5} log(2k/σ)}, σ = μ(E) − 1 + 1/k, if μ(E) > 1 − 1/k. Its Corollary 2 with J = k, R = 1 gives δ = δ(k, ε) with μ{|P| < δ‖P‖} < 1 − 1/k + ε for all P with spectrum in S (P ≠ 0). ∎

## 6. Theorem 4(a)

**Lemma 3 (the torus of the short relations).** Let S ⊂ N be finite and nonempty, L ∈ N, W = W_L(S), t = |S| − dim W. There are different vectors v_a ∈ Z^t, a ∈ S, such that
(i) rank_Q{v_a : a ∈ S'} = r_L^S(S') for all S' ⊂ S;
(ii) for g(z) = Σ_{κ∈Z^S, ‖κ‖₁≤L} g_κ e(Σ_aκ_az_a) (z ∈ T^S) we have ∫_T g((ax)_{a∈S}) dμ(x) = ∫_{T^t} g((⟨v_a, y⟩)_{a∈S}) dy.

*Proof.* G = W ∩ Z^S is a subgroup of Z^S. If mκ ∈ G with an integer m ≠ 0, then κ ∈ G; so Z^S/G is free, ≅ Z^t, and t ≥ 1 by (1.c). Let v_a be the image of e_a; then κ ∈ Z^S is mapped to Σκ_av_a, and Σκ_av_a = 0 if and only if κ ∈ G. The v_a are different, since e_a − e_b ∉ W for a ≠ b (1.c). For S' ⊂ S the kernel of the map Q^{S'} → Q^t, κ ↦ Σκ_av_a, is W ∩ Q^{S'}, which gives (i). In (ii) the left side is the sum of g_κ over κ ∈ Λ(S), the right side is the sum over κ ∈ G. For ‖κ‖₁ ≤ L these conditions are equivalent: a short κ ∈ Λ(S) belongs to W by definition, and G ⊂ Λ(S) by (1.c). ∎

If r_L^S(S') ≥ α|S'| for all S' ⊂ S, then by (i) (t, M) ∈ 𝒞_α for M = {v_a : a ∈ S}, so for c ∈ C^S, c ≠ 0,

(6.1) Haar{y ∈ T^t : |Σ_ac_ae(⟨v_a, y⟩)| ≤ η‖c‖₂} ≤ ω_α(η).

**Proof of (a).** Let γ = 1 − p − α, s_n = ⌊(log n)^{1/3}⌋, L_n = ⌊exp((log n)^{1/4})⌋. For n ≥ n₀ we have s_n ≥ 2 and s_n² log(3s_nL_n) ≤ (γ/2) log n, because the left side is O((log n)^{2/3+1/4}). So Theorem 1 applies; let its event (probability ≥ 1 − 6n^{−γ}) occur. Let P(x) = Σ_{a∈S}c_ae(ax) ≠ 0 with S ⊂ A_n, s = |S| ≤ s_n, and let μ(E) = m > 0.

*Large n.* By (D_α) there is η = η(m) ∈ (0, 1] with ω_α(η) ≤ m/8. Take τ = m/8 in Lemma 1; so λ = log(8/m) ≥ 1, D ≤ 2sλ/η². Let u₁(x) = |P(x)|²/‖P‖² on (T, μ) and u₂(y) = |Σ_ac_ae(⟨v_a, y⟩)|²/‖c‖₂² on T^t, with v_a from Lemma 3 for L = L_n. For i ≤ D the function |Σc_ae(z_a)|^{2i} on T^S has only frequencies κ with ‖κ‖₁ ≤ 2D. If 2D ≤ L_n, then by Lemma 3(ii) u₁ and u₂ have the same moments up to the order D, and Lemma 1 with (6.1) gives
μ{|P| ≤ η₁‖P‖} ≤ 2ω_α(η) + 2τ ≤ m/2, η₁ = η/(2λ^{1/2}).
So ∫_E|P|² ≥ η₁²‖P‖²·m/2 =: F₁(m)‖P‖², and F₁(m) > 0 depends only on m and on the function ω_α. The condition 2D ≤ L_n holds if 4s_nλ/η² ≤ L_n, hence for all n ≥ n₁(m), since s_n/L_n → 0.

*Small n.* For fixed n and m let F_{(n)}(m) = inf ∫_E|P|² over all P with spec P ⊂ {1, …, n}, ‖P‖ = 1, and all E with μ(E) = m. This is positive: otherwise there are P_i, E_i with ∫_{E_i}|P_i|² → 0; a subsequence of P_i converges uniformly to some P with ‖P‖ = 1, and ∫_{E_i}|P|² → 0. But P has finitely many zeros, so μ{|P| ≤ θ} ≤ m/2 for some θ > 0, and ∫_{E_i}|P|² ≥ θ²m/2.

Put F(m) = min{F₁(m), F_{(n)}(m) : n₀ ≤ n < n₁(m)}, a minimum of finitely many positive numbers. ∎

*Remark (stronger than claimed).* The proof needs only s_n² log(3s_nL_n) ≤ (γ/2) log n and L_n/s_n → ∞. With L_n = ⌊log n⌋ it gives (a) for s_n = ⌊(γ^{1/2}/2)(log n/log log n)^{1/2}⌋, the range of Theorem 3: then 3s_nL_n ≤ (log n)² for large n, so s_n² log(3s_nL_n) ≤ (γ/4)(log n/log log n)·2 log log n.

## 7. Theorem 4(b)

ω_β is nondecreasing, and (D_β) fails, so ω₀ := lim_{η→0+} ω_β(η) > 0, and ω_β(η) ≥ ω₀ for all η > 0; ω₀ ≤ 1. Put m₁ = ω₀/8. Let η > 0; we may assume η ≤ 1.

*Choice of the model.* Let τ = ω₀/8 ≤ 1/8, λ = log(1/τ), η₁ = η/(2λ^{1/2}) as in Lemma 1. These numbers depend only on η and ω₀. Choose (t₀, M₀) ∈ 𝒞_β and c ∈ C^{M₀}, c ≠ 0, with Haar{|Q_c| ≤ η₁‖c‖₂} ≥ ω₀/2. We may drop the v with c_v = 0, since subsets of M₀ satisfy the rank condition, too. Let s = |M₀|, K(η) := s, and D = ⌈sλ/η²⌉.

*Shift.* Let M₁ = {(1, v) : v ∈ M₀} ⊂ Z^{1+t₀}. For Y ⊂ M₁ the rank of Y is at least the rank of its projection to Z^{t₀}, so rank_Q(Y) ≥ β|Y|. Let Γ = Z^{1+t₀} ∩ span_Q(M₁), with a basis g_1, …, g_d over Z, d = rank_Q(M₁) ≥ βs. Write (1, v) = Σ_i ṽ_ig_i, ṽ ∈ Z^d, and M = {ṽ : v ∈ M₀}; ranks do not change. Let X⁰ ∈ Z^d be the vector of the first coordinates of g_1, …, g_d; then

(7.1) ⟨ṽ, X⁰⟩ = 1 for all ṽ ∈ M.

The homomorphism T^{1+t₀} → T^d, y ↦ (⟨g_i, y⟩)_i, is onto (a character k ∈ Z^d that vanishes on the image satisfies Σk_ig_i = 0, so k = 0), hence it maps Haar measure to Haar measure. It transforms Q̃(w) := Σ_vc_ve(⟨ṽ, w⟩), w ∈ T^d, into Σ_vc_ve(y₀ + ⟨v, y'⟩) = e(y₀)Q_c(y'). So Haar{w ∈ T^d : |Q̃(w)| ≤ η₁‖c‖₂} ≥ ω₀/2.

*Good points.* Let B = max_{ṽ∈M}‖ṽ‖₁ and let 𝒳_n be the set of all X ∈ Z^d with ⟨ṽ, X⟩ ∈ {1, …, n} for all ṽ ∈ M and ⟨κ, X⟩ ≠ 0 for all κ ∈ Z^d with 0 < ‖κ‖₁ ≤ 2DB. The set U = {x ∈ R^d : 0 < ⟨ṽ, x⟩ < 1 for all ṽ ∈ M} is open and convex, it is not empty since X⁰/2 ∈ U by (7.1), and it is bounded since M spans R^d. So nU contains ≥ 2c₁n^d points of Z^d for large n, with c₁ > 0; at most O(n^{d−1}) of them lie on the finitely many hyperplanes κ^⊥. Hence c₁n^d ≤ |𝒳_n| ≤ C₁n^d for large n. (All constants depend on M, D and p, not on n. The points of 𝒳_n lie in a box [−C₁n, C₁n]^d.) For X ∈ 𝒳_n the numbers a_v(X) = ⟨ṽ, X⟩, v ∈ M₀, are different, because 0 < ‖ṽ − w̃‖₁ ≤ 2B for v ≠ w.

*Second moment.* Let Z be the number of X ∈ 𝒳_n with a_v(X) ∈ A_n for all v ∈ M₀, and let q_j be the probability that j given elements belong to A_n. By (1.a) q_j ≤ (N/n)^j, and q_s ≥ (N/n)^s(1 − s/N)^s = (1 − o(1))(N/n)^s. So EZ = |𝒳_n|q_s ≥ c₂n^{d−(1−p)s} → ∞, since d ≥ βs > (1−p)s. (N/n ≥ ½n^{−(1−p)}.)
EZ² is the sum of q_{2s−r} over all pairs (X, X') ∈ 𝒳_n², r = |{a_v(X)} ∩ {a_v(X')}|. The pairs with r = 0 contribute at most |𝒳_n|²(N/n)^{2s} = (1 + o(1))(EZ)². If r ≥ 1, there are different v_1, …, v_r ∈ M₀ and different w_1, …, w_r ∈ M₀ with ⟨ṽ_i, X⟩ = ⟨w̃_i, X'⟩. For fixed (v_i), (w_i) and fixed X' the point X lies on an affine subspace of codimension rank{ṽ_1, …, ṽ_r} ≥ βr, so there are at most C n^{d−βr} such X. So the pairs with given r ≥ 1 contribute at most
C n^{2d−βr}(N/n)^{2s−r} ≤ C'(EZ)² n^{−βr}(n/N)^r ≤ C''(EZ)² n^{−(β−1+p)r} = o((EZ)²).
Hence Var Z = o((EZ)²), and Prob(Z = 0) → 0 by Chebyshev's inequality.

*Conclusion.* If Z > 0, take X ∈ 𝒳_n with a_v(X) ∈ A_n for all v, and P(x) = Σ_vc_ve(a_v(X)x). Then spec P ⊂ A_n, P has s = K(η) terms and ‖P‖ = ‖c‖₂. Let u₁ = |Q̃|²/‖c‖₂² on T^d and u₂ = |P|²/‖P‖² on T. For i ≤ D, |Q̃|^{2i} is a trigonometric polynomial Σψ_κe(⟨κ, w⟩) with ‖κ‖₁ ≤ 2DB, and P(x) = Q̃(xX); so ∫_T|P|^{2i} = Σ_{⟨κ,X⟩=0}ψ_κ = ψ₀ = ∫_{T^d}|Q̃|^{2i}. Lemma 1 gives ω₀/2 ≤ 2μ{|P| < η‖P‖} + ω₀/4, that is, μ{|P| < η‖P‖} ≥ ω₀/8 = m₁. This is the first assertion.

*Consequences.* Let F and s_n → ∞ be given. Choose η with η² m₁ ≤ F(m₁). For large n, K(η) ≤ s_n. With probability tending to 1 there is P as above; let E ⊂ {|P| < η‖P‖} have the measure m₁. Then ∫_E|P|² < η²m₁‖P‖² ≤ F(μ(E))‖P‖². So no F works in the question N233, also if only polynomials with at most s_n terms are considered. ∎

## 8. Theorem 4(c)

**Lemma 4.** Let β > 1/2 and (t, M) ∈ 𝒞_β. Then for every r ∈ Z^t, r ≠ 0, there are at most 1/(2β−1) pairs (v, w) ∈ M² with v − w = r.

*Proof.* Join w to w + r whenever both are in M; let m be the number of these edges. No cycles occur, so the edges form disjoint paths (progressions with difference r). Let π be the number of paths with at least one edge; π ≤ m, and they have m + π vertices. The vertices lie in the span of r and of the π first points. So β(m + π) ≤ π + 1, hence βm ≤ 1 + (1−β)π ≤ 1 + (1−β)m. ∎

*Nazarov's theorem* (F. Nazarov 1993, Theorem 3.6; checked in the source, Section 12): C(E, Λ) ≤ exp{B(ε, R(Λ)) μ(E)^{−2−ε}} for Λ ⊂ Z with R(Λ) < ∞ and small ε > 0. Take ε = 1/2; since μ(E) ≤ 1, C(E, Λ) ≤ exp{B(1/2, R(Λ)) μ(E)^{−3}}. Let R = ⌊1/(2β−1)⌋ and B = max_{R'≤R}B(1/2, R'). If R(Λ) ≤ R, f ∈ L²(T) has its spectrum in Λ, f ≠ 0, and E = {|f| < η‖f‖} has the measure m > 0, then ‖f‖² ≤ e^{Bm^{−3}}η²m‖f‖², so log(1/η²) ≤ Bm^{−3}. So for 0 < η < 1

(8.1) μ{|f| < η‖f‖} ≤ b(η) := (B/log(1/η²))^{1/3} → 0 as η → 0.

Let (t, M) ∈ 𝒞_β, c ∈ C^M, c ≠ 0, s = |M|, 0 < η < 1, 0 < τ ≤ 1/e, and D, η₁ as in Lemma 1. For h ∈ N let X_h = (1, h, …, h^{t−1}) and Λ_h = {⟨v, X_h⟩ : v ∈ M}, P_h(x) = Q_c(xX_h). For a given κ ∈ Z^t, κ ≠ 0, ⟨κ, X_h⟩ is a nonzero polynomial in h, so it is not 0 for large h. So for large h: (1) ⟨κ, X_h⟩ ≠ 0 for all nonzero κ that are sums of at most 2D elements of M ∪ (−M), which gives ‖P_h‖ = ‖c‖₂ and equal moments of |P_h|² and |Q_c|² up to the order D, as in Section 7; (2) ⟨(v−w) − (v'−w'), X_h⟩ = 0 only if v − w = v' − w' (v, w, v', w' ∈ M), which gives R(Λ_h) ≤ R(M) ≤ R by Lemma 4. Lemma 1 and (8.1) give Haar{|Q_c| ≤ η₁‖c‖₂} ≤ 2b(η) + 2τ. So ω_β(η/(2 log^{1/2}(1/τ))) ≤ 2b(η) + 2τ. Given ϱ > 0, choose τ and then η such that the right side is < ϱ. Since ω_β is nondecreasing, ω_β(η') → 0 as η' → 0. ∎

## 9. Corollary 5

(i) (D_β) holds for all β > β*, by the definition of β* and monotonicity. If p < 1 − β*, choose α with β* < α < 1 − p (α > 0); (D_α) holds and Theorem 4(a) gives 𝒮(p). If p > 1 − β*, choose β with 1 − p < β < β* (β ≤ 1); (D_β) fails and Theorem 4(b) shows that 𝒮(p) fails and that N233 has a negative answer.
(ii) Let p₀ ∈ (1/2, 1). If (D_{1/2}) fails, then Theorem 4(b) applies with β = 1/2 > 1 − p₀, so 𝒮(p₀) fails and N233 has a negative answer for p₀. By Lemma 2 and its converse 𝒞_{1/2} is the class of the (t, M) for which M is a union of two linearly independent sets. ∎

## 10. Remarks, special cases

1. *Lemma 4 is sharp.* M = {v_i, v_i + r : i ≤ 3} with v_1, v_2, v_3, r linearly independent has β = 2/3 and three representations of r; 1/(2·⅔ − 1) = 3. For β = 1/2 there is no bound: k pairs {v_i, v_i + r} have rank k + 1 and 2k elements. So the proof of (c) stops exactly at 1/2.
2. *Relation to unions of spectra (my addition).* If for some k the constant C(E, Λ_1 ∪ … ∪ Λ_k) has a bound that depends only on μ(E) and k for all Λ_j ⊂ Z with R(Λ_j) ≤ 1, then (D_{1/k}) holds: by Lemma 2 every M in 𝒞_{1/k} is a union of k linearly independent sets, a linearly independent set has R ≤ 1, and the argument of Section 8 works with this bound in place of Nazarov's theorem (it needs only that the bound is finite for every μ(E) > 0). So a positive answer to Nazarov's question on unions of spectra for all k would give β* = 0 and 𝒮(p) for all p < 1.
3. *The shift in Section 7 is needed.* For β ≤ 2/3 a set M₀ ∈ 𝒞_β can contain v, w, −v−w, and then no X makes all ⟨v, X⟩ positive.
4. *Lemma 3 and the group generated by the short relations.* This group can have an index > 1 in W ∩ Z^S (Section 11 has an example with 20 elements and index 2). This does no harm: the elements of W ∩ Z^S that it misses are longer than L, and Lemma 3(ii) uses only κ with ‖κ‖₁ ≤ L.
5. *Threshold.* The condition β > 1 − p in (b) and α < 1 − p in (a) is the usual one for configurations in random sets: for M = {(1,0), (1,1), (1,2)} (three-term progressions) β = 2/3, and random sets with n^p elements contain such progressions for p > 1/3 and, by Proposition 2, typically no short three-term relations at all for p < 1/3.

6. *What is unconditional.* Together, (a) and (c) give 𝒮(p) for p < 1/2 only. There a stronger statement is immediate: by a first moment count n^{1+r−2r(1−p)} → 0 for r > 1/(1−2p), so with probability tending to 1 R(A_n) ≤ C(p), and Nazarov's theorem gives the inequality for all polynomials with spectrum in A_n, without a bound on the number of terms. For p ≥ 1/2 Theorem 4(a) is conditional on (D_α) for some α < 1 − p ≤ 1/2. Theorem 3 is unconditional for all p < 1.

## 11. Tests (evidence only; no proof uses them)

* `code_blind_A/check_torus.py`: Lemma 3 for 400 random spectra with 3 to 5 elements (all subsets S', exact ranks; moments up to the order L/2 agree), and for a spectrum with 20 elements, L = 8, whose short relations generate only a subgroup of index 2 of W ∩ Z^S; the moments of the orders 1 to 4 on T and on T^15 agree there as well.
* `check_rank_bound.py`: Lemma 4 for 1500 random sets with β > 1/2, all subsets, exact: no exception; the example of Remark 1 has β = 2/3, R = 3.
* `check_embedding.py`: for M = {e_i, e_i + r : i ≤ 3} (β = 2/3, threshold 1 − β = 1/3) random sets with n^p elements, n = 10⁴, …, 10⁷, contained the configuration in all of 60 trials for p = 0.45, and in at most 2% of the trials for p = 0.28 and p = 0.20. For one copy found for n = 10⁶ the measures of the sets of small values on T and on T⁴ agree within the sampling error, and the inequality of Lemma 1 holds.

## 12. Literature

Searched after the proofs were written (12:18–12:20 PT): web searches, the arXiv interface (with a control query), and the text of F. Nazarov's paper of 1993 (author's preprint, archived copy). No search result came from a copy of this repository.

* *Theorem used in Section 8:* F. L. Nazarov, *Local estimates for exponential polynomials and their applications to inequalities of the uncertainty principle type*, Algebra i Analiz 5 (1993), no. 4, 3–66, Theorem 3.6: checked in the preprint; hypotheses and conclusion as in Section 8. The paper uses random sets only to show that this theorem is nearly sharp (Section 4.3); it says nothing on random sets with p > 1/2.
* *Lemma 2:* A. Horn, *A characterization of unions of linearly independent sets*, J. London Math. Soc. 30 (1955), 494–496, and R. Rado (1962); the statement was checked in Horn's abstract (Bull. Amer. Math. Soc. 1955, no. 144) and in arXiv:1112.0161. The proof above is self-contained.
* *Second moment in Section 7:* the existence of solutions of linear systems in random sets, with the same rank condition and the same method, is the 1-statement of the threshold theorem of J. Rué, C. Spiegel, A. Zumalacárregui, arXiv:1212.5496, Theorem 1.2 (for sets with independent elements, and for systems with a positive solution). So this part of (b) is known in substance; the shift that makes all values positive and the transfer of the small values are additional.
* I found no result on the values of polynomials with few terms and random spectrum for p > 1/2, and none on (D_β). Related, for another class: Nazarov, Nishry, Sodin, arXiv:1301.0529 (Rademacher Fourier series).

*Verdict:* Theorems 1, 3, 4, Proposition 2 and Corollary 5 are new as far as this short search shows; the counting arguments are standard. A complete priority search was not made.
