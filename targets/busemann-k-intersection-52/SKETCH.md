Curated by Paata Ivanisvili

# SKETCH: N118, first open case (n,k) = (5,2)

Started 06:58 PT, 22 December 2026. First file version 07:40 PT.

## Main idea (07:25 PT, survives so far)
K star body, |K| = |B|, F_K = ||x||_K^{-n+k}. For a decreasing phi >= 0 put f_K(x) = phi(||x||_K), g = f_K^. Then for every direction theta
  int_0^infty r^{k-1} g(r theta) dr = const(phi) * F_K^(theta),
so |I_kK| only sees ray integrals of g. Let m >= 4 be even, m > n/k, and Phi(t) = ((1+t)^m - 1 - m t)/m >= 0 (only powers t^2, ..., t^m, coefficients > 0).
(1) Young's inequality r^{k-n} g <= Phi(g) + Phi*(r^{k-n}) on each ray, integrated with r^{n-1}dr and optimized over dilations of the ray:
    int_0^infty r^{n-1} Phi(g(r theta)) dr >= c |F_K^(theta)|^{n/k}.  Integrate over theta: int_{R^n} Phi(f_K^) >= c' int_S |F_K^|^{n/k}.
(2) int Phi(f_K^) <= int Phi(f_B^): the quadratic term is invariant (Plancherel), the terms of degree 3,...,m are f*...*f(0) and increase
    under symmetrization (Brascamp-Lieb-Luttinger), because all superlevel sets of f_K are dilates of K.
(3) Equality for K = B if f_B^(xi) = G(|xi|) with Phi'(G(r)) = r^{k-n}, that is G(r) = (1 + r^{-(n-k)})^{1/(m-1)} - 1.
So the conjecture for (n,k) follows if the inverse Fourier transform phi of G(|xi|) in R^n is nonnegative and decreasing.
Equivalent: G(|xi|) is positive definite on R^{n+2}. The Mellin transform of phi is a quotient of Gamma functions.
First numerical test (07:34 PT, with Phi'(t) = t + t^3): phi is decreasing for (5,2), (7,2), (7,3).
Limits: for n -> infinity with n/k fixed the positivity fails (log-convexity of the Mellin transform), so this does not give all n at once.
