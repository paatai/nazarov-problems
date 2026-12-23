Curated by Paata Ivanisvili

# Remark of auditor A: a second proof of Theorem 2, and a stronger form (unconditional bodies)

Found during the audit (21 December 2026, 16:50-17:05 PT). **Status: complete proof below, checked only by its author; NOT AUDITED.** The audit of Theorem 2 and the sheet text do not use it. It is written down because it confirms Theorem 2 by a different argument and enlarges its class.

> **Theorem 2+.** Let `n >= 2`, and let `K` in `R^n` be a convex body that is unconditional, i.e. invariant under all coordinate reflections (or a linear image of such a body). If `B_delta(K) = lambda K` for **one** `delta` in `(0,|K|)` and some `lambda > 0`, then `K` is an ellipsoid.

Every `O(p)xO(q)`-invariant body is unconditional, so this contains Theorem 2; for `n = 2` the classes are the same. For `delta = |K|/2` (centroid body) this is Theorem 10.1 and Corollary 10.3 of S. Chen, *Rigidity and iteration of centroid bodies* (unrefereed preprint, November 2026, DOI 10.5281/zenodo.23903157). **The method is the one of that proof**: for trace-free `A` the functions `<v,A grad h(v)>/h(v)` are fixed by a positive integral operator. New are the kernel for a general level `t` (Step 2) and the argument of Step 4, which is needed because for `t > 0` the kernel has zeros.
The method does not apply to flotation: there `(r-t)_+` is replaced by the indicator function of `r >= t`, which is not convex, and the kernel in Step 2 changes sign.

## Step 1. Set-up and the identity

As in Section 6 of the report we may assume `0 < delta <= |K|/2`. For `|u| = 1`: `h(u) = h_K(u)`, `x(u) = grad h(u)` the boundary point with normal `u`, `E_u = K n {<x,u> >= t(u)}`, `|E_u| = delta`, `0 <= t(u) < h(u)`, and `delta lambda x(u) = int_{E_u} x dx`.
Differentiating (Dupin) gives `delta lambda D^2h(u)[eta,eta] = int_{K n {<y,u> = t(u)}} <y-c,eta>^2dy` for `eta` orthogonal to `u`, `c` the centroid of the section. So `h` is `C^2` with positive definite Hessian on `u^perp`: the boundary of `K` is `C^2` with positive curvature, and the measure `sigma`, `d sigma = h dS_K` on `S^{n-1}` (`S_K` the surface area measure), has a continuous positive density.

For a real matrix `A` with trace 0 put `F_A(v) = <v,Ax(v)>/h(v)`. The divergence theorem for `(<x,u>-t(u))_+ Ax` gives `int_{bd K}(<x,u>-t(u))_+<Ax,nu>dS = int_{E_u}<u,Ax>dx = delta lambda <u,Ax(u)>`, i.e.

(1) `F_A(u) = int q(u,v)F_A(v)d sigma(v)`, `q(u,v) = (<x(v),u>-t(u))_+/(delta lambda h(u))`.

## Step 2. The doubly odd kernel is nonnegative

Fix `i != j`. `x_l(v)` is odd in `v_l`, even in the other coordinates, and has the sign of `v_l`. Let `D = {u in S^{n-1} : u_i > 0, u_j > 0}`, `f = F_{E_ij} = u_ix_j/h`, `g = F_{E_ji} = u_jx_i/h` (`E_ij x = x_je_i`). Both are positive on `D` and odd in `u_i` and in `u_j`. So by (1), for `F = f` and `F = g`, `F(u) = int_D k(u,v)F(v)d sigma(v)` with

(2) `delta lambda h(u)k(u,v) = psi(z+a+b)-psi(z-a+b)-psi(z+a-b)+psi(z-a-b) = |(-b,b) n (t-z-a,t-z+a)|`,

`psi(r) = (r-t)_+`, `t = t(u)`, `a = u_ix_i(v) > 0`, `b = u_jx_j(v) > 0`, `z = sum_{l != i,j}u_lx_l(v)` (write the left side as `int_{-b}^b (psi'(z+a+s)-psi'(z-a+s))ds`). Hence `k >= 0`, and `k(u,v) > 0` iff `|t(u)-z| < a+b`. Put `G(u) = {v in D : k(u,v) > 0}`, an open set. In words: the hyperplane `<.,u> = t(u)` separates `x(v)` from its image under both reflections.

The quotient `f/g = (x_j/u_j)/(x_i/u_i)` extends to a continuous positive function on the closure of `D` (`x_l/u_l` tends to `d_l^2h > 0` as `u_l -> 0`). Let `S` be its maximum, `w = Sg-f >= 0`; then

(3) `w(u) = int_D k(u,v)w(v)d sigma(v)`; `w = u_iu_jW`, `W >= 0` continuous on the closure of `D`, `W(u_*) = 0` for some `u_*`. Let `Z = {v in D : w(v) = 0}`. By (3): **if `u` is in `Z`, then `G(u)` is contained in `Z`.**

## Step 3. `Z` is not empty

If `u_*` is in `D` this is clear. Otherwise let `u_k -> u_*`, `u_k` in `D`; it is enough to find `v_0` in `D` such that `w(v_0) > 0` would give `int_D k(u_k,v)w(v)d sigma(v) >= c(u_k)_i(u_k)_j`, `c > 0`: this contradicts `W(u_k) -> 0`; so `v_0` is in `Z`.
* *`u_{*i} = 0 < u_{*j}`* (the other case is the same). Take `v_0` with `|t(u_*)-z| < b`, everything computed with `u_*`. Near `v_0` and for large `k` the interval `(t-z-a,t-z+a)` lies in `(-b,b)`, so (2) is `2a >= c(u_k)_i`. Such `v_0` exists: if `t(u_*) = 0`, any `v_0` with `z = 0`, i.e. with only the coordinates `i,j`. If `t(u_*) > 0`, let `y = ((t(u_*)+eps)/h(u_*))x(u_*)`, an interior point of `K` with `y_i = 0 < y_j`, and let `x(v_0)` be the boundary point `y+re_i`, `r > 0`; then `z+b = t+eps`, and `z-b < t` for small `eps`.
* *`u_{*i} = u_{*j} = 0`* (`n >= 3`). Take `v_0` with `z = t(u_*)`: the boundary point `(t(u_*)/h(u_*))x(u_*)+r(e_i+e_j)`, `r > 0`. The function `v -> <u_*,x(v)>` has no critical point at `v_0`, since `v_0 != +-u_*`. (2) is at least `min(a,b)` if `|t-z| < max(a,b)/2`, and the set of such `v` near `v_0` has the measure `>= c max(a,b)`. So the integral is `>= c ab >= c'(u_k)_i(u_k)_j`.

## Step 4. `Z` contains the arc `A_0 = {u in D : u_l = 0 for l != i,j}`

*(a) `Z n A_0` is open and closed in `A_0`.* For `u` in `A_0` and `v = u`: `z = 0`, `a+b = h(u) > t(u)`; so `u` is in `G(u)`. Hence it is enough that `Z n A_0` is not empty. For `n = 2` `D = A_0`, and we are done.

*(b) `Z n A_0` is not empty (`n >= 3`).* Write `x = (x',x'')`, `x' = (x_i,x_j)`; let `K'` be the section of `K` by the plane `x'' = 0`; it is also the projection of `K`. Let `P = sup ||x(v)'||_{K'}` over `v` in `Z`; `0 < P <= 1`. Let `v_k` in `Z` be a maximizing sequence, `v_k -> v_*`, `x_k = x(v_k) -> x_* = x(v_*)`.

*Case `x_*'' != 0`.* The section `N_k = {(alpha,beta) : alpha x_k'+beta x_k'' in K}` is strictly convex, symmetric in both axes, and has `(1,1)` on its boundary; there the functional `L(alpha,beta) = <v_k,(alpha x_k',beta x_k'')> = alpha r_1+beta r_2`, `r_1 = <v_k',x_k'> > 0`, `r_2 > 0`, has its maximum `h(v_k)`. On the boundary arc from `(1,1)` to the point `(alpha_max,0)`, `alpha_max > 1`, `alpha` increases strictly and `L` decreases. For a point `y = (alpha x_k',beta x_k'')` of this arc, `y = x(v)`, one has `v` in `D`, `z = beta r_2`, `a+b = alpha r_1`; so `v` is in `G(v_k)` iff `t(v_k) < L` and `L-2 alpha r_1 < t(v_k)`.
If `alpha_max r_1 > t(v_k)`, then the end point of the arc belongs to a `v` in `G(v_k) n A_0`, and `Z n A_0` is not empty. Suppose this happens for no `k`. Then for small fixed `eps > 0` there is a point of the arc with `L = t(v_k)+eps`; as `r_1` has a positive limit (`x_*' != 0`), its `v` is in `G(v_k)`, hence in `Z`. Its `alpha` is `>= 1+c` with `c > 0` independent of `k`: otherwise in the limit `L(1,1) = t(v_*)+eps < h(v_*)`, because by strict convexity `alpha -> 1` forces `beta -> 1`. So `||y'||_{K'} = alpha||x_k'||_{K'} >= (1+c)||x_k'||_{K'} -> (1+c)P`, which contradicts the definition of `P`.

*Case `x_*'' = 0`.* Then `v_*` is in the closure of `A_0`. If `v_*` is in `A_0`, it is in `D`, hence in `Z`. If `v_* = e_i` (or `e_j`), choose `v` in `A_0` with `x_i(v) > t(e_i)`, possible as `x_i(v) -> h(e_i)` for `v -> e_i`. Then `z(v_k,v) = 0` and `a+b = <v_k',x(v)'> -> x_i(v) > t(e_i) = lim t(v_k)`; so `v` is in `G(v_k)` for large `k`, and in `Z`.

## Step 5. Conclusion

So `f = Sg` on `A_0`. The same argument for the minimum `S'` of `f/g` (with `w' = f-S'g`) gives `f = S'g` on `A_0`. As `g > 0`, `S = S'`, and `x_j/u_j = S_ij x_i/u_i` for all `u` with `u_iu_j != 0`. This holds for all `i != j`; so `grad h(u) = r(u) Delta u` with a diagonal matrix `Delta > 0`, `h` is constant on the ellipsoids `<Delta u,u> = const`, and `h^2 = c<Delta u,u>`: `K` is an ellipsoid. []

## Checks

* Unit disc: `int (cos s-t)_+ (1/2)sin(2 alpha+2s)ds = (2/3)(1-t^2)^{3/2}(1/2)sin 2 alpha`, and `delta lambda = (2/3)(1-t^2)^{3/2}`: (1) holds.
* (1) in the form valid for every `K` (`int_{bd K}(<x,u>-t)_+<Ax,nu>dS = int_{K n {<x,u> >= t}}<u,Ax>dx`) was tested numerically for an unconditional body in `R^3` and four random `(u,A,t)`: agreement to about `3e-5`. Formula (2), its sign and the condition `|t-z| < a+b` were tested on `10^6` random values.

**If it is audited and accepted**, item (b) of the sheet text can be stated for all convex bodies with an unconditional linear image, with the credit "by the method of [Che26, Theorem 10.1]".
