# AUDIT_paper_2 — paper/lattice-lebesgue (paper auditor 2, independent)

**Status: IN PROGRESS (started 2026-12-07 15:48 UTC; save 1 at ~16:20 UTC). Blind derivations of items 10–16 recorded; comparison
with the paper, numerics, core proofs, citations and build pending.**

Audited version: `paper/lattice-lebesgue/main.tex` / `main.pdf` as committed at the start of this audit (main.tex 685 lines, 76271 bytes).

## Duty 1 — Blind checks of STATUS items 10–17

### Blind derivations (written from the statements only, before reading the paper's arguments)

**Item 10 (Remark 6.2(a), divisor example).** S bounded, S ⊂ ⋃_{j≥1}{x₂ = 1/j}. A lattice point k ∈ NS has k₂ = N/j ∈ ℤ, so j | N; hence
Λ_N(W) \ NW₀ ⊂ ⋃_{j|N}{x₂ = N/j} and p_N ≤ d(N). Divisors pair as (j, N/j) with min ≤ √N, so d(N) ≤ 2√N; and 2√N ≤ N^{2/3} ⟺ N^{1/6} ≥ 2
⟺ N ≥ 64. So p_N ≤ N^{1−1/3} for N ≥ 64 and Corollary 1.9(iii) applies with ε = 1/3. (Since d(N) = N^{o(1)}, every ε < 1 works; ε = 1/3 is
a valid, weaker choice.)

**Item 11 (Lemma 7.1).**
(a) At the nodes, g(1/j) = e^{−j}: decreasing in j, so g is increasing (piecewise linear, continuous). e^{−j} < 1/j, and g(s) − s is linear
on each [1/(j+1), 1/j] and negative at both ends, so g(s) < s. In fact e^{−j} ≤ 1/(ej) ⟺ j ≤ e^{j−1} (true for j ≥ 1), so g(s) ≤ s/e,
which is stronger than the stated g(s) ≤ 2s/e. For s ∈ [1/(j+1), 1/j]: g(s) ≤ g(1/j) = e^{−j} = e^{1−(j+1)} ≤ e^{1−1/s}. All of (a) holds.
(b) For x = (2 − t, y) ∈ T₁ (0 < t ≤ 1, |y − ½| ≤ g(t)): ‖x − c‖₁ = (3/2 − t) + |y − ½| ≤ 3/2 − (t − g(t)) < 3/2 (c = (½,½)), so
T₁ ⊂ int D; the closure adds only t = 0, i.e. the tip P₁ ∉ W_O. Rotations give T₂–T₄; [0,1]² ⊂ int D (corners at ℓ¹-distance 1 from c).
(c) Depth argument: for x ∈ D and unit ξ, ξ·x − min_D ξ·z ≥ dist(x, ∂D) ≥ (3/2 − ‖x − c‖₁)/√2 (the faces of D have normals (±1, ±1)/√2).
For x ∈ T_ν at axial distance t from its tip this is ≥ (t − g(t))/√2 ≥ t(1 − 2/e)/√2 = t/C₁. Since cl W_O ∋ P_ν, u₋ = min_D ξ·x =
min_ν ξ·P_ν. So a point of W_O on ℓ_s = {ξ·x = u₋ + s} lies in a cusp at axial distance t ≤ C₁s/|ξ| (for s < |ξ|/(2√2) the square is not
met). A cusp whose tip is not a minimiser (gap γ_ν = ξ·P_ν − u₋ > 0) is missed for s < γ_ν/(1 + 2C₁) (points with t ≤ C₁s/|ξ| satisfy
ξ·x ≥ u₋ + γ_ν − 2C₁s). For a minimising tip, the normal cone of D gives |ξ·e_ν| ≥ |ξ|/√2 (e_ν = axis of T_ν), so along ℓ_s the coordinate
across the cusp changes at rate ≥ 1/√2; the cross-coordinate of points of the cusp with t ≤ C₁s/|ξ| ranges over an interval of length
≤ 2g(C₁s/|ξ|) (g increasing). Pieces near two minimising tips (ξ ∥ (±1, ±1)) are at positive distance, so a segment lies in one cusp.
Hence every segment has length ≤ 2√2 g(C₁s/|ξ|) for s < δ(ξ), and g(u) ≤ e^{1−1/u} (needs C₁s/|ξ| ≤ 1) gives ≤ 2√2 e·exp(−|ξ|/(C₁s)).
As this is o(s^γ) for every γ, (H) fails in every direction. **Reconstructed: VALID** (constant 2/e could be 1/e; harmless).

**Item 12 (§7.2, Theorem 1.7 does not apply to W_O).** Slopes of g: on [1/(j+1), 1/j] the slope is σ_j = (1 − e^{−1}) j(j+1) e^{−j}:
σ₁ ≈ 0.465, σ₂ ≈ 0.513, σ₃ ≈ 0.378, σ₄ ≈ 0.232, decreasing for j ≥ 2. At the node 1/j the left slope is σ_j and the right slope σ_{j−1};
σ_{j−1} > σ_j for j ≥ 3, so g has a strictly convex kink at every 1/j, j ≥ 3 (and a concave kink at ½). For any direction ξ (lattice or not)
and any s₀ > 0, W₋ contains T_ν ∩ {t < s₀/(2|ξ|)} for a minimising tip P_ν (since ξ·(x − P_ν) ≤ |ξ|(t + g(t)) ≤ 2|ξ|t). Two points on the
upper edge of the cusp at t = 1/j ± h (j large, h small) lie in W₋; their midpoint has cross-coordinate (g(1/j + h) + g(1/j − h))/2 > g(1/j),
so it is outside T_ν, and (being near the tip) outside the square and the other cusps. So W₋ is not convex for any ξ, s₀.
**Reconstructed: VALID.**

**Item 13 (§7.2, (H) for each cusp).** For T₁ and ξ = (1, 0): inf_{T₁} x₁ = 1 (attained on the base; not attained for T₁ \ [0,1]²). The
section x₁ = 1 + σ is the closed segment of length 2g(1 − σ) ≥ 2g(½) = 2e^{−2} ≥ 2e^{−2}σ for σ ∈ (0, ½]. So (H) holds with κ = 2e^{−2} ≤ 1,
γ = 1, s₀ = ½, and λ₀ = max{(2|ξ|/(κs₀))², 9} = max{(2e²)², 9} = 4e⁴ ≈ 218.4. The other cusps follow by the rotation ℛ, whose linear part
(x, y) ↦ (−y, x) lies in GL₂(ℤ) (directions (0, 1), (−1, 0), (0, −1); the translation part is irrelevant because Theorem 1.5 is uniform
in b). **Reconstructed: VALID.**

**Item 14 (Remark 7.3, weight computation).** With Hanson's inequality in the direction e₁, if at least a ≥ cN nonempty columns precede
the block I (|I| = N), the columns of I have ranks a + 1, …, a + N, and Σ_{j=a+1}^{a+N} ‖R_{m_j}‖/j ≤ max_{m∈I}‖R_m‖ · ln(1 + N/a)
≤ max · ln(1 + 1/c) ≤ max/c. Needing this from both sides (both orders) is why "on each side" is required. **Reconstructed: VALID**
(the sharper factor is ln(1 + 1/c)).

**Item 15 (Remark 7.4).** (i) Induction: n = 1 by (2.1) (|R| ≥ N, so ‖R‖ ≥ C₀H_N); for n ≥ 2, R_m = ∅ for m < 0, Lemma 2.4 with μ = 0 gives
‖R‖ ≥ C₀ Σ_{i=0}^{N−1}‖R_i‖/(i+1), and each R_i (0 ≤ i < N) satisfies Q^{(n−1)}_N ⊂ R_i ⊂ ℤ^{n−1}_{≥0}; so ‖R‖ ≥ C₀ⁿH_Nⁿ ≥ C₀ⁿlnⁿ(N + 1).
(ii) Hardy's inequality Σ_{k≥0}|c_k|/(k + 1) ≤ π‖f‖₁ for analytic polynomials f = Σ_{k≥0}c_k e(kt), applied in x₁ for fixed x′, then
integrated in x′ and iterated (each coefficient polynomial is again analytic in the remaining variables), gives
‖f‖₁ ≥ π^{−n} Σ_k |c_k| Π_j (k_j + 1)^{−1}; with c = 1_R and R ⊃ Q_N this is ≥ π^{−n}H_Nⁿ. **Reconstructed: VALID**, provided the cited
inequality is exactly Hardy's with constant π and weights 1/(k + 1) (to be checked in DEKL (2.62)).

**Item 16 (Problems 9.4, 9.5).** 9.4: for |u_j| = 1 the weights are 1/(1 + (j − 1)) = 1/j, so it is MPS up to the constant. Each term is
≤ |u_j|, so the right side is ≤ cΣ|u_j|, consistent with ‖f‖₁ ≤ Σ|u_j|. Test families (geometric growth, |u_j| = j^α, a large coefficient
before or after many unit ones, decreasing coefficients) do not refute it (in each case ‖f‖₁ ≥ max|u_j| or MPS covers the right side).
Neither MPS nor the proposal implies the other. Well posed and not trivially decided; labelled as unchecked. 9.5: for n ≥ 3 the fibres are
lattice points of hyperplane sections containing (n − 1)-balls of radius ≍ κ(λs)^γλ^{1−γ}…; with only (2.1)/Corollary 2.6 for the fibres
(exponent one), Lemma 2.4 gives ≍ ln²λ, not lnⁿλ; the missing fibre bound is "of the type of (Q*_{n−1})" (loosely: the fibres are not
confined to [−CN, CN]^{n−1} with C bounded, since the ratio box/cube grows like λ/i). Well posed as an open-ended problem.

### Comparison with the paper's text
(pending)

### Numerical item 17
(pending)

## Duty 2 — The verified core as written
(pending)

## Duty 3 — Wording versus status
(pending)

## Duty 4 — Citations and quotations
(pending)

## Duty 5 — Build and writing rules
(pending)

## Verdict
(pending)
