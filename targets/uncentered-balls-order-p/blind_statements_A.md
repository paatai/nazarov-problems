Curated by Paata Ivanisvili

# Statements to be proved or refuted (level 1): averages over maximal inscribed balls, and lower bounds for the uncentered maximal operator

This file contains statements only. A reader should be able to prove or refute them from this file alone.

## 1. Notation

- $K\subset\mathbb R^n$ is a centrally symmetric convex body, $\|\cdot\|_K$ the norm with unit ball $K$; $B(c,r)$ is the Euclidean ball; $|E|$ is Lebesgue measure. "Absolute constant" means independent of $n$, $K$, $p$, $f$, $U$.
- For an open set $U\subsetneq\mathbb R^n$, $U\ne\emptyset$, and $c\in U$ let $r_U^K(c)=\min\{\|c-z\|_K:z\notin U\}$, $S_U^K(c)=c+r_U^K(c)K$ (the largest homothetic copy of $K$ with centre $c$ whose interior is contained in $U$), and for $\varphi\in L^1(\mathbb R^n)$, $\varphi\ge0$,
$$\mathcal A_U^K\varphi(c)=\frac1{|S_U^K(c)|}\int_{S_U^K(c)}\varphi,\qquad c\in U .$$
- $\mathcal W(K)$ is the smallest constant such that $|\{c\in U:\mathcal A_U^K\varphi(c)>\lambda\}|\le\frac{\mathcal W(K)}\lambda\int_{\mathbb R^n}\varphi$ for all $U$, all $\varphi\ge0$ in $L^1$ and all $\lambda>0$.
- $M^Kf(x)=\sup\{|S|^{-1}\int_S|f|:S=y+rK\ni x,\ r>0\}$ is the uncentered maximal operator of $K$. Let $\varepsilon^*_K(n,p)$ be the largest $\varepsilon\ge0$ with $\|M^Kf\|_p\ge(1+\varepsilon)\|f\|_p$ for all $0\le f\in L^p(\mathbb R^n)$; for the Euclidean ball write $\varepsilon^*_{\rm ball}(n,p)$.

## 2. Statements

**Theorem 1 (weak type (1,1) with constant one).** Let $K$ be the Euclidean unit ball. Then for every $n\ge1$, every open $U\subsetneq\mathbb R^n$, every $\varphi\ge0$ in $L^1(\mathbb R^n)$ and every $\lambda>0$
$$\bigl|\{c\in U:\ \mathcal A_U^K\varphi(c)>\lambda\}\bigr|\ \le\ \frac1\lambda\int_U\varphi .$$
In particular $\mathcal W(K)\le1$ in every dimension.

**Theorem 2.** There is an absolute constant $c>0$ such that for every $n\ge1$, every centrally symmetric convex body $K\subset\mathbb R^n$, every $p\ge3$ and every $0\le f\in L^p(\mathbb R^n)$
$$\|M^Kf\|_p^p\ \ge\ \Bigl(1+\frac c{\max(1,\mathcal W(K))^2\,p}\Bigr)\|f\|_p^p .$$

**Corollary 3 (Euclidean balls: the order in $p$, uniformly in the dimension).** There are absolute constants $0<c_1<c_2$ such that
$$\frac{c_1}{p^2}\ \le\ \inf_{n\ge1}\varepsilon^*_{\rm ball}(n,p)\ \le\ \frac{c_2}{p^2}\qquad\text{for all }p\ge3 .$$
The lower bound holds for every ellipsoid in place of the ball.

**Corollary 4 (all bodies).** There is an absolute constant $c>0$ with $\varepsilon^*_K(n,p)\ge\dfrac c{(n\log(n+1))^2p^2}$ for all $n\ge1$, all centrally symmetric convex bodies $K\subset\mathbb R^n$ and all $p\ge3$.

## 3. What may be used

- The Lebesgue differentiation theorem; the boundedness of $M^K$ on $L^p(\mathbb R^n)$, $1<p\le\infty$ (with any constant).
- For Corollary 4 only: the theorem of E. M. Stein and J.-O. Strömberg (*Behavior of maximal functions in $\mathbb R^n$ for large $n$*, Ark. Mat. 21 (1983), 259--269): the centred maximal operator of any norm on $\mathbb R^n$ is of weak type $(1,1)$ with a constant $\le Cn\log(n+1)$, $C$ absolute.

## 4. What is not claimed

- That the constant one in Theorem 1 is best possible.
- That $\mathcal W(K)$ is bounded independently of $n$ for other bodies, for instance for cubes.
- The exact order of $\varepsilon^*_{\rm ball}(n,p)$ in $p$ for a fixed $n\ge2$.
- The range $1<p<3$.
