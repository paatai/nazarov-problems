# AUDIT — target cww-constant (P135-Q1, P135-Q2)

Claims (constructor_A.md): (1) c ≥ 1.286112477243 (computer-assisted, using only the paper's non-computer-assisted results); (2)
c ≤ 1.286114748407, conditional on the paper's computer-assisted identity 𝔹 = 1 − 𝒜^{−1} on [0,1]; (3) W ≤ 𝔹 ≤ W((1−2^{−21})·) on R (gap
≤ 3.72·10^{−7}; upper half conditional as in (2)); (4) 𝔹 is not of the form αΦ+β on any subinterval of (0, √3) (so √3 is sharp);
(5) 𝔹(x) ≤ e^{−x²/2}.

## Hostile audit (+ literature)
- Agent: fresh subagent, 2026-12-06 03:05 PT. File: `audit_hostile.md` (code in /tmp).
- (1) **VALID, NEW** — two independent re-implementations (one with directed rounding) certify the stored values; citation fix: the proof
  also uses §2.2 and the opening of §2.7 (both computer-free).
- (2) **VALID (conditional on 𝔹 = 1 − 𝒜^{−1} on [0,1]), NEW** — own verifier: 0 failures over 240 strips; correctly rejects p = 34 where
  the claim is provably false.
- (3) **VALID** (upper half conditional), NEW. (4) **VALID**, new but elementary. (5) **VALID, NOT NEW** — Chang–Wilson–Wolff (1985),
  Theorem 3.1 (to be credited).
- Context: the identity on [0,1] still depends on one computer-algebra check (the paper's §4.5); a 2026 note proves §§4.3, 4.4, 4.6 by hand.
  No later work computes c or 𝔹. Only wording issues found.

## Blind reconstruction (level 1)
- Agent: fresh subagent, launched 2026-12-06 ~02:55 PT; file `blind_reconstruction.md` (code `blind_code/`). Phase 1 written before
  any target file was opened. Its numbering: (1) = claim (1), (2) = claim (2), (3) = claim (4).
- (1) **VALID** — independent certified lower bound c ≥ 1.286112477438929 (explicit chain of 9 splits + concavity, using only the
  paper's non-computer-assisted facts), 2·10^{−10} stronger than claimed; the constructor's certificate `rf2f.npz` replays.
- (2) **INCONCLUSIVE** — no error found (logic checked, `upper_verify.py` reviewed in full, replay passes: 329,369 boxes, 0 failures), but
  no independent certificate at this sharpness; the blind's own unconditional upper bound is only c ≤ 1.3007107 (not audited, not used).
  Smallest missing piece: an independently implemented dilation check.
- Claim (4) **VALID** — reconstructed independently (same argument), non-computer-assisted.
- Claim (3): lower half W ≤ 𝔹 follows from (1) [verified]; upper half stands or falls with (2). Claim (5) is the credited
  Chang–Wilson–Wolff bound (not claimed as new; hostile VALID).

## Conclusion (2026-12-06 04:13 PT)
- **Verified (passed hostile audit and blind reconstruction):** (1) c ≥ 1.286112477243 (unconditional; uses only computer-free results of
  the paper); (4) 𝔹 is not of the form αΦ+β on any subinterval of (0, √3), so √3 is the least threshold for 𝔹 = cΦ; (3, lower half).
- **Not yet verified:** (2) c ≤ 1.286114748407 (conditional on the paper's computer-assisted identity 𝔹 = 1 − 𝒜^{−1} on [0,1]) and the
  upper half of (3). Level-2 blind reconstruction launched (fresh agent, key lemma statements only, own verifier).
- The certificate `code_A/rf2f.npz` is now tracked in git (it was excluded by the `*.npz` ignore rule), together with all target logs.

## Blind reconstruction of claim (2) (level 2)
- Agent: fresh subagent, launched 2026-12-06 04:17 PT; file `blind_reconstruction_2.md` (own verifier in `blind2_code/`, written from scratch
  from the key-lemma statements only).
- Certified c ≤ 1.2861147484065880… (±4·10⁻²²) ≤ 1.286114748407: U(x) = W((1−2^{−21})x) is a supersolution (252,596 initial boxes pass; a
  small-τ lemma and hand-proved far-region lemmas proved independently). Conditional on P5, like the claim.
- Negative controls: p = 30 fails with D ≤ −5.64·10⁻¹¹ certified at an explicit point; p = 22 fails with D ≤ −1.17·10⁻¹¹ certified, so p = 21 is
  the largest exponent for this W.
- Minor discrepancy (claim unaffected): of the constructor's five p = 22 failures, the one near (y, τ) ≈ (1.0011, 0.001) is NOT genuine — the
  blind certifies D ≥ 0 there; that failure came from the constructor's weaker small-τ test. Do not call all five failures genuine.
- Verdict: **VALID (level 2)**.

## Conclusion (all claims), 2026-12-06 05:37 PT
(1), (2) (conditional on the paper's computer-assisted identity 𝔹 = 1 − 𝒜^{−1} on [0,1]), (3), (4): hostile + blind VALID ⇒ **verified
(passed hostile audit and blind reconstruction)**: 1.286112477243 ≤ c ≤ 1.286114748407 (upper bound conditional), W ≤ 𝔹 ≤ W((1−2^{−21})·),
no αΦ+β piece on (0, √3). (5) is the credited Chang–Wilson–Wolff bound. The exact value of c remains open.

## Dated note, 2026-12-29 09:20 PT
The exact value of c is determined in the literature: L. Eriksson, working paper ARR-2026-2M2WDV9TGY8A4SVH (26 December 2026, unrefereed), Theorem 1: c = 1/(2√(2π)F(1)) = 1.2861124774389389977…, F the limit of an explicit iteration.
Two readers checked the proof (`catalog/recheck/sweep_2026_12_29/check_N033.md`, `catalog/recheck/deep_check_N033_B.md`): no gap. The value lies in the interval of this audit, and the upper bound no longer depends on the identity on [0,1]. N033 is now listed as solved in the literature; N034 stays partial.
