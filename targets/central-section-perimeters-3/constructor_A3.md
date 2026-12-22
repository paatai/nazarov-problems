Curated by Paata Ivanisvili

# Constant surface area of central hyperplane sections: the local theorem in all dimensions (with a second proof for $n=3$)

Constructor A, third file. [A1] = `constructor_A.md` (Theorem 1: $n=3$, by blow-up), [A2] = `constructor_A2.md` (Theorems 4, 5). Problem N114 and its $n$-dimensional version. 22 December 2026; time and md5 in `MAIN_READY_3.txt`.

**Status: PROVED.** Theorem 7: for every $n\ge3$, an origin-symmetric convex body in $\mathbb R^n$ that is close to a ball in the Hausdorff metric and whose central hyperplane sections all have the same surface area is a ball. For $n=3$ this is Theorem 1 of [A1]; the proof here is independent of [A1]: it uses no blow-up and no Liouville theorem, but an energy identity.
Not claimed: explicit constants, bodies far from the ball.

## 0. Claims (self-contained)

A convex body $K\subset\mathbb R^n$ is a compact convex set with interior points, origin-symmetric if $K=-K$. $B$ is the unit ball. For an $i$-dimensional linear subspace $L$ the *surface area* of the convex body $K\cap L$ in $L$ is the $(i-1)$-dimensional Hausdorff measure of its boundary relative to $L$ (for $i=2$: the perimeter).

> **Theorem 7.** For every $n\ge3$ there is $\varepsilon_n>0$ with the following property. Let $K\subset\mathbb R^n$ be an origin-symmetric convex body with $(1-\varepsilon_n)rB\subset K\subset(1+\varepsilon_n)rB$ for some $r>0$. If the surface area of $K\cap u^\perp$ is the same for all $u\in S^{n-1}$, then $K$ is a ball.
>
> **Corollary 8.** Let $2\le i<n$. There is $\varepsilon_{n,i}>0$ such that the same conclusion holds if all sections of $K$ by $i$-dimensional subspaces have the same surface area and $(1-\varepsilon_{n,i})rB\subset K\subset(1+\varepsilon_{n,i})rB$.

*Proof of Corollary 8 from Theorem 7.* Let $\varepsilon_{n,i}=\varepsilon_{i+1}$. For every $(i+1)$-dimensional subspace $E$ the body $K\cap E$ satisfies the hypotheses of Theorem 7 in $E\cong\mathbb R^{i+1}$, so it is a ball with centre $0$ in $E$; its radius is determined by the common surface area. ∎

**The idea.** Write $\rho_K=e^y$, $p=e^{-y}$. The surface area of $K\cap u^\perp$ is $s_K(u)=\int_{S_u}e^{(n-2)y}\sqrt{1+|\nabla_uy|^2}$. We integrate the equation $s_K=$ const against $\mathcal C^{-1}p$, where $\mathcal C$ is the cosine transform. The part of $\sqrt{1+|\nabla_uy|^2}$ up to second order gives a local expression, and convexity ($\nabla^2p+pg\ge0$) gives its sign: it is at least
$\int(\dots+(n-2)|\nabla y|^2)$. Together with the mean value of $s_K$ and the Poincaré inequality on even functions this forces $\nabla y=0$, if the remainder, which is of fourth order in $\nabla y$, is $o(1)\int|\nabla y|^2$. This is the point where a derivative seems to be lost, because $\nabla^2y$ is only a measure. We write
$\mathcal C^{-1}=(\Delta+n-1)R^{-1}$ with the Funk transform $R$ and put the Laplacian on the section integral of the remainder. By an exact formula (Lemma 1), $\Delta_u$ of a section integral contains second derivatives of $y$ only through $2\times2$ minors, and these are controlled by the convexity of $K$ (Lemma 3). The operator $R^{-1}$, integrated over sections, is of order zero (Lemma 2).

## 1. Notation and preliminaries

$m=n-1\ge2$, $M=m-1=n-2\ge1$. $S=S^m\subset\mathbb R^n$ with surface measure $\sigma$, metric $g$, gradient $\nabla$ (a vector of $\theta^\perp$), covariant Hessian $\nabla^2$, Laplacian $\Delta$; $\mathrm{avg}$ is the mean over $S$. For $u\in S$ let $S_u=S\cap u^\perp$, a totally geodesic unit sphere of dimension $m-1$ with unit normal $u$, with its surface measure $d\theta$; $\omega=\omega_{m-1}$ is its total measure. $C,c>0$ depend only on $n$.
The invariant measure on the pairs of orthogonal unit vectors gives
$$\int_S\int_{S_u}H(\theta,u)\,d\theta\,b(u)\,d\sigma(u)=\int_S\int_{S_\theta}H(\theta,u)\,b(u)\,du\,d\sigma(\theta).\tag{1.1}$$

**1.1 Transforms.** $Rb(\theta)=\int_{S_\theta}b\,du$, $\mathcal Cb(\theta)=\frac12\int_S|\langle\theta,u\rangle|\,b(u)\,d\sigma(u)$. Both are bijections of $C^\infty_{\rm even}(S)$, commute with $\Delta$, are symmetric, and $R1=\omega$. For $b\in C^\infty_{\rm even}(S)$ and $w=\mathcal Cb$
$$\int_{S_\theta}u\otimes u\;b(u)\,du=\nabla^2w(\theta)+w(\theta)g\quad\text{on }\theta^\perp,\qquad Rb=\Delta w+mw .\tag{1.2}$$
(The proof of [A1], Lemma 4.1, works in every dimension: both sides are the restriction to $\theta^\perp$ of the Hessian of the extension of $w$ that is homogeneous of degree $1$.) So $\mathcal C^{-1}=(\Delta+m)R^{-1}$ on $C^\infty_{\rm even}$.
The eigenvalues of $-\Delta$ on nonconstant even functions are at least $2(m+1)$, so for even Lipschitz $h$
$$\mathrm{avg}\,(h-\mathrm{avg}\,h)^2\le\tfrac1{2(m+1)}\,\mathrm{avg}\,|\nabla h|^2.\tag{1.3}$$

**1.2 The body.** Let $K$ be origin-symmetric and convex, $\rho=\rho_K=e^y$, $p=1/\rho=e^{-y}=\|\cdot\|_K$ on $S$; $y$ is even and Lipschitz. Put $v=\nabla y$, $X=|v|^2$ and, for $u\in S_\theta$, $v_u=v-\langle v,u\rangle u$: the gradient of $y|_{S_u}$. In polar coordinates the surface area of $K\cap u^\perp$ is, for almost every $u$,
$$s_K(u)=\int_{S_u}\rho^{m-2}\sqrt{\rho^2+|\nabla_u\rho|^2}\,d\theta=\int_{S_u}e^{My}\sqrt{1+|v_u|^2}\,d\theta .\tag{1.4}$$
If $K$ is smooth (that is, $y\in C^\infty$), convexity of $K$ is equivalent to $q:=\nabla^2p+pg\ge0$, and
$$\nabla^2y=g+v\otimes v-\rho\,q .\tag{1.5}$$

**1.3 Normalization and smallness.** Surface area is monotone with respect to inclusion of convex bodies. So, after multiplication of $K$ by a constant, we may assume in Theorem 7
$$s_K\equiv\omega,\qquad\|y\|_\infty\le\varepsilon,\tag{1.6}$$
where $\varepsilon\to0$ if $\varepsilon_n\to0$. Then $\|\nabla p\|_\infty+\|v\|_\infty\le C\sqrt\varepsilon$: if $p$ is differentiable at $\theta$ and $e\perp\theta$ is a unit vector, then $p(\theta)+s\,\partial_ep(\theta)\le\|\theta+se\|_K\le\sqrt{1+s^2}\,\max p$, so $\partial_ep(\theta)\le\frac{\sqrt{1+s^2}e^\varepsilon-e^{-\varepsilon}}s\le C\sqrt\varepsilon$ for $s=\sqrt\varepsilon$. We always assume $\varepsilon\le c$, so that $X\le1$.

**1.4 Mollification.** As in [A2], Section 2: $p_\delta(\theta)=\int_{SO(n)}p(U^{-1}\theta)\eta_\delta(U)\,dU$ with smooth probability densities $\eta_\delta$ on $SO(n)$ concentrated near the identity. $p_\delta$ is smooth and is again a norm, $\int p_\delta=\int p$, $\|p_\delta-1\|_\infty\le\|p-1\|_\infty$, $\|\nabla p_\delta\|_\infty\le\|\nabla p\|_\infty$, $p_\delta\to p$ uniformly and $\nabla p_\delta\to\nabla p$ in $L^2$ as $\delta\to0$.

## 2. The Laplacian of a section integral

**Lemma 1.** Let $y\in C^\infty(S)$, let $\Psi(t,\xi)$ be a smooth function of $t\in\mathbb R$ and $\xi\in\mathbb R^n$ of the form $\Psi=\Psi_0(t,|\xi|^2)$, and $I[\Psi](u)=\int_{S_u}\Psi(y,v_u)\,d\theta$. Write $H=\nabla^2y$, $y_n=\langle v,u\rangle$, $H_{nn}=H(u,u)$, and $H_n=H(u,\cdot)$ for the vector in $T_\theta S_u=\theta^\perp\cap u^\perp$. Then
$$\Delta_uI[\Psi](u)=\int_{S_u}\Big\{\Psi_{tt}\,y_n^2+2y_n\langle\Psi_{t\xi},H_n\rangle+\Psi_{\xi\xi}(H_n,H_n)+y_n^2\operatorname{tr}\Psi_{\xi\xi}+\big(\Psi_t-\langle\Psi_{t\xi},v_u\rangle-\langle\Psi_{\xi\xi},H\rangle\big)H_{nn}\Big\}\,d\theta,$$
where the derivatives of $\Psi$ are taken at $(y,v_u)$, and the trace and the pairing $\langle\Psi_{\xi\xi},H\rangle$ are taken on $T_\theta S_u$.

*Proof.* Let $\mathsf v_1,\dots,\mathsf v_m$ be an orthonormal basis of $u^\perp$. For $\mathsf v=\mathsf v_i$ let $A_t$ be the rotation with $A_tu=\cos t\,u+\sin t\,\mathsf v$, $A_t\mathsf v=-\sin t\,u+\cos t\,\mathsf v$, which is the identity on $\{u,\mathsf v\}^\perp$. $A_t$ is an isometry of $S_u$ onto $S_{A_tu}$, so $I[\Psi](A_tu)=\int_{S_u}\Psi(y_t,\nabla y_t)d\theta$ with $y_t=y\circ A_t|_{S_u}$, $\nabla$ the gradient on $S_u$; and $\Delta_uI[\Psi]$ is the sum over $i$ of the second derivatives at $t=0$.
Let $h(\theta)=\langle\theta,\mathsf v\rangle$. For $\theta\in S_u$ the curve $A_t\theta$ has the velocity $-h\,u$ and, as a curve in $S$, the acceleration $-h\,\nabla h$ at $t=0$, where $\nabla h=\mathsf v-h\theta$. So $\dot y=-h\,y_n$ and $\ddot y=h^2H_{nn}-h\langle\nabla h,v_u\rangle$. Moreover $\nabla y_n=H_n$ on $S_u$ ($u$ is constant and $u\perp\theta$).
For the functions $h_i=\langle\theta,\mathsf v_i\rangle$ on $S_u$: $\sum h_i^2=1$, $\sum h_i\nabla h_i=0$, $\sum\nabla h_i\otimes\nabla h_i=g_{S_u}$. Hence $\sum\ddot y_i=H_{nn}$, $\sum\dot y_i^2=y_n^2$, $\sum\dot y_i\nabla\dot y_i=y_nH_n$, $\sum\nabla\dot y_i\otimes\nabla\dot y_i=y_n^2g_{S_u}+H_n\otimes H_n$. Insert this into
$$\sum_i\frac{d^2}{dt^2}\int\Psi=\sum_i\int\big\{\Psi_t\ddot y_i+\langle\Psi_\xi,\nabla\ddot y_i\rangle+\Psi_{tt}\dot y_i^2+2\dot y_i\langle\Psi_{t\xi},\nabla\dot y_i\rangle+\Psi_{\xi\xi}(\nabla\dot y_i,\nabla\dot y_i)\big\}d\theta$$
and integrate by parts in $\int_{S_u}\langle\Psi_\xi,\nabla H_{nn}\rangle=-\int_{S_u}(\operatorname{div}\Psi_\xi)H_{nn}$; $\operatorname{div}\Psi_\xi(y,v_u)=\langle\Psi_{t\xi},v_u\rangle+\langle\Psi_{\xi\xi},H\rangle$ because $S_u$ is totally geodesic. ∎

[numerical] `code_A/check_curvature_formula.py` ($n=3$) and `check_formula_dim4.py` ($n=4$): agreement with finite differences to $10^{-7}$.

*The structure.* The terms that are quadratic in $H$ are $\sum_{a,b}\Psi_{\xi_a\xi_b}\big(H(u,e_a)H(u,e_b)-H(e_a,e_b)H(u,u)\big)$, where $(e_a)$ is an orthonormal basis of $\theta^\perp\cap u^\perp$. The bracket vanishes if $e_a=u$ or $e_b=u$, so we may sum over a basis of $\theta^\perp$. These are $2\times2$ minors of $H$; $|H\wedge H|$ denotes the norm of the vector of all $2\times2$ minors of $H$.

## 3. An estimate of order zero

**Lemma 2.** There are $N$ and $C$, depending only on $n$, such that for all even $h\in C^\infty(S)$, all $\theta\in S$, $G\in C^\infty(S_\theta)$ and $0<r_0\le\frac12$
$$\Big|\int_{S_\theta}G(u)\,(R^{-1}h)(u)\,du\Big|\le C\,\|G\|_{C^N(S_\theta)}\Big(\|h\|_\infty\log\frac1{r_0}+r_0\|\nabla h\|_\infty\Big).$$

*Proof.* We may assume that $G$ is even. For $\operatorname{Re}s>-1$ let $\widetilde T_sh(u)=\frac1{\Gamma(\frac{1+s}2)}\int_S|\langle x,u\rangle|^sh(x)\,d\sigma(x)$. As in [A1], Lemma 5.1, for smooth $h$ this extends to an entire function of $s$ with values in $C(S)$, since the poles of $\int|t|^s\phi(t)dt$ for smooth even $\phi$ are simple and lie at $s=-1,-3,\dots$, where $1/\Gamma(\frac{1+s}2)$ vanishes. On spherical harmonics of even degree $k$ the multiplier of $\widetilde T_s$ is
$$\widetilde\lambda_k(s)=c_m\,\frac{\Gamma(1+\frac s2)}{\Gamma(1+\frac{s-k}2)\,\Gamma(\frac{s+k+m+1}2)} .$$
At $s=-1$, $\widetilde T_{-1}=R$, because $|t|^s/\Gamma(\frac{1+s}2)\to\delta(t)$. By the reflection formula and $k$ even,
$$\widetilde\lambda_k(-1)\,\widetilde\lambda_k(-m)=c_m^2\,\frac{\Gamma(\frac12)\Gamma(1-\frac m2)}{\Gamma(\frac{1-k}2)\Gamma(\frac{k+m}2)\Gamma(1-\frac{m+k}2)\Gamma(\frac{1+k}2)}=c_m^2\,\Gamma(\tfrac12)\Gamma(1-\tfrac m2)\,\frac{\cos\frac{\pi k}2\,\sin\frac{\pi(k+m)}2}{\pi^2}=\frac{c_m^2\,\Gamma(\frac12)}{\pi\,\Gamma(\frac m2)},$$
which does not depend on $k$ and is not $0$ (for even $m$ read the product as a limit in $s$). Hence $R^{-1}=c_m'\,\widetilde T_{-m}$ on $C^\infty_{\rm even}(S)$.

For $x\in S\setminus\{\pm\theta\}$ let $x'=P_\theta x/|P_\theta x|\in S_\theta$, with $P_\theta$ the orthogonal projection onto $\theta^\perp$, and $r=d(x,\theta)$, so $|P_\theta x|=\sin r$. By Fubini, for $\operatorname{Re}s>-1$,
$$\int_{S_\theta}G\,\widetilde T_sh\,du=\int_Sh(x)\,(\sin r)^s\,\widetilde A_s(x')\,d\sigma(x),\qquad\widetilde A_s(\zeta)=\frac1{\Gamma(\frac{1+s}2)}\int_{S_\theta}G(u)\,|\langle\zeta,u\rangle|^s\,du .$$
$\widetilde A_s(\zeta)$ is entire in $s$ and $|\widetilde A_s(\zeta)|\le C\|G\|_{C^N}$ for $s$ in a compact set. Subtract $h(\theta)$:
$$\int_{S_\theta}G\,\widetilde T_sh\,du=\int_S\big(h(x)-h(\theta)\big)(\sin r)^s\widetilde A_s(x')\,d\sigma(x)+h(\theta)\,\widetilde\lambda_0(s)\int_{S_\theta}G\,du .$$
$h$ is even, so $|h(x)-h(\theta)|\le\|\nabla h\|_\infty\min(r,\pi-r)$, and $d\sigma=(\sin r)^{m-1}dr\,dx'$. So the first integral converges absolutely and is analytic for $\operatorname{Re}s>-m-1$, and the formula holds at $s=-m$ by analytic continuation. There the integrand is at most $C\|G\|_{C^N}\min(2\|h\|_\infty,\|\nabla h\|_\infty\min(r,\pi-r))\,\frac{dr\,dx'}{\sin r}$. Split at $\min(r,\pi-r)=r_0$. ∎

## 4. Convexity controls the curvature terms

**Lemma 3.** Let $K$ be a smooth origin-symmetric convex body with $\|y\|_\infty\le1$ and $X\le1$. Then
$$\int_SX\,(1+|H|)\,d\sigma+\int_SX\,|H\wedge H|\,d\sigma\le C\int_SX\,d\sigma .$$

*Proof.* By (1.5), $\Delta y=m+X-\rho\operatorname{tr}q$ and $H(v,v)=X+X^2-\rho q(v,v)\le X(1+X)$. Since $\nabla X=2H(v,\cdot)$,
$$\int X\rho\operatorname{tr}q=\int X(m+X)-\int X\Delta y=\int X(m+X)+2\int H(v,v)\le\int X(m+2+3X)\le(m+5)\int X .\tag{4.1}$$
$q\ge0$, so $|H|\le C(1+\rho\operatorname{tr}q)$, which gives the first bound. For the second one, $H=(g+v\otimes v)-\rho q$ implies $|H\wedge H|\le C(1+\rho\operatorname{tr}q+\rho^2|q\wedge q|)$, and $|q\wedge q|\le C\sigma_2(q)$ for $q\ge0$, where $\sigma_2$ is the second elementary symmetric function of the eigenvalues. So we have to bound $\int\Omega\,\sigma_2(q)$ with $\Omega=\rho^2X$.
Let $T=(\operatorname{tr}q)g-q\ge0$. On $S=S^m$ one has $\operatorname{div}\nabla^2p=\nabla\Delta p+(m-1)\nabla p$, so $\operatorname{div}q=\nabla\Delta p+m\nabla p=\nabla\operatorname{tr}q$ and $\operatorname{div}T=0$. With $2\sigma_2(q)=\langle T,q\rangle=\langle T,\nabla^2p\rangle+p\operatorname{tr}T$ and $\operatorname{tr}T=(m-1)\operatorname{tr}q$,
$$2\int\Omega\,\sigma_2(q)=-\int T(\nabla\Omega,\nabla p)+(m-1)\int\Omega\,p\operatorname{tr}q .$$
Here $\nabla p=-pv$ and $\nabla\Omega=2\rho^2Xv+2\rho^2Hv=2\rho^2\big[(1+2X)v-\rho\,qv\big]$. So $-T(\nabla\Omega,\nabla p)=2\rho(1+2X)\,T(v,v)-2\rho^2\langle qv,Tv\rangle$. The matrices $q\ge0$ and $T\ge0$ commute, so $\langle qv,Tv\rangle\ge0$. As $T(v,v)\le X\operatorname{tr}q$,
$$2\int\Omega\,\sigma_2(q)\le\int\big(2(1+2X)+m-1\big)\rho X\operatorname{tr}q\le C\int X$$
by (4.1). ∎

## 5. The remainder

Let $\vartheta(\xi)=1+\frac12|\xi|^2-\sqrt{1+|\xi|^2}\ge0$. It is real-analytic, and $|D^j\vartheta(\xi)|\le C_j|\xi|^{\max(4-j,0)}$ for $|\xi|\le1$.

**Lemma 4.** Let $K$ be a smooth origin-symmetric convex body with $\|y\|_\infty\le1$, $X\le1$, and let $w\in C^\infty_{\rm even}(S)$. Then for $0<r_0\le\frac12$
$$\Big|\int_S\int_{S_\theta}e^{My}\vartheta(v_u)\,(\mathcal C^{-1}w)(u)\,du\,d\sigma(\theta)\Big|\le C\Big(\sup X+\|w-1\|_\infty\log\frac1{r_0}+r_0\|\nabla w\|_\infty\Big)\int_SX\,d\sigma .$$

*Proof.* Let $\Psi(t,\xi)=e^{Mt}\vartheta(\xi)$ and $k=R^{-1}w$. By (1.1) and $\mathcal C^{-1}w=(\Delta+m)k$ the left side is $\big|\int_SI[\Psi]\,(\Delta+m)k\,d\sigma\big|=\big|\int_Sk\,(\Delta_u+m)I[\Psi]\,d\sigma\big|$. By Lemma 1, $(\Delta_u+m)I[\Psi](u)=\int_{S_u}(\mathsf M+\mathsf O)\,d\theta$, where
$$\mathsf M(\theta,u)=e^{My}\sum_{a,b}\partial_a\partial_b\vartheta(v_u)\,\big(H(u,e_a)H(u,e_b)-H(e_a,e_b)H(u,u)\big)$$
($(e_a)$ an orthonormal basis of $\theta^\perp$) and $\mathsf O$ collects the other terms:
$$\mathsf O=e^{My}\big\{M^2\vartheta\,\langle v,u\rangle^2+2M\langle v,u\rangle\langle D\vartheta,H_n\rangle+\langle v,u\rangle^2\operatorname{tr}D^2\vartheta+M(\vartheta-\langle D\vartheta,v_u\rangle)H(u,u)+m\vartheta\big\},$$
all derivatives of $\vartheta$ at $v_u$. For fixed $\theta$ these are smooth functions of $u\in S_\theta$. $v_u=v-\langle v,u\rangle u$ and each derivative in $u$ of $v_u$ is $O(|v|)$, so the bounds for $D^j\vartheta$ give
$$\|\mathsf M(\theta,\cdot)\|_{C^N(S_\theta)}\le CX\,|H\wedge H|,\qquad\|\mathsf O(\theta,\cdot)\|_{C^N(S_\theta)}\le CX^2(1+|H|).\tag{5.1}$$
Now $R^{-1}1=1/\omega$, so $k=\frac1\omega+R^{-1}(w-1)$ and
$$\int_Sk\,(\Delta_u+m)I[\Psi]\,d\sigma=\frac1\omega\int_S\int_{S_\theta}(\mathsf M+\mathsf O)\,du\,d\sigma+\int_S\int_{S_\theta}R^{-1}(w-1)(u)\,(\mathsf M+\mathsf O)(\theta,u)\,du\,d\sigma(\theta).\tag{5.2}$$
*First term.* By (1.1) and Lemma 1 it is $\frac1\omega\int_S(\Delta_u+m)I[\Psi]\,d\sigma(u)=\frac m\omega\int_SI[\Psi]\,d\sigma$, because the integral of a Laplacian is $0$. So it is at most $C\int X^2\le C\sup X\int X$. (Here the minors, which are not small, cancel.)
*Second term.* By Lemma 2 with $h=w-1$, $G=(\mathsf M+\mathsf O)(\theta,\cdot)$, (5.1) and Lemma 3 it is at most $C\big(\|w-1\|_\infty\log\frac1{r_0}+r_0\|\nabla w\|_\infty\big)\int X(1+|H|+|H\wedge H|)\le C(\dots)\int X$. ∎

## 6. Proof of Theorem 7

Let $K$ be normalized as in (1.6), $D=\mathrm{avg}\,X$, and $\kappa=\varepsilon\log\frac1\varepsilon$, $\varepsilon\le c$.

**Step 1.** *Claim:*
$$m\,\mathrm{avg}\,p\ \ge\ \mathrm{avg}\big[m\,e^{(M-1)y}+M\,e^{(M-1)y}X\big]-C\kappa D.\tag{6.1}$$
Let $b_\delta=\mathcal C^{-1}p_\delta$, $q_\delta=\nabla^2p_\delta+p_\delta g\ge0$. For $l\in\mathbb N$ let $K_l$ be the smooth convex body with $\|\cdot\|_{K_l}=p_{1/l}$, $y_l=-\log p_{1/l}$, $v_l$, $X_l$. By 1.3 and 1.4, $\|y_l\|_\infty\le\varepsilon$, $\sup X_l\le C\varepsilon$, $\|p_\delta-1\|_\infty\le C\varepsilon$, $\|\nabla p_\delta\|_\infty\le C\sqrt\varepsilon$. Since $\sqrt{1+|\xi|^2}=1+\frac12|\xi|^2-\vartheta(\xi)$, (1.1) gives
$$\int_Ss_{K_l}b_\delta\,d\sigma=\int_S\int_{S_\theta}e^{My_l}\big(1+\tfrac12|(v_l)_u|^2\big)b_\delta(u)\,du\,d\sigma-\int_S\int_{S_\theta}e^{My_l}\vartheta((v_l)_u)\,b_\delta(u)\,du\,d\sigma .$$
The last integral is at most $C\kappa\int X_l$ in absolute value, by Lemma 4 with $w=p_\delta$ and $r_0=\sqrt\varepsilon$. Let $l\to\infty$ with $\delta$ fixed. $K_l\to K$ in the Hausdorff metric, so $s_{K_l}\to s_K=\omega$ uniformly (surface area is continuous on convex bodies, and all bodies contain a fixed ball); $y_l\to y$ uniformly and $v_l\to v$ in $L^2$. Hence
$$\omega\int_Sb_\delta\,d\sigma\ge\int_S\int_{S_\theta}e^{My}\big(1+\tfrac12|v_u|^2\big)b_\delta(u)\,du\,d\sigma-C\kappa\int_SX\,d\sigma .$$
By (1.2), $\omega\int b_\delta=\int Rb_\delta=\int(\Delta p_\delta+mp_\delta)=m\int p$, $\int_{S_\theta}b_\delta=\operatorname{tr}q_\delta$, and, as $|v_u|^2=X-\langle v,u\rangle^2$, $\int_{S_\theta}|v_u|^2b_\delta=X\operatorname{tr}q_\delta-q_\delta(v,v)\ge0$. So
$$m\int_Sp\,d\sigma\ge\int_Se^{My}(\Delta p_\delta+mp_\delta)\,d\sigma-C\kappa\int X=\int_S\big(-\langle\nabla e^{My},\nabla p_\delta\rangle+me^{My}p_\delta\big)d\sigma-C\kappa\int X .$$
Let $\delta\to0$: $-\langle\nabla e^{My},\nabla p\rangle=Me^{(M-1)y}X$ and $e^{My}p=e^{(M-1)y}$. This is (6.1).

**Step 2.** *The mean value.* By (1.1) and (1.4), $\omega=\mathrm{avg}\,s_K=\mathrm{avg}\int_{S_\theta}e^{My}\sqrt{1+|v_u|^2}\,du$. The mean of $|v_u|^2=X-\langle v,u\rangle^2$ over $u\in S_\theta$ is $\frac{m-1}mX=\frac MmX$. So $1\le\mathrm{avg}\big[e^{My}(1+\frac M{2m}X)\big]$ and
$$\mathrm{avg}\,e^{My}\ge1-\tfrac M{2m}(1+C\varepsilon)D.\tag{6.2}$$

**Step 3.** *Conclusion.* Let $\bar y=\mathrm{avg}\,y$ and $Y=\mathrm{avg}\,y^2$. By Taylor's formula and $|y|\le\varepsilon$, (6.2) gives $-M\bar y\le\frac M{2m}(1+C\varepsilon)D+\frac12M^2Y+C\varepsilon Y$, and
$$\mathrm{avg}\big[p-e^{(M-1)y}\big]=-M\bar y+\tfrac12\big(1-(M-1)^2\big)Y+O(\varepsilon Y)\le\tfrac M{2m}(1+C\varepsilon)D+MY+C\varepsilon Y .$$
By (6.1) the left side is at least $\frac Mm(1-C\varepsilon)D-C\kappa D$. Hence
$$Y\ge\Big(\frac1{2m}-C\kappa\Big)D-C\varepsilon Y.\tag{6.3}$$
On the other hand $|\bar y|\le C(D+Y)$ by (6.2) and by $\mathrm{avg}\,e^{My}\le1$, and $|\bar y|\le\varepsilon$, so $\bar y^2\le C\varepsilon(D+Y)$, and (1.3) gives
$$Y=\mathrm{avg}(y-\bar y)^2+\bar y^2\le\Big(\frac1{2m+2}+C\varepsilon\Big)D+C\varepsilon Y.\tag{6.4}$$
Since $\frac1{2m}>\frac1{2m+2}$, (6.3) and (6.4) are contradictory for small $\varepsilon$ unless $D=0$. So $y$ is constant, and $s_K\equiv\omega$ gives $y=0$. ∎

## 7. Remarks

1. *The derivative loss.* [CSP] (Section 6 there) and [A1] describe the difficulty of the Hausdorff-local problem: the quadratic term has the same order as the linear one. Here it is used with its sign: the quadratic term tested with $\mathcal C^{-1}p$ is $\frac12\int e^{My}(X\operatorname{tr}q-q(v,v))\ge0$. Only the quartic remainder has to be small, and Lemma 1 shows that it is.
2. *$n=3$, the exact formula.* For $n=3$, $\Psi=e^t\sqrt{1+|\xi|^2}$ and (1.5), Lemma 1 reads, with $\tau\in S_u$-direction, $\cos\psi,\sin\psi$ the components of $\tau$ along $e_1=v/|v|$ and $e_2\perp e_1$, $C_j=(1+X\cos^2\psi)^{-j/2}$,
$$(\Delta_u+2)\,\mathrm{per}_K(u)=\int_{C_u}\rho\Big\{2C_{-1}+C_1X\sin^2\psi+\rho C_3\big[q(\tau,\tau)+2X\sin\psi\,q(\tau,e_2)\big]-\rho^2C_3\det q\Big\}dt .$$
(checked numerically in `check_curvature_formula.py`). So a smooth convex body with $\mathrm{per}_K\equiv2\pi$ satisfies, for every $u$, $\int_{C_u}\rho\{C_1X\sin^2\psi+\rho C_3[q(\tau,\tau)+2X\sin\psi\,q(\tau,e_2)]-\rho^2C_3\det q\}dt=0$.
So $\int_{C_u}\rho^3C_3\det q\,dt\le C\big(1+\int_{C_u}X\,|q(\tau,\cdot)|\,dt\big)$, a restriction on the curvature of a solution along every great circle.
3. *The global question for $n=3$.* By Section 5 the quantity $\mathcal T(K)$ of [A2], Proposition 6, has an expression without singular integrals of second derivatives:
$$\mathcal T(K)=\frac12\int\rho X\,q(e_2,e_2)\,d\sigma-\int_S\int_{C_\theta}(R^{-1}p)(u)\,(\mathsf M+\mathsf O)(\theta,u)\,du\,d\sigma(\theta),$$
where only the values of $p$ enter through $R^{-1}$ (an operator of order zero after integration over $C_\theta$), against measures of total mass $O(\int X)$. So $\mathcal T(K)\ge-C(\kappa_K+\|y\|_\infty+\sup X)\int X$, where $\kappa_K$ is the size of the operators $\mathsf T_{2j}y(\theta)=\int_{C_\theta}e^{2ij\psi}(R^{-1}y)(u)\,du$, $j\ge1$. [numerical] For normalized bodies $\sup|\mathsf T_2y|$ is $0.04$ for the smoothed icosahedron, $0.08$ for the dodecahedron and the cuboctahedron, $0.12$–$0.16$ for ellipsoids of aspect ratio $1.3$, $0.23$–$0.25$ for smoothed cubes, $0.36$ for a smoothed box $1:1:1.25$. A rough count of the constants
suggests that $\sup|\mathsf T_2y|\le\frac14$ (or a corresponding bound in the mean) would be enough for the conclusion of N114, not far from what the a priori bounds $0.56\le\rho\le1.212$ of [A2] allow. [not proved] This is the most promising way to the global question that we see: it needs explicit estimates, but no new idea about regularity.

## 8. Literature

As in [A1], Section 11 and [A2], Section 7. The $n$-dimensional question (bodies determined by the surface areas, or other intrinsic volumes, of their central sections) is part of Gardner's Problem 7.6; A. Rusu (thesis 2008, Theorem 7) proved that analytic deformations of the ball with constant section functions are trivial, for sections of every dimension; V. Yaskin (2010) treated polytopes. We found no earlier local result for convex bodies in the Hausdorff metric. *Verdict:* Theorem 7, Corollary 8: NEW AS FAR AS WE CAN TELL.

## 9. Steps to attack

1. Lemma 1: the second variation under rotation of the plane (the acceleration term, the sums over the basis), and that all quadratic terms in $H$ form minors.
2. Lemma 2: the product of the multipliers for even $m$ (limit in $s$), and the value $s=-m$ after subtraction of $h(\theta)$.
3. (5.2), first term: it uses $\int_S\Delta_uI[\Psi]\,d\sigma=0$; the constant part of $k$ is $1/\omega$.
4. Step 1 of Section 6: the order of the limits ($l\to\infty$ first, then $\delta\to0$), and that the constants in Lemma 4 do not depend on $\delta$ and $l$.
5. Section 6, Step 3: the constants $\frac M{2m}+\frac M{2m}=\frac Mm$ and $\frac1{2m}>\frac1{2m+2}$.

## 10. Proposed sheet text (LaTeX), after item (v)

```latex
\item[(vi)] \emph{All dimensions.} For every $n\ge3$ there is $\varepsilon_n>0$ such that every origin-symmetric convex body $K\subset\R^n$ with
$(1-\varepsilon_n)rB\subset K\subset(1+\varepsilon_n)rB$ for some $r>0$, all of whose sections by hyperplanes through the origin have the same surface area, is a ball; the same holds for
sections by $i$-dimensional subspaces, $2\le i<n$. For $n=3$ this gives a second, independent proof of (iv). \emph{Proof in brief.} With $\rho_K=e^y$, $p=e^{-y}$ integrate the equation against
$\mathcal C^{-1}p$. Up to second order in $\nabla y$ the result is local and has a sign because $\nabla^2p+pg\ge0$; the mean value of the surface areas and the Poincar\'e inequality for even functions
(eigenvalue $2n$) then force $\nabla y=0$. The remainder of fourth order is handled by $\mathcal C^{-1}=(\Delta+n-1)R^{-1}$ and an exact formula for the Laplacian in $u$ of section integrals, in which second
derivatives of $y$ appear only in $2\times2$ minors, which convexity controls.
```

## Errata after the audit (22 December 2026, 08:20 PT)

Audit: `audit_hostile_A3.md`, md5 `a396639a219a67aba760001297dfbba5`, Section 4 (G1–G5). The audited text is everything above this section (md5 `449a548f910592f13e1a6649931f8254`). No theorem and no step of a proof changes.

- E1 (status line). "Independent of [A1]" means independent of the blow-up argument of [A1]; Lemma 4.1 and the first part of Lemma 5.1 of [A1] are used.
- E2 (Section 7, item 2). The printed formula is Lemma 1 plus the total derivative $\frac d{dt}\big[\rho\,y_n^2\,a\,(1+a^2)^{-1/2}\big]$ along $C_u$, $a=\langle v,\tau\rangle$, $y_n=\langle v,u\rangle$.
- E3 (Lemma 2). For even $m$ replace "read the product as a limit in $s$" by: $\Gamma(1+\frac s2)/\Gamma(1+\frac{s-k}2)=\prod_{j<k/2}(\frac s2-j)$ is a polynomial.
- E4 (formula (5.1)). The trace of $D^2\vartheta$ over $T_\theta S_u$ is the trace over $\theta^\perp$ minus $D^2\vartheta(u,u)$, hence smooth in $u\in S_\theta$.
- E5 (Section 7, item 3). The numerical values and the count of constants are not part of the record. $\mathcal T(K)$ can be negative (`audit_hostile_A2.md`, Section 5); a bound $\mathcal T(K)\ge-cD$ is the right target.
