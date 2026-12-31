Curated by Paata Ivanisvili

# Revisions of `paper/abn-short-intervals/main.tex`

## Version 1.1 (30 December 2026), after the two paper audits

Start: version 1.0, md5 7e258a00d847257efed752cfeba6f0ad. Both audits: ACCEPT WITH FIXES, no gap in any proof. This is the complete list of the changes, with the literal old and new texts; line numbers are those of version 1.0. M, C, A1-O: audit 1; N, A2-O: audit 2 (O = optional). The numbers of all theorems, lemmas, sections and equations are unchanged. Reasons and the changes that were not made: `STATUS.md`, Sections 0 to 2.

### 1. Line 40 (N1/M4)

Old:
```latex
We study for which pairs $C(E,\Sigma)\le C_\eps e^{(\pi+\eps)\abs E\abs\Sigma}$ holds for every $\eps>0$; the number $\pi$ is the exponent of two intervals. We prove such a bound for every set $E$ of finite measure if $\Sigma$ consists of one interval, or of two intervals of equal length, and of boundedly many short intervals at arbitrary positions.
```
New:
```latex
We study for which classes of pairs there is, for every $\eps>0$, a constant $C_\eps$ with $C(E,\Sigma)\le C_\eps e^{(\pi+\eps)\abs E\abs\Sigma}$ for all pairs of the class; the number $\pi$ is the exponent of two intervals. For every $\eps>0$ we prove this bound for all sets $E$ of finite measure if $\Sigma$ consists of one interval, or of two intervals of equal length, and of boundedly many intervals at arbitrary positions that are short enough, depending on $\eps$ and on their number.
```

### 2. Line 40 (merger)

Old:
```latex
The main step is a theorem that removes boundedly many short intervals from $\Sigma$ at the cost of a factor $e^{\eps\abs E\abs\Sigma}$ and of a small enlargement of $E$; no constant depends on the positions.
```
New:
```latex
The main step is a theorem for sets $E$ with boundedly many components: it removes boundedly many short intervals from $\Sigma$ at the cost of a factor $e^{\eps\abs E\abs\Sigma}$ and of a small enlargement of $E$; no constant depends on the positions.
```

### 3. Line 52 (N2/M3)

Old:
```latex
and he asked for the best exponent. Let $\kappa^*$
```
New:
```latex
and he mentioned the conjectured inequality $C(E,\Sigma)\le C_\eps e^{(\frac\pi2+\eps)\abs E\abs\Sigma}$ for every $\eps>0$ \cite[\S2.2]{N93}; the passage is quoted in full in \cite{Iv}. This is false already for two intervals, whose exponent is $\pi$. So the question is whether two intervals are the worst case. Let $\kappa^*$
```

### 4. Line 52 (N3/M4)

Old:
```latex
We enlarge the class of sets for which the exponent is $\pi$, and we reduce
```
New:
```latex
We enlarge the class of sets for which the exponent $\pi+\eps$ is known, and we reduce
```

### 5. Line 58 (N7/C2)

Old:
```latex
Let $\Sigma\subset\Sigma_0\cup R_1\cup\dots\cup R_q$. Then,
```
New:
```latex
Let $\Sigma$ be a measurable subset of $\Sigma_0\cup R_1\cup\dots\cup R_q$. Then,
```

### 6. Line 65 (A1-O2)

Old:
```latex
It is also $\pi+\eps$ if $a/b$ is close to $1$;
```
New:
```latex
It is also $\pi+\eps$ if $a/b\ge(\pi-\eps)/(\pi+\eps)$;
```

### 7. Line 71 (N5c)

Old:
```latex
By Lemma~\ref{l:delta} below, $1/C(E,\Sigma)\le\delta(E,\Sigma)\le2/C(E,\Sigma)$.
```
New:
```latex
By Lemma~\ref{l:delta} below, $1/C(E,\Sigma)\le\delta(E,\Sigma)\le2/C(E,\Sigma)$, unless both sets have measure zero.
```

### 8. Line 81 (A2-O1)

Old:
```latex
The proof gives $\rho=\exp(-C'q^2/(\eps\theta))$ with an absolute constant $C'$.
```
New:
```latex
The proof shows that one can take $\rho=\exp(-C'q^2/(\eps\theta))$ with an absolute constant $C'$.
```

### 9. Line 106 (N4a/M2)

Old:
```latex
For a finite union $E$ of intervals let $E^\circ$ be its interior and $D_E=\C\setminus(\R\setminus E^\circ)$.
```
New:
```latex
For a finite union $E$ of intervals let $E^\circ$ be the interior of the closure of $E$; so components with a common end point are united, and $E^\circ$ differs from $E$ only by a finite set. Let $D_E=\C\setminus(\R\setminus E^\circ)$.
```

### 10. Line 123 (N9, changed)

Old:
```latex
We tested \eqref{pw} numerically for random pairs of sets with at most three components and with $t\abs E\abs\Sigma\le8$. There was no sign of a violation; this is evidence, not a proof, and nothing in this paper depends on it.
```
New:
```latex
For a numerical test let $\abs E=2$, and let $m(t)$ be the largest value of $\frac1{2\pi}\log\bigl(\abs{f(x)}^2/\int_{\R\setminus E}\abs f^2\bigr)-t\abs\Sigma u_E(x)$ over $f\in\PW_{t\Sigma}$ and over the points $x$ of a grid that contains the end points of $E$. For four pairs of fixed shapes with two or three components and for $7\le t\abs E\abs\Sigma\le35$ we found that $m(t)$ grows like $\frac1\pi\log t$, as it does if both sets are intervals, where \eqref{pw} is proved. For $200$ random pairs of sets with two or three components and $t\abs E\abs\Sigma=4,6,8$ the maximum of $m(t)$ was $0.83$, $0.89$ and $0.94$; for random sets $E$ and one interval $\Sigma$ it was larger. This is evidence, not a proof, and nothing in this paper depends on it.
```

### 11. Line 130 (A1-O3)

Old:
```latex
The first step is open already if each of the sets $E$ and $\Sigma$ consists of two intervals of different lengths.
```
New:
```latex
The first step is open already if each of the sets $E$ and $\Sigma$ consists of two intervals of different lengths, at distances comparable to the lengths.
```

### 12. Line 130 (N8)

Old:
```latex
the constants in Section~\ref{s:tools} (Tur\'an's lemma) and in Section~\ref{s:shape} (compactness) grow with $N$.
```
New:
```latex
the constants in Section~\ref{s:tools} (Tur\'an's lemma) grow with $N$, and those in Section~\ref{s:shape} come from a compactness argument, which gives no information on their size.
```

### 13. Line 133 (A2-O3)

Old:
```latex
If one of the sets is an interval, then two intervals are the worst case; this is a theorem of Abreu and Speckbacher \cite[Theorem~1.1]{AS}, conjectured by Donoho and Stark \cite{DS1}.
```
New:
```latex
If one of the sets is an interval, then two intervals are the worst case, that is, $C(E,\Sigma)\le C(J,I)$ for intervals $J,I$ with $\abs J=\abs E$ and $\abs I=\abs\Sigma$; this is a theorem of Abreu and Speckbacher \cite[Theorem~1.1]{AS} (a preprint), conjectured by Donoho and Stark \cite[Conjecture~1]{DS1}.
```

### 14. Line 137 (N12/M6)

Old:
```latex
(Rochberg \cite{Roc}, Courtney, Muhly and Schmidt \cite[Theorem~3.3]{CMS}); see Remark~\ref{r:family}.
```
New:
```latex
(implicitly in Rochberg \cite[Theorem~1 and its proof]{Roc}; Courtney, Muhly and Schmidt \cite[Theorem~3.3]{CMS}); see Remark~\ref{r:family}. The adjoint of the composition with a finite Blaschke product, the analogue of the operator $\mathcal L$ in Section~\ref{s:boole}, was studied by McDonald \cite{McD}; on $L^2$ of the circle it is computed in \cite[Theorem~4.4]{CMS}. On the Hardy space of the half-plane, too, it is known that the composition with a map like $B$ is an isometry; see \cite[Section~1]{BeTi} and the references to Letac and to Chalendar and Partington there.
```

### 15. Line 140 (A2-O4)

Old:
```latex
\emph{Theorem~\ref{t:remove}.} Let $f$ be a function with spectrum in
```
New:
```latex
\emph{Theorem~\ref{t:remove}.} By dilation let $\abs E=1$. Let $f$ be a function with spectrum in
```

### 16. Line 140 (N6/M5)

Old:
```latex
it enlarges $E$ only by a set of measure $O(qnh)$, and it changes the norm of $f$ outside $E$ by a factor $e^{O(n)}$.
```
New:
```latex
it replaces $E$ by the larger set $E+[-qnh,0]$, and outside this set the norm of the new function is at most $2^{qn}$ times the norm of $f$ outside $E$.
```

### 17. Line 147 (A1-O1, A2-O2)

Old:
```latex
and $X^{(h)}=X+[-h,h]$ for $h>0$.
```
New:
```latex
and $X^{(h)}=X+[-h,h]$ for $h>0$. If $a<b$, then $X+[a,b]$ is measurable for every set $X\subset\R$, because it is a union of intervals of positive length.
```

### 18. Line 157 (N5a/M1)

Old:
```latex
\item[(a)] $1/C(E,\Sigma)\le\delta(E,\Sigma)\le2/C(E,\Sigma)$.
```
New:
```latex
\item[(a)] If $\abs E+\abs\Sigma>0$, then $1/C(E,\Sigma)\le\delta(E,\Sigma)\le2/C(E,\Sigma)$.
```

### 19. Line 165 (N5b/M1)

Old:
```latex
For orthogonal projections $P,Q\ne0$ one has
```
New:
```latex
For orthogonal projections $P,Q$ that are not both $0$ one has
```

### 20. Line 179 (C5)

Old:
```latex
For an interval $\Sigma_0$ this is contained in \cite[Theorem~1.1]{AS}.
```
New:
```latex
For an interval $\Sigma_0$ it also follows from \cite[Theorem~1.1]{AS} and the asymptotic formula in \cite{Fuc}.
```

### 21. Line 308 (C4)

Old:
```latex
each contained in at most $m$ intervals of length
```
New:
```latex
each contained in a union of at most $m$ intervals of length
```

### 22. Line 351 (A1-O4)

Old:
```latex
Let $\tau\ge0$ and $\mathcal H_\tau=\PW_{[\tau,\infty)}$.
```
New:
```latex
Let $\tau\ge0$, and let $\mathcal H_\tau$ be the space of all $u\in L^2(\R)$ with $\hat u=0$ a.e.\ on $(-\infty,\tau)$.
```

### 23. Line 367 (M6)

Old:
```latex
see \cite{Roc} and \cite[Theorem~3.3]{CMS}.
```
New:
```latex
see \cite[Theorem~1 and its proof]{Roc} and \cite[Theorem~3.3]{CMS}.
```

### 24. Line 373 (N4b)

Old:
```latex
We may assume that two components of $E$ have no common end point, since $E^\circ$ changes only by a finite set if they are united; the closures of the components are then disjoint, and $\R\setminus E^\circ$
```
New:
```latex
By the definition of $E^\circ$ the closures of its components are disjoint, and $\R\setminus E^\circ$
```

### 25. Line 383 (N10a/C1)

Old:
```latex
so $\max u_J=l/2$.
```
New:
```latex
so $\max_Ju_J=l/2$.
```

### 26. Line 388 (N4c)

Old:
```latex
Let $h_0>0$ be such that all gaps of $E$ are longer than $2h_0$, and let
```
New:
```latex
Let $h_0>0$ be such that all gaps of $E^\circ$ are longer than $2h_0$, and let
```

### 27. Line 392 (N10b/C1)

Old:
```latex
the right side is at most $\max u_J=l/2$.
```
New:
```latex
the right side is at most $\max_Ju_J=l/2$, because $B$ maps $E^\circ$ into $J$.
```

### 28. Line 430 (A1-O5)

Old:
```latex
so the first bound in Theorem~\ref{t:short} does not depend on them.
```
New:
```latex
so the first bound in Theorem~\ref{t:short} does not depend on them. (In the proof of that theorem one can replace \eqref{TI} by this corollary with $\eps'$ in place of $\eps$; the sum of the exponents is still at most $\pi+10\eps'$.)
```

### 29. Line 441 (N11/C3)

Old:
```latex
Let $E$ be a union of at most $M$ intervals and let $0<\abs\Sigma<\infty$. Then there is
```
New:
```latex
Let $E$ be a union of at most $M$ intervals and let $\Sigma$ be a measurable set with $0<\abs\Sigma<\infty$. (For a set $\Sigma$ of infinite measure let $\delta(E,\Sigma)$ be the infimum in \eqref{delta}.) Then there is
```

### 30. Line 519 (A1-O6)

Old:
```latex
The lengths of the small components of $\Sigma_k$ tend to $0$, and $\abs{\Sigma_k^b}\ge\frac12$.
```
New:
```latex
The lengths of the small components of $\Sigma_k$ tend to $0$, and $\abs{\Sigma_k^b}\ge\frac12$; so for large $k$ they are short enough for Theorem~\ref{t:remove} with the parameters $s$ and $\sigma$, which are fixed now.
```

### 31. Line 572 (N12 (new reference))

Old:
```latex
\bibitem{Boo} G.~Boole
```
New:
```latex
\bibitem{BeTi} H.~Bercovici, D.~Timotin, \emph{A note on composition operators in a half-plane}, Arch.\ Math.\ (Basel) \textbf{99} (2012), no.~6, 567--576, doi:10.1007/s00013-012-0450-7, arXiv:1205.1489.
\bibitem{Boo} G.~Boole
```

### 32. Line 580 (N12 (new reference))

Old:
```latex
\bibitem{N93} F.~L.~Nazarov
```
New:
```latex
\bibitem{McD} J.~N.~McDonald, \emph{Adjoints of a class of composition operators}, Proc.\ Amer.\ Math.\ Soc.\ \textbf{131} (2003), no.~2, 601--606, doi:10.1090/S0002-9939-02-06590-5.
\bibitem{N93} F.~L.~Nazarov
```

## Version 1.0 (30 December 2026, 01:37 PT)

First version, commit 5e85821a6. Sources: `targets/abn-exponent-3/` (table "Which proof is printed" in `AUDIT.md`).

## Note on later results (31 December 2026, 08:25 PT)

1. Section 1.2, after "For the other ratios the question is open.", added: "(\emph{Note added on 31 December 2026:} for every $\eps>0$ the exponent $\pi+\eps$ is now proved for all ratios $a/b$; see the end of Section~\ref{s:open}.)"
2. Section 1.3, at the end, added: "(\emph{Note added on 31 December 2026.} If one of the sets consists of at most two intervals, of any lengths and at any distance, the weaker statement is now proved, and the exponent is $\pi$ for every measurable set of finite measure in place of the other one; the proof is computer-assisted in part. The answer to Question~\ref{q:pw} is probably no; there is numerical evidence, but no proof. See the problem sheet N131 of this project.)"

No theorem, proof or number changed. The new text was not read by the paper auditors. 13 pages. `main.tex` md5 `34ccbdecb437c0804425dd546858e9e9` (before: `e050b78308ead5c55a2c481b214df28e`), `main.pdf` md5 `390798fe00a7d2b980c98c82a3e335a9` (before: `7761ad96cd7e39ce5178db112c72beb5`).
