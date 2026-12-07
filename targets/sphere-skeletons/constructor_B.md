STATUS: IN PROGRESS (2026-12-07 23:30 UTC). Constructor B. Third save: Sections 1–7 written (gradient formula, conjugacy, moduli, fold points, barriers, Theorem A). Sections 8–11 (separatrices, Lemma P for N = 3, Statement B, numerics) being written.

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

Final verdict: Conjecture C is **not** fully proved. It is reduced to Statement B, a statement about one saddle in one explicit region.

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

(sections 8–11 follow in the next save)
