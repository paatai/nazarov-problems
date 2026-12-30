Curated by Paata Ivanisvili

# N162, file B8, LEVEL 2: statements of the key steps, no proofs

Every statement has to be proved in your report or named as a gap; you may change the lemmas. Notation of your input file; D(l,t) = depth of x_l at the time t [D(j,N) = log(||w_N||_K/|w_N'(x_j)|) for the pair of the theorem], S(k) = {s <= N : N-s < 2^k}, B_k = S(k+1)\S(k), kap = 1+[log_2 N].

**What may be used from the published paper (bound with log^3):** for the exact chain from x_j (balayage onto the later nodes) with total number of visits Q and total capacity gain Gam: D(j,N) <= (1+ell)Q-Gam, max D <= C L^4, and the identity for the sum over one dyadic block: sum_{t>j, t in B_k}psi_k(x_t) <= Hmax+(1+ell)Q_k+2Gam_k with sum_k Q_k = Q, sum_k Gam_k = Gam, Hmax = ell+max D+log(1/eps); here D_k = C minus the closed discs of radius 2 eps about the nodes of S(k), g_k its Green function, psi_k = g_k(x_j,.), eps = delta_N L^{-30}/1000.

**Definitions.** M = L^20, A = L^30, a = log A. For b < N let E_b = {x_{b+1},...,x_N}. A set C in E_b is *isolated* if diam C <= dist(C,(E_b u {x_b})\C)/(20A). The maximal isolated sets C_i form a partition of E_b; d_i = dist(C_i,(E_b u {x_b})\C_i)/A, Y_i = the point of C_i with the largest index. *Chain with fat targets:* a planar Brownian motion W from x_b (or from a uniform point of a small circle about x_b) runs until it hits a circle |z-Y_i| = d_i, then until |z-Y_i| = M d_i, where it is accepted with a probability close to 1 (rejection sampling, so that the accepted point is uniformly distributed on this circle); then it "lands" at Y_i and waits there until the index of Y_i. If the acceptance fails, the chain is killed ("clean chain"). p_s = P(x_s is visited), V = sum p_s, Cost = E sum log(|x_a-x_b|/d_b(a)) over the jumps b -> a, a < N, d_b(a) = d_i if x_a = Y_i.

**K1 (cost and depth).** D(j,N) <= (ell+3)V+Cost+(2/M)V max(max D,0).

**K2 (supermartingale).** Before the first landing in S(k) W does not meet the discs of radius 2 eps about the nodes of S(k); so g_k(W,z) is a supermartingale along the clean chain, and p_s <= psi_k(x_s)/4 for s > j not in S(k).

**K3 (energy inequality).** Let A(k,m) = {s in B_k : s > j, 2^{-m-1} < psi_k(x_s) <= 2^{-m}} (without the at most L exceptional s with |x_s-x_j| small compared with the distance of x_s from the later nodes) and th(k,m) the probability that A(k,m) is visited. Then sum_{s in A(k,m)}p_s <= 2(th(k,m)·sum_{s in A(k,m)}psi_k(x_s))^{1/2}. [Tool: the energy with respect to g_k of the law of the position of W, restricted to the paths that have visited A(k,m), decreases by at least 4p_s^2 at the departure from x_s.]

**K4 (number of level sets).** The expected number of pairs (k,m) with a visit in A(k,m) is <= C log N·log(2+L+Hmax+Q+Gam).

**K5.** Hence V <= 3L+C(kap a_1(kap Hmax+Q+Gam))^{1/2}, a_1 = log(2+L+Hmax+Q+Gam).

**K6 (cost).** Cost <= C a^3 V+2L. [Tools: hitting estimates for the circles, no large gaps between clusters; telescoping of log R_b, R_b = distance of x_b from the later nodes; a "covered length" that telescopes.]

**End.** K1, K5, K6 and (1+ell)Q-Gam >= D(j,N), with the known a priori bounds, give Theorem 1.
