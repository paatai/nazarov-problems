Curated by Paata Ivanisvili

# Sketch: the full problem N162 (polynomial Lebesgue constants for tau-Leja points on all uniformly perfect K in C)

Written 22 December 2026, about 00:25 PT. Main problem: **N162, part (ii)** (polynomial growth for every K satisfying (H): cap K > 0 and g_K(z) <= A dist(z,K)^b).
Notation: c = cap K, mu = equilibrium measure, w_n = prod_{j<n}(z-x_j), M_n = log(||w_n||_K / c^n) >= 0, sigma_n = sum_{j<n} delta_{x_j} - n mu, and
U^{sigma_n}(z) = log|w_n(z)| - n log c - n g_K(z). A_{n,k} = log(||w_n||_K/|w_n'(x_k)|).
Known inputs: Theorem C of `targets/leja-complex-2` (M_n <= C log^2 n for every K with (H); audited), separation |x_i-x_j| >= Delta_n = c' n^{-1/b}.

## Reduction (used in every idea below)
Under (H), ||w_n/(z-x_k)||_K <= e^A n^{1/b} ||w_n||_K (Bernstein-Walsh at distance n^{-1/b}), and ||L_{k,n}||_K >= ||w_n||_K/(diam K |w_n'(x_k)|).
So Lambda_n is polynomially bounded **if and only if** A_{n,k} <= C log n for all k < n. Also w_n = T_n - L_n(T_n) for the Chebyshev polynomial T_n, and
||T_n|| <= c^n n^C under (H) (from Fekete points), so polynomial Lambda_n forces M_n = O(log n): the norms of the Leja polynomials must be polynomial.

## Idea 1: a general "random path" (Andrievskii-Nazarov switching with many references)
For any reference points X_j (inside or outside K) with X_{n-1} a maximum point of |w_n|, one has the exact identity
log||w_n|| = sum_j [log|X_j-x_j| - g_K(X_j)] + sum_j [H_j(X_j) - H_j(X_{j-1})], H_j = U^{sigma_j} extended to C (H_j <= M_j).
A random path with reference law nu_j costs U^{nu_j}(x_j) - log|y_0-x_j| at node x_j, and a change costs the mean of M_j - H_j under the new law.
Exterior references are equivalent to their harmonic measures on the outer boundary (balayage), so nothing is lost by using them.
*Where it survives:* on the line and on the circle (Moebius), and on the disc with interior nodes (Theorem A), because there the far nodes have cost <= 0 or are hyperbolically sparse.
*Where it fails:* in the plane the second-order term of the cost of a far node z is -Re(m_2/(2z^2)), m_2 = second moment of the references. It is positive for nodes in the
cone |Im z| > |Re z| (in the coordinates of the pair of references). Each such node at distance r costs about A^2/r^2 (A = scale of the references), and the number of such nodes
between two changes is not controlled. Controlling it needs an equidistribution statement at the scale A, inside a time window. That is a *local law* for Leja points.
Attempted variants that do not remove the obstruction: more references with vanishing moments (needs references in all directions, impossible at extreme points of K);
exterior references on the level curve g_K = 1/j (same cost structure); compact subsets of Lipschitz graphs with small slope (the first moment of two references is of size
(slope) x scale and gives far costs without a sign).

## Idea 2: improve Theorem C to M_n <= C log n first
The proof of Theorem C uses block inequalities. I found a second family: for s < m < t,
2 sum_{s<=j<m} M_j + sum_{m<=j<t} M_j <= (m-s+t-m) M_s + (m-s) M_t + C (t-s) log t   (from Markov's inequality at time t for the nodes of the block).
*Where it fails:* both families are compatible with a staircase in which M rises by C log m over windows of lengths m, m/2, m/4, ..., so they only give log^2.
The picture of an extremal staircase (many synchronized "holes" of the potential at a fixed scale) has no counterpart in the numerics. New input is needed.

## Idea 3: opposite direction, a counterexample
A counterexample needs a node x_k with a surplus of nodes near x_k that, integrated over the scales, is much larger than log n (deficit identity:
log|w_n'(x_k)| = (n-1) log c - int_0^R D(r) dr/r, D(r) = #{j != k : |x_j-x_k| < r} - (n-1) mu(D(x_k,r))). For tau = 1 the greedy rule repairs surpluses.
For tau < 1 an adversary can choose among all points with |w_m| >= tau ||w_m||. The stacks of circles from the sheet (large I_tau) are tau-Leja tails only on sets
that depend on the stack, and these sets are not uniformly perfect with uniform constants.
*Numerics* (one process, sets with 4096-20000 points, n <= 2000, tau = 1 and adversaries with tau = 0.5, 0.3, 0.2, 0.1: nearest to the most crowded node,
nearest to an earlier node, maximal next norm): circle, interval, ternary Cantor set, planar Cantor dusts (ratios 1/3 and 1/5), a golden-angle rotated self-similar set,
the Koch curve, an L-shape, a cross. In all runs max_k A_{n,k} stayed between -6.2 and 6.2 (rounded), without growth in n. So no counterexample is in sight, and the truth is probably polynomial.

## Idea 4: averages (this survives and gives a theorem)
sum_k log|w_n'(x_k)| = 2 sum_{i<j<n} log|x_i-x_j| = 2 sum_j log|w_j(x_j)|, and the tau-Leja rule bounds the right side from below. This controls the mean of A_{n,k}
over k by M_n + C, and, by Steinerberger's averaging of M_n, the mean over n <= N and k by C log N. Result: for *every* uniformly perfect K the fundamental polynomials
L_{k,n} are polynomially bounded for most pairs (k,n), and for every n the geometric mean of ||L_{k,n}|| over k is quasi-polynomial.
In the same way, int |U^{sigma_n}| d mu <= 2 M_n gives quasi-polynomial (error O(log^2 n)) asymptotics of the Leja polynomials off K, hence equidistribution with
polylogarithmic error, on every uniformly perfect K.

## Idea 5 (fallback problem N223, positive-density halos near every corner)
Looked at only on the sheet; the known method (fibre inequality in a well chosen direction) needs a direction in which most lines meeting R contain many points of R.
No idea was found that produces such a direction for arbitrary halos of positive density. Not pursued.

## Decision
Main problem N162 (ii). The full statement is blocked at the local law (Idea 1). The averages (Idea 4) give complete theorems for all uniformly perfect K; they go to
`constructor_A.md`. The exact obstruction and the exact list of what remains open go to `NOTE.md`.
