"""Writes fixes.diff (all findings of AUDIT_paper_1.md) and optional_ball_remark.diff (on top of fixes.diff).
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

def diff(a, b, name):
    with tempfile.TemporaryDirectory() as d:
        for k, t in (('a', a), ('b', b)):
            os.mkdir(f'{d}/{k}'); open(f'{d}/{k}/main.tex', 'w', encoding='utf-8').write(t)
        r = subprocess.run(['diff', '-u', '--label', 'a/main.tex', '--label', 'b/main.tex', 'a/main.tex', 'b/main.tex'], cwd=d, capture_output=True, text=True)
        open(os.path.join(out, name), 'w', encoding='utf-8').write(r.stdout)
diff(s0, s, 'fixes.diff'); diff(s, o, 'optional_ball_remark.diff')
