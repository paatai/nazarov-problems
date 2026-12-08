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
- **[BG17]/[RV19] content (citation fix C2).** §1.3 says Gaussian interpolation "has been used to compare nodal sets of
  Gaussian fields with nodal sets of fields with independent parts, for example by Beffara and Gayet [BG17] and by Rivera and
  Vanneuville [RV19]". arXiv sources downloaded to /tmp: in arXiv:1605.08605v2 the quasi-independence theorem (Theorem
  `Bakounine`, §4 "Discretized percolation"; = "Theorem 4.3 of [BG]" in RV's account) compares the sign vectors of X and of the
  block-independent Y by spectral truncation, Pinsker's inequality and Gershgorin's theorem (d_TV ≤ C(m+n)^{8/5}η^{1/5}); the
  source contains no interpolation, Slepian, Kahane or Piterbarg (grep). Rivera–Vanneuville (arXiv:1711.05009v3, Proposition
  `p.general_formula`) do use X_t = √t X + √(1−t) Y with block-independent Y ("is an interpolation argument", Piterbarg's
  formula) and call their quasi-independence approach new compared with [BG]. So the sentence is right for [RV19] and wrong
  for [BG17].
- Numerics (evidence only). The three scripts of `code/`, re-run from a /tmp copy (single-threaded), reproduce
  `code/*.out` exactly; run times 2.9 s, 50.7 s, 48.7 s (paper: about 3, 50, 50 s). Table 1 = `gef_sim.out`.
  Independent scripts in `code_audit2/` (coded from the paper's formulas, not from `code/`):
  - `recheck_constants.py` (4 s): Lemma 3.1(a)–(c) worst ratios 0.962/0.658/0.905 on a slightly wider grid (the paper's
    0.959/0.658/0.914 are grid-dependent; (a) tends to 1 as ε → 0, which the analytic proof covers); the intermediate step of
    3.1(c) holds (ratio 0.996); E₁(1) = 0.21938; ε₃ = 0.044930, max ε_ℓe^{ℓ²/2} = 4.0444 on [3,10] (direct 2D lattice sum);
    Lemma 2.6 max ratio 0.690; Lemma 3.5: 8(4/e)³ = 25.491; Lemma 6.1: the three algebraic identities hold exactly (rational
    arithmetic) and the worst coefficients on the parameter region are −0.433, −1.424 and 2.536 (claimed ≤ −0.4, ≤ −1.4, ≤ 3);
    Lemma 4.2(a): exact double sums over 5×5 block arrays are 0.05–0.07 of the bound; V_r/r² for h = (1−|z|²)³₊/12 by an
    independent Fourier–Bessel formula: 0.1388, 0.2005, 0.2324, 0.3190, 0.3613, 0.3726, 0.3926 at r = 2, 2.6, 3, 5, 8, 10, 30
    (= paper); budget of Remark 8.1: (V1)–(V4) hold on a fine grid for all λ ≤ 6.5·10⁻⁵ (so λ₀ = 5.6·10⁻⁵ is a valid,
    slightly conservative choice), η_I(10⁻²⁰) = 0.876, η_I(10⁻²⁵) = 0.0154, η_II(10⁻²⁵) = 1.28·10⁻⁴, C = 3.84·10⁶ with
    λ₀ = 5.6·10⁻⁵, Regime II conditions hold for r ≥ 37.3 (r₀′ = 38 valid), η_I increasing, η_I/λ^{1/8} → 1 and
    η_II/λ^{1/8} → 0. The 3% threshold is **7.0·10⁻²⁵** (η_I(5.6·10⁻²⁵) = 0.0277, first violation at 7.04·10⁻²⁵): the paper's
    "only for |λ| ≤ 5.6·10⁻²⁵" comes from a coarse grid (10^{−k/8}); harmless but "only" is inaccurate (minor fix P3).
  - `decoupling_mc.py` (2 s, 2·10⁶ samples per case): discretized Proposition 4.1 for two blocks of 2 or 3 points with complex
    K (phases matter), positive, negative and mixed exponents, ε ∈ {0.1, 0.3, 0.5, 1}: |D|/bound = 0.203, 0.087, 0.335, 0.062,
    0.002; the paper's worst two-point case gives D = 0.943 ± 0.002 (exact 0.942), ratio 0.476. No violation.
