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

## 07:43 PT: a stronger version, all n and all real 0 < k < n/2 (to be checked line by line)
Take the Gaussian profile f_K = exp(-pi ||x||_K^2), |K| = |B_2^n|, g = f_K^, kappa = (n-k)/2, c = pi^kappa/Gamma(kappa). On a ray a(r) = g(r theta) put
  J[a] = c int_0^1 s^{kappa-1} int_0^infty r^{n-1} a(r) a(sqrt(s) r) dr ds
       + c int_1^infty (x^{kappa-1} - x^{k/2-1})/(x+1) int_0^infty r^{n-1} |a(r)|^{x+1} dr dx.
* First line: positive definite (Mellin multiplier beta/(beta^2+tau^2/4), beta = (n-2k)/4 > 0). Summed over all rays it is the same for K and for the ball (Plancherel).
* Second line: weights >= 0 because kappa >= k/2; summed over the rays it is at most the value of the ball (Beckner's sharp Hausdorff-Young, all q = x+1 >= 2).
* J is convex, and its first variation at G = exp(-pi r^2) is c r^{n-1} int_0^infty x^{kappa-1} e^{-pi x r^2} dx = r^{k-1}. So J[a] >= J[G] + int r^{k-1}(a-G)dr;
  with dilations: J[a] >= J[G] (|int r^{k-1} a| / int r^{k-1} G)^{n/k}. Integrate over the sphere: this is the conjecture, with equality only for ellipsoids.
The first idea (polynomial Phi) is then only a second proof for n-k <= 4.
