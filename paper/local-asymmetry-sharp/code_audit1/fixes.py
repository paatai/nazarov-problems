# Curated by Paata Ivanisvili
# Audit 1: the replacements for main.tex (md5 49ae6c610f3512c3ea1f46b71236440a).
# Every old text must occur exactly once.  Usage: python3 fixes.py main.tex new.tex
import sys

FIX = []


def fix(tag, cls, why, old, new):
    FIX.append((tag, cls, why, old.strip('\n'), new.strip('\n')))


# ---------------------------------------------------------------- M1: the square of the logarithm
fix('M1a', 'MAJOR', 'abstract: $\\log^2$, all $\\lambda\\ge3$; Theorem E announced', r'''
uses a length--area argument. On discs of radius $R\ge\lambda^{-1/2}$, for large $\lambda$, the lower bound improves to $\frac b{\log\lambda}\bigl(1+\log\min(R\sqrt\lambda,\log\lambda)\bigr)$ with $b>0$ depending only on the metric.
''', r'''
uses a length--area argument. It gives a bound of the same logarithmic order for the real part $u$ of every nonconstant quasiregular map of the disc into the plane with $u(0)=0$, and hence for the nonconstant solutions of $\dv(A\nabla u)=0$ with $u(0)=0$ and bounded measurable coefficients, with a constant that depends only on the ellipticity. On discs of radius $R\ge\lambda^{-1/2}$ the lower bound for eigenfunctions improves to $\frac b{\log\lambda}\bigl(1+\log^2\min(R\sqrt\lambda,\log\lambda)\bigr)$ with $b>0$ depending only on the metric.
''')

fix('M1b', 'MAJOR', 'Theorem C', r'''
There are $\lambda_*\ge3$ and $b>0$, depending only on $g$, such that
\[
\ratio(f,D)\ge\frac b{\log\lambda}\Bigl(1+\log\min\bigl(R\sqrt\lambda,\ \log\lambda\bigr)\Bigr)
\]
for every $\lambda\ge\lambda_*$, every eigenfunction
''', r'''
There is $b>0$, depending only on $g$, such that
\[
\ratio(f,D)\ge\frac b{\log\lambda}\Bigl(1+\log^2\min\bigl(R\sqrt\lambda,\ \log\lambda\bigr)\Bigr)
\]
for every $\lambda\ge3$, every eigenfunction
''')

fix('M1c', 'MAJOR', 'Corollary D(i)', r'''
\limsup_{i\to\infty}r_i\sqrt{\lambda_i}\le e^{C/b} .
''', r'''
\limsup_{i\to\infty}r_i\sqrt{\lambda_i}\le e^{\sqrt{C/b}} .
''')

fix('M1d', 'MAJOR', 'Section 1.5: outline of the new proof', r'''
All doubling exponents are at most $C\sqrt\lambda$. So along a chain of $m$ steps the areas satisfy $\sum1/\sa\le C\log\lambda$, and at least half of the steps have $\sa\ge cm/\log\lambda$. This is better than Theorem~\ref{thm:A} by the factor $m$. Counting such steps in disjoint discs, on all scales between the wavelength and the smaller of $R$ and $(\log\lambda)^{1/3}\lambda^{-1/2}$, gives the logarithmic gain.
''', r'''
All doubling exponents are at most $C\sqrt\lambda$, where here and below $c$ and $C$ depend only on $g$. So along every chain the areas satisfy $\sum1/\sa\le C\log\lambda$.

We divide a disc of radius $\kappa\lambda^{-1/2}$ into about $\kappa^2$ cells of the size of the wavelength and draw an arrow from each cell to the cell in which its chain continues. This makes the cells a forest. Let $\mathsf n(Q)$ be the number of cells, $Q$ included, from which the cell $Q$ is reached along the arrows. Summing over all chains and using the Cauchy--Schwarz inequality we find that the areas in all cells have sum at least $c\bigl(\sum_Q\sqrt{\mathsf n(Q)}\bigr)^2/(\kappa^2\log\lambda)$ (Lemma~\ref{lem:duality}), and a geometric lemma shows that $\sum_Q\sqrt{\mathsf n(Q)}\ge c\,\kappa^2\log\kappa$ for every such forest (Lemma~\ref{lem:forest}). For $\kappa\le(\log\lambda)^{1/3}$ this gives the factor $\log^2\kappa$, and larger discs contain many disjoint discs with $\kappa=(\log\lambda)^{1/3}$.
''')

fix('M1e', 'MAJOR', 'Section 1.7: the lower bound on caps of radius $c/n$', r'''
lies between $b'(1+\log c)/\log\lambda_n$ and $C(1+c)/\log\lambda_n$
''', r'''
lies between $b'(1+\log^2c)/\log\lambda_n$ and $C(1+c)/\log\lambda_n$
''')

fix('M1f', 'MAJOR', 'threshold in (6.1)', r'''
\quad\lambda\ge\lambda_g,\quad(\log\lambda)^{1/3}\ge128,\quad
''', r'''
\quad\lambda\ge\lambda_g,\quad(\log\lambda)^{1/3}\ge64,\quad
''')

fix('M1l', 'MAJOR', 'Section 6.1: scope of the condition $\\lambda\\ge\\lambda_*$ (Theorem C is now stated for all $\\lambda\\ge3$)', r'''
In this section $f$ is an eigenfunction with eigenvalue $\lambda\ge\lambda_*$, and
''', r'''
In Sections~\ref{ss:growth}--\ref{ss:counting} $f$ is an eigenfunction with eigenvalue $\lambda\ge\lambda_*$, and
''')

OLD_BLOCK = r'''
We now iterate Lemma~\ref{lem:cells}(a).

\begin{lemma}[paths of cells]\label{lem:paths}
Let $\kappa\ge32$, $R=\kappa\lambda^{-1/2}<\inj(S)$ and $x\in S$, and suppose that $\sa_p\le\sa_*$ for every zero $p\in B(x,\frac R2)$ of $f$. Let $y\in B(x,\frac R4)$ and $N=\lfloor\frac\kappa4\rfloor-7$. There are cells $Q_0,\dots,Q_N$, all containing zeros of $f$, such that
\begin{enumerate}
\item[(i)] $d(p(Q_i),y)\le(6.5+i)\lambda^{-1/2}$ for $0\le i\le N$, and in particular $p(Q_i)\in B(x,\frac R2)$;
\item[(ii)] $Q_0,\dots,Q_N$ are pairwise distinct;
\item[(iii)] $\displaystyle\sum_{i=j}^{k-1}\frac{c_0}{4\sa_{Q_i}}\le\ell(Q_k)-\ell(Q_j)\le\ell_{\max}$ for $0\le j<k\le N$.
\end{enumerate}
\end{lemma}

\begin{proof}
By (F4) there is a zero of $f$ in $B(y,6\lambda^{-1/2})$. Let $Q_0$ be its cell. Since $\diam Q_0\le2\sigma=\frac12\lambda^{-1/2}$, (i) holds for $i=0$. Suppose that $i<N$ and that $Q_i$ has been defined and satisfies (i). Since $6.5+N<\frac\kappa4$, the point $p(Q_i)$ lies in $B(y,\frac R4)\subset B(x,\frac R2)$. Hence $\sa_{Q_i}\le\sa_*$, and we may put $Q_{i+1}=Q_i^+$. By Lemma~\ref{lem:cells}(a), (i) holds for $i+1$, and $\ell(Q_{i+1})-\ell(Q_i)\ge c_0/(4\sa_{Q_i})>0$. So the numbers $\ell(Q_i)$ increase strictly, which implies (ii), and (iii) follows by summation and \eqref{eq:lmax}.
\end{proof}

\subsection{The counting step}\label{ss:counting}

\begin{proposition}\label{prop:count}
There is $b_1=b_1(g)>0$ such that for $128\le\kappa\le(\log\lambda)^{1/3}$, $R=\kappa\lambda^{-1/2}$ and every $x\in S$
\[
\Area\bigl(\{f>0\}\cap B(x,R)\bigr)\ge b_1\frac{\log\kappa}{\log\lambda}R^2 .
\]
\end{proposition}

\begin{proof}
Note that $R<\inj(S)$ by \eqref{eq:lambda0}. Suppose first that $\sa_p>\sa_*$ for some zero $p\in B(x,\frac R2)$. Then $B(p,\sigma)\subset B(x,R)$, and by the proof of Lemma~\ref{lem:cells}(b) the area in question is at least
\[
\tfrac12\sigma^2\sa_*=\frac{\sa_*}{32\kappa^2}R^2\ge\frac{\sa_*}{32}(\log\lambda)^{-2/3}R^2\ge\frac{\sa_*}{32}\cdot\frac{\log\kappa}{\log\lambda}R^2 ,
\]
since $\log\kappa\le\kappa\le(\log\lambda)^{1/3}$.

Suppose now that $\sa_p\le\sa_*$ for every zero $p\in B(x,\frac R2)$. Let $16\le\rho\le\frac\kappa4$, let $y\in B(x,\frac R4)$, and let $Q_0,\dots,Q_N$ be the path of Lemma~\ref{lem:paths}. Put $n=\lfloor\rho\rfloor-7$. Then $n\le N$ and $n\ge\rho-8\ge\frac\rho2$, and by (i) the points $p(Q_0),\dots,p(Q_n)$ lie in $B(y,\rho\lambda^{-1/2})$. By (iii), $\sum_{i=0}^{n-1}\frac{c_0}{4\sa_{Q_i}}\le\ell_{\max}$. So fewer than $\frac n2$ of the indices $i<n$ satisfy $\sa_{Q_i}<\frac{c_0n}{8\ell_{\max}}$. We have shown:
\begin{equation}\label{eq:many}
\parbox{0.84\textwidth}{\emph{for every $y\in B(x,\frac R4)$, at least $\frac\rho4$ distinct cells $Q$ with $p(Q)\in B(y,\rho\lambda^{-1/2})$ satisfy the inequality $\sa_Q\ge c_0\rho/(16\,\ell_{\max})$.}}
\end{equation}

Let $y_1,\dots,y_J\in B(x,\frac R4)$ be a maximal set of points with pairwise distances at least $2\rho\lambda^{-1/2}$. The discs $B(y_j,\rho\lambda^{-1/2})$ are pairwise disjoint and contained in $B(x,\frac R2)$, and $J\ge c_g\kappa^2/\rho^2$ by (F3). Cells $Q$ whose points $p(Q)$ lie in different discs are different. Let $\cQ$ be the set of all cells $Q$ that contain a zero and have $p(Q)\in B(x,\frac R2)$. By \eqref{eq:many},
\[
\#\Bigl\{Q\in\cQ:\sa_Q\ge\frac{c_0\rho}{16\,\ell_{\max}}\Bigr\}\ge J\cdot\frac\rho4\ge c_g\frac{\kappa^2}\rho\qquad\Bigl(16\le\rho\le\frac\kappa4\Bigr) .
\]
Integrating the distribution function we obtain
\[
\sum_{Q\in\cQ}\sa_Q=\int_0^\infty\#\{Q\in\cQ:\sa_Q\ge\tau\}\,d\tau\ge\int_{16}^{\kappa/4}c_g\frac{\kappa^2}\rho\cdot\frac{c_0}{16\,\ell_{\max}}\,d\rho=c_g\frac{\kappa^2}{\ell_{\max}}\log\frac\kappa{64}\ge c_g\frac{\kappa^2\log\kappa}{\log\lambda} ,
\]
since $\log\frac\kappa{64}\ge\frac17\log\kappa$ for $\kappa\ge128$. The discs $B(p(Q),\sigma)$, $Q\in\cQ$, are contained in $B(x,\frac R2+\sigma)\subset B(x,R)$. As $\sigma^2\kappa^2=\frac1{16}R^2$, Lemma~\ref{lem:cells}(b) completes the proof.
\end{proof}
'''

NEW_BLOCK = r'''
\subsection{The forest of cells}\label{ss:forest}
Let $\kappa\ge64$, $R=\kappa\lambda^{-1/2}<\inj(S)$ and $x\in S$. Let $\cQ$ be the set of all cells $Q$ that contain a zero of $f$ and have $p(Q)\in B(x,\frac R2)$, and let $\cQ_{\mathrm{in}}$ be the set of all $Q\in\cQ$ with $p(Q)\in B(x,\frac R4)$. We need two counts.
\begin{enumerate}
\item[(N1)] \emph{For $y\in S$ and $\rho\ge1$ there are at most $C_g\rho^2$ cells $Q$ that contain a zero and have $p(Q)\in B(y,\rho\lambda^{-1/2})$.} Indeed, the discs $B(y_Q,\frac\sigma2)$ of these cells are pairwise disjoint and contained in $B(y,2\rho\lambda^{-1/2})$, and (F3) applies.
\item[(N2)] \emph{$\#\cQ_{\mathrm{in}}\ge c_g\kappa^2$.} Indeed, let $\{x_i\}$ be a maximal set of points of $B(x,\frac R8)$ with pairwise distances at least $14\lambda^{-1/2}$. By (F3) it has at least $c_g\kappa^2$ elements. By (F4) there is a zero of $f$ in $B(x_i,6\lambda^{-1/2})$. Its cell $Q$ satisfies $d(p(Q),x_i)<7\lambda^{-1/2}\le\frac R8$, because $\diam Q\le2\sigma=\frac12\lambda^{-1/2}$. So these cells belong to $\cQ_{\mathrm{in}}$, and they are pairwise different.
\end{enumerate}

\emph{In the rest of this subsection we assume that $\sa_Q\le\sa_*$ for every $Q\in\cQ$.} For every $Q\in\cQ$ we fix a cell $Q^+$ as in Lemma~\ref{lem:cells}(a). It contains a zero, but it need not belong to $\cQ$. Let $Q\in\cQ$. Put $Q_0=Q$ and $Q_{i+1}=Q_i^+$ as long as $Q_i\in\cQ$. The numbers $\ell(Q_i)$ increase strictly, so no cell is repeated. Since $\cQ$ is finite, there is an index $m=m(Q)\ge0$ such that $Q_0,\dots,Q_m\in\cQ$ and $Q_{m+1}\notin\cQ$. We call $P(Q)=\{Q_0,\dots,Q_m\}$ the \emph{path} of $Q$ and put
\[
\mathsf n(Q')=\#\{Q\in\cQ:Q'\in P(Q)\}\ge1\qquad(Q'\in\cQ) .
\]
So the arrows $Q\to Q^+$ make $\cQ$ a forest, and $\mathsf n(Q')$ is the number of cells of $\cQ$ from which $Q'$ is reached. The function $\mathsf n$ is nondecreasing along every path, because a path that contains $Q'$ also contains $Q'^+$ if $Q'^+\in\cQ$.

\begin{lemma}[duality]\label{lem:duality}
$\displaystyle\sum_{Q\in\cQ}\sa_Q\ge\frac{c_g}{\kappa^2\log\lambda}\Bigl(\sum_{Q\in\cQ}\sqrt{\mathsf n(Q)}\Bigr)^2$.
\end{lemma}

\begin{proof}
Put $\delta(Q)=\ell(Q^+)-\ell(Q)\ge c_0/(4\sa_Q)$ for $Q\in\cQ$. We interchange two summations and use \eqref{eq:lmax} and (N1):
\[
\sum_{Q'\in\cQ}\delta(Q')\,\mathsf n(Q')=\sum_{Q\in\cQ}\ \sum_{Q'\in P(Q)}\delta(Q')=\sum_{Q\in\cQ}\bigl(\ell(Q_{m+1})-\ell(Q_0)\bigr)\le\ell_{\max}\cdot\#\cQ\le C_g\kappa^2\log\lambda .
\]
By the Cauchy--Schwarz inequality $\bigl(\sum\sqrt{\mathsf n}\bigr)^2\le\sum\delta\,\mathsf n\cdot\sum\delta^{-1}$, and $\delta(Q)^{-1}\le4\sa_Q/c_0$.
\end{proof}

\begin{lemma}[forests of cells]\label{lem:forest}
$\displaystyle\sum_{Q\in\cQ}\sqrt{\mathsf n(Q)}\ge c_g\,\kappa^2\log\kappa$.
\end{lemma}

\begin{proof}
We consider the integers $j$ for which $\rho=2^j$ satisfies $4\le\rho\le\frac\kappa8$. Since $\kappa\ge64$, there are at least $c\log\kappa$ of them. Let $Q\in\cQ_{\mathrm{in}}$, and let $Q_0,\dots,Q_{m+1}$ be as above. For $2\le\rho'\le\frac\kappa8$ let $e_{\rho'}=e_{\rho'}(Q)$ be the largest index $i\le m$ such that $d(p(Q_h),p(Q))<\rho'\lambda^{-1/2}$ for all $h\le i$. As $B(p(Q),\rho'\lambda^{-1/2})\subset B(x,\frac R2)$ and $p(Q_{m+1})\notin B(x,\frac R2)$, we have $d(p(Q_{e_{\rho'}+1}),p(Q))\ge\rho'\lambda^{-1/2}$. Consecutive points $p(Q_i)$ have distance at most $\lambda^{-1/2}$. Hence $e_\rho+1-e_{\rho/2}>\frac\rho2$, and
\begin{equation}\label{eq:exit}
e_\rho-e_{\rho/2}>\tfrac\rho2-1\ge\tfrac\rho4 .
\end{equation}
Put $\mathsf n_\rho(Q)=\mathsf n(Q_{e_\rho})$, so that $\mathsf n(Q_i)\le\mathsf n_\rho(Q)$ for $i\le e_\rho$. We say that $j$ is of type (A) if $\mathsf n_\rho(Q)\le\rho^2$ for at least half of the cells $Q\in\cQ_{\mathrm{in}}$, and of type (B) otherwise. Let $N_A$ and $N_B$ be the numbers of integers $j$ of the two types.

\emph{Type \textup{(A)}.} For fixed $Q$ the intervals $(e_{\rho/2},e_\rho]$ that belong to different $\rho=2^j$ are disjoint. By \eqref{eq:exit} and (N2),
\begin{align*}
\sum_{Q'\in\cQ}\sqrt{\mathsf n(Q')}&=\sum_{Q\in\cQ}\ \sum_{Q'\in P(Q)}\frac1{\sqrt{\mathsf n(Q')}}\ge\sum_{j\text{ of type (A)}}\ \sum_{\substack{Q\in\cQ_{\mathrm{in}}\\\mathsf n_\rho(Q)\le\rho^2}}\ \sum_{i=e_{\rho/2}+1}^{e_\rho}\frac1{\sqrt{\mathsf n(Q_i)}}\\
&\ge\sum_{j\text{ of type (A)}}\frac{\#\cQ_{\mathrm{in}}}2\cdot\frac\rho4\cdot\frac1\rho=\tfrac18N_A\cdot\#\cQ_{\mathrm{in}}\ge c_g\kappa^2N_A .
\end{align*}

\emph{Type \textup{(B)}.} Let $j$ be of type (B). Among the cells $Q\in\cQ_{\mathrm{in}}$ with $\mathsf n_\rho(Q)>\rho^2$ we choose a maximal set $\mathcal T$ whose points $p(Q)$ have pairwise distances at least $4\rho\lambda^{-1/2}$. By (N1) and (N2), $\#\mathcal T\ge c_g\kappa^2/\rho^2$. Let $Q\in\mathcal T$, and consider the cells $Q_{e_\rho+k}$, $0\le k\le\rho$. The distance of $p(Q_{e_\rho+k})$ from $p(Q)$ is less than $(\rho+k)\lambda^{-1/2}\le2\rho\lambda^{-1/2}\le\frac R4$, so by induction on $k$ these cells exist and belong to $\cQ$. They are pairwise different, and $\mathsf n(Q_{e_\rho+k})\ge\mathsf n_\rho(Q)>\rho^2$. For different $Q\in\mathcal T$ the discs $B(p(Q),2\rho\lambda^{-1/2})$ are disjoint, so the cells obtained from different $Q$ are different. Hence $\#\{Q'\in\cQ:\sqrt{\mathsf n(Q')}>\rho\}\ge\rho\cdot\#\mathcal T\ge c_g\kappa^2/\rho$. Integrating the distribution function over the disjoint intervals $(2^{j-1},2^j)$ we obtain
\[
\sum_{Q'\in\cQ}\sqrt{\mathsf n(Q')}=\int_0^\infty\#\bigl\{Q'\in\cQ:\sqrt{\mathsf n(Q')}>\tau\bigr\}\,d\tau\ge\sum_{j\text{ of type (B)}}2^{j-1}\cdot c_g\kappa^22^{-j}=c_g\kappa^2N_B .
\]
Since $N_A+N_B\ge c\log\kappa$, one of the two estimates proves the lemma.
\end{proof}

For spanning trees and forests of the square grid Lemma~\ref{lem:forest} is contained in the proof of a theorem of Balister et al.\ \cite[Theorem~4]{Bal}, which also shows that the order $\kappa^2\log\kappa$ is attained there. So Lemma~\ref{lem:forest} cannot be improved for general forests.

\subsection{The counting step}\label{ss:counting}

\begin{proposition}\label{prop:count}
There is $b_1=b_1(g)>0$ such that for $64\le\kappa\le(\log\lambda)^{1/3}$, $R=\kappa\lambda^{-1/2}$ and every $x\in S$
\[
\Area\bigl(\{f>0\}\cap B(x,R)\bigr)\ge b_1\frac{\log^2\kappa}{\log\lambda}R^2 .
\]
\end{proposition}

\begin{proof}
Note that $R<\inj(S)$ by \eqref{eq:lambda0}. Let $\cQ$ be as in Section~\ref{ss:forest}. The discs $B(p(Q),\sigma)$, $Q\in\cQ$, are contained in $B(x,\frac R2+\sigma)\subset B(x,R)$, and $\sigma^2\kappa^2=\frac1{16}R^2$. Suppose first that $\sa_Q>\sa_*$ for some $Q\in\cQ$. By Lemma~\ref{lem:cells}(b), applied to this cell alone, the area in question is at least
\[
c_g\sigma^2\sa_*=\frac{c_g\,\sa_*}{16\,\kappa^2}R^2\ge c_g(\log\lambda)^{-2/3}R^2\ge c_g\frac{\log^2\kappa}{\log\lambda}R^2 ,
\]
since $\log^2\kappa\le\kappa\le(\log\lambda)^{1/3}$ for $\kappa\ge64$. Suppose now that $\sa_Q\le\sa_*$ for every $Q\in\cQ$. Then Lemmas~\ref{lem:duality} and~\ref{lem:forest} give
\[
\sum_{Q\in\cQ}\sa_Q\ge c_g\frac{(\kappa^2\log\kappa)^2}{\kappa^2\log\lambda}=c_g\frac{\kappa^2\log^2\kappa}{\log\lambda} ,
\]
and Lemma~\ref{lem:cells}(b) completes the proof.
\end{proof}
'''

fix('M1g', 'MAJOR', 'Lemma 6.4 and Proposition 6.5: replaced by the forest of cells (duality, geometric lemma, $\\log^2$)',
    OLD_BLOCK, NEW_BLOCK)

fix('M1h', 'MAJOR', 'Section 6.4: end of the proof of Theorem C', r'''
Let $\lambda\ge\lambda_*$, let $D=B(x,R)$ be as in Theorem~\ref{thm:C}, and let $\kappa=R\sqrt\lambda\ge1$. If $\kappa<128$, then the claim follows from Theorem~\ref{thm:A}, because $1+\log128<6$. Let $\kappa\ge128$, and put $\kappa_*=\min\{\kappa,(\log\lambda)^{1/3}\}\ge128$ and $R_*=\kappa_*\lambda^{-1/2}\le R$.
''', r'''
Let $\lambda\ge3$, let $f$ and $D=B(x,R)$ be as in Theorem~\ref{thm:C}, and let $\kappa=R\sqrt\lambda\ge1$ and $\mu=\min(\kappa,\log\lambda)\ge1$. If $\lambda<\lambda_*$ or $\kappa<64$, then $\log^2\mu\le C_g$, and the claim follows from Theorem~\ref{thm:A}. Let $\lambda\ge\lambda_*$ and $\kappa\ge64$, and put $\kappa_*=\min\{\kappa,(\log\lambda)^{1/3}\}\ge64$ and $R_*=\kappa_*\lambda^{-1/2}\le R$.
''')

fix('M1i', 'MAJOR', 'Section 6.4: last estimate', r'''
\Area(\{f>0\}\cap D)\ge c_g\frac{\log\kappa_*}{\log\lambda}R^2 .
\]
Finally, $\log\kappa_*\ge\frac13\log\min(\kappa,\log\lambda)$ and $\log\kappa_*\ge1$, so $\log\kappa_*\ge\frac16\bigl(1+\log\min(\kappa,\log\lambda)\bigr)$.
''', r'''
\Area(\{f>0\}\cap D)\ge c_g\frac{\log^2\kappa_*}{\log\lambda}R^2 .
\]
Finally, $\log\kappa_*\ge\frac13\log\mu$ and $\log\kappa_*\ge1$, so $\log^2\kappa_*\ge\frac1{18}(1+\log^2\mu)$.
''')

fix('M1j', 'MAJOR', 'proof of Corollary D(i)', r'''
applies to $D_i$ if $r_i\sqrt{\lambda_i}\ge1$ and $\lambda_i\ge\lambda_*$. In this case it gives $1+\log\min(r_i\sqrt{\lambda_i},\log\lambda_i)\le C/b$. As $\log\lambda_i\to\infty$, for all large $i$ the minimum is $r_i\sqrt{\lambda_i}$, and $r_i\sqrt{\lambda_i}\le e^{C/b}$.
''', r'''
applies to $D_i$ if $r_i\sqrt{\lambda_i}\ge1$ and $\lambda_i\ge3$. In this case it gives $1+\log^2\min(r_i\sqrt{\lambda_i},\log\lambda_i)\le C/b$. As $\log\lambda_i\to\infty$, for all large $i$ the minimum is $r_i\sqrt{\lambda_i}$, and $r_i\sqrt{\lambda_i}\le e^{\sqrt{C/b}}$.
''')

fix('M1k', 'MAJOR', 'Remark 6.6', r'''
\ratio(f,B(x,c/n))\ge\frac{b'(1+\log^+c)}{\log\lambda_n}
''', r'''
\ratio(f,B(x,c/n))\ge\frac{b'\bigl(1+(\log^+c)^2\bigr)}{\log\lambda_n}
''')

# ---------------------------------------------------------------- M2: measurable coefficients
fix('M2a', 'MAJOR', 'Theorem E (measurable coefficients), to be inserted after Corollary D', r'''
So the answer to the question quoted above is that the slowest possible rate is $r_i\sim\lambda_i^{-1/2}$.
''', r'''
So the answer to the question quoted above is that the slowest possible rate is $r_i\sim\lambda_i^{-1/2}$.

The second proof of Theorem~\ref{thm:B} uses the equation only through the quasiregular map that belongs to it. It gives a bound of the same order for equations with measurable coefficients. The definition of a $K$-quasiregular map is recalled in Section~\ref{ss:qr}.

\begin{lthm}{E}\label{thm:E}
\textup{(i)} For every $K\ge1$ there is $c(K)>0$ such that every nonconstant $K$-quasiregular map $\Psi=u+iv\colon\D\to\C$ with $u(0)=0$ satisfies
\begin{equation}\label{eq:thmE}
\bigl|\{z:|z|<\tfrac14,\ u(z)>0\}\bigr|\ge\frac{c(K)}{\log(3+\beta_u)},\qquad\text{where}\quad\beta_u=\log\frac{\max_{|z|\le3/4}|u|}{\max_{|z|\le1/8}|u|} .
\end{equation}

\textup{(ii)} Let $\Lambda\ge1$, and let $A\colon\D\to\R^{2\times2}$ be measurable, not necessarily symmetric, with $\langle A(z)\xi,\xi\rangle\ge\Lambda^{-1}|\xi|^2$ and $|A(z)\xi|\le\Lambda|\xi|$ for almost every $z\in\D$ and all $\xi\in\R^2$. Every real, continuous, nonconstant weak solution $u\in W^{1,2}_{\mathrm{loc}}(\D)$ of $\dv(A\nabla u)=0$ with $u(0)=0$ satisfies \eqref{eq:thmE} with a constant $c(\Lambda)>0$ that depends only on $\Lambda$ in place of $c(K)$.

\textup{(iii)} Let $A$ be as in \textup{(ii)} and symmetric, let $q\in L^\infty(\D)$ be real with $\|q\|_\infty\le\frac2{3\Lambda}$, and let $F\in W^{1,2}_{\mathrm{loc}}(\D)$, $F\not\equiv0$, be a real continuous weak solution of $\dv(A\nabla F)+qF=0$ with $F(0)=0$. Then \eqref{eq:thmE} holds for $F$ in place of $u$, with a constant that depends only on $\Lambda$.
\end{lthm}

For $\Lambda=1$, that is, $A=I$, part (iii) contains Theorem~\ref{thm:B}. The order $1/\log\beta_u$ is best possible already for harmonic functions \cite[Theorem~6.1]{NPS}. The quasiconformal change of variables described in Section~\ref{ss:loss} gives only the bound $c(K)\,(\log(3+\beta_u))^{-K}$.
''')

fix('M2b', 'MAJOR', 'Section 1.4: pointer to Theorem E', r'''
The dilatation enters only through the constants. The two proofs have in common only
''', r'''
The dilatation enters only through the constants, and this is why the argument also proves Theorem~\ref{thm:E}. The two proofs have in common only
''')

fix('M2c', 'MAJOR', 'Section 1.8', r'''
Section~\ref{s:second} gives the second proof of Theorem~\ref{thm:B}.
''', r'''
Section~\ref{s:second} contains the proof of Theorem~\ref{thm:E} and the second proof of Theorem~\ref{thm:B}.
''')

fix('M2d', 'MAJOR', 'title of Section 7', r'''
\section{A second proof of Theorem~\ref{thm:B}}\label{s:second}
''', r'''
\section{Quasiregular maps: Theorem~\ref{thm:E} and a second proof of Theorem~\ref{thm:B}}\label{s:second}
''')

fix('M2e', 'MAJOR', 'opening of Section 7', r'''
In this section we work with the map
\[
''', r'''
The second proof of Theorem~\ref{thm:B} works with the map
\[
''')

fix('M2f', 'MAJOR', 'the role of $K$', r'''
For Theorem~\ref{thm:B} only the case $K=2$ is needed. We keep $K$ arbitrary because its value plays no role in the argument.
''', r'''
For Theorem~\ref{thm:B} only the case $K=2$ is needed, and the general case gives Theorem~\ref{thm:E}.
''')

fix('M2g', 'MAJOR', 'title of Section 7.4', r'''
\subsection{Iteration and end of the proof}\label{ss:iteration}
''', r'''
\subsection{Iteration and end of the proofs}\label{ss:iteration}
''')

fix('M2h', 'MAJOR', 'proof of Theorem E, and the second proof of Theorem B as its case $K=2$', r'''
\begin{proof}[Second proof of Theorem~\textup{\ref{thm:B}}]
By \eqref{eq:PsiK}, $\Psi=u+iv$ is $2$-quasiregular in $\D$, and it is not constant because $u(0)=0$ and $u\not\equiv0$. We use the lemmas of this section with $K=2$. Let $\sa$ be the measure of $\{|z|<\frac14,\ F>0\}=\{|z|<\frac14,\ u>0\}$. Since $u(0)=0$, $\cN(\D(0,\frac18))\ge1$. Lemma~\ref{lem:iteration} with $z_0=0$ and $r=l=\frac18$ gives
\[
\cN(\D(0,\tfrac14))\ge2^{c_2/(64\sa)-1} .
\]
Lemma~\ref{lem:val-growth} with $z_0=0$, $R=\frac34$ and $\tau=\frac16$ gives $\cN(\D(0,\frac14))\le\cN(\D(0,\frac58))\le C(1+\beta_u)$, where $\beta_u=\log(M_u(\frac34)/M_u(\frac18))$. Hence $\frac{c_2}{64\sa}\le1+\log_2\bigl(C(1+\beta_u)\bigr)\le C\log(3+\beta_u)$. By \eqref{eq:betau} this is \eqref{eq:thmB}.
\end{proof}
''', r'''
\begin{proof}[Proof of Theorem~\textup{\ref{thm:E}(i)}]
Let $\sa=|\{|z|<\frac14,\ u>0\}|$. Since $u(0)=0$, $\cN(\D(0,\frac18))\ge1$. Lemma~\ref{lem:iteration} with $z_0=0$ and $r=l=\frac18$ gives
\[
\cN(\D(0,\tfrac14))\ge2^{c_2/(64\sa)-1} .
\]
Lemma~\ref{lem:val-growth} with $z_0=0$, $R=\frac34$ and $\tau=\frac16$ gives $\cN(\D(0,\frac14))\le\cN(\D(0,\frac58))\le C(1+\beta_u)$. Hence $\frac{c_2}{64\sa}\le1+\log_2\bigl(C(1+\beta_u)\bigr)\le C\log(3+\beta_u)$.
\end{proof}

\begin{proof}[Second proof of Theorem~\textup{\ref{thm:B}}]
By \eqref{eq:PsiK}, $\Psi=u+iv$ is $2$-quasiregular in $\D$, and it is not constant because $u(0)=0$ and $u\not\equiv0$. As $\{u>0\}=\{F>0\}$, Theorem~\ref{thm:E}(i) with $K=2$ and \eqref{eq:betau} give \eqref{eq:thmB}.
\end{proof}

\subsection{Measurable coefficients}\label{ss:measurable}

\begin{proof}[Proof of Theorem~\textup{\ref{thm:E}(ii)}]
The field $P=A\nabla u\in L^2_{\mathrm{loc}}(\D)$ is divergence free in the sense of distributions. By mollification, as in the proof of Lemma~\ref{lem:conj} but with potentials of mean value $0$ over $\D(0,\frac12)$ and with the Poincar\'e inequality, we obtain a real function $v\in W^{1,2}_{\mathrm{loc}}(\D)$ with $\nabla v=(-P_2,P_1)$. Let $\Psi=u+iv$. Almost everywhere
\[
J_\Psi=u_xv_y-u_yv_x=\langle A\nabla u,\nabla u\rangle\ge\Lambda^{-1}|\nabla u|^2,\qquad|\nabla u|^2+|\nabla v|^2\le(1+\Lambda^2)|\nabla u|^2\le(\Lambda+\Lambda^3)J_\Psi .
\]
Let $K\ge1$ be the number with $K+K^{-1}=\Lambda+\Lambda^3$. Since $|\nabla u|^2+|\nabla v|^2=2(|\partial\Psi|^2+|\dbar\Psi|^2)$ and $J_\Psi=|\partial\Psi|^2-|\dbar\Psi|^2$, the last inequality says that $|\dbar\Psi|\le\frac{K-1}{K+1}|\partial\Psi|$. A function in $W^{1,2}_{\mathrm{loc}}(\D)$ with this property has a continuous representative \cite[\S5.5]{AIM}. So, after a change of $v$ on a null set, $\Psi$ is $K$-quasiregular. It is not constant, and (i) gives the claim.
\end{proof}

\begin{proof}[Proof of Theorem~\textup{\ref{thm:E}(iii)}]
\emph{A positive solution.} For $h\in L^\infty(\D)$ let $T_Ah\in W^{1,2}_0(\D)$ be the solution of $\int_\D\langle A\nabla(T_Ah),\nabla\eta\rangle\,dA=\int_\D h\eta\,dA$ for all $\eta\in W^{1,2}_0(\D)$, which is given by the Lax--Milgram lemma. We claim that $\|T_Ah\|_\infty\le\frac\Lambda2\|h\|_\infty$. Let $|h|\le1$ and $\psi=T_Ah$. For $k\ge0$ put $\eta_k=(\psi-k)^+$, $m(k)=|\{\psi>k\}|$ and $I(k)=\int\eta_k\,dA=\int_k^\infty m$. Testing with $\eta_k$ we get $\Lambda^{-1}\|\nabla\eta_k\|_2^2\le I(k)$. By the Sobolev inequality in its isoperimetric form, $\|\eta_k\|_2\le\frac1{2\sqrt\pi}\|\nabla\eta_k\|_1\le\frac1{2\sqrt\pi}m(k)^{1/2}\|\nabla\eta_k\|_2$. Hence
\[
I(k)^2\le m(k)\|\eta_k\|_2^2\le\frac{m(k)^2}{4\pi}\|\nabla\eta_k\|_2^2\le\frac{\Lambda\,m(k)^2}{4\pi}I(k) .
\]
So $I(0)\le\frac\Lambda{4\pi}\pi^2$ and $-(\sqrt I)'=m/(2\sqrt I)\ge\sqrt{\pi/\Lambda}$ at almost every $k$ with $I(k)>0$. It follows that $I(k)=0$ for $k\ge\frac\Lambda2$, that is, $\psi\le\frac\Lambda2$. The same holds for $-\psi$, and the claim is proved. By the claim, the operator $T_{A,q}\colon h\mapsto T_A(qh)$ has norm at most $\frac13$ on $L^\infty(\D)$. Therefore $\varphi=\sum_{i\ge0}T_{A,q}^i1$ satisfies $\varphi=1+T_A(q\varphi)$ and $|\varphi-1|\le\frac12$, so that $\varphi\in W^{1,2}(\D)$ and $\dv(A\nabla\varphi)+q\varphi=0$ in the weak sense.

\emph{Reduction to \textup{(ii)}.} Put $u=F/\varphi\in W^{1,2}_{\mathrm{loc}}(\D)$. Then $\varphi^2A\nabla u=\varphi A\nabla F-FA\nabla\varphi$. For $\eta\in C_c^\infty(\D)$ the functions $\varphi\eta$ and $F\eta$ are bounded, belong to $W^{1,2}_0(\D)$ and have compact support. So they are admissible test functions, and since $A$ is symmetric, we get
\[
\int_\D\langle\varphi^2A\nabla u,\nabla\eta\rangle\,dA=\int_\D\langle A\nabla F,\nabla(\varphi\eta)\rangle\,dA-\int_\D\langle A\nabla\varphi,\nabla(F\eta)\rangle\,dA=\int_\D(qF\varphi\eta-q\varphi F\eta)\,dA=0 .
\]
Thus $\dv(\varphi^2A\nabla u)=0$, and $\varphi^2A$ satisfies the hypotheses of (ii) with $4\Lambda$ in place of $\Lambda$. By the proof of (ii), $u$ has a continuous representative. The inequalities $\frac23|F|\le|u|\le2|F|$ hold almost everywhere, hence everywhere for this representative. So $u(0)=0$, $u$ is not constant, the sets $\{u>0\}$ and $\{F>0\}$ differ by a null set, and $\beta_u\le\beta_F+\log3$, where $\beta_F$ is the exponent in \eqref{eq:thmE} for $F$. Since $\log(3+\beta_F+\log3)\le2\log(3+\beta_F)$, the claim follows from (ii).
\end{proof}
''')

# ---------------------------------------------------------------- M3: literature
fix('M3a', 'MAJOR', 'Section 1.6: credit for the forest lemma and for the reduction with measurable coefficients', r'''
goes back to Gross \cite{Gr}, and the length--area method is standard.
''', r'''
goes back to Gross \cite{Gr}, and the length--area method is standard. That the solutions of $\dv(A\nabla u)=0$ are real parts of quasiregular maps is classical; for matrices that are not symmetric see Alessandrini and Nesi \cite[\S1.3]{AN}.

The sum $\sum_Q\sqrt{\mathsf n(Q)}$ of Section~\ref{ss:larger-intro} is known as the energy, with exponent $\frac12$, of a channel network in models of river basins. Balister et al.\ \cite[Theorem~4]{Bal} proved that its minimum over all spanning trees of the grid $\{1,\dots,n\}^2$, with edges between points at $\ell^\infty$-distance $1$, is of order $n^2\log n$. Their proof of the lower bound treats forests rooted at the boundary. Lemma~\ref{lem:forest} is the corresponding statement for cells on a surface; we give a different proof.
''')

fix('M3b', 'MAJOR', 'bibliography: two entries', r'''
\bibitem[Be]{Be}
L.~Bers,
''', r'''
\bibitem[AN]{AN}
G.~Alessandrini and V.~Nesi, \emph{Beltrami operators, non-symmetric elliptic equations and quantitative {J}acobian bounds}, Ann. Acad. Sci. Fenn. Math. \textbf{34} (2009), no.~1, 47--67; arXiv:0707.0727.

\bibitem[Bal]{Bal}
P.~Balister, J.~Balogh, E.~Bertuzzo, B.~Bollob\'as, G.~Caldarelli, A.~Maritan, R.~Mastrandrea, R.~Morris and A.~Rinaldo, \emph{River landscapes and optimal channel networks}, Proc. Natl. Acad. Sci. USA \textbf{115} (2018), no.~26, 6548--6553, \href{https://doi.org/10.1073/pnas.1804484115}{doi:10.1073/pnas.1804484115}.

\bibitem[Be]{Be}
L.~Bers,
''')

fix('M3c', 'MAJOR', 'Section 1.6: list of new results', r'''
As far as we can tell, Theorems~\ref{thm:A} and~\ref{thm:C}, Theorem~\ref{thm:B} for $q\not\equiv0$ and the necessity in Corollary~\ref{cor:D} are new.
''', r'''
As far as we can tell, Theorems~\ref{thm:A} and~\ref{thm:C}, Theorem~\ref{thm:B} for $q\not\equiv0$, the necessity in Corollary~\ref{cor:D} and, except for harmonic functions, Theorem~\ref{thm:E} are new.
''')

# ---------------------------------------------------------------- minor
fix('m1', 'MINOR', 'Theorem C is certainly not sharp for fixed R on analytic surfaces (the quoted theorem of Donnelly and Fefferman); the paper should say so', r'''
We do not know whether Theorem~\ref{thm:C} is sharp when $R\sqrt\lambda\to\infty$.
''', r'''
We do not know whether Theorem~\ref{thm:C} is sharp when $R\sqrt\lambda\to\infty$ and $R\to0$. For fixed $R$ and real-analytic metrics it is not, by the theorem of Donnelly and Fefferman quoted in Section~\ref{ss:problem}.
''')

fix('m2', 'MINOR', '$\\beta^*(F)$ can be infinite (for example for unbounded $F$), and (1.4) needs a convention', r'''
with an absolute constant $c'>0$ (Section~\ref{ss:proofB}).
''', r'''
with an absolute constant $c'>0$ (Section~\ref{ss:proofB}); the right-hand side is $0$ if $\beta^*(F)=\infty$.
''')

fix('m3', 'MINOR', 'finiteness of $\\nu$ is the remark after Lemma 7.2, applied to a smaller disc, not the lemma for the disc of radius r itself', r'''
By Lemma~\ref{lem:val-growth}, $\nu<\infty$.
''', r'''
By the remark after Lemma~\ref{lem:val-growth}, $\nu<\infty$.
''')

fix('m4', 'MINOR', 'the sentence can be read as if one harmonic worked for all caps, which is impossible (for fixed $f$ the ratio tends to $\\frac12$ as the radius tends to $0$); in the companion paper $f$ depends on the radius', r'''
which constructs, for every $c>0$ and all large $n$, spherical harmonics of degree $n$ with this asymmetry on all caps of radius at most $c/n$ about a point.
''', r'''
which constructs, for every $c>0$, all large $n$ and every $r\in(0,c/n]$, a spherical harmonic of degree $n$, depending on $r$, that vanishes at the north pole and has this asymmetry on the cap of radius $r$ about it.
''')

fix('m5', 'MINOR', 'Corollary D(i): $C/\\log\\lambda_i$ is undefined or negative for $\\lambda_i\\le1$, so the hypothesis should be required for large $i$ only (this is all that is used, also in (ii))', r'''
If $\ratio(f_i,D_i)\le C/\log\lambda_i$ for all $i$, with a constant $C$, then
''', r'''
If $\ratio(f_i,D_i)\le C/\log\lambda_i$ for all large $i$, with a constant $C$, then
''')

fix('m6', 'MINOR', 'abstract: "the same authors" follows a sentence about Nazarov and Sodin and is ambiguous', r'''
this answers a question of the same authors about the scale:
''', r'''
this answers a question of Nazarov, Polterovich and Sodin about the scale:
''')


def apply(src):
    for tag, cls, why, old, new in FIX:
        n = src.count(old)
        if n != 1:
            raise SystemExit('%s: old text occurs %d times' % (tag, n))
        src = src.replace(old, new)
    return src


if __name__ == '__main__':
    s = open(sys.argv[1], encoding='utf8').read()
    for tag, cls, why, old, new in FIX:       # uniqueness in the original file, independently of the order
        assert s.count(old) == 1, (tag, s.count(old))
    open(sys.argv[2], 'w', encoding='utf8').write(apply(s))
    print(len(FIX), 'replacements applied')
