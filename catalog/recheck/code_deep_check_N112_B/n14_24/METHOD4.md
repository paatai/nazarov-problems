Curated by Paata Ivanisvili

# METHOD4: covariance certificates of format 4 (used for n >= 19)

Addition to METHOD.md; its notation and its Sections 1-3, 5, 6 are used unchanged. m = n-1, <.> = mean over S^(n-1), <f> = 1, f = rho^m, g = rho^(n+2), x = 1/rho,
z = Rf = c/h, d = z-1, t = Laplacian z, w = c x - z, Y = Pi_2 f, A = <rho^n>, <g> = A s^2, C = c/A, D_k = rho^(n+2k), y = |grad x|^2, sig = grad x . grad z, zeta = |grad z|^2.
The balanced position is treated by the old certificates (format 3, METHOD.md, Propositions 1 and 2), only on the smaller range (N6b).

## 0. Inputs that are used and NOT proved here
(V) Var<QX,X> <= 8|Q|^2 (Hilbert-Schmidt) for every isotropic log-concave X and symmetric Q: text (letwin), line 1407, quoted there from Letwin. Used only in (N3), i.e. only if p_YY or p_11 is not 0 in the certificate.
(E) Entropy bound: in the covariance position n log s - log A <= E_n := (n/2)log(pi(n+2)) - log Gamma(1+n/2) - 1.2296 n: text (snbox), line 2014. Used only in (N6), for the parameter region.
NOT used in any certificate of this directory: (trsign), B >= 1-.35e, the bounds C < 1.39 / 1.35 / 1.32, the double Funk bound of G, (gradbase), the fourth cumulant bound, the parallel-body inequality.
[The search program has switches for some of them; the certificate format has no field for them, so they cannot enter.]

## 1. New relations, with proofs
(N1) t z <= m z^2 + 2 zeta almost everywhere.
  h = c/z is a support function, so the distribution D^2 h + h Id on the sphere is a nonnegative matrix measure; its trace is Delta h + m h >= 0. For n >= 4 z is in H^2 (f is Lipschitz, the multipliers of R
  are O(l^(-(n-2)/2))) and z > 0, so h is in H^2 and Delta h = -c t/z^2 + 2c zeta/z^3 almost everywhere. Multiply Delta h + m h >= 0 by z^3/c > 0.
(N2) zeta <= z^2 (R^2 x^2 - 1) almost everywhere.
  h(u)u + grad h(u) is a point of K, so h^2 + |grad h|^2 <= R^2. grad h = -(h/z) grad z gives zeta = z^2 |grad h|^2/h^2 <= z^2(R^2/h^2 - 1), and h >= rho = 1/x.
(N3) Covariance position, p = (p_YY, p_Y1; p_Y1, p_11) positive semidefinite:
     <rho^(n+4)(p_YY Y^2 + 2 p_Y1 Y + p_11)> <= (n+1)/(n+3) A s^4 [ 4 p_YY <Y^2> + (n+8)/(n+2) p_11 ].
  Let X have the density proportional to exp(-|x|_K) (log-concave). X = R_1 rho(v) v with v distributed by rho^n dsigma/A and R_1 ~ Gamma(n,1) independent. E R_1^2 = n(n+1), <rho^(n+2) v v'> = (A s^2/n) Id
  (as Pi_2 g = 0), so Cov X = (n+1)s^2 Id. For symmetric Q, by E R_1^4 = n(n+1)(n+2)(n+3) and (V) for X/(s sqrt(n+1)): 
     <rho^(n+4)(v'Qv)^2> n(n+1)(n+2)(n+3)/(A s^4 (n+1)^2) <= 8|Q|^2 + (tr Q)^2.
  Write Y(v) = v'B_0 v, tr B_0 = 0; then <Y^2> = 2|B_0|^2/(n(n+2)). For Q = a B_0 + b Id: v'Qv = aY+b, 8|Q|^2+(tr Q)^2 = 4 n(n+2) a^2 <Y^2> + n(n+8) b^2. This is the claim for p = (a,b)(a,b)'; every p is a sum of two such.
(N4) Covariance position. For every e: 1 + 2Y(e)/(n+2) = n<f (v.e)^2> =: q(e), and with p0 = (n-1)/(n+2)
     q(e) <= (A s^2)^p0 <= ga + be A s^2,  be = p0 tj^(p0-1), ga = tj^p0 - be tj (any tj > 0);      q(e) >= de + al A s^2,  al = (g2^p0-g1^p0)/(g2-g1), de = g1^p0 - al g1, g1 = r^(n+2), g2 = R^(n+2).
  n(v.e)^2 dsigma is a probability measure, f = g^p0, and its mean of g is A s^2 (as Pi_2 g = 0). First line: Jensen and the tangent of the concave power; second: the chord of the power on [g1,g2].
  With A s^2 = c b, b in [b1,b2] on the cell: yb2 + yb3 c <= Y(e) <= yb0 + yb1 c for yb0 >= (n+2)/2 (ga-1), yb1 >= (n+2)/2 be b2, yb2 <= (n+2)/2 (de-1), yb3 <= (n+2)/2 al b1.
(N5) Directional moments with a radial weight. T_k = K_k D_k >= 0, K_k the operator with kernel (e.v)^(2k)/<(e.v)^(2k)>; its multiplier on degree l (even) is
     lam_(k,l) = prod_(i<l/2) (2k-2i)/(n+2k+2i)  (0 for l > 2k, 1 for l = 0).
  Let W_k = w_(k,0) + sum_(q=0..k'-1) w_(k,q+1) g_q (g_q = phi_q - cen_q, phi_q the powers of rho of the certificate, k' their number).
  (a) If tau_(kj) >= 0 and sum_j tau_(kj) >= W_k, then W_k T_k <= sum_j tau_(kj)(a_(kj) c + b_(kj) z), by (L) [T_k <= a_(kj) c + b_(kj) z] and T_k >= 0.
  (b) <W_k T_k> = <W_k><D_k> + sum_(l>=2) lam_(k,l) <Pi_l W_k . Pi_l D_k> and
      <W_k><D_k> = w_(k,0)<D_k> + cen_k sum_(q>=1) w_(k,q+1)<g_q> + sum_(q>=1) w_(k,q+1) <g_q><D_k - cen_k>        [<g_0> = <f-1> = 0].
  So  Theta_k := W_k T_k - w_(k,0) D_k - cen_k sum_(q>=1) w_(k,q+1) g_q  has the mean  sum_(q>=1) w_(k,q+1)<g_q><g_(D_k)> + sum_(l>=2) lam_(k,l) sum_q w_(k,q+1)(G_l)_(q,D_k).
  T_k is therefore no longer a variable of the quadratic form (in format 3 it was).
(N6) Parameter region.
  (a) Covariance position: 1 <= A <= s (Hoelder with the probability density f), c = C A, c >= 1. By (E) and A <= s: s^(n-1) <= exp(E_n), i.e. s <= S_n := exp(E_n/(n-1)); and A >= s^n exp(-E_n).
      r0 = s L0(C) <= min rho <= 1. So a solution with c >= theta has (C,r0) in {1 <= s = r0/L0(C) <= S_n, r0 <= 1} and max(theta, C max(1, s^n e^(-E_n))) <= c <= C s.
  (b) Balanced position: C = c/A = h(u) vol(K cap u^perp) kappa_n/(kappa_(n-1) vol K) is invariant under linear maps. In the covariance position 1/C = A/c <= A <= S_n [c >= 1: A <= c^n by the Blaschke-Santalo inequality
      <rho^n><h^(-n)> <= 1 and h = c/z, <z^n> >= 1; A >= 1]. So 1/c <= A/c <= S_n also in the balanced position (in METHOD.md: up to 1/b0).

### Which of these relations are in the text, and which go beyond it
| relation | in the text (main.tex) | what is new here |
|---|---|---|
| (N1) | line 2099, first inequality (weak curvature inequality for 1/z = h/c) | nothing; it is used with a multiplier depending on x |
| (N2) | line 2101 | nothing; used with a multiplier |
| (N3) | (momentlaw), line 2184, factor (n+1)/(n+3) | nothing; needs (V) |
| (N4) | line 2097, with the lower bound g_-/R^3 | the lower bound by the chord of the power (sharper, elementary) |
| (N5) | T_k = K_k D_k and its bound by the marginal: lines 1854-1870, 2077-2086, there for weights W with W/f >= 0 | weights W_k of arbitrary sign: W_k T_k <= sum tau_kj (a_kj c + b_kj z) with sum_j tau_kj >= W_k, and the splitting (N5b) of the mean |
| (N6a) | (snbox), line 2014; c >= C u^n/S^(n-1) in the display after it | nothing |
| (N6b) | - | the range of A/c in the balanced position is cut at S_n, because c/A is affine invariant |
The pointwise variables M_xi f, M_xi z, the gradient matrix T1 and the tests F = b w + y0 are those of METHOD.md (new with respect to Sections 20-21 of the text except M_xi z, which is in Section 21.4).

## 2. The certificate
Pointwise variables v = (d, t, Y, M_xi z - 1, M_xi' f - 1). Data as in METHOD.md without lin_T; in addition p = (p_YY,p_Y1,p_11), the vectors w_k, the numbers yb, tj, hs, and the nonnegative multipliers b4, zc, yu, yl, tau_(kj).
hs >= s^2 and hg >= <g> on the cell. kap := (n+1)(n+8)/((n+3)(n+2)) hs.
(S) For every even l >= 2 the matrix  M_l = T0 + lambda_l T1 + [SG mu_l in row and column f] + [mu_l'QQ mu_l in the entry ff] + sum_k lam_(k,l) sym(w_k', e_(D_k))  is positive definite, mu_l = (r_l, t_l, delta_(l2), r_l P_l(xi), P_l(xi')),
    w_k' = (w_(k,1..k')), sym(a,b) = (ab'+ba')/2; for l = 2 without the row and column of g and with -[om hg (n+2)/2 + 4 (n+1)/(n+3) hs hg p_YY] added to the entry ff.
    M_0' = T0 + kg e_g e_g' + sum_k sym(w_k', e_(D_k)), restricted to the indices 1..k'-1 (without f), is positive definite; T1 > 0; p >= 0.
(M) as in METHOD.md (slanted cells).      (L) as in METHOD.md for every line (a_(kj), b_(kj)).
(P) For i = 0,1 and all x in [1/R,1/r]: b, y0 >= 0, sum_j tau_(kj) >= W_k, N_e := N + zc - 2 b4/m > 0, and
    B_i = g'T0g + v'QQv + 2g'SGv + lin_0^i (f-1) + sum lin_j^i v_j - om g Y^2 + 2gY^i g_1 Y + kg dg^2 - m3^i rho^n - m5^i g + k0^i + psi t - N d t + m x (b w_i + y0) + H_x (r^-2 - x^2)
          - eta z w_i + lam w_i + gam (z-c_0/J) w_i + mu (z-c_i/J) + beta (S z - t) + sum u_j (c_i x/xi_j - M z) + l_j (M z - c_i/R) + sum fl_j (M f - low_j)
          + (b4/m)(m z^2 - t z) + zc z^2 (R^2x^2-1) + yu (yb0+yb1 c_i-Y) + yl (Y-yb2-yb3 c_i) + p_11 (kap g - rho^(n+4)) - 2 p_Y1 rho^(n+4) Y - p_YY rho^(n+4) Y^2
          + sum_k [ sum_j tau_(kj)(a_(kj) c_i + b_(kj) z) - w_(k,0) D_k - cen_k sum_(q>=1) w_(k,q+1) g_q ]
    is < 0 for all real v. H_x = max(0,H^(1..4)), H^(.) = phi''T1phi' - (b'w + c b + y0') + (psi'+b+c eta)^2/(4 N_e) at c in {c_0,c_1}, z in {c_0/J(x), c x}.

**Proposition 1'.** If (S),(M),(P),(L) hold for a cell, there is no solution in the covariance position with parameters in this cell (given (V); the region of the cells uses (E)).
*Proof.* As Proposition 1, with Psi_i of METHOD.md without the T_k-variables, and with the additional terms
  Theta_k (N5),  p_11 (kap g - rho^(n+4)) - 2p_Y1 rho^(n+4)Y - p_YY rho^(n+4)Y^2.
Mean: by (N5b) Theta_k contributes to M_0' and M_l as stated; by (N3), A s^4 <= hs <g> <= hs hg, the second term has mean >= -4(n+1)/(n+3) hs hg p_YY <Y^2>, <Y^2> = |Pi_2 f|^2, which is the correction of M_2. So <Psi> >= 0.
Pointwise: the terms with y, sig, zeta of Psi plus the terms zc(-zeta) and (b4/m)(2 zeta) of the two nonnegative quantities zc(z^2(R^2x^2-1)-zeta), (b4/m)(m z^2-t z+2 zeta) form
  -[(b'w+cb+y0') - phi''T1phi'] y + (psi'+b) sig - N_e zeta.  N_e does not depend on (c,z), so the corner argument of METHOD.md gives <= H_x (r^-2-x^2) - eta z w.
All other added terms are multiplier times a quantity that is >= 0 for a solution ((N1),(N2),(N4),(N5a), Section 2 of METHOD.md) and are affine in c for fixed (x,v). Hence Psi <= (1-theta)B_0+theta B_1 < 0 a.e., contradiction. QED

Weights: the multipliers are stored by nodal values, interpolated linearly in x, and multiplied by 1+f+q0 f^2 (lam, gam, mu, zc, tau), 1+rho^[(n-1)/2]+q1 f (eta), 1+f (u, l, fl, yu, yl), (1+f)/S (beta), 1+f (b4). Positive weights do not matter for the proof.

## 3. Programs (directory v4)
fmt4.h (reader, structure: symmetry, signs, p >= 0), vp4.cpp (P), vl4.cpp (L), vs4.py ((S) for all degrees with tail, (M), hg >= <g> >= lg, (N4) constants), cover4.py (axial bound, balanced cover up to S_n, covariance cover of the region (N6a);
 a certificate is used only if its r, R, x-interval, hs and c-interval contain what the cell needs). Arithmetic as in METHOD.md, Section 7.
check_direct4.py: independent floating-point test of the formulas from the definitions (evidence only).
Search (floating point, irrelevant for the proof): ../sdp12.py, prod5.py, prodb.py, cert4.py.
