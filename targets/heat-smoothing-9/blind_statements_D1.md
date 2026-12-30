Curated by Paata Ivanisvili

# Statements for a blind check (Task D1)

Notation: H real Hilbert space, p >= 2, q = p/2, kappa = 1-2/p, G_p(a,b) = |a|^p/2+|b|^p/2-|(a+b)/2|^p for a, b in H.

S3. Let (Omega,pi) be a finite probability space and K(x,y) = K(y,x) >= 0 weights with sum_{x,y}K(x,y)(h(x)-h(y))^2/4 >= Var_pi(h) for all real h.
    Then E|f|^p <= sum_{x,y}K(x,y)G_p(f(x),f(y)) for all f: Omega -> H with E f = 0.

S4. For f: {-1,1}^n -> H (uniform measure) with E f = 0 and p >= 2:  sum_{j=1}^n ||E_jf||_p^p <= (n-1)||f||_p^p, where E_jf is the average over the j-th coordinate.
    Equality holds for f(x) = x_1.

S5. For the same f: E|f(eps x)|^p <= rho E|f(x)|^p, where f is extended as a multilinear polynomial, x uniform on {-1,1}^n and eps_j in {0,1} independent, P(eps_j = 1) = rho.
