Curated by Paata Ivanisvili

# INTEGRATION — N028, version 3 (further parts of the two constructors: B2, B3, A5; A4 and A6 prepared)

30 December 2026, 10:47 PT, by the integrator. All files are in `EX/integration/n028v3/` with the same relative paths as in the repository. Base: branch cursor/nazarov-48h-hunt-3ca5, commit b332fc332. Nothing was committed or pushed. **No label changes.**

## Decisions

1. **Sheet N028.** Short items for B2, B3 and A5: Theorem 13(d) gets the new bounds, Theorem 13(e) is new (power of the norm), one sentence on flat weights in Theorem 11(d), the lists "Not decided" and "What remains open", one paragraph of main steps, checks, papers, one credit (Lerner 2020). Page 1 keeps its length.
2. **Proofs of B2 and B3.** A separate paper, `paper/sparse-information-loss-different-weights-2` ("…, II: all components", 15 pages), because a new version of a final paper would need two audits of 37 pages. It quotes Part I by number. State: draft, two paper audits pending.
3. **Proof of A5.** Only in the target folder. It is a partial result (weights without big jumps), and the final papers are not to be changed for it. If A4 and A6 are confirmed, A4 to A6 together are material for one separate paper (L log L theorems in dimension n ≥ 2 and one weight, p < 2).
4. **A4 and A6.** Not on the sheet now. A6 has no finished blind reconstruction, and A4 has none, although A6 rests on it (Lemmas 1 to 3, Propositions 7 and 8 and Section 7 of A4). The blind proof of A5 is independent of A4. The texts for the sheet and the records are ready as the group "later (A4 and A6 confirmed)".

## What to do

| Step | Files |
|---|---|
| 1. Sheet | `python3 apply_pairs.py pairs_sheet.json now PATH/problem.tex` (17 pairs, `PAIRS_SHEET.md`). If the sheet still has the md5 7a63383d0e2e45de63b4ad56284cb79a, the result is `problems/N028-…/problem.tex` of this package; PDF there (27 pages, no overfull boxes) |
| 2. Records | `python3 apply_pairs.py pairs_records.json now PATH/problems.yaml` (6 pairs, `PAIRS_RECORDS.md`); one line for `catalog/openness/A2_weights.md` (there) |
| 3. Target folder | copy `targets/sparse-information-loss-6/`; `blind_reconstruction.md` is the state of 10:37 PT and must be replaced by the final report |
| 4. Older folders | append the notes below to `targets/sparse-information-loss-5/AUDIT.md`, `targets/sparse-information-loss-5B/AUDIT.md` and `paper/sparse-information-loss-different-weights/STATUS.md` |
| 5. Paper | copy `paper/sparse-information-loss-different-weights-2/`; order two paper audits (points to attack: its `STATUS.md`). After them: pair R7 (field `papers`) and the words "draft, paper audits pending" in S14 and R5 |
| 6. Later | when a blind reconstruction of A6 **and** one of A4 say PROVED: group "later (A4 and A6 confirmed)" in both json files (13 and 2 pairs; they were tested on top of the group "now", 27 pages) |

## Notes to append

`targets/sparse-information-loss-5/AUDIT.md`:

```
## Later parts (30 December 2026)

`constructor_A4.md` (n = m = 2, p < 2, all sparse families): hostile audit VALID (computer-assisted), no blind reconstruction. The report, an erratum (`erratum_A4.md`; no proof is affected) and the fifth and sixth part (A5: flat weights, all n and m, verified; A6: n = 3, m = 2, blind reconstruction not finished) are in `targets/sparse-information-loss-6`.
```

`targets/sparse-information-loss-5B/AUDIT.md`:

```
## Continuation (30 December 2026)

The second and third part of constructor B (all components, p_min > 2: the exponent for all m ≥ 5 and in part for m = 3, 4; the best power of the norm) are in `targets/sparse-information-loss-6`; paper: `paper/sparse-information-loss-different-weights-2`. Constructor B found no error in `constructor_B.md`; the computer part of Lemma 14 was verified by him once more with interval arithmetic (`constructor_B_errata.md` there).
```

`paper/sparse-information-loss-different-weights/STATUS.md`:

```
Continuation (30 December 2026): `paper/sparse-information-loss-different-weights-2` treats the cases that Theorem 2 leaves open for m ≥ 3 and p_min > 2, and the power of the norm. This paper (Part I) is not changed.
```

## Open points for the coordinator

* The programs of the errata (`code_B/verify_iv.py`, `verify_iv.c`, `iv_table.txt`, `verify_iv.log`) are neither in the exchange folder nor on the branch. Please get them from constructor B; place: `targets/sparse-information-loss-6/code_B/`.
* If A6 cannot be reconstructed without hints: the open step of the blind reader is only the L log L inequality for n = 3, m = 2; the steps from it to the packing and to the exponents are proved in his Section 16. A blind reader of A4 (n = m = 2) would need the same kind of certificate.
* Small change that waits for the audits of the paper: the words "computer-assisted" in Theorem 3(c) (now in Remark 5.6).
