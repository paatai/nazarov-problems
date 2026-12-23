Curated by Paata Ivanisvili

# N122, bodies of constant width of small volume: sketch of ideas

Started 22 December 2026, 02:15 PT. Main item: (3), the exponential rate. K has constant width 2, r_n = smallest effective radius.

## Known
- Schramm 1988: r_n >= sqrt(3+2/(n+1)) - 1, so liminf r_n >= sqrt3 - 1 = 0.7320... His Problem 2: show that lim r_n exists and compute it.
- Arman, Bondarenko, Nazarov, Prymak, Radchenko 2024: limsup r_n <= 0.89071.
- D. Radchenko, Hexagon 2612.02091v1 (Dec. 2026): a self-dual cone in R^n has solid angle >= 2^{-n} (equality: orthants).

## Idea 1 (transport of the Gauss parametrization) - first test positive
p(u) = boundary point with normal u, R(u) = matrix of the principal radii, R(u)+R(-u) = 2 Id.
Map S(u) = alpha u + beta p(u) (boundary of alpha B + beta K). For typical u one has h(u) = 1+o(1) (concentration, h is odd up to the constant).
(i) S(u) lies in K if alpha^2+2 alpha beta+beta^2|p|^2+2 alpha+beta(2-|p|^2) <= 2 (use only |q|^2 <= 2, |q-p(u)| <= 2, <q,-u> <= h(-u) for q in K).
(ii) Jacobian: det(alpha+beta R(u)) det(alpha+beta R(-u)) >= (alpha^2+2 alpha beta)^{n-1}.
So Vol K >= (alpha^2+2 alpha beta)^{n/2} up to subexponential factors. Worst case |p| = 1: 0.763 > 0.732. Best case |p|^2 = 2: 0.8207.
=> Schramm's bound is not the exponential rate. To do: write this down carefully; then improve the case |p|^2 < 2.

## Literature found so far (02:43 PT)
- Schramm 1988, last page: "PROBLEM 2. Show that lim r_n exists and compute it." Only liminf >= sqrt3-1 and limsup <= 1 were known then.
- Hall, Prymak, Sujsuntinukul, arXiv:2606.30960v2: spherical problem; for width -> 0 their lower bound is again Schramm's. "The exact asymptotic behavior remains unknown and is likely a very hard question to answer."
- Duan, Zhang, arXiv:2610.38257: item (1) of the task (at almost every antipodal pair one radius is 0, the opposite one is w) is their theorem. Not a target.

## Typical structure (heuristic, to be made rigorous)
v uniform on the sphere, H(x) = typical value of dist(v, xK) (concentrated, convex in x, H(0)=1, H'(0)=-1), Phi = H+2x = typical max_q |v-xq|.
b_x = |q|^2 for the farthest point q; Phi^2 = 1+2x+int_0^x (x-y)... (b nondecreasing, b<=2), s_x = |p|^2 for the nearest point p (nonincreasing), s_0=b_0.
For self-dual cones: b = 2, and conic intrinsic volumes (v_k = v_{n-k}) give at once 0.8207; with the 2^{-n} theorem and Ehrhard's inequality about 0.84.

## 02:55 PT. First lower bound (complete proof in outline; in the report this is Theorem 2, with a better constant)
K of constant width 2, circumcentre 0, so |q|^2 <= 2n/(n+1) < 2 on K, 0 in K. h = 1+f, f odd, p = grad h, p(-u) = p(u)-2u, R(-u) = 2-R(u), 0 <= R <= 2.
S(u) = alpha u + beta p(u), 0 <= beta <= 1. For q in K: -<u,q> <= 1-f, -2<p,q> <= 4-|p|^2-|q|^2, |p|^2 >= h^2 >= 1+2f. Hence
|S-q|^2 <= 2 + alpha^2+2 alpha beta+2 alpha+beta+beta^2 - 2(1-beta)(alpha+beta) f(u).
So S(u) in K for |f(u)| <= eps if alpha^2+2 alpha beta+2 alpha+beta+beta^2 <= 2-O(eps). E = {|f|<=eps} = -E has measure 1-o(1) (h is sqrt2-Lipschitz, f odd).
Vol K / Vol B >= alpha int_E det(alpha+beta R) >= alpha (alpha^2+2 alpha beta)^{(n-1)/2} sigma(E)  (pair u,-u; (alpha+beta r)(alpha+2beta-beta r) >= alpha^2+2alpha beta).
=> liminf r_n >= max sqrt(alpha^2+2alpha beta) = 0.7632... > sqrt3-1 (beta = 0 is Schramm; derivative in beta at 0 is positive).

## Idea not used in the end (02:55 PT): mixtures of farthest points
For xi >= 0 let q_xi(v) = argmax over q in K of <q,v>+xi|q|^2/2 (farthest point from -v/xi), b_xi = |q_xi|^2 (nondecreasing in xi).
S = alpha v + int q_xi d nu(xi), mass beta. With nu = uniform on [0,(1-beta)/alpha] the condition S in K becomes exactly alpha^2+2alpha beta+2beta^2+2alpha <= 2 (the best case |q|^2 = 2, value 0.8207). Jacobian for xi > 0 is the problem (eigenvalues of D q_xi up to 2/H(xi)).

## 02:58 PT. MAIN RESULT CANDIDATE: lim r_n exists (first half of Schramm's Problem 2)
K in R^n of constant width 2, F(y) = max_{q in K}|y-q| (convex), K = {F <= 2}, R = circumradius <= sqrt2.
1. P = k^{-1/2}(K x ... x K) in R^{nk} has diameter 2. Every completion L of P lies in W = {k^{-1/2}(y_1..y_k): (1/k) sum F(y_i)^2 <= 4}, and this implies (1/k) sum F(y_i) <= 2.
2. g(s) = log Vol{F <= s} is concave (Brunn-Minkowski), slope at s = 2+ is theta <= n/(2-R) <= 2n.
   Vol{sum F(y_i) <= 2k} <= (int exp(theta'(2-F)))^k, theta' = theta+1/2, and int exp(theta'(2-F)) <= 2 sqrt(e) theta' Vol K <= 8n Vol K.
3. k^{-1/2}(B^n)^k is contained in B^{nk}. So r_{nk}^{nk} <= (8n)^k r_n^{nk}, that is r_{nk} <= (8n)^{1/n} r_n for all k.
4. From dimension M to M+1: P = sqrt(t) K x sqrt(1-t)[-1,1], t = M/(M+1): r_{M+1}^{M+1} <= C sqrt(M+1) r_M^M.
=> limsup r_N <= (8n)^{1/n} r_n for every n => limsup <= liminf. The limit exists.
With the first lower bound: 0.763 < lim r_n <= 0.89071... (improved to 0.7919 at 03:07 PT)
To do: literature check for the existence of the limit; spherical version (Hall-Prymak-Sujsuntinukul say it is unknown there too); write up.

## 03:05 PT. Simplifications and the sphere
- Step 4 is simpler: complete K x {0} in R^{M+1}. L lies in {(x,z): F(x)^2+z^2 <= 4}, contained in K x [-2,2], so Vol L <= 4 Vol K.
- Sphere, w <= pi/2 (c = cos w >= 0): K complete of diameter w in S^{N-1}, m(y) = min_{q in K}<y,q> (concave, homogeneous), psi = m-c|y|, {psi>=0} = cone K.
  P = {(q_1..q_k)/sqrt k}; completion L lies in {sum psi(x_i) >= 0}; Gaussian + log-concavity: nu(L) <= (poly(N) nu(K))^k. K x {0}: nu(L) <= nu(K).
- Sphere, w > pi/2: polarity; K' = K^* has width pi-w, L = (completion of P(K'))^* lies in {sum m'(x_i) >= 0}. Same estimate. So lim sigma_n(w) exists for every w (HPS: "not known").
- Search engine text at 03:00 PT claims "by Fekete's lemma the limit exists" without any source; the cited pages do not contain it. HPS (11 Aug. 2026) say it is not known.

## 03:50 PT. Second result, candidate: permutation-invariant bodies
Self-dual cones: conjecture sum v_k x^k >= ((1+x)/2)^n (orthant extremal). True for n <= 4 by the 2^{-n} theorem; no counterexample in random tests for n = 5; I have no proof (the monotonicity proof does not survive a soft weight: boundary terms).
S_n-invariant K: points = increasing functions P on (0,1) (sorted coordinates times sqrt n), distance of orbits D(P1,P2) = |P1+P2^-|, P^-(p) = -P(1-p).
P = mu + S + A, S odd about 1/2, A even with mean 0, |A'| <= S'. D(P1,P2)^2 = |S1+S2|^2+|A1-A2|^2+(mu1-mu2)^2 <= 4. So |S| <= 1 on K.
Volume rate = max of the entropy int log P'. For the body of the source the maximizer is Q* (two half-normals), rate 0.89071.
Question: is Q*+tau in K for some tau, for every S_n-invariant K of constant width 2? Then 0.89071 is the exact rate in this class (this includes simplex-symmetric bodies).
Helly on the line: need l1+l2 >= sqrt(4-|S1+S2|^2-|A1-A2|^2), l_i^2 = 4-|S_Q+S_i|^2-|A_Q-A_i|^2, for all admissible (S_i,A_i).

## 03:50 PT (approx.). Permutation-invariant bodies: reduction to a one-dimensional problem
Let X (increasing function on (0,1)) maximize the entropy on the S_n-invariant body. Its normal is w = -theta*score(X), |w| = 1, theta = I(X)^{-1/2}. Its antipode Z satisfies Z^- = 2w - X, and Z is in the body, so D(Z,Z) <= 2.
Write X = sqrt(m) xi, m = 2 theta, xi with density exp(-x^2/2 - tau(x))/Z, tau convex (Z^- increasing in X). J = 1+E tau''(xi) = Fisher information of xi, N = entropy power of xi (N = 1 for the standard Gaussian).
Condition D(Z,Z) <= 2  <=>  E (tau'(xi)-tau'(xi~))^2 <= J, xi~ = antimonotone copy of xi.   Volume rate: r^2 = 4N/J.
CLAIM TO PROVE: 4N/J >= 0.89071^2 under this condition; the extremal tau is one-sided quadratic (the source), tau = 0 gives nothing, tau = x^2/2 is the ball (r=1).
If true: 0.89071... is the exact exponential rate among all S_n-invariant bodies (and all bodies with the symmetries of a regular simplex).
Family test a_s = phi(s): phi = t (source) is best among 10 trial functions phi.

## 04:00 PT (approx.). PROOF for permutation-invariant bodies (second main result)
K in R^n, S_n-invariant, constant width 2. E(x) = sum_{i<n} log(x_{i+1}-x_i) on the chamber x_1<...<x_n. Phi(K) = max_{K} exp E.
CLAIM: Phi(K) >= Phi(M_n) for every n, M_n = body of the source {|v|^2+(|w|+sqrt2)^2 <= 4}.
Proof. X = maximizer on K, N = grad E(X), w = N/|N| normal at X, sum w_i = 0, w increasing; Z = X-2w in K, P = -Z increasing, X+P = 2w. |P-rev P| <= 2 since rev Z in K.
 If |P+Q-c1| <= 2 for an increasing Q, then <Q,w> <= <X,w>, so E(Q) <= E(X) (concavity).
 Pairs (up j, lo j): s = (P_up-P_lo)/2, a = (P_up+P_lo)/2, |da| <= ds, so a = A(s) with A 1-Lipschitz on R (extension). |s|^2 <= 1/2.
 Let y in M_n, increasing, sigma = (y_up-y_lo)/2, alpha = (y_up+y_lo)/2. Put Q_up = sigma-A(alpha), Q_lo = -sigma-A(alpha).
 Gaps: paired products (d sigma)^2-(dA)^2 >= (d sigma)^2-(d alpha)^2, so E(Q) >= E(y).
 |P+Q|^2 = 2 sum (s+sigma)^2 + (A(s)-A(alpha))^2 <= 2 sum (s+sigma)^2+(s-alpha)^2 = |y|^2+4|s|^2+4 sum s(-y_lo) <= |y_+|^2+(|y_-|+sqrt2)^2 <= 4.  QED
 Volume: Vol K = e^{n+o(n)} n! Phi(K), uniformly in K. So Vol K >= e^{-o(n)} Vol M_n: 0.89071... is the exact rate among S_n-invariant bodies; same for the symmetries of a regular simplex (U_n).

## 04:06 PT. State at the end
- Written: constructor_A.md (limit exists, >= 0.7919, sphere, formula), constructor_A_symmetric.md (exact rate 0.89071... for permutation-invariant and simplex-symmetric bodies).
- Correction made at 04:02 PT: a draft remark said that for n = 3 the simplex-symmetric minimizer is slightly smaller than U_3. Wrong: it is U_3 (Hexagon 2612.02994, Theorem 1). For every fixed n >= 4, U_n is not a local minimizer.
- In constructor_A.md, Section 9, the search period should read 02:25-03:17 PT (the file was already announced with its checksum, so it was not changed).
- Matrix analogue (conjugation-invariant bodies, positive semidefinite cone): rate about 0.912, no better upper bound.
- Not solved: the value of the limit without symmetry. Natural guess: 0.89071... Missing: a replacement for the reversal (rev Z in K), which is the only place where the symmetry enters essentially.
- Conjecture left open: for a self-dual cone C in R^n with conic intrinsic volumes v_k, sum v_k x^k >= ((1+x)/2)^n for 0 <= x <= 1 (true for n <= 4; x = 0 is the 2^{-n} theorem).
