Curated by Paata Ivanisvili

# Revisions of `paper/zygmund-union-three-sums/main.tex`

## Version 1.1 (30 December 2026, 05:16 PT), after the two paper audits

Start: version 1.0, md5 3c9b2269838e621ed5b0c1abb1c8dc8c. Both audits: ACCEPT WITH FIXES, no gap in any proof. All numbers of version 1.0 are unchanged; new are Lemma 4.2, Corollary 4.3 and the subsection 4.3.

**The strengthening O1 (Lemma 4.2, Corollary 4.3) is included.** One of the two spectra may be any union of boundedly many sets with bounded Sidon constant (harmonic analysis), not only a lacunary sequence. The proof is complete and short (25 lines): the decomposition is Bourgain's (1983, Prop. 3.1, 3.2), extended from the coefficients −1, 0, 1 to coefficients up to h; the rest is Theorem 1.1. *Who read it:* it was found by paper auditor 1, who is also the merger; auditor 2 did not see it. One further independent reader (a fresh reader who saw only the page with the statement and proof) derived it again: correct, five points of wording, all applied. Rudin's inequality with the constant S·q^{1/2} is quoted from [Ru, Theorem 3.1] as in [Iv3, Lemma 6.1].

**Explicit constants for J = 2** (end of Section 4.2): from audit 2, O1; derived again by the merger. The explicit function F of that item is not included, because its last step was checked in outline only.

This is the complete list of the changes, with the literal texts (line numbers of version 1.0). N, C, O: audit 1; A2: audit 2.

### 1. Line 9 (O1)

Old:
```latex
\newtheorem{proposition}[theorem]{Proposition}

```
New:
```latex
\newtheorem{proposition}[theorem]{Proposition}
\newtheorem{corollary}[theorem]{Corollary}

```

### 2. Line 39 (O1, O2 (audit 1))

Old:
```latex
For example, one of the two sets can be any lacunary sequence.
```
New:
```latex
For example, one of the two sets can be any lacunary sequence, or any set with a bounded Sidon constant in the sense of harmonic analysis.
```

### 3. Line 49 (A2-2)

Old:
```latex
In \cite[\S3.4]{N93} he writes that it remains unclear whether there is such a bound if $\Lambda=\Lambda_1\cup\Lambda_2$ is a union of two sets of this kind.
```
New:
```latex
In \cite[\S3.4, after Corollary~3.7]{N93} he writes that it remains unclear ``whether the estimate of the constant $C(E,\Lambda)$ depending only on the measure of $E$ is possible if $\Lambda$ is a union of two spectra, each of them satisfying (3.1)'', that is, if $\Lambda=\Lambda_1\cup\Lambda_2$ with $\Lambda_1,\Lambda_2\in\cZ_R$ for some $R$.
```

### 4. Line 49 (C3)

Old:
```latex
This is known if $\mu(E)>\frac12$ \cite{L2}.
```
New:
```latex
This is known if $\mu(E)>\frac12$ \cite[Theorem~1]{L2}.
```

### 5. Line 62 (A2-O5)

Old:
```latex
Positive integers $a_1<a_2<\cdots$ with $a_{k+1}>3a_k$ form a $B_3$-set
```
New:
```latex
Positive integers $a_1<a_2<\cdots$ with $a_{k+1}\ge3a_k$ form a $B_3$-set
```

### 6. Line 62 (O1)

Old:
```latex
For $R=1$ this case was left open in \cite[Section~1.8]{L2}.
```
New:
```latex
For $R=1$ this case was left open in \cite[Section~1.8]{L2}. More generally, one of the two sets can be any set with a bounded Sidon constant in the sense of harmonic analysis (Corollary~\ref{cor:sidon}).
```

### 7. Line 62 (A2-O1)

Old:
```latex
The proof gives no explicit function $F_{J,R}$.
```
New:
```latex
The general proof gives no explicit function $F_{J,R}$; for $J=2$ see the end of Section~\ref{ss:direct}.
```

### 8. Line 73 (N1, A2-1)

Old:
```latex
\item[(i)] $C(E,\Lambda_1\cup\Lambda_2)$ is bounded for all $\Lambda_1,\Lambda_2\in\cZ_R$ and all $E$ with $\mu(E)\ge\frac12$.
```
New:
```latex
\item[(i)] There is a common bound for the numbers $C(E,\Lambda_1\cup\Lambda_2)$ with $\Lambda_1,\Lambda_2\in\cZ_R$ and $\mu(E)\ge\frac12$.
```

### 9. Line 74 (N1, A2-1)

Old:
```latex
\item[(ii)] There is $m_0<\frac12$ such that $C(E,\Lambda_1\cup\Lambda_2)$ is bounded for all $\Lambda_1,\Lambda_2\in\cZ_R$ and all $E$ with $\mu(E)\ge m_0$.
```
New:
```latex
\item[(ii)] There are $m_0<\frac12$ and a common bound for the numbers $C(E,\Lambda_1\cup\Lambda_2)$ with $\Lambda_1,\Lambda_2\in\cZ_R$ and $\mu(E)\ge m_0$.
```

### 10. Line 97 (O3, A2-O3)

Old:
```latex
For $n=0$ the theorem is known \cite[Theorem~1.1]{L4}.
```
New:
```latex
For $n=0$ the theorem is known \cite[Corollary~1.2(a)]{L4} (take $D=0$ and $\max\{R,T\}$ in place of $R$ there).
```

### 11. Line 100 (C1)

Old:
```latex
for all $\Lambda$ in Theorem~\ref{thm:main}, because a union of finitely many sets from $\cZ_R$ is a $\Lambda(4)$-set; this is a theorem of Mikheev \cite{Mi}.
```
New:
```latex
for all $\Lambda$ in Theorem~\ref{thm:main}, by a theorem of Mikheev \cite{Mi} on $\Lambda(p)$-sets, $p>2$; indeed, a union of finitely many sets from $\cZ_R$ is a $\Lambda(4)$-set.
```

### 12. Line 100 (A2-O2)

Old:
```latex
We use it in the form of \cite[Lemma~2.1]{L6} and \cite[Lemma~2.2]{L4}.
```
New:
```latex
We use it in the form of \cite[Lemma~2.2]{L4}.
```

### 13. Line 184 (A2-O4)

Old:
```latex
for which $p_i:=b_i+k_i$ and $q_i:=b_{i+1}+k_i$ belong to $A$. We have
```
New:
```latex
for which $p_i:=b_i+k_i$ and $q_i:=b_{i+1}+k_i$ belong to $A$. We call such a system $(b_i,k_i)$ a \emph{hexagon}. We have
```

### 14. Line 216 (A2-O1)

Old:
```latex
\subsection{A direct proof for two sets}

```
New:
```latex
\subsection{A direct proof for two sets}\label{ss:direct}

```

### 15. Line 240 (A2-O1; O1)

Old:
```latex
\section{There are no large grids}\label{s:second}
```
New:
```latex
\emph{Explicit constants for $J=2$.} The second proof is effective. There are absolute constants $c,C>0$ such that \eqref{eq:many} holds with $N=\lceil CR^3m^{-16}\rceil$ and $\eps=cR^{-2}m^{16}$ for all finite disjoint $A,B$ as above and all $E$ with $\mu(E)\ge m$. Indeed, suppose that $\int_E\br\,d\mu\le\eps$. By Lemma~\ref{lem:mass} all $s_k$ are smaller than $\tau=\pi\bigl(c^{1/2}+(2/C)^{1/2}\bigr)m^6/R$. So $S_\tau$ is empty, and \eqref{eq:few} gives
\[
\|g\|^2\le m^2\Bigl[\bigl(\pi c^{1/2}+\pi(2/C)^{1/2}+2/C\bigr)^{1/3}+\frac1C\Bigr]\le\frac{m^2}{64}
\]
if $c$ is small and $C$ is large. Then \eqref{eq:large} gives $\int_E\br\,d\mu\ge m-2C^{-1/2}m-\frac m4\ge\frac m2>\eps$, a contradiction. With the explicit form of Nazarov's reduction in \cite[Section~2.3]{L2} one can compute a function $F_{2,R}$; we do not do this.

\subsection{Sidon sets}\label{ss:sidon}
The \emph{Sidon constant} of a set $\Lambda\subset\Z$ is the least $S$ with $\sum_\lambda|\hat f(\lambda)|\le S\|f\|_\infty$ for all trigonometric polynomials $f$ with $\spec f\subset\Lambda$; sets with a finite Sidon constant are the Sidon sets of harmonic analysis. Lacunary sequences are examples. The next lemma is due to Bourgain \cite[Propositions~3.1 and~3.2]{B83} for relations with the coefficients $-1,0,1$. We need larger coefficients; the proof is his, with the counting step as in \cite[Lemma~6.2]{L3}.

\begin{lemma}\label{lem:sidon}
For all $h\ge2$ and $S\ge1$ there is $K=K(h,S)$ such that every finite set $\Lambda\subset\Z\setminus\{0\}$ with Sidon constant at most $S$ is a union of $K$ $B_h$-sets.
\end{lemma}
\begin{proof}
For finite $A\subset\Z$ and $\ell\in\N$ let $\Sigma_\ell(A)$ be the set of all sums $\sum_{\alpha\in A}\xi_\alpha\alpha$ with $\xi_\alpha\in\Z$ and $\sum_\alpha|\xi_\alpha|\le\ell$.

\emph{Counting.} Let $A\ne\emptyset$, $n=\#A$ and $j\in\N$. We claim that at most $8c_\ell^2S^2n$ elements $v\in\Lambda$ satisfy $jv\in\Sigma_\ell(A)$, where $c_\ell=13\ell$. Let $N$ be their number and $f$ the sum of the characters $e_{jv}$ over these $v$. Let $U$ be the set of all $x$ with $|e_\alpha(x)-1|\le\frac1{2\ell}$ for all $\alpha\in A$. On $U$ we have $|e_{jv}-1|\le\frac12$, so $|f|\ge\frac N2$. Divide the unit circle into $c_\ell$ arcs of equal length; they are shorter than $\frac1{2\ell}$. By the pigeonhole principle there is a set $U'$ with $\mu(U')\ge c_\ell^{-n}$ on which every $e_\alpha$, $\alpha\in A$, has its values in one of these arcs, which may depend on $\alpha$. If $x_0\in U'$, then $U'-x_0\subset U$; so $\mu(U)\ge c_\ell^{-n}$. Let $q\in\{n,n+1\}$ be even. The map $x\mapsto jx$ preserves $\mu$. So Rudin's inequality $\|g\|_{L^q}\le Sq^{1/2}\|g\|$, $\spec g\subset\Lambda$ \cite{Ru}, gives $\frac N2c_\ell^{-1}\le\|f\|_{L^q}\le S(2n)^{1/2}N^{1/2}$, that is, $N\le8c_\ell^2S^2n$.

\emph{Decomposition.} Let $\ell=2h-1$, $C=8hc_\ell^2S^2$, $\vartheta=\frac1{4C}$ and $K=\lceil\vartheta^{-\ell}\rceil$. Suppose that $\Lambda$ is not a union of $K$ $B_h$-sets, and let $\Lambda_0\subset\Lambda$ have the least number of elements among the subsets with this property. Let $v\in\Lambda_0$. Then $\Lambda_0\setminus\{v\}$ is a union of disjoint $B_h$-sets $B_1,\dots,B_K$, some of which may be empty. Since $B_s\cup\{v\}$ is not a $B_h$-set, there are two different families of $h$ elements of this set with the same sum. We cancel common elements and get two nonempty families $P,Q$ without common elements, with the same number $p\le h$ of elements and the same sum. One of them contains $v$; otherwise we could add $h-p$ copies of an element of $P$ to both, and $B_s$ would not be a $B_h$-set. If $v$ occurs $j$ times, then $jv\in\Sigma_\ell(X_s)$ for a set $X_s\subset B_s$ with at most $2p-j\le\ell$ elements, and $1\le j\le h$. Now let $A$ be a random subset of $\Lambda_0$ that contains every element with probability $\vartheta$, independently of the others. The sets $X_1,\dots,X_K$ are disjoint. So the probability that $A$ contains none of them is at most $(1-\vartheta^\ell)^K\le e^{-1}$. Hence the expected number of the $v\in\Lambda_0$ with $jv\in\Sigma_\ell(A)$ for some $1\le j\le h$ is at least $(1-e^{-1})\#\Lambda_0$. By the first part it is at most $C\vartheta\,\#\Lambda_0=\frac14\#\Lambda_0$; note that no $v$ is counted if $A=\emptyset$, since $0\notin\Lambda_0$. This is a contradiction.
\end{proof}

\begin{corollary}\label{cor:sidon}
For all $k,R\in\N$ and $S\ge1$ there is a function $F\colon(0,1]\to[1,\infty)$ with $C(E,\Lambda_1\cup\Lambda_2)\le F(\mu(E))$ for all $E$ of positive measure, all unions $\Lambda_1$ of $k$ sets with Sidon constants at most $S$, and all $\Lambda_2\in\cZ_R$.
\end{corollary}
\begin{proof}
By \cite[Lemma~2.1(a)]{L4} it is enough to consider finite sets, because both hypotheses pass to subsets. By Lemma~\ref{lem:sidon} with $h=3$ the set $\Lambda_1$ is a union of $k(K+1)$ $B_3$-sets, some of which may be $\{0\}$ or empty. So the claim follows from Theorem~\ref{thm:main} with $J=k(K+1)+1$.
\end{proof}

If $\Lambda_2$, too, is a union of $k$ sets with Sidon constants at most $S$, this is contained in \cite[Theorem~1.1]{L3}, which has a different proof.

\section{There are no large grids}\label{s:second}
```

### 16. Line 290 (N3)

Old:
```latex
For $\Lambda_1=\{-22,-12,-4,0,2,28\}\in\cZ_1$ and $\Lambda_2=\Lambda_1+1$ a computer search found $\alpha,\beta,w$ with $\|\alpha-w\beta\|<0.18$; this is numerical evidence only.
```
New:
```latex
We have $c(1)<0.18$: let $\Lambda_1=\{-22,-12,-4,0,2,28\}\in\cZ_1$ and $\Lambda_2=\Lambda_1+1$, and let $\alpha$ and $\beta$ be the normalized polynomials with the coefficients proportional to $-35,60,141,440,884,-30$ and to $-25,47,117,879,459,-26$, in this order. Then $\int|\re\alpha\overline\beta|\,d\mu>0.984$, so $\|\alpha-w\beta\|^2=2-2\int|\re\alpha\overline\beta|\,d\mu<0.18^2$ if $w$ is the sign of $\re\alpha\overline\beta$. (The integral was computed numerically, with an explicit bound for the error; the coefficients come from a computer search.)
```

### 17. Line 300 (C2)

Old:
```latex
proved the statement for $\Lambda(p)$-sets, $p>2$, on all compact abelian groups,
```
New:
```latex
proved the statement for uniformizable $\Lambda(2)$-sets, which include all $\Lambda(p)$-sets with $p>2$, on all compact abelian groups,
```

### 18. Line 399 (N2, A2-3)

Old:
```latex
The question of Nazarov remains open for two sets from $\cZ_R$ if none of them is a union of a bounded number of $B_3$-sets and the measure of $E$ is at most $\frac12$.
```
New:
```latex
The question of Nazarov remains open for general pairs of sets from $\cZ_R$ and $\mu(E)\le\frac12$. By Theorem~\ref{thm:main} we may assume that neither of the two sets is a union of a bounded number of $B_3$-sets. For such pairs bounds are known only under further hypotheses, as in \cite{L4,L5,L6} and in Theorem~\ref{thm:classes}.
```

### 19. Line 417 (O1 (new reference))

Old:
```latex
\bibitem[Fr]{Fr}
```
New:
```latex
\bibitem[Bo]{B83}
J.~Bourgain, \emph{Propri\'et\'es de d\'ecomposition pour les ensembles de Sidon}, Bull. Soc. Math. France \textbf{111} (1983), no.~4, 421--428.

\bibitem[Fr]{Fr}
```

### 20. Line 426 (O1 (new reference))

Old:
```latex
\bibitem[Iv4]{L4}
```
New:
```latex
\bibitem[Iv3]{L3}
Curated by Paata Ivanisvili, \emph{A uniform Zygmund theorem for Sidon sets}, companion preprint, 2026.

\bibitem[Iv4]{L4}
```

### 21. Line 441 (O1 (new reference))

Old:
```latex
\bibitem[SL]{SL}
```
New:
```latex
\bibitem[Ru]{Ru}
W.~Rudin, \emph{Trigonometric series with gaps}, J. Math. Mech. \textbf{9} (1960), no.~2, 203--227.

\bibitem[SL]{SL}
```

## Version 1.0 (30 December 2026, 03:31 PT)

First version, commit 7c2b267d2. Sources: `targets/union-two-spectra-6/`.
