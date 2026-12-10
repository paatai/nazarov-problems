# Blind statements E — busemann-petty-5-8 (N112), fifth pass

For the BLIND RECONSTRUCTION only. Do not read `constructor_E.md`, `code_E/`, `audit_hostile_E.md` or `code_hostile_E/`. You may read
`targets/ROLES.md`, `NOTE.md`, `constructor_A.md` to `constructor_D.md`, their audit and blind-reconstruction reports (including
`blind_reconstruction_D.md`, with R6 and Remark R6⁺), `AUDIT.md` up to and including 'Coordinator's verdict, fourth pass', and the paper
`paper/busemann-petty-5/main.tex` (version 4, under audit; its Theorem H(b) and Proposition 7.15 treat n = 4 under extra regularity).
Owner directive: qualitative statements with any constants suffice; do not optimize constants.

## Notation (as in `blind_statements_D.md`)
(BP5): h_K(θ) vol_{n−1}(K ∩ θ^⊥) is constant on the sphere. K ⊂ ℝ⁴ is an origin-symmetric convex body of revolution about the x₄-axis (n = 4,
k = 1), M its meridian section (a planar convex body symmetric in both axes), normalized by R = Z = 1. For angles measured from the axis,
h(θ) = h_M(sin θ, cos θ), ρ(θ) = ρ_M(sin θ, cos θ); H(s) = h(arcsin s), u = 1/H, g(z) = ρ(arccos z)³. The Euler form of (BP5) for bodies of
revolution (B Prop. 1.2, verified) with k = 1: (δ + ½)[u − 1](s) = ½(g(s) − 1) for 0 < s ≤ 1, δ = t d/dt, t = s²; and h ∈ C¹(0, π) (this is all
the regularity the equation gives a priori for n = 4). Theorem C1 (verified): if ρ − 1 has finitely many sign changes on (0, π/2), then K is
the ball. The equator is not a ridge of the meridian (paper Lemma lem:R4, verified). Verified fourth-pass tools: the same-arc crossing lemma
(D R1), the structure of the accumulation set (D R2, with the endpoint correction of hostile F1), R6 (n = 4, interior, under h ∈ C²).

## Statements
- **R1 (the two ends, n = 4, no regularity hypothesis).** There is ε > 0 with h ≡ 1 on [0, ε] and on [π/2 − ε, π/2].
- **R2 (interior, n = 4, only h ∈ C¹).** The sign changes of h − 1 do not accumulate at any point of (0, π/2).
- **R3 (main theorem).** Every origin-symmetric convex body of revolution in ℝ⁴ solving (BP5) is an ellipsoid; no smoothness is assumed.
  (With the verified fourth-pass theorem, (BP5) is then settled for bodies of revolution in every even dimension n ≥ 4.)
- **R4 (planar convex geometry).** Let M ⊂ ℝ² be a convex body with 0 in its interior, q(ψ) = ρ(ψ)e(ψ) its boundary point in direction ψ, and
  B(ψ) the set of angles β ∈ (ψ − π/2, ψ + π/2) of outer normals at q(ψ). (a) The one-sided derivatives satisfy |ρ′(ψ±)| ≤ ρ(ψ) max_{β∈B(ψ)} |tan(β − ψ)|.
  (b) If B(ψ₀) is a single point β₀ = ψ₀ (the normal at q(ψ₀) is radial), then the Lipschitz constant of ρ on [ψ₀ − r, ψ₀ + r] tends to 0 as r → 0;
  and the one-sided analogue holds when only one-sided normal limits are radial.

## What to report
For each Ri: proved / false (counterexample) / not reconstructed; extra hypotheses; which verified results you use, with their hypotheses.
Priority: R1, R2, R3, R4. This would settle (BP5) for bodies of revolution in ℝ⁴, so be especially careful about: what regularity is really
available (h ∈ C¹ only), one-sided accumulation and how it transfers under α ↦ π/2 − α, the behaviour of normals at the tangency points, the
endpoints α = 0 and π/2 (where the gain of the n ≥ 6 argument is x⁰ = 1), and any Gronwall or absorption step. Numerics are evidence only.
