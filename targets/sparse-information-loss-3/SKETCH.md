Curated by Paata Ivanisvili

# N028, third pass: which power of [w] is lost by one operator or a finite family — sketch

Started 05:48 PT, Tuesday 22 December 2026. First version of this file about 06:10 PT.

## 0. The question as posed in the task is already answered in the previous target

The task calls operators without the Janson-Uchiyama condition (J), "for example ONE Riesz transform", open. This is not so: `targets/sparse-information-loss-2/constructor_A.md`
(md5 12e5317187600cdd4a09f6a8d7edd6a6) proves for R_1, n >= 2, all p:
* the loss is exactly [w]_{A_p}^{theta_p}, theta_p = (1/2) max(1, 1/(p-1)) (Theorem 1(a), Theorem 2(a), Corollary 3(b)); [w]^{1/2} for p = 2;
* the power of the norm is 2, up to one logarithm in the upper bound (Theorem 5, Theorem 2(a)).
The idea in the task (weights of one variable) is the proof of Theorem 2(a) there. So this pass goes to the second item of the task: a full classification for homogeneous multipliers of degree 0.

What target 2 leaves open:
(O1) families that are degenerate, i.e. not (ND) (one-sided kernels);
(O2) (J) holds but the Omega_j have a common zero: for p = 2 the exponent of [w] was only located in [1/4, 3/8];
(O3) the power of the norm if there is a common zero.

Notation: N = max ||T_j||_{L^p(w)}, K = [w]_{A_p}, Z = set of common zeros of the Omega_j on the sphere, m_w, m_sigma = packing constants, B = ||A_S||/N.

## Idea 1 (O1): drop (ND) — looks fine
One direction u_0 with Omega_j(u_0) != 0 is enough: T_j sends the indicator of a part of the cube R - A l(R) u_0 to something >= c on R. If the cubes are "good" (random lattices), the shifted
cube stays inside Q. So m_w, m_sigma <= C N^2 for the good family, for every family that is not zero, and ||A_S|| <= C K^{theta_p} N always. Sharp exactly when (J) fails.

## Idea 2 (O2, lower bound, direction opposite to "zeros do not matter"): core and peaks
sigma = unit mass near 0 (core), sigma = |x|^{-n}/N outside, N dyadic scales; w has peaks at the points 2^{-i}u, u a common zero. T_j does not see the core from the peaks. Heuristics for p = 2:
local interaction allows peaks with w-mass N^2 times the background; K = N^3, ||A_S|| = N^2, so B = N = K^{1/3}. For all p: mu_p = 1/(p+1) (p >= 2), 1/(2p-1) (p <= 2).

## Idea 3 (O2, upper bound): rigidity
If w-heavy and sigma-heavy parts of a cube see each other only in directions of Z, then sigma near the cube is almost a measure on a null cone (if |Z| = 0). By (J) and Uchiyama's theorem a singular
nu >= 0 cannot have all T_j nu bounded off its support. Compactness gives a set F(R) with |T_j sigma| >= c <sigma>_R, w(R) <= C N^p w(F(R)), F(R) disjoint. So the type 2 cubes cost N^{2p}; interpolation with K N
gives exactly K^{mu_p}, without logarithm.

## Idea 4: common zeros of positive measure
Number of steps s in directions of {Omega != 0} that is needed to go from one point to another. Heuristics: K can be N^{2s-1}, ||A_S|| = N^s (p = 2), loss K^{(s-1)/(2s-1)}. For n >= 3 s = 3 is possible: 2/5 > 3/8 > 1/3.
So for C^infinity kernels there are more than three values; for real-analytic kernels exactly three.
