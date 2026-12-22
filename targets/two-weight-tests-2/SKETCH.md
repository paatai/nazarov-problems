Curated by Paata Ivanisvili

# N017, second pass: local tests on cubes and the A_2 conditions — sketch

Started 09:00 PT, Tuesday 22 December 2026. First version of this file 09:20 PT.

Main problem chosen: "do the local tests on cubes imply the one-tailed A_2 conditions for n >= 2, for every non-degenerate kernel?" (For the vector of Riesz transforms this is Lemma 2.1 of arXiv:2612.32079; for n = 1 it is known.)

Notation: sigma, w measures; k non-degenerate kernel, |k(x,y)| >= c|x-y|^{-n}; T_a = truncation at |x-y| >= a; local tests: ||1_R T_a 1_R||_{L^2(w)} <= t sigma(R)^{1/2} for all cubes R and all a > 0, and the dual tests. M(Q) = (w x sigma){(x,y) in Q x Q, x != y}.

## Idea 1 (sign argument in cones): works only if the kernel keeps its direction in a cone
Riesz vector: fine. Kernel e^{i N theta}/|x-y|^2 in the plane, N large: the direction turns many times in every quadrant, T1_R can vanish at many points. With cubes inside a fixed cube Q only, the A_2 condition is false (w on the left side, sigma on the right side of Q).

## Idea 2 (counterexample by cancellation): dies
Suppose t is fixed and M(Q)/|Q|^2 is huge. Normalize. In the limit T_a1_R(x) = 0 for all cubes R containing x, all a. The truncations separate the spheres |x-y| = const. The mixed difference of 2^n translated cubes is supported near the 2^n vertices, whose distances to x are different for a generic side length. So one small box B is isolated: int_B k(x,y) dsigma(y) = 0, hence sigma = 0 off {x}. Hence there is no counterexample.

## Idea 3 = the proof
(1) One point: for x and a cube Q(x,r): sigma(Q(x,r) \ Q(x,eps r)) <= eps sigma(Q(x,r)) + K r^n sum_j |T_{a_j}1_{R_j}(x)|, finitely many cubes R_j with x in R_j, R_j inside Q(x,r) (compactness, or directly). Only cubes INSIDE Q(x,r): so no growth condition on the measures is needed.
(2) Integrate over a small cube J around x: either w(J) sigma(Q(x,r)) <= C t^2 r^{2n}, or sigma lives almost completely in Q(x,eps r). The second case can happen only for x in one small cube. Iterate: M(Q) <= C t^2 |Q|^2.
(3) Tails: if sigma(2^m Q) <= 2 sigma(Q), then 1_Q is a combination of 3^n large cubes that contain the point x outside Q, up to a function that lives far away. So the test on 1_Q outside Q is controlled uniformly in m. Group the cubes 2^i Q by the growth of sigma.

Status: proof found; to be written.

## Next question
Tests on indicators instead of polynomials for all non-degenerate kernels, n >= 2 (the T1 theorem). To be examined after (1)-(3) are written.
