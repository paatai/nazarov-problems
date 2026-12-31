Curated by Paata Ivanisvili

# REVISIONS — paper/a1-weak-type-exact

## Version 1.01, 30 December 2026, 20:52 PT: dated note

Base: version 1.0, `main.tex` md5 61f8bcff6158e92f387ccba4d79762e7. New: md5 5e2fa0bc2d7207db0efab59d665291f2, 60 pages, 22 references. Two changes; each old text occurs exactly once. No number of a section, statement or equation has changed. The note was not read by the auditors of this paper. Source: `paper/a1-weak-type-definability`, Theorem 1.1 (final, two independent paper audits).

### 1. Section 12, “Open questions”, item (1)

Old:
```latex
In particular we do not know whether the function $Q\mapsto C(Q)$ is definable in an o-minimal expansion of the real field.
```
New:
```latex
In particular we do not know whether the function $Q\mapsto C(Q)$ is definable in an o-minimal expansion of the real field. (Note of 30~December 2026: it is not definable on any interval $(1,1+\epsilon)$, $\epsilon>0$; this is proved in the later paper \cite[Theorem~1.1]{NF}. For $C^{(d)}$ with $d\ge2$, and for $C$ on intervals $(Q_1,Q_2)$ with $Q_1>1$, the question is open.)
```

### 2. References, new entry [NF]

Old:
```latex
\bibitem[NRVV15]{NRVV15}
```
New:
```latex
\bibitem[NF]{NF} Curated by Paata Ivanisvili, \emph{The best constant in the weighted weak-type inequality has no formula}, unrefereed preprint, version~1.0, December 2026.
\bibitem[NRVV15]{NRVV15}
```

## Version 1.0, 30 December 2026, 07:07 PT: merge of the two paper audits

Base: version 3 of the draft, `main.tex` md5 c64aac485a3e6ef1573ce55bab8fcb91. New: md5 61f8bcff6158e92f387ccba4d79762e7. 13 changes; each old text occurred exactly once.

### 1. Lemma 2.1(d), proof (Audit 1, issue 2)

ε = 0 is not allowed for signs, and it is not needed.

Old:
```latex
use the construction in (b), with $\eps=0$ if $\psi<0$ on $J$.
```
New:
```latex
use the construction in (b); if $\psi<0$ on $J$, the signs can be chosen arbitrarily, because the gain of $J$ was $0$ and the cost does not change.
```

### 2. Lemma 2.1(e), proof (Audit 1, issue 1)

For signs U is not known to be concave in x for fixed y; concavity in a and in b is enough.

Old:
```latex
For fixed $y$, $U$ is even and concave in $x$, so $x=0$ is the worst case; and $0\le U(0,-c,s)\le\frac sQU(0,-c,Q)$ by (b), (d).
```
New:
```latex
Here $x=0$ is the worst case: if $a+b=2c$ in the coordinates \eqref{eq:ab}, then concavity in $a$ and in $b$, symmetry and $U\ge0$ on the diagonal give $U(c,c,s)\ge\frac12U(c,a,s)+\frac12U(c,b,s)\ge\frac12U(a,b,s)$. Moreover $0\le U(0,-c,s)\le\frac sQU(0,-c,Q)$ by (b), (d).
```

### 3. Section 1.9 (Audit 2, issue 2)

[Os17] treats the Brownian filtration and regular trees, not general filtrations; his constant contains 2^d. Checked by the merger in the author's copy (Theorem 1.2, Definition 5.2, Theorem 5.3).

Old:
```latex
Os\k{e}kowski \cite{Os17} proved it for general martingale transforms by predictable multipliers with explicit special functions for a dual $L^p$ estimate and extrapolation.
```
New:
```latex
Os\k{e}kowski \cite{Os17} proved it with explicit special functions for a dual $L^p$ estimate and extrapolation, for stochastic integrals in the Brownian filtration and for transforms by predictable multipliers on regular trees; for dyadic cubes in $\R^d$ the constant in his bound contains the factor $2^d$ (Theorem~5.3 there).
```

### 4. Section 1.9 (Audit 1, issue 4; Audit 2, issue 3)

Credit: Lerner, Nazarov, Ombrosi.

Old:
```latex
Lower bounds: $\frac1{515}Q(\log Q)^{1/3}$ for $Q\ge4$ in \cite{NRVV18}, the order $Q\log Q$ in \cite{IV17}, and $\liminf
```
New:
```latex
Lower bounds: $\frac1{515}Q(\log Q)^{1/3}$ for $Q\ge4$ in \cite{NRVV18}, the order $Q\log Q$ in \cite{IV17}, following the ideas of Lerner, Nazarov and Ombrosi \cite{LNO} for the Hilbert transform, and $\liminf
```

### 5. References (Audit 1, issue 5; Audit 2, issue 3)

New entry [LNO].

Old:
```latex
\bibitem[LOP]{LOP}
```
New:
```latex
\bibitem[LNO]{LNO} A.~K. Lerner, F.~Nazarov, and S.~Ombrosi, \emph{On the sharp upper bound related to the weak Muckenhoupt--Wheeden conjecture}, Anal. PDE \textbf{13} (2020), no.~6, 1939--1954, \href{https://doi.org/10.2140/apde.2020.13.1939}{doi:10.2140/apde.2020.13.1939}; arXiv:1710.07700.
\bibitem[LOP]{LOP}
```

### 6. References (Audit 2, optional 2)

DOI of [LOP] (record checked).

Old:
```latex
Math. Res. Lett. \textbf{16} (2009), no.~1, 149--156.
```
New:
```latex
Math. Res. Lett. \textbf{16} (2009), no.~1, 149--156, \href{https://doi.org/10.4310/MRL.2009.v16.n1.a14}{doi:10.4310/MRL.2009.v16.n1.a14}.
```

### 7. Theorem 1.11(a) (Audit 1 and Audit 2, optional 1)

The proof (Proposition 3.6) gives 66 in place of 486.

Old:
```latex
\Bigl(\frac{\kappa^2}{486}\Bigr)^{n+1}
```
New:
```latex
\Bigl(\frac{\kappa^2}{66}\Bigr)^{n+1}
```

### 8. Proof of Theorem 1.11(a) (Audit 1 and Audit 2, optional 1)

The same.

Old:
```latex
Hence $C-C_{[n]}\ge C_{n+1}-C_n$, and this is more than the claim (with $66$ in place of $486$).
```
New:
```latex
Hence $C-C_{[n]}\ge C_{n+1}-C_n$, and this gives the claim.
```

### 9. Section 2.10, taut string (Audit 1, issue 7)

The mesh was not used.

Old:
```latex
let $0<s_1<\dots<s_M=C'$ be nodes with the mesh $h$.
```
New:
```latex
let $0<s_1<\dots<s_M=C'$ be finitely many nodes.
```

### 10. Section 3, first paragraph (Audit 1, issue 9)

A separately concave function is bounded below on rectangles; so an upper bound gives continuity (used in Lemma 3.1(b)).

Old:
```latex
A function on $\R^2$ is called \emph{separately concave} if it is concave in $a$ and in $b$; it is then continuous if it is locally bounded.
```
New:
```latex
A function on $\R^2$ is called \emph{separately concave} if it is concave in $a$ and in $b$. On a rectangle it is at least the minimum of its values at the four corners; so it is continuous if it is locally bounded above.
```

### 11. Remark 5.8 (Audit 1, issue 6)

(1.21) also for a = b.

Old:
```latex
(for $a<b$ by the proof of Proposition~\ref{prop:foliation}).
```
New:
```latex
(for $a<b$ by the proof of Proposition~\ref{prop:foliation}; for $a=b<c^*$ in the same way, and for $a=b\ge c^*$ both numbers are $0$).
```

### 12. Section 12, lower bounds (Audit 1, issue 8)

The number used for Q = 1.2.

Old:
```latex
For $Q=1.05$ and $1.1$ the computation was made with a number $Q'>Q$, $Q'-Q<10^{-16}$.
```
New:
```latex
For $Q=1.2$ the computation was made with a number $Q'<Q$, $Q-Q'<10^{-16}$, and $C(Q)\ge C(Q')$. For $Q=1.05$ and $1.1$ it was made with a number $Q'>Q$, $Q'-Q<10^{-16}$.
```

### 13. Section 12, upper bounds in decimals (Audit 2, issue 1; Audit 1, issue 3)

Where the error δ enters, the bound for U, and the reason for the constant with the factor Q. Both texts joined.

Old:
```latex
The certificate is a function $F(z,s)=\min_k(W_k(z)+p_ks)$, piecewise bilinear in $z$, which satisfies the main inequality of dyadic trees (two children with the weights $\frac12,\frac12$) up to a small known error, and $F(z,s)\le\frac sQ\eta-\theta|x|$ for $\max(a,b)\ge c_1$. As in the proof of Lemma~\ref{lem:rescaled}, a bound of this form for $U$ gives $C(Q)\le c_1\bigl(1-\frac\eta{Q\theta}\bigr)^{-1}$.
```
New:
```latex
The certificate is a function $F(z,s)=\min_k(W_k(z)+p_ks)$, piecewise bilinear in $z$ on a square $[0,B]^2$ and extended to the plane in an explicit way. At the splittings of points of the square $F$ satisfies the main inequality of dyadic trees (two children with the weights $\frac12,\frac12$) without error; at the leaves $F$ is at least the value of the leaf up to a small known error $\delta$. This error enters only once, not in every generation, so $U(z,s)\le F(z,s)+\delta s$. For one level $k$ we have $W_k(z)\le-\theta|x|$ for $\max(a,b)\ge c_1$. Hence $U(z,s)\le\frac sQ\eta-\theta|x|$ there, with $\eta=Q(p_k+\delta)$, and this gives $C(Q)\le c_1\bigl(1-\frac\eta{Q\theta}\bigr)^{-1}$. Indeed, let $L(z,w,m)=\frac\eta Q\,V\bigl(\nu(z-(c_1,c_1)),w,m\bigr)$ with $\nu=\frac{Q\theta}\eta$. If $\min(a,b)\le c_1\le\max(a,b)$, then $L=\frac wQ\eta-\theta m|x|\ge V$. In a splitting of a point with $a,b>c_1$ every child has a coordinate larger than $c_1$; so Step~4 of the proof of Theorem~\ref{thm:const}(a) applies without Step~3.
```

## Versions 1 to 3 of the draft

See `STATUS.md`, records of the earlier versions.
