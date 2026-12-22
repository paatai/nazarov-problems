"""Writes fixes.diff (all findings of AUDIT_paper_1.md) and two optional diffs, each on top of fixes.diff:
optional_ball_remark.diff and optional_one_element.diff (they are independent of each other).
Usage: python3 make_fixes.py MAIN_TEX OUTPUT_FOLDER"""
import sys, os, subprocess, tempfile
src, out = sys.argv[1], sys.argv[2]
s0 = open(src, encoding='utf-8').read()

def rep(s, old, new):
    assert s.count(old) == 1, (s.count(old), old[:80])
    return s.replace(old, new)

s = s0
# 1
s = rep(s, r"and we give an example which shows that the inequality $\sum_j|x_j(f)|^2\le\|f\|^2$ cannot be omitted.",
        r"and we give an example with real scalars which shows that the inequality $\sum_j|x_j(f)|^2\le\|f\|^2$ cannot be omitted.")
# 2
s = rep(s, r"if $F$ were a solution for them, then $F/\eta$ would be a solution for the numbers $a_j$.",
        r"if $F$ were a solution for them, then $F/\eta$ would be a solution for the numbers $a_j$. We do not know whether \eqref{eq:B} can be omitted for complex scalars. In complex Hilbert spaces it is not needed: by the complex plank theorem of Ball \cite{Ba01}, for all unit vectors $v_1,\dots,v_n$ of such a space and all $a_j\ge0$ with $\sum_ja_j^2\le1$ there is a vector $F$ with $\|F\|\le1$ and $|\langle F,v_j\rangle|\ge a_j$ for all $j$.")
s = rep(s, "\\bibitem{BaH}\n",
        "\\bibitem{Ba01}\nK.~Ball, \\emph{The complex plank problem}, Bull. London Math. Soc. \\textbf{33} (2001), no.~4, 433--442.\n\n\\bibitem{BaH}\n")
# 3
s = rep(s, r"Here is an example in which the dual condition is known, but not whether $X$ is large. Let $(T,\mu)$",
        r"Here is an example in which the dual condition is known, but in general not whether $X$ is large. Let $(T,\mu)$")
s = rep(s, r"where $A(\cdot)$ is a finite function. Let $\beta\in(0,1]$. By \cite[Section~8, (2)]{CP} the space $X$ satisfies",
        r"where $A(\cdot)$ is a finite function. Let $\beta\in(0,1]$. If $A(\delta)$ does not grow faster than $\exp(b\delta^{-\alpha})$ as $\delta\to0$, where $b\ge0$ and $\alpha<\frac23$, then $X$ is large with respect to the families considered below \cite[Theorem~3]{CP}; for arbitrary finite functions $A(\cdot)$ this is not known. But by \cite[Section~8, (2)]{CP} the space $X$ always satisfies")
# 4
s = rep(s, r"He writes that a natural guess would be ``Spaces of cotype~2''. We say that",
        r"He writes that a natural guess would be ``Spaces of cotype~2''. We consider only one half of this guess, namely that cotype~$2$ is sufficient. We say that")
# 5
s = rep(s, r"It follows that for convex bodies in $\R^m$ the loss is at most a power of $\ln m$, and that",
        r"It follows that for $m$ functionals the loss is at most a power of $\ln m$, and that")
# 6
s = rep(s, r"by means of operators from duals of $2$-uniformly PL-convex spaces, and we give",
        r"by means of operators from duals of reflexive $2$-uniformly PL-convex spaces, and we give")

# optional remark
o = rep(s, r"and we divide by $M$.\qed" + "\n",
        r"""and we divide by $M$.\qed

\begin{remark}\label{rem:necessary}
Let $\K=\R$. If the question of Ball is understood for every infinite sequence $(y_j)$ separately, then cotype~$2$ is not necessary. Let $Y$ be the $\ell^1$-sum of the spaces $\ell^\infty_n$, $n\ge1$. It has no finite cotype, but no infinite sequence of unit vectors in $Y$ satisfies \eqref{eq:upper}. Indeed, \eqref{eq:upper} implies $\sum_j|y^*(y_j)|^2\le M^2\|y^*\|^2$ for all $y^*\in Y^*$. So $y_j\to0$ weakly, and for every $N$ the first $N$ components of $y_j$ tend to $0$ in norm. Hence there are indices $j_1<j_2<\cdots$ and disjoint finite sets $I_1,I_2,\ldots\subset\N$ such that the part of $y_{j_i}$ in the components with numbers in $I_i$ has a norm of at least $\frac34$, and then the rest of $y_{j_i}$ has a norm of at most $\frac14$. It follows that $\|\sum_{i\le m}y_{j_i}\|\ge\frac34m-\frac14m=\frac m2$ for all $m$, and this contradicts \eqref{eq:upper} for $m>4M^2$.

Suppose, on the other hand, that there is a constant $C$ such that for all finite families of unit vectors in $Y$ with \eqref{eq:upper} for $M=2$ and all $w_j\ge0$ with $\sum_jw_j^2\le1$ there is $y^*\in Y^*$ with $\|y^*\|\le C$ and $|y^*(y_j)|\ge w_j$ for all $j$. Then $Y$ has cotype $q$ for every $q>2$. Otherwise, by the theorem of Maurey and Pisier \cite{MP}, there is $p\in(2,\infty]$ such that for every $n$ there are unit vectors $y_1,\dots,y_n\in Y$ with $\|\sum_jc_jy_j\|\le2\|(c_j)\|_{\ell^p}\le2\|(c_j)\|_{\ell^2}$ for all $c_j\in\R$. For $w_j=n^{-1/2}$ and suitable signs $\eps_j$ we would obtain $n^{1/2}\le\sum_j|y^*(y_j)|=y^*(\sum_j\eps_jy_j)\le2Cn^{1/p}$, which is false for large $n$.
\end{remark}
""")
o = rep(o, "\\bibitem{Na}\n",
        "\\bibitem{MP}\nB.~Maurey, G.~Pisier, \\emph{S\\'eries de variables al\\'eatoires vectorielles ind\\'ependantes et propri\\'et\\'es g\\'eom\\'etriques des espaces de Banach}, Studia Math. \\textbf{58} (1976), no.~1, 45--90.\n\n\\bibitem{Na}\n")
o = rep(o, r"namely that cotype~$2$ is sufficient. We say that",
        r"namely that cotype~$2$ is sufficient; see Remark~\ref{rem:necessary} for the other half. We say that")

# optional: one element for all levels
q = rep(s, r"such a statement was proved in \cite[Theorem~8(a)]{CP}. Theorem~\ref{thm:main} has the following three consequences.",
        r"""such a statement was proved in \cite[Theorem~8(a)]{CP}. One element $F$ can serve for all $s$. In Section~\ref{ssec:one} we show that for $\sum_ja_j^2\le1$ and arbitrary $z_j$ there is $F\in X$ with $\|F\|\le C$ and
\[
\sum_{a_j>0}a_j^2\exp\biggl(\kappa_1\Bigl(\frac{a_j}{|z_j+x_j(F)|}\Bigr)^{2/\gamma}\biggr)\le C ,
\]
where $C$ and $\kappa_1>0$ depend only on $c$ and $\gamma$. So all moments of the numbers $a_j/|z_j+x_j(F)|$ with respect to the weights $a_j^2$ are bounded, without any loss. According to the conjecture, for $z_j=0$ even the supremum of these numbers can be bounded. (For unit vectors $v_1,\dots,v_n$ in a real Hilbert space and $\sum_ja_j^2=1$ there is even a unit vector $F$ with $\sum_ja_j^4\langle v_j,F\rangle^{-2}\le1$, and \eqref{eq:B} is not needed; this is the weighted strong polarization inequality \cite{GOP}.)

Theorem~\ref{thm:main} has the following three consequences.""")
q = rep(q, r"""So Theorem~\ref{thm:almost} holds for normed spaces.
\end{remark}
""", r"""So Theorem~\ref{thm:almost} holds for normed spaces.
\end{remark}

\subsection{One element for all levels}\label{ssec:one}
The next statement contains Theorem~\ref{thm:main}(a) and the second bound of Theorem~\ref{thm:almost}, up to the values of the constants.

\begin{proposition}\label{prop:one}
Let $X$, $\{x_j\}_{j\in J}$, $c$ and $\gamma$ be as in Theorem~\ref{thm:main}. There are constants $C_4$ and $\kappa_1>0$ that depend only on $c$ and $\gamma$ with the following property. For all $a_j\ge0$ with $\sum_ja_j^2\le1$ and all $z_j\in\K$ there is $F\in X$ with $\|F\|\le C_4$ such that
\begin{gather}
\label{eq:levels}
\sum\bigl\{a_j^2:\ j\in J,\ |z_j+x_j(F)|<\lambda a_j\bigr\}\le C_4\exp\bigl(-2\kappa_1\lambda^{-2/\gamma}\bigr)\qquad(0<\lambda\le1),\\
\label{eq:expint}
\sum_{a_j>0}a_j^2\exp\biggl(\kappa_1\Bigl(\frac{a_j}{|z_j+x_j(F)|}\Bigr)^{2/\gamma}\biggr)\le C_4+e^{\kappa_1}.
\end{gather}
\end{proposition}

\begin{proof}
Let $c_0$, $R$ and $\theta$ be as in Section~\ref{ssec:proofmain}, and let $a_j'=e^{-1/2}a_j$. We apply Proposition~\ref{prop:iter} to the numbers $a_j'$ and to the shifts $\frac12e^{-1/2}z_j$; so in this proof $u_j(H)=\frac12e^{-1/2}z_j+x_j(H)$ for $H\in X$. Let $G=\lim F_n$ and $F=2e^{1/2}G$. Then $\|F\|\le2e^{1/2}C_2$ by \eqref{eq:tail}, and $z_j+x_j(F)=2e^{1/2}u_j(G)$.

Let $n\ge0$ and $|z_j+x_j(F)|<R^{-n}a_j$. Then $|u_j(G)|<\frac12R^{-n}a_j'$, and therefore $|u_j(F_n)|<R^{-n}a_j'$ or $|x_j(G-F_n)|>\frac12R^{-n}a_j'$. By \eqref{eq:mass} the sum of $a_j'^2$ over all $j$ with the first property is at most $\rho_n$. By \eqref{eq:B} and \eqref{eq:tail},
\[
\sum_{j\in J}|x_j(G-F_n)|^2\le\|G-F_n\|^2\le C_2^2R^{-2n}\rho_n^{2-\theta},
\]
so the sum of $a_j'^2$ over all $j$ with the second property is at most $4C_2^2\rho_n^{2-\theta}$. Since $\rho_n\le\rho_n^{2-\theta}$, we obtain
\[
\sum\bigl\{a_j^2:\ j\in J,\ |z_j+x_j(F)|<R^{-n}a_j\bigr\}\le e(1+4C_2^2)\rho_n^{2-\theta}\qquad(n\ge0).
\]
Given $0<\lambda\le1$, let $n\ge0$ be the integer with $R^{-n-1}<\lambda\le R^{-n}$. By \eqref{eq:choice} $R^n\le(\theta^n)^{\gamma/2}$, so $\theta^n\ge R^{2n/\gamma}\ge(R\lambda)^{-2/\gamma}$ and $\rho_n^{2-\theta}=\exp(-(2-\theta)\theta^n)\le\exp(-(2-\theta)R^{-2/\gamma}\lambda^{-2/\gamma})$. This proves \eqref{eq:levels} with $\kappa_1=\frac12(2-\theta)R^{-2/\gamma}$ and $C_4=\max(2e^{1/2}C_2,e(1+4C_2^2))$.

Let $a_j>0$. If we let $\lambda$ tend to $0$ in \eqref{eq:levels}, we see that $z_j+x_j(F)\ne0$. Let $t_j=(a_j/|z_j+x_j(F)|)^{2/\gamma}$. By \eqref{eq:levels} with $\lambda=\tau^{-\gamma/2}$ the sum of $a_j^2$ over all $j$ with $t_j>\tau$ is at most $C_4e^{-2\kappa_1\tau}$ for every $\tau\ge1$. Since $e^{\kappa_1t}\le e^{\kappa_1}+\int_1^{\max(t,1)}\kappa_1e^{\kappa_1\tau}\,d\tau$ for $t\ge0$, the left side of \eqref{eq:expint} is at most $e^{\kappa_1}+C_4\int_1^\infty\kappa_1e^{-\kappa_1\tau}\,d\tau\le e^{\kappa_1}+C_4$.
\end{proof}

\begin{remark}\label{rem:hereditary}
For a given family $(a_j)$ the proofs in this section use the dual condition only in the following form: for every finite set $B\subset J$ and every $c'<c$ there is $f\in X$ with $\|f\|=1$ and $\sum_{j\in B}a_j|x_j(f)|\ge c'(\sum_{j\in B}a_j^2)^{1/2}$. So this is sufficient for Theorem~\ref{thm:main}(a), Theorem~\ref{thm:almost} and Proposition~\ref{prop:one}.
\end{remark}

\begin{remark}\label{rem:random}
Let $J$ be finite. Then there are random solutions that are good for every single index: for all $a_j\ge0$ with $\sum_ja_j^2\le1$ and all $z_j\in\K$ there is a probability measure $\nu$ with finite support in the ball $\{F\in X:\|F\|\le C_4\}$ such that
\[
\nu\bigl\{F:\ |z_j+x_j(F)|<\lambda a_j\bigr\}\le C_5\exp\bigl(-\kappa_2\lambda^{-2/\gamma}\bigr)\qquad(j\in J,\ 0<\lambda\le1),
\]
where $\kappa_2=2^{-1/\gamma}\kappa_1$ and $C_5=2(C_4+e^{\kappa_1})+1$. To see this let $\varphi_j(F)=\exp(\kappa_2(a_j/|z_j+x_j(F)|)^{2/\gamma})$ if $a_j>0$, and $\varphi_j(F)=1$ if $a_j=0$. Let $q_j\ge0$ and $\sum_jq_j=1$. We apply Proposition~\ref{prop:one} to the numbers $A_j=(\frac12\max(a_j^2,q_j))^{1/2}$. Since $q_j\le2A_j^2$ and $\kappa_2a_j^{2/\gamma}\le\kappa_1A_j^{2/\gamma}$, we obtain $F$ with $\|F\|\le C_4$ and
\[
\sum_{j\in J}q_j\varphi_j(F)\le2\sum_{A_j>0}A_j^2\exp\biggl(\kappa_1\Bigl(\frac{A_j}{|z_j+x_j(F)|}\Bigr)^{2/\gamma}\biggr)\le C_5-1 .
\]
All numbers $\varphi_j(F)$ are finite. So by the separation theorem in $\R^J$ there are such elements $F_i$ and $t_i>0$ with $\sum_it_i=1$ and $\sum_it_i\varphi_j(F_i)\le C_5$ for all $j\in J$. We take $\nu=\sum_it_i\delta_{F_i}$ and use Chebyshev's inequality. In the same way one sees that for finite $J$ the dual condition says the following: if $\sum_ja_j^2\le1$ and $c'<c$, then there is a probability measure $\nu$ on the unit ball of $X$ with $\int|x_j(F)|\,d\nu(F)\ge c'a_j$ for all $j\in J$.
\end{remark}
""")
q = rep(q, "\\bibitem{MO}\n",
        "\\bibitem{GOP}\nD.~Galicer, O.~Ortega-Moreno, D.~Pinasco, \\emph{Strong polarization and entropy}, preprint, 2026, arXiv:2606.02567.\n\n\\bibitem{MO}\n")

def diff(a, b, name):
    with tempfile.TemporaryDirectory() as d:
        for k, t in (('a', a), ('b', b)):
            os.mkdir(f'{d}/{k}'); open(f'{d}/{k}/main.tex', 'w', encoding='utf-8').write(t)
        r = subprocess.run(['diff', '-u', '--label', 'a/main.tex', '--label', 'b/main.tex', 'a/main.tex', 'b/main.tex'], cwd=d, capture_output=True, text=True)
        open(os.path.join(out, name), 'w', encoding='utf-8').write(r.stdout)
diff(s0, s, 'fixes.diff'); diff(s, o, 'optional_ball_remark.diff'); diff(s, q, 'optional_one_element.diff')
