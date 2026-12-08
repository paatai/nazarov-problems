# Paper audit 1 — paper/flotation-homothety

Auditor: paper auditor 1. Started 2026-12-08 17:06 UTC (system clock). In progress.

Audited version: `main.tex` md5 4e5ed65a249a6401f3552b3717a6ce6a (607 lines), `main.pdf` md5
487fa72627ae46d7a65dc917c5d7dd69 (both checked at the start of the audit). Scratch files: `code_audit1/`.

## Running findings (to be consolidated)

### (7) Build
- Copied `main.tex` alone to `/tmp/audit1_build`; four `pdflatex -interaction=nonstopmode -halt-on-error` passes (pdfTeX 1.40.25,
  TeX Live 2023) with `SOURCE_DATE_EPOCH=1796748884`, `FORCE_SOURCE_DATE=1`. All exit 0.
- Resulting md5 487fa72627ae46d7a65dc917c5d7dd69 = repository `main.pdf` = STATUS.md. 13 pages.
- Final log: no LaTeX/package warnings, no undefined references or citations, no over-/underfull boxes (the only
  case-insensitive "warn" hit is the package banner `infwarerr`). Undefined citations occur only in pass 1, as expected.

### (6) Author line, metadata, acknowledgment
- `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (line 41); PDF running heads and title block show
  "Curated by Paata Ivanisvili" in mixed case. `pdfinfo`: Author "Curated by Paata Ivanisvili"; Title as the paper title
  with "C²"; Subject, Keywords, Creator, Producer empty.
- The acknowledgment (unnumbered subsection, line 550) is verbatim the required line. A whole-word search of `main.tex` and
  of the PDF text for company, lab, product and software-agent names finds only that line (one occurrence each). [Names are
  not repeated in this report, by the writing rule.]

### (3) Quote and [ANRSY] citations (checked against `data/pdf/P144.txt`, journal version)
- §1.1 quote = [ANRSY, p. 94] verbatim (from "The homothety conjecture in R² says" to "and/or λ."); "[5]" there is
  Schütt–Werner 1994 (= [SW2]). Definitions of body, W^±, t(θ), K^D and K^D = ∅ for D ∈ (½, 1): p. 93; K_δ = K^D: p. 94.
  Theorems 1.1 and 1.2: p. 94, quoted verbatim. c(α): p. 101, as printed. μ_k(α) and the quasi-differential of
  F_α(ρ) = cos α ρ − ρ_δ: p. 103, as printed (also μ_2 ≡ 0 there).

### (5) Radon 1916 — conflict resolved
- zbMATH API (queried 2026-12-08), JFM 46.1114.08: Radon, J., "Über eine besondere Art ebener konvexer Kurven.",
  Leipz. Ber. 68, 123–128 (1916); review signed Blaschke (polarity in a circle composed with a right-angle rotation; the
  closed convex curves invariant under it; conjugate diameters as for the ellipse).
- JFM pagination of the same volume: Blaschke, "Eine kennzeichnende Eigenschaft des Ellipsoids und eine
  Funktionalgleichung auf der Kugel", Leipz. Ber. 68, **129–136** (1916), JFM 46.1111.01 — immediately after Radon's
  123–128. So the page range 131–134 (as cited by [Za]) is impossible, and 23–28 (as cited by [MS], and copied e.g. by
  Alonso, J. Inequal. Appl. 2011) is a dropped leading "1".
- The record of the publisher's successor (virtual archive of the Saxon Academy of Sciences in Leipzig; the page itself
  answered 503 at audit time, its record text was read in a search-engine extract): "Radon, Johann: Über eine besondere
  Art ebener konvexer Kurven. In: … Berichte über die Verhandlungen der Königlich-Sächsischen Gesellschaft der
  Wissenschaften zu Leipzig, Mathematisch-Physische Klasse (Bd. 68), S. 123–128", session of 19 June 1916.
- Conclusion: the paper's [Ra] entry (title with "konvexer", 68 (1916), 123–128, JFM 46.1114.08) is correct.

### (4)/(5) Credits and the other sources (third-party texts read in /tmp only)
- [Za] arXiv:2507.11850v1 (source compiled in /tmp to read the printed numbers; equations, figures and tables share the
  theorem counter, so source counting is unreliable). Title matches. §3.3 = "Limiting cases for centrally symmetric
  body": "It is not difficult to see that lim d_H(ε⁻¹F_δ(K), I*K) = 0, where δ := ½vol_n(K) − ε, and I*K := (IK)* is the
  polar of the intersection body", with a short argument; F_δ(K) has cut-off volume δ (density δ/vol_n(K)). So "showed"
  and the paper's description in §1.5 are fair. Theorem 4.17 (printed number): symmetric K ⊂ R², C² boundary,
  δ* = ½vol₂(K), Γ_{δ*}(K) (the curve of buoyancy) homothetic to I*K ⟹ ellipse — as in §1.5. Remark after Theorem 4.19
  (printed number): homothetic to I*K ⟺ [BP, Problem 5] ⟺ boundary is a Radon curve; "the answer to the limiting case of
  Question 1 is negative" — as in §1.2, §1.5, Remark 2.8(i). Credit for the Proposition 2.6-type limit: given (§1.2, §1.5).
- [MR]: credited for Proposition 2.3 (title of the proposition, sentence after the proof, §1.5).
- [BMT]: Crossref (10.1007/s00605-019-01291-9): "A new geometric view on Sturm–Liouville eigenvalue problems", Monatsh.
  Math. 190 (2019), no. 2, 213–236, authors Balestro, Martini, Teixeira — matches the entry; arXiv:1809.02975v1 title
  "…viewpoint…" (2018) — matches. In the source `\newtheorem{teo}{Theorem}` + `\numberwithin{teo}{section}`; §5 = "An
  approach to Hill's equation" has Theorems 5.1–5.5. Thm 5.4: Radon ⟺ ∃g with u'(t) = u(t + g(t)) for all solutions; its
  proof ("since the unit circle and unit anti-circle coincide") gives g = m. Thm 5.5: Radon ⟺ m(t) + m(t + m(t)) constant,
  the constant being l(∂B_a)/2 (half the period). BMT's Hill coefficient ω(φ, φ') with φ = ψ', ω(ψ, ψ') = 1, is
  det(X', X'') = k in the paper's notation. Remark 4.3's reading is correct; the paper proves the identity itself
  (Lemma 4.2(iv) and the computation in Remark 4.3), so the citation is credit only, worded "follows in one line …; we did
  not find it stated explicitly" — appropriate.
- [MS] (arXiv source): §"Radon curves": "Radon constructed norms for which normality is symmetric and proved that his
  construction gives all such norms. … Later Birkhoff and Day [= Day 1947] also gave constructions. These constructions
  are all formulated in terms of polarity and a 90° rotation" — supports Remark 2.8(iii). Examples: ellipses, regular
  (4n+2)-gons, and ‖(α,β)‖_{p,q} = ℓ_p if αβ ≥ 0, ℓ_q if αβ ≤ 0, 1 < p, q < ∞, 1/p + 1/q = 1 — supports §6.5 (quadrant
  convention as printed). Journal data of the entry agree with what is known for this paper (Aequationes Math. 72 (2006)).
- [FRSY] arXiv:2610.10229v1 (source compiled in /tmp): authors Alexander Fish, Dmitry Ryabogin, Wen Rui Sun, Vladyslav
  Yaskin; title matches. Thm 5.1: K ⊂ Rⁿ, n ≥ 3, origin-symmetric, infinitely smooth, K_δ homothetic to K for every
  δ ∈ (δ₀, vol_n(K)/2) ⟹ ellipsoid. Thm 5.2: K ⊂ R² convex, 0 ∈ int K, K_δ = λ(δ)K for every δ in a non-empty open
  interval ⟹ ellipse; its proof uses "the Dupin property of the floating body" (point of contact = chord midpoint). All
  as in §1.1, §1.5 and Remark 2.5. The comparison "not comparable" in §1.5 is correct.
- [RMS]: repository record (Concordia, eprint 997132): authors Joao Rodriguez Marcondes and Alina Stancu; title "On
  Certain Infinitesimal Homothetic Conditions in Affine Geometry"; date 11 February 2026; "(Unpublished)"; "Refereed:
  No". The §1.5 quote is verbatim from the abstract. I also read the public draft PDF (in /tmp only): it concerns the
  small-δ regime ("Floating bodies and Surfaces of Centers in Small Regime") and states that the conjecture remains open
  for centrally symmetric bodies; no overlap with the D → ½ results. Residual risk from "abstract only": none found.
- [Iv]: title identical to `paper/flotation-continuum/main.tex` (status FINAL); author line "Curated by Paata
  Ivanisvili". The description in §1.1 (for each admissible symmetry order l = 4k+1 ≥ 5 a continuous curve of pairwise
  affinely non-equivalent bodies, not origin-symmetric) matches the companion's Theorem 1.1 (ii)–(iv).
- [BP], [Day], [BL], [SW1], [SW2], [St], [WY]: standard data, consistent with the references of [ANRSY] (for [BL],
  [SW1], [SW2]) and of [Za]/[MS] (for [BP], [Day]); the [SW2]/[St]/[WY] sentence is the companion's (audited) wording.

### Text fixes found so far
- §6.4 cites `code/test_radon.out`; the folder contains `code/test_radon_output.txt` (renamed by the coordinator, STATUS.md
  last line). Required fix (text).
