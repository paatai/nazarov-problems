Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): a Turán-type inequality across a gap in the middle of an interval

Tuesday 22 December 2026. First version with complete proofs of all statements: 01:02 PT. Sections 1-7 in the present, shorter form: 01:25 PT. Level 1: only `blind_statements_A.md` and the rules file were read; no other file of this folder was opened or listed, no history, no search in the repository. The literature search (Section 9) began at 01:08 PT, after the first complete version; the reworking of Section 2 and the example of Section 5 came after it, but use nothing from it.

## 0. Verdicts

| Statement | Verdict | Proof |
|---|---|---|
| Theorem 1 | **VALID**, even with √n in place of the factor n | §3; without any imported theorem §6 |
| Corollary 1 | **VALID**, even with √n in place of n | §3 |
| Theorem 2 | **VALID**, even with √K in place of √(nK) | §2 |
| Corollary 3 | **VALID**, even with √(n/η) in place of n/√η | §4 |
| Proposition 4 | **VALID after a correction of the wording**: f ≢ 0 must be required (f = 0 satisfies the printed statement), and 0 < ε < 1. Stronger form with an explicit f: ε = 0 and the lower bound ½exp(π(n−1)a/(1+a)) | §5 |

Route in one line: a polynomial P = Σp_kT_k that vanishes at the points cosh(λ_j/K) and has p_j = 0 for j ∈ J is P = κD, where κ ≥ 0 is the diagonal of the reproducing kernel of the polynomials vanishing at these points, and D is the κ-orthogonal projection of 1 off span{T_j : j ∈ J}; the size of D is controlled by the measurable Turán lemma for 2|J|+1 integer frequencies.

## 1. Notation, reduction, imported theorem

𝕋 = ℝ/2πℤ with the probability measure m = dθ/2π. If u is a polynomial, ∫u dm means ∫u(cos θ)dm(θ), and ⟨u,v⟩ = ∫u·conj(v) dm. T_k is the Chebyshev polynomial: T_k(cos θ) = cos kθ, T_k(cosh z) = cosh kz for z ∈ ℂ. The functions 1, √2T_1, √2T_2, … are orthonormal. So for P = Σ_{k=0}^dp_kT_k

    p_0 = ∫P dm,   p_k = 2∫PT_k dm (k ≥ 1),   ∫|P|² dm = |p_0|²+½Σ_{k≥1}|p_k|².

**Reduction.** Let g(x) = ½(f(x)+f(−x)) = Σ_jb_j cosh(λ_jx). Then g(0) = f(0), |g(x)| ≤ max(|f(x)|,|f(−x)|), and g(k/K) = Σ_jb_jT_k(w_j) with w_j = cosh(λ_j/K) ∈ ℂ. So for every polynomial P = Σ_{k=0}^Kp_kT_k with P(w_1) = … = P(w_n) = 0

    0 = Σ_jb_jP(w_j) = p_0f(0)+Σ_{k=1}^Kp_kg(k/K).                                          (1)

**Theorem N (Nazarov's Turán-type lemma).** There is an absolute constant A ≥ 1 with the following property. Let q(θ) = Σ_{k=1}^Mc_ke^{iν_kθ} with c_k ∈ ℂ and different integers ν_k, and let S ⊂ 𝕋 be measurable, m(S) > 0. Then Σ|c_k| ≤ (A/m(S))^{M−1} sup_S|q|.

*Source, checked.* F. L. Nazarov, Local estimates for exponential polynomials and their applications to inequalities of the uncertainty principle type, Algebra i Analiz 5 (1993), no. 4, 3-66 (Russian; English translation St. Petersburg Math. J. 5 (1994), 663-717), Theorem 1.4 on p. 14: normalized measure on 𝕋, arbitrary complex coefficients, m_1 < … < m_n in ℤ, E measurable, constant 16e/π ≤ 14. I read and checked its complete proof (Lemma 1.2 on pp. 11-13, a weak-type estimate for P′/P on the circle, and pp. 14-15) and found no gap. This is the only imported theorem in §§2-5, and §6 avoids it in Theorem 1 and Corollary 1.

## 2. Theorem 2

**Theorem 2⁺.** Let n ≥ 1, K ≥ 8n, J ⊂ {1,…,K−8n+2}, and f, g as above. Then

    |f(0)|² ≤ 128·(8A)^{4|J|}·Σ_{k∈{1,…,K}∖J}|g(k/K)|² .

The sum is at most K·max², and √128 < 64 ≤ (8A)². So |f(0)| ≤ C_2√K·C_2^{|J|}·max_{k∈{1..K}∖J}max(|f(k/K)|,|f(−k/K)|) with C_2 := (8A)², which is stronger than Theorem 2.

*Proof.* **(a) The weight κ.** Let 𝒫 be the 4n-dimensional space of polynomials of degree ≤ 4n−1 and W = {C ∈ 𝒫 : C(w_j) = 0 for all j}. Then d := dim W ≥ 4n−n = 3n. Let φ_1,…,φ_d be an orthonormal basis of W, let φ_i* be the polynomial with the conjugate coefficients (so φ_i* = conj φ_i on ℝ), and κ = Σ_iφ_iφ_i*. Then κ is a polynomial of degree ≤ 8n−2 and κ(w_j) = 0 for all j. On [−1,1] we have κ = Σ|φ_i|² ≥ 0, and κ(w) is the maximum of |u(w)|² over the unit ball of W, hence at most the same maximum for 𝒫:

    0 ≤ κ(w) ≤ 1+2Σ_{k=1}^{4n−1}T_k(w)² ≤ 8n−1 on [−1,1],      ∫κ dm = d ≥ 3n.              (2)

**(b) The polynomial D.** κ ≢ 0 has finitely many zeros, so (u,v)_κ = ∫κuv dm is an inner product on real polynomials. Let D be the (·,·)_κ-orthogonal projection of 1 to the complement of span_ℝ{T_j : j ∈ J}. So D = 1−Σ_{j∈J}q_jT_j with real q_j, deg D ≤ max J ≤ K−8n+2 (D = 1 if J = ∅), and

    ∫κDT_j dm = 0 (j ∈ J),      δ := ∫κD² dm = ∫κD dm > 0 .

**(c) The polynomial P = κD = Σp_kT_k.** Its degree is ≤ (8n−2)+(K−8n+2) = K. P(w_j) = κ(w_j)D(w_j) = 0. By (b), p_j = 0 for j ∈ J and p_0 = δ. By (2), ½Σ_{k≥1}p_k² ≤ ∫κ²D² dm ≤ (8n−1)δ. So (1) and the Cauchy-Schwarz inequality give δ|f(0)| ≤ (2(8n−1)δ)^{1/2}(Σ_{k∈{1..K}∖J}|g(k/K)|²)^{1/2}, i.e.

    |f(0)|² ≤ (16n/δ)·Σ_{k∈{1,…,K}∖J}|g(k/K)|² .                                             (3)

**(d) The lower bound δ ≥ (n/8)(8A)^{−4h}, h = |J|.** Let G = {θ : κ(cos θ) ≥ n}. By (2), 3n ≤ ∫κ dm ≤ n+8n·m(G), so m(G) ≥ 1/4. If h = 0, then δ = d ≥ 3n. Let h ≥ 1, q(θ) = D(cos θ) = 1−Σ_{j∈J}q_j cos jθ, τ = (8A)^{−2h} and S = {θ : |q(θ)| ≤ τ}. The function q has at most 2h+1 frequencies, all of them integers, and its constant coefficient is 1. If m(S) > 1/8, then Theorem N gives 1 ≤ (A/m(S))^{2h}τ < (8A)^{2h}τ = 1, a contradiction. So m(S) ≤ 1/8, m(G∖S) ≥ 1/8, and δ ≥ ∫_{G∖S}κq² dm ≥ nτ²/8. With (3) this proves the theorem. ∎

## 3. Theorem 1 and Corollary 1

**Theorem 1.** Let K = 16n and J = {k ∈ ℕ : 1 ≤ k < aK}. As a ≤ ½, max J < 8n ≤ K−8n+2, and |J| < aK = 16na. If k ∈ {1,…,K}∖J, then a ≤ k/K ≤ 1. By §2, |f(0)| ≤ C_2·4√n·C_2^{16na}·max_{E_a}|f|. So with C_1 = max(4C_2, 16 log C_2)

    |f(0)| ≤ C_1√n·e^{C_1na}·max_{E_a}|f|      (0 < a ≤ ½). ∎

**Corollary 1.** Let a′ = a/(1+a) ∈ (0,½] and F(x) = f((1+a)x), a sum of the same form. If a′ ≤ |x| ≤ 1, then a ≤ |(1+a)x| ≤ 1+a. Theorem 1 for F and a′ ≤ a gives the claim with the same C_1 (again with √n). ∎

*The restriction a ≤ ½ is natural:* for a → 1 the constant tends to infinity for every n ≥ 3 (§5), so a ≤ 1−c is needed.

## 4. Corollary 3

Let K = ⌈16n/η⌉ ≤ 17n/η. For s ∈ [1−η/2,1] let J(s) be the set of k ∈ {1,…,K} with sk/K ∈ E or −sk/K ∈ E.

*Admissible.* If k ∈ J(s), then sk/K ≤ 1−η, so k ≤ K(1−η)/(1−η/2) ≤ K(1−η/2) ≤ K−8n, because (1−η/2)² ≥ 1−η and ηK/2 ≥ 8n.

*There is s with |J(s)| ≤ 1/η+6K|E|.* Let Ẽ = {x ∈ (0,1] : x ∈ E or −x ∈ E}; |Ẽ| ≤ |E|. Let s be uniformly distributed in [1−η/2,1]. At most 1/η indices satisfy k ≤ 1/η. For the others

    Σ_{1/η<k≤K}Prob(k ∈ J(s)) = Σ_{1/η<k≤K}(2/η)(K/k)|Ẽ∩[(1−η/2)k/K, k/K]| = (2/η)∫_Ẽ Σ_{k∈A(x)}(K/k) dx,

where A(x) is the set of integers k > 1/η with Kx ≤ k ≤ Kx/(1−η/2). If A(x) is not empty, then 1/η < k ≤ 2Kx, so 1 < 2ηKx, and |A(x)| ≤ Kx·(η/2)/(1−η/2)+1 ≤ ηKx+1 ≤ 3ηKx, while K/k ≤ 1/x. So the inner sum is ≤ 3ηK, the expectation of |J(s)| is ≤ 1/η+6K|Ẽ|, and some s does not exceed it.

*Conclusion.* For this s apply §2 to x ↦ f(sx) and J(s). The points ±sk/K, k ∉ J(s), lie in [−1,1]∖E, and 1/η+6K|E| ≤ (1+102n|E|)/η. So

    |f(0)| ≤ √17·C_2·√(n/η)·exp((log C_2)(1+102n|E|)/η)·sup_{[−1,1]∖E}|f| ,

which gives the claim with C_3 = max(√17C_2, 102 log C_2), as √(n/η) ≤ n/√η. ∎

## 5. Proposition 4

*Correction of the wording.* f = 0 satisfies both printed inequalities, so the statement must ask for f ≢ 0; then max_{E_a}|f| > 0, because f is real analytic. For ε > 1 and f ≢ 0 the second inequality is false, so let 0 < ε < 1. The following exact example shows more: ε = 0 is possible.

**Proposition 4⁺.** Let n = 2m+1, a ∈ (0,1), c = 2π/(1+a), α = ca = 2πa/(1+a) ∈ (0,π) and

    f(x) = T_m((2cos cx+1−cos α)/(1+cos α)).

f is a linear combination of the n functions e^{ilcx}, |l| ≤ m, max_{E_a}|f| = 1, and

    f(0) ≥ T_m((1+a²)/(1−a²)) ≥ ½e^{(n−1)a},      f(0) ≥ ½exp(π(n−1)a/(1+a)) .

*Proof.* The first claim is clear. We have c = 2π−α, so for a ≤ |x| ≤ 1 the number c|x| runs through [α,2π−α], cos cx runs through [−1,cos α], and the argument of T_m runs through [−1,1]. So max_{E_a}|f| = 1. At x = 0 the argument is (3−cos α)/(1+cos α) = 1+2t² with t = tan(α/2) = tan(πa/(1+a)).

As sin πs ≥ 2s on [0,½], sin(α/2) = sin(πa/(1+a)) ≥ 2a/(1+a) ≥ a. So t² = sin²(α/2)/(1−sin²(α/2)) ≥ a²/(1−a²), and 1+2t² ≥ 1+2a²/(1−a²) = (1+a²)/(1−a²). T_m is nondecreasing on [1,∞), so f(0) ≥ T_m((1+a²)/(1−a²)). Let (1+a²)/(1−a²) = cosh u, u ≥ 0. Then sinh u = 2a/(1−a²), e^u = (1+a)/(1−a), u = 2artanh(a) ≥ 2a, and T_m(cosh u) = cosh mu ≥ ½e^{2ma} = ½e^{(n−1)a}.

Let t = sinh v, v ≥ 0. Then 1+2t² = cosh 2v and f(0) = cosh 2mv. On [0,π/2) we have (cosh x cos x)′ = cosh x cos x(tanh x−tan x) ≤ 0, so cosh x ≤ sec x ≤ sec² x and sinh x ≤ tan x. Hence v ≥ α/2 and f(0) ≥ ½e^{mα}. ∎

*The last sentence of the proposition.* If |f(0)| ≤ C n^Ce^{φ(n,a)}max_{E_a}|f| for all f, then φ(n,a) ≥ π(n−1)a/(1+a)−log(2Cn^C) for odd n. So φ(n,a) = o(na) is impossible along every sequence with na/log n → ∞, for instance for fixed a and n → ∞; every admissible C_1 in Theorem 1 is ≥ π. In the normalization of Corollary 1 the exponent becomes π(n−1)a/(1+2a).

(The printed form, with polynomials, can also be proved directly: p(x) = T_m((1+a²−2x²)/(1−a²)) has max_{E_a}|p| = 1 and p(0) = T_m((1+a²)/(1−a²)), and p = Σ_{k≤2m}c_kx^k is the uniform limit on [−1,1] of Σc_k((e^{iδx}−1)/(iδ))^k, δ → 0, which are sums of n exponentials with the same value at 0.)

## 6. Theorem 1 from first principles

In the proof of Theorem 1, J = {1,…,h} is an initial segment, and Theorem N in step (d) of §2 can be replaced by Lagrange interpolation. Let h ≥ 1. Now D is a real polynomial of degree ≤ h with max_{[−1,1]}|D| ≥ |∫D dm| = 1.

*A crude Remez inequality.* Let τ > 0, let S′ = {w ∈ [−1,1] : |D(w)| ≤ τ} (a compact set) and |S′| = σ > 0. Then max_{[−1,1]}|D| ≤ (4e/σ)^hτ. Indeed, let x_i = min{x ∈ S′ : |S′∩[−1,x]| ≥ iσ/h}, i = 0,…,h. Then x_i ∈ S′ and x_{i+1}−x_i ≥ σ/h, so |x_i−x_l| ≥ |i−l|σ/h, and for |x| ≤ 1

    |D(x)| ≤ Σ_i|D(x_i)|Π_{l≠i}|x−x_l|/|x_i−x_l| ≤ τ(2h/σ)^hΣ_i1/(i!(h−i)!) = τ(4h/σ)^h/h! ≤ τ(4e/σ)^h .

Let τ = (256e)^{−h}. If |S′| > 1/64, then 1 ≤ (4e/|S′|)^hτ < 1, a contradiction. So |S′| ≤ 1/64 and

    m{θ : cos θ ∈ S′} = (1/π)∫_{S′}(1−w²)^{−1/2}dw ≤ (2/π)arccos(1−1/128) ≤ 1/8 ,

because the density is even and increasing on [0,1], and for φ = arccos(1−1/128) we have 1/128 = 2sin²(φ/2) ≥ 2φ²/π², i.e. (2/π)φ ≤ 1/8. The rest of (d) is unchanged: δ ≥ (n/8)(256e)^{−2h}. With (3), K = 16n and h < 16na this gives, without any imported theorem,

    |f(0)| ≤ 46√n·e^{105na}·max_{E_a}|f|      (0 < a ≤ ½).

## 7. Independent checks and complements

**7.1. J = ∅ by a rank argument.** With g_k = g(kδ), δ > 0, and w_j = cosh(λ_jδ) we have Σ_jb_jT_k(w_j)T_l(w_j) = ½(g_{k+l}+g_{|k−l|}). For k, l ∈ {1,…,n+1} this is a singular matrix (rank ≤ n), equal to ½g_0·I+𝓔 with |𝓔_{kl}| ≤ ε := max_{1≤k≤2n+2}|g_k| for k ≠ l and |𝓔_{kk}| ≤ ε/2. So ½|g_0| ≤ ‖𝓔‖ ≤ (n+½)ε, i.e. |f(0)| ≤ (2n+1)·max_{1≤k≤2n+2}max(|f(kδ)|,|f(−kδ)|) for every δ > 0. As 2n+2 ≤ 8n, this gives Theorem 2 for J = ∅, and it gives Theorem 1 for a ≤ 1/(2n+2), by a different argument.

**7.2. n = 1.** f(x)f(−x) = f(0)², so |f(0)| ≤ max(|f(x)|,|f(−x)|) for every x: no loss.

**7.3. An L² form.** For 0 < a ≤ ½: |f(0)| ≤ C√n·e^{Cna}·(∫_{a≤|x|≤1}|f(x)|²dx)^{1/2}. *Proof.* Let K = 24n, s ∈ [¾,1], J(s) = {k ≥ 1 : sk/K < a}. Then k < (4/3)aK ≤ 16n for k ∈ J(s), so J(s) is admissible and |J(s)| ≤ 32na. Apply Theorem 2⁺ to x ↦ f(sx) and average over s. With G = |g|²1_{[a,1]}

    4∫_{3/4}^1Σ_{k=1}^KG(sk/K)ds = ∫_a^1G(y)Σ_{k: y≤k/K≤4y/3}(4K/k)dy ≤ 160n∫_a^1|g|²dy ,

because the terms are ≤ 4/y, their number is ≤ Ky/3+1, and if there is one, then 4Ky/3 ≥ 1 and Ky/3+1 ≤ 5Ky/3. Finally ∫_a^1|g|² ≤ ½∫_{E_a}|f|². ∎

**7.4. The factor √n in Theorem 1 is nearly optimal.** For n ≥ 2 there is f with n real frequencies and |f(0)| ≥ (1/10)√(n/log n)·max_{1/n≤|x|≤1}|f|; at a = 1/n the exponential in Theorem 1 is a constant. *Proof.* Let f(x) = (1/n)Σ_je^{iμ_jx}, μ_j independent and uniform in [−n²,n²]. Then f(0) = 1, |f′| ≤ n² and |Ef(x)| = |sin(n²x)/(n²x)| ≤ 1/n for |x| ≥ 1/n. By Hoeffding's inequality Prob(|f(x)−Ef(x)| ≥ 2t) ≤ 4e^{−nt²/2} for every x. Take t = 4√(log n/n) and the 2n³+1 points of n^{−3}ℤ∩[−1,1]; the probability that one of them is bad is ≤ 4(2n³+1)n^{−8} < 1. So some f satisfies |f(x)| ≤ 1/n+8√(log n/n)+1/n ≤ 10√(log n/n) for 1/n ≤ |x| ≤ 1. ∎

## 8. Numerical checks (scripts in /tmp, not kept)

* §2 on 1500 random models (1 ≤ n ≤ 5, real and complex frequencies, 8n ≤ K < 8n+25, |J| ≤ 8, J random or an initial segment): deg P ≤ K, P(w_j) = 0, p_j = 0 on J, p_0 = δ, (2), the size estimate, the lower bound for δ and the inequality of Theorem 2⁺ for random b: 0 violations. For real frequencies the exact maximum of |f(0)| under |g(k/K)| ≤ 1 (linear programming) was at most 0.17 of the bound obtained from P.
* §5: m ≤ 8 and six values of a between 0.02 and 0.95: all three claims hold. For g with two cosines and a = ½ a numerical search over the frequencies gives 6.89; the example gives 7.
* §4: 400 sets E (random intervals, long intervals, sets adapted to the lattice): min_s|J(s)| ≤ 0.29·(1/η+6K|E|), and J(s) always admissible. §7.1: 3000 models, optimum ≤ 0.43·(2n+1).

## 9. Literature (searched 01:08-01:20 PT, after the first complete version)

*Source of the question.* G. Halász, On the first and second main theorem in Turán's theory of power sums, Studies in Pure Mathematics (To the memory of Paul Turán), Birkhäuser, Basel, 1983, 259-269. Pages 259-260 read. Theorem 1 there: |f(0)| ≤ 30n²e^{6n√a}max_{a≤x≤a+1}|f(x)| if Re λ_j ≥ 0 and 0 < a ≤ 1. On p. 260, for the maximum over a ≤ |x| ≤ a+1: "For small a nothing better than Theorem 1 is known whereas √a can probably be replaced by a in this case which, if true, would be sharp." So Corollary 1 and Proposition 4 confirm exactly this expectation.

*Closest results found.*

1. **Periodic case.** F. L. Nazarov, Complete version of Turán's lemma for trigonometric polynomials on the unit circumference, Oper. Theory Adv. Appl. 113, Birkhäuser, 2000, 239-246 (pp. 239-240 read): if p has n integer frequencies, μ(E) ≥ 1/3 and 0 ≤ q ≤ 2, then ‖p‖_{L^q(𝕋)} ≤ e^{A(n−1)μ(𝕋∖E)}‖p‖_{L^q(E)} (normalized norms). With max|p| ≤ √n‖p‖_{L²(𝕋)} this gives |f(0)| ≤ √n·e^{2Ana}max_{E_a}|f| for functions f with period 1+a, 0 < a ≤ ½. It does not cover non-periodic f, complex λ_j, or 2π-periodic f with the maximum over a ≤ |x| ≤ a+1 only (the case discussed by Halász). A paper should cite it next to the question.
2. **Real exponents.** P. Borwein and T. Erdélyi, Pointwise Remez- and Nikolskii-type inequalities for exponential sums, Math. Ann. 316 (2000), 39-60, Theorem 2.1 (authors' version read): for f = a_0+Σ_{j=1}^na_je^{λ_jt} with real a_j, λ_j, |{x ∈ [−1,1] : |f| ≤ 1}| ≥ 2−s and s ≤ ½, one has |f(0)| ≤ e^{c_2ns}. So for real exponents the analogue of Theorem 1 and Corollary 3 was known, without a factor and without a condition on the position of the exceptional set. T. Erdélyi, Inequalities for exponential sums, Sb. Math. 208 (2017), 433-464, says in Section 14 that the method (Descartes systems) does not apply to complex exponents.
3. **a ≤ 1/(16n), arbitrary complex exponents.** Theorem 7.1 of the last paper (upper bound due to Borwein and Erdélyi): |f(y)|² ≤ 2n·∫_{−1}^1|f|²/(1−|y|). With μ = max_{|y|≤a}|f| and M = max_{E_a}|f| this gives μ² ≤ 4n(2aμ²+2M²) ≤ ½μ²+8nM², so |f(0)| ≤ 4√n·M. So Theorem 1 says something new only for na ≳ 1; §7.3 is the extension of this L² inequality across a gap, and by the lower bound in Theorem 7.1 the factor √n in §7.3 has the right order.
4. Nazarov 1993, Proposition 4.4 (p. 60, without proof): for arbitrary complex exponents |f(0)| ≤ (A/(1−a))^{n−1}max_{E_a}|f|; the exponent is n, not na.
5. One-sided estimates with the exponent n√δ: Halász's Theorem 1, and R. Zhang, arXiv:2607.10501 (2026), for real frequencies and the L² norm. Nothing there on a two-sided gap.

*Verdict.* I found no paper that contains Theorem 1, Theorem 2 or Corollary 3 for non-periodic sums with imaginary or complex exponents, and no later paper that takes up the remark of Halász. I read the titles of the papers listed in a public citation index as citing Halász 1983 (10), Nazarov 2000 (17), item 2 (18) and Erdélyi 2017 (9). *Not seen:* pp. 261-269 of Halász 1983, and the two-interval theorem "without any condition on λ_j" that he announces in a footnote for the English edition of Turán's book (On a new method of analysis and its applications, 1984).

*Disclosure.* No text from a copy of this repository appeared in the searches, and no such page was opened. One result was a page of a problem wiki that restates item 1; I did not open it.

## 10. Remarks for the reader

* *Corrections proposed:* Proposition 4 needs f ≢ 0 and 0 < ε < 1; better, replace it by Proposition 4⁺ (explicit f, no ε, larger exponent). The factors n, √(nK), n/√η can be replaced by √n, √K, √(n/η).
* *Where I am least sure.* Not in the proofs: they are short, the only imported theorem was checked in the source, and Theorem 1 and Corollary 1 do not depend on it (§6). The literature verdict is less certain, because of the two items not seen.
* *First version (01:02 PT).* Instead of κ it used one polynomial C ∈ W with ∫|C|⁴ dm ≤ (16/3)(∫|C|² dm)², which exists by averaging over a Gaussian element of W, and P = C·conj(R) with R the projection of C off span{T_jC : j ∈ J}. This gives the printed factor √(nK). It passed a numerical test (400 models) and is superseded by §2.
