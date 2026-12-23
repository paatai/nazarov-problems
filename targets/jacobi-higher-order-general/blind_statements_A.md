Curated by Paata Ivanisvili

# N149, `targets/jacobi-higher-order-general/`: statements for a blind reconstruction (constructor A, 22 December 2026)

All definitions and statements; no proofs, no hints (`blind_hints_A.md` has hints). Question of the problem: for a polynomial A ≥ 0 characterize Λ_A(J) < ∞ by local conditions on the coefficients of J when A has zeros of multiplicity ≥ 4 in [−2,2]. Known before (Theorem 8 of the sheet of N149): A with the only zero 0, of multiplicity 4.

## 1. Definitions

*Jacobi matrices.* Je_n = p_ne_{n−1}+q_ne_n+p_{n+1}e_{n+1}, p_n > 0, q_n ∈ ℝ, n ≥ 0 (half-line). J_0 is the free matrix (p ≡ 1, q ≡ 0). 𝒥 is the class of the bounded J with spectrum [−2,2] ∪ X, X accumulating at most at ±2. For a polynomial A ≥ 0 on ℝ,
Λ_A(J) = Σ_{x∈X}F_A(x)+(1/2π)∫_{−2}^2log[√(4−x²)/(2πσ'_ac(x))]A(x)√(4−x²)dx ∈ (−∞,+∞], F_A(x) = |∫_{±2}^xA(t)√(t²−4)dt| for ±x > 2
(σ the spectral measure of e_0; positive constant factors in front of the two terms play no role).

*Chebyshev polynomials.* T_m(2cos φ) = 2cos mφ, U_m(2cos φ) = sin mφ/sin φ (U_1 = 1). In (−2,2) T_m has m simple zeros, U_m has m−1 simple zeros, and they are different.

*Block Jacobi matrices.* m ≥ 1; A_i, B_i ∈ ℝ^{m×m} (i ∈ ℤ), B_i = B_i^T, A_i invertible, A_i = I and B_i = 0 for all but finitely many i. On ℓ²(ℤ;ℝ^m): (Gu)_i = A_{i−1}^Tu_{i−1}+B_iu_i+A_iu_{i+1}; G_0 is the matrix with A_i = I, B_i = 0. |·| is the Frobenius norm, tr the trace of m×m matrices, and

 F(G) = Σ_itr[Φ(G)−Φ(G_0)]_{ii}−4Σ_ilog|det A_i|, Φ(x) = x⁶/6−x⁴/2−x².

If all A_i are symmetric and positive definite:
h_i = ½(A_iA_{i+1}+A_{i+1}A_i)−I, k_i = 2I−A_{i−1}²−A_i²−B_i², μ_i = (−1)^{i+1}(B_iA_i+A_iB_{i+1}),
X_i = k_i−h_i−h_{i−2}, Y_i = h_i−h_{i−2}, Z_i = μ_{i+1}^T−μ_i, S_i = (A_{i−1}−A_i)²+B_i²,
M(G) = Σ_i(|X_i|²+|Y_i|²+|Z_i|²), Σ(G) = Σ_itr S_i³.

*From J to blocks.* Let p_n → 1, q_n → 0 and G = T_m(J). For i ≥ 1 put A_i = (G_{im+a,(i+1)m+b})_{0≤a,b<m} and B_i = (G_{im+a,im+b})_{0≤a,b<m}. For i ≥ i_0 the A_i are invertible and close to I. For i ≥ i_0+2 put L_i = (A_iA_i^T)^{1/2}, R_i = (A_i^TA_i)^{1/2}, V_i = L_i^{−1}A_i, N_i = ½(R_iL_{i+1}+L_{i+1}R_i)−I, μ_i = (−1)^{i+1}(B_iA_i+A_iB_{i+1}) and
X_i = 2I−R_{i−1}²−L_i²−B_i²−V_iN_iV_i^T−V_{i−1}^TN_{i−2}V_{i−1}, Y_i = V_iN_iV_i^T−V_{i−1}^TN_{i−2}V_{i−1},
Z_i = V_iV_{i+1}μ_{i+1}^T−μ_i, S_i = (R_{i−1}−L_i)²+B_i².
(If the A_i are symmetric and positive definite, V_i = I, and these are the matrices above.)

## 2. Statements

**Theorem A.** For every m there are η_0 > 0 and C such that for all G as above with symmetric positive definite A_i and |A_i−I|, |B_i| ≤ η_0 for all i:
(1/C)(M(G)+Σ(G)) ≤ F(G) ≤ C(M(G)+Σ(G)).

**Theorem B.** Let m ≥ 1, and let A ≥ 0 be a polynomial whose zeros in [−2,2] are exactly the zeros of T_m, each with multiplicity 4, and the zeros of U_m, each with multiplicity 2 (for example A = mT_m⁴U_m²). Let J ∈ 𝒥. Then Λ_A(J) < ∞ if and only if p_n → 1, q_n → 0 and
Σ_{i≥i_0+2}(|X_i|²+|Y_i|²+|Z_i|²+tr S_i³) < ∞, with the matrices formed from the blocks of T_m(J).

**Corollary.** (m = 2) This is an exact condition for A = x²(x²−2)⁴ (zeros ±√2 of multiplicity 4, 0 of multiplicity 2), with G = J²−2: G_{nn} = p_n²+p_{n+1}²+q_n²−2, G_{n,n+1} = p_{n+1}(q_n+q_{n+1}), G_{n,n+2} = p_{n+1}p_{n+2}. (One-sided) If A ≥ 0 and A ≤ CT_m⁴U_m² near [−2,2], the condition of Theorem B is sufficient for Λ_A(J) < ∞; if A ≥ cT_m⁴U_m² near [−2,2], c > 0, it is necessary.

## 3. Facts that may be used without proof

1. (Nazarov–Peherstorfer–Volberg–Yuditskii, IMRN 2005) Let Φ_A'(z) = zA(z)−(1/π)∫_{−2}^2(A(t)−A(z))/(t−z)·√(4−t²)dt, a_0 = (1/π)∫_{−2}^2A√(4−x²)dx. For J ∈ 𝒥, Λ_A(J) < ∞ iff the series Σ_k([Φ_A(J)−Φ_A(J_0)]_{kk}−a_0log p_{k+1}) converges, and then the sum equals Λ_A(J) in the normalization of that paper. If J has only finitely many coefficients different from those of J_0, the series is a finite sum. If J(N) has the coefficients p_k, q_k for k < N and 1, 0 for k ≥ N, then Λ_A(J) ≤ liminf_NΛ_A(J(N)).
2. (Denisov, Proc. AMS 132 (2004)) If the essential spectrum of J is [−2,2] and σ'_ac > 0 a.e. on [−2,2], then p_n → 1, q_n → 0.

## 4. Not claimed

Zeros of multiplicity 4 at other points than the zeros of one T_m, zeros at ±2, multiplicities larger than 4, optimal constants.
