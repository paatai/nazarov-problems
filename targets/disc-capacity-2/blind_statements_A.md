Curated by Paata Ivanisvili

# Statements only (target `disc-capacity-2`, problem N147): sublevel sets of potentials in the disc, logarithmic capacity

Prove or refute each claim from this file alone. No proof is given here.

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

## Claims

**Theorem 1 (one inequality with a free parameter).** There is an absolute constant C such that for every c in (0,1), every admissible triple (u, E, delta) and
every R with 0 < R <= min{1/2, (1-c) delta/2}:

  log(1/cap A_{c delta}) <= (c + R/delta) Lambda + log(1/R) + C/(1-c).

**Theorem 2 (the bound with exponent c + eps).** For all c in (0,1), eps > 0 and delta_0 > 0 there is k > 0, depending only on c, eps, delta_0, such that
cap A_{c delta} >= (cap E)^{c+eps} for every admissible triple with delta >= delta_0 and cap E <= k.

**Theorem 3 (all delta).** For every c in (0,1) there is k(c) > 0 such that for every admissible triple

  cap A_{c delta} >= k(c) (cap E)^c min{1, delta/Lambda}.

**Theorem 4 (sharp order).** For every c in (0,1) and B > 0 there is k(c,B) > 0 such that for every admissible triple with (log^+(Lambda/delta))^2 <= B Lambda

  cap A_{c delta} >= k(c,B) (cap E)^c min{1, delta/Lambda}^{1-c}.

In particular, for every delta_0 > 0 this holds for all admissible triples with delta >= delta_0, with a constant that depends only on c and delta_0.

**Theorem 5 (the exponent 1-c is optimal for every fixed delta).** For every c in (0,1) and delta > 0 there are a constant C(c,delta) and admissible triples (u_k, E_k, delta) with
cap E_k -> 0 and cap (A_{c delta} of u_k) <= C(c,delta) (cap E_k)^c (delta/log(1/cap E_k))^{1-c}.
Hence in Theorem 4 (for fixed delta) no exponent smaller than 1-c is possible, and no bound cap A_{c delta} >= k (cap E)^c with k > 0 independent of the triple holds, for any fixed delta.

## Published results that may be used as black boxes
Standard facts on subharmonic functions, Green functions, Riesz measures and equilibrium measures, as in
- T. Ransford, *Potential Theory in the Complex Plane*, London Math. Soc. Student Texts 28, Cambridge Univ. Press, 1995 (maximum principle Thm 2.3.1; Riesz decomposition Thm 3.7.9;
  non-thinness of connected sets Thm 3.8.3; capacity Ch. 5);
- E. B. Saff, V. Totik, *Logarithmic Potentials with External Fields*, Springer, 1997 (Green energy and Green equilibrium measures, Ch. II, Sect. 5).

## What is NOT claimed
- Theorem 4 with a constant k(c) for all admissible triples (all delta > 0, without the condition with B) is not claimed.
- Nothing is claimed about length instead of capacity, about intervals instead of the disc, or about several variables.
- No constant is claimed to be good.

## What to deliver
For each theorem: VALID (with your own complete proof), VALID WITH FIXES, INVALID (counterexample or exact failing step), or NOT RECONSTRUCTED (name the smallest missing step). Numerics are evidence only.
