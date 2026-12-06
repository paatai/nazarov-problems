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
- Pending (`audit_hostile.md`).
