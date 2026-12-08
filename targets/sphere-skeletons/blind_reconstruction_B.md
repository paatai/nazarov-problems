# Blind reconstruction B (level 1) — target sphere-skeletons, N = 3, claims K1–K5

**Status line (2026-12-07, final of this session).** Level 1 (statements only). Read: `targets/ROLES.md`, `blind_statements_B.md`,
`NOTE.md` §§1–3, `paper/sphere-skeletons/main.tex`. No forbidden file was opened (no constructor, audit, other blind file or their code).
Verdicts: **K1 VALID; K2 VALID WITH FIXES; K3 split (first assertion VALID, dumbbell exclusion INCONCLUSIVE ⇒ K3 as a whole
INCONCLUSIVE); K4 INCONCLUSIVE (proved for the one-maximum region; the two-maxima region reduces to one missing lemma); K5 VALID
(in the explicit version stated in §5).** Code: `code_blindB/` (single-threaded, evidence only).

## Verdict table

| claim | verdict | key idea |
|---|---|---|
| K1(a) | VALID | `R = −1/h`; `2∂_zU = N(1+z̄h)/((z−h)(1+|z|²))`; length via chordal distances to `h` and to `−h`, direction via the rotation `T(u)=(u−z)/(1+z̄u)`, `T'(z)>0`. |
| K1(b) | VALID | `h` has degree 2, fixed points exactly `a_1,a_2,a_3`, all with multiplier `1−N=−2`; a degree-2 map with fixed points `1,ω,ω²` and multipliers `−2` is `1/w²` (direct computation). |
| K2 | VALID WITH FIXES | critical ⇔ `h_0(w)=σ_c(w)` (`σ_c` = antipodal map of the round metric centred at `c`) ⇔ `c∈γ_w`. Fold point: in the Klein model `c*(w)=(kW+W')/(1+k)`, `k=2|w|(1+|w|²)/(1+|w|⁴)`. **Fix:** for `w∈{0,∞}` there is no fold point (`γ_0=γ_∞` is the axis and `w` is a maximum for every `c` on it). |
| K3, first part | VALID (for every Morse–Smale configuration, not only a.e.) | `M=1` ⇒ one vertex, two loops, three faces ⇒ figure-eight (paper's rotation-system argument). |
| K3, dumbbell | INCONCLUSIVE | no proof found; numerics: 2 500 two-maxima samples (biased to near-collisions) and 2 000 uniform samples gave only maps (1),(2). |
| K4 | INCONCLUSIVE | **proved** for open sets with one maximum (connectedness of the one-maximum part of each chamber via a properly embedded fold disc + analytic propagation + the Morse–Smale anchor `{t,−t,∞}`, `t²>2/3`). In the two-maxima region `Ω` the propagation can break at double connections `a→x→b`; the smallest missing lemma is stated in §4.3. |
| K5 | VALID (version of §5) | Klein model: geodesics are chords, the four mirror planes are linear, multiplier of `w` at `c(w,ν)` equals `2ν`. In the open chamber: one maximum in tile I0, one saddle in O2, one in O5, and 0 or 2 further critical points, all in O0. `Ω∩K ≅ {(w,ν): w∈O0, |w|/(1+|w|²)<ν<1/2}`; `Ω` open, connected, all critical points nondegenerate on `Ω`. |

Flags (statements false or imprecise as written, with corrections):
1. **K2** is false as written for `w ∈ {0, ∞}`: there `γ_w` is the geodesic from `0` to `∞` and `w` is a (superattracting, nondegenerate) maximum for
   *every* `c ∈ γ_w`; there is no fold point. For all other `w ∉ {1, ω, ω²}` the fold point exists, is unique, and is given by (2.3) below.
2. **K3**: the inclusion `𝒯₃ ⊆ {(1),(2),(3),(5),(6)}` rests on the dumbbell exclusion, which I could not reconstruct. The first assertion needs no
   "almost every": it holds for every Morse–Smale configuration.
3. **K4 / symmetric anchors**: isosceles configurations of one of the two inequivalent isosceles types (§4.4) with one maximum are **never**
   Morse–Smale: both saddles lie on the mirror circle and the arc between them is a saddle connection (proved in §4.4, checked numerically).
   This is a 2-dimensional family, so it does not contradict K4, but any proof of K4 that uses "symmetric configurations are Morse–Smale" as an
   anchor must use the other isosceles type or the collinear family `{t,−t,∞}`.
4. Numbering of the six maps (paper, Fig. 1): (1) figure-eight, (2) theta, (3) digon with a loop, (4) dumbbell, (5) figure-eight with a pendant edge
   in the face bounded by both loops, (6) pendant edge in a face bounded by one loop. Used consistently below.

---

## 0. Conventions

Charts are stereographic charts composed with rotations, so changes of chart are elements of `PSU(2)`. `σ(z) = −1/z̄` is the antipodal map.
`U = Σ log|x − a_i|`, `X = −∇_S U`. In a chart, `U = log|p| − (N/2)log(1+|z|²) + C` and `2∂_zU = p'/p − N z̄/(1+|z|²)` (paper, Lemma 2.1(a));
this holds whether or not `∞ ∈ A` (then `deg p = N−1`). `h(z) = z − Np/p'`. Results of the paper used below (all re-derivable from its text):
`R = p'/(Np − zp')`, `f = \bar R`, critical points = fixed points of `f` (Lemma 5.1); a nondegenerate critical point is a maximum iff `|R'|<1`,
a saddle iff `|R'|>1`, degenerate iff `|R'|=1`, with `det Hess = φ_0²(1−|R'|²)` (Lemma 5.2); `Δ_S U = −N/2` off `A` (Lemma 2.1(b)).
Paper numbering: Prop. 1.5 = nondegeneracy a.e., Prop. 1.6 = realisation principle (Morse–Smale is open), Thm 1.8 = small `N`, Thm 1.9 = families,
Lemma 2.3 = arrival at `A`, Conj. 3.1 = Conjecture P, Cor. 3.2 = conditional corollary, Remark 5.6 = general bounds, Lemma 6.1 = symmetries,
Lemma 6.2 = arcs, Conj. 9.1 = Conjecture C, Figure 1 = the six maps.

---

## 1. K1

### 1.1 K1(a) — proof
Fix a chart with `x = z ∈ ℂ`, `z ∉ A`. Since `z − h = Np/p'`, we have `p'/p = N/(z − h)` (if `p'(z) = 0` read `h = ∞`), so
```
2∂_zU = N/(z−h) − N z̄/(1+|z|²) = N (1 + z̄ h) / ((z − h)(1 + |z|²)).                     (1.1)
```
The Euclidean gradient is `∇U = \overline{2∂_zU}`, and `∇_S U = λ^{−2}∇U` with `λ = 2/(1+|z|²)`. Hence, as a complex number in the chart,
```
X(z) = −∇_S U = (N/4)(1 + |z|²)(1 + z h̄)/(h̄ − z̄).                                       (1.2)
```
*Length.* The spherical length is `λ|X| = (N/2)|1 + z h̄|/|z − h|`. With `y = h(x)` and `d = d(x,y)`: `|x − y| = 2|z−h|/√((1+|z|²)(1+|h|²)) = 2 sin(d/2)`
and `|x − (−y)| = 2|z + 1/h̄|/√((1+|z|²)(1+|h|^{−2})) = 2|1 + z h̄|/√((1+|z|²)(1+|h|²)) = 2cos(d/2)`. So `λ|X| = (N/2)cot(d/2)`.

*Direction.* `T(u) = (u − z)/(1 + z̄u)` is a rotation (matrix `[[1,−z],[z̄,1]]/√(1+|z|²) ∈ SU(2)`), `T(z) = 0` and `T'(z) = 1/(1+|z|²) > 0`, so `T` maps
directions at `z` to the same directions at `0`. Geodesics through `0` are lines, and for `0 ≠ v ≠ ∞` the shorter arc from `0` to `v` is the segment
`[0, v]` (length `2arctan|v| < π`), with initial direction `v/|v|`. Here `v = T(h) = (h − z)/(1 + z̄h)`, whose argument is
`arg(h − z) + arg(1 + z h̄)`, which by (1.2) is the argument of `X(z)`. So `X(x) = (N/2)cot(d/2) e(x → h(x))` whenever `h(x) ∉ {x, −x}`; if `h = ∞`
the same follows from (1.2) by continuity (`X = (N/4)(1+|z|²)z`).

*Consequences.* By (1.1), for `z ∉ A`, `z` is critical iff `1 + z̄h = 0` iff `h(z) = −1/z̄ = σ(z)` (if `h(z) = ∞` this means `z = 0`, and indeed then
`2∂_zU(0) = 0`). `h(z) = z` iff `p(z) = 0` (roots of `p` are simple). At `z = ∞ ∉ A`: `h(z) = −c_{N−1}/N + O(1/z)` (with `p = Σ c_kz^k`), finite, so
`h(∞) ≠ ∞`; if `∞ ∈ A`, `h(z) = −z/(N−1) + O(1)` so `h(∞) = ∞`. Hence `h(x) = x` iff `x ∈ A`.

*Chart independence.* For `x` with `X(x) ≠ 0`, the formula determines `h(x)` (direction and distance `d ∈ (0,π)`); for critical `x`, `h(x) = −x`. So the
maps `h` of two charts agree off a finite set, hence everywhere (both are rational). Thus `h_{ρA} = ρ h_A ρ^{−1}` for rotations `ρ`, and `h` is a
well-defined self-map of `S²`. Also `R = p'/(Np − zp') = p'/(−h p') = −1/h`, so `f = σ ∘ h`.

### 1.2 K1(b) — proof
`N = 3`. By §1.1 `h` is intrinsic, so after a rotation `∞ ∉ A`. Then `h = (zp' − 3p)/p'`; the numerator has degree ≤ 2 (the `z³` terms cancel),
`deg p' = 2`, and numerator and denominator have no common zero (it would be a multiple root of `p`). So `deg h = 2`. Its fixed points are exactly
`a_1, a_2, a_3` (not `∞`, as `h(∞)` is the centroid, finite), with multiplier
`h' = 1 − N + Npp''/p'² = −2` at each `a_k`. Let `φ` be the Möbius map with `φ(ω^{k−1}) = a_k` (unique), and `g = φ^{−1}hφ`: degree 2, fixed points
exactly `1, ω, ω²` (so not `∞`), multipliers `−2`. Write `g(w) = w + (P − wQ)/Q`; `P − wQ` has degree exactly 3 (else `∞` is fixed) and vanishes at
the cube roots of unity, so `P − wQ = c(w³ − 1)`, `c ≠ 0`, and `Q` has degree ≤ 2. `g'(ζ) = 1 + 3cζ²/Q(ζ) = −2` gives `Q(ζ) = −cζ²` at three points,
so `Q = −cw²` and `g(w) = w − (w³ − 1)/w² = 1/w²`. ∎ (Chart: any; by §1.1 `h` is intrinsic.)

---

## 2. K2

### 2.1 Identification
`PSL(2,ℂ)` acts simply transitively on ordered triples of distinct points, so `A ↦ φ_A` is a bijection; `φ_{ρA} = ρφ_A` for rotations. Let `o ∈ H³` be the
point fixed by `PSU(2)` (centre of the ball). Then `[A] ↦ c = φ_A^{−1}(o)` is a bijection from labelled configurations modulo rotations onto `H³`
(well defined since `(ρφ)^{−1}o = φ^{−1}o`; injective since `φ_2φ_1^{−1}` fixing `o` lies in `PSU(2)`; onto by transitivity). For `c ∈ H³` let `g_c = φ^*g_round`
(the round metric "centred at `c`") and `σ_c = φ^{−1}σφ` its antipodal map: `σ_c(w)` is the other endpoint of the geodesic from `w` through `c`
(true for `c = o`, transported by the isometry `φ^{−1}`). Explicit model used in the code: upper half-space, `o = (0,1)`, `c = (z_c, t)`,
`a_k = (ζ_k − z_c)/t`, `σ_c(w) = z_c − t²/\overline{(w − z_c)}`.

### 2.2 Critical points
For `w ∉ {1,ω,ω²}` put `x = φ(w) ∉ A`. By K1, `x` is critical iff `h(x) = σ(x)` iff `h_0(w) = σ_c(w)` iff the geodesic from `w` through `c` ends at
`h_0(w)` iff `c ∈ γ_w` (`w ≠ h_0(w)` since `w` is not a cube root of unity). ∎

### 2.3 Fold point (explicit)
`f = σ∘h`; at a fixed point the conformal factor of `df` (which is `|R'|`) is chart-independent; in `w`-coordinates, with the metric `g_c` for which
`σ_c` is an isometry, it equals the `g_c`-spherical derivative of `h_0` at `w`:
```
|R'| = ‖dh_0(w)‖_{g_c} = |h_0'(w)| ρ_c(h_0w)/ρ_c(w).                                       (2.1)
```
Klein model of `H³` (ball `B³`, centre `o`; boundary `S² ≅ Ĉ_w` by `W(w) = (2Re w, 2Im w, |w|²−1)/(|w|²+1)`), geodesics = chords. The length
density of `g_c` is `ρ_c(ξ) = ρ_o(ξ)·√(1−|c|²)/(1 − c·ξ)` (the Poincaré-ball factor `(1−|c_P|²)/|ξ−c_P|²` rewritten with `c = 2c_P/(1+|c_P|²)`).
For `c = (1−λ)W + λW'` on the chord from `W = W(w)` to `W' = W(h_0w)`: `1 − c·W = λ(1−W·W')`, `1 − c·W' = (1−λ)(1−W·W')`. With
`‖dh_0(w)‖_{g_o} = |h_0'|(1+|w|²)/(1+|h_0w|²) = k(w) := 2r(1+r²)/(1+r⁴)` (`r = |w|`), (2.1) gives
```
|R'| = k(w) · λ/(1 − λ).                                                                    (2.2)
```
This increases strictly from `0` (`c → w`) to `∞` (`c → h_0(w)`). Hence for `w ∉ {0, ∞, 1, ω, ω²}` the unique fold point is
```
c*(w) = (k(w) W + W') / (1 + k(w))      (Klein coordinates),                                (2.3)
```
`w` is a nondegenerate maximum for `c` strictly between `w` and `c*(w)`, a nondegenerate saddle strictly between `c*(w)` and `h_0(w)`, degenerate at `c*(w)`.
(Upper half-space form, checked to 4e-13: `|R'| = (2/|w|³)·|c − w|²/|c − h_0(w)|²`.) For `w ∈ {0, ∞}`: `h_0' = 0` resp. `∞` is superattracting,
`|R'| = 0` on all of `γ_0 = γ_∞`: no fold — **the fix**. ∎

---

## 3. Two lemmas used for K3–K5

**(B1) Count.** Every `c` has at most 5 critical points (fixed points of `F_c = σ_c∘h_0` are fixed points of the degree-4 rational map `F_c∘F_c ≠ id`).
The sum of the Poincaré–Hopf indices of the critical points is `2 − N = −1` (zeros of the paper's field `Y_A`: `N` sinks of index `+1` plus the critical
points). A nondegenerate maximum has index `+1`, a nondegenerate saddle `−1`; an isolated local maximum has index `+1`; a critical point of index `+1`
has `|R'| ≤ 1` (if `|R'| > 1` it is a nondegenerate saddle).

**(B2) At most two points with `|R'| ≤ 1`.** For every configuration of 3 points at most `2N − 4 = 2` critical points satisfy `|R'| ≤ 1`.
*Cited:* Luce–Sète–Liesen, CMFT 15 (2015), Thm 1.1 (for rational `r` of degree `n ≥ 2`, `r(z) − z̄` has at most `2(n−1)` zeros with `|r'| ≤ 1`), applied to
`r = R` (`n = 2`) after a rotation making `∞` neither a point of `A` nor critical (as in the paper's Remark 5.6(a)); equivalently Khavinson–Neumann,
PAMS 2006, Prop. 1. *Self-contained sketch:* each fixed point with `|R'| < 1` (attracting) or `|R'| = 1` (multiplier `|R'|² = 1` for `F∘F`, parabolic) has
an immediate (attracting or parabolic) basin for `F∘F` containing a critical point of `F∘F` (Milnor, 3rd ed., Thm 8.6; and the parabolic analogue in
§10, Thm 10.15 as I recall the numbering); `F` maps the union of these basins of a fixed point into itself; the critical points of `F∘F` are the points
`ζ` with `ζ ∈ {0,∞}` or `F(ζ) ∈ {0,∞}` (`0,∞` = critical points of `h_0`), so each such fixed point captures one of the two points `0, ∞`.

**(B3) Two local maxima ⇒ everything nondegenerate.** If `c` has two local maxima `m_1 ≠ m_2`, all critical points are nondegenerate (`M = 2`, `S = 3`).
*Proof.* Local maxima have `det Hess ≥ 0`, i.e. `|R'| ≤ 1`; by (B2) all other critical points have `|R'| > 1`. Suppose `m_1` degenerate (`|R'| = 1`); then
`m_1 ∉ {0,∞}` (those have `|R'| = 0`), so by §2.3 moving `c` along `γ_{m_1}` slightly past `c*(m_1)` keeps `m_1` critical and makes it a nondegenerate saddle
(index `−1`). On a small disc around `m_1` the index sum stays `+1` (isolated local maximum), so it contains further critical points of index sum `+2`, hence
≥ 2 of index `+1`, i.e. ≥ 2 points with `|R'| ≤ 1`; near `m_2` there is still at least one (index sum `+1`). Three points with `|R'| ≤ 1` contradict (B2). ∎

---

## 4. K4 (and the facts it needs from §5)

Throughout, `K` is the open chamber of §5 and `𝒢` the open full-measure set of parameters with all critical points nondegenerate (Prop. 1.5 of the
paper; open since nondegenerate critical points persist and the number of critical points is at most 5). `𝒢 = Ω ⊔ 𝒢_1` with `Ω = {M = 2}`, `𝒢_1 = {M = 1}`, both open.

### 4.1 Propagation lemma (no chains)
Let `V` be a connected open subset of `𝒢` on which there are exactly two saddles. Let `C' ⊂ V` be the set with a saddle connection. Then `C'` has empty
interior or `C' = V`. *Proof.* `C'` is closed in `V`: if at a limit `c` all four descending separatrices reach `A`, this persists nearby (reaching a point
of `A` is open: Lemma 2.3 of the paper), so some descending separatrix converges to a saddle — the other one. Near `c_0 ∈ C'`, a connection can only use a
branch pair that connects at `c_0` (a branch reaching `A` keeps doing so; a branch entering `s'` along `σ_j` stays close to `σ_j`), and for each such pair
the paper's construction (proof of Cor. 3.2: flow box, transversal, analytic dependence of local invariant manifolds, Cabré–Fontich–de la Llave) gives a
real-analytic `Δ` on a connected neighbourhood with `{connection} = {Δ = 0}`. So `C'` is locally a finite union of analytic zero sets; if `int C' ≠ ∅`,
any `c_0 ∈ V ∩ \overline{int C'}` lies in `C'` and one of its finitely many local `Δ`'s vanishes on an open set, hence identically: `c_0 ∈ int C'`. So
`int C'` is open and closed in `V`. ∎

### 4.2 K4 on the one-maximum region — proof
(i) By §5, `𝒢 ∩ K = K ∖ F_0`, where `F_0 = c*(O0)` and `c*: O0 → K` is continuous, injective (two degenerate points `w_1 ≠ w_2 ∈ O0` at one `c`, plus the
maximum in I0, would be three points with `|R'| ≤ 1`, contradicting (B2)) and proper (as `w → ∂O0`, `c*(w)` tends to a wall of `K`: `ℓ_1 = 0` for `θ → 0`,
`ℓ_2 = 0` for `θ → π/3`, `ℓ_3 = 0` for `r → 1`, and `c* → W(0)` for `w → ∞`; see (5.1)). So `F_0` is a properly embedded topological plane in the open
convex set `K ≅ ℝ³`; its one-point compactification is an embedded `S²` in `S³`, and by Alexander duality `K ∖ F_0` has exactly two components.
(ii) `Ω ∩ K` is connected (§5) and closed in `K ∖ F_0`: if `c_n ∈ Ω ∩ K → c ∈ K ∖ F_0`, the O0-maxima `w_n` (with `|R'(w_n)| = 2ν_n < 1`) accumulate at a
critical point `w` of `c` in `\bar{O0}`; `w` is not on a mirror circle (§5(a); this includes `w = ∞`), so `w ∈ O0` and `|R'(w)| ≤ 1`; `|R'(w)| = 1` would mean
`c = c*(w) ∈ F_0`; so `w` is a nondegenerate maximum and `c ∈ Ω`. Hence `Ω ∩ K` is one component and `𝒢_1 ∩ K` is the other, so
**`𝒢_1 ∩ K` is connected**. On it the two saddles (in O2 and O5) are globally labelled.
(iii) Anchor: for `A_t = {t, −t, ∞}`, `t² > 2/3`, the paper (proof of Thm 1.8(c), §6) shows: one maximum, two saddles, all nondegenerate, separatrices
determined by the mirror circles (Lemmas 6.1(c), 6.2), Morse–Smale, figure-eight. Morse–Smale configurations form an open set (Prop. 1.6). Some relabelling /
reflection of `A_t` (the order-12 group acts transitively on chambers) lies in `\bar K`, so `𝒢_1 ∩ K` contains a nonempty open set of Morse–Smale parameters.
(iv) If a saddle connection persisted on an open `W ⊂ 𝒢_1`, then `W` meets some chamber `gK`; by symmetry `W ∩ K ≠ ∅`; by 4.1 the connection would hold on
all of `𝒢_1 ∩ K`, contradicting (iii). ∎ **So Conjecture P holds on open sets of one-maximum configurations.**

### 4.3 The two-maxima region: where the argument stops (smallest missing lemma)
`Ω` is connected (§5) and contains Morse–Smale parameters (equilateral triangles, the dipole `D_3` of Thm 1.9(a), §7.1). With three saddles, 4.1 fails as
stated: the
boundary inside `Ω` of a region `W*` where a connection `a → b` persists can consist of parameters with a *double* connection `a → x → b`
(`U(s_a) > U(s_x) > U(s_b)`), across which `δ(s_a)` switches to the other descending branch of `s_x`. Everything else in 4.1 goes through.
**Missing lemma (L-P2).** *There is no real-analytic hypersurface `H ⊂ Ω` along which a double connection `a → x → b` holds and on one side of which
`a → b` persists.* Evidence for: along a curve `c(ε)` crossing `H` transversally with `Δ_{ax}(c(ε)) = ε`, persistence would force the analytic function
`Δ_{xb}(c(ε))` to equal `−T(ε)·D(ε)` for `ε > 0`, where `D` is the Dulac map of `s_x`, `D(ε) = c ε^{ρ}(1+o(1))`, `c > 0`, with
`ρ = λ_+/(λ_+ + 3/2) ∈ (0,1)` (the Hessian at a saddle has eigenvalues `λ_+ > 0 > λ_−`, `λ_+ + λ_− = −3/2`); a non-integer power cannot equal an
analytic function, so (L-P2) holds at every point of `H` where `dΔ_{ax} ≠ 0`. Missing: points where `Δ_{ax}` vanishes to higher order along `H`, and a
clean statement of the Dulac asymptotics used. Evidence numerically: no saddle connection was ever met in 2 589 two-maxima samples (all theta graphs).

### 4.4 Saddle connections on an isosceles wall (proved)
Let `c` lie on the open face `{arg z_c = 0}` of `K` (in upper half-space; the reflection `w ↦ w̄` fixes `1` and swaps `ω, ω²`: isosceles with apex `a_1`),
with `M = 1` and all critical points nondegenerate. Approach `c` from `K`: the saddles `s_2 ∈ O2`, `s_5 ∈ O5` converge to saddles of `c` in `\bar{O2}`,
`\bar{O5}`. The critical set of `c` is `w ↦ w̄`-invariant; if the limit of `s_2` were off `ℝ`, it and its mirror image (in `\bar{O3}`) and the limit of `s_5`
would be three saddles (the closures meet only at `∞`, not critical as `z_c ≠ 0`). So both saddles lie on `ℝ̂`, in `(−∞,−1)` and `(1,∞)`, and the maximum on
`(0,1)` (it is unique, hence fixed by the reflection). The arc of `ℝ̂` from one saddle through `∞` to the other contains no critical point and no point
of `A`, so (paper, Lemma 6.1(c)) it is one gradient curve joining two saddles: **a saddle connection**. Numerically (`code_blindB/isosceles.py`, `c = (0.5, 0.5)`): saddles at `w = 1.8019`
(`U = 0.2347`) and `w = −1.2470` (`U = −1.0603`); the descending separatrix of the higher one enters the lower one. On the other vertical face
(`arg z_c = π/3`, reflection `w ↦ ωw̄` swapping O2 and O5) the two saddles are a mirror pair, at equal height, so there is no saddle connection: with
`M = 1` these configurations are Morse–Smale.

---

## 5. K5 — statement proved and proof

**Setting.** `G` = group of the 12 (anti-)Möbius maps commuting with `h_0` and preserving `{1,ω,ω²}`: generated by `w ↦ ωw`, `w ↦ 1/w`, `w ↦ 1/w̄`
(`≅ S_3 × ℤ_2`); it acts on `H³` by isometries (relabelling and mirror image of configurations) and in the Klein model by orthogonal maps (`D_{3h}`). Its
four reflections fix the **mirror circles** `ℝ̂`, `e^{iπ/3}ℝ̂`, `e^{2iπ/3}ℝ̂`, `{|w|=1}` (mirror planes: `X_2 = 0`, two other vertical planes, `X_3 = 0`).
They cut `Ĉ` into 12 triangles `I_j = {|w|<1, jπ/3 < arg w < (j+1)π/3}`, `O_j = {|w| > 1, same}`. Chamber
`K = {X : ℓ_1 = X_2 > 0, ℓ_2 = (√3/2)X_1 − (1/2)X_2 > 0, ℓ_3 = −X_3 > 0}` (upper half-space: `0 < arg z_c < π/3`, `|c| < 1`).

**Theorem (K5, version proved).** For every `c ∈ K`:
(a) no critical point lies on a mirror circle (in particular not at `0, ∞`);
(b) exactly one critical point lies in I0, and it is a nondegenerate maximum; exactly one lies in O2 and one in O5, nondegenerate saddles; all other
critical points (at most two) lie in O0; the other eight triangles contain none;
(c) `c ∈ Ω` (two local maxima) iff O0 contains a nondegenerate maximum, and then O0 contains exactly a maximum and a saddle; on `Ω` (everywhere in `H³`)
all critical points are nondegenerate; a degenerate critical point occurs for `c ∈ K` only in O0 and only for `c ∈ F_0 = c*(O0)`;
(d) `Ω ∩ K = {c(w,ν) : w ∈ O0, |w|/(1+|w|²) < ν < 1/2}` (notation (5.1)), homeomorphic to an open 3-ball via `c ↦` (its O0-maximum, `ν`);
(e) `Ω` is open and connected.

*Proof.* (a) If `w` lies on a mirror circle `C` (reflection `τ ∈ G`), then `τh_0(w) = h_0(τw) = h_0(w)`, so both ends of `γ_w` lie on `C` and `γ_w` lies in the
mirror plane, which does not meet `K`.

*Chord coordinates.* For `w = re^{iθ}` let `A = 2r/(1+r²)`, `B = 2r²/(1+r⁴)`, `W = W(w)`, `W' = W(h_0w)` (`h_0w = r^{−2}e^{−2iθ}`). Then
`ℓ_1(W) = A sinθ`, `ℓ_2(W) = A sin(π/3−θ)`, `ℓ_3(W) = (1−r²)/(1+r²)`, `ℓ_1(W') = −B sin2θ`, `ℓ_2(W') = B sin(π/3+2θ)`, `ℓ_3(W') = (r⁴−1)/(r⁴+1)`.
Write points of `γ_w` as
```
c(w,ν) = (1−λ)W + λW',   λ/(1−λ) = μ = νA/B,   ν ∈ (0,∞).                                   (5.1)
```
Since `k = 2B/A`, (2.2) reads **`|R'(w)| = 2ν`** (checked numerically to 1.6e-10): maximum iff `ν < 1/2`. By linearity, `c(w,ν) ∈ K` iff
```
(C1) sinθ(1 − 2ν cosθ) > 0,   (C2) sin(π/3−θ) + ν sin(π/3+2θ) > 0,
(C3) ν < r/(1+r²) if r < 1,   ν > r/(1+r²) if r > 1.
```
*Tile analysis.* `r < 1`: (C3) gives `ν < r/(1+r²) < 1/2`, so **every critical point inside the unit disc is a nondegenerate maximum**. In I1, O1 (C2) fails
(both terms negative); in I3, O3 (C1) fails (`sinθ < 0 < 1 − 2νcosθ`); in I2, O2 (C2) needs `θ ∈ (5π/6, π)` and `ν > sin(π/3+φ)/sin(π/3−2φ) > 1`
(`φ = π−θ ∈ (0,π/6)`); in I4, O4 (C1) needs `ν > 1/(2sinψ) > 1` (`θ = 3π/2+ψ`, `ψ ∈ (0,π/6)`) while (C2) needs `ν < sin(π/6+ψ)/sin(π/3+2ψ) < 1`;
in I5, O5 (C1) needs `ν > 1/(2cosθ) > 1/2`. Hence: I0 only maxima; I1–I5, O1, O3, O4 nothing; O2 and O5 only nondegenerate saddles
(`|R'| = 2ν > 1`); O0: `r/(1+r²) < ν < 1/(2cosθ)`, maximum iff `ν < 1/2`.

*Counts.* The numbers of critical points in I0, O2, O5 are locally constant on `K` (nondegenerate points move continuously and, for `c` in a compact subset
of `K`, stay away from the mirror circles by (a) and compactness), hence constant. At an axis parameter `c_0 = (0,t_0)`, `0 < t_0 < 1`, the critical points
are `0, ∞` (superattracting maxima) and `−t_0^{−2}ζ_k` (saddles, `|R'| = 2`), all nondegenerate; for `c ∈ K` near `c_0` there is exactly one critical point
near each, and by the tile analysis the one near `0` is in I0, near `∞` in O0 (a maximum; O2/O5 carry only saddles), near `−t_0^{−2}` in O2 (O3 excluded),
near `t_0^{−2}e^{5iπ/3}` in O5 (O4 excluded), near `t_0^{−2}e^{iπ/3}` in O0 (O1 excluded). So I0, O2, O5 contain exactly one each for all `c ∈ K`; by (B1)
O0 contains at most two, with index sum `−1 − (1 − 1 − 1) = 0`. This proves (b).

(c) If O0 contains a nondegenerate maximum, `c` has two maxima. Conversely if `c ∈ Ω`, by (B3) all critical points are nondegenerate, and the second maximum
must be in O0 (I0 has one; O2, O5 only saddles); index sum 0 then forces exactly one further point, a saddle. A degenerate point for `c ∈ K` can only be in
O0 at `ν = 1/2`, i.e. `c = c*(w)`. (B3) holds for every `c ∈ H³`.
(d) By (c) and (C1)–(C3) with `ν < 1/2 < 1/(2cosθ)`: `(w,ν) ↦ c(w,ν)` maps `{w ∈ O0, r/(1+r²) < ν < 1/2}` (connected, `r/(1+r²) < 1/2` for `r > 1`)
bijectively onto `Ω ∩ K`, with continuous inverse (the O0-maximum depends continuously on `c`).
(e) Openness: nondegenerate maxima persist. Connectedness: each `g(Ω ∩ K)` is connected by (d); every `c ∈ Ω` has a ball in `Ω` that meets some open chamber;
and `o = (0,1)` (equilateral triangle on a great circle: maxima `0,∞`, saddles `−ζ_k` with `|R'| = 2`) lies in `Ω` and in the closure of all 12 chambers,
so a ball around `o` inside `Ω` meets all of them. ∎

Remark (null set). The localisation (a)–(b) holds on the whole open chamber; the only null set needed is the fold surface `F_0` (and the walls).

---

## 6. K3

*First assertion (VALID).* For any Morse–Smale configuration with `M = 1`, `K_A` has one vertex, `S = M + 1 = 2` loops and 3 disc faces; the only rotation
system of two loops at a vertex with three faces has the two ends of each loop adjacent (the interlaced one has one face): the figure-eight. (This is the
paper's argument; no "almost every" is needed.)

*Dumbbell exclusion (INCONCLUSIVE).* I found no proof. What the structure above gives: in `Ω ∩ K` the maxima are in I0 and O0 and the saddles in O0, O2, O5;
a dumbbell needs a loop at each maximum and an isthmus saddle whose two descending separatrices end at the same point of `A` and form a Jordan curve
separating the maxima; I could not exclude this by barrier or area arguments (the flux identities are consistent: the two sides have areas
`(2/3)(2π + θ_u)` and `(2/3)(2π + θ_v)` with `θ_u + θ_v = 2π`). Note that edge slides through a single saddle connection can turn map (3) into map (4),
so no purely combinatorial obstruction exists. Evidence: `code_blindB/run_types.py` — 2 500 parameters in `Ω` (chamber, `log t` uniform down to `10^{−3}`)
gave only the theta graph; 2 000 uniform configurations gave 1 911 figure-eights and 89 theta graphs; no loop saddle or parallel pair was seen.

---

## 7. Numerics (evidence only; `code_blindB/`)
- `test_core.py`: K1(a) formula, `N = 2,…,5`, 1 200 random points: max relative error 2.1e-13. Critical points from the `w`-picture vs. the direct
  polynomial method (2 000 uniform configurations): agreement to 4e-4 (direct roots unpolished); `(M,S)` = `(1,2)`: 1 908, `(2,3)`: 92. Fold formula 3.8e-13.
- `scan_omega.py`: slices of the chamber; `Ω` = neighbourhood of the axis plus a thin fin along the great-circle hemisphere in the face `arg z_c = 0`.
- `regions.py`: 31 475 random chamber parameters: always `max∈I0, saddles∈O2,O5`, plus `max+saddle∈O0` (2 988 cases); 8 failures of the root finder
  (fewer points found, near `|w| → ∞`), none contradicting §5.
- `klein_check.py`: 3 000 random `(w,ν)`, `w ∈ O0`, `ν ∈ (r/(1+r²), 1/2)`: all give `c ∈ K`, `M = 2`, `|R'(w)| = 2ν` (1.6e-10); 47 random chamber points
  with `M = 2`: all have one maximum in I0 and one in O0.
- `isosceles.py`: §4.4 (connection on the `arg z_c = 0` face; equal-height mirror pair on the `arg z_c = π/3` face).
