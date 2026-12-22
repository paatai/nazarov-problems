Curated by Paata Ivanisvili

# Statements for a blind reconstruction, part 5 (problem N210, high dimension at and above the critical value)

## Setting
Let (w_x) be i.i.d. on Z^d with finitely many values. A path is a finite sequence of distinct sites with successive sites at Euclidean distance 1. Pi_n is the set of the paths s with n sites and s_1 = 0 that maximise the sum of w over s, N_n = |Pi_n|. p = P(w_0 = largest value), p_c = p_c^site(Z^d). A site is *open* if w_x is the largest value, otherwise *closed*.

## Statement L
There are absolute constants d_0 and c_1 > 0 such that for all d >= d_0 and p_c <= p <= c_1 log d / d there are delta > 0 and n_0 with P( N_n <= 2^{delta n} ) <= e^{-delta n} for all n >= n_0.

## Statement L' (percolation form)
Let sites be open with probability p, independently, d >= d_0, p_c < p <= c_1 log d / d. Let N_n be the number of open paths with n sites that start at 0. Then there is delta > 0 with P( 1 <= N_n <= 2^{delta n} ) <= e^{-delta n} for all large n.

## Definitions for Statements M and P
Partition Z^d into cubes b of side M; b* is the concentric cube of side 9M. **(Pl)** for b: every path s that starts and ends outside b*, visits b and is open in b* has a step (u,v) for which there is a finite set U that does not contain u and v such that: U and all its neighbours are in b*; no open site of b* different from u, v is in U or has a neighbour in U;
u and v have a neighbour in U; and among the paths from u to v with all other sites in U (at least one) there are at least two longest ones.

## Statement M (every d >= 2, p_c <= p < 1)
If for every pi > 0 there is M such that (Pl) has probability at least 1-pi, then there are delta > 0 and n_0 with P( N_n <= 2^{delta n} ) <= e^{-delta n} for all n >= n_0.
(Known and allowed: for a law whose largest value has probability p' > p_c, P( max over paths with n sites from 0 of the number of sites with the largest value <= n+1-m ) <= (1-theta(p'))^{m-1}; and the maximum M_n of the sum of w over paths with n sites from 0 satisfies P( |M_n - E M_n| >= t ) <= C exp(-c t^2/n).)

## Statement P (places in high dimension)
There are absolute constants d_0 and c_1 > 0 such that for d >= d_0, 1/(2d) <= p <= c_1 log d / d and sites that are open with probability p independently, the probability of (Pl) tends to 1 as M -> infinity.
