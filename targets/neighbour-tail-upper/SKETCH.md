Curated by Paata Ivanisvili

# N066, upper bound for P{N_z >= N}. Ideas (22 December 2026, started 05:06 PT)

Goal: P{N_z >= N} <= exp(-c N^p) with p > 1. Known: p = 1. Conjecture p = 7/5 (lower bound for the probability: `targets/neighbour-tail-lower`).

## Skeleton (all steps still to be proved)
1. TREE. The boundary of B(a) consists of ascending separatrices of saddles. For a boundary saddle s_k let s'(k) (parent) be the first lower boundary saddle that the strand of s_k passes. Each saddle is the parent of at most two others (one for each of its two ascending separatrices).
   So at least N/2 different parents: most parents are not deep (depth <= C cost/N =: C Y) and are far from a.
2. PRECISION. The strand of B(a) at s'(k) has area <= pi e^{-2T(s'(k))}: the ascending separatrix of s'(k) passes s_k at flux distance <= e^{-2T}. T >= c N^{2/3} Y^{-2/3}.
3. ASCENDING ROUTES. The route is followed upwards from s'(k): (a) the ascending flow contracts, so the route is determined by f up to a left/right decision at every close encounter with another saddle: small entropy, no problem with many strands on one ridge;
   (b) U >= U(s'(k)) on the whole route, so its depth is <= C Y.
4. RIGIDITY. f_x = f + sum x_j psi_j, psi_j a local phase rotation at s_j. Interpolate log|f_x|, log|f_x'| linearly (only Delta U = -2 is used). Exact formula: the flux coordinate q of a separatrix on a transversal satisfies dq/dtheta = int e^{-2t} d(phi), phi = arg(f_x'/f_x).
   If x, x' have the same data, then |x_k - x'_k| <= e^{-cT} for all k (maximum principle; other saddles influence the route k only at times >= C Y if the s_k have distances >= C Y).
5. So P <= e^{small} * prod e^{-cT} over N/(C Y^2) saddles. Balance: N T / Y^2 = N Y, T = N^{2/3} Y^{-2/3}: Y = N^{2/11}, p = 13/11.

Improvements to look for later: separation sqrt(Y) (p = 5/4), separation O(1) (p = 7/5).
