Curated by Paata Ivanisvili

# Blind reconstruction (level 1), version C: planar bodies of buoyancy, any centre of homothety

| Claim | Verdict | Remark |
|---|---|---|
| Claim V | **VALID, complete own proof** | also for `lambda < 0`, for `delta > area(K)/2`, and for `B_delta(K) = T K + a` with any invertible linear `T` |

**Method.** Let the cap area `s` run from 0 to `delta`. The function `Phi(s,theta) = s h_{B_s}(theta)` solves `12 (Phi + Phi_{theta theta}) (-Phi_ss)^3 = 1`. This gives a quantity `G(s)` that is non-increasing on `(0,|K|/2]`.
At `s = 0+` it is `-c Omega(K)/|K|^{1/3}` (`Omega` = affine perimeter), at `s = delta` it is at least the same number for `B_delta(K)`. The homothety makes both numbers equal, so `G` is constant, and the equality case gives an ellipse.

## 0. Notation

`e = e(theta) = (cos theta, sin theta)`, `e' = (-sin theta, cos theta)`. `A = |K|`. For `0 < s < A` let `t(s,theta)` be the height with `|K cap {<y,e> >= t}| = s`; `C_s(theta)` is this cap.
The chord is `{t e + r e' : r_- <= r <= r_+}`, `l = r_+ - r_- > 0`, `m = (r_+ + r_-)/2`. Put

`Phi(s,theta) = int_{C_s(theta)} <y,e(theta)> dy = s h_{B_s}(theta)`, where `B_s = B_s(K)`.

For `f, g in C^2(S^1)`: `<<f,g>> = (1/2) int f (g + g'') dtheta = (1/2) int (f g - f' g') dtheta`. It is symmetric. It is the mixed area if `f, g` are support functions. It does not change if a function `<z,e>` is added to `f` or `g`.
For a body with `h in C^2` and `R = h + h'' > 0` put `Omega = int R^{2/3} dtheta`. Then `Omega^3/|K|` is invariant under affine maps (`Omega` is the affine perimeter); for homotheties `x -> lambda x + a`, `lambda != 0` of any sign, this is immediate, since `R` is multiplied by `|lambda|` (and rotated by `pi` if `lambda < 0`).

## 1. Basic formulas (every convex body K)

**Lemma 1.** For `0 < s < A`: `Phi_s = t`, `t_s = -1/l`, `t_theta = m`, `Phi_theta = int_{C_s} <y,e'> dy`, and `Phi + Phi_{theta theta} = l^3/12`. All these functions are continuous.

*Proof.* On the open set of lines that meet `int K` the numbers `r_-, r_+` are continuous. For continuous `f` let `I_f(tau,theta) = int_{K cap {<y,e> >= tau}} f`. Then `d_tau I_f = - int f(tau e + r e') dr` (Fubini).
Two lines `<y,e(theta)> = tau` and `<y,e(theta+eta)> = tau` meet at `tau e + tau tan(eta/2) e'`. The half-planes differ by a double wedge of angle `eta` with this vertex. In polar coordinates at the vertex one gets `d_theta I_f = int f(tau e + r e') r dr`. Both derivatives are continuous, so `I_f in C^1`.
With `f = 1`: the area `S` has `S_tau = -l`, `S_theta = l m`. The implicit function theorem gives `t_s = -1/l`, `t_theta = m`.
Let `P = int_{cap} <y,e>`, `Q = int_{cap} <y,e'>`. Then `P_tau = -tau l`, `P_theta = Q + tau l m`, `Q_tau = -l m`, `Q_theta = -P + int r^2 dr`. So `Phi_s = (-t l)(-1/l) = t`, `Phi_theta = -t l m + Q + t l m = Q`, and `Phi_{theta theta} = -l m^2 - Phi + int r^2 dr = -Phi + int (r-m)^2 dr = -Phi + l^3/12`. QED

Hence `Phi_ss = -1/l` and `12 (Phi + Phi_{theta theta})(-Phi_ss)^3 = 1`. Also `h_{B_s} in C^2` with radius of curvature `l^3/(12 s) > 0`.

**Regularity of K.** If `B_delta(K) = lambda K + a`, `lambda != 0`, then `h_K in C^2` and `R_K = h_K + h_K'' > 0`. So `x(theta) = h_K e + h_K' e'` satisfies `x' = R_K e'`, and the boundary of `K` is a `C^2` curve with positive curvature.
A line that meets `int K` cuts the boundary transversally. So `r_-, r_+` are `C^2` functions of `(tau,theta)`, then `S in C^3`, `t in C^3`, `l in C^2` in `(s,theta)`. From now on `K` has this regularity.

**Reduction to `delta <= A/2`.** `K` is the union of `C_delta(e)` and `C_{A-delta}(-e)`. With the centroid `c` of `K`: `delta g_delta(e) + (A-delta) g_{A-delta}(-e) = A c`. So

`(A-s) B_{A-s}(K) = A c - s B_s(K)` for all `0 < s < A`.  (1)

If `B_delta(K) = lambda K + a`, then `B_{A-delta}(K) = lambda' K + a'` with `lambda' = -delta lambda/(A-delta) != 0`. So we may assume `0 < delta <= A/2`, with `lambda` of any sign.

## 2. Three functions of s

`a(s) = <<Phi,Phi>> = s^2 |B_s| > 0`, `F(s) = <<Phi_s,Phi_s>> = <<t,t>>`, `J(s) = int l^2 dtheta`.

**Lemma 2.** `F + J/8 = A` for all `s in (0,A)`.

*Proof.* `Phi_s + Phi_{s theta theta} = l^2 l_s/4`. So `F' = 2 <<Phi_ss,Phi_s>> = int (-1/l)(l^2 l_s/4) dtheta = -(1/8) J'`. So `F + J/8` is constant. For `s -> 0` the caps shrink to the points `x(theta)` uniformly, so `l -> 0`, `t -> h_K`, `t_theta = m -> <x,e'> = h_K'` uniformly. Hence `F -> <<h_K,h_K>> = A` and `J -> 0`. QED

**Lemma 3.** `a' = 2 <<Phi,Phi_s>>` and `a'' = 2A - J/3`.

*Proof.* `<<Phi,Phi_ss>> = (1/2) int (-1/l)(l^3/12) dtheta = -J/24`. So `a'' = 2F - J/12 = 2A - J/4 - J/12`. QED

**Lemma 4 (Minkowski).** `D(s) := <<Phi,Phi_s>>^2 - <<Phi,Phi>> <<Phi_s,Phi_s>> >= 0`. If `D(s) = 0`, then `Phi_s = c Phi + <z,e>` for this `s`, with a number `c` and a vector `z`.

*Proof.* `Phi(s,.)` is the support function of `s B_s`, and `Phi + Phi_{theta theta} > 0`. For small `eps > 0` also `Phi + eps Phi_s` is the support function of a convex body with interior points. Minkowski's inequality for two planar convex bodies with interior points is `V(M,N)^2 >= |M| |N|`, with equality only for homothetic `M, N`.
Apply it to `Phi` and `Phi + eps Phi_s`. With `p = <<Phi,Phi_s>>`: `(a + eps p)^2 >= a (a + 2 eps p + eps^2 F)`, that is `p^2 >= a F`. Equality means that the two bodies are homothetic, which is the stated form. QED

**Lemma 5.** `a' > 0` on `(0,A/2)`.

*Proof.* By (1), `a(A-s) = a(s)`, so `a'(A/2) = 0`. Let `a'(s_1) = 0`, `0 < s_1 < A`. Then `<<Phi,Phi_s>> = 0`, and Lemma 4 gives `F(s_1) <= 0`. By Lemma 2, `J >= 8A`, so `a''(s_1) <= 2A - 8A/3 < 0`. So every critical point of `a` is a strict local maximum. Between two of them there would be a local minimum, which is a critical point. So `A/2` is the only critical point. Since `a > 0` and `a(0+) = 0`, `a' > 0` on `(0,A/2)`. QED

## 3. The monotone quantity

`G(s) := ( a'^2/2 - 2 A a ) / a^{4/3}`.

**Lemma 6.** `G = 2 D a^{-4/3} - J a^{-1/3}/4`, and `G' = -(8/3) a' D a^{-7/3}`. So `G` is non-increasing on `(0,A/2]`.

*Proof.* `a'^2/2 = 2 <<Phi,Phi_s>>^2 = 2D + 2aF = 2D + 2aA - aJ/4`. This is the first formula. By Lemma 3,
`G' = a' (a'' - 2A) a^{-4/3} - (4/3) a' (2D - aJ/4) a^{-7/3} = a' a^{-7/3} ( -aJ/3 - 8D/3 + aJ/3 )`. QED

**Lemma 7.** `J(s) a(s)^{-1/3} = 12^{2/3} Omega(B_s) |B_s|^{-1/3}`, and `G(0+) = -(1/4) 12^{2/3} Omega(K) |K|^{-1/3}`.

*Proof.* `l^3/12 = s R_{B_s}`, so `J = (12 s)^{2/3} Omega(B_s)`; and `a = s^2 |B_s|`. This is the first formula.
Limit: `<x(theta+u) - x(theta), e'> = int_0^u R_K(theta+v) cos v dv` and `h_K(theta) - <x(theta+u),e> = int_0^u R_K(theta+v) sin v dv`. `R_K` is continuous and positive. So for depth `H -> 0`, uniformly in `theta`: `l = 2 (2 R_K H)^{1/2} (1+o(1))`, and by integration in `H`, `s = (4/3)(2 R_K)^{1/2} H^{3/2} (1+o(1))`. So `l^3/(12 s) -> R_K` uniformly, and `J = k s^{2/3} (1+o(1))` with `k = 12^{2/3} Omega(K)`.
Also `a = (1/24) int Phi l^3 -> 0` and `a' = (1/12) int t l^3 -> 0`. Integrate `a'' = 2A - J/3`:
`a' = 2As - (1/5) k s^{5/3} + o(s^{5/3})`, `a = A s^2 - (3/40) k s^{8/3} + o(s^{8/3})`.
So `a'^2/2 - 2Aa = (-2/5 + 3/20) A k s^{8/3} + o(s^{8/3}) = -(1/4) A k s^{8/3} + o(s^{8/3})`. Divide by `a^{4/3} = A^{4/3} s^{8/3}(1+o(1))`. QED

## 4. End of the proof

Let `0 < delta <= A/2` and `B_delta(K) = lambda K + a_0`. By Lemmas 6 and 7 and the invariance of `Omega/|.|^{1/3}`,

`G(delta) = 2 D(delta) a(delta)^{-4/3} - (1/4) 12^{2/3} Omega(B_delta)|B_delta|^{-1/3} = 2 D(delta) a(delta)^{-4/3} + G(0+) >= G(0+)`.

But `G` is non-increasing on `(0,delta]`. So `G` is constant there, and `a' D = 0`. By Lemma 5, `D = 0` on `(0,delta)`.

**D = 0 gives an ellipse.** By Lemma 4, `Phi_s = c(s) Phi + <z(s),e>` on `(0,delta)`. Pairing with `Phi` gives `c = a'/(2a)`. So `z(s)` is continuous, and `d_s ( Phi a^{-1/2} ) = <z,e> a^{-1/2}`. Fix `s_0 in (0,delta)` and put `H = Phi(s_0,.) a(s_0)^{-1/2}`, `b = a^{1/2}`. Then

`Phi(s,theta) = b(s) ( H(theta) + <Z(s),e(theta)> )` for `0 < s <= delta` (at `s = delta` by continuity).  (2)

`Z` is `C^2` on `(0,delta)`, since `Phi` and `b` are `C^2` in `s`. Fix `s in (0,delta)`. Put `q = -b''(s)`, `Y = -(bZ)''(s)`. Then `-Phi_ss = 1/l` and `Phi + Phi_{theta theta} = l^3/12` say

`q H + <Y,e> = 1/l > 0`,  `b (H + H'') = l^3/12`.

Integrate the first equation over `theta`. `int H dtheta` is the perimeter of a convex body, so it is positive. So `q > 0`. Put `f = H + <Y,e>/q`. Then `f = 1/(q l) > 0` and `f^3 (f + f'') = 1/(12 b q^3) =: kappa > 0`, a constant.
Multiply `f'' + f = kappa f^{-3}` by `2f'` and integrate: `f'^2 + f^2 + kappa f^{-2} = 2E`. So `(f^2)'' = 2 f'^2 + 2 f f'' = 4E - 4 f^2`. Hence `f^2 = E + alpha cos 2theta + beta sin 2theta = <Q e,e>` with a symmetric matrix `Q`, positive definite since `f > 0`.
So `f = <Qe,e>^{1/2}` is the support function of the ellipse `Q^{1/2}(unit disc)`. By (2) with `s = delta`, `B_delta(K)` is homothetic to this ellipse. So `K = lambda^{-1}(B_delta(K) - a_0)` is an ellipse. **QED**

## 5. Remarks

1. The homothety was used only for the regularity of `K` and for `Omega(B_delta)^3/|B_delta| = Omega(K)^3/|K|`. Both hold if `B_delta(K) = T K + a_0` with an invertible linear `T`. So the same proof shows: if `B_delta(K)` is an affine image of `K` for one `delta`, then `K` is an ellipse.
2. The centre of the homothety, the centroid and the Santalo point play no role. The affine isoperimetric inequality is not used.
3. The only imported theorem is Minkowski's inequality `V(M,N)^2 >= |M||N|` for planar convex bodies with interior points, with its equality case (textbook theorem; quoted from memory, no source was opened).
4. Disc check: `s = phi - sin phi cos phi`, `t = cos phi`, `l = 2 sin phi`, `Phi = (2/3) sin^3 phi`, `a = (4 pi/9) sin^6 phi`, `D = 0`, `G` constant.
5. Numerical test (`code_blind_C/test_identities.py`), body `h = 1 + 0.06 cos 3theta`, ten values `s/|K|` from 0.02 to 0.6: Lemma 2 holds up to `2e-8`, Lemma 3 up to `2e-5`, and the difference quotient of `G` agrees with Lemma 6 (at `s/|K| = 0.1`: `-3.48644e-2` and `-3.48643e-2`). `G` decreases from the predicted `G(0+) = -5.5729` to `-5.6128` at `|K|/2`.
   Second body (modes 1 to 5, no symmetry): Lemma 2 up to `2e-7`, Lemma 3 up to `1e-4`, `G'` agrees within 2.5 percent (coarser grid error), `G` decreases from the predicted `-5.3418` to `-5.5898`. The third body in the script (mode 3, nearly triangular) was not finished within the time limit, so it is not tested. The proof does not use the tests.

## 6. What was opened

- `/tmp/work/RULES_BLIND.md`
- `targets/buoyancy-homothety-planar/blind_statements_C.md`
- no other file of the project, no third-party literature, no forbidden text seen.

The report was written after 18:20 Pacific, 21 December 2026. There was no earlier version on disk.
