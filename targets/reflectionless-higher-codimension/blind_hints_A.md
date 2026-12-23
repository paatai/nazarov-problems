Curated by Paata Ivanisvili

# Hints (level 2) — target `reflectionless-higher-codimension`

To be opened only after an attempt at level 1 (record the level in the report). Statements of the key lemmas, without proofs. Notation of `blind_statements_A.md`; `e_x(y,z) = p^{-n-1}(r^{1-n} - q^{1-n}) + (n-1) K(y-x).K(y-z)`, `p = |x-y|`, `q = |x-z|`, `r = |y-z|`, so `B_x(y,z) = e_x(y,z) + e_x(z,y)`.

## Potential and regular points (all `2 <= n <= d-1`)

**H1.** The potential of `mu_{x,r}` is `z -> (u(x+rz)-u(x))/r`. If `mu_j -> mu` weakly in `Refl(d,n,c_0,C_0)`, `0 in Sigma_j`, `u_j(0) = 0 = u(0)`, then `u_j -> u` locally uniformly.

**H2.** There are `eps_2, delta_0, m_1 > 0` such that `E(x,r) <= eps_2`, `x in Sigma`, implies: `Sigma ∩ B(x,delta_0 r)` is a `C^1` graph with small Lipschitz constant over an `n`-plane; `u = u(x)` on it; and `m_1 dist(X,Sigma)/2 <= u(X)-u(x) <= L dist(X,Sigma)` for `X in B(x,delta_0 r)`. So `x in S` if and only if `E(x,r) > eps_2` for all `r > 0`. Limits of singular points are singular. If `mu` is not flat, then `0 in S(mu_infty)` for every blow-down.

**H3.** Let `u_eps = u * phi_eps` with a radial mollifier. For `x in Reg`: `grad u_eps(x) -> 0`, and `tr_E D^2 u_eps(X) >= c/eps` for `|X-x| <= c eps`, all `(n+1)`-dimensional `E` and small `eps`.

## Theorem 2

**H4.** Consider an `(n+1)`-chain `M` modulo 2 of least mass with boundary `[A] + Y`, and test its first variation with `grad u_eps`. The mass of `M` near almost every point of `A` that does not belong to `Y` is at least `c rho^{n+1}` in `B(x,rho)` for small `rho`.

## Theorems 3 and 4

**H5.** For Theorem 3: the monotonicity formula of Alt, Caffarelli and Friedman on `F` for the pair `v 1_O`, `h`; the case of equality on a blow-down.

**H6.** For Theorem 4: the touching-ball estimate in (BB2) at a point of the support; limits of rescalings.

## Theorem 5 (good pairs)

**H7 (identity).** For `mu in Refl(d,n,c_0,C_0)`, `x in Sigma` and `f : R^d -> [0,1]` Lipschitz with compact support in `R^d \ {x}`

`Q_x(f mu) = -2(n-1) int f(y)^2 |y-x|^{-n-1} (u(y)-u(x)) dmu(y) + I_x(f)`, `I_x(f) = 2 iint f(y)(f(z)-f(y)) e_x(y,z) dmu(z) dmu(y)`.

If `f(y) = F(log|y-x|)` with `F = 1` on `[a,b]`, `F = 0` off `[a-T,b+T]`, linear in between, `T >= 1`, then `|I_x(f)| <= C` with `C` independent of `a,b,T`.

**H8.** If `u >= u(x) + l.(. - x)` on `Sigma`, then `Q_x(f mu)` is bounded for all these cut-offs, and all blow-ups and blow-downs of `mu` at `x` are `n`-homogeneous about `0` and centred (`int phi(|y|) y dmu_infty = 0`).

**H9.** For every `eta > 0` there is `lambda > 0` such that every ball `B(x,r)`, `x in Sigma`, contains `z in Sigma` and a scale `s in [lambda r, r/4]` with `E(z,s) <= eta`. (Average H7 over `x`.)

**H10.** The potential of a homogeneous centred measure vanishes on its support (if `u(0)=0`), and for such a measure `int_{1 <= |y| < e} int log(|z|/|y|) e_0(y,z) dmu(z) dmu(y) = 0`. Consequently, if `u` is constant on `Sigma`, there are cut-offs with `a_j -> -infty`, `b_j -> infty`, `T_j -> infty` and `I_x(f_j) -> 0`.

## Theorems 6 and 7 (good pairs)

**H11.** At a point of `S` the function `u|_Sigma` has no local minimum, and there are points `y_j -> x` in `Sigma` with pairwise distinct values `u(y_j) < u(x)`. Quantitative version at all scales, also for `u - l.x` with bounded `l`.

**H12.** `u|_S` has no local minimum. (Use Theorem 2 (ii) for level sets of `u`.)

**H13.** If `bd[Sigma]` has finite mass in a ball `B`, then for a.e. `t` the set `{y in Sigma : u(y) < t}` has in `B` the boundary `bd[Sigma]` restricted to `{u < t}`. If `mu_j -> mu`, then `bd[Sigma_j] -> bd[Sigma]` in the flat topology on compact sets.

**H14.** If `bd[Sigma] = 0` in a ball `B`, then `S ∩ B` is empty. If `bd[Sigma]` has finite mass in `B`, look at a blow-up at a point where `bd[Sigma]` has a tangent `(n-1)`-plane `V`: there `S(mu_infty) = V`.

**H15.** If `mu_j -> mu` and `y in S(mu)`, there are `y_j in S(mu_j)` with `y_j -> y`.
