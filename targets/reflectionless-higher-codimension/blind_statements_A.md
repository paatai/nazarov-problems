Curated by Paata Ivanisvili

# Statements (level 1) — target `reflectionless-higher-codimension`

Prove or refute the following statements. No proof and no hint is given. Problems N051 and N052(b): partial results for `2 <= n <= d-1`.

## 1. Definitions

Let `1 <= n < d` be integers and `K(x) = x/|x|^{n+1}` on `R^d \ {0}`. `B(x,r)` is an open ball in `R^d`. Measures are positive Borel measures on `R^d`, finite on bounded sets. `H^k` is Hausdorff measure. For `x in R^d` and a linear subspace `V`, `x_V` is the orthogonal projection of `x` to `V`.

- `mu` is **n-AD-regular** with constants `0 < c_0 <= C_0 < infty` if `c_0 r^n <= mu(B(x,r)) <= C_0 r^n` for all `x in Sigma := supp mu` and **all** `r > 0`.
- For a real, compactly supported Lipschitz function `f` on `R^d` with `int f dmu = 0` put, for any `N` with `supp f` contained in `B(0,N/2)`,

  `<R(f mu),1> = (1/2) iint_{B(0,N) x B(0,N)} K(x-y) (f(y)-f(x)) dmu(x) dmu(y) + int_{|x| >= N} int [K(x-y) - K(x)] f(y) dmu(y) dmu(x)`.

  All integrals converge absolutely and the value does not depend on `N`. `mu` is **reflectionless** if `<R(f mu),1> = 0` for all such `f`.
- `Refl(d,n,c_0,C_0)` is the set of all reflectionless measures on `R^d` that are n-AD-regular with constants `c_0, C_0`.
- `mu` is **flat** if `mu = c H^n|_L` with an affine `n`-plane `L` and `c > 0`.
- For `x in Sigma`, `r > 0` let `mu_{x,r}(A) = r^{-n} mu(x + rA)`. A **blow-down** of `mu` is a weak limit of `mu_{x,r_j}` with `x in Sigma`, `r_j -> infty`.
- `E(x,r) = inf_P ( r^{-n-2} int_{B(x,r)} dist(y,P)^2 dmu(y) )^{1/2}`, infimum over the affine `n`-planes `P`. A point `x in Sigma` is **regular** if `E(x,r) -> 0` as `r -> 0`. `Reg` is the set of regular points, and `S = S(mu) = Sigma \ Reg` is the **singular set**.

**The potential.** Let `n >= 2`, `Phi(x) = -|x|^{1-n}/(n-1)` (so `grad Phi = K`), let `zeta in C_c^infty([0,2))` with `zeta = 1` on `[0,1]`, `0 <= zeta <= 1`, and `c(y) = (1-zeta(|y|)) K(-y)`. For a Lipschitz function `phi` with compact support and a ball `E` that contains a neighbourhood of `supp phi` let

`Lambda(phi) = (1/2) iint_{E x E} K(x-y)(phi(x)-phi(y)) dmu(x) dmu(y) + int phi(x) int_{E^c} [K(x-y)-c(y)] dmu(y) dmu(x) - int phi dmu int_E c dmu`.

(This does not depend on `E`; formally `Lambda(phi) = int phi(x) int [K(x-y)-c(y)] dmu(y) dmu(x)`.) See Proposition 0 for the vector `A`. The potential of `mu` is

`u(x) = int [ Phi(x-y) - (1-zeta(|y|)) Phi(-y) - x.c(y) ] dmu(y) - A.x`, and also every function `u + const`.

**Chains modulo 2.** A rectifiable `k`-chain modulo 2 is a countably `k`-rectifiable Borel set of finite `H^k` measure (up to `H^k`-null sets), with symmetric difference as addition and mass `M = H^k`; the boundary is taken in the sense of flat chains modulo 2 (Fleming; Federer 4.2.26). A bounded Borel set `A` contained in `Reg` defines the `n`-chain `[A]` (by Proposition 0(c)). If `H^n(S) = 0`, then `Sigma` defines an `n`-chain modulo 2 in every ball; its boundary `bd[Sigma]` is a flat `(n-1)`-chain, and its mass in a ball is a number in `[0,infty]`.

**Good pairs.** With `Psi = Gamma'/Gamma`, the pair `(n,d)`, `2 <= n <= d-1`, is **good** if `Psi(n/2) + Psi((d-n)/2) <= Psi(3/2) + Psi((d+1)/2)`. (All pairs with `min(n,d-n) <= 3` and all pairs with `d <= 11` are good; this may be used.)

## 2. Claims

Constants `C, c, K, L` depend only on `d, n, c_0, C_0`.

**Proposition 0 (all `2 <= n <= d-1`).** Let `mu` be n-AD-regular.
(a) `mu` is reflectionless if and only if there is `A in R^d` with `Lambda(phi) = A int phi dmu` for all compactly supported Lipschitz `phi`; `A` is unique.
(b) If `mu in Refl(d,n,c_0,C_0)`, then `u` is Lipschitz on `R^d` with a constant `L`. If `mu = kappa H^n|_P` with an `n`-plane `P`, then `u = b kappa dist(.,P) + const`, `b = int_{R^n} (1+|y|^2)^{-(n+1)/2} dy`.
(c) If `mu in Refl(d,n,c_0,C_0)`, then `S` is closed, `Reg` is a (possibly non-closed) `n`-dimensional `C^1` submanifold of `R^d`, and every point of `Reg` has a neighbourhood in `Sigma` on which `u` is constant.

**Theorem 1 (all `2 <= n <= d-1`).** Let `mu in Refl(d,n,c_0,C_0)`. The restriction of `u` to every affine `(n+1)`-plane is subharmonic. For `X` not in `Sigma` and every linear subspace `E` of dimension `n+1`, with `E'` its orthogonal complement,

`tr_E D^2 u(X) = (n+1) int |(X-y)_{E'}|^2 |X-y|^{-n-3} dmu(y) >= 0`.

If the left side is `0` for one `X` and one `E`, then `mu` is flat.

**Theorem 2 (all `2 <= n <= d-1`).** There is `C` such that for `mu in Refl(d,n,c_0,C_0)`, every bounded Borel set `A` contained in `Reg`, and every rectifiable `n`-chain `Y` modulo 2 with compact support and `bd Y = bd [A]`: `H^n(A) <= C M(Y)`. Consequently (i) `Sigma` has no non-empty compact relatively open subset that is contained in `Reg`; (ii) if `A`, contained in `Reg`, is relatively open in `Sigma` and relatively closed in the ball `B(y,r)`, `y in A`, then `H^n(A) >= C^{-1} r^n`.

**Theorem 3 (all `2 <= n <= d-1`).** Let `mu in Refl(d,n,c_0,C_0)`, `F` an affine `(n+1)`-plane, `q` an affine function on `R^d`, `v = u + q`. Suppose that there are a connected component `O` of `{X in F : v(X) > 0}` and a Lipschitz function `h >= 0` on `F`, subharmonic on `F`, not identically `0`, with `h = 0` on `O`. Then `mu` is flat. In particular `mu` is flat (i) if `{X in F : v(X) > 0}` is not connected; (ii) if `v` is bounded above on a half-space of `F`.

**Theorem 4.** Let `d = n+2`, `n >= 2`, `mu in Refl(d,n,c_0,C_0)`. (i) If an open ball `B` does not meet `Sigma`, then all points of `Sigma ∩ boundary of B` are regular. (ii) If `Sigma` is contained in a half-space, or if there are a unit vector `e` and a function `omega` with `omega(t) -> 0` as `t -> infty` and `y.e <= omega(|y|)|y|` for `y in Sigma`, then `mu` is flat. For arbitrary `d > n >= 2` the same holds if all measures in `Refl(d-1,n,c_0,C_0)` are flat.

**Theorem 5 (good pairs).** Let `(n,d)` be good and `mu in Refl(d,n,c_0,C_0)`. If there are `x in Sigma` and `l in R^d` with `u(y) >= u(x) + l.(y-x)` for all `y in Sigma`, then `mu` is flat. In particular `mu` is flat (i) if `u` is constant on `Sigma`; (ii) if there is `x in Sigma` with `mu(x + lambda A) = lambda^n mu(x+A)` for all `lambda > 0` and all Borel sets `A`; (iii) if `C_0 <= (1+eps) c_0`, where `eps = eps(n,d) > 0`.

**Theorem 6 (good pairs).** Let `(n,d)` be good and `mu in Refl(d,n,c_0,C_0)`. Then `mu(S) = H^n(S) = 0`, and `S` is porous in `Sigma`: there is `lambda > 0`, depending on `d, n, c_0, C_0`, such that for all `x in Sigma`, `r > 0` there is `z in Sigma ∩ B(x,r)` with `S ∩ B(z, lambda r)` empty. Moreover:
(a) If `x in S` and `r > 0`, then `bd[Sigma]` has infinite mass in `B(x,r)`, and `H^{n-1}(S ∩ B(x,r)) = infty`.
(b) If `bd[Sigma]` has finite mass in every ball, then `mu` is flat. In particular `mu` is flat if `S` is empty; if `H^{n-1}(S ∩ B) < infty` for every ball `B`; if `Sigma = f(R^n)` with a bi-Lipschitz map `f : R^n -> R^d` (for example a Lipschitz graph); or if every point of `Sigma` has a relatively open neighbourhood in `Sigma` that is bi-Lipschitz homeomorphic to an open subset of `R^n`.
(c) If `mu` is not flat, then `S` is not empty and `H^{n-1}(S ∩ B(x,r)) = infty` for all `x in S`, `r > 0`.

**Theorem 7 (good pairs).** Let `(n,d)` be good and `mu in Refl(d,n,c_0,C_0)`.
(a) Every connected component of `Sigma` is unbounded, and so is every connected component of `{x in Sigma : u(x) <= t}`, `t in R`.
(b) There are `K, c > 0` such that for `x in S` and `r > 0` there is `y in S` with `r <= |y-x| <= K r` and `u(y) <= u(x) - c|y-x|`. Every connected component of `S` is unbounded, and `H^1(S ∩ B(x,r)) >= c r` for `x in S`, `r > 0`.

(Statements about points of `S` are void if `S` is empty.)

## 3. What may be used without proof

**(BB1) Codimension one.** Every measure in `Refl(n+1,n,c_0,C_0)` is flat (`targets/constant-potential-flat`, Theorem 1; audited).

**(BB2) One flat blow-down is enough.** For `1 <= n < d` there is `eps = eps(d,n,c_0,C_0) > 0` such that every `mu in Refl(d,n,c_0,C_0)` with `liminf_{R -> infty} E(x_0,R) < eps` for one `x_0 in Sigma` is flat (same file, Theorem 2; audited). The general facts of that file that hold for all `1 <= n < d` may also be used: `Refl(d,n,c_0,C_0)` is compact under weak convergence if `0 in supp mu`, with convergence of the supports; the truncations `int_{r <= |y-x| < R} K(x-y) dmu(y)`, `x in Sigma`, are bounded by a constant; if `z in Sigma`, `|e| = 1` and `(y-z).e <= |y-z|^2/(2 rho)` on `Sigma ∩ B(z,rho)`, then `int_{B(z,rho)} |(y-z).e| |y-z|^{-n-1} dmu(y) <= C`; if `Sigma` lies in an `n`-plane, then `mu` is flat; and there are `eps_1, C` with: `sup_{R >= r} (r/R)^{1/2} E(x,R) <= eps_1` implies `E(x,s) <= C (s/r)^{1/2}` for `0 < s <= r`.

**(BB3) Positivity for good pairs** (`targets/riesz-square-function`, Theorem 2' and (5.5), (6.1), Lemma 6.1; audited). Let `(n,d)` be good. For distinct `x,y,z` let `p = |x-y|`, `q = |x-z|`, `r = |y-z|` and

`B_x(y,z) = p^{-n-1}(r^{1-n}-q^{1-n}) + q^{-n-1}(r^{1-n}-p^{1-n}) + (n-1)[ K(y-x).K(y-z) + K(z-x).K(z-y) ]`.

Let `nu` be a finite measure with `nu(B(y,r)) <= C r^n` for all `y`, `r`, and let `x` have positive distance from `supp nu`. Then `Q_x(nu) = iint B_x(y,z) dnu(y) dnu(z)` converges absolutely, `Q_x(nu) >= 0`, and for every *admissible* `psi`

`int_0^infty | r^{-n} int psi((y-x)/r) dnu(y) |^2 dr/r <= C(psi) Q_x(nu)`.

Here `psi(w) = phi(|w|) Y(w/|w|)` is admissible if `phi in C_c^infty(0,infty)`, `Y` is a real spherical harmonic of some degree `l`, and, if `l != 1`, `int_0^infty phi(t) t^{n-1} dt = 0` (if `l = 0` and equality holds in the definition of "good", also `int_0^infty phi(t) t^{n-1} log t dt = 0`).
*Rigidity.* Let `nu` be a measure, `x in R^d`, and `int psi((y-x)/r) dnu(y) = 0` for all admissible `psi` and all `r > 0`. Then `nu(x+lambda A) = lambda^n nu(x+A)` for all `lambda > 0` and Borel sets `A` in `R^d \ {0}`, and `int phi(|y-x|)(y-x) dnu(y) = 0` for `phi in C_c^infty(0,infty)`. If this holds for every `x in supp nu` and `nu` is n-AD-regular, then `nu` is flat.

**(BB4) Textbook facts** on weak convergence, Hausdorff measures and rectifiable sets, on harmonic and subharmonic functions and their monotonicity formulas, and on flat chains modulo 2 (existence of mass-minimizing chains with given boundary, slicing, isoperimetric inequality, constancy theorem, lower semicontinuity of mass, rectifiability of flat chains of finite mass).

Not to be used: any other file of the folder `targets/reflectionless-higher-codimension`, and the files `constructor_A2.md`, `blind_*_A2.md`, `audit_*_A2.md` of `targets/constant-potential-flat`.

## 4. What is not claimed

- That every measure in `Refl(d,n,c_0,C_0)`, `2 <= n <= d-2`, is flat. The case of a singular set with `H^{n-1}(S ∩ B(x,r)) = infty` for all `x in S`, `r > 0` is open, and so is existence of such measures.
- Theorems 5–7 for pairs that are not good.
- Anything about reflectionless measures that are not AD-regular; any explicit constant.
