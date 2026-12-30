Curated by Paata Ivanisvili

# Problem sheets updated after the two literature searches of 29 December 2026

**Update (29 December 2026, 15:48 PT): the proposals below were applied to `problems.yaml`, `catalog/openness/*.md` and 22 papers between 14:53 and 15:36 PT; `sphere-skeletons` and `spherical-harmonic-components` were corrected at 16:26 and 16:54 PT after a second reading. What was applied, what is left for later, and the second round on sheets: Sections 21 to 25. The text up to Section 20 describes the state after the first round (13:03 PT).**

Date: Tuesday, 29 December 2026 (PT). Sources: `catalog/recheck/sweep_2026_12_29/report_new_papers.md` (new preprints) and `catalog/recheck/sweep_2026_12_29_older/report.md` with its notes (older literature and other fields). All reading and checking named here was done by automated readers (Grok Bot using Grok Build), not by human referees.

This file has, for each problem: the sentences that were changed on the sheet (old and new), the proposed strings for `problems.yaml`, the proposed line for the block in `catalog/openness/*.md`, and the changes that papers need. Changed were only the 21 files `problems/<id>-<slug>/problem.tex` listed below and, by the build script, their PDFs and `README.md`. `problems.yaml`, `catalog/openness/*`, `REPORT.md` and the papers were not edited. No status word was changed.

How to use the strings. Every old string was tested by a program: it occurs exactly once in the entry (for `problems.yaml` as one line of the raw file), or exactly once on the named line of the paper. Line numbers are those of 29 December 2026, 12:50 PT; work from the bottom of a file to the top if several changes are made. In the LaTeX of the new sheets nothing else was changed: the program replaced the old strings of this file in the old sheet and obtained the new sheet, byte by byte.

## 1. Summary

| sheet | pages | PDF written (PT) |
|---|---|---|
| N230 | 12 | 12:50:52 |
| N108 | 14 | 12:46:34 |
| N122 | 9 | 12:48:45 |
| N164 | 6 | 12:49:51 |
| N225 | 30 | 12:50:37 |
| N093 | 18 | 12:45:54 |
| N069 | 13 | 12:45:08 |
| N089 | 9 | 12:45:25 |
| N054 | 18 | 12:57:33 |
| N183 | 12 | 12:58:17 |
| N107 | 6 | 12:46:12 |
| N114 | 15 | 12:47:53 |
| N115 | 7 | 12:48:14 |
| N123 | 16 | 12:48:58 |
| N124 | 4 | 12:49:20 |
| N219 | 6 | 12:50:23 |
| N062 | 9 | 12:44:50 |
| N109 | 9 | 12:47:01 |
| N112 | 21 | 12:47:13 |
| N113 | 18 | 12:47:33 |
| N116 | 11 | 12:48:35 |

All 21 sheets were built with `scripts/build.sh`; no LaTeX error, no undefined reference or citation, no multiply defined label, no overfull line in the test builds of the same files.

**What is new for the problems**

- N230: every multiple of 3 is possible (others, 27 December 2026; one of two proofs machine-checked). Undecided for n ≤ 30: 7, 11, 13, 14, 17, 19, 22, 23, 26, 28, 29.
- N108: by O. Abas (27 December 2026) one question is left for every d ≥ 3: is every real-analytic solution with positive curvature an ellipsoid?
- N122: r_∞ > 0.85607 (L. Eriksson) in place of 0.7919.
- N164: blow-up with a force for all 0 < α < 1/4 (K. Dilker, a proposed proof), with a rougher force than ours. The sentence on what is new in our theorem for the equation with a force, and the second open point, are corrected.
- N225, N093: no infinite four-arm saddles of the plane wave at the level 0, component densities C¹ on the whole line (B. Chen); levels near 0 are not exceptional (Zh. Wang); second chaos on the sphere (Marinucci–Stecconi). Neither the variance at the nodal level nor the boundedness of nodal domains is settled.
- N069: the maximal number 2N − 4 of vertices is attained for N = 3, 4 and every N ≥ 6; N = 5 is open. **Our paper `paper/sphere-skeletons` needs a correction** (Section 9).
- N089: Leydold's conjecture for nonsingular harmonics fails already in degree 10 (2017 paper on virus capsids). **Two papers need a note** (Section 10).
- N054: literature on stationary point vortices and vortex sheets.
- N183, N107, N114, N115, N123, N124, N219: later independent texts, one item each.
- Dead repository `aadrianvv/kiwi-math-slopdrop`: marked on the 12 sheets that cite it.

## 2. What was checked, what was not, and corrections to the two reports

**Opened by me for this update:** every text that is cited in a new sentence, except those named next. For each I compared title, authors, date, version, identifier and the number and wording of the statement.

**Not opened, and marked so on the sheet:** J. L. Burchnall and T. W. Chaundy (1930), A. B. Bartman (1984) and I. Loutsenko (2004) on N054 are quoted from the survey of Loutsenko and Yermolayeva.

**Read only in part or not checked**

- N230: the machine-checked proof was not run; the drafts on n = 7 were read as statements only. The check programs for the pattern of side 48 and for q = 5, 7, 9 were run again and pass.
- N108: Theorems 5 and 7 of Abas and his companion paper: statements only. The proof of his Theorem 1 was read by two readers of this project (reports of the search), not audited.
- N122: the texts of 23 and 24 December (base 0.8554; m₄(1) > 0.208001…): statements only.
- N164: J. Xu's two preprints: abstracts only. Dilker's text: one reading by a reader of this project.
- N225, N093: Zh. Wang and Marinucci–Stecconi: statements only; B. Chen: one reading. S. A. Molchanov and A. K. Stepanov (1986), named in the older report, was not opened and is not cited.
- N054: O'Neil 1987 was read in a machine-read copy (formulas partly damaged; Theorem 5.1.1 agrees with its quotation by Cheung and Ng). O'Neil 2018 (two papers): abstracts. O'Neil 2009: only title and bibliographic data; no abstract was available, so nothing is claimed about its content.
- N069: the thesis of C. McKay was read in a text version (Corollary 32); whether the skeletons with 2N − 4 vertices are the duals of simple triangulations is only suggested by the theorems on critically fixed anti-rational maps; the sheet says so.
- N183: neither proof was checked; the formal proof was not run. The private dates 15 and 21 December are the author's statement.
- N107, N114, N115, N123, N124, N219: statements only.

**Corrections to the two reports**

- N230: the machine-checked proof of the account dtq1997 is of 27 December 2026, 16:36 UTC (commit f634e4a2), not of 28 December. The number 21 was already marked as possible, without a source, in a table of the same repository of 26 December (commit cca097a7).
- N069: in the current version 5 (28 October 2026) of Geyer–Hlushchanka, arXiv:2006.10788, the classification is Theorem A; the numbers 4.3 and 5.8 in the older report do not fit this version.
- Zenodo: the reports give in part the DOI of the record for all versions. The sheets cite the versions that were read: 10.5281/zenodo.25736362 (Wynter), .25741552, .25742452, .25743614, .25744948 (Zh. Wang).
- N183: our solution was recorded at 08:12 PT on 22 December 2026 (commit 7caa1dea8).

## 3. N230 — `problems/N230-dividing-an-equilateral-triangle-into-n-congruen/problem.tex`

### N230: sentences changed on the sheet (6 places; line numbers of the new file)

**Line 40** (old file: 40).

old:
```tex
\textbf{Literature status:} STILL OPEN (see Section~\ref{sec:prev}).\\
```
new:
```tex
\textbf{Literature status:} STILL OPEN (see Section~\ref{sec:prev}); every multiple of $3$ is admissible (public manuscripts of others, 27~December 2026, unrefereed).\\
```

**Line 89** (old file: 89).

old:
```tex
existence for general $m$ open.
\end{itemize}
```
new:
```tex
existence for general $m$ open.
\item \emph{Every multiple of $3$ is admissible.} Two manuscripts published by the account yingqi-z20 \cite{Lib} (27~December 2026, 06:04~UTC, in Chinese, unrefereed, automated assistance
disclosed) prove that for every $m\ge1$ the triangle can be divided into $3m$ congruent pieces. Each piece is a finite union of closed triangles, in general not connected, and reflections
are used. The first text treats odd $m$, the second one all $m$. A second proof, which uses other arrays of triangles and credits \cite{Lib} with the general construction, was checked by a proof assistant
(account dtq1997 \cite{DTQ}, 27~December 2026, 16:36~UTC; theorem \texttt{sides\_divide\_twice}: a regular $N$-gon can be divided into $k\ge2$ congruent pieces if $N$ divides $2k$).
A reader of this project read both texts of \cite{Lib} line by line and found no error, and checked the finite certificate for even $m$ with an independent program; we did not run the proof
assistant. New are for example $33,39,42,51,57,63,66,69,78$; the number $21$ is marked as possible, without a source, in a table of \cite{DTQ} of 26~December 2026.

\emph{Idea.} Let $m=2h+1$ be odd. In the triangular lattice call a set of $m$ points a \emph{piece} if it consists of a point and two arms of $h$ points each, in opposite directions or
in directions with the angle $60^\circ$. If the triangular arrays with $N$ and with $N-1$ points on a side can both be tiled by such pieces, then the same $3m$ isometries turn these two
tilings into a division of $\Delta$ into $3m$ congruent pieces. The tilings come from a rewriting argument for the lengths of the rows modulo $m$, as in Section~\ref{sec:ours}. For $2m$ in
place of $m$ the arms are paired by means of one fixed pattern in the triangle of side $48$.
\end{itemize}
```

**Line 146** (old file: 135).

old:
```tex
\item \emph{Best known results now:} $S\supseteq\{k^2,2k^2,3k^2,5k^2,6k^2,10k^2,15k^2,30k^2:\ k\ge1\}$ (and, by
Laczkovich's theorem, some multiples $sk^2$ for each squarefree $s$ listed above), and $7j^2$ for every $j\ge36$: public but unrefereed
```
new:
```tex
\item \emph{Best known results now:} $S$ contains all multiples of $3$ \cite{Lib,DTQ} and the numbers $k^2$, $2k^2$, $5k^2$ and $10k^2$, $k\ge1$ (known before were $3k^2$, $6k^2$, $15k^2$, $30k^2$ and, by
Laczkovich's theorem, some multiples $sk^2$ for each squarefree $s$ listed above), and $7j^2$ for every $j\ge36$: public but unrefereed
```

**Line 150** (old file: 139).

old:
```tex
For all other square classes see the corollary in Section~\ref{sec:ours}. Among $n\le20$ the undecided values are
$7,11,13,14,17,19$ (tabulation of the known constructions in this project's openness check). The known
impossibility results concern special pieces only: triangles (primes $N>3$) \cite{Bee2}, five convex pieces \cite{He5}, convex pieces whose number is $p$ or $2p$ with a prime
$p\ge5$ (Section~\ref{sec:ours}), and pieces made of grid cells (\cite{OEIS} and the finite results in Section~\ref{sec:ours}). No integer is known to lie outside $S$.
```
new:
```tex
For all other square classes see the corollary in Section~\ref{sec:ours}. Among $n\le30$ the undecided values are
$7,11,13,14,17,19,22,23,26,28,29$; none of them is a multiple of $3$. The known
impossibility results concern special pieces or special motions only: triangles (primes $N>3$) \cite{Bee2}, five convex pieces \cite{He5}, convex pieces whose number is $p$ or $2p$ with a prime
$p\ge5$ (Section~\ref{sec:ours}), and pieces made of grid cells (\cite{OEIS} and the finite results in Section~\ref{sec:ours}). Further drafts in the repository \cite{Lib}
(27 and 29~December 2026, computer-assisted, unrefereed; statements read, proofs not checked by us) exclude $n=7$ if the pieces arise from one of them by rotations and translations only, if the
linear parts of the relative motions preserve the set of the three directions of the sides of $\Delta$, or if these linear parts lie in one dihedral group of order six; the general case $n=7$ is called open there. No integer
is known to lie outside $S$.
```

**Line 349** (old file: 335).

old:
```tex
\noindent\textbf{What remains open.} The set $S$ itself, in particular whether $7\in S$ (among $n\le20$ the undecided values are $7,11,13,14,17,19$), and explicit values of $j_0(n)$; for $n=7$ the
cases $7j^2$ with $2\le j\le35$.
```
new:
```tex
\noindent\textbf{What remains open.} The set $S$ itself, in particular whether $7\in S$. All multiples of $3$ belong to $S$ \cite{Lib,DTQ}, so the question is open only for numbers that are
not divisible by $3$; among $n\le30$ the undecided values are $7,11,13,14,17,19,22,23,26,28,29$. Open are also explicit values of $j_0(n)$ for these $n$; for $n=7$ the
cases $7j^2$ with $2\le j\le35$, $3\nmid j$.
```

**Line 421** (old file: 406).

Inserted after
```tex
\bibitem{OEIS} A.~Ferudun, sequence A397706 in the On-Line Encyclopedia of Integer Sequences (29 September 2026),
\url{https://oeis.org/A397706}.
```
new text:
```tex
\bibitem{Lib} yingqi-z20 (name of the account; ``Libra'' elsewhere), \emph{Dividing an equilateral triangle into $3q$ congruent parts, and all multiples of $3$}, and \emph{An equilateral triangle can be
divided into $3$ times any positive integer of congruent parts} (in Chinese; titles translated by us), unrefereed manuscripts, public repository
\url{https://github.com/yingqi-z20/congruent-polygon-dissections}, folders \texttt{triangle\_more/result} and \texttt{triangle\_more/result/double}, commit 3aafb5bd of 27~December 2026 (06:04~UTC),
unchanged in commit 6268c958 of the same day. On $n=7$: files \texttt{triangle7/direct.md}, \texttt{triangle7/mixed.md} (commit 6268c958) and folder \texttt{triangle7/next} (commit ac8c6c51, 29~December 2026).
\bibitem{DTQ} dtq1997 (name of the account), \emph{Congruent dissections of polygons}, public repository \url{https://github.com/dtq1997/polygon-dissection}, files
\texttt{RegularPolygon/Positive.lean} and \texttt{RegularDissection/TriangleMultiple.lean}, commit f634e4a2 of 27~December 2026 (16:36~UTC), checked by a proof assistant; table of known cases:
commit cca097a7 of 26~December 2026.
```

### N230: proposal for `problems.yaml`

Field `our_status` (line 8539), one place.

old:
```text
Open: the set of admissible n itself, in particular whether 7 is admissible with pieces that are not convex or not connected (undecided for n ≤ 20: 7, 11, 13, 14, 17, 19), and explicit bounds
```
new:
```text
By two later texts of others every multiple of 3 is admissible, with pieces that are in general not connected (account yingqi-z20, 27 December 2026, unrefereed, read by one reader of this project; a second proof, account dtq1997, 27 December 2026, was checked by a proof assistant, which we did not run). Open: the numbers n that are not divisible by 3, undecided for n ≤ 30: 7, 11, 13, 14, 17, 19, 22, 23, 26, 28, 29; in particular whether 7 is admissible with pieces that are not convex or not connected; and explicit bounds
```

`status_refs`: add
```yaml
  - label: 'yingqi-z20 (name of the account), two manuscripts in Chinese in a public repository (commit 3aafb5bd, 27 December 2026, 06:04 UTC; unrefereed; automated assistance disclosed; read by one reader of this project, no error found): every multiple of 3 is admissible'
    url: https://github.com/yingqi-z20/congruent-polygon-dissections/tree/3aafb5bd/triangle_more/result
  - label: 'dtq1997 (name of the account), public repository (commit f634e4a2, 27 December 2026, 16:36 UTC): second proof for the multiples of 3, checked by a proof assistant (not run by this project)'
    url: https://github.com/dtq1997/polygon-dissection/tree/f634e4a2
    locator: theorem sides_divide_twice
```

### N230: proposal for the openness block

`catalog/openness/W001_unsolved_page.md`, new line after line 113:
```markdown
- 2026-12-29 (PT): status unchanged (STILL OPEN). **Every multiple of 3 is in $S$** (others). Two manuscripts in Chinese of the account yingqi-z20, https://github.com/yingqi-z20/congruent-polygon-dissections (commit 3aafb5bd, 27 December 2026, 06:04 UTC; unrefereed; automated assistance disclosed; read line by line by one reader of this project, no error found; finite certificate checked with an independent program), and a second proof checked by a proof assistant (not run by us), account dtq1997, https://github.com/dtq1997/polygon-dissection (commit f634e4a2, 27 December 2026, 16:36 UTC). The pieces are finite unions of triangles, in general not connected. Undecided for $n\le30$: 7, 11, 13, 14, 17, 19, 22, 23, 26, 28, 29. For $n=7$ there are drafts in the first repository that exclude special motions of the pieces (statements read, proofs not checked). The list of known elements in this block ($3k^2$, $6k^2$, $15k^2$, $30k^2$) is contained in the multiples of 3. Sheet N230 updated; see `catalog/recheck/sweep_2026_12_29/report_new_papers.md`, Section 2.
```

### N230: papers

**`paper/triangle-dissection/main.tex`, line 49.**

old:
```tex
is known to contain $k^2,2k^2,3k^2,5k^2,6k^2,10k^2,15k^2,30k^2$ for all $k\ge1$,
```
new:
```tex
is known to contain $k^2,2k^2,5k^2,10k^2$ for all $k\ge1$, every multiple of $3$ (public texts of others of 27~December 2026, one of them machine-checked),
```

**`paper/triangle-dissection/main.tex`, line 81.**

old:
```tex
S\supseteq\{k^2,2k^2,3k^2,5k^2,6k^2,10k^2,15k^2,30k^2:k\ge1\}\cup\{7j^2:j\ge36\},
```
new:
```tex
S\supseteq\{k^2,2k^2,5k^2,10k^2,3k:k\ge1\}\cup\{7j^2:j\ge36\},
```

**`paper/triangle-dissection/main.tex`, line 83.**

Inserted after
```tex
together with Laczkovich's multiples.
```
new text:
```tex
 That $3k\in S$ for every $k$ was proved in December 2026 in two unrefereed manuscripts of the account yingqi-z20 \cite{Lib} and, with other arrays of triangles and checked by a proof assistant, by the account dtq1997 \cite{DTQ} (note added on 29~December 2026); the pieces are finite unions of triangles, in general not connected. So $21\in S$, although $\Fb(7,21)=\emptyset$ by Theorem~\ref{thmA}(d).
```

**`paper/triangle-dissection/main.tex`, line 362.**

Insert before the line that contains
```tex
\bibitem[Dam25]{Dam}
```
the text
```tex
\bibitem[Lib26]{Lib} yingqi-z20 (name of the account), \emph{Dividing an equilateral triangle into $3q$ congruent parts, and all multiples of $3$} and \emph{An equilateral triangle can be divided into $3$ times any positive integer of congruent parts} (in Chinese; titles translated), unrefereed manuscripts, \url{https://github.com/yingqi-z20/congruent-polygon-dissections}, commit 3aafb5bd, 27~December 2026.

\bibitem[DTQ26]{DTQ} dtq1997 (name of the account), \emph{Congruent dissections of polygons}, \url{https://github.com/dtq1997/polygon-dissection}, commit f634e4a2, 27~December 2026.   % alphabetical places
```

**`paper/congruent-convex-pieces/main.tex`, line 109.**

old:
```tex
$n=5$ is possible with disconnected pieces \cite{Pat}, and $n=7$ is open.
```
new:
```tex
$n=5$ is possible with disconnected pieces \cite{Pat}, so is every multiple of $3$ by unrefereed texts of December 2026 \cite{Lib} (note added on 29~December 2026), and $n=7$ is open.
```

**`paper/congruent-convex-pieces/main.tex`, line 1020.**

Insert before the line that contains
```tex
\bibitem{Pat} M.~A.~Patrakeev
```
the text
```tex
% entry {Lib} as above
```

Optional: in `paper/triangle-dissection/main.tex`, line 63, "the first open case is $n=7$" stays right; among n ≤ 20 the undecided numbers are the same as before (line 83).

## 4. N108 — `problems/N108-fixed-points-of-the-projection-body-operator/problem.tex`

### N108: sentences changed on the sheet (11 places; line numbers of the new file)

**Line 39** (old file: 39).

old:
```tex
\textbf{Literature status:} STILL OPEN (see Section~\ref{sec:prev}).\\
```
new:
```tex
\textbf{Literature status:} STILL OPEN (see Section~\ref{sec:prev}); a preprint of O.~Abas \cite{Aba26a} (27~December 2026, unrefereed) reduces the question, in every dimension $d\ge3$, to real-analytic solutions with positive curvature.\\
```

**Line 43** (old file: 43).

old:
```tex
No regularity is assumed. Open: whether every strictly convex solution in $\R^3$ is an ellipsoid; for $d\ge4$, the classification beyond polytopes and bodies of revolution.
```
new:
```tex
No regularity is assumed. Open, after the later preprint \cite{Aba26a}, is one question for all $d\ge3$: is every real-analytic solution with positive curvature an ellipsoid?
```

**Line 102** (old file: 102).

old:
```tex
 homogeneous and intertwines rigid motions, balls are the only solutions of $\Phi^2K=\alpha K$ in a neighbourhood of the
 unit ball.
 \end{itemize}
```
new:
```tex
 homogeneous and intertwines rigid motions, balls are the only solutions of $\Phi^2K=\alpha K$ in a neighbourhood of the
 unit ball.
 \item Abas \cite[Theorem~1, Corollary~2]{Aba26b} (27~December 2026, unrefereed; statements read, proof not checked by us): for every $d\ge3$ and every convex body $K\subset\R^d$ that is close to an ellipsoid in the
 Banach--Mazur distance, the bodies $\Pi^{2j}K$ and $\Pi^{2j+1}K$, normalized to the volume of the ball, converge to an ellipsoid and to its polar, with a sharp exponential rate; so \emph{every solution of $\Pi^2K=cK$ close to an ellipsoid is an ellipsoid}.
 No regularity is assumed. For $d=3$ the statement on solutions is also in Section~\ref{sec:ours} (22~December).
 \end{itemize}
```

**Line 116** (old file: 113).

old:
```tex
generating measure has full support. For $d\ge4$ this is the best reduction that we know. For $d=3$ it says
```
new:
```tex
generating measure has full support. For $d\ge4$ this was the first such reduction known to us. For $d=3$ it says
```

**Line 117** (old file: 114).

old:
```tex
theorem in dimension three (22~December), which says in addition that these solutions are strictly convex.
\item \textbf{Best known now:} the reduction just described for all solutions; complete classification for polytopes \cite{Wei71}; near the ball (in the
curvature-function or $C^2$ sense) the only solutions of $\Pi^2K=cK$ are ellipsoids \cite{SZ17,Iva18}. Since
non-smooth bodies (Weil's products) are solutions, the task is a classification, not a rigidity statement for
ellipsoids.
```
new:
```tex
theorem in dimension three (22~December), which says in addition that these solutions are strictly convex.
\item \textbf{Analytic or split.} O.~Abas \cite{Aba26a} (27~December 2026, unrefereed) proves for every $d\ge3$ and every convex body $K\subset\R^d$ with $\Pi^2K=cK$, $c>0$, without any assumption of regularity:
 \begin{itemize}
 \item (Theorem~1) either $K$ is a linear image of a product of two solutions of lower dimension, or $h_K$ is real-analytic on $S^{d-1}$ and $\partial K$ is a real-analytic hypersurface with positive Gauss curvature. So (Corollary~2) \emph{the solutions are exactly
 the linear images of the products of centered segments, origin-symmetric planar bodies and real-analytic solutions of dimension at least $3$ with positive curvature}, and (Corollary~3) every solution with a boundary of class $C^1$ is real-analytic;
 \item (Theorem~5) the solutions with the symmetry $O(k)\times O(d-k)$, $1\le k<d$, are the ellipsoids and the products of two balls (for $k=1$: item (ix) of Section~\ref{sec:ours}); in $\R^3$ a solution with infinitely many linear symmetries is an ellipsoid or a linear image of a circular cylinder (Corollary~9.6);
 \item (Theorem~7) if $h_K$ or $h_{\Pi K}$ has finite angular degree about some axis (for $d=3$: only finitely many frequencies in the angle about the axis), then $K$ is an ellipsoid of revolution or a product $L\times[-a,a]$.
 \end{itemize}
 Whether every real-analytic solution is an ellipsoid is stated there as an open question (Section~11). Two readers of this project read the proof of Theorem~1 and found no gap; it has not been audited. For $d=3$ Theorem~1 contains our theorem of 22~December and adds the analyticity and the positive
 curvature. The splitting in \cite{Vaz26} is older; new in \cite{Aba26a} are, for every $d$, the analyticity and the curvature, the symmetry $O(k)\times O(d-k)$ with $2\le k\le d-2$, and Theorem~7. Our results on solutions close to a direct sum are not contained there.
\item \textbf{Best known now:} the description of all solutions up to the real-analytic ones \cite{Aba26a}; complete classification for polytopes \cite{Wei71}; close to an ellipsoid in the Banach--Mazur distance the only solutions are ellipsoids
(\cite{Aba26b}; for $d=3$ also Section~\ref{sec:ours}; in the curvature-function or $C^2$ sense \cite{SZ17,Iva18}). Since
non-smooth bodies (Weil's products) are solutions, the task is a classification, not a rigidity statement for
ellipsoids.
```

**Line 142** (old file: 130).

old:
```tex
\section{Our progress}
```
new:
```tex
\section{Our progress}\label{sec:ours}
```

**Line 156** (old file: 144).

old:
```tex
an ellipsoid? This is true for bodies of revolution, by (ix), and for all bodies close to an ellipsoid; and no strictly convex solution is close to a prism whose base is not a parallelogram (see below).
```
new:
```tex
an ellipsoid? This is true for bodies of revolution, by (ix), and for all bodies close to an ellipsoid; and no strictly convex solution is close to a prism whose base is not a parallelogram (see below). By the later preprint \cite{Aba26a} the solutions in (b) are
real-analytic with positive curvature.
```

**Line 340** (old file: 327).

old:
```tex
\noindent\emph{Still open.} In $\R^3$: whether every strictly convex solution of $\Pi^2K=cK$ is an ellipsoid. This is known for bodies of revolution and for bodies that are close to an ellipsoid in the Banach--Mazur distance, and no strictly convex solution is close to a prism whose base is not a parallelogram; for other bodies without symmetry we only know that such a
solution is smooth and that $S_K$ and $S_{\Pi K}$ have full support and vanish on great circles. For (FP) it is enough to study $\Pi K=\lambda K$ and $\Pi K=\lambda R_{\pi/n}K$ with $R_{2\pi/n}K=K$. In $\R^d$, $d\ge4$: the classification beyond polytopes \cite{Wei71} and bodies of revolution; by \cite{Vaz26} it is enough to describe the smooth solutions whose generating measure has full support. By the result on direct sums, with all segments put together in one cube, the solutions close to a direct sum are known if those close to its summands are known. Not settled here are the solutions close to a cube of dimension at least $3$, to a ball of dimension at least $4$ (in the
Banach--Mazur distance; under regularity assumptions see \cite{SZ17,Iva18}), and to other solutions of dimension at least $3$ that are not direct sums, if there are any.
```
new:
```tex
\noindent\emph{Still open.} One question, the same in every dimension $d\ge3$: \emph{is every solution of $\Pi^2K=cK$ in $\R^d$ whose support function and boundary are real-analytic, with positive Gauss curvature, an ellipsoid?} If the preprint \cite{Aba26a} is correct, nothing else is left: by its Corollary~2 a positive answer
for all $d\ge3$ means that the solutions are exactly the linear images of the products of centered segments, origin-symmetric planar bodies and balls. The answer is yes in the following cases: for bodies of revolution (item (ix)) and for all bodies with the symmetry $O(k)\times O(d-k)$ \cite[Theorem~5]{Aba26a}; if $h_K$ or $h_{\Pi K}$ has
finite angular degree about some axis \cite[Theorem~7]{Aba26a}; and for all bodies that are close to an ellipsoid in the Banach--Mazur distance (for $d=3$ see above, for every $d\ge3$ \cite[Corollary~2]{Aba26b}). In $\R^3$ a real-analytic solution that is not an ellipsoid would satisfy $\frac{3\pi^2}4|K|<c<8|K|$ (Section~\ref{sec:prev}), and it cannot
be close to a prism whose base is not a parallelogram; for (FP) it is enough to study $\Pi K=\lambda K$ and $\Pi K=\lambda R_{\pi/n}K$ with $R_{2\pi/n}K=K$. By the result on direct sums, with all segments put together in one cube, the solutions close to a direct sum are known if those close to its summands are known. We do not know whether real-analytic
solutions can be close to a cube of dimension at least $3$.
```

**Line 348** (old file: 333).

old:
```tex
which we did not know; the strict convexity, that is, that the two measures vanish on great circles, is new as far as we can tell.
```
new:
```tex
which we did not know; the strict convexity, that is, that the two measures vanish on great circles, was new as far as we can tell. The later preprints of O.~Abas \cite{Aba26a,Aba26b} (27~December 2026) contain the theorem in dimension three in a stronger form, item (ix), and the result on bodies close to an ellipsoid.
```

**Line 366** (old file: 351).

Inserted after
```tex
\begin{thebibliography}{FNRZ10}
```
new text:
```tex
\bibitem[Aba26a]{Aba26a} O.~Abas, \emph{Fixed points of the second projection body operator are analytic or split}, preprint, 27~December 2026, 42~pp., DOI 10.5281/zenodo.25693580 (unrefereed; automated assistance with the exposition and the bibliography disclosed by the author).
\bibitem[Aba26b]{Aba26b} O.~Abas, \emph{Iterated projection bodies near ellipsoids: sharp convergence rate without regularity assumptions}, preprint, 27~December 2026, DOI 10.5281/zenodo.25693637 (unrefereed).
```

**Line 403** (old file: 386).

old:
```tex
18~December 2026 (not accessible on 28~December 2026).\par}
```
new:
```tex
18~December 2026 (no longer public on 29~December 2026).\par}
```

### N108: proposal for `problems.yaml`

Field `our_status` (line 3963), one place.

old:
```text
for d ≥ 4 this is the best known reduction.
```
new:
```text
for d ≥ 4 this was the first such reduction known to us; O. Abas has a stronger one, see below.
```

Field `our_status` (line 3963), one place.

old:
```text
So in ℝ³ one question is left: is every strictly convex solution an ellipsoid?
```
new:
```text
So in ℝ³ one question is left: is every strictly convex solution an ellipsoid? (By the later text of O. Abas named below such a solution is real-analytic with positive curvature.)
```

Field `our_status` (line 3963), one place.

old:
```text
Open: in ℝ³, strictly convex solutions without symmetry, also near parallelepipeds; for d ≥ 4, the classification beyond polytopes and bodies of revolution, and the solutions close to cubes of dimension at least 3 and to balls of dimension at least 4, also as summands
```
new:
```text
Two later preprints of O. Abas (27 December 2026, unrefereed). (1) For every d ≥ 3 each solution is a linear image of a product of segments, planar symmetric bodies and solutions of dimension at least 3 that are real-analytic with positive curvature (proof of this theorem read by two readers of this project, no gap found, not audited); solutions with the symmetry O(k) × O(d − k) are ellipsoids or products of two balls (statement read). (2) For every d ≥ 3 the solutions close to an ellipsoid are ellipsoids (statement read, proof not checked; for d = 3 also proved here). Open, one question for every d ≥ 3: is every real-analytic solution with positive curvature an ellipsoid?
```

`status_refs`, label in line 3978.

old:
```text
A. Vázquez, public repository (18 December 2026, unrefereed;
```
new:
```text
A. Vázquez, public repository (18 December 2026, no longer public on 29 December 2026; unrefereed;
```

`status_refs`: add
```yaml
  - label: O. Abas, Fixed points of the second projection body operator are analytic or split, preprint (27 December 2026, unrefereed; automated assistance disclosed by the author; proof of Theorem 1 read by two readers of this project) — for every d ≥ 3 each solution is a linear image of a product of segments, planar symmetric bodies and real-analytic solutions of dimension ≥ 3 with positive curvature
    url: https://doi.org/10.5281/zenodo.25693580
    locator: Thm 1, Cor. 2; Thms 5, 7
  - label: 'O. Abas, Iterated projection bodies near ellipsoids: sharp convergence rate without regularity assumptions, preprint (27 December 2026, unrefereed; not checked by this project) — for every d ≥ 3 every solution close to an ellipsoid is an ellipsoid'
    url: https://doi.org/10.5281/zenodo.25693637
    locator: Thm 1, Cor. 2
```

### N108: proposal for the openness block

`catalog/openness/D_convex.md`, new line after line 206:
```markdown
- 2026-12-29 (PT), N108: status unchanged (STILL OPEN), but the question is smaller. O. Abas, *Fixed points of the second projection body operator are analytic or split*, preprint of 27 December 2026, DOI 10.5281/zenodo.25693580 (42 pp., unrefereed; automated assistance disclosed; proof of Theorem 1 read by two automated readers of this project, no gap found, not audited): for every d ≥ 3 each solution of Π²K = cK is a linear image of a product of segments, centrally symmetric planar bodies and real-analytic solutions of dimension ≥ 3 with positive curvature (Theorem 1, Corollary 2); solutions with the symmetry O(k)×O(d−k) are ellipsoids or products of two balls (Theorem 5). Companion of the same day, DOI 10.5281/zenodo.25693637 (statements read): for every d ≥ 3 solutions near an ellipsoid are ellipsoids. What is left is one question for all d ≥ 3: is every real-analytic solution with positive curvature an ellipsoid? The repository with the text of 18 December (line of 2026-12-22, 16:54 PT) is no longer public on 29 December 2026.
```

### N108: papers

**`paper/projection-body-fixed-points-3d/main.tex`, line 146.**

Inserted after
```tex
We learned of this text after the present paper had been completed.
```
new text:
```tex
 (Note added on 29~December 2026: a later preprint of Abas \cite[Theorem~1, Corollary~2]{Aba26a}, of 27~December 2026 and not refereed, proves for every $d\ge3$ that each solution of \eqref{eq:P2} is a linear image of a product of segments, centrally symmetric planar bodies and solutions of dimension at least $3$ that are real-analytic with positive curvature. Two automated readers of this project have read the proof of Theorem~1 and found no gap. For $d=3$ this contains Theorem~\ref{thm:main} and adds the analyticity and the curvature. A second preprint \cite[Corollary~2]{Aba26b}, not checked by us, proves for every $d\ge3$ that solutions close to an ellipsoid are ellipsoids; for $d=3$ see Theorem~\ref{thm:near}.)
```

**`paper/projection-body-fixed-points-3d/main.tex`, line 164.**

old:
```tex
by \cite{Vaz26} it remains to describe the smooth solutions whose generating measure has full support.
```
new:
```tex
by \cite{Vaz26} it remains to describe the smooth solutions whose generating measure has full support, and by \cite{Aba26a} the question is, for every $d\ge3$, whether the real-analytic solutions with positive curvature are ellipsoids.
```

**`paper/projection-body-fixed-points-3d/main.tex`, line 710.**

Insert before the line that contains
```tex
\bibitem[AIM]{AIM}
```
the text
```tex
\bibitem[Aba26a]{Aba26a} O.~Abas, \emph{Fixed points of the second projection body operator are analytic or split}, unrefereed preprint, 27~December 2026, DOI 10.5281/zenodo.25693580.

\bibitem[Aba26b]{Aba26b} O.~Abas, \emph{Iterated projection bodies near ellipsoids: sharp convergence rate without regularity assumptions}, unrefereed preprint, 27~December 2026, DOI 10.5281/zenodo.25693637.
```

**`paper/projection-body-fixed-points/main.tex`, line 1330.**

old:
```tex
In $\R^3$: whether every strictly convex solution is an ellipsoid. In $\R^d$, $d\ge4$: the classification of the solutions that are neither polytopes nor bodies of revolution.
```
new:
```tex
One question for every $d\ge3$: is every solution that is real-analytic with positive curvature an ellipsoid? By an unrefereed preprint of Abas \cite[Corollary~2]{Aba26a} of 27~December 2026 every solution is a linear image of a product of segments, centrally symmetric planar bodies and solutions of this kind of dimension at least $3$.
```

**`paper/projection-body-fixed-points/main.tex`, line 1399.**

Insert before the line that contains
```tex
\bibitem[BK68]{BK68}
```
the text
```tex
% entry [Aba26a] as above
```

**`paper/busemann-petty-revolution/main.tex`, line 134.**

old:
```tex
there the products of two balls are further solutions \cite[Corollary~3.5]{PB}.
```
new:
```tex
there the products of two balls are further solutions \cite[Corollary~3.5]{PB}, and by an unrefereed preprint of Abas \cite[Theorem~5]{Aba26a} (27~December 2026, not checked by us) these products and the ellipsoids are all solutions.
```

**`paper/busemann-petty-revolution/main.tex`, line 592.**

Insert before the line that contains
```tex
\bibitem[ANRY21]{ANRY21}
```
the text
```tex
% entry [Aba26a] as above
```

The results of the companion preprint (Theorem 1, Corollary 2) and Theorem `thm:near` of `projection-body-fixed-points-3d` were compared only in their statements.

## 5. N122 — `problems/N122-the-blaschke-lebesgue-problem-in-dimensions-n-3/problem.tex`

### N122: sentences changed on the sheet (10 places; line numbers of the new file)

**Line 44** (old file: 44).

old:
```tex
the first half of a problem of Schramm (1988). Moreover $0.7919<r_\infty<0.8908$, where the upper bound is known \cite{ABNPR25}.
```
new:
```tex
the first half of a problem of Schramm (1988). We prove $r_\infty>0.7919$; the best bounds now are $0.85607<r_\infty<0.8908$, where the lower bound is due to L.~Eriksson \cite{Er26b}
(26~December 2026, unrefereed, later than our result) and the upper bound to \cite{ABNPR25}.
```

**Line 145** (old file: 144).

old:
```tex
Schramm's question. We found no earlier improvement of Schramm's lower bound for large $n$.
```
new:
```tex
Schramm's question. We found no improvement of Schramm's lower bound for large $n$ that is older than ours of 22~December 2026 (Theorem~2 in Section~\ref{sec:our}: $r_\infty>0.7919$).
\item \textbf{The best lower bound for large $n$.} L.~Eriksson \cite[Theorem~1]{Er26b} (26~December 2026, unrefereed): the limit $r_\infty$ exists, $0.85607<r_\infty<0.890712$, and
\[
\mathrm{Vol}(K)>\tfrac1{\sqrt2}\,r_\infty^n\,\mathrm{Vol}(\mathbb B^n)\quad\text{for every body $K\subset\R^n$ of constant width $2$ and every $n\ge1$.}
\]
He also proves a formula for $r_\infty$ in terms of Gaussian integrals of Legendre transforms (Theorem~6) and a criterion, in the form of one integral inequality, for $r_\infty=0.89071\ldots$, the rate of the known examples (Corollary~9). The value of $r_\infty$ and
the monotonicity of $(r_n)$ are left open there. A reader of this project read the proof of the lower bound, recomputed the constants and found no gap. The existence of the limit was recorded here on 22~December. An earlier text of the
same author \cite{Er26a} (23~December 2026) has the base $0.8554$: $\mathrm{Vol}(K)>\frac12\bigl(\frac{4277}{5000}\bigr)^n\,\mathrm{Vol}(\mathbb B^n)$ for every $n$ (statement read, proof not checked by us).
```

**Line 156** (old file: 148).

old:
```tex
existence of the limit is not known. For $w=\frac\pi2$ the minimum of $\mu_n(K)/\mu_n(S^n)$ is $2^{-n-1}$, attained by orthants: Radchenko
\cite{Rad26} (unrefereed; not checked by this project).
```
new:
```tex
existence of the limit is not known. For $w=\frac\pi2$ the minimum of $\mu_n(K)/\mu_n(S^n)$ is $2^{-n-1}$, attained by orthants: Radchenko
\cite{Rad26} (unrefereed; not checked by this project). This was a conjecture of K.~Bezdek \cite[Conjecture~1.6]{Bez12}; F.~Nazarov had asked for the minimum in 2018, in the form of self-dual cones in $\R^n$ with large $n$, with the lower bound $(\sqrt2+1)^{-n}$ \cite{MO18}.
```

**Line 159** (old file: 151).

old:
```tex
not checked by this project) states $0.206553<m_4(1)<0.221836$. The upper bound comes from a body with the symmetries of a regular
simplex.
```
new:
```tex
not checked by this project) states $0.206553<m_4(1)<0.221836$. The upper bound comes from a body with the symmetries of a regular
simplex. L.~Eriksson \cite[Theorem~1]{Er26c} (24~December 2026, unrefereed, computer-assisted; statement read, not checked by us) has the better lower bound $m_4(1)>\frac{843}{1250}\cdot\frac{\pi^2}{32}=0.208001\ldots$
```

**Line 170** (old file: 162).

old:
```tex
satisfies $0.7919<r_\infty<0.8908$ (Section~\ref{sec:our}), and whether $(r_n)$ is decreasing.
```
new:
```tex
satisfies $0.85607<r_\infty<0.8908$ (\cite{Er26b,ABNPR25}; see also Section~\ref{sec:our}), and whether $(r_n)$ is decreasing.
```

**Line 199** (old file: 191).

Inserted after
```tex
\noindent So the minimal volume is $(r_\infty+o(1))^n\kappa_n$ with $0.7919<r_\infty<0.8908$, and Schramm's lower bound
$\sqrt3-1=0.7320\ldots$ is not the exponential rate.
```
new text:
```tex
 (The later text \cite{Er26b} improves $0.7919$ to $0.85607$.)
```

**Line 305** (old file: 297).

old:
```tex
\noindent\emph{Novelty.} All this is new as far as we can tell, except that for $w=\frac\pi2$ Theorem~3 is contained in \cite{Rad26}.
```
new:
```tex
\noindent\emph{Novelty.} All this was new as far as we can tell on 22~December 2026, except that for $w=\frac\pi2$ Theorem~3 is contained in \cite{Rad26}. Since then \cite{Er26b} (26~December 2026) has given another proof of the existence of the limit,
also by products of bodies, another formula for $r_\infty$, and a better bound than Theorem~2.
```

**Line 330** (old file: 321).

Inserted before
```tex
\bibitem[CFG91]{CFG91} H.~T.~Croft
```
new text:
```tex
\bibitem[Bez12]{Bez12} K.~Bezdek, \emph{Illuminating spindle convex bodies and minimizing the volume of spherical sets of constant width}, Discrete Comput. Geom. \textbf{47}
(2012), 275--287, DOI 10.1007/s00454-011-9369-1; arXiv:1102.1194.
```

**Line 342** (old file: 331).

Inserted before
```tex
\bibitem[Gru07]{Gru07} P.~M.~Gruber
```
new text:
```tex
\bibitem[Er26a]{Er26a} L.~Eriksson, \emph{A volume lower bound for bodies of constant width in high dimensions}, working paper ARR-2026-7M1JYH0T5R8V1BC2, version~1, 23~December 2026
(not refereed; automated assistance disclosed by the author), DOI 10.5281/zenodo.25660770, \url{https://airr.science/papers/ARR-2026-7M1JYH0T5R8V1BC2/}.
\bibitem[Er26b]{Er26b} L.~Eriksson, \emph{The limit of minimum effective radii for bodies of constant width}, working paper ARR-2026-6ZP38XJ71V8SEVX8, version~1, 26~December 2026
(not refereed; automated assistance disclosed by the author), \url{https://airr.science/papers/ARR-2026-6ZP38XJ71V8SEVX8/}.
\bibitem[Er26c]{Er26c} L.~Eriksson, \emph{A volume bound above $0.208$ in the four-dimensional Blaschke--Lebesgue problem}, working paper ARR-2026-2THC504BNX8GHA1Q, version~1, 24~December 2026
(not refereed; automated assistance disclosed by the author), \url{https://airr.science/papers/ARR-2026-2THC504BNX8GHA1Q/}.
```

**Line 360** (old file: 343).

Inserted before
```tex
\bibitem[Nis27]{Nis27} A.~Nishioka
```
new text:
```tex
\bibitem[MO18]{MO18} F.~Nazarov (user fedja), \emph{What is the minimal volume of the intersection of a self-dual cone and the unit ball?}, MathOverflow, question 298653 (24~April 2018),
\url{https://mathoverflow.net/questions/298653}.
```

### N122: proposal for `problems.yaml`

Field `our_status` (line 4589), one place.

old:
```text
the upper bound is due to Arman, Bondarenko, Nazarov, Prymak and Radchenko.
```
new:
```text
the upper bound is due to Arman, Bondarenko, Nazarov, Prymak and Radchenko. The best lower bound now is r_∞ > 0.85607, by a later text of L. Eriksson (26 December 2026, unrefereed; proof of the bound read by one reader of this project), who also shows that every body of constant width 2 in ℝⁿ has more than r_∞ⁿ/√2 times the volume of the unit ball, for every n.
```

`status_refs`: add
```yaml
  - label: 'L. Eriksson, The limit of minimum effective radii for bodies of constant width, working paper, version 1 (26 December 2026; not refereed; automated assistance disclosed by the author; proof of the lower bound read by one reader of this project): r_∞ exists and 0.85607 < r_∞ < 0.890712; volume bound for every n'
    url: https://airr.science/papers/ARR-2026-6ZP38XJ71V8SEVX8/
    locator: Thm 1
  - label: 'L. Eriksson, A volume lower bound for bodies of constant width in high dimensions, working paper, version 1 (23 December 2026; not refereed; not checked by this project): r_n > 0.8554·2^(−1/n)'
    url: https://doi.org/10.5281/zenodo.25660770
```

### N122: proposal for the openness block

`catalog/openness/D_convex.md`, new line after line 525:
```markdown
- 2026-12-29 (PT): status unchanged (n = 3 solved, every fixed n ≥ 4 open). Better lower bound for large n: L. Eriksson, *The limit of minimum effective radii for bodies of constant width*, working paper ARR-2026-6ZP38XJ71V8SEVX8, version 1, 26 December 2026 (https://airr.science/papers/ARR-2026-6ZP38XJ71V8SEVX8/; not refereed; automated assistance disclosed; proof of the lower bound read by one reader of this project), Theorem 1: r_∞ > 0.85607 (ours of 22 December: 0.7919), and Vol K > 2^{−1/2}·r_∞ⁿ·κ_n for every body K of constant width 2 and every n. Earlier text of the same author, 23 December 2026, DOI 10.5281/zenodo.25660770: base 0.8554 (not checked). For n = 4 on the sphere he has m₄(1) > 0.208001… (24 December 2026, computer-assisted, not checked). Radchenko's theorem for the width π/2 was conjectured by K. Bezdek (Discrete Comput. Geom. 47 (2012), Conjecture 1.6); F. Nazarov had asked for the minimum on MathOverflow (question 298653, 24 April 2018).
```

`catalog/openness/D_convex.md`, line 500 (status line of the block; needed because the new line is now the last one): "see the last line of this block" becomes "see the lines of 2026-12-22 in this block".

### N122: papers

**`paper/constant-width-minimal-volume/main.tex`, line 85.**

old:
```tex
and we found no later improvement in high dimensions.
```
new:
```tex
and we found no improvement in high dimensions that is older than this paper. (Note added on 29~December 2026: two later texts of L.~Eriksson, not refereed, have better bounds, namely $|K|>\frac12\,0.8554^n\kappa_n$ for every body $K\subset\R^n$ of constant width $2$ and every $n$ \cite{Er26a}, 23~December 2026, and $r_\infty>0.85607$ with $|K|>2^{-1/2}r_\infty^n\kappa_n$ \cite[Theorem~1]{Er26b}, 26~December 2026. The second text also contains another proof of the existence of the limit and another formula for it.)
```

**`paper/constant-width-minimal-volume/main.tex`, line 670.**

old:
```tex
We know $0.7919<r_\infty<0.8908$.
```
new:
```tex
We know $0.7919<r_\infty<0.8908$ by the results above; the best lower bound now is $0.85607$ \cite{Er26b}.
```

**`paper/constant-width-minimal-volume/main.tex`, line 112.**

old:
```tex
as Bezdek had conjectured (see \cite[Section~1]{HPS26})
```
new:
```tex
as Bezdek had conjectured \cite[Conjecture~1.6]{Bez12} (see also \cite[Section~1]{HPS26})
```

**`paper/constant-width-minimal-volume/main.tex`, line 698.**

Insert before the line that contains
```tex
\bibitem[DZ26]{DZ26}
```
the text
```tex
\bibitem[Bez12]{Bez12}
K.~Bezdek, \emph{Illuminating spindle convex bodies and minimizing the volume of spherical sets of constant width}, Discrete Comput. Geom. \textbf{47} (2012), 275--287; arXiv:1102.1194.

\bibitem[Er26a]{Er26a}
L.~Eriksson, \emph{A volume lower bound for bodies of constant width in high dimensions}, unrefereed working paper, 23~December 2026, DOI 10.5281/zenodo.25660770.

\bibitem[Er26b]{Er26b}
L.~Eriksson, \emph{The limit of minimum effective radii for bodies of constant width}, unrefereed working paper ARR-2026-6ZP38XJ71V8SEVX8, 26~December 2026, \url{https://airr.science/papers/ARR-2026-6ZP38XJ71V8SEVX8/}.
```

The abstract of `paper/constant-width-minimal-volume` (line 39) stays true. If a sentence is wanted there: after "so the limit is larger than Schramm's lower bound $\sqrt3-1=0.7320\ldots$." add "(A later text of L.~Eriksson has $r_\infty>0.85607$.)"

## 6. N164 — `problems/N164-global-regularity-or-blow-up-for-supercritical-d/problem.tex`

### N164: sentences changed on the sheet (7 places; line numbers of the new file)

**Line 37** (old file: 37).

old:
```tex
question itself, without a force, stays open for every $\alpha\in(0,\frac12)$ (see Section~\ref{sec:ours}).
```
new:
```tex
question itself, without a force, stays open for every $\alpha\in(0,\frac12)$ (see Section~\ref{sec:ours}). A later preprint of K.~Dilker \cite{Dil26} (29~December 2026, a ``proposed proof'') has blow-up with a rougher force for all $0<\alpha<\frac14$.
```

**Line 74** (old file: 74).

Inserted after
```tex
Lucas-Manch\'on and Mart\'inez-Zoroa \cite{CDLM26} for generalized SQG equations without dissipation whose velocity is more singular by $\gamma\in(0,1)$ derivatives. They write that SQG ($\gamma=0$) is out of the scope of their approach.
```
new text:
```tex
\item \emph{Blow-up with a force for all $0<\alpha<\frac14$.} K.~Dilker \cite[Theorem~1.1]{Dil26} (29~December 2026, unrefereed; later than the theorem in Section~\ref{sec:ours}, which was recorded on 22~December): for every $0<\alpha<\frac14$ there are $\beta\in(1-2\alpha,1)$, a time $T<\infty$, a force $f\in C^\infty(\R^2\times[0,T))$
with $\int_0^T(\|f\|_{C^\beta}+\|f\|_{L^2})\,dt<\infty$ and a smooth solution on $\R^2\times[0,T)$ with a datum in $C_c^\infty(\R^2)$ and $\int_0^T\|\nabla\theta\|_\infty\,dt=\infty$. The norm of the force, the time $T$ and $\sup_t\|\theta\|_{L^\infty\cap L^2}$ can be arbitrarily small. For every $\beta'<1-4\alpha$ one can
also have $f\in C([0,T];C^{\beta'})$ (Remark~9.1 there). The text calls itself a proposed proof, was produced by automated tools, and says that no human expert has checked it. A reader of this project read it once from beginning to end and saw no gap; this was not a line-by-line check. The equation without a force is not touched.
\item \emph{Without a force: loss of regularity from rough data.} C\'ordoba and Mart\'inez-Zoroa \cite[Theorem~1.1]{CMZ24}: for every $\alpha\in(0,\frac12)$ and $\beta\in(1,2-2\alpha)$ there are arbitrarily small data in $H^\beta$ whose solutions are smooth for $t>0$, while the $H^\beta$ norm is
unbounded as $t\to0$. The datum is not smooth, so this is not the breakdown asked for.
\item \emph{Without a force: a first singular time.} J.~Xu \cite{Xu26a,Xu26b} (26~December 2026, unrefereed, abstracts read): a necessary condition on the spectrum at a first loss of smoothness, further classes of large data with global smooth solutions, and for $\frac13\le\alpha<\frac12$ a bound for the dimension of the singular set.
The first paper says that the existence of a singular solution and global regularity for arbitrary smooth data remain open.
```

**Line 136** (old file: 129).

old:
```tex
the force avoids this difficulty. The strips and the slowly growing wave of the other proof are due to Silvestre \cite{Sil26}. The theorem is new as far as we can tell (searches of Dec.~22, 2026): we found no earlier construction of a singularity for the SQG equation itself with a force, with or
without dissipation.
```
new:
```tex
the force avoids this difficulty. The strips and the slowly growing wave of the other proof are due to Silvestre \cite{Sil26}. The theorem was new as far as we can tell when it was recorded (22~December 2026): we found no earlier construction of a singularity for the SQG equation itself with a force, with or
without dissipation. The later text of Dilker \cite{Dil26} (29~December 2026), which also inserts Silvestre's strips by a force, covers the much larger range $0<\alpha<\frac14$, but with a rougher force: in $L^1(0,T;C^\beta)$ with some $\beta<1$, or continuous in time with values in $C^{\beta'}$, $\beta'<1-4\alpha$.
Our force is continuous in time with values in $C^{1,\epsilon}$. So neither theorem contains the other. For the torus, for forces in $C([0,T];C^{1,\epsilon})$ and for small $\alpha$ our theorem is the only one that we know.
```

**Line 141** (old file: 133).

old:
```tex
(2) The theorem with a force for $\alpha$ that are not extremely small, for instance for all
$\alpha<\frac12$. (3)
```
new:
```tex
(2) The theorem with a force that is continuous up to the time $T$ with values in $C^{1,\epsilon}$, for $\alpha$ that are not extremely small. For rougher forces the range $0<\alpha<\frac14$ is treated in \cite{Dil26} (proposed proof); for $\frac14\le\alpha<\frac12$ we know no
blow-up with any force of subcritical regularity, that is, in $L^1(0,T;C^\beta)$ with $\beta>1-2\alpha$. (3)
```

**Line 175** (old file: 167).

Inserted before
```tex
\bibitem{CMZ26} D.~C\'ordoba, L.~Mart\'inez-Zoroa, F.~Zheng
```
new text:
```tex
\bibitem{CMZ24} D.~C\'ordoba, L.~Mart\'inez-Zoroa, \emph{Global unique solutions with instantaneous loss of regularity for SQG with fractional diffusion}, Ann.\ PDE \textbf{10} (2024), no.~2, Paper No.~21; arXiv:2303.07178.
```

**Line 178** (old file: 169).

Inserted before
```tex
\bibitem{LR} D.~Li, J.~Rodrigo
```
new text:
```tex
\bibitem{Dil26} K.~Dilker, \emph{Finite-time blow-up for the supercritical dissipative surface quasi-geostrophic equation with a force: a proposed proof}, preprint, version~1, 29~December 2026 (03:40~UTC), 31~pp., Zenodo, DOI 10.5281/zenodo.25731838. Unrefereed; produced by automated tools, as the author states.
```

**Line 180** (old file: 170).

old:
```tex
93--141; arXiv:1308.0640.
\end{thebibliography}
```
new:
```tex
93--141; arXiv:1308.0640.
\bibitem{Xu26a} J.~Xu, \emph{Terminal spectra and large global solutions for supercritical dissipative SQG}, Hexagon preprint 2612.08256v1 (26~December 2026), 46~pp.; unrefereed.
\bibitem{Xu26b} J.~Xu, \emph{Moving cylinders and partial regularity for supercritical dissipative SQG}, Hexagon preprint 2612.08305v1 (26~December 2026), 26~pp.; unrefereed.
\end{thebibliography}
```

### N164: proposal for `problems.yaml`

Field `our_status` (line 6289), one place.

old:
```text
New as far as we can tell; the scheme with infinitely many layers
```
new:
```text
New as far as we can tell when it was recorded (22 December 2026); the scheme with infinitely many layers
```

Field `our_status` (line 6289), one place.

old:
```text
Open: the equation without a force; larger α with a force; forces that are smooth up to the time T.
```
new:
```text
A later preprint of K. Dilker (29 December 2026, unrefereed, called a proposed proof by its author; read once by a reader of this project, no gap seen) has blow-up with a small force for all 0 < α < 1/4, but the force is rougher: in L¹(0,T; C^β) with some β < 1. Neither theorem contains the other. Open: the equation without a force; a force bounded in C^{1,ε} for larger α; any force of subcritical regularity for 1/4 ≤ α < 1/2; forces that are smooth up to the time T.
```

`status_refs`: add
```yaml
  - label: K. Dilker, preprint, version 1 (29 December 2026, 03:40 UTC; unrefereed, a proposed proof produced by automated tools; read once by a reader of this project) — blow-up with a force for all 0 < α < 1/4
    url: https://doi.org/10.5281/zenodo.25731838
    locator: Theorem 1.1, Remark 9.1
  - label: 'D. Córdoba, L. Martínez-Zoroa, Ann. PDE 10 (2024), no. 2, Paper No. 21 — without a force: rough data in H^β, 1 < β < 2 − 2α, with instantaneous loss of regularity; the solutions are smooth for t > 0'
    url: https://arxiv.org/abs/2303.07178
    locator: Theorem 1.1
  - label: 'J. Xu, Hexagon preprints 2612.08256 and 2612.08305 (26 December 2026, unrefereed; abstracts read) — without a force: a condition at a first singular time, large global solutions, partial regularity for 1/3 ≤ α < 1/2'
    url: https://hexagonmath.org/2612.08256
```

### N164: proposal for the openness block

`catalog/openness/F_operators_pde.md`, new line after line 48:
```markdown
- 2026-12-29 (PT): status unchanged, STILL OPEN. **With a force:** K. Dilker, *Finite-time blow-up for the supercritical dissipative surface quasi-geostrophic equation with a force: a proposed proof*, version 1, 29 December 2026, 03:40 UTC, DOI 10.5281/zenodo.25731838 (unrefereed; produced by automated tools; read once by a reader of this project, no gap seen), Theorem 1.1: blow-up on $\mathbb R^2$ for every $0<\alpha<\frac14$ with a small force in $L^1(0,T;C^\beta)$, $1-2\alpha<\beta<1$; Remark 9.1: also with a force in $C([0,T];C^{\beta'})$ for $\beta'<1-4\alpha$. Our theorem (22 December 2026) has very small $\alpha$ and a smoother force, in $C([0,T];C^{1,\varepsilon})$ on $\mathbb T^2$; neither contains the other. **Without a force** (no blow-up): D. Córdoba, L. Martínez-Zoroa, Ann. PDE 10 (2024), no. 2, Paper No. 21 (arXiv:2303.07178), Theorem 1.1, rough data with instantaneous loss of regularity; J. Xu, Hexagon 2612.08256 and 2612.08305 (26 December 2026, unrefereed, abstracts read), a condition at a first singular time and partial regularity for $\frac13\le\alpha<\frac12$.
```

### N164: papers

There is no paper on this problem.

## 7. N225 — `problems/N225-large-components-and-component-count-variance-fo/problem.tex`

### N225: sentences changed on the sheet (6 places; line numbers of the new file)

**Line 42** (old file: 42).

old:
```tex
asymptotically normal; at all other levels the variance is $o(R^3)$. At the nodal level $\ell=0$, the case of the question, it lies between $c\,R$ and $C\,R^{5/2}$ for
large $R$ (before: $R^\eta$ with a small unquantified $\eta>0$, and $R^{7/2}$), and its order remains open.
```
new:
```tex
asymptotically normal; at all other levels the variance is $o(R^3)$. At the nodal level $\ell=0$, the case of the question, it lies between $c\,R$ and $C\,R^{5/2}$ for
large $R$ (before: $R^\eta$ with a small unquantified $\eta>0$, and $R^{7/2}$), and its order remains open. (Later unrefereed texts of others show that $\nu$ is also differentiable at $0$, and that the levels close to $0$ are not exceptional; see Section~\ref{sec:prev}.)
```

**Line 97** (old file: 97).

Inserted before
```tex
\item \emph{What the literature leaves open:} Q5; Q2 beyond short-range fields,
```
new text:
```tex
\item \emph{Random plane wave: densities at and near the level $0$, second chaos on the sphere (December 2026).} These three texts are not refereed. They do not settle Q2 at the nodal level or Q5. (Theorem~A below was recorded on 22~December 2026.)
\begin{itemize}
\item B.~Chen \cite{Che26} (public text of 26~December 2026): let the field with covariance $J_0(|x-y|)$ be conditioned to have a saddle with the value $0$ at a given point (Palm law, with the weight $|\det\nabla^2F|$). Then almost surely it is not a \emph{four-arm saddle}: the two positive sectors at the saddle or the
two negative ones are joined in $\{F>0\}$ or in $\{F<0\}$. By \cite[Corollary~2.18]{BMM20} and \cite{MRV23} it follows that the mean numbers $\nu(\ell)$ of components of $\{F\ge\ell\}$ and of $\{F=\ell\}$ per unit area are continuously differentiable on the whole line, also at $\ell=0$, with $\nu'(0)=\frac1{8\pi\sqrt{2\pi}}$ and
$\nu'(0)=0$, respectively. (Before, and in Theorem~A(a) below: on $\R\setminus\{0\}$.) One reader of this project read the proof once and saw no gap; it is not audited. The theorem does not exclude an infinite nodal line.
\item Zh.~Wang \cite{Wan26} (29~December 2026; statements read, proof not checked by us): for the components of $\{F=\ell\}$ there are $k,d>0$ with $\nu'(\ell)\ge k\ell$ for almost every $\ell\in(0,d)$ (Theorem~1.2). With Theorem~A(a) this holds for all $\ell\in(0,d)$; so, apart from $0$, no level close to $0$ is exceptional
in the sense of Theorem~A for these components. Consequence (Theorem~1.1): the random plane wave does not maximize the Nazarov--Sodin constant among the spectral measures on the closed unit disc, against a conjecture of Kurlberg and Wigman.
\item D.~Marinucci and M.~Stecconi \cite[Corollary~3.10]{MS26} (arXiv, 22~December 2026; statement read): let $f_n$ be the random spherical harmonic of degree $n$ on $\mathbb S^d$, $d\ge2$, $N_n$ the dimension of its eigenspace and $m(u)$ the mean number of components of $\{f_n\ge u\}$. For $u\ne0$ the variance of this number is at least
$u^2m'(u)^2/(2N_n)$, the variance of its second Wiener chaos. At $u=0$ the second chaos vanishes, and there is no bound for the nodal components. This is the counterpart on the sphere, for every fixed degree, of the leading term in Theorem~A(b); the two results are independent.
\end{itemize}
```

**Line 136** (old file: 126).

Inserted before
```tex
At the exceptional levels Theorem~A gives only the upper bound $o(R^3)$, and we do not
know whether there are finitely many of them.
```
new text:
```tex
By \cite[Theorem~1.2]{Wan26} (unrefereed) no level $\ell$ with $0<|\ell|<d$, for some $d>0$, is exceptional for the
components of $\{F=\ell\}$. 
```

**Line 962** (old file: 951).

old:
```tex
For the exceptional levels $\ell\ne0$ we have no lower bound. Is the set of exceptional levels finite?
```
new:
```tex
For the exceptional levels $\ell\ne0$ we have no lower bound. Is the set of exceptional levels finite? (They do not accumulate at $0$, by \cite[Proposition~2.20]{BMM20} for $\{F\ge\ell\}$ and by \cite{Wan26} for $\{F=\ell\}$.)
```

**Line 973** (old file: 962).

old:
```tex
\item Question~5: almost surely the zero set of the random plane wave has no unbounded component. We have no result on it.
```
new:
```tex
\item Question~5: almost surely the zero set of the random plane wave has no unbounded component. We have no result on it. That there are no infinite four-arm saddles at the level $0$ \cite{Che26} does not answer it.
```

**Line 1007** (old file: 996).

Inserted before
```tex
\bibitem{NS09} F.~Nazarov, M.~Sodin, \emph{On the number of nodal domains
```
new text:
```tex
\bibitem{Che26} B.~Chen, \emph{Zero saddles and differentiability of component densities for the random plane wave}, public repository \url{https://github.com/bochencs/pc1534-random-plane-wave-component-density-differentiability}, commit 0f580b33 of 26~December 2026 (05:40~UTC); not refereed, automated assistance disclosed.
\bibitem{Wan26} Zh.~Wang, \emph{A counterexample to the Nazarov--Sodin maximization conjecture on the unit disk}, preprint, 29~December 2026, Zenodo, DOI 10.5281/zenodo.25744948; not refereed, automated assistance disclosed.
\bibitem{MS26} D.~Marinucci, M.~Stecconi, \emph{Second-order Gaussian kinematic formulas for random eigenfunctions}, arXiv:2612.36792 (22~December 2026).
```

### N225: proposal for `problems.yaml`

Field `our_status` (line 8375), one place.

old:
```text
At the nodal level cR ≤ Var ≤ CR^{5/2} for large R (before: R^η with an unquantified η > 0, and R^{7/2}).
```
new:
```text
At the nodal level cR ≤ Var ≤ CR^{5/2} for large R (before: R^η with an unquantified η > 0, and R^{7/2}). Later unrefereed texts of others: ν is continuously differentiable also at ℓ = 0, because the plane wave has almost surely no infinite four-arm saddle at the level 0 (B. Chen, 26 December 2026; proof read once by a reader of this project), and for the components of {F = ℓ} the levels close to 0 are not exceptional (Zh. Wang, 29 December 2026; statement read). They do not settle the variance at the nodal level or Question 5.
```

`status_refs`: add
```yaml
  - label: 'B. Chen, Zero saddles and differentiability of component densities for the random plane wave, public repository (commit 0f580b33, 26 December 2026; unrefereed; automated assistance disclosed; proof read once by a reader of this project): no infinite four-arm saddles at the level 0; the mean component densities are C¹ on the whole line'
    url: https://github.com/bochencs/pc1534-random-plane-wave-component-density-differentiability
  - label: 'Zh. Wang, A counterexample to the Nazarov–Sodin maximization conjecture on the unit disk, preprint (29 December 2026; unrefereed; statements read): the mean density of the components of {F = ℓ} is strictly increasing in ℓ for small ℓ > 0; the plane wave does not maximize the Nazarov–Sodin constant'
    url: https://doi.org/10.5281/zenodo.25744948
    locator: Theorems 1.1, 1.2
  - label: 'D. Marinucci, M. Stecconi, Second-order Gaussian kinematic formulas for random eigenfunctions, arXiv preprint (22 December 2026): lower bound for the variance of the number of components of excursion sets of random spherical harmonics at levels u ≠ 0, from the second Wiener chaos'
    url: https://arxiv.org/abs/2612.36792
    locator: Corollary 3.10
```

### N225: proposal for the openness block

`catalog/openness/ATT_attributed.md`, new line after line 386:
```markdown
- 2026-12-29 (PT): status unchanged (PARTIALLY SOLVED). Texts of others on the random plane wave. (1) B. Chen, *Zero saddles and differentiability of component densities for the random plane wave*, https://github.com/bochencs/pc1534-random-plane-wave-component-density-differentiability (commit 0f580b33, 26 December 2026, 05:40 UTC; unrefereed; automated assistance disclosed; proof read once by a reader of this project, no gap seen): almost surely no infinite four-arm saddle at the level $0$; so the mean component densities are $C^1$ on the whole line. (2) Zh. Wang, DOI 10.5281/zenodo.25744948 (29 December 2026; unrefereed; statements read): $\nu'(\ell)\ge k\ell$ for small $\ell>0$ for the components of $\{F=\ell\}$; the plane wave does not maximize the Nazarov–Sodin constant. (3) D. Marinucci, M. Stecconi, arXiv:2612.36792 (22 December 2026), Corollary 3.10: lower bound for the variance on spheres at levels $u\ne0$ by the second chaos. Open as before: the variance at the nodal level (Question 2) and Question 5.
```

### N225: papers

**`paper/nodal-count-variance-upper/main.tex`, line 134.**

Inserted after
```tex
and from $\{|\ell|\ge1\}$ if $\star=\LS$.
```
new text:
```tex
 (Note added on 29~December 2026: by an unrefereed text of B.~Chen \cite{Che26} of 26~December 2026 the function $\nu_\star$ is continuously differentiable also at $0$, with $\nu_\ES'(0)=\frac1{8\pi\sqrt{2\pi}}$ and $\nu_\LS'(0)=0$. By an unrefereed preprint of Zh.~Wang \cite[Theorem~1.2]{Wan26} of 29~December 2026 we have $\nu_\LS'(\ell)\ge k\ell$ for $0<\ell<d$ with some $k,d>0$, so the set $\{\nu_\LS'=0\}\setminus\{0\}$ does not accumulate at $0$.)
```

**`paper/nodal-count-variance-upper/main.tex`, line 857.**

Insert before the line that contains
```tex
\bibitem[CW17]{CW17}
```
the text
```tex
\bibitem[Che26]{Che26} B.~Chen, \emph{Zero saddles and differentiability of component densities for the random plane wave}, unrefereed, \url{https://github.com/bochencs/pc1534-random-plane-wave-component-density-differentiability}, commit 0f580b33, 26~December 2026.

\bibitem[Wan26]{Wan26} Zh.~Wang, \emph{A counterexample to the Nazarov--Sodin maximization conjecture on the unit disk}, unrefereed preprint, 29~December 2026, DOI 10.5281/zenodo.25744948.   % alphabetical place
```

## 8. N093 — `problems/N093-is-the-nodal-domain-containing-the-origin-a-s-of/problem.tex`

### N093: sentences changed on the sheet (3 places; line numbers of the new file)

**Line 122** (old file: 122).

old:
```tex
(\cite[Theorem~1.2]{KK26}: no coexistence; \cite[Corollary~1.3]{KK26}: no infinite cluster if the law is ergodic and self-dual), Tim\'ar \cite{Tim26} for random planar maps.
```
new:
```tex
(\cite[Theorem~1.2]{KK26}: no coexistence; \cite[Corollary~1.3]{KK26}: no infinite cluster if the law is ergodic and self-dual), Tim\'ar \cite{Tim26} for random planar maps. For site percolation on $\Z^2$ in the whole plane Carstens \cite[Theorem~3]{Car11} describes, also without
positive association, what coexistence of an infinite cluster and an infinite dual cluster would imply (infinitely many disjoint infinite paths of each kind). He assumes that the conditional probabilities of finite patterns are bounded below; this fails for the plane wave.
\item \emph{Random plane wave at the level $0$: no infinite four-arm saddles (December 2026, unrefereed).} Let $F$ be the random plane wave, conditioned to have a saddle with the value $0$ at $0$ (Palm law, with the weight $|\det\nabla^2F(0)|$). B.~Chen \cite{Che26} (public text of 26~December 2026) proves that almost surely the two
positive sectors at this saddle are joined in $\{F>0\}$, or the two negative ones in $\{F<0\}$. So the event that four nodal lines go from the saddle to infinity has probability $0$. Consequence: the mean numbers of components of $\{F\ge\ell\}$ and of $\{F=\ell\}$ per unit area are $C^1$ functions of $\ell$ also at $\ell=0$ (see problem N225). One reader of
this project read the proof once and saw no gap; it is not audited. The theorem does not answer (a). It concerns saddles with the critical value $0$ and arms of infinite length, and it gives no bound for the probability $a_4(r,\tau r)$ of Section~\ref{sec:cond}, which concerns all annuli and finite scales. Two other texts of December 2026 on the same field and on random spherical harmonics,
Zh.~Wang \cite{Wan26} (the density of the components of $\{F=\ell\}$ has a strict local minimum at $\ell=0$) and Marinucci--Stecconi \cite[Corollary~3.10]{MS26} (a lower bound for the variance of the number of components at levels $u\ne0$; no bound at $u=0$), concern densities and variances, not bounded components; details are on the sheet of problem N225.
```

**Line 526** (old file: 521).

old:
```tex
the random plane wave is whether there are unbounded nodal domains in which every path to infinity winds around every point infinitely often in both directions. By (6) it would be enough to show
$a_4(r,\tau r)\le1/(30\tau)$ for one $\tau>1$ and a sequence $r\to\infty$.
```
new:
```tex
the random plane wave is whether there are unbounded nodal domains in which every path to infinity winds around every point infinitely often in both directions. By (6) it would be enough to show
$a_4(r,\tau r)\le1/(30\tau)$ for one $\tau>1$ and a sequence $r\to\infty$. The theorem of \cite{Che26} on infinite four-arm saddles does not give this.
```

**Line 599** (old file: 594).

Inserted before
```tex
\bibitem{BK91} R.~M.~Burton, M.~Keane
```
new text:
```tex
\bibitem{Car11} S.~Carstens, \emph{Non-coexistence of infinite clusters in two-dimensional dependent site percolation}, J.\ Stat.\ Phys.\ \textbf{144} (2011), no.~6, 1223--1237; DOI 10.1007/s10955-011-0329-1; arXiv:1103.0901.
\bibitem{Che26} B.~Chen, \emph{Zero saddles and differentiability of component densities for the random plane wave}, public repository \url{https://github.com/bochencs/pc1534-random-plane-wave-component-density-differentiability}, commit 0f580b33 of 26~December 2026 (05:40~UTC);
not refereed, automated assistance disclosed.
\bibitem{Wan26} Zh.~Wang, \emph{A counterexample to the Nazarov--Sodin maximization conjecture on the unit disk}, preprint, 29~December 2026, Zenodo, DOI 10.5281/zenodo.25744948; not refereed, automated assistance disclosed.
\bibitem{MS26} D.~Marinucci, M.~Stecconi, \emph{Second-order Gaussian kinematic formulas for random eigenfunctions}, arXiv:2612.36792 (22~December 2026).
```

### N093: proposal for `problems.yaml`

Field `our_status` (line 3314), one place.

old:
```text
This is not known for the random plane wave.
```
new:
```text
This is not known for the random plane wave. (B. Chen, 26 December 2026, unrefereed, proof read once by a reader of this project: the random plane wave has almost surely no infinite four-arm saddle at the level 0. This concerns saddles on nodal lines and infinite arms; it gives neither (a) nor the condition.)
```

`status_refs`: add
```yaml
  - label: B. Chen, Zero saddles and differentiability of component densities for the random plane wave, public repository (commit 0f580b33, 26 December 2026; unrefereed; automated assistance disclosed; proof read once by a reader of this project) — no infinite four-arm saddles of the random plane wave at the level 0; it does not answer (a)
    url: https://github.com/bochencs/pc1534-random-plane-wave-component-density-differentiability
  - label: 'S. Carstens, J. Stat. Phys. 144 (2011) — site percolation on ℤ² without positive association: what the coexistence of an infinite cluster and an infinite dual cluster would imply, for conditional probabilities bounded below'
    url: https://doi.org/10.1007/s10955-011-0329-1
    locator: Thm 3
```

### N093: proposal for the openness block

`catalog/openness/C2_nodal.md`, new line after line 190:
```markdown
- 2026-12-29 (PT): status unchanged (PARTIALLY SOLVED). B. Chen (public repository, commit 0f580b33, 26 December 2026; unrefereed; proof read once by a reader of this project, no gap seen; see the block of N225 in `ATT_attributed.md`): the random plane wave has almost surely no infinite four-arm saddle at the level $0$. This does not answer (a): it concerns infinite arms at nodal saddles and gives no bound for arms across annuli. Added to the literature: S. Carstens, J. Stat. Phys. 144 (2011), 1223–1237, Theorem 3 (what coexistence in site percolation on $\mathbb Z^2$ without positive association would imply).
```

### N093: papers

`paper/nodal-domains-bounded` needs no correction: it says that the boundedness for the random plane wave in the whole plane is open (line 53), and this is still so. Optional sentence for its section on open questions: "B.~Chen (26~December 2026, unrefereed) proves that the random plane wave has almost surely no infinite four-arm saddle at the level $0$; this does not give the bound for four-arm events in annuli that is needed here."

## 9. N069 — `problems/N069-skeletons-realized-for-n-uniform-points-on-the-s/problem.tex`

### N069: sentences changed on the sheet (10 places; line numbers of the new file)

**Line 44** (old file: 44).

old:
```tex
almost surely every vertex has degree at least two, and there are at most $2N-4$ vertices ($N\ge3$). Open: the list of all skeletons for $N\ge4$
```
new:
```tex
almost surely every vertex has degree at least two, and there are at most $2N-4$ vertices ($N\ge3$); this number is attained for $N=3$, $N=4$ and every $N\ge6$ (for $N=7$ in print since 2010, see Section~\ref{sec:prev}). Open: the list of all skeletons for $N\ge4$
```

**Line 110** (old file: 110).

Inserted before
```tex
\item \emph{Three points: critical points and level lines.}
```
new text:
```tex
\item \emph{The largest number of vertices, and quantum information.} A skeleton has at most $2N-4$ vertices ($N\ge3$, see the section \emph{Our progress}). The function $V$ occurs also in quantum information: a permutation-symmetric state of $N$ qubits is given by $N$ points of the sphere, and its overlap
  with the product states $\sigma^{\otimes N}$ is, up to a constant factor and the antipodal map, $e^V$. So the global maxima of $V$ are the ``closest product points'' of the state. M.~Aulbach, D.~Markham and M.~Murao \cite[Section~VI.D, Figure~7]{AMM10} (2010) found that for $N=7$, the two poles and a regular pentagon on the equator,
  there are ten of them, that is, $2N-4$. By Table~4.1 and Lemma~20(a) in Aulbach's thesis \cite{Aul11} (2011) the poles and a regular $(N-2)$-gon on the equator have $2(N-2)$ of them for all large $N$; the thesis does not state this conclusion. In fact \emph{for every $N\ge6$ this configuration is Morse--Smale and $V$ has $2N-4$ local maxima}, so skeletons with $2N-4$ vertices
  (here the prism over the $(N-2)$-gon) occur with positive probability. This is an elementary computation; the model is the gravitational lens of $n+1$ point masses with the maximal number $5n$ of images, found by S.~H.~Rhie \cite{Rhi03} (2003). Put $n=N-2\ge4$ and $z=e^{s+i\varphi}$, with the points at $0$, $\infty$ and the $n$-th roots of unity. Up to a constant $2V=\log|z^n-1|^2+2s-(n+2)\log(1+e^{2s})$, and
  $V_\varphi=0$ only if $\sin n\varphi=0$. On $z^n=-|z|^n$ we have $V_{\varphi\varphi}<0$ and $V_s=\frac n2\tanh\frac{ns}2-\frac{n+2}2\tanh s$. For $n\ge4$ this odd function has exactly one zero $s_*>0$, and its derivative is positive at $0$ and negative at $s_*$. This gives $2n$ maxima ($s=\pm s_*$) and $n$ saddles ($s=0$). On $z^n=|z|^n$ we have $V_{\varphi\varphi}>0$, and
  $V_s$ decreases from $+\infty$ to $-1$ for $0<s<\infty$, so with the symmetry $s\mapsto-s$ there are $2n$ more saddles. The descending separatrices run on the equator and on meridians and end at points of the configuration. For $N=5$ the bound is $6$; the largest number found in \cite[Section~VI.B]{AMM10} and in our numerical search is five, and it is not known whether six occur.
  Aulbach conjectured \cite[Conjecture~23]{Aul11} that every symmetric state of $N$ qubits that is not a Dicke state has at most $2N-4$ closest product points. For $N$ different points this is contained in the bound just mentioned, which follows from a theorem on rational functions \cite[Theorem~1.1]{LSL15}.
\item \emph{A near miss: critically fixed anti-rational maps.} The critical points of $V$ are the fixed points of the anti-rational map $f=\overline{R}$ of degree $N-1$ in the paragraph \emph{Critical points} below, and the maxima are the attracting ones. Anti-rational maps of degree $d$ all of whose critical points are fixed are classified, up to M\"obius conjugation,
  by the $2$-connected simple plane graphs with $d+1$ vertices: R.~Lodge, Y.~Luo and S.~Mukherjee \cite[Theorem~1.1]{LLM22}, and independently L.~Geyer (now with M.~Hlushchanka) \cite[Theorem~A]{GH26}. By C.~McKay \cite[Corollary~32]{McK22} an anti-rational map of degree $d$ with the maximal number $2d-2$ of attracting fixed points is
  quasiconformally conjugate, near its Julia set, to a map of this kind. This suggests that the skeletons with $2N-4$ vertices are duals of simple triangulations of the sphere with $N$ vertices. It is not proved: the graphs in these theorems consist of rays of the iteration of $f$, the skeleton of gradient lines of $V$, and we know no proof that they agree. Which
  graphs occur for points of equal weight is not answered there either, and the theorems say nothing on skeletons with fewer than $2N-4$ vertices.
```

**Line 314** (old file: 303).

old:
```tex
($|R'|<1$). By an argument of Khavinson--Neumann type, $M\le2N-4$, $S\le3N-6$, and there are at most $5N-10$ critical points ($N\ge3$); these bounds are
attained for $N=3$ and for the vertices of the regular tetrahedron, octahedron and icosahedron.
```
new:
```tex
($|R'|<1$). By an argument of Khavinson--Neumann type, $M\le2N-4$, $S\le3N-6$, and there are at most $5N-10$ critical points ($N\ge3$); these bounds are
attained for $N=3$, for the vertices of the regular tetrahedron, octahedron and icosahedron, and for every $N\ge6$ by the two poles and a regular $(N-2)$-gon on the equator (Section~\ref{sec:prev}).
```

**Line 330** (old file: 319).

old:
```tex
(none for $N\le3$), and for which $N$ the bound $2N-4$ for the number of vertices is attained. For
$N=4$,
```
new:
```tex
(none for $N\le3$), whether the bound $2N-4$ for the number of vertices is attained for $N=5$, and which skeletons have $2N-4$ vertices. For
$N=4$,
```

**Line 344** (old file: 333).

old:
```tex
degree two and for every $N\ge13$ a saddle as in (5) occur on open sets of configurations, and for $N=4$ there is a Morse--Smale configuration with a vertex of degree two. The other results of the fifth pass are not in the paper.
```
new:
```tex
degree two and for every $N\ge13$ a saddle as in (5) occur on open sets of configurations, and for $N=4$ there is a Morse--Smale configuration with a vertex of degree two. The other results of the fifth pass are not in the paper. Its question for which $N\ge5$ the bound $2N-4$ is attained is answered in Section~\ref{sec:prev} for every $N\ne5$;
the numerical search in the paper had missed the configurations with $N=7$ and $N\ge8$, $N\ne12$.
```

**Line 350** (old file: 338).

Inserted before
```tex
\bibitem{DJYZ26} H.~Deng
```
new text:
```tex
\bibitem{AMM10} M.~Aulbach, D.~Markham and M.~Murao, \emph{The maximally entangled symmetric state in terms of the geometric measure}, New J.\ Phys.\ \textbf{12} (2010), 073025; DOI 10.1088/1367-2630/12/7/073025; arXiv:1003.5643.
\bibitem{Aul11} M.~Aulbach, \emph{Classification of entanglement in symmetric states}, Ph.D.\ thesis, University of Leeds, 2011; arXiv:1110.5200.
```

**Line 356** (old file: 342).

Inserted before
```tex
\bibitem{GMV93} P.~S.~Griffin
```
new text:
```tex
\bibitem{GH26} L.~Geyer and M.~Hlushchanka, \emph{Classification of critically fixed anti-Thurston maps}, arXiv:2006.10788, version~5 (28~October 2026); version~1 (18~June 2020) by L.~Geyer, \emph{Classification of critically fixed anti-rational maps}.
```

**Line 367** (old file: 352).

Inserted before
```tex
\bibitem{Mar87} A.~Marin
```
new text:
```tex
\bibitem{LLM22} R.~Lodge, Y.~Luo and S.~Mukherjee, \emph{Circle packings, kissing reflection groups and critically fixed anti-rational maps}, Forum Math.\ Sigma \textbf{10} (2022), e3; DOI 10.1017/fms.2021.81; arXiv:2007.03558.
\bibitem{LSL15} R.~Luce, O.~S\`ete and J.~Liesen, \emph{A note on the maximum number of zeros of $r(z)-\bar z$}, Comput.\ Methods Funct.\ Theory \textbf{15} (2015), 439--448; DOI 10.1007/s40315-015-0110-6; arXiv:1410.0134.
```

**Line 370** (old file: 353).

Inserted before
```tex
\bibitem{NSV07} F.~Nazarov, M.~Sodin and A.~Volberg
```
new text:
```tex
\bibitem{McK22} C.~M.~McKay, \emph{Critically fixed anti-rational maps, Tischler graphs, and their applications}, Ph.D.\ thesis, Montana State University, Bozeman, 2022; \url{https://scholarworks.montana.edu/handle/1/16936}.
```

**Line 373** (old file: 355).

Inserted before
```tex
\bibitem{STW88} M.~Shub
```
new text:
```tex
\bibitem{Rhi03} S.~H.~Rhie, \emph{$n$-point gravitational lenses with $5(n-1)$ images}, preprint, 2003, arXiv:astro-ph/0305166.
```

### N069: proposal for `problems.yaml`

Field `our_status` (line 2420), one place.

old:
```text
M ≤ 2N − 4 for N ≥ 3,
```
new:
```text
M ≤ 2N − 4 for N ≥ 3 (attained for N = 3, N = 4 and every N ≥ 6, for N ≥ 6 by the two poles and a regular (N − 2)-gon on the equator; for N = 7 this is in a paper of Aulbach, Markham and Murao of 2010; not known for N = 5),
```

Field `our_status` (line 2420), one place.

old:
```text
Open: for N ≥ 4 the list of all skeletons, and whether almost every configuration is Morse–Smale
```
new:
```text
Open: for N ≥ 4 the list of all skeletons, whether almost every configuration is Morse–Smale, and whether 2N − 4 = 6 vertices occur for N = 5
```

`status_refs`: add
```yaml
  - label: 'M. Aulbach, D. Markham, M. Murao, New J. Phys. 12 (2010), 073025; the same potential in quantum information: ten global maxima, that is 2N − 4, for the two poles and a regular pentagon on the equator (N = 7)'
    url: https://doi.org/10.1088/1367-2630/12/7/073025
    locator: Section VI.D, Fig. 7
  - label: M. Aulbach, Ph.D. thesis, University of Leeds (2011); the two poles and a regular polygon on the equator; the bound 2N − 4 as a conjecture for symmetric quantum states
    url: https://arxiv.org/abs/1110.5200
    locator: Table 4.1, Lemma 20, Conjecture 23
  - label: S. H. Rhie, preprint (2003); gravitational lenses with the maximal number of images, the model for the configurations with 2N − 4 maxima
    url: https://arxiv.org/abs/astro-ph/0305166
  - label: L. Geyer, M. Hlushchanka, preprint (2020, version 5 of 2026), and independently R. Lodge, Y. Luo, S. Mukherjee, Forum Math. Sigma 10 (2022); critically fixed anti-rational maps are classified by plane graphs (a related problem; it does not answer the question)
    url: https://arxiv.org/abs/2006.10788
    locator: Theorem A
```

### N069: proposal for the openness block

`catalog/openness/C1_random_zeros.md`, new line after line 285:
```markdown
- 2026-12-29 (PT): status unchanged (STILL OPEN). The bound $M\le2N-4$ is attained for $N=3$, $N=4$ and every $N\ge6$; so the question for which $N$ it is attained is open only for $N=5$. M. Aulbach, D. Markham, M. Murao, New J. Phys. 12 (2010), 073025, Section VI.D: ten global maxima of the same potential for $N=7$ (two poles and a regular pentagon on the equator; quantum information: closest product points of a symmetric state). For the poles and a regular $(N-2)$-gon with large $N$ the number follows from Table 4.1 and Lemma 20(a) of Aulbach's thesis (arXiv:1110.5200), and for every $N\ge6$ from a short computation (sheet N069), after S. H. Rhie, arXiv:astro-ph/0305166 (2003). Near miss: critically fixed anti-rational maps are classified by plane graphs (Lodge–Luo–Mukherjee, Forum Math. Sigma 10 (2022), Theorem 1.1; Geyer–Hlushchanka, arXiv:2006.10788v5, Theorem A); this does not give the list of the skeletons. see `catalog/recheck/sweep_2026_12_29_older/report.md`, Section 1.
```

### N069: papers

**`paper/sphere-skeletons/main.tex`, line 54.**

old:
```tex
and at most $5N-10$ critical points, with equality for the vertices of the regular tetrahedron, octahedron and icosahedron;
```
new:
```tex
and at most $5N-10$ critical points, and that these bounds are attained for $N=3$, $N=4$ and every $N\ge6$, for $N\ge6$ by the two poles and a regular $(N-2)$-gon on the equator;
```

**`paper/sphere-skeletons/main.tex`, line 161.**

old:
```tex
\item[(d)] All three bounds in (c) are attained: for $N=3$ by every configuration $\{t,-t,\infty\}$ with $0<t<\sqrt{2/3}$, and for $N=4,6,12$ by the vertices of the regular tetrahedron, octahedron and icosahedron.
```
new:
```tex
\item[(d)] All three bounds in (c) are attained for $N=3$, $N=4$ and every $N\ge6$: for $N=3$ by every configuration $\{t,-t,\infty\}$ with $0<t<\sqrt{2/3}$, for $N=4,6,12$ by the vertices of the regular tetrahedron, octahedron and icosahedron, and for every $N\ge6$ by $0$, $\infty$ and the $(N-2)$-th roots of unity.
```

**`paper/sphere-skeletons/main.tex`, line 234.**

Insert after the line that contains
```tex
\item[(d)] For $N\ge3$, the nested bouquet:
```
the text
```tex
\item[(e)] For $N\ge6$, the $1$-skeleton of the prism over a regular $(N-2)$-gon, realised by $0$, $\infty$ and the $(N-2)$-th roots of unity. Here $G_A$ is the $1$-skeleton of the bipyramid over the $(N-2)$-gon.
```

**`paper/sphere-skeletons/main.tex`, line 308.**

Inserted after
```tex
we include a self-contained proof in the nondegenerate case.
```
new text:
```tex
 That the bound $2N-4$ is attained for other $N$ than $3,4,6,12$ is known for $N=7$: Aulbach, Markham and Murao \cite[Section~VI.D, Figure~7]{AMM10} found ten global maxima for the two poles and a regular pentagon on the equator. (They study symmetric states of $N$ qubits. The overlap of such a state with the product states is, up to a constant factor and the antipodal map, $e^{U_A}$, and its maxima are the ``closest product points'' of the state.) For the poles and a regular $(N-2)$-gon with large $N$ the number $2N-4$ follows from Table~4.1 and Lemma~20(a) of Aulbach's thesis \cite{Aul11}, where it is not stated. The computation in Section~\ref{sec:bipyramid} is modelled on Rhie's gravitational lenses with the maximal number of images \cite{Rhi03}. Aulbach conjectured \cite[Conjecture~23]{Aul11} that a symmetric state which is not a Dicke state has at most $2N-4$ closest product points; for $N$ different points this is contained in Theorem~\ref{thm:crit}(c).
```

**`paper/sphere-skeletons/main.tex`, line 749.**

Insert after the line that contains
```tex
which proves Theorem~\ref{thm:crit}(d) for $N=4,6,12$.
```
the text
```tex
% new subsection, before the next \subsection after line 749 (so after the end of ``Platonic configurations'')
\subsection{Two poles and a regular polygon on the equator}\label{sec:bipyramid}
\begin{proposition}\label{prop:bipyramid}
Let $N\ge6$, $n=N-2$, and let $A$ consist of $0$, $\infty$ and the $n$-th roots of unity. Then $A$ is Morse--Smale, $M=2N-4$ and $S=3N-6$. The graph $G_A$ is the $1$-skeleton of the bipyramid over a regular $n$-gon, and $K_A$ is the $1$-skeleton of the prism over it.
\end{proposition}
\begin{proof}
Let $z=e^{s+i\varphi}$, $s\in\R$. Since $|z^n-1|^2=2e^{ns}(\cosh ns-\cos n\varphi)$ and $1+|z|^2=2e^s\cosh s$, we have, up to a constant,
\[
2U_A=\log(\cosh ns-\cos n\varphi)-(n+2)\log\cosh s .
\]
The coordinates $(s,\varphi)$ are conformal, so the critical points and their types can be computed in them. We have $2\partial_\varphi U_A=n\sin n\varphi/(\cosh ns-\cos n\varphi)$. So $\cos n\varphi=\pm1$ at a critical point, and there $\partial_s\partial_\varphi U_A=0$.

\emph{Case $\cos n\varphi=-1$.} Here $\partial_\varphi^2U_A<0$ and $2\partial_sU_A=g(s)$ with
\[
g(s)=n\tanh\tfrac{ns}2-(n+2)\tanh s=\tanh s\,\bigl(n\,q(s)-(n+2)\bigr),\qquad q(s)=\frac{\tanh(ns/2)}{\tanh s}.
\]
On $(0,\infty)$ the function $q$ decreases strictly from $\frac n2$ to $1$, because its logarithmic derivative is $\frac n{\sinh ns}-\frac2{\sinh2s}<0$. For $n\ge4$ we have $n^2-2n-4>0$, that is, $\frac n2>\frac{n+2}n$. So $g$ has exactly one zero $s_*$ in $(0,\infty)$, $g'(s_*)<0$, and $g'(0)=\frac{n^2}2-(n+2)>0$. As $g$ is odd, there are $2n$ nondegenerate local maxima, with $s=\pm s_*$, and $n$ nondegenerate saddles, with $s=0$.

\emph{Case $\cos n\varphi=1$.} Here $s\ne0$, $\partial_\varphi^2U_A>0$, and $2\partial_sU_A=n\coth\frac{ns}2-(n+2)\tanh s$ decreases strictly on $(0,\infty)$ from $+\infty$ to $-2$, with a negative derivative. So there is exactly one zero $s_1>0$, and by symmetry we obtain $2n$ nondegenerate saddles, with $s=\pm s_1$.

Hence $M=2n=2N-4$ and $S=3n=3N-6$. The reflections $s\mapsto-s$ and $\varphi\mapsto\frac{2\pi k}n-\varphi$ preserve $U_A$, so the unit circle and the lines $\sin n\varphi=0$ are invariant under the flow. The descending separatrices of a saddle with $s=0$ run on the unit circle and end at the two neighbouring roots of unity. Those of a saddle with $s=\pm s_1$ run on the line through the saddle and end at a root of unity and at $0$ or $\infty$. So no trajectory joins two saddles, and $G_A$ consists of the cycle of the roots of unity and of the edges from $0$ and from $\infty$ to all of them. The dual of this bipyramid is the prism.
\end{proof}
This proves Theorem~\ref{thm:families}(e) and Theorem~\ref{thm:crit}(d) for $N\ge6$.
```

**`paper/sphere-skeletons/main.tex`, line 1565.**

old:
```tex
so that $M=2N-4$ was attained only for the Platonic values $N=4,6,12$.
```
new:
```tex
so that in this search $M=2N-4$ was attained only for $N=4,6,12$. The search missed better configurations: by Proposition~\ref{prop:bipyramid} the largest value of $M$ is $2N-4$ for every $N\ge6$, for example $10$, and not $7$, for $N=7$; for $N=7$ this is due to Aulbach, Markham and Murao \cite{AMM10}. So for $7\le N\le20$, $N\ne12$, the numbers in the table are only lower bounds, and none of them is the maximum. For $N=5$ the largest value that we know is $5$, while the bound is $6$.
```

**`paper/sphere-skeletons/main.tex`, line 1587.**

old:
```tex
For which $N\ge5$ is there a Morse--Smale configuration with $M=2N-4$, that is, one for which the vertices of $K_A$ have average degree $3$? Equality holds for $N=3,4,6,12$ (Theorem~\ref{thm:crit}(d)), and the numerical search of Section~\ref{sec:numerics} found it for no other $N\le20$.
```
new:
```tex
Is there a Morse--Smale configuration of five points with $M=6$? Which maps with $2N-4$ vertices, that is, with vertices of average degree $3$, belong to $\cT_N$? The bound $M\le2N-4$ is attained for $N=3$, $N=4$ and every $N\ge6$ (Theorem~\ref{thm:crit}(d)). For $N=5$ the numerical search of Section~\ref{sec:numerics} found at most five local maxima, and five is also the largest number in \cite[Section~VI.B]{AMM10}.
```

**`paper/sphere-skeletons/main.tex`, line 1598.**

Insert before the line that contains
```tex
\bibitem[Boc04]{Boc04}
```
the text
```tex
\bibitem[AMM10]{AMM10}
M. Aulbach, D. Markham and M. Murao, \emph{The maximally entangled symmetric state in terms of the geometric measure}, New J. Phys. \textbf{12} (2010), 073025; arXiv:1003.5643.

\bibitem[Aul11]{Aul11}
M. Aulbach, \emph{Classification of entanglement in symmetric states}, Ph.D. thesis, University of Leeds, 2011; arXiv:1110.5200.

\bibitem[Rhi03]{Rhi03}   % after [Pra04]
S.~H. Rhie, \emph{$n$-point gravitational lenses with $5(n-1)$ images}, preprint, 2003, arXiv:astro-ph/0305166.
```

**Why the paper must be corrected.** The abstract (line 54), Theorem `thm:crit`(d) (line 161), the sentence after the table of the numerical search (line 1565) and the open question `q:max` (line 1587) give the impression that M = 2N − 4 occurs only for N = 3, 4, 6, 12. Nothing in the paper is false as a theorem, but the numerical search missed the maximum for N = 7 (it has 7; the true value is 10) and for every N from 8 to 11 and from 13 to 20 (values 10, 11, 12, 11, 15, 16, 16, 20, 19, 22, 20, 26 instead of 12, 14, 16, 18, 22, 24, 26, 28, 30, 32, 34, 36). To make this visible a third row can be added to the table:

```tex
2N-4&4&6&8&10&12&14&16&18&20&22&24&26&28&30&32&34&36
```

The proof of Proposition `prop:bipyramid` above was derived by hand and tested on a grid for N = 6, …, 15: number and type of the critical points agree. It has not been audited. In line 314 ("the following results are new") the words "Theorem~\ref{thm:families} apart from the examples of Tyurin mentioned above" should become "Theorem~\ref{thm:families}(b)--(d)"; for (e) the credit is in line 308. The version and date (line 48) have to be raised.

Optional, for the subsection "The maps that occur" (after line 1578): "Anti-rational maps of degree $N-1$ all of whose critical points are fixed are classified by the $2$-connected simple plane graphs with $N$ vertices (Lodge, Luo and Mukherjee \cite[Theorem~1.1]{LLM22}; Geyer and Hlushchanka \cite[Theorem~A]{GH26}), and an anti-rational map with the maximal number of attracting fixed points is quasiconformally conjugate, near its Julia set, to a map of this kind (McKay \cite[Corollary~32]{McK22}). This suggests, but does not prove, that the maps in $\cT_N$ with $2N-4$ vertices are duals of simple triangulations." The three bibliography entries are on the sheet.

## 10. N089 — `problems/N089-sharp-asymptotic-upper-bound-for-the-number-of-n/problem.tex`

### N089: sentences changed on the sheet (7 places; line numbers of the new file)

**Line 40** (old file: 40).

old:
```tex
which disproves the conjecture in Leydold's 1993 thesis that $k^2+k+1$ is the maximal number of nodal domains of nonsingular harmonics of degree $2k$. New as far as we can tell.
```
new:
```tex
which disproves the conjecture in Leydold's 1993 thesis that $k^2+k+1$ is the maximal number of nodal domains of nonsingular harmonics of degree $2k$. (This conjecture fails already in degree $10$, by a harmonic from the physics of virus capsids; see Section~\ref{sec:prev}.) New as far as we can tell.
```

**Line 109** (old file: 109).

Inserted after
```tex
separable harmonics cannot give more than about $n^2/4$ components (Section~\ref{sec:our}, item (2)); a larger, two-scale perturbation does (item (3)).
```
new text:
```tex
\item \emph{Leydold's conjecture for nonsingular harmonics fails in degree $10$.} In the theory of virus capsids S.~Dharmavaram, F.~Xie, W.~Klug, J.~Rudnick and R.~Bruinsma \cite[paragraph on the Cowpea Chlorotic Mottle Virus, Fig.~18(c)]{DXKRB17} (2017) state that the icosahedral harmonic of degree $10$ has thirty-two maxima, one for each of the
$12$ pentamers and $20$ hexamers of the capsid. They do not speak of nodal domains. But $32$ separate positive domains are more than $k^2+k=30$ for $k=5$, so \emph{there is a nonsingular harmonic of degree $10$ with at least $33$ nodal domains, more than the conjectured maximum $k^2+k+1=31$.} This can be checked by hand. Let $\phi=\frac{1+\sqrt5}2$, and let $\sum$
be the sum over the three cyclic permutations of $(x,y,z)$. The harmonic polynomial
\begin{align*}
h={}&\sum\Bigl[-x^{10}+\bigl(\tfrac{45}2+\tfrac{99\sqrt5}{10}\bigr)x^8y^2+\bigl(\tfrac{45}2-\tfrac{99\sqrt5}{10}\bigr)x^8z^2\\
&\hphantom{\sum\Bigl[}-\bigl(21+\tfrac{231\sqrt5}5\bigr)x^6y^4+\bigl(\tfrac{231\sqrt5}5-21\bigr)x^6z^4\Bigr]\\
&-504\,x^2y^2z^2(x^4+y^4+z^4)+630\,x^2y^2z^2(x^2y^2+y^2z^2+z^2x^2)
\end{align*}
is invariant under the symmetries of the icosahedron with the vertices $(0,\pm1,\pm\phi)$, $(\pm1,\pm\phi,0)$, $(\pm\phi,0,\pm1)$. On the unit sphere it is $\frac{128}{125}$ at the $12$ vertices, $\frac{128}{81}$ at the $20$ face centers and $-1$ at the $30$ edge midpoints. The point $P\parallel(t_0,\phi t_0,1)$, $t_0=\frac1{2\phi^2}$, lies between the
vertex $V\parallel(0,1,\phi)$ and the face center $F\parallel(\frac1\phi,0,\phi)$. On the arc from the edge midpoint $E=(0,0,1)$ to $P$, that is, at the points $(t,\phi t,1)$ with $s=t^2\le t_0^2<0.0365$,
\[
h=-1+c_1s-c_2s^2+c_3s^3-c_4s^4+c_5s^5\le-1+\tfrac{c_1^2}{4c_2}+c_3s^3<-0.22,
\]
where $c_1=\frac{63}2+\frac{63\sqrt5}{10}$, $c_2=504+168\sqrt5$, $c_3=2016+\frac{4032\sqrt5}5$, $c_4=2016+864\sqrt5$, $c_5=320+\frac{704\sqrt5}5$. The images of this arc under the group form a closed curve around every vertex and around every face center. They bound $32$ disjoint regions, $h<0$ on the curves, and $h>0$ somewhere in each region. So $N(h)\ge32$, and item (1) of
Section~\ref{sec:our} gives a nonsingular harmonic of degree $10$ with $N\ge32$. (We checked the harmonicity and the polynomial in $s$ in exact arithmetic, and a computer count gives $32$ positive components and one negative one.)
```

**Line 138** (old file: 123).

old:
```tex
particular, the extremal problems for nodal components and for nodal domains have different answers. The lower bound disproves a conjecture in Leydold's 1993 thesis.
```
new:
```tex
particular, the extremal problems for nodal components and for nodal domains have different answers. The lower bound disproves a conjecture in Leydold's 1993 thesis (which fails already in degree $10$, see Section~\ref{sec:prev}).
```

**Line 235** (old file: 220).

old:
```tex
This disproves the conjecture in \cite[Remark, p.~66]{Ley93} for these degrees.
```
new:
```tex
This disproves the conjecture in \cite[Remark, p.~66]{Ley93} for these degrees (for degree $10$ see Section~\ref{sec:prev}).
```

**Line 240** (old file: 225).

old:
```tex
No lower bound $\kappa_N>\frac14$ and no counterexample to Leydold's nonsingular conjecture was found in the literature, so (3) is new as far as we can tell.
```
new:
```tex
No lower bound $\kappa_N>\frac14$ was found in the literature, so (3) is new as far as we can tell. When (3) was recorded (8~December 2026) we knew no counterexample to Leydold's conjecture for nonsingular harmonics; the one of degree $10$ is implicit in the physics literature \cite{DXKRB17} since 2017 (Section~\ref{sec:prev}).
```

**Line 243** (old file: 228).

old:
```tex
The maximal number of nodal domains of nonsingular harmonics of even degree
$n=2k$ in the degrees that are not covered by Corollary~C(c) (for $n=2$ and $n=4$ it is $k^2+k+1$) or by item (3) (for $n\in28\N$, $n\ge2128$, it is larger).
```
new:
```tex
The maximal number of nodal domains of nonsingular harmonics of even degree
$n=2k$. For $n=2$ and $n=4$ it is $k^2+k+1$ (Corollary~C(c)). It is larger for $n=10$ (Section~\ref{sec:prev}) and for $n\in28\N$, $n\ge2128$ (item (3)). For $n=6$ and $n=8$ we know neither a counterexample to Leydold's conjecture nor a proof.
```

**Line 278** (old file: 263).

Inserted before
```tex
\bibitem{BG72} J.~Br\"uning, D.~Gromes
```
new text:
```tex
\bibitem{DXKRB17} S.~Dharmavaram, F.~Xie, W.~Klug, J.~Rudnick, R.~Bruinsma, \emph{Orientational phase transitions and the assembly of viral capsids}, Phys.\ Rev.\ E \textbf{95} (2017), 062402; DOI 10.1103/PhysRevE.95.062402; arXiv:1701.04452.
```

### N089: proposal for `problems.yaml`

Field `our_status` (line 3135), one place.

old:
```text
that this is the maximum; every harmonic close enough
```
new:
```text
that this is the maximum (it fails already in degree 10: the icosahedral harmonic of degree 10 has 32 maxima by a paper on virus capsids of Dharmavaram, Xie, Klug, Rudnick and Bruinsma, 2017, and so there is a nonsingular harmonic with at least 33 > 31 nodal domains); every harmonic close enough
```

`status_refs`: add
```yaml
  - label: S. Dharmavaram, F. Xie, W. Klug, J. Rudnick, R. Bruinsma, Phys. Rev. E 95 (2017), 062402; the icosahedral harmonic of degree 10 has thirty-two maxima; this contradicts the conjecture on nonsingular harmonics in the thesis of Leydold (the consequence is not stated there; short proof on the sheet)
    url: https://arxiv.org/abs/1701.04452
    locator: paragraph on the Cowpea Chlorotic Mottle Virus, Fig. 18(c)
```

### N089: proposal for the openness block

`catalog/openness/C2_nodal.md`, new line after line 139:
```markdown
- 2026-12-29 (PT): status unchanged (STILL OPEN). The conjecture in Leydold's thesis on nonsingular harmonics (Addendum of 2026-12-08) fails already in degree 10: S. Dharmavaram, F. Xie, W. Klug, J. Rudnick, R. Bruinsma, Phys. Rev. E 95 (2017), 062402 (arXiv:1701.04452), paragraph on the Cowpea Chlorotic Mottle Virus and Fig. 18(c): the icosahedral harmonic of degree 10 has thirty-two maxima. So there is a nonsingular harmonic of degree 10 with at least 33 > 31 nodal domains (short proof on sheet N089; the source does not speak of nodal domains). Open for nonsingular harmonics: degrees 6 and 8. see `catalog/recheck/sweep_2026_12_29_older/report.md`, Section 1.
```

### N089: papers

**`paper/spherical-harmonic-components/main.tex`, line 47.**

Inserted after
```tex
This disproves a conjecture stated in Leydold's 1993 thesis.
```
new text:
```tex
 (The conjecture fails already in degree $10$, by an icosahedral harmonic from the physics of virus capsids; added in version~1.3.)
```

**`paper/spherical-harmonic-components/main.tex`, line 129.**

Inserted after
```tex
is false for all $n\in28\N$ with $n\ge2128$.
```
new text:
```tex
 (It is false also for $n=10$, see Remark~\ref{rem:ten}.)
```

**`paper/spherical-harmonic-components/main.tex`, line 132.**

Insert before the line that contains
```tex
Corollary~\ref{cor:leydold} does not affect the conjecture of \cite{Ley96} for all spherical harmonics:
```
the text
```tex
\begin{remark}[Degree ten]\label{rem:ten}
When this paper was written we did not know that a counterexample of small degree is implicit in the physics literature. Dharmavaram, Xie, Klug, Rudnick and Bruinsma \cite[Fig.~18(c)]{DXKRB17} state that the icosahedral harmonic of degree $10$ has thirty-two maxima, one for each of the $12$ pentamers and $20$ hexamers of a virus capsid. They do not speak of nodal domains. But these maxima are positive and lie in $32$ different nodal domains, so there is a nonsingular harmonic of degree $10=2k$ with at least $33$ nodal domains, more than $k^2+k+1=31$. An explicit formula for this harmonic and a short proof are on the sheet of problem N089.
\end{remark}
```

**`paper/spherical-harmonic-components/main.tex`, line 158.**

old:
```tex
the disproof of Leydold's 1993 conjecture for nonsingular harmonics;
```
new:
```tex
the disproof of Leydold's 1993 conjecture for nonsingular harmonics in the degrees $n\in28\N$, $n\ge2128$ (for degree $10$ see Remark~\ref{rem:ten});
```

**`paper/spherical-harmonic-components/main.tex`, line 933.**

Insert before the line that contains
```tex
\bibitem[Don14]{Don14}
```
the text
```tex
\bibitem[DXKRB17]{DXKRB17}
S.~Dharmavaram, F.~Xie, W.~Klug, J.~Rudnick and R.~Bruinsma, \emph{Orientational phase transitions and the assembly of viral capsids}, Phys. Rev. E \textbf{95} (2017), 062402. DOI 10.1103/PhysRevE.95.062402; arXiv:1701.04452.
```

**`paper/spherical-harmonics-nodal-count/main.tex`, line 50.**

old:
```tex
this disproves a conjecture in Leydold's thesis of 1993.
```
new:
```tex
this disproves a conjecture in Leydold's thesis of 1993, which fails already in degree $10$ by a harmonic from the physics of virus capsids.
```

**`paper/spherical-harmonics-nodal-count/main.tex`, line 158.**

Inserted after
```tex
and $n\ge2128$ is sufficient in Corollary~\ref{c:leydold}.
```
new text:
```tex
 The conjecture in \cite[p.~66]{Ley93} fails also for $n=10$: the icosahedral harmonic of degree $10$ has $32$ maxima \cite[Fig.~18(c)]{DXKRB17}, which lie in different nodal domains, so there is a nonsingular harmonic of degree $10$ with at least $33>31$ nodal domains (short proof on the sheet of problem N089).
```

**`paper/spherical-harmonics-nodal-count/main.tex`, line 739.**

old:
```tex
and it is larger for all large multiples of $28$. We do not know it for any other even degree.
```
new:
```tex
and it is larger for $n=10$ \cite{DXKRB17} and for all large multiples of $28$. We do not know its value for any even $n\ge6$, nor whether it is $m^2+m+1$ for $n=6$ or $n=8$.
```

**`paper/spherical-harmonics-nodal-count/main.tex`, line 778.**

Insert before the line that contains
```tex
\bibitem[Don14]{Don14}
```
the text
```tex
% the same entry [DXKRB17] as above
```

The titles and main theorems of both papers stay right. What changes: the degrees n ≥ 2128 divisible by 28 are no longer the first counterexamples to the conjecture for nonsingular harmonics. The explicit harmonic and the short proof are on the sheet, Section "Previous results", and can be copied into a remark. Dates and versions: line 42 of the first paper.

## 11. N054 — `problems/N054-measures-in-c-whose-principal-value-cauchy-trans/problem.tex`

### N054: sentences changed on the sheet (5 places; line numbers of the new file)

**Line 64** (old file: 64).

Inserted before
```tex
\item \emph{What is open in the literature:} a description of these measures.
```
new text:
```tex
\item \emph{Solutions with atoms in fluid dynamics: stationary point vortices and vortex sheets.} For a real measure $\nu$ the complex conjugate of $\mathcal C\nu/(2\pi i)$ is the velocity field of an ideal fluid with the vorticity $\nu$. So $C(\nu)=0$ $\nu$-a.e.\ means that every point vortex (atom) and every point of every vortex sheet (density on a curve) is at rest. (The usual notion of a stationary sheet is wider: on a closed curve a velocity along the sheet is allowed.) For finitely many atoms the following is known.\\
(a) \emph{Generic masses.} K.~A.~O'Neil \cite{ON87} (1987): if $\sum_jm_j\delta_{z_j}$, with $m_j\ne0$, is a solution, then $\sum_{i<j}m_im_j=0$ (Lemma~1.2.1). Conversely let $n\ge3$. For all $(m_1,\dots,m_n)\in\C^n$ with $m_1=1$ and $\sum_{i<j}m_im_j=0$, except for those in a subvariety of codimension one, there are exactly $(n-2)!$ solutions $\sum_jm_j\delta_{z_j}$ up to maps $z\mapsto b(z+a)$ of the points $z_j$ (Theorem~5.1.1; read in a machine-read copy of the text; quoted in the same form in \cite[Section~1]{CN14}).\\
(b) \emph{Two values of the masses.} For masses $\pm1$ solutions exist only for $\frac{k(k+1)}2$ and $\frac{k(k-1)}2$ atoms of the two kinds, and the atoms are exactly the zeros of two consecutive Adler--Moser polynomials; the polynomials were found by Burchnall and Chaundy \cite{BC30}, and Bartman \cite{Bar84} saw the connection with vortices. For masses $-1$ and $2$ the polynomials of Loutsenko \cite{Lou04} play the same role. In both cases these are all solutions with finitely many atoms; see the survey of Loutsenko and Yermolayeva \cite[Sections~2 and~3]{LY24} and Clarkson \cite[Theorem~3.1]{Cla09}. For other pairs of masses we found no complete list in the literature.\\
(c) \emph{Atoms together with densities on curves.} O'Neil \cite{ON18b} (2018; we read only the abstract) finds equilibria of point vortices and bounded vortex sheets; velocity and density are expressed by a rational function whose parameters are the positions and strengths of the point vortices. Compare the elementary solutions with atoms in the section \emph{Our progress}. Uniformly rotating configurations of point vortices and of sheets on one line are in \cite{ON18a} (abstract read); see also \cite{ON09}.\\
These results do not describe the solutions with infinitely many atoms, and for generic masses they count the solutions but do not give them.
```

**Line 80** (old file: 75).

old:
```tex
Then $R/\rho$ is the Cauchy transform of a solution, which has atoms at the points $c_j$.
```
new:
```tex
Then $R/\rho$ is the Cauchy transform of a solution, which has atoms at the points $c_j$ (for real measures compare the equilibria of point vortices and vortex sheets in \cite{ON18b}).
```

**Line 232** (old file: 227).

Inserted after
```tex
\item \emph{A characterization of the solutions with atoms}, positive or complex. (A)(b) keeps the equation at the atoms as a hypothesis; so it says nothing about purely atomic measures.
```
new text:
```tex
 For finitely many atoms the literature on point vortices has the necessary condition $\sum_{i<j}m_im_j=0$, the number of solutions for generic masses and complete lists for the mass ratios $-1$ and $-2$, see Section~\ref{sec:prev}.
```

**Line 266** (old file: 261).

old:
```tex
\href{https://github.com/aadrianvv/kiwi-math-slopdrop/blob/768b6b6e4724903ebbe9e11f91552598cbdaecd7/research/major-open-problems-2026-12-16/analysis/critical-reflectionless-interval-support.md}{commit 768b6b6e4}).
```
new:
```tex
\href{https://github.com/aadrianvv/kiwi-math-slopdrop/blob/768b6b6e4724903ebbe9e11f91552598cbdaecd7/research/major-open-problems-2026-12-16/analysis/critical-reflectionless-interval-support.md}{commit 768b6b6e4}); no longer public on 29~December 2026.
```

**Line 281** (old file: 276).

Inserted before
```tex
\bibitem{Rod16} R.~Rodiac
```
new text:
```tex
\bibitem{ON87} K.~A.~O'Neil, \emph{Stationary configurations of point vortices}, Trans.\ Amer.\ Math.\ Soc.\ \textbf{302} (1987), no.~2, 383--425; DOI 10.1090/S0002-9947-1987-0891628-1.
\bibitem{CN14} P.-L.~Cheung, T.~W.~Ng, \emph{Finiteness of fixed equilibrium configurations of point vortices in the plane with background flow}, arXiv:1409.2284 (2014).
\bibitem{BC30} J.~L.~Burchnall, T.~W.~Chaundy, \emph{A set of differential equations which can be solved by polynomials}, Proc.\ London Math.\ Soc.\ (2) \textbf{30} (1930), 401--414 (quoted from \cite{LY24}).
\bibitem{Bar84} A.~B.~Bartman, \emph{A new interpretation of the Adler--Moser KdV polynomials: interaction of vortices}, in: Nonlinear and Turbulent Processes in Physics, vol.~3 (R.~Z.~Sagdeev, ed.), Harwood, 1984, 1175--1181 (quoted from \cite{LY24}).
\bibitem{Lou04} I.~Loutsenko, \emph{Equilibrium of charges and differential equations solved by polynomials}, J.\ Phys.\ A \textbf{37} (2004), 1309--1321; DOI 10.1088/0305-4470/37/4/017 (quoted from \cite{LY24}).
\bibitem{LY24} I.~Loutsenko, O.~Yermolayeva, \emph{Vortices and factorization}, arXiv:2403.07537 (2024; version~4, 1~June 2025).
\bibitem{Cla09} P.~A.~Clarkson, \emph{Vortices and polynomials}, Stud.\ Appl.\ Math.\ \textbf{123} (2009), no.~1, 37--62; DOI 10.1111/j.1467-9590.2009.00446.x; arXiv:0901.0139.
\bibitem{ON09} K.~A.~O'Neil, \emph{Relative equilibria of vortex sheets}, Phys.\ D \textbf{238} (2009), no.~4, 379--383; DOI 10.1016/j.physd.2008.11.002.
\bibitem{ON18a} K.~A.~O'Neil, \emph{Relative equilibria of point vortices and linear vortex sheets}, Phys.\ Fluids \textbf{30} (2018), no.~10, 107101; DOI 10.1063/1.5044536.
\bibitem{ON18b} K.~A.~O'Neil, \emph{Dipole and multipole flows with point vortices and vortex sheets}, Regul.\ Chaotic Dyn.\ \textbf{23} (2018), no.~5, 519--529; DOI 10.1134/S1560354718050039.
```

### N054: proposal for `problems.yaml`

Field `our_status` (line 1829), one place.

old:
```text
Open: a characterization of the solutions with atoms;
```
new:
```text
Open: a characterization of the solutions with atoms (for real measures these are the point vortices and vortex sheets at rest; for finitely many atoms the literature has the number of solutions for generic masses, O’Neil 1987, and complete lists for the mass ratios −1 and −2, the Adler–Moser and Loutsenko polynomials);
```

`status_refs`: add
```yaml
  - label: 'K. A. O’Neil, Trans. Amer. Math. Soc. 302 (1987); finitely many atoms (stationary point vortices): exactly (n − 2)! solutions up to similarity for generic masses with Σ m_i m_j = 0'
    url: https://doi.org/10.1090/S0002-9947-1987-0891628-1
    locator: Lemma 1.2.1, Theorem 5.1.1
  - label: 'I. Loutsenko, O. Yermolayeva, Vortices and factorization, arXiv preprint (2024, version 4 of 2025); survey: atoms with masses ±1 (Adler–Moser polynomials) and with masses −1 and 2 (Loutsenko polynomials)'
    url: https://arxiv.org/abs/2403.07537
    locator: Sections 2, 3
```

Not proposed here: the project's own new statement on solutions with atoms. It is being audited elsewhere and is not on the sheet.

### N054: proposal for the openness block

`catalog/openness/B_riesz.md`, new line after line 432:
```markdown
- 2026-12-29 (PT): literature status unchanged (STILL OPEN). Literature on solutions with atoms (point vortices and vortex sheets at rest): K. A. O'Neil, Trans. AMS 302 (1987), 383–425, Lemma 1.2.1 (necessary: $\sum_{i<j}m_im_j=0$) and Theorem 5.1.1 (exactly $(n-2)!$ solutions up to similarity for generic masses with this condition); masses $\pm1$: Adler–Moser polynomials (Burchnall–Chaundy 1930, Bartman 1984), masses $-1,2$: Loutsenko polynomials (J. Phys. A 37 (2004), 1309–1321), complete lists in these two cases (survey: Loutsenko–Yermolayeva, arXiv:2403.07537, Sections 2 and 3); atoms with sheets: O'Neil, Regul. Chaotic Dyn. 23 (2018), 519–529 (abstract read). Infinitely many atoms and a description for general masses: nothing found.
```

### N054: papers

No correction is needed. Optional sentence for `paper/pv-cauchy-structure/main.tex`, after line 64 ("A point mass is a solution."): "Solutions with finitely many atoms are the stationary configurations of point vortices; for generic masses their number is known \cite{ON87}, and for masses $\pm1$ and for masses $-1,2$ all of them are known (Adler--Moser and Loutsenko polynomials, see \cite{LY24})."

## 12. N183 — `problems/N183-existence-of-large-amplitude-boltzmann-shock-pro/problem.tex`

### N183: sentences changed on the sheet (4 places; line numbers of the new file)

**Line 29** (old file: 29).

old:
```tex
no existence theorem for strong shocks of the Boltzmann equation was found in the literature.\\
```
new:
```tex
no existence theorem for strong shocks of the Boltzmann equation was found in the literature before our result of 22~December 2026. For hard spheres there are two later independent proofs, by K.~Jin \cite{Jin26} and D.~Wynter \cite{Wyn26} (unrefereed; not checked by us).\\
```

**Line 61** (old file: 61).

old:
```tex
The 2026 works \cite{DLZ,CKK} treat only small amplitude.
\end{itemize}
```
new:
```tex
The 2026 works \cite{DLZ,CKK} treat only small amplitude.
\item \emph{Later independent proofs for hard spheres} (unrefereed; statements read, proofs not checked by us). Our result was recorded on 22~December 2026, 08:12~PT. K.~Jin \cite[Theorem~1]{Jin26} (public since 24~December, 13:53~PT): for every Mach number $M>1$ there is a nonnegative profile that is continuous in $x$ with values in $L^1((1+|\xi|^2)\,d\xi)$; as in our proof there are finite-dimensional approximations and an index argument. D.~Wynter \cite{Wyn26} (public since 28~December, 18:37~PT; a formal proof, machine-checked according to the author): a positive profile for every $M>1$, analytic in $x$, and, for $M$ close to $1$, uniqueness up to translation among all profiles that are continuous in $x$ and tend to $\mathcal M_\pm$ in the supremum norm with the weight $(1+|\xi|^2)^4$. He continues the weak shocks to all $M>1$ by Fredholm theory, without approximation by finite systems; he states that private versions of the existence proof were complete on 15~December (profiles that depend on $\xi_\perp$ only through $|\xi_\perp|$) and on 21~December (without this restriction).
\end{itemize}
```

**Line 225** (old file: 224).

old:
```tex
\item \emph{Hard spheres, structure of strong shocks:} uniqueness up to translation;
```
new:
```tex
\item \emph{Hard spheres, structure of strong shocks:} uniqueness up to translation (for $M$ close to $1$ see \cite{Wyn26} and Section~\ref{sec:prev});
```

**Line 288** (old file: 287).

Inserted before
```tex
\bibitem{TS} S.~Takahashi
```
new text:
```tex
\bibitem{Jin26} K.~Jin, \emph{Hard-sphere Boltzmann shock profiles at arbitrary Mach number}, Hexagon preprint 2612.07595v1 (25~December 2026), 21~pp., \url{https://hexagonmath.org/2612.07595v1}; first public version of 24~December: \href{https://github.com/yuiyuiui/AI4MResearch/blob/dd395bc738b8ae8e2d5c0b5e03be100b86b7bfbe/papers/hard-sphere-boltzmann-shock-profiles/paper.pdf}{commit dd395bc73} of a public repository; not refereed; automated assistance disclosed by the author.
\bibitem{Wyn26} D.~Wynter, \emph{Large-amplitude shock profiles for the hard-sphere Boltzmann equation}, formal proof with a description, version~0.1.0 (29~December 2026), DOI 10.5281/zenodo.25736362; public repository \url{https://github.com/dlwynter/boltzmann-shocks-lean}, commit 7a13a93cb; not refereed; automated assistance disclosed by the author.
```

### N183: proposal for `problems.yaml`

Field `our_status` (line 6833), one place.

old:
```text
(2026). New as far as we can tell. Known before:
```
new:
```text
(2026). New as far as we can tell when it was recorded (22 December 2026). Later independent proofs for hard spheres, unrefereed and not checked by us: K. Jin (public since 24 December 2026) and D. Wynter (public since 28 December 2026; a formal proof, with uniqueness up to translation for weak shocks). Known before:
```

`status_refs`: add
```yaml
  - label: 'K. Jin, Hexagon preprint 2612.07595 (25 December 2026; first public version of 24 December; unrefereed; automated assistance disclosed by the author; statement read): later independent proof for hard spheres at every Mach number'
    url: https://hexagonmath.org/2612.07595v1
    locator: Theorem 1
  - label: 'D. Wynter, formal proof, version 0.1.0 (29 December 2026; unrefereed; automated assistance disclosed by the author; statements read): later independent proof for hard spheres at every Mach number, with uniqueness for weak shocks and analyticity in x'
    url: https://doi.org/10.5281/zenodo.25736362
```

### N183: proposal for the openness block

`catalog/openness/F_operators_pde.md`, new line after line 464:
```markdown
- 2026-12-29 (PT): status unchanged (answered by this project; recorded on 2026-12-22, 08:12 PT). Two later independent proofs for hard spheres, unrefereed, statements read, not checked by us: K. Jin, *Hard-sphere Boltzmann shock profiles at arbitrary Mach number*, Hexagon 2612.07595v1 (25 December 2026; first public on 24 December, 21:53 UTC), Theorem 1; D. Wynter, *Large-amplitude shock profiles for the hard-sphere Boltzmann equation*, formal proof, DOI 10.5281/zenodo.25736362 (29 December 2026; repository public since 01:31 UTC of this day), with uniqueness up to translation for weak shocks in a weighted class and analyticity in $x$. Wynter states that private versions existed on 15 and 21 December and calls the three results independent.
```

### N183: papers

**`paper/boltzmann-shock-profiles/main.tex`, line 173.**

old:
```tex
As far as we know, Theorems~\ref{thm:main}--\ref{thm:every} are new.
```
new:
```tex
As far as we know, Theorems~\ref{thm:main}--\ref{thm:every} were new when they were recorded (22~December 2026). (Note added on 29~December 2026: for hard spheres there are two later independent proofs that profiles exist at every Mach number, not refereed and not checked by us, by Jin \cite{Jin26}, public since 24~December, and by Wynter \cite{Wyn26}, a formal proof, public since 28~December; Wynter also has uniqueness up to translation for weak shocks in a class of profiles.)
```

**`paper/boltzmann-shock-profiles/main.tex`, line 1644.**

Insert before the line that contains
```tex
\bibitem{Kr}
```
the text
```tex
\bibitem{Jin26}
K.~Jin, \emph{Hard-sphere Boltzmann shock profiles at arbitrary Mach number}, unrefereed preprint, Hexagon 2612.07595v1, 25~December 2026.

\bibitem{Wyn26}   % at its alphabetical place
D.~Wynter, \emph{Large-amplitude shock profiles for the hard-sphere Boltzmann equation}, formal proof, version~0.1.0, 29~December 2026, DOI 10.5281/zenodo.25736362.
```

Optional: the same note in the paragraph on open questions, where uniqueness is named: "for $M$ close to $1$ uniqueness up to translation is announced in \cite{Wyn26}".

## 13. N107 — `problems/N107-fixed-and-periodic-points-of-the-intersection-bo/problem.tex`

### N107: sentences changed on the sheet (2 places; line numbers of the new file)

**Line 141** (old file: 141).

old:
```tex
One automated reader of this project has read the proof line by line and found no gap, 28~December 2026.) Rotations are absorbed:
```
new:
```tex
One automated reader of this project has read the proof line by line and found no gap, 28~December 2026. Zh.~Wang \cite[Theorem~1.1]{Wan26}, 29~December, unrefereed, not checked by us, has the convergence in fixed coordinates and a rate that is the same for all bodies: $d_{BM}(\mathcal I^jK,B_d)-1\le C_d\theta_d^{\,j}$ for every origin-symmetric convex body $K\subset\R^d$, with $C_d<\infty$ and $\theta_d<1$ that depend only on $d$.) Rotations are absorbed:
```

**Line 207** (old file: 207).

old:
```tex
18~December 2026, 15:06~PT (not accessible on 28~December 2026).\par}
```
new:
```tex
18~December 2026, 15:06~PT (no longer public on 29~December 2026).\par}
\bibitem[Wan26]{Wan26} Zh.~Wang, \emph{Global convex intersection-body dynamics and fixed-frame polar limits}, unrefereed preprint (automated assistance disclosed by the author), 29~December 2026, DOI 10.5281/zenodo.25741552.
```

### N107: proposal for `problems.yaml`

Field `our_status` (line 3925), one place.

old:
```text
for star bodies the Banach-Mazur distance to the ball tends to 1 or to infinity).
```
new:
```text
for star bodies the Banach-Mazur distance to the ball tends to 1 or to infinity). Later unrefereed texts of A. Vázquez (18 December 2026) and Zh. Wang (29 December 2026) prove for convex bodies convergence in fixed coordinates, with rates.
```

`status_refs`: add
```yaml
  - label: Zh. Wang, preprint (29 December 2026, unrefereed; not checked by this project) — the iterates of origin-symmetric convex bodies converge to the ball modulo GL at a uniform exponential rate, and in fixed coordinates after normalization of the volume
    url: https://doi.org/10.5281/zenodo.25741552
    locator: Theorem 1.1
```

### N107: proposal for the openness block

`catalog/openness/D_convex.md`, new line after line 176:
```markdown
- 2026-12-29 (PT), N107: status unchanged. Later text: Zh. Wang, *Global convex intersection-body dynamics and fixed-frame polar limits*, 29 December 2026, DOI 10.5281/zenodo.25741552 (unrefereed; statement read, not checked), Theorem 1.1: for every n ≥ 3 the iterates of all origin-symmetric convex bodies tend to the ball in the Banach–Mazur distance with one exponential rate, and in fixed coordinates after normalization of the volume. The author does not claim the classification of the periodic points. The repository with the text of 18 December is no longer public on 29 December 2026.
```

### N107: papers

**`paper/intersection-twisted/main.tex`, line 119.**

old:
```tex
One automated reader of this project has read the proof and found no gap.)
```
new:
```tex
One automated reader of this project has read the proof and found no gap. Note added on 29~December 2026: a preprint of Zh.~Wang \cite[Theorem~1.1]{Wan26} of this day, not refereed and not checked by us, has the same convergence and the bound $\dBM(I^jK,B_n)-1\le C_n\theta_n^{\,j}$ with $\theta_n<1$ and $C_n$ independent of $K$.)
```

**`paper/intersection-twisted/main.tex`, line 766.**

Insert before the line that contains
```tex
\bibitem[WWL15]{WWL15}
```
the text
```tex
\bibitem[Wan26]{Wan26}
Zh.~Wang, \emph{Global convex intersection-body dynamics and fixed-frame polar limits}, unrefereed preprint, 29~December 2026, DOI 10.5281/zenodo.25741552.
```

## 14. N114 — `problems/N114-gardner-s-problem-7-6-existence-constant-perimet/problem.tex`

### N114: sentences changed on the sheet (4 places; line numbers of the new file)

**Line 112** (old file: 112).

old:
```tex
coincide if their central $k$-dimensional sections have the same surface areas \cite{Vaz26b} (19~December, 09:42~PT).
```
new:
```tex
coincide if their central $k$-dimensional sections have the same surface areas \cite{Vaz26b} (19~December, 09:42~PT). (Later Zh.~Wang \cite[Theorem~1.1]{Wan26}, 28~December, unrefereed, not checked by us, gives the same statement, also for two different axes; his Theorem~1.2 is an estimate as in our Theorem~2 for the hyperplane sections in $\R^n$, for two bodies whose radial functions are close to $1$ in $W^{2,\infty}$.)
```

**Line 368** (old file: 368).

old:
```tex
\url{https://github.com/aadrianvv/kiwi-math-slopdrop/blob/1048912de4/research/major-open-problems-2026-12-16/geometry/gardner-sectional-intrinsic-local-generic.md}.
```
new:
```tex
\url{https://github.com/aadrianvv/kiwi-math-slopdrop/blob/1048912de4/research/major-open-problems-2026-12-16/geometry/gardner-sectional-intrinsic-local-generic.md} (no longer public on 29~December 2026).
```

**Line 369** (old file: 369).

old:
```tex
\url{https://github.com/aadrianvv/kiwi-math-slopdrop/blob/b0d88d238d/research/major-open-problems-2026-12-16/geometry/gardner-central-section-perimeters-rough-revolution-global.md}.
```
new:
```tex
\url{https://github.com/aadrianvv/kiwi-math-slopdrop/blob/b0d88d238d/research/major-open-problems-2026-12-16/geometry/gardner-central-section-perimeters-rough-revolution-global.md} (no longer public on 29~December 2026).
```

**Line 370** (old file: 370).

old:
```tex
\url{https://github.com/aadrianvv/kiwi-math-slopdrop/blob/4d7bad8686/research/gardner-star-section-perimeters/PROOF.md} (not accessible on 28~December 2026).
```
new:
```tex
\url{https://github.com/aadrianvv/kiwi-math-slopdrop/blob/4d7bad8686/research/gardner-star-section-perimeters/PROOF.md} (no longer public on 29~December 2026).
\bibitem[Wan26]{Wan26} Zh.~Wang, \emph{Central section boundary areas: uniqueness for rough convex bodies of revolution and local Sobolev stability}, unrefereed preprint (automated assistance disclosed by the author), dated 28~December 2026, DOI 10.5281/zenodo.25743614 (29~December 2026).
```

### N114: proposal for `problems.yaml`

`status_refs`: add
```yaml
  - label: Zh. Wang, preprint (28 December 2026, unrefereed; not checked by this project) — two origin-symmetric convex bodies of revolution, also about different axes and without smoothness, coincide if their central k-dimensional sections have the same surface areas; stability for two bodies near the ball
    url: https://doi.org/10.5281/zenodo.25743614
    locator: Theorems 1.1, 1.2
```

### N114: proposal for the openness block

`catalog/openness/D_convex.md`, new line after line 348:
```markdown
- 2026-12-29 (PT): status unchanged. Later text on bodies of revolution: Zh. Wang, *Central section boundary areas: uniqueness for rough convex bodies of revolution and local Sobolev stability*, 28 December 2026, DOI 10.5281/zenodo.25743614 (unrefereed; statements read, not checked), Theorem 1.1: two origin-symmetric convex bodies of revolution in ℝⁿ, about any two axes and without smoothness, coincide if their central k-sections have equal surface areas for one k, 2 ≤ k ≤ n−1 (for one axis this was announced by A. Vázquez on 19 December 2026); Theorem 1.2: two-sided stability for two bodies that are W^{2,∞}-close to the ball.
```

`catalog/openness/D_convex.md`, line 329 (status line of the block; needed because the new line is now the last one): "see the last line of this block" becomes "see the line of 2026-12-28 (13:43 PT) in this block".

### N114: papers

**`paper/constant-section-perimeters-r3/main.tex`, line 107.**

old:
```tex
the latter by a research draft that is not refereed and that we have not checked \cite{Vaz26}.
```
new:
```tex
the latter by a research draft that is not refereed and that we have not checked \cite{Vaz26}; a later preprint of Zh.~Wang \cite[Theorem~1.1]{Wan26} (28~December 2026, not refereed, not checked by us) also proves this, and for two convex bodies of revolution with different axes.
```

**`paper/constant-section-perimeters-r3/main.tex`, line 667.**

Insert after the line that contains
```tex
\bibitem[Vaz26]{Vaz26}
```
the text
```tex
\bibitem[Wan26]{Wan26} Zh.~Wang, \emph{Central section boundary areas: uniqueness for rough convex bodies of revolution and local Sobolev stability}, unrefereed preprint, 28~December 2026, DOI 10.5281/zenodo.25743614.   % after [Vaz26]
```

## 15. N115 — `problems/N115-gardner-s-problem-7-6-uniqueness/problem.tex`

### N115: sentences changed on the sheet (4 places; line numbers of the new file)

**Line 169** (old file: 169).

old:
```tex
Without convexity this is false \cite{Vaz26c}.
```
new:
```tex
Without convexity this is false \cite{Vaz26c}. For convex bodies neither smoothness nor a common axis is needed, by a later text of Zh.~Wang \cite[Theorem~1.1]{Wan26} (28~December 2026, unrefereed, not checked by us; the same without regularity was announced by A.~V\'azquez Velasco on 19~December, see N114): two origin-symmetric convex bodies of revolution in $\R^n$ whose central $k$-dimensional sections have the same surface areas, for one $k$ with $2\le k\le n-1$, coincide.
```

**Line 216** (old file: 216).

old:
```tex
\url{https://github.com/aadrianvv/kiwi-math-slopdrop/commit/73d8872955}.
```
new:
```tex
\url{https://github.com/aadrianvv/kiwi-math-slopdrop/commit/73d8872955} (no longer public on 29~December 2026).
```

**Line 217** (old file: 217).

old:
```tex
\url{https://github.com/aadrianvv/kiwi-math-slopdrop/commit/b438ad6507}.
```
new:
```tex
\url{https://github.com/aadrianvv/kiwi-math-slopdrop/commit/b438ad6507} (no longer public on 29~December 2026).
```

**Line 218** (old file: 218).

old:
```tex
(not accessible on 28~December 2026).
```
new:
```tex
(no longer public on 29~December 2026).
\bibitem[Wan26]{Wan26} Zh.~Wang, \emph{Central section boundary areas: uniqueness for rough convex bodies of revolution and local Sobolev stability}, unrefereed preprint (automated assistance disclosed by the author), dated 28~December 2026, DOI 10.5281/zenodo.25743614 (29~December 2026).
```

### N115: proposal for `problems.yaml`

`status_refs`: add
```yaml
  - label: Zh. Wang, preprint (28 December 2026, unrefereed; not checked by this project) — uniqueness holds for two origin-symmetric convex bodies of revolution, also about different axes and without smoothness
    url: https://doi.org/10.5281/zenodo.25743614
    locator: Theorem 1.1
```

### N115: proposal for the openness block

`catalog/openness/D_convex.md`, new line after line 368:
```markdown
- 2026-12-29 (PT): status unchanged. Later text: uniqueness for two origin-symmetric convex bodies of revolution without smoothness and with any two axes (Zh. Wang, DOI 10.5281/zenodo.25743614, Theorem 1.1; see the last line of P137-Q3).
```

### N115: papers

Optional: in `paper/section-perimeters-nonuniqueness` and `paper/central-section-perimeters`, where bodies of revolution are discussed, the same reference as for N114. No sentence becomes wrong.

## 16. N123 — `problems/N123-restricted-versions-of-the-homothety-conjecture/problem.tex`

### N123: sentences changed on the sheet (5 places; line numbers of the new file)

**Line 41** (old file: 41).

old:
```tex
\textbf{Note of 28~December 2026:} on this day the public repository with the texts of V\'azquez could not be opened (error~404), so the links to it may not work.
```
new:
```tex
\textbf{Note of 29~December 2026:} the public repository with the texts of V\'azquez is no longer public (error~404 on 28 and 29~December), so the links to it do not work.
```

**Line 118** (old file: 118).

Inserted before
```tex
\item \textbf{One $\delta$, bodies of revolution (December 2026).} Stancu
```
new text:
```tex
\item \textbf{Infinitely many $\delta$ (later).} Zh.~Wang \cite[Theorems~1 and~2, Corollary~3]{Wan26} (29~December 2026, unrefereed; statements read, proofs not checked by us): a planar convex body, symmetric or not, that is homothetic to $K_\delta$ for infinitely many $\delta\in(0,\frac12\mathrm{vol}_2(K))$ is an ellipse. A convex body $K\subset\R^n$, $n\ge2$, that is homothetic to $K_{\delta_j}$ for a sequence $\delta_j\to\frac12\mathrm{vol}_n(K)$ is an ellipsoid; if $\partial K$ is real-analytic, every infinite set of $\delta$ is enough. The centers of the homotheties may depend on $\delta$.
```

**Line 485** (old file: 484).

old:
```tex
(\href{https://github.com/aadrianvv/kiwi-math-slopdrop/blob/af7a17066e2aec48f0e4e1a80a6aaf4683909334/research/floating-homothety-higher/PLANAR-ALL.md}{commit af7a17066}).
```
new:
```tex
(\href{https://github.com/aadrianvv/kiwi-math-slopdrop/blob/af7a17066e2aec48f0e4e1a80a6aaf4683909334/research/floating-homothety-higher/PLANAR-ALL.md}{commit af7a17066}; no longer public on 29~December 2026).
```

**Line 486** (old file: 485).

old:
```tex
(\href{https://github.com/aadrianvv/kiwi-math-slopdrop/blob/179835ddf73201f4ccc3b00444af0aa6141c60c4/research/floating-homothety-higher/BLOCKS.md}{commit 179835ddf}).
```
new:
```tex
(\href{https://github.com/aadrianvv/kiwi-math-slopdrop/blob/179835ddf73201f4ccc3b00444af0aa6141c60c4/research/floating-homothety-higher/BLOCKS.md}{commit 179835ddf}; no longer public on 29~December 2026).
```

**Line 489** (old file: 488).

old:
```tex
research/floating-homothety-higher/PLANAR.md}{commit c21b2314c}).
```
new:
```tex
research/floating-homothety-higher/PLANAR.md}{commit c21b2314c}); no longer public on 29~December 2026.
\bibitem[Wan26]{Wan26} Zh.~Wang, \emph{Accumulation of homothetic floating-body levels}, unrefereed preprint (automated assistance disclosed by the author), 29~December 2026, DOI 10.5281/zenodo.25742452.
```

### N123: proposal for `problems.yaml`

Field `solution_citation` (line 4644), one place.

old:
```text
research draft in the public collection of the author, 14 December 2026, 04:03 PT (commit af7a17066;
```
new:
```text
research draft in the public collection of the author, 14 December 2026, 04:03 PT (commit af7a17066; no longer public on 29 December 2026;
```

`label`, line 4655 (dead link).

old:
```text
with orthogonal block symmetry (14 December 2026; research draft, unrefereed;
```
new:
```text
with orthogonal block symmetry (14 December 2026; research draft, no longer public on 29 December 2026; unrefereed;
```

`label`, line 4661 (dead link).

old:
```text
smooth nonsymmetric counterexamples (14 December 2026; research draft, unrefereed,
```
new:
```text
smooth nonsymmetric counterexamples (14 December 2026; research draft, no longer public on 29 December 2026; unrefereed,
```

`status_refs`: add
```yaml
  - label: Zh. Wang, Accumulation of homothetic floating-body levels, preprint (29 December 2026, unrefereed; not checked by this project) — a planar convex body, symmetric or not, that is homothetic to infinitely many of its bodies of flotation is an ellipse; for n ≥ 2 a sequence of densities tending to 1/2 is enough
    url: https://doi.org/10.5281/zenodo.25742452
    locator: Theorems 1, 2, Corollary 3
```

### N123: proposal for the openness block

`catalog/openness/D_convex.md`, new line after line 552:
```markdown
- 2026-12-29 (PT): status unchanged. The repository is no longer public (error 404 on 28 and 29 December). Later text: Zh. Wang, *Accumulation of homothetic floating-body levels*, 29 December 2026, DOI 10.5281/zenodo.25742452 (unrefereed; statements read, not checked): a planar convex body, symmetric or not, that is homothetic to K_δ for infinitely many δ is an ellipse, with centers of homothety that may depend on δ (Theorem 1); for n ≥ 2 the same for a sequence δ_j → vol(K)/2 (Theorem 2) and, if the boundary is real-analytic, for every infinite set of δ (Corollary 3).
```

`catalog/openness/D_convex.md`, line 529 (status line of the block; needed because the new line is now the last one): "see the last two lines of this block" becomes "see the lines of 2026-12-22 (16:50 PT) and 2026-12-28 in this block".

### N123: papers

Optional, for `paper/flotation-homothety/main.tex` and `paper/flotation-homothety-symmetric/main.tex`: "A later preprint of Zh.~Wang (29~December 2026, not refereed, not checked by us) proves that a planar convex body, symmetric or not, that is homothetic to infinitely many of its bodies of flotation is an ellipse." No sentence of these papers becomes wrong.

## 17. N124 — `problems/N124-a-continuum-of-affinely-inequivalent-non-ellipti/problem.tex`

### N124: sentences changed on the sheet (2 places; line numbers of the new file)

**Line 100** (old file: 100).

Inserted before
```tex
\item \textbf{What was missing before the work below.}
```
new text:
```tex
\item \textbf{One body and several densities (later).} By Zh.~Wang \cite[Theorem~1]{Wan26} (29~December 2026, unrefereed; statement read, proof not checked by us) a planar convex body that is not an ellipse is homothetic to its body of flotation for only finitely many densities $D<\frac12$. This does not concern the number of affine classes.
```

**Line 139** (old file: 138).

old:
```tex
research/floating-homothety-higher/PROOF.md}{commit 9fb352de9}).
```
new:
```tex
research/floating-homothety-higher/PROOF.md}{commit 9fb352de9}; no longer public on 29~December 2026).
\bibitem[Wan26]{Wan26} Zh.~Wang, \emph{Accumulation of homothetic floating-body levels}, unrefereed preprint (automated assistance disclosed by the author), 29~December 2026, DOI 10.5281/zenodo.25742452.
```

### N124: proposal for `problems.yaml`

`status_refs`: add
```yaml
  - label: Zh. Wang, Accumulation of homothetic floating-body levels, preprint (29 December 2026, unrefereed; not checked by this project) — a planar convex body that is not an ellipse is homothetic to its body of flotation for only finitely many densities
    url: https://doi.org/10.5281/zenodo.25742452
    locator: Theorem 1
```

### N124: proposal for the openness block

`catalog/openness/D_convex.md`, new line after line 565:
```markdown
- 2026-12-29 (PT): status unchanged. By a later text of Zh. Wang (DOI 10.5281/zenodo.25742452, Theorem 1; see P144-Q1) a planar convex body that is not an ellipse is homothetic to its body of flotation for only finitely many densities D < 1/2. This does not concern the number of affine classes.
```

### N124: papers

No change needed in `paper/flotation-continuum`.

## 18. N219 — `problems/N219-endpoint-0-local-smoothing-for-the-wave-equation/problem.tex`

### N219: sentences changed on the sheet (2 places; line numbers of the new file)

**Line 114** (old file: 114).

Inserted before
```tex
For the proof of this inequality and the credits see N160 and N157;
```
new text:
```tex
A later independent proof is due to D.~Goel \cite[Theorem~1.2]{Goel3} (first version 25~December 2026, 17:15~PT; not refereed; statement read, proof not checked by us): the conjecture for every $d\ge3$ in the full range of $p$, and in Theorem~1.1 the inequality of N160; it rests on \cite{LS26} and \cite{Te} in the whole range. Our result was recorded on 22~December 2026, 04:13~PT. 
```

**Line 137** (old file: 137).

Inserted before
```tex
\bibitem{Te3} F.~Temur,
```
new text:
```tex
\bibitem{Goel3} D.~Goel, \emph{Sogge's local smoothing conjecture for waves proven with zero loss above the critical exponent in 3D and higher}, preprint, version~1, 26~December 2026, 01:15~UTC, DOI 10.5281/zenodo.25643897; version~3 with the title \emph{The endpoint local smoothing conjecture holds in three and higher dimensions}: Hexagon preprint 2612.09746v1 (28~December 2026), 57~pp., \url{https://hexagonmath.org/2612.09746v1}; not refereed; automated assistance disclosed by the author.
```

### N219: proposal for `problems.yaml`

Field `our_status` (line 8204), one place.

old:
```text
Nothing of the conjecture remains open;
```
new:
```text
A later independent proof for every d ≥ 3 is in a preprint of D. Goel (first version of 25 December 2026, 17:15 PT; unrefereed, not checked by us); ours was recorded on 22 December 2026, 04:13 PT. Nothing of the conjecture remains open;
```

`status_refs`: add
```yaml
  - label: 'D. Goel, preprint (version 1: 26 December 2026, 01:15 UTC; version 3: Hexagon 2612.09746, 28 December 2026; unrefereed; automated assistance disclosed by the author; statement read) — later independent proof of the endpoint for every d ≥ 3, on the basis of the manuscript of N158 and of the preprint of Temur'
    url: https://doi.org/10.5281/zenodo.25643897
    locator: Theorem 1.2
```

### N219: proposal for the openness block

`catalog/openness/ATT_attributed.md`, new line after line 183:
```markdown
- 2026-12-29 (PT): status unchanged (literature: PARTIALLY SOLVED; answered by this project together with the literature on 2026-12-22, 04:12 PT). *Later independent proof (preprint, statement read, not checked):* D. Goel, *Sogge's Local Smoothing Conjecture for Waves Proven with Zero Loss Above the Critical Exponent in 3D and Higher*, version 1 of 26 December 2026, 01:15 UTC, DOI 10.5281/zenodo.25643897; version 3: *The Endpoint Local Smoothing Conjecture Holds in Three and Higher Dimensions*, Hexagon 2612.09746v1 (28 December 2026); unrefereed, automated assistance disclosed. Theorem 1.2: the endpoint for every d ≥ 3 and 2d/(d−1) < p < ∞; Theorem 1.1: the inequality for spherical measures with arbitrary coefficients (N160); Theorem 1.3: radial multipliers (N157). It rests on the manuscript of P062-Q2 and on F. Temur, arXiv:2611.07085, in the whole range.
```

`catalog/openness/ATT_attributed.md`, line 164 (status line of the block; needed because the new line is now the last one): "see the last line of this block" becomes "see the lines of 2026-12-21 and 2026-12-22 in this block".

### N219: papers

**`paper/radial-multipliers-decoupling/main.tex`, line 176.**

Inserted after
```tex
and the fact that for $p<\pst$ decoupling suffices.
```
new text:
```tex
 (Note added on 29~December 2026: a later preprint of Goel \cite{Go2}, first version of 26~December 2026, 01:15~UTC, not refereed and not checked by us, proves $\mathrm{Sph}(p,d)$, \eqref{eq:char} and \eqref{eq:ls} for every $d\ge3$ and the whole ranges of the exponents, under $(\mathrm{LS})_d$ and $(\mathrm{RS})_d$.)
```

**`paper/radial-multipliers-decoupling/main.tex`, line 1067.**

Insert before the line that contains
```tex
\bibitem{GOPSS}
```
the text
```tex
\bibitem{Go2} D.~Goel, \emph{Sogge's local smoothing conjecture for waves proven with zero loss above the critical exponent in 3D and higher}, unrefereed preprint, version~1, 26~December 2026, DOI 10.5281/zenodo.25643897; version~3: Hexagon 2612.09746v1, 28~December 2026.
```

The sheets N157, N159 and N160 are not in the list of this task and were not changed. Goel's Theorems 1.1 (spherical measures with arbitrary coefficients, N160) and 1.3 (radial multipliers, N157) concern them as well; the same bibliography entry can be used there.

## 19. Sheets on which only the dead link was marked

The remark "(no longer public on 29 December 2026)" was added; commit and date of the citation were kept. On N112 and N113 nothing else was touched. I opened the address again on 29 December 2026, 12:37 PT: error 404. The remark was also added on N054, N107, N108, N114, N115, N123 and N124 (see there); with these all 12 sheets that cite the repository carry it.

### N062 — `problems/N062-marshall-smith-angular-mass-inequality-without-u/problem.tex`

**Line 259.**

old:
```tex
since 22~December 2026 also on the main branch, number S0449.
```
new:
```tex
since 22~December 2026 also on the main branch, number S0449 (no longer public on 29~December 2026).
```

**Line 260.**

old:
```tex
on the main branch also in S0449 (there \texttt{PROOF.md}).
```
new:
```tex
on the main branch also in S0449, there \texttt{PROOF.md} (no longer public on 29~December 2026).
```

`problems.yaml`, `solution_citation`, line 2130.

old:
```text
(https://github.com/aadrianvv/kiwi-math-slopdrop, commit 28440f42b0;
```
new:
```text
(https://github.com/aadrianvv/kiwi-math-slopdrop, commit 28440f42b0; no longer public on 29 December 2026;
```

### N109 — `problems/N109-bonnesen-klee-uniqueness-from-maximal-sections-a/problem.tex`

**Line 305.**

old:
```tex
geometry/bonnesen-analytic-bodies-of-revolution-joint-rigidity.md}.
```
new:
```tex
geometry/bonnesen-analytic-bodies-of-revolution-joint-rigidity.md} (no longer public on 29~December 2026).
```

### N112 — `problems/N112-the-fifth-busemann-petty-problem/problem.tex`

**Line 710.**

old:
```tex
(\texttt{FIFTH.md}, \texttt{TWO-BLOCKS.md}, \texttt{MANY-BLOCKS.md}, \texttt{SECTION-ESTIMATES.md}).\par}
```
new:
```tex
(\texttt{FIFTH.md}, \texttt{TWO-BLOCKS.md}, \texttt{MANY-BLOCKS.md}, \texttt{SECTION-ESTIMATES.md}) (no longer public on 29~December 2026).\par}
```

`problems.yaml`, `label`, line 4168.

old:
```text
A. Vázquez, public repository (14 December 2026, unrefereed;
```
new:
```text
A. Vázquez, public repository (14 December 2026, no longer public on 29 December 2026; unrefereed;
```

`catalog/openness/D_convex.md`, new line after line 296:
```markdown
- 2026-12-29 (PT), N112: the public repository named in the line of 2026-12-22, 16:54 PT, is no longer public (error 404). Status unchanged.
```

### N113 — `problems/N113-the-eighth-busemann-petty-problem/problem.tex`

**Line 689.**

old:
```tex
(\texttt{EIGHTH.md}, \texttt{EIGHTH-BLOCKS.md}).\par}
```
new:
```tex
(\texttt{EIGHTH.md}, \texttt{EIGHTH-BLOCKS.md}) (no longer public on 29~December 2026).\par}
```

`problems.yaml`, `label`, line 4232.

old:
```text
A. Vázquez, public repository (14 December 2026, unrefereed;
```
new:
```text
A. Vázquez, public repository (14 December 2026, no longer public on 29 December 2026; unrefereed;
```

`catalog/openness/D_convex.md`, new line after line 325:
```markdown
- 2026-12-29 (PT), N113: the public repository named in the line of 2026-12-22, 16:54 PT, is no longer public (error 404). Status unchanged.
```

`catalog/openness/D_convex.md`, line 300: "see the last line of this block" becomes "see the line of 2026-12-29 (11:36 PT) in this block".

### N116 — `problems/N116-the-planar-barker-larman-problem/problem.tex`

**Line 381.**

old:
```tex
geometry/barker-larman-ellipsoid-general-inner.md}.\par}
```
new:
```tex
geometry/barker-larman-ellipsoid-general-inner.md} (no longer public on 29~December 2026).\par}
```

**Line 382.**

old:
```tex
geometry/yaskin-zhang-many-nested-tangent-section-counterexamples.md}.
```
new:
```tex
geometry/yaskin-zhang-many-nested-tangent-section-counterexamples.md} (no longer public on 29~December 2026).
```

**Line 383.**

old:
```tex
geometry/barker-larman-poncelet-parity.md}.
```
new:
```tex
geometry/barker-larman-poncelet-parity.md} (no longer public on 29~December 2026).
```

## 20. The dead repository in papers, README and catalog

`README.md`, lines 19–21, is written by `scripts/build_index.py` (line 281). Proposal: "On 28 December 2026 it could not be opened (error 404), so links to it may not work." becomes "It is no longer public (error 404 on 28 and 29 December 2026), so links to it do not work." Labels in `problems.yaml`: see N108, N123, N062, N112, N113. The labels of the solution references of N062 (lines 2134 and 2137) and N123 (line 4648) can get the same words "no longer public on 29 December 2026;" before "unrefereed".

Papers: 19 files cite the repository. Proposed remark, before the final period of the entry: "(no longer public on 29~December 2026)".

| file | line | end of the entry now | change |
|---|---|---|---|
| `paper/barker-larman-counterexample/main.tex` | 1289 | `…try/barker-larman-ellipsoid-general-inner.md}.` | add the remark before the final period |
| `paper/barker-larman-counterexample/main.tex` | 1291 | `…ny-nested-tangent-section-counterexamples.md}.` | add the remark before the final period |
| `paper/barker-larman-planar/main.tex` | 565 | `…try/barker-larman-ellipsoid-general-inner.md}.` | add the remark before the final period |
| `paper/barker-larman-planar/main.tex` | 566 | `…ny-nested-tangent-section-counterexamples.md}.` | add the remark before the final period |
| `paper/barker-larman-planar/main.tex` | 567 | `…16/geometry/barker-larman-poncelet-parity.md}.` | add the remark before the final period |
| `paper/bergman-angular-mass-sectors/main.tex` | 477 | `…olinkurl{ortel-smith-bergman-angular-mass.md}.` | add the remark before the final period |
| `paper/bergman-angular-mass-sectors/main.tex` | 480 | `…{ortel-smith-bergman-sharp-weighted-angle.md}.` | add the remark before the final period |
| `paper/bergman-angular-mass/main.tex` | 444 | `…olinkurl{ortel-smith-bergman-angular-mass.md}.` | add the remark before the final period |
| `paper/bonnesen-counterexample/main.tex` | 1178 | `…lytic-bodies-of-revolution-joint-rigidity.md}.` | add the remark before the final period |
| `paper/busemann-petty-5-certificates/main.tex` | 568 | `…semann-petty-fifth/HIGH.md}{commit b856d444f}.` | add the remark before the final period |
| `paper/busemann-petty-5-certificates/main.tex` | 570 | `…-two-blocks/MANY-BLOCKS.md}{commit d24e99054}.` | add the remark before the final period |
| `paper/busemann-petty-5-certificates/main.tex` | 572 | `…emann-petty-eighth/HIGH.md}{commit 1c738215a}.` | add the remark before the final period |
| `paper/busemann-petty-5/main.tex` | 1458 | `…semann-petty-fifth/HIGH.md}{commit b856d444f}.` | add the remark before the final period |
| `paper/busemann-petty-5/main.tex` | 1460 | `…-two-blocks/MANY-BLOCKS.md}{commit d24e99054}.` | add the remark before the final period |
| `paper/busemann-petty-8-dimensions-five-six/main.tex` | 905 | `…emann-petty-eighth/HIGH.md}{commit 1c738215a}.` | add the remark before the final period |
| `paper/busemann-petty-8-dimensions-five-six/main.tex` | 907 | `…fifth-two-blocks/EIGHTH.md}{commit 41c167b86}.` | add the remark before the final period |
| `paper/busemann-petty-8/main.tex` | 979 | `…semann-petty-fifth/HIGH.md}{commit b856d444f}.` | add the remark before the final period |
| `paper/busemann-petty-8/main.tex` | 981 | `…-two-blocks/MANY-BLOCKS.md}{commit d24e99054}.` | add the remark before the final period |
| `paper/busemann-petty-8/main.tex` | 983 | `…emann-petty-eighth/HIGH.md}{commit 1c738215a}.` | add the remark before the final period |
| `paper/busemann-petty-8/main.tex` | 985 | `…fifth-two-blocks/EIGHTH.md}{commit 41c167b86}.` | add the remark before the final period |
| `paper/busemann-petty-8/main.tex` | 987 | `…nn-petty-second/GENERAL.md}{commit 294d946f1}.` | add the remark before the final period |
| `paper/busemann-petty-high-dimensions/main.tex` | 834 | `…semann-petty-fifth/HIGH.md}{commit b856d444f}.` | add the remark before the final period |
| `paper/busemann-petty-high-dimensions/main.tex` | 836 | `…-two-blocks/MANY-BLOCKS.md}{commit d24e99054}.` | add the remark before the final period |
| `paper/busemann-petty-high-dimensions/main.tex` | 838 | `…emann-petty-eighth/HIGH.md}{commit 1c738215a}.` | add the remark before the final period |
| `paper/busemann-petty-high-dimensions/main.tex` | 840 | `…fifth-two-blocks/EIGHTH.md}{commit 41c167b86}.` | add the remark before the final period |
| `paper/busemann-petty-high-dimensions/main.tex` | 842 | `…nn-petty-second/GENERAL.md}{commit 294d946f1}.` | add the remark before the final period |
| `paper/busemann-petty-revolution/main.tex` | 650 | `…semann-petty-fifth/HIGH.md}{commit b856d444f}.` | add the remark before the final period |
| `paper/busemann-petty-revolution/main.tex` | 652 | `…-two-blocks/MANY-BLOCKS.md}{commit d24e99054}.` | add the remark before the final period |
| `paper/busemann-petty-revolution/main.tex` | 654 | `…emann-petty-eighth/HIGH.md}{commit 1c738215a}.` | add the remark before the final period |
| `paper/busemann-petty-revolution/main.tex` | 656 | `…fifth-two-blocks/EIGHTH.md}{commit 41c167b86}.` | add the remark before the final period |
| `paper/central-section-perimeters/main.tex` | 1134 | `…ROOF.md} (not accessible on 28~December 2026).` | replace “(not accessible on 28~December 2026)” by the remark |
| `paper/constant-section-perimeters-r3/main.tex` | 667 | `…drianvv/kiwi-math-slopdrop/commit/b0d88d238d}.` | add the remark before the final period |
| `paper/flotation-homothety-symmetric/main.tex` | 753 | `…thety-higher/PLANAR-ALL.md}{commit af7a17066}.` | add the remark before the final period |
| `paper/flotation-homothety-symmetric/main.tex` | 756 | `…homothety-higher/BLOCKS.md}{commit 179835ddf}.` | add the remark before the final period |
| `paper/flotation-homothety-symmetric/main.tex` | 759 | `…omothety-higher/UNIFORM.md}{commit 4fb16175f}.` | add the remark before the final period |
| `paper/flotation-homothety/main.tex` | 1906 | `…thety-higher/PLANAR-ALL.md}{commit af7a17066}.` | add the remark before the final period |
| `paper/intersection-twisted/main.tex` | 764 | `…3f} (not accessible on 28~December 2026).\par}` | replace “(not accessible on 28~December 2026)” by the remark |
| `paper/projection-body-fixed-points-3d/main.tex` | 758 | `…6bc1458} (not accessible on 28~December 2026).` | replace “(not accessible on 28~December 2026)” by the remark |
| `paper/pv-cauchy-structure/main.tex` | 796 | `…ps://github.com/aadrianvv/kiwi-math-slopdrop}.` | add the remark before the final period |
| `paper/pv-cauchy-structure/main.tex` | 799 | `…onless-interval-support.md}{commit 768b6b6e4}.` | add the remark before the final period |
| `paper/section-perimeters-nonuniqueness/main.tex` | 1048 | `…drianvv/kiwi-math-slopdrop/commit/73d8872955}.` | add the remark before the final period |
| `paper/section-perimeters-nonuniqueness/main.tex` | 1051 | `…drianvv/kiwi-math-slopdrop/commit/b438ad6507}.` | add the remark before the final period |
| `paper/section-perimeters-nonuniqueness/main.tex` | 1054 | `…ROOF.md} (not accessible on 28~December 2026).` | replace “(not accessible on 28~December 2026)” by the remark |

## 21. Applied on 29 December 2026 (written at 15:47 PT)

All proposals of Sections 3 to 20 were applied between 14:53 and 15:35 PT, on the order of the coordinator, except those in Section 22.

- **`problems.yaml`** (14:53 PT; N164 again at 15:36): N054, N062, N069, N089, N093, N107, N108, N112, N113, N114, N115, N122, N123, N124, N164, N183, N219, N225, N230. A program checked: every old string exactly once in its entry, 237 entries before and after, only the intended fields changed (`our_status`, `solution_citation`, `status_refs`, `solution_refs`), no change of `literature_status`, `progress`, `result`, `recorded`, `recorded_commit`, `short_title`; N019, N189, N190 untouched. In addition to the strings above, the labels in `solution_refs` of N062 (two) and N123 (one) say "no longer public on 29 December 2026;". All new links were opened (the publisher of O'Neil 1987 refuses automated requests).
- **`catalog/openness/*.md`** (14:54 PT, credits 15:27 PT): one dated line for each of N054, N069, N089, N093, N107, N108, N112, N113, N114, N115, N122, N123, N124, N164, N183, N219, N225, N230, and for N017, N128, N133, N134 (Section 23); five status lines that said "see the last line of this block" now name the date. N069 (16:29 PT) and N089 (16:54 PT): one sentence each on the second check.
- **`scripts/build_index.py`**: the sentence on the dead repository. The index itself was not rebuilt.
- **Papers.** Each one: every old string occurred exactly once, `REVISIONS.md` has the exact old and new text, `STATUS.md` the version, time and md5; three or more LaTeX runs, no undefined references, no overfull lines.

| paper | pages | `main.tex` md5 | time (PT) |
|---|---|---|---|
| `sphere-skeletons` | 46 | 7c454e16aa73dfbcb569450f8868e51b | 15:07, corrected 16:26 |
| `boltzmann-shock-profiles` | 39 | e8a5c0d160b06400d17c607d82567d73 | 15:10 |
| `constant-width-minimal-volume` | 15 | 997d1a3c148f2d9945703951b908e26a | 15:10 |
| `projection-body-fixed-points-3d` | 17 | 33d4b5bbe323cb51985baeca87a2e882 | 15:10 |
| `projection-body-fixed-points` | 41 | 8bc70dcdb716eca445fcf4a9a3583670 | 15:10 |
| `triangle-dissection` | 10 | 8272b3f61c3911aa26d5fa78b7bb3b46 | 15:10 |
| `central-section-perimeters` | 25 | 4d7becc92f269c796af475fde103a008 | 15:19 |
| `congruent-convex-pieces` | 27 | e40304a8bb2955dd9e5a711d62b2ba86 | 15:19 |
| `constant-section-perimeters-r3` | 15 | c0940d0145579c36db847e5ed6617306 | 15:19 |
| `section-perimeters-nonuniqueness` | 22 | 910acd7cd38d6a1626b12983a88394c6 | 15:19 |
| `intersection-twisted` | 17 | 62bed01e667205fd50718cd148935e0d | 15:19 |
| `radial-multipliers-decoupling` | 24 | 23ac71ed984d6b4bc9c7e37b424e9173 | 15:19 |
| `barker-larman-planar` | 15 | 4e10c532bf36f7256404b351786b3be9 | 15:19 |
| `bergman-angular-mass` | 12 | 9d58e6148cee8576c48f1d730feacb55 | 15:19 |
| `spherical-harmonics-nodal-count` | 18 | 674b277d4a33e1646fd9d4cb9b1aeb90 | 15:25 |
| `bergman-angular-mass-sectors` | 10 | c4f7efb161de9f3452ce6b7686f6c7b3 | 15:25 |
| `bonnesen-counterexample` | 26 | 89c753434d1b3295a5de9385e37c265c | 15:25 |
| `barker-larman-counterexample` | 28 | 63c90adc9136e9a62e74e82883ce31a3 | 15:26 |
| `nodal-count-variance-upper` | 20 | ecae10fdefa2fb267811014e9741e137 | 15:27 |
| `flotation-homothety-symmetric` | 17 | d1b5ff7bc6858e8d493388d8775e6b63 | 15:27 |
| `spherical-harmonic-components` | 24 | 5bf435de509c812c0872396dc3fb724a | 15:33, corrected 16:54 |
| `flotation-homothety` | 46 | 3ca642c5b1f3061fc5bb48b496a38014 | 15:33 |

The texts in the papers differ a little from the proposals of Sections 3 to 20 (dates, wording, place of the bibliography entries); the exact texts are in the files `REVISIONS.md`. Two larger differences: (1) `spherical-harmonic-components` contains the harmonic of degree 10 and the short proof itself, not only a reference to the sheet; (2) `sphere-skeletons` also has the optional paragraph on critically fixed anti-rational maps, in the text after Question 13.3.

**New proofs.** (1) Proposition 7.1 of `sphere-skeletons` (version 3.1). A second reader who took no part in the text gave a blind proof and an own numerical test and then read all changed places and the sources: `paper/sphere-skeletons/SECOND_CHECK_bipyramid.md`, md5 7ec44138dce3e68c5946aeaff6cb3f99, VALID WITH FIXES. He found one sentence that I had missed (end of Section 1.1: "attained for N = 3, 4, 6, 12"), an incomplete reference and missing credits; all fixes were applied at 16:26 PT. (2) The harmonic of degree 10 in `spherical-harmonic-components` (version 1.3): the same reader, again with a blind proof first: `paper/spherical-harmonic-components/SECOND_CHECK_degree10.md`, md5 54946672630be114a083fcba55bd90f2, VALID WITH FIXES; all fixes were applied at 16:54 PT. His new argument, now in the paper, shows that the icosahedral harmonic itself is nonsingular and has exactly 33 nodal domains (before: only a small perturbation of it, at least 33); I checked it step by step and numerically. The auditors of the older versions have not read either text.

## 22. Left for later

These papers were excluded today, because other people work on them.

**(a) `paper/busemann-petty-revolution/main.tex`** (N108), line 134:

old:
```tex
there the products of two balls are further solutions \cite[Corollary~3.5]{PB}.
```
new:
```tex
there the products of two balls are further solutions \cite[Corollary~3.5]{PB}, and by an unrefereed preprint of Abas \cite[Theorem~5]{Aba26a} (27~December 2026, not checked by us) these products and the ellipsoids are all solutions.
```

new entry before `\bibitem[ANRY21]{ANRY21}` (line 592):
```tex
\bibitem[Aba26a]{Aba26a} O.~Abas, \emph{Fixed points of the second projection body operator are analytic or split}, unrefereed preprint, 27~December 2026, DOI 10.5281/zenodo.25693580.
```

**(b) Dead repository.** Add " (no longer public on 29~December 2026)" before the final period of these entries:

- `paper/busemann-petty-5-certificates/main.tex`: lines 568, 570, 572
- `paper/busemann-petty-5/main.tex`: lines 1458, 1460
- `paper/busemann-petty-8-dimensions-five-six/main.tex`: lines 905, 907
- `paper/busemann-petty-8/main.tex`: lines 979, 981, 983, 985, 987
- `paper/busemann-petty-high-dimensions/main.tex`: lines 834, 836, 838, 840, 842
- `paper/busemann-petty-revolution/main.tex`: lines 650, 652, 654, 656
- `paper/pv-cauchy-structure/main.tex`: lines 796, 799

**(c) `paper/pv-cauchy-structure/main.tex`** (N054), optional: the sentence on point vortices in Section 11. `paper/cauchy-pv-zero-density` needs no change.

**(d) N157, N159, N160:** Goel's preprint (Section 18; unrefereed, statements read, proofs not checked) also has the inequality for spherical measures (Theorem 1.1, N160) and the characterization of radial multipliers (Theorem 1.3, N157); `report_new_papers.md`, Section 5, names N159 too. These sheets were not in my list and do not cite it.

**(e) N028:** no credit was added, see Section 24.

## 23. Second round on sheets (29 December 2026, 15:09 to 16:54 PT)

**Credits.** N017: Cotlar and Sadosky 1990 (abstract read) and Sadosky 1998, Theorem 3.5 (read). N128, N133: Tsirelson 1975 (abstract read; the Russian original has the pages 664–667, the translation 652–655). N134: Beauzamy and Enflo 1985 (not seen, quoted from later papers of Beauzamy), Beauzamy 1992, Lemma 3.2 (read; the constant was derived again), Beauzamy 1995, Corollary 2 (statement read); the consequence |ĥ(N)| ≤ 2·3^k·ρ^{|F|/2} for heads in one block is a two-line remark, checked by hand and numerically by the same reader who wrote it. N034: nothing to do; the sheet, `problems.yaml` and the openness block already have Theorems 1 and 6 of Eriksson. No status word and no field of `problems.yaml` was changed for these credits.

**Other changes.** N069: the paragraph on the paper (version 3.1). N164: Dilker's text was read twice by one reader. Version and page numbers of papers on ten sheets (table at the end of this section). A program compared all version and page numbers of the 22 changed papers on all sheets with the papers: they agree.

### N017

old:
```tex
\item \emph{Cotlar--Sadosky analogue:} no analogue for other CZOs was found.
```
new:
```tex
\item \emph{Cotlar--Sadosky analogue:} for the double Hilbert transform $H_xH_y$ on the torus $\mathbb T^2$ there is one. Cotlar and Sadosky \cite{CS90} (1990; only the abstract was read) characterize the pairs of weights by conditions of this type. For one weight \cite[Theorem~3.5]{Sad98}: $H_xH_y$ is bounded in $L^2(w)$ if and only if $\log w=u_1+H_xv_1=u_2+H_yv_2$ with bounded real functions $u_i,v_i$ and $\|v_i\|_\infty<\frac\pi2$. This is a product operator, not a CZO on $\R^2$. For CZOs other than $H$ no analogue was found.
```

old:
```tex
there is none for other operators, and there is no Cotlar--Sadosky-type criterion beyond $H$.
```
new:
```tex
there is none for other operators, and no Cotlar--Sadosky-type criterion is known for CZOs other than $H$.
```

old:
```tex
analogue of the Cotlar--Sadosky criterion for other operators. Theorem~\ref{t:cond}
```
new:
```tex
analogue of the Cotlar--Sadosky criterion for other CZOs. Theorem~\ref{t:cond}
```

Inserted before
```tex
\bibitem{LSSUT} M.~Lacey,
```
new text:
```tex
\bibitem{CS90} M.~Cotlar and C.~Sadosky, \emph{Two-parameter lifting theorems and double Hilbert transforms in commutative and non-commutative settings}, J. Math.\ Anal.\ Appl.\ \textbf{150} (1990), no.~2, 439--480; DOI 10.1016/0022-247X(90)90115-V.
\bibitem{Sad98} C.~Sadosky, \emph{Liftings of kernels shift-invariant in scattering systems}, in: Holomorphic Spaces, Math.\ Sci.\ Res.\ Inst.\ Publ.\ \textbf{33}, Cambridge Univ.\ Press, 1998, 303--336.
```

### N069

old:
```tex
version~3, 44~pp.; paper final, passed two independent paper audits). It contains
```
new:
```tex
version~3.1, 46~pp.; paper final; version~3 passed two independent paper audits, Proposition~7.1 was added later). It contains
```

old:
```tex
The other results of the fifth pass are not in the paper. Its question for which $N\ge5$ the bound $2N-4$ is attained is answered in Section~\ref{sec:prev} for every $N\ne5$;
the numerical search in the paper had missed the configurations with $N=7$ and $N\ge8$, $N\ne12$.
```
new:
```tex
The other results of the fifth pass are not in the paper. Proposition~7.1 of version~3.1
shows that the bound $2N-4$ is attained for every $N\ge6$ (see Section~\ref{sec:prev}; two derivations in this project, no formal audit). The numerical search in version~3 had missed these configurations for $N=7,\dots,20$, $N\ne12$.
```

**Later changes on N069** (16:19 PT, after the second check of the paper):

old:
```tex
there are ten of them, that is, $2N-4$. By Table~4.1
```
new:
```tex
there are ten of them, that is, $2N-4$; they also found $2N-4$ of them for the regular tetrahedron, octahedron and icosahedron, and they proved the bound $2N-4$ for $N\ge4$ and all states with nonnegative coefficients in the basis of the Dicke states \cite[Theorem~1]{AMM10}, up to rotations of Dicke states (all points in two antipodal points). By Table~4.1
```

old:
```tex
that every symmetric state of $N$ qubits that is not a Dicke state has at most
```
new:
```tex
that every symmetric state of $N$ qubits that is not a Dicke state up to a rotation has at most
```

old:
```tex
(see Section~\ref{sec:prev}; two derivations in this project, no formal audit)
```
new:
```tex
(see Section~\ref{sec:prev}; three derivations in this project, one of them blind, by a second reader who also checked the printed proof line by line: \texttt{paper/\allowbreak sphere-skeletons/\allowbreak SECOND\_CHECK\_bipyramid.md})
```

old:
```tex
DOI 10.1088/1367-2630/12/7/073025; arXiv:1003.5643.
```
new:
```tex
DOI 10.1088/1367-2630/12/7/073025; arXiv:1003.5643 (section numbers as in the arXiv version).
```

### N089

Changes after the second check of the paper (16:54 PT):

old:
```tex
(2017) state that the icosahedral harmonic of degree $10$ has thirty-two maxima, one for each of the
```
new:
```tex
(2017) use the icosahedral harmonic of degree $10$ for a density with thirty-two maxima, one for each of the
```

old:
```tex
gives a nonsingular harmonic of degree $10$ with $N\ge32$. (We checked
```
new:
```tex
gives a nonsingular harmonic of degree $10$ with $N\ge32$. In fact $h$ itself is nonsingular and has exactly $33$ nodal domains; the proof counts the zeros of $h$ on the planes of symmetry (\texttt{paper/\allowbreak spherical-harmonic-components}, end of the note in Section~1). (We checked
```

old:
```tex
(\texttt{paper/spherical-harmonic-components/main.pdf}, version~1.3, 23~pp.;
```
new:
```tex
(\texttt{paper/spherical-harmonic-components/main.pdf}, version~1.3, 24~pp.;
```

### N128

old:
```tex
for the spectrum $\{2^k\}$ the power $2$ is optimal, even for arcs. See problem N080.)
```
new:
```tex
for the spectrum $\{2^k\}$ the power $2$ is optimal, even for arcs. See problem N080.) An older uniform theorem for Hadamard gaps, also with real frequencies, concerns the large values of $f$: by B.~S.~Tsirelson \cite{Tsi} (1975; abstract read) there are, for every set $A\subset[0,1]$ of positive measure, a number $\alpha>0$ and one function $F\ge0$ with $\int_0^1e^{\alpha F}<\infty$ such that $|f|\le F$ a.e.\ for all $f$ with the given spectrum and $|f|\le1$ a.e.\ on $A$.
```

Inserted before
```tex
\bibitem{Sar} A.~Sartori,
```
new text:
```tex
\bibitem{Tsi} B.~S.~Tsirel'son, \emph{Some properties of lacunary series and Gaussian measures that are connected with uniform versions of the Egorov and Luzin properties}, Teor.\ Verojatnost.\ i Primenen.\ \textbf{20} (1975), no.~3, 664--667 (Russian); English transl.\ Theory Probab.\ Appl.\ \textbf{20} (1975), no.~3, 652--655, DOI 10.1137/1120074.
```

### N133

old:
```tex
under the hypothesis on $D\Lambda$ (Theorem~4.3 and Appendix~A of arXiv v3, integer $p>2$).
```
new:
```tex
under the hypothesis on $D\Lambda$ (Theorem~4.3 and Appendix~A of arXiv v3, integer $p>2$). For Hadamard gaps, also with real frequencies, a uniform theorem of another kind is older: by B.~S.~Tsirelson \cite{Tsi} (1975; abstract read) there are, for every set $A\subset[0,1]$ of positive measure, a number $\alpha>0$ and one function $F\ge0$ with $\int_0^1e^{\alpha F}<\infty$ such that $|f|\le F$ a.e.\ for all $f$ with the given spectrum and $|f|\le1$ a.e.\ on $A$. The abstract does not say how $\alpha$ and $F$ depend on the measure of $A$.
```

Inserted before
```tex
\bibitem{ST} M.~Saucedo,
```
new text:
```tex
\bibitem{Tsi} B.~S.~Tsirel'son, \emph{Some properties of lacunary series and Gaussian measures that are connected with uniform versions of the Egorov and Luzin properties}, Teor.\ Verojatnost.\ i Primenen.\ \textbf{20} (1975), no.~3, 664--667 (Russian); English transl.\ Theory Probab.\ Appl.\ \textbf{20} (1975), no.~3, 652--655, DOI 10.1137/1120074.
```

### N134

Inserted before
```tex
\item \textbf{Related theory.} The pointwise one-sided theory
```
new text:
```tex
\item \textbf{Heads in one block: concentration at low degrees.} Suppose that in item (4) below the nonzero coefficients $\hat h(j)$, $j<N$, lie in a block of $k$ positions next to $N$. Then $h=z^{N-k}g$ with $g\in H^2$, and the first $k+1$ coefficients $c_j$ of $g$ satisfy $\bigl(\sum_{j\le k}|c_j|^2\bigr)^{1/2}\ge|\hat h(N)|$. Beauzamy and Enflo \cite{BE} (1985; quoted from \cite{Bea92,Bea95}) introduced this condition under the name \emph{concentration at low degrees} and proved a generalized Jensen inequality for polynomials. In the form of Beauzamy \cite[Lemma~3.2]{Bea92} (1992): if $\|g\|_2=1$ and $\bigl(\sum_{j\le k}|c_j|^2\bigr)^{1/2}\ge d$, then $\int_{\mathbb T}\log|g|\,d\mu\ge2\log(3^{-k}d)-1$. If $\|g\|_\infty=1$, then $\int_{\mathbb T}\log|g|\,d\mu\ge\frac{1+r}{1-r}\log(r^kd)$ for $0<r<1$ \cite[Corollary~2]{Bea95} (1995; it follows from a sharp inequality). With Jensen's inequality for the integral over $F$ the first estimate gives $|\hat h(N)|\le2\cdot3^k\rho^{|F|/2}$, that is, the inequality of item (4) for heads in one block. These papers do not treat heads with gaps.
```

old:
```tex
it is a prediction problem that was solved exactly by Nakazi \cite{Nak}.
```
new:
```tex
it is a prediction problem that was solved exactly by Nakazi \cite{Nak}; an estimate of the kind needed in (4) is older, see the item on Beauzamy and Enflo in Section~\ref{sec:prev}.
```

Inserted before
```tex
\bibitem{Nak} T.~Nakazi,
```
new text:
```tex
\bibitem{BE} B.~Beauzamy, P.~Enflo, \emph{Estimations de produits de polyn\^omes}, J.\ Number Theory \textbf{21} (1985), no.~3, 390--412, DOI 10.1016/0022-314X(85)90062-9.
\bibitem{Bea92} B.~Beauzamy, \emph{Estimates for $H^2$ functions with concentration at low degrees and applications to complex symbolic computation}, J.\ Reine Angew.\ Math.\ \textbf{433} (1992), 1--44, DOI 10.1515/crll.1992.433.1.
\bibitem{Bea95} B.~Beauzamy, \emph{A generalized Jensen's inequality for bounded analytic functions}, Illinois J.\ Math.\ \textbf{39} (1995), no.~2, 196--203, DOI 10.1215/ijm/1255986543.
```

### N164

old:
```tex
A reader of this project read it once from beginning to end and saw no gap; this was not a line-by-line check.
```
new:
```tex
One reader of this project read it twice from beginning to end, recomputed the exponents and the costs of all terms of the force, and saw no gap; the constants in the estimates were not computed, and there was no second reader.
```

### Version and page numbers of papers

| sheet | line | paper | old | new |
|---|---|---|---|---|
| N062 | 230 | `bergman-angular-mass-sectors` | version~1.2, 9~pp. | version~1.3, 10~pp. |
| N062 | 232 | `bergman-angular-mass` | version~1.2, 12~pp. | version~1.3, 12~pp. |
| N089 | 253 | `spherical-harmonic-components` | version~1.2, 23~pp. | version~1.3, 23~pp.; "version~1.2 notes only" is followed by ", version~1.3 the counterexample of degree $10$ with its proof" |
| N107 | 183 | `intersection-twisted` | version~1.2, 17~pp. | version~1.3, 17~pp. |
| N108 | 359 | `projection-body-fixed-points-3d` | version~1.1, 17~pp. | version~1.2, 17~pp. |
| N108 | 361 | `projection-body-fixed-points` | version~4.1, 41~pp. | version~4.2, 41~pp. |
| N114 | 332 | `central-section-perimeters` | version~2.3, 25~pp. | version~2.4, 25~pp. |
| N115 | 188 | `central-section-perimeters` | version~2.3, 25~pp. | version~2.4, 25~pp. |
| N116 | 343 | `barker-larman-counterexample` | version~2.1, 28~pp. | version~2.2, 28~pp. |
| N116 | 345 | `barker-larman-planar` | version~1.4, 15~pp. | version~1.5, 15~pp. |
| N122 | 317 | `constant-width-minimal-volume` | 14~pp. | 15~pp., with notes of 29~December |
| N123 | 456 | `flotation-homothety-symmetric` | version~1.4, 16~pp. | version~1.5, 17~pp. |
| N230 | 364 | `congruent-convex-pieces` | 26~pp. | 27~pp. |

## 24. Not used: a withdrawn preprint

D. Rule, *Rubio de Francia's extrapolation theorem and sparse bounds*, arXiv:2608.22988, is named as a possible credit for N017 and N028 in `sweep_2026_12_29_older/report.md` (Section 2, "Near misses") and in `notes_C.md` (lines 13 and 131), and in the order for this round for N133 and N128. **The author withdrew it on 25 August 2026** (version 2; page opened on 29 December, 15:42 PT): "Theorem 1.6 is not true, as the example of the iterated maximal function, which is not weak-type (1,1), shows." It is not cited on any sheet, in `problems.yaml`, in `catalog/openness` or in the `main.tex` of any paper (searched), and it should not be. The two files of the search should get a remark.

## 25. Findings of the two reports that are not on the sheets (for the coordinator)

State: `report_new_papers.md` of 16:35 PT, `sweep_2026_12_29_older/report.md` of 16:37 PT. A program searched the sheets for each text at 15:45 PT; the texts below are missing there. Not checked by me; [own] = derivation of the search, not to be used before an audit. Sheets that integrators are editing today are left out.

- **N018, N019:** S.-Y. A. Chang, J. M. Wilson, T. H. Wolff, Comment. Math. Helv. 60 (1985): the same Dini condition for a bump, sharp (quoted from a survey).
- **N033, N034:** D. Dzindzalieta, Liet. Mat. Rink. 46 (2006), 433–438; A. Osękowski, Statist. Probab. Lett. 80 (2010), 2009–2013.
- **N050, N058:** D. Goel, Hexagon 2612.10042 (parabolic uniform rectifiability from two singular integrals; regular measures only).
- **N053:** J. Mateu, L. Prat, arXiv:1912.11257 (bounded operators on a purely unrectifiable set that is not AD-regular).
- **N054:** positive solutions with connected support are the equilibrium measures of Pólya–Chebotarev continua (Grötzsch 1930, Lavrentiev 1930, 1934; K. Schiefermayr, Acta Math. Hungar. 142 (2014), arXiv:1306.6170; H. Stahl, arXiv:1205.3811); the step to our equation is [own] (`report.md`, 1.4 (iii)). Yu. Baryshnikov, B. Shapiro, J. Anal. Math. 144 (2021), Section 6.
- **N069 [own], a remark that is not used:** Aulbach's Conjecture 23 (thesis 2011) is true for all symmetric states, not only for N different points. If the points a_j have multiplicities m_j, Σm_j = N, and d of them are different, then h = Σm_j/(z−a_j) and R = h/(N−zh) is a rational function of degree d−1; the critical points of Σm_j·log|x−a_j| are the solutions of z̄ = R(z), and U_zz/|U_zz̄| = R′ there, so every local maximum has |R′| ≤ 1. By the theorem of Luce, Sète and Liesen used in Remark 5.6(a) of the paper there are at most 2d−4 ≤ 2N−4 of them if d ≥ 3; for d ≤ 2 there is one, except for two antipodal points (Dicke states up to a rotation). Numerical test: 600 random sets with d ≤ 5 and multiplicities ≤ 5; 598 agree, in two the program did not find all critical points; the tetrahedron with all multiplicities 3 has 4 = 2d−4 maxima. Written by me, read by nobody else. It could be added to the remark in the paper after a check.
- **N082:** J.-P. Henry, A. Parusiński 2003, 2004 (moduli of bi-Lipschitz equivalence of functions).
- **N088, N091, N096:** Marinucci–Stecconi, arXiv:2612.36792, Corollary 3.10, as on N225: a lower bound for the variance at levels u ≠ 0, nothing at level 0.
- **N093:** S. A. Molchanov, A. K. Stepanov, Teor. Mat. Fiz. 67 (1986), 177–185; K. S. Alexander, S. A. Molchanov, J. Stat. Phys. 77 (1994), 627–643 (abstract).
- **N110:** V. Guillemin, Adv. Math. 27 (1978), 273–286; H. Widom, Adv. Math. 31 (1979), 63–66: a quadratic functional of the same kind as in Lemma V of the sheet, for eigenvalue clusters on S² (near miss).
- **N110, N122:** Y. Onoda, Hexagon 2612.02754 (bodies in ℝ³ whose projections all have a rotation symmetry of order ≥ 3: constant width, volume at least 197/224 of the ball; abstract). **N122:** H. Ma, Hexagon 2612.04790 (claims the Kneser–Poulsen conjecture; abstract).
- **N113:** A. Koide, DOI 10.6084/m9.figshare.35478157 (23 December 2026), Theorem 1.2: n = 4, 5, 6, later than ours; also a tool for N112. **N112 family:** A. Prymak, arXiv:2612.39407 (the ball is not extremal in the seventh problem in ℝ³).
- **N130, N134:** S. Akhtari, J. D. Vaaler, Int. J. Number Theory 15 (2019), Theorem 1.1: 8 log 2 + δ in place of the exponent 66, with another constant factor [own] (`report.md`, 1.5; written for N131).
- **N088, N096, N225 [own claim, hostile check running at 16:37 PT]:** Section 1.20: Var N(f_n) ≥ c·n^{1+κ} with some κ > 0, for the sphere and for the random plane wave (the sheet N096 has only c·n); it uses the unrefereed text of B. Chen.
- **N138 [own, hostile check running at 16:37 PT]:** Section 1.19: the inequality for runs of equal length at equal distances, one of the open cases named on the sheet.
- **N010, N017, N028, N051, N052, N110, N162 [own]:** by-products at the end of Section 2; they settle no open item.
- **N138:** I. Klemes, Canad. Math. Bull. 36 (1993) (abstract); Zhen Wang, DOI 10.5281/zenodo.25742348, after A. E. Alsalem, arXiv:2612.03970 (integer frequencies only).
- **N141:** condition (D) is the Orlicz property of X* restricted to multiples of the system; M. Talagrand, Invent. Math. 107 (1992), Theorem 7.1: weaker than cotype 2.
- **N157, N159, N160:** D. Goel, DOI 10.5281/zenodo.25643897, see Section 22 (d).
- **N162:** A. Edrei, Compositio Math. 7 (1940), 20–88, Lemma 10: the sequences now called Leja sequences, 17 years before Leja. Near misses: DOI 10.5281/zenodo.24887221 (Fekete points on a square); R. Shah, J. Urschel, arXiv:2608.19189.
- **N164:** K. Ohkitani, T. Sakajo, Nonlinearity 23 (2010), 3029–3051 (numerics without a force: smooth evolution persists); R. K. Scott, D. G. Dritschel, Phys. Rev. Lett. 112 (2014), 144505 (numerics: cascade of filaments).
- **N189, N190:** G. Brown, Q. Yin 1993 (abstract: asks for sums of thin sets in two bases); S. Hokanson, *Intervals in sums of self-similar sets* (same repository and commit as the text on the sheets), Theorems 1.1 and 1.3: intervals for almost all parameters.
- **N223:** [own], new at 15:44 PT, Section 1.18: the lower bound for all bounded sets with interior points that are definable in *any* o-minimal expansion of the real field; this would settle one item under "Still open". Also A. E. Alsalem, arXiv:2612.39753, Theorem 2.2 (near miss).

**Build environment.** The LaTeX package `texlive-lang-cyrillic` is not installed on this machine. The sheets N125, N127, N128, N129, N130 and N138 load Russian without a fallback, so `scripts/build.sh` stops with an error for them here (N101 has a fallback and builds without the Russian text). N128 was built with a private copy: `TEXMFHOME=/tmp/sheetupd/cyr/x/usr/share/texlive/texmf-dist TEXMFVAR=/tmp/sheetupd/cyr/var`.
