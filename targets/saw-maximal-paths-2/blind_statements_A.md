Curated by Paata Ivanisvili

# Statements for a blind reconstruction (problem N210, second attack)

## Setting
Let d >= 1 and let (w_x), x in Z^d, be i.i.d. real random variables with values in a finite set T. A *path* is a finite sequence
s = (s_1,...,s_n) of distinct sites of Z^d with |s_{i+1} - s_i|_1 = 1; n is its number of sites. SAW_n is the set of paths with n sites and
s_1 = 0. The weight of s is W_s = w_{s_1} + ... + w_{s_n}. A path in SAW_n is *maximal* if it maximises W over SAW_n; N_n is the number of maximal
paths in SAW_n. p_c^site(Z^d) is the critical probability of Bernoulli site percolation on Z^d.

## Statement A (main)
Let d = 2 and P(w_0 = max T) < p_c^site(Z^2). Then there are delta > 0 and n_0 (depending on the law of w_0) such that
        P( N_n <= 2^{delta n} ) <= e^{-delta n}   for all n >= n_0.

## Statement A' (stronger form)
Under the same hypothesis there are an integer K, delta > 0 and n_0 such that, for n >= n_0, with probability at least 1 - e^{-delta n} EVERY maximal
path s in SAW_n has the following property: there are at least delta n pairwise disjoint squares Q of side K such that s can be changed inside
Q only (a second path t != s in SAW_n with t_i = s_i whenever s_i is not in the interior of Q, t_i in the interior of Q whenever s_i is, and W_t = W_s).

## Statement B (deterministic; plane)
Let K >= 20, let Q = {0,...,K-1}^2 + z be a square in Z^2 that does not contain 0, and let D = {6,...,K-7}^2 + z. Let s be a path with s_1 = 0 that
visits D. Then at least one of the following holds.
(a) For every path r inside D from (6, m) + z to (6, m+1) + z, m = floor(K/2), there is a path s' with s'_1 = 0, with s' \ Q = s \ Q (as sets of sites)
    and s' cap D = r (as sets of sites).
(b) There is a site e in D such that for every path r inside D that starts at e there is a path s' with s'_1 = 0, s' \ Q = s \ Q and s' cap D = r.
Moreover every nearest-neighbour step of s between two sites outside Q is also a step of s' (possibly in the other direction).

## Statement C (reduction in every dimension)
Let d >= 2 and P(w_0 = max T) < p_c^site(Z^d). Suppose that the analogue of Statement B holds in Z^d for cubes, in the following weak form: for every
eta > 0 there is K_0 such that for every K >= K_0 there is an integer 1 <= t <= eta K for which the conclusion "(a) or (b)" holds for all cubes Q of side K
with 0 not in Q, all paths s from 0 that visit D = {x in Q: dist_infinity(x, complement of Q) > t}, with two fixed neighbouring sites
e_1, e_2 on the boundary of D in place of the two sites of (a). Then the conclusion of Statement A holds in Z^d for this law.
