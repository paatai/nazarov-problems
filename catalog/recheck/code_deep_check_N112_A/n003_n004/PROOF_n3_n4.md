Curated by Paata Ivanisvili

# The fifth Busemann-Petty problem in dimensions 3 and 4: a complete computer-assisted proof with 23 + 13 certificates

**Theorem.** Let n = 3 or n = 4 and let K be a convex body in R^n with 0 in its interior such that h_K(u) vol_{n-1}(K ∩ u^⊥) does not depend on the unit vector u. Then K is an ellipsoid with centre 0.

(h_K = support function.) Part 1: n = 3. Part 2: n = 4. Part 3: the finite part, programs, run times. Part 4: theorems used from outside. Appendix A: the chain theorem for all n and its limits.

**Idea.** A linear map brings K into the position in which rho^{n+2} has no spherical harmonics of degree 2, and the constant becomes 1. The only parameter is L = min rho. A solution that is not a ball has L in a compact
interval inside (0,1). The interval is cut into 23 (n = 3) resp. 13 (n = 4) pieces. For each piece a certificate (a list of rational multipliers, found with a semidefinite programming solver in floating point) gives a
sum of integrals over the sphere that is >= 0 for every solution, while its integrand is < 0 at every point. This contradiction is verified with exact rational numbers and ball arithmetic.

**Relation to earlier work.** The theorem is stated, for every n >= 3, as Theorem 1.1 of S. Shao, *Central sections, polarity, and the fifth problem of Busemann and Petty*, arXiv:2612.41854v1 (25 December 2026, not refereed; "the paper"). The proof there also depends on computer-checked records for n = 3, 4; the code
and the data are announced (DOI 10.5281/zenodo.25622421) but were not public on 30 December 2026. The present text is a second, complete proof for n = 3 and n = 4 with public certificates. It uses none of the paper's certificates, tables or numerical data.
Taken from the paper and proved here again: the contact and trace inequalities (F2), (F3); the marginal comparison (F6), (G6); the two values y(e) = 1/L and R y(e) <= L^{1/(n-1)} at a shortest direction (F5), (G5), and the completion of squares with the zonal harmonics; the change of variables between a body and its polar
and, for n = 3, test functions of two variables in both polar charts (F4); the pointwise test with a.q >= y(x-y) and the concavity of the geometric mean for Bernstein coefficients (1.4); the local estimates 1.5 and 2.5.
Different from the paper: the normalization c = 1, after which L is the only parameter (the paper works with boxes in several parameters); one sum of integrals for each interval of L, without a case distinction by the size of single harmonics or by curvature bounds, with 23 and 13 certificates; inequality (3), in which
the functions phi, psi are restricted only by C_a, C_g >= 0 and are found together with the other multipliers; for n = 4 the chain of Newton tensors (G4) and the function Psi in (G3); Theorem A.1 and Lemma A.2 for all n.
**Readers.** A hostile reader found all statements valid and wrote second programs for both dimensions from this text (30 December 2026, 03:23 PT); his remarks I1 to I4 are inserted.

**How to check.** `bash verify_all.sh` (python3 with the package python-flint, nothing else; less than a minute on one core) verifies everything that is not proved in the text; its output is verify_all.log (run from a copy of this folder). All 36 certificate files
are needed: the intervals [L_1,L_2] meet only in end points.

----------------------------------------------------------------------------------------------------------------------------------------------------------------------
# Part 1. n = 3

vol_2(K ∩ u^⊥) is an even positive function of u, so h_K is even and K = -K. From now on K = -K.

## 1.1 Notation and normalization
h = h_K, rho = rho_K (support and radial function), sigma = normalized surface measure on S^2, <f> = ∫ f dsigma, grad = tangential gradient,
R f(u) = mean of f over the great circle u^⊥ (probability measure). By polar coordinates vol_2(K∩u^⊥) = pi R(rho^2)(u), so the equation is h R(rho^2) = c.
If T is linear, then the equation is preserved and c(TK) = |det T| c(K). Hence we may assume
 (N1) ∫_K <z,u>^2 dz is the same for all unit vectors u ("covariance position"),      (N2) c = 1, i.e.  h R(rho^2) = 1.
As ∫_K zz^T dz = (1/5) ∫_{S^2} rho^5(u) uu^T du, (N1) says that rho^5 has no spherical harmonics of degree 2.  In this position K is a centred ball iff the original body is a centred ellipsoid. We show that K is a ball.

 x := 1/rho = h_{K°},   y := 1/h = rho_{K°} = R(x^{-2}),   a := grad x,   q := grad y,   L := min rho = min h,   H := max rho = max h.
F_j = projection of F to the spherical harmonics of degree j (only even j occur), ||.|| = norm of L^2(sigma), lambda_j = j(j+1).
By the Funk-Hecke formula (R F)_j = r_j F_j with r_0 = 1, r_{j+2} = -(j+1)/(j+2) r_j; |r_j| decreases, |r_{2i}| = 4^{-i} binom(2i,i) < (pi i)^{-1/2}.
In particular y_j = r_j (x^{-2})_j for all even j >= 0.   (1)
(R in front of a function is always this transform; the letter R alone is a variable, the larger one of the pair (R,x) in (F4).)
x and h are Lipschitz (support functions) and bounded below, so all functions F(x,y) below are in H^1(S^2), and
<FG> = sum_j <F_j G_j>,  <grad F . grad G> = sum_j lambda_j <F_j G_j>.   (2)

## 1.2 Facts
**(F1)** 1/H <= y <= x <= 1/L;  L <= 1 <= H;  H <= L^{-2}.  Proof. rho <= h gives y <= x. If L > 1 then h R(rho^2) > 1, if H < 1 then h R(rho^2) < 1. At a direction e' with h(e') = H: 1/H = y(e') = R(rho^2)(e') >= L^2.
(min h = min rho: the ball LB lies in K and touches the boundary at Le; the supporting plane there is orthogonal to e. max h = max rho is clear.)

**(F2) Contact.** a.q >= y (x - y) a.e.  Proof. Where x and h are differentiable, xu + a is a point of K° and hu + grad h is a point of K (support points), so their scalar product xh + a.grad h is <= 1.
Insert h = 1/y, grad h = -q/y^2.

**(F3) Trace.** <2 x f - a . grad f> >= 0 for every Lipschitz f >= 0 on S^2.  Proof. The homogeneous extension of x is convex, so Delta x + 2x >= 0 as a measure.

**(F4) Two polar charts.** Let Tri = {(R,x) : 1/H <= x <= R <= 1/L}, w = R^2 - x^2. For C^1 functions phi, psi on Tri put
   C_a = phi + phi_R w/R + psi/R^2,           C_g = phi + psi/x^2 - psi_x w/(x R^2),
   J_1 = -2x phi + phi_x w,                    J_2 = -2 psi/R - psi_R w/x^2 .
 If C_a >= 0 and C_g >= 0 on Tri, then   <J_1(R_x, x)> + <J_2(y, S)> <= 0,   R_x := (x^2+|a|^2)^{1/2},   S := y^2 (y^2+|q|^2)^{-1/2}.   (3)
 If C_a = C_g = 0 there is equality.
 Proof. (R_x and 1/S are the lengths of the support points of K° and K, so 1/H <= x <= R_x <= 1/L and 1/H <= S <= y <= 1/L.)
 First let K be smooth with positive curvature. Let A = Hess x + x Id on the tangent plane at theta; A > 0. With R = R_x we have grad R = A a / R. Integrating div(phi(R,x) a) over the sphere gives
   <J_1> + ∫ phi tr A + ∫ (phi_R/R) a^T A a = 0.   (4)
 Write a^T A a = |a|^2 alpha and gamma = tr A - alpha (at points with a = 0 let alpha = gamma = tr A/2); alpha, gamma >= 0. So (4) is   <J_1> + ∫ (phi + phi_R w/R) alpha + ∫ phi gamma = 0, w = |a|^2.
 The point theta/x of the boundary of K has the outer normal nu = (x theta + a)/R. The map theta -> nu is a diffeomorphism with Jacobian x det A/R^3, and at nu:
   h = 1/R,  |h nu + grad h| = 1/x,  |grad h|^2 = w/(x^2R^2);  the matrix A_h = Hess h + h Id at nu is (R/x) M^{-1} A^{-1} M^{-1}, M = diag(x/R,1), in the frames whose first vectors span with theta, nu
 the same plane; its diagonal entries times the Jacobian are gamma/x^2 (first direction = direction of grad h) and alpha/R^2.
 (4) for h instead of x with a test function psi, written with the variables R = 1/h, x = 1/|h nu+grad h| and transported to theta, is therefore
   <J_2(y,S)> + ∫ (psi/x^2 - psi_x w/(xR^2)) gamma + ∫ (psi/R^2) alpha = 0.          [R = 1/h: d/dh = -R^2 d/dR; x = 1/R_h: d/dR_h = -x^2 d/dx.]
 Adding the two identities gives (3).
 General K: convolve h with a smooth approximate identity on SO(3) and take a convex combination with a ball of radius in (L,H) with weight tending to 0. The bodies K_i are smooth with positive curvature, have the same bounds
 L, H, and x_i -> x, h_i -> h uniformly, the gradients converge a.e. and are uniformly bounded. J_1 is a continuous function of (x,|a|), J_2 of (y,|q|), so (3) passes to the limit (dominated convergence).  QED
 Two special cases with C_a = C_g = 0 (equality in (3)):
   phi = x, psi = -R^2 x :          <2x^2 - |a|^2> = <2 y (y^2+|q|^2)^{1/2}>                      (surface area of K°, computed in two ways)
   phi = -1/(x^2R), psi = 1/R :     <2 y^{-2} - |q|^2 y^{-4}> = <2 x^{-3} (x^2+|a|^2)^{1/2}>       (surface area of K).
 ((F4) is the case n = 3 of the chain theorem in Appendix A, with phi_0 = phi, phi_1 = -psi/(R^2x).)

**(F5) A shortest direction.** Let rho(e) = h(e) = L. Then
   (a) y(e) = 1/L;   (b) R y(e) <= L^{1/2};   (c) rho(u) |u.e| <= L for all u.
 Proof. (a) y = 1/h. (c) K lies in the slab |z.e| <= h(e) = L. (b) S = K ∩ e^⊥ has the area pi R(rho^2)(e) = pi y(e) = pi/L. K° ∩ e^⊥ is contained in the polar of S in the plane e^⊥ and has the area pi R(y^2)(e). By the
 Blaschke-Santalo inequality in the plane pi R(y^2)(e) <= pi^2/(pi/L). So R(y^2)(e) <= L, and R y(e) <= L^{1/2}.
 With X = x^{-2} - 1, Z = y - 1 and Xbar(v) := mean of X over the circle {u : u.e = v}:  Z(e) = 1/L - 1,  R Z(e) <= L^{1/2} - 1,  Xbar(v) <= L^2/v^2 - 1  (0 < v < 1).   (5)

**(F6) Marginals.** There is k in [0,1] (depending on K, not on the direction) such that for every u
   s l(k) <= h(u) <= s H_0(k),  s^2 := <rho^5>/<rho^3>,  l^2 = I_0/(5 I_2), H_0^2 = I_0/(5 J_2),  I_0 = 1-k+k^2/3, I_2 = 1/3-k/2+k^2/5,  J_2 = 1/3-(2/3)c+c^2/2-(2/15)c^3 with c = k(3-k)/2.   (6)
 Consequently H/L <= (I_2/J_2)^{1/2} < 13/10.
 Proof. For a unit vector u let g(v) = vol_2(K ∩ {z.u = v h(u)}) / vol_2(K ∩ u^⊥), 0 <= v <= 1. g(0) = 1, g^{1/2} is concave (Brunn-Minkowski) and nonincreasing (K = -K).
 ∫_0^1 g = |K|/(2 h(u) vol_2(K∩u^⊥)) = (4pi/3)<rho^3>/(2 pi) = (2/3)<rho^3> is independent of u and lies in [1/3,1]; let it be I_0(k). (1-kv)^2 has the same integral as g; g^{1/2} - (1-kv) is concave and 0 at 0, so it
 changes sign at most once, from + to -; hence ∫ v^2 g <= ∫ v^2 (1-kv)^2 = I_2. Put b = (3I_0-1)/2 = 1 - c; the function min(1,(1-v)/(1-b))^2 has the integral I_0 as well; g^{1/2} minus its root is <= 0 on [0,b] and concave
 on [b,1] with a nonnegative value at 1, so it changes sign at most once, from - to +; hence ∫ v^2 g >= b^3/3 + (1-b)(b^2/3 + b(1-b)/6 + (1-b)^2/30) = J_2. Finally ∫ v^2 g / ∫ g = |K|^{-1}∫_K <z,u>^2 dz / h(u)^2 =
 s^2/(5 h(u)^2) by (N1), because the trace of |K|^{-1}∫_K zz^T is (3/5)<rho^5>/<rho^3>. This gives (6). The last inequality is 1.69 J_2(k) - I_2(k) > 0 on [0,1], a polynomial of degree 6,
   0.23 - 1.19k + (1087/480)k^2 - 2.028k^3 + 0.97175k^4 - 0.2535k^5 + (169/6000)k^6;
 it is checked exactly with Bernstein coefficients (lemmas.py; the maximum of the quotient is 1.29962 near k = 0.55).  QED

**(F7) Local theorem.** If L >= 0.997 then K is a ball.
 Proof. Put I = <rho^2>, K' = I^{-1/2} K. For K' we have <rho'^2> = 1 and h' R(rho'^2) = c' = I^{-3/2}. The Blaschke-Santalo inequality <rho'^3><h'^{-3}> <= 1 with h'^{-1} = R(rho'^2)/c' gives
 c'^3 >= <rho'^3><R(rho'^2)^3> >= 1, so I <= 1. Also I = <y> >= 1/H, H <= L^{-2}. So 0.997 <= L <= rho' <= H^{3/2} <= L^{-3} < 1.0091, and Proposition 1.5 below applies.

## 1.3 The certificate of a box
Fix rational numbers L_1 <= L_2 < 1 < H*. (The box: all solutions in the position (N1),(N2) with L_1 <= L <= L_2, H <= H*.)
Let g = 1/L_1 - 1, Tri = {(x,y): 1/H* <= y <= x <= 1/L_1} (and the same triangle for (R,x)), w = R^2 - x^2, kap(x,y) = y(x-y), and
   F = (F_0,...,F_5) = (1, X, U, G, T, Z),   X = x^{-2}-1,  U = x-1+X/2,  G = x^{-5}-1-(5/2)X,  T = 1/y-2+y,  Z = y-1.
 For a solution: Z_j = r_j X_j for all even j (also j = 0), and G_2 = -(5/2) X_2 because (x^{-5})_2 = 0.   (7)
 Data (rational numbers): symmetric matrices M (6x6), M' (5x5, indices 1..5); f_1(x,y) = a polynomial with nonnegative coefficients in the Bernstein basis of degree 8 of the triangle Tri; polynomials phi, psi in (R,x) of
 degree 6 or 7; p_0,p_1 in x, q_0,q_1 in y of degree 5 or 6; c_1,c_2 in R; numbers om_Z, om_R, om_i >= 0, v_i in (0,1); kappa > 0.
 For even j >= 2 let N_j be the symmetric matrix of the quadratic form
   (X,U,G,T) -> sum_{i,k} (M_ik + lambda_j M'_ik) F_i F_k  with F_0 = 0, F_5 = r_j F_1  (for j = 2 also G = -(5/2)X, so N_2 is 3x3),
   c_j = om_Z r_j - om_R r_j^2 - sum_i om_i P_j(v_i)   (P_j Legendre polynomial),      t_j = (2j+1) c_j^2 / (4 s_j), s_j = 1/(N_j^{-1})_{XX} (Schur complement of the X entry).
 Conditions (J = 60):
  (A) N_j > 0 for j = 2,4,...,J.
  (B) for |r| <= |r_{J+2}|, 0 <= t <= 1/lambda_{J+2} the form  sum (M'_ik + t M_ik) F_iF_k (F_0 = 0, F_5 = rF_1) minus kappa X^2 is positive definite on (X,U,G,T).
      (It is affine in t and a quadratic polynomial in r; it suffices to check the 2 end points in t and the three Bernstein coefficients in r on [0,|r_{J+2}|] and on [-|r_{J+2}|,0].)
  (C) with  tail = cb^2/(2 pi J kappa), cb = om_Z + om_R |r_{J+2}| + sum_i om_i (1-v_i^2)^{-1/4},  the 5x5 form in (1,X,U,G,T)
        sum M_ik F_iF_k|_{F_5 = F_1} + om_Z(1/L_2-1) + om_R(1-L_2^{1/2}) + sum_i om_i(1-L_2^2/v_i^2) - sum_{j<=J} t_j - tail - (om_Z - om_R - sum om_i) X     is positive definite.
  (D) on Tri (variables R >= x):  C_a > 0, C_g > 0,
        S_1 := p_0(x) + p_1(x) w/g^2 + J_1(R,x) - (c_2/g^2) (R/x-1)^2/x^2 > 0,
        S_2 := q_0(R) + q_1(R)(R^4/x^2-R^2)/g^2 + J_2(R,x) - (c_1/g^2)(R/x)^2 (R-x)^2 > 0.
  (E) let  Sigma(x,y;a,q) = W + A|a|^2 + B a.q + D|q|^2  be the sum of
        sum M_ik F_iF_k + sum M'_ik grad F_i . grad F_k                                        (grad F_i = F_i'(x) a or F_i'(y) q),
        2x f_1 - (f_1)_x |a|^2 - (f_1)_y a.q,
        p_0(x) + p_1(x)|a|^2/g^2 + q_0(y) + q_1(y)|q|^2/g^2,
        (c_1/g^2)(2x^2 - 2y^2 - |a|^2 - |q|^2) + (c_2/g^2)(2y^{-2} - 2x^{-2} - |a|^2x^{-4} - |q|^2y^{-4}).
      Then Sigma < 0 for all (x,y) in Tri and all a, q with a.q >= kap(x,y).
 (The programs also accept additional multipliers for the marginal parameter k of (F6). No certificate of this folder uses them.)

**Proposition 1.3.** If (A)-(E) hold, there is no solution in the box.
Proof. Let K be a solution in the box. We show <Sigma> >= 0; with (F2) this contradicts (E).
 (i) Let Q = <sum M_ik F_iF_k + sum M'_ik grad F_i.grad F_k>. By (2),(7) Q = (degree 0 part) + sum_{j>=2} <(X_j,U_j,G_j,T_j) N_j (X_j,U_j,G_j,T_j)^T>. Let b_j in R^4 be the vector of the coefficients of X_j, U_j, G_j, T_j
 with respect to the normalized zonal harmonic (2j+1)^{1/2} P_j(u.e), e from (F5). As N_j > 0 (for j > J by (B)), the j-th term is >= b_j^T N_j b_j (drop the other harmonics of an orthonormal basis).
 X_j(e) = (2j+1)^{1/2} (b_j)_X, and Z(e), R Z(e), Xbar(v) are X_0 + sum_{j>=2} m_j X_j(e) with m_j = r_j, r_j^2, P_j(v).
 (The series converge absolutely since sum lambda_j (b_j)_X^2 < oo and m_j^2 (2j+1)/lambda_j = O(j^{-2}); their sums are the values: the series sum (b_j)_X (2j+1)^{1/2} P_j(v) converges absolutely and uniformly for v in compact subsets of [0,1), because |P_j(v)| = O(j^{-1/2}) there and sum lambda_j (b_j)_X^2 < oo; so its sum is continuous and equals
 the zonal mean of X, which is Lipschitz, almost everywhere, hence everywhere. The value v = 0 gives R X(e) = Z(e); for R Z(e) apply this to Z. The pole v = 1 is never used.)
 By (5) and L <= L_2:  sum_{j>=2} c_j X_j(e) >= om_Z(1/L_2-1) + om_R(1-L_2^{1/2}) + sum om_i(1-L_2^2/v_i^2) - (om_Z-om_R-sum om_i) X_0.
 Completing the square, b_j^T N_j b_j - c_j (2j+1)^{1/2}(b_j)_X >= -t_j. For j > J: N_j >= lambda_j kappa E_XX, and |c_j| <= (2/(pi j))^{1/2} cb by |r_j| <= (2/(pi j))^{1/2} and Bernstein's inequality
 |P_j(cos s)| <= (2/(pi j sin s))^{1/2}; so sum_{j>J} t_j <= sum_{j>J} (2j+1)cb^2/(2 pi j^2(j+1) kappa) <= cb^2/(pi kappa) sum_{j>J, even} j^{-2} <= cb^2/(2 pi J kappa) = tail.
 Together: Q >= the 5x5 form of (C) at (1,X_0,U_0,G_0,T_0) (use Z_0 = X_0), which is > 0.
 (ii) the f_1-term has mean >= 0 by (F3).
 (iii) By (D), p_0(x)+p_1(x)|a|^2/g^2 + (c_1/g^2)(2x^2-|a|^2) - (c_2/g^2)(2x^{-2}+|a|^2x^{-4}) >= -[J_1 + (c_1/g^2) J_1' + (c_2/g^2) J_1''](R_x,x), where J', J'' belong to the two special cases of (F4):
 J_1' = -(2x^2-w), J_1'' = 2R/x^3 = 2x^{-2}+w x^{-4} - x^{-2}(R/x-1)^2; similarly for the y-part with J_2' = 2R^3/x = 2R^2 + (R^4/x^2-R^2) - (R/x)^2(R-x)^2 and J_2'' = -2R^{-2}+w/(R^2x^2).
 Sum and mean: >= 0 by (3).   QED

## 1.4 The boxes
The solutions that are not balls satisfy 10/13 <= L < 0.997 and H <= min(L^{-2}, 1.3 L) by (F1), (F6), (F7). The table lists the certificates; their boxes cover this set (exact check: cover_check.py).
All conditions (A)-(E) are verified with exact rational input and ball arithmetic of 200 bits (verify.py): (A),(B),(C) by the pivots of LDL^T; (D),(E) after the substitution R (or x) = 1/H* + bt, x (or y) = 1/H* + bts,
0 <= t,s <= 1, b = 1/L_1-1/H*, and multiplication by a positive monomial, with Bernstein coefficients on a finite dyadic subdivision of the unit square ("cells"). For (E): with p = -A, k = -B, d = -D, v = -(W + B kap)
it is enough that p, d > 0, k + 2(pd)^{1/2} > 0 and v + 2((p kap)(d kap))^{1/2} > 0, for then -Sigma >= -W + (k+2(pd)^{1/2}) a.q >= v + 2 (pd)^{1/2} kap > 0; for each vector of Bernstein coefficients (v,p,k,d,p kap,d kap)
the same inequalities are tested; this suffices since the geometric mean is concave and homogeneous.

| file | L_1 | L_2 | H* | degrees f_1 / phi,psi / p,q | cells (E) | cells C_a/C_g/S_1/S_2 | sum t_j | tail | last pivot of (C) | result |
|---|---|---|---|---|---|---|---|---|---|---|
| A769 | 0.769 | 0.8 | 1.04001 | 8 / 6 / 5 | 26 | 4/4/6/8 | 0.0574 | 0.0328 | 0.0101 | PASS |
| A800 | 0.8 | 0.825 | 1.07251 | 8 / 6 / 5 | 24 | 4/4/4/4 | 0.0976 | 0.0427 | 0.0102 | PASS |
| A825 | 0.825 | 0.85 | 1.10501 | 8 / 6 / 5 | 44 | 6/4/4/8 | 0.2067 | 0.0817 | 0.0104 | PASS |
| A850 | 0.85 | 0.865 | 1.12451 | 8 / 6 / 5 | 48 | 8/8/4/8 | 0.4204 | 0.1149 | 0.0130 | PASS |
| A865 | 0.865 | 0.88 | 1.14401 | 8 / 6 / 5 | 72 | 8/8/4/8 | 1.2937 | 0.1582 | 0.0324 | PASS |
| N880 | 0.88 | 0.89 | 1.15701 | 8 / 7 / 6 | 66 | 10/10/6/16 | 1.2520 | 0.1123 | 0.0376 | PASS |
| N890 | 0.89 | 0.9 | 1.17001 | 8 / 7 / 6 | 52 | 10/10/6/20 | 3.1040 | 0.1242 | 0.0494 | PASS |
| N900 | 0.9 | 0.905 | 1.17651 | 8 / 7 / 6 | 70 | 10/8/8/8 | 4.2959 | 0.1292 | 0.0608 | PASS |
| N905 | 0.905 | 0.91 | 1.18301 | 8 / 7 / 6 | 96 | 10/8/8/10 | 7.4607 | 0.2036 | 0.0740 | PASS |
| N910 | 0.91 | 0.915 | 1.18951 | 8 / 7 / 6 | 142 | 10/10/8/10 | 13.5518 | 0.3288 | 0.0887 | PASS |
| N915 | 0.915 | 0.92 | 1.19443 | 8 / 7 / 6 | 140 | 6/8/8/10 | 29.7878 | 0.7085 | 0.1181 | PASS |
| N920 | 0.92 | 0.925 | 1.18148 | 8 / 7 / 6 | 88 | 6/8/6/12 | 15.0012 | 0.3316 | 0.1342 | PASS |
| N925 | 0.925 | 0.93 | 1.16874 | 8 / 7 / 6 | 62 | 14/8/6/6 | 7.5227 | 0.1918 | 0.1265 | PASS |
| N930 | 0.93 | 0.935 | 1.15621 | 8 / 7 / 6 | 58 | 8/8/4/6 | 3.7980 | 0.0988 | 0.1163 | PASS |
| N935 | 0.935 | 0.94 | 1.14388 | 8 / 7 / 6 | 40 | 6/8/4/8 | 1.9591 | 0.0477 | 0.0976 | PASS |
| C940 | 0.94 | 0.95 | 1.13174 | 8 / 6 / 5 | 40 | 6/8/4/8 | 1.8584 | 0.0385 | 0.0876 | PASS |
| C950 | 0.95 | 0.96 | 1.10804 | 8 / 6 / 5 | 26 | 8/6/4/8 | 0.3744 | 0.0068 | 0.0560 | PASS |
| C960 | 0.96 | 0.97 | 1.08507 | 8 / 6 / 5 | 22 | 6/6/4/8 | 0.1052 | 0.0025 | 0.0161 | PASS |
| C970 | 0.97 | 0.98 | 1.06282 | 8 / 6 / 5 | 18 | 6/4/4/6 | 0.0706 | 0.0047 | 0.0123 | PASS |
| C980 | 0.98 | 0.987 | 1.04124 | 8 / 6 / 5 | 14 | 6/4/4/6 | 0.0520 | 0.0055 | 0.0113 | PASS |
| C987 | 0.987 | 0.991 | 1.02652 | 8 / 6 / 5 | 12 | 4/6/4/6 | 0.0401 | 0.0058 | 0.0104 | PASS |
| C991 | 0.991 | 0.994 | 1.01825 | 8 / 6 / 5 | 16 | 6/6/4/6 | 0.0449 | 0.0090 | 0.0101 | PASS |
| C994 | 0.994 | 0.997 | 1.01211 | 8 / 6 / 5 | 16 | 6/6/4/6 | 0.0782 | 0.0222 | 0.0101 | PASS |

## 1.5 The local estimate (Prop. "small3" (2) of the paper, proof re-derived)
**Proposition 1.5.** Let K be in the position (N1), <rho^2> = 1, h R(rho^2) = c, and 0.997 <= rho <= 1.02. Then K is the unit ball.
Proof. L = 0.997, H = 1.02, z = R(rho^2) = c/h, x = 1/rho, y = z/c, X = rho^2-1, V = ||X||^2, V_j = ||X_j||^2, w = cx - z >= 0; c >= 1 (Blaschke-Santalo as in (F7)).
 p = ||grad x||, b = ||grad y||, d = H/(L+H). The first special case of (F4) (area identity) reads <x^2-y^2> = <|a|^2>/2 + <|q|^2/(1+(1+|q|^2/y^2)^{1/2})> <= (p^2+b^2)/2.
 As y >= (L/H)x: 2<x(x-y)> <= 2d<x^2-y^2> <= d(p^2+b^2). (F3) with f = x-y: p^2 <= pb + 2<x(x-y)> <= pb + d(p^2+b^2). With K_0 = 2.443 one has (1-d)K_0^2 > K_0 + d, so p <= K_0 b.
 Let U = ||grad X||^2 <= 4H^6p^2, Z = ||grad z||^2 = c^2b^2. Then U <= 4H^6K_0^2 Z and <w> = c<x-y> <= cH<x(x-y)> <= H d (1+K_0^2) Z/2.
 (2j+1) r_j^2 increases to 4/pi < 32/25, so lambda_j^{1/2} r_j^2 <= 16/25 and Z = sum lambda_j r_j^2 V_j <= (16/25)(UV)^{1/2}. With D^2 = (64/25)H^6K_0^2: U <= D^4 V, Z <= (16/25) D^2 V.
 (rho^5)_2 = 0 and 0 <= rho^5-1-(5/2)X <= (15/8)H X^2 give V_2 = (4/25)||(rho^5-1-(5/2)X)_2||^2 <= (4/5)((15/8)H)^2V^2 = 5(3H/4)^2V^2 (the reproducing kernel of degree 2 has norm 5^{1/2}).
 r_j >= -5/16 for j >= 4, r_2 = -1/2: <X z> >= -(5/16)V - (3/16)V_2. Now -<Xw> = c<X(1-x)> + <Xz>, X(1-x) = X^2/(rho(rho+1)) >= X^2/(H(H+1)), -X <= 1-L^2. So if V > 0,
   1/(H(H+1)) - 5/16 - (15/16)(3H/4)^2 V <= (1-L^2)(Hd/2)(1+K_0^2)(16/25)D^2,   V <= (1-L^2)(H^2-1) [mean of (rho^2-L^2)(H^2-rho^2) >= 0].
 The left side is > 0.1727, the right side < 0.1186 (exact rationals, lemmas.py). Contradiction; V = 0.  QED

----------------------------------------------------------------------------------------------------------------------------------------------------------------------
# Part 2. n = 4

## 2.1 Normalization
As in 1.1 with m = n-1 = 3: K = -K, R f(u) = mean of f over the great sphere S^3 ∩ u^⊥, vol_3(K∩u^⊥) = (4pi/3) R(rho^3)(u). By a linear map and a dilation we may assume
 (N1) rho^6 has no harmonics of degree 2 (covariance position),   (N2) h R(rho^3) = 1.
x = 1/rho, y = 1/h = R(x^{-3}), a = grad x, q = grad y, L = min rho, H = max rho, X = x^{-3}-1.
R acts on the harmonics of (even) degree j as r_j = (-1)^{j/2}/(j+1);  lambda_j = j(j+2);  dim H_j = (j+1)^2;  the zonal function with value 1 at e is
P_j(v) = sin((j+1)s)/((j+1) sin s), v = u.e = cos s;  |P_j(v)| <= 1/((j+1)(1-v^2)^{1/2}).      Note lambda_j r_j^2 = 1 - r_j^2.

## 2.2 Facts
**(G1)** 1/H <= y <= x <= 1/L, L <= 1 <= H <= L^{-3}. (At the longest direction 1/H = y = R(rho^3) >= L^3.)
**(G2)** a.q >= y(x-y) a.e. (as (F2)).
**(G3) The Laplacian of y.** x^{-3} is Lipschitz and lambda_j r_j^2 < 1, so t := Delta y is in L^2, t_j = -lambda_j r_j X_j, <t^2> = sum lambda_j^2 r_j^2 ||X_j||^2, and
   <Psi(x,y) t + Psi_x a.q + Psi_y |q|^2> = 0 for every polynomial Psi (integration by parts).
**(G4) The chain of polar charts.** Tri = {(R,x): 1/H <= x <= R <= 1/L}, w = R^2-x^2. Let phi_0, phi_1, psi be polynomials with
   C_al = phi_0+(phi_0)_R w/R-2x phi_1 >= 0,  C_ga = phi_0-2x phi_1+(phi_1)_x w >= 0,  C_D = 2phi_1+psi/(R x^2)-psi_x w/(x R^3) >= 0,  C_E = 2phi_1+(phi_1)_R w/R+psi/R^3 >= 0      on Tri.
 Then   < J_1(R_x,x) > + < J_2(y,S) > <= 0,   J_1 = -3x phi_0+(phi_0)_x w,  J_2 = -3psi/R - psi_R w/x^2,   R_x = (x^2+|a|^2)^{1/2},  S = y^2 (y^2+|q|^2)^{-1/2}.
 This is the chain theorem of Appendix A for n = 4 with phi_2 = -psi/(R^3x); C_ga = C_{D_1}, C_al = C_{E_1}, C_D = C_{D_2}, C_E = C_{E_2}.
 Special case phi_1 = 1, phi_0 = 2x, psi = -2Rx^2 (C_al = C_ga = 0, C_D = 4w/R^2, C_E = 2w/R^2): <6x^2-2|a|^2-2y^2-4S^2> >= 0; as S^2 >= y^2-|q|^2 this gives
   <6x^2-6y^2-2|a|^2+4|q|^2> >= 0, and the same for the polar body: <6y^{-2}-6x^{-2}-2|q|^2y^{-4}+4|a|^2x^{-4}> >= 0.   (8)
**(G5) A shortest direction** e, rho(e) = h(e) = L: y(e) = 1/L; R y(e) <= L^{1/3}; L <= rho(u) <= L/|u.e|; h(u) <= G(|u.e|), G(v) = H for v <= L/H, G(v) = Lv+((H^2-L^2)(1-v^2))^{1/2} for v > L/H.
 Proof. S = K∩e^⊥ has the volume kappa_3 R(rho^3)(e) = kappa_3/L (kappa_3 = 4pi/3); K°∩e^⊥ is contained in the polar of S in e^⊥ (dimension 3), so by Blaschke-Santalo kappa_3 R(y^3)(e) <= kappa_3^2/(kappa_3/L),
 R(y^3)(e) <= L. K lies in the slab |z.e| <= L and in the ball of radius H; G is the support function of the intersection; G increases with L.
**(G6) Marginals.** As in (F6), with g^{1/3} concave: for some k in [0,1]  s l(k) <= h <= s H_0(k), s^2 = <rho^6>/<rho^4>, l^2 = I_0/(6I_2), H_0^2 = I_0/(6J_2),
   I_i = ∫_0^1 v^i(1-kv)^3 dv, b = (4I_0-1)/3, J_2 = b^3/3+(1-b)(b^2/4+b(1-b)/10+(1-b)^2/60). So H/L <= (I_2/J_2)^{1/2} < 1.412 (exact check, lemmas4.py; the maximum is 1.41192 at k = .50).
**(G7) Local theorem.** If L >= 0.9954 then K is a ball. Proof in 2.5.

## 2.3 The certificate of a box L_1 <= L <= L_2, H <= H* := (a rational number >=) min(L_1^{-3}, 1.412 L_2)
g = 1/L_1-1, Tri = {1/H* <= y <= x <= 1/L_1} (and the same triangle for (R,x)), kap = y(x-y), and
   F = (1,X,U,G,T,Z), X = x^{-3}-1, U = x-1+X/3, G = x^{-6}-1-2X, T = 1/y-2+y, Z = y-1;   Z_j = r_jX_j, G_2 = -2X_2, t_j = -lambda_j r_j X_j.
Data: M (6x6), M' (5x5) symmetric; F_t > 0; Psi(x,y) of degree 5; phi_0, phi_1, psi (R,x) of degree 6; p_0,p_1,q_0,q_1 of degree 5; ca_1, ca_2 >= 0; numbers om >= 0 for the inequalities
   Z(e) >= 1/L_2-1,  -RZ(e) >= 1-L_2^{1/3},  -Xbar(v) >= 1-(L_2/v)^3,  Xbar(v) >= L_1^3-1,  Zbar(v) >= 1/G_{L_2,H*}(v)-1      (v in a finite set of latitudes in (0,1); bars = means over {u.e = v});
   kappa > 0.  Conditions (J = 60):
 (A) N_j > 0, 2 <= j <= J even: N_j = matrix of (X,U,G,T) -> sum (M_ik+lambda_j M'_ik)F_iF_k - F_t lambda_j^2 r_j^2 X^2 with F_0 = 0, F_5 = r_jX (j = 2: G = -2X).
 (B) for |r| <= 1/(J+3), 0 <= t <= 1/lambda_{J+2}: sum (M'_ik+tM_ik)F_iF_k|_{F_0=0,F_5=rX} - F_t(1-r^2)X^2 - kappa X^2 is positive definite.
 (C) with c_j = the coefficient of X_j(e) in the om-combination (m_j = r_j, -r_j^2, -P_j(v), P_j(v), r_jP_j(v)), tau_j = (j+1)^2c_j^2/(4 s_j), s_j = 1/(N_j^{-1})_{XX}, cb = sum om_i b_i (b = 1, 1/(J+3), (1-v^2)^{-1/2},
     (1-v^2)^{-1/2}, (1-v^2)^{-1/2}/(J+3)), tail = cb^2/(8(J+2)kappa): the 5x5 form of degree 0,  sum M_ikF_iF_k|_{F_5=F_1} + sum om_i rhs_i - sum_{j<=J} tau_j - tail - (sum +-om_i) X, is positive definite
     (rhs_i = right sides of the inequalities above; sign + for Z(e), Xbar >=, Zbar, sign - for -RZ(e), -Xbar).
 (D) C_al, C_ga, C_D, C_E > 0 on Tri, S_1 = p_0(x)+p_1(x)w/g^2+J_1 > 0, S_2 = q_0(R)+q_1(R)(R^4/x^2-R^2)/g^2+J_2 > 0 on Tri.
 (E) Sigma = W+A|a|^2+B a.q+D|q|^2+Psi(x,y) t-F_t t^2, the sum of  sum M_ikF_iF_k+sum M'_ik grad F_i.grad F_k - F_t t^2,  Psi t+Psi_x a.q+Psi_y|q|^2,
     p_0+p_1|a|^2/g^2+q_0+q_1|q|^2/g^2  and the two expressions (8) times ca_1/g^2, ca_2/g^2, is < 0 for all (x,y) in Tri, all a, q with a.q >= kap and all real t.
     (Maximum over t: with p = -A, k = -B, d = -D it is enough that p,d > 0, k+2(pd)^{1/2} > 0 and 4F_t(-W-B kap)-Psi^2+2(4F_t p kap . 4F_t d kap)^{1/2} > 0.)
**Proposition 2.3.** If (A)-(E) hold, there is no solution in the box.
Proof. As in 1.3: the mean of sum M_ikF_iF_k+sum M'_ik grad F_i.grad F_k-F_t t^2 is, by Parseval, the degree 0 part plus sum_{j>=2}<(X_j,U_j,G_j,T_j)N_j(X_j,U_j,G_j,T_j)^T> >= the 5x5 form in (C) > 0
 (projection to the zonal harmonics (j+1)P_j(u.e), completing squares; for j > J: N_j >= lambda_j kappa E_XX by (B) since lambda_jr_j^2 = 1-r_j^2, |c_j| <= cb/(j+1), sum_{j>J, even} 1/(j(j+2)) = 1/(2(J+2))).
 The Psi-term has mean 0 by (G3), the p,q-terms have mean >= -<J_1>-<J_2> >= 0 by (D), (G4), the ca-terms have mean >= 0 by (8). So <Sigma> >= 0, contradicting (E) and (G2).  QED

## 2.4 The boxes
The solutions that are not balls satisfy 1/1.412 <= L < .9954 and H <= min(L^{-3}, 1.412 L) by (G1), (G6), (G7). The boxes of the table cover this set (exact check: cover_check4.py); (A)-(E) are verified by verifyn.py in the
same way as in 1.4.

| file | L_1 | L_2 | H* | cells (E) | cells C_al/C_ga/C_D/C_E/S_1/S_2 | sum tau_j | tail | last pivot of (C) | result |
|---|---|---|---|---|---|---|---|---|---|
| w708 | 0.708 | 0.75 | 1.05901 | 40 | 6/4/4/4/6/8 | 0.0133 | 0.0060 | 0.0100 | PASS |
| w750 | 0.75 | 0.8 | 1.12961 | 36 | 8/4/4/4/4/8 | 0.0525 | 0.0162 | 0.0103 | PASS |
| x800 | 0.8 | 0.85 | 1.20021 | 52 | 12/12/10/16/4/20 | 0.1522 | 0.0393 | 0.0157 | PASS |
| x850 | 0.85 | 0.88 | 1.24257 | 42 | 6/6/8/8/6/6 | 0.1934 | 0.0236 | 0.0195 | PASS |
| w880 | 0.88 | 0.9 | 1.27081 | 88 | 4/4/6/8/4/6 | 0.1361 | 0.0204 | 0.0193 | PASS |
| w900 | 0.9 | 0.92 | 1.29905 | 94 | 4/4/4/8/4/6 | 0.2700 | 0.0383 | 0.0403 | PASS |
| w920 | 0.92 | 0.94 | 1.28422 | 44 | 4/4/6/8/4/8 | 0.5085 | 0.0248 | 0.0554 | PASS |
| y940 | 0.94 | 0.95 | 1.20398 | 52 | 4/4/4/8/6/6 | 0.0624 | 0.0059 | 0.0235 | PASS |
| x950 | 0.95 | 0.96 | 1.16636 | 60 | 8/4/4/8/10/6 | 0.0353 | 0.0032 | 0.0148 | PASS |
| w960 | 0.96 | 0.975 | 1.13029 | 38 | 8/4/4/8/8/6 | 0.0357 | 0.0029 | 0.0114 | PASS |
| w975 | 0.975 | 0.985 | 1.07892 | 34 | 8/4/4/8/8/6 | 0.0272 | 0.0022 | 0.0101 | PASS |
| w985 | 0.985 | 0.991 | 1.04639 | 38 | 8/6/6/6/8/6 | 0.0362 | 0.0157 | 0.0101 | PASS |
| w991 | 0.991 | 0.9954 | 1.0275 | 28 | 8/6/6/8/6/6 | 0.0791 | 0.0316 | 0.0104 | PASS |

## 2.5 The local theorem for n = 4 (Prop. "contract" of the paper, source lines 309-333, 341-346, re-derived; no smallness of V is needed)
Let L >= .9954, H <= L^{-3}. Put I = <rho^3>, K' = I^{-1/3}K, c' = h'R(rho'^3) = I^{-4/3}. Blaschke-Santalo gives c'^4 >= <rho'^4><R(rho'^3)^4> >= 1, so I <= 1, and I = <y> >= 1/H. Hence
.991 < L <= rho', h' <= H^{4/3} <= L^{-4} < 1.019. From now on write rho, h, c for rho', h', c', L = .991, H = 1.019, f = rho^3, X = f-1, <X> = 0, z = R f = c/h, w = cx-z >= 0, V = <X^2>, t = Delta z.
 (i) 1-x = D(rho)X, D(v) = 1/(v+v^2+v^3). Test Delta x+3x >= 0 with w >= 0, and w <= H a.grad z (contact, z >= c/H):  c<|a|^2> <= <a.grad z>+3<xw> <= (1+3H/L)<a.grad z> = (1+3H/L)<(1-x)t>
     <= (1+3H/L)D(L)V^{1/2}||t||. As |grad f|^2 <= 9H^8|a|^2 and ||t||^2 = sum lambda_j^2r_j^2||X_j||^2 <= <|grad f|^2>:  ||t|| <= K_1 V^{1/2}, K_1 = 9H^8(1+3H/L)D(L) < 14.506.
 (ii) rho^6-1-2X = X^2 and (rho^6)_2 = 0: ||X_2||^2 = ||(X^2)_2||^2/4 <= (9/4)V^2 (the reproducing kernel of degree 2 has norm 3), and V <= (1-L^3)(H^3-1). So <Xz> >= -Gam V, Gam = 1/7+(1/3-1/7)(9/4)(1-L^3)(H^3-1).
 (iii) P(v) = ∫_1^v (1-u^3)_+ u^{-2} du. For v < 1, P(v)/(v^3-1) and [1-1/v-A_0(v^3-1)]/P(v), A_0 = D(H), are averages of (1-u^3)/(3u^4) (decreasing) and (1-3A_0u^4)/(1-u^3) (increasing) over [v,1]; so with
     J = -P(L)/(1-L^3), l = (D(L)-A_0)/J:  P(rho)^2 <= J X P(rho),  X(1-x) >= A_0X^2+l X P(rho).      (For rho >= 1: P(rho) = 0 and D(rho) >= A_0.)
 (iv) c<X(1-x)>+<Xz> = -<Xw> <= <(1-f)_+ w> <= H<(1-f)_+ a.grad z> = -H<grad P(rho).grad z> = H<P(rho)t>. Hence (A_0-Gam)V <= H<Pt>-l||P||^2/J <= H^2J||t||^2/(4l) <= H^2JK_1^2V/(4l).
 Numbers (exact, lemmas4.py): Gam+H^2JK_1^2/(4l) = .205384 < A_0 = .320981. So V = 0.  QED

----------------------------------------------------------------------------------------------------------------------------------------------------------------------
# Part 3. The finite part: what is checked by which program

| statement | program | arithmetic | result | CPU time in verify_all.log (loaded machine) |
|---|---|---|---|---|
| (F6): H/L < 1.3; 1.5: .172710 > .118565; (F7): .997^{-3} <= 1.02 | lemmas.py | exact rationals | true | < 1 s |
| Conditions (A)-(E) of 1.3 for the 23 files cert_n3/*.json | verify.py | exact rationals, balls of 200 bits | 23 PASS, 0 FAIL | 26 s |
| the 23 boxes cover 10/13 <= L <= .997, H <= min(L^{-2}, 1.3 L) | cover_check.py | exact rationals | complete | < 1 s |
| (G6): H/L < 1.412; 2.5: .205384 < .320981, K_1 < 14.506; (G7): .9954^{-4} < 1.019 | lemmas4.py | exact rationals | true | < 1 s |
| Conditions (A)-(E) of 2.3 for the 13 files cert_n4/*.json | verifyn.py (uses functions of verify.py) | exact rationals, balls of 200 bits | 13 PASS, 0 FAIL | 12 s |
| the 13 boxes cover 1/1.412 <= L <= .9954, H <= min(L^{-3}, 1.412 L) | cover_check4.py | exact rationals | complete | < 1 s |

`verify_all.sh` runs these six programs and prints "THEOREM n = 3: OK", "THEOREM n = 4: OK" only if every program ends without a failure (verify_all.log: run from a copy of this folder in another directory).
A certificate file contains L_1, L_2, H* (decimal numbers, taken exactly), the multipliers "v" (decimal numbers, rounded to 11 digits and then taken exactly; those that must be >= 0 are replaced by their positive part), the
functionals "ax" with their weights "w" (Ze: Z(e), RZe: -R Z(e), X: -Xbar(v), Xl: Xbar(v), Y: Zbar(v)), "kap", and in "opts": J, the degrees D1 (f_1), D2 for n = 3 resp. Dc for n = 4 (phi, psi, phi_0, phi_1), D3 (p, q), Dpsi (Psi), and
k2 = 0 (no information on the marginal parameter k is used). The remaining entries of "opts" and the list "t" are left over from the search. Scaling: M_ik = M[i,k]/g^{d_i+d_k}, M'_ik = M1[i,k]/g^{d_i+d_k} with d = (0,1,2,2,2,1), F_t = Ft/g^2, Psi = (Chebyshev sum)/g, kappa = .999 kap/g^2; phi, psi, phi_0, phi_1, Psi are sums of
T_i(2t-1)T_j(2t'-1), t, t' = the two variables mapped affinely from [1/H*,1/L_1] to [0,1], p_0,...,q_1 are Chebyshev sums in one variable; f_1 is given by its Bernstein coefficients.
Order of the coefficients: M and M' row by row (i <= k); phi, psi, phi_0, phi_1 with the first index for R and the second for x, Psi with the first for x and the second for y, i = 0..D, j = 0..D-i; f_1 with i, j, k for the barycentric coordinates (1/L_1 - x)/b, (x - y)/b, (y - 1/H*)/b, including the multinomial
coefficient (b = 1/L_1 - 1/H*).
The verifiers stop with an error if kappa <= 0, J is odd, or (n = 4) F_t <= 0.

Floating point tests on explicit bodies (not part of the proof; they need numpy, sympy, scipy):
| what | program | result |
|---|---|---|
| (F4) for n = 3: identity (4), its polar version, the Jacobian, the area identity; random polynomials, 3 smooth bodies | identities.py | residuals < 3e-14 |
| chain theorem for n = 4, 5: all m identities, the change of variables, D_j, E_j >= 0, the inequalities (8); random polynomials, 2 smooth bodies each | identities_chain.py | residuals < 1e-12 (n = 4); n = 5 with a coarser quadrature: < 2e-9, total mass of the change of variables 1 - 2.2e-8 |
| the three integrated inequalities in the proof of Proposition 1.3 with the multipliers of A800, N910, C980 on 5 bodies | test_on_bodies.py | all 15 means >= 0 |

# Part 4. Theorems used from outside
Brunn-Minkowski (the (n-1)-th root of the section function is concave): (F6), (G6).
Blaschke-Santalo inequality |S||S°| <= kappa_d^2 for symmetric convex bodies: d = 2 (F5), d = 3 (F7), (G5), d = 4 (2.5).
Funk-Hecke formula (spherical means act on the harmonics of degree j as multiplication by the value of the zonal polynomial P_j) and completeness of the spherical harmonics (Parseval).
Bernstein's inequality |P_j(cos s)| <= (2/(pi j sin s))^{1/2} for Legendre polynomials: tail in 1.3 (n = 3 only; for n = 4 the elementary bound of 2.1 is used).
Elementary facts on convex bodies: Lipschitz continuity and a.e. differentiability of support functions; approximation by smooth bodies with positive curvature; the outer normal map and its Jacobian; Codazzi equations on the sphere.
No use of: the paper's certificates; any bound that depends on unpublished data; results on the Mahler volume of intersection bodies.

----------------------------------------------------------------------------------------------------------------------------------------------------------------------
# Appendix A. The chain of polar charts in every dimension n >= 3, and what it cannot see

m = n-1, x = 1/rho, y = 1/h, a = grad x, q = grad y; R_x = (x^2+|a|^2)^{1/2} (length of the support point of K°), S = y^2 (y^2+|q|^2)^{-1/2} (1/length of the support point of K); <.> = mean over S^{n-1}; K any convex body with
0 in its interior and L <= rho, h <= H; Tri = {(R,x) : 1/H <= x <= R <= 1/L}, w = R^2 - x^2.

**Theorem A.1.** Let phi_0,...,phi_{m-1} be C^1 on Tri with, for j = 1,...,m-1, on Tri
   C_{D_j} := j phi_{j-1} - (m-j) x phi_j + (phi_j)_x w >= 0,        C_{E_j} := j phi_{j-1} + (phi_{j-1})_R w/R - (m-j) x phi_j >= 0.
Then      < J_1(R_x, x) > + < J_2(y, S) > <= 0,      J_1 = -m x phi_0 + (phi_0)_x w,      J_2 = (m phi_{m-1} + (phi_{m-1})_R w/R) R^n / x.
Proof. Let K be smooth with positive curvature, A = Hess x + x Id (positive definite m x m matrix on the tangent space), sigma_i(A) the elementary symmetric functions of its eigenvalues, T_0 = Id, T_i = sigma_i(A) Id - A T_{i-1}
the Newton tensors. By the Codazzi equations div T_i = 0; T_i : A = (i+1) sigma_{i+1}(A), tr T_i = (m-i) sigma_i(A). Integrating div(phi_i(R,x) T_i a) with Hess x = A - x Id and grad R = A a/R (R = R_x) gives
   0 = ∫ { phi_i [(i+1) sigma_{i+1} - (m-i) x sigma_i] + (phi_i)_x a^T T_i a + (phi_i)_R (a^T A T_i a)/R } dsigma,      i = 0,...,m-1.
Let B be the restriction of A to the orthogonal complement of a, D_j = sigma_j(B) (D_0 = 1, D_m = 0), E_j = sigma_j(A) - D_j (E_0 = 0); both are >= 0 (sums of principal minors). With e_1 = a/|a|:
(T_i)_{11} = d sigma_{i+1}/dA_11 = D_i and (A T_i)_{11} = (sigma_{i+1} Id - T_{i+1})_{11} = E_{i+1}. So a^T T_i a = w D_i, a^T A T_i a = w E_{i+1} (for a = 0 choose any e_1; then w = 0). Summing over i and collecting the coefficients of
D_0 = 1, of D_j, E_j (1 <= j <= m-1) and of E_m = det A gives
   0 = <J_1(R_x,x)> + sum_{j=1}^{m-1} ∫ (C_{D_j} D_j + C_{E_j} E_j) dsigma + ∫ (m phi_{m-1} + (phi_{m-1})_R w/R) det A dsigma.
The map theta -> nu = (x theta + a)/R (outer normal at the boundary point theta/x of K) has the Jacobian x det A/R^n, and at nu: 1/h = R, (h^2+|grad h|^2)^{-1/2} = x. So the last integral is <J_2(y,S)>. The middle terms are >= 0.
General K: approximation as in (F4) (J_1, J_2 are continuous in (x,|a|), (y,|q|)).  QED
Examples. n = 3: phi_0 = x, phi_1 = 1: the area identity. n = 4: phi_0 = 2x, phi_1 = 1, phi_2 = 2x/R^2: (8).

**Lemma A.2 (contact points are invisible).** For every chain as in Theorem A.1:  J_1(x,x) + J_2(x,x) <= 0 for all x.
Proof. At R = x (w = 0) the conditions read (m-j) x phi_j <= j phi_{j-1}. Hence phi_{m-1}(x,x) <= x^{-(m-1)} prod_{j=1}^{m-1} j/(m-j) phi_0(x,x) = x^{-(m-1)} phi_0(x,x), and J_1 + J_2 = -m x phi_0 + m x^m phi_{m-1} <= 0. QED
Consequence. In a direction u with x(u) = y(u) in which x and h are differentiable one has a = q = 0 (rho(u)u is the support point of K in the direction u, and u/h(u) is that of K°), so (R_x,x) = (y,S) = (x,x), and such directions
contribute <= 0 to the left side of EVERY inequality of Theorem A.1. Hence, if the laws of (R_x,x) and (y,S) satisfy all these inequalities, they still do after adding any amount of contact points h = rho at any radius: the chain
cannot exclude a "fake body" with many contact points at large radii. For n = 3, 4 this does no harm, because the spectral part with the shortest direction controls them. For large n it is the main difficulty, and there the chain does
not help. (Heuristic computation to leading order for n -> infinity, not used anywhere: every inequality of Theorem A.1 then follows from h >= rho and from the contact inequality in the weaker form |a||q| >= y(x-y) at the same direction.)
What sees contact on a large set is the two-point inequality h(u') >= rho(u) u.u', used through the isoperimetric inequality on the sphere.
