Curated by Paata Ivanisvili

# Blind reconstruction (level 2): bodies of buoyancy in the plane, any centre of homothety

Monday 21 December 2026, Pacific time. First version 18:10, final version 18:13. Input: only the statement file `blind_statements_D.md`.

## 0. Verdicts

| Statement | Verdict |
|---|---|
| Proposition I | VALID with complete own proof (Section 4) |
| Proposition II, with the equality statement | VALID with complete own proof (Section 3) |
| Claim V: arbitrary convex bodies, all `delta` between 0 and the area of `K`, both signs of `lambda` | VALID with complete own proof (Sections 1 and 5) |

The only imported theorem is Minkowski's inequality `V(K,L)^2 >= |K||L|` for planar convex bodies (R. Schneider, Convex Bodies: The Brunn-Minkowski Theory, Section 7.2). The Blaschke-Santalo inequality is not used. No smallness of `delta` is used.

**Idea.** Follow one end point of the cutting chord around the boundary of `K`. It sweeps the area `|K|` once. This gives one exact identity (Lemma 2). For chords at a fixed relative level it gives Proposition II by the Cauchy-Schwarz inequality.
For chords that cut off a fixed area it gives, with Minkowski's inequality, the differential inequality `a'^2 >= 1 - (3 omega a/2)^{2/3}` for `a(delta) = A[Mom(.,delta)]`, and this gives Proposition I. With the origin in the Santalo point of `K` both averages of `Mom` are equal to `lambda delta`, and the two propositions meet.

**Conventions.** `e = e(phi) = (cos phi, sin phi)`, `e' = (-sin phi, cos phi)`. `det(e,e') = 1`. All integrals over `phi` are over `[0, 2 pi]`. A prime is the derivative in `phi`, except for `a'` and `M_*'`, which are derivatives in `delta`.

## 1. Regularity: arbitrary convex bodies

Let `K` be any convex body in the plane and let `0 < delta < |K|`. Let `U = {(phi,t) : -h_K(-e) < t < h_K(e)}`. For `(phi,t)` in `U` the line `{<y,e> = t}` meets the interior of `K`, so
`K cap {<y,e> = t} = {t e + w e' : w_- <= w <= w_+}` with `w_- < w_+`. The functions `w_±(phi,t)` are continuous on `U` (closedness of `K` gives the upper bound for the limits of the chord, a small ball inside `K` around a point of the chord and convexity give the lower bound). Put `l = w_+ - w_- > 0`.

**Lemma 0.** For a continuous function `F` let `I_F(phi,t) = int_{K cap {<y,e> >= t}} F dy`. Then `I_F` is of class `C^1` on `U` and
`d_t I_F = - int_{w_-}^{w_+} F(te+we') dw`, `d_phi I_F = int_{w_-}^{w_+} F(te+we') w dw`.

*Proof.* The first formula is Fubini's theorem and the continuity of the integrand. For the second formula fix `(phi,t)` and use the coordinates `y = tau e + w e'` with this fixed `e`. The half-plane for the angle `phi + eps` is `{tau cos eps + w sin eps >= t}`. Its boundary is `tau = (t - w sin eps)/cos eps = t - eps w + O(eps^2)`, uniformly for bounded `w`.
Let `eta > 0` be small. If `w` is in `[w_- + eta, w_+ - eta]`, then for small `eps` all points with `|tau - t| <= C eps` are in `K`, and these `w` contribute `eps int F(te+we') w dw + o(eps)` to `I_F(phi+eps,t) - I_F(phi,t)`. If `w` is outside `[w_- - eta, w_+ + eta]`, then for small `eps` no such point is in `K`. The remaining `w` form a set of measure at most `4 eta` and contribute at most `C eta |eps|`.
Let `eps -> 0` and then `eta -> 0`. Both partial derivatives are continuous on `U`, so `I_F` is `C^1`. QED

**Lemma 1.** Let `t(phi)` be the level of the cap `C_delta(e)`, let `w_±`, `l` be taken at `t = t(phi)`, and let `H(phi) = int_{C_delta(e)} <y,e> dy = delta h_B(phi)`. Then `t` is `C^1`, `H` is `C^2`, and

(1.1) `t' = (w_+ + w_-)/2`,  (1.2) `H + H'' = l^3/12 > 0`.

*Proof.* `I_1(phi,t(phi)) = delta` and `d_t I_1 = -l < 0`. By the implicit function theorem `t` is `C^1` and `t' = (w_+^2 - w_-^2)/(2l) = (w_+ + w_-)/2`. Let `G(phi) = int_{C_delta(e)} y dy = delta g_delta(e)`. By Lemma 0 (for the two coordinates of `y`) and the chain rule
`G' = int_{w_-}^{w_+} (te + we')(w - t') dw = e' int_{w_-}^{w_+} w (w - t') dw = (l^3/12) e'`, because `t'` is the midpoint of `[w_-,w_+]`. So `H = <G,e>`, `H' = <G',e> + <G,e'> = <G,e'>`, `H'' = <G',e'> - <G,e> = l^3/12 - H`. The function `l(phi) = l(phi,t(phi))` is continuous. QED

**Corollary (regularity).** If `B_delta(K) = lambda K + a` with `lambda != 0`, then `h_K` is of class `C^2` and `h_K + h_K'' > 0` everywhere.

*Proof.* By Lemma 1, `h_B` is `C^2` and `h_B + h_B'' = l^3/(12 delta) > 0`. If `lambda > 0`, then `h_K(e) = (h_B(e) - <a,e>)/lambda`. If `lambda < 0`, then `h_B(-e) = |lambda| h_K(e) - <a,e>`, so `h_K(e) = (h_B(-e) + <a,e>)/|lambda|`. The functions `<a,e>` satisfy `f + f'' = 0`. QED

## 2. Frame and the sweeping identity

From now on `h = h_K` is `C^2`, `R = h + h'' > 0`, and `0` is an interior point of `K`, so `h > 0`. Put

`p = h e + h' e'` (the point of `bd K` with the normal `e`; `p' = R e'`), `q = e'/h`, `x = e/h`, `1/k = h^3 R`,
`dmu = h R dphi`, `dmu° = h^{-2} dphi`, `D = h^2 d/dphi`.

So `dmu = (1/k) dmu°`, and for periodic `C^1` functions `int (D f) dmu° = 0` and `int f (D g) dmu° = - int g (D f) dmu°`. The total masses are `P = int dmu = 2|K|` and `P° = int dmu° = 2|K°|`. So `A` and `A°` are the means for `dmu/P` and `dmu°/P°`, `kappa = P°/P`. Put `omega = sqrt(kappa)`. Direct computation gives

(2.1) `det(p,q) = 1`, `<p,x> = 1`, `<q,x> = 0`, `D p = q/k`, `D q = -p`.

(Check: `D p = h^2 R e' = h^3 R q`; `D q = h^2(-e/h - h' e'/h^2) = -h e - h' e'`.) If `y = xi p + v q`, then `<y,x> = xi` and `dy = dxi dv`. Also

(2.2) `Mom(phi,delta) = int_{C_delta(e)} <y,x> dy`.

**Lemma 2 (sweeping identity).** Let `s(phi)`, `v(phi)` be periodic `C^1` functions such that `y(phi) = s p + v q` is on `bd K` for all `phi`, and let the loop `y` be homotopic in `bd K` to the loop `p`. Then

(2.3) `P = int [ s^2/k - (D s)^2 + (v - D s)^2 ] dmu°`.

*Proof.* `bd K` is a `C^1` curve and the loop `y` has degree 1. So `int det(y, y') dphi = 2|K| = P`, that is, `int det(y, D y) dmu° = P`. By (2.1), `D y = (D s - v) p + (s/k + D v) q`. So `det(y, D y) = s(s/k + D v) - v(D s - v) = s^2/k + s D v - v D s + v^2`. Integration by parts gives `P = int (s^2/k - 2 v D s + v^2) dmu°`. QED

**Smoothness and degree of the chord ends.** Let a line `{xi = s}` in the frame at `phi` meet the interior of `K`, and let `v_+` be the larger end of the chord. The equation `p(psi) = s p(phi) + v q(phi)` for `(psi, v)` is `C^1` in all variables (`p` and `q` are `C^1`). Its Jacobian in `(psi,v)` is `-det(p'(psi), q(phi)) != 0`, because the line is not tangent to `K`.
So `v_+` is a `C^1` function of `(phi,s)`. Let `s(phi)` be a periodic `C^1` function such that the line `{xi = s(phi)}` meets the interior of `K` for every `phi`. Then `s < 1`, and the levels `s_tau = (1-tau) s + tau`, `0 <= tau < 1`, have the same property, because they are between `s` and `1`. For `tau -> 1` the chord on `{xi = s_tau}` shrinks to the point `p(phi)`, uniformly in `phi`, because `K` is strictly convex.
So the loop of the chord ends `s p + v_+ q` is homotopic in `bd K` to the loop `p`, and Lemma 2 applies to `(s, v_+(.,s))`. The same is true for the smaller end `v_-`.

## 3. Proposition II

**Lemma 3.** For `0 <= r < 1` let `{r p + v q : v_-(phi,r) <= v <= v_+(phi,r)}` be the chord of `K` on the line `{<y,x> = r}`. Then `v_- < 0 < v_+` and

(3.1) `int v_+^2 dmu° = int v_-^2 dmu° = (1 - r^2) P`.

*Proof.* `r p` is an interior point of `K`, because `0` is an interior point and `0 <= r < 1`. So `v_- < 0 < v_+`. Use Lemma 2 with the constant function `s = r`: `P = r^2 int (1/k) dmu° + int v_±^2 dmu° = r^2 P + int v_±^2 dmu°`. QED

**The disc `E`.** Its radius `rho` satisfies `rho^2 = kappa^{-1/2} = 1/omega`. The chord on `{<y,x> = r}` has `v_± = ± sqrt(1-r^2)/omega`. For the cap with the level `rho cos(theta)`, `0 < theta <= pi/2`:

(3.2) `delta = (theta - sin theta cos theta)/omega`, `M_* = (2/(3 omega)) sin^3 theta`, `M_*' = cos theta`.

So `M_*` increases on `[0,|E|/2]` from `0` to `2/(3 omega)`. For `0 <= s < 1` put `N_E(s) = int_s^1 (r-s) (2/omega) sqrt(1-r^2) dr`. This is `int_E (<y,x> - s)_+ dy`. So `M_*(delta) = N_E(s) + s delta` if `delta <= |E|/2` and `s = cos theta` belongs to `delta`.

**Proof of Proposition II.** Let `0 <= s < 1`. For every `phi`

(3.3) `Mom(phi,delta) = int_{C_delta(e)} (<y,x> - s) dy + s delta <= int_K (<y,x> - s)_+ dy + s delta = int_s^1 (r - s) L(phi,r) dr + s delta`, `L = v_+ - v_- = v_+ + |v_-|`.

By the Cauchy-Schwarz inequality and (3.1)

(3.4) `A°[L(.,r)] <= 2 ((1-r^2) P/P°)^{1/2} = (2/omega) sqrt(1-r^2)`.

So `A°[Mom(.,delta)] <= N_E(s) + s delta` for every `s` in `[0,1)`. If `delta <= |E|/2`, take the `s` that belongs to `delta` in `E`; the right side is `M_*(delta)`. If `delta > |E|/2`, take `s = 0`; the right side is `N_E(0) = M_*(|E|/2)`. This is the inequality of Proposition II with `d = min(delta,|E|/2)`.

*Equality.* Let equality hold, and let `s` be the level used above. Then `int_s^1 (r-s) ((2/omega) sqrt(1-r^2) - A°[L(.,r)]) dr = 0`. The integrand is continuous and non-negative, so there is equality in (3.4) for all `r` in `(s,1)`, that is, equality in the Cauchy-Schwarz inequality for `v_+` and for `v_-`. So for each such `r` the functions `v_+(.,r)` and `v_-(.,r)` are constant, and by (3.1) `v_± = ± sqrt(1-r^2)/omega`. So for every `phi` the points `cos(psi) p(phi) + sin(psi) q(phi)/omega` with `|psi| < arccos s` are on `bd K` (for `psi = 0` this is `p(phi)`).
So each point `p(phi)` has a neighbourhood in `bd K` that is an arc of an ellipse with centre 0. Two ellipses with a common open arc coincide, and `bd K` is connected. So `bd K` is one ellipse with centre 0. QED

## 4. Proposition I

Fix `K` as in Section 2. For `0 < delta < |K|` let `t`, `l`, `w_±` be as in Lemma 1 and put `sigma = t/h`, `L = h l`. The chord is `{sigma p + v q : v_1 <= v <= v_2}` with `v_2 - v_1 = h l = L`, because `q = e'/h`. Its midpoint is `t e + t' e' = sigma p + vbar q`, so `t' = sigma h' + vbar/h`, that is

(4.1) `vbar = (v_1+v_2)/2 = h t' - t h' = D sigma`.

**Step 1 (the function `a`).** Let `a(delta) = A[Mom(.,delta)]`. Since `H = int_t^h tau l(phi,tau) dtau` and `d delta = -l dt`, we have `d H/d delta = t`. So `d Mom/d delta = sigma` and `a'(delta) = A[sigma(.,delta)]`. The function `sigma` is strictly decreasing in `delta`, from `1` at `delta = 0` to `-h(-e)/h(e)` at `delta = |K|`. So `a` is `C^1` and strictly concave on `[0,|K|]`, `a(0) = 0`, `a'(0) = 1`. Also `a(|K|) = (1/P) int R <int_K y dy, e> dphi = 0`, because `int R e dphi = 0`. So `a > 0` on `(0,|K|)`.

**Step 2.** By (1.2) and two integrations by parts
`P a = int H R dphi = int H (h + h'') dphi = int h (H + H'') dphi = int h l^3/12 dphi = (1/12) int L^3 dmu°`. So

(4.2) `a = (kappa/12) A°[L^3]`.

**Step 3.** Use Lemma 2 with `s = sigma`, `v = v_2`. By (4.1) `v - D s = L/2`. So

(4.3) `int (sigma^2/k - (D sigma)^2) dmu° = P - (P°/4) A°[L^2]`.

The left side is `int (t^2 - t'^2) dphi`. Indeed `t = h sigma`, and `int (t^2 - t'^2) dphi = int (h^2 sigma^2 - h'^2 sigma^2 - h h' (sigma^2)' - h^2 sigma'^2) dphi = int (h(h+h'') sigma^2 - h^2 sigma'^2) dphi`, which is the left side of (4.3).

**Step 4 (Minkowski's inequality).** For every periodic `C^1` function `f`

(4.4) `int (f^2 - f'^2) dphi * int h R dphi <= (int f R dphi)^2`.

*Proof.* Write `(f,g) = int (fg - f'g') dphi`. Let first `f` be `C^2`. For small `eps > 0` the function `h + eps f` is the support function of a convex body `K_eps`, because `R + eps(f+f'') > 0`. We have `2|K_eps| = (h+eps f, h+eps f)` and `2V(K,K_eps) = (h, h + eps f)`. Minkowski's inequality `V(K,K_eps)^2 >= |K||K_eps|` gives `((h,h) + eps (h,f))^2 >= (h,h)((h,h) + 2 eps (h,f) + eps^2 (f,f))`, that is, `(h,f)^2 >= (h,h)(f,f)`. This is (4.4), because `(h,f) = int f R dphi`.
A `C^1` function `f` is a limit in `C^1` of trigonometric polynomials (Fejer means), and both sides of (4.4) are continuous in the `C^1` norm. QED

Take `f = t`. Since `int t R dphi = int sigma dmu = P a'`, (4.3) and (4.4) give `P - (P°/4) A°[L^2] <= P a'^2`. By Jensen's inequality and (4.2), `A°[L^2] <= A°[L^3]^{2/3} = (12 a/kappa)^{2/3}`. So for every `delta` in `(0,|K|)`

(4.5) `a'^2 >= 1 - (kappa/4)(12 a/kappa)^{2/3} = 1 - (3 omega a/2)^{2/3}`.

**Step 5 (comparison).** Let `m_0 = 2/(3 omega)` and `Theta(y) = (1 - (y/m_0)^{2/3})^{1/2}` for `0 <= y <= m_0`. By (3.2) `M_*' = Theta(M_*)` on `[0,|E|/2]`. So the inverse function of `M_*` on `[0,|E|/2]` is `T(y) = int_0^y deta/Theta(eta)`, `0 <= y <= m_0`, and `T(m_0) = |E|/2`.
Let `delta_m` be the maximum point of `a`.

* Let `delta <= delta_m`. If `a(delta) >= m_0`, then `a(delta) >= M_*(d)` for all `d` in `[0,|E|/2]`. If `a(delta) < m_0`, then `a < m_0` on `[0,delta]`, because `a` increases there. By (4.5) `a' >= Theta(a)`, so `T(a(delta)) = int_0^delta a'/Theta(a) >= delta`. So `delta < |E|/2` and `a(delta) >= M_*(delta)`. In both cases `a(delta) >= M_*(min(delta,|E|/2))`.
* Let `delta >= delta_m`. Then `-a' >= Theta(a)` where `a < m_0`, and `a(|K|) = 0`. The same argument from the end point `|K|` gives `a(delta) >= M_*(min(|K|-delta,|E|/2))`.

Since `M_*` increases on `[0,|E|/2]`, in all cases `a(delta) >= M_*(d)` with `d = min(delta,|K|-delta,|E|/2)`. This is Proposition I. QED

## 5. Proof of Claim V

Let `K` be an arbitrary convex body and `B_delta(K) = lambda K + a_0`, `lambda != 0`. By the Corollary in Section 1, `h_K` is `C^2` and `h_K + h_K'' > 0`. Put `delta° = |K| - delta`, and let `g` be the centroid of `K`.

**5.1 Complementary caps.** `C_{delta°}(e)` and `C_delta(-e)` cover `K` and overlap in a chord. So `int_{C_{delta°}(e)} <y,e> dy = |K| <g,e> - int_{C_delta(-e)} <y,e> dy`, that is

(5.1) `delta° h_{B_{delta°}}(e) = |K| <g,e> + delta h_{B_delta}(-e)`.

**5.2 Reduction to `lambda > 0`.** Let `lambda < 0`. Then `h_{B_delta}(-e) = |lambda| h_K(e) - <a_0,e>`. By (5.1) `B_{delta°}(K) = (delta |lambda|/delta°) K + a_1`. The factor is positive. So it is enough to prove the claim for `lambda > 0` and all `delta` in `(0,|K|)`.

**5.3 The origin.** A translation `K -> K - z` changes only the vector `a_0`. The function `F(z) = (1/2) int (h_K(e) - <z,e>)^{-2} dphi` on the interior of `K` is strictly convex. It tends to infinity at the boundary: if `z_0` is a boundary point with the normal `e(phi_0)`, then `h_K(e) - <z_0,e>` is a non-negative `C^2` function with a zero at `phi_0`, so it is `O((phi-phi_0)^2)`, and Fatou's lemma applies.
So `F` has a minimum in the interior (at the Santalo point). We put the origin there. Then `grad F = 0` gives `int e h^{-3} dphi = 0`, that is

(5.2) `A°[x] = 0`. Always `A[x] = (1/P) int R e dphi = 0`.

**5.4 The averages at `delta`.** With `m = lambda delta > 0` we have `Mom(.,delta) = delta h_B/h = m + delta <a_0,x>`. By (5.2)

(5.3) `A[Mom(.,delta)] = A°[Mom(.,delta)] = m`.

**5.5 Case `delta <= |K|/2`.** Now `delta <= |K| - delta`. So the number `d = min(delta,|E|/2)` is the same in both propositions. By Proposition I `m >= M_*(d)`, by Proposition II `m <= M_*(d)`. So equality holds in Proposition II, and `K` is an ellipse.

**5.6 Case `delta > |K|/2`.** Let `d = min(delta°,|E|/2)`. Since `delta° < delta`, Proposition I at `delta` gives

(5.4) `m = A[Mom(.,delta)] >= M_*(d)`.

By (5.1) `Mom(phi,delta°) = m h(-e)/h(e) + <|K| g - delta a_0, x>`. By (5.2) `A°[Mom(.,delta°)] = m A°[h(-e)/h(e)]`. By Hölder's inequality with the exponents `3/2` and `3`

`int h(e)^{-2} dphi = int (h(-e) h(e)^{-3})^{2/3} (h(-e)^{-2})^{1/3} dphi <= (int h(-e) h(e)^{-3} dphi)^{2/3} (int h(-e)^{-2} dphi)^{1/3}`,

and the last integral is `int h(e)^{-2} dphi`. So `A°[h(-e)/h(e)] >= 1`. By Proposition II at `delta°`

(5.5) `m <= A°[Mom(.,delta°)] <= M_*(d)`.

By (5.4) and (5.5) equality holds in Proposition II at `delta°`. So `K` is an ellipse. This completes the proof of Claim V. QED

## 6. Remarks

1. The proof does not use the position of the centre of the homothety. It works with the origin in the Santalo point.
2. For an ellipse both signs of `lambda` occur, because an ellipse is centrally symmetric.
3. The Santalo point is used only to have `A°[x] = 0`. The Blaschke-Santalo inequality is not needed, because the same `d` stands on both sides, for every value of `|E|`.

4. *Numerical test (not a part of the proof).* `code_blind_D/check_identities.py` takes 8 random non-symmetric `C^2_+` bodies with an off-centre origin and 7 values of `delta/|K|` from 0.03 to 0.97. The identities (3.1), (4.2), (4.3) hold with errors below `4e-6`. The inequality (4.5) and Propositions I and II hold in all cases with positive margins (smallest margins `2.6e-3`, `8.1e-5`, `1.5e-4`).

## 7. Files opened

* `/tmp/work/RULES_BLIND.md`
* `targets/buoyancy-homothety-planar/blind_statements_D.md`

Own files written: this report and `code_blind_D/check_identities.py`. No other file of the repository was opened or listed. No text of the forbidden sources was seen. No literature was opened; the reference for Minkowski's inequality is from memory.
