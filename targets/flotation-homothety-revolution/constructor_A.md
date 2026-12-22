Curated by Paata Ivanisvili

# N123: the homothety conjecture for a single density: all origin-symmetric planar bodies, and bodies with rotational symmetry in R^n

## CLAIMS

**Definitions.** Let `K` in `R^n` be a convex body with `K = -K`, `0 < delta < |K|`, and let `t_delta(theta)` be the number with `|K n {<x,theta> >= t_delta(theta)}| = delta` (`theta` a unit vector).
* *Body of flotation* (convex floating body), for `delta < |K|/2`: `K_delta = intersection over all theta of {x : <x,theta> <= t_delta(theta)}`. (On the sheet: `K^D`, `D = delta/|K|`.)
* *Body of buoyancy*: the convex body `B_delta(K)` with support function `h(theta) = (1/delta) int_{K n {<x,theta> >= t_delta(theta)}} <x,theta> dx`.
* `O(p)xO(q)` acts on `R^p x R^q` by `(y,z) -> (Uy,Vz)`; `p,q >= 1`. An ellipsoid is a linear image of the unit ball (centred at 0).

> **Theorem 3 (main claim: it answers the Question of the sheet).** Let `K` in `R^2` be a convex body with `K = -K`. If `K_delta = lambda K` for **one** `delta` in `(0,|K|/2)` and some `lambda > 0`, then `K` is an ellipse.

> **Theorem 1.** Let `p,q >= 1`, `n = p+q`, and let `K` in `R^n = R^p x R^q` be a convex body invariant under `O(p)xO(q)`. If `K_delta = lambda K` for **one** `delta` in `(0,|K|/2)` and some `lambda > 0`, then `K` is an ellipsoid.
>
> *Special cases.* (a) `n = 2` (contained in Theorem 3; the proof here is independent of the one of Theorem 3): every origin-symmetric planar convex body that has an axis of symmetry (a line in which it is mirror symmetric); hence also every origin-symmetric planar convex body `K` with `SK = K` for some linear map `S`, `S^2 = Id`, `S != Id, -Id`.
> (b) `q = 1`, `n >= 3`: every origin-symmetric convex body of revolution in `R^n`.
>
> **Theorem 2.** Let `K` be as in Theorem 1. If `B_delta(K) = lambda K` for **one** `delta` in `(0,|K|)` and some `lambda > 0`, then `K` is an ellipsoid.

No smoothness, no closeness to the ball or to an ellipse, no restriction on `delta` or `lambda` is assumed. (For origin-symmetric `K` a homothety between `K` and `K_delta` or `B_delta(K)` is automatically centred at 0.)

**Not claimed:** for `n >= 3`, origin-symmetric bodies without the symmetry of Theorem 1; for the body of buoyancy, bodies (also planar ones) without the symmetry of Theorem 2; bodies that are not origin-symmetric (for them the planar conjecture is false, [ANRSY26, Theorem 1.2]).

---

Problem id: N123 (half sheet). Role: constructor A, seventeenth pass, convex geometry. Times (PT, 21 December 2026): started 15:44, target fixed 15:52; Theorem 3 (Section 7) was found late and added between 16:20 and 16:40; last change: see the end.

**Status: PROVED** (complete proofs below, not audited; Theorem 3 has had less checking time than Theorems 1 and 2). One external theorem is used, for Theorems 1 and 3: Meyer-Reisner [MR91, Theorem 3] (for origin-symmetric `K` every support hyperplane of `K_delta` cuts off volume exactly `delta`, `K_delta` is strictly convex, and its boundary points are the centroids of the corresponding sections of `K`).

**Idea (Theorems 1, 2).** The problem is invariant under linear maps. If the radial function of `K` is monotone in the angle from `R^q`, then in every section `K n {<x,theta> = t}` the half on one side of the foot point contains the mirror image of the other half; so the centroid lies on that side, and this gives the sign of the derivative of the support function of `K_delta`: monotone in, monotone out.
A map `(y,z) -> (y,mu z)` makes the support function of `K` monotone with a critical point inside `(0,pi/2)`. There the section is mirror symmetric, so the radial function is constant on an interval; Section 5 shows by an elementary argument on the circle that this interval is everything.

**Idea (Theorem 3).** The same equation, but with all of `SL(2)`. For very eccentric `T` the support function of `TK` has one maximum and one minimum per half-turn; if `K` is not an ellipse, then for the `T` that minimizes `int h_{TK}^2` its derivative has at least four sign changes per half-turn. So some `TK` is at the border: still monotone on two complementary arcs, but with a degenerate critical point. The equation excludes this, first if the monotonicity is strict, and then in general by an argument on the circle for the arcs where `h` is constant.

| Claim | Tag |
|---|---|
| Theorem 3 | [proved], given [MR91, Theorem 3] |
| Theorem 1 | [proved], given [MR91, Theorem 3] |
| Theorem 2 | [proved], self-contained |
| one density, all origin-symmetric bodies in `R^n`, `n >= 3` | [open] |

---

## 1. Set-up

Let `K` be as in Theorem 1. For unit vectors `xi` in `R^p`, `eta` in `R^q` put `e = (xi,0)`, `e' = (0,eta)`,

`theta_phi = sin(phi)e+cos(phi)e'`, `theta_phi' = cos(phi)e-sin(phi)e'`.

`h(phi) = h_K(theta_phi)`, `rho(beta) = rho_K(theta_beta)`, `t(phi) = t_delta(theta_phi)`. By invariance these do not depend on `xi,eta`; they are even and symmetric about `pi/2`. For real `alpha` let `[alpha]` be the distance from `alpha` to `pi Z`; so `rho(alpha) = rho([alpha])`, and `[alpha]` is in `[0,pi/2]`.
For `x != 0` with `R^q`-component `x_q` let `beta(x)` in `[0,pi/2]` be given by `cos beta(x) = |x_q|/|x|`. Then

(1.1) `x` is in `K` iff `|x| <= rho(beta(x))`; on the boundary there is equality.

`M = {(u,v) : ue+ve' in K}` is a planar convex body, symmetric in both axes, with support function `h` (by invariance the maximum of `<.,theta_phi>` over `K` is attained in `span(e,e')`) and radial function `rho`. `Z = h(0) = rho(0)`, `R = h(pi/2) = rho(pi/2)`.

**The equation for Theorem 1.** By [MR91, Theorem 3] `h_{K_delta} = t_delta`, `K_delta` is strictly convex, and its boundary point with normal `theta` is the centroid of `K n {<x,theta> = t_delta(theta)}`. So if `K_delta = lambda K`, then `K` is strictly convex, `h` is `C^1`, the boundary point with normal `theta_phi` is `X(phi) = x(phi)e+z(phi)e'`,

(1.2) `x = h sin phi+h'cos phi`, `z = h cos phi-h'sin phi`,

and with `S_phi = K n {<x,theta_phi> = t(phi)}` and `c(phi)` its centroid

(1.3) `t(phi) = lambda h(phi)`, `lambda X(phi) = c(phi)`, in particular `lambda h'(phi) = <c(phi),theta_phi'>`.

Since `0 < t(phi) < h(phi)`, we have `0 < lambda < 1`.

**Linear maps.** `(TK)_{|det T| delta} = T(K_delta)` for `T` in `GL(n)`; so for `T_mu = (id_p, mu id_q)`, `mu > 0`, the body `T_mu K` satisfies the hypotheses of Theorem 1 with the same `lambda`. Its function `h` is `h_mu(phi) = h_M(sin phi, mu cos phi)`; as the gradient of `h_M` is the support point,

(1.4) `h_mu'(phi) = x(psi)cos phi-mu z(psi)sin phi = mu^{-1} sin(phi) z(psi)(g(psi)-mu^2)`, `tan psi = tan phi/mu`, `g = x/(z tan phi)`.

---

## 2. Two lemmas on monotone profiles

**Lemma 1.** Let `rho` be nonincreasing on `[0,pi/2]`, `0 < phi < pi/2`, `s > 0`, `S = K n {<x,theta_phi> = s}`, and let `R_phi` be the reflection `x -> x-2<x,theta_phi'>theta_phi'`. If `x` is in `S` and `<x,theta_phi'> > 0`, then `R_phi x` is in `S`. Hence `int_S <x,theta_phi'>dx <= 0`, and if `S` meets the interior of `K`, equality holds only if `R_phi S = S`.

*Proof.* Write `x = s theta_phi+sigma theta_phi'+w`, `sigma > 0`, `w` orthogonal to `e,e'`, `w = (w_p,w_q)`. `R_phi x = s theta_phi-sigma theta_phi'+w` has the same norm and lies in the same hyperplane. The `R^q`-components of `x` and `R_phi x` have the squared norms `(s cos phi-sigma sin phi)^2+|w_q|^2` and `(s cos phi+sigma sin phi)^2+|w_q|^2`; the second is larger, by `4s sigma sin phi cos phi > 0`.
So `beta(R_phi x) < beta(x)` and `rho(beta(R_phi x)) >= rho(beta(x)) >= |x| = |R_phi x|`; by (1.1) `R_phi x` is in `K`. So the reflection of `S n {sigma > 0}` is contained in `S n {sigma < 0}`, and the integral is `-int |sigma|` over the rest of `S n {sigma < 0}`. If it vanishes, the rest is a null set; as `S` is a convex body in its hyperplane and `R_phi S` is closed, `S = R_phi S`. []

**Lemma 2.** Let `K` be strictly convex (so `h` is `C^1`).
(a) If `h' <= 0` on `[0,pi/2]`, then `rho` is nonincreasing on `[0,pi/2]`.
(b) If `rho = r` on an interval `J` in `[0,pi/2]` of positive length, then `h = r` and `h' = 0` on `J`.

*Proof.* (a) For almost every `beta` in `(0,pi/2)` the Lipschitz function `rho` is differentiable, the boundary point of `M` in direction `beta` has a unique normal `theta_phi`, `phi` in `[0,pi/2]`, and `rho'(beta)/rho(beta) = tan(beta-phi)`. `phi` is not `0` or `pi/2`, because `X(0) = Ze'`, `X(pi/2) = Re`. The point `X(phi) = h theta_phi+h'theta_phi'` has direction `phi+arctan(h'/h)`, so `tan(beta-phi) = h'(phi)/h(phi) <= 0`.
(b) Over the interior of `J` the boundary of `M` is an arc of the circle of radius `r` about 0, so `theta_beta` is the normal at `r theta_beta` and `h(beta) = r`. The rest is continuity of `h,h'`. []

---

## 3. Bounds at the ends, and the normalization (Theorem 1)

**Lemma 3.** Under the hypotheses of Theorem 1 there is `C` with `C^{-1}sin phi <= x(phi) <= C sin phi`, `C^{-1}cos phi <= z(phi) <= C cos phi` for `0 < phi < pi/2`.

*Proof.* The statement for `z` is the one for `x` with the roles of `R^p`, `R^q` exchanged (`phi -> pi/2-phi`). `x` is nondecreasing on `[0,pi/2]` (monotonicity of the support point along the boundary of `M` in the closed quadrant) and `x <= R`; so only small `phi` matter. In this proof `c,C` are positive constants independent of `phi`.
For `|tau| < Z` let `K_tau = {w in e'^perp : w+tau e' in K}`. By symmetry and convexity `K_{-tau} = K_tau`, `K_tau` decreases in `|tau|`, and `K_tau` is invariant under `w -> w* = w-2<w,e>e`. Let `B` be the unit ball of `e'^perp`.
(i) *If `0 < tau < tau'`, then `K_tau` contains `K_{tau'}+c(tau'-tau)B`, with `c` uniform for `tau,tau'` in a compact subinterval of `(0,Z)`.* If `w` is in `K_{tau'}` and in the boundary of `K_0`, then `w` is a boundary point of `K` and the midpoint of the segment from `w-tau'e'` to `w+tau'e'` in `K`, which contradicts strict convexity. So `K_{tau'}+dB` is contained in `K_0` for some `d > 0`, uniformly. By convexity
`K_tau` contains `(1-s)K_{tau'}+sK_0`, `s = (tau'-tau)/tau'`, hence `K_{tau'}+sdB`.
(ii) *If `0 <= tau < tau' <= tau_1 < Z`, then `K_tau` is contained in `K_{tau'}+C(tau'-tau)B`*: combine `w+tau e'` with `Ze'`.
Let `phi` be small. The projection along `e'` maps `S_phi` linearly and bijectively onto `S^ = {w : w in K_{tau(w)}}`, `tau(w) = (t(phi)-<w,e>sin phi)/cos phi`; it maps the centroid to the centroid and preserves `<.,e>`. As `phi -> 0`, `tau(w) -> lambda Z` uniformly. `w*` is in `S^` iff `w` is in `K_{tau(w*)}`, and for `<w,e> > 0` `tau(w*) = tau(w)+2<w,e>tan phi > tau(w)`. Hence by (1.3)

`lambda x(phi)|S^| = int_{S^} <w,e>dw = int_E <w,e>dw`, `E = {w : <w,e> > 0, w in K_{tau(w)}, w not in K_{tau(w*)}}`.

By (ii) `|E| <= C phi`, so `x(phi) <= C phi`. For the lower bound fix `k > 0` such that `{<w,e> > k}` meets the interior of `K_{tau_1}`, `lambda Z < tau_1 < Z`. For `<w,e> > k`: `tau(w) <= tau_a := (t-k sin phi)/cos phi`, `tau(w*) >= tau_b := (t+k sin phi)/cos phi`; so `E` contains `{<w,e> > k} n (K_{tau_a} \ K_{tau_b})`, and by (i) `K_{tau_a}` contains `K_{tau_b}+c phi B`. For all `u` orthogonal to `e` in
a set of positive `(n-2)`-dimensional measure (for `n = 2`: `u = 0`) the line `u+Re` meets `K_{tau_1}`, which is contained in `K_{tau_b}`, in a point with `<w,e> > k`; it leaves `K_{tau_b}` at a later point, and the next piece of length `c phi` belongs to `K_{tau_a} \ K_{tau_b}`. So `|{<w,e> > k} n E| >= c phi` and `x(phi) >= c phi`. []

**Normalization.** By Lemma 3 `g = x/(z tan phi)` is continuous, positive and bounded on `(0,pi/2)`. Let `mu^2 = sup g` and replace `K` by `T_mu K`; all statements above hold for the new body, with the same `lambda`. By (1.4), and since `z(psi)/cos phi` is bounded,

(N1) `h' <= 0` on `[0,pi/2]`, hence `rho` is nonincreasing on `[0,pi/2]` (Lemma 2(a));
(N2) there are `phi_j` in `(0,pi/2)` with `h'(phi_j)/(sin phi_j cos phi_j) -> 0`.

We show that the new body is a ball.

---

## 4. There is a critical point inside

**Lemma 4.** There is `phi` in `(0,pi/2)` with `h'(phi) = 0`.

*Proof.* Let `phi_j -> phi_*` in `[0,pi/2]`. If `0 < phi_* < pi/2`, then `h'(phi_*) = 0`. Let `phi_*` be `0` or `pi/2`, and `eps_j = sin phi_j cos phi_j -> 0`. Put `s_j = t(phi_j)`.
*Polar coordinates in the section.* `s_j theta_{phi_j} -> lambda X(phi_*)`, an interior point of `K`. Write unit vectors orthogonal to `theta_phi` as `omega = omega_1theta_phi'+omega_2`, `omega_2` orthogonal to `e,e'`; the coordinates `(omega_1,omega_2)` do not depend on `phi`. For large `j` the section `S_{phi_j}` consists of the points `s_j theta_{phi_j}+q omega`, `0 <= q <= q_j(omega)`, and `q_j` converges uniformly to a
positive continuous function. For `omega_1 > 0` let `q^+ = q_j(omega)`, `q^- = q_j(-omega_1theta'+omega_2)`. By Lemma 1 `q^+ <= q^-`, and by (1.3)

(4.1) `lambda|h'(phi_j)||S_{phi_j}| = (1/n) int_{omega_1 > 0} omega_1((q^-)^n-(q^+)^n)d omega`

(for `n = 2` the integral is the single term `omega = theta'`). By (N2) this is `o(eps_j)`. So, after passing to a subsequence, `q^- - q^+ = o(eps_j)` for almost every `omega` with `omega_1 > 0`. Fix such an `omega`, and let `x^+ = s_j theta+q^+omega`, `x^- = s_j theta+q^-(-omega_1theta'+omega_2)`: boundary points of `K` with `|x^-|-|x^+| = o(eps_j)`. Let `beta^+-` `= beta(x^{+-})`.
*The angles.* With `A = s_j cos phi_j`, `B^{+-} = q^{+-}omega_1sin phi_j` the squared norms of the `R^q`-components satisfy

`|x^-_q|^2-|x^+_q|^2 = (A+B^-)^2-(A-B^+)^2+o(eps_j) = (B^-+B^+)(2A+B^- - B^+)+o(eps_j) >= 2AB^- +o(eps_j) >= c eps_j`.

Hence `cos^2 beta^- -cos^2 beta^+ >= c eps_j`, so `beta^+ -beta^- >= c eps_j`. Both angles tend to the same limit `beta_*`, because the limits of `x^+` and `x^-` are mirror images in `e` (if `phi_* = 0`) or in `e'` (if `phi_* = pi/2`), and `0 < beta_* < pi/2`: for `phi_* = 0` the limit of `x^+` has `<.,e'> = lambda Z > 0` and `<.,e> > 0`; for `phi_* = pi/2` it has `<.,e> = lambda R > 0` and `<.,e'> < 0`.
*Conclusion.* `rho(beta^-)-rho(beta^+) = |x^-|-|x^+| = o(beta^+ -beta^-)`. Suppose `h'(beta_*) != 0`. For almost every `beta` near `beta_*`, `rho'/rho = tan(beta-phi) = h'(phi)/h(phi)` with the normal angle `phi = phi(beta)`. As `beta -> beta_*`, every limit point `phi_0` of `phi(beta)` is a normal angle at the boundary point in direction `beta_*`, so `phi_0` is in `(0,pi/2)` and `beta_* = phi_0+arctan(h'(phi_0)/h(phi_0))`; `h'(phi_0) = 0` would give `phi_0 = beta_*` and
`h'(beta_*) = 0`. So `h'(phi_0) < 0` for all these `phi_0`, and by compactness `rho' <= -c` almost everywhere near `beta_*`, which contradicts `rho(beta^-)-rho(beta^+) = o(beta^+ -beta^-)`. So `h'(beta_*) = 0`. []

---

## 5. Propagation (proof of Theorem 1)

Let `Zer = {phi in (0,pi/2) : h'(phi) = 0}`: not empty, closed in `(0,pi/2)`.

**Lemma 5.** For `phi` in `Zer` there are `r_phi > 0` and `gamma_phi` in `(0,pi/2)`, continuous in `phi`, with `lambda h(phi) = r_phi cos gamma_phi` and

`rho = r_phi` on `J(phi) := [ |phi-gamma_phi| , [phi+gamma_phi] ]`, an interval of positive length in `[0,pi/2]`.

(`[phi+gamma]` is `phi+gamma` if this is `<= pi/2`, and `pi-phi-gamma` otherwise.) Moreover `J(phi) n (0,pi/2)` is contained in `Zer`.

*Proof.* By (1.3) and Lemma 1 `S_phi` is invariant under `R_phi`. So the chord of `M` at the level `t(phi)` in direction `theta_phi`, a non-degenerate segment since `0 < t(phi) < h(phi)`, is symmetric about its foot point: its ends are `t(phi)theta_phi +- l theta_phi'`, `l > 0`. They have the norm `r = sqrt(t^2+l^2)` and the directions `phi +- gamma`, `gamma = arctan(l/t)`. So `rho(|phi-gamma|) = rho([phi+gamma]) = r`. For `0 < phi,gamma < pi/2` we have `|phi-gamma| < phi+gamma` and
`|phi-gamma| < pi-phi-gamma`, so the interval has positive length, and `rho = r` on it by monotonicity. The chord depends continuously on `phi`. The last statement is Lemma 2(b). []

**Lemma 6.** There is `phi` in `Zer` with `phi` in `J(phi)`.

*Proof.* Suppose not. For `phi` in `Zer` either `|phi-gamma_phi| > phi`; then `gamma_phi > 2phi`, so `phi < pi/4`. Or `[phi+gamma_phi] < phi`; then `pi-phi-gamma_phi < phi`, so `phi > (pi-gamma_phi)/2 > pi/4`. So `Zer` is the union of `U = Zer n (0,pi/4)`, where `J(phi)` lies to the right of `phi`, and `D = Zer n (pi/4,pi/2)`, where `J(phi)` lies to the left of `phi`; `pi/4` is not in `Zer`.
If `U` is not empty, it has a largest element `u` (`Zer` is closed in `(0,pi/2)` and does not contain `pi/4`). `J(u)` has positive length and lies to the right of `u`; so `J(u) n (0,pi/2)`, a subset of `Zer`, is contained in `D`. Hence `D` is not empty, and with its smallest element `d`: `gamma_u-u = min J(u) >= d`.
If `D` is not empty, then in the same way `J(d) n (0,pi/2)` is contained in `U`, `U` is not empty, and `pi-d-gamma_d = max J(d) <= u`.
As `Zer` is not empty, both hold, and `pi-gamma_d <= u+d <= gamma_u`: impossible, because `gamma_u,gamma_d < pi/2`. []

**End of the proof.** Let `phi_1` be as in Lemma 6 and `r = r_{phi_1}`. By Lemma 2(b) `h = r` on `J(phi_1)`, so `h(phi_1) = r` and `cos gamma_{phi_1} = lambda`. Let `gamma_0 = arccos lambda`, `0 < gamma_0 < pi/2`. Let `[a,b]` be the set where `rho = r` on `[0,pi/2]`: an interval, by monotonicity, which contains `J(phi_1)`; so `a < b`. On `[a,b]` `h = r`, `h' = 0`. Let `I = [a,b] n (0,pi/2)`, a subset of `Zer` which contains `phi_1`.

*For all `phi` in `I`: `r_phi = r`, `gamma_phi = gamma_0`.* The set of `phi` in `I` with `r_phi = r` contains `phi_1` and is closed in `I`. It is open in `I`: if `r_phi = r`, then `J(phi)` is an interval of positive length in `[a,b]`; for `phi'` in `I` near `phi` `J(phi')` meets its interior, so `r_{phi'} = r`. As `I` is connected, `r_phi = r` on `I`, and `cos gamma_phi = lambda h(phi)/r_phi = lambda`. Therefore

(5.1) `|phi-gamma_0| >= a` and `[phi+gamma_0] <= b` for all `phi` in `I`.

*`a = 0`.* Suppose `a > 0`. (5.1) for `phi = a` gives `|a-gamma_0| >= a`, so `a < gamma_0`. If `gamma_0 <= b`, then `gamma_0` is in `I` and (5.1) for `phi = gamma_0` gives `0 >= a`, a contradiction. So `b < gamma_0 < pi/2`, and (5.1) for `phi = b` gives `gamma_0-b >= a`, i.e. `a+b <= gamma_0`, and `[b+gamma_0] <= b`, which forces `b+gamma_0 > pi/2`. If `a+gamma_0 <= pi/2`, there is `phi` in `[a,b]` with `phi+gamma_0 = pi/2`, and (5.1) gives `pi/2 <= b`, a contradiction. So
`a+gamma_0 > pi/2`, and (5.1) for `phi = a` gives `pi-a-gamma_0 <= b`, i.e. `a+b >= pi-gamma_0`. Together `gamma_0 >= pi/2`, a contradiction.
*`b = pi/2`.* Suppose `b < pi/2`; `a = 0`. As before `[b+gamma_0] <= b` forces `b+gamma_0 > pi/2`; as `gamma_0 < pi/2`, there is `phi` in `(0,b)` with `phi+gamma_0 = pi/2`, and (5.1) gives `pi/2 <= b`, a contradiction.

So `rho = r` on `[0,pi/2]`, the normalized body is a ball, and `K` is an ellipsoid. []

*The special cases.* (a) `n = 2`: an axis of symmetry of an origin-symmetric body contains its centroid 0; with `x -> -x` the body is also symmetric in the orthogonal line, i.e. invariant under `O(1)xO(1)`. If `SK = K` with a linear involution `S != +-Id`, choose `T` in `GL(2)` such that `TST^{-1}` is an orthogonal reflection, and use the linear invariance. (b) is `q = 1`; `K = -K` holds by assumption.

*Where `delta < |K|/2` is used.* It gives `lambda > 0`, i.e. `gamma_0 < pi/2`, and this is what is contradicted in Lemma 6 and at the end. For `lambda -> 0` in the plane the equation degenerates to `h(phi)rho(phi+pi/2) = const`, which has non-elliptic solutions with two axes of symmetry (Radon curves, e.g. the affine-regular hexagon).

---

## 6. Proof of Theorem 2

**Reduction and equation.** For `K = -K` the substitution `x -> -x` gives `delta h_{B_delta} = (|K|-delta)h_{B_{|K|-delta}}`; so we may assume `0 < delta <= |K|/2`, i.e. `0 <= t(phi) < h(phi)`. `h_{B_delta}(v) = max{(1/delta) int_E <x,v>dx : E in K, |E| = delta}` for all `v`, and for `v != 0` the maximizer is unique up to null sets, `E = K n {<x,v> >= t}`; so `h_{B_delta}` is convex, differentiable for `v != 0`, and its gradient is the centroid of the cut-off part. Hence `B_delta(K)` is strictly convex, and if `B_delta(K) = lambda K`, then
`K` is strictly convex, `h` is `C^1`, (1.2) holds, and

(6.1) `lambda X(phi) = (1/delta) int_{K n {<x,theta_phi> >= t(phi)}} x dx`; `lambda delta h'(phi) = int_{t(phi)}^{h(phi)} ( int_{K n {<x,theta_phi> = s}} <x,theta_phi'>dx ) ds`.

`B_{|det T|delta}(TK) = T B_delta(K)`, so the class is invariant under the maps `T_mu`, and (1.4) holds.

**Bounds.** *Lemma 3 holds for Theorem 2.* As before only small `phi` and `x` have to be considered. For `w` in `K_0` let `{tau : w+tau e' in K} = [-f(w),f(w)]`; `f(w*) = f(w)`. The part of this fibre in the cut-off set has the length `L(w) = (f(w)-max(tau(w),-f(w)))_+`, `tau(w) = (t(phi)-<w,e>sin phi)/cos phi`, which is a nonincreasing, 1-Lipschitz function of `tau(w)`. So by (6.1) `lambda delta x(phi) = int_{<w,e> > 0} <w,e>(L(w)-L(w*))dw` with `0 <= L(w)-L(w*) <= tau(w*)-tau(w) = 2<w,e>tan phi`: this gives `x <= C phi`.
Choose a compact set of positive measure in `{w : <w,e> > 0, f(w) > t(0), f(w) > 0}`; on it, for small `phi`, `-f(w) < tau(w) < tau(w*) < f(w)`, so `L(w)-L(w*) = 2<w,e>tan phi`: this gives `x >= c phi`. (Note `0 <= t(0) < Z`.)
So we can normalize as in Section 3 and have (N1), (N2).

**A critical point inside.** *Lemma 4 holds.* If `phi_*` is `0` or `pi/2`, take `0 < s_1 < s_2` with `t(phi_*) < s_1`, `s_2 < h(phi_*)`. For `s` in `[s_1,s_2]` the points `s theta_{phi_*}` are interior points of `K`. By Lemma 1 all inner integrals in (6.1) with `s > 0` are `<= 0`, so (N2) gives `int_{s_1}^{s_2} int_{omega_1 > 0} omega_1((q^-)^n-(q^+)^n)d omega ds = o(eps_j)`, where `q^{+-}` now refer to the section at the level `s`. After passing to a subsequence `q^- - q^+ = o(eps_j)` for almost every `(s,omega)`. Fix one such pair; from here on the
proof of Lemma 4 applies with `s_j` replaced by the constant `s`.

**Propagation.** Let `h'(phi) = 0`, `0 < phi < pi/2`. By (6.1) and Lemma 1 the inner integrals vanish for almost all, hence by continuity for all `s` in `(t(phi),h(phi))`. As in Lemma 5 the chord of `M` at the level `s` has ends of norm `r_s` in the directions `phi +- gamma_s`, `s = r_s cos gamma_s`, `0 < gamma_s < pi/2`, and `rho = r_s` on `J_s = [ |phi-gamma_s| , [phi+gamma_s] ]`, an interval of positive length that depends continuously on `s`. So `r_s` is locally constant in `s`, hence constant. As `s -> h(phi)`
the chord shrinks to `X(phi) = h(phi)theta_phi`; so `r_s = h(phi)` and `gamma_s = arccos(s/h(phi))` runs through `(0,gamma(phi))`, `gamma(phi) = arccos(t(phi)/h(phi))` in `(0,pi/2]`. For small `gamma_s`, `J_s = [phi-gamma_s,phi+gamma_s]`, and the ends move continuously; so the union of the `J_s` contains `(phi-gamma(phi),phi+gamma(phi)) n (0,pi/2)`, and `rho = h(phi)` there. By Lemma 2(b) `h' = 0` on this set.
`gamma` is continuous and positive on `[0,pi/2]`, so `gamma(phi) >= gamma_* > 0`. Thus the set of zeros of `h'` in `(0,pi/2)` contains with each point its `gamma_*`-neighbourhood, and `rho` is constant there. As the set is not empty, `rho` is constant on `[0,pi/2]`: the normalized body is a ball and `K` is an ellipsoid. []

---

## 7. The plane without an axis of symmetry (proof of Theorem 3)

`K` in `R^2`, `K = -K`, `0 < delta < |K|/2`, `K_delta = lambda K`. In this section `theta_phi = (cos phi, sin phi)`, `theta_phi' = (-sin phi, cos phi)`, `phi` real; `h(phi) = h_K(theta_phi)`, `rho(beta) = rho_K(theta_beta)`; both have period `pi`. `S = R/pi Z`. "Sign changes" of a function of period `pi` are counted on the circle `S`.
As in Section 1, by [MR91, Theorem 3]: `0 < lambda < 1`, `K` is strictly convex, `h` is `C^1`, `X(phi) = h theta_phi+h'theta_phi'` is the boundary point with normal `theta_phi`, and the chord `K n {<x,theta_phi> = lambda h(phi)}` has the midpoint `lambda X(phi)`. Let `E_+-(phi) = lambda X(phi) +- l(phi)theta_phi'`, `l(phi) > 0`, be its ends. Then

(7.1) `|E_+(phi)|^2-|E_-(phi)|^2 = 4 lambda l(phi)h'(phi)`.

The hypotheses are invariant under `K -> TK`, `T` in `SL(2)`, with the same `delta` and `lambda`.

**Step 1 (regularity). `h` is `C^2` and `R := h''+h > 0`.** Let `r_0B` be contained in `K` and `K` in `R_0B` (`B` the unit disc), `d = (1-lambda)r_0`. As `X(phi)` is in `K`, `lambda X(phi)+dB` is contained in `K`.

(a) *`E_+-` and `X` are Lipschitz.* Let `eps = |phi-phi'|` be small, `y = E_+(phi)`, `E = E_+(phi')`, `m = lambda X(phi')`, `l = l(phi')`, `theta = theta_{phi'}`. Write `y = E+u theta'+v theta`. `|v|` is the distance of `y` from the line of the chord at `phi'`, so `|v| = |<y,theta_{phi'}-theta_phi>+lambda h(phi)-lambda h(phi')| <= C eps`; by continuity `|u| < l`. If `u <= 0`: `y` is a boundary point, so it is not interior to the triangle with the vertices `E, m+-d theta`; this gives `|v| >= d|u|/l`.
If `u > 0`: `E` is not interior to the triangle with the vertices `y, m+-d theta`; its section at the `theta'`-coordinate of `E` has the centre `vl/(l+u)` and the half-length `du/(l+u)`, so `|v| >= du/l`. Hence `|y-E| <= C' eps`. The same holds for `E_-`, and `X = (E_+ +E_-)/(2 lambda)`. So `h'` is Lipschitz, and `X' = R theta_phi'` with `R = h''+h` bounded, a.e.

(b) *`R >= c > 0` a.e.* Let `E_+-` be differentiable at `phi`. From `<E_+-,theta_phi> = lambda h` we get `<E_+-',theta_phi> = lambda h'-<E_+-,theta_phi'> = -+l`. So `E_+-' = -+l theta_phi+c_+-theta_phi'` and `c_+ +c_- = 2 lambda R`. Let `w(s)` be the length of `K n {<x,theta_phi> = s}`; it is even and concave on `(-h(phi),h(phi))`. Its ends for `s` near `t = lambda h(phi)` are the points of the boundary near `E_+-(phi)`, so `w` is differentiable at `t` and `w'(t) = -(c_+ +c_-)/l = -2 lambda R/l`.
By concavity `-w'(t) >= (w(0)-w(t))/t`, and `w(0)-w(t) = 2(rho(phi+pi/2)-l(phi)) > 0`, because `l theta_phi' = (E_+ +(-E_-))/2` is the midpoint of two different points of the strictly convex body `K`, i.e. an interior point. By continuity and compactness `R >= c > 0`, with `c` independent of `phi`.

(c) So `|X(phi)-X(phi')| >= c'|phi-phi'|` for `|phi-phi'| <= pi/2`; every boundary point `y` has exactly one outer unit normal `theta_{nu(y)}`, and `nu` is Lipschitz. Let `nu(E_+(phi)) = phi+a_+(phi)`, `nu(E_-(phi)) = phi-a_-(phi)`. As `K` contains `lambda X(phi)+dB`, `l sin a_+- = <E_+--lambda X,theta_{phi+-a_+-}> >= d`. So `sin a_+- >= d/R_0`, and as `E_+-'` is tangent to the boundary, a.e.

(7.2) `E_+' = (l/sin a_+)theta'_{phi+a_+}`, `E_-' = (l/sin a_-)theta'_{phi-a_-}`, hence `2 lambda R = l(cot a_+ +cot a_-)`.

`l, a_+, a_-` are Lipschitz functions of `phi`, so `R` is (a.e. equal to) a Lipschitz function; hence `h` is `C^2`, `R >= c > 0` everywhere, `E_+-` are `C^1` and (7.2) holds everywhere.

*Directions of the ends.* Let `alpha_+-(phi)` be the continuous arguments of `E_+-(phi)` with `phi-pi/2 < alpha_-(phi) < alpha_+(phi) < phi+pi/2` (note `<E_+-,theta_phi> = lambda h > 0`). By (7.2) `alpha_+-` are `C^1` with `alpha_+-' = l h(phi+-a_+-)/(sin a_+-|E_+-|^2) > 0`, and `alpha_+-(phi+pi) = alpha_+-(phi)+pi`. So they induce orientation preserving homeomorphisms of `S`, and `0 < alpha_+ -alpha_- < pi`: *`alpha_+(phi)` and `alpha_-(phi)` are different points of `S`.*

**Step 2 (the critical set).** `rho` is `C^1`, and as in Lemma 2(a) `rho'(beta)/rho(beta) = tan(beta-phi) = h'(phi)/h(phi)`, where `phi = phi(beta)` is the normal angle at the boundary point in direction `beta`, an increasing homeomorphism of `S`. So `rho'(beta) = 0` iff `h'(phi(beta)) = 0`, and then `phi(beta) = beta`. With `Q = rho^2` and
`D(phi) = Q(alpha_+(phi))-Q(alpha_-(phi)) = 4 lambda l h'`:

(7.3) `Crit := {h' = 0} = {rho' = 0} = {Q' = 0} = {D = 0}`; on `Crit` `rho = h`; `sign Q'(beta) = sign h'(phi(beta))`, and `beta -> phi(beta)` fixes the points of `Crit`.

For `phi` in `Crit` `alpha_+-(phi) = phi +- gamma(phi)`, `0 < gamma(phi) < pi/2`, `cos gamma(phi) = lambda h(phi)/|E_+-(phi)|`.

**Step 3 (normalization).** Let `G` be the set of `T` in `SL(2)` such that `(h_{TK})'` has at most two sign changes. `G` is closed (four values of alternating sign persist under uniformly small perturbations).

(i) *`G` is not empty.* For `T = diag(mu^{-1/2},mu^{1/2})`, `h_{TK}(theta_phi) = mu^{-1/2}h_K(cos phi,mu sin phi)`. Let `theta_psi` be the direction of `(cos phi,mu sin phi)`; `phi -> psi` is an increasing homeomorphism of `S`. With `X = (x_1,x_2)`, `(h_{TK})'(phi)` is a positive multiple of `w_mu(psi) = x_2(psi)cos psi-mu^{-2}x_1(psi)sin psi`. As `mu -> infinity`, `w_mu -> w = x_2 cos psi` in `C^1(S)`. On `(-pi/2,pi/2)` `x_2` increases strictly from `-h(pi/2)` to `h(pi/2)` (`x_2' = R cos psi`);
so `w` has exactly two zeros on `S`: the zero `psi_1` of `x_2`, `w'(psi_1) = R cos^2 psi_1 > 0`, and `pi/2`, `w'(pi/2) = -h(pi/2) < 0`. Both are simple, so `w_mu` has exactly two zeros for large `mu`, and `T` is in `G`.

(ii) *If `K` is not an ellipse, `G` is not `SL(2)`.* `F(T) = int_0^pi h_{TK}(theta_phi)^2d phi` is continuous and tends to infinity with `||T||` (`h_{TK}(theta) >= r_0|T^t theta|`); let `T` be a minimizer and `H = h_{TK}`. For symmetric `A` with trace 0 let `q(phi) = <theta_phi,A theta_phi>`; `q' = 2<theta_phi',A theta_phi>`, `q'' = -4q`. The derivative of `F(exp(sA)T)` at `s = 0` is
`2 int H<grad h_{TK}(theta_phi),A theta_phi> = int (2H^2q+HH'q') = int (2H^2q-(1/2)H^2q'') = 4 int H^2q`. So `H^2`, and hence `HH'`, is orthogonal to `cos 2phi` and `sin 2phi`; `HH'` is also orthogonal to `1`. If `H'` had at most two sign changes, there would be `m <= M <= m+pi` with `H' >= 0` on `[m,M]`, `H' <= 0` on `[M,m+pi]`; then
`sin(phi-m)sin(M-phi) = (cos(2phi-m-M)-cos(M-m))/2` is orthogonal to `HH'` and their product is `>= 0`; so `H' = 0`, `TK` is a disc and `K` an ellipse.

(iii) From now on suppose that `K` is not an ellipse. `SL(2)` is connected, so there are `T_0` in `G` and `T_j -> T_0`, `T_j` not in `G`. Replace `K` by `T_0K`; all of the above holds for the new `K`, `h` is not constant, and `h'` is the limit in `C^1(S)` of functions with at least four sign changes, while `h'` itself has at most two, hence exactly two. If all zeros of `h'` were simple, `h'` would have exactly two zeros, and so would the approximating functions for large `j`, a contradiction. So:

(7.4) there are `m < M < m+pi` in `Crit` with `h' >= 0` on `[m,M]`, `h' <= 0` on `[M,m+pi]`, and `phi_0` in `Crit` with `h''(phi_0) = 0`.

By (7.3) also `Q' >= 0` on `[m,M]` and `Q' <= 0` on `[M,m+pi]`. Let `A = (m,M)`, `B = (M,m+pi)` (open arcs of `S`).

**Step 4. `Crit` contains an arc of positive length.** Suppose not. Then `Q` is strictly increasing on `[m,M]` and strictly decreasing on `[M,m+pi]`. So two different points of `S` with the same value of `Q` lie one in `A` and one in `B`. Let `phi` be in `Crit`. By (7.3) and Step 1 this applies to `alpha_-(phi), alpha_+(phi)`: either `alpha_-` is in `A` and `alpha_+` in `B` (type M: the interval `(alpha_-,alpha_+)` contains a translate of `M`), or `alpha_-` is in `B` and `alpha_+` in `A` (type m).
*There is at most one `phi` in `Crit` (mod `pi`) of type M.* Let `phi < phi' < phi+pi` be of type M, `alpha_-(phi)` in `A+j pi`, `alpha_-(phi')` in `A+j'pi`; then `alpha_+(phi)` is in `B+j pi`, `alpha_+(phi')` in `B+j'pi`, and `j' = j` or `j' = j+1` by monotonicity of `alpha_-`. In the second case replace `(phi,phi')` by `(phi',phi+pi)`; so let `j' = j`. As `alpha_+-` are strictly increasing, `Q(alpha_-(phi)) < Q(alpha_-(phi'))` and `Q(alpha_+(phi)) > Q(alpha_+(phi'))`, which contradicts `D(phi) = D(phi') = 0`. In the same way there is at most one of type m.
So `Crit = {m,M}`, and `phi_0` is `m` or `M`. As `h'(phi_0) = h''(phi_0) = 0`, `0 = D'(phi_0) = Q'(alpha_+)alpha_+' -Q'(alpha_-)alpha_-'` at `phi_0`. One of the points `alpha_+-(phi_0)` is in `A`, where `Q' >= 0`, the other in `B`, where `Q' <= 0`, and `alpha_+-' > 0`; so `Q'` vanishes at both, i.e. both are in `Crit = {m,M}`. But `A` and `B` do not contain `m,M`: a contradiction.

**Step 5. Arcs of `Crit` are translated into arcs of `Crit`.** Let `P` be a connected component of `Crit` of positive length; `P` is not `S`. On `P` `Q` is constant and `rho = h = r`. On the interior of `P` `D = 0`, so `D' = 0`, i.e. `Q'(alpha_+)alpha_+' = Q'(alpha_-)alpha_-'`; so `Q'(alpha_+)`, `Q'(alpha_-)` are both positive, both negative, or both 0. If both are positive, `alpha_+(phi)` and `alpha_-(phi)` are two different points of `A` with the same value of `Q`; `Q` is nondecreasing on `A`, hence constant between them, and `Q' = 0` at these points, a contradiction. "Both negative" is excluded in the same way with `B`.
So `alpha_+(P)` and `alpha_-(P)` are contained in `Crit`, hence in components `P_+`, `P_-`, on which `rho` is constant, with the same constant `r'` (as `D = 0` on `P`). So `cos gamma(phi) = lambda r/r'` for `phi` in `P`: *`gamma` is a constant `gamma_P` in `(0,pi/2)` on `P`, and `alpha_+-(P) = P +- gamma_P`.*

Let `L < pi` be the maximal length of a component of `Crit` (it exists: the components are disjoint), and `PP` the finite set of the components of length `L`. For `P` in `PP`, `P+gamma_P` is contained in `P_+` and has the length `L`, so it equals `P_+`; the same for `P_-`. So `alpha_+` and `alpha_-` induce injective, hence bijective maps of `PP` to itself, `alpha_+-(P) = P+-gamma_P`. As `0 < 2 gamma_P < pi`:

(7.5) `alpha_+(P)`, `alpha_-(P)` and `P` satisfy `alpha_+(P) != alpha_-(P)`, `alpha_+(P) != P`, `alpha_-(P) != P`; `rho` has the same value on `alpha_+(P)` and `alpha_-(P)`.

**Step 6. Conclusion.** By monotonicity of `Q` on `[m,M]` and on `[M,m+pi]` the set where `rho` has a given value is one arc if the value is `max rho` or `min rho`, and otherwise consists of one arc (or point) in `A` and one in `B`. So for each value there are at most two elements of `PP`, and if there are two, one is in `A` and the other in `B`. Let `tau = alpha_- o alpha_+^{-1}`, an orientation preserving homeomorphism of `S`. By (7.5) and bijectivity, `tau` maps each `P` in `PP` to a different element of `PP` with the same value of `rho`.
So the elements of `PP` are `A_1,...,A_g` in `A` and `B_1,...,B_g` in `B`, numbered such that `rho` on `A_i` and `B_i` is `v_i`, `v_1 < ... < v_g`, and `tau` interchanges `A_i` and `B_i`. As `rho` is nondecreasing on `A` and nonincreasing on `B`, the cyclic order on `S` is `A_1,...,A_g,B_g,...,B_1`.
If `g >= 2`, the triple `A_1,A_2,B_2` is positively oriented and its image `B_1,B_2,A_2` is negatively oriented; this is impossible for an orientation preserving homeomorphism. If `g = 1`, then by (7.5) `alpha_+(A_1)` and `alpha_-(A_1)` are both different from `A_1`, so both are `B_1`, which contradicts `alpha_+(A_1) != alpha_-(A_1)`. So `K` is an ellipse. []

*Where the hypotheses enter.* `K = -K`: `h` has period `pi`, so that `SL(2)` gives four sign changes in Step 3(ii); for bodies that are not symmetric only the period `2 pi` is available, and the statement is false. `delta < |K|/2`: `alpha_+ -alpha_- < pi`, i.e. `gamma < pi/2`; for `lambda -> 0` the two ends become the same point of `S`, and there are other solutions (Radon curves).

---

## 8. How this bears on the sheet; what stays open

* The sheet's **Question** (`K` in `R^2` origin-symmetric, `K^D = lambda K` for some `D` in `(0,1/2)`, no closeness to the disc; must `K` be an ellipse?): Theorem 3 says **yes**. Before, for a single `D` that is not small, only bodies near ellipses were covered ([ANRSY26, Theorem 1.1], items (6)-(11) of the sheet), and limits `D -> 1/2`.
* The two other items under "Still open" concern symmetric planar solutions with `D -> 1/2` (uniform rigidity in `C^2`; solutions with non-smooth Radon limits such as the affine-regular hexagon). By Theorem 3 there are no non-elliptic symmetric solutions for any `D < 1/2`, so both are settled as well.
* The sheet mentions the analogous questions in `R^n`, `n >= 3`, as open; Theorem 1(b) settles them for origin-symmetric bodies of revolution. For `n >= 3` and one fixed `D` only small `D` (depending on `K`, [WY11]) was known.
* Theorem 2 answers Question 2 of [Zaw25] (body of buoyancy) for the class of Theorem 2, for every density.
* *Reformulation.* `K_delta = lambda K` in the plane means that each chord of `K` tangent to `lambda K` is bisected by the point of contact, i.e. the boundary of `K` is an invariant curve of the outer billiard about the table `lambda K`. So Theorem 3 says: if the outer billiard about a strictly convex table symmetric about 0 has an invariant curve that is a multiple of the boundary of the table (factor `> 1`), the table is an ellipse.
* **Open:** `n >= 3` without rotational symmetry; the body of buoyancy without such a symmetry (for it the ends of a whole family of chords enter, and Step 4 of Section 7 does not apply as it stands); restricted versions for bodies that are not symmetric.

---

## 9. Numerical checks (evidence only, plane only, 1 core)

* *Search for counterexamples* (`code_A/search_planar.py`): bodies with two axes of symmetry, `h = sum_{j<=7} c_j cos(2j phi)`, normalized by `h(0) = h(pi/2) = 1`; Gauss-Newton for "the cut-off area at the level `lambda h(phi)` is constant", from random bodies with `max|h-1|` up to 0.15. `lambda = 0.7, 0.4, 0.2, 0.05`, 15 runs each: 15, 15, 13, 9 runs converged, all of them to the disc; the
  other 8 runs did not converge. A run with `lambda = 0.8, 0.5, 0.3, 0.1` (5 runs each) gave 19 converged runs, all to the disc. Calibration: the linearization at the disc reproduces the multipliers `m_k` of the sheet to 5 digits.
* *End of Section 5 by brute force:* for 61 values of `gamma_0` and all `[a,b]` on a grid of 90 steps, no proper subinterval of `[0,pi/2]` satisfies (5.1).
* *Monotonicity:* for `D = 0.02, 0.05` (40 random bodies each) the range of `g` for `K_delta` lies inside the range of `g` for `K`.
* *Key step of Theorem 3* (`code_A/unimodal.py`): if `Q = rho^2` has one maximum and one minimum per half-turn, then so has the support function of `K_delta` (this is what Step 4 proves for strictly monotone `Q`; it holds for every `K = -K`, not only for solutions). 400 random planar `K = -K` without an axis of symmetry, `D = 0.02, 0.1, 0.25, 0.4`: 1600 tests, 1544 of them with exactly 2 sign changes of `rho'`; in all 1544 the derivative of `h_{K_delta}` had exactly 2 sign changes.
* *Search for planar counterexamples without an axis of symmetry* (`code_A/search_planar_general.py`, seed 1): `lambda = 0.8, 0.5, 0.3, 0.12`, 10 runs each, all 40 converged to the disc. The starts had only `max|h-1| <= 0.075`, so this says little beyond the known local theorem.
* *Test against Radon curves* (`code_A/radon.py`): for one non-elliptic Radon curve close to the disc the chords tangent to `lambda K` are not bisected (difference of the halves up to 0.0012, 0.020, 0.059, 0.091, 0.094 for `lambda = 0.1, 0.3, 0.5, 2^{-1/2}, 0.9`), and the difference is only 0.00001 for `lambda = 0.02`: consistent with Theorem 3 and with the limit `lambda -> 0`.
* No numerics for `n >= 3`. A first script with crude quadrature of discontinuous integrands gave meaningless values and was discarded.

---

## 10. Literature

**Read.** The sheet N123 and its sources as quoted there. [MR91], Theorem 3 (statement (a)-(d), read in an online copy of the paper). [WY11] = arXiv:0911.0642 (definition, affine covariance (1), main theorem). [Zaw25] = arXiv:2507.11850, introduction (Questions 1-3, Theorems 1-3: relation between flotation and buoyancy, no result on Questions 1, 2 for special classes). [FRSY26] = arXiv:2610.10229, Section 5 (intervals of `delta`).
**Searched.** arXiv API: abstracts with "homothety conjecture", "floating body" and "homothetic", "body of flotation", "flotation" and "bodies of revolution", "floating bodies" and "ellipsoid", "buoyancy" (math.MG); one web search on the conjecture for bodies of revolution. The works found on rotationally symmetric bodies (floating bodies that are balls, in `R^4`; polytopes) are different problems.
**Verdict.** Theorems 1, 2 and 3: NEW AS FAR AS WE CAN TELL. (For Theorem 3 a separate search was made after it was found, 16:27-16:30 PT, so a short one: see the next paragraph. A longer one should be part of the audit.) The mechanism (monotone profile, noncompact invariance, strictness) is the one of `targets/busemann-petty-8-revolution/` (under check); Lemma 1 for sections off the centre, Lemma 4 and the propagation argument of Section 5 are specific to this problem. No result of that target is used here.

**Search aimed at Theorem 3.** The equation says that `K`'s boundary is an invariant curve of the outer (dual) billiard about `lambda K`, so that literature was searched too. arXiv API: "homothety conjecture" (3 hits, all known to the sheet), "body/bodies of flotation", "floating body" and "ellipse", "outer billiard(s)" with "homothetic" (0 hits), "ellipse", "rigidity", "invariant curve(s)", "dual billiard(s)"; two web searches. Nothing on one invariant curve homothetic to the table was found. Nearest results (abstracts read, and the theorem statements shown by the searches; none of these three was read in full):
* *Integrable outer billiards and rigidity*, arXiv:2306.12494: the table is an ellipse if its whole exterior is foliated by invariant curves. (Survey: *Integrable billiards and related topics*, arXiv:2510.03790.)
* *Outer billiards of symplectically self-polar convex bodies*, arXiv:2501.12165: smooth strictly convex Radon curves are the tables with an invariant curve of 4-periodic orbits. The word "homothetic" does not occur in its text; by Theorem 3 this curve is homothetic to the table only for ellipses.
* *On the homothety conjecture for the body of buoyancy in the Euclidean plane*, DOI 10.14288/1.0452427 (2026; abstract read): for the body of buoyancy, one `delta`, planar bodies close to the disc. This is the nearest result to Theorem 2 and is not on the sheet.

**References.** [MR91] M. Meyer, S. Reisner, *A geometric property of the boundary of symmetric convex bodies and convexity of flotation surfaces*, Geom. Dedicata 37 (1991), 327-337, DOI 10.1007/BF00181409. [ANRSY26], [FRSY26], [WY11], [Zaw25]: as on the sheet.

---

## 11. Steps an auditor should attack hardest

*Theorem 3 (Section 7), first priority.*
1. Step 4: at most one critical point of each type; this uses only that `alpha_+` and `alpha_-` are increasing and `0 < alpha_+ -alpha_- < pi`. Then the exclusion of the degenerate critical point.
2. Step 3: `G` is closed, not empty (i), not everything (ii); passage to the border case (iii), which needs convergence in `C^1` of the derivatives, i.e. `h` in `C^2`.
3. Step 1: regularity from the equation alone (Lipschitz bound for the ends of the chords; `R >= c > 0`).
4. Steps 5 and 6: constancy of `gamma` on an arc, the arcs of maximal length, the orientation argument (`g >= 2`) and `g = 1`.
5. The use of [MR91, Theorem 3].

*Theorems 1 and 2.*
6. Section 5: Lemma 6 and the four cases at the end (all inequalities between `a`, `b`, `gamma_0`; the folding `[phi+gamma]`).
7. Lemma 4: endpoint limits `phi_* = 0, pi/2`; the estimate `beta^+ -beta^- >= c eps_j` and the conclusion `h'(beta_*) = 0` without assuming that the boundary is smooth.
8. Lemma 3, lower bound (strict convexity is used in (i)); Lemma 1: equality case, and `s > 0`.

Weakest steps: for Theorem 3, Step 3(iii) together with Step 4 (everything rests on the existence of the border case); for Theorems 1 and 2, Lemma 4.

---

## 12. Proposed sheet text (N123, new item after (11))

```latex
\item[(12)] \emph{The Question: one density, all origin-symmetric planar bodies} (sixth pass; claimed, audit pending). Let $K\subset\R^2$ be an
origin-symmetric convex body with $K^D=\lambda K$ for one $D\in(0,\frac12)$ and some $\lambda>0$. Then $K$ is an ellipse. No smoothness and no closeness to an
ellipse is assumed. In particular there are no non-elliptic symmetric solutions with $D\to\frac12$, smooth or not.

\emph{Proof in brief.} Let $h$ and $\rho$ be the support and the radial function. By a theorem of Meyer and Reisner \cite[Theorem~3]{MR91} the chord of $K$ with normal
$e(\phi)$ at the level $\lambda h(\phi)$ is bisected by $\lambda X(\phi)$, where $X(\phi)$ is the boundary point of $K$ with normal $e(\phi)$. This implies $h\in C^2$, $h''+h>0$ and
$\rho(\alpha_+(\phi))^2-\rho(\alpha_-(\phi))^2=4\lambda\ell(\phi)h'(\phi)$, where $2\ell$ is the length of the chord and $\alpha_\pm(\phi)$ are the directions of its ends; these are increasing
functions of $\phi$ with $0<\alpha_+-\alpha_-<\pi$. The equation is invariant under $SL(2)$. For very eccentric $T$ the function $h_{TK}$ has one maximum and one minimum per
half-turn. If $K$ is not an ellipse, then for the $T$ minimizing $\int h_{TK}^2$ the derivative $h_{TK}'$ is, up to the positive factor $h_{TK}$, orthogonal to $1,\cos2\phi,\sin2\phi$, so it has at least
four sign changes per half-turn. As $SL(2)$ is connected, for some $T$ the function $h=h_{TK}$ is still monotone on two complementary arcs but has a degenerate critical point.
If $\rho$ is strictly monotone on the two arcs, then at a critical point the ends of the chord lie in different arcs; as $\alpha_\pm$ increase, there are only two critical points, and
both are nondegenerate, a contradiction. So $h$ is constant on some arc. On such an arc $\alpha_\pm(\phi)=\phi\pm\gamma$ with a constant $\gamma\in(0,\frac\pi2)$, and both images are again arcs of constancy,
with the same value of $\rho$. So $\alpha_-\circ\alpha_+^{-1}$ interchanges the two arcs of maximal length on each level; as it preserves the orientation of the circle, this is impossible.

\item[(13)] \emph{One density, bodies with rotational symmetry in $\R^n$} (sixth pass; claimed, audit pending). Let $p,q\ge1$, $n=p+q$, and let
$K\subset\R^p\times\R^q$ be a convex body invariant under $O(p)\times O(q)$. If $K_\delta=\lambda K$ for one $\delta\in(0,\frac12\mathrm{vol}_n(K))$ and some
$\lambda>0$, then $K$ is an ellipsoid; in particular this holds for origin-symmetric convex bodies of revolution in every dimension $n\ge2$. The same is true if $K$ is
homothetic to its body of buoyancy for one density in $(0,1)$ (Question~2 of \cite{Zaw25} for this class). The proof uses only the maps $(y,z)\mapsto(y,\mu z)$: for a suitable
$\mu$ the support function is a nonincreasing function of the angle from $\R^q$ with a critical point in $(0,\frac\pi2)$, where the section must be mirror symmetric; this forces the
radial function to be constant on an interval of angles, and then everywhere.
```

Changed lines on the sheet (only after the audit): status of the Question: answered, yes, by item (12). "Still open": the versions in `R^n`, `n >= 3`, for origin-symmetric bodies without rotational symmetry, and restricted versions for bodies that are not symmetric; the last two items of the present list are settled by item (12). Bibliography: [MR91] and [Zaw25] are already on the sheet.

---

Last change: 16:30 PT. (Version of 16:08 PT, before Theorem 3 was added: md5 b66410070b2338a9e0959671ea900f3f; Sections 1-6 have not changed since.)

## 13. Corrections after the audits (21 December 2026; wording and credits only)

No step of a proof was changed. The texts below replace the corresponding sentences above.

1. *Credits for Theorem 2.* Theorems 1 and 3, and Theorem 2 for `delta != |K|/2`, are new as far as we can tell. Theorem 2 for `delta = |K|/2` is not new: then `B_delta(K)` is the centroid body of `K`, and that only ellipsoids are homothetic to their centroid body is known in the plane (Petty 1955; Balestro-Martini-Shonoda 2019, Theorem 6.2; planar case of Problem 8 of Busemann and Petty), known near the ball for `n >= 3` (Reuter, arXiv:2312.10574, Theorem 1), and proved, in an unrefereed preprint of November 2026 (DOI 10.5281/zenodo.23903157, Corollary 10.3), for all bodies with an unconditional linear image; these include the bodies of Theorem 2. For `delta != |K|/2` the nearest result to Theorem 2 is the lecture DOI 10.14288/1.0452427.
2. *What was known for Theorem 1.* For a single `delta` that is not small only bodies near ellipses and the unit balls of `l_r^n` (Werner-Ye, Theorem 1 of the arXiv version, every `delta`) were covered.
3. *What is used from [MR91, Theorem 3]* (hypotheses: `K` a 0-symmetric convex body in `R^n`, `0 < delta < |K|/2`; no smoothness): (a) every support line of `K_delta` cuts off area exactly `delta`; (b) `K_delta` is strictly convex; (d) its boundary points are the centroids of the sections. K. Ball gave an independent proof of the convexity (remark after Theorem 3 there).
4. *Where the hypothesis `K = -K` enters the proof of Theorem 3.* (i) [MR91]; (ii) in Step 1(b) the function `w` is even; (iii) `h` and `Q` have period `pi`, so that on `S` the function `Q` has one maximum and one minimum (Step 4), and `SL(2)` gives four sign changes on `S` (Step 3(ii)). For bodies that are not symmetric Step 4 fails: the two ends of a chord may lie on two different increasing arcs of `Q`.
5. *Credit for the extremal position.* J. W. Green, Pacific J. Math. 3 (1953), 393-402: the perimeter of `TK`, `T` in `SL(2)`, is least if and only if the second Fourier coefficients of the support function vanish; the count of sign changes that follows is there, too.
6. *Clarifications.* Lemma 3, after "By (ii) `|E| <= C phi`": `E` is contained in `K_{tau_-}` minus `K_{tau_+}`, `tau_-+ = (t(phi) -+ R sin phi)/cos phi`. Section 6, choice of the compact set: `f` is continuous on `K_0`, because it vanishes on the relative boundary by strict convexity.
