Curated by Paata Ivanisvili

# Statements to be proved or refuted (level 1), fourth file: the order in $\lambda$ for bodies other than balls

This file contains statements only. A reader should be able to prove or refute them from this file alone.

## 1. Notation

- $K\subset\mathbb R^n$ is a centrally symmetric convex body, $\|\cdot\|_K$ its norm, $A_rf(x)=|rK|^{-1}\int_{x+rK}f$, and for $0\le\lambda\le1$, $f\ge0$: $M_\lambda f(x)=\sup\{A_rf(a):\ r>0,\ \|x-a\|_K\le\lambda r\}$. $M_0$ is the centred maximal operator of $K$.
- $\varepsilon^*_K(p,\lambda)$ is the largest $\varepsilon\ge0$ with $\|M_\lambda f\|_p\ge(1+\varepsilon)\|f\|_p$ for all $0\le f\in L^p(\mathbb R^n)$, $1<p<\infty$.
- $p_0(K)=\sup\{p\in(1,\infty):\varepsilon^*_K(p,0)>0\}\in[1,\infty]$.
- $\mathcal S_K$ is the set of all $F:\mathbb R^n\to[0,\infty]$ in $L^1_{\rm loc}$ with $A_rF\le F$ almost everywhere for every $r>0$. For $F\in\mathcal S_K$ put $\hat F(x)=\lim_{r\to0}A_rF(x)$.

## 2. Statements

**Theorem 1 (smooth bodies).** Let the boundary of $K$ be of class $C^3$ and let $p>p_0(K)$. Then there are constants $0<c\le C<\infty$, depending only on $K$ and $p$, with $c\lambda^2\le\varepsilon^*_K(p,\lambda)\le C\lambda^2$ for all $0<\lambda\le1$.
(For $p<p_0(K)$ one has $\varepsilon^*_K(p,\lambda)\ge\varepsilon^*_K(p,0)>0$ for all $\lambda$.)

**Theorem 2 (polytopes).** Let $K$ be a polytope and let $p>p_0(K)$. Then there are constants $0<c\le C<\infty$, depending only on $K$ and $p$, with $c\lambda^2\le\varepsilon^*_K(p,\lambda)\le C\lambda^2\log\frac2\lambda$ for all $0<\lambda\le1$.

**Proposition 3 (fixed points of $M_0$).** (a) For $F\in\mathcal S_K$ the limit $\hat F(x)$ exists in $[0,\infty]$ for every $x$, $\hat F=F$ a.e., and $A_rF(x)\le\hat F(x)$ for all $x$ and $r>0$.
(b) Let $\partial K$ be of class $C^3$ and $0<\theta<1$. There are $C<\infty$ and $\lambda_0>0$, depending only on $K,\theta$, such that $M_\lambda(F^\theta)(x)\le(1+C\lambda^2)\hat F(x)^\theta$ for all $F\in\mathcal S_K$, $x\in\mathbb R^n$ and $0\le\lambda\le\lambda_0$.
(c) If $K$ is a polytope, the same holds with $\lambda^2\log\frac1\lambda$ in place of $\lambda^2$, for $0<\lambda\le\lambda_0<1$.

## 3. What may be used

- The lower bound $\varepsilon^*_K(p,\lambda)\ge c(n,p)\lambda^2$ for all $K$, $1<p<\infty$, $0<\lambda\le1$ (first file of this target).
- $\varepsilon^*_K(p,1)<\infty$; the boundedness of $M_1$ on $L^p(\mathbb R^n)$, $1<p<\infty$.
- Classical potential theory; the regularity of the distance function near a $C^3$ boundary; Hoffman's error bound for systems of linear inequalities.

## 4. What is not claimed

- That the logarithm in Theorem 2 is necessary. - Bodies that are neither $C^3$ nor polytopes. - The order at $p=p_0(K)$.
