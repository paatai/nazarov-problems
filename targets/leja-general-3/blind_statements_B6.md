Curated by Paata Ivanisvili

# Blind statements for constructor_B6.md (N162). Setting and claims only.

**Setting.** K is a compact set in the plane, diam K <= 1, uniformly perfect (it meets every annulus {cr <= |w-z| <= r}, z in K, 0 < r <= diam K). Omega = unbounded component of the complement of K, Gamma = its boundary, mu = harmonic measure of Omega at infinity. Assume mu(B(y,2r)) <= C_d mu(B(y,r)) for y in Gamma, 0 < r <= 1.
Let 0 < tau <= 1, ell = log(1/tau), and let x_0, x_1, ..., x_N in Gamma be distinct with |w_k(x_k)| >= tau max_K |w_k| for 1 <= k <= N, w_k(z) = prod_{i<k}(z-x_i). M_k = log max_K|w_k|.

**Statement 1.** Suppose that for some A_0 >= 1 and all 0 <= n < N, y in Gamma, r > 0 the number of i in (n,N] with x_i in B(y,r) is at most A_0(1+(N-n) mu(B(y,r))).
Then log( max_K|w_N| / |w_N'(x_j)| ) <= C (1+log(N-j)) for all 0 <= j < N, where C depends only on A_0, tau, C_d and the constant c of uniform perfectness. (There is no assumption about holes, i.e. discs with few of the last nodes.)

**Statement 2.** (No assumption on mu; K any compact set with diam K <= 1.) Let Lam >= 400. For 0 <= b < N put Phi_b = M_N - M_b - sum_{b<i<N} log|x_b-x_i|, Phi_N = 0. For every b < N there are a probability law P_b on {b+1,...,N}, numbers d_{b,a} > 0 (for P_b(a) > 0) and gamma_b >= 0 such that |x_a-x_i| >= Lam d_{b,a} for i = b and for all a < i <= N, and
Phi_b <= ell + 5/2 - (N-b-1) gamma_b + sum_a P_b(a) Phi_a + sum_{a<N} P_b(a) log^+( |x_a-x_b|/(4 d_{b,a}) ).

**Statement 3.** Let Lam >= 400, let E be a finite non-empty set in the plane with an order (index) on it, X a point not in E, R = dist(X,E). There are a random point Y in E, numbers d(y) > 0 for all possible values y of Y, and gamma >= 0 such that
(a) |y-x| >= Lam d(y) for x = X and for all x in E with a larger index than y; (b) for all x in E: E[ log|Y-x| ; Y != x ] <= log|X-x| - gamma + P(Y=x)(5/2 - log(4d(x))), where the last term is omitted if P(Y=x) = 0; (c) E log(|X-Y|/R) <= C(Lam).

**Statement 4.** If K is the closed unit disc (scaled to diameter 1) and tau = 1, then the hypothesis of Statement 1 holds for every such sequence and all N, with A_0 = 4.
