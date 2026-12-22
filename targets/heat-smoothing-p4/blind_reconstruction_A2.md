Curated by Paata Ivanisvili

# Blind reconstruction A2 (level 1): `heat-smoothing-p4`, second result (p = 4, eight windows of Hermite degrees)

Statements file: `blind_statements_A2.md`, md5 cd0bb9bcb2138383d261931a66bc6c8d. Started 22 December 2026, 06:28 PT; all certificates verified 06:35 PT; first full version 06:44 PT; final version 06:57 PT.
Level 1: the statements files `blind_statements_A.md` and `blind_statements_A2.md` are the only files of the target folder that were opened, besides my own. `blind_hints_A2.md` was **not** opened. All certificates and programs are my own.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Theorem 1, all eight windows, all m, E f³Lf ≥ λE f⁴ | **VALID**: own exact rational certificates (Sections 2, 3) |
| Theorem 1, ‖S_tf‖_4 ≤ e^{−λt}‖f‖_4 | **VALID** (Section 3) |
| Proposition 2, the ratios r and "λ is at most r" | **VALID**, checked in rational arithmetic (Section 4) |
| "within 4% of the best constant for functions of one variable" | **VALID** for these eight windows (smallest λ/r is 0.96243, at (5,7)). It is special to them, see Section 5 |

**Constants.** λ* is the best constant that holds for all m, λ_1 the best constant for m = 1.

| Window | λ of Theorem 1 | certified here | limit of this method (SDP, floating point) | upper bound for λ* (exact example) | r of Proposition 2 |
|---|---|---|---|---|---|
| (1,3) | 0.92 | 0.9205 | 0.92091 | 0.922260 | 0.922259… |
| (1,5) | 0.89 | 0.892 | 0.89263 | 0.894031 | 0.894030… |
| (2,4) | 1.76 | 1.7635 | 1.76407 | 1.766250 | 1.766249… |
| (2,6) | 1.68 | 1.687 | 1.68777 | 1.689239 | 1.689238… |
| (3,5) | 2.57 | 2.573 | 2.57382 | **2.589145** (R²) | 2.591014… |
| (3,7) | 2.43 | 2.443 | 2.44430 | 2.455942 | 2.455941… |
| (4,6) | 3.36 | 3.368 | 3.36887 | **3.393932** (R⁴) | 3.420395… |
| (5,7) | 4.10 | 4.157 | 4.15807 | **4.232508** (R⁶) | 4.260055… |

So all claimed constants are correct and close to the limit of the method; the largest possible improvement is at (5,7). In the windows (3,5), (4,6), (5,7) the upper bound r of Proposition 2 is not the best one: functions of more variables give less.

## 2. The method

**2.1 Tensors and graphs.** For a symmetric j-tensor φ on R^m let I_j(φ) = Σ φ_{i_1…i_j} :x_{i_1}⋯x_{i_j}:, where :x_{i_1}⋯x_{i_j}: = He_α(x), α_i = number of l with i_l = i. The map I_j is a bijection from the symmetric j-tensors onto H_j = span{He_α : |α| = j}, and L I_j(φ) = j I_j(φ). So every f in V_{[d,D]}(R^m) is f = Σ_{j=d}^D I_j(f_j).
Let 𝒩 be the set of loopless multigraphs N on the vertices 1, 2, 3, 4 (n_{ab} edges between a and b) with all degrees in [d,D]. Let ⟨N⟩ be the full contraction of the tensors f_{deg 1}, …, f_{deg 4} along the edges of N. By the diagram formula for Gaussian variables E Π_vI_{j_v}(φ_v) is the sum over the graphs with degrees j_1,…,j_4 of (Πj_v!/Πn_{ab}!)·(contraction). As E f³Lf is symmetric in the four factors, j_4 may be replaced by (j_1+…+j_4)/4 = |E(N)|/2. Hence for all m

(2.1) E f³Lf − λE f⁴ = Σ_{N in 𝒩} (|E(N)|/2 − λ)·(Π_v deg(v)!/Π_{a<b}n_{ab}!)·⟨N⟩.

⟨N⟩ depends only on the isomorphism class of N, because equal degrees carry equal tensors.

**2.2 Quadratic covariants.** For d ≤ i ≤ j ≤ D and 0 ≤ r ≤ i let T_a = f_i ⊗_r f_j, a = (i,j,r): r indices are contracted, A = i − r and B = j − r ≥ A are free, K = A + B. T_a is identified with the polynomial T_a(x,y), of degree A in x and B in y, x, y in R^m. For two such objects with the same K let ⟨T_a,T_b⟩_t be the contraction in which t of the A indices of T_a meet indices of the A' group of T_b, A − t meet the B' group, and A' − t indices of the B group of T_a meet the A' group. If b = (k,l,s), then ⟨T_a,T_b⟩_t = ⟨N⟩ with n_12 = r, n_34 = s, n_13 = t, n_14 = A − t, n_23 = A' − t, n_24 = B − A' + t.

**Lemma 1.** Let 0 ≤ q ≤ K/2 and N = K − 2q. For polynomials P, P' of bidegrees (A,B), (A',B') with A + B = A' + B' = K and A, B, A', B' ≥ q put

(2.2) G_q(P,P') = (1/N!) Σ_{k=0}^q ((−1)^k/(k!(N+2)_k))·((B−q+k)!/(B−q)!)·((B'−q+k)!/(B'−q)!)·[U_{q−k}P, U_{q−k}P'],
[U_lP, U_lP'] = C(B,l)C(B',l)(K−l)! l! Σ_t (C(A,t)C(B−l,A'−t)/C(K−l,A'))·⟨P,P'⟩_t,

where (c)_k = c(c+1)⋯(c+k−1). Then G_q is a Gram form: for all P_1,…,P_s the matrix (G_q(P_a,P_b)) is symmetric and positive semidefinite.

*Proof.* On real polynomials in (x,y) the Fischer product [P,P'] = P(∂_x,∂_y)P' (at 0) is positive definite, and multiplication by x_i is adjoint to ∂/∂x_i. So E_+ = x·∂_y and E_− = y·∂_x are adjoint to each other; [E_+,E_−] = x·∂_x − y·∂_y is A − B on bidegree (A,B). Thus E_± generate a representation of sl_2 on the finite-dimensional space of polynomials of total degree K.
Let U_lP = E_+^{B−l}P/(B−l)! for l ≤ B. It has the bidegree (K−l,l). If P is given by the tensor S, then U_lP(x,y) = C(B,l)·S(x^A; x^{B−l}y^l). The Fischer product of two polynomials of bidegree (K−l,l) is (K−l)! l! times the product of their symmetrized tensors, and this is an average over the bijections between the K−l slots with x of the two tensors. The number t of slots of the A group that meet the A' group has the hypergeometric law C(A,t)C(B−l,A'−t)/C(K−l,A'). This is the second line of (2.2).
Let 𝒲 be the space of polynomials of bidegree (K−q,q), and pr = Σ_{k=0}^q((−1)^k/(k!(N+2)_k))E_−^kE_+^k on 𝒲. *pr is an orthogonal projection.* It is self-adjoint. 𝒲 is the orthogonal sum of the spaces 𝒲_i, i = 0,…,q, of the vectors of weight N in the irreducible representations with highest weight N + 2i. On 𝒲_i, E_−^kE_+^k is the number k!C(i,k)(N+i+1)_k. So pr is on 𝒲_i the number Σ_k(−1)^kC(i,k)(N+i+1)_k/(N+2)_k = (1−i)_i/(N+2)_i (Chu–Vandermonde), which is 1 for i = 0 and 0 for i ≥ 1.
Now E_+^kU_qP = ((B−q+k)!/(B−q)!)U_{q−k}P. So the first line of (2.2) is G_q(P,P') = [pr U_qP, U_qP']/N! = [pr U_qP, pr U_qP']/N!, a Gram form. ∎

For i = j the polynomial T_a(x,y) is symmetric in x and y, and G_q(T_a, ·) = 0 for odd q; these entries are left out.

**2.3 Certificates.** Let λ be rational, and for every (K,q) let X^{(K,q)} be a positive semidefinite rational matrix, indexed by the a = (i,j,r) with d ≤ i ≤ j ≤ D, i + j − 2r = K, i − r ≥ q. If

(2.3) Σ_{N in 𝒩}(|E(N)|/2 − λ)(Πdeg(v)!/Πn_{ab}!)·N = Σ_{K,q}Σ_{a,b}X^{(K,q)}_{ab}G_q(T_a,T_b)

holds as an identity between formal linear combinations of isomorphism classes of graphs, then E f³Lf ≥ λE f⁴ for every m and every real f in V_{[d,D]}(R^m): insert the contractions ⟨N⟩, use (2.1), and note that the right side is a sum of traces of products of two positive semidefinite matrices.

(2.3) is a finite system of linear equations, one for each class. The blocks are small:

| Window | (1,3) | (1,5) | (2,4) | (2,6) | (3,5) | (3,7) | (4,6) | (5,7) |
|---|---|---|---|---|---|---|---|---|
| classes of graphs | 18 | 108 | 30 | 176 | 44 | 256 | 62 | 81 |
| blocks (K,q) | 13 | 31 | 21 | 43 | 31 | 57 | 43 | 57 |
| largest block | 4 | 8 | 4 | 9 | 4 | 9 | 4 | 4 |

## 3. Proof of Theorem 1

For each window and the constant λ of Theorem 1, `code_blind_A2/cert_d_D_λ.json` contains matrices X^{(K,q)} with rational entries (at most 31 characters each). `verify.py` checks with integers and fractions only: all X^{(K,q)} are symmetric and positive definite (all pivots of the LDLᵀ decomposition are positive), and (2.3) holds for every class of graphs. Its output is `verify.txt`: all certificates are valid. By 2.3, E f³Lf ≥ λE f⁴ for all m. The same holds for the larger constants 0.9205, 0.892, 1.7635, 1.687, 2.573, 2.443, 3.368, 4.157.

*Semigroup.* S_tf stays in V_{[d,D]}(R^m), and y(t) = E(S_tf)⁴ satisfies y' = −4E(S_tf)³LS_tf ≤ −4λy. So y(t) ≤ e^{−4λt}y(0). ∎

*How the certificates were found.* `graphs.py` sets up (2.3) exactly, with another formula for G_q (inversion of an identity for GL_2 matrix coefficients). `sdp.py` solves the semidefinite program in floating point (largest λ; for fixed λ the largest smallest eigenvalue). `certify.py` rounds the free variables to 4 or 5 decimals and solves for the others exactly. `verify.py` shares no code with these files and uses (2.2); so the two formulas for G_q confirm each other. A test with random tensors on R² and R³ confirmed (2.1) and the positivity of the matrices G_q.

## 4. Proposition 2

If λ is a constant for the window (d,D) and all m, then it holds for m = 1 and for the given g, so λ ≤ r. `upper_bounds.py` computes the ratios exactly. They agree with the statement in all given digits:
(1,3) 181358491957/196645919319 = 0.92225912; (1,5) 1036480320295/1159333906811 = 0.89403089; (2,4) 1063497898/602122037 = 1.76624975; (2,6) 1.68923832; (3,5) 798409945/308145739 = 2.59101407; (3,7) 2.45594142; (4,6) 31336485734/9161656289 = 3.42039526; (5,7) 281269092621/66024743803 = 4.26005580.
λ/r is 0.99755, 0.99549, 0.99646, 0.99453, 0.99189, 0.98944, 0.98234, 0.96243. As λ ≤ λ* ≤ λ_1 ≤ r, the last sentence of Proposition 2 follows. ∎

## 5. How far can such certificates go?

Write λ*(d,D) for the best constant that is valid for all m, and λ_1(d,D) for the best constant on R. Every certificate, of this or of any other type, gives a λ ≤ λ*(d,D) ≤ λ_1(d,D).

**5.1 Exact gaps.** *For d = 3, 4, 5, 6, 7, 8 and D = d+2, λ*(d,D) < λ_1(d,D).* So in these windows no certificate can reach the constant of functions of one variable. `gap.py` proves in rational arithmetic (Sturm sequences for the forms on R; exact moments for the examples):

| Window | example, quotient E f³Lf/E f⁴ | on R, for all g ≠ 0 |
|---|---|---|
| (3,5) | R², 2.589144… | E g³Lg > 2.59·E g⁴ |
| (4,6) | R⁴, radial, 3.393931… | > 3.41 |
| (5,7) | R⁶, x_1·g(abs(x)²), 4.232507… | > 4.25 |
| (6,8) | R⁹, radial, 5.031872… | > 5.1 |
| (7,9) | R¹⁶, x_1·g(abs(x)²), 5.887320… | > 5.95 |
| (8,10) | R¹⁶, radial, 6.694932… | > 6.8 |

**5.2 The gap is not bounded.** Let ξ be a standard Gaussian variable and μ = sup_κ E(κ+ξ)³/E(κ+ξ)⁴ = sup_κ (κ³+3κ)/(κ⁴+6κ²+3) = 0.4028….

**Proposition 5.** (a) λ_1(2n,2n+2) = 2n + 2 − (2μ+o(1))(2n)^{1/2} as n → ∞. (b) λ_1(2n,2n+2) − λ*(2n,2n+2) ≥ c·n^{1/2} for large n, with some c > 0.

*Proof.* The notation and the steps (a)–(f) of the proof of Theorem 11 in `blind_reconstruction_A.md`, Section 7.2, are used with p = 4: e(θ) = e_4(θ), e(0) = 1/2, and e(θ) < 1/2 for some θ in (0,θ_0]. Let d = 2n. If f = c_0F_0 + c_1F_1 + c_2F_2 with F_i in H_{d+i}, then Lf = (d+2)f − 2c_0F_0 − c_1F_1, so
E f³Lf/E f⁴ = d + 2 − 2Δ(f), Δ(f) = E f³(c_0F_0 + ½c_1F_1)/E f⁴.
*Upper bounds.* Let α_n, θ, P_n, W_n, Z_n, μ_n, u_n, b be as there, and f = (P_n − aP_{n+1})(abs(x)²/2) with a = (1 + κ/n^{1/2})/(nW_n(u_n)). For s ≥ nb, f/P_n = −n^{−1/2}(κ + Z_n(1 + κ/n^{1/2})), and Z_n → e(θ)^{1/2}ξ under μ_n with all moments. The integrals of f³P_n and f⁴ over s ≤ nb are at most e^{−ηn}∫_{s≥nb}P_n⁴ by step (f), and ∫_{s≥nb}f⁴ is of the order n^{−2}∫_{s≥nb}P_n⁴. So Δ(f)/n^{1/2} → −E(κ + e(θ)^{1/2}ξ)³/E(κ + e(θ)^{1/2}ξ)⁴, and for the best κ this is μ/e(θ)^{1/2}. With α_n = −1/2 this gives "≤" in (a). With α_n = ⌊2θn⌋/2 it gives λ*(2n,2n+2) ≤ 2n + 2 − (2μ+o(1))(n/e(θ))^{1/2}.
*Lower bound in (a).* Suppose that for some δ > 0 there are f_n = c_0h_d + c_1h_{d+1} + c_2h_{d+2} with Δ(f_n) ≥ (μ+δ)(2n)^{1/2} for infinitely many n. Let max abs(c_i) = 1 and c_i → c_i^∞ along a subsequence. Put u = x²/(2n). On ±x ≥ (2nb)^{1/2} we have f_n/h_d = g_± := c_0 ± c_1ρ + c_2σ, where σ = h_{d+2}/h_d = 2nW_n(u)/((2n+1)(2n+2))^{1/2} → w(u) and, by the recurrence, ρ = h_{d+1}/h_d (for x > 0) → (1+w)/u^{1/2} = w^{1/2}, with all derivatives, locally uniformly for u > 4. Under μ_n, u → u_*, where w = 3. Let D_± = E_{μ_n}g_±⁴ and N_± = E_{μ_n}g_±³(c_0 ± ½c_1ρ). As abs(h_j(x)) ≤ e^{x²/4} for all j, the part abs(x) < (2nb)^{1/2} is negligible by step (f), and Δ(f_n) = (N_+ + N_− + O(e^{−ηn}))/(D_+ + D_− + O(e^{−ηn})). Let q(s) = c_0^∞ + c_1^∞s + c_2^∞s². If q(3^{1/2}) ≠ 0 or q(−3^{1/2}) ≠ 0, then D_+ + D_− is bounded from below and Δ(f_n) is bounded, a contradiction. So c_1^∞ = 0 and c_0^∞ = −3c_2^∞ ≠ 0, and we may divide by c_0: c_0 = 1, c_1 → 0, c_2 → −1/3. With u = u_n + y/n^{1/2} we get n^{1/2}g_± = κ_± + βy + r_±, where κ_± = n^{1/2}g_±(u_n), β = −w'(u_*)/3 and r_± → 0 in L⁴(μ_n) (relative to 1 + abs(κ_±)), and βy converges in law, with all moments, to a Gaussian variable of variance (w'/w)²/abs(Φ'') = e(0) = 1/2. So N_±/D_± ≤ n^{1/2}(sup_κE(κ + 2^{−1/2}ξ)³/E(κ + 2^{−1/2}ξ)⁴ + o(1)) = (μ+o(1))(2n)^{1/2}, and D_± ≥ cn^{−2}. Hence Δ(f_n) ≤ max(N_+/D_+, N_−/D_−) + o(1) ≤ (μ+o(1))(2n)^{1/2}, a contradiction.
(b) follows, because e(θ)^{−1/2} > 2^{1/2}. ∎
(Numerical check, `prop5_check.txt`: (quotient − 2n − 2)/n^{1/2} at n = 640 is −1.171 for the line, −1.215 for α = n/2, −1.291 for α = 2n; the limits are −1.139, −1.184, −1.261, and the differences halve when n is multiplied by 4. The gap for α = 2n is 0.19, 0.71, 3.04 at n = 5, 40, 640.)

**5.3 What this means, precisely.**
1. *It limits:* a family of certificates with λ(d,D) = λ_1(d,D), or with λ_1(d,D) − λ(d,D) bounded, uniformly in the degree. This is impossible for every method. In particular a proof by reduction to one variable cannot work window by window.
2. *It does not limit* an estimate λ(d,D) ≥ c·d with a fixed c > 0 for all windows, which is what heat smoothing needs. All examples here have quotients d − O(d^{1/2}) in the window (d,d+2), and a relative loss against R of 0.07% to 2% for d ≤ 8.
3. *The method itself* loses more. The optimum of the semidefinite program is a hard limit for certificates of the form (2.3). In the windows (d,d+2) it is 0.960, 0.953, 0.947, 0.941 of λ_1 for d = 7, 8, 9, 10 (table in 5.4). So "within 4%" is a fact about the eight windows and not the beginning of a uniform statement for short windows. In all windows of the table the optimum is still at least 0.73·d.

**5.4 Table** (`trend.py`, `wide.py`; floating point, evidence only). "sdp" is the optimum of the semidefinite program, so a lower bound for λ* up to the solver accuracy (about 10^{−4}; for (2,10), (3,11), (5,11) and (4,12) the solver itself reported reduced accuracy). "up" is the smallest quotient that I found among f = Y_l(x)g(abs(x)²) with Y_l harmonic of degree l ≤ d on R^m, m ≤ 60. "line" is the smallest quotient on R.

| (d,D) | sdp | up (m) | line | sdp/line | up/line | sdp/d |
|---|---|---|---|---|---|---|
| (6,8) | 4.9436 | 5.0319 (9) | 5.1096 | 0.9675 | 0.9848 | 0.824 |
| (7,9) | 5.7288 | 5.8870 (16) | 5.9676 | 0.9600 | 0.9865 | 0.818 |
| (8,10) | 6.5131 | 6.6949 (16) | 6.8329 | 0.9532 | 0.9798 | 0.814 |
| (9,11) | 7.2964 | 7.5655 (30) | 7.7046 | 0.9470 | 0.9819 | 0.811 |
| (10,12) | 8.0785 | 8.3808 (30) | 8.5820 | 0.9413 | 0.9765 | 0.808 |
| (4,8) | 3.1802 | 3.2050 (2) | 3.2234 | 0.9866 | 0.9943 | 0.795 |
| (5,9) | 3.9064 | 3.9786 (4) | 4.0007 | 0.9764 | 0.9945 | 0.781 |
| (6,10) | 4.6263 | 4.7186 (5) | 4.7879 | 0.9663 | 0.9855 | 0.771 |
| (1,7), (1,9), (1,11) | 0.8732, 0.8611, 0.8525 | line | 0.8748, 0.8624, 0.8550 | 0.998, 0.998, 0.997 | 1 | 0.873, 0.861, 0.853 |
| (2,8), (2,10) | 1.6385, 1.6125 | line | 1.6395, 1.6126 | 0.9994, 1.0000 | 1 | 0.819, 0.806 |
| (3,9), (3,11) | 2.3607, 2.3094 | line | 2.3620, 2.3094 | 0.9994, 1.0000 | 1 | 0.787, 0.770 |
| (4,10), (4,12) | 3.0625, 2.9849 | line | 3.0765, 2.9849 | 0.9955, 1.0000 | 1 | 0.766, 0.746 |
| (5,11), (5,13) | 3.7525, 3.6524 | 3.7917 (2), line | 3.7997, 3.6617 | 0.9876, 0.9975 | 0.9979, 1 | 0.750, 0.730 |

**5.5 Observation: the failure belongs to short windows.** (No proof, p = 4 only.)
For fixed d and growing D the best dimension m in "up" decreases. For d = 4,…,8 some m ≥ 2 is best at D = 3d − 4, and the line is best at D = 3d − 2 (`wide.txt`). In wide windows the semidefinite program, which is a lower bound in all dimensions, reaches the line: at (2,10), (3,11) and (4,12) the two numbers agree to 4 or 5 digits. So for wide windows, and for full tails (D = ∞), nothing here contradicts the equality of the constants for all m and for m = 1; at these three windows the certificates of this method are sharp as far as the numbers show.
For the repair of the first result this means: the hypothesis (1D_p) of `blind_statements_A.md` is false, because it is required for *every* window [d,D]. The weaker hypothesis

(1D_p^∞) for all m, d ≥ 1, t > 0: sup ‖S_tf‖_p/‖f‖_p over the real Gaussian tails f ≠ 0 of level d on R^m is equal to the same supremum on R,

is not touched by the counterexamples. It follows from (1D_p) by density, and it is still enough for the conclusion of Theorem 1 there: by Proposition 9 of `blind_reconstruction_A.md` and density the supremum on R is at most e^{−c_pdt}. I do not claim (1D_p^∞) for any p; for 1 < p < 2 it must fail for the same reason as (1D_p).

## 6. Sources and literature

No black box is used. Standard facts: the diagram formula for Gaussian variables, finite-dimensional representations of sl_2, the Chu–Vandermonde sum. Proposition 5 uses Section 7.2 of `blind_reconstruction_A.md`, which has not had a second check yet; Theorem 1, Proposition 2 and 5.1 do not depend on it.
A short search (arXiv, seven queries, 06:47 PT, after all proofs and certificates were finished: sums of squares, hypercontractivity, dimension-free, Hermite, Ornstein–Uhlenbeck, Wiener chaos) gave no earlier version of Theorem 1. Sums of squares for fourth moments of polynomials of low degree are a known tool; I did not look further for its history.

## 7. Files and disclosures

`code_blind_A2/`: `cert_*.json` (16 certificates: the eight constants of Theorem 1 and eight larger ones), `verify.py` + `verify.txt` (exact, standard library only; this is the part of the proof that uses a computer), `gap.py` + `gap.txt`, `upper_bounds.py` + `upper_bounds.txt` (exact); `graphs.py`, `sdp.py`, `certify.py` (how the certificates were found); `trend.py`, `wide.py`, `prop5_check.py`, `test_random.py` with outputs (floating point, evidence only).
To repeat the proof: `python3 verify.py cert_*.json` (about one second).
No other file of the target folder was opened, in particular not `constructor_A2.md`, `SKETCH.md`, `code_A`, or the hints. I did not list the target folder. No git command was used. One CPU process at a time.
