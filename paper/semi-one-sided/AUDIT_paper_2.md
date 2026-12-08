# AUDIT_paper_2 — `paper/semi-one-sided/main.tex` (paper auditor 2)

Author: Curated by Paata Ivanisvili.

STATUS: IN PROGRESS (interim save; independent mathematical read finished, numerics and scope comparison running).

Audited: `paper/semi-one-sided/main.tex` (md5 284332af827ab2a2163b243e764045f0), `main.pdf` (md5
35274c98e2709d6482f6c3ecb97c709f, 16 pp.), `STATUS.md` (md5 a034daa31ae1a15316f36f558c395127). Nazarov's source: the
5506-line AMS-TeX draft `paper.tex` (28 Dec 1992), local copy `data/pdf/arch_paper.tex` (md5
347f6f8b717c4c5e0c658726c2e49bb3, identical to `/tmp/p005/paper.tex`). `data/src/P005/` does not exist. The paper was read
first from the paper alone plus this source; the verified-scope files in `targets/semi-one-sided/` were read only
afterwards. `AUDIT_paper_1.md` was not read.

Numbering used below is the PDF numbering: Lemma 2.1 rearrangement, 2.2 random periodization, 2.3 conclusion, 2.4
geometric mean, 2.5 two disc estimates, 2.6 reduction; Prop. 4.1, Lemma 4.2 (two constants), Prop. 4.3 (C > 32);
Lemma 5.1 (Nazarov's step), Lemma 5.2 (block form), Prop. 5.3, Prop. 5.4 (C > 16); Lemma 6.1 (Euler), Prop. 6.3;
Lemma 7.1 (stage), Prop. 7.2 (iteration), Remark 7.3; Prop. 8.1, Remarks 8.2 (lacunary), 8.3 (one step), 8.4 (n!).

## Interim findings (to be consolidated)

- Mathematics: every proof re-derived line by line; no gap found so far (details below, to be written).
- Citation: `main.tex` l. 197 cites "\cite[\S2.5, l.~2934--2945]{Na}" for the product prod_j(. - lambda_j). Lines
  2934–2945 of the draft are in the introduction to Chapter 3 (Chapter 3 starts at draft l. 2905; §2.5 is l. 2673–2903).
- Presentation: the paper's own Lemma 2.5 (two estimates in the disc) has the same number as Nazarov's Lemma 2.5, and
  the paper refers to Nazarov's lemma by the bare "Lemma~2.5" at `main.tex` l. 406, 537, 610, 663 (twice), 674, 681,
  685 (twice), while "Lemma~\ref{lem:half}" prints as "Lemma 2.5" at l. 334, 414, 595, 675.
- Hygiene: clean build (3 pdflatex passes in `/tmp/audit2_sos`, no warnings, no overfull boxes, 16 pp.); PDF Author
  "Curated by Paata Ivanisvili"; `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`; the acknowledgment sentence
  equals the mandated sentence verbatim; no other company or AI-lab name in the source or the PDF text; text of the
  committed PDF identical to the rebuilt PDF.
- Numerics: `code_audit2/a1_constants.py` — all numerical constants of the paper pass (output saved).
