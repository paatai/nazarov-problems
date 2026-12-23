Curated by Paata Ivanisvili

# Planar convex bodies homothetic to their body of buoyancy, for one density

## CLAIMS

**Definitions.** `K` in `R^2` is a convex body, `0 < delta < |K|`; `theta_phi = (cos phi, sin phi)`, `theta_phi' = (-sin phi, cos phi)`. `t(phi)` is the number with `|K n {<x,theta_phi> >= t(phi)}| = delta`, and `cap(phi) = K n {<x,theta_phi> >= t(phi)}`.
*Body of buoyancy*: the convex body `B_delta(K)` with support function `(1/delta) int_{cap(phi)} <x,theta_phi> dx`. Its boundary point with normal `theta_phi` is the centroid of `cap(phi)`.

> **Theorem 1 (the target).** Let `K = -K`. If `B_delta(K) = lambda K` for **one** `delta` in `(0,|K|)` and some `lambda > 0`, then `K` is an ellipse.
>
> **Theorem 2 (no symmetry assumed).** Let the centroid of `K` be 0. If `B_delta(K) = lambda K` for **one** `delta` in `(0,|K|)` and some real `lambda != 0`, then `K` is an ellipse with centre 0.
>
> *In words:* if `K` and `B_delta(K)` are homothetic and the centre of homothety is the centroid of `K`, then `K` is an ellipse.
>
> **Corollary 3.** Let `B_delta(K) = lambda K+a` for one `delta` in `(0,|K|)`, a real `lambda != 0` and a vector `a`. Then `K` is an ellipse in each of these cases:
> (a) `delta = |K|/2`; (b) `K` is mapped to itself by an affine map that has exactly one fixed point (for instance central symmetry about a point, or a rotation by `2 pi/N`, `N >= 2`).

No smoothness and no closeness to a disc is assumed, and there is no restriction on `delta` or `lambda`. Theorem 1 is contained in Theorem 2, but it has its own shorter proof (Sections 1-4), which does not depend on Section 5.

**Not claimed.** (i) Bodies `K` that are not symmetric when the centre of homothety is not known to be the centroid: this part of Question 2 of [Zaw25] for `n = 2` stays open here (Section 6). (ii) `n >= 3`.
**Known before.** For `K = -K` and `delta = |K|/2` Theorem 1 is Problem 8 of Busemann and Petty in the plane, which has an affirmative answer ([Zaw25, Introduction] refers to Balestro, Martini and Shonoda, Theorem 6.2, for a proof). For bodies close to the disc: thesis of 2026, DOI 10.14288/1.0452427 (abstract read).

---

Problem: Question 2 of [Zaw25] for `n = 2`; belongs to sheet N123. Role: constructor A. Times (PT, 21 December 2026): started 16:35; last change: see the end.

**Status: PROVED** (complete proofs below, not audited). No external theorem is used; the proofs are self-contained.

**Idea.** Let `Q(beta) = |x(beta)|^2`, `x(beta)` the boundary point in direction `beta`. Then `h'` and `h''` at `phi` are, up to the factor `2 lambda delta`, the integrals over the arc of `cap(phi)` of `Q'` against the two affine functions "height above the chord" and "position along the chord, measured from its midpoint". By a choice in `SL(2)` we reach a position in which `h'` has only two sign changes per half-turn but also a zero `phi_0` with `h'(phi_0) = h''(phi_0) = 0`.
At `phi_0` the function `Q'` is orthogonal to these two affine functions. An affine function that vanishes at the sign changes of `Q'` inside the cap gives a contradiction, unless `Q' = 0` on the whole arc. Then the set of such `phi_0` is open and closed, and `K` is a disc.

---

## 1. Set-up and regularity

In Sections 1 and 2 `K` is any planar convex body with 0 in its interior, `0 < delta < |K|` and `B_delta(K) = lambda K`, `lambda > 0`. Angles are real numbers mod `2 pi`. `h(phi) = h_K(theta_phi) > 0`, `rho(beta) > 0` is the radial function, `x(beta) = rho(beta)theta_beta`, `Q = rho^2`. The chord `K n {<x,theta_phi> = t(phi)}` has the ends `E_-(phi), E_+(phi)`, where `<E_-,theta_phi'> < <E_+,theta_phi'>`, and the half-length `l(phi) > 0`. Let `g(phi) = int_{cap(phi)} <x,theta_phi>dx`, so

(1.1) `lambda delta h = g`.

**Lemma 1.** `t` is `C^1`, and `t(phi)theta_phi+t'(phi)theta_phi'` is the midpoint of the chord. `g` is `C^2`, and

(1.2) `g' = int_{cap(phi)} <x,theta_phi'>dx`, `g''+g = (2/3) l^3`.

Hence `h` is `C^2` and `R := h''+h = 2 l^3/(3 lambda delta) > 0`.

*Proof.* For continuous `f` on `K` and `-h(phi+pi) < s < h(phi)` let `I_f(phi,s) = int_{K n {<x,theta_phi> >= s}} f dx`, and let `[sigma_-,sigma_+]` be the interval of the `sigma` with `s theta_phi+sigma theta_phi'` in `K`; `sigma_+-` are continuous functions of `(phi,s)`. When `phi` increases, a point of the line with coordinate `sigma` enters the half-plane with speed `sigma`. So `I_f` is `C^1` with `d_s I_f = -int f dsigma`, `d_phi I_f = int sigma f dsigma`, both over `[sigma_-,sigma_+]` at the points `s theta_phi+sigma theta_phi'`.
For `f = 1` the equation `I_1(phi,t(phi)) = delta` and the implicit function theorem give `t' = (sigma_+ +sigma_-)/2`. In particular `int(sigma-t')dsigma = 0` on the chord. For a family `f_phi` that is smooth in `phi` we get `(d/dphi) int_{cap(phi)} f_phi dx = int_{cap(phi)} d_phi f_phi dx+int (sigma-t')f_phi dsigma`. With `f_phi = <x,theta_phi>`, which is constant on the chord: `g' = int_{cap}<x,theta_phi'>dx`. With `f_phi = <x,theta_phi'>`, which equals `sigma` on the chord:
`g'' = -g+int(sigma-t')sigma dsigma = -g+int (sigma-t')^2 dsigma = -g+(2/3)l^3`. `l` is continuous and positive. []

So `X(phi) = h theta_phi+h'theta_phi'` is the boundary point with normal `theta_phi`, it is `C^1`, and `X' = R theta_phi'`, `R > 0`. `K` is strictly convex. The direction `beta(phi)` of `X(phi)` is a `C^1` function with `beta' = hR/|X|^2 > 0`; let `beta -> phi(beta)` be its inverse. `x(beta) = X(phi(beta))` and `Q` are `C^1`. As `X(phi(beta))` has the direction `beta`,

(1.3) `rho'(beta)/rho(beta) = tan(beta-phi) = h'(phi)/h(phi)`, `phi = phi(beta)`.

(The first equation: `x'(beta) = rho'theta_beta+rho theta_beta'` is orthogonal to `theta_phi`.) Therefore:

(1.4) `sign Q'(beta) = sign h'(phi(beta))`; and if `Q'(beta) = 0`, then `phi(beta) = beta` and `h'(beta) = 0`. If `h'(phi) = 0`, then `beta(phi) = phi` and `Q'(phi) = 0`.

---

## 2. The two integral formulas, and the border position

`W(phi) = (alpha_-(phi),alpha_+(phi))` is the open arc of directions `beta` with `<x(beta),theta_phi> > t(phi)`; so `x(alpha_+-) = E_+-`. `alpha_+-` are continuous. For a fixed `phi` let `v,u` be the affine functions on the plane

`v(x) = <x,theta_phi>-t(phi)`, `u(x) = <x,theta_phi'>-t'(phi)`.

`v > 0` on the boundary arc over `W(phi)`, `v < 0` on the complementary open arc, `v(E_+-) = 0`, `u(E_+-) = +-l`. The midpoint `p(phi)` of the chord is the point with `u = v = 0`.

**Lemma 2.** (With `u,v` evaluated at `x(beta)`.)

(2.1) `2 lambda delta h'(phi) = int_{W(phi)} Q' v dbeta`, `2 lambda delta h''(phi) = int_{W(phi)} Q' u dbeta`.

*Proof.* By the divergence theorem for the field `|x|^2 theta_phi'` on `cap(phi)`, `2g' = int_{cap} 2<x,theta_phi'>dx = oint |x|^2<theta_phi',n>ds`. On the chord `n = -theta_phi` and the integrand is 0. On the arc, run counterclockwise, `n ds = (dx_2,-dx_1)`, so `<theta_phi',n>ds = -d<x,theta_phi>`. Hence `2g' = -int_W Q d(v(x(beta)))`, and integration by parts (`v = 0` at both ends) gives the first formula.
For the second one, `Phi(phi) = int Q'(beta) max(v,0)dbeta` over the full circle has the `phi`-derivative `int_{W} Q' (<x(beta),theta_phi'>-t'(phi))dbeta = int_W Q'u dbeta` by dominated convergence: for each `phi` the integrand is differentiable in `phi` except for `beta = alpha_+-(phi)`, and it is Lipschitz in `phi` uniformly in `beta`. []

The following is only needed for `K` with centroid 0, for the full circle `C`:

(2.2) `int_C Q' dbeta = 0`, `int_C Q'(beta) x(beta)dbeta = 0` if the centroid of `K` is 0.

(As in the proof of Lemma 2, `int_C Q'<x,theta_phi>dbeta = 2 int_K <x,theta_phi'>dx = 0`.)

**Linear maps.** For `T` in `SL(2)`: `B_delta(TK) = T B_delta(K) = lambda TK`, and the centroid of `TK` is `T` applied to the centroid of `K`. So all hypotheses are invariant under `K -> TK`, with the same `delta`, `lambda`. `h_{TK}(theta) = h_K(T^t theta)`; since `h_K`, extended to be homogeneous of degree 1, is `C^2` outside 0, `T -> h_{TK}` is continuous with values in `C^2(C)`.

Call a zero `phi` of `h'` *degenerate* if also `h''(phi) = 0`. A *simple* zero is one that is not degenerate.

**Lemma 3 (border position).** Let `K` be as in Section 1 and not an ellipse with centre 0. Then there is `T` in `SL(2)` such that `h = h_{TK}` has the following properties: `h'` has a degenerate zero, and `h'` has at most four sign changes on the full circle; if `K = -K`, at most two sign changes per half-turn.

*Proof.* Let `G` be the set of `T` in `SL(2)` such that `h_{TK}'` has exactly four zeros on the full circle, all of them simple. Every simple zero is a sign change, and a `C^1`-small perturbation of a function with exactly `N` zeros on the circle, all simple, has again exactly `N` zeros, all simple. So `G` is open.
(i) *`G` is not empty.* Let `T = diag(mu^{-1/2},mu^{1/2})`; `h_{TK}(theta_phi) = mu^{-1/2}h_K(cos phi,mu sin phi)`. Let `theta_psi` be the direction of `(cos phi,mu sin phi)`; `phi -> psi` is a diffeomorphism of the circle. With `X = (x_1,x_2)`, `h_{TK}'(phi)` is a positive smooth multiple of `w_mu(psi) = x_2(psi)cos psi-mu^{-2}x_1(psi)sin psi` (gradient of `h_K` = boundary point). As `mu -> infinity`, `w_mu -> w = x_2 cos psi` in `C^1`.
Since `x_2' = R cos psi`, `x_2(pi/2) = h(pi/2) > 0`, `x_2(-pi/2) = -h(-pi/2) < 0`, the function `x_2` has exactly two zeros on the circle, one in `(-pi/2,pi/2)` and one in `(pi/2,3pi/2)`; there `w' = R cos^2 psi > 0`. The other zeros of `w` are `+-pi/2`, with `w'(pi/2) = -h(pi/2) < 0`, `w'(-pi/2) = -h(-pi/2) < 0`. So `w` has exactly four zeros, all simple, and so has `w_mu` for large `mu`. Hence `T` is in `G`.
(ii) *`G` is not `SL(2)`.* Take the boundary point with normal `theta_0 = e_1`: `X(0) = (h,h')`, where `h = h(0) > 0`, `h' = h'(0)`, `R = R(0) > 0`. As `X(phi)-X(0) = int_0^phi R(s)(-sin s,cos s)ds`, we have `X(phi)-X(0) = (-R phi^2/2+o(phi^2), R phi+o(phi))`. Let `T(y_1,y_2) = (a y_1, b y_1+y_2/a)`, `a = (R/h)^{1/4}`, `b = -h'/(ah)`. `T` preserves the direction of `e_2`, so `e_1` is the normal of `TK` at `TX(0) = (ah,0)`. In this point
`T(X(phi)-X(0)) = (-aR phi^2/2+o(phi^2), R phi/a+o(phi))`, so the boundary of `TK` is `y_1 = ah-(a^3/(2R))y_2^2+o(y_2^2)`: the radius of curvature is `R/a^3 = ah`. So `h_{TK}(0) = ah = R_{TK}(0)` and `h_{TK}'(0) = 0`, `h_{TK}''(0) = R_{TK}(0)-h_{TK}(0) = 0`: a degenerate zero.
(iii) `SL(2)` is connected, so there is `T` in the closure of `G`, not in `G`. Let `T_j -> T`, `T_j` in `G`. `h_{TK}'` is the `C^1`-limit of the functions `h_{T_jK}'`, which have exactly four sign changes; so it has at most four (six values of alternating sign would persist). If all its zeros were simple, their number would be finite and, by the stability above, equal to four, so `T` would be in `G`. So `h_{TK}'` has a degenerate zero. (`h_{TK}'` is not identically 0, because `K` is not an ellipse with centre 0.) If `K = -K`, `h_{TK}'` has period `pi`, so it has at most two sign changes per half-turn. []

---

## 3. The key lemma for `K = -K`

Let `K = -K`. We may assume `delta <= |K|/2`: the substitution `x -> -x` shows that `delta B_delta(K) = (|K|-delta)B_{|K|-delta}(K)`. So `t(phi) >= 0`, and `W(phi)` has length `<= pi` (it is contained in `[phi-pi/2,phi+pi/2]`).

**Lemma 4.** Let `K = -K` be strictly convex, `phi` an angle, `delta <= |K|/2`, and `W = W(phi)`. Let `q` be a continuous function of period `pi` with `int_0^pi q = 0`, and let `m < M < m+pi` be such that `q >= 0` on `[m,M]` and `q <= 0` on `[M,m+pi]`. If `int_W q v dbeta = 0` and `int_W q u dbeta = 0`, then `q = 0` on `W`.

*Proof.* The *nodes* are the points of `(m+pi Z)` and `(M+pi Z)`; `q` has a constant weak sign between consecutive nodes, and the signs alternate. Three consecutive nodes span exactly `pi`; so the open interval `W` contains at most two nodes.

*No node in `W`.* `q` has a constant sign on `W` and `v > 0` on `W`. So `int_W qv = 0` gives `q = 0` on `W`.

*One node `p` in `W`.* Let `L = v(x(p))u-u(x(p))v`. Then `int_W qL = 0`. `L` vanishes on the line through the midpoint `p(phi)` of the chord and `x(p)`. The midpoint is an interior point of `K`, so this line meets the boundary in two points, on different sides of the chord; one is `x(p)`, the other is not over `W`. So `L != 0` on the arc over `W` except at `p`, and `L(E_+-) = +-l v(x(p))`: `L < 0` on `(alpha_-,p)`, `L > 0` on `(p,alpha_+)`. So `qL` has a constant weak sign on `W`, hence `qL = 0` and `q = 0` on `W`.

*Two nodes `p < p'` in `W`.* Let `eps = 1` or `-1` be such that `eps q >= 0` on `[p,p']`; then `eps q <= 0` on `[alpha_-,p]` and on `[p',alpha_+]`. Let `L` be the affine function that vanishes on the line through `x(p)`, `x(p')` and is positive on the open boundary arc over `(p,p')`; by strict convexity it is negative on the rest of the boundary. So `eps q L >= 0` on `W`. Write `L = au+bv+c`. Then `c = L(p(phi)) = (L(E_-)+L(E_+))/2 < 0`, since `alpha_-` and `alpha_+` are not in `[p,p']`. By assumption

(3.1) `0 <= eps int_W qL = eps c int_W q`.

On the other hand the interval `[alpha_+,alpha_- +pi]` (length `pi-|W| >= 0`) is contained in `[p',p+pi]`, and `p'`, `p+pi` are consecutive nodes; so `eps q <= 0` on it. As `int q = 0` over a period, `eps int_W q = -eps int_{alpha_+}^{alpha_- +pi} q >= 0`. With `c < 0` the right-hand side of (3.1) is `<= 0`. So `int_W qL = 0`, hence `qL = 0` and `q = 0` on `W`. []

---

## 4. Proof of Theorem 1

Suppose that `K` is not an ellipse. By Lemma 3 we may replace `K` by some `TK` such that `h'` has at most two sign changes per half-turn and a degenerate zero `phi_0`. `h'` is not identically 0 and has mean 0 over a period, so there are exactly two sign changes, and there are zeros `m < M < m+pi` of `h'` with `h' >= 0` on `[m,M]` and `h' <= 0` on `[M,m+pi]`. By (1.4) the map `phi -> beta(phi)` fixes `m`, `M`, `m+pi`; so it maps `[m,M]` onto itself and `[M,m+pi]` onto itself, and `Q' >= 0` on `[m,M]`, `Q' <= 0` on `[M,m+pi]`. So `q = Q'` satisfies the assumptions of Lemma 4.

Let `Z` be the set of all degenerate zeros of `h'` on the circle: closed, and not empty. Let `phi` be in `Z`. By (2.1) `int_W Q'v = int_W Q'u = 0`, `W = W(phi)`; so `Q' = 0` on `W(phi)` by Lemma 4. By (1.4) `h' = 0` on the open arc `W(phi)`, hence also `h'' = 0` there: `W(phi)` is contained in `Z`. Moreover `phi` is in `W(phi)`: as `h'(phi) = 0`, the point `X(phi) = h(phi)theta_phi` has the direction `phi`, and `<X(phi),theta_phi> = h(phi) > t(phi)`. So `Z` is open.

The circle is connected, so `Z` is the whole circle, `h' = 0`, and `K` is a disc: a contradiction. []

---

## 5. Proof of Theorem 2 and of Corollary 3

**Reduction to `lambda > 0`.** Let the centroid of `K` be 0; then 0 is an interior point of `K`. The part of `K` below the chord, `{<x,theta_phi> <= t(phi)}`, is the cap of area `|K|-delta` in the direction `theta_{phi+pi}`, and `delta c_1+(|K|-delta)c_2 = 0` for the centroids `c_1`, `c_2` of the two parts. So `B_{|K|-delta}(K) = -(delta/(|K|-delta))B_delta(K)`, and if `B_delta(K) = lambda K` with `lambda < 0`, then `B_{|K|-delta}(K)` is a positive multiple of `K`. So let `lambda > 0` and `0 < delta < |K|`. Sections 1 and 2 apply. `t(phi)` may now be negative.

`C` is the full circle, and `W^c(phi)` is the open arc complementary to the closure of `W(phi)`; `v < 0` on it.

**Lemma 5.** Let `K` be strictly convex, 0 an interior point, `phi` an angle, `W = W(phi)`. Let `q` be continuous on `C` with at most four sign changes, `int_C q = 0` and `int_C q x dbeta = 0`. If `int_W qv = int_W qu = 0`, then `q = 0` on `W` or `q = 0` on `W^c`.

*Proof.* `1,u,v` span the affine functions, so also `int_{W^c} qv = int_{W^c} qu = 0`, and `int_W q+int_{W^c} q = 0`. There are at most four nodes on `C`, such that `q` has a constant weak sign on each of the closed arcs between consecutive nodes, with alternating signs (if there is no node, `int_C q = 0` gives `q = 0`). If `W` contains at most one node, then `q = 0` on `W`: the proof of the first two cases of Lemma 4 used only `int_W qv = int_W qu = 0`. In the same way `q = 0` on `W^c` if `W^c` contains at most one node (there `v < 0`; in the case of one node `p` the function `L = v(x(p))u-u(x(p))v` again vanishes on the arc only at `p` and changes sign there).
There remains the case that `W` contains exactly two nodes `p_1,p_2` and `W^c` exactly two nodes `p_3,p_4` (in this cyclic order). Let `eps q >= 0` on `[p_1,p_2]`. Then `eps q <= 0` on `[p_2,p_3]`, which contains `alpha_+`; `eps q >= 0` on `[p_3,p_4]`; `eps q <= 0` on `[p_4,p_1]`, which contains `alpha_-`. Let `L_1` be affine, zero at `x(p_1),x(p_2)`, positive on the open boundary arc over `(p_1,p_2)` and negative on the rest of the boundary. As in Lemma 4, `eps q L_1 >= 0` on `W`, `d_1 := L_1(p(phi)) = (L_1(E_-)+L_1(E_+))/2 < 0`, and
`0 <= eps int_W qL_1 = eps d_1 int_W q`. So `eps int_W q <= 0`. The same argument on `W^c` with `L_2`, zero at `x(p_3),x(p_4)`, positive over `(p_3,p_4)`: `eps q L_2 >= 0` on `W^c`, `d_2 := L_2(p(phi)) < 0`, and `eps int_{W^c} q <= 0`. As the sum of the two integrals is 0, both are 0. So `int_W qL_1 = int_{W^c} qL_2 = 0`, and `q = 0` on `W` and on `W^c`. []

**Proof of Theorem 2.** Suppose that `K` is not an ellipse with centre 0. By Lemma 3 we may assume that `h'` has at most four sign changes on `C` and a degenerate zero. By (1.4) and since `beta -> phi(beta)` is an orientation preserving homeomorphism, `Q'` has at most four sign changes on `C`; by (2.2) `q = Q'` satisfies the assumptions of Lemma 5. Let `Z` be the closed, non-empty set of degenerate zeros of `h'`. By (2.1) and Lemma 5, for every `phi` in `Z`: `Q' = 0` on `W(phi)` or `Q' = 0` on `W^c(phi)`. In both cases `Z` contains the arc in question, by (1.4). So `Z` has components of positive length.
Let `P` be a component of `Z` of maximal length (it exists: the components are disjoint arcs). Suppose that `P` is not `C`; `P = [a,b]`. Let `P_1` and `P_2` be the sets of the `phi` in `P` with `Q' = 0` on `W(phi)` and with `Q' = 0` on `W^c(phi)`, respectively. They are closed, by the continuity of `alpha_+-` and `Q'`, and their union is `P`. `P` is connected; so one of the following holds.
* *`P_1` and `P_2` have a common point.* Then `Q' = 0` on `C` and `K` is a disc.
* *`P = P_1`.* As in Section 4, `b` is in the open arc `W(b)`, which is contained in `Z`, hence in `P`. So `b` is an interior point of `P`: a contradiction.
* *`P = P_2`.* For `phi` in `P` the closed arc `A(phi) = [alpha_+(phi),alpha_-(phi)+2pi]` is contained in `Z`. It moves continuously with `phi`, so all `A(phi)`, `phi` in `P`, are contained in one component `P'` of `Z`. On `P'` `Q' = 0`, so `rho = r` is constant on `P'`. So for `phi` in `P` the part of `K` below the chord is the circular segment `{|x| <= r, <x,theta_phi> <= t(phi)}`. Its area is `|K|-delta` and does not depend on `phi`, and it is strictly increasing in `t(phi)`; so `t(phi) = t_*` for all `phi` in `P`, and `alpha_+-(phi) = phi+-gamma`, `cos gamma = t_*/r`, `0 < gamma < pi`.
  So `P'` contains the union of the arcs `[phi+gamma,phi+2pi-gamma]`, `a <= phi <= b`, which is `C` or an arc of length `(b-a)+2pi-2gamma > b-a`. The second case contradicts the maximality of `P`; in the first case `Q' = 0` on `C`, so `Z = C`, contrary to `P != C`.

So `K` is a disc with centre 0 (after the map `T`), a contradiction. []

**Proof of Corollary 3.** After a translation the centroid of `K` is 0, and still `B_delta(K) = lambda K+a` with some `a`. We show `a = 0`; then Theorem 2 applies.
(a) For `delta = |K|/2` the relation `delta c_1+(|K|-delta)c_2 = 0` shows `B_delta(K) = -B_delta(K)`. So `K = lambda^{-1}(B_delta(K)-a)` is symmetric about `-a/lambda`. The centre of symmetry of `K` is its centroid, so `a = 0`.
(b) Let `SK = K`, `S` affine with exactly one fixed point. `S` maps the centroid of `K` to itself, so `S` is linear and has no eigenvalue 1; `|det S| = 1`, so `S B_delta(K) = B_delta(SK) = B_delta(K)`. Hence `lambda K+a = S(lambda K+a) = lambda K+Sa`, so `Sa = a` and `a = 0`. []

---

## 6. Scope, and what stays open

* *Where the hypotheses enter.* Theorem 1: `K = -K` gives the period `pi`, so that at most two nodes lie in `W` and the sign of `int_W q` is known from the complementary interval. Theorem 2: the centroid condition is used only through the second formula in (2.2), i.e. whenever `W` contains two or more nodes.
* *What is missing for the full Question 2 with `n = 2`:* let the centroid of `K` be 0 and `B_delta(K) = lambda K+a`; **one has to show `a = 0`** (necessary, since an ellipse has `a = 0`, and sufficient by Theorem 2). Without this, `int_{W^c} Q'v` and `int_{W^c} Q'u` are not 0 at `phi_0`, and the case (2,2) of Lemma 5 gives only an inequality for the direction of `a`. According to the linear programs of Section 7 the lemma itself fails without the condition `int_C q x = 0`.
* *Difference from flotation.* There `h'` is the difference of two values of `Q`, and `h''` is not an integral against an affine function; the argument needed the uniqueness of critical points and the arcs of constancy. Here the degenerate zero is excluded directly. In contrast to flotation (Radon curves for `delta -> |K|/2`) nothing degenerates at `delta = |K|/2`.
* `n >= 3`: open, except for bodies with rotational symmetry (`targets/flotation-homothety-revolution/`, Theorem 2 there; not used here).

---

## 7. Numerical checks (evidence only; 1 core; `code_A/check_lemma.py`, seed 0)

* *Identities (2.1):* 40 random bodies, with and without symmetry, random `phi` and `delta`; polygons with 1500, 3000, 6000 vertices. Largest error of `int_W Q'v = 2g'` and `int_W Q'u = (4/3)l^3-2g`: `4.2e-5`, `1.0e-5`, `2.6e-6` (second order, as expected). Against finite differences of `g` (step 0.01): `1.9e-4`.
* *Key lemmas as linear programs* (240 nodes; random body, `phi`, `delta` and random positions of the sign changes). Asked: is there a `q` with the given signs that satisfies all assumptions but not the conclusion?
  Lemma 4 (`K = -K`): in 0 of 300 cases. Control, without `int q = 0`: in 147 of 300 cases.
  Lemma 5 (general `K`, four sign changes): in 0 of 300 cases. Control, without `int_C q x = 0`: in 184 of 300 cases. So, numerically, this condition cannot be dropped.
* No numerical search for solutions was made, neither for Theorem 1 nor for the open case `a != 0` of Section 6.

---

## 8. Literature

**Read.** [Zaw25] = B. Zawalski, *On the homothety conjecture for the body of flotation and the body of buoyancy on a plane*, arXiv:2507.11850, introduction: Question 2 reads "Let `K` in `R^n` be a convex body, and let `delta` in `(0,Vol_n(K))` be such that the body of buoyancy `B_delta(K)` and `K` are homothetic. Is `K` an ellipsoid?"; the remark on `delta = Vol/2` and Problems 5 and 8 of Busemann and Petty; the remark that near the ball the answer to Question 2 in the plane is positive (personal communication there).
**Abstract only.** *On the homothety conjecture for the body of buoyancy in the Euclidean plane*, 2026, DOI 10.14288/1.0452427: bodies close to the disc, one `delta` in `(0,|K|/2)`.
**Not read.** V. Balestro, H. Martini, E. Shonoda (Theorem 6.2, quoted by [Zaw25] for `K = -K`, `delta = |K|/2`).
**Searched** (16:57-16:59 PT, short). arXiv API, abstracts: "body of buoyancy" (1 hit, [Zaw25]), "buoyancy" with "convex body", "centroid body" with "homothetic" (0), "floating body" with "centroid" and "ellipse" (0), "eighth" Busemann-Petty problem (1 hit: arXiv:2101.08384, bodies near the ball), centroids of caps of constant area (0). Two web searches: the thesis above; talks by A. Stancu on flotation (not buoyancy).
**Verdict.** Theorem 1 for `delta != |K|/2`, Theorem 2 and Corollary 3(b): NEW AS FAR AS WE CAN TELL, after a short search only.

---

## 9. Steps an auditor should attack hardest

1. Lemma 4, two nodes: the sign of `c` and the sign of `int_W q` (this is the whole point of the proof).
2. Lemma 2: the formula for `h''` (the affine function `u` is measured from the midpoint of the chord; this is where `t'` = midpoint enters).
3. Lemma 3: existence of the border position; (ii) is the osculating ellipse with centre 0, (iii) uses the `C^2`-continuity of `T -> h_{TK}`.
4. Section 4: `phi` in `W(phi)` and `W(phi)` contained in `Z`.
5. For Theorem 2: Lemma 5, case (2,2), and the case `P = P_2`.

Weakest step: in Theorem 1, Lemma 3 (everything rests on the border position; the rest is short and explicit); in Theorem 2, the case `P = P_2`.

---

## 10. Proposed sheet text (N123, only after the audit)

```latex
\item[(14)] \emph{Body of buoyancy, one density, in the plane} (claimed, audit pending; Question~2 of \cite{Zaw25} for $n=2$). Let $K\subset\R^2$ be a convex body, and let
$B_\delta(K)$ be its body of buoyancy, whose boundary consists of the centroids of the caps of area $\delta$. If $K=-K$ and $B_\delta(K)=\lambda K$ for one $\delta\in(0,\mathrm{vol}_2(K))$ and some
$\lambda>0$, then $K$ is an ellipse. More generally, symmetry can be replaced by the assumption that the centroid of $K$ is the centre of the homothety. No smoothness and no closeness to an
ellipse is assumed. For $K=-K$ and $\delta=\frac12\mathrm{vol}_2(K)$ this is the planar case of the eighth Busemann--Petty problem, which was known.

\emph{Proof in brief.} The equation gives $h\in C^2$ and $h''+h>0$. Let $Q(\beta)$ be the squared distance from $0$ to the boundary point $x(\beta)$ in direction $\beta$, and let $v$ and $u$ be the height above
the chord of the cap with normal $e(\phi)$ and the position along it, measured from its midpoint. Then $2\lambda\delta h'(\phi)=\int Q'v\,d\beta$ and $2\lambda\delta h''(\phi)=\int Q'u\,d\beta$ over the arc of the cap.
If $K$ is not an ellipse, some $TK$, $T\in SL(2)$, has the property that $h'$ has only two sign changes per half-turn and a zero $\phi_0$ with $h''(\phi_0)=0$. So $Q'$ is orthogonal to $u$ and $v$ on
the arc of the cap at $\phi_0$. Testing $Q'$ with the affine function that vanishes at the (at most two) sign changes of $Q'$ on this arc gives $Q'=0$ on the arc. Hence the set of these $\phi_0$ is open and
closed, and $TK$ is a disc.
```

---

Last change: 16:59 PT.
