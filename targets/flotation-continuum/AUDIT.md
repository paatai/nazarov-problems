# AUDIT — target flotation-continuum (P144-Q2)

## Claim F-B (constructor_B.md, route R2)
Statement: for l = 4k+1 ≥ 5, the construction of §4 of Alfonseca–Nazarov–Ryabogin–Stancu–Yaskin (2026) yields continuum many pairwise
affinely non-equivalent convex non-elliptic planar bodies homothetic to their convex bodies of flotation: the solution set contains a
connected set (spanning s ∈ [s₁, s₂]) along which the similarity-invariant ratio r = (l-th Fourier amplitude)/(mean) of the radial
function fills an interval; affine maps between such bodies are similarities (possibly with reflection).

### Blind reconstruction (level 1)
- Agent: fresh subagent, 2026-12-05 22:52 PT. File: `blind_reconstruction.md`.
- Phase 1: SUCCEEDED from the paper alone (independent re-derivation of the sup-norm form of the paper's Lemma 2.3; Claims 4.1–4.2
  re-checked; one contraction ball for all (s, α) ⇒ joint continuity; Whyburn separation + Poincaré–Miranda ⇒ connected zero set
  spanning s ∈ [s₀/2, s₀]; r = s/(1 + mean φ) continuous, fills an interval, affine-invariant).
- Phase 2: every load-bearing step of constructor_B.md matches; no error. Verdict: **VALID** (constructor_A.md not rated).

### Hostile audit
- Pending (`audit_hostile_B.md`).

## Claim F-A (constructor_A.md, route R1, stronger)
Statement: unique, locally Lipschitz α(s); Lipschitz family s ↦ K_s; pairwise affine non-equivalence for distinct s (invariant
N_l(K_s) = s/(1+m_s) strictly increasing).
- Hostile audit: pending (`audit_hostile_A.md`). Blind reconstruction (level 1): pending (`blind_reconstruction_A.md`).
