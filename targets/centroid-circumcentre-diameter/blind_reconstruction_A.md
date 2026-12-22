Curated by Paata Ivanisvili

# Blind reconstruction A: the centroid and the circumcentre relative to the diameter in dimension three (N121)

**State of this file: final version, 22 December 2026, 14:36 PT** (first version: 13:54 PT). Statements: `blind_statements_A.md`, md5 7b58a0f445aec8f18b983f1952d9e62d.

| statement | verdict | level |
|---|---|---|
| **Statement 1** (inequality, strict; and `c_3/2` is best possible) | **VALID**, complete proof (Sections 1, 2, 5); one step is a computation with my own program: its table is in interval arithmetic, its loop over the boxes in machine numbers with safety distances and an error estimate by hand (end of Section 5) | **2** (see below) |
| **Statement 2** | **VALID**, complete proof, also with 0.2 in place of 0.15; two small rigorous computations (Sections 3, 4) | **1** |

*Corrections to the statements:* none is needed.

*Route.* If `|g| >= (c_3/2)·diam K`, then the centroid itself is a point of `K` on the axis `R(g-o)` at a known height. Three contact points `p_1, p_2, p_3` suffice (five parameters). A configuration is excluded by half-planes through the axis, by half-planes through the line of two contact points, by an inequality of the sheet for a deep contact point, or by Statement 2. In the planar problems the extremal sets are known (chord and arc). Statement 2: a gain of order `h^3` in few half-planes against the loss of order `h` in the tetrahedron `o, p, q, w`.

## 0. What was read, and the level
- 13:33 PT: the rules, `blind_statements_A.md` and the sheet N121. Forbidden files were not opened, and the target folder was not listed.
- *Before the hints.* At 14:00:43 PT this file (md5 a7ad143d36757f76f4d4c9def82d95ed at that time) contained the reduction to three contact points on `{-tv}`, the criteria (A), (B), (C), (D) and the bounds (1.1) with `δ`, in the form used below ((A) without the term `T_-`), and the result of a numerical search. The program for Statement 2 had passed at 14:00 PT; `planar.cpp` and `iv.h` have not been changed since then.
- *14:02:26 PT:* I opened `blind_hints_A.md` (md5 e12722a31ccaff7dbf493d7f4ec8725f), because the task says so for the case that the work is not finished after 30 minutes. Its points 1–3 (three contact points, half-planes through the line `pq`, chord and arc) agree with what I had. Its points 4–7 (a theorem of K. Ball that couples the half-planes, a comparison in a sector) are **not used**: there is nothing like criterion (A) in the hints, and the proof of Statement 2 is a different one. Found after 14:02: Lemma 2, the second formula in (E), and the program `main3.cpp`. (The first formula in (E) and the term `T_-` of Lemma 5, there as the tetrahedron `0, p_1, p_2, p_3`, were already in the exploratory program of 13:43 PT.) Since the hints were open when Statement 1 was finished, I count it as level 2.
- *Disclosure.* On the same day I wrote the blind reconstruction for the same pair of centres in large dimension (`targets/centroid-circumcentre-diameter-large-d`). It contains nothing about `d = 3`.

## 1. Notation and reductions
`o = 0`, `R = 1`, `K ⊂ B` (the unit ball), `D = diam K`. A contact point is a point of `K` with norm 1; `0` lies in the convex hull of the contact points. `c_3 ∈ [0.5970825170, 0.5970825171]`. For a line `Λ` and the half-planes `H_φ` bounded by `Λ`: `∫_K F dx = ∫_0^{2π}∫_{K∩H_φ} F·r dA dφ`, `r` the distance from `Λ`.

*Sharpness of `c_3/2`.* The bodies `K_n` of (b) have `o = 0`, `R = 1`, `diam = 2` and `|g| → c_3`. ∎

**The assumption.** For the inequality of Statement 1 suppose that `|g| >= c := (c_3/2)D`. If `D = 2`, this contradicts (a). So `D < 2`, and no two contact points are antipodal. Let `v = g/|g|`, and call `x_v = <x,v>` the height of `x`.

**Lemma 1.** *There are contact points `p_1, p_2, p_3` and weights `μ_j >= 0`, `Σμ_j = 1`, with `Σμ_jp_j = -tv` for some `t >= 0`. Moreover*
 (1.1) `D >= max_{i,j}|p_i-p_j|`, `D^2 >= 8/3`, `D^2 >= 2+2δ`, *`δ` the distance of `0` from the triangle `p_1p_2p_3`, and*
 (1.2) `16c^2+2(1+3a)c <= 8` *for `a = max(0,-<p_1,v>,-<p_2,v>,-<p_3,v>)`.*
*Proof.* Let `0 = Σλ_jq_j` with contact points `q_j`, `λ_j > 0`, `Σλ_j = 1`, and as few points as possible; there are 3 or 4 of them (two would be antipodal). If there are three, take them (`t = 0`, `δ = 0`). If there are four, they are the vertices of a tetrahedron with `0` in the interior; the ray `{-tv}` leaves it through a face, say `q_1q_2q_3`. Then `z = -(λ_4/(1-λ_4))q_4` is in this triangle, so `λ_4/(1-λ_4) = |z| >= δ`, and `Σ_{j<=3}λ_j<q_j,q_4> = -λ_4` gives a `j` with `<q_j,q_4> <= -λ_4/(1-λ_4) <= -δ`. So `D^2 >= |q_j-q_4|^2 >= 2+2δ`. `D^2 >= 8/3` is Jung's theorem. (1.2) is the inequality `(d+1)^2|g|^2+2(1+dt)|g| <= d^2-1` of the sheet for `d = 3`, where `t` is the depth of the lowest of the points `q_j`; its left side increases with `|g|` and `t`. ∎

**Lemma 2.** *In Lemma 1, for every `j` at least one of the other two points `q ∈ {p_k,p_l}` satisfies `<q,v> <= <p_j,q><p_j,v>`.*
*Proof.* Let `n_q = q-<p_j,q>p_j`, orthogonal to `p_j`. Then `<n_q,v> = <q,v>-<p_j,q><p_j,v>`. Project `Σμ_ip_i = -tv` to `p_j^⊥`: `μ_kn_k+μ_ln_l = -tv'`, `v' = v-<v,p_j>p_j`. The product with `v` is `μ_k<n_k,v>+μ_l<n_l,v> = -t|v'|^2 <= 0`. So `<n_k,v> > 0` and `<n_l,v> > 0` is possible only if `μ_k = μ_l = 0`; but then `p_j = -tv = -v`, and `<n_q,v> = <q,v>-<q,v> = 0`. ∎

## 2. Extremal sections
**Lemma 3.** *Let `E` be a compact convex set in the half-plane `r >= 0`, `h` an affine function and `C` a real number.*
(i) *Let `e_- = (-1,0)`, `e_+ = (1,0)`, `[e_-,e_+] ⊂ E` and `h(e_-) < C`. Let `Q` be convex and compact, `[e_-,e_+] ⊂ Q ⊂ E`, and `max_Q h >= C`. Then there is an arc `A` of `∂E∩{h >= C}` such that `∫_Q(h-C)r <= ∫_{Q'}(h-C)r` for `Q' = conv([e_-,e_+]∪A)`. If `h(e_+) >= C`, then `e_+` is an end point of `A`.*
(ii) *Let `E` be the half disc `{ρ >= 0, ρ^2+z^2 <= 1}`, `h = z`, `C ∈ (0,1)`, `b ∈ E`. Let `Q ⊂ E` be convex and compact with `0, b ∈ Q` and `(0,ζ) ∈ Q` for some `ζ >= C`, and suppose that all points of `Q` have an angle from the `z`-axis that is at most the angle `ψ_b` of `b`. Then `∫_Q(z-C)ρ <= ∫_{Q'}(z-C)ρ`, where `Q'` is the triangle with the vertices `0, b, (0,ζ')`, `C <= ζ' <= 1`, or the convex hull of `0`, `b` and the arc `{(sin ψ, cos ψ): 0 <= ψ <= ψ_u}` with `ψ_u <= ψ_b` and `cos ψ_u >= C`.*
*Proof.* (i) Let `Q^+ = Q∩{h >= C}`. Let `M_-` be the ray from `e_-` that touches `Q^+` such that `Q^+` lies to its right, `u_-` its last point in `E`; if `h(e_+) < C`, define `M_+`, `u_+` in the same way with `Q^+` to the left, and let `u_+ = e_+` otherwise. Let `P` be the set of the points of `E∩{h >= C}` between the two rays and `Q' = conv([e_-,e_+]∪P)`. Then `Q^+ ⊂ P ⊂ Q'`. The level line `{h = C}` meets `Q'` in a segment between the two rays. Its end points are in `Q`: on `M_-` there is a point of `Q^+`, and `h(e_-) < C`, so the point of `M_-` with `h = C` is in `Q`; the same holds for `M_+`, or the end point lies on `[e_-,e_+]`. A point `x ∈ Q'` with `h(x) < C` is on a segment from a point `y ∈ [e_-,e_+]`, `h(y) < C`, to a point of the level segment; so `x ∈ Q`. Hence `Q'∖Q ⊂ {h >= C}` and `Q∖Q' ⊂ {h < C}`, and this gives the inequality. As `h` increases on `M_±` beyond the points of `Q^+`, `h(u_±) >= C`, and `Q'` is the convex hull of the chord and the arc of `∂E` between `u_-` and `u_+`.
(ii) The same proof with the ray from `b` that touches `Q^+` and the `z`-axis in place of `M_-`: the level line `{z = C}` meets the axis in the point `(0,C) ∈ [0,(0,ζ)] ⊂ Q`. The ray ends on the circle or on the axis. (If `z_b >= C`, the ray is not needed, and `ψ_u = ψ_b`.) ∎

So the largest value of such an integral is the maximum of an explicit function of one variable in (ii), and of the sum of two functions of one variable in (i).

## 3. The planar lemma
For `x ∈ R` let `E_x = {(s,r): r >= 0, s^2+r^2 <= 1+2xr}`; this is the part above the chord `[-1,1]×{0}` of the disc through `(±1,0)` with centre `(0,x)` and radius `R_x = (1+x^2)^{1/2}`. `E_x` increases with `x`. For a convex `Q` with interior points, `[-1,1]×{0} ⊂ Q ⊂ E_x`, let `c_Q` be its centroid for the density `r`. Let `def(β) = 0` for `sin β < 1/4` and `def(β) = min(sin^2β/10, 1/25)` for `sin β >= 1/4`.

**Lemma 4.** *For `0 <= x <= 0.2`, `0 <= β <= π/2`: `<c_Q,(sin β,cos β)> <= c_3+0.75x-def(β)`.*
*Proof.* Let `h(s,r) = s sin β+r cos β` and let `C` be the right side. We have to show `∫_Q(h-C)r <= 0`.
(o) `x = 0`, `sin β < 1/4`: this is (a) of the statements.
(c) `sin β >= 0.78`: `c_Q` is the projection of the centroid of the convex body `{(s,r,y): (s,r) ∈ Q, |y| <= r}`; so by Minkowski and Radon `4h(c_Q) <= 3max h+h(-1,0) <= 3(R_x+x cos β)-sin β`, and this is less than `4C` (checked by the program).
(a), (b) `0.03 <= x <= 0.2`, `sin β <= 1/4`, and `0 <= x <= 0.2`, `1/4 <= sin β <= 0.78`: by Lemma 3(i) we need only `Q = conv([-1,1]∪A)` with an arc `A`. Let `u(ψ) = (R_x sin ψ, x+R_x cos ψ)`. Divide `Q` by the segments from `(0,0)` to the ends `u(ψ_-)`, `u(ψ_+)` of `A`. The integral is `𝓡(ψ_+)+𝓛(ψ_-)`, with
 `𝓡 = Σ+½r^2((2h+sin β)/12-C/3)`, `𝓛 = -Σ+½r^2((2h-sin β)/12-C/3)`, `Σ'(ψ) = R_x(R_x+x cos ψ)·r·(h/4-C/3)`, `Σ(0) = 0`, where `(·,r) = u(ψ)`, `h = h(u(ψ))`.
 The program bounds `max 𝓡+max 𝓛` over `{h(u) >= C}` on a grid with the step 0.012; the error between grid points is at most `|𝓡''|d^2/8`, `|𝓛''|d^2/8`, and both second derivatives are at most 1.75 for `x <= 0.2` where `h >= C-0.02` (2.5 is used). If `sin β > 1/2`, the arcs that lie in `{r <= 0.2}` near `(1,0)` are treated separately: there the integral is at most `r^2(h/6-C/3+0.0703r^2) < 0`. The square `[x_0,x_1]×[β_0,β_1]` is reduced to one point: `E_x ⊂ E_{x_1}`, `C` is replaced by its smallest value, and the change of `h` is at most `1.23(β_1-β_0)/2`.
(d) `0 < x <= 0.03`, `sin β < 1/4`: let `Q = conv([-1,1]∪A)`, `Q' = Q∩{s^2+r^2 <= 1}`, and let `Θ` be the interval of the angles `θ` (from the `r`-axis) at which `Q` contains points with `s^2+r^2 > 1`. By (o) `∫_{Q'}(h-C)r <= -0.75x·I(Q')`, `I(Q') = ∫_{Q'}r`. With `R_1 = 1+x+x^2/2`: `s^2+r^2 <= R_1^2` in `E_x`, `C/R_1 >= c_3`, and
 `∫_{Q∖Q'}(h-C)^+r <= x(1+x/2)R_1^3·N`, `N = ∫_Θ(cos(θ-β)-c_3)^+cos^2θ dθ`,
 because on the ray at the angle `θ` the distance from `(0,0)` is at most `min(R_1, 1+x(1+x/2)cos θ)`.
 `Q'` contains the convex hull of `[-1,1]` and the arc `Θ` of the unit circle, so `I(Q') >= I_1(Θ) = ⅓∫_Θcos θ dθ+(cos^2θ_1+cos^2θ_2)/6`. We may shrink `Θ` to the angles with `cos(θ-β) > c_3`. The program shows `N <= 0.6640·I_1(Θ)`, and `(1+x/2)R_1^3·0.6640 <= 0.7374 < 0.75`. ∎

## 4. Proof of Statement 2 (also with 0.2 in place of 0.15)
Let `|p+q| <= 0.2|p-q|`, `|p-q| = 2l`, `|p+q| = 2h`, so `l^2+h^2 = 1`, `h <= 0.2l`. Let `m = (p+q)/2 = hm̂` (`m̂` a unit vector orthogonal to `p-q`; arbitrary if `h = 0`), `e = ±(p-q)/(2l)` with `v_e := <e,v> >= 0`, and let `τ` be a unit vector orthogonal to `e` and `m̂` with `v_τ := <τ,v> >= 0`; `v_m := <m̂,v>`.
*The hypothesis.* `<q,v> <= <p,q><p,v>` with `<p,q> = h^2-l^2` says `2l^2·hv_m <= ±2h^2·lv_e`. So
 (4.1) `v_m <= (h/l)v_e` (for `h = 0` let `v_m <= 0`, by the choice of `m̂`).
Let `b = c_3l`. Suppose that `<g,v> >= b`, that is `∫_K(x_v-b)dx >= 0`.
Use the half-planes `H_φ` bounded by the line `pq`, `H_φ ∋ m+se+r(cos φ m̂+sin φ τ)`. The section `Q_φ` contains the chord `|s| <= l`, `r = 0`, and `|x| <= 1` means `s^2+r^2 <= l^2-2rh cos φ`. So after division by `l` it is a set as in Lemma 4 with `x = (h/l)κ`, `κ = max(0,-cos φ)` (for `cos φ >= 0` it is contained in the half disc). The height is `hv_m+sv_e+rA`, `A = v_m cos φ+v_τ sin φ`. Let `J_φ = ∫_{Q_φ}(x_v-b)r`, `I_φ = ∫_{Q_φ}r`.
*Bounds.* If `A >= 0`, let `a = (v_e^2+A^2)^{1/2} <= 1`; the angle `β` of Lemma 4 satisfies `sin β = v_e/a >= v_e`. As `def` does not decrease,
 (4.2) `J_φ <= D_φI_φ`, `D_φ = hv_m+0.75hκ-b(1-a)-l·def(arcsin v_e)`.
If `A < 0`, then `x_v <= hv_m+sv_e`, and Lemma 4 with `β = π/2` gives `J_φ <= (hv_m^++l(c_3+0.15-0.04)v_e-b)I_φ < 0` for `v_e <= 0.78`.
If `3+hv_m^+-lv_e < 4b`, the inequality of Minkowski and Radon for the lower one of `p, q` gives `4<g,v> <= 3+hv_m-lv_e < 4b`, a contradiction. This covers `v_e >= 0.78`. So let this be false.
If `D_φ < 0` for all `φ`, then `∫_K(x_v-b) = ∫J_φdφ < 0`, a contradiction.
*The remaining case.* Here `hv_m^++lv_e < b` (checked by the program), so all points of `[p,q]` have height `< b`. Let `φ_2` be the largest `φ ∈ [0,π]` for which `Q_φ` has a point of height `>= b`, and `w` such a point. (If there is none, `J_φ <= 0` for all `φ`, and the integral is negative.) `K` contains the tetrahedron `S = conv{0,p,q,w}`. In the coordinates above, `0` lies in `H_π`; so `S` lies in the half-planes with `φ_2 <= φ <= π`. For `φ_2 < φ <= π` all points of `Q_φ` have height `< b`, and `Q_φ ⊃ S∩H_φ`. Therefore
 (4.3) `∫_K(x_v-b)dx <= ∫_0^{2π}D_φ^+I_φdφ+∫_S(x_v-b)dx`, `∫_S(x_v-b)dx = |S|·((2hv_m+y)/4-b)`, `y = <w,v> ∈ [b,1]`.
`|S| = |det(p,q,w)|/6 = hl<w,τ>/3`, and since `|w| <= 1`, `<w,τ> >= ω(y) := yv_τ-(1-y^2)^{1/2}(1-v_τ^2)^{1/2}`. Moreover `I_φ <= l^3(⅔+xA(x)) <= ⅔+xA(x)`, where `A(x) = (1+x^2)(π/2+x)+x` is an upper bound for the area of `E_x`. So a contradiction follows from
 (4.4) `Pos := ∫(D_φ^+)(⅔+xA(x))dφ < Neg := min_{b<=y<=1}(hl/3)ω(y)(b-hv_m^+/2-y/4)`.
*Reduction to the largest `h`.* Fix `v` with (4.1) for `h`; then (4.1) holds for every larger `h`. With growing `h` (and `l = (1-h^2)^{1/2}`): `D_φ/h` increases (its negative terms divided by `h` decrease in absolute value), so `Pos/h` increases (`x` is replaced by its largest value); `Neg/h` decreases, since `l` and `b` decrease and the range of `y` grows; and `3+hv_m^+-lv_e-4b` increases. So it is enough to have one of the three alternatives (Minkowski–Radon, `D < 0` for all `φ`, or (4.4)) for `h = 0.2l` and every `v` with (4.1). With `v = (v_e, -v_⊥ sin σ, v_⊥ cos σ)`, `v_⊥ = (1-v_e^2)^{1/2}`, these are two parameters. The program `planar.cpp`, part (e), verifies this for all boxes in `(v_e,σ)`: 535 boxes by Minkowski–Radon, 1396 by `D < 0`, 494 by (4.4). (For `h = 0.15l`: 523, 680, 199.) `h > 0` is used in (4.4) only; if `h = 0`, then `p = -q`, and the claim is (a). ∎

## 5. Proof of Statement 1
Let `|g| >= c = (c_3/2)D` as in Section 1, and `p_1, p_2, p_3`, `t` as in Lemma 1. The axis is `Rv`; write `p_j = (ρ_je^{iα_j},s_j)`, `s_j = <p_j,v>`, `ρ_j = (1-s_j^2)^{1/2}`. The projection of the triangle to `v^⊥` contains `0`. So, after a rotation of the names and a reflection, `s_1 >= s_2 >= s_3`, and the gaps `Δ_12, Δ_23, Δ_31` between consecutive angles satisfy `0 <= Δ <= π`, `Δ_12+Δ_23+Δ_31 = 2π`. (The angle of a point on the axis is chosen suitably.) These are five parameters: `s_1,s_2,s_3,Δ_12,Δ_23`. Each of the following criteria excludes a configuration.

**(A) Half-planes through the axis.** For an angle `α` in the gap between `p_j` and `p_k` let `W_α` be the section of `K` by the half-plane at the angle `α`, and `b = b_α = (ρ_b,z_b)` the point of the side `p_jp_k` in it. `W_α` is convex and contains `0`, `b`, `(0,-t)` and, **since `g = |g|v ∈ K`, the point `(0,|g|)` with `|g| >= c`.** Let `ψ` be the angle from the positive axis, `ψ_b` that of `b`, `G_0(ψ) = sin^2ψ/8-(c/3)(1-cos ψ)`, `G_∞ = max G_0 = (1-4c/3)^2/8` (attained at `cos ψ = 4c/3`), and let `T(·,·,·)` be the integral of `(z-c)ρ` over a triangle.
**Lemma 5.** `∫_{W_α}(z-c)ρ <= min{G_∞,U(b)}+T_-`, *where `T_- = T(0,(0,-t),b) = tρ_b^2(2z_b-t-4c)/24` if `z_b <= c|b|` and `T_- = 0` otherwise, and*
 `U(b) = max{ρ_b^2c(2z_b-3c)/24, max_{0<=ψ<=ψ_b, cos ψ>=c}[G_0(ψ)+T(0,b,(sin ψ,cos ψ))]}+E`, *`E = G_∞-G_0(ψ_b)` if `cos ψ_b > 4c/3`, `E = 0` otherwise.*
*Proof.* On the ray at the angle `ψ` the integral of `(z-c)ρ` up to the distance `q` is `sin ψ(q^4cos ψ/4-cq^3/3)`. As a function of `q` it first decreases and then increases (or only decreases), so it is at most `max(0,G_0'(ψ))`. Hence the integral over any set of rays is at most the integral of `(G_0')^+`; this gives `G_∞`, and `E` for the rays with `ψ > ψ_b`. If `z_b <= c|b|`, all points with `ψ > ψ_b` have `z < c`, and `W_α` contains the triangle with the vertices `0, (0,-t), b`; this gives `T_-`. For the part `ψ <= ψ_b` use Lemma 3(ii); for the triangle `0, b, (0,ζ')` the integral is `ρ_b^2ζ'(2z_b+ζ'-4c)/24`, convex in `ζ'`, so the largest value is at `ζ' = c` or at `ζ' = 1` (`ψ = 0`). ∎
So `∫_K(x_v-c)dx <= S := ∫_0^{2π}(min{G_∞,U(b_α)}+T_-)dα`. **If `S < 0`, the configuration is excluded**, because `∫_K(x_v-c)dx = |K|(|g|-c) >= 0`.

**(B) Half-planes through the line of two of the points.** Let `p, q` be two of the points, with `l, h, v_e, v_m, v_τ, φ, A, a` as in Section 4. The section `Q_φ`, divided by `l`, is a set as in Section 3 with `x = -(h/l)cos φ`, now of any sign. Let `P(x,β)` be the supremum of `<c_Q,(sin β,cos β)>` over all such `Q`. The height of the centroid of `Q_φ` is at most `hv_m+laP(x,β)`, `sin β = v_e/a` (with `A` replaced by `0` if `A < 0`). **If this is less than `c_3l` for all `φ`, then `|g| = <g,v> < c_3l <= c`**, and the configuration is excluded. `P` increases with `x`, and `aP` increases with `v_e` and `A` (it is the support function of a set that is symmetric in `s` and lies in `r >= 0`).

**(C)** `16c^2+2(1+3a)c > 8`, `a = max(0,-s_1,-s_2,-s_3)`: excluded by (1.2).

**(D)** Two points `p, q` with `|p+q| <= 0.2|p-q|` for which `<q,v> <= <p,q><p,v>` holds in one of the two orders: by Section 4 `<g,v> < c_3|p-q|/2 <= c`, excluded. By Lemma 2 this applies to `(p_j,p_l)` also if the inequality is false for `(p_j,p_k)`, and to one of the two pairs if both are nearly antipodal.

**(E)** The triangle must meet the axis at a height `<= 0`. The height is `Σm_js_j/Σm_j` with `m_1 = ρ_2ρ_3sin Δ_23`, `m_2 = ρ_3ρ_1sin Δ_31`, `m_3 = ρ_1ρ_2sin Δ_12`; it is also `(s_jρ'+s'ρ_j)/(ρ_j+ρ')` with a point `(ρ',s')` of the side opposite to `p_j`.

**Proposition 6.** *Every configuration `(s_1,s_2,s_3,Δ_12,Δ_23)` is excluded by one of (A)–(E), with `c = (c_3/2)D_*`, `D_*` the largest of the lower bounds in (1.1).*
(All criteria that hold for `c` hold for larger `c`: the integrals decrease in `c`.) *Proof:* the program `main3.cpp`. The domain is divided into boxes; the heights have the grid points `-cos(πi/(44·2^L))`, the angles `πk/(60·2^L)`, `L = 0,1,2,…` the level. A box that is not excluded is divided into 32 boxes.
*How a box is treated.*
- `D_*`: lower bounds for `|p_i-p_j|`; `(8/3)^{1/2}`; and `δ >= min_j(<p_j^0,u>-η_j)` for unit vectors `u`, `p_j^0` the centre, `η_j` a bound for `|p_j-p_j^0|` in the box.
- `S` is a sum over the three sides. Each gap is divided into 16, 40 or 128 parts. On each part the program computes a lower bound `ρ_*` of `ρ_b` and an upper bound `z_*` of `z_b` over the box, from `1/ρ_b = (sin(Δ-a)/ρ_j+sin a/ρ_k)/sin Δ` and `z_b = (1-λ)s_j+λs_k`, `λ = w'/(w+w')`, `w = sin(Δ-a)/ρ_j`, `w' = sin a/ρ_k` (`a` the angle from `p_j`). `T(0,b,u) = A_1B_1` with `A_1 = ½(ρ_bcos ψ-z_bsin ψ) >= 0`, `B_1 = (z_bρ_b+sin ψcos ψ+(z_b+cos ψ)(ρ_b+sin ψ))/12-(c/3)(ρ_b+sin ψ)`. If `2z_*+1 <= 4c`, then `B_1` increases with `z_b` and decreases with `ρ_b`, and `A_1` does the opposite. So, if also `B_1(ρ_*,z_*) <= 0`, then `T(0,b,u) <= max(A_1(ρ_*,z_*),0)·B_1(ρ_*,z_*)`. The program checks both conditions; if one fails, it uses `G_∞`. The maximum over `ψ` is taken over 65 points; between them the function is larger by at most `1.45d^2/8` (`|G_0''| <= ¼`, `|T''| <= 1.08`), and by at most `0.0012` more if `cos ψ_b > c` is possible.
- *Dependence on `c`.* There are 11 values `c^{(m)}` between 0.4874 and 0.59709. For `c^{(m)} <= c <= c^{(m+1)}` the condition `|g| >= c` is weakened to `|g| >= c^{(m)}`; then the bound is a supremum of affine functions of `c`, so it is convex in `c`, and linear interpolation between the two ends is an upper bound.
- `P(x,β)` is tabulated for 880 intervals of `x ∈ [-2.2,2.2]` and 270 intervals of `β`, as in the proof of Lemma 4 (parts (a), (b); for large `sin β` with the inequality of Minkowski and Radon as in (c)). The bound for the second derivatives is `R_xk^2(|x|+2R_x)/4+½((2R_x^2+2kR_x)(2k+1)/12+(4kR_x^2+k^2R_x)/6)`, `k = |x|+R_x`. `φ` runs through 48 or 192 intervals.
*Result* (`main3.txt`): all boxes are excluded; the deepest level is 4.

| level | boxes | (B) or (D) | (D) with Lemma 2 | (C) | (E) | (A) | divided |
|---|---|---|---|---|---|---|---|
| 0 | 54648000 | 1794535 | 305125 | 27086909 | 16650044 | 8172148 | 639239 |
| 1 | 20455648 | 13163468 | 31430 | 2221429 | 1106716 | 1760033 | 2172572 |
| 2 | 69522304 | 58246825 | 15323 | 2098246 | 2436310 | 5851111 | 874489 |
| 3 | 27983648 | 27638850 | 0 | 119959 | 71675 | 109295 | 43869 |
| 4 | 1403808 | 1403808 | 0 | 0 | 0 | 0 | 0 |

*Rounding.* `planar.cpp` and the table of `P` use interval arithmetic with outward rounding (`iv.h`). The rest of `main3.cpp` uses machine numbers with safety distances and the following estimate, not an interval type. The quantities that are compared are at most 10 in size and need at most a few hundred operations. The smallest divisors are `h >= 10^{-3}`, `ρ_j >= 4·10^{-3}` (levels up to 4) and `sin(kΔ/n)`, which is at least `10^{-5}` or excluded. Two places need care. In (E) the sum of the weights can be as small as `2·10^{-7}` (`Σm_j`) or `7·10^{-6}` (`ρ_j+ρ'`); but the quotients are means of numbers of size at most 1, and the errors of the weights are below `2·10^{-11}` times their sum. In (B), `v_τ` is bounded by the root of `1-v_e^2-v_m^2` with lower bounds for `|v_e|, |v_m|`. This argument is at least the largest `v_τ^2` in the cell, and `v_τ = ρ_pρ_qsin Δ/|p×q| >= sin Δ/(1/ρ_p+1/ρ_q)`; so it is at least `5·10^{-11}` (level 4), and the error of the root is below `10^{-10}`. So all rounding errors in compared quantities are below `10^{-10}`. Decisions are made with the safety distance `10^{-9}`; the sums `S`, which are stored in single precision, carry `2·10^{-7}` for each side and `10^{-6}` in total, and the distances `|p_i-p_j|` carry `10^{-6}`. (Test 2 in Section 6: all boxes are still excluded with the decision margin `10^{-6}`.) The root is correctly rounded (IEEE standard); the library functions sin, cos, acos, atan2 are assumed to be correct up to `4·10^{-15}`. ∎

So the assumption `|g| >= (c_3/2)D` is impossible, and with the sharpness in Section 1 Statement 1 is proved. *The dimension* enters through (C), through the weight `r dr` of the sections (exponent `d-2 = 1`) and through the numbers in Proposition 6.


## 6. Tests (evidence only)
1. *`check_random.py`.* (i) 1500 random triples with `t >= 0`, for each 12 random convex bodies `K` in the ball that contain `p_1, p_2, p_3, 0` and `(0,0,ζ)`, `ζ >= c`: always `∫_K(x_v-c)dx <= S`; the smallest difference is 0.0039. (ii) 3000 random planar sections: the centroid is never higher than the table value `P(x,β)`; the smallest difference is 0.0094. (iii) A random search for bodies with a large quotient `|g-o|/diam K` finds 0.2865, less than `c_3/2 = 0.2985`.
2. *Rounding.* The main program was repeated with the decision margin `10^{-6}` in place of `10^{-9}` and with the other safety distances `10^{-11}`, `10^{-12}` multiplied by `10^4` (the margins of `S` and of `|p_i-p_j|` were not changed): again all boxes are excluded, the deepest level is again 4, and the counts change by less than 9 percent at every level (`main3_large_margins.txt`; source: `sed -e 's/SL=1e-9/SL=1e-6/' -e 's/1e-12/1e-8/g' -e 's/1e-11/1e-7/g' main3.cpp`). So the decision margin has a reserve of a factor of at least `10^3`.
3. *Balance in Statement 2* (`check_balance.py`, for `v = τ`): for `h/l = 0.2` the gain is about 0.0022, its bound `Pos` in (4.4) 0.0045, and `Neg` 0.0165; for `h/l = 0.15` the three numbers are 0.0009, 0.0018 and 0.0128. So (4.4) holds there with a large reserve.
4. *Margin in Statement 1* (2400 local searches in machine numbers): over the configurations that (C) and Statement 2 with 0.2 do not exclude, the smallest margin found for the better one of the criteria (A) (without `T_-`) and (B) is 0.0108. The critical configurations have `D` close to 2 and the third contact point about 23° from one of two almost antipodal points. So the margin is small, but large compared with all rounding errors.
5. *Dimension:* for `d >= 5` the analogue of Statement 1 is false (sheet). The proof uses `d = 3` in (1.2), in the weight `r dr` and in all numbers.

## 7. Literature
No new search was made for this report. My search of this morning for the same pair of centres (11:15–11:20 PT; web, arXiv, works citing the planar papers of Eggleston 1969 and Scott 1989) found no result relative to the diameter in dimension `d >= 3`. So both statements are new as far as I can tell.

## 8. Files
`code_blind_A/iv.h` (interval arithmetic), `planar.cpp`, `planar.txt` (Lemma 4 and Section 4), `main3.cpp`, `main3.txt` (Proposition 6), `main3_large_margins.txt` (Test 2), `check_random.py`, `check_random.txt`, `check_balance.py`, `check_balance.txt` (Section 6). Running times on one core: 2 s and 73 s.
