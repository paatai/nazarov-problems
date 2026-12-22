Curated by Paata Ivanisvili

# Sketch (target large-spaces-3, N142 / N141)

## Step 1. Reduction of a counterexample to a finite-dimensional question (complete, short)
Call a symmetric convex K in B_2^m C-large if for every a >= 0, |a|_2 <= 1, some v in C K has |v_j| >= a_j for all j.
Affine problem for (K, z, a): find t in [1/4, T] and u with |t z_j + u_j| >= a_j for all j, |u|_K as small as possible.

(Q') Suppose there is C such that for every n there are m, a C-large K_n in B_2^m, vectors z, a in R^m, |z|_2 <= 1, |a|_2 <= 1, a >= 0, such that
     |t z + u| >= a (all coordinates), 1/4 <= t <= n   implies   |u|_K >= n.
Then N142 has a negative answer.

Construction. After scaling: z^(n), a^(n) of l^2 norm <= 2^{-n}, K_n C-large, z^(n) in K_n (add +-z^(n) to K_n), and |t z^(n) + u| >= a^(n), 1/2 <= t <= n implies |u|_{K_n} >= 1/4.
X = { (t, v^(1), v^(2), ...) : |v^(n) - t z^(n)|_{K_n} -> 0 }, norm max(|v|_2, sup_n |v^(n) - t z^(n)|_{K_n}).
- finitely (C+2)-large: given a finite target take t = a_0, v^(n) = solution of size C|a^(n)| in K_n for n <= N, v^(n) = t z^(n) for n > N.
- not large: target (1/2, a^(1), a^(2), ...).
So: "large does not imply affine-large" (for finite-dimensional bodies, with uniform constants) disproves N142 and N141.

## Step 2. To do: (Q')
