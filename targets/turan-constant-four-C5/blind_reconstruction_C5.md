Curated by Paata Ivanisvili

# Blind reconstruction, N129, fifth text of constructor C (S1–S7)

| statement | verdict | level |
|---|---|---|
| S2 | PROVED | 1 |
| S5 | PROVED | 1 |
| S4 | PROVED (q'(t_k) != 0 is implicit in the normalisation) | 1 |
| S1 | PROVED | 1 |
| S3 (main point) | PROVED | 1 |
| S7 | PROVED | 1 |
| S6 (main point) | PROVED | 1 |

Input: blind_inputs/n129_C5_blind_statements.md (md5 b282217b69b4840ef5e4e603b57faceb). Started: 30 December 2026, 11:10 Pacific. Nothing else on Turan's lemma was opened for this task. What I knew before: I am the author of earlier blind reports on N129 (lines M, P, C3) and remember their methods; I did not open them again. Earlier today, for a task that was closed before any proof was written, I read the statements file n129_T_blind_statements.md (statements only). Its Theorem S(ii), like Claim 2 of C3, is an inequality of the same kind as (6.3) below. "Level 1" is to be read with this in mind.

Notation: n = m+1, S = spread, H = H_Lambda, I(x_1,..,x_n) := I_Lambda(diag(x)), the integral over U(n). "[]" ends a proof.

## S2 — PROVED (also for complex points)

DD = open unit disc. For z, u in DD put A(z,u) = log( |1-z u^-|^2/((1-|z|^2)(1-|u|^2)) ) (u^- = conjugate of u).

**2.1 Grunsky's inequality** (textbook result; short proof for completeness). Let f be holomorphic and univalent in DD. U(z,u) = log[(f(z)-f(u))/(z-u)] is holomorphic in DD x DD (the quotient has no zeros; U(z,z) = log f'(z)); U = sum_{j,k>=0} c_{jk}z^ju^k. Then for all sequences with sum|la_j|^2/j, sum|mu_k|^2/k < infinity and geometric decay
  (2.1) |sum_{j,k>=1} c_{jk}la_jmu_k| <= (sum_j|la_j|^2/j)^{1/2}(sum_k|mu_k|^2/k)^{1/2}.
*Proof.* Finite sequences suffice (limit). Replacing f(z) by f(rz), r < 1, r -> 1, we may take f univalent in a neighbourhood of the closed disc; f(0) = 0. For |w| large let log(1-f(z)/w) = -sum_{j>=1}Ph_j(w)z^j; Ph_j is a polynomial in 1/w without constant term. For w = f(u): log(1-f(z)/f(u)) = U(z,u)+log(1-z/u)+log(u/f(u)), so on |u| = 1
  Ph_j(f(u)) = u^{-j}/j - sum_{k>=0}c_{jk}u^k.
P = sum la_jPh_j is holomorphic outside the Jordan curve f(|u| = 1), also at infinity. Its Dirichlet integral there is >= 0; by Green's formula it is -(1/2i) int_{|u|=1}(P o f)^- d(P o f) = pi( sum_j|la_j|^2/j - sum_{k>=1}k|sum_jc_{jk}la_j|^2 ). So sum_kk|sum_jc_{jk}la_j|^2 <= sum_j|la_j|^2/j, and Cauchy–Schwarz gives (2.1). []

**2.2 Differences.** For z_1, z_2, u_1, u_2, s in DD, by (2.1) with la_j = z_2^j-z_1^j and mu_k = u_2^k-u_1^k or mu_k = ks^{k-1} (terms with j = 0 or k = 0 cancel), and sum_j|z_2^j-z_1^j|^2/j = A(z_1,z_2), sum_kk|s|^{2k-2} = (1-|s|^2)^{-2}:
  (2.2) |U(z_2,u_2)-U(z_2,u_1)-U(z_1,u_2)+U(z_1,u_1)| <= A(z_1,z_2)^{1/2}A(u_1,u_2)^{1/2},
  (2.3) |d/ds[U(z_2,s)-U(z_1,s)]| <= A(z_1,z_2)^{1/2}/(1-|s|^2).
Moreover A = -log(1-d^2), d = |z-u|/|1-zu^-| (pseudohyperbolic distance), and d <= 2r/(1+r^2) if |z|, |u| <= r. So
  (2.4) A(z,u) <= 2 log((1+r^2)/(1-r^2)) for |z|, |u| <= r.

**2.3 Proof of S2.** The expression in the brackets does not change if w is replaced by (al w+be)/(ga w+de) (check for w+be, al w, 1/w). w(DD) is not the whole sphere (DD is not compact), so for a value a outside w(DD) the function 1/(w-a) (w itself if a = infinity) is holomorphic and univalent; we may assume that w is holomorphic. With U for f = w the logarithm is
  (2.5) ell(s,x,x*) = U(s,s)+U(x,x*)-U(s,x)-U(s,x*) = U(x*,x)-U(x*,s)-U(s,x)+U(s,s),
which is continuous and 0 for x = s: the branch of the statement. By (2.2), |ell| <= A(s,x*)^{1/2}A(s,x)^{1/2}, and by (2.4) with r = R this is <= 2 log((1+R^2)/(1-R^2)). The points may be complex with modulus <= R. QED

## S5 — PROVED

F_nu(y) := sum_{j>=0} Ga(nu+1)(-y/4)^j/(j! Ga(nu+1+j)) = Ga(nu+1)(2/y^{1/2})^nu J_nu(y^{1/2}) = prod_{k>=1}(1-y/j_{nu,k}^2), nu > -1 (the product: Watson, Bessel functions, 15.41). From the series
  (5.1) F_nu' = -F_{nu+1}/(4(nu+1)); F_{-1/2}(y) = cos y^{1/2}, F_{1/2}(y) = y^{-1/2}sin y^{1/2}.

**5.1 Divided differences.** Hermite–Genocchi: h[mu_0..mu_r] = (1/r!) E h^{(r)}(sum mu_jD_j), D uniform on the simplex {D_j >= 0, sum D_j = 1}. For h(la) = e^{i la x} the function h[Lambda] of x lies in H and is (ix)^m/m!(1+O(x)). The element of H with g = x^m/m!+O(x^{m+1}) is unique (the difference of two would have a zero of order m+1 = dim H at 0 and solves a homogeneous linear equation of order m+1, so it is 0). So g = i^{-m}h[Lambda].
**5.2 Reduction to squares.** Let the la_j below be different and not 0 (the general case: continuity of divided differences).
 n = 2k, Lambda = {+-la_1..+-la_k}: the two terms of +-la_j in the sum formula of h[Lambda] give (h(la_j)-h(-la_j))/(2la_j prod_{i != j}(la_j^2-la_i^2)); so h[Lambda] = B[la_1^2..la_k^2], B(y) = i y^{-1/2}sin(x y^{1/2}) = ix F_{1/2}(x^2y).
 n = 2k+1, Lambda = {0,+-la_1..+-la_k}: in the same way h[Lambda] = A[0,la_1^2..la_k^2], A(y) = cos(x y^{1/2}) = F_{-1/2}(x^2y) (terms A(la_j^2)/(la_j^2 prod_{i != j}(la_j^2-la_i^2)) and A(0)/prod(-la_i^2)).
 Hermite–Genocchi in the variable y, of order k-1 for B, of order k for A, and (5.1): both derivatives are a constant times x^m F_{k-1/2}(x^2y) (powers of x: 1+2(k-1) = m and 2k = m). Hence
  g(x) = const x^m E F_nu(x^2U), nu = k-1/2 = [n/2]-1/2,
 U = sum la_j^2D_j with D uniform on a simplex with k coordinates (n even), k+1 coordinates, one of them with the value 0 (n odd). So 0 <= U <= mu^2. As F_nu(0) = 1 and g m!/x^m -> 1 for x -> 0, the constant is 1/m!.
**5.3** For 0 <= y < j_{nu,1}^2 every factor of the product is positive and decreasing in y, so F_nu is positive and strictly decreasing there. For 0 <= x < j_{nu,1}/mu we have x^2U <= x^2mu^2 < j_{nu,1}^2; so g(x)m!/x^m = E F_nu(x^2U) is positive and decreasing (strictly, unless Lambda = {0,..,0}; then it is 1). QED

## S4 — PROVED (the zeros of q at T are taken to be simple; see (d))

Notation: f*(z) = conj f(conj z). As Lambda = -Lambda, H* = H. H+ = span for Lambda minus {S/2}, H- = span for Lambda minus {-S/2} = (H+)*, H0 = span for Lambda minus {S/2,-S/2}. The functions x^je^{i la x} are linearly independent and S/2 != -S/2, so H+ and H- intersect in H0. V_k = {f in H: f = 0 on T minus t_k}; dim V_k = 2, V_k* = V_k, q in V_k, q* = q.
**(a)** H+ is the kernel of one linear functional on H, so V_k contains some r != 0 in H+. If r* = ga r or if V_k were in H+, then r or r* would lie in H+ and H-, so in H0, and vanish on T minus t_k: excluded by hypothesis. So r, r* are a basis of V_k, and r is unique up to a factor.
**(b)** Let x be real and r(x) = 0 with order p. Then r* has order p at x (conjugate values on R), so all of V_k vanishes at x with order >= p. By hypothesis x is in T minus t_k and p = 1. So on R: r = d s, d(x) = prod_{j != k}(x-t_j), s real analytic, complex valued, without zeros; s = |s|e^{i al} with real analytic al and |s|. In particular r(t_k) != 0.
**(c)** q = a r+b r*, and q* = q gives b = conj a, a != 0. So q = 2Re(a r) on R. Write a r = (i/2)rh e^{-i th}, rh = 2|a|d|s| real analytic, th = pi/2-al-arg a. Then q = Re(i rh e^{-i th}) = rh sin th. As q(t_k) = 0 and rh(t_k) != 0, th(t_k) is in pi Z; subtracting it from th (and changing the sign of rh if it is an odd multiple of pi) we get th(t_k) = 0, and
  r/q = (i/2a) e^{-i th}/sin th = (i/2a)(cot th-i) on R.
**(d)** q'(t_k) = rh(t_k)th'(t_k). The pole of r/q at t_k is simple iff q'(t_k) != 0; "normalised so that the residue is 1" is understood in this sense (simple zeros of q at T; the other hypotheses do not say it). The residue of r/q is (i/2a)/th'(t_k); so the normalised function r_k has i/(2a) = th'(t_k) =: om_k, a real number, != 0, and r_k/q = om_k(cot th_k-i), th_k = th.
**(e) The sum.** u = q'-i(S/2)q is in H+ (d/dx-iS/2 lowers the multiplicity of S/2 by one). r_1..r_m are in H+, r_k(t_j) = 0 for j != k, r_k(t_k) != 0, and dim H+ = m; so they are a basis of H+ and u = sum_k (u(t_k)/r_k(t_k)) r_k. Here u(t_k) = q'(t_k), and residue 1 means r_k(t_k) = q'(t_k). So u = sum_kr_k, that is
  q'/q - iS/2 = sum_k om_k(cot th_k-i) on R.
Imaginary parts: sum_k om_k = S/2. (Real parts: q'/q = sum om_k cot th_k.) QED
*Remarks.* In (b) only "t_k is not a common zero of V_k" is needed: other common real zeros can be divided out in the same way (this matters for commensurable frequencies, where they always exist by periodicity). If q'(t_k) = 0 for some k, the same proof gives sum om_k = S/2 over the k with q'(t_k) != 0.

## S1 — PROVED

J denotes the interval of the statement, I(x_1,..,x_n) := I_Lambda(diag(x)) (entire, symmetric), Q(s;x,x*;T') := I(s,s,T')I(x,x*,T')/(I(s,x,T')I(s,x*,T')).
**1.1 The determinant.** Let f_1..f_n be the functions x^ke^{i la x} (basis of H), D(x_1..x_n) = det(f_i(x_l)), De(x) = prod_{k<l}(x_l-x_k). Then
  (1.1) D = c_Lambda De(x) I(x), c_Lambda != 0, also for repeated la.
For different la_j the constant is c = i^{n(n-1)/2}prod_{j<k}(la_k-la_j)/prod_{p<n}p! (compare the terms of lowest order at x = 0, I(0) = 1); divide by the differences of those la_j that are going to coincide and pass to the limit: the rows become (ix)^ke^{i la x}/k!.
**1.2 Moving one zero.** Let T' in J^{m-1}; s, x, x* in J, x != x*, s != x, s != x*. Then
  (1.2) d/ds log[ (x*-s)I(s,x*,T') / ((x-s)I(s,x,T')) ] = (x*-x)/((x*-s)(x-s)) Q(s;x,x*;T').
*Proof.* Both sides are continuous in all variables (I != 0 on J^n), so we may assume that T', s, x, x* are m+2 different points. V = {f in H : f(T') = 0} has dimension 2 (by (1.1) D != 0 for different points of J, so the values at n different points are independent functionals). Let p = (p_1,p_2) be a basis of V. [y,z] := D(y,z,T') is antisymmetric and in V in each variable, so [y,z] = ga (p_1(y)p_2(z)-p_1(z)p_2(y)). With [s',z] = d/ds[s,z], [s,s'] = lim_{z->s}[s,z]/(z-s), the identity for 2x2 determinants [s,x][s',x*]-[s,x*][s',x] = [s,s'][x,x*] gives
  d/ds log([s,x*]/[s,x]) = [s,s'][x,x*]/([s,x][s,x*]).
By (1.1), [y,z] = ka pi(y)pi(z)(z-y)I(y,z,T') with pi(y) = prod_{t in T'}(t-y), [s,s'] = ka pi(s)^2I(s,s,T'). Insert this; pi cancels, and pi(x*)/pi(x) does not depend on s. []
**1.3 Monotonicity.** Fix x != x* in J. For s = (s_1..s_m), s_j in J, s_j != x, put G(s) = |I(x*,s)|prod|x*-s_j| / (|I(x,s)|prod|x-s_j|). If s_j and x are on the same side of x*, then (x*-x)/(x*-s_j) > 0, and by (1.2) and Re Q >= 0 the derivative d/ds_j log G is 0 or has the sign of x-s_j. So *G does not decrease when s_j moves towards x* (not reaching x), whatever the other s_i are.
**1.4 One side.** Let I_1 in J be a compact interval with end point x*, E_1 in I_1 compact, x* not in E_1, de = |E_1| > 0. Claim: |p(x*)| <= n(49/60)^{1/2}(4|I_1|/de)^m max_{E_1}|p|.
 Let c_0 < .. < c_m be points of [0,de] where |D| is maximal on [0,de]^n (Fekete points of H; the maximum is > 0). Let M(y) = |E_1 cap (-inf,y]|, continuous and non-decreasing from 0 to de. For every c in [0,de] there is y in E_1 with M(y) = c (c > 0: the smallest y with M(y) = c; c = 0: the largest one; E_1 is closed). Choose y_j in E_1 with M(y_j) = c_j. Then y_0 < .. < y_m, D(y_0..y_m) != 0, and p(x*) = sum_k p(y_k)l_k(x*), l_k in H, l_k(y_j) = de_{jk}; by (1.1) |l_k(x*)| = G(y_j, j != k) with x = y_k.
 Fix k. Move every y_j, j != k, towards y_k to y_j' = y_k+(c_j-c_k); possible, as |c_j-c_k| = |E_1 cap [y_j,y_k]| <= |y_j-y_k|, same sign, c_j != c_k. By 1.3, |l_k(x*)| <= |l_k'(x*)|, l_k' the Lagrange function of the nodes y_k-c_k+c_j (j = 0..m). H is invariant under translations, so these nodes are Fekete points of F_k = [y_k-c_k, y_k-c_k+de], and max_{F_k}|l_k'| = 1. F_k is in the convex hull of E_1 (c_k = M(y_k) <= y_k-min E_1, de-c_k <= max E_1-y_k), so in I_1. The permitted inequality for F_k in I_1: |l_k'(x*)| <= (49/60)^{1/2}(4|I_1|/de)^m. Sum over the n values of k. []
**1.5 End.** Let E in I be measurable, |E| > 0. By inner regularity we may take E compact. Let |p(x*)| = max_I|p|; if x* is in E there is nothing to prove. x* divides I into I_1, I_2 and E into E_1, E_2; as |E_1|+|E_2| = |E|, |I_1|+|I_2| = |I|, for one i |E_i| > 0 and |E_i|/|I_i| >= |E|/|I|. Apply 1.4 to it. QED

## S3 — PROVED (with 0.64)

If S = 0, then I_Lambda(X) = e^{i la tr X}, Q = 1, and S1 with J = R gives the claim. Let S > 0. By translation (I(x+a) = e^{ia tr Lambda}I(x)) and scaling (x -> x/r, Lambda -> r Lambda) let cm/(2S) = 1 and let 0 be the centre of I: I = [-R_0,R_0], R_0 = |I|/2 <= 0.32cm/S = 0.64. DD = unit disc; by hypothesis (Z): *a function f != 0 of H has at most m zeros in DD.*
**3.1 I_Lambda has no zeros on DD^n.** If D(x) = 0 for different points x_l in DD, some f != 0 in H vanishes at these m+1 points, against (Z). So by (1.1) the zero set N of I in DD^n is contained in the union of the sets P_{kl} = {x_k = x_l}. If N is not empty, it has pure dimension n-1 (one equation, I(0) = 1), so it contains an open part of some P_{kl}; P_{kl} is connected, so I = 0 on P_{kl} by the identity theorem, but 0 is in P_{kl} and I(0) = 1. Contradiction.
**3.2 The quotient w.** Let T' in DD^{m-1}, pi(z) = prod_{t in T'}(z-t), V = {f in H : f/pi holomorphic in DD}. dim V >= 2; it is 2 and the f/pi, f in V, have no common zero in DD, since otherwise some f != 0 in V would have m+1 zeros in DD. For the same reason, with a basis p_1, p_2 of V, w = p_1/p_2 takes every value of the sphere at most once: w is meromorphic and univalent in DD. A value a is omitted (2.3); choosing the basis suitably we may take a = infinity: p_2/pi has no zeros in DD and w is holomorphic. As in 1.2, D(x,y,T') = const p_2(x)p_2(y)(w(x)-w(y)) if the points of T' are different, and with (1.1)
  (3.1) log I(x,y,T') = U(x,y)+al(x)+al(y)+const, U(x,y) = log[(w(x)-w(y))/(x-y)], al = log(p_2/pi), x, y in DD.
If T' has coinciding points, (3.1) holds too: (x-y)pi(x)pi(y)I(x,y,T') is a limit of such determinants, so it is antisymmetric, in V in each variable and not 0; hence it is const(p_1(x)p_2(y)-p_1(y)p_2(x)).
Consequently Q(s;x,x*;T') = exp ell(s,x,x*) with ell from (2.5) for this w, and by 2.3
  (3.2) |ell| <= M(r) := 2 log((1+r^2)/(1-r^2)) if s, x, x* are complex with modulus <= r < 1, T' in DD^{m-1}.
**3.3 The imaginary part.** Let R = 0.642, J = (-R,R) (contains I), s, x, x* in J, T' in J^{m-1}. For complex z, |z| < 1/R, let ph(z) = ell(zs,zx,zx*) for the points zT'. It is holomorphic: the logarithm of the holomorphic function Q(zs;zx,zx*;zT') without zeros, with ph(0) = 0. Moreover ph(z) = O(z^2): by (2.5) and (3.1) ell(s,x,x*) = int_s^{x*}int_s^x d^2 log I(y,u,T')/dydu du dy. For real X we have conj I(X) = I(-X), so conj ph(z) = ph(-z) for real z (two continuous logarithms of the same function on (-1/R,1/R), both 0 at 0). Hence
  Im ell(s,x,x*) = Im ph(1) = (ph(1)-ph(-1))/(2i) = -i ph_o(1), ph_o(z) = (ph(z)-ph(-z))/2.
ph_o is odd and O(z^2), so ph_o(z)/z^3 is holomorphic. For r in (R,1), by (3.2) and the maximum principle on |z| <= r/R:
  |Im ell| <= (R/r)^3 M(r). With r = 0.82: M(r) = 2 log(1.6724/0.3276) < 3.2606, r^3 > 0.5513, R^3 < 0.26461: |Im ell| < 1.566 < pi/2.
**3.4** So Re Q = e^{Re ell}cos(Im ell) > 0 for all s, x, x* in J, T' in J^{m-1}, and I != 0 on J^n. S1 for this J and the closure of I gives the claim. QED

## S7 — PROVED (for all n; for n >= N_0, N_0 absolute, even with C = 1)

For a list L of N >= 2 real numbers let ph_L(y) = mean of exp(iy sum la_jD_j), D uniform on the simplex; by 5.1 ph = ph_Lambda. L+la is the list with one more element la.
**7.1 Contour formula.** The divided difference of e^{iy zeta} is a contour integral; with w = iy zeta, P_L(w) = prod_{la in L}(w-iy la), y > 0:
  (7.1) ph_L(y) = ((N-1)!/(2 pi i)) oint e^w P_L(w)^{-1}dw (contour around all iy la_j).
Differentiation, and oint d(e^wP_L^{-1}) = 0, give
  ph_L' = (i/N)sum_j la_j ph_{L+la_j},  ph_L = (1/N)sum_j ph_{L+la_j},  d/dla ph_{L+la} = (iy/(N+1))ph_{L+la+la}.
**7.2 Criterion.** Let ph_L(y) != 0 and Re[ph_{L+la+la}(y)/ph_L(y)] >= 0 for all la in [min L, max L]. Then (log|ph_L|)'(y) <= 0. *Proof.* r(la) = ph_{L+la}(y)/ph_L(y): sum_jr(la_j) = N, Im r is non-decreasing on the hull of L, sum_jIm r(la_j) = 0; by Chebyshev's sum inequality sum la_jIm r(la_j) >= 0, and (log|ph_L|)' = -(1/N)sum la_jIm r(la_j). []
**7.3 Lemma.** There is an absolute N_0: for N >= N_0, spread S > 0, 0 < yS <= 0.44N the hypotheses of 7.2 hold.
*(a) Saddle point.* Let tau = y/N, tau S <= 0.44. There is om = a+ib with 0.737 <= a <= 1, (1/N)sum 1/k_j = 1, k_j = a+ix_j, x_j = b-tau la_j, and |b-tau la| <= 0.44 for la in the hull of L. *Proof.* For si in [0,tau] consider (1/N)sum 1/(om-i si la_j) = 1, Re om > 1/2. For a solution let x_j = b-si la_j: mean of a/(a^2+x_j^2) = 1, mean of x_j/(a^2+x_j^2) = 0. So the x_j do not all have the same strict sign, |x_j| <= si S <= 0.44; 1 <= 1/a; and a/(a^2+0.44^2) <= 1, that is a^2-a+0.1936 >= 0, so a >= 1/2+(0.0564)^{1/2} > 0.737. The derivative in om is -mean k_j^{-2}, Re k_j^{-2} = (a^2-x_j^2)/(a^2+x_j^2)^2 > 0. So the set of si with a solution is open in [0,tau] (implicit functions), closed (the solutions stay in a compact part of Re om > 1/2) and contains 0 (om = 1). []
*(b) The line.* In (7.1) take the line w = N(om+iv), v in R (the poles are to the left, |e^wP^{-1}| = O(|w|^{-N}) there). With W(v) = prod_je^{iv}/(1+iv/k_j), k = a+i(b-tau la), the common factors cancel:
  (7.2) ph_{L+la+la}(y)/ph_L(y) = ((N+1)/N) int W(v)(k+iv)^{-2}dv / int W(v)dv.
*(c) Size of W.* |W(v)| = exp(-N(F(v)-F(0))), F(v) = mean (1/2)log(a^2+(x_j+v)^2), F' = mean of h(x_j+v), h(x) = x/(a^2+x^2), F'(0) = 0. Let v > 0. If all x_j+v <= a, then h(x_j+v) > h(x_j) (h increases on [-a,a]), so F'(v) > 0. If some x_i+v > a, then all x_j+v > a-0.44 > 0, so F'(v) > 0. In the same way F' < 0 for v < 0. For |v| <= 0.1: F'' = mean (a^2-X^2)/(a^2+X^2)^2, |X| <= 0.54, so F'' >= 0.15. For |v| >= 4: |1+iv/k_j| >= (|v|-0.44)/1.1 >= 0.8|v|. So
  |W(v)| <= exp(-0.075Nv^2) (|v| <= 0.1), <= exp(-0.00075N) (0.1 <= |v| <= 4), <= (0.8|v|)^{-N} (|v| >= 4); int|v||W|dv = O(1/N).
*(d) Laplace.* For |v| <= 0.1, as mean 1/k_j = 1: W(v) = exp(-Nka v^2/2+th), ka = mean k_j^{-2}, |th| <= 1.7N|v|^3, 0.15 <= Re ka, |ka| <= 1.85. By |e^A-e^B| <= |A-B|max(|e^A|,|e^B|) and v = u/N^{1/2}: N^{1/2}int W dv = (2 pi/ka)^{1/2}+O(N^{-1/2}), and |2 pi/ka|^{1/2} > 1.8. So |int W dv| >= N^{-1/2} for large N; in particular ph_L(y) != 0.
*(e)* |(k+iv)^{-2}-k^{-2}| <= 2|v|/a^3 <= 5|v|. So (7.2) is ((N+1)/N)(k^{-2}+O(N^{-1/2})), and Re k^{-2} >= (0.737^2-0.44^2)/1.1936^2 > 0.2. All O-constants are absolute. []
**7.4 End.** S = 0: |ph| = 1. Let S > 0. If n >= N_0: Sy <= 0.44cm < 0.44n (c <= 1), so by 7.2, 7.3 |ph| is non-increasing on (0,0.44cm/S]. If n < N_0: we may take S = 1, Lambda in [0,1]^n (translation: only a factor of modulus 1; scaling). |ph_Lambda(y)| is continuous on the compact set of all (Lambda,y), 0 <= y <= 0.44cm, max La-min La = 1. It has no zero there: ph(y) = 0 would give g the zero 0 of order m and the zero y, that is m+1 zeros in the open disc of radius cm/(2S) about y/2. So |ph| >= eta_n(c) > 0; also |ph| <= 1. Take C = max(1, max_{2<=n<N_0}1/eta_n(c)). QED

## S6 — PROVED (C = the constant of S7)

I(x_1..x_n) = I_Lambda(diag(x)) as before; the interval is called K here: K = [-R,R] after translation. Let first S > 0; scale so that cm/(2S) = 1; then |K| <= 0.44cm/S gives R <= 0.44. By 3.1, 3.2 (they use only (Z)): I != 0 on DD^n, and for T' in DD^{m-1} (3.1) holds with a univalent w. So by (2.2), (2.3), with B(x,s;T') := d^2 log I(x,s,T')/dxds, for real points of K:
  (6.1) |int_{s_1}^{s_2}int_{x_1}^{x_2}B dx ds| <= A(x_1,x_2)^{1/2}A(s_1,s_2)^{1/2},  |int_{x_1}^{x_2}B(x,s;T')dx| <= A(x_1,x_2)^{1/2}/(1-s^2).
By (2.4), A <= A_0 := 2 log((1+R^2)/(1-R^2)) on K, and
  (6.2) th := 2R A_0^{1/2}/(1-R^2) <= 0.967 < 1 (increasing in R; R = 0.44: A_0 = 0.7843).
**6.1 Proposition.** Let q != 0 in H have the zeros t_1..t_m in K (with multiplicity). Then for x, x* in K
  (6.3) |q(x*)| prod_j|x-t_j| <= C |K|^m |q(x)|, C the constant of S7.
*Proof.* Up to a factor, q(z) = prod(z-t_j)I(z,t): the right side is in H (limit of determinants), is not 0 and has these zeros; two non-proportional functions of H with these zeros would have a combination with m+1 zeros in DD. We may assume x != t_j, x* != t_j, x != x*. Then (6.3) is Om(t) <= log C, where
  Om(t) = sum_j log(|x*-t_j|/|K|) + log|I(x*,t)| - log|I(x,t)|, t in K^m.
*Step 1: zeros to the ends of K.* dOm/dt_j = 1/(t_j-x*)+Re int_x^{x*}B(y,t_j;T')dy; by (6.1), (6.2) |x*-t_j| times the integral is at most 2R A_0^{1/2}/(1-R^2) < 1. So dOm/dt_j has the sign of t_j-x*, and Om increases when the t_j < x* are moved to -R and the t_j > x* to R, one after another. So we may assume that k of the t_j are -R and m-k are R (k = 0 if x* = -R, k = m if x* = R).
*Step 2.* By the reflection z -> -z, Lambda -> -Lambda (the hypothesis on c is for all lists) let x < x*. Put La(t) = log|I(x*,t)|-log|I(x,t)| and xi = (x*+R)/(2R) in (0,1]. If we now replace the m-k entries R of t by -R, one after another, La changes each time by at most A(x,x*)^{1/2}A_0^{1/2}. Here A(x,x*) <= A(-R,x*) (x -> the pseudohyperbolic distance to x* is monotone), and A(-R,x*) = 2 log cosh d <= d^2 with d = int_{-R}^{x*}dy/(1-y^2) <= 2R xi/(1-R^2). So each change is at most th xi, and
  Om(t) <= La(-R,..,-R) + k log xi + (m-k)[th xi+log(1-xi)] <= La(-R,..,-R),
as log(1-xi) <= -xi (for xi = 1 we have k = m).
*Step 3.* I(z,-R,..,-R) = e^{-iR tr Lambda}I(z+R,0,..,0), and I(y,0,..,0) = ph(y) of S7: by (1.1) y^mI(y,0,..,0) is, up to a factor, the function g. So La(-R,..,-R) = log|ph(x*+R)|-log|ph(x+R)| <= log C by S7, as 0 <= x+R < x*+R <= |K|, S|K| <= 0.44cm (ph(0) = 1 is the limit y_1 -> 0). []
**6.2 End of the proof.** Let E in K be compact, cap E > 0, mu its equilibrium measure: a probability measure on E without atoms, and by Frostman's theorem int log|x-t|dmu(x) >= log cap E for all t in C. E is infinite and functions != 0 of H have finitely many zeros in K; so D of 1.1 does not vanish identically on E^n. Let (x_0..x_m) in E^n be a point where |D| is maximal, q_k(z) = D with x_k replaced by z. Then q_k in H, max_E|q_k| = |q_k(x_k)| > 0, q_k has the zeros x_j, j != k, and p(x*) = sum_k p(x_k)q_k(x*)/q_k(x_k) for p in H.
Let x* in K, q_k(x*) != 0. (6.3) for q = q_k, x in E, t = (x_j)_{j != k}: log|q_k(x)| >= log|q_k(x*)|-log C-m log|K|+sum_{j != k}log|x-x_j|. Integrate with mu:
  log max_E|q_k| >= int log|q_k|dmu >= log|q_k(x*)| - log C - m log|K| + m log cap E.
So |q_k(x*)/q_k(x_k)| <= C(|K|/cap E)^m, and |p(x*)| <= Cn(|K|/cap E)^m max_E|p|. 
S = 0: I(x) = e^{i la tr x}, |I| = 1, (6.3) holds with C = 1 (|x*-t_j| <= |K|), and the end is the same. QED

## Summary, checks, and what was not checked

- All seven statements are proved at level 1, with the constants of the statements file. Order of dependence: S2 -> S3 (with S1); S2, S7 -> S6. S4 and S5 are not used in the other proofs.
- Main ideas. S3: S2 alone gives |arg Q| <= pi/2 only for S|I| <= 0.61cm; the imaginary part of log Q is the odd part of z -> log Q(zX), which vanishes to third order at 0, and Schwarz's lemma then gives 0.64. S6: every zero moves to an end of the interval (this is where 0.44 is used), then S7 for one m-fold zero, then the equilibrium measure. S7: |ph| decreases as soon as Re(ph_{L+la+la}/ph_L) >= 0, which holds for large n by a uniform saddle point estimate; small n by compactness.
- S4: "normalised so that the residue is 1" presupposes simple zeros of q at T; this does not follow from the other hypotheses as far as I see, and I read it as a hypothesis.
- More than stated: S7 and S6 hold with C = 1 for n >= N_0 (N_0 absolute, not computed); c enters S7 only through n < N_0.
- After writing I read all proofs again. Numerical checks (not part of the proofs): S5 for n = 4, 5 (40 digits); S4 for a random T, m = 4 (omega_k constant on R, sum = S/2); (1.2) in about 500 random cases; (6.3) and the monotonicity of |ph| in about 500 and 300 random cases with c = 1, no violation; the numbers 0.64 and 0.44.
- Quoted, not proved again: the determinant formula and the interval inequality (permitted in the input), Hermite-Genocchi, the product formula for J_nu, Frostman's theorem. The Grunsky inequality is proved in 2.1.
- Not done: no formal verification, no comparison with the constructor's text (not opened), N_0 and C(c) not computed. I know my own earlier blind reports on N129; the step "move the zeros to the ends" was used there too.

Finished: 30 December 2026, 11:25 Pacific.
