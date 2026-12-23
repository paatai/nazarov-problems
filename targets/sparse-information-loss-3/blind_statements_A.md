Curated by Paata Ivanisvili

# N028: which power of the characteristic and of the norm is lost by a finite family of homogeneous singular integrals. Statements

(Level 1: definitions, hypotheses and conclusions only. Prove or refute each statement without reading any other file of this folder.)

## Definitions

* n >= 1, 1 < p < infinity, p' = p/(p-1). Cubes have sides parallel to the axes; l(Q) is the side of Q and <f>_Q the Lebesgue mean. A weight is a locally integrable function w > 0 (a.e.); sigma = w^{1-p'};
  [w]_{A_p} = sup_Q <w>_Q <sigma>_Q^{p-1}; L^p(w) has the norm (int |f|^p w)^{1/p}. M is the maximal function over cubes.
* A family S of cubes of one dyadic lattice D is Lambda-Carleson if sum_{R in S, R subset Q} |R| <= Lambda |Q| for every Q in D. A_S f = sum_{R in S} <f>_R 1_R.
* **Families.** T = (T_1,...,T_m) is a finite family of operators T_j f = p.v. K_j * f, K_j(x) = Omega_j(x/|x|) |x|^{-n}, where Omega_j is a C^infinity complex function on the unit sphere S^{n-1} with mean zero (for n = 1:
  Omega_j(1) = -Omega_j(-1)). Not all Omega_j vanish identically. No other non-degeneracy is assumed. m_j is the Fourier multiplier of T_j (homogeneous of degree 0), and N_p(w) = max_j || T_j : L^p(w) -> L^p(w) ||.
* Z = { u in S^{n-1} : Omega_j(u) = 0 for all j }, and |Z| is its surface measure (counting measure for n = 1).
* C(T) = { r u : r > 0, u in S^{n-1} \ Z }, an open cone.
* **(J)** For every unit vector xi there is j with m_j(xi) != m_j(-xi).
* Exponents:
  p >= 2: lambda_p = 1/(p+2), mu_p = 1/(p+1), theta_p = 1/2;
  p <= 2: lambda_p = 1/(3p-2), mu_p = 1/(2p-1), theta_p = 1/(2(p-1)).

Constants C, c > 0 depend only on n, p, the family T and Lambda, not on w and S.

## May be used without proof

* Janson, Uchiyama: (J) holds if and only if ||f||_1 + sum_j ||T_j f||_1 is an equivalent norm on H^1(R^n).
* The A_p theorem for Calderon-Zygmund operators; the testing theorems for positive dyadic operators and for the maximal function on two weights; the mixed A_p-A_infinity bounds for sparse operators.
* (F1) If (J) holds and Z is empty, then ||A_S||_{L^p(w)} <= C N_p(w)^{3/2} and ||A_S||_{L^p(w)} <= C [w]_{A_p}^{lambda_p} N_p(w) for all w in A_p and all Lambda-Carleson S. For every family T no smaller exponents are possible in these two inequalities.
* (F2) If Z is empty, then ||A_S||_{L^p(w)} <= C N_p(w)^2.
* (F3) If (J) fails, then for every p there are w_i in A_p with [w_i]_{A_p} -> infinity and C_n-Carleson S_i with ||A_{S_i}||_{L^p(w_i)} >= c [w_i]_{A_p}^{theta_p} N_p(w_i) and ||A_{S_i}||_{L^p(w_i)} >= c N_p(w_i)^2.
* The lemmas of `targets/sparse-information-loss-2/constructor_A.md` may be quoted (that target has its own review). F1-F3 are Theorems 1(b),(c) and 2 there.

## Statement 1 (every family)

* (a) For every family T, every w in A_p and every Lambda-Carleson S: ||A_S||_{L^p(w)} <= C [w]_{A_p}^{theta_p} N_p(w).
* (b) If (J) holds, there is an exponent theta' < theta_p (depending on n and p) with ||A_S||_{L^p(w)} <= C [w]_{A_p}^{theta'} N_p(w) for all w in A_p and all Lambda-Carleson S.

## Statement 2 (common zeros, examples)

Let Z be non-empty. For every p there are weights w_i in A_p, bounded and bounded away from 0, with [w_i]_{A_p} -> infinity, and 2-Carleson families S_i such that
||A_{S_i}||_{L^p(w_i)} >= c [w_i]_{A_p}^{mu_p} N_p(w_i) and ||A_{S_i}||_{L^p(w_i)} >= c N_p(w_i)^2.

## Statement 3 (common zeros, upper bound)

If (J) holds and |Z| = 0, then ||A_S||_{L^p(w)} <= C [w]_{A_p}^{mu_p} N_p(w) for all w in A_p and all Lambda-Carleson S.

## Statement 4 (classification and examples)

* (a) Let |Z| = 0 (this is true if all Omega_j are real-analytic). The smallest gamma for which ||A_S||_{L^p(w)} <= C [w]_{A_p}^gamma N_p(w) holds for all w in A_p and all Lambda-Carleson S (for every Lambda, C depending on Lambda) exists. It is
  theta_p if (J) fails, lambda_p if (J) holds and Z is empty, mu_p if (J) holds and Z is not empty.
* (b) For n >= 2 the family Omega_j(u) = u_1^2 u_j, j = 1,...,n, satisfies (J), and Z is not empty and |Z| = 0. For n = 2 the single kernel Omega(cos phi, sin phi) = cos^2(phi) e^{i phi} has the same properties.

## Statement 5 (the power of the norm)

* (a) Let (J) hold and |Z| = 0. Then ||M||_{L^p(w)} <= C N_p(w)^2 and ||A_S||_{L^p(w)} <= C N_p(w)^2 log(e + N_p(w)) for all w in A_p and all Lambda-Carleson S.
* (b) Let n = 2 and let all Omega_j be real-analytic. Then the two inequalities of (a) hold, whether (J) holds or not.
* (c) Let n = 2 and let all Omega_j be real-analytic. The infimum of the beta for which ||A_S||_{L^p(w)} <= C N_p(w)^beta holds for all w in A_p and all Lambda-Carleson S is 3/2 if (J) holds and Z is empty, and 2 otherwise.

## Statement 6 (common zeros of positive measure)

* (a) Let s >= 2 be an integer such that the set of all unit vectors that are not sums of at most s-1 vectors of C(T) has interior points in S^{n-1}. Then for every p there are weights w_i in A_p, bounded and bounded away from 0, with [w_i]_{A_p} -> infinity,
  and 2-Carleson families S_i such that ||A_{S_i}||_{L^p(w_i)} >= c N_p(w_i)^s and ||A_{S_i}||_{L^p(w_i)} >= c [w_i]_{A_p}^{mu_{p,s}} N_p(w_i), where mu_{p,s} = (s-1)/(p(s-1)+1) for p >= 2 and mu_{p,s} = (s-1)/(ps-1) for p <= 2.
* (b) For every n >= 2 there is a family with real kernels that satisfies (J) and the hypothesis of (a) with s = n.
