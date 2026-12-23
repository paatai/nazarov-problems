Curated by Paata Ivanisvili

# Blind reconstruction, level 1: problem N091, target `nodal-large-components`

Read before the proofs were written: `blind_statements_A.md` (md5 8f7bde4773eaf3a5ab4d1553f14fd542) and the rules for blind reconstructions. Neither any other file of this target nor the sheet N091 was opened. The literature was searched only after the proofs were complete (Section 11).

## Verdict

| Statement | Verdict |
|---|---|
| Theorem 1 (sphere, second moment, all levels $u$) | **VALID**, complete proof |
| Theorem 2 (plane, rotation-invariant spectral measure in an annulus) | **VALID**, complete proof |
| Corollary 3 (a), (b), (c) | **VALID**, complete proof |
| Proposition 4 | **VALID**, complete proof, with $c_0=1$ |

No correction of the statements is needed. The proof gives a bit more: Theorem 2 holds on the sphere too, $\mathbb E M_R^2\le CR^{2-2c}$ for arcs of span $R/n$, $1\le R\le\kappa_0n$ (Section 7).

**Route.** $M_r$ is as in Theorem 2, $\lambda_r$ is the mean maximal number per unit area of non-overlapping arcs of span $r$, $\Lambda_r=r\lambda_r$, $A_r=\|M_r\|_2/r$.

1. Cutting an arc of span $Kr$ into arcs of span $r$ gives $\Lambda_{Kr}\le\Lambda_r$ for integers $K$, with constant exactly 1 (Section 3).
2. *Concentration* (Section 2). If $G$ is a functional of the angular modes $|m|\le M$ of the field about a point, then the average of its translates over a disc of radius $\ell$ has variance at most $C\frac M\ell\operatorname{Var}G$. The proof uses the chaos expansion, but only ONE variable of each kernel. Counts of level arcs at scale $r$ depend, up to an error $r^{-4}$ in $L^2$, only on the modes $|m|\le Cr$ (Section 4).
3. Hence $A_{Kr}\le C(\Lambda_r+K^{-1/2}A_r+r^{-4})$ (Section 5).
4. *Isotropy against straightness* (Section 6). If $\Lambda_{Kr}>(1-\delta)\Lambda_r$, then most arcs of span $Kr$ are almost straight. They do not cross, so in discs of an intermediate size they are almost parallel. By 2. and isotropy, the directions in such a disc are equidistributed up to an error that is small compared with $A_r$. So either $\Lambda_{Kr}\le(1-\delta)\Lambda_r$ or $\Lambda_r\le\eta A_r+C_\eta r^{-4}$.
5. 3. and 4. give the decay of $\Lambda_r+\epsilon_*A_r$ like a power of $r$ (Section 7).

## 0. Setting and notation

Two cases are treated together.

*Plane.* $X=\mathbb R^2$, $d(x,y)=|x-y|$, $F$ as in the statement.
*Sphere.* $X=n\mathbb S^2$ is the sphere of radius $n$, $d$ its geodesic distance, $F(x)=f_n(x/n)$. So diameter $R/n$ on $\mathbb S^2$ is diameter $R$ on $X$.

$|\cdot|$ is area and $\mathcal H^1$ length; $B(x,\rho)$ and $\bar B(x,\rho)$ are open and closed discs; $D^{+\rho}=\{x:d(x,D)\le\rho\}$; $[x,y]$ is the shortest geodesic; $o$ is a base point (origin, north pole); $Z=\{F=u\}$. Always $\rho^2\le|B(x,\rho)|\le\pi\rho^2$ (sphere: $\rho\le\pi n$, area $2\pi n^2(1-\cos\frac\rho n)$).

$C,c$ are positive constants that depend only on $a,b$ in the plane and are absolute on the sphere. They never depend on $u$, $n$ or the scales. On the sphere we assume $n\ge n_0$ with an absolute $n_0$, and all scales are at most $\kappa_0n$, where the absolute constant $\kappa_0\in(0,\frac1{100})$ is fixed at the end of Section 6.

*Charts.* In the plane let $\Psi_z(x)=x-z$. On the sphere let $\Psi_z$ be the gnomonic projection at $z$, $\Psi_z(x)=n\tan\frac{d(z,x)}n\cdot(\cos\phi,\sin\phi)$, where $\phi$ is the angle at $z$ with respect to a frame at $z$. It maps geodesics to straight lines, commutes with rotations about $z$, and on $B(z,\rho)$, $\rho\le\frac n4$, it is bi-Lipschitz with constant $1+C(\rho/n)^2$. For $x\ne y$ near $z$ let $\vartheta_z(x,y)\in\mathbb R/\pi\mathbb Z$ be the direction of the line through $\Psi_z(x)$ and $\Psi_z(y)$.

*Isometries.* For $z\in X$ let $g_z$ be the translation by $z$, respectively the rotation of the sphere that moves $o$ to $z$ along the great circle through $o$ and $z$. If $d(o,z)\le\kappa n$ with small $\kappa$, then as a matrix $\|g_z-I\|\le\kappa$, so the map $\Psi_o\circ g_z\circ\Psi_o^{-1}$ has a differential $I+O(\kappa)$ on the disc of radius $\kappa n$. Hence
$$|\vartheta_o(g_zx,g_zy)-\vartheta_o(x,y)|\le C\kappa\qquad(x,y\in B(o,\kappa n),\ d(o,z)\le\kappa n).\tag{0.1}$$
(In the plane the difference is 0.)

*Gaussian Hilbert space.* Let $\mathcal H$ be a real Hilbert space with vectors $e_x$, $x\in X$, whose span is dense, $\langle e_x,e_y\rangle=\mathbb EF(x)F(y)$, and let $W$ be the isonormal process on $\mathcal H$ with $F(x)=W(e_x)$.

- Plane: $\mathcal H=\{v\in L^2(\rho;\mathbb C):v(-\omega)=\overline{v(\omega)}\}$, $e_x(\omega)=e^{i\langle x,\omega\rangle}$.
- Sphere: $\mathcal H$ is the space of real spherical harmonics of degree $n$ on $X$ with $\langle v,v'\rangle=\frac{2n+1}{|X|}\int_Xvv'$, and $e_x$ is the reproducing kernel, $\langle v,e_x\rangle=v(x)$, $e_x(y)=P_n(\cos\frac{d(x,y)}n)$.

An isometry $g$ acts by an orthogonal operator $\pi(g)$ with $\pi(g)e_x=e_{gx}$; so $F\circ g(x)=W(\pi(g)e_x)$. For the translation by $z$, $\pi(g_z)$ is the multiplication by $e^{i\langle z,\omega\rangle}$; on the sphere $\pi(g)v=v\circ g^{-1}$.

*Angular modes.* The rotations about $o$ act on $\mathcal H$; let $\mathcal H_M$ be the closed subspace of the modes $|m|\le M$. In the plane, $v\in\mathcal H_M$ means $v(\tau\cos\theta,\tau\sin\theta)=\sum_{|m|\le M}v_m(\tau)e^{im\theta}$; on the sphere, $\mathcal H_M$ is spanned by the spherical harmonics of order $|m|\le M$ about $o$. $P_M$ is the orthogonal projection onto $\mathcal H_M$; it commutes with the rotations about $o$. Let
$$F^{[M]}(x)=W(P_Me_x),\qquad\mathcal A_M=\text{the completed }\sigma\text{-algebra of }\{W(v):v\in\mathcal H_M\}.$$

*Measurability.* All counts below have the form "the largest $k$ such that there are $k$ arcs $\sigma_1,\dots,\sigma_k\subset\{h=u\}$ with some properties", for a random $h\in C^2(X)$. Parametrize arcs by injective elements of $C([0,1],X)$. The properties that we use (injective, $h\circ\sigma_i=u$, closed conditions on endpoints and position, pairwise non-overlapping) are Borel conditions on $(h,\sigma_1,\dots,\sigma_k)$ and on parameters such as centres of discs. So the sets $\{\text{count}\ge k\}$ are projections of Borel sets, that is, analytic, and hence universally measurable. All counts are measurable for the completed $\sigma$-algebras, jointly in the parameters.

*Regularity.* $F(x)$ and $\nabla F(x)$ are independent, $F(x)\sim N(0,1)$, $\nabla F(x)\sim N(0,\sigma^2I)$ with $\sigma^2=\frac12\int|\omega|^2d\rho\in[\frac{a^2}2,\frac{b^2}2]$, respectively $\sigma^2=\frac{n+1}{2n}$. So for all $u$ and $0<\lambda\le1$
$$\mathbb P(|F(x)-u|\le\lambda,\ |\nabla F(x)|\le\lambda)\le C\lambda^3 .\tag{0.2}$$
By Bulinskaya's lemma $u$ is almost surely a regular value, and $Z$ is a closed one-dimensional submanifold.

## 1. Facts about the field

**(1.1) Geodesics.** *Along a unit speed geodesic $\gamma$, $\tau\mapsto F(\gamma(\tau))$ is a stationary Gaussian process of variance 1 with spectral measure in $[-b,b]$ ($b=1$ on the sphere).* In the plane the spectral measure is a projection of $\rho$. On the sphere the covariance is $P_n(\cos\frac\tau n)=\sum_jc_j\cos\frac{(n-2j)\tau}n$ with $c_j\ge0$, $\sum c_j=1$.

**(1.2) Derivatives.** *For every $q$: $\mathbb E\sup_{B(x,1)}(|\nabla F|+|\nabla^2F|)^q\le C_q$.* In the plane $\partial^\alpha F(x)$ is Gaussian with variance at most $b^{2|\alpha|}$; use the Sobolev embedding $W^{2,2}\subset L^\infty$ on discs. On the sphere $\Delta F=-\frac{n+1}nF$, so interior elliptic estimates bound the left side by the moments of $\|F\|_{L^2(B(x,2))}$.

**(1.3) Length.** *For every $q$: $\|\mathcal H^1(Z\cap B(x,\rho))\|_{L^q}\le C_q\rho^2$ for $\rho\ge1$ (sphere: $\rho \leq \pi n$), uniformly in $u$. On the sphere moreover $\mathcal H^1(Z)\le2\pi n^2$ almost surely.*

*Proof.* By covering and Minkowski's inequality we may take $\rho=1$. Let $\gamma$ be a geodesic of length at most 4 and $g(\tau)=F(\gamma(\tau))$, $\tau\in[-2,2]$. By (1.1) $g$ extends to an entire function with $\mathbb E|g(\zeta)|^2\le e^{2b|\operatorname{Im}\zeta|}$. Let $S=\sup_{|\zeta|\le4}|g|$. As $|g|^2$ is subharmonic, $\mathbb ES^2\le C$. By Jensen's formula the number of zeros of $g-u$ in $[-2,2]$ is at most
$$\frac1{\log2}\log\frac{|u|+S}{|g(0)-u|}\le C\Bigl(1+\log_+S+\log_+\frac{\max(1,|u|)}{|g(0)-u|}\Bigr).$$
For $\lambda\ge1$ we have $\mathbb P(|g(0)-u|<e^{-\lambda}\max(1,|u|))\le Ce^{-\lambda}$: for $|u|\le2$ because the density is bounded, for $|u|>2$ because then $|g(0)|\ge|u|/2$, and $|u|e^{-u^2/8}$ is bounded. So all moments of the number of zeros are bounded, uniformly in $u$ and $\gamma$. By Crofton's formula, $\mathcal H^1(Z\cap B(x,1))$ is a constant times the integral of the number of zeros over the lines that meet $B(x,1)$, a set of lines of finite measure; on the sphere it is $\pi n$ times the mean over all great circles, and those that meet $B(x,1)$ have probability at most $\frac1n$. Now use Jensen's inequality for $\tau\mapsto\tau^q$. On a full great circle $f_n-u$ is a trigonometric polynomial of degree at most $n$, so it has at most $2n$ zeros, and Crofton's formula gives $\mathcal H^1(Z)\le\pi n\cdot2n$. $\square$

**(1.4) Truncation.** *There is $C_2=C_2(b)$ such that for $s\ge1$ and every integer $M\ge C_2s$: $\mathbb P\bigl(\|F-F^{[M]}\|_{C^1(B(o,5s))}>e^{-s}\bigr)\le Ce^{-s}$.*

*Proof.* Let $g=F-F^{[M]}$, so $\mathbb Eg(x)^2=\|(I-P_M)e_x\|^2$.
*Plane.* For $|\omega|=\tau$, $e^{i\langle x,\omega\rangle}=\sum_mi^mJ_m(\tau|x|)e^{im(\phi-\theta)}$ and $|J_m(\tau|x|)|\le\frac{(b|x|/2)^{|m|}}{|m|!}\le\bigl(\frac{eb|x|}{2|m|}\bigr)^{|m|}$. If $|x|\le6s$ and $|m|\ge3e^2bs$, this is at most $e^{-|m|}$. The derivative $\partial^\alpha g(x)$ is $W((I-P_M)(i\omega)^\alpha e_x)$, and since multiplication by $\omega^\alpha$ changes $m$ by at most $|\alpha|$, $\|(I-P_M)\omega^\alpha e_x\|\le b^{|\alpha|}\|(I-P_{M-|\alpha|})e_x\|$. So all derivatives of order at most 3 have variance at most $Ce^{-2(M-3)}$ on $B(o,6s)$, and the Sobolev embedding on unit discs gives $\mathbb E\|g\|^2_{C^1(B(o,5s))}\le Cs^2e^{-2M}$.
*Sphere.* With $\theta=d(o,x)/n$, $\mathbb Eg(x)^2=2\sum_{m>M}\frac{(n-m)!}{(n+m)!}P_n^m(\cos\theta)^2$. As $P_n^m(\cos\theta)=\pm(\sin\theta)^mP_n^{(m)}(\cos\theta)$ and $|P_n^{(m)}|\le P_n^{(m)}(1)=\frac{(n+m)!}{2^mm!(n-m)!}$ on $[-1,1]$, and $\frac{(n+m)!}{(n-m)!}=\prod_{k=1}^m(n(n+1)-k(k-1))\le(2n^2)^m$, each term is at most $\bigl(\frac{(\sqrt2n\theta/2)^m}{m!}\bigr)^2\le\bigl(\frac{e\,d(o,x)}m\bigr)^{2m}\le e^{-2m}$ if $m\ge e^2d(o,x)$. Moreover $\Delta g=-\frac{n+1}ng$, so elliptic estimates give $\mathbb E\|g\|^2_{C^1(B(o,5s))}\le C\int_{B(o,6s)}\mathbb Eg^2\le Cs^2e^{-2M}$.
In both cases Chebyshev's inequality gives the claim if $C_2$ is large. (If $M\ge n$ on the sphere, then $g=0$.) $\square$

## 2. Concentration of averages over discs

If $G$ is a square integrable functional of the field, $G=G[F]$, we write $G[F\circ g]$ for the same functional of the field $F\circ g$. If $G$ is measurable with respect to $\mathcal A_M$, then $G[F\circ g]$ is a functional of the modes $|m|\le M$ about the point $go$.

**Lemma 2.1.** *Let $\mu$ be a probability measure on the group of isometries, and let*
$$T_\mu=\int\pi(g)P_M\pi(g)^{-1}\,d\mu(g).$$
*If $G\in L^2$ is $\mathcal A_M$-measurable, then $\operatorname{Var}\int G[F\circ g]\,d\mu(g)\le\|T_\mu\|\operatorname{Var}G$.*

*Proof.* Let $G=\mathbb EG+\sum_{k\ge1}I_k(\Phi_k)$ be the chaos expansion, with symmetric kernels $\Phi_k\in\mathcal H^{\otimes k}$ and $\operatorname{Var}G=\sum_kk!\|\Phi_k\|^2$. As $G$ is $\mathcal A_M$-measurable, $\Phi_k\in\mathcal H_M^{\otimes k}$, so $\Phi_k=(P_M\otimes I)\Phi_k$ in $\mathcal H\otimes\mathcal H^{\otimes(k-1)}$. Moreover $G[F\circ g]=\mathbb EG+\sum_kI_k(\pi(g)^{\otimes k}\Phi_k)$. So it is enough to show, for $U(g)=\pi(g)\otimes\pi(g)^{\otimes(k-1)}$, that
$$\Bigl\|\int U(g)\Phi_k\,d\mu(g)\Bigr\|^2\le\|T_\mu\|\,\|\Phi_k\|^2 .$$
Let $\Psi\in\mathcal H^{\otimes k}$ be a unit vector. Then
$$\Bigl\langle\int U(g)\Phi_kd\mu,\Psi\Bigr\rangle=\int\bigl\langle\Phi_k,(P_M\otimes I)U(g)^{-1}\Psi\bigr\rangle d\mu\le\|\Phi_k\|\Bigl(\int\|(P_M\otimes I)U(g)^{-1}\Psi\|^2d\mu\Bigr)^{1/2}.$$
Since $I\otimes\pi(g^{-1})^{\otimes(k-1)}$ is an isometry that commutes with $P_M\pi(g)^{-1}\otimes I$, we have $\|(P_M\otimes I)U(g)^{-1}\Psi\|^2=\|(P_M\pi(g)^{-1}\otimes I)\Psi\|^2=\langle(\pi(g)P_M\pi(g)^{-1}\otimes I)\Psi,\Psi\rangle$. The integral of this is $\langle(T_\mu\otimes I)\Psi,\Psi\rangle\le\|T_\mu\|$. $\square$

**Lemma 2.2.** *Let $\mu_\ell$ be the law of $g_z$ for $z$ uniformly distributed in $B(o,\ell)$; on the sphere let $\ell\le\frac n{20}$. Then $\|T_{\mu_\ell}\|\le C_3\frac M\ell$ for all integers $M\ge1$. Hence, for $\mathcal A_M$-measurable $G\in L^2$,*
$$\operatorname{Var}\Bigl(\frac1{|B(o,\ell)|}\int_{B(o,\ell)}G[F\circ g_z]\,dz\Bigr)\le C_3\frac M\ell\operatorname{Var}G .\tag{2.1}$$

(The point is that the bound does not depend on the complexity of $G$. Between two *fixed* discs of radius $r$ at distance $Kr$ there is no useful decorrelation when $r$ is large: the wave packets that run from one disc to the other are common to both. Only the average over the position helps.)

*Proof in the plane.* All operators act separately on the circles $|\omega|=\tau$, $\tau\in[a,b]$. On such a circle $P_M$ has the kernel $D_M(\theta-\theta')=\sum_{|m|\le M}e^{im(\theta-\theta')}$ with respect to $\frac{d\theta'}{2\pi}$, so $T_{\mu_\ell}$ has the kernel $\hat w(\tau e^{i\theta}-\tau e^{i\theta'})D_M(\theta-\theta')$, where $\hat w(\xi)=\frac1{\pi\ell^2}\int_{B(0,\ell)}e^{i\langle z,\xi\rangle}dz=\frac{2J_1(\ell|\xi|)}{\ell|\xi|}$. As $|\hat w(\xi)|\le\min(1,C(\ell|\xi|)^{-3/2})$, $|D_M|\le2M+1$ and $|e^{i\theta}-e^{i\theta'}|\ge\frac2\pi|\theta-\theta'|$ for $|\theta-\theta'|\le\pi$, Schur's test gives $\|T_{\mu_\ell}\|\le(2M+1)\int_{-\pi}^\pi\min(1,C(\ell\tau|\theta|)^{-3/2})d\theta\le\frac{CM}{a\ell}$. $\square$

*Proof on the sphere.* We need two facts on a spherical harmonic $h(\theta)e^{im\phi}$ of degree $n$ and order $m$ about $o$ ($\theta=d(o,x)/n$ is the colatitude). Let $y=\sqrt{\sin\theta}\,h$, which we may take real.

(a) *If $|m|\le M$, $M\ge1$ and $\frac{9M}n\le\frac\pi2$, then $\int_0^{9M/n}y^2d\theta\ge c\frac Mn\int_0^\pi y^2d\theta$.*
(b) *$\int_0^\varsigma y^2d\theta\le C\varsigma\int_0^\pi y^2d\theta$ for all $m$ and $0<\varsigma\le\frac\pi4$.*

*From (a), (b) to the lemma.* We have $\|T_{\mu_\ell}\|\le1$, so let $M\le\ell$. Let $v\in\mathcal H$ and let $\|\cdot\|$ be the norm of $L^2(X)$. Different angular modes are orthogonal on every disc about $o$. So (a), applied to $v\circ g$, gives
$$\|P_M\pi(g)^{-1}v\|^2=\|P_M(v\circ g)\|^2\le C\frac nM\int_{B(o,9M)}|v\circ g|^2=C\frac nM\int_{B(go,9M)}|v|^2 .$$
We integrate over $\mu_\ell$, that is, over $z=go\in B(o,\ell)$, and use (b) with $\varsigma=\frac{\ell+9M}n\le\frac{10\ell}n\le\frac12$:
$$\langle T_{\mu_\ell}v,v\rangle\le C\frac nM\cdot\frac{|B(o,9M)|}{|B(o,\ell)|}\int_{B(o,\ell+9M)}|v|^2\le C\frac nM\cdot\frac{M^2}{\ell^2}\cdot\frac\ell n\|v\|^2=C\frac M\ell\|v\|^2 .$$

*Proof of (a) and (b).* Let $\nu=n+\frac12$ and $\mu^2=m^2-\frac14$. The associated Legendre equation gives
$$y''+qy=0,\qquad q(\theta)=\nu^2-\frac{\mu^2}{\sin^2\theta} .$$
Let $E=y'^2+qy^2$, so $E'=q'y^2$, and where $q>0$, $(E/q)'=-q'y'^2/q^2$. Put $E_*=E(\frac\pi2)$. By the symmetry $\theta\mapsto\pi-\theta$, $\int_0^\pi y^2=2\int_0^{\pi/2}y^2$.

*Case $m\ne0$.* Then $\mu^2>0$ and $q'=2\mu^2\cos\theta/\sin^3\theta\ge0$ on $(0,\frac\pi2]$. A computation gives
$$(\sin\theta\,E)'=\cos\theta\Bigl[y'^2+\nu^2y^2+\frac{\mu^2}{\sin^2\theta}y^2\Bigr]\qquad(0<\theta<\tfrac\pi2),\tag{2.2}$$
and $\sin\theta\,E\to0$ as $\theta\to0$, since $y=O(\theta^{|m|+1/2})$. Let $I(\varsigma)=\int_0^\varsigma(y'^2+\nu^2y^2)\cos\theta\,d\theta$. By (2.2)
$$I(\varsigma)\le\sin\varsigma\,E(\varsigma)\le\sin\varsigma\,(y'^2+\nu^2y^2)(\varsigma)=\tan\varsigma\,I'(\varsigma),\tag{2.3}$$
so $I(\varsigma)/\sin\varsigma$ is nondecreasing on $(0,\frac\pi2)$, and $I(\varsigma)\le\sin\varsigma\,I(\frac\pi2)$.

(b): Integration by parts gives $\int_0^{\pi/2}y'^2\cos\theta\,d\theta=\frac12y(\frac\pi2)^2-\frac12\int_0^{\pi/2}y^2\cos\theta\,d\theta+\int_0^{\pi/2}qy^2\cos\theta\,d\theta$. By the addition theorem $|Y|^2\le\frac{2n+1}{4\pi}$ for a normalized spherical harmonic $Y$ on $\mathbb S^2$, that is, $y(\frac\pi2)^2\le\nu\int_0^\pi y^2$. As $q\le\nu^2$, we get $I(\frac\pi2)\le C\nu^2\int_0^\pi y^2$. So $\int_0^\varsigma y^2\le\frac{I(\varsigma)}{\nu^2\cos\varsigma}\le C\varsigma\int_0^\pi y^2$ for $\varsigma\le\frac\pi4$.

(a): Let $\theta_1=\frac{\pi M}\nu$. For $\theta_1\le\theta\le\frac\pi2$ we have $\sin\theta\ge\frac2\pi\theta\ge\frac{2M}\nu$, so $\frac34\nu^2\le q\le\nu^2$. As $E$ is nondecreasing and $E/q$ nonincreasing on $[\theta_1,\frac\pi2]$, $\frac34E_*\le E\le E_*$ there. Let $J=[\theta_1,\theta_1+\frac{5M}\nu]$. As $\int_Jy'^2=[yy']_J+\int_Jqy^2$ and $|yy'|\le\frac E{2\sqrt q}\le\frac{E_*}{\sqrt3\,\nu}$,
$$2\int_Jqy^2=\int_JE-[yy']_J\ge\Bigl(\frac34\cdot5M-\frac2{\sqrt3}\Bigr)\frac{E_*}\nu\ge\frac{2M E_*}\nu,\qquad\text{so}\quad\int_Jy^2\ge\frac{ME_*}{\nu^3}.$$
On the other hand $y^2\le\frac Eq\le\frac{4E_*}{3\nu^2}$ on $[\theta_1,\frac\pi2]$, and $\nu^2\cos\theta_1\int_0^{\theta_1}y^2\le I(\theta_1)\le E(\theta_1)\le E_*$ by (2.3), where $\theta_1\le1$. So $\int_0^\pi y^2\le CE_*/\nu^2$. As $\theta_1+\frac{5M}\nu\le\frac{9M}n$, (a) follows.

*Case $m=0$.* Now $q=\nu^2+\frac1{4\sin^2\theta}$ is decreasing on $(0,\frac\pi2]$, so $E$ is nonincreasing and $E/q$ nondecreasing there. Hence $y^2\le\frac Eq\le\frac{E_*}{\nu^2}$ and $E\ge E_*$ on $(0,\frac\pi2]$, and for $\theta\ge\frac1\nu$, $q\le1.7\nu^2$ and $|yy'|\le\frac E{2\sqrt q}\le\frac{\sqrt q\,E_*}{2\nu^2}\le\frac{0.7E_*}\nu$. On $J=[\frac1\nu,\frac{1+5M}\nu]$ this gives $2\int_Jqy^2\ge\frac{5M-1.4}\nu E_*$, so $\int_Jy^2\ge\frac{cME_*}{\nu^3}$, while $\int_0^\pi y^2\le\frac{\pi E_*}{\nu^2}$; this is (a). The same with an interval $J\subset[\frac1\nu,\frac\pi2]$ of length at least 1 gives $\int_0^\pi y^2\ge\frac{cE_*}{\nu^2}$, and with $y^2\le\frac{E_*}{\nu^2}$ we get (b). $\square$

## 3. Arcs and their densities

An *arc* is a subset of $Z$ homeomorphic to $[0,1]$. For $s>0$ an *$s$-arc* is an arc $\sigma$ with endpoints $x$ (the *start*) and $y$ such that $d(x,y)=s$ and $\sigma\subset\bar B(x,s)$. For $D\subset X$ let $N_s(D)$ be the maximal number of pairwise non-overlapping $s$-arcs with start in $D$, and let $M_s(x)=N_s(\bar B(x,s))$, $M_s=M_s(o)$; in the plane this is the $M_s$ of Theorem 2. An $s$-arc has length at least $s$, so $N_s(D)$ is finite for bounded $D$ and the maximum is attained.

*Subdivision.* Let $\sigma$ be an arc with start $x$ that contains a point at distance at least $s$ from $x$. Put $x_0=x$, and let $x_{i+1}$ be the first point after $x_i$ on $\sigma$ with $d(x_i,x_{i+1})=s$, as long as there is one. The pieces from $x_i$ to $x_{i+1}$ are $s$-arcs with start $x_i$, and the last part of $\sigma$, after the last point $x_m$, stays in $B(x_m,s)$.

If $\sigma$ is a $Ks$-arc with an integer $K\ge1$ and endpoints $x,y$, then the number $m$ of pieces satisfies $m\ge K$. (Indeed $Ks=d(x,y)\le ms+d(x_m,y)<(m+1)s$.) Pieces of non-overlapping arcs do not overlap. This gives the following properties.

- (3.1) $N_s(D)\le\sum_iN_s(D_i)$ if $D\subset\bigcup_iD_i$. If the sets $D_i$ have mutual distances larger than $2s$, then $N_s(\bigcup D_i)=\sum_iN_s(D_i)$, because $s$-arcs with start in $D_i$ lie in $D_i^{+s}$.
- (3.2) $s\,N_s(D)\le\mathcal H^1(Z\cap D^{+s})$. An arc whose endpoints have distance at least $s$ contains an $s$-arc with the same start; so $N_s(D)\le N_{s'}(D)$ for $s'\le s$.
- (3.3) $K\,N_{Ks}(D)\le N_s(D^{+Ks})$ for integers $K\ge1$.
- (3.4) For every family of $N$ pairwise non-overlapping $s$-arcs with start in $D$, $N\le s^{-2}\int_{D^{+s}}M_s(w)\,dw$. (Count, for each $w$, the arcs with start in $\bar B(w,s)$; every start lies in $\bar B(w,s)$ for a set of $w$ of area at least $s^2$.)

*Density.* On the sphere let $\lambda_s=\frac{\mathbb EN_s(X)}{|X|}$. In the plane let $Q_T=[0,T)^2$. By (3.1) and stationarity $\mathbb EN_s(Q_{jT})\le j^2\,\mathbb EN_s(Q_T)$, and $N_s(Q_T)$ is nondecreasing in $T$, so the limit $\lambda_s=\lim_{T\to\infty}T^{-2}\mathbb EN_s(Q_T)$ exists, and it does not change if $Q_T$ is replaced by $Q_T^{+\rho}$ with a fixed $\rho$. Let
$$\Lambda_s=s\lambda_s,\qquad A_s=\frac{\|M_s\|_{L^2}}s .$$

**Lemma 3.1.** *For $s\ge1$ (sphere: $Ks\le n/10$) and integers $K\ge1$:*
(a) $\Lambda_{Ks}\le\Lambda_s$;
(b) $c\,\mathbb EM_s\le s\Lambda_s\le\mathbb EM_s$;
(c) *for $1\le j\le10$, $\mathbb EN_s(\bar B(o,js))\le Cs\Lambda_s$ and $\|N_s(\bar B(o,js))\|_{L^2}\le CsA_s$;*
(d) $A_{Ks}\le CA_s$; (e) $\Lambda_s\le A_s\le C$.

*Proof.* (a) Take expectations in (3.3) with $D=X$, or with $D=Q_T$, and divide by the area: $K\lambda_{Ks}\le\lambda_s$. (b) The upper bound is (3.4) with $D=X$ or $D=Q_T$. For the lower bound take points $x_i$ with mutual distances larger than $4s$. The sphere contains at least $\frac{|X|}{16\pi s^2}$ of them (the discs $\bar{B}(x_i,4s)$ of a maximal set cover $X$), and the plane has such a set of density $\frac1{25s^2}$. By (3.1) $N_s(\bigcup\bar B(x_i,s))=\sum_iM_s(x_i)$. (c) Cover $\bar B(o,js)$ by $C$ discs of radius $s$ and use (3.1), invariance and (b). (d) By (3.3) $K M_{Ks}\le N_s(\bar B(o,2Ks))$; cover this disc by $CK^2$ discs of radius $s$. (e) $s \Lambda_s\le\mathbb EM_s\le\|M_s\|_2$, and $\|M_s\|_2\le Cs$ by (3.2) and (1.3). $\square$

## 4. Counts at scale $s$ depend only on the modes $|m|\le Cs$

For $\epsilon\in[0,\frac12]$, $s\ge1$, a closed interval $S\subset\mathbb R/\pi\mathbb Z$ and $h\in C^2(X)$ we define two counts of arcs near $o$.

- $\hat M_{s,\epsilon}[h]$: the supremum of the cardinalities of families of pairwise non-overlapping arcs $\sigma\subset\{h=u\}$ with endpoints $x,y$ such that $d(o,x)\le(1+\epsilon)s$, $d(x,y)\ge(1-\epsilon)s$, $\sigma\subset\bar B(x,(1+\epsilon)s)$.
- $G_{s,\epsilon,S}[h]$: the same for arcs with $d(o,x)\le(1+\epsilon)s$, $|d(x,y)-s|\le\epsilon s$, $\sigma\subset[x,y]^{+\epsilon s}$ and $\vartheta_o(x,y)\in S$. We call such arcs *$\epsilon$-straight at scale $s$ with direction in $S$*.

Both increase with $\epsilon$ and $S$. Moreover $M_s=\hat M_{s,0}[F]$, $G_{s,\epsilon,S}\le\hat M_{s,2\epsilon}$, and for $\epsilon\le\frac12$, by (3.2),
$$\hat M_{s,\epsilon}[F]\le N_{s/2}(\bar B(o,2s)),\qquad\hat M_{s,\epsilon}[F]\le\tfrac2s\,\mathcal H^1(Z\cap B(o,4s)).\tag{4.1}$$
Let $S^{+\epsilon}$ be the closed $\epsilon$-neighbourhood of $S$.

**Lemma 4.1.** *Let $0<\epsilon\le\frac1{20}$. There is $s_0(\epsilon)$ such that for $s\ge s_0(\epsilon)$ (sphere: also $s\le\kappa_0n$) and $M=\lceil C_2s\rceil$ there is an event $\Omega_s$ with $\mathbb P(\Omega_s^c)\le Cs^{-20}$ on which, for all $S$,*
$$G_{s,\epsilon,S}[F]\le G_{s,2\epsilon,S^{+\epsilon}}[F^{[M]}]\le G_{s,3\epsilon,S^{+2\epsilon}}[F]\le s^3,\qquad M_s\le\hat M_{s,\epsilon}[F^{[M]}]\le\hat M_{s,2\epsilon}[F]\le s^3 .$$

*Proof.* Let $\beta=s^{-25}$, and let $\Omega_s$ be the event that

1. $|\nabla F|+|\nabla^2F|\le s$ on $B(o,6s)$;
2. there is no $x\in B(o,5s)$ with $|F(x)-u|\le\beta$ and $|\nabla F(x)|\le\beta$;
3. $\|F-F^{[M]}\|_{C^1(B(o,5s))}\le e^{-s}$;
4. $\mathcal H^1(Z\cap B(o,4s))\le s^3$.

*Probability.* 1., 3., 4. fail with probability at most $Cs^{-20}$ by (1.2), (1.4), (1.3) with a large moment. Suppose that 1. holds and 2. fails at $x$. For $d(x,y)\le\beta$ we get $|\nabla F(y)|\le\beta+s\beta\le2s\beta$ and $|F(y)-u|\le2s\beta$. So the set of $y\in B(o,6s)$ with $|F(y)-u|\le2s\beta$ and $|\nabla F(y)|\le2s\beta$ has area at least $\beta^2$. By (0.2) its mean area is at most $Cs^2(s\beta)^3$. So the probability is at most $Cs^5\beta=Cs^{-20}$.

*A homeomorphism between the level sets.* On $\Omega_s$ let $g=F^{[M]}-F$ and $h_\tau=F+\tau g$, $0\le\tau\le1$. If $x\in B(o,5s)$ and $h_\tau(x)=u$, then $|F(x)-u|\le e^{-s}\le\beta$, so $|\nabla F(x)|>\beta$ by 2., and $|\nabla h_\tau(x)|\ge\beta-e^{-s}\ge\frac\beta2$, for large $s$. Consider the flow
$$\dot x=-\,g(x)\,\frac{\nabla h_\tau(x)}{|\nabla h_\tau(x)|^2} .$$
Along it $\frac d{d\tau}h_\tau(x(\tau))=0$. So a trajectory that starts on $\{h_0=u\}\cap B(o,4s)$ stays on $\{h_\tau=u\}$, where the field is smooth and has length at most $\epsilon_s:=2s^{25}e^{-s}$; it exists for $0\le\tau\le1$ and moves by at most $\epsilon_s$. The time one map $\phi$ from $\{F=u\}\cap B(o,4s)$ into $\{F^{[M]}=u\}$ is continuous and injective, and $d(\phi(x),x)\le\epsilon_s$. The reversed flow gives in the same way an injective continuous map from $\{F^{[M]}=u\}\cap B(o,4s)$ into $\{F=u\}$. Such maps take arcs to arcs and non-overlapping arcs to non-overlapping arcs.

*Comparison.* All arcs in the definitions lie in $B(o,4s)$. Let $s_0(\epsilon)$ be so large that $\epsilon_s\le\frac{\epsilon}{100}$ for $s\ge s_0(\epsilon)$. If the endpoints $x,y$ are moved by at most $\epsilon_s$, distances change by at most $2\epsilon_s$, the segments $[x,y]$ change by at most $2\epsilon_s$ in the Hausdorff distance, and the direction $\vartheta_o(x,y)$, for $d(x,y)\ge\frac s2$, changes by at most $\epsilon$. So $\phi$ maps arcs that are admissible for $(\epsilon,S)$ to arcs that are admissible for $(2\epsilon,S^{+\epsilon})$, and the reversed map takes these to arcs admissible for $(3\epsilon,S^{+2\epsilon})$. This gives the inequalities; the bound $s^3$ follows from (4.1) and 4. $\square$

**Corollary 4.2.** *In the situation of Lemma 4.1 let*
$$\tilde G_S=\min\bigl(G_{s,2\epsilon,S^{+\epsilon}}[F^{[M]}],s^3\bigr),\qquad\tilde M_s=\min\bigl(\hat M_{s,\epsilon}[F^{[M]}],s^3\bigr),\qquad\mathcal E_s=\mathbf 1_{\Omega_s^c}\tfrac2s\mathcal H^1(Z\cap B(o,4s)).$$
*$\tilde G_S$ and $\tilde M_s$ are $\mathcal A_M$-measurable, $\|\mathcal E_s\|_{L^2}\le Cs^{-4}$, and*
$$G_{s,\epsilon,S}[F]\le\tilde G_S+\mathcal E_s,\qquad M_s\le\tilde M_s+\mathcal E_s,$$
$$\mathbb E\tilde G_S\le\mathbb EG_{s,3\epsilon,S^{+2\epsilon}}[F]+Cs^{-4},\qquad\mathbb E\tilde M_s\le Cs\Lambda_{s/2}+Cs^{-4},$$
$$\|\tilde G_S\|_{L^2}+\|\tilde M_s\|_{L^2}\le CsA_{s/2}+Cs^{-4} .$$

*Proof.* On $\Omega_s$ use Lemma 4.1. On $\Omega_s^c$ the left sides of the first line are at most $\mathcal E_s$ by (4.1), and $\tilde G_S,\tilde M_s\le s^3$, where $\|s^3\mathbf 1_{\Omega_s^c}\|_{L^2}\le Cs^{-7}$. By Hölder's inequality and (1.3) $\|\mathcal E_s\|_{L^2}\le\frac2s\|\mathcal H^1(Z\cap B(o,4s))\|_{L^4}\mathbb P(\Omega_s^c)^{1/4}\le Cs\cdot s^{-5}$. For the last bounds use (4.1) and Lemma 3.1(c) with $s/2$ in place of $s$. $\square$

## 5. The first recursion

**Lemma 5.1.** *There is $r_1$ such that for even integers $K\ge2$ and $r\ge r_1$ (sphere: $Kr\le\kappa_0n$)*
$$A_{Kr}\le C_4\bigl(\Lambda_r+K^{-1/2}A_r+r^{-4}\bigr).$$

*Proof.* Let $s=2r$, $k=K/2$, $\ell=(2k+1)s$. By (3.3) and (3.4)
$$k\,M_{ks}\le N_s(\bar B(o,2ks))\le s^{-2}\int_{B(o,\ell)}M_s(w)\,dw .$$
As $M_s(w)=M_s[F\circ g_w]$, Corollary 4.2 (with $\epsilon=\frac1{20}$) gives $M_s(w)\le\tilde M_s[F\circ g_w]+\mathcal E_s[F\circ g_w]$. By (2.1), with $\frac M\ell\le\frac Ck$, the $L^2$ norm of the average of $\tilde M_s[F\circ g_w]$ over $w\in B(o,\ell)$ is at most $\mathbb E\tilde M_s+Ck^{-1/2}\|\tilde M_s\|_{L^2}$. Hence
$$k\|M_{ks}\|_{L^2}\le\frac{\pi\ell^2}{s^2}\Bigl(\mathbb E\tilde M_s+Ck^{-1/2}\|\tilde M_s\|_{L^2}+Cs^{-4}\Bigr)\le Ck^2\bigl(s\Lambda_r+k^{-1/2}sA_r+s^{-4}\bigr),$$
and we divide by $k\cdot ks$. $\square$

## 6. The second recursion: isotropy against straightness

**Lemma 6.1 (crossing).** *Let $\sigma_1,\sigma_2\subset\mathbb R^2$ be arcs with endpoints $p_i,q_i$ and $\sigma_i\subset[p_i,q_i]^{+\varsigma}$. Let the sine of the angle between the lines $p_1q_1$ and $p_2q_2$ be at least $\varkappa>0$, let $\rho_0>0$ and $\rho_2=4(\rho_0+\varsigma)/\varkappa$. Suppose that there are $\bar w_i\in[p_i,q_i]$ with $|\bar w_i|\le\rho_0+\varsigma$ and $|\bar w_i-p_i|,|\bar w_i-q_i|\ge3\rho_2$. Then $\sigma_1$ and $\sigma_2$ have a common point that is an endpoint of neither.*

*Proof.* Both lines have distance at most $\rho_0+\varsigma$ from $0$, so they meet at a point $c$ with $|c|\le\frac{2(\rho_0+\varsigma)}\varkappa=\frac{\rho_2}2$, and $|\bar w_i-c|\le\rho_2$. Let $e_i$ be the unit vector from $p_i$ to $q_i$, use the coordinates $c+\xi_1e_1+\xi_2e_2$, and let $\Pi=\{|\xi_1|,|\xi_2|\le\rho_2\}$. Then $\xi_1(p_1)\le-2\rho_2$ and $\xi_1(q_1)\ge2\rho_2$. A point of $\sigma_1$ has distance at least $\varkappa|\xi_2|$ and at most $\varsigma$ from the line $p_1q_1$, so $|\xi_2|\le\varsigma/\varkappa<\rho_2$ on $\sigma_1$. Hence a part of $\sigma_1$ connects, inside $\Pi$, the sides $\xi_1=-\rho_2$ and $\xi_1=\rho_2$. In the same way a part of $\sigma_2$ connects the two other sides inside $\Pi$. Two such curves in a parallelogram meet. The endpoints of $\sigma_1$ and $\sigma_2$ are not in $\Pi$. $\square$

**Proposition 6.2.** *For every $\eta\in(0,1)$ and $K_0\ge1$ there are an even integer $K\ge K_0$, $\delta\in(0,\frac1{16}]$ and $C_\eta$ (sphere: and $\kappa_0>0$) such that for all $r\ge1$ (sphere: $Kr\le\kappa_0n$)*
$$\Lambda_{Kr}\le(1-\delta)\Lambda_r\qquad\text{or}\qquad\Lambda_r\le\eta A_r+C_\eta r^{-4} .$$

*Proof.* *Parameters.* They are chosen in this order: an even integer $p$ and an integer $L$ (at the end of the proof, $p$ depends only on $a,b$, and $L$ on $p,\eta$); then
$$L'=300pL,\qquad m_0=8L',\qquad\epsilon=\frac1{10^4p},\qquad\epsilon_0=\frac\epsilon{100m_0};$$
then $\delta\le\frac1{16}$ and a multiple $K\ge K_0$ of $2m_0$, and on the sphere $\kappa_0$, such that
$$2\sqrt{\sqrt\delta+\tfrac3K+C\kappa_0^2}+\tfrac3K\le\epsilon_0,\qquad\tfrac K{m_0}\ge s_0(\epsilon),\qquad C\kappa_0\le\epsilon .\tag{6.1}$$
Let $s=Kr$ and $t=\frac s{m_0}=\frac K{m_0}r$. So $\frac t{2r}$ is an integer, $t\ge s_0(\epsilon)$, and $\epsilon_0s=\frac{\epsilon t}{100}$. Assume that
$$\Lambda_s>(1-\delta)\Lambda_r .$$
Let $D=X$ on the sphere and $D=Q_T$ in the plane, and choose a family $\mathcal F$ of $N_s(D)$ pairwise non-overlapping $s$-arcs with start in $D$.

**Step 1. Most arcs are almost straight.** For $\sigma\in\mathcal F$ let $m(\sigma)\ge K$ be the number of $r$-arcs in its subdivision. All these $r$-arcs together do not overlap and start in $D^{+s}$, so $\sum_{\sigma\in\mathcal F}m(\sigma)\le N_r(D^{+s})$. Call $\sigma$ *good* if $m(\sigma)\le(1+\sqrt\delta)K$, and let $\mathcal F_g$ be the set of good arcs. Then $K|\mathcal F|+\sqrt\delta K|\mathcal F\setminus\mathcal F_g|\le N_r(D^{+s})$, that is,
$$|\mathcal F_g|\ge N_s(D)-\frac{N_r(D^{+s})-KN_s(D)}{\sqrt\delta\,K} .\tag{6.2}$$
The mean of the right side, divided by $|D|$ (in the plane in the limit $T\to\infty$), is
$$\lambda_s-\frac{\lambda_r-K\lambda_s}{\sqrt\delta\,K}=\frac1s\Bigl(\Lambda_s-\frac{\Lambda_r-\Lambda_s}{\sqrt\delta}\Bigr)\ge\frac{1-\delta-\sqrt\delta}s\Lambda_r\ge\frac{\Lambda_r}{2s} .\tag{6.3}$$

*Claim 1. Let $\sigma$ be a good arc with start $x$ and other endpoint $y$. Then $\sigma\subset[x,y]^{+\epsilon_0s}$, and if $q$ comes before $q'$ on $\sigma$, then $d(x,q')\ge d(x,q)-\epsilon_0s$.*
Let $x=x_0,\dots,x_m$ be the points of the subdivision, and $\eta_1=\sqrt\delta+\frac1K$, so $(m+1)r\le(1+\eta_1)s$. We have $d(x,x_i)\le ir$ and $d(x_i,y)\le(m+1-i)r$, so $d(x,x_i)+d(x_i,y)\le(1+\eta_1)d(x,y)$. In the plane, $x_i$ lies in an ellipse with foci $x,y$, hence within $\sqrt{\eta_1}\,s$ of $[x,y]$. On the sphere we use the chart $\Psi_x$; there the same holds with $\eta_1+C\kappa_0^2$ in place of $\eta_1$, so $x_i$ is within $2\sqrt{\eta_1+C\kappa_0^2}\,s$ of $[x,y]$. Every point of $\sigma$ has distance at most $r=\frac sK$ from some $x_i$. This is the first claim. For $i\le j$ we have $d(x,x_j)\ge s-(m+1-j)r\ge jr-\eta_1s\ge d(x,x_i)-\eta_1s$, and with errors $r$ for $q$ and $q'$ we get the second claim, as $\eta_1+\frac2K\le\epsilon_0$.

**Step 2. Inner pieces at scale $t$.** Subdivide a good arc $\sigma$ from $x$ to $y$ into $t$-arcs, with points $x=y_0,y_1,\dots,y_{m'}$, and let $D_j=d(x,y_j)$. Then $D_0=0$, $|D_{j+1}-D_j|\le t$ and $D_{m'}\ge s-t$. We call the piece from $y_j$ to $y_{j+1}$ *inner* if $L't\le D_j\le s-L't$. Let $j_1$ be the last index with $D_{j_1}<L't$ and $j_2$ the first index after $j_1$ with $D_{j_2}>s-L't$. The pieces that start at $y_j$ with $j_1<j<j_2$ are inner, and $s-(2L'+1)t\le D_{j_2}-D_{j_1+1}\le(j_2-j_1-1)t$. So $\sigma$ has at least $m_0-2L'-1\ge\frac{m_0}2$ inner pieces. Let $\mathcal T$ be the set of all inner pieces of all good arcs. Then
$$|\mathcal T|\ge\tfrac{m_0}2|\mathcal F_g| .\tag{6.4}$$

*Claim 2. Let $\tau\in\mathcal T$ be the piece of $\sigma$ from $y_j$ to $y_{j+1}$, and $d(z,y_j)\le Lt$. Then $\tau$ is $\epsilon$-straight at scale $t$, that is, $\tau\subset[y_j,y_{j+1}]^{+\epsilon t}$, and $\vartheta_z(y_j,y_{j+1})$ differs from $\vartheta_z(x,y)$ by at most $\epsilon$.*
We work in the chart $\Psi_z$ and suppress it in the notation. Let $\varsigma=2\epsilon_0s=\frac{\epsilon t}{50}$. In the chart $\sigma$ lies in the $\varsigma$-neighbourhood of the segment $I=[x,y]$, and distances between points of $\sigma$ in the chart and in $X$ differ by at most $C\kappa_0^2s\le\varsigma$. Let $\xi(q)$ be the coordinate of the orthogonal projection of $q$ to the line of $I$, measured from $x$ towards $y$. Then $|\xi(q)-d(x,q)|\le3\varsigma$ for $q\in\sigma$. So Claim 1 gives $\xi(y_j)-7\varsigma\le\xi(q)\le\xi(y_{j+1})+7\varsigma$ for $q\in\tau$. The points $y_j,y_{j+1}$ have distance at least $\frac t2$ in the chart and at most $\varsigma$ from $I$, so $|\xi(y_{j+1})-\xi(y_j)|\ge\frac t2-2\varsigma>7\varsigma$, and therefore $\xi(y_j)<\xi(y_{j+1})$. It follows that $\tau$ lies in the $9\varsigma$-neighbourhood of $[y_j,y_{j+1}]$ in the chart, and in the $18\varsigma$-neighbourhood in $X$; $18\varsigma<\epsilon t$. The sine of the angle between $[y_j,y_{j+1}]$ and $I$ is at most $\frac{2\varsigma}{t/2}<\frac\epsilon2$.

**Step 3. Pieces near a point are almost parallel.** For $z\in X$ let $\mathcal T_z$ be the set of all $\tau\in\mathcal T$ with start in $B(z,Lt)$. We write $\vartheta_z(\tau)$ for the direction of its endpoints.

*Claim 3. For $\tau_1,\tau_2\in\mathcal T_z$ the distance of $\vartheta_z(\tau_1)$ and $\vartheta_z(\tau_2)$ is at most $\frac\pi{4p}$.*
Suppose not, and let $\tau_i$ be a piece of $\sigma_i\in\mathcal F_g$ with endpoints $x^{(i)},y^{(i)}$. By Claim 2 the directions $\vartheta_z(x^{(i)},y^{(i)})$, $i=1,2$, have distance at least $\frac\pi{4p}-2\epsilon\ge\frac\pi{5p}$. So $\sigma_1\ne\sigma_2$, and the sine of the angle is at least $\varkappa=\frac2{5p}$. We apply Lemma 6.1 in the chart $\Psi_z$ with $\varsigma=2\epsilon_0s\le Lt$ and $\rho_0=2Lt$, so $\rho_2\le30pLt$. Let $\bar w_i$ be the point of the segment $[x^{(i)},y^{(i)}]$ that is nearest to the start of $\tau_i$; so $|\bar w_i|\le\rho_0+\varsigma$. As $\tau_i$ is inner, its start has distance at least $L't$ from $x^{(i)}$ and from $y^{(i)}$. So $\bar w_i$ has distance at least $\frac{L't}2-\varsigma\ge90pLt\ge3\rho_2$ from both endpoints. By the lemma $\sigma_1$ and $\sigma_2$ have a common point that is not an endpoint. But they do not overlap, a contradiction.

**Step 4. Counting by directions.** For $1\le i\le4p$ let $S_i\subset\mathbb R/\pi\mathbb Z$ be the closed interval of half-length $\frac\pi{2p}$ about $\frac{\pi i}{4p}$. By Claim 3 for every $z$ there is an $i$ with $\vartheta_z(\tau)\in S_i$ for all $\tau\in\mathcal T_z$. Let $\ell=(L+1)t$, and let $G_i^{(z)}(w)$ be the maximal number of pairwise non-overlapping arcs of $Z$ that are $\epsilon$-straight at scale $t$, have their start in $\bar B(w,t)$, and have a direction $\vartheta_z\in S_i$. Counting as in (3.4) we get
$$t^2\,|\mathcal T_z|\le\max_{1\le i\le4p}\int_{B(z,\ell)}G_i^{(z)}(w)\,dw .$$
Every $\tau\in\mathcal T$ belongs to $\mathcal T_z$ for a set of $z$ of area at least $L^2t^2$, and $\mathcal T_z=\emptyset$ for $z\notin D^{+2s}$. With (6.4) we obtain
$$\tfrac{m_0}2|\mathcal F_g|\,L^2t^2\le\int_{D^{+2s}}|\mathcal T_z|\,dz\le t^{-2}\int_{D^{+2s}}\max_i\int_{B(z,\ell)}G_i^{(z)}(w)\,dw\,dz .$$
We insert (6.2), take expectations, divide by $|D|$ and use (6.3). If we define the chart at $z$ as $\Psi_o\circ g_z^{-1}$, then by the invariance of the law of $F$ the mean of the maximum does not depend on $z$. As $m_0t=s$ and $|B(o,\ell)|\le4\pi L^2t^2$, this gives
$$t\Lambda_r\le16\pi\,\mathbb E\max_{1\le i\le4p}\frac1{|B(o,\ell)|}\int_{B(o,\ell)}G_i^{(o)}(w)\,dw .\tag{6.5}$$

**Step 5. Concentration.** By (0.1) and (6.1), $G_i^{(o)}(w)\le G_{t,\epsilon,S_i^{+\epsilon}}[F\circ g_w]$. We apply Corollary 4.2 at the scale $t$ with $S=S_i^{+\epsilon}$, and write $\tilde G_i$ for the functional $\tilde G_S$. So $G_i^{(o)}(w)\le\tilde G_i[F\circ g_w]+\mathcal E_t[F\circ g_w]$. By (2.1), with $M=\lceil C_2t\rceil$ and $\frac M\ell\le\frac CL$, and by $\max_iY_i\le\max_i\mathbb EY_i+\sum_i|Y_i-\mathbb EY_i|$, the expectation in (6.5) is at most
$$\max_i\mathbb E\tilde G_i+4p\cdot CL^{-1/2}\max_i\|\tilde G_i\|_{L^2}+Ct^{-4}\le\max_i\mathbb EG_{t,3\epsilon,S_i^{+3\epsilon}}[F]+CpL^{-1/2}\,tA_r+Cp\,t^{-4} .\tag{6.6}$$
Here we used $\|\tilde G_i\|_{L^2}\le CtA_{t/2}+Ct^{-4}$ and $A_{t/2}\le CA_r$ (Lemma 3.1(d), $\frac t2$ is an integer multiple of $r$).

**Step 6. Separated directions.** *Claim 4. Let $\mathcal I=\{8j:1\le j\le\frac p2\}$. Then $\sum_{i\in\mathcal I}G_{t,3\epsilon,S_i^{+3\epsilon}}[F]\le N_{t/2}(\bar B(o,2t))$.*
For $i\in\mathcal I$ let $\mathcal G_i$ be a maximal family for $G_{t,3\epsilon,S_i^{+3\epsilon}}[F]$. For different $i,i'\in\mathcal I$ directions in $S_i^{+3\epsilon}$ and $S_{i'}^{+3\epsilon}$ have distance at least $\frac{2\pi}p-\frac\pi p-6\epsilon\ge\frac\pi{2p}$, so the sine of the angle is at least $\frac1p$. Let $\sigma\in\mathcal G_i$, $\sigma'\in\mathcal G_{i'}$. In the chart $\Psi_o$ each of them lies in a strip of half-width $6\epsilon t$ about a line. So $\sigma\cap\sigma'$ lies in a parallelogram of diameter at most $24p\epsilon t$, and in $X$ its diameter is at most $48p\epsilon t<\frac t{200}$.
Let $\zeta$ be a connected component of $\sigma\cap\sigma'$; it is a point or an arc. An endpoint of $\zeta$ cannot be an inner point of both $\sigma$ and $\sigma'$, because these would then agree near it. Neither $\zeta=\sigma$ nor $\zeta=\sigma'$ is possible, since $\sigma,\sigma'$ have diameter at least $\frac t2$. It follows that $\zeta$ contains an endpoint of $\sigma$ and an endpoint of $\sigma'$. (If $\zeta$ is an arc and both its endpoints were endpoints of $\sigma$, then $\zeta=\sigma$. If $\zeta$ is a point and an endpoint of $\sigma$ but an inner point of $\sigma'$, then $\sigma\cap\sigma'$ would contain a nontrivial arc at $\zeta$.) So $\zeta$ is a terminal part of $\sigma$ and lies within $\frac t{200}$ of an endpoint of $\sigma$.
For $\sigma\in\bigcup_i\mathcal G_i$ with endpoints $x,y$ let $x^*$ be the first point on $\sigma$, seen from $x$, at distance $\frac t{100}$ from $x$, let $y^*$ be the first point, seen from $y$, at distance $\frac t{100}$ from $y$, and let $\sigma^*$ be the part of $\sigma$ between $x^*$ and $y^*$. (The parts before $x^*$ and after $y^*$ lie in the disjoint discs $\bar B(x,\frac t{100})$ and $\bar B(y,\frac t{100})$.) By the last paragraph $\sigma^*$ is disjoint from all $\sigma'$ in the other families. So all arcs $\sigma^*$ are pairwise non-overlapping. Moreover $d(x^*,y^*)\ge(1-3\epsilon)t-\frac t{50}\ge\frac t2$ and $d(o,x^*)\le2t$, so each $\sigma^*$ contains a $\frac t2$-arc with start in $\bar B(o,2t)$. This proves the claim.

The law of $F$ is invariant under the rotations about $o$, and these shift the direction $\vartheta_o$. So $\mathbb EG_{t,3\epsilon,S_i^{+3\epsilon}}[F]$ does not depend on $i$, and by Claim 4 and Lemma 3.1(c), (a)
$$\mathbb EG_{t,3\epsilon,S_i^{+3\epsilon}}[F]\le\frac2p\,\mathbb EN_{t/2}(\bar B(o,2t))\le\frac Cp\,t\Lambda_{t/2}\le\frac Cp\,t\Lambda_r .\tag{6.7}$$

**Step 7. Conclusion.** (6.5), (6.6) and (6.7) give, with a constant $C_5$ that depends only on $a,b$ (absolute on the sphere),
$$t\Lambda_r\le C_5\Bigl(\frac1p\,t\Lambda_r+pL^{-1/2}\,tA_r+p\,t^{-4}\Bigr).$$
We choose $p\ge2C_5$ and then $L\ge(2C_5p/\eta)^2$, and get $\Lambda_r\le\eta A_r+2C_5p\,t^{-5}$. As $t\ge r$, this is the second alternative. $\square$

*Where isotropy enters.* It enters in Lemma 2.2 (in the plane through the uniform measure on circles) and in Step 6. It is indispensable: for $\rho=\frac12(\delta_{\omega_0}+\delta_{-\omega_0})$ the level sets are families of parallel lines, and $M_R$ has order $R$ with positive probability.

## 7. End of the proof of Theorems 2 and 1

Let $\bar A_r=A_r+r^{-1}$. Lemma 5.1 holds for all even $K$. So there is a constant $C_6 \geq 1$, depending only on $a,b$, such that for every even $K$ and all $r\ge r_0(K)$
$$\bar A_{Kr}\le C_6\bigl(\Lambda_r+K^{-1/2}\bar A_r\bigr),\tag{7.1}$$
because $r^{-4}\le r^{-3}\bar A_r\le K^{-1/2}\bar A_r$ for large $r$, and $(Kr)^{-1}\le K^{-1}\bar A_r$. Let $\eta=\frac1{8C_6}$ and $K_0=16C_6^2$, and let $K,\delta,C_\eta$ (and $\kappa_0$) be as in Proposition 6.2. For $r\ge r_0$ we have $C_\eta r^{-4}\le\eta\bar A_r$. So for $r\ge r_0$ (sphere: $Kr\le\kappa_0n$)
$$\Lambda_{Kr}\le(1-\delta)\Lambda_r\quad\text{or}\quad\Lambda_r\le\frac1{4C_6}\bar A_r;\qquad\Lambda_{Kr}\le\Lambda_r\ \text{ always};\qquad C_6K^{-1/2}\le\tfrac14 .\tag{7.2}$$

Let $\epsilon_*=\frac\delta{2C_6}$ and $\Phi_r=\Lambda_r+\epsilon_*\bar A_r$. We claim that $\Phi_{Kr}\le(1-\frac\delta2)\Phi_r$.

- In the first case of (7.2), $\Phi_{Kr}\le(1-\delta)\Lambda_r+\epsilon_*C_6\Lambda_r+\frac{\epsilon_*}4\bar A_r=(1-\frac\delta2)\Lambda_r+\frac{\epsilon_*}4\bar A_r\le(1-\frac\delta2)\Phi_r$.
- In the second case, $\Phi_{Kr}\le\Lambda_r+\epsilon_*(\frac14+\frac14)\bar A_r$. This is at most $(1-\frac\delta2)\Phi_r$ if $\frac\delta2\Lambda_r\le(\frac12-\frac\delta2)\epsilon_*\bar A_r$. As $\Lambda_r\le\frac1{4C_6}\bar A_r$ and $\epsilon_*=\frac\delta{2C_6}$, this follows from $\frac\delta{8C_6}\le\frac{\delta(1-\delta)}{4C_6}$, which is true for $\delta\le\frac12$.

Let $c>0$ be defined by $K^{-c}=1-\frac\delta2$. By Lemma 3.1(e) $\Phi_r\le C$ for all $r\ge1$. For $R\ge r_0$ write $R=K^jr$ with $r_0\le r<Kr_0$ and $j\ge0$. Then $\epsilon_*A_R\le\Phi_R\le K^{-cj}\Phi_r\le CR^{-c}$. For $1\le R\le r_0$ we have $A_R\le C$. So
$$\bigl(\mathbb EM_R^2\bigr)^{1/2}=RA_R\le C\,R^{1-c}\qquad\text{for all }R\ge1\quad(\text{sphere: for }1\le R\le\kappa_0n),\tag{7.3}$$
uniformly in $u$. In the plane this is **Theorem 2**. $\square$

**Theorem 1.** *Trivial bound.* A component of $\{F=u\}$ on $X=n\mathbb S^2$ with diameter at least $R$ has length at least $2R$, so (1.3) gives $N_R(f_n;u)\le\frac{\pi n^2}R$ almost surely. This proves Theorem 1 for $n\le n_0$ and for $n\le1/\kappa_0$, with a suitable $C$ (then $R\le\pi n$ is bounded).

Let $n$ be larger. *Case $1\le R\le\kappa_0n$.* Let $\gamma$ be a component of diameter at least $R$. Choose $x\in\gamma$ such that some point of $\gamma$ has distance at least $R$ from $x$, and follow $\gamma$ from $x$ to the first point at distance $R$ from $x$. This is an $R$-arc. The arcs of different components are disjoint. So $N_R(f_n;u)\le N_R(X)$, the maximal number of non-overlapping $R$-arcs. Cover $X$ by at most $Cn^2/R^2$ discs of radius $R$. By (3.1), Minkowski's inequality, invariance and (7.3)
$$\bigl(\mathbb EN_R(f_n;u)^2\bigr)^{1/2}\le C\frac{n^2}{R^2}\|M_R\|_{L^2}\le C\,n^2R^{-1-c} .$$
*Case $\kappa_0n\le R\le\pi n$.* $N_R$ is nonincreasing in $R$, so the left side is at most $Cn^2(\kappa_0n)^{-1-c}\le C(\pi/\kappa_0)^{1+c}n^2R^{-1-c}$.

*The last statement.* For $0<\alpha<1$ put $R=n^{1-\alpha}\in[1,\pi n]$. The number of nodal components with diameter at least $n^{-\alpha}=R/n$ is $N_R(f_n;0)$, and its mean is at most $Cn^2R^{-1-c}=Cn^{2-(1-\alpha)(1+c)}=Cn^{1+\alpha-c(1-\alpha)}$. $\square$

## 8. Corollary 3

Here $X=\mathbb R^2$, $c$ is the constant of Theorem 2, and by stationarity $\mathbb EM_s(x)\le Cs^{1-c}$ for all $x$ and $s\ge1$.

**(a)** Let $\Gamma$ be a component of $Z$ that meets $\{|x|<T\}$, with diameter at least $R$. Let $x\in\Gamma$, $|x|<T$. Not all points of $\Gamma$ have distance less than $\frac R2$ from $x$ (if $\Gamma$ is bounded it is compact, and its diameter would be less than $R$). So $\Gamma$ contains an $\frac R2$-arc with start $x$. Hence the number in question is at most $N_{R/2}(B(0,T))$. If $R\ge2$, cover $B(0,T)$ by $C(T/R)^2$ discs of radius $\frac R2$; by (3.1) the mean is at most $C(\frac TR)^2(\frac R2)^{1-c}\le CT^2R^{-1-c}$. If $1\le R<2$, use $N_{R/2}(B(0,T))\le2\mathcal H^1(Z\cap B(0,T+1))$ and (1.3).

**(b)** Let $q$ be the probability in question. If an arc of span $R$ and length at most $A$ has the endpoint $x$, then its part up to the first point at distance $R$ from $x$ is an $R$-arc with start $x$ and length at most $A$. For $z\in\mathbb R^2$ let $E_z$ be the event that there is an $R$-arc of length at most $A$ with start in $\bar B(z,1)$; so $\mathbb P(E_z)=q$. We may assume that $R\ge R_0$ with an absolute $R_0$, since otherwise $CAR^{-1-c}\ge CR^{-c}\ge1$ for a suitable $C$. Let $\mathcal Z=3\mathbb Z^2\cap B(0,R-1)$, so $|\mathcal Z|\ge c_1R^2$ with an absolute $c_1>0$, let $\mathcal Z'$ be the random set of all $z\in\mathcal Z$ for which $E_z$ occurs, and for $z\in\mathcal Z'$ let $\sigma_z$ be such an arc, with start $x_z$. Choose a maximal subset $\mathcal Z''\subset\mathcal Z'$ for which the arcs $\sigma_z$, $z\in\mathcal Z''$, are pairwise non-overlapping. As $|x_z|\le R$, $|\mathcal Z''|\le M_R$.
Let $z\in\mathcal Z'$. By maximality there is $z'\in\mathcal Z''$ such that $\sigma_z$ and $\sigma_{z'}$ have a common point. So $x_z$ can be joined to $x_{z'}$ by a path in $Z$ of length at most $2A$. The points of $Z$ that can be reached from $x_{z'}$ in this way form a curve of length at most $4A$, and such a curve meets at most $C(1+A)\le CA$ of the discs $\bar B(z,1)$, $z\in3\mathbb Z^2$. So $|\mathcal Z'|\le CA\,M_R$. Taking means we get $c_1R^2q\le CA\,\mathbb EM_R\le CAR^{1-c}$, that is, $q\le CAR^{-1-c}$.

**(c)** Let $0<c'<c''<c$. By (b) with $R=2^k$ and $A=2^{k(1+c'')}$, the probability that some $2^k$-arc of length at most $2^{k(1+c'')}$ starts in the unit disc $\{|x|\le1\}$ is at most $C2^{-k(c-c'')}$. By the Borel-Cantelli lemma, almost surely there is $k_0$ such that this does not happen for $k\ge k_0$. Let $\Gamma$ be an unbounded component and $x\in\Gamma$ with $|x|\le1$. For $2^k\le R<2^{k+1}$, $k\ge k_0$, an arc of $\Gamma$ from $x$ to its first point at distance $R$ from $x$ contains a $2^k$-arc with start $x$, so its length is at least $2^{k(1+c'')}\ge(R/2)^{1+c''}\ge R^{1+c'}$ if $R$ is large. (There are at most two such arcs for each $R$, one in each direction.) Countably many unit discs cover the plane, and by stationarity the statement holds almost surely for all of them. $\square$

## 9. Proposition 4

Let $x\in\mathbb S^2$, $\mathcal R=\{y:r\le d(x,y)\le r'\}$, and let $-x$ be the antipode of $x$. As $-f_n$ has the same law as $f_n$, with probability at least $1-2\pi_+(r,r')$ neither $\{f_n>0\}\cap\mathcal R$ nor $\{f_n<0\}\cap\mathcal R$ has a component that meets both boundary circles of $\mathcal R$. Suppose that this is so, and that $0$ is a regular value.

*There is a nodal component $\gamma\subset\mathcal R$ that separates $x$ from $-x$.* Let $\mathcal K=\{f_n=0\}\cap\mathcal R$. If $x$ and $-x$ were not separated by the compact set $\mathcal K$, there would be a path from $x$ to $-x$ in $\mathbb S^2\setminus\mathcal K$. It contains a path in $\mathcal R$ from one boundary circle to the other on which $f_n$ has no zero, and this path lies in one component of $\{f_n>0\}\cap\mathcal R$ or $\{f_n<0\}\cap\mathcal R$, a contradiction. So $\mathcal K$ separates $x$ from $-x$, and then a connected component $\gamma_0$ of $\mathcal K$ does so (M. H. A. Newman, *Elements of the topology of plane sets of points*, Chapter V, Theorem 14.3; almost surely $f_n$ has only finitely many zeros on $\partial\mathcal R$, so $\mathcal K$ has finitely many components, and Janiszewski's theorem is enough). $\gamma_0$ is a closed connected subset of a smooth closed curve $\gamma\subset\{f_n=0\}$. A point or an arc does not separate the sphere, so $\gamma_0=\gamma$.

*Its diameter is in $[2r,2r']$.* For $y,y'\in\gamma$ we have $d(y,y')\le d(y,x)+d(x,y')\le2r'$. Since $\gamma$ separates $x$ from $-x$, it meets every great semicircle from $x$ to $-x$. Take $y,y'$ on two opposite ones, $\varrho=d(x,y)$, $\varrho'=d(x,y')\in[r,r']$. Then $d(y,y')=\min(\varrho+\varrho',2\pi-\varrho-\varrho')\ge\min(2r,2\pi-2r')=2r$, because $r<r'<\frac\pi2$.

*Counting.* Let $x_1,\dots,x_J$ be a maximal set of points with mutual distances larger than $2r'$. The discs $\bar B(x_i,2r')$ cover $\mathbb S^2$ and have area at most $4\pi r'^2$, so $J\ge r'^{-2}$. The annuli about different $x_i$ are disjoint, so the components $\gamma$ found in them are different. By invariance the mean number of nodal components with diameter in $[r,2r']$ (even in $[2r,2r']$) is at least $J(1-2\pi_+(r,r'))\ge r'^{-2}(1-2\pi_+(r,r'))$, if $1-2\pi_+\ge0$; otherwise there is nothing to prove. So $c_0=1$ is possible. $\square$

*Remark.* The level must be 0 here: the symmetry $f\to-f$ is used. The proposition holds for every invariant field on $\mathbb S^2$ with the symmetry $f\to-f$ for which $0$ is almost surely a regular value.

## 10. Tests of the statements

- *Trivial range.* For bounded $R$ all bounds follow from the length estimate (1.3). The content is the gain $R^{-c}$ over the trivial bounds $N_R\le\pi n^2/R$ and $\|M_R\|_{L^2}\le CR$.
- *Isotropy cannot be dropped.* For $\rho=\frac12(\delta_{\omega_0}+\delta_{-\omega_0})$ the level lines are parallel straight lines, and Theorem 2 and Corollary 3 fail. The proof uses isotropy in Lemma 2.2 and in Step 6 of Section 6.
- *Independence is not used.* The proof uses no positivity of correlations, no crossing estimates and no decay of correlations between two given discs, but only Lemma 2.2, which is true for the random plane wave as well.
- *Lemma 2.2, numerically.* On the sphere $T_{\mu_\ell}$ is diagonal in the angular modes $j$, with the entries $\operatorname{avg}_z\sum_{|m|\le M}|d^n_{jm}(|z|/n)|^2$. For $n=60,150$, $M=2,5,12$, $\ell=12,30,60$ the value of $\|T_{\mu_\ell}\|\,\ell/M$ lies between $0.99$ and $1.62$. For the plane (circle of radius 1, $M=2,10,40$, $\ell=20,80,320$) it lies between $0.5$ and $1.60$. So the constant is moderate and does not grow.
- *Large levels.* For large $|u|$ all bounds are uniform, because (0.2) and (1.3) are.
- *Size of $c$.* The exponent obtained here is tiny. For critical percolation interfaces the number of disjoint arcs of span $R$ in a disc of radius $R$ is bounded, which would correspond to $c=1$ at the level $u=0$; nothing in the statements contradicts this.
- *Closed components.* In Step 6 the components of $\sigma\cap\sigma'$ are treated one by one, because two arcs of a closed curve can meet in two pieces.
- *Lemma 2.2, facts (a), (b), and the tail in (1.4), numerically.* For $n=40,200$ and all $m$: the ratio in (a) is at least $2.7\frac Mn$, the ratio in (b) is at most $0.44\,\varsigma$, and the terms in (1.4) are at most $0.04\,e^{-2m}$.

## 11. Literature (searched after 01:08 PT on 22 December 2026, when the proofs were complete)

- *Origin of the question.* F. Nazarov and M. Sodin, *Random complex zeroes and random nodal lines*, Proc. ICM 2010 (arXiv:1003.4237), Question 6.2: estimate the mean number of nodal components whose diameter is much larger than $1/n$, for instance comparable to $n^{-\alpha}$, $0<\alpha<1$. The text says that the slow decay of correlations prevents a treatment of separated discs as almost independent.
- *Known bound.* Only the trivial bound, of the order $n^2/R$: from the total nodal length, or from critical points (M. Sodin, *Lectures on random nodal portraits*, Section 3.2.1, on "$D$-long" components). I found no bound with a power gain for random spherical harmonics or the random plane wave.
- *Tortuosity of random curves.* M. Aizenman and A. Burchard, Duke Math. J. 99 (1999), 419-453, prove lower bounds larger than 1 for the dimension if simultaneous crossings of many separated thin rectangles have exponentially small probability (their hypothesis H2). For planar Gaussian fields this was carried out by D. Vernotte (*Fractal behavior for nodal lines of smooth planar Gaussian fields at criticality*, arXiv:2410.01453, 2024) at the level 0, for white noise convolved with a kernel $q$ that has the symmetries of the square and decays, with its gradient, like $|x|^{-\beta}$ with $\beta>\beta_0$, $\beta_0>4$. The random plane wave is not of this kind: its spectral measure is singular and its covariance decays only like $|x|^{-1/2}$. The method here is different: no crossing estimate enters, and "straight runs" are excluded by isotropy and Lemma 2.2.
- *Percolation without positive association.* S. Muirhead, A. Rivera, H. Vanneuville (with an appendix by L. Koehler-Schindler), *The phase transition for planar Gaussian percolation models without FKG*, Ann. Probab. 51 (2023), covers the random plane wave at levels different from 0 and says explicitly that nothing is known about percolation of the nodal set. So the hypothesis on $\pi_+$ in Proposition 4 is really open there.
- *Verdict.* As far as I can tell Theorems 1, 2 and Corollary 3 are new. The averaging estimate of Lemma 2.1 is elementary; I did not find it in this form, but I did not search for it systematically. No text from this repository appeared in the searches.

## 12. Imported facts

- Wiener chaos: $L^2$ of the $\sigma$-algebra of an isonormal process on $\mathcal H$ is $\bigoplus_kI_k(\mathcal H^{\odot k})$ with $\|I_k(\Phi)\|^2=k!\|\Phi\|^2$, and for a closed subspace $\mathcal H_M$ the kernels of functionals of $W|_{\mathcal H_M}$ lie in $\mathcal H_M^{\odot k}$. No further hypothesis is needed.
- Jensen's formula for entire functions; Crofton's formula in the plane and on the sphere for rectifiable curves; Bulinskaya's lemma for $C^2$ fields with (0.2).
- $|C_k^{(\lambda)}(x)|\le C_k^{(\lambda)}(1)$ on $[-1,1]$ for $\lambda>0$ (DLMF 18.14.4), applied to $P_n^{(m)}=(2m-1)!!\,C_{n-m}^{(m+1/2)}$; $P_n(\cos\theta)$ has nonnegative Fourier coefficients.
- Sobolev embedding on discs in the plane, and interior estimates for $\Delta g=-\kappa g$, $\kappa\in[1,2]$, on unit discs of the spheres of radius $n\ge n_0$ (the metrics are uniformly smooth).
- In Section 9 only: if a closed subset of the sphere separates two points, one of its components does (Newman, Chapter V, Theorem 14.3).
- Not used: the law of large numbers of Nazarov and Sodin for the number of components, any percolation result, any bound for the decay of the covariance.
