"""Text for the answer to Problem 11.3 (Proposition 7.3 of the first auditor of version 3, with small corrections of wording).
Usage: python3 problem_11_3_insert.py main.tex      (changes the file in place)
Every "old" text must occur exactly once.  Works on main.tex md5 edcae6a4..., before or after the fixes of both paper audits."""
import sys
R=[]
# 1. abstract
R.append((r"""We also show that in dimension one the density on whole segments, which is the information used in Bobkov's arguments, does not suffice for $\kappa=0$;""",
r"""On the line the density on whole segments, which is the information used in Bobkov's arguments, does not suffice for any $\kappa$-concave measure with a density;"""))
# 2. Section 1.4, after Theorem 1.4
R.append((r"""So no way of combining the times $t$ in Bobkov's argument can give \eqref{eq:main} for $\kappa=0$ from the information \eqref{eq:HT} that it uses, already in dimension one. The sets of Theorem~\ref{thm:P7} violate \eqref{eq:I2}, and $C\not\subset A_\delta$ (\S\ref{sec:obstruction-scope} and Proposition~\ref{prop:hierarchy}).""",
r"""The sets of Theorem~\ref{thm:P7} violate \eqref{eq:I2}, and $C\not\subset A_\delta$ (\S\ref{sec:obstruction-scope} and Proposition~\ref{prop:hierarchy}). If $K\setminus C$ may have many components, the failure is general: for every $\kappa$-concave probability measure on the line that is not a point mass and for every $s\in[1-\delta,1)$, condition \eqref{eq:HT} with $\mu(C)=s$ gives nothing better than the trivial bound $\mu(A)\ge\mu(C)$ (Proposition~\ref{prop:allkappa}). So no way of combining the times $t$ in Bobkov's argument can give \eqref{eq:main} from the information \eqref{eq:HT} that it uses, already in dimension one."""))
# 3. Section 1.8
R.append((r"""Propositions~\ref{prop:equality}, \ref{prop:hierarchy}, \ref{prop:VT} and~\ref{prop:K2sharp}, and the comparison step""",
r"""Propositions~\ref{prop:allkappa}, \ref{prop:equality}, \ref{prop:hierarchy}, \ref{prop:VT} and~\ref{prop:K2sharp}, and the comparison step"""))
# 4. Section 7.1
R.append((r"""Corollary~\ref{cor:product} below extends the failure to Knothe and Brenier maps of product measures in $\R^n$. Since the implication fails, no choice and no combination of the times $t\in(0,1)$ in the pigeonhole step can give \eqref{eq:main} for $\kappa=0$ from \eqref{eq:HT} and log-concavity alone.""",
r"""Corollary~\ref{cor:product} below extends the failure to Knothe and Brenier maps of product measures in $\R^n$, and Proposition~\ref{prop:allkappa} to every $\kappa\le1$ and every $\kappa$-concave measure on the line that is not a point mass, with sets $C$ that have many gaps. Since the implication fails, no choice and no combination of the times $t\in(0,1)$ in the pigeonhole step can give \eqref{eq:main} from \eqref{eq:HT} and $\kappa$-concavity alone."""))
# 5. Section 7.4, last sentence, and the new Section 7.5
R.append((r"""is not enough for the uniform measure on a cube. For measures on the line and $\kappa\ne0$ see Problem~\ref{prob:other-kappa}.
""",
r"""is not enough for the uniform measure on a cube.

\subsection{Whole segments for every measure on the line}\label{sec:obstruction-all}
In Theorem~\ref{thm:P7} the set $K\setminus C$ is an interval and $\kappa=0$. If $K\setminus C$ may have many components, then \eqref{eq:HT} does not suffice for any $\kappa$-concave measure on the line with a density, and for $\mu(C)\ge1-\delta$ it gives nothing better than the trivial bound $\mu(A)\ge\mu(C)$. The reason is that the plan can move the points of $C$ across many small gaps. Then \eqref{eq:HT} controls only the average density of $K\setminus A$ on segments that are long compared with the gaps, and $K\setminus A$ can contain almost all of $K\setminus C$. (Accordingly, \eqref{eq:Bob07} is weaker than $\mu(F)\ge\mu(F_\delta)$ if $\mu(F_\delta)\ge1-\delta$, because its right-hand side is at most $c\le1-\delta$.)

\begin{proposition}\label{prop:allkappa}
Let $\mu$ be a probability measure on $\R$ that is concentrated on an open interval $K$ and has there a continuous positive density $p$; for instance, a $\kappa$-concave probability measure that is not a point mass. Let $\delta,s\in(0,1)$ and $\eps>0$. There are a relatively closed set $C\subset K$ with $\mu(C)=s$ and a Borel set $A$ with $C\subset A\subset K$ such that the increasing map $T$ from $\mu_C$ to $\mu$ satisfies
\[
|A\cap[x,T(x)]|\ \ge\ (1-\delta)\,|x-T(x)|\quad\text{for every }x\in C,\qquad\text{and}\qquad\mu(A)\ <\ \max\{s,1-\delta\}+\eps .
\]
In particular, for every $\kappa\le1$ and every $s\in[1-\delta,1)$ one can achieve that $\mu(A)<\varphi_{\kappa,\delta}(\mu(C))$.
\end{proposition}

\begin{proof}
Let $F$ be the distribution function of $\mu$ on $K$, an increasing homeomorphism of $K$ onto $(0,1)$, and let $q=\min\{1-s,\delta\}$. We shall choose, in this order, a rational number $\eps'\in(0,\frac18)$, a number $\tau\in(0,\min\{\frac s4,1-s\})$ and a large integer $N$ such that $\eps'N$ is an integer. For $0\le j<N$ let
\[
\theta_j=1-s-\tau\ \text{ if }\eps'\le\tfrac jN<2\eps',\qquad\theta_j=1-s+\tau\ \text{ if }1-2\eps'\le\tfrac jN<1-\eps',\qquad\theta_j=1-s\ \text{ otherwise.}
\]
Let $C$ be the set of all $x\in K$ such that $F(x)$ lies in none of the intervals $(\frac{j+1-\theta_j}N,\frac{j+1}N)$, $0\le j<N$. Let $B$ be the set of all $x\in K$ such that $F(x)$ lies in one of the intervals $(\frac{j+1-\theta_j}N,\frac{j+1-\theta_j+(1-\eps')q}N)$ with $2\eps'\le\frac jN<1-2\eps'$, and let $A=K\setminus B$. Then $C$ is relatively closed, $C\subset A$, $\mu(C)=1-\frac1N\sum_j\theta_j=s$ and
\[
\mu(A)=1-(1-4\eps')(1-\eps')q\ \le\ 1-q+5\eps'=\max\{s,1-\delta\}+5\eps' .
\]
The gaps are slightly shorter near the left end and slightly longer near the right end; in between this moves the points of $C$ to the right.

Let $x\in C$, $v=F(x)$ and $\frac jN\le v<\frac{j+1}N$. All points of $K$ with $\frac jN\le F\le v$ belong to $C$, so \eqref{eq:plan} gives
\begin{equation}\label{eq:displacement}
F(T(x))-F(x)=d_j+\frac{1-s}s\Bigl(v-\frac jN\Bigr),\qquad d_j=\frac1{sN}\sum_{i<j}(1-s-\theta_i).
\end{equation}
The number $d_j$ is $0$ for $\frac jN\le\eps'$, it grows by $\frac\tau{sN}$ in each step from $\frac jN=\eps'$ to $\frac jN=2\eps'$, it is equal to $d=\frac{\tau\eps'}s\le\frac{\eps'}4$ for $2\eps'\le\frac jN\le1-2\eps'$, and then it decreases to $0$. In particular $T(x)\ge x$.

Suppose that $[x,T(x)]$ meets $B$; otherwise there is nothing to prove. Put $D=F(T(x))-F(x)$. We claim that $\frac d2\le D\le2d$ if $N$ is large. The upper bound follows from \eqref{eq:displacement}. Since $2\eps'<F<1-2\eps'$ on $B$, we have $v<1-2\eps'$ and $v+D>2\eps'$, hence $\frac jN>2\eps'-d-\frac1{sN}$, and therefore $D\ge d_j\ge d-\frac\tau s\bigl(d+\frac1{sN}\bigr)\ge\frac d2$, because $\tau\le\frac s4$. So $F$ maps $[x,T(x)]$ onto an interval of length $D$ in $[\eps',1-\eps']$. This interval meets at most $ND+2$ of the intervals $[\frac iN,\frac{i+1}N)$, and the mass of $B$ over each of them is at most $(1-\eps')\frac qN$. Let $\varrho$ be the supremum of $p(y)/p(y')$ over all $y,y'\in K$ with $F(y),F(y')\in[\eps',1-\eps']$ and $|F(y)-F(y')|\le2d$. Then
\[
|B\cap[x,T(x)]|\ \le\ \varrho\,\frac{\mu(B\cap[x,T(x)])}D\,|T(x)-x|\ \le\ \varrho\,(1-\eps')\Bigl(1+\frac4{Nd}\Bigr)q\,|T(x)-x| .
\]
Since $p$ is continuous and positive on the compact set $\{\eps'\le F\le1-\eps'\}$, we have $\varrho\to1$ as $\tau\to0$. So for given $\eps'$ we can choose first $\tau$ and then $N$ such that the right-hand side is at most $q\,|T(x)-x|\le\delta\,|T(x)-x|$ for all these $x$. With $5\eps'<\eps$ this proves the first assertion. The second one follows, because $\varphi_{\kappa,\delta}(s)=M_\kappa(s,1;\delta)>s$.
\end{proof}

For $\kappa=1$ an example needs at least two gaps: if $\mu$ is the uniform measure on $K=(0,1)$ and $C=K\setminus J$ with one open interval $J=(a,b)$, then \eqref{eq:HT} implies $\mu(A)\ge\varphi_{1,\delta}(\mu(C))$. Indeed, both sides of \eqref{eq:HT} are continuous on $C$, so \eqref{eq:HT} holds at the endpoints of $J$ that lie in $K$. The map $T$ sends them to the point $\frac a{1-b+a}$ of $\overline J$, and we get $|J\setminus A|\le\delta|J|$.
"""))
# 6. Section 8.4, after Proposition 8.7
R.append((r"""gives the sharp form when it is read on initial pieces of the segments, and, for $\kappa=0$, not when it is read on whole segments only; we do not classify""",
r"""gives the sharp form when it is read on initial pieces of the segments, and not when it is read on whole segments only (Proposition~\ref{prop:allkappa}); we do not classify"""))
# 7. Problem 11.3 is deleted
R.append((r"""\begin{problem}\label{prob:other-kappa}
Let $\kappa\le1$, $\kappa\ne0$. Is there an analogue of Theorem~\ref{thm:P7} on the line, for instance for the extremal measure $\nu_\kappa$? That is, does \eqref{eq:HT} for the increasing map from $\mu_C$ to $\mu$ fail to imply $\mu(A)\ge\varphi_{\kappa,\delta}(\mu(C))$? For $n\ge2$ and $\kappa\le\frac1n$ it does fail for the Knothe map and the Brenier map of the uniform measure on a cube, by Theorem~\ref{thm:highdim}, because \eqref{eq:I2} implies \eqref{eq:HT}.
\end{problem}

""",""))
if __name__=='__main__':
    p=sys.argv[1]; s=open(p,encoding='utf-8').read()
    for i,(a,b) in enumerate(R,1):
        if s.count(a)!=1: sys.exit('replacement %d: old text found %d times; nothing written'%(i,s.count(a)))
        s=s.replace(a,b)
    open(p,'w',encoding='utf-8').write(s); print('7 replacements applied')
