Curated by Paata Ivanisvili

# N149, zeros of multiplicity 4 at Chebyshev points: an exact condition for all J ∈ 𝒥

Target `targets/jacobi-higher-order-general/`, constructor A, 22 December 2026 (PT). Status: draft of the main result, not yet audited.

**Result.** Let m ≥ 1, T_m(2cos φ) = 2cos mφ and U_m(2cos φ) = sin mφ/sin φ. If the zeros of A in [−2,2] are the m zeros of T_m, each of multiplicity 4, and the m−1 zeros of U_m, each of multiplicity 2, then Λ_A(J) < ∞ for J ∈ 𝒥 is equivalent to explicit local conditions on the coefficients of T_m(J): certain second-difference expressions in ℓ² and the "gap matrices" S_i in ℓ³ (Theorem B). m = 1 is Theorem 8 of the sheet. m = 2: ±√2 with multiplicity 4 and 0 with multiplicity 2, for example A = x²(x²−2)⁴. m = 3: 0, ±√3 with multiplicity 4 and ±1 with multiplicity 2.
The core is a theorem on block Jacobi matrices with m×m blocks (Theorem A): the functional of the weight x⁴ is comparable to M + Σ tr S_i³ for all small finite perturbations of the free matrix. The new difficulty compared with m = 1 is non-commutativity: there is a cubic term without a sign; it is dominated by a pointwise identity (Lemma 5(7)).

Not covered: other positions of the zeros, zeros at ±2, multiplicities larger than 4 (Section 10).

---

## 1. Setting and statements

*Notation.* |·| is the Frobenius norm of a real matrix, tr the trace; for m×m matrices |tr PQR| ≤ |P||Q||R|, [P,Q] = PQ−QP, {P,Q} = PQ+QP. C denotes constants that depend only on m. T_1(x) = x, U_1 = 1. 𝒥, Λ_A, F_A as on the sheet; for a two-sided matrix that differs from J_0 in finitely many coefficients, H_A(J) = Σ_n[Φ_A(J)−Φ_A(J_0)]_{nn} − a_0Σ_n log p_n, where Φ_A and a_0 = (1/π)∫_{−2}^2A√(4−x²)dx are the polynomial and the constant of the sum rule [NPVY, (9), (10)].

**Block Jacobi matrices.** Let A_i, B_i ∈ ℝ^{m×m}, i ∈ ℤ, B_i = B_i^T, A_i invertible, A_i = I and B_i = 0 for all but finitely many i. G acts on ℓ²(ℤ;ℝ^m) by (Gu)_i = A_{i−1}^Tu_{i−1}+B_iu_i+A_iu_{i+1}; G_0 is the free one (A_i = I, B_i = 0). Put

 F(G) = Σ_i tr[Φ(G)−Φ(G_0)]_{ii} − 4Σ_i log|det A_i|, Φ(x) = x⁶/6−x⁴/2−x².

(Φ = Φ_{x⁴} and 4 = a_0(x⁴), so for m = 1 F is the functional H_{x⁴}.) If all A_i are symmetric and positive definite, put D_i = A_{i−1}−A_i and

 h_i = ½(A_iA_{i+1}+A_{i+1}A_i)−I, k_i = 2I−A_{i−1}²−A_i²−B_i², μ_i = (−1)^{i+1}(B_iA_i+A_iB_{i+1}),
 X_i = k_i−h_i−h_{i−2}, Y_i = h_i−h_{i−2}, Z_i = μ_{i+1}^T−μ_i, S_i = D_i²+B_i²,
 M(G) = Σ_i(|X_i|²+|Y_i|²+|Z_i|²), Σ(G) = Σ_i tr S_i³.

> **Theorem A.** For every m there are η_0 > 0 and C such that for all block Jacobi matrices G with symmetric positive definite A_i, finitely many A_i ≠ I, B_i ≠ 0, and |A_i−I|, |B_i| ≤ η_0,
>
>  (1/C)(M(G)+Σ(G)) ≤ F(G) ≤ C(M(G)+Σ(G)), and Σ_i(|h_i|³+|μ_i|³+|k_i|³) ≤ C(M(G)+Σ(G)).

*General blocks.* If the A_i are only close to I, let A_i = P_iV_i be the polar decomposition (P_i = (A_iA_i^T)^{1/2}, V_i orthogonal), O_i = I for i ≤ i_1 (left of the perturbation), O_{i+1} = V_i^TO_i, Ã_i = O_i^TA_iO_{i+1} = O_i^TP_iO_i and B̃_i = O_i^TB_iO_i. Then Ã_i is symmetric positive definite, and G̃ with these blocks is unitarily equivalent to G by diag(O_i), so F(G̃) = F(G). Theorem A applies to G̃. The matrices S̃_i are given by the original blocks:

(1.1) S̃_i = O_i^T[(R_{i−1}−L_i)²+B_i²]O_i, L_i = (A_iA_i^T)^{1/2}, R_i = (A_i^TA_i)^{1/2}, so tr S̃_i³ = tr[(R_{i−1}−L_i)²+B_i²]³.

(Ã_{i−1} = O_{i−1}^TP_{i−1}V_{i−1}O_i with O_{i−1} = V_{i−1}O_i, so Ã_{i−1} = O_i^TV_{i−1}^TP_{i−1}V_{i−1}O_i = O_i^TR_{i−1}O_i.)

**From blocks to J.** Let J ∈ 𝒥 with p_n → 1, q_n → 0, m ≥ 1, G = T_m(J). For i ≥ 1 let A_i = (G_{im+a,(i+1)m+b})_{0≤a,b<m} and B_i = (G_{im+a,im+b})_{0≤a,b<m}. Their entries are polynomials in the coefficients p_l, q_l with |l−im| ≤ 3m, the same for all i ≥ 1. A_i is lower triangular with the diagonal entries p_{n+1}⋯p_{n+m}, n = im+a. As J → J_0, A_i → I and B_i → 0. Take i_0 such that |A_i−I|, |B_i| ≤ η_1 for i ≥ i_0 (η_1 depends on m), put O_{i_0} = I, O_{i+1} = V_i^TO_i, and form for i ≥ i_0 the blocks Ã_i, B̃_i and from them X̃_i, Ỹ_i, Z̃_i (i ≥ i_0+2) and S̃_i as above.

> **Theorem B.** Let m ≥ 1, and let A ≥ 0 be a polynomial whose zeros in [−2,2] are exactly the zeros of T_m, each with multiplicity 4, and the zeros of U_m, each with multiplicity 2. Let J ∈ 𝒥. Then Λ_A(J) < ∞ if and only if p_n → 1, q_n → 0 and
>
>  Σ_{i≥i_0+2}(|X̃_i|²+|Ỹ_i|²+|Z̃_i|²+tr S̃_i³) < ∞.

The sum does not depend on i_0 up to finitely many terms: starting the recursion at i_0' changes all O_i, i ≥ i_0', by a constant orthogonal factor on the right, which conjugates the later terms and does not change their size. Such weights exist for every m: A_m := m T_m⁴U_m² has these zeros (T_m and U_m have no common zeros, and they do not vanish at ±2).

**Corollaries.**
1. (m = 1) For A = x⁴ (and all A as in Theorem 8 of the sheet) the condition is X, Y, Z ∈ ℓ² and (p_n−p_{n+1})²+q_n² ∈ ℓ³. This is condition (a) in the proof of Theorem 8, which is equivalent to (i)–(iii) there.
2. (m = 2) Theorem B holds for every A ≥ 0 that has in [−2,2] exactly the zeros ±√2 with multiplicity 4 and 0 with multiplicity 2, for example A = x²(x²−2)⁴. Here G = J²−2 has the entries G_{nn} = p_n²+p_{n+1}²+q_n²−2, G_{n,n+1} = p_{n+1}(q_n+q_{n+1}), G_{n,n+2} = p_{n+1}p_{n+2}.
3. (one-sided) If A ≥ 0 satisfies A ≤ C A_m on a neighbourhood of [−2,2] (A vanishes at least as much at the zeros of A_m), the conditions of Theorem B are sufficient for Λ_A(J) < ∞. If A ≥ c A_m near [−2,2], they are necessary (with p_n → 1, q_n → 0).

---

## 2. Claim ledger and black boxes

| Claim | Tag |
|---|---|
| Lemma 1 (trace formula), Lemma 2 (exact relations), Lemma 3 (interpolation), Lemma 4 (ℓ³ bounds), Lemma 5 (cubic normal form and the pointwise identity) | [proved]; identities also checked numerically (Section 9) |
| Theorem A | [proved] |
| Lemma 6 (Φ_{A_m} = Φ_{x⁴}∘T_m + const, a_0(A_m) = 4m) | [proved]; checked numerically |
| Theorem B, Corollaries 1–3 | [proved] from Theorem A, Lemma 6 and the black boxes |

*Black boxes* (as in the recorded proofs of Theorems 5–8):
- **[NPVY]** F. Nazarov, F. Peherstorfer, A. Volberg, P. Yuditskii, IMRN 2005, no. 3, 155–186, arXiv:math/0311469. Theorem 1.4: for A ≥ 0 and J ∈ 𝒥, Λ_A(J) < ∞ iff the series of the local terms converges. Formula (10): for the truncation J(N) (coefficients p_k, q_k for k < N, and 1, 0 for k ≥ N), Λ_A(J(N)) = tr[Φ_A(J(N))−Φ_A(J_0)] − a_0Σ_{k<N}log p_k (half-line matrices), a finite sum of local terms. Corollary 2.3: Λ_A(J) ≤ liminf_NΛ_A(J(N)). Φ_A'(z) = zA(z)−(1/π)∫_{−2}^2(A(t)−A(z))/(t−z)·√(4−t²)dt.
- **[D]** S. A. Denisov, Proc. Amer. Math. Soc. 132 (2004), 847–852: if the essential spectrum of J is [−2,2] and σ'_ac > 0 a.e. on [−2,2], then p_n → 1, q_n → 0. (Applies if J ∈ 𝒥 and Λ_A(J) < ∞, since then log σ'_ac is finite a.e. on [−2,2].)

---

## 3. The trace formula

**Lemma 1.** Let k_i = k_i^T, μ_i, Λ_i be m×m matrices, i ∈ ℤ, finitely many of them nonzero, |Λ_i| ≤ ½, and let K be the self-adjoint block matrix with K_{ii} = k_i, K_{i,i+1} = μ_i, K_{i+1,i} = μ_i^T, K_{i,i+2} = I+Λ_i, K_{i+2,i} = I+Λ_i^T, all other blocks 0. Let K_0 be the matrix with k = μ = Λ = 0, Ψ(K) = −K³/3+K²+2K, h_i = ½(Λ_i+Λ_i^T), X_i = k_i−h_i−h_{i−2}, Y_i = h_i−h_{i−2}, Z_i = μ_{i+1}^T−μ_i. Then

 Q := Σ_i tr[Ψ(K)−Ψ(K_0)]_{ii} − 4Σ_i log det(I+Λ_i) = Σ_i(|X_i|²+|Y_i|²+|Z_i|²) + Σ_iC_i + R,
 C_i = −⅓tr k_i³ − tr k_i(μ_iμ_i^T+μ_{i−1}^Tμ_{i−1}) − tr k_i(Λ_iΛ_i^T+Λ_{i−2}^TΛ_{i−2}) − 2tr μ_iμ_{i+1}Λ_i^T − (4/3)tr Λ_i³,
 R = −4Σ_i tr[log(I+Λ_i)−Λ_i+½Λ_i²−⅓Λ_i³], |R| ≤ 4Σ_i|Λ_i|⁴.

*Proof.* All sums below are finite after subtraction of the constant terms of K_0, and they do not change under i → i+1. Counting closed paths in blocks:
Σtr(K)_{ii} = Σtr k_i;
Σtr(K²)_{ii} = Σ[tr k_i²+2tr μ_iμ_i^T+2tr(I+Λ_i)(I+Λ_i)^T];
Σtr(K³)_{ii} = Σ[tr k_i³+3tr k_i(μ_iμ_i^T+μ_{i−1}^Tμ_{i−1}+(I+Λ_i)(I+Λ_i)^T+(I+Λ_{i−2})^T(I+Λ_{i−2}))+6tr μ_iμ_{i+1}(I+Λ_i)^T]
(three equal sites; two equal and one different site, 3 cyclic orders; the sites i, i+1, i+2, 6 orders, the two orientations giving traces of transposes). For K_0: tr Ψ(K_0)_{ii} = 2m. Now (I+Λ_i)(I+Λ_i)^T+(I+Λ_{i−2})^T(I+Λ_{i−2}) = 2I+2h_i+2h_{i−2}+Λ_iΛ_i^T+Λ_{i−2}^TΛ_{i−2}, tr(I+Λ)(I+Λ)^T = m+2tr h+tr ΛΛ^T, and −4log det(I+Λ) = −4tr Λ+2tr Λ²−(4/3)tr Λ³−4tr[log(I+Λ)−Λ+½Λ²−⅓Λ³] (as |Λ| ≤ ½, det(I+tΛ) ≠ 0 for 0 ≤ t ≤ 1, so log det(I+Λ) = tr log(I+Λ)). Collect by degree. Constants cancel; the linear terms −2tr k_i+2tr k_i and 4tr h_i−4tr Λ_i cancel. The quadratic terms are tr k_i²−2tr k_i(h_i+h_{i−2})+2tr μ_iμ_i^T−2tr μ_iμ_{i+1}+2tr Λ_iΛ_i^T+2tr Λ_i². As tr(ΛΛ^T+Λ²) = tr Λ(Λ+Λ^T) = 2tr h² (the antisymmetric part of Λ has trace 0 against h), the last two terms are 4tr h_i², and Σ4tr h_i² = Σ[tr(h_i+h_{i−2})²+tr(h_i−h_{i−2})²]. So the quadratic terms are Σ(|X_i|²+|Y_i|²)+Σ[2tr μ_iμ_i^T−2tr μ_iμ_{i+1}], and Σ|Z_i|² = Σ[tr μ_{i+1}^Tμ_{i+1}+tr μ_iμ_i^T−2tr μ_iμ_{i+1}] is the last sum. The cubic terms are C_i, the rest is R. For |Λ| ≤ ½: |log(I+Λ)−Λ+½Λ²−⅓Λ³| ≤ Σ_{j≥4}|Λ|^j/j ≤ |Λ|⁴. ∎
