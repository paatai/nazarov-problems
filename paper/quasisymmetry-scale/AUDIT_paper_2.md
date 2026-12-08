# AUDIT_paper_2 — paper/quasisymmetry-scale (N083, NPS §7.2)

Auditor: paper auditor 2 (independent of AUDIT_paper_1, which was not read).
Audited files: `main.tex` (md5 dca18737d18801b4c9b54360b8f1b478), `main.pdf` (md5 4cdf7bc9c38d9ebf7e6c10164b0eed8f), `STATUS.md`.

**Status: IN PROGRESS** (saved incrementally)

## Progress log
- Read the paper as a referee (paper alone). Re-derived by hand: §2 (stereographic formulas, cap area, (2.5)),
  Lemma 3.3 (via Euler's transformation, independent of the DLMF route), Lemma 3.5, Lemma 3.8, Lemmas 4.1–4.3,
  §4.2–4.4 (every constant), Theorem A, Theorem A′, Lemma 5.3, Proposition B (i),(ii), Corollary B′, Lemma C,
  Propositions 7.1, 7.2. No mathematical error found in the proofs.
- NPS quote: verbatim against `data/src/P034/main.tex` lines 1604–1624; location p. 31 of arXiv:math/0402412v2;
  footnote p. 3 (lines 201–206). Confirmed.
- Numerics (`code_audit2/checks.py`): Lemma 3.3 to 2e-83 (Gegenbauer route); (2.5) exact for n ≤ 40; Lemma 3.5 to 1e-56
  along random polygonal paths with deg p up to n+4; Lemma 3.8 ratio ≤ 0.999999 (→1 only as w→0); Remark 3.9 Riemann
  function exact (sympy, n ≤ 5); Prop B(ii) (n+½)ϑ_{n,1}/j01 < 1 for n ≤ 60 and n ∈ {100,200,500,1000,3000};
  (P3) ratio ≤ 0.2512; constants 1.9687 < 1.97, 1.3921 < 1.4, 8.1, 27/16, 16.16, 2.525; H-fractions 0.47895, 0.39178.
- Build: three pdflatex passes in /tmp, no warnings/undefined refs/over- or underfull boxes; 14 pp.; PDF Author
  "Curated by Paata Ivanisvili", Creator/Producer empty; shipped PDF text identical to rebuild.
- Citations: Crossref DOIs for NPS, DF, Na, BR, Ba2 correct; zbMATH data for Ba1, Ba2, BP, BR (LNM 791), Ve, Sz correct;
  MW arXiv:2604.22567v2 (21 May 2026) Prop 5.4(b) read: supports the paper's paraphrase; Wang arXiv:2609.11444v2
  (22 Sep 2026) uses NPS's E with spherical averaging and a contour outside Π+: supports the paper's description;
  DLMF 15.9.7, 14.6.1, 14.9.3, 14.3.1, 15.10.1 as used; DLMF Version 1.2.8, release date 2026-09-15.
- FOUND: NPS numbering. In arXiv:math/0402412v2 (the version the paper uses for page numbers) the properties of E are
  printed as (6.3) and (6.4) (printed (6.2) is the heuristic area estimate), and the basis lemma is printed as Lemma 6.6.
  The paper cites "[NPS, (6.2), (6.3)]" (Lemma 4.1) and "[NPS, Lemma 6.1]" (Remark 3.10): these are TeX source labels.
