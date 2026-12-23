Curated by Paata Ivanisvili

# Statements only (target `disc-capacity-2`, problem N147): sublevel sets of potentials in the disc, logarithmic capacity

Version 2 (21 December 2026, 22:10 PT). It replaces version 1 (21:57 PT); the claims are stronger. Prove or refute each claim from this file alone. No proof is given here.

## Setting
- D = {|z| < 1} is the open unit disc, T its boundary.
- For a finite positive Borel measure mu on C with compact support, U_mu(z) = int log|z - w| dmu(w).
- cap is logarithmic capacity: for compact K, cap K = exp(-V(K)), V(K) = inf of int int log(1/|z-w|) dl(z) dl(w) over probability
  measures l on K. For a Borel set B, cap B = sup of cap K over compact K in B (inner capacity). A closed disc of radius r has capacity r.
- An **admissible triple** (u, E, delta) consists of
  - u = U_mu - M with mu >= 0 a Borel measure with compact support in C (mu may charge D, T and the exterior), mu(C) <= 1, M real, and u <= 0 on D;
  - a number delta > 0;
  - a Borel set E in D with cap E > 0 and u <= -delta on E.
- For t > 0 let A_t = {z in D : u(z) <= -t}. Always 0 < c < 1.
- Lambda := log(1/cap E). Since E is in D, Lambda >= 0. If Lambda = 0, the quantity min{1, delta/Lambda} means 1.
- For 0 < delta <= Lambda let R_* = R_*(delta, Lambda) be the unique solution R in (e^{-Lambda}, 1] of R (Lambda - log(1/R)) = delta. (The left side increases on [e^{-Lambda}, 1] from 0 to Lambda.) Note R_* >= delta/Lambda.

## Claims

**Theorem 1 (one inequality with a free parameter).** There is an absolute constant C_0 such that for every c in (0,1), every admissible triple (u, E, delta) and every R with 0 < R <= min{1/2, (1-c) delta}:

  log(1/cap A_{c delta}) <= c Lambda + (1-c) log(1/R) + (R/delta)(Lambda - log(1/R)) + C_0.

**Theorem 2 (the bound for all delta).** There is an absolute constant k > 0 such that for every c in (0,1) and every admissible triple

  cap A_{c delta} >= k (cap E)^c min{1, delta/log(1/cap E)}^{1-c}.

Consequently, for all c in (0,1), eps > 0, delta_0 > 0 there is k' > 0, depending only on eps and delta_0, such that cap A_{c delta} >= (cap E)^{c+eps} for every admissible triple with delta >= delta_0 and cap E <= k'.

**Theorem 3 (sharp two-parameter form).** (a) There is an absolute constant k > 0 such that for every c in (0,1) and every admissible triple with delta <= Lambda: cap A_{c delta} >= k (cap E)^c R_*(delta, Lambda)^{1-c}.
(b) There is an absolute constant C such that for every c in (0,1) and all 0 < delta <= Lambda there is an admissible triple (u, E, delta) with log(1/cap E) = Lambda and cap A_{c delta} <= (C/c) (cap E)^c R_*(delta, Lambda)^{1-c}.

So for fixed c the infimum of cap A_{c delta} over all admissible triples with given delta and given cap E = e^{-Lambda}, delta <= Lambda, is known up to a factor that depends only on c. In particular, for every fixed delta the exponent 1-c in Theorem 2 cannot be
decreased, and for no fixed delta is there a bound cap A_{c delta} >= k (cap E)^c with k > 0 independent of the triple.

## Published results that may be used as black boxes
Standard facts on subharmonic functions, Green functions, Riesz measures and equilibrium measures, as in
- T. Ransford, *Potential Theory in the Complex Plane*, London Math. Soc. Student Texts 28, Cambridge Univ. Press, 1995 (maximum principle; removable singularities; Riesz decomposition; Frostman's theorem; non-thinness of connected sets, Thm 3.8.3;
  capacity, Ch. 5);
- E. B. Saff, V. Totik, *Logarithmic Potentials with External Fields*, Springer, 1997.

## What is NOT claimed
- Nothing is claimed about length instead of capacity, about intervals instead of the disc, or about several variables.
- The case delta > Lambda is covered by Theorem 2 only (there the bound is k (cap E)^c).
- No constant is claimed to be good.

## What to deliver
For each theorem: VALID (with your own complete proof), VALID WITH FIXES, INVALID (counterexample or exact failing step), or NOT RECONSTRUCTED (name the smallest missing step). Numerics are evidence only.
