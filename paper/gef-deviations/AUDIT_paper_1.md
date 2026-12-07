# Paper audit 1 — paper/gef-deviations (independent; started 2026-12-07 18:28 UTC)

STATUS: IN PROGRESS (skeleton saved 18:40 UTC).

Version audited: `main.tex` md5 55084d3c5b3480d07de07b2d683b2145 (75728 bytes), `main.pdf` md5 867caaaad9739cf68d9c5c3f144b6e00
(as recorded in `STATUS.md`; to be rechecked). Sources read: `targets/ROLES.md`, `targets/gef-deviations/{AUDIT,NOTE,constructor_A,
audit_hostile,blind_reconstruction,blind_statements}.md`, `paper/gef-deviations/STATUS.md`, `main.tex` (in full).

## Duty 1 — statements versus the verified list; proofs line by line
(in progress)

## Duty 2 — "Statements beyond the verified list"
(in progress)

## Duty 3 — citations and bibliographic data

### 3a. Bibliographic data (all 18 items; sources: Crossref API, zbMATH Open API, arXiv API/e-prints, Seip's own bibliography)
The six items the writer did not check:
| Item | Paper | Independent check | Verdict |
|---|---|---|---|
| [GN18] | Constr. Approx. 48 (2018), 101–136; arXiv:1810.03268 | Crossref DOI 10.1007/s00365-018-9418-6: vol. 48, no. 1, pp. 101–136, 2018; zbMATH 1409.60079 idem; arXiv:1810.03268 e-print is this paper (file `const_approx_v2_2.tex`, same title) | correct |
| [GN19] | Comm. Pure Appl. Math. 72 (2019), 3–62; arXiv:1609.00084 | Crossref DOI 10.1002/cpa.21800: vol. 72, no. 1, pp. 3–62; zbMATH 1417.30002: 72, No. 1, 3–62 (2019); arXiv title matches | correct |
| [Se92b] | Bull. Amer. Math. Soc. (N.S.) 26 (1992), 322–328; arXiv:math/9204238 | header of the arXiv TeX ("publ: Bull. Amer. Math. Soc. (N.S.) 26(1992) no. 2, pp: 322-328"); Crossref DOI 10.1090/s0273-0979-1992-00290-2; zbMATH 0808.30019 | correct |
| [KR60] | Theory Probab. Appl. 5 (1960), 204–208 | Crossref DOI 10.1137/1105018: vol. 5, no. 2, pp. 204–208, 1960; zbMATH 0106.12005 | correct |
| [La67] | Acta Math. 117 (1967), 37–52 | Crossref DOI 10.1007/BF02395039: vol. 117, pp. 37–52, 1967; also Seip's bibliography [la] | correct |
| [NS10] | Proc. ICM (Hyderabad, 2010), Vol. III, Hindustan Book Agency, New Delhi, 2010, 1450–1484; arXiv:1003.4237 | arXiv journal-ref: "Proceedings of the International Congress of Mathematicians. Volume III, 1450-1484, Hindustan Book Agency, New Delhi, 2010"; zbMATH 1296.30005 (Vol. III, 1450–1484; co-published by World Scientific, zbMATH year 2011) | correct |

The other twelve items, rechecked in zbMATH/Crossref: [FH99] J. Phys. A 32 (1999), no. 16, 2961–2981; [HKPV09] Univ. Lecture Ser. 51,
AMS 2009; [Kri06] J. Stat. Phys. 124 (2006), [no. 6,] 1399–1423 (arXiv:math/0510588, title matches); [NSV08] Comm. Math. Phys. 284
(2008), [no. 3,] 833–865 (arXiv:0707.3863, title matches); [Nis10] IMRN 2010, no. 15, 2925–2946; [Se92a] J. Reine Angew. Math. 429
(1992), 91–106; [SW92] ibid. 107–113 (zbMATH 0745.46033 gives 107–113; Crossref gives 107–114, evidently counting a trailing page; the
paper's 107–113 is the printed range); [So00] Math. Res. Lett. 7 (2000), no. 4, 371–381 (arXiv:math/0007030); [ST04] Israel J. Math. 144
(2004), 125–149; [ST05] ibid. 147 (2005), 371–379; [Ts08] arXiv:0801.1050 and [Ts19] arXiv:1909.03238 (titles match the e-prints).
**All bibliographic data are correct.** (Optional: issue numbers could be added for [GN18] no. 1, [GN19] no. 1, [Se92b] no. 2,
[KR60] no. 2, [Kri06] no. 6, [NSV08] no. 3; not required.)

### 3b. Cited statements (sources downloaded to `/tmp/audit1_src`; the survey TeX is `data/src/P067/ICM2010-final.tex`)
- **[NS10]** The quotation in §1.1 is verbatim (TeX l. 566–570). Theorem T is the survey's Theorem 1.4 (l. 546–565) word for word, with
  n̄ for n; σ² = ζ(3)/(16π). Numbering checked: §1 "Linear statistics" is the first section, theorems are numbered within sections
  (Thm 1.1 variance, 1.2 normality, 1.3 JLM, 1.4 Tsirelson), the subsubsection is §1.4.4, and `eq:var1` is equation (1.1) (no earlier
  numbered display in §1). (1.1) is stated for h ∈ C²₀ and attributed there to Forrester–Honner, as the paper says. The JLM law is
  Theorem 1.3; the case α = 2 (hole probability) is attributed to Sodin–Tsirelson III. The survey cites [Ts08] = arXiv:0801.1050v1 as
  "Tsirel". All correct.
- **[Ts19]** `sect1.tex`: (1.5) is lim_{r→∞, λ→0, λ log²r→0} (r²λ²)⁻¹ log E exp λr²(n − En) = (σ²/2)‖Δh‖²; (1.6) is
  lim_{r→∞, c→∞, c log²r/r→0} c⁻² log P{n − En ≥ cσ‖Δh‖/r} = −1/2; footnote: in [NS10, Th. 1.4] "n(r,h) is written, mistakenly,
  instead of n(r,h) − E n(r,h)"; "Detailed ... proofs are available now"; asymptotic normality stated in §1. The paper's §1.3 and §1.1
  restate these exactly. Correct.
- **[So00]** Theorem 3 (TeX l. 423–434): for φ ∈ C₀^∞(G), P(|∫φ(dn − E dn)| ≥ λ) ≤ 3e^{−2πλ/‖Δφ‖_{L¹}} for every λ > 0; the
  standing assumptions (independent complex Gaussian ω_j with mean 0 and E|ω_j|² = 1, Σ|ψ_j|² locally uniformly convergent) are as the
  paper says. The scaling remark ‖Δ(h(·/r))‖₁ = ‖Δh‖₁ and the restriction h ∈ C₀^∞ are correct.
- **[GN19]** arXiv TeX (theorems have their own counter): Theorem 3 = conditional deviation bound on the hole event, Theorem 6 =
  P{n(r) = ⌊pr²⌋} = exp(−Z_p r⁴ + O(r² log² r)) for p ∈ [0,∞)∖{1}, with the remark "Z₀ = e²/4 ... follows from the results in
  [Nishry]", Theorem 8 = bound conditional on F(p;r) = {n(r) ≤ pr²}, p ∈ [0,1), or M(p;r) = {n(r) ≥ pr²}, p > 1, of the form
  exp(−C_p λ²/𝔇(φ) + C_φ r² log² r) with 𝔇(φ) = ‖∇φ‖²_{L²}, for λ ∈ (0, C′r²), r large, φ ∈ C²₀, n(φ;r) = Σφ(z/r). The paper's
  paraphrase (including "do not cover p = 1" and "non-trivial only for λ ≫ r log r") is correct.
- **[Nis10]** The constant e²/4 (not the survey's 3e²/4) is confirmed by the [GN19] TeX (l. 2656 and the remark after Theorem 6).
- **[Kri06]** arXiv TeX: Theorem 3 (`thm:verylarge`; counter: Thm 1 planar, Thm 2 hyperbolic, Thm 3, Thm 4 moderate): "Fix α > 2. Then
  P[n(r) ≥ r² + γr^α] = exp(−(α/2 − 1)γ² r^{2α} log r (1 + o(1)))"; n(r) counts zeros of the planar GAF Σ a_n zⁿ/√(n!) in D(0,r).
  The paper's statement (§1.3 and Remark 5.1) is exact. Krishnapur's introduction also confirms the Sodin–Tsirelson two-sided bound
  at α = 2.
- **[Se92b]/[Se92a]/[SW92]/[La67]** Seip's announcement: dμ_α = (α/π)e^{−α|z|²}dxdy; F²_α; kernel e^{αz̄ζ}; definition of a set of
  interpolation (every ℓ² sequence is e^{−α|z_j|²/2}f(z_j)); uniformly discrete = inf_{j≠k}|z_j − z_k| > 0; D⁺ via a fixed compact I
  of measure 1 with null boundary, "proved by Landau that these limits are independent of I"; Theorem 1.2 = the paper's Theorem 3.3
  verbatim; "the sufficiency part of the theorems were obtained in collaboration with Wallstén [19]", and §3 "The sufficiency parts
  ... Details can be found in [19]", where [19] = Seip–Wallstén, Part II, and the necessity details are in Part I ([se3]). So the
  attribution in the heading of Theorem 3.3 and the sentence "the sufficiency part ... is due to Seip and Wallstén" are correct.
  Remark 2 there (the von Neumann lattice √(π/α)ℤ² is critical) agrees with the use L² > π.
- **[KR60]** (not downloadable here): the paper uses the standard Kolmogorov–Rozanov theorem (the maximal correlation of σ-fields
  generated by jointly Gaussian families equals the maximal linear correlation), in its finite-dimensional form, with Gebelein credited
  for scalars; the circular-case value ϱ_max = |c|/√(αβ) is proved in the paper (checked under Duty 1). Statement standard and correct.
- **[HKPV09], [ST04], [FH99], [NSV08], [ST05], [GN18]** are cited only for standard facts or as general references (discreteness and
  invariance of 𝒵; asymptotic normality; the variance; the JLM law; the α = 2 case; a survey); no theorem numbers are attached to
  HKPV, as `STATUS.md` says. These uses are correct.
**All cited statements are correct, with correct theorem numbers and hypotheses.**

## Duty 4 — novelty
(in progress)

## Duty 5 — numerics
Reran both scripts on a copy in `/tmp/audit1_code` (all library thread counts = 1; Python 3, NumPy 2.5.5, SciPy 1.18.1, mpmath 1.3.0).
- `check_constants.py`: 0.6 s, exit 0, **31 `[ok]` lines, 0 failures**; output byte-identical to `code/check_constants.txt`.
- `gram_eigs.py`: 10.8 s; output byte-identical to `code/gram_eigs.txt`.
- Table 1 agrees with the script output after rounding to two significant digits in every cell (all 49 cells and the 1 − ε_L column
  checked); the values at L² = 3 and n = 30, 40 are −5.3·10⁻¹⁶ and −2.1·10⁻¹⁵, correctly printed as "< 10⁻¹⁴". The text of §6 (limit
  ≈ 0.032 at L² = 3.17 against 1 − ε_L = 0.0022; local exponent 1.94 at L² = π; shift check to 14 digits) matches the output.
- The labels in `check_constants.py` follow the paper's numbering (Lemma 2.4, Lemma 3.4(a), Cor. 3.6, Cor. 3.7, Remark 3.8, §4.1,
  Lemmas 4.1, 4.3, Prop. 4.4, Cor. 4.5, Prop. 4.8, Cor. 4.9). The two "Section 7" lines are consistency checks (Gaussian rate between
  the two bounds of Theorem 1.1); §7 does not state them, which is harmless.
- Independent recomputation: `code_audit1/check_audit1.py` (output `code_audit1/check_audit1.txt`; single-threaded, 7 s, exit 0,
  all checks ok) uses other methods than `code/`: ε_L as a direct sum over ℤ² (agrees with ϑ² − 1: ε_L = 0.997772 at L² = 3.17,
  ε₃ = 0.044930, ε_L = 1 at L² = 3.1662866, sup_{a≥4.5} ε e^{a} = 4.04444 ≤ 4.05); E log|b + ζ| and Var log|b + ζ| by radial
  quadrature with the Bessel kernel instead of Jensen's formula (agreement with −γ/2 + Ein(|b|²)/2 to 10⁻¹²; largest variance π²/24 at
  b = 0, far below 2); exact Poisson tails (via incomplete gamma functions) for (P1), (P2) on a grid of (ρ², s); every decimal
  constant of Cor. 3.7, Remark 3.8, Prop. 4.4, Cor. 4.5, Prop. 4.8, Cor. 4.9, Remark 1.5 (π/3.17 = 0.99104); and my own Gram-matrix
  code (λ_min = 5.18·10⁻², 3.32·10⁻², 3.24·10⁻² at L² = 3.17, n = 12, 24, 40; exponent 1.942 at L² = π; translation invariance
  to 3·10⁻¹⁴). It also computes two numbers used under Duty 7: the Gershgorin threshold for the **hexagonal** lattice is covolume
  3.15534 < 3.16629, and L(κ)²/log(1/κ) → 4 (5.44, 4.43, 4.09 at κ = 10⁻³, 10⁻¹⁰, 10⁻⁵⁰ with R₀ = G = 1).
- The paper says (§6) that no proof depends on the numerics; this is true (checked under Duty 1: every constant used in a proof is
  also proved by hand in the text).

## Duty 6 — build, metadata, author line, names
- Scratch build (`/tmp/audit1_build`, three `pdflatex` passes): exit 0 each time; `main.log` has **no** LaTeX/package warnings, no
  undefined references or citations, no overfull or underfull boxes, no "rerun" request. 16 pages.
- The committed `main.pdf` matches the source: `pdftotext -layout` of the committed PDF and of my fresh build are identical; the two
  files have the same size (504077 bytes) and differ in 64 bytes (creation dates and the document ID). md5 sums agree with `STATUS.md`.
- Metadata (`pdfinfo` of the committed PDF): Title = the paper title; **Author "Curated by Paata Ivanisvili"; Creator and Producer
  empty**. Author line in the source: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, `pdfauthor={Curated by Paata Ivanisvili}`;
  no affiliation, address or e-mail.
- The line "This work was done with Grok Bot and Cursor agents." is the only sentence of the (unnumbered) Acknowledgments subsection
  and is directly followed by the bibliography (checked in the source, l. 750–753, and in the PDF text, p. 15).
- Name scan of `paper/gef-deviations/` (main.tex, the PDF text, STATUS.md, code/): no other company, lab, product or agent name in
  the paper or its notes. (The scripts in `code/` set the usual thread-count environment variables of the numerical libraries, a
  technical identifier used the same way across the repository; not a finding.)

## Duty 7 — writing
(in progress)

## Verdict
(pending)
