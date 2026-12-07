# Revisions — paper/bellman-bump

Response to `AUDIT_paper_1.md` (R1–R3, wording only) and `AUDIT_paper_2.md` (R1). Both audits returned PASS WITH MINOR REVISIONS; Theorem 1.2 /
Corollary 1.4 (blind-derived) passed audit 1's hostile check with no fixes and audit 2's second reading; all statements beyond the verified list were found
VALID. Every edit replaces text inside an existing line, so old and new line numbers agree. Applied by the coordinator (23:02 PT).

| | `main.tex` (md5, lines) | `main.pdf` (md5, pages) |
|---|---|---|
| audited | `f25ab31f1c6de023a23019a10a1a9344`, 632 | `f44b7dcb2530b1770b81d07538325e35`, 13 pp. |
| revised | `44bb4d99dbfbfed8c1022edb41cc20a2`, 632 | `0acd347e63447ee3c46cab827e9f5d75`, 13 pp. |

- Three pdflatex passes: no warnings, no overfull or underfull boxes, no undefined references; `pdftotext main.pdf - | grep -c '??'` = 0; auxiliary files
  removed; metadata unchanged (Author 'Curated by Paata Ivanisvili', Creator/Producer empty); the acknowledgment line is unchanged.

## Audit 1
- **R1 (l. 113, §1.4).** 'as do the cases $\delta_1\ge4c/K$, which are not useful for the argument of [NRV]' → 'as do the range $\delta_1\ge\max\{c,4c/K\}$, which is not
  useful for the argument of [NRV]' (verbatim as specified).
- **R2 (l. 587, after Question 8.2).** 'Such functions would not be useful for the argument of [NRV], but the answer' → 'For $\delta_1\ge c$ such functions would not
  be useful for the argument of [NRV] (for $K>4$ the range $4c/K\le\delta_1<c$ is Question~\ref{q:large}), but the answer' (verbatim; the label exists).
- **R3 (l. 57, §1.1).** 'and the preprint [NRV] proves it for the class of Young functions described in [NRV, Theorem 3.1];' → 'and the unrefereed preprint [NRV]
  gives a proof for the class of Young functions described in [NRV, Theorem 3.1];'.
- Optional O1–O5: not applied in this round (presentational; O5 — that B ≤ u is never used — would be a new statement and needs a separate check).

## Audit 2
- **R1 (l. 271, Remark 3.2(2)).** 'Theorem 1.1 improves this in three respects: …; the condition (b) is not used; and δ₁ < c is replaced by δ₁ < 2c.' → 'Theorem 1.1
  improves this in two respects: …; and δ₁ < c is replaced by δ₁ < 2c. Neither argument uses the condition (b).' (verbatim as specified).
- Optional suggestions: not applied in this round (presentational).
