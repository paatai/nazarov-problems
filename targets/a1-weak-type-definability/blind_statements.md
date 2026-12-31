Curated by Paata Ivanisvili

# N027, target a1-weak-type-definability: statements only (for blind reconstruction). 30 December 2026

d = 1, multipliers +-1 (equivalently |eps_J| <= 1). C(Q), U(a,b,s), Q > 1, as on the sheet of N027. kappa = 1-1/Q; delta in (0,1/4) the root of delta = kappa log2(1/delta); Lam = delta/kappa = log2(1/delta); T = (6(C(Q)-2Q)/(Q kappa^2))^{1/2}. A(u) = u(1-u).

**Main Theorem (computer-assisted in one point: two numbers).** For every eps > 0 the function Q -> C(Q) on (1,1+eps) is not definable in any o-minimal expansion of the real field.

**Outer function.** "Biconcave" = concave in u and in v. For biconcave g >= 0 on [0,1]^2, q >= 0 let g_q be the least biconcave function >= g with g_q(u,0) >= q(1-u), g_q(0,v) >= q(1-v). h = the least biconcave function >= 0 on [0,1]^2 with h(z) >= h(z+)/2+h_q(z-)/2 whenever z = (z+ +z-)/2 on a horizontal or vertical line, q = (product of the coordinates of z+). S_out(u,v) = h(u,v)/v-A(u)log2(1/v).
**Facts.** S_out(u,v/2) >= S_out(u,v); -A(u) <= S_out(u,v) <= u log2(1/u). With y(u,v) = U(2Q(1-u),2Q(1-v),Q)/Q: for small kappa, on [0,1]^2
 uv+kappa h <= y <= uv+kappa(1+kappa^{1/2})h+delta^2[(1-v)g1(u)+(1-u)g1(v)]+(log Lam)^2 kappa delta(1-u)(1-v), g1(u) = (u-u^4)/12.

**Limit problem (LP)** with a phase theta and an outer datum pi_t(x) (1-periodic in x). H_t(eta) = eta[-A(t)log2 eta+pi_t(theta-log2 eta)]. Unknown K_rho(t), rho >= 0, 0 < t <= 1; c_rho = rho(1-t)+tK_rho; J(t,eta) = J(t,2 eta)/2+c_{rho}(t)/2, rho = t(2 eta-t^2/2), eta >= t^2/4, J ~ H_t at infinity;
 -dK_rho/dt = sup_{eta >= t^2/4}(J(t,eta)-c_rho(t))/eta, K_rho(1) = 0; P[pi](theta) = 6 lim_{t->0}K_0(t).

**Theorem L (lower bound).** If pi_t(x) = lim_n S_out(t,2^{-n-x}), then liminf (T-P[pi](Lam mod 1)-Lam) >= 0 as kappa -> 0 (along every sequence with convergent phase).
**Theorem U (upper bound).** If pi is Lipschitz in x and locally Lipschitz in t (constant C/t), |pi_t| <= C A(t)(1+log2(1/t)), H_t concave, and S_out(t,2^{-x}) <= pi_t(x) for x >= x0, then T <= Lam+P[pi](Lam mod 1)+o(1).
**Theorem 14 (sharp form, not needed for the Main Theorem).** T(kappa) = Lam+P(Lam mod 1)+o(1) with pi = lim S_out; P is 1-periodic and Lipschitz.
**Two numbers.** P[lim S_out](log2(5/4)) >= 1.26918; P[pi](log2(7/4)) <= 1.26915 for an admissible pi >= S_out. (Numerical values: 1.26922 and 1.26891.)
**Tools for the second number.** (a) *Comparison:* if Z >= 0 is biconcave and for every jump there is a biconcave Z' >= Z with Z'(u,0) >= q(1-u), Z'(0,v) >= q(1-v) and Z(z) >= Z(z+)/2+Z'(z-)/2, then h <= Z. (b) *Explicit supersolution:* E1(u,v) = uv[(1-u)log2(1/v)+log2(1/u)] satisfies (a); also E1-c uv satisfies all jump inequalities for every c. (c) *Finite check:* a bilinear function on a dyadic lattice that is exactly invariant under v -> v/2 for small v/u is a supersolution on all scales if finitely many node inequalities hold; between two neighbouring nodes u_a, u_b the condition is (g_a^{1/2}+g_b^{1/2})^2 >= X/2 with the node slacks g and the mixed difference X of the level functions. (d) *Exact growth:* with F bilinear and gamma = A+e the source at the nodes, F-e(u)L_V(v), L_V(v) = V-v on [V/2,V], L_V(v) = L_V(2v)/2+v below, has the growth exactly A(u) per octave.
**From two phases to non-definability.** If liminf (T-Lam) along Lam = theta_1 mod 1 is larger than limsup (T-Lam) along Lam = theta_2 mod 1, then C is not definable near Q = 1 in any o-minimal expansion of the real field.
