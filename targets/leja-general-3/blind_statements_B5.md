Curated by Paata Ivanisvili

# Blind statements for constructor_B5.md (N162). Setting and claims only.

**Setting.** For distinct points x_0,...,x_N in C let w_0 = 1, w_k(z) = prod_{l<k}(z-x_l). For a compact set K, 0 < tau <= 1, a tau-Leja sequence of K is a sequence in K with |w_k(x_k)| >= tau max_K|w_k| for all k >= 1.
D(j,N) = log max_K|w_N| - log max_K|w_j| - sum_{j<i<N} log|x_j-x_i|. K is uniformly perfect if it meets every annulus {cr <= |w-z| <= r}, z in K, 0 < r <= diam K, with a fixed c > 0.
A *greedy chain* (constant ell >= 0) consists of distinct points X_1,...,X_m in C and real numbers c_1,...,c_m with c_t - c_s <= ell + sum_{s<=l<t} log|X_t-X_l| for 1 <= s < t <= m. Delta(y) = c_m - c_1 - sum_{1<=l<m} log|y-X_l|.

**Statement 1.** Let Gamma be a finite union of closed segments of positive length, 0 < tau <= 1. There is C = C(Gamma,tau) such that D(j,N) <= C log(1/delta) for every compact K in Gamma, every tau-Leja sequence of K and all j < N for which x_0,...,x_N have mutual distances >= delta, delta <= 1/2.
(The points need not lie on the boundary of the unbounded component of the complement of K or of Gamma.)

**Statement 2.** Let K_delta be the boundary of the square [-1,1]^2 without an open interval of length delta on one side, together with a closed segment inside the open square, or a middle-third Cantor set on such a segment. For every tau-Leja sequence of K_delta: max_{K_delta}|w_n| <= n^C |w_n'(x_k)| for 0 <= k < n,
n >= 2, where C depends on tau and on the inner segment but not on delta.

**Statement 3.** For every R >= 2 there are x_0 = 0, x_1,...,x_N in {|z| <= R}, N <= 96R^2, with mutual distances >= 1/32, and a continuous h: C -> [0,infinity) with h(x_0) = 0, such that for every compact K containing x_0,...,x_N:
exp(-h(x_k))|w_k(x_k)| = max_K exp(-h)|w_k| for 0 <= k <= N, and |w_N'(x_0)| <= exp(-R/2) max_K exp(-h)|w_N|.

**Statement 4.** There are c > 0 and a compact connected set K_o in C with the following properties. K_o is the boundary of the unbounded component of its complement, and length(K_o n B(z,r)) <= r/c for all z, r. For arbitrarily large N there are points x_0,...,x_N in K_o with mutual distances >= N^{-3} and a continuous h: C -> [0,infinity) with
h(x_0) = 0, such that exp(-h(x_k))|w_k(x_k)| = max_{K_o} exp(-h)|w_k| for 0 <= k <= N, and |w_N'(x_0)| <= exp(-c (log N)^2) max_{K_o} exp(-h)|w_N|.

**Statement 5.** Let X_1,...,X_m be a greedy chain with constant ell, m >= 2, and let y be such that y, X_1,...,X_m have mutual distances >= delta and diameter <= 1. Then Delta(y) <= 1 + ell + (ell+2 lambda)(2 lambda m/log(2m-1))^{1/2}, lambda = log(8m/delta).

**Statement 6.** Let Q be a class of closed plane sets that is invariant under similarities, ell >= 0. Let H be the supremum of 0 and of the following numbers, over all Gamma in Q, z in Gamma, r > 0 and all greedy chains with constant ell and points on Gamma: (A) Delta(z), if |z-X_l| >= r for l < m and |z-X_m| < 2r;
(B) c_m - c_0 - sum_{1<=l<m} log|z-X_l| - log r for chains X_0,...,X_m with |z-X_0| < r, |z-X_l| >= r for 1 <= l < m, |z-X_m| < 2r. If H < infinity, then for all Gamma in Q, all greedy chains with points on Gamma and all y in Gamma different from the points X_l:
Delta(y) <= (H+1)(1+2 log(L/d)), d = min_l|y-X_l|, L = |y-X_m|.
