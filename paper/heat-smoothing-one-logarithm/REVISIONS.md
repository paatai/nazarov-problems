Curated by Paata Ivanisvili

# REVISIONS: paper/heat-smoothing-one-logarithm

## Version 1.1, 30 December 2026 (merge of the two paper audits)

Base: version 1, `main.tex` md5 26d4e72d5eb3bd6fe191150226564202. Both reports: ACCEPT WITH FIXES, no error in a statement, proof or constant. No number of a theorem, lemma, remark or equation has changed; 8 pages as before. All changes (1 to 16) are below with the exact old and new text (line numbers of version 1). Changes 9, 10, 11 and 12 are in Sections 3, 6 and 7, all others in the introduction and in the references.

**1. Section 1.1, line 54** (audit 1, change 1 and optional 1; audit 2, change 2 and optional 3). The words "heat smoothing" do not occur in [MN14] (arXiv version); the name is that of Conjecture 1.1 in [HMO17]. For fixed p the two statements are equivalent, so "weaker" needs the word "formally" (companion paper [HSR]).
Old:
```latex
and, as a weaker statement, $\|\Delta f\|_p\ge c_pd\|f\|_p$. They call this heat smoothing; the first statement implies the second by integration in $t$.
```
New:
```latex
and, as a formally weaker statement, $\|\Delta f\|_p\ge c_pd\|f\|_p$. The name \emph{heat smoothing} for \eqref{eq:HS} is used in \cite[Conjecture~1.1]{HMO17}. The first statement implies the second by integration in $t$; for each fixed $p$ the two statements are equivalent, with other constants \cite[Theorem~A and the paragraph after it]{HSR}.
```

**2. Section 1.1, line 56** (audit 1, optional 5). Numbers of the quoted theorems.
Old:
```latex
Heilman, Mossel and Oleszkiewicz \cite{HMO17} proved
```
New:
```latex
Heilman, Mossel and Oleszkiewicz \cite[Theorems~1.2 and~1.3]{HMO17} proved
```

**3. Section 1.1, line 60** (audit 1, change 3). Credit: the formal project of Cortooms contains a bound for small times (theorem `smallTimeBound`), with which Theorem 1.1(a) has to be compared.
Old:
```latex
is possible as $d\to\infty$ \cite[Theorem~5]{Cort26}.
```
New:
```latex
is possible as $d\to\infty$ \cite[Theorem~5]{Cort26}. The formal proofs that accompany \cite{Cort26} (see Section~8 there) contain, for real functions and $0<t\le1$, also a bound for $\|P_tf\|_p$ in which $1+\log_2\frac1t$ takes the place of $1+\lfloor\log_2d\rfloor$, with a smaller constant.
```

**4. Section 1.2, line 75** (audit 1, change 3). As change 3.
Old:
```latex
For $2<p\le4$ this improves the rate of \eqref{eq:Cort} by one factor $\log d$.
```
New:
```latex
For $2<p\le4$ part (c) improves the rate of \eqref{eq:Cort} by one factor $\log d$, and part (a) improves the bound for small times mentioned after \eqref{eq:Cort} by one factor $\log(e/t)$.
```

**5. Section 1.2, line 105** (audit 1, change 2; audit 2, change 3). Credit: [EI23] was cited only for the approximation by cubes; its Corollary 2 and Theorem 3 are the known results on this question in Gauss space.
Old:
```latex
gives the Gaussian form of the conjecture with the additional factor $\log(ed)$ in all dimensions.
```
New:
```latex
gives the Gaussian form of the conjecture with the additional factor $\log(ed)$ in all dimensions. For polynomials of one variable the lower bound for $N$ is known without this factor: Eskenazis and Ivanisvili proved $\|Nf\|_p\ge c_pd\,\|f\|_p$ for all $1<p<\infty$ and all $d$-tails $f$ on $\R$ \cite[Corollary~2]{EI23}, and with $c_p=1$ for analytic polynomials on $\C^m$ in all dimensions \cite[Theorem~3]{EI23}.
```

**6. Section 1.3, line 108** (audit 1, change 4; audit 2, change 5). The log-convexity on the cube is not a case of the theorem of Poon. In Gauss space the two are the same: put v(y,s) = u(√2 e^{−s}y, −e^{−2s}); then v solves the equation of e^{−sN}, and Poon's frequency is −¼ (d/ds) log‖v(s)‖₂². (Text of audit 2; "this" replaced by "this log-convexity".)
Old:
```latex
This is the simplest case of the monotonicity of the parabolic frequency function of Poon \cite{Poon96}.
```
New:
```latex
In Gauss space this log-convexity is, after a change of variables, the monotonicity of the parabolic frequency function of Poon \cite{Poon96} for the heat equation on $\R^m$.
```

**7. Section 1.3, line 112** (audit 2, change 6). For T₁ near 1 the number log(1/T₁) tends to 0 and does not bound the loss.
Old:
```latex
So the loss is bounded if $L\ge\log\frac1{T_1}$.
```
New:
```latex
So for $0<T_1\le1$ the loss is bounded if $L\ge\log\frac e{T_1}$.
```

**8. Section 1.3, line 114** (audit 2, change 1). Credit, see change 11.
Old:
```latex
hypercontractivity and an inequality for repeated random deletion of coordinates.
```
New:
```latex
hypercontractivity and an inequality for repeated random deletion of coordinates. Only the passage from a bound for $\|P_sf\|_p$ at one small time $s$ to part~(c) of Theorem~\ref{thm:main} follows his argument; see Section~\ref{sec:c}.
```

**9. Section 3, line 143** (audit 2, change 4). Lemma 6.1 uses p ≤ 4, too, for the constant 3/4.
Old:
```latex
It is the only place where $p\le4$ is used.
```
New:
```latex
It is the only place where $p\le4$ is essential; in Lemma~\ref{lem:two} this condition only gives the constant $\frac34$.
```

**10. Proof of Lemma 3.1, line 168** (audit 1, change 6). The letter d is the level in the rest of the paper.
Old:
```latex
(new meaning of $a$, $b$)
```
New:
```latex
(new meaning of $a$, $b$ and $d$)
```

**11. Section 6, after Lemma 6.1, line 304** (audit 2, change 1). Credit: Lemma 6.1, with its proof, and the two estimates before (6.2) are in the preprint of Cortooms.
Old:
```latex
The left inequality in \eqref{eq:two} is well known and is often called the Stroock--Varopoulos inequality; the proof gives it with the constant $4(p-1)/p^2$ in place of $\frac34$, which is best possible because of the points $a$ near $b\ne0$.
```
New:
```latex
Both inequalities in \eqref{eq:two}, the left one with the constant $4(p-1)/p^2$ in place of $\frac34$, and their proofs are in \cite[Section~4, (7)]{Cort26}. The left inequality is well known and is often called the Stroock--Varopoulos inequality; the constant $4(p-1)/p^2$ is best possible because of the points $a$ near $b\ne0$. Also the two displayed estimates before \eqref{eq:short} in the following proof are those of \cite[Section~4, (8), and Section~5]{Cort26}; there they are combined with other bounds for $P_sf$.
```

**12. Section 7.2, line 359** (audit 1, change 5). The fact is not in the last paragraph, but in the one with the definition of f_M.
Old:
```latex
where the polynomials $V_M$ converge to $v$ by the last paragraph.
```
New:
```latex
where the polynomials $V_M$ converge to $v$, because $P_tf_M=(e^{-tN}f)_M$.
```

**13. References, [EI23], line 387** (audit 1, change 2). Corollary 2 and Theorem 3 are quoted now, too.
Old:
```latex
(section number of the arXiv version)
```
New:
```latex
(numbers of the arXiv version)
```

**14. References, [HMO17], line 391** (consequence of changes 1 and 2). Conjecture 1.1 and Theorems 1.2, 1.3 are quoted with the numbers of the arXiv version.
Old:
```latex
4843--4863; arXiv:1406.7855.
```
New:
```latex
4843--4863; arXiv:1406.7855 (numbers of the arXiv version).
```

**15. References, new entry [HSR]** (consequence of change 1). Reference for change 1.
Old:
```latex
\bibitem[IN22]{IN22}
```
New:
```latex
\bibitem[HSR]{HSR} Curated by Paata Ivanisvili, \emph{The heat smoothing conjecture on the Hamming cube: equivalent forms, top tails, odd powers and narrow spectra}, companion preprint, version~2.1, 2026.

\bibitem[IN22]{IN22}
```

**16. Comment lines** (audit 1, change 7; audit 2, optional 5). These lines of `main.tex` were deleted; they did not appear in the PDF. The places for a stronger theorem are named in `STATUS.md`.
```
% ---------------------------------------------------------------------
% PLACES FOR A STRONGER THEOREM (rate c_p d for 2 < p < 4, work in progress):
% the title and the running title fit both versions; change the abstract,
% Theorem 1.1, the places marked "PLACE" in Sections 1.4 and 8, STATUS.md.
% ---------------------------------------------------------------------
% PLACE: a stronger theorem for 2 < p < 4 (rate c_p d) would replace Theorem 1.1 or follow it here.
% PLACE: if the rate c_p d is proved for 2 < p < 4, state it here and in Theorem 1.1, and say what is left (p = 4, p > 4).
% PLACE: remarks on a stronger theorem (rate c_p d for 2 < p < 4), if it is proved.
```
