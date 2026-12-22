# Curated by Paata Ivanisvili
# Paper audit 1 of paper/bergman-angular-mass-sectors. OPTIONAL additions A (they need a second check):
#   A1  Theorem 2(a) for all holomorphic f with f(0)=0, also of infinite norm (new Remark after Remark 4.1)
#   A2  the inequality in the half-plane fails also for q = 2+beta (end of Remark 4.1)
# Usage: python3 make_optional_a.py <old main.tex> <new main.tex>
# Every old text must occur exactly once. The script and the diff can be used before or after fixes.diff.
import sys

FIXES = [
    ("A1", r"""it holds exactly for $\eps>\pi\bigl(1-\frac{2+\beta}{2p}\bigr)$.
""", r"""it holds exactly for $\eps>\pi\bigl(1-\frac{2+\beta}{2p}\bigr)$. The hypothesis $f\in A^p_\beta$ in~(a) can be omitted: if $f$ is holomorphic in $\D$, $f(0)=0$ and $m(f;\D)=\infty$, then \eqref{e:cond} implies $m\bigl(f;f^{-1}(\Sigma_\eps)\bigr)=\infty$ (Remark~\ref{r:infinite}).
"""),
    ("A2", r"""So the inequality in $\H$ fails for this $F$. This explains the threshold in \eqref{e:cond}.
\end{remark}
""", r"""So the inequality in $\H$ fails for this $F$. This explains the threshold in \eqref{e:cond}.

The inequality in $\H$ fails also for $q=2+\beta$. Let $\alpha<s<\min\{2,\frac32\alpha\}$ and $F_s(w)=-(1-iw)^{-s}$, and write $1-iw=\tau e^{i\phi}$. Then $\tau>1$, $|\phi|<\frac\pi2$, $\im w=\tau\cos\phi-1$, and $F_s(w)\in\Sigma_\eps$ if and only if $s|\phi|>\pi-\eps=\frac{\alpha\pi}2$. In this case $|\phi|>\frac\pi3$ and
\[
0<\im w<\tau\cos\phi\le\tau\Bigl(\frac\pi2-|\phi|\Bigr)\le\frac{\pi\tau}{2s}(s-\alpha) .
\]
With $\im w$ as a variable in place of $\phi$ we see that the integral of $|F_s|^p(\im w)^\beta$ over $F_s^{-1}(\Sigma_\eps)$ is at most
\[
C\int_1^\infty\tau^{-sp}\bigl(\tau(s-\alpha)\bigr)^{1+\beta}\,d\tau=\frac{C(s-\alpha)^{1+\beta}}{sp-2-\beta} ,
\]
where $C$ does not depend on $s$. The integral over $\H$ is finite, because $sp>q=2+\beta$, and the points with $\tau\ge4$ and $|\phi|\le\frac\pi4$ show that it is at least $c/(sp-2-\beta)$. So the quotient of the two integrals tends to $0$ as $s\to\alpha$. Altogether, the inequality in $\H$ holds if and only if \eqref{e:cond} does.
\end{remark}

\begin{remark}[functions of infinite norm]\label{r:infinite}
\emph{Assume \eqref{e:cond}. If $f$ is holomorphic in $\D$, $f(0)=0$ and $m(f;\D)=\infty$, then $m(f;E)=\infty$ for $E=f^{-1}(\Sigma_\eps)$.} Indeed, Theorem~\ref{t:weights}(a) for the function $z\mapsto f(\rho z)$, $0<\rho<1$, and the substitution $w=\rho z$ give
\[
I(\rho):=\int_{\D_\rho\cap E}|f(w)|^p\Bigl(1-\frac{|w|^2}{\rho^2}\Bigr)^\beta\dA(w)\ge\delta\int_{\D_\rho}|f(w)|^p\Bigl(1-\frac{|w|^2}{\rho^2}\Bigr)^\beta\dA(w) .
\]
If $\beta\ge0$, let $\rho\to1$ and use monotone convergence. If $\beta<0$, then the right-hand side is at least $\delta\int_{\D_\rho}|f|^p(1-|w|^2)^\beta\dA$, so that $I(\rho)\to\infty$ as $\rho\to1$. On the other hand, let $0<s<\frac14$, $w\in\D$ and $d=1-|w|$. For $|w|<\rho$ we have $1-\frac{|w|^2}{\rho^2}\ge\rho-|w|$. If $d\ge4s$ and $1-2s\le\rho\le1-s$, then $\rho-|w|\ge\frac d2$. If $d<4s$, then
\[
\frac1s\int_{1-2s}^{1-s}(\rho-|w|)^\beta\,\one_{\{|w|<\rho\}}\,d\rho\le\frac1s\int_0^dx^\beta\,dx=\frac{d^{1+\beta}}{(1+\beta)s}\le\frac{4d^\beta}{1+\beta} .
\]
By Tonelli's theorem the mean value of $I$ over $[1-2s,1-s]$ is at most $C\int_E|f|^p(1-|w|)^\beta\dA\le C'm(f;E)$, where $C$ and $C'$ depend only on $\beta$. Let $s\to0$.
\end{remark}
"""),
]


def main():
    src, dst = sys.argv[1:3]
    s = open(src, encoding="utf8").read()
    for tag, old, new in FIXES:
        n = s.count(old)
        assert n == 1, (tag, n, old[:80])
        s = s.replace(old, new)
    open(dst, "w", encoding="utf8").write(s)


main()
