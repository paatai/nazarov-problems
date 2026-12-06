# AUDIT — target small-order-argument (P031-Q1, problem N061)

Claims (constructor_A.md, all [proved — audit pending]):
- Theorem A: for f of order ρ < 1 and ε > 0, arbitrarily large r with Area{z ∈ rD : arg f ∈ Ω} ≥ (1 − C_Aρ − ε)|Ω| r²/2 for every measurable
  Ω (C_A ≈ 85.2). Corollary 5.1: κ*(ρ) ≥ 1 − 86ρ, so κ*(ρ) → 1 as ρ → 0 (the NS04 conjecture). Corollary 5.2: multiplicative form for order 0.
  Tools: Lemma 3.1 (counting with bounded variation of 1/F′), Lemma 3.2 (per-circle lemma, linear in M/N′), averaging over log r.
- Theorem B: for every ρ ∈ (0,1), κ*(ρ) < 1 (Fryntov-type f = 1 + ∏(1 − z/T^k)^{⌊T^{kρ}⌋} tested on the complementary sector);
  1 − κ*(ρ) ≥ exp(−3.85/ρ − 3.5) for ρ ≤ 1/2.
- Open: the true rate of 1 − κ*(ρ) (between e^{−C/ρ} and 86ρ; heuristic ρ²).

## Hostile audit (+ literature)
- Launched 2026-12-06 11:50 PT; finished 12:18 PT (`audit_hostile.md`). No fatal error.
- Theorem A (κ*(ρ) ≥ 1 − 86ρ): VALID WITH FIXES; Lemma 3.2: VALID WITH FIXES; Lemma 3.1, Corollaries 5.1–5.3, §6, Lemma 7.1, Theorem B: VALID.
  C_A recomputed: 85.19. Own numerics: no violations.
- Novelty: Theorem A and Corollaries 5.1–5.2 NEW AS FAR AS WE CAN TELL (NS04 has no citing works in OpenAlex or zbMATH). Theorem B's κ* < 1 is
  implicit in NS04; only the explicit bound exp(−3.85/ρ − 3.5) is new (elementary).
- Required fixes (minor): correct Lemma 3.2's full-circle remark; prove measurability of s ↦ X(s); state C_A ≈ 85.19; apply Jensen to n − m;
  cite Pólya peaks.

## Blind reconstruction (level 2)
- Launched 2026-12-06 11:50 PT; finished 12:42 PT (`blind_reconstruction.md`).
- (A) Theorem A: **VALID** — independent proof with C = 43 (≈ 33 with an asymmetric zero split; the reconstructor's own constants, not
  independently checked); the claimed 85.2 is plausible (cruder bookkeeping gives 78–100) — the hostile audit recomputed 85.19.
- (B) Theorem B: **VALID** for every ρ < 1 (the bound exp(−3.85/ρ − 3.5) holds with a factor ≥ e^{1.93} to spare). (C) order-zero corollary: **VALID**.
- Notes on the lemma chain as summarised in the coordinator's prompt (the per-circle near/far terms must be O(1/(KN′)) with far zeros controlled
  separately; the averaging must use a truncated ratio) — constructor_A's actual Lemma 3.2 and Theorem A proof have these forms (hostile audit).
## Verdict (2026-12-06 12:43 PT)
- **VERIFIED (hostile + blind): Theorem A — κ*(ρ) ≥ 1 − 86ρ, hence κ*(ρ) → 1 as ρ → 0 (the NS04 conjecture is true); Theorem B (κ*(ρ) < 1 for
  every ρ ∈ (0,1), explicit bound); the multiplicative order-zero corollary.** Fixes from the hostile audit to be applied in the paper.
## Proposition 3.4 of the paper (one-circle sharpness) — blind check (level 1), finished 2026-12-06 14:54 PT (`blind_reconstruction_2.md`)
- liminf_{d→0}(1 − X_d(1)) ≥ μ/(2+μ) for the family f_d: **VALID** (in fact X_d(1) → 2/(2+μ) from above, X_d(1) = 2/(2+μ) + κd + …, so the liminf
  wording is essential; numerics agree to ~10⁻⁴). The reconstructor's weaker hypothesis (L−1)(M−1) ≤ m is its own claim, not used.
