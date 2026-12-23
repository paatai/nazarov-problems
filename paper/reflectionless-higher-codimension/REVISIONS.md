Curated by Paata Ivanisvili

# REVISIONS: "Ahlfors–David regular reflectionless measures in codimension at least two"

| Version | `main.tex` | Remark |
|---|---|---|
| draft 1 (05:34 PT, 22 December 2026) | 3b7e3393ba3e3d3abb1ca33a76d35c85 | read line by line by both paper auditors |
| **final** (06:37 PT, 22 December 2026) | 6c44dd35d8df12f56497da89d95ffb22 | this version |

These are all changes. A1 = `AUDIT_paper_1.md`, A2 = `AUDIT_paper_2.md`, with their numbers.

| Place | Change | A1 | A2 |
|---|---|---|---|
| Lemma 3.2, statement and proof | σ is carried by Ā∩∂B; "relatively open and closed" in the proof. Needed in the proof of Theorem 2(iii) | 8 | – |
| Section 1.1 | in [JN14, Proposition 8.5] the Cauchy transform is assumed to be bounded in L²(μ) | 1 | – |
| Section 1.3, end; title of Section 3.5 | "two more results", because Proposition 3.5 does not use Theorem 2(i) | 2 | – |
| Section 1.5, Chen–Liu–Liu | their hypotheses: Riesz transform bounded in L²(μ), density bounded above and below; what Theorem 3(iii) does not need | – | 1 |
| Section 1.5, uniform rectifiability | with Lemma 2.2 it implies H^n(S) = 0 and also the bound for the Minkowski dimension in Theorem 4(i); Section 2.4 is a direct proof of these two facts | 3 | – |
| Section 1.5, maximum principle for the Riesz transform | open "for integers 1 ≤ s ≤ d−2"; for 1 < s < 4/3 it is proved on the sheet N047 | 4 | – |
| Section 1.5, Beckenbach–Radó | their function is log abs(x−y) on surfaces in ℝ³ | 5 | 2 |
| Section 1.6, case (iii) | why the boundary is zero: otherwise a blow-up would be flat, a contradiction | 6 | – |
| Section 2.2, after Proposition 2.1 | "see also" [17, Proposition 4.1] in place of "is contained in" | 7 | – |
| Section 3.5, proof of Proposition 3.4 | case of equality: [31, Theorem 2.9] in place of "Chapter 2" | – | 3 |

**Not used:** `code_audit2/optional_theorem1.md` (a stronger form of Theorem 1, one reader so far; see `STATUS.md`) and its older version `code_audit2/optional_density.diff`.

## Version 1.1 (20:49 PT, 22 December 2026): a note on later partial results

1. End of Section 1.7.
   - Old: `The question of Tolsa for measures without the lower bound in \eqref{eq:AD} is open for all $2\le n\le d-1$.`
   - New: `The question of Tolsa for measures without the lower bound in \eqref{eq:AD} is open for all $2\le n\le d-1$.

\emph{Note added on 22 December 2026.} There are partial results for all pairs $2\le n<d$, good or not \cite{FV}. A measure in $\cR$ is flat if $\cH^n$ on $\Sigma$ is a stationary varifold, if $\Sigma$ is a locally finite union of $n$-dimensional convex polyhedra, or if $\Sigma$ is a closed $C^2$ submanifold whose mean curvature belongs to $L^n$. If the pair $(n,d)$ is good and the measure is not flat, then the first variation of $\Sigma$ has infinite mass in every ball centred at a point of $S$. If the pair $(n-1,d-1)$ is good, then a conical measure in $\cR$ that is not flat has $S=\{0\}$; this concerns $n=4$, $d\ge16$, and a few other pairs that are not good. The question of Jaye and Nazarov is still open for $2\le n\le d-2$.`
2. Bibliography, new entry.
   - Old: `\bibitem{RSF}`
   - New: `\bibitem{FV}
Curated by Paata Ivanisvili, \emph{The first variation of the support of a reflectionless measure}, manuscript, December 2026.

\bibitem{RSF}`

No theorem, proof or number of a statement changed.

md5: `main.tex` e11aa522f815d3ee2e01cee239c16bd4, `main.pdf` 7057acd1bbd7b7c95b1b185a1687b263. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull boxes; only `main.tex` and `main.pdf` were copied here. 22 pages.
