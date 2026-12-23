Curated by Paata Ivanisvili

# N113 (and N112, N108): Busemann-Petty problems 8 and 5, and fixed points of the projection body operator, for bodies of revolution

Problem ids: N113 (red sheet, "No progress yet"), N112 (half sheet, remaining question for bodies of revolution), N108 (half sheet, first item under "Still open"). Role: constructor A, sixteenth pass, area D2.
Times (PT, 21 December 2026): started 14:35; target fixed 14:45; first proof (even `n` only, by counting sign changes) 14:56; replaced by the present proof 15:04; last change: see the end of the file.

**Status: PROVED** (theorems in a natural special case; both problems stay open for general bodies).
* **Theorem 1 (Problem 8, N113).** For every `n >= 3`, every origin-symmetric convex **body of revolution** in `R^n` that satisfies `S_K = C A_K^{n+1} sigma` (equation (2) of the sheet, in the weak sense of the sheet) is an ellipsoid. No smoothness or
  closeness to the ball is assumed.
* **Theorem 2 (Problem 5, N112).** For every `n >= 3`, every origin-symmetric convex body of revolution in `R^n` with `h_K A_K = const` is an ellipsoid, again without further assumptions. New for odd `n` (also `n = 3`); for even `n` it is known from the N112 sheet, items (vi), (vii).
* **Theorem 3.** For every `n >= 2` and every solution `K` of Problem 8 (no symmetry assumption beyond `K = -K`): `|IK||(IK)°| <= |K||K°|`, equality only for ellipsoids.
* **Theorem 4** (extension). Problem 8 has a positive answer for all bodies in `R^p x R^q`, `p+q = n >= 3`, invariant under `O(p)xO(q)`; so has Problem 5 for such bodies with `C^2` boundary of positive curvature (`p,q >= 2`).

* **Theorem 5 (N108).** For every `n >= 3`, every strictly convex body of revolution in `R^n` with `Pi^2K = cK` is an ellipsoid. With item (iv) of the N108 sheet: in `R^3` the bodies of revolution with `Pi^2K = cK`, in particular with `Pi K = TK`, are exactly the ellipsoids and the circular cylinders.

What is **not** claimed: anything for `n >= 3` about bodies without these symmetries, except Theorem 3.

**Idea of Theorems 1 and 2.** Let `phi` be the angle between a normal and the axis. If `h_K` is a decreasing function of `phi` in `[0,pi/2]`, then the radial function decreases with the angle from the axis, so the central section `theta_phi^perp` grows with `phi`, and the equation gives back that `h_K` decreases, but now *strictly*. On the other hand
both equations are invariant under the maps `diag(1,...,1,lambda)`, and these can be used to make `h_K` monotone in such a way that the monotonicity is *not* strict somewhere. So `h_K` is constant.

---

## 1. Claim ledger

| # | Claim | Tag |
|---|---|---|
| 1 | Theorem 1: Problem 8 has a positive answer for bodies of revolution, all `n >= 3` | [proved], self-contained |
| 2 | Theorem 2: Problem 5 has a positive answer for bodies of revolution, all `n >= 3` | [proved], self-contained (uses uniqueness for Abel's integral equation) |
| 3 | Theorem 3: `\|IK\|\|(IK)°\| <= \|K\|\|K°\|` for solutions of Problem 8, `n >= 2`, equality iff ellipsoid | [proved], given Busemann's convexity theorem, Minkowski's inequality, Petty's theorem |
| 3a | Planar case of Problem 8 (known, Petty 1955); Conjecture S of the N112 paper implies a positive answer to Problem 8 | [proved], corollaries of Theorem 3 |
| 4 | Theorem 4(a): Problem 8 for `O(p)xO(q)`-invariant bodies, `p,q >= 1`, `n = p+q >= 3` | [proved], given Caffarelli's interior `C^{2,alpha}` theorem and the strong maximum principle |
| 4b | Theorem 4(b): Problem 5 for `O(p)xO(q)`-invariant bodies, `p,q >= 2`, boundary `C^2` with positive curvature | [proved] |
| 5 | Theorem 5: strictly convex bodies of revolution with `Pi^2K = cK` are ellipsoids, `n >= 3` ("Lemma S" of the N108 target) | [proved], self-contained; the Corollary uses items (i), (iv) of the N108 sheet |
| 6 | Problems 5 and 8 for general bodies, `n >= 3`; the full classification in N108 | [open] |

Theorems 1, 2, 3, 5 are independent of each other; Theorem 4 uses Step 1 of Section 4. **If time is short, audit Theorem 1 (Sections 2-4) first**; it is one page.

---

## 2. Setting

`sigma` is the surface measure on `S^{n-1}`, `kappa_m = |B^m|`. For an origin-symmetric convex body `K` in `R^n`: `h_K`, `rho_K` support and radial function, `S_K` surface area measure, `A_K(theta) = |K n theta^perp|_{n-1}`, `IK` the intersection body, `rho_{IK} = A_K`. The two equations are

(P8) `S_K = C A_K^{n+1} sigma` for some `C > 0`;  (P5) `h_K A_K = C` on `S^{n-1}` for some `C > 0`.

**Linear invariance** [ANRY21, Sections 1, 2]. If `K` satisfies (P8) or (P5), so does `TK` for `T` in `GL(n)` (with another constant). Proof: `I(TK) = |det T|T^{-t}IK`. (P5) says `(IK)° = C^{-1}K`, and `(T^{-t}IK)° = T(IK)°`. For (P8) let `g` be continuous and 1-homogeneous; then
`int g dS_{TK} = |det T| int g(T^{-t}theta)dS_K(theta) = C|det T| int_S g(T^{-t}theta)rho_{IK}^{n+1}d sigma = C(n+1)|det T| int_{IK}g(T^{-t}x)dx`, and the substitution `x -> T^{-t}x` turns this into `C|det T|^{1-n} int_S g rho_{I(TK)}^{n+1}d sigma`.

**Bodies of revolution.** Let `n >= 3` and let `K` be origin-symmetric, convex and invariant under the rotations about the `e_n`-axis; then it is also invariant under `x_n -> -x_n`. Angles are measured from the axis: `theta_phi = sin(phi)e_1+cos(phi)e_n`. Let `M = K n span(e_1,e_n)` (symmetric in both axes), with coordinates `(x,z)`, and
`h(phi) = h_K(theta_phi) = h_M(theta_phi)`, `rho(beta) = rho_K(theta_beta)`, `a(phi) = A_K(theta_phi)/kappa_{n-1}`. All are even and symmetric about `pi/2`. `Z = h(0) = rho(0)`, `R = h(pi/2) = rho(pi/2)`. Put

`P(t) = rho(arccos t)^{n-1}`, `0 <= t <= 1`: the function `rho_K^{n-1}` in the directions `xi` with `|<xi,e_n>| = t`.

**Sections.** The unit sphere of `theta_phi^perp` consists of the points `s e+sqrt(1-s^2)eta` with `e = -cos(phi)e_1+sin(phi)e_n`, `|s| <= 1`, `eta` a unit vector orthogonal to `e_1,e_n`. For the uniform distribution on it `|s|` has the density `w(s) = c_n(1-s^2)^{(n-4)/2}` on `[0,1]`; let `mu = w ds`, a probability measure. The `e_n`-coordinate is `s sin phi`. Hence

(2.1) `a(phi) = int_0^1 P(s sin phi) d mu(s)`, `0 <= phi <= pi/2`.

`w > 0` on `(0,1)`, and `int s^2 d mu = 1/(n-1)`.

**The maps `T_lambda = diag(1,...,1,lambda)`.** For `lambda > 0`, `T_lambda K` is again a body of revolution, with `h_lambda(phi) = h_M(sin phi, lambda cos phi)`. Let `h` be differentiable on `(0,pi/2)`, and let `(x(phi),z(phi))` be the point of `M` with outer normal `theta_phi`:

(2.2) `x = h sin phi+h'cos phi`, `z = h cos phi-h'sin phi`.

Since the gradient of `h_M` is the support point, `h_lambda'(phi) = x(psi)cos phi-lambda z(psi)sin phi` with `tan psi = tan phi/lambda`. With `g = x/(z tan phi)`, where `z > 0`, this is

(2.3) `h_lambda'(phi) = lambda^{-1} sin(phi) z(psi) (g(psi)-lambda^2)`.

(For ellipsoids of revolution `g` is constant.)

---

## 3. Regularity for Problem 8

**Lemma 1.** Let `K` satisfy (P8) and let `f(phi) = C A_K(theta_phi)^{n+1}`. Then `h` is in `C^2(R)`, `h+h'' > 0`, and

(3.1) `x(phi)^{n-1} = (n-1) int_0^phi f(s) sin^{n-2}s cos s ds`, `0 <= phi <= pi/2`; `x(0) = 0`, `x(pi/2) = R`;

(3.2) `h+h'' = f (sin phi/x)^{n-2}` on `(0,pi/2)`; `h(pi/2)+h''(pi/2) = f(pi/2)R^{-(n-2)}`.

*Proof.* `f` is positive and continuous. For `0 <= phi < pi/2` let `[x^-(phi),x^+(phi)]` be the range of the `x`-coordinate on the support set of `M` in direction `theta_phi`. The upper part of the boundary of `K` is the graph of a concave function on a ball of `e_n^perp`; at almost every point of the ball the normal is unique, and for Borel sets `omega` in the open upper
half sphere `int_omega <theta,e_n>dS_K(theta)` is the volume of the set of base points whose normal is in `omega`. For `omega = {angle to e_n <= phi}` this set is, up to a null set, the ball of radius `x^+(phi)`; for `omega = {angle < phi}`, `phi > 0`, it is the ball of radius `x^-(phi)`. As `S_K` has a density, both have the same volume, and `x^+(0) = 0`. So the support sets are points and
`kappa_{n-1}x(phi)^{n-1} = |S^{n-2}| int_0^phi f cos s sin^{n-2}s ds`, which is (3.1), since `|S^{n-2}| = (n-1)kappa_{n-1}`. The support set of `M` in direction `e_1` is `{R}x[-z_0,z_0]`, and `0 = S_K({theta orthogonal to e_n}) = 2z_0R^{n-2}|S^{n-2}|`, so `z_0 = 0`. Hence all support sets of `M` are points, `h` is `C^1`, (2.2) holds on `[0,pi/2]`, `h'(0) = h'(pi/2) = 0`, and (3.1)
holds up to `phi = pi/2`.
By (3.1) `x` is positive and `C^1` on `(0,pi/2)`; by (2.2) `h' = (x-h sin phi)/cos phi` is `C^1` there, `x' = (h+h'')cos phi`, and (3.1) gives (3.2). As `phi -> 0`, `x/sin phi -> f(0)^{1/(n-1)}` by (3.1), so `h+h'' -> f(0)^{1/(n-1)} > 0`; as `phi -> pi/2`, `h+h'' -> f(pi/2)R^{-(n-2)} > 0`. Since `h'(0) = h'(pi/2) = 0`, the even function `h`, symmetric about `pi/2`, is `C^2`. []

**Lemma 2.** Let `h` be in `C^2(R)` with `h+h'' > 0`. The boundary point of `M` with normal `theta_phi` has the direction `beta = phi+arctan(h'(phi)/h(phi))`; this is an increasing bijection of `[0,pi/2]`, `rho` is differentiable, and `rho'(beta)/rho(beta) = h'(phi)/h(phi)`. In particular, if `h' <= 0` on `[0,pi/2]`, then `rho' <= 0` on `[0,pi/2]`, i.e. `P` is nondecreasing.

*Proof.* The point is `h theta_phi+h'theta_phi'`, with norm `sqrt(h^2+h'^2) = rho(beta)` and direction `beta`; `d beta/d phi = h(h+h'')/(h^2+h'^2) > 0`; `beta(0) = 0`, `beta(pi/2) = pi/2` as `h'` vanishes there; `d rho/d phi = h'(h+h'')/sqrt(h^2+h'^2)`; divide. []

---

## 4. Proof of Theorem 1

**Step 1 (normalization).** Let `K` satisfy (P8). On `[0,pi/2]`, `x' = (h+h'')cos phi` and `z' = -(h+h'')sin phi`, `x(0) = 0`, `z(pi/2) = 0`; so `x,z > 0` on `(0,pi/2)`, and `g = x/(z tan phi)` extends to a continuous **positive** function on `[0,pi/2]`, with `g(0) = (h(0)+h''(0))/h(0)` and `g(pi/2) = h(pi/2)/(h(pi/2)+h''(pi/2))`.
Let `lambda^2 = max g = g(psi_0)`, and replace `K` by `T_lambda K`, which satisfies (P8) with another constant; from now on `h,rho,P,a,f,x,R` belong to the new body. By (2.3) `h' <= 0` on `[0,pi/2]`. Let

`zeta(phi) = h'(phi)/(sin phi cos phi)`, `0 < phi < pi/2`; `zeta(0) = h''(0)`, `zeta(pi/2) = -h''(pi/2)`: a continuous function on `[0,pi/2]`.

By (2.3) `zeta(phi) = lambda^{-1}(z(psi)/cos phi)(g(psi)-lambda^2)`, where `z(psi)/cos phi` is continuous and positive on `[0,pi/2]`. So **`zeta` has a zero in `[0,pi/2]`** (at `phi_0`, `tan phi_0 = lambda tan psi_0`).

**Step 2 (the loop makes the monotonicity strict).** Suppose that `h` is not constant. *We show `zeta < 0` on `[0,pi/2]`*; this contradicts Step 1.

(i) By Lemma 2 `P` is nondecreasing; it is not constant, since otherwise the body is a ball. By (2.1) `a` is nondecreasing. Moreover `a(phi) < a(pi/2)` for `phi < pi/2`: otherwise `P(s sin phi) = P(s)` for all `s` in `[0,1]` (`P` is continuous and monotone, `w > 0`), so `P(s) = P(s sin^j phi)` for all `j`, and `P(s) = P(0)`.
(ii) So `f = C'a^{n+1}` is nondecreasing and `f(phi) < f(pi/2)` for `phi < pi/2`. Put `F(y) = f(arcsin y)`.
(iii) Let `p(phi) = x(phi)/sin phi`, `p(0) = lim`. By (3.1) `p(phi)^{n-1} = (n-1) int_0^1 F(s sin phi)s^{n-2}ds`. Since `F(s sin phi) <= F(s)`, with strict inequality for `s` near 1 if `phi < pi/2` (there `F(s) > F(sin phi) >= F(s sin phi)`), we get

(4.1) `p(phi) < p(pi/2) = R` for `0 <= phi < pi/2`, and `R^{n-1} = (n-1) int_0^1 F(s)s^{n-2}ds < F(1) = f(pi/2)`.

(iv) By (2.2) `((h-R)/cos phi)' = (x-R sin phi)/cos^2 phi = (p-R)sin phi/cos^2 phi` on `(0,pi/2)`, and `(h-R)/cos phi -> 0` as `phi -> pi/2`, because `h(pi/2) = R`, `h'(pi/2) = 0` and `h` is `C^2`. So for `0 <= phi < pi/2`

(4.2) `(h(phi)-R)/cos phi = int_phi^{pi/2} (R-p(s)) sin s/cos^2 s ds > 0`.

(v) Hence `h(phi) > R > p(phi)` for `0 <= phi < pi/2`. By (2.2) `p = h+h'cot phi`, so `h' = (p-h)tan phi` and `zeta(phi) = (p-h)/cos^2 phi < 0` for `0 <= phi < pi/2` (for `phi = 0`: `p(0) = h(0)+h''(0)`). Finally `zeta(pi/2) = -h''(pi/2) = R-f(pi/2)R^{-(n-2)} < 0` by (3.2) and (4.1).

So `h` is constant, the normalized body is a ball, and `K` is an ellipsoid. []

*Remark.* The exponent `n+1` enters only through the invariance under the maps `T_lambda`; Step 2 uses only that `f` is a strictly increasing continuous function of `a`.

---

## 5. Proof of Theorem 2

Let `n >= 3` and let `K` satisfy (P5). The structure is the same, but there is no curvature equation, and the behaviour at the pole and at the equator has to be controlled first. `C, c, c_1, ...` are positive constants depending on `K`. Let `h a = c_0`, `A(y) = int_0^1 P(sy)d mu(s)`, so `a(phi) = A(sin phi)`,

(5.0) `h(phi) = c_0/A(sin phi)`.

`rho` is Lipschitz and positive. For almost every `beta` in `(0,pi/2)` the boundary point of `M` in direction `beta` has a unique normal `theta_phi`, `phi = phi(beta)`; `phi` is in `[0,pi/2]` by the symmetry of `M`, `|beta-phi| < pi/2`, and `rho'(beta)/rho(beta) = tan(beta-phi)`. So for almost every `t` in `(0,1)`, with `beta = arccos t`, `phi = phi(beta)`,

(5.1) `P'(t) = (n-1)P(t) tan(phi-beta)/sin beta`, `sin beta = sqrt(1-t^2)`; and `|P'(t)| <= C(1-t^2)^{-1/2}`.

**Lemma 3.** (a) `A` is in `C^1((0,1))`, `A'(y) = int_0^1 sP'(sy)d mu(s)`. For `n >= 4` `A'` is bounded; for `n = 3`, `|A'(y)| <= C log(e/(1-y^2))`.
(b) `h` is in `C^1((0,pi/2))`, `h' = -c_0cos(phi)A'(y)/A(y)^2` with `y = sin phi`, and `h' -> 0` as `phi -> pi/2`. `M` has no vertical edge. For `0 < phi < pi/2` the point `(x,z)` with normal `theta_phi` is unique, `x,z >= 0`, `x` is nondecreasing, `z` nonincreasing in `phi`; `z -> Z` as `phi -> 0`; `x -> R`, `z -> 0` as `phi -> pi/2`; and

(5.2) `x/sin phi = (c_0/A)[1-(1-y^2)A'(y)/(yA(y))]`, `z/cos phi = (c_0/A)[1+yA'(y)/A(y)]`.

*Proof.* (a) On `[0,y_2]`, `y_2 < 1`, `P` is Lipschitz, so `A(y')-A(y) = int_y^{y'} B`, `B(y) = int_0^1 sP'(sy)w(s)ds = y^{-2} int_0^y tP'(t)w(t/y)dt`, and `B` is continuous because `P'` is bounded on `[0,y_2]` and `y -> 1_{t<y}w(t/y)` is continuous in `L^1(dt)`. By (5.1) `|A'(y)| <= C int_0^1 (1-s^2y^2)^{-1/2}w(s)ds`. For `n >= 4` `w` is bounded and the integral is at most
`C int_0^1(1-s^2)^{-1/2}ds`. For `n = 3` it is at most `C int_0^1 dr/sqrt(r(1-y+ry))` (`r = 1-s`), and for `y >= 1/2` the parts over `r < 1-y` and `r > 1-y` are at most `2` and `sqrt 2 log(1/(1-y))`.
(b) The formula for `h'` is (5.0). `cos phi log(e/cos^2 phi) -> 0`, so `h' -> 0` at `pi/2`; the left derivative of `h` at `pi/2` is `-z_0`, where `{R}x[-z_0,z_0]` is the support set in direction `e_1`; so `z_0 = 0`. Differentiability of `h` gives uniqueness of the support point, the signs and the monotonicity follow from symmetry and convexity, the limits from the fact that limits of support points are support points. (5.2) is (2.2). []

**Lemma 4.** `x > 0` on `(0,pi/2)`, `sup z/cos phi < infinity`, and `g = x/(z tan phi)`, with values in `(0,infinity]` (`g = infinity` where `z = 0`), satisfies `inf_{(0,pi/2)} g > 0`.

*Proof.* (i) Suppose `x(phi_0) = 0`. Then `x = 0` on `(0,phi_0]`, so `h = Z cos phi` there and `A(y) = (c_0/Z)(1-y^2)^{-1/2}` for `0 < y <= y_0 = sin phi_0`. The function `P_0(t) = (c_0/Z)(1-t^2)^{-(n-1)/2}` has the same averages (it belongs to the cylinder `{|x'| <= r}`, `r^{n-1} = c_0/Z`, whose radial function is `r/sin beta`; the section by `theta_phi^perp` projects onto the base, so its volume is
`kappa_{n-1}r^{n-1}/cos phi`). So `int_0^y (P-P_0)(t)(y^2-t^2)^{(n-4)/2}dt = 0` for `0 < y <= y_0`, and `P = P_0` on `[0,y_0]` by the uniqueness of continuous solutions of Abel's integral equation. Hence `rho(beta) = r/sin beta` near `beta = pi/2`: a vertical edge, contradicting Lemma 3(b).

(ii) *Claim: `z <= C cos phi` on `(0,pi/2)` and `x >= c_1 sin phi` for small `phi`.* The claim gives the lemma: near `pi/2`, `g = x cos phi/(z sin phi) >= x/C -> R/C`; near `0`, `g >= c_1 sin phi/(Z tan phi)`; and on compact subintervals of `(0,pi/2)` `g` is continuous with values in `(0,infinity]`.

Let `l(e') = log(e/e')`, and let `j = 0` if `n >= 4`, `j = 1` if `n = 3`. By (5.2) and Lemma 3(a)

(5.3) `z <= C cos phi l(cos phi)^j` on `(0,pi/2)`.

*Step B. If (5.3) holds with `j` in `{0,1}`, then `x >= c_2 sin phi/l(sin phi)^j` for small `phi`.* Let `t` be small and such that (5.1) holds, `beta = arccos t`, `phi = phi(beta)`; `phi < pi/2`, since there is no vertical edge. If `phi <= beta`, then `P'(t) <= 0`. Let `phi > beta`. Then `z(phi) = rho(beta)t >= ct`, so by (5.3) `cos phi l(cos phi)^j >= ct`, and therefore
`cos phi >= t eta(t)`, `eta(t) = c_3/l(t)^j` (`c_3` small, `t` small; for `j = 1` use that `e' l(e')` is increasing on `(0,1)` and `l(c_3t/l(t)) <= 3l(t)` for small `t`). So `pi/2-phi >= cos phi >= t eta(t)`, `pi/2-beta = arcsin t <= t+t^3`, `0 < phi-beta <= t(1-eta(t))+t^3`, and (5.1) gives for small `t`, because `t^2` is small compared with `eta(t)`,

`P'(t) <= (n-1)P(t)t(1-eta(t)/2)`.

Now `P(sy) <= P(0)+Cy`, `A(y) >= P(0)-Cy`, `(n-1) int s^2 d mu = 1`, and `eta(sy) >= c eta(y)` for `1/2 <= s <= 1`. So `A'(y)/y = int s^2 [P'(sy)/(sy)]d mu(s) <= (P(0)+Cy)(1-c_4 eta(y))`, hence `(1-y^2)A'(y)/(yA(y)) <= 1-c_5 eta(y)` for small `y` (`y` is small compared with `eta(y)`), and (5.2) gives the assertion.

*End of the proof for `n >= 4`:* (5.3) with `j = 0` and Step B with `j = 0` are the claim.

*End of the proof for `n = 3`.* By Step B with `j = 1`, `x >= c_2 sin phi/l(sin phi)` for small `phi`. As `x > 0` on `(0,pi/2)`, the only normal of `M` at `(0,Z)` is `e_n`, so `phi(beta) -> 0` as `beta -> 0`. For the point in direction `beta`, `rho(beta)sin beta = x(phi) >= c_2 sin phi/l(sin phi)` (if `phi > 0`), which implies `sin phi <= C beta l(beta)` for small `beta`. By (5.1) and `phi-beta <= phi`,
`P'(t) <= C l(beta) <= C log(e/(1-t^2))` for `t` near 1; on `[0,t_1]`, `t_1 < 1`, `P'` is bounded. So `A'(y) <= C int_0^1 log(e/(1-s^2y^2))d mu(s) <= C int_0^1 log(e/(1-s^2))w(s)ds < infinity`: `A'` is bounded above, and (5.2) gives `z <= C cos phi`, i.e. (5.3) with `j = 0`. Step B with `j = 0` gives `x >= c_1 sin phi`. []

**Normalization.** Let `lambda^2 = inf g`, a number in `(0,infinity)` (`z > 0` for small `phi`). By (2.3), and since `h_lambda'(phi) = x(psi)cos phi > 0` when `z(psi) = 0`, the body `T_lambda K` has `h_lambda' >= 0` on `(0,pi/2)`; and if `g(psi_j) -> lambda^2`, then by Lemma 4 (`z(psi)/cos psi` is bounded, and so is `cos psi/cos phi`)

`h_lambda'(phi_j)/(sin phi_j cos phi_j) = lambda^{-1}(z(psi_j)/cos phi_j)(g(psi_j)-lambda^2) -> 0`.

`T_lambda K` satisfies (P5), so Lemmas 3, 4 and all formulas hold for it. We replace `K` by `T_lambda K`: now **`h' >= 0` on `(0,pi/2)` and `inf zeta = 0`**, where `zeta = h'/(sin phi cos phi)` on `(0,pi/2)`.

**Strictness.** Suppose `h` is not constant. We show `inf zeta > 0`, a contradiction.
(a) *`P` is nonincreasing, and not constant on any interval `[0,y]`, `0 < y <= 1`.* For almost every `beta` in `(0,pi/2)` let `phi = phi(beta) < pi/2`. If `phi > 0`, then `tan(beta-phi) = h'(phi)/h(phi) >= 0`; if `phi = 0`, then `tan(beta-phi) = tan beta > 0`. So `rho' >= 0`, `P' <= 0` a.e. `P` is not constant on `[0,1]`, since the body is not a ball. Suppose `P` is constant on `[0,y_0]`,
`0 < y_0 < 1`. Then `rho = R` on `[arccos y_0,pi/2]`, the boundary of `M` contains the corresponding arc of the circle of radius `R`, and `h = R`, `h' = 0` for `phi` in `(arccos y_0,pi/2)`. By Lemma 3(b) `A'(sin phi) = int sP'(s sin phi)d mu(s) = 0` for these `phi`, so `P' = 0` a.e. on `(0,sin phi)`; letting `phi -> pi/2`, `P` is constant on `[0,1]`, a contradiction.
(b) *Interior.* By (a) `A'(y) < 0` for all `y` in `(0,1)`, so `h' > 0` on `(0,pi/2)`, and `zeta` is continuous and positive there.
(c) *Near `pi/2`.* For `1/2 <= y < 1`, `-A'(y) >= int_0^{1/2} s|P'(sy)|w(s)ds = y^{-2} int_0^{y/2} t|P'(t)|w(t/y)dt >= c int_0^{1/4} t|P'(t)|dt = c_6 > 0` by (a). So `h' >= c_7 cos phi` on `[pi/6,pi/2)`, and `zeta >= c_7` there.
(d) *Near `0`.* Let `t` be small, `beta = arccos t >= pi/3`, `phi = phi(beta)`, for almost every `t`. By (a) `phi <= beta`. If `phi >= pi/6`, then `tan(beta-phi) = h'(phi)/h(phi) >= (c_7/R)cos phi >= (c_7/R)cos beta = (c_7/R)t` (note `h <= R`, as `h' >= 0`). If `phi < pi/6`, then `tan(beta-phi) >= tan(pi/6)`. So by (5.1) `-P'(t) >= c_8t` for small `t`,
`-A'(y)/y = int s^2 |P'(sy)|/(sy) d mu(s) >= c_9` for small `y`, and `zeta = -c_0A'(y)/(yA(y)^2) >= c_{10} > 0` for small `phi`.
By (b), (c), (d) `inf zeta > 0`. This contradiction shows that `h` is constant: `T_lambda K` is a ball and `K` is an ellipsoid. []

*Where `n >= 3` is used.* For `n = 2` one has `a(phi) = P(sin phi)`: there is no average, `h'(phi) = 0` at one point says nothing about `P` elsewhere, and (a), (b) fail. Indeed Radon curves give non-elliptic solutions.

---

## 6. Proof of Theorem 3

**Theorem 3.** Let `n >= 2` and let `K` in `R^n` be an origin-symmetric convex body satisfying (P8). Then `|IK||(IK)°| <= |K||K°|`, with equality iff `K` is an ellipsoid.

*Proof.* `V_1(K,L) = (1/n) int h_LdS_K`. By Busemann's theorem [Bus49] `IK` is convex; `h_{(IK)°} = 1/rho_{IK}`. By (P8) `V_1(K,(IK)°) = (C/n) int rho_{IK}^n d sigma = C|IK|`, so Minkowski's inequality `V_1(K,L)^n >= |K|^{n-1}|L|` gives `|K|^{n-1}|(IK)°| <= C^n|IK|^n`. Also `|K| = V_1(K,K) = (C/n) int h_K rho_{IK}^{n+1}d sigma`, and Hoelder's inequality for
`rho_{IK}^n = (h_K rho_{IK}^{n+1})^{n/(n+1)}(h_K^{-n})^{1/(n+1)}` gives `C^n|IK|^{n+1} <= |K|^n|K°|`, with equality iff `h_K rho_{IK}` is constant. Multiplying the first inequality by `|IK|`, `|K|^{n-1}|IK||(IK)°| <= C^n|IK|^{n+1} <= |K|^n|K°|`. If equality holds, `h_KA_K` is constant, so `S_K = C'h_K^{-(n+1)}sigma`, and `K` is an ellipsoid by Petty's theorem, in the form of
[MdP14, Theorem 1.1] (every convex body with a curvature function `f_K = c h_K^{-n-1}` is an ellipsoid; no regularity assumed). For ellipsoids both sides are `kappa_n^2`. []

**Corollary.** (a) For `n = 2` only ellipses satisfy (P8): `IK` is `2K` rotated by a right angle, so equality holds in Theorem 3. (b) If `|IK||(IK)°| >= |K||K°|` for all origin-symmetric convex bodies in `R^n` (Conjecture S of the paper on N112), then every solution of (P8) in `R^n` is an ellipsoid. (The paper derives the same for (P5).)

---

## 7. Extension: bodies invariant under O(p)xO(q)

**Theorem 4.** Let `p,q >= 1`, `n = p+q >= 3`, and let `K` in `R^n = R^p x R^q` be a convex body invariant under `O(p)xO(q)` (hence `K = -K`).
(a) If `K` satisfies (P8), then `K` is an ellipsoid.
(b) If `p,q >= 2`, `K` satisfies (P5), and the boundary of `K` is `C^2` with positive Gauss curvature, then `K` is an ellipsoid.
(For `p = 1` or `q = 1` these are bodies of revolution, Theorems 1 and 2.)

*Set-up.* For unit vectors `xi` in `R^p`, `eta` in `R^q` let `theta_phi = (sin(phi)xi, cos(phi)eta)`, `h(phi) = h_K(theta_phi)`, `rho(beta) = rho_K(theta_beta)`, `P(t) = rho(arccos t)^{n-1}`, `a(phi) = A_K(theta_phi)/kappa_{n-1}`; these do not depend on `xi,eta`. In the coordinates of `span(xi,eta)` the section of `K` is a planar body `M`, symmetric in both axes, with support function `h`
(by invariance the maximum of `<.,theta_phi>` over `K` is attained in this plane). The maps `T_lambda = (id_p, lambda id_q)` commute with the group, and (2.2), (2.3) hold. A unit vector orthogonal to `theta_phi` is `v = s e+sqrt(1-s^2)omega`, `e = (-cos(phi)xi, sin(phi)eta)`, `omega = (omega_1,omega_2)` a unit vector orthogonal to `(xi,0)` and `(0,eta)`; its `R^q`-component has the length `t_phi` below. The
joint distribution of `(s,omega)` for uniform `v` does not depend on `phi`. So, with `E` the expectation,

(7.1) `a(phi) = E P(t_phi)`, `t_phi = (s^2 sin^2 phi+(1-s^2)|omega_2|^2)^{1/2}`: **nondecreasing in `phi`** for each `(s,omega)`.

*Regularity.* In case (a) the boundary of `K` is `C^infinity` with positive curvature: by [MdP14, Theorem 3.1 and Corollary 2.4] `u = h_K^2/2` is a strictly convex Aleksandrov solution of `det D^2u = F` in `R^n`, `F(x) = (f_Kh_K^{n+1})(x/|x|)`, where `f_K = CA_K^{n+1}`; `F` is bounded between positive constants, and Lipschitz away from 0, because `rho_K` is Lipschitz and the spherical Radon transform commutes with
rotations. Caffarelli's interior theorem (strictly convex Aleksandrov solutions with positive Hoelder continuous right-hand side are `C^{2,alpha}`, [Caf90]) gives `h_K` in `C^{2,alpha}` with `D^2u > 0`. Then `rho_K`, `A_K`, `F` are `C^{2,alpha}` away from 0, and Schauder theory gives `C^infinity` by induction. So in both cases `h` is `C^2`, `h+h'' > 0`, and Step 1 of Section 4 applies word for word: after a map `T_lambda`, **`h' <= 0` on `[0,pi/2]`, and
`zeta` has a zero `phi_0` in `[0,pi/2]`.** Suppose `h` is not constant. By Lemma 2 `P` is nondecreasing and not constant, and by (7.1) `a` is nondecreasing.

*Proof of (b).* `rho` is `C^2` and even about `0` and `pi/2`, so `Q(t) = P'(t)/t = -(n-1)rho^{n-2}rho'(beta)/(sin beta cos beta)`, `t = cos beta`, extends continuously to `[0,1]`; `Q >= 0`, and `P` is a `C^1` function of `t^2` with derivative `Q/2`. By (7.1) `a'(phi) = sin phi cos phi E[s^2Q(t_phi)]`. As `h = c_0/a`, `zeta(phi) = -c_0a(phi)^{-2}E[s^2Q(t_phi)]` on `(0,pi/2)`, and by continuity on `[0,pi/2]`. So
`Q(t_{phi_0}) = 0` whenever `s != 0`. Since `p,q >= 2`, `|omega_2|` takes all values in `[0,1]`, and `t_{phi_0} -> |omega_2|` as `s -> 0`. Hence `Q = 0` on `[0,1]` and `P` is constant, a contradiction. []

*Proof of (a).* `f = f_K(theta_phi) = C'a^{n+1}` is smooth and nondecreasing. The principal radii of curvature at `theta_phi` are `h+h''` (meridian direction), `x/sin phi = h+h'cot phi` (`p-1` times) and `z/cos phi = h-h'tan phi` (`q-1` times), so on `(0,pi/2)`

(7.2) `f = (h+h'')(h+h'cot phi)^{p-1}(h-h'tan phi)^{q-1}`, and `f(0) = (h(0)+h''(0))^p h(0)^{q-1}`, `f(pi/2) = (h(pi/2)+h''(pi/2))^q h(pi/2)^{p-1}`.

*Case `0 < phi_0 < pi/2`.* `k = h' <= 0` and `k(phi_0) = 0`. Differentiating `log f` gives `k''+b_1k'+b_0k = (h+h'')f'/f >= 0` with `b_0,b_1` continuous on `(0,pi/2)`. Since `k <= 0`, also `k''+b_1k'-b_0^-k >= 0` with `b_0^- = max(-b_0,0)`, so the strong maximum principle [GT, Theorem 3.5] (zero-order coefficient `<= 0`, maximum 0 attained inside) gives `k = 0`, and `h` is constant.
*Case `phi_0 = 0`.* `h''(0) = zeta(0) = 0`, so `f(0) = h(0)^{n-1}`. For `u` in `R^p` let `H(u) = h_K(u,eta)` and `G(u) = h(0)sqrt(1+|u|^2)`. With `|u| = tan phi`, `H(u) = h(phi)/cos phi <= G(u)`, and `H(0) = G(0)`. `D^2H(u)` has the eigenvalues `(h+h'')cos^3 phi` and `(x/sin phi)cos phi` (`p-1` times), and `H-u.grad H = z = (z/cos phi)cos phi`. So
`N[H] := det(D^2H)(H-u.grad H)^{q-1} = f(phi)cos^{n+1}phi >= f(0)cos^{n+1}phi = N[G]`. Hence `W = H-G <= 0` satisfies `LW >= 0`, where `L` is the linear operator obtained by integrating `d/ds N[G+sW]` over `0 <= s <= 1`; it is elliptic with continuous coefficients, because `D^2(G+sW) > 0` and the second factor is positive along the segment. As `W <= 0`, the inequality stays true if the zero-order coefficient of `L` is replaced by the negative of its negative part; as `W(0) = 0`, the strong maximum principle gives `W = 0` on `R^p`, i.e. `h = h(0)` on `[0,pi/2)`.
*Case `phi_0 = pi/2`.* Exchange `R^p` and `R^q`: `H(u) = h_K(xi,u)`, `u` in `R^q`, `|u| = cot phi`, `G(u) = h(pi/2)sqrt(1+|u|^2)`. Now `H >= G`, `H(0) = G(0)`, `h''(pi/2) = 0`, `f <= f(pi/2) = h(pi/2)^{n-1}`, so `N[H] <= N[G]`, `W = H-G >= 0`, `LW <= 0`, `W(0) = 0`, and `W = 0`.
In all cases `h` is constant, a contradiction. So the normalized body is a ball. []

(For `q = 1` this is a second proof of Theorem 1, which relies on the regularity theory instead of the explicit formula (3.1).)

---

## 8. The same method for the projection body operator (N108)

This section is independent of Sections 3-7; it uses only (2.2) and (2.3). `Pi K` is the projection body, `h_{Pi K}(u) = |K|u^perp|_{n-1} = (1/2) int |<u,v>|dS_K(v)`. Since `Pi(TK) = |det T|T^{-t}Pi K`, the equation

(P2) `Pi^2K = cK`, `c > 0`,

is invariant under `GL(n)`; its solutions are origin-symmetric. The N108 sheet asks for the bodies with `Pi K = TK`, `T` in `GL(n)`; these satisfy (P2) (item (i) there). For bodies of revolution in `R^3` it has (item (iv)): a solution of (P2) is a circular cylinder or strictly convex; open was whether the strictly convex ones are ellipsoids ("Lemma S" of the target `projection-body-fixed-points`).

**Theorem 5.** Let `n >= 3` and let `K` in `R^n` be a strictly convex body of revolution satisfying (P2). Then `K` is an ellipsoid.

**Corollary.** The convex bodies of revolution in `R^3` satisfying (P2), in particular those with `Pi K = TK` for some `T` in `GL(3)`, are exactly the centred ellipsoids of revolution and the centred circular cylinders.

**Idea.** For a body of revolution `Q` let `Q_phi = Q|theta_phi^perp`, and write unit vectors of `theta_phi^perp` as `v = s e_phi+sqrt(1-s^2)eta`, `e_phi = -cos(phi)e_1+sin(phi)e_n`, `eta` orthogonal to `e_1,e_n`. The support function of the shadow `Q_phi` is

(8.1) `H_phi(v) = h_Q(alpha)`, `cos alpha = |s| sin phi`.

If `h_Q` is nonincreasing on `[0,pi/2]`, then `H_phi(v)` increases with `phi`: the shadows are nested, and `h_{Pi Q}(phi) = |Q_phi|` is nondecreasing. So `Pi` reverses the monotonicity and `Pi^2` preserves it.

*Proof of Theorem 5.* Let `L = Pi K`, so `Pi L = cK`. `C, c', c_1` denote positive constants depending on `K`.

**Step 1: `L` is strictly convex.** `h_{Pi Q}` is differentiable at `u` iff `S_Q(u^perp) = 0`. `S_K` is rotation invariant, has no mass at `+-e_n` (no facets) and none on the equator `e_n^perp` (no vertical edges). For `u` not parallel to `e_n`, `u^perp` meets every parallel in a null set of it (`n >= 3`), so `S_K(u^perp) = 0` for all `u`. So for `Q` in `{K,L}`: `h_Q` is `C^1`, the points `(x_Q,z_Q)` in (2.2) depend continuously on `phi`,
`x_Q` is nondecreasing, `z_Q` nonincreasing on `[0,pi/2]`, `x_Q(0) = 0`, `z_Q(pi/2) = 0`, `h_Q'(0) = h_Q'(pi/2) = 0`.

**Step 2: for `Q` in `{K,L}` and `0 < phi < pi/2`**

(8.2) `x_Q <= C sin phi`, `c_1 cos phi <= z_Q <= C cos phi`.

The gradient of `h_{Pi Q}` at `u` is `(1/2) int sgn<u,v> v dS_Q(v)`. With the reflections `v_1 -> -v_1`, `v_n -> -v_n` (`v_i = <v,e_i>`),

(8.3) `x_{Pi Q}(phi) = (1/2) int_{|v_n| < |v_1|tan phi} |v_1| dS_Q`, `z_{Pi Q}(phi) = (1/2) int_{|v_1| < |v_n|cot phi} |v_n| dS_Q`.

(a) `x_{Pi Q}(phi) <= S_Q({|v_n| < tan phi})`. This is the area of the part of the boundary whose normals make an angle less than `e'` with the equator, `sin e' = tan phi`; there `|z| <= z_Q(pi/2-e')`, and the surface is steep, so the area is at most `C z_Q(pi/2-e')`. As `e' <= 3 phi`: `x_{Pi Q}(phi) <= C z_Q(pi/2-3phi)` for small `phi`.
(b) Write `v = (sin(alpha)omega, cos alpha)`; under `S_Q` `omega` is uniformly distributed on `S^{n-2}` and independent of `alpha`; let `nu_Q` be the distribution of `alpha`. The second condition in (8.3) is `|omega_1| < |cot alpha|cot phi`, and for `n >= 3` the probability of `|omega_1| < r` is between `c'min(1,r)` and `C min(1,r)`. For `phi = pi/2-e'`, `e'` small, this gives
`z_{Pi Q}(pi/2-e') <= C int_{[0,pi/2]} min(1,e'/alpha)d nu_Q = C e' int_{e'}^infinity t^{-2} nu_Q([0,min(t,pi/2)])dt`, and since `nu_Q([0,t]) <= C x_Q(t)^{n-1} <= C x_Q(t)^2` for `t <= pi/4` (area of a cap over the ball of radius `x_Q(t)`),

(8.4) `z_{Pi Q}(pi/2-e') <= C e'(1+int_{e'}^1 x_Q(t)^2t^{-2}dt)`.

Since `min(1,|cot alpha|cot phi) >= min(1,|cot alpha|)cos phi`, also `z_{Pi Q}(phi) >= c'cos phi int min(1,|cot alpha|)|cos alpha|d nu_Q = c_1cos phi` with `c_1 > 0`.
(c) As `K = c^{-1}Pi L` and `L = Pi K`, (a) for `Q = L` and (8.4) for `Q = K` give for small `phi`: `x_K(phi) <= C z_L(pi/2-3phi) <= C phi(1+int_phi^1 x_K(t)^2t^{-2}dt)`. So `Y(phi) = x_K(phi)/phi` satisfies `Y(phi) <= C+C int_phi^1 x_K(t)Y(t)dt/t`. Because `x_K(t) -> 0` as `t -> 0`, there is `d > 0` with `Y(phi) <= C+(1/4) int_phi^d Y(t)dt/t` for `phi <= d`, and Gronwall's
inequality gives `Y(phi) <= C phi^{-1/4}`. Then `int_0^1 x_K^2t^{-2}dt < infinity`, so `x_K <= C phi`, and by (8.4) `z_L(pi/2-e') <= C e'`. Exchanging the roles of `K` and `L`: `x_L <= C phi`, `z_K(pi/2-e') <= C e'`. This proves (8.2), the lower bound being (b).

**Step 3: a formula for the derivative.** Let `zeta_Q(alpha) = h_Q'(alpha)/(sin alpha cos alpha)`; by `h_Q' = x_Qcos alpha-z_Qsin alpha` and (8.2) it is continuous and bounded on `(0,pi/2)`. For `0 < phi < pi/2`

(8.5) `zeta_{Pi Q}(phi) = -int s^2 zeta_Q(alpha) dS_{Q_phi}(v)`, `cos alpha = |s| sin phi` (integrand 0 for `s = 0`).

Indeed `H_phi` is `C^1` in `phi`, uniformly in `v`, with `d H_phi/d phi = -h_Q'(alpha)|s|cos phi/sin alpha`, and `d|Q_phi|/d phi = int (d H_phi/d phi)dS_{Q_phi}` (write `|A|-|B| = (1/m) sum_{i<m} int (h_A-h_B)dS(A[i],B[m-1-i])`, `m = n-1`, and use the weak continuity of mixed area measures). Divide by `sin phi cos phi` and use `|s| sin phi = cos alpha`.

**Step 4: normalization.** By (8.2) `g = x_K/(z_K tan phi)` is bounded on `(0,pi/2)`. Let `lambda^2 = sup g`. `T_lambda K` satisfies the hypotheses, hence also (8.2); replace `K` by it. By (2.3), `h_K' <= 0` on `[0,pi/2]`, and, `z/cos phi` being bounded, there are `phi_j` in `(0,pi/2)` with `zeta_K(phi_j) -> 0`; let `phi_j -> phi_*` in `[0,pi/2]`.

**Step 5: `h_K` is constant.** `zeta_K <= 0`. By (8.5) `zeta_L(phi) = int s^2|zeta_K|dS_{K_phi} >= 0` and `|zeta_K(phi)| = c^{-1} int s^2 zeta_L dS_{L_phi}`.

(i) *There are `alpha_j < pi/2`, `alpha_j -> pi/2`, with `zeta_L(alpha_j) -> 0`.* If `phi_* = 0`, then `L_{phi_j}` tends to a ball of `R^{n-1}`, so `int s^2dS_{L_{phi_j}} >= c' > 0`, and for some `s != 0` the corresponding `alpha` has `zeta_L(alpha) <= C|zeta_K(phi_j)|`, `cos alpha <= sin phi_j -> 0`. If `phi_* > 0`: on `{0 < |s| < 1}` the continuous functions `s^2zeta_L(alpha_{s,phi_j})` converge
locally uniformly to the one for `phi_*`, and `S_{L_{phi_j}} -> S_{L_{phi_*}}` weakly. So `zeta_L(alpha_{s,phi_*}) = 0` for `S_{L_{phi_*}}`-almost all `v` with `0 < |s| < 1`, and it suffices that `S_{L_{phi_*}}({0 < s < s_0}) > 0` for all `s_0 > 0`. The shadow `L_{phi_*}` is a body of revolution about `e_phi` (for `n = 3` a symmetric planar body). Its boundary point with normal `v`, `s > 0`, is the projection of the point of `L` with
normal `v`; its `e_phi`-coordinate is `s cos^2(phi_*)x_L(alpha)/sin alpha+sin(phi_*)z_L(alpha) >= c_1 s sin^2 phi_* > 0`, and it tends to 0 as `s -> 0`. So the boundary points with normals in `{0 < s < s_0}` form a surface of revolution with a non-degenerate profile, at positive distance from the axis for small `s`; its area is positive.
(ii) Apply the same to `zeta_L(alpha_j) = int s^2|zeta_K|dS_{K_{alpha_j}} -> 0`, `alpha_j -> pi/2`: `zeta_K(arccos|s|) = 0` for `S_{K_{pi/2}}`-almost all `v`, `0 < |s| < 1`. `K_{pi/2} = K|e_1^perp` is the body of revolution in `e_1^perp` with the same meridian body `M` as `K`. So `h_K'(alpha) = 0` for all `alpha` in `(0,pi/2)` that belong to the support of its surface area measure (seen as a measure in the angle
`alpha` with the axis). The complement of this support in `(0,pi/2)` consists of open intervals `I` for which the arc of the boundary of `M` with normals in `I` is one point `X_0`. There `h_K(alpha) = <X_0,theta_alpha>`, `h_K'' = -h_K < 0`, so `h_K'` is strictly decreasing on `I`; but `h_K' = 0` at both ends of `I`, which are in the support or in `{0,pi/2}`. So there are no such intervals, and `h_K' = 0` on `(0,pi/2)`.

Hence the normalized body is a ball and `K` is an ellipsoid. []

*Remarks.* (1) For `n = 2` the estimates of the probabilities in (b) fail, and indeed `Pi^2K = 4K` for every origin-symmetric planar body. (2) Strict convexity is needed: for the cylinder `g` takes all values in `(0,infinity)`. (3) Proof of the Corollary: `Pi K = TK` implies (P2) by item (i) of the sheet; by item (iv) a solution of revolution that is not strictly convex is a circular cylinder; ellipsoids and cylinders are solutions (items (ii)).

---

## 9. How this bears on the questions; what stays open

* **N113.** The sheet asks whether every origin-symmetric convex body satisfying (2) is an ellipsoid. For `n >= 3` only the local theorem near the ball was known. Theorem 1 answers the question positively for all bodies of revolution, in every dimension and in the weak formulation. (Linear images of bodies of revolution are included by invariance.)
* **N112.** The sheet has the positive answer for bodies of revolution in even dimensions (items (v)-(vii)); open were odd `n` "beyond the Radon case". Theorem 2 closes the class of bodies of revolution in all dimensions `n >= 3`, with one short proof.
* Theorem 4 extends both statements to the bodies in `R^p x R^q` that are invariant under `O(p)xO(q)`.
* **N108.** The sheet lists first under "Still open" whether a strictly convex zonoid of revolution with `Pi Z = diag(a,a,b)Z` must be an ellipsoid. Theorem 5 answers yes, which completes the classification of the bodies of revolution in `R^3`. The other items there (infinitely many segment summands, full classification) stay open.
* **Open:** both problems for general bodies (for Problem 5 also the `O(p)xO(q)`-invariant bodies, `p,q >= 2`, without smoothness). The proof uses that the body has a one-parameter profile and that the maps `T_lambda` act on it; for general bodies there is no substitute for the monotonicity. Theorem 3 shows that Conjecture S would settle both problems.

---

## 10. Numerical checks (evidence only; `code_A/`, 1 core)

* `check_loop.py`: (2.1), (3.2) and the invariance: for ellipsoids of revolution (`n = 4,6,8,10`) `f/a^{n+1}` is constant to 10 digits, with the predicted value; for a non-ellipsoidal body in `R^6`, (2.1) gives 0.73113, Monte Carlo 0.73128 +- 0.00010.
* `check_contraction.py`: for arbitrary bodies of revolution (not solutions) one turn of the loop maps `[min g,max g]` strictly into its interior, as the proofs predict. 120 random bodies for each of `n = 3,4,5,6,7,9`: no violation; the logarithmic length of the interval is multiplied by at most 0.20 (Problem 8) and at most 0.97 (Problem 5).
* `check_projection.py` (`n = 3`): for 300 random bodies of revolution `[min g,max g]` of `Pi K` lies in `[1/max g, 1/min g]` of `K`: no violation; the logarithmic length is multiplied by at most 0.97.
* `check_opq.py` (`(p,q) = (2,2),(2,3),(3,2),(3,3),(2,5),(4,4)`): (7.1), (7.2) on ellipsoids to 11 digits; `a` strictly increasing for 600 random bodies with `h' <= 0`; the search for solutions of (P8) from 150 random bodies always led to the ball when it converged (139 runs; 11 runs did not converge).
* `search_solutions.py`: Gauss-Newton iteration for (P8) with `C` and `R` normalized, from 60 random starting bodies with `max|h-1|` up to 1.75 for each `n = 3,...,8`: all 360 runs converge to the ball.

---

## 11. Literature

**Read.** [ANRY21] = arXiv:2101.08384 (statement, weak form, invariance, local theorem). The repository's paper on N112 (Conjecture S; Remark on the eighth problem; items (i)-(vii)) and the constructor reports of that target. Milman-Shabelman-Yehudayoff, arXiv:2408.08171, Section 9.2 ("We do not see how to extend our results in this direction", on Problem 5). Ivaki, arXiv:1911.04534. [MdP14], statement of Theorem 1.1.
Gardner's update, Version 3.0 (2026), searched for the eighth problem: not mentioned. Two papers on bodies of revolution that could overlap were checked by abstract and introduction and do not: Alfonseca-Ryabogin-Stancu-Yaskin, *On Croft, Falconer and Guy questions of uniqueness for bodies of revolution*, Pure Appl. Funct. Anal. 10 (2025) (floating bodies in `R^4`), and
*The Petty conjecture for convex bodies of revolution*, arXiv:2609.13517 (projection inequality). A repository deposit of 3 December 2026 on "signatures of centroid sections" states that Problem 5 is open for `d >= 3` beyond the local theorem.

**Searched.** arXiv API: abstracts with "Busemann-Petty" (25 newest), "Busemann-Petty" with "eighth" and with "ellipsoid", "curvature image", "central sections" with "ellipsoid"; Crossref: five queries on the fifth and eighth problems, curvature images, bodies of revolution; five web searches. Found: only the local theorem of [ANRY21] and a lecture on it. Not available today: OpenAlex (rate limit), exact-phrase search on Zenodo (errors).

**Verdict.** Theorem 1: NEW AS FAR AS WE CAN TELL. Theorem 2: for even `n` contained in the N112 sheet, items (vi), (vii); for odd `n` NEW AS FAR AS WE CAN TELL; the proof is new. Theorem 4: NEW AS FAR AS WE CAN TELL. Theorem 5: NEW AS FAR AS WE CAN TELL; arXiv:2609.13517 (Petty's inequality for bodies of revolution) quotes only Weil's and Ivaki's results on `Pi^2K = cK`. Theorem 3: the inequality `|L||L°| <= |Lambda L||(Lambda L)°|` for curvature images is KNOWN (Petty; Lutwak 1986; recalled in arXiv:1911.04534), and (P8) says that `K` is a curvature image of `IK`; so
the inequality is known in substance, the application to Problem 8 and to Conjecture S was not found stated. Planar case of Problem 8: KNOWN [Pet55, Theorem 5.6]. The idea (monotone profile, noncompact invariance, strict improvement) is a form of the sliding method / contraction of a projective-type metric; no earlier use for these problems was found.

**References.** [ANRY21] M. A. Alfonseca, F. Nazarov, D. Ryabogin, V. Yaskin, *A solution to the fifth and the eighth Busemann-Petty problems in a small neighborhood of the Euclidean ball*, Adv. Math. 390 (2021), 107920; arXiv:2101.08384. [Bus49] H. Busemann, *A theorem on convex bodies of the Brunn-Minkowski type*, Proc. Nat. Acad. Sci. U.S.A. 35 (1949), 27-31.
[Caf90] L. A. Caffarelli, *Interior W^{2,p} estimates for solutions of the Monge-Ampere equation*, Ann. of Math. (2) 131 (1990), 135-150 (used only in Theorem 4(a)). [GT] D. Gilbarg, N. S. Trudinger, *Elliptic Partial Differential Equations of Second Order*, Springer. [Lut86] E. Lutwak, *On some affine isoperimetric inequalities*, J. Differential Geom. 23 (1986), no. 1, 1-13.
[MdP14] M. Marini, G. De Philippis, *A note on Petty's theorem*, Kodai Math. J. 37 (2014), no. 3, 586-594 (published version read). [Pet55] C. M. Petty, *On the geometry of the Minkowski plane*, Riv. Mat. Univ. Parma 6 (1955), 269-292. The locations in [GT] and [Caf90] are quoted from memory; everything else was checked.

---

## 12. Steps an auditor should attack hardest

1. Section 4, Step 1: `zeta` really has a zero, also when `max g` is attained at `psi_0 = 0` or `pi/2`; positivity and continuity of `g` at the ends (Lemma 1 is used).
2. Section 4, Step 2: the direction of every monotonicity (`h` decreasing in `phi` => `rho` decreasing in `beta` => `P` increasing => `a`, `f`, `p` increasing => `h` decreasing) and the sign in (4.2).
3. Lemma 1: from the weak form of the equation to `h` in `C^2`, including pole and equator.
4. Section 5: Lemma 4, Step B, and the bootstrap for `n = 3` (logarithms).
5. Section 5, Strictness (c), (d): the lower bounds at the two ends.
6. Section 7: (7.1), and in (a) the comparison at `phi_0 = 0`, `pi/2` (direction of the inequalities, exponent of `cos phi`).
7. Section 8: Step 2(c) (bootstrap from `x_K -> 0` to `x_K <= C phi`), and Step 5, where the surface area measures may have gaps.

Weakest steps: Lemma 4 for `n = 3` (Theorem 2 only) and Step 5 of Section 8 (Theorem 5 only). Theorem 1 does not use Sections 5-8.

---

## 13. Other targets considered

* N118, remaining case: no new idea within the hour; the smallest missing statement is unchanged.
* N109, N110: need "no zero divisors" for smooth odd functions; compactness is excluded by the numerics on the sheets.
* N104, N105, N114, N115, N116, N121, N123: remaining questions are global or need hard analysis, as the sheets say.

---

## 14. Proposed sheet text

### 14.1 Sheet N113

Header line: `\textbf{Our progress:} claimed, audit pending: positive answer for bodies of revolution in every dimension $n\ge3$ (and for $O(p)\times O(q)$-invariant bodies).`

```latex
\section{Our progress}
\textbf{Claimed, audit pending.} Write $A_K(\theta)=\mathrm{vol}_{n-1}(K\cap\theta^\perp)$; (2) is understood in the weak sense above.
\begin{enumerate}
\item[(1)] \textbf{Bodies of revolution, all dimensions.} For every $n\ge3$, every origin-symmetric convex body of revolution in $\R^n$
satisfying (2) is an ellipsoid. No smoothness and no closeness to the ball is assumed. (By linear invariance the same holds for linear
images of bodies of revolution.)
\item[(2)] \textbf{Bodies with $O(p)\times O(q)$ symmetry.} If $p+q=n\ge3$ and a convex body $K\subset\R^p\times\R^q$ is invariant under
$O(p)\times O(q)$ and satisfies (2), then $K$ is an ellipsoid.
\item[(3)] \textbf{A necessary condition for all bodies.} If $K\subset\R^n$, $n\ge2$, satisfies (2), then
$\mathrm{vol}_n(IK)\,\mathrm{vol}_n((IK)^\circ)\le\mathrm{vol}_n(K)\,\mathrm{vol}_n(K^\circ)$, with equality only for ellipsoids ($IK$ is the
intersection body). In the plane equality always holds, which gives a short proof of the planar theorem. For $n\ge3$ the reverse inequality for
all origin-symmetric convex bodies is a conjecture supported by numerical tests (see problem N112, item (iii)); it would give a positive answer to
Problem~8.
\end{enumerate}
\textbf{Proof of (1) in brief.} Let $\phi$ be the angle between a normal and the axis, $h(\phi)$ the support function and $\rho$ the radial
function. If $h$ is nonincreasing on $[0,\frac\pi2]$, then $\rho$ is nonincreasing in the angle from the axis. The section
$K\cap\theta_\phi^\perp$ averages $\rho^{n-1}$ over directions of height $s\sin\phi$, $0\le s\le1$, so $A_K(\theta_\phi)$ and the curvature function
$f=CA_K^{n+1}$ are nondecreasing in $\phi$, with a strict maximum at the equator unless $K$ is a ball. Let $x(\phi)$ be the distance from the
axis of the boundary point with normal $\theta_\phi$. From $x^{n-1}=(n-1)\int_0^\phi f\sin^{n-2}s\cos s\,ds$ the quotient $p=x/\sin\phi$ is
smaller than $R=h(\frac\pi2)=p(\frac\pi2)$ for $\phi<\frac\pi2$, and
\[
h(\phi)=R+\cos\phi\int_\phi^{\pi/2}(R-p(s))\frac{\sin s}{\cos^2s}\,ds>R>p(\phi),\qquad h'=(p-h)\tan\phi<0 .
\]
So a nonincreasing $h$ is constant or \emph{strictly} decreasing, also to second order at $\phi=0,\frac\pi2$. On the other hand (2) is
invariant under $T_\lambda=\mathrm{diag}(1,\dots,1,\lambda)$, and $h_{T_\lambda K}$ is nonincreasing if and only if $\lambda^2\ge\max g$, where
$g=x/(z\tan\phi)$ and $z$ is the height of the boundary point with normal $\theta_\phi$. For $\lambda^2=\max g$ the monotonicity is not strict. Hence
$T_\lambda K$ is a ball. The proof of (2) replaces the explicit integration by the strong maximum principle.

\textbf{Novelty and credit.} We found no earlier global result for $n\ge3$ (searches: arXiv, Crossref, web, December 2026). The inequality behind (3) is
the known monotonicity of the volume product under the curvature image operator (Petty; Lutwak \cite{Lut86}); its use for Problem~8 is ours.

\textbf{What remains.} The problem for bodies without such symmetries.
```

New bibliography entry (data checked on Crossref):

```latex
\bibitem[Lut86]{Lut86} E.~Lutwak, \emph{On some affine isoperimetric inequalities}, J. Differential Geom. \textbf{23} (1986), no.~1, 1--13, DOI
10.4310/jdg/1214439900.
```

### 14.2 Sheet N112: new item (viii), and the changed line "Still open"

```latex
\item[(viii)] \emph{Bodies of revolution, all dimensions (sixth pass; claimed, audit pending).} For every $n\ge3$, every origin-symmetric convex
body of revolution in $\R^n$ that satisfies (1) is an ellipsoid; no smoothness is assumed. This is new for odd $n$ and gives a short proof of (vi)
and (vii). \emph{Proof in brief:} if $h_K$ is a nondecreasing function of the angle $\phi$ between the normal and the axis, then so is $\rho_K$ as a function of
the angle from the axis, the section function $A_K(\theta_\phi)$, an average of $\rho_K^{n-1}$ over directions of height $s\sin\phi$, is
nonincreasing, and $h_K=C/A_K$ is again nondecreasing, now strictly (uniformly up to $\phi=0,\frac\pi2$), unless $K$ is a ball. But (1) is invariant under
$\mathrm{diag}(1,\dots,1,\lambda)$, and for a suitable $\lambda$ the function $h$ is nondecreasing and not strictly so. For $n=2$ there is no average, and
Radon curves are solutions. The same holds for bodies in $\R^p\times\R^q$, $p,q\ge2$, invariant under $O(p)\times O(q)$ with $C^2$
boundary of positive curvature.
```

`\noindent\emph{Still open:} the problem itself, for bodies without rotational symmetries.`

### 14.3 Sheet N108: new item (ix), and the changed line "Still open"

```latex
\item[(ix)] \emph{Bodies of revolution: complete answer in $\R^3$ (seventh pass; claimed, audit pending).} For every $n\ge3$, every strictly
convex body of revolution in $\R^n$ satisfying (P2) is an ellipsoid. Together with (iv): the convex bodies of revolution in $\R^3$ satisfying
(P2), in particular those satisfying (FP), are exactly the centred ellipsoids of revolution and the centred circular cylinders. \emph{Proof in
brief:} let $h_K$ be a nonincreasing function of the angle $\phi$ between the normal and the axis. Then the shadows $K|\theta_\phi^\perp$, suitably
identified, increase with $\phi$, so $h_{\Pi K}$ is nondecreasing in $\phi$, and $h_{\Pi^2K}$ is again nonincreasing, now strictly (uniformly up to
$\phi=0,\frac\pi2$) unless $K$ is a ball. But (P2) is invariant under $\mathrm{diag}(1,\dots,1,\lambda)$, and for a suitable $\lambda$ the function $h$ is
nonincreasing and not strictly so. The regularity needed at the pole and at the equator follows from strict convexity by a bootstrap argument; for the
cylinder no such $\lambda$ exists.
```

`\noindent\emph{Still open:} fixed points with infinitely many segment summands, and the full classification.`

---

Last change: 15:25 PT.
