Curated by Paata Ivanisvili

# Hints for the blind reconstruction, pass A2 (open only if needed)

1. For smooth K put A = Hess h + h Id >= 0, C = cof A. Then div C = 0, A grad h = grad(R^2/2), and dw = h det A / R^3 du for the direction w = x(u)/R(u). Integrate div(G1(h,R) C grad h) and div(G2(h,R) grad h) to compute E[F(h,R) det A]; the only term with second derivatives that remains is <A grad h, grad h>, with a sign.
2. Theorem E(a): complete the square, w<Ap,p> >= 2<Ap,q> - <Aq,q>/w, with q = grad L.
3. Theorem F: G = 1/h is a multiple of the great-circle mean of rho^2. Combine three facts: the energy of rho^2 is the sum of m_k^(-2) y_k with m_k = 2P_k(0); E[(log h - log rho)(2 + |grad log rho|^2 - Delta log rho)] >= 0; and the combination (identity for E|grad log rho|^2) + 4 (identity for E log(h/rho)) with L = -2.6 times the degree 6 part of G.
4. The position (no part of degree 2 in rho^2) is reached from Q = ball by a matrix exp(S), |S| < 0.001, with Brouwer's theorem.
