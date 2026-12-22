Curated by Paata Ivanisvili

# Revisions: paper/busemann-petty-5

## Version 5.1 (02:15 PT, 22 December 2026): bodies of revolution are settled in every dimension; the paper stays FINAL

Reason: order of the coordinator of 22 December 2026, 02:09 PT (Section 4 of `catalog/recheck/paper_credit_updates_E.md`); `targets/busemann-petty-5-reductions/AUDIT.md`, section "Earlier papers"; sheet N112, item (viii); paper `busemann-petty-revolution`, Theorem 2.

1. Version line on the first page.
   - Old: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`
   - New: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}
\date{Version 5.1, 22 December 2026}`
2. Abstract, after the main result.
   - Old: `every solution that is a body of revolution is an ellipsoid; no regularity is assumed. For bodies of revolution in $\R^4$ the problem becomes`
   - New: `every solution that is a body of revolution is an ellipsoid; no regularity is assumed. (This has been proved since in every dimension $n\ge3$; see the note in Section~\ref{sec:open}.) For bodies of revolution in $\R^4$ the problem becomes`
3. Remark 2.11.
   - Old: `For $n=3$ we cannot exclude a polar disc matched, as in Corollary~\ref{cor:rev}, by an equatorial ridge; the relation`
   - New: `For $n=3$ the arguments of this section do not exclude a polar disc matched, as in Corollary~\ref{cor:rev}, by an equatorial ridge (it has been excluded since, see the note in Section~\ref{sec:open}); the relation`
4. End of Section 5.2, paragraph on condition (5.7), last sentence.
   - Old: `For odd $n\ge5$, whether \eqref{eq:ellcond} holds for every solution is open.`
   - New: `For odd $n\ge5$ this paper does not decide whether \eqref{eq:ellcond} holds for every solution; it has been proved since, because every solution is $E_{R,Z}$ (see the note in Section~\ref{sec:open}).`
5. Section 10, "Dimension three".
   - Old: `For bodies of revolution in $\R^3$ we cannot exclude a polar disc together with an equatorial ridge`
   - New: `For bodies of revolution in $\R^3$ the arguments of this paper do not exclude a polar disc together with an equatorial ridge`
6. Section 10, "Higher dimensions".
   - Old: `Whether \eqref{eq:ellcond} holds for every solution is open for odd $n\ge5$; it holds near ellipsoids`
   - New: `Whether \eqref{eq:ellcond} holds for every solution is not decided in this paper for odd $n\ge5$ (see the note below); it holds near ellipsoids`
7. Section 10, "Odd dimensions".
   - Old: `For odd $n\ge5$, bodies of revolution are understood only through the endpoint expansions of`
   - New: `For odd $n\ge5$, the methods of this paper treat bodies of revolution only through the endpoint expansions of`
8. Section 10, "The problem", and dated note.
   - Old: `For bodies of revolution it is settled in every even dimension $n\ge4$ (Theorem~\ref{thmH}). It remains open for bodies that are not bodies of revolution, in every dimension; and, for bodies of revolution, in $\R^3$ and in odd dimensions $n\ge5$, where beyond the endpoint expansions only Radon meridians are settled, under a differentiability assumption at the equator (Theorem~\ref{thm:radon}).`
   - New: `For bodies of revolution this paper settles it in every even dimension $n\ge4$ (Theorem~\ref{thmH}); in $\R^3$ and in odd dimensions $n\ge5$ it settles, beyond the endpoint expansions, only Radon meridians, under a differentiability assumption at the equator (Theorem~\ref{thm:radon}).

\emph{Note added in version~5.1 (December 2026).} For bodies of revolution the problem has been settled since in every dimension $n\ge3$: every solution of \eqref{eq:bp5} that is a body of revolution is an ellipsoid \cite[Theorem~2]{Iv26}. The same holds for all solutions in $\R^p\times\R^q$, $p+q=n\ge3$, that are invariant under $O(p)\times O(q)$. No regularity is assumed, and the proof is short and does not use the results of this paper. This answers the questions on bodies of revolution in the paragraphs above. Without symmetry assumptions the problem remains open in every dimension $n\ge3$.`
9. Bibliography, new entry.
   - Old: `\bibitem[KYZ11]{KYZ11}`
   - New: `\bibitem[Iv26]{Iv26} Curated by Paata Ivanisvili, \emph{The fifth and eighth Busemann--Petty problems and fixed points of the projection body operator for bodies of revolution}, companion preprint, 2026.

\bibitem[KYZ11]{KYZ11}`
10. Acknowledgments: standard acknowledgment sentence, `The proofs in this paper were generated using Grok Bot using Grok Build.`

No theorem, proof or number of a statement changed.

md5: `main.tex` fbe0ab7f55044d07a8d84ed1604d1569, `main.pdf` 10bebb7a375ed2d352cc36c9a687d4d6. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
