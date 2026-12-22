Curated by Paata Ivanisvili

# Statements (level 1), part 2 — target `reflectionless-higher-codimension`

Prove or refute the following statements. No proof and no hint is given. Problems N051 and N052(b).

## 1. Definitions

All definitions are those of `blind_statements_A.md` (same folder), Section 1: `Refl(d,n,c_0,C_0)`, flat measures, `Sigma = supp mu`, `mu_{x,r}`, blow-downs, `E(x,r)`, regular points, the singular set `S = S(mu)`, the potential `u` (Lipschitz with constant `L`), rectifiable `n`-chains modulo 2 with mass `M` and boundary `bd`, good pairs `(n,d)`. In addition:

- A set `F` is `eps`-separated if `|y-y'| >= eps` for distinct `y, y' in F`.
- `H^s_infty` is Hausdorff content. `dist(x, empty set) = infty`.
- For `mu in Refl(d,n,c_0,C_0)` and `x in S(mu)`: `D_mu(x) = sup { (u(x)-u(y))/|x-y| : y in S(mu), y != x }`.

## 2. Claims

Constants `alpha, alpha', c, K` are positive and depend only on `d, n, c_0, C_0`.

**Theorem 8 (good pairs).** Let `(n,d)` be good, `n >= 2`. There are `alpha, alpha', c > 0` such that for all `mu in Refl(d,n,c_0,C_0)`, `x in S(mu)`, `r > 0`:
(a) `H^{n-1+alpha}_infty(S ∩ closed B(x,r)) >= c r^{n-1+alpha}`; in particular `dim_H(S ∩ B(x,r)) >= n-1+alpha`. The upper Minkowski dimension of `S ∩ B(x,r)` is at most `n-alpha'`.
(b) For every `K_1` there is `eps_1 > 0`, depending on `K_1, d, n, c_0, C_0`, such that for `0 < eps <= eps_1` the set `S ∩ closed B(x,r)` contains an `eps r`-separated set with at least `K_1 eps^{1-n}` points.
(c) For every `K_1 >= 1` there is `eps_2 > 0`, depending on `K_1, d, n, c_0, C_0`, such that `mu in Refl(d,n,c_0,C_0)` is flat if there are `x_0 in Sigma`, `eps in (0,eps_2]` and `R_j -> infty` such that every `eps R_j`-separated subset of `S ∩ closed B(x_0,2R_j)` has fewer than `K_1 eps^{1-n}` points. In particular `mu` is flat if `S` is bounded, or if there are an affine `(n-1)`-plane `V` and `R_j -> infty` with `sup { dist(y,V) : y in S ∩ B(0,R_j) } = o(R_j)`.

**Theorem 9 (good pairs).** Let `(n,d)` be good, `n >= 2`. For every `eta > 0` there is `c(eta) > 0`, depending on `eta, d, n, c_0, C_0`, such that `E(x,r) <= eta` for all `mu in Refl(d,n,c_0,C_0)`, `x in Sigma \ S`, `0 < r <= c(eta) dist(x,S)`.

**Theorem 10 (good pairs).** Let `(n,d)` be good, `n >= 2`, and suppose that `Refl(d,n,c_0,C_0)` contains a measure that is not flat. Let `lambda_0` be the infimum of `D_mu(x)` over all `mu in Refl(d,n,c_0,C_0)` with `S(mu)` not empty and all `x in S(mu)`. Then `0 < lambda_0 <= L`, and there are `mu in Refl(d,n,c_0,C_0)` and a unit vector `e` with

(1.1) `R e` is contained in `S(mu)`; `u(te) = -lambda_0 t` for `t in R`; `u(y) >= -lambda_0 y.e` for all `y in S(mu)`.

For every `mu` with (1.1) there are `K, c > 0` as above such that for `t in R`, `r > 0` there is `y in Sigma \ S` with `r <= |y-te| <= K r` and `u(y) <= -lambda_0 y.e - c r`. If `P` is the component of `Sigma \ S` that contains `y` and `u = u_P` on `P`, then `z.e >= -u_P/lambda_0` for all `z in S` that lie in the closure of `P`.
Consequently, for good pairs, all measures in `Refl(d,n,c_0,C_0)` are flat if and only if (1.1) implies `u(y) >= -lambda_0 y.e` for all `y in Sigma`.

**Theorem 11 (all `2 <= n <= d-1`).** Let `mu in Refl(d,n,c_0,C_0)`, `b = int_{R^n} (1+|y|^2)^{-(n+1)/2} dy`, let `A` be a bounded Borel subset of `Sigma \ S` and `Y` a rectifiable `n`-chain modulo 2 with compact support, `bd Y = bd [A]` and `H^n(spt Y ∩ Sigma) = 0`. Then `b mu(A) <= int_Y |grad u| dH^n`.

**Theorem 12 (good pairs).** Let `(n,d)` be good, `n >= 2`.
(a) Let `mu in Refl(d,n,c_0,C_0)`, `S = S(mu)` not empty. There are no unit vector `e` and no real `a != 0` such that `S + te = S` and `u(x+te) = u(x) - a t` for all `x in S`, `t in R`.
(b) Suppose that `Refl(d,n,c_0,C_0)` contains a measure that is not flat, let `lambda_0` be as in Theorem 10, and let `Lambda` be the infimum of the Lipschitz constants of `u` restricted to `S(mu)`, over all `mu in Refl(d,n,c_0,C_0)` with `S(mu)` not empty. Then `Lambda` is attained and `Lambda > lambda_0`.

**Proposition 13 (good pairs).** Let `(n,d)` be good, `n >= 2`, `mu in Refl(d,n,c_0,C_0)`, `S = S(mu)` not empty, and let `nu` be a doubling measure with `supp nu = S`. For `x in S` let `D^-(x)` and `D^+(x)` be the upper limits of `(u(x)-u(y))/|x-y|` and of `(u(y)-u(x))/|x-y|` as `y -> x`, `y in S`. Then `D^+(x) = D^-(x) =: a(x)` for `nu`-a.e. `x`, and for `nu`-a.e. `x` every blow-up `mu_0` of `mu` at `x` (weak limit of `mu_{x,r_j}`, `r_j -> 0`), with potential `u_0`, has the property that `u_0` restricted to `S(mu_0)` is Lipschitz with constant `a(x)`.

## 3. What may be used without proof

- (BB1)–(BB4) of `blind_statements_A.md`, Section 3.
- All claims of `blind_statements_A.md`, Section 2 (Proposition 0 and Theorems 1–7), and in addition the following two statements about good pairs, which are proved in part 1:
  (i) if `mu_j -> mu` weakly in `Refl(d,n,c_0,C_0)`, then every point of `S(mu)` is a limit of points of `S(mu_j)`, and every limit of points of `S(mu_j)` belongs to `S(mu)`; if `mu` is not flat, then `0 in S(mu_infty)` for every blow-down `mu_infty`;
  (ii) for every `M_1 >= 0` there are `K >= 2`, `c > 0`, depending on `M_1, d, n, c_0, C_0`, such that for `mu in Refl(d,n,c_0,C_0)`, `x in S(mu)`, `l in R^d` with `|l| <= M_1`, `r > 0` there is `y in Sigma` with `r <= |y-x| <= K r` and `u(y) - u(x) - l.(y-x) <= -c|y-x|`.
- The monotonicity formula and compactness for mass-minimizing chains modulo 2 with `C^{1,1/2}` boundary; Eilenberg's coarea inequality; every closed subset of `R^d` carries a doubling measure whose support is the whole set.

Not to be used: `constructor_A.md`, `constructor_A2.md`, `blind_hints_A.md`, `SKETCH.md`, `SKETCH_2.md` of this folder.

## 4. What is not claimed

- That every measure in `Refl(d,n,c_0,C_0)`, `2 <= n <= d-2`, is flat.
- Existence of non-flat measures. Any value of `alpha`, `alpha'` or `lambda_0`.
- Theorems 8–10, 12 and Proposition 13 for pairs that are not good.
