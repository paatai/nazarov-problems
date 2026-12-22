Curated by Paata Ivanisvili

# Statements for a blind reconstruction, target saw-maximal-paths-3 (problem N210), 22 December 2026
Definitions, hypotheses and conclusions only.

## Notation
Paths in Z^d are finite sequences of distinct sites, consecutive sites at l1-distance 1; |s| = number of sites; a path is also regarded as the set of its sites. |x| = |x|_1. B_m = {x in Z^d : |x| <= m}, L_m = {x in Z^d : |x| = m}.
sg = sign. For x != 0, i(x) = smallest index i with |x_i| = max_k |x_k|, and phi(x) = x-sg(x_i)e_i with i = i(x).

## S1 (staircases)
Let d >= 2. There is m_0 such that for every m >= m_0 there is a family of pairwise disjoint paths x_0,y_1,x_1,y_2,...,y_q,x_q (q >= 2 may depend on the path, x_j in L_m, y_j in L_{m-1}) such that the sites phi(x), x in L_m on none of these paths, are pairwise distinct and lie on none of these paths.

## S2 (re-linking in a ball)
Let d >= 2, N = floor(M/(8d)), D = {-N,...,N}^d, e^1 = (N,0,...,0), e^2 = (N,1,0,...,0). There are C_1, M_1 depending only on d such that for all M >= M_1 and every path s in Z^d whose first site is not in B_M and which visits B_{M-1}, there is a set A in B_M \ D with |A| <= C_1M^{d-1}log M for which (a) or (b) holds:
(a) for every path r in D from e^1 to e^2 there is a path s^r with the same first and the same last site as s, s^r \ B_M = s \ B_M, s^r cap D = r, s^r cap (B_M \ D) = A;
(b) the last site of s is in B_M, and for every path r in D that starts at e^1 there is a path s^r with the same first site as s, s^r \ B_M = s \ B_M, s^r cap D = r, s^r cap (B_M \ D) = A, and s^r ends with r.
In both cases every step of s that has an end outside B_M is a step of s^r (up to orientation).

## S3 (maximal self-avoiding paths)
(w_x), x in Z^d, i.i.d. with values in a finite set T of real numbers. SAW_n = set of the paths with n sites that start at 0, W_s = sum of w_x over the sites of s, Pi_n = set of the s in SAW_n with maximal W_s.
Let d >= 2 and P(w_0 = max T) < p_c^site(Z^d) (critical probability of Bernoulli site percolation). Then there are delta > 0 and n_0 such that P(|Pi_n| <= 2^{delta n}) <= e^{-delta n} for all n >= n_0.

## S4
In the situation of S3 there are M, delta > 0, n_0 such that for n >= n_0, with probability at least 1-e^{-delta n}, for every s in Pi_n there are at least delta n pairwise disjoint balls Q = v+B_M with the following property: there is a path t != s with |t| = |s|, the same first site, the same weight, t_i = s_i whenever s_i is not in v+B_{M-1}, and t_i in v+B_{M-1} whenever s_i in v+B_{M-1}.

## Allowed input for S3 and S4
`targets/saw-maximal-paths-2/constructor_A.md`, Sections 3 and 4 (concentration, existence of the limit mu, mu < 1 below the percolation threshold, reduction to one estimate in the mean); they were audited before.
