Curated by Paata Ivanisvili

# Blind statements, constructor B, N162 (folder leja-general-3): setting and claims only

**Setting.** K is a compact subset of the plane with positive capacity, g_K is the Green function with pole at infinity of the unbounded component of the complement of K, extended by 0. For points x_0, x_1, ... of K let
w_m(z) = (z-x_0)...(z-x_{m-1}), w_0 = 1. For 0 < tau <= 1 the sequence is a tau-Leja sequence of K if |w_m(x_m)| >= tau max_K |w_m| for all m >= 1. Lambda_n is the Lebesgue constant (norm of the interpolation operator on C(K))
of the nodes x_0,...,x_{n-1}.

Gamma is a finite union of pairwise disjoint sets, each a simple closed polygon or a simple polygonal arc, such that every point of Gamma lies on the boundary of the unbounded component of the complement of Gamma.
The angles at the corners are arbitrary in (0,2pi) (re-entrant corners are allowed, cusps are not).

**Claim 1 (main).** Let g_K be Hoelder continuous (for instance K uniformly perfect), 0 < tau <= 1, and let (x_j) be a tau-Leja sequence of K with all x_j in Gamma. Then there is a constant C = C(K,Gamma,tau) such that for all n >= 2, 0 <= k < n
    Lambda_n <= C n^C,     |w_n'(x_k)| >= n^{-C} max_K |w_n| .

**Claim 2 (the tool).** Let V be the set of the vertices of Gamma (corners and end points), d(z) = dist(z,V), and p larger than 2 and than pi/alpha for all angles alpha of the sectors of the complement of Gamma at the vertices. There are constants
eps, c, C > 0 and for every z in Gamma \ V a nonnegative kernel J(z,w), w in Gamma, of total mass <= C/d(z), such that the operator
    A f(z) = eps d(z) f''(z) + int_Gamma (f(w)-f(z)) J(z,w) dw      (f'' = second derivative along the side of z, dw = arclength)
satisfies, for f_X(z) = log|z-X|,
    A f_X(z) <= - c d(z) min( |X-z|^{-2}, d(z)^{p-2} |X-z|^{-p} )     for ALL X in Gamma, X != z, and all z in Gamma \ V.

**Claim 3 (general K, elementary).** Let K be uniformly perfect and (x_j) a tau-Leja sequence of K. Then max_K |w_n| <= exp(C log^2 n) cap(K)^n for n >= 2 (the bound was known in the project; a short proof by an exact energy identity is given).

Not claimed: branch points (letter T), quasicircles, general uniformly perfect sets.
