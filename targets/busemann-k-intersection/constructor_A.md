Curated by Paata Ivanisvili

> **Read with the corrections F1–F4 in `audit_hostile_A.md` (added after the audit; no theorem changes).** F1: for k = 2 and bodies invariant under unit complex numbers, and for k = 4 and unit quaternions, Theorem 1 was known (Saroglou–Wannerer). F2: credit to Haddad–Ludwig for one
> case of (8.1). F3: one approximation step in Section 8. The final sheet text is the one in `problems/N118-*/problem.tex`, not Section 12 below.


# N118: Busemann's inequality for k-intersection bodies (question of Koldobsky, Paouris and Zymonopoulou)

Problem id: N118. Role: constructor A, fourteenth pass, area D.
Times (PT, 21 December 2026): started 12:48; target chosen 12:59; first numerical checks 13:09; last change: see the end of the file.

**Choice of target.** Area D, red sheets first. N106: the sheet records an unrefereed claim of a full solution, so it is excluded by the brief. N113: no special case with a visible complete proof within the time.
N118 was chosen because for `l = n/k` an integer `|I_kK|` is, by Parseval's formula, a multilinear convolution integral of `||x||_K^{-n+k}` with positive kernel, and the level sets of this function are dilates of `K`; so
the Riesz-Brascamp-Lieb-Luttinger inequality settles the question for all star bodies when `k | n`.

**Status: PROVED** for every pair `(n,k)` with `k | n`, `1 <= k < n/2`, for **all** origin-symmetric star bodies (no convexity, no closeness to the
ball), with equality exactly for centred ellipsoids (Theorem 1). **PARTIAL** for the other pairs: a sharp inequality for the dual quermassintegrals
`int rho_{I_kK}^{jk}`, `jk < n` (Corollary 2); the volume inequality for all `k < n/2` with the constant `1+O((log n/n)^{2/3})` for the volume radius,
so the question has an asymptotically affirmative answer uniformly in `k` (Theorem 3); for even `n` the full sharp statement for all `k < n/2` for
bodies with a symmetry group that is transitive on the unit spheres of two complementary subspaces of dimension `n/2` (Theorem 4).

What is **not** claimed: the sharp inequality for all star bodies when `k` does not divide `n` (first open case `n = 5`, `k = 2`).

---

## 1. Claim ledger

| # | Claim | Tag |
|---|---|---|
| A | Theorem A: sharp multilinear inequality for homogeneous functions of degrees `-(n-k_i)`, `sum k_i = n`, `l >= 3` factors, with equality cases | [proved] |
| 1 | Theorem 1: the conjectured inequality for `k \| n`, `k < n/2`, all star bodies, equality iff centred ellipsoid; a mixed version for several bodies; the reversed inequality for `k > n/2`, `(n-k) \| n` | [proved] |
| 2 | Corollary 2: for all `k < n/2`, `j >= 2`, `jk < n`: sharp upper bound for `int rho_{I_kK}^{jk} rho_E^{n-jk}`, `E` any centred ellipsoid | [proved] |
| 3 | Theorem 3: for all `1 <= k < n/2`: `(\|I_kK\|/\|I_kB_K\|)^{1/n} <= exp(min{3k^2/n^2, C log n/k}) <= 1+C'(log n/n)^{2/3}` | [proved]; uses Beckner's sharp Hausdorff-Young inequality |
| 4 | Theorem 4: `n = 2N`, all `1 <= k < N`, bodies invariant under a group `G` in `O(N) x O(N)` with both projections transitive on `S^{N-1}`: sharp inequality with equality cases | [proved]; uses Lieb's sharp Hardy-Littlewood-Sobolev (HLS) theorem |
| 5 | Proposition 5: for `n = 2N` the full inequality follows from a sharp affine invariant inequality (M) on `R^N`; (M) holds when `(N,k)` is already settled in the strong form, so `(N,k)` implies `(2N,k)` | [proved] implications; (M) for `N/2 < k < N` is [open] |
| 6 | By-product (8.1): `int_S (int_0^infty r^{k-1}\|\hat 1_A(r theta)\|^2dr)^{N/k}d theta` is maximal for balls when `N/k >= 2` is an integer (inequality for Fourier mean bodies, asked for exponents `> 1` in arXiv:2601.20117) | [proved]; not on the sheet |
| 7 | The sharp inequality for `k` not dividing `n`, all star bodies | [open]; consistent with numerics [numerical] |

Theorems 1, 3, 4 are independent of each other, except that Theorem 3 uses Theorem A for even `l`.

---

## 2. Setting and precise statements

`|x|` is the Euclidean norm, `S = S^{n-1}`, `d theta` its surface measure, `sigma` the rotation invariant **probability** measure on `S`, `kappa_n = |B_2^n|`. A star body is
a compact set `K` with `K = {0} u {x != 0 : |x| <= rho_K(x/|x|)}`, `rho_K` positive and continuous on `S`; it is origin-symmetric if `rho_K` is even.
`||x||_K = |x|/rho_K(x/|x|)`. For origin-symmetric star bodies `K, L` and an integer `1 <= k <= n-1`, `L = I_kK` (the k-intersection body of `K`) means

(2.1) `|L n H|_k = |K n H^perp|_{n-k}` for all `H` in `G(n,k)`.

For `k > 1` it need not exist; if it exists it is unique (Lemma 3). `B_K` is the centred ball with `|B_K| = |K|`; k-intersection bodies of balls are balls. The question (sheet N118, inequality
(5)) is whether `|I_kK|^k <= C_{n,k}|K|^{n-k}` for `1 <= k < n/2`. Both sides have the same degree under dilations of `K` and there is equality for balls, so this is

(2.2) `|I_kK| <= |I_kB_K|`.

For real `0 < k < n` put `lambda(k) = lambda_n(k) = pi^{n/2-k} Gamma(k/2)/Gamma((n-k)/2)`.

**Theorem A.** Let `l >= 3`, `k_1,...,k_l > 0` real, `k_1+...+k_l = n`; let `f_1,...,f_l >= 0` be even continuous functions on `S` and
`F_i(x) = |x|^{-(n-k_i)} f_i(x/|x|)`. Then `F_2 * ... * F_l` is finite and continuous on `R^n \ {0}` and

(2.3) `int_S f_1 (F_2 * ... * F_l) d sigma  <=  prod_{i=1}^l lambda(k_i) ||f_i||_{L^{n/(n-k_i)}(sigma)}`.

If all `f_i > 0`, equality holds iff there are a centred ellipsoid `E` and `r_i > 0` with `f_i = rho_{r_iE}^{n-k_i}` for all `i`.

**Theorem 1.** (a) Let `l >= 3`, `k_1,...,k_l >= 1` integers, `k_1+...+k_l = n`, `K_1,...,K_l` origin-symmetric star bodies in `R^n` such that `L_i = I_{k_i}K_i` exists for every `i`. Then

(2.4) `int_S prod_i rho_{L_i}^{k_i} d sigma  <=  int_S prod_i rho_{I_{k_i}B_{K_i}}^{k_i} d sigma`,

with equality iff `K_1,...,K_l` are dilates of one centred ellipsoid.
(b) If `k` divides `n` and `1 <= k < n/2`, then for every origin-symmetric star body `K` whose k-intersection body exists `|I_kK|^k <= C_{n,k}|K|^{n-k}`, with equality iff `K` is a centred ellipsoid.
(c) If `n/2 < k < n` and `n-k` divides `n`, then `|I_kK|^k >= C_{n,k}|K|^{n-k}` whenever `I_kK` exists, with equality iff `K` is a centred ellipsoid.

**Corollary 2.** Let `1 <= k < n/2`, `L = I_kK` (assumed to exist), `j >= 2` an integer with `jk < n`, and `E` a centred ellipsoid. Then
`int_S rho_L^{jk} rho_E^{n-jk} d sigma <= int_S rho_{I_kB_K}^{jk} rho_{B_E}^{n-jk} d sigma`, with equality iff `K` is a dilate of the polar ellipsoid of `E`.

**Theorem 3.** There is an absolute constant `C` such that for all `n >= 3`, all integers `1 <= k < n/2` and every origin-symmetric star body `K` for which `I_kK` exists

(2.5) `( |I_kK| / |I_kB_K| )^{1/n} <= exp( min{ 3k^2/n^2 , C log n / k } )`.

In particular the left side is at most `e^{3/4}`, and at most `exp(C'(log n/n)^{2/3})` with an absolute `C'`: it is `1+o(1)` as `n -> infinity`, uniformly in `k` and `K`.

**Theorem 4.** Let `n = 2N`, `R^n = R^N x R^N`, `1 <= k < N` an integer. Let `G` be a subgroup of `O(N) x O(N)` such that the image of `G` under each of the two projections to `O(N)` acts transitively on `S^{N-1}`. Let
`K` be an origin-symmetric star body with `gK = K` for all `g` in `G`, for which `I_kK` exists. Then `|I_kK|^k <= C_{n,k}|K|^{n-k}`, with equality iff `K` is a centred ellipsoid. (By linear invariance the same holds for
linear images of such `K`.)

*Examples for Theorem 4.* (i) `||(y,z)||_K` depends only on `|y|` and `|z|`. (ii) `||(y,z)||_K` depends only on `|y|, |z|, y.z` (`G = O(N)`, acting diagonally). (iii) `N = 4`, `R^8 = H^2`, `Kq = K` for all unit quaternions `q`; this covers
`(n,k) = (8,3)`, where 3 does not divide 8. (iv) `N = 2m`, `K` in `C^m + C^m` invariant under `(y,z) -> (Uy,Uz)`, `U` in `U(m)`.
In all classes there are many `K` for which `I_kK` exists, for example all `G`-invariant `K` with `rho_K` sufficiently close to 1 in a `C^m` norm with large `m` (Lemma 3).

New pairs settled by Theorem 1(b): `k = 2` for every even `n >= 6`; `k = 3` for `n = 9,12,15,...`; in general `n = lk`, `l >= 3`, `k >= 2`.

---

## 3. The Fourier transform of homogeneous functions

`\hat phi(xi) = int phi(x) e^{-2 pi i x.xi} dx`. For `z` complex, `0 < Re z < n`, and an even function `f` in `C(S)` (complex valued) put `f_{[z]}(x) = |x|^{-n+z} f(x/|x|)`; this is locally integrable and a tempered distribution.

**Lemma 1.** Let `f` in `C^infty(S)` be even, `0 < Re z < n`.
(a) There is an even `G` in `C_c^infty(R^n \ {0})` with `int_0^infty G(t theta) t^{n-z-1} dt = f(theta)`, `theta` in `S`.
(b) For every such `G` the Fourier transform of `f_{[z]}` is the function `h(xi) = int_0^infty \hat G(r xi) r^{z-1} dr`, which is continuous on `R^n \ {0}`, even, homogeneous of degree `-z`, `|h(xi)| <= C|xi|^{-Re z}`.
We write `T_zf = T_z^{(n)}f = h|_S`.

*Proof.* (a) `G(x) = gamma(|x|)f(x/|x|)`, `gamma` in `C_c^infty(0,infty)`, `int gamma(t)t^{n-z-1}dt = 1`.
(b) `G` vanishes near `0` and near infinity, so `int_0^infty |G(tx)|t^{n-Re z-1}dt <= C|x|^{-n+Re z}`, and `int_0^infty G(tx)t^{n-z-1}dt = f_{[z]}(x)` (substitute `t -> t/|x|`). For a Schwartz function `phi`, by Fubini (the integral of
absolute values is at most `C int |x|^{-n+Re z}|\hat phi(x)|dx < infty`),

`<\hat{f_{[z]}},phi> = int f_{[z]}\hat phi = int_0^infty t^{n-z-1} int G(tx)\hat phi(x)dx dt = int_0^infty t^{-z-1} int \hat G(xi/t)phi(xi)dxi dt = int_0^infty r^{z-1} int \hat G(r xi)phi(xi)dxi dr = int h phi`, `r = 1/t`;

the last use of Fubini is justified because `\hat G` is a Schwartz function, hence `int_0^infty r^{Re z-1}|\hat G(r xi)|dr <= C|xi|^{-Re z}`, locally integrable since `Re z < n`. The remaining assertions are immediate (substitution, dominated convergence). []

*Constants.* `T_k1 = lambda(k)` for real `k`: the computation in (b) is valid for `G(x) = e^{-pi|x|^2}` as well, and gives `(1/2)pi^{-(n-k)/2}Gamma((n-k)/2) T_k1 = (1/2)pi^{-k/2}Gamma(k/2)`.
*Linear maps.* `\hat{F o A} = |det A|^{-1}\hat F o A^{-t}`. So for `F(x) = |A^{-1}x|^{-(n-k)}` one gets `\hat F(xi) = |det A| lambda(k)|A^txi|^{-k}`.

**Lemma 2 (product formula).** Let `l >= 2`, `z_1,...,z_l` complex, `a_i = Re z_i > 0`, `z_1+...+z_l = n`, `f_i` in `C^infty(S)` even, `F_i = (f_i)_{[z_i]}`. Then `Phi = F_2*...*F_l` converges absolutely at every `x != 0`, is continuous on `R^n\{0}`, homogeneous of
degree `-z_1`, and

(3.1) `int_S prod_{i=1}^l T_{z_i}f_i d theta = int_S f_1 Phi d theta`.

*Proof.* `|F_i| <= C|x|^{-n+a_i}` and `a_2+...+a_j <= n-a_1 < n` for `j <= l`, so the composition formula `|x|^{-n+a}*|x|^{-n+b} = c|x|^{-n+a+b}` (`a,b > 0`, `a+b < n`) gives absolute convergence and `|Phi(x)| <= C|x|^{-a_1}`. The degree is
`-(l-1)n+(n-z_1)+(l-2)n = -z_1`. If `U` is a rotation, `Phi(Ux)` is the convolution of the functions `F_i(U.)`, which converge pointwise to `F_i` as `U -> I` with the majorants `C|x|^{-n+a_i}`; so `Phi` is continuous on spheres and, being homogeneous, on `R^n\{0}`.

*Claim:* `\hat Phi = prod_{i>=2}\hat F_i`, where the right side is the function of Lemma 1, of size `O(|xi|^{-(a_2+...+a_l)})`, locally integrable. Let `G_i` represent `f_i` as in Lemma 1(a), and `F_i^e(x) = int_e^{1/e}G_i(tx)t^{n-z_i-1}dt`, `0 < e < 1`. Then `F_i^e` is in `C_c^infty(R^n)`,
`|F_i^e| <= C|x|^{-n+a_i}` with `C` independent of `e`, and `F_i^e -> F_i` pointwise on `R^n\{0}`; its Fourier transform `int_e^{1/e}\hat G_i(xi/t)t^{-z_i-1}dt` is bounded by `C|xi|^{-a_i}` uniformly in `e` and converges to `\hat F_i(xi)` for `xi != 0`. For Schwartz `phi`,
`int (F_2^e*...*F_l^e)\hat phi = int prod_{i>=2}\hat{F_i^e} phi`. Let `e -> 0`. On the left the convolutions converge at every `x != 0` by dominated convergence (majorants `C|.|^{-n+a_i}`) and are bounded by `C|x|^{-a_1}`; on the right the integrand is bounded by `C|xi|^{-(n-a_1)}|phi(xi)|`. Both
majorants are integrable, and the claim follows.

Let `G_1` represent `f_1` with exponent `z_1`. In polar coordinates `int G_1Phi dx = int_S Phi(theta) int_0^infty G_1(r theta)r^{n-z_1-1}dr d theta = int_S f_1Phi d theta`. Since `G_1` is even, `int G_1Phi = <\hat Phi,\hat G_1> = int \hat G_1 prod_{i>=2}\hat F_i dxi`, and in polar coordinates, as
`prod_{i>=2}\hat F_i` has degree `-(n-z_1)`, this equals `int_S prod_{i>=2}T_{z_i}f_i(theta) int_0^infty \hat G_1(r theta)r^{z_1-1}dr d theta = int_S prod_{i>=1}T_{z_i}f_i d theta`. []

(Check: `n = 3`, `l = 3`, `z_i = 1`, `f_i = 1`: both sides are `4 pi^4`, since `|x|^{-2}*|x|^{-2} = pi^3/|x|` in `R^3` and `lambda_3(1) = pi`.)

**Lemma 3 (k-intersection bodies and `T_k`).** Let `K` be an origin-symmetric star body, `1 <= k <= n-1` an integer, `f = rho_K^{n-k}`, and suppose that `L = I_kK` exists. Then there are positive even `f^e` in `C^infty(S)`, `0 < e < 1`, with
`f^e -> f` and `T_kf^e -> ((n-k)/k) rho_L^k` uniformly on `S` as `e -> 0`; if `K` is invariant under a subgroup `G` of `O(n)`, the `f^e` can be chosen `G`-invariant. If `rho_K` is smooth, then `T_kf = ((n-k)/k)rho_L^k`. Conversely, if `rho_K` is smooth and `T_kf > 0` on `S`, then `I_kK` exists.

*Proof.* For smooth even `f` and all `H` in `G(n,k)`

(3.2) `int_{S n H} T_kf = int_{S n H^perp} f`

(surface measures of the unit spheres of the subspaces, counting measure in dimension 1). Indeed, with `G` from Lemma 1, `int_{S n H^perp}f = int_{H^perp}G = int_H\hat G = int_{S n H}T_kf`; the middle equality holds for Schwartz functions since `\hat G|_H` is the Fourier transform on `H` of
`u -> int_{H^perp}G(u+v)dv`, whose value at `u = 0` is the integral of its transform.
In polar coordinates (2.1) is `(1/k)int_{S n H}rho_L^k = (1/(n-k))int_{S n H^perp}f` for all `H`. Let `chi_e >= 0` be smooth functions on `SO(n)`, with integral 1, supports shrinking to the identity, and `chi_e(gUg^{-1}) = chi_e(U)` for `g` in `O(n)`; for `u` in `C(S)` let
`u^e(theta) = int u(U^{-1}theta)chi_e(U)dU`. This is smooth, even if `u` is even, `G`-invariant if `u` is, and `u^e -> u` uniformly. Averaging the last relation over rotations and using (3.2), `int_{S n H}[(rho_L^k)^e-(k/(n-k))T_kf^e] = 0` for all `H` in `G(n,k)`. An even continuous function on `S` whose
integrals over all `S n H`, `H` in `G(n,k)`, vanish is zero: trivial for `k = 1`; for `k >= 2` average over the `H` contained in a hyperplane, so that all integrals over `S n theta^perp` vanish, and use the injectivity of the spherical Radon transform on even continuous functions (Minkowski, Funk). So
`T_kf^e = ((n-k)/k)(rho_L^k)^e`. For smooth `rho_K` the same argument without averaging gives the formula, and the converse is (3.2). []

This is [Kol05, Theorem 4.6], quoted as (4) in [Yas24]; the proof is included to fix the constants and the regularity.

---

## 4. Proof of Theorem A

*Rearrangement facts.* For a nonnegative measurable `u` whose sets `{u > t}`, `t > 0`, have finite measure, `u*` is its symmetric decreasing rearrangement.
 (R) *Brascamp, Lieb, Luttinger* [BLL74]: `int prod_ju_j(sum_ib_{ji}x_i)dx_1...dx_m` (`x_i` in `R^n`, `b_{ji}` real, `u_j >= 0`) does not decrease if every `u_j` is replaced by `u_j*`. Only the form `int u_1(x_2+...+x_l)prod_{i>=2}u_i(x_i)dx` is used; for `l = 3` it is Riesz's inequality.
 (B) *Burchard* [Bur96, Theorem 1]: let `A,B,C` be measurable sets of finite positive measure in `R^n`, `alpha,beta,gamma` the radii of `A*,B*,C*`, `|alpha-beta| < gamma < alpha+beta`. If `iint 1_A(y)1_B(x-y)1_C(x)dxdy = iint 1_{A*}(y)1_{B*}(x-y)1_{C*}(x)dxdy`, then up to null sets
 `A = a+alpha D`, `B = b+beta D`, `C = a+b+gamma D` with a centred ellipsoid `D` and vectors `a,b`.

**Step 0.** Finiteness and continuity of `Phi = F_2*...*F_l`, homogeneous of degree `-k_1`: as in Lemma 2 (only the bounds `|F_i| <= C|x|^{-n+k_i}` and continuity were used). Replacing `f_i` by `f_i+e` and letting `e -> 0` (monotone convergence on the left, uniform convergence on the right) we may assume
`f_i > 0`. Then `f_i = rho_{K_i}^{n-k_i}` for an origin-symmetric star body `K_i`, `F_i(x) = ||x||_{K_i}^{-(n-k_i)}`, and `||f_i||_{L^{n/(n-k_i)}(sigma)} = (|K_i|/kappa_n)^{(n-k_i)/n}`, since `|K_i| = kappa_n int rho_{K_i}^nd sigma`.

**Step 1 (fixing the scale).** Let `g(s) = 1` on `[0,1]`, `g(s) = 2-s` on `[1,2]`, `g = 0` on `[2,infty)`; `G(x) = g(||x||_{K_1})`, `c_g = int_0^infty g(s)s^{n-k_1-1}ds`. In polar coordinates, with `s = r/rho_{K_1}(theta)`,

(4.1) `J := int_{R^n}G Phi dx = int_S Phi(theta)int_0^infty g(r/rho_{K_1}(theta))r^{n-k_1-1}dr d theta = c_g int_S f_1Phi d theta`,

and by Tonelli `J = int G(x_2+...+x_l)prod_{i>=2}F_i(x_i)dx_2...dx_l`.

**Step 2 (rearrangement).** Let `B_i` be the centred ball with `|B_i| = |K_i|`. The superlevel sets of `F_i` are `{||x||_{K_i} < t^{-1/(n-k_i)}}`: **dilates of the one body `K_i`**, of volume `t^{-n/(n-k_i)}|K_i|`. Hence `F_i*(x) = ||x||_{B_i}^{-(n-k_i)}`, and `G*(x) = g(||x||_{B_1})`. By (R) `J <= J*`, the same
integral for `G*,F_i*`. By (4.1) for balls `J* = c_g int_S f_1^0(F_2* * ... * F_l*)d theta` with the constants `f_i^0 = rho_{B_i}^{n-k_i} = ||f_i||_{L^{n/(n-k_i)}(sigma)}`, and by Lemma 2 for constant functions `int_S 1 (|.|^{-n+k_2}*...*|.|^{-n+k_l})d sigma = prod_ilambda(k_i)`. This is (2.3).

**Step 3 (equality).** Let all `f_i > 0` and let (2.3) be an equality, i.e. `J = J* < infty`. Put `U = F_3*...*F_l` (`= F_3` if `l = 3`), a positive even function, continuous on `R^n\{0}` and homogeneous of degree `-mu`, `mu = k_1+k_2` in `(0,n)`. So `{U > t} = t^{-1/mu}int M` for an origin-symmetric star body `M`. We have
`J = iint G(x)F_2(x-y)U(y)dxdy` and

(4.2) `J <= J_1 := iint G*(x)F_2*(x-y)U*(y)dxdy <= J*`.

The first inequality is Riesz's. For the second: `W(y) = int G*(x)F_2*(x-y)dx` is the convolution of two symmetric decreasing functions, hence symmetric decreasing, and tends to 0 at infinity; so `W = int_0^infty 1_{B(t)}dt` with centred balls `B(t)` of finite volume, and it suffices to show
`int_BU* <= int_BF_3* * ... * F_l*` for every centred ball `B`. The volume `|{U > t}| = t^{-n/mu}|M|` takes all positive values; choose `t` with `|{U > t}| = |B|` and let `E = {U > t}`. Then `int_BU* = int_EU = int 1_E(F_3*...*F_l) <= int 1_B(F_3* * ... * F_l*)` by (R).

So `J = J_1 < infty`. By the layer cake representation `J = int_0^1int_0^inftyint_0^infty R(s,t,tau)ds dt dtau`, `R(s,t,tau) = iint 1_{G>s}(x)1_{F_2>t}(x-y)1_{U>tau}(y)dxdy`, and `J_1` is the same integral with the rearranged sets. Riesz's inequality holds for each `(s,t,tau)`, hence it is an equality for almost every `(s,t,tau)`.
Here `{G > s} = a int K_1`, `a = 2-s`; `{F_2 > t} = b int K_2`, `b = t^{-1/(n-k_2)}`; `{U > tau} = c int M`, `c = tau^{-1/mu}`. The map `(s,t,tau) -> (a,b,c)` is a diffeomorphism of `(0,1)x(0,infty)^2` onto `(1,2)x(0,infty)^2`, so there is equality in Riesz's inequality for almost every `(a,b,c)` in the latter set. The set of
`(a,b,c)` for which the three radii satisfy the strict triangle inequalities is open and non-empty (take `a = 3/2` and `b,c` such that the three radii agree). Choose a point of this set where equality holds. By (B), up to null sets, `aK_1 = v_1+gamma D` and `bK_2 = v_2+beta D` with a centred ellipsoid `D`. As
`K_1 = -K_1`, comparing centroids gives `v_1 = 0`, similarly `v_2 = 0`; two star bodies which agree up to a null set are equal, since their radial functions are continuous. So `K_1`, `K_2` are dilates of `D`.

The left side of (2.3) is symmetric in the indices: for smooth `f_i` this is (3.1), and the general case follows by uniform approximation (dominated convergence as in Lemma 2). So the conclusion holds for each pair `(K_1,K_i)`, and all `K_i` are dilates of the ellipsoid `K_1`.

Conversely, let `K_i = r_iAB_2^n`, `A` in `GL(n)`. By homogeneity we may take `r_i = 1`. By (4.1) and the change of variables `x_i = Ax_i'`, `int_S f_1Phi d theta` is `|det A|^{l-1}` times its value for `B_2^n`, and the right side of (2.3) is multiplied by `prod_i|det A|^{(n-k_i)/n} = |det A|^{l-1}`. For balls (2.3) is an equality. []

---

## 5. Proof of Theorem 1 and Corollary 2

*Theorem 1(a).* Let `f_i = rho_{K_i}^{n-k_i}` and `f_i^e` as in Lemma 3, `F_i^e = (f_i^e)_{[k_i]}`. By Lemma 2 `int_S prod_iT_{k_i}f_i^e d sigma = int_S f_1^e(F_2^e*...*F_l^e)d sigma`. Let `e -> 0`: by Lemma 3 on the left, by uniform convergence and dominated convergence on the right,

(5.1) `prod_i((n-k_i)/k_i) int_S prod_irho_{L_i}^{k_i}d sigma = int_S f_1(F_2*...*F_l)d sigma`.

The right side of (2.3) depends only on `|K_1|,...,|K_l|`, and (2.3) is an equality for the balls `B_{K_i}`. So (2.4) and its equality cases follow from Theorem A.

*(b)* Let `n = lk`, `k < n/2`; then `l >= 3`. With `K_i = K` (2.4) reads `int_S rho_{I_kK}^nd sigma <= int_S rho_{I_kB_K}^nd sigma`, which is (2.2), with equality iff `K` is a centred ellipsoid.

*(c)* Let `k' = n-k`, so `k' | n`, `k' < n/2`, and `L = I_kK`. By (2.1) for `H^perp`, `K = I_{k'}L`. By (b) `|K|^{k'} <= C_{n,k'}|L|^{n-k'} = C_{n,k'}|L|^k`, with equality iff `L` is a centred ellipsoid; `C_{n,k}C_{n,k'} = 1` by the case of balls. By the formula for linear maps in Section 3, the k'-intersection body of a centred ellipsoid `E` is a dilate of its
polar `E°`; so `L` is a centred ellipsoid iff `K` is (if `K` is an ellipsoid, `L = I_kK` is a dilate of `K°` by uniqueness). []

*Corollary 2.* Let `r = n-jk >= 1` and apply Theorem 1(a) with `l = j+1 >= 3`, `k_1 = ... = k_j = k`, `k_{j+1} = r`, `K_1 = ... = K_j = K`, and `K_{j+1}` the dilate of `E°` with `I_rK_{j+1} = E`. By linear invariance `|K_{j+1}|` depends only on `|E|`, so `I_rB_{K_{j+1}} = B_E`. Equality holds iff `K` is a dilate of `E°`. []

---

## 6. Proof of Theorem 3

Notation: `p = n/(n-k)`, `p' = n/k`, norms `||.||_q` in `L^q(sigma)`. For `f^e` from Lemma 3 (`f^e > 0`, and `T_kf^e > 0` for small `e`), suppose we know

(6.1) `||T_kf||_{p'} <= rho lambda(k)||f||_p` for all positive even `f` in `C^infty(S)` with `T_kf > 0`.

Letting `e -> 0` and using `int rho_L^nd sigma = |L|/kappa_n`, `int f^pd sigma = |K|/kappa_n`, we get `((n-k)/k)(|I_kK|/kappa_n)^{k/n} <= rho lambda(k)(|K|/kappa_n)^{(n-k)/n}`, and for the ball `B_K` this is an equality with `rho = 1`. Hence

(6.2) `(|I_kK|/|I_kB_K|)^{1/n} <= rho^{1/k}`.

**Part I: `rho^{1/k} <= exp(3k^2/n^2)`.**

*Step 1. Let `m >= 2` be an even integer, `s = n/m`, `z = s+i tau`. For every even complex valued `f` in `C^infty(S)`: `||T_zf||_m <= lambda(s)||f||_{n/(n-s)}`.* For even `f` we have `\overline{T_zf} = T_{\bar z}\bar f`. So `|T_zf|^m = (T_zf)^{m/2}(T_{\bar z}\bar f)^{m/2}`, a product of `m` factors whose exponents
`z,...,z,\bar z,...,\bar z` add up to `ms = n`. By Lemma 2 and the triangle inequality `int|T_zf|^md sigma <= int_S|f|(|F|*...*|F|)d sigma` with `m-1` factors `|F|(x) = |x|^{-n+s}|f(x/|x|)|`. For `m >= 4` Theorem A, applied to the continuous function `|f| >= 0`, bounds this by `lambda(s)^m||f||^m_{n/(n-s)}`. For
`m = 2` it equals `int|f|^2d sigma`, and `lambda(n/2) = 1`.

*Step 2 (interpolation).* Let `m >= 2` be the even integer with `m <= n/k < m+2`, `s_0 = n/m`, `s_1 = n/(m+2)`, `k = (1-t)s_0+ts_1`, `0 <= t < 1`. *Claim: (6.1) holds with `rho = lambda(s_0)^{1-t}lambda(s_1)^t/lambda(k)`.* Let `f,g` in `C^infty(S)` be positive and even with `||f||_p = ||g||_p = 1`. For `0 <= Re w <= 1` put `z(w) = (1-w)s_0+ws_1`,
`alpha(w) = (n-z(w))/(n-k)`, `u_w = f^{alpha(w)}`, `v_w = g^{alpha(w)}`, `A(w) = int_S(T_{z(w)}u_w)v_wd sigma`; so `A(t) = int(T_kf)g d sigma`.
`A` is continuous on the closed strip, holomorphic inside, and `|A(w)| <= C(1+|w|)^C`: fix `gamma_1` in `C_c^infty(0,infty)` with integral 1 and let `G_w(x) = |x|^{z(w)-n+1}gamma_1(|x|)u_w(x/|x|)`, which represents `u_w` with exponent `z(w)` in the sense of Lemma 1(a). All `x`-derivatives of `G_w` up to order `n+1` are
bounded by a power of `1+|w|` (`f` is smooth and bounded above and below, `Re z(w)` and `Re alpha(w)` are bounded), are supported in a fixed annulus and depend holomorphically on `w`. So `|\hat G_w(xi)| <= C(1+|w|)^C(1+|xi|)^{-n-1}`, and `T_{z(w)}u_w(theta) = int_0^infty\hat G_w(r theta)r^{z(w)-1}dr` has the stated properties, since
`0 < s_1 <= Re z(w) <= s_0 <= n/2`.
On `Re w = 0` we have `Re alpha(w) = (n-s_0)/(n-k)`, so `|u_w|^{n/(n-s_0)} = f^p` and `||u_w||_{n/(n-s_0)} = 1`, likewise for `v_w`; by Hoelder (`s_0/n+(n-s_0)/n = 1`) and Step 1, `|A(w)| <= lambda(s_0)`. On `Re w = 1` in the same way `|A(w)| <= lambda(s_1)`, by Step 1 with `m+2`. By the three lines theorem
`|A(t)| <= lambda(s_0)^{1-t}lambda(s_1)^t`. If `T_kf > 0`, take `g` proportional to `(T_kf)^{p'-1}`. This gives the claim (`T_kf` is smooth: derivatives of `h` in Lemma 1(b) can be taken under the integral).

*Step 3 (size of the loss).* `u(s) = log lambda(s)` satisfies on `[s_1,s_0]`: `u''(s) = (1/4)[psi'(s/2)-psi'((n-s)/2)] <= (1/4)psi'(s_1/2) <= (1/4)(2/s_1+4/s_1^2)`, because `psi'(x) = sum_{i>=0}(x+i)^{-2}` is positive, decreasing and at most `1/x+1/x^2`. The error of linear interpolation is at most `(1/2)(s_0-k)(k-s_1)max u''`, and
`(s_0-k)(k-s_1) <= (s_0-s_1)^2/4 = n^2/(m^2(m+2)^2)`. So `log rho <= (1/8)(n^2/(m^2(m+2)^2))(2(m+2)/n+4(m+2)^2/n^2) = n/(4m^2(m+2))+1/(2m^2)`. As `k > n/(m+2)` and `m+2 <= 2m`, `(1/k)log rho <= 1/(4m^2)+(m+2)/(2nm^2) <= 1/(4m^2)+1/(nm)`. Finally `m >= n/(2k)`: if `n/k >= 4` then `m > n/k-2 >= n/(2k)`; if `2 < n/k < 4` then
`m = 2 > n/(2k)`. Hence `(1/k)log rho <= k^2/n^2+2k/n^2 <= 3k^2/n^2`.

**Part II: `rho^{1/k} <= exp(C log n/k)`.** Constants `C` below are absolute.

*Polar coordinates.* If `P >= 0` is homogeneous of degree `-(d_1+d_2)` on `R^{d_1}xR^{d_2}`, points `(y,z)`, then

(6.3) `int_{S^{d_1+d_2-1}}P d theta = int_{S^{d_1-1}}int_{R^{d_2}}P(e,z)dzde`,

and the same with the roles of `y,z` exchanged. *Proof:* if `nu > 0` is homogeneous of degree 1, `int_{1<nu(x)<2}P dx = int_S P(theta)int_{1<r nu(theta)<2}dr/r d theta = log 2 int_S P`. Take `nu(x) = |y|`; then the left side is `int_1^2 r^{d_1-1}int_{S^{d_1-1}}int P(re,z)dzde dr = int_1^2 r^{d_1-1-(d_1+d_2)+d_2}dr int int P(e,w)dwde`. []

*Two classical inequalities*, `1 < p <= 2`, `p' = p/(p-1)`: Beckner's sharp Hausdorff-Young inequality [Bec75] `||\hat a||_{L^{p'}(R^d)} <= A_p^d||a||_{L^p(R^d)}`, `A_p = (p^{1/p}p'^{-1/p'})^{1/2}`; and the Hardy-Littlewood-Paley inequality on the line

(6.4) `int_R |r|^{p-2}|\hat phi(r)|^pdr <= (C/(p-1))||phi||_{L^p(R)}^p`.

(Proof of (6.4) with this constant: the operator `phi -> r\hat phi(r)` is of type (2,2) with norm 1 with respect to the measure `d mu = r^{-2}dr` and of weak type (1,1), `mu{|r\hat phi| > t} <= mu{|r| > t/||phi||_1} = 2||phi||_1/t`. The proof of the Marcinkiewicz theorem gives the constant `2^pp(2/(p-1)+1/(2-p))`, which is at most `C/(p-1)` for `p <= 3/2`; for
`3/2 <= p <= 2` use Riesz-Thorin between `3/2` and `2`.)

Let `f` in `C^infty(S)` be positive and even, `F = f_{[k]}`, `x = (y,z)` in `R^{n-1}xR`, and for `e` in `S^{n-2}` let `phi_e(w) = F(e,w)`, `w` in `R`. This function is smooth, `|phi_e^{(j)}(w)| <= C_j(1+|w|)^{-(n-k)-j}` uniformly in `e`, and `n-k > 1`; so `\hat phi_e` is bounded, continuous and rapidly decreasing, uniformly in `e`. By homogeneity the Fourier transform of `F(y,.)` at
`zeta != 0` is `a(y,zeta) = |y|^{-(n-k-1)}\hat phi_{y/|y|}(|y|zeta)`, which is integrable in `y` in `R^{n-1}`, locally uniformly in `zeta != 0`. By Fubini (tested against products `phi_1(eta)phi_2(zeta)`, `phi_2` supported away from 0, and continuity) `\hat F(eta,zeta) = int_{R^{n-1}}a(y,zeta)e^{-2 pi i y.eta}dy` for `zeta != 0`. By (6.3), Beckner's inequality in `R^{n-1}`, polar coordinates and `(n-k)p = n`,

`int_S|T_kf|^{p'}d theta = 2int_{R^{n-1}}|\hat F(eta,1)|^{p'}deta <= 2A_p^{(n-1)p'}( int_{R^{n-1}}|a(y,1)|^pdy )^{p'/p}`,
`int_{R^{n-1}}|a(y,1)|^pdy = int_{S^{n-2}}int_0^infty r^{n-2-(n-k-1)p}|\hat phi_e(r)|^pdr de = int_{S^{n-2}}int_0^infty r^{p-2}|\hat phi_e(r)|^pdr de <= (C/(p-1))(1/2)int_{S^{n-2}}||phi_e||_p^pde = (C/(p-1))(1/2)int_S f^pd theta`

(`phi_e` is real, so `|\hat phi_e|` is even; for `n = 2` the sphere `S^0` carries counting measure). Therefore `||T_kf||_{L^{p'}(d theta)} <= 2^{1/p'-1/p}A_p^{n-1}(C/(p-1))^{1/p}||f||_{L^p(d theta)}`. For `f = 1` the quotient of the two norms is `lambda(k)|S|^{1/p'-1/p}`, and with `|S| = 2pi^{n/2}/Gamma(n/2)`, `1/p'-1/p = 2k/n-1`,
`lambda(k)|S|^{1/p'-1/p} = 2^{1/p'-1/p}Gamma(k/2)Gamma(n/2)^{1-2k/n}/Gamma((n-k)/2)` (the powers of `pi` cancel). So (6.1) holds with

`rho = A_p^{n-1}(C/(p-1))^{1/p} Gamma((n-k)/2)/( Gamma(k/2)Gamma(n/2)^{1-2k/n} )`.

By Stirling's formula `log Gamma(x) = (x-1/2)log x-x+(1/2)log 2pi+mu(x)`, `0 < mu(x) < 1/(12x)`. In `log[Gamma((n-k)/2)/(Gamma(k/2)Gamma(n/2)^{1-2k/n})]` the terms `x log x-x` give `(n/2)[(1/p)log(1/p)-(1/p')log(1/p')] = -n log A_p`; the terms `-(1/2)log x` give
`(1/2)log(k/(n-k))+(1/2)(1-2k/n)log(n/2) <= (1/2)log n`; the terms `(1/2)log 2pi` give `-(1/2)(1-2k/n)log 2pi <= 0`; and the terms `mu` give at most `1/(6(n-k)) <= 1`. Since `A_p^2 >= p'^{-1/p'} >= e^{-1/e}` and `p-1 = k/(n-k) >= k/n`, we get `rho <= C(n/k)n^{1/2} <= Cn^{3/2}`, hence `rho^{1/k} <= exp(C log n/k)` (`n >= 3`).

**Conclusion.** Parts I, II and (6.2) give (2.5). For `k <= n^{2/3}(log n)^{1/3}` the first term is at most `3(log n/n)^{2/3}`; for larger `k` the second is at most `C(log n/n)^{2/3}`. For `k < n/2` the first term is less than `3/4`. []

*Remark.* For a fixed ratio `q = n/k` Part II says more: `|I_kK|/|I_kB_K| <= rho^{n/k} <= (Cq n^{1/2})^q`, polynomial in `n`. For fixed `k` Part I gives `|I_kK| <= exp(3k^2/n)|I_kB_K|`, so for `k = o(n^{1/2})` the inequality is asymptotically sharp for the volume itself.

---

## 7. Proof of Theorem 4

Let `n = 2N`, `0 < k < N`, `p = 2N/(2N-k) = n/(n-k)`, `p' = 2N/k`. We use Lieb's theorem [Lie83, Theorem 3.1; LL01, Theorem 4.3], in the form: for nonzero real `phi` in `L^p(R^N)`

(7.1) `int_{R^N}|xi|^{k-N}|\hat phi(xi)|^2dxi = c_{N,k}iint phi(w)phi(w')|w-w'|^{-k}dwdw' <= Lambda_{N,k}||phi||_{L^p(R^N)}^2`, `c_{N,k} = pi^{N/2-k}Gamma(k/2)/Gamma((N-k)/2)`,

with the sharp constant `Lambda_{N,k}`; equality for positive `phi` holds iff `phi(w) = C(c^2+|w-a|^2)^{-(2N-k)/2}`, `C,c > 0`, `a` in `R^N`.

**Step 1 (a bilinear identity).** For continuous even `f,g` on `S^{2N-1}` let `F = f_{[k]}`, `Gamma = g_{[k]}` (degree `-(2N-k)`), and for unit vectors `e,zeta` in `R^N`: `phi_e(w) = F(e,w)`, `chi_zeta(eta) = Gamma(eta,zeta)`, functions on `R^N`. By (6.3)

(7.2) `int_{S^{N-1}}||phi_e||_p^pde = int_{S^{2N-1}}|f|^pd theta`, `int_{S^{N-1}}||chi_zeta||_p^pdzeta = int_{S^{2N-1}}|g|^pd theta`.

Put `B(f,g) = int_{S^{N-1}}int_{S^{N-1}}int_0^infty r^{k-1}\hat phi_e(r zeta)\hat chi_zeta(re)dr de dzeta`. By the Cauchy-Schwarz inequality, polar coordinates in `R^N` and (7.1)

(7.3) `|B(f,g)| <= ( int_e int_{R^N}|xi|^{k-N}|\hat phi_e|^2dxi de )^{1/2}( int_zeta int_{R^N}|xi|^{k-N}|\hat chi_zeta|^2dxi dzeta )^{1/2} <= Lambda_{N,k}( int||phi_e||_p^2de )^{1/2}( int||chi_zeta||_p^2dzeta )^{1/2}`.

In particular `B` is well defined (the integral is absolutely convergent) and continuous with respect to uniform convergence of `f` and `g`: if `|f_j-f| <= e` on `S`, then `|phi^j_e(w)-phi_e(w)| <= e(1+|w|^2)^{-(2N-k)/2}`, a function with finite `L^p(R^N)` norm.
*For smooth `f`: `int_{S^{2N-1}}(T_kf)g d theta = B(f,g)`.* By continuity of both sides we may assume that `g` is smooth. As in Section 6, Part II (with `R^NxR^N` in place of `R^{n-1}xR`; `2N-k > N`), for `|zeta| = 1` the function `\hat F(.,zeta)` is the Fourier transform of the integrable function
`a_zeta(y) = |y|^{-(N-k)}\hat phi_{y/|y|}(|y|zeta)` on `R^N`. Since `chi_zeta` is integrable, `int_{R^N}\hat F(eta,zeta)chi_zeta(eta)deta = int_{R^N}a_zeta\hat chi_zeta dy = int_{S^{N-1}}int_0^infty r^{k-1}\hat phi_e(r zeta)\hat chi_zeta(re)dr de`. Integrate over `zeta` and use (6.3) for the function `\hat F Gamma` of degree
`-2N` (it is absolutely integrable over the sphere).

**Step 2 (the inequality).** Let `K` be as in Theorem 4, `L = I_kK`, `f = rho_K^{n-k}`, `h = ((n-k)/k)rho_L^k`, `g = h^{p'-1}`: positive, continuous, even. By Lemma 3 there are smooth `G`-invariant `f^e -> f` with `T_kf^e -> h`, uniformly. Since `T_k` commutes with orthogonal maps, `h` and `g` are `G`-invariant, and by Step 1

(7.4) `int_S h g d theta = B(f,g)`.

For `(g_1,g_2)` in `G`: `||phi_{g_1e}||_p^p = int F(g_1e,z)^pdz = int F(g_1e,g_2z)^pdz = ||phi_e||_p^p`. The first projection of `G` is transitive on `S^{N-1}`, so `||phi_e||_p` does not depend on `e`; similarly `||chi_zeta||_p` does not depend on `zeta`, by transitivity of the second projection. With (7.2), for `q = 2/p` and `M = |S^{N-1}|`,
`int||phi_e||_p^2de = M^{1-q}(int_S f^pd theta)^q`, and the same for `chi`. Hence by (7.3)

(7.5) `int_S hg d theta <= Lambda_{N,k}M^{1-q}( int_S f^pd theta )^{1/p}( int_S g^pd theta )^{1/p}`.

For `f = g = 1` we have `phi_e(w) = chi_e(w) = (1+|w|^2)^{-(2N-k)/2}`, a radial extremal function of (7.1), so both inequalities in (7.3) are equalities and (7.5) is an equality with `h = T_k1 = lambda(k)`. So the constant in (7.5) is the one of `f = g = 1`, and in terms of `sigma` (7.5) reads `int hg d sigma <= lambda(k)||f||_p||g||_p`. As
`g = h^{p'-1}`, this gives `||h||_{p'} <= lambda(k)||f||_p`, which is (2.2), as in (6.1), (6.2) with `rho = 1`.

**Step 3 (equality).** Let equality hold in (2.2). Then (7.3) is a chain of equalities for `f` and `g = h^{p'-1}`. Equality in (7.1) must hold for almost every `e` and almost every `zeta`:
`phi_e(w) = C_e(c_e^2+|w-a_e|^2)^{-(2N-k)/2}`, `chi_zeta(eta) = D_zeta(d_zeta^2+|eta-b_zeta|^2)^{-(2N-k)/2}`. Let `m(r)` be the Fourier transform of `(1+|w|^2)^{-(2N-k)/2}` on `R^N` at points with `|xi| = r`; writing this function as an average of Gaussians, `m(r) = const int_0^infty t^{(N-k)/2-1}e^{-t-pi^2r^2/t}dt`, which is finite, positive and strictly
decreasing on `[0,infty)`. Then `\hat phi_e(r zeta) = C_ec_e^{-(N-k)}e^{-2 pi i r a_e.zeta}m(c_er)` and `\hat chi_zeta(re) = D_zeta d_zeta^{-(N-k)}e^{-2 pi i r b_zeta.e}m(d_zeta r)`. Equality in the Cauchy-Schwarz inequality gives a constant `q_0` with `\hat phi_e(r zeta) = q_0\overline{\hat chi_zeta(re)}` for almost every `(e,zeta,r)`; for almost every `(e,zeta)` this
holds for all `r > 0` by continuity. Letting `r -> 0`: `C_ec_e^{-(N-k)} = q_0D_zeta d_zeta^{-(N-k)}`. Taking absolute values: `m(c_er) = m(d_zeta r)`, so `c_e = d_zeta`. Finally `e^{-2 pi i r(a_e.zeta+b_zeta.e)} = 1` for all `r > 0`, so `a_e.zeta = -b_zeta.e`. Hence `c_e = c` and `C_e = C'` are constant almost everywhere, and choosing `N` linearly independent
vectors `zeta_i` for which the relation holds for almost every `e` we see that `a_e = Ae` for almost every `e` with a fixed matrix `A`. By homogeneity and continuity of `F`, `F(y,z) = C'(c^2|y|^2+|z-Ay|^2)^{-(2N-k)/2}` everywhere, i.e. `||(y,z)||_K^2 = C''(c^2|y|^2+|z-Ay|^2)`: `K` is a centred ellipsoid. Conversely, centred ellipsoids give
equality by linear invariance (formula for linear maps in Section 3). []

*Remark (class (i): existence).* If `F(y,z)` depends only on `|y|,|z|`, all `phi_e` are the same radial function `phi`, and Step 1 gives `\hat F(eta,zeta) = c_{N,k}int|eta-w|^{-k}phi(w)dw` for `|zeta| = 1`, because `\hat phi(|y|zeta) = \hat phi(y)`. So `T_kf >= 0` for `f >= 0`, and it follows (approximating by polynomials in `|z|^2` on `S`) that every star body in class (i) has a
k-intersection body for every `k < N`. In this class the conjectured inequality is literally Lieb's inequality for radial functions on `R^{n/2}` with kernel `|w|^{-k}`.

---

## 8. A reduction for even n (Proposition 5) and what stays open

For `0 < k < N` and positive smooth `chi` on `R^N` with `|d^a chi| <= C_a(1+|w|)^{-(2N-k)-|a|}` let `R_chi(e) = int_0^infty r^{k-1}|\hat chi(re)|^2dr`, `e` in `S^{N-1}`. Consider the statement

(M)_{N,k}: `||R_chi||_{L^{N/k}(S^{N-1})} <= D||chi||_{L^{2N/(2N-k)}(R^N)}^2`, `D` the constant for which there is equality for `chi(w) = (1+|w|^2)^{-(2N-k)/2}`.

(Lieb's inequality (7.1) is the weaker statement with the `L^1(S^{N-1})` norm of `R_chi`; (M) is invariant under affine maps of `R^N`.) Let (S)_{n,k} denote: `||(T_k^{(n)}f)_+||_{L^{n/k}(sigma)} <= lambda_n(k)||f||_{L^{n/(n-k)}(sigma)}` for all positive even smooth `f`. By Lemma 3, (S)_{n,k} implies (2.2).

**Proposition 5.** (a) (M)_{N,k} implies (S)_{2N,k}. (b) (S)_{N,k} implies (M)_{N,k}. Hence (S)_{N,k} implies (S)_{2N,k}.

*Proof.* (a) Let `f,g` be positive, even, smooth on `S^{2N-1}`, notation of Section 7, `X(e,zeta) = (int r^{k-1}|\hat phi_e(r zeta)|^2dr)^{1/2}`, `Y(e,zeta) = (int r^{k-1}|\hat chi_zeta(re)|^2dr)^{1/2}`. By Step 1 and Cauchy-Schwarz in `r`, `int(T_kf)g d theta <= iint XY de dzeta`. By (M), with `p' = 2N/k`,
`||X(e,.)||_{L^{p'}(dzeta)} <= D'||phi_e||_p` and `||Y(.,zeta)||_{L^{p'}(de)} <= D'||chi_zeta||_p`. By Hoelder and by Minkowski's inequality (`p <= p'`)
`iint XY <= ||X||_{L^p_eL^{p'}_zeta}||Y||_{L^{p'}_eL^p_zeta} <= ||X||_{L^p_eL^{p'}_zeta}||Y||_{L^p_zeta L^{p'}_e} <= D'^2(int||phi_e||_p^pde)^{1/p}(int||chi_zeta||_p^pdzeta)^{1/p}`, and by (7.2) this is a constant times `||f||_p||g||_p`. For `f = g = 1` all steps are equalities. So `int(T_kf)g d sigma <= lambda_{2N}(k)||f||_p||g||_p` for all positive `g`, which is (S)_{2N,k}.
(b) Let `V = v_{[k]}` (in `R^N`), `v` positive, even, smooth on `S^{N-1}`. In polar coordinates `int_{S^{N-1}}R_chi v = int_{R^N}V|\hat chi|^2`, and `R_chi` is even and continuous, so by duality it suffices to bound this by `const ||v||_{L^{N/(N-k)}}||chi||_{2N/(2N-k)}^2` for all such `v`, with equality for `v = 1`, `chi = chi_0 = (1+|w|^2)^{-(2N-k)/2}`. The
Fourier transform of `V` is a function `Q` of degree `-k` with `Q|_{S^{N-1}} = T_k^{(N)}v`, and `int V|\hat chi|^2 = iint chi(w)chi(w')Q(w-w')dwdw'`. (For Schwartz functions `chi` this is Parseval's formula for `V` and `chi*chi(-.)`; for `chi` as above take `chi_R(w) = chi(w)eta(w/R)` with a cut-off `eta`: the right sides converge by dominated convergence, since `|Q| <= C|w|^{-k}` and
`iint chi chi'|w-w'|^{-k} < infty`, and `int V|\hat chi_R-\hat chi|^2 <= C iint|chi_R-chi||chi_R-chi|'|w-w'|^{-k} -> 0` by (7.1).) As `chi > 0`, the double integral is at most `iint chi(w)chi(w')Q_+(w-w')dwdw'`. The superlevel sets of `Q_+` are dilates of one set, so `Q_+*(w) = ||(T_kv)_+||_{L^{N/k}(sigma)}|w|^{-k}`. By Riesz's inequality, (S)_{N,k} and Lieb's
inequality (7.1), the integral is at most `lambda_N(k)||v||_{L^{N/(N-k)}(sigma)} iint chi*(w)chi*(w')|w-w'|^{-k}dwdw' <= const ||v|| ||chi||^2`, and all steps are equalities for `v = 1`, `chi = chi_0`. (The combination of Riesz's and Lieb's inequalities for anisotropic kernels is the affine HLS inequality of Haddad and Ludwig [HL22, Theorem 1].) []

*Addition to (b).* **(M)_{N,k} holds whenever `N/k = l` is an integer, `l >= 2`.** For `chi >= 0` in `C_c^infty(R^N)` the function `A = chi*chi(-.)` is even, nonnegative and in `C_c^infty(R^N)`, `\hat A = |\hat chi|^2`, and the computation in Lemma 1(b) is valid for `G = A` (only `N-k > 0` and `k > 0` are used). So `R_chi = T_k^{(N)}M_chi` with the smooth even function
`M_chi(theta) = int_0^infty t^{N-k-1}A(t theta)dt >= 0`. Since `R_chi >= 0`, Lemma 2 and Theorem A (for `l = 2`: Parseval) give, for even and odd `l`, `||R_chi||_{L^l(sigma)} <= lambda_N(k)||M_chi||_{L^{N/(N-k)}(sigma)}`, and `||M_chi||_{L^{N/(N-k)}} <= const||chi||_{2N/(2N-k)}^2` is the inequality of Haddad and Ludwig (Riesz and Lieb as in (b)); all are equalities for `chi_0` (approximate). General `chi`: approximation in
`L^{2N/(2N-k)}` and Fatou's lemma.

*By-product (Fourier mean bodies).* Let `A` be a measurable set of finite measure in `R^N`, `A*` the ball of the same measure, `k = N/l`, `l >= 2` an integer. Then

(8.1) `int_{S^{N-1}} ( int_0^infty r^{k-1}|\hat 1_A(r theta)|^2dr )^l d theta <= int_{S^{N-1}} ( int_0^infty r^{k-1}|\hat 1_{A*}(r theta)|^2dr )^l d theta`.

*Proof.* Let `chi_j = 1_A*eta_j` with a smooth approximate identity (and `1_A` first truncated to a bounded set). As above `||R_{chi_j}||_{L^l(sigma)} <= lambda_N(k)||M_{chi_j}||_{L^{N/(N-k)}(sigma)}`. By duality with `v >= 0`, `||v||_{L^{N/k}(sigma)} = 1`, `int M_{chi}v d sigma = const iint chi(w)chi(w')|w-w'|^{-k}v((w-w')/|w-w'|)dwdw' <= const iint chi*(w)chi*(w')|w-w'|^{-k}dwdw'` by Riesz's inequality (the rearrangement of
`|x|^{-k}v(x/|x|)` is `||v||_{L^{N/k}(sigma)}|x|^{-k}`), with equality for `v = 1` and `chi = chi*`. The last double integral converges for `chi = chi_j` to its value for `1_{A*}` (`chi_j -> 1_A` in `L^{2N/(2N-k)}`, rearrangement is a contraction there, and (7.1)). On the left use Fatou's lemma. For balls all inequalities are equalities (`R_{1_{A*}} = lambda_N(k)M_{1_{A*}}`, constants on the sphere). []
For convex `A` and `k <= 1` this is Theorem 15 of arXiv:2601.20117, where the authors write that they do not know whether the inequality can hold for any exponent `k > 1`; (8.1) shows that it does for all `k = N/l`, for instance `k = 2`, `N >= 4` even.

Consequences of Proposition 5. For `N = 1` (S)_{1,k} is trivial for all real `0 < k < 1` (even functions on `S^0` are constant). So **(S)_{n,k} holds for `n = 2^j`, `j >= 1`, and all real `0 < k < 1`**: a sharp inequality for the bodies `rho(theta)^k = int_K|x.theta|^{-k}dx`, previously known for `n/k` integer [APPS24]. For integer `k` it reduces e.g. `(14,3)` to `(7,3)`.

**What stays open.** The sharp inequality for `k` not dividing `n`. *Smallest missing statement:* for even `n = 2N`: (M)_{N,k} for `N/2 < k < N`, first case `(N,k) = (4,3)` (for bodies in `R^8`); without parity: `||T_2f||_{L^{5/2}(S^4)} <= lambda_5(2)||f||_{L^{5/3}(S^4)}` for `f > 0`, `T_2f > 0`.
*Evidence for:* Theorems 3 and 4; the local theorem of [Yas24]; numerical maximisation in the class of functions of `|y|,|z|` on `R^mxR^{n-m}` for `(n,k) = (5,2),(7,2),(7,3),(8,3),(9,4),(11,5)` always converged to the value of ellipsoids and never exceeded it [numerical].
*Obstruction:* for integer `n/k`, `int rho_L^n` is a multilinear form with positive kernel in `||x||_K^{-n+k}`; for non-integer `n/k` no such formula is available. This is the same difficulty that separates the sharp Hausdorff-Young inequality for even integers `p'` from the general case.
*Ruled out:* interpolation cannot give the sharp constant, because `log lambda` is strictly convex; weights in the Cauchy-Schwarz step of Section 7 (the route of Proposition 5(b)) cannot give (M) for `k > N/2`, because then `T_k^{(N)}` is unbounded from `L^{N/(N-k)}` to `L^{N/k}`.

**Bearing on the sheet.** The conjecture is proved for all pairs with `k | n`. In Yaskin's form [Yas24, Question 1, (6)] with a real parameter `p` in `(0,n/2)`, Lemma 2 and Theorem A answer it affirmatively for `p = n/l`, `l = 4,6,8,...` for all smooth star bodies, and for `p = n/l`, `l` odd, when the Fourier transform of `||x||_K^{-n+p}` is nonnegative (for odd `l` the method controls
`int(T_pf)^l`, not `int|T_pf|^l`). For the original wording of [KPZ11, Question 3] (all `1 <= k <= n-1`): by Theorem 1(c) the inequality is reversed when `k > n/2`, `(n-k) | n`. Before Question 3, [KPZ11] ask whether the convexity of `I_kK` is needed in their bound and whether the bound can be replaced by 1.
Theorem 3 shows that convexity is not needed and replaces the factors `c min{log n, k log k}` ([KPZ11], convex `I_kK`) and `sqrt(n/(2k))` ([Yas24]) by `1+o(1)`. In the first open case `(n,k) = (5,2)` the closed formula of Part I, `rho^{n/k}` with `rho = lambda(5/2)^{3/5}lambda(5/4)^{2/5}/lambda(2)`, gives `|I_2K| <= 1.12 |I_2B_K|`.

---

## 9. Numerical checks (evidence only; scripts in `code_A/`, 1 core)

* `check_identities.py`: `n = 6`, `k = 2`, a non-ellipsoidal bi-radial `f`: (3.1) with `l = 3`: left side 106.0868 (zonal expansion), right side 106.117 +- 0.037 (Monte Carlo). The formula `\hat F(eta,zeta) = c_{3,2}int|eta-w|^{-2}phi(w)dw` of the Remark in Section 7: agreement to 10 digits at four points.
* `check_theorem34.py`: the identity `int(T_kf)g d theta = B(f,g)` for two generic ellipsoids in `R^4`: `k = 1`: 19.374 +- 0.006 against 19.373; `k = 1.5`: 9.772 +- 0.003 against 9.771. It also prints the loss in Theorem 3, Part I, against `3k^2/n^2`.
* `check_M.py`: statement (M)_{N,k} of Section 8 for `N = 2` and `k = 0.8, 1, 1.2, 1.5, 1.8`: the quotient is invariant under affine maps to 6 digits; a power iteration from random starting functions converges to the value of `(1+|w|^2)^{-(2N-k)/2}`. Larger values (up to 1.011) were seen only when the iterates had concentrated on two or three cells of
  the angular grid; the same happens for `k = 0.8`, where (M) is proved, so this is a discretisation effect.
* `check_mixtures.py`: star bodies without symmetry, `||x||_K^{-(n-k)} = sum c_i(x^TA_ix)^{-(n-k)/2}` with 2 to 4 random ellipsoids (then `I_kK` exists and is explicit), 195 random bodies for each of the pairs `(6,2),(8,2),(9,3),(12,4),(5,2),(7,2),(7,3),(8,3)`: the quotient never exceeds 1 beyond the Monte Carlo error (largest
  value 1.0005 +- 0.0004, for bodies close to ellipsoids).
* `check_corollary2.py`: Corollary 2 for `(n,k,j) = (5,2,2),(7,3,2),(7,2,3),(7,2,2),(11,4,2)`, random mixtures of ellipsoids `f` and random ellipsoids `E`: quotient at most 1, equal to 1 (6 digits) in the equality case.
* `check_biradial.py n k m`: `||T_kf||_{n/k}/(lambda(k)||f||_{n/(n-k)})` for 4000 random positive `f` of `|y|,|z|` on `R^mxR^{n-m}`, and for a power iteration that increases the quotient. For `(6,2)`, `(8,2)` and for the non-divisor pairs above: never above 1, limit 1.

---

## 10. Literature

**Read.** [Yas24] = arXiv:2208.03882v1 in full. [KPZ11] = arXiv:1105.2629, Section 6 (Question 3) and the statements of the main theorems. [ANRY23], Section 4 (author's copy). [APPS24] = arXiv:2211.16263v1, Section 2 (Theorem 2.3, Corollary 2.4). Ellmeyer-Hofstaetter, *Complex L_p-intersection bodies*, arXiv:2304.00794v3, Section 1. arXiv:2601.20117v3 (*On the
Fourier mean bodies of a convex body*), Theorems 14, 15, G, Definition 16. [Bur96, Theorem 1] (author's preprint). Abstracts of arXiv:2611.23812, 2611.31815 and of three repository deposits of December 2026 on k-intersection bodies and on Radon transforms on Grassmannians.

**Searched.** arXiv API, abstracts containing "intersection bodies" (newest 60, back to 1999); OpenAlex: works citing [KPZ11] (32) and [ANRY23] (2), searches "k-intersection bodies Busemann intersection inequality", "generalization of Busemann intersection inequality", "k-intersection body volume inequality Riesz rearrangement"; three web searches (the question with the authors' names;
"k-intersection body" with "rearrangement"; "sharp Hausdorff-Young, homogeneous functions, sphere"). Full-text search for "k-intersection" in arXiv:2510.26381, 2611.31815, 2611.23812, 2607.09412, 2611.34157, 2612.18950, 2504.06172, 2404.05630, 2304.00794, 2601.20117. The review of the published version of [Yas24] mentions only the local theorem and the weaker global inequality. The lists of the 4 works citing [Yas24] could not be opened (rate limits of two indexes). No statement of Theorems 1, 3, 4 was found.

**Close results and credit.**
 - [APPS24, Theorem 2.3]: for `-1 < p < 0` with `n/|p|` an integer, the volume of the body `rho(theta)^{|p|} = int_K|x.theta|^{-|p|}dx` is maximal for balls. In our notation: `k = |p|` in `(0,1)`, `n/k` integer. There `T_k` has the locally integrable positive kernel `const|x.theta|^{-k}`, and the integrality is used, as here, to write the volume as a multilinear integral. Integers `k >= 2`, for which
   `T_k` is not given by an absolutely convergent kernel, are not treated. That a power of the section function can be linearised goes back to Busemann (`k = 1`). New here: the convolution form (3.1), whose kernel is positive for every `k`, and the observation that the level sets of `||x||_K^{-n+k}` are dilates of `K`, so that Riesz's inequality applies directly.
 - For `S^1`-invariant bodies in `C^m`, `k = 2`, Theorem 1 is contained in a complex Busemann inequality; compare arXiv:2304.00794. Theorem 1 needs no symmetry.
 - Affine HLS inequality [HL22]: same rearrangement step as in Proposition 5(b). It does not cover (M) for `k > N/2`.
 - Tools: [BLL74], [Bur96], Stein's interpolation method, [Bec75], [Lie83].

**Verdict.** Theorem A; Theorem 1 for `k >= 2`; Corollary 2; Theorem 3; Theorem 4 for `k >= 2`; Proposition 5; (8.1) for `k > 1`: NEW AS FAR AS WE CAN TELL. Theorem 1 for `k = 1` is Busemann's inequality [Bus53] (KNOWN; the proof seems to be new).

---

## 11. Steps an auditor should attack hardest

1. Lemma 2: `\hat Phi = prod\hat F_i` for homogeneous, non-integrable factors; all partial sums `a_2+...+a_j` must be `< n`.
2. Theorem A, Step 2: `F_i* = ||.||_{B_i}^{-(n-k_i)}` (level sets are dilates of `K_i`, no convexity) and `G* = g(||.||_{B_1})`.
3. Theorem A, Step 3: the sandwich (4.2) and the choice of `(a,b,c)` in Burchard's range.
4. Lemma 3: passage from the geometric definition to `T_k` for merely continuous radial functions.
5. Theorem 3, Part I, Step 1 (complex exponents, `|F|` has degree `-n+s`) and Step 2 (growth of `A(w)`); Part II: exponent count `n-2-(n-k-1)p = p-2`, the constant in (6.4), and the Stirling computation.
6. Theorem 4: (7.3)-(7.5); the use of transitivity for **both** projections (for `K` and for `g`, which lives on the dual side); the constant determined from `f = g = 1`.
7. Equality in Theorem 4 (Step 3): from almost every `(e,zeta)` to `a_e = Ae`.

Weakest step (dependence on quoted results): the equality cases, which rest on Burchard's theorem (Theorem 1) and on the equality case of Lieb's theorem (Theorem 4). The inequality in Theorem 1 needs only the Brascamp-Lieb-Luttinger (iterated Riesz) inequality.

---

## 12. Proposed sheet text

Line "Our progress" in the header: `\textbf{Our progress:} claimed, audit pending: the conjecture is proved for all star bodies when $k$ divides $n$; partial results for all $k<n/2$.`

```latex
\section{Our progress}
\textbf{Claimed, audit pending.} Throughout, $K\subset\R^n$ is an origin-symmetric star body for which $I_kK$ exists, and $B_K$ is the
centred ball with $\mathrm{vol}_n(B_K)=\mathrm{vol}_n(K)$, so the conjecture reads $\mathrm{vol}_n(I_kK)\le\mathrm{vol}_n(I_kB_K)$.
\begin{enumerate}
\item[(1)] \textbf{The conjecture holds when $k$ divides $n$, $1\le k<n/2$}, for all $K$, with equality only for centred ellipsoids
(new for $k\ge2$: for example $k=2$ and every even $n\ge6$). More generally, if $k_1+\dots+k_l=n$, $l\ge3$, and $L_i=I_{k_i}K_i$ exist, then
$\int_{S^{n-1}}\prod_i\rho_{L_i}^{k_i}$ is at most its value for balls $B_{K_i}$. For $n/2<k<n$ with $(n-k)\mid n$ the reversed inequality holds.
\item[(2)] For all $1\le k<n/2$ and all integers $j\ge2$ with $jk<n$, $\int_{S^{n-1}}\rho_{I_kK}^{jk}$ is at most its value for $B_K$.
\item[(3)] \textbf{Asymptotic answer for all $k$.} There is an absolute constant $C$ such that for all $n\ge3$, $1\le k<n/2$
\[
\Bigl(\frac{\mathrm{vol}_n(I_kK)}{\mathrm{vol}_n(I_kB_K)}\Bigr)^{1/n}\le\exp\Bigl(\min\Bigl\{\frac{3k^2}{n^2},\frac{C\log n}{k}\Bigr\}\Bigr)
\le\exp\Bigl(C'\bigl(\tfrac{\log n}{n}\bigr)^{2/3}\Bigr).
\]
No convexity is needed; the previous bounds were $c\min\{\log n,k\log k\}$ for convex $I_kK$ \cite{KPZ11} and $\sqrt{n/(2k)}$ \cite{Yas24}.
\item[(4)] \textbf{Even $n=2N$, all $1\le k<N$.} The conjecture, with equality cases, holds if $K$ is invariant under a group
$G\subset O(N)\times O(N)$ acting on $\R^N\times\R^N$ whose two projections to $O(N)$ act transitively on $S^{N-1}$; for example if $\|(y,z)\|_K$
depends only on $|y|,|z|,y\cdot z$, or if $K\subset\mathbb H^2=\R^8$ is invariant under right multiplication by unit quaternions (then $k=3$ is allowed).
\end{enumerate}
\textbf{Proof of (1) in brief.} Let $F=\|\cdot\|_K^{-n+k}$, $n=lk$. Then $\rho_{I_kK}^k=\frac{k}{n-k}\widehat F$ on $S^{n-1}$ (Fourier transform with
$e^{-2\pi i x\cdot\xi}$), so $n\,\mathrm{vol}_n(I_kK)=(\frac{k}{n-k})^l\int_{S^{n-1}}\widehat F^{\,l}$. Writing $G=g(\|\cdot\|_K)$ with a decreasing $g$ of
compact support, Parseval's formula and homogeneity give
\[
\int_{S^{n-1}}\widehat F^{\,l}\,d\theta=c_g^{-1}\int_{\R^n}G\,(\underbrace{F*\dots*F}_{l-1})\,dx ,
\]
an absolutely convergent multilinear integral with positive kernel (all partial convolutions have negative degree because $jk<n$ for $j<l$). The level sets
of $F$ and $G$ are dilates of $K$, so their symmetric decreasing rearrangements are the corresponding functions of $B_K$, and the
Brascamp--Lieb--Luttinger inequality \cite{BLL74} gives the result; the equality cases follow from Burchard's theorem \cite{Bur96}. (2) is the
mixed version with one body an ellipsoid. (3) combines Stein interpolation between the exponents $n/m$, $m$ even, with Beckner's sharp
Hausdorff--Young inequality \cite{Bec75} on $\R^{n-1}$ and the Hardy--Littlewood--Paley inequality on $\R$. (4) uses the bilinear identity
\[
\int_{S^{2N-1}}\widehat F\,\Gamma\,d\theta=\int_{S^{N-1}}\!\int_{S^{N-1}}\!\int_0^\infty r^{k-1}\,\widehat{F(e,\cdot)}(r\zeta)\,\widehat{\Gamma(\cdot,\zeta)}(re)\,dr\,de\,d\zeta
\]
for functions of degree $-(2N-k)$, the Cauchy--Schwarz inequality and Lieb's sharp Hardy--Littlewood--Sobolev inequality on $\R^N$ with kernel
$|w|^{-k}$ \cite{Lie83}.

\textbf{Novelty and credit.} For $k=1$, (1) is Busemann's inequality. For the bodies $\rho(\theta)^{q}=\int_K|x\cdot\theta|^{-q}dx$, $0<q<1$, the analogue of (1)
with $n/q$ an integer is due to Adamczak, Paouris, Pivovarov and Simanjuntak \cite{APPS24}. We found no earlier result for integers $k\ge2$ beyond
those listed in Section~\ref{sec:prev} (searches: arXiv, OpenAlex, works citing \cite{KPZ11}).

\textbf{What remains.} The sharp inequality for $k\nmid n$; the first open case is $n=5$, $k=2$. For even $n=2N$ it would follow from the affine invariant
inequality
\[
\Bigl\|\int_0^\infty r^{k-1}|\widehat\chi(r\,\cdot)|^2dr\Bigr\|_{L^{N/k}(S^{N-1})}\le D_{N,k}\,\|\chi\|^2_{L^{2N/(2N-k)}(\R^N)}\qquad(N/2<k<N),
\]
with equality for $\chi=(1+|w|^2)^{-(2N-k)/2}$. Numerical experiments for bodies depending only on $|y|,|z|$ are consistent with the conjecture.
```

Bibliography entries to add (data checked on Crossref; APPS24 has no volume number there yet):

```latex
\bibitem[APPS24]{APPS24} R.~Adamczak, G.~Paouris, P.~Pivovarov, P.~Simanjuntak, \emph{From intersection bodies to dual centroid bodies: a
stochastic approach to isoperimetry}, J. Eur. Math. Soc. (2024), DOI 10.4171/jems/1570; arXiv:2211.16263.
\bibitem[Bec75]{Bec75} W.~Beckner, \emph{Inequalities in Fourier analysis}, Ann. of Math. (2) \textbf{102} (1975), no.~1, 159--182, DOI
10.2307/1970980.
\bibitem[BLL74]{BLL74} H.~J.~Brascamp, E.~H.~Lieb, J.~M.~Luttinger, \emph{A general rearrangement inequality for multiple integrals}, J. Funct.
Anal. \textbf{17} (1974), no.~2, 227--237, DOI 10.1016/0022-1236(74)90013-5.
\bibitem[Bur96]{Bur96} A.~Burchard, \emph{Cases of equality in the Riesz rearrangement inequality}, Ann. of Math. (2) \textbf{143} (1996), no.~3,
499--527, DOI 10.2307/2118534.
\bibitem[Lie83]{Lie83} E.~H.~Lieb, \emph{Sharp constants in the Hardy--Littlewood--Sobolev and related inequalities}, Ann. of Math. (2)
\textbf{118} (1983), no.~2, 349--374, DOI 10.2307/2007032.
```

Other references used in this report: [Kol05] A. Koldobsky, *Fourier Analysis in Convex Geometry*, Math. Surveys Monogr. 116, Amer. Math. Soc., 2005. [LL01] E. H. Lieb, M. Loss, *Analysis*, 2nd ed., Grad. Stud. Math. 14, Amer. Math. Soc., 2001. [HL22] J. Haddad, M. Ludwig, *Affine
Hardy-Littlewood-Sobolev inequalities*, arXiv:2212.12194. [ANRY23], [Bus53], [KPZ11], [Yas24]: as on the sheet.

---

Last change: 13:44 PT.
