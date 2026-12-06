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
- Pending (`blind_reconstruction.md`).
