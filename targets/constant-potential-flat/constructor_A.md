Curated by Paata Ivanisvili

# AD-regular reflectionless measures of codimension one are flat (N051, N052(b))

Constructor A, target `constant-potential-flat`. Started 21 December 2026, 21:26 PT; mathematics found 22:10–22:40 PT; this file written from 22:45 PT.

**Status: PROVED (complete proof below; not yet audited).** Every `(d-1)`-Ahlfors–David regular measure on `R^d` that is reflectionless for the `(d-1)`-Riesz transform is `c H^{d-1}` on a hyperplane. This answers N051 for `n = d-1` and N052(b) (Jaye–Nazarov, Question 1.2(b)) for `s = d-1`. In every codimension: if one blow-down of an AD-regular reflectionless measure is close to a plane, the measure is flat. Without lower regularity: if the potential attains its infimum on the support, the measure is flat. Not claimed: the case `2 <= n <= d-2` in general, and measures without a lower mass bound in codimension one. The proof uses only classical potential theory; in particular it does not use the theorem of Nazarov, Tolsa and Volberg, nor the regularity theory of Cheng and Wang.

## 1. Claims

Definitions as in `blind_statements_A.md`; they are repeated here. `1 <= n < d` are integers, `K(x) = x/|x|^{n+1}`, `B(x,r)` is the **closed** ball, `B_r = B(0,r)`. Measures are positive Borel measures, finite on bounded sets, `G = supp mu` (the support is always called `G`).
- `mu` is *n-AD-regular* with constants `c_0, C_0`: `c_0 r^n <= mu(B(x,r)) <= C_0 r^n` for all `x in G`, `r > 0`. Then `mu(B(x,r)) <= 2^n C_0 r^n` for all `x in R^d`.
- For real Lipschitz `f` with compact support, `int f dmu = 0`, `supp f` in `B_{N/2}`:

  (1.1) `<R(f mu),1> = (1/2) iint_{|x|,|y|<N} K(x-y)(f(y)-f(x)) dmu dmu + int_{|x|>=N} int [K(x-y)-K(x)] f(y) dmu(y) dmu(x)`.

  `mu` is *reflectionless* if this vector is `0` for all such `f`. (This is the definition of Jaye–Nazarov 2019, Section 2.3, written out: for `f, phi in Lip_0`, `iint K(x-y) (1/2)[f(y)phi(x) - phi(y)f(x)]` with `phi -> 1`; the terms with `|x|<N<=|y|` and `|y|<N<=|x|` are equal by antisymmetry, and `K(x)` may be subtracted because `int f = 0`. In particular the value does not depend on `N`.)
- `mu` is *flat*: `mu = c H^n|_L`, `L` an affine `n`-plane, `c > 0`.
- `E(x,r) = inf_P ( r^{-n-2} int_{B(x,r)} dist(y,P)^2 dmu(y) )^{1/2}`, infimum over affine `n`-planes. Trivial facts: `E(x,r) <= C_0^{1/2}` for `x in G` (take `P` through `x`), and `E(x,r) <= (R/r)^{(n+2)/2} E(z,R)` if `B(x,r)` is contained in `B(z,R)`.
- `R(n,c_0,C_0)`: the class of `n`-AD-regular reflectionless measures on `R^d` with constants `c_0,C_0`.
- For `n = d-1`: `w_d = H^{d-1}(S^{d-1})`; a *stationary potential* is a pair `(mu,u)`, `u` Lipschitz on `R^d`, `Delta u = w_d mu`, and

  (S) `int T[u] : DX dx = 0` for all `X in C_c^1(R^d;R^d)`, `T[u] = 2 grad u (x) grad u - |grad u|^2 I`, `T : DX = sum T_ij d_i X_j`.

**Theorem 1.** Let `d >= 2` and let `mu` be `(d-1)`-AD-regular and reflectionless in `R^d`. Then `mu` is flat.

**Theorem 2.** For `1 <= n < d` and `0 < c_0 <= C_0` there is `eps = eps(d,n,c_0,C_0) > 0` such that every `mu in R(n,c_0,C_0)` with `liminf_{R->infty} E(x_0,R) < eps` for one `x_0 in G` is flat.

**Theorem 3.** Let `(mu,u)` be a stationary potential in `R^d`, `d >= 2`, `mu != 0`. If `u(x) >= u(x_0)` for some `x_0 in G` and all `x in G`, then `u(x) = c + m|x.e - a|` with `m > 0`, `|e| = 1`, and `mu = (2m/w_d) H^{d-1}|_{x.e = a}`. In particular this holds if `u` is constant on `G`.

**Proposition 4.** If `n = d-1` and `mu in R(d-1,c_0,C_0)`, there is a Lipschitz `u`, unique up to an additive constant, such that `(mu,u)` is a stationary potential. Its Lipschitz constant is at most `C(d,c_0,C_0)`.

Conventions. `C, c > 0` denote constants that depend only on `d, n, c_0, C_0`; they may change from line to line. `mu_k -> mu` means weak convergence (test functions in `C_c`). `alpha = 1/2` is the only exponent used for the decay.

**Claim ledger.** Theorems 1, 2, 3 and Proposition 4: [proved]. The tools: Lemmas 2.1–2.6 (potential theory, contact points, measures on a plane) [proved]; Lemma 3.2 (decay of the flatness) [proved]; Lemma 4.1 (local structure) [proved]; Lemma 5.1 (maximal slope) [proved]. No numerical and no conditional claim is used.

## 2. Preliminaries

**2.0. Elementary facts.** If `mu(B(x,r)) <= C r^n` for all `x,r`, then for `b > 0`
`int_{|y-x|>=r} |y-x|^{-n-b} dmu(y) <= C_b r^{-b}` and `int_{|y-x|<r} |y-x|^{-n+b} dmu(y) <= C_b r^b` (dyadic annuli).
*Scaling:* `mu_{x,r}(A) = r^{-n} mu(x + rA)`. If `mu in R(n,c_0,C_0)`, then `mu_{x,r} in R(n,c_0,C_0)`, and `E_{mu_{x,r}}(y,s) = E_mu(x+ry,rs)`.

**Lemma 2.1 (compactness).** Let `mu_k in R(n,c_0,C_0)` and `G_k cap B_1` nonempty. Then a subsequence converges weakly to some `mu in R(n,c_0,C_0)`; limits of points `x_k in G_k` lie in `G`, and every `x in G` is a limit of points `x_k in G_k`.

*Proof.* The masses of bounded sets are bounded, so a subsequence converges weakly. If `x_k in G_k`, `x_k -> x`, then `mu(B(x,r)) >= limsup mu_k(B(x_k, r-|x-x_k|)) >= c_0 r^n`; so `x in G` and the lower bound holds at `x`. If `x in G`, then `mu_k(B(x,s)) > 0` for every `s > 0` and large `k`, so `x` is a limit of points of `G_k`; and `mu(B(x,r)) <= liminf mu_k(int B(x,r+s)) <= C_0 (r+2s)^n` for every `s > 0`. As `G_k cap B_1` is nonempty, `mu != 0`.
Reflectionless: let `f` be admissible for `mu`. Take a Lipschitz `g` with compact support and `int g dmu = 1`, and `f_k = f - a_k g`, `a_k = int f dmu_k / int g dmu_k -> 0`. Then `int f_k dmu_k = 0`. In (1.1) for `mu_k, f_k` the second term is at most `C_{f,g} N^{-1}`. In the first term the kernel `K(x-y)(f_k(y)-f_k(x))` is continuous off the diagonal and at most `C|x-y|^{1-n}`, so the part `|x-y| < s` contributes at most `C_N s`, uniformly in `k`. Hence, for all `N` with `mu({|x|=N}) = 0`, the first term for `mu_k, f_k` converges to the first term for `mu, f`, which is therefore at most `C N^{-1}` in modulus. Let `N -> infty`. QED

**2.1. The codimension-one potential: proof of Proposition 4.** Let `n = d-1`, so `K(x) = x/|x|^d = grad g(x)`, with `g(x) = -|x|^{2-d}/(d-2)` (`log|x|` if `d = 2`), `Delta g = w_d delta_0`. Let `mu in R(d-1,c_0,C_0)`. Put
`u_0(x) = int [ g(x-y) - 1_{|y|>=1} ( g(y) - K(y).x ) ] dmu(y)`.
For `|y| >= max(1,2|x|)` the bracket is `O(|x|^2 |y|^{-d})`, and `|g(x-y)|` is locally uniformly integrable; so `u_0` is continuous, `Delta u_0 = w_d mu`, and `grad u_0(x) = int [K(x-y) + 1_{|y|>=1}K(y)] dmu(y)`. For `|x| < R` this is at most `C_R + C log^+(1/dist(x,G))`, and `|{x in B_R : dist(x,G) < t}| <= C_R t` (cover `G cap B_{R+1}` by `C_R t^{-(d-1)}` balls of radius `t`). So `grad u_0 in L^p_loc` for all `p < infty`.

*A linear functional.* Let `X in C_c^1(R^d;R^d)`, `supp X` in `B_{N/2}`, `N >= 2`, `mu({|y|=N}) = 0`, and
`P(X) = (1/2) iint_{|x|,|y|<N} K(x-y).(X(x)-X(y)) dmu dmu + int F_N(x).X(x) dmu(x)`, `F_N(x) = int_{|y|>=N}[K(x-y)+K(y)]dmu(y) + int_{1<=|y|<N}K(y)dmu(y)`.
Let `u_e = u_0 * rho_e`, `mu_e = mu * rho_e` with a standard mollifier. Since `d_i T_ij[v] = 2 Delta v d_j v` for smooth `v`,
`int T[u_e] : DX = -2 w_d int grad u_e . X dmu_e`.
Here `grad u_e(x) = int_{|y|<N} K(x-y) dmu_e(y) + F_N(x) + o(1)` uniformly on `supp X`. Antisymmetrize the double integral; the kernel `K(x-y).(X(x)-X(y))` is at most `C|x-y|^{2-d}`, uniformly integrable near the diagonal with respect to `mu_e x mu_e`. So the right side tends to `-2 w_d P(X)`. As `grad u_e -> grad u_0` in `L^2_loc`:
(2.1) `int T[u_0] : DX = -2 w_d P(X)`.
If `X = f e`, `e` constant, `f in C_c^1`, `int f dmu = 0`, then the constant terms drop out and `P(fe) = -e.<R(f mu),1> = 0`, because `K(x-y)+K(y) = -[K(y-x)-K(y)]`. Hence there is a vector `A` with `P(X) = int A.X dmu` for all `X in C_c^1` (take `g_1 in C_c^1`, `int g_1 dmu = 1`, `A_i = P(g_1 e_i)`). Put `u(x) = u_0(x) - A.x`. The same computation for `u_e - A.x` gives `int T[u] : DX = -2 w_d (P(X) - int A.X dmu) = 0`, which is (S).

*The Lipschitz bound.* Let `x not in G`, `t = dist(x,G) = |x-x_0|`, `x_0 in G`. Let `0 <= theta <= zeta <= 1` be `C^1` functions, `theta = 1` on `B(x_0,t)`, `supp theta` in `B(x_0,2t)`, `zeta = 1` on `B(x_0,4t)`, `supp zeta` in `B(x_0,8t)`, gradients at most `C/t`. Let `m = int theta dmu >= c_0 t^{d-1}`. Take `N` large. Since `P(theta e_i) = A_i m`, the vector `m grad u(x) = m grad u_0(x) - m A` equals
`int theta(z) dmu(z) int zeta(y) K(x-y) dmu(y) - (1/2) iint K(z-y)[theta(z)zeta(y) - theta(y)zeta(z)] dmu dmu + iint theta(z)(1-zeta(y))[K(x-y)-K(z-y)] dmu(y) dmu(z)`;
the terms with `K(y)` cancel. (The splitting `1 = zeta + (1-zeta)` in the double integral of `P` is legitimate: on the support of `theta(z)(1-zeta(y))` one has `|z-y| >= 2t`.) The three terms are at most: `m t^{1-d} C t^{d-1}`; `C t^{-1} iint_{B(x_0,8t)^2} |z-y|^{2-d} <= C t^{d-1}`; `C m t int_{|y-x_0|>=4t}|y-x_0|^{-d}dmu <= Cm`. So `|grad u(x)| <= C`. As `|G| = 0` and `grad u in L^2_loc`, `u` is Lipschitz.

*Uniqueness.* If `(mu,u)` and `(mu,u')` are stationary potentials, then `u'-u` is harmonic and Lipschitz, so `u' = u + b.x + const`. The divergence of `T[u+b.x] - T[u] = 2(grad u (x) b + b (x) grad u) - 2(b.grad u)I + const` is `2b Delta u = 2 w_d b mu`. So `int b.X dmu = 0` for all `X`, and `b = 0`. QED (Proposition 4)

*Scaling:* `u_{x,r}(y) = (u(x+ry)-u(x))/r` is the potential of `mu_{x,r}` with value `0` at `0` and the same Lipschitz constant.

**Lemma 2.2 (limits of potentials).** Let `(mu_k,u_k)` be stationary potentials with Lipschitz constants at most `Lambda` and `u_k(0)` bounded. Then along a subsequence `u_k -> u` locally uniformly, `mu_k -> mu` weakly, `grad u_k -> grad u` in `L^2_loc`, and `(mu,u)` is a stationary potential with Lipschitz constant at most `Lambda`. If `mu_k in R(d-1,c_0,C_0)` and `G_k cap B_1` is nonempty, then also `mu in R(d-1,c_0,C_0)`, and `grad u_k -> grad u` locally uniformly on `R^d minus G`.

*Proof.* `mu_k(B_R) <= C Lambda R^{d-1}` (test `Delta u_k` with a cut-off). Arzelà–Ascoli gives `u` and `mu`, `Delta u = w_d mu`. For `eta in C_c^infty`: `int eta|grad u_k|^2 = - int u_k grad eta.grad u_k - w_d int eta u_k dmu_k`, and the right side converges to the same expression for `u`, which is `int eta|grad u|^2`. With weak convergence of `grad u_k` this gives strong convergence in `L^2_loc`, and (S) passes to the limit. The last statement is Lemma 2.1 (points of a compact subset of `R^d minus G` have distance at least `c` from `G_k` for large `k`) and interior estimates for harmonic functions. QED

**Lemma 2.3 (points touched by a ball of the complement).** Let `n = d-1`, `mu in R(d-1,c_0,C_0)`. Let `|z - x_0| = t > 0`, `x_0 in G`, and let the open ball `{|y-z| < t}` be disjoint from `G`. Put `e = (x_0-z)/t`. Then
`lim_{r->0} r^{-d} int_{B(x_0,r)} |(y-x_0).e| dmu(y) = 0`, and `lim_{r->0} E(x_0,r) = 0`.

*Proof.* Let `x_0 = 0`, `z = -te`, `v(y) = y.e`. For `y in G`: `|y+te| >= t`, so `v(y) >= -|y|^2/(2t)`. For `0 < r <= t` let `z_r = -re`. The open ball about `z_r` with radius `r` lies in the open ball about `z`, so `|y+re| >= r` for `y in G`; also `|y+re| >= |y|-r`. Hence `|y+re| >= |y|/2` for `y in G`.
Let `u` be the potential. By Proposition 4, `|grad u(z_r) - grad u(z_t)| <= C`, and off `G`, `grad u(z_r)-grad u(z_t) = int [K(z_r-y)-K(z_t-y)] dmu(y)`. The part `|y| >= t` of this integral is at most `C`: for `|y| >= 4t` the bracket is at most `C t |y|^{-d}`, for `t <= |y| < 4t` both terms are at most `C|y|^{1-d}`. The part `|y| < t` of the second term is at most `C`, since `|y+te| >= t`. The `e`-component of `K(z_r-y)` is `-(r+v(y))|y+re|^{-d}`. So
`int_{|y|<t} (r+v(y)) |y+re|^{-d} dmu(y) <= C` for all `0 < r <= t`.
Write `v = v^+ - v^-`, `v^-(y) <= |y|^2/(2t)`. For `|y| >= 2r`, `|y+re| <= 2|y|`. So
`2^{-d} int_{2r<=|y|<t} v^+ |y|^{-d} dmu <= C + 2^d int_{|y|<t} |y|^2/(2t) |y|^{-d} dmu <= C`.
Let `r -> 0`: `int_{|y|<t}|v||y|^{-d}dmu < infty`. Therefore `r^{-d} int_{B_r}|v|dmu <= int_{B_r}|v||y|^{-d}dmu -> 0`. Finally `E(0,r)^2 <= r^{-n-2} int_{B_r} v^2 dmu <= r^{-n-1} int_{B_r}|v| dmu` and `n+1 = d`. QED

**Lemma 2.4 (measures on a hyperplane).** Let `n = d-1`, `mu in R(d-1,c_0,C_0)` and `G` contained in the hyperplane `L = {x_d = 0}`. Then `mu = c H^{d-1}|_L`, and every potential of `mu` is `const + m|x_d|` with `m = w_d c/2`.

*Proof.* By AD-regularity `mu = h H^{d-1}|_G` with `c <= h <= C`.
(i) `G = L`. Otherwise take `z in L minus G`, `t = dist(z,G)`, `x_0 in G` with `|x_0-z| = t`; the open ball about `z` with radius `t` is disjoint from `G`. By Lemma 2.3, `r^{-d}int_{B(x_0,r)}|(y-x_0).e|dmu -> 0` with a unit vector `e` parallel to `L`. But for a small constant `s`, the strip `{y in L cap B(x_0,r) : |(y-x_0).e| <= sr}` has `mu`-measure at most `C s r^{d-1} <= (c_0/2) r^{d-1}`, so the integral is at least `s r (c_0/2) r^{d-1}`. Contradiction.
(ii) `h` is constant. Let `u` be a potential, `u*(x',x_d) = u(x',-x_d)`. Then `(mu,u*)` is a stationary potential, so `u* = u + const` by uniqueness, and the constant is `0` (put `x_d = 0`). So `u` is even in `x_d`. In `{x_d > 0}` the functions `d_i u` are bounded and harmonic; let `u_i^+` be their boundary values on `L` (they exist a.e. as vertical limits, and `d_i u` is the Poisson integral of `u_i^+`). Since `u` is even, `w_d mu = 2 u_d^+ H^{d-1}|_L`, so `u_d^+ = w_d h/2 >= c > 0` a.e. Let `X in C_c^1`, `X_d = 0`, `X` even in `x_d`. Then
`0 = int T[u]:DX = 2 lim_{s->0} int_{x_d>s} T[u]:DX = -2 lim_{s->0} int_{x_d=s} sum_{j<d} 2 u_d u_j X_j dx' = -4 int_L sum_{j<d} u_d^+ u_j^+ X_j dx'`.
So `u_d^+ u_j^+ = 0`, `u_j^+ = 0` a.e., and `d_j u = 0` in `{x_d > 0}` for `j < d`. So `u` is a harmonic function of `x_d` alone there: `u = const + m x_d`. QED

**Corollary 2.5 (measures on an n-plane, every n).** Let `1 <= n < d`, `mu in R(n,c_0,C_0)` and `G` contained in an affine `n`-plane `L`. Then `mu = c H^n|_L`.

*Proof.* The class and the claim are translation and rotation invariant, so let `L = R^n x {0}`. The definitions of AD-regularity and of `<R(f mu),1>` involve only points of `G` and the kernel `x/|x|^{n+1}` on `L`. So `mu`, regarded as a measure on `R^{n+1}` supported in `R^n x {0}`, is `n`-AD-regular and reflectionless in `R^{n+1}`. Lemma 2.4 with `n+1` in place of `d` applies. (Every Lipschitz function on `R^n x {0}` with compact support is the restriction of such a function on `R^d` and on `R^{n+1}`.) QED

**Lemma 2.6 (one good scale gives a good start).** Let `mu in R(n,c_0,C_0)`, `0 < s <= 1`, and let `J = J(s) in N` be such that `2^{J/2} >= C_0^{1/2}/s`. If `x_0 in G` and `E(x_0,2^k r) <= s` for `0 <= k <= J`, then `E(x_0,2^k r) <= s 2^{k/2}` for all `k >= 0`. In particular this holds with `r = 2^{-J}R` if `E(x_0,R) <= 2^{-J(n+2)/2} s`.

*Proof.* For `k > J`, `E(x_0,2^k r) <= C_0^{1/2} <= s 2^{J/2}`. For the last statement, `E(x_0,2^k 2^{-J}R) <= 2^{(J-k)(n+2)/2}E(x_0,R)`. QED

## 3. Decay of the flatness, in every codimension

**Lemma 3.1 (energy estimate).** Let `mu in R(n,c_0,C_0)`, `0 in G`, let `v(x) = x.e + b`, `|e| = 1`, and suppose `int_{B_q} v^2 dmu <= s^2 q^{n+3}` for all `q >= 1`. For `R >= 1` let `theta(x) = theta_R(x)` be Lipschitz with constant `1/R`, `theta = 1` on `B_R`, `theta = 0` off `B_{2R}`, `0 <= theta <= 1`. Let `a = int theta^2 v dmu / int theta^2 dmu`, `w = v - a`. Then
`iint |theta(x)w(x)-theta(y)w(y)|^2 |x-y|^{-n-1} dmu(x)dmu(y) <= C_R s^2`.

*Proof.* `|a| <= C_R s`, so `int_{B_q}w^2dmu <= C_R s^2 q^{n+3}` for `q >= 1`. The function `f = theta^2 w` is Lipschitz with compact support and `int f dmu = 0`. Take the `e`-component of `<R(f mu),1> = 0` with `N = 4R`. As `K(x-y).e = (w(x)-w(y))|x-y|^{-n-1}`, and as multiples of functions of `x` alone may be added in the second integral, we get with `k(x,y) = |x-y|^{-n-1}`:
(3.1) `(1/2) iint_{|x|,|y|<4R}(w(x)-w(y))(f(x)-f(y))k = int_{|x|>=4R} int { w(x)[ |x-y|^{-n-1}-|x|^{-n-1} ] - w(y)|x-y|^{-n-1} } f(y) dmu(y) dmu(x)`.
The last term on the right is `-int int theta(y)^2 w(y)^2 |x-y|^{-n-1} <= 0`. The first is at most
`C int_{|x|>=4R}|w(x)||x|^{-n-2}dmu(x) . int |y| theta^2|w| dmu(y) <= C_R s^2`,
because by Cauchy–Schwarz the annulus `|x| ~ 2^jR` contributes at most `C_R 2^{-j(n+2)} 2^{jn/2} s 2^{j(n+3)/2} = C_R s 2^{-j/2}`.
On the left use `(A-B)(p^2A - q^2B) = (pA-qB)^2 - AB(p-q)^2`. Since `|theta(x)-theta(y)| <= |x-y|/R`,
`iint_{|x|,|y|<4R}|w(x)w(y)|(theta(x)-theta(y))^2 k <= R^{-2} iint_{|x|,|y|<4R}|w(x)||w(y)||x-y|^{1-n} <= C_R int_{B_{4R}}w^2 <= C_R s^2` (Schur's test and 2.0).
So the double integral of the claim, restricted to `|x|,|y| < 4R`, is at most `C_R s^2`. If `|x| >= 4R`, then only `|y| < 2R` contributes, and `int_{|x|>=4R}|x-y|^{-n-1}dmu(x) <= C/R`; this part is at most `C_R int_{B_{2R}}w^2 <= C_R s^2`. QED

**Lemma 3.2 (decay).** There is `s_0 = s_0(d,n,c_0,C_0) in (0,1)` with the following property. Let `mu in R(n,c_0,C_0)`, `x_0 in G`, `r > 0`, `0 < s <= s_0` and `E(x_0,2^k r) <= s 2^{k/2}` for all `k >= 0`. Then `E(x_0,2^{-j}r) <= s 2^{-j/2}` for all `j >= 0`.

*Proof.* It is enough to prove `E(x_0,r/2) <= 2^{-1/2}s`. Indeed, if the claim holds up to `j`, then with `r_j = 2^{-j}r`, `s_j = 2^{-j/2}s` one has `E(x_0,2^k r_j) <= s_j 2^{k/2}` for all `k >= 0`, and the one-step statement gives the claim for `j+1`.
Suppose the one-step statement fails for every `s_0`. After translation and scaling there are `mu_k in R(n,c_0,C_0)`, `0 in G_k`, `s_k -> 0` with
(3.2) `E_k(0,2^j) <= s_k 2^{j/2}` for all `j >= 0`, `E_k(0,1/2) > 2^{-1/2} s_k`.
Let `P_{k,j}` be a minimizing plane for `E_k(0,2^j)` (it exists: planes that miss `B(0,2^{j+1})` are not competitive if `s_k 2^{j/2} < c`; for other `j` take any plane through `0`). Rotate so that `P_{k,0} = {x'' = b_k}`, `x = (x',x'') in R^n x R^{d-n}`. Put `v_k(x) = x'' - b_k`, a vector of `d-n` affine functions with gradients of length one.

*Step 1.* `int_{B_q} |v_k|^2 dmu_k <= C s_k^2 q^{n+3}` for all `q >= 1`, and `b_k -> 0`.
Let `t_0` be a small constant. (a) Let `s_k 2^{(j+1)/2} <= t_0`, and let `g(y) = dist(y,P_{k,j})^2 + dist(y,P_{k,j+1})^2`; then `int_{B(0,2^j)} g dmu_k <= C s_k^2 2^{j(n+3)}`. The set of points of `B(0,2^j)` where `g > C_1 s_k^2 2^{3j}` has measure at most `(c_0/4)2^{jn}` if `C_1` is large. For an affine subspace `Q` of dimension at most `n-1` the set of points of `B(0,2^j)` with distance at most `c_1 2^j` from `Q` is covered by `C c_1^{-(n-1)}` balls of radius `C c_1 2^j`, so it has measure at most `C c_1 2^{jn} <= (c_0/4)2^{jn}` if `c_1` is small. So one can choose successively `y_0,...,y_n in G_k cap B(0,2^j)` with `g(y_i) <= C_1 s_k^2 2^{3j}` and `dist(y_i, aff(y_0,...,y_{i-1})) >= c_1 2^j`. Their projections `z_i` to `P_{k,j+1}` satisfy `|z_i-y_i| <= C s_k 2^{3j/2} <= C t_0 2^j`; for small `t_0` they are still affinely independent with constants of the same kind. Every `y in P_{k,j+1} cap B(0,q)`, `q >= 2^j`, is `sum l_i z_i` with `sum l_i = 1`, `|l_i| <= C q 2^{-j}`. The map `y -> y - proj_{P_{k,j}}y` is affine and at most `C s_k 2^{3j/2}` in length at the points `z_i`. Hence
`dist(y,P_{k,j}) <= C s_k 2^{j/2} q` for `y in P_{k,j+1} cap B(0,q)`, `q >= 2^j`.
(b) Let `y in B(0,2^m)`, `s_k 2^{m/2} <= t_0`. Project `y` to `P_{k,m}`, the result to `P_{k,m-1}`, and so on down to `P_{k,0}`. All these points stay in `B(0,C 2^m)`, because the total displacement after the first step is at most `C sum_{j<m} s_k 2^{j/2} 2^m <= C t_0 2^m`, and `dist(0,P_{k,m}) <= 2^m` for small `t_0` (else `E_k(0,2^m) >= c`). So `|v_k(y)| = dist(y,P_{k,0}) <= dist(y,P_{k,m}) + C s_k 2^{3m/2}`, and `int_{B(0,2^m)}|v_k|^2dmu_k <= C s_k^2 2^{m(n+3)}`.
(c) If `s_k 2^{m/2} > t_0`, then on `B(0,2^m)` `|v_k| <= 2^m + |b_k| <= 2^{m+1} <= 2 t_0^{-1} s_k 2^{3m/2}`, and the bound holds again. Finally, if `|b_k| >= 2q`, `0 < q <= 1`, then `|v_k| >= q` on `B_q`, so `c_0 q^{n+2} <= int_{B_1}|v_k|^2 dmu_k <= s_k^2`. So `b_k -> 0` (and `|b_k| <= 1` in (c)).

*Step 2.* By Lemma 2.1 a subsequence converges weakly to `mu_inf in R(n,c_0,C_0)`, `0 in G_inf`. By Step 1, `int_{B_q}|x''|^2 dmu_inf = 0` for all `q`. So `G_inf` lies in `L = R^n x {0}`, and by Corollary 2.5, `mu_inf = h_0 H^n|_L`, `h_0 > 0`.

*Step 3 (strong compactness).* Put `V_k = v_k/s_k`. For `R >= 1`: `int_{B_R}|V_k|^2dmu_k <= C_R`, and by Lemma 3.1, applied to each component,
(3.3) `iint_{B_R x B_R}|V_k(x)-V_k(y)|^2|x-y|^{-n-1}dmu_k dmu_k <= C_R`.
Let `chi` be a smooth function, `0 <= chi <= 1`, `chi = 1` on `B_{1/2}`, `supp chi` in `B_1`. For `0 < q < 1` let `m_{k,q}(x) = int chi((x-y)/q)dmu_k(y)` and `A_{k,q}(x) = m_{k,q}(x)^{-1} int chi((x-y)/q)V_k(y)dmu_k(y)` where `m_{k,q}(x) > 0`. If `dist(x,G_k) <= q/4`, then `m_{k,q}(x) >= c q^n`. By Cauchy–Schwarz, for `x in G_k`,
`|V_k(x)-A_{k,q}(x)|^2 <= C q^{-n} int_{B(x,q)}|V_k(x)-V_k(y)|^2dmu_k(y) <= C q int_{B(x,q)}|V_k(x)-V_k(y)|^2|x-y|^{-n-1}dmu_k(y)`,
so
(3.4) `int_{B_R}|V_k-A_{k,q}|^2dmu_k <= C_R q`.
For fixed `q` the numerators and denominators of `A_{k,q}` are bounded and equicontinuous on `B_{R+1}`. After passing to a subsequence, for every `q = 1/2,1/4,...` they converge locally uniformly, the denominators to `h_0 int_L chi((x-y)/q)dH^n(y)`, which is positive near `L`. So `A_{k,q} -> A_q` uniformly on `B_R cap {dist(x,L) <= q/8}`, a neighbourhood of `L` that contains `G_k cap B_R` for large `k` (Lemma 2.1), and `A_q` is continuous. By (3.4), `int_{L cap B_R}|A_q-A_{q'}|^2 h_0 dH^n <= C_R(q+q')`. So `A_q -> f` in `L^2_loc(L)` as `q -> 0`. We call `f: R^n -> R^{d-n}` the limit of `V_k`. For every `R`,
(3.5) `limsup_k int_{B_R}|V_k - A_q|^2dmu_k <= C_R q`, `int_{L cap B_R}|A_q-f|^2 <= C_R q`, `int_{B_q}|f|^2dx' <= C q^{n+3}` for `q >= 1`.

*Step 4 (the equation of f).* Let `eta in C_c^infty(R^d)` with `int_L eta dH^n = 0`. Fix `eta_0 in C_c^infty(R^d)` with `int_L eta_0dH^n = 1`, and `eta_k = eta - a_k eta_0`, `a_k = int eta dmu_k/int eta_0dmu_k -> 0`. Then `int eta_k dmu_k = 0`. Take (3.1) with `f, w` replaced by `eta_k` and a component of `v_k` (its derivation used only that the test function is admissible), divide by `s_k`, and let `N` be large instead of `4R`:
`(1/2)iint_{|x|,|y|<N}(V_k(x)-V_k(y))(eta_k(x)-eta_k(y))|x-y|^{-n-1} = int_{|x|>=N}int{V_k(x)[|x-y|^{-n-1}-|x|^{-n-1}]-V_k(y)|x-y|^{-n-1}}eta_k(y)`.
Now `k -> infty`. The part `|x-y| < q` on the left is at most `C_N (3.3)^{1/2} (iint_{|x|,|y|<N,|x-y|<q}|x-y|^{1-n})^{1/2} <= C_N q^{1/2}`. On `|x-y| >= q` the kernel is continuous and bounded, and by (3.5) one may replace `V_k` by a continuous `A_{q'}`, use `mu_k -> h_0H^n|_L`, and then let `q' -> 0`. The part `|x| >= N'` on the right is at most `C N'^{-1/2}` uniformly in `k` (as in Lemma 3.1). So `f` satisfies the same identity on `R^n` with Lebesgue measure. For `eta in C_c^infty(R^n)` with `int eta = 0` put
`Leta(x) = p.v. int_{R^n}(eta(x)-eta(y))|x-y|^{-n-1}dy`; this is a constant multiple of `(-Delta)^{1/2}eta`, it is smooth, and `|Leta(x)| <= C_eta(1+|x|)^{-n-2}` because `int eta = 0`. Symmetrizing the left side and collecting the terms, the identity says
(3.6) `int_{R^n} f . Leta dx = 0` for all `eta in C_c^infty(R^n)` with `int eta = 0`
(absolutely convergent by (3.5): `sum_j 2^{-j(n+2)}2^{jn/2}2^{j(n+3)/2} < infty`).

*Step 5 (Liouville).* `f` is affine. By (3.5) `f` is a tempered distribution. The map `eta -> Leta` is continuous from the space of Schwartz functions with integral `0` to the space with norm `sup(1+|x|)^{n+2}|.|`: for large `|x|` split the integral at `|y| = |x|/2`. Functions in `C_c^infty` with integral `0` are dense in the first space. So (3.6) holds for all Schwartz `eta` with integral `0`. Let `psi` be a Schwartz function whose Fourier transform has compact support in `R^n minus {0}`. Then `psi = Leta` with a Schwartz function `eta`, whose Fourier transform is `const psi^(xi)/|xi|`; it vanishes at `0`. So `int f psi = 0`. Hence the Fourier transform of `f` is supported at `0`, and `f` is a polynomial. By (3.5) its degree is less than `2`.

*Step 6 (end).* Let `P_k = {x'' = b_k + s_k f(x')}`, an `n`-plane. For `x in B_{1/2}`: `dist(x,P_k) <= |x''-b_k-s_kf(x')| = s_k|V_k(x)-f(x')|`. By (3.5), for each `q`,
`limsup_k int_{B_{1/2}}|V_k-f(x')|^2dmu_k <= 2C q + 2 int_{L cap B_{1/2}}|A_q-f|^2h_0dH^n <= C q`
(`A_q - f(x')` is continuous near `L cap B_1`, and `mu_inf` does not charge the boundary of `B_{1/2}`). So `E_k(0,1/2) = o(s_k)`, which contradicts (3.2). QED

## 4. Regular points in codimension one

**Lemma 4.1.** Let `n = d-1`. There are `s_1 in (0,1)` and `c_1 > 0`, depending on `d,c_0,C_0`, such that: if `(mu,u)` is a stationary potential, `mu in R(d-1,c_0,C_0)`, `x_0 in G`, `r > 0` and `E(x_0,2^kr) <= s_1 2^{k/2}` for all `k >= 0`, then on the open ball `B` about `x_0` with radius `c_1 r` there is a harmonic function `h`, not identically zero, with `u = u(x_0)+|h|` on `B` and `G cap B = {x in B : h(x) = 0}`.

*Proof.* Let `r = 1`, `x_0 = 0`, `u(0) = 0`.
(a) *All points near 0.* For `x in G cap B_1`: `E(x,2^k) <= 2^{(n+2)/2}E(0,2^{k+1}) <= C s_1 2^{k/2}`. So if `C s_1 <= s_0`, Lemma 3.2 gives
(4.1) `E(x,q) <= C s_1 q^{1/2}` for all `q > 0`, `x in G cap B_1`.
(b) *Tangent planes.* The comparison of planes in Step 1 of Lemma 3.2, now for the scales `2^{-j}`, shows that the minimizing planes for `E(x,2^{-j})` converge to a hyperplane `P_x`, with unit normal `nu_x`, and `int_{B(x,q)}dist(y,P_x)^2dmu <= C s_1^2 q^{n+3}` for `q <= 1`. If `y in G cap B(x,q/2)` and `t = min(dist(y,P_x),q/2)`, then `c_0(t/2)^n(t/2)^2 <= int_{B(x,q)}dist(.,P_x)^2dmu`. So for small `s_1`
(4.2) `|(y-x).nu_x| + dist(x,P_x) <= omega(q) q` for `y in G cap B(x,q)`, `0 < q <= 1/2`, `omega(q) = C (s_1q^{1/2})^{2/(n+2)}`;
since `dist(x,P_x)` does not depend on `q`, `x in P_x`. For `x,y in G cap B_{1/4}` both `P_x` and `P_y` are close to `G` in `B(x,|x-y|)`, and the same comparison gives `|nu_x - nu_y| <= C s_1|x-y|^{1/2}` for suitable signs.
(c) *Graph.* Choose coordinates with `nu_0 = e_d`, and signs with `nu_x.e_d > 0`. By (4.2) and (b), `|(x-y).e_d| <= t_1|x-y|` for `x,y in G cap B_{1/4}`, where `t_1 -> 0` as `s_1 -> 0`; let `t_1 <= 1/20`. So `G cap B_{1/4}` is the graph of a function `g` with Lipschitz constant at most `1/10` over a compact set `S` in `R^{d-1}`, `0 in S`.
(d) *No holes:* `S` contains the ball `B'_{1/16}` of `R^{d-1}`. Otherwise let `z' in B'_{1/16} minus S`, `t = dist(z',S) <= 1/16`, `x in G cap B_{1/4}` with `|x'-z'| = t`; then `|x| < 1/6`. Let `a' = (z'-x')/t`. Points `y in G` near `x` have `|y'-z'| >= t`, so `(y'-x').a' <= |y'-x'|^2/(2t)`. By (4.2) and Lemma 2.1 every weak limit of the measures `mu_{x,q}`, `q -> 0`, is in `R(d-1,c_0,C_0)`, is supported in the hyperplane orthogonal to `nu_x`, and its support lies in `{y'.a' <= 0}`. By Lemma 2.4 the support is the whole hyperplane, which is a graph over `R^{d-1}`. Contradiction. So, in the cylinder `Q = B'_{1/16} x (-1/8,1/8)`, `G` is the graph of `g: B'_{1/16} -> R`.
(e) *`u = 0` on `G cap Q`.* Let `x in G cap Q`. By (4.2), Lemma 2.2 and Lemma 2.4 every limit of `u_{x,q}`, `q -> 0`, has the form `m|y.nu_x|` (its value at `0` is `0`). So `u(y)-u(x) = o(|y-x|)` for `y in G`, `y -> x`. Hence `x' -> u(x',g(x'))` is differentiable with derivative `0` everywhere on `B'_{1/16}`. It is constant, equal to `u(0) = 0`.
(f) *`u > 0` on `B_{1/40} minus G`* if `s_1` is small. Let `y in B_{1/40} minus G`, `t = dist(y,G) = |y-x|`, `x in G`. Then `x in G cap Q`, `u(x) = 0`. The rescaled pair `(mu_{x,t},u_{x,t})` satisfies `E(0,q) <= C s_1 q^{1/2}` for all `q > 0`, by (4.1) and `t <= 1`. If `s_1 -> 0`, limits of such pairs satisfy `E(0,q) = 0` for all `q`, so their supports lie in hyperplanes, and by Lemma 2.4 they are of the form `m|y.nu|` with `m >= m_0 > 0`, `m_0` depending on `d, c_0`. By compactness (Lemma 2.2), if `s_1` is small enough, there is `nu` with `|u_{x,t}(z)-m|z.nu|| <= m_0/8` on `B_2`, and every point of the hyperplane `nu^perp` in `B_2` has distance at most `1/8` from `G_{x,t}`. The point `z = (y-x)/t` has `|z| = 1` and distance `1` from `G_{x,t}`, so `|z.nu| >= 7/8`, and `u(y) = t u_{x,t}(z) >= t(7/8 - 1/8)m_0 > 0`.
(g) *The harmonic function.* Let `B` be the open ball about `0` with radius `1/40`, `B^+` and `B^-` the parts of `B` above and below the graph. Let `w^+ = u` on `B^+`, `w^+ = 0` elsewhere in `B`, and `w^-` in the same way. By (e) and (f) these are continuous, nonnegative, and harmonic where they are positive, so they are subharmonic in `B`. Let `Delta w^± = sigma^±`; these are measures on `G cap B` and `sigma^+ + sigma^- = w_d mu`. Let `x in G cap B`. By (e), for a sequence `q_i -> 0`, `u_{x,q_i} -> m|y.nu_x|`, so `w^±(x+q_iy)/q_i -> m (y.nu_x)^±`, whose Laplacians are both `m H^{d-1}` on the hyperplane. So `sigma^+(B(x,q_i))/(sigma^+(B(x,q_i))+sigma^-(B(x,q_i))) -> 1/2`. By the differentiation theorem `sigma^+ = (1/2)(sigma^++sigma^-) = sigma^-`. So `h = w^+ - w^-` is harmonic, `u = |h|`, and `{h = 0} = G cap B` by (f). QED

## 5. The case where the maximal slope is attained

**Lemma 5.1.** Let `n = d-1`, let `(mu,u)` be a stationary potential, `mu in R(d-1,c_0,C_0)`, `M = sup_{R^d minus G}|grad u|`. If `|grad u(z_0)| = M` for one `z_0 in R^d minus G`, then `u(y) = c + M|y.e - a|` with `|e| = 1`; in particular `mu` is flat.

*Proof.* `M > 0`, since `mu != 0`. Let `O` be the component of `R^d minus G` that contains `z_0`. In `O`, `Delta|grad u|^2 = 2|D^2u|^2 >= 0`, so `|grad u|^2` is constant in `O` by the maximum principle, `D^2u = 0`, and `u(y) = M y.e + b_0` in `O`, `|e| = 1`. Choose coordinates with `e = e_d`.

*Every nearest point is regular and lies directly below.* Let `z in O`, `t = dist(z,G)`, and let `x_0 in G` with `|z-x_0| = t`. The open ball `B(z)` about `z` with radius `t` lies in `O`. By Lemma 2.3, `E(x_0,q) -> 0` as `q -> 0`. By Lemma 2.6 (with `s = s_1`) the hypothesis of Lemma 4.1 holds at `x_0` for some small `r`. So on a ball `B` about `x_0`: `u = u(x_0)+|h|`, `h` harmonic, `G cap B = {h = 0}`. On the open set `B cap B(z)`, which is nonempty and connected and contains no point of `G`, `h = ±(M y_d + b_0 - u(x_0))`. By unique continuation this holds in `B`. So `G cap B = B cap {y_d = a_0}`, `M a_0 = u(x_0)-b_0`, and `B cap B(z)` lies in `{y_d > a_0}`, because `u - u(x_0) = |h| > 0` there. The ball `B(z)` has `x_0` on its boundary and lies above the hyperplane `{y_d = a_0}` near `x_0`; so `z = x_0 + t e_d`.

*`O` is a half-space.* So for every `z in O` the nearest point of `G` is unique, `x_0 = z - t e_d`. The distance function `t(z)` is then differentiable at `z` with gradient `(z-x_0)/t = e_d`. Since `O` is connected, `t(z) = z_d - a` in `O` with a constant `a`, and `O` lies in `{z_d > a}`. If `z_i in O`, `z_i -> z`, `z_d > a`, then for large `i` the point `z` lies in the open ball about `z_i` with radius `z_{i,d}-a`, which is contained in `O`. So `O` is open and relatively closed in `{z_d > a}`, `O = {z_d > a}`, and `{z_d = a} = dO` is contained in `G`.

*The other side.* Let `x_0 in {z_d = a}`. It is the nearest point of `x_0+e_d in O`, so by the above `h = ±M(y_d-a)` on a ball `B` about `x_0`, and `u = u(x_0)+M|y_d-a|` there. Below the hyperplane, `u = -M y_d + const` in the component `O'` of `R^d minus G` that contains `B cap {y_d < a}`. There `|grad u| = M`, so the preceding steps apply to `O'` with `-e_d` in place of `e_d`: `O' = {z_d < a'}`. As `O'` contains points with `z_d` arbitrarily close to `a` and does not meet `{z_d = a}`, `a' = a`. So `G = {z_d = a}`, and `u = c + M|z_d - a|`. QED

## 6. Proof of Theorem 2

Let `s_0` be as in Lemma 3.2, `J = J(s_0)` as in Lemma 2.6, `eps = 2^{-J(n+2)/2}s_0`. Let `R_i -> infty` with `E(x_0,R_i) < eps`. By Lemma 2.6 the hypothesis of Lemma 3.2 holds with `r = r_i = 2^{-J}R_i`, `s = s_0`. So `E(x_0,2^{-j}r_i) <= s_0 2^{-j/2}` for all `j >= 0`. Fix `q > 0`. For large `i` choose `j` with `q <= 2^{-j}r_i < 2q`. Then `E(x_0,q) <= 2^{(n+2)/2} E(x_0,2^{-j}r_i) <= C s_0 (2q/r_i)^{1/2} -> 0` as `i -> infty`. So `E(x_0,q) = 0` for every `q > 0`, that is, `G cap B(x_0,q)` lies in an `n`-plane for every `q`. Since a set of positive `mu`-measure in `G cap B(x_0,1)` is not contained in a plane of dimension less than `n` (AD-regularity), this plane does not depend on `q >= 1`. So `G` lies in an `n`-plane, and `mu` is flat by Corollary 2.5. QED

## 7. Proof of Theorem 1

Let `mu in R(d-1,c_0,C_0)`, `u` its potential, `M = sup_{R^d minus G}|grad u| in (0,infty)`. Replace `(mu,u)` by `(mu/M,u/M)` and `c_0,C_0` by `c_0/M, C_0/M`. So
(7.1) `sup_{R^d minus G}|grad u| = 1`.
All rescalings `(mu_{x,r},u_{x,r})` have the same property with `<= 1`, belong to the same class, and so do their limits (Lemma 2.2). Let `F_L` be the set of functions `l(y) = c + |y.e - a|`, `|e| = 1`, and
`F(x,r) = inf_{l in F_L} r^{-1} sup_{B(x,r)}|u-l|`, `x in R^d`, `r > 0`.
Since `u - l` has Lipschitz constant at most `2`, `r F(x,r)` is a continuous function of `r`.

**Step 1 (flatness of the support).** There are `C_3, C_4` such that: if `F(x,r) <= t <= 1/C_3` and `x' in G cap B(x,r/8)`, then `E(x',r/8) <= C_4 t`.
Let `sup_{B(x,r)}|u-l| <= 2tr`, `l = c+|y.e-a|` (if `F(x,r) = 0` take any small number in place of `2t`). Let `y in G cap B(x,r/2)` and `q = min(|y.e-a|,r/2) > 0`. On `B(y,q)` the function `l` is affine. With a cut-off `eta` (`eta = 1` on `B(y,q/2)`, `supp eta` in the open ball, `|D^2eta| <= C q^{-2}`): `c_0(q/2)^{d-1} <= int eta dmu = w_d^{-1} int u Delta eta = w_d^{-1} int (u-l)Delta eta <= C q^{d-2} t r`. So `q <= C t r`. For `t <= 1/C_3` this is less than `r/2`, so `|y.e-a| <= C t r` for all `y in G cap B(x,r/2)`. Since `B(x',r/8)` is contained in `B(x,r/2)`, the claim follows.

**Step 2 (a good starting point).** Suppose `mu` is not flat. Choose `x_k in R^d minus G` with `|grad u(x_k)| >= 1-1/k`, `t_k = dist(x_k,G)`. Then for every `A > 2`: `sup_{2 <= q <= A} F(x_k,q t_k) -> 0`.
Indeed, let `(mu_k,u_k)` be the rescaling at `x_k` with ratio `t_k`. Its support has distance `1` from `0`. Every limit `(mu_inf,u_inf)` satisfies `dist(0,G_inf) = 1`, `|grad u_inf| <= 1`, and `|grad u_inf(0)| = lim|grad u(x_k)| = 1` (Lemma 2.2). By Lemma 5.1 `u_inf in F_L`. Since `u_k -> u_inf` uniformly on `B_A`, the claim follows.

**Step 3 (choice of the constants).** Let `J` be the number `J(s_1)` of Lemma 2.6 for the class at hand (`2^{J/2} >= C_0^{1/2}/s_1`), `r_0 = 2^{-J-3}`, and let `eps` be the number of Theorem 2. Fix `t in (0,1/C_3]` with `C_4 t <= min(s_1, eps/2)`.
By Step 2, for large `k`: `F(x_k,2t_k) < t`. Let
`q_k = sup{ q >= 2t_k : F(x_k,r) <= t for all r in [2t_k,q] }`, `2t_k < q_k <= infty`. By Step 2, `q_k/t_k -> infty`.

**Step 4 (`q_k = infty` for some `k`).** Let `x' in G` with `|x'-x_k| = t_k`. For `r >= 8t_k`, `x' in B(x_k,r/8)` and `E(x',r/8) <= C_4 t < eps` by Step 1. By Theorem 2 `mu` is flat, a contradiction.

**Step 5 (`q_k < infty` for all large `k`).** Then `F(x_k,q_k) = t` by continuity and maximality. Let now `(mu_k,u_k)` be the rescaling at `x_k` with ratio `q_k`, `G_k` its support, `F_k`, `E_k` the corresponding quantities. Then `0 not in G_k`,
`F_k(0,r) <= t` for `2t_k/q_k <= r <= 1`, `F_k(0,1) = t`,
and there is `x'_k in G_k` with `|x'_k| = t_k/q_k -> 0`. Pass to a subsequence with `(mu_k,u_k) -> (mu_inf,u_inf)`.
For `8|x'_k| <= r <= 1`, Step 1 gives `E_k(x'_k,r/8) <= C_4 t <= s_1`. For large `k` this covers the radii `2^j r_0`, `0 <= j <= J` (note `2^Jr_0 = 1/8`). By Lemma 2.6, `E_k(x'_k,2^jr_0) <= s_1 2^{j/2}` for all `j >= 0`. By Lemma 4.1 there is a harmonic function `h_k` on the open ball about `x'_k` with radius `c_1r_0`, with `u_k = u_k(x'_k)+|h_k|` and `G_k = {h_k = 0}` there. For large `k` this ball contains the open ball `B*` about `0` with radius `c_1r_0/2`. On `B* minus G_k`, `|grad h_k| = |grad u_k| <= 1`, so `|grad h_k| <= 1` on `B*` by continuity. Moreover `h_k(x'_k) = 0`, and
`|grad h_k(0)| = |grad u_k(0)| = |grad u(x_k)| -> 1`.
Along a subsequence `h_k -> h` in `C^1_loc(B*)`, `h` harmonic, `|grad h| <= 1`, `|grad h(0)| = 1`. As `|grad h|^2` is subharmonic, it is constant; so `D^2h = 0` and `h` is affine with slope `1` on `B*`. Then `u_inf = const + |h|` on `B*`. The support of `mu_inf` in `B*` is `{h = 0} cap B*`. So there is a point `z_0 in B* minus G_inf` with `|grad u_inf(z_0)| = 1 >= sup|grad u_inf|`. By Lemma 5.1, `u_inf in F_L`. But `u_k -> u_inf` uniformly on `B_1`, so `t = F_k(0,1) -> 0`. Contradiction.

So `mu` is flat. QED

*Remarks on the quantifiers.* (i) The tolerance `t` is fixed once and for all in Step 3; only the defect `1/k` of the slope tends to `0`. No slope is lost when one passes from the scale `t_k` to the scale `q_k`, however large `q_k/t_k` is: at the scale `q_k` the support is still regular near `x'_k` (Lemma 4.1), so `u_k` is `|h_k|` up to a constant on a ball of a fixed size, `h_k` is harmonic there, `|grad h_k| <= 1` everywhere and `|grad h_k(0)| >= 1-1/k`. The strong maximum principle then gives slope `1` on the whole ball in the limit. (ii) The points `x_k` may go to infinity, and `t_k` may tend to `0` or to infinity. This plays no role: if `q_k = infty` for one `k`, then `mu` itself, not a limit, is close to a plane at all large scales, and Theorem 2 applies to `mu`; and `q_k < infty` for all large `k` is impossible.

## 8. Proof of Theorem 3

No lower bound for `mu` is assumed, and `G` may have positive Lebesgue measure a priori. This does no harm: `grad u` is used only as a bounded measurable function, (S) and (8.1) are integral identities, and Lemma 2.2 (first part) and the uniqueness argument in Section 2.1 use only `Delta u = w_d mu`, (S) and the Lipschitz bound, which is part of the definition of a stationary potential.
Let `(mu,u)` be a stationary potential, `mu != 0`, `u >= u(x_0)` on `G`, `x_0 in G`. Let `x_0 = 0`, `u(0) = 0`, `Lambda` the Lipschitz constant, so `|u(x)| <= Lambda|x|`. For `r > 0` let
`D(r) = int_{B_r}|grad u|^2`, `H(r) = int_{dB_r}u^2`, `W(r) = r^{-d}D(r) - r^{-d-1}H(r)`.

**(8.1) Monotonicity.** `W` is locally absolutely continuous, and for a.e. `r`
`W'(r) = 2 r^{-d} int_{dB_r}(u_r - u/r)^2 + 2 w_d r^{-d-1} int_{B_r} u dmu >= 0`.
*Proof.* Test `Delta u = w_d mu` with `eta u`, `eta` a radial cut-off tending to the indicator of `B_r`: for a.e. `r`, `D(r) = int_{dB_r}u u_r - w_d int_{B_r}u dmu`. Test (S) with `X = eta(|x|)x`; as `tr T = (2-d)|grad u|^2`: for a.e. `r`, `(d-2)D(r) = r int_{dB_r}(|grad u|^2 - 2u_r^2)`. So `D' = int_{dB_r}|grad u|^2 = (d-2)D/r + 2 int u_r^2`, and `H' = (d-1)H/r + 2 int u u_r`. Hence `W' = r^{-d}[ -2D/r + 2 int u_r^2 + 2r^{-2}H - 2r^{-1} int u u_r ]`. Insert the formula for `D` in `-2D/r`. The last term is nonnegative since `u >= 0` on `G`. QED

**(8.2) The limits of `W`.** `|W| <= C Lambda^2`, so `W(0+)` and `W(infty)` exist. Both are `0`: let `r_i -> 0` (or `r_i -> infty`); by Lemma 2.2 a subsequence of `u_i(x) = u(r_ix)/r_i` converges to a stationary potential `(mu_0,v)`, `v(0) = 0`, strongly in `H^1_loc`. (If `mu_0 = 0`, then `v` is linear, since it is harmonic and Lipschitz, and `W_v = 0`; done.) Points of `supp mu_0` are limits of points of the supports of the rescaled measures, so `v >= 0` on `supp mu_0`. For every `r`, `W_v(r) = lim W(r_ir)`, so `W_v` is constant. By (8.1) for `v`: `v_r = v/r` a.e. and `int_{B_r}v dmu_0 = 0` for all `r`. So `W_v(1) = int_{dB_1}v(v_r-v) - w_d int_{B_1}v dmu_0 = 0`.

**(8.3) Homogeneity.** So `W = 0`, `W' = 0`: `u` is homogeneous of degree one, and `int_{B_r}u dmu = 0` for all `r`, so `u = 0 = u(x_0)` on `G`. Then every point of `G` satisfies the hypothesis of the theorem, and `u` is homogeneous of degree one about every point of `G`: `u(x+s(y-x)) = s u(y)` for `x in G`, `s > 0`, `y in R^d`.

**(8.4) Translations.** Let `x_1,x_2 in G`, `s > 0`. The dilation about `x_1` by the factor `s`, followed by the dilation about `x_2` by the factor `1/s`, is the translation by `(1-1/s)(x_2-x_1)`. So `u` is invariant under translations by all multiples of `x_2-x_1`, hence under the linear span `V` of `G - G`. So `mu` and `G` are invariant under `V`; and `G` lies in `x_0+V`. So `G = x_0+V`, and `mu` is a constant multiple of `H^k` on `x_0+V`, `k = dim V`. As `u` is homogeneous of degree one about `x_0`, `mu(B(x_0,r)) = r^{d-1}mu(B(x_0,1))`. So `k = d-1`.

**(8.5) End.** So `mu = c H^{d-1}|_{L}` with a hyperplane `L`. Both `u` and `m dist(.,L)`, `m = w_dc/2`, are stationary potentials of `mu` (for the second, the outer normal parts of `T` on both sides of `L` agree: `T nu = m^2 nu`). By the uniqueness argument in the proof of Proposition 4 (which uses only (S) and `Delta u = w_d mu`), they differ by a constant. QED

## 9. How this bears on the sheets

- **N052(b)** (Jaye–Nazarov 2019, Question 1.2(b)): "If `s in Z`, and `mu` is `s`-AD regular, then does `mu` coincide with a constant multiple of the `s`-dimensional Hausdorff measure restricted to an `s`-plane?" For `s = d-1` the answer is **yes** by Theorem 1. For `2 <= s <= d-2` it is reduced by Theorem 2 to the existence of one blow-down that is close to a plane. For `s = 1` it was known (Jaye–Nazarov; for `d = 2` it is also contained in Theorem 1).
- **N051** (classification of reflectionless AD-regular measures, `2 <= n <= d-1`): solved for `n = d-1`. A good measure in the sense of Jaye–Nazarov 2014 satisfies the definition used here, because the two pairings agree up to sign by antisymmetry (recorded on the sheet of N051); the `L^2(mu)` bound is not needed.
- Tolsa's Question 4.10 (ICM 2026), `n = d-1`, Ahlfors-regular case: yes. The version with polynomial growth only is not covered.
- By Jaye–Nazarov 2019, Proposition 3.1, a classification of this kind implies: `(d-1)`-AD-regular measures with bounded `(d-1)`-Riesz transform are uniformly rectifiable. So Theorem 1 gives a proof of the theorem of Nazarov, Tolsa and Volberg by the reflectionless-measure method, as the source of N051 asks for. (I rely on the sheet for the statement of that proposition.)
- **Earlier results of this project that are now contained in Theorem 1** (for AD-regular measures): N052, item (1) (UR domains, two-sided chord-arc and corkscrew domains) and the codimension-one part of item (4) (half-space theorem). Theorem 2 contains the flatness statement of item (4)(b) for supports within bounded distance of an `n`-plane. Item (4)(a) (convex hull) for `n <= d-2` is not contained.
- The corollary announced in the literature report of 21 December (flatness if the support carries a weak `(1,p)`-Poincaré inequality) is a special case of Theorem 1.
- Not covered: N052(a); N051 and N052(b) for `2 <= n <= d-2`; N047, N055.

## 10. Literature and credit

- *Searches (21–22 December 2026):* arXiv API: `reflectionless` with measure, 2026 (9); with flat (12); `"stationary harmonic functions"` (1); `"Riesz transform"` with flat and codimension (0); earlier the same evening: about 60 queries for N051/N052 (`catalog/recheck/sweep2_B.md`), citing works of the sources (first sweep). No classification for `n = d-1`, `d >= 3` was found; the surveys of Tolsa (2025, 2026) and Chen–Liu–Liu (arXiv:2609.32179) state it as open. Verdict: Theorems 1 and 2 are NEW AS FAR AS WE CAN TELL.
- *Ingredients with a history.* The notion and the compactness scheme: Jaye–Nazarov (2013–2019). Points of the support touched by a half-space or a ball have a tangent measure on the boundary plane: Vihtilä 1996 (for bounded Riesz transforms); Lemma 2.3 is a version of this. Energy of the heights over a plane, compactness and the affine Liouville theorem as a way to improve flatness: this idea is also used, for measures with small oscillation of the Riesz transform, in the unrefereed 2026 preprint on N046 (DOI 10.83295/x64v-efgw), whose introduction I had read before; Lemma 3.2 is proved here from scratch and in a different form (flatness at all larger scales with a growth factor `2^{k/2}`, as for nonlocal minimal surfaces in Caffarelli–Roquejoffre–Savin 2010). Step 5 of Section 7 (slope close to its supremum, continuation to larger scales by regularity and the maximum principle) seems to be new in this context.
- *Theorem 3 and Cheng–Wang.* The quantity `W` is the functional of Weiss with homogeneity one. For the case that `u` is constant on `G` an earlier derivation used L. Cheng, L. Wang, *A regularity theory for stationary two-valued harmonic functions*, arXiv:2503.23318v1: a nonnegative `u in L^1_loc(Omega)` with (i) `Delta u >= 0`, (ii) `int |grad u|^2 eta + u grad u.grad eta = 0`, (iii) `int |grad u|^2 div Y - 2 DY(grad u,grad u) = 0` is called stationary two-valued harmonic; Theorem 1.3: if such a `u` is in `C^alpha(Omega)` and nonzero, then it is locally Lipschitz, `{u = 0}` has dimension at most `n-1`, and outside a closed set of dimension at most `n-2` it is an analytic hypersurface near which `u = |Phi|` with `Phi` harmonic. **That preprint was withdrawn by its authors (version 2, 16 May 2025)**, because the main result was already known: Tavares–Terracini, Calc. Var. 45 (2012), 273–317, and Noris–Tavares–Terracini–Verzini, Comm. Pure Appl. Math. 63 (2010). The proof of Theorem 3 above does not use any of these papers.

## 11. The steps an auditor should attack hardest

1. Lemma 3.2, Step 4: the passage to the limit in the renormalized equation (tails with growth `|y|^{3/2}`), and that only test functions with integral zero are needed for the Liouville theorem.
2. Lemma 3.2, Step 1: the comparison of planes with the growing factor `2^{k/2}`, and the trivial bound for large scales.
3. Lemma 2.3: the inequality `|y+re| >= |y|/2` on the support, and the sign of the main term.
4. Lemma 4.1(d): no holes; and (g): equality of the two boundary measures.
5. Section 7, Step 5: that `r_0`, `c_1`, `s_1` do not depend on `t` and `k`; that `0 not in G_k`; that Lemma 2.6 is applied at `x'_k` and not at `0`.
6. Section 2.1: the identification of (S) with the reflectionless condition, in particular the renormalization at infinity and the vector `A`.

## 12. Proposed sheet text (N052, item (b); the same with `n` for `s` on N051)

\begin{theorem*}
Let $d\ge2$ and let $\mu$ be a $(d-1)$-AD-regular measure on $\mathbb R^d$ that is reflectionless for the $(d-1)$-Riesz transform. Then $\mu=c\,\mathcal H^{d-1}|_L$ for a hyperplane $L$ and a constant $c>0$.
\end{theorem*}
So the answer to (b) is yes for $s=d-1$. For every integer $1\le n<d$ there is $\varepsilon=\varepsilon(d,n,c_0,C_0)>0$ such that an $n$-AD-regular reflectionless measure $\mu$ is flat as soon as $\liminf_{R\to\infty}\inf_PR^{-n-2}\int_{B(x_0,R)}\operatorname{dist}(y,P)^2\,d\mu(y)<\varepsilon^2$ for one $x_0\in\operatorname{supp}\mu$ (infimum over $n$-planes): one flat blow-down is enough.

\emph{Main ideas.} The reflectionless condition says that each coordinate function is harmonic on $\operatorname{supp}\mu$ for the jump kernel $|x-y|^{-n-1}$. (1) If the support is flat at a scale and at the larger scales up to a slowly growing factor, then it is flatter by a factor $2^{-1/2}$ at half the scale: divide the heights over the plane by the flatness; an energy estimate gives compactness, and the limit is a solution of $(-\Delta)^{1/2}f=\mathrm{const}$ on $\mathbb R^n$ with growth below $|x|^2$, hence affine. This gives the second statement and, in codimension one, regularity near flat scales: there the renormalized potential is $u=c+|h|$ with $h$ harmonic. (2) Let $n=d-1$. If $|\nabla u|$ attains its supremum off the support, then $u$ is affine in a component, all nearest points of the support lie in one direction, and $\mu$ is flat. (3) In general take points where $|\nabla u|$ is almost maximal. By (2) and compactness $u$ is close to $c+m|x\cdot e-a|$ at the scale of the distance to the support. At the first larger scale where this fails, (1) still gives $u=c+|h|$ near the point, and the maximum principle for $|\nabla h|^2$ together with (2) shows that it does not fail. So $\mu$ is flat at all large scales, and the second statement applies.

A related statement needs no lower mass bound: if $u$ is Lipschitz, $\Delta u=\omega_d\mu$, $\operatorname{div}(2\nabla u\otimes\nabla u-|\nabla u|^2I)=0$ in $\mathbb R^d$, and $u|_{\operatorname{supp}\mu}$ attains its infimum, then $\mu$ is flat (monotonicity formula of Weiss).

## Errata after the audit (21 December 2026, 23:55 PT)

Added by the recorder. The text above is the audited text (md5 38a108a5d72ac70d57974ecd64f45e66) and is unchanged. F1–F4 are the numbers of `audit_hostile_A.md`, Section 6. No statement and no proof changes. The remark "not yet audited" in the header is out of date (see `AUDIT.md`), and Section 12 is superseded by the sheets N051 and N052.

- **F1 (Section 12, first sentence of the main ideas).** "Each coordinate function is harmonic on `supp mu` for the jump kernel" is not exact. Read: each coordinate function `v` solves `p.v. int (v(x)-v(y))|x-y|^{-n-1} dmu(y) = const` on `supp mu`, in a weak sense (test functions with integral zero) and renormalized at infinity.
- **F2 (credit for Lemma 3.2 and Theorem 2; Section 10, second item).** "This idea is also used" says too little. For reflectionless measures Lemma 3.2 is the case of zero oscillation of Proposition 6.3 and Theorem 6.4 of the unrefereed preprint DOI 10.83295/x64v-efgw; the `L^2(mu)` bound assumed there holds for every AD-regular reflectionless measure, by Lemma 7.1 of arXiv:1409.8556 and the `T(1)` theorem. Corollary 2.5 corresponds to Lemma 3.3 of the preprint. That "flat at infinity" implies flat had been derived from it before (`targets/reflectionless-liouville/blind_reconstruction_A.md`, Section 5.1). New as far as we can tell is the statement of Theorem 2, not its mechanism. The proof here is self-contained.
- **F3 (Theorem 3; Sections 10 and 12).** If `u` is constant on `supp mu`, Theorem 3 is known in substance: Tavares–Terracini, Calc. Var. 45 (2012), 273–317, arXiv:1002.3822, Lemma 6.1, with the monotonicity of the frequency. Only the version with the infimum is new; it is a small extension.
- **F4 (Section 9, fifth item; caution).** Item (1) of the sheet N052 (UR domains) allows densities `0 < h <= C` without a positive lower bound. That case is not contained in Theorem 1, and item (1) stays on the sheet. The same holds for items (3) and (4)(a) there.
- *Section 9, fourth item.* Proposition 3.1 of arXiv:1507.08329 was checked in the source by the audit (its Section 5).
- *Other proofs.* `blind_reconstruction_A.md` has complete proofs of all four statements. The end of the proof of Theorem 1 is different: `|grad u|^2` is extended as a subharmonic function across the regular points, the other points of the support form a set of measure zero for `H^{d-1}`, and the strong maximum principle is applied on its complement. Theorem 3 is proved there with Almgren's frequency function.
