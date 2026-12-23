Curated by Paata Ivanisvili

# Blind reconstruction A, target `union-two-spectra-2` (problem N132)

Statements: `blind_statements_A.md`, md5 498d9e71bfc54e8707a013c8de986143. All times Pacific, 22 December 2026.

## 0. Status, files read
- **Level 1.** Read: the statements file and the common rules, nothing else of this project on the subject. `blind_hints_A.md` was **not** opened. No other file of the folder, no related target, paper or sheet, no git history.
- Start 08:01. A first version with the verdict table was saved at 08:14, the complete proofs of Sections 2–8 at 08:17, before any search of the literature. Afterwards I read all proofs once more line by line; only wording changed.
- Sections 2–8 are self-contained. They use only textbook facts (Fubini, Hölder, Jensen, Chebyshev, Paley–Zygmund, the mean value property).

## 1. Verdicts

| Statement | Verdict | Level | Route |
|---|---|---|---|
| S1 (first claims, (a), (b), (c)) | VALID | 1 | counting the arcs of the graph (Section 2) |
| S2 | VALID | 1 | induction on d; about b·log(1/ε) independent random block rotations of the variables (Section 4) |
| S3 | VALID | 1 | from S2 by exact translations in x that imitate all rotations of the phases (Section 5) |
| S4 | VALID | 1 | the same with the first J frequencies frozen, and Turán's lemma for them (Section 6) |
| S5 | VALID | 1 | disjoint union of incidence graphs of projective planes; S1 and S4 (Section 8) |
| S6 | VALID | 1 | S2 with D = n−1 after multiplication by z^{−a} (Section 4) |
| S7 (i), (ii), (iii), addition to S5 | VALID | 1 | S4 with J ≈ t^{1/(d+κ)} (Sections 7, 8) |

No correction of the statements is needed. Superfluous hypotheses are named in Section 9.

Conventions: ℕ = {1,2,…}; supp k = {j : k_j ≠ 0}; k·N = Σ_jk_jN_j; ‖x‖_ℤ is the distance from x to the nearest integer; E, P refer to Haar probability measures and to auxiliary random choices. Graphs are simple.

---

## 2. S1

For an edge uv put λ_uv = r_u+r_v. An *arc* is an ordered pair (u,v) with uv ∈ 𝓔. To it belongs the pair (λ_uv, r_u) ∈ Λ_1×Λ_2, with difference r_v. Different arcs give different pairs; there are 2|𝓔| = A|V| arcs, and deg v of them have the difference r_v.

**(2.1)** If Σ_vk_vr_v = 0 with integers |k_v| ≤ 8, then all k_v = 0. Otherwise let r_w be the largest r_v with k_v ≠ 0; then r_w ≤ 8r_w(10^{−1}+10^{−2}+…) = (8/9)r_w, a contradiction. So a sum Σk_vr_v with |k_v| ≤ 4 determines the vector (k_v).

*First claims.* e_u+e_v ≠ e_w, so Λ_1∩Λ_2 = ∅. A vector e_u−e_v ≠ 0 determines u and v, so R(Λ_2) ≤ 1. Let r = λ_ab−λ_cd ≠ 0; it determines the vector e_a+e_b−e_c−e_d. If the two edges are disjoint, the vector has two entries 1 and two entries −1, and determines both edges. If they have exactly one common vertex, say b = d, the vector is e_a−e_c with a ≠ c, and b is a common neighbour of a and c; there is at most one, because Γ has no 4-cycle. The two cases have different vectors. So R(Λ_1) ≤ 1.

*(a)* Let c(v), c(uv) be the classes of r_v and λ_uv. Call the arc (u,v) *crossing* if c(uv) ≠ c(u). For fixed v the crossing arcs (u,v) give different representations of r_v by elements of different classes, so there are at most K of them, and at most K|V| crossing arcs in total. If neither (u,v) nor (v,u) is crossing, then c(uv) = c(u) = c(v). For fixed v the arcs (u,v) of such edges give different representations of r_v inside the class c(v), so there are at most R′ of them, and at most R′|V|/2 such edges. Every other edge has a crossing arc. Hence |𝓔| ≤ R′|V|/2+K|V|, that is, A ≤ R′+2K. (The number of classes plays no role.)

*(b)* A map φ: Λ_2 → Λ_1 removes, for every u, at most the one arc (u,v) with λ_uv = φ(r_u). At least (A−1)|V| arcs remain, and they have |V| possible differences r_v > 0; so one difference has at least A−1 of them. A map φ: Λ_1 → Λ_2 removes at most one of the two arcs of every edge; at least |𝓔| = (A/2)|V| arcs remain.

*(c)* For x ∈ Λ choose j(x) with x ∈ G+s_{j(x)}. At most J² vertices v satisfy r_v = s_i−s_j for some i, j. Let v be another vertex. For an arc (u,v) with j(λ_uv) = i and j(r_u) = j the number (λ_uv−s_i)−(r_u−s_j) = r_v−s_i+s_j ≠ 0 is a difference of two elements of G, and for fixed (i,j) different u give different pairs. So there are at most R(G) such arcs for each (i,j), and deg v ≤ J²R(G). ∎

---

## 3. Four lemmas

**Lemma 1.** Let F ≢ 0 be a trigonometric polynomial on 𝕋^m of degree ≤ L in each variable, L ≥ 1, and c = 1/(4L). Then ∫|F|^{−c} ≤ 4^m‖F‖_∞^{−c}. Hence P(|F| ≤ δ) ≤ 4^m(δ/‖F‖_∞)^c for all δ > 0.

*Proof.* m = 1: |F(z)| = |q(z)| on |z| = 1 with q(z) = αΠ_{i≤s}(z−ζ_i), s ≤ 2L, and ‖F‖_∞ ≤ |α|Π(1+|ζ_i|). For every ζ ∈ ℂ there is ζ* with |ζ*| = 1 and |z−ζ|/(1+|ζ|) ≥ |z−ζ*|/6 for |z| = 1: for |ζ| ≥ 2 the left side is at least (|ζ|−1)/(|ζ|+1) ≥ 1/3; for 0 < |ζ| < 2 take ζ* = ζ/|ζ|; then |ζ−ζ*| = ||ζ|−1| ≤ |z−ζ|, so |z−ζ*| ≤ 2|z−ζ|; for ζ = 0 take ζ* = 1. By Hölder's inequality ∫(|F|/‖F‖_∞)^{−c} ≤ 6^{cs}∫|z−1|^{−cs}dμ, and cs ≤ 1/2. Since |e(x)−1| ≥ 4|x| for |x| ≤ 1/2, ∫|z−1|^{−1/2}dμ ≤ √2, and then ∫|z−1|^{−cs}dμ ≤ (√2)^{2cs} ≤ √2. So the bound is at most √6·√2 < 4.

m > 1: let |F| be maximal at (τ_1,…,τ_m). By the case m = 1, ∫|F(t_1,…,t_m)|^{−c}dt_m ≤ 4|F(t_1,…,t_{m−1},τ_m)|^{−c} for all t_1,…,t_{m−1} (the right side may be ∞). Integrate over t_{m−1} and continue; the last bound is 4^m|F(τ)|^{−c}. The second claim is Chebyshev's inequality. ∎

**Lemma 2.** Let Y_1,…,Y_n be independent and uniformly distributed on {1,…,M}, let H be a Hilbert space, and let h be an H-valued function of Y_1,…,Y_n that is a sum of functions of at most d of these variables each. Then E‖h‖⁴ ≤ (16M)^d(E‖h‖²)². Consequently P(‖h‖² ≥ ½E‖h‖²) ≥ p_1 := ¼(16M)^{−d}.

*Proof.* Induction on n; n = 0 or d = 0 is trivial. Let E_n be the expectation over Y_n, h_0 = E_nh, h_1 = h−h_0. For every value i of Y_n the function u_i = h_1|_{Y_n=i} of Y_1,…,Y_{n−1} is a sum of functions of at most d−1 variables. Let x = Re⟨h_0,h_1⟩, so E_nx = 0. Then ‖h‖⁴ = (‖h_0‖²+‖h_1‖²+2x)², and since 4x² ≤ 4‖h_0‖²‖h_1‖² and 4x‖h_1‖² ≤ 2‖h_0‖²‖h_1‖²+2‖h_1‖⁴,
E_n‖h‖⁴ ≤ ‖h_0‖⁴+8‖h_0‖²E_n‖h_1‖²+3E_n‖h_1‖⁴.
Put v = M^{−1/2}(u_1,…,u_M), an H^M-valued function of Y_1,…,Y_{n−1}. Then ‖v‖² = E_n‖h_1‖² and E_n‖h_1‖⁴ = M^{−1}Σ‖u_i‖⁴ ≤ M‖v‖⁴. With a = E‖h_0‖², b = E‖v‖² = E‖h_1‖², K = 16M, the Cauchy–Schwarz inequality and the induction hypothesis (degree d for h_0, d−1 for v),
E‖h‖⁴ ≤ K^da²+8K^{d−1/2}ab+3MK^{d−1}b² ≤ K^d(a+b)², because 8K^{−1/2} ≤ 2 and 3M ≤ K. And a+b = E‖h‖². The second claim is the Paley–Zygmund inequality. ∎

**Lemma 3 (Turán's lemma as a negative moment; the scheme of the proof is Nazarov's).** Let p ≢ 0 be a trigonometric polynomial on 𝕋 with at most n frequencies. Then ∫|p|^{−1/(2n)}dμ ≤ 5‖p‖^{−1/(2n)}.

*Proof.* (1) Let q ≢ 0 be an algebraic polynomial of degree ≤ Δ. Then ∫_{|z|=1}|zq′/q|^{1/2}dμ ≤ 3Δ^{1/2}. Indeed zq′/q = Σz/(z−ζ_i) over the zeros. For |ζ_i| ≤ 1 and |z| = 1, z/(z−ζ_i) = 1/(1−ζ_iz̄); for |ζ_i| > 1, z/(z−ζ_i) = 1−1/(1−z/ζ_i). Let there be a_1 zeros of the first and a_2 of the second kind, a_1+a_2 ≤ Δ. So zq′/q = G_1(z̄)+a_2−G_2(z), where G_1, G_2 are analytic in the unit disc with positive real part (or 0) and G_i(0) = a_i. If Re G > 0, then |arg G^{1/2}| ≤ π/4 and |G|^{1/2} ≤ √2 Re G^{1/2}; so by the mean value property on |z| = r and Fatou's lemma ∫|G|^{1/2}dμ ≤ √2 G(0)^{1/2} for real G(0) > 0. Hence the integral is at most √2a_1^{1/2}+(1+√2)a_2^{1/2} ≤ 3Δ^{1/2}.

(2) Let p = Σ_{i=1}^nc_iz^{m_i} with n ≥ 2, m_1 < … < m_n, all c_i ≠ 0; let ‖p‖_W = Σ|c_i| and Δ = m_n−m_1. Put p⁻ = Σ(m_i−m_1)c_iz^{m_i} and p⁺ = Σ(m_n−m_i)c_iz^{m_i}. Both have exactly n−1 terms, and ‖p⁻‖_W+‖p⁺‖_W = Δ‖p‖_W. Moreover p⁻/p = zq′(z)/q(z) with q = z^{−m_1}p, and p⁺/p = wq̃′(w)/q̃(w) with w = 1/z, q̃(w) = z^{−m_n}p(z); q and q̃ are algebraic polynomials of degree Δ. So one of p^±/Δ, called p_{n−1}, satisfies ‖p_{n−1}‖_W ≥ ½‖p‖_W and ∫|p_{n−1}/p|^{1/2} ≤ 3. Repeat this: p = p_n, p_{n−1},…,p_1, where p_1 is a monomial and |p_1| ≡ ‖p_1‖_W ≥ 2^{−(n−1)}‖p‖_W. With γ = 1/(2(n−1)), Hölder's inequality gives ∫|p_1/p|^γ ≤ Π_{i=2}^n(∫|p_{i−1}/p_i|^{1/2})^{1/(n−1)} ≤ 3, so ∫|p|^{−γ} ≤ 3√2‖p‖_W^{−γ} ≤ 5‖p‖^{−γ}, because ‖p‖_W ≥ ‖p‖.

(3) For smaller exponents, in particular if p has fewer than n frequencies, use that the power means increase with the exponent. For n = 1, |p| is constant. ∎

**Lemma 4 (vector values).** Let f_i be countably many scalar functions on a probability space with Σ‖f_i‖_2² = 1 and E|f_i|^{−a} ≤ A‖f_i‖_2^{−a} whenever f_i ≠ 0, where a > 0. Then E(Σ|f_i|²)^{−a/2} ≤ A.

*Proof.* Let w_i = ‖f_i‖_2², over the i with w_i > 0. The function t^{−a/2} is convex, so (Σw_i·|f_i|²/w_i)^{−a/2} ≤ Σw_i(|f_i|/√w_i)^{−a}. Take expectations. ∎

---

## 4. S2 and S6

For d ≥ 0 and a Hilbert space H let 𝒫(d;H) be the set of the functions f(z) = Σ_{k∈𝒦}c_kz^k on 𝕋ⁿ, n arbitrary, with 𝒦 ⊂ ℤⁿ finite, c_k ∈ H, |k_j| ≤ D and |supp k| ≤ d. Here ‖f‖_2² = E‖f‖_H² = Σ‖c_k‖². D is fixed.

**Proposition 5.** For every d ≥ 0 there are a ∈ (0,1] and A ≥ 1, depending only on d and D, with E‖f‖_H^{−a} ≤ A‖f‖_2^{−a} for all H and all f ∈ 𝒫(d;H), f ≢ 0. Hence P(‖f‖_H ≤ ε‖f‖_2) ≤ Aε^a for all ε > 0. For H = ℂ this is **S2**.

*Proof.* By Lemma 4, applied to the coordinates of f in an orthonormal basis of the span of the c_k, it is enough to treat H = ℂ. We use induction on d. For d = 0, f is constant. Let d ≥ 1, and let a_0, A_0 be the constants for d−1. Let f = Σc_kz^k ∈ 𝒫(d;ℂ) and v = Σ_{k≠0}|c_k|² > 0.

**Claim (4.1).** P(|f| ≤ ε√v) ≤ A′ε^{a′} for 0 < ε ≤ 1, with A′, a′ > 0 depending only on d, D.

*Set-up.* Let M = 2D+1. For σ: {1,…,n} → {1,…,M} and t ∈ (ℝ/2πℤ)^M let R_{σ,t}z = (e^{it_{σ(j)}}z_j)_{j≤n}, and
X_σ(z) = ∫|f(R_{σ,t}z)|²dt (normalized Haar measure).
Let σ be random, with independent uniformly distributed values σ(1),…,σ(n).

*(α) A lower bound for E_σX_σ(z) by a function with fewer variables.* There are c_1, c_2 > 0, depending only on d, D, and G ∈ 𝒫(d−1;ℓ²), depending on f, with ‖G‖_2² ≥ c_2v and
E_σX_σ(z) ≥ c_1‖G(z)‖² for **every** z ∈ 𝕋ⁿ.

Fix z. For every σ the function t ↦ f(R_{σ,t}z) is a trigonometric polynomial of degree ≤ dD in each of the M variables, because the exponent of e^{it_i} in the term k is Σ_{σ(j)=i}k_j. So it has at most (2dD+1)^M coefficients, and |f(R_{σ,t*}z)|² ≤ (2dD+1)^MX_σ(z) for every point t*. We take t*_i = 2πi/(2D+2), i = 1,…,M, and put h(σ) = f(R_{σ,t*}z) = Σ_kc_kz^kΠ_{j∈supp k}e^{ik_jt*_{σ(j)}}. The functions φ_j = E[h|σ(j)]−E h, j ≤ n, are pairwise orthogonal, and h−Σφ_j is orthogonal to all of them; so E_σ|h|² ≥ Σ_jE|φ_j|².

For 0 < |κ| ≤ D we have Σ_{i=0}^{M}e^{2πiκi/(2D+2)} = 0, so the mean of e^{iκt*_i} over i = 1,…,M is −1/M. Therefore, if σ(j) = i,
φ_j = q_j(t*_i)−q̄_j, where q_j(s) = Σ_{0<|κ|≤D}b_{j,κ}e^{iκs}, b_{j,κ} = Σ_{k: k_j=κ}(−1/M)^{|supp k|−1}c_kz^k, q̄_j = M^{−1}Σ_{i=1}^Mq_j(t*_i)
(the terms with k_j = 0 cancel). Let β = Σ_κ|b_{j,κ}|² and t*_0 = 0. The numbers κ are distinct and nonzero modulo 2D+2, so Σ_{i=0}^M|q_j(t*_i)|² = (M+1)β and Σ_{i=0}^Mq_j(t*_i) = 0. Hence
E|φ_j|² = M^{−1}((M+1)β−|q_j(0)|²)−M^{−2}|q_j(0)|² = ((M+1)/M)(β−|q_j(0)|²/M) ≥ ((M+1)/M²)β ≥ β/M,
because |q_j(0)|² ≤ 2Dβ = (M−1)β.

Since |z_j| = 1, |b_{j,κ}| = |g_{j,κ}(z)| with g_{j,κ}(z) = z_j^{−κ}b_{j,κ} = Σ_{k: k_j=κ}(−1/M)^{|supp k|−1}c_kΠ_{l≠j}z_l^{k_l}. Every term of g_{j,κ} contains at most d−1 variables. So G = (g_{j,κ})_{j,κ} ∈ 𝒫(d−1;ℓ²), the inequality of (α) holds with c_1 = M^{−1}(2dD+1)^{−M}, and
‖G‖_2² = Σ_{k≠0}|supp k|·M^{−2(|supp k|−1)}|c_k|² ≥ c_2v, c_2 = M^{−2(d−1)}.

*(β)* For fixed z, σ ↦ f(R_{σ,·}z) is an L²(dt)-valued function of σ(1),…,σ(n), a sum of functions of at most d of these variables, and X_σ(z) is the square of its norm. By Lemma 2, P_σ(X_σ(z) ≥ ½E_σX_σ(z)) ≥ p_1 for every z.

*(γ) Many independent rotations.* Let B ≥ 0 be an integer, let σ^{(1)},…,σ^{(B)} and t^{(1)},…,t^{(B)} be independent copies of σ and t, independent of z, and let z′ = R_{σ^{(1)},t^{(1)}}⋯R_{σ^{(B)},t^{(B)}}z. For fixed σ's and t's the map z ↦ z′ is a rotation of 𝕋ⁿ, so P(|f(z)| ≤ δ) = P(|f(z′)| ≤ δ). Now fix z and the σ's. As a function of (t^{(1)},…,t^{(B)}) ∈ 𝕋^{MB}, F := f(z′) is a trigonometric polynomial of degree ≤ dD in each variable. Putting all t^{(b′)} with b′ ≠ b equal to 0 we see that ‖F‖_∞² ≥ X_{σ^{(b)}}(z) for every b. By (α), (β) and independence, for every z
P_σ(‖F‖_∞² < ½c_1‖G(z)‖²) ≤ (1−p_1)^B.
Let 0 < ε ≤ 1 and c = 1/(4dD). If ‖G(z)‖² ≥ εc_2v and ‖F‖_∞² ≥ ½c_1‖G(z)‖², then P_t(|F| ≤ ε√v) ≤ 4^{MB}(2ε/(c_1c_2))^{c/2} by Lemma 1. Therefore
P(|f| ≤ ε√v) ≤ (1−p_1)^B+P(‖G‖² ≤ εc_2v)+4^{MB}(2ε/(c_1c_2))^{c/2}.
The second term is at most A_0ε^{a_0/2}, by the induction hypothesis and ‖G‖_2² ≥ c_2v. Let b > 0 be such that b·M·log 4 = c/4, and B = ⌊b·log(1/ε)⌋. Then 4^{MB} ≤ ε^{−c/4}, and (1−p_1)^B ≤ (1−p_1)^{−1}ε^{b·log(1/(1−p_1))}. This proves (4.1) with a′ = min{b·log(1/(1−p_1)), a_0/2, c/4}.

*The constant term.* Let ‖f‖_2 = 1, so |c_0|² = 1−v. We show P(|f| ≤ ε) ≤ A″ε^{a″} for 0 < ε ≤ 1; we may assume ε ≤ 1/4. If v ≥ 1/2, this is (4.1) with √2ε in place of ε. Let v < 1/2. Then |f| ≤ ε implies |f−c_0| ≥ |c_0|−ε > 0.45, so P(|f| ≤ ε) ≤ 5v by Chebyshev's inequality. If v ≤ ε, this is at most 5ε. If v > ε, then ε ≤ √ε·√v and P(|f| ≤ ε) ≤ A′ε^{a′/2} by (4.1). (If v = 0, |f| = 1.)

*Conclusion.* With a = a″/2, E|f|^{−a} ≤ 1+∫_1^∞P(|f| ≤ s^{−1/a})ds ≤ 1+A″∫_1^∞s^{−2}ds = 1+A″. ∎

**S6.** If n = 1, f is constant. Let n ≥ 2. The function z^{−a}f(z) has the frequencies k−a, with |k_j−a_j| ≤ n−1 and at most d nonzero coordinates, and the same modulus as f. By S2 with D = n−1 there is δ > 0, depending only on n, d, p, with P(|f| ≤ δ‖f‖) ≤ p/2. So ∫_E|f|²dP ≥ δ²‖f‖²(P(E)−p/2) ≥ (δ²p/2)‖f‖². ∎

---

## 5. Translations that imitate rotations; S3

**Lemma 6.** Let 0 ≤ J < n, ρ ≥ 2, and let N_1 < … < N_n be positive integers with N_{j+1} ≥ ρN_j for max(J,1) ≤ j < n. For every θ = (θ_{J+1},…,θ_n) ∈ [0,1)^{n−J} there is a real number y = y(θ), a Borel function of θ, such that ‖N_jy‖_ℤ ≤ 1/(2(ρ−1)) for 1 ≤ j ≤ J and ‖N_jy−θ_j‖_ℤ ≤ 1/(2(ρ−1)) for J < j ≤ n.

*Proof.* Let y_J = 0. For j = J+1,…,n let δ_j be the number in (−1/(2N_j),1/(2N_j)] with N_j(y_{j−1}+δ_j) ≡ θ_j mod 1, and y_j = y_{j−1}+δ_j. Let y = y_n. For j > J, N_jy ≡ θ_j+N_jΣ_{i>j}δ_i, and |N_jΣ_{i>j}δ_i| ≤ ½Σ_{l≥1}ρ^{−l} = 1/(2(ρ−1)). For 1 ≤ j ≤ J, |N_jy| ≤ N_JΣ_{i>J}|δ_i|, which has the same bound. ∎

**Proposition 7.** Let J, ρ, N be as in Lemma 6 (J < n), s ∈ ℤ, and f(x) = e(sx)Σ_{k∈𝒦}c_ke((k·N)x) with 𝒦 ⊂ ℤⁿ finite, |k_j| ≤ D, |supp k| ≤ d, Σ|c_k|² = 1, and with distinct numbers k·N, k ∈ 𝒦. Write k = (κ,k′) with κ = (k_1,…,k_J), k′ = (k_{J+1},…,k_n), and put
P_{k′}(x) = Σ_{κ:(κ,k′)∈𝒦}c_{(κ,k′)}e((κ_1N_1+…+κ_JN_J)x), W(x) = Σ_{k′}|P_{k′}(x)|².
Then ∫W dμ = 1, and for all ε, η ∈ (0,1]
μ(|f| ≤ ε) ≤ μ(W < η²)+A(2ε/η)^a+(πdD/((ρ−1)ε))², (5.1)
with a, A from Proposition 5. For J = 0 we have W ≡ 1.

*Proof.* For fixed k′ the frequencies of P_{k′} are distinct, so ∫W = Σ|c_k|² = 1. We may assume s = 0. For θ ∈ [0,1)^{n−J} let y = y(θ) and
F_x(θ) = Σ_kc_ke((k·N)x)e(k_{J+1}θ_{J+1}+…+k_nθ_n) = Σ_{k′}e(k′·θ)·e((k_{J+1}N_{J+1}+…+k_nN_n)x)P_{k′}(x).
Since |e(u)−e(u′)| ≤ 2π‖u−u′‖_ℤ, Lemma 6 gives |e((k·N)y)−e(k′·θ)| ≤ 2πdD/(2(ρ−1)). The numbers k·N are distinct, so for every θ, by Parseval's identity,
∫|f(x+y(θ))−F_x(θ)|²dμ(x) = Σ_k|c_k|²|e((k·N)y(θ))−e(k′·θ)|² ≤ (πdD/(ρ−1))².
For every θ the translation x ↦ x+y(θ) preserves μ. So, with θ uniformly distributed,
μ(|f| ≤ ε) = (μ×P)(|f(x+y(θ))| ≤ ε) ≤ (μ×P)(|F_x(θ)| ≤ 2ε)+(πdD/((ρ−1)ε))².
For fixed x the function θ ↦ F_x(θ) belongs to 𝒫(d;ℂ), and its L²-norm squared is W(x). If W(x) ≥ η², Proposition 5 gives P_θ(|F_x| ≤ 2ε) ≤ A(2ε/η)^a. ∎

**(5.2)** *From small values to C(E,Λ).* Let Λ ⊂ ℤ, 0 < m ≤ 1 and ε > 0 be such that μ(|f| ≤ ε) ≤ m/2 for all trigonometric polynomials f with spec f ⊂ Λ and ‖f‖ = 1. Then C(E,Λ) ≤ 2/(mε²) for all E with μ(E) ≥ m. Indeed ∫_E|f|² ≥ ε²(μ(E)−m/2) ≥ ε²m/2 for these f, and the partial sums of the Fourier series carry the inequality over to all f ∈ L² with spec f ⊂ Λ.

**S3.** Let Λ ⊂ s+Σ_{d,D}(N). For every λ ∈ Λ choose one k(λ) with λ = s+k(λ)·N as in the definition of Σ_{d,D}(N). Every normalized trigonometric polynomial with spectrum in Λ has the form required in Proposition 7, for some n. With J = 0, η = 1, ρ = Q:
μ(|f| ≤ ε) ≤ A(2ε)^a+(πdD/((Q−1)ε))².
Choose ε = ε(d,D,m) with A(2ε)^a ≤ m/4, then Q = Q(d,D,m) ≥ 2 such that the last term is at most m/4, and use (5.2): F = 2/(mε²). ∎

---

## 6. S4

For J ≥ 1 let ρ_J = inf_{j≥J}N_{j+1}/N_j, and let n_J be the number of κ ∈ ℤ^J with |κ_j| ≤ D and at most d nonzero coordinates. Every such κ is given by d entries from a set of 2DJ+1 elements ("none", or a position with a value), so n_J ≤ (2DJ+1)^d ≤ (3DJ)^d.

In Proposition 7 every P_{k′} has at most n_J frequencies. By Lemma 3 and Lemma 4, with exponent 1/(2n_J), ∫W^{−1/(4n_J)}dμ ≤ 5, so μ(W < η²) ≤ 5η^{1/(2n_J)}. Hence, if ρ_J ≥ 2, for all normalized trigonometric polynomials f with spec f ⊂ s+Σ_{d,D}(N), and ε, η ∈ (0,1],
μ(|f| ≤ ε) ≤ 5η^{1/(2n_J)}+A(2ε/η)^a+(πdD/((ρ_J−1)ε))². (6.1)
(Frequencies k(λ) are chosen as in S3; n is taken larger than J.)

**S4.** Let ω_J = inf_{j≥J}log(N_{j+1}/N_j)/j^d; ω_J → ∞ and ρ_J ≥ exp(ω_JJ^d). Given m ∈ (0,1], choose δ ∈ (0,1] with Aδ^a ≤ m/8, put L = 40/m, and for J ≥ 1 put η_J = L^{−2n_J}, ε_J = δη_J/2. The first two terms of (6.1) are at most m/8 each. The third one is at most m/4 if ρ_J−1 ≥ 2πdD/(√m·ε_J) = (4πdD/(δ√m))·L^{2n_J}. The logarithm of the right side is at most C(d,D,m)·J^d, so the condition holds for some J = J(m), because ω_J → ∞. By (5.2), C(E,Λ) ≤ F(m) := 2/(mε_J²) with J = J(m). ∎

---

## 7. S7

*(i)* Let first f be a trigonometric polynomial. Constants C, c > 0 depend only on d, D, κ_0, κ. We may assume t ≥ 1. Put ε = e^{−t}, η = e^{−t/2}, J = ⌈(2t/κ_0)^{1/(d+κ)}⌉ ≥ 1. By hypothesis log ρ_J ≥ κ_0J^{d+κ} ≥ 2t ≥ 2, so ρ_J−1 ≥ ½ρ_J ≥ ½e^{2t}. In (6.1) the third term is at most (2πdD)²e^{−2t}, and the second one is at most Ce^{−at/2}. Since t ≥ 1, J ≤ Ct^{1/(d+κ)} and n_J ≤ (3DJ)^d ≤ Ct^{d/(d+κ)}; so the first term is 5exp(−t/(4n_J)) ≤ 5exp(−ct^{κ/(d+κ)}). As κ/(d+κ) < 1, the sum is at most C·exp(−ct^{κ/(d+κ)}).

For general f with ‖f‖ = 1 let f_M be the normalized partial sums of its Fourier series. Then μ(|f| ≤ e^{−t}) ≤ μ(|f_M| ≤ 2e^{−t})+μ(|f−f_M| > e^{−t}), and the last term tends to 0. So the bound holds with t−log 2 in place of t, and (i) follows with other constants.

*(ii)* Let α = κ/(d+κ) and choose t by C·exp(−ct^α) = μ(E)/2 (C ≥ 1), that is, t = (c^{−1}log(2C/μ(E)))^{1/α}. Then ∫_E|f|² ≥ e^{−2t}μ(E)/2 for all normalized f with spec f ⊂ Λ. So C(E,Λ) ≤ (2/μ(E))e^{2t}, and 2t = 2c^{−1/α}log^{1/α}(2C/μ(E)) ≤ C′log^{(d+κ)/κ}(C′/μ(E)) with C′ = max(2C, 2c^{−1/α}).

*(iii)* log(1+1/|f|) ≤ log 2+T with T = max(0, log(1/|f|)), and μ(T ≥ t) ≤ C·exp(−ct^α) for t > 0. So ∫log^p(1+1/|f|)dμ is bounded by a constant that depends only on p, C, c, α. ∎

---

## 8. S5 and its addition

For a prime q let Γ_q be the incidence graph of the points and lines of the projective plane over 𝔽_q. It is bipartite and (q+1)-regular, has 2(q²+q+1) vertices, and has no 4-cycle, because two points lie on exactly one common line. Let Γ be the disjoint union of all Γ_q and let v_1, v_2, … be its vertices. Put N_1 = 1, N_{j+1} = ⌈exp(e^j)⌉N_j, r_{v_j} = N_j, and define Λ_2 = {N_j} and Λ_1 = {N_i+N_j : v_iv_j is an edge} as in S1. The ratios N_{j+1}/N_j are at least 16. The proof of the first claims in S1 uses only relations between finitely many vertices, and Γ has no 4-cycle; so Λ_1∩Λ_2 = ∅ and R(Λ_1) = R(Λ_2) = 1 (both sets are infinite, so R ≥ 1). Λ_2 is lacunary.

*(i)* Let Λ_1^q, Λ_2^q be the parts of Λ_1, Λ_2 that belong to Γ_q; S1 applies to them with A = q+1.
- A partition of Λ_1∪Λ_2 with the properties in S1(a) induces one of Λ_1^q∪Λ_2^q with the same R′, K. So q+1 ≤ R′+2K for all q, a contradiction.
- Given φ: Λ_2 → Λ_1 or φ: Λ_1 → Λ_2, count only the arcs of Γ_q. As in the proof of S1(b), φ removes at most |V(Γ_q)|, respectively |𝓔(Γ_q)|, of them (values of φ outside Λ_1^q, Λ_2^q remove none). So some r ≠ 0 has at least q, respectively (q+1)/2, pairs. Let q → ∞.
- If Λ_1∪Λ_2 is contained in J translates of G and R(G) ≤ R′, then by S1(c) all but at most J² of the 2(q²+q+1) vertices of Γ_q have degree q+1 ≤ J²R′, for every q; this is false for large q.

*(ii)* Λ_1∪Λ_2 ⊂ Σ_{2,1}(N), N_{j+1} ≥ 4N_j and log(N_{j+1}/N_j)/j² → ∞. So S4 with d = 2, D = 1, s = 0 gives (ii).

*Addition.* For every κ > 0, log(N_{j+1}/N_j) ≥ e^j ≥ κ_0j^{2+κ} for all j ≥ 1 with κ_0 = min_je^jj^{−2−κ} > 0. So S7(ii) applies with d = 2, D = 1 and every κ > 0, for the same two sets; its exponent is (2+κ)/κ = 1+2/κ. ∎

---

## 9. Remarks on the statements
1. In S4 and S7 the hypothesis N_{j+1} ≥ (2D+2)N_j is not needed. It makes the representation λ = s+k·N unique, but the proofs only use one chosen representation of each λ. (In S7, ρ_J ≥ e^{2t} ≥ e² follows from the growth condition alone.)
2. In S3 and S4 the bound is uniform in s, in Λ and in the number of frequencies. The only place where the number of frequencies enters is Lemma 3, for the frozen part, with n_J ≤ (3DJ)^d. This is the source of the exponent d in the growth condition.
3. S1 is meant for simple graphs. In S1(b), if 𝓔 = ∅, there is no map Λ_2 → Λ_1, and the second claim is trivial.
4. The exponent c in S2 must depend on D: for f = (1+z)^{2D}z^{−D}, normalized, P(|f| ≤ ε) is of order ε^{1/(2D)}.
5. S2 cannot be replaced by a comparison with Gaussian variables at a fixed scale: the bound is needed for all ε, also far below the size of the terms of order ≥ 2. This is why (γ) uses a number of rotations that grows with log(1/ε).

## 10. Numerical checks (`code_blind_A/`, evidence only)
- `s1.py`: exact integer arithmetic on the incidence graphs of the projective planes of order 2, 3, 5 and on a random graph without 4-cycles. R(Λ_1) = R(Λ_2) = 1. The smallest R′+2K found by local search equals A for the planes; adversarial maps φ; random covers by 2 and 3 translates. No violation.
- `s2.py`: the inequality E|φ_j|² ≥ β/M summed over j, for random f (d ≤ 3, D ≤ 2), also with tiny terms of order ≥ 2; the fourth moments of Lemma 2; Lemma 3 for up to 17 frequencies, up to 2000 as degree, including (1+z)^{n−1} (largest value 1.7, the lemma has 5); small values of explicit and random f; S3 for N_j = Q^{j−1}, Q = 4, 10, 100, and Proposition 7 with two frozen frequencies 1, 3: the distributions of |f(x)| and of the function of independent phases agree within the sampling error.

## 11. Literature
Searched after the proofs were saved, 08:18–08:20 PT, seven searches; no result came from this project. I read the displayed theorems and extracts, not the complete papers. The originals of Mikheev and of Nazarov were not opened.
- **S2 for sums Σa_jz_j (d = 1, only the powers z_j)** is known, also for vectors a_j and with negative moments: D. C. Ullrich, Bull. Amer. Math. Soc. 18 (1988), 52–54, and Israel J. Math. 62 (1988), 56–62; S. Yu. Favorov, Studia Math. 130 (1998), 101–107. Ullrich notes the logarithmic form also for sums over independent copies, Σx_{j,k}z_jz′_k. Sharp constants for negative moments of Σa_jz_j: arXiv:2512.09077.
- **S2 in general** (one set of variables, exponents of both signs, powers up to D, constant term) was not found. Nearest: Carbery–Wright, and Nazarov–Sodin–Volberg, arXiv:math/0108212 and math/0108213 (polynomials on convex bodies, analytic functions in a ball of ℂⁿ); arXiv:1605.00162 and arXiv:2108.04268 (polynomials in log-concave vectors, independent coordinates); arXiv:2305.10828 (maximum norms on 𝕋ⁿ).
- **S3–S5 for one fixed E.** That C(E,Λ) < ∞ for every E of positive measure is known for all Λ(p)-sets with p > 2 (Mikheev 1975, quoted by K. E. Hare, Colloq. Math. 56 (1988), 367–381, who extends it in Theorem A). By Rudin's theorems (R(Λ) < ∞ implies Λ(4); finite unions of Λ(4)-sets are Λ(4)-sets) this covers the union Λ_1∪Λ_2 in S5. There the constant depends on E. So the point of S3–S5 and S7 is that the bound depends on μ(E) only.
- **Bounds that depend only on μ(E).** For R(Λ) < ∞ this is Nazarov's theorem (Zap. Nauchn. Sem. POMI 201 (1992) and Algebra i Analiz 5 (1993), as quoted in J. Math. Anal. Appl. 2003, doi 10.1016/j.jmaa.2003.09.015). For Σ_{d,D}(N) with d ≥ 2, or for unions as in S5, nothing was found.
- Lemma 3 is a weak form of Nazarov's version of Turán's lemma. I knew its scheme of proof (lowering the number of terms with the logarithmic derivative) from the literature.

Verdict on novelty: S2 in general, and the uniform bounds in S3–S5 and S7, are new as far as I can tell from this short search.
