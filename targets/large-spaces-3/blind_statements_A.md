Curated by Paata Ivanisvili

# Statements only (target `large-spaces-3`, problems N141 and N142): largeness up to a logarithm for every Banach space

Prove or refute each claim from this file alone. No proof is given here.

## Setting
- E is R or C. J is a finite or countable index set. X is a Banach space over E with bounded linear functionals x_j* (j in J) that satisfy the **Bessel inequality**
  sum_j |x_j*(f)|^2 <= ||f||_X^2 for all f in X. We write f_j = x_j*(f).
  (Standard example: X a linear subspace of L^2(m), ||f||_2 <= ||f||_X, and f_j = (f,psi_j) for a Bessel system (psi_j) in L^2(m), e.g. an orthonormal system.)
- X satisfies **(D)** with constant c in (0,1] if for every finitely supported (b_j), b_j >= 0, sum b_j^2 = 1, there is f in X with ||f||_X <= 1 and sum_j b_j |f_j| >= c.
- X is **large** if for every (a_j), a_j >= 0, sum a_j^2 <= 1, there is F in X with |F_j| >= a_j for all j. X is **finitely C-large** if for every finite set S of indices and all
  a_j >= 0 (j in S) with sum_S a_j^2 <= 1 there is F in X with ||F||_X <= C and |F_j| >= a_j for all j in S.
  Known and easy: finitely C-large implies (D) with c = 1/C.
- For a compact convex set K = -K in the Euclidean unit ball B_2^m of R^m put
  d(K) = inf_b max_{v in K} sum_j b_j |v_j|,  L(K) = sup_a inf{ lambda > 0 : there is v in lambda K with |v_j| >= a_j for all j },
  a and b running over the vectors with nonnegative entries and Euclidean norm 1.
- A complex Banach space Y is **2-uniformly PL-convex with constant k > 0** if (1/2pi) int_0^{2pi} ||z + e^{it} h||^2 dt >= ||z||^2 + k ||h||^2 for all z, h in Y.
- Y has **cotype 2 with constant q** if (sum ||y_i||^2)^{1/2} <= q (E || sum eps_i y_i ||^2)^{1/2} for all finite families (y_i) in Y, eps_i independent random signs.

## Claims

**Theorem 1 (main).** For every c in (0,1] there are constants gamma = gamma(c) and C = C(c) with the following property. Let X be any Banach space with functionals x_j* as above that satisfies
(D) with constant c. Let a_j in (0,1] with sum_j a_j^2 (ln(e/a_j))^gamma <= 1. Then there is F in X with ||F||_X <= C and |F_j| >= a_j for all j in J.
More generally: for every family of numbers z_j in E (no condition on the z_j) there is F in X with ||F||_X <= C and |z_j + F_j| >= a_j for all j in J.
One may take gamma = 2 ln(2 + 16/c^2)/ln(3/2).

**Corollary 2 (finite subsystems, N142).** If X is finitely C_0-large, then the conclusion of Theorem 1 holds with c = 1/C_0 (C_0 >= 1). In particular |F_j| >= a_j for all j is solvable in X for every
family (a_j) in (0,1] with sum a_j^2 (ln(e/a_j))^gamma < oo; and, if J = N, for every (a_j) in [0,1] with sum_j a_j^2 (ln(ej))^gamma < oo (for example a_j = j^{-s}, s > 1/2). The same holds if only (D) is assumed.

**Corollary 3 (finite dimension).** For every c in (0,1] there is C'(c) such that L(K) <= C'(c) (ln(em))^{gamma(c)/2} for all m and all compact convex K = -K in B_2^m with d(K) >= c.

**Corollary 4 (spaces of cotype 2).** Let Y be a Banach space of cotype 2 with constant q, y_j in Y (j in J) with ||y_j|| >= 1 and ||sum_j lambda_j y_j|| <= M (sum |lambda_j|^2)^{1/2} for all
finitely supported (lambda_j), M >= 1. Then for all a_j in (0,1] with sum_j a_j^2 (ln(e/a_j))^{gamma'} <= 1 there is y* in Y* with ||y*|| <= C'' and |y*(y_j)| >= a_j for all j,
where gamma' and C'' depend only on q and M.

**Theorem 5 (finite largeness of Bang type passes to infinite systems).** Let E = C, J = N, and let X, x_j* be as in the Setting. Suppose that there are k > 0 and beta > 0 and for every N a reflexive Banach space Y_N that is
2-uniformly PL-convex with constant k and a linear operator T_N : Y_N* -> X with ||T_N|| <= 1 and ||T_N* x_j*|| >= beta for j = 1,...,N. Then X is large: for all a_j >= 0 with sum a_j^2 <= 1 there is F in X with
|F_j| >= a_j for all j and ||F||_X <= 5/(k beta^2).

**Proposition 6 (the Bessel inequality is essential in N142).** There are a real Banach space X (isometric to R + c_0 with the maximum norm), a sequence of bounded functionals x_j* on X, without the Bessel inequality, and positive a_j with sum a_j^2 <= 1
such that (i) for every finite set S of indices and all a'_j >= 0, sum_S a'_j^2 <= 1, there is F in X, ||F||_X <= 2, with |x_j*(F)| >= a'_j for j in S; (ii) no F in X satisfies |x_j*(F)| >= a_j for all j.

## Published results that may be used as black boxes
Banach-Alaoglu; the elementary duality of l^2-sums of Banach spaces; Khinchine-Kahane is not needed.

## What is NOT claimed
- Not claimed: that (D) or finite largeness implies "large" for every X (the questions N141, N142 themselves). Theorem 1 leaves open the square-summable (a_j) with sum a_j^2 (ln(e/a_j))^gamma = oo.
- No constant and no exponent is claimed to be good.

## What to deliver
For each claim: VALID (with your own complete proof), VALID WITH FIXES, INVALID (counterexample or exact failing step), or NOT RECONSTRUCTED (name the smallest missing step). Numerics are evidence only.
