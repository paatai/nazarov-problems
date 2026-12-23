Curated by Paata Ivanisvili

# AUDIT — target `cantor-sums-2` (problem N190)

## Verdict (22 December 2026, 00:39 PT): VERIFIED. No change of status for N190 (it stays "partial", because of part (b))

**Theorem 1 / Theorem A of the sheet.** For a = 0.2826 and b = 0.3755: d_a+d_b > 1, log b/log a ∉ ℚ, ab/((1−2a)(1−2b)) = 0.980… < 1, but C_a+C_b ⊃ [0.0002, 1.9998], and C_a+λC_b contains an interval for every λ ≠ 0.
**Theorem 2.** {λ ≠ 0 : Leb(C_{1/3}+λC_{1/4}) = 0} is a dense G_δ set.

**How it is recorded.** Theorem 1 stands on the sheet as an explicit example for part (a), not as a partial answer. The same theorem, for the same pair, had been proved and verified in `targets/cantor-sums-measure` on 9 December 2026; it was then judged known in kind (M. Pourbarat, Commun. Contemp. Math. 17 (2015)) and not a partial answer to (a). That judgement is kept. Theorem 2 was already on the sheet, among the previous results, with the same derivation; only the check is new.

## Files

| File | md5 | Time (PT) |
|---|---|---|
| `constructor_A.md` (audited version) | 367fba57e76407e99a229b0407ef4a8e | 21 Dec 22:55 |
| `constructor_A.md` (now, with "Errata after the audit") | 7fe4bf875e5467dde921286837b5380b | 22 Dec 00:39 |
| `audit_hostile_A.md` | 4af69dab3463731c204d9215dfb79f19 | 22 Dec 00:39 |
| `blind_statements_A.md` | 7e47b6f45f9673c8991688d6883295a1 | 21 Dec 21:16 |
| `blind_reconstruction_A.md` | 89c57137029a715cffcff8cf499358c9 | 22 Dec 00:17 |
| `code_A/certificate.txt.xz` | b7d10a74cea2d2f3634356a8bc0b5ba8 | |

## Checks

1. **Hostile audit A.** All lemmas, Proposition 3, Theorem 1 and Theorem 2 VALID; verdicts on file at 23:37 PT, before the blind files were read. Both programs of the constructor were rerun, and a third program, which uses only the grid and the list of deleted cells, verified Proposition 3 in exact rational arithmetic.
2. **Blind reconstruction A (level 1, statements only).** Theorem 1 and Theorem 2 VALID, with own proofs. Another set with the return property (16 907 intervals over 9602 slabs), which gives the larger interval [0.0002, 1.9998].
3. **Third reading (recorder).** The blind reconstruction was read line by line. Its set was checked again by an own program in exact rational arithmetic (`code_audit_A/check_blind_R.py`). The proof on the sheet is the one of the blind reconstruction. The auditor and the recorder are the same reader.

The statements of the two reports agree. The only difference is the interval for λ = 1: [0.68, 1.32] in `constructor_A.md`, [0.01, 1.98997] in `targets/cantor-sums-measure`, [0.0002, 1.9998] in the blind reconstruction.

## Corrections

| Correction | From | Applied |
|---|---|---|
| F1: credits (Mendes–Oliveira 1994; Pourbarat 2018; Pourbarat 2023, Example 2) | audit; blind (Pourbarat 2018) | errata 1; sheet |
| F2: Theorem 2 is not added to the sheet again | audit | errata 2 |
| F3: outdated quotation of the sheet | audit | errata 3 |
| F4: the failed search says nothing about Pisot pairs | audit | errata 4 |
| Larger interval in Theorem 1 (ii) | blind | errata 5; sheet |
| F5: earlier proof in `targets/cantor-sums-measure`; no claim of progress on (a) | audit, second version | errata 6; sheet |

## Known, new, open

- **Known:** a nonempty open set of pairs below the thickness line with intervals in C_a+λC_b for all λ ≠ 0 (Pourbarat 2015, by stability), without a named pair with irrational log b/log a; Theorem 2 (preprints of December 2026; also a consequence of a refereed theorem).
- **New as far as we can tell:** only that a pair of central Cantor sets with irrational log b/log a is named, and the explicit interval.
- **Open, part (a):** a, b ∈ E (Shmerkin's exceptional set), d_a+d_b > 1, log b/log a ∉ ℚ, (1/a−2)(1/b−2) > 1. Is Leb(C_a+C_b) > 0? For example (1/4, 1/3).
- **Open, part (b):** pairs of Pisot numbers with log b/log a ∉ ℚ, d_a+d_b > 1, (1/a−2)(1/b−2) > 1 and Λ*(1/a)+Λ*(1/b) ≥ 1, where Λ*(θ) = inf_c Σ_n‖cθⁿ‖. For example (1+√2, q) with q = 5, 6, 7.

## Not checked by a second reader, therefore not on the sheet

**Theorem C** (`audit_hostile_A.md`, Section 6): explicit rectangles of pairs, one of them with side 10^{−3} and one that contains Pourbarat's pair, in which all C_a+λC_b contain intervals; and infinitely many pairs of Pisot numbers below the thickness line for which C_a+λC_b contains an interval for every λ ≠ 0, for example 1/a = (3+√17)/2 and 1/b = 2.6589… (root of x³−2x²−x−2). For these pairs the answer to part (b) is "no". Two proofs by different programs, both written by the auditor. Statements for a blind reader: `blind_statements_B.md` (md5 fb518d2dbf2b815806132887e98f1544). Prepared text for the sheet: `sheet_wording_B.md`. This concerns idea B of `targets/cantor-sums-pisot-2/SKETCH.md`.

*Update (22 December 2026, 21:36 PT).* The statement on infinitely many pairs of Pisot numbers (Theorem C(ii), (iii); rectangle Q₂ of the audit, called Q₁ in the paper) has been checked since then. It is Proposition 4.2 and Remark 4.3 of `paper/cantor-sums`; the writer and both paper audits confirmed it, each with an own program for the whole rectangle. There was no separate blind reconstruction. It is on sheet N190 since 06:41 PT and now also in the index entry. The rectangles that the audit calls Q₁ and Q₃ still have no second reader and are neither in the paper nor on the sheet.

## Recorded

Sheet N190, index entry, openness file, progress log: 22 December 2026, 00:39 PT.

**Files changed by the recorder:** `problems/N190-*/problem.tex` and `problem.pdf`; `targets/cantor-sums-2/` (`AUDIT.md`, errata in `constructor_A.md`, `audit_hostile_A.md`, `code_audit_A/`, `blind_statements_B.md`, `sheet_wording_B.md`); one paragraph at the end of `targets/cantor-sums-measure/AUDIT.md`; one line in `catalog/openness/G_prob_comb.md` (P058-Q3). `problems.yaml` was not edited.
