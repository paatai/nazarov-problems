# AUDIT — sat-composition (N167, P044-Q2)

## Constructor A (bc-a9f8f810…, `constructor_A.md`, finished 2026-12-07 19:21 PT) — claims under audit
Claims the characterization: Theorem B — for φ ≠ id, C_φ is SAT ⟺ β < 1 a.e. on E = {|φ| = 1} (⟺ a.e. on E a finite angular derivative with
|φ′| < 1); Theorem A — for every non-rotation, lim‖S^{*n}C_φS^n f‖² = ∫_{E∩O_>}|f∘φ|² dm (forward part stays in H² where β > 1: φ/z maps a
sawtooth region into 𝔻; backward part leaves H² where β < 1: z/φ does; one Cauchy–Carleson lemma; {β = 1} null by the verified WAT Lemma 2.2).
Corollaries: φ(0) = 0 case; the sharp form of NS Theorem 3.4 on arcs (SAT ⟺ |φ′| ≤ 1 on the arc); inner φ: limit m(O_>) ≥ arccos|φ(0)|/π, equality for
automorphisms; infinite angular derivative ⇒ not SAT. Constructor's risk point: Lemma 2.2 (Cauchy's theorem on truncated sawtooth regions).

## Launched (2026-12-07 19:21 PT)
- Hostile audit (maximally skeptical; every lemma + literature): bc-4a303715… → `audit_hostile.md`.
- Blind reconstruction, level 1 (`blind_statements.md`: S1 = Theorem A, S2 = Theorem B, S3 = Corollary 6.3, S4 = Corollary 6.2; may cite the verified
  WAT work): bc-54f85707… → `blind_reconstruction.md`.
