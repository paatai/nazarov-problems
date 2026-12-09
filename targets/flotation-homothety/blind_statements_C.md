# Blind statements, third pass (N123, flotation-homothety)

Written by the coordinator for the blind reconstruction of the third pass. Statements only; no proofs. Notation and
all cited results are those of the final paper `paper/flotation-homothety/main.tex` (version 2): the convex floating
body K^D, the functionals Φ_λ, Φ₀, Ψ₂, the map ψ = ψ_K, Proposition `prop:reform` (K^D = λK ⟺ Φ_λ(K) ≡ c),
Proposition `prop:limit`, Lemma `lem:normalise`, Lemma `lem:psi2`, Lemma `lem:functionals` and the set-up of §`ss:setup`
for Theorem `thm:local`.

**Setting.** K ⊂ ℝ² is an origin-symmetric convex body with support function h_K = 1 + v, where v is real and
π-periodic. Normalisation (N): v̂₀ = v̂₂ = v̂₋₂ = 0. Norms: d_j := ‖v‖_{C^j} = Σ_{i≤j} sup|v^{(i)}| (sum norm, as in the
paper).

**Proposition A (expansion step at C⁴).** Assume (N), d₄ ≤ 0.01 and 0 < λ ≤ 0.4. If Φ_λ(K) ≡ c, then
d₂ ≤ C_A λ² d₄ with C_A = 189.3.

**Proposition C′ (linear step at C², no condition on d₁/λ³).** Assume (N), v ∈ C², 0 < λ ≤ 0.4 and
d₂ ≤ min{0.01, c₀′λ²} with c₀′ = 0.0260. If Φ_λ(1 + v) ≡ const, then v = 0.

**Theorem C4.**
- (a) (normalised form) If v ∈ C⁴, (N) holds, ‖v‖_{C⁴} ≤ Γ₄ := 1.37·10⁻⁴, and K^D = λK for some D ∈ (0, ½) and
  λ ∈ (0, 0.4], then K = B (the unit disc).
- (b) (GL(2) form) Let γ₄ := 3.8·10⁻⁷. If an origin-symmetric convex body K satisfies K^D = λK for some
  D ∈ (½ − 1/9, ½) and λ > 0, and ‖h_{AK} − 1‖_{C⁴} < γ₄ for some A ∈ GL(2), then K is an ellipse centred at the
  origin. (The constructor states the constant of Lemma `lem:normalise` with M = 4 as C₄ ≤ 357.6.)

**Variant.** With λ ≤ ½ in place of λ ≤ 0.4: (b) holds for D ∈ (0.348, ½) with γ₄ = 1.95·10⁻⁷.

**Comparison.** The paper's Theorem `thm:local` has C⁹, ‖f‖_{C⁹} ≤ 2·10⁻⁶, λ ≤ 1/5, D ∈ (23/50, ½) and a non-explicit γ.

**Levels.** Level 1: prove Theorem C4(a) and (b) with some explicit absolute constants Γ₄, γ₄ > 0 and some explicit
ε > 1/25 in D ∈ (½ − ε, ½) (C⁴ is the point; the constants may be worse). Level 2: reach the stated constants
(C_A = 189.3, c₀′ = 0.0260, Γ₄ = 1.37·10⁻⁴, C₄ ≤ 357.6, γ₄ = 3.8·10⁻⁷, ε = 1/9), or say exactly which you cannot.
