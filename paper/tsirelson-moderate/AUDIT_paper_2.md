# Paper audit 2 — paper/tsirelson-moderate (problem N077)

**Status: IN PROGRESS** (verdict to be filled in at the end).

Auditor: paper auditor 2 (independent; `AUDIT_paper_1.md` not read). Audited files: `main.tex`
(md5 95df8691764b3d7009eb172f78ea3391), `main.pdf` (md5 dc55966ac9000f17dbb60816587a8fa0), `STATUS.md`.

## Log
- Read `targets/ROLES.md`, `main.tex` in full (as a referee, from the paper alone), `STATUS.md`.
- Hygiene: md5 of `main.tex`/`main.pdf` = STATUS values. pdfinfo: Author "Curated by Paata Ivanisvili", Creator/Producer
  empty, 15 pages. `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`. Acknowledgment exactly "This work was done with an AI assistant
  Bot and an AI assistant agents." Grep for company/AI-lab names over tex, STATUS, code, PDF text: only the acknowledgment.
  Clean build in `/tmp/audit2_build` (3 passes of pdflatex): exit 0, no warnings, no undefined references, no over/underfull
  boxes; `pdftotext` of the rebuilt PDF is identical to that of the committed PDF.
- ICM quote vs `data/src/P067/ICM2010-final.tex` lines 544–567: verbatim (macros `\mathbb P`→`\Prob`, `\cite{Tsirel}`→
  `\cite{Ts08}`, `\eqref{eq:var1}`→`\eqref{eq:variance}`); Theorem 1.4 (theorem counter within sections, 4th theorem of §1),
  §1.4.4, eq. (1.1) = `eq:var1` (no shared-counter environment before it), [Tsirel] = arXiv:0801.1050v1. In the arXiv v1 PDF
  (downloaded to /tmp) "Here is a recent result of Tsirelson [52]:" is the last line of **page 8**; Theorem 1.4 and the
  question are on page 9. So "the passage from page 9" is slightly inaccurate (minor fix C1).
- Companion `paper/gef-deviations/main.tex` (compiled in /tmp for numbers): Lemma 2.1 (lem:gef), 2.2 (lem:identity), 2.4
  (lem:phi), 3.1 (lem:jensen), 3.2 (lem:density), 3.4(a) (lem:gram), 4.3(c) (lem:onepoint, Kolmogorov–Rozanov incl. circular
  case), Theorem 1.1(a)–(c), Corollary 1.4 (K > 8σ‖Δh‖/A₊), Remark 3.8 (bound −c′t²/log(er/t) for r ≥ r₂, 1 ≤ t ≤ r),
  Problems 7.1 (rate function), 7.2 (Small κ), 7.3 (Macroscopic and larger deviations), 7.4 (The intermediate range): all as
  cited. Title of the companion as in [Iva26].
- [NS11] Lemma 2.2 = `lemma_covar` in `data/src/P064/main.tex` (title "Fluctuations in random complex zeroes: Asymptotic
  normality revisited"; theorem counter within sections, Lemma 2.1 = `lem_expansion` precedes it, nothing else in §2 before it):
  E(log|ζ₁| − c₀)(log|ζ₂| − c₀) = ¼Σρ^{2α}/α², c₀ = −γ/2. As cited.
- Tsirelson sources downloaded to /tmp (arXiv e-prints): [Ts19] §1: (1.5) is the linear response formula for
  n(r,h) − E n(r,h) under λ log²r → 0 with limit (σ²/2)‖Δh‖²; footnote "There, however, n(r,h) is written, mistakenly, instead
  of n(r,h) − E n(r,h)" (about [NS-ICM, Th. 1.4]); "Detailed ... proofs are available now"; splittability of
  log|F| − ½|z|² + ½γ is Theorem 5.25 (§5.4), sufficient conditions in §4 ("Dimension two: basics"), §5 ("Dimension two:
  more"); applies [IV, Theorem 1.5 and Corollary 1.6], IV = arXiv:1810.05673; reference [2008] = arXiv:0801.1050 ("published in
  [2008, Introduction] without the value of σ, and with rather sketchy proofs" — so "announced" is fair). [Ts18] §1: Theorem 1.5
  (linear response for splittable stationary fields on ℝ^d under λ log^d r → 0) and Corollary 1.6 (moderate deviations under
  (c log^d r)²/r^d → 0); numbers 1.5, 1.6 confirmed (shared counter after Definitions 1.1–1.4). [Ts16] `sect1.tex` l. 104–107:
  "The condition (c log r)²/r → 0 leaves a small gap between Corollary 3 and large deviations (c²/r = const)". All as cited.
- arXiv API: titles/authors/dates of 1605.08605, 1711.05009, math/0210090 (Israel J. Math. 144 (2004) 125–149), 1003.4237
  (Proc. ICM 2010 Vol. III, 1450–1484, Hindustan Book Agency), 1003.4251 (IMRN 2011 no. 24, 5720–5759), 0801.1050, 1612.08396,
  1706.00991, 1711.05247, 1810.05673, 1909.03238: all agree with the bibliography.
- Crossref: [BG17] Publ. Math. IHÉS 126 (2017) 131–176, doi 10.1007/s10240-017-0093-0; [RV19] AIHP Probab. Stat. 55 (2019) no. 3,
  1679–1711, doi 10.1214/18-AIHP931; [Ka86] Israel J. Math. 55 (1986) no. 1, 109–110, doi 10.1007/BF02772698; [Cu42] Ann. Math.
  Statist. 13 (1942) no. 4, 430–433, doi 10.1214/aoms/1177731541; [KR60] Theory Probab. Appl. 5 (1960) no. 2, 204–208, doi
  10.1137/1105018; [FH99] J. Phys. A 32 (1999) no. 16, 2961–2981, doi 10.1088/0305-4470/32/16/006; [NS11] doi
  10.1093/imrn/rnr007; [ST04] doi 10.1007/BF02984409. All agree with the bibliography. (The bibliography gives no DOIs; this is
  consistent with the amsart style of the companion and is not required.)
