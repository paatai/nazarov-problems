Curated by Paata Ivanisvili

# REVISIONS: `paper/reflectionless-every-dimension`

## Version 1.0, 30 December 2026, 22:52 PT (audited: draft 1, md5 of `main.tex` 7c068cbb604417331f6dca51b62120c7)

All corrections of both paper audits, with the exact old and new texts. F1 to F7 are the issues of the reports, O1 to O5 optional remarks of the reports. No theorem, lemma, proposition, formula, constant or data file changed, and no number of a statement, formula or section. The reference list has three new entries, so the numbers in brackets changed. "1" and "2" are the two reports.

### F1: what was known for d ≥ 4

**F1.** Abstract. Report 1, issue 1.

Old:

```latex
For $d\ge4$ this was known before only for $1<s\le\frac43$ and for $s$ very close to $\frac43$, to $d-1$ or, from above, to certain integers.
```

New:

```latex
For $d\ge4$ and non-integer $s\in(1,d-1)$ this was known before only for $s\le\frac43$ and for $s$ very close to $\frac43$, to $d-1$ or, from above, to certain integers.
```

### F2: credit for the symmetrization with 0 < s < 1

**F2a.** Section 1.4, first paragraph. Report 1, issue 2.

Old:

```latex
(Melnikov \cite{Mel95}; Mateu, Prat and Verdera \cite{MPV05})
```

New:

```latex
(Melnikov \cite{Mel95} for $s=1$, Prat \cite{Pra04} for $s<1$; see also \cite{MPV05})
```

**F2b.** References. Report 1, issue 2.

Old:

```latex
\bibitem{PT15}
```

New:

```latex
\bibitem{Pra04}
L.~Prat, \emph{Potential theory of signed Riesz kernels: capacity and Hausdorff measure}, Int. Math. Res. Not. \textbf{2004}, no.~19, 937--981.

\bibitem{PT15}
```

### F3: credit for the two positive kernels

**F3a.** Section 1.4, first observation. Report 2, issue 1 (1a); 1, option 1.

Old:

```latex
on lines parallel to the real axis (Section~\ref{s:pos}).
```

New:

```latex
on lines parallel to the real axis (Section~\ref{s:pos}), as in \cite[Section~3.3]{CI}. Special cases are known: the positivity of the first part of $\cA$ is contained in \cite[Theorem~7]{CI}, and that of the second part is, for powers of $|y|$, the weighted positivity of fractional powers of the Laplace operator, due to Eilertsen \cite{Eil00,Eil01}.
```

**F3b.** Section 5, before Lemma 5.5. Report 2, issue 1 (1b).

Old:

```latex
The two parts of $\cA$ are positive in all dimensions.
```

New:

```latex
The two parts of $\cA$ are positive in all dimensions. This is partly known. For $p=\frac{s+1}2$, $N>2q+1$ and measures with bounded densities Lemma~\ref{l:K0} is contained in \cite[Theorem~7]{CI}: by \eqref{e:Q} and \eqref{e:split} with $\ell=0$ and without potentials, $\iint K_0\dd\nu\dd\nu$ is the form $Q_{e_1}(\nu)$ there. For $\tau=0$ and $N>2\lambda$ Lemma~\ref{l:pot} is the weighted positivity of $(-\Delta)^{N/2-\lambda}$, which was proved by Eilertsen \cite{Eil00,Eil01}. The proofs there use spherical harmonics; we give short proofs that treat all dimensions at once.
```

**F3c.** References. Report 2, issue 1 (1c).

Old:

```latex
\bibitem{BC}
```

New:

```latex
\bibitem{Eil00}
S.~Eilertsen, \emph{On weighted positivity and the Wiener regularity of a boundary point for the fractional Laplacian}, Ark. Mat. \textbf{38} (2000), no.~1, 53--75.

\bibitem{Eil01}
S.~Eilertsen, \emph{On weighted fractional integral inequalities}, J. Funct. Anal. \textbf{185} (2001), no.~1, 342--366.

\bibitem{BC}
```

### F4: the error bounds at the three ends

**F4a.** Section 8.4, last part. Report 2, issue 2 (2a); 1, issue 4.

Old:

```latex
explicit constants are used for the errors in Lemma~\ref{l:ends}. For the periodic function \eqref{e:Fper} it is sufficient to consider one period.
```

New:

```latex
the errors in Lemma~\ref{l:ends} are bounded as follows; the derivation of all constants is written out in the file \texttt{ENDS.md} in the folder \texttt{code}. For the periodic function \eqref{e:Fper} it is sufficient to consider one period.

\emph{Near $e_1$.} Let $t=|y-e_1|$, and let $B(y)$ be the sum of the coefficients of $X^{-p}$ in $S_j(y)$. By \eqref{e:canc} $B(e_1)=0$. So $X^{q-p}|B|\le t^{3-2s}(b_1+tb_2)$, where $b_1$, $b_2$ are bounds for the derivatives of $B$ with respect to $y_1$ and $\vr^2$ on the square. The other terms of $X^qS_j-L_1$ are enclosed on the square; they have the factors $t^{3-s}$ and, for the term with $\kappa_1$, $t^{s-1}$.

\emph{Near infinity.} For a ring $\zeta$ let $u=|\zeta|/|y|$, $v=1/|y|$ and $a=2u+u^2+2v+v^2$. Then $|D^2/|y|^2-1|\le2u+u^2$ and $|X/|y|^2-1|\le2v+v^2$, and by \eqref{e:canc} the terms of $2|y|^{2q}K_0(y,\zeta)$ with the factor $T^{-p}$ are together at most $T^{-p}\bigl(0.605\,(a+(u+v)^2)+0.55\,n_0a\bigr)$, if $u,v\le10^{-3}$. The other terms are small one by one.

\emph{Near $0$.} Let $|y|\le2^{-29}$ and $h\le10^{-3}$, and let $\Lambda$ be a Lipschitz constant of $k$ near $0$. In case (A) $|2\cA(y,(0,h))-\omega(y,h)|\le(15.1+2\Lambda)D^{1-2q}+2.05\,\frac{1-q}q$. In case (B) $|2K_0(y,(0,h))|\le1.1\,(2p+\frac pq)D^{-2q}+2.1\,\frac{1-q}q$ and $|k(y)+k(0,h)-2k(0)|\le2\Lambda D$. The sums over the rings of the tail, and the rings with $i<0$ that are missing in $S_j$, are bounded by geometric series.
```

**F4b.** Section 8.5, last sentence. Report 1, issue 4; 2, issue 2 (2b).

Old:

```latex
The three remaining regions are treated with own constants.
```

New:

```latex
The rings $(0,h_0r^i)$ with $i\ge99$ (with $i\ge131$ in case (B) near $0$) are omitted in the program; they change the normalized functions by less than $2\cdot10^{-9}$. The three remaining regions, $|y-e_1|\le\e^{-46.0625}$, $|y|\le\e^{-27.6875}$, $|y|\ge\e^{23.0625}$ in case (A) and $|y-e_1|\le\e^{-100}$, $|y|\le\e^{-40}$, $|y|\ge\e^{40}$ in case (B), are treated with own constants, which are derived in \texttt{ENDS.md}, too. Near $0$ one uses that $L(ry)=L(y)$: a lower bound for $|y|^{j_0}S_j$ on one period of $\log|y|$, which is found with boxes, holds up to a small error for all smaller $|y|$.
```

### F5: convention for test charges that are used together

**F5.** Section 6.2, after (S3). Report 1, issue 3.

Old:

```latex
Test charges that are used together have the same number $T_0$.
```

New:

```latex
Test charges that are used together have the same numbers $h_0$, $r$ and $T_0$; so their linear combinations with nonnegative coefficients are again of this form.
```

### F6: two data files have no tail at 0

**F6a.** Section 1.5, first paragraph. Report 2, issue 4 (4a).

Old:

```latex
of an infinite sequence of charges that tends to the origin, and of a continuous part
```

New:

```latex
of an infinite sequence of charges that tends to the origin (it is absent in two of the twelve cases), and of a continuous part
```

**F6b.** Section 8.1, test charges. Report 2, issue 4 (4b); 1, option 2.

Old:

```latex
The tail at $0$ has $h_0=0.000912$ and $r=0.6$, and the tail at $e_1$ has $T_0=6\cdot10^{-6}$ in case (A) and $T_0=6.144\cdot10^{-6}$ in case (B).
```

New:

```latex
The tail at $0$ has $h_0=0.000912$ and $r=0.6$ (it is absent, $w_a=0$, in the files \texttt{B2\_0} and \texttt{B3\_0}), and the tail at $e_1$ has $T_0=6\cdot10^{-6}$ in case (A) and $T_0=6.144\cdot10^{-6}$ in case (B); in the files \texttt{B2\_i} and \texttt{B3\_i} the number $w_T$ is negative.
```

### F7: the letter q has one meaning

**F7a.** (3.1), third line. Report 2, issue 5 (5a).

Old:

```latex
R^{-\theta}|x_2|^{\theta-A}\,q&\text
```

New:

```latex
R^{-\theta}|x_2|^{\theta-A}\,q_*&\text
```

**F7b.** After (3.1). Report 2, issue 5 (5b).

Old:

```latex
where $q=(|x_2|/|x_1-x_2|)^{e_0}$ if $|x_1|\ge\frac18|x_2|$, and $q=(|x_2|/|x_1|)^\tau$
```

New:

```latex
where $q_*=(|x_2|/|x_1-x_2|)^{e_0}$ if $|x_1|\ge\frac18|x_2|$, and $q_*=(|x_2|/|x_1|)^\tau$
```

**F7c.** Proof of Lemma 3.9, case (III). Report 2, issue 5 (5c).

Old:

```latex
$r^{s-A}\iint q\dd\mu\dd\mu$
```

New:

```latex
$r^{s-A}\iint q_*\dd\mu\dd\mu$
```

**F7d.** Proof of Lemma 4.5, case (III). Report 2, issue 5 (5d).

Old:

```latex
where $q_*$ is the factor $q$ in \eqref{e:maj}.
```

New:

```latex
where $q_*$ is the factor in \eqref{e:maj}.
```

### O1: a reason for the Riemann sums

**O1.** Proof of Lemma 6.2, last sentence. Report 1, option 3.

Old:

```latex
In the general case we use Riemann sums.
```

New:

```latex
In the general case we use Riemann sums; the kernel is continuous on pairs of rings with $h,h'\ge h_*>0$.
```

### O2: the minimum of L exists

**O2.** After (7.5). Report 2, option 2.

Old:

```latex
The sum converges by \eqref{e:tailcond}, and $L(ry)=L(y)$.
```

New:

```latex
The sum converges by \eqref{e:tailcond}, and $L(ry)=L(y)$. Since $L$ is continuous, it has a minimum on $\R^d\setminus\{0\}$.
```

### O3: why there is no logarithm

**O3.** Proof of Lemma 7.6(iii), after (7.8). Report 1, option 4.

Old:

```latex
The terms with an additional factor $D$ and the missing terms with $i<0$ are smaller by a power of $|y|$.
```

New:

```latex
The terms with an additional factor $D$ and the missing terms with $i<0$ are smaller by a power of $|y|$. (For the first ones $b-b'+1>0$, so that these sums are bounded and there is no logarithm; for $\epsilon=0$ this number is $1-\frac s2$ in case (A) and $\frac s2$ in case (B).)
```

### O4: s = 4/3

**O4.** Proof of Proposition 7.9. Report 2, option 1.

Old:

```latex
On the compact rest $S_j$ converges uniformly for $\epsilon\to0$, so it is also positive there.
```

New:

```latex
(For $s=\frac43$ the function $G_0$ does not converge uniformly near $0$ as $\epsilon\to0$. But it is bounded, and Lemma~\ref{l:ends}(iii) uses only this.) On the compact rest $S_j$ converges uniformly for $\epsilon\to0$, so it is also positive there.
```

### O5: the first interval

**O5.** Section 8.4, the variable s. Report 2, option 3.

Old:

```latex
(eight parts for the numbers \eqref{e:Mij} in case (B)).
```

New:

```latex
(eight parts for the numbers \eqref{e:Mij} in case (B)). The first interval begins at $1.3332<\frac43$; for $s<\frac43$ nothing is claimed.
```

### Folder `code/`

- New: `ENDS.md`, the derivation of all error constants at the three ends (report 1, issue 4; report 2, issue 2). The text is that of report 1; added were the two terms of R5 that occur only in case (B) and the reference to the reports of the author of the second program.
- `README.md`: the scripts are started with `bash` (report 2, issue 3); the second program needs AVX-512; table of the letters in the programs (report 1, issue 5; report 2, issue 3).
- The seven logs in `first_program/logs/` have the first line "Curated by Paata Ivanisvili" now (report 1, issue 5). Nothing else changed in them.
- New: `check/check_ends.py` with its output, a numerical test of the bounds that are now in Section 8.4 (not rigorous, not a part of the proof).
- Programs, data files and all other logs are unchanged.

### Where the reports propose different texts for the same place

- Section 8.4: the bounds of report 2 are in the text, the reference of report 1 to `ENDS.md` is added.
- Section 8.5: text of report 1, because `ENDS.md` is in the folder of the paper. The places that report 2 names are quoted at the end of `ENDS.md`.
- F6a: report 2 proposed "in general of an infinite sequence"; the new text says in how many cases it is absent.
