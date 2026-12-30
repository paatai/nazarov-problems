Curated by Paata Ivanisvili

# The fifth Busemann-Petty problem in the dimensions n = 14, 15, ..., 40: a computer-assisted proof in ONE position

**Older text (29 December 2026).** A new reader should read `../n014_n064/PROOF_n14_n64.pdf`, which contains everything below and the additions for n >= 41. This text is kept because `../n065_n076/PROOF_strip.md` and comments in the programs refer to its sections.

THEOREM. Let 14 <= n <= 40 and let K be a convex body in R^n with 0 in its interior such that h_K(u) vol_{n-1}(K ∩ u^⊥) does not depend on the unit vector u. Then K is an ellipsoid with centre 0.

The proof has two parts. Sections 1-9 reduce the theorem, in every single dimension n, to a finite list of inequalities between rational numbers: a cover of a compact set of parameters by boxes, with one certificate for each box. The finite part consists of
9,412 boxes (5,538 with a certificate of exclusion, 27 around the ball, 3,847 that contain no solution other than balls by the range conditions of 7.2) and 900 auxiliary certificates for the 27 dimensions n = 14, ..., 40; it was verified in exact arithmetic (Section 10, Section 13).
The arguments of Sections 1-9 hold in more dimensions than these; the theorem is claimed only for n = 14, ..., 40.

Sections 1-6: the inequalities that every solution satisfies, with proofs. Section 7: the test on a parameter box (what a certificate proves and how it is verified). Section 8: variants. Section 9: the local criterion around the ball.
Section 10: the cover and the exact meaning of the output "THEOREM n=..: OK". Section 11: theorems used from outside. Section 12: correspondence with the code. Section 13: which inequalities are used in which dimension; status.
Terms with a multiplier name in brackets, like [multiplier "tr"], are optional: they occur only in the certificates that contain this name (Section 13).
Sources: the scheme (covariance position alone, parameters C, s, iota) and all certificates are the project's own. The comparison families (2.4), (5.3), the transport inequality (5.5), the parallel body inequality (5.6), the a-priori bounds (5.8),
the fourth cumulant bound (5.9), (6.5), the exclusion of large C (Lemma 10.2), the local criterion (Section 9) and the entropy bound (6.2) come from arXiv:2612.41854 ("the paper"; l. = line of its source file); they are proved again here.
The extended test (7.7) and Proposition 6.6 (the H^{-1} inequality of Barthe and Klartag, applied with the Stein kernel of the paper) are the project's own.

----------------------------------------------------------------------------------------------------------------------------------------------------------------------
## 0. Conventions
m = n-1. sigma = uniform probability on S^{n-1}; <F> = ∫ F dsigma; |F|^2 = <F^2>. kappa_j = volume of the unit ball of R^j. grad, Lap = gradient and Laplacian on the sphere.
F = Funk transform: (Ff)(u) = mean of f over the unit sphere of u^⊥ (probability measure). M_xi (0 <= xi < 1): (M_xi w)(u) = mean of w over the latitude {u' : u'.u = xi}; F = M_0.
Pi_j = projection on the spherical harmonics of degree j, F_j = Pi_j F. For even functions only even j occur. h, rho = support and radial function of K.
(x)_+ = max(x,0). For a symmetric matrix "A >= 0" means positive semidefinite, tr A^2 = |A|^2_HS.

## 1. Reduction, position, notation
vol_m(K∩u^⊥) is an even function of u, so h_K is even and K = -K. Since vol_m(K∩u^⊥) = kappa_m F(rho^m)(u), the hypothesis is: h F(rho^m) = const.
For T in GL(n), v = T'u/|T'u|:  h_{TK}(u) = |T'u| h_K(v),  vol_m(TK∩u^⊥) = |det T| vol_m(K∩v^⊥)/|T'u|. So the hypothesis is invariant under linear maps, the constant is multiplied by |det T|. We may assume
   (N1)  C_K := (n+2) Cov(Unif K) = s^2 Id  for some s > 0,            (N2)  h F(rho^m) = 1.
K is then a ball iff the original body is an ellipsoid. We have to show: rho is constant.
Notation for the rest:
   x = 1/rho (support function of the polar body K°),   y = 1/h = Ff (radial function of K°),   f = rho^m,   q = rho^n,   g = rho^{n+2},   t = Lap y,   Y = Pi_2 f,
   iota = <f> = <y>  (F preserves the mean),   C = 1/<q>,   nu = the probability measure C rho^n dsigma.
All these functions are even. By polar coordinates |K| = kappa_n <q> = kappa_n/C, the direction of a uniform point of K has the law nu, and C_K = n <g uu'>/<q>. So (N1) says
   (1.1)   Pi_2 g = 0,     <g> = s^2/C,     E_nu rho^2 = s^2.

## 2. The range of the parameters (C, s, iota)
(2.1) 1/(Cs) <= iota.      Under the probability f dsigma/iota the first and third moments of rho are <q>/iota = 1/(C iota) and <g>/iota = s^2/(C iota); Jensen: (1/(C iota))^3 <= s^2/(C iota).
(2.2) iota <= C^{-m/n}.    Jensen: 1/C = <f^{n/m}> >= iota^{n/m}.
(2.3) iota <= C^{1/n}.     Blaschke-Santalo: |K||K°| <= kappa_n^2, |K°| = kappa_n <y^n>, so <y^n> <= C, and iota^n <= <y^n>.          In particular iota <= 1.
(2.4) Marginals. Let Z be uniform in K, e a unit vector, a_0 := kappa_n/(2 kappa_m), Y_0 := a_0/C. The density of Z.e at 0 is vol_m(K∩e^⊥)/|K| = kappa_m y(e) C/kappa_n = 1/(2 Y_0 h(e)).
   Let phi(v), 0 <= v <= 1, be the density of Z.e at v h(e) divided by its value at 0. By Brunn-Minkowski and symmetry phi^{1/m} is concave and nonincreasing, phi(0) = 1. The total mass and (N1) give
        ∫_0^1 phi = Y_0,      ∫_0^1 v^2 phi = Y_0 s^2/((n+2) h(e)^2).        In particular 1/n <= Y_0 <= 1 (compare phi^{1/m} with 1-v and with 1).
   (a) Let k in [0,1] be such that ∫_0^1 (1-kv)^m dv = Y_0. phi^{1/m}-(1-kv) is concave and 0 at v = 0, so phi-(1-kv)^m has the signs +,-; the masses are equal, hence
        ∫v^2 phi <= I_2 := ∫v^2(1-kv)^m,    i.e.  h(e) >= s L_0(C),   L_0(C)^2 := Y_0/((n+2)I_2).
   (b) Let b = (nY_0-1)/m; p(v) = min(1,(1-v)/(1-b))^m has the integral b+(1-b)/n = Y_0. phi-p is <= 0 on [0,b]; on [b,1] phi^{1/m}-p^{1/m} is concave, <= 0 at b, >= 0 at 1: signs -,+; hence
        ∫v^2 phi >= J_2 := ∫v^2 p = b^3/3+(1-b)(b^2/n+2b(1-b)/(n(n+1))+2(1-b)^2/(n(n+1)(n+2))),   i.e.  h(e) <= s H_0(C),   H_0(C)^2 := Y_0/((n+2)J_2).
   In both families the quotient (profile of larger mass)/(profile of smaller mass) is nondecreasing in v, so the normalized second moments I_2/Y_0, J_2/Y_0 increase with Y_0 = a_0/C. Hence L_0 and H_0 are
   nondecreasing functions of C. As min h = min rho and max h = max rho:
        s L_0(C) <= rho, h <= s H_0(C).
   (C < a_0 is impossible because Y_0 <= 1; for the end point L <= a_0 of a box we put L_0(L) := (3/(n+2))^{1/2}, the value at Y_0 = 1. a_0/C <= 1/n is impossible: all marginals would be cones, so h would be constant by the formula for the second
   moment and K a ball, but a ball has no conical marginals.)
(2.5) If rho is not constant, then min rho^m < iota < max rho^m and max rho > s (since E_nu rho^2 = s^2).
(2.6) [n >= 18] Entropy: s C^{1/n} <= S_n^{(n-1)/n},  (n-1) log S_n := (n/2) log(pi(n+2)) - log Gamma(1+n/2) - 1.2296 n.   Proof in 6.2.

## 3. Differential inequalities
K and K° contain a ball around 0, so x, h, y, f are Lipschitz. F multiplies the harmonics of degree j by r_j (Section 4) and sup_j lambda_j r_j^2 < oo for n >= 4 (lambda_j = j(j+n-2)), so y = Ff is in H^2 and t is
in L^2. Let r <= min rho = min h and R >= max rho = max h. In a box we take r = u L_0(L), R = v H_0(H) (Section 7.1).
(3.1) x >= y and grad x . grad y >= y(x-y) a.e.       [x >= y is h >= rho. If x and h are differentiable at u, P = xu+grad x is a point of K° and H = hu+grad h a point of K (support points), so
      1 >= P.H = xh+grad x.grad h; insert h = 1/y, grad h = -grad y/y^2.]
(3.2) |grad x|^2 <= r^{-2}-x^2.                        [|P| <= 1/r.]       In the same way |grad h|^2 <= R^2-h^2, i.e. |grad y|^2 <= R^2y^4-y^2.
(3.3) Lap x + m x is a nonnegative measure (x is the restriction of a convex 1-homogeneous function), so  <m x p> - <grad p.grad x> >= 0 for Lipschitz p >= 0.
(3.4) t <= (n-3+2R^2x^2) y a.e.                        [h = 1/y is in H^2, Lap h+mh >= 0 and Lap h = -t/y^2+2|grad y|^2/y^3 give t <= my+2|grad y|^2/y <= (m-2+2R^2y^2)y, and y <= x.]
(3.5) THE DIFFERENTIAL PART WITH A WEIGHT N(x). Let kn_0 < kn_1 < ... < kn_N, kn_0 <= 1/R, kn_N >= 1/r, be a grid. Let psi, y_1, N be continuous and affine in x on every segment [kn_i, kn_{i+1}],
   y_1, N >= 0; let eta_i, H_i >= 0 be constants on the segments, b >= 0 and i0 constants; d := y-i0. Suppose that on every segment, with A_i := b+y_1'+H_i, c_i := eta_i+b-psi',
        (G)    A_i >= 0   and   4 A_i N(x) >= (c_i - N' d)^2      for all x in the segment and all d with 1/R <= i0+d <= x.
   Then the function
        B := eta y(x-y) + psi(x) t + N(x) d t - H (r^{-2}-x^2) - m x (y_1(x)+b(x-y))       satisfies   <B> <= 0.
   Proof. Write a = grad x, p = grad y. (3.1): <eta y(x-y)> <= <eta a.p>. Integration by parts: <psi t> = -<psi' a.p>,  <N d t> = -<N' d a.p + N|p|^2>. (3.2): -<H(r^{-2}-x^2)> <= -<H|a|^2>.
   (3.3) with the test function y_1(x)+b(x-y) >= 0:  -<m x(y_1+b(x-y))> <= -<(y_1'+b)|a|^2> + b<a.p>.  Sum:
        <B> <= -< A|a|^2 - (c - N'd) a.p + N|p|^2 >  <=  -< A|a|^2 - |c-N'd||a||p| + N|p|^2 >  <= 0     by (G).
   On a level set {x = kn_i} we have a = 0 a.e., hence y(x-y) <= a.p = 0 there; so it does not matter which one-sided values of eta, H, psi', N', y_1' are used there.  QED
   THE 4-VERTEX TEST. (x,d) -> 4A_iN(x)-(c_i-N'd)^2 is the sum of an affine function and minus the square of an affine function, hence concave in (x,d). The set {kn_i <= x <= kn_{i+1}, 1/R <= i0+d <= x} is contained in the
   convex hull of the four points (x,d), x in {kn_i, kn_{i+1}}, d in {1/R-i0, x-i0}. So (G) holds iff A_i >= 0 and the inequality holds at these four points. (Older certificates: N = const = M; then this is one inequality.)
(3.6) <f t>, <g t>, <D t> >= 0 for D = rho^{n+4}/v^2:   <rho^a Lap y> = a <x^{-a-1} grad x.grad y> >= 0 for a > 0 by (3.1).
(3.7) S := la (x-y) + ga (y-1/R)(x-y) + be ((n-3+2R^2x^2) y - t) >= 0 a.e. for nonnegative functions la, ga, be of x.

## 4. Harmonic analysis
P_j = zonal polynomial of degree j in dimension n with P_j(1) = 1:  P_0 = 1, P_1(z) = z, (j+n-2)P_{j+1} = (2j+n-2) z P_j - j P_{j-1}. By Funk-Hecke M_xi acts on degree j as P_j(xi). So F acts as r_j = P_j(0):
r_0 = 1, r_{j+2} = -(j+1)/(j+n-1) r_j, and for even j >= 2
        y_j = r_j f_j,     (Lap y)_j = t_j f_j,     t_j := -j(j+n-2) r_j;            r_2 = -1/m,  t_2 = 2n/m,  r_4 = 3/((n-1)(n+1)).
|r_j| decreases. For n >= 7 also |t_j| decreases (even j >= 2):  |t_{j+2}/t_j| = (j+1)(j+2)(j+n)/(j(j+n-2)(j+n-1)), and denominator minus numerator = (n-6)j(j+n)-2n > 0.
|P_j(xi)| <= E(xi^2+(1-xi^2)U^2)^N for j >= 2N, U a coordinate of a uniform point of S^{n-2}: apply M_xi at e_1 to the harmonic polynomial Re(u_1+iu_2)^j: P_j(xi) = E Re(xi+i(1-xi^2)^{1/2}U)^j.
      (E U^{2i} = prod_{l<i} (1+2l)/(n-1+2l), so the bound is a rational number for rational xi.)
Let D := rho^{n+4}/v^2, X := f-i0, d := y-i0, kap := iota-i0, and for even j >= 2 let G_j >= 0 be the Gram matrix of (f_j, g_j, D_j) in L^2; g_2 = 0 by (1.1). Then
   <X^2> = kap^2+S|f_j|^2,  <Xd> = kap^2+S r_j|f_j|^2,  <d^2> = kap^2+S r_j^2|f_j|^2,  <Xt> = S t_j|f_j|^2,  <dt> = S r_jt_j|f_j|^2,  <t^2> = S t_j^2|f_j|^2,       (S = sum over even j >= 2)
   <gX> = <g>kap+S<g_j,f_j>,  <gd> = <g>kap+S r_j<g_j,f_j>,  <gt> = S t_j<g_j,f_j>,  <g^2>, and the same with D instead of g, <Dg> = <D><g>+S<D_j,g_j>;
   <Y> = <gY> = 0,  <XY> = |Y|^2,  <dY> = r_2|Y|^2,  <tY> = t_2|Y|^2,  <DY> = <D_2,f_2>;       <(y-iota)^2> = S r_j^2|f_j|^2.

## 5. Inequalities with positive kernels
(5.1) LATITUDE PRODUCTS. For W_1, W_2 >= 0 and 0 < xi < 1:   0 <= <W_1 M_xi W_2> = <W_1><W_2> + S P_j(xi) <W_{1,j},W_{2,j}>.
   Used with the nonnegative functions  f, g, D;  g-r^3f;  f-g/R^3;  D-r^2g/v^2;  g-v^2D/R^2;  T_h := g-((n+2)/m)h^3 f+(3/m)h^{n+2}  (T_h >= 0: g = f^{(n+2)/m} is convex in f; tangent at f = h^m).
(5.2) FOURTH MOMENTS (Letwin). Put lam_n = (n+1)/(n+3). For real alpha, beta:
        <rho^{n+4}(alpha+beta Y)^2>  <=  (s^4/C) lam_n [ alpha^2 (n+8)/(n+2) + 4 beta^2 |Y|^2 ].
   Proof. Y(u) = u'B_0u with B_0 symmetric, tr B_0 = 0, and |Y|^2 = 2 tr B_0^2/(n(n+2)). The probability with density proportional to exp(-||x||_K) is log-concave; it is the law of X = T rho(theta) theta with
   independent T ~ Gamma(n,1), theta ~ nu. By (1.1) its covariance is E T^2 s^2/n Id = (n+1)s^2 Id. For M = alpha Id+beta B_0 Letwin's theorem (Var<MX',X'> <= 8 tr M^2 for isotropic log-concave X') gives, with
   X' = X/((n+1)^{1/2}s), E T^4 = n(n+1)(n+2)(n+3) and E<MX',X'> = tr M:
        n(n+1)(n+2)(n+3)/((n+1)^2s^4) . C<rho^{n+4}(alpha+beta Y)^2> <= 8 tr M^2+(tr M)^2 = alpha^2 n(n+8)+8 beta^2 tr B_0^2 = alpha^2n(n+8)+4 beta^2 n(n+2)|Y|^2.   QED
   Consequences: for a matrix (p_11 p_12; p_12 p_22) >= 0:   <rho^{n+4}(p_11+2p_12Y+p_22Y^2)> <= (s^4/C) lam_n [p_11(n+8)/(n+2)+4p_22|Y|^2]    (sum of two squares; no cross term since tr B_0 = 0).
   For u <= s <= v:  s^4/C <= (u^2+v^2)<g>-u^2v^2<q>  (since (s^2-u^2)(v^2-s^2) >= 0).      Moreover <rho^{n+4}> >= s^4/C (Jensen: E_nu rho^4 >= (E_nu rho^2)^2).
   For M = Id alone (beta = 0) the constant 8 can be replaced by c_e = 5.568, because the law is even: Corollary 6.7. This does not extend to the inequality with the matrix (p_ij); the reason and an example are given after Corollary 6.7.
(5.3) THE KERNELS K_k, k >= 2. K_k has the kernel (u.w)^{2k}/c_k, c_k = <(u.w)^{2k}> = (1/2)_k/(n/2)_k ((a)_k = a(a+1)...(a+k-1)), so its rows have integral 1. Its multiplier in degree 2i is
        lam_{k,2i} = prod_{p<i} (2k-2p)/(n+2k+2p),     = 0 for i > k.
   [Funk-Hecke, Rodrigues' formula and 2i integrations by parts: lam_{k,2i} = ((2k)!/(2k-2i)!) 4^{-i} Gamma(k-i+1/2)Gamma(k+n/2)/(Gamma(k+1/2)Gamma(k+i+n/2)).]
   Put D_k := rho^{n+2k}/v^{2k-2} (so D_2 = D) and Phi_{2k}(e) := E(Z.e)^{2k}/[s^{2k} (1/2)_k/(n/2+1)_k], Z uniform in K. Polar coordinates: E(Z.e)^{2k} = (n/(n+2k)) C <(e.w)^{2k}rho^{n+2k}(w)>_w, hence
        (K_kD_k)(e) = (s^{2k}/(C v^{2k-2})) Phi_{2k}(e).
   PROPOSITION (majorant). Let C <= H, s <= v. There is an explicit nondecreasing function F_k of x (depending on n, k, H, v) with Phi_{2k}(e) <= F_k(x(e)) for all e. Hence on a box C >= L, s <= v
        K_kD_k <= U_k := (v^2/L) F_k(x).
   The proof is in 5.3.1. Two consequences:
   (a) For V = (f,g,D) and a matrix B_k >= 0:   <(U_k/D_k) V'B_kV>  >=  (mean V)'B_k(mean V) + S lam_{k,j} tr(B_kG_j).
       Proof. It is enough to treat V'B_kV = W^2. With the symmetric kernel L_k >= 0 of K_k:  <W K_k W> = ∬L_k(e,w)W(e)W(w) <= (1/2)∬L_k [W(e)^2D_k(w)/D_k(e)+W(w)^2D_k(e)/D_k(w)] = <W^2 K_kD_k/D_k> <= <W^2U_k/D_k>.
   (b) For W >= 0:   <W U_2> >= <W K_2D> = <W><D> + S lam_{2,j}<W_j,D_j>.
5.3.1 PROOF OF THE MAJORANT (plateau family; l. 1852-1866). Fix e and write W := h(e)/s. Consider T := |Z.e|/s. It has a density theta on [0,W] such that theta^{1/m} is concave and nonincreasing, theta(0) = 1/(W Y_0)
   (by (2.4)), and E T^2 = 1/(n+2). Put y_0 := a_0/H <= Y_0 = a_0/C.
   The models. For e' in [0,1] and j >= 0 let   I_j(e') := ∫_0^1 tau^j(1-(1-e')tau)^m dtau = sum_{i=0}^{n-1} binom(i+j,j) e'^i / (n binom(n+j,j)).     [Expand (1-tau+e'tau)^m and use Beta integrals.]
   I_0 increases from 1/n to 1. Let e'_max be the solution of I_0(e'_max) = y_0 (1/n < y_0 < 1). For 0 <= e' <= e'_max let a = a(e') := (y_0-I_0(e'))/(1-I_0(e')) >= 0 and
        p_{e'}(v) = 1 for 0 <= v <= a,    p_{e'}(v)^{1/m} affine on [a,1] with the values 1 at a and e' at 1.       Then ∫_0^1 p_{e'} = a+(1-a)I_0(e') = y_0.
   Moments: J_j(e') := ∫v^jp_{e'} = a^{j+1}/(j+1) + sum_{l=0}^{j} binom(j,l) a^{j-l}(1-a)^{l+1} I_l(e').
   (M1) J_j increases with e' for j > 0. For e' < e'' the plateau of p_{e''} is shorter; p_{e'}^{1/m}-p_{e''}^{1/m} is 0, then increasing and positive on [a(e''),a(e')], then affine and negative at v = 1:
        signs +,-; the masses are equal, so mass moves outward from e' to e''.
   Let W(e') := (y_0/((n+2)J_2(e')))^{1/2}. By (M1) it decreases from W(0) = H_0(H) =: W_max to W(e'_max) = L_0(H) =: W_min. The probability density
        theta_{e'}(tau) := p_{e'}(tau/W(e'))/(W(e') y_0),  0 <= tau <= W(e'),   has second moment W(e')^2J_2(e')/y_0 = 1/(n+2)   and 2k-th moment W(e')^{2k}J_{2k}(e')/y_0.
   (M2) Claim: let W^ := max(W,W_min) and let e' be the parameter with W(e') = W^ (it exists since W <= H_0(C) <= H_0(H) = W_max). Then E T^{2k} <= W(e')^{2k}J_{2k}(e')/y_0 for all k >= 2.
     Case W >= W_min: theta and theta_{e'} live on the same interval [0,W]. On the plateau theta_{e'} = 1/(Wy_0) >= 1/(WY_0) = theta(0) >= theta. On the rest theta^{1/m}-theta_{e'}^{1/m} is concave (concave minus affine)
       and <= 0 at the left end, so its sign pattern is contained in (-,+,-). So theta_{e'}-theta has a sign pattern contained in (+,-,+).
     Case W < W_min: e' = e'_max, a = 0: theta_{e'}^{1/m} is affine on [0,W_min]. On [0,W] theta_{e'}^{1/m}-theta^{1/m} is convex, sign pattern contained in (+,-,+); on (W,W_min] theta = 0 < theta_{e'}. Together: contained in (+,-,+).
     In both cases masses and second moments agree, so (unless theta = theta_{e'}) there are exactly two changes of sign, at tau_1 < tau_2: with at most one change the second moments would differ. Let l be the secant
     of z -> z^k at z = tau_1^2, tau_2^2. By convexity tau^{2k}-l(tau^2) has the signs +,-,+ on the same three intervals, so 0 <= ∫(tau^{2k}-l(tau^2))(theta_{e'}-theta) = ∫tau^{2k}(theta_{e'}-theta).   QED
   So Phi_{2k}(e) <= Psi_k(e') := W(e')^{2k} J_{2k}(e') (n/2+1)_k/(y_0 (1/2)_k) with W(e') = W^ >= W = h(e)/s >= rho(e)/s >= 1/(v x(e)). Therefore
        Phi_{2k}(e) <= F_k(x(e)),      F_k(x) := sup{ Psi_k(e') : 0 <= e' <= e'_max, W(e') >= 1/(v x) }.
   MONOTONICITY: if x increases, 1/(vx) decreases, the set over which the supremum is taken grows, so F_k is nondecreasing in x. (The set is an interval [0,e'(x)], because W decreases.) QED
   NUMERICAL UPPER BOUND (rig.phi_cells, rig.Fk_up). [0,e'_max] is divided into 300 cells [e_i,e_{i+1}]; the last node is a rational number >= e'_max (I_0 there is >= y_0), with a := 0 there. On a cell W(e')^2 <= W2_i :=
   y_0/((n+2)J_2(e_i)) (left end) and J_{2k}(e') <= J_{2k}(e_{i+1}) (right end) by (M1), so Psi_k <= Phi_i := W2_i^k J_{2k}(e_{i+1}) (n/2+1)_k/((1/2)_k y_0) on the cell; upper ends of balls are stored. For given x the program takes the
   maximum of Phi_i over all cells i with W2_i >= 1/(vx)^2 (it stops only when W2_i < 1/(vx)^2 is certain; W2_i decreases in i) - a running maximum - and rounds up. This is >= F_k(x). On a radial segment [kn_i,kn_{i+1}] the
   value at the right end kn_{i+1} is used, which is an upper bound on the segment because F_k is nondecreasing.
   LINEAR MAJORANTS (field "ul"; rig.Fk_lin). Instead of a constant, a function c_0+c_1x >= F_k(x) with c_1 >= 0 may be used on a segment [x_0,x_1]. Let t_j := x_0+(x_1-x_0)j/12, j = 0, ..., 12, let y_j >= F_k(t_j) be the nondecreasing rational upper bounds
   obtained as above, c_1 >= (y_12-y_0)/(x_1-x_0), and c_0 such that c_0+c_1t_j >= y_{j+1} for j = 0, ..., 11. For x in [t_j,t_{j+1}]:  F_k(x) <= F_k(t_{j+1}) <= y_{j+1} <= c_0+c_1t_j <= c_0+c_1x.
(5.4) TWO DIRECTIONS [multiplier "zl"; not used by any certificate]. For u.u' = xi > 0: rho(u)u in K gives h(u') >= xi rho(u); also h >= r. So y(u') <= min(x(u)/xi, 1/r), M_xi y <= min(x/xi,1/r), and for W >= 0
        <W min(x/xi,1/r)> >= <W M_xi y> = <W> iota + S r_jP_j(xi)<W_j,f_j>.
(5.5) TRANSPORT [multiplier "tr"]. Put e := log(s C^{1/n}), B := the constant of 6.3: there is a coupling (X', Z) of the law of X' = R_1 rho(theta) theta/s (R_1 ~ chi_n and theta ~ nu independent) with a standard Gaussian vector
   Z = R_2 omega (R_2 ~ chi_n, omega ~ sigma independent) such that E X'.Z = nB, and B >= 1-.35 e. For every y_0 > 0 let k := max(3, 2Ry_0+R^2y_0^2),
        D(z) := 1-2(z-1)+k(z-1)^2,      L_*(w) := 0 for w <= 1,   L_*(w) := 1-1/(w^2(1-2a+ka^2)),  a = min(w-1,1/k), for w > 1.        Then
        <D(y/y_0)> + 1 - C <rho^n L_*(x/y_0)> - 2 s B y_0 >= 0.
   Proof. X'.Z s = R_1R_2 rho(theta) theta.omega <= R_1R_2 min(rho(theta), h(omega)). With w = x(theta)/y_0, z = y(omega)/y_0 this minimum is y_0^{-1} min(1/w,1/z). Claim: min(1/w^2,1/z^2) <= J(w)D(z), J := 1-L_*, for all w > 0 and
   z >= z_0 := 1/(Ry_0) (true for z = y/y_0, since h <= R).
     (i) z^{-2} = 1-2(z-1)+(2/z+1/z^2)(z-1)^2 and k >= 2/z_0+1/z_0^2, so D(z) >= z^{-2} for z >= z_0. This is the claim for w <= 1.
     (ii) z^2D(z) = 1+(z-1)^2(kz^2-2z-1) increases for z >= 1, because k >= 3.
     (iii) The minimum of D on {z <= w} is D(1+a) = 1-2a+ka^2 =: D_a > 0. Let w > 1. If z <= w, then J(w)D(z) = D(z)/(w^2D_a) >= w^{-2}. If z > w, then z^2D(z) >= w^2D(w) >= w^2D_a by (ii), so J(w)D(z) >= z^{-2}.
   So s X'.Z <= y_0^{-1} (R_1 J^{1/2})(R_2 D^{1/2}) <= (2y_0)^{-1}(R_1^2J(w)+R_2^2D(z)). Take expectations: R_1 is independent of theta, R_2 of omega, E R_i^2 = n. Hence s n B <= (n/(2y_0)) (E_nu J(x/y_0)+<D(y/y_0)>).   QED
   On a box L <= C <= H, u <= s <= v: (1) sB >= beta := u(1-.35(log u+(log H)/n)), since s(1-.35 log(sC^{1/n})) decreases in C and increases in s as long as e <= 1.8 (true in every box used); (2) L_* is nondecreasing (1/J = w^2D(w) up to
   w = 1+1/k, then w^2(1-1/k)), so on a segment it is bounded below by its value at the left end; (3) C >= L. The pointwise term is   D(y/y_0)+1-L rho^n L_*(kn_i/y_0)-2 beta y_0,  mean >= 0.
(5.6) PARALLEL BODIES [multiplier "pb"]. Let y_0 > 0 with P_0 := log C-n log y_0 >= 0, eps > 0, 0 < al < 1; z := y/y_0, w := x/y_0, b_* := min(1,1/(Ry_0))^4, Psi := log((1+eps)/eps)-1/(1+eps). Then for every 0 <= P <= P_0
        0 <= < Psi t^2/y_0^2 + ((n-2)Psi-1)(z-1)t/y_0 + (4n+16/b_*+P/al)(z-1)^2 + (n/(1+eps)-2P)(z-1) + (n eps/(1+eps))(w-1) - P(1-al) >.
   Proof. K' := y_0K has the support function 1/z, the gauge w on the sphere, and |K'| = kappa_n y_0^n/C = kappa_n e^{-P_0}. First let K be smooth with positive curvature. The boundary point of K'+eps B_2^n with outer normal theta is
   p(theta) = Q theta+grad Q, Q := 1/z+eps. Its K'-gauge is <= 1+eps w(theta). The map theta -> p/|p| has the Jacobian Q det(Hess Q+Q Id)/|p|^n (m x m determinant), and rho_{K'}(p/|p|) >= |p|/(1+eps w). So
        e^{-P_0} = <rho_{K'}^n> >= < Q^n det(Id+Hess Q/Q)/(1+eps w)^n >.
   Let d_i be the eigenvalues of Hess z. Hess Q = -Hess z/z^2+2 grad z⊗grad z/z^3 >= -Hess z/z^2, and Hess(1/z)+Id/z >= 0; so Id+Hess Q/Q >= Id-Hess z/(z(1+eps z)) and >= (eps z/(1+eps z)) Id. By the min-max principle
        e^{-P_0} >= <q_K>,   q_K := ((1+eps z)/(z(1+eps w)))^n prod_i (1-xi_i),   xi_i := min(d_i/z,1)/(1+eps z).
   Let om := min(1,z^4), b := <om> >= b_*. Jensen for the probability om/b: -P_0 >= b^{-1}<om log q_K> - <(om/b)log(om/b)>, and <(om/b)log(om/b)> <= log<(om/b)^2> <= Var(om)/b^2, Var(om) <= <(1-om)^2> <= 16<(z-1)^2>. So
        b P_0 <= <-om log q_K>+(16/b_*)<(z-1)^2>.          Bounds for -om log q_K = n om log(z(1+eps w)/(1+eps z)) - om sum_i log(1-xi_i):
     (i) z -> log(z/(1+eps z)) and w -> log(1+eps w) are concave, with tangents at 1: log(z(1+eps w)/(1+eps z)) <= ((z-1)+eps(w-1))/(1+eps). Next om(z-1) <= (z-1)+4(z-1)^2 [1-om <= 4(1-z)_+], and
         om(w-1) <= (w-1)-(1-om)(z-1) <= (w-1)+4(z-1)^2 since w >= z. So the first term is <= (n/(1+eps))((z-1)+eps(w-1))+4n(z-1)^2.
     (ii) Let j(t) := -log(1-t)-t, so -log(1-xi_i) = xi_i+j(xi_i). Linear part: om sum xi_i <= om Lap z/(z(1+eps z)); its mean is -<(om/(z(1+eps z)))' |grad z|^2> <= <|grad z|^2> = -<(z-1)Lap z>, because the derivative of z^3/(1+eps z) is >= 0
          (z < 1) and that of 1/(z(1+eps z)) is -(1+2eps z)/(z^2(1+eps z)^2) >= -1 (z >= 1).
     (iii) j(t)/t^2 = ∫_0^1 u/(1-ut)du increases for t < 1. With t_z := 1/(1+eps z): xi_i = min(d_i/z,1)t_z <= t_z, so j(xi_i) <= (xi_i/t_z)^2 j(t_z) <= (d_i/z)^2 j(t_z), and om z^{-2}j(t_z) <= j(t_1) = Psi: for z >= 1 since t_z decreases, for z < 1
          since z^2j(t_z) increases (its derivative in log z is z^2(2j(t_z)-t_z^2) >= 0). So om sum j(xi_i) <= Psi |Hess z|^2.
   Bochner's formula on S^{n-1}: <|Hess z|^2> = <(Lap z)^2>-(n-2)<|grad z|^2> = <(Lap z)^2+(n-2)(z-1)Lap z>. Together, with Lap z = t/y_0:
        b P_0 <= <Psi t^2/y_0^2+((n-2)Psi-1)(z-1)t/y_0+(4n+16/b_*)(z-1)^2+(n/(1+eps))(z-1)+(n eps/(1+eps))(w-1)>.
   Finally b >= 1-4<(1-z)_+> >= 1-al-<(z-1)^2>/al+2<z-1>  [4(1-z)_+ <= al+(1-z)^2/al+2(1-z): AM-GM for z < 1; ((z-1)-al)^2 >= 0 for z >= 1], and b P <= b P_0. This is the assertion.
   General K: y is in H^2 and Lipschitz, so h = 1/y is in H^2; convolutions of h over the rotation group, plus small constants, are smooth support functions with positive curvature which converge uniformly and in H^2, with uniformly bounded
   gradients (so grad h_i -> grad h in L^4); z_i -> z in H^2 and w_i -> w uniformly. All terms of the final inequality are continuous under this convergence.   QED
   In a box: P := a rational lower bound of log L-n log y_0 (>= 0 required), or y_0 := L^{1/n} (rounded down) and P := 0. Psi and the coefficient of (z-1)^2 may be rounded up because <|Hess z|^2> >= 0, (z-1)^2 >= 0.
(5.7) CAPS [multiplier "cap"]. Let iota >= il, r_1 > 1/il, E := {rho >= r_1}, C(b) := sigma(cap of radius b) (0 <= b <= pi; C := 1 beyond). Put psi(d) := (il-1/(r_1cos d))_+^2 on [0,d_0], cos d_0 = 1/(r_1il), and for S = C(b)
        Phi(S) := ∫_0^{d_0} (-psi'(d)) C(b+d) dd.        Then for every S_1 = C(b_1) >= sigma(E) and every constant i0:   <(y-i0)^2> >= <(y-iota)^2> >= kc sigma(rho >= r_1),   kc := Phi(S_1)/S_1.
   Proof. If dist(v,E) <= d < pi/2, there is u in E with u.v >= cos d, so h(v) >= rho(u)u.v >= r_1cos d and iota-y(v) >= il-1/(r_1cos d). So (y-iota)^2 >= psi(dist(.,E)) = ∫_{dist}^{d_0}(-psi'), and by Fubini
        <(y-iota)^2> >= ∫_0^{d_0} (-psi'(d)) sigma(dist(.,E) <= d) dd >= Phi(sigma(E)),   since sigma(E) = C(b) implies sigma(dist(.,E) <= d) >= C(b+d)   (Levy's isoperimetric inequality).
   C(b) = c∫_0^b sin^{n-2} is log-concave, so C(b+d)/C(b) decreases in b and Phi(S)/S is nonincreasing. Hence Phi(sigma(E)) >= kc sigma(E). (Nothing to prove if sigma(E) = 0.)   QED
   Admissible S_1:  (M) Markov: S_1 >= ih r_1^{-m} if iota <= ih, because sigma(E) <= <rho^m>/r_1^m;     (V) if <(y-iota)^2> <= V_1 is already proved: every S_1 with Phi(S_1) >= V_1 (Phi increases strictly, and Phi(sigma(E)) <= V_1).
   Used with r_1 = 1/kn_k for a knot kn_k, as the pointwise term (y-i0)^2-kc 1_{x <= kn_k}, mean >= 0.
(5.8) A-PRIORI BOUNDS [multipliers "vV", "vG", "vY", and V_1 in (5.7)], n >= 14. Let C >= L, s <= v, il <= iota <= ih. Put s_o := v il^{-1/m}, A_o := min(il^{-n/m}/L, s_o), T_o := A_os_o^4, P := (n+4)/5,
        gam := Beta(1/2,(n-1)/2)/Beta(1/2,(n-2)/2),   ell(q) := [(n-9/2)(q^3+2q^2)+(n-4)(2q+1)]/(1+q)^2,   H_P := ( Beta(1/2,(n-1)/2)^{-1} ∫_{-1}^1 t^4(1-t^2)^{(n-3-3P)/2} ell((1-t^2)^{1/2})^P dt )^{1/P},
        M_4 := 6(n+1)T_o/(n(n+2)(n+3)),      del := 8(n+4)T_o/(n(n+2)^2) . min over a list of pairs (xi,lam) of [lam(A_o-1)+(1-xi)^2],      G := gam{ -1+(n-9/2)(1/n+del)+M_4^{1-1/P}H_P }.   Then
        <|grad y|^2> <= G_1 := ih^2 G,    |Y|^2 <= Y_1 := ih^2 n(n+2)del/2,    <(y-iota)^2> <= V_1 := ih^2 [ n(n+2)del/(2m^2)+G/(4(n+2)) ].
   Regard T_o, M_4, del, G and V := n(n+2)del/(2m^2)+G/(4(n+2)) as functions of (A_o,s_o). The proof gives the sharper statement (used in Section 10)
   (5.8*)   <|grad z|^2> <= G(A',s'),   <(z-1)^2> <= V(A',s')      with z := y/iota, A' := iota^{-n/m}/C, s' := iota^{-1/m}s;      and G, V are nondecreasing in both variables.
   Here (xi,lam) is admissible if for all rho > 0 (this forces lam >= xi^2, compare the coefficients of rho^n)
        rho^{n-6}(1-xi rho^3)^2 <= rho^m(lam(rho-1)+(1-xi)^2)+(lam+5(1-xi)^2+6xi(1-xi))(1-rho^m)/m          (a polynomial inequality with a double zero at 1; checked exactly by rig._pair_ok for xi = .6, .7, .8, .9, 1).
   Proof. Scale: rho_o := iota^{-1/m}rho, f_o := f/iota (<f_o> = 1), z := y/iota = F f_o. Then <rho_o^n> = iota^{-n/m}/C <= il^{-n/m}/L and, by (2.1), <rho_o^n> <= iota^{-1/m}s =: s' <= s_o; so A' := <rho_o^n> <= A_o. Pi_2(rho_o^{n+2}) = 0,
   E_nu rho_o^2 = s'^2. Two successive random equators: for v uniform in u^⊥ and w uniform in v^⊥ the number u.w has the one-coordinate law of S^{n-2}, so F^2 has the kernel gam(1-t^2)^{-1/2}, t = u.w. Applying -Lap in one variable,
        <|grad z|^2> = -<f_o Lap F^2f_o> = ∬ f_o(u)f_o(w) gam((n-3)t^2-1)(1-t^2)^{-3/2}        (integrable since n >= 6; the flux through a cap of radius e around t = ±1 is O(e^{n-4})).
   With q = (1-t^2)^{1/2}:  ((n-3)t^2-1)q^{-3} = -1+(n-9/2)t^2+t^4q^{-3}ell(q)   [multiply by q^3 and expand (1-q)^2(1+q)^2ell(q)].  Let Sig := <f_o theta theta'> = Id/n+Del. Then ∬f_of_ot^2 = tr Sig^2 = 1/n+|Del|^2.
   Remainder: f_o(w) = (rho_o^{n+4})^{1-1/P}, since 1-1/P = m/(n+4). By Hoelder in w: ∫f_o(w)t^4q^{-3}ell(q) <= <rho_o^{n+4}(u.w)^4>^{1-1/P} H_P.
     Fourth moment: <rho_o^{n+4}(u.w)^4> <= 6(n+1)A's'^4/(n(n+2)(n+3)) = M_4(A',s'). [With Z uniform in K_o the claim is E(Z.u)^4 <= 6(n+1)s'^4/((n+2)(n+3)(n+4)), with equality for the density c(v) = c_0(1-|v|/a)_+^m whose second moment is s'^2/(n+2), i.e. a^2 = (n+1)s'^2/2.
     The density theta of |Z.u| on [0,W] has a concave m-th root, so theta(v)/(1-v/W)^m is nondecreasing, its second moment is >= that of the cone on [0,W], and W <= a. Then theta-c has a sign pattern contained in (-,+,-), masses and second
     moments agree, and v^4 minus its secant in v^2 at the crossing points has the signs +,-,+.]
     |Del|: let N be the symmetric traceless matrix with |N| = 1 and |Del| = <f_o theta'N theta>. As Pi_2(rho_o^{n+2}) = 0, |Del| = <rho_o^m(1-xi rho_o^3) theta'N theta> <= <rho_o^{n+4}(theta'N theta)^2>^{1/2}<rho_o^{n-6}(1-xi rho_o^3)^2>^{1/2}.
     By (5.2) the first mean is <= 8A's'^4/(n(n+2)) . (n+1)/(n+3) <= 8(n+4)A's'^4/(n(n+2)^2). The second is <= lam(A'-1)+(1-xi)^2 by the pointwise inequality (mean of 1-rho_o^m is 0). So |Del|^2 <= del(A',s').
   This gives <|grad z|^2> <= G(A',s') <= G(A_o,s_o). Pi_2f_o(u) = u'B_0u with B_0 = (n(n+2)/2)Del, so |Pi_2f_o|^2 = 2tr B_0^2/(n(n+2)) = (n(n+2)/2)|Del|^2. Finally <(z-1)^2> = sum r_j^2|f_{o,j}|^2 <= m^{-2}|Pi_2f_o|^2+<|grad z|^2>/(4(n+2)), because the
   first eigenvalue after degree 2 is lambda_4 = 4(n+2). Multiply by iota^2 <= ih^2.   QED
   In H_P the integral is bounded above by a Riemann sum (ell increases: ell' has the sign of (n-9/2)(q^2+3q+4)-2(n-4) > 0).
   Used as:  V_1-S r_j^2|f_j|^2 >= 0,   G_1-S(-t_jr_j)|f_j|^2 >= 0  (-t_jr_j = lambda_jr_j^2),   Y_1-|f_2|^2 >= 0.
(5.9) FOURTH CUMULANT [multiplier "vD"]. Let C >= L, s <= v. Then   |Pi_4D|^2 <= Q_D := 28.223 n . (n(n+2)(n+4)(n+6)/24) . ( (n+1)v^2/(n(n+2)(n+3)L) )^2.
   Proof. X' := X/((n+1)^{1/2}s), X = T rho(theta)theta as in (5.2), is isotropic, even and log-concave, and
        E X'^{⊗4} = (E T^4/((n+1)^2s^4)) C <rho^{n+4}theta^{⊗4}> = (n(n+2)(n+3)C/((n+1)s^4)) <rho^{n+4}theta^{⊗4}>.
   Let STF be the orthogonal projection of the symmetric 4-tensors onto the trace-free ones. It annihilates the pairings of Kronecker deltas, so STF E X'^{⊗4} = STF cum_4 with the fourth cumulant cum_4 of X', and |STF cum_4|^2 <= |cum_4|^2 <= 28.223 n
   by Proposition 6.5. For T_D := STF <D theta^{⊗4}>, D = rho^{n+4}/v^2, this is |T_D| <= (28.223 n)^{1/2}(n+1)s^4/(n(n+2)(n+3)Cv^2), and s^4/(Cv^2) <= v^2/L.
   For symmetric trace-free a let p_a(u) := <a,u^{⊗4}>. These functions are the spherical harmonics of degree 4, and <p_ap_b> = c_4<a,b>, c_4 = 24/(n(n+2)(n+4)(n+6)). Write Pi_4D = p_b. For every a: c_4<a,b> = <D p_a> = <a,T_D>, so b = T_D/c_4 and
   |Pi_4D|^2 = c_4|b|^2 = |T_D|^2/c_4.   QED        Used as Q_D-|D_4|^2 >= 0, D_4 := Pi_4D.

## 6. Gaussian transport: the entropy bound (2.6) and the constant B of (5.5)
Z = standard Gaussian vector in R^n, gam_n its law. For an even log-concave probability density mu = e^{-U} let T = grad phi (phi convex) be the Brenier map with T(Z) ~ mu; T is odd by uniqueness, tau := DT = Hess phi >= 0 is even,
and E T(Z).Z = E tr tau (Gaussian integration by parts). H_ent = differential entropy, |M|^2 = tr M^2 for symmetric matrices. Scalar functions are applied to symmetric matrices by the spectral calculus.
Call mu GOOD if U is smooth and al Id <= D^2U <= be Id with 0 < al <= be. Then T is smooth and be^{-1/2} Id <= tau <= al^{-1/2} Id (Caffarelli's contraction theorem for T and for T^{-1}; regularity: Caffarelli, Cordero-Erausquin and Figalli).
### 6.1 A weighted inequality (Kipp-Milman type; l. 1256-1282)
**Lemma 6.1.** Let mu be good, w >= 0 continuous and nondecreasing on [0,oo), H(x) := ∫_1^x w(u)du/u, F(x) := ∫_0^x w^2, G := F(x)/x. Then   2 E|H(tau)-E H(tau)|^2 <= E tr G(tau).
Proof. Monge-Ampere: log det tau = U(T)-|x|^2/2+const. Differentiate twice, using that C_{ijk} := d_i tau_{jk} and the fourth derivatives of phi are symmetric. With Lc v := tr(tau^{-1}D^2v)-grad U(T).grad v:
     Id+Lc tau = P+Q,   P = tau D^2U(T) tau >= 0,   Q_{ij} = tr(tau^{-1}d_i tau tau^{-1}d_j tau);  in a frame where tau = diag(tau_i):  Q_{ii} = sum_{jk} C_{ijk}^2/(tau_jtau_k).
 Moreover Lc v = e^{|x|^2/2} div(e^{-|x|^2/2} tau^{-1}grad v) [insert the first derivative tr(tau^{-1}d_b tau) = grad U(T).d_bT-x_b], so E u Lc v = -E grad u . tau^{-1} grad v. Take the trace of G(tau)(Id+Lc tau) = G(tau)(P+Q), drop tr G(tau)P >= 0 and
 integrate by parts (the derivative of G(tau) acts entrywise by divided differences: d_kG(tau)_{ij} = G[tau_i,tau_j]C_{kij}):
     E tr G(tau) >= E sum_{ijk} C_{ijk}^2 ( G(tau_i)/(tau_jtau_k) + G[tau_i,tau_j]/tau_k ).
 C is symmetric, so the bracket may be replaced by 1/3 of its cyclic sum. For x,y,z = tau_i,tau_j,tau_k and with xG(x) = F(x), F(x)+F(y)+2xyG[x,y] = (x+y)F[x,y]:
     xyz . (cyclic sum) = sum_cyc (F(x)+xyG[x,y]) = sum_cyc ((x+y)/2) F[x,y] >= sum_cyc zF[x,y],
 since F is convex: the divided differences of F are ordered like the pairs, and the last sum pairs them in the opposite order (rearrangement). By Cauchy-Schwarz H[x,y]^2 <= F[x,y] . 1/(xy). So the cyclic sum is >= sum_cyc H[x,y]^2 and
     E tr G(tau) >= E sum_{ijk} C_{ijk}^2 H[tau_i,tau_j]^2 = E|D(H(tau))|^2 >= 2 E|H(tau)-E H(tau)|^2,
 the last step because H(tau) is even: its centred entries have Hermite degrees >= 2.   (Integrations by parts on R^n: cut-off functions; tau, tau^{-1} are bounded and Dtau is in L^2 by the same test.)   QED
 By approximation the lemma holds for w = x^i 1_{x>b} (i, b > 0).
### 6.2 The entropy bound
**Proposition 6.2.** H_ent(nu)-(1/2)log det Cov(nu) >= 1.2296 n for every even log-concave probability density nu on R^n.
Proof (l. 1284-1339, short form). The left side is invariant under linear maps. Let nu be good. Let w be the piecewise linear function through
   x:  0        .08      .25      .5       .8       1        1.5       2         3      4                      (last segment prolonged),
   w:  .254248  .365123  .476913  .600668  .729678  .811045  1.009007  1.199330  1.745  2.205 ;       all slopes and all intercepts are positive, so w increases and w(x)/x decreases; H is increasing and concave, H(1) = 0.
 (a) Position: there is D > 0 such that the map T_D onto D_#nu has E H(tau_D) = 0. For del Id <= D <= RId the spectrum of tau_D lies in [del be^{-1/2}, R al^{-1/2}], and J(D) := E H(tau_D) is continuous (the maps T_D converge locally uniformly by uniqueness, E log det tau_D by the entropy formula in (d); uniform convexity of -log det
     on this interval turns weak L^2-convergence of tau_D into strong convergence). If De = del e, |e| = 1, then
     e'E tau_De = E(T_D.e)(Z.e) <= del(e'Cov(nu)e)^{1/2}, and by Jensen (H concave) e'J(D)e <= H(e'E tau_De) < 0 for small del. If De = Re, Poincare's inequality gives R^2e'Cov(nu)e <= E|tau_De|^2 <= R al^{-1/2} e'E tau_De, so e'E tau_De >= R al^{1/2}e'Cov(nu)e;
     as H(x) >= c_1x-c_2 with c_1 > 0 on the spectral interval (affine tail of w), e'J(D)e > 0 for large R. The map D -> projection of D-J(D) to {del Id <= D <= RId} has a fixed point (Brouwer); the two signs exclude boundary points
     (test the projection inequality with D ± eta ee'), so J(D) = 0 there. Replace nu by D_#nu.
 (b) Let M = E tau, in an eigenbasis of M: a_i := M_ii, v_i := E|(tau-M)e_i|^2. 0 = e_i'E H(tau)e_i <= H(a_i), so a_i >= 1. T(Z)-MZ is odd and orthogonal to linear functions, so its Hermite degrees are >= 3 and Var((T-MZ)_i) <= v_i/3.
     By Hadamard log det Cov(nu) <= sum log(a_i^2+v_i/3).
 (c) Two scalar inequalities, with C_1 = .1389, d_1 = .5848, D_1 = .00783, B_1 = .18147, eta_1 = .012247 (rigorously verified by part2_entropy.py: closed formula for the maximum in v; closed estimates for x <= 10^{-6}, x >= 100; ball arithmetic between):
     (T3) (1/2)log(a^2+v/3) <= C_1(v+a^2-1)+d_1(a-1)+D_1   (a >= 1, v >= 0);      (T4) C_1(x^2-1)+d_1(x-1)-log x <= B_1+H(x)^2-G(x)/2+eta_1H(x)   (x > 0).
     Sum (T3) over i, with sum(v_i+a_i^2) = E tr tau^2, and apply (T4) to tau:  (1/2)log det Cov(nu)-E log det tau <= n(B_1+D_1)+E tr(H^2-G/2)(tau)+eta_1E tr H(tau) <= .1893 n by Lemma 6.1 and E H(tau) = 0.
 (d) H_ent(nu) = H_ent(Z)+E log det tau = (n/2)log(2 pi e)+E log det tau >= (1/2)log det Cov(nu)+((1/2)log(2 pi e)-.1893)n, and (1/2)log(2 pi e)-.1893 > 1.22963.
 General nu: 6.4.   QED
Proof of (2.6). Take nu = uniform law on K: H_ent = log|K| = log kappa_n-log C, Cov = (s^2/(n+2))Id. So n log(sC^{1/n}) <= log kappa_n+(n/2)log(n+2)-1.2296n = (n-1)log S_n.   QED
### 6.3 The constant B
**Proposition 6.3.** Let mu be an even log-concave probability density on R^n with Cov(mu) = Id, e := (H_ent(gam_n)-H_ent(mu))/n. There is a coupling (X',Z) of mu and gam_n with E X'.Z = nB, B >= 1-.35 e.
Application in (5.5): mu = law of X' = X/s, X = R_1rho(theta)theta. X has the density proportional to exp(-|x|_K^2/2) [polar coordinates: r = rho(theta)R_1], which is log-concave and even; Cov(X) = E R_1^2 E_nu rho^2theta theta' = s^2Id by (1.1).
   Its entropy: the normalizing constant of exp(-|x|_K^2/2) is (2 pi)^{n/2}|K|/kappa_n = (2 pi)^{n/2}/C and E|X|_K^2 = n, so H_ent(X') = (n/2)log(2 pi)-log C+n/2-n log s = H_ent(gam_n)-n log(sC^{1/n}).  So e = log(sC^{1/n}).
Proof (l. 2385-2399 with own weights). Let mu be good and T, tau as above, X' := T(Z), M := E tau, D_0 := Id-M, B = E tr tau/n = 1-tr D_0/n.
 (a) 0 <= D_0 <= Id: tau >= 0, and v'Mv = E(T.v)(Z.v) <= 1 for unit v.
 (b) E(tau-Id)^2 >= 6D_0-2D_0^2. Write T(Z) = MZ+N(Z); N has Hermite degrees >= 3, E NN' = Id-M^2 = 2D_0-D_0^2, so E(tau-M)^2 = E(DN)(DN)' >= 3(2D_0-D_0^2) (spectral gap 3), and E(tau-Id)^2 = E(tau-M)^2+D_0^2.
 (c) ne = -E log det tau = tr D_0+E tr phi(tau),   phi(x) := x-1-log x.
 (d) For b >= 1 and i in {1,2} let H := (x^i-b^i)_+/i, U := (x^{2i+1}-b^{2i+1})_+/((2i+1)x). Lemma 6.1 with w = x^i1_{x>b}:  E tr(H^2-U/2)(tau) <= tr(E H(tau))^2.
     First family, i = 1: with N_- := (Id-tau)_+:  0 <= E H(tau) <= E(tau-Id)_+ = E N_- - D_0. So E N_- >= D_0 >= 0 and tr(E H)^2 <= tr(E N_- -D_0)^2 <= tr(E N_-)^2-tr D_0^2 <= E tr N_-^2-tr D_0^2.
     Second family, i = 2, lam = 6/5, t = 1/2: let J := H-lam(x-1), W := 1+t(x-1) > 0. E H = E J-lam D_0, so tr(E J)^2 = tr(E H)^2+2lam tr(E H . D_0)+lam^2tr D_0^2 >= tr(E H)^2+lam^2tr D_0^2 (E H >= 0, D_0 >= 0). The matrices (J^2/W, J; J, W)(tau)
     are >= 0, so are their means, and E W = Id-tD_0 <= Id; hence E(J^2/W)(tau) >= E J (E W)^{-1} E J >= (E J)^2. So tr(E H)^2 <= E tr(J^2/W)(tau)-lam^2tr D_0^2.
 (e) Weights (b, omega):  first family: (1.10,.0070970), (1.15,.0276661), (1.20,.0092189), (1.25,.0151073), (1.30,.0088128), (1.35,.0102719), (1.40,.0063512), (1.45,.0071013), (1.50,.0044272), (1.55,.0044563), (1.60,.0033289), (1.65,.0023614);
     second family: (1.05,.0418351), (1.10,.0004013).    c_0 := .33297;  cost := (1-x)_+^2 resp. J^2/W;  q_0 := phi+sum omega(H^2-U/2-cost);  B_0 := sum_1 omega+lam^2sum_2 omega = .1670207,  B_j := lam^2t^j sum_2 omega = .0608204 . 2^{-j} (j >= 1).
     The sum of (d) with these weights and (c):   ne >= tr D_0+E tr q_0(tau)+B_0 tr D_0^2.
     Scalar facts (check_transport.py, exact rationals and balls):  (e1) q_0(x) >= c_0(x-1)^2 for x >= 1;   (e2) 1/2-c_0-B_0 = 9.2e-6 >= 0, 1/(j+2) >= B_j for j >= 1.
     For 0 < x < 1, r := 1-x: H = U = 0, phi = sum_{j>=0} r^{j+2}/(j+2), J^2/W = lam^2r^2/(1-tr) = lam^2 sum_{j>=0} t^jr^{j+2}; so q_0 = (1/2-B_0)r^2+sum_{j>=1}(1/(j+2)-B_j)r^{j+2}. Therefore for all x > 0, with N_- = (1-x)_+,
        q_0(x) >= c_0(x-1)^2+(1/2-c_0-B_0)N_-^2+sum_{j=1}^{11}(1/(j+2)-B_j)N_-^{j+2}.
     E tr N_-^k >= tr(E N_-)^k >= tr D_0^k (convexity of the trace function; E N_- >= D_0 >= 0). With (b):
        ne >= tr D_0P(D_0),   P(d) := 1+6c_0+(1/2-3c_0)d+sum_{j=1}^{11}(1/(j+2)-B_j)d^{j+1}.
     (e3) P(d) > 20/7 on [0,1] (check_transport.py; the minimum is 2.86838 at d = .43, and 20/7 = 2.85714). So tr D_0/n <= .35 e.
 (f) The scalar inequality (e1) by hand at both ends: for 1 <= x <= 1.05 only the costs of the second family occur, and q_0-c_0r^2 >= r^2(1/2-r/3-.0608204-c_0) >= .0895 r^2 (r = x-1). For x >= 60: the terms of the first family are >= (x-b)^2-x^2/6 > 0;
     in the second family 0 <= J <= H and W >= x/2 >= 30, so H^2-U/2-J^2/W >= (29/30)(x^2-b^2)^2/4-x^4/10 >= .14x^4, and .0422364 . .14x^4 > c_0x^2. Between 1.05 and 60: 424 intervals in ball arithmetic.
 General mu: 6.4.   QED
### 6.4 Approximation
Let mu = e^{-U} be an even log-concave probability density. Let U_k be: the Moreau envelope of U with parameter 1/k (0 <= D^2 <= k), convolved with an even smooth mollifier of width 1/k, plus |x|^2/k. Then e^{-U_k}/∫e^{-U_k} is good, and entropy and second
moments converge to those of mu (dominated convergence: the envelopes increase to U, and e^{-U_1} has moments of all orders and an integrable U_1e^{-U_1}). This proves 6.2 for all nu. In 6.3 normalize the approximations by Cov^{-1/2} -> Id; they stay good.
B(mu) := sup over all couplings of E X'.Z/n = (1/(2n))(E|X'|^2+E|Z|^2-W_2(mu,gam_n)^2) is attained by the Brenier map and is continuous for W_2-convergence, which holds here. So B(mu) = lim B(mu_k) >= 1-.35 lim e(mu_k) = 1-.35 e.
### 6.5 The fourth cumulant
**Proposition 6.5** (l. 1411-1486). Let Y be an isotropic, even, log-concave random vector in R^n and cum_4 := E Y^{⊗4}-(dl_ijdl_kl+dl_ikdl_jl+dl_ildl_jk), dl = Kronecker delta. Then |cum_4|^2 <= 28.223 n.
Proof. (a) Position. By 6.4 we may assume that the law is good (fourth moments converge, and (e) has a strict margin). Step (a) of 6.2 with w(x) = x, H(x) = x-1 gives a linear image of the law whose map T has E tau = Id. Let S := Cov(T(Z)). Then
 S^{-1/2}T(Z) is Y up to a rotation, and |cum_4| is invariant under rotations; so let Y = S^{-1/2}T(Z). Put A := tau-Id (even, E A = 0, A >= -Id),
     B := ∫_0^1 P_rA dr,   P_r = Gaussian averaging with correlation r; P_r = r^d on the Hermite degree d, so B_d = A_d/(d+1) for d = 2, 4, ...;       M := E AB = E BA.      Hence M >= 0,  E A^2 >= 3M,  M >= 3E B^2.
 (b) A Stein kernel. Cov(f,g) = E∫_0^1 grad f . P_r grad g dr (degree by degree, d∫_0^1r^{d-1}dr = 1). With g = T_i, f = ph(T):  E T_iph(T) = E sum_j Tc_ij d_jph(T), Tc := (Id+B)tau; ph(T) = T_j gives S = E Tc = Id+M. For Y the same holds with
     Tc' := S^{-1/2} Tc S^{-1/2}, E Tc' = Id. The function ph = Y_jY_kY_l gives   cum_4 = L_ijkl+L_ikjl+L_iljk,   L_ijkl := E(Tc'_ij-dl_ij)(Y_kY_l-dl_kl).
     For fixed i, j:  sum_kl L_ijkl^2 = sup_{|Q|=1} (E(Tc'_ij-dl_ij)(Y'QY-tr Q))^2 <= E(Tc'_ij-dl_ij)^2 . sup Var(Y'QY) <= 8 E(Tc'_ij-dl_ij)^2 by Letwin's theorem. So |cum_4|^2 <= 9|L|^2 <= 72 E|Tc'-Id|^2.
 (c) Reduction to moments. m_pq := n^{-1}E tr(A^pB^q), z_2 := n^{-1}tr M^2.   Tc-S = X_0+R_0, X_0 := A+B (symmetric), R_0 := BA-M. In an eigenbasis of M (eigenvalues m_i >= 0) put l := (1+m_i)(1+m_j), k := .23, g(t) := 2kt/(k+2(1+k)t). For real a, b
        (a+b)^2/l <= a^2+2ab+(1+k)b^2 - a^2 k(l-1)/(k+(1+k)(l-1))        (the difference of the two sides is a positive semidefinite form in (a,b)),
     and k(l-1)/(k+(1+k)(l-1)) >= (g(m_i)+g(m_j))/2, because l-1 >= m_i+m_j and this function of l-1 is increasing and concave. Use a = (X_0)_ij, b = (R_0)_ij and sum. As X_0 is symmetric, the last term gives sum_i g(m_i)(E X_0^2)_ii, and E X_0^2 >= (16/3)M
     since (1+r)^2 >= 16r/3 for r = 1/(d+1) <= 1/3. tg(t) is convex; take its tangent at c = .06. With E tr X_0R_0 = E tr(A^2B+AB^2), E|R_0|^2 = E tr A^2B^2-tr M^2:
        n^{-1}E|Tc'-Id|^2 <= J := m_20+2m_11+m_02+2(m_21+m_12)+(1+k)(m_22-z_2)-(16/3)(g(c)m_11+cg'(c)(m_11-c)).
 (d) Constraints on the 13 numbers m_20, m_11, m_02, m_30, m_21, m_12, m_03, m_40, m_31, m_22, m_13, m_04, z_2.
     (H) The 6x6 moment matrix of the monomials 1, a, b, a^2, ab, b^2 is >= 0 (m_00 = 1, m_10 = m_01 = 0): m_pq are the moments of the probability measure that gives the pair (a_i,b_j) of eigenvalues of A and B the weight |u_i.v_j|^2/n (u_i, v_j eigenvectors),
         averaged over Z.
     (A) ( (1+m_20)/3-2m_20 , m_20-3m_11 ; . , m_11-3m_02 ) >= 0: the spectral gap 2 for pA+qB, p, q real, with the energies E|DA|^2 <= E tr tau^2/3 (last line of the proof of 6.1 for w = x), E<DA,DB> = E tr A(A-B), E|DB|^2 = E tr B(A-B)
         (the number operator maps B to A-B).
     (B) z_2 >= m_11^2.
     (C) ( m_11-3m_02 , m_12-3m_03 ; . , (4/3)(m_13-(5/2)m_04+z_2/6) ) >= 0: for real q and Bq := B-q Id,  E tr Bq^3(A-B) = E<D(Bq^3),DB> >= (3/4)E|D(Bq^2)|^2 >= (3/2)(E tr Bq^4-tr(E Bq^2)^2)  [divided differences: x^2+xy+y^2 >= (3/4)(x+y)^2; spectral
         gap 2]; with tr(E B^2)^2 <= tr M^2/9 this is a quadratic polynomial in q which is >= 0 for all q.
     (R_l), l = 1, 2:   (1+6m_20+4m_30+m_40)/5+l(1+3m_20+m_30)/2+l^2(1+m_20)/3-2((1+l)^2m_20+(1+l)m_30) >= 0:   Lemma 6.1 with w = x^2+lx, H = (1+l)t+t^2/2 (t = x-1), without the variance of A^2/2.
     (F) .48-m_20-2m_30-m_40 >= 0. For w = x((x-b)_++a) and Q := 2H^2-2(H-k_0t)^2/(1+c_0t)-G one has E tr Q(tau) <= 0: Lemma 6.1 and |E H(tau)|^2 = |E(H-k_0t)(tau)|^2 <= E tr((H-k_0t)^2/(1+c_0t))(tau), because E tau = Id (Cauchy-Schwarz as in 6.3(d)).
         For (lam,b,a,c_0,k_0) = (.3020,.6,.5,.7,.85), (2.2924,.8,.5,.7,.7), (1.1917,.8,.5,.85,.7), (.5800,1,.5,.85,.6):     .48+1.60967t-x^2t^2+sum lam Q(x) >= 0 for all x > 0       (exact root counting, part2_stein.py). Apply this to tau.
     All 13 numbers are <= 1 in absolute value: m_20 <= 1/5 by (A); m_40 <= .68 by (F) and a^4 <= a^2(1+a)^2+a^2 for a >= -1; m_04 <= m_40 (B is an average of A); Hoelder for the measure of (H); z_2 <= m_40/9.
 (e) J is affine in the 13 numbers. The program part2_stein.py finds multipliers for the constraints with a floating point solver, rounds them to rational numbers (matrices of the form RR' for (H), (A), (B), (C); numbers >= 0 for (R_1), (R_2), (F)) and
     verifies in exact rational arithmetic (the rational multipliers are stored in part2_stein_cert.json, so no solver is needed for the verification): J+sum (multiplier).(constraint) is an affine function of the 13 numbers whose constant term plus the sum of the absolute values of its coefficients is < 28.223/72 (value found: 72J <= 28.22293). So 72J < 28.223.   QED
### 6.6 The variance of |X|^2
**Proposition 6.6.** Let X be an even, isotropic, log-concave random vector in R^n. Then Var|X|^2 <= c_e n with c_e := 5.568 (rounded up from 4+28.223/18 = 5.56794...).
Proof. (a) Reduction. By 6.4 the law mu = e^{-U}dx of X may be assumed good and isotropic, al Id <= D^2U <= be Id (fourth moments converge, Var|X|^2 = E|X|^4-n^2, and the bound proved below does not depend on al, be). Var|X|^2 is invariant under rotations, so
 let X = Y be the vector of 6.5(a),(b). For all w in C_c^oo(R^n), with the random matrix Tc' of 6.5(b),
     (6.6.1)   E Y_iw(Y) = E sum_j Tc'_ij d_jw(Y),      E Tc' = Id,      E|Tc'-Id|^2 <= nJ,      72J < 28.223   (6.5(c),(e)).
 Tc' = S^{-1/2}(Id+B)tau S^{-1/2} is bounded, since tau and B are bounded for a good law.
 (b) The H^{-1} inequality (Barthe and Klartag, "Spectral gaps, symmetries and log-concave perturbations", Bull. Hellenic Math. Soc. 64 (2020), 1-31, arXiv:1907.01823, Prop. 10). Let H^1 := {w in L^2(mu) : grad w in L^2(mu)} and, for g in L^2(mu) with E g = 0, |g|_{-1} := sup{E gw : w in H^1, E|grad w|^2 <= 1}.
     Claim: if F is in H^1 and E d_iF = 0 for i = 1, ..., n, then Var F <= sum_i |d_iF|_{-1}^2.
     Let Lm w := Lap w-grad U.grad w (Lap = Laplacian of R^n here), so E v Lm w = -E grad v.grad w for v, w in C_c^oo. As R^n is complete and e^{-U} is smooth and positive, Lm is essentially self-adjoint on C_c^oo; denote the closure again by Lm. By D^2U >= al Id
     (Brascamp-Lieb) -Lm >= al on the functions with mean 0. So there is u in dom(Lm) with E u = 0 and -Lm u = F-E F. For w in C_c^oo, grad(Lm w) = Lm(grad w)-D^2U grad w gives Bochner's identity
          E(Lm w)^2 = E|D^2w|^2+E<D^2U grad w, grad w> >= E|D^2w|^2.
     C_c^oo is dense in dom(Lm) for the graph norm; applying the inequality to differences one sees that the second derivatives converge in L^2(mu). So u has second derivatives in L^2(mu), d_iu is in H^1, and E|D^2u|^2 <= E(Lm u)^2 = Var F. Therefore
          Var F = E(F-E F)(-Lm u) = E grad F.grad u = sum_i E d_iF d_iu <= sum_i |d_iF|_{-1}(E|grad d_iu|^2)^{1/2} <= (sum_i |d_iF|_{-1}^2)^{1/2}(E|D^2u|^2)^{1/2} <= (sum_i |d_iF|_{-1}^2)^{1/2}(Var F)^{1/2}.
 (c) Take F(x) = |x|^2; d_iF = 2x_i has mean 0. Both sides of (6.6.1) are continuous in w for the norm of H^1 (E Y_i^2 = 1, Tc' bounded), and C_c^oo is dense in H^1, so (6.6.1) holds for all w in H^1. By Cauchy-Schwarz E Y_iw(Y) <= (E sum_j Tc'_ij^2)^{1/2}(E|grad w(Y)|^2)^{1/2},
     i.e. |x_i|_{-1}^2 <= E sum_j Tc'_ij^2 (no symmetry of Tc' is needed). Hence
          Var|X|^2 <= 4 sum_i |x_i|_{-1}^2 <= 4 E|Tc'|^2 = 4(|E Tc'|^2+E|Tc'-E Tc'|^2) <= 4n(1+J) < (4+28.223/18)n < 5.568 n.   QED
Remark. Letwin's theorem with M = Id gives 8n for all isotropic log-concave laws; independent centred one-sided exponential variables attain 8n, but they are not even. For independent two-sided exponential variables Var|X|^2 = 5n.
**Corollary 6.7.** <rho^{n+4}> <= lam_n ((n+c_e)/(n+2)) s^4/C, and <D> <= lam_n ((n+c_e)/(n+2)) v^2/L on a box, lam_n = (n+1)/(n+3).   Proof. For X' as in (5.2), E|X'|^4 = (n(n+2)(n+3)C/((n+1)s^4))<rho^{n+4}> and E|X'|^4 = n^2+Var|X'|^2 <= n(n+c_e).   QED
 The constant c_e is used in exactly two places: in the upper bound of <D> (7.1), and in ONE scalar inequality with its own multiplier p_e (7.3), where s^4/C <= (u^2+v^2)<g>-u^2v^2<q>.
 WHY c_e MUST NOT BE PUT INTO THE 2x2 BLOCK (p_11, p_12, p_22) OF (5.2). The block uses Letwin's theorem for all forms alpha|x|^2+beta<B_0x,x> at once. Put R := |X'|^2, q := <B_0X',X'> (tr B_0 = 0, so E q = 0), b := tr B_0^2, and let Cv be the covariance
 matrix of (R,q). Letwin's theorem for all alpha, beta is the matrix inequality Cv <= diag(8n,8b), and this is what tr(P Cv) <= 8p_11n+8p_22b for all P = (p_ij) >= 0 needs. Proposition 6.6 bounds only one entry, Cv_11 <= c_en. A block with n+c_e in place of n+8 would need
 Cv <= diag(c_en,8b), and this does not follow. Example: for 0 < d <= c_eb let
      Cv_11 = c_en,   Cv_22 = 8b-d,   Cv_12 = ((8-c_e)nd)^{1/2}.
 This is a covariance matrix (det Cv = 8n(c_eb-d) >= 0); it satisfies Cv <= diag(8n,8b), because the difference has the diagonal entries (8-c_e)n, d >= 0 and the determinant 0; and Cv_11 <= c_en. So it satisfies everything that is proved. But diag(c_en,8b)-Cv has the
 diagonal entries 0, d and the off-diagonal entry -Cv_12, which is not 0, so it is not >= 0: with P = (1,ep)'(1,ep), 0 < ep < 2Cv_12/d, one gets tr(P Cv) = c_en+2ep Cv_12+ep^2(8b-d) > p_11c_en+8p_22b. (These are numbers that satisfy all proved inequalities, not the moments
 of a known body.) The block with the constant 8 together with the separate multiplier p_e uses exactly the two proved inequalities, Cv <= diag(8n,8b) and Cv_11 <= c_en.

----------------------------------------------------------------------------------------------------------------------------------------------------------------------
## 7. The test on a box
### 7.1 Box and constants
A box is given by rational numbers L <= C <= H, u <= s <= v and, optionally, an interval for iota. All constants are rational and rounded outward:
   r <= uL_0(L) <= min rho,   R >= vH_0(H) >= max rho;     il := 1/(Hv) <= iota <= ih := min(1, L^{-m/n}, H^{1/n})  (intersected with the given iota-interval);
   u^2/H <= <g> <= v^2/L;     u^4/(Hv^2) <= <D> <= Lam_c v^2/L,   Lam_c := lam_n(n+c)/(n+2), lam_n = (n+1)/(n+3)       [D = rho^{n+4}/v^2; Jensen; (5.2) for c = 8, Corollary 6.7 for c = c_e = 5.568].
   c = c_e is used if the certificate has the field "ce", otherwise c = 8.   Lam := Lam_8.
### 7.2 Empty boxes
The box contains no solution other than balls if one of the following holds:   il > ih (by (2.1)-(2.3));   a_0/L <= 1/n (by (2.4));   n >= 18 and uL^{1/n} > S_n^{(n-1)/n} (by (2.6));   r^m >= ih, or H_0(H) <= 1, or R^m <= il (by (2.5)).
### 7.3 The certificate
Data: a reference value i0; a grid kn_0 < ... < kn_N with kn_0 <= 1/R, kn_N >= 1/r; numbers a, q_0 >= 0; multipliers (all rational). X := f-i0, d := y-i0; U_k(x) := (v^2/L) F_k (on each segment: the value of F_k at the right end, or, with the field "ul", the linear majorant of 5.3.1).  Let E := B-Q-S with
   B from (3.5) (multipliers eta, H, b, y_1, psi, N),      S from (3.7) (la, ga, be >= 0, linear on each segment, possibly with jumps),  and
   Q := k_0+h_1X+k d+l t+a_1X^2+a_2Xd+a_3Xt-a_4d^2+a_5dt-a_6t^2-G_0Y^2 + 2Y(P_0+J_0g+P_1X+Q_dd+Q_tt+D_YD) + 2g(U_0X+U_dd+U_tt)+B_gg^2+b_gg + 2D(D_XX+D_dd+D_tt)+D_DD^2+2D_gDg+b_DD
        + W_1(q-1/H)+W_2(1/L-q)+W_3(g-u^2q)+W_4(v^2q-g)                                                                                    [range of <q>, and u^2 <= s^2 <= v^2;  W_i >= 0]
        + p_11(Lam((u^2+v^2)g-u^2v^2q)-rho^{n+4})-2p_12rho^{n+4}Y-p_22rho^{n+4}Y^2                                                          [(5.2), always with the constant 8;  (p_11 p_12; p_12 p_22) >= 0]
        + p_e(Lam_c((u^2+v^2)g-u^2v^2q)-rho^{n+4})                                                                                          [Corollary 6.7 resp. (5.2) with beta = 0;  p_e >= 0]
          (so E contains +p_e rho^{n+4}-p_e Lam_c((u^2+v^2)g-u^2v^2q); no contribution to S_j or Om)
        + sum_{k>=2} (U_k/D_k) V'B_kV,  V = (f,g,D)                                                                                        [(5.3a);  B_k >= 0]
        + sum_W w_W W(x) U_2(x)                                                                                                             [(5.3b);  w_W >= 0, W without D-term]
        + sum w W(x)min(x/xi,1/r)   [(5.4); on a segment either of the two terms of the minimum may be used]
        + sum w (transport term of (5.5))+sum w (parallel body term of (5.6))+sum w ((y-i0)^2-kc 1_{x<=kn_k})                               [w >= 0].
   Here G_0, P_0, J_0, P_1, ... are real numbers without sign condition unless stated; the functions g, D, q, rho^{n+4} are powers of x. So E is, for each x, a quadratic form in (1,d,t,Y).
   KAPPA AS A FIFTH VARIABLE [optional; multipliers "kap" and "ks", "l-", "l+", "g-", "g+"].   kap = iota-i0 is a constant function on the sphere, so <kap F> = kap <F> for every function F, and kap_1 <= kap <= kap_2 with kap_1 := il-i0, kap_2 := ih-i0.
     Add to Q, with real numbers k_1, k_k, k_X, k_g, k_D, k_d, k_t, k_Y without sign condition,
          Q_kap := k_1kap+k_kkap^2+2kap(k_XX+k_gg+k_DD+k_dd+k_tt+k_YY).      Its mean is   <Q_kap> = k_1kap+(k_k+2k_X+2k_d)kap^2+2k_gkap<g>+2k_Dkap<D>,
     because <X> = <d> = kap and <t> = <Y> = 0. This is an identity: nothing is lost, and there is no contribution of the degrees j >= 2.
     Add to S, with multipliers that are >= 0 and linear in x on every segment, the products
          (kap-kap_1)(kap_2-kap),   (x-y)(kap-kap_1),   (x-y)(kap_2-kap),   (y-1/R)(kap-kap_1),   (y-1/R)(kap_2-kap)      (names in this order: ks, l-, l+, g-, g+),     all >= 0.
     Then E is, for each x, a quadratic form in (1,d,t,Y,kap). The gain: Q may contain products of kap with functions of x that are not constant, and through the products in S the
     condition E >= 0 is in effect only required for kap_1 <= kap <= kap_2.
### 7.4 The mean of Q
Collect the identities of Section 4 and the inequalities of Section 5. For every solution in the box
   (7.1)   <Q> >= Om(iota,<g>,<D>) + S tr(S_jG_j)          (S = sum over even j >= 2),   where, in the basis (f,g,D),
     S_j[f,f] = a_1+a_2r_j+(a_3-tau_f)t_j-a_4r_j^2+a_5r_jt_j-a_6t_j^2 + v_Vr_j^2-v_Gt_jr_j,     S_j[f,g] = U_0+U_dr_j+(U_t-tau_g/2)t_j,    S_j[f,D] = D_X+D_dr_j+(D_t-tau_D/2)t_j,
     S_j[g,g] = B_g,  S_j[g,D] = D_g,  S_j[D,D] = D_D+v_D 1_{j=4};      for j = 2 add  -G_0+2(P_1+Q_dr_2+Q_tt_2)-4lam_n(v^4/L)p_22+v_Y  to [f,f] and D_Y to [f,D], and delete the row and column of g (g_2 = 0);
     add  sum_k lam_{k,j}B_k;   for each term w_W of (5.3b), W = al f+be g+const:  lam_{2,j}w_W al/2 to [f,D], lam_{2,j}w_W be/2 to [g,D];   for each term of (5.4), W = al f+be g+de D+const:  w r_jP_j(xi)(al, be/2, de/2) to ([f,f],[f,g],[f,D]);
     subtract, for each term w <W_1 M_xi W_2> >= 0 of (5.1):  w P_j(xi) (c_1c_2'+c_2c_1')/2, c_i = the coefficient vector of W_i in (f,g,D).
     Om = the same expression for the constant harmonics [X, d -> iota-i0;  t, Y -> 0;  g, D -> <g>, <D>;  r_0 = P_0 = lam_{k,0} = 1]:
       Om = k_0+(h_1+k)kap+(a_1+a_2-a_4)kap^2+2(U_0+U_d)<g>kap+B_g<g>^2+b_g<g>+2(D_X+D_d)<D>kap+D_D<D>^2+2D_g<D><g>+b_D<D>+sum_k W'B_kW|_{W=(iota,<g>,<D>)}+sum w_W<W><D>+sum w<W>iota-sum w<W_1><W_2>-v_VV_1-v_GG_1-v_YY_1-v_DQ_D+<Q_kap>,
       kap = iota-i0,  <Q_kap> as in 7.3.
   Reasons: tau_f, tau_g, tau_D >= 0 multiply <ft>, <gt>, <Dt> >= 0 (3.6), which are subtracted; v_V, v_G, v_Y >= 0 multiply the a-priori bounds of (5.8) (resp. a bound V_1 already proved by a V-mode certificate); v_D >= 0 multiplies Q_D-|Pi_4D|^2 >= 0 (5.9); the W_i-terms, the p_e-term, the transport, parallel body and
   cap terms have mean >= 0 and are dropped; the p-term has mean >= -4p_22lam_n(v^4/L)|f_2|^2 by (5.2) and s^4/C <= (u^2+v^2)<g>-u^2v^2<q>, s^4/C <= v^4/L.
### 7.5 Conditions
   (C1) signs: all multipliers listed with ">= 0" are >= 0, the matrices B_k and (p_ij) are positive semidefinite, and (G) of (3.5) holds at the four vertices on every segment.
   (C2) S_j-q_0e_fe_f' >= 0 for all even j >= 2.
   (C3) Om >= a on the product of the three intervals of 7.1 for (iota,<g>,<D>):  Om-a-sum (nonnegative numbers) . (products of two of the forms 1, iota-il, ih-iota, <g>-u^2/H, v^2/L-<g>, <D>-Dlo, Dhi-<D>) is a positive semidefinite
        quadratic form in (1,kap,<g>,<D>).
   (C4) E >= 0 for all x in [1/R,1/r] and all real d, t, Y (and all real kap, if the fifth variable is used).
**Proposition 7.1.** If (C1)-(C4) hold, every solution in the box satisfies   a+q_0 S|f_j|^2 = a+q_0(<f^2>-iota^2) <= 0.   In particular, if a > 0 there is no solution in the box.
Proof. Insert the values of d, t, Y, kap that belong to the solution. <B> <= 0 by (3.5); <S> >= 0 by (3.7), and the products with kap are >= 0 at every point. So 0 <= <E> <= -<Q> <= -Om-S tr(S_jG_j) <= -a-q_0S|f_j|^2, using G_j >= 0.   QED
### 7.6 How the conditions are verified
   (C1), (C3): exact rational LDL^T. (C2): exact for j <= 60. For j >= 62: |r_j| <= |r_62|, |t_j| <= |t_62| (Section 4, n >= 7), |P_j(xi)| <= the bound of Section 4 with N = 31; the terms lam_{k,j}B_k, v_V, v_G are >= 0 and dropped; in V-mode (8.1) q_0r_j^2 <= q_0r_62^2. So S_j-q_0e_fe_f' differs from its limit
   j -> oo by a matrix whose entries are bounded; the sums of the absolute bounds are subtracted on the diagonal (2|ab| <= a^2+b^2), and the resulting single matrix is tested.
   (C4): on a segment all coefficients are Laurent polynomials in x. After the congruence diag(x^{n+4},1,1,x^{(n+5)/2}) [integer part of the exponent] for the order (1,d,t,Y) the matrix 2E is a polynomial in x of degree <= 2n+11. With the fifth variable the matrix is 5x5 (order (1,d,t,Y,kap), fifth factor 1), of the same degree. With x = (x_0+x_1z)/(1+z), z >= 0, it becomes
   (1+z)^{-deg} sum_k M_kz^k; all M_k are shown to be positive definite (Sylvester's criterion for 4x4, positive pivots of LDL^T for 5x5, in ball arithmetic with 160 bits; the entries are balls around exact rationals); otherwise the segment is bisected. Positivity of all M_k implies E > 0 on the segment.

### 7.7 The extended test   [optional; fields "xf", "xm", "BE", "phi"]
Let E_1, ..., E_M be further functions on the sphere, each a function of x of one of the types
   (st)  E = th(x)f,  th continuous, th = 1 for x <= kn_i, th = 0 for x >= kn_j, affine between (i < j):      0 <= E <= f,      0 <= <E> <= iota;
   (pw)  E = D_k = rho^{n+2k}/v^{2k-2}, k >= 3:      u^{2k}/(Hv^{2k-2}) <= <D_k> <= max_x U_k(x).
         [<D_k> = E_nu rho^{2k}/(Cv^{2k-2}) >= (E_nu rho^2)^k/(Cv^{2k-2}) = s^{2k}/(Cv^{2k-2}) by Jensen;   <D_k> = <K_kD_k> <= max U_k, because the kernel of K_k has row integrals 1.]
Everything in 7.3-7.6 stays valid with the following changes.
   (i) THE VECTOR V = (f,g,D,E_1,...,E_M) replaces (f,g,D). G_j is the Gram matrix of the degree j parts of V (for j = 2 without g, as g_2 = 0), S_j has 3+M rows, and Om is a quadratic form in (1,kap,<g>,<D>,<E_1>,...,<E_M>). In (C3) the linear forms <E_a>-(lower bound),
       (upper bound)-<E_a> with the bounds above are added to the list.
   (ii) PRODUCT IDENTITIES. For F in {1, X, g, D, d, t, Y, kap, phi, E_b}:   <E_aF> = <E_a><F>+S<E_{a,j},F_j>,   where these functions have the means 1, kap, <g>, <D>, kap, 0, 0, kap, <D>-D_c, <E_b>, and the degree j parts (j >= 2)
       0, f_j, g_j, D_j, r_jf_j, t_jf_j, f_2 1_{j=2}, 0, lam_{2,j}D_j, E_{b,j}. So with arbitrary real multipliers the terms
            sum_a [ ee E_a^2+e1 E_a+2E_a(eX X+eG g+eD D+ed d+et t+eY Y+ek kap+ep phi+sum_{b<a} x_b E_b) ]                                      (the names are those of the field "xm"[a])
       may be added to Q; their means are added to Om and to S_j:   Om: ee<E_a>^2+e1<E_a>+2<E_a>[(eX+ed+ek)kap+eG<g>+eD<D>+ep(<D>-D_c)+sum_b x_b<E_b>];
            S_j: [E_a,E_a] ee,   [f,E_a] eX+ed r_j+et t_j+eY 1_{j=2},   [g,E_a] eG,   [D,E_a] eD+ep lam_{2,j},   [E_a,E_b] x_b.
   (iii) KERNELS. The proof of (5.3a) uses nothing about the components of V. So the terms with B_k, k >= 2, become (U_k/D_k)V'B_kV with matrices B_k >= 0 of size 3+M (field "BE"); Om gets <V>'B_k<V>, S_j gets lam_{k,j}B_k. In (5.1) and (5.3b) also W = E_a and, for
       type (st), W = f-E_a >= 0 are allowed.
   (iv) K_2D AS A SIXTH VARIABLE (field "phi"). Let D_c be a rational constant. phi := K_2D-D_c is a function on the sphere with mean <D>-D_c and degree j parts lam_{2,j}D_j (= 0 for j >= 6). As in (ii), with arbitrary real multipliers,
            2phi(p1+pX X+pG g+pD D+pd d+pt t+pY Y+pk kap)-pp phi^2        may be added to Q;   with Dt := <D>-D_c the means are
            Om: 2Dt(p1+(pX+pd+pk)kap+pG<g>+pD<D>)-pp Dt^2;     S_j: [f,D] lam_{2,j}(pX+pd r_j+pt t_j+pY 1_{j=2}),   [g,D] lam_{2,j}pG,   [D,D] 2lam_{2,j}pD-pp lam_{2,j}^2.
       By (5.3) 0 <= D_c+phi = K_2D <= U_2(x) (constant on the segments; "ul" is not allowed together with "phi"). So the products U_2-D_c-phi, D_c+phi, (U_2-D_c-phi)(D_c+phi) (names pu, pl, pq), with multipliers >= 0 that are affine on every segment, may be added to S.
       Finally, for a matrix B' >= 0 (field "BP") the term ((D_c+phi)/D)V'B'V may be added to Q:   <(K_2D/D)V'B'V> >= <V'B'K_2V> = <V>'B'<V>+S lam_{2,j}tr(B'G_j).   This is the first inequality in the proof of (5.3a), before K_2D is replaced by U_2. The term is affine in phi.
   (v) THE MATRIX. For each x, E is a quadratic form in (1,d,t,Y,kap) or, with phi, in (1,d,t,Y,kap,phi), and (C4) requires E >= 0 for all real values of these variables. In 7.6 the congruence is diag(x^{n+2k*},1,1,x^{[(n+5)/2]},1,x^{2k*-4}), k* := max(2, all k of type (pw)); the degree
       is <= 2(n+2k*)+3; positivity of the 6x6 coefficient matrices is shown by positive pivots of LDL^T. In the tail j >= 62 the entries ed r_j+et t_j are bounded like the other terms with r_j, t_j; the matrices lam_{k,j}B_k are >= 0 and dropped, and lam_{2,j} = 0.
Proposition 7.1 and its proof are unchanged: all added terms of Q are identities or inequalities for the means, all added terms of S are >= 0 at every point.

## 8. Variants of the test
(8.1) V-MODE. Replace (C2) by S_j-q_0r_j^2e_fe_f' >= 0. Then a+q_0<(y-iota)^2> <= 0. If a > 0 the box is excluded; if a < 0 < q_0, then V_1 := -a/q_0 is a proved bound of <(y-iota)^2> on the box and on every sub-box. It is used in (5.7)(V) and as a constraint
   (multiplier v_V) in later certificates for this box or its sub-boxes. No circularity: a certificate that uses V_1 names the certificates that prove it, their boxes contain its box, and they are verified first (recursively).
(8.2) G-MODE. Let (C4) hold for E-q_0G instead of E, G(x) := (f-1)^2 on segments with f <= 2, G := m^2rho^n(1-x)^2/2 on segments with x <= 1; let (C2) hold with q_0 = 0. Then a+q_0<f log f-f+1> <= 0.
   Proof. f log f-f+1 <= (f-1)^2 because log f <= f-1. For rho = e^c >= 1, z := mc: f log f-f+1 = e^z(z-1+e^{-z}) <= e^zz^2/2, and rho^n(1-x)^2 = e^{(m-1)c}(e^c-1)^2 >= e^{(m-1)c}c^2e^c = e^zz^2/m^2.   So G >= f log f-f+1.   QED
(8.3) IOTA AS A THIRD PARAMETER. A leaf may carry an interval [i_1,i_2] for iota; then il, ih are replaced by max(il,i_1), min(ih,i_2) in (C3), (5.7), (5.8) and in kap_1, kap_2 of 7.3.

## 9. The local criterion (box around the ball C = s = 1)
### 9.1 Normalization and a contraction
Let rho_o := iota^{-1/m}rho, h_o := iota^{-1/m}h, f_o := f/iota, z := F f_o = y/iota, c := h_oz = iota^{-n/m} >= 1, X_o := f_o-1 (<X_o> = 0), V := <X_o^2>, t_o := Lap z, x_o = 1/rho_o. K_o is still in the position (N1).
**Proposition 9.1** (Prop. "contract", l. 309-333). Let L < 1 < H, L <= rho_o, h_o <= H, |t_o|^2 <= T^2V, |Pi_2f_o|^2 <= del_2V. Put D_m(v) := 1/(v+...+v^m), P_m(v) := ∫_1^v(1-u^m)_+u^{-2}du, A_0 := D_m(H), J := -P_m(L)/(1-L^m), l := (D_m(L)-A_0)/J,
   Gam := |r_6|+(|r_2|-|r_6|)del_2. If Gam+H^2JT^2/(4l) < A_0, then K is a ball.
Proof. (i) 1-x_o = D_m(rho_o)X_o. For L <= v < 1: P_m(v)/(v^m-1) is the mean of the decreasing function (1-u^m)/(mu^{m+1}) with weight mu^{m-1} on [v,1], so it is <= J. (1-1/v-A_0(v^m-1))/P_m(v) is the mean of k(u) = (1-mA_0u^{m+1})/(1-u^m) with weight (1-u^m)/u^2;
      k' has the sign of 1-A_0u(m+1-u^m) > 0 (u(m+1-u^m) <= m, A_0 < 1/m); so it is >= its value l at v = L. With P := P_m(rho_o) (= 0 where rho_o >= 1, and there D_m(rho_o) >= A_0):  P^2 <= J X_oP,  X_o(1-x_o) >= A_0X_o^2+l X_oP.
  (ii) <X_oz> = S r_j|X_{o,j}|^2 >= -Gam V, since r_4 > 0, |r_j| <= |r_6| for j >= 6, r_2 < 0.
  (iii) w := cx_o-z >= 0 (h_o >= rho_o); the contact inequality for (x_o,z/c) and z >= c/H give w <= H grad x_o.grad z. grad P = -(1-f_o)_+grad x_o. So
        c<X_o(1-x_o)>+<X_oz> = -<X_ow> <= <(1-f_o)_+w> <= H<(1-f_o)_+grad x_o.grad z> = -H<grad P.grad z> = H<Pt_o>.
  (iv) c >= 1:  (A_0-Gam)V+(l/J)|P|^2 <= H<Pt_o> <= (l/J)|P|^2+H^2J|t_o|^2/(4l).  So (A_0-Gam-H^2JT^2/(4l))V <= 0 and V = 0.   QED
Bounds for del_2 and T. Let V <= V_0. With p_0 := (n+2)/m in (1,2], 0 <= f_o^{p_0}-1-p_0X_o <= (p_0-1)X_o^2 (tangent at 1 to the concave function f^{p_0-1}), and Pi_2 f_o^{p_0} = 0; the reproducing kernel of degree 2 has the norm (m(n+2)/2)^{1/2}. So
   |Pi_2f_o|^2 <= (m(n+2)/2)(1-1/p_0)^2V^2 = (9m/(2(n+2)))V^2,  i.e. del_2 := 9mV_0/(2(n+2)).   And |t_o|^2 = S t_j^2|X_{o,j}|^2 <= (t_4^2+(2n/m)^2del_2)V =: T^2V (|t_j| decreases, t_2 = 2n/m).
### 9.2 Bounds for the radii
Let e be a unit vector, T := |u.e|, k >= 1, M_i := prod_{l<i}(m+2l)/(n+2l) = <(1-T^2)^i>, Phi := T^{2k}/<T^{2k}>. F Phi = (1-T^2)^k/M_k, F is self-adjoint, so <Phi z>-1 = <f_o(F Phi-1)>.
   VARIANCE FORM: if V <= V_0, then |<Phi z>-1| <= eps := (V_0(M_{2k}/M_k^2-1))^{1/2}; put eps_- = eps_+ := eps.
   ENTROPY FORM: if <f_olog f_o> <= H_f, then 1-eps_- <= <Phi z> <= 1+eps_+, eps_- := (2V_kH_f)^{1/2}+H_f/3, eps_+ := (2V_kH_f)^{1/2}+(1/M_k-1)H_f/3, V_k := M_{2k}/M_k^2-1.   [For <Y> = 0, Y <= M, Var Y <= V_k and 0 < la < 3/M:
       <f_oY> <= (H_f+log<e^{laY}>)/la (Gibbs), log<e^{laY}> <= la^2V_k/(2(1-laM/3)) (Bernstein); the infimum over la is (2V_kH_f)^{1/2}+MH_f/3. Use Y = ±(F Phi-1), with M = 1/M_k-1 for +, M = 1 for -.]
   LONG AXIS: let R_o := max rho_o = rho_o(e). h_o(u) >= R_o T, so z <= (c/R_o)/T and 1-eps_- <= (c/R_o)<T^{2k-1}>/<T^{2k}> <= (c/R_o)((n+2k-2)/(2k-1))^{1/2} (Cauchy-Schwarz, <T^{2k}>/<T^{2k-2}> = (2k-1)/(n+2k-2)). So
        c/R_o > B_a   if   (1-eps_-)((2k-1)/(n+2k-2))^{1/2} > B_a.
   SHORT AXIS: let r_o := min rho_o = h_o(e) and suppose r_o <= cL_r. K_o/c lies in the ball of radius 1/B_a and in the slab |z.e| <= L_r. The support function of the intersection is g_s(T^2), g_s(tau) = 1/B_a for tau <= B_a^2L_r^2 and
        = L_rtau^{1/2}+((B_a^{-2}-L_r^2)(1-tau))^{1/2} for larger tau; g_s is concave. So z = c/h_o >= 1/g_s(T^2), and by Jensen (twice) <Phi z> >= 1/g_s(<Phi T^2>), <Phi T^2> = (2k+1)/(n+2k). Hence r_o/c > L_r if (2k+1)/(n+2k) > B_a^2L_r^2 and
        1/g_s((2k+1)/(n+2k)) > 1+eps_+.
   Consequence: L_r <= r_o and rho_o, h_o <= R_o < c/B_a <= il^{-n/m}/B_a =: H_o.
### 9.3 The criterion
   n <= 26: Proposition 7.1 with a < 0 < q_0 gives V = (<f^2>-iota^2)/iota^2 <= V_0 := -a/(q_0il^2). Then 9.2 (variance form) and Proposition 9.1 with L = L_r, H = H_o.
   n >= 27: (8.2) gives <f log f-f+1> <= -a/q_0, and f log f-f+1 has the mean iota H_f+(iota log iota-iota+1) >= iota H_f, so H_f <= -a/(q_0il). Then 9.2 (entropy form); f_o <= F_m := H_o^m; since (f-1)^2/(f log f-f+1) increases in f > 0,
        V <= V_0 := H_f(F_m-1)^2/(F_mlog F_m-F_m+1); then Proposition 9.1.
   BOOTSTRAP: if the bound of a pass is not small enough, 9.2 gives better radii for the next pass on the same box: R <- min(R,1/(il B_a)) [rho = iota^{1/m}rho_o < iota^{1/m}c/B_a = 1/(iota B_a)] and r <- max(r,L_r) [rho >= iota^{1/m}cL_r = L_r/iota >= L_r].

## 10. The cover, and what "THEOREM n=..: OK" means
Root rectangle: rational numbers C_lo < 1 < C_hi, s_lo < s_hi with   H_0(C_lo) <= 1,   s_hi L_0(C_lo) >= 1,   C_hi^{-1/n} >= s_lo,   and   (al) L_0(C_hi) >= 1,   or   (be) 25 <= n <= 40 and C_hi >= C_max(n),
        C_max(n) := 1.40 for n = 25, 26;   1.39 for 27 <= n <= 40.
**Lemma 10.1.** A solution with (C,s) outside [C_lo,C_hi] x [s_lo,s_hi] is a ball.
Proof. C < C_lo: H_0(C) <= H_0(C_lo) <= 1, so max rho <= s; by (2.5) K is a ball.   C >= C_lo, s > s_hi: min rho >= sL_0(C) > s_hiL_0(C_lo) >= 1 >= iota^{1/m}, impossible because min rho^m <= iota.   s < s_lo, C <= C_hi: (2.1) and (2.2) give 1/(Cs) <= C^{-m/n}, i.e.
   s >= C^{-1/n} >= C_hi^{-1/n} >= s_lo, impossible.   C > C_hi, case (al): s >= C^{-1/n} and L_0(C) >= L_0(C_hi) >= 1, so min rho^m >= s^m >= C^{-m/n} >= iota by (2.2); then rho is constant.   C > C_hi, case (be): Lemma 10.2.   QED
**Lemma 10.2** (large C; l. 2203-2252). Let 25 <= n <= 40. A solution in the position (N1), (N2) with C >= C_max(n) is a ball.
Proof. Suppose that rho is not constant. Use the normalization of (5.8): rho_o = iota^{-1/m}rho, h_o = iota^{-1/m}h, <f_o> = <rho_o^m> = 1, z = F f_o, c := h_oz = iota^{-n/m}, A' = <rho_o^n> = c/C, s' = iota^{-1/m}s; x_o := 1/rho_o, r_o := min rho_o.
  (i) Ranges: A' >= 1 by Jensen; A' <= s' by (2.1); s'^n/A' = (sC^{1/n})^n <= S_n^{n-1} by (2.6), which holds for every n, so s'^{n-1} <= s'^n/A' <= S_n^{n-1}, i.e. s' <= S_n. Since rho_o is not constant and <rho_o^m> = 1, r_o < 1; and r_o >= s'L_0(C) >= s'L_0(C_max).
  (ii) With V_z := <(z-1)^2>, G_z := <|grad z|^2>:      1 <= (1+V_z)/c+( (r_o^{-2}-1)(G_z+V_z) )^{1/2}.
       The contact inequality (3.1) for the pair (x_o,z/c) is grad x_o . grad z >= x_oz-z^2/c. Let b := <x_o>; b >= 1 by Jensen, since x_o = f_o^{-1/m}. As <x_oz> = b+<(x_o-b)(z-1)> and <z^2> = 1+V_z,
         b <= (1+V_z)/c+<grad x_o . grad z-(x_o-b)(z-1)> <= (1+V_z)/c+<|grad x_o|^2+(x_o-b)^2>^{1/2} (G_z+V_z)^{1/2},
       and <|grad x_o|^2+(x_o-b)^2> = <|grad x_o|^2+x_o^2>-b^2 <= r_o^{-2}-b^2 by (3.2). Replace b by 1 on both sides.
  (iii) c = CA' >= C_maxA', and by (5.8*) G_z <= G(A',s'), V_z <= V(A',s'). So with r_1 := s'L_0(C_max) < 1
         1 <= (1+V(A',s'))/(C_maxA')+( (r_1^{-2}-1)(G(A',s')+V(A',s')) )^{1/2},      1 <= A' <= s' <= S_n.                                                                     (10.1)
  (iv) (10.1) is false on the whole triangle 1 <= A' <= s' <= S_n. This is checked by part3_largeC_27_89.py in ball arithmetic for every n = 25, ..., 40: the triangle is covered by rectangles [A_1,A_2] x [s_1,s_2]; a rectangle is settled if A_1 > s_2, or if
       s_1L_0(C_max) > 1, or if the right side of (10.1), with G, V taken at (A_2,s_2), A' = A_1 in the first denominator and s' = s_1 in r_1, is < 1; otherwise it is bisected.   QED
The program check_cover.py reads a list of leaves. It verifies in exact arithmetic
   (1) the inequalities for the root rectangle, with (al) or (be);   (2) that the closed boxes [L,H] x [u,v] x [i_1,i_2] of the leaves cover root rectangle x [0,2] (recall 0 < iota <= 1);
   (3) for every leaf one of:  "empty": 7.2;    "sdp": the box is empty by 7.2, or Proposition 7.1 (or 8.1) with a > 0, after recursive verification of the V-mode certificates it refers to;
       "ball": one or more passes with a < 0 < q_0 on the whole box, all of the same kind (variance or entropy), improved radii only with the justification 9.2 from the previous pass; then the criterion 9.3.
It prints "THEOREM n=..: OK" only if (1), (2) and (3) hold for all leaves. The leaves of one dimension may be distributed over several processes; then every process tests (1) and (2) with all leaves and (3) for its own range of leaves, the ranges are
disjoint and exhaust all leaves, and the output is OK only if every process succeeds.
**Theorem 10.3.** If check_cover.py prints "THEOREM n=N: OK" (and python-flint computes correctly), then every solution in dimension N in the position (N1), (N2) is a ball, i.e. the theorem at the top holds for n = N.
   This output was obtained for every N = 14, ..., 40 (Section 13).
Proof. Let K be a solution that is not a ball. By Lemma 10.1 its (C,s) lies in the root rectangle, and iota in (0,1]; so (C,s,iota) lies in some leaf. "empty" and "sdp" are impossible, "ball" says that K is a ball.   QED

## 11. Theorems used from outside
For all n:   Brunn-Minkowski (2.4);  Blaschke-Santalo inequality in R^n (2.3);  Funk-Hecke formula and completeness of spherical harmonics;  Rodrigues' formula (only for the multipliers in (5.3));
             B. Letwin, arXiv:2607.24164, Theorem 1.2: Var<MX,X> <= 8 tr M^2 for isotropic log-concave X and symmetric M (5.2), and also in (5.8);  log-concavity of exp(-|x|_K) (elementary).
n >= 18:     additionally the entropy bound (2.6) = Proposition 6.2 (in 7.2; and for n >= 25, together with (5.8), in Lemma 10.2), proved in Section 6 from: existence, uniqueness and regularity of the Brenier map (Brenier; Caffarelli; Cordero-Erausquin and Figalli), Caffarelli's contraction theorem,
             Gaussian Poincare inequality with Hermite degrees, Brouwer's fixed point theorem; the idea of the weighted inequality is due to Kipp and Milman, arXiv:2611.41211.
Large family set (certificates from n = 20 on, as far as they contain "tr", "pb", "cap", "V1", "vV", "vG", "vY", "vD", "ce"; the fifth variable kap and the extended test 7.7 need no further theorem):   transport: the same theorems (6.3);   parallel bodies: Jacobian of the map normal -> direction, Bochner's formula;
             fourth cumulant ("vD", (5.9)): Proposition 6.5 = Prop. "fourth" of the paper, proved in 6.5 from Letwin's theorem, Gaussian transport (6.1, position E tau = Id) and a rational certificate for a moment problem (part2_stein.py);
             constant c_e = 5.568 ("ce", Corollary 6.7): Proposition 6.6, proved in 6.6 from 6.5 (so it depends on everything 6.5 depends on), the H^{-1} inequality of Barthe and Klartag (arXiv:1907.01823, Prop. 10; proof in 6.6(b)),
             essential self-adjointness of the weighted Laplacian and the Brascamp-Lieb spectral gap;
             caps: Levy's isoperimetric inequality on the sphere, one-dimensional Prekopa theorem (log-concavity of the cap function);   entropy form of the local criterion: Gibbs' variational principle, Bernstein's moment inequality.
Not used:    the paper's certificates or tables; any result on the balanced position; the slicing theorem.
Elementary facts on convex bodies as in the text for n = 3, 4: a.e. differentiability, support points, approximation by smooth bodies with positive curvature.

## 12. Correspondence with the code (folder ../n014_n064/checker1; check_transport.py is in code/)
The programs part2_entropy.py, part2_stein.py (with part2_stein_cert.json) and part3_largeC_27_89.py (it imports part3_largeC_90_247.py) are one level higher, in the folder code_deep_check_N112_A/.

| text | code |
|---|---|
| (2.4): a_0, L_0, H_0; (2.6): S_n | rig.a0, rig.L0_low (rounded down), rig.H0_up (rounded up), rig.Sn_up |
| 5.3.1: majorant F_k | rig.phi_cells, rig.Fk_up; linear majorants ("ul"): rig.Fk_lin (descriptions at the end of 5.3.1) |
| Section 4: r_j, P_j(xi), tail bound | rig.rj, rig.Pj, rig.P_tail |
| (5.5) k, beta, L_* on the segments | rig.transport_const |
| (5.6) y_0, Psi, coefficients | rig.parallel_const (P = "P0low", al = "alpha") |
| (5.7) cap measure, Phi, kc | rig.capC (incomplete beta function in ball arithmetic), rig._cap_phi (lower Riemann sum with 30 steps; psi decreases, C increases), rig.cap_kappa (checks (M) or (V) for the given b_1; returns 0 otherwise) |
| (5.8) | rig._pair_ok, rig._gb_const, rig.apriori -> (V_1, G_1, Y_1) |
| (5.9): Q_D | rig.D4_bound (rounded up); constant 28.223 of 6.5: part2_stein.py |
| 7.1, 7.2 | verify_cov.box_constants |
| 7.3-7.6 | verify_cov.verify; "p" = multipliers (names as in 7.3: k0,h1,k,l,a1..a6,G,P0,J,P,Qd,Qt,U0,Ud,Ut,Bg,bg,DX,Dd,Dt,DD,Dg,bD,DY,W1..W4,p11,p12,p22,tau,taug,tauD), "Bk" (k >= 3), "wu", "lat", "zl", "tr", "pb", "cap", "sg" (C3), "vV", "vG", "vY", "vD" |
| 6.6, 6.7, p_e in 7.3 | "ce" (default 8; the only other value accepted is 5.568; it enters the upper bound of <D> in verify_cov.box_constants and the p_e-term), "pe" = p_e (default 0); the matrix (p11,p12,p22) always uses the constant 8, for the reason given after Corollary 6.7 |
| 7.7: extended test | "xf", "xm", "BE", "phi" (with "Dc" and "BP"); 6x6 test: verify_cov.posdefn; names a-, a+, b-, ... in "sg": lower and upper bounds of <E_a>; e0, e1, ... and r0, r1, ... in "lat", "wu": E_a and f-E_a |
| 7.3: fifth variable | "kap" = (k1, kk, kX, kG, kD, kd, kt, kY) = (k_1, k_k, k_X, k_g, k_D, k_d, k_t, k_Y); "ks", "l-", "l+", "g-", "g+": 2N values each (left and right end of every segment); 5x5 test: verify_cov.posdef5 |
| 8.1, 8.2, 8.3 | flags "vm", "gm" (the branch x <= 1 of G is enforced), field "iota"; recursion: check_cover.bound |
| 9.1, 9.2 | local.contraction; local.axes, local.axes_entropy, local.eps_entropy; 9.3: local.local_ok, local.local_ok_entropy |
| 10 | check_cover.covered, check_cover.main; C_max(n): rig.CMAX; Lemma 10.2(iv): part3_largeC_27_89.py (arguments "25 26 140" for n = 25, 26, and "27 40") |
| scalar inequalities of 6.2 (T3), (T4) | part2_entropy.py |
| scalar inequalities of 6.3 (e1)-(e3) | check_transport.py (weights of 6.3(e) as exact decimals) |
Remarks for a reader of the code. (1) A constant weight N(x) = M (older certificates) is allowed; then the four vertex conditions coincide. (2) In (5.8) every admissible pair satisfies lam >= xi^2 > 0 (compare the coefficients of rho^n), so A' may be replaced by its upper
bound A_o. (3) Terms with lam_{k,j} for j >= 62 (possible when 2k > 60) are omitted in the tail test; they are positive semidefinite, so this is on the safe side. (4) If no cell of rig.Fk_up has a width >= 1/(vx), the first cell is used; then no direction with this x exists.

## 13. The dimensions n = 14, ..., 40: counts, results, and which inequalities are used
Every certificate uses (3.1)-(3.7), Section 4, (5.1), (5.2) and (5.3); the box around the ball uses Section 9. All other inequalities are optional. A certificate uses one of them exactly if it contains the corresponding name (with a non-empty list or a non-zero number):
| name in the certificate | inequality |
|---|---|
| "N" (n <= 18: a constant "M" instead) | weight N(x) in (3.5) |
| "Bk" | kernels K_k with k >= 3, (5.3) |
| "ul" | linear majorants of F_k, 5.3.1 |
| "tr" | transport (5.5), with 6.3 |
| "pb" | parallel bodies (5.6) |
| "cap" | caps (5.7) |
| "V1" with "V1ap"; "vV", "vG", "vY" | a-priori bounds (5.8) |
| "vD" | fourth cumulant (5.9), with 6.5 |
| "ce", "pe" | constant c_e = 5.568 for M = Id, 6.6 and Corollary 6.7 (6.6 needs 6.5) |
| "kap", "ks" | iota-i0 as fifth variable, 7.3 |
| "xf", "xm", "BE" | extended test, 7.7 |
| "iota" | iota-intervals (8.3) |
| "vm"; "pre" | V-mode (8.1); use of bounds proved by the auxiliary V-mode certificates |
| "gm" | G-mode (8.2) and the entropy form of 9.2, 9.3 |
| leaf of type "empty" or "sdp", n >= 18 | may use the entropy bound (2.6) |
The names "zl", "phi", "l-", "l+", "g-", "g+", "mu" are implemented in the verifier but occur in no certificate.

For every n the output of the check was "root ok True", "cover True", and "THEOREM n=..: OK".
| n | leaves = sdp + ball + empty | auxiliary V-mode certificates | radial segments checked | smallest a of the sdp leaves | optional inequalities that occur |
|---|---|---|---|---|---|
| 14 | 147 = 74 + 1 + 72 | 0 | 1,056 | .0035 | none |
| 15 | 116 = 69 + 1 + 46 | 0 | 998 | .000265 | none |
| 16 | 174 = 99 + 1 + 74 | 0 | 1,406 | .00013 | none |
| 17 | 178 = 114 + 1 + 63 | 0 | 1,646 | .000155 | none |
| 18 | 263 = 198 + 1 + 64 | 0 | 566 (*) | .000154 | (2.6) |
| 19 | 379 = 106 + 1 + 272 | 0 | 1,656 | .000104 | (2.6), N |
| 20 | 303 = 52 + 1 + 250 | 0 | 976 | .000256 | (2.6), N, iota, Bk, tr, pb, cap, (5.8) |
| 21 | 315 = 60 + 1 + 254 | 0 | 1,145 | .000837 | as n = 20 |
| 22 | 353 = 91 + 1 + 261 | 0 | 1,659 | .000279 | as n = 20 |
| 23 | 601 = 330 + 1 + 270 | 3 | 5,499 | .000262 | as n = 20, V-mode |
| 24 | 295 = 97 + 1 + 197 | 8 | 2,445 | .00439 | as n = 23 |
| 25 | 256 = 120 + 1 + 135 | 8 | 2,921 | .00037 | as n = 23, Lemma 10.2 |
| 26 | 263 = 111 + 1 + 151 | 5 | 2,636 | .00034 | as n = 25 |
| 27 | 258 = 112 + 1 + 145 | 19 | 3,171 | .025 | as n = 25, G-mode |
| 28 | 273 = 117 + 1 + 155 | 36 | 3,630 | .025 | as n = 27 |
| 29 | 295 = 139 + 1 + 155 | 28 | 4,742 | .025 | as n = 27 |
| 30 | 346 = 185 + 1 + 160 | 51 | 7,386 | .025 | as n = 27, vD, kap |
| 31 | 491 = 307 + 1 + 183 | 79 | 12,935 | .025 | as n = 30 |
| 32 | 578 = 381 + 1 + 196 | 113 | 16,648 | .0144 | as n = 30, ce, pe, xf |
| 33 | 534 = 331 + 1 + 202 | 115 | 16,466 | .0151 | as n = 32 without pb; tr and cap only at the ball |
| 34 | 585 = 373 + 1 + 211 | 163 | 19,686 | .0225 | as n = 33 |
| 35 | 749 = 534 + 1 + 214 | 187 | 26,432 | .0061 | as n = 32 without pb |
| 36 | 294 = 262 + 1 + 31 | 85 | 12,875 | .0181 | as n = 35 |
| 37 | 312 = 292 + 1 + 19 | 0 | 10,818 | .0135 | as n = 35 |
| 38 | 408 = 386 + 1 + 21 | 0 | 21,169 | .00531 | as n = 35, ul |
| 39 | 329 = 305 + 1 + 23 | 0 | 15,831 | .025 | as n = 38 |
| 40 | 317 = 293 + 1 + 23 | 0 | 15,514 | .0177 | as n = 38 |
| sum | 9,412 = 5,538 + 27 + 3,847 | 900 | | | |
(*) Many of the "sdp" leaves of n = 18 were found without the entropy bound; the checker accepts those that are empty by (2.6) without looking at their certificates, so few segments remain.
The counts and outputs are those of the check files of 29 December 2026; the final run of 30 December is in ../n014_n064/FINAL_RUN_14_64.md. The older checks used the program versions of Section 14 for n = 38, 39, 40 and earlier versions of verify_cov.py for n = 14, ..., 37; the certificates of these dimensions contain none of the fields that were added
later. For n = 40 the leaves were distributed over 6 processes (Section 10).
Dependencies on theorems from outside (Section 11):   n = 14-17: Letwin's theorem, Brunn-Minkowski, Blaschke-Santalo, harmonic analysis.   n >= 18: also Section 6.2.   n >= 20: also 6.3, (5.6), (5.7), (5.8), as far as the names above occur.   n >= 25: also Lemma 10.2.
n >= 30: also (5.9) with 6.5.   n >= 32: also 6.6.

## 14. Remarks
1. The formulas of Sections 3-9 were compared by hand, term by term, with verify_cov.py, rig.py, local.py and check_cover.py, including the direction of all roundings, by two readers independently; the second reader also tested the inequalities on explicit bodies.
   The parts added later (fifth variable in 7.3, (5.9), Lemma 10.2, the constant c_e, the extended test 7.7, linear majorants) were compared only by the reader who wrote this text. Versions compared (md5):
      verify_cov.py       80f45690aa9928c6ce1e867eb42d0a1c
      rig.py              0b8a43ac01211612ed64dbb522e1ba35
      check_cover.py      3df311ff0b1df951f836bbbff3eb9aeb
      local.py            c41b363ec5e32181d67592a73d14a6db
      check_transport.py  a3c9954adb4df2ec2e272ec1e774927f
   If a program is changed, the comparison has to be repeated. The programs were changed on 30 December 2026 (sharper constant B, second transport inequality, additional tests of the input). These final versions are in ../n014_n064/checker1; who compared them is written in ../README_ALL_DIMENSIONS.md, Section 2. The verifier also contains a further optional coordinate (fields "mu", "mm") that is not described here; no certificate uses it.
2. Places where the text goes beyond the paper or adds a detail: the case W < W_min in 5.3.1 (extension of the affine root beyond the support); the inequality tr(E H . D_0) >= 0 in 6.3(d), used but not stated in the paper; the pointwise bound in (5.6)(i) by concavity
   instead of a second order estimate; own weights in 6.3(e), with a strict margin in the condition 1/2-c_0-B_0 >= 0; an own rational certificate for the moment problem in 6.5.
3. Weakest points for an independent reader: Letwin's theorem (a recent preprint) enters every dimension; for n >= 18 the regularity theory of optimal transport enters through Section 6; the finite part rests on python-flint and on the two independently written verifier programs, ../n014_n064/checker1/verify_cov.py and ../n014_n064/checker2/verify2_cov.py.
