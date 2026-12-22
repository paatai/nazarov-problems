Curated by Paata Ivanisvili

# Statements only (level 1): the size of the set of boundary points near which a harmonic function changes sign, under a square Dini condition

## Setting and definitions

Let $d\ge3$, $B(x,r)$ the open ball in $\mathbb R^d$, $B_r=B(0,r)$, $y=(y',y_d)$ with $y'\in\mathbb R^{d-1}$. Let $\Omega\subset\mathbb R^d$ be a domain with
$$\Omega\cap B_1=\{y\in B_1:\ y_d>f(y')\},\qquad f:\{|y'|<1\}\to\mathbb R\ \text{Lipschitz},\quad f(0)=0,$$
and let $h\in C(\overline\Omega)$, $h\not\equiv0$, be harmonic in $\Omega$ with $h=0$ on $\partial\Omega\cap B_1$. Put
$$H_h(p,r)=\int_{B(p,r)\cap\Omega}h^2,\qquad N_h(p,r)=\log\frac{H_h(p,2r)}{H_h(p,r)},$$
$$\mathcal Z(h)=\{p\in\partial\Omega\cap B_{1/4}:\ h\text{ has a zero in }\Omega\cap B(p,r)\text{ for every }r>0\}.$$
For a bounded set $E$ let $\mathcal N(E,t)$ be the least number of balls of radius $t$ that cover $E$ and $\overline{\dim}_ME=\limsup_{t\to0}\frac{\log\mathcal N(E,t)}{\log(1/t)}$. A set is $k$-rectifiable if, up to a set of $\mathcal H^k$ measure zero, it is contained in a countable union of Lipschitz images of $\mathbb R^k$.

$\Omega$ is called *square Dini* if $f\in C^1$ and there is a nondecreasing function $\omega:(0,2]\to(0,\infty)$ with
$$|\nabla f(x')-\nabla f(y')|\le\omega(|x'-y'|)\ \ (|x'|,|y'|<1),\qquad\int_0^1\omega(r)^2\,\frac{dr}r<\infty .$$

**Known.** Under the Dini condition $\int_0^1\omega(r)\frac{dr}r<\infty$ the measure $\mathcal H^{d-2}(\mathcal Z(h)\cap B_{1/8})$ is finite and $\mathcal Z(h)$ is rectifiable (C. Kenig, Z. Zhao, Arch. Ration. Mech. Anal. 245 (2022)). For $f\in C^1$ one has $\overline{\dim}_M\mathcal Z(h)\le d-2$ (result of this project).

## Claims

**Theorem 1.** Let $\Omega$ be square Dini and $\sup\{N_h(p,r):p\in\partial\Omega\cap B_{1/4},\ 0<r<\frac1{16}\}<\infty$. Then there is $C<\infty$ (depending on $\Omega,h$) such that
$$\mathcal N\bigl(\mathcal Z(h)\cap B_{1/8},t\bigr)\le C\,t^{-(d-2)}\qquad(0<t<1).$$
In particular $\mathcal H^{d-2}(\mathcal Z(h)\cap B_{1/8})<\infty$. Moreover $\mathcal Z(h)\cap B_{1/8}$ is $(d-2)$-rectifiable.

**Theorem 2.** Let $\Omega$ be square Dini and $\mathcal B(h)=\{p\in\partial\Omega\cap B_{1/4}:\sup_{0<r<1/16}N_h(p,r)=\infty\}$. Then $\mathcal Z(h)\setminus\mathcal B(h)$ is a countable union of sets of finite $\mathcal H^{d-2}$ measure, and it is $(d-2)$-rectifiable.

**Theorem 3.** For every $\Lambda<\infty$ there are $\tau_\Lambda>0$ and $C_\Lambda<\infty$, depending only on $d$ and $\Lambda$, such that: if $\operatorname{Lip}f\le\tau\le\tau_\Lambda$ and $N_h(p,r_0)\le\Lambda$ for all $p\in\partial\Omega\cap B_{1/4}$ and one $r_0\in(0,2^{-10}]$, then
$$\overline{\dim}_M\bigl(\mathcal Z(h)\cap B_{1/8}\bigr)\le d-2+C_\Lambda\,\tau^2 .$$

## What may be used without proof

Standard facts on the Dirichlet problem in Lipschitz domains, positive homogeneous harmonic functions in circular cones, spherical harmonics, covering lemmas; Lemmas A and B below (verified results of this project); and two published theorems:

- *(Naber–Valtorta, Ann. of Math. 185 (2017), Theorem 3.4.)* Let $1\le k<d$. There are $\delta(d)>0$, $C(d)$: let $\{B(x_j,r_j)\}$ be a finite family of disjoint balls in $B_2\subset\mathbb R^d$, $\mu=\sum_jr_j^k\delta_{x_j}$, $\beta_\mu(z,r)^2=\inf_Lr^{-k-2}\int_{B(z,r)}\operatorname{dist}(y,L)^2d\mu(y)$ ($L$: $k$-dimensional affine planes). If $\int_{B(z,r)}\int_0^r\beta_\mu(y,s)^2\frac{ds}sd\mu(y)\le\delta(d)^2r^k$ for all balls $B(z,r)\subset B_2$, then $\sum_{x_j\in B_1}r_j^k\le C(d)$.
- *(Azzam–Tolsa, Geom. Funct. Anal. 25 (2015).)* If $E\subset\mathbb R^d$ is $\mathcal H^k$-measurable, $\mathcal H^k(E)<\infty$ and $\int_0^1\beta_{\mathcal H^k|_E}(p,r)^2\frac{dr}r<\infty$ for $\mathcal H^k$-almost all $p\in E$, then $E$ is $k$-rectifiable.

A domain $D$ is $\tau$-flat in $B(p,s)$, $p\in\partial D$, if in an orthonormal frame centred at $p$ we have $D\cap B(p,s)=\{y\in B(p,s):y_d>g(y')\}$ with $g(0)=0$, $\operatorname{Lip}g\le\tau$.

- *Lemma A.* There are $\theta,\tau_1>0$, depending only on $d$: if $D$ is $\tau_1$-flat in $B(p,2r)$, $u\in C(\overline D)$, $u\not\equiv0$, is harmonic in $D$, $u=0$ on $\partial D\cap B(p,2r)$ and $N_u(p,r)\le(d+3)\log2$, then $u$ has no zero in $D\cap B(p,\theta r)$.
- *Lemma B.* There is $c_1=c_1(d)\in(0,1)$: let $l\ge1$ be an integer, $\mu_l=(2l+1+d)\log2$, $\tau(1+\mu_l)\le c_1$, let $D$ be $\tau$-flat in $B(p,64r_0)$, $u\in C(\overline D)$, $u\not\equiv0$, harmonic in $D$ and $u=0$ on $\partial D\cap B(p,64r_0)$. If $N_u(p,r_0)\le\mu_l-\frac12$, then $N_u(p,2^{-i}r_0)\le\mu_l$ for all $i\ge0$.

## What is not claimed

Explicit constants; the dependence of the constants on the doubling index; anything about points with infinite doubling index; variable coefficients.
