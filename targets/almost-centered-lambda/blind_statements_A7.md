Curated by Paata Ivanisvili

# Statements to be proved or refuted (level 1), seventh file: the endpoint for balls in every dimension $n\ge3$

This file contains statements only. A reader should be able to prove or refute them from this file alone.

**Notation.** $n\ge3$, $p=\frac n{n-2}$. For $0\le f\in L^p(\mathbb R^n)$ and $0\le\lambda\le1$, $M_\lambda f(x)$ is the supremum of the means of $f$ over all balls $B(w,r)$, $r>0$, with $|x-w|\le\lambda r$. $A_rf(x)$ is the mean of $f$ over $B(x,r)$, $F=M_\lambda f$, $g=F-f$. $c_n,c,C>0$ depend only on $n$.

**Theorem.** $\|M_\lambda f\|_p^p\ge(1+c_n\lambda)\|f\|_p^p$ for all $0\le f\in L^p(\mathbb R^n)$, $0\le\lambda\le1$, $p=\frac n{n-2}$. (So the best constant $1+\varepsilon$ in $\|M_\lambda f\|_p\ge(1+\varepsilon)\|f\|_p$ satisfies $c_n'\lambda\le\varepsilon\le(1+\lambda)^n-1$.)

For $n=3$ this is the theorem of the sixth file. New is $n\ge4$.

**Intermediate statements** (optional; they are used in the constructor's proof, and each can be checked separately). In both, $f,g\ge0$ are continuous functions on $\mathbb R^n$, $f$ is bounded, and $A_rf(z)\le f(z)+g(z)$ for all $z\in\mathbb R^n$ and $r>0$.

*Statement 1 (peaks).* Let $\delta:\mathbb R^n\to(0,\infty)$ be 1-Lipschitz, $0<\epsilon\le\frac12$, $x\in\mathbb R^n$, $D>0$, and $\delta\le12D$ on $B(x,11D)$. Let $Tf(z)=A_{\epsilon\delta(z)}f(z)$. Then
$$\int_{B(x,3D)}\frac{(f-Tf)_+}{\delta^2}\,dz\ \le\ C\epsilon^2D^{n-2}A_Df(x)+C\int_{B(x,11D)}\frac g{\delta^2}\,dz .$$

*Statement 2 (additivity of fluxes).* Let $\Lambda\ge1$, $L=2\Lambda+1$. There are $c_*,C_*>0$, depending only on $n$ and $\Lambda$, such that the following is true. Let $x\in\mathbb R^n$, $d>0$, $0<t\le\frac d{4L}$, and let $Y\subset\overline B(x,d)$ be a finite set with $|y-y'|\ge2Lt$ for different $y,y'\in Y$. Then
$$A_{2d}f(x)\ \ge\ c_*\Bigl(\frac td\Bigr)^{n-2}\sum_{y\in Y}\bigl(A_tf(y)-A_tA_{\Lambda t}A_{\Lambda t}f(y)\bigr)-C_*d^{2-n}\int_{B(x,20d)}\frac{g(w)\,dw}{\max(\operatorname{dist}(w,Y),t)^2}.$$

**What may be used** (result of an earlier file of this target, stated here for completeness). There are $\lambda_0>0$ and, for $0\le\lambda\le\lambda_0$, a number $\beta$ with $c\lambda\le\beta\le C\lambda$ such that, with $b(x,r)=|\mathbb S^{n-1}|^{-1}\int_{r/e<|y-x|<r}f(y)|y-x|^{-2}dy$, for all $x\in\mathbb R^n$, $r>0$, $R\ge e^2r$:
$$b(x,er)\le C\Bigl(\frac rR\Bigr)^\beta b(x,R)+C\int_{r<|y-x|<R}\frac{g(y)}{|y-x|^2}\Bigl(\frac r{|y-x|}\Bigr)^\beta dy .$$
The upper bound $(1+\lambda)^n-1$ is known (first file, §6).

**What is not claimed:** any value of the constants; the dependence of $c_n$ on $n$; bodies other than balls (and, by linear invariance, ellipsoids).
