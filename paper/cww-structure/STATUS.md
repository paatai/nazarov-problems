Curated by Paata Ivanisvili

# STATUS — paper/cww-structure

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)**

"The Bellman function of the Chang–Wilson–Wolff problem between 1 and √3". Version 1.1, 29 December 2026, 23:02 PT. Problem N034 (Nazarov–Vasyunin–Volberg, Section 1), with the constant of N033: complete description of 𝔹 on (1, √3) by its extremal splittings; computer-assisted; no closed formula. Target: `targets/cww-structure`.

| | |
|---|---|
| Pages | 27, 7 references, `amsart` |
| `main.tex` | md5 `479bd98f60defcd3b48a2ffae7d9b9e3` (audited version 1.0: `2c0ea903d9f54316f9d944028a51278a`) |
| `main.pdf` | md5 `78c3164f51fd6a6deb010cf1754cd59b` (contains a time stamp, changes with every build) |
| Audit 1 | `AUDIT_paper_1.md`, md5 `280f536817adea5e8fd6bc2dcc6d691f`: ACCEPT WITH FIXES (paper: 0 fatal, 0 major, 6 minor, 3 cosmetic; sheet: 2 minor and the status sentences); programs in `code_audit1/` |
| Audit 2 | `AUDIT_paper_2.md`, md5 `7a29a8eea023956a77c63490e813ab23`: ACCEPT WITH FIXES (paper: 0 fatal, 0 major, 6 minor, 2 cosmetic; sheet: 2 minor); programs in `code_audit2/` |
| Changes | `code_audit1/merged_fixes.diff` (version 1.0 against version 1.1) |

Both auditors were new readers of the paper and derived the proofs again, independently of each other. No theorem, lemma, constant or certified statement was wrong, and none was changed. No number of a section, theorem, lemma or equation changed. Auditor 1 checked every certified statement (C1)–(C7) also with own rigorous programs, in all zones. (In the reports the program folders are called `n034_paper_audit1_code/` and `n034_paper_audit2_code/`.)

Build: four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory: no errors, no undefined references, no overfull boxes.

Programs: `chain.py` and `zone_ends.py` have one new assertion each (audit 1 no. 6, audit 2 no. 5). All programs of the first set were run again on 29 December 2026 with `python-flint` 0.9.0 (49 s): all certified; the outputs did not change, apart from the times.

## Fixes of the two paper audits

| Item | Place | What was done |
|---|---|---|
| Audit 1 no. 1 = audit 2 no. 1 (minor) | Section 2.1, (F3) | the source states ≥; reason for the strict inequality (text of audit 2) |
| Audit 2 no. 2 (minor) | abstract; Section 1.1 | "supremum" instead of "largest"; functions with mean zero |
| Audit 1 no. 2 = audit 2 no. 3 (minor) | abstract | ends of the splittings for integer s (text of audit 1) |
| Audit 1 no. 3 (minor) | Theorem 5.4, step (5) | the conditions for the levels n > 40 |
| Audit 1 no. 4 = audit 2 no. 6 (minor) | Proposition 4.4, proof | which program treats which range of ζ (text of audit 2) |
| Audit 1 no. 5 (minor) | Proposition 4.4, proof | the interval of ζ used for N_(i+1); for i ≥ 3 it reaches beyond ζ_E |
| Audit 2 no. 4 (minor) | Section 1.3 | the points without extremal splitting are no contrast to [0, 1] |
| Audit 2 no. 5 (minor) | Proposition 6.3, proof; `zone_ends.py`, function `X1` | the end e_(i+1) is known only approximately; the arguments of X_1 are larger than 0.02 (smallest one: 0.0224), the value at e_(i+1) is below 0.0036. The program tests both |
| Audit 1 no. 6 (cosmetic) | `chain.py` | z_j ∈ [0.799, 0.8001] is asserted also for 20 ≤ j < 26 |
| Audit 1 no. 7 (minor) | Section 1.5 | form of the contact equation in Eriksson's paper |
| Audit 1 no. 8 (cosmetic) | Section 2.1, (F2) | Section 3.1 of the source is cited, too |
| Audit 1 no. 9 (cosmetic) | Section 2.2 | display in two lines (no overfull box) |
| Audit 2 no. 7 (cosmetic) | Section 7.2 | number of points used by `zone_far.py` (counted again: 30 or 31, and 128) |
| Audit 2 no. 8 (cosmetic) | Section 9.2, part (iv) | length of the arcs with integer labels |
| Audit 2 nos. 9, 10; audit 1 S1, S2 (minor) | sheet N034 | failure for small τ only if 0 < x < √3; no contrast to [0, 1]; analyticity in a neighbourhood of the arcs; two half-sentences in the proof of Corollary 2 |
| Audit 1 S3 = audit 2 optional 5 | sheet N034 | sentences on the state of the paper |
| Audit 1, form | `code/` | first line "Curated by Paata Ivanisvili" in eight output files |

Fixes that only one report proposed were checked by the merger before they were applied.

**Optional items that were applied** (both readings support them): audit 2, optional 1 (Section 1.3: for the lengths of the arcs only the upper bound C8^(-n) is claimed), optional 3 (Section 7.2: the convexity of G is used on the whole interval [1, √3]), optional 4 (Section 10.1, row (C3), and `code/README.md`: `zone_far.py`); audit 1, optional 2 (version of `python-flint`, in `code/README.md`), optional 6 (sheet: two inequalities for step 1).

**Optional items that were not applied:** audit 1, optional 1 (margins of (C6f) and (C7) in Section 10.1; they are in the report), optional 3 (origin of the certified positions in Section 11), optional 4 (figure, table of symbols): no error, and no reader needs them for the proof. Audit 1, optional 5 = audit 2, optional 2 (sharper enclosures of I_1, I_2, I_3 on the sheet): the enclosures on the sheet are right; the sheet was changed only where a report corrects it.

Merged by paper auditor 1. Every changed place was read again in the compiled PDFs, with one page of context. After report 1 was finished, `code_audit1/own_ends.py` got the test of audit 2 no. 5, too (same output).

---

## Record of version 1.0 (29 December 2026, 20:46 PT; 26 pages; `main.tex` md5 `2c0ea903d9f54316f9d944028a51278a`)

This is the shortened record of the audited draft.

- Problem: N034 (sheet `problems/N034-what-is-b-on-1-3`), with the constant of N033. Audit record of the claims: `targets/cww-structure/AUDIT.md`.
- Sources: `constructor_A.md` (md5 7da2197c4acc82afdd66ea6dc1283dbb), `n034_audit_hostile_A.md` (md5 3817fa92b22fbad7e13ebcf8f32689c8; fixes F1-F12), `n034_blind_reconstruction.md` (md5 838d56eaf9f476fad59dea7ca3c92fb0; level 1).
- Main results: Theorem 1.1 (complete description of B on (1, √3) by its extremal splittings), Corollary 1.2 (algorithm with error 16^{-n}), Corollary 1.3 (the supremum is not attained for x > 1), Theorem 3.1 (four points), Theorem 5.6 (strong inequality for all dyadic labels), Theorem 8.1 (c = c_*, B = B-hat).
- Computer: certified statements (C1)-(C7), table in Section 10; programs and outputs in `code/`, second independent set in `code/second/`.
- New compared with the checked texts: the proof combines the proofs of the constructor, of the hostile auditor and of the blind reader (list in `targets/cww-structure/AUDIT.md`, section 4). The programs in `code/` and Corollary 1.3 are new. All fixes F1-F12 are built in.
- The draft had a list of ten points for the paper auditors (tree theorem, composition of slopes, strong inequality, ends of the gap, "an arc is not a point", far pairs, zones i ≥ 10, four points, equality cases, citations). Both reports answer all ten points; nothing in them stays open.
