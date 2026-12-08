# Paper audit 1 — `paper/wat-conjecture/main.tex` (12 pp.)

STATUS: IN PROGRESS (paper auditor 1, 2026-12-08). Verdict pending.

Audited version: `main.tex` md5 c045b9bd289e06dec322ae5cc7604024, `main.pdf` md5 d29c7ab1d52c2e3bf102b13ecca8d554 (both match
`STATUS.md`). Scope fixed by `targets/wat-conjecture/AUDIT.md` (coordinator's verdict VERIFIED: λ₀ = ψ_*(m|_E) ≪ m for every
non-rotation; N166 and N228 SOLVED).

## Mechanical checks (done first)
- md5 of `main.tex` and `main.pdf`: match `STATUS.md`.
- Compiled in a /tmp copy with three pdflatex passes: exit 0, no errors, no undefined references or citations, no overfull
  boxes, 12 pages; the text of the rebuilt PDF equals the text of the shipped PDF. Three underfull boxes in the bibliography
  (badness 1117, 2035, 1242), as reported in `STATUS.md`.
- **Three hyperref warnings** "Token not allowed in a PDF string (Unicode): removing `math shift' / `subscript'" from
  line 507, `\subsection*{The family $S_w$}`. `STATUS.md` does not mention them. Fix P-1 below.
- PDF metadata: Author "Curated by Paata Ivanisvili", Creator and Producer empty. Author line renders as
  "Curated by Paata Ivanisvili" (title page and running heads); no affiliation, address or e-mail.
- Acknowledgment: unnumbered subsection "Acknowledgments" whose single sentence is, character for character, the sentence
  prescribed for the final acknowledgment (not repeated here because of the writing rule of `targets/ROLES.md`).
- Hygiene search (a list of company, product and AI-lab names, run on `main.tex`, the PDF text, `STATUS.md` and `code/`):
  the only hits are the two names in the prescribed acknowledgment sentence. Institutions in citations (a university, two
  university presses, a standards institute) are bibliographic and fine.

## References (checked against the sources, downloads in /tmp only)
- All 14 DOIs resolve (Crossref) to the cited work with the stated journal, volume, year and pages.
- [NS] (preprint of 1 Dec 2005, `data/pdf/P044.txt`): both quotations are verbatim (conjecture p. 8, sufficient
  condition p. 10). Remark (c), Proposition 2.1, Theorem 2.2, Proposition 2.3, Corollary 2.4, Proposition 3.1 exist with the
  content stated, with three exceptions (fixes C-1, C-2, C-3):
  - Remark (c) is only "if φ is a nontrivial rotation, C_φ is not WAT"; that the identity is WAT with symbol 1 is not in
    Remark (c) (it is trivial: S^{*n}S^n = I).
  - Proposition 2.3 assumes |φ| = 1 on an open *subset* V of ∂U (not an arc) and |φ| < 1 a.e. off V, plus analytic
    continuation across V. The paper says "open arc" twice (§1.2, Remark 4.6(a)).
  - Proposition 2.1 does not contain the formula \widehat{φ^n}(n) = φ'(0)^n; the paper attributes it to [NS, Prop. 2.1]
    three times (§1.2, Remark 5.6, Example 7.2(a)). The formula is a one-line consequence of φ^n = z^n (φ/z)^n.
- [Na] archived page of 28 Aug 2008, problem 10: quotation verbatim.
- [BH]: defines (strongly) asymptotic Toeplitz operators; the weak version is due to [NS]. "Following Barría and Halmos"
  is acceptable.
- [Shy] (Proc. AMS 139, pp. 3633–3643, read in an archived copy): the torus conjecture on p. 3638 is exactly the
  formulation of §9 (f ∈ L^∞(T^d), ‖f‖ ≤ 1, f̂ = 0 on a half-space S, ν ∈ −S, f̂(0) ≠ 0, integral over {|f| = 1}). In d = 1
  a Helson–Lowdenslager half-space (0 ∉ S; ξ ≠ 0 ⇒ ξ ∈ S or −ξ ∈ S; S + S ⊂ S) is Z_{>0} or Z_{<0}, as used in §9. Shayya's
  estimate (3) is the 1/log N bound for block averages of |b_{n,n}|² (k = 0), as stated in §1.2.
  Shayya describes [Sh07] as proving that the diagonals tend to 0 in the Cesàro (C, α) sense for every α > 0, and
  attributes the averaged statement (1/N)Σ|b_{n,n−k}|² → 0 to [NS] (his (2)); [AK19] attributes the same average, its
  (1.2), to [Sh07]. The paper's "in particular" (§1.2) asserts that this average follows from the main result of [Sh07];
  that inference is not justified ((C, α) convergence to 0 does not imply that averages of squares tend to 0, e.g. (−1)^n).
  I could not open [Sh07] itself (publisher site blocks scripted access). Fix C-4.
- [AK19] (arXiv 1909.06634): abstract, (1.1), (1.2) and the quotation "At present, it is not known if (1.1) is true, even
  when k = 0" (p. 2) are verbatim.
- [Sh12] (notes dated February 9, 2012): lists "Open Problem [2, page 8]: If ϕ is not a rotation, do the diagonals of [Cϕ]
  converge to zero?" and proves d_n(ϕ) = O(1/√n) for ϕ(z) = exp((z+1)/(z−1)) (= S_1) by van der Corput's lemma, as stated.
- [Ge] (2.1.4): the formula [t^n]ψ(t)R(t)^n... is the Lagrange inversion formula used in Proposition 8.1(b); the paper's
  use of ψ for the weight clashes with ψ = ζ̄φ (fix P-3).
- [ABR] 2nd ed. (2001): 1.17 (Dirichlet problem, continuous extension), Theorem 6.13(b) (L^p onto h^p, 1 < p ≤ ∞),
  Corollary 6.15 (positive harmonic = P[µ], µ ≥ 0 unique), Theorem 6.39 (nontangential limit f a.e.), Theorem 6.42
  (µ ⊥ σ ⇒ nontangential limit 0 a.e.): all numbers and contents correct.
