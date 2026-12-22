# Optional remark after Lemma 5.1 (needs a second reader). Independent of fixes.diff.
import sys
s=open(sys.argv[1],encoding='utf-8').read()
old=r"""then the condition $\int f=0$ and the projection $\Pi$ are not needed. We integrate over $x$ and use \eqref{eq:squares} and \eqref{eq:intB}.
\end{proof}
"""
new=old+r"""
\begin{remark}\label{rem:densities}
Let $\mu$ be a measure on $\R^d$ without atoms for which the singular integral with the kernel $x/|x|^2$ is bounded on $L^2(\mu)$ with norm $N$, and let $\eta\in C_c^\infty((\frac18,8))$ with $\int_0^\infty\eta=0$. Then for every cube $Q$
\[
\int_Q\int_0^\infty\Bigl|\int_Q\frac1t\,\eta\Bigl(\frac{|x-y|}t\Bigr)d\mu(y)\Bigr|^2\,\frac{dt}t\,d\mu(x)\le C(\eta)\,N^2\mu(Q).
\]
Indeed, $\nu=\one_Q\mu$ has growth $CN$ by Lemma~\ref{lem:growth}. Let $t_{i+1}\le t\le t_i$ and $\eta_t(v)=\frac{t_i}t\,\eta\bigl(\frac{t_i}t\,v\bigr)$. Then $\supp\eta_t\subset(\frac1{16},8)$, $\int_0^\infty\eta_t=0$ and $\frac1t\eta(\frac pt)=\frac1{t_i}\eta_t(\frac p{t_i})$. So the inner integral is at most $C(\eta)\,U_i^*(x)$ in modulus. By Lemma~\ref{lem:averages} and \eqref{eq:MV} the part of the left side with $t\ge16\delta$ is at most $C(\eta)E_\delta\le C(\eta)\bigl(\int|T_{\Kf,\delta}\nu|^2\,d\nu+N^2\mu(Q)\bigr)\le C(\eta)N^2\mu(Q)$ for every $\delta>0$. For $d=2$ this is one half of \cite[Theorem~1.3]{Tol17}, with smooth averages instead of balls.
\end{remark}
"""
assert s.count(old)==1
open(sys.argv[2],'w',encoding='utf-8').write(s.replace(old,new))
