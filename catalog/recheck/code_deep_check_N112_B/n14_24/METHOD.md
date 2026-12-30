Curated by Paata Ivanisvili

# Certificates in two positions for n = 14, 15, 16, ... (problem N112): statement, proof, verification

Notation of arXiv:2612.41854v1 ("the text"). m = n-1, <.> = mean over S^(n-1), K = -K a solution of h(u) R(rho^m)(u) = c, normalized by <rho^m> = 1.
x = 1/rho, f = rho^m, g = rho^(n+2), z = R f = c/h, d = z-1, t = Laplacian z, w = c x - z, Y = Pi_2 f, A = <rho^n>, C = c/A.
r <= min rho = min h, R >= max rho = max h. y = |grad x|^2, s = grad x . grad z, zeta = |grad z|^2.
r_l, t_l = -lambda_l r_l: multipliers of R and Laplacian R on degree l (even), lambda_l = l(l+n-2).

## 1. Positions (text, Lemma 2.1; re-derived)
Covariance position: Pi_2 g = 0, <g> = A s^2. Balanced position: Pi_2 f = 0. c_bal <= c_cov, c_bal >= 1.
So it is enough to find theta with
 (I) in the balanced position every solution with 1 <= c <= theta is the unit ball,
 (II) in the covariance position no solution has c >= theta.
[If K is a solution and c_bal <= theta, (I) gives an ellipsoid. Otherwise c_cov >= c_bal > theta, against (II).]

## 2. Pointwise relations of a solution (almost everywhere)
(2.1) w >= 0; c s >= z w; y <= r^-2 - x^2; s^2 <= y zeta; t <= S z, S = n-3+2(Rx)^2.                            [text, Lemma 3.1]
(2.2) z >= c/J(x), J(x) = min(R, r^2 x + ((R^2-r^2)(1-r^2x^2))^(1/2)).                                             [text (21.2, halfspace); project, A2 (3.3)]
(2.3) Let M_xi be the mean over the sphere {u: u.e = xi}. Then c/R <= M_xi z(e) <= c x(e)/xi, because h(u) >= xi rho(e).   [text 21.4]
(2.4) M_xi f(e) >= low(x) := (r/(r x xi + (1-r^2x^2)^(1/2)(1-xi^2)^(1/2)))^m if r x < xi, and r^m always.
      [K contains the convex hull of the ball r B and the points +-rho(e)e.]
(2.5) Directional moments. T_k(e) = K_k rho^(n+2k)(e), K_k = kernel (e.w)^(2k) with row integral one. T_k(e) = A s^(2k) Phi_2k(e) (polar integration).
      Upper bound T_k(e) <= a c + b z(e) for all parameters of a cell, see Section 6.

## 3. Mean relations
(3.1) <psi(x) t + psi'(x) s> = 0 for smooth psi; <d t + zeta> = 0; <Phi> of zero-mean functions X = f-1, d, t, Y, M_xi z - 1, M_xi f - 1 is 0.
(3.2) Convexity of x: <m x F - grad x . grad F> >= 0 for Lipschitz F >= 0. Used with F = b(x) w + y0(x), b, y0 >= 0 on [1/R,1/r]:
      <m x F - (b' w + c b + y0') y + b s> >= 0.
(3.3) Covariance position: <g Y> = 0 and <g Y^2> <= <g>(n+2)<Y^2>/2 (text, line 1690).
(3.4) If phi = (phi_0,...,phi_(k-1)) are powers of rho, phi_0 = f, phi_1 = g, and G_l the Gram matrix of their parts of degree l, then for all zonal
      multipliers mu, mu': <phi_i M phi_j> = mu(0) <phi_i><phi_j> + sum_(l>=2) mu(l) (G_l)_ij, <M phi_i M' phi_j> = mu(0)mu'(0)<phi_i><phi_j> + sum mu(l)mu'(l)(G_l)_ij,
      <grad phi_i . grad phi_j> = sum lambda_l (G_l)_ij. In degree 2 the row of g (covariance position), of f (balanced position) is zero.

## 4. Certificates
Vector of pointwise variables v = (d, t, Y [covariance only], M_xi z - 1, M_xi' f - 1 (several xi'), T_k - cen (several k)); g_i = phi_i - cen_i, cen_0 = 1.
Every variable is a zonal image of f (multipliers r_l, t_l, delta_(l2), r_l P_l(xi), P_l(xi')) or, for T_k, of rho^(n+2k) (multiplier lambda_(k,l), 1 for l = 0).
Data for both ends c_0, c_1 of the interval of c (index i): the numbers lin^i, m3^i, m5^i, k0^i, gY^i. Common data: symmetric T0, T1 (k x k), QQ (p x p), SG (k x p),
om, kg >= 0, N > 0, psi, b, y0 (sums of powers of x), and nonnegative multipliers eta, lam, gam, mu, beta, u_j, l_j, fl_j, tau_(kj), functions of x.
  Q_i = g'T0g + v'QQv + 2g'SG v + lin_0^i X + sum lin_j^i v_j - sum_T lin_T^i g_D - om g Y^2 + 2 gY^i g_1 Y + kg dg^2 - m3^i rho^n - m5^i g + k0^i,  dg >= |<g>-cen_1|,
  Psi_i = Q_i + y phi'(x)'T1 phi'(x) + psi t + psi' s - N(d t + zeta) + m x F_i - (b'w_i + c_i b + y0')y + b s,  w_i = c_i x - z, F_i = b w_i + y0.
(S) For every even l >= 2 the k x k matrix M_l of the spectral part of Psi is positive definite (l = 2: after removal of the row and column of g resp. f, and with
    -om hg (n+2)/2 added to the entry ff, hg >= <g>). The matrix M_0' on the means of g_1,...,g_(k-1) (T0, kg on g, and the T_k-terms with multiplier 1) is >= 0. T1 > 0.
(M) k0^i >= m3^i A + m5^i <g> for all (A,<g>) that are possible with c = c_i, and (m3^1-m3^0)A + (m5^1-m5^0)<g> >= 0 for all possible (A,<g>).
(P) For i = 0,1 and all x in [1/R,1/r]: the quadratic polynomial in v
    B_i = [Psi_i without y,s,zeta] - eta z w_i + H_x (r^-2-x^2) + lam w_i + gam (z-c_0/J) w_i + mu (z-c_i/J) + beta (S z-t)
          + sum u_j (c_i x/xi_j - M z) + l_j (M z - c_i/R) + sum fl_j (M f - low_j) + sum tau_(kj)(a_j c_i + b_j z - T_k)
    is < 0 for all real v. Here H_x(x) = max(0, H^(1),...,H^(4)),
    H^(.) = phi''T1phi' - (b'w + c b + y0') + (psi'+b+c eta)^2/(4N) at the four points c in {c_0,c_1}, z in {c_0/J(x), c x}.
(L) every line (a_j,b_j) of the moment bounds satisfies T_k <= a_j c + b_j z for all parameters of the cell.

**Proposition 1.** If (S),(M),(P),(L) hold for a cell, there is no solution with parameters in this cell.
*Proof.* Let c = (1-theta)c_0 + theta c_1 and Psi = (1-theta)Psi_0 + theta Psi_1.
<Psi> >= 0: the terms of (3.1) have mean zero, (3.2) is >= 0 (F is affine in c, so (1-theta)F_0+theta F_1 = b w + y0 >= 0), (3.3), (3.4) and (S) give >= 0 for the quadratic
part (the means of g_i enter only through M_0' and kg dg^2), and for (A,<g>) = c(a,b) the moment part is
(1-theta)(k0^0-m3^0 A-m5^0<g>)+theta(k0^1-m3^1 A-m5^1<g>) >= theta(1-theta)(c_1-c_0)((m3^1-m3^0)a+(m5^1-m5^0)b) >= 0 by (M).
Psi < 0 almost everywhere: for fixed x the 2 x 2 form H_x y + (b'w+cb+y0')y - y phi''T1phi' - (psi'+b+c eta)s + N zeta is affine in (c,z); at the four corners of the
quadrilateral {c_0<=c<=c_1, c_0/J<=z<=c x} it is >= 0 on {y,zeta>=0, s^2<=y zeta} by the choice of H_x, hence also at the actual (c,z). So the part of Psi with y, s, zeta is
at most H_x y - c eta s <= H_x(r^-2-x^2) - eta z w. All multiplier terms of B_i are affine in c, so (1-theta)B_0+theta B_1 is Psi without (y,s,zeta) plus
-eta z w + H_x(r^-2-x^2) plus nonnegative terms (Section 2). Hence Psi <= (1-theta)B_0+theta B_1 < 0. Contradiction. QED
[The multipliers may jump at a grid point x_j: on {x = x_j} grad x = 0 almost everywhere, and either one-sided value may be used.]

**Proposition 2 (near the ball, balanced position).** Let c_0 = 1, all cen_i = 1, y0 = 0, A in [1, al2 c]. On the two grid segments next to x = 1 only the multipliers
eta = eta_1+es(x-1), lam = lam_1+ls(x-1) are used, H^(.) <= 0 there, and at c = 1
  lin_d = m b(1)-eta_1+lam_1, m lin_0 = lin_d + n m3^0, all other lin^0 = 0, psi(1) = 0, k0^0 = m3^0 <= 0.
If (S), (M) [k0^1 >= m3^1 A for 1 <= A <= al2 c_1] and (P) hold with "<" at c_1, and at c = 1 for x != 1, then the only solution in the cell is the unit ball.
*Proof.* c = 1 gives A = 1 (1 <= A <= c^n) and rho = 1. Let c > 1. The conditions make the entry (1,1) of the matrix of B_0 vanish of second order and the entries (1,j) of first
order at x = 1; so B_0 <= 0 everywhere. B_1 < 0 and theta > 0 give Psi < 0, a contradiction as before. QED
(The program divides the first row and column by x-1 exactly: x^-a-1 = -(x-1) sum_(j=1)^a x^-j, x^-a-1+a(x-1) = (x-1)^2 sum_(i=1)^a (a+1-i)x^-i.)

## 5. Cells and a priori bounds
Radius factors L0(C), H0(C) (text, Section 5; re-derived), both increasing in C; s L0(C) <= h <= s H0(C) in the covariance position.
*Covariance position:* 1 <= A <= s, so C <= c <= C s; a solution that is not a ball has r0 := s L0(C) < 1.
 Box cells (n = 14, 15, 16): C in [C1,C2], s in [u,v], all c in [max(theta,C1), C2 v]. r = u L0(C1), R = v H0(C2). (A,<g>)/c = (1/C, s^2/C) runs over a trapezoid with vertices at the corners.
 Slanted cells (n >= 17): C in [C1,C2], r0 in [r1,r2]. r = r1, R = sup r2 H0/L0, c <= sup C r2/L0(C).
 With I_j(q) = int_0^1 t^j (1-(1-q)t)^(n-1) dt (polynomials in q with positive coefficients) and I_0(q) = a0/C: A/c = I_0(q)/a0, <g>/c = r0^2 (n+2) I_2(q)/a0.
*Balanced position:* Jensen for n(u.e)^2 dsigma gives s_e^2 >= 1/A, so r >= L0(1/al2)/(al2 c_1)^(1/2) if A <= al2 c. R <= c/b0, b0 = rigorous lower bound for c/max rho (text 20.3, own LP certificate).
 Cells: c in [c_0,c_1], A/c in [al1,al2]; the whole range is 1/c <= A/c <= 1/b0.

## 6. The bound (L)
For a direction e let phi be the marginal density of |Z.e|/h(e) divided by its value at 0. phi^(1/m) is concave, nonincreasing on [0,1], phi(0) = 1, int phi = a0/C, int v^2 phi / int phi = s^2/((n+2)h^2).
Among all such functions with given int phi and int v^2 phi the higher moments int v^(2k) phi are largest for the profile phi* = 1 on [0,al], phi*^(1/m) affine from 1 to e on [al,1]
[phi*^(1/m)-phi^(1/m) is >= 0 on [0,al] and convex on [al,1]; two equal moments force the signs +,-,+; subtract the secant in v^2].
With e = q tau, al = (I_0(q)-I_0(e))/(1-I_0(e)), J_j = moments of phi*: h^2 = r0^2 I_2(q)/J_2, T_k/c = (gamma_k/a0) h^(2k) J_2k, gamma_k = (n/2+1)_k/(1/2)_k.
So T_k <= a c + b z follows from (gamma_k/a0) h^(2k) J_2k <= a + b/h on {q in [q1,q2], 0 <= tau <= 1}, for r0 = r1 and r0 = r2 (for fixed (q,tau) the difference is convex or monotone in r0).
Box cells: the same with h^2 = s^2 J_0/((n+2)J_2), s = u, v.

## 7. Verification
All numbers of the certificates are binary64 numbers, printed exactly (17 digits). How they were found (semidefinite programmes, floating point) is irrelevant for the proof.
- (P): vp3.cpp, interval arithmetic with directed rounding (upward mode, intervals stored as (-lower, upper)); adaptive subdivision of [1/R,1/r]; for every box a fixed vector y ~ A^-1 e gives
  the lower bound q - |L^-1(e-Ay)|^2/delta for the Schur complement, q = M00-2y.e+y'Ay bounded by the mean value theorem, L^-1 A L^-T diagonally dominant with constant delta.
  The four functions H^(j) and 0 are tested separately (B_i is increasing in H_x).
- (L): vl3.cpp, same arithmetic, subdivision in two variables.
- (S),(M): vs3.py, ball arithmetic with 256 bits. Degrees l <= L one by one; all l > L at once by |r_l|, |t_l| decreasing (n >= 7), |P_l(xi)| <= E(xi^2+(1-xi^2)U^2)^(l/2), T1 > 0.
  (M) with exact rationals (box cells) or by subdivision in q (slanted cells).
- cover3.py: ball arithmetic; every certificate is used only if its r, R, x-interval, c-interval fit to the cell (rigorous L0, H0); recursive check that the cells cover the region; axial bound b0.
- Independent floating-point test (not part of the proof): check_direct.py computes Psi from its definition; <Psi> >= 0 for bodies of revolution, Psi < 0 at random admissible points.
