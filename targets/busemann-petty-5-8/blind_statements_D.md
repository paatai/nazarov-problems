# Blind statements D — busemann-petty-5-8 (N112), fourth pass

For the BLIND RECONSTRUCTION only. Do not read `constructor_D.md`, `code_D/`, `audit_hostile_D.md` or `code_hostile_D/`. You may read
`targets/ROLES.md`, `NOTE.md`, `constructor_A.md`, `constructor_B.md`, `constructor_C.md`, their audit and blind-reconstruction reports,
`AUDIT.md` up to and including 'Coordinator's verdict, third pass', and the final paper `paper/busemann-petty-5/main.tex` (version 3).
Owner directive: qualitative statements with any constants suffice; do not optimize constants.

## Notation (as in `constructor_B.md` §0, `constructor_C.md` §0 and the paper)
(BP5): h_K(θ) vol_{n−1}(K ∩ θ^⊥) is constant on the sphere. K ⊂ ℝ^n is an origin-symmetric convex body of revolution about the x_n-axis,
n = 2k + 2 even, M its meridian section (a planar convex body symmetric in both axes), normalized by R = Z = 1 (equatorial and polar radii).
For angles θ measured from the axis, h(θ) = h_M(sin θ, cos θ) and ρ(θ) = ρ_M(sin θ, cos θ); H(s) = h(arcsin s), u = 1/H, g(z) = ρ(arccos z)^{n−1};
η = h − 1, φ = ρ − 1. The Euler form of (BP5) for bodies of revolution (B Prop. 1.2, verified): P_k(δ)[u − 1](s) = P_k(0)(g(s) − 1) for
0 < s ≤ 1, with δ = t d/dt, t = s², P_k(x) = ∏_{j<k}(x + j + ½), and h ∈ C^k(0, π). Theorem C1 (verified): if ρ − 1 has finitely many sign
changes on (0, π/2), then K = B^n. S^-_U(f) is the number of sign changes of f on an interval U; sign changes "accumulate" at a point if
every neighbourhood contains infinitely many.

## Statements
- **R1 (same-arc crossing lemma).** Let M ⊂ ℝ² be a convex body with 0 in its interior and U an open interval of angles. Then
  S^-_U(h_M − 1) ≥ S^-_U(ρ_M − 1) − 2 and S^-_U(ρ_M − 1) ≥ S^-_U(h_M − 1) − 2. In particular the sign changes of h − 1 accumulate at an angle
  iff those of ρ − 1 do.
- **R2 (structure at an interior accumulation point).** For even n ≥ 4 and a (BP5) body of revolution with R = Z = 1, let 𝒜 ⊂ [0, π/2] be the
  set of accumulation points of sign changes of h − 1. Then 𝒜 is closed and invariant under α ↦ π/2 − α, and for every a ∈ 𝒜 ∩ (0, π/2):
  η^{(j)}(a) = η^{(j)}(π/2 − a) = 0 for 0 ≤ j ≤ k.
- **R3 (no interior accumulation).** For even n = 2k + 2 ≥ 6 and every (BP5) body of revolution with R = Z = 1: 𝒜 ∩ (0, π/2) = ∅.
- **R4 (the two ends).** For even n = 2k + 2 ≥ 6, (BP5), R = Z = 1: with W_e(x) = u(√(1 − x)) − 1 (support side at the equatorial normal),
  if ∂_x^j W_e(0) = 0 for 0 ≤ j ≤ k − 1, then h ≡ 1 near α = 0 and near α = π/2. (For n = 6 the hypothesis says r_e = 1.)
- **R5 (main theorem).** For every even n ≥ 6, every origin-symmetric convex body of revolution in ℝ^n solving (BP5) is an ellipsoid. No
  smoothness is assumed.
- **R6 (optional, n = 4).** For n = 4: if h ∈ C²(0, π/2), then 𝒜 ∩ (0, π/2) = ∅.

## What to report
For each Ri: proved / false (counterexample) / not reconstructed; extra hypotheses; which verified results (B Prop. 1.2, C1, C Lemma 1.2,
the paper's lemmas) you use, with their hypotheses. Priority: R1, R2, R3, R4, R5, R6. This would settle (BP5) for bodies of revolution in
even dimensions n ≥ 6, so be especially careful about uniqueness arguments (iterations on shrinking windows), the regularity actually available
(h ∈ C^k(0, π) only), and the endpoints α = 0, π/2. Numerical evidence is welcome but is not a proof.
