Curated by Paata Ivanisvili

# REVISIONS: `paper/reflectionless-middle-range`

## Version 1.1, 30 December 2026, 15:32 PT: merge of the two paper audits

Base: draft 1, `main.tex` md5 f735696bfdb7ccae0b642996da8e1246 (commit 9d5132c28). New: md5 c59423f84711670ea51cb2f2ca32b41c. F = fix, O = optional item. Each old text occurs exactly once in draft 1.

No theorem, no lemma, no constant and no number of a statement, formula or section has changed. In proofs there are only F6 (one word) and O2 (one sentence in brackets). The references [1] to [18] of draft 1 are now [3] to [20], because [1] and [2] are new.

### F1a. Section 1.5, credit

Reason (report 1, issue 1; report 2, M1): wrong credit: Ros-Oton and Serra prove an identity without the extension, and for the extension they refer to other papers. The two papers with such identities are those of report 1, the description of the paper of Ros-Oton and Serra is that of report 2.

Old:

```latex
Identities of Pohozaev type for the extension, which are used in Section~\ref{s:local}, are in the work of Ros-Oton and Serra \cite{ROS14}.
```

New:

```latex
Identities of Pohozaev type for the extension, like the one in Section~\ref{ss:id}, are known, see for example \cite{BCPS13} and \cite[Lemma~3.1 of the arXiv version]{CC14}; an identity for the fractional Laplacian in bounded domains, proved without the extension, is in \cite{ROS14}.
```

### F1b. References, new items [1] and [2]

Reason (report 1, issue 1): the two new references of F1a (data compared with Crossref; the arXiv versions were opened).

Old:

```latex
\begin{thebibliography}{99}

\bibitem{CS07}
```

New:

```latex
\begin{thebibliography}{99}

\bibitem{BCPS13}
C.~Br\"andle, E.~Colorado, A.~de~Pablo and U.~S\'anchez, \emph{A concave--convex elliptic problem involving the fractional Laplacian}, Proc. Roy. Soc. Edinburgh Sect. A \textbf{143} (2013), no.~1, 39--71; arXiv:1006.4510.

\bibitem{CC14}
X.~Cabr\'e and E.~Cinti, \emph{Sharp energy estimates for nonlinear fractional diffusion equations}, Calc. Var. Partial Differential Equations \textbf{49} (2014), no.~1--2, 233--269; arXiv:1207.6194.

\bibitem{CS07}
```

### F2a. Abstract, last two sentences

Reason (report 2, M2a): the growth conditions (4.4) and (5.5) for the 309 explicit terms are also checked by a program, in exact arithmetic (Section 6.1). The text is that of report 2; added here: "in the matrix".

Old:

```latex
This last fact is verified by a computer with interval arithmetic. All other steps are proved by hand.
```

New:

```latex
This last fact is verified by a computer with interval arithmetic, and some conditions on the exponents of the explicit functions in the matrix are checked by a computer in exact arithmetic. All other steps are proved by hand.
```

### F2b. Section 1.5

Reason (report 2, M2b): the same point.

Old:

```latex
This is the only step that is not done by hand.
```

New:

```latex
This, and the comparison of the exponents of the explicit terms in exact arithmetic (Section~\ref{ss:functions}), are the only steps that are not done by hand.
```

### F3. Section 6.4, Polynomials

Reason (report 1, issue 2; report 2, C3): near the pole and near 0 the program uses another positive factor. With $w^{s-7/5}$ the entries would be unbounded there. The text is that of report 1.

Old:

```latex
The matrix $\widehat M$ is multiplied by the positive factor $w^{s-\frac75}$.
```

New:

```latex
The matrix $\widehat M$ is multiplied by a positive factor: $(w/z)^{s-\frac75}$ near $\bx$ and near $0$, and $w^{s-\frac75}$ elsewhere.
```

### F4. Section 6.4, Polynomials

Reason (report 1, issue 3; report 2, C2): the coefficient of the second power of $s-s_0$ is expanded to the order 4 only. The text is that of report 1, because it also says what the remainder in $s$ is.

Old:

```latex
With respect to $s$ this is Taylor's formula of order $2$, with respect to the coordinates it has the order $8$, and the remainder is in Lagrange's form: the Taylor coefficients of the next order are evaluated on the whole cell.
```

New:

```latex
With respect to $s$ this is Taylor's formula of order $2$ about the centre $s_0$, where the coefficient of $(s-s_0)^2$ is enclosed for all $s$ in the interval. With respect to the coordinates this coefficient has the order $4$, and those of $1$ and $s-s_0$ have the order $8$. The remainders are in Lagrange's form: the Taylor coefficients of the next order are evaluated on the whole cell.
```

### F5. Section 6.4, last sentence

Reason (report 2, C1): at s = 1.402 the matrix fails only for |p| between about 2.1 and 8.4; it is positive definite for |p| from 9 on and in the limit (both auditors, numerically).

Old:

```latex
At $s=1.402$ the matrix is not positive definite near infinity (numerically), so larger $s$ need other functions.
```

New:

```latex
At $s=1.402$ the matrix is not positive definite at some points with $2<|p|<9$ (numerically), so larger $s$ need other functions.
```

### F6. Section 4.2, proof of Lemma 4.9

Reason (report 2, C4): four bounds follow.

Old:

```latex
We need three bounds for $\alpha$.
```

New:

```latex
We need the following bounds for $\alpha$.
```

### F7. Section 1.4, first sentence

Reason (report 2, C5): for s = 1 the symmetrization is 0 for three points on a line.

Old:

```latex
the symmetrization of $K_s(x-y)\cdot K_s(x-z)$ over the three points is positive (Melnikov \cite{Mel95}; Mateu, Prat and Verdera \cite{MPV05}).
```

New:

```latex
the symmetrization of $K_s(x-y)\cdot K_s(x-z)$ over the three points is nonnegative, and it is positive for $s<1$ (Melnikov \cite{Mel95}; Mateu, Prat and Verdera \cite{MPV05}).
```

### F8. Section 1.6

Reason (report 2, C6): the numerical records have clearly positive margins at s = 1.5, a margin close to 0 at s = 1.55 and negative ones from s = 1.6 on.

Old:

```latex
are not positive any more if $s$ is larger than about $1.5$.
```

New:

```latex
are not positive any more if $s$ is larger than about $1.55$.
```

### O1. Section 1.6

Reason (report 2, O1; report 1, option 1): "we did not try" is not exact any more. The new sentence is neutral.

Old:

```latex
and we did not try to find the largest interval.
```

New:

```latex
and we do not claim that the interval is the largest possible one.
```

### O2. Section 4.2, end of the proof of Lemma 4.9

Reason (report 2, O2 (the five exponents are derived in report 1, too)): two of the five exponents that occur were not mentioned.

Old:

```latex
As $A=s+s'+2\ell$, this is the definition of $\theta$.
```

New:

```latex
As $A=s+s'+2\ell$, this is the definition of $\theta$. (The other two exponents that occur above, $-2\ell+1-s'$ and $-\ell-s$, are not smaller than one of these.)
```

## `code/README.md` (30 December 2026)

Both auditors had to look for the arguments of the two Python programs. Programs, data and outputs are unchanged.

### R1. check_matrix.py, part (a) (report 2, Section 5 (last remark))

Old:

```
All exponents are affine functions of s, so the end points of the interval are sufficient.
```

New:

```
All exponents are affine functions of s, so the end points of the interval are sufficient. Command for both parts: `python3 check_matrix.py cert_S_1333_1400.txt 60 1` (number of random points and seed for part (b)).
```

### R2. check_identity.py (report 2, Section 5 (last remark))

Old:

```
relative error about 10⁻⁴⁰. Output: `check_identity.out`.
```

New:

```
relative error about 10⁻⁴⁰. Command: `python3 check_identity.py cert_S_1333_1400.txt`. Output: `check_identity.out`.
```

## Note on later results (31 December 2026, 08:25 PT)

1. Section 1.6, at the end, added: "(\emph{Note added on 31 December 2026.} The answer to the question is yes, and the maximum principle holds, also for $\frac43<s\le1.4012$ in every dimension $d\ge4$, by another method, and for $d=3$ and $\frac75<s\le1.471$; both proofs are computer-assisted. See the problem sheets N047 and N052 of this project, also for what is still open.)"

No theorem, proof or number changed. The new text was not read by the paper auditors. 14 pages. `main.tex` md5 `ea99ca754b882c4eccb15785a2664762` (before: `c59423f84711670ea51cb2f2ca32b41c`), `main.pdf` md5 `7c27db54bb2484f8c8f4a77e4f09ee65` (before: `80ef4386f4d8270e83039dd7ccaeeb46`).

## One number in a numerical remark (31 December 2026, 16:10 PT)

1. Section 1.6. Reason: F8 changed "about 1.5" to "about 1.55" because of the table in Section 4(b) of `targets/riesz-reflectionless-middle-range/constructor_H_check_R10.md`. The table is from 30 December, 09:47 PT; two hours later the constructors found that its values near s = 1.5 are too large, and in their later computations the positivity ends near s = 1.5. Details: note at the end of `targets/riesz-reflectionless-middle-range/AUDIT.md`.

Old:

```latex
are not positive any more if $s$ is larger than about $1.55$.
```

New:

```latex
are not positive any more if $s$ is larger than about $1.5$.
```

This is again the text of draft 1, which report 1 had accepted. No theorem, no proof and no formula changed. The paper auditors have not read this change. 14 pages. `main.tex` md5 `c0b6bb7079ab7b1c465871e518587331` (before: `ea99ca754b882c4eccb15785a2664762`), `main.pdf` md5 `a3fc1e86679ab7e145c40fa0ddc496c2` (before: `7c27db54bb2484f8c8f4a77e4f09ee65`).
