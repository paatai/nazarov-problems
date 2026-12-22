Curated by Paata Ivanisvili

# Blind reconstruction A — target `semi-one-sided-5` (N134)

**Level 1.** Of the target folder only `blind_statements_A.md` (md5 ef7e3e96bc3b4ab90dd934cbff05c9d7) was opened. Start 22 December 2026, 09:35 PT. The proofs of Sections 2–6 were found and written down before any other file on N134 was opened (first version 09:37 PT). Section 7 (found at 09:43 PT) and Section 8 were written later.

## 0. Verdicts

| Statement | Verdict | Remarks |
|---|---|---|
| Theorem 1 | **VALID** | complete proof, Section 2 |
| Corollary 1.1 (conditional on Conjecture X) | **VALID** | complete proof, Section 3; D(M,n) ≤ 4^n e^{2M/3} |
| Theorem 2 | **VALID** | complete proof, Section 4 |
| Proposition 3 (a)–(d) | **VALID** | complete proof, Section 5; in (c) the derivative exists on both sides |
| Proposition 4 (conditional) | **VALID** as an implication | complete proof, Section 6; **its hypothesis is false** already for K = {3} (Section 7, exact counterexample), so it cannot lead to Conjecture X; a correct variant, for maximizers only, is in Section 8.2 |

No correction of a statement is needed, except that the hypothesis of Proposition 4 cannot hold (Section 7). Conjecture X is neither proved nor refuted here. Imported: only the implication "(L*_ν) ⟹ Problem Q" that the statements file gives as known.

## 1. Preliminaries

M = μ(𝕋). Let H_μ(z) = ∫(ζ+z)/(ζ−z)dμ(ζ) = M+2Σ_{q≥1}μ̂(q)z^q; its real part is the Poisson integral of μ, so it is ≥ 0. Hence
 δ_μ = e^{M}e^{−H_μ}, |δ_μ| ≤ e^{M} in 𝔻, δ_μ(0) = 1, and 1/δ_μ = exp(2Σ_{q≥1}μ̂(q)z^q) is analytic in 𝔻. (1.1)
If μ = l·χ_E dm, then |δ_μ| = e^{l|E|−lχ_E} almost everywhere on 𝕋. (1.2)

*Matrix form.* Let T be the lower triangular matrix T_{ji} = δ̂(j−i) (j ≥ i ≥ 0; 0 for j < i). For v ∈ H², (δv)^(k) = Σ_{i≤k}T_{ki}v̂(i). T has the diagonal 1. For a finite K ⊂ {1,2,…} the constraints on v involve only v̂(i), i ≤ m := max K. The minimizer v = v_{μ,K} exists and is unique (the point of smallest norm of a closed affine subspace, which is not empty, because T restricted to {0,…,m} is invertible), and

**(1.3)** *v is a polynomial of degree at most max K* (replace v by v_{≤m}: the constraints stay valid and the norm does not increase). In particular ∫|v|²dν is defined for every finite measure ν. For K = ∅, v = 1 and cost = 1. Always cost ≥ |v(0)| = 1.

*Dependence on μ.* For given K the numbers δ̂(j), j ≤ m, are polynomials in μ̂(1),…,μ̂(m), and v and cost depend only on δ̂(1),…,δ̂(m).

## 2. Theorem 1

If ρ = 1, then |ĥ(N)| ≤ ‖h‖ ≤ 1 ≤ √2c_0e^{Bn}. Let ρ < 1. Decrease F to a measurable set of measure exactly 1−β, and let E = 𝕋∖F, |E| = β. Put l = log(1/ρ) > 0, μ = l·χ_E dm, δ = δ_μ, M = lβ. Let K' = {k : 0 ≤ k < N, ĥ(k) ≠ 0} and K = {N−k : k ∈ K'} ⊂ {1,2,…}, |K| ≤ n. Let v = v_{μ,K}. The function hδv is in H¹ (h, v ∈ H², δ bounded), and
 (hδv)^(N) = Σ_{k=0}^{N}ĥ(k)(δv)^(N−k) = ĥ(N)·(δv)(0) = ĥ(N), (2.1)
because for k < N either ĥ(k) = 0 or N−k ∈ K and (δv)^(N−k) = 0. By (1.2)
 |ĥ(N)| ≤ ∫|h||δ||v|dm ≤ ‖v‖(∫|h|²|δ|²dm)^{1/2} ≤ cost_μ(K)·(e^{2lβ}ρ²+e^{−2l(1−β)})^{1/2} = cost_μ(K)·√2·ρ^{1−β},
since e^{−l} = ρ. By hypothesis cost_μ(K) ≤ c_0e^{B|K|+Alβ} ≤ c_0e^{Bn}ρ^{−Aβ}. This is the claim.

*Problem Q.* Let ν = 1−β ∈ [½,1), C = √2c_0e^B ≥ 1, ϑ = 1−β−Aβ > 0. As n ≥ 1 and √2c_0 ≥ 1, √2c_0e^{Bn} ≤ C^n. So (L*_ν) holds with C and ϑ, and the given fact applies with (1−ν)ϑ = β(1−β−Aβ). ∎

## 3. Corollary 1.1

The numbers E_q(M) are ≥ 0, since the power series of 2Mz/(1−z) has coefficients ≥ 0. For 0 < r < 1
 D(M,n) ≤ Σ_{q≤n}E_q(M) ≤ r^{−n}Σ_{q≥0}E_q(M)r^q = r^{−n}exp(2Mr/(1−r)). (3.1)
With r = ¼: D(M,n) ≤ 4^ne^{2M/3}. So Conjecture X gives the hypothesis of Theorem 1 with β = ½, A = 2/3, B = log 4, c_0 = 1; Aβ = 1/3 < ½. The conclusion is |ĥ(N)| ≤ √2·4^nρ^{1/2−1/3} ≤ (4√2)^nρ^{1/6}, and C_Q > 4log(4√2)/(½·⅙) = 48log(4√2). ∎
(In general (3.1) gives B = log(1/r), A = 2r/(1−r), and every r with 2rβ/(1−r) < 1−β can be used.)

## 4. Theorem 2

By (1.1), 1/δ_μ = exp(2Σμ̂(q)z^q) with |μ̂(q)| ≤ M. The coefficients of exp(Σa_qz^q) are polynomials in the a_q with coefficients ≥ 0; so |(1/δ_μ)^(q)| is at most the coefficient of exp(2MΣ_{q≥1}z^q) = exp(2Mz/(1−z)), that is E_q(M).
*K = {1,…,n}.* If v(0) = 1 and (δv)^(k) = 0 for 1 ≤ k ≤ n, then δv = 1+O(z^{n+1}), so v = 1/δ+O(z^{n+1}), v_{≤n} = (1/δ)_{≤n}. Conversely the polynomial (1/δ)_{≤n} satisfies the constraints. So it is the minimizer, and cost² = Σ_{q≤n}|(1/δ)^(q)|² ≤ D(M,n)².
*Point mass.* If μ = Mδ_a, then μ̂(q) = Mā^q, 1/δ_μ(z) = exp(2Māz/(1−āz)) and (1/δ_μ)^(q) = E_q(M)ā^q: equality everywhere. ∎

## 5. Proposition 3

**(a)** Let T_J be the matrix of the rows of T with index in J (finitely many columns are not zero). B[J] = T_JT_J^*. By the Cauchy–Binet formula det B[J] = Σ_I|det T_{J,I}|² over all sets I of |J| columns. The term I = J is 1, because T_{J,J} is lower triangular with diagonal 1. So det B[J] ≥ 1; the rows of T_J are linearly independent, so B[J] is positive definite.
Write v = 1+w, w ∈ zH². The constraints are T'_Kw = −a, where a = (δ̂(k))_{k∈K} and T'_K is T_K without the column 0. Since i ↦ i−1 maps T'_K to T_{K−1}, T'_KT'^*_K = B[K−1], and B[K] = B[K−1]+aa^* (as matrices with rows and columns numbered by K). The smallest ‖w‖² under T'_Kw = −a is a^*B[K−1]^{−1}a. So
 cost_μ(K)² = 1+a^*B[K−1]^{−1}a = det(B[K−1]+aa^*)/det B[K−1] = det B[K]/det B[K−1]. ∎

**(b)** By (a) the sum over 0 ≤ i ≤ I telescopes: Σ_{i≤I}log cost_μ(K+i)² = log det B[K+I]−log det B[K−1] ≤ log det B[K+I]. By Hadamard's inequality det B[K+I] ≤ Π_{k∈K}B_{k+I,k+I}, and B_{jj} = Σ_{i≤j}|δ̂(i)|² ≤ ‖δ‖² ≤ e^{2M} by (1.1). So the partial sums are at most 2M|K|, and all terms are ≥ 0. ∎

**(c)** For real ε let δ_ε be the formal power series exp(−2Σ_{q≥1}(μ̂(q)+εν̂(q))z^q). Its coefficients are polynomials in ε. For all real ε let F(ε) be the minimum of ‖u‖² over polynomials u of degree ≤ m = max K with u(0) = 1 and (δ_εu)^(k) = 0, k ∈ K. For 0 ≤ ε ≤ ε_0 this is cost_{μ+εν}(K)² by (1.3). The formula in (a) used only that T is lower triangular with diagonal 1; so F(ε) is a quotient of two polynomials in ε (and ε̄ = ε), and the denominator is ≥ 1. So F is real analytic on ℝ.
Let v = v_{μ,K}, G = Σ_{q≥1}ν̂(q)z^q, and u_ε = (v·e^{2εG})_{≤m}. As δ_εe^{2εG} = δ_0, the coefficients of δ_εu_ε and of δ_0v agree up to the index m; so u_ε is admissible for ε, and
 F(ε) ≤ ‖u_ε‖² = ‖v‖²+4εRe⟨(vG)_{≤m},v⟩+O(ε²) = ‖v‖²+4εRe Σ_{q=1}^mν̂(q)r_q+O(ε²), r_q = ⟨z^qv,v⟩ = Σ_jv̂(j)conj(v̂(j+q)).
Equality holds for ε = 0, and the inequality holds for both signs of ε. So F'(0) = 4Re Σν̂(q)r_q. On the other hand, since ν is real (ν̂(−q) = conj ν̂(q)),
 ∫|v|²dν = Σ_{j,k}v̂(j)conj(v̂(k))ν̂(k−j) = ν(𝕋)‖v‖²+2Re Σ_{q≥1}ν̂(q)r_q.
So F'(0) = 2(∫|v|²dν−ν(𝕋)‖v‖²), and division by F(0) = ‖v‖² gives the claim. For the second statement take ν = μ̄ at the measure Mμ̄. ∎
(F is differentiable, not only from the right; positivity of μ+εν is only needed to interpret F(ε) as a cost.)

**(d)** The set of positive measures of mass M is weak-* compact, and cost_μ(K) is a continuous function of μ̂(1),…,μ̂(m) (Section 1 and (a)); so the supremum is attained. Let μ be a maximizer, v = v_{μ,K}, and let ζ_0 be a point where |v| is maximal. For ν = Mδ_{ζ_0}−μ the measures μ+εν = (1−ε)μ+εMδ_{ζ_0}, 0 ≤ ε ≤ 1, are positive and have mass M. So the right derivative in (c) is ≤ 0; as ν(𝕋) = 0, M max|v|² ≤ ∫|v|²dμ. Hence |v| = max|v| μ-almost everywhere, and on supp μ by continuity. ∎

## 6. Proposition 4

*Ψ_n is well defined for n ≥ 1:* y_n(t) = Σ_{q≤n}E_q(t)² is continuous and strictly increasing from 1 to ∞ on [0,∞), since E_q is a polynomial with coefficients ≥ 0, E_0 = 1, E_1 = 2t.
*The differential equation.* By Theorem 2 and (c) for the point mass at 1 and K = {1,…,n}: v = Σ_{q≤n}E_q(t)z^q, ‖v‖² = y_n(t), and
 y_n'(t) = 2(|v(1)|²−y_n(t)) = 2(Ψ_n(y_n(t))−y_n(t)). (6.1)
Let g(x) = 2(Ψ_n(x)−x). As y_n'(t) > 0 for t > 0, g > 0 on (1,∞); g(1) = 0.
*Comparison.* Let μ ≠ 0, M_0 = μ(𝕋), μ̄ = μ/M_0, K finite and not empty, n = |K|, c(M) = cost_{Mμ̄}(K)². By (c) and the hypothesis c' = 2(∫|v|²dμ̄−c) ≤ g(c), and c(0) = 1 (for M = 0, v = 1). Since g is not Lipschitz at 1 (the equation y' = g(y), y(0) = 1 has also the solution y = 1), we argue as follows. If c(M_0) = 1, nothing is to be shown. Otherwise let M_1 be the largest zero of c−1 in [0,M_0]. On (M_1,M_0] c > 1, and τ(M) = y_n^{−1}(c(M)) is differentiable with
 τ' = c'/y_n'(τ) = c'/g(c) ≤ 1, τ(M_1+) = 0.
So τ(M_0) ≤ M_0−M_1 ≤ M_0 and c(M_0) = y_n(τ(M_0)) ≤ y_n(M_0) = D(M_0,n)². For K = ∅ or μ = 0 the cost is 1. This is Conjecture X.
*Equality.* For μ̄ = δ_a and K = {1,…,n}, v = Σ_{q≤n}E_q(M)ā^qz^q by Theorem 2; so ∫|v|²dμ̄ = |v(a)|² = (Σ_{q≤n}E_q(M))² = Ψ_n(Σ_{q≤n}E_q(M)²) = Ψ_n(‖v‖²). ∎

## 7. The hypothesis of Proposition 4 is false

**Proposition 7.** *The inequality ∫|v|²dμ̄ ≤ Ψ_{|K|}(‖v‖²) does not hold for all μ̄, M, K. It fails for K = {3}, M = 35 and μ̄ = (81/140)δ_1+(59/140)δ_{−1}.*
*Proof* (exact rational arithmetic, `code_blind_A/counterexample_S.py`). μ̂(q) = Ma for odd q and M for even q, a = 11/70. So δ_μ = 1−11z−(19/2)z²+(3223/6)z³+…. The only constraint is δ̂(3)+δ̂(2)v_1+δ̂(1)v_2+v_3 = 0, so the minimizer is v = 1−(δ̂(3)/S)(conj δ̂(2) z+conj δ̂(1) z²+z³), S = 1+11²+(19/2)² = 849/4. Then ‖v‖² = 1+δ̂(3)²/S = 10395370/7641 ≈ 1360.47, and ∫|v|²dμ̄ = (81/140)v(1)²+(59/140)v(−1)² = 338179087703/227052315 ≈ 1489.43. Since E_0(t)²+E_1(t)² = 1+4t² and (E_0(t)+E_1(t))² = (1+2t)², Ψ_1(x) = (1+√(x−1))², so Ψ_1(‖v‖²) = (1+|δ̂(3)|/√S)² ≈ 1434.21 < 1489.43. (The comparison is checked exactly: with I = ∫|v|²dμ̄ and u² = ‖v‖²−1, I−1−u² > 0 and (I−1−u²)² > 4u².) ∎

So Proposition 4 is correct as an implication, but its hypothesis is false, and it does not lead to Conjecture X. *Conjecture X itself is not refuted by this example:* here cost_μ({3})² ≈ 1360.5, while D(35,1)² = 1+4·35² = 4901.
*Mechanism.* The minimizer v has comparable coefficients in several degrees, so |v| can exceed 1+‖v−1‖ at an atom; a mass > ½ at that atom is enough when ‖v−1‖ is large. In random tests with M ≤ 8 no violation was found (|K| = 1).

## 8. Checks, a corrected variant, remarks on Conjecture X

### 8.1 Numerical checks (`code_blind_A/`)
* `check_statements.py` (300 random cases, M ∈ [0.05, 2.5], at most 5 atoms): (a) cost² = det B[K]/det B[K−1] to 4·10⁻⁸; (b) Σ_{i<40}log cost(K+i)² ≤ 2M|K| in all cases (largest quotient 0.975); (c) the derivative formula against central differences, 6·10⁻⁷; Theorem 2, 10⁻¹³; y_n' = 2(Ψ_n(y_n)−y_n), 10⁻¹⁰.
* `counterexample_S.py`: Section 7 in exact rational arithmetic.
* `smin_highprec.py` (60 digits): even the weaker inequality "|v(ζ)|² ≤ Ψ_n(‖v‖²) for at least one atom ζ of μ" is false. For K = {2,3}, M = 403.4 and equal masses at 1 and e^{1.031πi}, |v|²/Ψ_2(‖v‖²) = 1.00548 at both atoms (cost² ≈ 2.81·10⁸, D² ≈ 1.06·10¹¹).
* `search_X.py`: maximization of (cost_μ(K)²−1)/(D(M,|K|)²−1) over measures with at most 4 atoms for 15 sets K (|K| ≤ 3, max K ≤ 6), masses between 0.0025 and 3000: no value above 1; the value 1 occurs for K = {2}, {3}, {2,4}, {3,6} (the equality case 8.3(b)(iv)).
* `search_one_frequency.py` (K = {k}, k ∈ {2,3,4,5,6,8}, M ∈ {1,3,10,30,100}, measures with k atoms, which is enough by 8.3(c); exact gradients, 150 random starts): the largest value of |δ̂(k)|²/(4M²S_k) (S_k = Σ_{j<k}|δ̂(j)|²; Conjecture X says ≤ 1) is 1, at equal masses at the k-th roots of unity, found for M ≤ 3 for all these k. For larger M the search finds only other local maxima (all < 0.64), although the equality case exists for every M.
* `search_X_gradient.py` (13 sets K with 2 ≤ |K| ≤ 4 and max K ≤ 7, none of the form j·{1,…,n}; M from 0.5 to 100; measures with max K atoms; exact gradients, 40 random starts): cost_μ(K)² ≤ 0.64·D(M,|K|)² in all cases, so no violation of Conjecture X.
* `maximizers.py`: numerical maximizers of cost_μ(K) for 16 sets K and M ∈ {0.3, 1, 3, 10, 30}: Conjecture X holds for all of them. For M ≥ 10 the optimizer often finds only a local maximum (for K = {2} it misses the equality case), so this says little about large M. At these points max|v|² ≤ Ψ_n(‖v‖²) up to rounding (largest quotient 1.0004, in an equality case), so the hypothesis of Proposition 8 below is at least not contradicted.
* `point_masses.py` (50 digits): for point masses, all K with |K| ≤ 3 and max K ≤ 9, and 13 values of M ≤ 300, Conjecture X and the inequality |v(1)|² ≤ Ψ_{|K|}(‖v‖²) hold; equality in the latter only for K = {1,…,n}, apart from K = {2}, M = 1, where δ̂(2) = 0 and v = 1. If this inequality holds for all point masses and all K, then Conjecture X holds for all point masses (the comparison in Section 6 stays on the ray t ↦ tμ̄).

### 8.2 A correct variant of Proposition 4: only maximizers
**Proposition 8.** *Let K ≠ ∅ be finite, n = |K|. Suppose that for every M > 0 some maximizer μ of cost_μ(K) among the positive measures of mass M satisfies max_𝕋|v|² ≤ Ψ_n(‖v‖²), v = v_{μ,K}. Then cost_μ(K) ≤ D(μ(𝕋),n) for every μ.* (By Proposition 3(d), ∫|v|²dμ̄ = max|v|² for a maximizer; so this is the inequality of Proposition 4, required only for maximizers.)

*Proof.* Let c*(M) = max{cost_μ(K)² : μ(𝕋) = M}, c*(0) = 1. *(i)* c*(M) ≥ 1+4M² for M > 0: let k ∈ K and let μ have the mass M/k at each k-th root of unity. Then μ̂(q) = M if k | q and μ̂(q) = 0 otherwise, so δ = exp(−2Mz^k/(1−z^k)), δ̂(j) = 0 for 0 < j < k, δ̂(k) = −2M, and cost_μ(K)² ≥ cost_μ({k})² = 1+4M². *(ii)* c* is continuous: with m = max K, cost_{Mμ̄}(K)² is a continuous function of (Mμ̄̂(1),…,Mμ̄̂(m)) by Section 1 and (a), and the vectors (μ̄̂(1),…,μ̄̂(m)) of probability measures form a compact set. *(iii)* Let 0 ≤ M < M' and let μ' = M'μ̄' be the maximizer of mass M' from the hypothesis. By (c) along the ray t ↦ tμ̄',
 c*(M')−c*(M) ≤ cost_{M'μ̄'}(K)²−cost_{Mμ̄'}(K)² = ∫_M^{M'}2(∫|v_t|²dμ̄'−‖v_t‖²)dt, v_t = v_{tμ̄',K}.
The integrand is continuous in t, and at t = M' it equals 2(max|v|²−c*(M')) ≤ g(c*(M')), g(x) = 2(Ψ_n(x)−x). Hence the upper left Dini derivative of c* satisfies D⁻c*(M') ≤ g(c*(M')) for every M' > 0. *(iv)* Let τ = y_n^{−1}∘c*; τ is continuous, τ(0) = 0, and τ > 0 on (0,∞) by (i). By (6.1) y_n^{−1} has the derivative 1/g(c*(M')) > 0 at c*(M') > 1, so D⁻τ(M') ≤ 1 for M' > 0. This implies τ(M) ≤ M: otherwise h(x) = τ(x)−(1+ε)x satisfies h(M) > h(0) for some ε > 0; let h(0) < s < h(M) and let x_1 > 0 be the smallest x with h(x) ≥ s; then D⁻h(x_1) ≥ 0, but D⁻h(x_1) ≤ −ε. So c*(M) = y_n(τ(M)) ≤ y_n(M) = D(M,n)². ∎

We do not know whether the hypothesis of Proposition 8 holds.

### 8.3 Conjecture X as a problem on bounded functions without zeros
**(a)** *Let M > 0. The functions δ_μ with μ(𝕋) = M are exactly the zero-free analytic functions δ in 𝔻 with δ(0) = 1 and |δ| ≤ e^M.* One inclusion is (1.1). Conversely, let log δ be the branch with log δ(0) = 0 and H = M−log δ. Then Re H = M−log|δ| ≥ 0 and H(0) = M, so by Herglotz H = H_μ with μ(𝕋) = M, and δ = e^{M−H} = δ_μ. ∎
The constraints (δv)^(k) = 0 do not change if δ is multiplied by a constant. So Conjecture X says: *if u is analytic and has no zeros in 𝔻, |u| ≤ 1, u(0) = e^{−M}, M > 0, then min{‖v‖ : v ∈ H², v(0) = 1, (uv)^(k) = 0 for k ∈ K} ≤ D(M,|K|).* For K = {k} the constraint is Σ_{j≤k}û(k−j)v̂(j) = 0, so cost² = 1+|û(k)|²/Σ_{j<k}|û(j)|², and Conjecture X reads
 |û(k)|² ≤ 4(log 1/u(0))² Σ_{j<k}|û(j)|². (8.1)
For k = 1 this is the classical sharp inequality |u'(0)| ≤ 2u(0)log(1/u(0)); for larger k it is a coefficient problem of the type of the Krzyż problem (the maximum of |û(k)| over all zero-free u with |u| ≤ 1 is conjecturally 2/e).

**(b)** *Cases in which Conjecture X holds.*
 (i) K = {1,…,n}, all μ: Theorem 2.
 (ii) *K = {2}, all μ.* Let p = H_μ/M = 1+p_1z+p_2z²+…, Re p > 0. As (p−1)/(p+1) = zs with |s| ≤ 1 in 𝔻, p = (1+zs)/(1−zs) = 1+2zs+2z²s²+…, so p_1 = 2s(0), p_2−p_1²/2 = 2s'(0), and |p_2−p_1²/2| ≤ 2(1−|s(0)|²) = 2−|p_1|²/2 by the Schwarz–Pick lemma. As δ = exp(−M(p−1)), δ̂(1) = −Mp_1 and δ̂(2) = −M(p_2−Mp_1²/2). With x = |p_1|² ≤ 4,
 |p_2−Mp_1²/2| ≤ 2−x/2+|M−1|x/2.
 For M ≤ 2 the right side is ≤ 2. For M > 2 it is 2+(M−2)x/2, and its square is 4+2(M−2)x+(M−2)²x²/4 ≤ 4+M(M−2)x ≤ 4+4M²x, because x²/4 ≤ x. In both cases |δ̂(2)|² ≤ 4M²(1+M²x) = 4M²(1+|δ̂(1)|²), that is (8.1) for k = 2. ∎
 (iii) *K = {k}, point masses.* By rotation let μ = Mδ_1, x = 2M. Since Σ_jL_j(x)z^j = (1−z)^{−1}exp(−xz/(1−z)) for the Laguerre polynomials, δ̂(j) = L_j(x)−L_{j−1}(x) (L_{−1} = 0), and comparison of generating functions gives L_n(x+s) = Σ_{j≤n}δ̂(j)L_{n−j}(s). As the L_j are orthonormal for e^{−s}ds on (0,∞),
 A_n(x) := Σ_{j≤n}|δ̂(j)|² = ∫_0^∞e^{−s}L_n(x+s)²ds = e^x∫_x^∞e^{−t}L_n(t)²dt, so A_n' = A_n−L_n(x)².
 *Claim: A_n' ≥ 0 for x ≥ 0.* For n = 0, A_0 = 1. Let n ≥ 1 and y = L_n, so xy''+(1−x)y'+ny = 0 and (xy'²+ny²)' = (2x−1)y'². Integrating e^{−t}·ny² = e^{−t}(ty'²+ny²)−e^{−t}ty'² by parts,
 nA_n'(x) = xy'(x)²+e^x∫_x^∞(t−1)e^{−t}y'(t)²dt. (8.2)
 As A_n(0) = 1 = L_n(0)², (8.2) at x = 0 gives ∫_0^∞(t−1)e^{−t}y'²dt = 0; so for 0 ≤ x < 1 the last term is e^x∫_0^x(1−t)e^{−t}y'²dt ≥ 0, and for x ≥ 1 it is ≥ 0. This proves the claim. With n = k−1 it says |δ_{<k}(1)|² = L_{k−1}(x)² ≤ S_k := Σ_{j<k}|δ̂(j)|² (δ_{<k} = Σ_{j<k}δ̂(j)z^j). The minimizer for K = {k} is v = 1−(δ̂(k)/S_k)z^k·conj(δ_{<k}) on 𝕋, so |v(1)| ≤ 1+|δ̂(k)|/√S_k = 1+(‖v‖²−1)^{1/2} and |v(1)|² ≤ Ψ_1(‖v‖²). So the inequality in the hypothesis of Proposition 4 holds for K = {k}, μ̄ = δ_1 and all M. The comparison in Section 6 uses that inequality only along the ray M ↦ Mμ̄, so cost_{Mδ_1}({k})² ≤ 1+4M². ∎
 (iv) *Equality for K = k·{1,…,n}*: let μ have equal masses at the k-th roots of unity or at a rotation of them, M = μ(𝕋). Then δ(z) = Δ(z^k) with Δ = δ_{Mδ_a} for some a ∈ 𝕋. If v is admissible for K, so are its rotations v(ωz), ω^k = 1, because δ(ωz) = δ(z) and ω^{kj} = 1; their mean is W(z^k) with W(0) = 1 and (ΔW)^(j) = 0 for 1 ≤ j ≤ n. So ‖v‖ ≥ ‖W‖ ≥ D(M,n) by Theorem 2, and v = V(z^k), V the minimizer for Δ and {1,…,n}, gives equality: cost_μ(K) = D(M,n).

**(c)** *Maximizers have few atoms.* Let M > 0, K ≠ ∅, m = max K, and let μ be a maximizer of cost_μ(K) among the measures of mass M. *Then μ is a sum of at most m point masses.* By (1.3), t(ζ) = max|v|²−|v(ζ)|² is a nonnegative trigonometric polynomial of degree ≤ m, and supp μ ⊂ {t = 0} by (d). If t ≢ 0, it has at most 2m zeros on 𝕋 counted with multiplicity, and each of them has even multiplicity because t ≥ 0; so it has at most m zeros. If t ≡ 0, then the polynomial v has constant modulus on 𝕋, so v is a monomial, v = 1 (as v(0) = 1), and cost = 1 < (1+4M²)^{1/2}, a contradiction to 8.2(i). ∎ (For the linear functionals f ↦ f̂(m) on zero-free functions bounded by 1 the corresponding fact is known: the extremal functions are singular inner functions with at most m atoms, by the method of S. Ya. Khavinson, see [BK, Section 3].)

### 8.4 One frequency: two sufficient conditions
Comparing coefficients in zδ' = −zH_μ'δ, kδ̂(k) = −2Σ_{q=1}^kqμ̂(q)δ̂(k−q) = −2∫ζ̄^kΣ_{j<k}(k−j)δ̂(j)ζ^jdμ(ζ). With σ_k = Σ_{j<k}(1−j/k)δ̂(j)z^j = k^{−1}Σ_{i=1}^kδ_{<i} (a Fejér-type mean of the partial sums), δ̂(k) = −2M∫ζ̄^kσ_kdμ̄, so |δ̂(k)|² ≤ 4M²∫|σ_k|²dμ̄. Hence

**(P')** ∫|σ_k|²dμ̄ ≤ Σ_{j<k}|δ̂(j)|²

implies Conjecture X for K = {k} and this μ. (The same inequality with δ_{<k} instead of σ_k is false in general: for μ̄ = 0.55δ_1+0.45δ_{−1}, M = 75, k = 3 we have δ_{<3} = 1−15z−37.5z², ∫|δ_{<3}|²dμ̄ = 1666.75 > 1632.25 = ‖δ_{<3}‖².) No violation of (P') was found: `one_frequency.py` scans two-atom measures on a grid for 2 ≤ k ≤ 30, M ≤ 400 (maximal quotient 1, for two equal antipodal atoms and k = 2, where δ_{<2} = 1), and `pprime_random.py` (random search, up to 4 atoms, k ≤ 14) gave quotients ≤ 1; the largest ones occurred at very small M, where both sides tend to 1, or at equality cases δ_{<k} = 1.
By convexity, |σ_k|² ≤ k^{−1}Σ_{i=1}^k|δ_{<i}|², so (P') follows from the stronger inequality

**(P'')** Σ_{i=1}^k∫|δ_{<i}|²dμ̄ ≤ k Σ_{j<k}|δ̂(j)|².

Differentiating δ_{Mμ̄} in M as in the proof of (c), d/dM‖δ_{<i}‖² = 2(‖δ_{<i}‖²−∫|δ_{<i}|²dμ̄), so (P'') is equivalent to
 d/dM Σ_{i=1}^k‖δ_{<i}‖² ≥ −2J, J = Σ_{j<k}j|δ̂(j)|².
In the search `convexity_condition.py` (up to 4 atoms, 3 ≤ k ≤ 10, M up to 1100) the left side was always ≥ −0.1J; so (P'') seems to hold with a large margin. This would prove Conjecture X for all K with |K| = 1. We have no proof of (P') or (P'').

### 8.5 Literature (searched after all proofs were written, 10:32–10:40 PT)
* The coefficient problem for bounded functions without zeros and the Krzyż problem are surveyed in [BK] and [MSUV]; for |u'(0)| ≤ 2u(0)log(1/u(0)) (by subordination) see [KS, Section 1]. We did not find (8.1) for k ≥ 2, Conjecture X, or an equivalent statement. (One search summary attributes (8.1) to [MSUV]; a text search of that paper does not confirm it.)
* cost_μ(K) is the mean square error of a prediction with missing observations (spectral density |δ_μ|^{−2}); see the references on the N134 sheet (Bondon 2002; Pourahmadi, Inoue and Kasahara 2007). By continuity, Conjecture X asks for the supremum of these errors over all spectral densities w ≥ e^{−2M} with geometric mean 1 (w = |δ_μ|^{−2}, μ absolutely continuous). We did not find this extremal problem in the literature.
* For μ = Mδ_1, δ̂(k) = e^MF_k(M) with the functions F_k(t) = e^{−t}(L_k(2t)−L_{k−1}(2t)) of [KS] (up to signs, Bateman functions); there Σ_{k≥0}F_k² = 1. The monotonicity in 8.3(b)(iii) says that e^{2t}Σ_{k≤n}F_k(t)² is non-decreasing in t. It follows in a few lines from the Laguerre equation; a text search of [KS] did not find it, and we claim no novelty.

[BK] C. Bénéteau, D. Khavinson, A survey of certain extremal problems for non-vanishing analytic functions, in: Complex and Harmonic Analysis (Thessaloniki, May 2006), 2007; zbMATH 5290523.
[KS] W. Koepf, D. Schmersau, Bounded nonvanishing functions and Bateman functions, Complex Variables Theory Appl. 25 (1994), no. 3, 237–259, DOI 10.1080/17476939408814746, arXiv:math/9404221.
[MSUV] M. J. Martín, E. T. Sawyer, I. Uriarte-Tuero, D. Vukotić, The Krzyż conjecture revisited, Adv. Math. 273 (2015), 716–745, DOI 10.1016/j.aim.2014.12.031, arXiv:1311.7668.

### 8.6 Disclosure
Opened in the target folder: only `blind_statements_A.md` (09:35 PT). Opened after the proofs of Sections 2–6 were written (09:37 PT): the N134 sheet (09:38 and 10:11 PT) and parts of `paper/semi-one-sided/main.tex` (10:11 PT), both allowed. The level 2 hints were not needed and not opened. The web searches (10:32–10:40 PT) returned no copy of this repository. The counterexample of Section 7 was reported to the coordinator at 09:45 PT. At 11:11 PT, when the text was finished, the names of the files in the target folder were listed by mistake (with the md5 command); no other file of the folder was opened, and nothing was changed after that except this sentence.

