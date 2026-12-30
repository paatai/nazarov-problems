Curated by Paata Ivanisvili

# Integration package n104v3 (N104, target `dilation-averages`), 30 December 2026

Base: branch head f804dd44f; N104 sheet there and at 307060f30 (06:48 PT): md5 e6fdd873c7d8555a1933f34a06df729f. `@TIME@`, `@COMMIT@`, `@PANEL@` are placeholders.

## (a) Files
| Package | Repository |
|---|---|
| `problems/N104-…/problem_partial.tex`, `.pdf` **or** `problem_solved.tex`, `.pdf` | `problems/N104-…/problem.tex`, `problem.pdf` (one variant, after the vote) |
| `targets/dilation-averages/` | the same path (new folder) |
| `paper/dilation-averages/` (`main.tex`, `main.pdf`, `STATUS.md`) | the same path (new, draft 0.9) |
| `panel/problem_neutral.*` | not for the repository; for the readers |
| `yaml_N104_variants.yaml`, `OPENNESS_old_new.md` | texts for `problems.yaml` and `catalog/openness/D_convex.md` |

The two sheets differ only in the label line. The neutral copy has the same mathematics.

## (b) `problems.yaml`
`common` plus one of the two variants from `yaml_N104_variants.yaml`; `keywords_add` is added to the old list. `literature_status` stays UNCLEAR.

## (c) `catalog/openness/D_convex.md`
`OPENNESS_old_new.md`: one line after the last update of the block P051-Q1, in two variants.

## (d) Lines for `PROGRESS.md` and `STATE.md`
Common beginning: `- 2026-12-30 @TIME@ PT — **N104: a derivation of the sharp dilation inequality from the dimension-free one, in all dimensions.** (1.3) follows from (1.1), already from (1.1) for discs in the plane. In this derivation (1.1) only returns the definition of A_δ, averaged over segments that start in a compact part C of A_δ, and it can be left out; the exponent 1/n comes from a statement about K and C alone (dual form of Fradelizi's proof of 2009). Every bound |K∖A| ≤ c for all A with C ⊂ A_δ is such an average together with C ⊂ A. Hostile audit and blind reconstruction positive. Paper draft: dilation-averages (9 pages).`
- partial: `N104 stays partial. Counts unchanged: 111 solved here (94 solved, 17 disproved), 44 partial, 82 solved in the literature, 0 open.`
- solved: `Three fresh readers voted (@PANEL@): N104 partial → solved here. Counts: 112 solved here (95 solved, 17 disproved), 43 partial, 82 solved in the literature, 0 open.`
(Counts at 307060f30, if nothing else changes in the same commit.)

## (e) What changed on the sheet
1. New first part: the answer in plain words with the wording of F2; four theorems with complete proofs (Section 3).
2. Older results are short (Section 4). Left out of the sheet, with the complete text in the papers named there: the outlines of the proofs of Theorems A and B and the list of what they do not cover, the proof of the implication for operations with the extension property, the Beta-distribution argument, details of items (iv) and (v). Every older theorem is still named. Three parts are now only in the papers: part (b) of the theorem on one pair of sets (sets A of arbitrarily small measure), the failure of the mixture lemma for κ < 0, and the insertion of a ball in dimension n (on the sheet only a remark).
3. The list of what is open is rewritten. Answered now: a derivation for every pair (K,C), not only for the sector; what (1.1) and (1.2) can give; κ-concave measures with κ ≤ 1/2, also κ < 0. For 1/2 < κ < 1 (only measures on a line) the measure m exists by duality from the known inequality (1.5); a proof without (1.5) is not written down. Not answered: a derivation in which (1.1) cannot be replaced by the definition, or with the exponent from a change of scale; the conjecture on level splittings (no longer needed for a derivation).

## (f) Remarks
1. The step from functions to sets uses the auditor's proof D1 (sheet and paper). The integrator derived it again; no other reader has checked it yet. The constructor's proof (random balls) passed both checks and is in the target.
2. For two new references only bibliographic data and what other papers quote were checked, not the texts: Borell 1974 (Crossref; theorem number from Fradelizi and Guédon) and Kneser 1952 (zbMATH).
3. When the paper is final: change "(draft, paper audit pending)" on the sheet.
