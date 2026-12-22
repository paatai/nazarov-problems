Curated by Paata Ivanisvili

# Revisions: paper/almost-intertwiners-singular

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
