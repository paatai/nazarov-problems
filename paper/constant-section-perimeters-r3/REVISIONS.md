Curated by Paata Ivanisvili

# REVISIONS — paper/constant-section-perimeters-r3

Changes from draft 1 (`main.tex` md5 `1be22960086bfe55fde1dfd396fed972`, 22 December 2026, 14:09 PT; the text that both paper audits read) to the final version. No theorem number, no equation number and no computation changed. Theorem 1, Corollary 2, Lemmas 3.1–3.4, 5.1, 5.2 and Propositions 4.1, 5.3, 6.1 are unchanged; in Lemma 2.1(c), (d) a superfluous hypothesis is gone, so the proof in Section 7 is direct instead of indirect.

1. Abstract (audit 2, m1)
   - Old:
```
This answers the existence form of Problem~7.6 in Gardner's book \emph{Geometric Tomography}.
```
   - New:
```
This answers the case of Problem~7.6 in Gardner's book \emph{Geometric Tomography} in which one of the two bodies is a ball.
```
2. Section 1.1, after Corollary 2 (audit 2, m2)
   - Old:
```
star bodies with Lipschitz radial functions, different from balls, all of whose central sections
```
   - New:
```
star bodies with Lipschitz radial functions all of whose central sections
```
3. Section 1.2, bodies of revolution (audit 1, MINOR 1)
   - Old:
```
proved that star bodies of revolution with $C^1$ radial functions are determined by the perimeters of their central sections, as reported in
```
   - New:
```
proved that two origin-symmetric star bodies of revolution with $C^1$ radial functions coincide if their central sections have equal perimeters, as reported in
```
4. Section 1.2, bodies of revolution (audit 1, MINOR 1)
   - Old:
```
For convex bodies of revolution with constant section perimeters
```
   - New:
```
For origin-symmetric convex bodies of revolution with constant section perimeters
```
5. Section 1.3 (audit 2, m3)
   - Old:
```
Each identity may be multiplied by a free function of $\rho$ and $X$.
```
   - New:
```
Each of these identities contains a function that can be chosen freely.
```
6. Section 1.3 (audit 2, m4)
   - Old:
```
polygons with at most two vertices in each quadrant, all on one circle
```
   - New:
```
polygons that have, apart from the points on the two axes, at most two vertices in each quadrant, all on one circle
```
7. Section 1.4 (audit 2, m5, in other words)
   - Old:
```
It would also be interesting to have a proof of Theorem~\ref{thm:main} without a computer.
```
   - New:
```
It is also open, as far as we know, whether Theorem~\ref{thm:main} extends to non-convex origin-symmetric star bodies with $C^1$ radial functions; for bodies of revolution it does \cite[Corollary~B.1]{CSP}. It would be interesting to have a proof of Theorem~\ref{thm:main} without a computer.
```
8. Lemma 2.1(c) (audit 2, m6)
   - Old:
```
\item[(c)] If $K$ is not the unit ball, then $K$ contains the ball
```
   - New:
```
\item[(c)] $K$ contains the ball
```
9. Lemma 2.1(d) (audit 2, m6)
   - Old:
```
\item[(d)] Assume that $K$ is not the unit ball. Let $\theta\in\Sp$,
```
   - New:
```
\item[(d)] Let $\theta\in\Sp$,
```
10. Proof of Lemma 2.1(c) (audit 2, m6)
   - Old:
```
If $r\ge1$, then every section contains a unit disc and has the perimeter $2\pi$; so every section is a unit disc and $K$ is the unit ball. Let $r<1$.
```
   - New:
```
If $r\ge1$, there is nothing to prove. Let $r<1$.
```
11. Before (4.3) (audit 2, m7)
   - Old:
```
For $\theta\in\Sp$ and a bounded function $A(\varphi)$ with the period $\pi$ let
```
   - New:
```
For $\theta\in\Sp$ and a bounded measurable function $A(\varphi)$ with the period $\pi$ let
```
12. End of Section 4.2 (follows from m7)
   - Old:
```
if we use the maximum norm for $A$.
```
   - New:
```
if we use the supremum norm for $A$.
```
13. Section 5, first sentence (audit 2, m6)
   - Old:
```
Let $K$ be an origin-symmetric convex body with $\per_K\equiv2\pi$ that is not the unit ball. Let $\theta\in\Sp$, let $\tau
```
   - New:
```
Let $K$ be an origin-symmetric convex body with $\per_K\equiv2\pi$. Let $\theta\in\Sp$, let $\tau
```
14. Proof of Lemma 5.2, Step 1 (i) (audit 2, m8, in other words)
   - Old:
```
If $d$ is an interior point of the interval, then the function,
```
   - New:
```
If $d$ is the lower end of the interval, then $W_i$ can be omitted, which contradicts the choice of the minimizer. If $d$ is an interior point, then the function,
```
15. Sample values after Proposition 5.3 (audit 1, MINOR 2)
   - Old:
```
\text{upper}&1.09&0.73&0.06&-0.42&-1.03
```
   - New:
```
\text{upper}&1.09&0.73&0.05&-0.43&-1.03
```
16. After Proposition 5.3 (audit 1, MINOR 2)
   - Old:
```
\cA=2\log\frac{M_0}2=-1.003\ldots$
```
   - New:
```
\cA=2\log\frac{M_0}2=-1.0028\ldots$
```
17. Before (6.1) (audit 2, m7)
   - Old:
```
and a bounded function $A$ with the period $\pi$ \emph{admissible} if
```
   - New:
```
and a bounded measurable function $A$ with the period $\pi$ \emph{admissible} if
```
18. Section 7, first sentence (audit 2, m6)
   - Old:
```
Let $K$ be an origin-symmetric convex body with $\per_K\equiv2\pi$, and suppose that $K$ is not the unit ball. For $\eps>0$
```
   - New:
```
Let $K$ be an origin-symmetric convex body with $\per_K\equiv2\pi$. For $\eps>0$
```
19. Section 7.2 (audit 2, m10)
   - Old:
```
by \eqref{eq:Q} and \eqref{eq:mass}, the error is at most
```
   - New:
```
by \eqref{eq:Q}, \eqref{eq:detH} and \eqref{eq:mass}, the error is at most
```
20. End of Section 7.4 (audit 2, m6)
   - Old:
```
So $\rho$ is constant, and $K$ is a ball. Since $\per_K\equiv2\pi$, it is the unit ball, contrary to our assumption. This proves
```
   - New:
```
So $\rho$ is constant, and $K$ is a ball. This proves
```
21. Section 8, Arithmetic (audit 1, MINOR 3)
   - Old:
```
and the results are widened by four units in the last place on both sides.
```
   - New:
```
and the results are widened by four units in the last place on both sides. After the start of the programs the rounding mode is changed only around these calls. If \texttt{verify\_lower.cpp} is compiled without optimization (\texttt{-O0}), so that no operation is moved across a change of the rounding mode, it confirms \eqref{eq:twoconds} with the same numbers of rectangles and boxes.
```
22. Section 8, How to run the programs (audit 1, MINOR 4; audit 2, m11)
   - Old:
```
The last line of each output file begins with the word \texttt{VERIFIED}.
```
   - New:
```
The last line of the output of each of the two C++ programs begins with the word \texttt{VERIFIED}.
```
23. Bibliography, [CSP]
   - Old:
```
companion paper, version~2, 2026
```
   - New:
```
companion paper, version~2.1, 2026
```
24. `anc/run_all.sh`, comment in line 4 (audit 1, MINOR 4; audit 2, m11)
   - Old: `Every output file must end with "VERIFIED".`
   - New: `The three lines printed at the end must begin with "VERIFIED".`
25. Subsection "What remains open", first sentence (credit, added on 22 December 2026, 16:48 PT, after the merge)
   - Old:
```
For $k\ge3$ Rusu's conjecture is known, as far as we know, only for bodies close to the ball \cite[Theorem~1]{CSP}.
```
   - New:
```
For $k\ge3$ Rusu's conjecture is known, as far as we know, only for bodies close to the ball \cite[Theorem~1]{CSP} and for convex bodies of revolution, the latter by a research draft that is not refereed and that we have not checked \cite{Vaz26}.
```
26. Bibliography, new entry [Vaz26] (same time)
   - Old:
```
\bibitem[Yas10]{Yas10}
```
   - New:
```
\bibitem[Vaz26]{Vaz26} A.~V\'azquez Velasco, \emph{Global recovery of rough convex bodies of revolution from central-section surface areas}, research draft (not refereed; automated assistance disclosed by the author), 19~December 2026, 09:42~PT, \url{https://github.com/aadrianvv/kiwi-math-slopdrop/commit/b0d88d238d}.

\bibitem[Yas10]{Yas10}
```
27. Subsection "What was known", bodies of revolution (note added on 28 December 2026, 12:15 PT)
   - Old:
```
the preprint \cite{HNRZ} is unpublished and we have not seen it.
```
   - New:
```
the preprint \cite{HNRZ} is unpublished and we have not seen it. If one of the two bodies is a ball, this is true \cite[Corollary~B.1]{CSP}; for two arbitrary bodies of this class a further assumption is needed, see the remark after Theorem~B$'$ in \cite{CSP} (note added on 28 December 2026).
```
28. Bibliography, [CSP] (same time)
   - Old:
```
companion paper, version~2.1, 2026.
```
   - New:
```
companion paper, version~2.2, 2026.
```

## Note of 28 December 2026, 13:43 PT (a second proof by others)

No theorem, number, proof or program changed. Not read by the paper auditors.

29. Abstract, last sentence
   - Old:
```
The proof is computer-assisted: the lower bound in the planar problem and the inequalities at single points are verified by interval arithmetic.
\end{abstract}
```
   - New:
```
The proof is computer-assisted: the lower bound in the planar problem and the inequalities at single points are verified by interval arithmetic. A different proof, without a computer and for the surface areas of sections of every dimension in $\R^n$, is in a preprint of Ryabogin, Tatarko, Yaskin and Zvavitch that appeared on the day on which this paper was written.
\end{abstract}
```
30. Section 1.2, analytic families
   - Old:
```
as those of the unit ball. Corollary~\ref{cor:n} is the case $k=2$.
```
   - New:
```
as those of the unit ball. Corollary~\ref{cor:n} is the case $k=2$. The whole conjecture is proved in \cite{RTYZ}, see \emph{Status} below.
```
31. Section 1.2, status
   - Old:
```
is still open'' \cite{Gar26}. Theorem~\ref{thm:main} is new as far as we know.
```
   - New:
```
is still open'' \cite{Gar26}. Theorem~\ref{thm:main} was then proved twice, independently and by different methods: in this paper, and by Ryabogin, Tatarko, Yaskin and Zvavitch \cite[Theorem~1, Corollary~2]{RTYZ}, who prove Conjecture~2 of \cite{Rus08} for all $n$ and $k$ without a computer. Their preprint was submitted on 22~December 2026 at 10:06~PT and became public in the evening of that day; the proof given here was recorded on the same day at 13:57~PT, and this paper was written before we knew of \cite{RTYZ} (note added on 28~December 2026).
```
32. Section 1.4, first part
   - Old:
```
For $k\ge3$ Rusu's conjecture is known, as far as we know, only for bodies close to the ball \cite[Theorem~1]{CSP} and for convex bodies of revolution, the latter by a research draft that is not refereed and that we have not checked \cite{Vaz26}. In particular, we do not know whether an origin-symmetric convex body in $\R^4$ is a ball if all its central hyperplane sections have the same surface area. It is also open, as far as we know, whether
```
   - New:
```
The first version of this paper asked here for a proof of Rusu's conjecture for $k\ge3$ and for a proof of Theorem~\ref{thm:main} without a computer. Both are given in \cite{RTYZ} (note added on 28~December 2026). For $k\ge3$ we had known the conjecture only for bodies close to the ball \cite[Theorem~1]{CSP} and for convex bodies of revolution, the latter by a research draft that is not refereed and that we have not checked \cite{Vaz26}. It is open, as far as we know, whether
```
33. Section 1.4, last sentence
   - Old:
```
for bodies of revolution it does \cite[Corollary~B.1]{CSP}. It would be interesting to have a proof of Theorem~\ref{thm:main} without a computer.
```
   - New:
```
for bodies of revolution it does \cite[Corollary~B.1]{CSP}.
```
34. Section 1.1, last paragraph
   - Old:
```
all of whose central sections have the perimeter $2\pi$ \cite[Theorem~C]{CSP}.
```
   - New:
```
all of whose central sections have the perimeter $2\pi$ \cite[Theorem~C]{CSP}. The symmetry cannot be omitted either: arbitrarily close to the unit ball there are strictly convex bodies of revolution without a centre of symmetry, with the origin in their interiors, all of whose central sections have the perimeter $2\pi$ \cite[Theorem~1]{RTYZb} (note added on 28~December 2026).
```
35. Reference [CSP], version number
   - Old:
```
companion paper, version~2.2, 2026.
```
   - New:
```
companion paper, version~2.3, 2026.
```
36. New references [RTYZ] and [RTYZb]
   - Old:
```
\bibitem[Rus08]{Rus08}
```
   - New:
```
\bibitem[RTYZ]{RTYZ} D.~Ryabogin, K.~Tatarko, V.~Yaskin and A.~Zvavitch, \emph{A characterization of the Euclidean ball by the surface areas of its central sections}, preprint, 22~December 2026, arXiv:2612.37613v1.

\bibitem[RTYZb]{RTYZb} D.~Ryabogin, K.~Tatarko, V.~Yaskin and A.~Zvavitch, \emph{Counterexamples to uniqueness from the surface areas of central sections}, unrefereed preprint, Hexagon 2612.06353v1, 23~December 2026, \url{https://hexagonmath.org/2612.06353v1}.

\bibitem[Rus08]{Rus08}
```

## 29 December 2026, 15:19 PT: a later preprint on bodies of revolution, a dead link

Reason: `catalog/recheck/sweep_2026_12_29/sheet_updates.md`, Section 14 (N114).

1. subsection on what remains open (line 107 of the text before)
   Inserted after
```tex
the latter by a research draft that is not refereed and that we have not checked \cite{Vaz26}.
```
   the text
```tex
 (Note added on 29~December 2026: for convex bodies of revolution a later preprint of Zh.~Wang \cite[Theorem~1.1]{Wan26}, not refereed and not checked by us, proves more: two origin-symmetric convex bodies of revolution coincide if their central $k$-dimensional sections have equal surface areas, also if their axes are different.)
```

2. reference to the companion paper (line 643 of the text before)
   Old:
```tex
companion paper, version~2.3, 2026.
```
   New:
```tex
companion paper, version~2.4, 2026.
```

3. reference: the public repository is no longer accessible (line 667 of the text before)
   Old:
```tex
commit/b0d88d238d}.
```
   New:
```tex
commit/b0d88d238d} (no longer public on 29~December 2026).
```

4. new reference (line 669 of the text before)
   Inserted before
```tex
\bibitem[Yas10]{Yas10}
```
   the text
```tex
\bibitem[Wan26]{Wan26} Zh.~Wang, \emph{Central section boundary areas: uniqueness for rough convex bodies of revolution and local Sobolev stability}, unrefereed preprint, 28~December 2026, DOI 10.5281/zenodo.25743614.
```

md5 before: `main.tex` 25541414b869de1a2749025308539a79; after: `main.tex` c0940d0145579c36db847e5ed6617306, `main.pdf` c1033adf01b0026c89443dfadc22f59d, 15 pages. Every old string occurred exactly once.
