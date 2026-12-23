Curated by Paata Ivanisvili

# Changes for main.tex (paper audit 1)

Base: `main.tex` md5 87e212088f2806bc0555cbfaa93e617a. All changes are MINOR; no theorem and no proof is changed. Every old text occurs exactly once in this version. `apply_changes.py` in this folder reads this file, checks this, and writes a changed copy (`python3 apply_changes.py ../main.tex /tmp/new/main.tex`). All changes together were tested on a copy: three runs of `pdflatex`, 19 pages, no warnings, no undefined references, no overfull or underfull boxes.

The numbers are those of the list in `audit1.md`. Changes with the same number belong together; changes with different numbers are independent of each other. Issue 14 concerns the programs for n = 5 and not the text; see the end of this file.

## 1. Proposition 5.1

In the computation for n = 6 the number b' is sometimes larger than b (records 344 and 360 of verify6.txt: b = 0.024550, b' = 0.025599 and b = 0.026619, b' = 0.027351). Then the cell is empty and nothing has to be proved, but the hypothesis of the proposition as it is written is not satisfied. The proof uses only b' <= -E omega <= b, and not b' <= b.

Old:

```old
Let $b\ge b'\ge0$, $S_\omega,S_y\in[0,\infty]$ be numbers,
```

New:

```new
Let $b,b'\ge0$ and $S_\omega,S_y\in[0,\infty]$ be numbers,
```

## 2. Section 5.1, definition of a cell

The last cells of the computation have lambda_b = 2.3333333333333335 > 7/3 and lambda_b = 2.666666666666667 > 8/3 (double precision numbers next to the exact ones). The upper bound for lambda_b is not used anywhere.

Old:

```old
Let $1\le\lambda_a<\lambda_b\le\frac{n+2}3$ and $1\le N_a<N_b$.
```

New:

```new
Let $1\le\lambda_a<\lambda_b$ and $1\le N_a<N_b$.
```

## 3. Section 7.1, dimension six

In Lemma 4.1 and Proposition 5.1 P must be defined and nonincreasing on (0,oo); its values on (0, r_0/s_b) are missing. (They are never used: the argument in (4.2) is at least r_0/s_a. The program takes the first value.)

Old:

```old
and $P$ is a step function on $[\frac{r_0}{s_b},1)$ with $3000$ steps, $P=0$ on $[1,\infty)$.
```

New:

```new
and $P$ is a step function on $[\frac{r_0}{s_b},1)$ with $3000$ steps, constant on $(0,\frac{r_0}{s_b}]$, and $P=0$ on $[1,\infty)$.
```

## 4. Section 7.2(4)

The set over which the minimum is taken can be empty; verify6.cpp (lines 122-124) then uses the number 1 or 0.

Old:

```old
diminished, if necessary, to $P_{i-1}$ (so $P$ is nonincreasing).
```

New:

```new
diminished, if necessary, to $P_{i-1}$ (so $P$ is nonincreasing). If there is no $v\in I$ with $\hat h(v)\le x_{i+1}$, then \eqref{eq:Hcell} is no condition for $P_i$, and the program takes $1$ or $0$ in the place of this lower bound.
```

## 5a. Section 7.2, first paragraph

See 5b: one quantity is not computed in interval arithmetic.

Old:

```old
What has to be verified is a finite list of inequalities, and this is done in interval arithmetic: every real number
```

New:

```new
What has to be verified is a finite list of inequalities, and this is done in interval arithmetic (with one simple exception, see (5)): every real number
```

## 5b. Section 7.2(5)

verify6.cpp (lines 140-141) computes the lower bounds of the expression in (4.2) in ordinary double precision and subtracts 1e-12. This is correct: P <= 50 (otherwise the program stops), v < 3.3, k < 1, so all terms are below 200 and the rounding errors of the few operations are together below 1e-13. The text says that everything is done in interval arithmetic.

Old:

```old
that $v\mapsto v-1-k(v^2-1)$ is concave for fixed $k$, and that $P$ is nonincreasing.
```

New:

```new
that $v\mapsto v-1-k(v^2-1)$ is concave for fixed $k$, and that $P$ is nonincreasing. (Here \texttt{verify6.cpp} uses ordinary double precision and subtracts $10^{-12}$ at the end. For each value only a few operations with terms below $200$ are needed, so the rounding errors are much smaller than $10^{-12}$.)
```

## 6. Section 7.2, first paragraph

The values of exp are widened by the relative amount 1e-14 (about 45 units), those of log, sin, cos, arccos by eight units and a little more.

Old:

```old
(by eight units for the values of
```

New:

```new
(by at least eight units for the values of
```

## 7. Section 7.3

convert6.py is not only a change of the format: it computes the levels X_j (they are not in the certificate file).

Old:

```old
write them in the input format of the programs, without any computation (each double precision number is reproduced exactly).
```

New:

```new
write them in the input format of the programs (each double precision number is reproduced exactly); \texttt{convert6.py} adds the levels $X_j$ given in Section~\ref{ss:param}, which are not stored in \texttt{p8\_n6\_certificates.json}.
```

## 8. Section 7.3

In verify_n6.py also the function g (Lemma 4.1), the measures of the caps and the maximum over beta in Lemma 3.2(b) are computed in double precision with a safety margin (functions zg, levy, joint; in verify_n5.py joint_ok).

Old:

```old
in these programs the inequalities \eqref{eq:Hcell} and \eqref{eq:Hball} are checked only in double precision with a safety margin, and not in interval arithmetic.
```

New:

```new
in these programs the certificates are verified in interval arithmetic, but the inequalities \eqref{eq:Hcell} and \eqref{eq:Hball}, the function $g$, the caps and the numbers $A_p+l_ps_{\max}$ are treated only in double precision with a safety margin.
```

## 9a. Section 7.1, Table 1

Exact parameters: C = 5.578736..., g_1 = 1.299792... (n = 5), C = 8.718347..., g_1 = 2.011120... (n = 6). The table rounds C downward for n = 5 and upward for n = 6. All intervals in Tables 1 and 2 are rounded outward.

Old:

```old
(In the table all numbers are rounded; the exact parameters are in the files listed in Section~\ref{ss:files}.)
```

New:

```new
(In the tables the intervals are rounded outward, $C$ upward and $g_1$ downward; the exact parameters are in the files listed in Section~\ref{ss:files}.)
```

## 9b. Table 1, first line

See 9a.

Old:

```old
$0.26$&$5.5787$&$1.2997$
```

New:

```new
$0.26$&$5.5788$&$1.2997$
```

## 10. Remark 7.1

The certificates of the second proof (Section 7.5) have up to 11 non-zero multipliers eta_H (first proof: at most 4 for n = 5 and at most 5 for n = 6).

Old:

```old
In all certificates at most five of the multipliers $\eta_H$ are different from zero.
```

New:

```new
In all certificates for the cells of Tables~\ref{tab:near} and~\ref{tab:cells} at most five of the multipliers $\eta_H$ are different from zero.
```

## 11. Section 7.5

p = 20 does not occur in the third line of (5.3).

Old:

```old
and of the functions in its third line with $p\in\{3,4,6,8,12,20\}$ and $p=1$.
```

New:

```new
and of the functions of the form in its third line for $p\in\{3,4,6,8,12,20\}$ and for $p=1$.
```

## 12. Section 7.5

The script that writes the input of second_n6.cpp is not mentioned.

Old:

```old
does the same in interval arithmetic, without common code and with other enclosures.
```

New:

```new
does the same in interval arithmetic, without common code and with other enclosures; its input is written by \texttt{convert\_second\_n6.py}.
```

## 13a. Section 1.2

Credit. Petty stated the planar case already in 1955: ``It is also true that if a Minkowski circle has constant curvature then the geometry is euclidean. However, this will be shown elsewhere.'' (p. 279, compared with the scan). [ANRY21] and both companion papers on Problem 8 cite him for it.

Old:

```old
This is stated without proof in \cite[p.~92]{BP56}; a proof was given by
```

New:

```new
This is stated without proof in \cite[p.~279]{Pet55} and in \cite[p.~92]{BP56}; a proof was given by
```

## 13b. References (before [Sch14])

See 13a.

Old:

```old
\bibitem[Sch14]{Sch14} R.~Schneider,
```

New:

```new
\bibitem[Pet55]{Pet55} C.~M.~Petty, \emph{On the geometry of the Minkowski plane}, Riv. Mat. Univ. Parma \textbf{6} (1955), 269--292.

\bibitem[Sch14]{Sch14} R.~Schneider,
```

---

**Issue 14 (programs, not text).** `strict_covering_n5.diff` changes three lines of `code/verify5.cpp` and one line of `code/verify_n5.py`; the outputs do not change. If it is applied, Section 7.2(8) is exactly right and `main.tex` needs no change (the md5 of the two programs in STATUS.md change). Only if it is not applied, use the following change in Section 7.2(8); it is not read by `apply_changes.py`, and it was tested in the same way.

Old: `and that for each of them the intervals $[N_a,N_b]$ cover $[N_-,N_+]$.`

New: `and that for each of them the intervals $[N_a,N_b]$ cover $[N_-,N_+]$ (for $n=5$ up to $5\cdot10^{-16}$; this is harmless, because the certificates for $N_+$ hold with a margin of more than $10^{-5}$).`
