Curated by Paata Ivanisvili

# AUDIT — target `local-tb-unbuffered` (N049; 21 December 2026, PT)

Problem N049: Hofmann's local Tb problem without buffering (Hytönen–Nazarov, Adv. Math. 372 (2020), 107306; "HN" below, numbers of arXiv version 2).

## Verdict (22 December 2026, 00:22 PT): VERIFIED — partial
Solved for `d = 1` and `d = 2` (all `p, q ∈ (1,∞)`); for `d >= 3` in the range `1/p + 1/q <= d/(d-1)`. In these cases unbuffered accretive systems for `T` and `T*` imply that `T` is bounded on `L^2(R^d)`.

| Statement | Hostile audit A | Blind reconstruction A |
|---|---|---|
| Theorem for `K` bounded qualitatively (`constructor_A2.md`, Theorem 1; contains Proposition B of `constructor_A.md`) | VALID, given HN Theorem 2.13 | VALID, own complete proof, given HN Theorem 2.10; the range `d/(d-1)` was found independently |
| The same for truncations `T_δ`, uniformly in `δ` | VALID, given HN Theorem 2.13 | not covered (his statement has a bounded kernel) |
| Proposition 4 (for `d >= 3`, `1/p + 1/q > d/(d-1)` no cut-off satisfies the estimate of Lemma 3) | VALID; a limit of the method, not a counterexample | no explicit verdict (his file does not mention it) |
| Lemma 3, Proposition 2 (Cotlar inequality without buffer) | VALID | not used in his proof |
| Proposition B'' (first version of `constructor_A.md`: `T` bounded a priori, unbounded kernel) | INVALID as proved | – (withdrawn by the constructor, not recorded) |

The sheet marks the sentence on truncations as checked by the hostile audit only.
Proposition 4 is therefore **not** on the sheet. The second reader was asked for his verdict on 21 December 2026, 23:30 PT, through the coordinator.

## Files
| File | md5 | Remarks |
|---|---|---|
| `constructor_A.md` | cdf8877ea580b37123f5d97253779aa7 | audited version 886af4c809a60e1aaae291c803393457; then only the section "Errata after the audit" was added |
| `constructor_A2.md` | 007022e6a748b0c914a58fe91845d3ba | audited version 44f37eac111d98bb48ba23791712e2b5; then only the section "Errata after the audit" was added |
| `audit_hostile_A.md` | 03d97d99536834e0e3c827c2f67aed86 | finished 21 December 2026, 23:17 PT; code in `code_audit_A/` |
| `blind_statements_A.md` | 50b44ad6daad877acf38352183a87c35 | level 1: statement for `1/p + 1/q <= 1 + 1/d`, and the question whether this condition can be weakened |
| `blind_reconstruction_A.md` | f74f787e9f2e98b89969ccaadc7c07de | version 4 (file of 22 December 2026, 00:21 PT); version 1 (21 December, 21:58 PT) had md5 c756378ddd94ab85de0d2bee1c990e35, version 3 (00:13 PT) 47275fdc32dd689c157985be99924e25. The author still works on this file |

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

## New claim, NOT recorded: claimed, audit pending
Since version 2 (21 December 2026, 23:57 PT) `blind_reconstruction_A.md` contains a counterexample beyond the range of the theorem; version 3 (22 December, 00:13 PT) extends it to all exponents. *Theorems 3 and 4: for `d >= 3` and all `p, q ∈ (1,∞)` with `1/p + 1/q > d/(d-1)` the theorem without buffer is false.* There are kernels in `C_c^∞` with uniform Calderón–Zygmund constants and uniform unbuffered systems for `T` and `T*`, but with arbitrarily large norms. Theorem 3 is the case `p, q < 2`, Theorem 4 the rest.

If this is right, N049 is answered completely, in the formulation of the source (test functions for the dyadic cubes, one operator with a kernel that is bounded qualitatively): *yes if `d <= 2`; for `d >= 3` yes if and only if `1/p + 1/q <= d/(d-1)`.* Version 4 (00:21 PT) adds Theorem 5: for `p, q < 2` the counterexample also works with test functions on all cubes. Nothing is claimed for test functions that work for all truncations at once. Proposition 4 would then be superseded.

State of the checks: one reading of Sections 4 and 5 by the author of the hostile audit, 22 December 2026, 00:18 PT: no gap found (Theorems 3 and 4; Theorem 5 has not been read). This is **one** check. A formal hostile audit report and a second independent check are missing. Until then nothing of it goes on the sheet. Sections 1–3 of the file, on which the record rests, are the same in all versions (one remark was added in Section 3).

## Recorded
Sheet N049 (`problem.tex`, `problem.pdf`), status partial; one line in `catalog/openness/B_riesz.md` (P085-Q1).
