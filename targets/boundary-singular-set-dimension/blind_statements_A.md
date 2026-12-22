Curated by Paata Ivanisvili

# Statements only (level 1): dimension of the boundary singular set in $C^1$ domains

## Setting and definitions

Let $d\ge2$, $B(x,r)$ the open ball in $\mathbb R^d$, $B_r=B(0,r)$, $y=(y',y_d)$. Let $\Omega\subset\mathbb R^d$ be a domain with
$$\Omega\cap B_1=\{y\in B_1:\ y_d>f(y')\},\qquad f:\{|y'|<1\}\to\mathbb R\ \text{Lipschitz},\quad f(0)=0,$$
and let $h\in C(\overline\Omega)$, $h\not\equiv0$, be harmonic in $\Omega$ with $h=0$ on $\partial\Omega\cap B_1$. Put
$$H_h(x,r)=\int_{B(x,r)\cap\Omega}h^2,\qquad N_h(x,r)=\log\frac{H_h(x,2r)}{H_h(x,r)},$$
$$\mathcal S(h)=\{p\in\partial\Omega\cap B_{1/4}:\ h\text{ has a zero in }\Omega\cap B(p,r)\text{ for every }r>0\}.$$
For a bounded set $S$ let $\overline{\dim}_M S=\limsup_{r\to0}\frac{\log\mathcal N(S,r)}{\log(1/r)}$, where $\mathcal N(S,r)$ is the least number of balls of radius $r$ that cover $S$.

**Known.** $\overline{\dim}_M\mathcal S(h)\le d-1-\epsilon_1(d)$ for a small $\epsilon_1(d)>0$, if $\operatorname{Lip}f$ is small (J. M. Gallegos, Calc. Var. 62 (2023)), who asks whether $d-2$ is true, in particular for $C^1$ domains. For $C^{1,\mathrm{Dini}}$ domains $\mathcal S(h)$ has locally finite $(d-2)$-dimensional measure (Kenig–Zhao).

## Claims

**Theorem 1.** If $f\in C^1$ and $\nabla f$ is uniformly continuous, then $\overline{\dim}_M\mathcal S(h)\le d-2$.

**Theorem 2.** For every $\varepsilon>0$ there is $\tau_*=\tau_*(d,\varepsilon)>0$ such that $\operatorname{Lip}f\le\tau_*$ implies $\overline{\dim}_M\mathcal S(h)\le d-2+\varepsilon$.

**Corollary 3.** Let $f$ be as in Theorem 1 and $\mathcal B(h)=\{p\in\partial\Omega\cap B_{1/4}:N_h(p,r)\to\infty\text{ as }r\to0\}$. Then $\mathcal B(h)\subset\mathcal S(h)$ and $\overline{\dim}_M\mathcal B(h)\le d-2$.

**Proposition 4.** Let $\lambda_0=(d+3)\log2$ and $c\in(0,1]$. There are $R=2^J\ge16$, $\eta\in(0,\frac14)$ and $\tau_0>0$, depending only on $d$ and $c$, with the following property. Let $D\subset\mathbb R^d$ be a domain, $p\in\partial D$, and suppose that in an orthonormal frame centred at $p$, $D\cap B(p,64R)=\{y\in B(p,64R):y_d>g(y')\}$ with $g(0)=0$, $\operatorname{Lip}g\le\tau_0$. Let $u\in C(\overline D)$, $u\not\equiv0$, be harmonic in $D$ and $u=0$ on $\partial D\cap B(p,64R)$. Let $N\ge\lambda_0$ and
$$E\subset\{w\in\partial D\cap B(p,1):\ N_u(w,1)\ge(1-\eta)N,\ N_u(w,R)\le(1+\eta)N\}.$$
Then for every $q\in E$ there is a unit vector $\xi\in\mathbb R^{d-1}$ such that $\xi\cdot(w'-q')\le c$ for all $w\in E$. (The constants do not depend on $N$.)

## What may be used without proof

Standard facts on the Dirichlet problem, positive harmonic functions in Lipschitz domains, spherical harmonics, Brownian motion, convex sets; and the following theorem of Kukavica and Nyström (Proc. Amer. Math. Soc. 126 (1998), 441–446; quoted as Lemma 2 by Logunov, Malinnikova, Nadirashvili and Nazarov, Geom. Funct. Anal. 31 (2021)): *let $D'$ be a domain, $B$ a ball centred on $\partial D'$ with $\partial D'\cap B$ of class $C^3$, $u'\in C(\overline{D'})$ harmonic in $D'$, $u'\not\equiv0$, $u'=0$ on $\partial D'\cap B$, and $x\in D'$ with $B(x,R)\subset B$ and $D'\cap B(x,R)$ star-shaped with respect to $x$. Then for $0<r_1<r_2<r_3<R$: $\log\frac{H_{u'}(x,r_2)}{H_{u'}(x,r_1)}\le\frac{\log(r_2/r_1)}{\log(r_3/r_2)}\log\frac{H_{u'}(x,r_3)}{H_{u'}(x,r_2)}$.*

## What is not claimed

The bound $d-2$ for Lipschitz domains with a fixed small constant; finiteness of the $(d-2)$-dimensional measure for $C^1$ domains (false in general, Kenig–Zhao); rectifiability; variable coefficients; explicit constants.
