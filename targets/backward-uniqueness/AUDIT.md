# AUDIT — target backward-uniqueness (claim B1)

Claim audited: Theorem B1 of `constructor_A.md` (version of 2026-12-05 22:14 PT): for every γ>0, ε>0 there are H = ℓ², A = diag(q^n)
(q = 1 − γ₀/8, γ₀ = min(γ,1)), a Lipschitz G: H → H with G(0)=0, Lip(G) ≤ (3/8)γ₀, and a weak solution x of (Ax)' = −x + G(x) with
sup‖x‖ ≤ ε, x ≢ 0 on (0,t′), x = 0 on [t′,∞), t′ = (16π²/γ₀²)(1 − γ₀/16). Hence backward uniqueness of small L^∞ solutions fails for
Lipschitz G with small Lipschitz constant (answers Nazarov–Zumbrun 2022, §5, P134-Q3, negatively).

## Blind reconstruction (level 1: hypotheses + claimed conclusion only)
- Agent: fresh subagent, 2026-12-05 22:32 PT. File: `blind_reconstruction.md`.
- Phase 1 (independent): SUCCEEDED — own construction A = diag(q^j), q = 1 − γ/4, slow rotation e_j → e_{j+1} with natural radial decay,
  extinction at t′ = 24π/γ², global Lipschitz constant ≤ 0.429γ via a derivative bound and near-radiality, Kirszbraun–Valentine extension.
- Phase 2 (comparison): every step of constructor_A.md re-derived; same mechanism (log-radius parametrization); forcing formulas coincide.
- Verdict: **VALID** (for Theorem B1; the extra Props N, V, H were only spot-checked and are not covered).

## Hostile audit
- Pending (`audit_hostile_A.md`).
