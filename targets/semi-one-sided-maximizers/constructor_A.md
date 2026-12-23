Curated by Paata Ivanisvili

# Constructor report A — N134: the extremal cost as an integral over the maximizing measures (semi-one-sided-maximizers)

Tuesday 22 December 2026, PT. Started 10:38; frozen 11:43 (see MAIN_READY.txt). "[S5, …]" is `targets/semi-one-sided-5/constructor_A.md`
(frozen, md5 66daa992f71c400f6029ebe323692742) and "[S5b, …]" is `constructor_A2.md` in the same folder (frozen, md5
a0df0bdf77ca7076fa0b05fe0dec267e). The task was item 1 of the coordinator's notes on N134: show that the inequality (Z′) of [S5b] is
needed only for the measures that maximize the cost for a given head and mass, and look for a bound of max|v| for them.

**Status: PARTIAL.** Proved:
(1) For every head K the largest cost over all measures of mass M is given *exactly* by an integral, over smaller masses, of max|v|² at the
maximizing measures (Theorem 1). So Conjecture X of [S5] for the head K is *equivalent* to an integrated inequality for max|v| at
maximizers, and Nazarov's question N134 has an affirmative answer if max|v| at maximizers satisfies one of two bounds (Corollary 3).
(2) A maximizer is a sum of at most max K point masses, placed at points where |v| is maximal (Proposition 2).
(3) An identity for every measure, from Poisson smoothing (Proposition 4). At maximizers it gives the bound max|v|² ≲ (max K/M)^{1/2}‖v‖²,
which has the form that is needed, but with max K in place of |K| (Corollary 5).
**Not claimed:** any bound of max|v| at maximizers that depends only on |K| and M; Conjecture X; N134. Numerical searches support the
inequality max|v| ≤ Λ(M,|K|) for maximizers (Section 5).

---

## 1. Claims

**Notation.** m is normalized Lebesgue measure on 𝕋 = {|z| = 1}, ‖·‖ is the norm of L²(m), H² is the Hardy space of the disc, f̂(k) are Taylor (Fourier)
coefficients. For a finite positive Borel measure μ on 𝕋 let μ̂(q) = ∫ζ̄^qdμ(ζ) and δ_μ(z) = exp(−2Σ_{q≥1}μ̂(q)z^q). For a finite nonempty
set K ⊂ {1,2,3,…} let n = |K|, N = max K, and

    cost_μ(K) = min{‖v‖ : v ∈ H², v(0) = 1, (δ_μv)^(k) = 0 for all k ∈ K},

with the unique minimizer v_{μ,K} (a polynomial of degree ≤ N, [S5, Section 5]). For M ≥ 0 let

    m_K(M) = max{ e^{2M}cost_μ(K)² : μ ≥ 0, μ(𝕋) = M },

let 𝓜_K(M) be the set of measures where this maximum is attained (it is attained by [S5, Proposition 3(d)]), and for μ ∈ 𝓜_K(M) let
V(μ) = max_𝕋|v_{μ,K}| and U(μ) = V(μ)²/cost_μ(K)² = max_𝕋|v|²/‖v‖². Put V_K^+(M) = max{V(μ) : μ ∈ 𝓜_K(M)}, V_K^−(M) = min{V(μ) : μ ∈ 𝓜_K(M)} and
U_K^+(M) = max{U(μ) : μ ∈ 𝓜_K(M)}. E_q(M) is the coefficient of z^q in exp(2Mz/(1−z)), Λ(M,n) = Σ_{q≤n}E_q(M) = L_n(−2M) (Laguerre polynomial) and
D(M,n) = (Σ_{q≤n}E_q(M)²)^{1/2}. Conjecture X of [S5] is cost_μ(K) ≤ D(μ(𝕋),|K|) for all μ, K. For a trigonometric polynomial g let (|D|g)^(q) = |q|ĝ(q).

**Theorem 1 (exact formula for the extremal cost) [proved].** Let K be as above.
(a) m_K is nondecreasing and locally Lipschitz on [0,∞), m_K(0) = 1, and it has one-sided derivatives everywhere:

    m_K′(M+) = 2e^{2M}V_K^+(M)² for M ≥ 0,    m_K′(M−) = 2e^{2M}V_K^−(M)² for M > 0.

(b) Hence for every M ≥ 0

    max_{μ(𝕋)=M} cost_μ(K)² = e^{−2M}(1 + 2∫_0^M e^{2t}V_K^+(t)²dt) = exp(2∫_0^M (U_K^+(t) − 1)dt).

**Proposition 2 (maximizers) [proved].** Let M > 0, μ ∈ 𝓜_K(M), v = v_{μ,K} and V = V(μ). Then cost_μ(K)² ≥ 1+4M². The function V² − |v|² is a nonnegative
trigonometric polynomial of degree ≤ N that is not identically 0 and vanishes on supp μ. So μ is a sum of at most N point masses, each at a
point where |v| attains its maximum over 𝕋.

**Corollary 3 (reductions) [proved].** (i) Fix K, n = |K|. The inequality cost_μ(K) ≤ D(μ(𝕋),n) holds for all finite positive measures μ if and
only if ∫_0^M e^{2t}(V_K^+(t)² − Λ(t,n)²)dt ≤ 0 for every M ≥ 0. In particular it holds if V(μ) ≤ Λ(μ(𝕋),n) for every maximizer μ of every mass; so
(Z′) of [S5b] is needed only for maximizers.
(ii) Suppose there are A, B ≥ 0 and c_1 ≥ 1 with V(μ) ≤ c_1exp(B|K| + Aμ(𝕋)) for all finite nonempty K and all maximizers μ. Then
cost_μ(K) ≤ (1+c_1²)^{1/2}exp(B|K| + Aμ(𝕋)) for all μ and K, and N134 has an affirmative answer.
(iii) Suppose there are C ≥ 1 and 0 < ε ≤ 1 with U(μ) ≤ C(1 + (|K|/μ(𝕋))^{1−ε}) for all finite nonempty K and all maximizers μ of positive mass. Then
cost_μ(K) ≤ exp((C/ε)|K| + (2C−1)μ(𝕋)) for all μ and K, and N134 has an affirmative answer.

**Proposition 4 (dilation identity) [proved].** For every finite positive measure μ on 𝕋 and every finite nonempty K, with v = v_{μ,K},

    ∫_𝕋 |D|(|v|²) dμ = Σ_{q=1}^N q|v̂(q)|².

**Corollary 5 [proved].** Let M > 0, μ ∈ 𝓜_K(M) with atoms e^{it_j} of masses m_j, v = v_{μ,K}, V = V(μ), U = U(μ), and let f = Σ_q q|v̂(q)|²/‖v‖² be the
mean frequency of v. Then
(i) Σ_q q|v̂(q)|² = ∫_𝕋(V² − |v|²)W_μdm with W_μ(e^{it}) = Σ_jm_j/(2sin²((t−t_j)/2)) ≥ M/2, hence U ≤ 1 + 2f/M;
(ii) U ≤ max(2, (2πf/M)^{1/2}).
Since f ≤ N, max_{μ(𝕋)=M}cost_μ(K)² ≤ exp(2M + 4(2πNM)^{1/2}).
*Remark.* The last bound is weaker than the known bound cost_μ(K) ≤ cost_μ({1,…,N}) ≤ D(M,N) (monotonicity in K and [S5, Theorem 2]). It only
shows that the method gives the right form. With |K| in place of N, (ii) would give Corollary 3(iii) with ε = ½, and hence N134.

## 2. Claim ledger
| Claim | Tag |
|---|---|
| Lemma 3.1 (first variation as a differential), Lemma 3.2 (Danskin) | [proved] §3 |
| Theorem 1, Proposition 2, Corollary 3, Proposition 4, Corollary 5 | [proved] §3 |
| V(μ) ≤ Λ(μ(𝕋),|K|) for maximizers; U(μ) ≤ C(1+(|K|/μ(𝕋))^{1/2}) for maximizers | [open]; numerical evidence §5 |
| For K = {k} the maximal cost² is 1+4M² (value of the k-periodic measure) | [numerical] §5 |

## 3. Proofs

**Lemma 3.1.** Let N = max K. There is a real-analytic function Φ on ℝ×ℂ^N such that e^{2μ(𝕋)}cost_μ(K)² = Φ(μ(𝕋), μ̂(1), …, μ̂(N)) for every finite
positive measure μ, and the coefficients of v_{μ,K} are real-analytic functions of (μ̂(1), …, μ̂(N)). For every finite positive μ and every
finite real measure ν the derivative of Φ at (μ(𝕋), μ̂(1), …, μ̂(N)) in the direction (ν(𝕋), ν̂(1), …, ν̂(N)) is 2e^{2μ(𝕋)}∫|v_{μ,K}|²dν.

*Proof.* Let C_k = Σ_{i≤k}conj(δ̂_μ(k−i))z^i and B_{jk} = ⟨C_k,C_j⟩. The numbers δ̂_μ(j), j ≤ N, are polynomials in μ̂(1), …, μ̂(N), and δ̂_μ(0) = 1. By [S5,
Proposition 3(a)], cost_μ(K)² = det B[K]/det B[K−1], and det B[J] ≥ 1 for every finite J. The proof of the last inequality uses only that C_k is a
polynomial of degree k with leading coefficient conj(δ̂(0)) = 1. So it holds if μ̂(1), …, μ̂(N) are replaced by arbitrary complex numbers in the
definition of δ, and Φ(M,c) = e^{2M}det B[K]/det B[K−1] is real-analytic on ℝ×ℂ^N. The minimizer is v = Σ_{j∈{0}∪K}q_jC_j, where q solves the linear system
Σ_jq_j⟨C_j,C_i⟩ = 1_{i=0}, i ∈ {0}∪K; its determinant is det B[{0}∪K] = det B[K−1] ≥ 1 (proof of [S5, Proposition 3(a)]). So the coefficients of v are
real-analytic functions of the parameters. For the derivative let first ν ≥ 0. By [S5, Proposition 3(c)], which applies because μ+εν ≥ 0
for ε ≥ 0, the right derivative of log cost_{μ+εν}(K)² at ε = 0 is 2(∫|v|²dν/‖v‖² − ν(𝕋)). As cost_μ(K)² = ‖v‖², the right derivative of
e^{2(μ(𝕋)+εν(𝕋))}cost_{μ+εν}(K)² at ε = 0 is e^{2μ(𝕋)}‖v‖²(2ν(𝕋) + 2∫|v|²dν/‖v‖² − 2ν(𝕋)) = 2e^{2μ(𝕋)}∫|v|²dν. Since Φ is differentiable, this is its derivative in
the direction (ν(𝕋), ν̂(1), …, ν̂(N)). (The value depends only on this direction, because |v|² is a trigonometric polynomial of degree ≤ N.) A real
measure is a difference of two positive ones, and the differential is linear. ∎

**Lemma 3.2 (Danskin's envelope theorem).** Let X be a compact metrizable space, f : X×[0,∞) → ℝ continuous, and suppose that ∂_sf(x,s) exists
for all x ∈ X, s ≥ 0 (one-sided at s = 0) and is continuous on X×[0,∞). Let h(s) = max_Xf(·,s) and X_s = {x : f(x,s) = h(s)}. Then h is locally Lipschitz, and
h′(s+) = max{∂_sf(x,s) : x ∈ X_s} for s ≥ 0, h′(s−) = min{∂_sf(x,s) : x ∈ X_s} for s > 0.

*Proof.* On X×[0,S] the continuous function |∂_sf| is at most some L; so |f(x,s)−f(x,s′)| ≤ L|s−s′| for all x, and h has the same property. Let s ≥ 0.
For x ∈ X_s and η > 0, h(s+η) − h(s) ≥ f(x,s+η) − f(x,s) = η∂_sf(x,s) + o(η). So liminf_{η↓0}(h(s+η)−h(s))/η ≥ max{∂_sf(x,s) : x ∈ X_s}; the maximum exists
because X_s is compact. Let η_i ↓ 0 and x_i ∈ X_{s+η_i}. By the mean value theorem h(s+η_i) − h(s) ≤ f(x_i,s+η_i) − f(x_i,s) = η_i∂_sf(x_i,s+θ_iη_i) with
0 ≤ θ_i ≤ 1. A subsequence of (x_i) converges to a point x_0. For every x, f(x_0,s) = lim f(x_i,s+η_i) = lim h(s+η_i) ≥ lim f(x,s+η_i) = f(x,s), so x_0 ∈ X_s, and
∂_sf(x_i,s+θ_iη_i) → ∂_sf(x_0,s). So every sequence η_i ↓ 0 has a subsequence along which the quotients have a limsup at most
max{∂_sf(x,s) : x ∈ X_s}. This proves the formula for h′(s+). For s > 0 the formula for h′(s−) follows from the first one, applied to the function
(x,t) ↦ f(x,s−t), 0 ≤ t ≤ s, at t = 0. ∎

*Proof of Theorem 1.* Let X be the set of probability measures on 𝕋 with the weak-∗ topology; it is compact and metrizable. Let
f(μ̄,M) = Φ(M, Mμ̄̂(1), …, Mμ̄̂(N)), that is, f(μ̄,M) = e^{2M}cost_{Mμ̄}(K)² for M ≥ 0. By Lemma 3.1, f is continuous and
∂_Mf(μ̄,M) = 2e^{2M}∫|v_{Mμ̄,K}|²dμ̄, which is continuous on X×[0,∞), because the coefficients of v_{Mμ̄,K} are continuous functions of M and
μ̄̂(1), …, μ̄̂(N), and |v|² is a trigonometric polynomial of degree ≤ N. Every measure of mass M is Mμ̄ with μ̄ ∈ X (for M = 0, only μ = 0), so
h = m_K in Lemma 3.2, and h is nondecreasing because ∂_Mf ≥ 0. Let M > 0. The set X_M corresponds to 𝓜_K(M) by μ = Mμ̄. If μ ∈ 𝓜_K(M), then
|v_{μ,K}| = V(μ) on supp μ by [S5, Proposition 3(d)], hence ∂_Mf(μ̄,M) = 2e^{2M}∫|v|²dμ̄ = 2e^{2M}V(μ)². This gives (a) for M > 0. For M = 0 we have μ = 0, δ_μ = 1,
v = 1, V = 1, and ∂_Mf(μ̄,0) = 2 for all μ̄. This proves (a).
(b) The function M ↦ m_K′(M+) is a limit of continuous difference quotients, so it is Borel measurable, and so is V_K^+. As m_K is locally
Lipschitz, it is the integral of its derivative, which equals m_K′(M+) for almost every M. This is the first formula. For μ ∈ 𝓜_K(M) we have
cost_μ(K)² = e^{−2M}m_K(M); so U_K^+(M) = e^{2M}V_K^+(M)²/m_K(M), and (log m_K)′(M+) = 2U_K^+(M). Since m_K ≥ 1, log m_K is locally Lipschitz, and
log m_K(M) = 2∫_0^M U_K^+(t)dt. This is the second formula. ∎

*Proof of Proposition 2.* Let k ∈ K and let μ_k be the measure with mass M/k at each k-th root of unity. Then μ̂_k(q) = M if k divides q, and 0
otherwise; so δ_{μ_k}(z) = exp(−2MΣ_{j≥1}z^{kj}) = 1 − 2Mz^k + O(z^{k+1}). By [S5, Proposition 3(a)] with the head {k}, cost_{μ_k}({k})² = B_{kk}/B_{k−1,k−1}
= Σ_{i≤k}|δ̂(i)|²/Σ_{i≤k−1}|δ̂(i)|² = 1 + 4M². As cost does not decrease when the head is enlarged (more conditions), cost_{μ_k}(K)² ≥ 1 + 4M², and the same holds for every
maximizer. So v ≠ 1. If |v| were constant on 𝕋, then v(z)·z^Nconj(v(1/z̄)) = V²z^N for all z; so v would be a monomial cz^j, and v(0) = 1 would give v = 1, a
contradiction. So the nonnegative trigonometric polynomial V² − |v|² of degree ≤ N is not identically 0. By the theorem of Fejér and Riesz it is |h|² with
a polynomial h of degree ≤ N, h ≠ 0; so it has at most N zeros on 𝕋. By [S5, Proposition 3(d)] it vanishes on supp μ. ∎

*Proof of Corollary 3.* (i) By [S5, Section 6] the function d(M) = D(M,n)² satisfies d(0) = 1 and d′ = 2(Λ(M,n)² − d). So
e^{2M}D(M,n)² = 1 + 2∫_0^Me^{2t}Λ(t,n)²dt. Compare with Theorem 1(b). If V(μ) ≤ Λ(μ(𝕋),n) for all maximizers, then V_K^+(t) ≤ Λ(t,n) for all t.
(ii) By Theorem 1(b), with n = |K| and M = μ(𝕋),
cost_μ(K)² ≤ e^{−2M}(1 + 2c_1²e^{2Bn}∫_0^Me^{2(1+A)t}dt) ≤ 1 + c_1²e^{2Bn+2AM} ≤ (1+c_1²)e^{2Bn+2AM}. This is inequality (1.1) of [S5] for all measures. Choose
β = 1/(2(1+A)); then 0 < β ≤ ½ and Aβ < ½ ≤ 1−β, and [S5, Theorem 1] gives the affirmative answer to N134.
(iii) By Theorem 1(b) and the inequality n^{1−ε}M^ε ≤ (1−ε)n + εM,
log cost_μ(K) ≤ ∫_0^M(C − 1 + C(n/t)^{1−ε})dt = (C−1)M + (C/ε)n^{1−ε}M^ε ≤ (2C−1)M + (C/ε)n. This is (1.1) of [S5] with c_0 = 1, B = C/ε and A = 2C−1. With
β = 1/(4C) we have Aβ < ½ ≤ 1−β, and [S5, Theorem 1] applies. ∎

*Proof of Proposition 4.* Let δ = δ_μ, let C_k be as above, and let x = C_0 − Σ_{k∈K}c_kC_k be the component of C_0 orthogonal to span{C_k : k ∈ K}; then v = x/‖x‖²
([S5, Section 5]). Put P = 1 − Σ_{k∈K}c_kz^k and y_q = Σ_jP̂(j)conj(δ̂(j−q)) for q ∈ ℤ, with δ̂(i) = 0 for i < 0. As Ĉ_j(q) = conj(δ̂(j−q)), we have y_q = x̂(q) for q ≥ 0.
From δ = exp(−2Σ_{i≥1}μ̂(i)z^i) we get zδ′ = −2(Σ_{i≥1}iμ̂(i)z^i)δ, that is jδ̂(j) = −2Σ_{i≥1}iμ̂(i)δ̂(j−i) for all j ∈ ℤ. Hence for q ≥ 0
  q x̂(q) = Σ_jjP̂(j)conj(δ̂(j−q)) − Σ_jP̂(j)(j−q)conj(δ̂(j−q))
      = Σ_{j∈K}jP̂(j)Ĉ_j(q) + 2Σ_{i≥1}i conj(μ̂(i))Σ_jP̂(j)conj(δ̂(j−q−i)) = Σ_{j∈K}jP̂(j)Ĉ_j(q) + 2Σ_{i≥1}i conj(μ̂(i))x̂(q+i),
because P̂(0)·0 = 0 and y_{q+i} = x̂(q+i) for q+i ≥ 1. We multiply by conj(x̂(q)) and sum over q ≥ 0; all sums are finite. The first term gives
Σ_{j∈K}jP̂(j)⟨C_j,x⟩ = 0, since x ⊥ C_j for j ∈ K. With (|x|²)^(i) = Σ_qx̂(q+i)conj(x̂(q)) this gives

    Σ_q q|x̂(q)|² = 2Σ_{i≥1} i conj(μ̂(i))(|x|²)^(i).

As μ and |x|² are real, ∫ζ^idμ = conj(μ̂(i)) and (|x|²)^(−i) = conj((|x|²)^(i)), so ∫|D|(|x|²)dμ = Σ_{i∈ℤ}|i|(|x|²)^(i)∫ζ^idμ
= 2ReΣ_{i≥1}i conj(μ̂(i))(|x|²)^(i) = Σ_qq|x̂(q)|². Divide by ‖x‖⁴. ∎
*Meaning.* Let μ_r = P_r∗μ (Poisson kernel), 0 < r < 1. Then μ_r(𝕋) = μ(𝕋) and δ_{μ_r}(z) = δ_μ(rz), and v ↦ v(·/r) maps the constraints for μ_r onto those for μ. So
cost_{μ_r}(K)² = min Σ_qr^{2q}|û(q)|² over all polynomials u with u(0) = 1, (δ_μu)^(k) = 0 (k ∈ K). Its derivative at r = 1 is 2Σq|v̂(q)|², and the first variation
formula of [S5] computes the same derivative as 2∫|D|(|v|²)dμ.

*Proof of Corollary 5.* (i) For a trigonometric polynomial g, (|D|g)(e^{it_0}) = ∫_𝕋(g(e^{it_0}) − g(e^{i(t_0+s)}))/(2sin²(s/2))dm(s), where dm(s) = ds/2π. For g = z^q this
says ∫(1−cos qs)/(1−cos s)dm(s) = |q|, the integral of the Fejér kernel. By Proposition 2, |v|² = V² at every atom ζ_j = e^{it_j}, so
(|D||v|²)(ζ_j) = ∫(V² − |v(ζ_je^{is})|²)/(2sin²(s/2))dm(s); the integrals converge, because V² − |v|² ≥ 0 has a double zero at ζ_j. Multiply by m_j, sum over j and use
Proposition 4. As W_μ ≥ M/2, Σq|v̂(q)|² ≥ (M/2)(V² − ‖v‖²), that is f ≥ (M/2)(U−1).
(ii) Fix an atom ζ_j, let g(s) = |v(ζ_je^{is})|², w(s) = 1/(2sin²(s/2)) and η = 1/U = ‖v‖²/V² ∈ (0,1]. Let I = {|s| < πη} ⊂ [−π,π); its normalized measure is η, so
∫_IV²dm = ∫g dm. On I we have w ≥ w(πη), off I we have w ≤ w(πη). Hence
  ∫_{I^c}gw dm ≤ w(πη)∫_{I^c}g dm = w(πη)∫_I(V² − g)dm ≤ ∫_I(V² − g)w dm,
and therefore ∫(V² − g)w dm ≥ V²∫_{I^c}w dm = (V²/π)cot(πη/2). Summing over the atoms with weights m_j and using Proposition 4,
Σq|v̂(q)|² ≥ (M/π)V²cot(π/(2U)). If U ≥ 2, then π/(2U) ≤ π/4, and cot x ≥ π/(4x) for 0 < x ≤ π/4, because x cot x is decreasing there and equals π/4 at π/4. So
Σq|v̂(q)|² ≥ MV²U/(2π), that is f ≥ MU²/(2π).
*The last bound.* v has degree ≤ N, so f ≤ N, and U−1 ≤ 1 + (2πN/t)^{1/2} at every maximizer of mass t. Insert this in Theorem 1(b):
2∫_0^M(U_K^+(t)−1)dt ≤ 2M + 4(2πNM)^{1/2}. ∎

## 4. How it bears on N134, and what is missing
- Theorem 1 turns the question about cost_μ(K) for all measures into one about max|v| at the maximizing measures. The reduction loses nothing:
  Corollary 3(i) is an equivalence. For N134 itself [S5, Theorem 1] needs the cost bound only for measures lχ_Edm with |E| = β, so
  Corollary 3(ii) and (iii) are sufficient conditions.
- **The smallest missing lemma.** For some constant C, every finite nonempty K and every maximizer μ of cost_μ(K) with mass M > 0,

      max_𝕋|v_{μ,K}|² ≤ C(1 + (|K|/M)^{1/2})‖v_{μ,K}‖².      (U)

  The exponent ½ may be replaced by 1−ε. (U) is a statement about a finite dimensional extremal problem: by Proposition 2, μ is a finite sum of
  point masses, all of them at points where |v| is maximal. For K = {1,…,n} point masses are maximizers [S5, Theorem 2], and
  for them U = Λ(M,n)²/D(M,n)². Numerically this is close to (2n/M)^{1/2} for 1 ≪ M ≪ n (12.70 against 12.65 for M = 5, n = 400), which suggests that the
  exponent ½ in (U) cannot be lowered. A stronger statement than (U) is (V): max_𝕋|v| ≤ Λ(M,|K|) for all maximizers; it gives Conjecture X.
- **What the extra information does so far.** First order optimality enters through |v| = V on supp μ and |v| ≤ V elsewhere. Together with Proposition 4 it
  gives (U) with max K in place of |K|. The missing step is to replace the mean frequency f of v by something of the order of |K|. For K = {k} the
  k-periodic measure has k atoms, v = 1 + 2Mz^k (up to a rotation) and f = 4M²k/(1+4M²), but U ≤ 2. So the bound must use the number and the positions of the
  atoms, not only their total mass.

## 5. Numerics [numerical; no proof uses it] (`code_A/`)
Search for maximizers: ascent in the positions and masses of the atoms (BFGS), with periodic, random and continuation starts, lifts of maximizers for the
heads {k/q : q | k ∈ K} (for a q-periodic measure cost_μ(K) = cost_{μ′}({k/q}), μ′ of the same mass), and insertion of new atoms at the maximum of |v|
(`maxi.py`). A search of this kind finds local maxima; it proves nothing about global ones.
- *Theorem 1* (`envelope_check.py`): for K = {2,3}, {2,3,5}, {1,4,6} and M = 1 central differences of m_K agree with 2e^{2M}V² to 0.1 % (this is the size of the
  discretization error), and log m_K(1) agrees with 2∫_0^1U_K^+dt computed with 20 steps to 0.005.
- *Survey* (`survey.py`): 24 heads (10 chosen, 14 random with |K| ≤ 5 and max K ≤ 32) and M = ½, 1, 2, 4, that is 96 cases. At every maximizer found
  max|v| ≤ Λ(M,|K|), with equality exactly for the heads q·{1,…,n}; U ≤ 1.09(1+(|K|/M)^{1/2}); cost ≤ D(M,|K|); the number of atoms is at most max K. When
  |v| also reached its maximum outside the support, the search was repeated with more starts; in the final results this does not happen.
- For the heads {1}, {6}, {23}, {24} the maximum found is cost² = 1+4M², the value of the k-periodic measure (survey).
- *The measure of [S5b, Section 5, item 3]* with max|v| > Λ is not a maximizer: its cost is 13.29, the maximum for this head and mass is 16.24
  (`counterexample_check.py`). There |v| at the atoms is between 0.19 and 0.98 times max|v|.
- *A warning.* Weaker searches (few starts, no continuation) stopped at critical points with larger U: for K = {1,26,28,29}, M = 4 with U = 3.37, while a better
  search found a measure of larger cost with U = 2.20. A first survey (weaker search, 200 cases) had |v| maximal also outside the support in 17 cases; for the six
  of them with the largest U/(1+(|K|/M)^{1/2}) a better search found a larger cost and a smaller U. (In general a larger cost does not imply a smaller U: for K = {1,4,6}, M = 1, a worse critical point has
  U = 1.86, the maximizer 2.12.)

## 6. Failed routes
- *Fejér smoothing for one head position.* From k δ̂(k) = −2Σ_{q=1}^kqμ̂(q)δ̂(k−q) one gets |δ̂(k)| ≤ 2∫|F_k∗δ_{<k}|dμ with the Fejér kernel F_k and δ_{<k} = Σ_{i<k}δ̂(i)z^i. So
  Conjecture X for K = {k}, which says |δ̂(k)|² ≤ 4M²‖δ_{<k}‖², would follow from ∫|δ_{<k}|²(F_k∗μ)dm ≤ M‖δ_{<k}‖². This fails: a hill climb found the ratio 1.22 (k = 10,
  M = 16.7). No violation of |δ̂(k)|² ≤ 4M²‖δ_{<k}‖² itself was found (20 000 random cases and hill climbs).
- *Measures with bounded density.* [S5, Theorem 1] needs only μ = lχ_Edm with |E| = β. For the maximizer in this class, E is a superlevel set of |v|², and
  the analogue of Theorem 1(b) has the integrand ∫_E|v|²dm/‖v‖² instead of U. To beat the trivial bound one needs that a superlevel set of measure β never
  carries almost all of ‖v‖². This follows from a bound for U, and I found no independent proof.
- *Other one-parameter families* like Poisson smoothing would need a transformation of the measure that acts on the monomials z^k diagonally; the only
  such families are rotations and dilations. Rotations give Σ_jm_j∂_t|v(e^{it_j})|² = 0, which is trivial at maximizers.

## 7. Literature and credit
- The question of this report (use the maximizers only) and the formula for the derivative of the maximum come from the coordinator's notes on
  N134. Lemma 3.2 is Danskin's theorem (J. M. Danskin, The theory of max-min, with applications, SIAM J. Appl. Math. 14 (1966), no. 4, 641–664); for arbitrary choice sets see P. Milgrom and I. Segal, Econometrica 70
  (2002), 583–601. The statement was compared with an expository note of D. Oyama; the originals were not opened.
- Proposition 4 is an identity of virial (Pohozaev) type. I found no earlier statement for the prediction problem with missing observations.
- Searches (22 December 2026, three web searches): extremal prediction error with missing observations and extremal spectral measures; distance
  from sparse polynomials to model spaces; envelope theorems. Nothing found contains Theorem 1 for this problem or Proposition 4. *Verdict:* Theorem 1 is an
  application of a known theorem to a new extremal problem; Proposition 4 and Corollary 5 are new as far as I can tell, and elementary.

## 8. Points an auditor should attack
1. Lemma 3.1: that det B[J] ≥ 1 holds for arbitrary complex parameters, and that the one-sided derivative from [S5] is the directional derivative of Φ also when ν is
   not positive (linearity).
2. Theorem 1: that the choice set is independent of M (μ = Mμ̄), the case M = 0, and that ∂_Mf at a maximizer equals 2e^{2M}V² (this uses [S5, Prop 3(d)]).
3. Proposition 2: monotonicity of the cost in K, and that |v| is not constant.
4. Proposition 4: the index bookkeeping for negative q (y_q ≠ x̂(q) there), and that only q+i ≥ 1 occurs.
5. Corollary 5(ii): the bathtub inequality with a weight that is not integrable at 0.
6. Corollary 3(iii): the constants for [S5, Theorem 1].

## 9. Proposed sheet text (LaTeX)
```latex
% (9) is the item proposed in semi-one-sided-5
\item[(10)] \emph{Reduction to maximizing measures} (seventh pass). In the notation of (9), for a finite nonempty $K$ let $m_K(M)$ be the maximum of
$e^{2M}\mathrm{cost}_\mu(K)^2$ over measures of mass $M$. It is attained, and every maximizer is a sum of at most $\max K$ point masses, placed where $|v|$ is
maximal ($v$ the minimizer in the definition of the cost). Moreover
\[
\max_{\mu(\mathbb T)=M}\mathrm{cost}_\mu(K)^2=\exp\Bigl(2\int_0^M\bigl(U_K(t)-1\bigr)\,dt\Bigr),\qquad U_K(t)=\max\frac{\max_{\mathbb T}|v|^2}{\|v\|^2},
\]
where the last maximum is over the maximizers of mass $t$. So the problem has a positive answer if $\max|v|^2\le C(1+(|K|/M)^{1/2})\|v\|^2$ for all maximizers
of mass $M$ (the exponent $\frac12$ can be replaced by any number less than $1$), and the conjecture in (9) holds if $\max|v|\le L_{|K|}(-2M)$ for them.
For every measure, $\int|D|(|v|^2)\,d\mu=\sum_qq|\hat v(q)|^2$, where $|D|$ multiplies the $q$-th Fourier coefficient by $|q|$. At maximizers this
gives $\max|v|^2\le C(1+(\max K/M)^{1/2})\|v\|^2$, which is not enough. Numerically both bounds hold in all cases that were examined.
```
