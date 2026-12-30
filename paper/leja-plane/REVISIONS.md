Curated by Paata Ivanisvili

# REVISIONS — paper/leja-plane

| Version | `main.tex` | Remark |
|---|---|---|
| draft 1 | 9768b8df218b76df8e8c6421f9f3c640 | 714 lines, 15 pages (22 December 2026, 06:42 PT); read completely by both paper auditors |
| **final** | 5bd2263e3be08b1728266aa3595c13e1 | 714 lines, 15 pages; this version (22 December 2026, 07:19 PT) |

## Changes against draft 1

A1 = `AUDIT_paper_1.md` (findings 1–8, `code_audit1/fixes.diff`), A2 = `AUDIT_paper_2.md` (fixes 1–7, `code_audit2/fixes.diff`). These are all changes (16 replacements). No theorem, no proof step and no constant in a theorem changed.

| Place | Change | Source | Text used |
|---|---|---|---|
| Section 1.1 | the name "τ-quasi Leja" of Andrievskii–Nazarov is mentioned | A2-1 | A2 |
| Section 1.3 | "He also proves" → "The same preprint proves, for all τ, that" | A2-2 | A2 |
| Section 1.3 | the averages of log‖w_n‖ on the circle are a step in the proof of Steinerberger's Theorem 2, not its statement | A1-3, A2-3 | A1 |
| **Section 1.3, last paragraph (novelty)** | the known special cases are named: for Theorem 1, K = 𝕋 for every τ and τ = 1 with a start in 𝔻 (Theorems B and C of [9]) besides τ = 1 with a start on the circle; for Theorem 2(ii), subsets of segments and of circular arcs. Theorem 1 answers Problem 10.4 of [9]; (5.9) with k = 0 answers the second question of Problem 10.5 there | A1-1, A2-7 | combined; the clause on Theorem 2(ii) is new |
| Section 1.4 | Andrievskii–Nazarov take a weighted geometric mean over the admissible choices; the form with random choices is due to Pouchol, Section 3.1 | A1-2, A2-4 | combined |
| Section 1.5 (d) | circles are excluded, "two disjoint circles", the numbers 10.3 and 10.2 of the problems in [9], and what is known (circles; convex arcs of turning at most π/4) | A1-4 | A1; order of the two numbers corrected |
| After Proposition 6 | Pritsker's results are for Leja points (τ = 1), the first one uniformly for g(z) > 1/n | A1-5 | A1 |
| (F6) and the proof of Lemma 5.4 | y²/s², as proved, in place of 4y²/s²; accordingly 100, 0.04, 400, 1/4 in place of 400, 0.16, 1600, 1 | A2-5 | A2 |
| Proof of Lemma 5.7 | the number log(20/19) is called κ_0 (κ is the exponent in (1.3)) | A1-6 | A1 |
| Section 5.8 | n_0 ≥ max(4, 4e²/τ) suffices | A1-7 (optional in A2) | A1 |
| Bibliography | arXiv:2607.01836v2 | A1-8, A2-6 | — |

## Other files changed at the merge

- `paper/leja-complex` (revision 3.5): dated note on the results of this paper; two sentences that called now settled questions open are replaced (Remark 8.9(1), (2)); pointers at Remark 6.1 and at Problems 10.3–10.5. See `REVISIONS.md` there.
- Sheet N162: link to this paper.

## Note of 22 December 2026, 19:35 PT: a note on question (c)

1. `main.tex`, line 161
   - Old:
```
(c) A bound $\Lambda_n\le\exp(C\log^Cn)$ under (H).
```
   - New:
```
(c) A bound $\Lambda_n\le\exp(C\log^Cn)$ under (H). (Note added on 22 December 2026: this bound is proved in \cite{PD} for all $\tau$-Leja sequences on the outer boundary of $K$ if this boundary is uniformly perfect and the equilibrium measure of $K$ is doubling on it. This includes the boundary of a square, all other Jordan polygons and the bent segments in (a). In general the question is open.)
```
2. `main.tex`, line 692 (inserted)
```
\bibitem{PD} Curated by Paata Ivanisvili, \emph{Lebesgue constants of Leja points on polygons and on sets with doubling equilibrium measure}, companion preprint, 2026.
```

No theorem, proof or number of a statement changed. `main.tex` md5 `79d6bd5cac69361be76268524a0f51fe`, `main.pdf` md5 `e597bcbacd65f3cf875361d03a9afbf6`, 15 pages.

## Notes of 29 December 2026, 19:40 PT: questions (a), (b), (c); the paper stays FINAL

1. `main.tex`, line 159 (Section 1.5, question (a); inserted)
```
(Note added on 29 December 2026: the boundary of a square and the bent segments are settled. $\Lambda_n$ grows at most polynomially for the Leja sequences of every $K$ whose outer boundary is a finite union of disjoint piecewise $C^{1,1}$ Jordan curves with convex corners and piecewise $C^{1,1}$ arcs without cusps \cite[Theorem~1]{PPS}. Cusps and general uniformly perfect sets stay open.)
```
2. `main.tex`, line 160 (Section 1.5, question (b); inserted)
```
(Note added on 29 December 2026: for the sets just named it is proved in \cite[Theorem~1(iv)]{PPS}.)
```
3. `main.tex`, line 161 (Section 1.5, question (c); inserted)
```
(Note added on 29 December 2026: the question is answered. Under (H) the bound $\Lambda_n\le\exp(C\log^4n)$ holds for every $\tau$-Leja sequence of $K$ \cite[Corollary~5]{PPS}.)
```
4. `main.tex`, line 694 (bibliography; inserted)
```
\bibitem{PPS} Curated by Paata Ivanisvili, \emph{Lebesgue constants of Leja points in the plane: sets with corners and uniformly perfect sets}, companion preprint, 2026.
```

No theorem, proof or number of a statement changed. `main.tex` md5 `6048907a6c6624f7c2afb3ef5cba4fc6`, `main.pdf` md5 `121fb55f208d6858876bbd56f7948deb`, 15 pages.

## Dated note (06:16 PT, 30 December 2026): a note on question (d)

1. `main.tex`, line 162 of the old text (Section 1.5, question (d); inserted)
   - Old:
```
and for convex arcs of turning at most $\pi/4$ it is yes, without the additional separation, by Theorem~\ref{thm:convex}.
```
   - New:
```
and for convex arcs of turning at most $\pi/4$ it is yes, without the additional separation, by Theorem~\ref{thm:convex}. (Note added on 30 December 2026: the answer is yes, also without the additional separation, for every analytic Jordan curve and for two circles that lie outside each other \cite[Corollary~6]{PGC}. For two nested circles the question is open.)
```
2. `main.tex`, line 694 of the old text (bibliography; inserted)
   - Old:
```
\bibitem{PPS}
```
   - New:
```
\bibitem{PGC} Curated by Paata Ivanisvili, \emph{Polynomial Lebesgue constants for Leja points on plane graphs, smooth curves and Cantor sets}, companion preprint, 2026.

\bibitem{PPS}
```

No theorem, proof or number of a statement changed; the new sentences were not read by the paper auditors. Exact old and new text: `REVISIONS.md`. `main.tex` md5 1f5c96119bb1bb291c72b1f984697071 (before: 6048907a6c6624f7c2afb3ef5cba4fc6), `main.pdf` 15 pages.

## Dated notes (10:09 PT, 30 December 2026): the general question is answered; the paper stays FINAL

1. `main.tex`, line 43 of the old text (abstract, last sentence)
   - Old:
```
Polynomial growth of $\Lambda_n$ for general uniformly perfect sets in the plane remains open.
```
   - New:
```
Polynomial growth of $\Lambda_n$ for all uniformly perfect sets in the plane was open when this paper was written; it is false for some of them, see the note in Section~1.5.
```
2. `main.tex`, line 159 of the old text (Section 1.5, question (a))
   - Old:
```
Cusps and general uniformly perfect sets stay open.)
```
   - New:
```
Cusps stay open.) (Note added on 30 December 2026: in general the answer is no. There is a uniformly perfect compact set $K\subset\C$ such that for every Leja sequence of $K$ and every $A>0$ we have $\Lambda_n\ge n^A$ for infinitely many $n$; see the Main Theorem on the sheet of problem N162 in the repository of this project.)
```

No theorem, proof or number of a statement changed; the new sentences were not read by the paper auditors. `main.tex` md5 c65296729588bff91c93aedaab71d3d0 (before: 1f5c96119bb1bb291c72b1f984697071), `main.pdf` 15 pages.
