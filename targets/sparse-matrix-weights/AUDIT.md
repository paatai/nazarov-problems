# AUDIT — sparse-matrix-weights (N031 / P114-Q2)

## Blind reconstruction, level 1 (bc-82a68797…, `blind_reconstruction.md`), finished 2026-12-07 03:00 PT — recorded by the coordinator
- **Claim 1 (linear bound under the nested-averages condition (C) and its dual): VALID**, in the stronger form ‖L_S ⊗ I₂‖ ≤ 155·√(1+C)·Q, via the
  Bickel–Culiuc–Treil–Wick testing theorem for f ↦ L_S(Vf) from L²(V) to L²(W) (radius 0, Carleson constant 72e); diagonal terms ≤ Q·v_e(I) by A₂,
  cross terms ≤ CQ·v_e(I) by (C), sparse sum ≤ 8Q·v_e(J) since ⟨Ve,e⟩ is a scalar A₂ weight with constant ≤ Q. Commuting averages and scalar
  ⟨W⟩⟨V⟩ give C = 1.
- **Claim 2 (no transference for positive operators): VALID with D = the DPTV stopping family and S = D** (that family is ½-sparse via the
  terminal grandchildren, so R ≤ 2L_S); with D = all dyadic intervals the statement given in the blind prompt is false (R1 = ∞ a.e.). This matches
  constructor A's Theorem C, which is stated for the DPTV weight with its stopping family; the imprecision was in the coordinator's prompt. Lower
  bound ‖R ⊗ I₂‖ ≥ 0.03·Q^{3/2} by testing on f = W^{−1}a₀ (all cross terms positive); on the same weight W_I V_I = Q·Id, so Claim 1 gives
  ‖L_S‖ ≤ 220Q. Numerics (evidence): ‖Rf‖/‖L_S f‖ ≈ 0.097·√Q up to Q = 1280.
Hostile audit pending.

