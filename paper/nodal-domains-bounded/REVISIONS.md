Curated by Paata Ivanisvili

# Revisions — paper/nodal-domains-bounded

## Version 1.1 (final), 29 December 2026, 22:13 PT

- Base: version 1, `main.tex` md5 `c6df25ab8d8cb91b9a7a5e55bbca34ff`. Draft of version 1.1 (29 December 2026, 21:24 PT): md5 `9a2af15d5f1b4d989304ac23441bd12c`. New: 25 pages, 32 references, `main.tex` md5 `4eeb0c9f9af184e71c72cea18b838536`, `main.pdf` md5 `ad22641534d80afab99c5a31a557f165`.
- Reason: Theorem 3.4 of Alexander (Ann. Probab. 24 (1996)) was quoted without a remark on the reflections. This was found in the hostile audit of `targets/nodal-domain-volume-literal` (N093), and both paper audits of `paper/nodal-domains-infinite-volume` confirmed it with the text of the journal (`AUDIT_paper_1.md`, Sections 3 and 5, and `AUDIT_paper_2.md`, Section 2, item 6, there).
- Five changes, all in quotations and references. **No statement and no proof of this paper is changed.** No proof of this paper uses Theorem 2.2 or Theorem 3.4 of Alexander; it uses his Proposition 2.7, Lemma 2.6 and Remark 2.10, which do not depend on them (checked in audit 1).
- Audit 1 read the draft of the five changes and found them correct; its proposal to give the reason in change 2 is carried out here, with a longer text. Every old text occurs exactly once in version 1.

### 1.1-1. Section 1.1, third paragraph

the new result on planar fields whose covariance does not tend to 0 (companion paper `nodal-domains-infinite-volume`).

Old:
```latex
In dimension $m\ge3$ the probability is smaller than $1$ for many fields \cite{DRRV23,Riv21,Mui22}. This paper is about the plane.
```
New:
```latex
In dimension $m\ge3$ the probability is smaller than $1$ for many fields \cite{DRRV23,Riv21,Mui22}. There are also planar fields with ($\rho$1)--($\rho$4) for which it is smaller than $1$ \cite[Theorem~1.1]{NDV}; the covariance of these fields does not tend to $0$ in one direction. This paper is about the plane.
```

### 1.1-2. Section 1.1, third paragraph

correction of the quotation, with the reason: Alexander derives his Theorem 3.4 from his Theorem 2.2. This is false as printed, because the invariance under reflections is missing; Theorem 3.4 is not refuted, but its proof is complete only with this invariance. The draft of version 1.1 had a shorter text without the reason. The word "The" before "proof is based on" became "Alexander's", because Theorem 4 is mentioned just before.

Old:
```latex
Alexander \cite[Theorem~3.4]{Ale96} proved that all level lines of $F$ are bounded if $\kappa\ge0$ and $\kappa(x)\to0$ as $|x|\to\infty$; then $G_0$ is bounded. The proof is based on the inequality
```
New:
```latex
Alexander \cite[Theorem~3.4]{Ale96} proved that all level lines of $F$ are bounded if $\kappa\ge0$, if $\kappa(x)\to0$ as $|x|\to\infty$, and if the law of $F$ is invariant under the reflections in two orthogonal axes; then $G_0$ is bounded. The last condition is missing in the printed statement. The theorem is derived there from a general result \cite[Theorem~2.2]{Ale96}, whose proof refers to the proof of a theorem of Gandolfi, Keane and Russo \cite{GKR88}. They assume that the law is invariant under the reflections in the two coordinate axes, and their proof uses this. Without this assumption, which does not occur in \cite[Theorem~2.2]{Ale96}, the general result is false; a counterexample is $g(x_1-x_2)$ with a suitable stationary Gaussian process $g$ \cite[Section~8]{NDV}. It does not contradict \cite[Theorem~3.4]{Ale96}, and we do not know whether that theorem is true without the reflections; for fields with \eqref{eq:S} it is, by Theorem~\ref{thm:bounded}. Alexander's proof is based on the inequality
```

### 1.1-3. Section 1.3, after Theorem 4

the same correction: Theorem 4 needs no symmetry.

Old:
```latex
so for fields with \eqref{eq:S} the theorem contains Alexander's theorem.
```
New:
```latex
so for fields with \eqref{eq:S} the theorem contains Alexander's theorem, and no invariance under reflections is needed.
```

### 1.1-4. References, [GKR88]

new entry.

Old:
```latex
\bibitem[Gri99]{Gri99}
```
New:
```latex
\bibitem[GKR88]{GKR88} A.~Gandolfi, M.~Keane, L.~Russo, \emph{On the uniqueness of the infinite occupied cluster in dependent two-dimensional site percolation}, Ann.\ Probab.\ \textbf{16} (1988), no.~3, 1147--1157.

\bibitem[Gri99]{Gri99}
```

### 1.1-5. References, [Iva26]

new entry (companion paper).

Old:
```latex
\bibitem[Jan97]{Jan97}
```
New:
```latex
\bibitem[Iva26]{NDV} Curated by Paata Ivanisvili, \emph{Nodal domains of infinite volume and slowly decaying volume tails for stationary Gaussian fields}, companion preprint, 2026.

\bibitem[Jan97]{Jan97}
```

## Version 1 (final), 22 December 2026, 04:35 PT

- Audited draft: 24 pages, `main.tex` md5 `a59ece1e22700a293384a9b4089f7f00`, `main.pdf` md5 `6565278df40f3df734b9bd6594df13fe`.
- Final version: 25 pages, `main.tex` md5 `c6df25ab8d8cb91b9a7a5e55bbca34ff`, `main.pdf` md5 `ebd4b21d669a532ea09619e4a5cc933f`.
- Audits: `AUDIT_paper_1.md` (md5 `4023ca99973eea8aecd3291e41e19e52`): ACCEPT WITH FIXES, fatal 0, major 1 (credit), minor 6. `AUDIT_paper_2.md` (md5 `63157f3c232757322920522e9d16727a`): ACCEPT WITH FIXES, fatal 0, major 0, minor 10. Both found all proofs complete and correct.
- Below, "A1-m2" is item m2 of audit 1. All items of both audits are done: A1-M1, A1-m1 to m6, A2-m1 to m10. No theorem, no constant and no number of a statement changed. Two proofs got one missing line each (Lemma 6.1; Section 7, Step 3).
- Every old text occurred exactly once in the audited draft.

### 1. Abstract (A2-m1 (a))

scope of Corollary 2 and of Theorem 3; text of audit 2.

Old:
```latex
This covers the random plane wave, and it gives bounds for the nodal domains of random spherical harmonics on the sphere cut along an arc. In half-planes we also prove rates of decay.
```
New:
```latex
This covers the random plane wave, and it gives a bound for the nodal domain of a random spherical harmonic next to an end point of a cut along an arc. For isotropic fields with spectral measure in an annulus we also prove rates of decay in half-planes.
```

### 2. Abstract (A2-m1 (b))

(1.2) also asks for a density near 0; text of audit 2.

Old:
```latex
Under mild regularity assumptions we show that
```
New:
```latex
Under mild further assumptions on this measure we show that
```

### 3. Section 1.1 (A1-m2)

as in the original; text of audit 1.

Old:
```latex
$\rho$ is not supported on a hyperplane; a fourth condition
```
New:
```latex
$\rho$ is not supported on a linear hyperplane; a fourth condition
```

### 4. Section 1.1 (A1-m1)

the conjecture is stated for a class of fields; text of audit 1.

Old:
```latex
state as a conjecture that its nodal lines are bounded. This is open; see also \cite[Section~1.2]{MW25}.
```
New:
```latex
state as a conjecture that the nodal lines are bounded for a wide class of fields with the symmetries of the square, the random plane wave included. For the random plane wave this is open, and this paper does not settle it; see also \cite[Section~1.2]{MW25}.
```

### 5. Section 1.4, Boundedness (A1-M1 (a))

credit to Köhler-Schindler and Tassion. Text of audit 1, made more exact: the theorem is stated for percolation processes on ℤ², and level lines of random fields are named in the comments after it.

Old:
```latex
this gives polynomial tails for $\diam(G_0)$ as in Theorem~\ref{thm:tails}. Muirhead \cite[Theorem~1.2]{Mui22} proved
```
New:
```latex
this gives polynomial tails for $\diam(G_0)$ as in Theorem~\ref{thm:tails}. Later K\"ohler-Schindler and Tassion \cite[Theorem~1]{KST23} proved for all positively associated percolation processes on $\Z^2$ with the symmetries of $\Z^2$ that the probability of crossing a rectangle in the long direction is bounded below in terms of the probability of crossing it in the short direction. The bound is the same for all scales, and nothing is assumed about the decay of correlations. They note that the proof also applies to level lines of random fields. So for $\kappa\ge0$ and the symmetries of the square the box-crossing property holds without any decay. Muirhead \cite[Theorem~1.2]{Mui22} proved
```

### 6. Section 1.4 (A1-m3)

Alexander's non-Gaussian treelike field; text of audit 1.

Old:
```latex
He conjectured that no stationary Gaussian field on $\R^2$ is treelike \cite[Conjecture~3.11]{Ale96}.
```
New:
```latex
He gave a stationary treelike field that is not Gaussian \cite[Example~1.1]{Ale96}, and he conjectured that no stationary Gaussian field on $\R^2$ is treelike \cite[Conjecture~3.11]{Ale96}.
```

### 7. Section 1.4 (A1-m4)

assumptions, numbers of the theorem and of the conjecture; Theorem 4 confirms the conjecture for a part of the class; text of audit 1.

Old:
```latex
studied $C^3$ fields with the symmetries of the square and $\kappa\to0$, the random plane wave included. They proved that all level lines at levels $a\ne0$ are bounded. For the level $0$
```
New:
```latex
studied $C^3$ fields with the symmetries of the square, $\kappa\to0$ and a non-degeneracy condition, the random plane wave included. They proved that all level lines at levels $a\ne0$ are bounded \cite[Theorem~1.3]{MRV23}, and they conjectured the same for $a=0$ \cite[Conjecture~1.11]{MRV23}. Theorem~\ref{thm:bounded} confirms this conjecture for those of their fields that satisfy \eqref{eq:C} and \eqref{eq:S}. For the level $0$
```

### 8. Section 1.4 (A2-m7)

Corollary 1.3 of Klausen and Kravitz; text of audit 2 with the hypothesis "ergodic" added.

Old:
```latex
that infinite primal and dual clusters do not coexist in a half-plane; Tim\'ar \cite{Tim26} extended this to random planar maps.
```
New:
```latex
that infinite primal and dual clusters do not coexist in a half-plane. In particular, if the law is ergodic and self-dual, there is no infinite cluster in a half-plane \cite[Corollary~1.3]{KK26}; for half-planes this is the lattice analogue of Theorem~\ref{thm:slit} in case (ii). Tim\'ar \cite{Tim26} extended the result to random planar maps.
```

### 9. Section 1.4, Box-crossing without positive association (A1-M1 (b), A2-m6)

one text for both audits: order and content of audit 2, with "of random polynomials" from audit 1.

Old:
```latex
Such estimates are known for additive Gaussian fields \cite[Theorem~1.8]{Mui22} and for the Ising model at high temperature \cite[Theorem~1]{BG26}. The latter paper also reports an unpublished result of H.~Vanneuville (2024):
```
New:
```latex
Such estimates are known for additive Gaussian fields $g_1(x_1)+g_2(x_2)$ if $g_1$ and $g_2$ have the same variance \cite[Theorem~1.8]{Mui22}, for Gaussian ensembles whose correlations are asymptotically nonnegative, such as the Kostlan ensemble of random polynomials \cite{BMW21}, and for the Ising model at high temperature, also in the antiferromagnetic case \cite[Theorem~1]{BG26}. The first two versions of \cite{BG26} state such a result also for some Gaussian fields on lattices with oscillating covariances; the third version does not contain it. The third version reports an unpublished result of H.~Vanneuville (2024):
```

### 10. Section 1.4, Ingredients (additional credit)

not requested by the paper audits. The hostile audit of a related target of problem N093 (item F14) pointed out that Bollobás and Riordan have an inequality of the same form; Lemmas 3.1 and 3.2 and Section 5 were read in arXiv:1001.4674v2.

Old:
```latex
a form of Borell's reverse hypercontractivity \cite{Bor82}. Theorem~\ref{thm:bounded} then follows
```
New:
```latex
a form of Borell's reverse hypercontractivity \cite{Bor82}. An inequality of the same form is known in another setting: Bollob\'as and Riordan \cite[Lemma~3.1]{BR10} proved that $\P(E_1\cap E_2)\ge(\P(E_1)\P(E_2))^C$ for increasing events and product measures on products of partially ordered sets in which each factor has a greatest element of probability at least $p>0$, with $C=C(p)$. They used it instead of the Harris inequality in a Russo--Seymour--Welsh argument for planar percolation models with local dependencies. Theorem~\ref{thm:bounded} then follows
```

### 11. Section 2.1 (A2-m5)

Rice formulas for fields on the plane; text of audit 2.

Old:
```latex
see \cite[Chapters~1 and~3]{AW09} for (R1), (R2).
```
New:
```latex
see \cite[Chapters~1, 3 and~6]{AW09} for (R1), (R2).
```

### 12. Remark 3.8 (A1-m5)

both points of audit 1 (Alexander's earlier isotropic example; boundary half-way between the two trees), in a shorter text. The rounding of the corners is said for both examples, because Alexander's boundary is not smooth.

Old:
```latex
There are random partitions of the plane into two parts with these properties for which both parts are connected and unbounded: take a small neighbourhood of the uniform spanning tree of $\Z^2$, with smooth boundary, and its complement, which is a neighbourhood of the dual tree, and shift everything by a random vector. The uniform spanning tree of $\Z^2$ and its dual are both infinite trees with one end and have the same law up to a shift \cite[Theorems~10.1 and~12.2]{BLPS01}; for percolation this example is well known, see \cite[Section~1]{KK26}. The two parts have exactly one common boundary line, and by the proof above it winds around every point infinitely often in both directions.
```
New:
```latex
There are random partitions of the plane into two parts with these properties for which both parts are connected and unbounded. Take a random tree in the plane and its dual tree, let one part be the set of all points that are closer to the tree than to the dual tree, and round off the corners of the boundary. Alexander \cite[Example~1.1]{Ale96} used the minimal spanning tree of a Poisson process; this example is isotropic. The uniform spanning tree of $\Z^2$, shifted by a random vector, gives an example with the symmetries of the square in which the two parts can also be exchanged, as in (R3): this tree and its dual are both infinite trees with one end and have the same law up to a shift \cite[Theorems~10.1 and~12.2]{BLPS01}. For percolation this example is well known, see \cite[Section~1]{KK26}. In both examples the two parts have exactly one common boundary line, and by the proof above it winds around every point infinitely often in both directions.
```

### 13. Lemma 6.1, end of the proof (A2-m2)

text of audit 2.

Old:
```latex
For the other $\eps\le1$ use that the left side does not decrease in $\eps$.
```
New:
```latex
For the other $\eps\le1$ use that the left side does not decrease in $\eps$. Finally, $\rho\ge c_1\rho_0$.
```

### 14. Section 7, Step 3 (A2-m4)

text of audit 2.

Old:
```latex
So $q(I'_u)-q(I''_u)$ is at least $\frac12-q(I)>0$ at $u=u_0$, in the limit, and by symmetry it is negative at $u=u_1$. Hence it vanishes for some $u$.
```
New:
```latex
By the same argument as for the continuity $q(I''_u)\to q(I)$. So the lower limit of $q(I'_u)-q(I''_u)$ as $u\to u_0$ is at least $\frac12-q(I)>0$, and by symmetry the upper limit as $u\to u_1$ is negative. Hence this difference vanishes for some $u$.
```

### 15. Remark 7.2 (A1-m6, A2-m3)

one letter for one function: the density of the spectral measure has no name (audit 1), the indicator function is called g (audit 2).

Old:
```latex
Let $\rho$ have a continuous density $f$ that is positive on $\{|\omega|<1\}$, vanishes outside, and is comparable to $(1-|\omega|)^{3/2}$ near the boundary. Then \eqref{eq:C} holds with the density $f*f$ of $\rho_0$, where now $f$ is the indicator function of $\{|\omega|<\frac12\}$.
```
New:
```latex
Let $\rho$ have a continuous density that is positive on $\{|\omega|<1\}$, vanishes outside, and is comparable to $(1-|\omega|)^{3/2}$ near the boundary. Then \eqref{eq:C} holds with the density $g*g$ of $\rho_0$, where $g$ is the indicator function of $\{|\omega|<\frac12\}$.
```

### 16. Section 8, first paragraph (A1-M1 (c))

text of audit 1.

Old:
```latex
here Theorem~\ref{thm:product} replaces it. We give all steps,
```
New:
```latex
here Theorem~\ref{thm:product} replaces it. (For positively associated processes the proof of K\"ohler-Schindler and Tassion \cite{KST23} avoids the mixing estimate.) We give all steps,
```

### 17. Appendix A, first paragraph (A2-m8)

credit to Vernotte; text of audit 2, with the order of the quantifiers of his Theorem 1.13.

Old:
```latex
they assume estimates for simultaneous crossings of many rectangles, which are not available here.
```
New:
```latex
they assume estimates for simultaneous crossings of many rectangles, which are not available here. Vernotte \cite[Theorem~1.13]{Ver24} adapted their method to fields $q*W$, where $W$ is white noise and $q$ is a smooth function that has the symmetries of the square and decays fast. For these fields, also without positive correlations, there is $s>1$ such that for every $\delta>0$, with probability at least $1-\delta$, all nodal curves of diameter at least $R$ in a box of size comparable to $R$ have length at least $c_\delta R^s$. His proof uses that distant regions are almost independent, and it does not apply to the random plane wave.
```

### 18. References (A1-M1, A2-m6)

new entry; data from the DOI registry (10.1214/20-AIHP1142).

Old:
```latex
\bibitem[BLPS01]{BLPS01}
```
New:
```latex
\bibitem[BMW21]{BMW21} D.~Beliaev, S.~Muirhead, I.~Wigman, \emph{Russo--Seymour--Welsh estimates for the Kostlan ensemble of random polynomials}, Ann.\ Inst.\ Henri Poincar\'e Probab.\ Stat.\ \textbf{57} (2021), no.~4, 2189--2218.

\bibitem[BLPS01]{BLPS01}
```

### 19. References (additional credit)

new entry; data from the DOI registry (10.1007/978-3-642-14444-8_3).

Old:
```latex
\bibitem[Bor82]{Bor82}
```
New:
```latex
\bibitem[BR10]{BR10} B.~Bollob\'as, O.~Riordan, \emph{Percolation on self-dual polygon configurations}, in: An irregular mind, Bolyai Soc.\ Math.\ Stud., vol.~21, Springer, Berlin, 2010, pp.~131--217.

\bibitem[Bor82]{Bor82}
```

### 20. References (A2-m10)

erratum (DOI 10.1214/23-AOP1661); text of audit 2.

Old:
```latex
Ann.\ Probab.\ \textbf{51} (2023), no.~1, 228--276.
```
New:
```latex
Ann.\ Probab.\ \textbf{51} (2023), no.~1, 228--276; erratum, ibid.\ \textbf{52} (2024), no.~1, 381--385.
```

### 21. References (A1-M1)

new entry; data from the DOI registry (10.1215/00127094-2022-0015).

Old:
```latex
\bibitem[Mui22]{Mui22}
```
New:
```latex
\bibitem[KST23]{KST23} L.~K\"ohler-Schindler, V.~Tassion, \emph{Crossing probabilities for planar percolation}, Duke Math.\ J.\ \textbf{172} (2023), no.~4, 809--838.

\bibitem[Mui22]{Mui22}
```

### 22. References (A2-m9)

volume 194, no. 3--4 is of April 2026 (DOI registry); online since March 2025.

Old:
```latex
\bibitem[MW25]{MW25}
```
New:
```latex
\bibitem[MW26]{MW25}
```

### 23. References (A2-m9)

the same entry.

Old:
```latex
\textbf{194} (2025), no.~3--4, 2099--2172.
```
New:
```latex
\textbf{194} (2026), no.~3--4, 2099--2172.
```

### 24. References (A2-m8)

new entry.

Old:
```latex
\end{thebibliography}
```
New:
```latex
\bibitem[Ver24]{Ver24} D.~Vernotte, \emph{Fractal behavior for nodal lines of smooth planar Gaussian fields at criticality}, unrefereed preprint, arXiv:2410.01453, 2024.

\end{thebibliography}
```

## Version 1.1, dated note (30 December 2026, 13:13 PT): a credit

From `main.tex` md5 `4eeb0c9f9af184e71c72cea18b838536` to `1a1bb6268e84dbabbebb91b5b4d98953`. Every old text occurs exactly once in the old file.

1. Old:
```
They note that the proof also applies to level lines of random fields.
```
   New:
```
They note that the proof also applies to level lines of random fields. (\emph{Note added on 30~December 2026:} A theorem of this kind, from squares to long rectangles, for positively associated random fields on $\Z^2$ was stated by Stepanov \cite[Theorem~5]{Ste88} in 1988, even without the invariance under reflections; the geometric part of his proof is carried out only with this invariance. We have not checked the proof.)
```

2. Old:
```
\bibitem[Tas16]{Tas16} V.~Tassion,
```
   New:
```
\bibitem[Ste88]{Ste88} A.~K.~Stepanov, \emph{A similarity theorem and its applications to percolation of random fields on the plane.\ I.\ Scaling of percolation}, Teor.\ Veroyatnost.\ i Primenen.\ \textbf{33} (1988), no.~1, 40--54 (Russian); English transl.\ Theory Probab.\ Appl.\ \textbf{33} (1988), no.~1, 36--49.

\bibitem[Tas16]{Tas16} V.~Tassion,
```
