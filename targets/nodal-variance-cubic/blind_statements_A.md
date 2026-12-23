Curated by Paata Ivanisvili

# Statements only (for a blind reconstruction). Target nodal-variance-cubic, constructor_A.md

## Definitions

* $\mathbb S^2$ is the unit sphere with geodesic distance $\angle$. For $n\ge1$, $f_n$ is the random spherical harmonic of degree $n$: the centred Gaussian random function on $\mathbb S^2$ with covariance $\mathbb Ef_n(x)f_n(y)=P_n(\cos\angle(x,y))$, $P_n$ the Legendre polynomial. $N(f_n)$ is the number of connected components of $\{f_n=0\}$ (almost surely a finite union of disjoint smooth closed curves).
* $g$ is the random plane wave: the centred Gaussian random function on $\mathbb R^2$ with covariance $\mathbb Eg(x)g(y)=J_0(|x-y|)$, $J_0$ the Bessel function. For $R>0$, $N(R)$ is the number of connected components of $\{g=0\}$ that are contained in the open disc $\{|x|<R\}$.
* For $n\ge40$ and $1\le L\le n/40$, $m_n(L)$ is the $L^2$ norm (the square root of the second moment) of the number of connected components of $\{f_n=0\}$ that are contained in a fixed geodesic disc of radius $4L/n$ and whose geodesic diameter lies in $[\frac L{4n},\frac{4L}n]$.

## Statements

**Theorem A.** There is an absolute constant $C$ such that $\operatorname{Var}N(f_n)\le Cn^3$ for all $n\ge1$.

**Theorem B.** There is an absolute constant $C$ such that $\operatorname{Var}N(R)\le CR^3$ for all $R\ge1$. Moreover $\displaystyle\lim_{R\to\infty}R^{-3}\operatorname{Var}N(R)=0$.

**Theorem C.** There is an absolute constant $C$ such that $m_n(L)\le CL$ for all $n\ge40$, $1\le L\le n/40$. Let $a\in[0,1]$ and $A\ge1$ be such that $m_n(L)\le AL^a$ for all $1\le L\le n/40$, for a given $n\ge40$. Then, for this $n$,
$$\operatorname{Var}N(f_n)\le C_aA^2n^{2+a}\ \text{ if }a>0,\qquad\operatorname{Var}N(f_n)\le CA^2n^2(\log n)^3\ \text{ if }a=0,$$
where $C_a$ depends only on $a$.

## Not part of the statements

No bound with an exponent below $3$ is claimed for $\operatorname{Var}N(f_n)$ without the hypothesis of Theorem C, no lower bound, and no limit theorem.
