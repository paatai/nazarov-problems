Curated by Paata Ivanisvili

# Statements to be proved or refuted (level 1): the uncentered maximal function over Euclidean balls, sharp lower bounds in every dimension

This file contains statements only. A reader should be able to prove or refute them from this file alone.

## 1. Notation

- $n\ge1$; $|E|$ is Lebesgue measure on $\mathbb R^n$; $B(a,\rho)$ is the open and $\bar B(a,\rho)$ the closed Euclidean ball. "Ball" always means a ball of positive finite radius.
- For $0\le f\in L^1_{\rm loc}(\mathbb R^n)$: $Mf(x)=\sup\{|B|^{-1}\int_Bf:\ B\text{ a closed ball},\ x\in B\}$, the uncentered maximal function over Euclidean balls.
- For a centrally symmetric convex body $K\subset\mathbb R^n$ (compact, convex, non-empty interior, $K=-K$): $M^Kf(x)=\sup\{|S|^{-1}\int_Sf:\ S=a+rK\ni x,\ a\in\mathbb R^n,\ r>0\}$. So $M=M^K$ for the closed unit ball $K$. Put
$$c_K(n,p)=\inf\Bigl\{\frac{\|M^Kf\|_p^p}{\|f\|_p^p}:\ 0\le f\in L^p(\mathbb R^n),\ f\ne0\Bigr\},\qquad 1<p<\infty .$$

## 2. Statements

**Theorem 1 (every open set is an exact fractional union of balls that touch its complement).** Let $U\subset\mathbb R^n$ be a bounded non-empty open set. There is a finite Borel measure $m$ on the set $\{(a,\rho):\rho>0,\ B(a,\rho)\subset U,\ \partial B(a,\rho)\cap(\mathbb R^n\setminus U)\ne\emptyset\}$ such that $m$ has total mass $|U|$ and
$$\int\frac{\mathbf 1_{B(a,\rho)}(y)}{|B(a,\rho)|}\,dm(a,\rho)=1\qquad\text{for almost every }y\in U .$$

**Theorem 2 (level sets, constant one).** For every $n\ge1$, every $0\le f\in L^1_{\rm loc}(\mathbb R^n)$ and every $t>0$
$$\int_{\{Mf>t\}}f\,dx\ \le\ t\,\bigl|\{Mf>t\}\bigr| .$$

**Theorem 3 (sharp constants).**
(a) For Euclidean balls, for every $n\ge1$ and $1<p<\infty$: $\ c_{\rm ball}(n,p)=\dfrac p{p-1}$. That is, $\|Mf\|_p\ge(\frac p{p-1})^{1/p}\|f\|_p$ for all $0\le f\in L^p(\mathbb R^n)$, and the constant is the best possible in every dimension.
(b) For Euclidean balls, for every $n\ge1$ and $0<t<1$: $\ \inf\bigl\{|\{M\mathbf 1_E>t\}|/|E|:\ E\subset\mathbb R^n\text{ measurable},\ 0<|E|<\infty\bigr\}=\dfrac1t$.
(c) For every $n\ge1$, every centrally symmetric convex body $K\subset\mathbb R^n$, $1<p<\infty$ and $0<t<1$: $\ c_K(n,p)\le\dfrac p{p-1}$ and $\inf_E|\{M^K\mathbf 1_E>t\}|/|E|\le\dfrac1t$.

## 3. What may be used

Standard measure theory (including the Lebesgue differentiation theorem), elementary Euclidean geometry, Blaschke's selection theorem, the boundedness of $M^K$ on $L^p(\mathbb R^n)$ for $1<p<\infty$.

## 4. What is not claimed

- Theorems 1, 2 and the lower bounds in Theorem 3 for bodies $K$ other than ellipsoids. (For cubes and $n\ge2$ the inequality of Theorem 2 is false: second pass of N029.)
- That the infima in Theorem 3 are attained.
