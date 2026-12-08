STATUS: IN PROGRESS (paper auditor 1, started 2026-12-08 00:40 UTC). Verdict pending.

# Paper audit 1 — `paper/quasisymmetry-scale/main.tex` (problem N083)

## Findings so far (to be consolidated)

### Hygiene (done)
- md5: main.tex dca18737d18801b4c9b54360b8f1b478, main.pdf 4cdf7bc9c38d9ebf7e6c10164b0eed8f — match STATUS.md.
- /tmp build (3 pdflatex passes): no warnings, no undefined references, no over/underfull boxes; 14 pp.; text of the
  rebuilt PDF identical to the shipped PDF (pdftotext diff empty).
- PDF Author "Curated by Paata Ivanisvili", Creator/Producer empty; author line on p. 1 and running heads correct; no
  affiliation/email; acknowledgment exactly "This work was done with Grok Bot and Cursor agents."; no other company names.

### NPS citations (done)
- Quote of §7.2 verbatim (only the trailing `\,` after const(r) dropped); p. 31 of arXiv v2 correct; footnote on p. 3 correct;
  Theorems 1.4/1.5 numbering correct; [DF], [Na] = NPS's [DF1], [N].
- WRONG NUMBERS: the arXiv v2 PDF prints the bounds for E as (6.3) and (6.4) ((6.2) is the heuristic area display), and the
  basis lemma as Lemma 6.6 (shared counter). The paper cites "[NPS, (6.2), (6.3)]" (Lemma 4.1) and "[NPS, Lemma 6.1]"
  (Remark 3.10). Theorem 6.1 is correct.

### References (done)
- Crossref: [NPS], [DF], [Na], [BR], [Ba2] (both parts) match (authors, title, journal, volume, issue, pages, year, DOI).
- zbMATH: [Ba1] Zbl 0173.08901, [Ba2] Zbl 0134.08902, [BP] Zbl 0162.15801, [Ve] Zbl 0146.34301, [Sz] Zbl 0305.42011 match.
- arXiv: [MW] 2604.22567v2 (Muirhead, Wigman; v2 21 May 2026) and [Wa] 2609.11444v2 (Zhehui Wang; v2 22 Sep 2026) match.
  MW Prop. 5.4(b) read: on S^d, C/T < r < 1/(C√T), T ≈ frequency (T = √λ_ℓ, η = 1 allowed), h in the RKHS (= degree-ℓ
  harmonics) with uncentred bias D̃_{h;ε}(x;r) > ε ⇒ |{h<0}∩B| < (1−ε)/2·|B|: the paper's description is accurate (up to
  renaming C). Wang Prop. 6.6: spherical averages of the NPS function E, contour Γ_{t,r} "lies outside Π_+": accurate.
- DLMF 15.9.7, 15.10.1, 14.3.1, 14.6.1, 14.9.3 match the paper's use; Release 1.2.8 of 2026-09-15 confirmed.
- [Sz] §3.3 and Thm 8.1.1 not checked against the book (standard; consistent).

### Appendix numbers (done): (a) 9.19e-59, (b) 4.17e-43, (c) ≤1 and 0.873, (d) 0.2512, (e) 3.13e-45, (f) 0.0927/0.4922,
and all 15 rows of Table 1 match the output files in `code/`.

### Mathematics (Sections 2–7 checked line by line; all proofs correct so far)
- Pending wording issues: Remark 6.1 ("cannot be interchanged" rests on numerics); paragraph after Prop. 7.2 ("a nonzero
  limit"); §7.2 cites Cor. B′ without r ≤ π/2; §7.3 "meet every cap of radius ϑ_{n,1}"; remark after Problem 3 (sharpness
  only for c < j_{0,1}).
