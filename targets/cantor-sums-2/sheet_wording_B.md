Curated by Paata Ivanisvili

# Prepared text for the sheet N190: Theorem C (not yet checked by a second reader)

**Not to be used before Theorem C of `audit_hostile_A.md`, Section 6, has been confirmed by another reader** (statements alone: `blind_statements_B.md`). The text was test-built on a copy of the sheet of 22 December 2026, 00:39 PT: 9 pages, no overfull line, no undefined reference. If a check changes a statement, this text must be changed first.

## 1. Head of the sheet ("Our progress")
Replace the text from "while for other Pisot pairs a known theorem shows" to "(computer-assisted, exact arithmetic)." by
```latex
while for infinitely many
other pairs, for which Newhouse's thickness condition fails, $C_a+\lambda C_b$ contains an interval for every $\lambda\neq0$ (computer-assisted, exact arithmetic);
if the thickness condition holds, the latter is known. For part (a) there are only explicit examples, of a kind that is known from a theorem of Pourbarat: the
pair $a=0.2826$, $b=0.3755$ with $C_a+C_b\supset[0.0002,1.9998]$, and all pairs in an explicit square of side $10^{-3}$.
```

## 2. Section A, after "Credit and novelty"
```latex
\smallskip\noindent\emph{Explicit open sets of pairs.} Let
\begin{gather*}
Q_1=[0.2808,0.2818]\times[0.3769,0.3779],\qquad Q_2=[0.28077,0.28079]\times[0.37608,0.37610],\\
Q_3=[0.282565,0.282605]\times[0.37549,0.37552].
\end{gather*}
\emph{Every pair $(a,b)\in Q_1\cup Q_2\cup Q_3$ lies below the thickness line and satisfies $d_a+d_b>1$ and $C_a+C_b\supset[0.001,1.999]$, and $C_a+\lambda C_b$
contains a non-degenerate interval for every $\lambda\neq0$.} The proof is that of Theorem~A. The rectangles are divided into $413$ rectangles, and for each of
these there is one set $\mathcal R$ for which the check holds for all pairs $(a,b)$ of the small rectangle at once. The rectangle $Q_3$ contains the pair of Theorem~A
and Pourbarat's pair $(a_0,b_0)$; so it is an explicit neighbourhood of $(a_0,b_0)$ with the property of $U$. A second proof, with sets of cells instead of slabs, was
checked by another program.
```

## 3. Theorem B, new item after (ii)
```latex
\item[(iii)] Let $\theta=\frac{3+\sqrt{17}}2$, let $\rho=2.6589\ldots$ be the real root of $x^3-2x^2-x-2$, and for $n\ge6$ let $\theta_n$ be the largest root of
$x^n(x^2-3x-2)+1$. Let $1/b=\rho$, and let $1/a$ be $\theta$ or one of the numbers $\theta_n$. Then $1/a$ and $1/b$ are Pisot numbers, $\log b/\log a\notin\mathbb Q$,
$d_a+d_b>1$ and $(\frac1a-2)(\frac1b-2)>1$, but $C_a+\lambda C_b$ contains a non-degenerate interval for every $\lambda\neq0$.
```

## 4. After the proof of (i)
```latex
\smallskip\noindent\emph{Proof of} (iii). All these pairs $(a,b)$ belong to the rectangle $Q_2$ of part~A. It remains to check the arithmetic. The other root of
$x^2-3x-2$ is $\frac{3-\sqrt{17}}2=-0.56\ldots$. The polynomial $x^3-2x^2-x-2$ has only one real root, and the other two have modulus $\sqrt{2/\rho}<1$. For $|z|=1$ we have
$|z^2-3z-2|\ge2>1$; so by Rouch\'e's theorem $P_n=z^n(z^2-3z-2)+1$ has exactly one zero with $|z|\ge1$, namely $\theta_n$. As $P_n(0)=1$, a factor of $P_n$ with integer
coefficients cannot have all its zeros in $|z|<1$. So $P_n$ is irreducible, and $\theta_n$ is a Pisot number of degree $n+2$. Moreover $P_n(\theta)=1>0$ and
$P_n(1/0.28079)<0$ for $n\ge6$, hence $0.28077<1/\theta<1/\theta_n<0.28079$. If $\eta$ is a Pisot number and $k\ge1$, then $\eta^k$ has the same degree as $\eta$,
because no other conjugate of $\eta$ has the modulus $\eta$. The numbers $\theta$, $\rho$ and $\theta_n$, $n\ge6$, have the degrees $2$, $3$ and $n+2\ge8$; so no power of $\rho$
is a power of $\theta$ or of $\theta_n$. \hfill$\square$
```

## 5. Small changes
| Old | New |
|---|---|
| `Theorem~A is an explicit example for part (a); it does not answer the general question in part. Theorem~B is a partial answer to part (b).` | `Theorem~A is an explicit example for part (a); it does not answer the general question in part. Theorem~B is a partial answer to part (b): both answers occur, also below the thickness line.` |
| `non-integers. In case (ii) the natural measure` | `non-integers, and by (iii) also for pairs below the thickness line. In the cases (ii) and (iii) the natural measure` |
| `\cite[Theorem~4.1]{NPS}, although its support is a finite union of intervals.` | `\cite[Theorem~4.1]{NPS}, although its support contains intervals.` |
| `the observation that both answers occur in (b).` | `the observation that both answers occur in (b). Part (iii) is new as far as we can tell; its method is that of \cite{MY} and \cite{Pou15}.` |
| `known only near Pourbarat's pair: in his open set $U$ and for the pair of Theorem~A.` | `known only near Pourbarat's pair: in his open set $U$ and in the rectangles $Q_1$, $Q_2$, $Q_3$ of part~A.` |
| `and no for the pairs in Theorem~B(ii). The remaining question is:` | `and no for the pairs in Theorem~B(ii) and (iii). The remaining question is:` |
| `For two integers this case does not occur,` | `By (iii) the answer is no for infinitely many of these pairs. For two integers this case does not occur,` |

## 6. Index entry (`our_status`)
After the sentence on Newhouse and Astels insert: "The answer to (b) is also negative for infinitely many pairs of Pisot numbers for which Newhouse's condition fails, for example 1/a = (3 + √17)/2 and 1/b = 2.6589… (root of x³ − 2x² − x − 2): C_a + λC_b contains an interval for every λ ≠ 0 (computer-assisted, exact arithmetic; new as far as we can tell)." In the sentence on part (a) add: "the same holds for all pairs (a, b) in [0.2808, 0.2818] × [0.3769, 0.3779]". `short_title`: "Sums C_a + λC_b of two Cantor sets: both answers occur for pairs of Pisot numbers 1/a, 1/b (measure zero for a dense set of λ, or an interval for every λ), also beyond Newhouse's thickness condition".
