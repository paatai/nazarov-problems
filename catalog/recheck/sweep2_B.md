Curated by Paata Ivanisvili

# Second literature sweep, batch B

Worker report, Monday 21 December 2026 (Pacific time). Batch: N037, N038, N040, N041, N045, N046, N047, N049, N050, N051, N052, N053, N054, N055, N056, N058, N060.
Working assumption of `INSTRUCTIONS_2.md`: every problem is already solved somewhere under another name. No published paper that settles one of the 17 problems was found.
Translating the questions produced two short derivations from published theorems (Sections 0.1 and 0.2) and a consequence for N055 (Section 0.3). **They are new derivations of this sweep and need the second independent check before any status is changed.**

## Table

Notation: dimension `s` (or `n`, `m`) of the Riesz transform in `R^d`; "range (R)" is the set of pairs `(d,s)`, `1 < s < d`, with `d <= 11`, or `min(s,d-s) <= 3`, or `min(s,d-s) <= 4` and `d <= 15`, or `min(s,d-s) <= 5` and `d <= 12`. So outside range (R) one has `d >= 12` and `3 < s < d-3`.

| Problem | Verdict | One line |
|---|---|---|
| N041 | SOLVED BY COROLLARY in range (R); open outside | Bounded `R^s_mu` implies the Jaye–Nazarov–Tolsa square function is bounded (Section 0.1), and their Theorem 1.3 then gives the Wolff energy bound |
| N045 | SOLVED BY COROLLARY in range (R); open outside | Consequence of N041 |
| N046 | SOLVED BY COROLLARY in range (R): all `n` if `d <= 11`, and `n <= 3` or `n >= d-3` in every dimension; otherwise only the recorded unrefereed claim | Same argument with integer `s = n`; independent of the 2026 claim |
| N037 | SOLVED BY COROLLARY in range (R); open outside | Same argument: necessity of the Jones-energy condition |
| N050 | SOLVED BY COROLLARY in range (R); open outside | Same argument plus Azzam–Tolsa 2015, Theorem 7.1 with `p = 1` |
| N056 | SOLVED BY COROLLARY in range (R); open outside | The Riesz kernel is one of the homogeneous kernels |
| N049 | SOLVED BY COROLLARY if `1/p + 1/q <= 1 + 1/d` (all exponents if `d = 1`); open for `d >= 2` beyond that line | A cut-off turns unbuffered test functions into buffered ones; then Hytönen–Nazarov, Theorem 2.10 |
| N051 | PARTIAL – NEW RESULT (`n = d-1`) | Flat if the potential is constant on the support, in particular if the support carries a Poincaré inequality; lead for the whole case `n = d-1` |
| N052 | PARTIAL – NEW RESULT (part (b), `s = d-1`; one case of part (a)) | (b): the same as N051. (a): no nonzero nice reflectionless measure with `mu(B(0,R)) = O(R^b)`, `b < 2s/(s+2)`, for non-integer `s > 1` in range (R) (Section 0.3) |
| N055 | PARTIAL – NEW RESULT (non-integer `s` in range (R)) | `limsup R^{-b} mu(B(0,R)) = infty` for all `b < 2s/(s+2)`, which exceeds `s/2` when `1 < s < 2`; for all large `R` every exponent below `s/(s+1)` (Section 0.3) |
| N047 | NO CHANGE | Open; no longer needed for N045 and N046 in range (R) |
| N038 | NO CHANGE (claimed, unrefereed) | No independent check of the December 2026 claim was found |
| N040 | NO CHANGE (claimed, unrefereed) | The same |
| N053 | NO CHANGE | No AD-regular example, no rectifiability theorem |
| N054 | NO CHANGE | New neighbouring papers, no characterization |
| N058 | NO CHANGE | No direct proof found |
| N060 | NO CHANGE | No classification found |

Hit for another batch: Ji Li, C.-Y. Shen, A. Volberg, B. Wick, *Two-weight T1 theorem for the Riesz transform*, arXiv:2612.32079 (19 December 2026), claims the two-weight T1 theorem for the vector Riesz transform in every dimension and for all Radon measures. This concerns N017 (batch A).

---

# 0. The derivations

## 0.1 An energy identity for the s-Riesz transform, and N037, N041, N045, N046, N050, N056

**Conventions.** `1 < s < d` (for `s <= 1` the conclusions below are known by Menger curvature), `R^s mu(x) = int (x-y)|x-y|^{-s-1} dmu(y)`. `phi` is the bump of Jaye–Nazarov–Tolsa [JNT18]: smooth, non-increasing, `phi = 1` on `[0,1)`, support in `[0,2)`. Their square function is
`S_mu f(x)^2 = int_0^infty | int (x-y) t^{-s-1} phi(|x-y|/t) f(y) dmu(y) |^2 dt/t`.

**Theorem A.** Let `(d,s)` be in range (R). Let `mu` be a non-atomic locally finite Borel measure on `R^d` such that `R^s_mu` is bounded on `L^2(mu)`. Then `S_mu` is bounded on `L^2(mu)`, with a bound depending only on `d`, `s`, `phi` and the norm of `R^s_mu`.

**Corollary.** Under the same hypotheses, by [JNT18, Theorem 1.3, (iii) implies (iv)]:
- `s` not an integer: `W(mu,Q) <= C mu(Q)` for every cube `Q` (Wolff energy condition);
- `s` an integer: `mu(B(x,r)) <= C r^s` and `J(mu,Q) <= C mu(Q)` for every cube `Q` (Jones energy condition).

### Step 1. The identity
Let `mu = rho dx`, `rho >= 0` smooth with compact support. Put `u = (1-s)^{-1} int |x-y|^{1-s} dmu(y)` (a logarithm if `s = 1`), so `grad u = R^s mu`. For `y` in `R^d` let

`I(y) = int [ (x-y).grad u(x) - (u(x)-u(y)) ] |x-y|^{-s-1} dmu(x)`.

Then `int I(y) dmu(y) = int |R^s mu|^2 dmu`.
Proof: `(u(x)-u(y))|x-y|^{-s-1}` is antisymmetric and absolutely integrable for `mu x mu`, because `u` is Lipschitz and `s < d`. So it contributes `0`. In the other term, `int (x-y)|x-y|^{-s-1} dmu(y) = R^s mu(x)`.

### Step 2. For fixed y, I(y) is a diagonal quadratic form
Use `x = y + r theta`, `r = e^tau`. Write `dmu = r^s m(tau,theta) dtau dtheta`, that is `m = rho r^{d-s}`, and `u(y+r theta) - u(y) = r f(tau,theta)`. Then `(x-y).grad u - (u-u(y)) = r^2 f_r = r f_tau`, so `I(y) = int int f_tau m dtau dtheta`.
The map `m -> f` commutes with translations in `tau` and with rotations. On spherical harmonics of degree `l` and frequency `xi` it is multiplication by a number `A_l(xi)`. The classical formula for the Riesz potential of `|x|^{-a} Y_l` with `a = d-s-i xi` and order `alpha = d+1-s` gives

`A_l(xi) = -C_s G_l(xi)`, `C_s = pi^{d/2} Gamma((d+1-s)/2) / (2 Gamma((s+1)/2)) > 0`,

`G_l(xi) = Gamma((l-1-i xi)/2) Gamma((l+s+i xi)/2) / [ Gamma((l+d-s-i xi)/2) Gamma((l+d+1+i xi)/2) ]`.

By Plancherel, `I(y) = (2 pi)^{-1} sum_l int B_l(xi) || m^_l(xi,.) ||^2 dxi` with `B_l(xi) = Re( i xi A_l(xi) ) = C_s xi Im G_l(xi)`.
(For `l = 1` the pole of `A_1` at `xi = 0` is cancelled by the factor `xi`. For `l = 0` the subtraction of `u(y)` is what makes the analytic continuation of the formula valid at real `xi`.)

*Check in codimension one.* For `s = d-1`: `G_l = 4/[(l-1-i xi)(l+d-1+i xi)]` and `B_l(xi) = 4 C_s d xi^2 / |(l-1-i xi)(l+d-1+i xi)|^2 >= 0`. Then Step 1 is the integrated form of the Weiss monotonicity formula for `Delta u = |S^{d-1}| mu` with homogeneity one:
`d/dr [ r^{-d} int_{B_r(y)} |grad u|^2 - r^{-d-1} int_{dB_r(y)} (u-u(y))^2 ] = 2 r^{-d} int_{dB_r(y)} (u_r - (u-u(y))/r)^2 + 2 |S^{d-1}| r^{-d-1} int_{B_r(y)} [u(x)-u(y)-(x-y).grad u(x)] dmu(x)`.

### Step 3. Positivity
Let `xi > 0`, `eta = xi/2`, and let `T(x)` in `(0,pi)` be the argument of `x + i eta`. The function `T` is decreasing, and convex on `[0,infty)`. Put `a = (l-1)/2`, `M = (s+1)/2`, `Sg = (d-s+1)/2`. The product formula for `arg Gamma` gives

`arg G_l(xi) = sum_{k>=0} [ T(a+k) - T(a+M+k) - T(a+Sg+k) + T(a+M+Sg+k) ]`.

**Claim.** If `(d,s)` is in range (R), then `0 < arg G_l(xi) < pi` for all `l >= 0` and `xi > 0`. Hence `B_l(xi) > 0` for all `xi != 0`.

*Monotonicity.* The sum is symmetric in `M` and `Sg`. Its derivative in `M` is `sum_k [ -T'(a+M+k) + T'(a+M+Sg+k) ]`. Here `-T'(x) = eta/(x^2+eta^2)` is decreasing for `x > 0`, and `a+M+k >= s/2 > 0`. So the sum increases in `M` and in `Sg`. For fixed `d`, that is fixed `M+Sg`, it is largest at `M = Sg`, because `T` is convex on `[0,infty)`.

*Lower bound.* For `l >= 1` every bracket is non-negative by convexity, and the sum is positive. For `l = 0` compare with `M = 1/2`: the brackets are then `int_{k-1/2}^{k} - int_{k+Sg-1/2}^{k+Sg}` of `eta/(x^2+eta^2)`, which are non-negative.

*Upper bound for `s <= 3`* (the case `s >= d-3` is symmetric). At `M = 2` the sum telescopes to `T(a) + T(a+1) - T(a+Sg) - T(a+Sg+1)`. For `l >= 1` this is less than `pi`, since `T <= pi/2` on `[0,infty)`. For `l = 0`, `T(-1/2) + T(1/2) = pi`, so it equals `pi - T(Sg-1/2) - T(Sg+1/2) < pi`.

*Upper bound for `d <= 11`.* Then `M + Sg = (d+2)/2 <= 13/2`, so by the two monotonicity statements the sum is at most its value at `M = Sg = 13/4` (`d = 11`, `s = 11/2`). It is enough to treat this case.
- `l >= 1`. Compare with `M = Sg = 4`. The sum telescopes to `sum_{j=0}^{3} [T(a+j) - T(a+j+4)]`, which is largest at `a = 0` by convexity. There it equals `pi/2 - arctan(eta/4) + sum_{j=1}^{3} arctan( 4 eta/(j(j+4)+eta^2) )`. The last sum is at most `4 eta (1/5+1/12+1/21) <= 1.33 eta`, and at most `sum_j arctan(2/sqrt(j(j+4))) <= 1.665`. For `eta <= 1` the total is at most `pi/2 + 1.33 < pi`. For `eta >= 1` it is at most `pi/2 - 0.244 + 1.665 < pi`.
- `l = 0`. Since `T(-1/2) + T(1/2) = pi`, `arg G_0 = pi - D(eta)` with `D(eta) = sum_{k>=0} [ 2 arctan(eta/(k+11/4)) - arctan(eta/(k+3/2)) - arctan(eta/(k+6)) ]`. The function `h(x) = x arctan(eta/x)` is concave with `h(0) = 0`, `h'(infty) = 0` and `-h''(y) = 2 eta^3/(y^2+eta^2)^2`, so `h(x) = int_0^infty min(x,y) (-h''(y)) dy`. Hence `D(eta) = int_0^infty L(y) 2 eta^3 (y^2+eta^2)^{-2} dy`, where `L(y) = sum_k [ 2 m(k+11/4) - m(k+3/2) - m(k+6) ]`, `m(x) = min(1, y/x)`. It remains to see that `L > 0`.
  - For `0 < y <= 3/2`: `L(y) = y [psi(3/2) + psi(6) - 2 psi(11/4)] = 0.1048 y` (`psi` = digamma).
  - On `[3/2, 6]` the function `L` is linear between the points 1.5, 2.5, 2.75, 3.5, 3.75, 4.5, 4.75, 5.5, 5.75, 6. Its values there are 0.157, 0.929, 1.222, 1.555, 1.737, 1.885, 1.989, 1.988, 2.033, 1.990 (computed with 30 digits), all positive.
  - For `y >= 6`: `L(y) = 2 + 2q(m_1) - q(m_2) - q(m_3)`, where `q(m) = m - y psi(m)` and `m_1, m_2, m_3` are the first points `>= y` of the three progressions. On `[y, y+1]` the function `q` is convex with `q(y) = q(y+1)`, and `q'(y) = 1 - y psi'(y) >= -1/(2y) - 1/(6y^2) >= -0.1`. So `q(y) - 0.1 <= q(m_i) <= q(y)` and `L(y) >= 1.8`.

*The same argument in other cases.*
- `s <= 4`, `d <= 15` (and `s >= d-4`): by the two monotonicity statements the worst case is `M = 5/2`, `Sg = 6`. For `l >= 1` compare with `M = 3`, `Sg = 6`: the sum telescopes and is at most `pi/2 + arctan(3/sqrt 7) + arctan(3/4) < pi`. For `l = 0` the function `L` is again positive (computed at its breakpoints in `[3/2, 8]`; `L >= 1.8` beyond).
- `s <= 5`, `d <= 12` (and `s >= d-5`): the worst case is `M = 3`, `Sg = 4`, where everything telescopes. For `l = 0` one needs `arctan(eta/3.5) + arctan(eta/4.5) + arctan(eta/5.5) > arctan(eta/1.5)`, which follows as above from `1.5 (1/3.5 + 1/4.5 + 1/5.5) > 1`.
- In general, for `l = 0` positivity near `xi = 0` holds if and only if `psi(s/2) + psi((d-s)/2) <= psi(3/2) + psi((d+1)/2)`. For `d = 12` this fails exactly for `5.355 < s < 6.645` (numerically), so there the form `I(y)` is not positive. On a grid of width 0.05 in `s`, negative values of `Im G_l` occur for `d = 13, 14, 15` only for `4.6 <= s <= 8.4`, `4.3 <= s <= 9.7`, `4.1 <= s <= 10.9`, all with `l = 0`. So range (R) is close to the full range in which this form is positive.

Moreover `B_1(0) > 0`, and `B_1(xi) ~ c |xi|^{s-d-1}` as `|xi| -> infty`. So `B_1(xi) >= c (1+|xi|)^{s-d-1}` on the whole line.

### Step 4. The square function is dominated, pointwise in y
`S_mu 1(y)^2` is the convolution square function of the first spherical moment `int theta m(tau,theta) dtheta` with the profile `g(v) = e^{(s+1)v} phi(e^v)`. Since `g` is smooth with integrable derivatives of every order, `|g^(xi)| <= C_N (1+|xi|)^{-N}`. All other terms of `I(y)` are non-negative, so `S_mu 1(y)^2 <= C(d,s,phi) I(y)` for every `y`. Integrating against `mu`:

`int |S_mu 1|^2 dmu <= C(d,s,phi) int |R^s mu|^2 dmu`   for every smooth compactly supported `mu >= 0`.   (A1)

### Step 5. General measures
Let `R^s_mu` be bounded on `L^2(mu)`, `mu` non-atomic. Then `mu(B(x,r)) <= C r^s` (David). Let `nu = mu|_Q` and `nu_e = nu * psi_e` (smooth mollifier at scale `e`). The kernel `K * psi_e` differs from the truncation of `K` at `2e` by at most `C e^{-s}` on `B(0,2e)` and `C e |x|^{-s-1}` outside, and `R^s nu_e` oscillates by at most `C` at scale `e`. So `int |R^s nu_e|^2 dnu_e <= C mu(Q)` uniformly in `e`. Apply (A1) to `nu_e`; for the scales `t_0 < t < T` let `e -> 0` (weak convergence of the triple products), then `t_0 -> 0`, `T -> infty`. The result is the testing condition

`int_Q |S_mu(chi_Q)|^2 dmu <= C mu(Q)` for every cube `Q`.

By the T1 theorem for square functions with general measures [MM14, Corollary 1.4], `S_mu` is bounded on `L^2(mu)`. This proves Theorem A.

### Numerical checks (scripts in /tmp, not in the repository)
- `A_0(xi)` against direct integration, `d = 3`, `s = 1.3, 1.5, 1.8`, `xi = 0.4, 1, 3`: relative difference below about 3e-4.
- `I(0) >= 0` computed directly from its definition for 72 random signed Gaussian mixtures: `(d,s)` = (2,1.2), (2,1.5), (2,1.8), (3,1.3), (3,1.5), (3,1.9), (4,2), (4,1.5), (5,2.5). All values were positive.
- The identity of Step 1 for a two-bump density, `d = 2`: 2.4228 against 2.4242 (`s = 1.3`), 4.1439 against 4.1451 (`s = 1.7`).
- Sign of `Im G_l(xi)` for `l < 40`, `10^-4 <= xi <= 200`, step 0.05 in `s`: no negative value for `d <= 11` and any `s`, in agreement with Step 3. The first failures are `d = 12`, `5.4 <= s <= 6.6`, `l = 0`.
- The values of `L` in Step 3 were computed from the digamma function, and `D(eta) > 0` for `d = 11`, `s = 11/2` was also checked by direct summation for `0.01 <= eta <= 30`.
- For integer `s = n <= d/2` the condition for `l = 0` gives `n = 4`: `d <= 15`; `n = 5`: `d <= 12`; `n >= 6`: only `d <= 11`, so nothing new.

### What the second check should look at
1. Step 2 for `l = 0` and `l = 1` (convergence, the pole at `xi = 0`, analytic continuation).
2. Step 5, the mollification.
3. That (iii) of [JNT18, Theorem 1.3] is used exactly as stated there (it is: `S_mu` with this `phi`, `mu` non-atomic and locally finite).
4. Novelty. The searches below found no such identity (arXiv: `"Riesz transform"` with `"monotonicity formula"` 0 hits, with `"quadratic form"` and positive 0; `"monotonicity formula"` with `"uniform rectifiability"` 1, on elliptic measure; four web searches). Farag (Publ. Mat. 43 (1999), 251–260, DOI 10.5565/publmat_43199_11) proves that the *pointwise* symmetrization of the Riesz kernels is not non-negative for `m >= 2`. This is no contradiction: here only the quadratic form in the two remaining points is positive, for each fixed `y`.

### Sources used
- [JNT18] B. Jaye, F. Nazarov, X. Tolsa, *The measures with an associated square function operator bounded in L^2*, Adv. Math. 339 (2018), 60–112, DOI 10.1016/j.aim.2018.09.025, arXiv:1612.04754, Theorems 1.1–1.3 (read).
- [MM14] H. Martikainen, M. Mourgoglou, *Square functions with general measures*, Proc. Amer. Math. Soc. 142 (2014), 3923–3931, DOI 10.1090/S0002-9939-2014-12145-9, arXiv:1212.3684, Corollary 1.4 (read).
- [AT15] J. Azzam, X. Tolsa, *Characterization of n-rectifiability in terms of Jones' square function: Part II*, Geom. Funct. Anal. 25 (2015), 1371–1412, DOI 10.1007/s00039-015-0334-7, arXiv:1501.01572, Theorem 7.1 (read): if `0 < Theta^{n,*}(x,mu) < infty` and `int_0^1 beta_{mu,2}(x,r)^2 (mu(B(x,r))/r^n)^p dr/r < infty` for `mu`-a.e. `x`, for some `p >= 0`, then `mu` is `n`-rectifiable. Used with `p = 1` for N050.
- [MV09] S. Mayboroda, A. Volberg, *Boundedness of the square function and rectifiability*, C. R. Math. Acad. Sci. Paris 347 (2009), 1051–1056, DOI 10.1016/j.crma.2009.07.007, arXiv:0906.2664. Not used in the proof, but it names the missing step: after proving that a finite square function implies rectifiability, the authors write that "the problem of Guy David in all dimensions is essentially reduced to the passage from (6) to (4)", that is, from bounded Riesz truncations to a finite square function. Theorem A is an `L^2` form of that passage.
- [CPT] V. Chousionis, L. Prat, X. Tolsa, *Square functions of fractional homogeneity and Wolff potentials*, arXiv:1410.5272, Theorem 1.1: for non-integer `s`, the Wolff energy is comparable to the energy of the density differences `mu(B(x,r))/r^s - mu(B(x,2r))/(2r)^s`. These involve only the degree `l = 0`, so this is a second route to N041. It needs a smooth version of the theorem, and would give `int W^mu dmu <= C int |R^s mu|^2 dmu` without assuming that `R^s_mu` is bounded.

## 0.2 A cut-off makes unbuffered test functions buffered (N049)

**Proposition B.** Let `T` be a Calderón–Zygmund operator on `R^d` as in N049, and let `p, q` in `(1,infty)` with `1/p + 1/q <= 1 + 1/d`. If `T` has a `(p,q')`-accretive system and `T*` has a `(q,p')`-accretive system, not necessarily buffered, then `T` is bounded on `L^2(R^d)` with norm controlled by the implied constants.

**Proof.** Let `b = b_Q` and let `eta` be a Lipschitz cut-off with `0 <= eta <= 1`, `eta = 0` where `dist(x, dQ) <= theta l(Q)/2`, `eta = 1` where `dist(x, dQ) >= theta l(Q)`, and `|grad eta| <= C/(theta l(Q))`. Put `b~ = eta b`.
- *Mean.* `|int (1-eta) b| <= ||b||_p |{eta != 1}|^{1/p'} <= C theta^{1/p'} |Q| <= |Q|/2` for small fixed `theta`. So `b~`, divided by its mean, has mean `1`, support in `Q` and normalized `L^p` norm `O(1)`.
- *On `Q`.* `T b~(x) = eta(x) T b(x) + int K(x,y)(eta(y)-eta(x)) b(y) dy`. The last term is at most `C_theta l(Q)^{-1} int_Q |x-y|^{1-d} |b(y)| dy`. By the Hardy–Littlewood–Sobolev inequality its normalized `L^{q'}(Q)` norm is `O(1)` as soon as `1/q' >= 1/p - 1/d`, which is the hypothesis. (If `d = 1` the term is bounded; if `p >= d` every `q' < infty` is allowed.)
- *On `2Q \ Q`.* `eta` vanishes near `dQ`, so `|T b~| <= C_theta |Q|^{-1} int_Q |b| = O(1)`.

So `b~` is a *buffered* `(p,q')`-accretive system for `T`. The same argument for `T*` uses `1/p' >= 1/q - 1/d`, which is the same condition. Now apply T. Hytönen, F. Nazarov, *The local Tb theorem with rough test functions*, Adv. Math. 372 (2020), 107306, DOI 10.1016/j.aim.2020.107306, arXiv:1206.0907, Theorem 2.10 in the numbering of arXiv version 2 (Theorem 2.2 on our sheet): buffered systems suffice for all `p, q` in `(1,infty)`. QED

## 0.3 Growth of reflectionless measures (N055, and a case of N052(a))

**Proposition C.** Let `s > 1` be a non-integer in range (R), and let `mu != 0` be a `Lambda`-nice reflectionless measure for `R^s`. Write `M(R) = mu(B(0,R))`.
- (i) For every `b < 2s/(s+2)`: `limsup_{R -> infty} R^{-b} M(R) = infty`.
- (ii) For every `b < s/(s+1)`: `M(R) >= R^b` for all large `R`.

For `1 < s < 2` the exponent in (i) exceeds `s/2`, so Question 10.4 has a positive answer along a sequence of radii. In (ii) the exponent is below `s/2`; it improves our `(s-1)/(s+3)`. By (i), a nice reflectionless measure with `M(R) = O(R^b)`, `b < 2s/(s+2)`, is zero, which is a case of N052(a).

**Proof of (i).** Suppose `M(R) <= C_0 R^b` for `R >= 1`.
- *Preparation.* `R^s_mu` is bounded on `L^2(mu)` (Jaye–Nazarov I, Lemma 7.1, and the T1 theorem). So the Wolff energy bound holds by Section 0.1, and `mu(B(x,r)) r^{-s} -> 0` as `r -> 0` for `mu`-a.e. `x`. Since `b < s`, `int (1+|x|)^{-s} dmu < infty`, and reflectionlessness says that `R^s mu = A` on `mu`, a constant, in the weak (antisymmetrized) sense.
- *Cut-off.* Fix a small `kappa`. There are arbitrarily large `R` with `M((1+kappa)R) <= (3/2) M(R)`. Let `chi = 1` on `B_R`, `chi = 0` off `B_{(1+kappa)R}`, `|grad chi| <= C/(kappa R)`, and `nu = chi mu`. On `nu`, in the weak sense, `R^s nu = chi A - c(x)` with `c(x) = int K(x-y)(chi(x)-chi(y)) dmu(y)`. Growth and the mass bound give `|c| <= C (R^{-1} M(6R)^{1/s} + R^{b-s})`.
- *Right side.* By antisymmetry `int R^s nu dnu = 0`. So `int |R^s nu|^2 dnu = int |R^s nu - A|^2 dnu - |A|^2 nu(R^d)`. This is at most `|A|^2 [ (1+e) mu(B_{(1+kappa)R} minus B_R) - mu(B_R) ] + C_e int |c|^2 dnu`. The bracket is negative. The last term is `O(R^{b+2b/s-2}) + O(R^{3b-2s})`, which tends to `0`.
- *Left side.* Apply Section 0.1, Steps 1–3, to mollifications of `nu`. Because the density of `nu` vanishes a.e., the mollified energies converge to `int |R^s nu|^2 dnu`. The degree `l = 0` part of `I` dominates the square function of `t d/dt Theta(x,t)`, where `Theta(x,t) = t^{-s} int phi(|x-y|/t) dmu(y)`; here one uses `B_0(xi) >= c xi^2 (1+|xi|)^{-N}`. So this square function vanishes for `mu` at almost every point, and `Theta(x,t)` does not depend on `t`. As `t -> infty` it tends to `0`, because `b < s`. So `mu = 0`, a contradiction.

**Proof of (ii), sketch.** Suppose `M(R) <= R^b` for one large `R`. Cut at a radius `rho` close to `R^beta`. The far field is a constant plus an error `O(M(R) rho^{-s} + rho/R)`. The right side is now at most `C M(R) [ rho^{-2} M(R)^{2/s} + M(R)^2 rho^{-2s} + rho^2 R^{-2} ]`. It tends to `0` for a suitable `beta` if `b < s/(s+1)`. The left side is bounded below by a positive constant that depends only on `mu`, unless `Theta(x,t)` is constant in `t`; in that case `M(R)` is comparable to `R^s`.

*To be checked:* the convergence of the mollified energies (zero density, Cotlar's inequality, dominated convergence).

---

# 1. Problem blocks

General searches used for several problems (arXiv API on 21 December 2026, number of hits in brackets):
- New postings 15–21 December 2026: math.CA (69), math.AP (320), math.FA (127), math.MG (71), math.CV (66), math.DG (169), math.PR (199), math.CO (408), math.DS (135), math.NT (200), math-ph (210), math.OA (43), math.OC (177), math.SP (31). All 1,844 titles were filtered by about 35 key words and the math.CA list was read in full. Relevant: arXiv:2612.32079 (see above) and arXiv:2612.24157 (Bate–Hyde–Schul, *Uniformly rectifiable metric spaces: Weak constant density planes are UR*; abstract only; no Riesz transforms).
- `abs:"Riesz transform"` since 1 September 2026 (58); `reflectionless` with Riesz, rectifiability or Calderón–Zygmund, all years (4); `"Wolff energy"` or `"Wolff potential"` with Riesz (11); `"uniformly rectifiable"` since September (6); `"uniform rectifiability"` since September (2); `"signed Riesz kernels"` or `"vector-valued Riesz"` (7); `"fractional Riesz transform"` (8); `"Lipschitz harmonic capacity"` or `"Lipschitz caloric capacity"` (6).
- The preprint hub hexagonmath.org through its query interface: rectifiable (8), unrectifiable (0), reflectionless (0), Favard (1), Buffon (1), four-corner (1), "Riesz transform" (3), "Cauchy transform" (5), "local Tb" (0), Wolff (6), "maximum principle" with Riesz (0), "analytic capacity" (0), "David-Semmes" (0), "uniformly rectifiable" (0), "singular integral" (5). Only the known N038/N040 preprint is relevant.
- A public tracker of AI-assisted claims (1,546 entries, searched by key word): one entry for this batch, the known one for N046, still marked as not checked by any independent mathematician.
- Not available: OpenAlex search (shared daily budget exhausted), Semantic Scholar (HTTP 429), Math-Net author pages (HTTP 403).

## N041 — Mateu–Prat–Verdera conjecture
- **Translations.** Potential theory (vector Riesz capacity against nonlinear capacity); calculus of variations (Weiss and Almgren monotonicity, scaling about a point); PDE (`(-Delta)^{(d+1-s)/2} u = c mu`, stationary measures of a Riesz interaction energy); harmonic analysis on the cone (Mellin transform and spherical harmonics); free-boundary problems.
- **Searches.** Web: non-integer Riesz transform and Wolff energy, theses 2024–2026; vector-valued Riesz capacity, bilipschitz invariance 2023–2025; monotonicity formulas for stationary Riesz energies; "positive formula for the L^2 norm of the Riesz transform of a measure"; Farag's paper. arXiv: the general list.
- **Papers opened.** [JNT18] (the decisive one). [CPT]. Adams–Eiderman, arXiv:1012.2877: the lower bound of the Riesz norm by the Wolff energy "for non-integer s in (1,d) remains open". Fazly–Shahgholian, *Monotonicity formulas for coupled elliptic gradient systems* (monotonicity through higher-order extensions; no application to singular integrals). Abstract only: Prat, arXiv:1007.2122 (semiadditivity of the vector Riesz capacities for `0 < s < d`; not the comparison with the nonlinear capacity).
- **Verdict.** SOLVED BY COROLLARY in range (R): for non-integer `s` in this range, Theorem A and [JNT18, Theorem 1.3] give exactly the measure form of the conjecture (`mu` non-atomic, `R^s_mu` bounded, so `W(mu,Q) <= C mu(Q)` for every cube, `C` depending on `d`, `s` and the operator norm). This includes all of `(1,d-1)` for `d <= 11`, and `1 < s < 3` in every dimension.
- **Open.** Outside range (R): `d >= 12` and middle `s`. For `d = 12` and `5.355 < s < 6.645`, and more generally where the digamma condition of Step 3 fails, the form `I(y)` is not positive and has to be modified by terms whose integral is zero; see lead 1.

## N045 — Unboundedness for s-dimensional measures, non-integer s
- **Translations and searches.** As N041; also "finite square function implies integer dimension", "principal values", "removable sets".
- **Match check.** Let `mu` be finite, `mu(B(x,r)) <= Lambda r^s`, `H^s(supp mu) < infty`, `R^s_mu` bounded, `s` non-integer in range (R). By N041 the Wolff potential is finite `mu`-a.e., so `mu(B(x,r)) = o(r^s)` `mu`-a.e., and `mu = 0` by the density theorem.
- **Verdict.** SOLVED BY COROLLARY in range (R), so in all of `(1,d-1)` for `d <= 11`. Open: outside range (R).

## N046 — David–Semmes problem in codimension greater than one
- **Translations.** Quantitative rectifiability (corona, weak geometric lemma), free boundaries (excess decay), square functions.
- **Searches.** Web: Guy David's problem in all dimensions ("bounded Riesz transform implies finite square function"), 2024–2026; reflectionless measures, 2026. They return the known preprint and Tolsa's survey for the International Congress, no independent check. The tracker of claims and the general list.
- **Papers opened.** The 2026 preprint (DOI 10.83295/x64v-efgw): introduction and proof outline. Its mechanism is different (propagation of flatness by an energy of normalized heights, then a packing argument); it contains no monotonicity formula or energy identity of the type used here.
- **Match check.** Let `mu` be `n`-AD-regular with `R^n_mu` bounded, `2 <= n <= d-2`, in range (R). Theorem A gives `S_mu` bounded; [JNT18, Theorem 1.2] gives `J(mu,Q) <= C mu(Q)`. For AD-regular measures this is condition (iii) of the sheet, which is equivalent to uniform rectifiability by David–Semmes 1991.
- **Verdict.** SOLVED BY COROLLARY in range (R): for all `n` if `d <= 11`, for `n = 2, 3, d-3, d-2` in every dimension, and for `n = 4, d-4` if `d <= 15`, `n = 5, 7` if `d = 12`. For the other `n` the only source is still the recorded unrefereed claim. In codimension one the same argument gives a short second proof of the Nazarov–Tolsa–Volberg theorem.

## N037 — Curvature-type criterion for the m-dimensional Riesz transform in R^n
- **Translations.** "Multidimensional Menger curvature": the form `I(y)` of Section 0.1 is a non-negative substitute for `c^2(mu)`, since `int |R^m mu|^2 dmu = int I dmu`.
- **Match check.** The integrands of the sheet's `J_m(mu,Q)` and of the Jones energy of [JNT18, (1.5)] coincide: both equal `r^{-2m} mu(Q ∩ B(x,r)) inf_L int_{Q ∩ B(x,r)} (dist(y,L)/r)^2 dmu(y)`. So for integer `1 < m < n-1` in range (R) the condition is necessary by Theorem A and [JNT18, Theorem 1.2]. It is sufficient by Girela-Sarrión.
- **Verdict.** SOLVED BY COROLLARY in range (R) (all `m` if `n <= 11`). Open: outside range (R).

## N050 — Rectifiability from a bounded n-Riesz transform, no AD-regularity
- **Match check.** Let `0 < H^n(E) < infty` with `R` bounded on `L^2(H^n|_E)`, and `mu = H^n|_E` (so `0 < Theta^{n,*}(x,mu) < infty` for `mu`-a.e. `x`). By Theorem A and [JNT18, Theorem 1.2], `J(mu,Q) <= C mu(Q)`. Take a large cube `Q`. The integrand of `J` is `beta_{mu,2}(x,r)^2 mu(B(x,r))/r^n` with the normalization of [AT15], so the hypothesis of [AT15, Theorem 7.1] holds with `p = 1`, and `E` is `n`-rectifiable. No assumption on the lower density is needed: the vanishing-lower-density step, open in codimension greater than one, is bypassed.
- **Verdict.** SOLVED BY COROLLARY in range (R) (all `n` if `d <= 11`). Open: outside range (R).
- **Searches.** The general list; web: Guy David's problem, "bounded Riesz transform implies finite square function", all dimensions, 2024–2026.

## N056 — Homogeneous odd kernels and the Wolff energy
- **Match check.** The components of `x/|x|^{s+1}` are homogeneous odd kernels, so the hypothesis contains the boundedness of `R^s_mu`, and N041 applies.
- **Verdict.** SOLVED BY COROLLARY in range (R). Open: outside range (R). There the extra kernels may help: the form of Section 0.1 can be written for each homogeneous kernel, and only the sum over a family has to be positive.
- **Searches.** arXiv: `"homogeneous kernels"` with `"non-doubling"` (0); `"odd kernels"` with `"singular integrals"` and measures (2, both known).

## N049 — Local Tb theorem without buffering
- **Translations.** Commutators with Lipschitz functions; boundary layers and Hardy inequalities; layer potentials; minimal cuts between two sets.
- **Searches.** arXiv: `"local Tb"` (28, all titles read), `"local T(b)"` (7). Web: "local Tb theorem unbuffered super-duality range 2025 2026".
- **Papers opened.** Hytönen–Nazarov (Theorems 2.10, 2.13, Lemma 3.2; Remark 2.11 ends "Our argument still requires the buffering for general exponents"). H. Martikainen, M. Mourgoglou, X. Tolsa, *Improved Cotlar's inequality in the context of local Tb theorems*, J. Funct. Anal. 274 (2018), 1255–1275, DOI 10.1016/j.jfa.2017.12.013, arXiv:1512.02950 (they call the buffer "the final barrier for the full solution of S. Hofmann's problem"). Merlo–Mourgoglou–Puliatti, arXiv:2610.40135v2 (Corollary 1.5 repeats the range of Martikainen–Mourgoglou–Tolsa). Auscher–Routin, *Local Tb theorems and Hardy inequalities*, arXiv:1011.1747v2 (Theorem 3.1 has a weak boundedness hypothesis for `1/p+1/q > 1`; the introduction even says "we think that the statement proposed in [Ho2] is not correct for exponents close to 1", an opinion that Proposition B contradicts for `d = 1`). By text search also Hofmann, arXiv:0705.0840, Lacey–Vähäkangas, arXiv:1209.4161, Hytönen–Martikainen, arXiv:1011.0642, Lacey–Martikainen, arXiv:1310.8531. In none of these texts did I find the test function `b_Q` multiplied by a cut-off that vanishes near `dQ` (Hofmann uses a cut-off for `1_{Q^c}` in one error term).
- **Verdict.** SOLVED BY COROLLARY for `1/p + 1/q <= 1 + 1/d` by Proposition B (Section 0.2), for general kernels. For `d = 1` this is the whole problem. The known range, `p, q <= 2` and `1/p + 1/q < 1 + 1/(d max{p,q})`, is strictly smaller. Open: `d >= 2` and `1/p + 1/q > 1 + 1/d`.

## N051 and N052 — Reflectionless measures
- **Translations.** Free boundaries: in codimension one a reflectionless measure is `mu = Delta u / |S^{d-1}|`, where `u` is Lipschitz and *stationary harmonic*, that is `div(2 grad u ⊗ grad u - |grad u|^2 I) = 0`. Segregated configurations with the reflection law `|grad u_i| = |grad u_j|`. Two-valued harmonic functions. `Z/2`-harmonic 1-forms in gauge theory (the pair `±grad u`). Limiting vorticities in Ginzburg–Landau theory. Charged surfaces with zero net force. Vortex sheets.
- **Searches.** Web: stationary harmonic functions whose Laplacian is a measure; Liouville theorems for segregated configurations; surfaces in electrostatic equilibrium; `Z/2`-harmonic forms with bounded norm. arXiv: `"stationary harmonic"` with `"Radon measure"` (1), `"stationary two-valued"` (2), `"reflection law"` with nodal (1), `"limiting vorticity"` with Ginzburg–Landau (6), `Z_2`-harmonic (27), `"vortex sheet"` with steady and rigidity (3), `"symmetric measures"` with `"singular integrals"` (1).
- **Papers opened.**
  - L. Cheng, L. Wang, *A regularity theory for stationary two-valued harmonic functions*, arXiv:2503.23318: Theorem 1.3, Propositions 6.4 and 6.11.
  - H. Tavares, S. Terracini, Calc. Var. 45 (2012), 273–317, DOI 10.1007/s00526-011-0458-z: nodal sets under a weak reflection law.
  - R. Rodiac, SIAM J. Math. Anal. 48 (2016), DOI 10.1137/15M1021155: the plane.
  - J. Pham (University of Warsaw), conference abstract 2025: the same question in higher dimensions, "work in progress".
  - N. Soave, S. Terracini, arXiv:1404.7288: entire solutions of linear growth are one-dimensional.
- **New partial result (codimension one, no AD-regularity).** Let `mu != 0`, `mu(B(x,r)) <= Lambda r^{d-1}`, be reflectionless for `R^{d-1}`, and let `u` be its renormalized potential, with the constant value of the field subtracted. *If `u` is constant on `supp mu`, then `mu` is a multiple of `H^{d-1}` on a hyperplane.*
  Derivation:
  - `grad u` is bounded [B. Jaye, F. Nazarov, *Reflectionless measures for Calderón–Zygmund operators I: general theory*, J. Anal. Math. 135 (2018), DOI 10.1007/s11854-018-0047-6, arXiv:1409.8556, Corollary 7.2 of the arXiv version], and the reflectionless condition says that `div(2 grad u ⊗ grad u - |grad u|^2 I) = 0`.
  - `v = |u - c|` is non-negative, Lipschitz, subharmonic and stationary, and `v Delta v = 0`. So `v` is in the class of Cheng–Wang.
  - At a point of `supp mu` the Almgren frequency is at least `1` for small radii, because `v` is Lipschitz and `v = 0` there. It is at most `1` for large radii, because `v` grows linearly. By monotonicity it is constant, and `v` is homogeneous of degree one (Proposition 6.4). So `v(x) = c_1 |e.(x-x_0)|` (Proposition 6.11).
- **Consequence for N051 and N052(b), `n = d-1`.** `mu` is flat if it is AD-regular and `supp mu` carries a weak `(1,p)`-Poincaré inequality for some `p`. Reason: the support is rectifiable (Nazarov–Tolsa–Volberg), and at a.e. point the blow-up of `u` is a multiple of the distance to the tangent plane. So the pointwise Lipschitz constant of `u|_{supp mu}` is `0` a.e., and `u` is constant on the support. No separation property is needed. The class contains supports that are not known in advance to bound a domain, for example linearly locally contractible AD-regular topological hypersurfaces (Semmes).
- **Verdict.** PARTIAL – NEW RESULT for `n = d-1` (N051, N052(b)), and for N052(a) with non-integer `s > 1` in range (R) under a growth bound (Proposition C(i)). NO CHANGE otherwise. Theorem A does not classify reflectionless measures: a localized form of the identity gives flatness only at most points and scales. See leads 2 and 5.

## N055 — Growth of reflectionless measures
- **Translations.** Virial identities; tidal fields and equilibria of gravitating clusters; energy of non-compact equilibria.
- **Searches.** The general list; arXiv: `"interaction energy"` with `"dimension of the support"` (0), `"Liouville theorem"` with `"fractional Laplacian"` and `"higher order"` (1).
- **Verdict.** PARTIAL – NEW RESULT by Proposition C (Section 0.3). Nothing in the literature. Open: the exponent `s/2 + epsilon` for all large `R`; `s >= 2`; integer `s`.

## N047 — Maximum principle below codimension one
- **Translations.** Electrostatics (is the field largest on the charge?); scalar potential theory (Ugaheri, Wallin 1966: a Hölder condition on the potential against growth of the measure); Riesz gases; obstacle problems for higher-order fractional Laplacians.
- **Searches.** Web, in English and Russian (Eiderman, Nazarov, Zapiski POMI 2025–2026); arXiv: `"maximum principle"` with `"Riesz potential"` (4), `"monotonicity formula"` with `"higher order"` and `"fractional"` (3).
- **Papers opened.** Eiderman–Nazarov 2018. Eiderman's abstract of 7 December 2026 (open; "latest results in 2018"). Wallin, Math. Scand. 19 (1966), 151–160 (Hölder exponent below one for the scalar potential; not the gradient). Abstract only: Danielli–Haj Ali–Petrosyan, arXiv:2305.07201 (obstacle problem for `(-Delta)^s`, `1 < s < 2`, with a continuity principle and a maximum principle for scalar Riesz potentials; not the vector field).
- **Verdict.** NO CHANGE. The broader wish of the sources (a substitute that serves the Eiderman–Nazarov–Volberg and Nazarov–Tolsa–Volberg schemes for `s < d-1`) is met by Theorem A in range (R), since the two target theorems follow without a maximum principle.

## N038 and N040 — Favard length of the four-corner set
- **Translations.** Measure of `C_n + t C_n`; products of cosines and Riesz products; covering multiplicity; random walks with rational directions; visibility; tilings with four digits.
- **Searches.** arXiv: `"Favard length"` (29), Buffon needle (19), `"four-corner Cantor"` (11), visible parts of self-similar sets (5). Web: independent verification of the December claim. Hub: version 2 is the latest (a request for version 3 returns 404).
- **Papers opened.** Peng–Tang–Zheng, hub preprint 2612.01998v2, 28 pp.: Theorem 1.1, method and the section on verification. The authors write that a clean build and a fresh replay of the certificates "remain unverified". A public ledger of claims (entry of 14 December) says "no independent matching check identified".
- **Verdict.** NO CHANGE for both (claimed, unrefereed, AI assistance disclosed). The paper has a readable analytic part (a Laplace transform estimate for the covering multiplicity near slope `1/2`; an integrable bound for reciprocal energy increments elsewhere). For N040 a much weaker bound would suffice, so checking that part is a realistic task; see lead 6.

## N053 — AD-regular example for the kernel z-bar/z^2
- **Translations.** Third harmonic of the Cauchy kernel; Mattila's symmetric measures; odd kernels in Heisenberg groups; bianalytic functions.
- **Searches.** Web: "bar z/z^2 AD-regular purely unrectifiable 2025 2026"; the kernel together with Huovinen's transform, 2025–2026. arXiv: `"singular integral"` with unrectifiable (4), `"purely unrectifiable"` since June 2025 (5), `"purely unrectifiable"` with `"singular integral"` (3), Huovinen (2). All hits are known from the first sweep.
- **Papers opened.** V. Chousionis, S. Li, L. Zhang, *On singular integrals with non-negative kernels in the Heisenberg group*, arXiv:2605.17680 (May 2026), Theorem 1.6: a 1-Ahlfors regular purely 1-unrectifiable set with an `L^2`-bounded singular integral. The kernel is non-negative and the group is not the plane; it does not transfer. Chunaev's thesis (TDX 663827): the known window for `k_t`.
- **Verdict.** NO CHANGE.

## N054 — Vanishing principal-value Cauchy transform
- **Translations.** Critical measures and S-curves; quadratic differentials; stationary harmonic functions (Rodiac); reflectionless Jacobi operators.
- **Searches.** Web: critical measures and Cauchy transforms, 2026; "Koide reflectionless measures". arXiv: `"Cauchy transform"` with measure since September 2026 (5), `"quadratic differential"` with `"Cauchy transform"` (4), `"principal value"` with Cauchy and vanish (1), `"critical measures"` (148, mostly unrelated).
- **New items for the sheet.**
  - The question appears as Problem 5.1 in *Orthogonal Polynomials and Approximation Theory: some open problems* (list on W. Van Assche's page, KU Leuven; posed by Rakhmanov and Martínez-Finkelshtein). A weaker form asks about measures absolutely continuous on finitely many analytic arcs. Koide's preprint (figshare, DOI 10.6084/m9.figshare.35233315, 5 December 2026) answers this weaker form negatively as well, if correct: its example is absolutely continuous on one interval.
  - Jaye–Wang, arXiv:2606.24461 (see N058), Proposition 7.10 and Appendix B: a positive measure is called Cauchy-flat if `int (z-xi)^{-2} dnu(xi) = 0` off its support, that is, if its (renormalized) Cauchy transform is constant on each component of the complement. If it has linear growth, a support with empty interior and finitely many complementary components, these components are convex polygons, and the measure is a positive combination of arclength on their sides (its logarithmic potential is a maximum of finitely many affine functions). This is a different condition from vanishing principal values on the support, so it does not decide N054.
  - Long Li, *Reflectionless measures with singular continuous components on Widom sets*, arXiv:2609.27133v3 (15 November 2026), completes the Nazarov–Volberg–Yuditskii program: an atomless reflectionless measure with a singular continuous part on a set of zero length. There "reflectionless" means a condition at Lebesgue-a.e. point of the set, not at `nu`-a.e. point. So the measure is not a solution of N054, and there is no conflict with item (2) of our progress section.
- **Verdict.** NO CHANGE.

## N058 — Direct proofs between square functions and singular integrals
- **Translations.** Transference by Mellin multipliers; random signs; quasi-orthogonality.
- **Searches.** arXiv: `"Jones"` with `"square function"` and `"Riesz transform"` (0), `"non-doubling"` with `"square function"` and rectifiability (0), `"square function"` with `"singular integral"` and `"non-doubling"` since 2024 (0); titles citing the source were read in the first sweep. Web: "square function estimate implies boundedness of singular integrals directly, without rectifiability", 2025–2026.
- **New neighbouring paper.** B. Jaye, T. Wang, *The usual square function on weakly flat sets*, arXiv:2606.24461 (23 June 2026), read in part. It treats the usual square function of the Cauchy single layer, `int_{C \ E} |int f(xi)(z-xi)^{-2} dmu(xi)|^2 dist(z,E) dm_2(z)`, for measures without AD-regularity. Theorem A: the estimate, positive finite upper density and weak flatness imply rectifiability. Theorem D: without a flatness condition this fails. The proof goes through a Lipschitz graph and a blow-up, so it is not a direct implication of the kind asked for.
- **Remark.** Theorem A gives a new direct implication in range (R): `R^s_mu` bounded implies `S_mu` bounded, without geometry. The converse directions asked for in the problem are not covered.
- **Verdict.** NO CHANGE.

## N060 — Reflectionless measures, d-1 < s < d, no growth condition
- **Translations.** One-dimensional Riesz gas with periodic or half-line equilibria; `s`-harmonic functions on half-spaces; sliding equilibria.
- **Searches.** arXiv: `"one-dimensional Riesz gas"` (1), equilibrium configurations with Riesz and periodic (0), `"nonlocal minimal"` with `"half-space"` (6). Web: critical points of Riesz energies and supports of stationary measures; classification of measures with vanishing Riesz transform, 2025–2026 (no classification without the growth condition found).
- **Papers seen (abstract only).** Pei, *Uniform displacement bounds and Gibbs limits for periodic one-dimensional Riesz gases*, arXiv:2609.28503 (displacement bounds and Gibbs limits at positive temperature; no classification of equilibria).
- **Verdict.** NO CHANGE; our partial results are not anticipated.

---

# 2. Promising leads (for the constructors)

1. **Theorem A for `d >= 12` and middle `s`** (the only cases left; Step 3 covers range (R)).
   - Numerically only `l = 0` is negative for `12 <= d <= 17`, near `xi = 0`; `l = 1` joins from `d = 18` and `l = 2` from `d = 21`. So the form `I(y)` must be changed.
   - Other representations of `int |R^s mu|^2 dmu` are available: one may add antisymmetric terms such as `(v_b(x)-v_b(y)) |x-y|^{-(2s-b)}` with `v_b = |x|^{-b} * mu`, `s-1 < b < s`, whose integral is zero. For integer `s` such terms cannot help at `xi = 0`, because the total must vanish on planes; there one has to use the average over `y`.
   - A complete answer would settle N037, N041, N045, N046, N050 and N056.
2. **N051 and N052(b) for n = d-1, all AD-regular measures.** Claim: *every non-zero (d-1)-AD-regular reflectionless measure in `R^d` is flat.* Plan:
   - (i) `u` attains its minimum on `supp mu`: flat, by the Weiss formula of Section 0.1 and Section 1 (then `u` is homogeneous about every point of the support).
   - (ii) An epsilon-regularity lemma where `|grad u|` is almost maximal: if `|grad u| <= m` in `B_2` and `u` is close to `m|x_d|` in `B_2`, then `u` is constant on `supp mu ∩ B_{1/2}`, and this set is a smooth graph. This is the step that needs a full proof. Two identities from `div T = 0`, `T = 2 grad u ⊗ grad u - |grad u|^2 I`, should give it. With `q = (m^2 - |grad u|^2) + 2(|grad u|^2 - u_d^2) >= 0` and the test field `x_d eta e_d`: `int q (eta + x_d eta_d) = 2 int x_d u_d grad' u . grad' eta`. With a test field `Y(x')` tangent to the hyperplane: `4m int (u(x',0)-c) div' Y dx'` equals an integral of quadratic errors. After the linear terms are removed, the volume of the non-flat spots is bounded by the square of the excess, the levels of `u` are constant to leading order, and one iterates. A recent improvement of flatness for stationary, not minimizing, objects: K. Wang, Y. Wang, *Improvement of flatness for stationary nonlocal minimal surfaces*, arXiv:2612.16649 (10 December 2026; abstract only).
   - (iii) Given (ii), `|grad u|^2` is subharmonic in `R^d` (in the viscosity sense at singular points: a blow-up at a point where a smooth function touches from above has maximal `|grad u|`, hence is flat). So it tends in average to its supremum, all blow-downs are flat, `u` is constant on the support near infinity, the minimum is attained, and (i) applies.
3. **N055, better exponents.** In the proof of Proposition C the commutator `c(x)` is estimated by its supremum. If `int W^nu dnu <= C int |R^s nu|^2 dnu` for finite `nu` (this would follow from a smooth version of [CPT], Theorem 1.1, and Section 0.1), its small scales can be absorbed. This gives the exponent `2s/3 > s/2` in (i) for every non-integer `s` in range (R), and `2s/(s+3)` in (ii).
4. **N049 beyond `1/p + 1/q = 1 + 1/d`.** Replace `b_Q` by its Calderón–Zygmund good part at height `lambda`. The test functions become bounded, and the new error in `T b` is at most `lambda^{1-p+} ||T||`. If the constant in the local Tb theorem depends linearly on `||b^2||_{p'}`, the error can be absorbed when `1/p + 2/q < 2` or `2/p + 1/q < 2`, a range that does not depend on `d`. To prove: a local Tb theorem with that explicit dependence.
5. **N052(a) and N047 for non-integer s in range (R).** For a reflectionless `mu` the identity reads `I(y) = -int (u(x)-u(y)) |x-y|^{-s-1} dmu(x)`, truncated at large scales. So `u` restricted to the support is superharmonic for a jump kernel of order one, and `mu = 0` if `u` attains its minimum on the support. Missing: the case where the infimum is not attained. A proof would also give the maximum principle for these `s` by the compactness argument of Eiderman–Nazarov 2018.
6. **N040 from a small-ball estimate.** Let `A, B` be independent copies of `3 + sum_j e_j 4^{-j}`, where `e_j` is `-3, 0, 3` with probabilities `1/4, 1/2, 1/4`, and let `D(z) = (1/4) E[(A+B) delta(z - A/(A+B))]`, a density comparable to that of the ratio `A/(A+B)`. Claim to prove: *`|{z : D(z) < delta}| <= C delta^a` on the relevant interval of slopes, for one `a > 1/3`.*
   - *Why it suffices.* Lemmas 3.1 and 4.1 of hub preprint 2612.01998v2 (three pages, no computer certificates; I followed the proof of Lemma 4.1 line by line, not that of Lemma 3.1) give, outside a set of slopes of measure `O(n^{-2})`, `n |proj K_n| <= C (1 + E/D)` with `||E||_1 = O(log n)`. So `Fav(K_n) <= C delta^a + C log n/(n delta)`, that is, exponent `a/(1+a)` up to logarithms, and this exceeds `1/4` exactly when `a > 1/3`.
   - *Evidence.* Near the exceptional slope `1/2` the preprint shows `D ~ |slope - 1/2|`, so `a = 1` there. Its computer-assisted Proposition 4.2 gives integrability of `1/D` elsewhere, so also `a = 1`.
   - *Idea.* Every line in question meets the product Cantor set (thickness 2), so one path of the refinement equation always survives with weight at least `1/4` per step. One needs a lower bound for the chance that it reaches a region of positive density.

---

# 3. Corrections after the report (21 December 2026, 22:55 PT)

- **N051/N052(b).** The preprint of Cheng and Wang, arXiv:2503.23318, used in the derivation above, was **withdrawn by its authors** (version 2, 16 May 2025). Their stated reason is not an error: "The main result of this paper has already been proved in [Tavares-Terracini, CVPDE, 2012] and [Tavares-Terracini-Verzini, CPAM, 2010]". I had read version 1 and had missed the withdrawal. Nobody should cite this preprint on a sheet.
- The derivation is replaced by a self-contained proof (monotonicity formula of Weiss) in `targets/constant-potential-flat/constructor_A.md`, Theorem 3, which needs neither that preprint nor AD-regularity. Theorem 1 of the same file claims the full classification for `n = d-1` (in audit). So lead 2 of Section 2 is superseded.
