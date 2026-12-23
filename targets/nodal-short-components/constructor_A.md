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

*Remark.* The proof gives the same for every nonincreasing $\chi:[0,\infty)\to[0,1]$ with $\chi=1$ on $[0,2\pi j+\frac\eta2]$, $\chi=0$ on $[2\pi j+\eta,\infty)$ and Lipschitz constant at most $\eta^{-p}$; then $\eta_0$ depends on $p$.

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
*$q=2$.* By rotation invariance $\mathsf E[\mathfrak Da_k\overline{a_l}]=0$ for $k\ne l$, $\mathsf E[\mathfrak Da_ka_l]=0$ and $\mathsf E[\mathfrak Da_0a_k]=0$ for $k,l\ge2$. As $\mathbb E_\varphi w_k^2=\frac12$, $\mathbb E_\varphi\mathsf E[\mathfrak D:\!X_{\varphi,m}^2\!:]=\mathsf E\big[\mathfrak D\big(\tfrac12a_0^2+\sum_{2\le k\le m}|a_k|^2-m-\tfrac12\big)\big]$. For $m'>m$ let $\mathfrak D^{(m')}(x)=\mathfrak D(a_0,a_2,\dots,a_{m'},0,0,\dots)$; by Lemma 4.3 (replacement by $0$) $\|\mathfrak D-\mathfrak D^{(m')}\|_2\le C_\eta e^{-cm'\log m'}$. $\mathfrak D^{(m')}$ is homogeneous of degree 2 in $2m'-1$ real standard Gaussian coordinates $y$ with $|y|^2=a_0^2+2\sum_{2\le k\le m'}|a_k|^2$, so $\mathsf E[\mathfrak D^{(m')}(|y|^2-2m'-1)]=0$. Hence $\mathsf E\big[\mathfrak D\big(\frac12a_0^2+\sum_{2\le k\le m'}|a_k|^2-m'-\frac12\big)\big]\to0$ as $m'\to\infty$, and so
$$\mathbb E_\varphi\mathsf E[\mathfrak D:\!X_{\varphi,m}^2\!:]=-\sum_{k>m}\mathsf E[\mathfrak D(|a_k|^2-1)]=O(C_\eta e^{-cm\log m}),$$
because $|a_k|^2-1$ is orthogonal to the functions of $(a_l)_{l<k}$ (Lemma 4.3). So the coefficient of $T^2$ is $O(C_\eta e^{-cm\log m})$.
*$q=4$.* For $m<m'$ the difference $:\!X_{\varphi,m'}^4\!:-:\!X_{\varphi,m}^4\!:$ is a combination with bounded coefficients of Wick products of four modes with maximal index $M\in(m,m']$, at most $CM^3$ for each $M$; each is orthogonal to the functions of $(a_l)_{l<M}$. So $|L_{m'}-L_m|\le\sum_{M>m}CM^3C_\eta e^{-cM\log M}$, and $L_\infty$ exists.
Altogether $\nu_\eta(T)=\nu_\eta(0)+\frac{T^4}{24}L_\infty+O_\eta(e^{-cm\log m})+O_\eta((T^2m)^3)$. With $m=\lceil\log\frac1{|T|}\rceil$ the error is $O_\eta(T^6\log^3\frac1{|T|})$. So $b_\eta=\frac83\cdot\frac1{24}L_\infty$. $\square$

---

## 5. Short components around a critical point are nearly circular

*Constants.* For $k\ge2$ let $\Lambda_k=J_k'(j)/J_k(j)$ and
$$\mu_k=\frac{2\pi}j\big(k^2+1+2j\Lambda_k\big)\Big(\frac{J_k(j)}{J_1(j)}\Big)^2 .$$
$J_k$ increases on $[0,j'_{k,1}]$ and $j'_{k,1}\ge j'_{2,1}>3>j$ for $k\ge2$; so $\Lambda_k>0$ and $\mu_k>0$. (For $k=1$ the same formula gives $0$, since $\Lambda_1=-\frac1j$; this mode corresponds to translations.) From $J_k(j)=\frac{(j/2)^k}{k!}(1+O(\frac1k))$ we get $\mu_{k+1}/\mu_k=\frac{j^2}{4k^2}(1+O(\frac1k))$. Let
$$K=K(\eta)=\max\{k\ge2:\ \mu_k\ge k^{12}\eta\},\qquad K_1=K^3 .$$
For small $\eta$, $K$ is well defined, $K\to\infty$ as $\eta\downarrow0$, and $2K\log K=(1+o(1))\log\frac1\eta$, so $K=(\frac12+o(1))\frac{\log(1/\eta)}{\log\log(1/\eta)}$. Since the $\mu_k$ decrease for $k\ge k_0$ and are bounded below on $2\le k\le k_0$,
$$\mu_k\ge K^{12}\eta\ \ (2\le k\le K),\qquad\mu_k\le K^{-12}\Big(\frac2{K^2}\Big)^{k-K-14}\eta\ \ (k\ge K+14). \tag{5.1}$$
(For the second bound: $\mu_{K+1}<(K+1)^{12}\eta$, and the ratios $\mu_{k+1}/\mu_k$ are at most $\frac{1.5}{K^2}$ for $k>K$.) A sequence $x$ is *typical* if $|a_0|\ge e^{-K_1}$ and $|a_k|\le(k+1)K_1$ for all $k\ge0$, $k\ne1$. Since $\mathsf P\{|a_0|<e^{-K_1}\}\le e^{-K_1}$ and $\mathsf P\{|a_k|>s\}\le2e^{-s^2/2}$, $\mathsf P\{x\text{ not typical}\}\le2e^{-K_1}$ for small $\eta$. In this section $\eta$ is small and $C$ is absolute; $K_1^C$ stands for a power of $K_1$ that may change, so $K_1^C\eta^{0.01}\le1$.

**Lemma 5.1.** Let $x$ be typical, $\gamma\in\mathcal C_\eta(u_x)$, $0\in D(\gamma)$. Then $P:=u_x/a_0-J_0(|\cdot|)$ satisfies $\|P\|_{C^4(B(0,j+1/K_1))}\le\eta^{1/6}$, and $\gamma=\{r=j+\delta(\theta)\}$ with $\|\delta\|_{C^3}\le C\eta^{1/6}$.

*Proof.* Let $u=u_x$, $D=D(\gamma)$, and $c$ as in Lemma 4.1(b).
*Step 1 (eigenfunction).* $v=u\mathbf 1_D\in H_0^1(B^+)$, $B^+=B(c,j+C\sqrt\eta)$, satisfies $\int|\nabla v|^2=\int v^2$. Let $\phi=J_0(j|\cdot-c|/(j+C\sqrt\eta))$, the first Dirichlet eigenfunction of $B^+$, with eigenvalue $\lambda_1\ge1-C\sqrt\eta$; the second eigenvalue is at least $2$. Write $v=\alpha\phi+z$ with $z\perp\phi$ in $L^2$ (then also $\int\nabla z\cdot\nabla\phi=0$). So $\alpha^2(1-\lambda_1)\|\phi\|_2^2=\|\nabla z\|_2^2-\|z\|_2^2\ge\frac12\|\nabla z\|_2^2$; in particular $\alpha\ne0$, and $\|z\|_{H^1}\le C\eta^{1/4}|\alpha|$. As $\|\phi-J_0(|\cdot-c|)\|_\infty\le C\sqrt\eta$ on $B(c,j)$, $\|u/\alpha-J_0(|\cdot-c|)\|_{L^2(B(c,j-C\sqrt\eta))}\le C\eta^{1/4}$. This function solves $\Delta h+h=0$; by interior elliptic estimates its $C^4$ norm on $B(c,j-\frac14)$ is at most $C\eta^{1/4}$.
*Step 2 (critical points).* Since $J_0'=-J_1$ is negative on $(0,j-\frac14]$ and $J_0''(0)=-\frac12$, $u$ has exactly one critical point $p$ in $B(c,j-\frac14)$, and $|p-c|\le C\eta^{1/4}$. Let $a_k(p)$ be the modes of $u$ at $p$; $a_1(p)=0$. We claim
$$|a_k(p)|\le C(k+1)K_1\ (k\ge0),\qquad|a_0(p)|\ge ce^{-K_1}. \tag{5.2}$$
By the addition theorem $a_k(p)=\sum_l\pm e^{i(\dots)}J_{k-l}(|p|)a_l$, with $|J_m(s)|\le(s/2)^{|m|}/|m|!$ and $|p|\le3j$; so typicality gives the first bound. $|a_0(p)|=|u(p)|\ge\frac12|\alpha|$ by Step 1. The heat kernel bound $\sup_D|u|\le e\|p_1(x,\cdot)\|_{L^2(\mathbb R^2)}\|u\|_{L^2(D)}\le C\|v\|_2\le C|\alpha|$ (for $u|_D=e\cdot e^{\Delta_D}u|_D$) and $|a_0|=|u(0)|\ge e^{-K_1}$ give the second one.
*Step 3 (all modes at $p$).* In polar coordinates at $p$, $h=u/a_0(p)-J_0(r)=\sum_{k\ge2}2\operatorname{Re}(\sigma_ke^{ik\theta})J_k(r)$ with $\sigma_k=a_k(p)/a_0(p)$. By Lemma 4.1(b) and Step 2, $B(p,r_*)\subset D$ with $r_*=j-C\eta^{1/4}$, and $u/a_0(p)>0$ in $D$. So $h\ge-J_0(r)$ on the circle of radius $r\le r_*$ about $p$; as $h$ has mean $0$ on this circle and $J_0\ge0$ on $[0,j]$, $\int_0^{2\pi}|h|d\theta=2\int h_-d\theta\le4\pi J_0(r)$. Hence $|\sigma_k|J_k(r)=\big|\frac1{2\pi}\int he^{-ik\theta}d\theta\big|\le2J_0(r)$ for *every* $k\ge2$, and with $r=r_*$
$$|\sigma_k|\,J_k(r_*)\le C\eta^{1/4}\qquad(k\ge2). \tag{5.3}$$
*Step 4.* Let $B'=B(p,j+\frac1{K_1})$. For $2\le k\le K_1$: $(\log J_k)'(r)\le\frac kr$ on $(0,j'_{k,1})$, so $J_k(r)\le J_k(r_*)(r/r_*)^k\le CJ_k(r_*)$ for $r_*\le r\le j+\frac1{K_1}$, and $\|J_k(r)e^{ik\theta}\|_{C^4(B')}\le CK_1^4J_k(r_*)$ (recurrences for $J_k'$ if $r\ge1$, elliptic estimates if $r\leq1$). For $k>K_1$: $|\sigma_k|\le CkK_1e^{K_1}$ by (5.2) and $\|J_k(r)e^{ik\theta}\|_{C^4(B(p,3))}\le C^k/k!$; the sum over $k>K_1$ is at most $e^{-K_1}$. With (5.3), $P_p:=u/a_0(p)-J_0(|\cdot-p|)$ satisfies $\|P_p\|_{C^4(B')}\le K_1^C\eta^{1/4}+e^{-K_1}\le\eta^{1/6}$. Since $\nabla P_p(p)=0$ and $|\nabla J_0(|\cdot-p|)|\ge c|\cdot-p|$ on $B'$, $p$ is the only critical point of $u$ in $B'\supset D$. But $0\in D$ is a critical point of $u$. So $p=0$, $P=P_p$, $s_k:=a_k/a_0=\sigma_k$.
*Step 5.* $\gamma$ lies in $\{|r-j|\le C\eta^{1/4}\}$ by Lemma 4.1(b). There $J_0+P=0$ has for each $\theta$ exactly one solution $r=j+\delta(\theta)$ ($J_0'(j)\ne0$, implicit function theorem), with $\|\delta\|_{C^3}\le C\eta^{1/6}$; this graph is a closed curve in the zero set of $u$, so it is $\gamma$. $\square$

**Lemma 5.2 (length).** Let $x$ be typical and $\|P\|_{C^4(B(0,j+1/K_1))}\le\varepsilon$ with $\varepsilon\le\eta^{0.1}$. In $\{|r-j|\le\frac1{2K_1}\}$ the zero set of $u_x$ is one closed curve $\{r=j+\delta(\theta)\}$, and its length is
$$2\pi j+\mathcal Q(x)+O(\varepsilon^3+e^{-K_1}),\qquad\mathcal Q(x)=\sum_{2\le k\le K_1}\mu_k\Big|\frac{a_k}{a_0}\Big|^2 .$$

*Proof.* The first statement follows as in Step 5. Put $\delta_1=P(j,\cdot)/J_1(j)=\sum_{k\ge2}2\operatorname{Re}(d_ke^{ik\theta})$, $d_k=\frac{a_k}{a_0}\frac{J_k(j)}{J_1(j)}$. Since $J_0(j)=0$, $J_0'(j)=-J_1(j)$ and $J_0''(j)=\frac{J_1(j)}j$, the equation $J_0(j+\delta)+P(j+\delta,\theta)=0$ gives in $C^1$
$$\delta=\delta_1+\frac{\delta_1\,\partial_rP(j,\cdot)}{J_1(j)}+\frac{\delta_1^2}{2j}+O(\varepsilon^3),\qquad\frac{\partial_rP(j,\cdot)}{J_1(j)}=\sum_{k\ge2}2\operatorname{Re}(\Lambda_kd_ke^{ik\theta}).$$
The length is $\int_0^{2\pi}\sqrt{(j+\delta)^2+\delta'^2}\,d\theta=2\pi j+\int\delta\,d\theta+\frac1{2j}\int\delta_1'^2d\theta+O(\varepsilon^3)$. As $\int\delta_1=0$, $\int\delta_1^2=4\pi\sum|d_k|^2$, $\int\delta_1\frac{\partial_rP}{J_1(j)}=4\pi\sum\Lambda_k|d_k|^2$ and $\int\delta_1'^2=4\pi\sum k^2|d_k|^2$, the length is $2\pi j+4\pi\sum_{k\ge2}\big(\Lambda_k+\frac1{2j}+\frac{k^2}{2j}\big)|d_k|^2+O(\varepsilon^3)=2\pi j+\sum_{k\ge2}\mu_k|a_k/a_0|^2+O(\varepsilon^3)$. The terms $k>K_1$ are $O(e^{-K_1})$ for typical $x$ (Step 4 above). $\square$

**Lemma 5.3.** Let $x$ be typical and $\frac\eta2\le\eta'\le\eta$. (a) If $\gamma_0(x)$ exists and $|\gamma_0(x)|\le2\pi j+\eta'$, then $\mathcal Q(x)\le(1+\eta^{1/4})\eta'$. (b) If $\mathcal Q(x)\le(1-\eta^{1/4})\eta'$, then $\gamma_0(x)$ exists and $|\gamma_0(x)|\le2\pi j+\eta'$.

*Proof.* Since $\Lambda_k>0$, $\mathcal Q(x)\ge\frac{2\pi}j\sum_{2\le k\le K_1}k^2|d_k|^2$; so $|a_k/a_0|J_k(j)\le C\mathcal Q^{1/2}/k$, and with $J_k(r)\le CJ_k(j)$ for $r\le j+\frac1{K_1}$, $k\le K_1$, as in Step 4
$$\|P\|_{C^4(B(0,j+1/K_1))}\le K_1^C\mathcal Q(x)^{1/2}+e^{-K_1}\qquad(x\text{ typical}). \tag{5.4}$$
(a) By Lemmas 5.1 and 5.2, $\mathcal Q\le\eta'+C\eta^{1/2}\le2\eta^{1/2}$. Then (5.4) and Lemma 5.2 give $\mathcal Q\le\eta'+K_1^C\mathcal Q^{3/2}+Ce^{-K_1}$, and three iterations give $\mathcal Q\le2\eta^{0.7}$, $\mathcal Q\le(1+\eta^{0.04})\eta'$, $\mathcal Q\le(1+\eta^{1/4})\eta'$.
(b) By (5.4), $\|P\|_{C^4}\le\eta^{0.45}$. So $u_x/a_0>0$ on $B(0,j-\frac1{2K_1})$, because $J_0\ge\frac c{K_1}$ there, and the curve of Lemma 5.2 is a closed nodal curve that encloses $0$, with length $2\pi j+\mathcal Q+O(\eta^{1.35})\le2\pi j+\eta'$. It is $\gamma_0(x)$ by uniqueness (Lemma 4.1(a)). $\square$

---

## 6. The law of the modes, an exact identity, and the sign

*The comparison law.* For $t>0$ let $\mathfrak D^0_t(x)=\frac1{4\pi}(a_0^2-|a_2|^2)\mathbf 1\{\mathcal Q(x)\le t\}$. For $t\le2\eta$ and small $\eta$, $|a_2|^2\le t\mu_2^{-1}a_0^2\le\frac12a_0^2$ on $\{\mathcal Q\le t\}$, so $\mathfrak D^0_t\ge0$. Let $\langle\,\cdot\,\rangle_t$ be the expectation with respect to the probability measure with density $\mathfrak D^0_t/\mathsf E\mathfrak D^0_t$ with respect to $\mathsf P$. Write $R_k=|a_k|^2$, $n'=K_1-1$ (the number of $k$ with $2\le k\le K_1$), and $D_e=\sum(1-R_k)$ over even $k\in[2,K_1]$, $D_o=\sum(1-R_k)$ over odd $k\in[3,K_1]$, $D=D_e+D_o$. Under $\langle\cdot\rangle_t$: the modes $k>K_1$ are independent standard; the sign of $a_0$ and the phases of $a_2,\dots,a_{K_1}$ are independent, uniform, and independent of $(|a_0|,(R_k))$; and $(|a_0|,(R_k)_{2\le k\le K_1})$ has a density proportional to
$$(a_0^2-R_2)\,e^{-a_0^2/2-\sum R_k}\,\mathbf 1\Big\{\sum_{2\le k\le K_1}\mu_kR_k\le t\,a_0^2\Big\} .\tag{6.1}$$

**Lemma 6.1.** Let $\frac\eta4\le t\le2\eta$, $\eta$ small.
(a) *(scaling)* If $h$ is a polynomial in $a_0$ and the $R_k$, homogeneous of degree $q$ if $a_0$ has degree $1$ and each $R_k$ degree $2$, then $\langle h\,(a_0^2+2\sum R_k)\rangle_t=(2n'+3+q)\langle h\rangle_t$.
(b) For $3\le k\le K_1$ the conditional law of $R_k$ given $a_0$ and $(R_l)_{l\ne k}$ is the law of an exponential variable conditioned to be at most $M_k=\mu_k^{-1}(ta_0^2-\sum_{l\ne k}\mu_lR_l)$. For $k=2$ it is stochastically smaller than an exponential variable. So all moments of $R_k$ under $\langle\cdot\rangle_t$ are at most those of an exponential variable, and $\langle a_0^{2p}\rangle_t\le(CK_1)^p$ for $p\le10$.
(c) $\langle\mathbf 1\{\mathcal Q\ge(1-\varepsilon)t\}\rangle_t\le K_1\varepsilon$ for $0<\varepsilon\le1$, and $\mathsf E\mathfrak D^0_{t'}\le2\mathsf E\mathfrak D^0_t$ for $t\le t'\le(1+\frac1{4K_1})t$.
(d) $\mathsf E\mathfrak D^0_t\ge\exp(-CK^2\log K)$.

*Proof.* (a) Let $I(\lambda)=\int h\,(a_0^2-R_2)e^{-\lambda^2(a_0^2/2+\sum R_k)}\mathbf 1\{\dots\}\,da_0\,dR$. Substituting $a_0\to a_0/\lambda$, $R_k\to R_k/\lambda^2$, under which the indicator is invariant, $I(\lambda)=\lambda^{-(q+2+1+2n')}I(1)$. Differentiate at $\lambda=1$.
(b) is read off from (6.1); for $k=2$ the additional factor $a_0^2-R_2$ is decreasing in $R_2$. By (a) with $h=a_0^{2p-2}$, $\langle a_0^{2p}\rangle_t\le(2n'+1+2p)\langle a_0^{2p-2}\rangle_t$.
(c) The map $R\mapsto(1-\varepsilon)R$ (with $a_0$ fixed) maps $\{\sum\mu_kR_k\le ta_0^2\}$ onto $\{\sum\mu_kR_k\le(1-\varepsilon)ta_0^2\}$, with Jacobian $(1-\varepsilon)^{n'}$, and it does not decrease the density in (6.1). So the measure of $\{\mathcal Q\le(1-\varepsilon)t\}$ is at least $(1-\varepsilon)^{n'}\ge1-n'\varepsilon$ times that of $\{\mathcal Q\le t\}$. This gives both claims.
(d) The $R_k$ are independent exponential under $\mathsf P$. Let $\beta_k=\frac1{16(K+14)}$ for $k<K+14$ and $\beta_k=2^{-5-(k-K-14)}$ for $k\ge K+14$; then $\sum_{2\le k\le K_1}\beta_k\le\frac18$. On $\{1\le|a_0|\le2\}\cap\{\mu_kR_k\le\beta_k\eta,\ 2\le k\le K_1\}$ we have $\mathcal Q\le\frac\eta8\le t$ and $a_0^2-R_2\ge\frac12$. So $\mathsf E\mathfrak D_t^0\ge c\prod_{2\le k\le K_1}\big(1-\exp(-\beta_k\eta/\mu_k)\big)$. For $k\ge K+14$, by (5.1), $\beta_k\eta/\mu_k\ge2^{-5}K^{12}(K^2/4)^{k-K-14}\ge k$, and these factors have a product $\ge\frac12$. For $k<K+14$ each factor is at least $c\min\big(1,\frac{\eta}{K\mu_k}\big)\ge\exp(-CK\log K)$, since $\log\frac{\mu_k}\eta\le C\log\frac1\eta\le CK\log K$. $\square$

**Proposition 6.2 (comparison).** Let $\Phi=\frac13\mathbb E_\varphi:\!X_{\varphi,K_1}^4\!:$ (Proposition 4.4). For small $\eta$, $\nu_\eta(0)=\mathsf E\mathfrak D>0$, and
$$\frac{3b_\eta}{\nu_\eta(0)}\le\sup_{\eta/2\le t\le\eta}\langle\Phi\rangle_t+\eta^{1/20} .$$

*Proof.* $\chi_\eta(s)=\frac2\eta\int_{\eta/2}^\eta\mathbf 1\{s\le2\pi j+t\}dt$, so $\mathfrak D=\frac2\eta\int_{\eta/2}^\eta\mathfrak D_t\,dt$ with $\mathfrak D_t=\frac1{4\pi}(a_0^2-|a_2|^2)\mathbf 1\{\gamma_0\text{ exists},|\gamma_0|\le2\pi j+t\}$. Let $\varepsilon_1=\eta^{1/4}$. By Lemma 5.3, for typical $x$ the set in $\mathfrak D_t$ contains $\{\mathcal Q\le(1-\varepsilon_1)t\}$ and is contained in $\{\mathcal Q\le(1+\varepsilon_1)t\}$. So for $\Psi\in\{1,\Phi\}$ and $\frac\eta2\le t\le\eta$
$$\mathsf E|\mathfrak D_t-\mathfrak D^0_t||\Psi|\le\mathsf E\big[\mathfrak D^0_{(1+\varepsilon_1)t}\mathbf 1\{\mathcal Q\ge(1-\varepsilon_1)t\}|\Psi|\big]+\mathsf E\big[(a_0^2+|a_2|^2)|\Psi|\mathbf 1\{x\text{ not typical}\}\big].$$
$\Phi$ is a polynomial of degree $4$ in the modes $k\le K_1$ with $K_1^C$ bounded coefficients. By Lemma 6.1(b), (c) and the Cauchy–Schwarz inequality the first term is at most $K_1^C\varepsilon_1^{1/2}\,\mathsf E\mathfrak D^0_t$; the second one is at most $K_1^Ce^{-K_1/2}\le\eta\,\mathsf E\mathfrak D_t^0$ by Lemma 6.1(d), since $K_1=K^3$. So $\mathsf E\mathfrak D_t\ge\frac12\mathsf E\mathfrak D^0_t>0$ and $\mathsf E[\mathfrak D_t\Phi]=(\langle\Phi\rangle_t+O(\eta^{0.1}))\,\mathsf E\mathfrak D_t$. Integrating over $t$, $\mathsf E[\mathfrak D\Phi]\le(\sup_t\langle\Phi\rangle_t+C\eta^{0.1})\,\mathsf E\mathfrak D$. By Proposition 4.4, $\frac{3b_\eta}{\nu_\eta(0)}=\frac{L_\infty}{3\mathsf E\mathfrak D}$ and $|L_\infty-3\mathsf E[\mathfrak D\Phi]|\le C\eta^{-C}e^{-cK^3\log K}$, which is much smaller than $\eta\,\mathsf E\mathfrak D$ by Lemma 6.1(d). $\square$

**Proposition 6.3 (exact identity).** For $\frac\eta4\le t\le2\eta$,
$$\langle\Phi\rangle_t=\Big\langle-a_0^2D_e+D_e^2+D_o^2+D_o+\sum_{2\le k\le K_1}\big(\tfrac12-\tfrac34R_k^2\big)+\tfrac12\Big\rangle_t .$$

*Proof.* *Averaging over the phases.* Given $(|a_0|,(R_k))$, the variables $t_k=2\operatorname{Re}a_k$ are independent, with means $0$, second moments $2R_k$ and fourth moments $6R_k^2$. With $X=w_0a_0+\sum_{k\ge2}w_kt_k$ and $\mathsf A=w_0^2a_0^2+2\sum_{k\ge2}w_k^2R_k$ (sums up to $K_1$), the conditional means of $X^2$ and $X^4$ are $\mathsf A$ and $3\mathsf A^2-2w_0^4a_0^4-6\sum w_k^4R_k^2$, so that of $:\!X^4\!:$ is $3(\mathsf A-2Y)^2-2w_0^4a_0^4-6\sum_{k\ge2}w_k^4R_k^2$. As $w_k^2=\cos^2\varphi$ for even $k$ and $\sin^2\varphi$ for odd $k$, $\mathsf A-2Y=\cos^2\varphi\,\mathsf p-2\sin^2\varphi\,\mathsf q$ with $\mathsf p=a_0^2-1-2D_e$, $\mathsf q=1+D_o$. Averaging over $\varphi$ ($\mathbb E\cos^4\varphi=\mathbb E\sin^4\varphi=\frac38$, $\mathbb E\cos^2\varphi\sin^2\varphi=\frac18$),
$$\langle\Phi\rangle_t=\Big\langle\tfrac18(3\mathsf p^2-4\mathsf p\mathsf q+12\mathsf q^2)-\tfrac14a_0^4-\tfrac34\sum_{k\ge2}R_k^2\Big\rangle_t .\tag{6.2}$$
*Scaling identities.* Lemma 6.1(a) with $h=1$, $h=a_0^2$, $h=\sum R_k$, and $\sum R_k=n'-D$ give
$$\langle a_0^2\rangle=3+2\langle D\rangle,\qquad\langle a_0^4\rangle=5\langle a_0^2\rangle+2\langle a_0^2D\rangle,\qquad\langle a_0^2D\rangle=2\langle D^2\rangle+5\langle D\rangle-2n' .\tag{6.3}$$
Expanding (6.2) and using the second identity,
$$\langle\Phi\rangle=\big\langle-\tfrac58a_0^2-\tfrac54a_0^2D_e-\tfrac14a_0^2D_o+\tfrac32D_e^2+\tfrac32D_o^2+D_eD_o+\tfrac52D_e+\tfrac72D_o+\tfrac{19}8-\tfrac34\sum R_k^2\big\rangle .$$
Insert the first identity for $-\frac58a_0^2$, and write $-\frac54a_0^2D_e-\frac14a_0^2D_o=-a_0^2D_e-\frac14a_0^2D$ and use the third identity for $-\frac14a_0^2D$. The terms $D_eD_o$ and $D_e$ cancel, the constants give $\frac12+\frac{n'}2$, and the claim follows. $\square$

**Proposition 6.4 (sign).** There are absolute $K_0,C$ such that $\langle\Phi\rangle_t\le-\frac12K^2+CK$ for $\frac\eta2\le t\le\eta$, if $K=K(\eta)\ge K_0$.

*Proof.* Let $\mathsf C=\{2,\dots,K\}$, $\mathsf T=\{K+1,\dots,K+13\}$, $\mathsf F=\{K+14,\dots,K_1\}$, and let $N_e$, $N_o$ be the number of even and of odd $k\in\mathsf C$; $N_e+N_o=K-1$ and $N_o\le N_e$. Write $D_e=N_e-\epsilon_e+\tau_e+f_e$ with $\epsilon_e=\sum_{\mathsf C,\,\mathrm{even}}R_k$, $\tau_e=\sum_{\mathsf T,\,\mathrm{even}}(1-R_k)$, $f_e=\sum_{\mathsf F,\,\mathrm{even}}(1-R_k)$, and in the same way $D_o=N_o-\epsilon_o+\tau_o+f_o$. $\langle\cdot\rangle=\langle\cdot\rangle_t$.
*(1) $\mathsf C$.* On $\{\mathcal Q\le t\}$, $R_k\le ta_0^2/\mu_k\le K^{-12}a_0^2$ for $k\in\mathsf C$ by (5.1).
*(2) $\mathsf T$.* $|\mathsf T|=13$, and by Lemma 6.1(b) the moments of $R_k$ are bounded.
*(3) $\mathsf F$.* For $k\in\mathsf F$, given the other variables, $R_k$ is an exponential variable conditioned to be at most $M_k$; so with $\mathsf g(M)=\min(1,(1+M^2)e^{-M})$ the conditional means of $1-R_k$, $(1-R_k)^2-1$ and $R_k^2-2$ are at most $C\mathsf g(M_k)$ in modulus. With $i=k-K-14\ge0$: $M_k\ge a_0^2(t-\mathcal Q)/\mu_k\ge a_0^2\frac{t-\mathcal Q}\eta K^{12}(K^2/2)^i$ by (5.1). So $M_k\ge K$ if $a_0^2\ge1$ and $\mathcal Q\le(1-K^{-10-i})t$, and by Lemma 6.1(c)
$$\langle\mathsf g(M_k)\rangle\le K_1K^{-10-i}+\mathsf P_t\{a_0^2<1\}+CK^2e^{-K}\le K^{-6-i}+C4^{-K}+CK^2e^{-K}.$$
Here $\mathsf P_t\{a_0^2<1\}\le C4^{-K}$ was used. To see this, let $p(a)=\int(1-R_2/a^2)e^{-\sum R_k}\mathbf 1\{\sum\mu_kR_k\le ta^2\}dR$. $p$ is increasing. In $p(2a)$ restrict the integration to $\{\sum\mu_kR_k\le4ta^2\}$ and substitute $R_k\to4R_k$ for $k\in\mathsf C$ only; with (1), for $a\le1$ we get $p(2a)\ge\frac14\,4^{K-1}p(a)$. As the density of $|a_0|$ is proportional to $a^2p(a)e^{-a^2/2}$, $\mathsf P_t\{|a_0|\le1\}\le C\,p(1)/p(2)$.
So $\sum_{k\in\mathsf F}\langle\mathsf g(M_k)\rangle^{1/2}\le CK^{-3}$ (note $|\mathsf F|\le K^3$).
*(4) Moments of $a_0$.* By (6.3) and (1)–(3), $\langle a_0^2\rangle=3+2\langle D\rangle=2(K-1)+O(1)$. Since $1-R_k\le1$, (6.3) gives $\langle a_0^4\rangle\le(2K+C)\langle a_0^2\rangle+2\langle a_0^2(f_e+f_o)\rangle$, and $|\langle a_0^2(1-R_k)\rangle|\le C\langle a_0^4\rangle^{1/2}\langle\mathsf g(M_k)\rangle^{1/2}$ for $k\in\mathsf F$. So $\langle a_0^4\rangle\le CK^2$.
*(5) The terms.* With (1)–(4) and the Cauchy–Schwarz inequality,
$$\langle a_0^2D_e\rangle=N_e\langle a_0^2\rangle+O(K)=2N_e(N_e+N_o)+O(K).$$
In $\langle D_e^2\rangle$ the products of $f_e$ with $N_e-\epsilon_e+\tau_e$ and the products $\langle(1-R_k)(1-R_l)\rangle$, $k\ne l\in\mathsf F$, are bounded by $CK\langle\mathsf g(M_k)\rangle^{1/2}$ and $C\langle\mathsf g(M_k)\rangle^{1/2}$ (condition on all variables except $R_k$), so their sums are $O(1)$. Hence
$$\langle D_e^2\rangle=N_e^2+|\mathsf F_e|+O(K),\quad\langle D_o^2\rangle=N_o^2+|\mathsf F_o|+O(K),\quad\langle D_o\rangle=O(K),\quad\sum_{2\le k\le K_1}\big\langle\tfrac12-\tfrac34R_k^2\big\rangle=-|\mathsf F|+O(K),$$
where $\mathsf F_e,\mathsf F_o$ are the even and the odd elements of $\mathsf F$ (for the last formula: $\frac12-\frac34\cdot2=-1$ for $k\in\mathsf F$, up to $C\langle\mathsf g(M_k)\rangle$). The contributions of $\mathsf F$ cancel. By Proposition 6.3
$$\langle\Phi\rangle_t=-2N_e(N_e+N_o)+N_e^2+N_o^2+O(K)=-(N_e+N_o)^2+2N_o^2+O(K)\le-\tfrac12(K-1)^2+O(K).\qquad\square$$

---

## 7. Proof of Theorem 1

By Propositions 6.2 and 6.4, $\frac{3b_\eta}{\nu_\eta(0)}\le-\frac12K(\eta)^2+CK(\eta)+1$ for all small $\eta$. The right side is at most $-\frac14K(\eta)^2<0$ if $\eta\le\eta_0$, with an absolute $\eta_0$, because $K(\eta)\to\infty$ as $\eta\downarrow0$. As $\nu_\eta(0)>0$, $b_\eta<0$, and with $K(\eta)=(\frac12+o(1))\frac{\log(1/\eta)}{\log\log(1/\eta)}$ this is (a). Statements (b) and (c) are Proposition 3.1 for $\chi=\chi_\eta$, since $b_\eta\ne0$. For the remark after Theorem 1 write $\chi$ as a mixture of the indicators $\mathbf 1\{s\le2\pi j+t\}$, $t\in[\frac\eta2,\eta]$, as in the proof of Proposition 6.2; the constant $C_\eta$ in Lemma 4.3 and Proposition 4.4 is then at most $C\eta^{-C(1+p)}$. $\square$

---

## 8. Remarks and numerics (not part of the claims)

**8.1. Numerics for the length [numerical].** A Markov chain on the conditional law of the modes $a_0,a_2,\dots,a_{10}$ given a loop around $0$ of length at most $2\pi j+\eta$ (sharp cut-off; the loop is found with Newton's method from the full function, without the quadratic approximation; `code_A/threshold_length_mcmc.py`, output `code_A/mcmc_length.txt`) gives:

| $\eta$ | $3b/\nu(0)$, directly from $:\!X^4\!:$ | same, from the identity of Proposition 6.3 | second-order coefficient (must be $0$) |
|---|---|---|---|
| $0.3$ | $-5.96\pm0.45$ | $-5.94\pm0.08$ | $0.008\pm0.051$ |
| $0.1$ | $-8.49\pm0.41$ | $-7.92\pm0.09$ | $0.020\pm0.048$ |
| $0.03$ | $-9.28\pm0.41$ | $-9.56\pm0.10$ | $0.038\pm0.042$ |
| $0.01$ | $-11.25\pm0.35$ | $-11.11\pm0.10$ | $-0.027\pm0.040$ |
| $0.003$ | $-13.23\pm0.36$ | $-13.67\pm0.11$ | $-0.049\pm0.042$ |

(The identity uses that the phases of the modes are independent, which is exact only for the quadratic form $\mathcal Q$.) So $b<0$ already at $\eta=0.3$, far outside the asymptotic regime. One should expect $b<0$ for all length cut-offs.

**8.2. Diameter instead of length [numerical].** For the components of diameter at most $2j+\eta$ the same chain (`code_A/threshold_sign_mcmc.py`, output `code_A/mcmc_threshold.txt`) gives $3b/\nu(0)=-7.2\pm0.5$, $-10.1\pm0.4$, $-12.4\pm0.5$, $-18.3\pm0.4$, $-20.9\pm0.4$ for $\eta=0.3$, $0.1$, $0.03$, $0.01$, $0.003$. The diameter excess is $2\max_\theta\delta_{\mathrm{even}}(\theta)$ plus a quadratic form in the odd modes: the condition is linear and one-sided in the even modes, the conditional law is not a Gaussian law on an ellipsoid, and the phases are not independent. The proof above then needs a control of the one or two even modes at the threshold which we do not have. So for the diameter, as in [S], $b_\rho\ne0$ remains unproved also for $\rho$ close to $2j$.

**8.3. All components.** Nothing follows for $N(f_n)$, the number of all components: the constants depend on $\eta$, and components of length just above the minimum are a small fraction. The result shows that at least a part of the count has variance of order $n^2\log n$, so the Bogomolny–Schmit form $\operatorname{Var}N(f_n)\sim bn^2$ can hold for the whole count only if this part is compensated by the longer components at the level of the fourth chaos.

## 9. Match with the sheet, literature, novelty

*N088* asks for $\operatorname{Var}N(f_n)\sim bn^2$ and for the asymptotic normality of the number of all nodal components. The verified local version (`targets/nodal-small-components-clt`) treats components of bounded diameter: variance $576b_\rho^2n^2\log n+O(n^2)$, and a central limit theorem if $b_\rho\ne0$, where $b_\rho\neq0$ is open. Theorem 1 here gives the first unconditional statement of this kind: for the components of length at most $2\pi j+\eta$ (with a continuous cut-off), $\eta$ small, the variance has the exact order $n^2\log n$ and the fluctuations are Gaussian. The original question remains open.

*Known.* D. Beliaev, I. Wigman (*Volume distribution of nodal domains of random band-limited functions*, Probab. Theory Related Fields 172 (2018) 453–492): the counts of nodal domains by area, and of nodal components by length, have deterministic limit laws (law of large numbers), and the law of the areas of the random plane wave starts at $\pi j^2$. Variance and central limit theorem for the nodal length and for critical points are known (see the literature section of `targets/nodal-small-components-clt/constructor_A.md`). F. Nazarov, M. Sodin (J. Math. Phys. 61 (2020) 123302): $\operatorname{Var}N(f_n)\ge n^\sigma$ for some $\sigma>0$. We found no result on the variance or on the distribution of the number of nodal components in a size window, and no central limit theorem for any count of nodal components of random spherical harmonics or of the random plane wave (three web searches on 22 December 2026, 03:40 PT, and the searches recorded in `targets/nodal-small-components-clt`). Tools with classical proofs: Faber–Krahn, isoperimetric and Bonnesen-type inequalities (Osserman 1979), Kac–Rice, Poincaré–Hopf. *New as far as we can tell:* Theorem 1; the formula for the fourth-order response of a count of nodal components through critical points (Proposition 4.4); the description of components close to the minimal length by a quadratic form in the Fourier–Bessel modes, with the positivity argument (5.3) for all modes at once; the exact identity of Proposition 6.3.

## 10. Steps an auditor should attack hardest

1. Lemma 4.2: the index formula (which point is counted, orientation of $\nabla G$ on $\gamma$), and the Kac–Rice formula with a mark that depends on the whole field.
2. Proposition 4.4: the vanishing of the coefficient of $T^2$ through the scaling identity for the truncated functional $\mathfrak D^{(m')}$, and the interchange $m\to\infty$, $T\to0$.
3. Lemma 5.1, Step 3: the bound $|\sigma_k|J_k(r)\le2J_0(r)$ for all $k$ at once, and Step 4, where typicality excludes a second critical point inside the component.
4. Lemma 5.2: the second-order expansion of the length, in particular that there is no linear term and that $\mu_1=0$.
5. Proposition 6.2: the comparison of the true conditional law with the ellipsoid law, with errors measured relative to $\mathsf E\mathfrak D$, which is as small as $e^{-CK^2\log K}$; this is why $K_1=K^3$.
6. Proposition 6.3 is pure algebra; it can be checked in the case where $|\mathsf C|$ modes are $0$ and the others standard.
7. Proposition 6.4 (3): the free modes and the bound for $\mathsf P_t\{a_0^2<1\}$.

## 11. Proposed text for the sheet N088

```latex
\begin{quote}
\textbf{Partial result (the shortest components): unconditional.} Let $j$ be the first zero of $J_0$. For $\eta>0$ let
$N_\eta(f_n)$ be the number of nodal components of $f_n$ of length at most $(2\pi j+\eta/2)/\sqrt{n(n+1)}$, with a
continuous cut-off that is $0$ from length $(2\pi j+\eta)/\sqrt{n(n+1)}$ on. There is $\eta_0>0$ such that for
$0<\eta\le\eta_0$
\[
\operatorname{Var}N_\eta(f_n)=576\,b_\eta^2\,n^2\log n+O_\eta(n^2),\qquad b_\eta<0,
\]
and $(N_\eta(f_n)-\mathbb EN_\eta(f_n))/\sqrt{\operatorname{Var}N_\eta(f_n)}$ converges to a standard normal
variable. ($2\pi j/\sqrt{n(n+1)}$ is asymptotically the minimal length of a nodal component.)
\end{quote}
\noindent\emph{Mechanism.} The constant $b_\eta$ is the fourth-order response of the density of short components
to a small plane wave. Counting components through the critical points inside them (with the index, by
Poincar\'e--Hopf) expresses it through the Fourier--Bessel modes $a_k$ of the field at a critical point. By the
Faber--Krahn and Bonnesen inequalities a component of length at most $2\pi j+\eta$ is nearly a circle, and its
length is $2\pi j+\sum_{k\ge2}\mu_k|a_k/a_0|^2$ up to a small error, with $\mu_k>0$. So given such a component the
modes $2\le k\le K\sim\log(1/\eta)/(2\log\log(1/\eta))$ are pinned near $0$ and the others are free; an exact
scaling identity gives $3b_\eta/\nu_\eta(0)=-\tfrac12K^2+O(K)$. \emph{Open:} the sign of $b$ for all size
cut-offs (simulations: negative), and the number of all components.
```

---

## 12. Errata after the audit (22 December 2026)

*Status now:* Theorem 1 passed the hostile audit (`audit_hostile_A.md`) and the blind reconstruction (`blind_reconstruction_A.md`, level 1); see `AUDIT.md`. The text above is unchanged. No argument has to be changed. The following points correct wording, constants and statements about earlier work.

1. **Earlier work (Section 1, "Not claimed"; 8.2, last sentence; Section 9).** For the components selected by their *diameter* the sign is known near the threshold: Proposition N in `targets/nodal-small-components-clt/AUDIT.md`, recorded at 03:02 PT ($b_\rho<0$ for $2j<\rho<2j+\delta$, and $b_\rho=-(\frac7{48}+o(1))K^2\nu_\rho(0)$ with $K=\frac{\log(1/D)}{\log\log(1/D)}$, $D=\rho-2j\downarrow0$). So "for the diameter $b_\rho\ne0$ remains unproved also for $\rho$ close to $2j$" (8.2) and "the first unconditional statement of this kind" (Section 9) are outdated. Theorem 1 is the analogue for the length.
2. **Theorem 1(a), two-sided form.** Propositions 6.2 and 6.4 are two-sided (with $\inf_t$ in place of $\sup_t$ for the lower bound). So $\frac{3b_\eta}{\nu_\eta(0)}=-\frac12K(\eta)^2+O(K(\eta))$ and
$$b_\eta=-\Big(\frac1{24}+o(1)\Big)\Big(\frac{\log(1/\eta)}{\log\log(1/\eta)}\Big)^2\nu_\eta(0)\qquad(\eta\downarrow0).$$
The reconstruction proves the same asymptotics independently (its (10.3): $b_\eta=-(\frac16+o(1))K(\eta)^2\nu_\eta(0)$ with $K(\eta)=(\frac12+o(1))\frac{\log(1/\eta)}{\log\log(1/\eta)}$).
3. **Theorem 1(b), the word "Hence".** From $\mathbb ER_n^2\le C_\eta n^2$ alone one gets the variance only up to $O_\eta(n^2\sqrt{\log n})$. The error $O_\eta(n^2)$ is part of Proposition 3.1: in [S, Theorem 1(c)] it is proved from the chaos expansion ($\operatorname{Var}N=\|J_4N\|^2+\sum_{q\ge6}\|J_qN\|^2$). A direct proof of $\mathbb E[h_nR_n]=O_\eta(n^2)$ is in Section 5.6 of the reconstruction.
4. **Range of $\eta$.** Existence of $b_\eta$, statement (b), and statement (c) under the condition $b_\eta\ne0$ hold for every $\eta>0$ (Proposition 3.1; reconstruction, Sections 4–6). Only the sign needs small $\eta$.
5. **Proposition 4.4.** $:\!X_{\varphi,m}^q\!:$ is not the Wick power with respect to $\mathsf P$, because $2Y_{\varphi,m}=\operatorname{Var}X_{\varphi,m}+2w_1^2$. With the Wick powers $W_q$ of $X_{\varphi,m}$ one has $\sum_q\frac{T^q}{q!}:\!X^q\!:\,=e^{-T^2w_1^2}\sum_q\frac{T^q}{q!}W_q$; for example $:\!X^4\!:\,=W_4-12w_1^2W_2+12w_1^4$. So $\|:\!X^q\!:\|_2=\sqrt{q!}(2Y)^{q/2}$ has to be replaced by an upper bound with a constant $C^q$. The estimate for $q\ge6$ and the orthogonality arguments for $q=2,4$ are not affected.
6. **Lemma 4.3.** The probability of the failure of (3) is at most $C\delta^{1/5}r_0^{-C}\le\delta^{1/6}$ (not $\delta^{1/5}$). The uniqueness of the curve is used at the level $\eta+C\delta^{0.4}$; so $\eta_1$ has to be slightly smaller than the constant of Lemma 4.1.
7. **Lemma 5.3(a).** The first bound is $\mathcal Q\le C\eta^{1/2}$ (not $2\eta^{1/2}$).
8. **Proposition 6.2.** In the last part read $\mathsf E[\mathfrak D_t\Phi]=(\langle\Phi\rangle_t+O(K_1^C\eta^{0.1}))\,\mathsf E\mathfrak D_t$; the final error $\eta^{1/20}$ is right.
9. **Section 11.** The proposed text is replaced by the text on the sheet N088 (Proposition 2 there).
