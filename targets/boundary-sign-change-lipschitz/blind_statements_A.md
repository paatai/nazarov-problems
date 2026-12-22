Curated by Paata Ivanisvili

# Statements only (level 1): large sets of boundary points near which a harmonic function changes sign

## Setting and definitions

Let $d\ge3$, $B(x,r)$ the open ball in $\mathbb R^d$, $B_r=B(0,r)$, $y=(y',y_d)$ with $y'\in\mathbb R^{d-1}$. For a Lipschitz function $f:\mathbb R^{d-1}\to\mathbb R$ let
$$\Omega_f=\{y\in B_1:\ y_d>f(y')\},\qquad S_f=\{y\in B_1:\ y_d=f(y')\}.$$
Let $h\in C(\overline{\Omega_f})$, $h\not\equiv0$, be harmonic in $\Omega_f$ with $h=0$ on $S_f$. Put
$$\mathcal Z(h)=\{p\in S_f\cap B_{1/4}:\ h\text{ has a zero in }\Omega_f\cap B(p,r)\text{ for every }r>0\}.$$
$\mathcal H^s$ is the $s$-dimensional Hausdorff measure and $\dim_H$ the Hausdorff dimension.

**Known.** (i) $\overline{\dim}_M\mathcal Z(h)\le d-1-\epsilon_1(d)$ for a small $\epsilon_1(d)>0$ if $\operatorname{Lip}f$ is small (J. M. Gallegos, Calc. Var. 62 (2023)). He asks whether $d-2$ is true. (ii) If $f\in C^1$, then $\overline{\dim}_M\mathcal Z(h)\le d-2$, and for $\operatorname{Lip}f\le\tau$ the bound is $d-2+\varepsilon(d,\tau)$ with $\varepsilon(d,\tau)\to0$ as $\tau\to0$ (result of this project). (iii) For $f\in C^{1,\mathrm{Dini}}$ the set $\mathcal Z(h)$ has locally finite $\mathcal H^{d-2}$ measure (C. Kenig, Z. Zhao, Arch. Ration. Mech. Anal. 245 (2022)).

## Claims

**Theorem 1.** There are $c>0$ and $\tau_0>0$ depending only on $d$ such that for every $\tau\in(0,\tau_0]$ there are a function $f$ with $\operatorname{Lip}f\le\tau$ and a function $h$ as above with
$$\dim_H\mathcal Z(h)\ \ge\ d-2+c\,\tau^2 .$$

**Theorem 2.** Let $\omega:(0,\infty)\to(0,\infty)$ be nondecreasing with $\omega(r)/r$ nonincreasing, $\lim_{r\to0}\omega(r)=0$ and
$$\int_0^1\omega(r)^2\,\frac{dr}r=\infty .$$
For every $\tau>0$ there are $f\in C^1(\mathbb R^{d-1})$ with $|\nabla f|\le\tau$ and $|\nabla f(x')-\nabla f(y')|\le\omega(|x'-y'|)$ for all $x',y'\in\mathbb R^{d-1}$, and a function $h$ as above, such that $\mathcal Z(h)$ is not a countable union of sets of finite $\mathcal H^{d-2}$ measure. In particular $\mathcal H^{d-2}(\mathcal Z(h))=\infty$.

## What may be used without proof

Standard facts on the Dirichlet problem in Lipschitz domains, harmonic measure, positive homogeneous harmonic functions in circular cones, spherical harmonics, the reflection principle, Hausdorff measures and the mass distribution principle; and the following two results of this project (verified). Put $H_u(p,r)=\int_{B(p,r)\cap D}u^2$, $N_u(p,r)=\log\frac{H_u(p,2r)}{H_u(p,r)}$. A domain $D$ is $\tau$-flat in $B(p,s)$, $p\in\partial D$, if in an orthonormal frame centred at $p$ we have $D\cap B(p,s)=\{y\in B(p,s):y_d>g(y')\}$ with $g(0)=0$, $\operatorname{Lip}g\le\tau$.

- *Lemma A.* There are $\theta,\tau_1>0$, depending only on $d$: if $D$ is $\tau_1$-flat in $B(p,2r)$, $u\in C(\overline D)$, $u\not\equiv0$, is harmonic in $D$, $u=0$ on $\partial D\cap B(p,2r)$ and $N_u(p,r)\le(d+3)\log2$, then $u$ has no zero in $D\cap B(p,\theta r)$.
- *Lemma B.* There is $c_1=c_1(d)\in(0,1)$: let $l\ge1$ be an integer, $\mu_l=(2l+1+d)\log2$, $\tau(1+\mu_l)\le c_1$, let $D$ be $\tau$-flat in $B(p,64r_0)$, $u\in C(\overline D)$, $u\not\equiv0$, harmonic in $D$ and $u=0$ on $\partial D\cap B(p,64r_0)$. If $N_u(p,r_0)\le\mu_l-\frac12$, then $N_u(p,2^{-i}r_0)\le\mu_l$ for all $i\ge0$.

## What is not claimed

Explicit constants; an upper bound for the dimension; anything if $\int_0^1\omega^2\frac{dr}r<\infty$; variable coefficients.
