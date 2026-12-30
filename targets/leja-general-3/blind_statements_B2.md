Curated by Paata Ivanisvili

# Blind statements, constructor B, second report, N162 (folder leja-general-3): setting and claims only

**Setting.** K is a compact subset of the plane with positive capacity, g_K is the Green function with pole at infinity of the unbounded component Omega_K of the complement of K, extended by 0. The outer boundary F of K is the boundary of Omega_K.
For points x_0, x_1, ... of K let w_m(z) = (z-x_0)...(z-x_{m-1}), w_0 = 1. For 0 < tau <= 1 the sequence is a tau-Leja sequence of K if |w_m(x_m)| >= tau max_K |w_m| for all m >= 1. Lambda_n is the Lebesgue constant of the nodes
x_0,...,x_{n-1} (norm of the interpolation operator on C(K)).

**Claim 1 (main).** Let g_K be Hoelder continuous (for instance K uniformly perfect) and let F be contained in a finite union of line segments. Let 0 < tau <= 1 and let (x_j) be a tau-Leja sequence of K with all x_j in F. Then there is a constant
C = C(K,tau) such that for all n >= 2 and 0 <= k < n
    Lambda_n <= C n^C,     |w_n'(x_k)| >= n^{-C} max_K |w_n| .
(Examples: polygons with re-entrant corners, the letter T, crosses, all polygonal graphs, uniformly perfect subsets of such sets.)

**Claim 2 (the tool).** Let Gamma be a finite union of closed segments of positive length such that every point of Gamma lies on the boundary of the unbounded component of the complement of Gamma. Let V be the finite set of its vertices (end points,
corners, branch points), d(z) = dist(z,V). There are eps, c, C > 0 and for every z in Gamma \ V a nonnegative kernel J(z,w), w in Gamma, of total mass <= C/d(z), such that the operator
    A f(z) = eps d(z) f''(z) + int_Gamma (f(w)-f(z)) J(z,w) dw      (f'' = second derivative along the edge of z, dw = arclength)
satisfies, with f_X(z) = log|z-X|:  A f_X(z) <= 0 for all X in Gamma, X != z, and A f_X(z) <= - c d(z)/|X-z|^2 if X is on the edge of z and |X-z| <= c d(z).

Not claimed: curved sides, quasicircles, general uniformly perfect sets.
