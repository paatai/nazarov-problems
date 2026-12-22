Curated by Paata Ivanisvili

# Hints for a blind reconstructor (target `heat-smoothing-p4`). Open only if you are stuck; say in your report which hints you used.

**Theorem 1.**
1. First prove decay with some constant in one variable, uniformly in D: the black box gives a lower bound for Lg on tails of level d, and analyticity of the semigroup gives an upper bound for L S_t.
2. A bound ||S_t g||_p <= K/(dt) ||g||_p on a space that S_t maps into itself can be iterated.
3. The constant in front is removed by tensor powers; this raises the dimension, so (1D_p) is used for all m.
4. A general tail in L^p is approximated by polynomials without low-degree terms.

**Theorem 2.**
1. M_{2/p} is Hoelder continuous of order 2/p; so an L^2 closeness of g and H gives an L^p closeness of M_{2/p}(g) and M_{2/p}(H).
2. (HS_p) => (N_p): compare u = M_{2/p}(g) with T_rho u for rho close to 1 (rho = e^{-t}, t of order 1/k), where the low degree of g makes u - T_rho u small, and with T_rho f, where (HS_p) makes T_rho f small if D is much larger than k.
3. (N_p) => (HS_p): apply (N_p) to the part of low degree of H = M_{p/2}(f).
4. The case k = 0 needs D >= 1.

**Proposition 3.** Write f in the products He_a(x) He_b(y). The conditional expectation of He_a(X) He_b(Y) given X cos(theta) + Y sin(theta) = t is cos^a(theta) sin^b(theta) He_{a+b}(t). For E f^4 and E f^3 Lf use polar coordinates and r^2/2 = s, an exponential random variable.

**Proposition 4.** (a) Factor (a^3 - b^3)(a - b). (b) Integration by parts and the chain rule.
