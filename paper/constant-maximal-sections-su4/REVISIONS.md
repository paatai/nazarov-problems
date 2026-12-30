Curated by Paata Ivanisvili

# REVISIONS: `paper/constant-maximal-sections-su4`

## Version 1.0 (FINAL), 30 December 2026, 10:42 PT

Base: draft 1 of 30 December 2026, 10:02 PT, `main.tex` md5 47dbb2680d9e5c6b8767df95b68f2486. New `main.tex` md5 511b2956dcceb3010dbd98220903bf4b. 12 changes in the text, 1 in the program. No statement, proof, constant or number of a theorem, lemma or equation has changed; 10 pages as before, 18 references (new: [Ber01]).

**1.** abstract (audit 2, 1)

Old:
```latex
The proof uses only directions for which it is known.
```
New:
```latex
For the sections, the proof uses only directions for which it is known.
```

**2.** Section 1.1, last paragraph (audit 2, 2)

Old:
```latex
So $c_1=c_2$, and $K$ is a ball. The bodies in this paper have in general neither a mirror hyperplane nor a centre of symmetry.
```
New:
```latex
So $c_1=c_2$, and $K$ is a ball. In particular no body of revolution is a counterexample. If $K$ has a centre of symmetry and $P_K$ is constant, then $K$ is a ball by Aleksandrov's projection theorem \cite[Theorem~3.3.6]{Gar06}. The bodies in this paper have in general neither a mirror hyperplane nor a centre of symmetry.
```

**3.** Section 1.2, before Corollary 1.4 (audit 2, 3)

Old:
```latex
So Theorem~\ref{t:polar} has the following consequence.

```
New:
```latex
So Theorem~\ref{t:polar} has the following consequence. It does not need Theorem~\ref{t:main}: up to dimension $8$ the results of \cite{Sym} are sufficient.

```

**4.** Section 1.2, polar actions; references (new entry [Ber01]) (audit 2, 4)

Old:
```latex
By a theorem of Dadok \cite[Proposition~6]{Dad85} there is a symmetric space
```
New:
```latex
By a theorem of Dadok \cite[Theorem~4 and Proposition~6]{Dad85} there is a symmetric space
```

**5.** Section 1.2, polar actions; references (new entry [Ber01]) (audit 2, 4)

Old:
```latex
they matter only up to isometries and up to their orbits.
```
New:
```latex
they matter only up to isometries and up to their orbits. The group $G$ itself need not be a product; the reducible polar representations are classified in \cite{Ber01}.
```

**6.** Section 1.2, polar actions; references (new entry [Ber01]) (audit 2, 4)

Old:
```latex
\bibitem[Bon26]{Bon26}
```
New:
```latex
\bibitem[Ber01]{Ber01}
I.~Bergmann, \emph{Reducible polar representations}, Manuscripta Math. \textbf{104} (2001), no.~3, 309--324.

\bibitem[Bon26]{Bon26}
```

**7.** Section 7 (2) (audit 2, 5)

Old:
```latex
This method also shows that $K$ is $O(E)$-invariant if
```
New:
```latex
This method also shows, see \cite{N110} (we do not give the proof here), that $K$ is $O(E)$-invariant if
```

**8.** Section 7 (3) (audit 2, 6)

Old:
```latex
Bonnesen's question is open in every dimension $d\ge3$, also for bodies near the ball.
```
New:
```latex
Bonnesen's question is open in every dimension $d\ge3$, also for bodies near the ball; for partial results near the ball see \cite[Section~1.3]{Sym}.
```

**9.** Section 6, "Dimensions" (audit 1, C1)

Old:
```latex
$25$ in (4) and $27$ for $Sp(4)$.
```
New:
```latex
$25$ in (4), and $27$ for $SO(7)$ in (1) and for $Sp(4)$.
```

**10.** references, entry [N110] (audit 1, C2)

Old:
```latex
$Sp(3)$ and $F_4$ in \texttt{constructor\_A9.md}, the other proof
```
New:
```latex
$Sp(3)$ and $F_4$ in \texttt{constructor\_A9.md}, which uses the formulas of the folder \texttt{targets/maximal-sections-cartan}, the other proof
```

**11.** code/check_identities.py (audit 1, C3)

Old:
```latex
X, Y, Z, s, S, gam, p = sp.symbols('X Y Z s S gamma p')
```
New:
```latex
print('Curated by Paata Ivanisvili')
X, Y, Z, s, S, gam, p = sp.symbols('X Y Z s S gamma p')
```

**12.** Section 7 (1) (audit 1, O2 (threshold also in audit 2))

Old:
```latex
For $\gamma\ge\frac25$ this is a sum of fourth powers of linear forms with nonnegative coefficients
```
New:
```latex
For $\gamma\ge\frac25$, and for no smaller $\gamma$, this is a sum of fourth powers of linear forms with nonnegative coefficients
```

**13.** Section 3.1, last paragraph (audit 2, optional a (checked again by the merger))

Old:
```latex
because $\Pi^2g=\Pi\Us$ is bounded on $S(\ft)$.
```
New:
```latex
because $\Pi^2g=\Pi\Us$ is bounded on $S(\ft)$. (The function $g$ itself is not bounded on $S(E)$: by \eqref{e:g} it tends to $-\infty$ at the orbits of $\pm\frac1{\sqrt{12}}\diag(3,-1,-1,-1)$, where $X=Y=|Z|$.)
```
