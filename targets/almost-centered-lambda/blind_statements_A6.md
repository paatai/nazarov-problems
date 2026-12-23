Curated by Paata Ivanisvili

# Statements to be proved or refuted (level 1), sixth file: the endpoint for balls in dimension three

This file contains statements only. A reader should be able to prove or refute them from this file alone.

**Notation.** For $0\le f\in L^3(\mathbb R^3)$ and $0\le\lambda\le1$, $M_\lambda f(x)$ is the supremum of the means of $f$ over all balls $B(w,r)$, $r>0$, with $|x-w|\le\lambda r$. $A_rf(x)$ is the mean of $f$ over $B(x,r)$, $F=M_\lambda f$, $g=F-f$. $c,C>0$ are absolute constants.

**Theorem.** $\|M_\lambda f\|_3^3\ge(1+c\lambda)\|f\|_3^3$ for all $0\le f\in L^3(\mathbb R^3)$, $0\le\lambda\le1$. (So for $n=3$, $p=\frac n{n-2}=3$ the best constant $1+\varepsilon$ in $\|M_\lambda f\|_3\ge(1+\varepsilon)\|f\|_3$ satisfies $c'\lambda\le\varepsilon\le(1+\lambda)^3-1$.)

**Intermediate statement (additivity of fluxes at a point).** Let $\Lambda\ge2$, $\eta\in(0,1)$. There are $C_4,C_5,C_6,\kappa_0,c_4>0$ that depend only on $\Lambda,\eta$, such that for all $0\le f\in C_c(\mathbb R^3)$ and $\lambda\in[0,1]$ the following is true. Let $z\in\mathbb R^3$, $0<d_1<\dots<d_M$, $d_{l+1}\ge C_5d_l$, $0<s_l\le d_l/C_4$, and let $Y_l\subset B(z,d_l)$ be finite non-empty sets with $|y-y'|\ge2(2\Lambda+1)s_l$ for different $y,y'\in Y_l$, such that for all $l$ and $y\in Y_l$
$$A_{s_l}f(y)-A_{s_l}A_{\Lambda s_l}A_{\Lambda s_l}f(y)\ge\eta A_{s_l}f(y),\qquad\int_{|x-y|<C_6d_l}\frac{g(x)\,dx}{\max(|x-y|,s_l)^2}\le\kappa_0\,s_lA_{s_l}f(y).$$
Then $\displaystyle F(z)\ge c_4\sum_{l=1}^M\sum_{y\in Y_l}\frac{s_l}{d_l}A_{s_l}f(y)$. (The constant does not depend on $M$, on the number of points or on the ratios $s_l/d_l$.)

**What may be used** (results of earlier files of this target, stated here for completeness).
1. There are $\lambda_0>0$ and, for $0\le\lambda\le\lambda_0$, $\beta$ with $c\lambda\le\beta\le C\lambda$ such that, with $b(x,r)=\frac1{4\pi}\int_{r/e<|y-x|<r}f(y)|y-x|^{-2}dy$, for all $x$, $r>0$, $R\ge e^2r$: $\ b(x,er)\le C(\frac rR)^\beta b(x,R)+C\int_{r<|y-x|<R}g(y)|y-x|^{-2}(\frac r{|y-x|})^\beta dy$.
2. $(\frac32)^{1/3}\|f\|_3\le\|M_0f\|_3+C\bigl(\int_0^\infty\int(\sqrt\tau|\nabla e^{\tau\Delta/2}f|)^3dx\frac{d\tau}\tau\bigr)^{1/3}$.

**What is not claimed:** the order $\lambda$ at $p=\frac n{n-2}$ for $n\ge4$; any value of the constants.
