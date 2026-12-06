# AUDIT — target nry-constant (P139-Q2)

Claims: (K1) an explicit admissible hexagon has c_p − c_a > 1/12; (K2) the best constant in inequality (**) of Nazarov–Ryabogin–Yaskin is
κ = 0.09028658295807028…, the unique positive root of 360k⁶+1992k⁵+3876k⁴−1890k³+129k²+34k−3; it is not attained.

## Blind reconstruction (level 1)
- Agent: fresh subagent, 2026-12-05 23:31 PT. File: `blind_reconstruction.md` (code in `blind_code/`).
- Phase 1: independently proved κ is the best constant and is not attained (very tall pentagons — hexagons in the paper's class —
  approach it); certified explicit example with 0.0888776 > 1/12. Method: averaging over vertical shears to reduce to the infinitely tall
  limit, then a one-variable polynomial inequality certified with exact algebra and ball arithmetic.
- Phase 2: constructor A reaches the same theorem by a different route; A's analytic steps check by hand; A's numbers reproduce; the
  blind certificate implies A's computer-assisted Lemma F inequality; A's certificates pass on rerun.
- Verdict: **VALID**.

## Hostile audit
- Agent: fresh subagent, 2026-12-05 23:31 PT. File: `audit_hostile.md` (code in `audit_code/`).
- K1: **VALID** (own exact rational code: the hexagon is the left part of an admissible heptagon with no vertical sides, E₀ a longest chord,
  support slope exactly 100; value 0.0887471484490… certified > 1/12 + 0.0054).
- K2: **VALID** (upper bound proved on a class larger than the paper's; near-extremal hexagons in the paper's class approach κ with gap
  ≈ 0.144/ℓ; lifting and moment reduction correct for every ℓ and strip slope; constructor's certificates rerun identically; independent
  exact-rational certificate by a different method confirms J ≤ κ with bound exactly κ; root, minimal polynomial and Galois group S₆
  check out). Remarks on wording only.

## Conclusion
Hostile audit VALID + blind reconstruction VALID ⇒ **verified (passed hostile audit and blind reconstruction)**, 2026-12-06 01:00 PT:
the best constant in (**) is κ = 0.0902865829580702…, the unique positive root of 360k⁶+1992k⁵+3876k⁴−1890k³+129k²+34k−3; it is not
attained; the authors' suspected value 1/12 is false (explicit certified hexagon with 0.08874… > 1/12).
