# Blind reconstruction E (level 1) — busemann-petty-5-8 (N112), fifth pass

Curated by Paata Ivanisvili

STATUS (2026-12-10, fifth pass, level 1): complete. **R1, R2, R3 and R4 are reconstructed and PROVED.** No statement is false, and none
needs an extra hypothesis. Numerics (evidence only) are in §5, and the comments asked for in the task are in §6.

**What I read.** `targets/ROLES.md`, `blind_statements_E.md`, `NOTE.md`, `blind_statements_D.md`, `blind_reconstruction_D.md` (including
R6 and Remark R6⁺), and `AUDIT.md` up to its end, which is "Coordinator's verdict, fourth pass". From `paper/busemann-petty-5/main.tex`
(version 4) I read §§3.1–3.3 (the reduction, Lemma lem:R4, Theorem C) and §§7–9 (the crossing lemmas, the accumulation set, the three
estimates, Theorems thm:interior and thm:ends, Proposition prop:n4, and the open problems).

**What I did not read.** `constructor_E.md`, `code_E/`, `audit_hostile_E.md`, `code_hostile_E/`, any fifth-pass audit, and the paper
audit files. So the written proof of the fifth pass is not compared line by line here (blind protocol); the coordinator can make
that comparison.

| item | verdict | extra hypotheses | verified inputs used (hypotheses checked in §0) |
|---|---|---|---|
| R4 (a) | PROVED, in the exact form ρ′(ψ±) = −ρ(ψ) tan(β_±(ψ) − ψ) | none | none (planar convexity only) |
| R4 (b) | PROVED, two-sided and one-sided | none | none; the general monotonicity of normals (paper lem:normals) only for Remark 1.3′ |
| R1 | PROVED | none (no regularity hypothesis) | lem:R4 (equation, h ∈ C¹, no ridge at the equator); R4; Lemma 1.5 |
| R2 | PROVED | none; only h ∈ C¹(0, π) is used | lem:R4; D R1 (same-arc crossing lemma, one-sided form); R4; Lemmas 1.3, 1.5 |
| R3 | PROVED | none (no smoothness) | R1, R2, Theorem C1 (with C Lemma 1.2 or D R1), GL(n)-invariance (B Remark 3.5) |

**Mechanism.** The ideas below are my own (level 1).
- **(a) Exact one-sided derivatives (R4).** For a planar convex body, ρ′(ψ±) = −ρ(ψ) tan(β_±(ψ) − ψ), where [β₋(ψ), β₊(ψ)] is the
  normal cone at q(ψ). Normal cones are upper semicontinuous. So wherever the normal is radial, or is radial on one side, the local
  Lipschitz constant of ρ is o(1) on that side. No second derivative is needed, and no rate is claimed.
- **(b) The substitute for the missing gain.** For n = 4 (k = 1), the loop through the Euler form gains no power of the window. The
  missing power is replaced by the o(1) Lipschitz constant, entering through the same-angle comparison
  0 ≤ h − ρ ≤ Lip(ρ; arc)·|h′|/h.
- **(c) The ends (R1).** Only the equatorial direction needs this smallness. There the normal is radial because the equator is not a
  ridge (lem:R4). The loop factor is C·(ε + Λ_e(cε)) with Λ_e(r) → 0. The polar end needs nothing. Its loss of 1/γ on h′ is paid for by
  the factor y·(y + Λ_e) gained at the equatorial normal. So blind D's hypothesis that ρ is C^{1,1} at both ends (Remark R6⁺) is not
  needed.
- **(d) The interior (R2).** Let a be an accumulation point. Since h ∈ C¹, h(a) = 1 and h′(a) = 0, so the support point at the normal
  e(a) is e(a) itself, and a is among its normal angles.
  - A corner at e(a) is possible. On the corner side, however, h − 1 < 0, so the crossings accumulate only from the other side, and
    there the normal limit is radial.
  - The k = 1 Euler step is one derivative (W′ = g − 1), followed by the reflection z = sin α ↔ ψ = arccos z. Together they turn
    accumulation at a from the left into accumulation at b = π/2 − a from the right.
  - On the mirror windows [a − x, a] and [b, b + x] both one-sided Lipschitz constants are o(1), and the paired Volterra system
    closes by Gronwall's inequality.

## 0. Conventions and the facts used

- **Angles.** e(γ) = (sin γ, cos γ) and e′(γ) = (cos γ, −sin γ), so that e(γ + β) = cos β·e(γ) + sin β·e′(γ). Put h(γ) = h_M(e(γ)) and
  ρ(γ) = ρ_M(e(γ)). Both are 2π-periodic, continuous and positive, with h(−γ) = h(γ) = h(π − γ), and the same for ρ.
- **Normalization and notation.** We normalize R = Z = 1, so h(0) = h(π/2) = ρ(0) = ρ(π/2) = 1. Write **χ := h − 1** and
  **φ := ρ − 1**; these are the "h − 1" and "ρ − 1" of the statements.
- **Constants.** 0 < h_min ≤ h ≤ h_max, and ρ ≤ ρ_max with ρ_max ≥ 1. Λ is a global Lipschitz constant of ρ: if rB² ⊂ M ⊂ R₀B², then
  |ρ(γ) − ρ(γ′)| = ρ(γ)ρ(γ′)·|‖e(γ′)‖ − ‖e(γ)‖| ≤ R₀²|e(γ) − e(γ′)|/r ≤ (R₀²/r)|γ − γ′|. For an interval I, Lip(ρ; I) denotes the best
  Lipschitz constant of ρ on I; it is nondecreasing in I.
- **(E) The equation** (paper Lemma lem:R4, verified; its hypothesis is a body of revolution in ℝ⁴ solving (BP5)). With
  H(s) = h(arcsin s), u = 1/H, g(z) = ρ(arccos z)³ and G(s) = ∫₀^s g, and with R = Z = 1, (BP5) is equivalent to H(s)G(s) = s on
  [0, 1]. Moreover G(1) = 1, h ∈ C¹(0, π), and the equator is not a ridge. Consequences:
  - **(E1)** W(s) := s(u(s) − 1) = G(s) − s lies in C¹[0, 1], with W(0) = W(1) = 0 and W′ = g − 1. Hence
    W(s) = ∫₀^s (g − 1) = −∫_s^1 (g − 1), and if u(s₀) = 1 then W(s) = ∫_{s₀}^s (g − 1). This is the integrated Euler form
    (δ + ½)[u − 1] = ½(g − 1) of B Prop 1.2 with k = 1.
  - **(E2)** s·u′(s) = (g(s) − 1) − (u(s) − 1) on (0, 1], because W′ = u + s u′ − 1.
  - **(E3)** χ(γ) = −h(γ)(u(sin γ) − 1) and χ′(γ) = −h(γ)² cos γ · u′(sin γ) for 0 < γ ≤ π/2. So |χ| ≤ h_max|u − 1| and
    |χ′| ≤ h_max² cos γ |u′|.
  - **(E4) Reflection.** g(sin γ′) = ρ(π/2 − γ′)³ for γ′ ∈ [0, π/2], and |g(z) − 1| = |ρ³ − 1| ≤ 3ρ_max²|φ(arccos z)|.
  - **(E5) No ridge:** B(π/2) = {π/2}, in the notation of §1. Proof (the argument of lem:R4): the reflection (x, y) ↦ (x, −y) preserves
    M and maps e(β) to e(π − β), so B(π/2) = [π/2 − ν₀, π/2 + ν₀]. If ν₀ > 0, then h(α) = ⟨(1, 0), e(α)⟩ = sin α on
    [π/2 − ν₀, π/2]. So H(s) = s and G(s) = s/H(s) = 1 on [cos ν₀, 1], and g = G′ = 0 on (cos ν₀, 1). This contradicts g = ρ³ > 0.
- **Sign changes.** S⁻_I is as in the statements and the paper (S1)–(S4). The sign changes of f accumulate at c from the left if
  S⁻_{(c−δ, c)}(f) = ∞ for every δ > 0, and similarly from the right.
  - **(S5)** If they accumulate at c (two-sided), they accumulate from the left or from the right. Indeed, a finite alternating
    sequence in (c − δ, c + δ) splits into its parts in (c − δ, c), at c, and in (c, c + δ). This gives
    S⁻_{(c−δ, c+δ)} ≤ S⁻_{(c−δ, c)} + S⁻_{(c, c+δ)} + 2, and the one-sided counts do not increase as δ decreases.
  - **(S6)** Let f ∈ C¹(I). Then S⁻_I(f′) ≥ S⁻_I(f) − 1, by the mean value theorem between alternating witnesses. If the zeros of f
    accumulate at c ∈ I, even from one side, then f(c) = 0 and f′(c) = 0, by Rolle's theorem and continuity.
- **(D1) Same-arc crossing lemma** (fourth pass D R1, verified; paper lem:samearc, stated in the e-parametrization as well). For a
  planar convex body with 0 in its interior and every open interval U of angles, |S⁻_U(h − 1) − S⁻_U(ρ − 1)| ≤ 2. In particular, one
  of the two functions has sign changes accumulating at a point from one side iff the other does.
- **(C1)** Theorem C1 (verified; paper thm:crossings). Hypotheses: n even ≥ 4, an origin-symmetric (BP5) convex body of revolution,
  R = Z = 1. Conclusion: if ρ − 1 or h − 1 has finitely many sign changes on (0, π/2), then K = Bⁿ. The h-version follows from the
  ρ-version through C Lemma 1.2 (verified), or through (D1) with U = (0, π/2).
- **(T)** GL(n)-invariance (B Remark 3.5; proof of the paper's Corollary cor:crossE). T = diag(R⁻¹, R⁻¹, R⁻¹, Z⁻¹) maps a (BP5) body
  of revolution to one with R = Z = 1, and TK = B⁴ iff K = E_{R,Z}.

## 1. R4 (planar convex geometry) — PROVED

**Setting.** M ⊂ ℝ² is a convex body with rB² ⊂ M ⊂ R₀B², r > 0, and q(ψ) = ρ(ψ)e(ψ). "e(β) is an outer normal at x ∈ ∂M" means
h(β) = ⟨x, e(β)⟩. Put
  B(ψ) := {β ∈ (ψ − π/2, ψ + π/2) : h(β) = ρ(ψ) cos(β − ψ)},
which is the set of outer-normal angles at q(ψ), as in the statement.

**Lemma 1.1 (normal cones).** [proved]
- (a) B(ψ) = [β₋(ψ), β₊(ψ)] is a nonempty compact interval, and |β − ψ| ≤ arccos(r/R₀) < π/2 for β ∈ B(ψ).
- (b) *(Upper semicontinuity.)* If ψ_j → ψ, β_j ∈ B(ψ_j) and β_j → β*, then β* ∈ B(ψ). Hence for every δ > 0 there is r₀ > 0 with
  B(ψ′) ⊂ (β₋(ψ) − δ, β₊(ψ) + δ) whenever |ψ′ − ψ| ≤ r₀.

*Proof.*
- (a) The outer normals at x = q(ψ) form a closed convex cone N ≠ {0}. N contains no line, since v, −v ∈ N would put M inside a line.
  So N ∩ S¹ is a closed arc of length < π. For a unit vector v ∈ N, ⟨x, v⟩ = h_M(v) ≥ r and |x| ≤ R₀, so the angle between v and x is
  at most arccos(r/R₀). Lifting the arc into (ψ − π/2, ψ + π/2) gives the interval.
- (b) By continuity of h, h(β*) = lim ρ(ψ_j) cos(β_j − ψ_j) = ρ(ψ) cos(β* − ψ). Also |β* − ψ| ≤ arccos(r/R₀) < π/2 as a limit, so
  β* ∈ B(ψ). If the consequence failed, there would be ψ_j → ψ and β_j ∈ B(ψ_j) outside (β₋(ψ) − δ, β₊(ψ) + δ). These β_j are
  bounded, and a limit point would lie in B(ψ) but outside that interval, which is impossible. ∎

**Lemma 1.2 (= R4(a), exact form).** [proved] For every ψ, the one-sided derivatives of ρ exist, and
  ρ′(ψ+) = −ρ(ψ) tan(β₊(ψ) − ψ),   ρ′(ψ−) = −ρ(ψ) tan(β₋(ψ) − ψ).
In particular |ρ′(ψ±)| ≤ ρ(ψ) max_{β∈B(ψ)} |tan(β − ψ)|, which is R4(a).

*Proof.* We use two supporting-line inequalities, valid for ψ′ near ψ:
- (U) for β ∈ B(ψ): ρ(ψ′)cos(β − ψ′) = ⟨q(ψ′), e(β)⟩ ≤ h(β) = ρ(ψ)cos(β − ψ);
- (L) for β′ ∈ B(ψ′): ρ(ψ)cos(β′ − ψ) = ⟨q(ψ), e(β′)⟩ ≤ h(β′) = ρ(ψ′)cos(β′ − ψ′).

Here cos(β − ψ′) > 0 for ψ′ close to ψ, and cos(β′ − ψ′) ≥ r/R₀ by Lemma 1.1(a). Let D(ψ′) = (ρ(ψ′) − ρ(ψ))/(ψ′ − ψ). By the mean value
theorem, cos(β′ − ψ′) − cos(β′ − ψ) = (ψ′ − ψ) sin(β′ − ξ) for some ξ between ψ and ψ′. So (L) gives
  ρ(ψ′) − ρ(ψ) ≥ −ρ(ψ)(ψ′ − ψ) sin(β′ − ξ)/cos(β′ − ψ′).

*Right side, ψ′ ↓ ψ.*
- (U) with β = β₊ := β₊(ψ) gives D(ψ′) ≤ ρ(ψ)[cos(β₊ − ψ) − cos(β₊ − ψ′)]/[(ψ′ − ψ) cos(β₊ − ψ′)], and the right side tends to
  −ρ(ψ) tan(β₊ − ψ).
- (L) gives D(ψ′) ≥ −ρ(ψ) sin(β′ − ξ)/cos(β′ − ψ′). Take ψ′_j ↓ ψ realizing lim inf D, and β′_j ∈ B(ψ′_j) converging (after passing to
  a subsequence) to some β*. By Lemma 1.1(b), β* ∈ B(ψ), so β* ≤ β₊. Since tan is increasing on (−π/2, π/2),
  lim inf D ≥ −ρ(ψ) tan(β* − ψ) ≥ −ρ(ψ) tan(β₊ − ψ).

*Left side, ψ′ ↑ ψ.* The same two inequalities, divided by ψ′ − ψ < 0, reverse.
- (U) with β = β₋ gives lim inf D ≥ −ρ tan(β₋ − ψ).
- (L), along a subsequence realizing lim sup D with β′_j → β* ∈ B(ψ) and β* ≥ β₋, gives
  lim sup D ≤ −ρ tan(β* − ψ) ≤ −ρ tan(β₋ − ψ). ∎

(Lemma 1.2 also follows from convex analysis: 1/ρ(ψ) = h_{M°}(e(ψ)), and the one-sided derivatives of a support function are maxima
and minima over the face. The proof above uses only Lemma 1.1.)

**Lemma 1.3 (monotonicity at a radial normal).** [proved] Suppose ψ₀ ∈ B(ψ₀), i.e. e(ψ₀) is an outer normal at q(ψ₀).
- *Radial form.* If |ψ − ψ₀| < π/2 and β ∈ B(ψ), then (ψ − ψ₀)(β − ψ₀) ≥ 0.
- *Support-point form.* Let x ∈ F(M, e(γ)), and let σ ∈ (γ − π/2, γ + π/2) be its polar angle. If |σ − ψ₀| < π/2, then
  (σ − ψ₀)(γ − ψ₀) ≥ 0.

*Proof.* Suppose (ψ − ψ₀)(β − ψ₀) < 0, and put u = ψ₀ − β and v = ψ − ψ₀. Then u and v are nonzero with the same sign, and
|u + v| = |ψ − β| < π/2, so 0 < |u|, |v| < π/2.
- Since q(ψ₀) ∈ M and e(β) is a normal at q(ψ): ρ(ψ₀) cos u ≤ ρ(ψ) cos(u + v).
- Since q(ψ) ∈ M and e(ψ₀) is a normal at q(ψ₀): ρ(ψ) cos v ≤ ρ(ψ₀).

All three cosines are positive. Combining, cos u cos v ≤ cos(u + v) = cos u cos v − sin u sin v, i.e. sin u sin v ≤ 0. But
sin u sin v > 0, a contradiction. For the support-point form, x = q(σ) and γ ∈ B(σ) (as |γ − σ| < π/2); apply the radial form with
ψ = σ and β = γ. ∎

**Remark 1.3′ (general monotonicity; not needed for R1–R3).** By polarity, β ∈ B(ψ) iff w = e(β)/h(β) lies in F(M°, e(ψ)). Indeed
h_M(w) = 1, so w ∈ ∂M°, and ⟨w, e(ψ)⟩ = cos(β − ψ)/h(β) equals h_{M°}(e(ψ)) = 1/ρ(ψ) iff β ∈ B(ψ). So ψ ↦ B(ψ) is the support-point map
of M° (polar angles of the points of F(M°, e(ψ)), lifted as in lem:normals). The paper's Lemma lem:normals (verified in the third pass),
applied to M°, therefore gives max B(ψ₁) ≤ min B(ψ₂) for ψ₁ < ψ₂ < ψ₁ + 2π. With Lemma 1.1(b), the normal limit from the right at ψ₀
exists and equals β₊(ψ₀), and the limit from the left equals β₋(ψ₀). So "the right (left) normal limit is radial" means exactly
β₊(ψ₀) = ψ₀ (resp. β₋(ψ₀) = ψ₀). This is how I read the one-sided clause of R4(b).

**Lemma 1.4 (mean value inequality).** [standard] Let f be continuous on [c, d], and suppose that at every t ∈ [c, d) the right
derivative f′(t+) exists with |f′(t+)| ≤ L. Then f is L-Lipschitz on [c, d].

*Proof.* Fix ε > 0 and c ≤ t₁ < t₂ ≤ d, and let S = {t ∈ [t₁, t₂] : |f(t) − f(t₁)| ≤ (L + ε)(t − t₁)}. S is closed and contains t₁.
If τ = max S < t₂, then |f(t) − f(τ)| < (L + ε)(t − τ) for t ∈ (τ, τ + η), so such t lie in S, which is a contradiction. Hence
t₂ ∈ S; now let ε → 0. ∎

**Theorem R4(b).** [proved]
- (i) If B(ψ₀) = {ψ₀}, then Lip(ρ; [ψ₀ − r, ψ₀ + r]) → 0 as r ↓ 0.
- (ii) If β₊(ψ₀) = ψ₀, then Lip(ρ; [ψ₀, ψ₀ + r]) → 0. If β₋(ψ₀) = ψ₀, then Lip(ρ; [ψ₀ − r, ψ₀]) → 0.

*Proof.* Fix δ ∈ (0, π/8).
- (i) Lemma 1.1(b) gives r₀ with B(ψ) ⊂ (ψ₀ − δ, ψ₀ + δ) for |ψ − ψ₀| ≤ r₀. For r ≤ min(r₀, δ) and |ψ − ψ₀| ≤ r, every β ∈ B(ψ) has
  |β − ψ| < 2δ. So |ρ′(ψ±)| ≤ ρ_max tan 2δ by Lemma 1.2, and Lemma 1.4 gives Lip(ρ; [ψ₀ − r, ψ₀ + r]) ≤ ρ_max tan 2δ.
- (ii) Let β₊(ψ₀) = ψ₀, so ψ₀ ∈ B(ψ₀).
  - For ψ ∈ (ψ₀, ψ₀ + π/2), Lemma 1.3 gives B(ψ) ⊂ [ψ₀, ∞).
  - Lemma 1.1(b) gives r₀ with B(ψ) ⊂ (−∞, ψ₀ + δ) for |ψ − ψ₀| ≤ r₀.
  - For r ≤ min(r₀, δ) and ψ ∈ (ψ₀, ψ₀ + r], every β ∈ B(ψ) has β − ψ ∈ [−r, δ), so |ρ′(ψ+)| ≤ ρ_max tan δ.
  - At ψ₀ itself, ρ′(ψ₀+) = −ρ tan(β₊(ψ₀) − ψ₀) = 0.
  - Lemma 1.4 on [ψ₀, ψ₀ + r] gives Lip(ρ; [ψ₀, ψ₀ + r]) ≤ ρ_max tan δ.

  The case β₋(ψ₀) = ψ₀ is the same with ψ ∈ [ψ₀ − r, ψ₀). There Lemma 1.3 gives B(ψ) ⊂ (−∞, ψ₀] and Lemma 1.1(b) gives
  B(ψ) ⊂ (ψ₀ − δ, ∞), so |ρ′(ψ+)| ≤ ρ_max tan δ on [ψ₀ − r, ψ₀). Lemma 1.4 uses only right derivatives, so it applies on
  [ψ₀ − r, ψ₀]. ∎

*Remarks.*
- **No rate.** R4(b) gives smallness only. For example, take the polar arc ϱ(π/2 + t) = 1 − ∫₀^{|t|} ds/log(e²/s), |t| small.
  - It is convex near t = 0: for t ≠ 0, ϱ″ = −1/(|t| log²(e²/|t|)) < 0, so the curvature numerator ϱ² + 2ϱ′² − ϱϱ″ is positive.
  - It is C¹ with ϱ′(π/2) = 0, so its normal at t = 0 is unique and radial.
  - Its Lipschitz constant on [π/2 − r, π/2 + r] is exactly 1/log(e²/r), so ϱ is not C^{1,α} for any α > 0.

  The proofs of R1 and R2 use only smallness.
- **One-sided clause.** The radial condition on one side is necessary for the one-sided clause. At a corner with β₋ < ψ₀ = β₊, the left
  Lipschitz constant tends to ρ(ψ₀) tan(ψ₀ − β₋) > 0, by Lemma 1.2.

**Lemma 1.5 (same-angle comparison, local form).** [proved; the inequality is blind D's Lemma L / paper lem:sameangle, re-proved here
because it had one pass] Let h be differentiable at γ. Then:
- F(M, e(γ)) = {Y(γ)}, where Y(γ) = h(γ)e(γ) + h′(γ)e′(γ) = ρ(σ)e(σ) and σ = γ + arctan(h′(γ)/h(γ)).
- For every interval I containing γ and σ, 0 ≤ h(γ) − ρ(γ) ≤ Lip(ρ; I)|σ − γ| ≤ Lip(ρ; I)|h′(γ)|/h(γ).

*Proof.*
- *The face is the point Y(γ).* Let x ∈ F(M, e(γ)). For all β, h(γ + β) ≥ ⟨x, e(γ + β)⟩ = h(γ) cos β + ⟨x, e′(γ)⟩ sin β, with
  equality at β = 0. Differentiating at the minimum β = 0 gives ⟨x, e′(γ)⟩ = h′(γ); also ⟨x, e(γ)⟩ = h(γ). So x = Y(γ).
- *Its polar angle.* |Y| = (h² + h′²)^{1/2}. Since cos(σ − γ) = h/|Y| > 0 and sin(σ − γ) = h′/|Y|, we get Y = |Y|e(σ). As Y ∈ ∂M,
  ρ(σ) = |Y| ≥ h(γ).
- *The inequality.* Since ρ(γ)e(γ) ∈ M, ρ(γ) ≤ h(γ). Then h(γ) − ρ(γ) ≤ ρ(σ) − ρ(γ) ≤ Lip(ρ; I)|σ − γ|, and |arctan v| ≤ |v|. ∎

## 2. R1 (the two ends, n = 4, no regularity hypothesis) — PROVED

**Theorem R1.** Let K ⊂ ℝ⁴ be an origin-symmetric convex body of revolution solving (BP5), normalized by R = Z = 1. There is ε > 0
with h ≡ 1 on [0, ε] and on [π/2 − ε, π/2].

*Proof.* Let Λ_e(r) := Lip(ρ; [π/2 − r, π/2 + r]). It is nondecreasing in r, and Λ_e(r) → 0 as r ↓ 0 by (E5) and R4(b)(i). For
0 < ε ≤ π/4, let m(ε) := max_{[0,ε]} |φ|; it is finite and nondecreasing, and φ(0) = 0. The constants C₁, C₂, … depend only on h_min,
h_max, ρ_max and Λ, and not on ε, y or γ.

**(i) Equatorial normal ← polar directions.** Let 0 < y ≤ π/4 and s = cos y = sin(π/2 − y) ≥ 1/√2.
- By (E1), W(s) = −∫_s^1 (g − 1) dz. For z ∈ [s, 1], ψ = arccos z ∈ [0, y], so |g(z) − 1| ≤ 3ρ_max² m(y) by (E4).
- Hence |W(s)| ≤ 3ρ_max²(1 − cos y) m(y) ≤ (3/2)ρ_max² y² m(y), and |u(s) − 1| = |W(s)|/s ≤ C y² m(y).
- By (E2), |s u′(s)| ≤ |g(s) − 1| + |u(s) − 1| ≤ C m(y); here g(s) = ρ(y)³.
- Now (E3), with cos(π/2 − y) = sin y ≤ y, gives

  |χ(π/2 − y)| ≤ C₁ y² m(y),   |χ′(π/2 − y)| ≤ C₂ y m(y).   (2.1)

**(ii) Equatorial directions ← equatorial normal.** Apply Lemma 1.5 at γ = π/2 − y, an interior point where h is differentiable.
- By (2.1), |σ − γ| ≤ |χ′(γ)|/h_min ≤ c₀ y with c₀ := C₂(ρ_max + 1)/h_min (note |φ| ≤ ρ_max + 1).
- So γ and σ lie in [π/2 − (1 + c₀)y, π/2 + (1 + c₀)y], and

  |φ(π/2 − y)| ≤ |χ(π/2 − y)| + Λ_e((1 + c₀)y) |χ′(π/2 − y)|/h_min ≤ C₃ y [y + Λ_e((1 + c₀)y)] m(y).   (2.2)

**(iii) Polar normal ← equatorial directions.** Let 0 < γ ≤ ε, s = sin γ ≥ 2γ/π, and q(γ) := max_{[π/2−γ, π/2]} |φ|.
- The right side of (2.2) is nondecreasing in y, and φ(π/2) = 0. So (2.2) at y ∈ (0, γ] gives

  q(γ) ≤ C₃ γ [γ + Λ_e((1 + c₀)γ)] m(γ).   (2.3)

- By (E1), W(s) = ∫₀^s (g − 1) dz. Here z = sin γ′ with γ′ ∈ [0, γ], so |g(z) − 1| ≤ 3ρ_max²|φ(π/2 − γ′)| ≤ 3ρ_max² q(γ) by (E4).
- Hence |u(s) − 1| ≤ 3ρ_max² q(γ), and by (E2) |s u′(s)| ≤ 6ρ_max² q(γ). With (E3):

  |χ(γ)| ≤ C₄ q(γ),   |χ′(γ)| ≤ C₅ q(γ)/γ.   (2.4)

**(iv) Polar directions ← polar normal.** Lemma 1.5 at γ, with I = ℝ and the global constant Λ, gives
|φ(γ)| ≤ |χ(γ)| + Λ|χ′(γ)|/h_min ≤ (C₄ + C₅Λ/h_min) q(γ)/γ, using γ ≤ 1. With (2.3):

  |φ(γ)| ≤ C_* [γ + Λ_e((1 + c₀)γ)] m(γ) ≤ C_* [ε + Λ_e((1 + c₀)ε)] m(ε).   (2.5)

**Absorption.** Taking the maximum over γ ∈ [0, ε] gives m(ε) ≤ C_*[ε + Λ_e((1 + c₀)ε)] m(ε). The bracket tends to 0 as ε → 0. Fix
ε ∈ (0, π/4] with C_*[ε + Λ_e((1 + c₀)ε)] ≤ ½; then m(ε) = 0, because m(ε) < ∞. Now (2.3) and (2.4) give χ = 0 on (0, ε], and (2.1)
gives χ = 0 on [π/2 − ε, π/2). Since χ(0) = χ(π/2) = 0, h ≡ 1 on both closed intervals. ∎

*Checks on the argument.*
- **One absorption, one fixed window.** The only property of the unknown body used is that m(ε) is finite. There is no iteration, and
  no window shrinks.
- **Regularity.** Only h ∈ C¹(0, π/2] is used: in (E3), and in Lemma 1.5 at the interior angles π/2 − y and γ. The endpoint values come
  from the normalization.
- **Ends.** The pole needs no hypothesis. Its normal cone never enters, and a polar corner is allowed a priori; a posteriori, h ≡ 1
  near 0 means that ∂M contains an arc of the unit circle there. At the equatorial direction, all that is used is the qualitative fact
  Λ_e(r) → 0, which holds because the equator is not a ridge.
- **Where the gain comes from.** For n = 2k + 2 ≥ 6 the loop gains ε^{2k−2}. For n = 4 that gain is 1. It is replaced by
  ε + Λ_e(cε) → 0: the 1/γ lost at the polar normal (2.4) is paid for by the factor γ in (2.3). That factor comes from cos α = sin y at
  the equatorial normal and from the window length 1 − cos y ≤ y²/2.

## 3. R2 (no interior accumulation, n = 4, only h ∈ C¹) — PROVED

**Theorem R2.** Let K be as in R1. The sign changes of h − 1 do not accumulate at any point of (0, π/2).

*Proof.* Suppose that a ∈ (0, π/2) is an accumulation point, and put b := π/2 − a ∈ (0, π/2). (The case a = b = π/4 is included.)

**Step 1 (transfer of sides).** *Claim:* if the sign changes of χ accumulate at c ∈ (0, π/2) from the left, then they accumulate at
c′ := π/2 − c from the right; and the same holds with left and right exchanged.
- For s ∈ (0, 1], W(s) = s(u(s) − 1) has the sign of −χ(arcsin s), since u − 1 = −χ/h by (E3). As arcsin is increasing,
  S⁻_{(sin(c−δ), sin c)}(W) = S⁻_{(c−δ, c)}(χ) = ∞ for all small δ > 0.
- W ∈ C¹(0, 1] and W′ = g − 1 by (E1), so (S6) gives S⁻_{(sin(c−δ), sin c)}(g − 1) = ∞.
- On (0, 1), g(z) − 1 has the sign of φ(arccos z), and arccos maps (sin(c − δ), sin c) decreasingly onto (c′, c′ + δ). By (S3),
  S⁻_{(c′, c′+δ)}(φ) = ∞ for all small δ.
- (D1) with U = (c′, c′ + δ) gives S⁻_U(χ) = ∞.

The other case is the same, with (sin c, sin(c + δ)) mapped onto (c′ − δ, c′).

By (S5), the sign changes of χ accumulate at a from the left or from the right. If they do so from the right, Step 1 shows that they
accumulate at b from the left, and we exchange the names a and b. **So we may assume:** they accumulate at a from the left, and hence
(Step 1) at b from the right.

**Step 2 (tangency).** By (S6), applied with h ∈ C¹ near a and near b, χ(a) = χ′(a) = 0 and χ(b) = χ′(b) = 0. By Lemma 1.5,
F(M, e(a)) = {Y(a)} with Y(a) = h(a)e(a) + h′(a)e′(a) = e(a). So e(a) ∈ ∂M, ρ(a) = 1, q(a) = e(a), and a ∈ B(a). The same holds at b.

**Step 3 (the normal is radial on the accumulation side): β₋(a) = a and β₊(b) = b.** For β ∈ B(a), h(β) = ⟨q(a), e(β)⟩ = cos(β − a),
so χ < 0 on B(a) \ {a}. If β₋(a) < a, then χ < 0 on [β₋(a), a), and S⁻_{(a−δ, a)}(χ) = 0 for δ < a − β₋(a), which contradicts
accumulation from the left. At b the argument is the same on (b, β₊(b)]. (So a corner at the tangency point is possible, but only on the
side without accumulation.)

**Step 4 (small one-sided Lipschitz constants).** By Step 3 and R4(b)(ii),
ℓ(r) := max{Lip(ρ; [a − r, a]), Lip(ρ; [b, b + r])} → 0 as r ↓ 0.

**Step 5 (same-angle comparison on the two windows).** Fix x₀ > 0 with [a − x₀, a] ∪ [b, b + x₀] ⊂ (0, π/2). For 0 < x ≤ x₀ put
  r(x) := x + max_{[a−x, a] ∪ [b, b+x]} |h′|/h_min.
Since h′(a) = h′(b) = 0 and h′ is continuous, r(x) → 0; shrink x₀ so that r(x₀) < π/2.
- Let γ ∈ [a − x, a], and let σ = σ(γ) be the polar angle of Y(γ) (Lemma 1.5). Then |σ − γ| ≤ |h′(γ)|/h(γ) ≤ r(x) − x, so
  σ ≥ a − r(x) and |σ − a| ≤ r(x) < π/2.
- The support-point form of Lemma 1.3, with ψ₀ = a ∈ B(a), gives (σ − a)(γ − a) ≥ 0, so σ ≤ a.
- So γ and σ lie in [a − r(x), a], and Lemma 1.5 gives

  |φ(γ) − χ(γ)| ≤ ℓ(r(x)) |χ′(γ)|/h_min   for γ ∈ [a − x, a].

- In the same way, γ and σ(γ) lie in [b, b + r(x)] for γ ∈ [b, b + x], and the same bound holds there.

**Step 6 (Euler step on the two windows).** For 0 ≤ y ≤ x let A(y) = χ(a − y), B(y) = χ(b + y), p_A(y) = φ(a − y) and
p_B(y) = φ(b + y).
- Since u(sin a) = 1, (E1) gives W(s) = ∫_{sin a}^s (g − 1) dz. For s = sin(a − y), the abscissae are z = sin(a − y′) with
  y′ ∈ [0, y], and g(z) = ρ(b + y′)³ by (E4). With (E2) and (E3), this gives

  |A(y)| ≤ C₆ ∫₀^y |p_B|,   |χ′(a − y)| ≤ C₆ (|p_B(y)| + |A(y)|).

- In the same way at s = sin(b + y), where g(sin(b + y′)) = ρ(a − y′)³:

  |B(y)| ≤ C₆ ∫₀^y |p_A|,   |χ′(b + y)| ≤ C₆ (|p_A(y)| + |B(y)|).

- Explicitly, C₆ = max(3ρ_max² h_max, h_max²(3ρ_max² + 1/h_min)) / s₀ with s₀ := min(sin(a − x₀), sin b) > 0. It does not depend on x.

**Step 7 (Gronwall).** Fix x ∈ (0, x₀] with κ := C₆ ℓ(r(x))/h_min ≤ ¼.
- By Steps 5 and 6, |p_A| ≤ |A| + κ(|p_B| + |A|) and |p_B| ≤ |B| + κ(|p_A| + |B|).
- Adding, (1 − κ)(|p_A| + |p_B|) ≤ (1 + κ)(|A| + |B|), so |p_A| + |p_B| ≤ (5/3)(|A| + |B|) pointwise on [0, x].
- Then P := |A| + |B| is continuous with P(0) = 0, and P(y) ≤ (5C₆/3)∫₀^y P.
- Gronwall's inequality gives P ≡ 0 on [0, x]. Indeed, Q = ∫₀^y P satisfies (e^{−5C₆y/3} Q)′ ≤ 0 and Q(0) = 0.

So χ ≡ 0 on [a − x, a], which contradicts the accumulation at a from the left. ∎

*Checks on the argument* (the points flagged in the task).
- **(1) One-sided accumulation and the reflection.**
  - The k = 1 Euler step is a single derivative, W′ = g − 1. It preserves the side, and the mean value theorem is applied only between
    witnesses on that side.
  - The reflection z = sin α ↔ ψ = arccos z reverses the side. So left at a becomes right at b; (D1) is applied on one-sided intervals,
    where it loses at most 2, which is irrelevant for an infinite count.
  - The windows [a − x, a] and [b, b + x] are exact mirror images, π/2 − [a − x, a] = [b, b + x]. The Euler step based at the tangency
    abscissa sin a (resp. sin b) maps each window onto the other.
- **(2) Normals at the tangency points.**
  - The tangency point is e(a), because h ∈ C¹, h(a) = 1 and h′(a) = 0.
  - Its normal cone [β₋(a), β₊(a)] contains a. The part of the cone beyond a on one side forces h − 1 < 0 there, so the accumulation
    side has a radial normal limit.
  - The support points of the window [a − x, a] stay in [a − r(x), a] by Lemma 1.3 (no crossing to the corner side).
- **(3) Regularity.**
  - h ∈ C¹ near a and b gives the tangency, and it gives r(x) → 0 through h′(a) = h′(b) = 0.
  - h ∈ C¹ on the windows makes Lemma 1.5 applicable and makes A and B continuous.
  - No second derivative is used. The smallness of ℓ is qualitative (R4(b)), and Gronwall's inequality needs only ℓ ≤ const.
- **(4) Not circular.** All the constants are fixed before x. The only input about the unknown body in the closing step is that P is
  continuous.

## 4. R3 (main theorem) — PROVED

**Theorem R3.** Every origin-symmetric convex body of revolution in ℝ⁴ solving (BP5) is an ellipsoid. No smoothness is assumed.

*Proof.* By (T) we may assume R = Z = 1.
- By R1, χ = 0 on (0, ε) ∪ (π/2 − ε, π/2), so every witness of a sign change of χ on (0, π/2) lies in [ε, π/2 − ε].
- By R2, no point of the compact set [ε, π/2 − ε] is an accumulation point. So, by (S4) applied to I = (ε/2, π/2 − ε/2),
  S⁻_{(0,π/2)}(χ) = S⁻_{(ε/2, π/2−ε/2)}(χ) < ∞.
- By (C1) (h-version), K = B⁴.

Undoing T, the original body is E_{R,Z}. ∎

With the verified fourth-pass theorem (D4: every even n ≥ 6), (BP5) is then settled for bodies of revolution in every even dimension
n ≥ 4. In particular, the paper's open Lemma F and Lemma N₄ hold, Theorem H(b) holds without its regularity hypotheses, and
Proposition prop:n4 holds with h ∈ C¹ only.

## 5. Numerics [numerical] (`code_blind_E/`; evidence only)

Single process, `nice -n 10`, mpmath with 50 digits; one run takes about 3 min. Script: `r4_checks.py`; outputs:
`r4_checks_seed5.txt` and `r4_checks_seed6.txt`.

- **(A) R4(a), exact form.**
  - *Polygons.* 5,000 directions (vertex directions and random directions) on random convex polygons with 5–25 vertices, giving 10,000
    one-sided derivatives. One-sided difference quotients with step 10⁻²² agree with −ρ tan(β_± − ψ) to 1.3·10⁻¹⁹ (seed 5).
  - *Smooth bodies.* 240 derivatives on 40 random smooth bodies (trigonometric support functions with h + h″ > 0.05). Central
    differences agree with −ρ tan(β − ψ) to 2·10⁻³¹.
  - These runs also fix the orientation conventions: the right derivative is governed by the larger end β₊ of the normal cone.
- **(B) Lemma 1.3.** At every radial-normal point of the polygons, i.e. feet of perpendiculars inside edges and vertices whose normal
  cone contains their own polar angle: 561,996 checks of (ψ − ψ₀)(β − ψ₀) ≥ 0, with 0 violations.
- **(C) Lemma 1.5 with the local Lipschitz constant on the arc between γ and σ.** 2,830 checks, 0 violations. The largest ratio
  (h − ρ)/(Lip(ρ; arc)|σ − γ|) is 0.998, so the bound is nearly attained.
- **(D) Conventions of (E).** For the ellipses E_{1.3, 0.7}, E_{0.6, 2.2} and the unit circle, H(s)G(s) = ZR³s with
  G = ∫₀^s ρ(arccos z)³dz holds to 2.7·10⁻⁵¹ at s = 0.1, 0.45, 0.8, 1. This confirms the reflection convention behind (E4).
- **Seed 6** gave the same picture:
  - (A) 10,112 one-sided derivatives on polygons agree to 4.2·10⁻²⁰, and the smooth-body derivatives to 2.5·10⁻³¹;
  - (B) 588,738 checks, 0 violations;
  - (C) 2,870 checks, 0 violations, largest ratio 0.998.

*What the numerics do not show.* R1–R3 are uniqueness statements, and after normalization the only known solution is the ball, so
their analytic content cannot be tested numerically. The numerics test the planar lemmas, the conventions and the sharpness of
Lemma 1.5.

## 6. Discrepancies with the statements; where care was needed

- **No discrepancy.** R1–R4 hold as stated, with no extra hypothesis.
  - R4(a) holds with equality for the appropriate end of the normal cone.
  - The one-sided clause of R4(b) holds in the form "if β₊(ψ₀) = ψ₀ (resp. β₋(ψ₀) = ψ₀), then the right (resp. left) Lipschitz
    constant tends to 0". By Remark 1.3′, β_±(ψ₀) are the one-sided normal limits.
  - R4(b) gives no rate, and none is needed.
- **Comparison with the fourth pass and paper version 4** (read, as allowed).
  - Proposition prop:n4(a) and blind D's R6 assume h ∈ C² to make the local Lipschitz constant ℓ small. R4(b) gives this from h ∈ C¹
    alone, one-sidedly, and Steps 1–3 of R2 choose the side correctly. This confirms and completes blind D's [sketch] "h ∈ C¹ should
    suffice by a one-sided version": its side bookkeeping (left at a ↔ right at b, windows [a − x, a] and [b, b + x]) is what Step 1
    proves.
  - Proposition prop:n4(b) and Remark R6⁺ assume that ρ is C^{1,1} at both ends, to obtain the gain ε². That is more than needed:
    - the loop factor is C(ε + Λ_e)(ε + Λ_p), so smallness at **one** end suffices;
    - at the equator, Λ_e → 0 holds unconditionally, because the equator is not a ridge (lem:R4) and R4(b)(i) applies.
- **Regularity actually used.** h ∈ C¹(0, π), which comes from lem:R4, and the continuity of ρ and h. Nothing from B Prop 1.2 beyond
  its k = 1 case, which is the derivative of lem:R4. Convexity enters through R4, Lemmas 1.3 and 1.5, (D1) and (C1).
- **The endpoints α = 0 and α = π/2.** R1 handles both ends directly, with no accumulation hypothesis and no jet hypothesis; for k = 1
  the only integration constant is W(1) = 0, i.e. R = 1. So R3 needs neither D R2's endpoint statements (with or without hostile F1)
  nor the transfer 0 ∈ 𝒜 ⟺ π/2 ∈ 𝒜.
- **Absorption and Gronwall steps.**
  - R1 is a single absorption m(ε) ≤ C_*(ε + Λ_e(cε)) m(ε) with m(ε) finite.
  - R2 is a Gronwall inequality P ≤ K∫P for a continuous P with P(0) = 0, after a pointwise absorption that uses κ ≤ ¼.
  - In both, the constants are fixed before the window. No window shrinks, and nothing is iterated.
- **Failure modes I checked and excluded.**
  - (i) A corner at the tangency point: possible only on the side without accumulation (R2, Step 3).
  - (ii) Support points of the window crossing to the corner side: excluded by Lemma 1.3.
  - (iii) A corner at the pole: irrelevant for R1, and excluded a posteriori.
  - (iv) Using the global Lipschitz constant where a small one is needed: the only places where smallness is needed are R1(ii) and
    R2 Step 5, and both use the local constants of R4(b).
  - (v) The loss of 2 in (D1): it is harmless, because only accumulation (infinite counts) is transferred.
- **Main-result caveat (for the coordinator).** R3 settles (BP5) for bodies of revolution in ℝ⁴, and with D4 in every even dimension.
  It must therefore be audited with the same care as C1 and D4. The new ingredients are short:
  - Lemma 1.2: two supporting-line inequalities and upper semicontinuity.
  - Lemma 1.3: two supporting-line inequalities.
  - R4(b): upper semicontinuity plus Lemma 1.4.
  - The side bookkeeping of R2, Steps 1–3.

  Everything else is the k = 1 case of the fourth-pass loop. I did not read the constructor's proof, so I cannot say whether it uses
  the same route.
