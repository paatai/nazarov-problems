Curated by Paata Ivanisvili

# AUDIT — target `local-tb-unbuffered` (N049; 21 December 2026, PT)

Problem N049: Hofmann's local Tb problem without buffering (Hytönen–Nazarov, Adv. Math. 372 (2020), 107306; "HN" below, numbers of arXiv version 2).

## Verdict (21 December 2026, 23:47 PT; file updated 22 December 2026, 01:15 PT): VERIFIED — partial
Solved for `d = 1` and `d = 2` (all `p, q ∈ (1,∞)`); for `d >= 3` in the range `1/p + 1/q <= d/(d-1)`. In these cases unbuffered accretive systems for `T` and `T*` imply that `T` is bounded on `L^2(R^d)`.

| Statement | Hostile audit A | Blind reconstruction A |
|---|---|---|
| Theorem for `K` bounded qualitatively (`constructor_A2.md`, Theorem 1; contains Proposition B of `constructor_A.md`) | VALID, given HN Theorem 2.13 | VALID, own complete proof, given HN Theorem 2.10; the range `d/(d-1)` was found independently |
| The same for truncations `T_δ`, uniformly in `δ` | VALID, given HN Theorem 2.13 | not covered (his statement has a bounded kernel) |
| Proposition 4 (for `d >= 3`, `1/p + 1/q > d/(d-1)` no cut-off satisfies the estimate of Lemma 3) | VALID; a limit of the method, not a counterexample | no explicit verdict (his file does not mention it) |
| Lemma 3, Proposition 2 (Cotlar inequality without buffer) | VALID | not used in his proof |
| Proposition B'' (first version of `constructor_A.md`: `T` bounded a priori, unbounded kernel) | INVALID as proved | – (withdrawn by the constructor, not recorded) |

The sheet marks the sentence on truncations as checked by the hostile audit only.
Proposition 4 is **not** on the sheet; it is superseded by the counterexample below.

## Files
| File | md5 | Remarks |
|---|---|---|
| `constructor_A.md` | cdf8877ea580b37123f5d97253779aa7 | audited version 886af4c809a60e1aaae291c803393457; then only the section "Errata after the audit" was added |
| `constructor_A2.md` | 007022e6a748b0c914a58fe91845d3ba | audited version 44f37eac111d98bb48ba23791712e2b5; then only the section "Errata after the audit" was added |
| `audit_hostile_A.md` | 03d97d99536834e0e3c827c2f67aed86 | finished 21 December 2026, 23:17 PT; code in `code_audit_A/` |
| `blind_statements_A.md` | 50b44ad6daad877acf38352183a87c35 | level 1: statement for `1/p + 1/q <= 1 + 1/d`, and the question whether this condition can be weakened |
| `blind_reconstruction_A.md` | 4b6edbdc6081495ea58dc784b9ca9d44 | final version (file of 22 December 2026, 00:30 PT). Version 1 (21 December, 21:58 PT), on which the record rests, had md5 c756378ddd94ab85de0d2bee1c990e35; Sections 1–3 are the same up to one remark |
| `audit_hostile_B.md` | 46bde2dcb3656f3f00f129a3f5e641d9 | 22 December 2026, 01:11 PT; formal audit of Sections 4–6 of `blind_reconstruction_A.md` (counterexample); code in `code_audit_B/` |

`code_A/` and `code_audit_A/` are evidence only; no statement depends on them.

## The checks
- **Hostile audit A.** Overall VALID WITH FIXES; no fix touches a proof. The hypotheses of HN Theorems 2.10 and 2.13 were compared line by line with arXiv version 2, and the proof of Theorem 2.13 was read; a second (unrefereed) proof of a theorem of this kind is in arXiv:2610.40135v2, Theorem 1.3.
- **Blind reconstruction A (level 1).** Both the original statement and the larger range are proved completely, by a shorter argument: the cut-off depends on one test function only and is a product of functions of one variable, which are constant on the slabs where the test function is concentrated. It makes the system buffered, and HN Theorem 2.10 applies.
- **Recorder.** The recorder is the author of the hostile audit, so this is not a third independent check. He read the proof of the blind reconstruction line by line and found it correct. It stands on the sheet as the main proof, with full details; the proof of `constructor_A2.md` is the second proof there, in brief.

## Fixes required by the audit (its Section 7)
| No. | Fix | Where it is done |
|---|---|---|
| 1, 2 | proof sketch: `η` is a large multiple of the path distance; bad cubes and normalization for `ℓ(R) = 1`; lower the exponents first if `1/p + 1/q <= 1` | sheet; errata of `constructor_A2.md` |
| 3 | truncations: the hypotheses are on `T_δ` and `(T_δ)*` | sheet; errata of `constructor_A2.md` |
| 4 | one numbering for HN, version named | sheet: arXiv version 2 throughout (2.10, 2.11, 2.13 instead of 2.2, 2.3, 2.6, also inside the quotation); errata |
| 5 | credit: "beyond duality"; for `d = 1` the case `p, q <= 2` was known | sheet; errata of `constructor_A2.md` |
| 6 | wording of the limit of the method | errata of `constructor_A2.md`; the paragraph is not on the sheet, see above |
| 7 | remark after Lemma 1: example | errata of `constructor_A.md` |
| 8 | table in Section 9: measure of the set where `η ≠ 1` | errata of `constructor_A2.md` |
| 9 | environment `theorem*` | sheet |

## Known and new
- *Known without buffer:* `1/p + 1/q <= 1` (Auscher–Yang; Auscher–Routin, by Hardy's inequality); `p, q ∈ (1,2]`, `1/p + 1/q < 1 + 1/(d max(p,q))` (Martikainen–Mourgoglou–Tolsa for antisymmetric kernels; Merlo–Mourgoglou–Puliatti, arXiv:2610.40135, unrefereed, in general). For `d = 1` the latter is all `p, q <= 2`.
- *Black boxes:* HN Theorems 2.10 and 2.13. The depth of the result lies there.
- *New as far as we can tell:* the theorem outside the known range. For `d = 1` the gain is small.
- Auscher and Routin expected that the statement without buffer fails for exponents close to 1; for `d = 1, 2` this is not so.
- The qualitative boundedness of the kernel cannot simply be dropped from the proofs: for `1/p + 1/q > 1` the duality `∫ β Tf = ∫ f T*β` can fail (examples in `audit_hostile_A.md`, Section 3, and in `constructor_A.md`, Section 4). Hofmann's formulation also assumes a bounded kernel.

## Open
`d >= 3` and `1/p + 1/q > d/(d-1)`. The verified results say nothing about this range; see the next section.

## Counterexample beyond `d/(d-1)`: hostile audit passed, second check pending, NOT recorded
`blind_reconstruction_A.md`, Sections 4–6. *Theorems 3 and 4: for `d >= 3` and all `p, q ∈ (1,∞)` with `1/p + 1/q > d/(d-1)` the theorem without buffer is false.* There are kernels in `C_c^∞` with uniform Calderón–Zygmund constants and uniform unbuffered systems for `T` and `T*`, but with arbitrarily large norms. Theorem 5: for `p, q < 2` this also holds with test functions on all cubes.

| Statement | Hostile audit B (`audit_hostile_B.md`, 22 December 2026, 01:11 PT) | Blind reconstruction B |
|---|---|---|
| Theorem 3 (`p, q < 2`) | VALID | pending (`blind_statements_B.md`, Claim A) |
| Theorem 4 (all `p, q`) | VALID | pending (Claim B) |
| Theorem 5 (all cubes) | VALID WITH FIXES (one sentence on uniformity) | pending (Claim C, optional) |
| One operator with `|K| <= 1` that is not bounded (`audit_hostile_B.md`, Section 7) | proved there by the auditor | not among the claims |

If the second check is positive, N049 is answered completely in the formulation of the source: *yes if `d <= 2`; for `d >= 3` yes if and only if `1/p + 1/q <= d/(d-1)`.* Not covered: test functions that serve for all truncations of `T` at once (Martikainen–Mourgoglou–Tolsa, Theorem 4.6; Merlo–Mourgoglou–Puliatti, Corollary 1.5). Proposition 4 is superseded by the counterexample. The truncation sentence on the sheet (`T_δ`) was given to the second reader as side question D.

## Recorded
Sheet N049 (`problem.tex`, `problem.pdf`), status partial; one line in `catalog/openness/B_riesz.md` (P085-Q1).
