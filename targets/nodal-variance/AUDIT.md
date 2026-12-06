# AUDIT — target nodal-variance (P127-Q1)

Claim (constructor_A.md): Var N(f_n) ≤ C n^{7/2} for all n (limsup n^{−7/2} Var N ≤ 1/(π√2)) for the number N(f_n) of nodal domains of
random spherical harmonics of degree n (previous best: n^{4−2/15}, Nazarov–Sodin 2020).

## Blind reconstruction (level 1)
- Agent: fresh subagent, 2026-12-06 01:49 PT. File: `blind_reconstruction.md`.
- Phase 1: independent proof by the same mechanism (N bounded (Courant) and BV on H_n ≅ R^{2n+1}; exact Gaussian-interpolation variance
  identity; pivotal jump |J| ≤ 2 leaves ∬|K|ρ_t with ρ_t a two-point Kac–Rice density; non-degeneracy: two-point determinant ≳ d^{10}
  near the diagonal and ≳ 1 elsewhere, antipodal set by symmetry; Bernstein: n²·n^{3/2}).
- Phase 2: A's explicit constants (Lemmas 5.3–5.4, 6.2, 6.4, 6.6; limsup 1/(π√2)) re-derived; known bound n^{4−2/15} confirmed (NS 2020
  from the 2009 ε^{15} estimate). Bibliographic point: the topological-event covariance formula is Beliaev–Muirhead–Rivera (not
  Beliaev–McAuley–Muirhead). If BMM's planar R^{7/2} bound is confirmed, the novelty is modest (adaptation to the sphere).
- Verdict: **VALID**.

## Hostile audit (+ literature)
- Pending (`audit_hostile.md`).
