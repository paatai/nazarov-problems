Curated by Paata Ivanisvili

Text of O1 (second proof of h_{1,d} = c_d/2), replaces lines 664-683 of main.tex.

```latex
For $y\ge0$ let $w(y)$ be the length of the interval $\{x:F(x)\ge y\}$, and let $a=\max F$. Then $\mathcal J(F)=\int_0^a(y-\gamma)\,y^{d-2}\,w(y)\dd y$. The function $w$ is concave on $[0,a]$, $w(0)=2$, and $w(y)\le2\sqrt{1-y^2}$. As $\gamma=\frac{d\,\eta}{d+1}$,
\[
\int_0^\eta(y-\gamma)\,y^{d-1}\dd y=0,\qquad\int_0^\eta(y-\gamma)\,y^{d-2}\dd y=-\frac{\eta^d}{(d-1)d(d+1)} .
\]
Let $\gamma<a'\le\eta$, and let $\phi\ge0$ be a concave function on $[0,a']$. Then $\phi(y)/y$ does not increase, so $(y-\gamma)\bigl(\frac{\phi(y)}y-\frac{\phi(\gamma)}\gamma\bigr)\le0$, and
\begin{equation}\label{e:phiy}
\int_0^{a'}(y-\gamma)\,y^{d-2}\phi(y)\dd y\le\frac{\phi(\gamma)}\gamma\int_0^{a'}(y-\gamma)\,y^{d-1}\dd y\le0 .
\end{equation}
If $a\le\gamma$, then $\mathcal J(F)\le0$ is clear; if $\gamma<a\le\eta$, it is \eqref{e:phiy} for $\phi=w$, $a'=a$. Let $a>\eta$, and let $\ell$ be the affine function with $\ell(0)=2$, $\ell(\eta)=w(\eta)$. By \eqref{e:phiy} for $\phi=w-\ell$, $a'=\eta$,
\[
\int_0^\eta(y-\gamma)\,y^{d-2}w(y)\dd y\le\int_0^\eta(y-\gamma)\,y^{d-2}\ell(y)\dd y=-\frac{2\,\eta^d}{(d-1)d(d+1)} ,
\]
whatever $w(\eta)$ is. For $y\ge\eta$ we use $w(y)\le2\sqrt{1-y^2}$. By \eqref{e:cn} for $n=d$ we get $\mathcal J(F)\le0$. There is equality for the function $F_0$ for which $Q_{F_0}$ is the convex hull of $[-1,1]\times\{0\}$ and $\{x^2+y^2\le1,\ y\ge\eta\}$.\qed
```
