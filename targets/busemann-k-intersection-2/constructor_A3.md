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

