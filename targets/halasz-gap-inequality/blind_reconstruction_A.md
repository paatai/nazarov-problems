Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): a Turán-type inequality across a gap in the middle of an interval

Tuesday 22 December 2026. First version with all proofs: 01:02 PT. Level 1: only `blind_statements_A.md` and the rules file were read; no other file of this folder was opened or listed, no history, no search in the repository. Sections 1-9 were written before the literature search (Section 11).

## 0. Verdicts

| Statement | Verdict | Proof |
|---|---|---|
| Theorem 1 | **VALID** | §4; a proof without any imported theorem, §7 |
| Corollary 1 | **VALID** | §4 |
| Theorem 2 | **VALID** | §§2-3 |
| Corollary 3 | **VALID** | §5 |
| Proposition 4 | **VALID after a correction of the wording**: f ≢ 0 must be required (f = 0 satisfies the printed statement), and 0 < ε < 1 | §6 |

## 1. Notation, reduction, imported theorem

𝕋 = ℝ/2πℤ with the probability measure m = dθ/2π. For a polynomial u ∈ ℂ[w] we write ‖u‖_p for the L^p(m) norm of θ ↦ u(cos θ), and ⟨u,v⟩ = ∫u(cos θ)·conj v(cos θ) dm. T_k is the Chebyshev polynomial, T_k(cos θ) = cos kθ, T_k(cosh z) = cosh kz for z ∈ ℂ. The functions 1, √2T_1, √2T_2, … are orthonormal. If P = Σ_{k=0}^d p_kT_k, then p_0 = ∫P dm, p_k = 2∫P T_k dm (k ≥ 1) and ‖P‖_2² = |p_0|²+½Σ_{k≥1}|p_k|². If v is a polynomial, then conj v(w), w ∈ [−1,1], is again a polynomial in w of the same degree.

**Reduction.** Let g(x) = ½(f(x)+f(−x)) = Σ_jb_j cosh(λ_jx). Then g(0) = f(0), |g(x)| ≤ max(|f(x)|,|f(−x)|), and g(k/K) = Σ_jb_jT_k(w_j) with w_j = cosh(λ_j/K) ∈ ℂ. So for every polynomial P = Σ_{k=0}^Kp_kT_k with P(w_1) = … = P(w_n) = 0

    0 = Σ_jb_jP(w_j) = p_0f(0)+Σ_{k=1}^Kp_kg(k/K).                                          (1)

**Theorem N (Nazarov's Turán-type lemma).** There is an absolute constant A ≥ 1 with the following property. Let q(θ) = Σ_{k=1}^Mc_ke^{iν_kθ} with c_k ∈ ℂ and different integers ν_k, and let S ⊂ 𝕋 be measurable, m(S) > 0. Then max_𝕋|q| ≤ Σ|c_k| ≤ (A/m(S))^{M−1} sup_S|q|.

*Source, checked.* F. L. Nazarov, Local estimates for exponential polynomials and their applications to inequalities of the uncertainty principle type, Algebra i Analiz 5 (1993), no. 4, 3-66 (Russian; English translation St. Petersburg Math. J. 5 (1994), 663-717), Theorem 1.4 on p. 14: normalized measure on 𝕋, arbitrary complex coefficients, m_1 < … < m_n in ℤ, E measurable, constant 16e/π ≤ 14; a complete proof is on pp. 14-15. (Theorem 1.5 on p. 15 is the same for real frequencies on an interval, with the constant 316; it would do as well.) This is the only imported theorem in §§2-6.

## 2. Two lemmas

**Lemma 1.** Let w_1,…,w_n ∈ ℂ. There is a polynomial C ≠ 0 of degree ≤ 4n−1 with C(w_j) = 0 for all j and ‖C‖_4^4 ≤ (16/3)‖C‖_2^4. Every polynomial C of degree ≤ 4n−1 satisfies max_{[−1,1]}|C|² ≤ (8n−1)‖C‖_2².

*Proof.* Let 𝒫 be the 4n-dimensional space of polynomials of degree ≤ 4n−1. For an orthonormal system u_1,…,u_r in 𝒫 we have Σ|u_i(w)|² ≤ κ(w) := 1+2Σ_{k=1}^{4n−1}T_k(w)² ≤ 8n−1 on [−1,1] (the supremum of |u(w)|² over the unit ball of a subspace is at most that over the unit ball of 𝒫). This proves the second claim (r = 1). Let W = {C ∈ 𝒫 : C(w_j) = 0 for all j}, d = dim W ≥ 4n−n = 3n, let φ_1,…,φ_d be an orthonormal basis of W, and G = Σγ_iφ_i with independent standard complex Gaussian γ_i. For fixed θ, G(cos θ) is complex Gaussian with variance κ_W(θ) = Σ|φ_i(cos θ)|² ≤ 8n−1, so E|G(cos θ)|⁴ = 2κ_W(θ)². Since ∫κ_W dm = d,

    E‖G‖_4^4 = 2∫κ_W² dm ≤ 2(8n−1)d,        E‖G‖_2^4 ≥ (E‖G‖_2²)² = d².

If ‖C‖_4^4 > (16/3)‖C‖_2^4 for all C ∈ W∖{0}, then 2(8n−1)d ≥ (16/3)d² ≥ 16nd, a contradiction. ∎

**Lemma 2.** Let C be as in the first part of Lemma 1, let J be a set of h ≥ 0 positive integers, and B = 64A/3. Then for all q_j ∈ ℂ

    ‖C·(1−Σ_{j∈J}q_jT_j)‖_2 ≥ 2^{−1/2}B^{−2h}‖C‖_2 .

*Proof.* h = 0 is trivial. Let h ≥ 1, q(θ) = 1−Σ_{j∈J}q_j cos jθ, τ = B^{−2h} and S = {θ ∈ 𝕋 : |q(θ)| ≤ τ}. q is a sum of at most 2h+1 exponentials with integer frequencies, and max|q| ≥ |∫q dm| = 1. If m(S) > 3/64, Theorem N gives 1 ≤ (A/m(S))^{2h}τ < (64A/3)^{2h}τ = 1, a contradiction. So m(S) ≤ 3/64, and by the Cauchy-Schwarz inequality ∫_S|C|² dm ≤ m(S)^{1/2}‖C‖_4² ≤ (3/64·16/3)^{1/2}‖C‖_2² = ½‖C‖_2². Hence ‖Cq‖_2² ≥ τ²∫_{𝕋∖S}|C|² dm ≥ ½τ²‖C‖_2². ∎

## 3. Theorem 2

Let w_j = cosh(λ_j/K), let C be the polynomial of Lemma 1, ‖C‖_2 = 1, N = 4n−1, and V = span{T_jC : j ∈ J} (V = 0 if J = ∅). Let R be the orthogonal projection of C to V^⊥, i.e. R = C−(element of V), and let D(w) = conj R(w) on [−1,1]. D is a polynomial of degree ≤ N+max J (≤ N if J = ∅). Put P = CD = Σp_kT_k and ρ = ‖R‖_2 = dist(C,V).

* *Degree.* deg P ≤ 2N+max J ≤ (8n−2)+(K−8n+2) = K; if J = ∅, deg P ≤ 8n−2 ≤ K.
* *Zeros.* P(w_j) = C(w_j)D(w_j) = 0.
* *Holes.* For j ∈ J: p_j = 2∫CDT_j dm = 2⟨T_jC,R⟩ = 0.
* *Constant term.* p_0 = ∫CD dm = ⟨C,R⟩ = ρ².
* *Size.* ½Σ_{k≥1}|p_k|² ≤ ‖P‖_2² ≤ max_{[−1,1]}|C|²·‖D‖_2² ≤ (8n−1)ρ².

By Lemma 2, ρ = min_q‖C(1−Σ_Jq_jT_j)‖_2 ≥ 2^{−1/2}B^{−2h} > 0, h = |J|. With 𝓜 = max_{k∈{1,…,K}∖J}max(|f(k/K)|,|f(−k/K)|), (1) gives

    ρ²|f(0)| ≤ Σ_{k∈{1..K}∖J}|p_k|·𝓜 ≤ √K·(2(8n−1))^{1/2}ρ·𝓜,

so |f(0)| ≤ 4√(nK)ρ^{−1}𝓜 ≤ 4√2·√(nK)·B^{2|J|}𝓜. This is Theorem 2 with C_2 = max(4√2, B²). ∎

## 4. Theorem 1 and Corollary 1

**Theorem 1.** Let K = 16n and J = {k ∈ ℕ : 1 ≤ k < aK}. As a ≤ ½, max J < 8n ≤ K−8n+2, and |J| < aK = 16na. If k ∈ {1,…,K}∖J, then a ≤ k/K ≤ 1. Theorem 2: |f(0)| ≤ C_2·4n·C_2^{16na}max_{E_a}|f|. So C_1 = max(4C_2, 16 log C_2) is admissible. ∎

**Corollary 1.** Let a′ = a/(1+a) ∈ (0,½] and F(x) = f((1+a)x), a sum of the same form. a′ ≤ |x| ≤ 1 means a ≤ |(1+a)x| ≤ 1+a. Theorem 1 for F and a′ ≤ a gives the claim with the same C_1. ∎

## 5. Corollary 3

Let K = ⌈16n/η⌉ ≤ 17n/η. For s ∈ [1−η/2,1] let J(s) be the set of k ∈ {1,…,K} with sk/K ∈ E or −sk/K ∈ E.

*Admissible.* If k ∈ J(s), then sk/K ≤ 1−η, so k ≤ K(1−η)/(1−η/2) ≤ K(1−η/2) ≤ K−8n, because (1−η/2)² ≥ 1−η and ηK/2 ≥ 8n.

*There is s with |J(s)| ≤ 1/η+6K|E|.* Let Ẽ = {x ∈ (0,1] : x ∈ E or −x ∈ E}; |Ẽ| ≤ |E|. Let s be uniformly distributed in [1−η/2,1]. At most 1/η indices satisfy k ≤ 1/η. For the others

    Σ_{1/η<k≤K}P(k ∈ J(s)) = Σ_{1/η<k≤K}(2/η)(K/k)|Ẽ∩[(1−η/2)k/K, k/K]| = (2/η)∫_Ẽ Σ_{k∈A(x)}(K/k) dx,

where A(x) is the set of integers k > 1/η with Kx ≤ k ≤ Kx/(1−η/2). If A(x) is not empty, then 1/η < k ≤ 2Kx, so 1 < 2ηKx, and |A(x)| ≤ Kx·(η/2)/(1−η/2)+1 ≤ ηKx+1 ≤ 3ηKx, while K/k ≤ 1/x. So the inner sum is ≤ 3ηK, the expectation is ≤ 1/η+6K|Ẽ|, and some s does not exceed it.

*Conclusion.* For this s apply Theorem 2 to x ↦ f(sx) and J(s). The points ±sk/K, k ∉ J(s), lie in [−1,1]∖E. So

    |f(0)| ≤ C_2√(nK)·C_2^{1/η+6K|E|}sup_{[−1,1]∖E}|f| ≤ √17·C_2·(n/√η)·exp((log C_2)(1+102n|E|)/η)·sup_{[−1,1]∖E}|f| ,

which is the claim with C_3 = max(√17C_2, 102 log C_2). ∎

## 6. Proposition 4

*Correction.* f = 0 satisfies both printed inequalities, so the statement must ask for f ≢ 0; then max_{E_a}|f| > 0, because f is real analytic. For ε > 1 and f ≢ 0 the second inequality would be false, so let 0 < ε < 1.

Let y_a = (1+a²)/(1−a²) and p(x) = T_m((1+a²−2x²)/(1−a²)), a polynomial of degree 2m in x. For a ≤ |x| ≤ 1 the argument lies in [−1,1], so max_{E_a}|p| = 1; and p(0) = T_m(y_a). Write p(x) = Σ_{k=0}^{2m}c_kx^k and f_δ(x) = Σ_{k=0}^{2m}c_k((e^{iδx}−1)/(iδ))^k for δ > 0. f_δ is a linear combination of the n = 2m+1 functions e^{ilδx}, 0 ≤ l ≤ 2m, f_δ(0) = c_0 = p(0), and f_δ → p uniformly on [−1,1] as δ → 0. So max_{E_a}|f_δ| ≤ 1/(1−ε) for small δ, and |f_δ(0)| = T_m(y_a) ≥ (1−ε)T_m(y_a)max_{E_a}|f_δ|.

Let y_a = cosh u, u ≥ 0. Then sinh u = 2a/(1−a²), e^u = (1+a)²/(1−a²) = (1+a)/(1−a), so u = log((1+a)/(1−a)) ≥ 2a, and T_m(y_a) = cosh mu ≥ ½e^{mu} ≥ ½e^{2ma} = ½e^{(n−1)a}.

*The last sentence.* If |f(0)| ≤ Cn e^{φ(n,a)}max_{E_a}|f| for all f, then φ(n,a) ≥ (n−1)a−log(2Cn) for odd n. For fixed a and n → ∞ this is (1−o(1))na, so φ = o(na) is impossible. ∎

## 7. Theorem 1 without any imported theorem

In the proof of Theorem 1, J = {1,…,h} is an initial segment, and then Theorem N can be replaced in Lemma 2 by Lagrange interpolation. Let h ≥ 1. We have q(θ) = r(cos θ) with a polynomial r of degree ≤ h, and max_{[−1,1]}|r| ≥ |∫q dm| = 1.

*A crude Remez inequality.* Let τ > 0, let S′ = {w ∈ [−1,1] : |r(w)| ≤ τ} (a compact set) and |S′| = σ > 0. Then max_{[−1,1]}|r| ≤ (4e/σ)^hτ. Indeed, choose x_i = min{x ∈ S′ : |S′∩[−1,x]| ≥ iσ/h}, i = 0,…,h. Then x_i ∈ S′ and x_{i+1}−x_i ≥ σ/h, so |x_i−x_l| ≥ |i−l|σ/h, and for |x| ≤ 1

    |r(x)| ≤ Σ_i|r(x_i)|Π_{l≠i}|x−x_l|/|x_i−x_l| ≤ τ(2h/σ)^hΣ_i1/(i!(h−i)!) = τ(4h/σ)^h/h! ≤ τ(4e/σ)^h .

Let σ_0 = (3/64)² and τ = (σ_0/(4e))^h. If |S′| > σ_0, then 1 ≤ (4e/|S′|)^hτ < 1, a contradiction. So |S′| ≤ σ_0, and

    m{θ : cos θ ∈ S′} = (1/π)∫_{S′}(1−w²)^{−1/2}dw ≤ (2/π)arccos(1−σ_0/2) ≤ √σ_0 = 3/64 ,

because the density is even and increasing on [0,1], and 1−cos φ = 2sin²(φ/2) ≥ 2φ²/π² on [0,π]. The rest of the proof of Lemma 2 is unchanged and gives ‖C(1−Σ_Jq_jT_j)‖_2 ≥ 2^{−1/2}(σ_0/(4e))^h‖C‖_2. With this, §3 and §4 prove Theorem 1 and Corollary 1 from first principles.

## 8. Special cases and an independent check

**J = ∅ by a rank argument.** With g_k = g(kδ), δ > 0, and w_j = cosh(λ_jδ) we have Σ_jb_jT_k(w_j)T_l(w_j) = ½(g_{k+l}+g_{|k−l|}). For k, l ∈ {1,…,n+1} this is a singular matrix (rank ≤ n), equal to ½g_0·I+𝓔 with |𝓔_{kl}| ≤ ε := max_{1≤k≤2n+2}|g_k| for k ≠ l and |𝓔_{kk}| ≤ ε/2. So ½|g_0| ≤ ‖𝓔‖ ≤ (n+½)ε, i.e.

    |f(0)| ≤ (2n+1)·max_{1≤k≤2n+2}max(|f(kδ)|,|f(−kδ)|)    for every δ > 0.

This gives Theorem 2 for J = ∅ (as 2n+2 ≤ 8n ≤ K), and Theorem 1 for a ≤ 1/(2n+2), by a different argument and with an explicit constant.

**n = 1.** |f(x)f(−x)| = |f(0)|², so |f(0)| ≤ max(|f(x)|,|f(−x)|) for every x: no loss.

## 9. Beyond the statements: the factor n can be lowered to √n, and not much further

This section is not needed for the verdicts.

**Lemma 1′ (a flat C).** For all w_1,…,w_n ∈ ℂ there is a polynomial C of degree ≤ 4n−1 with C(w_j) = 0 for all j, ‖C‖_2 = 1 and max_{[−1,1]}|C| ≤ Λ := 17.

*Proof.* Let W, d ≥ 3n, G be as in the proof of Lemma 1 and θ_l = πl/(16n), 0 ≤ l ≤ 16n. If u is a cosine polynomial of degree ≤ 4n−1, then |u′| ≤ (4n−1)max|u| (Bernstein), so max|u| ≤ max_l|u(θ_l)|+(π/8)max|u|, and max|u| ≤ 2max_l|u(θ_l)|. The 32n+2 ≤ 34n real Gaussian variables Re G(cos θ_l), Im G(cos θ_l) have variance κ_W(θ_l)/2 ≤ 4n. By Šidák's inequality (P(|X_i| ≤ t_i for all i) ≥ ΠP(|X_i| ≤ t_i) for centred jointly Gaussian X_i; J. Amer. Statist. Assoc. 62 (1967), 626-633) all of them are ≤ 5√n in absolute value with probability at least (1−e^{−25/8})^{34n} ≥ (0.21)^n. On the other hand P(‖G‖_2² ≤ d/4) ≤ e^{3d/4}(E e^{−3|γ_1|²})^d = (e^{3/4}/4)^d ≤ (0.53)^{3n} ≤ (0.15)^n. So for some G ∈ W we have max|G| ≤ 2·5√2·√n and ‖G‖_2 ≥ √(3n)/2, and the quotient is ≤ 20√2/√3 < 17. ∎

**Theorem 2⁺.** Under the hypotheses of Theorem 2, |f(0)| ≤ C√K·C^{|J|}·max_{k∈{1..K}∖J}max(|f(k/K)|,|f(−k/K)|). Consequently Theorem 1 and Corollary 1 hold with √n in place of the factor n, and Corollary 3 with √(n/η) in place of n/√η.

*Proof.* Use the C of Lemma 1′ in §3. In Lemma 2 take τ = (2Λ²A)^{−2h}; then m(S) ≤ 1/(2Λ²), ∫_S|C|² dm ≤ ½, and ρ ≥ 2^{−1/2}(2Λ²A)^{−2h}. The size estimate becomes ½Σ_{k≥1}|p_k|² ≤ Λ²ρ², so |f(0)| ≤ √(2K)Λρ^{−1}𝓜 ≤ 2Λ√K(2Λ²A)^{2h}𝓜. The rest is §§4-5. ∎

**Lower bound for the factor.** For n ≥ 2 there is f with n real frequencies and |f(0)| ≥ (1/10)√(n/log n)·max_{1/n≤|x|≤1}|f|. At a = 1/n the exponential in Theorem 1 is a constant, so the factor cannot be o(√(n/log n)).

*Proof.* Let f(x) = (1/n)Σ_je^{iμ_jx}, μ_j independent and uniform in [−n²,n²]. Then f(0) = 1, |f′| ≤ n² and |Ef(x)| = |sin(n²x)/(n²x)| ≤ 1/n for |x| ≥ 1/n. By Hoeffding's inequality P(|f(x)−Ef(x)| ≥ 2t) ≤ 4e^{−nt²/2} for every x. Take t = 4√(log n/n) and the at most 2n³+1 points of n^{−3}ℤ∩[−1,1]; the probability that one of them is bad is ≤ 4(2n³+1)n^{−8} < 1. So some f satisfies |f(x)| ≤ 1/n+8√(log n/n)+1/n ≤ 10√(log n/n) for 1/n ≤ |x| ≤ 1. ∎
