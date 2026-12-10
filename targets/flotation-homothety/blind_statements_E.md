# Blind statements E — flotation-homothety (N123), fifth pass

For the BLIND RECONSTRUCTION only. Do not read `constructor_E.md`, `code_E/`, `audit_hostile_E.md` or `code_hostile_E/`.
Notation: `constructor_D.md` §1 (verified in the fourth pass) and the paper `paper/flotation-homothety/main.tex`
(§ss:setup–§ss:linear, lem:normalise, prop:limit, prop:reform, lem:multipliers, lem:firstvar, lem:B1, lem:Rprime,
prop:Cprime; Problem prob:tame and Remark rem:conditional state what is wanted). You may use, as proved, the paper's lemmas
and the fourth-pass results Lemmas D.2–D.4 (lem:chordid, lem:chordid2, lem:YW), Proposition D.7 (prop:A3), Theorem D.8
(prop:rig3, thm:local3(a)) and Lemma D.10 (lem:bilinear). In brief: K origin-symmetric with support function h on the circle
T, f = h − 1 real and π-periodic, d_j = Σ_{i≤j} ‖f^{(i)}‖_∞, (SA) means d₂ ≤ η₀ = 1/100 and 0 < λ ≤ λ₀ (here λ₀ = 2/5),
Φ_λ is the functional whose constancy expresses K^D = λK (prop:reform), L_λ its linearisation at the disc, and
N_λ(f) = Φ_λ(1+f) − Φ_λ(1) − L_λ f the remainder.

## Statements
- **R1 (key identity).** Let K be origin-symmetric with h ∈ C²(T), h + h″ > 0, and R = h² + h′² (so R = |x|² at the boundary
  point x(β) = h(β)e(β) + h′(β)e′(β)). With β₊(θ,u), b(θ,u) and ℓ(θ,u) = b(θ,u) + b(θ,−u) as in the paper (the normal angle
  of the upper endpoint of the chord at level u, the half-chord lengths and the chord length):
  (a) R(β₊(θ,u)) = u² + b(θ,u)² for |u| < h(θ);
  (b) ½(b(θ,u)² − b(θ,−u)²) = ½[R(β₊(θ,u)) − R(β₊(θ,−u))];
  (c) if λ max h < min h, then with u₁ = λh(θ), τ⁻(θ) = β₊(θ,u₁), τ⁺(θ) = β₊(θ,−u₁):
      Φ_λ′(θ) = ½ ℓ(θ,u₁) h′(θ) + (1/(4λ)) [R(τ⁺(θ)) − R(τ⁻(θ))].
- **R2 (tame cubic remainder = Problem prob:tame).** Under (SA), f ∈ C³ and d₃ ≤ η₀: N_λ(f) ∈ C³ and
  ‖N_λ(f)‴‖_∞ ≤ C_N (d₃ + d₂/λ)(d₂ + d₁/λ) with C_N independent of λ and f. (Claimed: C_N ≤ 5.9276; more precisely
  ‖N_λ(f)‴‖ ≤ (K₁d₁d₃ + K₂d₂²)/λ + K₃d₁d₃ with K₁ ≈ 3.7252, K₂ ≈ 4.1626, K₃ ≈ 5.5059.) Any explicit absolute constant counts.
- **R3 (inversion on high frequencies).** For 0 < κ ≤ ½ and 0 < λ ≤ sin(κ/16), let N₀ = ⌈κ/λ⌉. If G ∈ C(T) is π-periodic with
  Fourier coefficients Ĝ_k = 0 for |k| ≤ N₀, then ‖G‖_∞ ≤ C_L(κ) ‖L_λ G‖_∞, with C_L(κ) explicit and of order κ⁻² as κ → 0.
  (Claimed: C_L(0.091) ≤ 4478.3.)
- **R4 (two-scale step).** Assume (SA), f ∈ C³(T), d₃ ≤ η₀, f̂₀ = f̂_{±2} = 0, and Φ_λ(1+f) constant. For every decomposition
  f = f_< + f_> into π-periodic functions with f_< ∈ C⁴(T), and ϱ_≶ = f_≶ + f_≶″:
  d₂ ≤ A_< λ²‖ϱ_<″‖ + A_> λ‖ϱ_>′‖ + A₀ λ² d₃ + A_q λ d₁ d₂ with absolute constants
  (claimed A_< ≤ 2.2200, A_> ≤ 7.5917, A₀ ≤ 179.50, A_q ≤ 14.761).
- **R5 (uniform C³ local rigidity).** (a) There is γ_u > 0 (claimed 2.29·10⁻⁷) such that: if 0 < λ ≤ 2/5, f ∈ C³(T) is real,
  π-periodic, f̂₀ = f̂_{±2} = 0, ‖f‖_{C³} ≤ γ_u and Φ_λ(1+f) is constant, then f = 0. (b) There is γ′_u > 0 (claimed 1.87·10⁻⁹)
  such that: if K is origin-symmetric, K^D = λK for some D ∈ (7/18, ½) and λ > 0, and ‖h_{AK} − 1‖_{C³} < γ′_u for some
  A ∈ GL(2), then K is an ellipse centred at 0. γ′_u does not depend on D.

## What to report
For each Ri: proved / false (counterexample) / not reconstructed; extra hypotheses; the constants you obtain (any explicit
constants are acceptable; compare with the claimed ones, and if yours are worse say whether the claimed ones look plausible).
Priority: R1, R2, R5 (assuming R3, R4 if necessary, and say so), R4, R3. Numerical tests only as evidence.
