Curated by Paata Ivanisvili

# N028: one family of singular integrals against sparse operators on one weight. Statements

(Definitions, hypotheses and conclusions only. Prove or refute each statement.)

## Definitions

* n >= 1, 1 < p < infinity, p' = p/(p-1). Cubes have sides parallel to the axes; l(Q) is the side of Q and <f>_Q the Lebesgue mean. A weight is a locally integrable function w > 0 (a.e.);
  sigma = w^{1-p'} is its dual weight; [w]_{A_p} = sup_Q <w>_Q <sigma>_Q^{p-1}; L^p(w) has the norm (int |f|^p w)^{1/p}.
* A family S of cubes of one dyadic lattice D is Lambda-Carleson if sum_{R in S, R subset Q} |R| <= Lambda |Q| for every Q in D. A_S f = sum_{R in S} <f>_R 1_R.
* **Families of singular integrals.** T = (T_1,...,T_M), T_j f = p.v. K_j * f, K_j(x) = Omega_j(x/|x|) |x|^{-n}, where Omega_j is a smooth complex function on the unit sphere S^{n-1} with mean zero
  (for n = 1: Omega_j(1) = -Omega_j(-1)). Let m_j be the Fourier multiplier of T_j; it is smooth outside 0 and homogeneous of degree 0. Not all Omega_j vanish identically. Put
  N_p(w) = max_j || T_j : L^p(w) -> L^p(w) ||.
* **(E)** For every unit vector u there is j with Omega_j(u) != 0.
* **(ND)** There is a unit vector u_0 such that Omega_j(u_0) != 0 for some j and Omega_k(-u_0) != 0 for some k.
* **(J)** For every unit vector xi there is j with m_j(xi) != m_j(-xi). (By theorems of Janson and Uchiyama this holds if and only if ||f||_1 + sum_j ||T_j f||_1 is an equivalent norm on H^1(R^n).)

Constants C, c > 0 depend only on n, p, the family T and Lambda, not on w and S. Let
   lambda_p = 1/(p+2) for p >= 2,   lambda_p = 1/(3p-2) for p <= 2.

## Statement 1 (upper bounds)

For every w in A_p and every Lambda-Carleson family S:

* (a) if (ND) holds, then ||A_S||_{L^p(w)} <= C [w]_{A_p}^{(1/2) max(1, 1/(p-1))} N_p(w);
* (b) if (E) holds, then ||A_S||_{L^p(w)} <= C N_p(w)^2;
* (c) if (E) and (J) hold, then ||A_S||_{L^p(w)} <= C N_p(w)^{3/2} and ||A_S||_{L^p(w)} <= C [w]_{A_p}^{lambda_p} N_p(w).

## Statement 2 (sharpness)

* (a) If (J) fails, then for every p there are weights w_i in A_p with [w_i]_{A_p} -> infinity and C_n-Carleson families S_i such that
  ||A_{S_i}||_{L^p(w_i)} >= c [w_i]_{A_p}^{(1/2) max(1, 1/(p-1))} N_p(w_i) and ||A_{S_i}||_{L^p(w_i)} >= c N_p(w_i)^2.
* (b) For every family T (no hypothesis) and every p there are weights w_i in A_p, bounded and bounded away from 0, with [w_i]_{A_p} -> infinity, and 8/7-Carleson families S_i such that
  ||A_{S_i}||_{L^p(w_i)} >= c [w_i]_{A_p}^{lambda_p} N_p(w_i) and ||A_{S_i}||_{L^p(w_i)} >= c N_p(w_i)^{3/2}.

## Statement 3 (consequences)

* (a) n = 1, H the Hilbert transform, all p: ||A_S||_{L^p(w)} <= C ||H||_{L^p(w)}^{3/2} and ||A_S||_{L^p(w)} <= C [w]_{A_p}^{lambda_p} ||H||_{L^p(w)}; neither exponent can be lowered. (p = 2: lambda_2 = 1/4.)
* (b) n >= 2, one Riesz transform R_1, or any single T = p.v. K * with K real: (J) fails. For n >= 3 it fails for every single T, real or complex. So for R_1 the best power of [w]_{A_p} in (1a) is
  (1/2) max(1, 1/(p-1)), that is 1/2 for p = 2.
* (c) n >= 1, all Riesz transforms together, N_p(w) = max_j ||R_j||_{L^p(w)}: the best powers are lambda_p and 3/2.
* (d) A family with real kernels that satisfies (J) has at least n members.

## Statement 4 (the characteristic against the norm, p = 2)

* (a) If (ND) holds, then [w]_{A_2} <= C N_2(w)^4 for every w in A_2.
* (b) Let n >= 2 and let (ND) hold. If there is a unit vector u with Omega_j(u) = Omega_j(-u) = 0 for all j, then there are weights w_i in A_2 with N_2(w_i) -> infinity and
  [w_i]_{A_2} >= c N_2(w_i)^4 / (log N_2(w_i))^2. In particular [w]_{A_2} <= C ||R_1||_{L^2(w)}^2 is false for one Riesz transform R_1 in dimension n >= 2.
* (c) Under the hypotheses of (b) there are cubes R_i such that the single averaging operator f -> <f>_{R_i} 1_{R_i} has norm >= c N_2(w_i)^2 / log N_2(w_i) on L^2(w_i). So the first inequality of (1c) is false without (E).
  There are families with (J) and (ND) and without (E), for instance n = 2, Omega_1(x) = x_1^3, Omega_2(x) = x_1^2 x_2 on the unit circle.

## Statement 5 (one Riesz transform)

Let n >= 2, 1 < p < infinity, N = ||R_1||_{L^p(w)}. For every w in A_p and every Lambda-Carleson family S:  ||A_S||_{L^p(w)} <= C N^2 log(e + N).  (By (2a) the power 2 cannot be lowered.)
