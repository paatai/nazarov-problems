Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): the Killip–Simon functional with polynomial weight (N149)

Started 21 December 2026, 23:41 PT; first version 23:50 PT, complete proofs of all claims 23:57 PT. This is the final version (22 December 2026).
Opened: `blind_statements_A.md`, the rules, and the arXiv source of [NPVY]. No other file of the target, no sheet, no paper, no other target on this subject was opened. Disclosure: at 23:50 PT I listed the target folder by mistake; I saw file names and sizes only.

## 0. Verdicts

| Claim | Verdict | Route |
|---|---|---|
| Theorem 1 | **VALID** | local density = energy of the constant matrix + second differences (reflection symmetry) + O(squares of first differences) |
| Corollary 1 | **VALID** | Theorem 1 |
| Theorem 4 | **VALID** | local density = energy of the N-periodic matrix J_k + O(|J_{k+1} − J_k|); Thouless formula; edges and gaps from the discriminant |
| Theorem 2 | **VALID** | the matrices p_n = 1 + (n+1)^{−γ} and p_n = 1 + (−1)^n (n+1)^{−γ}, q = 0 |
| Theorem 5 | **VALID** | band edges and complex gap parameters are analytic coordinates near J_0 |
| Theorem 3 | **VALID, and more is true** (Theorem 3′) | exact identity. The hypothesis on the spectrum is not needed, and the converse holds: for A = x⁴ and J ∈ JJ with q = 0, **Λ_A(J) < ∞ ⟺ (r2) and dj ∈ ℓ⁶** |

No correction of the statements is needed. **Additional results (Section 8, not checked by a second reader):** for A = x⁴ the literal criterion "(r2) and dj ∈ ℓ^r" fails on JJ for every r (Proposition 8.1); a complete criterion for all weights whose only zero in [−2,2] is 0 with multiplicity 4 (Theorem 8.2); the missing half of the case (2,1) of Lukic's conjecture on the unit circle, for real coefficients (Corollary 8.4).

Imported in Sections 1–7: [NPVY, Theorem 1.4]; Denisov's theorem; elementary Floquet theory and the inverse function theorem. Not used: OPUC, Lukic, Breuer–Simon–Zeitouni, [NPVY, Corollary 2.3].

## 1. Local densities

C, c > 0 are constants that depend only on A (and on N, where a period N is given); X ≍ Y means cY ≤ X ≤ CY. m = deg A, M = m+2. As in [NPVY, Section 1.2] let
Φ′(z) = zA(z) − (1/π)∫_{−2}^{2} (A(x)−A(z))/(x−z) √(4−x²) dx, Φ(0) = 0, a = (1/π)∫_{−2}^{2} A(x)√(4−x²) dx > 0; deg Φ = M.

For real sequences p_j > 0, q_j (j ∈ ℤ) let J also denote the two-sided matrix Jδ_n = p_nδ_{n−1} + q_nδ_n + p_{n+1}δ_{n+1}, and

  e_n(J) = ⟨(Φ(J) − Φ(J_0))δ_n, δ_n⟩ − (a/2) log(p_n p_{n+1}).

(i) e_n is a real-analytic function of the p_j, q_j with |j−n| ≤ M, the same function for every n, and e_n(J_0) = 0.
(ii) (Reflection.) e_n does not change if q_{n+j} ↔ q_{n−j} and p_{n+j} ↔ p_{n+1−j} for all j: conjugate J with δ_{n+j} → δ_{n−j}.
(iii) For a half-line matrix and n > M the same formula holds, whatever the continuation to negative indices is (closed walks of length ≤ M from n do not reach −1).
(iv) (Telescoping.) Let f = f(x_1,…,x_l) be continuous with f(0) = 0 and Σ_{n∈ℤ} f(x_{n+1},…,x_{n+l}) = 0 for all finitely supported x. Then f(x_1,…,x_l) = g(x_1,…,x_{l−1}) − g(x_2,…,x_l) with a continuous g, g(0) = 0. Indeed, for y = (y_1,y_2,…) with finitely many non-zero entries let F(y) = Σ_{k≥0} f(y_{k+1},…,y_{k+l}). The sum over ℤ for the extension of y by zeros is 0, so F(y) depends on y_1,…,y_{l−1} only; and F(y) − F(y_2,y_3,…) = f(y_1,…,y_l). So local densities with the same total sum (trace) for all finite perturbations are interchangeable in Lemma 1 when p_n → 1, q_n → 0.

**Lemma 1.** Let J be a half-line matrix with p_n → 1, q_n → 0. Then J ∈ JJ, and Λ_A(J) < ∞ if and only if Σ_{n>M} e_n(J) converges. If J ∈ JJ and Λ_A(J) < ∞, then p_n → 1 and q_n → 0.
*Proof.* J − J_0 is compact, so σ_ess(J) = [−2,2] and J ∈ JJ. For k > M the k-th term of the series (11) of [NPVY] is ⟨(Φ(J)−Φ(J_0))e_k,e_k⟩ − a log p_{k+1} = e_k(J) + (a/2)(log p_k − log p_{k+1}), and the last terms have a convergent sum. Now use [NPVY, Theorem 1.4]. For the second statement: the negative part of log(√(4−x²)/(2πσ′_ac)) is integrable against A√(4−x²)dx (log⁺t ≤ t), so Λ_A(J) < ∞ gives σ′_ac > 0 almost everywhere where A ≠ 0, that is, a.e. on [−2,2]. Moreover σ_ess(J) = [−2,2], because X is discrete with accumulation points only at ±2. Denisov's theorem applies. ∎

**Lemma 2 (energy of a periodic matrix).** Let J be two-sided and N-periodic, k its density of states (∫f dk = (1/N)Σ_{n=1}^N ⟨f(J)δ_n,δ_n⟩) and γ(x) = ∫log|x−t| dk(t) − (1/N)Σ_{n=1}^N log p_n ≥ 0 its Lyapunov exponent. Then

  E_A(J) := (1/N) Σ_{n=1}^N e_n(J) = (1/π) ∫_{−2}^{2} γ(x)A(x)√(4−x²) dx + ∫_{|x|>2} F_A dk ≥ 0.

*Proof.* By [NPVY, (9)], A(z)√(z²−4) = (1/π)∫_{−2}^{2} A(x)√(4−x²)/(x−z) dx + Φ′(z). Hence the derivative of (1/π)∫_{−2}^2 A(x)√(4−x²) log(z−x) dx in the upper half-plane is Φ′(z) − A(z)√(z²−4). Take real parts and go to the real line; there √(z²−4) is positive for z > 2, imaginary on (−2,2), and negative for z < −2. With F_A := 0 on [−2,2] this gives for all real z

  U(z) := (1/π)∫_{−2}^{2} A(x)√(4−x²) log|z−x| dx = Φ(z) − F_A(z) + const.

Integrate against dk − dk_0, where k_0 belongs to J_0 and is supported on [−2,2]: ∫Φ dk − ∫Φ dk_0 = ∫U dk − ∫U dk_0 + ∫F_A dk. By Fubini and the definition of γ, ∫U dk = (1/π)∫A√(4−x²)(γ(x) + (1/N)Σlog p_n)dx, and ∫U dk_0 = 0, because the Lyapunov exponent of J_0 vanishes on [−2,2]. Hence ∫Φ dk − ∫Φ dk_0 − (a/N)Σlog p_n is the right-hand side, and it is also (1/N)Σe_n(J). ∎

## 2. Periodic matrices near J_0

Fix N ≥ 1. X = (p_1,…,p_N; q_1,…,q_N) ∈ ℝ^{2N}, J_X is the N-periodic matrix, X_0 = (1,…,1;0,…,0). D_X is the discriminant (trace of the transfer matrix over a period), a polynomial of degree N whose coefficients depend continuously on X, with D_{X_0}(2cos θ) = 2cos Nθ. Standard facts: the spectrum is {|D_X| ≤ 2}; D_X has N−1 real critical points and |D_X| ≥ 2 there; γ = (1/N) arcosh(|D_X|/2) off the spectrum and γ = 0 on it; dk = |D_X′| dx/(πN√(4−D_X²)) on the spectrum. x_l = 2cos(πl/N).

**Lemma 3.** There is ε_0 > 0 such that for |X − X_0| ≤ ε_0 the spectrum of J_X is [E_−,E_+] without N−1 (possibly empty) intervals (a_l,b_l), a_l ≤ b_l, 1 ≤ l ≤ N−1, with |E_± ∓ 2|, |a_l−x_l|, |b_l−x_l| ≤ C|X−X_0|, and with g_l = b_l−a_l, d_l = dist(x_l,[a_l,b_l]), 0⁰ = 1,

  E_A(J_X) ≍ |E_+−2|^{μ(2)+2} + |E_−+2|^{μ(−2)+2} + Σ_{l=1}^{N−1} g_l² (g_l+d_l)^{μ(x_l)}.

*Proof.* E_±, a_l, b_l are the solutions of D_X = ±2, that is, eigenvalues of the symmetric N×N matrices of J_X on the N-periodic and N-antiperiodic sequences; so they move by at most C|X−X_0|.

*Gaps.* D″_{X_0}(x_l) = −(−1)^l N²/(2 sin²(πl/N)) ≠ 0. So for small |X−X_0| the function f = (−1)^l D_X has −κ_2 ≤ f″ ≤ −κ_1 < 0 on a fixed neighbourhood I_l of x_l, and its critical point there has f ≥ 2. Hence {x ∈ I_l : f(x) > 2} = (a_l,b_l) (empty if max f = 2; then a_l = b_l is the critical point), and by interpolation f(x) − 2 = (x−a_l)(b_l−x)Q(x) with κ_1/2 ≤ Q ≤ κ_2/2. So γ(x) ≍ ((x−a_l)(b_l−x))^{1/2} on (a_l,b_l). Near x_l, A(x)√(4−x²) ≍ |x−x_l|^{μ}, μ = μ(x_l). The contribution of the gap to E_A is therefore ≍ ∫_{a_l}^{b_l} ((x−a_l)(b_l−x))^{1/2}|x−x_l|^{μ}dx. It is ≤ Cg_l²(g_l+d_l)^μ, since |x−x_l| ≤ g_l+d_l on the gap. It is ≥ cg_l²(g_l+d_l)^μ, since on one of the intervals [a_l+g_l/8, a_l+3g_l/8], [b_l−3g_l/8, b_l−g_l/8] we have |x−x_l| ≥ (g_l+d_l)/8 (take the one in the half of the gap that is farther from x_l).

*Edges.* D′_{X_0}(2) = N², so D_X′ ≍ 1 near 2, E_+ is the only solution of D_X = 2 there, γ(x) ≍ (x−E_+)^{1/2} for E_+ ≤ x ≤ 2 and dk ≍ (E_+−x)^{−1/2}dx for 2 ≤ x < E_+. If E_+ < 2, the contribution to E_A is ≍ ∫_{E_+}^2 (x−E_+)^{1/2}(2−x)^{μ(2)+1/2}dx ≍ (2−E_+)^{μ(2)+2}. If E_+ > 2, then F_A(x) ≍ (x−2)^{μ(2)+3/2}, and the contribution is ≍ ∫_2^{E_+}(x−2)^{μ(2)+3/2}(E_+−x)^{−1/2}dx ≍ (E_+−2)^{μ(2)+2}. The same holds at −2.

In the rest of [−2,2], |D_{X_0}| ≤ 2−c, so |D_X| < 2 and γ = 0. Beyond the edge neighbourhoods |D_X| > 2. Lemma 2 gives the claim. ∎

**Lemma 4 (coordinates).** There are complex-valued real-analytic functions G_1,…,G_{N−1} near X_0 with g_l = 2|G_l|, such that Ψ(X) = (E_+−2, E_−+2, G_1,…,G_{N−1}) ∈ ℝ²×ℂ^{N−1} is a real-analytic diffeomorphism of a neighbourhood of X_0 onto a neighbourhood of 0. In particular |X−X_0| ≍ |E_+−2| + |E_−+2| + Σ_l g_l near X_0.
*Proof.* Let 1 ≤ l ≤ N−1 and let J_X^{(l)} be J_X on the space of sequences u with u_{n+N} = (−1)^l u_n and the scalar product Σ_{n=1}^N u_n v̄_n. It is Hermitian and commutes with complex conjugation. For X = X_0, x_l is a double eigenvalue with orthonormal eigenvectors f_±(n) = N^{−1/2}e^{±iθn}, θ = πl/N. Let P_X be the spectral projection of J_X^{(l)} for the eigenvalues near x_l (real-analytic in X, rank 2), P_0 = P_{X_0}, and W_X = P_XP_0(P_0P_XP_0)^{−1/2}, an isometry of Ran P_0 onto Ran P_X, real-analytic in X, commuting with conjugation, W_{X_0} = id. The operator M_X = W_X*J_X^{(l)}W_X on Ran P_0 is Hermitian with eigenvalues a_l ≤ b_l. Because it commutes with conjugation, ⟨M_Xf_+,f_+⟩ = ⟨M_Xf_−,f_−⟩ is real; put G_l(X) = ⟨M_Xf_+,f_−⟩. So g_l = b_l−a_l = 2|G_l|.

Derivative at X_0. The derivative of W_X at X_0 maps Ran P_0 into its orthogonal complement (P_0W_X = (P_0P_XP_0)^{1/2} has derivative 0), and J_{X_0}^{(l)} leaves both spaces invariant. So the derivative of M_X in the direction (δp,δq) is P_0 δJ P_0, and with x_{2n} = 2δp_n, x_{2n+1} = δq_n (a real 2N-periodic sequence) and x̂(l) = Σ_{j=2}^{2N+1} x_j e^{iπlj/N}:

  dG_l = (1/N)Σ_{n=1}^N (δp_n e^{iθ(2n−1)} + δq_n e^{2iθn} + δp_{n+1}e^{iθ(2n+1)}) = (e^{−iθ}/N) x̂(l).

For the simple eigenvalues E_+ (eigenvector 1) and E_− (eigenvector (−1)^n): dE_+ = (1/N)Σ(2δp_n+δq_n) = x̂(0)/N, dE_− = −(1/N)Σ(2δp_n−δq_n) = −x̂(N)/N. A real 2N-periodic sequence x is determined by x̂(0), x̂(N) ∈ ℝ and x̂(1),…,x̂(N−1) ∈ ℂ, and these can be prescribed arbitrarily. So dΨ(X_0) is bijective. ∎

## 3. Theorem 1 and Corollary 1

**Step 1: p_n → 1 and q_n → 0 in both directions.** If Λ_A(J) < ∞, this is Lemma 1. If the two sums are finite, then 2(p_n−1) ± q_n → 0.

**Step 2: Σ_n (e_n(J) − E(p̄_n,q_n)) converges,** where p̄_n = (p_n+p_{n+1})/2 and E(p,q) = e_n at the constant sequence (p,q) = E_A(J_{p,q}). For 1 ≤ j ≤ M let α_j(p,q) and β_j(p,q) be the derivatives of e_n with respect to p_{n+j} and q_{n+j} at the constant sequence (p,q). By (ii) they are also the derivatives with respect to p_{n+1−j} and q_{n−j}. With y_n = (p̄_n,q_n), Taylor's formula at the constant sequence y_n gives

  e_n(J) = E(y_n) + Σ_{j=1}^M α_j(y_n)[p_{n+j} + p_{n+1−j} − p_n − p_{n+1}] + Σ_{j=1}^M β_j(y_n)[q_{n+j} + q_{n−j} − 2q_n] + O(ρ_n²), ρ_n = Σ_{|i|≤M}(|Dp_{n+i}| + |Dq_{n+i}|),

for large n; the constants are uniform, because the p's are near 1 and the q's are bounded. The last term is summable. The first bracket is r_{n+1} − r_{n+1−j} with r_i = p_{i+j−1} − p_i, the second one is s_n − s_{n−j} with s_i = q_{i+j} − q_i; r, s ∈ ℓ². Summation by parts:

  Σ_{n=n_0}^K α_j(y_n)(r_{n+1} − r_{n+1−j}) = Σ_{n=n_0}^{K−j} (α_j(y_n) − α_j(y_{n+j})) r_{n+1} + Σ_{n=K−j+1}^{K} α_j(y_n) r_{n+1} − Σ_{n=n_0−j}^{n_0−1} α_j(y_{n+j}) r_{n+1}.

The first sum converges absolutely as K → ∞, since |α_j(y_n) − α_j(y_{n+j})| ≤ C|y_n − y_{n+j}| is in ℓ²; the second one tends to 0; the third one is constant. The same holds for the β-terms.

**Step 3.** E ≥ 0 by Lemma 2. So by Lemma 1 and Step 2, Λ_A(J) < ∞ ⟺ Σ_n E(p̄_n,q_n) < ∞. For N = 1 the spectrum of J_{p,q} is [q−2p, q+2p], so Lemma 3 says E(p,q) ≍ |2(p−1)+q|^{μ_++2} + |2(p−1)−q|^{μ_−+2} near (1,0). Finally 2(p̄_n−1) = 2(p_n−1) + Dp_n and Dp ∈ ℓ² ⊂ ℓ^{μ_±+2}, so p̄_n may be replaced by p_n. ∎

*Remark (what the reflection does).* The first-order terms define a 1-form in the (p,q)-plane, evaluated along the path (p_n,q_n). For slowly rotating coefficients Σ|Dp_n|²+|Dq_n|² can be finite while the sum of the areas of the loops diverges. So the argument needs that this form is exact; (ii) gives it.

**Corollary 1.** A = (4−x²)^{2k} has μ_± = 2k, and the two sums with exponent 2k+2 are finite if and only if p_n−1, q_n ∈ ℓ^{2k+2}. ∎

## 4. Theorem 4

J ∈ JJ by Lemma 1. Let X_k = (p_{kN+i}; q_{kN+i})_{1≤i≤N}, so J_k = J_{X_k}, X_k → X_0 and Σ_k|X_{k+1}−X_k| < ∞. Choose L with LN ≥ M. For k ≥ L+1, Σ_{i=1}^N e_{kN+i}(J) = f(X_{k−L},…,X_{k+L}) with a fixed C¹ function f, and f(X,…,X) = N E_A(J_X). Hence

  |Σ_{i=1}^N e_{kN+i}(J) − N E_A(J_k)| ≤ C Σ_{|j|≤L}|X_{k+j}−X_k| ≤ C′ Σ_{j=−L}^{L−1}|X_{k+j+1}−X_{k+j}|,

and this is summable over k. As e_n(J) → 0 and E_A ≥ 0, Σe_n(J) converges if and only if Σ_kE_A(J_k) < ∞. Lemmas 1 and 3 finish the proof; the statements on the spectrum of J_k are in Lemma 3. ∎

## 5. Theorem 2

Let t_n = (n+1)^{−γ}, γ > 0, q = 0. All sequences below satisfy p_n → 1, so J ∈ JJ.

(a) p_n = 1+t_n. As A(±2) = 0, b(±1) = 0, so b(z) = b_1(z)(z²−1) and b(S)x = b_1(S)(S²−1)x. The entries of (S²−1)x are 2Dp_n and one more number, so (r2) holds. By Theorem 1, Λ_A(J) < ∞ ⟺ Σt_n^{μ_++2} + Σt_n^{μ_−+2} < ∞ ⟺ γ(min(μ_+,μ_−)+2) > 1. And dj ∈ ℓ^r ⟺ γr > 1. If the equivalence holds for r, then for all γ > 0 the two conditions agree, so r = min(μ_+,μ_−)+2.

(b) p_n = 1+(−1)^n t_n. As A(0) = 0, b(±i) = 0, so b(z) = b_2(z)(z²+1), and the entries of (S²+1)x are 2(−1)^n(t_n−t_{n+1}) and one more number; (r2) holds. Theorem 4 applies with N = 2. For a 2-periodic matrix with q = 0, D(x) = (x²−p_1²−p_2²)/(p_1p_2), so E_± = ±(p_1+p_2) and the gap is (−|p_1−p_2|, |p_1−p_2|). Here p_1 = 1−t_{2k+1}, p_2 = 1+t_{2k+2}: |E_±∓2| = t_{2k+1}−t_{2k+2} is summable, d_1 = 0 and g_1 = 2(t_{2k+1}+t_{2k+2}). So Λ_A(J) < ∞ ⟺ Σt_n^{μ_0+2} < ∞ ⟺ γ(μ_0+2) > 1. If the equivalence holds for r, then r = μ_0+2.

If μ_0 ≠ min(μ_+,μ_−), (a) and (b) contradict each other, so there is no r, already within the class q = 0. ∎

## 6. Theorem 5

*(r2) for the matrices of Theorem 4.* A vanishes at all x_l, so b vanishes at e^{±iπl/N}, 0 ≤ l ≤ N, that is, at all 2N-th roots of unity. Hence b(z) = b_1(z)(z^{2N}−1). The entries of (S^{2N}−1)x are 2(p_{n+N}−p_n), q_{n+N}−q_n and finitely many others; they are summable, so b(S)x ∈ ℓ².

*(a)* Suppose the equivalence holds with some r ∈ [1,∞). Fix l ∈ {0,…,N}. For small t ≥ 0 let X(t) = Ψ^{−1}(v), where v has the entry t at the place of E_+−2 (l = 0), of E_−+2 (l = N), or of G_l (1 ≤ l ≤ N−1), and zeros elsewhere. X(t) is Lipschitz in t and |X(t)−X_0| ≍ t. Let t_k = (k+K)^{−γ} with large K, and let J have the blocks X_k = X(t_k) and q_0 = 0. Then Σ_n(|p_{n+N}−p_n|+|q_{n+N}−q_n|) ≤ C + CΣ|t_{k+1}−t_k| < ∞, so Theorem 4 applies and (r2) holds. In the sum of Theorem 4 only the term with the index l is not zero. For l = 0, N it is t_k^{μ(x_l)+2}; for 1 ≤ l ≤ N−1 it is g_l²(g_l+d_l)^{μ(x_l)} with g_l = 2t_k and d_l ≤ Ct_k (Lemma 3), hence ≍ t_k^{μ(x_l)+2}. So Λ_A(J) < ∞ ⟺ γ(μ(x_l)+2) > 1, while dj ∈ ℓ^r ⟺ γr > 1. Hence r = μ(x_l)+2 for every l, and all multiplicities are equal.

*(b)* Let all multiplicities be μ (≥ 2). By Theorem 4, Λ_A(J) < ∞ ⟺ Σ_kT_k < ∞, T_k = |E_+−2|^{μ+2}+|E_−+2|^{μ+2}+Σ_lg_l²(g_l+d_l)^μ. By Lemma 3, T_k ≤ C|X_k−X_0|^{μ+2}. By Lemma 4 and g_l^{μ+2} ≤ g_l²(g_l+d_l)^μ, T_k ≥ c|X_k−X_0|^{μ+2}. So Σ_kT_k < ∞ ⟺ dj ∈ ℓ^{μ+2}. ∎

(Theorem 2 is the case N = 2 of (a), realized inside the class q = 0.)

## 7. Theorem 3, in a stronger form

**Theorem 3′.** Let A(x) = x⁴ and let J ∈ JJ with q_n = 0 for all n. Then Λ_A(J) < ∞ if and only if p_n+2p_{n+1}+p_{n+2}−4 ∈ ℓ² (this is (r2)) and p_n−1 ∈ ℓ⁶.

So in Theorem 3 the hypothesis that the spectrum is exactly [−2,2] can be dropped, and the implication can be reversed.

**7.1. (r2).** A(2cos φ) = 16cos⁴φ = |1+e^{2iφ}|⁴; all zeros of b lie on the circle, so b(z) = ±z^k(1+z²)², and (b(S)x)_{2n−k} = ±2(p_n+2p_{n+1}+p_{n+2}−4).

**7.2. The density.** Here a = 4 and Φ(z) = z⁶/6 − z⁴/2 − z². With u_n = p_n², counting closed walks gives, up to a telescoping sum as in (iv), Σe_n(J) = ΣD_n with

  D_n = u_n³/3 + u_n²u_{n+1} + u_nu_{n+1}² + u_nu_{n+1}u_{n+2} − u_n² − 2u_nu_{n+1} − 2u_n − 2log u_n + 5/3.

Let E_2(u,v) = ½[(u³+v³)/3 + 3uv(u+v) − (u+v)² − 2uv − 2(u+v) − 2log(uv) + 10/3], the energy per site of the 2-periodic matrix with p² = u, v. Then with 𝒢(u,v) = u³/6 − u²/2 − u − log u − uv²/2,

  **D_n = E_2(u_n,u_{n+1}) − ½u_{n+1}(u_{n+2}−u_n)² + 𝒢(u_n,u_{n+1}) − 𝒢(u_{n+1},u_{n+2}).**  (7.1)

This is an identity of polynomials and logarithms; it is checked by expanding (`code_blind_A/thm3_identity.py`). So for p_n → 1, Σe_n(J) converges if and only if Σd_n converges, d_n = E_2(u_n,u_{n+1}) − ½u_{n+1}(u_{n+2}−u_n)².

**7.3. Variables.** y_n = p_n−1, W_n = (y_n+y_{n+1})/2, C_n = (y_{n+1}−y_n)/2, V_n = (W_n+W_{n+1})/2 = (p_n+2p_{n+1}+p_{n+2}−4)/4. So y_n = W_n−C_n and y_{n+1} = W_n+C_n. Assume p_n → 1.

*The energy.* With R = (1+W)², z = C² one has u+v = 2(R+z), uv = (R−z)², and

  E_2 = ε(R) + (2/R)(R−1)²(R+1)·z + R^{−2}(R−1)²(2R+1)·z² + (10/3 + 2/(3R³))·z³ + Σ_{k≥4}(2/k)(z/R)^k, ε(R) = (10/3)R³ − 3R² − 2R − 2log R + 5/3.

Since ε((1+W)²) = 32W² + (160/3)W³ + 48W⁴ + O(|W|⁵) and R−1 = 2W+W²,

  E_2(u_n,u_{n+1}) = 32W² + (160/3)W³ + 48W⁴ + 16W²C² + 4C⁶ + O(|W|⁵ + |W|³C² + W²C⁴ + |W|C⁶ + C⁸), W = W_n, C = C_n.  (7.2)

*The square.* p_{n+2}−p_n = 2(W_{n+1}−W_n) and p_n+p_{n+2} = 2(1−y_{n+1}+2V_n). With y = y_{n+1}, V = V_n, θ = y²−2V(1+y):

  ½u_{n+1}(u_{n+2}−u_n)² = 8(W_{n+1}−W_n)²[(1+y)(1−y+2V)]² = 8(W_{n+1}−W_n)²(1−θ)², and (W_{n+1}−W_n)² = 2W_n²+2W_{n+1}²−4V_n².  (7.3)

Therefore

  d_n = 32V² + [E_2−32W_n²] + 8(W_{n+1}−W_n)²(2θ−θ²) + 16(W_n²−W_{n+1}²).

*The cubic term.* W_{n+1} = 2V−W gives W_n³+W_{n+1}³ = 2V(3W²−6VW+4V²), so (160/3)W_n³ = 160VW² + O(V²(|V|+|W|)) + (80/3)(W_n³−W_{n+1}³).

*The term with θ.* (W_{n+1}−W_n)² = 4(V−W)². Let ρ_n = |y_n|+|y_{n+1}|+|y_{n+2}| → 0. Since |θ| ≤ C(y²+|V|) and |VWy²| ≤ ρ_n|V||Wy|,
32(V−W)²(2θ−θ²) = 64W²y² − 128VW² + O(ρ_n)(V²+W⁴+W²y²).

Altogether, with **Q_n = V_n² + W_n⁴ + W_n²y_{n+1}² + W_n²C_n² + C_n⁶**,

  d_n = 32V² + 32VW² + 48W⁴ + 64W²y² + 16W²C² + 4C⁶ + (telescoping, with convergent sum) + O(ρ_n)Q_n.  (7.4)

As 32V²+32VW²+48W⁴ ≥ 16V²+32W⁴, the main part is ≍ Q_n. Hence: **if p_n → 1, then Σe_n(J) converges if and only if ΣQ_n < ∞.**

**7.4. ΣQ_n < ∞ ⟺ V ∈ ℓ² and y ∈ ℓ⁶.** (⟹) C ∈ ℓ⁶ and W ∈ ℓ⁴ ⊂ ℓ⁶, so y_n = W_n−C_n is in ℓ⁶. (⟸) W, C ∈ ℓ⁶. Let z_n = (−1)^ny_n and δ_n = z_n−z_{n+1}; then |δ_n| = 2|W_n| and |δ_n−δ_{n+1}| = 4|V_n|. Summation by parts and Hölder's inequality (1/6+1/3+1/2 = 1):

  Σ_{n=1}^K|δ_n|³ = Σ_{n=1}^K|δ_n|δ_n(z_n−z_{n+1}) ≤ C + Σ_{n=2}^K|z_n|(|δ_n|+|δ_{n−1}|)|δ_n−δ_{n−1}| ≤ C + 8‖y‖_6‖V‖_2(Σ_{n=1}^K|δ_n|³)^{1/3},

so W ∈ ℓ³. Hence W⁴ ∈ ℓ¹, and ΣW²y², ΣW²C² ≤ ‖W‖_3²·(‖y‖_6²+‖C‖_6²) < ∞. ∎

**7.5. End of the proof.** If Λ_A(J) < ∞, then p_n → 1 (Lemma 1), Σe_n converges, ΣQ_n < ∞, and 7.4 gives (r2) and dj ∈ ℓ⁶. Conversely, dj ∈ ℓ⁶ gives p_n → 1, and 7.4, 7.3, Lemma 1 give Λ_A(J) < ∞. ∎

## 8. Beyond the statements: the weight x⁴ on all of JJ

This section is an addition and is not needed for the verdicts. It shows what is true for A = x⁴ without the restriction q = 0. No second reader has checked it.

### 8.1. For A = x⁴ the literal form fails

**Proposition 8.1.** Suppose A(0) = 0 and μ_0 > 2min(μ_+,μ_−)+2; for example A(x) = x⁴ (μ_0 = 4, μ_± = 0). Then for no r ∈ [1,∞) is the statement "for all J ∈ JJ: Λ_A(J) < ∞ if and only if (r2) holds and dj ∈ ℓ^r" true.
*Proof.* Let t_n = (n+1)^{−γ}. For p_n = 1+(−1)^n t_n, q = 0, Section 5(b) (which uses only A(0) = 0) gives r = μ_0+2. Now let p_n = 1 and q_n = (−1)^n t_n. The entries of (S²+1)x are (−1)^n(t_n−t_{n+1}) and one more number, so (r2) holds. Apply Theorem 4 with N = 2. The two q-values of J_k are s∓h with s = (t_{2k+2}−t_{2k+1})/2, h = (t_{2k+1}+t_{2k+2})/2, and D(x) = (x−s)²−h²−2. So E_± = s±√(4+h²), and the gap is (s−h,s+h). As Σ|s| < ∞ and E_±−s∓2 = ±h²/4+O(h⁴), the sum in Theorem 4 is finite if and only if Σ_n(t_n^{2μ_++4}+t_n^{2μ_−+4}+t_n^{μ_0+2}) < ∞, that is, γ(2min(μ_+,μ_−)+4) > 1. Hence r = 2min(μ_+,μ_−)+4 < μ_0+2, a contradiction. ∎

So the reason here is not that the multiplicities at points where A vanishes are different, as in Theorems 2 and 5. An alternating q opens the gap at 0 with first order and moves the band edges with second order, and at ±2 the weight does not vanish.

### 8.2. A complete criterion

**Theorem 8.2.** Let A be a weight whose only zero in [−2,2] is the point 0, with multiplicity 4 (for example A = x⁴), and let J ∈ JJ. Then Λ_A(J) < ∞ if and only if
 (i) p_n−1 ∈ ℓ⁶ and q_n ∈ ℓ⁶,
 (ii) q_{n−1}+2q_n+q_{n+1} ∈ ℓ²,
 (iii) p_n+2p_{n+1}+p_{n+2}−4+½q_n² ∈ ℓ².
In particular, if (r2) holds, then Λ_A(J) < ∞ if and only if p_n−1 ∈ ℓ⁶ and q_n ∈ ℓ⁴.

(For these weights b(z) = (1+z²)²b_1(z), b_1 ≠ 0 on the circle, so (r2) says that (ii) holds and p_n+2p_{n+1}+p_{n+2}−4 ∈ ℓ². With (iii) this means q² ∈ ℓ². For q = 0 the theorem is Theorem 3′; the proof in Section 7 is independent of this one and can be checked by hand.)

*Reduction to A = x⁴.* Let 𝓛 = log(√(4−x²)/(2πσ′_ac)). Since 𝓛_−√(4−x²) ≤ 2πσ′_ac is integrable, Λ_A(J) < ∞ means that ΣF_A(x), x ∈ X, and ∫𝓛_+A√(4−x²)dx are finite, and all but finitely many points of X lie in [−2−ε,2+ε]. So if A_1 ≍ A_2 on [−2−ε,2+ε], then Λ_{A_1}(J) < ∞ ⟺ Λ_{A_2}(J) < ∞. (In general, finiteness of Λ_A depends only on the zeros of A in [−2,2] and their multiplicities.)

*Density.* Let h_k be the complete homogeneous symmetric polynomials, u_n = p_n². Counting closed walks with flat steps gives Σe_n(J) = ΣD_n up to telescoping sums (iv), D_n = J_6/6 − J_4/2 − J_2 − 4log p_n + 5/3 with
J_6 = 2u_n³+6u_n²u_{n+1}+6u_nu_{n+1}²+6u_nu_{n+1}u_{n+2}+3u_n²h_2(q_{n−1},q_{n−1},q_n,q_n)+6u_nu_{n+1}h_2(q_{n−1},q_n,q_n,q_{n+1})+6u_nh_4(q_{n−1},q_n)+q_{n−1}⁶,
J_4 = 2u_n²+4u_nu_{n+1}+4u_nh_2(q_{n−1},q_n)+q_{n−1}⁴, J_2 = 2u_n+q_{n−1}².

*Variables.* Put **y_n = p_n−1+q_{n−1}²/8** and, at the index n,
Y = y_{n+1}, W = (y_n+y_{n+1})/2, V = (y_n+2y_{n+1}+y_{n+2})/4, Q = q_n, S = (q_{n−1}+q_n)/2, Z = (q_{n−1}+2q_n+q_{n+1})/4.
D_n is an analytic function of these six variables. The shift n → n+1 acts by Y → 4V−2W−Y, W → 2V−W, Q → 4Z−2S−Q, S → 2Z−S. Give Y, Q the weight 1, W, S the weight 2, V, Z the weight 3; the weight of a monomial is the sum of the weights of its factors.

*Identity.* There is a polynomial 𝒢(Y,W,Q,S) with 𝒢(0) = 0 such that

  D_n = 𝒢_n − 𝒢_{n+1} + P_n + R_n,  (8.1)
  P_n = (1/16)(4Y²+Q²)³ + 32(V+QS/4)² + 8(Z−YS)² + 80Y²W² + 16YQWS + 12Q²W² + 12Y²S² + 5Q²S²,

where the Taylor series of R_n at 0 contains only monomials of weight ≥ 7. This is a finite computation with rational numbers (`x4_identity.py`; a second exact check with other code is `x4_identity_check.py`, and a floating point check with 60 digits is in `x4_tests.py`). One can take
𝒢 = 4Y
 − 12W − ½Q²
 + (4/3)Y³ + ½YQ² − 4YW + QS
 + 3Y⁴ + (3/2)Y²Q² − (1/8)Q⁴ + (3/2)Q²W − YQS + 12W² − S²
 − (8/5)Y⁵ − (3/2)Y³Q² − (11/16)YQ⁴ − 16Y³W − 4YQ²W − 4Y²QS + (11/8)Q³S − 16YW² − 3YS² − 2QWS
 + 12Y⁴W + 6Y²Q²W + Q⁴W + 4Y³QS + 5YQ³S + 32W³ + 14WS²
(one line for each weight 1,…,6).

*Positivity.* 16(YW)(QS) ≥ −16Y²W²−4Q²S². So P_n ≥ c_0M_n with an absolute constant c_0 > 0 and

  M_n = V²+Z²+(Y²+Q²)³+(Y²+Q²)(W²+S²).

*Sequences.* Let ζ_n = (−1)^n(y_{n+1},q_n) ∈ ℝ² and d_n = ζ_n−ζ_{n−1}. Then |ζ_n| = |(Y,Q)|, |d_n| = 2|(W,S)|, |d_{n+1}−d_n| = 4|(V,Z)|.

**Lemma 8.3.** For every δ > 0 there are ρ_0 > 0 and C such that, if ρ = sup_{n≥n_0−1}|ζ_n| ≤ ρ_0, then Σ_{n=n_0}^K|d_n|⁴ ≤ δΣ_{n=n_0}^KM_n + C for all K > n_0.
*Proof.* Let L ≥ 2 and n_0 ≤ n ≤ K−L. For 0 ≤ j < L, |ζ_{n+j}−ζ_n−jd_n| and |d_{n+j}−d_n| are at most LΣ_{i=n}^{n+L−1}|d_{i+1}−d_i|. Since Σ_{j<L}|ζ_n+jd_n|² ≥ |d_n|²·min_tΣ_{j<L}(t+j)² = |d_n|²L(L²−1)/12, we get, after multiplication by |d_n|² ≤ 4ρ² and with |d_n|² ≤ 2|d_{n+j}|²+2|d_{n+j}−d_n|²,
|d_n|⁴L(L²−1)/12 ≤ 4Σ_{j<L}|d_{n+j}|²|ζ_{n+j}|² + C_Lρ²Σ_{i=n}^{n+L−1}|d_{i+1}−d_i|².
Sum over n; the last L terms are at most L(2ρ)⁴. So Σ|d_n|⁴ ≤ (48/(L²−1))Σ|d_n|²|ζ_n|²+C_Lρ²Σ|d_{n+1}−d_n|²+16Lρ⁴. Here |d_n|²|ζ_n|² ≤ 4M_n and |d_{n+1}−d_n|² ≤ 16M_n. Choose L large, then ρ_0 small. ∎

*The error R_n.* Let a = |(Y,Q)|, b = |(W,S)|, c = |(V,Z)|, all ≤ Cρ. Every monomial of weight ≥ 7 is a product of a monomial of weight 7, 8 or 9 and factors ≤ 1, so |R_n| is at most C times a finite sum of terms a^ib^jc^k with i+2j+3k ≥ 7. For every ε > 0 each of them is ≤ (ε+C_ερ)(a⁶+a²b²+c²)+C_εb⁴:
k ≥ 2: ≤ Cρc². k = 1: ≤ εc²+C_εa^{2i}b^{2j} with i+2j ≥ 4, and a^{2i}b^{2j} ≤ Cρa⁶ if j = 0, ≤ Cρa²b² if i, j ≥ 1, ≤ Cb⁴ if i = 0. k = 0: a⁷ ≤ ρa⁶; a⁵b ≤ a(a⁶+a²b²); a³b² ≤ ρa²b²; ab³ ≤ εa²b²+C_εb⁴; b⁴.
With Lemma 8.3 (first ε, then δ, then ρ_0): if ρ ≤ ρ_0, then Σ_{n=n_0}^K|R_n| ≤ (c_0/2)Σ_{n=n_0}^KM_n+C for all K.

*Necessity.* Let Λ_A(J) < ∞. By Lemma 1, p_n → 1, q_n → 0 and Σ D_n converges. Take n_0 with ρ ≤ ρ_0. The sums Σ_{n=n_0}^K(P_n+R_n) = Σ_{n=n_0}^KD_n−𝒢_{n_0}+𝒢_{K+1} are bounded, and they are ≥ (c_0/2)Σ_{n=n_0}^KM_n−C. So ΣM_n < ∞: V, Z ∈ ℓ² and y_n, q_n ∈ ℓ⁶. This gives (i) and (ii).

*Sufficiency.* Let (i)–(iii) hold. As in 7.4, a sequence in ℓ⁶ with second differences in ℓ² has first differences in ℓ³; so S ∈ ℓ³.

*(iii) and V.* If q ∈ ℓ⁶ and S ∈ ℓ³, then q_{n−1}²−q_n² = 2S_n(q_{n−1}−q_n) ∈ ℓ². As 4V_n = p_n+2p_{n+1}+p_{n+2}−4+(q_{n−1}²+2q_n²+q_{n+1}²)/8, under (i) and (ii) condition (iii) is equivalent to V ∈ ℓ². This finishes the necessity. For the sufficiency: V, Z ∈ ℓ² and y, q ∈ ℓ⁶, so d ∈ ℓ³. By Hölder's inequality every term a^ib^jc^k with i+2j+3k ≥ 6 is summable, because i/6+j/3+k/2 ≥ 1. So ΣP_n and ΣR_n converge absolutely, 𝒢_n → 0, ΣD_n converges, and Λ_A(J) < ∞ by Lemma 1. ∎

### 8.3. A consequence on the unit circle

Let μ be a probability measure on the unit circle with infinite support and real Verblunsky coefficients a_0, a_1, … ∈ (−1,1), and let w be the density of its absolutely continuous part with respect to dθ/2π.

**Corollary 8.4.** ∫_0^{2π}(1−cos θ)(1+cos θ)² log w(θ) dθ > −∞ if and only if
 (a) a_n ∈ ℓ⁶, (b) a_n+a_{n−1} ∈ ℓ⁴, (c) a_{n+1}+a_n−a_{n−1}−a_{n−2} ∈ ℓ².

After the rotation a_n → (−1)^{n+1}a_n these are Lukic's conditions in the case (2,1), that is, (1.16)–(1.18) of Breuer, Simon and Zeitouni for the weight (1−cos θ)²(1+cos θ); in their (1.17) S−1 is replaced by (S−1)², which is equivalent in the presence of the other two (their Theorem 2.6). "If" is their Theorem 9.1. "Only if" is the other half of Lukic's conjecture in this case, for real coefficients; I found it in the literature only under additional a priori assumptions (Section 10).

*Transfer.* The measure with the Verblunsky coefficients α_{2n} = 0, α_{2n+1} = a_n has the density w(2φ); it is symmetric, and its image under φ ↦ 2cos φ is the spectral measure of a Jacobi matrix J with q = 0 and spectrum in [−2,2]. The Geronimus relations give p_{n+1}² = (1−a_{n−1})(1+a_n), n ≥ 0, a_{−1} = −1 (Lukic 2016, Section 4; Simon's book, Section 13.1). As 2πσ′_ac(2cos φ) = w(2φ)/|sin φ|,
Λ_{x⁴}(J) = (1/2π)∫_0^π log(2sin²φ/w(2φ))·64cos⁴φ sin²φ dφ, 64cos⁴φ sin²φ = 8(1+cos 2φ)²(1−cos 2φ).
So the left-hand condition says Λ_{x⁴}(J) < ∞. By Theorem 3′ it is equivalent to

  y_n = p_n−1 ∈ ℓ⁶ and V_n = (y_n+2y_{n+1}+y_{n+2})/4 ∈ ℓ².  (8.2)

*Variables.* Let f_n = artanh a_n, g_n = log cosh f_n ∈ [0,f_n²/2], λ_n = 2log p_n. Since log(1±a_n) = ±f_n−g_n,

  λ_{n+1} = f_n−f_{n−1}−g_n−g_{n−1} (n ≥ 1).

Put σ_n = f_n+f_{n−1}, h_n = (f_n−f_{n−1})/2, e_n = σ_{n+1}−σ_n = 2(h_n+h_{n+1}), κ_n = σ_{n+1}−σ_{n−1} = e_n+e_{n−1}. As a = tanh f = f+O(|f|³) is odd and f_n³+f_{n−1}³ = σ_n·O(f_n²+f_{n−1}²), conditions (a)–(c) are equivalent to f ∈ ℓ⁶, σ ∈ ℓ⁴, κ ∈ ℓ². From g = f²/2+O(f⁴), f_n = σ_n/2+h_n, f_{n−1} = σ_n/2−h_n, f_{n+1} = σ_{n+1}−f_n, f_{n−2} = σ_{n−1}−f_{n−1} one gets

  λ_n+2λ_{n+1}+λ_{n+2} = κ_n−γ_n, γ_n := g_{n+1}+3g_n+3g_{n−1}+g_{n−2} = σ_n²+4h_n²+½[(σ_{n+1}+σ_{n−1})e_n−σ_{n−1}κ_n]−h_nκ_n+O(h_n⁴+σ_{n−1}⁴+σ_n⁴+σ_{n+1}⁴),
  λ_{n+1} = 2h_n−(g_n+g_{n−1}), 0 ≤ g_n+g_{n−1} ≤ σ_n²/4+h_n², so λ_{n+1}² = 4h_n²+O(|h_n|σ_n²+|h_n|³+σ_n⁴).  (8.3)

*Only if.* The left-hand condition gives (8.2), in particular (1−a_{n−1})(1+a_n) = p_{n+1}² → 1. This and |a_n| < 1 imply a_n → 0 (Rakhmanov's theorem also gives this). Indeed, let 0 < δ < 1, ε ≤ δ²/2 and |p_{n+1}²−1| ≤ ε for all large n. If a_{n−1} ≥ δ, then a_n ≥ (a_{n−1}−ε)/(1−a_{n−1}) ≥ a_{n−1}+δ²/2; repeated, this contradicts a_n < 1. If a_{n−1} = −b ≤ −δ, then −a_n ≤ (b+ε)/(1+b) ≤ b−δ²/4, so after finitely many steps −a_n < δ; and −a_{n−1} < δ implies −a_n < δ+ε. By 7.4, W_n = (y_n+y_{n+1})/2 ∈ ℓ³; so y_n²−y_{n+1}² = 2W_n(y_n−y_{n+1}) ∈ ℓ² and y_n³+y_{n+1}³ ∈ ℓ². With λ = 2y−y²+(2/3)y³+O(y⁴): λ ∈ ℓ⁶, λ_n+λ_{n+1} ∈ ℓ³, and λ_n+2λ_{n+1}+λ_{n+2}+λ_{n+1}² ∈ ℓ². Insert (8.3):

  κ_n(1+h_n+½σ_{n−1}) = σ_n²+½(σ_{n+1}+σ_{n−1})e_n+(ℓ²-sequence)+O(|h_n|σ_n²+|h_n|³+h_n⁴+σ_{n−1}⁴+σ_n⁴+σ_{n+1}⁴).

By (8.3), |h_n| ≤ |λ_{n+1}|+σ_n² for large n, and e_n = λ_{n+1}+λ_{n+2}+g_{n−1}+2g_n+g_{n+1}. So there are non-negative sequences r ∈ ℓ², ω ∈ ℓ³ such that for every ε > 0 and all n ≥ n_1(ε)

  |e_n| ≤ ω_n+C(σ_n²+σ_{n+1}²), |κ_n| ≤ C(σ_{n−1}²+σ_n²+σ_{n+1}²+(|σ_{n−1}|+|σ_{n+1}|)ω_n+r_n),  (8.4)
  |κ_n(1+h_n+½σ_{n−1})−σ_n²−½(σ_{n+1}+σ_{n−1})e_n| ≤ Cr_n+Cε(σ_{n−1}²+σ_n²+σ_{n+1}²).

Let 𝒜 = Σ_{n=n_1}^Kσ_n⁴. By Hölder's inequality the sums (over n_1 ≤ n ≤ K, neighbouring indices allowed) Σ|σ|³ω, Σσ²ω², Σσ²r, Σ|σ|ωr are at most C_ε(𝒜^{3/4}+1). Multiply the last inequality by σ_n² and sum: 𝒜 ≤ |Σκ_nσ_n²|+Cε𝒜+C_ε(𝒜^{3/4}+1). The first sum is of the same kind: up to boundary terms Σκ_nσ_n² = −Σσ_nσ_{n+1}e_n, and 2Σσ_nσ_{n+1}e_n = Σσ_n(σ_{n+1}e_n+σ_{n−1}e_{n−1}) = Σκ_nσ_n²+Σσ_nκ_n(e_n−e_{n−1}), so

  Σκ_nσ_n² = −⅓Σσ_nκ_n(e_n−e_{n−1})+O(1),

and by (8.4) the right-hand side is at most Cε𝒜+C_ε(𝒜^{3/4}+1). With a small fixed ε, 𝒜 stays bounded as K → ∞. So σ ∈ ℓ⁴. Then h ∈ ℓ⁶ (|h_n| ≤ |λ_{n+1}|+σ_n²), f = σ/2+h ∈ ℓ⁶, and κ ∈ ℓ² by (8.4), because σω ∈ ℓ^{12/7} ⊂ ℓ².

*If.* (A second proof of the theorem of Breuer, Simon and Zeitouni. In both directions only (8.2) and |a_n| < 1 were used to pass between (8.2) and (a)–(c).) Let f ∈ ℓ⁶, σ ∈ ℓ⁴, κ ∈ ℓ². The sequence (−1)^nh_n ∈ ℓ⁶ has the first differences (−1)^ne_{n−1}/2 and the second differences (−1)^{n+1}κ_n/2, so e ∈ ℓ³ as in 7.4. Hence λ ∈ ℓ⁶, λ_n+λ_{n+1} = e_{n−1}−(g_n+2g_{n−1}+g_{n−2}) ∈ ℓ³, and by (8.3) λ_n+2λ_{n+1}+λ_{n+2}+λ_{n+1}² ∈ ℓ². Since y = λ/2+λ²/8+O(|λ|³) and λ_n²−λ_{n+1}² = (λ_n−λ_{n+1})(λ_n+λ_{n+1}) ∈ ℓ², 4V_n = ½(λ_n+2λ_{n+1}+λ_{n+2}+λ_{n+1}²)+(ℓ²-sequence) is in ℓ², and (8.2) holds. ∎

## 9. Numerical tests (evidence only; `code_blind_A/`)

- `sumrule_check.py`: Λ_A(J) from the spectral data (integral and eigenvalues) equals the coefficient sum for 15 random finite perturbations and five weights; the differences are at most 10^{−12}. This checks Φ, a, F_A and the signs.
- `periodic_energy.py`: Lemma 2 to ten digits for N = 1,…,4 and four weights; the ratio in Lemma 3 stays between positive constants.
- `families.py`: p_n−1, q_n of order n^{−γ}: the local density decays like n^{−γ(μ+2)} with μ of the active edge. For p−1 = 0.15n^{−0.3}cos(n^{0.7}), q = 0.3n^{−0.3}sin(n^{0.7}) (Σ|Dx_n|² < ∞, sum of loop areas = ∞) the difference of the partial sums of e_n and of E(p̄_n,q_n) converges for four weights.
- `families2.py`: block sums against N·E_A(J_k) for N = 2, 3 (ratio → 1); the one-parameter families of Theorem 5(a) for N = 3, computed by Newton's method (one band edge moved or one gap open, everything else fixed).
- `thm3_tests.py`: identity (7.1) for finite perturbations; (d_n − telescoping part)/Q_n between 4 and 63 for 3·10⁶ random windows of each size sup|p_n−1| = 0.1, 0.03, 0.01, 0.003; for p_n = 1+0.3(−1)^n n^{−g}cos(n^b) the partial sums grow exactly like 32ΣV_n²+4Σy_n⁶, in the convergent and in both divergent regimes.
- `x4_alternating.py`: for A = x⁴ the local density decays like n^{−6γ} for alternating p, like n^{−4γ} for alternating q, and like n^{−6γ} for alternating q with p = 1−q²/8 (Section 8.1 and condition (iii)).
- `x4_general.py`, `x4_positivity.py`: how (8.1) was found (linear algebra over the rationals, then a semidefinite program). `x4_identity.py`, `x4_identity_check.py`: exact verification of (8.1), twice, with different code. `x4_tests.py`: the remainder scales like t⁷; partial sums against ΣP_n for slowly rotating coefficients, convergent and divergent cases.
- `x4_sums.py`: for 2400 finite sequences with sup|ζ_n| = 0.1, 0.05, 0.02, among them sequences that pass linearly through 0, Σ(P_n+R_n)/ΣM_n lies between 0.22 and 89, although single terms can be as low as −250M_n. So the averaging in Lemma 8.3 is necessary.
- `opuc_21.py`: Λ_{x⁴}(J) computed from the weight on the circle and from the coefficients agrees to 9 digits (Corollary 8.4); decay n^{−4γ} for a_n = ±0.3n^{−γ} and n^{−6γ} for a_n = 0.3(−1)^nn^{−γ}.

## 10. Literature (searched from 00:08 PT on, after the proofs of Sections 1–8.2 had been written down; the proof of 8.3 was written during the search)

Searched: arXiv API, the works citing [NPVY] (39, Semantic Scholar), seven web searches; the lists of works citing Lukic 2013 and Breuer–Simon–Zeitouni could not be retrieved. No result came from a copy of this repository. Texts opened: Kupin 2004 and 2005, Laptev–Naboko–Safronov 2003, Lukic 2013 and 2016, Breuer–Simon–Zeitouni 2018 (Sections 1, 9), and the papers of 2023 and 2026 listed below (abstracts, main statements).

| Claim | Found |
|---|---|
| Theorem 1 | Not found for Jacobi matrices. It is the counterpart of Lukic, Constr. Approx. 44 (2016), Theorem 1.1 (unit circle, one critical point), who expects such results for Jacobi matrices. Contained in the literature for A = 1 (Killip–Simon) and A = (4−x²)² (next line) |
| Corollary 1 | **For k = 1 both directions are contained in S. Kupin, Proc. Amer. Math. Soc. 132 (2004), 1377–1383, Theorem 0.1**: for A = (4−x²)², Λ_A(J) < ∞ ⟺ p−1, q ∈ ℓ⁴ and the second differences of p, q are in ℓ². This credit is missing in the statements file. For k ≥ 2: sufficiency under an additional condition in Kupin 2005 (Theorem 3, Corollary 4); he says there that necessary and sufficient conditions are not known. Necessity not found |
| Theorems 2, 4, 5, Proposition 8.1 | Not found. On the unit circle the failure of the literal conjecture is due to Lukic, Constr. Approx. 38 (2013) |
| Theorem 3 | Follows from Breuer–Simon–Zeitouni, Theorem 9.1, by the transfer and the equivalence (8.2) ⟺ (a)–(c) in 8.3 |
| Theorem 3′, Theorem 8.2 | Not found. For x² instead of x⁴: Laptev–Naboko–Safronov, Comm. Math. Phys. 241 (2003), Theorem 1.2, and [NPVY, Theorem 6.4]; there the literal form holds with r = 4 |
| Corollary 8.4, "only if" | Found only under a priori assumptions, for (S−1)²(S+1): Lukic 2013, Theorem 1.3 (if α ∈ ℓ⁶ and (S²−1)α ∈ ℓ²), and Z. Du, arXiv:2312.01323 (2023, preprint), Theorem 4.19 (if α ∈ ℓ⁶ and (S²−1)α ∈ ℓ³; complex coefficients allowed). arXiv:2601.12332 claimed Lukic's conjecture in general; it was withdrawn by its author (comment on arXiv: "The proofs of Theorem 3.9 and Lemma 4.1 are incorrect"). arXiv:2604.23032 and arXiv:2605.06722 treat necessity for one critical point only. arXiv:2607.26419 (July 2026) gives a counterexample to sufficiency for two points of multiplicity 3 and mentions for (2,1) only the sufficiency |

"Not found" means: not found in a search of about 20 minutes. Before a claim of novelty for 8.2 and 8.4 a longer search is needed.

## 11. Remarks for the statements

1. All claims are correct as stated. In Theorem 3 the hypothesis on the spectrum can be deleted and "if" can be replaced by "if and only if".
2. Add the credit Kupin 2004 to Corollary 1 (k = 1, both directions).
3. The finiteness of Λ_A(J) depends only on the zeros of A in [−2,2] and their multiplicities (Section 8.2, reduction). So the examples can be stated for whole classes of weights.
4. The claim "no exponent" can be extended to weights that do not vanish at ±2, in particular to A = x⁴ (Proposition 8.1).
