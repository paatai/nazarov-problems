Curated by Paata Ivanisvili

# Blind reconstruction (level 1), statements A: Zygmund-type inequalities for unions of arcs and for spectra in an interval (N133)

Tuesday 22 December 2026. Read: `blind_statements_A.md` only. No other file of the target, no sheet, no paper of the project and no git history was opened. The literature was searched only after the proofs below were written (Section 9).

## 0. Verdict table

| Claim | Verdict | Where |
|---|---|---|
| (a) unions of at most K arcs: log C(E,Λ) ≤ C (R/|E|) log(2K) | **VALID**, complete proof | Sections 2–4, Theorem 4.2 (self-contained; the Turán–Nazarov lemma is not used) |
| (b) Λ in an interval of length N, E measurable: log C(E,Λ) ≤ C (R/|E|) log(2N) | **VALID**, complete proof | Section 5, Theorem 5.2 (uses (a) and the Turán–Nazarov lemma) |
| (c) K = 1, R = 1: log C(E,Λ) ≥ c/ν for suitable arcs and Λ | **VALID**, complete proof | Section 6, Theorem 6.1 |
| Is the factor log(2K) needed? (not a claim) | not for equally spaced arcs of equal length (proved), and not for very large K with |E| and R fixed (by the known general theorem); otherwise not decided | Sections 7 and 9 |

**Route in four lines.** (1) The operator P_Λ1_SP_Λ minus |S| is Hilbert–Schmidt, so L²_Λ has at most 4R/|S| directions that are bad for a set S. (2) L²_Λ is invariant under translations. So some combination of n+1 ≈ 4R/|S| translates f(·+ks) has no bad part, and f satisfies on all of 𝕋 a difference equation of order n and step s with a small right side; its characteristic polynomial can be taken with unimodular roots. (3) This equation carries f from an arc to points at distance ≤ 8|E| at the cost exp(O((R/|E|) log(2K))), and so from E to a set of measure ≥ 4|E| that again is a union of at most K arcs. The costs for |E|, 4|E|, 16|E|, … form a geometric series. (4) For (b), most of the zeros of the polynomial are far from most of the arcs of length 1/N; this replaces E by a union of at most N arcs, and (a) applies.

## 1. Conventions and checks of the definitions

e(x) = e^{2πix}; ‖f‖² = ∫_𝕋|f|² = Σ|f̂(λ)|²; R = R(Λ) ≥ 1; C, C₁, … are absolute constants. "Arc" means an arc of positive length, or 𝕋; null sets do not matter. Trigonometric polynomials with spectrum in Λ are dense in L²_Λ, so C(E,Λ) is the supremum of ‖f‖²/∫_E|f|² over the trigonometric polynomials f ≠ 0 in L²_Λ. **We fix such an f and replace Λ by the finite set supp f̂**; R is then only an upper bound for the number of representations of each r ≠ 0, and this is all that is used in Sections 2–5.

Trivial cases. If |E| = 1, then C(E,Λ) = 1. If Λ has two elements a, b, then f may vanish at the |a−b| points of a coset, and on an arc of length ν around one of them ∫_E|f|² ~ ν³. So C ~ ν^{−3}, which the claims allow because log(1/ν) ≤ 1/ν.

## 2. Two preliminary lemmas

**Lemma 2.1 (few bad directions).** Let S ⊂ 𝕋 be measurable, μ = |S| > 0. There is a subspace W = W(S) of L²_Λ with dim W ≤ 4R/μ such that ∫_S|g|² ≥ (μ/2)‖g‖² for all g ∈ L²_Λ orthogonal to W.

*Proof.* Let G = P_Λ1_SP_Λ on L²_Λ, so ⟨Gg,g⟩ = ∫_S|g|². In the basis e(λt) the diagonal entries of G are μ, and the entries with λ ≠ λ′ are 1̂_S(λ−λ′) up to conjugation. Each r ≠ 0 is a difference at most R times, so ‖G−μI‖²_HS ≤ R Σ_{r≠0}|1̂_S(r)|² = R(μ−μ²). Let W be the span of the eigenvectors of G with eigenvalues < μ/2. They are eigenvectors of G−μI with eigenvalues < −μ/2, so dim W · (μ/2)² ≤ Rμ, i.e. dim W ≤ 4R/μ. On the orthogonal complement of W, G ≥ μ/2. ∎

**Lemma 2.2 (L² form of the Turán–Nazarov lemma).** If f has at most n frequencies and |E| = ν > 0, then ‖f‖² ≤ (2/ν)(2A/ν)^{2(n−1)}∫_E|f|² (A ≥ 1 is the constant of the Turán–Nazarov lemma).

*Proof.* Let F = {t ∈ E : |f(t)|² ≤ (2/ν)∫_E|f|²}. By Chebyshev |F| ≥ ν/2. The Turán–Nazarov lemma with I = [0,1) gives ‖f‖ ≤ sup|f| ≤ (2A/ν)^{n−1}sup_F|f|. ∎

## 3. The difference equation

**Lemma 3.1.** Let F ⊂ 𝕋 be measurable, s ∈ ℝ, n ∈ ℕ, S = {t ∈ 𝕋 : t+ks ∈ F for k = 0,1,…,n}, μ = |S| > 0, and n ≥ 4R/μ. Then there are unimodular numbers ζ₁,…,ζ_n such that, with Q(z) = Π_{j=1}^n(z−ζ_j) = Σ_{k=0}^n q_kz^k, the function h = Σ_{k=0}^n q_k f(·+ks) satisfies

‖h‖² ≤ (2/μ)(n+1)²·64ⁿ·∫_F|f|².

*Proof.* Let W = W(S) be as in Lemma 2.1; dim W ≤ n. The linear map ℂ^{n+1} → W, (a_k) ↦ P_W(Σ_k a_k f(·+ks)), has a non-trivial kernel. (L²_Λ is invariant under translations, so all these functions are in L²_Λ.) Take (a_k) in the kernel with max|a_k| = 1, and put g = Σ_k a_k f(·+ks). Then g ∈ L²_Λ is orthogonal to W. Since S+ks ⊂ F for 0 ≤ k ≤ n,

(3.1) ‖g‖ ≤ (2/μ)^{1/2}(∫_S|g|²)^{1/2} ≤ (2/μ)^{1/2}Σ_k(∫_S|f(t+ks)|²dt)^{1/2} ≤ (2/μ)^{1/2}(n+1)(∫_F|f|²)^{1/2}.

Let P(z) = Σa_kz^k ≠ 0; then ĝ(λ) = P(e(λs))f̂(λ). Let d ≤ n be the degree of P, P(z) = a_dΠ_{j=1}^d(z−z_j), and M = |a_d|Π_j max(1,|z_j|). By the formulas for the coefficients through the roots, 1 = max|a_k| ≤ 2^dM. Let ζ_j = z_j/|z_j| for z_j ≠ 0, and ζ_j = 1 for z_j = 0. For |w| = 1

(3.2) |w−z_j|/max(1,|z_j|) ≥ |w−ζ_j|/4.

Indeed, let ρ = |z_j|. If z_j = 0, the left side is 1 and |w−ζ_j| ≤ 2. If 0 < ρ ≤ 1, then |w−ζ_j| ≤ |w−z_j|+(1−ρ) ≤ 2|w−z_j|. If 1 < ρ ≤ 2, then |w−ζ_j| ≤ |w−z_j|+(ρ−1) ≤ 2|w−z_j| ≤ 4|w−z_j|/ρ. If ρ > 2, then |w−z_j|/ρ ≥ 1−1/ρ ≥ 1/2 ≥ |w−ζ_j|/4. Hence |P(w)| ≥ M·4^{−d}Π_{j≤d}|w−ζ_j| ≥ 8^{−d}Π_{j≤d}|w−ζ_j|. Put ζ_j = 1 for d < j ≤ n. Then |Q(w)| ≤ 2^{n−d}8^d|P(w)| ≤ 8ⁿ|P(w)| for |w| = 1. So |ĥ(λ)| = |Q(e(λs))f̂(λ)| ≤ 8ⁿ|ĝ(λ)| for all λ, and ‖h‖ ≤ 8ⁿ‖g‖. With (3.1) this is the claim. ∎

**Lemma 3.2.** Let Q be as in Lemma 3.1, m ≥ n, u₀,…,u_m ∈ ℂ, and h_k = Σ_{i=0}^n q_iu_{k+i} for 0 ≤ k ≤ m−n. Then

|u_m| ≤ binom(m+n−1, n−1)·(2ⁿ Σ_{k<n}|u_k| + Σ_{k=0}^{m−n}|h_k|).

*Proof.* Let U(z) = Σ_{k≤m}u_kz^k and Q*(z) = zⁿQ(1/z) = Π_j(1−ζ_jz) = Σ_{i=0}^n q_{n−i}z^i. For n ≤ l ≤ m the coefficient of z^l in Q*U is Σ_i q_{n−i}u_{l−i} = h_{l−n}. For l < n it is b_l = Σ_{i≤l}q_{n−i}u_{l−i}, and Σ_{l<n}|b_l| ≤ (Σ|q_i|)Σ_{k<n}|u_k| ≤ 2ⁿΣ_{k<n}|u_k|. Let 1/Q*(z) = Σ_jG_jz^j. Since |ζ_j| = 1, |G_j| is at most the coefficient binom(j+n−1, n−1) of (1−z)^{−n}, which increases with j. Compare the coefficients of z^m in U = (1/Q*)(Q*U): |u_m| ≤ max_{j≤m}|G_j|·(Σ_{l<n}|b_l|+Σ_{l=n}^m|h_{l−n}|). ∎

## 4. Proof of (a)

**Proposition 4.1 (growth step).** There is an absolute constant C₁ such that the following holds. Let F be a union of at most K arcs, 0 < |F| = ν ≤ 1, and T = exp(C₁(R/ν)log(2K)). Then either ‖f‖² ≤ T∫_F|f|², or there is a set F₁ which is a union of at most K arcs, |F₁| ≥ 4ν and ∫_{F₁}|f|² ≤ T∫_F|f|².

*Proof.* *Step 1 (short arcs).* Write F as a union of at most K pairwise disjoint half-open arcs with disjoint closures (or F = 𝕋, which is trivial). The arcs of length < ν/(2K) have total length < ν/2. Let F′ be the union of the other arcs. Then ν/2 < |F′| ≤ ν, and each of the at most K arcs of F′ has length ≥ ν/(2K).

*Step 2 (the equation).* Let n = ⌈16R/ν⌉ and s = ν/(4Kn). Then 16 ≤ n ≤ 17R/ν, and each arc [a,b) of F′ satisfies b−a ≥ 2ns. Let S = {t : t+ks ∈ F′, 0 ≤ k ≤ n}. It contains [a,b−ns) for each arc [a,b) of F′, so |S| ≥ |F′|−K·ns ≥ ν/2−ν/4 = ν/4 and n ≥ 4R/|S|. Lemma 3.1 (for F′) gives Q and h with

(4.1) ‖h‖² ≤ (8/ν)(n+1)²64ⁿ∫_{F′}|f|² ≤ n(n+1)²64ⁿ∫_{F′}|f|².

*Step 3 (the new set).* For x ∈ 𝕋 let m(x) = sup_{0<r≤1} r^{−1}|F′∩[x−r,x)|, where [x−r,x) is the arc of length r that ends at x. Let O = {x : m(x) > 1/8}. For fixed r the quotient is continuous in x, so O is open. It contains the interior of F′.
(i) *O = 𝕋 or |O| ≥ 8|F′| ≥ 4ν.* If O ≠ 𝕋, O is a union of disjoint open arcs (α,β) with β ∉ O, so |F′∩(α,β)| ≤ (β−α)/8. Sum over the arcs.
(ii) *If O ≠ 𝕋, it has at most K components.* Let x be in the component (α,β) and |F′∩[x−r,x)| > r/8. If F′∩(α,x) were a null set, then r > x−α and |F′∩[x−r,α)| > r/8 > (r−(x−α))/8, so α ∈ O, a contradiction. So (α,β) meets the interior of some arc of F′. This interior is connected and contained in O, so it lies in (α,β). Different components contain different arcs of F′.

*Step 4 (estimate on O∖F′).* Let x ∈ O∖F′, and choose r ≤ 1 with |F′∩[x−r,x)| > r/8. If x−r is in an arc [a,b) of F′, then x ∉ [a,b), and we may replace x−r by a: this adds only points of F′ to the arc, so the mean value stays > 1/8, and x−a ≤ 1 because x ∉ [a,b). So we may assume that [x−r,x) contains every arc of F′ which it meets. Also r < 8|F′| ≤ 8ν. Let I = [a,b) be an arc of F′ contained in [x−r,x), let m = ⌊(x−a)/s⌋ and t = x−ms ∈ [a,a+s). Then

2n ≤ (b−a)/s ≤ (x−a)/s and m ≤ 8ν/s = 32Kn =: J, so 2n ≤ m ≤ J;
t+ks ∈ [a,a+ns) ⊂ I ⊂ F′ for 0 ≤ k < n.

Lemma 3.2 with u_k = f(t+ks) and h_k = h(t+ks) gives f(x) = u_m. Since binom(m+n−1,n−1) ≤ binom(m+n,n) ≤ (e(m+n)/n)ⁿ ≤ (33eK)ⁿ, the Cauchy–Schwarz inequality gives |f(x)|² ≤ B(x), where

B(x) = 2(33eK)^{2n}·[4ⁿn Σ_{j=1}^J (1_{F′}|f|²)(x−js) + J Σ_{j=1}^J |h(x−js)|²].

(The points used are t+ks = x−(m−k)s with 1 ≤ m−k ≤ m ≤ J.) The function B does not depend on the choices of r and I. Integrate over 𝕋 and use (4.1):

∫_{O∖F′}|f|² ≤ 2(33eK)^{2n}[4ⁿnJ + J²n(n+1)²64ⁿ]∫_{F′}|f|² ≤ exp(C₂n log(2K))∫_F|f|².

The last step holds with an absolute C₂, because J = 32Kn and n ≥ 16. Since n ≤ 17R/ν, we get ∫_{O∪F′}|f|² ≤ T∫_F|f|² with C₁ = 17(C₂+1). If O = 𝕋, this is the first alternative. If O ≠ 𝕋, put F₁ = O (it contains F′ up to a null set) and use (i), (ii). ∎

**Theorem 4.2 (claim (a)).** If E is a union of at most K arcs and |E| > 0, then log C(E,Λ) ≤ (4/3)C₁(R/|E|)log(2K).

*Proof.* Start with F₀ = E and apply Proposition 4.1 repeatedly. As long as the second alternative holds, we get unions F_i of at most K arcs with |F_i| ≥ 4^i|E|. Since |F_i| ≤ 1, the first alternative occurs after finitely many steps. So ‖f‖² ≤ exp(C₁R log(2K)Σ_{i≥0}(4^i|E|)^{−1})∫_E|f|², and Σ4^{−i} = 4/3. ∎

## 5. Proof of (b)

Λ consists of integers and has at least two elements, so we may replace N by ⌊N⌋ and assume that N ≥ 1 is an integer. Let ν = |E|.

**Lemma 5.1 (from measurable sets to arcs).** There is a union F of at most N arcs with |F| ≥ ν/4 and

∫_F|f|² ≤ (4/ν)·(4A/ν)^{208/ν}·(2N)^{416/ν}·∫_E|f|².

(F may depend on f; the constant does not.)

*Proof.* Multiplication by an exponential does not change |f|, so f(t) = p(e(t)) with a polynomial p(z) = cΠ_{j=1}^D(z−z_j), D ≤ N. Let Q_i = [i/N,(i+1)/N), 0 ≤ i < N, x_i the centre of Q_i, and w_i = e(x_i). For t ∈ Q_i, |e(t)−w_i| ≤ π/N. Call z_j *near* Q_i if |z_j−w_i| ≤ 4π/N, and *far* otherwise. Let m_i be the number of near zeros, and S_i = Σ_{j far}(8π/3)/(N|w_i−z_j|). Write f = cA_iB_i on Q_i, where A_i, B_i are the products of e(t)−z_j over the near and the far zeros.

*Far zeros.* If z_j is far and t,t′ ∈ Q_i, then |e(t)−z_j| ≥ |w_i−z_j|−π/N ≥ (3/4)|w_i−z_j| and |e(t)−e(t′)| ≤ 2π/N. So log|e(t)−z_j| changes on Q_i by at most (8π/3)/(N|w_i−z_j|), and sup_{Q_i}|B_i| ≤ e^{S_i}inf_{Q_i}|B_i|.

*Σm_i ≤ 13N.* If z_j is near Q_i and Q_{i′}, then |w_i−w_{i′}| ≤ 8π/N. Since |e(x)−e(y)| ≥ 4dist(x,y), dist(x_i,x_{i′}) ≤ 2π/N < 7/N. So z_j is near at most 13 of the arcs.

*ΣS_i ≤ 26N log(2N).* Fix j, and let i₀ minimize |w_i−z_j|. Then |w_i−w_{i₀}| ≤ 2|w_i−z_j|, so |w_i−z_j| ≥ 2dist(x_i,x_{i₀}). Each distance l/N with l ≥ 1 occurs for at most two i, and then 1/(N|w_i−z_j|) ≤ 1/(2l). For i = i₀, if z_j is far, this quantity is ≤ 1/(4π). So the sum over the far i is ≤ 1/(4π)+Σ_{l=1}^N1/l ≤ 2+log N ≤ 3log(2N). Hence ΣS_i ≤ (8π/3)·3·D·log(2N) ≤ 26N log(2N).

*Choice of F.* Let 𝓘₁ be the set of i with |E∩Q_i| ≥ ν/(2N). The other arcs contain at most ν/2 of E, so |𝓘₁| ≥ νN/2. Fewer than νN/8 indices have m_i > 104/ν, and fewer than νN/8 have S_i > 208log(2N)/ν. So the set 𝓘₂ of i ∈ 𝓘₁ with m_i ≤ 104/ν and S_i ≤ 208log(2N)/ν has more than νN/4 elements. Let F = ∪_{i∈𝓘₂}Q_i; then |F| > ν/4.

*Estimate on Q_i, i ∈ 𝓘₂.* Let G = {t ∈ E∩Q_i : |f(t)|² ≤ (2/|E∩Q_i|)∫_{E∩Q_i}|f|²}. Then |G| ≥ |E∩Q_i|/2 ≥ ν/(4N) = (ν/4)|Q_i|. A_i is a sum of at most m_i+1 exponentials, so the Turán–Nazarov lemma gives sup_{Q_i}|A_i| ≤ (4A/ν)^{m_i}sup_G|A_i|. Therefore sup_{Q_i}|f| ≤ (4A/ν)^{m_i}e^{S_i}·|c|·sup_G|A_i|·inf_{Q_i}|B_i| ≤ (4A/ν)^{m_i}e^{S_i}sup_G|f|, and

∫_{Q_i}|f|² ≤ N^{−1}(4A/ν)^{2m_i}e^{2S_i}·(2/|E∩Q_i|)∫_{E∩Q_i}|f|² ≤ (4/ν)(4A/ν)^{208/ν}(2N)^{416/ν}∫_{E∩Q_i}|f|².

Sum over i ∈ 𝓘₂. ∎

**Theorem 5.2 (claim (b)).** log C(E,Λ) ≤ C(R/|E|)log(2N) for every measurable E with |E| > 0.

*Proof.* *Case ν ≥ N^{−2}.* By Lemma 5.1 and Theorem 4.2 for F (K ≤ N, |F| ≥ ν/4), log(‖f‖²/∫_E|f|²) ≤ log(4/ν)+(208/ν)log(4A/ν)+(416/ν)log(2N)+(16/3)C₁(R/ν)log(2N). Here log(4/ν) ≤ 4/ν, and log(4A/ν) ≤ log(4A)+2log N ≤ C log(2N).
*Case ν < N^{−2}.* f has at most N+1 frequencies and N < ν^{−1/2}. By Lemma 2.2, log(‖f‖²/∫_E|f|²) ≤ 2N log(2A/ν)+log(2/ν) ≤ 2ν^{−1/2}log(2A/ν)+2/ν ≤ C/ν ≤ C′(R/ν)log(2N). ∎

## 6. Claim (c): proof

**Theorem 6.1.** For 0 < ν ≤ 1/2000 let E = [−ν/2, ν/2] (an arc with |E| = ν). There is a finite set Λ ⊂ ℤ with R(Λ) = 1 such that log C(E,Λ) ≥ 1/(400ν).

*Step 1: a dense Sidon set.* For an odd prime p let A_p = {2pk + (k² mod p) : k = 0,…,p−1}, where (m mod p) ∈ {0,…,p−1}. Then A_p ⊂ [0, 2p²) and A_p has p elements. All sums a+b (a,b ∈ A_p, unordered) are distinct: if 2pk₁+r₁+2pk₂+r₂ = 2pk₃+r₃+2pk₄+r₄ with r_i = k_i² mod p, then r₁+r₂ ≡ r₃+r₄ (mod 2p) and |r₁+r₂−r₃−r₄| < 2p, so r₁+r₂ = r₃+r₄ and k₁+k₂ = k₃+k₄ =: s. Modulo p, k₁²+k₂² ≡ k₃²+k₄², hence 2k₁k₂ = s²−(k₁²+k₂²) ≡ 2k₃k₄, and since p is odd, k₁k₂ ≡ k₃k₄. So {k₁,k₂} and {k₃,k₄} are the root multisets of the same quadratic x²−sx+k₁k₂ over 𝔽_p; they coincide mod p, hence as sets of integers in [0,p−1]. Now if a−b = c−d with a ≠ b and a,b,c,d ∈ A_p, then a+d = b+c, so {a,d} = {b,c}; a ≠ b forces a = c, b = d. So all differences of distinct elements are distinct. Every subset of A_p with at least two elements therefore has R = 1.

For n ≥ 3 let p be a prime with n ≤ p < 2n (Bertrand; p is odd). Any n-element subset Λ = {λ₁,…,λ_n} of A_p satisfies R(Λ) = 1 and Λ ⊂ [0, 8n²).

*Step 2: a combination with vanishing moments.* The n−1 homogeneous linear conditions Σ_k c_k λ_k^j = 0, j = 0,…,n−2, in n unknowns have a non-trivial solution; normalize Σ|c_k|² = 1. Put f(t) = Σ_k c_k e(λ_k t). Then ‖f‖ = 1 (the λ_k are distinct integers). For |t| ≤ ν/2, expanding e(λ_k t) = Σ_j (2πiλ_k t)^j/j! (absolutely convergent) and using the moment conditions,

|f(t)| = |Σ_{j≥n−1} (2πit)^j/j! · Σ_k c_kλ_k^j| ≤ Σ_{j≥n−1} (2π|t|)^j (8n²)^j/j! · Σ_k|c_k| ≤ √n Σ_{j≥n−1} x^j/j!,  x := 8πνn².

*Step 3: choice of n.* Let n = ⌊1/(8πe³ν)⌋; for ν ≤ 1/2000 we have n ≥ 3, and x ≤ n/e³. For j ≥ n−1, j!/(n−1)! ≥ n^{j−n+1}, so Σ_{j≥n−1} x^j/j! ≤ (x^{n−1}/(n−1)!) Σ_{i≥0}(x/n)^i ≤ 2x^{n−1}/(n−1)! ≤ 2(ex/(n−1))^{n−1} ≤ 2(2e^{−2})^{n−1}, because m! ≥ (m/e)^m and n/(n−1) ≤ 2. Hence |f| ≤ 2√n(2e^{−2})^{n−1} on E and

∫_E|f|² ≤ 4νn(4e^{−4})^{n−1}.

Since 4νn ≤ 4/(8πe³) < 1 and −log(4e^{−4}) = 4−2log2 > 2.6, C(E,Λ) ≥ 1/∫_E|f|² ≥ e^{2.6(n−1)}, and 2.6(n−1) ≥ 2.6(1/(8πe³ν)−2) ≥ 1/(400ν) for ν ≤ 1/2000 (8πe³ = 504.8…). ∎

So for R = 1 and K = 1 the order R/|E| in (a) is right. The proof also shows where 1/ν comes from: a Sidon set of n points fits into [0, 8n²], and n−1 vanishing moments make f small on an arc of length ν if νn is small.

## 7. Is the factor log(2K) needed?

Not decided in general. I have neither a proof without the logarithm for all K nor an example that needs it. For very large K see also the last item of Section 9.

**It is not needed for equally spaced arcs of equal length, for any Λ.** Let E = {t : Kt mod 1 ∈ I} with an arc I, |I| = ν. Write f = Σ_{j=0}^{K−1}f_j, where f_j has its spectrum in Λ∩(j+Kℤ). The spectrum of 1_E is in Kℤ, so ∫_Ef_i f̄_j = 0 for i ≠ j. Also f_j(t) = e(jt)g_j(Kt), where g_j has its spectrum in {(λ−j)/K : λ ∈ Λ, λ ≡ j mod K}; for this set each difference r ≠ 0 also occurs at most R times. Since ∫_E|f_j|² = ∫_I|g_j|² and ‖f_j‖ = ‖g_j‖, Theorem 4.2 with K = 1 gives log C(E,Λ) ≤ C·R/ν.

**Where the logarithm comes from in the proof.** Only from Step 2: the step must satisfy ns ≤ ν/(4K), so that most of F′ survives n translations, while the function has to be carried over distances up to 8ν. The factor (J/n)ⁿ ~ (32K)ⁿ is the growth of the Green function of the difference equation over this ratio. For K = 1 the ratio is bounded.

## 8. Checks

- **Extreme cases.** K = 1: Theorem 4.2 gives log C ≤ C·R/ν, which matches (c). Λ = {0,…,m} (R = m) and an arc of length ν: log C is about 2m log(1/ν) for small ν, which is less than Cm/ν. E = 𝕋: trivial. |E| close to 1: one or two steps of Proposition 4.1. N = 1: only the second case of Theorem 5.2 and E = 𝕋 occur.
- **Dependence of the sets on f.** F′, S, O and s in Section 4 depend only on E, K and R; only Q and h depend on f. In Section 5, F depends on f, which is harmless because Theorem 4.2 is uniform over all unions of at most N arcs of measure ≥ ν/4.
- **Numerical control of the two key inequalities** (random data, outside the repository): |Q(w)| ≤ 8ⁿ|P(w)| in 4000 trials with n ≤ 11, and Lemma 3.2 in 3000 trials with n ≤ 7; no violation.
- **End-to-end control of Lemma 3.1** (60 digits, outside the repository): F = [0,ν) with 1/ν = 4, 8, 12, 16, 20; Λ a Golomb ruler with 10 marks or a greedy set with 14 points (R = 1); f the extremal function for F; n = dim W(S) (from 2 to 7) and s = ν/(4n). The inequalities (3.1), ‖h‖ ≤ 8ⁿ‖g‖ and dim W ≤ 4R(1−μ)/μ held in all 10 cases. Example: for 1/ν = 20 and the greedy set, ∫_F|f|² = 8.3·10^{−15}‖f‖², and the combination g of 7 translates has ‖g‖ = 1.5·10^{−7}‖f‖ on all of 𝕋; the bound (3.1) is 4.7·10^{−6}‖f‖.
- **Several arcs** (evidence only): for 16 random unions of K arcs for each K = 2, 3, 5, 8 (1/ν = 10, 20; three sets Λ with R = 1), log C never exceeded its value for one arc of the same measure. Random unions are not extremal, so this says little about the factor log(2K).
- **Numerical size of log C for one arc and R = 1** (evidence only; smallest eigenvalues of the matrices (sin πν(λ−λ′)/π(λ−λ′)) in high precision):

| Λ | 1/ν | largest ν·log C over the sets tried |
|---|---|---|
| subsets of the sets A_p of Section 6, 3 ≤ n ≤ 32 | 10, 20, 40, 80, 160 | 0.36, 0.41, 0.43, 0.42, 0.43 |
| optimal Golomb rulers with 8 to 11 (1/ν = 40) and 9 to 16 (1/ν = 80) marks | 40, 80 | 0.97, 0.84 |
| greedy search from {0,1,4}: among the candidates in a window (±400; ±600 partly at random), add the integer that increases C most and keeps R = 1; up to 21 and 25 points | 20, 40 | 1.63, 1.44 |

  In the greedy search the values level off: the last seven points (14 to 21) add 0.010 to ν·log C for 1/ν = 20, and the last four points (21 to 25) add 0.003 for 1/ν = 40. For the example of Theorem 6.1, log C is 30.2 for 1/ν = 2000 (n = 3) and 77.1 for 1/ν = 4000 (n = 7); the theorem guarantees 5 and 10.

## 9. Literature

Searches: 22 December 2026, 03:21–03:23 PT, after Sections 2–6 had been saved. No result showed text of this project, and no public copy of it was opened.

- **The known general theorem.** F. L. Nazarov, *Local estimates for exponential polynomials and their applications to inequalities of the uncertainty principle type*, Algebra i Analiz 5 (1993), no. 4, 3–66 (English: St. Petersburg Math. J. 5 (1994), 663–717), Theorem 3.6: for every ε > 0, C(E,Λ) ≤ exp(D(ε,R(Λ))/|E|^{2+ε}) for all measurable E with |E| > 0. I could not open the original (the journal site did not answer), so I took the statement from two quotations: arXiv:1310.7542, Section 2.3 (there with D(ε,R)), and O. Kovrijkine's thesis (Caltech, 2000), Introduction, which gives the number 3.6. Both have the same hypothesis R(Λ) < ∞. For Hadamard lacunary Λ the first source also quotes a bound exp(C log^{10}(2/|E|)) from a 1995 preprint of the same author. This is a smaller class of sets.
- **Comparison.** (a) and (b) need the extra structure (K arcs, or a spectrum in an interval of length N) and give the first power of 1/|E| up to a logarithm, with a linear dependence on R. I found neither statement in the sources seen. I also found no theorem that contains (a) for one arc with the bound exp(C R/|E|). The searches were short, so this is "not found", not "new".
- **Attribution of the method.** Lemma 2.1 is Zygmund's argument in its Hilbert–Schmidt form. The use of almost linearly dependent small shifts (Lemma 3.1) is the technique of Chapter III of Nazarov's paper; it is explained in arXiv:1310.7542, Sections 2.6 and 3, with an approximation by exponential polynomials and a spreading lemma. There the constants have the form (Cn)^{2n}, because all small shifts and a differential equation are used. Here one fixed step and a difference equation give Cⁿ; this removes a further factor log(R/|E|) and gives C·R/|E| for one arc. The growth step for unions of arcs (costs in a geometric series) and the passage to arcs in Lemma 5.1 were found here; I do not know whether they are new.
- **Consequence for the question about log(2K).** By the general theorem, (a) can be replaced by log C(E,Λ) ≤ min{C(R/|E|)log(2K), D(ε,R)|E|^{−2−ε}}. So for fixed |E| and R the constant stays bounded as K → ∞, and the factor log(2K) is not the right order when log K is much larger than |E|^{−1−ε}. The same holds for log(2N) in (b). For smaller K the question stays open here. (This point rests on the quoted theorem, not on Sections 2–6.)

## 10. Versions

The first saved version (02:55 PT) contained the proof of (c) only. A version saved at 03:11 PT listed (a) and (b) as not reconstructed, with Lemma 2.1 and the missing step (a Turán-type bound on W). The missing step was then replaced by Lemma 3.1, which uses the translation invariance of L²_Λ.
