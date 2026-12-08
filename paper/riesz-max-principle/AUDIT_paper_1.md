# Paper audit 1 — `paper/riesz-max-principle/main.tex` (N047)

STATUS: IN PROGRESS (started 2026-12-08 01:45 UTC). Verdict pending.

Read: `targets/ROLES.md`, `main.tex` (all, line by line), `STATUS.md`, `targets/riesz-max-principle/AUDIT.md`, `NOTE.md`,
`audit_hostile.md`, `blind_reconstruction.md`, `constructor_A.md` §§4–5. Not read: `AUDIT_paper_2.md`.

## Interim notes (to be consolidated)

### Hygiene (done)
- A /tmp copy of `main.tex` compiles with three pdflatex passes: no warnings, no undefined references, no overfull or underfull
  boxes. 16 pages. The text of the fresh PDF equals the text of the committed `main.pdf` (pdftotext diff empty).
- md5: `main.tex` 2e8b4739a99a7aaa50421ce0750112ed, `main.pdf` dd28b36a0971e0d237389baede185a2f — both match `STATUS.md`.
- PDF Author "Curated by Paata Ivanisvili"; Creator and Producer empty; author line rendered uncapitalized (also in running heads);
  no address or e-mail. Acknowledgment exactly "This work was done with Grok Bot and Cursor agents."; no other company names.

### Quotes and cited statements (done so far)
- [EN18] (`data/src/P118/main.tex`): Conjecture 1.1 (l. 102–108), constants convention (l. 100), abstract (l. 75), l. 121, 129,
  133, 252 — all verbatim. (K1)–(K7) match Theorem 2.3, Lemma 2.2, Propositions 2.1 and 3.1, §4 and the [VE, Conj. 7.3] remark.
  The Cotlar inequality with [NTV98, Thm 7.1] (l. 272–276) and the ingredients [JN, Lemma 8.4], [Vih, Lemma 2], [NTV03] (l. 292–297)
  are as described in §8.1.
- [JNV13] l. 135 verbatim; `\ref{maxp}` is Proposition 6.8 in the arXiv numbering (counted).
- [NToV14] l. 196–198 verbatim.
- [Tol26] (arXiv 2607.16457v2 source, /tmp): §4 l. 856–857 verbatim; §4 l. 990–1003 (reflectionless measures, Question, "Only in
  the case n=1 ... Jaye and Nazarov") supports the two §8.2 pointers.
- [Jay17] (OWR 34/2017 PDF, /tmp): title "Reflectionless measures for Calderón-Zygmund Operators", pp. 2123–2124; the Question is
  on p. 2124, verbatim.
- [PT15] (arXiv 1502.01483v2): Theorem 1.1 "There are no non-trivial reflectionless measures for the s-dimensional Riesz transform
  if 0<s<1" — the paper's narrower phrasing is correct.
- [Far00] (msp.org PDF): eqs. (2) and (4) are the R^n permutation identity and its untruncated integrated form.
- Crossref (`code_audit1/crossref_check.py`, output `.txt`): all 16 DOIs resolve; authors, titles, journals, volumes, issues,
  pages, years match. [EN18] OTAA volume 261 confirmed from the publisher's page / library catalogues.
