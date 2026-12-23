Curated by Paata Ivanisvili

# Statements (level 1) — target `constant-potential-flat`

Prove or refute the following statements. No proof and no hint is given.

## Definitions

Let `1 <= n < d` be integers and `K(x) = x/|x|^{n+1}` on `R^d \ {0}`. `B(x,r)` is a ball in `R^d`. Measures are positive Borel measures on `R^d`, finite on bounded sets.

- `mu` is **n-AD-regular** if there are constants `0 < c_0 <= C_0 < infty` with `c_0 r^n <= mu(B(x,r)) <= C_0 r^n` for all `x in supp mu` and **all** `r > 0`. (Then `mu != 0`, and `mu(B(x,r)) <= 2^n C_0 r^n` for all `x in R^d`.)
- Let `mu(B(x,r)) <= C r^n` for all `x`, `r`. For a real, compactly supported Lipschitz function `f` on `R^d` with `int f dmu = 0` put, for any `N` with `supp f` contained in `B(0,N/2)`,

  `<R(f mu),1> = (1/2) iint_{B(0,N) x B(0,N)} K(x-y) (f(y)-f(x)) dmu(x) dmu(y) + int_{|x| >= N} int [K(x-y) - K(x)] f(y) dmu(y) dmu(x)`.

  All integrals converge absolutely, and the vector `<R(f mu),1>` does not depend on `N`. The measure `mu` is **reflectionless** (for the n-Riesz transform) if `<R(f mu),1> = 0` for all such `f`.
- `mu` is **flat** if `mu = c H^n|_L` with an affine `n`-plane `L` and a constant `c > 0`.
- For `x in supp mu`, `r > 0`: `E(x,r) = inf_P ( r^{-n-2} int_{B(x,r)} dist(y,P)^2 dmu(y) )^{1/2}`, the infimum over all affine `n`-planes `P`.

In codimension one (`n = d-1`) let `w_d = H^{d-1}(S^{d-1})`. A **stationary potential** is a pair `(mu,u)` with `mu` a measure, `u : R^d -> R` Lipschitz, `Delta u = w_d mu` in the sense of distributions, and

  (S)  `int ( 2 grad u (x) grad u - |grad u|^2 I ) : DX dx = 0` for all vector fields `X in C_c^1(R^d;R^d)`

(here `grad u (x) grad u` is the matrix `(u_i u_j)`).

## Claims

**Theorem 1 (classification in codimension one).** Let `d >= 2` and let `mu` be a `(d-1)`-AD-regular measure on `R^d` that is reflectionless for the `(d-1)`-Riesz transform. Then `mu` is flat.

**Theorem 2 (one flat blow-down is enough, every codimension).** Let `1 <= n < d` and `0 < c_0 <= C_0`. There is `eps = eps(d,n,c_0,C_0) > 0` such that every `n`-AD-regular reflectionless measure `mu` with constants `c_0, C_0` and with `liminf_{R -> infty} E(x_0,R) < eps` for one `x_0 in supp mu` is flat.

**Theorem 3 (the potential attains its infimum on the support; no lower regularity).** Let `d >= 2` and let `(mu,u)` be a stationary potential with `mu != 0`. If there is `x_0 in supp mu` with `u(x) >= u(x_0)` for all `x in supp mu`, then there are `c in R`, `m > 0`, a unit vector `e` and `a in R` with `u(x) = c + m |x.e - a|`, and `mu = (2m/w_d) H^{d-1}|_{ {x.e = a} }`. In particular this holds if `u` is constant on `supp mu`.

**Proposition 4 (the link).** Let `mu` be `(d-1)`-AD-regular and reflectionless in `R^d`. Then there is a Lipschitz function `u`, unique up to an additive constant, such that `(mu,u)` is a stationary potential.

## What may be used

Standard facts on harmonic and subharmonic functions, weak convergence of measures, Fourier analysis on `R^n`. Deep theorems on uniform rectifiability (for example Nazarov–Tolsa–Volberg, Acta Math. 213 (2014)) are allowed as black boxes, but the claims are meant to be provable without them.

## What is not claimed

- Nothing for `2 <= n <= d-2` without the hypothesis on `E(x_0,R)`.
- Theorem 1 says nothing about reflectionless measures without the lower bound `mu(B(x,r)) >= c_0 r^{d-1}`.
- No explicit value of `eps`.
