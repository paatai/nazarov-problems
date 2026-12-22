Curated by Paata Ivanisvili

# Statements to be proved or refuted (level 1): lower $L^p$ bounds for almost centred maximal operators, the dependence on $\lambda$

This file contains statements only. A reader should be able to prove or refute them from this file alone.

## 1. Notation

- $K\subset\mathbb R^n$ is a centrally symmetric convex body (compact, convex, non-empty interior, $K=-K$), $\|\cdot\|_K$ the norm with unit ball $K$, $|E|$ Lebesgue measure.
- For $0\le\lambda\le1$ and $0\le f\in L^1_{\rm loc}(\mathbb R^n)$
$$M_\lambda f(x)=M^K_\lambda f(x)=\sup\Bigl\{\frac1{|rK|}\int_{a+rK}f:\ r>0,\ a\in\mathbb R^n,\ \|x-a\|_K\le\lambda r\Bigr\}.$$
So $M_0$ is the centred and $M_1$ the uncentered maximal operator of $K$.
- For $1<p<\infty$ let $\varepsilon^*_K(n,p,\lambda)$ be the largest $\varepsilon\ge0$ with $\|M_\lambda f\|_p\ge(1+\varepsilon)\|f\|_p$ for all $0\le f\in L^p(\mathbb R^n)$; for the Euclidean ball write $\varepsilon^*_{\rm ball}(n,p,\lambda)$.

## 2. Statements

**Theorem 1 (lower bound, all bodies, all exponents).** Let $n\ge1$ and $1<p<\infty$. There is a constant $c=c(n,p)>0$ such that for every centrally symmetric convex body $K\subset\mathbb R^n$, every $\lambda\in(0,1]$ and every $0\le f\in L^p(\mathbb R^n)$
$$\|M_\lambda f\|_p^p\ \ge\ (1+c\,\lambda^2)\,\|f\|_p^p .$$

**Theorem 2 (the order is $\lambda^2$ for balls).** Let $K$ be the Euclidean ball, $n\ge3$ and $p>\frac n{n-2}$. There are constants $0<c_1<c_2$, depending only on $n$ and $p$, such that
$$c_1\lambda^2\ \le\ \varepsilon^*_{\rm ball}(n,p,\lambda)\ \le\ c_2\lambda^2\qquad\text{for all }0<\lambda\le1 .$$

**Proposition 3 (the endpoint).** Let $K$ be the Euclidean ball, $n\ge3$, $p=\frac n{n-2}$. There is $c=c(n)>0$ with $c\,\lambda^2\le\varepsilon^*_{\rm ball}(n,p,\lambda)\le(1+\lambda)^n-1$ for all $0<\lambda\le1$.

## 3. What may be used

- Standard measure theory, the Lebesgue differentiation theorem, the Vitali covering lemma for homothets of a convex body, the boundedness of $M_1$ on $L^p(\mathbb R^n)$ for $1<p<\infty$.
- The fact that every $K$ has a linear image $LK$ with $B\subset LK\subset nB$, $B$ the Euclidean unit ball.
- Elementary properties of superharmonic functions.

## 4. What is not claimed

- The dependence of the constants on $n$ and $p$.
- The exact order at the endpoint $p=\frac n{n-2}$.
- For bodies other than balls (and ellipsoids): that the order $\lambda^2$ is sharp.
