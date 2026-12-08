# Blind reconstruction B (level 1, second pass) — independent re-certification of H1

Target: `targets/skeleton-topology/` (N068). Role: blind reconstructor, **level 1**.
Started 2026-12-08 22:28 UTC.

Blindness: I did not read `constructor_B.md`, `audit_hostile_B.md`, any file of `code_B/` other than the data file
`code_B/g125_coeffs.txt`, or the second-pass parts of `AUDIT.md` (I read `AUDIT.md` only up to the heading "Second pass").
Sources used: `targets/ROLES.md`, `NOTE.md` (first pass), first-pass part of `AUDIT.md`, and `paper/skeleton-topology/main.tex`
(definitions of `U_g`, gradient curves, basins, skeleton, patches; Theorem `thm:soft` (S1)–(S4) and its proof;
Proposition `prop:theta-intro` and its proof; Figure 1(d)).

All code is my own (`code_blind_B/`). Interval arithmetic: **my own complex disk (circular) arithmetic in numpy**
(`diskarith.py`): binary64 round-to-nearest centres, radii enlarged by a-priori rounding-error bounds of each operation
(complex add ≤ 2u|result|, complex mul ≤ 3u|x||y| with or without FMA, `abs` within 4u, inverse ≤ 6u; every radius is
further multiplied by 1 + 2⁻⁴⁰ and increased by 1e−300; u = 2⁻⁵³). The final Krawczyk inclusion tests of Part A are done in
`mpmath.iv` (an independent interval library). Exact geometric predicates (convexity, winding numbers) use Python
`fractions.Fraction`. Neither `python-flint`/Arb nor any code of `code_B/` is used.

## 0. Statement to certify (H1)

`g(z) = sum_{k=0}^{199} c_k z^k`, `c_k` = the k-th line of `code_B/g125_coeffs.txt`, read as exact binary64 numbers
(ascending powers: the coefficients decay like `1/sqrt(k!)`). `F = {a, conj(a), b}` with `b ≈ 6.27` real.
Claim: (S1)–(S4) of Theorem `thm:soft` hold for `(g, F)` and the patch `(Γ_g, {B_g(a): a ∈ F})` is equivalent to `Θ`.

(log continues below; sections are appended as the work proceeds)

## 1. Exploration (floating point, not part of the proof) — 22:30–22:50 UTC

`explore*.py` (Newton + RK4 tracing). Numerically the patch is: maxima `m = 2.78687`, `v = 5.05516` (real),
`u, w = 8.09289 ± 1.98323i`; saddles `s2 = 4.76310` (real, edge m–v along the real axis), `s1, s̄1 = 5.29402 ± 0.65976i`
(edges m–v), `s3, s̄3 = 6.15809 ± 0.78569i` (edges m–u, m–w), `s5 = 6.97212` (real, edge u–w). Zeros: `a = 4.46577 + 0.73193i`,
`ā`, `b = 6.27370`. Descending separatrices: s2 → a, ā; s1 → a, b; s̄1 → ā, b; s3 → 6.0909+1.4770i, b; s̄3 → b, 6.0909−1.4770i;
s5 → b, 7.6652. So numerically ∂B(a) = ē(s1) ∪ ē(s2) (2 edges), ∂B(ā) = ē(s̄1) ∪ ē(s2), ∂B(b) = ē(s1) ∪ ē(s̄1) ∪ ē(s3) ∪ ē(s̄3) ∪ ē(s5)
(5 edges): the configuration Θ with m = 2.787 (degree 5 in Γ), v = 5.055 (degree 3).
**Feature to note:** the separatrices from s1 and from s3 that end at m run within ~1e-4 of each other from near s1 all the way
to m (a thin channel of B(b)). This does not obstruct the certificate (see §3: the flow-box chains of different separatrices
may overlap; topology is read off only at points far from all tubes).

## 2. Part A (rigorous): all zeros and critical points in R = [2.5, 8.5] × [−2.4, 2.4] — `cert_crit.py`, 4.2 s

Own disk arithmetic (`diskarith.py`; self-test `test_diskarith.py`: 0 containment failures against 60-digit mpmath at 120
points/disks). Critical points of U_g = zeros of G = g′ − z̄ g. Exclusion on squares: zeros of g by disk Horner; critical
points by the mean value inequality |G(z0)| > ρ(sup|g″ − z̄g′| + sup|g|). Existence/uniqueness: complex Krawczyk for g, real
2×2 Krawczyk for G (final inclusion tests in `mpmath.iv`). Types: centered form for w = L′ on the Krawczyk box.
Subdivision of R: 53,312 squares, all resolved (finest 1.2e-5). Result (`crit_zero_list.txt`):

- zeros of g in R, each simple and alone in its disk: `4.46577 ± 0.73193i` (radius 0.05), `6.09088 ± 1.47701i`, `6.27370`,
  `7.66518` (radius 0.02); (also certified, just outside R: `3.71022 ± 2.57325i`).
- critical points of U_g in R (each alone in its square, nondegenerate):
  maxima `2.786870` (|w| ≤ 0.175), `5.055160` (|w| ∈ [0.053, 0.142]), `8.092893 ± 1.983233i` (|w| ∈ [0.384, 0.390]);
  saddles `4.763096` (|w| ∈ [2.008, 2.094]), `5.294019 ± 0.659764i` ([1.2838, 1.2896]), `5.952950 ± 2.252303i`,
  `6.158094 ± 0.785686i` ([3.368, 3.562]), `6.972121` ([4.159, 4.477]), `8.195400`. The sign of det DG agrees with the type
  at every point (det = |g|²(|w|² − 1)).
- Real critical points in [2.5, 8.5]: exactly 2.78687 (max), 4.76310 (saddle), 5.05516 (max), 6.97212 (saddle),
  8.19540 (saddle) (their squares are centred on ℝ; by the symmetry z ↦ z̄ a square symmetric about ℝ that contains a unique
  critical point contains a real one).

## 3. Parts B–D (rigorous): trapping disks, saddle boxes, flow-box chains — `cert_tubes.py`, 3.9 s

Notation: `Y = ∇U = conj(L) − z` (ascending field), `w = L′`, `w′ = L″ = g‴/g − 3(g″/g)L + 2L³`; `|dY| ≤ (1 + |w|)|dz|`, and
along a segment `z = P + t(Q − P)`: `d²Y/dt² = conj(w′ (Q − P)²)`. Symmetry: `Y(z̄) = conj Y(z)`, so ℝ is invariant and the
conjugate of a gradient curve is a gradient curve; everything certified in the upper half-plane transfers to the lower one.

### Part D: trapping disks at the maxima

For a maximum with Part A square centre `c` and a radius `r_m`: `⟨Y(z), z − c⟩ < 0` on the circle `|z − c| = r_m`, checked on 256
arcs (each arc inside a disk `D(z_k, δ)`, `δ = 1.01·π r_m/256 + 1e−13`; `Y ∈ Y(z_k) + δ(1 + sup|w|)`; the product with
`conj(z − c)` in disk arithmetic). Isolation: the disk lies in R, contains its own Part A square, meets no other square and no
zero disk. Hence the closed disk `D` is forward invariant, contains exactly one critical point and no zero, and every ascending
orbit that enters `D` converges to the maximum (its ω-limit set is a nonempty connected set of critical points in `D`).

| max | centre | r_m | certified upper bound of max ⟨Y, z − c⟩ on the circle |
|---|---|---|---|
| m | 2.786870057810 | 0.04 | −1.381e−3 |
| v | 5.055160334278 | 0.04 | −1.229e−3 |
| u | 8.092892591512 + 1.983233324583i | 0.03 | −5.145e−4 |

(`w = ū`, `D_w = conj D_u`.)

### Part B: saddle boxes (cone conditions)

For a saddle with Part A square centre `s̃` (half-side `ρ_c`): `h_u = e^{−iφ/2}` (float), `φ = arg w(s̃)`; coordinates
`ζ = (z − s̃)/h_u = ξ + iη`. The ascending field in ζ is `F(ζ) = Y(s̃ + h_u ζ)/h_u` with
`DF = [[p − 1, −q], [−q, −(p + 1)]]`, `p + iq = ω := w h_u²/|h_u|²`. `N` = convex hull of the four float points
`s̃ + (±r ± iρ_N) h_u`. `ω` is enclosed on `N` (1600 sub-disks, centred form `w ∈ w(z_k) + δ sup|w′|`):
`Re ω ≥ p_lo`, `|Im ω| ≤ q_max`; `α = p_lo − 1`, `β = p_lo + 1`, `b = c = q_max`.

**Lemma B.** Assume (i) `N` contains no zero of g and no critical point other than s; (ii) `μ(α + β) > μ²b + c`;
(iii) `β > c/μ`; (iv) `ρ_N ≥ 1.05(ζ_s + μ(r + ζ_s))` with `ζ_s = √2 ρ_c/|h_u| ≥ |ζ(s)|`, and `ζ_s < r`. Then each ascending
separatrix of s leaves `N`, one through the side `ξ = +r`, the other through `ξ = −r`, at a point with `|η| ≤ ρ_N/1.05`
(so in the open side segment).

*Proof.* For two orbits in `N`, `Δ = p − q` solves `Δ′ = J̄Δ`, `J̄` the average of `DF` over the segment `[q, p] ⊂ N`, so its
entries obey the same bounds. On `|Δη| = μ|Δξ|`: `d/dt(μ²Δξ² − Δη²) ≥ 2μΔξ²(μ(α + β) − μ²b − c) > 0`, so the vertical cone
`V = {|Δη| > μ|Δξ|}` is backward invariant, and in `V`, `d/dt Δη² ≤ −2(β − c/μ)Δη²`, so `|Δη|` grows exponentially backward in
time. For `p` on a separatrix σ before its first exit from `N`, the backward orbit stays in `N` and tends to s, so with `q ≡ s`
`Δ(t) → 0` as `t → −∞`; hence `Δ(0) ∉ V`: `|η(p) − η(s)| ≤ μ|ξ(p) − ξ(s)|`, and `ξ(p) ≠ ξ(s)`. So `ξ − ξ(s)` has a constant
sign on that arc, opposite for the two branches of `W^u(s)`. σ leaves `N`: otherwise its ω-limit would be a critical point in
`N` with a value of U larger than U(s), but s is the only one. At the first exit point `|ξ| ≤ r` and
`|η| ≤ ζ_s + μ(r + ζ_s) ≤ ρ_N/1.05`, so the exit is through a side `ξ = ±r` (the float parallelogram is within 1e−15 of the
ideal one; the sub-disk cover has a 1e−13 margin), and because `|ξ(s)| ≤ ζ_s < r` the sign of `ξ − ξ(s)` selects the side. ∎

| saddle | s̃ | r | μ | ρ_N | Re ω ≥ | \|Im ω\| ≤ | (ii) | (iii) | (i), in R |
|---|---|---|---|---|---|---|---|---|---|
| s1 | 5.294019406799 + 0.659764171179i | 0.01 | 0.5 | 0.005695 | 1.2604 | 0.0436 | yes | yes | yes |
| s3 | 6.158094364167 + 0.785686496221i | 0.02 | 0.5 | 0.01273 | 3.3913 | 0.0879 | yes | yes | yes |
| s5 | 6.972121046666 | 0.02 | 0.5 | 0.01273 | 4.2670 | 0.0662 | yes | yes | yes |

(i) is checked as: the disk of radius `|h_u|·hypot(r, ρ_N)` about `s̃` lies in R and misses all other Part A enclosures.
`α > 0` also holds but is not used. For s5 (real, `w(s5) < −1`, `h_u ≈ −i`) the side `ξ = −r` is the upper one; the other
separatrix of s5 is the conjugate of the upper one.

### Part C: flow-box chains (validated enclosures of the separatrices)

A chain for an exit side `S_0 = [A_0^−, A_0^+]` of `N` is a list of float points `A_i^±` (i = 0..n) with quads
`Q_i = conv(A_i^−, A_i^+, A_{i+1}^+, A_{i+1}^−)`. Checked:
(C1) every `Q_i` strictly convex, all with the same orientation σ (exact rational sign tests);
(C2) on every transversal `S_i = [A_i^−, A_i^+]`: `⟨Y, iσ(A_i^+ − A_i^−)⟩ > 0`;
(C3) on every lateral side: `⟨Y, iσ(A_{i+1}^+ − A_i^+)⟩ > 0`, `⟨Y, iσ(A_i^− − A_{i+1}^−)⟩ > 0` (Y points into `Q_i`);
(C4) the bounding box of every `Q_i` lies in R and misses all Part A enclosures (no zero, no critical point in `Q_i`);
(C5) `A_n^±` lie in the open trapping disk of the target maximum.
Segment test for (C2)/(C3): `f(z) = ⟨Y(z), N⟩` on the exact segment `[P, Q]` with float endpoints; `K = 1, 2, 4, …, 256` pieces
(adaptive); on a piece of length h, `f ≥ min f(ends) − |N| h² sup|w′|/8` (sup over a disk containing the piece) minus
`8u|N| sup|Y|` for the rounding of the normal; endpoint values in disk arithmetic.

**Lemma C.** Under (C1)–(C5), every ascending orbit crossing `S_0` into `Q_0` passes through `Q_0, …, Q_{n−1}` (the part
between the crossings of `S_i` and `S_{i+1}` lies in `Q_i`), crosses `S_n` into the trapping disk and converges to the
maximum. *Proof.* In `Q_i` (compact, no zero, no critical point) `|Y| ≥ c > 0` and U increases at rate `|Y|²` while bounded,
so the orbit leaves `Q_i` in finite time; by (C2), (C3) (at corners both inequalities hold, so Y points into the tangent cone)
it can leave only through `S_{i+1}`, where it enters `Q_{i+1}`; `S_n ⊂ D` by (C5) and convexity; then Part D. ∎

With Lemma B: the separatrix leaving `N` through `S_0` enters `Q_0` (by (C2) Y points into `Q_0` on `S_0`; since the orbit
is in `N` just before, `N` and `Q_0` lie on opposite sides of `S_0`). So it converges to the target maximum and is contained
in `N ∪ Q_0 ∪ … ∪ Q_{n−1} ∪ D`.
Construction (not part of the proof): RK4 centre path from the midpoint of `S_0` until 0.6 r_m from the maximum, decimated to
quads of arc length ≤ 0.002 or Y-time ≤ 0.05; transversal directions rotated from the direction of `S_0` to the normal of Y
over the first 20 quads; half-widths transported by the Liouville formula (`div Y = −2`), contracting at ≤ 70% of the natural
rate and expanding `e^{1.5Δt}` faster than the natural rate, floor 0.0015.

| separatrix (exit side) | target | quads | path length | half-width | min certified margin | min gap to enclosures |
|---|---|---|---|---|---|---|
| s1, ξ = +r | m | 1553 | 4.017 | [1.5e−3, 5.7e−3] | 5.3e−7 | 0.010 |
| s1, ξ = −r | v | 417 | 0.675 | [1.5e−3, 5.7e−3] | 5.3e−7 | 0.010 |
| s3, ξ = +r | u | 817 | 2.295 | [1.5e−3, 1.27e−2] | 3.0e−6 | 0.017 |
| s3, ξ = −r | m | 1728 | 4.797 | [1.5e−3, 1.27e−2] | 3.1e−6 | 0.012 |
| s5, ξ = −r (upper) | u | 789 | 2.398 | [1.5e−3, 1.27e−2] | 2.3e−6 | 0.017 |

All 15,917 segment inequalities hold (at most 2 pieces needed). With the conjugate chains this encloses the 10 non-real
ascending separatrices: s1 → m, v; s̄1 → m, v; s3 → m, u; s̄3 → m, w; s5 → u, w. (Earlier attempts failed only through
the tube geometry, not through the dynamics:
- next to the saddle boxes, transversals that were too short, and lateral sides cutting across the strongly hyperbolic orbits at
  s1, where λ_s/λ_u ≈ 8, fixed by the decimation and rotation above;
- too slow widening where the s3 → m tube passes s1 at distance 0.07, fixed by ε = 1.5.)

### Part E: the real edge

On ℝ, Y is real and ℝ is invariant. By Part A the only critical points of U in `[m, v] = [2.78687, 5.05516]` are m, s2, v,
and g has no zero there (the real zeros in R are 6.27370 and 7.66518). Hence Y ≠ 0 with constant sign on `(m, s2)` and on
`(s2, v)`. Y < 0 just right of the nondegenerate maximum m and Y > 0 just left of v, so `(m, s2)` and `(s2, v)` are gradient
curves with α-limit s2 and ω-limits m and v. They are the two ascending separatrices of s2, and `ē(s2) = [m, v]`.

### Part F: winding numbers (exact rational arithmetic)

Closed polygons through `s̃`, the exact shared quad vertices `A_i^−` and the max centres:
`C_A = ē(s1) ∪ [m, v]`, `C_B = ē(s̄1) ∪ [m, v]`, `C_C = ē(s1) ∪ ē(s̄1)`, `T = ē(s3) ∪ ē(s5) ∪ ē(s̄3)` (polygon sizes 1975,
1975, 3948, 6680). Pieces of a curve: the saddle boxes, quads and max disks of its separatrices, and for `C_A`, `C_B` the real
segment `[m̃ − 0.01, ṽ + 0.01]`.

**Lemma F.** If x lies outside all pieces of a curve γ, then wind(γ, x) = wind(polygon, x). *Proof.* γ and the polygon
traverse the same sequence of convex pieces, with corresponding junction points in the intersection of consecutive pieces
(the crossing point of `S_i` and `A_i^−`, both in `Q_{i−1} ∩ Q_i` with `Q_{−1} := N`, `Q_n := D`; s and `s̃`, both in `N`; at a maximum, the maximum and the
disk centre, both in `D`, and on ℝ, both in `D ∩` real segment). The straight-line homotopy between corresponding sub-paths
stays in the piece, by convexity, and so avoids x. ∎

Test points: the Part A enclosures (boxes), tested against the bounding boxes of all pieces; the polygon's winding number about
the box centre is exact (and the box misses the polygon). "·" means the enclosure meets a piece (the point is on that curve).

| point | C_A | C_B | C_C | T |
|---|---|---|---|---|
| zero a = 4.46577 + 0.73193i | −1 | 0 | −1 | −1 |
| zero ā | 0 | 1 | −1 | −1 |
| zero b = 6.27370 | 0 | 0 | 0 | −1 |
| zeros 6.09088 ± 1.47701i, 7.66518, 3.71022 ± 2.57325i | 0 | 0 | 0 | 0 |
| saddle s2 = 4.76310 | · | · | −1 | −1 |
| max v = 5.05516 | · | · | · | −1 |
| saddle s1 = 5.29402 + 0.65976i / s̄1 | · / 0 | 0 / · | · | −1 |
| max u, w = 8.09289 ± 1.98323i | 0 | 0 | 0 | · |
| saddles s3, s̄3, s5 | 0 | 0 | 0 | · |
| max m | · | · | · | · |
| saddles 5.95295 ± 2.25230i, 8.19540 | 0 | 0 | 0 | 0 |

## 4. Topological argument

**Step 1 (curves).** Distinct gradient curves are disjoint, and a gradient curve is injective (U increases strictly). The 12
ascending separatrices of s1, s̄1, s2, s3, s̄3, s5 (Parts B, C, E) are pairwise distinct (different α- or ω-limits), so the six
closed edges `e1 = ē(s1)`, `e2 = ē(s2) = [m, v]`, `e3 = ē(s̄1)` (from m to v), `e_mu = ē(s3)`, `e_uw = ē(s5)`,
`e_wm = ē(s̄3)` are simple arcs that meet only at common endpoints. Hence `C_A = e1 ∪ e2`, `C_B = e2 ∪ e3`,
`C_C = e1 ∪ e3` and `T = e_mu ∪ e_uw ∪ e_wm` are Jordan curves, `Θ_0 = e1 ∪ e2 ∪ e3` is a θ-graph, `Θ_0 ∩ T = {m}`,
and `Γ := Θ_0 ∪ T` is a connected plane multigraph with V = 4 (m, v, u, w) and E = 6.

**Step 2 (faces).** `e2° = e2 \ {m, v}` is connected, misses `C_C` and contains s2 with wind(C_C, s2) ≠ 0, so `e2° ⊂ int C_C`.
By the θ-curve theorem, `ℂ \ Θ_0` has the three components `int C_A`, `int C_B` (their union with `e2°` is `int C_C`) and
`ext C_C`. `Θ_0 \ {m}` is connected, misses T and contains v with wind(T, v) ≠ 0, so `Θ_0 \ {m} ⊂ int T`. `T \ {m}` is
connected, misses `C_C` and contains u with wind(C_C, u) = 0, so `T \ {m} ⊂ ext C_C`. Hence `int C_C ⊂ int T`: `ext T` is
connected, unbounded and misses `C_C`, so it lies in `ext C_C`, and `int C_C` misses `T`. So
`ℂ \ Γ = ext T ∪ int C_A ∪ int C_B ∪ Φ` with `Φ := int T ∩ ext C_C`. By Euler's formula `V − E + F = 2`, Γ has exactly four
faces, so these four disjoint nonempty open sets are the faces. Their boundaries are `∂int C_A = e1 ∪ e2`,
`∂int C_B = e2 ∪ e3`, `∂Φ = e1 ∪ e3 ∪ T`, `∂ext T = T`.

**Step 3 (contents of the faces).** T lies in the convex set R, so `ℂ \ R ⊂ ext T`. By Part A every zero and critical point in R
is enclosed, and by Part F `int C_A` contains exactly one zero, a; `int C_B` exactly ā; Φ exactly b (wind(T, b) ≠ 0 and
wind(C_C, b) = 0, while a, ā ∈ int C_C). No other zero lies in `int T`. The critical points in `int T ∪ T` are exactly the ten
on Γ (maxima m, v, u, w; saddles s1, s̄1, s2, s3, s̄3, s5); the other three in R have winding number 0 about T. So no open face
contains a critical point.

**Step 4 (faces = basins).** Let Ω ∈ {int C_A, int C_B, Φ} with its zero `a_Ω`. Ω is invariant, since its boundary consists of
orbits and critical points. A descending curve from `p ∈ Ω` stays in Ω. If it does not terminate at `a_Ω` (every curve close
enough to a zero terminates there, as in the paper's proof of Theorem soft), it stays in a compact subset of `Ω̄` without zeros,
exists for all t ≥ 0, and converges to a critical point on ∂Ω. That point is not a maximum, because U decreases along the
curve. It is not a saddle s either: then the curve would be an ascending separatrix of s, and those of all saddles on ∂Ω lie in
Γ. So `Ω ⊂ B_g(a_Ω)`. Conversely, `B_g(a_Ω)` is connected, contains `a_Ω` and misses Γ: points of Γ are critical, or their
descending curves go to a saddle. Hence `B_g(a_Ω) ⊂ Ω`. So `B_g(a) = int C_A`, `B_g(ā) = int C_B`, `B_g(b) = Φ`, and
`Γ_g = ∂B_g(a) ∪ ∂B_g(ā) ∪ ∂B_g(b) = Θ_0 ∪ T = Γ`, `𝓑_g = int T ∪ T`.

**Step 5 ((S1)–(S4)).**
- (S1): a, ā, b are simple zeros (Part A Krawczyk, g′ ≠ 0 on their disks).
- (S2): the basins lie in `int T`, so they are bounded.
- (S3): the critical points on `𝓑_g` are the ten points on Γ, all nondegenerate (Part A: |w| < 1 or |w| > 1 on their squares, with det DG of the matching sign).
- (S4): every noncritical point of `Γ_g` lies on one of the 12 ascending separatrices, each of which converges forward to a maximum, so none of them is a saddle–saddle connection.

**Step 6 (the patch is Θ).** The vertices (maxima on Γ_g) are m, v, u, w; the edges are the six closed edges; the marked faces
`B_g(a), B_g(ā), B_g(b)` are exactly the three bounded faces, and ext T is unmarked.
- At v the rotation is (e1, e2, e3), with sectors int C_A, int C_B, Φ.
- At m the three darts of Θ_0 lie in the sector of int T between the darts of e_mu and e_wm, and e2 lies between e1 and e3 (since `e2° ⊂ int C_C`). So the rotation at m is (e_mu, e1, e2, e3, e_wm) up to the automorphisms e1 ↔ e3, u ↔ w and reflection.
- u and w have degree 2.
- The facial walks are two digons (e1 e2) and (e2 e3), the 5-walk (e1 e3 e_wm e_uw e_mu) and the outer triangle (e_mu e_uw e_wm).

This is exactly Figure 1(d): m joined to v by three edges inside the triangle m u w, all bounded faces marked. By the rotation
principle (or directly by the Schoenflies theorem applied to T, C_C and the arc e2) there is a homeomorphism of ℂ carrying the
patch onto Θ with marked faces to marked faces. Θ is mirror symmetric, so orientation plays no role. v has degree 3 and lies on
the boundary of `B_g(a)` and `B_g(ā)`, each bounded by exactly two edges.

**Step 7 (conclusion).** By Theorem soft, Θ occurs with positive probability. In an occurrence all faces at v are marked, so v
is an interior vertex of degree 3 in K (Lemma degree), and the two digon faces are marked faces of the patch, hence bounded by
the same two edges in K. Proposition prop:theta-intro (almost surely) then gives a local maximum m with deg(m) − M(m) > ℓ(m).
Hence this happens with positive probability.

## 5. Independent sanity checks (not needed for the proof)

- `robust_check.py`: Parts B–D redone with other parameters (saddle boxes r = 0.008/0.015, μ = 0.4; disks 0.03/0.03/0.02;
  quads ≤ 0.001, floor 0.001, ε = 1.2): all PASS (25,436 segment inequalities). (A first try with ε = 2 failed only because
  tubes widened beyond the smaller disks, which is a parameter issue.)
- `crosscheck_mp.py` (mpmath, 30 digits, independent polynomial evaluation): 400 random segments of the chains, 9 points each:
  no value below the certified lower bound, smallest value 5.25e−7. Circle maxima of ⟨Y, z − c⟩ sampled at 2000 points:
  −1.423e−3, −1.279e−3, −5.52e−4, all below the certified upper bounds. Saddle boxes sampled on 30×30 grids:
  Re ω ≥ 1.2627 / 3.4068 / 4.2945 and |Im ω| ≤ 0.0417 / 0.0724 / 0.0397, inside the certified ranges.
- `test_diskarith.py`: disk arithmetic against 60-digit mpmath, 0 containment failures.
- Numerical detail: the s1 → m and s3 → m separatrices run 1.4e−4 to 6.4e−4 apart over their whole length (a thin channel of
  B(b)). The certified tubes (half-width ≥ 1.5e−3) overlap there. This is harmless: the curves are distinct orbits, and all
  face identifications use test points far from every tube.

## 6. Verdict (level 1)

**VALID.** Independent level-1 re-certification of H1 with my own code. The certified data are:
- all zeros and critical points of U_g in R, with types (Part A);
- the bounded basins and the separatrices forming Γ_g (Parts B–E);
- the absence of saddle–saddle connections on Γ_g (S4);
- the identification of the faces (Part F and §4).

So (S1)–(S4) hold for F = {a, ā, b} and the patch is equivalent to Θ; by Theorem soft and Proposition prop:theta-intro, with
positive probability the GEF skeleton has a local maximum m with deg(m) − M(m) > ℓ(m).

Methods:
- own complex disk arithmetic with a-priori binary64 error bounds (numpy);
- Krawczyk inclusions in `mpmath.iv`;
- cone conditions at the saddles;
- flow-box chains (15,917 certified segment inequalities);
- trapping disks;
- exact rational convexity and winding-number tests.

Run time: Part A 4.2 s, Parts B–F 3.9 s (single core, `nice -n 10`). Wall time of the whole task ≈ 50 min (22:28–23:18 UTC).

Discrepancies: none affecting H1. Two remarks:
- Cosmetic. In the TikZ code of Figure 1(d), the bent m–v arcs leave m at ±40° while the triangle sides leave at ±27.5°. With
  the standard `bend left=40` geometry the upper arc therefore crosses the side m–u near (0.54, 0.28), and symmetrically below.
  The intended configuration is clear from the caption and from the proof of Proposition prop:theta-intro: the theta graph lies
  inside the triangle. A bend of about 20° would draw it correctly.
- The candidate's patch has the expected combinatorics: m has degree 5 in Γ_g, v has degree 3, and B(b) is the five-edge face.
