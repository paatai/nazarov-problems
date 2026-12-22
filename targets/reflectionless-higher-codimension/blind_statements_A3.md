Curated by Paata Ivanisvili

# Statements (level 1), part 3 — target `reflectionless-higher-codimension`

Prove or refute the following statements. No proof and no hint is given. Problems N051 and N052(b).

## 1. Definitions

All definitions are those of `blind_statements_A.md` (same folder), Section 1: `Refl(d,n,c_0,C_0)`, `Sigma = supp mu`, `mu_{x,r}`, blow-downs, regular points, the singular set `S = S(mu)`, the potential `u`, good pairs `(n,d)`. In addition:

- A **blow-up** of `mu` at `x in Sigma` is a weak limit of `mu_{x,r_j}` with `r_j -> 0`.
- `Lip(u|_F)` is the smallest Lipschitz constant of the restriction of `u` to the set `F`.
- For `x in S(mu)`: `D_mu(x) = sup { (u(x)-u(y))/|x-y| : y in S(mu), y != x }`.
- `lambda_0` is the infimum of `D_mu(x)` over all `mu in Refl(d,n,c_0,C_0)` with `S(mu)` not empty and all `x in S(mu)`.
- A measure `nu` on a closed set `F` is doubling if `nu(B(x,2r)) <= C nu(B(x,r)) < infty` for all `x in F`, `r > 0`, and `supp nu = F`.

## 2. Claims

**Theorem 12 (good pairs).** Let `(n,d)` be good, `n >= 2`.
(a) Let `mu in Refl(d,n,c_0,C_0)`, `S = S(mu)` not empty. Let `W` be a linear subspace of `R^d` and `xi in W` such that `S + w = S` and `u(x+w) = u(x) + xi.w` for all `x in S`, `w in W`. Then `xi = 0` and `dim W <= n-2`.
(b) Suppose that `Refl(d,n,c_0,C_0)` contains a measure that is not flat, and let `Lambda` be the infimum of `Lip(u|_{S(mu)})` over all `mu in Refl(d,n,c_0,C_0)` with `S(mu)` not empty. Then `Lambda` is attained and `Lambda > lambda_0`.

**Proposition 13 (good pairs).** Let `(n,d)` be good, `n >= 2`, `mu in Refl(d,n,c_0,C_0)`, `S = S(mu)` not empty, and let `nu` be a doubling measure on `S`. For `x in S` let `D^-(x)` and `D^+(x)` be the upper limits of `(u(x)-u(y))/|x-y|` and of `(u(y)-u(x))/|x-y|` as `y -> x`, `y in S`. Then `D^+(x) = D^-(x) =: a(x)` for `nu`-a.e. `x`, and for `nu`-a.e. `x` every blow-up `mu_0` of `mu` at `x`, with potential `u_0`, satisfies `Lip(u_0|_{S(mu_0)}) <= a(x)`.

## 3. What may be used without proof

- (BB1)–(BB4) of `blind_statements_A.md`, Section 3, and all claims of its Section 2 (Proposition 0 and Theorems 1–7).
- All claims of `blind_statements_A2.md`, Section 2 (Theorems 8–11), and the two statements (i), (ii) in its Section 3.
- Eilenberg's coarea inequality for Lipschitz maps and Hausdorff measures; Lebesgue's density theorem for doubling measures; every closed subset of `R^d` carries a doubling measure whose support is the whole set.

Not to be used: `constructor_A.md`, `constructor_A2.md`, `constructor_A3.md`, `blind_hints_A.md`, `SKETCH.md`, `SKETCH_2.md` of this folder.

## 4. What is not claimed

- That every measure in `Refl(d,n,c_0,C_0)`, `2 <= n <= d-2`, is flat, or that a measure with non-empty singular set exists.
- That `S(mu)` has any translation symmetry. Any value of `lambda_0` or `Lambda`.
- Anything for pairs that are not good.
