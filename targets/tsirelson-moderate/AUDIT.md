# AUDIT — tsirelson-moderate (N077, P067-Q7)

## Constructor A (bc-9240650c…, `constructor_A.md`, finished 2026-12-07 16:40 PT) — claims under audit
Claims a full answer YES to P067-Q7: Theorem 1 (log E e^{λX_r} = (1 + o(1))(λ²/2) Var X_r as r → ∞, λ → 0, uniformly, no relation between λ and r;
error C_h(λ^{1/8} + r^{−1} log^{3/2} r)); Theorem 2 (the Gaussian MDP under t/r → 0, both tails, any t(r) > 0); Corollary 3 (t = κr: rate constants ~ κ²/2
in standardized units as κ → 0; would answer Problems 7.2 and 7.4 of paper/gef-deviations). Method: blocks of side λ^{−1/2}, corridors of width
√(24 log(1/λ)), regularization of log at scale ε = λ, decoupling by Gaussian interpolation (Lemma 5), a-priori bounds via Jensen over lattice cells.
Constructor's weak points: Lemma 5 and the uniformity in r of (4.2). Literature check pending.

## Launched (2026-12-07 16:40 PT)
- Hostile audit (every lemma + literature; maximally skeptical): bc-5b3dff41… → `audit_hostile.md`.
- Blind reconstruction, level 1 (`blind_statements.md`: T1 = Theorem 1, T2 = Theorem 2, T3 = Corollary 3, T4 = Lemma 5): bc-0b08037a… →
  `blind_reconstruction.md`.

## Blind reconstruction, level 1 (bc-0b08037a…, `blind_reconstruction.md`), finished 2026-12-07 17:09 PT — recorded by the coordinator
From `blind_statements.md`, NOTE §§1–5 and paper/gef-deviations only, own proofs. **All four claims VALID, no missing step**:
- T1 VALID in a stronger quantitative form: relative error ≤ C_h |λ|^{1/16} log^{3/2}(e/|λ|) for all r ≥ r_*(h); one level of blocks of side |λ|^{−1/8},
  decoupled by T4; the strips between blocks and the smoothing cost of log|F̂| bounded quadratically in λ and proportionally to area.
- T2 VALID: T1 gives the CLT for bounded t and the Gaussian cgf at speed t² for t → ∞; Chernoff and exponential tilting give both tails. This answers
  Tsirelson's question (P067-Q7).
- T3 VALID: T1 at fixed small λ plus an approximate Gärtner–Ellis argument at speed r²: both limits equal ½.
- T4 VALID even with constant 1/16 instead of 1/4 and without |λ|M ≤ 1/16, ε ≤ ½ (complex Gaussian interpolation).
Status: blind passed; hostile audit (bc-5b3dff41…) running.

