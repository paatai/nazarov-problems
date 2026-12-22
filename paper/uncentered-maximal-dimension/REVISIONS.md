# Revisions — paper/uncentered-maximal-dimension

Versions 1–5 and their revisions are described in `STATUS.md`.

## Version 5.1 (23:08 PT, 21 December 2026): the centered inequality below the fixed-point range

Reason: the centered inequality $\|f\|_p\le C\|M_0f-f\|_p$ has been proved for $n\ge3$, $1<p<\frac n{n-2}$ and every symmetric convex body (sheet N023; `targets/centered-lerner-inequality/AUDIT.md`). Places of `main.tex` that differ from version 5:

1. §1.2, after "... and in every dimension for $p$ close to $1$ \cite[\S1]{IZ}).": added "(Note added in version~5.1: the centered inequality has been proved since for every $n\ge3$, every $1<p<\frac n{n-2}$ and every symmetric convex body, with a constant that does not depend on the body \cite{N023}.)"
2. End of Section 11 (question (b)), last sentence.
   - Old: "Below the fixed-point range, $p\le\frac n{n-2}$, a lower bound uniform in $\lambda$ would follow from the centered inequality $\eps^*_\ball(n,p,0)>0$, which, as far as we know, is known only for $p$ close to $1$ \cite[\S1]{IZ} (Remark~\ref{rem:thresholds})."
   - New: "Below the fixed-point range, a lower bound uniform in $\lambda$ follows from the centered inequality $\eps^*(n,p,0)>0$, because $M_\lambda\ge M_0$. When version~5 of this paper was written, this inequality was known for $n\ge3$ only for $p$ close to $1$ \cite[\S1]{IZ} (Remark~\ref{rem:thresholds}). It has been proved since for every $1<p<\frac n{n-2}$ and every symmetric convex body \cite{N023}; so for $n\ge3$ and these $p$ we have $\eps^*(n,p,\lambda)\ge\eps^*(n,p,0)\ge c(n,p)>0$ for all $\lambda\in[0,1]$. For balls and $p=\frac n{n-2}$ the centered inequality fails \cite{N023}."
3. Section 12, open problem 4.
   - Old: "This is implied by the centered inequality, which is open for most of this range;"
   - New: "This is implied by the centered inequality, which was open for most of this range when version~5 was written. (Note added in version~5.1: for $1<p<\frac n{n-2}$ the answer is yes, for every symmetric convex body, since the centered inequality holds there \cite{N023}; for balls and $p=\frac n{n-2}$ the centered inequality fails \cite{N023}.)"
4. Bibliography: new entry [N023], in the form used in `paper/mini-observations`.
5. Acknowledgments: the sentence prescribed for new versions (`targets/ROLES.md`, lines 7–9) replaces the earlier one.

No theorem, proof or number changed.
Build: four pdflatex passes in a scratch directory, `TZ=America/Los_Angeles`; no warnings, no overfull boxes, no undefined references. 42 pages, metadata unchanged.
md5: `main.tex` ac9d610cf84a235e88771040b0fb43d6, `main.pdf` 01d1b08bbde71f32658c3e4bebcc4289.

## Version 5.2 (02:25 PT, 22 December 2026): the conjecture on balls is false; the sharp constant for balls is known; the paper stays FINAL

Reason: order of the coordinator of 22 December 2026, 02:09 PT (papers that mention newly recorded results); list `outdated_N029.md`; `targets/uncentered-balls-sharp/AUDIT.md`; sheet N029, item (ix).

1. Version line on the first page.
   - Old: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`
   - New: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}
\date{Version 5.2, 22 December 2026}`
2. Abstract, sentence on Euclidean balls.
   - Old: `for slabs; we conjecture that $\eps^*_\ball(n,p,1)\to\infty$.`
   - New: `for slabs. (Versions~2--5 conjectured that $\eps^*_\ball(n,p,1)\to\infty$. This is false: $\eps^*_\ball(n,p,1)=(\frac p{p-1})^{1/p}-1$ for every $n$, see Remark~\ref{conj:ball}.)`
3. Section 1, last sentence of the paragraph after Theorem H.
   - Old: `In every family we tested the ratio tends to infinity with $n$, though not always monotonically (Section~\ref{sec:balls}).`
   - New: `In every family we tested the ratio tends to infinity with $n$, though not always monotonically (Section~\ref{sec:balls}). The infimum over all functions does not grow, however; see the next remark.`
4. Conjecture on balls (label conj:ball), replaced by a remark with the same number.
   - Old: `\begin{conjecture}\label{conj:ball}
For every fixed $p>1$, $c_\ball(n,p)\to\infty$, that is, $\eps^*_\ball(n,p,1)\to\infty$, as $n\to\infty$.
\end{conjecture}`
   - New: `\begin{remark}[the sharp constant for balls]\label{conj:ball}
Versions~2--5 of this paper conjectured here that $c_\ball(n,p)\to\infty$ as $n\to\infty$ for every $p>1$. This is false (note added in version~5.2, December 2026). For Euclidean balls, all $n\ge1$, $0\le f\in L^1_{\mathrm{loc}}(\R^n)$ and $t>0$ one has $\int_{\{Mf>t\}}f\le t\,|\{Mf>t\}|$, and therefore
\[
c_\ball(n,p)=\pp\,,\qquad\text{that is,}\qquad\eps^*_\ball(n,p,1)=\Bigl(\pp\Bigr)^{1/p}-1,\qquad\text{for all }n\ge1\text{ and }1<p<\infty
\]
\cite[item~(ix)]{N029}. The infimum is not attained. For every symmetric convex body $K$ one has $c_K(n,p)\le\pp$.
\end{remark}`
5. Section on balls, title of the last subsection.
   - Old: `\subsection{Numerical evidence for Conjecture~\ref{conj:ball} (evidence only)}`
   - New: `\subsection{Special functions over balls: numerical values (evidence only)}`
6. Section on balls, last paragraph.
   - Old: `The obstacle to a proof of Conjecture~\ref{conj:ball} is that local gains (a volume gain of order $e^{c\sqrt n}$ around each ball of large density) must be turned into a global bound by a covering argument whose overlap is smaller than the gain, while the Vitali and Besicovitch lemmas lose $5^n$ or $B(n)$. The level-set route of Theorem~\ref{thmB} does not transfer either: the curvilinear triangles between three mutually tangent discs cannot be covered by discs touching their boundary without overlap (heuristic). Note that for balls not even $c_\ball(n,p)\le\pp$ is known \cite[Problem~6.2]{N24}.`
   - New: `These families do not decide the value of the infimum: over all functions it is $\pp$ in every dimension (Remark~\ref{conj:ball}). The reason is that every open set of finite measure is, in a fractional sense, a disjoint union of balls that touch its complement; so the level-set inequality holds for balls with the constant $1$ \cite{N029}.`
7. Section on open problems, item 2, last two sentences.
   - Old: `For balls, does $\eps^*_\ball(n,p,1)\to\infty$ (Conjecture~\ref{conj:ball})? The comparison of $c_\ball(n,p)$ with $\pp$ is open in every fixed dimension $n\ge2$.`
   - New: `For Euclidean balls these questions have been answered since (Remark~\ref{conj:ball}): $c_\ball(n,p)=\pp$ for all $n$ and $p$; the inequality with $f-t$ holds with $c=1$, because $\int_{\{Mf>t\}}f\le t\,|\{Mf>t\}|$; and the two-sided coverage holds with $\beta=1$. By linear invariance the same is true for ellipsoids. For other bodies the questions are open; but $c_K(n,p,1)-1\le\frac1{p-1}$ is now known for every $K$ \cite{N029}.`
8. Bibliography, new entry.
   - Old: `\bibitem[N24]{N24}`
   - New: `\bibitem[N029]{N029} Curated by Paata Ivanisvili, \emph{The true dependence of $A(n,p,\lambda)-1$ on the dimension $n$ and on $\lambda$}, problem sheet N029 (with proof) of a collection of open problems found in the papers of F.~Nazarov, December 2026.

\bibitem[N24]{N24}`
9. Acknowledgments: standard acknowledgment sentence, `The proofs in this paper were generated using Grok Bot using Grok Build.`

No theorem, proof or number of a statement changed.

md5: `main.tex` 7d8774a51779db3d584abd5d0fc7225d, `main.pdf` e4d1be67587aa9560f97063be7d0533f. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
