# Blind reconstruction C — statements only (target lattice-lebesgue, problem N223; constructor B, localization part)

Setting: `NOTE.md` §§1–5 only (do not read `NOTE.md` §6, `constructor_A.md` §7, `constructor_B.md`, any audit file, `code_B/`, or
`blind_statements_D.md`). Notation: 𝕋 = ℝ/ℤ, e(x) = e^{2πix}; for f ∈ ℓ¹(ℤ²), F_f(t) = Σ_k f(k)e(k·t) and ‖f‖_W = ∫_{𝕋²}|F_f|; for finite A ⊂ ℤ²,
‖A‖ = ‖1_A‖_W; Q_N = {0,…,N−1}². C₀ is the McGehee–Pigno–Smith constant. "ln² x" means (max(ln x, 0))².

Tools you may use without proof: invariance of ‖·‖_W under integer translations, under f ↦ f∘U^{−1} (U ∈ GL₂(ℤ)) and under modulation
f ↦ f·e(k·θ); the Fejér kernel; the McGehee–Pigno–Smith inequality (Ann. of Math. 113 (1981)): ∫₀¹|Σ_j u_j e(a_j t)| dt ≥ C₀ Σ_j |u_j|/j for integers
a₁ < ⋯ < a_m and complex u_j; Hanson's fibre inequality in weighted form (arXiv:2003.01561, Thm 1.2): for finitely supported f on ℤ² with nonzero
columns f_{m₁}, …, f_{m_J} (m₁ < ⋯ < m_J), ‖f‖_W ≥ C₀ Σ_j ‖f_{m_j}‖_W / j; Brunn's concavity of sections of planar convex sets; standard convex geometry.

**Definitions.** A *cone* is C = ⋃_{i=1}^q Σ_i with Σ_i closed convex sectors with vertex 0 and nonempty interior; C° = ⋃_i int Σ_i. C is *admissible* if
C \ {0} lies in an open half-plane, i.e. there are a primitive π ∈ ℤ² and γ ∈ (0,1] with π·x ≥ γ|π||x| on C. A finite R ⊂ ℤ² has a *clean corner of type C
and radius r at p ∈ ℝ²* if, with B = B(p,r), either ℤ² ∩ (p + C°) ∩ B ⊂ R ∩ B ⊂ p + C (convex type) or (ℤ² ∩ B) \ (p + C) ⊂ R ∩ B ⊂ ℤ² \ (p + C°)
(complementary type).

## Claims to reconstruct (prove or refute each, with your own proof; constants need only be reconstructed up to absolute factors unless stated)

**C1 (localization).** For a Borel probability measure μ on 𝕋² with Fourier coefficients μ̂(k) = ∫ e(−k·s) dμ(s), any v ∈ ℤ² and f ∈ ℓ¹(ℤ²):
‖f·μ̂(· − v)‖_W ≤ ‖f‖_W.

**C2 (clean corners).** If C is admissible and R ⊂ ℤ² is finite with a clean corner of type C and radius r ≥ r₀(C) at some p ∈ ℝ², then
‖R‖ ≥ c(C) ln² r − c′(C), with c(C) > 0 (the claimed explicit form is (C₀²/16)[ln²(ℓ_Cγ′r/(12κ)) − ln²(q + e + ℓ_C)] − ε, ε = 0 for the convex type and 1 for
the complementary type; for the right angle C = [0,∞)²: ‖R‖ ≥ (C₀²/16)[ln²(0.0318 r) − 2.41] for r ≥ 45).

**C3 (convex caps).** If K ⊂ ℝ² is compact convex, K_H := {x ∈ K : x₁ ≤ min_K x₁ + H} ⊂ B(p,ρ) for some H ≥ 3, ρ ≥ 1, and R agrees with K near p in the
sense ℤ² ∩ int K ∩ B ⊂ R ∩ B ⊂ K (or the complementary version) with B = B(p, 3ρ + 4), then ‖R‖ ≥ (C₀²/16)[ln²(λ(H − 2)) − ln²(e + λ)] − ε, where
λ = σ(H)/H and σ(H) is the length of the section of K at depth H (and the same in any primitive lattice direction).

**C4 (Example O satisfies the conjecture).** Let W_O = [0,1]² ∪ T₁ ∪ T₂ ∪ T₃ ∪ T₄, where T₁ = {(2 − s, y) : 0 < s ≤ 1, |y − ½| ≤ g(s)} with 0 ≤ g ≤ e^{−1} (g the
piecewise-linear interpolation of e^{−1/s} at s = 1/j, as in `NOTE.md`) and T₂, T₃, T₄ its rotations by multiples of π/2 about (½, ½). Then for all real
N ≥ 343 and all b ∈ ℝ²: ‖ℤ² ∩ (NW_O + b)‖ ≥ (C₀²/16)[ln²(0.0041N) − 2.41]. In particular the conjecture holds for W_O.

**C5 (tame planar sets).** Let W ⊂ ℝ² be bounded. Each of the following implies ‖ℤ² ∩ (NW + b)‖ ≥ c ln² N for all N ≥ N₀(W) and all b (hence the
conjecture when W contains a ball): (a) for some open disc B₀ and closed convex K, int K ∩ B₀ ⊂ W ∩ B₀ ⊂ K (or B₀ \ K ⊂ W ∩ B₀ ⊂ B₀ \ int K), and
∂K ∩ B₀ contains a connected arc not contained in a line; (b) some extreme point x₀ of conv W̄ has a neighbourhood in which W lies between x₀ + C° and
x₀ + C for a cone C; (c) W = cl(int W) ≠ ∅ and ∂W is a finite union of C² arcs, any two of which meet only at endpoints (cusps allowed).

**C6 (one corner suffices for the lattice statement).** If Q_N ⊂ R ⊂ ℤ² is finite and R \ Q_N avoids B(v, r) for one corner v of Q_N, then
‖R‖ ≥ (C₀²/16)[ln²(0.0318 r) − 2.41]; in particular the one-sided case Q_N ⊂ R ⊂ [0, CN]² of the lattice statement holds.
