Curated by Paata Ivanisvili

# Text for the marked place in `main.tex` (complements), 22 December 2026

**State.** `targets/bonnesen-complements` has passed its hostile audit (final, 03:28 PT) and its blind reconstruction (final, 03:28 PT); both say VALID for all claims, and the sheet N109 has them since 03:33 PT. So the marked place in `main.tex` may be filled. Draft 1 of the paper is with two auditors and is **not changed**. This folder holds the text for draft 2.

| File | Content |
|---|---|
| `preview.tex`, `preview.pdf` | draft 1 with the complements inserted, 25 pages (draft 1 has 19), no warnings |
| `insert_complements.py` | inserts the text into any later version of `main.tex` |
| `check_equator.py`, `.txt` | numerical control of the leading term in Section 9.3 (evidence only) |

**What is new in `preview.tex`** (everything else is draft 1)
- Section 1.5: Theorem 3 (sections and projections of every dimension k), Theorem 4 (equal M and P force equality to infinite order at the equator; real-analytic bodies of revolution), Theorem 5 and Corollary 2 (equal central sections in addition, odd d), with the wording that the hostile audit accepts (its F1, F2, F3, F5).
- Section 9: complete proofs.
- One sentence each in the abstract, after Theorem 1, in questions (1) and (2) of Section 1.7 and in Section 1.8; the reference [Gro96].

**Differences from the two reports of the target**
1. Section 9.3 follows `constructor_A.md`, Section 3. New: the difference g of the even parts is treated by a third parameter ν in the same scaling, so that only the two given bodies occur and no first variation for small x is needed.
2. Lemma 9.2 (iii) (analyticity) is proved as in the blind reconstruction, Lemma 5 (2); Lemma 9.3 as in `constructor_A.md`, Lemma 4.1, with the definition of y_f corrected (F5).
3. Section 9.5 follows `constructor_A.md`, Section 4.2; the corollary follows the blind reconstruction (constants independent of ε).
4. Left out: remarks R1, R2, R3 of the hostile audit (one check only).

**Not yet audited as text.** Sections 1.5 and 9 need a check by a paper auditor before the paper can be final. What to look at first: the parameter ν in (9.5) and the powers of r in "Conclusion" (Section 9.3); (9.9); step (4) in the proof of Lemma 9.3; (9.13) for numbers α, β of different size.
