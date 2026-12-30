Curated by Paata Ivanisvili

# Blind reconstruction, N129, target turan-constant-four-M, third text

| statement | verdict | level |
|---|---|---|
| Lemma 1 | PROVED | 1 |
| Theorem 1 (criterion with phases) | PROVED (even V_m <= V_{m-1}) | 1 |
| Lemma 2 | PROVED (g non-constant is implicit) | 1 |
| Lemma 3 | PROVED | 1 |
| Theorem 2 (stability) | PROVED | 1 |
| Example | PROVED | 1 |

Input: blind_inputs/n129_M3_blind_statements.md (md5 d1e49d5756b1abafa4f01d1488d42267). Started: 30 December 2026, 11:42 Pacific. Not opened: targets/turan-constant-four-M, n129_M3_audit_version, n129_M3_audit_hostile.md. What I knew before: I wrote earlier blind reports on N129 (lines M, P, C3, C5) from statements files only, and I remember their methods; they were not opened again.

## 0. Notation and two simple facts

pi_X(z) = prod_{x in X}(z-x). "f vanishes on X" means: pi_X divides f (zeros with multiplicity). V_X = {f in H_Lambda : f vanishes on X}. Given: q_{Lambda,T} is in V_T, and for |X| = m+1: I(Lambda;X) = 0 iff V_X != 0.
**(F1)** Let |T| = m and I(Lambda;T,y) != 0 for some y. Then V_T is spanned by q_{Lambda,T}, which is != 0. (dim V_T >= 1; if dim V_T >= 2, some f != 0 in V_T has (f/pi_T)(y) = 0, so I(Lambda;T,y) = 0. And q_{Lambda,T}/pi_T = I(Lambda;T,.) is not 0 at y.)
**(F2)** I(th Lambda;X) = I(Lambda;th X) (definition), for complex th; so d/dth|_{th=1} log I(th Lambda;X) = sum_{x in X} x d/dx log I(Lambda;X).

## Lemma 1 — PROVED

Write q = q_{Lambda,T}, u_k = q_{Lambda',T_k} in H_{Lambda'}, c_k = I(Lambda;T,t_k)/I(Lambda';T). From the definitions
  (1.1) R_k q = c_k u_k, h_k(t_k) = 1 (symmetry: I(Lambda';T_k,t_k) = I(Lambda';T)).
All functions below depend continuously on T as long as I(Lambda;T,t_k) != 0, I(Lambda';T) != 0 (open conditions). So we may assume that the t_k are different.
**First formula.** Both q'-i lambda q and sum_k c_ku_k lie in H_{Lambda'} (d/dx-i lambda lowers the multiplicity of lambda by one). At t_k: (q'-i lambda q)(t_k) = q'(t_k) = I(Lambda;T,t_k)prod_{j != k}(t_k-t_j), and sum_jc_ju_j(t_k) = c_ku_k(t_k) = c_kI(Lambda';T)prod_{j != k}(t_k-t_j), the same number. So the difference is an element of H_{Lambda'} which vanishes on T, |T| = |Lambda'|; as I(Lambda';T) != 0 it is 0. Division by q (q != 0 by (F1)) and (1.1): q'/q-i lambda = sum_kR_k.
**Second formula.** Claim:
  (1.2) d/dt_k log I(Lambda;T,x) = -(h_k(x)-1)/(x-t_k)+C_k, C_k independent of x.
Consider f = dq/dt_k + c_ku_k as a function of x. It is in H_Lambda (q is in H_Lambda for all T), dq/dt_k = (dI/dt_k)pi_T - I pi_{T_k}; so f vanishes on T_k, and at x = t_k: -I(Lambda;T,t_k)pi_{T_k}(t_k)+c_kI(Lambda';T)pi_{T_k}(t_k) = 0. So f is in V_T, and by (F1) f = C_kq with C_k independent of x. Divide by q: d/dt_k log I - 1/(x-t_k) = -R_k+C_k. This is (1.2). (For coinciding t_k: C_k = f(x_0)/q(x_0), q(x_0) != 0, is continuous in T.)
The first formula says d/dx log I(Lambda;T,x) = q'/q-sum_k1/(x-t_k) = i lambda+sum_k(h_k-1)/(x-t_k). With (F2) for X = (T,x):
  d/dth|_{th=1} log I(th Lambda;T,x) = i lambda x+sum_k x(h_k-1)/(x-t_k)-sum_kt_k(h_k-1)/(x-t_k)+sum_kt_kC_k = i lambda x+sum_kh_k(x)+C,
C = -m+sum_kt_kC_k. QED (That T is real is not needed.)

## Lemma 0 (auxiliary; existence of maxima, every real b)

N(q) := int log|q|dw_E, so D_E(q;b) = log|q(b)|-N(q).
**(a)** *If entire functions q_j converge locally uniformly to q != 0, then N(q_j) -> N(q), a finite number.* Let G be a bounded open neighbourhood of the convex hull of E with q != 0 on its boundary (a disc). By Hurwitz q_j has for large j as many zeros in G as q; q_j = P_jv_j, P_j the monic polynomial of these zeros, P_j -> P, v_j -> v uniformly on E, v != 0 on E. And t -> int log|x-t|dw_E(x) is continuous on C, as the density of w_E is at most a constant times sum dist^{-1/2} (so int_{|x-t|<r}|log|x-t||dw_E -> 0 for r -> 0, uniformly in t). []
**(b)** *For every S > 0, b real, D_E(q;b) attains its supremum over Lambda in [0,S]^{m+1}, q in H_Lambda, q(b) != 0; the same for a fixed Lambda.* The functions e_j(x) = (ix)^j/j! * mean of exp(ix sum_{i<=j}la_iD_i) (D uniform on a simplex; divided differences of e^{i la x}), j = 0..m, are in H_Lambda and linearly independent (orders 0..m at x = 0), so a basis, and depend continuously on Lambda. By (a) (Lambda,a) -> D_E(sum a_je_j;b) is upper semicontinuous on the compact set [0,S]^{m+1} x {|a| = 1} (value -inf if q(b) = 0). []
**(c)** *For every real Lambda and every real b the maximum of D_E(q;b) over q in H_Lambda, q(b) != 0, is attained by some q with at least m zeros in E.* (Given for b <= min E; here a proof for all b, needed in Theorem 2.) Let M be the maximum. Suppose the assertion is false; let q be a maximiser with the largest possible number r < m of zeros in E, T_E the list of these zeros. dim V_{T_E} >= m+1-r >= 2; take f in V_{T_E} not proportional to q. u = f/q is holomorphic near E, finite at b, not constant. For ze in C
  D_E(f-ze q;b) = M+de(ze), de(ze) = log|u(b)-ze|-int log|u(x)-ze|dw_E(x) <= 0.
Let G be the unbounded component of C minus u(E). de is subharmonic in G and tends to 0 at infinity (harmonic there), de <= 0; by the maximum principle in G u {inf} de = 0 on G; in particular u(b) is not in G. The boundary of G lies in u(E) and has more than one point (otherwise the compact set C minus G would have a one-point boundary, so be one point, and u would be constant on E). Take p in the boundary of G, p != u(b). By (a) de is continuous at p, so de(p) = 0: f-pq = q(u-p) is a maximiser, not 0 at b, and vanishes at T_E and at some x_0 in E with u(x_0) = p (one more zero). Contradiction. []

## Theorem 1 — PROVED (even V_m <= V_{m-1})

*Reading of the hypothesis:* for every extremal q and every choice of m of its zeros T in E there is lambda with (Ph1), (Ph2). By (Ph1), I(Lambda;T,.) is not 0, so by (F1) q = const q_{Lambda,T} is automatic.
**2.1 Extremal.** By Lemma 0 (b) the supremum V_m is finite and attained for some Lambda in [0,S]^{m+1}, and by the given fact (or Lemma 0 (c)) for this Lambda by some q with at least m zeros in E. Let T be m of them, lambda as in the hypothesis; q = q_{Lambda,T} without loss of generality; D_E(q;b) = ml+V_m. As b <= min E and q(b) != 0: b < t_k <= b+L. By (Ph1) and t_k in E, Lemma 1 applies, and the h_k are continuous on E u {b}.
**2.2 Variation of the scale.** By (Ph1) and compactness I(th Lambda;T,x) != 0 for x in E u {b} and th near 1, so th -> D_E(q_{th Lambda,T};b) is differentiable at th = 1, also under the integral. For th < 1 near 1, th Lambda is in [0,S]^{m+1}, so D_E(q_{th Lambda,T};b) <= ml+V_m, with equality for th = 1: the derivative at th = 1 is >= 0. By Lemma 1 (Re(i lambda x) = 0 for real x; C cancels, as w_E has mass 1)
  (2.1) sum_k int Re h_k dw_E <= sum_k Re h_k(b).
**2.3 Choice of k.** Let c_k = cos^+(arg h_k(b)) (0 if h_k(b) = 0), A_k = ((t_k-b)/L) int|h_k|dw_E. By (Ph2) and (2.1)
  (2.2) sum_k c_kA_k <= sum_k int Re h_k dw_E <= sum_k Re h_k(b) <= sum_k c_k|h_k(b)|.
If all c_k = 0, all terms are 0; by (Ph2) Re h_k >= 0 on E, so Re h_k = 0 on E (continuity, positive density of w_E), against h_k(t_k) = 1. So some c_k > 0, and by (2.2) there is k with
  c_k > 0 and A_k <= |h_k(b)|; h_k(b) != 0.
**2.4 Removal of lambda and t_k.** For this k let p = R_kq = c q_{Lambda',T_k} (see (1.1)), p in H_{Lambda'}, Lambda' in [0,S]^m, p(b) = h_k(b)q(b)/(b-t_k) != 0. So D_E(p;b) <= (m-1)l+V_{m-1}, and as log|p| = log|q|+log|h_k|-log|x-t_k|,
  ml+V_m = D_E(q;b) = D_E(p;b) + int log|h_k|dw_E - int log|x-t_k|dw_E - log|h_k(b)| + log(t_k-b).
Here int log|h_k|dw_E <= log int|h_k|dw_E (Jensen), -int log|x-t_k|dw_E <= log(4/|E|) = l-log L (property of w_E). So
  ml+V_m <= (m-1)l+V_{m-1}+l+log( A_k/|h_k(b)| ) <= ml+V_{m-1}.
So V_m <= V_{m-1} <= max(0,V_{m-1}). QED (For m = 1: H_{Lambda'} = C e^{i la x}, V_0 = 0.)
*Remark (weaker reading).* If the hypothesis is required only for extremal q that are of the form const q_{Lambda,T}, one has to know that such a q exists. Take a maximiser for Lambda with the largest number M >= m of zeros in E, Z their list; the argument of Lemma 0 (c) gives dim V_Z = 1. If M = m, then T = Z has the required form, and the proof above applies. If M > m and some T in Z with |T| = m has dim V_T = 1 (always so if the zeros in Z are simple), then q = const q_{Lambda,T}, but (Ph1) fails at the points of Z minus T, so the hypothesis of the theorem is not satisfied. Not covered under this reading: M > m, multiple zeros in E, dim V_T >= 2 for all T. I suggest to state the hypothesis for all extremal q with m zeros T in E.

## Lemma 2 — PROVED (for non-constant g; this is implicit in the formula)

Let u = q_{Lambda_0 u alpha,T_0}, v = q_{Lambda_0 u beta,T_0}, g = u/v. The hypotheses of Lemma 1 for lambda = alpha (Lambda' = Lambda_0 u beta) and the zero y: I(Lambda;T,y) != 0, I(Lambda';T) != 0. By (1.1) for the zero y, R q_{Lambda,T} = c v, c != 0 a constant; and R = h/(x-y), h(y) = 1, has a simple pole with residue 1 at y.
V := V_{T_0} in H_Lambda contains u, v and q_{Lambda,T}. As I(Lambda;T_0,y,y) != 0, the m+1 linear conditions "f vanishes on T_0 u {y,y}" on the (m+1)-dimensional space H_Lambda are independent; so dim V = 2, and W = {f in V : (f/pi_{T_0})(y) = 0} has dimension 1; it is spanned by q_{Lambda,T}. (v/pi_{T_0})(y) = I(Lambda';T) != 0. Assume first that u, v are linearly independent. Then u-g(y)v is in W and is not 0, so q_{Lambda,T} = c'(u-g(y)v), c' != 0, and
  R = cv/(c'(u-g(y)v)) = (c/c')/(g(x)-g(y)).
Residue 1 at the simple pole y gives g'(y) != 0 and c/c' = g'(y). So R(x) = g'(y)/(g(x)-g(y)). QED
*When is g constant?* Exactly if alpha = beta or I(Lambda_0;T_0) = 0; then the right side has no meaning. (If u = c v and alpha != beta: for c != 0, v lies in H_{Lambda_0 u alpha} and H_{Lambda_0 u beta}, so in H_{Lambda_0}; if u = 0, the elements of H_{Lambda_0 u alpha} vanishing on T_0 have dimension >= 2 by (F1), so one != 0 lies in H_{Lambda_0}; in both cases I(Lambda_0;T_0) = 0. Conversely, f != 0 in H_{Lambda_0} vanishing on T_0 is proportional to v, and to u if u != 0.) For alpha = beta the formula holds with g = d/dalpha log q_{Lambda_0 u alpha,T_0} if this is not constant (limit; the right side does not change for g -> Ag+B).

## Lemma 3 — PROVED

Here E in [0,1]. Fix k, t = t_k in (0,1], ps = arg h_k, so ps(t) = 0, |ps(x)-ps(x')| <= g|x-x'|, |ps| <= g <= 1 < pi/2 on [0,1]. If h_k(x) = 0 or cos^+ is replaced by 0 (h_k(0) = 0), the inequality is trivial (cos ps(x) > 0). So we need cos ps(x) >= t cos ps(0), 0 <= x <= 1.
**x >= t:** |ps(x)| <= 1-t, cos ps(x) >= 1-(1-t)^2/2 >= t, for every t.
**x < t, ps monotone on [0,t]:** |ps(x)| <= |ps(0)|, so cos ps(x) >= cos ps(0) >= t cos ps(0).
**x < t, t <= 1-g^2/5:** let P = |ps(x)| <= g(t-x). Then |ps(0)| >= P-gx >= 2P-gt. So it is enough that cos P >= t cos((2P-gt)^+), 0 <= P <= gt. Put c = gt/2 <= 1/2.
 P <= c: cos P >= 1-g^2t^2/8 >= 1-g^2/5 >= t.
 P = c+s, 0 <= s <= c, t <= 0.41: cos P >= 1-0.41^2/2 > t.
 P = c+s, 0 <= s <= c, t > 0.41: cos 2s <= 1-2s^2+(2/3)s^4 <= 1-(11/6)s^2 (s^2 <= 1/4). So cos P-t cos 2s >= 1-t-[(c+s)^2/2-(11/6)ts^2]. With r = 11t/3 > 1 the bracket is at most its maximum over real s: (c^2/2) r/(r-1) = (g^2/8) 11t^3/(11t-3), and this increases for t > 9/22, so it is <= (11/64)g^2 < g^2/5 <= 1-t. QED

## Example — PROVED

Let k = (m+1)/2, Lambda = (0^m,S), X = (0^k,1^k). With U Haar distributed in U(2k), tr(Lambda U X U*) = S sum_{j: x_j = 1}|U_{1j}|^2 = S B. The vector (|U_{1j}|^2)_j is uniform on the simplex with 2k coordinates, so B has the law Beta(k,k), and Y = 2B-1 has the density const (1-y^2)^{k-1} on [-1,1]. By Poisson's integral J_nu(a) = (a/2)^nu/(pi^{1/2}Ga(nu+1/2)) int_{-1}^1(1-y^2)^{nu-1/2}e^{iay}dy with nu = k-1/2 = m/2, a = S/2:
  I(Lambda;X) = E e^{iSB} = e^{iS/2}E e^{i(S/2)Y} = e^{iS/2}Ga(m/2+1)(4/S)^{m/2}J_{m/2}(S/2).
For S = 2j_{m/2,1} this is 0. QED (m = 1: S = 2 pi, the function 1-e^{2 pi ix} vanishes at 0 and 1. As j_{nu,1} = nu+O(nu^{1/3}), S = m(1+o(1)): so the hypothesis of Theorem 2 can hold only if s_1+kappa_0 <= 1.)

## Theorem 2 — PROVED

ka = kappa_0, Om = {dist(z,[0,1]) < ka}, Om' = {dist(la,[0,s_1m]) <= ka m} (convex). Let m >= m_0. Hypothesis: (Z) *for Lambda in Om'^{m+1} no f != 0 in H_Lambda has m+1 zeros in Om; so I(Lambda;X) != 0 for X in Om^{m+1}*, and log I(Lambda;.) is holomorphic on the convex set Om^{m+1}.
**4.1 Mixed derivatives.** For Lambda in Om'^{m+1}, x, y in [0,1], T' in [0,1]^{m-1}: |d^2 log I(Lambda;x,y,T')/dxdy| <= C_1 := 36/ka^2.
*Proof.* Let V = V_{T'}, pi = pi_{T'}. By (Z) dim V = 2 and for f != 0 in V, f/pi has at most one zero in Om. So the f/pi have no common zero in Om (else some f/pi would have a second zero), and for a basis p_1, p_2 the function w = p_1/p_2 is meromorphic and univalent in Om. Om is not compact, so w omits a value; by a change of basis let it be infinity: p_2/pi != 0 in Om. The function (x-y)pi(x)pi(y)I(Lambda;x,y,T') = pi(y)q_{Lambda,(T',y)}(x) lies in V in the variable x, is antisymmetric and not 0; so it is const(p_1(x)p_2(y)-p_1(y)p_2(x)), and
  log I(Lambda;x,y,T') = log[(w(x)-w(y))/(x-y)]+log(p_2/pi)(x)+log(p_2/pi)(y)+const.
The mixed derivative is S = w'(x)w'(y)/(w(x)-w(y))^2-1/(x-y)^2 = -d/dx[W(x)-1/(x-y)], W(x) = w'(y)/(w(x)-w(y)), univalent in Om, W(x) = 1/(x-y)+a_0+sum_{j>=1}a_j(x-y)^j for |x-y| < ka.
 (i) |x-y| <= ka/2: the area theorem for ka W as a function of ze = ka/(x-y), |ze| > 1, gives sum j|a_jka^{j+1}|^2 <= 1; so with r = |x-y|/ka, |S| <= sum j|a_j||x-y|^{j-1} <= ka^{-2}(sum j r^{2j-2})^{1/2} = ka^{-2}/(1-r^2) <= 2/ka^2.
 (ii) |x-y| >= ka/2: a univalent function ze+b_0+b_1/ze+.. in |ze| > 1 takes all values with |v-b_0| > 2; so W maps {|z-y| < ka/4} onto a set containing {|v-a_0| > 8/ka}. The disc {|z-x| < ka/4} is disjoint from it, so |W-a_0| <= 8/ka there, |W'(x)| <= 32/ka^2 (Cauchy), |S| <= 32/ka^2+4/ka^2. []
**4.2 First derivative.** For Lambda in Om'^{m+1}, T in [0,1]^m, x in [0,1]: |d/dx log I(Lambda;T,x)| <= C_2m, C_2 := s_1+1+C_1.
*Proof.* For T = (x,..,x): I(Lambda;y,..,y) = e^{iy tr Lambda} and symmetry give the value (i/(m+1))tr Lambda, modulus <= max|la_j| <= (s_1+1)m. Join (x,..,x) to T linearly; the derivative along the path is sum_k(t_k-x) d^2 log I/dxdt_k, modulus <= mC_1. []
**4.3 Stability in Lambda.** Let Lambda, Lambda~ in [0,s_1m]^{m+1}, |la_j-la~_j| <= et m, 0 < et < ka, T in [0,1]^m, b in [0,1] not in T. Then |D_E(q_{Lambda,T};b)-D_E(q_{Lambda~,T};b)| <= 2C_2 et m/ka.
*Proof.* A(Lambda;x) := int_b^x d/dx' log I(Lambda;T,x')dx' is holomorphic in Lambda in the interior of Om'^{m+1}, |A| <= C_2m, Re A = log|I(Lambda;T,x)|-log|I(Lambda;T,b)|. For fixed x put a(ze) = A(Lambda+ze(Lambda~-Lambda);x), |ze| < ka/et; the lists stay in Om'^{m+1}. By Schwarz's lemma for a(ze)-a(0), |.| <= 2C_2m: |a(1)-a(0)| <= 2C_2m et/ka. The factors pi_T cancel in the difference of the two D_E, which is int Re[A(Lambda~;x)-A(Lambda;x)]dw_E(x). []
**4.4 End.** Given de_0, eps, let et = min(ka/2, eps ka/(4C_2)), K = [s_1/et]+1, n_1 = n_1(K,s_1,de_0,eps/2) from the given statement, n_0 = max(m_0,n_1). Let m >= n_0 and Lambda, E, b as in the theorem. A translation of Lambda multiplies the functions by e^{icx}, |e^{icx}| = 1 on R; so let Lambda be in [0,s_1m]. By Lemma 0 (c) (b is any point of [0,1]) the maximum of D_E(.;b) on H_Lambda is attained by some q with m zeros T in E, q(b) != 0; by (Z) and (F1) q = const q_{Lambda,T}. Let la~_j = et m[la_j/(et m)] in [0,s_1m]: at most K different numbers. q_{Lambda~,T}(b) != 0 by (Z). So by 4.3 and the given statement
  D_E(q;b) <= D_E(q_{Lambda~,T};b)+eps m/2 <= m(log(4/|E|)+eps). QED

## Summary, checks, and what was not checked

- All six statements are proved at level 1: Lemma 2 for non-constant g, Theorem 1 with the reading of the hypothesis given there, the others as stated. Theorem 1 gives more: V_m <= V_{m-1}.
- Main ideas. Theorem 1: at an extremal list the derivative in the scale of Lambda gives sum_k int Re h_k dw_E <= sum_k Re h_k(b); with (Ph2) one index k satisfies ((t_k-b)/L) int|h_k|dw_E <= |h_k(b)|, and one removes lambda together with this t_k. Theorem 2: log of I(Lambda;T,x)/I(Lambda;T,b) is O(m) and holomorphic in Lambda, so rounding Lambda to finitely many values costs only eps m.
- Points for the author. (1) Theorem 1: the reading of the hypothesis, see the remark there. (2) Lemma 2 needs a non-constant g, that is alpha != beta and I(Lambda_0;T_0) != 0. (3) Theorem 2 has b in [0,1], but the fact on maxima is given only for b <= min E; Lemma 0 (c) proves it for every real b. (4) By the Example the hypothesis of Theorem 2 forces s_1+kappa_0 <= 1.
- Numerical checks (not part of the proofs): both formulas of Lemma 1 (n = 5), Lemma 2 (n = 5), Lemma 3 on a grid (there 1-g^2/5 has room, the limit of this argument is about 1-g^2/6), the Example by a direct determinant for m = 1, 3, 5, 7.
- Quoted, not proved: the facts given in the input (the zero criterion for I, q_{Lambda,T} in H_Lambda, the properties of w_E, the finite-K statement for Theorem 2), the area theorem with its corollary on omitted values, Poisson's integral for J_nu, Hurwitz's theorem.
- Not done: no formal verification, no comparison with the constructor's text or the audits (not opened).

Finished: 30 December 2026, 11:49 Pacific.
