# Revisions — paper/bellman-bump

Response to `AUDIT_paper_1.md` (R1–R3, wording only) and `AUDIT_paper_2.md` (R1). Both audits returned PASS WITH MINOR REVISIONS; Theorem 1.2 /
Corollary 1.4 (blind-derived) passed audit 1's hostile check with no fixes and audit 2's second reading; all statements beyond the verified list were found
VALID. Every edit replaces text inside an existing line, so old and new line numbers agree. Applied by the coordinator (23:02 PT).

| | `main.tex` (md5, lines) | `main.pdf` (md5, pages) |
|---|---|---|
| audited | `f25ab31f1c6de023a23019a10a1a9344`, 632 | `f44b7dcb2530b1770b81d07538325e35`, 13 pp. |
| revised | `44bb4d99dbfbfed8c1022edb41cc20a2`, 632 | `0acd347e63447ee3c46cab827e9f5d75`, 13 pp. |

- Three pdflatex passes: no warnings, no overfull or underfull boxes, no undefined references; `pdftotext main.pdf - | grep -c '??'` = 0; auxiliary files
  removed; metadata unchanged (Author 'Curated by Paata Ivanisvili', Creator/Producer empty); the acknowledgment line is unchanged.

## Audit 1
- **R1 (l. 113, §1.4).** 'as do the cases $\delta_1\ge4c/K$, which are not useful for the argument of [NRV]' → 'as do the range $\delta_1\ge\max\{c,4c/K\}$, which is not
  useful for the argument of [NRV]' (verbatim as specified).
- **R2 (l. 587, after Question 8.2).** 'Such functions would not be useful for the argument of [NRV], but the answer' → 'For $\delta_1\ge c$ such functions would not
  be useful for the argument of [NRV] (for $K>4$ the range $4c/K\le\delta_1<c$ is Question~\ref{q:large}), but the answer' (verbatim; the label exists).
- **R3 (l. 57, §1.1).** 'and the preprint [NRV] proves it for the class of Young functions described in [NRV, Theorem 3.1];' → 'and the unrefereed preprint [NRV]
  gives a proof for the class of Young functions described in [NRV, Theorem 3.1];'.
- Optional O1–O5: not applied in this round (presentational; O5 — that B ≤ u is never used — would be a new statement and needs a separate check).

## Audit 2
- **R1 (l. 271, Remark 3.2(2)).** 'Theorem 1.1 improves this in three respects: …; the condition (b) is not used; and δ₁ < c is replaced by δ₁ < 2c.' → 'Theorem 1.1
  improves this in two respects: …; and δ₁ < c is replaced by δ₁ < 2c. Neither argument uses the condition (b).' (verbatim as specified).
- Optional suggestions: not applied in this round (presentational).

## Version 1.1 (01:31 PT, 22 December 2026): the one-sided (separated) bump conjecture is proved; the paper stays FINAL

Reason: order of the coordinator of 22 December 2026 (status sentences that recent results made outdated), item 3; sheets N020 and N021.

1. Version line on the first page.
   - Old: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`
   - New: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}
\date{Version 1.1, 22 December 2026}`
2. Section 1.1, last sentences.
   - Old: `The conjecture is open in the refereed literature; Lerner \cite{Ler22} writes ``This conjecture is still open.'' A recent unrefereed preprint \cite{Zho} claims a proof in $L^2$ for a class of doubling Young functions, through positive dyadic operators, and outlines an argument that removes the doubling assumption; we have not checked it, and nothing in this paper depends on it.`
   - New: `Lerner \cite{Ler22} wrote in 2022: ``This conjecture is still open.'' \emph{Note added in version~1.1 (December 2026).} The conjecture is true for every convex increasing $\Phi$ with \eqref{eq:intPhi}, in every dimension. The first complete proof for all Young functions and all $1<p<\infty$ is due to M.~Pavlov \cite{Pav} (public since 20 December 2026). Before, Y.~Zhou \cite{Zho} (October and November 2026) proved the conjecture for a class of doubling $\Phi$ and outlined the general case. Both are unrefereed preprints. An independent and shorter proof of 21 December 2026 is on the problem sheet \cite{N020}; it works with stopping cubes, not with a Bellman function. Nothing in this paper depends on these proofs.`
3. Bibliography, entry [Zho].
   - Old: `Y.~Zhou, \emph{The separated {O}rlicz bump theorem in {$L^2$}}, unrefereed preprint (2026), arXiv:2610.35949.`
   - New: `Y.~Zhou, \emph{The separated {O}rlicz bump theorem in {$L^2$}}, unrefereed preprint (24 October 2026; version~2 of 8 November 2026), arXiv:2610.35949.`
4. Bibliography, new entry [N020].
   - Old: `\bibitem[NRTV]{NRTV}`
   - New: `\bibitem[N020]{N020}
Curated by Paata Ivanisvili, \emph{The one-sided (separated) bump conjecture}, problem sheet N020 (with proof) of a collection of open problems found in the papers of F.~Nazarov, December 2026.

\bibitem[NRTV]{NRTV}`
5. Bibliography, new entry [Pav].
   - Old: `\bibitem[RS]{RS}`
   - New: `\bibitem[Pav]{Pav}
M.~Pavlov, \emph{Entropy packing and the separated Orlicz bump conjecture}, unrefereed preprint, version~1.0 (public since 20 December 2026), Zenodo, DOI 10.5281/zenodo.25449018.

\bibitem[RS]{RS}`
6. (01:35 PT) Acknowledgments: standard acknowledgment sentence, `The proofs in this paper were generated using Grok Bot using Grok Build.`

No theorem, proof or number of a statement changed.

md5: `main.tex` 743e804a63ddb604a182d537a571eb91, `main.pdf` 7efe0844b29d7e018706783a04fcdd72 (before item 6: 10faf478a3f6e4cd0f28fee89a8e3e57, 8516e383c09c62cbd3a12e6b3be1b5f7). Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
