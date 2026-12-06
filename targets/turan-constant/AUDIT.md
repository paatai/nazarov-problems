# AUDIT — target turan-constant (P004-Q5)

Claims (constructor_A.md; question open in general, 4 ≤ A_∞ ≤ 2e): A_2 = 2; Theorem A (sharp constant 4 when Λ|I| = o(n), with explicit
error factor, uniform in r; sharp growth rate 2r − 1 + 2√(r² − r) for fixed r); Theorem B (exact conjecture M_n(r) = T_{n−1}(2r−1) near the
polynomial limit, with second-order deficit); a single far frequency costs nothing extra.

## Hostile audit (+ literature)
- Launched 2026-12-06 09:44 PT (`audit_hostile.md`). Pending.

## Blind reconstruction (level 1)
- Launched 2026-12-06 09:44 PT (`blind_reconstruction.md`). Pending.

## Hostile audit (+ literature) — finished 2026-12-06 10:33 PT (`audit_hostile.md`)
- VALID: TC1 (M_2(r) = 2r − 1, A_2 = 2), Theorem A and Corollary A1 (lim_{κ→0} A_∞(κ) = 4), Theorem A′ (sharp growth rate ρ(r)), Proposition 6.1.
  VALID WITH FIXES (minor): Theorem B (F1 lower-bound argument or [numerical] tag; F2 explicit). All NEW AS FAR AS WE CAN TELL.
- **INVALID: the exact conjecture S3 (EC), M_n(r) = T_{n−1}(2r − 1), is false for every n ≥ 3** (certified counterexample n = 3, r = 1.025;
  n = 4, 5; analytic Proposition H for 1 < r < 1 + 0.08(n − 1)^{-6}). S3 was only conjectural ("open, supported") in the ledger, so no claimed
  result is affected; Proposition H is the auditor's own claim and needs an independent check before it is claimed.
- Blind reconstruction: running.
