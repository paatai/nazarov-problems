Curated by Paata Ivanisvili

# Blind reconstruction A — target `semi-one-sided-5` (N134)

**Level 1.** Of the target folder only `blind_statements_A.md` (md5 ef7e3e96bc3b4ab90dd934cbff05c9d7) was opened. Start 22 December 2026, 09:35 PT. All proofs below were found and written down before any other file on N134 was opened (first version 09:45 PT).

## 0. Verdicts

| Statement | Verdict | Remarks |
|---|---|---|
| Theorem 1 | **VALID** | complete proof, Section 2 |
| Corollary 1.1 (conditional on Conjecture X) | **VALID** | complete proof, Section 3; D(M,n) ≤ 4^n e^{2M/3} |
| Theorem 2 | **VALID** | complete proof, Section 4 |
| Proposition 3 (a)–(d) | **VALID** | complete proof, Section 5; in (c) the derivative exists on both sides |
| Proposition 4 (conditional) | **VALID** | complete proof, Section 6; the comparison with a non-unique differential equation needs a short argument |

No correction of a statement is needed. Imported: only the implication "(L*_ν) ⟹ Problem Q" that the statements file gives as known.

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

## 8. Checks, remarks, literature

(To be completed.)
