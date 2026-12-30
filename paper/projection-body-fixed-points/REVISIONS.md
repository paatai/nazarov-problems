Curated by Paata Ivanisvili

# Revisions: paper/projection-body-fixed-points

## Version 4.2 (15:10 PT, 29 December 2026): what is still open after a preprint of O. Abas; the paper stays FINAL

Reason: `catalog/recheck/sweep_2026_12_29/sheet_updates.md`, Section 4 (N108).

1. version line (line 64 of the text before)
   Old:
```tex
\date{Version 4.1, 22 December 2026}
```
   New:
```tex
\date{Version 4.2, 29 December 2026}
```

2. Section 8, what is still open (line 1330 of the text before)
   Inserted after
```tex
In $\R^3$: whether every strictly convex solution is an ellipsoid. In $\R^d$, $d\ge4$: the classification of the solutions that are neither polytopes nor bodies of revolution.
```
   the text
```tex
 (Added in version~4.2: by an unrefereed preprint of Abas \cite[Corollary~2]{Aba26a} of 27~December 2026 every solution in $\R^d$, $d\ge3$, is a linear image of a product of segments, centrally symmetric planar bodies and solutions of dimension at least $3$ that are real-analytic with positive curvature. So one question is left for all $d\ge3$: is every solution of this last kind an ellipsoid?)
```

3. new reference (line 1399 of the text before)
   Inserted before
```tex
\bibitem[BK68]{BK68}
```
   the text
```tex
\bibitem[Aba26a]{Aba26a} O.~Abas, \emph{Fixed points of the second projection body operator are analytic or split}, unrefereed preprint, 27~December 2026, DOI 10.5281/zenodo.25693580.
```

md5 before: `main.tex` 0dec41d61c5003ddd3bd109803881e84; after: `main.tex` 8bc70dcdb716eca445fcf4a9a3583670, `main.pdf` 23d862d58c7f7af68a3407899ae8ecc7, 41 pages. Every old string occurred exactly once.

## Version 4.1 (04:18 PT, 22 December 2026): what has been settled since version 4; the paper stays FINAL

Reason: sheet N108, `targets/projection-body-fixed-points-3d/AUDIT.md`, `targets/busemann-petty-8-revolution/AUDIT.md`, and the final papers `paper/projection-body-fixed-points-3d` and `paper/busemann-petty-revolution`.

1. Version line on the first page.
   - Old: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`
   - New: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}
\date{Version 4.1, 22 December 2026}`
2. Abstract, new last sentence.
   - Old: `the product formula behind the known solutions; and a matroid form of Weil's proof of his theorem.`
   - New: `the product formula behind the known solutions; and a matroid form of Weil's proof of his theorem. (Added in version~4.1: it is now known that in $\R^3$ every solution of $\Pi^2K=cK$ that is not strictly convex is a linear image of a prism, and that in every dimension $d\ge3$ the solutions of revolution are the ellipsoids and the circular cylinders; see \S\ref{sec:open}.)`
3. Section 1.3 (the conjectured classification), after the conjecture.
   - Old: `The same is expected for \textup{(P2)}.
\end{conjecture}`
   - New: `The same is expected for \textup{(P2)}.
\end{conjecture}

What has been proved since version~4 of this paper is described at the beginning of \S\ref{sec:open}.`
4. Section 8 (open problems), dated note at the beginning.
   - Old: `\section{Open problems}\label{sec:open}`
   - New: `\section{Open problems}\label{sec:open}

\emph{Note added in version~4.1 (December 2026).} Several questions of this section have been answered since; after this note the text is that of version~4.

\emph{Bodies of revolution.} For $d\ge3$ the convex bodies of revolution $K\subset\R^d$ with $\Pi^2K=cK$ are exactly the ellipsoids of revolution and the circular cylinders with centre at the origin, and the same bodies are the solutions of revolution of (FP) \cite[Theorem~3]{CP1}. The generating measure need not have a density (compare Remark~\ref{rem:regularity}(ii)). So Lemma~S is true, also in the form for $\Pi^2Z=cZ$; $\psi\equiv1$ is the only positive solution of \textup{(E)} in $C^\infty[0,1]$, and Lemma~S$^*$ is true.

\emph{Dimension three.} A convex body $K\subset\R^3$ with $\Pi^2K=cK$ is either strictly convex and smooth or a linear image of a prism $C\times[-1,1]$ \cite[Theorem~1]{CP2}. Nothing is assumed about atoms, and the proof uses no certificates. This contains Theorems~\ref{thmA} and~\ref{thmH}, and it answers the questions below about (P2) and about infinitely many atoms. In particular (P2) implies (FP) for all solutions in $\R^3$ that are not strictly convex. Moreover there is $\eps_0>0$ such that every solution of (P2) in $\R^3$ whose Banach--Mazur distance to the ball is at most $1+\eps_0$ is an ellipsoid \cite[Theorem~7]{CP2}; no bound for a density is needed (compare Corollary~\ref{cor:nearball} and Remark~\ref{rem:BM}).

\emph{What is still open.} In $\R^3$: whether every strictly convex solution is an ellipsoid. In $\R^d$, $d\ge4$: the classification of the solutions that are neither polytopes nor bodies of revolution.`
5. Bibliography, new entries.
   - Old: `\bibitem[dBE48]{dBE48}`
   - New: `\bibitem[CP26a]{CP1} Curated by Paata Ivanisvili, \emph{The fifth and eighth Busemann--Petty problems and fixed points of the projection body operator for bodies of revolution}, preprint, 2026.

\bibitem[CP26b]{CP2} Curated by Paata Ivanisvili, \emph{Fixed points of the projection body operator in dimension three that are not strictly convex}, preprint, 2026.

\bibitem[dBE48]{dBE48}`
6. Acknowledgments: standard acknowledgment sentence, `The proofs in this paper were generated using Grok Bot using Grok Build.`

No theorem, proof or number of a statement changed.

md5: `main.tex` 0dec41d61c5003ddd3bd109803881e84, `main.pdf` 325d76007d7e36848a4f367ece35e511. Build: pdfTeX (TeX Live), three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings and no undefined references, no overfull boxes; three cosmetic underfull vertical boxes, which version 4 has as well; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
