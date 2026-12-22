Curated by Paata Ivanisvili

# AD-regular reflectionless measures of higher codimension (supplement to `constructor_A.md`)

Constructor A. Written 22 December 2026, from 00:20 PT. Notation, classes `R(n,c_0,C_0)`, `E(x,r)`, `K`, `G = supp mu`, closed balls `B(x,r)`, `B_r = B(0,r)`, and all lemmas quoted as "A.2.1", "A.3.2", ... are those of `constructor_A.md` (frozen). Nothing in that file is changed.

**Status.** The case `2 <= n <= d-2` is **not** settled. Proved here: Theorems A, B, C (all pairs `n < d`) and Theorem D (good pairs; it uses the positivity theorem of `targets/riesz-square-function/constructor_A.md`, Theorem 2' and formula (5.5), and is **conditional** on that file while it is under audit). Not audited.

**The new idea.** The substitute for the subharmonicity of `|grad u|^2` is this: the potential `u` is subharmonic on *every* `(n+1)`-dimensional plane, hence on every `(n+1)`-dimensional minimal surface. If a piece `Z` of the support is a closed `n`-dimensional cycle on which `u = c`, span it by an area-minimizing surface; the maximum principle gives `u <= c` there, but `u > c` near `Z` off the support. So bounded smooth pieces do not exist, and unbounded ones have area at least `kappa r^n`. In good pairs this and the monotonicity identity leave only one possible obstruction: a very large singular set.

## 1. Claims

`mu in R(n,c_0,C_0)`, `1 <= n < d`. `u` is the potential of `mu` (Lemma 2.1): `grad u = R^n mu` off `G`, normalized so that `grad u = 0` on `G` in the weak sense. There is `eps_1 = eps_1(d,n,c_0,C_0) > 0` such that `x in G` is called *regular* if `E(x,r) < eps_1` for some `r > 0`, and *singular* otherwise; `S` is the set of singular points. Near a regular point `G` is an embedded `C^{1,1/2}` submanifold of dimension `n` and `u` is constant on it (Lemma 2.2). `S` is closed.

**Theorem A.** If `G` is contained in an affine `(n+1)`-plane, then `mu` is flat. More generally there is `eps_A(d,n,c_0,C_0) > 0`: if for one `x_0 in G` and a sequence `R_i -> infty` there are `(n+1)`-planes `H_i` with `dist(y,H_i) <= eps_A |y-x_0|` for all `y in G` with `eps_A R_i <= |y-x_0| <= R_i/eps_A`, then `mu` is flat.

**Theorem B (pinching).** There is `kappa(d,n) > 0` such that every `n`-AD-regular reflectionless measure with `C_0 <= (1+kappa)c_0` is flat. In particular every `n`-uniform reflectionless measure (`mu(B(x,r)) = c r^n` for `x in G`, `r > 0`) is flat, and `mu` is flat as soon as one of its blow-downs is `n`-uniform.

**Theorem C (no bounded pieces).** `G` has no nonempty compact subset `Z`, relatively open in `G`, with `H^{n-1}(Z cap S) = 0`. In particular no connected component of `G` that is open in `G` is a compact `C^1` submanifold, and the unions `{0} cup U_j lambda^j T` (`T` a closed submanifold, `lambda > 1`) carry no AD-regular reflectionless measure.

**Theorem D (good pairs).** Let `2 <= n < d` and let `(n,d)` be good (all `n` if `d <= 11`; for every `d` if `min(n,d-n) <= 3`).
(a) If `mu` is conical, i.e. `mu(lambda A) = lambda^n mu(A)` for all `lambda > 0`, then `mu` is flat.
(b) If there is an affine function `l` with `u >= l` on `G`, then `mu` is flat.
(c) `mu(S) = 0`. If `y in G` and `u >= u(y)+b.(x-y) - C'|x-y|^{1+g}` for `x in G` near `y` (`b in R^d`, `g > 0`), then `y` is regular.
(d) If `H^{n-1}(S cap {u = c}) = 0` for every `c in R`, or if `H^{n-1}(S cap B) < infty` for every ball `B`, then `mu` is flat (and `S` is empty). In particular `mu` is flat if `G` is a `C^1` submanifold of dimension `n`, and if `dim_H S < n-1`.

So in good pairs a non-flat example must have a singular set `S`, `mu(S) = 0`, with `H^{n-1}(S cap B) = infty` for some ball `B`; and `u|_G` is not bounded from below by any affine function.

**Claim ledger.** A: [proved] (from Theorem 1 of `constructor_A.md`). B: [proved], with the theorem of Kirchheim and Preiss on supports of uniform measures as a black box. C: [proved], with the solution of the Plateau problem for flat chains mod 2. D: [proved, conditional on the positivity theorem in good pairs]; also uses Plateau mod 2, compactness of flat chains, the monotonicity formula for stationary varifolds. Section 10: [heuristic], no claim.

## 2. Potentials and regular points for every n

`g(z) = -|z|^{1-n}/(n-1)` (`log|z|` if `n = 1`), `K = grad g`.

**Lemma 2.1 (potential).** Let `mu in R(n,c_0,C_0)`. (i) There is a Lipschitz function `u` on `R^d`, unique up to a constant, of the form
`u(x) = int [ g(x-y) - 1_{|y|>=1}(g(y) - K(y).x) ] dmu(y) - A.x + const`, with the property: for all Lipschitz `X: R^d -> R^d` with compact support and all large `N` with `mu(dB_N) = 0`,
(2.1) `(1/2) iint_{|x|,|z|<N} K(x-z).(X(x)-X(z)) dmu dmu + int X.F_N dmu = A . int X dmu`, `F_N(x) = int_{|z|>=N}[K(x-z)+K(z)]dmu(z) + int_{1<=|z|<N}K(z)dmu(z)`.
Its Lipschitz constant is at most `M = M(d,n,c_0,C_0)`. (ii) If `mu_k -> mu` in `R(n,c_0,C_0)`, `G_k cap B_1` nonempty, then `u_k-u_k(0) -> u-u(0)` locally uniformly on `R^d` and in `C^infty_loc(R^d minus G)`. (iii) If `s` is a similarity with ratio `r` and `mu' = r^{-n} mu o s`, then `r^{-1}u o s` is a potential of `mu'`. (iv) If `mu = c H^n|_L` is flat, then `u = const + c a_n dist(x,L)`, `a_n = int_{R^n}(1+|y|^2)^{-(n+1)/2}dy`.

*Proof.* (i) is the proof of Proposition 4 (A.2.1) with `n` in place of `d-1`, `|x|^{-n}` in place of `|x|^{1-d}`, and without the tensor `T`: the left side `P(X)` of (2.1) vanishes if `X = f e` with `int f dmu = 0`, because it is `-e.<R(f mu),1>`; so `P(X) = A.int X dmu`. The estimate of `grad u` off `G` in A.2.1 uses only `|K(z)| <= |z|^{-n}`, `|K(z)-K(z')| <= C|z-z'| |z|^{-n-1}` for `|z-z'| <= |z|/2`, and AD-regularity. As `|G| = 0` and the distributional gradient of `u` is locally integrable (`n < d`), `u` is Lipschitz. `A` is unique since `mu != 0`.
(ii) The integrand in the formula for `u` is `O(|x|^2|y|^{-n-1})` at infinity and locally uniformly integrable; one may replace the radius `1` by a radius `q` with `mu(dB_q) = 0`, which changes `u` by an affine function and `A` accordingly. So the integrals converge for every `x`. Both sides of (2.1) converge for fixed `X` (near the diagonal the integrand is at most `C|x-z|^{1-n}`; the part `|z| >= N'` of `F_N` is `O(1/N')`), so the vectors `A` converge. The convergence is locally uniform because of the uniform Lipschitz bound. Off `G`: the integral for `D^2u` converges absolutely, and `dist(x,G_k)` is bounded below on compact subsets of `R^d minus G` for large `k`.
(iii) Both functions have the form in (i) up to an affine function, and (2.1) fixes the linear part. (iv) For `x` with distance vector `h` from `L`: `int K(x-y)dH^n|_L(y) = a_n h/|h|` (integrate over balls centred at the projection of `x`), and by symmetry (2.1) holds with exactly this normalization. QED

**Lemma 2.2 (regular points).** There are `eps_1, c_1, p_0 > 0`, depending on `d,n,c_0,C_0`, such that: if `mu in R(n,c_0,C_0)`, `x_0 in G`, `r > 0`, `E(x_0,r) < eps_1`, then for `B = B(x_0,c_1r)`: `G cap B` is the part in `B` of the graph of a `C^{1,1/2}` map over an `n`-plane, with Lipschitz constant at most `1/10`; it is connected; `u = u(x_0)` on `G cap B`; and `u(y) >= u(x_0)+p_0 dist(y,G)` for `y in B`. All points of `G cap B` are regular.

*Proof.* This is Lemma 4.1(a)–(f) with `n`-planes in place of hyperplanes. Let `s_1 > 0` be small, `J = J(s_1)` as in Lemma A.2.6 and `eps_1 = 2^{-J(n+2)/2}s_1`, `r' = 2^{-J}r`. By Lemma A.2.6, `E(x_0,2^k r') <= s_1 2^{k/2}` for all `k >= 0`; as in A.4.1(a), Lemma A.3.2 (valid for every `n`) gives `E(x,q) <= C s_1 (q/r')^{1/2}` for all `x in G cap B(x_0,r')` and all `q > 0`. As in A.4.1(b),(c): there are tangent planes `P_x`, `|(y-x)^{P_x perp}| <= omega(|y-x|)|y-x|`, Hölder continuous in `x`, and `G` is near `x_0` a graph with small Lipschitz constant over a compact subset of an `n`-plane (so its intersection with small balls about `x_0` is connected once there are no holes). No holes: a point of the graph over the boundary of a hole would have a blow-up in `R(n,c_0,C_0)` that is contained in an `n`-plane and misses an open half of it; this contradicts Corollary A.2.5. Constancy: every blow-up of `(mu,u)` at `x in G cap B` is flat (its `E` vanishes identically, then A.2.5), so by Lemma 2.1(ii),(iv) `u(y)-u(x) = o(|y-x|)` for `y in G`; so `u` is constant on the graph. Lower bound: let `y in B minus G`, `t = dist(y,G) = |y-x|`, `x in G`. The rescaled pair `(mu_{x,t}, (u(x+t.)-u(x))/t)` is close, by compactness, to a flat measure `cH^n|_L`, `0 in L`, and `c a_n dist(.,L)`, `c >= c' > 0`, if `s_1` is small; and `(y-x)/t` has length one and distance one from `G_{x,t}`, hence distance at least `1/2` from `L`. QED

*Consequences.* `S` is closed. If `x_k in S(mu_k)`, `x_k -> x`, `mu_k -> mu` in the class, then `x in S(mu)` (if `E_mu(x,r) < eps_1`, then `E_{mu_k}(x_k,r') < eps_1` for `r' < r` close to `r` and large `k`). If `x in G minus S(mu)`, then for some ball `B` about `x` and large `k` the sets `G_k cap B` are connected graphs that converge in `C^1` to `G cap B` with multiplicity one. For `c in R` the set `Z_c = {x in G minus S : u(x) = c}` is relatively open in `G`, its closure is contained in `{u = c}`, and `closure(Z_c) minus Z_c` is contained in `S_c = S cap {u = c}`. On `G`, `c' H^n <= mu <= C' H^n`.

## 3. Proof of Theorem A

If `G` lies in an affine `(n+1)`-plane `H`, identify `H` with `R^{n+1}`. AD-regularity and the numbers `<R(f mu),1>` involve only the points of `G` and the kernel `x/|x|^{n+1}` on `H`; and Lipschitz functions on `H` extend. So `mu` is an `n`-AD-regular reflectionless measure on `R^{n+1}`, and Theorem 1 of `constructor_A.md` applies.
For the second statement let `eps` be the constant of Theorem 2 of `constructor_A.md`, and suppose there is no `eps_A`. Then there are non-flat `mu_k in R(n,c_0,C_0)`, `0 in G_k`, with the stated property for `eps_A = 1/k`, sequences `R_{k,i} -> infty` and planes `H_{k,i}`. By Theorem 2, `E_k(0,R) >= eps/2` for all `R >= R_k'`. Choose `i` with `R_k := R_{k,i} >= R_k'`. A subsequence of `(mu_k)_{0,R_k}` converges to some `mu in R(n,c_0,C_0)`, and the planes `R_k^{-1}H_{k,i}`, which have bounded distance from `0`, converge to an `(n+1)`-plane that contains `G minus {0}`, hence `G`. So `mu` is flat. But `int_{B_1}dist(y,P)^2dmu >= limsup_k int_{B_1}dist(y,P)^2 d(mu_k)_{0,R_k} >= eps^2/4` for every `n`-plane `P`. Contradiction. QED

## 4. Proof of Theorem B

**4.1. Uniform reflectionless measures are flat.** Let `mu` be reflectionless, `mu(B(x,r)) = c r^n` for `x in G`, `r > 0`. By Kirchheim and Preiss (Math. Scand. 90 (2002), 152–160), `G` is a real analytic variety. Its Hausdorff dimension is `n`, so there are `x_0 in G` and a ball `B` about `x_0` such that `G cap B` is an `n`-dimensional real analytic submanifold; on it `mu` is a constant multiple of `H^n`. Let `T` be the tangent space at `x_0` (a linear `n`-plane), `H` the mean curvature vector of `G` at `x_0`, and for `s >= 0`
`U(x,s) = int [ g((|x-y|^2+s^2)^{1/2}) - 1_{|y|>=1}(g(y)-K(y).x) ] dmu(y) - A.x`, so that `U(.,0) = u` up to a constant (`g` as a function of the length).
Let `rho^2 = |x-y|^2+s^2`. Then `d_i U = int (x-y)_i rho^{-n-1}dmu + const`, and for `s > 0`
(4.1) `d_s U(x,s) = int s rho^{-n-1} dmu(y)`, `sum_{i in T} d_ii U + d_ss U = (n+1) int |(x-y)^{T perp}|^2 rho^{-n-3} dmu(y)`,
because `d_ii g = rho^{-n-1}-(n+1)(x-y)_i^2rho^{-n-3}`, and there are `n+1` second derivatives.
For `x in G`, `d_sU(x,s) = c n int_0^infty s (t^2+s^2)^{-(n+1)/2}t^{n-1}dt = C_1` does not depend on `x` and `s`. So `U(x,s) = u(x)+C_1 s` on `G`, and `d_ssU(x_0,s) = 0`. By Lemma 2.2, `u` is constant on `G cap B` (take `B` small). So `U(.,s)` is constant on `G cap B`, and `0 = Delta_G(U(.,s)|_G)(x_0) = sum_{i in T}d_iiU(x_0,s)+H.grad_xU(x_0,s)`. With (4.1)
`(n+1) int |(x_0-y)^{T perp}|^2 rho^{-n-3}dmu(y) = -H.grad_xU(x_0,s)`.
Let `s -> 0`. By Lemma 2.1(iii), `grad_xU(x_0,s)` is the gradient at `(0,1)` of the function `U` that belongs to `mu_{x_0,s}`; as `mu_{x_0,s} -> c' H^n|_T`, it tends to the corresponding gradient for `c'H^n|_T`, which is `0` by symmetry. By monotone convergence `int |(x_0-y)^{T perp}|^2|x_0-y|^{-n-3}dmu(y) = 0`. So `G` lies in the plane `x_0+T`, and `mu` is flat by Corollary A.2.5.

**4.2. End of the proof.** If `mu` has an `n`-uniform blow-down at `x_0`, this blow-down is reflectionless, hence flat, so `liminf_{R->infty}E(x_0,R) = 0` and Theorem 2 applies. If there is no `kappa(d,n)`, there are non-flat reflectionless `mu_k` with constants `1` and `C_k -> 1`, `C_k <= 2`, `0 in G_k`. By Theorem 2 (with the constant `eps` for the class `R(n,1,2)`) there are `R_k` with `E_k(0,R_k) >= eps/2`. A limit of `(mu_k)_{0,R_k}` satisfies `mu(B(x,r)) = r^n` for `x in G`, `r > 0`, and `E(0,1) >= eps/2`. This contradicts 4.1. QED

## 5. Subharmonicity on (n+1)-planes; proof of Theorem C

**Lemma 5.1.** Let `u` be the potential of `mu in R(n,c_0,C_0)`, `u_e = u*phi_e` with a standard mollifier. For every `(n+1)`-dimensional linear subspace `E` of `R^d`: `tr_E D^2 u_e >= 0` on `R^d`.
*Proof.* For `z != 0`, `tr_E D^2 g(z) = (n+1)|z|^{-n-1}-(n+1)|z_E|^2|z|^{-n-3} = (n+1)|z^{E perp}|^2|z|^{-n-3} >= 0`. If `n <= d-2`, then `D^2g` is locally integrable and equals the distributional Hessian (the boundary terms on `{|z| = q}` are `O(q^{-n}q^{d-1})`). If `n = d-1`, then `E = R^d` and `Delta g = H^{d-1}(S^{d-1}) delta_0 >= 0`. Convolve with `mu` and `phi_e`; the affine terms do not matter. QED

**Lemma 5.2 (maximum principle).** Let `V` be an `(n+1)`-dimensional varifold with compact support in `R^d`, stationary in `R^d minus Gamma`, `Gamma` compact. Then `max_{spt V}u <= max_Gamma u`.
*Proof.* Let `w = u_e+q|x|^2`, `q > 0`; so `tr_ED^2w >= 2q(n+1)` for all `E`. Let `m > max_Gamma w` and let `psi` be smooth, nondecreasing, `psi = 0` on `(-infty,m]`, `psi > 0` on `(m,infty)`. The field `X = psi(w)grad w` vanishes near `Gamma`. So `0 = int div_E X dV = int [psi(w)tr_ED^2w+psi'(w)|(grad w)_E|^2]dV >= 2q(n+1)int psi(w)d||V||`, and `w <= m` on `spt V`. Let `m -> max_Gamma w`, then `q,e -> 0`. QED

**Chains.** We use flat chains mod 2 in `R^d` (Fleming 1966; Federer 4.2.26). `[[Z]]` is the chain of a countably `n`-rectifiable set of finite measure. Facts: (P1) a cycle of dimension `m >= 1` with compact support and finite mass `M` bounds a mass-minimizing chain with compact support and mass at most `C M^{(m+1)/m}`; its associated varifold is stationary off the support of the cycle and has density at least `1` on its support; if `P` is mass-minimizing of dimension `m`, `x in spt P`, `s < dist(x,spt dP)`, then `M(P restricted to B(x,s)) >= c s^m`. (P2) A flat chain of dimension `m` supported in a set of `H^m`-measure `0` vanishes. (P3) Sets of chains with bounded mass and bounded boundary mass on bounded open sets are compact for local flat convergence; mass is lower semicontinuous.

**Proof of Theorem C.** Let `Z` be as in the theorem. As `H^n(Z cap S) = 0`, there is a regular point `x_1 in Z`. Let `c = u(x_1)` and `Z' = Z cap Z_c`. `Z'` is relatively open in `G`, and `closure(Z') minus Z'` lies in `Z cap S`. Near each of its points `Z'` is a `C^1` submanifold without boundary. So `T = [[Z']]` has finite mass, `u = c` on `spt T`, and `dT` is supported in `Z cap S`; by (P2), `dT = 0`. Let `Sigma` be a mass-minimizing `(n+1)`-chain with `d Sigma = T`. By Lemma 5.2, `u <= c` on `spt Sigma`. Let `B` be a small ball about `x_1` as in Lemma 2.2, `G cap B = Z' cap B`. As `x_1 in spt d Sigma`, `Sigma` has positive mass in `B`; since `H^{n+1}(G) = 0`, there is `y in spt Sigma cap B`, `y` not in `G`. By Lemma 2.2 `u(y) > c`. Contradiction. QED
