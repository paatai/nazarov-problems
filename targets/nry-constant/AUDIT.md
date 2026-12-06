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
- Pending (`audit_hostile.md`).
