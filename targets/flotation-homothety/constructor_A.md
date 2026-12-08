# Constructor A — flotation-homothety (P144-Q1): continuation from the D → 1/2 limit

Mechanism assigned: continuation from the limit problem (Radon curves) by linearisation / Lyapunov–Schmidt; or rigidity, or the exact
obstruction. First pass, 2026-12-08. Tags: [proved] = full proof below, unaudited; [conditional on X]; [numerical]; [failed].

## 0. Summary
- **Statement chosen.** (Q+w) of `NOTE.md` §4: *if origin-symmetric $K_n$ satisfy $K_n^{D_n}=\lambda_nK_n$ with $D_n\to\frac12$ and
  $A_nK_n\to K_0$ in $C^2$ (support functions; $A_n\in GL(2)$) with $K_0$ of class $C^2_+$, then $K_0$ is an ellipse.* This is the
  negation of the strong (continuation) form of (Q−).
- **Theorem 9 [proved].** (Q+w) holds. Hence the suggested continuation route **[failed]**, and the obstruction is explicit. Write the
  equation as $\Phi_\lambda(K)\equiv$ const with $\Phi_\lambda\to\Phi_0=h_K(\theta)\rho_K(\theta+\frac\pi2)$ (Radon / planar fifth
  Busemann–Petty). Then $\Phi_\lambda=\Phi_0+\lambda^2\Psi_2+o(\lambda^2)$. On a Radon body the cokernel of $d\Phi_0$ consists of the
  functions that are odd under the conjugacy involution $\psi$, and the order-$\lambda^2$ solvability condition reads
  $$k(x^*)=k(x)\qquad(x\in\partial K_0),$$
  where $k=\kappa/h^3$ is the centro-affine curvature and $x^*$ the conjugate point. Every Radon body satisfies
  $k(x)\,k(x^*)=c^{-4}$, so the two together force $k\equiv$ const, i.e. an ellipse.
- The proof does not use a Lyapunov–Schmidt reduction. It uses two exact facts valid for *every* $C^2_+$ symmetric body: the
  quadratic-defect inequality $0\le F-F\circ\psi\le C|F'|^2$ for $F=\Phi_0(K)$ (Lemma 8), and the midpoint/Dupin characterization of
  $K^D=\lambda K$ (Lemma 1). The latter includes a self-contained planar proof that, for symmetric $K$, every cutting line supports
  $K_\delta$.
- **Remaining gap.** (i) Uniform local rigidity near ellipses as $D\to\frac12$ (Lemma L*, §7); with it, (Q+) follows in every
  $C^{2,\alpha}$-bounded class. (ii) Regularity: solutions that lose $C^2$ bounds. Their limits are non-smooth Radon bodies
  (corners at $x$ ↔ flat pieces at $x^*$, e.g. the affine-regular hexagon), and these are the only remaining room for symmetric
  counterexamples near $D=\frac12$.
- Numerics [numerical]: the expansion, all Radon identities (to $10^{-9}$–$10^{-13}$) and the size of the obstruction were checked.
  Levenberg–Marquardt for $K^D=\lambda K$ started at a non-elliptic Radon body converges to the disc. With the Radon coordinate frozen,
  the best residual is $\approx0.038\lambda^2$ for $\lambda=0.1,0.05,0.025$ (§8).

Conventions. $e(\theta)=(\cos\theta,\sin\theta)$, $e'(\theta)=e(\theta+\frac\pi2)$, $R$ = rotation by $+\frac\pi2$,
$\det(v,w)=\langle Rv,w\rangle$. A *symmetric body* is a compact convex $K=-K$ with $0\in\operatorname{int}K$. $C^2_+$: $h=h_K\in C^2$
and $r:=h+h''>0$ ($r$ = radius of curvature as a function of the normal angle). Then $x(\theta)=h e+h'e'$ is the unique boundary point
with outer normal $e(\theta)$, and $x'=r\,e'$. Also $\rho=\rho_K$, $A(\theta,t)=A_K(\theta,t)=|K\cap\{\langle x,e(\theta)\rangle\ge t\}|$,
and $\ell(\theta,u)$ is the chord function. For $C^1$ strictly convex $K$, $p(\varphi)$ denotes the normal angle of the boundary point with
polar angle $\varphi$.

## 1. Reformulation for symmetric bodies

**Lemma 1.** Let $K$ be a symmetric body and $0<\delta<|K|/2$; let $t(\theta)=t_K(\theta,\delta)$ be the level with $A(\theta,t(\theta))=\delta$.
(a) $0<t(\theta)<h(\theta)$ and $t(\theta+\pi)=t(\theta)$.
(b) $h_{K_\delta}=t$.
(c) Consequently, for $\lambda>0$: $K_\delta=\lambda K\iff A(\theta,\lambda h(\theta))=\delta$ for all $\theta$. In particular
$K^D=\lambda K$ (with $\delta=D|K|$) iff $\lambda\in(0,1)$ and
$$\Phi_\lambda(K)(\theta):=\frac{|K|/2-A(\theta,\lambda h(\theta))}{2\lambda}=\frac1{2\lambda}\int_0^{\lambda h(\theta)}\ell(\theta,u)\,du=\frac12\int_0^{h(\theta)}\ell(\theta,\lambda v)\,dv\equiv\frac{(\frac12-D)|K|}{2\lambda}.$$
(d) If $K$ is $C^1$ and strictly convex and $\lambda\in(0,1)$, then $\theta\mapsto A(\theta,\lambda h(\theta))$ is constant iff, for every
$\theta$, the chord $K\cap\{\langle x,e(\theta)\rangle=\lambda h(\theta)\}$ has midpoint $\lambda x(\theta)$.

*Proof.* (a) $x\mapsto-x$ maps $K\cap\{\langle x,e\rangle\ge0\}$ onto $K\cap\{\langle x,e\rangle\le0\}$, so $A(\theta,0)=|K|/2>\delta$. Also
$A(\theta,\cdot)$ is continuous and strictly decreasing on $[-h(\theta+\pi),h(\theta)]$ (Cavalieri: $\partial_tA=-\ell<0$ inside) with $A(\theta,h(\theta))=0$,
so $0<t(\theta)<h(\theta)$. Next, $\{x\in K:\langle x,e(\theta+\pi)\rangle\ge t\}=-\{z\in K:\langle z,e(\theta)\rangle\ge t\}$, so
$A(\theta+\pi,t)=A(\theta,t)$ and $t(\theta+\pi)=t(\theta)$.

(b) *Step 1: $C^1$ strictly convex $K$.* Write points of the line $L(\theta,t)=\{\langle x,e(\theta)\rangle=t\}$ as $te(\theta)+ue'(\theta)$. For
$-h(\theta+\pi)<t<h(\theta)$ the line meets $\partial K$ transversally at two points $P_\pm=te+u_\pm e'$, $u_-<u_+$, with outer normals $n_\pm$
and $\langle e',n_+\rangle>0>\langle e',n_-\rangle$. By the implicit function theorem, $u_\pm(\theta,t)$ are $C^1$ with
$$\partial_tu_\pm=-c_\pm,\qquad \partial_\theta u_\pm=u_\pm c_\pm-t,\qquad c_\pm:=\frac{\langle e,n_\pm\rangle}{\langle e',n_\pm\rangle}.\tag{1.1}$$
For $\partial_t$: moving the line by $dt$ in direction $e$, the endpoint moves along the tangent, $\langle dt\,e+du\,e',n_\pm\rangle=0$. For
$\partial_\theta$: $\frac{d}{d\theta}(te+ue')=te'-ue+(\partial_\theta u)e'$ must be tangent. Next, $A$ is $C^1$ with
$$\partial_tA=-\ell=-(u_+-u_-),\qquad \partial_\theta A=\tfrac12(u_+^2-u_-^2).\tag{1.2}$$
The first is Cavalieri. For the second: as $\theta$ increases, the function $\langle x,e(\theta)\rangle-t$ has $\theta$-derivative
$\langle x,e'(\theta)\rangle=u$ at the point $te+ue'$. Hence the cap gains area at speed $u$ per unit length on the part $u>0$ of the chord
and loses it on $u<0$, so $\partial_\theta A=\int_{u_-}^{u_+}u\,du$. (Formally: $A(\theta,t)=\int_K\mathbf 1\{\langle x,e(\theta)\rangle\ge t\}dx$;
differentiate under the integral with the coarea formula along the transversal chord; continuity of the right side follows from that of $u_\pm$.)
By the implicit function theorem $t=t(\theta)$ is $C^1$, and by (1.2)
$$t'=\frac{u_+^2-u_-^2}{2(u_+-u_-)}=\frac{u_++u_-}2,\tag{1.3}$$
i.e. the point $m(\theta):=te+t'e'$ is the midpoint of the chord. By (1.1) the right side of (1.3) is $C^1$ in $\theta$ along $t=t(\theta)$,
so $t\in C^2$, and
$$t''=\tfrac12\bigl[\partial_\theta u_++\partial_\theta u_-+t'(\partial_tu_++\partial_tu_-)\bigr]=\tfrac12\bigl[u_+c_++u_-c_--2t-t'(c_++c_-)\bigr],$$
$$t+t''=\tfrac12\bigl[c_+(u_+-t')+c_-(u_--t')\bigr]=\frac\ell4\,(c_+-c_-).\tag{1.4}$$
Claim: $c_+\ge c_-$. Use coordinates in which $e(\theta)=(0,1)$, so $e'=(-1,0)$ and the chord is horizontal at height $t$. Let the arc
of $\partial K$ from the lowest point (height $-h(\theta)$) to the highest point (height $h(\theta)$) on the right be the graph $X=f(Y)$,
$Y\in[-h,h]$. Then $f$ is concave and $C^1$ on the open interval. By the symmetry $K=-K$, the left arc is $X=-f(-Y)$. The right endpoint
of the chord is $P_-=(f(t),t)$, with outer normal $\propto(1,-f'(t))$; the left endpoint is $P_+=(-f(-t),t)$, with outer normal
$\propto(-1,f'(-t))$. Hence $c_-=f'(t)$, $c_+=f'(-t)$, and $c_+-c_-=f'(-t)-f'(t)\ge0$ since $f'$ is non-increasing and $t>0$. So $t+t''\ge0$.
A $C^2$ function $t$ with $t+t''\ge0$ is a support function: for fixed $\theta_0$, $g(\varphi)=t(\varphi)-\langle m(\theta_0),e(\varphi)\rangle$
satisfies $g+g''=t+t''\ge0$ and $g(\theta_0)=g'(\theta_0)=0$. Hence
$g(\varphi)=\int_{\theta_0}^{\varphi}\sin(\varphi-s)(t+t'')(s)\,ds\ge0$ for $|\varphi-\theta_0|\le\pi$. So $m(\theta_0)\in K_\delta=\bigcap W^-(\varphi,t(\varphi))$,
and $h_{K_\delta}(\theta_0)\ge\langle m(\theta_0),e(\theta_0)\rangle=t(\theta_0)$. The reverse inequality is trivial.
*Step 2: general symmetric $K$.* Let $K_j\to K$ be symmetric, $C^1$ and strictly convex, e.g. $K_j=((K+j^{-1}B)^\circ+j^{-1}B)^\circ$: the
polar of a $C^1$ body is strictly convex and conversely, and adding a disc preserves strict convexity and gives $C^1$. Since $|K_j|\to|K|$,
$A_{K_j}\to A_K$ uniformly, and $\partial_tA_{K_j}=-\ell_{K_j}\le-c<0$ uniformly near the relevant levels (all $K_j\supset rB$), we get
$t_{K_j}(\cdot,\delta)\to t_K(\cdot,\delta)$ uniformly. A uniform limit of support functions (sublinear extensions) is a support function, so $t_K$
is the support function of $L=\{x:\langle x,e(\varphi)\rangle\le t_K(\varphi)\ \forall\varphi\}=K_\delta$.

(c) If $K_\delta=\lambda K$, then (b) gives $t=h_{K_\delta}=\lambda h$, i.e. $A(\theta,\lambda h(\theta))=\delta$. Conversely, $t=\lambda h$ gives
$K_\delta=\bigcap_\theta\{\langle x,e(\theta)\rangle\le\lambda h(\theta)\}=\lambda K$. By (a), $\lambda h=t<h$, so $\lambda<1$. Cavalieri
gives $|K|/2-A(\theta,s)=\int_0^s\ell(\theta,u)du$ for $s\ge0$.

(d) $\frac{d}{d\theta}A(\theta,\lambda h(\theta))=\frac12(u_+^2-u_-^2)-\lambda h'(u_+-u_-)=\ell\,(\frac{u_++u_-}2-\lambda h')$, with $u_\pm$
taken at $(\theta,\lambda h(\theta))$. This vanishes iff the midpoint $\lambda h e+\frac{u_++u_-}2e'$ equals $\lambda(he+h'e')=\lambda x(\theta)$
(recall $h'=\langle x(\theta),e'\rangle$ for strictly convex $K$). $\square$

*Remarks.* (b) is the planar case of the Meyer–Reisner theorem (`NOTE.md` §3); the proof above is self-contained. Formula (1.4) shows
$t+t''>0$ for strictly convex symmetric $K$. Lemma 1(c) fails for non-symmetric $K$ (the cutting levels are not $\pi$-periodic).

## 2. The limit $D\to\frac12$: Radon bodies

**Proposition 2.** (a) If $K$ is a symmetric body with $r B\subset K\subset RB$ and $0<\lambda\le r/(2R)$, then
$\|\Phi_\lambda(K)-\Phi_0(K)\|_\infty\le R^3\lambda/r$, where $\Phi_0(K)(\theta)=h(\theta)\rho(\theta+\frac\pi2)=\frac12h(\theta)\ell(\theta,0)$.
(b) Let $K_n$ be symmetric with $K_n^{D_n}=\lambda_nK_n$. After applying linear maps (John position: $B\subset K_n\subset\sqrt2B$), $D_n\to\frac12$
iff $\lambda_n\to0$. In that case every Hausdorff limit point $K_0$ of $(K_n)$ is a Radon body, $\Phi_0(K_0)\equiv c_0$, and
$c_0=\lim\frac{(1/2-D_n)|K_n|}{2\lambda_n}$.

*Proof.* (a) $\ell(\theta,\cdot)$ is concave on $[-h(\theta+\pi),h(\theta)]\supset[-r,r]$ (Brunn) and takes values in $[0,2R]$, so it is
$4R/r$-Lipschitz on $[-r/2,r/2]$. For $v\le h(\theta)\le R$ we have $\lambda v\le r/2$, hence
$|\Phi_\lambda-\Phi_0|\le\frac12\int_0^{h}\frac{4R}r\lambda v\,dv=\frac{R\lambda h^2}r\le\frac{R^3\lambda}r$.
(b) Linear maps preserve $D$, $\lambda$ and symmetry, since $(AK)^D=A(K^D)$. By Lemma 1(c), $(\frac12-D_n)|K_n|=\int_0^{\lambda_nh_n(\theta)}\ell_n(\theta,u)\,du$.
With $B\subset K_n\subset\sqrt2B$ we have $\ell_n(\theta,u)\ge2\sqrt{1-u^2}$ and $h_n\ge1$, so
$(\frac12-D_n)|K_n|\ge\int_0^{\min(\lambda_n,1/2)}\sqrt3\,du$; hence $D_n\to\frac12$ forces $\lambda_n\to0$. Conversely
$(\frac12-D_n)|K_n|\le\lambda_n\sqrt2\cdot2\sqrt2$. By Blaschke selection a subsequence converges to some $K_0$ with $B\subset K_0\subset\sqrt2B$.
Support and radial functions then converge uniformly, so $\Phi_0(K_n)\to\Phi_0(K_0)$ uniformly. By (a) and Lemma 1(c),
$\Phi_0(K_n)=c_n+O(\lambda_n)$ with constants $c_n$, so $\Phi_0(K_0)$ is constant. $\square$

So for solutions the equation $\lambda^{-1}K^D=K$, i.e. $\Phi_\lambda(K)\equiv$ const, becomes in the limit $\Phi_0(K)\equiv c$, that is
$h_K(\theta)\,\mathrm{vol}_1(K\cap e(\theta)^\perp)=2c$ (planar fifth Busemann–Petty). Since $\rho_{IK}(\theta)=2\rho_K(\theta+\frac\pi2)$, this is
equivalent to $R^{-1}K=c\,K^\circ$ and to $K=2c\,(IK)^\circ$: $K$ is a multiple of its polar intersection body. This is the limit in the suggested angle. Moreover $\frac12-D=\frac{2\lambda c}{|K|}(1+O(\lambda^2))$ near a $C^2$ Radon body (by Lemma 4 below).

## 3. Second-order expansion

For a $C^2_+$ symmetric body and $\theta\in\mathbb R$ let $y(\theta)=\rho(\theta+\frac\pi2)e'(\theta)$, let $\psi(\theta)=p(\theta+\frac\pi2)$ be the normal
angle at $y(\theta)$ (so $x(\psi(\theta))=y(\theta)$), $\kappa_y(\theta)=1/r(\psi(\theta))$, and $a(\theta)=\cos(\psi(\theta)-\theta-\frac\pi2)=\langle e(\psi),e'\rangle$.
This is the sine of the angle between the tangent at $y$ and the line $0y$. Since $h(\psi)=\langle y,e(\psi)\rangle\ge r_{\rm in}$ and $|y|\le R$,
$a\ge r_{\rm in}/R>0$.

**Lemma 3 (chord endpoints).** Let $K$ be $C^2_+$ symmetric with $r_{\rm in}B\subset K\subset RB$ and $r_{\min}\le r\le r_{\max}$. There is
$u_0=u_0(r_{\rm in},R,r_{\min},r_{\max})>0$ such that for $|u|\le u_0$ the chord $\{\langle x,e(\theta)\rangle=u\}$ meets $\partial K$ at
$x(\phi(\theta,u))$ near $y(\theta)$ and at $-x(\phi(\theta,-u))$ near $-y(\theta)$, where $\phi(\theta,0)=\psi(\theta)$.
Then $w(\theta,u):=\langle x(\phi(\theta,u)),e'(\theta)\rangle$ is $C^2$ in $(\theta,u)$ and $\ell(\theta,u)=w(\theta,u)+w(\theta,-u)$. Moreover
$$\partial_uw=-\cot(\phi-\theta),\quad \partial_u^2w=-\frac1{r(\phi)\sin^3(\phi-\theta)},\quad \partial_\theta\phi=\frac{w}{r(\phi)\sin(\phi-\theta)},\quad
\partial_\theta\partial_uw=\frac{\partial_\theta\phi-1}{\sin^2(\phi-\theta)},$$
and in particular $\partial_u^2w(\theta,0)=-\kappa_y/a^3$. (Disc check: $w=\sqrt{1-u^2}$, $\phi-\theta=\arccos u$.)

*Proof.* $G(\phi,\theta,u)=\langle x(\phi),e(\theta)\rangle-u=h(\phi)\cos(\phi-\theta)-h'(\phi)\sin(\phi-\theta)-u$ is $C^1$ with
$\partial_\phi G=-r(\phi)\sin(\phi-\theta)$. At $u=0$ the root near $\theta+\frac\pi2$ is $\psi(\theta)$, with $\sin(\psi-\theta)=a\ge r_{\rm in}/R$.
The implicit function theorem, with these uniform bounds, gives a $C^1$ root $\phi(\theta,u)$ for $|u|\le u_0$, and
$\partial_u\phi=-1/(r\sin(\phi-\theta))$, $\partial_\theta\phi=-\partial_\theta G/\partial_\phi G=\langle x(\phi),e'(\theta)\rangle/(r\sin(\phi-\theta))$.
Since $x'(\phi)=r(\phi)e'(\phi)$: $\partial_uw=r\cos(\phi-\theta)\partial_u\phi=-\cot(\phi-\theta)$, which is $C^1$. Also
$\partial_\theta w=r\cos(\phi-\theta)\partial_\theta\phi-\langle x(\phi),e(\theta)\rangle=w\cot(\phi-\theta)-u$, which is $C^1$. So $w\in C^2$, and the
formulas follow by differentiating. By symmetry $K=-K$, the other endpoint at level $u$ is the reflection of the endpoint near $y$ at level
$-u$; its $e'$-coordinate is $-w(\theta,-u)$, so $\ell=w(\theta,u)+w(\theta,-u)$. $\square$

**Lemma 4 (expansion).** Let $\mathcal K$ be a family of $C^2_+$ symmetric bodies with common constants $r_{\rm in},R,r_{\min},r_{\max}$, and
suppose the functions $\partial_u^2w$, $\partial_\theta\partial_uw$ of Lemma 3 have a common modulus of continuity $\omega$ on
$\mathbb R\times[-u_0,u_0]$. This holds for any set of support functions that is relatively compact in $C^2$ with $C^2_+$ limits, by
the explicit formulas. Put $\Psi_2(K)(\theta)=-\dfrac{h(\theta)^3\kappa_y(\theta)}{6a(\theta)^3}$ and $E_\lambda(K)=\Phi_\lambda(K)-\Phi_0(K)$. Then
uniformly over $\mathcal K$ and $\theta$, as $\lambda\to0$:
$$E_\lambda(K)=\lambda^2\Psi_2(K)+O(\lambda^2\omega(R\lambda)),\qquad \frac{d}{d\theta}E_\lambda(K)=O(\lambda^2)+O(\lambda\,\omega(R\lambda)).$$

*Proof.* By Lemma 3 and $\partial_u\ell(\theta,0)=0$ (evenness),
$\ell(\theta,u)-\ell(\theta,0)=\int_0^u(u-s)[\partial_u^2w(\theta,s)+\partial_u^2w(\theta,-s)]ds=\partial_u^2w(\theta,0)u^2+O(u^2\omega(|u|))$.
Insert into $E_\lambda=\frac12\int_0^{h}[\ell(\theta,\lambda v)-\ell(\theta,0)]dv$ to get $E_\lambda=\frac{\lambda^2h^3}{6}\partial_u^2w(\theta,0)+O(\lambda^2\omega(R\lambda))$,
which is the first claim since $\partial_u^2w(\theta,0)=-\kappa_y/a^3$. For the derivative,
$E_\lambda'=\frac12h'(\theta)[\ell(\theta,\lambda h)-\ell(\theta,0)]+\frac12\int_0^h[\partial_\theta\ell(\theta,\lambda v)-\partial_\theta\ell(\theta,0)]dv$.
The first term is $O(\lambda^2)$. For the second, $\partial_u\partial_\theta\ell(\theta,u)=\partial_\theta\partial_uw(\theta,u)-\partial_\theta\partial_uw(\theta,-u)$
(Schwarz, $w\in C^2$) vanishes at $u=0$ and has modulus $2\omega$. Hence $|\partial_\theta\ell(\theta,u)-\partial_\theta\ell(\theta,0)|\le2|u|\omega(|u|)$,
and the second term is $O(\lambda\omega(R\lambda))$. $\square$

[numerical] `code_A/check_expansion.py`: for a non-elliptic body (modes 2, 4, 6, 8), $(\Phi_\lambda-\Phi_0-\lambda^2\Psi_2)/\lambda^4$ converges as
$\lambda=0.1\to0.0125$ (e.g. $-0.0396\to-0.0396$ at $\theta=0.1$), confirming the formula for $\Psi_2$.

## 4. Radon bodies: conjugacy, linearization, quadratic defect, centro-affine relation

Let $K$ be $C^2_+$ symmetric and $F=\Phi_0(K)$. In the notation of §3:

**Lemma 5.** (i) $F(\theta)=\det(x(\theta),y(\theta))=\max_{p\in K}\det(y(\theta),p)$, and the maximum is attained only at $p=-x(\theta)$.
(ii) $F\in C^1$ and $F'(\theta)=\det(x(\theta),y'(\theta))$, where $y'(\theta)$ is tangent to $\partial K$ at $y(\theta)$ and $|y'|\ge r_{\rm in}$.
(iii) If $K$ is Radon ($F\equiv c$), then the tangent at $y(\theta)$ is parallel to $x(\theta)$, $\psi(\theta)=\arg x(\theta)+\frac\pi2$,
$y(\psi(\theta))=-x(\theta)$, and $\psi(\psi(\theta))=\theta+\pi$. So $\psi$ is a fixed-point-free involution of $\mathbb R/\pi\mathbb Z$ (the conjugacy
$x(\theta)\mapsto x(\theta)^*=y(\theta)$ on normal angles). Also $h_{\rm pt}(x)=c/|x^*|$ and $h_{\rm pt}(x^*)=c/|x|$, where $h_{\rm pt}(p)=\langle p,n_p\rangle$.

*Proof.* (i) $\det(x,y)=|y|\det(he+h'e',e')=|y|h$. Also $\det(y,p)=\langle Ry,p\rangle$ and $Ry=|y|e(\theta+\pi)$, so
$\max_K\det(y,\cdot)=|y|h(\theta+\pi)=|y|h(\theta)$, attained only at $x(\theta+\pi)=-x(\theta)$. (ii) $\rho\in C^1$ because $p(\varphi)$ is the
inverse of the $C^1$ map $\phi\mapsto\phi+\arctan(h'/h)$, whose derivative $h r/(h^2+h'^2)$ is positive. So $y\in C^1$ with
$|y'|^2=\rho'^2+\rho^2\ge r_{\rm in}^2$, and $F'=\det(x',y)+\det(x,y')=\det(x,y')$ because $x'=re'\parallel y$. (iii) $F'=0$ gives
$x\parallel y'$, so the normal $e(\psi)$ at $y$ is orthogonal to $x$. Of the two choices only $\psi=\arg x+\frac\pi2$ has
$\langle e(\psi),y\rangle=|y|\cos(\arg x-\theta)>0$, since $|\arg x-\theta|<\frac\pi2$. Then $y(\psi(\theta))$ is the boundary point in direction
$\arg x(\theta)+\pi$, i.e. $-x(\theta)$, whose normal angle is $\theta+\pi$. Finally $h_{\rm pt}(x)=h(\theta)=c/|y|$ by (i), and
$h_{\rm pt}(y)=\det(x,y)/|x|=c/|x|$ because the tangent line at $y$ is parallel to $x$. $\square$

**Lemma 6 (linearization; used only in §6).** If $K$ is Radon and $h_s=h+sv+o(s)$ in $C^2$, then
$\frac{d}{ds}\big|_0\Phi_0(K_s)=c\,(g+g\circ\psi)$ with $g=v/h$. So on $\pi$-periodic $g$, $d\Phi_0$ has kernel $\{g\circ\psi=-g\}$ and range
$\{f\circ\psi=f\}$.
*Proof.* $\rho_s(\varphi)=\min_{|\vartheta-\varphi|<\pi/2}h_s(\vartheta)/\cos(\vartheta-\varphi)$, with unique minimizer $p_s(\varphi)$ depending continuously on $s$.
By Danskin's theorem, $\partial_s\rho_s(\varphi)=v(p(\varphi))/\cos(p(\varphi)-\varphi)$. At $\varphi=\theta+\frac\pi2$ we have $p=\psi(\theta)$ and
$\rho\cos(\psi-\varphi)=h(\psi)$, so $\partial_s\rho_s(\theta+\frac\pi2)=\rho(\theta+\frac\pi2)g(\psi(\theta))$. Hence
$\partial_sF=v\rho^\perp+h\rho^\perp g\circ\psi=F(g+g\circ\psi)$. The kernel and range follow from $\psi\circ\psi=\mathrm{id}$ mod $\pi$. $\square$

**Lemma 7 (centro-affine relation).** Let $K$ be a $C^2_+$ Radon body with constant $c$, and $k(p)=\kappa(p)/h_{\rm pt}(p)^3$. Then
$$k(x)\,k(x^*)=c^{-4}\quad(x\in\partial K),\qquad \Psi_2(K)(\theta)=-\frac{|x(\theta)|^3\kappa(y(\theta))}6=-\frac{c^3}6\,k(y(\theta)),\qquad \Psi_2(K)(\psi(\theta))=-\frac{c^3}6\,k(x(\theta)).$$

*Proof.* Let $X(t)$ be the parametrization of $\partial K$ with $\det(X,X')\equiv1$ (counterclockwise, period $T=2|K|$, $X(t+T/2)=-X(t)$). It is
$C^2$: if $\gamma(s)$ is arclength, then $dt/ds=\det(\gamma,\gamma')=h_{\rm pt}(\gamma(s))>0$ is $C^1$, because the normal is $C^1$ for a $C^2$ curve.
From $\det(X,X'')=\frac{d}{dt}\det(X,X')=0$ we get $X''=-\tilde kX$, and $\tilde k=\det(X',X'')=\kappa|X'|^3=\kappa/h_{\rm pt}^3=k$ because
$|X'|=1/h_{\rm pt}$. The conjugate of $X(t)$ is the boundary point in direction $X'(t)$. If $\theta$ is the normal angle at $X(t)$, then
$X(t)^*=y(\theta)$ and $|y(\theta)|=c/h(\theta)=c\,|X'(t)|$ by Lemma 5. So $X(\sigma(t))=cX'(t)$ for an increasing $C^1$ function $\sigma$: it is the
inverse polar-angle map of $X$ composed with the angle of $X'$, and both have positive derivatives, $\det(X,X')/|X|^2$ and $\det(X',X'')/|X'|^2=k/|X'|^2$.
Differentiating, $\sigma'X'(\sigma)=cX''=-ckX$. Taking $\det(X(\sigma),\cdot)$: $\sigma'=\det(cX',-ckX)=c^2k$, hence $X'(\sigma(t))=-X(t)/c$. Applying
the identity at $\sigma(t)$: $X(\sigma(\sigma(t)))=cX'(\sigma(t))=-X(t)=X(t+T/2)$, so $\sigma\circ\sigma=\mathrm{id}+T/2+mT$ with $m$ constant. Then
$1=(\sigma\circ\sigma)'=\sigma'(\sigma(t))\sigma'(t)=c^4k(\sigma(t))k(t)$. For $\Psi_2$: since the tangent at $y$ is parallel to $x$,
$a=\det(x,y)/(|x||y|)=c/(|x||y|)$, and $h(\theta)=c/|y|$, so $h^3/a^3=|x|^3$. Then $|x|=c/h_{\rm pt}(y)$ gives the second form. The last
identity uses $y(\psi(\theta))=-x(\theta)$ and $k(-p)=k(p)$. $\square$

*Remark.* Lemma 7 says $\Psi_2\circ\psi=\Psi_2$ on a Radon body iff $\kappa(x)|x^*|^3=\kappa(x^*)|x|^3$ for all $x$. The planar eighth Busemann–Petty
condition $r(\theta)\propto\rho(\theta+\frac\pi2)^3$ says $\kappa(x)|x^*|^3$ is constant, which is stronger. On Radon bodies both are
equivalent to "ellipse" (here by Lemma 7; for BP8 alone by Petty's theorem as recorded in `CATALOG.md`, P130).

**Lemma 8 (quadratic defect).** Let $K$ be $C^2_+$ symmetric with $r_{\rm in}B\subset K\subset RB$ and $r_{\min}\le r\le r_{\max}$, and let $F=\Phi_0(K)$,
$\psi=\psi_K$ as in §3 (no Radon assumption). Then for all $\theta$
$$0\le F(\theta)-F(\psi(\theta))\le C_*\,F'(\theta)^2,\qquad C_*=\frac{R\,r_{\max}L_1^2}{2c_0^2r_{\rm in}^4},\quad L_1=\frac{R^2}{r_{\rm in}r_{\min}},\quad c_0=\frac{\sin2\beta_0}{2\beta_0},\ \beta_0=\arccos\frac{r_{\rm in}}R .$$
(If $2\beta_0\ge\pi/2$, $c_0$ is still positive because $2\beta_0<\pi$.)

*Proof.* $F(\psi(\theta))=\det(x(\psi(\theta)),y(\psi(\theta)))=\det(y(\theta),\hat y)$ with $\hat y:=y(\psi(\theta))\in\partial K$. By Lemma 5(i) this is $\le F(\theta)$.
For the upper bound: $F(\theta)-\det(y,\hat y)=|y|\,[h(\theta+\pi)-\langle e(\theta+\pi),\hat y\rangle]$. Write $\hat y=x(\hat\phi)$. Since
$\frac{d}{d\phi}\langle e(\theta+\pi),x(\phi)\rangle=r(\phi)\sin(\theta+\pi-\phi)$, we get
$h(\theta+\pi)-\langle e(\theta+\pi),x(\phi)\rangle=\int_{\theta+\pi}^{\phi}r(s)\sin(s-\theta-\pi)\,ds\le r_{\max}(1-\cos(\phi-\theta-\pi))\le\frac{r_{\max}}2(\phi-\theta-\pi)^2$.
Next we bound $|\hat\phi-\theta-\pi|$. The polar angles of $\hat y$ and of $-x(\theta)=x(\theta+\pi)$ are $\psi(\theta)+\frac\pi2$ and $\arg x(\theta)+\pi$;
let $\varepsilon=\psi-\arg x-\frac\pi2$ be their difference. At every boundary point the angle between position and normal is at most $\beta_0$, so
$|\varepsilon|\le2\beta_0<\pi$ and $|\sin\varepsilon|\ge c_0|\varepsilon|$. By Lemma 5(ii), $y'\parallel e(\psi+\frac\pi2)$, so
$|F'|=|x||y'||\sin(\psi+\frac\pi2-\arg x)|=|x||y'||\sin\varepsilon|\ge c_0r_{\rm in}^2|\varepsilon|$. The normal angle is a function of the polar angle
with derivative $(h^2+h'^2)/(h r)\le L_1$, so $|\hat\phi-\theta-\pi|\le L_1|\varepsilon|\le L_1|F'|/(c_0r_{\rm in}^2)$. Combining,
$F-F\circ\psi\le R\frac{r_{\max}}2L_1^2F'^2/(c_0^2r_{\rm in}^4)$. $\square$

[numerical] `code_A/radon_newton.py` (Gauss–Newton Radon bodies $h=1+\varepsilon\cos6\theta+\sum_{4|k}a_k\cos k\theta$, residual $\le10^{-12}$):
normal at $y\perp x$ to $10^{-11}$; $\psi\circ\psi=\mathrm{id}+\pi$ to $10^{-11}$; $k(x)k(x^*)c^4=1$ to $10^{-9}$; Lemma 7's $\Psi_2$ formula to $10^{-13}$.
Meanwhile $\max|k(x)/k(x^*)-1|=0.137,\,0.94,\,3.7$ for $\varepsilon=0.002,0.01,0.02$.

## 5. Main theorem: $C^2$ limits of symmetric solutions with $D\to\frac12$ are ellipses

**Theorem 9 [proved, unaudited].** Let $K_n$ be origin-symmetric convex bodies with $K_n^{D_n}=\lambda_nK_n$, $D_n\in(0,\frac12)$, $\lambda_n>0$,
$D_n\to\frac12$. Suppose $A_n\in GL(2)$ are such that $h_{A_nK_n}\to h_0$ in $C^2(\mathbb R/2\pi\mathbb Z)$, where $h_0$ is the support function of a $C^2_+$
body $K_0$. Then $K_0$ is an ellipse centred at $0$.

*Proof.* Replace $K_n$ by $A_nK_n$: the relation, $D_n$, $\lambda_n$ and symmetry are unchanged. For large $n$ all $K_n$ are $C^2_+$, with common
constants $r_{\rm in},R,r_{\min},r_{\max}$. By the formulas of Lemma 3, the functions $\partial_u^2w_n$, $\partial_\theta\partial_uw_n$ converge
uniformly: they are continuous expressions in $r_n=h_n+h_n''$, $h_n$, $h_n'$ and the roots $\phi_n(\theta,u)$, which converge uniformly by the
implicit function theorem. Hence they have a common modulus $\omega$, and Lemma 4 applies uniformly in $n$.
*Step 1.* By Lemma 1(c), $\Phi_{\lambda_n}(K_n)\equiv c_n$. Since the $K_n$ lie between two fixed discs, Proposition 2(b) (with fixed discs in place
of the John position) gives $\lambda_n\to0$, $c_n\to c_0$ and $\Phi_0(K_0)\equiv c_0>0$. So $K_0$ is a $C^2_+$ Radon body.
*Step 2.* Put $F_n=\Phi_0(K_n)$ and $E_n=E_{\lambda_n}(K_n)$. Then $F_n=c_n-E_n$, and by Lemma 4, $E_n=\lambda_n^2\Psi_2(K_n)+o(\lambda_n^2)$ and
$F_n'=-E_n'=o(\lambda_n)$ uniformly.
*Step 3.* By Lemma 8 (constants uniform in $n$), $0\le F_n-F_n\circ\psi_n\le C_*\|F_n'\|_\infty^2=o(\lambda_n^2)$, where $\psi_n=\psi_{K_n}$. Since
$F_n-F_n\circ\psi_n=E_n\circ\psi_n-E_n=\lambda_n^2\,[\Psi_2(K_n)\circ\psi_n-\Psi_2(K_n)]+o(\lambda_n^2)$, we get
$\|\Psi_2(K_n)\circ\psi_n-\Psi_2(K_n)\|_\infty\to0$.
*Step 4.* $\psi_n\to\psi_0$ uniformly ($\psi_n(\theta)=p_n(\theta+\frac\pi2)$, with $p_n$ the inverse of $\phi\mapsto\phi+\arctan(h_n'/h_n)$, whose
derivatives are bounded below uniformly). Also $\Psi_2(K_n)\to\Psi_2(K_0)$ uniformly ($h_n\to h_0$, $r_n\circ\psi_n\to r_0\circ\psi_0$, $a_n\to a_0\ge r_{\rm in}/R$).
Since $\Psi_2(K_0)$ is uniformly continuous, $\Psi_2(K_0)\circ\psi_0=\Psi_2(K_0)$.
*Step 5.* By Lemma 7 for $K_0$: $k(x(\theta))=k(y(\theta))=k(x(\theta)^*)$ for all $\theta$, and $k(x)k(x^*)=c_0^{-4}$. Hence $k\equiv c_0^{-2}$ on $\partial K_0$.
*Step 6.* In the parametrization of Lemma 7, $X''=-\omega^2X$ with $\omega=c_0^{-1}$. So $X(t)=\cos(\omega t)X(0)+\omega^{-1}\sin(\omega t)X'(0)$ with
$\det(X(0),X'(0))=1$, an ellipse centred at $0$. $\square$

**Corollary 10 [proved, unaudited].** (a) *The continuation route to (Q−) fails.* If $K_0$ is a non-elliptic $C^2_+$ Radon body, there are no
origin-symmetric solutions $K_\lambda$ ($\lambda\to0$ along any sequence) with $A_\lambda K_\lambda\to K_0$ in $C^2$. Equivalently, every $C^2$
neighbourhood of the $GL(2)$-orbit of $K_0$ contains no symmetric solution with $D$ close enough to $\frac12$.
(b) *Compactness form.* Let $\mathcal C$ be a set of origin-symmetric $C^2_+$ bodies whose normalized support functions are relatively compact in
$C^2$ with $C^2_+$ limits (e.g. a uniform $C^{2,\alpha}$ bound and $r\ge r_{\min}$ in John position). For every $\eta>0$ there is
$\varepsilon>0$ such that every $K\in\mathcal C$ with $K^D=\lambda K$ and $D>\frac12-\varepsilon$ lies within $C^2$-distance $\eta$ of an ellipse
after normalization.
*Proof.* (a) is Theorem 9. (b): otherwise take $K_n\in\mathcal C$ with $D_n\to\frac12$ at distance $\ge\eta$ from ellipses, extract a $C^2$-convergent
subsequence, and apply Theorem 9. $\square$

## 6. The Lyapunov–Schmidt picture (formal), and why the obstruction is "exact"
Write the problem as $\mathcal F(K,\lambda):=\Phi_\lambda(K)-\overline{\Phi_\lambda(K)}=0$ on symmetric bodies modulo $GL(2)$.
- $\lambda=0$: the zero set is the Radon manifold $\mathcal M_0$, infinite-dimensional: a quarter arc, completed by rotated polarity. Its
  tangent space at $K_0$ is $\ker d\Phi_0=\{v:\ v/h\ \text{is}\ \psi\text{-odd}\}$, and the cokernel of $d\Phi_0$ (modulo constants) is the
  $\psi$-odd functions (Lemma 6).
- The reduced (bifurcation) map at order $\lambda^2$ is $\mathcal G(K_0)=\Psi_2(K_0)-\Psi_2(K_0)\circ\psi=\frac{c^3}6\,(k\circ x-k\circ y)$. It maps the
  "half" space $\mathcal M_0$ to the "half" space of $\psi$-odd functions, so it is formally a square system. Its zero set is exactly the
  ellipses (Lemma 7). A non-elliptic Radon body is therefore not even a degenerate zero: $\mathcal G(K_0)\ne0$, and no branch can emanate from it.
  Theorem 9 makes this rigorous without constructing the reduction. Lemma 8 replaces the projection onto $\mathcal M_0$: it shows that the
  $\psi$-odd part of $\Phi_0(K)$ is quadratically small in the Radon defect $\Phi_0(K)'$ for every $C^2_+$ body.
- Near the disc ($h=1+f$), $\mathcal G$ linearizes to the multiplier $(k^2-4)/3$ on frequencies $k\equiv2\ (4)$ and $0$ on $k\equiv0\ (4)$. So
  the ellipse family ($k=2$) is a non-degenerate zero set of $\mathcal G$: the obvious bifurcation candidates near the disc at $D=\frac12$ are absent.
  The full linearization at the disc has multipliers $\mu_k\approx\beta^3(k^2-4)/6$ ($k\equiv2$ mod 4, $k\beta\ll1$, in ANRSY units) and
  $\mu_k\gtrsim\beta\min(1,(k\beta)^2)$ in general. This is consistent: $\mu_k/\lambda\approx\lambda^2\cdot\frac{k^2-4}6$, and doubling under $\psi$-odd
  projection gives $(k^2-4)/3$. [numerical: `radon_newton.py`, $\mathcal G$ vs $(32/3)\varepsilon\cos6\theta$: relative error 3.8%, 18%, 45% for
  $\varepsilon=0.002,0.01,0.02$, linear convergence as $\varepsilon\to0$.]
- Asymmetric contrast. ANRSY's counterexamples come from odd frequencies $l=4k+1$, where $\mu_l$ vanishes transversally at one $\alpha_l<\frac\pi2$
  (`NOTE.md` §1). In the symmetric class no multiplier vanishes for $D<\frac12$, and at $D=\frac12$ the degeneracy is the whole Radon manifold, on
  which the next-order term has only elliptic zeros.

## 7. What remains for (Q+), and the smallest missing lemma
(Q+w) is proved. (Q+) (rigidity for $D$ near $\frac12$ in a $C^{2,\alpha}$-bounded class) would follow from Corollary 10(b) and a uniform local rigidity
statement near ellipses:

**Lemma L* (missing).** There are $m\ge4$, $\gamma_0>0$, $\lambda_0>0$ such that: if $K$ is origin-symmetric, $K^D=\lambda K$ with $0<\lambda<\lambda_0$,
and $\|h_K-1\|_{C^m}\le\gamma_0$, then $K$ is an ellipse. [conditional/sketch] Normalize by a linear map near the identity so that the
frequency-2 coefficients of $f=h_K-1$ vanish and $\int f=0$. The exact identities available for solutions are
$\Phi_0(K)=c-E_\lambda(K)$ and $0\le E_\lambda\circ\psi-E_\lambda\le C_*(E_\lambda')^2$ (Lemma 8). Here $E_\lambda(K)=E_\lambda(B)+L_\lambda f+N_\lambda(f)$,
where $L_\lambda$ is a Fourier multiplier with multipliers $\gtrsim\lambda^2\min(k^2,\lambda^{-2})$ on $k\equiv2$ (4), $k\ge6$ (ANRSY's $\mu_k$).
Taking the $\psi$-odd part gives $\|L_\lambda f_2\|\lesssim\|E_\lambda'\|^2+\|(L_\lambda f)'\|\|f\|_{C^1}+\|N_\lambda(f)\|$. The even part gives
$2f_0=O(\|f\|_{C^1}^2+\lambda^2\|f\|_{C^2})$. What is missing is a remainder bound $\|N_\lambda(f)\|_{C^0}\lesssim\lambda^2\|f\|_{C^m}\|f\|_{C^2}$, uniform in
$\lambda$, together with the matching high-frequency estimate for $L_\lambda^{-1}$. With these, $\|f\|_{L^2}\lesssim\|f\|_{C^{m}}^{2-\epsilon}$, and
interpolation ($\|f\|_{C^4}\le C\|f\|_{L^2}^{\vartheta}\|f\|_{C^{m'}}^{1-\vartheta}$, $\vartheta\to1$ as $m'\to\infty$) closes the argument and gives $f=0$.
The difficulty is the derivative loss ($\Psi_2$ involves curvature) together with the need for constants uniform as $\lambda\to0$. ANRSY's $C^0$
argument gives only $\gamma(D)\to0$ as $D\to\frac12$.

Not covered by any of this: (i) solutions without $C^2$ compactness. Their limits are non-smooth Radon bodies, e.g. the affine-regular hexagon or
$\ell_p/\ell_q$ Radon curves, for which $k(x)k(x^*)=c^{-4}$ degenerates (a flat piece at $x$ ↔ a corner at $x^*$). This is the only remaining room for
symmetric counterexamples near $D=\frac12$, and it is untested. (ii) $D$ bounded away from $\frac12$ with $K$ far from ellipses (the global question).

## 8. Numerics (evidence only) — `code_A/`
- `body.py`, `fastbody.py`: exact cap areas for trigonometric support functions (closed-form antiderivative of $h(h+h'')$, Newton/brentq for chord
  endpoints, double precision).
- `check_expansion.py`: Lemma 4 (see §3).
- `radon_newton.py`: Radon bodies and Lemmas 5–7 (see §4, §6); saves `radon_eps*.txt` (coefficients $a_0,a_2,\dots,a_{96}$).
- `full_solve.py`: Levenberg–Marquardt on $\Phi_\lambda(K)/\overline{\Phi_\lambda}-1=0$ (240 collocation points, cosine modes $\le96$, $a_0=1$ and
  $a_2=0$ frozen). Started at the Radon body with $\varepsilon=0.01$ (initial residual $0.064\lambda^2$), it converges to the disc ($a_6\to0$,
  residual $10^{-14}$) for $\lambda=0.1$ (5 steps) and $\lambda=0.05$ (8 steps). Logs: `full_solve_lam*.log`.
- `frozen_slice.py`: the same with the Radon coordinate $a_6=0.01$ also frozen. The best residual (RMS) is $0.0372\lambda^2$, $0.0381\lambda^2$,
  $0.0382\lambda^2$ for $\lambda=0.1,0.05,0.025$. That is a floor of order $\lambda^2$, matching half the RMS of $\mathcal G(K_0)$ ($\approx0.040$), as
  predicted by §6. Log: `frozen_slice.log`.
- Not done: solutions near polygonal / non-smooth Radon bodies; global searches for $D$ away from $\frac12$.

## 9. Claims (for the ledger)
- A1 Lemma 1 (reformulation, planar Meyer–Reisner, midpoint characterization) [proved, unaudited].
- A2 Proposition 2 (limit, Radon limits, $D\leftrightarrow\lambda$) [proved, unaudited].
- A3 Lemmas 3–4 (second-order expansion, $\Psi_2=-h^3\kappa_y/(6a^3)$) [proved, unaudited] + [numerical].
- A4 Lemmas 5–7 (conjugacy involution, linearization, $k(x)k(x^*)=c^{-4}$, $\Psi_2=-\frac{c^3}6k\circ y$) [proved, unaudited] + [numerical].
- A5 Lemma 8 (quadratic defect) [proved, unaudited].
- A6 Theorem 9 / Corollary 10 ((Q+w); the continuation route to (Q−) from smooth Radon bodies [failed], exact obstruction $k\circ x=k\circ y$) [proved, unaudited].
- A7 (Q+loc)/(Q+) [conditional on Lemma L*].
- A8 numerics of §8 [numerical].
