Curated by Paata Ivanisvili

# Paper audit 1: exact changes

File: `main.tex`, md5 2afef38f39a6989bc49d7f5c14811037 (30 pages). Every old text occurs exactly once in this file. All changes were applied together to a copy and compiled three times. The same changes as a patch: `fixes.diff` (`patch -p1` in the folder of the paper).

All changes are MINOR. F6 and F7 correct sentences that are false in a boundary case, without consequences for the proof. F1-F3 and F8-F13 close small gaps in the text; the assertions there are true. F4 and F5 are wording. O1 and O2 at the end are optional and are not contained in `fixes.diff`.

## F1

Section 1.4. The walk argument of the sentence before gives $(3^d)^{2v}$, not $(\mathrm e3^d)^v$; the constant is used in (6.2) and in the proof of Lemma 10.2.

Old:

```latex
In the same way there are at most $(\mathrm e3^d)^v$ $*$-connected sets of $v$ sites that contain a given site.
```

New:

```latex
There are at most $(\mathrm e3^d)^v$ $*$-connected sets of $v$ sites that contain a given site; this is the usual bound $(\mathrm ek)^v$ for the number of the connected sets of $v$ vertices that contain a given vertex of a graph with degrees at most $k$.
```

## F2

Section 6.4. The choice of W must be fixed, otherwise "L-regular" is not a property of w.

Old:

```latex
We choose a cube $W=W_L(w)$ of blocks with $n^d$ elements,
```

New:

```latex
By a fixed rule we choose a cube $W=W_L(w)$ of blocks with $n^d$ elements,
```

## F3

Section 6.4. The blocks form a fixed lattice, so the law of the configuration seen from w depends on the position of w modulo L. The limits are uniform; this is used in Section 10.

Old:

```latex
We say that $w$ is \emph{$L$-regular} if $\abs\cU\le2\eps_Ln^d$. This depends only on the sites in $w$.
```

New:

```latex
We say that $w$ is \emph{$L$-regular} if $\abs\cU\le2\eps_Ln^d$. This depends only on the sites in $w$. The law of $\cU$ can depend on the position of $w$ relative to the lattice $L\Z^d$, but the estimates below do not depend on it. So all limits for $m\to\infty$ in this section are uniform for all $m$-boxes.
```

## F4

Section 7.1, wording.

Old:

```latex
A piece $D$ has neighbours in exactly one site of $\cB$, which we denote by $u(D)$. Indeed, if it had neighbours in two sites of $\cB$, then
```

New:

```latex
Exactly one site of $\cB$ has a neighbour in a given piece $D$, and we denote it by $u(D)$. Indeed, if two sites of $\cB$ had neighbours in $D$, then
```

## F5

Proof of Lemma 7.2. If both sites u_i, u_j lie in J_1, then both paths consist of one site.

Old:

```latex
that have no other sites in $J_1$; one of these paths can consist of one site.
```

New:

```latex
that have no other sites in $J_1$; each of these paths can consist of one site.
```

## F6

Proof of Lemma 7.2. A landing site y belongs to V(r), which is a subset of Q and not of the cube b^*; a live piece next to the boundary of b^* can have its neighbour y outside of b^*. The exchange works in Q.

Old:

```latex
Together we get an open path in $\bb$ from $y_i$ to $y_j$ with more than $\Lambda$ sites between its ends, and all these sites belong to $E$.
```

New:

```latex
Together we get an open path in $Q$ from $y_i$ to $y_j$ with more than $\Lambda$ sites between its ends, and all these sites belong to $E\subset\bb$. (The sites $y_i$ and $y_j$ themselves can lie outside of $\bb$.)
```

## F7

Proof of Lemma 7.3. Same reason: y_u can lie outside of b^*, and then it does not belong to H. Only the part of the path up to w_u, or a path inside of B(v,rho'), is used.

Old:

```latex
All sites of $\lambda_u$ belong to $\cH$.
```

New:

```latex
All sites of $\lambda_u$ in $\bb$ belong to $\cH$; only $y_u$ can lie outside of $\bb$, and then $\lambda_u$ meets $\partial B(v,\varrho'+1)$ before $y_u$.
```

## F8

Proof of Lemma 7.3(2). The letter Delta is defined twice; the inequality (7.3) is needed for the second meaning.

Old:

```latex
that are joined with $X_{\varrho'}$ in $\cH\cap B(v,\varrho'+1)$ belong to $X_{\varrho'+1}\setminus X_{\varrho'}$.
```

New:

```latex
that are joined with $X_{\varrho'}$ in $\cH\cap B(v,\varrho'+1)$ belong to $X_{\varrho'+1}\setminus X_{\varrho'}$, so \eqref{e:three} is true for $X=X_{\varrho'}$ also with this number $\varDelta$.
```

## F9

Proof of Lemma 8.1, Step 3. The levels are needed as well.

Old:

```latex
They lie in $P$, because $D$ does not meet $S(P)$.
```

New:

```latex
They lie in $P$, because $D$ does not meet $S(P)$ and their levels lie between $t_2-1\ge\frac h2$ and $t_3+1\le2h-2$.
```

## F10

Lemma 10.1. Uniformity, see F3.

Old:

```latex
The probability that a position is regular tends to $1$ as $\ell\to\infty$, if the numbers before $\ell$ are fixed.
```

New:

```latex
The probability that a position $v$ is regular tends to $1$ as $\ell\to\infty$, uniformly in $v$, if the numbers before $\ell$ are fixed.
```

## F11

Proof of Lemma 10.2. The probability can depend on the position, see F3.

Old:

```latex
Let $\epsilon$ be the probability that a position is not regular.
```

New:

```latex
Let $\epsilon$ be the supremum over all positions $v$ of the probability that $v$ is not regular. By Lemma~\ref{l:regpos} it is as small as we want if $\ell$ is large.
```

## F12

Proof of Lemma 10.2, (T2). The printed bound is true, but the lemma in the cited paper (p. 616) states only that the probability is positive. Its proof (formula (5) there, pp. 616-617) contains the bound for the conditional probabilities that is needed; with $\epsilon$ in place of $1/(4d)$ the same induction gives $2\epsilon$. The new text gives this induction and the pages.

Old:

```latex
By the local lemma of Lov\'asz \cite{EL} all these positions are regular with a probability of at least $(1-2\epsilon)^{I+1}$, if $4n_0\epsilon\le1$.
```

New:

```latex
If $4n_0\epsilon\le1$, then all these positions are regular with a probability of at least $(1-2\epsilon)^{I+1}$. This follows from the proof of the local lemma of Lov\'asz \cite[pp.~616--617]{EL}: if $j\notin J\subset\{0,\dots,I\}$, then the conditional probability that $v_j$ is not regular, given that $v_i$ is regular for all $i\in J$, is at most $2\epsilon$. To see this by induction on $\abs J$, let $J_1$ be the set of the $i\in J$ with $w_{v_i}\cap w_{v_j}\ne\emptyset$. Given that $v_i$ is regular for all $i\in J\setminus J_1$, the probability that $v_j$ is not regular is at most $\epsilon$, and the probability that $v_i$ is regular for all $i\in J_1$ is at least $1-2n_0\epsilon\ge\frac12$.
```

## F13

Section 10.4, Step 2. The last sentence of the step uses the stronger bound for the same cluster.

Old:

```latex
By (D2) there is an open cluster $\cG$ in $w[q]$ with at least $\frac\theta2\abs{w[q]}$ sites.
```

New:

```latex
By (D2) there is an open cluster $\cG$ in $w[q]$ with at least $(\theta-2^{-i_0})\abs{w[q]}\ge\frac\theta2\abs{w[q]}$ sites.
```

# Optional clarifications

## O1

Proof of Lemma 6.11, "Y_- and Y_+ belong to different components". The case q = 0 (no block of the path between Y_- and Y_+) should be excluded in words.

Old:

```latex
So all levels on $b_{z^1}^+$ are smaller than $t$, and in the same way all levels on $b_{z^q}^+$ are larger than $t'$.
```

New:

```latex
So all levels on $b_{z^1}^+$ are smaller than $t$; in particular $q\ge1$. In the same way all levels on $b_{z^q}^+$ are larger than $t'$.
```

## O2

Proof of Lemma 8.1, kind (I). If k' = k+1, then there is no piece D. The new text is the wording that the proof of Lemma 8.2 already has.

Old:

```latex
There is $k'>k$ such that $y=x_{k'}\in V(r)$ and $x_{k+1},\dots,x_{k'-1}\in D$.
```

New:

```latex
There is $k'>k$ such that $y=x_{k'}\in V(r)$, and the sites $x_{k+1},\dots,x_{k'-1}$, if there are any, belong to a live piece $D$ with $u(D)=u$.
```
