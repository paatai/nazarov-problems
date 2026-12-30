Curated by Paata Ivanisvili

# Integration package n104v4 (N104, target `dilation-self-improvement-3`), 30 December 2026

Base: branch head b40521f68. `@TIME@` (2026-12-30 HH:MM), `@CLOCK@` (HH:MM), `@DATE@` (2026-12-30) and `@COMMIT@` are placeholders for the time of publication (PT) and its commit; the command that fills them in is in `DONE.txt`.

## (a) Files
| Package | Repository |
|---|---|
| `problems/N104-…/problem.tex`, `problem.pdf` | the same path (replaced) |
| `targets/dilation-self-improvement-3/` | the same path (new folder) |
| `paper/dilation-homogeneous/` (`main.tex`, `main.pdf`, `STATUS.md`) | the same path (new, draft 0.9) |
| `catalog/recheck/panel_N104_v4_A.md`, `_B.md`, `_C.md` | the same path (new) |
| `targets/dilation-averages/AUDIT.md`, `targets/dilation-self-improvement-2/AUDIT.md`, `targets/dilation-self-improvement/AUDIT.md`, `targets/dilation-from-dimension-free-2/AUDIT.md`, `targets/dilation-lifting/AUDIT.md` | the same path (replaced; only a dated note is added at the end) |
| `paper/dilation-averages/STATUS.md`, `paper/dilation-only-segments/STATUS.md`, `paper/dilation-from-dimension-free/STATUS.md`, `paper/dilation-lifting/STATUS.md` | the same path (replaced; a dated note at the end, in three of them also the line on the label) |
| `problems_yaml_N104.yaml` | texts for `problems.yaml` |
| `RECORDS_text.md` | texts for `catalog/openness/D_convex.md`, `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md` |

There is only one variant of the sheet (solved, the answer is yes), by the instruction of the coordinator after the votes.

## (b) The five conditions of the votes and where they are fulfilled
| Condition | Place |
|---|---|
| 1. The limits stand in the label sentence | sheet, line "Our progress"; `problems_yaml_N104.yaml`, first two sentences of `our_status`; paper, abstract and Section 1.6; `STATUS.md` |
| 2. "cannot be left out", "needed in unboundedly many dimensions" only for the class of homogeneous measures | sheet, page 1, after Theorem 2 and after Theorem 3; paper, after Theorem 1.2 and Proposition 1.4; `constructor.md` (C3, C4); C1 and C2 are carried out in `constructor.md` and in the paper |
| 3. The open wish is visible and marked as ours | sheet, page 1 ("Not known") and end of Section 5; paper, Section 10 |
| 4. One sentence on the history of the label | sheet, page 1 ("Why the label changed"); the votes in detail at the end of the sheet |
| 5. Status sentence of member B or C, about five lines | sheet, line "Our progress", after member C's sentence, shortened |

**One change against the wording of the votes.** The wish "a derivation that applies (1.1) to sets made from A" is fulfilled by the older derivation through discs (`targets/dilation-averages`), but there (1.1) gives no more than the definition of A_δ. So the sheet and the paper say: "or one that applies (1.1) to sets made from A and gets more from it than the definition of A_δ".

## (c) What changed on the sheet
1. Page 1: the answer, the limits, why the label changed, what the source asks, what is proved, what is not claimed, what is not known.
2. The verbatim statement and the precise restatement (the question) are unchanged. The two sentences after the question on the scaling parameter are new.
3. Section 3: Theorem 1 with a complete proof (pages 3 to 6). Section 4: Theorem 2 (equivalence for homogeneous measures; the new step with its proof for smooth densities), Theorem 3 (weaker hypotheses, idea of the proof), Theorem 4 (log-concave measures, with proof).
4. Section 5: the older results in short form. The proofs of the derivation through discs, of the duality theorem and of the statement on pairs (K,C), and the exact statements of the former Theorems A and B are no longer on the sheet; they are, with complete proofs, in `paper/dilation-averages` and `paper/dilation-only-segments`. Every older theorem is still named.
5. New references: Payne and Weinberger 1960, Cordero-Erausquin and Klartag 2012. No longer cited on the sheet: Borell 1974, Fan 1953, Kneser 1952.

## (d) Remarks
1. The integrator's findings as third reader are in `AUDIT.md` (no error in the audited text).
2. The proof of Theorem 1 on the sheet is shorter than the checked ones. Its new parts were read by one more independent reader: `check_sheet_proof.md`.
3. When the paper is final: change "(draft, paper audit pending)" in the list of papers at the end of the sheet, and the last sentence of `our_status`.
4. New paper folder `dilation-homogeneous`: the name `dilation-from-dimension-free` belongs to a final paper with other theorems.
