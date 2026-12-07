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

## Blind reconstruction, level 1 (bc-8ceef7a4…, `blind_reconstruction.md`), finished 2026-12-07 09:46 PT — recorded by the coordinator
From `blind_statements.md` only, own proofs. **G1, G2, G3 VALID** (G3 in the range of the constructor's statement):
- G1 (Thm 4.1): lower bound on −log P by averaging over a sparse shifted lattice (Gram matrix ≈ I, explicit Schur-test Riesz bound; no
  interpolation theory) and Gaussian density bounds, Λ_r(θ) ≲ r²θ²log(1/θ), hence κ²/log(1/κ); upper bound 4κ/A_± by centring at a maximum of
  −Δh and scaling the first ≈ ρ²r² Taylor coefficients by e^{−s} (likelihood ratio ≥ e^{−2s(N+1)}; the scaled function is again Gaussian, with
  explicit mean and Li₂ covariance for log|F̂|; Chebyshev).
- G2 (Thm 4.2): the probability lower bound is the same construction (unconditional); the sharp upper bound uses lattices with cell area ↓ π,
  i.e. the lattice case of the sufficiency half of the Seip–Wallstén theorem (J. reine angew. Math. 429 (1992) 91–106, 107–113; exact statement
  checked in Seip's announcement, arXiv:math/9204238, Thm 1.2) — a published theorem, as the constructor's Lemma 2.3(2) ("cited theorem")
  says; uniformity over shifts is automatic (Fock-space translations are unitary). Unconditionally (Schur-test square lattice, cell 3.17)
  the slope is obtained up to the factor π/3.17 = 0.991.
- G3 (Prop. 4.3 + Cor. 4.4): VALID for 0 ≤ θ < 4/A₊ (symmetrically −4/A₋ < θ ≤ 0); Λ_r ≥ c r⁴ for θ > 4/A₊ via the construction with s ≍ r²
  (unconditional). The literal "all θ < 4/A₊" in `blind_statements.md` fails for θ < −4/A₋ (apply the bound to −h); this is a wording slip
  of the coordinator's blind statement — `constructor_A.md` Proposition 4.3 is stated for θ > 0, exactly the verified range.
Status: G1–G3 blind-verified; hostile audit (bc-ad9780c3…) running; it should also confirm that the sharp slope rests only on the published
Seip–Wallstén theorem.

