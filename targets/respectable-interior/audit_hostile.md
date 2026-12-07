# Hostile audit (with literature duty) — respectable-interior (N152 = P045-Q1)

Auditor: hostile auditor. Curated by Paata Ivanisvili. Date 2026-12-07.
Audited version: `constructor_A.md` (first pass, 2026-12-07, 34129 bytes), `NOTE.md` (9364 bytes), `code_A/`.

STATUS: IN PROGRESS (interim notes; verdicts below are provisional until the final section is written).

## Interim notes (line-by-line, in reading order)

### BNP source checks (TeX `data/src/P045/newestlpap.tex`)
- Numbering: `\newtheorem{thm}{Theorem}[section]`, with lem/cor/prop sharing the counter (`classstart.tex` l.151–157).
  Hence §4: Lemma 4.1 = compactness (l.852), Cor 4.2 = maximizing vector (l.858), Lemma 4.3 = $\|H_\Phi\|\le d_\Phi$ (l.865),
  Thm 4.4 = characterization of respectable (l.891), Lemma 4.5 (l.1039), Lemma 4.6 = rank-one lemma (l.1102).
  §5: Lemma 5.1 (l.1176), Lemma 5.2 (l.1247), Lemma 5.3 (l.1316), Thm 5.4 (l.1350). §6: Thm 6.1 (l.1421), Thm 6.2 (l.1466),
  Thm 6.3 (l.1577), Thm 6.4 (l.1600), Cor 6.5 (l.1651), Thm 6.6 (l.1669), Thm 6.7 (l.1748), Thm 6.8 (l.1769).
  All constructor citations point to the right statements.
- Convention: operator norm pointwise (l.141, l.248). Respectable/weird defined only for $\Phi\notin H^p$ (l.929–934).
- Thm 5.4 re-derived independently (see detailed checks below): VALID for every $p\in[2,\infty)$, including $p=2$ via Montel.
