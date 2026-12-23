Curated by Paata Ivanisvili

# Statements to be proved or refuted (level 1), third file: a gain for the almost centred maximal operators that does not depend on the dimension

This file contains statements only. A reader should be able to prove or refute them from this file alone.

## 1. Notation

- $K\subset\mathbb R^n$ is a centrally symmetric convex body (compact, convex, non-empty interior, $K=-K$), $\|\cdot\|_K$ the norm with unit ball $K$, $|E|$ Lebesgue measure.
- For $0\le\lambda\le1$ and $0\le f\in L^1_{\rm loc}(\mathbb R^n)$
$$M_\lambda f(x)=M^K_\lambda f(x)=\sup\Bigl\{\frac1{|rK|}\int_{a+rK}f:\ r>0,\ a\in\mathbb R^n,\ \|x-a\|_K\le\lambda r\Bigr\}.$$
- "Constant depending only on $p$" means: independent of $n$, $K$, $\lambda$ and $f$.

## 2. Statements

**Theorem 1.** For every $1<p<\infty$ there is a constant $c_p>0$, depending only on $p$, such that for every $n\ge1$, every centrally symmetric convex body $K\subset\mathbb R^n$, every $\lambda\in(0,1]$ and every $0\le f\in L^p(\mathbb R^n)$
$$\|M^K_\lambda f\|_p^p\ \ge\ \bigl(1+c_p\,\lambda^{2\max(p,4)}\bigr)\,\|f\|_p^p .$$
In particular, for fixed $\lambda\in(0,1]$ and $p>1$ the best constant in $\|M_\lambda^Kf\|_p\ge(1+\varepsilon)\|f\|_p$ is bounded from below by a positive number that does not depend on the dimension and on the body.

**Theorem 2.** For every $4\le p<\infty$ there is $c_p>0$, depending only on $p$, such that for all $n$, $K$, $\lambda\in(0,1]$ and $0\le f\in L^p(\mathbb R^n)$
$$\|M^K_\lambda f-f\|_p\ \ge\ c_p\,\lambda^2\,\|f\|_p .$$

## 3. What may be used

Standard facts with constants that do not depend on the dimension, for instance:
- Stein's maximal theorem for the heat semigroup: $\|\sup_{\tau>0}|e^{\tau\Delta/2}g|\,\|_p\le C_p\|g\|_p$, $1<p\le\infty$.
- Borell's lemma: if $w$ is uniformly distributed on a convex body and $B$ is a linear map into a Euclidean space, then $(E|Bw|^p)^{1/p}\le C_p(E|Bw|^2)^{1/2}$ for $p\ge2$.
- One-dimensional marginals of the uniform measure on a symmetric convex body are even and log-concave (Brunn).

No covering theorem and no maximal theorem for the averages over dilates of $K$ is needed.

## 4. What is not claimed

- The best dependence on $\lambda$ or on $p$.
- Anything for $\lambda=0$.
