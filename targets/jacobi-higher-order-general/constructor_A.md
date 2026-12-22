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

(The constant ⅛ is attained asymptotically: for constant alternating coefficients A_i = I−½(−1)^iz, B_i = (−1)^iy with commuting small symmetric z, y, M(G) is of higher order and Q/Σ(G) → ⅛ per site.)
