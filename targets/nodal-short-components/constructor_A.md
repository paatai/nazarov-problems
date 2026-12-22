Curated by Paata Ivanisvili

# The number of short nodal components of random spherical harmonics has a variance of order $n^2\log n$ and is asymptotically normal (N088)

Constructor A. Started Tuesday 22 December 2026, 03:00 PT.

**Status: PROVED (audit and blind reconstruction pending).** For the components whose length is close to the smallest possible one the constant $b$ in the variance theorem of `targets/nodal-small-components-clt` is negative. So for these components the variance is of exact order $n^2\log n$ and the central limit theorem holds, without any condition.
**Not claimed:** anything about all components, or about components of bounded length that are not close to the minimal length (there $b<0$ is only supported by simulations); the analogous statement for components of bounded *diameter* (simulations agree with it, see 8.2).

---

## 1. Claims

*Notation.* $f_n$ is the random spherical harmonic of degree $n$ (centred Gaussian on the unit sphere $\mathbb S^2$, covariance $P_n(\cos\angle(x,y))$). $|\gamma|$ is the length of a curve. $j=2.4048\ldots$ is the first zero of $J_0$. For $\eta>0$ let $\chi_\eta:[0,\infty)\to[0,1]$ be $1$ on $[0,2\pi j+\frac\eta2]$, $0$ on $[2\pi j+\eta,\infty)$ and linear between, and
$$N_\eta(f_n)=\sum_\gamma\chi_\eta\big(\sqrt{n(n+1)}\,|\gamma|\big),$$
the sum over all connected components $\gamma$ of $\{f_n=0\}$. So $N_\eta$ counts the components of length at most $(2\pi j+\frac\eta2)/\sqrt{n(n+1)}$, with a continuous cut-off between $2\pi j+\frac\eta2$ and $2\pi j+\eta$. (For large $n$ there are no components of length less than $(2\pi j-o(1))/\sqrt{n(n+1)}$, by the Faber–Krahn and the isoperimetric inequality.) Let $h_n=n(n+1)\int_{\mathbb S^2}(f_n^4-6f_n^2+3)\,d\sigma$, $\sigma$ the area measure of $\mathbb S^2$. Let $g$ be the random plane wave (covariance $J_0(|x-y|)$ on $\mathbb R^2$), and for $T\in\mathbb R$ let $\nu_\eta(T)$ be the mean, per unit area, of $\sum_\gamma\chi_\eta(|\gamma|)$ over the components $\gamma$ of $\{g(y)+T\cos(y_1+\varphi)=0\}$, where $\varphi$ is independent and uniform on $[0,2\pi]$.

> **Theorem 1.** There is an absolute $\eta_0>0$ such that for every $\eta\in(0,\eta_0]$:
> (a) The limit $b_\eta=\frac83\lim_{T\to0}T^{-4}\big(\nu_\eta(T)-\nu_\eta(0)\big)$ exists and $b_\eta<0$. Moreover, with an absolute $c>0$,
> $$b_\eta\le-c\Big(\frac{\log(1/\eta)}{\log\log(1/\eta)}\Big)^2\nu_\eta(0),\qquad\text{so}\quad\frac{b_\eta}{\nu_\eta(0)}\to-\infty\quad(\eta\downarrow0).$$
> (b) $N_\eta(f_n)=\mathbb EN_\eta(f_n)+b_\eta h_n+R_n$ with $\mathbb ER_n^2\le C_\eta n^2$ for $n\ge2$. Hence
> $$\operatorname{Var}N_\eta(f_n)=576\,b_\eta^2\,n^2\log n+O_\eta(n^2),\qquad b_\eta^2>0 .$$
> (c) $\big(N_\eta(f_n)-\mathbb EN_\eta(f_n)\big)/\sqrt{\operatorname{Var}N_\eta(f_n)}$ converges in law to the standard normal law as $n\to\infty$; the Wasserstein distance is at most $C_\eta/\sqrt{\log n}$ for $n\ge n_1(\eta)$.

*Remark.* The proof gives the same for every nonincreasing Lipschitz $\chi:[0,\infty)\to[0,1]$ with $\chi=1$ on $[0,2\pi j+\frac\eta2]$ and $\chi=0$ on $[2\pi j+\eta,\infty)$, $\eta\le\eta_0$.

## 2. Claim ledger and idea

| Claim | Tag |
|---|---|
| Section 3: variance theorem for length functionals (Prop. 3.1) | [proved], from the verified Theorem 1 of `targets/nodal-small-components-clt` |
| Section 4: formula for $b_\eta$ through critical points (Prop. 4.4) | [proved] |
| Section 5: short nodal curves are nearly circular; length as a quadratic form (Lemmas 5.2, 5.3) | [proved] |
| Section 6: law of the modes, exact identity, sign (Props. 6.2, 6.3) | [proved] |
| Theorem 1 (Section 7) | [proved] |
| $b_\eta<0$ for all $\eta>0$; the diameter version | [numerical], 8.1, 8.2 |

*Idea.* The constant $b_\eta$ is the fourth-order response of the density of short components to a small plane wave $T\cos(y_1+\varphi)$. Count each short component through the critical points inside it, with their indices (the sum of the indices is $1$). By the Kac–Rice formula the density is an integral over the Fourier–Bessel modes $a_k$ of the field at a critical point ($a_1=0$). A component of length at most $2\pi j+\eta$ encloses an area at least $\pi j^2$ (Faber–Krahn). By Bonnesen-type inequalities it lies in an annulus of width $C\sqrt\eta$, and then its length is $2\pi j+\sum_{k\ge2}\mu_k|a_k/a_0|^2$ up to a small error, with explicit $\mu_k>0$; there is no linear term, because circles are optimal. So under the conditional law the numbers $|a_k|^2$, $k\ge2$, are independent exponential variables conditioned on a linear inequality, and the phases are independent and uniform. All modes $2\le k\le K$, $K\sim\frac{\log(1/\eta)}{2\log\log(1/\eta)}$, are forced to be tiny, the modes $k\ge K+14$ are practically free, and there are at most $13$ in between. An exact scaling identity then gives $3b_\eta/\nu_\eta(0)=-\frac12K^2+O(K)$.

---

## 3. The variance theorem for functions of the length

References "[S, …]" are to `targets/nodal-small-components-clt/constructor_A.md` (Theorem 1 there is verified, see its `AUDIT.md`). "[C, …]" is `targets/nodal-variance-cubic/constructor_A.md`. For $n<\infty$ let $X=X_n$ be the sphere of radius $\nu=\sqrt{n(n+1)}$ and $f(x)=f_n(x/\nu)$, so $\Delta f=-f$; lengths on $X$ are $\nu$ times the lengths on $\mathbb S^2$. For $n=\infty$ let $X=\mathbb R^2$ and $f=g$. A *solution* is a real function $u\not\equiv0$ on $X$ with $\Delta u=-u$. A *closed nodal curve* of $u$ is a connected component $\gamma$ of $\{u=0\}$ that is a smooth Jordan curve with $\nabla u\ne0$ on $\gamma$.

**Proposition 3.1.** Let $\chi:[0,\infty)\to[0,1]$ be Lipschitz with compact support, $N^\chi(f_n)=\sum_\gamma\chi(\nu|\gamma|)$, and let $\nu^\chi(T)$ be defined as $\nu_\eta(T)$ with $\chi$ in place of $\chi_\eta$. Then $b^\chi=\frac83\lim_{T\to0}T^{-4}(\nu^\chi(T)-\nu^\chi(0))$ exists, $N^\chi(f_n)=\mathbb EN^\chi(f_n)+b^\chi h_n+R_n$ with $\mathbb ER_n^2\le C_\chi n^2$, $\operatorname{Var}N^\chi(f_n)=576(b^\chi)^2n^2\log n+O_\chi(n^2)$, and if $b^\chi\ne0$ the central limit theorem of Theorem 1(c) holds for $N^\chi$.

*Proof.* Let $\chi=0$ on $[L_0,\infty)$; a closed nodal curve $\gamma$ with $\chi(|\gamma|)>0$ has diameter less than $\rho:=\frac{L_0}2$. In the proof of [S, Theorem 1] replace $\psi_x(u)=\sum_{\operatorname{diam}\gamma\le\rho_n}w_\gamma(x)$ by
$$\psi_x(u)=\sum_\gamma\chi(|\gamma|)\,w_\gamma(x),\qquad w_\gamma(x)=\frac{(1-d(x,\gamma))_+}{\int_X(1-d(z,\gamma))_+dz},$$
$|\gamma|$ the length in $X$. The proof uses the functional only through [S, Lemma 4.1, Lemma 4.3, Corollary 4.4] and [S, (6.3)].
*Lemma 4.1* (boundedness, invariance under isometries and under $u\mapsto tu$, $\int_X\psi_xdx=N^\chi$) has the same proof.
*Lemma 4.3 (stability).* Let $F=f+v$ and $u'$ be as there. Consider the events (1) $\|F\|_{C^2(B)}\le Q=\varepsilon^{-1/40}$, (2) $|F|+|\nabla F|\ge\beta=\varepsilon^{1/4}$ on $B''$, (4) $\|F-u'\|_{C^2(B)}\le\varepsilon$ of its proof; event (3) (about the diameters) is not needed. As there, on these events the zero sets of $u_s=F+s(u'-F)$, $0\le s\le1$, move in $B''$ with normal speed at most $2\varepsilon/\beta$, and the closed nodal curves of $F$ and of $u'$ that can contribute to $\psi_x$ correspond to each other, with $|w_\gamma(x)-w_{\gamma'}(x)|\le C\varepsilon^{3/4}$. Along the flow the curvature of the curve $\gamma_s$ is at most $C\|u_s\|_{C^2}/|\nabla u_s|\le CQ/\beta$, so $\big|\frac d{ds}\log|\gamma_s|\big|\le\frac{CQ}\beta\cdot\frac{2\varepsilon}\beta=C\varepsilon^{19/40}$ and $||\gamma|-|\gamma'||\le C\varepsilon^{0.4}$ for curves of length at most $L_0+1$. Hence $|\psi_x(F)-\psi_x(u')|\le C_\chi\varepsilon^{0.4}$ on these events, and the conclusion of [S, Lemma 4.3] holds (with a constant $C_\chi$).
*Corollary 4.4* follows as there. *(6.3)* (comparison of $X_n$ with the plane): in the coordinates $\exp_x$ lengths on $X_n$ and Euclidean lengths differ by a factor $1+O(n^{-2})$ on bounded sets; so the corresponding curves have lengths that differ by at most $C\varepsilon^{0.4}+Cn^{-2}$, and the rest of the argument is unchanged. The other parts of the proof ([S, Sections 5, 7, 8]) do not depend on the functional. $\square$

So Theorem 1 follows from Proposition 3.1 as soon as $b_\eta<0$ is proved. This is the subject of Sections 4–6; from now on $n=\infty$ and $X=\mathbb R^2$.

---

## 4. Critical points inside short components, and a formula for $b_\eta$

*Modes.* For a solution $u$ on $\mathbb R^2$ and a point $p$ let $a_k(p)$, $k\in\mathbb Z$, be the modes of $u$ at $p$: $u(p+re^{i\theta})=\sum_ka_k(p)J_k(r)e^{ik\theta}$, $a_{-k}=(-1)^k\overline{a_k}$ ([S, Section 3]; the frame at $p$ is the standard one). For the plane wave, $a_0(p)$ is real standard Gaussian and $a_k(p)$, $k\ge1$, are independent complex Gaussian with $\mathbb E|a_k|^2=1$ (density $\frac1\pi e^{-|z|^2}$), independent of $a_0$. Since $\nabla u(p)=(\operatorname{Re}a_1,-\operatorname{Im}a_1)$ and $u=a_0(1-\frac{r^2}4)+\frac14\operatorname{Re}(a_2z^2)+O(r^3)$, $z=re^{i\theta}$, at a critical point $p$ the Hessian has the determinant $\frac14(a_0^2-|a_2|^2)$. For a sequence $x=(a_0,(a_k)_{k\ge2})$ with $a_0\in\mathbb R$, $a_k\in\mathbb C$ let
$$u_x=\sum_{k\ne\pm1}a_kE_k,\qquad E_k=J_k(r)e^{ik\theta},\quad a_{-k}=(-1)^k\overline{a_k} .$$
$\mathsf P$ is the law of $x$ under which $a_0$ and the $a_k$ are independent, standard as above. For the plane wave this is the law of the modes at $0$ given $\nabla g(0)=0$.

*Short curves.* For a closed nodal curve $\gamma$ of $u$ let $D(\gamma)$ be the bounded component of $\mathbb R^2\setminus\gamma$, and let $\mathcal C_\eta(u)$ be the set of closed nodal curves of length less than $2\pi j+\eta$.

**Lemma 4.1.** There are absolute $\eta_1,C$ such that for $\eta\le\eta_1$, every solution $u$ on $\mathbb R^2$ and $\gamma\in\mathcal C_\eta(u)$: (a) $u\ne0$ in $D(\gamma)$ and $\pi j^2\le|D(\gamma)|\le\pi(j+\eta)^2$; the sets $D(\gamma)$, $\gamma\in\mathcal C_\eta(u)$, are pairwise disjoint. (b) There is $c\in\mathbb R^2$ with $B(c,j-C\sqrt\eta)\subset D(\gamma)\subset B(c,j+C\sqrt\eta)$.

*Proof.* (a) By the isoperimetric inequality $|D(\gamma)|\le|\gamma|^2/4\pi\le\pi(j+\eta)^2<2\pi j^2$. Every nodal domain $\Omega\subset D(\gamma)$ has the first Dirichlet eigenvalue $1$, so $|\Omega|\ge\pi j^2$ by Faber–Krahn, and there is at most one. A solution has no isolated zeros and no zeros at which it does not change sign (mean value property), so $u\neq0$ in $D(\gamma)$. Two different curves in $\mathcal C_\eta(u)$ cannot be nested, since a curve inside $D(\gamma)$ would consist of zeros.
(b) Let $L=|\gamma|$, $A=|D(\gamma)|$, and let $r$, $R$ be the inradius and the circumradius of $D(\gamma)$. For simply connected domains $Lr\ge A+\pi r^2$ (the inner parallel curve at distance $t$ has length at most $L-2\pi t$; R. Osserman, *Bonnesen-style isoperimetric inequalities*, Amer. Math. Monthly 86 (1979), 1–29), and $LR\ge A+\pi R^2$ (for convex sets this is Bonnesen's inequality; passing to the convex hull decreases $L$ and increases $A$). So $r,R$ lie between the roots $\frac{L\pm\sqrt{L^2-4\pi A}}{2\pi}$, and $L^2-4\pi A\le(2\pi j+\eta)^2-4\pi^2j^2\le C\eta$. Hence $r,R\in[j-C\sqrt\eta,j+C\sqrt\eta]$. With an inscribed disc $B(c',r)$ and the circumscribed disc $B(c,R)$ we have $|c-c'|\le R-r$, which gives (b) with a larger $C$. $\square$

By Lemma 4.1(a), if $\eta\le\eta_1$ then at most one $\gamma\in\mathcal C_\eta(u_x)$ satisfies $0\in D(\gamma)$; call it $\gamma_0(x)$. Let
$$\mathfrak D(x)=\frac1{4\pi}\big(a_0^2-|a_2|^2\big)\,\chi_\eta(|\gamma_0(x)|)\qquad(\chi_\eta(|\gamma_0|):=0\text{ if there is no }\gamma_0).$$
$\mathfrak D$ is invariant under $a_k\mapsto e^{ik\alpha}a_k$ (rotation of $u_x$ about $0$) and $\mathfrak D(tx)=t^2\mathfrak D(x)$ for real $t$, because the zero set does not change.

**Lemma 4.2 (index formula).** Let $\eta\le\eta_1$, $w_k=\cos(\varphi+\frac{k\pi}2)$. For every $T\in\mathbb R$,
$$\nu_\eta(T)=\mathbb E_\varphi\,e^{-T^2w_1^2}\,\mathsf E\,\mathfrak D(x+Tw'),\qquad w'=(w_0,(w_k)_{k\ge2}).$$
In particular $\nu_\eta(0)=\mathsf E\mathfrak D$.

*Proof.* Let $G=g+Tw^\varphi$, $w^\varphi(y)=\cos(y_1+\varphi)$; $w^\varphi$ has the modes $w_k$ at $0$ (Jacobi–Anger). Almost surely $0$ is a regular value of $G$ and the critical points of $G$ are non-degenerate (Bulinskaya). For $\gamma\in\mathcal C_\eta(G)$ the field $\nabla G$ is normal to $\gamma$, does not vanish on $\gamma$, and points everywhere on $\gamma$ into $D(\gamma)$ or everywhere out of it. By the Poincaré–Hopf theorem the sum of $\operatorname{ind}(p)=\operatorname{sgn}\det\nabla^2G(p)$ over the critical points $p\in D(\gamma)$ is $1$. So the density of $\sum_\gamma\chi_\eta(|\gamma|)$ equals the density of $\sum_p\operatorname{ind}(p)\sum_{\gamma:p\in D(\gamma)}\chi_\eta(|\gamma|)$: averaged over $\varphi$, $G$ is stationary, both sums attribute to each $\gamma$ the total mass $\chi_\eta(|\gamma|)$ within bounded distance of $\gamma$, and boundary effects in a disc of radius $R$ are $O(R)$. By Lemma 4.1(a) the inner sum is $\chi_\eta(|\gamma_0|)$ for $p=0$. The Kac–Rice formula for the critical points of $G$ with a bounded mark (J.-M. Azaïs, M. Wschebor, *Level Sets and Extrema of Random Processes and Fields*, Wiley 2009, Theorem 6.4; for measurable marks by a monotone class argument) and stationarity give
$$\nu_\eta(T)=\mathbb E_\varphi\,p_{\nabla G(0)}(0)\,\mathbb E\big[\det\nabla^2G(0)\,\chi_\eta(|\gamma_0|)\,\big|\,\nabla G(0)=0\big].$$
$\nabla G(0)=(\operatorname{Re}A_1,-\operatorname{Im}A_1)$, $A_1=a_1+Tw_1$, has at $0$ the density $\frac1\pi e^{-T^2w_1^2}$. Given $A_1=0$ the modes of $G$ at $0$ are $a_k+Tw_k$, $k\neq\pm1$, with independent standard $a_k$, and $\det\nabla^2G(0)=\frac14(A_0^2-|A_2|^2)$. $\square$

**Lemma 4.3 (stability of $\mathfrak D$).** There is an absolute $c>0$ and for $\eta\le\eta_1$ a constant $C_\eta\le C\eta^{-C}$ such that for $M\ge2$ the following holds. Let $x$ have the law $\mathsf P$, possibly shifted by $T(w_k)_{k<M}$ with $|T|\le1$, and let $\tilde x$ be obtained from $x$ by replacing $a_k$, $k\ge M$, by an independent copy, by $0$, or by $a_k+Tw_k$. Then $\mathsf E|\mathfrak D(x)-\mathfrak D(\tilde x)|^2\le C_\eta e^{-cM\log M}$. In particular $\|\mathfrak D-\mathsf E[\mathfrak D\,|\,(a_k)_{k<M}]\|_2\le C_\eta e^{-cM\log M}$ (with a smaller $c$).

*Proof.* We may assume $M\ge M_0$ with a large absolute $M_0$; then $a_0,a_2$ are the same for $x$ and $\tilde x$. Let $\delta=e^{-c_0M\log M}$ with a small absolute $c_0$. The difference $v=u_x-u_{\tilde x}$ satisfies $\mathbb E\|v\|_{C^2(B(0,12))}\le\sum_{k\ge M}\frac{C^k}{k!}\le\delta^2$, by $\|E_k\|_{C^2(B(0,12))}\le C^k/k!$, so $\|v\|_{C^2}\le\delta$ off an event of probability $\le\delta$. Let $\beta=\delta^{1/4}$, $Q=\delta^{-1/40}$, $r_0=\delta^{c_1}$ with a small absolute $c_1$, and let $u=u_x$. Consider the events (1) $\|u\|_{C^2(B(0,12))}\le Q$; (2) $|a_0|\ge2Qr_0^2$; (3) $|u|+|\nabla u|\ge\beta$ on $B(0,12)\setminus B(0,r_0)$. (1) fails with probability $\le Ce^{-cQ^2}$, (2) with probability $\le2Qr_0^2$. For $y\ne0$ the vector $(g(y),\nabla g(y),\nabla g(0))$ is non-degenerate, because $e^{iy\cdot\xi}(s+it\cdot\xi)+it'\cdot\xi$ ($s\in\mathbb R$, $t,t'\in\mathbb R^2$) vanishes for all $\xi$ on the unit circle only if $s=t=t'=0$; its determinant is a real-analytic function of $y$ that is positive for $y\neq0$, so it is at least $c|y|^{C}$ on $|y|\le12$ (Łojasiewicz). So $(u(y),\nabla u(y))$ has a density at most $C|y|^{-C}$ (a deterministic shift does not change this). As in [S, Lemma 4.3], (3) fails, given (1), with probability at most $C(Q/\beta)^2\beta^3r_0^{-C}\le\delta^{1/5}$ if $c_1$ is small.
On the good event, for $|y|\le r_0$: $|u(y)-a_0|\le\frac12Qr_0^2$ since $\nabla u(0)=0$, so $|u|\ge Qr_0^2\ge\beta$ on $B(0,r_0)$. So $|u|+|\nabla u|\ge\beta$ on $B(0,12)$, and as in the proof of Proposition 3.1 the closed nodal curves of $u$ and of $\tilde u=u_{\tilde x}$ of length less than $2\pi j+1$ that enclose $0$ correspond to each other: the zero sets of $u+s(\tilde u-u)$ move with displacement at most $2\delta/\beta<\frac{r_0}2$, their lengths change by at most $C\delta^{0.4}$, and they do not enter $B(0,\frac{r_0}2)$. By Lemma 4.1(a) there is at most one such curve of length less than $2\pi j+\eta$ for each of the two functions. Since $\chi_\eta$ has the Lipschitz constant $\frac2\eta$ and vanishes at $2\pi j+\eta$, $|\mathfrak D(x)-\mathfrak D(\tilde x)|\le C(a_0^2+|a_2|^2)\eta^{-1}\delta^{0.4}$ on the good event. On the bad event use the Cauchy–Schwarz inequality. Decrease $c$. $\square$

**Proposition 4.4.** Let $\eta\le\eta_1$ and, for $m\ge2$,
$$X_{\varphi,m}=w_0a_0+\sum_{2\le k\le m}2w_k\operatorname{Re}a_k,\qquad Y_{\varphi,m}=\tfrac12w_0^2+\sum_{1\le k\le m}w_k^2,\qquad:\!X^4\!:\;=X^4-12X^2Y+12Y^2 .$$
Then $L_m:=\mathbb E_\varphi\mathsf E[\mathfrak D:\!X_{\varphi,m}^4\!:]$ converges as $m\to\infty$, with $|L_m-L_\infty|\le C_\eta e^{-cm\log m}$, $C_\eta\le C\eta^{-C}$, and $b_\eta=\frac19L_\infty$.

*Proof.* Let $|T|\le\frac14$ and $m\ge2$ with $T^2(2m+1)\le\frac12$. By Lemma 4.2, Lemma 4.3 (with $M=m+1$, applied at $x+Tw'_{\le m}$) and the Cameron–Martin formula for the modes $a_0,a_2,\dots,a_m$,
$$\nu_\eta(T)=\mathbb E_\varphi\mathsf E\big[\mathfrak D\exp(TX_{\varphi,m}-T^2Y_{\varphi,m})\big]+O(C_\eta e^{-cm\log m}).$$
($e^{-T^2w_1^2}$ is the factor with $k=1$ in $Y$.) The exponential is $\sum_q\frac{T^q}{q!}:\!X_{\varphi,m}^q\!:$ with the Wick powers with respect to $\mathsf P$, $\|:\!X^q\!:\|_2=\sqrt{q!}\,(2Y)^{q/2}$ and $2Y\le2m+1$. So the terms $q\ge6$ contribute at most $C\|\mathfrak D\|_2(T^2m)^3$. Since $X_{\varphi+\pi,m}=-X_{\varphi,m}$, the odd $q$ vanish after averaging over $\varphi$.
*$q=2$.* By rotation invariance $\mathsf E[\mathfrak Da_k\overline{a_l}]=0$ for $k\ne l$, $\mathsf E[\mathfrak Da_ka_l]=0$ and $\mathsf E[\mathfrak Da_0a_k]=0$ for $k,l\ge2$. As $\mathbb E_\varphi w_k^2=\frac12$, $\mathbb E_\varphi\mathsf E[\mathfrak D:\!X_{\varphi,m}^2\!:]=\mathsf E\big[\mathfrak D\big(\tfrac12a_0^2+\sum_{2\le k\le m}|a_k|^2-m-\tfrac12\big)\big]$. For $m'>m$ let $\mathfrak D^{(m')}(x)=\mathfrak D(a_0,a_2,\dots,a_{m'},0,0,\dots)$. It is homogeneous of degree 2 in $2m'-1$ real standard Gaussian coordinates $y$ with $|y|^2=a_0^2+2\sum_{2\le k\le m'}|a_k|^2$, so $\mathsf E[\mathfrak D^{(m')}|y|^2]=(2m'+1)\mathsf E\mathfrak D^{(m')}$. Hence the same expression with $\mathfrak D^{(m')}$ in place of $\mathfrak D$ is $-\sum_{m<k\le m'}\mathsf E[\mathfrak D^{(m')}(|a_k|^2-1)]$, which is at most $\sum_{k>m}C_\eta e^{-ck\log k}$, since $|a_k|^2-1$ is orthogonal to the functions of $(a_l)_{l<k}$. Let $m'\to\infty$ (Lemma 4.3): the coefficient of $T^2$ is $O(C_\eta e^{-cm\log m})$.
*$q=4$.* For $m<m'$ the difference $:\!X_{\varphi,m'}^4\!:-:\!X_{\varphi,m}^4\!:$ is a combination with bounded coefficients of Wick products of four modes with maximal index $M\in(m,m']$, at most $CM^3$ for each $M$; each is orthogonal to the functions of $(a_l)_{l<M}$. So $|L_{m'}-L_m|\le\sum_{M>m}CM^3C_\eta e^{-cM\log M}$, and $L_\infty$ exists.
Altogether $\nu_\eta(T)=\nu_\eta(0)+\frac{T^4}{24}L_\infty+O_\eta(e^{-cm\log m})+O_\eta((T^2m)^3)$. With $m=\lceil\log\frac1{|T|}\rceil$ the error is $O_\eta(T^6\log^3\frac1{|T|})$. So $b_\eta=\frac83\cdot\frac1{24}L_\infty$. $\square$

---
