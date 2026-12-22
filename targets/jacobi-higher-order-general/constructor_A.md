Curated by Paata Ivanisvili

# N149, zeros of multiplicity 4 at Chebyshev points: an exact condition for all J ∈ 𝒥

Target `targets/jacobi-higher-order-general/`, constructor A, 22 December 2026 (PT). Status: draft of the main result, not yet audited.

**Result.** Let m ≥ 1, T_m(2cos φ) = 2cos mφ and U_m(2cos φ) = sin mφ/sin φ. If the zeros of A in [−2,2] are the m zeros of T_m, each of multiplicity 4, and the m−1 zeros of U_m, each of multiplicity 2, then Λ_A(J) < ∞ for J ∈ 𝒥 is equivalent to explicit local conditions on the coefficients of T_m(J): certain second-difference expressions in ℓ² and the "gap matrices" S_i in ℓ³ (Theorem B). m = 1 is Theorem 8 of the sheet. m = 2: ±√2 with multiplicity 4 and 0 with multiplicity 2, for example A = x²(x²−2)⁴. m = 3: 0, ±√3 with multiplicity 4 and ±1 with multiplicity 2.
The core is a theorem on block Jacobi matrices with m×m blocks (Theorem A): the functional of the weight x⁴ is comparable to M + Σ tr S_i³ for all small finite perturbations of the free matrix. The new difficulty compared with m = 1 is non-commutativity: there is a cubic term without a sign; it is dominated by a pointwise identity (Lemma 2(7)).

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

*General blocks.* If the A_i are only close to I, let A_i = P_iV_i be the polar decomposition (P_i = (A_iA_i^T)^{1/2}, V_i orthogonal), O_i = I for i ≤ i_1 (left of the perturbation), O_{i+1} = V_i^TO_i, Ã_i = O_i^TA_iO_{i+1} = O_i^TP_iO_i and B̃_i = O_i^TB_iO_i. Then Ã_i is symmetric positive definite (Ã_i = I if A_i = I), |Ã_i−I| ≤ C|A_i−I|, and the block Jacobi matrix G̃ with these blocks is G conjugated by diag(O_i). So tr Φ(G̃)_{ii} = tr Φ(G)_{ii} for every i, |det Ã_i| = |det A_i|, and F(G̃) = F(G). Theorem A applies to G̃. The matrices S̃_i are given by the original blocks:

(1.1) S̃_i = O_i^T[(R_{i−1}−L_i)²+B_i²]O_i, L_i = (A_iA_i^T)^{1/2}, R_i = (A_i^TA_i)^{1/2}, so tr S̃_i³ = tr[(R_{i−1}−L_i)²+B_i²]³.

(Ã_{i−1} = O_{i−1}^TP_{i−1}V_{i−1}O_i with O_{i−1} = V_{i−1}O_i, so Ã_{i−1} = O_i^TV_{i−1}^TP_{i−1}V_{i−1}O_i = O_i^TR_{i−1}O_i.)

**From blocks to J.** Let J ∈ 𝒥 with p_n → 1, q_n → 0, m ≥ 1, G = T_m(J). For i ≥ 1 let A_i = (G_{im+a,(i+1)m+b})_{0≤a,b<m} and B_i = (G_{im+a,im+b})_{0≤a,b<m}. Their entries are polynomials in the coefficients p_l, q_l with |l−im| ≤ 3m, the same for all i ≥ 1. A_i is lower triangular with the diagonal entries p_{n+1}⋯p_{n+m}, n = im+a. As J → J_0, A_i → I and B_i → 0. Take i_0 such that |A_i−I|, |B_i| ≤ η_1 for i ≥ i_0 (η_1 depends on m), put O_{i_0} = I, O_{i+1} = V_i^TO_i, and form for i ≥ i_0 the blocks Ã_i, B̃_i and from them X̃_i, Ỹ_i, Z̃_i (i ≥ i_0+2) and S̃_i as above.

> **Theorem B.** Let m ≥ 1, and let A ≥ 0 be a polynomial whose zeros in [−2,2] are exactly the zeros of T_m, each with multiplicity 4, and the zeros of U_m, each with multiplicity 2. Let J ∈ 𝒥. Then Λ_A(J) < ∞ if and only if p_n → 1, q_n → 0 and
>
>  Σ_{i≥i_0+2}(|X̃_i|²+|Ỹ_i|²+|Z̃_i|²+tr S̃_i³) < ∞.

The sum does not depend on i_0 up to finitely many terms: starting the recursion at i_0' changes all O_i, i ≥ i_0', by a constant orthogonal factor on the right, which conjugates the later terms and does not change their size. Such weights exist for every m: A_m := m T_m⁴U_m² has these zeros (T_m and U_m have no common zeros, and they do not vanish at ±2).

*The conditions are local.* The rotations O_i depend on all earlier blocks, but the sizes in the sum do not. With the original blocks A_i, B_i of G = T_m(J), L_i = (A_iA_i^T)^{1/2}, R_i = (A_i^TA_i)^{1/2}, V_i = L_i^{−1}A_i, N_i = ½(R_iL_{i+1}+L_{i+1}R_i)−I and μ_i = (−1)^{i+1}(B_iA_i+A_iB_{i+1}) put

(1.2) X_i^{loc} = 2I−R_{i−1}²−L_i²−B_i²−V_iN_iV_i^T−V_{i−1}^TN_{i−2}V_{i−1}, Y_i^{loc} = V_iN_iV_i^T−V_{i−1}^TN_{i−2}V_{i−1},
 Z_i^{loc} = V_iV_{i+1}μ_{i+1}^T−μ_i, S_i^{loc} = (R_{i−1}−L_i)²+B_i².

Then X̃_i = O_i^TX_i^{loc}O_i, Ỹ_i = O_i^TY_i^{loc}O_i, S̃_i = O_i^TS_i^{loc}O_i, Z̃_i = O_i^TZ_i^{loc}V_i^TO_i, so the condition of Theorem B is Σ_i(|X_i^{loc}|²+|Y_i^{loc}|²+|Z_i^{loc}|²+tr(S_i^{loc})³) < ∞. (Indeed Ã_i = O_i^TL_iO_i = O_{i+1}^TR_iO_{i+1}, because O_i = V_iO_{i+1} and L_iV_i = V_iR_i; so h̃_i = O_{i+1}^TN_iO_{i+1} = O_i^TV_iN_iV_i^TO_i, h̃_{i−2} = O_{i−1}^TN_{i−2}O_{i−1} = O_i^TV_{i−1}^TN_{i−2}V_{i−1}O_i, k̃_i = O_i^T(2I−R_{i−1}²−L_i²−B_i²)O_i, and μ̃_i = O_i^Tμ_iO_{i+1} = O_i^Tμ_iV_i^TO_i, μ̃_{i+1}^T = O_{i+2}^Tμ_{i+1}^TO_{i+1} = O_i^TV_iV_{i+1}μ_{i+1}^TV_i^TO_i.) Each term is a real-analytic function of the coefficients p_n, q_n with |n−im| ≤ 4m, the same function for all i.

**Corollaries.**
1. (m = 1) For A = x⁴ (and all A as in Theorem 8 of the sheet) the condition is X, Y, Z ∈ ℓ² and (p_n−p_{n+1})²+q_n² ∈ ℓ³. This is condition (c) in the sheet's outline of the proof of Theorem 8 (δ_n = ¼[(p_n−p_{n+1})²+q_n²]); it is equivalent to the explicit condition stated in that theorem.
2. (m = 2) Theorem B holds for every A ≥ 0 that has in [−2,2] exactly the zeros ±√2 with multiplicity 4 and 0 with multiplicity 2, for example A = x²(x²−2)⁴. Here G = J²−2 has the entries G_{nn} = p_n²+p_{n+1}²+q_n²−2, G_{n,n+1} = p_{n+1}(q_n+q_{n+1}), G_{n,n+2} = p_{n+1}p_{n+2}.
3. (one-sided) If A ≥ 0 satisfies A ≤ C A_m on a neighbourhood of [−2,2] (A vanishes at least as much at the zeros of A_m), the conditions of Theorem B are sufficient for Λ_A(J) < ∞. If A ≥ c A_m near [−2,2], they are necessary (with p_n → 1, q_n → 0).

---

## 2. Claim ledger and black boxes

| Claim | Tag |
|---|---|
| Lemma 1 (trace formula), Lemma 2 (exact relations and the pointwise identity), Lemma 3 (interpolation), Lemma 4 (ℓ³ bounds), Lemma 5 (cubic normal form) | [proved]; identities also checked numerically (Section 9) |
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
(three equal sites; two equal and one different site, 3 cyclic orders; the sites i, i+1, i+2, 6 orders, the two orientations giving traces of transposes). For K_0: tr Ψ(K_0)_{ii} = 2m. Now (I+Λ_i)(I+Λ_i)^T+(I+Λ_{i−2})^T(I+Λ_{i−2}) = 2I+2h_i+2h_{i−2}+Λ_iΛ_i^T+Λ_{i−2}^TΛ_{i−2}, tr(I+Λ)(I+Λ)^T = m+2tr h+tr ΛΛ^T, and −4log det(I+Λ) = −4tr Λ+2tr Λ²−(4/3)tr Λ³−4tr[log(I+Λ)−Λ+½Λ²−⅓Λ³] (as |Λ| ≤ ½, det(I+tΛ) ≠ 0 for 0 ≤ t ≤ 1, so log det(I+Λ) = tr log(I+Λ)). Collect by degree. Constants cancel; the linear terms −2tr k_i+2tr k_i and 4tr h_i−4tr Λ_i cancel. The quadratic terms are tr k_i²−2tr k_i(h_i+h_{i−2})+2tr μ_iμ_i^T−2tr μ_iμ_{i+1}+2tr Λ_iΛ_i^T+2tr Λ_i². As tr(ΛΛ^T+Λ²) = tr Λ(Λ+Λ^T) = 2tr h² (the antisymmetric part of Λ has trace 0 against h), the last two terms are 4tr h_i², and Σ4tr h_i² = Σ[tr(h_i+h_{i−2})²+tr(h_i−h_{i−2})²]. So the quadratic terms are Σ(|X_i|²+|Y_i|²)+Σ[2tr μ_iμ_i^T−2tr μ_iμ_{i+1}], and Σ|Z_i|² = Σ[tr μ_{i+1}^Tμ_{i+1}+tr μ_iμ_i^T−2tr μ_iμ_{i+1}] is the last sum. The cubic terms are C_i, the rest is R. Since |tr Λ^j| ≤ |Λ^{j−1}||Λ| ≤ |Λ|^j for j ≥ 2, |tr[log(I+Λ)−Λ+½Λ²−⅓Λ³]| ≤ Σ_{j≥4}|Λ|^j/j ≤ ¼|Λ|⁴/(1−|Λ|) ≤ |Λ|⁴ for |Λ| ≤ ½. ∎

---

## 4. The folded matrix and exact relations

Let G be as in Theorem A (symmetric A_i), and let E = diag(ε_iI) with ε_i = +,+,−,− (period 4). Put K = −E(G²−2)E. The blocks of G² are (G²)_{ii} = A_{i−1}²+B_i²+A_i², (G²)_{i,i+1} = B_iA_i+A_iB_{i+1}, (G²)_{i,i+2} = A_iA_{i+1}, and ε_iε_{i+1} = (−1)^i, ε_iε_{i+2} = −1. So K is the matrix of Lemma 1 with the k_i, μ_i of Section 1 and Λ_i = A_iA_{i+1}−I; then h_i = ½(Λ_i+Λ_i^T) is also the h_i of Section 1, and K_0 = −E(G_0²−2)E. For y = x²−2 one has Φ(x) = y³/6+y²/2−y−8/3; since E² = I, Φ(G) = ½EΨ(K)E−(8/3)I. Also Σ_ilog det A_i = ½Σ_ilog det(A_iA_{i+1}). If η_0 ≤ 1/5, then |Λ_i| ≤ ½ and

(4.1) F(G) = ½Q, Q = M(G)+Σ_iC_i+R (Lemma 1).

*Notation.* α_i = A_i−I, σ_i = α_{i−1}+α_i, τ_i = B_i+B_{i+1}, W_i = ½(Λ_i−Λ_i^T), s_i = ½(μ_i+μ_i^T), w_i = ½(μ_i−μ_i^T), a_i = ½(h_i+h_{i+1}), b_i = ½(h_i−h_{i+1}), x_i = (−1)^iD_i. So α_{i−1} = ½(σ_i+D_i), α_i = ½(σ_i−D_i), Λ_i = h_i+W_i, μ_i = s_i+w_i, h_i = a_i+b_i, h_{i+1} = a_i−b_i.

**Lemma 2 (exact relations).** For all i:
(1) k_i = −S_i−2h_{i−1};
(2) a_i = ¼(Y_{i+1}−X_{i+1}−S_{i+1});
(3) h_{i−1} = σ_i+¼σ_i²−¼D_i², W_i = ¼[D_{i+1},σ_{i+1}];
(4) s_i = (−1)^{i+1}½{A_i,τ_i}, w_i = (−1)^{i+1}(½[D_{i+1},B_{i+1}]+ρ_i), ρ_i = ½[σ_{i+1},B_{i+1}]−¼[D_{i+1}+σ_{i+1},τ_i];
(5) (−1)^ib_i = ¼{A_{i+1}, x_{i+2}−x_{i+1}};
(6) s_{i+1}−s_i = ½(Z_i+Z_i^T), b_i+b_{i+1} = −½Y_{i+2};
(7) with S = S_{i+1}, B = B_{i+1}, D = D_{i+1}, u_i = 2b_i, v_i = (−1)^{i+1}s_i:
 6tr Sb_i²+(3/2)tr Ss_i²−6tr b_i[w_i,s_i] = (3/2)|(B+√−1D)(v_i+√−1u_i)|²−3tr ρ_i[v_i,u_i].

*Proof.* (1) A_{i−1}²+A_i² = D_i²+A_{i−1}A_i+A_iA_{i−1} = D_i²+2h_{i−1}+2I. (2) By (1), X_{i+1} = −S_{i+1}−2h_i−h_{i+1}−h_{i−1}, Y_{i+1} = h_{i+1}−h_{i−1}; so Y_{i+1}−X_{i+1} = S_{i+1}+2h_i+2h_{i+1} = S_{i+1}+4a_i. (3) A_{i−1}A_i+A_iA_{i−1} = 2I+2σ_i+{α_{i−1},α_i} and {α_{i−1},α_i} = ¼{σ_i+D_i,σ_i−D_i} = ½(σ_i²−D_i²). W_i = ½[A_i,A_{i+1}] = ½[α_i,α_{i+1}] = ⅛[σ+D,σ−D] = ¼[D,σ] at i+1. (4) μ_i^T = (−1)^{i+1}(A_iB_i+B_{i+1}A_i). So s_i = (−1)^{i+1}½({A_i,B_i}+{A_i,B_{i+1}}) and w_i = (−1)^{i+1}½([B_i,A_i]+[A_i,B_{i+1}]) = (−1)^{i+1}½[α_i,B_{i+1}−B_i]. Insert α_i = ½(σ_{i+1}+D_{i+1}) and B_{i+1}−B_i = 2B_{i+1}−τ_i. (5) b_i = ¼(A_iA_{i+1}+A_{i+1}A_i−A_{i+1}A_{i+2}−A_{i+2}A_{i+1}) = ¼{A_{i+1},A_i−A_{i+2}}, and A_i−A_{i+2} = D_{i+1}+D_{i+2} = (−1)^i(x_{i+2}−x_{i+1}). (6) is clear.
(7) By (4), [w_i,s_i] = [½[D,B]+ρ_i,v_i] (the signs cancel), and b_i = ½u_i. As tr u[c,v] = tr c[v,u], −6tr b_i[w_i,s_i] = −(3/2)tr[D,B][v,u]−3tr ρ_i[v,u]. The other two terms are (3/2)tr S(u²+v²), S = B²+D². Let P = (B+√−1D)(v+√−1u). As B, D, u, v are real symmetric, P*P = (v−√−1u)(S+√−1[B,D])(v+√−1u), so |P|² = tr(u²+v²+√−1[u,v])(S+√−1[B,D]) = tr S(u²+v²)−tr[u,v][B,D] (the imaginary part is a sum of traces of a symmetric times an antisymmetric matrix, hence 0), and tr[u,v][B,D] = tr[v,u][D,B] = tr[D,B][v,u]. ∎

*Remark.* In the scalar case (m = 1) all commutators vanish, so (7) is a sum of squares, and (2) is the relation (2.2) of the recorded proof of Theorem 8. For m ≥ 2 the term −6tr b_i[w_i,s_i] has no sign and has the order of the good terms; (7) shows that it is exactly absorbed.

---

## 5. Interpolation and ℓ³ bounds

**Lemma 3.** Let y_n ∈ ℝ^{m×m}, n ∈ ℤ, be finitely supported, let π_n be linear maps of ℝ^{m×m} with norm ‖π_n‖ ≤ 2 (with respect to |·|), constant for large |n|, and μ_n = π_n(y_{n+1}−y_n). Then Σ|μ_n|³ ≤ C_0Σ_n(|y_n|⁶+‖π_{n+1}−π_n‖⁶+|μ_{n+1}−μ_n|²) with an absolute constant C_0.

*Proof.* Let φ(z) = |z|z; then |φ(z)−φ(w)| = ||z|(z−w)+(|z|−|w|)w| ≤ (|z|+|w|)|z−w|. Summation by parts and the adjoint maps give Σ|μ_n|³ = Σ⟨φ(μ_n),π_n(y_{n+1}−y_n)⟩ = Σ⟨π_{n−1}*φ(μ_{n−1})−π_n*φ(μ_n),y_n⟩ ≤ Σ|y_n|(2(|μ_{n−1}|+|μ_n|)|μ_{n−1}−μ_n|+‖π_{n−1}−π_n‖|μ_n|²). Let t = ‖μ‖_3, a = ‖y‖_6, b⁶ = Σ‖π_{n+1}−π_n‖⁶, d = ‖(μ_{n+1}−μ_n)‖_2. By Hölder (1/6+1/3+1/2 = 1, 1/6+1/6+2/3 = 1), t³ ≤ 4adt+abt². If abt² ≤ t³/2, then t³ ≤ (8ad)^{3/2} ≤ C(a⁶+d²); otherwise t ≤ 2ab and t³ ≤ 4(a⁶+b⁶). ∎

Put 𝒩 = M(G)+Σ(G).

**Lemma 4.** If η_0 is small (depending on m), then
 Σ_i(|s_i|³+|τ_i|³+|b_i|³+|a_i|³+|h_i|³+|σ_i|³+|W_i|³+|w_i|³+|μ_i|³+|k_i|³+|Λ_i|³) ≤ C𝒩, Σ_i(|D_i|⁶+|B_i|⁶+|S_i|³) ≤ C𝒩.
All these quantities, and |X_i|, |Y_i|, |Z_i|, are ≤ Cη_0; |S_i| ≤ Cη_0²; |ρ_i| ≤ Cη_0(|σ_{i+1}|+|τ_i|).

*Proof.* The size bounds are clear. S_i ≥ D_i² and S_i ≥ B_i² as quadratic forms, so |D_i|² = tr D_i² ≤ tr S_i, |B_i|² ≤ tr S_i, |S_i| ≤ tr S_i, and (tr S)³ ≤ m²tr S³ for S ≥ 0. This gives the second inequality.
*s, τ.* By (4), s_n = π_n(y_{n+1}−y_n) with π_n = ½{A_n,·} and y_n = (−1)^nB_n. Here ‖π_n‖ ≤ ‖A_n‖_{op} ≤ 2, ‖π_{n+1}−π_n‖ ≤ |D_{n+1}|, and |s_{n+1}−s_n| ≤ |Z_n| by (6). Lemma 3: Σ|s_n|³ ≤ C𝒩. As {A_i,τ_i} = 2τ_i+{α_i,τ_i}, |τ_i| ≤ |s_i|/(1−η_0) ≤ 2|s_i|.
*b.* By (5), (−1)^nb_n = π_n(y_{n+1}−y_n) with π_n = ¼{A_{n+1},·}, y_n = x_{n+1}. Here ‖π_n‖ ≤ 1, ‖π_{n+1}−π_n‖ ≤ |D_{n+2}|, and by (6) |(−1)^{n+1}b_{n+1}−(−1)^nb_n| = |b_n+b_{n+1}| = ½|Y_{n+2}|. Lemma 3: Σ|b_n|³ ≤ C𝒩.
*a, h.* By (2), |a_i|³ ≤ C(|X_{i+1}|³+|Y_{i+1}|³+|S_{i+1}|³), and |X|³ ≤ Cη_0|X|², |Y|³ ≤ Cη_0|Y|². h_i = a_i+b_i.
*σ, W, w, μ, k, Λ.* By (3), |σ_i| ≤ |h_{i−1}|+¼|D_i|²+¼|σ_i|², and |σ_i| ≤ 2η_0; so |σ_i| ≤ 2(|h_{i−1}|+|D_i|²). |W_i| ≤ ½|D_{i+1}||σ_{i+1}| ≤ Cη_0|σ_{i+1}|. By (4), |ρ_i| ≤ |σ_{i+1}||B_{i+1}|+½(|D_{i+1}|+|σ_{i+1}|)|τ_i| ≤ Cη_0(|σ_{i+1}|+|τ_i|) and |w_i| ≤ |D_{i+1}||B_{i+1}|+|ρ_i| with |D||B| ≤ ½(|D|²+|B|²). Finally μ = s+w, k_i = −S_i−2h_{i−1}, Λ = h+W. ∎

There is no circle: s and b are bounded by Lemma 3 from D, B, Y, Z only; the rest follows from them by the exact relations.

---

## 6. The normal form of the cubic terms

**Lemma 5.** If η_0 is small, then |Q−M(G)−Σ_i𝒞_i| ≤ Cη_0^{1/2}𝒩, where

 𝒞_i = −8tr a_i³−24tr a_ib_i²−6tr a_i(s_i²+w_iw_i^T)−6tr b_i[w_i,s_i].

*Proof.* (i) |R| ≤ 4Σ|Λ_i|⁴ ≤ Cη_0Σ|Λ_i|³ ≤ Cη_0𝒩.
(ii) By the definitions of X, Y, Z, k_i = 2h_i−Y_i+X_i, Λ_{i−2} = h_i−Y_i+W_{i−2}, μ_{i−1} = μ_i^T−Z_{i−1}, μ_{i+1} = μ_i^T+Z_i^T. After this substitution C_i is a sum of boundedly many traces of products of three of the matrices h_i, W_i, W_{i−2}, μ_i, X_i, Y_i, Z_i, Z_{i−1} (or transposes). Let C_i^0 be its value for X_i = Y_i = Z_i = Z_{i−1} = 0. With v_i = |X_i|+|Y_i|+|Z_i|+|Z_{i−1}| and g_i = |h_i|+|W_i|+|W_{i−2}|+|μ_i| we get |C_i−C_i^0| ≤ Cv_i(g_i²+v_i²). As ‖v‖_2² ≤ 8M(G), ‖g‖_∞, ‖v‖_∞ ≤ Cη_0 and ‖g‖_3³ ≤ C𝒩 (Lemma 4),
(6.1) Σv_ig_i² ≤ ‖v‖_2‖g‖_4² ≤ ‖v‖_2‖g‖_∞^{1/2}‖g‖_3^{3/2} ≤ Cη_0^{1/2}𝒩, Σv_i³ ≤ Cη_0𝒩.
(iii) *C_i^0.* Write h, W, μ for h_i, W_i, μ_i and W' = W_{i−2}. Then k_i = 2h, μ_{i−1}^Tμ_{i−1} = μμ^T, μ_{i+1} = μ^T, Λ_iΛ_i^T+Λ_{i−2}^TΛ_{i−2} = (h+W)(h−W)+(h−W')(h+W') = 2h²−W²−W'²+[W−W',h], and tr h[·,h] = 0. Also tr μμ^TW = 0, tr h²W = tr W³ = 0. Hence
 C_i^0 = −(8/3)tr h³−4tr hμμ^T−4tr h³+2tr h(W²+W'²)−2tr hμμ^T−(4/3)(tr h³+3tr hW²) = −8tr h³−6tr hμμ^T+2tr h_i(W_{i−2}²−W_i²).
The last terms sum to 2Σtr(h_{i+2}−h_i)W_i² = 2Σtr Y_{i+2}W_i² = O(‖Y‖_2‖W‖_4²) = O(η_0^{1/2}𝒩), as in (6.1).
(iv) *Average.* Σ_i(8tr h_i³+6tr h_iμ_iμ_i^T) = ½Σ_i(8tr h_i³+8tr h_{i+1}³+6tr h_iμ_iμ_i^T+6tr h_{i+1}μ_{i+1}μ_{i+1}^T). Since μ_{i+1} = (μ_i+Z_i)^T, μ_{i+1}μ_{i+1}^T = μ_i^Tμ_i+O(|Z_i|(|μ_i|+|Z_i|)), which costs O(η_0^{1/2}𝒩) as in (6.1). With h_i = a+b, h_{i+1} = a−b, μ_i = s+w: μμ^T = s²+ww^T+[w,s], μ^Tμ = s²+ww^T−[w,s] (−w² = ww^T), tr(a+b)³+tr(a−b)³ = 2tr a³+6tr ab². So the bracket is ½(16tr a³+48tr ab²+12tr a(s²+ww^T)+12tr b[w,s]), and Σ(8tr h³+6tr hμμ^T) = −Σ𝒞_i+O(η_0^{1/2}𝒩). ∎

---

## 7. Proof of Theorem A

Let η_0 ≤ 1/5 be small enough for Lemmas 4 and 5. *Upper bound.* Every term of C_i is a trace of a product of three of the matrices k_i, μ_{i−1}, μ_i, μ_{i+1}, Λ_i, Λ_{i−2}. By Lemma 4 |ΣC_i| ≤ C𝒩, |R| ≤ C𝒩, and Q ≤ C𝒩.

*Lower bound.* Let S = S_{i+1}, e_i = ¼(Y_{i+1}−X_{i+1}); by Lemma 2(2), a_i = −¼S+e_i, and ‖e‖_2² ≤ M(G)/4. Then
 −8tr a_i³ = ⅛tr S³−(3/2)tr S²e_i+6tr Se_i²−8tr e_i³, −24tr a_ib_i² = 6tr Sb_i²−24tr e_ib_i²,
 −6tr a_i(s_i²+w_iw_i^T) = (3/2)tr Ss_i²+(3/2)tr Sw_iw_i^T−6tr e_i(s_i²+w_iw_i^T).
Here tr Se_i² ≥ 0 and tr Sw_iw_i^T = tr w_i^TSw_i ≥ 0. The other terms with e_i are errors: Σ|S|²|e_i| ≤ ‖S‖_4²‖e‖_2 ≤ Cη_0𝒩 (|S| ≤ Cη_0², Σ|S|³ ≤ C𝒩), Σ|e_i|³ ≤ Cη_0𝒩, and Σ|e_i|(|b_i|²+|s_i|²+|w_i|²) ≤ Cη_0^{1/2}𝒩 as in (6.1). By Lemma 2(7) the terms 6tr Sb_i²+(3/2)tr Ss_i²−6tr b_i[w_i,s_i] are at least −3|tr ρ_i[v_i,u_i]| ≥ −12|ρ_i||s_i||b_i|, and Σ|ρ_i||s_i||b_i| ≤ Cη_0(‖σ‖_3+‖τ‖_3)‖s‖_3‖b‖_3 ≤ Cη_0𝒩 (Lemma 4 and Hölder). So Σ_i𝒞_i ≥ ⅛Σ(G)−Cη_0^{1/2}𝒩, and by Lemma 5

 Q ≥ M(G)+⅛Σ(G)−C_1η_0^{1/2}(M(G)+Σ(G)) ≥ (1/16)𝒩 if C_1η_0^{1/2} ≤ 1/16.

By (4.1) F(G) = ½Q; the last statement of Theorem A is Lemma 4. ∎

*Remark (the constant).* For A_i = (I−¼y²)^{1/2}−½(−1)^iz, B_i = (−1)^iy with small commuting symmetric z, y (constant in i, so not a finite perturbation), X_i = Y_i = Z_i = 0, μ_i = W_i = 0, h_i = −¼(z²+y²) = −¼S_i, and the density of Q is −8tr h_i³+O(|h_i|⁴) = ⅛tr S_i³+O(|S_i|⁴). Cutting such a sequence off smoothly far away costs only a bounded amount of M(G), so the lower bound cannot hold with a constant larger than ⅛. The numerical minima in Section 9 are of this type.

---

## 8. From blocks to J

Let A_m := m T_m⁴U_m².

**Lemma 6.** Φ_{A_m} = Φ∘T_m+const (Φ = x⁶/6−x⁴/2−x²) and a_0(A_m) = 4m. If J is a two-sided Jacobi matrix with finitely many p_n ≠ 1, q_n ≠ 0, then H_{A_m}(J) = F(T_m(J)), where T_m(J) is written in blocks of size m.

*Proof.* For z ∉ [−2,2] let √(z²−4) ~ z at ∞. Since (1/π)∫_{−2}^2√(4−t²)/(t−z)dt = √(z²−4)−z, the formula for Φ_A' in Section 2 gives Φ_A'(z) = A(z)√(z²−4)+(1/π)∫_{−2}^2A(t)√(4−t²)/(z−t)dt = A(z)√(z²−4)+a_0/z+O(z^{−2}). So Φ_A' is the polynomial part of A(z)√(z²−4) at ∞, and −a_0 is the coefficient of 1/z.
Let z = w+1/w, |w| > 1, W = w^m, t = T_m(z) = W+1/W. Then U_m(z) = (W−1/W)/(w−1/w), √(z²−4) = w−1/w, dz = (w−1/w)dw/w, √(t²−4) = W−1/W, dt = (W−1/W)dW/W and dW/W = m dw/w. Hence A_m(z)√(z²−4)dz = t⁴(W−1/W)²dW/W = t⁴√(t²−4)dt, i.e. A_m(z)√(z²−4) = t⁴√(t²−4)T_m'(z). As a_0(x⁴) = (1/π)∫x⁴√(4−x²)dx = 4, t⁴√(t²−4) = Φ'(t)−4/t+O(t^{−2}). Now T_m'(z)/T_m(z) = m/z+O(z^{−3}) and T_m'(z)/T_m(z)² = O(z^{−2}); so A_m(z)√(z²−4) = (Φ∘T_m)'(z)−4m/z+O(z^{−2}), and Φ∘T_m is a polynomial. This proves the first claim.
T_m has leading coefficient 1, and T_m(S+S^{−1}) = S^m+S^{−m}. So T_m(J_0) is the free block matrix G_0, and T_m(J) is a finite perturbation of it; (T_m(J))_{n,n+m} = p_{n+1}⋯p_{n+m} (one path), and A_i is lower triangular with these diagonal entries, so Σ_ilog det A_i = mΣ_nlog p_n. Therefore H_{A_m}(J) = Σ_n[Φ(T_m(J))−Φ(T_m(J_0))]_{nn}−4mΣ_nlog p_n = F(T_m(J)). ∎

**Lemma 7 (truncation).** Let p_n → 1, q_n → 0. For n_0 < N let J^{(n_0,N)} be the two-sided matrix with the coefficients p_n, q_n for n_0 ≤ n < N and 1, 0 otherwise, and let J(N) be the half-line truncation of Section 2. Then |Λ_{A_m}(J(N))−H_{A_m}(J^{(n_0,N)})| ≤ C(J,n_0) for all N > n_0.

*Proof.* By [NPVY, (10)], Λ_{A_m}(J(N)) = Σ_{k≥0}([Φ_{A_m}(J(N))−Φ_{A_m}(J_0)]_{kk}−a_0log p_{k+1}). For k ≥ d := deg Φ_{A_m} the k-th term is a fixed function of the coefficients with indices at distance ≤ d from k, the same as for two-sided matrices. So the terms with k ≥ n_0+d agree with those of J^{(n_0,N)}, whose terms with k < n_0−d vanish; the remaining boundedly many terms and Σ_{k≤n_0}log p_k are bounded by C(J,n_0). ∎

*Proof of Theorem B.* **Step 0.** Λ_A(J) < ∞ ⟺ Λ_{A_m}(J) < ∞ for J ∈ 𝒥. Put h = log(√(4−x²)/(2πσ'_ac)). Since log⁺t ≤ t, the negative part of h is integrable against A√(4−x²), so Λ_A(J) < ∞ iff ∫_{−2}^2h⁺A√(4−x²)dx < ∞ and Σ_XF_A < ∞. A and A_m have the same zeros in [−2,2] with the same multiplicities and do not vanish at ±2, so A/A_m lies between two positive constants on [−2,2]; near ±2 both F_A(x) and F_{A_m}(x) are comparable with |x∓2|^{3/2}, and only finitely many points of X lie outside a neighbourhood of [−2,2].

**Step 1.** *Notation for truncations.* Let p_n → 1, q_n → 0. All entries of T_m(J')−T_m(J_0) are polynomials without constant term in the numbers p_n−1, q_n of J'; so if i_0 is large, all blocks of T_m(J) with i ≥ i_0 and all blocks of T_m(J^{(n_0,N)}), n_0 = i_0m, N > n_0, are so close to I and 0 that Theorem A applies to their gauged versions. Let G' = T_m(J^{(n_0,N)}), O'_i its gauge (O'_i = I for i → −∞) and G̃' the gauged matrix. The blocks A_i, B_i of G' coincide with those of T_m(J) for i_0+1 ≤ i ≤ N/m−3 (they depend only on coefficients with indices in [im−m,im+2m)), they are I and 0 for i < i_0−1 and i > N/m+1, and the boundedly many others are bounded. For i_0+1 ≤ i ≤ N/m−2 the recursions for O'_i and for the gauge O_i of T_m(J) agree, so O'_i = O_iQ with a fixed orthogonal Q; hence Ã'_i = Q^TÃ_iQ, B̃'_i = Q^TB̃_iQ for i_0+1 ≤ i ≤ N/m−3. Therefore

(8.1) M(G̃')+Σ(G̃') = Σ_{i_0+3≤i≤N/m−5}(|X̃_i|²+|Ỹ_i|²+|Z̃_i|²+tr S̃_i³)+O(1),

with the terms of J on the right and a bound for O(1) that does not depend on N (each term involves the blocks i−2, …, i+2; conjugation by Q changes no norm and no trace; the other terms are boundedly many and bounded). And by Lemma 6, F(G̃') = F(G') = H_{A_m}(J^{(n_0,N)}).

**Step 2 (necessity).** Let Λ_A(J) < ∞. By [D], p_n → 1 and q_n → 0. By Step 0 and [NPVY, Theorem 1.4], the series for Λ_{A_m}(J) converges; Λ_{A_m}(J(N)) differs from its partial sums by boundedly many bounded terms near N, so it is bounded, and by Lemma 7 and Step 1 F(G̃') ≤ C uniformly in N. Theorem A bounds the left side of (8.1), and N → ∞ gives the condition of Theorem B.

**Step 3 (sufficiency).** Let p_n → 1, q_n → 0 and let the sum in Theorem B be finite. By (8.1) M(G̃')+Σ(G̃') ≤ C uniformly in N, so F(G̃') ≤ C by Theorem A, sup_NΛ_{A_m}(J(N)) < ∞ by Lemma 7, Λ_{A_m}(J) < ∞ by [NPVY, Corollary 2.3], and Λ_A(J) < ∞ by Step 0. ∎

*Proof of the corollaries.* 1. For m = 1, A_i = p_{i+1} > 0, V_i = 1, no gauge is needed. In the notation of the recorded proof of Theorem 8 (l_n = p_{n+1}p_{n+2}−1, k_n = 2−p_n²−p_{n+1}²−q_n², m_n = (−1)^np_{n+1}(q_n+q_{n+1}), 4δ_n = (p_n−p_{n+1})²+q_n²): h_i = l_i, μ_i = −m_i, S_i = 4δ_i, and X_i, Y_i, Z_i agree up to sign. So the condition is X, Y, Z ∈ ℓ², δ ∈ ℓ³ (p_n → 1, q_n → 0 follow from it, see that proof). 2. The zeros of T_2 = x²−2 are ±√2, that of U_2 = x is 0. 3. If A ≤ CA_m near [−2,2], then Λ_{A_m}(J) < ∞ implies Λ_A(J) < ∞ (same argument as in Step 0; F_A ≤ CF_{A_m} near ±2); the converse case is the same with A_m and A exchanged. ∎

---

## 9. Numerical checks (evidence only; no proof uses them)

- `code_A/check_identities.py` (output `check_identities.txt`): Lemma 2(1)–(7) for random 3×3 blocks and the algebra of Lemma 5(iii), (iv), up to rounding (≤ 3·10^{−14}).
- `code_A/block_ratio.py` (`block_ratio.txt`): the exact formula Q = M+ΣC_i+R agrees with traces of the full matrices (relative error 10^{−15}); the ratio Q/(M+Σ), minimized and maximized over symmetric blocks with entries ≤ 0.1 in absolute value: m = 2, 80 blocks: [0.144, 1.99]; m = 3, 24 blocks: [0.171, 1.75]. The minimizers are long plateaus of the type of the remark at the end of Section 7 (limit ⅛ for small amplitudes).
- `code_A/check_translation.py` (`check_translation.txt`): H_{A_m}(J) = F(T_m(J)) for random finite perturbations J, m = 1, 2, 3, with Φ_{A_m} and a_0 computed from the definition (agreement to about 13 digits; a_0 = 4, 8, 12); (1.1) and the invariance of M and Σ under the gauge to machine precision.

---

## 10. What the condition means, and what is not covered

*At the zeros.* The block S_i is quadratic in the first-order perturbation of the blocks of T_m(J). A wave of J at the frequency of a zero x_k of T_m changes T_m(J) to first order with the factor T_m'(x_k) ≠ 0, so tr S_i³ controls its amplitude in ℓ⁶ (multiplicity 4: exponent μ+2 = 6). At a zero of U_m one has T_m' = mU_m = 0, the first-order part vanishes, and the condition comes from M. Example (m = 2, zero at 0): p_n = 1+½c(−1)^n, q_n = 0, constant small c. Then J²−2 has the entries G_{nn} = c²/2, G_{n,n+1} = 0, G_{n,n+2} = 1−c²/4; A_i = (1−c²/4)I, B_i = (c²/2)I, S_i = (c⁴/4)I, X_i = (2c²−c⁴/2)I. So M gives the exponent 4 and S_i a weaker one, as Theorem 2 of the sheet predicts for a double zero.
*Form of the condition.* X̃, Ỹ, Z̃ ∈ ℓ² is (r2) for A_m with quadratic (and higher) corrections built in: linearly, the terms are second differences of the blocks of T_{2m}(J). So for this family the exact condition consists of finitely many local (real-analytic) expressions in ℓ² and ℓ³; the opposite statement, that no such finite set of local conditions exists, is false for these weights.

*What the method needs.* The folding G = T_m(J), K = 2−G² = −T_{2m}(J), makes the density of H_{A_m} a cubic polynomial in the entries of a block matrix whose free part is S^m+S^{−m}. The only polynomials P for which P(S+S^{−1}) is a free block matrix are ±T_m: P(2cos φ) = ±2cos mφ. So the zeros of multiplicity 4 must be the zeros of one T_m, and the other points 2cos(kπ/m) then have multiplicity 2.
*Other weights with zeros of multiplicity 4.* For BV sequences Theorem 6 of the sheet decides the frozen part, which is positive for every A. In regions where the amplitudes vary on their natural scale the density changes sign, and one needs a coercivity estimate for the effective energy that survives localization: at an interior zero of multiplicity 4 an energy of the type of the fifth NLS integral, at ±2 the KdV energy 𝓗 of `targets/jacobi-higher-order-criterion` (numerically coercive: minima 0.0060–0.0065 of the normalized quotient in three boxes). Theorem A provides this estimate for the Chebyshev family through the exact identity (7).

## 11. Literature and credit

The model for the scalar part (trace formula, interpolation inequality, sign from the averaged relation, truncation) is proof B of Theorem 8 of the sheet, recorded in `targets/jacobi-simon-counterpart-2/blind_reconstruction_B.md`. The idea to use T_m(J) goes back to NPVY for A = U_m² (condition: T_m(J)−T_m(J_0) Hilbert–Schmidt) and to Damanik–Killip–Simon (periodic matrices as block Jacobi matrices). New as far as I can tell: Theorem A for m ≥ 2 (a Killip–Simon type estimate for matrix-valued Jacobi matrices with weight x⁴), the identity (7), and Theorem B for m ≥ 2, in particular the first exact condition for all J ∈ 𝒥 with more than one zero of multiplicity 4.

## 12. Steps an auditor should attack hardest

1. Lemma 1: the path count for non-commuting blocks, in particular 6tr μ_iμ_{i+1}Λ_i^T and the antisymmetric part of Λ_i in the quadratic terms.
2. Lemma 2(4), (7): the sign (−1)^{i+1} cancels in [w_i,s_i]; the identity for |P|².
3. Lemma 4: the order of the estimates (s, b by interpolation; then a, h, σ, W, w, μ, k, Λ).
4. Lemma 5(ii)–(iv): that every remaining cubic term has a factor X, Y or Z; the summation by parts for W_{i−2}²−W_i².
5. Step 1 of the proof of Theorem B: the gauges of J and of its truncations differ by a constant rotation.
6. Lemma 6: Φ_A' is the polynomial part of A(z)√(z²−4), with NPVY's normalization.

---

## Errata after the audit (22 December 2026)

No statement and no proof step needed a change. Remarks of the hostile audit (`audit_hostile_A.md`, Section 7) and of the recorder:
1. *Section 7, "Remark (the constant)".* The number ⅛ refers to Q; for F = ½Q in Theorem A it is 1/16. (`blind_reconstruction_A.md`, Section 9, item 5, has the same constant.)
2. *Section 11, credits.* The sum rule for block Jacobi matrices with the weight 1 is known: D. Damanik, R. Killip, B. Simon, Ann. of Math. 171 (2010), Theorem 10.1; for operator-valued coefficients B. Missaoui, arXiv:2612.15714 (2026, unrefereed).
3. *Status line and Section 10.* "Not yet audited" is outdated. The other positions of zeros of multiplicity 4 in (−2,2) are settled by Theorem D of `constructor_A2.md`, if A(±2) ≠ 0. All weights of Theorem B are covered there; for them Theorem B is a second form of the condition, with an independent proof.
