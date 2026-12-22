Curated by Paata Ivanisvili

# N123: the homothety conjecture for a single density, for bodies with rotational symmetry

## CLAIMS

**Definitions.** Let `K` in `R^n` be a convex body with `K = -K`, `0 < delta < |K|`, and let `t_delta(theta)` be the number with `|K n {<x,theta> >= t_delta(theta)}| = delta` (`theta` a unit vector).
* *Body of flotation* (convex floating body), for `delta < |K|/2`: `K_delta = intersection over all theta of {x : <x,theta> <= t_delta(theta)}`. (On the sheet: `K^D`, `D = delta/|K|`.)
* *Body of buoyancy*: the convex body `B_delta(K)` with support function `h(theta) = (1/delta) int_{K n {<x,theta> >= t_delta(theta)}} <x,theta> dx`.
* `O(p)xO(q)` acts on `R^p x R^q` by `(y,z) -> (Uy,Vz)`; `p,q >= 1`. An ellipsoid is a linear image of the unit ball (centred at 0).

> **Theorem 1.** Let `p,q >= 1`, `n = p+q`, and let `K` in `R^n = R^p x R^q` be a convex body invariant under `O(p)xO(q)`. If `K_delta = lambda K` for **one** `delta` in `(0,|K|/2)` and some `lambda > 0`, then `K` is an ellipsoid.
>
> *Special cases.* (a) `n = 2`: every origin-symmetric planar convex body that has an axis of symmetry (a line in which it is mirror symmetric); hence also every origin-symmetric planar convex body `K` with `SK = K` for some linear map `S`, `S^2 = Id`, `S != Id, -Id`.
> (b) `q = 1`: every origin-symmetric convex body of revolution in `R^n`, `n >= 2`.
>
> **Theorem 2.** Let `K` be as in Theorem 1. If `B_delta(K) = lambda K` for **one** `delta` in `(0,|K|)` and some `lambda > 0`, then `K` is an ellipsoid.

No smoothness, no closeness to the ball or to an ellipse, no restriction on `delta` or `lambda` is assumed. (For origin-symmetric `K` a homothety between `K` and `K_delta` or `B_delta(K)` is automatically centred at 0.)

**Not claimed:** origin-symmetric bodies without these symmetries; bodies that are not origin-symmetric (for them the planar conjecture is false, [ANRSY26, Theorem 1.2]).

---

Problem id: N123 (half sheet). Role: constructor A, seventeenth pass, convex geometry. Times (PT, 21 December 2026): started 15:44, target fixed 15:52; last change: see the end.

**Status: PROVED** (complete proofs below, not audited). One external theorem is used: Meyer-Reisner [MR91, Theorem 3] (for origin-symmetric `K` every support hyperplane of `K_delta` cuts off volume exactly `delta`, `K_delta` is strictly convex, and its boundary points are the centroids of the corresponding sections of `K`).

**Idea.** The problem is invariant under linear maps. If the radial function of `K` is monotone in the angle from `R^q`, then in every section `K n {<x,theta> = t}` the half on one side of the foot point contains the mirror image of the other half; so the centroid lies on that side, and this gives the sign of the derivative of the support function of `K_delta`: monotone in, monotone out.
A map `(y,z) -> (y,mu z)` makes the support function of `K` monotone with a critical point inside `(0,pi/2)`. There the section is mirror symmetric, so the radial function is constant on an interval; Section 5 shows by an elementary argument on the circle that this interval is everything.

| Claim | Tag |
|---|---|
| Theorem 1 | [proved], given [MR91, Theorem 3] |
| Theorem 2 | [proved], self-contained |
| the homothety conjecture for all origin-symmetric bodies | [open] |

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

## 7. How this bears on the sheet; what stays open

* The sheet's **Question** (planar, origin-symmetric, one `D` in `(0,1/2)`, no closeness to the disc): Theorem 1(a) answers it positively for bodies with one additional (affine) mirror symmetry. Before, for a single `D` that is not small, only bodies near ellipses were covered ([ANRSY26, Theorem 1.1] and items (6)-(11) of the sheet), and results for `D -> 1/2`.
* The sheet mentions the analogous questions in `R^n`, `n >= 3`, as open; Theorem 1(b) settles them for origin-symmetric bodies of revolution. For `n >= 3` and one fixed `D` only small `D` (depending on `K`, [WY11]) was known.
* In the class of Theorem 1(a) there are no non-elliptic solutions at all, for any `D < 1/2`. In particular Radon curves with two axes of symmetry, such as the affine-regular hexagon, are not limits of non-elliptic solutions with these symmetries as `D -> 1/2` (last item under "Still open" on the sheet, for this class).
* Theorem 2 answers Question 2 of [Zaw25] (body of buoyancy) for the same class, for every density.
* **Open:** origin-symmetric bodies without such a symmetry. The proof uses that the profile depends on one angle in `[0,pi/2]` and that the maps `T_mu` act on it.

---

## 8. Numerical checks (evidence only, plane only, 1 core)

* *Search for counterexamples* (`code_A/search_planar.py`): bodies with two axes of symmetry, `h = sum_{j<=7} c_j cos(2j phi)`, normalized by `h(0) = h(pi/2) = 1`; Gauss-Newton for "the cut-off area at the level `lambda h(phi)` is constant", from random bodies with `max|h-1|` up to 0.15. `lambda = 0.7, 0.4, 0.2, 0.05`, 15 runs each: 15, 15, 13, 9 runs converged, all of them to the disc; the
  other 8 runs did not converge. A run with `lambda = 0.8, 0.5, 0.3, 0.1` (5 runs each) gave 19 converged runs, all to the disc. Calibration: the linearization at the disc reproduces the multipliers `m_k` of the sheet to 5 digits.
* *End of Section 5 by brute force:* for 61 values of `gamma_0` and all `[a,b]` on a grid of 90 steps, no proper subinterval of `[0,pi/2]` satisfies (5.1).
* *Monotonicity:* for `D = 0.02, 0.05` (40 random bodies each) the range of `g` for `K_delta` lies inside the range of `g` for `K`.
* No numerics for `n >= 3`. A first script with crude quadrature of discontinuous integrands gave meaningless values and was discarded.

---

## 9. Literature

**Read.** The sheet N123 and its sources as quoted there. [MR91], Theorem 3 (statement (a)-(d), read in an online copy of the paper). [WY11] = arXiv:0911.0642 (definition, affine covariance (1), main theorem). [Zaw25] = arXiv:2507.11850, introduction (Questions 1-3, Theorems 1-3: relation between flotation and buoyancy, no result on Questions 1, 2 for special classes). [FRSY26] = arXiv:2610.10229, Section 5 (intervals of `delta`).
**Searched.** arXiv API: abstracts with "homothety conjecture", "floating body" and "homothetic", "body of flotation", "flotation" and "bodies of revolution", "floating bodies" and "ellipsoid", "buoyancy" (math.MG); one web search on the conjecture for bodies of revolution. The works found on rotationally symmetric bodies (floating bodies that are balls, in `R^4`; polytopes) are different problems.
**Verdict.** Theorems 1 and 2: NEW AS FAR AS WE CAN TELL. The mechanism (monotone profile, noncompact invariance, strictness) is the one of `targets/busemann-petty-8-revolution/` (under check); Lemma 1 for sections off the centre, Lemma 4 and the propagation argument of Section 5 are specific to this problem. No result of that target is used here.

**References.** [MR91] M. Meyer, S. Reisner, *A geometric property of the boundary of symmetric convex bodies and convexity of flotation surfaces*, Geom. Dedicata 37 (1991), 327-337, DOI 10.1007/BF00181409. [ANRSY26], [FRSY26], [WY11], [Zaw25]: as on the sheet.

---

## 10. Steps an auditor should attack hardest

1. Section 5: Lemma 6 and the four cases at the end (all inequalities between `a`, `b`, `gamma_0`; the folding `[phi+gamma]`).
2. Lemma 4: endpoint limits `phi_* = 0, pi/2`; the estimate `beta^+ -beta^- >= c eps_j` and the conclusion `h'(beta_*) = 0` without assuming that the boundary is smooth.
3. Lemma 3, lower bound (strict convexity is used in (i)).
4. Lemma 1: equality case, and `4s sigma sin phi cos phi > 0` (this is where `s > 0` enters).
5. The use of [MR91, Theorem 3]: (1.3).

Weakest step: Lemma 4 (soft limit argument at the two ends).

---

## 11. Proposed sheet text (N123, new item after (11))

```latex
\item[(12)] \emph{One density, bodies with rotational symmetry} (sixth pass; claimed, audit pending). Let $p,q\ge1$, $n=p+q$, and let
$K\subset\R^p\times\R^q$ be a convex body invariant under $O(p)\times O(q)$. If $K_\delta=\lambda K$ for one $\delta\in(0,\frac12\mathrm{vol}_n(K))$ and some
$\lambda>0$, then $K$ is an ellipsoid; no smoothness and no closeness to an ellipsoid is assumed. In particular this answers the Question positively for every
origin-symmetric planar convex body with an axis of symmetry (or with $SK=K$ for a linear involution $S\ne\pm\mathrm{Id}$), and it proves the homothety
conjecture for origin-symmetric convex bodies of revolution in every dimension $n\ge2$. The same holds if $K$ is homothetic to its body of buoyancy for one
density in $(0,1)$ (Question~2 of \cite{Zaw25} for this class).

\emph{Proof in brief.} Let $\phi$ be the angle between a normal and $\R^q$, $h(\phi)$ the support function and $\rho$ the radial function of $K$. By a theorem of
Meyer and Reisner \cite[Theorem~3]{MR91}, $\lambda h'(\phi)$ is the coordinate, in the direction of increasing $\phi$, of the centroid of the section
$S_\phi=K\cap\{\langle x,\theta_\phi\rangle=\lambda h(\phi)\}$. If $\rho$ is nonincreasing in the angle from $\R^q$, the reflection in the foot point maps the part of $S_\phi$
with positive coordinate into $S_\phi$; so $h'\le0$, with equality only if $S_\phi$ is symmetric. The equation is invariant under $(y,z)\mapsto(y,\mu z)$, and
for a suitable $\mu$ the function $h$ is nonincreasing and has a critical point $\phi\in(0,\frac\pi2)$. There the chord of the meridian section is symmetric, so $\rho$ is
constant between the directions $\phi-\gamma$ and $\phi+\gamma$ of its ends (folded into $[0,\frac\pi2]$), and all these directions are again critical. An elementary argument with
these intervals, which uses $\gamma<\frac\pi2$, shows that $\rho$ is constant.
```

Changed lines on the sheet: "Still open: the Question above for origin-symmetric planar bodies without an (affine) axis of symmetry; [...]"; in the last item under "Still open" add "without an axis of symmetry". Bibliography: [MR91] and [Zaw25] are already on the sheet.

---

Last change: 16:08 PT.
