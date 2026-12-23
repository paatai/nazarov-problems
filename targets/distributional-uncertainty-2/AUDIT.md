Curated by Paata Ivanisvili

# AUDIT — target `distributional-uncertainty-2` (N130; 22 December 2026, PT)

Earlier target on the same problem: `targets/one-sided-distribution-uncertainty/AUDIT.md` (a sharp one-sided Morgan theorem with one condition in distribution).

One-sided uncertainty principle in terms of distribution functions: the sharp rate in question (a) of the sheet N130 when one of the two conditions is a tail condition.

## Files
| File | md5 |
|---|---|
| `constructor_A.md`, audited version (04:02 PT) | 57c9ec19964a23bd9e5b9e41e5353d20 |
| `constructor_A.md`, second version (04:10 PT; proofs and claims unchanged) | a880d71f921c2f89fa46576bc127d8fe |
| `constructor_A.md`, with `Errata after the audit` (04:20 PT) | c81308be20631bb5d9bf5650b43e5a10 |
| `blind_statements_A.md` | 7d7ff0116990907ebdd95c32e608fcf7 |
| `audit_hostile_A.md` | 3b2671cf16ba7ed946d5246efdc9b310 |
| `blind_reconstruction_A.md` | 005260eec1d61c280cb44bf6cc033940 |

## Verdict (22 December 2026, 04:22 PT): VERIFIED
- **Hostile audit A** (verdicts saved at 04:15 PT, before the blind reconstruction was opened): Theorem 1 (limsup ≤ 4π² for every f ≠ 0), Theorem 2 (equality for generic f), Corollary 3 (threshold 4π² with one tail condition; every admissible constant of question (a) is at least 4π²) and Corollary 4 (localized exceptional sets, constant 4π²K): all VALID. No required fix; small corrections of notation and two superfluous hypotheses.
- **Blind reconstruction A** (level 1: from the statements only; final 04:20 PT): S1–S4 VALID with complete proofs. The sharpness is proved in a different way (Mellin transform). It gives one statement more: equality along prescribed sequences a_k, b_k → ∞ for generic f; the auditor checked this proof line by line.
- Fixes: applied in the section `Errata after the audit` of `constructor_A.md` (E1–E6).

## Known and new
New as far as we can tell; short, by classical means (Jensen's inequality in a half-plane, outer functions or the Mellin transform, Baire category). Before, the sheet had only that every admissible constant in (a) exceeds 2π (Gaussian).

## What stays open
Question (a) with both conditions in distribution (is any C admissible, and is 4π² the threshold?); questions (b) and (c) with both conditions in distribution; the value C = 4π² with one tail condition. N130 stays partial. N131 is not concerned; Section 9 of `constructor_A.md` contains only heuristic remarks on it.

## Recorded
Sheet N130 (new item (i); the older items are now (ii)–(iv)), openness file, index entry: 22 December 2026, 04:22 PT.

## Waiting for a second check
Section 6 of `audit_hostile_A.md`: the same argument for the semi-one-sided problem N134. If the exceptional sets for f lie anywhere on ℝ and the condition on f̂ is a tail condition on (−∞,−b), the sharp constant is π². This would settle the question on the best constant in Theorem A of `paper/semi-one-sided` (open there, "between π and 32") and raise the lower bound for the constants of N134 from π to π². Not on the sheet N134.

*Remark of 22 December 2026, 21:30 PT: this is done.* The second check is `paper/distributional-uncertainty-tail` (final, two paper audits): for exceptional sets on the whole line the constant is π² (Theorem 1, (1.4), and Corollary 4(ii), (iii)), and every constant that is admissible in N134 is at least π² (Corollary 4(iv)). The paper also settles the value C = 4π² with one tail condition, called open above: it is admissible (Theorem 1, (1.3), and Corollary 4(i)). The sheets N130 and N134 have these results. Question (a) with both conditions in distribution stays open.
