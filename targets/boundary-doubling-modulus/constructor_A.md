Curated by Paata Ivanisvili

# Complement to N099: the boundary doubling index is bounded for some moduli that are not Dini; a dichotomy in $C^1$ domains

- **Problem.** N099 (catalog P132-Q1). The companion report `targets/lipschitz-cone-nodal-count/constructor_A.md` gives $C^1$ domains in every dimension $d\ge3$ for which the boundary doubling index tends to infinity at a point. Question treated here: is the Dini condition sharp, i.e. is there such an example for every modulus of continuity $\omega$ of the normal with $\int_0\omega(t)\,dt/t=\infty$?
- **Time (PT).** Tuesday 22 December 2026, 00:20–00:40; revised 01:00–01:20 after a line-by-line reading (no error found; wording, constants and attribution corrected, Theorem 1 and Theorem 2 slightly strengthened).
- **STATUS: PROVED (constructor's proof, not yet audited).** Answer: **no.** If $\limsup_{r\to0}\omega(r)\log\frac1r$ is smaller than an absolute constant, the doubling index is uniformly bounded, although the Dini integral may diverge. In general: at a boundary point of a $C^1$ domain the doubling index is either bounded or larger than $c/\omega(128r)-C$ at *all* small scales. The qualitative dichotomy (bounded or tending to infinity) is due to Kriventsov and Li [KL, Theorem 1.3]; new are the rate, the uniformity in the degree and the consequences for moduli that are not Dini.
- **Not claimed.** Sharpness of the order $1/\log(1/r)$; any explicit modulus for the counterexamples of the companion report; constants.

## Claims

> **Setting.** $d\ge2$, $B_r=B(0,r)$, $y=(y',y_d)$. $\Omega\subset\mathbb R^d$ is a domain with
> $$\Omega\cap B_1=\{y\in B_1:y_d>f(y')\},\quad f\in C^1(\{|y'|<1\}),\ f(0)=0,\ |\nabla f|\le L,\ |\nabla f(x')-\nabla f(y')|\le\omega(|x'-y'|),\tag{1}$$
> $\omega:(0,2]\to(0,\infty)$ nondecreasing, $\omega(0+)=0$. $h\in C(\overline\Omega)$, $h\not\equiv0$, is harmonic in $\Omega$, $h=0$ on $\partial\Omega\cap B_1$. $H_h(x,r)=\int_{B(x,r)\cap\Omega}h^2$, $N_h(x,r)=\log\frac{H_h(x,2r)}{H_h(x,r)}$, $S(h)=\sup\{N_h(x_0,r):x_0\in\partial\Omega\cap B_{1/4},0<r<\frac1{16}\}$.
>
> **Theorem 1 (dichotomy).** There are $c_2(d)>0$, $C_2(d)<\infty$, $\rho_0=\rho_0(L,\omega)\in(0,\frac1{256}]$ such that for $p\in\partial\Omega\cap B_{1/4}$ and $0<r\le\rho_0$: if $N_h(p,r)\le\frac{c_2}{\omega(128r)}-C_2$, then $N_h(p,\rho)\le N_h(p,r)+C_2$ for all $\rho\in(0,r]$. So either $N_h(p,\cdot)$ is bounded on $(0,\rho_0]$, or $N_h(p,r)>\frac{c_2}{\omega(128r)}-C_2$ for all $r\in(0,\rho_0]$.
>
> **Theorem 2.** There is an absolute constant $C_*$ such that $\liminf_{r\to0}\omega(r)\exp\bigl(C_*\int_r^1\omega(t)\frac{dt}t\bigr)=0$ implies $S(h)\le\Phi(M(h))<\infty$, where $\Phi$ depends only on $d,L,\omega$ and $M(h)=\sup\{N_h(x_0,r):x_0\in\partial\Omega\cap B_{1/4},\frac{\rho_0}2\le r<\frac1{16}\}$.
>
> **Corollary 3.** The hypothesis of Theorem 2 holds if $\limsup_{r\to0}\omega(r)\log\frac1r<\frac1{C_*}$; for instance if, for small $r$, $\omega(r)=\frac{c'}{\log(1/r)}$ with $c'<\frac1{C_*}$ or $\omega(r)=\frac1{\log(1/r)\log\log(1/r)}$. In both cases the Dini integral diverges.
>
> **Lemma 4 (no crossing of half-integers).** There is $c_1=c_1(d)\in(0,1)$ such that: let $D$ be a domain, $p\in\partial D$, $r_0>0$, $D\cap B(p,64r_0)=\{y_d>g(y')\}\cap B(p,64r_0)$ in an orthonormal frame centred at $p$, $g(0)=0$, $\operatorname{Lip}g\le\tau$; $u\in C(\overline D)$, $u\not\equiv0$, harmonic in $D$, $u=0$ on $\partial D\cap B(p,64r_0)$; $k\ge1$ an integer, $\mu_k=(2k+1+d)\log2$. If $\tau(1+\mu_k)\le c_1$ and $N_u(p,r_0)\le\mu_k-\frac12$, then $N_u(p,2^{-i}r_0)\le\mu_k$ for all integers $i\ge0$.
>
> (A homogeneous solution of degree $k$ in a half-space has $N=(2k+d)\log2=\mu_k-\log2<\mu_k-\frac12$, so the hypothesis allows it.)

## Claim ledger

| # | claim | tag |
|---|---|---|
| L1.1 | flatness of a $C^1$ graph at each boundary point | [proved] §1 (standard) |
| L2.1, L2.2 | log-convexity about an interior point; one-scale inequality | [proved] §2, from the cited theorem of Kukavica–Nyström; known in substance [LMNN, Lemma 4] |
| L4 | no crossing of half-integers | [proved] §3 |
| T1, T2, C3 | dichotomy with rate; boundedness beyond Dini | [proved] §4; qualitative form of T1 known [KL, Theorem 1.3] |

## 0. Idea

In a half-space the exponents of homogeneous solutions are the integers $1,2,\dots$. If $N_h$ stays for many dyadic scales close to the value $\mu_k$ of a homogeneous function of degree $k+\frac12$, then $h$ has a nearly constant density in $\log r$ after division by $r^{k+1/2}$, and this is impossible for an exact solution in the half-space, because its components grow or decay at least like $r^{\pm1/2}$ relative to $r^{k+1/2}$. The point is that this argument is stable *uniformly in $k$* as long as the boundary deviates from a plane by less than a small fraction of the wavelength $r/k$, i.e. $\tau k\ll1$: the relevant resolvent has a norm bounded independently of $k$. So the doubling index cannot pass $\mu_k$ (going to small scales) unless $\tau\mu_k\ge c$. On the other hand the growth of the index is at most by a factor $1+C\tau$ per dyadic scale [LMNN]. If $\omega\ll1/\log(1/r)$, the second fact gives $N_h\ll1/\omega$, and then the first one stops the growth.

---

## 1. Flatness

A domain $D$ is *$\tau$-flat in $B(p,s)$*, $p\in\partial D$, if in some orthonormal frame centred at $p$ we have $D\cap B(p,s)=\{y\in B(p,s):y_d>g(y')\}$ with $g:\{|y'|<s\}\to\mathbb R$, $g(0)=0$, $\operatorname{Lip}g\le\tau$.

**Lemma 1.1.** Let (1) hold, $p\in\partial\Omega\cap B_{1/4}$, $0<s\le\frac14$ and $\omega(2s)\le\frac1{4(1+L)}$. Then $\Omega$ is $2\omega(2s)$-flat in $B(p,s)$.

*Proof.* Let $v=\nabla f(p')$, $e=(-v,1)/\sqrt{1+|v|^2}$, $F(y)=y_d-f(y')$ for $|y'|<1$. So $F(p)=0$, $\nabla F(p)=\sqrt{1+|v|^2}\,e$, and $|\nabla F(y)-\nabla F(p)|\le\omega(2s)$ if $|y-p|\le\sqrt2s$. For $z\perp e$, $|z|<s$, $|\lambda|<s$ the point $p+z+\lambda e$ is at distance $<\sqrt2s$ from $p$, hence in $\{|y'|<1\}$, and
$$F(p+z+\lambda e)=\lambda\sqrt{1+|v|^2}+E,\ |E|\le\omega(2s)|z+\lambda e|;\qquad\partial_\lambda F(p+z+\lambda e)=\frac{1+\nabla f\cdot v}{\sqrt{1+|v|^2}}\ge\sqrt{1+|v|^2}-L\,\omega(2s)\ge\tfrac34 .$$
As $\omega(2s)\le\frac14$, $F(p+z\pm|z|e)$ has the sign $\pm$ for $z\ne0$. So for each $|z|<s$ there is exactly one $\lambda=g(z)\in(-s,s)$ with $F(p+z+\lambda e)=0$, $|g(z)|\le|z|$, and $F(p+z+\lambda e)>0$ if and only if $\lambda>g(z)$. Since $B(p,s)\subset B_1$ and $\Omega\cap B_1=\{F>0\}\cap B_1$, this is the required representation. If $q_i=p+z_i+g(z_i)e$, $i=1,2$, then $0=F(q_1)-F(q_2)=\sqrt{1+|v|^2}(g(z_1)-g(z_2))+E'$ with $|E'|\le\omega(2s)(|z_1-z_2|+|g(z_1)-g(z_2)|)$ (integrate $\nabla F$ along the segment, which stays in $B(p,\sqrt2s)$). Hence $\operatorname{Lip}g\le\frac{\omega(2s)}{1-\omega(2s)}\le2\omega(2s)$. $\square$

In particular, if
$$0<\rho\le\rho_0,\qquad \rho_0\le\tfrac1{256},\quad\omega(128\rho_0)\le\min\bigl(\tfrac1{4(1+L)},\tfrac1{256}\bigr),\tag{1.1}$$
then $\Omega$ is $\bar\tau(\rho)$-flat in $B(p,64\rho)$ for every $p\in\partial\Omega\cap B_{1/4}$, with $\bar\tau(\rho):=2\omega(128\rho)\le\frac1{128}$. We fix such a $\rho_0=\rho_0(L,\omega)$.

## 2. Convexity

**Theorem KN** (Kukavica–Nyström [KN]; [LMNN, Lemma 2]). Let $D'$ be a domain, $B$ a ball centred on $\partial D'$ with $\partial D'\cap B$ of class $C^3$, $u'\in C(\overline{D'})$ harmonic in $D'$, $u'\not\equiv0$, $u'=0$ on $\partial D'\cap B$, $x\in D'$, $B(x,R)\subset B$, and $D'\cap B(x,R)$ star-shaped with respect to $x$. Then for $0<r_1<r_2<r_3<R$
$$\log\frac{H_{u'}(x,r_2)}{H_{u'}(x,r_1)}\le\frac{\log(r_2/r_1)}{\log(r_3/r_2)}\,\log\frac{H_{u'}(x,r_3)}{H_{u'}(x,r_2)} .$$

**Lemma 2.1.** Let $0<\tau\le\frac1{64}$, $R_1>0$, let $D$ be $\tau$-flat in $B(p,4R_1)$ and let $u\in C(\overline D)$, $u\not\equiv0$, be harmonic in $D$ with $u=0$ on $\partial D\cap B(p,4R_1)$. Put $x_1=p+4\tau R_1e_d$ (in the frame of the flatness). Then $G(t):=\log H_u(x_1,e^t)$ is convex on $(-\infty,\log R_1)$.

*Proof.* Coordinates: $p=0$. *(i) Star-shapedness.* Let $g_1$ be defined on a ball of $\mathbb R^{d-1}$ (large enough for what follows) with $\operatorname{Lip}g_1\le\tau$, $E=\{y_d>g_1(y')\}$, $x=(a',g_1(a')+\gamma)$ with $\gamma>2\tau R$. If $y\in E\cap B(x,R)$, then $[x,y]\subset E$: for $z_t=x+t(y-x)$ the function $k(t)=g_1(a'+t(y'-a'))-(1-t)g_1(a')-tg_1(y')$ vanishes at $t=0,1$ and has Lipschitz constant $\le2\tau|y'-a'|$, so $k(t)\le2\tau R(1-t)$ and $(z_t)_d-g_1(z_t')=(1-t)\gamma+t(y_d-g_1(y'))-k(t)>0$ for $0\le t\le1$.

*(ii) Approximation.* For $\sigma\in(0,\frac{R_1}4)$ let $g_\sigma=g*\varphi_\sigma+2\tau\sigma$ on $\{|y'|<3.5R_1\}$, $\varphi_\sigma$ a standard mollifier supported in $\{|y'|\le\sigma\}$. $g_\sigma\in C^\infty$, $\operatorname{Lip}g_\sigma\le\tau$, $g<g_\sigma\le g+3\tau\sigma$. Let $D_\sigma=\{y\in B_{3R_1}:y_d>g_\sigma(y')\}\subset D$. It is star-shaped with respect to $(0,g_\sigma(0)+R_1)$ (as in (i), with $6\tau R_1<R_1$), so it is a domain, and it is a Lipschitz domain. Let $\epsilon_\sigma=\max\{|u(y)|:y\in\overline D\cap\overline{B_{3R_1}},\,y_d\le g(y')+3\tau\sigma\}$; $\epsilon_\sigma\to0$ as $\sigma\to0$ because $u$ is uniformly continuous there and vanishes on the graph of $g$. Let $u_\sigma\in C(\overline{D_\sigma})$ be harmonic in $D_\sigma$ with boundary values $0$ on the graph of $g_\sigma$ and $\operatorname{sgn}(u)(|u|-\epsilon_\sigma)_+$ on $\partial B_{3R_1}\cap\partial D_\sigma$; these are continuous. On $\partial D_\sigma$, $|u-u_\sigma|\le\epsilon_\sigma$; hence also in $D_\sigma$.

*(iii) Conclusion.* Let $\sigma$ be small and $z_\sigma=(0,g_\sigma(0))\in\partial D_\sigma$. As $|z_\sigma|\le3\tau\sigma$ and $|x_1-z_\sigma|\le4\tau R_1+3\tau\sigma<\frac{R_1}8$, $B(x_1,R_1)\subset B(z_\sigma,2R_1)\subset B_{3R_1}$. Theorem KN applies to $D_\sigma,u_\sigma$, $B=B(z_\sigma,2R_1)$, $x=x_1$, $R=R_1$: by (i) with $\gamma=4\tau R_1-g_\sigma(0)>2\tau R_1$ the set $D_\sigma\cap B(x_1,R_1)$ is star-shaped with respect to $x_1$; $u_\sigma\not\equiv0$ since $u\not\equiv0$ on the nonempty open set $D\cap B(x_1,r)$ ($D$ is connected). Let $\sigma\to0$: $H_{u_\sigma}(x_1,r)\to H_u(x_1,r)>0$. So the three radii inequality holds for $u$, $x_1$ and $0<r_1<r_2<r_3<R_1$. This is the convexity of $G$. $\square$

**Lemma 2.2** (cf. [LMNN, Lemma 4]). Let $D$ be $\tau$-flat in $B(p,64\rho)$, $\tau\le\frac1{128}$, and $u$ as in Lemma 2.1 with $u=0$ on $\partial D\cap B(p,64\rho)$. Then $N_u(p,\rho)\le(1+C_1\tau)N_u(p,2\rho)$, $C_1=224$.

*Proof.* We may assume $\tau>0$ (increase $\tau$ slightly and use continuity). Take $R_1=8\rho$ in Lemma 2.1; $a=4\tau R_1=v\rho$, $v=32\tau\le\frac14$. Since $B(x_1,\rho-a)\subset B(p,\rho)$, $B(p,2\rho)\subset B(x_1,2\rho+a)$, $B(x_1,4\rho-a)\subset B(p,4\rho)$, convexity gives
$$N_u(p,\rho)\le G(\log(2\rho+a))-G(\log(\rho-a))\le\frac{\log\frac{2+v}{1-v}}{\log\frac{4-v}{2+v}}\bigl[G(\log(4\rho-a))-G(\log(2\rho+a))\bigr]\le\frac{\log2+2v}{\log2-v}\,N_u(p,2\rho),$$
and $\frac{\log2+2v}{\log2-v}\le1+7v$. $\square$

## 3. Proof of Lemma 4

$L\ge3$ is an integer, to be fixed below depending only on $d$; then $c_1$ is chosen small depending on $d$ and $L$. $C$ denotes constants depending only on $d$, $C(L)$ constants depending on $d$ and $L$. We may assume $\tau>0$. Write $\mu=\mu_k$, $\kappa=k+\frac12\ge\frac32$, $\lambda=\mu/\log2=2\kappa+d$, and $N(r)=N_u(p,r)$, $H(r)=H_u(p,r)$.

Suppose the lemma fails and let $i\ge1$ be minimal with $N(2^{-i}r_0)>\mu$. By Lemma 2.2, $N(2^{-j}r_0)\le(1+C_1\tau)N(2^{-j+1}r_0)$ for $j\ge1$.

**Step 1 ($i$ is large).** If $i\le L+3$, then $N(2^{-i}r_0)\le e^{C_1(L+3)\tau}(\mu-1)\le\mu-1+2C_1(L+3)\tau\mu\le\mu$ if $2C_1(L+3)c_1\le1$. So $i\ge L+4$. Let $\rho=2^{-i}r_0$. For $1\le l\le L+3$, $N(2^l\rho)\le\mu$ by the minimality of $i$, and $N(2^l\rho)\ge(1+C_1\tau)^{-l}N(\rho)\ge\mu-C_1(L+3)\tau\mu$; also $\mu<N(\rho)\le(1+C_1\tau)\mu$. Hence
$$|N(2^l\rho)-\mu|\le\epsilon_1:=C_1(L+3)c_1\qquad(0\le l\le L+3).\tag{3.1}$$
Rescale: $\rho=1$, $p=0$. $D$ is $\tau$-flat in $B_{2^{L+7}}$, because $2^{L+7}\rho\le2^3r_0$.

**Step 2 ($H$ is nearly a power).** Apply Lemma 2.1 with $R_1=2^{L+5}$; $a:=4\tau R_1=2^{L+7}\tau$, $a\mu\le2^{L+7}c_1$; let $c_1$ be so small that $a\le\frac1{100}$. $B(x_1,r-a)\subset B_r\subset B(x_1,r+a)$ for $r>a$. So by (3.1)
$$G(\log(2^{L+4}-a))-G(\log(2^{L+3}+a))\le N(2^{L+3})\le\mu+\epsilon_1,\qquad G(\log(2+a))-G(\log(1-a))\ge N(1)\ge\mu-\epsilon_1 .$$
The lengths of the two intervals differ from $\log2$ by at most $3a$. So the mean slope of $G$ is at most $\lambda+\epsilon_2$ on the first and at least $\lambda-\epsilon_2$ on the second interval, $\epsilon_2=C(\epsilon_1+a\mu)\le C(L)c_1$. By convexity all one-sided derivatives of $G$ on $[\log3,\log2^{L+3}]$ lie in $[\lambda-\epsilon_2,\lambda+\epsilon_2]$. With $g_0:=G(\log4)-\lambda\log4$ we get for $4\le r\le2^{L+2}$, as $H(r)$ lies between $H_u(x_1,r-a)$ and $H_u(x_1,r+a)$,
$$|\log H(r)-g_0-\lambda\log r|\le\epsilon_2(L+3)\log2+(\lambda+\epsilon_2)a\le C(L)c_1 .\tag{3.2}$$

*Flattening.* Let $\mathbb H=\{y_d>0\}$, $T(y)=(y',y_d-g(y'))$, $\tilde u=u\circ T^{-1}$ on $\mathbb H\cap B_{2^{L+4}}$. $\det DT=1$, $|T(y)-y|\le\tau|y|$, $|T^{-1}(y)-y|\le\tau|y|$. $\tilde u\in H^1$ (Caccioppoli's inequality for $u$), $\tilde u=0$ on $\partial\mathbb H$, and
$$\operatorname{div}(A\nabla\tilde u)=0,\qquad A=(DT\,DT^\top)\circ T^{-1},\qquad|A-I|\le3\tau .\tag{3.3}$$
Let $\tilde H(r)=\int_{\mathbb H\cap B_r}\tilde u^2$. Then $H(r/(1+\tau))\le\tilde H(r)\le H((1+\tau)r)$, and (3.2) gives
$$\tilde H(r)=e^{g_0}r^{\lambda}(1+\varepsilon(r)),\qquad|\varepsilon(r)|\le\epsilon_4\le C(L)c_1\qquad(5\le r\le2^{L+1}).\tag{3.4}$$

**Step 3 (a resolvent estimate, uniform in $k$).** Let $\mathbb S_+=\mathbb S^{d-1}\cap\mathbb H$ and $U(t,\omega)=e^{-\kappa t}\tilde u(e^t\omega)$. All norms $\|\cdot\|$ are norms in $L^2(\mathbb R\times\mathbb S_+,dt\,d\omega)$. Let $\phi\in C_c^\infty(\log5,\log2^{L+1})$. *Claim: if $c_1\le c(d)$,*
$$\|\phi U\|^2\le400\bigl(\|\phi'U\|^2+\|\phi''U\|^2\bigr).\tag{3.5}$$
By (3.3), $\Delta\tilde u=\operatorname{div}F$, $F=-(A-I)\nabla\tilde u$. Write $F(e^t\omega)=e^{(\kappa-1)t}(\Phi_r(t,\omega)\,\omega+\Phi_\omega(t,\omega))$, $\Phi_\omega\perp\omega$, $|\Phi|^2=\Phi_r^2+|\Phi_\omega|^2$; so
$$|\Phi|\le3\tau e^{(1-\kappa)t}|\nabla\tilde u(e^t\omega)|.\tag{3.6}$$
Multiplying the equation by $r^2$ and using polar coordinates,
$$\mathcal LU=(\partial_t+\kappa+d-2)\Phi_r+\operatorname{div}_\omega\Phi_\omega,\qquad\mathcal L:=(\partial_t+\kappa)^2+(d-2)(\partial_t+\kappa)+\Delta_\omega .$$
Since $2\phi'U_t=\partial_t(2\phi'U)-2\phi''U$,
$$\mathcal L(\phi U)=(\partial_t+\kappa+d-2)(\phi\Phi_r)-\phi'\Phi_r+\operatorname{div}_\omega(\phi\Phi_\omega)+\partial_t(2\phi'U)-\phi''U+(2\kappa+d-2)\phi'U.\tag{3.7}$$
Let $Y_j$ be an orthonormal basis of $L^2(\mathbb S_+)$ of Dirichlet eigenfunctions: spherical harmonics odd in $y_d$, of degree $n=n_j\in\{1,2,\dots\}$, $-\Delta_\omega Y_j=n(n+d-2)Y_j$. Take the Fourier transform in $t$ and the component along $Y_j$. The operator $\mathcal L$ becomes multiplication by
$$(i\xi+\kappa)^2+(d-2)(i\xi+\kappa)-n(n+d-2)=(i\xi+\kappa-n)(i\xi+\kappa+n+d-2).$$
As $\kappa\in\frac12+\mathbb Z$, its modulus $K$ satisfies $K\ge\max(\frac12,|\xi|)\max(q,|\xi|)$ with $q=\kappa+n+d-2\ge\frac52$. Therefore
$$\frac{|i\xi+\kappa+d-2|}K\le4,\quad\frac{\sqrt{n(n+d-2)}}K\le2,\quad\frac{|\xi|}K\le\frac1q\le1,\quad\frac1K\le\frac2q\le1,\quad\frac{2\kappa+d-2}K\le4 .$$
(First: if $|\xi|\le q$ the numerator is $\le2q$, if $|\xi|>q$ it is $\le2|\xi|$ and $K\ge\xi^2$. Second: $n(n+d-2)\le(n+d-2)^2\le q^2$. Last: $2\kappa+d-2\le2q$.) The vector fields $\nabla_\omega Y_j/\sqrt{n_j(n_j+d-2)}$ are orthonormal, so the components of $\operatorname{div}_\omega(\phi\Phi_\omega)$, divided by $\sqrt{n_j(n_j+d-2)}$, are square summable with sum at most $\|\phi\Phi_\omega\|^2$. By Plancherel, (3.7) gives
$$\|\phi U\|\le4\|\phi\Phi_r\|+2\|\phi\Phi_\omega\|+\|\phi'\Phi_r\|+6\|\phi'U\|+\|\phi''U\| .\tag{3.8}$$
*Weighted Caccioppoli inequality.* Let $\eta$ be Lipschitz with compact support in $(\log5,\log2^{L+1})$. Test (3.3) with $\psi^2\tilde u$, $\psi(y)=\eta(\log|y|)|y|^{(2-d)/2-\kappa}$. As $\frac12\le A\le\frac32$, $\int\psi^2|\nabla\tilde u|^2\le36\int\tilde u^2|\nabla\psi|^2$, and $|\nabla\psi|\le|y|^{-d/2-\kappa}(|\eta'|+(\kappa+\frac d2)|\eta|)$. In the variables $t,\omega$:
$$\|\eta e^{(1-\kappa)t}\nabla\tilde u\|\le6(\kappa+d)\bigl(\|\eta U\|+\|\eta'U\|\bigr).$$
With (3.6), $\|\eta\Phi\|\le\epsilon_5(\|\eta U\|+\|\eta'U\|)$, $\epsilon_5=18\tau(\kappa+d)\le18d\,\tau(1+\mu)\le18d\,c_1$ (note $\kappa\le\mu$). Use this for $\eta=\phi$ and $\eta=\phi'$ in (3.8): $\|\phi U\|\le6\epsilon_5(\|\phi U\|+\|\phi'U\|)+\epsilon_5(\|\phi'U\|+\|\phi''U\|)+6\|\phi'U\|+\|\phi''U\|$. If $\epsilon_5\le\frac1{12}$, then $\|\phi U\|\le14\|\phi'U\|+3\|\phi''U\|$, which implies (3.5).

**Step 4 (contradiction).** For $q\in C_c^1(\log5,\log2^{L+1})$, $q\ge0$, by (3.4) and integration by parts
$$\int q(t)\int_{\mathbb S_+}U^2d\omega\,dt=\int q(t)e^{-\lambda t}\,d\tilde H(e^t)=\int(\lambda q-q')e^{-\lambda t}\tilde H(e^t)\,dt=e^{g_0}\Bigl[\lambda\int q\,dt+\int(\lambda q-q')\,\varepsilon(e^t)\,dt\Bigr],$$
because $U^2dt\,d\omega=e^{-2\kappa t}\tilde u^2e^{-dt}dy$ and $\int q'=0$. Fix $0\ne\phi_0\in C_c^\infty((0,1))$, let $\ell=\log(2^{L+1}/5)$ and $\phi(t)=\phi_0((t-\log5)/\ell)$. If $c_1$, hence $\epsilon_4$, is small depending on $L$ (and on $\phi_0$), then, as $\lambda\ge1$,
$$\|\phi U\|^2\ge\tfrac12e^{g_0}\lambda\,\ell\int\phi_0^2,\qquad\|\phi'U\|^2+\|\phi''U\|^2\le2e^{g_0}\lambda\Bigl[\frac{\int\phi_0'^2}\ell+\frac{\int|(\phi_0'^2)'|}{\ell^2}+\frac{\int\phi_0''^2}{\ell^3}+\frac{\int|(\phi_0''^2)'|}{\ell^4}\Bigr].$$
Together with (3.5) this is false if $\ell$ is larger than an absolute constant. So fix $L$ with this property, and then $c_1=c_1(d,L)=c_1(d)$. $\square$

## 4. Proofs of the theorems

**Theorem 1.** Let $p\in\partial\Omega\cap B_{1/4}$, $0<r\le\rho_0$ ($\rho_0$ from (1.1)), $N:=N_h(p,r)$, $\bar\tau(\rho)=2\omega(128\rho)$. Put $c_2=\frac{c_1}4$, $C_2=d+7$, and assume $N\le\frac{c_2}{\omega(128r)}-C_2$, i.e. $2\bar\tau(r)(N+d+7)\le c_1$. Let $\frac r2<\rho'\le r$. By the monotonicity of $H_h(p,\cdot)$ and Lemma 2.2,
$$N_h(p,\rho')\le\log\frac{H_h(p,2r)}{H_h(p,r/2)}=N_h(p,r)+N_h(p,\tfrac r2)\le(2+C_1\bar\tau(r))N\le2N+1,$$
if $C_1c_1\le1$ (we may decrease $c_1$). Let $k\ge1$ be the least integer with $\mu_k\ge2N+2$. Since $\mu_{k}-\mu_{k-1}=2\log2$ and $\mu_1=(3+d)\log2<d+3$, $\mu_k\le2N+d+4$. So $\bar\tau(\rho')(1+\mu_k)\le\bar\tau(r)(2N+d+5)\le c_1$ and $N_h(p,\rho')\le\mu_k-1$. By (1.1) and Lemma 4 (with $r_0=\rho'$) $N_h(p,2^{-i}\rho')\le\mu_k\le2N+C_2$ for $i\ge0$. As $\rho'\in(\frac r2,r]$ was arbitrary, $N_h(p,\rho)\le2N_h(p,r)+C_2$ for all $\rho\in(0,r]$. The other assertions are immediate consequences ($\omega(0+)=0$). $\square$

**Theorem 2.** Let $C=\frac{2C_1}{\log2}$ and $M=M(h)$; $M<\infty$, because $N_h$ is continuous on the compact set $\overline{\partial\Omega\cap B_{1/4}}\times[\frac{\rho_0}2,\frac1{16}]$ ($H_h>0$ there, by unique continuation in the domain $\Omega$). For $p\in\partial\Omega\cap B_{1/4}$ and $0<r\le\rho_0$ let $J\ge0$ be the integer with $2^Jr\in(\frac{\rho_0}2,\rho_0]$. By Lemma 2.2 at the scales $2^jr$, $0\le j<J$, and since $\bar\tau(2^jr)\log2\le\int_{2^jr}^{2^{j+1}r}\bar\tau(t)\frac{dt}t$,
$$N_h(p,r)\le M\exp\Bigl(C_1\sum_{j<J}\bar\tau(2^jr)\Bigr)\le M\,\mathcal E(r),\qquad\mathcal E(r):=\exp\Bigl(C\int_{128r}^1\omega(t)\frac{dt}t\Bigr).\tag{4.1}$$
By hypothesis $\omega(128r)\mathcal E(r)\to0$ and $\omega(128r)\to0$ as $r\to0$. So there is $r_1=r_1(d,\omega,\rho_0,M)\in(0,\rho_0]$ with $\omega(128r_1)(M\mathcal E(r_1)+C_2)\le c_2$. Then for every $p\in\partial\Omega\cap B_{1/4}$, $N_h(p,r_1)\le M\mathcal E(r_1)\le\frac{c_2}{\omega(128r_1)}-C_2$, and Theorem 1 gives $N_h(p,\rho)\le2M\mathcal E(r_1)+C_2$ for $\rho\le r_1$. For $r_1\le\rho\le\rho_0$ use (4.1), and for $\frac{\rho_0}2\le\rho<\frac1{16}$ the definition of $M$. Hence $S(h)\le2M\mathcal E(r_1)+C_2+M$. With $r_1$ chosen as the largest admissible value of the form $2^{-j}\rho_0$, the right side is a function $\Phi(M)$ depending only on $d,L,\omega$. $\square$

**Corollary 3.** Let $\omega(r)\le\frac{c'}{\log(1/r)}$ for $0<r\le r_2<1$ with $Cc'<1$. Then $\int_r^1\omega(t)\frac{dt}t\le K+c'\log\log\frac1r$ and $\omega(r)\exp(C\int_r^1\omega\frac{dt}t)\le c'e^{CK}(\log\frac1r)^{Cc'-1}\to0$. The two examples: $\int_0\frac{dt}{t\log(1/t)}=\int_0\frac{dt}{t\log(1/t)\log\log(1/t)}=\infty$. Bounded doubling at $p$ implies $H_h(p,2^{-j}r)\ge e^{-jS(h)}H_h(p,r)$, so $h$ vanishes to finite order at $p$. $\square$

## 5. Remarks

1. *Relation to the counterexamples.* In the companion report the slopes in stage $n$ are at least $c/n$ while the degree is $n+O(1)$: the lower bound $N_h(p,r)\ge c/\omega(Cr)-C$ of Theorem 1 is respected and, up to constants, has the right form for one stage. For the moduli between $\frac c{\log(1/r)}$ and the (very slow, not computed) moduli of the counterexamples the question is open. *Heuristics* (not a proof): an increase of the degree from $N$ to $N+J$ needs slopes $\ge cJ/N$; if it could be made in a bounded number of dyadic scales with $J\approx\log N$, then $\omega(r)=C/\log(1/r)$ with a large $C$ would admit counterexamples, so that Corollary 3 would be sharp up to the value of the constant.
2. *Kriventsov–Li.* At a conical point, D. Kriventsov and Z. Li [KL, proof of Theorem 1.3, Step 1] prove by compactness that the doubling index cannot pass a non-characteristic number $\mu$ below a scale depending on $\mu$ and on the domain. Lemma 4 is a quantitative and uniform version for flat points: the scale is determined by $\tau\mu\le c_1(d)$. This uniformity is what allows it to be combined with the growth bound of [LMNN].
3. *Lipschitz domains with small constant.* Lemma 4 also applies there, for $\mu_k\le c_1/\tau-1$: at a boundary point of a domain with Lipschitz constant $\tau$ (flat with constant $\tau$ at all scales) the index either stays below $2N+C_2$, or it is larger than $c/\tau$ at all scales.

## 6. Match with the sheet, literature

*Match.* The verbatim question of N099 (Lipschitz domains) is answered in the companion report. The present result concerns the refinement "for which moduli of continuity of the normal is the index bounded?": the known sufficient condition (Dini) is replaced by the weaker condition of Theorem 2, and the quantitative form $S(h)\le\Phi(M(h))$ holds.

*Literature.* Read: [LMNN, §3.2] through the sheet and the verified report `targets/boundary-doubling-lipschitz/constructor_A.md`, §5 (Lemma D.1, the same as Lemma 2.2 with another constant); [KL] (introduction and proof of Theorem 1.3). Searched (21–22 December 2026): arXiv abstracts with "doubling index" and boundary (13 records), "unique continuation" with boundary and Lipschitz or $C^1$ (29), "Dini" is always assumed in the positive results found (Adolfsson–Escauriaza, Kukavica–Nyström, Banerjee–Garofalo, Kenig–Zhao). Kenig and Zhao show that the Dini condition is sharp for the size of the singular set; this is a different quantity.

*Verdict.* Theorems 1, 2, Corollary 3 and Lemma 4: NEW AS FAR AS WE CAN TELL. Lemmas 1.1, 2.1, 2.2 are known in substance.

## 7. Steps an auditor should attack hardest

1. Step 3 of §3: the identity (3.7), the multiplier bounds (uniform in $\kappa,n,\xi$), and the use of $\kappa\in\frac12+\mathbb Z$.
2. Step 2: $H(r)$ is nearly $e^{g_0}r^\lambda$ with an error independent of $k$, although $\lambda$ may be large (this needs $a\mu\le C(L)c_1$).
3. Step 4: the density formula and the order of the choices $\phi_0\to L\to c_1$.
4. Lemma 2.1, approximation by smooth domains.
5. The passage from dyadic multiples of $r$ to all radii in the proof of Theorem 1.

The weakest step, in the sense of having the most moving parts, is Step 3. The only quoted theorem is that of Kukavica and Nyström.

## 8. References

- [LMNN] A. Logunov, E. Malinnikova, N. Nadirashvili, F. Nazarov, Geom. Funct. Anal. 31 (2021), 1219–1244; arXiv:2104.09012.
- [KN] I. Kukavica, K. Nyström, *Unique continuation on the boundary for Dini domains*, Proc. Amer. Math. Soc. 126 (1998), 441–446.
- [AE] V. Adolfsson, L. Escauriaza, *$C^{1,\alpha}$ domains and unique continuation at the boundary*, Comm. Pure Appl. Math. 50 (1997), 935–969.
- [KL] D. Kriventsov, Z. Li, *Asymptotic expansions for harmonic functions at conical boundary points*, Rev. Mat. Iberoam. 41 (2025), 837–866; arXiv:2307.10517.
- C. Kenig, Z. Zhao, *Examples of non-Dini domains with large singular sets*, Adv. Nonlinear Stud. 23 (2023), 20220058; arXiv:2212.01541.
