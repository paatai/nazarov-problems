Curated by Paata Ivanisvili

# Constant perimeters of central sections: the global theorem in $\mathbb R^3$

Constructor A, fourth file; final text of `NOTE_A4.md` (frozen) with `ERRATA_A4.md`. Problem N114 (Gardner, *Geometric Tomography*, Problem 7.6, existence). 22 December 2026; time and md5 in `MAIN_READY_4.txt`. [A1], [A2], [A3] = `constructor_A.md`, `constructor_A2.md`, `constructor_A3.md`.

> **Theorem 10.** Let $K\subset\mathbb R^3$ be an origin-symmetric convex body. If all sections $K\cap u^\perp$, $u\in S^2$, have the same perimeter, then $K$ is a ball.

**Status.** The proof is computer-assisted. It consists of

| part | where | how |
|---|---|---|
| a priori bounds, the region $\Omega$ | Section 1 (and [A2]) | proof |
| (P), upper planar bound | 3.2; `PLANAR_UPPER.md`, Theorem U | proof (closed formula) |
| (P), lower planar bound | 3.3; `PLANAR_LOWER.md`, Theorem PL (a) | proof, and dynamic programming on 291 cells in double precision with explicit bounds for all discretization and rounding errors (`code_PL/`) |
| identities and reduction (Theorem 9) | Sections 2, 4 | proof |
| (Q), pointwise inequalities | Section 5; `Q_CHECK.md` | interval arithmetic, two independent programs (`code_Q2/qcheck.cpp`, `code_A4/verify_q.py`) |

All parts are in place. The planar bounds and `qcheck.cpp` were written by two other authors. Section 6 contains a second route with other a priori bounds, other tables and another certificate; it is not needed. Not claimed: other dimensions (except Corollary 11), stability, bodies that are not origin-symmetric.

**The idea.** Let $\mathrm{per}_K\equiv2\pi$. Then the function $u\mapsto\mathrm{per}_K(u)$ and its Laplacian are known. We integrate both against $R^{-1}(\rho_K-1)$, $R$ the Funk transform, and add identities that hold for every body: total derivatives along great circles, divergence identities, the null-Lagrangian identity for the determinant of the curvature. The result is a sum over the points $\theta\in S^2$ of an expression that is affine in $Q$ and $\det Q$, where $Q\ge0$ is the curvature tensor. Its coefficients depend on $\rho(\theta)$, on the slope $|\nabla\log\rho(\theta)|$, and on one nonlocal object, the function
$$A_\theta(\varphi)=\int(\rho_K-\rho_K(\theta))\,\frac{dr}{|\sin r|}$$
over the section of $K$ by the plane through $\theta$ with direction $\varphi$ ($r$ the angle from $\theta$); only the oscillation of $A_\theta$ in $\varphi$ enters. All these sections are convex curves of the same perimeter $2\pi$ through the same point. So the oscillation is bounded by a *planar* extremal problem, and this bound is good enough: with suitable multipliers (found by linear programming) the expression is $\ge t\,|\nabla\log\rho|^2$ with $t>0$. Hence $\nabla\rho=0$.

## 1. Notation and a priori bounds

$\rho=\rho_K$ is the radial function, $p=1/\rho=\|\cdot\|_K$ on $S^2$; both are Lipschitz. $R$ is the Funk transform, $C_u=S^2\cap u^\perp$. Let $\mathrm{per}_K\equiv2\pi$ (normalization).

(1.1) $R\rho\le2\pi$, because $\mathrm{per}_K(u)=\int_{C_u}\sqrt{\rho^2+\rho_\tau^2}\,dt$.

(1.2) $\mu_*\le\rho\le M_*$ with $\mu_*:=0.56$, $M_*:=\sqrt{\pi^2/4-1}=1.21136\ldots$: [A2], (1.3), (1.4).

(1.3) *Orthogonal directions.* Let $V\in\partial K$, $\nu=|V|\ge1$, $b(\nu)=\sqrt{\pi^2/4-\nu^2}$. For every unit vector $e\perp V$
$$\beta(\nu)\le\rho(e)\le b(\nu),\qquad\beta(\nu)=b\cos\alpha,\quad\alpha-\sin\alpha=\tfrac\pi2\big(1-\tfrac1b\big),\ 0\le\alpha<\tfrac\pi2 .$$
*Proof.* The section by the plane of $V$ and $e$ contains the rhombus with vertices $\pm V,\pm\rho(e)e$, so $4\sqrt{\nu^2+\rho(e)^2}\le2\pi$. Hence $K'=K\cap V^\perp$ lies in the disc of radius $b=b(\nu)$. Let $w$ be the smallest radius of $K'$, in the direction $e_0$; the disc of radius $w$ touches $\partial K'$ there, so $K'$ lies in the strip $|\langle x,e_0\rangle|\le w$. If $w<b$, write $w=b\cos\alpha'$. The perimeter of the intersection of the disc and the strip is $2\pi b-4b(\alpha'-\sin\alpha')$, and it is at least $2\pi$. So $\alpha'-\sin\alpha'\le\frac\pi2(1-\frac1b)$, $\alpha'\le\alpha$, $w\ge\beta(\nu)$. ∎
$\beta$ is increasing, because the perimeter of the intersection increases with $b$ and with $w$, and $b(\nu)$ decreases.

(1.4) *Slopes.* Let $\theta\in S^2$, $\rho_0=\rho(\theta)$, and let $S$ be a section of $K$ by a plane through $\theta$. In polar coordinates $(\rho\sin r,\rho\cos r)$ around $A_0=\rho_0\theta=(0,\rho_0)$ a line through $A_0$ that is not the ray has the equation $\rho=\rho_0/(\cos r-x\sin r)$ with a number $x$; we call $x$ a *support slope* of $S$ at $A_0$ if this line supports $S$. Then $x^2\le\rho_0^2/\mu_*^2-1$, since the line has distance $\rho_0/\sqrt{1+x^2}$ from $0$; and $|x|\le\rho_0/\beta(\rho_0)$ if $\rho_0\ge1$, since the line meets the axis orthogonal to $A_0$ at distance $\rho_0/|x|$, and $S$ contains the point at distance $\ge\beta(\rho_0)$ there.

We put $\Omega=\{(\rho,X):\mu_*\le\rho\le M_*,\ 0\le X\le X_{\max}(\rho)\}$, $X_{\max}=\min\{\rho^2/\mu_*^2-1,\ \rho^2/\beta(\rho)^2\}$ (the second bound for $\rho\ge1$ only; it is the larger one near $\rho=1$, so $X_{\max}$ is continuous).

## 2. Identities

**2.1 Great circles.** Let $K$ be smooth, $\rho=e^y$, $v=\nabla y$, $X=|v|^2$, $e_1=v/|v|$, $e_2\perp e_1$ in $\theta^\perp$, $Q=g+v\otimes v-\nabla^2y=\rho(\nabla^2p+pg)$; convexity is $Q\ge0$. For $u\perp\theta$ let $\tau$ be the direction of $C_u$ at $\theta$, $\psi$ the angle from $e_1$ to $\tau$, $c=\cos\psi$, $s=\sin\psi$, $\xi=\sqrt X\,c=y_\tau$, $C=\sqrt{1+\xi^2}$, $Q_{\tau\tau}=c^2Q_{11}+s^2Q_{22}+2csQ_{12}$, $Q_{\tau2}=cQ_{12}+sQ_{22}$. $m[\cdot]$ is the mean over $\psi$. (At points with $v=0$ let $e_1$ be any direction; everything that depends on $e_1$ is multiplied by $X=0$ there.) For every $u$:
- (2.1) $\mathrm{per}_K(u)=\int_{C_u}\rho\,C\,dt$;
- (2.2) $\Delta_u\mathrm{per}_K(u)=\int_{C_u}\rho\{Xs^2C^{-1}+C^{-3}[Q_{\tau\tau}+2XsQ_{\tau2}-\det Q]\}dt$ ([A3], Lemma 1 and Section 7, Remark 2);
- (2.3) $\int_{C_u}[G_t\,\xi+G_\xi(1+\xi^2-Q_{\tau\tau})]dt=0$ for smooth $G(t,\xi)$, taken at $(y,y_\tau)$: the integrand is $\partial_\tau G(y,y_\tau)$, as $y_{\tau\tau}=1+\xi^2-Q_{\tau\tau}$. With $G=\rho\xi/C$ this gives $\mathrm{per}_K(u)=\int_{C_u}\rho C^{-3}Q_{\tau\tau}dt$.

**2.2 Pairing.** For Lipschitz even $w$ let $A^w_\theta(\varphi)=\int_{-\pi/2}^{\pi/2}\big(w(\cos r\,\theta+\sin r\,e_\varphi)-w(\theta)\big)\frac{dr}{|\sin r|}$, $e_\varphi=\cos\varphi\,e_1+\sin\varphi\,e_2$. For $Z(\psi)=\sum_{m\ge0}(a_m\cos2m\psi+b_m\sin2m\psi)$ put $\widehat Z(\varphi)=\sum_{m\ge1}m(a_m\cos2m\varphi+b_m\sin2m\varphi)$.

**Lemma 1.** Let $w\in C^\infty_{\rm even}(S^2)$, $k=R^{-1}w$, and let $Z(\theta,\tau)=Z(\theta,-\tau)$ be a smooth function of the unit tangent vectors; at $\theta$ we write it as a function of the angle $\psi$ from a fixed direction. Then $\int_{S^2}k(u)\int_{C_u}Z\,dt\,du=\int_{S^2}\{m[Z]\,w+\frac1\pi\int_0^\pi A^w_\theta\,\widehat Z\,d\varphi\}\,d\sigma(\theta)$.
*Proof.* The left side is $\int_{S^2}\int_{S^2\cap\theta^\perp}Zk\,du\,d\sigma$. The constant mode gives $m[Z]\,Rk=m[Z]\,w$. For the mode $\cos(2m\cdot)$, $m\ge1$, of the direction $\varphi_u$ of $u$, [A3], proof of Lemma 2 (with $n=3$, exponent $-2$), gives
$\int_{S^2\cap\theta^\perp}\cos(2m\varphi_u)k\,du=c_0I_m\int_{S^2}(w(x)-w(\theta))\cos(2m\varphi_x)\sin^{-2}r\,d\sigma(x)$, where $I_m$ is the finite part of $\int_0^{2\pi}\cos2m\varphi\cos^{-2}\varphi\,d\varphi$. From $\cos(2m+2)\varphi+\cos(2m-2)\varphi=2\cos2m\varphi\,(2\cos^2\varphi-1)$ we get $I_{m+1}+I_{m-1}=-2I_m$ for $m\ge1$, $I_0=0$, $I_1=4\pi$; so $I_m=(-1)^{m+1}4\pi m$. The harmonic $w=\sin^2r\cos2\varphi$ has $R^{-1}w=-w/\pi$; this gives $c_0=-1/(8\pi^2)$.
So the integral is $(-1)^m\frac m\pi\int_0^\pi A^w_\theta\cos2m\varphi\,d\varphi$ ($w$ is even, $d\sigma=\sin r\,dr\,d\varphi$). The directions of $u$ and $\tau$ differ by $\pi/2$; this gives another factor $(-1)^m$. The sine modes follow by rotation. ∎

**Lemma 2.** Let $K$ be smooth, $w\in C^\infty_{\rm even}$, $h=h(y)$ smooth, and
$Z_h=\frac12h'X^2s^2c^2+2hX[(X+Q_{22}-Q_{11})s^2c^2+Q_{12}sc(c^2-s^2)]-\frac12hXc^2(1+Xs^2-s^2Q_{11}-c^2Q_{22}+2scQ_{12})$. Then
$$\int_{S^2}\Big\{\frac w{16}\big[h'X^2+hX(4+3X-3Q_{11}-Q_{22})\big]+\frac1\pi\int_0^\pi A^w_\theta\widehat{Z_h}\,d\varphi\Big\}d\sigma=0.$$
*Proof.* Let $f'=h$, $\Psi=\frac12f(t)\xi^2$, $I(u)=\int_{C_u}\Psi(y,y_\tau)dt$, $k=R^{-1}w$, $H=\nabla^2y$. By [A3], Lemma 1, $(\Delta+2)I=\int_{C_u}(Z_h-f\det H+fX)\,dt$. We pair with $k$ and use Lemma 1. On the other hand $\int I\,(\Delta+2)k=\int I\,\mathcal C^{-1}w=\int\frac12f\,\mathrm{cof}(\nabla^2w+wg)(v,v)\,d\sigma$ by [A3], (1.1), (1.2). Let $J$ be the rotation by $\pi/2$ in the tangent planes. Then $\mathrm{cof}(\nabla^2w)(v,v)=\nabla^2w(Jv,Jv)$; $fJv=J\nabla F$, $F'=f$, is divergence free; $\nabla_{Jv}(Jv)=JHJv=-\mathrm{cof}(H)v$; and $\mathrm{div}\,\mathrm{cof}H=-v$ on $S^2$. Integration by parts gives
$\int f\,\nabla^2w(Jv,Jv)=-\int f\langle\nabla w,\nabla_{Jv}(Jv)\rangle=-\int w\,\mathrm{div}(f\,\mathrm{cof}(H)v)=-\int w\{hXH_{22}+2f\det H-fX\}$. So the right side is $\int w\{fX-f\det H-\frac12hXH_{22}\}$. The terms with $f$ cancel, and $m[Z_h]+\frac12hXH_{22}$ with $H_{22}=1-Q_{22}$ is the bracket divided by $16$. ∎

**2.3 Local identities.** For smooth $K$, $\Phi(y,X)$, $g(y,X)$:
- (2.4) $\int[\Phi_yX+\Phi(2+X-Q_{11}-Q_{22})+2\Phi_XX(1+X-Q_{11})]d\sigma=0$: the divergence of $\Phi v$, with $\Delta y=2+X-\mathrm{tr}Q$, $\nabla X=2Hv$;
- (2.5) $\int\partial_X(Xg)\det Q\,d\sigma=\int\{\frac12g(Q_{11}+Q_{22})+\frac12XQ_{22}[2g+g_y+2(1+X)g_X]\}d\sigma$.

*Proof of (2.5).* Let $q=\nabla^2p+pg_0$ ($g_0$ the metric), $T=(\mathrm{tr}q)g_0-q$, which is divergence free. $\nabla p=-pv$, $Hv=(1+X)v-\rho qv$, $Tq=\det q\,g_0$, $T(v,v)=Xq_{22}$. For $F=\rho^2g$ the divergence of $F\,T\nabla p$ is $-pXq_{22}[F_y+2(1+X)F_X]+2(F+XF_X)\det q-pF\,\mathrm{tr}q$. Integrate; $q=pQ$. ∎

**2.4 The combined identity.** Let $\mu\in\mathbb R$; $h,g_1,\dots,g_J$ smooth functions of $y$; $F(y,X)$, $e(y,X)$ smooth. A prime is $d/dy$. Put $\gamma_j=c^2\xi^{2j-2}[(2j+1)C^{-2j}-2j\xi^2C^{-2j-2}]$ and, with $w=\rho-1$,
- $z_0=-\rho s^2C^{-1}+\mu\rho\frac{c^2}{1+C}+\frac12h'Xs^2c^2+2hXs^2c^2-\frac12hc^2(1+Xs^2)+\sum_j[g_j'c^2\xi^{2j}C^{-2j}+g_j\gamma_jC^2]$,
- $z_{11}=-\frac32hs^2c^2-\sum g_j\gamma_jc^2$, $\quad z_{22}=-2\rho s^2C^{-3}+h(2s^2c^2+\frac12c^4)-\sum g_j\gamma_js^2$,
- $z_{12}=-2\rho scC^{-3}+h[2sc(c^2-s^2)-c^3s]-2\sum g_j\gamma_jcs$, $\quad z_d=-\rho c^2\frac{1+C+C^2}{C^3(1+C)}$,
- $l_0=w\,m[z_0^\circ]+\frac w{16}[h'X+h(4+3X)]+\frac12\rho(3\rho-2)+XF_y+(2+X)F+2(1+X)(F+XF_X)$, where $z_0^\circ$ is $z_0$ without the terms with $h,h'$,
- $l_{11}=-\frac12\rho w\,m\big[\tfrac{c^2(C+2)}{C(1+C)^2}\big]-\frac3{16}wh-w\,m[\sum g_j\gamma_jc^2]+\frac12e-3F-2XF_X$,
- $l_{22}=-\frac12\rho w\,m\big[\tfrac{c^2(C+2)}{C(1+C)^2}\big]+\frac12\rho(4\rho-3)m\big[\tfrac2{C(1+C)}\big]-(1+X)\rho w\,m\big[\tfrac{c^2(2C+1)}{C^3(1+C)^2}\big]-2\rho w\,m[s^2C^{-3}]-\frac1{16}wh-w\,m[\sum g_j\gamma_js^2]+\frac12e+\frac12X(2e+e_y)+(1+X)(e+Xe_X)-F$,
- $l_d=-2e-Xe_X$.

**Proposition 3.** Let $K$ be smooth, $w=\rho-1$, $k=R^{-1}w$, $E_\bullet(\theta)=\frac1\pi\int_0^\pi A^w_\theta\,\widehat{z_\bullet}\,d\varphi$. Then
$$\int_{S^2}\Big\{(1+\mu)(\rho-1)^2+X\big[(l_0+E_0)+(l_{11}+E_{11})Q_{11}+(l_{22}+E_{22})Q_{22}+E_{12}Q_{12}+(l_d+E_d)\det Q\big]\Big\}d\sigma$$
$$=\int_{S^2}\mathrm{per}_K\,(k-\Delta k+\mu k)\,du-(1+\mu)\int_{S^2}w\,d\sigma .\tag{2.6}$$
*Proof.* Take the sum of: (i) the difference of $\mathrm{per}_K=\int\rho C^{-3}Q_{\tau\tau}$ and (2.2), paired with $k$; (ii) $\mu$ times (2.1), paired with $k$; (iii) (2.3) with $G=\sum_jg_j(t)\,\xi^{2j+1}(1+\xi^2)^{-j}$, paired with $k$; (iv) Lemma 2; (v) (2.4) with $\Phi=\frac12\rho w+XF$; (vi) (2.5) with $g=\rho w\,m[\frac2{C(1+C)}]+Xe$, so that $\partial_X(Xg)=\rho w\,m[C^{-3}]+2Xe+X^2e_X$; and $-(1+\mu)\int w$. In (i)–(iv) use Lemma 1. Collect the terms and divide by $X$; the quotients are elementary, for example $C-1=\frac{Xc^2}{1+C}$, $1-C^{-3}=Xc^2\frac{1+C+C^2}{C^3(1+C)}$, $\frac1X\int_0^X(1+X'c^2)^{-3/2}dX'=\frac2{C(1+C)}$. The terms that are not divisible by $X$ add up to $(1+\mu)w(\rho-1)$. ∎
[checked numerically for a body without symmetry: `code_A4/verify_identities.py`, each identity and (2.6) with random coefficients, 12–13 digits; `code_A4/check_program_terms.py`, (2.6) with the certificate of Section 5 and with the functions $l_\bullet,z_\bullet$ as they are programmed in `verify_q.py`, difference $2\cdot10^{-14}$.]

If the local factors $w$ in (i)–(iv) and $k=R^{-1}w$, $A^w$ belong to an arbitrary $w\in C^\infty_{\rm even}$, all steps remain valid with this $w$ (only (v), (vi) use $w=\rho-1$).

## 3. The planar problem

For $\rho_0\in[\mu_*,M_*]$ let $\mathcal S(\rho_0)$ be the set of planar convex curves $S=-S$ with perimeter $2\pi$, $\mu_*\le\rho_S\le M_*$, $\rho_S(0)=\rho_0$ (the angle $r$ is measured from the direction of $A_0=(0,\rho_0)$), such that $\beta(|V|)\le\rho_S(V^\perp)\le b(|V|)$ for all $V\in S$ with $|V|\ge1$. If $\mathrm{per}_K\equiv2\pi$, all sections of $K$ by planes through $\theta$ belong to $\mathcal S(\rho(\theta))$, by Section 1. Let $a(S)=\int_{-\pi/2}^{\pi/2}(\rho_S(r)-\rho_0)\frac{dr}{|\sin r|}$.

**3.1 The bounds.** Let $L_{56}$ be the linear interpolation of the table `code_Q2/lower_target_56.txt` (33 nodes $\rho_0$ from $0.56$ to $1.2113637>M_*$) and $L=L_{56}-0.06$. Let $U$ be the function in 3.2.
> **(P)** $L(\rho_0)\le a(S)\le U(\rho_0,x)$ for all $\rho_0\in[\mu_*,M_*]$, all $S\in\mathcal S(\rho_0)$ and all support slopes $x$ of $S$ at $A_0$.

**3.2 Upper bound** (Theorem U of `PLANAR_UPPER.md`, with proof there). For $\lambda>0$ let $\Sigma(\lambda,x)=\lambda\int_0^\pi e^{\lambda\sin m}\sin m\,dm+2\int_0^{|x|}\sinh\frac{\lambda\tau}{\sqrt{1+\tau^2}}\,d\tau$ and $A(\lambda,x)=|x|e^{\lambda|x|/\sqrt{1+x^2}}$. Then
$$a(S)\le\lambda\pi-2\rho_0\ln\Sigma(\lambda,x)\ \text{ if }\Sigma>2A,\qquad a(S)\le\lambda\pi-\rho_0\ln\big(4A(\Sigma-A)\big)\ \text{ if }A<\Sigma\le2A .$$
$U(\rho_0,x)$ is the minimum of these bounds over $0.3\le\lambda\le4$. It is finite and continuous in a neighbourhood of the pairs with $(\rho_0,x^2)\in\Omega$. (The proof is a calibration: for every function $\zeta(r)$ one has $\sqrt{\rho^2+\rho'^2}\ge\rho\cos\zeta+\rho'\sin\zeta$. One takes for $\zeta$ first the slope angle of the support line and then the one of the curve whose curvature is $1/(\lambda z)$, $z=\rho\sin r$.)

**3.3 Lower bound** (Theorem PL (a) of `PLANAR_LOWER.md`, with proof there). In brief: coordinates $(z,s)=(\rho\sin r,\rho\cos r)$. The half $\Gamma$ of $S$ from $A_0$ to $-A_0$ in $\{z\ge0\}$ has length $\pi$, and $a(S)=\int_0^\pi(\rho-\rho_0)\frac{dr}{\sin r}$. So for every $\lambda>0$
$$a(S)\ge\lambda\pi-\sup_\Gamma\Big(\lambda|\Gamma|-\int_0^\pi(\rho-\rho_0)\frac{dr}{\sin r}\Big).\tag{3.1}$$
The functional in (3.1) is convex in the distance of each vertex of a polygon $\Gamma$ from $0$. Let $R^*=\max\rho_S$ be attained at the angle $r^*$. By (1.3) the arc passes above the point $P$ at the angle $r^*+\frac\pi2$ with the distance $\beta(R^*)$. It follows that the extremal arcs are polygons whose corners lie on the circle of radius $R^*$, with at most two exceptional corners ($P$, and one corner on a line through $-A_0$). For fixed $(\rho_0,R^*,r^*)$ the supremum is computed by dynamic programming over nodes; cells in $(\rho_0,R^*,r^*)$ and the positions between the nodes are treated by convexity. Program: `code_PL/lower.cpp`; all 291 cells of $\rho_0$ are accepted.
(The extremal curve for $\rho_0=1$ is the rhombus with half diagonals $1$, $M_*$; for $1.05<\rho_0<1.2$ it is almost a rectangle with a corner at $A_0$. According to a numerical search the true infimum is larger than $L$ by at least $0.049$.)

## 4. The reduction

For a function $z(\psi)$ put $N(z)=\inf\frac1\pi\int_0^\pi A(\varphi)\,\widehat z(\varphi)\,d\varphi$ over all measurable $A$ with $L(\rho)\le A(\varphi)\le U(\rho,\sqrt X\cos\varphi)$. As $\int\widehat z=0$, $N(z)=-\frac1\pi\int_0^\pi(U-L)\,(\widehat z)_-\,d\varphi$, $(\cdot)_-=\max(-\,\cdot,0)$.

> **(Q)** There are $\mu\ge-1$, smooth $h,g_j,F,e$ and $t,\delta>0$ such that for all $(\rho,X)\in\Omega$, $X>0$, and all $\beta\in\mathbb R$: (Q0) $l_0+N(z_0)+(1+\mu)(\rho-1)^2/X\ge t$; (Q1) $l_{11}\cos^2\beta+l_{22}\sin^2\beta+N(z_{11}\cos^2\beta+z_{22}\sin^2\beta+z_{12}\sin\beta\cos\beta)\ge\delta$; (Q2) $l_d+N(z_d)\ge\delta$.

**Theorem 9.** (P) and (Q) imply Theorem 10.

*Proof.* Let $\mathrm{per}_K\equiv2\pi$.
*Step 1: smooth $K$.* For all $\theta,\varphi$ the section by the plane of $\theta$ and $e_\varphi$ is in $\mathcal S(\rho(\theta))$ and has the support slope $\sqrt X\cos\varphi$, and $(\rho,X)\in\Omega$ by (1.4). So $L\le A_\theta(\varphi)\le U$ for $A_\theta=A^{\rho-1}_\theta$, and $E(z)\ge N(z)$. Since $Q\ge0$, (Q1) gives $\langle l+E,Q\rangle\ge0$ (diagonalize $Q$), and $\det Q\ge0$. The right side of (2.6) is $2\pi(1+\mu)\int k-(1+\mu)\int w=0$, because $\int\Delta k=0$ and $\int w=\int Rk=2\pi\int k$. So $0\ge t\int X$, and $\rho$ is constant.
*Step 2: a neighbourhood.* $l_\bullet$ and $N(z_\bullet)$ extend continuously to $X=0$, and depend continuously on $L,U$ (uniform norm). So there is $\varepsilon>0$ such that (Q) holds with $t/2$ and $0$ instead of $t$ and $\delta$ if $L,U$ are replaced by $L-\varepsilon,U+\varepsilon$ and $\Omega$ by $\Omega_\varepsilon=\{\mu_*\le\rho\le M_*,0<X\le X_{\max}(\rho)+\varepsilon\}$. (Near $\rho=\mu_*$, $X=0$ the last term of (Q0) is large.)
*Step 3: general $K$.* Let $p_l$ be the means of $p$ over rotations with smooth densities on $SO(3)$ that concentrate at the identity as $l\to\infty$ ([A2], Section 2), $K_l$ the smooth convex bodies with $\|\cdot\|_{K_l}=p_l$, and $\rho_l,v_l,X_l,Q_l$ their data; $\mu_*\le\rho_l\le M_*$. Let $w_\delta$ be the means of $\rho-1$ over rotations with density $\eta_\delta$; $w_\delta\in C^\infty_{\rm even}$, $w_\delta\to\rho-1$ uniformly as $\delta\to0$. We use Proposition 3 for $K_l$ with $w=w_\delta$ in (i)–(iv), $k_\delta=R^{-1}w_\delta$. If we replace the local factors $w_\delta$ by $\rho_l-1$, the error is at most $C\|w_\delta-(\rho_l-1)\|_\infty\int(1+\mathrm{tr}Q_l+\det Q_l)$; the integral is bounded because $\int\mathrm{tr}Q_l=\int(2+X_l)$ and by (2.5) with $g=1$. Call the sum of this error $\epsilon(l,\delta)$; $\lim_{\delta\to0}\limsup_{l\to\infty}|\epsilon|=0$. For fixed $\delta$ and $l\to\infty$ the right side of (2.6) tends to $0$ as in Step 1, because $\mathrm{per}_{K_l}\to2\pi$ uniformly.
*Claim: for small $\delta$ and then large $l$, for all $\theta$ and all unit tangent vectors $e_\varphi$: $(\rho_l,X_l)(\theta)\in\Omega_\varepsilon$ and $L(\rho_l(\theta))-\varepsilon\le A^{w_\delta}_\theta(\varphi)\le U(\rho_l(\theta),\langle v_l(\theta),e_\varphi\rangle)+\varepsilon$.*
Otherwise there are sequences $\delta_n\to0$, $l_n\to\infty$, $\theta_n\to\theta$, $e_n\to e$, $v_{l_n}(\theta_n)\to v_*$ for which it fails. The tangent planes of $K_{l_n}$ at $\rho_{l_n}(\theta_n)\theta_n$ converge to a supporting plane of $K$ at $\rho(\theta)\theta$, whose slopes in the directions $e$ are $\langle v_*,e\rangle$; so these are support slopes, and $(\rho(\theta),|v_*|^2)\in\Omega$ by (1.4). For $w=\rho-1$ write $A_\theta(e)$; then $A^{w_\delta}_{\theta_n}(e_n)=\int A_{\gamma\theta_n}(\gamma e_n)\eta_\delta(\gamma)d\gamma$. Every $A_{\theta'}(e')\ge L(\rho(\theta'))$ by (P), which gives the lower bound. For the upper bound we show that $(\theta',e')\mapsto A_{\theta'}(e')$ is upper semicontinuous. The part of the integral over $|r|\ge\eta$ is continuous. On a great circle through $\theta'$ (arc length $r$ from $\theta'$) the triangle inequality for the norm gives $p(r)+p(-r)\ge2\cos r\,p(0)$; as $p$ is Lipschitz, $\rho(r)+\rho(-r)-2\rho(0)=-\rho(0)^2(p(r)+p(-r)-2p(0))+O(r^2)\le C_1r^2$; so the part over $|r|<\eta$ is at most $C_1\eta^2$, uniformly. Hence $\limsup A^{w_{\delta_n}}_{\theta_n}(e_n)\le A_\theta(e)\le U(\rho(\theta),\langle v_*,e\rangle)$, a contradiction.
By the claim and Step 2, $\frac t2\int X_l\le o(1)$. Since $\nabla p_l\to\nabla p$ in $L^2$, $\int X=\lim\int X_l=0$, so $\rho$ is constant. ∎

## 5. Verification of (Q)

The multipliers are polynomials in $y=\log\rho$ (degree 3, $h$: degree 4) and in $\frac X{1+X}$ (degree 4), $J=5$; the 66 numbers, $\mu=0.2737\ldots$, are in `code_Q2/certificate_56c.txt`. They were found by linear programming; how they were found does not matter.

| program | functions | (Q0) | (Q1) | (Q2) |
|---|---|---|---|---|
| `code_Q2/qcheck.cpp` (`Q_CHECK.md`, Theorem Q) | $U$, and $L-0.02$ in place of $L$ | $t=0.0020$ | $\delta=0.0020$ | $\delta=0.0028$ |
| `code_A4/verify_q.py` (below) | $U^\sharp\ge U$, and $L$ | $t=0.0014$ | $\delta=0.0005$ | $\delta=0.0058$ |

So (Q) holds. $N$ decreases if $U$ increases or $L$ decreases, so each line suffices. The two programs were written independently, and they use different interpolation variables, different bounds for the Fourier coefficients and different treatments of $U$. `Q_CHECK.md`, Section 3, describes the first one. The second one works as follows.

**5.1 Arithmetic.** All numbers are midpoint-radius intervals in double precision; each operation adds the rounding error $2^{-53}|\text{result}|$ to the radius, and the radii are rounded up by a factor. Matrix products use the bound $(n+4)2^{-53}|A||B|$. $U^\sharp$ is the bilinear interpolation of the table `planar_tables_56.txt` in $(\rho_0,x^2)$ plus $0.003$; $U\le U^\sharp$ is proved in ball arithmetic (`upper_56.py`, method of `PLANAR_UPPER.md`, 3b).

**5.2 Structure.** $z_\bullet=\sum_kP_k(\rho)f_k(X,c^2)$ (times $sc$ for $z_{12}$) and $l_\bullet=\sum_kP_k(\rho)F_k(X)$, where the $P_k$ are sums of $\rho^ay^b$, and $f_k,F_k$ are about 40 elementary functions (built from $C$, $\frac1{1+C}$, $\frac X{1+X}$).

**5.3 Fourier coefficients.** $f_k$ is sampled at 128 points in $\psi$. For $|\mathrm{Im}\,2\psi|\le\ln2$ we have $|c^2|,|s^2|\le\frac98$ and $\mathrm{Re}(1+Xc^2)\ge1-\frac X8>0$, so $f_k$ is analytic and bounded there by an explicit $B_k$, and its Fourier coefficients satisfy $|a_m|\le2B_k2^{-m}$. The sum of the aliasing and truncation errors of $\widehat z$ (modes $m\le63$ are kept) is at most $1600\cdot2^{-64}\sum_k|P_k|B_k<10^{-6}$, and it is added.

**5.4 The integral in $\varphi$.** $N(z)=-\frac1\pi\int(U^\sharp-L)(\widehat z)_-$ needs an upper bound of the integral. On a cell of length $d=\pi/1024$: $t\mapsto t_-$ is convex with Lipschitz constant $1$, so $(\widehat z)_-$ is at most the linear interpolant of its end values plus $\frac{d^2}8\sup|\widehat z''|$, and $\sup|\widehat z''|\le\sum4m^3|a_m|$. $U^\sharp$ is piecewise linear in $X\cos^2\varphi$; its deviation above the interpolant is at most $\frac{d^2}8\cdot2X\sup|U_t|$ plus a term for the kinks where the slope of the table decreases. The product of two linear functions is integrated exactly.

**5.5 The direction $\beta$.** For a fixed function $A$ the left side of (Q1) is a quadratic form in $(\cos\beta,\sin\beta)$, $q(\beta)$ with $|q''|\le2(|q_{11}-q_{22}|+|q_{12}|)$. So between two nodes of distance $1^\circ$ the infimum over $A$ is at least the smaller node value minus $\frac18(1^\circ)^2\sup|q''|$. By the reflection $\varphi\to\pi-\varphi$ it suffices to take $0\le\beta\le\frac\pi2$.

**5.6 Cells in $(\rho,X)$.** The range of $\rho$ is divided into six parts with grids from $(h_\rho,h_X)=(0.00025,0.0005)$ near $\rho=0.56$ to $(0.003,0.0075)$ for $\rho\ge1$; the nodes of the table are nodes of the grid; 106052 cells cover $\Omega$ (up to the larger of the values of $X_{\max}$ on each $\rho$-interval, with a lower bound for $\beta$). In a cell a point is a convex combination $\sum\lambda_ip_i$ of the corners with bilinear weights, and for a $C^2$ function the error of the bilinear interpolation is at most $\frac{h_\rho^2}8\sup|f_{\rho\rho}|+\frac{h_X^2}8\sup|f_{XX}|$. Let $B=U^\sharp-L$. $B$ is bilinear in the cell up to the kinks in $X\cos^2\varphi$. By convexity of $(\cdot)_-$ and $\big(\sum\lambda_iB_i\big)\big(\sum\lambda_jb_j\big)=\sum\lambda_iB_ib_i-\frac12\sum\lambda_i\lambda_j(B_i-B_j)(b_i-b_j)$,
$$\int B(p)\,\widehat z(p)_-\,d\varphi\le\sum\lambda_i\int B_i(\widehat z_i)_-+\frac38\max_{i,j}\|B_i-B_j\|_\infty\|\widehat z_i-\widehat z_j\|_{L^1}+\sup B\int|\epsilon|\,d\varphi+\dots,$$
where $\epsilon$ is the interpolation error of $\widehat z$. We use $\int_0^\pi|\widehat f|\le\frac\pi2\sup|f'|$ (from $\|\widehat f\|_2=\frac12\|f'\|_2$), and $\sup_\psi|\partial_\psi\partial_X^2f_k|$, $\sup_\psi|\partial_\psi f_k|$ are bounded on every $X$-cell by interval arithmetic for Taylor coefficients. So the minimum over the cell is at least the minimum over the corners minus an explicit error term. The term $(1+\mu)(\rho-1)^2/X$ is jointly convex; it is bounded from below by its tangent plane at the centre of the cell, or by its minimum. All functions are regular at $X=0$, and cells with a side on $X=0$ are treated like the others.

*Tests:* the functions of `verify_q.py` agree with the ones of the linear program (separate code) to $10^{-14}$; Section 2.4 describes the check of the identities; for `qcheck.cpp` see `Q_CHECK.md`, Section 4.

## 6. A second route (not needed for Theorem 10)

The following gives a second proof of (P) and (Q) with other numbers. The bound $\rho\ge0.56$ is replaced by a better one:

> **Lemma M.** If $\mathrm{per}_K\equiv2\pi$, then $\rho_K\ge0.62$.

With $\mu_*=0.62$ in the definitions of $\Omega$ and $\mathcal S(\rho_0)$, let $L,U$ be the functions of `PLANAR_INTERFACE.md`, version 2 (table `code_A4/planar_tables.txt`: $L$ is linear in $\rho_0$, $U$ is bilinear in $(\rho_0,x^2)$). Then (P) holds: Theorem PL (b) of `PLANAR_LOWER.md` (452 cells), and Proposition I of `PLANAR_UPPER.md`. (Q) holds with the 31 numbers of `code_A4/certificate_Q.txt` (polynomials of degree 2 in $\rho-1$ and in $\frac X{1+X}$, $J=3$): `verify_q.py` gives $t=0.0035$, $\delta=0.0013$, $\delta=0.0047$ in (Q0), (Q1), (Q2), and `qcheck.cpp` gives $0.0020$ for all three with the function $U$ of 3.2. So Theorem 9 applies again. It remains to prove Lemma M.

**Lemma 4 (vertices).** Let $W\ge0$ be a weight on $(0,\pi/2)$, $\lambda>0$. Consider polygonal arcs in the quadrant from a point on the ray $r=0$ to a point on the ray $r=\pi/2$. For fixed directions of the vertices and fixed other vertices, $\mathcal F=\lambda\cdot\text{length}-\int\rho\,W\,dr$ is a convex function of the distance $t=|V|$ of a vertex (or of an end point) from $0$. Consequently, if the vertices are restricted to a region $\{|x|\le\mathcal R(r)\}$, the supremum of $\mathcal F$ over convex arcs is at most the supremum over polygons all of whose vertices satisfy $|V|=\mathcal R(r_V)$.
*Proof.* The length is convex in $t$. On an edge from $V$ to $V'$ the radius at the angle $r$ is $\frac{\sin(r_{V'}-r_V)}{\sin(r_{V'}-r)/t+\sin(r-r_V)/|V'|}=\frac t{\alpha t+\gamma}$ with $\alpha,\gamma\ge0$, a concave function of $t$. So $\mathcal F$ is convex in $t$. If a vertex $V$ of a convex polygon has $|V|<\mathcal R$, we move it in both directions until it lies on the chord of its neighbours, or until a neighbour becomes a flat vertex, or until $|V|=\mathcal R$. At one of the two ends $\mathcal F$ is not smaller. Each step reduces the number of vertices or the number of vertices with $|V|<\mathcal R$, so the process ends. Polygons are dense and $\mathcal F$ is continuous. ∎

*Proof of Lemma M.* By (1.2) $\rho\ge0.56$. Suppose $\mu':=\min\rho=\rho(x_m)\in[0.56,0.62)$.

**6.1 A mean value.** The ball $\mu'B$ touches $\partial K$ at $\mu'x_m$, so $K\subset\{|\langle x,x_m\rangle|\le\mu'\}$. Let $y_0=0.68$ and $W(r)=\sin r\sqrt{(y_0^2-\cos^2r)_+}$, $r$ the angle from $x_m$. For $0<b\le y_0$ we average (1.1) over the planes whose angle with $x_m^\perp$ has the sine $b$; with $\bar\rho(y)$ the mean of $\rho$ over $\{\langle\theta,x_m\rangle=\pm y\}$ this is $4\int_0^b\frac{\bar\rho(y)\,dy}{\sqrt{b^2-y^2}}\le2\pi$. Multiply by $b\,db$, integrate over $[0,y_0]$, and use $\int_y^{y_0}\frac{b\,db}{\sqrt{b^2-y^2}}=\sqrt{y_0^2-y^2}$:
$$\frac1\pi\int_0^\pi\Big(\frac12\int_{-\pi/2}^{\pi/2}\rho_{S_\varphi}(r)\,W(|r|)\,dr\Big)d\varphi=\int_0^{y_0}\bar\rho(y)\sqrt{y_0^2-y^2}\,dy\le\frac{\pi y_0^2}4,\tag{6.1}$$
$S_\varphi$ the sections by the planes through $x_m$. We show that $\frac12\int\rho_SW>\frac{\pi y_0^2}4$ for every single $S=S_\varphi$. This is a contradiction.

**6.2 The class.** $S$ is convex, $S=-S$, with perimeter $2\pi$, lies in the strip $|s|\le\mu'$, and contains $(0,\mu')$. Let $a=\rho_S(\pi/2)\ge\mu'$. For $V\in S$ at the angle $r$ the orthogonal direction makes the angle $\frac\pi2-r$ with $x_m$, so $\rho_S(V^\perp)\le\mu'/\sin r$; by (1.3) $|V|\le\mathcal R(r):=\min\{M_*,\frac{\mu'}{\cos r},\beta^{-1}(\min(1,\frac{\mu'}{\sin r}))\}$. In particular $a\le\beta^{-1}(\mu')$. The support line at $(a,0)$ has a tilt $\kappa$, $z\le a+\kappa s$, with $|\kappa|\le\min\{\sqrt{a^2/\mu'^2-1},a/\mu'\}$ (its distance from $0$ is at least $\mu'$, and $(0,-\mu')\in S$).

**6.3 Branch and bound.** By Lemma 4 with the weight $\frac12W$: $\frac12\int\rho_SW\ge\lambda\pi-\sup\mathcal F_{\rm right}-\sup\mathcal F_{\rm left}$, and the suprema are taken over polygons with vertices on the boundary of a region that contains $S$. `code_A4/lemma_m.c` divides the set of all $(\mu',a,\kappa)$ into cells $[\mu_1',\mu_2']\times[a_1,a_2]\times[\kappa_1,\kappa_2]$. In a cell the region is the largest one: strip $s\le\mu_2'$, line $z\le a_2+\kappa_2s$ (right), $z\le a_2-\kappa_1s$ (left), and a convex polygon that contains $\{|x|\le\mathcal R_c(r)\}$, $\mathcal R_c=\min(M_*,\beta^{-1}(\min(1,\mu_2'/\sin r)))$, with nodes on 301 rays per quadrant, at the angles $kD$, $D=\frac\pi{600}$; the corners of the region are further nodes. By Lemma 4 for the end points $(0,\mu')$, $(a,0)$ (with a fixed region) it suffices to take $\mu'\in\{\mu_1',\mu_2'\}$, $a\in\{a_1,a_2\}$.
*Integrals.* With $y=\cos r$ the measure is $W\,dr=\sqrt{y_0^2-y^2}\,dy$. On a chord $\rho=h/\cos(r-m)$ is convex in $r$; so by Jensen's inequality the integral over the cell between two neighbouring nodes is at least the mass times $\rho(\bar r)$, $\bar r$ the centre of mass. This gives lower bounds for $\int\rho W$.
*Vertices between nodes.* Let a vertex $V$ move on a straight segment of the boundary between two nodes, of length $\le d$, with neighbours $P,P'$; $\gamma_i$ the angles between the segment and the two edges, $\ell_i$ their lengths, $h_i$ the distances of their lines from $0$. For $\rho$ on the edge $PV$: $\rho=N/\mathcal D$, $N,\mathcal D$ affine in the parameter $t$, $\mathcal D=u(r)\times(V-P)$, so $\rho''=-2\mathcal D'\rho'/\mathcal D$, $|\mathcal D'|\le1$, $|\mathcal D|=\ell\cos\eta$, $|\rho'|\le\frac{\sigma|\sin\gamma|}{\ell\cos\eta}$ at the distance $\sigma$ from $P$, where $\cos\eta=h/\rho$. As $W\,dr\le y_0\,dr$ and $dr=\frac{\cos\eta}\rho d\sigma$, $\frac12\int|\rho''|W\,dr\le\frac{y_0|\sin\gamma|}{2h}$. The kink at $V$ contributes a negative term to the second derivative of $\int\rho W$ (the polygon is convex at $V$, because the region is convex). So $\mathcal F''\ge\sum_i\big(\frac{\lambda\sin^2\gamma_i}{\ell_i}-\frac{y_0|\sin\gamma_i|}{2h_i}\big)\ge-\sum_i\frac{\ell_iy_0^2}{16\lambda h_i^2}$, and moving $V$ to one of the two nodes costs at most $\frac{d^2}8\sum_i\frac{\ell_iy_0^2}{16\lambda h_i^2}$.
*The distances $h_i$, first case: both end points $P,V$ of the edge are on the boundary of the region.* Then $h\ge\mu_1'/\sqrt2$. Proof: the region contains the quarter disc of radius $\mu_1'$, so $|P|,|V|\ge\mu_1'$. Let $F$ be the foot of the perpendicular from $0$ to the line $g$ of the edge, $r_P<r_V$. If $F$ is between $P$ and $V$, one of the angles at $0$ is $\le45^\circ$. If $F$ is beyond $V$ and in the quadrant, then $|F|\ge\mu_1'$, because otherwise $F$ and hence $V$ would be interior points. If $F$ is beyond $V$ and not in the quadrant, then $g$ meets the $z$-axis between $V$ and $F$ in a point $(\gamma,0)$ that is not interior, $\gamma\ge a_2$; $P$ satisfies $z_P\le a_2+\kappa^+s_P$ ($\kappa^+\ge0$ the positive part of the tilt used), so $h\ge\gamma/\sqrt{1+(\kappa^+)^2}\ge\mu_1'$. If $F$ is beyond $P$, the same argument gives $|F|\ge\mu_1'$, or $g$ meets the $s$-axis in $(0,\sigma)$, $\sigma\ge\mu_2'$, and rises from there to $V$; as $s_V\le\mu_2'$, $g$ is the line $s=\mu_2'$.
*Second case: $P$ is the end point $(0,\mu_q')$.* If $r_V\le\arccos y_0$, then $W=0$ on the edge. Otherwise $z_V\ge0.4$, $s_V-\mu_q'\le\mu_2'-\mu_1'\le0.003$, and $h\ge\mu_1'/\sqrt2$ by the same arguments.
*Third case: one end point is $E=(a_1,0)$, $a_1<a_2$, the other is $V=(z,s)$.* Let $\Delta=a_2-a_1$, $c=\sqrt{1+(\kappa^+)^2}$. If $z\le a_1$, again $h\ge\mu_1'/\sqrt2$. If $z>a_1$, then $\ell\le\Delta+cs$ and $h=a_1s/\ell$, so $\ell/h^2\le\phi(s):=(\Delta+cs)^3/(a_1s)^2$, and $\phi(s)\le\max(\phi(s_1),\phi(\mu_2'))$ for $s\ge s_1$, where $s_1$ is the ordinate of the node at the angle $\frac\pi2-D$. If $V$ is at an angle $>\frac\pi2-D$, we replace in $\int\rho W$ (not in the length) the edge $VE$ by $VE_2$, $E_2=(a_2,0)$. The two radii on these edges satisfy $\frac1\rho-\frac1{\rho_2}=\big(\frac1{a_1}-\frac1{a_2}\big)\frac{\sin(r-r_V)}{\sin(\pi/2-r_V)}$, so $\frac12\int\rho W$ changes by at most $\frac12y_0D\Delta\hat\rho^2/(a_1a_2)$, $\hat\rho$ the largest radius of the region at these angles; and the new edge has $h\ge\mu_1'/\sqrt2$, its second derivative costs at most $\frac{d^2}8\cdot\frac{y_0}{\sqrt2\mu_1'}$. All these numbers are subtracted for $a=a_1$ (`E1`, `E2`, `E3` in the program).
*Number of vertices.* On a segment there are at most two vertices (others are flat). We move the vertices one after the other, each until it reaches a node or meets a neighbour. Let $x_j$ be the position of $V_j$ on the boundary of the region, measured by length, and $B$ the length of the boundary. When $V_j$ moves, $\ell_1+\ell_2\le x_{j+1}-x_{j-1}'$, where $x_{j-1}'$ differs from $x_{j-1}$ by at most the length of a segment. So the sum over all vertices is at most $4B$, plus $\Delta+\mu_2'-\mu_1'$ for the end points. The total cost of both arcs is at most $\frac{d^2}8\cdot\frac{y_0^2}{16\lambda}\cdot\frac2{\mu_1'^2}\big(4(B_{\rm right}+B_{\rm left})+2\Delta+2(\mu_2'-\mu_1')\big)$; the program subtracts it.
*Rounding.* Every value is a sum of at most $10^4$ terms of size $\le10$ with relative errors $\le10^{-14}$, so the errors are below $10^{-9}$; every accepted cell has a slack $\ge10^{-5}$.
*Result* (`lemma_m.out`, 4 minutes): all cells with $\mu'\in[0.56,0.62]$ are accepted. ∎
*Test.* A direct minimization over polygons (floating point) gives $\frac12\int\rho_SW\big/\frac{\pi y_0^2}4\ge1.0016$ for $\mu'=0.62$, attained by a parallelogram that is almost a rectangle; for $\mu'=0.63$ the claim is false.

## 7. Conclusion

(P) (Section 3), (Q) (Section 5) and Theorem 9 give Theorem 10. ∎

**Corollary 11.** Let $n\ge3$ and let $K\subset\mathbb R^n$ be an origin-symmetric convex body all of whose sections by two-dimensional subspaces have the same perimeter. Then $K$ is a ball. *Proof.* Every section by a three-dimensional subspace is a ball by Theorem 10, with a radius determined by the perimeter. ∎

## 8. Literature

*Source.* R. J. Gardner, *Geometric Tomography*, 2nd ed., Cambridge 2006, Problem 7.6 (perimeters of central sections, existence and uniqueness). *Known before:* analytic families (A. Rusu, thesis 2008); polytopes (V. Yaskin 2010); $C^1$ bodies of revolution (Howard, Nazarov, Ryabogin, Zvavitch, unpublished, as reported in the literature); $C^2$-neighbourhood of the ball and convex bodies of revolution, `targets/central-section-perimeters`; Hausdorff neighbourhood of the ball and polars of zonoids, [A1], [A2]. The other half of the problem (two different bodies with the same perimeters) has a negative answer according to `targets/central-section-perimeters-2`.
*Tools.* Funk transform and its inversion; null Lagrangians; calibrations; linear programming for multipliers; interval arithmetic. *Verdict:* Theorem 10: NEW AS FAR AS WE CAN TELL (searches as in [A1], Section 11; to be repeated by the recorder).

## 9. Steps to attack

1. Lemma 1: the constants $(-1)^m\frac m\pi$ and the second factor $(-1)^m$. 2. Lemma 2: the integration by parts and the cancellation of $f$. 3. Proposition 3: the list of $l_\bullet,z_\bullet$ against `basis` and `terms` in `verify_q.py`. 4. Theorem 9, Step 3: the order of the limits, upper semicontinuity, support slopes at points where $K$ is not differentiable. 5. (1.3), (1.4): the region $\Omega$. 6. `PLANAR_LOWER.md`: Proposition 2, Section 4 (rounding of the angles), and the program. 7. `PLANAR_UPPER.md`, Section 2. 8. (Q): one of the two programs. 9. Section 6 only concerns the second route.

## 10. Files

*Main line.* `code_PL/`: `lower.cpp`, `run_lower.sh a`, `cells_56.txt`, `out56_?.txt`. `code_Q2/`: `certificate_56c.txt`, `lower_target_56.txt`, `qcheck.cpp`, `run_56c.out`. `code_A4/`: `verify_q.py`, `verify_q_56c.out`, `planar_tables_56.txt`, `upper_56.py`, `upper_56.out`; `verify_identities.py`, `check_program_terms.py` with outputs, `a4_lib.py`.
*Commands.* `code_PL/run_lower.sh a` (5 minutes); in `code_Q2/`: `g++ -O3 -march=native -frounding-math -ffp-contract=off -o qcheck qcheck.cpp; ./qcheck certificate_56c.txt lower_target_56.txt 0.08 0.56 0 1 0.002` (20 seconds); in `code_A4/`: `python3 upper_56.py` and
`python3 verify_q.py ../code_Q2/certificate_56c.txt planar_tables_56.txt .0035 .01 .003 .06 .56:.565:.00025:.0005 .565:.58:.0005:.001 .58:.66:.001:.0025 .66:.8:.001:.0025 .8:1:.002:.005 1:1.2114:.003:.0075` (10 minutes).
*Second route.* `code_A4/`: `certificate_Q.txt`, `planar_tables.txt`, `verify_q.out`, `lemma_m.c`, `lemma_m.out`; `code_PL/run_lower.sh b`; `code_PU/`.
*Other.* `lp_a4w.py` (linear program), `lower_cells.c` (floating point); `certificate.txt`, `certificate_check.out`, `lower_table.txt`, `run_*.py` belong to the superseded numbers of `NOTE_A4.md`.

## 11. Proposed sheet text (LaTeX)

```latex
\item[(vii)] \emph{The global theorem.} Every origin-symmetric convex body $K\subset\mathbb R^3$ whose central sections all have the same perimeter is a ball. Hence the same holds in $\mathbb R^n$, $n\ge3$, for sections by two-dimensional
subspaces. The proof is computer-assisted (interval arithmetic, and double precision with explicit error bounds). \emph{Proof in brief.} Normalize $\mathrm{per}_K\equiv2\pi$ and integrate this equation and its Laplacian in $u$ against $R^{-1}(\rho_K-1)$, $R$ the Funk transform. Together with
total derivatives along great circles and the null-Lagrangian identity for the determinant of the curvature $Q\ge0$ this gives $\int_{S^2}(\dots)=0$, where the integrand at $\theta$ is affine in $Q$, $\det Q$ and depends otherwise only on
$\rho_K(\theta)$, $|\nabla\log\rho_K(\theta)|$ and on the integrals $\int(\rho_K-\rho_K(\theta))\,dr/|\sin r|$ over the sections by the planes through $\theta$. All these sections have the perimeter $2\pi$ and pass through the same point, so the
integrals are controlled by an extremal problem for planar convex curves. With explicit multipliers the integrand is $\ge t\,|\nabla\log\rho_K|^2$, $t>0$; so $\rho_K$ is constant.
```

## Errata after the audit (appended by the recorder, 22 December 2026, 13:49 PT)

The text above is the version that was checked (md5 `b3e27777e28de28585e3a8bb67743f33`); it was not changed. Theorem 10, Theorem 9 and Corollary 11 stand as printed, and no number changes. See `AUDIT.md`, part 4.

1. **Section 3.3 and `PLANAR_LOWER.md` (required by the audit).** Two sentences are added to the proof of Theorem PL (a), H1 (Proposition 2, Step 4: the edge through $P$ on the line $s=-\rho_0-z$) and H2 (Section 4.2: the case $P\times V<0$ in type (C)). They are written out in "Errata after the audit" of `PLANAR_LOWER.md`, items 1 and 2, with two smaller remarks (items 3 and 4).
2. **Table of parts, first line** (= `ERRATA_A4.md`, item 8). The bound $\rho\ge0.56$ in the form of [A2], (1.4), rests on a computation in one variable. It is not needed: `blind_reconstruction_A2.md`, Lemma 1, proves $\rho\ge0.57$ by hand (also on the sheet N114, proof of Theorem 3, Step 1), and `blind_reconstruction_B4.md`, Lemma 1.1(c), proves $\rho>0.577$.
3. **(2.2) and 3.2** (= `ERRATA_A4.md`, item 9). (2.2) is Lemma 1 of [A3] plus a total derivative along $C_u$. $U$ is finite, because $\lambda=1$ is admissible. Moreover `blind_reconstruction_B4.md`, Lemma 4.1, proves the first formula of 3.2 for every $\lambda>0$, without the condition $\Sigma>2A$; the second formula is weaker where it applies, so the case distinction can be dropped. The function $U$ does not increase by this, and (Q) remains true.
4. **Section 4, Theorem 9, Step 3.** The upper semicontinuity of $A_\theta(\varphi)$ can be replaced by continuity: $\rho$ is Lipschitz, so the part $|r|<\eta$ of the integral is at most $C\eta$, uniformly in $(\theta,\varphi)$, also for the mollified functions.
5. **Section 6 (second route: Lemma M, Theorem PL (b), Proposition I, `certificate_Q.txt`)** was not audited. It is not used for Theorem 10, and it is not part of the record.
6. **Section 8, novelty.** The searches were repeated on 22 December 2026 (`audit_hostile_A4.md`, Section 7; `blind_reconstruction_B4.md`, Section 9; `AUDIT.md`, part 4): no other proof and no counterexample was found.
