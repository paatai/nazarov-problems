Curated by Paata Ivanisvili

# STATUS: paper/centres-higher-dimensions

**Status: FINAL** (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)

**30 December 2026, 09:07 PT: dated note.** The inequality for the boundary centroid and the circumcentre relative to the mean width, proved in this paper for d ≥ 12, is proved for every d ≥ 8 since. Sections 1.2 and 11 say this now, and Remark 6.12 says that the question was open when the paper was written. The dimensions 4 ≤ d ≤ 7 are open. Source: sheet N121, Theorem F(b); `targets/centres-all-dimensions/AUDIT.md`, Theorem 9 (hostile audit and blind reconstruction, computer-assisted). No theorem and no proof was changed; version number and status stay. `main.tex` md5 778d9971246773bc1e0a5a84b783857a (before: d9158ea9b59f3f40bd5b587c2a426ab9), `main.pdf` 72 pages.

**30 December 2026, 12:02 PT: dated notes.** Sections 1.2 and 11: the inequality for b, o relative to the mean width is proved for every d ≥ 7 (`paper/centres-circumcentre-high-dimensions`, Theorem 1, for d ≥ 8; sheet N121, Theorem F(b), for d = 7), so 4 ≤ d ≤ 6 are open. Section 11, new note: g, o and the diameter up to a factor of 1.05 (sheet, Theorem K); thin cones and the pair s, o (Theorems 3 and 4 of that paper). No theorem and no proof was changed; version number and status stay. `main.tex` md5 7d0e80666545fb3dc9481e93ca68a49e (before: 778d9971246773bc1e0a5a84b783857a), `main.pdf` 72 pages.

"Sharp bounds for the distances between centres of a convex body in higher dimensions". Version 1.0, 30 December 2026, 05:14 PT (version 0.1: 03:39 PT). Problem N121, dimensions d ≥ 3.

| | |
|---|---|
| Pages | 72, 18 references |
| `main.tex` | md5 `d9158ea9b59f3f40bd5b587c2a426ab9` (version 0.1: `ca0748e54733ba67020b91bb4e8008cb`) |
| `main.pdf` | changes with every build |
| `AUDIT_paper_1.md` (0 fatal, 0 major, 4 minor, 4 cosmetic) | md5 `0a6b119481ca93cedbfbc604c57d3d89`; programs in `code_audit1/` |
| `AUDIT_paper_2.md` (0 fatal, 0 major, 2 minor) | md5 `fdfbf983e514b626668767285ad7f2bd`; his programs were not delivered |
| Build | three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no undefined references, one overfull box of 1.1 pt |

Both audits derived every proof again and ran all programs: **no theorem, lemma, constant or program was changed, and no number.** All 314 labels were compared with version 0.1; the only new number is Remark 6.13. So the quotations in `paper/centres-two-distances` (Theorems 4, 5(a), 5(b), 6, proof of Lemma 8.1, Table 2) stay right.

## Fixes

"1.3" is correction 3 of audit 1, "1.o2" its optional item 2, "2.N1", "2.O1" the items of audit 2. Old and new texts: `REVISIONS.md`.

| Item | Where | What |
|---|---|---|
| 1.1 | Section 1.3, before Theorem 5 | better bounds for an incentre: 3 ≤ d ≤ 7 |
| 1.2 | Section 1.1 | the older table contains the known constants |
| 1.3 | Section 1.3, after Theorem 4 | the bodies with equality are the examples of Durocher and of Durocher and Kirkpatrick |
| 1.4 = 2.N1 | abstract | explicit bounds for the open entries, except g, o and the diameter (text of audit 2) |
| 2.N2 | Section 1.5 | which entries of the first row are from [MRTY] |
| 1.5a, 1.o3 | bibliography; Section 2.3 | full title of the thesis; reference for Jung's inequality |
| 1.5b, 1.5c, 1.5d | Section 3.5; `code/README.md`; title page | what `thm1_numbers.py` checks; size of a log file; fixed date |
| 1.o1 | Section 9.2 | why f is a Lipschitz function |
| 1.o2 | Section 1.7 | Theorem 3 also compares explicit numbers |
| 1.o4, 2.O1 | Remark 6.13 (new), Sections 10 and 11 | thin cones to first order; a polytope with 0.3596… for b, o and d = 3 |
| 2.O2, 2.O4 | Sections 7.8.3 (g), 7.8.2 | rule (5) repeats (3); the slope of A in G′ |
| 2.O3 | Section 7.8.3, end | how much room there is (one number changed, see below) |
| 2.O5 | Remark 4.3 | 0.38 in place of 0.37 |
| companion | Sections 1.3, 1.4, 8.4, 11, Table 2 | results of `paper/centres-two-distances` for s, i (d ≥ 8) and b, o |

**Checked by the merger (auditor 1) before items of audit 2 were taken in.** Remark 6.13(a): derived again by hand. (b): proved again by an own program, `code/remark_bo_d3.py` (facets with rational numbers, ball arithmetic: 0.35966086…); the value 0.376… for the elliptic cap is numerical (`code_audit1/merge_ellcap.py`: 0.3766). 2.O3: the minimum −0.0061 of F minus the cost was found again (`code_audit1/merge_fmin.py`).

**Not applied as proposed.** 2.O3 says that 0.0201 in Lemma 7.11 may be replaced by 0.032. The program of the paper does not prove this (with its 32 nodes it leaves boxes open already for 0.030). So the text gives only the numerical minimum, about 0.034 at S′ = 1/2, t′ = 1. Everything else in both reports is applied.

**The companion paper `paper/centres-two-distances` is final, too** (version 1.0, 30 December 2026; its Theorems 1 and 2 did not change in the audits, so the seven sentences marked "companion paper" in `REVISIONS.md` stay as they are). No proof of this paper uses it.

## Runs of the programs

All programs in `code/` were run completely by both auditors, with no open box. For d = 3 auditor 1 reproduced the 17 rows of the table in Section 5.23 exactly (743,945 boxes); `check_N121_d3_sb_boxes.cpp` confirmed Statement (C) on new lists of boxes. d = 4: 102,822 and 2,190,796 boxes; Theorem 2: 5,091 and 218,082 boxes. Details: Section 6 of audit 1, Section 4 of audit 2.

## Older records (version 0.1, shortened)

| Section | Source (md5) | Audit | Blind reconstruction |
|---|---|---|---|
| 3 and 4 (Theorem 1, d ≥ 4) | `targets/centres-all-dimensions/constructor_A.md`, Sections 1, 2 (110c46b3469b8ddb76b5571d6a56e3fc) | VALID; for d = 4 with an independent program | PROVED |
| 5 (Theorem 1, d = 3) | `targets/centres-table-complete/HIGHER_1.md`, version 3, Part A (ece8fbcb26feeb6bd1ee303f00ad5d7a) | VALID, with an independent program | PROVED (another method, covering in three parameters) |
| 6 (Theorem 3), 7 (Theorem 2) | `targets/centres-table-complete/HIGHER_2.md` (e144cb0bacad8f89b16e67189dcc2f27) | VALID | PROVED |
| 8 (Theorems 4, 5) | `constructor_A.md`, Section 3; Section 8.3 and the proof of Theorem 5(b) follow `higher_blind_reconstruction.md`, Section 5 | VALID | PROVED twice |
| 9 (Theorem 6) | `constructor_A.md`, Section 4, with better constants from the audit and from the blind reader | VALID | PROVED |

What differs from the sources is in `notes/section_5.md`, `section_6.md`, `section_7.md`: notation, and in Section 7 the formulation of Lemma 7.13, which follows the program. Corrected digits in Section 3; closed forms of the constants in Section 4; in Section 9 the inequality R² + |s−o|² < (w̄/(2γ_d))² is due to the blind reader. All checks were made by automated readers.
