Curated by Paata Ivanisvili

# N118, part 3: all star bodies when n/k is close to an even integer

Third part of the constructor report on `busemann-k-intersection-2`. It uses `constructor_A2.md` (Theorem C and its proof) and the results of `paper/busemann-k-intersection`; it does not use
`constructor_A.md`. Notation as in `constructor_A2.md`: V_k(K), B_K, R_k(f) = ||Lambda_k f||_{n/k}/||f||_{n/(n-k)} (written R(f) there), d(K) = inf_E |K triangle E|/|K|.

## 1. Theorem E

**Theorem E.** Let n >= 2 and let m >= 4 be an even integer. There is eps > 0 (depending on n and m) such that for every real k with |k - n/m| <= eps and every origin-symmetric star body K in R^n,
V_k(K) <= V_k(B_K), with equality only for centred ellipsoids.

*The case k = k_0 := n/m, k_0 real.* Theorem 1 of `paper/busemann-k-intersection` is stated for integers k that divide n, but its proof uses only that n/k = m is an integer: with F = ||x||_K^{-n+k_0}
(homogeneous of degree -(m-1)k_0) and G = g(||x||_K), g(s) = min{1,(2-s)_+}, polar coordinates and Parseval's formula on S (degrees -(n-k_0) and -k_0) give
(0)  int_S (F^)^m = int_S F (F*...*F) = c^{-1} int_{R^n} G (F*...*F) dx,   m-1 factors F, c = int_0^infty g(s) s^{n-k_0-1} ds,
where the convolution converges absolutely because j k_0 < n for j < m. The Brascamp-Lieb-Luttinger inequality then gives int_S (F_K^)^m <= int_S (F_{B_K}^)^m. For even m the left side is int_S |F_K^|^m, so
N_{k_0}(K) <= 1 for all star bodies, with no condition on the sign of F_K^. Theorem E extends this to a neighbourhood of n/m. As far as I know, for n >= 3 these are the first real k with n/k not an integer for which
the inequality is known for all star bodies (for n = 2 it is Lieb's sharp Hardy-Littlewood-Sobolev inequality on the circle, for all k in (0,1)). The parameter k is real, as in Yaskin's local theorem;
eps is not explicit, so no integer pair (n,k) with k not dividing n is reached. Write N_k(K) = R_k(rho_K^{n-k}) = (V_k(K)/V_k(B_K))^{k/n}, so the claim is N_k(K) <= 1.

**Lemma 5 (Lipschitz dependence on k, uniformly in K).** Let J be a compact interval in (0,n/2). There is C with |N_k(K) - N_{k'}(K)| <= C|k - k'| for all k, k' in J and all star bodies K.
*Proof.* By approximation we may assume that rho = rho_K is smooth, and int rho^n dsigma = 1. Let r > 0 be such that the r-neighbourhood of J lies in (0,n/2), and p_x = n/(n-x), q_x = n/x. For complex z = x + iy
with 0 < x < n/2, the function |x|^{-n+z} g(x/|x|) has the same modulus as |x|^{-n+x}|g|; so Lemma 1 of `constructor_A2.md` gives ||T_zg||_{L^{q_x}} <= C_x ||g||_{L^{p_x}} with C_x independent of y, and C_x is bounded for x in
compact subsets of (0,n/2). Put u = T_k rho^{n-k}, chi = |u|^{q_k-1} sgn(u)/||u||_{q_k}^{q_k-1}, so int |chi|^{p_k} = 1 and int u chi = ||u||_{q_k}, and chi_z = |chi|^{p_k(1-z/n)} sgn(chi). Then |chi_z|^{p_x} = |chi|^{p_k}
and |rho^{n-z}|^{p_x} = rho^n, so Phi(z) = int_S (T_z rho^{n-z}) chi_z dsigma satisfies |Phi(z)| <= C on the strip dist(x,J) <= r. Phi is analytic there (rho^{n-z} is an analytic family of smooth functions). By Cauchy's
estimate |Phi(k) - Phi(k')| <= C|k-k'| if |k-k'| <= r/2. Now Phi(k) = ||T_k rho^{n-k}||_{q_k}, and |Phi(k')| <= ||T_{k'} rho^{n-k'}||_{q_{k'}} ||chi_{k'}||_{p_{k'}} = ||T_{k'} rho^{n-k'}||_{q_{k'}}. As T_k1 depends smoothly on k and is
positive, N_{k'}(K) >= N_k(K) - C|k-k'|. Exchange k and k'; for |k-k'| > r/2 use N <= C. []

**Lemma 6 (stability at k_0 = n/m).** Let m >= 4 be even, k_0 = n/m. If star bodies K_i satisfy N_{k_0}(K_i) -> 1, then d(K_i) -> 0.
*Proof.* Let |K_i| = |B|. In (0) for K_i the layer-cake formula (F = int_0^infty 1_{aK_i} (n-k_0) a^{-(n-k_0)-1} da, G = int_1^2 1_{bK_i} db) writes the right side as an integral,
with a fixed positive weight, of R_i(a,b) = int 1_{a_1K_i}(x_1) ... 1_{a_{m-1}K_i}(x_{m-1}) 1_{bK_i}(x_1+...+x_{m-1}) dx over a in (0,infty)^{m-1}, b in (1,2). By the Brascamp-Lieb-Luttinger inequality R_i <= R_B, and the integral
of the difference tends to 0. So, for a subsequence, R_i(a,b) -> R_B(a,b) for almost all (a,b). Choose such (a,b) with a_1, a_2 in (1-eta, 1+eta), a_3,...,a_{m-1} in (0,eta) and b in (1, 1+eta), eta small. (For m = 4 there is
one factor a_3.) Put psi = 1_{a_1B}*1_{a_2B}, h_i = 1_{a_3K_i}*...*1_{a_{m-1}K_i}, H_i = 1_{bK_i}*h_i, and H_B, h_B for B. Since K_i = -K_i, R_i(a,b) = int (1_{a_1K_i}*1_{a_2K_i}) H_i. With the symmetric decreasing rearrangement *,
R_i(a,b) = int_0^infty <1_{a_1K_i}*1_{a_2K_i}, 1_{H_i>s}> ds <= int_0^infty <psi, 1_{\{H_i>s\}*}> ds = int psi H_i* <= int psi H_B = R_B(a,b).
(The second inequality: int_{rB} H_i* = sup_{|E|=|rB|} int_E H_i <= int_{rB} H_B for all r by the Riesz inequality, and psi is radially nonincreasing.) So both gaps tend to 0. The second gap is the integral of
D_i(r) = int_{rB}(H_B - H_i*) >= 0 against -d psi(r), and -psi' > 0 on (|a_1-a_2|, a_1+a_2); so D_i -> 0 there, and since H_i* is radially nonincreasing, H_i* -> H_B at almost every radius in this interval. For small eta the
interval contains the radii of all levels {H_B > s}, 0 < s < sup H_B. Hence, for almost every such s, the radius of {H_i > s}* tends to the radius rho(s) of {H_B > s}, and (first gap, after passing to a subsequence)
<1_{a_1K_i}*1_{a_2K_i}, 1_{H_i>s}> / <psi, 1_{\{H_i>s\}*}> -> 1. The radii a_1, a_2, rho(s) satisfy the triangle inequality strictly. By Christ's theorem on near equality in the Riesz-Sobolev inequality
(arXiv:1506.00157, Theorem 1.1) there are ellipsoids E_i and vectors v_i with |K_i triangle (E_i + v_i)| -> 0. Since K_i = -K_i, also |(E_i+v_i) triangle (E_i-v_i)| -> 0, hence |E_i triangle (E_i+v_i)| -> 0 and d(K_i) -> 0. []

*Proof of Theorem E.* All constants in Sections 1-3 of `constructor_A2.md` can be chosen uniformly for k in a compact subset of (0,n/2): there the constants in Lemma 1 (Hausdorff-Young in weak L^p, Sobolev), the numbers m_1, m_2, theta_0, the constants of
Lemma 2, and the derivatives in Lemma 3 depend continuously on k. So Theorem C holds with delta and c that do not depend on k for |k - k_0| <= eps_0. Suppose Theorem E fails. Then there are k_i -> k_0 and star bodies K_i that are not
ellipsoids with N_{k_i}(K_i) >= 1. By Lemma 5, N_{k_0}(K_i) >= 1 - C|k_i - k_0|; by the case k = n/m, N_{k_0}(K_i) <= 1. So N_{k_0}(K_i) -> 1, and by Lemma 6 d(K_i) -> 0. By the uniform Theorem C,
N_{k_i}(K_i) <= exp(-c d(K_i)^2) for large i, so d(K_i) = 0. Then K_i is an ellipsoid (choose E_j with |K_i triangle E_j| -> 0; a limit ellipsoid E satisfies K_i = E up to a null set, and rho_{K_i} is continuous). Contradiction. []

## 2. Remark: a reformulation as a sharp estimate for the Radon transform

Let k >= 1 and d = n - 1 >= 2. For a Schwartz function g on R^d let f_g(theta) = |theta_1|^{-(n-k)} g(theta'/theta_1) (even, theta = (theta_1, theta')). Then, with p = n/(n-k), q = n/k,
(4)  int_S |f_g|^p dtheta = 2 int_{R^d} |g|^p dx,   int_S |T_k f_g|^q dtheta = (2 pi)^{-(k-1)q} int_{S^{d-1}} int_R | |D_s|^{k-1} Rg(omega,s) |^q ds domega,
where Rg(omega,s) = int_{x.omega = s} g is the Radon transform on R^d and |D_s|^{k-1} has the multiplier (2 pi |t|)^{k-1} in s.
*Proof.* (|x_1|^{-(n-k)} g(x'/x_1))^(1,zeta) = int |x_1|^{k-1} g^(x_1 zeta) e^{-2 pi i x_1} dx_1 (Fourier transform in x' first). For zeta = rho omega this is
rho^{-k} A(omega, 1/rho), A(omega,s) = int |t|^{k-1} g^(t omega) e^{-2 pi i ts} dt = (2 pi)^{-(k-1)} |D_s|^{k-1} Rg(omega,-s), because g^(t omega) is the one-dimensional transform of Rg(omega,.).
A function of degree -n on R^n has the same integral over S as twice its integral over the hyperplane {x_1 = 1}. The formulas follow with rho = 1/s, rho^{d-1-kq} drho = -ds, and (omega,s) -> (-omega,-s). []
So the conjecture for all real k in [1,n/2) (for all even f, with |T_kf|) is equivalent to the sharp endpoint inequality || |D_s|^{k-1} Rg ||_{L^{n/k}(S^{n-2} x R)} <= C ||g||_{L^{n/(n-k)}(R^{n-1})} with
extremal functions (1+|x|^2)^{-(n-k)/2} and their images under affine maps. For k = 1 it is the endpoint estimate of Oberlin and Stein with the extremals found by Christ (arXiv:1106.0719); for k = n/2 it is
Plancherel's formula. For bodies of revolution in R^5 and k = 2 it becomes a one-dimensional inequality with W(tau) = 2 int_0^infty r g dr - 2 tau int_0^tau r g(r) (tau^2-r^2)^{-1/2} dr:
int_0^infty |W|^{5/2} dtau <= C ( int_0^infty g^{5/3} r^3 dr )^{3/2} for g >= 0, with equality for g = (a+r^2)^{-3/2}. I have not proved it. (Numerical check of (4): `code_A2/check_radon.py`, agreement to 1e-6
with the harmonic expansion when the quadrature is fine enough.)

## 3. Monotone iteration K -> I_kK

Let 0 < k < n/2, p = n/(n-k), q = n/k, Lambda, R(f) as in `constructor_A2.md`, and T(f) = |Lambda f|^{q-2} Lambda f for real even f in L^p(S), f not 0.

**Proposition G.** (a) R(T(f)) >= R(f). If equality holds, then T(T(f)) is a multiple of f. (b) If I_kK and I_k(I_kK) exist, then
|I_k(I_kK)| / |I_kK|^{(n-k)/k} >= |I_kK| / |K|^{(n-k)/k}, and if equality holds, then I_k(I_kK) is a dilate of K.
*Proof.* (a) Since (q-1)p = q, ||T(f)||_p = ||Lambda f||_q^{q-1}. Lambda is self-adjoint, so by Hoelder's inequality
||Lambda f||_q^q = int (Lambda f) T(f) = int f Lambda T(f) <= ||f||_p ||Lambda T(f)||_q. Divide by ||f||_p ||T(f)||_p = ||f||_p ||Lambda f||_q^{q-1}. Equality in Hoelder's inequality means that
|Lambda T(f)|^{q-2} Lambda T(f) is a multiple of f. (b) For f = rho_K^{n-k} and L = I_kK, Lambda f is a positive multiple of rho_L^k and T(f) of rho_L^{n-k}; so (a) is the claim. []

So the conjecture for (n,k) follows if every K (or every f in L^p(S)) is attracted by the ellipsoids: by Theorem C', if a subsequence of T^j(f)/||T^j(f)||_p converges in L^p(S) to a multiple of f_E, then
R(f) <= lim R(T^j(f)) = 1. For k = 1 compare the results on fixed points and local attraction for the intersection body operator (Milman, Shabelman and Yehudayoff, arXiv:2408.08171).
Two numerical facts (evidence only): (1) (n,k) = (5,2), bodies of revolution, in logarithmic chart coordinates (Section 2) on intervals of length 32 to 64: from 60 random starts, also signed ones and starts with
log R near -0.5, the iteration converged to the ellipsoid profile, and the best value found stayed below the exact value for ellipsoids (`code_A2/zonal52_line.py`). (2) O(a) x O(b)-invariant functions, 120 harmonics,
(5,2) with (a,b) = (1,4), (2,3); (7,3) with (2,5), (3,4); (8,3) with (3,5), (4,4); (7,2) with (3,4); 20 starts each, half of them signed: R converged to 1.00000000 in all 140 runs and never decreased by more than
rounding (`code_A2/power_symmetric.py`). So for these classes no counterexample exists on the numerical level, even for signed functions.

## 4. Theorem H: the ellipsoids attract nearby bodies under K -> I_kK, in the volume metric

**Theorem H.** Let n >= 2 and 0 < k < n/2. There is delta_0 > 0 such that for every real even f in L^p(S) with dist(f) <= delta_0 (dist as in Theorem C'): dist(T^j(f)) -> 0 and R(T^j(f)) -> 1 as j -> infty.
In particular, if K is an origin-symmetric star body with d(K) small and all iterates I_k^jK exist (for k = 1 they always do), then d(I_k^jK) -> 0 as j -> infty.

For k = 1 and bodies close to a ball in the Banach-Mazur distance, convergence is a theorem of Fish, Nazarov, Ryabogin and Zvavitch (arXiv:1003.4056). Theorem H needs only that |K triangle E| is small, and covers all
0 < k < n/2. The linear part of T^2 at 1 has the eigenvalues (m_j/m_1)^2, j >= 1: 1 on H_2 (ellipsoids) and at most theta_0 = ((2+k)/(2+n-k))^2 < 1 on the higher harmonics; for k = 1 the gap 1 - theta_0 =
(n-2)(n+4)/(n+1)^2 is the one computed in arXiv:2607.09412.

*Proof.* C, c depend on n, k. s := min{1, q-2} > 0; note (q-1)p = q and 1+s <= q-1 = q/p.
(1) *Equivariance.* T(af) = sgn(a)|a|^{q-1} T(f), and T(pi_Af) = |det A|^{q-1} pi_{A^{-T}} T(f): the transform of f_[k] o A^{-1} is |det A| (f_[k])^ o A^T, and the (q-1)-st power of a function of degree -k has
degree -(n-k). So dist(T(pi_Af)) = dist(T(f)), and T maps multiples of f_E to multiples of f_{E'}.
(2) *Expansion of T.* For real u, |T(1+u) - 1| <= C(|u| + |u|^{q-1}) and T(1+u) = 1 + (q-1)u + r(u), |r(u)| <= C|u|^{1+s}, where T(1+u) = |1+u|^{q-2}(1+u). With u = Lambda h and Lemma 1,
||T(1+h) - 1||_p <= C ||h||_p for ||h||_p <= 1 (use || |u|^{q-1} ||_p = ||u||_q^{q-1}), and ||r(Lambda h)||_p <= C ||Lambda h||_q^{1+s} <= C ||h||_p^{1+s} ((1+s)p <= q). Applying this twice,
T^2(1+h) = 1 + (q-1)^2 Lambda^2 h + r_2,  ||r_2||_p <= C ||h||_p^{1+s}.
(3) *The orbit stays near the ellipsoids.* By (1), (2) and Lemma 3 of part 2, dist(T(f)) <= C_2 dist(f) if dist(f) is small. Also R(1+h) >= (1 - ||Lambda h||_q)/(1 + ||h||_p) >= 1 - C||h||_p, so
log(1/R(f)) <= C_3 dist(f) for small dist(f). Let delta, c be the constants of Theorem C', and let delta_1 <= delta/C_2 be small (to be fixed below). If dist(f) <= delta_0 with C_3 delta_0 <= c delta_1^2 and
delta_0 <= delta_1, then dist(T^jf) <= delta_1 for all j: if this holds for j, then dist(T^{j+1}f) <= delta, and by Theorem C' and Proposition G c dist(T^{j+1}f)^2 <= log(1/R(T^{j+1}f)) <= log(1/R(f)) <= c delta_1^2.
(4) *Almost fixed points.* R_j = R(T^jf) increases to a limit in (0,1], so theta_j = R_j/R_{j+1} -> 1. Let g_j = T^jf/||T^jf||_p. In the proof of Proposition G, int g_j Lambda T(g_j) = theta_j ||Lambda T(g_j)||_q. So g_j and the unit
vector w_j = T^2(g_j)/||T^2(g_j)||_p, dual to Lambda T(g_j)/||Lambda T(g_j)||_q, satisfy ||(g_j + w_j)/2||_p >= (1+theta_j)/2 -> 1, and by uniform convexity of L^p ||g_j - w_j||_p -> 0.
(5) *Normal form.* By (3) and Lemma 3 of part 2, g_j = a_j pi_{A_j}(1+h_j), ||h_j||_p <= C delta_1, h_j orthogonal to H_0 + H_2. By (1), T^2(g_j) = c_j pi_{A_j} T^2(1+h_j) with c_j > 0 (A^{-T} twice is A). Since
||pi_A g||_p = |det A|^{1/p} ||g||_p, (4) gives numbers lambda_j > 0 with || (1+h_j) - lambda_j T^2(1+h_j) ||_p -> 0. By (2), 1 + h_j - lambda_j (1 + (q-1)^2 Lambda^2 h_j + r_{2,j}) -> 0 in L^p.
Integrating (int h_j = int Lambda^2 h_j = 0) we get lambda_j = 1 + O(||h_j||_p^{1+s}) + o(1). So, with M := (q-1)^2 Lambda^2,
(I - M) h_j = O(||h_j||_p^{1+s}) + o(1) in L^p(S).
(6) *Conclusion.* M is compact on L^p(S) (even functions): Lambda maps L^p into L^2 (Lemma 1), Lambda is compact on L^2 (|m_j| -> 0), and L^2 is in L^p. Let Y be the closed subspace of h with int hY = 0 for Y in
H_0 + H_2; Y is invariant under M, and the projection Q onto Y along H_0 + H_2 is bounded and commutes with M. If Mh = h with h in Y, then h is smooth, and it lies in the sum of the H_{2j} with (q-1)^2 m_j^2 = (m_j/m_1)^2 = 1,
that is, in H_2 (note (q-1)|m_1| = 1, and (q-1)^2 m_0^2 = (q-1)^2 > 1); so h = 0. By the Fredholm alternative I - M is invertible on Y. Apply Q to (5): ||h_j||_p <= C ||h_j||_p^{1+s} + o(1). If delta_1 is small,
C ||h_j||_p^s <= 1/2, so ||h_j||_p -> 0. Hence dist(T^jf) = dist(1+h_j) -> 0 and R(T^jf) = R(1+h_j) -> 1.
For star bodies: dist(f_K) <= d(K)^{1/p}, T(f_K) is a positive multiple of f_{I_kK} if I_kK exists, and d(K) <= C dist(f_K) for small dist (part 2, Section 3). []

*Corollary.* If the orbit T^j(f) of some f enters the delta_0-neighbourhood of Theorem H, then R(f) <= 1; so the conjecture holds for every star body K whose orbit comes close to an ellipsoid in volume.

## Errata after the audit (22 December 2026, 06:12 PT)

The text above is unchanged (md5 without this section: 870a209839660632e9e9d3ac586eab38). Corrections required by `audit_hostile_A3.md`.
1. Section 4 (Theorem H), step (2): the pointwise bound |r(u)| <= C|u|^{1+s} is false for large |u| if q > 3. Correct: |r(u)| <= C(|u|^{1+s} + |u|^{q-1}). The bound ||r(Lambda h)||_p <= C ||h||_p^{1+s} for ||h||_p <= 1 remains
   true, because (1+s)p <= q, (q-1)p = q and q-1 >= 1+s; nothing else changes.
2. Section 4, step (5): c_j has the sign of a_j. Used are only lambda_j > 0 and |a_j| |det A_j|^{1/p} = ||g_j||_p/||1+h_j||_p >= 1/(1+C delta_1).
3. Credit for Theorem E: M. Christ, arXiv:1506.00153, Theorem 2.6 (the L^q norm of the Fourier transform of indicator functions, q near an even integer m >= 4; the same scheme).
4. Credit for Proposition G: class reduction of Schneider and Lutwak for projection bodies (Ortega-Moreno and Schuster, Adv. Math. 392 (2021) 108017, Proposition 1.1).
5. Lemma 6, second inequality: for m >= 6 use the Brascamp-Lieb-Luttinger inequality.
6. Stronger form of Theorem E: V_k(K) <= exp(-c d(K)^2) V_k(B_K) for all star bodies and |k - n/m| <= eps, m >= 4 even (audit, Section 4.1; blind reconstruction, Section 6). For odd m >= 3 the same for all K whose transform is
   nonnegative (blind reconstruction, Section 6; for m > n, where this is no restriction, also audit, Section 4.2).
Theorem H is not covered by the blind reconstruction; it is audited once and is not on the sheet.
