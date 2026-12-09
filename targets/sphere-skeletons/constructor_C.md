STATUS: DONE (2026-12-08 22:35 UTC – 2026-12-09 00:10 UTC). Constructor C (third pass), target N069, Statement B for
N = 3: proved on explicit parts of Ω (computer-assisted rigorous cover by 2514 boxes, ≈ 78% of Ω by volume; explicit
ideal-point neighbourhood). Statement B on all of Ω and Conjecture C remain OPEN; the gap contains a neighbourhood of the
fold Σ0, which no barrier cover can reach.

# constructor_C — sphere-skeletons (N069): Statement B on explicit parts of Ω

Curated by Paata Ivanisvili

Notation as in `paper/sphere-skeletons/main.tex` §8 and `constructor_B.md` (Ch = chamber, Ω = two-maxima region, critical
points m0, m', s', s2, s5, Z = {1, ω, ω²}, sectors S_j, S_j^in, S_j^out, rays at 0°, 60°, …, 300°, C0 = unit circle).
Tags: [proved] / [computer-assisted, rigorous] / [sketch] / [numerical] / [failed].

**Summary.** (1) Lemma C1 [proved]: one barrier arc from S₅ ∩ C0 to S₂ ∩ C0 with a strict crossing condition implies
c ∈ Ω and Statement B at c; s₂, s₅, m′ are excluded by index counts, no localisation is assumed. (2) Proposition C3
[proved]: B on an explicit neighbourhood 𝒩∞ of the ideal point (blow-up model with explicit error bounds).
(3) Theorem C4 [computer-assisted, rigorous]: B on the union of 2514 explicit parameter boxes in the coordinates
(Re k, Im k, log ρ), k = w_c ρ², each with a chord or polygon verified in Arb ball arithmetic and independently
re-verified; they contain ≈ 78% of Ω by volume (≈ 86% of the part where abs(m′ − s′) ≥ 0.2) [numerical estimate].
(4) Proposition C5 [proved]: no finite barrier cover reaches the fold Σ0. (5) Missing: a statement on Σ0 itself
(Lemma F: the strong-unstable branches of the saddle-node end at 1 and ω) with explicit neighbourhoods; a certificate
scheme robust across Σ0 is sketched (§7) and is numerically feasible at 30/30 sampled fold points. B on Ω and
Conjecture C remain open. The six failed routes of constructor_B §10 were not repeated.

## 1. Coordinates

For c in the paper's ball B³ (Klein point, `main.tex` Prop. `prop:ball`) put
w_c := (c1 + i c2)/(1 − c3), ρ := (1 − |c|²)^{1/2}/(1 − c3) (upper half-space coordinates; = constructor B's (w_c, ρ)).
Then, up to an additive constant and with W the paper's chart,
U_c(W(w)) = Ψ(w) := log|w³ − 1| − (3/2) log D(w),  D(w) := |w − w_c|² + ρ²,
and the descending field in the w-plane is a positive multiple of
V(w) := −∇Ψ = 3(w − w_c)/D(w) − 3 conj(w²/(w³ − 1)).
[proved: expand (1 + |w|²)(1 − c·W(w)) = (1 − c3)D(w) and use the chordal formula, as in `main.tex` (eq:Uc) and
constructor_B Prop. 2′.] Ch = {0 < arg w_c < π/3, |w_c|² + ρ² > 1}. Critical points: V = 0, equivalently
(1 − w_c w²)(w̄ − w̄_c) + ρ² w² = 0 (the geodesic symmetry of H³ at (w_c, ρ) is w ↦ w_c − ρ²/conj(w − w_c)); after
eliminating w̄ this is a polynomial of degree 5 (used only numerically, `code_C/clib.py`). Jacobian of V:
∂_w V = 3ρ²/D², ∂_w̄ V = −3(w − w_c)²/D² + 3 conj(w(w³ + 2)/(w³ − 1)²); maxima ⇔ |∂_wV| > |∂_w̄V|.
Check [numerical]: for 30 samples of Ω every computed critical point satisfies the paper's Klein-segment criterion
(Lemma `lem:chord`(a)) to 1e−8, and the five points lie in the regions of Theorem A (`code_C/t0_check.py`).

## 2. The barrier criterion (no localisation of s₂, s₅, m′ needed)

**Lemma C1** [proved]. Let c ∈ Ch. Let Γ be a simple arc, a finite union of C¹ arcs, with endpoints P, P′ ∈ C0 and
Γ ∖ {P, P′} ⊂ 𝔻 = {|w| < 1}, such that
(a) arg P ∈ (300°, 360°) and arg P′ ∈ (120°, 180°);
(b) 0 ∉ Γ; Γ crosses each of the rays at 0°, 60°, 120° exactly once and transversally, and does not meet the rays at
180°, 240°, 300°;
(c) at every point x of Γ (endpoints and corners included) V(x) has strictly positive component along every one-sided
normal of Γ at x pointing into R, where R is the closed Jordan region bounded by Γ and the arc A of C0 from P
counterclockwise to P′.
Then c ∈ Ω, R contains exactly one critical point of U_c, namely s′, in its interior, and the two descending separatrices
of s′ end at 1 and at ω. In particular Statement B holds at c.

*Proof.* (i) A contains 1 and ω, not ω² (by (a)). On A ∖ Z the field crosses C0 strictly inwards (`main.tex` Lemma
`lem:crossing`, c3 > 0), so V points strictly into R at every point of ∂R ∖ Z (at P, P′ both conditions hold). Hence
(argument of `main.tex` Lemma `lem:FI`) gradient curves starting in R ∖ Z stay in R. The closed sector
{180° ≤ arg w ≤ 300°} ∩ 𝔻̄ (with 0) is connected, misses ∂R (by (a), (b)) and contains ω² ∉ R, so it misses R; in
particular 0 ∉ R and R ∩ (S₃ ∪ S₄) = ∅.
(ii) Poincaré–Hopf for a disc on whose boundary the field points strictly inwards except at points of Z (proof of
`main.tex` Lemma `lem:counts`: attach the trapping discs of Lemma `lem:trap` at the points of Z on the boundary and
apply Poincaré–Hopf to Y_c = Π|ξ − ζ_k|² X_c, whose zeros are the critical points and the sinks Z, of index 1) gives
n(K) + #(Z ∩ K) = 1 for every such disc K (n = index sum of the critical points in K; at most five critical points).
For K = R: n(R) = 1 − 2 = −1.
(iii) Let Q0 be the point where Γ crosses the ray at 0° and Γ5 the sub-arc from P to Q0. By (b), Γ5 ∖ {Q0} ⊂ S₅^in, and
K5 := R ∩ cl(S₅^in) is the closed Jordan region bounded by Γ5, the segment [Q0, 1] of the ray at 0° and the arc of C0
from P to 1 (the segment (Q0, 1) misses ∂R and ends at 1 ∈ A, so it lies in the interior of R). On these three pieces V
points strictly into K5: on Γ5 by (c), on (Q0, 1) because the ray at 0° is crossed from S₀ into S₅ (Lemma
`lem:crossing`, c2 > 0), on the arc because C0 is crossed inwards; at the corners P, Q0 both conditions hold. Z ∩ K5 =
{1}, so n(K5) = 0. By Theorem `thm:A`(a) and Lemma `lem:exclusion` the only critical point in cl(S₅^in) is the saddle s₅
(index −1). Hence s₅ ∉ K5, i.e. s₅ ∉ R. The same argument with the crossing point Q2 of the ray at 120° (crossed from S₁
into S₂), K2 := R ∩ cl(S₂^in) and Z ∩ K2 = {ω} gives s₂ ∉ R.
(iv) By (i), (iii), Lemma `lem:exclusion` (no critical point in S₁ or on the rays) and |m0| > 1, every critical point in R
lies in S₀^in. If c ∉ Ω, Theorem `thm:A`(b) says that S₀^in contains no critical point or a single one of index 0
(c ∈ Σ0), contradicting n(R) = −1. So c ∈ Ω, R ∩ {m′, s′} has index sum −1, hence equals {s′}; s′ is not on ∂R (no
critical point on Γ by (c), none on C0). 
(v) R is closed, forward-invariant, contains exactly one critical point s′, a nondegenerate saddle in its interior, and
S² ∖ R is connected; the Tube Lemma (`main.tex` Lemma `lem:tube`, transported by μ_A) gives that the descending
separatrices of s′ end at two different points of R ∩ Z = {1, ω}. ∎

Remarks. (1) Compared with constructor_B §10 route (a) ("R contains s′ and no other critical point" as a hypothesis),
Lemma C1 needs only the crossing condition (c) and the elementary topology (a), (b); s₂, s₅, m′ are excluded by index
counting, and c ∈ Ω is a conclusion. (2) Condition (c) is open in c for a fixed compact Γ ⊂ 𝔻̄ ∖ Z; so the set
B_Γ := {c ∈ Ch : Γ satisfies (c)} is an open subset of Ω on which Statement B holds.

**Corollary C2 (chords)** [proved]. For 0 < r < 1/2 and 120° − arccos r < θ < arccos r, the chord
Γ_{θ,r} = {w : Re(w e^{−iθ}) = r, |w| ≤ 1} satisfies (a), (b) (it meets exactly the rays at angles φ with
|φ − θ| < arccos r, its endpoints are at θ ± arccos r). Condition (c) is equivalent to
G_{θ,r}(w; c) := (r − Re(e^{−iθ} w_c)) |w³ − 1|² − D(w) · Re(e^{iθ} w² (w̄³ − 1)) > 0
for all w = e^{iθ}(r + it), |t| ≤ (1 − r²)^{1/2},
because Re(e^{−iθ}V) = 3 G/(D |w³ − 1|²) (direct computation from the formula for V; D > 0 and w³ ≠ 1 on the chord).
For fixed (θ, r), G is a real polynomial in (t, Re w_c, Im w_c, ρ²) (degree 7 in t). The same holds for every straight
segment of a polygonal Γ, with e^{iθ} replaced by the inner unit normal of the segment.

**Polygons** [proved, elementary]. Let Γ = P → Q1 → … → Qm → P′ be a polygon with |P|, |P′| > 1 (it is truncated at its
first and last crossing with C0), interior vertices in 𝔻 with 0° < arg Q_j < 120°, arg Q_j ≠ 60°, and consecutive vertices
turning counterclockwise by less than 180° (Im(v_{j+1} v̄_j) > 0). If the truncation points lie in the open sectors
(300°, 360°) and (120°, 180°), then (a), (b) of Lemma C1 hold (the argument is strictly increasing along Γ and sweeps
less than 360°, so each of the rays 0°, 60°, 120° is crossed exactly once and the others are missed), R lies to the
right of the direction of travel, and (c) on the segment [v_j, v_{j+1}] is G > 0 with inner normal n = −i(v_{j+1} − v_j):
G := Re(n̄(w − w_c)) |w³ − 1|² − D(w) Re(n w²(w̄³ − 1)).

## 3. Numerical exploration [numerical]

* Best straight chord (grid + Nelder–Mead over (θ, r)) on 30 samples of Ω (paper's parametrisation (w0, fr), w0 = m′,
  fr ∈ (0, 1) = position between W(w0) and the fold point c*(w0)): barrier in 20/30 (`t0_check.py`); on another 30
  samples: chords 23/30, polygons with ≤ 1 interior vertex 24/30, ≤ 2 interior vertices 26/30 (`t1_poly.py`). All
  failures have fr ≥ 0.97 (close to the fold Σ0) or arg m′ < 2° (close to the wall Π₀) or |m′| ≥ 0.55 with fr ≥ 0.97.
  Near the fold a failure is forced: by Lemma C1 a barrier implies c ∈ Ω, so the crossing quantity G (relative to
  its variation in c) tends to 0 on the barrier as c → Σ0. The normalised cosine margin need not tend to 0: between m′
  and s′ the field is nearly normal to the barrier while |V| → 0. Boxes near Σ0 with centre cosine margin ≈ 0.7 failed,
  the same polygon having margin down to −0.99 at box corners beyond Σ0 (`t6_diag.py`).
* In 20 000 samples of Ω the rescaled charge position k := w_c ρ² satisfies |k| ≤ 0.739 < 3/4, the radius of the cusps
  of the deltoid of the blow-up model (§4) (`t2_range.py`); ρ ranged over [0.097, 4.41].

## 4. The ideal point (small nearly equilateral triangles): explicit neighbourhood

Put λ := 1/ρ² and k := w_c ρ² = w_c/λ (so w_c = λk, ρ² = 1/λ); in u = w/λ the field is 3λ²(ū² + u − k + O(λ³|u|³ + λ³|u|²|u − k|²))
(constructor_B's model F, with κ̄ = −k). The model ū² + u = k has 4 solutions iff k lies inside the deltoid
k(φ) = e^{iφ}/2 + e^{−2iφ}/4 (image of |u| = 1/2, where the Jacobian 1 − 4|u|² vanishes; cusps 3/4, 3ω/4, 3ω²/4; the side
in the chamber sector has its midpoint at e^{iπ/3}/4) [proved, elementary]. In the model the line {Re(e^{−iθ}u) = p} is
crossed one way iff p² − Cp + C a_θ < 0, C := −cos 3θ, a_θ := Re(e^{−iθ}k); a barrier of slope θ exists iff
a_θ < C/4 (best p = C/2, margin C/4 − a_θ) [proved, elementary]; the envelope of these lines is the deltoid.

**Proposition C3** [proved]. Let c ∈ Ch, λ = 1/ρ² ≤ 1/10, k = w_c ρ², |k| ≤ 1, and
a := Re(e^{−iπ/3} k) < 1/4 − ε(λ),   ε(λ) := λ/8 + λ²/4 + λ³ (√(2/(1 − λ/2))/2 + 1)² (1/4 + λ/(4 − 2λ))  (ε(1/10) < 0.0158).
Then the chord θ = 60°, r = λ/2 satisfies Lemma C1. Hence c ∈ Ω and Statement B holds at c.

*Proof.* Admissibility (Corollary C2): 0 < r ≤ 1/20 < 1/2 and arccos r > 60°. On the chord write w = e^{iπ/3} z,
z = λp + it with p = 1/2, |z| ≤ 1. Then w³ = −z³, e^{iπ/3} w² (w̄³ − 1) = |z|⁴ z̄ + z², |w − λk|² = |z − λk′|² with
k′ = e^{−iπ/3}k (a = Re k′), and λ G = λ²(p − a)|z³ + 1|² − (1 + λ|z − λk′|²)(λp|z|⁴ + λ²p² − t²) (identity checked
numerically to 1e−15, `t3_ideal_check.py`). Put t = λq, u = p + iq, s = |u|² ∈ [p², λ^{−2}], ε₃ = λ³. Then
λG/λ² = E := (p − a) A + B C with A = |1 + ε₃u³|², B = 1 + ε₃|u − k′|², C = q² − p² − ε₃ p s². With δ := p − p² − a > 0
(so p − a > 0):
E = δ + q² − ε₃ps² + (p − a)(A − 1) + (B − 1)C ≥ δ + (s − p²) − ε₃ps² − 2(p − a)ε₃ s^{3/2} − ε₃|u − k′|² max(0, −C),
using A − 1 ≥ −2ε₃ s^{3/2}. Since s ≤ λ^{−2}: ε₃ps² ≤ λps and ε₃ s^{3/2} ≤ λ² s. Hence
E ≥ δ − p²(λp + 2(p − a)λ²) + (s − p²)(1 − λp − 2(p − a)λ²) − ε₃|u − k′|² max(0, 2p² + λps − s).
The coefficient of s − p² ≥ 0 is positive (λ ≤ 1/10, p − a ≤ 1/2). The last max is nonzero only if s < 2p²/(1 − λp),
where |u − k′| ≤ p√(2/(1 − λp)) + |k| and the max is ≤ p² + 2λp³/(1 − λp). With p = 1/2, p − a ≤ 1/2, |k| ≤ 1 this gives
E ≥ δ − ε(λ) > 0. ∎ (Sampled check of the final inequality: slack ≥ 1.2e−5 ≥ 0 in 2000 random cases, `t3_ideal_check.py`.)

So B holds on the explicit set 𝒩∞ := {c ∈ Ch : ρ ≥ √10, |w_c|ρ² ≤ 1, Re(e^{−iπ/3} w_c) ρ² < 1/4 − ε(1/ρ²)}, a
neighbourhood of the ideal point in the horospherical scaling, containing all parameters with ρ ≥ √10 whose rescaled
charge k lies in the part of the model's chamber deltoid on the origin side of the tangent at e^{iπ/3}/4. Every
compact subset of the open chamber deltoid is covered for λ small by the chords of the other slopes θ ∈ (30°, 90°)
(same estimate with e^{3iθ}; not written out) [sketch]. Not covered by Proposition C3: k near the cusp 3/4 (where m′,
s′, s₅ merge on the wall Π₀) and k beyond the tangent line, in particular near the fold side of the deltoid.

## 5. Certified cover of a compact part of Ω [computer-assisted, rigorous]

*Coordinates.* k := w_c ρ² ∈ ℂ, l := log ρ. The map (k, l) ↦ (w_c, ρ) = (k e^{−2l}, e^l) ↦ c (inverse of §1) is a
diffeomorphism of ℂ × ℝ onto B³, and Ch = {0 < arg k < 60°, |k|² e^{−4l} + e^{2l} > 1} (note |w_c|² + ρ² = (1 + c3)/(1 − c3)).
The blow-up model of §4 depends on k only. In 20 000 samples of Ω (paper's parametrisation): 0.002 < Re k < 0.74,
Im k < 0.26, l ∈ [−2.33, 1.48], 98% with l ∈ [−0.85, 0.75]; for l < −0.2 the samples lie in a thin sliver Im k < 0.065,
fr > 0.85 between the wall Π₀ and the fold [numerical, `t2_range.py` and inline check]. Here fr := λ(1 + k(w0)) ∈ (0, 1)
for c = (1 − λ)W(w0) + λW(1/w0²) (`main.tex` Lemma `lem:chord`, proof of Theorem `thm:A`(iv)); m′ = w0, fr → 1 is Σ0.

*Algorithm* (`code_C/cover2.py`, `cover3.py`, `cover4.py`: floating-point search, rigorous check). Grids of closed boxes
β = [kx0, kx1] × [ky0, ky1] × [l0, l1] in [0, 0.75] × [0, 0.5] × [−1, 1] are processed. A box is discarded if ball
arithmetic shows β ∩ Ch = ∅. Otherwise, if the centre lies in Ω, a chord (Corollary C2) or a polygon with one or two
interior vertices maximising the normalised crossing margin at the centre is computed in floating point and then checked
on the whole closed box: (a), (b) of Lemma C1 by exact sign tests (polygon conditions of §2), and (c) by G > 0 on every
segment, by adaptive bisection of the segment parameter (32 pieces, depth ≤ 14) in python-flint ball arithmetic
(80-bit). Two rigorous forms of G are used: G(w; w_c, ρ²) over enclosures of (w_c, ρ²) (`certify.poly_certified`), and
the affine form G = r M − |w|² H − Re(w_c q̄) − R2 H, with M = |w³ − 1|², H = Re(n w²(w̄³ − 1)), q = nM − 2wH and
R2 = |w_c|² + ρ², which for fixed w is exact in the parameters, over enclosures of (Re w_c, Im w_c, R2)
(`certify.poly_certified_aff`; identity: expand D = |w|² − 2Re(w̄ w_c) + R2). Boxes that fail are bisected.
*Independent re-verification* (`code_C/verify_cells.py`): every box reported as certified is re-read with its polygon
(vertices stored as exact binary floats), the closed box is enclosed by arb unions of its float endpoints, and the check
is repeated from scratch.

## 6. Limits of the barrier method

**Proposition C5** [proved]. Let Γ satisfy (a), (b) of Lemma C1 and let K ⊂ Ch be a set such that (c) holds for every
c ∈ K. Then K ⊂ Ω. If (c) is certified on a closed box β of parameters (as in §5: G > 0 on Γ × β), then β ∩ Ch ⊂ Ω and
β ∩ Σ0 = ∅. Consequently a finite union of certified closed boxes is a closed set disjoint from Σ0, and no finite barrier
certificate proves B on a full neighbourhood (in Ω) of any point of Σ0 ∩ Ch.
*Proof.* Lemma C1 gives K ⊂ Ω; Σ0 ∩ Ω = ∅ (`main.tex` Theorem `thm:A`(c)); G > 0 on Γ × β gives (c) on β ∩ Ch. ∎
Moreover the margin of any barrier tends to 0 at Σ0: at c ∈ Ω near Σ0 the barrier must pass between s′ and m′
(R ∋ s′, R ∌ m′ by Lemma C1), where |V| = O(|s′ − m′|²) [sketch]. The same degeneration is expected near the points of
the wall Π₀ of the second case of `main.tex` Prop. `prop:walls`(b) (s′, s₅ ∈ (0, 1), saddle connection on the wall),
where a barrier must separate s′ from s₅ [sketch].

## 7. The fold Σ0: reduction to a statement on Σ0 and a robust certificate scheme

By `main.tex` Lemma `lem:chord`(c) and Lemma `lem:fold`, Σ0 = c*(S₀^in), and for c* = c*(w0) the degenerate critical
point is exactly d = w0. With α := ∂_wV(d) = 3ρ²/D² > 0 and β := ∂_w̄V(d), degeneracy means |β| = α, and the real
Jacobian of V at d has eigenvalues 0 and 2α > 0, with eigenvectors e_c = i e^{i arg β/2} and e_u = e^{i arg β/2}
[proved, elementary: δV = α δw + β conj(δw)]. So d is a saddle-node whose strong unstable manifold W^uu(d) (for the
descending field) has two branches.

**Missing Lemma F** (fold) [open]. For every c* ∈ Σ0 ∩ Ch the two branches of W^uu(d) end at 1 and at ω.

**Reduction** [sketch]. Lemma F at c* implies B at every c ∈ Ω close to c*: the one-dimensional unstable manifold of
s′(c) is the strong-unstable leaf through s′(c) of the locally invariant centre manifold through m′, s′, and these leaves
depend continuously on the base point and on c (normally hyperbolic theory); s′(c) → d; entering the trapping disc of a
sink (`main.tex` Lemma `lem:trap`) is an open condition. The neighbourhood obtained this way is not explicit.

**A certificate scheme for Lemma F that is robust across Σ0** [sketch, not implemented]. In the frame (x, y) = (e_c, e_u)
at d, take a box Q = {|x| ≤ a, |y| ≤ b} ⊂ S₀^in and check, for all parameters c of a cell of the surface Σ0 (cells in
w0; d = w0 is known exactly):
(F1) V points out of Q on the sides y = ±b;
(F2) cone condition on Q: σ(A22 − A11) > |σ²A21 − A12| for A = DV in the frame (x, y), which makes the cone field
{|dx| ≤ σ|dy|} forward-invariant under the linearised flow; the eigenvector of 2α at d then lies in the cone, and each
branch of W^uu(d) is a graph x = h(y), |h′| ≤ σ, while it stays in Q; if |x(d)| + σ(b + |y(d)|) < a (for Q centred at
d: σb < a) it leaves Q through y = b (resp. y = −b), because S₀^in contains no critical point other than d
(Theorem `thm:A`(b));
(F3) forward-invariant regions R_ω ⊃ {y = b side} and R_1 ⊃ {y = −b side}, each bounded by that side of Q, two barrier
arcs satisfying the crossing condition (as in Lemma C1) and an arc of C0 containing exactly one of ω, 1; by Poincaré–Hopf
(n(R) + #(Z ∩ R) = 1) and Theorem `thm:A` (at c ∈ Σ0 there is no m′; R_ω ∌ m0) R_ω contains no critical point, so every
orbit entering R_ω converges to ω; likewise for R_1.
Unlike the barriers of Lemma C1, (F1)–(F3) are open conditions that do not degenerate at Σ0 (in the normal form
ẋ = x² − μ, ẏ = y they hold for |μ| small with a, b fixed). Extending the scheme to 3D parameter cells straddling Σ0
(which would give B on an explicit neighbourhood of Σ0) needs in addition: m′ ∈ Q (cells in the paper's coordinates
(w0, fr), where m′ = w0); (F4) V·e_c > 0 on the sides x = ±a, with e_c oriented so that the centre dynamics is
ẋ ≈ +x² − μ (also robust across Σ0) — then by (F1), (F4) V never points in the direction −e_c on ∂Q, the winding number
of V on ∂Q is 0, and m′ ∈ Q forces s′ ∈ Q (Theorem `thm:A`(b): the only critical points in S₀^in are m′, s′); and a
localisation of s′ in Q sharp enough for (F2) to exclude exits through x = a (this step still requires an exclusion
computation of resolution comparable to the distance to Σ0).

## 8. What is covered; status of B and C; the remaining gap

**Theorem C4** [computer-assisted, rigorous]. Let 𝔅 be the set of the 2514 closed boxes listed, each with its polygon,
in `code_C/boxes_verified_1.txt` (format: kx0 kx1 ky0 ky1 l0 l1 m v0 … v_{m+1}, m = number of interior vertices,
vertices as exact binary floats). If c ∈ Ch and (Re(w_c ρ²), Im(w_c ρ²), log ρ) ∈ ⋃𝔅, then the stored polygon satisfies
Lemma C1 at c; hence c ∈ Ω and Statement B holds at c. No box meets Σ0 (Proposition C5).
*Verification.* Boxes certified by `cover2.py`, `cover3.py`, `cover4.py` (outputs `code_C/cover_l*.txt`,
`cover_v3_*.txt`, `cover_v4_*.txt`; 2514 certified lines in total), all re-checked from scratch by `verify_cells.py`:
2514 pass, 0 fail. Sanity tests of the checker: of 300 verified boxes enlarged 6× about their centres, 299 are rejected;
of 300 verified polygons with one vertex moved (scaled by 0.7), 298 are rejected. Reproduce:
`cd code_C; PYTHONPATH=. python3 verify_cells.py /tmp/recheck 2 boxes_verified_1.txt` (re-verifies the list itself, ≈ 2 s).
Trust base: python-flint 0.9.0 (Arb ball arithmetic) and the exactness of float → arb conversion; the floating-point
optimiser only proposes polygons and is not part of the proof. Some cover files print vertices as `np.float64(x)`; x is
the shortest round-trip representation of the double that was certified, and `verify_cells.py` parses it exactly.

**Where B now holds.** (1) ⋃𝔅 ∩ Ch (Theorem C4). (2) 𝒩∞ (Proposition C3), an explicit neighbourhood of the ideal point
in the sense of §4. (3) Earlier, non-explicit: neighbourhoods of the points of Π_C and of the Morse–Smale points of Π₀
(`main.tex` Prop. `prop:walls`), and of the dipole axis (constructor_B §9 Step 5).

**Size of (1) and (2)** [numerical; `coverage.py`, `coverage2.py`, outputs `coverage_out.txt`, `coverage2_out.txt`].
*Measure L* (Lebesgue: c uniform in B³, kept if c ∈ Ch ∩ Ω; Ω is 3.5% of Ch by volume; 2000 samples): ⋃𝔅 contains
**77.6%** of Ω. By the distance between the two critical points of S₀^in:

| abs(m′ − s′) | ≥ 0.2 | [0.1, 0.2) | [0.05, 0.1) | < 0.05 |
|---|---|---|---|---|
| covered (samples) | 85.6% (1753) | 28.4% (183) | 2.0% (51) | 0% (13) |

By ρ: < 0.8: 9% (33); [0.8, 1): 63% (555); [1, 1.2): 87% (999); [1.2, 1.65): 80% (373); ≥ 1.65: 80% (40).
*Measure P* (paper's parametrisation: m′ = w0 uniform by area in S₀^in, fr uniform in (0, 1), kept if c ∈ Ch; it puts
most mass near Σ0; 4000 samples): ⋃𝔅 contains **38.2%**, 𝒩∞ contains 0.05%.

| fr | [0, 0.8) | [0.8, 0.9) | [0.9, 0.95) | [0.95, 0.98) | [0.98, 1) |
|---|---|---|---|---|---|
| covered (samples) | 98.7% (593) | 76.7% (1032) | 16.1% (917) | 0.5% (787) | 0% (671) |

By ρ: < 0.5: 0% (85); [0.5, 0.8): 3% (468); [0.8, 1): 26% (1406); [1, 1.2): 60% (1240); [1.2, 1.65): 51% (679);
[1.65, 2.7): 56% (112); ≥ 2.7: 0% (10). By abs(m′): [0, 0.1): 90%; [0.1, 0.3): 71%; [0.3, 0.5): 34%; ≥ 0.5: < 1%
(these 1173 samples all have fr ≥ 0.887, i.e. lie close to Σ0). By arg w_c: < 1°: 18%; [1°, 5°): 36%; [5°, 55°): 44%; [55°, 59°): 48%; ≥ 59°: 27%.
Joint table (rows fr, columns ρ ∈ [0, 0.8), [0.8, 1), [1, 1.2), [1.2, 1.65), ≥ 1.65): fr < 0.8: –, 95%, 99%, 100%, 100%;
[0.8, 0.9): 40%, 60%, 87%, 89%, 100%; [0.9, 0.95): 4%, 4%, 25%, 24%, 66%; fr ≥ 0.95: ≤ 4% everywhere.

**What is not covered.** (i) A neighbourhood of the fold Σ0: no finite barrier cover can reach it (Proposition C5); in
measure P the covered fraction falls from 98.7% for fr < 0.8 to 76.7%, 16.1% and ≈ 0 for fr in [0.8, 0.9), [0.9, 0.95),
[0.95, 1); in measure L it is ≈ 0 for abs(m′ − s′) < 0.1. (ii) The strip ρ < 0.8, a thin sliver between the wall Π₀ and
Σ0 (Im k < 0.07, fr > 0.85): ≈ 3% covered (measure P). (iii) Parameters near Π₀ (arg w_c < 1°: 18% covered), in
particular near the second-case wall points with a saddle connection. (iv) ρ > e outside 𝒩∞, including the cusp k → 3/4
(few samples: 0.2% have ρ > e). (v) The collision boundary ρ → 0 and the corners where Σ0 meets the walls.
*Superseded runs* [failed]: `cover2.py` certified 0 boxes for ρ < 1 (its l-cells, width 0.25, were too coarse, and
Ω ∩ {ρ < 1} is mostly a thin sliver); the naive interval image of (w0, fr)-cells was too wide to be useful
(w_c ± 0.9); `cover3.py` without the affine form certified few boxes near Σ0 because the boxes there straddle Σ0
(`t6_diag.py`). Their certified boxes are nevertheless valid and are included in 𝔅.

**Lemma F at sampled fold points** [numerical, `t5_fold.py`, `t5_fold_out.txt`]. At 30 fold points c*(w0) ∈ Ch (w0
uniform by area in S₀^in), both branches of W^uu(d) end at 1 and ω (30/30). For each of them a box
Q = {|x| ≤ 0.6b, |y| ≤ b} in the frame (e_c, e_u) satisfies (F1) and the cone condition (F2) with σ = 1/2 (so σb < a)
on a 41 × 41 grid, simultaneously for fr = 0.99, 1, 1.01 on the segment through c*, with b = 0.2 (13 points), 0.1 (14),
0.05 (2), 0.025 (1). So the fold-block scheme of §7 is numerically feasible.

**Status.** Statement B is proved on the explicit sets (1), (2) and was known on (3); these sets do not cover Ω
(they miss a neighbourhood of Σ0 ∩ Ch, among others), so Statement B on all of Ω remains open, and Conjecture C
(only figure-eight and theta for N = 3) remains open. B ⇒ C is unchanged (`main.tex` Prop. `prop:reduction`).

**Smallest missing lemma.** Lemma F of §7 (the strong-unstable branches at every fold point end at 1 and ω), in an
explicit form: the fold-block certificate (F1)–(F4) on parameter cells straddling Σ0, together with the localisation of
s′ described there. With it, the remaining compact part of Ω between the fold blocks and ⋃𝔅 could be covered by
further barrier boxes; the walls Π₀ (second case), Π60 and the collision boundary would still need separate local
arguments.

## 9. Claims ledger

| # | Claim | Tag | Where |
|---|-------|-----|-------|
| 1 | Coordinates (w_c, ρ), formula for V, critical-point equation, Jacobian | [proved] | §1 |
| 2 | Lemma C1: a barrier arc with (a)–(c) gives c ∈ Ω and B at c | [proved] | §2 |
| 3 | Corollary C2 (chords) and polygon admissibility | [proved] | §2 |
| 4 | Deltoid of the blow-up model; model line-barrier criterion a_θ < −cos(3θ)/4 | [proved, elementary] | §4 |
| 5 | Proposition C3: B on the explicit ideal-point set 𝒩∞ | [proved] | §4 |
| 6 | Chords of other slopes cover compact parts of the open deltoid for λ small | [sketch] | §4 |
| 7 | Theorem C4: B on ⋃𝔅 ∩ Ch, 2514 boxes, independently re-verified (0 failures) | [computer-assisted, rigorous] | §5, §8 |
| 8 | Covered fractions of Ω (two sampling measures) | [numerical] | §8 |
| 9 | Proposition C5: certified boxes miss Σ0; no finite barrier cover reaches the fold | [proved] | §6 |
| 10 | Barrier margins degenerate at Σ0 and at second-case points of Π₀ | [sketch] | §6 |
| 11 | Eigenstructure at fold points (eigenvalues 0 and 2α, eigenvectors e_c, e_u) | [proved, elementary] | §7 |
| 12 | Lemma F at c* implies B near c* | [sketch] | §7 |
| 13 | Fold-block certificate (F1)–(F4), robust across Σ0 | [sketch, not implemented] | §7 |
| 14 | Lemma F at sampled fold points; cone boxes exist | [numerical] | §7, §8 |
| 15 | cover2 with coarse l-cells (0 boxes for ρ < 1); naive interval image of (w0, fr) cells too wide | [failed] | §8 |
| 16 | Statement B on all of Ω; Conjecture C | open | §8 |

## 10. Openness re-check (2026-12-08, 23:00–23:15 UTC)

The web search tool returned errors (two attempts); the arXiv API (export.arxiv.org, https) and the OpenAlex API worked.
Date-restricted arXiv queries (submittedDate 2026-12-05 … 2026-12-09): "skeleton AND sphere" (1 hit, unrelated: de Sitter
quantum gravity), "gravitational allocation", "logarithmic potential AND critical points", "gradient flow AND uniform
points", "separatrices AND sphere", "saddle connection AND potential", "Nazarov AND Sodin AND Volberg", "three points AND
sphere AND logarithmic", "point configurations AND gradient flow AND sphere": 0 hits each. Unrestricted arXiv
"gravitational allocation" (newest first): newest relevant item is the 2017 paper on gravitational allocation for uniform
points on the sphere. OpenAlex (publication date ≥ 2026-12-06), "skeleton gradient flow logarithmic potential sphere" and
"gravitational allocation uniform points sphere": 1 and 2 hits, all unrelated. Repository: no file of this target is
newer than 2026-12-08 00:59 except this one; `AUDIT.md` lists N069 as PARTIAL, Conjecture C open, reduced to Statement B.
Conclusion: no evidence that Statement B or Conjecture C has been settled; the problem is still open.
