Curated by Paata Ivanisvili

# Statements for a blind reconstruction, level 1 (problem N118)

Only definitions, hypotheses and conclusions. Task: find complete proofs, or a counterexample.

## Definitions

* $S=S^{n-1}$ is the unit sphere of $\mathbb R^n$, $d\theta$ its surface measure, $\omega=|S|=2\pi^{n/2}/\Gamma(n/2)$. $L^p(S)$ is taken with respect to $d\theta$.
* The Fourier transform is $\hat f(\xi)=\int_{\mathbb R^n}f(x)e^{-2\pi ix\cdot\xi}\,dx$ for integrable functions, and is defined by duality for tempered distributions. A locally integrable function of at most polynomial growth (in the mean) is regarded as a tempered distribution.
* If $F$ is a function on $S$ and $d\in\mathbb R$, the homogeneous extension of $F$ of degree $d$ is the function $x\mapsto|x|^{d}F(x/|x|)$ on $\mathbb R^n\setminus\{0\}$; it is denoted by $F$ again. For $d>-n$ and $F\in L^1(S)$ it is locally integrable on $\mathbb R^n$.
* An origin-symmetric star body is a compact set $K=\{x\in\mathbb R^n:\|x\|_K\le1\}$, where $\|x\|_K=|x|/\rho_K(x/|x|)$ for $x\neq0$, $\|0\|_K=0$, and $\rho_K:S\to(0,\infty)$ is an even continuous function (the radial function of $K$). $|K|$ is the volume of $K$, so $|K|=\frac1n\int_S\rho_K^n\,d\theta$. $B_K$ is the closed ball with
  centre $0$ and $|B_K|=|K|$.
* A centred ellipsoid is a set $\{x:\langle Mx,x\rangle\le1\}$ with a real symmetric positive definite matrix $M$.
* Let $1\le k\le n-1$ be an integer and let $K,L$ be origin-symmetric star bodies in $\mathbb R^n$. $L$ is called the $k$-intersection body of $K$, $L=I_kK$, if $\mathrm{vol}_k(L\cap H)=\mathrm{vol}_{n-k}(K\cap H^\perp)$ for every $k$-dimensional linear subspace $H$ of $\mathbb R^n$. For given $K$ such a body $L$ need not exist; if it
  exists, it is unique. For a centred ball it exists and is a centred ball.

## Statements

**Theorem 1.** Let $n\ge2$, let $k$ be a real number with $0<k<n/2$, and let $p=\frac n{n-k}$, $q=\frac nk$. Let $F\in L^p(S)$ be a complex-valued function (not necessarily even), extended to $\mathbb R^n\setminus\{0\}$ as a homogeneous function of degree $-n+k$. Then the tempered distribution $\hat F$ is a locally integrable function which is homogeneous of degree
$-k$, and
$$\Bigl(\int_S|\hat F|^q\,d\theta\Bigr)^{1/q}\ \le\ A_{n,k}\Bigl(\int_S|F|^p\,d\theta\Bigr)^{1/p},\qquad A_{n,k}=\pi^{\frac n2-k}\,\frac{\Gamma(\frac k2)}{\Gamma(\frac{n-k}2)}\;\omega^{\frac{2k}n-1}.$$
For $F\neq0$ there is equality if and only if there are $c\in\mathbb C\setminus\{0\}$ and a real symmetric positive definite matrix $M$ with $F(x)=c\,\langle Mx,x\rangle^{-(n-k)/2}$ for almost every $x$.

**Corollary 2.** Let $1\le k<n/2$ be an integer and let $K\subset\mathbb R^n$ be an origin-symmetric star body for which $I_kK$ exists. Then $|I_kK|\le|I_kB_K|$, with equality if and only if $K$ is a centred ellipsoid.

**Corollary 3.** Let $n/2<k\le n-1$ be an integer and let $K\subset\mathbb R^n$ be an origin-symmetric star body for which $I_kK$ exists. Then $|I_kK|\ge|I_kB_K|$, with equality if and only if $K$ is a centred ellipsoid.

**Corollary 4.** Let $k$ be a real number, $0<k<n$, $k\neq n/2$, let $K\subset\mathbb R^n$ be an origin-symmetric star body and $F_K(x)=\|x\|_K^{-n+k}$. Let $c_{n,k}$ be the number for which the relations below are equalities when $K$ is a centred ball.
(a) If $k<n/2$, then $\int_S|\widehat{F_K}|^{n/k}\,d\theta\le c_{n,k}\,|K|^{\frac nk-1}$.
(b) If $k>n/2$, then $\int_S|\widehat{F_K}|^{n/k}\,d\theta\ge c_{n,k}\,|K|^{\frac nk-1}$, provided that the restriction of the distribution $\widehat{F_K}$ to $\mathbb R^n\setminus\{0\}$ is a locally integrable function (which is then homogeneous of degree $-k$); the integral on the left may be $+\infty$.
In both cases there is equality if and only if $K$ is a centred ellipsoid.

(For $k=1$ Corollary 2 is Busemann's intersection inequality. The case in which $k$ divides $n$ is known. The first integer pair in which the statement was open is $n=5$, $k=2$.)
