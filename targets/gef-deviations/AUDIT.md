# AUDIT — target gef-deviations (P067-Q8, problem N078)

## Claims under audit (constructor A, finished 2026-12-07 09:21 PT; `constructor_A.md`)
- Theorem 4.1 (t ≍ r): −log P{±r n̄(r,h) > κr} ≍ r², with liminf ≥ cκ²/log(1/κ) for small κ and limsup ≤ min(4κ/A_±, C_h κ²).
- Theorem 4.2 (r ≪ t ≪ r³): log P{±r n̄ > t} = −(1 + o(1))4rt/A_± (sharp upper bound on probabilities conditional on a Seip–Wallstén-type lemma;
  unconditionally within a factor 0.991).
- Proposition 4.3 / Corollary 4.4: exponential moments at speed r² have a threshold at θ = 4/A₊; Tsirelson's Gaussian asymptotics fail at t = Kr
  for large K. Tools: Theorem A (Jensen over a lattice cell, Gaussian density bounds), Theorem B (the well event; change of measure).
- Open: the rate function for fixed κ (and removing log(1/κ)); sharp results for t ≳ r³.

## Launched (2026-12-07 09:21 PT)
- Hostile audit (all claims + literature): bc-ad9780c3… → `audit_hostile.md`.
- Blind reconstruction, level 1 (`blind_statements.md`: G1 = Thm 4.1, G2 = Thm 4.2, G3 = Prop. 4.3 + Cor. 4.4): bc-8ceef7a4… →
  `blind_reconstruction.md`.
