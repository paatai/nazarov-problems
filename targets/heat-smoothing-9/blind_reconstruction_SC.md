Curated by Paata Ivanisvili

# N213, text SC (tail functions in product spaces, general level d): blind reconstruction

Started: 30 December 2026, 14:48 PT. Read: blind_inputs/n213_SC.md (md5 ed6bb6f67a82b04e1514f771f625aa75) and briefs/CHECK_BRIEF.md. From earlier tasks of the same day I knew the blind statement files N, N2, GAUSS, V and the sheet N213; nothing from them is used here.

| statement | verdict | level | section |
|---|---|---|---|
| S1 (two-point inequality and its consequence on the cube) | PROVED | 1 | 2 |
| S2 (d <= C k_p(f) log(2 sup/p-norm), every product space) | PROVED (C = 1600) | 1 | 3 |
| S3 (a) (cube, q-norm in place of the sup norm) | PROVED (C = 3200) | 1 | 4 |
| S3 (b) (cube, k_p(f) >= c min(p,d)) | PROVED (c = 1/3200) | 1 | 4 |
| S4 (decision tree) | PROVED | 1 | 5 |

## 1. Attempts to refute (numerical, small n, large p)

No attempt succeeded. What was tried (one core, scratch files outside the shared folder):
- S1: 40,000 random triples (a, b, p) with 60 digits, p from 2 to about 1000, many of them with b very close to a, to -a or to 0. The difference right side - left side was never negative. Equality occurs at a = b, at a = -b, and for p = 2.
- S2 and S3, cube {-1,1}^n, n = 3,...,6, all d <= n, p = 2, 3, 4, 8, 16, 64, 256: numerical minimization of k_p(f) over f in T_d. The smallest quotient k_p(f)/d was 0.600 (n = 6, d = 5, p >= 64). For n = d+1 and p -> oo the minima approach n/(2(n-1)).
- S2, about 25,000 random product spaces with n <= 4 factors of 2 or 3 points, also very unbalanced ones, p <= 50: the smallest values found were k_p(f)/d = 0.557 and k_p(f) log(2 sup|f|/||f||_p)/d = 0.395, both at p = 50. (Local minimization from random starts: the values are upper bounds for the true minima.)
- S3 (b), symmetric functions on {-1,1}^n, n = 12, 24, 48, d from 1 to 24, p = 2, 4, 8, 16, 40, 100: the smallest quotient k_p(f)/d found was 0.75.
- Lemmas 1, 2, 3 below, about 3,000 tail functions (half of them after minimization of k_p) with n <= 5: no violation; the left side of Lemma 2 was >= 0.98 and the quotients in Lemmas 1 and 3 were <= 0.5.
- S4: in all these examples k_p(f) > d/4, and then S4 is trivial (I_i <= 1 < 4k/d, so the root is a good leaf). S4 says something only if k_p(f) <= d/4. The mass claim does not use f in T_d, so it was tested for about 19,000 arbitrary functions on spaces with n <= 7 two-point factors, with d <= 15 as a free parameter (about 8,000 cases with a non-trivial tree): the good leaves always carried at least 0.96 of E|f|^p.

## 2. S1

**Proof of the two-point inequality.** p = 2q, q >= 1, alpha = 1-1/q. Both sides are symmetric in (a,b), do not change under (a,b) -> (-a,-b) and are homogeneous of degree p. So let a > 0 and |b| <= a. Put A = a^q, B = |b|^q.

*Case 1: b >= 0.* The left side is (1+alpha)(A-B)^2 = (2-1/q)(A-B)^2, and 4G_p = 2(A^2+B^2)-4((a+b)/2)^{2q} = 2(A-B)^2+4AB-4((a+b)/2)^{2q}. So the claim is
  ((a+b)/2)^{2q} <= AB + (A-B)^2/(4q).          (2.1)
By continuity we may take b > 0, and by homogeneity ab = 1, a = e^x, b = e^{-x}, x >= 0. Then (2.1) is
  (cosh x)^{2q} <= 1 + sinh^2(qx)/q.          (2.2)
There is equality at x = 0, so it suffices to compare derivatives. The derivative of the right side is 2 sinh(qx)cosh(qx) = sinh(2qx). With m = 2q = p >= 2 we need m (cosh x)^{m-1} sinh x <= sinh(mx). Let T = tanh x. Then sinh(mx) = ((cosh x+sinh x)^m-(cosh x-sinh x)^m)/2 = (cosh x)^m g(T), g(T) = ((1+T)^m-(1-T)^m)/2. We have g(0) = 0 and g'(T) = (m/2)((1+T)^{m-1}+(1-T)^{m-1}) >= m, because u^{m-1} is convex (m >= 2). So g(T) >= mT, which is the required inequality.

*Case 2: b = -|b| <= 0.* The left side is (A+B)^2+alpha(A-B)^2, and 4G_p = 2(A^2+B^2)-4((a-|b|)/2)^{2q} = (A+B)^2+(A-B)^2-4((a-|b|)/2)^{2q}. So the claim is 4((a-|b|)/2)^{2q} <= (A-B)^2/q, that is
  2^{1-q}(a-|b|)^q <= q^{-1/2}(A-B).
Since q >= 1, (a-|b|)^q+|b|^q <= a^q, so A-B >= (a-|b|)^q. It remains to see q^{1/2} <= 2^{q-1}, i.e. q <= 4^{q-1}. The convex function 4^{q-1} has the value 1 and the slope log 4 > 1 at q = 1. []

**Consequence on {-1,1}^n.** Let x^j be x with the j-th sign changed. E_jf(x) = (f(x)+f(x^j))/2, so ||f||_p^p-||E_jf||_p^p = E G_p(f(x),f(x^j)). For every g, <(1-E_j)g,g> = (1/4)E(g(x)-g(x^j))^2. The two-point inequality with a = f(x), b = f(x^j), averaged over x and summed over j, gives
  sum_j(||f||_p^p-||E_jf||_p^p) >= (1/4)sum_j E[(R(x)-R(x^j))^2+alpha(r(x)-r(x^j))^2] = <NR,R>+alpha<Nr,r>. **S1 is proved.** []

## 3. S2

Notation. D_m = span of the ranges of Pi_A with |A| < m (m >= 1). A function g of the coordinates in A equals the sum of Pi_Bg over the subsets B of A; so D_m is the span of all functions that depend on fewer than m coordinates, and f is in T_d exactly if f is orthogonal to D_d. g_{<m} and g_{>=m} are the orthogonal projections of g on D_m and on its complement. Three facts:
 (3.1) If g is in D_l and h in D_m, then gh is in D_{l+m-1} (a product of a function of at most l-1 coordinates and a function of at most m-1 coordinates depends on at most l+m-2 coordinates).
 (3.2) P_t = prod_i(e^{-t}+(1-e^{-t})E_i) is a Markov operator: P_tg(x) = E g(X), where X arises from x by drawing each coordinate anew, independently, with probability 1-e^{-t}. (x,X) is symmetric in law if x has the law of Omega.
 (3.3) ||P_tg||_2 <= ||g||_2 and ||(P_tg)_{>=m}||_2 <= e^{-tm}||g||_2.

**Lemma 1.** Let f be in T_d, d >= 1, t >= 0, u, v real functions on Omega. Then |E f P_tu P_tv| <= 2 ||f||_oo e^{-td/2}||u||_2||v||_2.
Proof. Let m be the smallest integer >= d/2; so m >= 1, 2m-1 <= d. Let a = P_tu, b = P_tv. By (3.1) a_{<m}b_{<m} is in D_{2m-1}, which is contained in D_d; so E f a_{<m}b_{<m} = 0 and
  E f a b = E f a_{>=m} b + E f a_{<m} b_{>=m}.          (3.4)
By (3.3) each term is at most ||f||_oo e^{-tm}||u||_2||v||_2, and m >= d/2. []

**Lemma 2.** Let p >= 2, f any real function on Omega with ||f||_p = 1, R, r, k = k_p(f) as in the setting, v = sgn(f)|f|^{p/2-1} (v = 0 where f = 0). Then ||r||_2 = 1, ||v||_2 <= 1, and E f P_tr P_tv >= 1/8 for all t >= 0 with kt <= 1/200.
Proof. ||r||_2^2 = E|f|^p = 1; ||v||_2^2 <= E|f|^{p-2} <= 1 if p > 2 (Hoelder), and ||v||_2 <= 1 if p = 2. Let x have the law of Omega and, given x, let X and Y be independent with the law of (3.2). Then E f P_tr P_tv = E f(x)r(X)v(Y), and
  E(R(x)-R(X))^2 = E(R(x)-R(Y))^2 = 2 sum_A(1-e^{-t|A|})||Pi_AR||_2^2 <= 2t<NR,R> = 2kt <= 1/100.          (3.5)
*Lower bound on a good event.* Let H be the event R(x) != 0, |R(X)-R(x)| <= |R(x)|/2, |R(Y)-R(x)| <= |R(x)|/2. On H, f(Y) has the sign of f(x), |v(Y)| = |R(Y)|^{1-2/p} >= (1/2)|R(x)|^{1-2/p} and |f(x)| = |R(x)|^{2/p}; so f(x)v(Y) >= |R(x)|/2, r(X) >= |R(x)|/2 and f(x)r(X)v(Y) >= R(x)^2/4. Off H either R(x) = 0 or R(x)^2 <= 4|R(X)-R(x)|^2+4|R(Y)-R(x)|^2; so E R(x)^2 1_{H^c} <= 16kt <= 0.08.
*The other events.* Always f(x)r(X)v(Y) >= -r(X)|R(x)-R(Y)|. This is clear if f(x)v(Y) >= 0. Otherwise f(x) and f(Y) have opposite signs, and since p/2-1 >= 0
  |f(x)v(Y)| = |f(x)||f(Y)|^{p/2-1} <= max(|f(x)|,|f(Y)|)^{p/2} = max(|R(x)|,|R(Y)|) <= |R(x)|+|R(Y)| = |R(x)-R(Y)|.
*Sum.* E f(x)r(X)v(Y) >= (1/4)E R(x)^2 1_H - E r(X)|R(x)-R(Y)| >= (1/4)(0.92) - ||r||_2 (1/100)^{1/2} = 0.13 > 1/8. []

**Proof of S2.** Let f in T_d, f != 0; we may assume ||f||_p = 1. Then L = ||f||_oo >= 1. k = k_p(f) > 0: otherwise R and f are constant, and f = Pi_{empty}f = 0 as d >= 1. Take t = 1/(200k). Lemma 2 and Lemma 1 with u = r and v give 1/8 <= 2Le^{-td/2}, so
  d <= (2/t)log(16L) = 400 k log(16L) <= 1600 k log(2L),
because log(16L) = 3 log 2+log(2L) <= 4 log(2L). **S2 is proved with C = 1600.** []

(Why no factor p is lost: P_tr and P_tv are, up to exponentially small errors, of degree < d/2, so f may be multiplied by them without leaving the tail functions; this localizes f to the set that carries |f|^p. The usual pairing of P_tf with |f|^{p-2}f gives only d <= Cpk log(2L).)

## 4. S3

Now Omega = {-1,1}^n with the uniform measure. Hypercontractivity (Bonami): ||P_yg||_s <= ||g||_2 if s >= 2 and e^{2y} >= s-1.

**Lemma 3.** Let f be in T_d, d >= 1, q >= 2, y >= 1/(q-1), z >= 0, t = y+z. Then |E f P_tu P_tv| <= 2||f||_q e^{-zd/2}||u||_2||v||_2 for all real u, v.
Proof. Let s = 2q/(q-1) > 2, so 1/q+2/s = 1 and s-1 = (q+1)/(q-1) = 1+2/(q-1) <= 1+2y <= e^{2y}. Let m be the smallest integer >= d/2, a = P_tu, b = P_tv. The projections commute with P_y; so a_{>=m} = P_y(P_zu)_{>=m} and ||a_{>=m}||_s <= ||(P_zu)_{>=m}||_2 <= e^{-zm}||u||_2, ||a_{<m}||_s <= ||u||_2, and the same for b and v; also ||b||_s <= ||v||_2. Apply Hoelder's inequality with the exponents q, s, s to the two terms of (3.4). []

**Proof of S3 (a).** Let C = 3200, f in T_d, ||f||_p = 1, k = k_p(f) > 0, q = max(p,Ck). Let t = 1/(200k), y = z = 1/(400k). The condition y >= 1/(q-1) means q >= 1+400k. It holds: if 400k <= 1, then q >= p >= 2 >= 1+400k; if 400k > 1, then q >= 3200k > 1+400k. By Lemma 2 and Lemma 3 with u = r and v, 1/8 <= 2||f||_q e^{-zd/2}. So
  d <= (2/z)log(16||f||_q) = 800 k log(16||f||_q) <= 3200 k log(2||f||_q),
because ||f||_q >= ||f||_p = 1. **S3 (a) is proved with C = 3200** (the same C in q and in front). []

**Proof of S3 (b).** If 3200k <= p, then q = p in (a), so d <= 3200 k log 2 <= 3200k. Otherwise p < 3200k. In both cases k_p(f) >= min(p,d)/3200. **S3 (b) is proved with c = 1/3200.** []

(The only property of the cube that is used is hypercontractivity of P_t. No attempt was made to improve the constants.)

## 5. S4

Points of probability 0 are deleted. R_{f} = |f|^{p/2-1}f, M = E|f|^p, D = [d/2] >= 1. k > 0 because f is not constant (d >= 1).

**Restriction.** If f is in T_l, l >= 1, and one coordinate x_i = a is fixed, the restriction f(.,a) is in T_{l-1} of the product of the other factors. Indeed f is a sum of functions g_A = Pi_Af with |A| >= l; for fixed x_i = a, g_A depends only on the coordinates in A\{i} and has mean 0 in each of them, and |A\{i}| >= l-1. So after h queries the restriction of f is in T_{d-h}, which is contained in T_{d-D} for h <= D.

**The tree.** For a node w let P(w) be the probability that the path of a random x passes through w, f_w the restriction of f, R_w = R_{f_w} (the restriction of R_f), M(w) = P(w)||R_w||_2^2, e(w) = P(w)<NR_w,R_w> (N and norms with respect to the coordinates not yet queried). A node w is a leaf if its depth is D, or f_w = 0, or all I_i(f_w) < 4k/d. Otherwise query a coordinate i with I_i(f_w) >= 4k/d. The depth is at most D.

**Energy balance.** I_i(f_w) = ||(1-E_i)R_w||_2^2/||R_w||_2^2 and <NR_w,R_w> = sum_j||(1-E_j)R_w||_2^2. If i is queried at w and w_a are the children, then sum_a M(w_a) = M(w). For j != i the operator 1-E_j acts for fixed x_i, so P(w)||(1-E_j)R_w||_2^2 = sum_a P(w_a)||(1-E_j)R_{w_a}||_2^2. Hence
  sum_a e(w_a) = e(w)-I_i(f_w)M(w) <= e(w)-(4k/d)M(w).
Summation over all inner nodes gives sum_{leaves} e(w)+(4k/d) sum_{inner nodes} M(w) <= e(root) = kM. A leaf of depth h(w) has h(w) inner nodes above it, so sum_{inner nodes} M = sum_{leaves} h(w)M(w), and
  sum over the leaves with f_w != 0 of M(w)[k_p(f_w)+(4k/d)h(w)] <= kM.          (5.1)

**Conclusion.** Call a leaf with f_w != 0 bad if k_p(f_w) > 8k or if I_i(f_w) >= 4k/d for some i. In the second case h(w) = D by construction. So for a bad leaf the bracket in (5.1) is at least min(8k, 4kD/d). If d is even, 4D/d = 2; if d = 2D+1 >= 3, then 4D/d = 4D/(2D+1) >= 4/3. So the bracket is >= 4k/3, and by (5.1) the bad leaves carry at most (3/4)M. Leaves with f_w = 0 carry nothing. The other leaves carry at least M/4 = (1/4)E|f|^p; on them f_w is in T_{d-[d/2]}, f_w != 0, all I_i(f_w) < 4k/d and k_p(f_w) <= 8k. **S4 is proved.** []

(S4 holds for every p > 1 with the same proof. It is not needed for S2 and S3.)

## 6. Summary

*Main idea for S2 and S3.* Consider the trilinear form E f P_tr P_tv with r = |f|^{p/2}, v = sgn(f)|f|^{p/2-1}. (i) If t is a small multiple of 1/k_p(f), R changes little in L^2 along the semigroup and the form is at least a fixed part of E|f|^p (Lemma 2). (ii) If f is in T_d, the parts of P_tr and P_tv of degree < d/2 do not contribute, and the rest is exponentially small in td (Lemma 1; on the cube with the q-norm by hypercontractivity, Lemma 3). S1 is a one-variable inequality for hyperbolic functions, S4 an energy balance along a greedy tree. S1 and S4 are not used for S2 and S3.

*Points that decide the validity.* (1) Lemma 1: a product of two functions of degree < m has degree <= 2m-2 < d, on every product space. (2) Lemma 2: for opposite signs |f(x)v(Y)| <= |R(x)-R(Y)|; here p >= 2 is used. (3) S3 (a): the choice q >= 1+400k. (4) S4: the last leaves have depth exactly [d/2], and 4[d/2]/d >= 4/3 (d = 3 is the worst case).

*External result.* Hypercontractivity on the cube (Bonami), only in S3.

*Not checked.* Optimal constants, necessity of the logarithm in S2, novelty. No statement was found false. No level 2 information was requested or used.

Finished: 30 December 2026, 15:00 PT.
