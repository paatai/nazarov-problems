# AUDIT — target mps-inequality (P007-Q1)

Claims (constructor_A.md; question still open): (P1) C_N(1) > 0, C(Δ) non-decreasing, C(1) = lim_{Δ↓1} C(Δ); (P2) C(Δ) ≤ 2/π² on [1,2) and
L_N(Δ) ≤ (2/π²) log N + O(log log N); (P3) Nazarov's diagonal-dominance step cannot work at Δ = 1; (P4) the inequality for lattices,
(1+η)-separated sets and small perturbations.

## Hostile audit (+ literature)
- Agent: fresh subagent; file `audit_hostile.md`.
- (P1) **VALID**; (a) KNOWN in a stronger form (Ingham 1950, L¹ inequality at critical length: C_N(1) ≥ 1/(2H_N)); (b), (c) elementary/folklore.
- (P2) **VALID WITH FIXES**: all bounds check numerically for N = 8 … 2²⁰; calling 2/π² 'half of 4/π²' is misleading (4/π² is only the Dirichlet
  kernel's ratio; Hardy's inequality gives C_Z ≤ 1/π). NEW AS FAR AS WE CAN TELL (elementary). Auditor's improvement (not yet verified): the same
  dilation lemma applied to Hardy's extremal functions gives C(Δ) ≤ 1/(2π) on [1,2).
- (P3) **VALID** for the absolute-value condition with bounded windows. NEW AS FAR AS WE CAN TELL.
- (P4) **VALID**; KNOWN/folklore.
- NOTE.md wrongly calls uniform minimality open: Ingham (1950) proves ∫_I|f| ≥ ½ max_j|a_j|.

## Blind reconstruction (level 1)
- Agent: fresh subagent; file `blind_reconstruction.md` (Phase 1 before reading the target files).
- (P1) **VALID** (explicit C_N(1) ≥ 2/(πN H_N) instead of compactness; monotonicity by inclusion; C(1) = lim_{Δ↓1} C(Δ) by dilation).
- (P2) **VALID** (same construction: an arithmetic progression with step 2 − 2/log N gives (2/π²) log N + O(log log N); numerics to N = 10⁶).
- (P3) **VALID** once made precise: at Δ = 1 Nazarov's diagonal-dominance lemma fails on two long integer blocks with a non-integer relative
  shift, for every fixed window and every window family with bounded sup-norm (the blind's proof of the endpoint lemma differs and also covers
  measures and unbounded windows; constructor A's fixed-window two-block statement needs bounded windows).
- (P4) not assessed.

## Conclusion, 2026-12-06 06:32 PT
(P1) (credit Ingham for the stronger form of (a)), (P2) (with the wording fix), (P3) (bounded windows): hostile + blind VALID ⇒ **verified (passed
hostile audit and blind reconstruction)**. (P4) hostile VALID, folklore (not claimed). The improvement C(Δ) ≤ 1/(2π) on [1,2) awaits its own
checks. Nazarov's question (C(1) > 0?) remains open.
