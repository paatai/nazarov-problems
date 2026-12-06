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
- Launched 2026-12-06 11:50 PT (bc-b207f3c0…, `blind_reconstruction.md`). Pending.
