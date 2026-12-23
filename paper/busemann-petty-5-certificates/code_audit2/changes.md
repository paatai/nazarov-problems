Curated by Paata Ivanisvili

# Changes proposed by paper audit 2: `busemann-petty-5-certificates`

For `main.tex` with md5 7a879324af5a36b1ac83247a089d0d07. Every old text occurs exactly once in this file. All changes together were applied to a copy: it compiles without warnings. The same changes are in `fixes.diff` (`patch -p1` in the folder of the paper). All are MINOR; none changes a theorem or a step of a proof.

## m1a

Section 5.6, condition (P'). For n = 8, 9 and 10 the program uses a set N that is longer in the direction of c: |rho-1| <= delta, 0 <= D <= delta, 1 <= c <= c_2 = 1.004 with delta = 2^-9 or 2^-8 (outputs second_verify_n8.txt, n9, n10). This is not the set N of Section 4.2. The proof of Proposition 4.2 is the same, but the text must say it.

old:
```
In (P$'$) the condition on the second derivative is replaced by the statement for which it is used in the proof of Proposition~\ref{prop:near}, namely $\Phi_0(\rho,0,c)<0$ for $(\rho,c)\ne(1,1)$.
```
new:
```
In (P$'$) the set $\cN$ is replaced by a box $|\rho-1|\le\delta$, $0\le D\le\delta$, $1\le c\le1+\delta'$, where $\delta'=\delta$ or $1+\delta'=c_2$; this does not change the proof of Proposition~\ref{prop:near}. The condition on the second derivative is replaced by the statement for which it is used in that proof, namely $\Phi_0(\rho,0,c)<0$ for $(\rho,c)\ne(1,1)$.
```

## m1b

Same place: the quadratic form has to be negative definite for all rho that occur in the box, not only in some neighbourhood of 1 (the program tests this).

old:
```
is negative definite for every $\rho$ in a neighbourhood of $1$.
```
new:
```
is negative definite for every $\rho$ with $|\rho-1|\le\delta$.
```

## m2a

(E2). R_0 is an irrational number that is known only up to rounding. Both programs use a function q whose second zero is a slightly larger number. So the statement must allow this; the argument is the same.

old:
```
\item[(E2)] There are $\xi\in(0,R_0)$ and real numbers $A_1$, $B_1$, $C_1$ with $C_1>0$ such that the function
```
new:
```
\item[(E2)] There are $R_1\ge R_0$, $\xi\in(0,R_1)$ and real numbers $A_1$, $B_1$, $C_1$ with $C_1>0$ such that the function
```

## m2b

Same.

old:
```
has a double zero at $\xi$ and a zero at $R_0$, and $(1+w')\,v'^3>A_1+B_1+C_1v''$.
```
new:
```
has a double zero at $\xi$ and a zero at $R_1$, and $(1+w')\,v'^3>A_1+B_1+C_1v''$.
```

## m2c

Same.

old:
```
So it has no zeros in $(0,\infty)$ except $\xi$ and $R_0$, it changes its sign only at $R_0$, and $q\ge0$ on $(0,R_0]$, because $q(x)\to-\infty$ for $x\to\infty$. If $\rho\le R_0$, then
```
new:
```
So it has no zeros in $(0,\infty)$ except $\xi$ and $R_1$, it changes its sign only at $R_1$, and $q\ge0$ on $(0,R_1]$, because $q(x)\to-\infty$ for $x\to\infty$. If $\rho\le R_0\le R_1$, then
```

## m2d

Same.

old:
```
The numbers $A_1$, $B_1$, $C_1$ are explicit rational functions of $\xi$ and $R_0$.
```
new:
```
In (E2) $R_1$ is a number slightly larger than $R_0$, and $A_1$, $B_1$, $C_1$ are explicit rational functions of $\xi$ and $R_1$.
```

## m2e

Same (Section 5.6).

old:
```
by exact division by $(x-\xi)^2(R_0-x)$.
```
new:
```
by exact division by $(x-\xi)^2(R_1-x)$.
```

## m3

Remark 5.4, n = 4. The source (part A3, Section 5, item 3) has r >= 0.94, R <= 1.06 instead of r = 0.842, R = 1.153; the quotient of the lengths is 0.39, not about one half.

old:
```
only if the interval $[r,R]$ is about half as long as the one that is given by \eqref{eq:apriori}.
```
new:
```
only if the interval $[r,R]$ is less than half as long as the one that is given by \eqref{eq:apriori}.
```

## m4

Proposition 4.2. The definition of a certificate near the ball does not contain r <= 1 <= R. If 1 is not in [r,R], the unit ball does not satisfy r <= h <= R, and the statement as printed is wrong. The new wording is what is proved and used.

old:
```
then the unit ball is the only normalized solution $K\subset\R^n$ with $1\le c\le c_2$ and $r\le h\le R$ on $\sph$.
```
new:
```
then every normalized solution $K\subset\R^n$ with $1\le c\le c_2$ and $r\le h\le R$ on $\sph$ is the unit ball.
```

## m5a

Table 1. The numbers in the column "largest bound" are rounded upwards (for n = 5 the output has -3.896e-14, the table -3e-14).

old:
```
contains the largest one of the upper bounds that were accepted for the functions in \eqref{eq:P}.
```
new:
```
contains the largest one of the upper bounds that were accepted for the functions in \eqref{eq:P}, rounded upwards.
```

## m5b

Table 1: the exponent in the first row touches the rule, and the caption touches the last row.

old:
```
5&$-3,\ 12$&150&2&1.004&592\,724
```
new:
```
\rule{0pt}{2.7ex}5&$-3,\ 12$&150&2&1.004&592\,724
```

## m5c

Same.

old:
```
12&$6,\ 20$&128&2&1.004&303\,366&$-2\cdot10^{-9}$&1.8941&586\,863&307\,852
\end{tabular}
```
new:
```
12&$6,\ 20$&128&2&1.004&303\,366&$-2\cdot10^{-9}$&1.8941&586\,863&307\,852
\end{tabular}

\medskip
```

## m5d

Table 2: the same.

old:
```
5&150&237\,674&20\,979&146\\
```
new:
```
\rule{0pt}{2.7ex}5&150&237\,674&20\,979&146\\
```

## m5e

Same.

old:
```
12&128&47\,771&51\,300&122
\end{tabular}
```
new:
```
12&128&47\,771&51\,300&122
\end{tabular}

\medskip
```

## m6

Section 1.5. "Bodies with symmetries" says more than is known: the result of [Iv2] is for bodies that are invariant under O(p) x O(q). For the symmetries of a cube, for example, nothing is claimed.

old:
```
except for bodies near the ellipsoids and for bodies with symmetries.
```
new:
```
except for bodies near the ellipsoids and for bodies that are invariant under $O(p)\times O(q)$ with $p+q=n$.
```

## m7

Section 1.4. Proposition 3.3 needs the origin in the interior of K.

old:
```
The results are inequalities for means over the sphere that hold for every convex body (Proposition~\ref{prop:conv});
```
new:
```
The results are inequalities for means over the sphere that hold for every convex body with the origin in its interior (Proposition~\ref{prop:conv});
```

## m8a

Proof of Proposition 4.3. The letter m is used twice: m_1 = 1 is the exponent in the triple (d_1,m_1,zeta_1), and m_l = (n-1) nu_l. New name p_l for the second one.

old:
```
and let $m_l=(n-1)\nu_l$. As $a\tran e=n-1$,
```
new:
```
and let $p_l=(n-1)\nu_l$. As $a\tran e=n-1$,
```

## m8b

Same.

old:
```
a\tran M_l'\,a=\Bigl(1+2m_l+\frac9{10}m_l^2\Bigr)+\zeta\lambda_l\Bigl(\frac12+n\,m_l-\zeta m_l^2\Bigr).
```
new:
```
a\tran M_l'\,a=\Bigl(1+2p_l+\frac9{10}p_l^2\Bigr)+\zeta\lambda_l\Bigl(\frac12+n\,p_l-\zeta p_l^2\Bigr).
```

## m8c

Same.

old:
```
For even $l\ge4$ we have $m_l\ge-|m_6|=-\frac{15}{(n+1)(n+3)}\ge-\frac58$.
```
new:
```
For even $l\ge4$ we have $p_l\ge-|p_6|=-\frac{15}{(n+1)(n+3)}\ge-\frac58$.
```

## m8d

Same.

old:
```
Since $m_l\to0$ for $l\to\infty$, the second bracket
```
new:
```
Since $p_l\to0$ for $l\to\infty$, the second bracket
```

## m9a

Section 1.3, credit. The companion paper on Problem 8 cites the infinitesimal version of Problem 5 (Acta Math. Sci. Ser. B 45 (2025), Section 4, Proposition 4.1; compared with the source: C-infinity bodies with positive Gauss curvature, d >= 2). A paper on Problem 5 must cite it too.

old:
```
its size is of the order $n^{-2}$. The answer is positive for bodies
```
new:
```
its size is of the order $n^{-2}$. Alfonseca, Ryabogin, Stancu and Yaskin \cite[Section~4]{ARSY25} proved an infinitesimal version of the problem for smooth bodies, in which the central sections are replaced by sections near the boundary. The answer is positive for bodies
```

## m9b

Same, reference.

old:
```
\bibitem[BP56]{BP56} H.~Busemann
```
new:
```
\bibitem[ARSY25]{ARSY25} M.~A.~Alfonseca, D.~Ryabogin, A.~Stancu and V.~Yaskin, \emph{Characterizations of balls and ellipsoids by infinitesimal homothetic conditions}, Acta Math. Sci. Ser. B (Engl. Ed.) \textbf{45} (2025), no.~1, 280--290, \href{https://doi.org/10.1007/s10473-025-0122-x}{doi:10.1007/s10473-025-0122-x}.

\bibitem[BP56]{BP56} H.~Busemann
```
