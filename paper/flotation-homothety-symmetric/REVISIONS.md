Curated by Paata Ivanisvili

# Revisions: paper/flotation-homothety-symmetric

## Version 1.6 (07:28 PT, 30 December 2026): a preprint has a new version; the paper stays FINAL

Reason: `catalog/recheck/sweep_2026_12_29/report_new_papers.md`, Sections 2 ("still missing") and 5 (N123).

1. version line
   Old:
```tex
\date{Version 1.5, 29 December 2026}
```
   New:
```tex
\date{Version 1.6, 30 December 2026}
```

2. Section 1.2, last paragraph
   Old:
```tex
was also proved by Stancu in an unrefereed preprint \cite[Theorem~1]{Sta26} of 18~December 2026.
```
   New:
```tex
was also proved by Stancu in an unrefereed preprint \cite{Sta26} of 18~December 2026; version~2 of 29~December proves Theorem~\ref{thm:plane} for all origin-symmetric planar bodies \cite[Theorem~2]{Sta26}.
```

3. Section 1.3, known results
   Old:
```tex
Stancu (unrefereed preprint \cite[Theorem~1]{Sta26}) proved for every $\delta\in(0,\frac12|K|)$, without regularity assumptions, that $K$ is an ellipsoid if $K_\delta$ is a positive homothetic copy of $K$ and $K$ is an origin-symmetric convex body of revolution in $\R^n$, $n\ge3$, or an origin-symmetric convex body in $\R^2$ with an axis of symmetry. She derives an integral equation on the meridian curve from the centroids of the sets that are cut off, and applies a maximum principle to a quotient. Her theorem is the case $p=1$ of Theorem~\ref{thm:rev} and a part of Theorem~\ref{thm:plane}; it does not cover the other bodies in these two theorems.
```
   New:
```tex
Stancu (unrefereed preprint \cite{Sta26}) proved for every $\delta\in(0,\frac12|K|)$, without regularity assumptions, that $K$ is an ellipsoid if $K_\delta$ is a positive homothetic copy of $K$ and $K$ is an origin-symmetric convex body of revolution in $\R^n$, $n\ge3$ \cite[Theorem~1]{Sta26}, or an origin-symmetric convex body in $\R^2$ \cite[Theorem~2]{Sta26}; in the plane, version~1 of 18~December 2026 needed an axis of symmetry, version~2 of 29~December does not. For $n\ge3$ she derives an integral equation on the meridian curve from the centroids of the sets that are cut off, and applies a maximum principle to a quotient. In the plane she counts the zeros of the normal velocities of $\partial K$ under area-preserving linear flows. Her theorems are the case $p=1$ of Theorem~\ref{thm:rev} and Theorem~\ref{thm:plane}, the latter with a proof that is later than \cite{Vaz1} and ours and different from both; they do not cover the other bodies in Theorem~\ref{thm:rev}.
```

4. reference [St3]
   Old:
```tex
A. Stancu, \emph{The homothety conjecture for centrally symmetric bodies of revolution}, unrefereed preprint, arXiv:2612.31613v1 (2026).
```
   New:
```tex
A. Stancu, \emph{The homothety conjecture for centrally symmetric planar convex bodies and bodies of revolution}, unrefereed preprint, arXiv:2612.31613v2 (29~December 2026); version~1 (18~December 2026) has the title \emph{The homothety conjecture for centrally symmetric bodies of revolution}.
```

No theorem, proof or number changed.

## Version 1.5 (15:27 PT, 29 December 2026): a later preprint, dead links; the paper stays FINAL

Reason: `catalog/recheck/sweep_2026_12_29/sheet_updates.md`, Section 16 (N123).

1. version line (line 38 of the text before)
   Old:
```tex
\date{Version 1.4, 22 December 2026}
```
   New:
```tex
\date{Version 1.5, 29 December 2026}
```

2. Section 1.2, known results (line 124 of the text before)
   Inserted after
```tex
and the interval has the form $(\delta_0,\frac12|K|)$.
```
   the text
```tex
 (Note added on 29~December 2026: by a later preprint of Zh.~Wang \cite{Wan}, not refereed and not checked by us, infinitely many $\delta$ suffice for $n=2$, without symmetry and with centres of homothety that may depend on $\delta$; for every $n\ge2$ a sequence of $\delta$ that tends to $\frac12|K|$ suffices.)
```

3. reference: the public repository is no longer accessible (line 753 of the text before)
   Old:
```tex
PLANAR-ALL.md}{commit af7a17066}.
```
   New:
```tex
PLANAR-ALL.md}{commit af7a17066} (no longer public on 29~December 2026).
```

4. reference: the public repository is no longer accessible (line 756 of the text before)
   Old:
```tex
BLOCKS.md}{commit 179835ddf}.
```
   New:
```tex
BLOCKS.md}{commit 179835ddf} (no longer public on 29~December 2026).
```

5. reference: the public repository is no longer accessible (line 759 of the text before)
   Old:
```tex
UNIFORM.md}{commit 4fb16175f}.
```
   New:
```tex
UNIFORM.md}{commit 4fb16175f} (no longer public on 29~December 2026).
```

6. new reference (line 761 of the text before)
   Inserted before
```tex
\bibitem[WY]{WY11}
```
   the text
```tex
\bibitem[Wa]{Wan}
Zh. Wang, \emph{Accumulation of homothetic floating-body levels}, unrefereed preprint, 29~December 2026, DOI \mbox{10.5281/zenodo.25742452}.
```

md5 before: `main.tex` d940f065f4e2e4e48f909cf9c099ea52; after: `main.tex` d1b5ff7bc6858e8d493388d8775e6b63, `main.pdf` 710ff98507a1fb6dbad95f0d604c95cd, 17 pages. Every old string occurred exactly once.

## Version 1.4 (19:35 PT, 22 December 2026): a second text of A. Vázquez Velasco has been checked once; the paper stays FINAL

1. `main.tex`, line 38
   - Old:
```
\date{Version 1.3, 22 December 2026}
```
   - New:
```
\date{Version 1.4, 22 December 2026}
```
2. `main.tex`, line 121
   - Old:
```
… 14~December 2026, which treats more general groups and which we have not checked. For origin-symmetric bodies of …
```
   - New:
```
… 14~December 2026, which treats more general groups; we have checked it once. For origin-symmetric bodies of …
```

No theorem, proof or number of a statement changed. `main.tex` md5 `d940f065f4e2e4e48f909cf9c099ea52`, `main.pdf` md5 `dd755ca470d2e2763bb8fae04420fa4a`, 16 pages.

## Version 1.3 (16:51 PT, 22 December 2026): the question about D_0 in Section 9; the paper stays FINAL

Reason: message of the coordinator of 22 December 2026, 16:50 PT. Every old text occurred exactly once.

1. Old: "\date{Version 1.2, 22 December 2026}"
   New: "\date{Version 1.3, 22 December 2026}"
2. Old: "By \cite{WY11} this is true if $D_0$ is allowed to depend on $K$ and the centre of homothety is the centroid."
   New: "By \cite{WY11} this is true if $D_0$ is allowed to depend on $K$ and the centre of homothety is the centroid. A.~V\'azquez \cite{Vaz3} (\texttt{UNIFORM.md}, commit 4fb16175f, 14~December 2026; unrefereed, not checked by us) states a positive answer for homotheties with positive ratio, in every dimension $n\ge2$."
3. Old: "\bibitem[WY]{WY11}"
   New: "\bibitem[Va3]{Vaz3} / A. V\'azquez Velasco, \emph{A dimension-only small-density threshold for homothetic floating bodies}, unrefereed research draft, 14~December 2026, \href{https://github.com/aadrianvv/kiwi-math-slopdrop/blob/4fb16175f9448864782ec6ab1f7797cd68ca713d/research/floating-homothety-higher/UNIFORM.md}{commit 4fb16175f}. /  / \bibitem[WY]{WY11}"

No theorem, proof or number changed.

md5: `main.tex` bedde53ae2aa3cb7207300a4798b55df, `main.pdf` bdd9b30094330d47d8ed80453d8e29ac.

## Version 1.2 (16:50 PT, 22 December 2026): credit to A. Vázquez for the planar theorem and for O(p) x O(q); the paper stays FINAL

Reason: message of the coordinator of 22 December 2026; `catalog/recheck/sweep5_C.md`, Section 2. Every old text occurred exactly once.

1. Old: "\date{Version 1.1, 22 December 2026}"
   New: "\date{Version 1.2, 22 December 2026}"
2. Old: "We prove this for all origin-symmetric convex bodies in the plane and all $\delta\in(0,\frac12|K|)$. Neither smoothness nor closeness to an ellipse is assumed. By results of Alfonseca, Nazarov, Ryabogin, Stancu and Yaskin this was known for bodies close to the disc, and it is false in the plane without symmetry."
   New: "We give a proof of this for all origin-symmetric convex bodies in the plane and all $\delta\in(0,\frac12|K|)$. Neither smoothness nor closeness to an ellipse is assumed. This theorem was first proved by A.~V\'azquez in an unrefereed text of 14~December 2026; our proof, found a week later, is independent and different. By earlier results of Alfonseca, Nazarov, Ryabogin, Stancu and Yaskin the statement was known for bodies close to the disc, and it is false in the plane without symmetry."
3. Old: "In dimension $n=p+q\ge3$ we prove both statements for all convex bodies that are invariant under $\OO(p)\times\OO(q)$, in particular for all origin-symmetric convex bodies of revolution. / \end{abstract}"
   New: "In dimension $n=p+q\ge3$ we prove both statements for all convex bodies that are invariant under $\OO(p)\times\OO(q)$, in particular for all origin-symmetric convex bodies of revolution. For the bodies of flotation this is also contained in an unrefereed text of V\'azquez of 14~December 2026. / \end{abstract}"
4. Old: "This leaves the following question open; see also \cite[Section~2.1]{RMS}."
   New: "This left the following question open; see also \cite[Section~2.1]{RMS}."
5. Old: "\subsection{Results} / The answer is positive. /  / \begin{theorem}\label{thm:plane}"
   New: "\subsection{Results} / The answer is positive. The first proof is due to V\'azquez. /  / \begin{theorem}[V\'azquez {\cite{Vaz1}}]\label{thm:plane}"
6. Old: "As far as we know, these results are new, with two exceptions. For origin-symmetric bodies of revolution ($p=1$ or $q=1$), and for origin-symmetric planar bodies with an axis of symmetry, the statement on the body of flotation was proved by Stancu in an unrefereed preprint \cite[Theorem~1]{Sta26} of 18~December 2026, three days before our proof was found; we learned of it later, and the proofs are different. For $\delta=\frac12|K|$ the hypotheses"
   New: "Theorem~\ref{thm:plane} is not new: V\'azquez proved it in an unrefereed text \cite{Vaz1} of 14~December 2026. Our proof was found on 21~December, independently; we learned of \cite{Vaz1} on 22~December, and the proofs are different (see Section~\ref{ss:known}). Corollary~\ref{cor:billiard} follows from this theorem and from the theorem of Meyer and Reisner \cite{MR91}. The statement of Theorem~\ref{thm:rev} is not new either. It is contained in a second unrefereed text of V\'azquez \cite{Vaz2} of 14~December 2026, which treats more general groups and which we have not checked. For origin-symmetric bodies of revolution ($p=1$ or $q=1$), and for origin-symmetric planar bodies with an axis of symmetry, the statement on the body of flotation was also proved by Stancu in an unrefereed preprint \cite[Theorem~1]{Sta26} of 18~December 2026. We learned of these texts after our proofs had been found, and the proofs are different. As far as we know, the results on the body of buoyancy (Theorems~\ref{thm:buoyplane} and~\ref{thm:buoy} and Corollary~\ref{cor:buoy}) are new, with one exception. For $\delta=\frac12|K|$ the hypotheses"
7. Old: "\cite[Theorem~1]{WY11}. Stancu (unrefereed preprint \cite[Theorem~1]{Sta26}) proved"
   New: "\cite[Theorem~1]{WY11}. V\'azquez (unrefereed text \cite{Vaz1}) proved Theorem~\ref{thm:plane}. He describes $K$ by $|x|\le R$, $|y-m(x)|\le F(x)$ and chooses the coordinates by an extremal shear such that $m\le0$ on $[0,R]$, with equality at some interior points. At such a point $K$ and its mirror image in the $x$-axis have a common support line, so two caps have the same area; this forces $m=0$ on the whole interval that is determined by the ends of the corresponding chord. A longest interval of this kind could be enlarged unless $m=0$ on $[0,R]$, and then $K$ is a disc in these coordinates. A second text \cite{Vaz2} treats convex bodies in $\R^n$, $n\ge3$, that are invariant under $\OO(d_1)\times\dots\times\OO(d_k)$, where at most two of the $d_i$ are less than~$3$; this contains Theorem~\ref{thm:rev}. Stancu (unrefereed preprint \cite[Theorem~1]{Sta26}) proved"
8. Old: "\bibitem[WY]{WY11} / "
   New: "\bibitem[Va1]{Vaz1} / A. V\'azquez Velasco, \emph{Every centrally symmetric planar body homothetic to one of its floating bodies is an ellipse}, unrefereed research draft, 14~December 2026, \href{https://github.com/aadrianvv/kiwi-math-slopdrop/blob/af7a17066e2aec48f0e4e1a80a6aaf4683909334/research/floating-homothety-higher/PLANAR-ALL.md}{commit af7a17066}. /  / \bibitem[Va2]{Vaz2} / A. V\'azquez Velasco, \emph{All-scale rigidity for homothetic floating bodies with orthogonal block symmetry}, unrefereed research draft, 14~December 2026, \href{https://github.com/aadrianvv/kiwi-math-slopdrop/blob/179835ddf73201f4ccc3b00444af0aa6141c60c4/research/floating-homothety-higher/BLOCKS.md}{commit 179835ddf}. /  / \bibitem[WY]{WY11} / "

No theorem, proof or number changed.

md5: `main.tex` 23902fab46f11d09de438963b220250c, `main.pdf` 882d92e42976e4643058966e45245e13.

## Version 1.1 (01:01 PT, 22 December 2026): a credit to A. Stancu; the novelty statement is restricted; the paper stays FINAL

Reason: message of the coordinator of 22 December 2026, item 1; `catalog/recheck/sheet_update_geometry.md`, "For the coordinator", item 1.

1. Section 1.2, last paragraph (novelty). Old: "As far as we know, these results are new, with one exception: for $\delta=\frac12|K|$ the hypotheses" New: "As far as we know, these results are new, with two exceptions. For origin-symmetric bodies of revolution ($p=1$ or $q=1$), and for origin-symmetric planar bodies with an axis of symmetry, the statement on the body of flotation was proved by Stancu in an unrefereed preprint \cite[Theorem~1]{Sta26} of 18~December 2026, three days before our proof was found; we learned of it later, and the proofs are different. For $\delta=\frac12|K|$ the hypotheses"
2. Section 1.3, first paragraph. Inserted: "Stancu (unrefereed preprint \cite[Theorem~1]{Sta26}) proved for every $\delta\in(0,\frac12|K|)$, without regularity assumptions, that $K$ is an ellipsoid if $K_\delta$ is a positive homothetic copy of $K$ and $K$ is an origin-symmetric convex body of revolution in $\R^n$, $n\ge3$, or an origin-symmetric convex body in $\R^2$ with an axis of symmetry. She derives an integral equation on the meridian curve from the centroids of the sets that are cut off, and applies a maximum principle to a quotient. Her theorem is the case $p=1$ of Theorem~\ref{thm:rev} and a part of Theorem~\ref{thm:plane}; it does not cover the other bodies in these two theorems."
3. Bibliography, new entry [St3]. Inserted: "\bibitem[St3]{Sta26}
A. Stancu, \emph{The homothety conjecture for centrally symmetric bodies of revolution}, unrefereed preprint, arXiv:2612.31613v1 (2026)."
4. Version line "Version 1.1, 22 December 2026" on the first page.

No theorem, proof or number changed.

md5: `main.tex` 81a71c8d02bb1a9b80316a97c8a54efb, `main.pdf` 5e5e84f32dc35d1ffaf115aa3f33b7a0. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
