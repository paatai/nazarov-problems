# AUDIT — target chemotaxis-bound (P126-Q2, P126-Q1)

Claims (constructor_A.md): (1) the γ-free bound ||ρ(t)||_∞ ≤ C||ρ_0||_1 (t ≥ 1) of Kiselev–Nazarov–Ryzhik–Yao Remark 6.3 is false:
for γ ≥ 10^8, 1 ≤ T ≤ 10^{−4}γ^{1/2}, some time near T has ||ρ||_∞ ≥ 2.4·10^{−4}γ^{1/2}/T (general data), ≥ 4.4·10^{−3}γ^{1/4}T^{−1/2}
(radial data); (2) a γ-free bound can hold only for t ≳ γ^{1/2}; (3) Q1 radial: τ_C > L²/(100γ) when εM_0L²/γ < 25πe^{2.11γ}.

## Blind reconstruction (level 1)
- Agent: fresh subagent, 2026-12-06 01:46 PT. File: `blind_reconstruction.md`.
- Phase 1: independent proofs — general data 4.5·10^{−4}γ^{1/2}/T at exactly time T; radial 4.9·10^{−3}γ^{1/4}T^{−1/2}; τ_C ≥ L²/(82γ) in an
  explicit regime within Theorem 1.1's hypotheses.
- Phase 2: A's proofs check line by line; A's constants recompute to ≥ 2.647·10^{−4} (claimed 2.4·10^{−4}) and ≥ 4.467·10^{−3} (claimed
  4.4·10^{−3}); A's general-data bound holds at a time just after T (consistent with the claim). Minor issue outside the claims: A's
  Corollary A3 needs t_0 ≥ 1. Verdict: **VALID** (all three claims).

## Hostile audit (+ literature)
- Agent: fresh subagent, 2026-12-06 01:46 PT. File: `audit_hostile.md`.
- (1) **VALID** — the disproof matches the survey exactly (same equation, potential (4.11), dimension 2, L¹→L^∞, universal C, t ≥ 1,
  general data); every step and constant re-derived.
- (2) **VALID WITH FIXES** — Cor A3 needs "t_0 ≥ 1, or γ > (K/2.4·10^{−4})²" (false for t_0 < 1 if K may grow with γ); "γ-free inside
  |x| < r_1" holds only at fixed depth δ (distance δ from the rim), with constant 40δ^{−2} (Prop C).
- (3) **VALID** under Theorem B's hypotheses (upper half of B′ rests on the survey's Theorem 1.1).
- Independent solver matches the constructor's peaks within 0.1% (ring data up to γ = 10^6, point data up to 3·10^4): γ^{1/4} growth for
  radial data, γ^{1/2}× slowly growing factor for point data.
- Novelty: (1), Cor A3 and (3) NEW AS FAR AS WE CAN TELL; Prop C standard.

## Conclusion
Hostile (1) VALID, (2) VALID WITH FIXES, (3) VALID + blind VALID (all) ⇒ **verified (passed hostile audit and blind reconstruction)**,
2026-12-06 03:40 PT: the γ-free L¹→L^∞ bound of KNRY Remark 6.3 is false (lower bounds ≳ γ^{1/2}/T general, ≳ γ^{1/4}T^{−1/2} radial);
γ-free bounds can hold only for t ≳ γ^{1/2} (Cor A3 with the corrected hypothesis); radial Q1 lower bound τ_C ≳ L²/γ in a nonempty regime.
