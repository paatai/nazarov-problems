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
- Agent: fresh subagent, 2026-12-05 22:32 PT. File: `audit_hostile_A.md` (scripts in `scratch_audit/`).
- Checked: finiteness of t′, continuity at t′, C¹ regularity of x and Ax, equation at every t, the derivative bound and the global
  Lipschitz bound for all pairs (including far-apart pairs and t ≥ t′), constants, Kirszbraun–Valentine, G(0)=0, properties of A.
  Numerics: g matches finite differences to ~1e-21 over 60 epochs; largest observed Lipschitz ratio ≈ 1.58k vs proved bound 3k.
- Verdict: **VALID** (Props N, V, H and Lemma S also check out). Non-substantive issues: (1) theorem numbering of the source paper
  (main theorem is Theorem 1.3, remark is Remark 1.2); (2) the finite-dimensional side remark in §5.1 of constructor_A.md only covers
  injective A; (3) the "paper's remark" on finite dimensions credited in NOTE §6 is not in the source TeX (it is the cataloguer's remark).

## Conclusion
Both the hostile audit and the blind reconstruction rate Theorem B1 VALID. Status: **verified (passed hostile audit and blind
reconstruction)**, 2026-12-05 23:20 PT.


---

# Further claims of constructor_B.md (alternative constructions and positive results)
Claims: (C1) counterexample with A = multiplication by s on L²(0,1) (and variants: compact diagonal A, indefinite kinetic A = ξ₁/⟨ξ⟩);
(C2) A ≤ 0 ⇒ backward uniqueness for small-Lipschitz G; (C3) A ≥ 0 and G linear (small norm) or a C² gradient map ⇒ backward uniqueness.

## Blind reconstruction (level 1)
- Agent: fresh subagent, 2026-12-05 23:57 PT. File: `blind_reconstruction_B.md`.
- (C1) VALID: same counterexample built independently (bump moving toward s = 0 in log s + Lipschitz extension); constructor's identity,
  constants and endpoint case checked; numerically worst Lipschitz ratio ≈ 0.13γ.
- (C2) VALID: same energy argument; Lip(G) < 1 suffices.
- (C3-linear) VALID: constructor's proof assumes A injective (not in the claim); the reconstructor's proof needs neither injectivity nor
  A ≥ 0 — norm < 1 suffices for any bounded self-adjoint A.
- (C3-gradient) VALID: constructor's proof assumes A injective and C¹ solutions (only obtained for C^∞ G); the reconstructor's version
  drops both (NZ's H¹ smoothing holds for any small-Lipschitz G; C² G suffices).
- Note: the constructor's proofs of (C3) are correct but narrower than the stated claim.

## Hostile audit
- Pending (`audit_hostile_B.md`).
