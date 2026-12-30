Curated by Paata Ivanisvili

# Revisions: paper/almost-intertwiners-singular

## Version 1.2 (09:30 PT, 22 December 2026): a dated note, both questions of Section 1.5 are answered; the paper stays FINAL

Reason: order of the coordinator of 22 December 2026; the answers are in `paper/averaged-wave-operators` (final) and in `targets/averaged-wave-operators-2/AUDIT.md`.

1. Version line on the first page.
   - Old: `\date{Version 1.1, 22 December 2026}`
   - New: `\date{Version 1.2, 22 December 2026}`
2. Section 1.2, the paragraph on the situation for singular operators.
   - Old: `If $\rank K\ge3$, this is not true in general, and it may happen that exactly one of the two averaged wave operators exists.`
   - New: `If $\rank K\ge3$, this is not true in general, and it may happen that exactly one of the two averaged wave operators exists; it may also happen that both exist and are different (see the note added in version~1.2 at the end of Section~\ref{ss:open}).`
3. Section 1.5, label.
   - Old: `\subsection{What stays open}
`
   - New: `\subsection{What stays open}\label{ss:open}
`
4. Section 1.5, sentence before the two questions.
   - Old: `We do not know the answers to the following questions.`
   - New: `The following questions were open when this paper was written. Both have been answered since (see the note added in version~1.2 below).`
5. Section 1.5, second dated note at the end.
   - Old: `A criterion by testing conditions on the spectral measures is still missing for $r\ge2$.

\subsection{Notation}`
   - New: `A criterion by testing conditions on the spectral measures is still missing for $r\ge2$.

\emph{Note added in version~1.2 (December 2026).} Both questions above are answered in \cite{AWO}. The answer to the first question is negative. Let $U$ be the multiplication by the independent variable on $L^2(\mu)$, and let $B(x,r)$ be the open arc of length $2r$ with the centre $x$. The Ces\`aro means of \eqref{eq:seq} with $U_1=U_2=U$ tend to zero for all bounded operators $X$ with $\rank(XU-UX)\le3$ if and only if $\mu(B(x,2r))/\mu(B(x,r))$ tends to $1$ in $\mu$-measure as $r\to0$, and then they tend to zero for all bounded operators $X$. There are singular measures without atoms that satisfy this condition. If a singular measure $\mu$ without atoms does not satisfy it, then for every $r\ge3$ there is a counterexample $X$ on $L^2(\mu)$ with $\rank(XU-UX)=r$. The answer to the second question is affirmative. There is a singular measure $\mu$ without atoms such that for every $r\ge3$ there is an operator $X$ on $L^2(\mu)$ with $\rank(XU-UX)=r$ for which the averages of $U^nXU^{-n}$ converge to $I$ and the averages of $U^{-n}XU^n$ converge to $0$. Not every measure for which the conjecture fails has this property; for example, the classical Cantor measure does not have it.

\subsection{Notation}`
6. Bibliography, new entry.
   - Old: `\bibitem{N013}`
   - New: `\bibitem{AWO}
Curated by Paata Ivanisvili, \emph{A criterion for Kapustin's conjecture on averaged wave operators}, December 2026, unrefereed preprint.

\bibitem{N013}`

No theorem, proof or number of a statement changed; the acknowledgment is unchanged. Four later references are renumbered.

md5: `main.tex` 908cef667cdcfad643615c45076caf8b, `main.pdf` f53580a36c7e1f7d5a60ae8fa59a4879. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.

## Version 1.1 (01:57 PT, 22 December 2026): a dated note on the operators X (sheet N013, Part A); the paper stays FINAL

Reason: order of the coordinator of 22 December 2026 (second part of the status sentences that recent results made outdated); list `outdated_N013.md`; `targets/almost-intertwiners-rank-r/AUDIT.md`; sheet N013, Part A.

1. Version line on the first page.
   - Old: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`
   - New: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}
\date{Version 1.1, 22 December 2026}`
2. Section 1.5, first sentences of the last paragraph.
   - Old: `They do not describe the operators $X$ for which $K$ has a given rank $r\ge2$, and in this sense the question of Nazarov and Volberg remains open.`
   - New: `They do not describe the operators $X$ for which $K$ has a given rank $r\ge2$; such a description has been found since (see the note below).`
3. Section 1.5, dated note at the end.
   - Old: `are bounded uniformly in $\eps>0$ \cite[Theorem~1.1]{K15}.

\subsection{Notation}`
   - New: `are bounded uniformly in $\eps>0$ \cite[Theorem~1.1]{K15}.

\emph{Note added in version~1.1 (December 2026).} Almost intertwiners are overlaps \cite[Part~A]{N013}. If $K=XU_1-U_2X$ is compact, then $X=c\,J_2^*J_1$ with a number $c$, where the isometries $J_1$, $J_2$ identify $U_1$, $U_2$ with the restrictions of two unitary operators $V_1$, $V_2$ on one Hilbert space to reducing subspaces, and $V_1-V_2$ is compact and has the same rank as $K$. So the examples of this paper give examples with $X=I$ (compare Remark~\ref{rem:identity}): for every $r\ge3$ there are singular unitary operators $V_1$, $V_2$ on one Hilbert space such that $\rank(V_1-V_2)=r$ and the Ces\`aro means of $V_2^nV_1^{-n}-V_2^{-n}V_1^n$ do not tend to zero. In contrast to Remark~\ref{rem:identity}, it is not claimed that these operators are unitarily equivalent or have no eigenvalues. For finite rank there is also an exact criterion, in terms of one analytic matrix function, for the existence of a bounded $X$ with a given $K$. A criterion by testing conditions on the spectral measures is still missing for $r\ge2$.

\subsection{Notation}`
4. Bibliography, new entry.
   - Old: `\bibitem{NV}`
   - New: `\bibitem{N013}
Curated by Paata Ivanisvili, \emph{Operators that almost intertwine two singular unitary operators}, problem sheet N013 (with proof) of a collection of open problems found in the papers of F.~Nazarov, December 2026.

\bibitem{NV}`

No theorem, proof or number of a statement changed; the acknowledgment is unchanged.

md5: `main.tex` 90cbd684dc886f59e63b7ebce33bf509, `main.pdf` 3d350b7050cf0f3d2a66166e85e587f0. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.

## Dated notes (29 December 2026, 23:00 PT)

29 December 2026, 23:00 PT, version 1.3: one dated note in Section 1 and one reference: the criterion that was called missing in the note of version 1.1 has been found (problem sheet N013, Part D; paper `matrix-two-weight-cauchy`). No theorem and no proof changed. `main.tex` md5 f01e6631a2618a3ba40c78fbcb78870c.
