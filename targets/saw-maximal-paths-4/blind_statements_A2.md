Curated by Paata Ivanisvili

# Blind statements (constructor A, second part), N210, every dimension, top value with probability close to 1

Definitions, hypotheses and conclusions only. Do not open `constructor_A2.md`, `SKETCH_A2.md` or `blind_hints_A2.md` before your own proof is written.
You may use standard facts of percolation, and for Statement 2 the verified equivalence S14' of `targets/saw-maximal-paths` (see its `AUDIT.md`).

## Setting
Z^d, d >= 2, with nearest neighbours; |.| = maximum norm, B(x,r) = {z : |z-x| <= r}. A *path* is a finite sequence s = (s_1,...,s_n) of distinct sites such that successive sites are neighbours; it has n sites; its *ends* are s_1 and s_n; its *steps* are the pairs {s_i,s_{i+1}}. Sites are open with probability p = 1-q, independently. N_n is the number of paths with n sites, s_1 = 0, all of whose sites are open.

## Statement 1
For every d >= 2 there is q_0(d) > 0 such that for every q in (0,q_0(d)] there are delta > 0 and n_0 with P(1 <= N_n <= 2^{delta n}) <= e^{-delta n} for all n >= n_0.

## Statement 2
Let d >= 2 and let (w_x) be i.i.d. on Z^d with values in a finite set and P(w_0 = max) >= 1-q_0(d) (with a possibly smaller q_0(d) > 0 than in Statement 1). Let N^max_n be the number of the paths with n sites from 0 that maximise the sum of w over their sites. There are delta > 0 and n_0 with P(N^max_n <= 2^{delta n}) <= e^{-delta n} for all n >= n_0.

## Statement 3 (exact surgery, deterministic, every open/closed configuration)
Let Q be a cube in Z^d, L a finite set of pairs {x,y} of sites of Q (x = y allowed). An *open filling* of L in Q is a set of disjoint paths in Q, all sites open, that join the pairs of L; its size is the number of its sites. Let r be the unique open filling of L of maximal size, V(r) the set of its sites. For a = 1,...,m let (u_a,v_a) be a step of a path of r and U_a a finite set of sites with U_a cap V(r) empty, such that the sets U_a u {u_a,v_a} u {neighbours of U_a} are contained in pairwise disjoint cubes in Q
and u_a, v_a are the only sites of V(r) that have a neighbour in U_a. Suppose that there is a path from u_a to v_a all of whose other sites are in U_a, with at least one such site. Now open all sites of the U_a, and close all sites outside U_a u {u_a,v_a} that have a neighbour in U_a (for every a). Then the open fillings of L of maximal size are exactly those obtained from r by replacing every step (u_a,v_a) by a longest path from u_a to v_a whose other sites are in U_a.

## Statement 4 (deterministic)
For every d >= 2 there is an integer k >= 1 such that the following is impossible: s is a path in Z^d, B an open Euclidean ball of radius >= k without sites of s, y a site of s at Euclidean distance <= 1 from B, no end of s lies in B(y,k), and
(i) there are no step {u,v} of s and unit vector e orthogonal to v-u with u, v, u+e, v+e in B(y,k) and u+e, v+e not in s; (ii) there are no three successive sites x, z, x' of s, not on a line, with x, z, x', x+x'-z in B(y,k) and x+x'-z not in s.

## Statement 5 (deterministic)
Write x = (x_1,x') and f(x) = x_1+|x'|_1/4. Let C >= 1, t >= 4C+10 be integers, and let s be a path in Z^d without sites in [-t,t]^d and without ends in {x : t < x_1 <= t+C, |x'| <= 4C}, which has a site y_0 with (y_0)_1 > t, |y_0'| <= t, f(y_0) <= t+C. Then s has a step {y,z} with t < y_1 <= t+C, |y'| <= 4C, and there is a set U in B(y,6), disjoint from s, such that y and z are the only sites of s with a neighbour in U,
and there are at least two different paths from y to z that pass through all sites of U and through no other sites.
