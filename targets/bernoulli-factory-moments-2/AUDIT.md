Curated by Paata Ivanisvili

# AUDIT — target `bernoulli-factory-moments-2` (N186; 22 December 2026, PT)

**State at 07:42 PT: NOT VERIFIED YET.** The hostile audit is positive. The blind reconstruction is positive for the necessity, the equivalences and Theorem 2, but it did not reconstruct the sufficiency (2 ⇒ 1 in Theorem 1). Nothing has been recorded: sheet N186, index and openness file are unchanged.

**Subject.** Which f:[0,1]→(0,1) have a Bernoulli factory with sup_p E_pN^α < ∞ (property (U)), or with E_pN^α < ∞ for every p (property (P))? Source: Holtz–Nazarov–Peres, *New coins from old, smoothly*, Section 7, last paragraph.

## Files

| File | md5 |
|---|---|
| `constructor_A.md` | 9119fd8d710ef3ae6e020f95f2bda513 |
| `blind_statements_A.md`, `blind_hints_A.md` | 67b6acae508250371b07793505cf94e4, 9f416fb09e7b8242a067a3284ceb71fb |
| `audit_hostile_A.md`, `code_audit_A/` | 407c4159fcaf6c77ec71761f687bd0ff |
| `blind_reconstruction_A.md`, `code_blind_A/` (final 07:17 PT) | 18821d304200eee9ea77fb4bd89cf03b |

## The two checks, claim by claim

| Claim | Hostile audit A | Blind reconstruction A |
|---|---|---|
| (∂) is necessary | VALID | VALID (level 1) |
| Theorem 1, necessity 1 ⇒ 2, 3, 4 | VALID | VALID (level 2) |
| Theorem 1, 2 ⇔ 3 ⇔ 4 for every c > 0 | VALID | VALID (level 2; proves 3 ⇒ 2 directly, without the end points) |
| **Theorem 1, sufficiency 2 ⇒ 1** (`constructor_A.md`, Theorem 6.1 and Section 7) | VALID | **NOT RECONSTRUCTED.** Missing: hint H6 (the bounded unbiased estimator), then H7 (end points). No objection was raised |
| Theorem 2 | VALID | VALID (level 2) |
| Corollary C; D, first two statements; F, bullet 1 (second half), bullets 2 and 3 | VALID | VALID (level 2) |
| Corollaries A, B, E; D, last statement; F, bullet 1 (first half) | VALID | VALID, given 2 ⇒ 1 (F: sketch) |

- Hostile audit A: verdicts saved at 04:52 PT, before any blind file was opened. Fixes: credits and wording, one example for integers α.
- Blind reconstruction A: level 1 gave only the first line of the table in 2½ hours; the hints file was opened at 06:44 PT. It uses the statements H1–H5 and H8–H12 with its own proofs.

*Who has read the sufficiency proof:* the author of `catalog/recheck/deep_check_N186_B.md`, Section 5 (where the construction comes from), constructor A (checked and rewritten), auditor A. These are three line-by-line readings. They do not replace an independent reconstruction.

## What is missing

A second blind reconstruction, of the implication 2 ⇒ 1, and of the first half of bullet 1 in Corollary F, for which reconstruction A has only a sketch. If it is positive, Theorem 1 and all corollaries have passed both checks, and N186 can be recorded as solved (reasons: `audit_hostile_A.md`, Section 4; the headline has to name the free ranking of the scales).

## What has passed both checks already

For every α > 0: if f has (U), then (∂) holds and there are rankings of the scales for which the sums in condition 4 are bounded; the same for (P) with finite sums; Theorem 2 (bounded atomic sums, even with a factor of smaller order than the iterated logarithm, do not imply (P)); Corollary C, the first two statements of D, and the negative statements of F. Without 2 ⇒ 1 this is an exact necessary condition, not a characterization.
