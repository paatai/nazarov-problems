# Constructor B (second pass): bodies of revolution in even dimensions $n=2k+2\ge6$

Curated by Paata Ivanisvili

STATUS (complete draft; unaudited). Problem N112 (fifth Busemann–Petty problem) remains OPEN, also for bodies of revolution in
$\mathbb R^6$. This file extends the $\mathbb R^4$ results of `constructor_A.md` §3 / Paper 95 Theorem C to bodies of revolution in
$\mathbb R^{2k+2}$. Tags: [proved] (proof written here, or a cited classical theorem with its hypotheses), [conditional on X],
[numerical] (evidence only), [failed].

Summary. (1) For every even $n$, (BP5) for bodies of revolution is an Euler-operator equation (Prop. 1.2). (2) The endpoint
curvatures are $r_e=(n-4)R(\mu'/\mu-1)$, a global moment ratio, for $n\ge5$, and $r_er_p=RZ$ for $n\ge3$. The ellipse values
$Z^2/R$, $R^2/Z$ are equivalent to one moment identity (§2). (3) For $n=2k+2\ge6$ the jet recursion is triangular but leaves exactly
$k-1$ free parameters, so the $\mathbb R^4$ jet argument provably cannot close (Theorem 3.2). Infinite-order contact and "analytic
$\Rightarrow$ ellipsoid" hold conditionally on $k-1$ moment identities (§3–4). (4) Radon meridians: ellipsoid for every $n\ge3$
under twice differentiability at the equator, and with no regularity for all even $n\le122$ (§5). (5) Smallest missing lemma: §9.

## 0. Notation (as in `NOTE.md` §2 and Paper 95 §3)

$K\subset\mathbb R^n$ an origin-symmetric convex body of revolution about $e_n$, meridian $M=K\cap\mathrm{span}(e_1,e_n)$,
$R=\rho(\pi/2)=h(\pi/2)$ (equatorial radius), $Z=\rho(0)=h(0)$ (polar radius). $\psi$ = angle of a radial direction with the axis,
$\alpha$ = angle of a normal with the axis. $g(z)=\rho(\arccos z)^{n-1}$ ($z\in[-1,1]$, even, continuous, positive; $z=\sin(\text{elevation})$,
$z=0$ equator, $z=1$ pole); $H(s)=h(\arcsin s)$ ($s\in[0,1]$; $s=0$ polar normal, $s=1$ equatorial normal). By Paper 95 Lemma 3.1,
$A_K(\theta)=c_n s^{3-n}\int_0^s g(z)(s^2-z^2)^{\frac{n-4}2}dz$, $c_n=2|S^{n-3}|/(n-1)$, $s=\sin\alpha$.

For $n=2k+2$ put
$$I_j(s)=\int_0^s g(z)(s^2-z^2)^{j-1}dz\ (j\ge1),\qquad \mu_j=I_j(1)=\int_0^1 g(z)(1-z^2)^{j-1}dz,\qquad
\beta_j=\int_0^1(1-x^2)^{j-1}dx=\frac{(2j-2)!!}{(2j-1)!!}.$$
Then (BP5) $h_KA_K\equiv C$ reads
$$I_k(s)=C'\,\frac{s^{2k-1}}{H(s)}\qquad(0\le s\le1),\qquad C'=C/c_n .\tag{0.1}$$
At $s=0$: $C'=\beta_kR^{n-1}Z$; at $s=1$: $\mu_k=C'/R$ (Paper 95 Prop. 3.4). $E_{R,Z}$ = ellipsoid of revolution with semi-axes $R$
(equatorial) and $Z$ (polar); it solves (BP5) ($GL(n)$-image of the ball).

Euler operator: $t=s^2$, $\delta=t\frac{d}{dt}=\frac s2\frac d{ds}$, and
$$P_k(x)=\prod_{j=0}^{k-1}\Big(x+j+\tfrac12\Big).$$

## 1. The structure of $D_k$: an Euler-operator form of (BP5), all even $n$ at once

**Lemma 1.1 (factorization of $D_k$).** [proved] With $D_k=\frac d{ds}\big(\frac1{2s}\frac d{ds}\big)^{k-1}$ (Paper 95 Lemma 3.3) and any
$W\in C^k(0,1]$,
$$D_k\big[s^{2k-1}W(s)\big]=2\,P_k(\delta)\,W(s)\qquad(0<s\le1).$$
*Proof.* $\frac1{2s}\frac d{ds}=\frac d{dt}$, so $D_k=2s\,\frac{d^k}{dt^k}$. For a real $a$ and $F\in C^1$, $\frac d{dt}(t^aF)=t^{a-1}(\delta+a)F$.
Applying this $k$ times to $t^{k-1/2}W$ gives $\frac{d^k}{dt^k}\big(t^{k-\frac12}W\big)=t^{-1/2}(\delta+\frac12)(\delta+\frac32)\cdots(\delta+k-\frac12)W$
(the operators $\delta+c$ commute). Multiply by $2s=2t^{1/2}$. ∎ (Checked symbolically for $k\le5$: `code_B/check_basic.py`.)

**Proposition 1.2 (Euler form of (BP5); regularity).** [proved] Let $n=2k+2\ge4$ and let $K$ be a body of revolution solving (BP5).
Then $H\in C^k(0,1]$, hence $h\in C^k(0,\pi)$, and
$$(k-1)!\;\rho_K(\text{elevation }\alpha)^{\,n-1}=2C'\,P_k(\delta)\big[\rho_{K^\circ}\big](\alpha),\qquad
\delta=\tfrac12\tan\alpha\,\tfrac{d}{d\alpha},\quad 0<\alpha\le\tfrac\pi2,\tag{1.1}$$
i.e. $(k-1)!\,g(s)=2C'P_k(\delta)[1/H](s)$ on $(0,1]$ ($\rho_{K^\circ}(\alpha)=1/h(\alpha)$ at polar angle $\alpha$). Conversely, if $g$ is
continuous and positive, $H\in C^k(0,1]$ is positive with $H(0^+)=Z>0$, and (1.1) holds on $(0,1]$, then (0.1) holds, i.e. $K$
solves (BP5).
*Proof.* $I_k(s)=\frac{(k-1)!}2\,(J^k\varphi)(t)$ with $\varphi(\tau)=g(\sqrt\tau)/\sqrt\tau$ (substitute $z=\sqrt\tau$) and $J^k$ the $k$-fold
Riemann–Liouville integral from $0$. As $\varphi$ is continuous on $(0,1]$ and integrable at $0$, $J^k\varphi\in C^k(0,1]$ with
$(d/dt)^kJ^k\varphi=\varphi$; so $I_k\in C^k(0,1]$, $D_kI_k=(k-1)!\,g$, and $H=C's^{2k-1}/I_k\in C^k(0,1]$. Lemma 1.1 with $W=1/H$
gives (1.1). The angle form: $\delta=\frac s2\frac d{ds}$ and $ds=\cos\alpha\,d\alpha$. For the converse, by Lemma 1.1,
$D_k[(k-1)!I_k/C'-s^{2k-1}/H]=0$, so the bracket lies in $\ker D_k=\mathrm{span}\{1,s^2,\dots,s^{2k-2}\}$; both terms are
$O(s^{2k-1})$ as $s\to0$, so the polynomial vanishes. ∎

So for every even $n$, (BP5) for bodies of revolution is the *linear* relation (1.1) between $\rho_K^{n-1}$ at elevation $\alpha$ and
$\rho_{K^\circ}$ at polar angle $\alpha$; the nonlinearity is entirely in the polarity $K\leftrightarrow K^\circ$ of the meridian. The
operator $P_k(\delta)$ is diagonal on powers of $s$ ($P_k(\delta)s^{2j}=P_k(j)s^{2j}$, and $P_k(j)>0$ for $j\ge0$): this is why the end
$s\to0$ is local and "triangular to order 0", while at $s=1$ it is a regular operator of order $k$.

## 2. Endpoint expansions and curvature radii (analogue of Theorem C(a),(b))

Answer to target item 1, in one sentence: for $n\ge5$ the support function at the equatorial normal has a second-order Peano
expansion whose coefficient is an explicit *global* moment ratio of $\rho^{n-1}$ (Prop. 2.1). At the polar normal the coefficient is
tied to the equatorial curvature by $r_er_p=RZ$ (Prop. 2.2, all $n\ge3$). The ellipse values $Z^2/R$, $R^2/Z$ hold iff one scalar
moment identity (2.1) holds, and §3 shows that (2.1) is not forced by the local structure at the two endpoints when $n=2k+2\ge6$.
So the $\mathbb R^4$ pattern persists only as the product identity.

**Lemma 2.0.** [proved] Let $g\ge0$ be continuous on $[0,1]$, $p>0$, and $J_p(s)=\int_0^sg(z)(s^2-z^2)^p\,dz$. Then $J_p\in C^1(0,1]$
and $J_p'(s)=2ps\,J_{p-1}(s)$, where $J_{p-1}(s)=\int_0^sg(z)(s^2-z^2)^{p-1}dz=s^{2p-1}\int_0^1g(sx)(1-x^2)^{p-1}dx$ is finite and
continuous on $(0,1]$.
*Proof.* For fixed $z$, $\sigma\mapsto(\sigma^2-z^2)_+^p$ is absolutely continuous with derivative $2p\sigma(\sigma^2-z^2)_+^{p-1}$
(integrable, as $p-1>-1$). Multiply by $g(z)\ge0$ and integrate in $z$; Tonelli gives $J_p(s)-J_p(s_0)=\int_{s_0}^s2p\sigma J_{p-1}(\sigma)d\sigma$.
$J_{p-1}$ is continuous on $(0,1]$ by dominated convergence in the second form ($g$ bounded, $(1-x^2)^{p-1}\in L^1$). ∎

**Proposition 2.1 (equatorial normal, every $n\ge5$, no smoothness).** [proved] Let $K\subset\mathbb R^n$, $n\ge5$, be a body of
revolution solving (BP5), $p=\frac{n-4}2$,
$$\mu=\int_0^1g(z)(1-z^2)^{p}dz,\qquad \mu'=\int_0^1g(z)(1-z^2)^{p-1}dz,\qquad r_e:=(n-4)\,R\Big(\frac{\mu'}{\mu}-1\Big).$$
Then $0<r_e<\infty$, $H\in C^1(0,1]$, $H'(1^-)=R-r_e$, and
$$h_K(e_1\cos\beta+e_n\sin\beta)=R\cos\beta+\tfrac{r_e}2\beta^2+o(\beta^2)\qquad(\beta\to0).$$
Consequently: (a) the equator is not a ridge, and $K$ is strictly convex; (b) if $\partial M$ is twice differentiable at $(R,0)$, its
curvature radius there is $r_e$; (c) for $E_{R,Z}$, $r_e=Z^2/R$, so for a solution $r_e=Z^2/R$ iff
$$\frac{\mu'}{\mu}=1+\frac{Z^2}{(n-4)R^2}.\tag{2.1}$$
For $n=2k+2$: $\mu=\mu_k=C'/R=\beta_kR^{n-2}Z$, $\mu'=\mu_{k-1}$, $r_e=2(k-1)R(\mu_{k-1}/\mu_k-1)$; for $n=6$, (2.1) reads
$\int_0^{\pi/2}\rho(\psi)^5\sin\psi\,d\psi=\frac13R^2Z(2R^2+Z^2)$.
*Proof.* By Paper 95 Lemma 3.1, $A(s)=c_ns^{3-n}J_p(s)$, so by Lemma 2.0 $A\in C^1(0,1]$ and
$\frac{A'(1)}{A(1)}=(3-n)+\frac{J_p'(1)}{J_p(1)}=(3-n)+(n-4)\frac{\mu'}{\mu}$. As $H=C/A$ and $H(1)=R$:
$H'(1)=-R\frac{A'(1)}{A(1)}=R(n-3)-R(n-4)\frac{\mu'}\mu$, i.e. $R-H'(1)=r_e$. Since $g>0$ and $(1-z^2)^{p-1}>(1-z^2)^p$ on $(0,1)$,
$\mu'>\mu$, so $r_e>0$. $H\in C^1$ up to $s=1$ gives $H(s)-Rs=(R-H'(1))(1-s)+o(1-s)$; the normal $e_1\cos\beta+e_n\sin\beta$ has
$s=\cos\beta$ and $1-\cos\beta=\frac{\beta^2}2+O(\beta^4)$ (for $\beta<0$ use the symmetry in $e_n^\perp$).
(a) A ridge would give $h_K(e_1\cos\beta+e_n\sin\beta)=R\cos\beta$ for $|\beta|\le\nu_0$ (Paper 95 §3.2), contradicting $r_e>0$. By Paper 95
Corollary `cor:rev`, every face other than $F(K,\pm e_n)$ is a point and $F(K,e_n)$ is not a point iff the equator is a ridge; so all
faces are points. (b) Paper 95 Lemma `lem:curv` (applicable: $F(M,e_1)$ is a point by (a)): curvature $\kappa>0$ gives the coefficient
$\frac1{2\kappa}$, and $\kappa=0$ would make $(h-R\cos\beta)/\beta^2\to\infty$; so $\kappa=1/r_e$. (c) $H_E(s)=\sqrt{Z^2+(R^2-Z^2)s^2}$, so
$H_E'(1)=R-Z^2/R$. For $n=2k+2$, $\mu_k=C'/R$ is (0.1) at $s=1$. For $n=6$: $\mu'=\mu_1=\int_0^1g=\int_0^{\pi/2}\rho^5\sin\psi\,d\psi$
and $\mu=\frac23R^4Z$. ∎

*Remarks.* (1) Part (a) is an elementary proof of Theorem B of Paper 95 for every $n\ge5$, independent of Alfonseca–Kim 2015 (the
paper's proof uses [AK15, Thm 3.5]; for $n=4$ Lemma `lem:R4` already gave a direct proof). The qualitative statement is known in
substance (AK15 + (BP5)); the exact second-order coefficient $r_e$ is new as far as we can tell. (2) For $n=4$ the formula
degenerates ($n-4=0$) and is replaced by the local value $r_e=Z^2/R$ (Paper 95 Thm C(a)): $J_0'=g$ is local. For $n\ge5$,
$J_p'(1)$ is the global quantity $2p\mu'$. (3) Checks: `code_B/check_basic.txt` (c),(d): for $E_{R,Z}$ the formula gives $Z^2/R$ to
$10^{-40}$ ($n=6,8,10,12$, mpmath) and to $10^{-14}$ for $n=5,\dots,12$, three aspect ratios each.

**Proposition 2.2 (polar normal, every $n\ge3$).** [proved] Let $K\subset\mathbb R^n$, $n\ge3$, be a body of revolution solving (BP5)
and suppose $\partial M$ is twice differentiable at $(R,0)$: $X(y)=R-\frac{\kappa_e}2y^2+o(y^2)$, $\kappa_e\ge0$. Then
$$h_K(e_1\sin\alpha+e_n\cos\alpha)=Z\cos\alpha+\tfrac{RZ\kappa_e}2\,\alpha^2+o(\alpha^2)\qquad(\alpha\to0).$$
If moreover $\partial M$ is twice differentiable at $(0,Z)$, then $\kappa_e>0$, the curvature at the pole is positive, and the curvature
radii satisfy
$$r_e\,r_p=RZ .$$
For $n=4$ this is Paper 95 Thm C(b) ($r_e=Z^2/R$ there); for $n\ge5$, $r_p=RZ/r_e$ with $r_e$ from Prop. 2.1.
*Proof.* The boundary point at elevation $\varphi$, $z=\sin\varphi$, is $(X(y),y)$ with $y=\rho z$, so $y=Rz+o(z)$ and
$\rho^2=X^2+y^2=R^2+(1-R\kappa_e)y^2+o(y^2)$; hence $g(z)=\rho^{n-1}=R^{n-1}\big(1+\frac{n-1}2(1-R\kappa_e)z^2\big)+o(z^2)$, uniformly. With
$w(x)=(1-x^2)^{(n-4)/2}$ and $\int_0^1x^2w\big/\int_0^1w=\frac{B(3/2,(n-2)/2)}{B(1/2,(n-2)/2)}=\frac1{n-1}$,
$A(s)=c_n\int_0^1g(sx)w(x)dx=A(0)\big(1+\frac12(1-R\kappa_e)s^2\big)+o(s^2)$. So $H=C/A=Z\big(1-\frac12(1-R\kappa_e)s^2\big)+o(s^2)$ and
$h(\alpha)=H(\sin\alpha)=Z\cos\alpha+\frac{RZ\kappa_e}2\alpha^2+o(\alpha^2)$. The face $F(M,e_n)$ is a horizontal segment
$[-r_0,r_0]\times\{Z\}$, and $r_0>0$ would give $h(\alpha)\ge Z\cos\alpha+r_0\sin\alpha$, contradicting $h-Z\cos\alpha=O(\alpha^2)$; so
$(0,Z)$ is the only point with normal $e_n$, and Lemma `lem:curv`
rotated by $\pi/2$ gives: if the polar curvature $\kappa_p>0$ then $\frac1{2\kappa_p}=\frac{RZ\kappa_e}2$, forcing $\kappa_e>0$ and
$r_er_p=\frac{RZ\kappa_e}{\kappa_e}=RZ$; if $\kappa_p=0$ the quotient $(h-Z\cos\alpha)/\alpha^2$ would tend to $\infty$, which is false. ∎

**Corollary 2.3.** [proved] If $n\ge5$ and $\partial M$ is twice differentiable at the pole and the equator, then
$r_e=(n-4)R(\mu'/\mu-1)$ and $r_p=RZ/r_e$. These equal $Z^2/R$ and $R^2/Z$ (the radii of $E_{R,Z}$) iff (2.1) holds.
Whether (2.1) holds for every solution is open; for $n=2k+2\ge6$ it is not a consequence of the jet structure (Theorem 3.2(b)).

## 3. Jets at the pole and the equator for $n=2k+2$ (analogue of Theorem C(c))

Answer to target item 2: the jet recursion is triangular with explicit nonzero pivots for every $k$. It closes up from $(R,Z)$
alone only for $k=1$ ($n=4$, Paper 95). For $k\ge2$ it leaves exactly $k-1$ free parameters, and non-ellipsoidal formal solutions
exist (Theorem 3.2). So infinite-order contact for $C^\infty$ meridians is proved only conditionally, and the condition is one scalar
identity for $n=6$.

**Setting.** For a meridian that is $C^\infty$ near $(R,0)$ and $(0,Z)$ (curvature there is automatically positive: Props. 2.1, 2.2),
the support function is $C^\infty$ near $e_1$ and $e_n$. Write the even germs
$$H_{\rm eq}(w)=\sum_{j\ge0}E_jw^{2j}\ (w=\cos\alpha),\qquad H_{\rm pole}(s)=\sum_{j\ge0}P_js^{2j}\ (s=\sin\alpha),\qquad E_0=R,\ P_0=Z,$$
and the radial germs $g_{\rm eq}(z)=\sum e_jz^{2j}$ ($z=\sin$ elevation, near the equator) and $g_{\rm pole}(y)=\sum p_jy^{2j}$
($y=\sin\psi$, $\psi$ = angle from the axis, near the pole), $g=\rho^{n-1}$. The *formal Legendre map* sends a support germ to its
radial germ: boundary point $h\,\mathbf n+h'\mathbf n'$, then $\rho$ and the elevation as series in the normal angle, then inversion.
It needs $R+2E_1\ne0$ at the equator ($R+2E_1=r_e$) and $Z+2P_1\ne0$ at the pole ($=r_p$).

**Lemma 3.1 (the two families of relations).** [proved] For such $K$ solving (BP5), the Taylor coefficients satisfy, for all $j,m\ge0$,
$$\text{(i)}_j\quad e_j\,\beta_{k,j}=C'\,[1/H_{\rm pole}]_{2j},\qquad\qquad \text{(ii)}_m\quad (k-1)!\,p_m=2C'\,\big[P_k(\delta)\,(1/H_{\rm eq})\big]_{2m},$$
where $[\cdot]_{2j}$ is the coefficient of $s^{2j}$, resp. of $w^{2m}$, and in (ii) $\delta=t\frac d{dt}=-(1-q)\frac d{dq}$ with $q=w^2=1-t$.
*Proof.* Expand (1.1) at $s\to0$ and at $s\to1$. At $s\to0$ the left side is $g_{\rm eq}(s)$, the right side is
$2C'P_k(\delta)[1/H_{\rm pole}](s)$, and $P_k(\delta)s^{2j}=P_k(j)s^{2j}$ with $\beta_{k,j}=(k-1)!/(2P_k(j))$. At $s\to1$, $g(s)=g_{\rm pole}(y)$
and $H(s)=H_{\rm eq}(w)$ with $y=w=\sqrt{1-s^2}$; both sides are $C^\infty$ functions of $q$ (Whitney), and $\delta$ is a smooth vector
field in $q$. ∎

**Theorem 3.2 (structure of the formal jet space).** [proved] Fix $k\ge1$, $R,Z>0$, $C'=\beta_kR^{n-1}Z$. Call a pair of formal even
series with $E_0=R$, $P_0=Z$ satisfying all (i)$_j$ and (ii)$_m$ a *formal (BP5) pair*.
(a) *Triangularity.* $e_j$ depends only on $E_0,\dots,E_j$, and $p_m$ only on $P_0,\dots,P_m$. $[1/H_{\rm pole}]_{2j}=-P_j/Z^2+(\text{terms in }P_{<j})$.
$[P_k(\delta)(1/H_{\rm eq})]_{2m}$ depends only on $E_0,\dots,E_{m+k}$, and its $E_{m+k}$-coefficient is $-(-1)^k\frac{(m+k)!}{m!\,R^2}$.
(b) *Count.* (i)$_0$ is the definition of $C'$. For $j\ge1$, (i)$_j$ is affine in $P_j$ with slope $C'/Z^2\ne0$. For $m\ge0$, (ii)$_m$ is affine in
$E_{m+k}$ with slope $(-1)^k2C'(m+k)!/(m!R^2)\ne0$. Solving in the order (i)$_1,\dots,$(i)$_{k-1}$, then (ii)$_m$, (i)$_{m+k}$ for $m=0,1,2,\dots$
uses each relation exactly once. Hence the formal (BP5) pairs are in bijection with the free data
$$(E_1,\dots,E_{k-1})\in\mathbb R^{k-1},\qquad R+2E_1\ne0 .$$
For $k=1$ the pair is unique, namely that of $E_{R,Z}$ (Paper 95 Thm C(c)). For $k\ge2$ the pair of $E_{R,Z}$ is the one with
$E_j=E_j^{\rm ell}$, the coefficients of $\sqrt{R^2(1-w^2)+Z^2w^2}$ (e.g. $E_1^{\rm ell}=\frac{Z^2-R^2}{2R}$). Every other value of the
free data gives a formal (BP5) pair different from the ellipse's. In particular $r_e=R+2E_1$ is not determined by the jets.
(c) The polar curvature radius is always $r_p=Z+2P_1=RZ/r_e$ (formal version of Prop. 2.2).
*Proof.* (a) The boundary point is $h\mathbf n+h'\mathbf n'$; modulo $\nu^{2j+1}$, $\rho^2=h^2+h'^2$ depends on $h$ modulo $\nu^{2j+1}$. The
sine of the elevation, modulo $\nu^{2j}$, depends on $h$ modulo $\nu^{2j+1}$. The coefficient of $z^{2j}$ of $\rho^{n-1}\circ(\text{inverse})$
needs only these. The second statement is the expansion of $1/(R+\dots+E_jw^{2j}+\dots)$. For the third: $\delta q^i=-iq^{i-1}+iq^i$ lowers
the $q$-degree by at most one, so $\delta^iq^{m+k}$ has no $q^m$ term for $i<k$, and $\delta^kq^{m+k}$ has $q^m$-coefficient
$(-1)^k\frac{(m+k)!}{m!}$. Moreover $\partial(1/H_{\rm eq})/\partial E_{m+k}=-q^{m+k}/R^2+O(q^{m+k+1})$. (b) In step (ii)$_m$, $p_m$ needs
$P_{\le m}$, which is known (from the initial block if $m\le k-1$, from (i)$_m$ at step $m-k$ otherwise). In step (i)$_{m+k}$, $e_{m+k}$ needs
$E_{\le m+k}$, which is known. The ellipse statement follows because $E_{R,Z}$ solves (BP5) (`check_basic.txt` (b)) and has these free data.
(c) $e_1=\frac{n-1}2R^{n-1}(1-R/r_e)$ (proof of Prop. 2.2), and (i)$_1$ with $\beta_{k,1}/\beta_k=\frac1{n-1}$ gives $P_1=-\frac Z2(1-R/r_e)$. ∎

*Machine check* (`code_B/jets_even.py`, exact rationals, output `jets_even.txt`) for $k=1,2,3,4$ ($n=4,6,8,10$), $(R,Z)\in\{(1,\frac35),(2,\frac73),(\frac54,\frac54)\}$,
all relations up to order 24:
(1) triangularity (perturbing higher support coefficients leaves lower radial coefficients unchanged): True;
(2) every relation affine in its new unknown, slopes exactly as in (b): True;
(3) ellipse free data reproduce all $E_j$, $P_j$ of $E_{R,Z}$: True;
(4) $E_1\mapsto E_1+\frac1{10}$ ($k\ge2$): a consistent formal pair to order 24 with $r_e\ne Z^2/R$. For example $k=2$, $(R,Z)=(1,\frac35)$:
$E_{0..4}=1,-\frac{11}{50},\frac{28}{625},\frac{13077}{125000},\dots$ vs. ellipse $1,-\frac8{25},-\frac{32}{625},-\frac{256}{15625}$;
(5) negative controls: wrong $C'$ breaks (i)$_0$; perturbing $P_2$ by $\frac1{100}$ breaks exactly (ii)$_2$ and (i)$_2$ first. Perturbing
$E_{k+1}$ breaks (ii)$_1$ and (i)$_{k+1}$ first, as the triangular structure predicts.

**Corollary 3.3 (infinite-order contact, conditional).** Let $n=2k+2\ge6$ and let the meridian be $C^\infty$ near the equator and the
poles. Then:
- [proved] $\partial K$ has infinite-order contact with $E_{R,Z}$ at the equator and at the poles iff $E_j=E_j^{\rm ell}$ for
  $j=1,\dots,k-1$, i.e. iff the contact at the equator has order $2k-2$. For $n=6$ this is iff $r_e=Z^2/R$, iff (2.1).
- [conditional on these $k-1$ identities] infinite-order contact itself.
- [failed] proving infinite-order contact from (BP5) by local jets alone, as Paper 95 does for $n=4$: Theorem 3.2(b) shows it is
  impossible for $k\ge2$.

**Remark 3.4 (the free data are global moments; no smoothness needed).** [proved] For every (BP5) body ($H\in C^k(0,1]$ by
Prop. 1.2), (0.1) and $I_{j-1}=I_j'/(2s(j-1))$ give $\mu_{k-i}$ as a linear combination of $(1/H)^{(l)}(1)$, $l\le i$, with nonzero top
coefficient. For example $\mu_{k-1}=\frac{C'}{2(k-1)}\big((2k-1)u(1)+u'(1)\big)$, $u=1/H$. So, given $(R,Z)$, the three lists
$(\mu_{k-1},\dots,\mu_1)$, $\big((1/H)^{(i)}(1)\big)_{i=1}^{k-1}$ and $(E_1,\dots,E_{k-1})$ (when defined) determine each other
triangularly. The $k-1$ missing identities are
$$\mu_j(K)=\mu_j(E_{R,Z}),\qquad \mu_j=\int_0^1\rho(\arcsin z)^{n-1}(1-z^2)^{j-1}dz=\int_0^{\pi/2}\rho(\varphi)^{n-1}\cos^{2j-1}\varphi\,d\varphi,\qquad j=1,\dots,k-1.\tag{3.1}$$

**Remark 3.5 (normalization).** (BP5) is $GL(n)$-invariant, and $\operatorname{diag}(R,\dots,R,Z)$ maps bodies of revolution to bodies
of revolution. So one may assume $R=Z=1$. The question then becomes: is every (BP5) body of revolution with $R=Z=1$ the unit ball?
For $n=6$ the missing identity is $r_e=1$, i.e. $\int_0^{\pi/2}\rho^5\sin\psi\,d\psi=1$.

**Remark 3.6 (why the local count is not the truth near ellipsoids).** At the ball, the linearization of (BP5) acts on even spherical
harmonics of degree $2m$ by $1+(n-1)\lambda_{2m}$, where $\lambda_{2m}=(-1)^m\frac{\Gamma(m+\frac12)\Gamma(\frac{n-1}2)}{\Gamma(\frac12)\Gamma(m+\frac{n-1}2)}$
are the Funk-transform multipliers. This vanishes only for $m=1$, the ellipsoidal directions, and the infinitesimal rigidity transfers
to every $E_{R,Z}$ by $GL(n)$-invariance. So the $k-1$ formal free parameters are not realized by solutions near ellipsoids. They are
removed by the global connection between the two endpoints, which the jets do not see. [proved at the linear level; the nonlinear
local statement near the ball is the theorem of ANRY21, see §7.]

## 4. Analytic meridians (target item 3, first half)

**Theorem 4.1.** Let $n=2k+2$ and let $K$ be a body of revolution solving (BP5) whose support function restricted to the
meridian plane is real-analytic in the normal angle on $[0,\pi/2]$. For example, this holds if $\partial M$ is a real-analytic curve
with nowhere vanishing curvature (the curvature at the two endpoints is positive by Props. 2.1, 2.2).
(a) [proved] $K$ is determined by $(R,Z,E_1,\dots,E_{k-1})$, equivalently by $R$, $Z$ and the moments $\mu_1,\dots,\mu_{k-1}$ (Remark 3.4).
(b) [proved] $K=E_{R,Z}$ iff the $k-1$ identities (3.1) hold. For $n=6$: iff $\int_0^{\pi/2}\rho^5\sin\psi\,d\psi=\frac13R^2Z(2R^2+Z^2)$,
iff $r_e=Z^2/R$.
(c) [conditional on (3.1)] analytic $\Rightarrow$ ellipsoid. For $n=4$ ($k=1$) there is no condition: this is Paper 95 Thm C(d).
*Proof.* By Theorem 3.2 the free data determine all $P_j$, the Taylor coefficients of $H$ at $s=0$. $H(s)=h(\arcsin s)$ is
real-analytic on $[0,1)$, so the identity theorem on the connected set $[0,1)$ determines $H$, hence $h$ on $[0,\pi/2)$, hence $K$. For (b),
$E_{R,Z}$ is analytic with the same $R,Z$, and its free data are $E_j^{\rm ell}$. ∎
*What fails.* Analyticity does not help count parameters: Theorem 3.2 is purely formal. To get (c) unconditionally one has to show
that the connection between the germs at $s=0$ and $s=1$ (one analytic function on $[0,1]$, not two independent germs) forces the
free data. This is a nonlinear eigenvalue-type problem on the whole interval. Near ellipsoids ANRY21 settles it (Remark 3.6, §7).
[failed: not settled in general here]

**Remark 4.2 (the free parameters are not removed by divergence).** [proved at the linear level] Could the formal pairs with
non-elliptic free data be divergent series, so that analyticity alone kills them? Not at the linear level. Linearize Theorem 3.2 at the
ball ($R=Z=1$). There the Legendre map is the identity to first order, $\delta e_j=(n-1)\delta E_j$, $\delta p_j=(n-1)\delta P_j$. With
$A(x)=\sum\delta E_jx^j$ ($x=q=\cos^2\alpha$), $B(x)=\sum\delta P_jx^j$ ($x=t=\sin^2\alpha$) and $\lambda=(n-1)P_k(0)$, the relations become,
up to constant terms proportional to $\delta C'$ (they account for the $\delta Z$ direction and add one dimension),
$$P_k(x\partial_x)B=-\lambda A,\qquad P_k(-(1-x)\partial_x)A=-\lambda B,$$
so $P_k(x\partial)P_k(-(1-x)\partial)A=\lambda^2A$. This is a linear ODE of order $2k$ with polynomial coefficients, Fuchsian at $x=0$: the
$\theta^{2k}$-coefficient of $x^kL$, $\theta=x\partial$, is $(-1)^k(1-x)^k$. The indicial roots at $0$ are $0,1,\dots,k-1$ and
$\frac12,\frac32,\dots,k-\frac12$. For $k=2$, $x^2L=P_2(\theta-2)\,[(1-x)^2\theta(\theta-1)-3x(1-x)\theta+\frac34x^2]-\lambda^2x^2$, with roots
$\{0,1,\frac12,\frac32\}$. So the $k$-dimensional formal family converges for $|x|<1$ (Fuchs), i.e. for all normal angles except the pole.
The obstruction is the *connection* condition $B(x)=A(1-x)$: one function, seen from the two ends. At the linear level it leaves only
the degree-0 and degree-2 harmonics (Remark 3.6). At $x=1$ (the polar normal; $y=1-x$, $-(1-x)\partial_x=y\partial_y$) the indicial roots are
$0,\dots,k-1$ and $-\frac12,\dots,-k+\frac12$. So a linear free solution that is not elliptic continues from the equatorial normal to a
support perturbation that blows up at the polar normal. [numerical] `code_B/check_linear.txt`: for $k=2,3$ the exact recursion with
$E_1=\varepsilon=10^{-12}$ reproduces these linear relations up to $O(\varepsilon)$ (relative differences $\le10^{-10}$). The linear coefficients $\delta E_j/\varepsilon$
grow polynomially ($k=2$: $1,1.5,2.5,3.48,4.41,5.28$), consistent with radius exactly $1$. The nonlinear analogue of this
connection problem is exactly what (3.1) encodes. It is not an ODE continuation, because the Legendre map couples different boundary
points.

## 5. Radon meridians (target item 3, second half)

$M$ is a *Radon body* if $M^\circ$ is a dilate of $M$ rotated by $\pi/2$. For $M$ symmetric in both axes this is the planar case
of (BP5) (Paper 95 Thm C(e)): $H(s)\,u(s)=RZ$, where $u(s):=\rho(\text{elevation }\arcsin s)$, so $g=u^{n-1}$ and $u(0)=R$, $u(1)=Z$.
For $n=4$, Paper 95 Thm C(e) proves Radon $\Rightarrow$ ellipsoid. Put $w(x)=(1-x^2)^{\frac{n-4}2}$, $\beta=\int_0^1w$, $\kappa=\beta R^{n-2}$.

**Lemma 5.1 (reduction, every $n\ge3$).** [proved] A body of revolution with Radon meridian solves (BP5) iff
$$u(s)=T[u](s):=\kappa^{-1}\int_0^1u(sx)^{n-1}w(x)\,dx\qquad(0\le s\le1).$$
*Proof.* Paper 95 Lemma `lem:section` gives $A=c_n\int_0^1g(sx)w(x)dx$. Then $H\cdot A=C$ with $H=RZ/u$, and $s=0$ gives $C=c_n\beta R^{n-1}Z$. ∎

**Lemma 5.2 (the ellipse family, including its hyperbolic continuation).** [proved] Let $u_b(s)=(R^{-2}+bs^2)^{-1/2}$. For every
$b\in\mathbb R$ and $s_1\in(0,1]$ with $R^{-2}+bs_1^2>0$, $u_b=T[u_b]$ on $[0,s_1]$.
*Proof.* For $b>-R^{-2}$, $u_b$ is $u$ for the Radon body $E_{R,Z_b}$ with $Z_b=(R^{-2}+b)^{-1/2}$ ($E_{R,Z}$ solves (BP5); Lemma 5.1).
For fixed $s$, both sides are real-analytic in $b$ on the interval $\{R^{-2}+bs^2>0\}$, because the integrand
$(R^{-2}+bs^2x^2)^{-\frac{n-1}2}$ has base $\ge\min(R^{-2},R^{-2}+bs^2)>0$. ∎ (Checked numerically, `code_B/radon_roots.txt` (4):
$n=3,\dots,10$, both signs of $R^{-2}+b$, $|T[u_b]-u_b|\le4\cdot10^{-31}$ for $n\ge4$ and $\le10^{-17}$ for $n=3$, where the weight is singular.)

**Lemma 5.3 (no interior running extremum).** [proved] Let $u>0$ be continuous on $[0,1]$ with $u(0)=R$ and $u=T[u]$, and put
$b(s)=(u(s)^{-2}-R^{-2})/s^2$ on $(0,1]$. If $b(s_1)=\sup_{(0,s_1]}b$ or $b(s_1)=\inf_{(0,s_1]}b$ for some $s_1$, then $b\equiv b(s_1)$ on
$(0,s_1]$. Moreover $b\ge-R^{-2}$ on $(0,1]$ for every convex $M$.
*Proof.* Let $b(s_1)=\sup$ and $v=u_{b(s_1)}$, which is defined on $[0,s_1]$ since $R^{-2}+b(s_1)s^2\ge\min(R^{-2},u(s_1)^{-2})>0$. Then
$u\ge v$ on $[0,s_1]$ with equality at $s_1$. If $u\ne v$ somewhere in $(0,s_1)$, then by continuity and $w>0$ on $(0,1)$,
$u(s_1)=T[u](s_1)>T[v](s_1)=v(s_1)$ (Lemma 5.2), a contradiction. The infimum case is the same with the inequalities reversed. Convexity:
the support line $x_1=R$ gives $\rho(\varphi)\cos\varphi\le R$, i.e. $u^2(1-s^2)\le R^2$, i.e. $b\ge-R^{-2}$. ∎

**Theorem 5.4 (Radon meridians, every $n\ge3$, one-point regularity).** [proved] Let $K\subset\mathbb R^n$, $n\ge3$, be a body of
revolution with Radon meridian solving (BP5). If $b_0=\lim_{s\to0}b(s)$ exists, then $K=E_{R,Z}$. This holds in particular if $\partial M$
is twice differentiable at $(R,0)$, with $b_0=-(1-R\kappa_e)/R^2$.
*Proof.* Suppose $b(s_1)>b_0$. Then $b$, extended by $b(0)=b_0$, attains its maximum over $[0,s_1]$ at some $s_2\in(0,s_1]$. Lemma 5.3
gives $b\equiv b(s_2)$ on $(0,s_2]$, so $b_0=b(s_2)\ge b(s_1)>b_0$, which is absurd. The case $b(s_1)<b_0$ is symmetric. So $b\equiv b_0$,
$u=u_{b_0}$, and $u(1)=Z$ gives $b_0=Z^{-2}-R^{-2}$: $M$ is the ellipse. If $\partial M$ is twice differentiable at $(R,0)$, then
$\rho^2=R^2+(1-R\kappa_e)y^2+o(y^2)$ with $y=Rs+o(s)$, so $b\to-(1-R\kappa_e)/R^2$. ∎

For even $n$ the regularity hypothesis can be removed.

**Proposition 5.5 (the Radon ODE).** [proved] Let $n=2k+2$. A continuous solution of $u=T[u]$ has $u\in C^k(0,1]$ and solves
$$P_k(\delta)\,u=P_k(0)\,R^{-2k}\,u^{2k+1}\qquad(0<s\le1),\tag{5.1}$$
an autonomous ODE of order $k$ in $\tau=-\log s^2\in[0,\infty)$, where $\delta=-\frac d{d\tau}$, with equilibrium $u\equiv R$. Along every
continuous solution, $(u,\delta u,\dots,\delta^{k-1}u)\to(R,0,\dots,0)$ as $s\to0$. The linearization $u=R(1+\varphi)$, $\varphi=s^\nu$, gives
the characteristic equation
$$Q_k(\nu):=\prod_{j=0}^{k-1}(\nu+2j+1)-(2k+1)!!=0,$$
whose roots satisfy $\operatorname{Re}\nu\le2$, with equality only at the simple root $\nu=2$ (the ellipse mode). The only other real root
is $<-1$.
*Proof.* (5.1) is Prop. 1.2 with $g=u^{n-1}$, $1/H=u/(RZ)$, $2C'/(RZ)=2\beta_kR^{n-2}$ and $\beta_k=(k-1)!/(2P_k(0))$. Convergence: with
$\tilde I_j(s)=\int_0^1G(sx)(1-x^2)^{j-1}dx$, $G=u^{n-1}$, we have $u=\kappa^{-1}\tilde I_k$ and $\delta\tilde I_j=(j-1)\tilde I_{j-1}-(j-\frac12)\tilde I_j$
for $j\ge2$, which follows from $I_j'=2s(j-1)I_{j-1}$. So $\delta^iu$ ($i\le k-1$) is a fixed linear combination of
$\tilde I_k,\dots,\tilde I_{k-i}$, and $\tilde I_j(s)\to G(0)\beta_j$. For $G\equiv1$ the same combinations give $\delta^i(\text{const})=0$. Roots:
for $\operatorname{Re}\nu\ge-1$, $|\prod(\nu+2j+1)|\ge\prod(\operatorname{Re}\nu+2j+1)$, with strict inequality if $\operatorname{Im}\nu\ne0$, and
$=(2k+1)!!$ forces $\operatorname{Re}\nu\le2$. Roots with $\operatorname{Re}\nu<-1$ satisfy this trivially. On $(-1,\infty)$ the product
increases strictly from $0$ to $\infty$, so $2$ is the only real root $>-1$, it is simple ($Q_k'(2)>0$), and $\nu=-1$ is not a root. ∎

**Theorem 5.6 (even $n$ with the root condition).** [proved, using the classical stable manifold theorem] Let $n=2k+2$ and assume
$$\text{RC}_k:\quad \nu=2\ \text{is the only root of }Q_k\text{ with }\operatorname{Re}\nu\ge0 .$$
Then every (BP5) body of revolution in $\mathbb R^n$ with Radon meridian is $E_{R,Z}$. No regularity is assumed.
RC$_k$ holds exactly for $1\le k\le11$ among $k\le60$, i.e. for $n=4,6,\dots,24$ (exact Routh–Hurwitz count, cross-checked by
40-digit roots: `code_B/radon_roots.txt`). Examples: $k=2$, roots $\{2,-6\}$; $k=3$, $\{2,\frac{-11\pm i\sqrt{59}}2\}$; $k=11$, second-largest
real part $-0.168$. RC$_k$ fails for $12\le k\le60$: at $k=12$ the pair $0.0113\pm4.836i$ enters, and a second pair enters at $k=56$.
*Proof.* In $\tau$-time the eigenvalues are $-\nu/2$. Under RC$_k$ the equilibrium is hyperbolic with a one-dimensional stable
subspace (eigenvalue $-1$). The local stable manifold is a $C^1$ curve, and it is the set of points whose forward orbits stay in a
small neighbourhood and converge to the equilibrium. Its two branches are the orbits of $u_b$, $b>0$ and $b<0$ (each sign is one orbit:
$u_b(s)=u_{\pm1}(\sqrt{|b|}\,s)$ is a $\tau$-shift). These orbits converge to the equilibrium with $u_b-R$ of sign $-b$, so they lie on
opposite branches. By Prop. 5.5, the orbit of $u$ converges, so $u=u_b$ near $s=0$ for some $b$, and Theorem 5.4 applies. ∎

**Theorem 5.7 (even $n$ without the root condition).** [proved, using Perron's theorem as stated in Coddington–Levinson, *Theory
of ODEs*, Ch. 13 §4: for $x'=Ax+f(x)$ with $f(x)=o(|x|)$, a solution $x\not\equiv0$ with $x(\tau)\to0$ has $\lim\frac1\tau\log|x(\tau)|$
equal to the real part of an eigenvalue of $A$; not re-derived here] Let $n=2k+2$ and assume only that $Q_k$ has no purely imaginary
root. This holds for every $k\le60$, by the exact gcd test for $k\le30$ and Routh arrays without zero pivots for $k\le60$. Then every
(BP5) body of revolution in $\mathbb R^n$ with Radon meridian is $E_{R,Z}$.
*Proof.* Let $x(\tau)$ be the phase-space orbit of $u$ relative to the equilibrium. It converges to $0$ (Prop. 5.5). If $x\equiv0$, then
$K$ is a ball. Otherwise Perron gives $\mu=\lim\frac1\tau\log|x|$, with $\mu=\operatorname{Re}\lambda<0$ for an eigenvalue $\lambda$. Variation of
constants with $|f(x)|\le C|x|^2\le Ce^{2(\mu+\varepsilon)\tau}$, applied separately to the spectral projections of $A$, gives
$x(\tau)=e^{A\tau}c+O(e^{(\mu-\eta)\tau})$ for some $\eta>0$ and $0\ne c\in E_\mu$, the sum of generalized eigenspaces with real part $\mu$.
(Levels slower than $\mu$ must have zero coefficient. Faster levels and the unstable part are $O(e^{(\mu-\eta)\tau})$.) By Prop. 5.5,
$\mu\ge-1$.
- If $\mu=-1$, then $E_\mu$ is the ellipse line (the eigenvalue $-1$ is simple), so $u-R=a\,s^2+O(s^{2+2\eta})$ ($e^{-\tau}=s^2$). Hence
  $b(s)\to-2a/R^3$ exists, and Theorem 5.4 applies. (This case also covers Theorem 5.6: under RC$_k$, $-1$ is the only stable level.)
- If $\mu>-1$, all eigenvalues of real part $\mu$ are non-real. The $u$-component $\varphi$ of $e^{A\tau}c$ is a nonzero solution of the
  scalar linearized equation of the form $e^{\mu\tau}\sum_j\operatorname{Re}(q_j(\tau)e^{i\omega_j\tau})$ with $\omega_j>0$. A nonzero
  trigonometric polynomial with no constant term (mean $0$, positive mean square) takes values $\ge\varepsilon_0>0$ on a set of positive
  density. Hence $u-R\ge c\,e^{\mu\tau_l}$ along a sequence $\tau_l\to\infty$ with $c>0$, and
  $b=(u^{-2}-R^{-2})e^{\tau}\le-c'e^{(1+\mu)\tau_l}\to-\infty$. This contradicts $b\ge-R^{-2}$ (Lemma 5.3). ∎

*Remarks.* (1) For $k\ge12$ the local analysis at the equator is not rigid: the stable manifold has dimension $\ge3$. The extra,
oscillating modes are killed by convexity alone, through the support-line bound $b\ge-R^{-2}$. (2) For general $k$, the
assumption is that $\Theta_k:=\sum_{j<k}\arctan\frac{y_k}{2j+1}\notin2\pi\mathbb Z$, where $y_k>0$ solves $\prod_{j<k}(y^2+(2j+1)^2)=((2k+1)!!)^2$.
This is a single explicit number per $k$. (3) For odd $n$, $u=T[u]$ is not an ODE, and only Theorem 5.4 is available. In particular,
for $n=5$, Radon plus twice differentiability at the equator implies an ellipsoid. [proved]

## 6. Computations (evidence only; all in `code_B/`, each output < 11 kB)

| script → output | what is checked | result |
|---|---|---|
| `check_basic.py` → `.txt` | (a) Lemma 1.1, sympy, $k\le5$; (b) $E_{R,Z}$ solves (0.1), $n=4,6,8,10$, two aspect ratios, 4 values of $s$; (c) $r_e=Z^2/R$ and $\mu_k=C'/R$ for $E_{R,Z}$, $n=6,\dots,12$; (d) Prop. 2.1 formula for $E_{R,Z}$, $n=5,\dots,12$ | (a) exact; (b) rel. error $\le2\cdot10^{-31}$; (c) $\le10^{-40}$; (d) $\le10^{-14}$ |
| `jets_even.py` → `.txt` | Theorem 3.2 in exact rationals, $k=1..4$, orders $\le24$, three $(R,Z)$: triangularity, pivots, ellipse reproduction, consistent non-ellipse formal pairs, negative controls | all as predicted |
| `radon_roots.py` → `.txt` | RC$_k$ by Routh–Hurwitz (exact), $k\le60$; 40-digit roots, $k\le40$; imaginary-axis roots (exact gcd), $k\le30$; Lemma 5.2 for $n=3..10$ incl. $R^{-2}+b\le0$ | RC$_k$ iff $k\le11$; no imaginary roots; $|T[u_b]-u_b|\le4\cdot10^{-31}$ |
| `check_linear.py` → `.txt` | Remark 4.2: first-order part of the exact recursion at the ball vs. the linear Fuchsian relations, $k=2,3$ | agreement to $O(\varepsilon)$ |
| `check_endpoints.py` → `.txt` | Lemma 2.0/Prop. 2.1 identity $A'(1)/A(1)=(3-n)+(n-4)\mu'/\mu$ and Prop. 2.2 expansion for non-ellipsoidal bodies ($x^2/R^2+y^2/Z^2+\varepsilon x^2y^2=1$, $n=3..7$, three bodies); bound $b\ge-R^{-2}$ | (a) $\le6\cdot10^{-17}$ (one-sided numerical derivative); (b) converges at rate $s^2$; (c) true |

Perturbation tests: in `jets_even.txt` (4b), perturbing a determined coefficient of an ellipse by $\frac1{100}$ breaks (BP5) first at
exactly the orders predicted by the triangular structure. Perturbing the free coefficient $E_1$ ($k\ge2$) breaks nothing, at any order
up to 24. This is the content of Theorem 3.2.

## 7. Literature and novelty (web/arXiv search, Dec 2026)

- *The plane*: (BP5) has non-elliptic solutions bounded by Radon curves (Day 1947; recalled in ANRY21 §1).
- *Alfonseca–Kim 2015* (Canad. J. Math., "On the local convexity of intersection bodies of revolution"). For symmetric convex bodies
  of revolution, the intersection body has the same asymptotic behaviour near the equator as the ball. Double intersection bodies are
  close to ellipsoids in high dimension, and there are results on local convexity at the equator for star bodies of revolution. It does
  not treat (BP5). Paper 95 uses its Thm 3.5 for Theorem B. Prop. 2.1(a) above gives Theorem B for every $n\ge5$ without it, through
  the explicit coefficient $r_e$.
- *ANRY21* (Alfonseca, Nazarov, Ryabogin, Yaskin, Adv. Math. 390 (2021), arXiv:2101.08384). For every $n\ge3$, an origin-symmetric
  convex body solving (BP5) (or BP8) that is sufficiently close to the ball in the Banach–Mazur distance is an ellipsoid. The proof is
  a contraction argument on spherical harmonics with the same multipliers $\lambda_{2m}$ as in Remark 3.6. By $GL(n)$-invariance it
  covers bodies of revolution near any $E_{R,Z}$. The same authors' survey on analysis near the unit ball presents this result and has
  nothing specific to (BP5) for bodies of revolution. A 2024 workshop abstract by the same group announces a local solution of the
  dual problem near the ball.
- *Paper 95* (this repository): $\mathbb R^4$ (Theorem C, including Radon in C(e) and analytic in C(d)), faces (Theorem A), strict
  convexity (Theorem B). Its Remark `rem:stops`(2) predicts, without proof, the formal count "$k-1$ free coefficients" for $n=2k+2\ge6$.
- We found no published treatment of (BP5) for bodies of revolution in dimensions $\ge5$ beyond these. As far as the search shows, the
  following are new: the Euler factorization of $D_k$ and the Euler form (1.1); the equatorial coefficient $r_e$ as a moment ratio
  ($n\ge5$); the product identity $r_er_p=RZ$ ($n\ge3$); the proof and exact pivots of the formal count (Theorem 3.2), which shows that
  Paper 95's jet method cannot close for $n\ge6$; and the Radon results of §5 for $n\ge5$. All of this is unaudited.

## 8. Claims ledger

| # | claim | dimension | tag |
|---|---|---|---|
| L1.1 | $D_k[s^{2k-1}W]=2P_k(\delta)W$ | $n=2k+2$ | [proved] (+ sympy $k\le5$) |
| P1.2 | Euler form (1.1); $H\in C^k(0,1]$, $h\in C^k(0,\pi)$; converse | even $n\ge4$ | [proved] |
| P2.1 | $h=R\cos\beta+\frac{r_e}2\beta^2+o(\beta^2)$, $r_e=(n-4)R(\mu'/\mu-1)\in(0,\infty)$; no ridge; strict convexity without AK15 | $n\ge5$ | [proved] |
| P2.1(b) | curvature radius at the equator $=r_e$ if $\partial M$ is twice differentiable there | $n\ge5$ | [proved] |
| P2.2 | $h=Z\cos\alpha+\frac{RZ\kappa_e}2\alpha^2+o(\alpha^2)$; $r_er_p=RZ$ | $n\ge3$ | [proved] |
| C2.3 | ellipse radii $Z^2/R$, $R^2/Z$ $\iff$ (2.1) | $n\ge5$ | [proved]; (2.1) itself open |
| T3.2 | formal jet space $\cong\mathbb R^{k-1}$ over $(R,Z)$; explicit pivots; non-ellipse formal pairs exist | $n=2k+2\ge6$ | [proved] (+ exact check to order 24, $k\le4$) |
| T3.2' | closing the jet recursion from $(R,Z)$ alone, as for $n=4$ | $n\ge6$ | [failed]: impossible |
| C3.3 | infinite-order contact $\iff E_j=E_j^{\rm ell}$, $j<k$ ($n=6$: $\iff r_e=Z^2/R$) | $n=2k+2\ge6$ | [proved] equivalence; contact [conditional on (3.1)] |
| R3.4 | free data $\leftrightarrow$ moments $\mu_1..\mu_{k-1}$, with no smoothness | even $n$ | [proved] |
| R3.6 | infinitesimal rigidity at every $E_{R,Z}$ within bodies of revolution | $n\ge3$ | [proved] (linear level) |
| T4.1 | analytic solution determined by $(R,Z,\mu_1..\mu_{k-1})$; $=E_{R,Z}$ iff (3.1) | $n=2k+2$ | [proved]; ellipsoid [conditional on (3.1)] |
| T5.4 | Radon + $\lim_{s\to0}b(s)$ exists (e.g. $\partial M$ twice differentiable at the equator) $\Rightarrow$ ellipsoid | $n\ge3$ (incl. odd) | [proved] |
| T5.6 | Radon $\Rightarrow$ ellipsoid, no regularity | $n=6,8,\dots,24$ | [proved] via the classical stable manifold theorem |
| T5.7 | Radon $\Rightarrow$ ellipsoid, no regularity | $n=2k+2$, $k\le60$ (all even $n\le122$) | [proved] modulo Perron's theorem (Coddington–Levinson Ch. 13 §4, cited with hypotheses) |
| T5.7' | same for all even $n$ | $n=2k+2$, $k>60$ | [conditional on $Q_k$ having no imaginary root] |
| — | general (non-Radon) $C^\infty$ or analytic solutions are ellipsoids | $n\ge6$ | open; reduced to (3.1) |

Secondary results. *Odd $n=5$*: Props. 2.1 and 2.2 give $r_e=R(\mu'/\mu-1)$, $\mu=\int_0^1g\sqrt{1-z^2}$,
$\mu'=\int_0^1g/\sqrt{1-z^2}$, and $r_er_p=RZ$. With Theorem B (strict convexity, here without AK15) and Theorem 5.4 (Radon + one-point
regularity) these are all [proved]. *Lemma F* ($n=4$) was not attempted within the time box. The only observation made here is
that it is the $k=1$ instance of the same global connection problem as (3.1). For $n=4$ the jets are rigid, and what remains is flat
perturbations.

## 9. The smallest missing lemma

**Lemma M$_6$ (one scalar identity in $\mathbb R^6$).** Every (BP5) body of revolution in $\mathbb R^6$ normalized by $R=Z=1$
(Remark 3.5) satisfies
$$\int_0^{\pi/2}\rho(\psi)^5\sin\psi\,d\psi=1,\qquad\text{equivalently}\qquad r_e=1,\qquad\text{equivalently}\qquad h''(\tfrac\pi2)=0$$
(for unnormalized $K$: $\int_0^{\pi/2}\rho^5\sin\psi\,d\psi=\frac13R^2Z(2R^2+Z^2)$, i.e. $r_e=Z^2/R$; the last form requires $h\in C^2$ at the
equatorial normal).

With M$_6$, Corollary 3.3 gives infinite-order contact for meridians that are $C^\infty$ near the poles and the equator, and
Theorem 4.1 gives: *every analytic (BP5) body of revolution in $\mathbb R^6$ is an ellipsoid*. The smooth, non-analytic case would
then still need the analogue of Lemma F. For $n=2k+2$ the missing statement is the $k-1$ moment identities (3.1). Equivalently, the
support function has contact of order $2k-2$ with $E_{R,Z}$ at the equatorial normal.

Why this is the right size: Theorem 3.2 shows that nothing local at the two endpoints implies M$_6$. Remark 3.6 and ANRY21 show that
M$_6$ holds near the ball. The linear integral identities we tried reduce either to tautologies or to the moment relations (0.1)
themselves. Examples are pairing (BP5) with test functions and using self-adjointness of the Funk transform, e.g.
$(n-1)C\int_{S^{n-1}}\rho_{K^\circ}=|S^{n-2}|\int_{S^{n-1}}\rho_K^{n-1}$. So M$_6$ seems to need a genuinely nonlinear or global input.
Candidates are a Blaschke–Santaló-type equality argument (Paper 95 Conjecture S would imply it), or a monotonicity along the conjugacy
map of `constructor_A.md` Remark 3.7 (as for Lemma F).
