Curated by Paata Ivanisvili

# N129, line P: the constant 4 for lists made of o(n/log n) blocks of one progression (resonances included), and for disconjugate symmetric lists

Status: Theorems L, L+, D with complete proofs (not audited). (T4) for ALL lists is NOT proved; Section 8 says what is missing. Started 00:14 AM PT, 30 December 2026.
Theorem W of line M (`../turan-constant-four-M/constructor.md`) is the source of the determinant inequality; here it is used for spaces of polynomials in w = e^{ihx} and at points of the unit circle.

Notation. I bounded interval, E in I measurable, |E| > 0, delta = |E|/|I|. For a list Lambda of n real numbers (repetitions allowed) H_Lambda is the span of x^r e^{i lambda x}, 0 <= r < multiplicity of lambda.
(T4) means: sup_I|p| <= (4|I|/|E|)^{n-1} e^{o(n)} sup_E|p| for p in H_Lambda. Delta(x) = prod_{i<j}(x_j - x_i). D = d/dx. T is the unit circle. A *block* is a set {a, a+1, ..., a+N-1} of consecutive integers.

## 1. Statements

**Theorem L.** Let h > 0, c real, and let A in Z be the union of k >= 1 disjoint blocks, N = |A|, S = h(max A - min A). Let p(x) = sum_{m in A} c_m e^{i(c+hm)x} with complex coefficients c_m (some of them may be 0). Then
  sup_I|p| <= 8 (4|I|/|E|)^{N-k} ( 15 (N+S|I|)|I|/|E| )^{4(k-1)} sup_E|p|;      for k = 1: sup_I|p| <= (4|I|/|E|)^{N-1} sup_E|p|.
There is no condition on h|I|: the period 2 pi/h may be shorter than I (resonance). If h|I| > 5/2 the left side may be replaced by sup_R|p|.

**Corollary L1.** (T4) holds, uniformly in E and h, for all lists Lambda in a progression c+hZ that can be covered by k blocks of the progression with N points in all, if N = n+o(n) and k log((n+S|I|)|I|/|E|) = o(n).
(For h -> 0 the blocks become points with multiplicities: this contains the lists with k different frequencies, k log n = o(n). For fixed h|I| the list has n different frequencies and n-1 gaps of the length h, and in addition k-1 arbitrary long gaps.)

**Theorem L+.** Let Lambda be a list of n real numbers with spread S; suppose that all but m_0 of its elements are different elements of a set c+hA, A as in Theorem L (N points, k blocks, c+hA in an interval of length S). Then for p in H_Lambda
  sup_I|p| <= (4|I|/|E|)^{N-k} ( C(N+n+S|I|)|I|/|E| )^{4k+4m_0} sup_E|p|,   C absolute.
So (T4) holds if N = n+o(n) and (k+m_0) log((n+S|I|)|I|/|E|) = o(n); the m_0 exceptional frequencies are arbitrary real numbers.

**Theorem D.** Let Lambda be symmetric, lambda_j + lambda_{n+1-j} = c, n >= 2, and suppose that for some eps > 0 every real valued function q != 0 in e^{-icx/2}H_Lambda has at most n-1 zeros (with multiplicity) in every open interval of length |I|+eps.
Then sup_I|p| <= (49/60)^{1/2}(4|I|/|E|)^{n-1} sup_E|p| for all measurable E in I and p in H_Lambda. The hypothesis is satisfied if Lambda is the union (as a list) of finitely many progressions, each symmetric to c/2, with steps < 2 pi/|I|; for
example for the k-fold progression with step < 2 pi/|I|, for every k.

## 2. The determinant inequality for spaces of polynomials (complex points)

**Proposition 2.1.** Let V be a k-dimensional space of polynomials in one complex variable, f_1..f_k a basis of V, Wr(f_1..f_k)(z) = kappa prod_{s=1}^d (z - tau_s), kappa != 0. Then for all x_1..x_k in C (complex numbers!)

  |det( f_i(x_j) )_{i,j}| <= |kappa| |Delta(x)| / (0! 1! ... (k-1)!) * prod_{s=1}^d max_{1<=l<=k} |x_l - tau_s|.                                  (2.1)

*Quoted theorems.* Let E_{ij} be the matrix units of M_k(C), and for a function F of h in M_k(C) with values in End((C^k)^{tensor d}) let (d_sF)(h) = sum_{i,j} (d/d eps)|_{eps=0} F(h+eps E_{ji}) E_{ij}^{(s)} (E_{ij} in the
s-th tensor factor). For a partition lambda with at most k parts put m_l = lambda_{k+1-l}+l-1 (l = 1..k; so 0 <= m_1 < ... < m_k), let s_lambda(h) be the Schur polynomial of the eigenvalues of h, and
T_lambda(u) = (u+z_1+d_1)...(u+z_d+d_d)s_lambda(h). For a space W = span(g_1..g_k) of entire functions let Delta_lambda(W(t)) = det( g_j^{(m_l)}(t) )_{l,j}.
* [MTV] E. Mukhin, V. Tarasov, A. Varchenko, *Spaces of quasi-exponentials and representations of gl_N*, J. Phys. A 41 (2008) 194017, Theorem 7.1 (quoted as Theorem 2.5 in [KMT]): for h_1..h_k, z_1..z_d in C every space of
  quasi-exponentials with exponents h_1..h_k and Wronskian e^{(h_1+...+h_k)u} prod(u+z_s) is the space V_E attached to an eigenspace E != 0 of the Bethe algebra B_h(z_1..z_d) in End((C^k)^{tensor d}).
* [KMT] S. N. Karp, E. Mukhin, V. Tarasov, *Positivity and universal Pluecker coordinates for spaces of quasi-exponentials*, Int. Math. Res. Not. IMRN 2025, no. 15, rnaf235, arXiv:2405.20229v2, Theorem 4.1: for t in C and such an
  eigenspace E the operators T_lambda(t) act on E as scalars, and these scalars are the numbers Delta_lambda(V_E(t)), up to one common factor.
Both are stated for arbitrary complex h_1..h_k. We use h_1 = ... = h_k = 0, where the spaces of quasi-exponentials are the k-dimensional spaces of polynomials (for this case see also S. N. Karp, K. Purbhoo, arXiv:2309.04645,
Theorem 1.3(v)); T_lambda(u) is then evaluated at h = 0 after the differentiations.

*Proof.* We may assume kappa = 1. Put z_s = -tau_s. By [MTV] V = V_E; let v be a unit vector of E. Fix t in C, t not in {tau_s}. By [KMT] T_lambda(t)v = gamma Delta_lambda(V(t))v for all lambda. For lambda = 0 both
T_0(t) = prod(t-tau_s) and Delta_0(V(t)) = Wr(f_1..f_k)(t) are equal to prod(t-tau_s) != 0, so gamma = 1.
Let y in C^k, Y = diag(y), dU the Haar probability measure of U(k). The Harish-Chandra-Itzykson-Zuber series is
  int_{U(k)} e^{tr(hUYU*)}dU = sum_lambda ( prod_{j<k}j! / prod_{l}m_l! ) s_lambda(h)s_lambda(y)                                                            (2.2)
(e^{tr A} = sum_lambda (f^lambda/|lambda|!)s_lambda(A), int s_lambda(hUYU*)dU = s_lambda(h)s_lambda(y)/s_lambda(1^k), f^lambda/|lambda|! = prod_{i<j}(m_j-m_i)/prod m_l!, s_lambda(1^k) = prod_{i<j}(m_j-m_i)/prod_{j<k}j!); it converges
locally uniformly with all derivatives. For fixed A in M_k(C), d_s e^{tr(hA)}B = A^{(s)}e^{tr(hA)}B if B acts as the identity in the s-th factor, because (d/d eps)tr((h+eps E_{ji})A) = A_{ij}. So we apply
(t+z_1+d_1)...(t+z_d+d_d) to (2.2) and put h = 0:
  sum_lambda ( prod_{j<k}j!/prod_l m_l! ) s_lambda(y) T_lambda(t) = int_{U(k)} tensor_{s=1}^d ( t - tau_s + UYU* ) dU.                                      (2.3)
Now let x in C^k, y_j = x_j - t, X = diag(x). By Taylor's formula f_i(x_j) = sum_m f_i^{(m)}(t)y_j^m/m!, the Cauchy-Binet formula and det(y_j^{m_l}) = s_lambda(y)Delta(y),
  det(f_i(x_j)) = Delta(x) sum_lambda s_lambda(y)Delta_lambda(V(t))/prod_l m_l!.
Apply this number to v, use T_lambda(t)v = Delta_lambda(V(t))v and (2.3), t+UYU* = UXU*:
  det(f_i(x_j)) v = ( Delta(x)/prod_{j<k}j! ) int_{U(k)} tensor_{s=1}^d ( UXU* - tau_sI ) dU v.                                                                   (2.4)
UXU* is a normal matrix with the eigenvalues x_1..x_k, so ||UXU*-tau_sI|| = max_l|x_l-tau_s|, and (2.1) follows by taking norms in (2.4). QED

(Numerical check: code_P/wpol_check.py, 60 000 random cases, k = 2, 3, 4, generic spaces and spaces of block type, points in C and on T: largest quotient 1.000000.)

**Corollary 2.2.** In the situation of Proposition 2.1 there is a symmetric polynomial c(x_1..x_k) with det(f_i(x_j)) = kappa Delta(x)c(x)/prod_{j<k}j!, and
  |c(x)| <= prod_s max_l|x_l-tau_s| for x in C^k,   c(alpha,..,alpha) = prod_s(alpha-tau_s) for alpha in C.
Proof. An alternating polynomial is divisible by Delta(x). The bound is (2.1) (by continuity also if some x_l coincide). For x_j -> alpha, Taylor's formula gives det(f_i(x_j))/Delta(x) -> Wr(f_1..f_k)(alpha)/prod_{j<k}j!. QED

**Lemma 2.3 (lower bound).** Let alpha in C, alpha not in {tau_s}, Sigma = sum_s 1/|alpha-tau_s|, eps > 0, eps Sigma <= 1/8. If |x_l-alpha| <= eps for all l, then |c(x)| >= (1/2) prod_s|alpha-tau_s|.
Proof. Let g(zeta) = c(alpha+zeta(x_1-alpha),..,alpha+zeta(x_k-alpha)), a polynomial in zeta, |g(0)| = prod|alpha-tau_s|. By Corollary 2.2 |g(zeta)| <= prod(|alpha-tau_s|+|zeta|eps) <= |g(0)|e^{|zeta| eps Sigma}. If Sigma = 0 (d = 0), c is constant.
Otherwise let r = 1/(eps Sigma) >= 8. On |zeta| <= r we have |g-g(0)| <= (e+1)|g(0)|, so by Schwarz' lemma |g(1)-g(0)| <= (e+1)|g(0)|/r <= 0.47|g(0)|. QED

## 3. The transition from alpha to beta on the unit circle

Let A = A_1 u ... u A_k be disjoint blocks, A_1 < A_2 < ... < A_k, N = |A|, P(w) = sum_{m in A} c_m w^m, F_j(w) = sum_{m in A_j}c_mw^m, P = F_1+...+F_k. Multiplication of P by a power of w does not change |P| on T; so we
assume min A = 0 and put R = max A. We assume here F_j != 0 for all j (otherwise drop the block, Section 5).
Let a_j be the order of F_j at w = 0 and e_j its degree; both lie in the block A_j. So a_1 < ... < a_k, e_1 < ... < e_k, and F_1..F_k are linearly independent.

**Lemma 3.1.** Wr(F_1..F_k)(w) = kappa w^{N_0} prod_{s=1}^d (w-tau_s) with kappa != 0, tau_s != 0, N_0 = sum a_j - k(k-1)/2 <= kR, d = sum(e_j-a_j) <= N-k.
Proof. The terms of lowest order of the F_j are b_jw^{a_j}, b_j != 0, and Wr(w^{a_1},..,w^{a_k}) = prod_{i<j}(a_j-a_i) w^{sum a_j-k(k-1)/2}; all other contributions have higher order. So the order of the Wronskian at 0 is N_0. In the same way
its degree is sum e_j - k(k-1)/2. Finally e_j-a_j <= |A_j|-1. QED

**Proposition 3.2.** Let k >= 2, alpha, beta, w_1..w_k in T, alpha not in {tau_s}, w_1..w_k different, |w_l-alpha| <= eps for all l, eps*Sigma <= 1/8 where Sigma = N_0+sum_{s=1}^d 1/|alpha-tau_s|. Then
  |P(beta)| <= 2.3 max_l|P(w_l)| * Q * prod_{s=1}^d max(1, |beta-tau_s|/|alpha-tau_s|),    Q = sum_{l=1}^k prod_{j != l} |beta-w_j|/|w_l-w_j|.                        (3.1)
Proof. Let V = span(F_1..F_k) and let c be the polynomial of Corollary 2.2 for the basis F_1..F_k; the zeros of the Wronskian are tau_1..tau_d and N_0 times the number 0. P is in V, so by Cramer's rule
P(beta) = sum_l P(w_l) det(F_i(w^{(l)}_j))/det(F_i(w_j)), where w^{(l)} is w with w_l replaced by beta, provided that the denominator is not 0. The quotient of the determinants is
(Delta(w^{(l)})/Delta(w)) c(w^{(l)})/c(w). As |alpha-0| = 1, Lemma 2.3 gives |c(w)| >= (1/2)prod_s|alpha-tau_s| > 0. Corollary 2.2 gives, because all points have modulus 1,
 |c(w^{(l)})| <= prod_s max(|beta-tau_s|, |alpha-tau_s|+eps) <= prod_s max(|beta-tau_s|,|alpha-tau_s|) * prod_s(1+eps/|alpha-tau_s|) <= e^{1/8} prod_s max(|beta-tau_s|,|alpha-tau_s|).
Since 2e^{1/8} < 2.3, (3.1) follows. QED

## 4. Two lemmas on products

**Lemma 4.1 (arcs).** Let I be a bounded interval, h > 0, h|I| <= 5/2, b in I, beta = e^{ihb}, tau_1..tau_d in C\{0}, d >= 1, B >= 4. Then
  |{x in I: prod_{s=1}^d max(1, |beta-tau_s|/|e^{ihx}-tau_s|) > B^d}| < 4|I|/B.
Proof. Let tau = rho e^{ihz}, rho > 0, z real, |z-c_I| <= pi/h, c_I the centre of I. |e^{ihx}-tau|^2 = (1-rho)^2+4 rho sin^2(h(x-z)/2). If |beta-tau| > |e^{ihx}-tau|, then (subtract (1-rho)^2 from numerator and denominator of a fraction > 1)
|beta-tau|/|e^{ihx}-tau| <= |sin(h(b-z)/2)|/|sin(h(x-z)/2)|. The function s(r) = sin(hr/2) is increasing and concave on [0,pi/h], s(0) = 0.
(i) z in I. Then |x-z|, |b-z| <= |I| < pi/h, so s(|b-z|) > s(|x-z|) and the quotient is <= |b-z|/|x-z| <= |I|/|x-z|.
(ii) z > e_2 := max I (z < min I is symmetric). Let r_x = z-x >= rho_0 := z-e_2. If rho_0+|I| <= pi/h, then r_b > r_x and s(r_b)/s(r_x) <= r_b/r_x <= (r_b-rho_0)/(r_x-rho_0) = (e_2-b)/(e_2-x) <= |I|/|x-e_2|.
If rho_0+|I| > pi/h, then h(z-min I)/2 > pi/2 and |z-c_I| <= pi/h, so |h(z-x)/2-pi/2| <= h|I|/2 <= 5/4 for x in I and the quotient is <= 1/cos(5/4) < 4.
So for every s either max(1,|beta-tau_s|/|e^{ihx}-tau_s|) <= |I|/|x-z_s'| for all x in I, with a point z_s' of the closure of I (d_1 indices, "first kind"), or it is < 4 for all x in I (d_2 indices). If x is in the set of the lemma, then
prod_{first kind}|I|/|x-z_s'| > B^d/4^{d_2} >= B^{d_1}. This is impossible for d_1 = 0, and for d_1 >= 1 Polya's inequality |{x in R: prod_{s<=m}|x-z_s| <= q^m}| <= 4*2^{-1/m}q (z_s real) gives the bound 4*2^{-1/d_1}|I|/B. QED

**Lemma 4.2 (circle).** Let beta in T, tau_1..tau_d in C\{0}, d >= 1, B >= 2. The set X of all u in [0,2 pi) with prod_s max(1,|beta-tau_s|/|e^{iu}-tau_s|) > B^d has measure <= 4 arcsin(2/B).
Proof. With tau_s = rho_se^{i phi_s} each factor is <= 1/|sin((u-phi_s)/2)| (shown as above; the numerator is <= 1). So for u in X the point w = e^{iu} satisfies |q(w)| < (2/B)^d, q(w) = prod(w-e^{i phi_s}). The set {w in C: |q(w)| <= (2/B)^d}
has logarithmic capacity 2/B, because q is monic of degree d; and a compact subset of T of arc length a has capacity >= sin(a/4) (T. Ransford, *Potential Theory in the Complex Plane*, Theorems 5.2.5 and 5.3.2). So every compact subset
of X has measure <= 4 arcsin(2/B). QED

## 5. Proof of Theorem L

Multiplying p by a unimodular exponential we may assume c = 0, min A = 0, so p(x) = P(e^{ihx}), R = max A, S = hR. If a block part F_j is 0, we drop the block A_j: N decreases by |A_j| >= 1 and k by 1, so N-k does not increase and the
right side of the theorem does not increase (its last factor is >= 1). So all F_j != 0 (p = 0 is trivial). Let sup_E|p| = 1 (if sup_E|p| = 0, p has infinitely many zeros in I and p = 0). delta = |E|/|I|, l = h|I|. d <= N-k as in Lemma 3.1.

**Case A: l <= 5/2.** Let b in the closure of I with |p(b)| = sup_I|p|, beta = e^{ihb}.
*k = 1.* P = c_0w^{a_1}prod_s(w-tau_s), so |p(b)|/|p(a)| = prod_s|beta-tau_s|/|e^{iha}-tau_s|. If d = 0, |p| is constant. If d >= 1, Lemma 4.1 with B = 4/delta gives a in E with |p(b)| <= (4/delta)^d|p(a)|.
*k >= 2.* Put eta = 1/(4(d+1)), theta = eta delta/4, eta_1 = eta delta l/(pi(d+1)), Sigma* = N_0+(d+1)^2 pi/(eta delta l)+1/l, eps = 1/(8 Sigma*), r = eps/h. Then r <= |I|/8. We remove from E three sets.
 E_1 = {a in E: |E n [a-r,a+r]| < 2 theta r}. Cover I by at most |I|/r+1 intervals of length r. An interval which contains a point a of E_1 is contained in [a-r,a+r], so it contains less than 2 theta r of E. So
   |E_1| <= 2 theta r(|I|/r+1) <= 4 theta|I| = eta|E|.
 E_2 = {a in I: |e^{iha}-tau_s| < eta_1 for some s}. The part of T in a disc of radius eta_1 is an arc of length <= pi eta_1, and x -> e^{ihx} is injective on I (l < 2 pi). So |E_2| <= d pi eta_1/h <= eta|E|.
 E_3 = the set of Lemma 4.1 with B = 4/((1-3 eta)delta) (empty if d = 0): |E_3| < (1-3 eta)|E|.
So there is a in E outside E_1, E_2, E_3. Put alpha = e^{iha}. Then |alpha-tau_s| >= eta_1, Sigma = N_0+sum_s1/|alpha-tau_s| <= N_0+d/eta_1 <= Sigma*, so eps Sigma <= 1/8.
*The points w_l.* G = E n [a-r,a+r] has measure >= 2 theta r. Divide G into 2k consecutive parts of equal measure and choose x_l in the (2l-1)-st part, l = 1..k. Between x_l and x_j there are at least |l-j| parts, so
|x_l-x_j| >= |l-j| theta r/k. Let w_l = e^{ihx_l}: |w_l-alpha| <= hr = eps, |P(w_l)| = |p(x_l)| <= 1, and |w_l-w_j| >= (2/pi)h|x_l-x_j| >= (2/pi)|l-j| theta eps/k. Further |beta-w_j| <= h|b-x_j| <= l. So
 Q <= ( pi k l/(2 theta eps) )^{k-1} sum_{l'=1}^k 1/((l'-1)!(k-l')!) = ( pi k l/(theta eps) )^{k-1}/(k-1)! <= ( 2 pi e l/(theta eps) )^{k-1},
because sum_{l'}binom(k-1,l'-1) = 2^{k-1}, (k-1)! >= ((k-1)/e)^{k-1} and k <= 2(k-1). Here
 l/(theta eps) = 32 l Sigma*/(eta delta) <= 128 N( N_0l + 4 pi N^3/delta + 1 )/delta <= 128 N^2( S|I|+14N^2 )/delta^2 <= 1800 (N+S|I|)^4/delta^2,
since d+1 <= N, 1/eta <= 4N, N_0 <= kR <= NR, Rl = S|I|. As 2 pi e*1800 < 14^4*0.9, Q <= (14(N+S|I|)/delta)^{4(k-1)}.
*End.* By Proposition 3.2 |p(b)| = |P(beta)| <= 2.3 Q (4/((1-3 eta)delta))^d, and (1-3 eta)^{-d} <= e^{1.6*3 eta d} <= e^{1.2} (3 eta <= 3/8, 3 eta d <= 3/4). 2.3e^{1.2} < 8. This proves the theorem in Case A.

**Case B: l > 5/2.** Let m = ceil(l/2 pi), E* = {e^{ihx}: x in E}; |.| denotes also the arc length on T. I is covered by m intervals of length 2 pi/h, on each of which x -> e^{ihx} is injective (up to the end points), so
eps_* := |E*| >= eps_0 := l delta/m. Let X_0 = l/(4m), so eps_0/4 = delta X_0. If m = 1, X_0 > 5/8 > pi/6; if m >= 2, m < l/(2 pi)+1 < l/pi, so X_0 > pi/4. In all cases pi/6 < X_0 <= pi/2, and by concavity of the sine
 sin(eps_*/4) >= sin(delta X_0) >= delta sin X_0 >= delta/2.   Also eps_* >= eps_0 >= 5 delta/2.                                                       (5.1)
Let beta in T with |P(beta)| = max_T|P| = sup_R|p|. |P| <= 1 on E*.
*k = 1.* If d >= 1, Lemma 4.2 with B > 2/sin(eps_*/4) gives alpha in E* with |P(beta)/P(alpha)| <= B^d. So sup_R|p| <= (2/sin(eps_*/4))^d <= (4/delta)^d.
*k >= 2.* eta = 1/(4(d+1)), theta = eta eps_*/16, eta_1 = eta eps_*/(pi(d+1)), Sigma* = N_0+pi(d+1)^2/(eta eps_*)+1, eps = 1/(8 Sigma*) <= 1/8. The sets E_1* (alpha = e^{iu} in E* with |E* n {e^{iv}: |v-u| <= eps}| < 2 theta eps),
E_2* (|alpha-tau_s| < eta_1 for some s) and E_3* (Lemma 4.2 with B = 2/sin((1-3 eta)eps_*/4); empty if d = 0) have measures <= 2 theta eps(2 pi/eps+1) <= 16 theta = eta eps_*, <= eta eps_*, <= (1-3 eta)eps_*. So there is
alpha in E* outside these sets. As in Case A we find k points w_l = e^{iu_l} in E*, |u_l-u| <= eps, |u_l-u_j| >= |l-j| theta eps/k. Now |beta-w_j| <= 2, so
 Q <= ( 4 pi e/(theta eps) )^{k-1},  1/(theta eps) = 128 Sigma*/(eta eps_*) <= 128*4N( NR+4 pi N^3/(5 delta/2)+1 )/(5 delta/2) <= 205 N^2( R+6.1N^2/delta )/delta <= 1300 (N+S|I|)^4/delta^2,
because R = S|I|/l <= S|I|. 4 pi e*1300 < 15^4*0.9, so Q <= (15(N+S|I|)/delta)^{4(k-1)}. By Proposition 3.2 sup_R|p| <= 2.3Q B^d, and B <= (4/delta)/(1-3 eta) by (5.1) and sin((1-3 eta)y) >= (1-3 eta)sin y (0 <= y <= pi/2). As in
Case A 2.3(1-3 eta)^{-d} < 8. QED

*Corollary L1.* With N = n+o(n) the first factor is (4|I|/|E|)^{n-1}e^{o(n)} for |E|/|I| >= delta_0 > 0 fixed (or (N-n)log(4|I|/|E|) = o(n)), the second is e^{o(n)} by assumption. QED

## 6. Proof of Theorem L+ (o(n/log n) exceptional frequencies)

**Lemma 6.1.** Let q in H_Lambda, Lambda a list of nu real numbers with spread S, sigma in the smallest interval that contains Lambda, q_1 = q'-i sigma q, sup_F|q| <= M_0 for a measurable F in I, |F| > 0, 0 < eta < 1. Then there is a measurable F_1 in F with |F_1| >= (1-eta)|F| and
 sup_{F_1}|q_1| <= 4Z_0M_0/(eta|F|),  Z_0 = 2nu+S|I|/pi;   and sup_I|q| <= M_0+|I|sup_I|q_1|.
Proof. Let g(x) = e^{-i sigma x}q(x); |g| = |q|, g' = e^{-i sigma x}q_1. The functions Re g', Im g' are exponential sums (with polynomial coefficients) with at most 2nu terms and spread <= 2S, so each of them is 0 or has at most 2nu-1+S|I|/pi zeros in I (Langer's zero count; Corollary Z1 of
`../turan-measurable-all-ratios/constructor_C.md`, N <= (number of terms)-1+(spread)|I|/2pi, by continuity also for multiple frequencies). So Re g has at most Z_0 monotone pieces on I, and int over {x in I: |Re g| <= M_0} of |Re g'| is <= 2M_0Z_0; the same for Im g.
As |g| <= M_0 on F, int_F|q_1| <= 4M_0Z_0. The set where |q_1| > 4M_0Z_0/(eta|F|) has measure <= eta|F| in F. The last statement: q(x)e^{-i sigma x} = g(x_0)+int_{x_0}^x g', x_0 in F. QED

*Proof of Theorem L+.* m_0 = 0 is Theorem L. Let m_0 >= 1, sigma_1..sigma_{m_0} the exceptional elements, p_0 = p, p_i = p_{i-1}'-i sigma_ip_{i-1}. So p_i is in the span of the list Lambda without sigma_1..sigma_i, and p_{m_0} is one of the sums of Theorem L.
Let sup_E|p| = 1, delta = |E|/|I|, eta = 1/(2m_0(N+1)). Lemma 6.1 gives E = F_0 > F_1 > ... > F_{m_0}, |F_i| >= (1-eta)^{m_0}|E| >= (1-1/(2(N+1)))|E|, and with
 L_0 := 16 m_0(N+1)(2n+S|I|/pi)/delta >= 4Z_0|I|/(eta|F_{i-1}|) for all i,  sup_{F_i}|p_i| <= (L_0/|I|)^i.
Let G_i = sup_I|p_i|. Then G_{i-1} <= (L_0/|I|)^{i-1}+|I|G_i, so G_0 <= sum_{i<m_0}L_0^i+|I|^{m_0}G_{m_0}. By Theorem L for p_{m_0} and the set F_{m_0}, |F_{m_0}|/|I| >= delta/2 and (|F_{m_0}|/|I|)^{-(N-k)} <= delta^{-(N-k)}e,
 |I|^{m_0}G_{m_0} <= L_0^{m_0} * 8e(4/delta)^{N-k}(30(N+S|I|)/delta)^{4(k-1)}.
Since L_0 >= 2 the sum of the first terms is <= L_0^{m_0}. So G_0 <= 9e L_0^{m_0}(4/delta)^{N-k}(30(N+S|I|)/delta)^{4(k-1)}, and L_0 <= (C(N+n+S|I|)/delta)^3. This is Theorem L+ (9e <= C^{4}). QED

Remark. By Theorem L+ holes and additional frequencies are treated in different ways: a missing element of a block costs one factor 4|I|/|E| (it is filled), an interruption of a block or an additional arbitrary frequency costs a power of n. So
(T4) holds for all lists that become a union of o(n/log n) blocks of one progression after at most o(n) insertions and o(n/log n) deletions (|E|/|I| fixed, S|I| = n^{O(1)}).

## 7. Theorem D: disconjugate symmetric lists

This is the proof of Theorem S in `../turan-measurable-all-ratios/constructor_C.md`, Sections 7 and 8; there the gap condition is used only through the number of real zeros. Let c = 0 and let R_L be the real vector space of the real valued functions in H_Lambda;
its dimension is n (Lambda is symmetric), and R_L is invariant under translations. Put m = n-1.
(a) *Reduction.* For p in H_Lambda and a constant gamma the function Re(gamma p) is in R_L and |Re(gamma p)| <= |p|. So let p be in R_L. Let |p(x_0)| = max_I|p|; on one side of x_0 (say on the right, otherwise reflect) the part [x_0,x_0+L] of I satisfies
|E n [x_0,x_0+L]|/L >= |E|/|I|. Translate x_0 to 0. By inner regularity and by passing to neighbourhoods it is enough to consider finite unions F in (0,L] of disjoint closed intervals and to show N(F) <= N([b-|F|,b]), where a = min F, b = max F,
N(F) = max{|q(x)|/sup_F|q|: q in R_L\{0}, 0 <= x <= a}, provided that N(F) > 1. (Then |p(0)| <= (49/60)^{1/2}(4L/|F|)^m sup_F|p| by the exact interval theorem, `../turan-exact-l2/constructor_A.md`, (1.2).)
(b) *Interpolation.* Let J be an open interval of length |I|+eps that contains [0,L], eps as in the hypothesis. For every multiset t of m points of J there is, up to a factor, exactly one q_t in R_L\{0} that vanishes on t, and it has no other zeros in J (dimension count).
(c) *The extremal function has m zeros in (a,b).* Let N(F) > 1 be attained at q, x*, sup_F|q| = 1, q(x*) > 0; then x* < a. Suppose q has only j < m sign changes on Z = {x in F: |q(x)| = 1}. Then Z splits into j+1 consecutive groups of constant sign. Take one point
between neighbouring groups, one more in (x*,a) if q > 0 on the first group, further points in J to the right of b, m in all, and let r in R_L have exactly these zeros in J (all simple), r(x*) > 0. Then rq < 0 on Z, and q+eps_1r is a better function for small eps_1 > 0. So
q has at least m, hence exactly m zeros in (a,b), and q = q_t up to a factor.
(d) *Moving one zero.* Let t^ be a multiset of m-1 points in J, W = {q in R_L: q = 0 on t^}, dim W = 2, w = q_1/q_2 for a basis of W. w is injective on J (two points with the same value w = c would be zeros of q_1-cq_2 in addition to t^: m+1 zeros). So w is a
homeomorphism of J onto an arc of the projective line, w' != 0. For different points x*, x, s of J put Y(x;x*,s) = w'(s)[1/(w(x)-w(s))-1/(w(x*)-w(s))]; this does not change if w is composed with a Moebius map, so we may assume that w is finite and increasing on the
smallest interval that contains the three points. Hence Y > 0 if x* < s < x, and Y < 0 if x* < x < s. If q^{(s)} in W vanishes at s, then d/ds log|q^{(s)}(x)/q^{(s)}(x*)| = -Y(x;x*,s).
(e) *Closing a gap (b_1,c_1) of F.* Move F_- = F n [a,b_1] and all zeros t_k <= b_1 of q = q_t to the right with speed 1. As in Proposition 7.1 of the quoted file: for x in F_+ with |q(x)| = sup_F|q| the derivative of log|q(x)/q(x*)| is -sum_{t_k <= b_1}Y_k(x) <= 0; for x in
F_- it is, by the translation invariance of R_L, (q'/q)(x*)+sum_{t_k > b_1}Y_k(x) <= 0, because q'(x*)/q(x*) <= 0 at the optimal base point (which exists since q has its maximum over [0,a] at x*, x* >= 0). So N does not decrease while the gap is closed, |F| and b do
not change, and after finitely many steps F is the interval [b-|F|,b]. This proves the first part of Theorem D.
(f) *Examples.* A progression c/2+D(j-(m_1-1)/2), j = 0..m_1-1: real functions q(x) = e^{-iD(m_1-1)x/2}P(e^{iDx}), deg P <= m_1-1, have at most m_1-1 zeros in an open interval of length <= 2 pi/D, because x -> e^{iDx} is injective there. Let Lambda = Lambda_1 u Lambda_2 (as
lists, both symmetric to 0, n = n_1+n_2) and suppose that both have the property of the theorem on the open interval J. L_2 = prod_{lambda in Lambda_2}(D-i lambda) is a real operator. It is disconjugate on J, so on every compact subinterval J' of J it has Polya's factorisation (W. A. Coppel, *Disconjugacy*, Lecture Notes
in Math. 220, Springer 1971, Chapter 3) L_2 = r_{n_2}D r_{n_2-1}D ... D r_0 with positive smooth r_i, and by Rolle's theorem the number of zeros of q in J' is at most n_2 plus the number of zeros of L_2q in J' (if L_2q != 0; if L_2q = 0, q has at most n_2-1 zeros). For q in R_{Lambda}, L_2q is in R_{Lambda_1}.
So q has at most n_2+n_1-1 zeros. By induction the union of finitely many symmetric progressions with steps D_i < 2 pi/|I| satisfies the hypothesis (eps small). QED

## 8. What is not proved; false statements; numerical evidence

**8.1. Open: (T4) for all lists.** Together with line M (Theorems M2-M5: o(n), or at most kappa_*n, different frequencies; purely atomic limit distribution) and with constructor C (small gaps, |E| near |I|) the open lists have a positive proportion of frequencies which are neither in groups
of diameter o(n/|I|), nor in small-gap runs, nor in o(n/log n) blocks of one progression; e.g. n frequencies with random gaps between 3/|I| and 6/|I|. The three known methods stop there for different reasons: the Wronskian of the parts is an exponential sum with infinitely many
zeros and the product in (2.1) diverges logarithmically (each far zero on the side of alpha costs a factor > 1); closing gaps is false in the presence of resonances; removing frequencies costs too much for frequencies at the distance n/|I|.
**8.2. Blocks with non-integer offsets.** For spaces spanned by w^{alpha_j}P_j(w), w = e^{ihx}, alpha_j real, the analogue of (3.1) is false if |a-b| is near the period 2 pi/h or larger (code_P/wtrig_check.py, wtrig2.py: defects up to -1.36 per degree at |a-b| = .48, period .5), because the wells of p are then not
repeated periodically; for |a-b| < half a period no violation beyond the finite n effects was seen. So the restriction to ONE progression in Theorem L is essential for the method when h|I| > pi.
**8.3. False: comparison with the polynomials for a fixed set E** (the wording of line P in the brief). (i) I = [0,1], Lambda = 4 pi{0..n-1}, E = [1/4-d/4,1/4+d/4] u [3/4-d/4,3/4+d/4]: the growth is cot(pi d/4)^{n-1}, for polynomials e^{(n-1)max_Ig_E}; for d = .2 the logarithms per degree are 1.84 and
1.345. (ii) Also without resonance: three clusters of multiplicity 5, spread 3n, E = [.02,.10]u[.14,.19]u[.73,.75]u[.80,.99]: excess +.124 per degree, attained in the gap (.19,.73) (L^2 version, code_P/q1test.py with the lists of this example). Only the comparison with the best set of the same measure can be true.
**8.4. False: superposition.** Let k(r) = (1/m)log|q_0(r)|, q_0 in H_Lambda with a zero of order m = n-1 at 0. The inequality u(xi)-u(x*) >= int[k(xi-t)-max_{[0,|I|]}k]dtau(t) for u = (1/m)log|p| (tau = distribution of the zeros of p in I) would reduce everything to one-point zero sets. It is false: if
k = max(k_1,k_2) (two clusters which exchange dominance on R, or a progression perturbed by e^{-cn}), then u = max(int k_1dtau, int k_2dtau) can be smaller than int max(k_1,k_2)dtau. For two EQUAL clusters it is true on the exponential scale (obstacle problem on R: u = U^tau-U^{lambda_0}/2+const, lambda_0
the partial balayage of tau to measures of density <= S/(pi n), and U^{lambda_0} <= average of the potentials of the balayages of the point masses).
**8.5. (J) [numerical].** For lists of clusters (multiplicities >= 3, n <= 44, 2733 random cases with zeros, spreads .5n ... 14n, code_P/jtest.py) one always has |p(xi)| >= max_I|p| prod_k(|xi-t_k|/|I|) up to factors n^C, for all xi in I and all n-1 zeros t_k in I (local means). This is a
consequence of Proposition P of line M if the zeros of the Wronskian are used instead of the t_k. For resonances it is false.
**8.6. The exact statement (X) [numerical].** K_{Lambda,E}(0,0) <= delta^{-1}sum_{k<n}(2k+1)P_k(2/delta-1)^2 (E in [0,1], |E| = delta): hill climbing over Lambda and E (n = 6, 9, delta = .15 ... .85, starts with clusters, resonant progressions with periods .3 ... 1 and mixtures, about 28 000 runs of 700 steps,
code_P/search_exact.py) gives the supremum 1, reached only for coalescing frequencies. No counterexample to (T4) (line N).

## 9. Steps an auditor should attack

1. Proposition 2.1: gamma = 1 for all partitions with the same vector v for all t and x; h = 0 in the quoted theorems; the norm of UXU*-tau for complex diagonal X.
2. Lemma 3.1 when some coefficients at the ends of a block vanish; the zero of the Wronskian at w = 0 (it costs only N_0*eps because |w| = 1).
3. Lemma 4.1, case (ii), and the factor of the second kind (< 4 <= B); Lemma 4.2 (capacity of a subset of the circle).
4. Theorem L: the measure of E_1, the choice of the points w_l in E (no doubling property of p is needed because |p| <= 1 at these points), inequality (5.1) for h|I| slightly larger than 5/2 and than 2 pi.
5. Lemma 6.1: number of monotone pieces.
