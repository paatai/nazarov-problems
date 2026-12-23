Curated by Paata Ivanisvili

# Complement to N099: the boundary doubling index is bounded for some moduli that are not Dini; a dichotomy in $C^1$ domains

- **Problem.** N099 (catalog P132-Q1). The companion report `targets/lipschitz-cone-nodal-count/constructor_A.md` gives $C^1$ domains in every dimension $d\ge3$ for which the boundary doubling index tends to infinity at a point. Question treated here: is the Dini condition sharp, i.e. is there such an example for every modulus of continuity $\omega$ of the normal with $\int_0\omega(t)\,dt/t=\infty$?
- **Time (PT).** Tuesday 22 December 2026, 00:20–00:40; revised 00:56–01:02 after a line-by-line reading (no error found; wording, constants and attribution corrected, Theorem 1 and Theorem 2 slightly strengthened).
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

**Constants.** $\phi_0\in C_c^\infty((0,1))$, $\phi_0\not\equiv0$, is fixed once for all; $m\ge3$ is an integer, fixed at the end of Step 4 and depending only on $\phi_0$; then $c_1=c_1(d)$ is chosen so small that
$$c_1\le\tfrac1{216\,d},\qquad 4C_1(m+3)c_1\le1,\qquad 2^{m+7}c_1\le\tfrac1{100},\qquad \epsilon_4\le\epsilon_0,\tag{3.0}$$
where $\epsilon_4\le C(d,m)c_1$ is defined in (3.4) and $\epsilon_0=\epsilon_0(\phi_0)>0$ in Step 4. $C(m)$ denotes constants depending on $d$ and $m$. We may assume $\tau>0$. As $1+\mu_k\ge1+5\log2>4$ and $\tau(1+\mu_k)\le c_1$, we have $\tau<\frac1{128}$, so Lemmas 2.1 and 2.2 apply. Write $\mu=\mu_k$, $\kappa=k+\frac12\ge\frac32$, $\lambda=\mu/\log2=2\kappa+d$, $N(r)=N_u(p,r)$, $H(r)=H_u(p,r)$.

Suppose the lemma fails and let $i\ge1$ be minimal with $N(2^{-i}r_0)>\mu$. By Lemma 2.2, $N(2^{-j}r_0)\le(1+C_1\tau)N(2^{-j+1}r_0)$ for $j\ge1$.

**Step 1 ($i$ is large).** If $i\le m+3$, then $N(2^{-i}r_0)\le e^{C_1(m+3)\tau}(\mu-\frac12)\le\mu-\frac12+2C_1(m+3)\tau\mu\le\mu$ by (3.0). So $i\ge m+4$. Let $\rho=2^{-i}r_0$. By the minimality of $i$
    10|$$N(\rho)>\mu,\qquad N(2^l\rho)\le\mu\quad(1\le l\le m+3).\tag{3.1}$$
Rescale: $\rho=1$, $p=0$. $D$ is $\tau$-flat in $B_{2^{m+7}}$, because $2^{m+7}\rho\le2^3r_0$.

**Step 2 ($H$ is nearly a power).** Apply Lemma 2.1 with $R_1=2^{m+5}$, and let $a:=4\tau R_1=2^{m+7}\tau$; so $a\le\frac1{100}$ and $a\mu\le2^{m+7}c_1$. $B(x_1,r-a)\subset B_r\subset B(x_1,r+a)$ for $r>a$. So by (3.1)
$$G(\log(2^{m+4}-a))-G(\log(2^{m+3}+a))\le N(2^{m+3})\le\mu,\qquad G(\log(2+a))-G(\log(1-a))\ge N(1)>\mu .$$
The first interval has length at least $\log2-a$, the second has length at most $\log2+2a$. So the mean slope of $G$ is at most $\lambda+\epsilon_2$ on the first and at least $\lambda-\epsilon_2$ on the second, with $\epsilon_2=3a\lambda\le C(m)c_1$. By convexity all one-sided derivatives of $G$ on $[\log3,\log2^{m+3}]$ lie in $[\lambda-\epsilon_2,\lambda+\epsilon_2]$. With $g_0:=G(\log4)-\lambda\log4$ we get for $4\le r\le2^{m+2}$, as $H(r)$ lies between $H_u(x_1,r-a)$ and $H_u(x_1,r+a)$ and $r\pm a\in[3,2^{m+3}]$,
$$|\log H(r)-g_0-\lambda\log r|\le\epsilon_2(m+3)\log2+\lambda a\le C(m)c_1 .\tag{3.2}$$

*Flattening.* Let $\mathbb H=\{y_d>0\}$, $T(y)=(y',y_d-g(y'))$, $\tilde u=u\circ T^{-1}$ on $\mathbb H\cap B_{2^{m+4}}$. $\det DT=1$, $|T(y)-y|\le\tau|y|$, $|T^{-1}(y)-y|\le\tau|y|$. $\tilde u\in H^1$ (Caccioppoli's inequality for $u$), $\tilde u=0$ on $\partial\mathbb H$, and
$$\operatorname{div}(A\nabla\tilde u)=0,\qquad A=(DT\,DT^\top)\circ T^{-1},\qquad|A-I|\le3\tau .\tag{3.3}$$
    20|Let $\tilde H(r)=\int_{\mathbb H\cap B_r}\tilde u^2$. Then $H(r/(1+\tau))\le\tilde H(r)\le H((1+\tau)r)$, and (3.2) gives, since $\lambda\tau\le2c_1$,
$$\tilde H(r)=e^{g_0}r^{\lambda}(1+\varepsilon(r)),\qquad|\varepsilon(r)|\le\epsilon_4\le C(m)c_1\qquad(5\le r\le2^{m+1}).\tag{3.4}$$

**Step 3 (a resolvent estimate, uniform in $k$).** Let $\mathbb S_+=\mathbb S^{d-1}\cap\mathbb H$, with points $\theta$, and $U(t,\theta)=e^{-\kappa t}\tilde u(e^t\theta)$. All norms $\|\cdot\|$ are norms in $L^2(\mathbb R\times\mathbb S_+,dt\,d\theta)$. Let $\phi\in C_c^\infty(\log5,\log2^{m+1})$. *Claim:*
$$\|\phi U\|^2\le400\bigl(\|\phi'U\|^2+\|\phi''U\|^2\bigr).\tag{3.5}$$
By (3.3), $\Delta\tilde u=\operatorname{div}F$, $F=-(A-I)\nabla\tilde u$. Write $F(e^t\theta)=e^{(\kappa-1)t}(\Phi_r(t,\theta)\,\theta+\Phi_\theta(t,\theta))$, $\Phi_\theta\perp\theta$, $|\Phi|^2=\Phi_r^2+|\Phi_\theta|^2$; so
$$|\Phi|\le3\tau e^{(1-\kappa)t}|\nabla\tilde u(e^t\theta)|.\tag{3.6}$$
Multiplying the equation by $r^2$ and using polar coordinates,
$$\mathcal LU=(\partial_t+\kappa+d-2)\Phi_r+\operatorname{div}_\theta\Phi_\theta,\qquad\mathcal L:=(\partial_t+\kappa)^2+(d-2)(\partial_t+\kappa)+\Delta_\theta .$$
Since $2\phi'U_t=\partial_t(2\phi'U)-2\phi''U$,
    30|$$\mathcal L(\phi U)=(\partial_t+\kappa+d-2)(\phi\Phi_r)-\phi'\Phi_r+\operatorname{div}_\theta(\phi\Phi_\theta)+\partial_t(2\phi'U)-\phi''U+(2\kappa+d-2)\phi'U.\tag{3.7}$$
These identities are understood weakly ($A$ is only bounded and measurable): $\phi U\in H_0^1(\mathbb R\times\mathbb S_+)$, $\phi\Phi\in L^2$, both have compact support in $t$, and the test functions vanish on $\mathbb R\times\partial\mathbb S_+$, so neither $\Delta_\theta$ nor $\operatorname{div}_\theta$ produces a boundary term.

Let $Y_j$ be an orthonormal basis of $L^2(\mathbb S_+)$ of Dirichlet eigenfunctions: spherical harmonics odd in $y_d$, of degree $n=n_j\in\{1,2,\dots\}$, $-\Delta_\theta Y_j=n(n+d-2)Y_j$. Test (3.7) with $e^{-i\xi t}Y_j(\theta)$, that is, take the Fourier transform in $t$ and the component along $Y_j$. The operator $\mathcal L$ becomes multiplication by
$$(i\xi+\kappa)^2+(d-2)(i\xi+\kappa)-n(n+d-2)=(i\xi+\kappa-n)(i\xi+\kappa+n+d-2).$$
As $\kappa\in\frac12+\mathbb Z$, its modulus $K$ satisfies $K\ge\max(\frac12,|\xi|)\max(q,|\xi|)$ with $q=\kappa+n+d-2\ge\frac52$. Therefore
$$\frac{|i\xi+\kappa+d-2|}K\le4,\quad\frac{\sqrt{n(n+d-2)}}K\le2,\quad\frac{|\xi|}K\le\frac1q\le1,\quad\frac1K\le\frac2q\le1,\quad\frac{2\kappa+d-2}K\le4 .$$
(First: if $|\xi|\le q$ the numerator is $\le2q$, if $|\xi|>q$ it is $\le2|\xi|$ and $K\ge\xi^2$. Second: $n(n+d-2)\le(n+d-2)^2\le q^2$. Last: $2\kappa+d-2\le2q$.) The component of $\operatorname{div}_\theta(\phi\Phi_\theta)$ along $Y_j$ is $-\int_{\mathbb S_+}\phi\Phi_\theta\cdot\nabla_\theta Y_j$, and the vector fields $\nabla_\theta Y_j/\sqrt{n_j(n_j+d-2)}$ are orthonormal; so these components, divided by $\sqrt{n_j(n_j+d-2)}$, are square summable with sum at most $\|\phi\Phi_\theta\|^2$. By Plancherel, (3.7) gives
$$\|\phi U\|\le4\|\phi\Phi_r\|+2\|\phi\Phi_\theta\|+\|\phi'\Phi_r\|+6\|\phi'U\|+\|\phi''U\| .\tag{3.8}$$
*Weighted Caccioppoli inequality.* Let $\eta$ be Lipschitz with compact support in $(\log5,\log2^{m+1})$. Test (3.3) with $\psi^2\tilde u$, $\psi(y)=\eta(\log|y|)|y|^{(2-d)/2-\kappa}$. As $\frac12\le A\le\frac32$, $\int\psi^2|\nabla\tilde u|^2\le36\int\tilde u^2|\nabla\psi|^2$, and $|\nabla\psi|\le|y|^{-d/2-\kappa}(|\eta'|+(\kappa+\frac d2)|\eta|)$. In the variables $t,\theta$:
    40|$$\|\eta e^{(1-\kappa)t}\nabla\tilde u\|\le6(\kappa+d)\bigl(\|\eta U\|+\|\eta'U\|\bigr).$$
With (3.6), $\|\eta\Phi\|\le\epsilon_5(\|\eta U\|+\|\eta'U\|)$, $\epsilon_5=18\tau(\kappa+d)\le18d\,\tau(1+\mu)\le18d\,c_1\le\frac1{12}$ (note $\kappa\le\mu$). Use this for $\eta=\phi$ and $\eta=\phi'$ in (3.8): $\|\phi U\|\le6\epsilon_5(\|\phi U\|+\|\phi'U\|)+\epsilon_5(\|\phi'U\|+\|\phi''U\|)+6\|\phi'U\|+\|\phi''U\|$. Hence $\|\phi U\|\le14\|\phi'U\|+3\|\phi''U\|$, which implies (3.5).

**Step 4 (contradiction).** For $q\in C_c^1(\log5,\log2^{m+1})$, $q\ge0$, by (3.4) and integration by parts
$$\int q(t)\int_{\mathbb S_+}U^2d\theta\,dt=\int q(t)e^{-\lambda t}\,d\tilde H(e^t)=\int(\lambda q-q')e^{-\lambda t}\tilde H(e^t)\,dt=e^{g_0}\Bigl[\lambda\int q\,dt+\int(\lambda q-q')\,\varepsilon(e^t)\,dt\Bigr],$$
because $U^2dt\,d\theta=e^{-2\kappa t}\tilde u^2e^{-dt}dy$ and $\int q'=0$. Let $\ell=\log(2^{m+1}/5)\ge1$ and $\phi(t)=\phi_0((t-\log5)/\ell)$. If $\epsilon_4\le\epsilon_0(\phi_0)$, then, as $\lambda\ge1$,
$$\|\phi U\|^2\ge\tfrac12e^{g_0}\lambda\,\ell\int\phi_0^2,\qquad\|\phi'U\|^2+\|\phi''U\|^2\le2e^{g_0}\lambda\Bigl[\frac{\int\phi_0'^2}\ell+\frac{\int|(\phi_0'^2)'|}{\ell^2}+\frac{\int\phi_0''^2}{\ell^3}+\frac{\int|(\phi_0''^2)'|}{\ell^4}\Bigr].$$
Together with (3.5) this is false if $\ell$ is larger than a constant depending only on $\phi_0$. So fix $m$ with this property, and then $c_1=c_1(d)$ with (3.0). $\square$

## 4. Proofs of the theorems

    50|**Theorem 1.** Let $p\in\partial\Omega\cap B_{1/4}$, $0<r\le\rho_0$ ($\rho_0$ from (1.1)), $N:=N_h(p,r)$, $\bar\tau:=\bar\tau(r)=2\omega(128r)$; $\Omega$ is $\bar\tau$-flat in $B(p,64r)$. Put $c_2=\frac{c_1}4$, $C_2=d+7$, and assume $N\le\frac{c_2}{\omega(128r)}-C_2$, i.e. $2\bar\tau(N+d+7)\le c_1$.

*(a) $N_h(p,\rho')\le N+1$ for $\frac r2\le\rho'\le r$.* Let $H=H_h(p,\cdot)$, $\delta=\log\frac r{\rho'}$, and let $x_1$, $G$ be as in Lemma 2.1 with $R_1=8r$, $a=32\bar\tau r=vr$, $v\le\frac14$. We have
$$N_h(p,\rho')-N=\log\frac{H(r)}{H(\rho')}-\log\frac{H(2r)}{H(2\rho')} .$$
Let $\sigma$ be the mean slope of $G$ on $[\log(\rho'-a),\log(r+a)]$. This interval has length $\le\delta+4v$ (as $\frac a{\rho'}\le2v\le\frac12$), so the first logarithm is $\le\sigma(\delta+4v)$. By convexity the slopes of $G$ to the right of $\log(r+a)$ are $\ge\sigma$. As $2\rho'+a\ge r+a$, the second logarithm is $\ge\sigma\log\frac{2r-a}{2\rho'+a}\ge\sigma(\delta-2v)$ if $2r-a>2\rho'+a$; otherwise $\delta\le2v$ and it is $\ge0\ge\sigma(\delta-2v)$. In the same way $N\ge\sigma\log\frac{2-v}{1+v}\ge\frac\sigma3$. So $N_h(p,\rho')\le N+6v\sigma\le N+18vN=N+576\bar\tau N\le N+288c_1\le N+1$.

*(b) Conclusion.* Let $k\ge1$ be the least integer with $\mu_k\ge N+\frac32$. Since $\mu_k-\mu_{k-1}=2\log2<\frac32$ and $\mu_1=(3+d)\log2<d+3$, we have $\mu_k\le N+d+3$. So $\bar\tau(1+\mu_k)\le c_1$, and $N_h(p,\rho')\le\mu_k-\frac12$ for $\frac r2<\rho'\le r$ by (a). By Lemma 4 (with $r_0=\rho'$, $\tau=\bar\tau$) $N_h(p,2^{-i}\rho')\le\mu_k\le N+C_2$ for $i\ge0$. As $\rho'\in(\frac r2,r]$ was arbitrary, $N_h(p,\rho)\le N_h(p,r)+C_2$ for all $\rho\in(0,r]$. The other assertions are immediate consequences ($\omega(0+)=0$, and $N_h(p,\cdot)$ is continuous on $[r,\rho_0]$). $\square$

**Theorem 2.** Let $C_*=\frac{2C_1}{\log2}$ and $M=M(h)$; $M<\infty$, because $N_h$ is continuous on the compact set $\overline{\partial\Omega\cap B_{1/4}}\times[\frac{\rho_0}2,\frac1{16}]$ ($H_h>0$ there, by unique continuation in the domain $\Omega$). For $p\in\partial\Omega\cap B_{1/4}$ and $0<r\le\rho_0$ let $J\ge0$ be the integer with $2^Jr\in(\frac{\rho_0}2,\rho_0]$. By Lemma 2.2 at the scales $2^jr$, $0\le j<J$, and since $\bar\tau(2^jr)\log2\le\int_{2^jr}^{2^{j+1}r}\bar\tau(t)\frac{dt}t$,
$$N_h(p,r)\le M\exp\Bigl(C_1\sum_{j<J}\bar\tau(2^jr)\Bigr)\le M\,\mathcal E(r),\qquad\mathcal E(r):=\exp\Bigl(C_*\int_{128r}^1\omega(t)\frac{dt}t\Bigr).\tag{4.1}$$
    60|By hypothesis $\liminf_{r\to0}\omega(128r)\mathcal E(r)=0$, and $\omega(128r)\to0$. So there is $r_1\in(0,\rho_0]$, depending only on $d,\omega,\rho_0,M$, with $\omega(128r_1)(M\mathcal E(r_1)+C_2)\le c_2$. Then for every $p\in\partial\Omega\cap B_{1/4}$, $N_h(p,r_1)\le M\mathcal E(r_1)\le\frac{c_2}{\omega(128r_1)}-C_2$, and Theorem 1 gives $N_h(p,\rho)\le M\mathcal E(r_1)+C_2$ for $\rho\le r_1$. For $r_1\le\rho\le\rho_0$ use (4.1) ($\mathcal E$ is nonincreasing), and for $\frac{\rho_0}2\le\rho<\frac1{16}$ the definition of $M$. Hence $S(h)\le M\mathcal E(r_1)+C_2$. The infimum $\Phi(M)$ of the right side over all admissible $r_1$ depends only on $d,L,\omega,M$. $\square$

**Corollary 3.** Let $\omega(r)\le\frac{c'}{\log(1/r)}$ for $0<r\le r_2<1$ with $C_*c'<1$. Then $\int_r^1\omega(t)\frac{dt}t\le K+c'\log\log\frac1r$ and $\omega(r)\exp(C_*\int_r^1\omega\frac{dt}t)\le c'e^{C_*K}(\log\frac1r)^{C_*c'-1}\to0$. The two examples: $\int_0\frac{dt}{t\log(1/t)}=\int_0\frac{dt}{t\log(1/t)\log\log(1/t)}=\infty$. Bounded doubling at $p$ implies $H_h(p,2^{-j}r)\ge e^{-jS(h)}H_h(p,r)$, so $h$ vanishes to finite order at $p$. $\square$

## 5. Remarks

1. *Relation to the counterexamples.* In the companion report the degree is raised by $1$ in each stage, and the slopes in the stage where the degree is about $n$ are at least $c/n$; the lower bound $N_h(p,r)\ge c/\omega(128r)-C$ of Theorem 1 is respected and (heuristically) has the right form for one stage. For the moduli between $\frac c{\log(1/r)}$ and the (very slow, not computed) moduli of the counterexamples the question is open. *Heuristics* (not a proof): by Lemma 2.2 an increase of the degree from $N$ to $N+J$ within a bounded number of dyadic scales needs slopes $\ge cJ/N$; if it could be made in a bounded number of dyadic scales with $J\approx\log N$, then $\omega(r)=C/\log(1/r)$ with a large $C$ would admit counterexamples, so that Corollary 3 would be sharp up to the value of the constant.
2. *Kriventsov–Li.* The qualitative statement "$N_h(p,\cdot)$ is bounded or tends to infinity" is contained in [KL, Theorem 1.3]: at a conical point, in particular at each boundary point of a $C^1$ domain, the limit of the doubling index exists in $[0,\infty]$, and if it is finite, it is the index of a homogeneous solution in the tangent cone. In Step 1 of their proof they show by compactness that the index cannot pass a non-characteristic number $\mu$ below a scale depending on $\mu$ and on the domain. Lemma 4 is a quantitative and uniform version for flat points: the scale is determined by $\tau\mu\le c_1(d)$. This uniformity is what allows it to be combined with the growth bound of [LMNN].
3. *The condition $\tau\mu_k\le c_1$ has the right order*, already for $d=2$. In the plane sector $\{y_2>\tau|y_1|\}$, $\tau=\tan\beta$, the exponents are $\frac{n\pi}{\pi-2\beta}$, $n\ge1$; if a domain passes slowly from a half-plane (large scales) to this sector (small scales), the solution of degree $n$ acquires the degree $\frac{n\pi}{\pi-2\beta}$, which is larger than $n+\frac12$ as soon as $\beta n>\frac\pi4$.
4. *Lipschitz domains with small constant.* Suppose that $\Omega$ is $\tau$-flat in $B(p,64r_*)$, $\tau\le\frac1{128}$, and $h=0$ on $\partial\Omega\cap B(p,64r_*)$. The proof of Theorem 1 with $\bar\tau=\tau$ gives: if $N_h(p,r)\le\frac{c_1}{2\tau}-C_2$ for some $r\le r_*$, then $N_h(p,\rho)\le N_h(p,r)+C_2$ for all $\rho\le r$. So either $N_h(p,\cdot)$ is bounded near $0$, or $N_h(p,r)>\frac{c_1}{2\tau}-C_2$ for all $r\le r_*$.

    70|## 6. Match with the sheet, literature

*Match.* The verbatim question of N099 (Lipschitz domains) is answered in the companion report. The present result concerns the refinement "for which moduli of continuity of the normal is the index bounded?": the known sufficient condition (Dini) is replaced by the weaker condition of Theorem 2, and the quantitative form $S(h)\le\Phi(M(h))$ holds.

*Literature.* Read: [LMNN, §3.2] through the sheet and the report `targets/boundary-doubling-lipschitz/constructor_A.md`, §5 (Lemma D.1, the same as Lemma 2.2 with another constant); [KL] (introduction and proof of Theorem 1.3). Searched (21–22 December 2026): arXiv abstracts with "doubling index" and boundary (13 records), "unique continuation" with boundary and Lipschitz or $C^1$ (29). For non-convex domains a Dini condition is assumed in all positive results found [AE], [KN], Banerjee–Garofalo, Kenig–Zhao; in convex domains the frequency is monotone and the index is bounded without it [AEK]. Kenig and Zhao show that the Dini condition is sharp for the size of the singular set; this is a different quantity.

*Verdict.* Theorem 2, Corollary 3, Lemma 4 and the quantitative form of Theorem 1: NEW AS FAR AS WE CAN TELL. The qualitative dichotomy: known [KL]. Lemmas 1.1, 2.1, 2.2 are known in substance.

## 7. Steps an auditor should attack hardest

1. Step 3 of §3: the identity (3.7), the multiplier bounds (uniform in $\kappa,n,\xi$), and the use of $\kappa\in\frac12+\mathbb Z$.
2. Step 2: $H(r)$ is nearly $e^{g_0}r^\lambda$ with an error independent of $k$, although $\lambda$ may be large (this needs $a\mu\le C(m)c_1$).
3. Step 4: the density formula and the order of the choices $\phi_0\to m\to c_1$.
4. Lemma 2.1, approximation by smooth domains.
5. The passage from dyadic multiples of $r$ to all radii in the proof of Theorem 1, part (a).

The weakest step, in the sense of having the most moving parts, is Step 3. The only quoted theorem is that of Kukavica and Nyström.

## 8. References

- [LMNN] A. Logunov, E. Malinnikova, N. Nadirashvili, F. Nazarov, Geom. Funct. Anal. 31 (2021), 1219–1244; arXiv:2104.09012.
- [KN] I. Kukavica, K. Nyström, *Unique continuation on the boundary for Dini domains*, Proc. Amer. Math. Soc. 126 (1998), 441–446.
- [AEK] V. Adolfsson, L. Escauriaza, C. Kenig, *Convex domains and unique continuation at the boundary*, Rev. Mat. Iberoamericana 11 (1995), 513–525.
- [AE] V. Adolfsson, L. Escauriaza, *$C^{1,\alpha}$ domains and unique continuation at the boundary*, Comm. Pure Appl. Math. 50 (1997), 935–969.
- [KL] D. Kriventsov, Z. Li, *Asymptotic expansions for harmonic functions at conical boundary points*, Rev. Mat. Iberoam. 41 (2025), 837–866; arXiv:2307.10517.
- C. Kenig, Z. Zhao, *Examples of non-Dini domains with large singular sets*, Adv. Nonlinear Stud. 23 (2023), 20220058; arXiv:2212.01541.

---

## Errata after the audit

*Added on 22 December 2026, 02:04 PT. The version that was audited and is quoted in the reports has the md5 abb15fa3b56afed4377c9df06dea3ca3; nothing above this line was changed.*

The hostile audit (`audit_hostile_A.md`, 01:50 PT) and the blind reconstruction of level 1 (`blind_reconstruction_A.md`, 01:31 PT) confirm all claims. No step of a proof changes. The status line at the top ("not yet audited") is superseded: the results are **verified**. S1, S2, m1–m6 are the numbers of the audit.

1. **S1 (credit; to be added to the header, to §5 and to §6).** H. Koch, D. Tataru, *Carleman estimates and unique continuation for second-order elliptic equations with nonsmooth coefficients*, Comm. Pure Appl. Math. 54 (2001), no. 3, 339–360. The **interior analogue of Theorem 2 with the same borderline is known**: by their Theorem 1 strong unique continuation holds at $0$ for $\partial_i(g^{ij}\partial_ju)=0$ if the sequence of the suprema of $|x||\nabla g|$ over dyadic annuli is small in weak $\ell^1$, which allows $|x||\nabla g|\le\varepsilon/\log(1/|x|)$ with small $\varepsilon$. Their Proposition 5.1 (exponents that stay away from the spectrum; perturbations of size $\ll\kappa^{-1}$ are harmless for the exponent $\kappa$) is the interior counterpart of Step 3 of Lemma 4. Their theorem does not imply Theorem 2: a flattened $C^1$ boundary gives $|g-I|\lesssim\omega$ but no bound for $\nabla g$, and Theorem 2 bounds the index uniformly in the boundary point.
2. **S2 (credit; §§5, 6).** W. Jiang, J. Wang, *Geometric sets of elliptic equations with Dini coefficients*, arXiv:2609.17224 (September 2026), Theorem 3.8: almost monotonicity of the doubling index in the interior for equations with continuous coefficients. This is the closest interior version of Lemma 4. There the index is assumed to be bounded by $\Lambda$ at all points and scales, and the condition on the modulus is exponential in $\Lambda$; in Lemma 4 the condition is linear in the index, and nothing is assumed about smaller scales.
3. **m1 (§2, Theorem KN; §8).** The three radii inequality is Lemma 3 of [LMNN] (arXiv:2104.09012) and Lemma 3.1 of [KN], not "[LMNN, Lemma 2]". The same correction applies to `blind_statements_A.md`. The hypotheses are quoted correctly.
4. **m2 (an equivalent form of the hypothesis of Theorem 2; from the audit, used on the sheet).** Let $W(r)=\int_r^1\omega(t)\frac{dt}t$. For nondecreasing $\omega$,
$$\liminf_{r\to0}\omega(r)e^{C_*W(r)}=0\iff W(r)-\tfrac1{C_*}\log\log\tfrac1r\ \text{ is not bounded below as }r\to0 .$$
*Proof.* Let $s=\log\frac1r$. If $\omega e^{C_*W}\ge c>0$ for small $r$, then $\frac{d}{ds}e^{C_*W}=C_*\omega e^{C_*W}\ge C_*c$, so $W\ge\frac1{C_*}\log s-C$. Conversely let $r_j\to0$ and $\varepsilon_j=\omega(r_j)e^{C_*W(r_j)}\to0$. Define $r_j'$ by $\log\frac{r_j}{r_j'}=\frac1{\omega(r_j)}$. As $\omega$ is nondecreasing, $W(r_j')\le W(r_j)+1$, while $\log\log\frac1{r_j'}\ge\log\frac1{\omega(r_j)}=C_*W(r_j)+\log\frac1{\varepsilon_j}$. So $W(r_j')-\frac1{C_*}\log\log\frac1{r_j'}\le1-\frac1{C_*}\log\frac1{\varepsilon_j}\to-\infty$. $\square$
*Consequence.* If the index is unbounded at $p$, then $W(r)\ge\frac1{C_*}\log\log\frac1r-C$ for small $r$ (by (4.1) at $p$ and the second alternative of Theorem 1, $\omega e^{C_*W}$ is bounded below near $0$).
5. **m3 ($d=2$).** The statements are correct for $d=2$, but there the index is bounded for every Lipschitz domain (sheet N099, item (2)); so the second alternative of Theorem 1 never occurs in the plane. The content is $d\ge3$.
6. **m4 (§5, Remark 1, heuristics).** Delete "with $J\approx\log N$". If $J$ degrees are gained in a bounded number of dyadic scales with slopes of order $J/N$, the modulus is of order $1/\log(1/r)$ for every $J\ge1$.
7. **m5 (references to be added).** X. Tolsa, Comm. Pure Appl. Math. 76 (2023), no. 2, 305–336 (for $C^1$ domains the normal derivative of $h\not\equiv0$ vanishes at most on a null set of $\partial\Omega\cap B_1$; his proof gives no bound for the frequency, not even at a single point). J. Zhu, J. Zhuge, Adv. Math. 502 (2026), 111150, arXiv:2303.02046, Remark 3.6 (bounded index for quasiconvex domains with a Dini-type modulus, stated without proof). A. Banerjee, N. Garofalo, J. Differential Equations 261 (2016), 6718–6757. C. Jeznach, arXiv:2507.23614 (for general coefficients the essentially sharp modulus for strong unique continuation is log-Lipschitz). J. M. Gallegos, Calc. Var. Partial Differential Equations 62 (2023), 113, "Further questions" (see item 2 of `constructor_A2.md`).
8. **§6, relation to the quantitative question on the sheet.** That question asks for a bound of $S(h)$ by a function $\Phi_{d,L}$ of the supremum of $N_h$ over the scales between $R/64$ and $R/16$. In Theorem 2 the function $\Phi$ depends in addition on $\omega$, and $M(h)$ includes the scales down to $\rho_0/2$. For $d\ge3$ a bound without $\omega$ does not exist, by the companion result.
9. **m6 (header).** The file is from 00:59 PT; the interval "00:56–01:02" is wrong.

Remarks of the blind reconstruction (no corrections): Lemma 4 holds with the hypothesis $N_u(p,r_0)\le\mu_k$ in place of $N_u(p,r_0)\le\mu_k-\frac12$ and with $B(p,2r_0)$ in place of $B(p,64r_0)$; $\rho_0$ and $\Phi$ can be chosen independent of $L$.
