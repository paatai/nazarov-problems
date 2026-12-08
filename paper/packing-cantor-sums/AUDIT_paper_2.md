# Paper audit 2 — `paper/packing-cantor-sums/main.tex` / `main.pdf`

Auditor: paper auditor 2 (independent; `AUDIT_paper_1.md` not read).
Audited version: revision 0, `main.tex` md5 28eb6ace73920c8d8b934be1f24f0318 (696 lines), `main.pdf` md5
6a02727ace0f07527c1ceabfdb3d13c8 (14 pp.). Both checksums re-computed at the start of the audit and found equal.
Scratch code: `paper/packing-cantor-sums/code_audit2/`.
Started 2026-12-08 15:11 UTC. Status: IN PROGRESS.

Numbering below is that of the compiled paper (theorems and equations share one counter per section; e.g. Theorem 5.1,
(5.2) = the integral bound, Lemma 5.3 = transversality, Lemma 5.4 = interval lemma, Lemma 5.5 = count, (5.6) = constant).

## 0. Verdict
(to be filled in at the end)

## 1. Source and quotation
- The quoted paragraph of §1.1 was compared character by character with `data/src/P058/main.tex` lines 1110–1118 (arXiv
  0905.3850v1, `[v1]` in `data/pdf/P058.abs.html`). It is verbatim. The only differences are the Hausdorff-measure macro
  (`\mh`, defined at line 68 of the source as `\mathcal{H}`, replaced by the paper's `\cH`, also `\mathcal{H}`; the rendered
  symbol is identical) and the citation label (`\cite{Eroglu2007}` -> `\cite{Er}`), which the paper says.
- Page: the paragraph is on p. 19 of the v1 PDF (`data/pdf/P058.txt`, form-feed page 19). Correct.
- NPS pointers used by the paper, checked in the v1 text: p. 2 (Peres–Shmerkin: dim_H(C_a+λC_b) = min(d_a+d_b,1) for
  irrational θ and all λ ≠ 0); p. 5 (rational θ and d_a+d_b ≤ 1 give dim_H(C_a+C_b) < d_a+d_b, "See [9] for a proof", and
  [9] is Peres–Shmerkin 2009 in the NPS bibliography, 9th item); §2.1 p. 5 (η = μ_a×μ_b Ahlfors-regular of dimension
  d_a+d_b); Theorem 1.1 (correlation dimension of ν^λ_{a,b} = μ_a*(μ_b∘S_λ^{-1}) equals min(d_a+d_b,1) for all λ ≠ 0 when
  log b/log a is irrational; the v1 statement says "0<a,b<1", an evident slip of the source for 0<a,b<1/2; the paper only
  uses the range 0<a,b<1/2); the definition C_ν(r) = ∫ν(B(x,r))dν(x) with closed balls (TeX lines 204–212). All correct.

