Curated by Paata Ivanisvili

# Statements only (level 1): boundedness of the boundary doubling index beyond the Dini condition

## Setting and definitions

Let $d\ge2$, $B(x,r)$ the open ball in $\mathbb R^d$, $B_r=B(0,r)$, $y=(y',y_d)$. Let $\Omega\subset\mathbb R^d$ be a domain and suppose
$$\Omega\cap B_1=\{y\in B_1:\ y_d>f(y')\},\qquad f\in C^1(\{|y'|<1\}),\quad f(0)=0,\quad |\nabla f|\le L,\quad |\nabla f(x')-\nabla f(y')|\le\omega(|x'-y'|),\tag{1}$$
where $L<\infty$ and $\omega:(0,2]\to(0,\infty)$ is nondecreasing with $\omega(0+)=0$. Let $h\in C(\overline\Omega)$, $h\not\equiv0$, be harmonic in $\Omega$ with $h=0$ on $\partial\Omega\cap B_1$. For $x\in\overline\Omega$, $r>0$ let
$$H_h(x,r)=\int_{B(x,r)\cap\Omega}h^2,\qquad N_h(x,r)=\log\frac{H_h(x,2r)}{H_h(x,r)},\qquad S(h)=\sup\{N_h(x_0,r):\ x_0\in\partial\Omega\cap B_{1/4},\ 0<r<\tfrac1{16}\}.$$

**Known.** $S(h)<\infty$ if $\int_0\omega(t)\,dt/t<\infty$ (Dini condition; Adolfsson–Escauriaza, Kukavica–Nyström). Without a condition on $\omega$ the growth bound of Logunov–Malinnikova–Nadirashvili–Nazarov (Geom. Funct. Anal. 31 (2021), Lemma 4), iterated over dyadic scales, gives only
$N_h(x_0,r)\le A\exp\bigl(C\int_r^{1}\omega(Ct)\,dt/t\bigr)$.

## Claims

**Theorem 1 (dichotomy).** There are $c_2=c_2(d)>0$, $C_2=C_2(d)<\infty$ and $\rho_0=\rho_0(L,\omega)\in(0,\frac1{256}]$ such that, for all $\Omega,h$ as above, every $p\in\partial\Omega\cap B_{1/4}$ and every $r\in(0,\rho_0]$:
$$\text{if}\quad N_h(p,r)\le\frac{c_2}{\omega(128\,r)}-C_2,\quad\text{then}\quad N_h(p,\rho)\le N_h(p,r)+C_2\ \text{ for all }\rho\in(0,r].$$
Consequently, for each $p$, either $\sup_{0<r\le\rho_0}N_h(p,r)<\infty$, or $N_h(p,r)>\dfrac{c_2}{\omega(128\,r)}-C_2$ for every $r\in(0,\rho_0]$; in the second case $N_h(p,r)\to\infty$ as $r\to0$. (That $N_h(p,\cdot)$ is bounded or tends to infinity is known: D. Kriventsov, Z. Li, Rev. Mat. Iberoam. 41 (2025), Theorem 1.3. The claim is the rate and the bound at all smaller scales.)

**Theorem 2.** There is an absolute constant $C_*$ such that, if (1) holds and
$$\liminf_{r\to0}\ \omega(r)\,\exp\Bigl(C_*\int_r^1\omega(t)\,\frac{dt}t\Bigr)=0,\tag{2}$$
then $S(h)<\infty$ for every $h$ as above. More precisely, there is a function $\Phi:[0,\infty)\to[0,\infty)$, depending only on $d,L,\omega$, such that $S(h)\le\Phi(M(h))$, where
$M(h)=\sup\{N_h(x_0,r):x_0\in\partial\Omega\cap B_{1/4},\ \frac{\rho_0}2\le r<\frac1{16}\}<\infty$.

**Corollary 3.** There is $c>0$ such that (2), and hence the conclusion of Theorem 2, holds whenever
$$\limsup_{r\to0}\ \omega(r)\log\frac1r<c .$$
In particular it holds if $\omega(r)=c_1/\log(1/r)$ for small $r$ with a small $c_1>0$, and if $\omega(r)=1/(\log(1/r)\log\log(1/r))$ for small $r$, although $\int_0\omega(t)\,dt/t=\infty$ in both cases. So the Dini condition is not necessary for the boundedness of the boundary doubling index in the class of
all domains with a given modulus of continuity of the normal. Under the condition of Corollary 3 a nonzero harmonic function that vanishes on $\partial\Omega\cap B_1$ vanishes to finite order at every point of $\partial\Omega\cap B_{1/4}$.

**Lemma 4 (no crossing of half-integers).** There is $c_1=c_1(d)\in(0,1)$ with the following property. Let $D\subset\mathbb R^d$ be a domain, $p\in\partial D$, $r_0>0$, $0\le\tau<1$, and suppose that in some orthonormal frame centred at $p$, $D\cap B(p,64r_0)=\{y\in B(p,64r_0):y_d>g(y')\}$ with $g(0)=0$ and
$\operatorname{Lip}(g)\le\tau$. Let $u\in C(\overline D)$, $u\not\equiv0$, be harmonic in $D$, $u=0$ on $\partial D\cap B(p,64r_0)$. Let $k\ge1$ be an integer and $\mu_k=(2k+1+d)\log2$ (the doubling index of a function that is homogeneous of degree $k+\frac12$). If
$$\tau(1+\mu_k)\le c_1\quad\text{and}\quad N_u(p,r_0)\le\mu_k-\tfrac12,$$
then $N_u(p,2^{-i}r_0)\le\mu_k$ for every integer $i\ge0$.

## What may be used without proof

Standard facts on the Dirichlet problem, Caccioppoli's inequality, spherical harmonics, the Fourier transform; and the following theorem of Kukavica and Nyström (Proc. Amer. Math. Soc. 126 (1998), 441–446; quoted as Lemma 2 in the paper of Logunov, Malinnikova, Nadirashvili and Nazarov): *let $D'$ be a domain, $B$ a ball centred on $\partial D'$ with
$\partial D'\cap B$ of class $C^3$, $u'\in C(\overline{D'})$ harmonic in $D'$, $u'\not\equiv0$, $u'=0$ on $\partial D'\cap B$, and $x\in D'$ with $B(x,R)\subset B$ and $D'\cap B(x,R)$ star-shaped with respect to $x$. Then for $0<r_1<r_2<r_3<R$: $\log\frac{H_{u'}(x,r_2)}{H_{u'}(x,r_1)}\le\frac{\log(r_2/r_1)}{\log(r_3/r_2)}\log\frac{H_{u'}(x,r_3)}{H_{u'}(x,r_2)}$.*

## What is not claimed

No explicit constants. No statement about the sharpness of the order $1/\log(1/r)$ in Corollary 3, or of the lower bound in Theorem 1. (It is claimed elsewhere, and not needed here, that for $d\ge3$ the condition $\omega(0+)=0$ alone does not suffice for the conclusion of Theorem 2.)
