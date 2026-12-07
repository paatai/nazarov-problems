# Paper audit 1 — paper/gef-deviations (independent; started 2026-12-07 18:28 UTC)

STATUS: IN PROGRESS (skeleton saved 18:40 UTC).

Version audited: `main.tex` md5 55084d3c5b3480d07de07b2d683b2145 (75728 bytes), `main.pdf` md5 867caaaad9739cf68d9c5c3f144b6e00
(as recorded in `STATUS.md`; to be rechecked). Sources read: `targets/ROLES.md`, `targets/gef-deviations/{AUDIT,NOTE,constructor_A,
audit_hostile,blind_reconstruction,blind_statements}.md`, `paper/gef-deviations/STATUS.md`, `main.tex` (in full).

## Duty 1 — statements versus the verified list; proofs line by line
(in progress)

## Duty 2 — "Statements beyond the verified list"
(in progress)

## Duty 3 — citations and bibliographic data

### 3a. Bibliographic data (all 18 items; sources: Crossref API, zbMATH Open API, arXiv API/e-prints, Seip's own bibliography)
The six items the writer did not check:
| Item | Paper | Independent check | Verdict |
|---|---|---|---|
| [GN18] | Constr. Approx. 48 (2018), 101–136; arXiv:1810.03268 | Crossref DOI 10.1007/s00365-018-9418-6: vol. 48, no. 1, pp. 101–136, 2018; zbMATH 1409.60079 idem; arXiv:1810.03268 e-print is this paper (file `const_approx_v2_2.tex`, same title) | correct |
| [GN19] | Comm. Pure Appl. Math. 72 (2019), 3–62; arXiv:1609.00084 | Crossref DOI 10.1002/cpa.21800: vol. 72, no. 1, pp. 3–62; zbMATH 1417.30002: 72, No. 1, 3–62 (2019); arXiv title matches | correct |
| [Se92b] | Bull. Amer. Math. Soc. (N.S.) 26 (1992), 322–328; arXiv:math/9204238 | header of the arXiv TeX ("publ: Bull. Amer. Math. Soc. (N.S.) 26(1992) no. 2, pp: 322-328"); Crossref DOI 10.1090/s0273-0979-1992-00290-2; zbMATH 0808.30019 | correct |
| [KR60] | Theory Probab. Appl. 5 (1960), 204–208 | Crossref DOI 10.1137/1105018: vol. 5, no. 2, pp. 204–208, 1960; zbMATH 0106.12005 | correct |
| [La67] | Acta Math. 117 (1967), 37–52 | Crossref DOI 10.1007/BF02395039: vol. 117, pp. 37–52, 1967; also Seip's bibliography [la] | correct |
| [NS10] | Proc. ICM (Hyderabad, 2010), Vol. III, Hindustan Book Agency, New Delhi, 2010, 1450–1484; arXiv:1003.4237 | arXiv journal-ref: "Proceedings of the International Congress of Mathematicians. Volume III, 1450-1484, Hindustan Book Agency, New Delhi, 2010"; zbMATH 1296.30005 (Vol. III, 1450–1484; co-published by World Scientific, zbMATH year 2011) | correct |

The other twelve items, rechecked in zbMATH/Crossref: [FH99] J. Phys. A 32 (1999), no. 16, 2961–2981; [HKPV09] Univ. Lecture Ser. 51,
AMS 2009; [Kri06] J. Stat. Phys. 124 (2006), [no. 6,] 1399–1423 (arXiv:math/0510588, title matches); [NSV08] Comm. Math. Phys. 284
(2008), [no. 3,] 833–865 (arXiv:0707.3863, title matches); [Nis10] IMRN 2010, no. 15, 2925–2946; [Se92a] J. Reine Angew. Math. 429
(1992), 91–106; [SW92] ibid. 107–113 (zbMATH 0745.46033 gives 107–113; Crossref gives 107–114, evidently counting a trailing page; the
paper's 107–113 is the printed range); [So00] Math. Res. Lett. 7 (2000), no. 4, 371–381 (arXiv:math/0007030); [ST04] Israel J. Math. 144
(2004), 125–149; [ST05] ibid. 147 (2005), 371–379; [Ts08] arXiv:0801.1050 and [Ts19] arXiv:1909.03238 (titles match the e-prints).
**All bibliographic data are correct.** (Optional: issue numbers could be added for [GN18] no. 1, [GN19] no. 1, [Se92b] no. 2,
[KR60] no. 2, [Kri06] no. 6, [NSV08] no. 3; not required.)

### 3b. Cited statements
(in progress)

## Duty 4 — novelty
(in progress)

## Duty 5 — numerics
Reran both scripts on a copy in `/tmp/audit1_code` (OMP/OPENBLAS/MKL threads = 1; Python 3, NumPy 2.5.5, SciPy 1.18.1, mpmath 1.3.0).
- `check_constants.py`: 0.6 s, exit 0, **31 `[ok]` lines, 0 failures**; output byte-identical to `code/check_constants.txt`.
- `gram_eigs.py`: 10.8 s; output byte-identical to `code/gram_eigs.txt`.
- Table 1 agrees with the script output after rounding to two significant digits in every cell (all 49 cells and the 1 − ε_L column
  checked); the values at L² = 3 and n = 30, 40 are −5.3·10⁻¹⁶ and −2.1·10⁻¹⁵, correctly printed as "< 10⁻¹⁴". The text of §6 (limit
  ≈ 0.032 at L² = 3.17 against 1 − ε_L = 0.0022; local exponent 1.94 at L² = π; shift check to 14 digits) matches the output.
- The labels in `check_constants.py` follow the paper's numbering (Lemma 2.4, Lemma 3.4(a), Cor. 3.6, Cor. 3.7, Remark 3.8, §4.1,
  Lemmas 4.1, 4.3, Prop. 4.4, Cor. 4.5, Prop. 4.8, Cor. 4.9). The two "Section 7" lines are consistency checks (Gaussian rate between
  the two bounds of Theorem 1.1); §7 does not state them, which is harmless.
- My own independent recomputation of the constants is reported under Duty 1 (`code_audit1/`).
- The paper says (§6) that no proof depends on the numerics; this is true (checked under Duty 1: every constant used in a proof is
  also proved by hand in the text).

## Duty 6 — build, metadata, author line, names
- Scratch build (`/tmp/audit1_build`, three `pdflatex` passes): exit 0 each time; `main.log` has **no** LaTeX/package warnings, no
  undefined references or citations, no overfull or underfull boxes, no "rerun" request. 16 pages.
- The committed `main.pdf` matches the source: `pdftotext -layout` of the committed PDF and of my fresh build are identical; the two
  files have the same size (504077 bytes) and differ in 64 bytes (creation dates and the document ID). md5 sums agree with `STATUS.md`.
- Metadata (`pdfinfo` of the committed PDF): Title = the paper title; **Author "Curated by Paata Ivanisvili"; Creator and Producer
  empty**. Author line in the source: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, `pdfauthor={Curated by Paata Ivanisvili}`;
  no affiliation, address or e-mail.
- The line "This work was done with Grok Bot and Cursor agents." is the only sentence of the (unnumbered) Acknowledgments subsection
  and is directly followed by the bibliography (checked in the source, l. 750–753, and in the PDF text, p. 13).
- Name scan of `paper/gef-deviations/` (main.tex, STATUS.md, code/): no other company, lab, product or agent name. The scripts set the
  environment variable `MKL_NUM_THREADS`; this is the repository's accepted convention (same line in several papers that passed
  audit) and not a finding.

## Duty 7 — writing
(in progress)

## Verdict
(pending)
