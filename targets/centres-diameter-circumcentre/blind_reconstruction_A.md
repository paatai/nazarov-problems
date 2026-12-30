Curated by Paata Ivanisvili

# N121, blind reconstruction of Part 1 (Theorems 1, 2, Corollaries 3, 4)

Blind reconstructor, level 1. Read: only blind_inputs/n121_DO_blind_statements.md (md5 87b31bbffc19d7b79a826ac255c6590a). Nothing else on N121 was opened and no literature was searched. Automated reader. Start: Wednesday 30 December 2026, 07:12 PT; end: 07:16 PT.

## Verdicts

| Claim | Verdict |
|---|---|
| Theorem 1 | PROVED, as stated |
| Theorem 2 | PROVED, as stated |
| Corollary 3 (a) | PROVED, with the quoted theorem on c_d |
| Corollary 3 (b), (c) | PROVED |
| Corollary 4 | PROVED |

No extra hypothesis was needed.

## 0. Notation and two remarks

We put o = 0. For m >= 1 and w in Delta^m let q_m(w) = sum_{0<=i<j<=m} w_iw_j = (1-|w|^2)/2.

**(0.1)** If |p_0| = ... = |p_m| = R and y = sum w_jp_j with w in Delta^m, then R^2-|y|^2 = sum_{i<j} w_iw_j|p_i-p_j|^2.
Indeed |p_i-p_j|^2 = 2R^2-2<p_i,p_j>, and sum_{i<j}w_iw_j|p_i-p_j|^2 = (1/2)sum_{i,j}w_iw_j(2R^2-2<p_i,p_j>) = R^2-|y|^2.

**(0.2)** max q_m = m/(2(m+1)), attained at the centre of Delta^m, because |w|^2 >= 1/(m+1). So every T in T_m is at most (m/(2(m+1)))^{1/2}, and h_{m,d} is finite. A function in T_m is positive in the interior of Delta^m (a concave function >= 0 that vanishes at an interior point is 0). So int T^k dw > 0 for all k.

## 1. Theorem 1

*Idea.* Decompose space by the nearest point in the simplex S of contact points. A point of K whose nearest point lies in the relative interior of a face S_I is at some height over S_I. The heights over S_I in a fixed normal direction form a concave function that belongs to T_{dim S_I}, up to the factor D. So every face, not only S itself, is controlled by one of the numbers h_{1,d}, ..., h_{d-1,d}.

**Proof.** o = 0, |p_j| = R > 0. By Caratheodory's theorem 0 lies in the convex hull of an affinely independent subset of {p_0,...,p_n}. We keep only these points and call them p_0,...,p_m. As |p_0| = R > 0, m >= 1. They lie in the hyperplane v^perp, so m <= d-1. Let S = conv{p_0,...,p_m}, a simplex of dimension m; 0 in S, S in K, S in v^perp.

*Step 1 (decomposition).* For x in R^d let pi(x) be the nearest point of S. For a nonempty I in {0,...,m} let S_I = conv{p_i : i in I}, m_I = |I|-1 = dim S_I, S_I^o its relative interior. For q in S_I^o the normal cone N_S(q) = {u : <u,s-q> <= 0 for all s in S} does not depend on q: from q in S_I^o one gets <u,p_i-p_j> = 0 for i, j in I and <u,p_l-p_i> <= 0 for l not in I, i in I, and these conditions are also sufficient. Call it N_I. It is a closed convex cone in the linear space W_I = (aff S_I - aff S_I)^perp, dim W_I = d-m_I. The conditions also show N_I in N_S(q) for all q in the closed face S_I.
We have pi(x) = q if and only if x-q in N_S(q). So the sets A_I = {x : pi(x) in S_I^o} = {q+u : q in S_I^o, u in N_I} form a partition of R^d, (q,u) -> q+u is injective on S_I^o x N_I, and Lebesgue measure on A_I is the product measure dq du, because N_I is orthogonal to the directions of S_I.
Let K_I = K n A_I. Then |K| = sum_I|K_I|.

*Step 2 (heights).* Let u in N_I, |u| = 1. For q in S_I put T_u(q) = max{t >= 0 : q+tu in K}. This is defined, because q in S in K and K is compact and convex, and {t >= 0 : q+tu in K} = [0,T_u(q)]. As K is convex, T_u is concave on S_I. Since 0 in S and u in N_S(q), <u,0-q> <= 0, that is <q,u> >= 0. Hence for t = T_u(q)
  R^2 >= |q+tu|^2 = |q|^2+2t<q,u>+t^2 >= |q|^2+t^2.                                        (1.1)
Write q = sum_{i in I}w_ip_i with w in Delta^{m_I}. By (0.1) and |p_i-p_j| <= D
  T_u(q)^2 <= R^2-|q|^2 = sum_{i<j in I} w_iw_j|p_i-p_j|^2 <= D^2 q_{m_I}(w).                (1.2)
If m_I = 0, this says T_u = 0; so K_I is contained in {p_i} and |K_I| = 0. If m_I >= 1, then w -> T_u(q(w))/D belongs to T_{m_I} or is identically 0.

*Step 3 (one face).* Let 1 <= m_I <= m <= d-1 and k = d-m_I >= 1. As q in S in v^perp, <q+tu,v> = t<u,v>. Polar coordinates in W_I (dim k; Theta_I = {u in N_I : |u| = 1} with the surface measure sigma, the counting measure if k = 1) give
  |K_I| = int_{Theta_I} int_{S_I} T_u(q)^k/k dq dsigma(u),
  int_{K_I}<x,v>dx = int_{Theta_I} <u,v> int_{S_I} T_u(q)^{k+1}/(k+1) dq dsigma(u).
An affine map from S_I to Delta^{m_I} changes both inner integrals by the same factor. So by the definition of h_{m_I,d} and by Step 2, for every u
  int_{S_I} T_u^{k+1}/(k+1) dq <= D h_{m_I,d} int_{S_I} T_u^k/k dq.                            (1.3)
(For T_u = 0 both sides are 0.) Where <u,v> <= 0, the contribution to the second integral is <= 0; where <u,v> > 0 we use <u,v> <= 1 and (1.3). So
  int_{K_I}<x,v>dx <= D h_{m_I,d}|K_I| <= D h*_d|K_I|.                                          (1.4)

*Step 4.* Sum (1.4) over all I with m_I >= 1; the sets K_I with m_I = 0 are null sets. We get |K|<g,v> = int_K<x,v>dx <= D h*_d|K|. QED

*The consequence.* If g is not o and g-o is orthogonal to all p_j-o, take v = (g-o)/|g-o|.

*Remark.* Only |x| <= R for x in K and |p_i-p_j| <= D were used, not |x-y| <= D for all x, y in K. The hypothesis <p_j-o,v> = 0 is used for m <= d-1 and for <q,v> = 0.

## 2. Theorem 2

**Proposition.** Let 1 <= m <= d-1, T in T_m and eta > 0. There are a convex body K in R^d with diam K = 1, contact points p_0,...,p_m of K with o in their convex hull, and a unit vector v orthogonal to all p_j-o, such that
  <g-o,v> >= (1-eta)(d-m)/(d-m+1) * int T^{d-m+1}dw / int T^{d-m}dw.                          (2.1)

**Proof.** *Closure of T.* We may assume that T is upper semicontinuous. Otherwise replace T(w) by the upper limit of T at w. This function is concave, equal to T in the interior of Delta^m (T is continuous there), and T^2 <= q_m remains true because q_m is continuous. The integrals do not change.

*Construction.* Let k = d-m >= 1, R^d = L + L^perp with dim L = m. Let p_0,...,p_m in L be the vertices of a regular simplex S with centre 0 and edges of length 1, R := |p_j|. For y = sum w_jp_j, w in Delta^m, write w = w(y). By (0.1)
  |y|^2+q_m(w(y)) = R^2    (y in S).                                                          (2.2)
Let v in L^perp be a unit vector, 0 < eps <= pi/6, C_eps = {u in L^perp : <u,v> >= |u|cos eps} (a closed convex cone; for k = 1 it is the half line [0,infinity)v), and
  K = {y+u : y in S, u in C_eps, |u| <= T(w(y))}.
K is convex, because y -> T(w(y)) is concave on S and u -> |u| is convex; it is closed, because T is upper semicontinuous; it is bounded. T > 0 in the interior of S and C_eps has interior points in L^perp, so K is a convex body.

*Circumscribed ball.* For y+u in K we have |y+u|^2 <= |y|^2+T(w(y))^2 <= R^2 by (2.2). As p_j in S in K and |p_j| = R, all p_j have the maximal norm. A ball B(c,r) that contains all p_j satisfies r^2 >= sum_j|p_j-c|^2/(m+1) = R^2+|c|^2, because sum p_j = 0. So B(0,R) is the smallest ball that contains K: o = 0, the p_j are contact points, and o = sum p_j/(m+1) is in their convex hull. v is orthogonal to them.

*Diameter.* Let x = y+u, x' = y'+u' in K, |u| >= |u'|. The angle between u and u' is at most 2 eps <= pi/3 (if u' is not 0), so |u-u'|^2 <= |u|^2+|u'|^2-|u||u'| <= |u|^2. By (2.2), |u|^2 <= T(w(y))^2 <= R^2-|y|^2. Hence
  |x-x'|^2 <= |y-y'|^2+R^2-|y|^2 = R^2+|y'|^2-2<y,y'>.                                       (2.3)
The right side is a convex function of y' in S, so its maximum over y' is attained at a vertex p_j, where it is 2R^2-2<y,p_j>. This is an affine function of y; its maximum over S is attained at a vertex p_i, where it is 2R^2-2<p_i,p_j> = |p_i-p_j|^2 <= 1. So diam K <= 1, and |p_0-p_1| = 1 gives diam K = 1.

*Centroid.* In polar coordinates in L^perp, with Theta = {u in C_eps : |u| = 1},
  <g,v> = int_Theta<u,v>dsigma(u) int_S T^{k+1}/(k+1)dy / ( sigma(Theta) int_S T^k/k dy ) >= cos eps * (k/(k+1)) int T^{k+1}dw / int T^kdw.
Take eps so small that cos eps >= 1-eta. QED

**Proof of Theorem 2.** Choose m with h_{m,d} = h*_d, then T in T_m whose quotient is close to the supremum, and eta small. For the bodies of the Proposition <g-o,v>/diam K is as close to h*_d as we like, and the hypotheses of Theorem 1 hold. So no smaller constant is possible in Theorem 1. Since |g-o| >= <g-o,v>, also Delta_d >= h*_d. QED

*Remark.* The body has diameter exactly 1 for every eps <= pi/6; no limit is needed for the diameter.

## 3. Corollary 3

**(a) h_{1,d} = c_d/2.** Identify Delta^1 with [-1,1] by w_0 = (1-x)/2, w_1 = (1+x)/2; then q_1(w) = w_0w_1 = (1-x^2)/4. So T -> tau = 2T is a bijection of T_1 onto the set of all concave tau : [-1,1] -> [0,infinity), not identically 0, with tau(x)^2 <= 1-x^2, and
  2h_{1,d} = sup_tau A(tau),   A(tau) = (d-1)/d * int_{-1}^1 tau^d dx / int_{-1}^1 tau^{d-1} dx.

*2h_{1,d} <= c_d.* Let tau be as above; as in Section 2 we may take tau upper semicontinuous. For 0 < eps < pi/2 and a unit vector e in R^{d-1} let K_eps = {(x,z) in R x R^{d-1} : |x| <= 1, |z| <= tau(x), <z,e> >= |z|cos eps}. This is a convex body in the unit ball that contains the points (+-1,0). So o = 0 and R = 1. By the quoted theorem c_d >= |g| >= <g,(0,e)> >= cos eps * A(tau) (polar coordinates in R^{d-1}, as in Section 2). Let eps -> 0.

*2h_{1,d} >= c_d.* Let F be the plane set in the quoted statement and B_eps the bodies there. F is convex, contained in {|x| <= 1, 0 <= y, x^2+y^2 <= 1} and contains [-1,1] x {0}. So F = {(x,y) : |x| <= 1, 0 <= y <= tau_F(x)} with a concave function tau_F, tau_F(x)^2 <= 1-x^2. B_eps lies in the unit ball and contains (+-1,0), so o = 0, R = 1. B_eps is invariant under x -> -x and under the rotations of R^{d-1} that fix e; so g = (0,te), t = <g,(0,e)>, and since <z,e> <= |z|, |g| = |t| <= A(tau_F) <= 2h_{1,d} (t >= 0 because <z,e> >= 0 on B_eps). For eps -> 0 the left side tends to c_d. QED

**(b) h_{m,d} > (d-m)/(d-m+1) (m/(2(m+2)))^{1/2}.** T_0 := q_m^{1/2} belongs to T_m: q_m = (1-|w|^2)/2 is concave and >= 0 on Delta^m, and the square root is concave and increasing. Let E be the mean over Delta^m (normalised Lebesgue measure), k = d-m >= 1 and M_j = E T_0^j > 0.
By the Cauchy-Schwarz inequality M_j^2 <= M_{j-1}M_{j+1}, so M_{j+1}/M_j does not decrease in j >= 0. Hence M_{k+1}/M_k >= M_2/M_1. T_0 is not constant (0 at the vertices, positive inside), so M_1 < M_2^{1/2} and M_2/M_1 > M_2^{1/2}. Finally, for the uniform distribution on Delta^m (Dirichlet distribution with m+1 parameters 1) E w_iw_j = 1/((m+1)(m+2)) for i not j, so
  M_2 = E q_m = (m(m+1)/2)/((m+1)(m+2)) = m/(2(m+2)).
So h_{m,d} >= k/(k+1) * M_{k+1}/M_k > k/(k+1)*(m/(2(m+2)))^{1/2}. QED

**(c) h_{m,d} <= (d-m)/(d-m+1) (m/(2(m+1)))^{1/2}.** By (0.2) T <= (m/(2(m+1)))^{1/2} for every T in T_m, so int T^{k+1}dw <= (m/(2(m+1)))^{1/2} int T^kdw. QED

## 4. Corollary 4

T_0 = q_m^{1/2} is concave (proof of 3(b)). For c > 0 the function min_j w_j/c is a minimum of linear functions, so it is concave; it is >= 0 on Delta^m. So T_c = min{T_0, min_j w_j/c} is concave, >= 0 and T_c^2 <= T_0^2 = q_m. At the centre of Delta^m both terms are positive, so T_c is not identically 0. Hence T_c is in T_m for all c >= 0. QED

## 5. Remarks

1. *A slightly stronger form of Theorem 1.* The proof gives <g-o,v> <= h*_d max_{i,j}|p_i-p_j|, where p_0,...,p_m is any affinely independent subset of the contact points with o in its convex hull. For the bodies of Section 2 this maximum is equal to diam K = 1, so the constant is optimal in this form, too.
2. *Which statements depend on a quoted result.* Only Corollary 3(a); it uses the inequality |g-o| <= c_dR and the fact that the quoted bodies approach c_d. Standard facts used without proof: Caratheodory's theorem, the characterisation of nearest points by normal cones, polar coordinates.
3. *Not treated.* Nothing is said here about Delta_d <= h*_d, i.e. about bodies for which g-o is not orthogonal to the contact points; the statements do not claim it.

## 6. Sanity checks (`code_n121_DO_blind/check.py`, d = 3, no proof)

- m = 1: bounds (b), (c) 0.2722, 0.3333; T_0 gives 0.2946, the best T_c 0.2986 (c = 0.5), a grid maximisation over all concave T 0.2985 (so c_3 is about 0.597). m = 2: 0.2500, 0.2887; T_0 0.2526, and c > 0 does not help.
- Theorem 1: 6000 random polytopes with three contact points in the plane v^perp: largest <g-o,v>/diam K = 0.2598, below h_{1,3}.
- Theorem 2, m = 2, T = T_0: <g,v> = 0.2527, diameter 1.000000, circumradius 0.577350 = 3^{-1/2}.

## 7. Log

07:12 start; 07:14 Section 1; 07:15 Section 2; 07:16 Corollaries and checks; 07:16 PT end. No level 2 request was needed.
