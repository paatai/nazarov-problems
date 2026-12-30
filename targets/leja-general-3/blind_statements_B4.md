Curated by Paata Ivanisvili

# Blind statements, constructor B, fourth report, N162 (folder leja-general-3): setting and claims only

**Setting.** K is a compact subset of the plane, Omega the unbounded component of its complement, Gamma = boundary of Omega, g_K the Green function of Omega with pole at infinity. For points x_0, x_1, ... let w_m(z) = (z-x_0)...(z-x_{m-1}), w_0 = 1. For 0 < tau <= 1 the sequence is a tau-Leja sequence of K if
|w_m(x_m)| >= tau max_K |w_m| for all m >= 1. Lambda_n is the Lebesgue constant of x_0,...,x_{n-1} on K. All nodes are assumed to lie on Gamma.

**Definition.** Gamma has the property (S_e), 0 < e <= 1, if there is a strong Markov process Z on Gamma with right-continuous paths that hits every point of Gamma in finite time almost surely, for every starting point, and such that E_z|Z_S-X|^e <= |z-X|^e for all z != X in Gamma and all stopping times S <= T_X,
where T_X is the hitting time of X.

**Claim 1 (criterion).** If g_K is Hoelder continuous and Gamma has the property (S_e) for some e > 0, then there is C such that for every tau-Leja sequence with nodes on Gamma, all n >= 2 and 0 <= k < n:   Lambda_n <= C n^C,   |w_n'(x_k)| >= n^{-C} max_K |w_n| .

**Claim 2.** If Gamma is a finite disjoint union of Jordan curves of the class C^{1,a}, 0 < a < 1, then Gamma has the property (S_e) for some e > 0. Hence the conclusion of Claim 1 holds.

Not claimed: corners (numerical evidence only), quasicircles, general uniformly perfect sets, any explicit size of the exponent in Claim 2.
