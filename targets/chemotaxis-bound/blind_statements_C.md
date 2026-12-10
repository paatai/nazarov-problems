# Blind statements C — chemotaxis-bound (N178), third pass

For the BLIND RECONSTRUCTION only. Do not read `constructor_C.md`, `code_C/`, `audit_hostile_C.md` or `code_hostile_C/`. You may read
`targets/ROLES.md`, `NOTE.md`, `constructor_A.md`, `constructor_B.md`, their audit and blind-reconstruction reports, `AUDIT.md` up to and
including the second-pass verdict, and the final paper `paper/chemotaxis-bound/main.tex` (version 2).

## Notation (as in the paper, version 2)
μ = γ/8, r₁ = 2^{−1/2}, the potential H (H′ = 0 on (0, r₁), H′(r) = −γ(r² − r₁²)/(2r) on (r₁, 1), H′(r) = −γ/(4r) on (1, ∞)),
m(r) = r e^{H(r)}, the radial process R with transition density q_t with respect to m, D_t(r₀, r) = e^{H(r)} q_t(r₀, r), τ_a the hitting
time of a by R, a_K = r₁ + Kγ^{−1/2}, p₁(x,y) = ½ (x/y)^{μ/2} e^{−(x+y)/2} I_μ(√(xy)) (the time-one density of the squared Bessel process of
dimension 2 − 2μ killed at 0; paper, line 974), T_{1/2} and the process of Conjecture conj:F (paper, lines 963–1001), Conjecture conj:L
(line 1020), Remark rem:conditional (line 1030), Corollary cor:B (line 179), Lemma lem:oneball and Theorem thm:F, and the radial norm
‖P_t‖^rad_{1→∞} (the supremum of P_tρ₀ over radial probability densities ρ₀ on ℝ²).

## Statements
- **R1 (Bessel bounds).** For all μ > 0 and x, y > 0: (F2a) p₁(x,y) ≤ 1/(2√(2πμ)) (claimed sharp, as x = 2μ, y → 0), and
  (F2b) p₁(x,y) ≤ (2√e)^{−1} y^{−1/2}.
- **R2 (Conjecture conj:F).** For γ ≥ 100 and y₀ > ½ the law of T_{1/2} under P_{y₀} has a density f(s; y₀) with
  s f(s; y₀) ≤ C_F γ^{1/2} for all s > 0, with an absolute constant C_F (claimed C_F ≤ 0.655).
- **R3 (item (iii) of conj:L, strong form).** For γ ≥ 100, a ∈ [a₁, 1) and r₀ ∈ (a, 1], the law of τ_a under P_{r₀}, restricted to
  [¼, ∞), has a density bounded by an absolute constant (claimed ≤ 51.4, decreasing in γ, ≤ 0.015 at γ = 400).
- **R4 (on-diagonal bound).** For every γ > 0, x > 0 and u > 0: D_u(x,x) ≤ 8/x² + 4/(x√u).
- **R5 (the global radial bound).** For γ ≥ 100 and t ≥ 1: sup_{r₀, r > 0} D_t(r₀, r) ≤ max{640π, 66.9 + 60.9 γ^{1/4}}, hence
  sup_{t≥1} ‖P_t‖^rad_{1→∞} ≤ max{320, 10.7 + 9.7 γ^{1/4}}; with Corollary cor:B the exact order is γ^{1/4}. (Any explicit constants
  count; the point is a bound C γ^{1/4} for large γ.)
- **R6 (item (ii) of conj:L, test).** Decide, by proof or by careful numerics, whether item (ii) of conj:L can hold as stated for large a,
  or whether the exponent H(0) − H(a) there must be replaced by H(a′) − H(a) (a′ as in the paper). Report evidence either way.

## What to report
For each Ri: proved / false / not reconstructed; extra hypotheses; constants (yours versus the claimed ones). Priority: R1, R5 (you may
use R2–R4 if you prove them), R4, R2, R3, R6. Numerical checks are welcome as evidence.
