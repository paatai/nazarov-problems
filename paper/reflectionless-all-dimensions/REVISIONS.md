Curated by Paata Ivanisvili

# REVISIONS: paper/reflectionless-all-dimensions

## Version 1.1, final (29 December 2026, 22:04 PT)

Merge of the two independent paper audits (`AUDIT_paper_1.md`, `AUDIT_paper_2.md`; both ACCEPT WITH FIXES, no fatal and no major issue). Every issue of both reports is carried out; table in `STATUS.md`, complete table with the optional items in `CHANGES_merge.md`, difference in `code_audit1/merged_fixes.diff`.

- Mathematics: no theorem, lemma, proposition, corollary, formula or proof step changed. All numbers are the same as in version 1. One sentence on Fubini's theorem in the proof of Lemma 9.4; in Remark 9.6 the number delta depends also on the metric.
- What is known: Sections 1.1, 1.2, 1.3, 1.4, 7.2, 7.4 and 10 (1) name the known cases of the two questions of Jaye and Nazarov, the known positivity for signed measures, the quantitative form of Vihtila's theorem by Jaye, Nazarov and Volberg, the preprint of Chen, Liu and Liu, and Preiss's theorem on uniform measures. Theorem 1.2 is new only for s > 5 if s < d-1.
- Range of the inequality (1.7): d <= 58 (version 1: d <= 57).
- Corrected sentences: abstract (the form is indefinite on signed measures for s > 7, not for s = 7), the meaning of Theorem 1.5, Mecke's theorem.
- Removed: the remark that the constant in Theorem 1.3(b) can be chosen independent of s (no proof in the paper).
- 30 pages (29), 28 references (25).

## Version 1, draft (29 December 2026, 21:03 PT)

First version, 29 pages, `main.tex` md5 cf87ff32ddaf8a6b7f750aca744bbc0c. Sources: `targets/riesz-all-dimensions-3/`, `targets/riesz-all-dimensions/`. This is the text that both auditors read.
