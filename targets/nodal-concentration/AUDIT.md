# AUDIT — target nodal-concentration (P040-Q1 / P067-Q15)

Claims (constructor_A.md): Theorem C — c(ε) = c_γ ε^{3+γ} for every γ > 0 in Nazarov–Sodin's exponential concentration of the number of nodal
components of Gaussian spherical harmonics (improving ε^{15}); Theorem A (power 9) as an intermediate step; Corollary — Var N ≤ C_γ n^{10/3+γ}
(improving the project's n^{7/2}). Exponent 3 is the limit of this one-sided route [heuristic].

## Hostile audit (+ literature)
- Launched 2026-12-06 10:27 PT (`audit_hostile.md`). Pending.

## Blind reconstruction (level 1)
- Launched 2026-12-06 10:27 PT (`blind_reconstruction.md`). Pending.

## Hostile audit (+ literature) — finished 2026-12-06 10:46 PT (`audit_hostile.md`)
- No fatal error. Theorem A (power 9): VALID WITH FIXES (one perturbation radius halved; constants only). Theorem C (power 3+γ): VALID WITH FIXES
  (same fix, plus one missing geometric line in Lemma 7; c_γ shrinks super-exponentially as γ → 0, so not 'ε^{3+o(1)}'). Corollary 13
  (Var N ≤ n^{10/3+γ}): VALID WITH FIXES (one line for ε ≥ 1). Lemmas 2–4, 7–10, Proposition 11 hold. Novelty: NEW AS FAR AS WE CAN TELL.
## Blind reconstruction
- First attempt (bc-1d7ce5cf…) timed out at 13:27 PT without saving a report. Relaunched at 13:28 PT as level 2 with key lemma statements and
  incremental saving (bc-5ee88d1d…).
- Relaunched blind (level 2) finished 13:45 PT (`blind_reconstruction.md`): (A) Theorem A (c(ε) ≳ ε⁹/log²(e/ε)) **VALID** (from Lemmas 2–3 alone);
  (C) Theorem C (exponent 3 + 6/m) **VALID WITH FIXES**, (V) Corollary 13 **VALID given (C)** — but the reconstructor took Lemma 7 (local Bezout
  bound) on trust (proof sketch only), so (C), (V) rest on Lemma 7, which so far only the hostile audit checked. Discrepancies: Lemma 8 needs
  n ≥ n_0(m) (as stated in constructor_A); the radius 36 in Lemma 7 unchecked; log powers not sharp.
## Verdict (2026-12-06 13:46 PT)
- **VERIFIED (hostile + blind): Theorem A — NS Theorem 1.1 holds with c(ε) ≳ ε⁹/log²(e/ε) (the power 15 reduced to 9 + o(1)).**
- Theorem C (ε^{3+γ}) and Corollary 13 (Var N ≤ n^{10/3+γ}): pending an independent blind check of Lemma 7 (launched 13:46 PT, bc-56ec2297…).
- Lemma 7 blind check (level 1), finished 14:06 PT (`blind_reconstruction_L7.md`): **VALID** (independent proof; the radius 36/n is far more than
  needed — any radius > 3/n works, e.g. 4.003/n with s = 1/100 or 19.07/n with 16/n balls; at most 20 components inside D(z,r); constants:
  C_11 ≈ e^{497} with s = 1/100, or C_11 ≈ 1.05·10⁴ with strip half-width 1.5 and n_0 = 100; 'crosses' should read 'meets').
## Verdict update (2026-12-06 14:08 PT)
- **VERIFIED (hostile + blind): Theorem C — c(ε) = c_γ ε^{3+γ} for every γ > 0 (power 15 → 3 + γ) — and Corollary 13: Var N(f_n) ≤ C_γ n^{10/3+γ}.**
  (The constants c_γ shrink super-exponentially as γ → 0, so not 'ε^{3+o(1)}'.)
