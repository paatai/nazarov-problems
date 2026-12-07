# Paper audit 2 (independent) — paper/gef-deviations

STATUS: IN PROGRESS (started 2026-12-07 18:30 UTC; last save 18:58 UTC).

Paper audited: `main.tex` (md5 55084d3c5b3480d07de07b2d683b2145) / `main.pdf` (md5 867caaaad9739cf68d9c5c3f144b6e00), 16 pp.,
"Large and huge deviations of smooth linear statistics of zeros of the Gaussian entire function", with `STATUS.md` and `code/`.
Sources: `targets/gef-deviations/` (`NOTE.md`, `constructor_A.md`, `audit_hostile.md`, `blind_reconstruction.md`, `AUDIT.md`).
`AUDIT_paper_1.md` was not read.

## Duty 6 — Build, PDF, metadata, names (DONE)
- Scratch copy `/tmp/audit2_build`, three `pdflatex -interaction=nonstopmode` passes: exit code 0 each time; `main.log` contains
  no warning, no undefined reference or citation, no overfull or underfull box (the only match of "warning" is the package
  `infwarerr` banner). 16 pages.
- Committed PDF versus my rebuild: same size (504077 bytes); `pdftotext -layout` outputs are identical; the files differ in 68 bytes,
  all inside `/CreationDate`, `/ModDate` and the trailer `/ID`. So the committed PDF matches the source.
- `pdfinfo`: Title as in the paper; Author "Curated by Paata Ivanisvili"; Creator and Producer empty. `\author{\NoCaseChange{Curated
  by Paata Ivanisvili}}`, no affiliation, address or e-mail.
- The line "This work was done with Grok Bot and Cursor agents." is the last line before `\begin{thebibliography}` (under
  `\subsection*{Acknowledgments}`, the convention of the other papers in `paper/`). A case-insensitive search of `main.tex`,
  `STATUS.md`, `code/*` and the PDF text for company, lab, product and agent names finds nothing else (`STATUS.md` line 28 only
  mentions that the required line exists).

## Duty 5 — Numerics (DONE)
- `code/check_constants.py` (0.6 s) and `code/gram_eigs.py` (12 s), rerun single-threaded in `/tmp/audit2_code`: both outputs are
  byte-identical to the committed `check_constants.txt` and `gram_eigs.txt`; 31/31 checks pass.
- Every entry of Table 1 (7 rows × 7 columns, including the column 1 − ε_L) agrees with `gram_eigs.txt` after rounding to two
  significant digits; the entries "< 10^{-14}" correspond to computed values −5.3e−16 and −2.1e−15 (rounding level). The §6
  text agrees with the output: local exponent 1.942 between n = 30 and 40 at L² = π; limit ≈ 0.032 at L² = 3.17 versus
  1 − ε_L = 0.0022; shift check equal to 14 digits (0.16736382268218 twice).
- Constants quoted in the proofs and checked by hand in this audit (independently of the script): ε_L at 3.17, the hand bound
  1.41344² − 1 < 0.9979, 4.0445, ε₃ ≤ 0.045, 2/(1 − 0.045) ≤ 2.1, π²/24 ≤ 0.42, 0.7498 ≤ 0.75, 144/4.05 ≥ 35.5 and
  10.4·3.36 = 34.944, 2log(144/1.68²) = 7.86 < 9, 27/8, 2√2.125 = 2.9155, (3/2)log2 + γ/2 = 1.3283, log2 + γ/2 = 0.9818,
  0.99·4π = 12.44, e^{−9/8} = 0.325, 4√2 ≤ 6, 2.68 + log2 = 3.373, 64π/9 = 22.34, π⁴e^{0.2}/24 = 4.957, f(0.1) = 0.09878,
  min f′ = 0.961, 8/0.98779² = 8.199. All correct.

## Duty 3 — Citations and bibliographic data (DONE; sources in /tmp/audit2_src only)
Statements checked in the sources' TeX:
- [NS10] (`data/src/P067/ICM2010-final.tex`): the quoted passage (lines 566–570) is verbatim; Theorem T is the survey's
  Theorem 1.4 (theorem counter: variance 1.1, normality 1.2, JLM 1.3, Tsirelson 1.4) with σ² = ζ(3)/(16π); the variance formula is
  the survey's (1.1) (equations are numbered within sections and `eq:var1` is the first equation of §1); JLM law = Theorem 1.3;
  α = 2 attributed to Sodin–Tsirelson III. Minor: between Theorem 1.4 and the quoted passage the survey has two short paragraphs,
  so "Right after the theorem" (§1.1) is slightly inaccurate (see O-list).
- [Ts19] (arXiv:1909.03238, `sect1.tex`): (1.5) and (1.6) with the limits exactly as restated in §1.3; real compactly supported
  C² h; σ = (1/4)√(ζ(3)/π); footnote "n(r,h) is written, mistakenly, instead of n(r,h) − E n(r,h)". Correct.
- [Ts08] = arXiv:0801.1050 = the survey's `\cite{Tsirel}`. Correct.
- [So00] (arXiv:math/0007030): Theorem 3, φ ∈ C₀^∞(G), bound 3e^{−2πλ/‖Δφ‖_{L¹}}, two-sided; standing assumptions (independent
  complex Gaussian ω_j with mean 0 and variance 1; Σ|ψ_j|² locally uniformly convergent). The paper restricts the consequence to
  h ∈ C₀^∞, as required. Correct.
- [GN19] (arXiv:1609.00084): `thm` counter not shared; Theorem 3 (hole event, numerical constant C), Theorem 6
  (P{n(r) = ⌊pr²⌋} = exp(−Z_p r⁴ + O(r² log² r)), p ∈ [0,∞) \ {1}), Theorem 8 (F(p;r) = {n(r) ≤ pr²}, p ∈ [0,1);
  M(p;r) = {n(r) ≥ pr²}, p > 1; λ ∈ (0, C′r²), r large). Correct as described in §1.3.
- [Nis10]: the GN19 TeX (line 2656, bibitem [Nis10] = IMRN 2010, no. 15, 2925–2946) states log P{n(r) = 0} = −(e²/4)r⁴ + o(r⁴).
  The paper's e²/4 and attribution are correct (the survey's 3e²/4 is not used).
- [Kri06] (arXiv:math/0510588): the theorem counter is shared but no lemma precedes; `thm:verylarge` is Theorem 3:
  "Fix α > 2. Then P[n(r) ≥ r² + γr^α] = e^{−(α/2−1)γ²r^{2α} log r (1+o(1))}". Correct as used in §1.3 and Remark 5.1.
- [Se92b] (arXiv:math/9204238): normalization dμ_α = (α/π)e^{−α|z|²}dxdy; definition of a set of interpolation; D⁺ with a compact
  I of measure 1 and null boundary, independence of I attributed to Landau; Theorem 1.2 exactly as Theorem 3.3; "the sufficiency
  part of the theorems were obtained in collaboration with Wallstén [19]". Correct. (One small inconsistency in the paper's use of
  the definition, see R-list: the proof of Lemma 3.4(b) counts points in the half-open square [0,ρ)², which is not compact.)
Bibliographic data (Crossref API, zbMATH Open API, and the bibliographies of the source TeX files):
- [GN18] Constr. Approx. 48 (2018), no. 1, 101–136, DOI 10.1007/s00365-018-9418-6; arXiv:1810.03268 is this paper (title in TeX).
  Confirmed.
- [GN19] Comm. Pure Appl. Math. 72 (2019), no. 1, 3–62, DOI 10.1002/cpa.21800. Confirmed.
- [Se92b] Bull. Amer. Math. Soc. (N.S.) 26 (1992), no. 2, 322–328, DOI 10.1090/S0273-0979-1992-00290-2 (also zbMATH 0808.30019).
  Confirmed.
- [KR60] Theory Probab. Appl. 5 (1960), no. 2, 204–208, DOI 10.1137/1105018. Confirmed.
- [La67] Acta Math. 117 (1967), 37–52, DOI 10.1007/BF02395039 (also in Seip's bibliography). Confirmed.
- [NS10] zbMATH 1296.30005: Proceedings of the ICM 2010, Hyderabad, Vol. III: Invited lectures, 1450–1484; publishers World
  Scientific (Hackensack) and Hindustan Book Agency (New Delhi); zbMATH dates the joint edition 2011, Crossref's World Scientific
  DOI 10.1142/9789814324359_0106 has print date 2011. Volume and pages confirmed; "Hindustan Book Agency, New Delhi, 2010" is the
  usual form for the New Delhi edition and is acceptable.
- Also re-confirmed: [Se92a] Crelle 429 (1992), 91–106; [SW92] Crelle 429 (1992), 107–113 (zbMATH 0745.46033; Crossref lists
  107–114, presumably counting a final page; zbMATH's 107–113 agrees with the paper); [Kri06] J. Stat. Phys. 124 (2006), no. 6,
  1399–1423; [NSV08] CMP 284 (2008), no. 3, 833–865; [FH99] J. Phys. A 32 (1999), no. 16, 2961–2981; [Nis10] IMRN 2010,
  no. 15, 2925–2946; [ST05] Israel J. Math. 147 (2005), 371–379; [So00] Math. Res. Lett. 7 (2000), no. 4, 371–381.
- Nothing could not be confirmed.

(Duties 1, 2, 4, 7 follow.)
