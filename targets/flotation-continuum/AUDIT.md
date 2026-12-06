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
- Agent: fresh subagent, 2026-12-05 22:52 PT. File: `audit_hostile_B.md`.
- Checked: Lemma 2.3 re-derived (constants depend only on the α-interval); contraction ball independent of α and s; Poincaré–Miranda /
  Whyburn crossing argument; convexity; δ = δ(α); classification of affine maps as λU (no normalization needed); r ∈ [2s₁, 5s₁];
  numerics for l = 5 confirm signs and convexity.
- Verdict: **VALID WITH FIXES** — (1) restrict B11's bound on zeros to s > 0; (2) C_∞ is not closed, use its closure. Both fixes are
  unused in any proof; applied in `constructor_B.md` ("Post-audit fixes").
- Note: F-B does not give continuity in s or non-equivalence for each pair of distinct s (that is claim F-A); B23 gives a connected set
  of pairwise non-equivalent bodies after rescaling to mean radius 1.

### Conclusion for F-B
Hostile audit VALID (minor fixes applied) + blind reconstruction VALID ⇒ **verified (passed hostile audit and blind reconstruction)**,
2026-12-06 00:05 PT: the construction yields continuum many pairwise affinely non-equivalent convex non-elliptic planar bodies
homothetic to their convex bodies of flotation.

## Claim F-A (constructor_A.md, route R1, stronger)
Statement: unique, locally Lipschitz α(s); Lipschitz family s ↦ K_s; pairwise affine non-equivalence for distinct s (invariant
N_l(K_s) = s/(1+m_s) strictly increasing).
- Hostile audit: fresh subagent, 2026-12-05 23:25 PT, file `audit_hostile_A.md`. Lemma 4 holds at every α in the window; Lemma 5
  re-derived exactly; Prop. 6(c) supplies the |Δα| factor missing in the paper's p. 107 estimate; μ_l′(α_l) = (cos 2α_l − cos lα_l)/sin α_l < 0;
  α-window fixed before s₀ with uniform constants; homothety with δ = δ(α(s)), ratio cos α(s); Lemma 9 strictness from the Lipschitz
  bound on m_s; paper's lemmas used within their hypotheses. Numerics (l = 5, s ≤ 0.02): E(s,·) strictly decreasing with one zero, N₅
  strictly increasing. Verdict: **VALID WITH FIXES** (F1–F4, all minor and fully specified; applied in constructor_A.md).
- Blind reconstruction (level 1): fresh subagent, 2026-12-05 23:25 PT, file `blind_reconstruction_A.md`. Phase 1 succeeded; it observes that
  the paper's lemmas give only existence of α(s) (Lemma 2.3 bounds the α-variation of the error by ≈ √s|Δα|, swamping the s|Δα|
  transversality signal) and proves an independent new lemma on the variation of the floating body with the cut area δ (first-order term
  in s, error O(s^{3/2})|Δδ|), giving uniqueness of α(s), |α(s)−α(s′)| ≤ C s^{−1/2}|s−s′|, ‖ρ_s−ρ_{s′}‖ ≤ 2|s−s′|, convexity, homothety,
  non-ellipticity and pairwise affine non-equivalence. Phase 2: same overall argument, key lemma proved differently in constructor_A.md
  (Lipschitz fixed points); only cosmetic issues. Verdict: **VALID**.

### Conclusion for F-A
Hostile audit VALID WITH FIXES (F1–F4 applied) + blind reconstruction VALID ⇒ **verified (passed hostile audit and blind
reconstruction)**, 2026-12-06 00:32 PT: for l = 4k+1 ≥ 5 there is s₀ > 0 such that α(s) is unique near α_l for s ∈ (0, s₀], s ↦ K_s is
Lipschitz in the Hausdorff metric, each K_s is a convex non-elliptic body homothetic to its convex body of flotation, and K_s, K_{s′}
are not affinely equivalent for s ≠ s′ — a complete answer to P144-Q2.
