Curated by Paata Ivanisvili

# N114, the global question: reduction to a finite verification (note A4)

Constructor A, 22 December 2026. Continues `constructor_A.md` [A1], `constructor_A2.md` [A2], `constructor_A3.md` [A3]. Time at the end of the file.

**Status. This is not yet a proof of N114.** Proved here: Theorem 9, which reduces the statement "every origin-symmetric convex body $K\subset\mathbb R^3$ with constant perimeters of central sections is a ball" to (P) two bounds for *planar* convex curves of perimeter $2\pi$ and (Q) three inequalities for explicit functions of two variables; and the reduction of (P) to explicit formulas and to a maximum over polygons with a few vertices (Section 6).
In floating point (P) and (Q) hold on fine grids, also after the planar bounds are weakened by $0.02$ and $0.04$ (Section 7). Missing: rigorous error bounds for these two finite computations (Section 8). The sign of $\mathcal T(K)$ is not used; the weaker inequality $\mathcal T(K)\ge-cD$ is not needed either.

**The idea.** For $\mathrm{per}_K\equiv2\pi$ both $\mathrm{per}_K$ and its Laplacian in $u$ are known. We integrate both equations against $R^{-1}w$, $w=\rho_K-1$ ($R$ the Funk transform), and add all identities that hold for every body: total derivatives along great circles, divergence identities on $S^2$, and the null-Lagrangian identity for the determinant of the curvature. The result is a sum over the points $\theta\in S^2$ of an expression that is linear in $1,Q,\det Q$ ($Q\ge0$ the curvature tensor), with coefficients that depend on $\rho(\theta)$, $|\nabla\log\rho(\theta)|$ and on one nonlocal object, the function
$A_\theta(\varphi)=\int(\rho-\rho(\theta))\,dr/|\sin r|$ over the section of $K$ by the plane through $\theta$ with direction $\varphi$. Constants in $\varphi$ do not matter, so only the oscillation of $A_\theta$ enters. All these sections are convex curves *of the same perimeter $2\pi$ through the same point*, so the oscillation is bounded by a planar extremal problem. A linear program finds multipliers for which the expression is $\ge t\,|\nabla\log\rho|^2$, $t>0$. Then $\nabla\rho=0$.

## 1. Notation

$\rho=\rho_K=e^y$, $v=\nabla y$, $X=|v|^2$, $e_1=v/|v|$, $e_2\perp e_1$ in $\theta^\perp$. $Q=g+v\otimes v-\nabla^2y=\rho(\nabla^2p+pg)$, $p=1/\rho$; convexity is $Q\ge0$. For $u\perp\theta$ let $\tau$ be the direction of $C_u=S^2\cap u^\perp$ at $\theta$, $\psi$ the angle from $e_1$ to $\tau$, $c=\cos\psi$, $s=\sin\psi$, $\xi=\sqrt X\,c=y_\tau$, $C=\sqrt{1+\xi^2}$, $Q_{\tau\tau}=c^2Q_{11}+s^2Q_{22}+2csQ_{12}$, $Q_{\tau2}=cQ_{12}+sQ_{22}$.
$m[\cdot]$ is the mean over $\psi$. A priori bounds [A2, (1.3), (1.4)]: $\mu_*=0.56\le\rho\le M_*=\sqrt{\pi^2/4-1}$, hence $1+X\le\rho^2/\mu_*^2$ (the supporting planes have distance $\ge\mu_*$ from $0$).

Identities for a smooth origin-symmetric convex body and every $u$:
- (1.1) $\mathrm{per}_K(u)=\int_{C_u}\rho\,C\,dt$.
- (1.2) $\Delta_u\mathrm{per}_K(u)=\int_{C_u}\rho\{Xs^2C^{-1}+C^{-3}[Q_{\tau\tau}+2XsQ_{\tau2}-\det Q]\}dt$ ([A3], Lemma 1 and Remark 2).
- (1.3) $\int_{C_u}\big[G_t\,\xi+G_\xi(1+\xi^2-Q_{\tau\tau})\big]dt=0$ for every smooth $G(t,\xi)$, taken at $(y,y_\tau)$, because the integrand is $\partial_\tau G(y,y_\tau)$. With $G=\rho\xi/C$: $\mathrm{per}_K(u)=\int_{C_u}\rho C^{-3}Q_{\tau\tau}dt$.

## 2. Pairing with $R^{-1}w$

For a Lipschitz even $w$ let $A^w_\theta(\varphi)=\int_{-\pi/2}^{\pi/2}\big(w(\cos r\,\theta+\sin r\,e_\varphi)-w(\theta)\big)\frac{dr}{|\sin r|}$, where $e_\varphi=\cos\varphi\,e_1+\sin\varphi\,e_2$; it is $\pi$-periodic in $\varphi$. For $Z=\sum_{m\ge0}(a_m\cos2m\psi+b_m\sin2m\psi)$ put $\widehat Z(\varphi)=\sum_{m\ge1}m(a_m\cos2m\varphi+b_m\sin2m\varphi)$.

**Lemma 1.** Let $w\in C^\infty_{\rm even}(S^2)$, $k=R^{-1}w$, and let $Z(\theta,\psi)$ be smooth and $\pi$-periodic in $\psi$. Then
$$\int_{S^2}k(u)\int_{C_u}Z\,dt\,du=\int_{S^2}\Big\{m[Z]\,w+\frac1\pi\int_0^\pi A^w_\theta\,\widehat Z\,d\varphi\Big\}d\sigma(\theta).$$
*Proof.* The left side is $\int_{S^2}\int_{S^2\cap\theta^\perp}Zk\,du\,d\sigma$. The constant mode gives $m[Z]Rk=m[Z]w$. For the mode $\cos(2m\cdot)$ of the direction of $u$, [A3], proof of Lemma 2 ($n=3$, $s=-2$), gives $\int\cos(2m\varphi_u)k\,du=c_0I_m\int(w(x)-w(\theta))\cos(2m\varphi_x)\sin^{-2}r\,d\sigma(x)$, where $I_m$ is the finite part of $\int_0^{2\pi}\cos2m\varphi\cos^{-2}\varphi\,d\varphi$. From $2\cos2m\varphi\cos2\varphi=2\cos2m\varphi(2\cos^2\varphi-1)$ we get $I_{m+1}+I_{m-1}=-2I_m$ ($m\ge1$), $I_0=0$, $I_1=4\pi$, so $I_m=(-1)^{m+1}4\pi m$; $c_0=-1/(8\pi^2)$ by the harmonic $w=\sin^2r\cos2\varphi$ (where $R^{-1}w=-w/\pi$).
So the integral is $(-1)^m\frac m\pi\int_0^\pi A^w_\theta\cos2m\varphi\,d\varphi$. The direction of $u$ and $\tau$ differ by $\pi/2$, which gives the factor $(-1)^m$ again. The sine modes follow by rotation. ∎

**Lemma 2.** For smooth $K$, even $w\in C^\infty$, and $h=h(y)$ smooth, let
$Z_h=\frac12h'X^2s^2c^2+2hX[(X+Q_{22}-Q_{11})s^2c^2+Q_{12}sc(c^2-s^2)]-\frac12hXc^2(1+Xs^2-s^2Q_{11}-c^2Q_{22}+2scQ_{12})$. Then
$$\int_{S^2}\Big\{\frac w{16}\big[h'X^2+hX(4+3X-3Q_{11}-Q_{22})\big]+\frac1\pi\int_0^\pi A^w_\theta\widehat{Z_h}\,d\varphi\Big\}d\sigma=0.$$
*Proof.* Let $f'=h$ and $\Psi=\frac12f(t)\xi^2$, $I(u)=\int_{C_u}\Psi(y,y_\tau)dt$, $k=R^{-1}w$. By [A3], Lemma 1, $(\Delta+2)I=\int_{C_u}(Z_h-f\det H+fX)\,dt$, $H=\nabla^2y$. On the other hand $\int I(\Delta+2)k=\int I\,\mathcal C^{-1}w=\int\frac12f\,\mathrm{cof}(\nabla^2w+wg)(v,v)$ by [A3], (1.2). With the rotation $J$ by $\pi/2$ in the tangent plane, $\mathrm{cof}(\nabla^2w)(v,v)=\nabla^2w(Jv,Jv)$, $fJv=J\nabla F$ ($F'=f$) is divergence free, $\nabla_{Jv}(Jv)=-\mathrm{cof}(H)v$ and $\mathrm{div}\,\mathrm{cof}H=-v$. Integration by parts gives
$\int f\nabla^2w(Jv,Jv)=-\int w\{hXH_{22}+2f\det H-fX\}$. So the right side is $\int w\{fX-f\det H-\frac12hXH_{22}\}$. The terms with $f$ cancel against $m[\cdot]w$ of the left side; $m[Z_h]+\frac12hXH_{22}$, $H_{22}=1-Q_{22}$, is the bracket divided by $16$. ∎

## 3. Local identities

For smooth $K$ and smooth $\Phi(y,X)$, $g(y,X)$:
- (3.1) $\int[\Phi_yX+\Phi(2+X-Q_{11}-Q_{22})+2\Phi_XX(1+X-Q_{11})]d\sigma=0$ (divergence of $\Phi v$; $\Delta y=2+X-\mathrm{tr}Q$, $\nabla X=2Hv$).
- (3.2) $\int\partial_X(Xg)\det Q\,d\sigma=\int\{\frac12g(Q_{11}+Q_{22})+\frac12XQ_{22}[2g+g_y+2(1+X)g_X]\}d\sigma$.

*Proof of (3.2).* $q=\nabla^2p+pg_0$, $T=(\mathrm{tr}q)g_0-q$ is divergence free, $\nabla p=-pv$, $Hv=(1+X)v-\rho qv$, $Tq=\det q\,g_0$, $T(v,v)=Xq_{22}$. For $F=\rho^2g$ the divergence of $F\,T\nabla p$ is $-pXq_{22}[F_y+2(1+X)F_X]+2(F+XF_X)\det q-pF\,\mathrm{tr}q$. Integrate and use $q=pQ$. ∎

## 4. The combined identity

Let $w=\rho-1$, $\mu\in\mathbb R$; let $h,g_1,\dots,g_J$ be smooth functions of $y$, and $F=F(y,X)$, $e=e(y,X)$ smooth. Put $\gamma_j=c^2\xi^{2j-2}[(2j+1)C^{-2j}-2j\xi^2C^{-2j-2}]$. We use (1.1) and (1.2) with $\mathrm{per}_K=\int\rho C^{-3}Q_{\tau\tau}$ subtracted, (1.3) with $G=\sum g_j(t)\xi^{2j+1}(1+\xi^2)^{-j}$, Lemma 2 with $h$, (3.1) with $\Phi=\frac12\rho w+XF$, and (3.2) with $g=\rho w\,m[\tfrac2{C(1+C)}]+Xe$. Everything is divisible by $X$, except one term with a sign. Let
- $z_0=-\rho s^2C^{-1}+\mu\rho\frac{c^2}{1+C}+\frac12h'Xs^2c^2+2hXs^2c^2-\frac12hc^2(1+Xs^2)+\sum_j[g_j'c^2\xi^{2j}C^{-2j}+g_j\gamma_jC^2]$,
- $z_{11}=-\frac32hs^2c^2-\sum g_j\gamma_jc^2$, $\quad z_{22}=-2\rho s^2C^{-3}+h(2s^2c^2+\frac12c^4)-\sum g_j\gamma_js^2$,
- $z_{12}=-2\rho scC^{-3}+h[2sc(c^2-s^2)-c^3s]-2\sum g_j\gamma_jcs$, $\quad z_d=-\rho c^2\frac{1+C+C^2}{C^3(1+C)}$,
- $l_0=w\,m\big[z_0\text{ without the }h\text{-terms}\big]+\frac w{16}[h'X+h(4+3X)]+\frac12\rho(2\rho-1)+\frac12\rho w+XF_y+(2+X)F+2(1+X)(F+XF_X)$,
- $l_{11}=-\frac12\rho w\,m\big[\tfrac{c^2(C+2)}{C(1+C)^2}\big]-\frac3{16}wh-w\,m[\sum g_j\gamma_jc^2]+\frac12e-3F-2XF_X$,
- $l_{22}=-\frac12\rho w\,m\big[\tfrac{c^2(C+2)}{C(1+C)^2}\big]+\frac12\rho(4\rho-3)m\big[\tfrac2{C(1+C)}\big]-(1+X)\rho w\,m\big[\tfrac{c^2(2C+1)}{C^3(1+C)^2}\big]-2\rho w\,m[s^2C^{-3}]-\frac1{16}wh-w\,m[\sum g_j\gamma_js^2]+\frac12e+\frac12X(2e+e_y)+(1+X)(e+Xe_X)-F$,
- $l_d=-2e-Xe_X$.

**Proposition 3.** For smooth $K$, and with $E_\bullet(\theta)=\frac1\pi\int_0^\pi A^w_\theta\,\widehat{z_\bullet}\,d\varphi$, $k=R^{-1}w$,
$$\int_{S^2}\Big\{(1+\mu)(\rho-1)^2+X\big[(l_0+E_0)+(l_{11}+E_{11})Q_{11}+(l_{22}+E_{22})Q_{22}+E_{12}Q_{12}+(l_d+E_d)\det Q\big]\Big\}d\sigma$$
$$=\int_{S^2}\mathrm{per}_K\,(k-\Delta k+\mu k)\,du-(1+\mu)\int_{S^2}w\,d\sigma .$$
The right side is $0$ if $\mathrm{per}_K\equiv2\pi$ (as $\int k=\frac1{2\pi}\int w$).

*Proof.* Collect the terms; the quotients by $X$ are elementary, for example $C-1=\frac{Xc^2}{1+C}$, $\frac1X\int_0^X(1+X'c^2)^{-3/2}dX'=\frac2{C(1+C)}$. [checked numerically] `code_A4/verify_identities.py`: each identity, and the whole of Proposition 3 with the stored certificate and with random coefficients, holds to 12–13 digits for a random nonconstant body. ∎

## 5. The reduction

Let $\mathcal S(\rho_0)$ be the set of planar origin-symmetric convex curves $S$ of perimeter $2\pi$ with $\mu_*\le\rho_S\le M_*$, $\rho_S(0)=\rho_0$, that satisfy (6.1) below ($r$ is the angle from the direction of the given point $A_0$). Let $a(S)=\int_{-\pi/2}^{\pi/2}(\rho_S-\rho_0)\frac{dr}{|\sin r|}$. We say that $x$ is a support slope if $\rho_S(r)\le\rho_0/(\cos r-x\sin r)$ where the denominator is positive.

> **Theorem 9 (reduction).** Suppose that there are continuous functions $L(\rho_0)$, $U(\rho_0,x)=U(\rho_0,-x)$ with
> (P) $L(\rho_0)<a(S)<U(\rho_0,x)$ for all $\rho_0\in[\mu_*,M_*]$, $S\in\mathcal S(\rho_0)$ and support slopes $x$ of $S$ at $A_0$,
> and $\mu\ge-1$, $t>0$ and smooth functions $h,g_j,F,e$ such that, with $N(z)=\frac1\pi\int_0^\pi\frac{U+L}2\,\widehat z\,d\varphi-\frac1{2\pi}\int_0^\pi(U-L)\,|\widehat z|\,d\varphi$, $U=U(\rho,\sqrt X\cos\varphi)$, $L=L(\rho)$, for all $\mu_*\le\rho\le M_*$, $0<X\le\rho^2/\mu_*^2-1$, $\beta\in\mathbb R$:
> (Q0) $l_0+N(z_0)+(1+\mu)(\rho-1)^2/X\ge t$, (Q1) $l_{11}\cos^2\beta+l_{22}\sin^2\beta+N(z_{11}\cos^2\beta+z_{22}\sin^2\beta+z_{12}\sin\beta\cos\beta)\ge0$, (Q2) $l_d+N(z_d)\ge0$.
> Then every origin-symmetric convex body $K\subset\mathbb R^3$ with constant $\mathrm{per}_K$ is a ball.

*Proof.* Let $\mathrm{per}_K\equiv2\pi$. If $K$ is smooth: for every $\theta$ and $\varphi$ the section by the plane of $\theta$ and $e_\varphi$ belongs to $\mathcal S(\rho(\theta))$ and has the support slope $\sqrt X\cos\varphi$. So $L\le A_\theta(\varphi)\le U$, hence $E(z)\ge N(z)$ for every $z$. As $Q\ge0$, (Q0)–(Q2) and Proposition 3 give $0\ge t\int X$. So $\rho$ is constant.
*General $K$.* Let $K_l$ be the smooth bodies with $\|\cdot\|_{K_l}=p_{1/l}$ (mollification by rotations, [A2], Section 2), with $y_l,v_l,X_l,Q_l$, and $w_\delta$ the mollification of $\rho-1$. In Lemma 1 and Lemma 2 the function $w$ is arbitrary, so Proposition 3 holds for $K_l$ with $A^{w_\delta}$ and $k_\delta=R^{-1}w_\delta$, if the local factors $w$ are replaced by $w_\delta$; replacing them back by $\rho_l-1$ costs at most $C\|w_\delta-(\rho_l-1)\|_\infty\int(1+|Q_l|+\det Q_l)$, and the last integral is bounded. For fixed $\delta$ and $l\to\infty$ the right side tends to $0$, since $\mathrm{per}_{K_l}\to2\pi$ uniformly. It remains to see that $L\le A^{w_\delta}_\theta(\varphi)\le U(\rho_l(\theta),v_l(\theta)\cdot e_\varphi)$ for small $\delta$ and large $l$, uniformly in $\theta,\varphi$. Otherwise there are $\delta_n\to0$, $l_n\to\infty$, $\theta_n\to\theta$, $\varphi_n\to\varphi$ and $v_{l_n}(\theta_n)\to v_*$ for which it fails. The tangent planes converge to a supporting plane of $K$, so $v_*\cdot e_\varphi$ is a support slope of the section of $K$ at $\theta$. $A^{w_\delta}_\theta(\varphi)$ is a mean of values $A_{\theta'}(\varphi')$ at points near $\theta$. $A$ is continuous in $\varphi$, and it is upper semicontinuous in $\theta$, because second differences of $\rho=1/p$ are at most $Cr^2$ ($p$ is convex), so the part $|r|<\eta$ is at most $C\eta^2$; so $\limsup\le A_\theta(\varphi)<U(\rho(\theta),v_*\cdot e_\varphi)$.
For the lower bound use that $L$ does not depend on the slope: every $A_{\theta'}(\varphi')>L(\rho(\theta'))$, with a uniform gap by compactness of $\bigcup\mathcal S(\rho_0)$ and lower semicontinuity of $a$ on this set (monotone limits of $\int_{|r|>\eta}$, together with $\rho_S-\rho_0\ge$ the two chords from $A_0$; if the gap is not wanted, replace $L$ by $L-\varepsilon$ in (Q)). So $o(1)\ge t\int X_l$, and $X_l\to X$ almost everywhere: $\nabla\rho=0$. ∎

## 6. The planar bounds

**6.1 A constraint from the third dimension.** Let $V\in\partial K$, $|V|=\nu$, $b(\nu)=\sqrt{\pi^2/4-\nu^2}$. For $e\perp V$ the rhombus in the plane of $V$ and $e$ gives $\rho_K(e)\le b(\nu)$. The section $K\cap V^\perp$ has perimeter $2\pi$ and lies in the disc of radius $b$ and in a strip whose half-width is its smallest radius $b\cos\alpha$; so $\alpha-\sin\alpha\le\frac\pi2(1-\frac1b)$. Hence
(6.1) $\rho_K(e)\ge\beta(\nu):=b(\nu)\cos\alpha(\nu)$ for all $e\perp V$, with equality in the inequality for $\alpha$. ($\beta(1.1)=0.583$, $\beta(1.15)=0.697$, $\beta(1.2)=0.888$.)

**6.2 Upper bound (proved, explicit).** For $\lambda>0$, $x\in\mathbb R$, $\hat x=x/\sqrt{1+x^2}$ and $m_\pm$ with $m_++m_-=\pi$ let $K_\pm=\lambda e^{\pm\lambda\hat x}\int_{\mp\arctan x}^{m_\pm}e^{\lambda\sin m}\sin m\,dm$. Then for all $S\in\mathcal S(\rho_0)$ with support slope $x$
$$a(S)\le\lambda\pi-\rho_0\ln\big(2(K_+-x)\big)-\rho_0\ln\big(2(K_-+x)\big),$$
if the extremal below exists with $|\zeta|<\pi/2$.
*Proof.* For one half ($0<r<\pi/2$) and every function $\zeta(r)$: $\sqrt{\rho^2+\rho'^2}\ge\rho\cos\zeta+\rho'\sin\zeta$. So $\int\big[\frac\rho{\sin r}-\lambda\sqrt{\rho^2+\rho'^2}\big]dr\le\int\rho\big[\frac1{\sin r}-\lambda\cos\zeta+\lambda(\sin\zeta)'\big]dr-\lambda\big[\rho\sin\zeta\big]$. Take $\zeta$ = slope angle of the support line for $r\le r_*$ (then the bracket is $1/\sin r>0$ and $\rho$ is at most the support line) and for $r\ge r_*$ the solution of $(\sin\zeta)'=\cos\zeta-\frac1{\lambda\sin r}$ (then the bracket is $0$), continuous at $r_*$.
The solution is the slope angle along the curve with curvature $1/(\lambda z)$, $z=\rho\sin r$: in terms of the normal angle $m$, $z=z_*e^{\lambda(\sin m-\sin m_*)}$. The end values at $\pi/2$ cancel in the sum of the two halves because $m_++m_-=\pi$. The part of the support line gives $\rho_0\ln\frac{z_*}{2\rho_0}$, and $z_*=\rho_0/(K_\pm\mp x)$. Add $\lambda\cdot\pi$ for the half perimeter. ∎ (`up_table` in `a4_lib.py` solves the equation for $\zeta$ numerically.)

**6.3 Lower bound (reduction proved).** For a polygonal arc $A_0=(0,\rho_0),V_1,\dots,V_k,E=(\rho_e,0)$ in the quadrant, with coordinates $V_j=(z_j,s_j)$, $\int_0^{\pi/2}(\rho-\rho_0)\frac{dr}{\sin r}=\rho_0\ln\frac{z_1}{2\rho_0}+\sum_j\sigma_j\ln\frac{z_{j+1}}{z_j}$, where $\sigma_j$ is the intercept of the line $V_jV_{j+1}$ with the axis of $A_0$ (because $\frac{d}{dr}\ln\frac{\sin r}{\cos(r-m)}=\frac{\cos m}{\sin r\cos(r-m)}$). For $\lambda>0$ let $\mathcal J$ be the supremum of $\lambda\cdot$length$-\int(\rho-\rho_0)\frac{dr}{\sin r}$ over the convex arcs from $A_0$ to $E$ inside a convex region $\mathcal R$. Then $a(S)\ge\lambda\pi-\mathcal J_{\rm right}-\mathcal J_{\rm left}$.
**Lemma 4.** $\mathcal J$ is the supremum over polygons all of whose vertices $V_j$ lie on $\partial\mathcal R$. *Proof.* Move one vertex $V$ (not on $\partial\mathcal R$) outwards along a line with direction $d$, with fixed neighbours. The length is convex. The integral is $\iint\frac{dA}z$ over the region, so its second derivative is $-\int(\text{tent})^2\frac{\partial_dz}{z^2}\le0$ if $d$ has nonnegative $z$-component; one can take $d=(1,0)$ or $d=(0,1)$, according to the normal of the chord of the neighbours. So the functional is convex in the displacement and is largest at an end: either $V$ is on the chord, or a neighbour becomes flat, or $V\in\partial\mathcal R$. Induct on the number of vertices that are not on $\partial\mathcal R$; polygons are dense. ∎ If the arc must in addition pass above a point $P$, then $P$ is allowed as one more vertex (same proof; the last displacement is along the edge through $P$).
*Region.* $\mathcal R$ is the part of the disc of radius $R^*=\max\rho_S$ below the support line at $A_0$ (slope at most $\min(\sqrt{\rho_0^2/\mu_*^2-1},\rho_0/\rho_e)$) and to the left of the support line at $E$ (tilt $\kappa$ for the right half, $-\kappa$ for the left half, $|\kappa|\le\min(\sqrt{\rho_e^2/\mu_*^2-1},\rho_e/\rho_0)$). If the farthest point $V^*$ of $S$ is in the right half at the angle $r^*$, the right arc passes above $V^*$ and by (6.1) the left arc passes above the point at the angle $\pi/2-r^*$ and distance $\beta(R^*)$. The lower bound is the minimum over $\rho_e,\kappa,R^*,r^*$ of $\max_\lambda$.
For fixed parameters the maximum over the vertices is a one-dimensional dynamic program (`J2`, `lo2` in `a4_lib.py`).

## 7. Numerical verification (floating point)

- Planar bounds, $x=0$: $(\rho_0;L,U)$: $(0.6;0.69,1.18)$, $(0.7;0.39,0.96)$, $(0.8;0.02,0.73)$, $(0.9;-0.45,0.43)$, $(1;-1.00,0.05)$, $(1.1;-1.57,-0.43)$, $(1.19;-1.85,-0.96)$ (`lower_table.txt`; finer resolution changes $L$ by at most $0.02$). At $\rho_0=1$ the lower bound is attained by the rhombus with half diagonals $1$ and $M_*$: $2\ln(M_*/2)=-1.0028$. A direct minimization and maximization over random polygons (penalty method) found nothing outside these bounds, and values within $0.01$ of $U$.
- Certificate: $\mu$, $h$ of degree $3$, $g_1,\dots,g_4$ of degree $2$ in $y$, $F,e$ polynomials of degree $2$ in $y$ and $3$ in $X/(1+X)$ (41 numbers, `certificate.txt`), found by linear programming with constraint generation. With $U$ replaced by $U+0.02$ and $L$ by $L-0.04$, on a grid of $61\times33$ points $(y,X)$ and $60$ directions $\beta$: minimum of (Q0) $0.014$, of (Q1) $0.004$, of (Q2) $0.0077$ (`certificate_check.out`).

## 8. What is missing for a proof of N114

1. (P), lower bound: error control for the grid in $(\rho_0,\rho_e,\kappa,R^*,r^*)$. This looks harmless: for fixed vertices the functional is convex in $\rho_e$ and in $\rho_0$ (so the ends of the cells suffice), it is monotone in the region (so $\kappa$ and $R^*$ can be treated by cells), and by the argument of Lemma 4 vertices on $\partial\mathcal R$ can be moved to neighbouring nodes at a cost of second order. The room is $0.04$.
2. (P), upper bound: evaluation of the formula in 6.2 for a list of $\lambda$; one-dimensional integrals. The room is $0.02$.
3. (Q): the inequalities on the whole region, by evaluation at the nodes and interval bounds for second derivatives. The margin is $0.004$; more freedom in the multipliers or better planar bounds would increase it.
4. A second reader for Sections 2–6.

If one of the three margins is lost, the a priori bounds can be improved first (for $\mu_*$: a body with small $\rho_{\min}$ is almost a cylinder, and tilted sections of a cylinder are too long).

*Warning for the sheet:* until 1–3 are done, N114 must not be called solved. Theorem 9 alone is a reduction.

## 9. Files (`code_A4/`)

`a4_lib.py` (planar bounds, dynamic program, the functions of Section 4, linear program), `run_lower_table.py`, `lower_table.txt`, `run_certificate_check.py`, `certificate.txt`, `certificate_check.out`, `verify_identities.py`, `verify_identities.out`.
