Curated by Paata Ivanisvili

# N017, second pass: local tests on cubes and the A_2 conditions — sketch

Started 09:00 PT, Tuesday 22 December 2026. First version of this file 09:20 PT, second version 10:15 PT.

Main problem chosen: "do the local tests on cubes imply the one-tailed A_2 conditions for n >= 2, for every non-degenerate kernel?" (For the vector of Riesz transforms this is Lemma 2.1 of arXiv:2612.32079; for n = 1 it is known.)

Notation: sigma, w measures; k non-degenerate kernel, |k(x,y)| >= c|x-y|^{-n}; T_a = truncation at |x-y| >= a; local tests: ||1_R T_a 1_R||_{L^2(w)} <= t sigma(R)^{1/2} for all cubes R and all a > 0, and the dual tests. M(Q) = (w x sigma){(x,y) in Q x Q, x != y}.

## Idea 1 (sign argument in cones): works only if the kernel keeps its direction in a cone
Riesz vector: fine. Kernel e^{i N theta}/|x-y|^2 in the plane, N large: the direction turns many times in every quadrant, T1_R can vanish at many points. With cubes inside a fixed cube Q only, the A_2 condition may fail (w near the left side, sigma near the right side of Q; not worked out).

## Idea 2 (counterexample by cancellation): dies
Suppose t is fixed and M(Q)/|Q|^2 is huge. Normalize. In the limit T_a1_R(x) = 0 for all cubes R containing x, all a. The truncations separate the spheres |x-y| = const. The mixed difference of 2^n translated cubes is supported near the 2^n vertices, whose distances to x are different for a generic side length. So one small box B is isolated: int_B k(x,y) dsigma(y) = 0, hence sigma = 0 off {x}. Hence there is no counterexample.

## Idea 3 = the proof
(1) One point: for x and a cube Q(x,r): sigma(Q(x,r) \ Q(x,eps r)) <= eps sigma(Q(x,r)) + K r^n sum_j |T_{a_j}1_{R_j}(x)|, finitely many cubes R_j with x in R_j, R_j inside Q(x,r) (compactness, or directly). Only cubes INSIDE Q(x,r): so no growth condition on the measures is needed.
(2) Integrate over a small cube J around x: either w(J) sigma(Q(x,r)) <= C t^2 r^{2n}, or sigma lives almost completely in Q(x,eps r). The second case can happen only for x in one small cube. Iterate: M(Q) <= C t^2 |Q|^2.
(3) Tails: if sigma(2^m Q) <= 2 sigma(Q), then 1_Q is a combination of 3^n large cubes that contain the point x outside Q, up to a function that lives far away. So the test on 1_Q outside Q is controlled uniformly in m. Group the cubes 2^i Q by the growth of sigma.

Status: written and proved (constructor_A.md, Theorem 1), for all 1 < p < infinity and all homogeneities s > 0. Necessity of "no zero direction" for homogeneous kernels: Theorem 2 (unit masses at distance 2^{-j} in a zero direction).

## Idea 4 (doubling measures): proof found
In the limit of the one-point argument nu charges every cube (doubling), so k(0,.) = 0 on open sets is impossible as soon as the kernel is elliptic in ONE direction. So for doubling measures and Stein elliptic kernels (one Riesz transform!) each local test alone gives A_p. With Theorem 3.1 of arXiv:2612.32079 (conditional): for doubling measures and smooth Stein elliptic kernels the two local tests alone characterize boundedness; A_2 was a hypothesis before.

## Next question (not solved here)
Tests on indicators instead of polynomials for all non-degenerate kernels, n >= 2, arbitrary measures. Obstruction: in arXiv:2612.32079, Section 7, a positive kernel near graphs is controlled by the normal component of the Riesz kernel; for general kernels no replacement is known.
