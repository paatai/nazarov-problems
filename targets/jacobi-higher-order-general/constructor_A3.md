Curated by Paata Ivanisvili

# N149: zeros of every multiplicity in (−2,2) under the a priori assumption dj ∈ ℓ⁶; Lukic's modified conjecture for α ∈ ℓ⁶

Target `targets/jacobi-higher-order-general/`, constructor A, third result (A3), 22 December 2026 (PT). Uses the audited `constructor_A2.md` (quoted as [A2, …]); independent of `constructor_A.md`. Status: complete proof, not yet audited.

**Results.**
- *Theorem E (circle).* Let α ∈ ℓ⁶ (complex). For every finite set of critical points θ_k with arbitrary multiplicities m_k ≥ 1, ∫∏(1−cos(θ−θ_k))^{m_k}log w dθ > −∞ if and only if ∏_k(S−e^{−iθ_k})^{m_k}α ∈ ℓ² and ∏_{m_k≥2}(S−e^{−iθ_k})^{m_k}α ∈ ℓ⁴; this is also equivalent to Lukic's decomposition α = Σβ^{(k)}. So Lukic's modified form of Simon's conjecture is true for all α ∈ ℓ⁶. The exponent 6 is sharp: by Theorem 10(a) of the sheet the conjecture fails for some α ∈ ⋂_{p>6}ℓ^p.
- *Theorem F (line).* Let A ≥ 0, A(±2) ≠ 0, with zeros of arbitrary multiplicities in (−2,2). For J with dj ∈ ℓ⁶ (eigenvalues outside [−2,2] allowed): an exact, explicit condition for Λ_A(J) < ∞, namely b_A(S)(dj−Q(dj)) ∈ ℓ² and b_{≥2}(S)(dj−Q(dj)) ∈ ℓ⁴ with an explicit quadratic expression Q of finite range. If all multiplicities are ≤ 4, then dj ∈ ℓ⁶ is necessary for Λ_A(J) < ∞ [A2, Theorem D′], so there this is a characterization without assumption; the new cases are the zeros of multiplicity ≥ 6.

*Method.* If α ∈ ℓ⁶, all terms of degree ≥ 6 of the sum rule are bounded, and so are all quartic terms except the main terms ∫|z|⁴ at the critical points of multiplicity 1; this follows from the closed symbol of the quartic form [A2, Lemma 1] and an interpolation inequality. On the line the same holds after the Geronimus relations; the quadratic correction must be applied with its full symbol to order m−1, not pointwise (see the remark after Theorem F).

---

## 1. Statements

*Circle.* θ_1,…,θ_K ∈ ℝ/2πℤ distinct, K ≥ 1, m_k ∈ ℕ, W(θ) = ∏_k(1−cos(θ−θ_k))^{m_k}, w_k := e^{−iθ_k}. μ is a probability measure on the unit circle with infinite support, w the density of its absolutely continuous part with respect to dθ/2π, α = (α_n)_{n≥0} its Verblunsky coefficients; sequences on ℕ_0 are extended by 0 to ℤ, (Sα)_n = α_{n+1}.

> **Theorem E.** Let α ∈ ℓ⁶. The following are equivalent:
> (i) ∫W log w dθ/2π > −∞;
> (ii) ∏_k(S−w_k)^{m_k}α ∈ ℓ² and ∏_{k: m_k≥2}(S−w_k)^{m_k}α ∈ ℓ⁴ (the empty product is 1);
> (iii) α = Σ_kβ^{(k)} with (S−w_k)^{m_k}β^{(k)} ∈ ℓ² and β^{(k)} ∈ ℓ^{2m_k+2} for all k (Lukic's condition).

*Sharpness.* Let A ≥ 0 have a zero of multiplicity ≥ 6 at √2, A(−√2) ≠ 0, and let α_n = 2c_0(n+1)^{−1/6}cos(πn/4), c_0 > 0 small. By Theorem 10(a) of the sheet (with s = 1/6) α has a decomposition as in (iii) for the weight W_A(θ) = A(2cos θ)sin²θ, but ∫W_Alog w dθ = −∞. This α is in ℓ^p for every p > 6. So "α ∈ ℓ⁶" cannot be replaced by "α ∈ ⋂_{p>6}ℓ^p".

*Line.* A ≥ 0 is a polynomial with A(±2) ≠ 0 whose zeros in [−2,2] are 2cos θ_k, 0 < θ_k < π, 1 ≤ k ≤ K, K ≥ 1, with multiplicities 2m_k, m_k ∈ ℕ. Ω = {±θ_1,…,±θ_K}, m_{±θ_k} = m_k, b_A(z) = ∏_{ω∈Ω}(z−e^{iω})^{m_ω}, b_{≥2}(z) = ∏_{ω∈Ω, m_ω≥2}(z−e^{iω})^{m_ω}. dj is the real sequence x_{2n} = 2(p_n−1) (n ≥ 1), x_{2n+1} = q_n (n ≥ 0), x_j = 0 for j ≤ 0.
*The quadratic correction.* s(φ) := e^{−iφ}−e^{−3iφ}. Let M := max_ωm_ω and let R(z) = Σ_kρ_kz^k be a Laurent polynomial with real coefficients with R(e^{i(ω+ξ)})s(ω+ξ) = 1+O(|ξ|^M) as ξ → 0, for every ω ∈ Ω. (Such R exist: s(ω) ≠ 0, so Hermite interpolation gives R_0 with complex coefficients; since s(−φ) is the conjugate of s(φ) and Ω = −Ω, R(z) = ½(R_0(z)+\bar{R_0}(z)) works, \bar{R_0} having the conjugate coefficients.) For a real sequence x let u = R(S)x, i.e. u_j = Σ_kρ_kx_{j+k}, and

(1.1) Q(x)_j = −u_{j−2}²−¼(u_{j−1}+u_{j−3})² for even j, Q(x)_j = −u_{j−2}(u_{j−1}+u_{j−3}) for odd j.

> **Theorem F.** Let J be a half-line Jacobi matrix with dj ∈ ℓ⁶. Then J ∈ 𝒥, and the following are equivalent:
> (i) Λ_A(J) < ∞;
> (ii) b_A(S)(dj−Q(dj)) ∈ ℓ² and b_{≥2}(S)(dj−Q(dj)) ∈ ℓ⁴;
> (iii) dj = Γ(α)+ρ on ℤ with ρ ∈ ℓ² and a real α ∈ ℓ⁶ with |α_n| < 1 for all n, b_A(S)α ∈ ℓ², b_{≥2}(S)α ∈ ℓ⁴, where Γ is the Geronimus map (8.1) of [A2] (Section 5).

*Remarks.* 1. For multiplicities ≤ 4, Λ_A(J) < ∞ implies dj ∈ ℓ⁶ [A2, Theorem D′], so (ii) is then a characterization for all J ∈ 𝒥. For multiplicities ≥ 6 the theorem is new; it settles the case dj ∈ ℓ⁶ for all A with A(±2) ≠ 0.
2. In [A2] the correction was B(ξ), formed pointwise from the wave components (in the local form: from ℓ_ω(S)dj with polynomials ℓ_ω that are exact only to order 0 at Ω). For m_ω ≥ 3 this is not accurate enough: products of a component ξ and its first difference are in general not in ℓ² (one only has ξ ∈ ℓ⁶ and (S−e^{iω})ξ ∈ ℓ^{6m/(m+2)}, and 1/6+(m+2)/(6m) < ½ for m ≥ 3). In (1.1) the derivatives of the symbol up to order M−1 at Ω are taken into account.
3. In (ii) one may use any R as above; different choices give the same condition (Theorem F for each).
4. If dj ∈ ℓ⁴, then Q(dj) ∈ ℓ², and (ii) becomes b_A(S)dj ∈ ℓ²: this is Theorem 1 of the sheet for A(±2) ≠ 0. (b_{≥2}(S)dj ∈ ℓ⁴ is then automatic.)

---

## 2. Claim ledger and black boxes

| Claim | Tag |
|---|---|
| Lemma 1 (interpolation) | [proved] from the Gagliardo–Nirenberg inequality |
| Proposition 1 (circle, two-sided inequality), Theorem E | [proved] from [A2] and G |
| Lemma 2 (comparison), Lemma 3 (quadratic part of the gradient), Proposition 2 (line), Theorem F | [proved] from [A2] and TR |
| Sharpness of the exponent 6 | [proved] from Theorem 10(a) of the sheet |
| Lemma 4 (coercivity of H_6; not used in the theorems) | [proved]; identities checked numerically |

*Black boxes.* From [A2] (audited): Section 3 (functional H on the circle, expansion (3.5), symbols, Lemma 1 = closed symbol of the quartic form), Section 4 up to (4.3) (slow waves), the reduction at the beginning of Section 7, Section 8 (Geronimus map, Lemma 6), Section 9 up to Lemma 7 and the relation (9.5); also part (a) of the proof of Proposition 5, Lemma 3(iii) for m_k = 1, and the proofs of Lemma 5′ and of Section 7, (⇐); none of these uses m_k ≤ 2. *G*, *TR*: the facts of Geronimus and the truncation lemma as in [A2, Section 2]. *Gagliardo–Nirenberg* on ℝ: if u ∈ L⁶, u^{(m)} ∈ L², 0 ≤ j < m, j/m ≤ θ < 1 and 1/p = j+θ(½−m)+(1−θ)/6 > 0, then ‖u^{(j)}‖_p ≤ C‖u^{(m)}‖_2^θ‖u‖_6^{1−θ} (no exceptional case occurs, since m−j−½ is not an integer). Theorem 10(a) of the sheet (audited).

---

## 3. Notation from [A2] and the interpolation inequality

V ≥ 0 is a trigonometric polynomial, a(φ) = V(−φ), with zeros ω_1,…,ω_K of orders 2m_k, m_k ≥ 1 arbitrary; a(ω_k+ξ) = D_kξ^{2m_k}+O(|ξ|^{2m_k+1}), D_k > 0. H(α) = ∫V log(1+|φ_{−∞}|²)dθ/2π is the functional of [A2, Section 3] on finitely supported (or ℓ¹) sequences α: ℤ → 𝔻,

(3.1) H(α) = Q(α)+T_4(α)+T_6(α)+R_8(α), |T_6(α)| ≤ C‖α‖_6^6, |R_8(α)| ≤ C‖α‖_8^8 for ‖α‖_∞ ≤ ½,

Q(α) = (1/2π)∫a|α̂|²dφ, T_4 with the symbol τ_4 of [A2, (3.7)]. With κ ∈ (0,κ_0], z_k, X = Σ_kz_k(n)e^{iω_kn} and v = α−X are the slow waves and the remainder of [A2, (4.1)]: ẑ_k is supported in [−κ,κ], v̂ vanishes at distance ≤ κ/2 from every ω_k, κ_0 ≤ 1/100 is so small that every sum of four of the numbers ±ω_k is in 2πℤ or at distance ≥ 32κ_0 from it. ‖z_k‖_p, ‖X‖_p, ‖v‖_p ≤ C‖α‖_p for 1 ≤ p ≤ ∞ (norms of z_k in L^p(ℝ), Plancherel–Pólya). For band-limited functions (|ξ| ≤ 1) Bernstein's inequality gives ‖z^{(i)}‖_p ≤ C‖z^{(j)}‖_p for i ≥ j. Put

(3.2) 𝒩(α) = Σ_k‖z_k^{(m_k)}‖_2²+Σ_{k: m_k=1}‖z_k‖_4^4+‖v‖_2².

C denotes constants that depend on V (or A) and κ; C_ε may also depend on ε; F(t) stands for (possibly different) sums of finitely many positive powers of t with such constants.

**Lemma 1.** Let m ≥ 2, β_1,…,β_4 ∈ {0,…,m−1}, β_1+…+β_4 = 2m−2. For every ε > 0 and all z ∈ C^∞(ℝ) with z ∈ L⁶, z^{(m)} ∈ L² and all y_i ∈ ℝ
 ∫∏_{i=1}^4|z^{(β_i)}(t+y_i)|dt ≤ ε‖z^{(m)}‖_2²+C_ε‖z‖_6^{(12m+6)/5}.
*Proof.* For 0 ≤ β ≤ m−1 the Gagliardo–Nirenberg inequality gives ‖z^{(β)}‖_p ≤ C‖z^{(m)}‖_2^θ‖z‖_6^{1−θ} for every p with 0 < 1/p ≤ 1/6+β/(3m), θ = (β+1/6−1/p)/(m−1/3) (the upper bound for 1/p is θ ≥ β/m, and θ < 1 because 1/p > 0 > β−m+½). The numbers λ(1/6+β_i/(3m)) with λ = (4/3−2/(3m))^{−1} ≤ 1 are positive and have the sum 1; let 1/p_i be these numbers. By Hölder's inequality and translation invariance the integral is ≤ C‖z^{(m)}‖_2^{Θ}‖z‖_6^{4−Θ}, Θ = Σθ_i = (2m−2+⅔−1)/(m−⅓) = 2−5/(3m−1) < 2. Young's inequality gives the claim with the exponent 2(4−Θ)/(2−Θ) = (12m+6)/5. ∎

(For m = 2 the exponents are p = (3,3,6,6), and the estimate is ‖z'‖_3² ≤ 2‖z‖_6‖z''‖_2 as in [A2].)

---

## 4. The two-sided inequality on the circle, and Theorem E

**Proposition 1.** There are κ ∈ (0,κ_0], δ, c > 0, C and F such that for all α ∈ ℓ¹(ℤ)
 H(α) ≥ c𝒩(α)−F(‖α‖_6) if ‖α‖_∞ ≤ δ, and H(α) ≤ C𝒩(α)+F(‖α‖_6) if ‖α‖_∞ ≤ ½.

*Proof.* *Quadratic part.* As in [A2, proof of Prop. 5(a)] Q(α)−Q(X)−Q(v) = (1/π)∫aΣ_kϑ_k(1−Σ_lϑ_l)|α̂|²dφ lies between 0 and Q(X)+Q(v). The supports of the ẑ_k(·−ω_k) are disjoint and a(ω_k+ξ) = D_kξ^{2m_k}(1+O(κ)) for |ξ| ≤ κ, so (1−Cκ)ΣD_k‖z_k^{(m_k)}‖_2² ≤ Q(X) ≤ (1+Cκ)ΣD_k‖z_k^{(m_k)}‖_2²; and c_κ‖v‖_2² ≤ Q(v) ≤ C‖v‖_2², since a ≥ c_κ > 0 on supp v̂. Fix κ with Cκ ≤ ½.

*T_4(X).* It is a sum over quadruples (k_1,…,k_4) of forms (4.2) of [A2]; the quadruples with ω_{k_1}−ω_{k_2}+ω_{k_3}−ω_{k_4} ∉ 2πℤ give 0. For the others put φ_i = ω_{k_i}+ξ_i and use [A2, (4.3)]: if τ_4(ω+ξ) = Σ_βξ^βe_β(ξ) with analytic e_β, the form is ≤ CΣ_βsup_y∫∏_i|z_{k_i}^{(β_i)}(t+y_i)|dt. We show that each form is ≤ ε𝒩(α)+C_εF(‖α‖_6), except for the main terms (c1).
(a) *ω_{k_1} ≠ ω_{k_2} and ω_{k_1} ≠ ω_{k_4}.* Then d = φ_1−φ_2 and d' = φ_1−φ_4 stay away from 2πℤ, and by (3.7) τ_4 is a combination of a(φ_i) = ξ_i^{2m_{k_i}}·(analytic). By Bernstein the form is ≤ CΣ_i‖z_{k_i}^{(m_{k_i})}‖_2∏_{i'≠i}‖z_{k_{i'}}‖_6 ≤ ε𝒩(α)+C_ε‖α‖_6^6.
(b) *ω_{k_1} = ω_{k_2} = ω_k ≠ ω_l = ω_{k_3} = ω_{k_4}* (or the same with k_2 and k_4 exchanged). On the resonance plane d = ξ_1−ξ_2 = ξ_4−ξ_3, and cot(d'/2) is analytic. If a(ω_k+ξ) = ξ^{2m_k}b(ξ), then a(φ_1)−a(φ_2) = (ξ_1^{2m_k}−ξ_2^{2m_k})b(ξ_1)+ξ_2^{2m_k}(b(ξ_1)−b(ξ_2)) = d·Σξ_1^iξ_2^je_{ij}(ξ) with i+j ≥ 2m_k−1, and similarly for a(φ_3)−a(φ_4) with m_l. As d·cot(d/2) is analytic, (3.7) gives τ_4 = Σξ_1^iξ_2^je(ξ) (i+j ≥ 2m_k−1)+Σξ_3^iξ_4^je(ξ) (i+j ≥ 2m_l−1). In each term one exponent is ≥ m_k (respectively ≥ m_l). So, by Bernstein, the form is ≤ C(‖z_k^{(m_k)}‖_2+‖z_l^{(m_l)}‖_2)‖α‖_6³ ≤ ε𝒩(α)+C_ε‖α‖_6^6.
(c) *All ω_{k_i} = ω_k.* Here d' = ξ_1−ξ_4 and φ_3 = φ_1−d−d', so a(φ_1)−a(φ_2)+a(φ_3)−a(φ_4) = dd'∫_0^1∫_0^1a''(φ_1−sd−s'd')dsds', where the integral is analytic and O(|ξ|^{2m_k−2}); dd'cot(d/2)cot(d'/2) is analytic near 0.
(c1) If m_k = 1, then τ_4 = D_k+Σξ_ie_i(ξ) [A2, Lemma 3(iii)], so the form is D_k‖z_k‖_4^4+O(‖z_k'‖_2‖z_k‖_6³), and the error is ≤ ε𝒩+C_ε‖α‖_6^6.
(c2) If m_k ≥ 2, then τ_4 = O(|ξ|^{2m_k−2}), so τ_4 = Σ_{|β|=2m_k−2}ξ^βe_β(ξ). The terms with some β_i ≥ m_k are ≤ C‖z_k^{(m_k)}‖_2‖z_k‖_6³ by Bernstein; if all β_i ≤ m_k−1, Lemma 1 applies. So the form is ≤ ε𝒩+C_εF(‖α‖_6).
Hence T_4(X) = Σ_{m_k=1}D_k‖z_k‖_4^4+O(ε𝒩(α)+C_εF(‖α‖_6)).

*The rest.* In T_4(X+v)−T_4(X) the terms with exactly one v are ≤ C‖X‖_6³‖v‖_2 ≤ ε‖v‖_2²+C_ε‖α‖_6^6, those with at least two v are ≤ C‖α‖_∞²‖v‖_2². With (3.1), |T_6|+|R_8| ≤ C‖α‖_6^6 (‖α‖_∞ ≤ 1).
Together: H(α) ≥ ½Σ_kD_k‖z_k^{(m_k)}‖_2²+c_κ‖v‖_2²+Σ_{m_k=1}D_k‖z_k‖_4^4−Cε𝒩(α)−Cδ²‖v‖_2²−C_εF(‖α‖_6). Choose first ε, then δ small; this is the lower bound. The upper bound is clear from the same estimates (with ε = 1; no smallness is needed). ∎

**Lemma 2 (comparison).** Let β^{(k)} ∈ ℓ¹(ℤ), α = Σ_kβ^{(k)}, and let M_0 be the maximum of the norms ‖(S−w_k)^{m_k}β^{(k)}‖_2 (all k) and ‖β^{(k)}‖_4 (m_k = 1), where w_k = e^{iω_k}. Then 𝒩(α) ≤ C(M_0²+M_0⁴).
*Proof.* As [A2, Lemma 5′], whose proof does not use m_k ≤ 2: the contribution of β^{(l)}, l ≠ k, to z_k is (e^{iφ}−w_l)^{m_l} times a smooth multiplier, so all its L^p norms (2 ≤ p ≤ ∞) and those of its derivatives are ≤ C‖(S−w_l)^{m_l}β^{(l)}‖_2; the same holds for all contributions to v; the contribution of β^{(k)} to z_k has L^4 norm ≤ C‖β^{(k)}‖_4 and its derivative of order m_k has L² norm ≤ C‖(S−w_k)^{m_k}β^{(k)}‖_2. ∎

*Proof of Theorem E.* Take V = W, so ω_k = −θ_k, w_k = e^{iω_k} = e^{−iθ_k}, and let Z(f) = −∫W log(1−|f|²)dθ/2π. By G and [A2, Section 7], (i) ⟺ Z(f_0) < ∞, where f_n are the Schur functions of α_n, α_{n+1}, …, and Z(f_{n_0}) = Σ_{n_0≤k<n}h(α_k,…,α_{k+M'})+Z(f_n) with a continuous function h on 𝔻^{M'+1} and Z(f_n) ≥ 0. α_n → 0, because α ∈ ℓ⁶. Let δ, κ be as in Proposition 1 and |α_n| ≤ δ for n ≥ n_0. For n > n_0 let α^{(n)} = α on [n_0,n) and 0 elsewhere; H(α^{(n)}) differs from Σ_{n_0≤k<n−M'}h(α_k,…,α_{k+M'}) by at most 2M' bounded terms.

(i)⇒(iii). Z(f_{n_0}) < ∞ (finitely many finite terms), so H(α^{(n)}) ≤ C, and 𝒩(α^{(n)}) ≤ C(1+F(‖α‖_6)) by Proposition 1. As n → ∞, z_k^{(n)}, its derivatives and v^{(n)} converge pointwise to those of α' = α1_{[n_0,∞)}, so by Fatou z_k^{(m_k)} ∈ L², z_k ∈ L⁴ if m_k = 1, v ∈ ℓ²; and z_k ∈ L⁶, since α' ∈ ℓ⁶. Put β^{(k)}_n = z_k(n)e^{iω_kn}. Then (S−w_k)^{m_k}β^{(k)} = e^{iω_k(n+m_k)}Δ^{m_k}z_k(n) ∈ ℓ², β^{(k)} ∈ ℓ⁶ ⊂ ℓ^{2m_k+2} if m_k ≥ 2 and β^{(k)} ∈ ℓ⁴ if m_k = 1. Add v+(α−α') ∈ ℓ² to β^{(1)}.
(iii)⇒(ii). ∏_l(S−w_l)^{m_l}α = Σ_k∏_{l≠k}(S−w_l)^{m_l}(S−w_k)^{m_k}β^{(k)} ∈ ℓ². In ∏_{m_l≥2}(S−w_l)^{m_l}α the terms with m_k ≥ 2 contain (S−w_k)^{m_k} and are in ℓ², those with m_k = 1 are in ℓ⁴.
(ii)⇒(i). Let P(z) = ∏_l(z−w_l)^{m_l}, P_{≥2}(z) = ∏_{m_l≥2}(z−w_l)^{m_l}, and let e_k be polynomials with Σ_ke_k(z)P(z)/(z−w_k)^{m_k} = 1. Put β^{(k)} = e_k(S)[P/(·−w_k)^{m_k}](S)α. Then Σβ^{(k)} = α, β^{(k)} ∈ ℓ⁶, (S−w_k)^{m_k}β^{(k)} = e_k(S)P(S)α ∈ ℓ², and if m_k = 1, then P_{≥2} divides P/(z−w_k), so β^{(k)} ∈ ℓ⁴. Truncate: β^{(k,n)} = β^{(k)}1_{[n_0,n)}. The norms ‖(S−w_k)^{m_k}β^{(k,n)}‖_2 are bounded (at most 2m_k boundary terms, bounded because β^{(k)} is bounded), and so are ‖β^{(k,n)}‖_4 for m_k = 1. By Lemma 2, 𝒩(α^{(n)}) ≤ C, and ‖α^{(n)}‖_6 ≤ ‖α‖_6, so H(α^{(n)}) ≤ C by Proposition 1. As in [A2, Section 7, (⇐)] Z(f_0^{(n)}) ≤ C for the Schur functions f_0^{(n)} of α1_{[0,n)}, and Z(f_0) ≤ liminf Z(f_0^{(n)}) < ∞ by lower semicontinuity. ∎

---

## 5. The line

From now on V(θ) = 4sin²θA(2cos θ); V is even, a = V, and its zeros are the ω ∈ Ω with orders 2m_ω and 0, π with order 2 (A(±2) ≠ 0). We use from [A2, Section 8] the Geronimus map Γ (8.1), Γ = Γ_1+Γ_2+Γ_{≥3}, Γ_1 = s(D) with s as in Section 1, Γ_2(u,u)_j as in (1.1) (with u in place of R(S)x), |Γ_{≥3}(α)_j| ≤ CΣ_{|i|≤C}|α_{j+i}|³ for ‖α‖_∞ ≤ ½, and Lemma 6: H_A(Γ(α)) = ½H(α) for real α ∈ ℓ¹, ‖α‖_∞ ≤ ½, ‖Γ(α)‖_∞ < 1. Γ is finite-range and locally Lipschitz: |Γ(α)_j−Γ(α')_j| ≤ CΣ_{|i|≤C}|α_{j+i}−α'_{j+i}| for ‖α‖_∞, ‖α'‖_∞ ≤ ½. The multiplication operators ψ(D), ℛ = ((1−ψ)/s)(D) and the constant κ_1 are those of [A2, Section 9]: ψ is smooth, even, π-periodic, 0 ≤ ψ ≤ 1, ψ = 1 for dist(φ,πℤ) ≤ κ_1/2, ψ = 0 for dist(φ,πℤ) ≥ κ_1; A(2cos φ) ≥ c_A > 0 for dist(φ,πℤ) ≤ 4κ_1; every sum of at most four elements of Ω is in πℤ or at distance ≥ 16κ_1 from it (in particular dist(ω,πℤ) ≥ 16κ_1 for ω ∈ Ω). In Section 3 take κ_0 ≤ κ_1/8. Let 𝓛 be the set of the real bounded α with α̂ = 0 for dist(φ,πℤ) ≤ κ_1/4; then the slow waves at 0 and π vanish, and 𝒩(α) contains only the waves z_ω, ω ∈ Ω.

*Splitting* [A2, Lemma 7]. For real x with ‖x‖_∞ ≤ δ_1 there are α ∈ 𝓛 and a real r with x = Γ(α)+r, r̂ = 0 for dist(φ,πℤ) ≥ κ_1, ‖α‖_∞+‖r‖_∞ ≤ C‖x‖_∞, and Γ_1α = (1−ψ)(D)y, r = ψ(D)y for y = x−Γ_{≥2}(α); α, r depend continuously on x for bounded pointwise convergence. The contraction argument of the proof works in ℓ⁶ as well, so ‖α‖_6+‖r‖_6 ≤ C‖x‖_6. If x ∈ ℓ¹, then α, r ∈ ℓ¹.

*The gradient.* 𝒢(α) = ∇H_A(Γ(α)) = 𝒢_1+𝒢_2+𝒢_{≥3}, 𝒢_1 = A(2cos D)Γ_1, |𝒢_{≥3}(α)_j| ≤ CΣ_{|i|≤C}|α_{j+i}|³ for small ‖α‖_∞.

**Lemma 3.** For α ∈ 𝓛 ∩ ℓ¹ with small ‖α‖_∞: ‖𝒢_1(α)‖_2² ≤ C𝒩(α) and ‖𝒢(α)−𝒢_1(α)‖_2² ≤ C‖α‖_∞²𝒩(α)+C‖α‖_6^6.
*Proof.* |s|²A(2cos φ) = V, so ‖𝒢_1(α)‖_2² = (1/2π)∫A(2cos φ)V|α̂|²dφ ≤ CQ(α) ≤ C𝒩(α). ‖𝒢_{≥3}(α)‖_2 ≤ C‖α‖_6³. In 𝒢_2(α,α), α = X+v, the terms with v are ≤ C‖α‖_∞‖v‖_2. For 𝒢_2(X,X) let g^σ(φ_1,φ_2), σ ∈ {0,π}, be the symbols of 𝒢_2 [A2, proof of Lemma 8]; by [A2, (9.5)]

(5.1) \bar s(φ_1+φ_2+σ)g^σ(φ_1,φ_2) = A(2cos φ_1)e_1^σ(φ_1,φ_2)+A(2cos φ_2)e_2^σ(φ_1,φ_2), e_1^σ, e_2^σ trigonometric polynomials.

Let φ_i = ω_i+ξ_i, ω_i ∈ Ω, m_i = m_{ω_i}. *Claim:* near ξ = 0, g^σ = ξ_1^{m_1}f_1+ξ_2^{m_2}f_2 with analytic f_1, f_2. A(2cos(ω_i+ξ_i)) = ξ_i^{2m_i}·(analytic). If ω_1+ω_2+σ ∉ πℤ, \bar s ≠ 0 near the point and the claim is clear. If ω_1+ω_2+σ ∈ πℤ, then \bar s(φ_1+φ_2+σ) = (ξ_1+ξ_2)·(unit), because s(φ) = 2i sin φ e^{−2iφ} has simple zeros at πℤ. So (ξ_1+ξ_2)g = ξ_1^{2m_1}b_1+ξ_2^{2m_2}b_2 with analytic b_1, b_2. Let g = Σg_{ij}ξ_1^iξ_2^j, g_{ij} = 0 for negative i or j. The coefficient of ξ_1^iξ_2^j on the right is 0 if i < 2m_1 and j < 2m_2, so g_{i−1,j}+g_{i,j−1} = 0 for these (i,j). For i = 0 this gives g_{0,j} = 0 for j ≤ 2m_2−2, and by induction on i, g_{i,j} = 0 for i ≤ 2m_1−1 and j ≤ 2m_2−2−i. By symmetry g_{i,j} = 0 for j ≤ 2m_2−1 and i ≤ 2m_1−2−j. Let i < m_1 and j < m_2; then i+j ≤ m_1+m_2−2 ≤ 2max(m_1,m_2)−2, so one of the two statements gives g_{ij} = 0. This is the claim.
With the claim, [A2, (4.3)] for bilinear maps and Bernstein, ‖𝒢_2(X,X)‖_2 ≤ CΣ_{ω_1,ω_2}sup_y(‖z_{ω_1}^{(m_1)}(·+y)z_{ω_2}‖_2+‖z_{ω_1}(·+y)z_{ω_2}^{(m_2)}‖_2) ≤ C‖α‖_∞𝒩(α)^{1/2}. ∎

**Proposition 2.** There are δ, c > 0, C and F such that
(a) for all real x ∈ ℓ¹(ℤ) with ‖x‖_∞ ≤ δ, with α, r from the splitting, H_A(x) ≥ c(𝒩(α)+‖r‖_2²)−F(‖x‖_6);
(b) for all α ∈ 𝓛 ∩ ℓ¹ and real r ∈ ℓ¹ with ‖α‖_∞, ‖r‖_∞ ≤ δ, H_A(Γ(α)+r) ≤ C(𝒩(α)+‖r‖_2²)+F(‖α‖_6).
*Proof.* The second derivative of H_A at w is a band matrix with entries that are analytic in w and equal to those of A(J_0) at w = 0, so by Taylor's formula and Lemma 6 of [A2]

(5.2) H_A(Γ(α)+r) = ½H(α)+⟨𝒢(α),r⟩+Q_A(r)+O((‖α‖_∞+‖r‖_∞)‖r‖_2²), Q_A(r) = (1/4π)∫A(2cos φ)|r̂|²dφ.

(b) follows from Proposition 1 (upper bound), |⟨𝒢(α),r⟩| ≤ ‖𝒢(α)‖_2²+‖r‖_2² and Lemma 3. (a) Here r̂ is supported in dist(φ,πℤ) ≤ κ_1, so Q_A(r) ≥ ½c_A‖r‖_2². As Γ_1α = (1−ψ)(D)y and r = ψ(D)y, ⟨𝒢_1(α),r⟩ = (1/2π)∫A(2cos φ)ψ(1−ψ)|ŷ|²dφ ≥ 0. And ⟨𝒢(α)−𝒢_1(α),r⟩ ≥ −⅛c_A‖r‖_2²−C‖𝒢(α)−𝒢_1(α)‖_2². With Proposition 1 (lower bound), Lemma 3 and ‖α‖_6 ≤ C‖x‖_6,
 H_A(x) ≥ (c/2−Cδ²)𝒩(α)+(⅜c_A−Cδ)‖r‖_2²−F(‖x‖_6). ∎

---

## 6. Proof of Theorem F

If dj ∈ ℓ⁶, then p_n → 1, q_n → 0, J−J_0 is compact, and J ∈ 𝒥. By TR, for every n_0, (i) holds if and only if sup_nH_A(x^{(n)}) < ∞, x^{(n)} = dj1_{[2n_0,2n)}. All sequences below are real where this is required (R, ψ and ℛ have real kernels).
Changing finitely many terms of dj or of α changes dj−Q(dj), b_A(S)α, b_{≥2}(S)α and Γ(α) only by finitely supported sequences (all maps have finite range); so in (ii) and (iii) we may always assume that ‖dj‖_∞, respectively ‖α‖_∞, is as small as we like (this only changes ρ by a finitely supported sequence). We use the following simple facts. *(F1)* If f is smooth on 𝕋 and vanishes to order ≥ m_ω at every ω ∈ Ω, then f/b_A(e^{i·}) is smooth, so f(D)x = (f/b_A)(D)b_A(S)x ∈ ℓ² for all bounded x with b_A(S)x ∈ ℓ². In particular ψ(D)x ∈ ℓ² (ψ = 0 near Ω), and (R(e^{iφ})s(φ)−1)(D)x ∈ ℓ², (R(e^{iφ})−(1−ψ(φ))/s(φ))(D)x ∈ ℓ² (near Ω, ψ = 0 and R = 1/s+O(|ξ|^M), M ≥ m_ω). *(F2)* If x ∈ ℓ⁶ and g ∈ ℓ³ are bounded, then Γ_2(x,g), Γ_2(g,g) ∈ ℓ²; if also ‖x‖_∞ ≤ ½, then Γ_{≥3}(x) ∈ ℓ².

*(i)⇒(iii).* Let |dj_j| ≤ δ for j ≥ 2n_0. By Proposition 2(a) 𝒩(α^{(n)})+‖r^{(n)}‖_2² ≤ C, where x^{(n)} = Γ(α^{(n)})+r^{(n)} is the splitting (‖x^{(n)}‖_6 ≤ ‖dj‖_6). As n → ∞, x^{(n)} → x' = dj1_{[2n_0,∞)} pointwise, α^{(n)} → α and r^{(n)} → r pointwise and boundedly, x' = Γ(α)+r, ‖α‖_∞ is small, and by Fatou's lemma (as in Section 4) α ∈ ℓ⁶ has components with z_ω^{(m_ω)} ∈ L², z_ω ∈ L⁴ if m_ω = 1, and v, r ∈ ℓ². So b_A(S)α ∈ ℓ² and b_{≥2}(S)α ∈ ℓ⁴ (as in (iii)⇒(ii) of Theorem E). As dj−x' has finite support, dj = Γ(α)+ρ with ρ ∈ ℓ².

*(iii)⇒(ii).* Let ‖α‖_∞ be small. By (F1) α_2 = ψ(D)α ∈ ℓ², and α_1 = (1−ψ)(D)α ∈ 𝓛 is small and satisfies the assumptions of (iii) as well; since Γ is locally Lipschitz, Γ(α)−Γ(α_1) ∈ ℓ². So we may assume α ∈ 𝓛. By (F2), dj = Γ_1α+Γ_2(α,α)+ℓ² with Γ_2(α,α) ∈ ℓ³. R(S)Γ_1α = (Rs)(D)α = α+ℓ² by (F1), so R(S)dj = α+g with g ∈ ℓ³ bounded, and by (F2) Q(dj) = Γ_2(α+g,α+g) = Γ_2(α,α)+ℓ². Hence dj−Q(dj) = Γ_1α+ℓ². Since Γ_1 commutes with S, b_A(S)Γ_1α = Γ_1b_A(S)α ∈ ℓ² and b_{≥2}(S)Γ_1α ∈ ℓ⁴.

*(ii)⇒(iii).* Let ‖dj‖_∞ be small, y = dj−Q(dj) ∈ ℓ⁶ (Q(dj) ∈ ℓ³) and α = ℛy. Then ‖α‖_∞ is small, α is real, α ∈ 𝓛 ∩ ℓ⁶, b_A(S)α = ℛb_A(S)y ∈ ℓ², b_{≥2}(S)α ∈ ℓ⁴, and Γ_1α = (1−ψ)(D)y = y+ℓ² by (F1). R(S)dj = R(S)y+R(S)Q(dj), where R(S)Q(dj) ∈ ℓ³ and R(S)y−ℛy ∈ ℓ² by (F1). So R(S)dj = α+g, g ∈ ℓ³ bounded, Q(dj) = Γ_2(α,α)+ℓ², and dj = y+Q(dj) = Γ_1α+Γ_2(α,α)+ℓ² = Γ(α)+ℓ² by (F2).

*(iii)⇒(i).* As above we may assume α ∈ 𝓛 and even α̂ = 0 for dist(φ,πℤ) ≤ κ_1/2 (α = (1−ψ)(D)α_old). Let ψ_♭ be smooth, even, π-periodic, ψ_♭ = 1 for dist(φ,πℤ) ≤ κ_1/4 and ψ_♭ = 0 for dist(φ,πℤ) ≥ κ_1/2; its kernel K_♭ decreases rapidly and ψ_♭(D)α = 0. For n_0 < n let I = [2n_0,2n), α^{(n)} = (1−ψ_♭)(D)(1_Iα) ∈ 𝓛 ∩ ℓ¹ and r^{(n)} = x^{(n)}−Γ(α^{(n)}). Then:
- e_n := 1_Iα−α^{(n)} = ψ_♭(D)(1_Iα) = [ψ_♭(D),1_I]α, so |(e_n)_j| ≤ Σ_k|K_♭(j−k)||1_I(k)−1_I(j)||α_k|. Hence ‖e_n‖_2 ≤ C‖α‖_∞ uniformly in n; and since |α_k| ≤ η_{n_0} := sup_{k≥n_0}|α_k| for k ≥ n_0 while indices k < n_0 are at distance ≥ n_0 from I, ‖e_n‖_∞ ≤ C(η_{n_0}+n_0^{−1}‖α‖_∞) → 0 as n_0 → ∞, uniformly in n.
- So ‖α^{(n)}‖_∞ is small if n_0 is large, ‖α^{(n)}‖_6 ≤ C‖α‖_6. From b_A(S)α ∈ ℓ², b_A(S)(1_Iα) = 1_Ib_A(S)α+(boundedly many bounded terms), and e_n ∈ ℓ² uniformly, we get ‖b_A(S)α^{(n)}‖_2 ≤ C, and similarly ‖b_{≥2}(S)α^{(n)}‖_4 ≤ C. As in (ii)⇒(i) of Theorem E (the components of α^{(n)} are obtained from b_A(S)α^{(n)} and b_{≥2}(S)α^{(n)} by smooth multipliers, since b_A(e^{i(ω+ξ)}) = ξ^{m_ω}·(unit) and, if m_ω = 1, b_{≥2}(e^{iω}) ≠ 0) 𝒩(α^{(n)}) ≤ C.
- r^{(n)} = 1_Iρ+[1_IΓ(α)−Γ(1_Iα)]+[Γ(1_Iα)−Γ(α^{(n)})]. The first bracket has boundedly many nonzero terms (finite range), bounded by C sup_{k≥n_0}|α_k|; the second is ≤ CΣ_{|i|≤C}|(e_n)_{j+i}|. So ‖r^{(n)}‖_2 ≤ C uniformly in n, and ‖r^{(n)}‖_∞ is small if n_0 is large (ρ_j → 0).
Fix such an n_0. By Proposition 2(b) H_A(x^{(n)}) = H_A(Γ(α^{(n)})+r^{(n)}) ≤ C for all n, and (i) follows by TR. ∎

---

## 7. A tool for the next step: coercivity of the sixth energy (not used above)

At a critical point of multiplicity m on the circle the leading energy of slow waves z is D∫(|z'|²+|z|⁴) for m = 1 [A2, Lemma 3] and at least D∫(|z''|²+6|z|²|z'|²+((|z|²)')²+2|z|⁶) for m = 2 [A2, Lemmas 3, 4]: D times the energies of order 2 and 4 of the defocusing nonlinear Schrödinger hierarchy. For m = 3 one expects the energy H_6 below. This is only a guess, supported by the scaling test in Section 8: the limit is 2D·H_6(z) up to 0.03% in one example, and 29% larger in a second one (possibly because the correction used in the test is not the optimal one). For dj ∈ ℓ⁸∖ℓ⁶ one would need that H_6 is coercive:

**Lemma 4.** For q ∈ H³(ℝ;ℂ), ρ = |q|², let
 H_6(q) = ∫[|q'''|²+12ρ|q''|²−5|q'|⁴+6Re(q̄q̄''q'²)+2Re(q̄²q''²)+70ρ(Re q̄q')²+30ρ(Im q̄q')²+5ρ⁴]dt.
Then H_6(q) ≥ 0.16∫(|q'''|²+|q|⁸)dt.
*Proof.* By density let q ∈ C_c^∞. Put E_1 = ∫ρ|q''|², E_2 = ∫|q'|⁴, E_3 = ∫q̄q̄''q'², E_5 = ∫q̄²q''², K_1 = ∫ρRe(q'''q̄'), K_2 = ∫Re(q'''q̄²q'). Integration by parts gives K_1 = −E_1+½E_2−½Re E_3 and K_2 = E_2+Re E_3−Re E_5. [K_1 = −Re∫ρ'q̄'q''−E_1, Re∫ρ'q̄'q'' = ½∫ρ'(|q'|²)' = −½∫ρ''|q'|² = −E_2−Re∫q̄q''|q'|², and Re∫q̄q''|q'|² = −½(E_2+Re E_3). K_2 = −Re∫q''(q̄²q')' = −2Re∫q̄q''|q'|²−Re E_5.] Hence the terms with four derivatives add up to
 12E_1−5E_2+6Re E_3+2Re E_5 = −10.8K_1−1.6K_2+R_0, R_0 = ∫[1.2ρ|q''|²+0.4Re(q̄²q''²)+2.2Re(q̄q̄''q'²)+2|q'|⁴]dt.
R_0 ≥ 0: where q ≠ 0, put X = q̄q'' and Y = (q̄q')²/ρ, so |Y| = |q'|², Re(q̄q̄''q'²) = Re(X\bar Y), and the integrand is 1.6X_r²+0.8X_i²+2.2(X_rY_r+X_iY_i)+2(Y_r²+Y_i²) (X = X_r+iX_i, …), a positive definite form since 1.6·2 > 1.1² and 0.8·2 > 1.1²; where q = 0 it is 2|q'|⁴. Next, 10.8K_1+1.6K_2 = Re∫q'''·\overline{(10.8ρq'+1.6q²q̄')}, and with p = q̄q', |10.8ρq'+1.6q²q̄'|² = ρ(12.4²(Re p)²+9.2²(Im p)²) ≤ 2.8214·ρ(70(Re p)²+30(Im p)²). So with T = ∫|q'''|² and S_0 = ∫ρ(70(Re p)²+30(Im p)²), |10.8K_1+1.6K_2| ≤ 1.6798(TS_0)^{1/2} ≤ 0.84(T+S_0), and H_6 ≥ T+S_0−0.84(T+S_0)+5∫ρ⁴ ≥ 0.16∫(|q'''|²+|q|⁸). ∎

---

## 8. Numerical checks (evidence only; no proof uses them)

- `code_A3/check_Q_line.py` (`check_Q_line.txt`), x_0 = 1.1, multiplicity 6: for x = Γ(α) with slow waves of amplitude ε, R(S)x−α = O(ε²) and x−Q(x)−Γ_1α = O(ε³). For the wave ξ_j = 0.5(j+1)^{−1/5}cos(ωj+0.4) (in ℓ⁶, cut off smoothly), the energies H_A(ξ+Q(ξ)) converge (increments 3.8, 3.2, 2.8·10^{−4} under doubling of the length, ratio 2^{−1/5}), while H_A(ξ) grows; H_A(ξ)−H_A(ξ+Q(ξ)) grows like the prediction ½⟨A(J_0)Q(ξ),Q(ξ)⟩ (increments agree to 1%).
- `code_A3/check_circle_l6.py` (`check_circle_l6.txt`), Theorem E with W = (1−cos θ)³(1+cos θ) (critical points 0 with m = 3 and π with m = 1): for α_n = 0.4(n+1)^{−1/5} the functional converges; for α_n = 0.4(−1)^n(n+1)^{−1/5}, which violates only the ℓ⁴ condition, it grows by 3.95–3.97 times the increment of Σα_n⁴ (Proposition 1 predicts the factor D = 4 at π).
- `code_A3/check_scaling6.py` (`check_scaling6.txt`), extended precision: for waves of amplitude ε and length 1/ε at a zero of multiplicity 6 with the leading cubic correction at 3ω, ε^{−7}H → limit ≥ 2D H_6; for ω = 1.1 the extrapolated limit is 26349, 2D H_6 = 26342.6. Without the correction the energy is of order ε⁵.
- `code_A3/check_H6.py` (`check_H6.txt`): the identities and the pointwise bounds in the proof of Lemma 4 for random profiles; H_6 = (128/π)∫λ⁶log|a(λ)|dλ, a the transmission coefficient of the Zakharov–Shabat system of q, for two profiles.

---

## 9. Scope, literature

*What Theorem F adds.* For A(±2) ≠ 0 the problem N149 is now solved for all multiplicities ≤ 4 and all J ∈ 𝒥 [A2], and for all multiplicities if dj ∈ ℓ⁶. What remains for A(±2) ≠ 0 are zeros of multiplicity μ ≥ 6 and J with dj ∉ ℓ⁶. The natural class is then ℓ^{μ+2}, and by Theorem 10 of the sheet one has to add cubic corrections (Theorem 11 of the sheet for coefficients of bounded variation modulo a period). One would need the expansion of the energy to the order of H_6; Lemma 4 gives the coercivity of the expected leading part, but the intermediate terms (the form of degree 6 near the critical points and the correction to order 2 in derivatives) are not worked out. Zeros at ±2 are not covered at all: then r is not controlled by Q_A(r).
*The opposite direction* (no finite set of local conditions) is again false for the matrices covered by Theorem F, by (ii).
*Known before.* α ∈ ℓ⁴ and arbitrary multiplicities: Golinskii–Zlatoš (Constr. Approx. 26 (2007), Theorem 1.4), where the condition is the first one in (ii). For α ∈ ℓ⁶ only special cases with additional assumptions: Lukic (Constr. Approx. 38 (2013), Theorem 1.3) for the points 0, π with multiplicities 2, 1 and (S²−1)α ∈ ℓ²; Du (arXiv:2312.01323), several theorems for special points with (S−1)α ∈ ℓ³ or (S²−1)α ∈ ℓ³. The same condition as (ii) for the points 0, π with multiplicities 2, 1 is the one of Theorem 9 of the sheet. On the line: Theorem 1 of the sheet (dj ∈ ℓ⁴). New as far as I can tell: Theorem E without additional assumptions and for all multiplicities, its sharpness statement, and Theorem F for multiplicities ≥ 6.

## 10. Steps an auditor should attack hardest

1. Proposition 1, case (c2) and Lemma 1: the choice of the exponents p_i; that the terms of T_4 for m_k ≥ 2 need no main term.
2. Case (b): that in every monomial one derivative count is ≥ m_k, and that no other quartic term (in particular with 0, π) is missing.
3. Theorem E, (ii)⇒(i): the comparison lemma for truncations; (i)⇒(iii): the canonical decomposition is in ℓ⁶.
4. Lemma 3: the coefficient argument for m_1 ≠ m_2.
5. Proposition 2(a): sign of ⟨𝒢_1(α),r⟩; all terms of degree ≥ 3 of 𝒢 are only bounded, not small.
6. Theorem F, (iii)⇒(i): the uniform bounds for α^{(n)} and r^{(n)}, in particular the sup norms near the left cut; the ℓ⁶ version of the splitting.
7. Remark 2: that the pointwise correction of [A2] is not enough for m ≥ 3 (only a remark, not used).

---

## Errata after the audit (22 December 2026)

No statement and no proof step needed a change. Fixes of the hostile audit (`audit_hostile_A3.md`, Section 5), all on credits or wording:
- **F1** (Section 9). Z. Du, arXiv:2312.01323, has not only theorems for special points. His Theorem 5.9 is for every even weight P ≥ 0 with P(0) = 0 and P''(0) = 0: if α ∈ ℓ⁶ and (S−1)α ∈ ℓ³, then ∫P log w > −∞ if and only if ∏(S−e^{−iθ_k})^{m_k}α ∈ ℓ². Theorem 5.12 is the case P = 1−cos nθ (with α ∈ ℓ⁴ as a second condition). Both are contained in Theorem E.
- **F2** (Theorem E). The equivalence (ii) ⟺ (iii) is in substance known: M. Lukic, Constr. Approx. 38 (2013), Theorem 2.1; J. Breuer, B. Simon, O. Zeitouni, Duke Math. J. 167 (2018), Theorems 2.1 and 2.4.
- **F3** (sharpness). The mechanism and the threshold 1/6 are in J. Yan, arXiv:2607.26419 (text after Remark 1.3; his example has the exponent 3/20). New is the end point 1/6.
- **F4** (Section 9, one critical point). Known: m = 2 (B. Simon, A. Zlatoš, J. Approx. Theory 134 (2005), Theorem 1.4); (iii) ⟹ (i) for every m (J. Yan, Constr. Approx. 48 (2018), Theorem 4); the converse for every m is claimed by D. Piao, arXiv:2605.06722 (unrefereed).
- **F5** (Remark 1 after Theorem F). Read "so ‘dj ∈ ℓ⁶ and (ii)’ is then a characterization for all J ∈ 𝒥".
- **F6** ("Method"). The quartic terms are not bounded by ‖α‖_6 alone, but by a small multiple of the quadratic part plus a function of ‖α‖_6 (this is what Proposition 1 says).
- The status line "not yet audited" is outdated.

*Remark.* The blind reconstruction (`blind_reconstruction_A3.md`) proves the sharpness directly, for every 0 < c_0 < ½, without Theorem 10(a) of the sheet, and Lemma 4 with the larger lower bound 0.28∫|q'''|²dt+5∫|q|⁸dt.
