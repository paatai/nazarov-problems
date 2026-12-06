# AUDIT — target nonsmooth-decay (P134-Q1)

Claims (constructor_A.md; Lipschitz version, any γ > 0): Thm 1 (A = diag(2^{−n}): bounded exponentially decaying solution not differentiable /
not Lipschitz / not C¹ at t = 1, via forcing bumps on dyadic intervals and Kirszbraun); Thm 2 (every A with non-closed range and some positive
spectrum); Thm 3 (non-differentiable on a dense set); Prop 5 / Cor 6 (closed range ⇒ Lipschitz solutions; A ≤ 0 ⇒ x = 0; characterisation);
Thm 7 (x′ ∈ L^p_loc for γ ≤ γ_p ~ 1/p, via Benedek–Calderón–Panzone); Thm 9 (blow-up |t−1|^{−cγ²}; c/p ≤ γ_p^opt ≤ C/√p). Open: C¹ 𝒢 with small
derivative (missing dimension-free C¹ Kirszbraun–Whitney extension).

## Hostile audit (+ literature)
- Launched 2026-12-06 09:45 PT (`audit_hostile.md`). Pending.

## Blind reconstruction (level 1)
- Agent: fresh subagent; file `blind_reconstruction.md` (Phase 1 before opening target files).
- (N1) **VALID** (same mechanism as constructor A; no errors).
- (N2) **VALID, stated precisely**: non-closed range plus some positive spectrum gives counterexamples for every γ > 0, decaying like Ce^{−ct}
  (not literally e^{−t} for every A); closed range with γ < 1: bounded solutions are Lipschitz (false at γ = 1); A ≤ 0 with γ < 1: every bounded
  solution is 0 (no decay assumption needed).
- (N3) **VALID**; by Baire the singular set is a dense G_δ, hence uncountable (settles constructor A's open item O3).
- Cosmetic slip in constructor A's Theorem 3: a dropped factor 1/√3.
