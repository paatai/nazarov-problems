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
