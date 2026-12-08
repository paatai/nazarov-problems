# AUDIT_paper_1 — paper/tsirelson-moderate (N077)

**Status: IN PROGRESS (paper auditor 1, 2026-12-08). Verdict pending.**

Audited version: `main.tex` md5 95df8691764b3d7009eb172f78ea3391, `main.pdf` md5 dc55966ac9000f17dbb60816587a8fa0 (both match
`STATUS.md`). Verified scope: `targets/tsirelson-moderate/AUDIT.md` (coordinator's verdict 2026-12-07 17:18 PT).
`AUDIT_paper_2.md` was not read.

## Progress log
- Read: `targets/ROLES.md`, `STATUS.md`, `main.tex` (all 801 lines), `targets/tsirelson-moderate/{AUDIT,NOTE,constructor_A,
  audit_hostile,blind_reconstruction}.md`.
- Hygiene: md5 match; three pdflatex passes in `/tmp/audit1_tm`: no warnings, no undefined references, no over/underfull boxes,
  15 pages; PDF Author "Curated by Paata Ivanisvili", Creator/Producer empty; no affiliation/e-mail; acknowledgment exact;
  no company/AI-lab names except in the required acknowledgment.
- References (sources in /tmp only): ICM quote verbatim vs `data/src/P067/ICM2010-final.tex` l. 544–567 and vs the arXiv v1
  PDF (Theorem 1.4 and the question are on p. 9; the lead-in sentence "Here is a recent result of Tsirelson" is on p. 8; (1.1)
  is the variance formula). [Ts19] `sect1.tex`: (1.5) with λlog²r→0, footnote on n vs n−En, "sketchy proofs"/"Detailed ...
  proofs are available now", Theorem 5.25. [Ts18] `sect1.tex`: Theorem 1.5 (λlog^d r→0), Corollary 1.6 ((c log^d r)²/r^d→0).
  [Ts16] `sect1.tex` l. 104–107: "leaves a small gap between Corollary 3 and large deviations". [NS11] Lemma 2.2 (`lemma_covar`,
  §2, shared counter). [Ta11] Lemma 1.3.1 (author's online copy, formula (1.40)). [DZ98] Thm 2.3.6 = Gärtner–Ellis (several
  independent sources). arXiv API: all 11 arXiv ids, titles, authors, years match. Crossref: [BG17], [RV19], [Ka86], [Cu42],
  [KR60], [FH99], [ST04], [NS11] journal data match. Companion [Iva26] compiled in /tmp: Lemmas 2.1, 2.2, 2.4, 3.1, 3.2,
  3.4(a), 4.3(c), Thm 1.1(a)–(c), Cor 1.4, Remark 3.8, Problems 7.1–7.4 have the numbers and contents the paper states.
- FINDING (citation): [BG17] arXiv:1605.08605v2 (latest, 2016-07-14) proves its quantitative independence (Theorem
  "Bakounine", TeX l. 1400–1480) by spectral truncation, Gershgorin and Pinsker's inequality, not by Gaussian interpolation; the
  words "interpolation", "Piterbarg", "Slepian" do not occur in its TeX. [RV19] arXiv:1711.05009 Prop. `p.general_formula` and
  the remark after it ("The proof ... is an interpolation argument", X_t = √t X + √(1−t) Y, Y with independent blocks) do support
  the credit. So the §1.3 sentence crediting BG17 with an interpolation argument must be rephrased.
