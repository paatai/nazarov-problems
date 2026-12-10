# Blind reconstruction D (level 1) — busemann-petty-5-8 (N112), fourth pass

Curated by Paata Ivanisvili

STATUS (2026-12-10 14:00 UTC): complete. R1–R6 reconstructed and proved (§1–§6); exact numerics for R1 and for the key
inequality (Lemma L) in §7; no discrepancy with the statements (§8). Level 1. Read: `targets/ROLES.md`, `blind_statements_D.md`, `NOTE.md`,
`constructor_B.md`, `constructor_C.md`, `AUDIT.md` up to and including "Coordinator's verdict, third pass", and
`blind_reconstruction_C.md` §1 (its monotonicity lemma is quoted below). Not read: `constructor_D.md`, `code_D/`,
`audit_hostile_D.md`, `code_hostile_D/`, the fourth-pass sections of `AUDIT.md`, or the paper. The written proof (`constructor_D.md`)
was not read, so no line-by-line comparison is made here.

| item | verdict | extra hypotheses | verified inputs used |
|---|---|---|---|
| R1 | PROVED; the constant 2 is attained (§7) | none | blind C Lemma 1.1 (monotone normals), polarity |
| R2 | PROVED | none | R1, B Prop 1.2 (with B Lemma 1.1) |
| R3 | PROVED | none (k ≥ 2; uses h ∈ C^{k−1} jets and h ∈ C¹ only) | R2, B Prop 1.2, Lemma L below |
| R4 | PROVED | none beyond the stated jet hypothesis | B Prop 1.2, C Lemma 2.1, Lemma L; for "n = 6 ⟺ r_e = 1": B Prop 2.1 |
| R5 | PROVED | none | R2, R3, R4, C1, C Lemma 1.2 (or R1), B Remark 3.5 |
| R6 | PROVED | h ∈ C² near a and π/2 − a (as stated) | R2, C Lemma 2.1 (k = 1), Lemma L (local form) |

**Mechanism.** The ideas below are my own (level 1).
- (a) *Same-angle Legendre comparison* (Lemma L): 0 ≤ h(γ) − ρ(γ) ≤ Λ|h′(γ)|/h(γ), where Λ is the Lipschitz constant of ρ. It
  costs one derivative of h and needs no change of window.
- (b) Where the support side has a vanishing (k−1)-jet, the Euler form becomes a *causal* k-fold integral based at that point
  (Lemma V). It maps the normal window [c, c+x] exactly onto the radial window [π/2−c−x, π/2−c] and gains x^{k−1} on (η, η′)
  (Lemma E). At the equatorial normal the gain is y^{2k−1}. At the polar normal the global form costs a factor 1/γ on η′ and
  nothing on η (Lemma P).
- (c) For k ≥ 2 the loop normal window → reflected radial window → same normal window → reflected radial window → start closes
  with a factor C x^{2k−2} < 1 on one fixed window. At the two ends the factor is C ε^{2k−2}. There is no iteration and no
  shrinking of windows.
- (d) For k = 1 (n = 4) there is no gain. Under C² the local Lipschitz constant of ρ is small at the tangency, and Gronwall
  closes the loop.

## 0. Conventions and the facts used

- **Angles.** In the meridian plane, e_γ = (sin γ, cos γ), with γ measured from the axis, and e_γ′ = de_γ/dγ. Write h(γ) = h_M(e_γ)
  and ρ(γ) = ρ_M(e_γ), with η = h − 1 and φ = ρ − 1. The normalization R = Z = 1 means h(0) = ρ(0) = h(π/2) = ρ(π/2) = 1.
  n = 2k + 2. Put s = sin γ, t = s², H(s) = h(arcsin s), u = 1/H, g(z) = ρ(arccos z)^{n−1}, f = g − 1,
  w(t) = u(√t) − 1, V(t) = t^{k−1/2} w(t), and F(t) = P_k(0)(g(√t) − 1)/√t.
- **Reflection identity.** For γ′ ∈ [0, π/2], g(sin γ′) = ρ(π/2 − γ′)^{n−1}. So the radial side at the abscissa s = sin γ′ lives
  at the reflected angle π/2 − γ′.
- **Sign changes.** S^-_I and "accumulate" are as in the statements and C §1. S^- depends only on the sign. It is unchanged by
  f ↦ −f and by composition with monotone bijections of intervals. For a bounded interval I, S^-_I = ∞ iff the sign changes
  accumulate at a point of the closure (C §1, compactness).
- **(B1) B Prop. 1.2 with B Lemma 1.1** (verified; hypotheses: n = 2k+2 ≥ 4 and K a (BP5) body of revolution). Re-derived: with
  R = Z = 1, I_k(s) = ((k−1)!/2) J^kψ(t), where ψ(τ) = g(√τ)/√τ is continuous on (0,1] and integrable at 0, and J^k is the
  k-fold Riemann–Liouville integral from 0. So V = I_k/β_k − t^{k−1/2} ∈ C^k(0,1], with derivatives one-sided and continuous
  up to t = 1. Using β_k = (k−1)!/(2P_k(0)) and (d/dt)^k t^{k−1/2} = P_k(0) t^{−1/2}, this gives V^{(k)} = F on (0,1]. Also
  h ∈ C^k(0, π).
- **(C2.1) C Lemma 2.1(a),(c)** (verified). J_k(s) := ∫_0^s f(z)(s²−z²)^{k−1}dz = β_k s^{2k−1}(u(s) − 1). For k ≥ 2,
  J_k′(s) = 2(k−1)s J_{k−1}(s). For k = 1, J_1 = ∫_0^s f = s(u − 1).
- **(BC) Monotonicity of normals** (blind C Lemma 1.1, verified in the third pass). Write u(θ) = (cos θ, sin θ). Let L ⊂ ℝ²
  be a convex body with 0 ∈ int L, let θ_1 < θ_2 < θ_1 + 2π, and let x_i ∈ F(L, u(θ_i)). The unique lifts
  φ_i ∈ (θ_i − π/2, θ_i + π/2) of the polar angles of x_i satisfy φ_1 ≤ φ_2 ≤ φ_1 + 2π.
- **(Lip)** If rB² ⊂ M ⊂ R_0B², then ρ_M is Lipschitz in the angle with constant Λ ≤ R_0²/r. Proof:
  |1/ρ(u) − 1/ρ(v)| = |‖u‖ − ‖v‖| ≤ |u − v|/r.
- **(Diff)** If h is differentiable at γ, then F(M, e_γ) = {x_γ} with x_γ = h(γ)e_γ + h′(γ)e_γ′. This is Schneider,
  *Convex Bodies*, 2nd ed., Cor. 1.7.3, applied to the 1-homogeneous extension. That extension is differentiable at e_γ
  because a convex function with partial derivatives in two independent directions is differentiable (Rockafellar,
  Thm 25.2). The two directions here are radial (by homogeneity) and angular (h′(γ)).

**Lemma L (same-angle comparison).** [proved] Let M ⊂ ℝ² be a convex body with 0 ∈ int M, and let h = h_M be differentiable at
the angle γ. Put σ = γ + arctan(h′(γ)/h(γ)), the polar angle of x_γ, so that |σ − γ| ≤ |h′(γ)|/h(γ). Let Λ_γ be the Lipschitz
constant of ρ on the closed arc between γ and σ. Then
  0 ≤ h(γ) − ρ(γ) ≤ Λ_γ |σ − γ| ≤ Λ_γ |h′(γ)|/h(γ).
In particular |φ(γ) − η(γ)| ≤ Λ|η′(γ)|/h(γ), with Λ the global constant of (Lip).

*Proof.* ρ(γ)e_γ ∈ M gives h(γ) ≥ ρ(γ). Next, ⟨x_γ, e_γ⟩ = h(γ) > 0, so σ − γ ∈ (−π/2, π/2) with tan(σ − γ) = h′/h. Since
x_γ ∈ ∂M, ρ(σ) = |x_γ| = (h² + h′²)^{1/2} ≥ h(γ). Hence h(γ) − ρ(γ) ≤ ρ(σ) − ρ(γ) ≤ Λ_γ|σ − γ|, and |arctan v| ≤ |v|. ∎

No curvature bound and no smoothness of ∂M are needed. The two functions are compared at the same angle, so no window moves.

**Lemma V (causal Volterra form).** [proved] Let n = 2k+2 ≥ 4, let K be (BP5) with R = Z = 1, and let t_0 ∈ (0,1]. Suppose
w^{(j)}(t_0) = 0 for 0 ≤ j ≤ k−1 (one-sided if t_0 = 1). Then for all t ∈ (0, 1]:
  V(t) = ∫_{t_0}^t (t−τ)^{k−1}/(k−1)! · F(τ) dτ,
and, if k ≥ 2,
  V′(t) = ∫_{t_0}^t (t−τ)^{k−2}/(k−2)! · F(τ) dτ.

*Proof.* By Leibniz, V^{(j)}(t_0) = 0 for j ≤ k−1. V is C^k on the closed interval between t_0 and t (B1). Taylor's formula with
integral remainder, together with V^{(k)} = F, gives both formulas. ∎

**Lemma E (Euler bounds on the reflected window).** [proved] Assume the setting of Lemma V with t_0 = sin²c and k ≥ 2, and let
h_max = max h.
- (a) *Interior point*, c ∈ (0, π/2). Fix x_0 > 0 with [c − x_0, c + x_0] ⊂ (0, π/2). Let 0 < x ≤ min(x_0, 1), and let J be
  [c, c+x] or [c−x, c]. Then
    sup_J (|η| + |η′|) ≤ C x^{k−1} sup{|φ(ψ)| : ψ ∈ π/2 − J},
  with C depending only on n, sin(c − x_0), h_max and max ρ.
- (b) *Equatorial normal*, c = π/2. For 0 < y ≤ π/4,
    |η(π/2 − y)| ≤ C y^{2k} m(y),   |η′(π/2 − y)| ≤ C y^{2k−1} m(y),   where m(y) := sup_{ψ∈[0,y]} |φ(ψ)|.

*Proof.* Take γ ∈ J and t = sin²γ. Every τ between t_0 and t equals sin²γ′ with γ′ between c and γ. By the reflection identity,
g(√τ) = ρ(π/2 − γ′)^{n−1} with π/2 − γ′ ∈ π/2 − J, and so
  |F(τ)| ≤ P_k(0) τ^{−1/2} |(1+φ)^{n−1} − 1| ≤ C|φ(π/2 − γ′)|.
- **Case (a).** |t − t_0| ≤ |γ − c| ≤ x, because |d sin²γ/dγ| = |sin 2γ| ≤ 1. Lemma V gives |V| ≤ x^k sup|F| and
  |V′| ≤ x^{k−1} sup|F|.
- **Case (b).** With γ = π/2 − y, |1 − t| = sin²y ≤ y², so |V| ≤ y^{2k} sup|F| and |V′| ≤ y^{2k−2} sup|F|. The window is
  π/2 − [π/2 − y, π/2] = [0, y].
- **Back to η.** w = t^{−(k−1/2)}V and dw/dt = t^{−(k−1/2)}V′ − (k − ½)t^{−(k+1/2)}V, with t bounded below on the windows.
  η = 1/(1+w) − 1 = −w/(1+w) and 1 + w = u = 1/h ≥ 1/h_max, so |η| ≤ h_max|w|. Also η′(γ) = −(dw/dt) sin 2γ/(1+w)², so
  |η′| ≤ h_max² |sin 2γ| |dw/dt|. In case (b), |sin 2γ| = sin 2y ≤ 2y, which gives the extra factor y. ∎

**Lemma P (polar normal, global form).** [proved; no hypothesis] Let n = 2k+2 ≥ 6, K (BP5) with R = Z = 1, and 0 < γ ≤ π/4.
Put q(γ) := sup{|φ(ψ)| : ψ ∈ [π/2 − γ, π/2]}. Then
  |η(γ)| ≤ C q(γ),   |η′(γ)| ≤ (C/γ) q(γ).

*Proof.* In (C2.1) the abscissae are z = sin γ′ ∈ [0, s] with γ′ ∈ [0, γ], and f(z) = ρ(π/2 − γ′)^{n−1} − 1, so |f| ≤ Cq(γ).
- |J_k(s)| ≤ β_k s^{2k−1} sup|f|, so |u − 1| ≤ sup|f|.
- |J_k′| = 2(k−1)s|J_{k−1}| ≤ 2(k−1)β_{k−1} s^{2k−2} sup|f|.
- From u′ = [J_k′ − (2k−1)β_k s^{2k−2}(u−1)]/(β_k s^{2k−1}): |u′(s)| ≤ C_k sup|f|/s.
- Conclude with s = sin γ ≥ 2γ/π, |η| ≤ h_max|u − 1| and |η′| ≤ h_max²|u′|. ∎

**Local Rolle.** [standard] Let f ∈ C¹(I) on an open interval I. Then S^-_I(f′) ≥ S^-_I(f) − 1: between alternating witnesses
w_i < w_{i+1}, the mean value theorem gives ξ_i with sign f′(ξ_i) = sign f(w_{i+1}). Also, if f ∈ C^j near c and the zeros of f
accumulate at c, then f^{(i)}(c) = 0 for i ≤ j: Rolle between distinct zeros, then continuity. This also holds at an endpoint c
of I if f^{(i)} extends continuously to c.

## 1. R1 (same-arc crossing lemma) — PROVED, no extra hypothesis

Convention: u(θ) = (cos θ, sin θ), and U ⊂ ℝ is an open interval (any length). The functions h_M(u(θ)) and ρ_M(u(θ)) are
2π-periodic. Since θ ↦ π/2 − θ is a monotone bijection, the result holds in the meridian convention e_γ as well.

**Theorem R1.** Let M ⊂ ℝ² be a convex body with 0 ∈ int M. Then
  S^-_U(ρ_M − 1) ≥ S^-_U(h_M − 1) − 2   and   S^-_U(h_M − 1) ≥ S^-_U(ρ_M − 1) − 2.

*Proof of the first inequality.* Let L = conv(M ∪ B²). Then h_L = max(h_M, 1) and 0 ∈ int L. Let θ_0 < ⋯ < θ_m be points of U
at which ε_i := sign(h_M(u(θ_i)) − 1) ∈ {±1} alternates.

*Gaps.* We may assume θ_i − θ_{i−1} < 2π for all i. Proceed for i = 1, …, m and replace θ_i by the smallest θ_i − 2πj (j ≥ 0)
that exceeds θ_{i−1}.
- The new point lies in (θ_{i−1}, θ_i] ⊂ U and has the same value by periodicity.
- It is not θ_{i−1} + 2π, because that direction carries the opposite sign.
- It is ≤ the old θ_i < θ_{i+1}, so the order is kept.

*Support points.* If ε_i = +1, pick x_i ∈ F(M, u(θ_i)). Then ⟨x_i, u(θ_i)⟩ = h_M = h_L at u(θ_i), so x_i ∈ F(L, u(θ_i)). Since
|x_i| ≥ ⟨x_i, u(θ_i)⟩ > 1 and x_i ∈ ∂M, we get ρ_M(x_i/|x_i|) = |x_i| > 1. If ε_i = −1, take x_i = u(θ_i). It lies in F(L, u(θ_i)),
because h_L(u(θ_i)) = 1. Its direction is u(θ_i), and ρ_M(u(θ_i)) ≤ h_M(u(θ_i)) < 1.

*Order.* Let φ_i ∈ (θ_i − π/2, θ_i + π/2) be the lift of the polar angle of x_i; for ε_i = −1, φ_i = θ_i. Apply (BC) to each
consecutive pair: φ_i ≤ φ_{i+1} ≤ φ_i + 2π. The directions of x_i and x_{i+1} carry opposite signs of ρ_M − 1, so they differ.
Hence φ_i < φ_{i+1} < φ_i + 2π.

*Interior witnesses stay in U.* For 0 < i < m with ε_i = +1, both neighbours have ε = −1. So θ_{i−1} = φ_{i−1} < φ_i <
φ_{i+1} = θ_{i+1}, and φ_i ∈ U.

*Count.* Delete i = 0 if ε_0 = +1 and i = m if ε_m = +1. The remaining indices are consecutive and at least m − 1 in number. Their
angles φ_i lie in U, increase strictly, and have alternating signs ε_i of ρ_M − 1. So S^-_U(ρ_M − 1) ≥ m − 2. This also covers
S^-_U(h_M − 1) = ∞.

*Second inequality.* M° is a convex body with 0 ∈ int M°, ρ_{M°} = 1/h_M, h_{M°} = 1/ρ_M, and (B²)° = B² (Schneider §1.6). So
sign(ρ_{M°} − 1) = −sign(h_M − 1) and sign(h_{M°} − 1) = −sign(ρ_M − 1). The first inequality for M° is the second inequality
for M. ∎

**Corollary.** For every angle γ*, and also one-sidedly, the sign changes of h_M − 1 accumulate at γ* iff those of ρ_M − 1 do.
Apply R1 on every neighbourhood (or one-sided neighbourhood) U of γ*: an infinite count stays infinite after subtracting 2.

*Remarks.*
- The loss 2 comes only from the two extreme witnesses of type h > 1, whose support points may have polar angles outside U.
- The constant 2 cannot be lowered. The exact test of §7 finds arcs with S^-_U(h−1) − S^-_U(ρ−1) = +2 and others with −2 (an
  example is listed there).
- For a full period, the cyclic version (C Lemma 1.1) has no loss.

## 2. R2 (structure at an interior accumulation point) — PROVED

Setting: n = 2k+2 ≥ 4, (BP5), R = Z = 1. 𝒜 ⊂ [0, π/2] is the set of accumulation points of sign changes of η on (0, π/2).

1. **𝒜 is closed.** If a_j ∈ 𝒜 and a_j → a, then every neighbourhood U of a contains a neighbourhood of some a_j. So
   S^-_{U∩(0,π/2)}(η) = ∞.
2. **Transfer to the reflected radial angle.** Let a ∈ 𝒜 ∩ [0, π/2) and t_a = sin²a. Then sign w(t) = −sign η(arcsin √t), and
   V = t^{k−1/2}w has the sign of w on (0,1]. So the sign changes of V accumulate at t_a: two-sided if a > 0, from the right if
   a = 0. V ∈ C^k on (0,1] (B1). Applying local Rolle k times in neighbourhoods (one-sided at t = 0) of t_a, the sign changes of
   V^{(k)} = F accumulate at t_a. F has the sign of g(√t) − 1 = ρ(arccos √t)^{n−1} − 1. Hence the sign changes of φ accumulate
   at arccos(sin a) = π/2 − a. For a = π/2 the same argument applies one-sidedly at t = 1. All derivatives of V up to order k
   are continuous on (0,1], and the mean value theorem only uses witnesses inside (1−δ, 1); the sign changes of φ then
   accumulate at π/2 − π/2 = 0.
3. **Back to h.** By the Corollary of R1 (one-sided at the ends), the sign changes of η accumulate at π/2 − a. Hence
   π/2 − a ∈ 𝒜, and 𝒜 is invariant under α ↦ π/2 − α, endpoints included: 0 ∈ 𝒜 ⟺ π/2 ∈ 𝒜.
4. **Vanishing jets.** For a ∈ 𝒜 ∩ (0, π/2), the zeros of η accumulate at a: there is a zero between any two alternating
   witnesses. η ∈ C^k near a (B1). Local Rolle gives η^{(j)}(a) = 0 for 0 ≤ j ≤ k. The same holds at π/2 − a ∈ 𝒜 ∩ (0, π/2). ∎

Consequence used below: for c ∈ {a, π/2 − a}, w^{(j)}(sin²c) = 0 for j ≤ k. Indeed w(t) = 1/(1 + η(arcsin √t)) − 1, which is a C^k
function of η composed with a smooth diffeomorphism near sin²c, so Faà di Bruno applies. Lemma V is therefore available at both
points.

## 3. R3 (no interior accumulation, n = 2k+2 ≥ 6) — PROVED

**Theorem R3.** Let k ≥ 2 and let K be (BP5) with R = Z = 1. Then 𝒜 ∩ (0, π/2) = ∅.

*Proof.* Suppose a ∈ 𝒜 ∩ (0, π/2), and let b = π/2 − a ∈ 𝒜 (R2). By R2, Lemma V holds at t_a = sin²a and at t_b = sin²b. Fix
x_0 with [a − x_0, a + x_0] and [b − x_0, b + x_0] inside (0, π/2). For an interval I of angles put
  e(I) = sup_I (|η| + |η′|),   p(I) = sup_I |φ|.
Both are finite, because h ∈ C¹ on compact subsets of (0, π) and ρ is bounded. For 0 < x ≤ min(x_0, 1):
- Lemma E(a) at c = a with J = [a, a+x], whose reflected radial window is [b−x, b]: e([a, a+x]) ≤ C x^{k−1} p([b−x, b]).
- Lemma L at every γ ∈ [b−x, b] (h is differentiable there): p([b−x, b]) ≤ (1 + Λ/h_min) e([b−x, b]).
- Lemma E(a) at c = b with J = [b−x, b], whose reflected radial window is [a, a+x]: e([b−x, b]) ≤ C x^{k−1} p([a, a+x]).
- Lemma L on [a, a+x]: p([a, a+x]) ≤ (1 + Λ/h_min) e([a, a+x]).

Hence e([a, a+x]) ≤ C_* x^{2k−2} e([a, a+x]), with C_* independent of x. For k ≥ 2 and x so small that C_* x^{2k−2} < 1, this gives
e([a, a+x]) = 0. The same chain with J = [a−x, a] and the reflected windows [b, b+x] gives e([a−x, a]) = 0. So η ≡ 0 on
[a−x, a+x], and S^-_{(a−x, a+x)}(η) = 0. This contradicts a ∈ 𝒜. ∎

*Checks on the argument* (the points flagged in the task).
- (i) **Not circular.** Only finiteness of e is used, and the inequality is absorbed on one fixed window.
- (ii) **No shrinking windows.** The windows match exactly. Lemma E sends [a, a+x] to exactly π/2 − [a, a+x] = [b−x, b],
  because the Volterra integral runs over γ′ between a and γ (causality). Lemma L compares h and ρ at the same angle.
- (iii) **Regularity.** Only h ∈ C¹ (for Lemma L) and the (k−1)-jets at a, b (for Lemma V) are used, plus V ∈ C^k from B1.
  Smoothness beyond B Prop 1.2 is not assumed. No curvature bound is needed: the global Lipschitz constant Λ of ρ suffices,
  because the factor x^{k−1} absorbs it.
- (iv) **Case a = b = π/4** is included: the two windows are then [π/4, π/4+x] and [π/4−x, π/4].
- (v) **Role of k ≥ 2.** For k = 1 the Euler step gives no power of x (η′ is of the size of φ), and the loop constant is not
  small. See R6.

*Remark (a by-product).* The same argument gives more. Let O be the interior of {γ ∈ (0, π/2) : h(γ) = 1}. Then O is invariant
under the reflection: h ≡ 1 on an open set gives f ≡ 0 on the reflected set by (B1), so ρ ≡ 1 there, so ∂M contains a circular
arc there and h ≡ 1. At a boundary point c of O in (0, π/2) the k-jet of η vanishes at c and at π/2 − c. The proof above then
gives h ≡ 1 near c, a contradiction. So O = ∅ or O = (0, π/2). This is not needed below.

## 4. R4 (the two ends, n = 2k+2 ≥ 6) — PROVED

**Theorem R4.** Let k ≥ 2, K (BP5) with R = Z = 1, and W_e(x) = u(√(1−x)) − 1 = w(1−x). If ∂_x^j W_e(0) = 0 for 0 ≤ j ≤ k−1, then
h ≡ 1 on [0, ε] and on [π/2 − ε, π/2] for some ε > 0. (By symmetry h ≡ 1 also near π and on the mirror images.)

*Proof.* ∂_x^j W_e(0) = (−1)^j w^{(j)}(1), so Lemma V holds with t_0 = 1. For 0 < ε ≤ π/4 put m(ε) = sup_{[0,ε]}|φ|. It is finite,
nondecreasing, and φ(0) = Z − 1 = 0. The constants C below do not depend on ε.

1. **Equatorial normal ← polar direction** (Lemma E(b)). For y ∈ (0, ε]: |η(π/2 − y)| ≤ C y^{2k} m(y) and
   |η′(π/2 − y)| ≤ C y^{2k−1} m(y).
2. **Equatorial direction ← equatorial normal** (Lemma L at γ = π/2 − y, an interior point of (0, π)).
   |φ(π/2 − y)| ≤ |η(π/2 − y)| + (Λ/h_min)|η′(π/2 − y)| ≤ C y^{2k−1} m(y).
3. **Polar normal ← equatorial direction** (Lemma P). For γ ∈ (0, ε], q(γ) = sup_{y∈[0,γ]}|φ(π/2 − y)| ≤ C γ^{2k−1} m(γ). Hence
   |η(γ)| ≤ C γ^{2k−1} m(γ) and |η′(γ)| ≤ C γ^{2k−2} m(γ).
4. **Polar direction ← polar normal** (Lemma L at γ ∈ (0, ε]). |φ(γ)| ≤ |η(γ)| + (Λ/h_min)|η′(γ)| ≤ C γ^{2k−2} m(γ) ≤
   C ε^{2k−2} m(ε).

So m(ε) ≤ C_* ε^{2k−2} m(ε). For k ≥ 2 and C_* ε^{2k−2} < 1, m(ε) = 0. Then steps 1–3 give η ≡ 0 on [π/2 − ε, π/2] and on
[0, ε]. ∎

*n = 6.* For k = 2 the hypothesis is w(1) = 0, which holds automatically since R = 1, and w′(1) = 0. Since w′(1) = −H′(1)/(2H(1)²)
and H′(1⁻) = R − r_e = 1 − r_e (B Prop. 2.1, n ≥ 5, no smoothness), the hypothesis is exactly r_e = 1. This agrees with the
statement.

*Checks on the argument.*
- **Each end has its own treatment.**
  - At the equatorial normal the hypothesis removes the k integration constants V^{(j)}(1), j ≤ k−1; the one with j = 0 is
    automatic from R = 1. The gain is then y^{2k} (in t, |1 − t| ≤ y²).
  - At the polar normal no hypothesis is needed. The global form (C2.1) is causal from s = 0. It gives no gain on η and costs
    1/γ on η′, which is the scale-invariant behaviour of P_k(δ) noted in B §1.
  - The two Legendre steps lose one power each. Net: 2k − 2 ≥ 2.
- **Windows.** The four windows ([π/2−ε, π/2] normals, [0, ε] polar, [0, ε] normals, [π/2−ε, π/2] polar) are matched exactly by
  causality and same-angle comparison.
- **Regularity.** Lemma L is used only at angles in (0, ε] ∪ [π/2 − ε, π/2), where h ∈ C¹. The endpoint values themselves are
  fixed by the normalization.
- **Consistency with B Theorem 3.2.** The k−1 free formal parameters (E_1, …, E_{k−1}) are exactly the integration constants
  that the hypothesis sets to the ball's values. R4 is the non-formal uniqueness statement behind B's triangular count. Every
  formal pair with the ball's free data is the ball's, and no smoothness is needed.

## 5. R5 (main theorem) — PROVED

**Theorem R5.** For every even n ≥ 6, every origin-symmetric convex body of revolution K ⊂ ℝ^n solving (BP5) is an ellipsoid. No
smoothness is assumed.

*Proof.* Let T = diag(R^{−1}, …, R^{−1}, Z^{−1}). By B Remark 3.5 (GL(n)-invariance of (BP5)), TK is a (BP5) body of revolution
with R = Z = 1. So assume R = Z = 1.
1. **Interior.** 𝒜 ∩ (0, π/2) = ∅ by R3.
2. **Equatorial normal.** Suppose π/2 ∈ 𝒜. The zeros of η accumulate at π/2 from the left, so the zeros of w accumulate at
   t = 1. Since w ∈ C^k(0,1] with derivatives continuous up to 1 (B1), local Rolle at the endpoint gives w^{(j)}(1) = 0 for
   j ≤ k. That is the hypothesis of R4 (j ≤ k−1 suffices). R4 then gives h ≡ 1 on [π/2 − ε, π/2], so
   S^-_{(π/2−ε, π/2)}(η) = 0, a contradiction. Hence π/2 ∉ 𝒜.
3. **Polar normal.** If 0 ∈ 𝒜, then π/2 ∈ 𝒜 by R2, which is impossible. Hence 0 ∉ 𝒜.
4. **Finiteness.** 𝒜 = ∅, so by compactness S^-_{(0,π/2)}(η) < ∞. By C Lemma 1.2 (or R1 with U = (0, π/2)),
   S^-_{(0,π/2)}(φ) < ∞.
5. **Conclusion.** Theorem C1 (even n ≥ 4, R = Z = 1, no smoothness) gives TK = B^n, so K = T^{−1}B^n is an ellipsoid. ∎

*Remarks.*
- (1) For n = 6 the proof does not use Lemma M₆; it implies it (r_e = 1 for every solution, since every solution is an
  ellipsoid). It agrees with C Prop 4.4: if r_e ≠ 1 the signs are definite near the ends, and if r_e = 1, R4 gives h ≡ 1 there.
- (2) The step "π/2 ∈ 𝒜 ⟹ R4's hypothesis" is the key to the ends. Accumulation at π/2 forces the k−1 free jet parameters of
  B Theorem 3.2 to take the ball's values. Once they do, R4 shows that nothing can oscillate there.
- (3) **Every input and its hypotheses.**
  - B Prop 1.2 needs only K to be a (BP5) body of revolution with n even.
  - C Lemma 2.1 needs R = Z = 1.
  - C1 and C Lemma 1.2 need even n ≥ 4, R = Z = 1 and convexity; all are verified by two passes.
  - Blind C Lemma 1.1 is verified, and B Prop 2.1 (n = 6 remark only) is verified.
  - Lemma L, V, E and P are proved above.
  - (Lip), (Diff) and polarity are classical.

## 6. R6 (n = 4 under h ∈ C²) — PROVED

**Theorem R6.** Let n = 4 (k = 1), K (BP5) with R = Z = 1, and h ∈ C²(0, π/2). Then 𝒜 ∩ (0, π/2) = ∅.

*Proof.* Suppose a ∈ 𝒜 ∩ (0, π/2) and b = π/2 − a ∈ 𝒜 (R2). Local Rolle with h ∈ C² gives η = η′ = η″ = 0 at a and at b.

**The equation.** By (C2.1) with k = 1, s(u(s) − 1) = ∫_0^s f, and u(s_a) = 1, so
  s(u(s) − 1) = ∫_{s_a}^s f(z) dz,   (u − 1) + s u′ = f,
and similarly at s_b.

**The local Lipschitz constant is small.** r = h + h″ is continuous with r(a) = 1, so r ∈ [½, 2] on [a − 2x_0, a + 2x_0]. There
x(γ) = h e_γ + h′ e_γ′ is C¹ with dx/dγ = r e_γ′ ≠ 0. The polar angle σ(γ) = γ + arctan(h′/h) is C¹ with σ′ = hr/(h² + h′²) > 0
and σ(a) = a. On the polar angles σ([a − 2x_0, a + 2x_0]), a neighbourhood of a, ρ is C¹ with |ρ′(σ(γ))| = ρ|h′(γ)|/h(γ). Since
η′(a) = 0, the quantity ℓ(x) := sup_{|ψ−a| ≤ 2x} |ρ′(ψ)| tends to 0 as x → 0, and the same holds at b. For |γ − a| ≤ x and x small,
|σ(γ) − γ| ≤ |η′(γ)|/h(γ) ≤ x, because η′ = o(|γ − a|). So the local form of Lemma L gives |φ(γ) − η(γ)| ≤ ℓ(x)|η′(γ)|/h(γ). The
same holds near b.

**The paired system.** For y ∈ [0, x] put A(y) = η(a+y), B(y) = η(b−y), Φ_A(y) = φ(a+y), Φ_B(y) = φ(b−y). At s = sin(a+y), the
abscissae z = sin(a+y′), y′ ∈ [0, y], carry f = (1 + Φ_B(y′))³ − 1. So, with C independent of x:
- |A(y)| ≤ C ∫_0^y |Φ_B| and |A′(y)| ≤ C(|Φ_B(y)| + |A(y)|);
- likewise |B(y)| ≤ C ∫_0^y |Φ_A| and |B′(y)| ≤ C(|Φ_A(y)| + |B(y)|).

The second bounds come from |s u′| ≤ |f| + |u − 1|.

**Closing the loop.** Lemma L (local) gives |Φ_A − A| ≤ 2ℓ|A′| and |Φ_B − B| ≤ 2ℓ|B′|. Take x so small that 2Cℓ(x) ≤ ¼. Then
pointwise in y, |Φ_A| + |Φ_B| ≤ 2(|A| + |B|). So P := |A| + |B| satisfies P(y) ≤ 2C ∫_0^y P, and Gronwall gives P ≡ 0 on [0, x].
The other side (A(y) = η(a−y), B(y) = η(b+y)) is identical. So h ≡ 1 near a, which contradicts a ∈ 𝒜. ∎

*Remarks on R6.*
- C² is used only to make ℓ(x) → 0, and for k = 1 that smallness is what replaces the missing power of x.
- Sketch, not checked in full: h ∈ C¹ (which B Prop 1.2 gives for n = 4) should suffice by a one-sided version.
  - If the normal cone at the tangency point x(a) were a nondegenerate interval [a_1, a_2] ∋ a, then h = cos(· − a) on it. Then
    η < 0 on (a_1, a_2) \ {a}, so the sign changes accumulate only from a side where the cone has no extent.
  - Accumulation at a from the left corresponds, through the k = 1 Euler step and R1, to accumulation at b from the right. One
    then runs the argument on [a−x, a] and [b, b+x], where the one-sided Lipschitz constants of ρ tend to 0.
  - I record this as [sketch].
- R6 does not give n = 4 in full. The ends have no analogue of R4 for k = 1, because the loop gain there is ε^0.

**Remark R6⁺ (n = 4 at the two ends; not requested; [proved here, one pass only]).** Let n = 4, K (BP5) with R = Z = 1, and
suppose ρ′ is Lipschitz near the polar direction 0 and near the equatorial direction π/2. Then h ≡ 1 near α = 0 and near α = π/2.
With R6 (h ∈ C²(0, π/2)) and C1 it follows that K = B⁴. So every (BP5) body of revolution in ℝ⁴ whose meridian has h ∈ C²(0, π/2)
and ρ ∈ C^{1,1} near the two ends is an ellipsoid. In particular this holds when ∂M is a C^∞ (or C²) curve with nonvanishing
curvature on the closed quadrant. Lemma F of `NOTE.md` assumes C^∞ only near the two ends. It is covered only together with the
C¹ version of R6, which is a [sketch].

*Proof.* Run the four steps of R4 with k = 1. No jet hypothesis is needed: Lemma V at t_0 = 1 only uses w(1) = 0, i.e. R = 1. The
two Legendre steps use the local form of Lemma L. By evenness of ρ about 0 and π/2, ρ′ vanishes there, so Λ_γ ≤ C·γ near the
pole and ≤ C·y near the equator. This holds because the arc between γ and σ(γ) stays within distance 2γ (resp. 2y): its
length is ≤ |η′|/h = o(γ).
1. The equatorial step (i) gives |η(π/2−y)| ≤ C y² m(y) and |η′(π/2−y)| ≤ C y m(y). This uses
   s(u−1) = −∫_s^1 f, which follows from J_1(1) = u(1) − 1 = 0, together with s u′ = f − (u − 1).
2. Step (ii): |φ(π/2−y)| ≤ C y² m(y).
3. Step (iii): |η(γ)| ≤ C γ² m(γ) and |η′(γ)| ≤ C γ m(γ).
4. Step (iv): |φ(γ)| ≤ C γ² m(γ).

So m(ε) ≤ C ε² m(ε), and m = 0 for small ε. ∎

This needs an independent check before it is used. It says that for n = 4 the only obstruction left is regularity: C² inside,
and C^{1,1} of ρ at the ends.

## 7. Numerics [numerical] (`code_blind_D/`; evidence only)

All runs used `nice -n 10`, at most two processes, and took < 1 min each.

**R1, exact test on random convex polygons** (`test_r1_polygons.py`; outputs `test_r1_polygons_seed11.txt`,
`test_r1_polygons_seed12.txt`).

*Setup.*
- Polygons have rational vertices. Four families: near the unit circle; degenerate; eccentric and shifted (support points
  far from their normals); doubly symmetric with R = Z = 1.
- In the degenerate family, vertices lie exactly on the unit circle at rational points, and edges lie on tangent lines of
  the circle.
- Directions are u(m) = ((1−m²)/(1+m²), 2m/(1+m²)), m ∈ ℚ.

*Exactness.*
- h, ρ and the active vertex or edge are exact rationals at rational m.
- Every possible zero of h−1 or ρ−1 is a root of an explicit quadratic in m, and the active piece changes only at
  edge-normal or vertex directions. These breakpoints are located to 60 digits, with near-equal values merged at 10⁻⁴⁵. One
  exact rational sample is taken in each gap.
- So the sign patterns, and hence S^-_U, are exact. The only caveat would be two distinct breakpoints closer than 10⁻⁴⁵,
  which is not expected for the small heights used.

*Arcs.* For each polygon: the full chart m ∈ (−60, 60), 8 random arcs, and 4 arcs whose end points are breakpoints.

*Results.*
- 8000 polygons, 102,896 arcs, maximal count 24.
- Histogram of S^-_U(h−1) − S^-_U(ρ−1): {−2: 590, −1: 7579, 0: 86004, 1: 8091, 2: 632}.
- **0 violations** of |difference| ≤ 2.
- Both +2 and −2 occur, so the constant 2 in R1 is attained. Example: the doubly symmetric octagon with vertices (±1, 0),
  (0, ±1), (±3477/4420, ±427/663), on the arc m ∈ (−3.878, −2.159), has counts (0, 2).

**Lemma L** (`test_lemma_L.py`, output `test_lemma_L.txt`).
- *Polygons.* 89,999 exact-rational evaluations of h − ρ and h′ at rational directions (edge normals excluded). Λ is the
  exact Lipschitz constant, computed from the vertices and adjacent edges. 0 violations of either inequality. The maximal
  ratio (h−ρ)/(Λ|h′|/h) is 0.9996, so the bound is nearly attained.
- *Smooth bodies.* 8,400 checks on 210 random trigonometric support functions with h + h″ > 0.05, with ρ obtained by
  inverting σ. 0 violations; maximal ratio 0.68.

**Conventions and normalization.**
- `check_conventions.py` → `check_conventions.txt`. For the ellipsoids E_{R,Z}, (R, Z) ∈ {(1, 0.6), (1.3, 2.1)}, in
  n = 6, 8, 10, the identity I_k(s) = β_k R^{n−1} Z s^{2k−1}/H(s) holds to relative error ≤ 3.1·10⁻³¹ at s = 0.2, 0.55, 0.9, 1.
  Here ψ is measured from the axis and g(z) = ρ(arccos z)^{n−1}. This confirms the angle conventions behind the reflection
  identity used in Lemmas E and P.
- `check_normalization.py` → `check_normalization.txt` (sympy, exact, k ≤ 7). Both (d/dt)^k t^{k−1/2} = P_k(0)t^{−1/2} and
  β_k = (k−1)!/(2P_k(0)) hold.

*What the numerics do not show.* The analytic content of R2–R6 is not tested numerically: the only known solutions are the
ellipsoids, and after normalization they are trivial. The proofs rest on B Prop 1.2, C Lemma 2.1 and Lemmas L, V, E and P,
each of which has a short complete proof above.

## 8. Discrepancies with the statements; where care was needed

- **No discrepancy found.** R1–R6 hold as stated. R1 is sharp: the "−2" cannot be removed (§7). R4's hypothesis for n = 6 is
  exactly r_e = 1. R6 holds with the stated C², and it extends to the ends under C^{1,1} of ρ there (Remark R6⁺, not
  requested, one pass).
- **Regularity actually used.**
  - h ∈ C¹(0, π) for Lemma L.
  - The jet of order k−1 of w at the relevant point, plus V ∈ C^k(0,1] (B Prop 1.2), for Lemma V.
  - The order-k jets in R2 come from h ∈ C^k by Rolle.
  - Nothing beyond B Prop 1.2 is used for n ≥ 6.
- **Uniqueness arguments.** Every uniqueness step is a single absorption on one fixed window, either e ≤ C x^{2k−2} e or
  m ≤ C ε^{2k−2} m with e, m finite, or a Gronwall inequality (R6). No window shrinks and there is no iteration. The windows
  match exactly because of two facts:
  - the Volterra integral of Lemma V is causal, i.e. it is based at the jet-vanishing point, and the reflection maps
    [c, c+x] isometrically to [π/2−c−x, π/2−c];
  - Lemma L compares h and ρ at the same angle.

  Nothing is circular. The only input about the unknown body is that e (resp. m) is finite, which holds because h ∈ C¹ and ρ
  is continuous.
- **Endpoints.**
  - The equatorial normal π/2 is handled by R4. Accumulation there forces the k−1 integration constants to vanish (one-sided
    Rolle, using continuity of w^{(j)} up to t = 1).
  - The polar normal 0 is handled by the endpoint part of R2 (0 ∈ 𝒜 ⟹ π/2 ∈ 𝒜). That part needs local Rolle at t → 0⁺ and
    R1 on a one-sided arc.
  - Inside R4, the polar normal uses the global causal form (Lemma P). Its weaker bound (1/γ on η′) is compensated by the
    gain y^{2k} at the equatorial normal.
- **Where the dimension enters.** The loop gain is x^{2k−2} in the interior and ε^{2k−2} at the ends, which is positive iff
  k ≥ 2, i.e. n ≥ 6. For n = 4 the gain is 0. One then needs smallness of the local Lipschitz constant of ρ: C² for R6, and
  C^{1,1} of ρ at the ends for R6⁺. Odd n is not touched (C §5).
- **Main-result caveat (for the coordinator).** R5 settles (BP5) for bodies of revolution in every even dimension n ≥ 6, so it
  must be audited with the same care as C1. The new ingredients are Lemma L (two lines) and the window bookkeeping of Lemmas E
  and P. I re-derived B Prop 1.2's Euler identity V^{(k)} = F, including the normalization C′ = β_k and
  β_k = (k−1)!/(2P_k(0)); both identities are checked exactly for k ≤ 7 (§7). I re-checked the reflection identity g(sin γ′) = ρ(π/2 − γ′)^{n−1}
  and each causal window. I did not read the constructor's proof (blind protocol), so I cannot say whether it uses the same
  route.
