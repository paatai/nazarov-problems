# Paper audit 1 — paper/packing-cantor-sums

Audited: `main.tex` md5 28eb6ace73920c8d8b934be1f24f0318, `main.pdf` md5 6a02727ace0f07527c1ceabfdb3d13c8 (revision 0, 14 pp.).
Started 2026-12-08 15:12 UTC. Scratch files in `code_audit1/`. `AUDIT_paper_2.md` was not read.

(In progress; sections are filled in as the audit proceeds.)

## A. Formal checks

### A.1 Build and md5 (task item 7)
- `main.tex` copied to `/tmp/audit1_build/`; four `pdflatex` passes (pdfTeX 3.141592653-2.6-1.40.25, TeX Live 2023/Debian).
  Exit code 0 on every pass. The final log has no warnings, no undefined references, no multiply defined labels and no
  over- or underfull boxes. The only lines matching "warning" or "rerun" are package banners (`infwarerr`, `rerunfilecheck`)
  and "File `main.out' has not changed".
- 14 pages, 420758 bytes, the same size as the repository PDF.
- With `SOURCE_DATE_EPOCH=1796742242` (2026-12-08 15:04:02 UTC, the CreationDate of the repository PDF) and
  `FORCE_SOURCE_DATE=1`, the rebuilt PDF has md5 6a02727ace0f07527c1ceabfdb3d13c8, identical to the repository file and to
  STATUS.md. **PASS.**

### A.2 Author line and acknowledgment (task item 6)
- `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (line 53) and `pdfauthor={Curated by Paata Ivanisvili}` (line 5).
  `pdfinfo`: Author "Curated by Paata Ivanisvili"; Creator and Producer empty; no XMP stream. The title page and the even-page
  running heads print "Curated by Paata Ivanisvili", not capitalized, with no affiliation, address or e-mail.
- The acknowledgment (line 659, unnumbered subsection "Acknowledgments") reads exactly
  "This work was done with Grok Bot and Cursor agents." `grep -i` for grok, cursor and agent over `main.tex` and the PDF
  text finds only this line. A case-insensitive search for other company, lab and product names over `main.tex`, the
  PDF text, `STATUS.md` and `code/` finds nothing (the only hits for "ai" are the formula a^i). **PASS.**

### A.3 The quoted question (task item 3)
- Compared character by character with `data/src/P058/main.tex` lines 1110–1118 (arXiv:0905.3850v1). The only changes are
  `\mh` → `\cH` (NPS line 68 defines `\mh` as `\mathcal{H}`, so the rendered text is identical) and `\cite{Eroglu2007}` →
  `\cite{Er}`; the paper says that the citation label was adapted.
- Location: `data/pdf/P058.txt` (arXiv v1 PDF text) puts the paragraph on p. 19; §5 "Remarks and open questions" starts on
  p. 18 (TeX line 1073). Page 1 of the PDF carries "arXiv:0905.3850v1 [math.CA] 23 May 2009". **PASS.**
- Other NPS pointers checked in the same source: p. 2 (Peres–Shmerkin, dim_H(C_a+λC_b) = min(d_a+d_b,1) for irrational θ,
  λ ≠ 0; TeX 182–188); p. 5 (dimension drop for rational θ and d_a+d_b ≤ 1, "See [9] for a proof", [9] = Peres–Shmerkin;
  TeX 310–313); §2.1 (η is Ahlfors-regular; TeX 352–356); Theorem 1.1 (D(ν^λ) = min(d_a+d_b,1) for all λ ≠ 0 when
  log b/log a is irrational; TeX 229–235; NPS write 0<a,b<1 there, the paper's restriction to (0,1/2) is harmless);
  the closed-ball correlation integral (TeX 204–209). All as cited.
- Scope: the abstract, §1.6 and §7 all say that the fixed irrational pair (every explicit pair) remains open. **PASS.**
