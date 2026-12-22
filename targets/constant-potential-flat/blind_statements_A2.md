Curated by Paata Ivanisvili

# Statements (level 1) — target `constant-potential-flat`, supplement for higher codimension (`constructor_A2.md`)

Prove or refute the following statements. No proof is given. Definitions of *n-AD-regular* (constants `c_0,C_0`), *reflectionless*, *flat*, `K(x) = x/|x|^{n+1}`, `E(x,r)` are those of `blind_statements_A.md`; `1 <= n < d` are integers, `G = supp mu`.

## Further definitions

- *Potential.* Let `mu` be `n`-AD-regular and reflectionless. There is a Lipschitz function `u` on `R^d`, unique up to an additive constant, with `grad u(x) = int [K(x-y) + 1_{|y|>=1}K(y)]dmu(y) - A` for `x not in G`, where the constant vector `A` is determined by the reflectionless condition: for Lipschitz vector fields `X` with compact support and large `N`,
  `(1/2) iint_{|x|,|z|<N} K(x-z).(X(x)-X(z)) dmu dmu + int X(x).( int_{|z|>=N}[K(x-z)+K(z)]dmu(z) + int_{1<=|z|<N}K dmu )dmu(x) = A.int X dmu`.
  (This existence statement is part of the claims.)
- *Regular and singular points.* `x in G` is regular if `E(x,r) -> 0` as `r -> 0`, otherwise singular; `S` is the set of singular points. (Claim: if `E(x,r) < eps_1(d,n,c_0,C_0)` for one `r > 0`, then `x` is regular, `G` is a `C^1` submanifold of dimension `n` near `x`, and `u` is constant on it.)
- *Good pairs.* `(n,d)`, `2 <= n < d`, is good if `Psi(n/2)+Psi((d-n)/2) <= Psi(3/2)+Psi((d+1)/2)`, `Psi = Gamma'/Gamma`; this holds for all `n` if `d <= 11`, and for every `d` if `min(n,d-n) <= 3`.

## Claims

**Theorem A.** If `mu` is `n`-AD-regular and reflectionless and `G` lies in an affine `(n+1)`-plane, then `mu` is flat.

**Theorem B.** There is `kappa(d,n) > 0` such that every `n`-AD-regular reflectionless measure with `C_0 <= (1+kappa)c_0` is flat. In particular `mu` is flat if `mu(B(x,r)) = c r^n` for all `x in G`, `r > 0`.

**Theorem C.** Let `mu` be `n`-AD-regular and reflectionless. Then `G` has no nonempty compact subset `Z` that is relatively open in `G` and satisfies `H^{n-1}(Z cap S) = 0`.

**Theorem D.** Let `(n,d)` be good, `mu` `n`-AD-regular and reflectionless.
(a) If `mu(lA) = l^n mu(A)` for all `l > 0`, then `mu` is flat.
(b) If `u >= l` on `G` with an affine function `l`, then `mu` is flat.
(c) `mu(S) = 0`; and `y in G` is regular if `u >= u(y)+b.(x-y)-C'|x-y|^{1+g}` for `x in G` near `y`, with some `b in R^d`, `g > 0`.
(d) If `H^{n-1}(S cap {u = c}) = 0` for every real `c`, or if `H^{n-1}(S cap B) < infty` for every ball `B`, then `mu` is flat. In particular `mu` is flat if `G` is a `C^1` submanifold of dimension `n`.
(e) If the flat chain mod 2 of `G minus S` has no boundary, then `mu` is flat.

## What may be used

Theorems 1 and 2 of `blind_statements_A.md`. For D: Theorems 2 and 2' of `targets/riesz-square-function/constructor_A.md` (positivity in good pairs, with the formula as a sum of squares) as a black box. For B: Kirchheim–Preiss, Math. Scand. 90 (2002): the support of a uniformly distributed measure is a real analytic variety. For C and D: solution of the Plateau problem and compactness for flat chains mod 2, monotonicity formula for stationary varifolds.

## What is not claimed

Flatness in general for `2 <= n <= d-2`; anything about measures without a lower mass bound.
