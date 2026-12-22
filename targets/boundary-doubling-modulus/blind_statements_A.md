Curated by Paata Ivanisvili

# Statements only (level 1): boundedness of the boundary doubling index beyond the Dini condition

## Setting and definitions

Let $d\ge2$, $B(x,r)$ the open ball in $\mathbb R^d$, $B_r=B(0,r)$, $y=(y',y_d)$. Let $\Omega\subset\mathbb R^d$ be a domain and suppose
$$\Omega\cap B_1=\{y\in B_1:\ y_d>f(y')\},\qquad f\in C^1(\{|y'|<1\}),\quad f(0)=0,\quad |\nabla f|\le L,\quad |\nabla f(x')-\nabla f(y')|\le\omega(|x'-y'|),\tag{1}$$
where $L<\infty$ and $\omega:(0,2]\to(0,\infty)$ is nondecreasing. Let $h\in C(\overline\Omega)$, $h\not\equiv0$, be harmonic in $\Omega$ with $h=0$ on $\partial\Omega\cap B_1$. For $x\in\overline\Omega$, $r>0$ let
$$H_h(x,r)=\int_{B(x,r)\cap\Omega}h^2,\qquad N_h(x,r)=\log\frac{H_h(x,2r)}{H_h(x,r)},\qquad S(h)=\sup\{N_h(x_0,r):\ x_0\in\partial\Omega\cap B_{1/4},\ 0<r<\tfrac1{16}\}.$$

**Known.** $S(h)<\infty$ if $\int_0\omega(t)\,dt/t<\infty$ (Dini condition; Adolfsson–Escauriaza, Kukavica–Nyström). Without a condition on $\omega$ the growth bound of Logunov–Malinnikova–Nadirashvili–Nazarov (Geom. Funct. Anal. 31 (2021), Lemma 4), iterated over dyadic scales, gives only
$N_h(x_0,r)\le A\exp\bigl(C\int_r^{1}\omega(Ct)\,dt/t\bigr)$.

## Claims

**Theorem 1.** For all $d\ge2$ and $L<\infty$ there is a constant $C=C(d,L)$ such that the following holds. Assume (1) and
$$\lim_{r\to0}\ \omega(r)\,\exp\Bigl(C\int_r^1\omega(t)\,\frac{dt}t\Bigr)=0 .\tag{2}$$
Then $S(h)<\infty$ for every $h$ as above. More precisely, there are $r_0=r_0(d,L,\omega)\in(0,\frac1{16})$ and a function $\Phi:[0,\infty)\to[0,\infty)$ depending only on $d,L,\omega$ such that
$$S(h)\le\Phi(M(h)),\qquad M(h)=\sup\{N_h(x_0,r):\ x_0\in\partial\Omega\cap B_{1/4},\ r_0\le r<\tfrac1{16}\}<\infty .$$

**Corollary 2.** There is $c=c(d,L)>0$ such that (2), and hence the conclusion of Theorem 1, holds whenever
$$\limsup_{r\to0}\ \omega(r)\log\frac1r<c .$$
In particular the conclusion holds for the moduli $\omega(r)=\dfrac{c_1}{\log(4/r)}$ with small $c_1>0$ and $\omega(r)=\dfrac1{\log(4/r)\,\log\log(30/r)}$ (suitably restricted to small $r$), for which $\int_0\omega(t)\,dt/t=\infty$. So the Dini condition is not necessary for the boundedness of the boundary doubling index in the
class of all domains with a given modulus, and under the condition of Corollary 2 a nonzero harmonic function that vanishes on $\partial\Omega\cap B_1$ vanishes to finite order at every point of $\partial\Omega\cap B_{1/4}$.

**Lemma 3 (no crossing of half-integers).** There is $c_1=c_1(d)\in(0,1)$ with the following property. Let $D\subset\mathbb R^d$ be a domain, $p\in\partial D$, $\rho_0>0$, $0\le\tau<1$, and suppose that in some orthonormal frame centred at $p$, $D\cap B(p,64\rho_0)=\{y\in B(p,64\rho_0):y_d>g(y')\}$ with $g(0)=0$ and
$\operatorname{Lip}(g)\le\tau$. Let $u\in C(\overline D)$, $u\not\equiv0$, be harmonic in $D$, $u=0$ on $\partial D\cap B(p,64\rho_0)$. Let $k\ge1$ be an integer and $\mu_k=(2k+1+d)\log2$ (the doubling index of a function that is homogeneous of degree $k+\frac12$). If
$$\tau(1+\mu_k)\le c_1\quad\text{and}\quad N_u(p,\rho_0)\le\mu_k-1,$$
then $N_u(p,2^{-i}\rho_0)\le\mu_k$ for every integer $i\ge0$.

## What may be used without proof

Standard facts on the Dirichlet problem, Caccioppoli's inequality, spherical harmonics, the Fourier transform; and the following theorem of Kukavica and Nyström (Proc. Amer. Math. Soc. 126 (1998), 441–446; quoted as Lemma 2 in the paper of Logunov, Malinnikova, Nadirashvili and Nazarov): *let $D'$ be a domain, $B$ a ball centred on $\partial D'$ with
$\partial D'\cap B$ of class $C^3$, $u'\in C(\overline{D'})$ harmonic in $D'$, $u'\not\equiv0$, $u'=0$ on $\partial D'\cap B$, and $x\in D'$ with $B(x,R)\subset B$ and $D'\cap B(x,R)$ star-shaped with respect to $x$. Then for $0<r_1<r_2<r_3<R$: $\log\frac{H_{u'}(x,r_2)}{H_{u'}(x,r_1)}\le\frac{\log(r_2/r_1)}{\log(r_3/r_2)}\log\frac{H_{u'}(x,r_3)}{H_{u'}(x,r_2)}$.*

## What is not claimed

No explicit constants. No statement about the sharpness of the order $1/\log(1/r)$. (It is claimed elsewhere, and not needed here, that for $d\ge3$ some condition stronger than $\omega(0+)=0$ is necessary.)
