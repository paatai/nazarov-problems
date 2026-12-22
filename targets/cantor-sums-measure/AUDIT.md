# AUDIT — cantor-sums-measure (P058-Q3 / N190, Lebesgue measure of C_a + λC_b)

Curated by Paata Ivanisvili.

## Claims under audit (constructor A, finished 2026-12-09 13:53 PT; `constructor_A.md`, 275 lines)
The test pair (1/4, 1/3) NOT certified. [proved, computer-assisted, exact rationals]: Lemma 2.1 (recurrent-family criterion; cell form (V)); Theorem 3.1
(a = 1413/5000, b = 751/2000: (a,b) in the mysterious region, non-resonant, C_a + ρC_b contains certified intervals for every ρ ∈ [3/4, 3/2], e.g.
C_a + C_b ⊇ [0.01, 1.98997]); Corollary 3.2 (interior for every λ ≠ 0); the neighbour (283/1000, 3/8); Theorem 3.3 (an explicit box of half-width 10⁻⁷);
§5 structural facts (upper semicontinuity of λ ↦ Leb, invariances, dense G_δ). Novelty claimed: explicit instances new, KNOWN in kind (all certified
pairs lie within 5·10⁻⁴ of Pourbarat's resonant stable-intersection pair (γ^(−40), γ^(−31)), γ = 1.0321; every pair farther away collapsed).
[numerical]: part (b) — exact coincidences 3^m/4^n cut the measure ≈ 15% once, no decay.

## Hostile audit A (bc-70a02acf…, `audit_hostile_A.md`), finished 2026-12-09 14:23 PT — recorded by the coordinator
No fatal or major mathematical error. VALID: Lemma 2.1, (V), Theorem 3.1, Corollary 3.2, the (283/1000, 3/8) certificate, Theorem 3.3; all certificates
reproduce exactly and pass the auditor's independent exact checker. VALID WITH FIXES: §5 (density needs non-resonance), §8, the verifier code — the most
serious finding: neither verifier rejects the forbidden move (0,0) (a false certificate was accepted by `verify_cert.py`); the shipped certificates do not
use that move, so the theorems stand; add the assertions given in the audit. Theorem 3.3 holds at every point of the box; three sentences overstate their
evidence. **Novelty: new only as explicit instances; the phenomenon (sums with intervals near Pourbarat's stable-intersection pair, hence an open set of
non-resonant pairs in the mysterious region) is KNOWN from Pourbarat 2015. Not a partial answer to question (a).**

## Blind reconstruction A (bc-e4d8129b…, `blind_reconstruction_A.md`), finished 2026-12-09 14:24 PT — recorded by the coordinator
R1 proved (exact cell form and a parameter-box form); R2 proved — own exact checker: 2000 cells, 1,209,834 child images, 0 failures; R3 proved (non-resonance
not needed at the stated length; with it any interval works; the stored ratio-2 interval suffices since b/a ≤ 2); R4 proved except "P open" (equivalent to
P = (0, ∞), open); R5 argument valid — the margin-10⁻⁶ family passes the box check with 0 failures (the main family fails it). Discrepancies: the endpoint 0.01
needs the decimal reading of the JSON; the box contains resonant pairs.

## Coordinator's verdict (2026-12-09 14:25 PT)
**Mathematics VERIFIED (hostile audit + blind reconstruction):** the explicit certified pairs (1413/5000, 751/2000), (283/1000, 3/8) and the 10⁻⁷-box around
the first have sums C_a + λC_b with non-empty interior for every λ ≠ 0 (at non-resonant pairs), with exact-rational certificates. **Novelty insufficient for a
progress claim:** the phenomenon is known in kind from Pourbarat (stable intersections of middle-α Cantor sets, 2015); these are explicit instances of it, not
a partial answer to question (a) (positive measure for every non-resonant pair in the mysterious region) or to (b). **N190 status unchanged: STILL OPEN, no
progress claimed;** no paper. Recorded for the record: the verifier must reject the move (0,0) (hostile's assertions); the smallest missing step for the
test pair is a recurrent family for (1/4, 1/3).

**Addition, 22 December 2026, 00:40 PT.** The theorem on the pair (1413/5000, 751/2000) was proved again in `targets/cantor-sums-2` (both checks positive) and is now on the sheet N190 as an explicit example for part (a), with the credit to Pourbarat. The verdict above (known in kind; no progress on (a)) is unchanged. See `targets/cantor-sums-2/AUDIT.md`.
