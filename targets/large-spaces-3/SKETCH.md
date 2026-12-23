Curated by Paata Ivanisvili

# Sketch (target large-spaces-3, N142 / N141)

STATUS 22 December 2026: main result ready (constructor_A.md, MAIN_READY.txt): N141 and N142 hold up to a logarithm for every Banach space. The exact questions stay open.
Option (2), N145 with oscillating A(j)/j, was not started.
Files: IDEA_variational.md (idea of the proof), IDEA_sign_composition.md (attempt at a counterexample to N141, killed: iteration stays bounded).

Notation: K in B_2^m symmetric convex; C-large: every a >= 0, |a|_2 <= 1, has v in C K with |v_j| >= a_j for all j.
Affine problem for (K,z,a): u with |z_j + u_j| >= a_j for all j.

## Dead: (Q') affine failure with |z|_2 <= const |a|_2
If K is C-large, take v with |v| >= |z| + a and K-norm <= C(|z|_2+|a|_2). Then u = v solves the affine problem. So a counterexample of the form
v^(n) = t z^(n) + u^(n), |u^(n)|_{K_n} -> 0, sum |z^(n)|_2^2 < oo is impossible.

## (R1) Without the Bessel condition the analogue of N142 is FALSE (simple example)
Blocks B_n of k_n coordinates; X = {(t, t z^(n) + x_n 1)_n : t real, x_n -> 0}, norm max(|t|, sup|x_n|).
z^(n)_l = l e_n k_n^{-1/2}/n, |l| <= k_n/2, a^(n) = e_n k_n^{-1/2} 1, sum e_n^2 < oo, e_n k_n^{1/2} = n.
Finite targets: x_n = 2 for n <= N, 0 later. Infinite target (1/2, a^(1), ...): for 1/2 <= |t| <= n the intervals cover, so |x_n| does not tend to 0.
(The l^2 norms |z^(n)|_2 are not summable: no Bessel condition.)

## (T-A) Positive theorem: "Bang-type" finite largeness passes to infinite systems
Suppose there are beta > 0, k > 0 and for every finite J a finite-dimensional (or reflexive) space W_J with W_J^* 2-uniformly PL-convex (constant k)
and T_J : W_J -> X, |T_J| <= 1, with |T_J^* x_j^*| >= beta for j in J (x_j^* = coefficient functional). Then X is large for the infinite system.
Proof idea: T = sum_n c_n T_{J_n} on the l^2-sum of the W_{J_n}, sum c_n^2 < oo; |T^* x_j^*| >= beta c(j), c(j) -> 0 as slowly as we like; apply Theorem 1 of
large-spaces-2 with weights a_j / c(j)^2. Contains C(T) (W = l_infty^n) and every X for which finite largeness comes from Hilbert or L^infty pieces.
To check: Theorem 1 with |x_j| >= beta_j not constant (same proof).

## Exact reformulation
X is not large at a  <=>  for all signs tau and all summable c_k, n_k -> oo there is b >= 0 finitely supported with sum c_k h_{n_k}(tau b) < <b,a>.
A counterexample needs: solutions exist only with infinitely many "jumps" of size delta although the l^2 norm of the tails tends to 0.

## Open sub-question (AF)
Is there phi with: K C-large => for all z, a there is u, |z+u| >= a, |u|_K <= phi(C)|a|_2 (z arbitrarily large)?
True for ellipsoids, L^p-images, duals of PL-convex spaces (Bang). Example: segment 1/sqrt(k) in R^k has C = sqrt k, affine constant k. So phi(C) >= C^2.

## State after the main result (Theorem 1 = N141/N142 up to a logarithm; see constructor_A.md)
Remaining gap = finite-dimensional question for flat a = m^{-1/2}(1,...,1): can L(K) (or the affine constant) grow with m for fixed d(K) >= c?  Upper bound now: (ln em)^{gamma/2}.
Necessary features of an unbounded example (all checked by hand):
 (a) not "Bang type": no operator from duals of PL-convex spaces (Theorem 5); (b) not "random type": random signs must not solve the targets;
 (c) entropy: solutions for all sets of density alpha need metric entropy >= alpha m log(1/(C^2 alpha)); by Elton-Pajor / Mendelson-Vershynin K then has, for every T in [m], a subset s of T, |s| >= c'|T|,
     with P_s K containing the cube c''|T|^{-1/2} B_infty^s; by minimax: a random free set covering each index with probability >= c'.
     A bounded partition into free sets (Kadison-Singer type statement for convex bodies) would be the natural way to remove the logarithm; the greedy partition needs log m sets.
 (d) fixed spill-over is linear up to a constant (Kalton-Roberts) for coordinates in which the fibre over the free cube is thin.
 (e) lower-tail profile of the best functions: mass{|F_j| < t a_j} >= exp(-(Lambda/t)^theta), i.e. doubly exponential levels.
Dead ends: tensor powers (the outer signs become irrelevant in the composition K1[K2]); topological obstructions (continuity on a graph contradicts the solution of delta targets);
 trees and chains (cost is at most C |a|_2 because leaf functions of density < C^{-2} are available).
