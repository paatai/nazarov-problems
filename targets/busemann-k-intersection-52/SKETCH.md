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

## Outcome (written after the freeze of part 1)
* The version of 07:43 PT is correct; it was checked line by line and is the proof in `constructor_A.md`. The optimization over dilations can be shortened: choose the dilation for which the linear functional has the value of the Gaussian, then use the tangent inequality once.
* First idea (polynomial Phi). Rigorous for all real 0 < k < n/2 with n-k <= 4, in particular (5,2) and (7,3): there G(r) = (1+r^{-(n-k)})^b - 1 is a mixture of functions exp(-t r^{(n-k)/2}), that is, of Fourier transforms of stable densities.
  Numerically positive for all pairs with n <= 12, negative for example for (13,2) and for all tested pairs with n >= 24. Superseded; not claimed anywhere.
* Opposite direction (counterexample). Monotone iteration F -> |F^|^{q-2} F^ for zonal functions on S^{n-1}, 12 pairs (n,k) with (5,2) among them, 60 random starts each, also thin spikes: no quotient above 1 (`code_A/check_sphere.py`). Now explained by Theorem 1.
* Interpolation in k between the exponents n/m, m even. Always loses a factor > 1, because the logarithm of the constant is strictly convex in k (paper `busemann-k-intersection`, Section 7.3). Not needed.
* Flow or tensorization. No monotone quantity along the heat flow was found for exponents q that are not even; the known obstruction is the one for the Hausdorff-Young inequality. The deep part is taken from the theorem of Beckner instead, used for all exponents Q >= 2 at once.
* Equality cases. Lieb's theorem is sufficient (`constructor_A.md`), but not necessary: equality forces f^ to be Gaussian on almost every ray, and then smoothness at 0 makes the exponent a quadratic form (`constructor_A2.md`, Lemma 2).
* Stability. A first version for complex functions F used the stability theorem for the Hausdorff-Young inequality from an unrefereed preprint; for bodies there is an unconditional proof (`constructor_A2.md`, Proposition S and Theorem 2). The version for functions is not claimed.
* Not reached: the inequality for the Fourier mean bodies F_p for n/2 < p < n; the affine inequality (M)_{N,k} for N/2 < k < N; uniqueness for I_k(I_k K) = cK.
