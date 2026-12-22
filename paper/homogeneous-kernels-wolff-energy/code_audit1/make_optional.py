# Curated by Paata Ivanisvili
"""OPTIONAL change (needs a second check): a new Section 8 with a complete proof for 1 < s <= 3, so that no proof of the paper
uses a companion paper.  Input: main.tex with all fixes of fixes.diff applied.
usage: python3 make_optional.py fixed.tex new.tex      every old text must occur exactly once"""
import sys
FIX = []


def fix(name, old, new):
    FIX.append((name, old, new))


fix("abstract",
r"""For $s<3$ the $s$-Riesz transform alone suffices; this is proved in a companion paper. The proof for $s>3$ uses""",
r"""For $s<3$ the $s$-Riesz transform alone suffices. The proof for $s>3$ uses""")

fix("Section 1.2",
r"""For $1<s<3$ this is \cite[Theorem~1.4(b) and Corollary~1.3(a)]{RSF}. So it remains to prove Theorem~\ref{thm:finite} for $s>3$.""",
r"""For $1<s<3$ this is \cite[Theorem~1.4(b) and Corollary~1.3(a)]{RSF}; to make this paper self-contained, we give a short proof in Section~\ref{s:small}. The new part of Theorem~\ref{thm:finite} concerns $s>3$.""")

fix("Section 1.5",
r"""The proof below for $s>3$ works for all $d$, does not use the results of these papers, and needs no computation.""",
r"""The proof below works for all $d$, does not use the results of these papers, and needs no computation.""")

fix("Section 1.6",
r"""Theorem~\ref{thm:finite} is proved in Section~\ref{s:proof} and Proposition~\ref{prop:dual} in Section~\ref{s:dual}.""",
r"""Theorem~\ref{thm:finite} is proved in Section~\ref{s:proof} for $s>3$ and in Section~\ref{s:small} for $s<3$, and Proposition~\ref{prop:dual} in Section~\ref{s:dual}.""")

fix("Section 7",
r"""For $s<3$ see Section~\ref{ss:results}. Let $s>3$, let $D$ be the number""",
r"""For $s<3$ see Section~\ref{s:small}. Let $s>3$, let $D$ be the number""")

fix("new Section 8",
r"""\section{Dual certificates}\label{s:dual}""",
r"""\section{The range \texorpdfstring{$1<s\le3$}{1<s<=3}}\label{s:small}

In this section $1<s\le3$ and $s<d$, so $d\ge2$. We prove Theorem~\ref{thm:finite} for $1<s<3$ with $D=1$, and the facts that are used in Section~\ref{ss:small}. These results are contained in \cite{RSF}, where more pairs $(s,d)$ are treated; for $s\le3$ the positivity has the short proof below. Let $K(u)=u|u|^{-s-1}$, and for distinct $x,y,z\in\R^d$ let
\begin{equation}\label{eq:Bsharp}
B^\sharp_x(y,z)=\frac{r^{1-s}-q^{1-s}}{p^{s+1}}+\frac{r^{1-s}-p^{1-s}}{q^{s+1}}+(s-1)\bigl[K(y-x)\cdot K(y-z)+K(z-x)\cdot K(z-y)\bigr].
\end{equation}
This is the kernel \cite[(1.2)]{RSF}. It is symmetric in $y$ and $z$ and homogeneous of degree $-2s$. In its vertex sum the six differences cancel, and each of the three scalar products at one vertex occurs twice. So the vertex sum is $2(s-1)\Sigma_F$ with $F(c)=c$. Let
\[
k_\pm=\tfrac12(s\pm1),\qquad\varpi=(2\cosh t-2c)^{1/2}\qquad(t\in\R,\ |c|\le1).
\]

\begin{lemma}\label{lem:sharp}
\textup{(a)} With $t=\log\frac{|y|}{|z|}$ and $c=\frac y{|y|}\cdot\frac z{|z|}$ we have $B^\sharp_0(y,z)=(|y||z|)^{-s}\beta(t,c)$, where
\begin{equation}\label{eq:beta}
\beta(t,c)=2\,\partial_t\bigl[\sinh(k_+t)\,\varpi^{1-s}-\sinh t\bigr]\qquad\bigl((t,c)\ne(0,1)\bigr).
\end{equation}
Moreover $|\beta|\le C\varpi^{1-s}$ for $|t|\le1$ and $|\beta|\le Ce^{-|t|}$ for $|t|\ge1$. So $\beta$ is integrable over $\R\times S$.

\textup{(b)} Let $b_l^\sharp$ be the transform of $\beta$, divided by $2\pi$. For $\tau\ne0$
\begin{equation}\label{eq:bsharp}
b_l^\sharp(\tau)=\frac{\pi^{\frac d2-1}\,\Gamma(\frac{d+1-s}2)}{\Gamma(\frac{s-1}2)}\;\tau\operatorname{Im}\Lambda_l(\tau),\qquad\Lambda_l(\tau)=\frac{\Gamma\bigl(\frac{l+s+i\tau}2\bigr)\,\Gamma\bigl(\frac{l-1-i\tau}2\bigr)}{\Gamma\bigl(\frac{l+d+1+i\tau}2\bigr)\,\Gamma\bigl(\frac{l+d-s-i\tau}2\bigr)} .
\end{equation}

\textup{(c)} We have $b_l^\sharp(\tau)>0$ for all $l\ge0$ and $\tau\ne0$. For every $l$ there are positive numbers $\lambda_l$ and $N_l$ such that $b_l^\sharp(\tau)\ge\lambda_l|\tau|^{-N_l}$ for $|\tau|\ge1$, and for $|\tau|\le1$ we have $b_1^\sharp(\tau)\ge\lambda_1$ and $b_l^\sharp(\tau)\ge\lambda_l\tau^2$ if $l\ne1$.
\end{lemma}

\begin{proof}
(a) Since $\nabla|u|^{1-s}=(1-s)K(u)$, the terms $p^{-s-1}(r^{1-s}-q^{1-s})$ and $(s-1)K(y)\cdot K(y-z)$ of $B^\sharp_0(y,z)$ add up to $p^{-s-1}\bigl[(1-y\cdot\nabla_y)r^{1-s}-q^{1-s}\bigr]$. We have $r^{1-s}=(pq)^{-k_-}\varpi^{1-s}$, and $y\cdot\nabla_y$ is the derivative with respect to $\log p$. So $(1-y\cdot\nabla_y)r^{1-s}=(pq)^{-k_-}(k_+-\partial_t)\varpi^{1-s}$, and after multiplication by $(pq)^s$ the two terms are $e^{-k_+t}(k_+-\partial_t)\varpi^{1-s}-e^{-t}$. The other two terms are obtained by exchanging $y$ and $z$, that is, $t$ and $-t$. The sum is \eqref{eq:beta}.

Let $|t|\le1$. Then $|t|\le\varpi\le C$ and $|\partial_t\varpi^{1-s}|=(s-1)|\sinh t|\,\varpi^{-s-1}$, so $|\beta|\le C(\varpi^{1-s}+t^2\varpi^{-s-1}+1)\le C\varpi^{1-s}$. Let $t\ge1$, $v=e^{-t}$ and $g(v,c)=(1-2cv+v^2)^{-k_-}$. Then $\varpi^{1-s}=v^{k_-}g$, and the bracket in \eqref{eq:beta} is $\frac12\bigl[\frac{g-1}v+v-v^sg\bigr]$. For $0<v\le e^{-1}$ and $|c|\le1$ the functions $g$ and $\frac{g-1}v$ and their derivatives with respect to $v$ are bounded. As $\partial_t=-v\,\partial_v$, we get $|\beta|\le Cv$. Finally $\beta$ is even in $t$, and $s-1<d$.

(b) Let $u_l(t)=\int_S\varpi^{1-s}P_l(\omega\cdot\ee)\,d\omega$ with $c=\omega\cdot\ee$. This function is even, and it is continuous, because $s-1<d-1$. In the expansion of $g(v,c)$ in powers of $v$ the coefficient of $v^n$ is a polynomial in $c$ of degree $n$ and of the parity of $n$. Hence with real numbers $\varkappa_l$, $\varkappa_0=|S|$,
\begin{equation}\label{eq:ul}
u_l(t)=\varkappa_l\,e^{-(l+k_-)|t|}+O\bigl(e^{-(l+2+k_-)|t|}\bigr)\qquad(|t|\to\infty).
\end{equation}

\emph{Step 1.} Let $U_l(\zeta)=\int_\R u_l(t)\,e^{-\zeta t}\,dt$ for $|\operatorname{Re}\zeta|<l+k_-$. We show that
\begin{equation}\label{eq:Ul}
U_l(\zeta)=C_s\,\frac{\Gamma\bigl(\frac{l+k_-+\zeta}2\bigr)\,\Gamma\bigl(\frac{l+k_--\zeta}2\bigr)}{\Gamma\bigl(\frac{l+d-k_-+\zeta}2\bigr)\,\Gamma\bigl(\frac{l+d-k_--\zeta}2\bigr)},\qquad C_s=\frac{\pi^{d/2}\,\Gamma(\frac{d+1-s}2)}{\Gamma(\frac{s-1}2)} .
\end{equation}
Both sides are analytic, so we may assume that $\zeta=i\tau$. Let $Y$, $g$ and $j_l$ be as in Step~2 of the proof of Lemma~\ref{lem:E}, and $\rho(y)=|y|^{k_--d}g(\log|y|)Y(y/|y|)$. As there, but with $R^{-k_-}=\Gamma(k_-)^{-1}\int_0^\infty u^{k_-}e^{-uR}\,\frac{du}u$ for $R=|y-z|^2$ in place of the formula for the logarithm, and with $\int_{\R^d}|\xi|^{-2k_-}e^{-|\xi|^2}\,d\xi=\frac12|S|\,\Gamma(\frac d2-k_-)$, we get
\[
\iint|y-z|^{1-s}\rho(y)\rho(z)\,dy\,dz=\frac{\Gamma(\frac d2-k_-)}{\pi^{d/2}\,\Gamma(k_-)}\int_\R\Bigl|\int_\R j_l(e^{v+t})\,e^{k_-(v+t)}g(t)\,dt\Bigr|^2dv .
\]
By \eqref{eq:mellin} for $h=\varpi^{1-s}$ and by Plancherel's theorem $U_l(i\tau)=\frac{\Gamma(\frac d2-k_-)}{\pi^{d/2}\Gamma(k_-)}\bigl|\int_0^\infty j_l(w)\,w^{k_--i\tau-1}\,dw\bigr|^2$. In every dimension $d\ge2$ we have $j_l(w)=O(w^{-\frac{d-1}2})$ as $w\to\infty$, and $0<k_-<\frac{d-1}2$. So Step~3 of that proof applies with $\zeta=-k_-+i\tau$, and the last integral is $\pi^{d/2}\,i^l\,\Gamma(\frac{l+k_--i\tau}2)/\Gamma(\frac{l+d-k_-+i\tau}2)$. As $\frac d2-k_-=\frac{d+1-s}2$, this is \eqref{eq:Ul}.

\emph{Step 2.} We show that for $\tau\ne0$
\begin{equation}\label{eq:shift}
2\pi\,b_l^\sharp(\tau)=i\tau\bigl[U_l(i\tau-k_+)-U_l(i\tau+k_+)\bigr],
\end{equation}
where $U_l$ is now defined by \eqref{eq:Ul} for all $\zeta$. By \eqref{eq:beta} $2\pi b_l^\sharp$ is the Fourier transform of $2F'$, where $F(t)=\sinh(k_+t)\,u_l(t)-|S|\sinh t$ if $l=0$ and $F(t)=\sinh(k_+t)\,u_l(t)$ if $l\ge1$; $F$ is continuous and $F'$ is integrable. If $l\ge2$, then $k_+<l+k_-$, so $F$ decays exponentially, and \eqref{eq:shift} follows by integration by parts. Let $l\in\{0,1\}$. The integral $\int_\R e^{-(l+k_-)|t|}e^{-\zeta t}\,dt$ is $2(l+k_-)/((l+k_-)^2-\zeta^2)$. By \eqref{eq:ul} the remainder $u_l-\varkappa_le^{-(l+k_-)|t|}$ has a transform that is analytic for $|\operatorname{Re}\zeta|<l+2+k_-$, and we can treat it as $u_l$ for $l\ge2$. For the main term we compute both sides of \eqref{eq:shift}. If $l=1$, then $\sinh(k_+t)\,e^{-k_+|t|}=\frac12\operatorname{sgn}(t)(1-e^{-2k_+|t|})$, and both sides are $8k_+^2\varkappa_1/(4k_+^2+\tau^2)$. If $l=0$, then $\sinh(k_+t)\,e^{-k_-|t|}-\sinh t=\frac12\operatorname{sgn}(t)(e^{-|t|}-e^{-s|t|})$, and both sides are $2|S|\tau^2\bigl[\frac1{1+\tau^2}-\frac1{s^2+\tau^2}\bigr]$.

\emph{Step 3.} The function $U_l$ is even, and it is real on the real axis. So $U_l(i\tau-k_+)$ is the complex conjugate of $U_l(k_++i\tau)$, and the right side of \eqref{eq:shift} is $2\tau\operatorname{Im}U_l(k_++i\tau)$. Since $k_-+k_+=s$ and $k_--k_+=-1$, $U_l(k_++i\tau)=C_s\Lambda_l(\tau)$. This proves \eqref{eq:bsharp}.

(c) As $b_l^\sharp$ is even, let $\tau>0$. Let $A(u)$, $u\in\R$, be a continuous branch of the argument of $\Gamma(\frac{u+i\tau}2)$. The series for $\Gamma'/\Gamma$ gives $A'(u)=\sum_{n\ge0}\frac\tau{(2n+u)^2+\tau^2}$. So up to a multiple of $2\pi$ the argument of $\Lambda_l(\tau)$ is
\begin{equation}\label{eq:arg}
\Theta_l=A(l+s)-A(l-1)-A(l+d+1)+A(l+d-s)=\sum_{n\ge0}\bigl[\Upsilon(2n+l-1)-\Upsilon(2n+l+d-s)\bigr]
\end{equation}
with $\Upsilon(u)=\int_u^{u+s+1}\frac{\tau\,dv}{v^2+\tau^2}$. The function $\Upsilon$ is positive, and it is strictly decreasing on $[-1,\infty)$, because there the midpoint of the interval of integration is positive. Hence $\Theta_l>0$. As $s+1\le4$, we have $\Upsilon(u)\le\arctan\frac{u+4}\tau-\arctan\frac u\tau$. For $u=2n+l-1$, $n\ge0$, the sum of the right sides telescopes, and
\begin{equation}\label{eq:pi}
\Theta_l<\sum_{n\ge0}\Upsilon(2n+l-1)\le\pi-\arctan\frac{l-1}\tau-\arctan\frac{l+1}\tau\le\pi .
\end{equation}
So $\operatorname{Im}\Lambda_l(\tau)=|\Lambda_l(\tau)|\sin\Theta_l>0$.

Since $b_l^\sharp$ is continuous, it remains to consider $\tau\to\infty$ and $\tau\to0$. Let $\tau\to\infty$. By Stirling's formula $|\Lambda_l(\tau)|\,\tau^{d+1-s}$ has a positive limit. All terms of the last sum in \eqref{eq:arg} are positive, and the one with $n=0$ is at least $c\,\tau^{-3}$ with $c=c(d,s,l)>0$. If $m$ is an integer with $2m\ge d+1-s$, then $\Upsilon(2n+l+d-s)\ge\Upsilon(2(n+m)+l-1)$, so $\Theta_l\le\sum_{n<m}\Upsilon(2n+l-1)\le4m/\tau$. Hence $\sin\Theta_l\ge c\,\tau^{-3}$ for large $\tau$. Let $\tau\to0$. If $l=1$, then $\Gamma(-\frac{i\tau}2)=\frac{2i}\tau\Gamma(1-\frac{i\tau}2)$, and $b_1^\sharp(\tau)$ has a positive limit. If $l\ge2$, then $\Lambda_l(0)>0$, and $\Theta_l/\tau$ has a positive limit. If $l=0$, then $\Lambda_0(0)\ne0$, by \eqref{eq:pi} $\pi-\Theta_0\ge\sum_{n\ge0}\Upsilon(2n+d-s)\ge c\,\tau$, and $\Theta_0\ge\Upsilon(-1)-\Upsilon(d-s)\to\pi$. So $\sin\Theta_l\ge c\,\tau$ for small $\tau$ if $l\ne1$.
\end{proof}

\begin{proposition}\label{prop:small}
Let $1<s<3$, $s\ne2$ and $s<d$. There are $\varrho_0\in(0,1]$ and a constant $C$, which depend only on $d$ and $s$, such that for every measure $\nu$ with bounded support and growth $\Lambda<\infty$ and every $\delta>0$
\[
W_\delta(\nu)\le C\Bigl(\sum_m\int|T_{K_{1m},\varrho_0\delta}\nu|^2\,d\nu+\Lambda^2\nu(\R^d)\Bigr).
\]
\end{proposition}

\begin{proof}
By Lemma~\ref{lem:sharp}(a) and $r^2=pq\,\varpi^2$ we have $|B^\sharp_x(y,z)|\le C\,p^{-s-1}r^{1-s}$ if $e^{-1}\le p/q\le e$, and $|B^\sharp_x(y,z)|\le C\,(pq)^{-s}\min\{p/q,\,q/p\}$ otherwise. These are the bounds in Lemma~\ref{lem:sizeB}(a) without the sines. So parts (b)--(d) of that lemma hold for $B^\sharp$ in place of $B$, with the same proof, in which the growth of $\nu$ replaces Lemma~\ref{lem:lines}(b). Let $\cQ^\sharp_{x,\delta}(\nu)$ be the integral \eqref{eq:Q} with $B^\sharp$ in place of $B$.

\emph{Positivity.} We claim that \eqref{eq:squares} holds with $\cQ^\sharp_{x,\delta}$ and $b_l^\sharp$ in place of $\cQ_{x,\delta}$ and $b_l$. Let $x=0$. For densities $\rho$ as in Step~1 of the proof of Proposition~\ref{prop:kernel}(b) we have $\iint B^\sharp_0(y,z)\rho(y)\rho(z)\,dy\,dz=\sum_{l,m}\int b_l^\sharp(\tau)\,\bigl|\int|y|^{-s-i\tau}Y_{lm}(y/|y|)\rho(y)\,dy\bigr|^2d\tau$ by \eqref{eq:mellin} with $h=\beta$. The passage to $\nu$ is the same as in Step~2 there, with the following bound for the kernel: if $|y|,|z|\ge\frac\delta2$, then $|B^\sharp_0(y,z)|\le C(\delta)(1+|y-z|^{1-s})$. The averages of $|y-z+v-w|^{1-s}$ are at most $C|y-z|^{1-s}$, because $s-1<d$, and $\iint|y-z|^{1-s}\,d\nu'd\nu'<\infty$, because $\nu'$ is finite and has growth of order $s>s-1$.

\emph{Conclusion.} In the proof of Corollary~\ref{cor:lower} we replace \eqref{eq:squares} by this inequality and Lemma~\ref{lem:positive} by Lemma~\ref{lem:sharp}(c). We get $W_\delta(\nu)\le C\bigl(\int\cQ^\sharp_{x,\delta_1}(\nu)\,d\nu(x)+\Lambda^2\nu(\R^d)\bigr)$ with $\delta_1=\varrho_0\delta$ and some $\varrho_0\in(0,1]$. As in the proof of Lemma~\ref{lem:trunc}, the integral of $\cQ^\sharp_{x,\delta_1}(\nu)$ differs from $\frac{2(s-1)}3\iiint_{U_{\delta_1}}\Sigma_F\,d\nu^3$, $F(c)=c$, by at most $C\Lambda^2\nu(\R^d)$. The last triple integral is estimated as in the proof of Lemma~\ref{lem:finite}, with $F=P_1$ in place of $G_n$; only the kernels $K_{1m}$ occur.
\end{proof}

With Proposition~\ref{prop:small} in place of Proposition~\ref{prop:ineq} the proof in Section~\ref{s:proof} gives Theorem~\ref{thm:finite} for $1<s<3$, with $D=1$.

\section{Dual certificates}\label{s:dual}""")

fix("Section on the case s<=3 of Proposition 1.5",
r"""Let $B^\sharp_x(y,z)$ be the kernel in \cite[(1.2)]{RSF} for the order $s$. It is symmetric in $y$ and $z$, homogeneous of degree $-2s$, a continuous function of $p,q,r$ for distinct points, and its vertex sum is $2(s-1)\Sigma_F$ with $F(c)=c$. On $\R\times S$, in the coordinates of Section~\ref{ss:int}, its absolute value is at most $C\varpi^{1-s}$ for $|t|\le1$ and at most $Ce^{-|t|}$ for $|t|\ge1$ \cite[Lemma~2.1]{RSF}. Its transforms are the multipliers in \cite[(1.3)]{RSF}, multiplied by $2\pi$; to see this, compare \cite[(1.5)]{RSF} with \eqref{eq:mellin} for the densities $|y|^{s-d}g(\log|y|)Y_{lm}(y/|y|)$, $g\in C_c^\infty(\R)$. By \cite[Theorem~1.2 and Corollary~1.3(a)]{RSF} these are positive for $\tau\ne0$, because $s\le3$. So we can repeat""",
r"""Let $B^\sharp_x(y,z)$ be the kernel \eqref{eq:Bsharp}. Its vertex sum is $2(s-1)\Sigma_F$ with $F(c)=c$. On $\R\times S$, in the coordinates of Section~\ref{ss:int}, it is the function $\beta$ in Lemma~\ref{lem:sharp}. So its absolute value is at most $C\varpi^{1-s}$ for $|t|\le1$ and at most $Ce^{-|t|}$ for $|t|\ge1$, and its transforms $2\pi b_l^\sharp$ are positive for $\tau\ne0$. So we can repeat""")

if __name__ == "__main__":
    t = open(sys.argv[1], encoding="utf-8").read()
    for name, old, new in FIX:
        k = t.count(old)
        print(f"{name}: occurs {k} time(s)")
        assert k == 1
    for name, old, new in FIX:
        assert t.count(old) == 1, name
        t = t.replace(old, new)
    open(sys.argv[2], "w", encoding="utf-8").write(t)
