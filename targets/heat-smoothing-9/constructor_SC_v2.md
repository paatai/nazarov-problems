Curated by Paata Ivanisvili

# General level d: partial results for Task SC (14:06 PT, 30 December 2026)

**Version 2, 30 December 2026 (integrator).** Base: the audited text `constructor_SC.md`, md5 6e9fa00818a9e5328e6eefc2397b1562. The fixes 1 to 8 of the hostile audit are carried out at the places marked [fix 1] to [fix 8]. The proof of Theorem 2 was not changed.

Status: Sections 1, 2, 3 and 4 are proved; hostile audit VALID or VALID WITH FIXES, blind reconstruction PROVED at level 1 (`AUDIT.md`, part SC). NOT claimed: the conjecture (linear rate for all f in T_d).
The blind reader has a shorter proof of Theorem 2, with C = 1600: split P_tu and P_tv at the level d/2; the two low parts have a product of degree < d, so f is orthogonal to it, and the rest is at most 2||f||_oo e^{-td/2}||u||_2||v||_2. No analytic function is needed. See `blind_reconstruction_SC.md`, Sections 3 and 4.

## 0. Setting
Omega = Omega_1 x ... x Omega_n, a finite product probability space (for instance {-1,1}^n), E_i = average over the i-th coordinate, N = sum_i(1-E_i),
P_t = e^{-tN}, Pi_A = projection of L^2 onto the functions that depend on the coordinates in A and have mean 0 in each of them; N = |A| on the range of Pi_A.
T_d = real functions f with Pi_Af = 0 for |A| < d.  On {-1,1}^n this is the usual tail space and N w_S = |S|w_S.
p > 1 (in 2.: p >= 2), R = |f|^{p/2-1}f, r = |R|, k = k_p(f) = <NR,R>/||R||_2^2.  Known (two-point inequality): E|f|^{p-2}fNf >= (4(p-1)/p^2) k E|f|^p.

## 1. Sharp form of the pointwise inequality [proved]
For real a, b (or vectors), q = p/2 >= 1, alpha = 1-2/p:   (R(a)-R(b))^2+alpha(|R(a)|-|R(b)|)^2 <= 4G_p(a,b),  R(a) = |a|^{q-1}a.
Proof: the proof of Lemma 1 of constructor_D1.md with C = 1-alpha = theta = 1/q in place of theta(2-theta).  For c = 1 one needs C sinh((2-theta)v) >= (2-C)sinh(theta v), which follows from
sinh((2-theta)v) >= ((2-theta)/theta)sinh(theta v), with equality in the first order.  For c = -1 one needs 1/q >= 4^{1-q}, i.e. q <= 4^{q-1}: equality at q = 1, and the derivative of (q-1)log 4-log q is log 4-1/q > 0.
Consequence on {-1,1}^n for every f:   sum_j(||f||_p^p-||E_jf||_p^p) >= <NR,R>+alpha<Nr,r>.  (In the Gaussian limit this is an equality.)
So (STAR) follows from   (TOT)  <NR,R>+alpha<Nr,r> >= d||R||_2^2  on T_d.  This is inequality (SC) in item (xiii) of the sheet N213; it is true for d = 1 (constructor_D1_v2.md) and open for d >= 2.

## 2. Theorem 2 (the linear rate up to the logarithm of the flatness) [proved]
There is an absolute constant C such that for every finite product probability space, every p >= 2 and every f in T_d, f not 0:
      d <= C k_p(f) log( 2||f||_oo/||f||_p ).
[fix 1] In particular E|f|^{p-2}f Nf >= (4(p-1)/p^2)(c/log(2M)) d E|f|^p for all f in T_d with ||f||_oo <= M||f||_p.  This is a statement on f itself; the flatness of e^{-tN}f is not controlled, so no decay for all t follows.
[fix 2] M = O(1), for instance, if m <= |f| <= Cm on a set of measure at least e^{-p} and |f| <= Cm elsewhere.  (If |f| = 1 on a set of measure mu and f = 0 elsewhere, then ||f||_oo/||f||_p = mu^{-1/p}.)
Proof. [fix 8] k > 0, because R constant would give f constant; and Lambda(t) > 0 below, because P_t is invertible.  Let F(z) = P_z M_f P_z on L^2, Re z >= 0 (M_f = multiplication by f).  P_{iy} is unitary, so ||F(t+iy)|| = ||F(t)|| =: Lambda(t), and by the three lines theorem log Lambda is convex on [0,oo); Lambda(0) = ||f||_oo.
(a) F(t) = sum_{A,B}e^{-t(|A|+|B|)}Pi_B M_f Pi_A.  If |A|+|B| < d, then for g, h in the ranges of Pi_A, Pi_B the product gh depends on fewer than d coordinates, so E fgh = 0.  Hence Lambda(t) = O(e^{-dt}), and by convexity
      the slope of log Lambda is <= -d everywhere:   d <= (1/t) log( ||f||_oo/Lambda(t) )  for every t > 0.     (2.1)
(b) Lower bound.  Let ||f||_p = 1, u = |f|^{(p-1)/2}, v = sgn(f)u; ||u||_2^2 = ||v||_2^2 = E|f|^{p-1} <= 1.  So Lambda(t) >= E f P_tu P_tv = E Phi(X,Y,Z), X = R(x), Y = R(y), Z = R(z), where x is uniform and
      y, z are independent given x with the law P_t(x,.), and Phi(X,Y,Z) = sgn(X)|X|^a|Y|^b sgn(Z)|Z|^b, a = 2/p, b = 1-1/p, a+2b = 2, b >= 1/2.
      *Claim:* |Phi(X,Y,Z)-X^2| <= 10(|X-Y|+|X-Z|)(|X|+|Y|+|Z|).  Let X > 0 (Phi(-X,-Y,-Z) = Phi(X,Y,Z); X = 0 is trivial).  If |X-Y|, |X-Z| <= X/2, the partial derivatives in Y and Z are at most 2^{1/2}(3/2)X on the segment.
      Otherwise |X-Y|+|X-Z| >= X/2.  Let m = max(X,|Y|,|Z|); |Phi| <= m^2.  If m <= 2X, then |Phi|+X^2 <= 5X^2 <= 10(|X-Y|+|X-Z|)X.  If m > 2X, then |X-Y|+|X-Z| >= m/2 and |Phi|+X^2 <= 2m^2.  QED
      E|X-Y|^2 = 2<(1-P_t)R,R> <= 2tk.  So by Cauchy-Schwarz Lambda(t) >= 1-10*2(2tk)^{1/2}*3 >= 1/2 for t = t_0 := 1/(28800 k).
(c) (2.1) at t = t_0 gives d <= 28800 k log(2||f||_oo).   QED
[fix 8] Remark: the proof works also for 1 < p < 2, with an absolute constant (then b = 1-1/p is in (0,1/2), and the derivatives are at most 3X); there the linear rate is false (Heilman-Ivanisvili), so the logarithm of the flatness cannot be dropped by a proof which does not use p > 2.

**Corollary 3 (cube) [proved].** On {-1,1}^n:  d <= C k log( 2||f||_{Ck}/||f||_p ),  and  k_p(f) >= c min(p,d) for all p >= 2, f in T_d.
[fix 5] So for p >= d:  E|f|^{p-2}f Nf >= c(d/p) E|f|^p  and  ||e^{-tN}f||_p <= e^{-c(d/p)t}||f||_p  for all f in T_d, t >= 0, with an absolute constant c > 0 (T_d is invariant under e^{-tN}, so here the decay for all t does follow).
The order d/p is best possible (tensor powers of the extremal functions for d = 1).  For a fixed p this concerns only the levels d <= p, where a linear rate with a constant c_p follows already from k >= 1/2; the point is the uniformity in p.
Compare B. Cortooms (Hexagon preprint 2612.03357v2, formula (3)): k_p(f) > d/(1024(1+[log_2 d])^2) for all p >= 2 on the cube.  Corollary 3 removes the logarithms in the range p >= d.
Proof. Hypercontractivity: ||P_t||_{L^2 -> L^{2q'}} <= 1 if 2q'-1 <= e^{2t}, i.e. q >= coth t; so Lambda(t) <= ||f||_q for q >= coth t.  Take t_1 = t_0/2 and q = max(p, coth t_1) <= max(p, C k).
The slope of log Lambda between t_1 and t_0 is <= -d: d t_0/2 <= log(||f||_q/Lambda(t_0)) <= log(2||f||_q/||f||_p).  ([fix 4] k >= 1/2: by Lemma 2 of constructor_D1.md (E R)^2 <= alpha^2 Var|R| <= alpha^2<NR,R>, and E R^2-(E R)^2 <= <NR,R>.  In substance this is the argument of Heilman, Mossel and Oleszkiewicz for d = 1.)  If p >= coth t_1, then q = p and d <= C k log 2.
[fix 3] The case Ck < p of the first inequality: then q = p and d <= Ck log 2.  By the logarithmic Sobolev inequality Ent(|f|^p) <= 2k E|f|^p, and with D = |f|^p/||f||_p^p and s = Ck Jensen's inequality for the measure D dP gives
(||f||_s/||f||_p)^s = E[D e^{-(1-s/p)log D}] >= e^{-2k}, so ||f||_{Ck} >= e^{-2/C}||f||_p and log(2||f||_{Ck}/||f||_p) >= (1/2)log 2 for C >= 6.  (The blind reader states the inequality with the norm of order max(p,Ck); then this step is not needed.)   QED

## 4. Decision trees: reduction to small influences [proved]
Let I_i(f) = (<R,R>-||E_iR||_2^2)/||R||_2^2, sum_i I_i = k.  Let f in T_d and tau = 4k/d.  Build a tree: at a node (a subcube with some coordinates fixed) query a free coordinate with I_i >= tau for the restricted function, stop if there is none or if the depth is ceil(d/2) [fix 6; the text had [d/2], which is not correct for odd d].
Give a node the weight E[R^2; node]/E R^2.  A query of i lowers the mean of sum(I over free coordinates) by the I_i of the node, so the mean number of queries is <= k/tau = d/4, and at least half of the weight is on leaves of depth < d/2.
[fix 7] Such a leaf has depth at most [d/2] and has not reached the limit, so all I_i < 4k/d there, and f is in T_{d-[d/2]} on it (the indicator of the leaf depends on fewer than d/2 coordinates).  The mean of the energies over the leaves is at most k,
so the leaves with energy > 4k have weight at most 1/4.  So there is a leaf of depth < d/2 on which f is in T_{d'}, d' = d-[d/2] >= d/2, all I_i < 4k/d, and the energy is <= 4k.
**Reduction.** *Suppose there are eps, c' > 0 (they may depend on p) such that k_p(g) >= c'd' for all d' >= 1 and all g in T_{d'} with I_i(g) <= eps for every i.  Then k_p(f) >= min(eps/4, c'/8) d for all d and all f in T_d.*
Proof: otherwise k = k_p(f) < cd with c = min(eps/4, c'/8).  On the leaf above I_i(g) < 4k/d < eps and k_p(g) <= 4k < 4cd <= 8cd' <= c'd', a contradiction.   QED
(The blind reader has a variant with depth at most [d/2]: leaves with all I_i < 4k/d and energy <= 8k carry at least a quarter of E|f|^p.  This gives the same reduction with c'/16 in place of c'/8.)
