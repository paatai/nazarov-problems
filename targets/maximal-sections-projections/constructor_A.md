Curated by Paata Ivanisvili

# Constant projections and constant maximal sections on almost all directions: Bonnesen's conditions are compatible with $c_1<c_2$ outside a set of small measure

Problem id: N110 (Bonnesen: is a convex body with $M_K\equiv c_1$, $P_K\equiv c_2$ a ball?). Constructor A, 22 December 2026, 09:00–10:25 PT.

**Status: PARTIAL (a theorem on a weakened form of the question; the question itself stays open).** In $\mathbb R^4$ we construct smooth convex bodies, arbitrarily close to the unit ball in $C^\infty$ and not balls, for which $P_K$ is constant on the whole sphere and $M_K$ is equal to a *smaller* constant $c_1<c_2$ for all directions outside a set of arbitrarily small measure (Theorem 1). In every dimension $d\ge4$ the same holds for sections and projections of dimension 3 (Theorem 3).
Not claimed: anything about bodies with both functions constant everywhere, anything about hyperplane sections in $\mathbb R^3$ or in $\mathbb R^d$, $d\ge5$. Section 8 says what the theorems of `ball-chords-brightness` give for N110, what remains, and where the three proposed attacks stop.

## 1. Claims

A *convex body* is a compact convex set with interior points. For a convex body $K\subset\mathbb R^d$ and $u\in S^{d-1}$ let
$$M_K(u)=\max_{t\in\mathbb R}\mathrm{vol}_{d-1}\big(K\cap(u^\perp+tu)\big),\qquad P_K(u)=\mathrm{vol}_{d-1}(K|u^\perp).$$
$h_K$ is the support function on $S^{d-1}$. A *body of revolution* with the axis $\mathbb Re$, $|e|=1$, is a convex body that is invariant under all $T\in O(d)$ with $Te=e$. $\kappa_3=\frac{4\pi}3$.

> **Theorem 1.** Let $e\in S^3$, let $0<a_0<a_1<1$, and let $\mathcal W$ be a neighbourhood of the constant $1$ in $C^\infty(S^3)$. There are a convex body of revolution $K\subset\mathbb R^4$ with the axis $\mathbb Re$, which is not a ball, and a number $c_1<\kappa_3$ such that $h_K\in\mathcal W$ (so $\partial K$ is $C^\infty$ and has positive curvature),
> $$P_K(u)=\kappa_3\ \text{ for all }u\in S^3,\qquad M_K(u)=c_1\ \text{ for all }u\in S^3\text{ with }a_0\le|\langle u,e\rangle|\le a_1.$$

The measure of the set of the remaining directions tends to $0$ if $a_0\to0$ and $a_1\to1$. So:

> **Corollary.** For every $\delta>0$ there is a convex body $K\subset\mathbb R^4$, not a ball, with $P_K\equiv c_2$ on $S^3$ and $M_K=c_1<c_2$ on a compact set of directions whose complement has measure less than $\delta$.

> **Proposition 2 (the exceptional directions are necessary for bodies of revolution).** Let $K\subset\mathbb R^d$, $d\ge3$, be a body of revolution with the axis $\mathbb Re$. Then $M_K(u)=P_K(u)$ for $u=\pm e$ and for all $u\perp e$.

> **Theorem 3 (sections and projections of dimension 3, all $d\ge4$).** Let $d\ge4$, $e\in S^{d-1}$, $0<a_0<a_1<1$. There are a convex body of revolution $K\subset\mathbb R^d$ with the axis $\mathbb Re$ and $C^\infty$ boundary of positive curvature, not a ball, and constants $c_1<c_2$ such that for every 3-dimensional subspace $H\subset\mathbb R^d$
> $$\mathrm{vol}_3(K|H)=c_2,\qquad\text{and}\qquad\max_{x\in\mathbb R^d}\mathrm{vol}_3(K\cap(H+x))=c_1\ \text{ if }\ a_0\le\sin\angle(e,H)\le a_1 .$$

($\angle(e,H)\in[0,\frac\pi2]$ is the angle between $e$ and $H$.)

## 2. Ledger

| Statement | Tag |
|---|---|
| Theorem 1, Corollary | [proved], no computation |
| Proposition 2, Theorem 3 | [proved] |
| Numerical example in $\mathbb R^4$ (Section 7) | [numerical], not part of the proof |
| The analogue of Theorem 1 for $d=3$ and other $d$ | [numerical evidence for the limiting problem], not claimed, Section 8 |
| Lemma V, N110 | [failed], Section 8 |

## 3. Bodies of revolution in $\mathbb R^4$: the projections

We write points of $\mathbb R^4$ as $xe+w$, $w\in e^\perp\cong\mathbb R^3$. Let $\phi\in[0,\pi]$ be the angle between a unit vector $\nu$ and $e$.

**Lemma 1.** Let $\omega\in C_c^\infty((0,\frac\pi2))$, extended to $(\frac\pi2,\pi)$ by $\omega(\pi-\phi)=-\omega(\phi)$ and by $0$. Suppose that $|\omega|<1$ and
$$s(\phi):=1+\omega(\phi)+\tfrac13\tan\phi\,\omega'(\phi)>0\qquad(0\le\phi\le\pi).$$
Then there is a body of revolution $K_\omega\subset\mathbb R^4$ with the axis $\mathbb Re$ and $C^\infty$ boundary of positive curvature whose boundary point with the outer normal $\cos\phi\,e+\sin\phi\,v$ ($v\in e^\perp$, $|v|=1$) is $X(\phi)e+Y(\phi)v$ with
$$Y(\phi)=\sin\phi\,(1+\omega(\phi))^{1/3},\qquad X'(\phi)=-\tan\phi\,Y'(\phi),\qquad X(\tfrac\pi2)=0 .\tag{3.1}$$
We have $P_{K_\omega}\equiv\kappa_3$. $K_\omega$ is a ball only if $\omega=0$. If $\omega\to0$ in $C^\infty$, then $h_{K_\omega}\to1$ in $C^\infty(S^3)$.

*Proof.* By (3.1) $(Y^3)'=3\sin^2\phi\cos\phi\,s$. So $Y'=R\cos\phi$ with $R:=s\,(1+\omega)^{-2/3}>0$, a smooth function on $[0,\pi]$ that is constant near $0$, $\frac\pi2$ and $\pi$; and $X'=-R\sin\phi$. Let $h=X\cos\phi+Y\sin\phi$. Then $h'=-X\sin\phi+Y\cos\phi$, $h+h''=R$ and
$h+h'\cot\phi=Y/\sin\phi=(1+\omega)^{1/3}$. Near $0$ and $\pi$ we have $\omega=0$, so there $h=1+\mathrm{const}\cdot\cos\phi$. Therefore $h$, as a function of $\nu\in S^3$, is smooth, and the matrix $\nabla^2h+hI$ has the eigenvalues $R$ (meridian) and $(1+\omega)^{1/3}$ (twice), which are positive. So $h$ is the support function of a convex body with $C^\infty$ boundary of positive
curvature, and the boundary points are the stated ones. Its surface area measure has the density $R(1+\omega)^{2/3}=s(\phi)$ with respect to the surface measure $\sigma$ of $S^3$. Since $\omega$ is odd about $\frac\pi2$, $s(\phi)+s(\pi-\phi)=2$. By Cauchy's formula
$P_K(u)=\frac12\int_{S^3}|\langle u,\nu\rangle|s\,d\sigma=\frac12\int_{S^3}|\langle u,\nu\rangle|d\sigma=\kappa_3$. If $K_\omega$ is a ball, then $s$ is constant, so $s=1$, $(\sin^3\phi\,\omega)'=0$ and $\omega=0$. The last statement is clear from the formulas for $R$ and $h$. $\square$

We need the part $0<\phi<\frac\pi2$ of the meridian (right arc, $x>0$) and the part $\frac\pi2<\phi<\pi$ (left arc). For $0<\phi\le\frac\pi2$ let
$$Y_\pm(\phi)=\sin\phi\,(1\pm\omega(\phi))^{1/3},\qquad\text{so}\quad Y_+(\phi)^3+Y_-(\phi)^3=2\sin^3\phi .\tag{3.2}$$
$Y_+(\phi)$ and $Y_-(\phi)$ are the distances from the axis of the boundary points on the right and on the left arc whose normals have the angle $\phi$ with $e$ and with $-e$. Both functions are strictly increasing from $0$ to $1$. Let $\phi_\pm:(0,1]\to(0,\frac\pi2]$ be the inverse functions.

## 4. Bodies of revolution in $\mathbb R^4$: the maximal sections

Let $K=\{xe+w:|w|\le f(x),\ x_-\le x\le x_+\}$ be a body as in Lemma 1; $f$ is concave, $f(x_\pm)=0$, $\max f=1$. For $y\in(0,1]$ let $\ell(y)$ be the length of the interval $\{f\ge y\}$ and $I(y)=\int_{\{f\ge y\}}f^2dx$.

**Lemma 2** (Nazarov, Ryabogin, Zvavitch [NRZ13, Theorem 3]). Let $0<|\langle u,e\rangle|<1$ and $\varsigma=|\langle u,e\rangle|(1-\langle u,e\rangle^2)^{-1/2}$. There is exactly one $y\in(0,1)$ with $2y=\varsigma\,\ell(y)$, and
$$M_K(u)=\pi\sqrt{1+\varsigma^2}\,\Big(I(y)-\frac{y^2\ell(y)}3\Big).\tag{4.1}$$
*Proof.* $y/\ell(y)$ increases strictly from $0$ to $\infty$ on $(0,1)$; this gives $y$. We may assume $\langle u,e\rangle>0$, so $u=(\varsigma e-v)/\sqrt{1+\varsigma^2}$ with $v\perp e$, $|v|=1$. The hyperplanes orthogonal to $u$ are $\{xe+w:\langle w,v\rangle=\varsigma x+h\}$, $h\in\mathbb R$. The section of $K$ consists of the points with $w=(\varsigma x+h)v+w'$, $w'\perp v$, $|w'|^2\le f(x)^2-(\varsigma x+h)^2$; its volume is
$$A(h)=\pi\sqrt{1+\varsigma^2}\int_{J_h}\big(f(x)^2-(\varsigma x+h)^2\big)dx,\qquad J_h=\{x:|\varsigma x+h|<f(x)\},\qquad A'(h)=-2\pi\sqrt{1+\varsigma^2}\int_{J_h}(\varsigma x+h)\,dx .$$
Let $\{f\ge y\}=[\alpha,\beta]$, so $f(\alpha)=f(\beta)=y$, and choose $h$ with $\varsigma\alpha+h=-y$, $\varsigma\beta+h=y$. On $(\alpha,\beta)$ we have $|\varsigma x+h|<y\le f$; for $x\ge\beta$ and for $x\le\alpha$ we have $|\varsigma x+h|\ge y\ge f(x)$. So $J_h=(\alpha,\beta)$, and $A'(h)=0$ by symmetry. By the Brunn–Minkowski theorem $A^{1/3}$ is concave where $A>0$; so $A(h)$ is the maximum. Finally $\int_\alpha^\beta(\varsigma x+h)^2dx=\frac{2y^3}{3\varsigma}=\frac{y^2\ell(y)}3$. $\square$

**Lemma 3.** Let $0<r<1$ and $0<y_0<y_1<r$. Suppose that
$$\text{(A)}\quad\tan\phi_+(y)+\tan\phi_-(y)=\frac{2y}{\sqrt{r^2-y^2}}\quad(y_0\le y\le y_1),$$
$$\text{(B)}\quad\int_{y_1}^1(\tan\phi_++\tan\phi_-)\,dy=2\sqrt{r^2-y_1^2},\qquad\text{(C)}\quad\int_{y_1}^1y^2(\tan\phi_++\tan\phi_-)\,dy=\int_{y_1}^r\frac{2y^3\,dy}{\sqrt{r^2-y^2}} .$$
Then $M_K(u)=\kappa_3r^3$ for all $u$ with $\frac{y_0}r\le|\langle u,e\rangle|\le\frac{y_1}r$.

*Proof.* By (3.1), on the right arc $dx=-\tan\phi_+(y)\,dy$ and on the left arc $dx=\tan\phi_-(y)\,dy$. So $\ell(y)=\int_y^1(\tan\phi_++\tan\phi_-)$ and $I(y)=\int_y^1t^2(\tan\phi_+(t)+\tan\phi_-(t))dt$. For the ball $rB$ the corresponding functions are $\ell_r(y)=2\sqrt{r^2-y^2}=\int_y^r\frac{2t\,dt}{\sqrt{r^2-t^2}}$ and $I_r(y)=\int_y^r\frac{2t^3dt}{\sqrt{r^2-t^2}}$. By (A), (B), (C) $\ell=\ell_r$ and $I=I_r$ on $[y_0,y_1]$.
If $\varsigma=2y/\ell(y)$ with $y\in[y_0,y_1]$, then (4.1) for $K$ and (4.1) for $rB$ (the same proof) have the same right side, so $M_K(u)=M_{rB}(u)=\kappa_3r^3$. Here $\varsigma=y/\sqrt{r^2-y^2}$, that is, $|\langle u,e\rangle|=\varsigma/\sqrt{1+\varsigma^2}=y/r$. $\square$

## 5. The plane map

Let $\varepsilon>0$ be small and $r=1-\varepsilon^2$. In the domain $0<\phi<\frac\pi2$, $0<y<r$ we consider the two involutions
$$\iota_1(\phi,y)=(\phi^*,y),\ \ \tan\phi^*=\frac{2y}{\sqrt{r^2-y^2}}-\tan\phi;\qquad\qquad\iota_2(\phi,y)=(\phi,y^*),\ \ (y^*)^3=2\sin^3\phi-y^3$$
(defined where the results lie in the domain). *Meaning:* let $\mathcal L=\{(\phi_-(y),y)\}$ and $\mathcal R=\{(\phi_+(y),y)\}$. By (3.2) $\iota_2$ exchanges $\mathcal L$ and $\mathcal R$; this is the condition on the projections. Condition (A) says that $\iota_1$ exchanges the parts of $\mathcal L$ and $\mathcal R$ at the heights $y_0\le y\le y_1$. So we look for curves $\mathcal L$ that are invariant under $\mathcal S:=\iota_2\circ\iota_1$. (In the variables $\tan\phi$, $y^3$ the map $\mathcal S$ preserves the area.)

We use the coordinates $(\theta,b)$ with
$$\phi=\theta+\varepsilon b,\qquad y=\sin\theta,\tag{5.1}$$
and write $\mathcal S_\varepsilon$ for $\mathcal S$ in these coordinates.

**Lemma 4.** For every compact set $\mathcal K\subset(0,\frac\pi2)\times\mathbb R$ there is $\varepsilon_0>0$ such that $\mathcal S_\varepsilon(\theta,b)$, defined for $0<\varepsilon<\varepsilon_0$, extends to a $C^\infty$ function of $(\varepsilon,\theta,b)\in(-\varepsilon_0,\varepsilon_0)\times\mathcal K$, and
$$\mathcal S_\varepsilon=\mathrm{id}+\varepsilon X+O(\varepsilon^2),\qquad X(\theta,b)=\big(-2b,\ b^2(2\cot\theta+\tan\theta)-2\tan\theta\big).\tag{5.2}$$
*The function*
$$\mathcal C(\theta,b)=\frac{b^2\sin^2\theta-2(1+\cos^2\theta)}{\cos\theta}$$
*is a first integral of $X$.*

*Proof.* Let $\phi^*=\theta+\delta$. With $r^2=1-2\varepsilon^2+\varepsilon^4$, $\frac{2\sin\theta}{\sqrt{r^2-\sin^2\theta}}=2\tan\theta\,(1+\varepsilon^2\sec^2\theta+O(\varepsilon^4))$. So $\tan\phi^*$ is a smooth function of $(\varepsilon,\theta,b)$, equal to $\tan\theta$ for $\varepsilon=0$, and
$\tan\phi^*=\tan\theta-\varepsilon b\sec^2\theta+\varepsilon^2(2-b^2)\sec^2\theta\tan\theta+O(\varepsilon^3)$. Hence $\delta$ is smooth and
$$\delta=-\varepsilon b+2\varepsilon^2(1-b^2)\tan\theta+O(\varepsilon^3).$$
Let $g=\sin^3$. The new height is $\sin\hat\theta$ with $g(\hat\theta)=2g(\theta+\delta)-g(\theta)$, so $\hat\theta$ is smooth and, as $\frac{g''}{g'}=2\cot\theta-\tan\theta$,
$$\hat\theta-\theta=2\delta-\tfrac{g''}{g'}\delta^2+O(\delta^3)=-2\varepsilon b+O(\varepsilon^2).$$
The new second coordinate is $\hat b=\varepsilon^{-1}(\phi^*-\hat\theta)$; $\phi^*-\hat\theta$ is smooth and vanishes for $\varepsilon=0$, so $\hat b$ is smooth, and
$$\hat b=\varepsilon^{-1}\big(-\delta+\tfrac{g''}{g'}\delta^2+O(\varepsilon^3)\big)=b+\varepsilon\big[-2(1-b^2)\tan\theta+b^2(2\cot\theta-\tan\theta)\big]+O(\varepsilon^2).$$
This is (5.2). For $\beta=b^2$ the field $X$ gives $\frac{d\beta}{d\theta}=-\beta(2\cot\theta+\tan\theta)+2\tan\theta$, i.e. $\frac d{d\theta}\big(\beta\frac{\sin^2\theta}{\cos\theta}\big)=2\frac{\sin^3\theta}{\cos^2\theta}=\frac d{d\theta}\,2(\sec\theta+\cos\theta)$. $\square$

For $|C|\le1$ the level curve $\mathcal C=C$ contains the graph of the positive function
$$b_C(\theta)=\frac{\sqrt{C\cos\theta+2(1+\cos^2\theta)}}{\sin\theta}\qquad(0<\theta<\tfrac\pi2).\tag{5.3}$$

**Lemma 5 (invariant curves).** Let $\Lambda$ be a compact space, let $U\subset\mathbb R^2$ be open, and let $\mathcal S_\varepsilon=\mathrm{id}+\varepsilon X+O(\varepsilon^2)$ be a family of maps $U\to\mathbb R^2$ that is $C^\infty$ in $(\varepsilon,z)$. Let $c^\lambda:[-\tau,T+\tau]\to U$, $\lambda\in\Lambda$, be integral curves of $X$ that depend continuously on $\lambda$, and let $k\in\mathbb N$. For small $\varepsilon>0$ there are curves $\Gamma^\lambda_\varepsilon\in C^\infty([0,T],U)$, continuous in $\lambda$ (in $C^k$), with
$$\Gamma^\lambda_\varepsilon(t+\varepsilon)=\mathcal S_\varepsilon(\Gamma^\lambda_\varepsilon(t))\quad(0\le t\le T-\varepsilon),\qquad\Gamma^\lambda_\varepsilon\to c^\lambda\ \text{ in }C^k([0,T])\text{ as }\varepsilon\to0,\text{ uniformly in }\lambda .$$
*Proof.* Let $m=k+1$. There is a polynomial $X_\varepsilon=X+\varepsilon X_1+\dots+\varepsilon^mX_m$ in $\varepsilon$, with smooth vector fields $X_j$ on $U$, whose flow $\Phi^t_\varepsilon$ satisfies $\Phi^\varepsilon_\varepsilon=\mathcal S_\varepsilon+O(\varepsilon^{m+2})$ locally uniformly with all derivatives: if this holds with an error $\varepsilon^{j+2}R+O(\varepsilon^{j+3})$, $\mathcal S_\varepsilon-\Phi^\varepsilon_\varepsilon=\varepsilon^{j+2}R+\dots$, for $X_\varepsilon=X+\dots+\varepsilon^jX_j$, then put $X_{j+1}=R$.
Let $c_\varepsilon$ be the integral curve of $X_\varepsilon$ with $c_\varepsilon(0)=c^\lambda(0)$. Then $c_\varepsilon\to c^\lambda$ in $C^\infty$ on $[-\frac\tau2,T+\frac\tau2]$, and $e(t):=\mathcal S_\varepsilon(c_\varepsilon(t))-c_\varepsilon(t+\varepsilon)$ is $O(\varepsilon^{m+2})$ with all derivatives.
Let $\chi\in C^\infty(\mathbb R)$, $\chi=0$ on $(-\infty,\frac13]$, $\chi=1$ on $[\frac23,\infty)$. On $[0,\varepsilon]$ let $\Gamma(t)=c_\varepsilon(t)+\chi(\frac t\varepsilon)\,e(t-\varepsilon)$, and for $t\in[j\varepsilon,(j+1)\varepsilon]$ let $\Gamma(t)=\mathcal S_\varepsilon^j(\Gamma(t-j\varepsilon))$. For $\frac23\varepsilon\le t\le\varepsilon$ we have $\Gamma(t)=c_\varepsilon(t)+e(t-\varepsilon)=\mathcal S_\varepsilon(c_\varepsilon(t-\varepsilon))$, and for $\varepsilon\le t\le\frac43\varepsilon$
we have $\Gamma(t)=\mathcal S_\varepsilon(\Gamma(t-\varepsilon))=\mathcal S_\varepsilon(c_\varepsilon(t-\varepsilon))$. So $\Gamma$ is smooth near $\varepsilon$, and then near every $j\varepsilon$.
*Estimates.* For $t\in[0,\varepsilon]$ let $D_j(t)=\Gamma(t+j\varepsilon)-c_\varepsilon(t+j\varepsilon)$. Then $\partial^iD_0=O(\varepsilon^{m+2-i})$ and $D_{j+1}=\mathcal S_\varepsilon(c_\varepsilon(t+j\varepsilon)+D_j)-\mathcal S_\varepsilon(c_\varepsilon(t+j\varepsilon))+e(t+j\varepsilon)$. As $\mathcal S_\varepsilon-\mathrm{id}$ is $\varepsilon$ times a map that is bounded with all derivatives on compact sets, we get, as long as $|D_j|\le1$ and $D_j$ stays in a fixed compact set and by induction on $i$,
$|\partial^iD_{j+1}|\le(1+C\varepsilon)|\partial^iD_j|+C\varepsilon\,\varepsilon^{m+1-i+1}+C\varepsilon^{m+2}$ for $i\le k$; here we used $|\partial^{i'}D_j|\le C\varepsilon^{m+1-i'}$ for $i'<i$. For $j\varepsilon\le T$ this gives $|\partial^iD_j|\le C\varepsilon^{m+1-i}$, which tends to $0$ for $i\le k$. All constructions are continuous in $\lambda$. $\square$

*(In the induction step the terms of $\partial^iD_{j+1}$ that do not contain $\partial^iD_j$ are $\varepsilon$ times products of bounded functions with at least one factor $\partial^{i'}D_j$, $i'<i$; so they are $O(\varepsilon\cdot\varepsilon^{m+1-(i-1)})=O(\varepsilon^{m+3-i})$. Summation over $j\le T/\varepsilon$ gives $O(\varepsilon^{m+2-i})$, and the terms $e$ and $\partial^iD_0$ give $O(\varepsilon^{m+1})$ and $O(\varepsilon^{m+2-i})$.)*

## 6. Proof of Theorem 1

Choose $0<\theta_0<\theta_1<\frac\pi2$ with $\sin\theta_0<a_0$, $\sin\theta_1>a_1$, and put $y_0=\sin\theta_0$, $y_1=\sin\theta_1$. Choose $0<\theta_0''<\theta_0'<\theta_0$ and $\theta_1<\theta_1'<\theta_1''<\frac\pi2$. Let $k\ge3$. Let $c^C(t)$ be the integral curve of $X$ on the graph of $b_C$ that starts for $t=0$ at a fixed value $\theta_*\in(\theta_1'',\frac\pi2)$ of $\theta$. Along it $\dot\theta=-2b_C<0$. For $C=0$ let $T$ be a time at which $\theta\in(0,\theta_0'')$. By continuity there are $C_2\in(0,1]$ and $\tau>0$ such that for $|C|\le C_2$ the curves $c^C$ are defined on $[-\tau,T+\tau]$, lie in a compact subset of $(0,\frac\pi2)\times(0,\infty)$, and have $\theta<\theta_0''$ at $t=T$. All statements "for small $\varepsilon$" are uniform for $C\in[-C_2,C_2]$ and for $\sigma$ in a fixed compact interval.

**Step 1: the function $\omega$ between $\theta_0''$ and $\theta_1''$.** Let $\Gamma_\varepsilon=(\theta_\varepsilon(t),b_\varepsilon(t))$, $0\le t\le T$, be the curves of Lemma 5 for $c^C$, $C\in\Lambda=[-C_2,C_2]$. For small $\varepsilon$ $\theta_\varepsilon$ is strictly decreasing, and $\Gamma_\varepsilon$ is the graph of a function
$b=b_\varepsilon(\theta)$ with $b_\varepsilon\to b_C$ in $C^k$. The function $\theta\mapsto\phi=\theta+\varepsilon b_\varepsilon(\theta)$ is strictly increasing; we define $\omega_\varepsilon$ by
$$\sin^3\theta=\sin^3\phi\,\big(1-\omega_\varepsilon(\phi)\big),\qquad\phi=\theta+\varepsilon b_\varepsilon(\theta).\tag{6.1}$$
So $\Gamma_\varepsilon$, in the coordinates $(\phi,y)$, is the curve $y=Y_-(\phi)$ that belongs to $\omega_\varepsilon$ in (3.2). By (6.1) $\varepsilon^{-1}\omega_\varepsilon(\phi)\to3\cot\phi\,b_C(\phi)$ in $C^k$.

*Condition (A).* Let $0\le t\le T-\varepsilon$, let $(\phi,y)$ be the point $\Gamma_\varepsilon(t)$ and $(\phi^*,y)=\iota_1(\phi,y)$. By invariance $\iota_2(\phi^*,y)=\Gamma_\varepsilon(t+\varepsilon)$ lies on the same curve, i.e. $2\sin^3\phi^*-y^3=Y_-(\phi^*)^3$, and by (3.2) $y=Y_+(\phi^*)$. So $\phi=\phi_-(y)$, $\phi^*=\phi_+(y)$ (for the function $\omega_\varepsilon$), and the definition of $\iota_1$ is the equation in (A). It holds for all heights $y=\sin\theta_\varepsilon(t)$, $0\le t\le T-\varepsilon$, in particular for $y_0\le y\le y_1$. For these $y$ we have $\phi_\pm(y)=\arcsin y+O(\varepsilon)\in[\theta_0',\theta_1']$ if $\varepsilon$ is small.

**Step 2: extension.** Let $\chi_1\in C_c^\infty((\theta_0'',\theta_1''))$, $0\le\chi_1\le1$, $\chi_1=1$ on $[\theta_0',\theta_1']$, and let $\eta\in C_c^\infty((\theta_1',\frac\pi2))$, $\eta\ge0$, $\eta\ne0$. For $\sigma\in\mathbb R$ let
$$\omega=\omega_{\varepsilon,C,\sigma}=\chi_1\omega_\varepsilon+\varepsilon\sigma\eta\ \text{ on }(0,\tfrac\pi2).$$
It is odd-extended as in Lemma 1. $\omega\to0$ in $C^k$, so $s>0$ for small $\varepsilon$, and Lemma 1 gives the body $K_\omega$ with $P_{K_\omega}\equiv\kappa_3$. On $[\theta_0',\theta_1']$ we have $\omega=\omega_\varepsilon$; so (A) holds for $y_0\le y\le y_1$. We have
$$\frac{\tan\theta\,\omega(\theta)}{3\varepsilon}\ \to\ \beta_0(\theta):=\chi_1(\theta)\,b_C(\theta)+\tfrac\sigma3\tan\theta\,\eta(\theta)\quad\text{in }C^k .\tag{6.2}$$

**Step 3: conditions (B) and (C).** Let
$$F_1=\varepsilon^{-2}\Big[\int_{y_1}^1(\tan\phi_++\tan\phi_-)dy-2\sqrt{r^2-y_1^2}\Big],\qquad F_2=\varepsilon^{-2}\Big[\int_{y_1}^1y^2(\tan\phi_++\tan\phi_-)dy-\int_{y_1}^r\frac{2y^3dy}{\sqrt{r^2-y^2}}\Big].$$
These are continuous functions of $(C,\sigma)$. *Claim: for $\varepsilon\to0$ they converge uniformly to*
$$F_1^0=\frac{2-\mathcal B(\theta_1)}{\cos\theta_1}+2\int_{\theta_1}^{\pi/2}\frac{\mathcal B(\theta)}{\sin\theta}d\theta,\qquad F_2^0=-C,\qquad\text{where }\mathcal B=\beta_0^2 .\tag{6.3}$$
*Proof of the claim.* Let $\omega=\varepsilon w$, $\beta=\frac13\tan\theta\,w$, $g=\sin^3$, $y=\sin\theta$. From $g(\theta)=g(\phi)(1\pm\varepsilon w(\phi))$ for $\phi=\phi_\pm(y)$ we get by Taylor's formula
$$\phi_\pm(y)=\theta\mp\varepsilon\beta(\theta)+\varepsilon^2\gamma(\theta)+O(\varepsilon^3),\qquad\gamma=\beta\beta'+\beta^2\big(\cot\theta-\tfrac12\tan\theta\big).$$
(The first order gives $\beta=wg/g'$. In the second order $g'\gamma+\frac12g''\beta^2-\beta(wg)'=0$ with $wg=\beta g'$, so $\gamma=\beta\beta'+\frac{g''}{2g'}\beta^2$.) The remainder is uniform in $\theta\in[\theta_1,\frac\pi2)$, because $w=0$ near $\frac\pi2$ and there $\phi_\pm(y)=\theta$. Hence
$$\tan\phi_++\tan\phi_-=2\tan\theta+2\varepsilon^2\sec^2\theta\,\big[\beta\beta'+\beta^2(\cot\theta+\tfrac12\tan\theta)\big]+O(\varepsilon^3),$$
where the last two terms vanish near $\theta=\frac\pi2$. We integrate with $dy=\cos\theta\,d\theta$ and by parts; with $B=\beta^2$, $\beta\beta'=\frac12B'$, and $B=0$ near $\frac\pi2$:
$$\int_{y_1}^1(\cdot)\,dy=2\cos\theta_1+\varepsilon^2\Big[-\frac{B(\theta_1)}{\cos\theta_1}+2\int_{\theta_1}^{\pi/2}\frac B{\sin\theta}d\theta\Big]+O(\varepsilon^3),$$
$$\int_{y_1}^1y^2(\cdot)\,dy=\int_{y_1}^1\frac{2y^3dy}{\sqrt{1-y^2}}-\varepsilon^2\,\frac{\sin^2\theta_1}{\cos\theta_1}B(\theta_1)+O(\varepsilon^3).$$
(In the second line the integral terms cancel: $-(\sin^2\theta\sec\theta)'+2\sin^2\theta\sec\theta\cot\theta+\sin^2\theta\sec\theta\tan\theta=0$.) On the other side, with $r^2=1-2\varepsilon^2+\varepsilon^4$, $2\sqrt{r^2-y_1^2}=2\cos\theta_1-\frac{2\varepsilon^2}{\cos\theta_1}+O(\varepsilon^4)$, and
$\int_{y_1}^r\frac{2y^3dy}{\sqrt{r^2-y^2}}=2r^2q-\frac23q^3$ with $q=\sqrt{r^2-y_1^2}$, which is $2\cos\theta_1-\frac23\cos^3\theta_1-2\varepsilon^2(\cos\theta_1+\frac1{\cos\theta_1})+O(\varepsilon^4)$. So $F_1\to F_1^0$ and
$F_2\to-\frac{\sin^2\theta_1}{\cos\theta_1}\mathcal B(\theta_1)+2\cos\theta_1+\frac2{\cos\theta_1}$. Since $\mathcal B(\theta_1)=b_C(\theta_1)^2$, this is $-C$ by (5.3). $\square$

*Solution of $F_1=F_2=0$.* For $C=0$: $\mathcal B(\theta_1)=\frac{2(1+\cos^2\theta_1)}{\sin^2\theta_1}$, so $\frac{\mathcal B(\theta_1)-2}{\cos\theta_1}=\frac{4\cos\theta_1}{\sin^2\theta_1}$. As $\frac d{d\theta}\big(-\frac{\cos\theta}{\sin^2\theta}\big)=\frac{1+\cos^2\theta}{\sin^3\theta}$,
$$2\int_{\theta_1}^{\pi/2}\frac{b_0(\theta)^2}{\sin\theta}d\theta=\frac{4\cos\theta_1}{\sin^2\theta_1}.$$
For $\sigma=0$ we have $\mathcal B=\chi_1^2b_0^2$, which is smaller than $b_0^2$ on a set of positive measure, so $F_1^0(0,0)<0$. For $\sigma\ge0$ the function $\sigma\mapsto F_1^0(0,\sigma)$ is continuous and strictly increasing and tends to $\infty$. So there is $\sigma_0>0$ with $F_1^0(0,\sigma_0)=0$. Choose $0<\sigma_1<\sigma_0$; then $F_1^0(0,\sigma_0-\sigma_1)<0<F_1^0(0,\sigma_0+\sigma_1)$, and by continuity there is
$C_1\in(0,C_2)$ such that $F_1^0<0$ on $[-C_1,C_1]\times\{\sigma_0-\sigma_1\}$ and $F_1^0>0$ on $[-C_1,C_1]\times\{\sigma_0+\sigma_1\}$; moreover $F_2^0=-C$ has opposite signs for $C=\pm C_1$. For small $\varepsilon$ the functions $F_1$, $F_2$ have the same signs on the sides of the rectangle. By the Poincaré–Miranda theorem they have a common zero $(C,\sigma)$ in it.

**Step 4: conclusion.** For this $(C,\sigma)$ the body $K=K_\omega$ satisfies (A), (B), (C) of Lemma 3. So $P_K\equiv\kappa_3$ and $M_K(u)=\kappa_3r^3=:c_1<\kappa_3$ for $\frac{y_0}r\le|\langle u,e\rangle|\le\frac{y_1}r$. As $y_0<a_0$, $y_1>a_1$ and $r=1-\varepsilon^2$, this contains all $u$ with $a_0\le|\langle u,e\rangle|\le a_1$ if $\varepsilon$ is small. $K$ is not a ball because $\omega\ne0$ ($\omega=\omega_\varepsilon>0$ on $[\theta_0',\theta_1']$).
For $\varepsilon\to0$, $\omega\to0$ in $C^k$, so $h_K\to1$ in $C^k(S^3)$ (Lemma 1). A neighbourhood of $1$ in $C^\infty$ is determined by finitely many derivatives, and $k$ was arbitrary. $\square$ (Theorem 1)

*Proof of Proposition 2.* If $u\perp e$, the reflection in $u^\perp$ preserves $K$, and for $x\in K$ the midpoint of $x$ and its mirror image is the projection of $x$; so $K|u^\perp=K\cap u^\perp$. For $u=\pm e$: $K|e^\perp$ is a ball whose radius is the maximum of $f$, and it is a translate of the section through the point where $f$ is maximal. $\square$

*Proof of Theorem 3.* Let $f$ be the function of the body of Theorem 1 with $K_4=\{xe+w\in\mathbb R^4:|w|\le f(x)\}$, and let $K=\{xe+w\in\mathbb R^d:|w|\le f(x)\}$. Its support function is the same function of the angle with $e$, so $\partial K$ is smooth with positive curvature. Let $H$ be a 3-dimensional subspace and let $F\supset H$ be 4-dimensional with $e\in F$. For $z=xe+w\in K$ let $z_F$ be its orthogonal projection to $F$; $z_F=xe+w_F$ with $|w_F|\le|w|$, so $z_F\in K\cap F$. Hence
$K|H=(K\cap F)|H$. For $q\in\mathbb R^d$ the map $z\mapsto z_F$ is an isometry of $K\cap(H+q)$ onto a subset of $(K\cap F)\cap(H+q_F)$. So the maximal volume of the sections parallel to $H$ is attained in $F$. $K\cap F$ is congruent to $K_4$ by a map that preserves $e$. If $u\in F$ is a unit normal of $H$, then $|\langle u,e\rangle|=\sin\angle(e,H)$, and Theorem 1 gives the claim. $K$ is not a ball because $K_4$ is not a ball. $\square$

## 7. Numerical example (not part of the proof)

`code_A/example_r4.py` builds such a body for $\varepsilon=0.005$, with (A) imposed for the normals between $0.50$ and $1.12$, solves (B), (C), and then computes $M_K(u)$ from the definition, as the maximum of the section volume over all translations, and $P_K(u)$ from Cauchy's formula. Result: the density of $S_K$ lies between $0.69$ and $1.31$ (so $K$ is convex), $P_K/\kappa_3=1.00000$,
and $(\kappa_3-M_K(u))/(\kappa_3-c_1)=1.00000$ (error $2\cdot10^{-6}$) for all tested $u$ with $0.459\le\angle(u,e)\le1.071$; outside this range the quotient goes to $0$ at $u=e$ and at $u\perp e$.

## 8. Bearing on N110: what is known now, what remains, and where the proposed attacks stop

**What the theorems of `ball-chords-brightness` give for N110.** Let $K$ be a counterexample. (a) For no point $o\in\operatorname{int}K$ are the central sections $K\cap(u^\perp+o)$ of constant volume (this is already [MM96, Theorem 3]), and for $d=3$ $K$ has no equichordal point. (b) Near the ball the second-order condition is $V_\varphi=$ const, $V_\varphi(u)=\int_{C_u}(\partial_u\varphi-m_u)^2$, $\varphi$ odd; without the mean value $m_u$ it has only the solution $0$ (all $d\ge3$). So exactly the mean value, i.e. the freedom of the position of the maximal section, remains.
For every $a\in\mathbb R^d$: $\int_{C_u}(\partial_u(\varphi-\langle a,\cdot\rangle))^2=V_\varphi(u)+|C_u|(m_u-\langle a,u\rangle)^2$. This is the infinitesimal form of "$M_K\ge$ the section through a fixed point": the inequality has the right direction, but for each $a$ equality holds only for the $u$ with $m_u=\langle a,u\rangle$.

**(1) Lemma V with the pointwise technique.** After inverting the cosine transform the mean value becomes a non-local first-order operator with the symbol $|\xi|\,m(\xi/|\xi|)$. The maximum principle for $\Delta\varphi$ needs a vector field. For a wave with the direction $\nu$ at the point $\theta$ the linearized operator has the symbol $|\xi|(\partial_\nu\varphi(\theta)-m_\nu)$; we found no quantity whose extremal points avoid it.

**(2) Mean values and integral geometry.** This cannot work by itself. By Proposition 1 of `bonnesen-constant-2` there are smooth bodies near the ball with $P_K\equiv c_2$ and $(1-\delta)g\le c_2-M_K\le(1+\delta)g$ for every $\delta>0$; an inequality between integrals of $M_K$, $P_K$, the volume and the surface area that gives $c_1=c_2$ for constant functions and is stable under relative errors $\delta$ of $c_2-M_K$ would exclude them. Theorem 1 adds that in $\mathbb R^4$ even the exact equations $P_K=c_2$, $M_K=c_1<c_2$ can hold on all directions outside a set of measure $\delta$.
So a proof of uniqueness has to use every direction.

**(3) Implicit function theorem at the ball.** The kernel of the linearization at the ball consists of all odd harmonics of degree $\ge3$. The second-order condition for a smooth curve of solutions is $V_\varphi=$ const, and it has no polynomial solutions (sheet, item (iii)). So there is no bifurcation from finitely many harmonics.

**(4) Solutions of finite smoothness** [numerical]. Zeros of the symbol $\partial_\nu\varphi(\theta)-m_\nu$ need not obstruct solutions of class $C^k$; it depends on the sign of the subprincipal symbol. We tested this in the class of bodies in $\mathbb R^8$ (traceless Hermitian $3\times3$ matrices) that are invariant under unitary conjugation, where $V_\varphi=$ const is an ordinary differential equation on $[0,\frac\pi6]$. All solutions that are regular at one end, with a positive constant, are singular at the other end, also if solutions of class $C^2$ are admitted. We found no counterexample there.

**What remains.** Lemma V as before, and N110 itself. For bodies of revolution the obstruction is located exactly at $u=\pm e$ and $u\perp e$ (Proposition 2, Theorem 1). For $d=3$ and $d\ge5$ the analogue of Theorem 1 is expected: the limiting problem is $\operatorname{Var}_t\,g(St)=(1-S^2)^{-1}$ for $0<S<1$, where $t\in[0,1]$ has the density const$\cdot(1-t^2)^{(d-4)/2}$; for $d=4$ its solution is given by (5.3) with $C=0$, and for $d=3$ the solution $g=A\log z+\sum a_kz^{2k}$ was computed numerically and is regular on $(0,1)$. The step that is missing is an existence proof with the
half-order integral operators of odd dimension.

## 9. Literature and novelty

* [NRZ13]: "in any dimension $d\ge3$, it is not even known whether the conditions $M_K\equiv c_1$, $P_K\equiv c_2$ are incompatible for $c_1<c_2$." Lemma 2 is their Theorem 3 (with their proof); they used it to construct non-spherical bodies in $\mathbb R^4$ with $M_K$ constant, and pairs of bodies in even dimensions with equal $M$, $P$ and central sections. $P_K$ is not constant for their bodies with constant $M_K$.
* The reduction to $K\cap F$ in Theorem 3 is elementary and was used in `bonnesen-complements`. Bodies of revolution as counterexamples are excluded by the mirror argument (sheet, item (i)).
* We found no statement on the two conditions on a part of the sphere. (With $c_1=c_2$ such a statement is trivial: change the ball near $\pm e$ only.)

Verdict: Theorems 1 and 3 NEW AS FAR AS WE CAN TELL. The idea to write the two conditions as two involutions of a plane is new as far as we can tell; Lemma 5 is standard (embedding of a map close to the identity into a flow, up to a high order).

## 10. Steps an auditor should attack hardest

1. Lemma 3: that (A), (B), (C) give equality of $\ell$ and $I$ with those of $rB$, and that (4.1) may be used for the unrounded value of $\varsigma$.
2. Lemma 4: the expansion of $\hat b$; Lemma 5: smoothness at $t=\varepsilon$ and the estimates after $T/\varepsilon$ steps.
3. Step 1: that invariance of the left arc under $\iota_2\iota_1$ gives (A), and that the angles $\phi_\pm(y)$, $y_0\le y\le y_1$, lie where $\omega=\omega_\varepsilon$.
4. Step 3: the second-order expansion, the integration by parts, $F_2^0=-C$, and the sign of $F_1^0(0,0)$.

## 11. Proposed text for the sheet N110 (section "Our progress")

```latex
\item[(iv)] \emph{Almost all directions.} In $\R^4$ the two conditions are compatible with $c_1<c_2$ outside a set of directions of arbitrarily small measure: for $e\in S^3$ and $0<a_0<a_1<1$ there are convex bodies of
revolution $K$ with the axis $\R e$, not balls, with $C^\infty$ boundary and arbitrarily close to the unit ball in $C^\infty$, such that $P_K\equiv c_2$ on $S^3$ and $M_K(u)=c_1<c_2$ for all $u$ with
$a_0\le|\langle u,e\rangle|\le a_1$. For $u=\pm e$ and $u\perp e$ one has $M_K(u)=P_K(u)$ for every body of revolution, so these directions cannot be included. In $\R^d$, $d\ge4$, the same holds for
sections and projections of dimension $3$. \emph{Idea of the proof.} Let $\phi$ be the angle of the normal with the axis and $y$ the distance from the axis. By \cite[Theorem~3]{NRZ13} the largest sections join points at
the same height $y$; so $M_K=c_1$ on a range of directions is an equation between the normals of the right and of the left arc of the meridian at equal $y$, and $P_K=c_2$ is the equation
$y_{\rm right}^3+y_{\rm left}^3=2\sin^3\phi$ at equal $\phi$. Together they say that the left arc is invariant under an explicit map of the plane, which is close to the identity near the ball. Such a map has smooth
invariant curves near the integral curves of a vector field, and two free parameters settle two remaining scalar conditions. The question itself, and \emph{Lemma V}, stay open.
```

Bibliography: [NRZ13] F. Nazarov, D. Ryabogin, A. Zvavitch, *Non-uniqueness of convex bodies with prescribed volumes of sections and projections*, Mathematika 59 (2013), 213–221, arXiv:1112.3976. [MM96] E. Makai Jr., H. Martini, *On bodies associated with a given convex body*, Canad. Math. Bull. 39 (1996), 448–459.

## 12. Code

`code_A/example_r4.py` (output `example_r4.out`): the numerical example of Section 7, about 7 seconds. `code_A/check_expansions.py` (output `check_expansions.out`): symbolic check of Lemma 4 and numerical check of the limits (6.3), about 5 seconds.

---

# Errata after the audit (22 December 2026; appended by the recorder, the text above is unchanged)

The hostile audit (`audit_hostile_A.md`) and the blind reconstruction (`blind_reconstruction_A.md`) found all claims VALID. No proof changes. The audit required E1–E5.

* **E1 (title and first paragraph; relation to the question).** The statement about almost all directions concerns hyperplane sections in $\mathbb R^4$ only. $\mathbb R^3$, the main case of Bonnesen's question, is not covered. The bodies are bodies of revolution, and by the mirror argument no body of revolution satisfies both conditions for all directions. So the theorem is not a step towards a counterexample.
* **E2 (Section 8, (2), last sentence).** "So a proof of uniqueness has to use every direction" is false as it stands: by continuity a dense set of directions is as good as all. Correct is: in $\mathbb R^4$ uniqueness cannot be proved from the directions of a set $\{a_0\le|\langle u,e\rangle|\le a_1\}$ alone.
* **E3 (Section 9, credit).** Bodies of revolution in $\mathbb R^4$ were treated before by differentiating the volume of the sections, which gives a pointwise relation between the two ends of a section, and by studying a dynamical system: J. Haddad, D. Ryabogin, *On convex bodies with constant non-central sections*, arXiv:2605.00299 (2026), for sections tangent to a ball (rotations of a circle). New here is the pair of involutions for the two conditions of this problem and the use of invariant curves of a map close to the identity.
* **E4 (Lemma 1, last sentence).** "If $\omega\to0$ in $C^\infty$" means: with supports in a fixed compact subset of $(0,\frac\pi2)$. This holds in the proof of Theorem 1 (supports of $\chi_1$ and $\eta$).
* **E5 (Section 8).** Apart from E2 nothing in Section 8 has been checked by a second reader. It is not used on the sheet.
* **E6 (stronger quantifier, from the proof).** The proof works for every small $\varepsilon$. So for given $e,a_0,a_1,\mathcal W$ there is $\delta>0$ such that for **every** $c_1\in(\kappa_3-\delta,\kappa_3)$ there is a body as in Theorem 1. The sheet states it in this form.
* **E7 (Section 7).** The value $-0.000256$ at the angle $0.01$ in `example_r4.out` is an error of quadrature, because $M_K\le P_K$. The two other programs give $0$ there.
* **E8 (Section 11).** The text on the sheet is the one accepted by the audit, not the proposal of Section 11.
