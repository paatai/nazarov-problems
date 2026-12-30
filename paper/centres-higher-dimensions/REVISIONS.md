Curated by Paata Ivanisvili

# REVISIONS: paper/centres-higher-dimensions

## Version 1.0 (30 December 2026): merge of the two paper audits

27 changes in `main.tex` (md5 ca0748e54733ba67020b91bb4e8008cb → d9158ea9b59f3f40bd5b587c2a426ab9). "1.3" is correction 3 of audit 1, "1.o2" its optional item 2, "2.N1" and "2.O1" the items of audit 2; "companion paper" marks the sentences on `paper/centres-two-distances`. No theorem, lemma, constant or number was changed; new is Remark 6.13. Each old text occurs once in version 0.1.

**1. Title page** (1.5d). Old:

```latex
\date{Draft, version 0.1, \today}
```

New:

```latex
\date{Version 1.0, 30 December 2026}
```

**2. Abstract** (1.4 = 2.N1). Old:

```latex
For the entries that remain open we give explicit bounds, and we show that for the diameter and the circumradius
```

New:

```latex
For the entries that remain open, except for the centroid and the circumcentre relative to the diameter, we give explicit bounds, and we show that for the diameter and the circumradius
```

**3. Section 1.1** (1.2). Old:

```latex
In \cite{Five} there is a table of the sharp constants for all pairs of the five centres and for these four sizes;
```

New:

```latex
In \cite{Five} there is a table of the known sharp constants for all pairs of the five centres and for these four sizes;
```

**4. Section 1.3, after Theorem 4** (1.3). Old:

```latex
Theorem~\ref{t:any} confirms the conjecture. We found no earlier proof.
```

New:

```latex
Theorem~\ref{t:any} confirms the conjecture. For the circumradius the body with equality, the convex hull of a cap and of the opposite point of the sphere, is the example in his Theorem~4.22, and for $d=2$ it is the one of Durocher and Kirkpatrick. We found no earlier proof.
```

**5. Section 1.3, before Theorem 5** (1.1). Old:

```latex
If $x$ is an incentre, better bounds hold.
```

New:

```latex
If $x$ is an incentre and $3\le d\le7$, better bounds hold.
```

**6. Section 1.3, after Theorem 5** (companion paper). Old:

```latex
In the plane the two suprema are $1$ and $\frac12$ \cite{Five}.
```

New:

```latex
For every $d\ge8$ the statement (b) is proved in the companion paper \cite{Two}. In the plane the two suprema are $1$ and $\frac12$ \cite{Five}.
```

**7. Section 1.4, after Theorem 6** (companion paper). Old:

```latex
the first inequality in (b) is also in \cite[Section~10]{Five}.
```

New:

```latex
the first inequality in (b) is also in \cite[Section~10]{Five}, and it is improved to $|b-o|<\frac d{d+1}R$ in the companion paper \cite{Two}.
```

**8. Section 1.5** (2.N2). Old:

```latex
The entries without a number of a theorem are from \cite{Five}, those for $g$, $b$ from \cite{MRTY}, and the entry for $s$, $g$ and the width from \cite{Iva}.
```

New:

```latex
The entries without a number of a theorem or a reference are from \cite{Five}, except that the bounds for $g$, $b$ by the width and by the diameter are from \cite{MRTY}, and the bound for $s$, $g$ by the width is from \cite{Iva}.
```

**9. Table 2, row s, i, diameter** (companion paper). Old:

```latex
\two{$\cE_{d-1}'$ ($d\le7$, Theorem~\ref{t:si})}{open ($d\ge8$)}
```

New:

```latex
\two{$\cE_{d-1}'$ ($d\le7$, Theorem~\ref{t:si};}{$d\ge8$, see \cite{Two})}
```

**10. Table 2, row s, i, circumradius** (companion paper). Old:

```latex
\two{$\cE_{d-1}$ ($d\le7$, Theorem~\ref{t:si})}{open ($d\ge8$)}
```

New:

```latex
\two{$\cE_{d-1}$ ($d\le7$, Theorem~\ref{t:si};}{$d\ge8$, see \cite{Two})}
```

**11. Section 1.7** (1.o2). Old:

```latex
do not use a computer (for $d=5$ some explicit numbers are compared).
```

New:

```latex
do not use a computer (in Theorem~\ref{t:sb} for $d=5$ and in Theorem~\ref{t:bo} for $d=12$ and $d=13$ some explicit numbers are compared).
```

**12. Section 2.3** (1.o3). Old:

```latex
We use Jung's inequality and Linhart's inequality \cite{Lin}
```

New:

```latex
We use Jung's inequality \cite{Jung} and Linhart's inequality \cite{Lin}
```

**13. Section 3.5, end** (1.5b). Old:

```latex
The numbers of this subsection were also checked in ball arithmetic \cite{Joh} by the program \prog{thm1\_numbers.py}.
```

New:

```latex
The case $d=5$, and the case $d=6$ with its own numbers, were also checked in ball arithmetic \cite{Joh} by the program \prog{thm1\_numbers.py}.
```

**14. Remark 4.3** (2.O5). Old:

```latex
while the right side is about $0.37$.
```

New:

```latex
while the right side is about $0.38$.
```

**15. Section 6.12, end: new Remark 6.13** (2.O1, 1.o4). Old:

```latex
So the inequality of Theorem~\ref{t:bo} is false for $d=3$.
```

New:

```latex
So the inequality of Theorem~\ref{t:bo} is false for $d=3$.

\begin{remark}\label{r:bo3}
(a) Let $K_\eta$ be the cone of Section~\ref{s:H2-2.8}. In the same way one finds for every $d\ge3$ and $\eta\to0$
\[
\frac{|c(\partial K_\eta)-o(K_\eta)|}{\wb(K_\eta)}=\frac{d-2}{2d\gamma_d}\Bigl[1+\Bigl(\frac2{d-2}-\sqrt\pi\;\frac{\Gamma(\frac d2)}{\Gamma(\frac{d-1}2)}\Bigr)\eta+O(\eta^2)\Bigr].
\]
The coefficient of $\eta$ is $2-\frac\pi2>0$ for $d=3$, and it is negative for $d\ge4$. So thin cones are counterexamples only for $d=3$.

(b) For $d=3$ there are bodies that are worse than thin cones. Let $K$ be the convex hull of the eight points $(\pm1,0,0)$, $(\pm\frac35,\frac45,0)$, $(\pm\frac2{15},\frac{14}{15},\pm\frac13)$ of the unit sphere. It contains two antipodal points of the sphere, so $o(K)=0$. One computes $c(\partial K)=(0,\,0.48034\ldots,\,0)$ and $\wb(K)=1.33554\ldots$. So the quotient is $0.3596\ldots$, and the sharp constant for $d=3$ is at least $0.3596$. (Numerically, the convex hull of the points $(\pm1,0,0)$ and of the points $(x,y,z)$ of the unit sphere with $y>0$ and $(x/0.7)^2+(z/0.354)^2\le1$ gives $0.376\ldots$.)
\end{remark}
```

**16. Section 7.8.2** (2.O4). Old:

```latex
On every other box the program proves $A>0.0201$ for all its points with one pair $\gamma,\gamma'$
```

New:

```latex
(As $\kappa\le2$ and $C\ge\sqrt{1-0.72^2}>0.69$, the slope $\frac{3\kappa}{2C}-8$ of $A$ in the variable $G'$ is negative; so only the largest $G'$, that is $\min(\frac35,G_*(S'))$, would have to be considered.) On every other box the program proves $A>0.0201$ for all its points with one pair $\gamma,\gamma'$
```

**17. Section 7.8.3, (g)** (2.O2). Old:

```latex
\item[(5)] $\frac18\ell_Z>\frac35$, against \eqref{e:H2-6.4};
```

New:

```latex
\item[(5)] $\frac18\ell_Z>\frac35$ (this is condition (3) again, tested for the number $\frac18\ell_Z$ that is used in (6));
```

**18. Section 7.8.3, end** (2.O3). Old:

```latex
So $-0.02$ cannot be replaced by a positive number.)
```

New:

```latex
So $-0.02$ cannot be replaced by a positive number. By a numerical minimization the smallest value of $F$ minus the cost is about $-0.0061$, at $\eta=0$, $\rho_1=\rho_2\approx0.456$ and $S\approx-0.325$, and the smallest value of $\max_{\gamma,\gamma'}A$ in Lemma~\ref{l:H2-12.3} is about $0.034$, at $S'=\frac12$ and $t'=1$. So there is much room in both statements.)
```

**19. Section 8.4, remark after the proof of Theorem 5(b)** (companion paper). Old:

```latex
We conjecture that $\cE_{d-1}$ and $\cE_{d-1}'$ are the exact suprema for every $d\ge3$.
```

New:

```latex
We conjecture that $\cE_{d-1}$ and $\cE_{d-1}'$ are the exact suprema for every $d\ge3$. (This is proved for every $d\ge8$ in the companion paper \cite{Two}.)
```

**20. Section 9.2** (1.o1). Old:

```latex
In the examples below $f$ is a Lipschitz function on $L$.
```

New:

```latex
In the examples below $f$ is a Lipschitz function on $L$: in (i) $f(y)=1-|y-z|^2/(2\ip{y-z}e)$ for $y\ne z$, in (ii) $f(y)=1-|y|$, and if $L$ is a simplex with the vertex $z$, then $f$ is affine.
```

**21. Section 10** (2.O1). Old:

```latex
Theorem~\ref{t:si}(b), Table~\ref{tab:si}&\prog{thm5\_values.py}&balls\\\hline
```

New:

```latex
Theorem~\ref{t:si}(b), Table~\ref{tab:si}&\prog{thm5\_values.py}&balls\\\hline
Remark~\ref{r:bo3}(b)&\prog{remark\_bo\_d3.py}&rational numbers, balls\\\hline
```

**22. Section 11, first sentence** (companion paper). Old:

```latex
For $d\ge3$ the following sharp constants are not known.
```

New:

```latex
For $d\ge3$ the following sharp constants are not determined in this paper. Except for the pair $s$, $i$, which is settled in the companion paper \cite{Two}, we do not know them.
```

**23. Section 11, first question** (1.o4, 2.O1). Old:

```latex
What is the sharp constant for $d=3$?
```

New:

```latex
What is the sharp constant for $d=3$ (see Remark~\ref{r:bo3})?
```

**24. Section 11, second question** (companion paper). Old:

```latex
\item Is $\Lambda=\cE_{d-1}$ and $\Lambda'=\cE_{d-1}'$ in Theorem~\ref{t:si} for every $d\ge3$?
```

New:

```latex
\item Is $\Lambda=\cE_{d-1}$ and $\Lambda'=\cE_{d-1}'$ in Theorem~\ref{t:si} for every $d\ge3$? (This is proved for every $d\ge8$ in the companion paper \cite{Two}.)
```

**25. Bibliography** (1.5a). Old:

```latex
S. Durocher, \emph{Geometric facility location under continuous motion}, Ph.D. thesis,
```

New:

```latex
S. Durocher, \emph{Geometric facility location under continuous motion: bounded-velocity approximations to the mobile Euclidean $k$-centre and $k$-median problems}, Ph.D. thesis,
```

**26. Bibliography** (companion paper). Old:

```latex
\bibitem{N121}
```

New:

```latex
\bibitem{Two}
Curated by Paata Ivanisvili, \emph{On two distances between centres of a convex body in every dimension}, companion preprint, 2026.

\bibitem{N121}
```

**27. Bibliography** (1.o3). Old:

```latex
\bibitem{Lin}
```

New:

```latex
\bibitem{Jung}
H. Jung, \emph{Ueber die kleinste Kugel, die eine r\"aumliche Figur einschliesst}, J. Reine Angew. Math. \textbf{123} (1901), 241--257, DOI 10.1515/crll.1901.123.241.

\bibitem{Lin}
```

In `code/README.md`: "some 100 MB" → "0.8 GB" (1.5c); one new line for `remark_bo_d3.py`.

## Version 0.1 (30 December 2026, 03:39 PT)

First version; sources in `STATUS.md`.
