# Hostile audit (with literature duty) — respectable-interior (N152 = P045-Q1)

Auditor: hostile auditor. Curated by Paata Ivanisvili. Date 2026-12-07.
Audited version: `constructor_A.md` (first pass, 2026-12-07, 34129 bytes), `NOTE.md` (9364 bytes), `code_A/`.

STATUS: IN PROGRESS. Line-by-line checks of §§1–7 are done (below); the literature search is done; independent numerics
(`code_audit/`) are running. Final verdict table to be written at the end.

## Interim notes (line-by-line, in reading order)

### BNP source checks (TeX `data/src/P045/newestlpap.tex`)
- Numbering: `\newtheorem{thm}{Theorem}[section]`, with lem/cor/prop sharing the counter (`classstart.tex` l.151–157).
  Hence §4: Lemma 4.1 = compactness (l.852), Cor 4.2 = maximizing vector (l.858), Lemma 4.3 = $\|H_\Phi\|\le d_\Phi$ (l.865),
  Thm 4.4 = characterization of respectable (l.891), Lemma 4.5 (l.1039), Lemma 4.6 = rank-one lemma (l.1102).
  §5: Lemma 5.1 (l.1176), Lemma 5.2 (l.1247), Lemma 5.3 (l.1316), Thm 5.4 (l.1350). §6: Thm 6.1 (l.1421), Thm 6.2 (l.1466),
  Thm 6.3 (l.1577), Thm 6.4 (l.1600), Cor 6.5 (l.1651), Thm 6.6 (l.1669), Thm 6.7 (l.1748), Thm 6.8 (l.1769).
  All constructor citations point to the right statements.
- Convention: operator norm pointwise (l.141, l.248). Respectable/weird defined only for $\Phi\notin H^p$ (l.929–934).
- Thm 5.4 re-derived independently: VALID for every $p\in[2,\infty)$, including $p=2$ via Montel (details in final text).

### Steps verified so far (all VALID unless flagged)
- (2.1), (2.2), branch of $\phi_r'^{\,s}$, Lemma 2.1(i)–(iv), Lemma 2.2, Prop. 2.3(a)–(d) (including $q=\infty$).
- Lemma 3.1, 3.2, 3.3, 3.4 (exact hypotheses match their uses in 3.5, 3.6, 3.7).
- Prop. 3.5 (dual test functions), Prop. 3.6 ($2<p<\infty$), Prop. 3.6′ ($p=2$), Prop. 3.7 ($2<p<\infty$).
- Thm 4.1, Lemma 4.2, Cor. 4.3; Lemma 5.0, Prop. 5.1; Prop. 6.1; Prop. 7.1 (given BNP Thms 6.2(i), 6.4, also checked at $p=2$).
- Minor presentational points found (not errors): NOTE C1 states covariance for every disc automorphism, the proof covers
  $\phi_r$ only; Cor. 4.3(ii)'s nowhere-density justification is garbled; (F1) attainment needs no reflexivity.

### Literature (done)
- Citing works of BNP (OpenAlex W2082204263, `filter=cites:`; 7 hits; Semantic Scholar 6 hits, same set): Condori 2009 (JFA,
  arXiv:0810.3425), Bessonov 2013 (JAT, arXiv:1301.7209), Tan–Qian–Chen 2015, Abakumov–Fedorovskiy 2018 (CRAS),
  Fedorovskiy 2018 (Sb. Math., two language versions), Chiotis–Lykova–Young 2021 (arXiv:2004.06415). Full texts of the
  arXiv ones grepped: none addresses respectable/weird density or interior.
- OpenAlex full-text search: "weird matrix functions"/"weird matrix function": only BNP; "respectable matrix functions": BNP and
  Chiotis–Lykova–Young (summary sentence only).
