Curated by Paata Ivanisvili

# AUDIT — target `cube-poincare-even-exponents` (N205 and N207; sixteenth pass; 21 December 2026, PT)

## Constructor A
`constructor_A.md` (md5 24eec969e5d74282b94c948dc6629f87 at 15:55 PT); `code_A/` (evidence, unless the report says otherwise).

The L^p Poincaré inequality with constant 1 in Gauss space for 8/7 ≤ p ≤ 2; a lower bound for the constants on the cube for 1 < p < 4/3, given the quartic inequality of `targets/cube-poincare-duality/`.

**Launched 15:20–15:30 PT:** hostile audit A (bc-709c48d8) and blind reconstruction A at level 1 (bc-3e6d10f1; claims in `blind_statements_A.md`). Nothing is recorded before both have passed.

## Blind reconstruction A, level 1 (bc-3e6d10f1; 15:52 PT; `blind_reconstruction_A.md`, md5 f7753fe4293063b2ba37c7f84b6b1d4d)
**P1 (Gauss space, constant 1 for 8/7 ≤ p ≤ 2, every dimension) VALID, with an own complete proof** (an own certificate at the exponent 8, exact arithmetic). **P2 (cube, given (Q)) VALID.** It also proves, without (Q), c_p, T_p ≥ (2/π)^{2−p} for 1 < p ≤ 2.

## Hostile audit A (bc-709c48d8; 15:58 PT; `audit_hostile_A.md`, md5 cd29b63b43b000a0f57b6e4598d98475)
**No error in either theorem.** Theorem 1 does not use (Q); Theorem 2 is a correct implication from (Q). Fixes F1–F6: the exact form of Ehrhard's theorem and "real-valued" in Theorem 1; where (Q) is used; heading and title of §7; four citations; sheet texts. The auditor proves the same unconditional bound (2/π)^{2−p} on the cube, and that in Gauss space the
admissible exponents form an interval [p_G, 2] with 1.115 < p_G < 8/7 (this last statement has only one check and is not used).

## Constructor's final version (15:58 PT; `constructor_A.md`, md5 4be809d8b6275c799ad14c398c5be731)
Only the header, one ledger line, §7 and one phrase of §10 changed after the audited version; no theorem or proof changed.

## Coordinator's verdict (15:59 PT)
**Theorem 1 VERIFIED** (N205). **The unconditional bound (2/π)^{2−p} on the cube VERIFIED** (proved independently by the auditor and by the reconstructor). **Theorem 2 VERIFIED as an implication**; the bound (2/π)^{4−3p} is recorded only together with (Q), whose second blind round is running (`targets/cube-poincare-duality`, due 17:00 PT).

## Coordinator's note (16:20 PT)
The inequality (Q), on which the cube part of this target rests, is now verified in `cube-poincare-duality` (level 2). The lower bound c_p, T_p ≥ (2/π)^(4−3p) for 1 < p ≤ 4/3 is recorded on N207 and N205, the Gauss-space theorem for 8/7 ≤ p ≤ 2 on N205 (item (viii)).
