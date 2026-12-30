Curated by Paata Ivanisvili

# REVISIONS: paper/busemann-petty-5-certificates

| Version | `main.tex` | Remark |
|---|---|---|
| draft 1 (22 December 2026, 16:02 PT) | 7a879324af5a36b1ac83247a089d0d07 | read completely by both paper auditors (0 FATAL, 0 MAJOR in both audits) |
| **final** (22 December 2026, 16:44 PT) | 38bf75d91134b197d313f8eaf9c51071 | all fixes of both audits |
| **final, state of the problem for n = 13** (22 December 2026, 17:16 PT) | bfbeb94ab146b7a8e9baf81328be0963 | this version; changes 29–32, not read by the paper auditors |

A1 = `audit1.md` (list in `code_audit1/changes.md`), A2 = `audit2.md` (list in `code_audit2/changes.md`). No theorem, lemma or proposition and no step of a proof was changed, except the wording of Proposition 4.2 (A2 m4). The programs, the certificates and all outputs in `code/` are unchanged.

## Points

| Point | Place | What was done |
|---|---|---|
| A2 m9 | 1.3; references | credit: infinitesimal version of Problem 5 (Proposition 4.1 of the cited paper, compared with the source) |
| credit V (not in the audits) | 1.3; 1.5; references | credit to A. Vázquez, asked for by the coordinator during the merge (facts: `catalog/recheck/sweep5_C.md`): Problem 5 for all n ≥ n₀ and for products of groups O(d_i), Problem 8 for all n ≥ n₀; three unrefereed public texts of 14 December 2026, earlier than our companion papers for these statements, not checked by us. Titles, statements, dates and links were compared with the texts at the named commits |
| A1 5 | 1.3 | reason given (it is the one of the companion paper [Iv3]) |
| A2 m7 | 1.4 | hypothesis of Proposition 3.3 |
| A2 m6 | 1.5 | "bodies with symmetries" claimed too much; now a reference to Section 1.3, which names the groups |
| A1 4 | 1.5 | the experiments exist only for n = 13, 14, 17, 24 |
| A2 m4 | Proposition 4.2 | the old statement is wrong if 1 is not in [r,R]; proved and used is the new one |
| A2 m8 | proof of Proposition 4.3 | the letter m had two meanings; new name p_l |
| A1 2, A2 m2 | 5.4, (E2); 5.4, after (E2); 5.4, end; 5.6, parameters | both programs put the simple zero of q at a number R₁ slightly larger than R₀; the argument is the same |
| A1 3, A2 m5 | 5.5 | rounding of the column "largest bound"; space above the first row and below the last row of both tables |
| A2 m5 | Table 1; Table 2 | layout of the tables |
| A1 7 (optional) | 5.6, (P) | Taylor polynomial of degree 4 instead of "expansion of order 5" |
| A1 1, A2 m1 | 5.6, (P') | the second verifier does not use the cube 𝒩, but a box that can have another length in the direction of c; the proof of Proposition 4.2 is the same |
| A2 m3 | Remark 5.4 | n = 4: the quotient of the lengths in the source is 0.39 |
| n = 13 (after the audits) | preamble; 1.5; Remark 5.4 | the answer for n = 13 is positive as well (sheet N112; `targets/busemann-petty-5-linear/AUDIT.md`, part A6). The paper says so, refers to the sheet and does not prove it. Open are n = 3, 4 and 14 ≤ n < n₀ |

Both audits found A1 1 = A2 m1, A1 2 = A2 m2 and the rounding (A1 3 = A2 m5) independently. For A1 1 = A2 m1 the text of A2 is used, because there δ is introduced before it is used; for A1 2 = A2 m2 and A1 3 the text of A1.

**Not applied:** optional change 6 of A1 (Section 5.3, "such that the larger one of the two functions is as small as possible at q"). The rule in `verify.cpp` adds a small term 10⁻⁷θ′ for some of the candidates, so the more precise sentence would not be exactly right. The old sentence is correct, and the choice has no influence on the proof.

## Exact text

### 1. 1.3, A2 m9, credit V

old:
```
its size is of the order $n^{-2}$. The answer is positive for bodies that are invariant under $O(p)\times O(q)$ with $p+q=n\ge3$, in particular for bodies of revolution \cite[Theorem~2]{Iv2}; for bodies of revolution in even dimensions see also \cite[Theorem~H]{Iv1}.
```
new:
```
its size is of the order $n^{-2}$. Alfonseca, Ryabogin, Stancu and Yaskin \cite[Section~4]{ARSY25} proved an infinitesimal version of the problem for smooth bodies, in which the central sections are replaced by sections near the boundary. The answer is positive for bodies that are invariant under $O(p)\times O(q)$ with $p+q=n\ge3$, in particular for bodies of revolution \cite{Vaz2}, \cite[Theorem~2]{Iv2}; for bodies of revolution in even dimensions see also \cite[Theorem~H]{Iv1}. The texts \cite{Vaz2} also treat products of more than two groups $O(d_i)$ if at most two of the numbers $d_i$ are less than~$3$.
```

### 2. 1.3, credit V

old:
```
For all bodies the answer is positive in every dimension $n\ge n_0$, where $n_0$ is an absolute constant that is not computed \cite{Iv4}. The proof in \cite{Iv4} gives no information for a specific dimension, and the methods are different from those of the present paper.
```
new:
```
For all bodies the answer is positive in every dimension $n\ge n_0$, where $n_0$ is an absolute constant that is not computed. This was first stated, with a proof, by V\'azquez \cite{Vaz1} on 14~December 2026; the proof in \cite{Iv4} was found independently, eight days later. The texts \cite{Vaz1,Vaz2,Vaz3} of V\'azquez are unrefereed, and we have not checked them. Neither \cite{Vaz1} nor \cite{Iv4} gives information for a specific dimension, and the methods are different from those of the present paper.
```

### 3. 1.3, credit V

old:
```
for $n=5$ and $n=6$ \cite{N113}, and for all $n\ge n_0$ \cite{Iv4}.
```
new:
```
for $n=5$ and $n=6$ \cite{N113}, and for all $n\ge n_0$ \cite{Vaz3,Iv4}.
```

### 4. 1.3, A1 5

old:
```
but for functions of one variable; the method does not apply to Problem~5.
```
new:
```
but for functions of one variable. That method uses that the condition of the eighth problem determines the surface area measure of $K$, so it does not apply to Problem~5.
```

### 5. 1.4, A2 m7

old:
```
The results are inequalities for means over the sphere that hold for every convex body (Proposition~\ref{prop:conv});
```
new:
```
The results are inequalities for means over the sphere that hold for every convex body with the origin in its interior (Proposition~\ref{prop:conv});
```

### 6. 1.5, A2 m6, credit V

old:
```
except for bodies near the ellipsoids and for bodies with symmetries.
```
new:
```
except for bodies near the ellipsoids and for bodies with the symmetries described in Section~\ref{ss:known}.
```

### 7. 1.5, A1 4

old:
```
and there is numerical evidence that the method in its present form also fails for $n\ge13$; see Remark~\ref{rem:small}.
```
new:
```
and numerical experiments for $n=13$, $14$, $17$ and $24$ suggest that the method in its present form also fails for $n\ge13$; see Remark~\ref{rem:small}.
```

### 8. Proposition 4.2, A2 m4

old:
```
then the unit ball is the only normalized solution $K\subset\R^n$ with $1\le c\le c_2$ and $r\le h\le R$ on $\sph$.
```
new:
```
then every normalized solution $K\subset\R^n$ with $1\le c\le c_2$ and $r\le h\le R$ on $\sph$ is the unit ball.
```

### 9. proof of Proposition 4.3, A2 m8

old:
```
and let $m_l=(n-1)\nu_l$. As $a\tran e=n-1$,
```
new:
```
and let $p_l=(n-1)\nu_l$. As $a\tran e=n-1$,
```

### 10. proof of Proposition 4.3, A2 m8

old:
```
a\tran M_l'\,a=\Bigl(1+2m_l+\frac9{10}m_l^2\Bigr)+\zeta\lambda_l\Bigl(\frac12+n\,m_l-\zeta m_l^2\Bigr).
```
new:
```
a\tran M_l'\,a=\Bigl(1+2p_l+\frac9{10}p_l^2\Bigr)+\zeta\lambda_l\Bigl(\frac12+n\,p_l-\zeta p_l^2\Bigr).
```

### 11. proof of Proposition 4.3, A2 m8

old:
```
For even $l\ge4$ we have $m_l\ge-|m_6|=-\frac{15}{(n+1)(n+3)}\ge-\frac58$.
```
new:
```
For even $l\ge4$ we have $p_l\ge-|p_6|=-\frac{15}{(n+1)(n+3)}\ge-\frac58$.
```

### 12. proof of Proposition 4.3, A2 m8

old:
```
Since $m_l\to0$ for $l\to\infty$, the second bracket
```
new:
```
Since $p_l\to0$ for $l\to\infty$, the second bracket
```

### 13. 5.4, (E2), A1 2, A2 m2

old:
```
\item[(E2)] There are $\xi\in(0,R_0)$ and real numbers $A_1$, $B_1$, $C_1$ with $C_1>0$ such that the function
```
new:
```
\item[(E2)] There are real numbers $R_1\ge R_0$, $\xi\in(0,R_1)$ and $A_1$, $B_1$, $C_1$ with $C_1>0$ such that the function
```

### 14. 5.4, (E2), A1 2, A2 m2

old:
```
has a double zero at $\xi$ and a zero at $R_0$, and
```
new:
```
has a double zero at $\xi$ and a zero at $R_1$, and
```

### 15. 5.4, after (E2), A1 2, A2 m2

old:
```
So it has no zeros in $(0,\infty)$ except $\xi$ and $R_0$, it changes its sign only at $R_0$, and $q\ge0$ on $(0,R_0]$, because $q(x)\to-\infty$ for $x\to\infty$. If $\rho\le R_0$, then
```
new:
```
So it has no zeros in $(0,\infty)$ except $\xi$ and $R_1$, it changes its sign only at $R_1$, and $q\ge0$ on $(0,R_1]$, because $q(x)\to-\infty$ for $x\to\infty$. If $\rho\le R_0\le R_1$, then
```

### 16. 5.4, end, A1 2, A2 m2

old:
```
The numbers $A_1$, $B_1$, $C_1$ are explicit rational functions of $\xi$ and $R_0$.
```
new:
```
In (E2) it takes for $R_1$ a number that is slightly larger than an upper bound of $R_0$; the numbers $A_1$, $B_1$, $C_1$ are explicit rational functions of $\xi$ and $R_1$.
```

### 17. 5.5, A1 3, A2 m5

old:
```
that were accepted for the functions in \eqref{eq:P}. It is close to $0$
```
new:
```
that were accepted for the functions in \eqref{eq:P}, rounded upwards to one digit. It is close to $0$
```

### 18. Table 1, A2 m5

old:
```
5&$-3,\ 12$&150&2&1.004&592\,724
```
new:
```
\rule{0pt}{2.7ex}5&$-3,\ 12$&150&2&1.004&592\,724
```

### 19. Table 1, A2 m5

old:
```
\end{tabular}
\caption{The first verification.}
```
new:
```
\end{tabular}

\medskip
\caption{The first verification.}
```

### 20. Table 2, A2 m5

old:
```
5&150&237\,674&20\,979&146\\
```
new:
```
\rule{0pt}{2.7ex}5&150&237\,674&20\,979&146\\
```

### 21. Table 2, A2 m5

old:
```
\end{tabular}
\caption{The second verification.}
```
new:
```
\end{tabular}

\medskip
\caption{The second verification.}
```

### 22. 5.6, (P), A1 7 (optional)

old:
```
and of a Taylor expansion of order $5$ with respect to $\rho$ with a bound for the remainder.
```
new:
```
and of the Taylor polynomial of degree $4$ with respect to $\rho$ with a bound for the remainder.
```

### 23. 5.6, (P'), A1 1, A2 m1

old:
```
In (P$'$) the condition on the second derivative is replaced by the statement for which it is used in the proof of Proposition~\ref{prop:near}, namely $\Phi_0(\rho,0,c)<0$ for $(\rho,c)\ne(1,1)$.
```
new:
```
In (P$'$) the set $\cN$ is replaced by a box $|\rho-1|\le\delta$, $0\le D\le\delta$, $1\le c\le1+\delta'$, where $\delta'=\delta$ or $\delta'=c_2-1$; the proof of Proposition~\ref{prop:near} does not change for such a box. The condition on the second derivative is replaced by the statement for which it is used in that proof, namely $\Phi_0(\rho,0,c)<0$ for $(\rho,c)\ne(1,1)$.
```

### 24. 5.6, (P'), A1 1, A2 m1

old:
```
is negative definite for every $\rho$ in a neighbourhood of $1$.
```
new:
```
is negative definite if $|\rho-1|\le\delta$.
```

### 25. 5.6, parameters, A1 2, A2 m2

old:
```
by exact division by $(x-\xi)^2(R_0-x)$.
```
new:
```
by exact division by $(x-\xi)^2(R_1-x)$.
```

### 26. Remark 5.4, A2 m3

old:
```
only if the interval $[r,R]$ is about half as long as the one that is given by \eqref{eq:apriori}.
```
new:
```
only if the interval $[r,R]$ is less than half as long as the one that is given by \eqref{eq:apriori}.
```

### 27. references, A2 m9

old:
```
\bibitem[BP56]{BP56} H.~Busemann
```
new:
```
\bibitem[ARSY25]{ARSY25} M.~A.~Alfonseca, D.~Ryabogin, A.~Stancu and V.~Yaskin, \emph{Characterizations of balls and ellipsoids by infinitesimal homothetic conditions}, Acta Math. Sci. Ser. B (Engl. Ed.) \textbf{45} (2025), no.~1, 280--290, \href{https://doi.org/10.1007/s10473-025-0122-x}{doi:10.1007/s10473-025-0122-x}.

\bibitem[BP56]{BP56} H.~Busemann
```

### 28. references, credit V

old:
```
\bibitem[Sch14]{Sch14} R.~Schneider, \emph{Convex Bodies: The Brunn--Minkowski Theory}, second expanded edition, Encyclopedia Math. Appl. \textbf{151}, Cambridge Univ. Press, Cambridge, 2014, \href{https://doi.org/10.1017/CBO9781139003858}{doi:10.1017/CBO9781139003858}.
```
new:
```
\bibitem[Sch14]{Sch14} R.~Schneider, \emph{Convex Bodies: The Brunn--Minkowski Theory}, second expanded edition, Encyclopedia Math. Appl. \textbf{151}, Cambridge Univ. Press, Cambridge, 2014, \href{https://doi.org/10.1017/CBO9781139003858}{doi:10.1017/CBO9781139003858}.

\bibitem[Vaz1]{Vaz1} A.~V\'azquez, \emph{The fifth Busemann--Petty problem in sufficiently large dimension}, unrefereed public text, 14~December 2026, repository \url{https://github.com/aadrianvv/kiwi-math-slopdrop}, \href{https://github.com/aadrianvv/kiwi-math-slopdrop/blob/b856d444f63c80e6bfdd53bf218a2c0fa814e78d/research/busemann-petty-fifth/HIGH.md}{commit b856d444f}.

\bibitem[Vaz2]{Vaz2} A.~V\'azquez, \emph{The fifth Busemann--Petty problem for two orthogonal blocks} and \emph{The fifth Busemann--Petty problem with many orthogonal blocks}, unrefereed public texts, 14~December 2026, same repository, \href{https://github.com/aadrianvv/kiwi-math-slopdrop/blob/d39f729cd70b771c36449b9f4e0cc835c5d0fbb6/research/busemann-petty-fifth-two-blocks/PROOF.md}{commit d39f729cd} and \href{https://github.com/aadrianvv/kiwi-math-slopdrop/blob/d24e990543aa0d107d8629f7b95373f836561aa6/research/busemann-petty-fifth-two-blocks/MANY-BLOCKS.md}{commit d24e99054}.

\bibitem[Vaz3]{Vaz3} A.~V\'azquez, \emph{The eighth Busemann--Petty problem in sufficiently large dimension}, unrefereed public text, 14~December 2026, same repository, \href{https://github.com/aadrianvv/kiwi-math-slopdrop/blob/1c738215a398a22b2143d136022be0b91ca1c473/research/busemann-petty-eighth/HIGH.md}{commit 1c738215a}.
```

### 29. preamble, comment, n = 13

old:
```
in Tables 1 and 2, and in the first sentences on large n in Remark 5.4.
```
new:
```
in Tables 1 and 2, and in the sentences on n = 13 and on large n in Section 1.5 and Remark 5.4.
```

### 30. preamble, n = 13

old:
```
\newcommand{\nextdim}{13}
```
new:
```
\newcommand{\nextdim}{14}
```

### 31. 1.5, n = 13

old:
```
Problem~5 is open for $n=3$, for $n=4$, and for $\nextdim\le n<n_0$,
```
new:
```
For $n=13$ the answer to Problem~5 is positive as well \cite{N112}; the proof, which is also computer-assisted, uses the method of this paper and further inequalities. Problem~5 is open for $n=3$, for $n=4$, and for $\nextdim\le n<n_0$,
```

### 32. Remark 5.4, n = 13

old:
```
All this is numerical evidence for a failure of the method. It says nothing about bodies with \eqref{P5}.
```
new:
```
All this is numerical evidence for a failure of the method in its present form; for $n=13$ further inequalities are sufficient \cite{N112}. The experiments say nothing about bodies with \eqref{P5}.
```

## 29 December 2026, 18:40 PT: the repository of the texts of A. Vázquez is no longer public

The words "(no longer public on 29 December 2026)" were added to the entries [Vaz1], [Vaz2], [Vaz3] of the bibliography. No theorem, proof or number of a statement changed, and the new words were not read by the paper auditors. `main.tex` md5 `0b794615e55d0edbb201aadca453751c`, `main.pdf` md5 `15ca76e589ed0b3e5a755c27126537a2`, 12 pages. Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no errors, no undefined references, no overfull boxes. The text before: `main.tex` md5 `bfbeb94ab146b7a8e9baf81328be0963`, `main.pdf` md5 `4b27962c33fe590fc48a6ca0c5a7226a`.
