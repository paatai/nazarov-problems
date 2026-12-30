Curated by Paata Ivanisvili

# N191, constructor A: packing measure of C_a + lambda C_b for s < 1 -- a pointwise criterion and sparse heavy births for algebraic a, b

Started Tue 29 Dec 2026, 19:20 PT. This version: Tue 29 Dec 2026, 20:22 PT (work in progress, sections appended in order).

**Status: PARTIAL.** Neither GOAL 1 (all algebraic pairs) nor GOAL 2 (all pairs) is proved. Proved here (complete proofs, Sections 3-7):
(i) a new sufficient condition for P^s(C_a + lambda C_b) > 0, valid for every pair and every lambda (Theorem P): it suffices that at infinitely
many scales a^n all but boundedly many "births" of near-coincidences have a bounded total contribution; the exceptional births may be arbitrarily
heavy, so the condition is strictly weaker than liminf_r r^{-s} C_nu(r) < infinity (sheet item (4));
(ii) for algebraic a, b with log b/log a irrational and EVERY real lambda > 0, the heavy births (near-coincidences whose two digit-difference strings
have at most M non-zero entries) are sparse: for all but eps N of the scales n in (N, 2N], at most H(M, eps) of them are alive (Theorem H);
the tool is a pair version of Hokanson's diameter lemma (Matveev's theorem applied to the ratio of two near-coincidences, in which lambda cancels);
(iii) consequently, for algebraic a, b and every lambda, P^s > 0 unless the LIGHT part of the correlation sum (births all of whose near-coincident
configurations have more than M non-zero digit differences) has unbounded window averages, for every M (Corollary C); for s < log 2/log 3 the light
part can be replaced by the MEDIUM part (more than M, but fewer than rho times the depth, non-zero digit differences), because the dense part is
bounded uniformly by Shmerkin's L^q theorem (Corollary D).
Not claimed: positivity of P^s for any explicit pair. The smallest missing lemma is stated in Section 8 (bounded orbit averages of medium-sparse
near-coincidences); it holds for Lebesgue-almost every lambda.

## 1. Claims

**Setting.** 0 < a, b < 1/2, d_a = log 2/log(1/a), d_b = log 2/log(1/b), s = d_a + d_b < 1, theta = log(1/a)/log(1/b) irrational, lambda > 0.
C_a = {(1-a) sum_{i>=0} w_i a^i : w in {0,1}^N}, mu_a its natural measure; K = C_a x C_b, mu = mu_a x mu_b (fair independent digits
w_i(p), w'_i(p) of p in K), pi(x,y) = x + lambda y, nu = pi_* mu, E = C_a + lambda C_b = pi(K). k(n) = ceil(n theta), so b^{k(n)} <= a^n < b^{k(n)-1}.
Level-n cylinder Q_n(p) = {q in K : w_i(q) = w_i(p) (i < n), w'_i(q) = w'_i(p) (i < k(n))}. Cluster number
M_n(p) = #{level-n cylinders Q : dist(pi(Q), pi(p)) <= a^n}.
U = (1-a)(1 + sum_{i>=1} delta_i a^i), V = (1-b)(1 + sum_{i>=1} delta'_i b^i) with independent delta_i, delta'_i in {-1,0,1},
P(0) = 1/2, P(+1) = P(-1) = 1/4. For J, K >= 0: lambda_{JK} = lambda b^K / a^J; W = [w_-, w_+] = [(1-2a)/2, 2/(1-2b)];
KK(J) = {K >= 0 : lambda_{JK} in W} (at most N_1 elements). xi_J = frac(J theta + log lambda / log(1/b)).
phi_m(x) = sum_{i in Z, (1/b)^{x+i} in W} (1/4) ((1/b)^{x+i}/lambda)^{d_b} a^{-ms} P(|U - (1/b)^{x+i} V| <= (2+lambda) a^m), x in R/Z.

**Lemma 1 (cluster decomposition; every pair).** There are c_1, N_0, N_1 (depending on a, b, lambda) such that for all n and p:
M_n(p) <= N_0 + sum_{J < n-c_1} sum_{K in KK(J)} N_{JK}(p,n), where N_{JK}(p,n) = 0 unless w_J(p) != w'_K(p), and
sum_{K in KK(J)} E_p N_{JK}(p,n) <= phi_{n-J}(xi_J). Moreover phi_m is continuous for m >= m_1 and int_0^1 phi_m <= C a^{m(1-s)}.

**Theorem P (pointwise criterion; every pair).** Let H(n) be subsets of {0,...,n-c_1-1} and L(n) = sum_{J < n-c_1, J not in H(n)} phi_{n-J}(xi_J).
If |H(n)| <= H and L(n) <= Lambda for infinitely many n, then P^s(C_a + lambda C_b) > 0.

**Configurations.** For m >= 1 put m' = ceil(m theta). A configuration c of depth m is a pair of strings (delta_1..delta_m, delta'_1..delta'_{m'})
with entries in {-1,0,1}; t_U(c), t_V(c) are the numbers of non-zero entries, t(c) = t_U(c) + t_V(c). Its cylinder is the set of the points
(U(delta), V(delta')) whose first entries are those of c. c is near-coincident at (J,K) if its cylinder contains a point with
|U - lambda_{JK} V| <= (2+lambda) a^m. (J,K) is an M-birth of depth m if some near-coincident configuration at (J,K) of depth m has
t_U <= M and t_V <= M.

**Theorem H (heavy births are sparse; algebraic a, b).** Let a, b be algebraic, log b/log a irrational. For every M >= 1 and eps in (0,1) there are
mu_* and H such that for every real lambda > 0 and every N >= 1 the set
H_M(n) = {J : n-c_1-mu_* <= J < n-c_1} u {0 <= J < n-c_1-mu_* : some (J,K), K in KK(J), is an M-birth of depth n-J}
has at most H elements for all n in (N, 2N] except at most eps N of them. (mu_*, H depend on a, b, M, eps and, through c_1 and W, on lambda;
no arithmetic hypothesis on lambda is needed.)

**Corollary C.** Let a, b be algebraic, log b/log a irrational, s < 1, lambda > 0. Fix M and eps = 1/4 in Theorem H, and let L_M(n) be L(n) of
Theorem P for H(n) = H_M(n). If liminf_{N->infinity} (1/N) sum_{N < n <= 2N} L_M(n) < infinity, then P^s(C_a + lambda C_b) > 0.

**Corollary D.** Let in addition s < log 2/log 3. For rho > 0 let Med(J,m) = sum_{K in KK(J)} sum_c 2^{-t(c)}, the sum over the near-coincident
configurations c of depth m at (J,K) with max(t_U,t_V) > M and t(c) < rho (m+m') (medium configurations). If for some M, rho > 0
liminf_{N->infinity} (1/N) sum_{0 <= J < 2N} sum_{m >= 1} Med(J,m) < infinity, then P^s(C_a + lambda C_b) > 0.

## 2. Ledger
- Lemma 1, Theorem P: [proved], Sections 3-4. No irrationality or algebraicity needed. Quoted: density theorem for packing measures (sheet item (8)).
- Lemma 2 (pair lemma), Theorem H: [proved], Sections 5-6. Quoted: Lemma 3.3(b) of targets/cantor-sums-algebraic (Matveev + S-unit theorem).
- Corollary C: [proved], Section 7. Corollary D: [proved], Section 7, quoting Shmerkin (Ann. of Math. 189 (2019), Theorem 1.11, Theorem 7.2,
  Corollary 7.3, Lemmas 1.7, 1.8).
- P^s(C_a + lambda C_b) > 0 for an explicit pair: [open]. Missing lemma: Section 8.
- "liminf_n E(a^n) < infinity for algebraic pairs": [open]; not needed for P^s > 0 (Theorem P allows heavy births to be unbounded).

## 3. Proof of Lemma 1

*Separation.* For a level-n cylinder Q let J_Q = min{i < n : w_i(Q) != w_i(p)}, K_Q = min{i < k(n) : w'_i(Q) != w'_i(p)} (min of the empty set
= infinity). For q in Q, pi(q) - pi(p) = X + lambda Y, X = (1-a) sum_i eps_i a^i, Y = (1-b) sum_i eps'_i b^i, eps_i = w_i(q) - w_i(p).
If J_Q = infinity then |X| <= (1-a) sum_{i>=n} a^i = a^n; otherwise X = eps a^J U_q with eps = eps_{J_Q} = +-1, J = J_Q and
U_q = (1-a)(1 + sum_{i>=1} eps eps_{J+i} a^i) in [1-2a, 1]. Likewise |Y| <= b^{k(n)} <= a^n, or Y = eps' b^K V_q, V_q in [1-2b, 1].
Fix q in Q with |X + lambda Y| <= a^n (Q is compact). Choose integers c_1, c_2 with a^{c_1} <= (1-2a)/(2+2lambda) and
b^{c_2-1} <= lambda(1-2b) a^{c_1}/4. Then:
(a) J < infinity = K_Q: a^J(1-2a) <= |X| <= a^n + lambda a^n, so J >= n - c_1.
(b) J_Q = infinity > K: lambda b^K (1-2b) <= a^n + |X| <= 2a^n < 2 b^{k(n)-1}, so K >= k(n) - c_2.
(c) both finite, eps = eps': |X + lambda Y| >= max(a^J(1-2a), lambda b^K(1-2b)), so J >= n - c_1, K >= k(n) - c_2.
(d) both finite, eps = -eps', J >= n - c_1: lambda b^K(1-2b) <= a^J + a^n <= 2a^{n-c_1} < 2a^{-c_1} b^{k(n)-1}, so K >= k(n) - c_2.
(e) both finite, eps = -eps', J < n - c_1: then a^n <= a^J(1-2a)/2, so lambda b^K >= a^J U - a^n >= a^J(1-2a)/2 and
    lambda b^K(1-2b) <= a^J + a^n <= 2a^J: lambda_{JK} in W.
In cases (a)-(d) Q lies in the box of p of level (n - c_1, k(n) - c_2); it contains at most N_0 = 2^{c_1 + c_2} level-n cylinders (Q_n(p) included).
In case (e) (a *birth at (J,K)*) eps = 1 - 2w_J(p), eps' = 1 - 2w'_K(p), so eps = -eps' iff w_J(p) != w'_K(p). With
N_{JK}(p,n) = #{Q counted in M_n(p) of type (e) with (J_Q, K_Q) = (J,K)} this gives the decomposition of M_n(p), the vanishing of N_{JK}
when w_J(p) = w'_K(p), and K in KK(J), where #KK(J) <= N_1 = 1 + floor(log(w_+/w_-)/log(1/b)).

*Expectation.* All level-n cylinders have mu-mass 2^{-n-k(n)}, so for any function f of cylinders sum_Q f(Q) = 2^{n+k(n)} E_q f(Q_n(q)), q ~ mu
independent of p. If Q_n(q) is counted with a birth at (J,K), then |pi(q) - pi(p)| <= a^n + diam pi(Q_n(q)) <= (2+lambda) a^n, the first
differing x-digit of p, q is J, the first differing y-digit is K, and the signs are opposite: probability 2^{-J-1} 2^{-K-1} (1/2). Given this
event, pi(q) - pi(p) = eps (a^J U - lambda b^K V) with (U,V) distributed as in Section 1 (the entries eps eps_{J+i}, -eps eps'_{K+i} are
independent with law (1/4,1/2,1/4)). Since 2^{-n} = a^{n d_a}, 2^{-k(n)} > (b a^n)^{d_b} = a^{n d_b}/2 and 2^{-J-K} = a^{Js} (lambda_{JK}/lambda)^{d_b},
  E_p N_{JK}(p,n) <= (1/4) (lambda_{JK}/lambda)^{d_b} a^{-(n-J)s} P(|U - lambda_{JK} V| <= (2+lambda) a^{n-J}).
Finally log_{1/b} lambda_{JK} = xi_J + i with i = floor(J theta + log_{1/b} lambda) - K, distinct K giving distinct i; summing over K in KK(J)
gives sum_K E_p N_{JK} <= phi_{n-J}(xi_J).
*Continuity and integral.* U has no atoms (P(U = u) <= prod_i max_delta P(delta_i = delta) = 0), so P(|U - mu V| = rho) = 0 and
G_rho(mu) = P(|U - mu V| <= rho) is continuous (dominated convergence). G_rho(mu) = 0 unless mu in [1-2a-rho, (1+rho)/(1-2b)], which lies in the
interior of W when rho <= (1-2a)/4; so for (2+lambda) a^m <= (1-2a)/4 the indicator in phi_m is irrelevant and phi_m is continuous on R/Z.
Substituting mu = (1/b)^x: int_0^1 phi_m = int_W (1/4)(mu/lambda)^{d_b} a^{-ms} G(mu) dmu/(mu log(1/b)) <= C a^{-ms} int_R G(mu) dmu
= C a^{-ms} E[2(2+lambda) a^m / V] <= C' a^{m(1-s)}. QED
