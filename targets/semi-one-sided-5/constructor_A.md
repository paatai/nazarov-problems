Curated by Paata Ivanisvili

# Constructor report A — N134: the missing lemma as one extremal inequality for heads (semi-one-sided-5)

Tuesday 22 December 2026, PT. Started 06:40; this version finished 09:28 and frozen (see MAIN_READY.txt). "[SOS, …]" refers to the project paper
`paper/semi-one-sided/main.tex` (version 4) and its numbering; "[S4]" to `targets/semi-one-sided-4/constructor_A.md`.

**Status: PARTIAL (all claims tagged [proved] below are proved; not yet audited).** We reduce Nazarov's question (N134: is e^{Cab} enough
in Theorem 2.4, without the factor log(ab)?) to one inequality for an extremal problem on the circle: for a finite measure μ and a finite
set K of positive integers, cost_μ(K) ≤ c_0 exp(B|K| + Aμ(𝕋)). A bound of this form, for the measures l·χ_E dm with |E| = β and A < (1−β)/β,
gives the missing lemma (L*) of [SOS] for sets F of measure ≥ 1−β, and hence an affirmative answer to the question (Theorem 1). We
formulate a sharp form, Conjecture X: cost_μ(K) ≤ D(μ(𝕋), |K|), where D(M,n) is the cost for a point mass of mass M and the head
{1,…,n}. Conjecture X would give the question with every constant C_Q > 48 log(4√2) (≈ 83.2). We prove Conjecture X for the heads
{1,…,n} (Theorem 2), exact formulas and a first variation formula for the cost (Proposition 3), and that Conjecture X follows from a
pointwise-in-mass inequality (S) for the minimizers (Proposition 4). **Not claimed:** Conjecture X, inequality (S), and so no answer to
N134. Numerical evidence for both is strong (Section 7).

---

## 1. Claims

**Conventions.** m is normalized Lebesgue measure on 𝕋 = {|z| = 1}; for a function or measure on 𝕋 let μ̂(q) = ∫ζ̄^q dμ(ζ); H² is the
Hardy space of the disc, f̂(k) (k ≥ 0) are Taylor coefficients, ‖·‖ is the norm of L²(m); for f ∈ H² let f_{≤n} = Σ_{k≤n}f̂(k)z^k. For a
finite positive Borel measure μ on 𝕋 let

    δ_μ(z) = exp(−2Σ_{q≥1} μ̂(q) z^q),   z ∈ 𝔻.

Then |δ_μ(z)| = exp(μ(𝕋) − P[μ](z)) ≤ e^{μ(𝕋)}, where P[μ] is the Poisson integral; so δ_μ ∈ H^∞ and δ_μ(0) = 1. For a finite set K ⊂ {1,2,3,…}
let

    cost_μ(K) = min{ ‖v‖ : v ∈ H², v(0) = 1, (δ_μ v)^(k) = 0 for all k ∈ K },

and let v_{μ,K} be the (unique) minimizer. So cost_μ(∅) = 1, and cost_μ(K) ≥ 1 always. For M ≥ 0 and q ≥ 0 let E_q(M) ≥ 0 be the coefficient of
z^q in exp(2Mz/(1−z)) = exp(2MΣ_{j≥1}z^j), so E_0 = 1, and for n ≥ 0 let D(M,n) = (Σ_{q=0}^nE_q(M)²)^{1/2}.

**Conjecture X.** cost_μ(K) ≤ D(μ(𝕋), |K|) for every finite positive measure μ on 𝕋 and every finite K ⊂ {1,2,3,…}. [open]

**Theorem 1 (reduction) [proved].** Let 0 < β ≤ ½, A ≥ 0 with Aβ < 1−β, B ≥ 0 and c_0 ≥ 1. Suppose that

  (1.1)  cost_μ(K) ≤ c_0 exp(B|K| + Aμ(𝕋))

for all measures μ = l·χ_E dm with l > 0 and E ⊂ 𝕋 measurable, |E| = β, and all finite K ⊂ {1,2,3,…}. Let n ≥ 1 and N ≥ 0 be integers, let h ∈ H² with
‖h‖ ≤ 1 be such that at most n of the coefficients ĥ(k), 0 ≤ k < N, are nonzero, let F ⊂ 𝕋 be measurable with |F| ≥ 1−β, and let 0 < ρ ≤ 1 with
∫_F|h|²dm ≤ ρ². Then |ĥ(N)| ≤ √2 c_0 e^{Bn} ρ^{1−β−Aβ}. Consequently (by [SOS, Proposition 8.1(c)] with ν = 1−β) Problem Q of [SOS], that is
N134, has an affirmative answer with every constant C_Q > 4 log(√2c_0e^B)/(β(1−β−Aβ)).

**Corollary 1.1.** If Conjecture X holds, then the statement (L*) of [SOS] holds with C = 4√2 and ϑ = 1/6, and N134 has an affirmative answer
with every constant C_Q > 48 log(4√2).

**Theorem 2 (dense heads) [proved].** For every finite positive measure μ and n ≥ 0, |(1/δ_μ)^(q)| ≤ E_q(μ(𝕋)) for all q ≥ 0, and

    cost_μ({1,…,n}) = ‖(1/δ_μ)_{≤n}‖ ≤ D(μ(𝕋),n).

If μ is a point mass, all these inequalities are equalities. So Conjecture X holds for the heads {1,…,n} and is sharp for each n and each mass.

**Proposition 3 (structure of the cost) [proved].** Let μ be a finite positive measure, δ = δ_μ, and let K ⊂ {1,2,3,…} be finite and nonempty.
(a) Let B_{jk} = Σ_{i=0}^{min(j,k)} δ̂(j−i)·conj(δ̂(k−i)) for j, k ≥ 0, and B[J] = (B_{jk})_{j,k∈J} for finite J ⊂ {0,1,2,…}. Then B[J] is positive definite,
det B[J] ≥ 1, and cost_μ(K)² = det B[K]/det B[K−1], where K−1 = {k−1 : k ∈ K}.
(b) Σ_{i=0}^∞ log cost_μ(K+i)² ≤ 2μ(𝕋)|K|, where K+i = {k+i : k ∈ K}. In particular cost_μ(K) ≤ e^{μ(𝕋)|K|}.
(c) (first variation) Let ν be a finite real measure and ε_0 > 0 with μ+εν ≥ 0 for 0 ≤ ε ≤ ε_0. Then ε ↦ log cost_{μ+εν}(K)² has at ε = 0 the
right derivative 2(∫|v|²dν/‖v‖² − ν(𝕋)), where v = v_{μ,K}. In particular, for a probability measure μ̄ the function
c(M) = cost_{Mμ̄}(K)² satisfies c′(M) = 2(∫|v_M|²dμ̄ − c(M)) for M ≥ 0, with v_M = v_{Mμ̄,K} (and c(M) = ‖v_M‖²).
(d) For every M > 0 the supremum of cost_μ(K) over the measures with μ(𝕋) = M is attained. If μ is a maximizer and v = v_{μ,K}, then
|v(ζ)| = max_𝕋|v| for every ζ ∈ supp μ.

**Proposition 4 (a sufficient inequality) [proved].** For n ≥ 1 let Ψ_n : [1,∞) → [1,∞) be the function with
Ψ_n(Σ_{q≤n}E_q(t)²) = (Σ_{q≤n}E_q(t))² for t ≥ 0. Suppose that for every probability measure μ̄ on 𝕋, every M ≥ 0 and every finite nonempty
K ⊂ {1,2,3,…}, with n = |K| and v = v_{Mμ̄,K},

  (S)  ∫|v|²dμ̄ ≤ Ψ_n(‖v‖²).

Then Conjecture X holds. In (S) equality holds if μ̄ is a point mass and K = {1,…,n}.

---

## 2. Claim ledger
| Claim | Tag |
|---|---|
| Theorem 1, Corollary 1.1 | [proved] §3; the implication (L*) ⇒ N134 is [SOS, Proposition 8.1(c)] (verified in the first pass) |
| Theorem 2 | [proved] §4 |
| Proposition 3 (a)–(d) | [proved] §5 |
| Proposition 4 | [proved] §6 (a conditional statement) |
| Conjecture X; inequality (S) | [open]; numerical evidence §7 |

## 3. Proof of Theorem 1 and Corollary 1.1

*Theorem 1.* We may replace F by a subset of measure exactly 1−β, because the hypothesis on h gets weaker. If ρ = 1, then
|ĥ(N)| ≤ ‖h‖ ≤ 1 ≤ √2c_0e^{Bn}. Let 0 < ρ < 1, l = log(1/ρ) > 0, E = 𝕋∖F, so |E| = β, and μ = l·χ_E dm, so μ(𝕋) = lβ. Let Ω be the outer
function with |Ω| = 1/ρ on F, |Ω| = 1 on E and Ω(0) > 0. Then Ω ∈ H^∞ and Ω(0) = exp(∫log|Ω|dm) = ρ^{−(1−β)}. Moreover Ω/Ω(0) = δ_μ: both are outer
functions that are positive at 0, and on 𝕋, log|Ω/Ω(0)| = l·χ_F − l(1−β) = lβ − l·χ_E = μ(𝕋) − dμ/dm = log|δ_μ| a.e. (the last equality
because log|δ_μ| = μ(𝕋) − P[μ] in 𝔻).

Let K = {k ∈ {1,…,N} : ĥ(N−k) ≠ 0}, so |K| ≤ n, and let v ∈ H² with v(0) = 1 and (δ_μv)^(k) = 0 for k ∈ K. The product h·δ_μv is in H¹, and
its coefficient at N is Σ_{k=0}^N(δ_μv)^(k)ĥ(N−k). For k = 0 the term is ĥ(N). For 1 ≤ k ≤ N either k ∈ K and the first factor vanishes, or
k ∉ K and ĥ(N−k) = 0. Hence ĥ(N) = ∫_𝕋 z̄^Nh·δ_μv dm, and

    |ĥ(N)| ≤ Ω(0)^{−1}∫|h||Ω||v|dm ≤ ρ^{1−β}‖hΩ‖‖v‖ ≤ √2ρ^{1−β}‖v‖,

since ‖hΩ‖² = ρ^{−2}∫_F|h|² + ∫_E|h|² ≤ 2. (This is [SOS, Lemma 11.1], for v ∈ H² instead of polynomials.) Minimizing over v and using
(1.1), |ĥ(N)| ≤ √2ρ^{1−β}c_0e^{B|K|+Alβ} ≤ √2c_0e^{Bn}ρ^{1−β−Aβ}. As n ≥ 1 and √2c_0e^B ≥ 1, this is the inequality of (L*) for |F| ≥ 1−β with
C = √2c_0e^B and ϑ = 1−β−Aβ > 0. [SOS, Proposition 8.1(c)] with ν = 1−β ∈ [½,1) gives the last claim. ∎

*Corollary 1.1.* For 0 < r < 1, E_q(M)r^q ≤ exp(2Mr/(1−r)) for each q, and by Parseval's identity on |z| = r even
Σ_qE_q(M)²r^{2q} ≤ max_{|z|=r}|exp(2Mz/(1−z))|² = exp(4Mr/(1−r)). Hence D(M,n) ≤ r^{−n}exp(2Mr/(1−r)). With r = ¼, Conjecture X gives (1.1) for
β = ½, c_0 = 1, B = log 4 and A = ⅔, and Aβ = ⅓ < ½. Theorem 1 gives |ĥ(N)| ≤ √2·4^nρ^{1/6} ≤ (4√2)^nρ^{1/6} for |F| ≥ ½, and the constant
4 log(4√2)/(½·⅙) = 48 log(4√2). ∎

## 4. Proof of Theorem 2
Let φ = 1/δ_μ = exp(2Σ_{q≥1}μ̂(q)z^q) (a formal power series; it need not belong to H²). For v ∈ H² with v(0) = 1, the conditions
(δ_μv)^(k) = 0, 1 ≤ k ≤ n, say that (δ_μv)_{≤n} = 1. The coefficients of δ_μv up to n depend only on v_{≤n}, and the map
v_{≤n} ↦ (δ_μv)_{≤n} is linear and triangular with unit diagonal, because δ_μ(0) = 1; hence it is injective. As δ_μφ = 1, the conditions
are equivalent to v_{≤n} = φ_{≤n}. So the minimum is ‖φ_{≤n}‖, attained at v = φ_{≤n}.
Since |2μ̂(q)| ≤ 2μ(𝕋) for all q ≥ 1, the series 2Σμ̂(q)z^q is majorized, coefficient by coefficient, by 2μ(𝕋)Σ_{q≥1}z^q. The coefficients of
the exponential of a power series without constant term are polynomials with nonnegative coefficients in the coefficients of the series;
so |φ̂(q)| ≤ E_q(μ(𝕋)) for all q, and ‖φ_{≤n}‖ ≤ D(μ(𝕋),n). If μ = Mδ_ζ (a point mass), then μ̂(q) = Mζ̄^q and φ(z) = exp(2MΣ(ζ̄z)^q), so
|φ̂(q)| = E_q(M) and all inequalities are equalities. ∎
*Remark.* The inequality ‖φ_{≤n}‖ ≤ D(μ(𝕋),n) is also a special case of Rogosinski's theorem on subordinate functions, because
φ = E∘ω with E(z) = exp(2μ(𝕋)z/(1−z)) and a Schur function ω with ω(0) = 0 (write the Herglotz transform of μ as μ(𝕋)(1+ω)/(1−ω)).

## 5. Proof of Proposition 3
Put C_k = Σ_{i=0}^k conj(δ̂(k−i))z^i for k ≥ 0. So C_0 = 1, C_k is a polynomial of degree exactly k with leading coefficient conj(δ̂(0)) = 1,
(δv)^(k) = ⟨v,C_k⟩ for v ∈ H², and ⟨C_k,C_j⟩ = B_{jk}. Also C_k = P_+(δ̄z^k) (P_+ is the projection of L² onto H²), because δ is bounded on 𝕋.
Hence v_{μ,K} is the vector of least norm with ⟨v,C_0⟩ = 1 and v ⊥ C_k for k ∈ K. With V = span{C_k : k ∈ K} and x = C_0 − Π_VC_0 this vector is x/‖x‖², and

  (5.1)  cost_μ(K)^{−2} = ‖x‖² = dist(C_0,V)² = min{‖Σ_{j∈{0}∪K}p_jC_j‖² : p_0 = 1}.

(The minimizer is unique because the C_j are linearly independent; in particular v_{μ,K} and x are polynomials of degree at most max K.)

**(a)** Let J = {j_1 < … < j_s}. Since the degrees of the C_j are different, B[J] (the Gram matrix of the C_j, j ∈ J) is positive definite, and
det B[J] = Π_i dist(C_{j_i}, span{C_{j_1},…,C_{j_{i−1}}})² ≥ Π_i dist(C_{j_i}, polynomials of degree < j_i)² = 1, because C_{j_i} = z^{j_i}+lower terms.
By (5.1) and the formula for distances by Gram determinants, cost_μ(K)² = det B[K]/det B[{0}∪K]. Now B_{00} = 1, B_{j0} = δ̂(j), B_{0k} = conj(δ̂(k)), and
for j, k ≥ 1 the term i = 0 of B_{jk} is δ̂(j)conj(δ̂(k)) and the other terms are those of B_{j−1,k−1}; so B_{jk} = δ̂(j)conj(δ̂(k)) + B_{j−1,k−1}. Subtracting
δ̂(j) times row 0 from row j (j ∈ K) turns the block B[K] into B[K−1] and column 0 into (1,0,…,0). Hence det B[{0}∪K] = det B[K−1]. ∎

**(b)** By (a), Σ_{i=0}^I log cost_μ(K+i)² = log det B[K+I] − log det B[K−1] ≤ log det B[K+I]. For a = (a_k)_{k∈K},
Σ_{j,k}ā_jB_{j+I,k+I}a_k = ‖Σ_ka_kC_{k+I}‖² = ‖P_+(δ̄Σ_ka_kz^{k+I})‖² ≤ e^{2μ(𝕋)}|a|², since |δ| ≤ e^{μ(𝕋)}. So det B[K+I] ≤ e^{2μ(𝕋)|K|}. All terms of the sum
are nonnegative, because cost ≥ 1, so the series converges and has the stated bound, and each term is at most 2μ(𝕋)|K|. ∎

**(c)** Let δ_ε = δ_{μ+εν}, let C_k^ε, x_ε, v_ε be the corresponding objects, and let p(ε) be the minimizer in (5.1) (p_0(ε) = 1). The coefficients of
δ_ε are polynomials in ε, μ̂(1),…,ν̂(1),…; by Cramer's rule and (a) the entries of p(ε) are rational functions of ε whose denominators are at
least 1 on [0,ε_0]. So ε ↦ ‖x_ε‖² is differentiable on [0,ε_0]. In the derivative of ‖Σp_j(ε)C_j^ε‖² the terms with p′(ε) contribute
2Re⟨Σ_{j∈K}p_j′(ε)C_j^ε, x_ε⟩ = 0, because p_0′ = 0 and x_ε ⊥ C_j^ε for j ∈ K. So

  (5.2)  d‖x_ε‖²/dε = 2Re⟨Σ_jp_j(ε)∂_εC_j^ε, x_ε⟩.

*Smooth case.* Suppose first that μ and ν have C^∞ densities. Put g = 2Σ_{q≥1}ν̂(q)z^q; then g is smooth on 𝔻̄, ĝ(0) = 0, ∂_εδ_ε = −gδ_ε, and on 𝕋,
Re g = P[ν]−ν(𝕋) = dν/dm − ν(𝕋). With P = Σ_jp_j(ε)z^j we have Σp_jC_j^ε = P_+(δ̄_εP) = x_ε and Σp_j∂_εC_j^ε = −P_+(ḡδ̄_εP). Write δ̄_εP = x_ε + y with y ∈ L²
and ŷ(q) = 0 for q ≥ 0. Then ⟨P_+(ḡδ̄_εP),x_ε⟩ = ∫ḡ|x_ε|²dm + ⟨ḡy,x_ε⟩, and ⟨ḡy,x_ε⟩ = 0, because ḡ and y have only negative frequencies. Hence
d‖x_ε‖²/dε = −2∫(Re g)|x_ε|²dm = −2(∫|x_ε|²dν − ν(𝕋)‖x_ε‖²), and

  (5.3)  d/dε log cost_{μ+εν}(K)² = −d/dε log‖x_ε‖² = 2(∫|v_ε|²dν/‖v_ε‖² − ν(𝕋)),   v_ε = x_ε/‖x_ε‖².

*General case.* Let μ_i = P_{r_i}∗μ and ν_i = P_{r_i}∗ν with r_i → 1. These measures have smooth densities, μ_i+εν_i ≥ 0 on [0,ε_0], and μ̂_i(q) → μ̂(q),
ν̂_i(q) → ν̂(q) for every q. We integrate (5.3) for (μ_i,ν_i) from 0 to ε. By the formulas for p(ε) (denominators at least 1) and the lower
bound ‖x‖² ≥ e^{−2(μ_i+sν_i)(𝕋)|K|} from (b), the coefficients of the minimizers v^i_s converge to those of v_s, uniformly for s ∈ [0,ε_0]. The integral ∫|v^i_s|²dν_i is a finite combination of the numbers ν̂_i(q), |q| ≤ max K, so it
converges uniformly in s to ∫|v_s|²dν. Hence (5.3) holds in integrated form for (μ,ν). The integrand is continuous in s, and differentiation
at ε = 0 gives the first claim. For the second claim take μ = Mμ̄ and ν = μ̄, and for M > 0 also ν = −μ̄ (with ε_0 = M). ∎

**(d)** The entries of B[K] and B[K−1] are polynomials in μ̂(1),…,μ̂(max K), and det B[K−1] ≥ 1. So μ ↦ cost_μ(K) is weak-∗ continuous on the
weak-∗ compact set {μ ≥ 0 : μ(𝕋) = M}, and the supremum is attained. Let μ be a maximizer and suppose that ζ_0 ∈ supp μ and
|v(ζ_0)| < max_𝕋|v| = |v(ξ)|. Choose an open arc I ∋ ζ_0 and η > 0 with |v|² ≤ |v(ξ)|² − η on I; then μ(I) > 0. Let ν = μ(I)δ_ξ − χ_Iμ. Then ν(𝕋) = 0
and μ+εν ≥ 0 for 0 ≤ ε ≤ 1, and by (c) the right derivative of log cost² at ε = 0 is
2(μ(I)|v(ξ)|² − ∫_I|v|²dμ)/‖v‖² ≥ 2ημ(I)/‖v‖² > 0. This contradicts the maximality. ∎

## 6. Proof of Proposition 4
*Ψ_n is well defined.* The functions Σ_{q≤n}E_q(t)² and Σ_{q≤n}E_q(t) are continuous and increasing for t ≥ 0 (the E_q are polynomials in t with
nonnegative coefficients, E_1(t) = 2t and n ≥ 1), they equal 1 at t = 0 and tend to ∞.
*The comparison function.* Let d(M) = D(M,n)². From ∂_M exp(2Mz/(1−z)) = 2Σ_{j≥1}z^j·exp(2Mz/(1−z)) we get E_q′ = 2Σ_{p<q}E_p. Hence
d′ = 4Σ_{0≤p<q≤n}E_pE_q = 2((Σ_{q≤n}E_q)² − Σ_{q≤n}E_q²) = f(d) with f(s) = 2(Ψ_n(s)−s). The function f is continuous on [1,∞), and f(s) > 0 for s > 1,
because for s = Σ_{q≤n}E_q(t)² with t > 0 we have f(s) = 4Σ_{p<q≤n}E_pE_q ≥ 4E_0E_1 = 8t > 0. So d is strictly increasing with d(0) = 1 and d(∞) = ∞. Let
Γ = d^{−1} : [1,∞) → [0,∞); it is continuous, Γ(1) = 0, and Γ′ = 1/f on (1,∞).
*Comparison.* Fix μ̄ and K with |K| = n ≥ 1 and let c(M) = cost_{Mμ̄}(K)². By Proposition 3(c) and (S), c is C¹ on [0,∞) and
c′ = 2(∫|v_M|²dμ̄ − c) ≤ f(c); also c ≥ 1 and c(0) = 1 (for M = 0 we have δ = 1 and v = 1). Let M_1 > 0. If c(M_1) = 1, then c(M_1) ≤ d(M_1). Otherwise
let a = max{M ∈ [0,M_1] : c(M) = 1}. On (a,M_1] we have c > 1 and (Γ∘c)′ = c′/f(c) ≤ 1, and Γ(c(M)) → Γ(1) = 0 as M ↓ a. Hence Γ(c(M_1)) ≤ M_1−a ≤ M_1,
that is, c(M_1) ≤ d(M_1) = D(M_1,n)². This is Conjecture X for μ = M_1μ̄. For μ = 0 it is trivial.
*Equality in (S).* If μ̄ = δ_ζ and K = {1,…,n}, then v = φ_{≤n} with φ̂(q) = E_q(M)ζ̄^q by Theorem 2; so ∫|v|²dμ̄ = |v(ζ)|² = (Σ_{q≤n}E_q(M))², while
‖v‖² = Σ_{q≤n}E_q(M)². ∎

## 7. Numerics [numerical; no proof uses it] (`code_A/`)
Double precision (orthogonalization of the vectors C_k). The counterexamples (i) and (iii) below and 60 random cases of Conjecture X and of (S)
were recomputed with 400-bit ball arithmetic (`recheck.py`); no violation, and the quoted values are confirmed. The outputs of the runs
quoted here are in `code_A/*.out`.
- *Conjecture X.* `random_test.py`: 321 715 random pairs (up to 8 atoms, mass ≤ 12, up to 6 head positions ≤ 79): no violation; the
  difference log cost − log D is ≤ 0 up to rounding and vanishes only for one atom (possibly split at one point) and K = {1,…,n}.
  `hill.py`: 910 hill climbs over the measure for random, arithmetic, clustered and lacunary heads with up to 8 terms: no violation. `joint_search.py`: 5282
  runs that maximize over the head and over all measures on grids of up to 48 points at once (exact gradient from Proposition 3(c)): the
  maximum found is equality, for one atom and K = {1,…,n}.
- *Inequality (S).* `s_up_climb.py S`: 319 hill climbs over measure, mass and head (n ≤ 7, positions ≤ 40, M ≤ 8): the largest value of
  ∫|v|²dμ̄/Ψ_n(‖v‖²) is 1.00000, for a point mass and K = {1,…,n}. The derivative formula of Proposition 3(c) was checked against finite
  differences (relative error below 10⁻⁸).
- *What is false.* (i) For a fixed head, a point mass need not be the worst measure of its mass: for K = {4,6,8,24,27,40} two
  nearly antipodal groups of atoms give a cost larger by a factor e^{3.07}. (ii) Moving one head position down to a free place can lower the
  cost (by up to e^{0.26} in 164 421 moves). So Conjecture X does not follow from either statement (`structure_test.py`). (iii) The
  certificate of [S4], which is optimal for {1,…,n} and proves (L*) for lacunary heads, exceeds D(M,n) by factors up to e^{14.9} for clustered
  heads (`gap_test.py`).

## 8. What is missing, and how it bears on N134
The missing step is inequality (1.1) with some β, A < (1−β)/β, B and c_0. For the application the measures are l·χ_Edm with |E| small, so A
may be large, and the exact constants in Conjecture X are not needed. Candidates: (i) (S), which gives Conjecture X by Proposition 4;
it need only hold along one path from 0 to μ for every μ (the proof of Proposition 4 works along every C¹ path μ_s with dμ_s/ds ≥ 0,
with ∫|v_s|²dν_s ≤ ν_s(𝕋)Ψ_n(‖v_s‖²), ν_s = dμ_s/ds); (ii) a weaker inequality of the same kind with a function f that gives
cost² ≤ c_0²exp(2(B n + AM)). By Theorem 2 the heads {1,…,n}, which correspond to a window next to the target, are the extremal ones in
Conjecture X, and there the bound holds.

## 9. Literature and credit
- *Theorem 1.* The duality behind it is standard in prediction theory with missing observations (T. Nakazi, Studia Math. 78 (1984), 7–14;
  P. Bondon, Stochastic Process. Appl. 98 (2002), 67–76; M. Pourahmadi, A. Inoue, Y. Kasahara, Proc. Amer. Math. Soc. 135 (2007), 1233–1239)
  and is [SOS, Lemma 11.1]. New here: the formulation for all measures, the condition A < (1−β)/β, and that one inequality for all heads
  gives the question. *Novelty:* moderate; it is a reduction.
- *Theorem 2.* The bound ‖φ_{≤n}‖ ≤ D is a special case of Rogosinski's theorem on subordinate functions (W. Rogosinski, Proc. Cambridge
  Philos. Soc. 35 (1939), 1–26; see also Proc. London Math. Soc. (2) 48 (1943), 48–82); the termwise bound is the classical majorant
  principle for the exponential.
- *Proposition 3.* (a) is the known determinant formula for prediction with missing observations (Bondon; see [SOS, Remark 11.3]); the
  form det B[K]/det B[K−1], (b) and (d) follow a suggestion of the coordinator of this project; (c) is a first variation (envelope)
  computation.
- *Conjecture X and Proposition 4:* new as far as we can tell. Searches (22 December 2026): sparse polynomials and model spaces
  (Turán-type inequalities); upper bounds for the prediction error with observations missing at arbitrary times; Rogosinski-type
  inequalities for partial sums with gaps; Turán–Nazarov lemmas for H² functions with a sparse head. Nothing found contains Conjecture X.
  Closest in spirit: R. Zhang, arXiv:2607.10501 (2026), who proves that a sum of k exponentials with arbitrary real frequencies grows outside an
  interval at most like exp(O(k arcosh x)), that is, like a polynomial of degree k−1. P. Bondon, J. Time Ser. Anal. 26 (2005), 519–525, gives
  simple bounds for the error variance with missing observations (only the abstract was read).

## 10. Points an auditor should attack
1. Theorem 1: that F may be shrunk to measure exactly 1−β; Ω/Ω(0) = δ_μ with the sign conventions; the coefficient identity for
   h·δ_μv when N < max K (then K ⊂ {1,…,N} by definition).
2. Corollary 1.1: the bound for D(M,n) and the constant in [SOS, Proposition 8.1(c)].
3. Theorem 2: that φ need not be in H² and that only φ_{≤n} is used.
4. Proposition 3(a): the row operation, and det B[J] ≥ 1. (b): the bound of B[K+I] and the telescoping.
5. Proposition 3(c): the envelope step (p′ enters only through directions orthogonal to x), the vanishing of ⟨ḡy,x⟩, and the
   approximation by smooth measures. For atomic measures g is not integrable, so the smooth case and the limit are both needed.
6. Proposition 4: f is not Lipschitz at s = 1, so the comparison uses Γ = d^{−1} and not uniqueness for the equation.

## 11. Proposed sheet text (LaTeX)
```latex
\item[(9)] \emph{A reduction to one extremal inequality} (fifth pass). For a finite positive measure $\mu$ on $\mathbb T$ let
$\delta_\mu=\exp(-2\sum_{q\ge1}\hat\mu(q)z^q)$, and for a finite set $K$ of positive integers let $\mathrm{cost}_\mu(K)$ be the least norm
in $L^2(\mathbb T)$ of a function $v\in H^2$ with $v(0)=1$ such that $\delta_\mu v$ has the coefficient $0$ at all $k\in K$. If there are
$0<\beta\le\frac12$, $B\ge0$, $c_0\ge1$ and $A<(1-\beta)/\beta$ with $\mathrm{cost}_\mu(K)\le c_0e^{B|K|+A\mu(\mathbb T)}$ for all $\mu=l\chi_E\,dm$,
$l>0$, $|E|=\beta$, and all $K$, then the lemma in (4) holds for $|F|\ge1-\beta$, and the problem has a positive answer. A sharp form is
the conjecture $\mathrm{cost}_\mu(K)\le D(\mu(\mathbb T),|K|)$, where $D(M,n)^2=\sum_{q\le n}E_q^2$ and $\exp(2Mz/(1-z))=\sum_qE_qz^q$. It would give the
positive answer with every constant larger than $48\log(4\sqrt2)\approx83.2$. The conjecture holds for $K=\{1,\dots,n\}$, with equality for
point masses; numerically no violation was found. The cost of a general $K$ satisfies $\mathrm{cost}_\mu(K)^2=\det B[K]/\det B[K-1]$, where
$B_{jk}=\sum_{i\le\min(j,k)}\hat\delta_\mu(j-i)\overline{\hat\delta_\mu(k-i)}$, and $\sum_{i\ge0}\log\mathrm{cost}_\mu(K+i)^2\le2\mu(\mathbb T)|K|$. The conjecture would follow
from the inequality $\int|v|^2d\bar\mu\le\Psi_{|K|}(\|v\|^2)$ for the minimizers $v$ for $\mu=M\bar\mu$, $\bar\mu$ a probability measure, where
$\Psi_n(\sum_{q\le n}E_q^2)=(\sum_{q\le n}E_q)^2$.
```
