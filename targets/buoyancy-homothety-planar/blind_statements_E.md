Curated by Paata Ivanisvili

# Statements for a blind reconstruction (level 2): bodies of buoyancy in the plane that are affine images of the body

**Notation.** `K` is a convex body in `R^2`, `|K|` its area. For `0 < s < |K|` and `e = e(theta) = (cos theta, sin theta)` let `C_s(theta) = K cap {<y,e> >= t(s,theta)}` be the cap of area `s`, `l(s,theta)` the length of the chord that bounds it, and `B_s(K)` the convex body
whose boundary point with the outer normal `e` is the centroid of `C_s(theta)` (body of buoyancy). For a body with support function `h` of class `C^2` and `R = h + h'' > 0` let `Omega = int_0^{2 pi} R^{2/3} dtheta` (affine perimeter).

**Theorem D.** Let `K` be a convex body in `R^2`, `0 < delta < |K|`, and `B_delta(K) = T K + a` for some invertible linear map `T` and some vector `a`. Then `K` is an ellipse. (No symmetry, no smoothness.)

**Theorem E.** Let `K` be a convex body in `R^2` with `h_K` of class `C^2` and `h_K + h_K'' > 0`, and let `0 < delta < |K|`. Then `Omega(B_delta(K))^3 / |B_delta(K)| >= Omega(K)^3 / |K|`, with equality only if `K` is an ellipse.

**Lemmas (to be proved, or replaced by your own).** Let `Phi(s,theta) = int_{C_s(theta)} <y,e(theta)> dy` and `a(s) = s^2 |B_s(K)|`; for Lemmas 2 and 3 let `K` be as in Theorem E.
1. `Phi_s = t`, `Phi_ss = -1/l`, `Phi + Phi_{theta theta} = l^3/12`.
2. `(1/2) int_0^{2 pi} (t^2 - t_theta^2) dtheta + (1/8) int_0^{2 pi} l^2 dtheta = |K|` for every `s` in `(0,|K|)`.
3. `a'' = 2|K| - (1/3) int_0^{2 pi} l^2 dtheta`. The function `G(s) = (a'(s)^2/2 - 2|K| a(s)) a(s)^{-4/3}` is non-increasing on `(0,|K|/2]`, and `G(0+) = -(1/4) 12^{2/3} Omega(K) |K|^{-1/3}`.
