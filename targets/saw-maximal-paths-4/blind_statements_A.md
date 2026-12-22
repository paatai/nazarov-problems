Curated by Paata Ivanisvili

# Blind statements (constructor A), N210, (Sat) in d >= 3

Definitions, hypotheses and conclusions only. Do not open `constructor_A.md`, `SKETCH.md` or `blind_hints_A.md` before your own proof is written.
You may use standard facts of percolation (van den Berg-Kesten; the outer boundary of a finite connected subset of Z^d is *-connected), and for Statement 2 the verified results S8 and S14' of `targets/saw-maximal-paths` (see its `AUDIT.md`).

## Setting
Z^d with nearest neighbours, l^1-norm |x|_1. Each site is *open* with probability p = 1-q, independently of the others. A *path* is a finite sequence s = (s_1,...,s_n) of distinct sites with |s_{i+1}-s_i|_1 = 1; it has n sites, and it is open if all its sites are open. N_n is the number of open paths with n sites and s_1 = 0. A path is *free of shortcuts* if |s_i-s_j|_1 = 1 implies |i-j| = 1.

## Statement 1
For every d >= 3 there are q_0 > 0 and c > 0, depending only on d, such that for 0 < q <= q_0 and all large n:
(a) P( there is an open path with n sites and s_1 = 0 that is free of shortcuts, and N_n < 2^{cn} ) <= e^{-n};
(b) P( 1 <= N_n < 2^{cn} ) <= e^{-c n^{(d-1)/d}}.

## Statement 2
Let d >= 3, and let (w_x) be i.i.d. on Z^d with values in a finite set, not almost surely constant, with P(w_0 = max) >= 1-q_0, where q_0 = q_0(d) is a suitable positive constant. The weight of a path is the sum of w over its sites; let N^max_n be the number of paths with n sites and s_1 = 0 of maximal weight. There is c' > 0, depending on d and the law, such that for all large n
P( N^max_n <= 2^{c' n^{(d-1)/d}/ln n} ) <= e^{-c' n^{(d-1)/d}/ln n}.

## Statement 3 (every d >= 2)
Let s = (s_1,...,s_n) be a path in Z^d, and let o be a site not in s that has a neighbour in s. Suppose that all sites at distance <= 2 from o are open, that s_1 and s_n are not neighbours of o, and that
(i) there are no 1 <= i < n and no unit vector e orthogonal to s_{i+1}-s_i such that s_i+e and s_{i+1}+e are both open and not in s and one of them is o;
(ii) there is no 1 < i < n such that s_{i-1}, s_i, s_{i+1} do not lie on a line and s_{i-1}+s_{i+1}-s_i = o.
Then at least three of the 2d neighbours of o are in s; if d = 2, all four are.

## Statement 4 (finite exact check)
Let T, L be such that L is divisible by 3, and let G = (Z/T) x (Z/L)^2 with nearest-neighbour edges. For (T,L) = (6,6), (6,9), (9,12), (12,12) there is a cycle in G that visits every site except those with x_2 = x_3 = 1 mod 3, such that no edge {x,y} of the cycle and no unit vector e orthogonal to y-x have both x+e and y+e unvisited, and at no site y at which the cycle turns, between its cycle neighbours x and z, is x+z-y unvisited.
