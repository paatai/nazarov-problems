# AUDIT — target polymer-tails (P131-Q3, problem N216)

## Claims under audit (constructor A, finished 2026-12-07 09:05 PT; `constructor_A.md`)
- Theorem A: Q(Φ > u) ≥ ½ exp(−C_A u^{1+d}) (any β with c(β) < ∞, ξ non-degenerate).
- Theorem D: Q(Φ > u) ≤ 2 exp(−c_D u^{1+d}) (d ≥ 3, ξ ∈ [a,b], α_dλ < 1; also Z^N uniformly in N) — via spreading, a decaying outward drift,
  collision Lemmas D2, D3, a change of measure and Talagrand's inequality. A + D: the right-tail exponent 1 + d conjectured by HKLN, in this regime.
- Proposition C: Q(Φ < −u) ≥ c e^{−Cu}, ⟨Z^l⟩ = ∞ for l > C ⇒ (L), (M) false (known in sharper form: Junk–Lacoin 2025).
- Theorems B, B′ (warm-up / finite horizon; superseded by D).

## Launched (2026-12-07 09:05 PT)
- Hostile audit (all claims + literature, esp. Junk's work on lower tails of W): bc-2b772682… → `audit_hostile.md`.
- Blind reconstruction A, level 1 (`blind_statements_A.md`: A1 = Thm A, A2 = Prop. C): bc-b2c8ab1d… → `blind_reconstruction_A.md`.
- Blind reconstruction B, level 1 (`blind_statements_B.md`: B1 = Thm B, B2 = Thm D): bc-481a60ee… → `blind_reconstruction_B.md`.
