Curated by Paata Ivanisvili

# STATUS: paper/bonnesen-counterexample

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

## 29 December 2026, 15:25 PT: dead link marked

The public repository github.com/aadrianvv/kiwi-math-slopdrop is no longer accessible (error 404 on 28 and 29 December 2026). The reference to it now says so; commit and date are kept. Nothing else changed. The paper stays FINAL. Exact old and new text: `REVISIONS.md`.
`main.tex` md5 `89c753434d1b3295a5de9385e37c265c`, `main.pdf` md5 `788b3d74a4355a33656607e824120b9d`, 26 pages (as before). Build: three or more runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch folder; no errors, no undefined references, no overfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
The text before: `main.tex` md5 `b99d7e27b87eba004a108906e74583ee`, `main.pdf` md5 `7bd9af64611b5f835227e836be4043db`; the md5 sums and page numbers further below belong to it or to older versions.

## Record of the text before

- **Title:** A negative answer to Bonnesen's uniqueness question for maximal sections and projections. **Pages:** 26, 26 references, one figure, `amsart`. **Date:** 22 December 2026, 05:38 PT.
- **Problem:** N109 (Bonnesen 1929; Problem 2 of the survey of Alfonseca, Nazarov, Ryabogin and Yaskin, 2023), disproved.
- **Targets:** `targets/constant-sections-projections/` (Theorems 1 and 2), `targets/bonnesen-complements/` (Theorems 3–5, Corollary 2); see `AUDIT.md` in both.
- **Paper audits:** `AUDIT_paper_1.md` b119233adcdd61ccd8e4338393ae6c9c (0 fatal, 0 major, 9 minor); `AUDIT_paper_2.md` c85005e5da0bf18d865480e982b61b5c (0 fatal, 0 major, 11 minor). Both read draft 1 (19 pages, `main.tex` md5 0b28e9a02698fd707e4c5ccc960ee24e) line by line. Both found no gap; all statements and proofs are correct up to the minor points. Audit 1 also computed a pair of bodies in ℝ³ independently.
- **Added after the audits:** Section 1.5 and Section 9 (the complements). The two paper auditors did not read them. **The complements now have an independent reading:** `AUDIT_paper_3_complements.md` 14c3098e32a672d4ec8cd4766e94bda1 (second reader, printed text, every step derived again; ACCEPT WITH FIXES, 0 fatal, 0 major, 7 minor, all applied, `code_audit3/fixes.diff`). Before that the statements passed a hostile audit and a blind reconstruction, and the writer checked the printed text line by line (`SECOND_CHECK_optional.md`, which refers to `main.tex` cc2110650223f7510a40534371220230).
- **Changes against draft 1:** `REVISIONS.md`.
- **Credit added, 22 December 2026, 16:48 PT:** Section 1.5 says that the real-analytic part of Theorem 4 for two bodies of revolution with parallel axes was proved before by A. Vázquez Velasco (19 December 2026, not refereed, not checked by us). No theorem, number or proof changed.

## Files

| file | md5 |
|---|---|
| `main.tex` (1186 lines) | b99d7e27b87eba004a108906e74583ee |
| `main.pdf` (26 pages) | 7bd9af64611b5f835227e836be4043db |
| `code_second_check/check_equator.py`, `.txt` | 064d8abbf2575edd6b8725fda48d3552, 5a41730f654282951c13c9506cd7ce1c |
| `code_second_check/check_complements.py`, `.txt` | 2492919c07891fd2394225833583cd36, 9dbb71e5718ad18b57266d6fcfe2eda1 |
| `code_audit3/fixes.diff` | 55f6a3ee90fc427e0f3a0a1b825a841c |
| `code_audit3/check_theorem4.py`, `.txt` | e24d5ee4577f10ecb344acdca5780159, 153581d9a0c7252833c34967dbecac46 |
| `code_audit3/check_theorem5.py`, `.txt` | 8537e8a3d2c24aca62ae64824cfc99e9, d85ea4d3fda23b1aec1468ec15456f5d |
| `code_audit3/check_algebra.py`, `.txt` | c845dc71881decb51420da29ab8454be, d15f9757792c3e79781c161a5b44b9ce |

Build: pdfTeX, four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory: no warnings, no undefined references, no overfull or underfull boxes. No computation is used in the proofs. No git command that writes was run.

## Deviations from the audits

1. Audit 2, finding 11: if the complements are added, their proofs need a new reading. They are added, and this reading is done: `AUDIT_paper_3_complements.md`.
2. Where both audits repair the same place, one text is used (`REVISIONS.md`).

The two optional points are done as well: the title (`code_audit1/optional_title.diff`) and the letter for the kernels in Section 4 (ϰ is now 𝒦).

## Statements and checks

| Statement | Checks |
|---|---|
| Theorem 1 (d ≥ 3, d ≠ 4: non-congruent bodies of revolution near the ball with equal M and P; polynomial of degree 9; family K₂(c)) | two hostile audits, blind reconstruction (level 1), both paper audits |
| Corollary 1 (every d ≥ 2) | Theorem 1; d = 4: Nazarov, Ryabogin and Zvavitch 2013; d = 2 classical |
| Theorem 2 (d = 3: zero divisors of the bilinear form B) | as Theorem 1 |
| Theorem 3 (every dimension k), Theorem 4 (equator, real-analytic bodies), Theorem 5, Corollary 2 (equal central sections, odd d) | hostile audit, blind reconstruction (level 1); printed text: `SECOND_CHECK_optional.md` (writer) and `AUDIT_paper_3_complements.md` (independent reading) |
| Consequence of Theorem 4 if only one body is a body of revolution (Section 1.5, abstract) | hostile audit; Theorem 4 and Theorem D of [Iv]; independent reading (the condition d ≥ 3 is written now) |
| Remark 6.4 (d = 4) | hostile audit B, recording of N109, both paper audits |
| Remark 8.1 (Theorem 2 for d ≠ 4; none for d = 4) | blind reconstruction, both paper audits |
| Section 1.4 (a), c_L → 0 | both paper audits (audit 2 completed the argument) |
| Remark 8.2 | explanation only, not used |

## Which proofs are printed

- *Theorem 1:* the proof of the constructor (`constructor_A.md`, Sections 1–7 and errata), with the slab argument of the blind reconstruction in Lemma 3.2, Lemma 4.3 for every body near the ball, and tame calculus on boxes with proofs (Lemmas 7.4, 7.5). The Nash–Moser theorem is cited (Hamilton 1982; numbers and hypotheses compared by both paper audits).
- *Theorem 2:* constructor, written for general d.
- *Theorems 3–5:* see `SECOND_CHECK_optional.md`, Section 3; read again in `AUDIT_paper_3_complements.md`.

## Sources (md5)

`targets/constant-sections-projections/`: `constructor_A.md` 95c1cc6bc182dd4219088fb97a425c9a, `audit_hostile_A.md` 95c9b85fe3f6ae2bcb34df597e4f5b0d, `audit_hostile_B.md` 5f02a29159d7fdf1817d300356654303, `blind_reconstruction_A.md` d2d3abdd383437e4a3f4312c2ba80155.
`targets/bonnesen-complements/`: `constructor_A.md` 4fc48090c03c1b451c3db7c02d48e660, `audit_hostile_A.md` 4036b263326971cfa72e6be34058ba6a, `blind_reconstruction_A.md` d9c235c06e99f24291ab335266798286.
Companion papers: `paper/bonnesen-klee-uniqueness/main.tex` ([Iv], version 1.1) 7149d44e35441fc9b539800573f48d48; `paper/bonnesen-sections/main.tex` ([CS]) bbd9a1f00c70bd89150ef835094033e5.

## Not seen in the original

The text of 1929; page 51 of the book of Bonnesen and Fenchel (for the date the paper quotes Nazarov, Ryabogin and Zvavitch and says so); Bonnesen's Danish paper of 1926; the two papers of Klee; Gardner's book; Makai–Martini 1996 (audit 2 saw the abstract, which contains the quoted statement); Makai–Martini–Ódor 2000.

## Before an announcement

The report of the workshop 26w5574 (2026) says that harmonic analysis "has led to the resolution of" problems including "the Klee and Bonnesen problems", without a reference. The paper reads this as the even dimensions and says so. Hostile audit B of the target and both paper audits recommend to ask one of the authors of that report before the result is announced as new. This has not been done.
