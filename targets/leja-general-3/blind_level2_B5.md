Curated by Paata Ivanisvili

# N162, B5, Statement 1: level 2 (statements of the key lemmas, without proofs)

**Definitions.** diam Gamma <= 1 (scaling). V = end points, corners, crossing points of Gamma; edges = components of Gamma \ V; e(z) = edge of z, d(z) = dist(z,V); faces = components of the complement of Gamma in the sphere (loops, so bounded faces, are allowed). r_0 = r_0(Gamma) is small: the discs B(v,8r_0), v in V, are disjoint,
Gamma n B(v,8r_0) is a union of radii ("rays at v"), every edge is longer than 16r_0. C, c > 0 depend only on Gamma and ell; A ~ B means cA <= B <= CA. *Elementary reduction:* it is enough to bound Delta(y) if y, X_1,...,X_m in Gamma have mutual distances >= delta/2 and there is a set I of indices with m in I, at most |V| indices not in I,
and d(y) >= 8delta_1, d(X_i) >= 8delta_1 for i in I, where delta_1 = c delta. "Later nodes" of X_i are the X_l with l in I, l > i.
*Kernel.* For f on Gamma let Hf be the bounded harmonic extension to all faces and A_0 f(z) the sum of its two normal derivatives at z, directed into the faces. A_0 f(z) = pv int_Gamma (f(w)-f(z))P(z,w)dw, P >= 0 symmetric; P = 0 if z and w have no common face. (If z, w are on rays at v, a = |z-v|, b = |w-v| <= 4r_0, a common sector
of angle pi/kappa contributes ~ (ab)^{kappa-1}/(a^kappa+b^kappa)^2 to P(z,w), and ~ (ab)^{kappa-1}/(a^kappa-b^kappa)^2 if z and w are on the same ray.)
*Weights.* q_z(X) = Re(tau^2/(X-z)^2), tau = unit tangent at z; so q_z(X) = -(d/ds)^2 log|z+s tau-X| at s = 0, and q_z(X) = |X-z|^{-2} on e(z). chi_z(X) = chi(|X-z|/d(z)), chi smooth, chi = 0 on [0,c_*/2], chi = 1 on [c_*,inf). S_z >= 0 is 0 outside e(z); on e(z), if d = d(z) < r_0 and v is the vertex next to z, S_z(X) = d^{-2}F(|X-v|/d)theta(|X-v|/r_0),
F > 0 smooth, F(x) = x^M for x <= 1/2, F(x) = x^{-M} for x >= 2, theta a cut-off (1 on [0,1], 0 on [2,inf)); if d >= r_0, S_z is one fixed function for each edge, smooth and positive on e(z), equal to |X-v|^M near both end points v. M is large, depending on the angles of Gamma.

**L2-1 (exact accounting).** Let Z be any process on Gamma, Z_0 = y, that hits every X_i, i in I, almost surely. E_i = {X_l : l in I, l >= i}, T_i = hitting time of E_i, p_i = P(Z_{T_i} = X_i) (p_i = 0 for i not in I), cost_i = E log|Z_{T_{i+1}}-X_i| - log|y-X_i|. Then Delta(y) <= ell + sum_{i<m} (cost_i + ell p_i), and each term with i not in I is <= log(2/delta).
*Role:* one process serves for all i and all scales; there are no stages.

**L2-2 (the errors on the other segments are cancelled exactly).** If c_* and then c_1 > 0 are small, depending on Gamma, then for every z in Gamma \ V, d = d(z), there are a number a_z in [1/(2c_*^2),5/c_*^2] and an integrable function psi_z on Gamma with
 int psi_z dw = 0,  int_Gamma log|X-w| psi_z(w)dw = chi_z(X)(q_z(X) - c_1 S_z(X)) - a_z d^{-2}(1-chi_z(X))  for ALL X in Gamma,
 |psi_z(w)| <= (C/d)P(z,w) for w != z,  psi_z(w) >= c d^{-3} for |w-z| <= c_* d/4.
*Role:* motion along e(z) changes log|.-X| at the rate -q_z(X), which is the error on the other segments; a small multiple of the signed kernel psi_z, dominated by P, cancels it there exactly (for X not in e(z) the right side is q_z(X)) and leaves a slack on e(z).

**L2-3 (the process).** Let om_z^r = harmonic measure at z of the complement of Gamma \ B(z,r), rho = rho_0 d, d = d(z), and Af(z) = eps d f''(z) + (1/rho) int_1^2 (int f(w) om_z^{u rho}(dw) - f(z))du + eps d int f psi_z dw. If eps and then rho_0 are small, depending on Gamma:
 (J) Af(z) = eps d f''(z) + int (f(w)-f(z))J(z,w)dw with J >= 0, J ~ P~, where P~(z,w) = P(z,w) for |w-z| >= c_* d/4 and P~(z,w) = d^{-2} for |w-z| < c_* d/4;
 (G) A log|.-X|(z) <= - c d s_z(X) for ALL X in Gamma, X != z, where s_z(X) = (1-chi_z(X))|X-z|^{-2} + chi_z(X)S_z(X) >= 0.
Z = process with generator A in {d > delta_1}, Z_0 = y; from a point z with |z-v| <= delta_1, v in V, it is moved at once, with the harmonic measure at z of the complement of Gamma \ B(v,2delta_1), and again if the new point is still that close to V (the density of this measure at w, |w-v| >= 3delta_1, is ~ delta_1 sum P(z',w), z' = the points with |z'-v| = delta_1 on all rays at v). Z hits every point of {d > delta_1}
almost surely; log|Z-X| is a supermartingale up to the entrance into any neighbourhood of X, if d(X) >= 2delta_1; log|Z-v|, v in V, is one as long as |Z-v| > delta_1.
*Role:* this Z is used in L2-1 and below; it replaces "Brownian motion to Gamma, then interpolation".

**L2-4 (first nodes at their scale).** Put xi_i = dist(X_i,E_{i+1}), i in I, i < m. (i) If v in V, E in {d >= 8delta_1} is finite, T its hitting time, e_0 in E, |e_0-v| <= r_0, then (E_z: start at z) E_z( log|Z_T-v| - log|e_0-v| )^+ <= ( log|z-v| - log|e_0-v| )^+ + C for all z in Gamma. (ii) For fixed eta > 0 the sum of (cost_i + ell p_i)^+ over all i with
xi_i > eta d(X_i) is <= C(eta) log(1/delta).
*Role:* one such node may cost up to C log(1/delta), but by (i) the costs telescope at every vertex.

**L2-5 (nodes close to later nodes).** Let xi_i <= eta d(X_i). Use arclength on e(X_i) with X_i = 0 and a nearest later node at -xi_i; g = coordinate of the nearest later node in (0,c_3 d(X_i)), g = c_3 d(X_i) if there is none; I_i = (-xi_i,g), g_i = xi_i+g. Order of the constants: c_3(Gamma), eta_1(Gamma,ell), eta = eta_1 c_3, C'(Gamma,ell).
Put Y_i = 1{|y-X_i| <= C'xi_i}( C + log^+(xi_i/|y-X_i|) ). Then sum_i Y_i <= C log(1/delta), and
 xi_i <= eta_1 g ("creeping"): cost_i + ell p_i <= Y_i;
 xi_i > eta_1 g ("splitting"): cost_i + ell p_i <= Y_i + E int_0^{T_i} 1{Z_s not in I_i} [ C g_i P~(Z_s,X_i) - c d(Z_s) s_{Z_s}(X_i) ] ds.
*Role:* only splitting nodes cost something, and against their cost stands the slack of (G).

**L2-6 (cost of one dyadic region).** Regions: R = {w on the ray e at v : t/2 <= |w-v| <= t}, t = 2^{-k}r_0 >= 8delta_1, k >= 0, with N_y(R) = min( |log_2(|y-v|/t)|, log_2(r_0/t) ); the rest of Gamma is divided into at most C segments R of length <= r_0/16, with t = r_0, N_y(R) = 0. There are lambda, c' > 0 (depending on Gamma, ell) such that for every
splitting node X_i in R with 2^{-n-1} < g_i/t <= 2^{-n}, n >= 0:
 cost_i + ell p_i <= Y_i + C 2^{-n}( e^{-c'n} + e^{-lambda N_y(R)} ).
For each n there are at most C 2^n such nodes in R, and n <= C log(1/delta); so the splitting nodes of R cost together at most C + C log(1/delta) e^{-lambda N_y(R)} (plus their Y_i). There are at most C log(1/delta) regions, and sum_R e^{-lambda N_y(R)} <= C.
*Role:* the factor e^{-lambda N_y(R)} is the reason for log(1/delta) instead of log^2(1/delta).

**Question (a):** L2-1 with the process of L2-3 and the sums in L2-4, L2-5, L2-6. If |y-X_l| >= r_0 for all l, at most C of the Y_i are not 0; at a vertex v with |y-v| >= r_0 the factor in L2-6 is e^{-lambda N_y(R)} = (t/r_0)^{lambda/log 2}.
**Question (b):** The proof does not use stages, and it does not give H < infinity for stars. At a vertex its place is taken by L2-6 (cost per dyadic region, with one process for all scales) together with L2-4 (telescoping) and the first case of L2-5.
