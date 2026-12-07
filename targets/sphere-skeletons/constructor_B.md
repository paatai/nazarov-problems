STATUS: FINAL (2026-12-07 23:50 UTC). Constructor B. Proved: Theorem A (location of all critical points for N = 3), the dumbbell is excluded (𝒯₃ ⊆ {(1) figure-eight, (2) theta, (3), (5), (6)}), Lemma P for N = 3 (a.e. configuration of 3 points is Morse–Smale), Statement B near parts of the boundary of Ω (Proposition 10.1). Open: Statement B on all of Ω (equivalent to Conjecture C); numerical evidence only.

# constructor_B — sphere-skeletons (N069): Conjecture C for N = 3

Curated by Paata Ivanisvili

Notation follows `paper/sphere-skeletons/main.tex`: A = {a_1,…,a_N} ⊂ S², U(x) = Σ log|x − a_i|, X = −∇_S U, R = p'/(Np − zp'),
f = conj∘R, nondegenerate critical points are maxima (|R'| < 1) or saddles (|R'| > 1) [paper, Thm crit (a),(b)];
δ(s) = descending separatrices of a saddle s, e_s = its ascending separatrices; K = skeleton, G = zero graph (dual of K).
Paper facts used: (F1) for every configuration with N = 3 there are at most 5 critical points, and at most 2 that are
degenerate or nondegenerate maxima [paper, Remark rem:general(a), from LSL15 Thm 1.1]; (F2) the trapping discs D_i at
the points of A [paper, Lemma lem:trap]; (F3) Morse–Smale configurations: M − S = 2 − N, skeleton types as in the paper.

## 0. Summary

| # | statement | tag |
|---|---|---|
| 1 | Gradient formula (all N): X(x) = (N/2) cot(d(x,h(x))/2) · e(x→h(x)), h(z) = z − N p/p' (relaxed Newton map) | [proved] §2 |
| 2 | N = 3: h = φ∘h0∘φ⁻¹, h0(w) = 1/w², φ Möbius with φ(ω^{k−1}) = a_k | [proved] §3 |
| 3 | Labelled triples mod rotations ≅ H³ (point c = φ⁻¹(centre)); symmetry group D3h of order 12; chamber Ch0 | [proved] §3 |
| 4 | w is critical for c ⇔ c lies on the geodesic γ_w of H³ from w to h0(w); explicit fold point c*(w) ∈ γ_w separating the max-part from the saddle-part; **c*(w) ∈ Ch0 ⇔ w ∈ S_0^in** | [proved] §4 |
| 5 | Barrier lemma; the four mirror circles of h0 are one-way barriers for every c off the walls | [proved] §5 |
| 6 | **Theorem A** (position of all critical points, every c ∈ Ch0 off a null surface Σ0): m0 ∈ S_0^out, s2 ∈ S_2^in, s5 ∈ S_5^in, plus (M = 2 only) m', s' ∈ S_0^in | [proved] §7 |
| 7 | The M = 2 region Ω = {c ∈ Ch0 : M = 2} is open, connected, and all critical points are nondegenerate on it | [proved] §7 |
| 8 | δ(s2) joins ω, ω²; δ(s5) joins 1, ω². M = 1 ⇒ figure-eight and Morse–Smale. M = 2 ⇒ theta ⇔ δ(s') joins 1 and ω | [proved] §8 |
| 9 | Weaker form of Conjecture C: 𝒯₃ ⊆ {figure-eight, theta, digon-with-loop, map (5), map (6)}; the dumbbell is excluded | [proved] §8 |
| 10 | **Lemma P for N = 3** (Conjecture conj:P of the paper); hence almost every configuration of 3 points is Morse–Smale | [proved] §9 |
| 11 | Statement B (δ(s') joins 1 and ω for every c ∈ Ω), equivalently Conjecture C | [open]; [numerical] evidence §10 |
| 12 | Conjecture C ⇐ "no saddle connection on Ω" (B') | [proved] §9–10 |
| 13 | Statement B on the walls (points of cl(Ω) with nondegenerate critical points): theta on Π_C, theta at Morse–Smale points of Π_0, only theta or map (5) at Morse–Smale points of Π_60; hence B near the first two kinds of wall points and near the axis | [proved] §10, Prop. 10.1 |
| 14 | Explicit potential in w-coordinates: U∘φ = Σ log\|w − ω^{k−1}\| − 3 log ‖(w, 0) − c‖_{R³} (c in upper half-space coordinates); elementary proof of the barrier property; explicit crossing criteria for lines and for the planar field lines arg(w³ − 1) = const | [proved] §3 Prop. 2′, §5, §10 |

Final verdict: Conjecture C is **not** fully proved. It is reduced to Statement B, a statement about the descending separatrices of one saddle s' over one explicit connected parameter region Ω. B is proved near parts of ∂Ω (Proposition 10.1, and near the dipole axis) and supported by all numerics.

## 1. Conventions

Chart: x = σ(z) = (2 Re z, 2 Im z, |z|² − 1)/(|z|² + 1) (so z = 0 is the south pole, z = ∞ the north pole), antipodal map
ι(z) = −1/z̄, d = great-circle distance, e(x→y) = unit initial tangent of the shorter great-circle arc from x to y
(y ≠ ±x). Rotate so that ∞ ∉ A; p(z) = Π(z − α_i), h(z) := −1/R(z) = z − N p(z)/p'(z) = ι(f(z)).

## 2. Gradient formula (all N)

**Proposition 1** [proved]. For x ∉ A that is not critical,
∇_S U(x) = (N/2) tan(d(x, f(x))/2) · e(x → f(x)),  equivalently  X(x) = −∇_S U(x) = (N/2) cot(d(x, h(x))/2) · e(x → h(x)).
In particular x is critical ⇔ f(x) = x ⇔ h(x) = −x, and h(x) = x ⇔ x ∈ A.

*Proof.* In the chart, U∘σ = V + const with V = log|p| − (N/2) log(1 + |z|²). The metric is 2|dz|/(1 + |z|²), so the
gradient (as a complex number in the chart) is ((1+|z|²)²/4)·2∂V/∂z̄ = ((1+|z|²)²/4)·(conj(p'/p) − Nz/(1+|z|²)).
Put q = conj(p'/p). Then conj R = q/(N − z̄q), and with T_z(u) = (u − z)/(1 + z̄u):
conj R − z = (q(1+|z|²) − Nz)/(N − z̄q), 1 + z̄ conj R = N/(N − z̄q), hence N·T_z(f(z)) = q(1+|z|²) − Nz and
2∂V/∂z̄ = N T_z(f(z))/(1+|z|²). T_z is a rotation of S² with T_z(z) = 0 and T_z'(z) = 1/(1+|z|²) > 0. A rotation maps
the shorter arc from z to f(z) onto the shorter arc from 0 to T_z(f(z)), which is the radial segment in direction
arg T_z(f(z)), and d(z, f(z)) = 2 arctan|T_z(f(z))|. Since dT_z at z is a positive multiple of the identity, the
direction of e(z→f(z)) in the chart is arg T_z(f(z)), the direction of the gradient. Its spherical length is
(2/(1+|z|²))·((1+|z|²)²/4)·N|T_z f(z)|/(1+|z|²) = (N/2) tan(d/2). For the second form use −e(x→y) = e(x→−y) and
tan(d(x,y)/2) = cot(d(x,−y)/2) (d(x,−y) = π − d(x,y)), with −f(x) = ι(f(x)) = h(x). Finally h(z) = z ⇔ p(z) = 0
(h(∞) is finite). ∎

Numerical check of the formula (N = 3, 4, 5, 7): `code_B/check_basic.py`, max relative error 6e−14 [numerical].

## 3. N = 3: conjugacy to 1/w² and the moduli space H³

For N = 3, h(z) = (e1 z² − 2e2 z + 3e3)/(3z² − 2e1 z + e2) (e_k elementary symmetric functions of the α_i). Numerator
and denominator have no common root (a common root would be a double root of p), so deg h = 2. Its fixed points are
the three zeros of p (h(∞) = e1/3 ≠ ∞), each with multiplier h'(a) = 1 − 3 + 3pp''/p'²|_a = −2.

**Lemma 3.1** [proved]. A rational map g of degree 2 whose fixed points are 1, ω, ω², each with multiplier −2, is g(w) = 1/w².

*Proof.* A degree-2 map has three fixed points with multiplicity, so ∞ is not fixed. Write g = P/Q, deg P, Q ≤ 2. Then
P − wQ is a cubic with roots 1, ω, ω²: P − wQ = κ(w³ − 1), κ ≠ 0. Since deg P ≤ 2, Q = −κw² + βw + γ and
P = βw² + γw − κ. At a fixed point ζ, g'(ζ) = (P' − ζQ')(ζ)/Q(ζ) = 1 + 3κζ²/Q(ζ). So g'(ζ) = −2 ⇔ Q(ζ) = −κζ², i.e.
βζ + γ = 0 for three values of ζ, so β = γ = 0 and g = −κ/(−κw²) = 1/w². ∎

**Proposition 2** [proved]. For every configuration of three distinct points, h = φ∘h0∘φ⁻¹ with h0(w) = 1/w² and φ the
Möbius map with φ(1) = a1, φ(ω) = a2, φ(ω²) = a3. (Apply Lemma 3.1 to φ⁻¹∘h∘φ; multipliers are conjugation invariant.)
The Julia set of h is the circumcircle φ(C0) of the configuration (C0 = unit circle). Numerical check:
`code_B/check_basic.py` (500 configurations, max chordal error 3e−14) [numerical].

**Proposition 2′ (the potential in w-coordinates)** [proved]. Let X_c ∈ R^{1,3} be the hyperboloid point of c (§4) and
n(w) := (1 + |w|², 2 Re w, 2 Im w, |w|² − 1). Then
U(φ(w)) = log|w³ − 1| − (3/2) log Q_c(w) + const,  Q_c(w) := −⟨X_c, n(w)⟩ > 0,
so in the w-chart X is a positive multiple of the planar field −∇(log|w³ − 1| − (3/2) log Q_c). *Proof.* Write φ = σ∘M
up to a rotation (which does not change U), M = [[α, β], [γ, δ]] ∈ SL(2, C). Then the chordal distance is
|φ(w) − φ(a)| = 2|w − a|/√(Q(w)Q(a)) with Q(w) = |αw + β|² + |γw + δ|², so U(φ(w)) = Σ_k log|w − ω^{k−1}| − (3/2) log Q(w)
+ const. Moreover 2/Q(w) = 2|M'(w)|/(1 + |M(w)|²) is the conformal factor of g_c in the w-chart, which by the formula for
λ_X in §4 equals λ_X(σ(w))·2/(1 + |w|²) = 2/(−⟨X_c, n(w)⟩). ∎ (Check: `code_B` inline test, 2000 points, direction
error 4e−14 [numerical].) For fixed w the critical-point equation is linear in X_c (two real equations), which gives
Lemma 4.1(a) again. Since X0² − X1² − X2² − X3² = 1, Q_c(w) = A(|w − w_c|² + ρ²) with A = X0 − X3, w_c = (X1 + iX2)/A,
ρ = 1/A; (w_c, ρ) are the upper half-space coordinates of c (ideal boundary Ĉ_w, ball centre = (0, 1)). So, up to an
additive constant,
U(φ(w)) = Σ_k log|w − ω^{k−1}| − 3 log ‖(w, 0) − (w_c, ρ)‖_{R³}:
three unit charges at the cube roots of unity and a charge −3 at the point c of the upper half-space, with logarithmic
interaction in the Euclidean distance of R³.

**Moduli** [proved]. Identify Ĉ with ∂B³ (ball model of H³) by σ; Möbius maps extend to isometries of H³. Put
c := φ⁻¹(0_B) ∈ H³ (0_B = centre of the ball). The round metric pulled back by φ is the visual metric g_c of c, and
J_c := φ⁻¹∘ι∘φ is its antipodal map: J_c(w) is the second endpoint of the geodesic from w through c. Rotating the
configuration replaces φ by Q∘φ (Q ∈ SO(3)) and does not change c; conversely c determines φ up to rotation. So
labelled configurations modulo rotations ≅ H³ (three real parameters). Relabelling replaces φ by φ∘ψ with ψ a Möbius
map permuting {1, ω, ω²} (generated by w ↦ ωw and w ↦ 1/w); a mirror image σ(A) (σ an orientation-reversing isometry of
S²) replaces φ by σ∘φ∘ρ with ρ(w) = 1/w̄ (ρ fixes 1, ω, ω²). All these maps commute with h0. Hence the group D3h
(order 12) generated by w ↦ ωw, w ↦ 1/w, w ↦ w̄ acts on H³, and the skeleton type depends only on the orbit of c.

**Walls and chamber.** The mirror planes of D3h are Π_C (ideal boundary C0, reflection w ↦ 1/w̄) and the vertical planes
Π_0, Π_60, Π_120 with ideal boundaries the lines ℓ_0 = R̂, ℓ_60 = e^{iπ/3}R̂, ℓ_120 = e^{2iπ/3}R̂ (reflections w ↦ w̄,
w ↦ e^{2iπ/3}w̄, w ↦ e^{4iπ/3}w̄; ℓ_0 ∋ 1, ℓ_60 ∋ ω², ℓ_120 ∋ ω). They cut H³ into 12 chambers permuted simply
transitively. Sectors: S_j = {60°j < arg w < 60°(j+1)}, S_j^in = S_j ∩ {|w| < 1}, S_j^out = S_j ∩ {|w| > 1}.
**Ch0** := the chamber on the S_0^out-side of all four planes; in ball coordinates Ch0 = {x3 > 0, 0 < arg(x1 + i x2) < π/3}.
Meaning of the walls: c ∈ Π_C ⇔ the three points lie on a great circle; c ∈ Π_ℓ ⇔ the configuration is isosceles,
symmetric in the great circle φ(ℓ); the vertical axis (edge of all three vertical walls) = D3-symmetric configurations
(equilateral triangle on a latitude circle; "dipoles" z³ = r³). Below, c ∈ Ch0 unless stated otherwise; zeros are
1, ω, ω² (w-coordinates) = a1, a2, a3.

## 4. Critical points as geodesics; the fold point c*(w)

Hyperboloid model: X = (x0, x) with −x0² + |x|² = −1, ball point x/(1 + x0); a boundary point P ∈ S² corresponds to the
null vector p = (1, P). The conformal factor of g_c relative to the standard round metric at P is
λ_X(P) = (1 − |c|²)/|P − c|² = 1/(−⟨X, p⟩) (direct check: |c|² = (x0 − 1)/(x0 + 1), |P − c|² = 2(x0 − P·x)/(1 + x0)).
The geodesic between boundary points P, Q is X(τ) = (e^{−τ}p + e^{τ}q)/√(−2⟨p, q⟩) (unit speed, τ ∈ R), and
λ_{X(τ)}(Q)/λ_{X(τ)}(P) = e^{2τ}.

**Lemma 4.1** [proved]. Let w ∈ Ĉ \ {1, ω, ω²} and γ_w the geodesic from P = σ(w) to Q = σ(h0(w)).
(a) w is a critical point of U_c (i.e. φ(w) is critical) ⇔ c ∈ γ_w.
(b) For c = X(τ) ∈ γ_w, |R'| at the critical point φ(w) equals h0^#_0(w)·e^{2τ}, where
h0^#_0(w) = 2|w|(1 + |w|²)/(1 + |w|⁴) is the spherical derivative of h0 in the standard metric.
(c) Hence, for w ∉ {0, ∞}, with τ*(w) := −½ log h0^#_0(w) and c*(w) := X(τ*(w)): the critical point is a nondegenerate
maximum for τ < τ*(w), degenerate for τ = τ*(w), a nondegenerate saddle for τ > τ*(w). (w = 0, ∞: always a maximum.)

*Proof.* (a) φ(w) critical ⇔ h(φ(w)) = ι(φ(w)) ⇔ h0(w) = J_c(w) ⇔ c lies on the geodesic from w to h0(w).
(b) At a fixed point z of f, |R(z)| = |z|, so |R'(z)| equals the spherical derivative R^#(z) = h^#(z) (h = −1/R). Conjugating
by the isometry φ: (Ĉ, g_c) → (S², round), h^#(φ(w)) = (h0)^#_{g_c}(w) = h0^#_0(w)·λ_X(Q)/λ_X(P) = h0^#_0(w) e^{2τ}.
(c) follows from (b) and [paper, Thm crit (b)]. ∎

**Key Lemma 4.2** [proved]. For w ∈ Ĉ \ {0, ∞, 1, ω, ω²}: c*(w) ∈ Ch0 ⇔ w ∈ S_0^in.

*Proof.* The spatial part of X(τ*) is a positive multiple of e^{−τ*}P + e^{τ*}Q, hence of V := P + Q/h0^#_0(w). With
P = (2w, |w|² − 1)/(1 + |w|²) and Q = σ(1/w²) = (2w̄², 1 − |w|⁴)/(1 + |w|⁴) (horizontal parts written as complex
numbers) one gets, for w = ρe^{iθ},
(1 + |w|²)·V = ( ρ(2e^{iθ} + e^{−2iθ}),  −(ρ − 1)³(ρ + 1)/(2ρ) ).
Ch0 = {x3 > 0, 0 < arg(x1 + ix2) < π/3} is a cone, so c*(w) ∈ Ch0 ⇔ ρ < 1 and ψ(θ) := arg(2e^{iθ} + e^{−2iθ}) ∈ (0, π/3)
mod 2π. (2e^{iθ} + e^{−2iθ} ≠ 0 since |2e^{iθ}| > |e^{−2iθ}|.) With u = e^{3iθ},
ψ'(θ) = Re((2u − 2)/(2u + 1)) = (2 − 2 cos 3θ)/|2u + 1|² ≥ 0, with equality only at θ ∈ (2π/3)Z, and ψ(kπ/3) = kπ/3
(the value at θ = kπ/3 is 3e^{ikπ/3} for k even and e^{ikπ/3} for k odd). So the lift ψ is a nondecreasing homeomorphism
mapping each interval (kπ/3, (k+1)π/3) onto itself, and ψ(θ) ∈ (0, π/3) mod 2π ⇔ θ ∈ (0, π/3) mod 2π. ∎

Hence **Σ0 := {c ∈ Ch0 : U_c has a degenerate critical point} = c*(S_0^in)**, the image of a 2-dimensional set under a
smooth map: a null set; every degenerate critical point of a configuration in Ch0 lies in S_0^in.
Numerical check: `code_B/check_fold.py` and the inline test reported in §11 (2000 random w: at c*(w) the point w is
critical with ||R'| − 1| ≤ 2e−13; c*(w) ∈ Ch0 ⇔ w ∈ S_0^in with 0 mismatches) [numerical].

## 5. Barriers

**Barrier Lemma 5.1** [proved] (any N). Let Γ ⊂ S² be a round circle that is not a great circle and D the open cap of
radius < π/2 bounded by Γ. If x ∈ Γ \ A and h(x) ∈ D̄, then X(x) ≠ 0 and X(x) points strictly into D.

*Proof.* D̄ lies in an open hemisphere, so −x ∉ D̄; with h(x) ≠ x this gives h(x) ≠ ±x, and by Proposition 1 X(x) is a
positive multiple of v = e(x→h(x)). Write D = {n·y > κ}, 0 < κ < 1, γ(t) = x cos t + v sin t, and let 0 < d < π be the
distance from x to y = h(x). The function g(t) = n·γ(t) − κ = κ(cos t − 1) + (n·v) sin t satisfies g(d) ≥ 0. If n·v ≤ 0
then g < 0 on (0, π), a contradiction. So n·v > 0. ∎

For N = 3 and K ∈ {C0, ℓ_0, ℓ_60, ℓ_120}: h0(K) ⊂ K, so h(φ(K)) ⊂ φ(K). φ(K) is a great circle iff c ∈ Π_K. The small cap
of φ(K) is φ of the side of K whose closure is the ideal boundary of the half-space of H³ \ Π_K not containing c (in the
ball model centred at c the plane misses the centre). For c ∈ Ch0 the small side of every K is the side not containing
S_0^out: in = {|w| < 1} for C0; Im w < 0 for ℓ_0; {60° < arg w < 240°} for ℓ_60; {120° < arg w < 300°} for ℓ_120.

**Corollary 5.2** [proved]. For c ∈ Ch0 the descending flow (in w-coordinates) crosses C0 from out to in, and the six
rays as follows: ray 0°: S_0→S_5; 60°: S_0→S_1; 120°: S_1→S_2; 180°: S_2→S_3; 240°: S_4→S_3; 300°: S_5→S_4. There is
no critical point on the four circles; each trajectory crosses each circle at most once. At w = 0 and w = ∞ (on all
three lines; h0 swaps them) the field points into S_3; at −1, −ω², −ω (on C0 and one line) it points into S_3^in,
S_1^in, S_4^in respectively. The points 0, ∞ are critical iff c is on the vertical axis.

Remark (direct check via Proposition 2′) [proved]. Write Ψ = U∘φ = log|w³ − 1| − (3/2) log D, D = |w − w_c|² + ρ², and
R² = |w_c|² + ρ². On C0, Re(w·3w²/(w³ − 1)) = 3/2 (since Re(1/(1 − z)) = 1/2 for |z| = 1), so with x = Re(w̄ w_c) the
outward radial derivative is ∂_rΨ = 3/2 − 3(1 − x)/(1 + R² − 2x), which is > 0 iff R² > 1, i.e. iff c is above Π_C: the
descending flow crosses C0 inwards at every point. On a line ℓ through 0 at angle 0°, 60° or 120° (unit normal n),
w³ is real, so the term log|w³ − 1| has zero normal derivative and −∂_nΨ = −3 Re(n̄ w_c)/D: the line is crossed towards
the side not containing w_c, at every point.

Order of regions (descending): out → in; S_0 → S_1 → S_2 → S_3 and S_0 → S_5 → S_4 → S_3. Zeros: 1 on ray 0°/C0 (corner
of S_0, S_5), ω on ray 120° (corner of S_1, S_2), ω² on ray 240° (corner of S_3, S_4).

## 6. Exclusion lemma and region counts

**Lemma 6.1 (exclusion)** [proved]. For c ∈ Ch0 there is no critical point in S_1, S_3, S_4, and every critical point
in S_2 has 150° < arg w < 180°.

*Proof.* If w is critical then h0(w) = J_c(w). J_c maps the small cap of each barrier into the complement of its
closure (antipodal caps of radius < π/2 are disjoint). So w and h0(w) are never both on the small side of one barrier.
h0 maps S_0, S_3 → S_4 ∪ S_5; S_1, S_4 → S_2 ∪ S_3; S_2, S_5 → S_0 ∪ S_1 (arg h0 = −2 arg). Small sides of the lines:
ℓ_0: S_3, S_4, S_5; ℓ_60: S_1, S_2, S_3; ℓ_120: S_2, S_3, S_4. S_1 and S_2 ∪ S_3 are small for ℓ_60; S_3 and S_4 ∪ S_5 are
small for ℓ_0; S_4 and S_2 ∪ S_3 are small for ℓ_120; for w ∈ S_2 (small for ℓ_60), h0(w) must avoid S_1, i.e. lie in S_0,
which means arg w ∈ (150°, 180°). ∎

**Lemma 6.2 (counts)** [proved]. For c ∈ Ch0 with isolated critical points, let n(r) be the sum of the indices of the
critical points in the region r (nondegenerate: maximum +1, saddle −1). Then n(S_0^out) = 1, n(S_2^in) = n(S_5^in) = −1,
and n(r) = 0 for the nine other regions.

*Proof.* Call a union D of closed regions a down-set if its interior is a disc and each barrier arc of ∂D is crossed
into D (Corollary 5.2). Attach to D the trapping discs D_i (F2) of the zeros lying on ∂D; the field points strictly
into the resulting disc D' everywhere on ∂D' (at the corners 0, ∞, −1, −ω², −ω as well, by Corollary 5.2), D' \ D
contains no critical point, and each zero is an index +1 singularity (the field points inward on ∂D_i). Poincaré–Hopf
gives n(D) = 1 − #(zeros in D̄). Down-sets: S_3^in (zeros ω²) → n = 0; S_2^in ∪ S_3^in (ω, ω²) → n(S_2^in) = −1;
S_4^in ∪ S_3^in (ω²) → n(S_4^in) = 0; S_1^in ∪ S_2^in ∪ S_3^in (ω, ω²) → n(S_1^in) = 0; S_5^in ∪ S_4^in ∪ S_3^in (1, ω²)
→ n(S_5^in) = −1; the closed unit disc (three zeros) → n(S_0^in) = −2 − (0 − 1 + 0 + 0 − 1) = 0. The same down-sets with
both in- and out-parts (closed sectors from 0 to ∞, bounded by two rays) give n(S_j^out) = 0 for j = 1,…,5, and the
whole sphere (n = 2 − 3 = −1) gives n(S_0^out) = 1. ∎

## 7. Theorem A

**Theorem A** [proved]. Let c ∈ Ch0 \ Σ0 (all critical points are then nondegenerate). Then exactly one of:
(M = 1) the critical points are a maximum m0 ∈ S_0^out and saddles s2 ∈ S_2^in, s5 ∈ S_5^in;
(M = 2) the critical points are m0 ∈ S_0^out, s2 ∈ S_2^in, s5 ∈ S_5^in, and a maximum m' and a saddle s', both in S_0^in.
Moreover Ω := {c ∈ Ch0 : M = 2} is open and connected, Ω ∩ Σ0 = ∅, and Ω = {c ∈ Ch0 : U_c has a nondegenerate
maximum in S_0^in}.

*Proof.* (i) *Counts are locally constant.* Fix a region r ≠ S_0^in. For c ∈ Ch0 all critical points in r are
nondegenerate (Key Lemma 4.2) and there are none on ∂r (Corollary 5.2; near the zeros |X| → ∞ by (F2)). By the
implicit function theorem each persists, staying in r, for c' near c; and a critical point of c' in r̄ near no such
continuation would accumulate (as c' → c) at a critical point of c in r̄, i.e. in r, where uniqueness of the
continuation contradicts it. So N_r(c) := #(critical points in r) is locally constant, hence constant on the connected
set Ch0.
(ii) *Reference value.* Let c_ax be a point of the vertical axis above Π_C at hyperbolic height s > 0; the configuration
is the dipole a_k = e^{−s}ω^{k−1} and in w-coordinates its critical points are the maxima 0 and ∞ (superattracting:
R = −z²/r³ in the chart, |R'| = 0) and the saddles e^{−2s}e^{iπ(2k+1)/3} (|R'| = 2). For c ∈ Ch0 near c_ax the five
points persist nearby. The one near ∞ is the only critical point in out; by Lemma 6.2 a region containing only one
maximum has n = 1, so it lies in S_0^out. The saddles near the rays 60°, 180°, 300° lie in S_0^in, S_2^in, S_5^in
(S_1, S_3, S_4 are excluded by Lemma 6.1). Since n(S_0^in) = 0 and S_0^in contains a saddle, the maximum near 0 lies in
S_0^in. So N_r = 1 for r ∈ {S_0^out, S_2^in, S_5^in} and N_r = 0 for the other eight regions r ≠ S_0^in.
(iii) *S_0^in.* By (F1) there are at most 5 critical points, so N_{S_0^in} ≤ 2; for c ∉ Σ0 they are nondegenerate with
index sum n(S_0^in) = 0, so S_0^in contains nothing or one maximum and one saddle. The types of m0, s2, s5 are those of
the reference (types do not change along continuation of nondegenerate points).
(iv) *Ω.* If c ∈ Ch0 has a nondegenerate maximum in S_0^in, then (F1) (at most two critical points that are maxima or
degenerate; m0 is one) excludes degenerate critical points, so c ∉ Σ0 and M = 2. Conversely M = 2 gives m' ∈ S_0^in.
Let D2 := {(w, τ) : w ∈ S_0^in, τ < τ*(w), X_w(τ) ∈ Ch0} and Φ(w, τ) := X_w(τ) (point of γ_w). By Lemma 4.1(c),
Ω = Φ(D2). For fixed w the fibre is an interval: Ch0 is an intersection of half-spaces bounded by totally geodesic
planes, hence geodesically convex; it is nonempty because c*(w) ∈ Ch0 (Key Lemma) and Ch0 is open. D2 is open, projects
onto the connected set S_0^in and has connected fibres, so it is connected; thus Ω = Φ(D2) is connected. Ω is open
because Φ is a local diffeomorphism on D2 (the critical point is nondegenerate there, so it depends smoothly on c). ∎

Remark. Theorem A says that, up to relabelling and mirror image, the whole critical set is pinned to explicit regions
cut out by the circumcircle and the three circles through one point a_k and the two critical points φ(0), φ(∞) of h;
the only freedom is the presence of the extra pair, which is born and dies only in S_0^in, across the explicit
fold surface Σ0 = c*(S_0^in). Numerics: in 3000 random configurations (137 with M = 2), after normalisation to Ch0, all
critical points were in the predicted regions (`code_B/explore_regions.py`) [numerical].

## 8. Separatrices; the weaker form of Conjecture C

**Tube Lemma 8.1** [proved]. Let D be a down-set (as in the proof of Lemma 6.2), D' the disc obtained by attaching the
trapping discs, and suppose D̄ contains exactly two zeros a ≠ b and D contains exactly one critical point, a
nondegenerate saddle s. Then one descending separatrix of s ends at a and the other at b.

*Proof.* D' is forward-invariant, and every trajectory in D' converges to a, b or s. Each ascending separatrix of s,
followed backwards in time, leaves D' (it cannot converge backwards to a critical point of D': the only one is s) and
never returns (the complement of D' is backward-invariant). So W := e_s ∩ D' is a cross-cut of the disc D' through s,
and D' \ W has two components D1, D2, each forward-invariant. Points of D_k converge to zeros, so (basins are open, D_k
is connected) D_k lies in one basin B(z_k), and z_k ∈ D_k (the limit lies in D̄_k, zeros are interior to D' and not on
W). The descending separatrices leave s into D1 and D2 and end at z1 and z2. Each of a, b lies in D1 or D2 and its
basin contains a neighbourhood of it, so {z1, z2} = {a, b}. ∎

**Corollary 8.2** [proved]. Let c ∈ Ch0 \ Σ0.
(a) δ(s2) joins ω and ω², δ(s5) joins 1 and ω² (Tube Lemma with D = S_2^in ∪ S_3^in, resp. S_5^in ∪ S_4^in ∪ S_3^in,
which by Theorem A and Lemma 6.1 contain no critical point other than s2, resp. s5).
(b) If M = 1, there is no saddle connection, the configuration is Morse–Smale, G is the path ω — ω² — 1 and K is the
figure-eight.
(c) If M = 2, the only possible saddle connections are descending separatrices of s' converging to s2 or s5. If there
is none, δ(s') lies in the closure of the region T0 of the unit disc bounded by δ(s5), δ(s2) and the arc of C0 from 1
to ω through e^{iπ/3} (δ(s') cannot cross C0 outwards nor cross δ(s2), δ(s5)), and the type is determined by its
endpoints:

| endpoints of δ(s') | zero graph G | skeleton (paper's Figure fig:six) |
|---|---|---|
| {1, ω} | triangle | (2) theta |
| {1, ω²} or {ω, ω²} | path with a doubled edge | (3) digon with a loop |
| {ω², ω²} | star with centre ω², plus a loop at ω² enclosing no zero | (5) |
| {1, 1} or {ω, ω} | path plus a loop at an end vertex | (6) |

A loop δ(s') ∪ {a} lies in T̄0 and meets ∂T0 only at a, so its interior lies in T0 and contains no zero. In the
dumbbell (4) the zero-graph loop is dual to the isthmus and separates the two leaves; here the leaves 1, ω are both
outside the loop. So the dumbbell never occurs.

**Theorem 8.3 (weaker form of Conjecture C)** [proved]. 𝒯₃ ⊆ {(1) figure-eight, (2) theta, (3) digon with a loop,
(5), (6)}. More precisely, for almost every configuration (after relabelling and mirror image, c ∈ Ch0 \ (Σ0 ∪ E),
E null by §9): if M = 1 the type is the figure-eight, and if M = 2 it is given by the table above.

## 9. Lemma P for N = 3

**Theorem P3** [proved]. Conjecture conj:P of the paper holds for N = 3. Hence (paper, Corollary cor:conditional) almost
every configuration of three points is Morse–Smale.

*Proof.* Step 1 (reduction to Ω). Let W be a nonempty connected open set of configurations with nondegenerate critical
points and saddles s(A), s'(A) such that for every A ∈ W some descending separatrix of s(A) is an ascending separatrix
of s'(A). The map A ↦ c(A) ∈ H³ is a submersion (quotient by SO(3)), hence open; the walls are nowhere dense; so c(W)
contains a ball B inside one open chamber, and applying an element of D3h (relabelling and/or mirror image, which
preserve nondegeneracy and saddle connections) we may assume B ⊂ Ch0. Each c ∈ B has a saddle connection; by Corollary
8.2(b) M = 2, i.e. B ⊂ Ω, and by Corollary 8.2(a),(c) the connection is a descending separatrix of s' converging to s2
or s5. So E := {c ∈ Ω : some descending separatrix of s'(c) converges to s2(c) or s5(c)} has nonempty interior.

Step 2 (E is closed in Ω). Let c_n ∈ E, c_n → c ∈ Ω. Near c the two descending separatrices of s' can be labelled
continuously (half-lines of the descending eigenline); pass to a subsequence with a fixed label b and a fixed target
s_k. The separatrix b(c) converges to a zero, to s2 or to s5. If to a zero a, it enters a disc around a on whose
boundary the field points strictly inwards for all configurations near c (F2 and continuity), so b(c_n) does too for
large n and converges to a: contradiction. If to s_j with j ≠ k: s_j is hyperbolic, so for large n the separatrix
b(c_n) either converges to s_j or leaves a neighbourhood of s_j close to a descending separatrix of s_j, which ends at a
zero (Corollary 8.2(a)); in both cases it does not converge to s_k. So b(c) converges to s_k and c ∈ E.

Step 3 (local structure). Let c ∈ E. For each pair (b, s_k) connected at c, the construction in the paper's proof of
cor:conditional (flow box, transversal analytic arc Σ, real-analytic dependence of the local unstable manifold of s'
and stable manifold of s_k on the configuration [CFL03]) gives a connected neighbourhood B_c and a real-analytic Δ on
B_c with: (b, s_k) connected at c' ⇔ Δ(c') = 0. Pairs not connected at c stay unconnected near c (argument of Step 2).
So E ∩ B_c is the union of at most two real-analytic zero sets.

Step 4 (V := int E is open and closed in Ω). If c ∈ cl(V) ∩ Ω, then c ∈ E (Step 2) and V ∩ B_c is a nonempty open set
inside at most two analytic zero sets; one of the functions vanishes on an open set, hence on the connected B_c; so
B_c ⊂ E, B_c ⊂ V and c ∈ V. Since Ω is connected (Theorem A), V = ∅ or V = Ω.

Step 5 (a point of Ω \ E). Let c_ax be on the vertical axis above Π_C. For the dipole, the reflection in ℓ_60
(w ↦ e^{2iπ/3}w̄, which commutes with h0 and with J_{c_ax}) is a symmetry of the flow fixing ray 60°. The saddle on ray
60° has its Hessian eigenlines along and across ℓ_60. A descending separatrix along ray 60° would have to run outwards
to e^{iπ/3} ∈ C0 (impossible: C0 is crossed only inwards, c_ax ∉ Π_C) or inwards to the maximum 0 (impossible); there is
no other critical point on ray 60°. So the two descending separatrices are exchanged by the reflection, which swaps 1
and ω and fixes ω²: they end at {1, ω} or both at ω². In the second case the rotation w ↦ ωw (a symmetry of the dipole)
makes all three saddles loop saddles and G would be three disjoint loops, but G is connected. So they end at 1 and ω.
For c ∈ Ch0 close to c_ax, the continuation s' of this saddle (Theorem A(ii)) has its descending separatrices ending at
1 and ω (trapping discs and continuity), so c ∈ Ω \ E. Hence V ≠ Ω, V = ∅, contradicting Step 1. ∎

Remark. Steps 2–4 also show directly that E is a null set (locally a finite union of zero sets of real-analytic
functions that do not vanish identically), and Σ0 and the walls are null; with Corollary 8.2(b) this gives again that
almost every configuration of three points is Morse–Smale.

## 10. Statement B (the remaining gap)

**Statement B** [open]. For every c ∈ Ω the descending separatrices of s' end at 1 and at ω.

* [proved] B ⇒ Conjecture C (Theorem 8.3 and the table). Conversely Conjecture C ⇒ B on Ω \ E: the set of c ∈ Ω \ E with
  endpoints {1, ω} and its complement in Ω \ E are both open, and an open null set is empty.
* [proved] (B') "E = ∅" ⇒ B: if E = ∅ the endpoint pair is locally constant on the connected set Ω and equals {1, ω}
  near the axis (Step 5 of §9). So Conjecture C follows from: *no descending separatrix of s' ever converges to s2 or s5*.
* [proved] Equivalent forms of theta for c ∈ Ω \ E: δ(s') = {1, ω} ⇔ deg m' = 3 ⇔ each of e_{s'}, e_{s2}, e_{s5} has one
  branch ending at m' ⇔ the face A(m') of G touches all three zeros. (A(m0) ⊃ out, since out is backward-invariant and
  contains no critical point other than m0; so A(m0) always touches all three zeros.)
* [numerical] Evidence for B: (i) 3000 configurations with independent uniform points: 137 with M = 2, all with
  δ(s') = {1, ω} (`explore_regions.py`); (ii) 300 parameters sampled inside Ω through Φ(D2) (w uniform in S_0^in,
  τ ∈ (τ_0(w), τ*(w)) with extra weight near both ends): 299 theta; the remaining sample lies at relative distance
  ~1e−5 from Σ0 (|R'(m')| = 1 − 9e−8) where the root finder merged m' and s' (artefact, not a counterexample)
  (`sample_omega.py`); (iii) probes at distances 1e−2 … 1e−6 from Σ0 along several rays: theta (`fold_probe.py`).
  Observed refinement: one separatrix of s' stays in S_0^in and ends at 1; the other crosses ray 60° into S_1^in
  (sometimes continuing into S_2^in) and ends at ω.
* Structure at the fold [numerical, with an elementary argument]: on Σ0 the merging pair is born on the skeleton, not
  inside a basin: the parabolic sector of the saddle-node absorbs one ascending separatrix of s2 and one of s5 (an open
  condition), so that just after the birth m' has degree 3. A generic birth inside a basin would instead create a loop
  saddle (maps (5)/(6)); this does not happen in any probe.

**Proposition 10.1 (Statement B on the walls of Ω)** [proved]. Let c be a point of the closure of Ω in H³ at which all
critical points are nondegenerate.
(a) If c ∈ Π_C (the three points on a great circle) and c is on no vertical wall, then c is Morse–Smale of type theta.
(b) If c ∈ Π_0 (isosceles with apex a1), c ∉ Π_C, c off the axis, then either s5 is the mirror image of s' under
w ↦ w̄, or c is not Morse–Smale. In the first case, if c is Morse–Smale, its type is theta.
(c) If c ∈ Π_60 (isosceles with apex a3), c ∉ Π_C, c off the axis, then m0, m', s' lie on ray 60° and s2, s5 are
exchanged by w ↦ e^{2iπ/3}w̄. If c is Morse–Smale, δ(s') ends at {1, ω} or twice at ω², so the type is theta or (5).
Consequently Statement B holds on a neighbourhood in Ω of every point as in (a) and of every Morse–Smale point as in (b).

*Proof.* Write c = lim c_n with c_n ∈ Ω. As in Theorem A(i), every critical point of c_n accumulates at a critical point
of c, and each (nondegenerate) critical point of c has a unique continuation. So c has exactly five critical points, the
limits of m0, m', s', s2, s5 (same types), lying in the closures of S_0^out, S_0^in, S_0^in, S_2^in ∩ {arg ≥ 150°},
S_5^in. The barriers K not containing c in their plane Π_K keep their small sides (c is on the Ch0-side of Π_K), so no
critical point lies on them. The wall's reflection g fixes c, so it permutes the critical points and preserves types,
and its mirror circle L is invariant under the flow, with Hessian eigenlines along and across L at critical points on
L [paper, Lemma lem:sym(c)]. On L minus the zeros, U|L → −∞ at the ends, its critical points are the critical points of U
on L, nondegenerate for U|L, so along each such open arc local maxima and minima of U|L alternate, starting and ending
with a maximum; a saddle of U on L that is a local maximum of U|L has its descending separatrices along L.
(a) g = (w ↦ 1/w̄), L = C0, the lines are barriers, g preserves every open sector. S_2 and S_5 contain one critical point
each, and s' is the only saddle in S_0, so s2, s5, s' ∈ C0. Along the great circle φ(C0) with arc length θ,
U = Σ_j log(2|sin((θ − θ_j)/2)|) is strictly concave on each arc between consecutive points of A, so each of the arcs
(1, ω), (ω, ω²), (ω², 1) of C0 contains exactly one critical point: s', s2, s5 respectively (args in (0°, 60°),
[150°, 180°), (300°, 360°)). Hence m0, m' ∉ C0. By [paper, Lemma lem:arc(i)] δ(s'), δ(s2), δ(s5) are the half-arcs,
ending at {1, ω}, {ω, ω²}, {ω², 1}: no saddle connection, and G is the triangle (theta).
(b) g = (w ↦ w̄), L = R̂; C0, ℓ_60, ℓ_120 are barriers. g(s2) has argument in [180°, 210°], where s2 is the only
critical point, so s2 ∈ (−1, 0). g(m0) is a maximum in cl(S_5^out), and cl(S_5^out) ∩ cl(S_0^in) = {1}, so g(m0) = m0
∈ (1, ∞); similarly g(m') = m' ∈ (0, 1). Either g(s') = s5 (first case), or g(s') = s', g(s5) = s5 and s', s5 ∈ (0, 1).
In the latter case L \ {1} carries the five critical points in the order m0, s2, then m', s', s5 in some order on
(0, 1) (0 and ∞ are not critical off the axis); alternation forces max, min, max, min, max, so the saddle in the third or
fifth position is a local maximum of U|L, and its descending separatrix along L towards the fourth point converges to
that saddle: a saddle connection. In the first case, if c is Morse–Smale, δ(s5) at c ends where it ends at nearby
c' ∈ Ω (trapping discs), i.e. at {1, ω²} (Corollary 8.2(a)), and δ(s') = g(δ(s5)) ends at {1, ω}: theta.
(c) g = (w ↦ e^{2iπ/3}w̄), L = ℓ_60 (arg ↦ 120° − arg; S_0 ↔ S_1, S_2 ↔ S_5); C0, ℓ_0, ℓ_120 are barriers. g(m0) is a
maximum in cl(S_1^out) and cl(S_1^out) ∩ cl(S_0^in) ⊂ C0, so g(m0) = m0; g(m') ∈ cl(S_1^in) forces g(m') = m'; g(s')
∈ cl(S_1^in) cannot be s2 (arg ≥ 150°) or s5 (cl(S_5^in) ∩ cl(S_1^in) = {0}), so g(s') = s'; and g(s2) = s5 since s2
∉ L. On L \ {ω²} the critical points are m', s', m0 (in some order along ray 60°, with m0 outside C0), and alternation
makes s' the local minimum of U|L between the maxima m' and m0. So the descending eigenline of s' is across L, its two
descending separatrices are exchanged by g, and if they end at zeros these are {z, g(z)} with z ∈ {1, ω, ω²}, g
swapping 1, ω and fixing ω². The last sentence of the Proposition follows from structural stability of Morse–Smale
configurations (trapping discs). ∎

So the closure of a hypothetical non-theta component of Ω \ E could meet ∂Ω only at the fold Σ0, at points of Π_60
(map (5)), at non-Morse–Smale points of Π_0, at wall points with a degenerate critical point or lying on two walls, or
at the ideal boundary (collisions). The dipole axis is covered by Step 5 of §9.

**Failed attempts** [failed].
1. Energy: U(s') < min(U(s2), U(s5)) would exclude connections, but it is false near Σ0 (theta there forces e_{s2},
   e_{s5} to end at m' ≈ s', hence U(s') > U(s2), U(s5)).
2. Areas: in the loop cases A(m') ⊂ in touches one zero, so its area is ≤ (2/3)π (≤ π/3 if both separatrices stay in
   S_0^in); I found no lower bound for area A(m').
3. The trajectory through w = 0 (critical point of h0) descends into S_3^in and ends at ω², and ascends into S_0^in.
   If it ends at m', the loops at 1 and ω (map (6)) are excluded; I could not prove that it ends at m'.
4. Fatou: under iteration of f each of m0, m' attracts one of the critical points 0, ∞ of f; this concerns iteration,
   not the gradient flow, and gave nothing.
5. Further barriers from h0: the only circles with h0(K) ⊂ K are C0, ℓ_0, ℓ_60, ℓ_120; the bisecting rays at 30°, 150°,
   330° are mapped by h0 into barrier lines, and they are crossed one way when c is on the axis, but not for general
   c ∈ Ch0: both crossing directions occur on one ray for a single c [numerical] (`code_B/test_bisectors.py`).
6. On Π_60 the cases theta / (5) of Proposition 10.1(c) have the same structure on the mirror line (m', s', m0 in this
   order on ray 60°) and both are consistent with all invariant regions I could find; no contradiction for (5).

**Possible routes.** (a) More barriers: a curve Γ is crossed one way iff for all x ∈ Γ the point h(x) lies on a fixed
side of the g_c-great circle tangent to Γ at x; c-dependent curves inside S_0^in ∪ S_1^in separating s' from s2 and s5
would prove (B'). A sharper version [proved implication]: if Γ is a simple arc in the unit disc with endpoints on C0,
the region R between Γ and the arc of C0 through 1, e^{iπ/3}, ω contains s' and no other critical point, ω² ∉ R̄, and Γ
is crossed only into R, then R is a down-set and the Tube Lemma gives δ(s') = {1, ω}, i.e. theta. For straight lines
Proposition 2′ makes the crossing condition explicit [proved]: on L = {Re(w e^{−iθ}) = r} the flow crosses in the
direction e^{iθ} at w iff κ_L > Q_c(w)·Re(e^{iθ}w²/(w³ − 1)), where κ_L := (X0 − X3) r − Re(e^{−iθ}(X1 + iX2)) is
constant along L (X_c = (X0, X1, X2, X3)). More generally [proved, from Proposition 2′]: on a field line
Γ = {arg(w³ − 1) = const} of the planar potential log|w³ − 1| the planar part of the field is tangent, so the flow
crosses Γ at w towards the side of the tangent line of Γ at w that does not contain w_c; the mirror lines are the
straight field lines through 0. This turns barrier questions into convexity questions about these explicit curves
relative to the point w_c; I did not carry this out.
[numerical] (`code_B/barrier_circles.py`, 12 parameters sampled in Ω): straight lines Re(w e^{−iθ}) = r (θ ≈ 60°–75°)
or circles through a point of C0 ∩ S_5, a point of C0 ∩ S_2 and a point of the segment [m', s'] give such an R for 5
of 12 samples (those with m' near 0); for the others (m' near C0 or near the fold) circles through 1 and ω come within
a cosine margin of 0.01–0.06 but fail; general curves were not tried.
Blow-up model at the ideal point ∞ of Ω (small, nearly equilateral triangles, critical points at scale ε² near w = 0;
u = w/ε²): the potential becomes F(u) = −Re(u³ + 3κu) − (3/2)|u|² and the descending field 3(ū² + u + κ̄). Write
e^{iπ/3}κ = α + iβ and u = e^{iπ/3}(p + iq). [proved, elementary] On the line {p = r} the normal component of
ū² + u + κ̄ in the direction e^{iπ/3} is q² + (r − r² + α), and every zero has p − p² + α = −q² ≤ 0. So for α > −1/4 the
lines p = r with r² − r < α are crossed only towards p > r, and no critical point lies in the band between them: s'
(p ≈ 1) is cut off from m' (p ≈ 0) and from the two other saddles (p ≈ −1/2). The fold (m' = s') can only occur where
α ≤ −1/4, which is where this barrier family disappears. The passage from the model to Ω (a blow-up limit) is not proved
here. (b) Rigorous computation: Ω is explicitly parametrised by D2 (w ∈ S_0^in, τ_0(w) < τ < τ*(w)), and
only the endpoints of the two separatrices of one saddle must be certified; the obstacles are the non-compact ends of D2
(w → 0, w → C0 or the rays, τ → τ_0(w)) and the fold end τ → τ*(w), where a normal-form argument is needed. (c) Since
the type can change only across the analytic null set E, it would suffice to show that every component of Ω \ E
meets the region near the axis.

## 11. Numerics and code (all [numerical]; no interval arithmetic; nothing here is used in a proof)

Directory `code_B/` (single-threaded Python 3 with numpy/scipy/matplotlib; total size well below 1 MB; images go to /tmp):
* `n3lib.py` — critical points for N = 3 (degree-5 polynomial R*(R(z)) = z in a random chart, Newton polish), Möbius
  helpers, the configuration attached to a parameter.
* `check_basic.py` — gradient formula (N = 3, 4, 5, 7; 200 trials each; max relative error 6.4e−14); conjugacy
  h ∘ φ = φ ∘ h0 (500 trials; 2.9e−14); barrier property on the four circles (300 configurations, 389503 points, 0
  violations).
* `check_fold.py` — fold point c*(w): at c = c*(w), w is critical with ||R'| − 1| ≤ 2e−13 and chordal residual 3e−14;
  c*(w) ∈ Ch0 ⇔ w ∈ S_0^in (2000 random w, 0 mismatches).
* `explore_regions.py` — random configurations, normalisation to Ch0, regions of the critical points, zero graph.
* `scan_chamber.py`, `fold_probe.py` — scans of Ch0 and the skeleton near Σ0.
* `sample_omega.py` — sampling of Ω through Φ(D2).
* `plot_portrait.py` — phase portraits in w-coordinates.
* `test_bisectors.py` — crossing directions of the bisecting rays (negative result, failed attempt 5).
* `barrier_circles.py` — search for barrier lines and circles cutting off s' (route (a) of §10).
* Wall check (inline, same helpers): on Π_0 and Π_60 at sampled points of cl(Ω) the critical points have the symmetric
  positions of Proposition 10.1(b),(c) (twins s', s5 on Π_0; m', s', m0 on ray 60° in this order on Π_60).
Reproduce: `cd code_B && python3 check_basic.py && python3 check_fold.py && python3 explore_regions.py 1 3000 &&
python3 sample_omega.py 1 300`.
