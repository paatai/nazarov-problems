Curated by Paata Ivanisvili

# Statements for a blind reconstruction, part 4 (problem N210, the critical case in the plane)

## Setting
Let (w_x) be i.i.d. on Z^2 with finitely many values. A path is a finite sequence of distinct sites with successive sites at Euclidean distance 1. Pi_n is the set of the paths s with n sites and s_1 = 0 that maximise the sum of w over s, N_n = |Pi_n|. p_c = p_c^site(Z^2). A site is *open* if w_x is the largest value, otherwise *closed*.

## Statement I
Let P(w_0 = largest value) = p_c. There are delta > 0 and n_0 such that P( N_n <= 2^{delta n} ) <= e^{-delta n} for all n >= n_0.

## Statement I1
Let P(w_0 = largest value) = p_c. For every eps > 0 there is c > 0 such that for large n, with probability at least 1-e^{-cn}, every s in Pi_n has at most eps n closed sites.

## Definitions
Let Q be a square. A *link set* L in Q is a set of pairs {x,x'} of sites of Q (x = x' allowed). An *open filling* of L in Q is a set of disjoint open paths in Q that join the pairs of L (for x = x' the path is x); its size is the number of its sites. Let r be an open filling, V(r) the set of its sites. A *place* of r consists of a path tau of r, indices i < j and a set U of sites of Q with U cap V(r) empty, such that
(a) tau_i and tau_j are the only sites of V(r) \ {tau_{i+1},...,tau_{j-1}} with a neighbour in U; (b) the longest paths from tau_i to tau_j with all other sites in U have at least j-i sites in U, and there are at least two of them.
*Surgery:* open U; close tau_{i+1},...,tau_{j-1} and all sites outside U u {tau_i,tau_j} that have a neighbour in U.

## Statement K1 (deterministic)
Let r be the unique longest open filling of L in Q, with m places such that the sets (U, its neighbours, the segment tau_i..tau_j) of different places lie in disjoint squares. After the surgeries at all these places the longest open fillings of L are exactly those that one gets from r by replacing, at each place, the segment from tau_i to tau_j by one of the longest paths in (b).

## Statement K2 (deterministic)
Let s be a path, xi in Z^2, y = s_m a site of s with the smallest Euclidean distance rho to xi, rho >= 100, no end of s within distance 3 of y. Then for each sign +- there are a neighbour c of y and a lattice path from c to xi, all of whose sites have distance < rho from xi, such that the neighbours of c in s are among y and s_{m+2} (sign +) resp. y and s_{m-2} (sign -), and no other site of this lattice path has a neighbour in s.

## Statement K3
Let sites be open with probability p_c, independently. For every pi > 0 there is M such that with probability at least 1-pi the following holds for a square b of side M and the concentric square b* of side 9M: if a path s starts and ends outside b*, visits b and is open in b*, then for every square Q that contains b* and no end of s and in which s is open, the maximal blocks of s in Q (as a filling) have a place in b*.

## Statement J (all laws in the plane)
Given Statement I and the known results for P(w_0 = largest value) < p_c (part 1) and > p_c (part 3): for every law with finite support there is delta > 0 with P( N_n <= 2^{delta n} ) <= e^{-delta n} for all large n.
