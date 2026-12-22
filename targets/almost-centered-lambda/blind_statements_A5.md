Curated by Paata Ivanisvili

# Statements to be proved or refuted (level 1), fifth file: the endpoint $p=\frac n{n-2}$ for balls

This file contains statements only. A reader should be able to prove or refute them from this file alone.

**Notation.** $n\ge3$, $p_0=\frac n{n-2}$, $q=\frac2{n-2}$, $B$ the unit ball of $\mathbb R^n$. For $0\le f\in L^{p_0}(\mathbb R^n)$ and $0\le\lambda\le1$, $M_\lambda f(x)$ is the supremum of the means of $f$ over all balls $B(a,r)$, $r>0$, with $|x-a|\le\lambda r$; $F=M_\lambda f$, $g=F-f$. For $x\in\mathbb R^n$, $r>0$ let $b(x,r)=|\mathbb S^{n-1}|^{-1}\int_{r/e<|y-x|<r}f(y)|y-x|^{-2}dy$. $C,c>0$ are constants that depend only on $n$.

**Theorem 1.** There are $\lambda_0\in(0,1]$ and, for $0\le\lambda\le\lambda_0$, a number $\beta=\beta(\lambda,n)$ with $c\lambda\le\beta\le C\lambda$, such that for all $0\le f\in L^{p_0}$, $x\in\mathbb R^n$, $r>0$, $R\ge e^2r$
$$b(x,er)\le C\Bigl(\frac rR\Bigr)^\beta b(x,R)+C\int_{r<|y-x|<R}\frac{g(y)}{|y-x|^2}\Bigl(\frac r{|y-x|}\Bigr)^\beta dy .$$

**Corollary 2.** For all $0\le f\in L^{p_0}(\mathbb R^n)$: $\ \sup_{x,r}\bigl(r^{n-2}|B(x,r)|^{-1}\int_{B(x,r)}f\bigr)^{p_0}\le C\bigl(\|M_0f\|_{p_0}^{p_0}-\|f\|_{p_0}^{p_0}\bigr)$.

**Theorem 3.** If $0\le f\in L^{p_0}(\mathbb R^n)$ is radial and non-increasing in $|x|$, then $\|M_\lambda f\|_{p_0}^{p_0}\ge(1+c\lambda)\|f\|_{p_0}^{p_0}$ for $0\le\lambda\le1$. For every $\lambda\in[0,1]$ and $\eta>0$ there is a non-zero $f$ in this class with $\|M_\lambda f\|_{p_0}\le((1+\lambda)^n+\eta)\|f\|_{p_0}$.

**What is not claimed:** the lower bound $c\lambda$ for functions that are not radial and non-increasing.
