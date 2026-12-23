Curated by Paata Ivanisvili

# The constant $b_\rho$ is negative for $\rho$ slightly larger than $2j$: exact order $n^2\log n$ and a central limit theorem for the number of the smallest nodal components (N088, local part)

Constructor A, eighth file. Written 22 December 2026, 02:10–03:06 PT. It answers, for $\rho$ near $2j$, the question left open on sheet N088 ("whether $b_\rho\ne0$"). **Used:** the verified theorem of `targets/nodal-small-components-clt/constructor_A.md` (called [T] below), in particular the series for $b_\rho$ and its bound (6.1). The idea that the limit $\rho\downarrow2j$ decides the sign, and the formula $\frac{2p^2-4p+1}{32}K^2$, are the "lead" of auditor C at the end of Section 3 of `audit_hostile_C.md`; the proof is new.

**Status: PROVED, given [T] (audit and blind reconstruction pending).** $b_\rho<0$ for $2j<\rho<\rho_1$ with some $\rho_1>2j$. So for these $\rho$ the number $N_\rho(f_n)$ of nodal components of diameter $\le\rho/n$ has variance $\sim576\,b_\rho^2n^2\log n$, and it is asymptotically normal.
**Not claimed:** $b_\rho\ne0$ for other $\rho$; a value of $\rho_1$; anything about all components.

---

## 1. Claims

$j=2.404\ldots$ is the first zero of $J_0$, $g$ the random plane wave with covariance $J_0(|x-y|)$, $\nu_\rho(T)$ the mean number per unit area of the components of diameter $\le\rho$ of $\{g(y)+T\cos(y_1+\varphi)=0\}$, $\varphi$ uniform and independent of $g$, and $b_\rho=\frac83\lim_{T\to0}T^{-4}(\nu_\rho(T)-\nu_\rho(0))$, as on sheet N088.

> **Theorem J.** As $\rho\downarrow2j$, with $\varepsilon=\rho-2j$,
> $$b_\rho=-\Big(\frac7{48}+o(1)\Big)\Big(\frac{\log(1/\varepsilon)}{\log\log(1/\varepsilon)}\Big)^2\nu_\rho(0).$$
> In particular there is $\rho_1>2j$ with $b_\rho<0$ for $2j<\rho<\rho_1$.

> **Corollary.** Let $2j<\rho<\rho_1$. Then $\operatorname{Var}N_\rho(f_n)/(n^2\log n)\to576\,b_\rho^2>0$, and $(N_\rho(f_n)-\mathbb EN_\rho(f_n))/\sqrt{\operatorname{Var}N_\rho(f_n)}$ converges in law to $N(0,1)$. For the random plane wave $\operatorname{Var}N_\rho(R;g)/(R^2\log R)\to72\,b_\rho^2>0$.

*Proof of the Corollary.* Theorem 1 of [T]; for the plane wave Proposition M(d) of `audit_hostile_C.md` with $b_4=24b_\rho$. $\square$

*Idea.* By the Faber–Krahn and the isodiametric inequality a component of diameter $\le2j+\varepsilon$ is nearly a circle of radius $j$. Expand the field in Fourier–Bessel modes $\zeta_i$ about the critical point inside. The even modes change the diameter to first order, the odd ones to second order. So the component has diameter $\le2j+\varepsilon$ if the even modes $k$ with $J_k(j)\gtrsim\varepsilon$ and the odd ones with $J_k(j)\gtrsim\sqrt\varepsilon$ are small ("confined"); their number $K$ tends to infinity, and about two thirds of them are even. The other modes are almost free. Since the condition is invariant under multiplication of the field by constants, $\zeta_0^2\approx K$. The coefficient of $T^4$ is the mean of a Wick polynomial of degree $4$ of $X=\langle g,\cos(y_1+\varphi)\rangle$. The free modes do not contribute, and the confined ones enter only through their number. This gives a negative multiple of $K^2\nu_\rho(0)$.

---

## 2. Notation

$\varepsilon=\rho-2j\in(0,\varepsilon_0]$ is assumed to be small, $L=\log\frac1\varepsilon$. $C,c$ are absolute positive constants that may change from line to line. $o(1)$ is for $\varepsilon\to0$.

*Modes.* $(r,\theta)$ are polar coordinates in $\mathbb R^2$, $e_0=J_0(r)$, $e_{k,c}=\sqrt2J_k(r)\cos k\theta$, $e_{k,s}=\sqrt2J_k(r)\sin k\theta$ $(k\ge1)$. This is an orthonormal basis of the real Hilbert space $\mathcal H$ with reproducing kernel $J_0(|x-y|)$. For an index $i$ let $|i|=k$ be its frequency. $g=\sum_i\zeta_ie_i$ with independent $\zeta_i\sim N(0,1)$, and $\nabla g(0)=(\zeta_{1,c},\zeta_{1,s})/\sqrt2$. Let $\mathbb I$ be the set of the indices with $|i|\ne1$, and $\mathbb P',\mathbb E'$ the law of $\zeta=(\zeta_i)_{i\in\mathbb I}$, independent and $N(0,1)$. Then $f_\zeta=\sum_{i\in\mathbb I}\zeta_ie_i$ has the law of $g$ under the condition $\nabla g(0)=0$. Let
$$D(\zeta)=|\det\nabla^2f_\zeta(0)|=\big|\tfrac14\zeta_0^2-\tfrac18(\zeta_{2,c}^2+\zeta_{2,s}^2)\big| .$$
A real solution of $\Delta u=-u$ on $\mathbb R^2$ is called a *solution*; the components of $\{u\ne0\}$ are its *nodal domains*; a *closed nodal curve* is a component of $\{u=0\}$ that is a smooth Jordan curve with $\nabla u\ne0$ on it.

For $\rho>2j$ let $\mathcal M_\rho$ be the set of the solutions $u$ with $\nabla u(0)=0$, $u(0)\neq0$, such that the nodal domain $\Omega\ni0$ of $u$ satisfies $\operatorname{diam}\Omega\le\rho$ and $|u(0)|\ge0.9\sup_\Omega|u|$; and $M=\{\zeta:f_\zeta\in\mathcal M_\rho\}$, $\rho=2j+\varepsilon$. $M$ is invariant under $\zeta\mapsto s\zeta$, $s\ne0$. Let $\mathcal N=\mathbb E'[D\mathbf 1_M]$.

$H_4(X;V)=X^4-6VX^2+3V^2$, $H_l(\cdot\,;V)$ similarly for $l\le3$: the Hermite polynomials for the variance $V$. For $V,V'\ge0$: $H_4(X+X';V+V')=\sum_{l=0}^4\binom4lH_{4-l}(X;V)H_l(X';V')$.

---

## 3. Small nodal domains are nearly round

**Lemma 3.1.** Let $\varepsilon$ be small, $u$ a solution, $\Omega$ a nodal domain of $u$ with $\operatorname{diam}\Omega\le2j+\varepsilon$, $u>0$ in $\Omega$, and $o\in\mathbb R^2$.
(a) $\mathbb R^2\setminus\Omega$ is connected. If $0$ is a regular value of $u$, then $\Omega\mapsto\partial\Omega$ is a bijection of the set of these nodal domains (of both signs) onto the set of the closed nodal curves of diameter $\le2j+\varepsilon$, and $\operatorname{diam}\partial\Omega=\operatorname{diam}\Omega$.
(b) Let $S(\omega)=\sup_{x\in\Omega}(x-o)\cdot\hat\omega$, $\hat\omega=(\cos\omega,\sin\omega)$, have the Fourier series $a_0+\sum_{k\ge1}|S_k|\cos(k\omega-\alpha_k)$. Then $j\le a_0\le j+\frac\varepsilon2$ and $\sum_{k\ge2}(k^2-1)|S_k|^2\le6\varepsilon$. With $z_0=o+|S_1|(\cos\alpha_1,\sin\alpha_1)$ we have $\Omega\subset B(z_0,j+3\sqrt\varepsilon)$.
(c) Let $\varepsilon^{1/20}\le\beta\le\frac1{10}$. Then $B(z_0,(1-\beta)j)\subset\Omega$, and there is $a>0$, independent of $\beta$, with $\|\frac ua-J_0(|\cdot-z_0|)\|_{C^2(B(z_0,(1-2\beta)j))}\le C\beta^{-4}\varepsilon^{1/4}$.
(d) $u$ has exactly one critical point $p\in\Omega$ with $u(p)\ge0.9\sup_\Omega u$. It satisfies $|p-z_0|\le C\varepsilon^{1/4}$.

*Proof.* (a) The first Dirichlet eigenvalue of a bounded nodal domain is $1$, so its area is at least $\pi j^2$ (Faber–Krahn). A set of diameter $\le2j+\varepsilon$ and its convex hull have an area of at most $\pi(j+\frac\varepsilon2)^2<2\pi j^2$ (isodiametric inequality). So such a convex hull contains at most one nodal domain. Suppose that $\mathbb R^2\setminus\Omega$ has a bounded component $Z$. The bounded components of $\mathbb R^2\setminus\Omega$ lie in the convex hull of $\Omega$ and contain no nodal domain; so $u=0$ on them, and $u\ge0$ in a neighbourhood of $Z$. At a point of $Z$ the function $u$ has the local minimum $0$, and $-\Delta u=u\ge0$ there; by the strong minimum principle $u\equiv0$, a contradiction. If $0$ is a regular value, $\partial\Omega$ consists of closed nodal curves, and there is only one, since the complement is connected. Conversely, let $\gamma$ be a closed nodal curve with $\operatorname{diam}\gamma\le2j+\varepsilon$. Its interior contains exactly one nodal domain, and by the same argument with the minimum principle it has no other points.

(b) $S(\omega)+S(\omega+\pi)$ is the width of $\Omega$ in the direction $\hat\omega$, at most $2j+\varepsilon$; the mean value is $2a_0$. $S$ is the support function of the convex hull $\widehat\Omega$, so $|\widehat\Omega|=\frac12\int_0^{2\pi}(S^2-S'^2)d\omega=\pi a_0^2-\frac\pi2\sum_{k\ge2}(k^2-1)|S_k|^2$, and $|\widehat\Omega|\ge|\Omega|\ge\pi j^2$. So $a_0\ge j$ and $\sum(k^2-1)|S_k|^2\le2(a_0^2-j^2)\le6\varepsilon$. By the Cauchy–Schwarz inequality and $\sum_{k\ge2}(k^2-1)^{-1}=\frac34$, $\sum_{k\ge2}|S_k|\le(6\varepsilon\cdot\frac34)^{1/2}\le2.2\sqrt\varepsilon$; so the support function of $\Omega$ with respect to $z_0$ is at most $j+\frac\varepsilon2+2.2\sqrt\varepsilon$.

(c) Let $U=u$ in $\Omega$ and $U=0$ elsewhere, $B'=B(z_0,R')$, $R'=j+3\sqrt\varepsilon$. Then $U\in H_0^1(B')$, $\int|\nabla U|^2=\int U^2$, $-\Delta U\le U$ on $\mathbb R^2$. The eigenvalues of $B'$ are $\lambda_1=(j/R')^2\ge1-3\sqrt\varepsilon$ and $\lambda_2>2$. Let $v=J_0(j|\cdot-z_0|/R')$ on $B'$, the first eigenfunction, and $U=av+W$ with $W\perp v$. Since $\int W^2\le\frac12\int|\nabla W|^2$, $0=\int|\nabla U|^2-\int U^2\ge-3\sqrt\varepsilon\,a^2\!\int v^2+\frac12\int|\nabla W|^2$. So $\|W\|_{H^1}\le C\varepsilon^{1/4}|a|$; $a\ne0$, and $a>0$ because $U\ge0$. We may assume $a=1$.
Suppose there is $x_0\in B(z_0,(1-\beta)j)\setminus\Omega$. The connected set $\mathbb R^2\setminus\Omega$ contains $x_0$ and $\mathbb R^2\setminus B'$; so for $0<s<\frac{\beta j}2$ there is a point of $\partial B(x_0,s)$ with $U=0$ and $W=-v\le-c\beta$. The set of those $s\in(\frac{\beta j}4,\frac{\beta j}2)$ for which $W\le-\frac{c\beta}2$ on the whole circle has a measure of at most $C\beta^{-3}\int W^2\le C\beta^{-3}\varepsilon^{1/2}<\frac{\beta j}8$. For the other $s$, $\oint_{\partial B(x_0,s)}|\nabla W|\ge c\beta$, so $\oint|\nabla W|^2\ge c\beta$. Hence $\int|\nabla W|^2\ge c\beta^2$, which contradicts $\int|\nabla W|^2\le C\varepsilon^{1/2}$. So the inclusion holds. In $B(z_0,(1-\beta)j)$ we have $\Delta W=-W-(1-\lambda_1)v$, and interior estimates give $\|W\|_{C^2(B(z_0,(1-2\beta)j))}\le C\beta^{-4}\varepsilon^{1/4}$; $v$ differs from $J_0(|\cdot-z_0|)$ by $O(\sqrt\varepsilon)$ in $C^2$.

(d) Let $a=1$. As $-\Delta U\le U$, $U\ge0$, we have $U(x)\le J_0(s)^{-1}\frac1{\pi s^2}\int_{B(x,s)}U$ for $0<s<j$. With $s=\frac1{10}$ and $|x-z_0|\ge\frac j2$: $U(x)\le J_0(0.1)^{-1}\big(J_0(\tfrac j2-0.1)+C\varepsilon^{1/4}\big)<0.8<0.9\,u(z_0)$, since $J_0(1.10)<0.72$. In $B(z_0,\frac j2)$, $u$ is $C\varepsilon^{1/4}$-close in $C^2$ to $J_0(|\cdot-z_0|)$, which is strictly concave there ($J_0''<0$ and $J_0'(r)/r<0$ on $[0,\frac j2]$). So $u$ has exactly one critical point $p$ there, $|p-z_0|\le C\varepsilon^{1/4}$, and $u(p)\ge0.9\sup_\Omega u$. $\square$

---

## 4. A formula for $b_\rho$ with the critical point as the centre

For $\varphi\in[0,2\pi]$ let $w^\varphi(y)=\cos(y_1+\varphi)=\sum_iw_i^\varphi e_i$. By the Jacobi–Anger formula
$$w_0^\varphi=\cos\varphi,\qquad w^\varphi_{k,s}=0,\qquad w^\varphi_{k,c}=\sqrt2\operatorname{Re}(i^ke^{i\varphi})=\begin{cases}\pm\sqrt2\cos\varphi&k\text{ even}\\ \pm\sqrt2\sin\varphi&k\text{ odd}\end{cases}\qquad(k\ge1).\tag{4.1}$$
For $m\ge1$ let $w^\varphi_{\le m}$ be the sum over $|i|\le m$. For $p\in\mathbb R^2$ let $W^{p,\varphi}=(W_i^{p,\varphi})_i$ be the coefficients of $w^\varphi_{\le m}(\cdot+p)$ in the basis $(e_i)$, $X^{p,\varphi}=\sum_{i\in\mathbb I}W_i^{p,\varphi}\zeta_i$ and $V=\sum_i(W^{p,\varphi}_i)^2=\|w^\varphi_{\le m}\|^2\le2m+1$ (translations are unitary in $\mathcal H$). For a closed curve $\gamma$ let $w_\gamma(x)=(1-d(x,\gamma))_+/\int(1-d(z,\gamma))_+dz$. $\mathbb E_\varphi$ is the mean over $\varphi$.

**Lemma 4.1.** Let $\varepsilon$ be small, $\rho=2j+\varepsilon$. Then $\nu_\rho(0)=\frac1\pi\mathcal N$, and for all $m\ge1$
$$b_\rho=\frac1{9\pi}\int_{|p|\le5}\mathbb E_\varphi\mathbb E'\big[D(\zeta)\mathbf 1_M(\zeta)\,w_{\partial\Omega_\zeta}(-p)\,H_4(X^{p,\varphi};V)\big]dp+O(2^{-m/20}),\tag{4.2}$$
where $\Omega_\zeta\ni0$ is the nodal domain of $f_\zeta$. For $|p|\le5$ and large $m$: $|W_i^{p,\varphi}-w_i^{\varphi+p_1}|\le e^{-m}$ if $|i|\le\frac m2$, $|W_i^{p,\varphi}|\le C$ for all $i$, and $|W_i^{p,\varphi}|\le e^{-|i|}$ if $|i|\ge2m$.

*Proof.* Let $\psi=\sum_\gamma w_\gamma(0)$ be the sum over the closed nodal curves of $g$ of diameter $\le\rho$, as in [T], and $Y=\sum_{|i|\le m}w_i^\varphi\zeta_i=\langle g,w^\varphi_{\le m}\rangle$. In the proof of Lemma 6.2 of [T] it is shown that
$$\mathbb E_\varphi\mathbb E[\psi H_4(Y;V)]=\frac6{16}\sum_{k\in\mathbb Z^4,|k|_\infty\le m}A_k\,i^{k_1+k_2-k_3-k_4},\qquad b_\rho=\frac1{24}\sum_{k\in\mathbb Z^4}A_k\,i^{k_1+k_2-k_3-k_4},$$
and $|A_k|\le C2^{-|k|_\infty/10}$ by (6.1) there; the constant is bounded for $\rho\in(2j,2j+1]$ ([T], later additions, item 4). So $\mathbb E_\varphi\mathbb E[\psi H_4(Y;V)]=9b_\rho+O(2^{-m/20})$.
Almost surely $0$ is a regular value of $g$. By Lemma 3.1(a),(d) the closed nodal curves of diameter $\le\rho$ correspond to the critical points $p$ of $g$ with $g(\cdot+p)\in\mathcal M_\rho$. By the Kac–Rice formula with marks (Azaïs–Wschebor, *Level Sets and Extrema of Random Processes and Fields*, Theorem 6.4), since $\nabla g(p)$ has the density $\frac1\pi$ at $0$,
$$\mathbb E[\psi H_4(Y;V)]=\frac1\pi\int\mathbb E\big[|\det\nabla^2g(p)|\mathbf 1\{g(\cdot+p)\in\mathcal M_\rho\}w_{\gamma_p}(0)H_4(Y;V)\,\big|\,\nabla g(p)=0\big]dp .$$
Put $g'=g(\cdot+p)$. This has the law of $g$, $Y=\langle g',w^\varphi_{\le m}(\cdot+p)\rangle$, and the curve $\gamma_p$ of $g$ is $p+\gamma'$ with the curve $\gamma'$ of $g'$ around $0$. Under the condition $\nabla g'(0)=0$ the law of $g'$ is that of $f_\zeta$. This gives (4.2); $w_{\gamma'}(-p)=0$ for $|p|\ge5$, because $\gamma'\subset B(0,3)$. In the same way, with $\sum_p\mathbf 1\{p\in[0,1]^2\}$ in place of $\psi H_4$, $\nu_\rho(0)=\frac1\pi\mathcal N$.
For the coefficients use the complex basis $E_k=J_k(r)e^{ik\theta}$: by the addition theorem $\langle E_k(\cdot+p),E_l\rangle=E_{k-l}(p)$ has the modulus $|J_{k-l}(|p|)|\le\frac{(5/2)^{|k-l|}}{|k-l|!}$. As $w^\varphi(y+p)=w^{\varphi+p_1}(y)$, the difference $W_i^{p,\varphi}-w_i^{\varphi+p_1}$ comes from the modes $|k|>m$ of $w^\varphi$, and $\sum_{s\ge m/2}\frac{(5/2)^s}{s!}$ is small. The other bounds follow in the same way. $\square$

---

## 5. Perturbation of the disc

Let $\zeta\in\mathbb R^{\mathbb I}$, $\zeta_0>0$. Write $f_\zeta/\zeta_0=J_0+q$, $q=\sum_{|i|\ge2}\frac{\zeta_i}{\zeta_0}e_i=\sum_{k\ge2}q_k$, and
$$Q(\omega)=\frac{q(j,\omega)}{J_1(j)}=\sum_{k\ge2}Q_k,\quad\mathcal DQ(\omega)=\frac{\partial_rq(j,\omega)}{J_1(j)}=\sum_{k\ge2}d_kQ_k,\quad\lambda_k=\frac{J_k(j)}{J_1(j)},\quad d_k=\frac{J_k'(j)}{J_k(j)} .$$
So $Q_k=\frac{\sqrt2\lambda_k}{\zeta_0}(\zeta_{k,c}\cos k\omega+\zeta_{k,s}\sin k\omega)$; let $|Q_k|=\frac{\sqrt2\lambda_k}{\zeta_0}|\zeta_k|$, $|\zeta_k|^2=\zeta_{k,c}^2+\zeta_{k,s}^2$. $Q_e$ and $Q_o$ are the sums over the even and the odd $k$. For $k\ge2$ the zeros of $J_k$ and $J_k'$ are larger than $j$, so $\lambda_k,d_k>0$, and $d_k\le\frac kj$ because $J_k'=\frac kjJ_k-J_{k+1}$ at $j$. For a function $R=\sum_{k\ge2}R_k$ on the circle, with $\mathcal DR=\sum d_kR_k$, let
$$\mathfrak Q(R)=\tfrac1j(R'^2+R^2)+2R\,\mathcal DR,\qquad\overline{\mathfrak Q}(R)=\frac1{2\pi}\int_0^{2\pi}\mathfrak Q(R)d\omega=\sum_{k\ge2}c_k|R_k|^2,\qquad c_k=\frac{k^2+1}{2j}+d_k\in\big[\tfrac{k^2}{2j},k^2\big].\tag{5.1}$$

*Good sets.* $\mathcal G=\{|\zeta_i|\le L^2(1+|i|)\ \forall i\in\mathbb I\}$, $\mathcal G'=\{|\zeta_i|\le2L^2(1+|i|)\ \forall i\}$; $\mathbb P'(\mathcal G^c)\le Ce^{-L^4/2}$. Let $\varkappa=\lceil L^{5/2}\rceil$ and $A=\{|r-j|\le jL^{-4}\}$. If $\zeta\in\mathcal G'$, $\zeta_0\ge e^{-L^2}$, then by $J_k(r)\le\frac{(r/2)^k}{k!}$ the modes $|i|>\varkappa$ contribute at most $e^{-L^2}$ to the norm of $q$ in $C^4(B(0,j+1))$. For $k\le\varkappa$ and $r\in A$, $J_k(r)\le2J_k(j)$, since $r^{-k}J_k(r)$ is decreasing on $(0,j+1)$ and $(1+L^{-4})^\varkappa\le2$. So
$$\|q\|_{C^3(A)}\le C\sum_{k\le\varkappa}k^3|Q_k|+e^{-L^2}.\tag{5.2}$$

**Lemma 5.1 (derivative of the width).** Let $\|q\|_{C^3(A)}$ be small ($\le L^{-10}$), $|q|\le L^{-10}$ in $B(0,j)$. Then $\Omega_\zeta\cap(B(0,j)\cup A)$ is a domain $\{r<j+h(\omega)\}$ with $h\in C^3$, $|h|\le jL^{-4}$; it is the nodal domain $\Omega_\zeta\ni0$, and $f_\zeta(0)\ge0.9\sup_{\Omega_\zeta}f_\zeta$. Let $S$ be its support function with respect to $0$ and $\mathsf W(\omega)=S(\omega)+S(\omega+\pi)$. Then $\operatorname{diam}\Omega_\zeta=\max\mathsf W$ and
$$\mathsf W=2j+2Q_e+\mathfrak Q(Q_e)+\mathfrak Q(Q_o)+O(\|q\|_{C^3(A)}^3).\tag{5.3}$$
For a solution $v=\sum_{|i|\ge2}v_ie_i$ with $\hat v(\omega)=v(j,\omega)/J_1(j)$, the derivative of $\mathsf W$ in the direction $v$ (that is, under $q\mapsto q+\sigma v$ at $\sigma=0$) is
$$\partial_v\mathsf W=2\hat v_e+2\mathfrak Q(Q_e,\hat v_e)+2\mathfrak Q(Q_o,\hat v_o)+O(\|q\|_{C^3(A)}^2\|v\|_{C^3(A)}),\tag{5.4}$$
where $\mathfrak Q(\cdot,\cdot)$ is the symmetric bilinear form of $\mathfrak Q$.

*Proof.* The first statements are clear, because $J_0>0$ on $[0,j)$, $J_0'(j)\ne0$. The diameter of a set is the maximal width of its convex hull. Let $x_\omega$ be the point of $\partial\Omega_\zeta$ with the outer normal $\hat\omega$; it is unique, since the curve is strictly convex. The boundary moves with the normal velocity $v/|\nabla(J_0+q)|$, so
$$\partial_vS(\omega)=\frac{v(x_\omega)}{|\nabla(J_0+q)(x_\omega)|}.$$
To first order in $q$, $x_\omega$ has the polar coordinates $(j+Q(\omega),\omega+\frac{Q'(\omega)}j)$, and $|\nabla(J_0+q)(x_\omega)|=J_1(j)\big(1-\frac Qj-\mathcal DQ\big)$, because $J_0''(j)=J_1(j)/j$. So
$$\partial_vS=\hat v+\tfrac1jQ\hat v+\hat v\,\mathcal DQ+Q\,\mathcal D\hat v+\tfrac1jQ'\hat v'+O(\|q\|^2_{C^3(A)}\|v\|_{C^3(A)})=\hat v+\mathfrak Q(Q,\hat v)+O(\dots).$$
Integration along $\sigma q$, $0\le\sigma\le1$, gives $S=j+Q+\frac12\mathfrak Q(Q)+O(\|q\|^3)$. Add the values at $\omega$ and $\omega+\pi$: the odd part of $Q$ and the products of an even and an odd function cancel. $\square$

**Lemma 5.2 (confinement).** Let $\varepsilon$ be small, $\zeta\in\mathcal G'$, $\zeta_0\ge e^{-L^2}$ and $f_\zeta\in\mathcal M_{2j+2\varepsilon}$. Then $\sum_{k\ge2}k|Q_k|\le L^2\sqrt\varepsilon$, $\sum_{k\text{ even}}k|Q_k|\le L^C\varepsilon$, $\|q\|_{C^3(A)}\le L^C\sqrt\varepsilon$, the hypotheses of Lemma 5.1 hold, and $D(\zeta)=\frac14\zeta_0^2(1+O(L^C\varepsilon))$.

*Proof.* Apply Lemma 3.1 with $2\varepsilon$ in place of $\varepsilon$, $o=0$, $\beta=L^{-3}$. The critical point in (d) is $0$, so $|z_0|\le C\varepsilon^{1/4}$, and $\frac a{\zeta_0}=1+O(\varepsilon^{1/4})$. By (c), $|q|\le L^C\varepsilon^{1/4}$ on $B(0,r_0)$, $r_0=(1-3\beta)j$. Taking Fourier coefficients on $|x|=r_0$ and using that $r^{-k}J_k(r)$ is decreasing, we get for $k\le\varkappa$ and $r_0\le r\le(1+\beta)j$: $\|q_k(r,\cdot)\|_\infty\le L^C\varepsilon^{1/4}(r/r_0)^k\le L^C\varepsilon^{1/4}$, since $(1+5L^{-3})^\varkappa\le2$. With (5.2) and the remark before it, $\|q\|_{C^3(A)}\le L^C\varepsilon^{1/4}$ and $|q|\le L^C\varepsilon^{1/4}$ in $B(0,j)$. So Lemma 5.1 applies, and $S=j+Q+O(\|q\|^2_{C^3(A)})$.
Let $N_\infty=\max_{k\ge2}|Q_k|$. By (5.2), $\|q\|_{C^3(A)}\le L^CN_\infty+e^{-L^2}$. Comparing Fourier coefficients, $|Q_k|\le|S_k|+L^CN_\infty^2+e^{-L^2}$ for $k\ge2$. By Lemma 3.1(b), $|S_k|\le4\sqrt\varepsilon$; since $L^CN_\infty\le\frac12$, $N_\infty\le10\sqrt\varepsilon$. Hence $|Q_k|\le|S_k|+L^C\varepsilon$, and by the Cauchy–Schwarz inequality $\sum_{k\le\varkappa}k|Q_k|\le\varkappa^{1/2}(\sum k^2|S_k|^2)^{1/2}+L^C\varepsilon\le CL^{5/4}\sqrt\varepsilon+L^C\varepsilon$. The modes $k>\varkappa$ contribute at most $e^{-L^2}$. This is the first bound, and the third one follows from (5.2). By (5.3), $2Q_e\le2\varepsilon+L^C\varepsilon$ on the circle; $Q_e$ has the mean $0$, so $\int|Q_e|\le L^C\varepsilon$ and $|Q_k|\le L^C\varepsilon$ for even $k$. The modes $k>\varkappa$ are again negligible. Finally $|\zeta_2|=\zeta_0|Q_2|/(\sqrt2\lambda_2)$. $\square$

*Remark.* On the whole set $M$, without $\mathcal G'$ and without a lower bound for $\zeta_0$, Lemma 3.1(c),(d) with $\beta=\frac1{10}$ gives $D(\zeta)\le\zeta_0^2$.

---

## 6. Confined modes: volumes

Fix a large absolute constant $C_2$; it is chosen in Section 7, and constants $C$ in this section may depend on it. A frequency $k\ge2$ is

* *confined* if $\lambda_k\ge L^{C_2}\varepsilon$ ($k$ even), $\lambda_k\ge L^{C_2}\sqrt\varepsilon$ ($k$ odd);
* *free* if $\lambda_k\le L^{-C_2}\varepsilon$ ($k$ even), $\lambda_k\le L^{-C_2}\sqrt\varepsilon$ ($k$ odd);
* *transitional* otherwise.

By the power series $J_k(j)=\frac{(j/2)^k}{k!}(1+O(\frac1k))$. So $\lambda_{k+1}/\lambda_k=\frac j{2k}(1+O(\frac1k))$, and $\lambda_k$ is decreasing for $k\ge k_*$ with an absolute $k_*$; the finitely many $k<k_*$ are confined if $\varepsilon$ is small. Moreover
$$\Lambda(k):=\log\tfrac1{\lambda_k}=\log k!-k\log\tfrac j2+O(1)=k\log k-c'k+O(\log k),\qquad c'=1+\log\tfrac j2 .$$
Let $k_e$ be the largest confined even frequency, $k_o$ the largest odd frequency that is not free, and let $n_e$, $n_o$ be the numbers of the indices $i$ with $|i|$ confined and even, confined and odd; $K=n_e+n_o$. So $n_e=k_e$.

**Lemma 6.1.** There are at most $C$ transitional frequencies. $K=(\frac32+o(1))\frac L{\log L}$, $n_e/K\to\frac23$, and $0\le 2k_o-k_e\le CK/\log K$ for small $\varepsilon$.

*Proof.* $\Lambda(k+1)-\Lambda(k)=\log k+O(1)$. So the number of the transitional frequencies is bounded, $\Lambda(k_e)=L+O(\log L)$ and $\Lambda(k_o)=\frac L2+O(\log L)$. Hence $k_e\sim\frac L{\log L}$, $k_o\sim\frac L{2\log L}$, $n_e=k_e$, $n_o=k_o+O(1)$. Finally $\Lambda(2k_o)=2\Lambda(k_o)+2k_o\log2+O(\log L)=\Lambda(k_e)+2k_o\log2+O(\log L)$, and $\Lambda$ has the slope $\log k+O(1)$. $\square$

*Volumes.* Let $\mathcal P_e$, $\mathcal P_o$ be the spaces of the functions $R=\sum R_k$ on the circle with confined even, respectively confined odd frequencies $k$, with the Lebesgue measure in the coordinates $(R_{k,c},R_{k,s})$, $R_k=R_{k,c}\cos k\omega+R_{k,s}\sin k\omega$; the dimensions are $n_e,n_o$. Let
$$v_e=\operatorname{vol}\{P\in\mathcal P_e:2P(\omega)\le1\ \forall\omega\},\qquad Z_\varepsilon=(2\pi)^{-K/2}\prod_{k\text{ confined}}\frac1{2\lambda_k^2}\;v_e\int_{\mathcal P_o}\big(\varepsilon-\overline{\mathfrak Q}(R)\big)_+^{n_e}dR .$$
$v_e<\infty$, since functions with mean $0$ and $2P\le1$ are bounded in $L^1$. By scaling $\operatorname{vol}\{2P\le x\}=x_+^{n_e}v_e$. For confined $k$ and $\zeta_0=t$ we have $d\zeta_{k,c}d\zeta_{k,s}=\frac{t^2}{2\lambda_k^2}dQ_{k,c}dQ_{k,s}$.

**Lemma 6.2.** There is $\eta(\varepsilon)\to0$ such that for small $\varepsilon$:
(a) If $e^{-L^2}\le t\le2L^2$ and $E$ is an event that depends only on the $\zeta_i$ with $|i|\ge2$ not confined, then $\mathbb P'(M\cap\mathcal G'\cap E\,|\,\zeta_0=t)\le2Z_\varepsilon t^K\,\mathbb P'(E)$.
(b) If $\frac1L\le t\le L^2$, then $\mathbb P'(M\cap\mathcal G\,|\,\zeta_0=t)\ge e^{-\eta(\varepsilon)K}Z_\varepsilon t^K$.
(c) $Z_\varepsilon\ge\varepsilon^{2K}$.

*Proof.* (a) Let $\zeta_0=t$, $\zeta\in M\cap\mathcal G'$. By Lemma 5.2 and (5.3), $2Q_e+\mathfrak Q(Q_o)\le\varepsilon':=\varepsilon(1+\varepsilon^{1/3})$ on the circle. Write $Q_e=P+Q_e^*$ with $P\in\mathcal P_e$ and the sum $Q_e^*$ over the even frequencies that are not confined. Fix all $\zeta_i$ except those with $|i|$ confined and even. $\Phi:=2Q_e^*+\mathfrak Q(Q_o)-\overline{\mathfrak Q}(Q_o)$ is a fixed continuous function with mean $0$. *For all $x$*
$$\operatorname{vol}\{P\in\mathcal P_e:2P+\Phi\le x\}\le\operatorname{vol}\{P\in\mathcal P_e:2P\le x\}.\tag{6.1}$$
In fact, the set of the pairs $(P,\Phi)$ with $2P+\Phi\le x$ is convex; so by the Brunn–Minkowski inequality $v(\Phi)^{1/n_e}$, $v(\Phi)$ the left-hand side of (6.1), is concave on the convex set $\{v>0\}$ in the space of the continuous functions $\Phi$. $v$ is invariant under rotations of $\Phi$, since rotations preserve $\mathcal P_e$ and its measure. So $v(\Phi)\le v\big(\frac1N\sum_{l=1}^N\Phi(\cdot+\frac{2\pi l}N)\big)$, and for $N\to\infty$ the averages converge uniformly to the mean value $0$ of $\Phi$; $v$ is upper semicontinuous. This proves (6.1).
We use (6.1) with $x=\varepsilon'-\overline{\mathfrak Q}(Q_o)\le\varepsilon'-\overline{\mathfrak Q}(R)$, where $R$ is the part of $Q_o$ with confined frequencies. The Gaussian density of the confined coordinates is at most $(2\pi)^{-K/2}$. Integrating first over the even and then over the odd confined coordinates we get the bound
$$\mathbb P'(E)\,(2\pi)^{-K/2}t^K\prod_{k\text{ confined}}\frac1{2\lambda_k^2}\;v_e\int_{\mathcal P_o}(\varepsilon'-\overline{\mathfrak Q}(R))_+^{n_e}dR=\mathbb P'(E)\Big(\frac{\varepsilon'}\varepsilon\Big)^{n_e+n_o/2}Z_\varepsilon t^K .$$

(b) Let $0<\delta_3<\frac1{20}$. We construct sufficiently many points of $M\cap\mathcal G$ with $\zeta_0=t$. Let $\mathcal X$ be the set of the odd $k$ with $k_e-k_o<k\le k_o$; by Lemma 6.1 the number $n_{\mathcal X}$ of the indices with $|i|\in\mathcal X$ is at most $CK/\log K$. Let $\delta_2>0$ with $\delta_2^2=\delta_3/(C_3\log^2K)$, $C_3$ a large constant. Let $\zeta'\in\mathbb R^{\mathbb I}$, $\zeta_0'=t$, be such that

1. $|\zeta'_i|\le L^2(1+|i|)$ for the free $|i|$, and $|\zeta_k'|=(\zeta_{k,c}'^2+\zeta_{k,s}'^2)^{1/2}\le L^{-C_2-10}$ for the transitional $k$;
2. $\overline{\mathfrak Q}(R)\le\varepsilon(1-5\delta_3)$ for the part $R$ of $Q_o'$ with confined frequencies ($Q'$ belongs to $\zeta'$ as $Q$ to $\zeta$);
3. for the part $Q'_{\mathcal X}$ of $Q'$ with the frequencies in $\mathcal X$, the sup norms of $Q'_{\mathcal X}$, $(Q'_{\mathcal X})'$ and $\mathcal DQ'_{\mathcal X}$ are at most $C\sqrt{\varepsilon\log K}$.

Let $\zeta_i=\delta_2\zeta_i'$ if $|i|\in\mathcal X$, and $\zeta_i=\zeta_i'$ if $|i|$ is not in $\mathcal X$ and not (confined and even). For the confined even coordinates, i.e. for $P\in\mathcal P_e$, we take all values with $2P+\Phi+\overline{\mathfrak Q}(Q_o)\le\varepsilon(1-\varepsilon^{1/3})$, $\Phi$ as in (a).

*These points belong to $M\cap\mathcal G$, and $|\zeta_i|\le L^{-2}$ for the confined $|i|$.* (The exponents $C$ in this paragraph and the next one do not depend on $C_2$.) For odd confined $k$: $k|Q_k|\le C\sqrt\varepsilon$ by 2 and (5.1), so $|\zeta_k|\le C\sqrt\varepsilon\,t/\lambda_k\le L^{-2}$ if $C_2$ is large. The free frequencies satisfy $\sum k|Q_k|\le L^{C-C_2}\varepsilon$ (even), $\le L^{C-C_2}\sqrt\varepsilon$ (odd), and for the transitional ones $k|Q_k|\le L^{-5}\varepsilon$, respectively $L^{-5}\sqrt\varepsilon$. So $|\mathfrak Q(Q_o)|\le L^C\varepsilon$, $P\le L^C\varepsilon$, and since $P$ has mean $0$, $|P_k|\le L^C\varepsilon$ and $|\zeta_k|\le L^{C-C_2}t\le L^{-2}$ for the confined even $k$. Now Lemma 5.1 applies, and $\mathsf W-2j=2Q_e+\mathfrak Q(Q_o)+O(L^C\varepsilon^{3/2})\le\varepsilon$.

*Volume of the admissible $P$.* Let $\Pi_>$ be the projection onto the frequencies $>k_e$, and $\Phi=\Phi_1+\Phi_2$ with $\Phi_2=2Q_e^*+\Pi_>\mathfrak Q(Q_o)$. All even $k\in[2,k_e]$ are confined; so $\Phi_1\in\mathcal P_e$, and the substitution $P\mapsto P-\frac12\Phi_1$ shows that the volume is at least $v_e\big(\varepsilon(1-\varepsilon^{1/3})-\overline{\mathfrak Q}(Q_o)-\|\Phi_2\|_\infty\big)_+^{n_e}$. If $k_1,k_2\le k_o$ are odd and $k_1+k_2>k_e$, then $k_1,k_2\in\mathcal X$; and $|k_1-k_2|\le k_o<k_e$. So, up to terms with a factor $Q_k$, $k$ free, which contribute at most $L^{C-C_2}\varepsilon$, $\Pi_>\mathfrak Q(Q_o)=\Pi_>\mathfrak Q(Q_{\mathcal X})=\delta_2^2\,\Pi_>\mathfrak Q(Q'_{\mathcal X})$. The norm of $\Pi_>$ on trigonometric polynomials of degree $\le2K$ is at most $C\log K$ in the sup norm. With 3, $\|\Phi_2\|_\infty\le L^{-1}\varepsilon+C\delta_2^2\varepsilon\log^2K\le2\delta_3\varepsilon$. Also $\overline{\mathfrak Q}(Q_o)\le\overline{\mathfrak Q}(R)+L^{-1}\varepsilon$. So the volume is at least $v_e(\varepsilon(1-3\delta_3)-\overline{\mathfrak Q}(R))_+^{n_e}$.

*Probability.* By the substitution $\zeta_i=\delta_2\zeta_i'$, $|i|\in\mathcal X$, whose Jacobian is $\delta_2^{n_{\mathcal X}}$ and which does not decrease the Gaussian density,
$$\mathbb P'(M\cap\mathcal G|\zeta_0=t)\ge\delta_2^{\,n_{\mathcal X}}\,\tfrac12(2\pi)^{-n_e/2}t^{n_e}\!\!\prod_{k\text{ conf., even}}\!\!\frac1{2\lambda_k^2}\;v_e\;\mathbb E'\big[\mathbf 1\{\zeta'\text{ satisfies }1,2,3\}\big(\varepsilon(1-3\delta_3)-\overline{\mathfrak Q}(R)\big)_+^{n_e}\big].$$
Condition 1 is independent of the confined coordinates and has a probability of at least $L^{-C}$. For given moduli $|\zeta'_k|$, $k\in\mathcal X$, the phases of the $Q_k'$ are independent and uniform. So at a fixed $\omega$ each of the three functions in 3 is a sum of independent centred variables bounded by $k|Q_k'|$; by Hoeffding's inequality, with a grid of $CK$ points and Bernstein's inequality for trigonometric polynomials, they are at most $C\sqrt{\log K}\,(\sum_{k\in\mathcal X}k^2|Q_k'|^2)^{1/2}$ in the sup norm with probability $\ge\frac12$, and $\sum_{\mathcal X}k^2|Q'_k|^2\le2j\,\overline{\mathfrak Q}(Q'_{\mathcal X})\le C\varepsilon$ under 1 and 2. So condition 3 costs a factor $\frac12$, because the rest depends on the moduli only. Finally the density of the odd confined coordinates is at least $\frac12(2\pi)^{-n_o/2}$ under 2. Altogether
$$\mathbb P'(M\cap\mathcal G|\zeta_0=t)\ge L^{-C}\delta_2^{\,n_{\mathcal X}}(2\pi)^{-K/2}t^K\prod_{k\text{ conf.}}\frac1{2\lambda_k^2}\;v_e\int_{\mathcal P_o}\big(\varepsilon(1-5\delta_3)-\overline{\mathfrak Q}(R)\big)_+^{n_e}dR\ge L^{-C}\delta_2^{\,n_{\mathcal X}}(1-5\delta_3)^KZ_\varepsilon t^K .$$
$n_{\mathcal X}\log\frac1{\delta_2}\le\frac{CK}{\log K}\big(\log\log K+\log\frac1{\delta_3}+C\big)=o(K)$ for fixed $\delta_3$. Now let $\delta_3\to0$ slowly.

(c) $2P\le1$ if all coordinates of $P$ are at most $\frac1{4n_e}$ in modulus, and $\overline{\mathfrak Q}(R)\le\frac\varepsilon2$ if all coordinates of $R$ are at most $\sqrt\varepsilon K^{-2}$. As $\lambda_k<1$, $Z_\varepsilon\ge L^{-CK}\varepsilon^{n_e+n_o/2}\ge\varepsilon^{2K}$. $\square$

Let $\mu$ be the probability measure $\mathcal N^{-1}D\mathbf 1_M\mathbb P'$.

**Corollary 6.3.** (a) $\mathcal N\ge\varepsilon^{3K}\ge e^{-CL^2/\log L}$. (b) For every $\delta>0$ there is $c_\delta>0$ such that for small $\varepsilon$
$$\mu\big(\big|\zeta_0^2/K-1\big|>\delta\big)\le e^{-c_\delta K},\qquad\mu\Big(\sum_{|i|\text{ transitional}}\zeta_i^2>\delta K\Big)\le e^{-c_\delta K}.$$
(c) $\mu(\mathcal G^c)\le e^{-L^3}$; and $|\zeta_i|\le L^{-2}$ for the confined $|i|$ if $\zeta\in M\cap\mathcal G$ and $|\zeta_0|\ge e^{-L^2}$.

*Proof.* We may restrict everything to $\zeta_0>0$. $D\ge\frac15\zeta_0^2$ on $M\cap\mathcal G\cap\{\zeta_0\ge e^{-L^2}\}$ by Lemma 5.2, and $D\le\zeta_0^2$ on $M$. By Lemma 6.2(b), $\mathcal N\ge\int_{\sqrt K-1}^{\sqrt K+1}\frac{t^2}5\phi(t)e^{-\eta K}Z_\varepsilon t^Kdt\ge e^{-2\eta K-C\log K}Z_\varepsilon K^{K/2}e^{-K/2}$, $\phi$ the density of $N(0,1)$; this and Lemma 6.2(c) give (a). For a Borel set $B\subset(0,\infty)$ and $E$ as in Lemma 6.2(a)
$$\mathbb E'[D\mathbf 1_M\mathbf 1\{\zeta_0\in B\}\mathbf 1_E]\le\int_Bt^2\phi(t)\,2Z_\varepsilon t^K\mathbb P'(E)\,dt+\mathbb E'[\zeta_0^2\mathbf 1_{\mathcal G^c}]+\mathbb E'[\zeta_0^2\mathbf 1\{0<\zeta_0<e^{-L^2}\}].$$
The last two terms are at most $Ce^{-L^4/4}+e^{-3L^2}\le e^{-L^2}\mathcal N$. With $B=\{|t^2/K-1|>\delta\}$ the first one is at most $e^{-3c_\delta K}Z_\varepsilon K^{K/2}e^{-K/2}$, and $e^{-L^2}\le e^{-K}$. For the second claim let $B=(0,\infty)$; $\mathbb P'(E)\le Ce^{-\delta K/4}$, because $E$ involves at most $C$ variables. (c) The first claim is contained in the above. For confined $k$, $|\zeta_k|=\zeta_0|Q_k|/(\sqrt2\lambda_k)$, and Lemma 5.2 gives $|\zeta_k|\le L^{C-C_2}$. $\square$

---

## 7. Free modes do not contribute

In this section the exponents $C$ in powers $L^C$ do not depend on $C_2$. Let $\mathsf D(\zeta)=\operatorname{diam}\Omega_\zeta$ and $\mathcal T=\{\frac1L\le|\zeta_0|\le L^2\}$. By symmetry we work with $\zeta_0>0$.

**Lemma 7.1 (anti-concentration of the diameter).** For small $\varepsilon$, $\frac1L\le t\le L^2$ and $0<\eta\le L^{-5}\varepsilon$
$$\mathbb P'\big(\zeta\in\mathcal G,\ f_\zeta\in\mathcal M_{2j+2\varepsilon},\ |\mathsf D(\zeta)-2j-\varepsilon|\le\eta\,\big|\,\zeta_0=t\big)\le L^C\,\frac\eta\varepsilon\;\mathbb P'(M\cap\mathcal G'\,|\,\zeta_0=t).$$

*Proof.* For $s\in[\frac12,1]$ let $S_s$ be the map that multiplies $\zeta_i$ by $s$ if $|i|\in[2,\varkappa]$ is even and by $\sqrt s$ if $|i|\in[3,\varkappa]$ is odd, and leaves the other coordinates fixed. Let $\mathcal A$ be the set of the $\zeta$ with $\zeta_0=t$ on the left-hand side, $\theta=L^{-12}$, and $\mathcal A'$ the set of all $\zeta$, $\zeta_0=t$, with $S_s\zeta\in\mathcal A$ for some $s\in[1-\theta,1]$. For $\zeta\in\mathcal A'$ and $\sigma\in[\frac12,1]$ the bounds of Lemma 5.2 hold for $S_\sigma\zeta$ with constants larger by a factor of at most $2$, and $S_\sigma\zeta\in\mathcal G'$. So Lemma 5.1 applies to $S_\sigma\zeta$. The derivative of $q$ with respect to $\sigma$ is $v=\frac1\sigma(q_e+\frac12q_o)$, up to modes $|i|>\varkappa$, which are at most $e^{-L^2}$. By (5.3) and (5.4)
$$\frac{d}{d\sigma}\mathsf W(S_\sigma\zeta)=\frac1\sigma\big(2Q_e+\mathfrak Q(Q_o)\big)(S_\sigma\zeta)+O(L^C\varepsilon^{3/2})=\frac1\sigma\big(\mathsf W(S_\sigma\zeta)-2j\big)+O(L^C\varepsilon^{3/2}).\tag{7.1}$$
So $\sigma\mapsto\mathsf D(S_\sigma\zeta)=\max\mathsf W(S_\sigma\zeta)$ is Lipschitz continuous, and as long as $\frac\varepsilon2\le\mathsf D-2j\le2\varepsilon$ it is increasing with a slope between $\frac\varepsilon3$ and $5\varepsilon$. This has three consequences.
(i) For $\zeta\in\mathcal A'$ the set of the $\sigma\in[1-\theta,1]$ with $S_\sigma\zeta\in\mathcal A$ has a measure of at most $6\eta/\varepsilon$.
(ii) For $\zeta\in\mathcal A'$, $\mathsf D(\zeta)\le2j+\varepsilon+\eta+5\theta\varepsilon\le2j+\varepsilon(1+2L^{-5})$.
(iii) $S_{s_0}\mathcal A'\subset M\cap\mathcal G'$ for $s_0=1-L^{-4}$.
The map $S_s$ has the Jacobian $s^{n}$ with $n\le2\varkappa$. By (iii), and since $S_{s_0}$ does not decrease the Gaussian density, $\mathbb P'(M\cap\mathcal G'|t)\ge s_0^{2\varkappa}\mathbb P'(\mathcal A'|t)\ge\frac12\mathbb P'(\mathcal A'|t)$, because $\varkappa L^{-4}\to0$. For $s\in[1-\theta,1]$ and $y\in\mathcal A$ the Gaussian density at $S_s^{-1}y$ is at least $\frac12$ times the density at $y$, since $\theta\sum_{|i|\le\varkappa}y_i^2\le CL^{-12}L^4\varkappa^3\to0$; hence $\mathbb P'(\{\zeta:S_s\zeta\in\mathcal A\}|t)\ge\frac12\mathbb P'(\mathcal A|t)$. Integrating over $s$ and using (i),
$$\tfrac\theta2\mathbb P'(\mathcal A|t)\le\int_{1-\theta}^1\mathbb P'(\{\zeta:S_s\zeta\in\mathcal A\}|t)ds\le\frac{6\eta}\varepsilon\mathbb P'(\mathcal A'|t)\le\frac{12\eta}\varepsilon\mathbb P'(M\cap\mathcal G'|t).\qquad\square$$

For a set $\mathcal K$ of free frequencies let $\zeta^{(\mathcal K)}$ be $\zeta$ with $\zeta_i$ replaced by $0$ for $|i|\in\mathcal K$, and $M^{(\mathcal K)}=\{\zeta:\zeta^{(\mathcal K)}\in M\}$. We use $\mathcal K=\{k\}$ with $k$ free, $k\le L^3$, and $\mathcal K_\infty=\{k>L^3\}$.

**Lemma 7.2.** Let $a_k=\lambda_k/\varepsilon$ ($k$ even), $a_k=\lambda_k/\sqrt\varepsilon$ ($k$ odd). If $C_2$ is large enough, then for small $\varepsilon$, $\frac1L\le t\le L^2$ and free $k\le L^3$
$$\mathbb P'\big(\mathcal G\cap(M\triangle M^{(\{k\})})\,|\,\zeta_0=t\big)\le L^Ca_k\,\mathbb P'(M\cap\mathcal G'|\zeta_0=t),\qquad\mathbb P'\big(\mathcal G\cap(M\triangle M^{(\mathcal K_\infty)})\,|\,\zeta_0=t\big)\le e^{-L^3}.$$

*Proof.* For $k\le L^3$ and $r\in A$ we have $J_k(r)\le2J_k(j)$, as in Section 5, because $(1+L^{-4})^{L^3}\le2$; so $\|q_k\|_{C^3(A)}\le Ck^3|Q_k|$. Let $\zeta\in\mathcal G\cap(M\triangle M^{(\{k\})})$, $\zeta_0=t$, and let $\zeta^\sigma$ be $\zeta$ with $\zeta_{k,c},\zeta_{k,s}$ multiplied by $\sigma\in[0,1]$. One of $\zeta^0,\zeta^1$ is in $M$, so the bounds of Lemma 5.2 hold for it. Since $|Q_k|\le\sqrt2\lambda_kL\cdot2L^2(1+k)$, $k^3|Q_k|$ is at most $L^{C-C_2}\varepsilon$ for even $k$ and at most $L^{C-C_2}\sqrt\varepsilon$ for odd $k$. So for large $C_2$ these bounds hold for all $\zeta^\sigma$, with constants larger by a factor $2$, and Lemma 5.1 applies. By (5.4), $\frac d{d\sigma}\mathsf W(\zeta^\sigma)$ is at most $2|Q_k|+L^C\sqrt\varepsilon\,k^3|Q_k|$ in modulus for even $k$. For odd $k$ the first term in (5.4) vanishes, and we get at most $L^C\sqrt\varepsilon\,k|Q_k|+L^C\varepsilon k^3|Q_k|$. In both cases this is at most $\eta:=L^Ca_k\varepsilon$. So $|\mathsf D(\zeta^0)-\mathsf D(\zeta^1)|\le\eta$. One of these two diameters is $\le2j+\varepsilon$ and the other one is larger, because the second condition in the definition of $\mathcal M_\rho$ holds for both by Lemma 5.1. Hence $|\mathsf D(\zeta)-2j-\varepsilon|\le\eta$. As $a_k\le L^{-C_2}$, Lemma 7.1 gives the first claim. For $\mathcal K_\infty$ the $C^3(B(0,j+1))$-norm of the sum of the modes $|i|>L^3$ is at most $\sum_{k>L^3}L\cdot2L^2(1+k)Ck^3\frac{2^k}{k!}\le e^{-2L^3}$; in the same way Lemma 7.1 with $\eta=e^{-3L^3/2}$ gives the second claim. $\square$

**Lemma 7.3.** Let $\mathbb J\subset\mathbb I$ be the set of the indices $i$ for which $|i|$ is not free. Let $W=(W_i)$ be real numbers with $|W_i|\le C$ for all $i$, $|W_i|\le e^{-|i|}$ for $|i|\ge L^4$, and $V=\sum_iW_i^2\le L^4$. Put $X=\sum_{i\in\mathbb I}W_i\zeta_i$, $X_*=\sum_{i\in\mathbb J}W_i\zeta_i$, $V_*=\sum_{i\in\mathbb J\text{ or }|i|=1}W_i^2$. If $C_2$ is large enough, then for small $\varepsilon$
$$\big|\mathbb E'[D\mathbf 1_MH_4(X;V)]-\mathbb E'[D\mathbf 1_MH_4(X_*;V_*)]\big|\le\mathcal N .$$

*Proof.* Let $k_1<\dots<k_N$ be the free frequencies $\le L^3$, $\mathcal K_n=\{k_n\}$, $\mathcal K_{N+1}=\mathcal K_\infty$. Let $X_n,V_n$ be $X_*,V_*$ together with the terms of $|i|\in\mathcal K_1\cup\dots\cup\mathcal K_n$, and $X^{(n)},V^{(n)}$ the sums over $|i|\in\mathcal K_n$. Then
$$H_4(X;V)-H_4(X_*;V_*)=\sum_{n=1}^{N+1}\sum_{l=1}^4\binom4l\,G_{n,l},\qquad G_{n,l}=H_{4-l}(X_{n-1};V_{n-1})H_l(X^{(n)};V^{(n)}).$$
$D$, $\mathbf 1_{\mathcal T}$, $\mathbf 1_{M^{(\mathcal K_n)}}$ and $X_{n-1}$ do not depend on the $\zeta_i$ with $|i|\in\mathcal K_n$ (note that $2$ is confined), and $\mathbb E'H_l(X^{(n)};V^{(n)})=0$ for $l\ge1$. So $\mathbb E'[D\mathbf 1_{\mathcal T}\mathbf 1_{M^{(\mathcal K_n)}}G_{n,l}]=0$ and
$$|\mathbb E'[D\mathbf 1_MG_{n,l}]|\le\mathbb E'[D\mathbf 1_{\mathcal T}\mathbf 1_{M\triangle M^{(\mathcal K_n)}}|G_{n,l}|]+\mathbb E'[D\mathbf 1_M\mathbf 1_{\mathcal T^c}|G_{n,l}|].$$
On $\mathcal G$ we have $|G_{n,l}|\le L^C$ and $D\le L^C$; the part of $\mathcal G^c$ contributes at most $L^Ce^{-L^4/4}\le e^{-L^2}\mathcal N$ (Cauchy–Schwarz inequality and Corollary 6.3(a)). By Corollary 6.3(b) the second term is at most $L^Ce^{-cK}\mathcal N+e^{-L^2}\mathcal N$. Let $n\le N$. By Lemma 7.2, and since $D\ge\frac15\zeta_0^2\ge\frac1{5L^2}$ on $M\cap\mathcal G'\cap\mathcal T$, the first term is at most
$$L^Ca_{k_n}\int_{\mathcal T}\phi(t)\,\mathbb P'(M\cap\mathcal G'|\zeta_0=t)dt+e^{-L^2}\mathcal N\le L^Ca_{k_n}\mathcal N+e^{-L^2}\mathcal N .$$
For $n=N+1$ it is at most $L^Ce^{-L^3}+e^{-L^2}\mathcal N\le2e^{-L^2}\mathcal N$. For free $k$ we have $a_k\le L^{-C_2}$ and $a_{k+2}\le\frac12a_k$, and $N\le L^3$. So the total is at most $(L^{C-C_2}+L^Ce^{-cK}+L^Ce^{-L^2})\mathcal N\le\mathcal N$, if $C_2$ is large. We fix $C_2$ in this way. $\square$

---

## 8. Proof of Theorem J

Let $m=2\lceil L^3\rceil$. By Corollary 6.3(a) the error $O(2^{-m/20})$ in (4.2) is at most $e^{-L^2}\mathcal N$.

*Step 1 (the weight).* Let $w^\circ(p)=w_\gamma(-p)$ for the circle $\gamma=\{|x|=j\}$. For $\zeta\in M\cap\mathcal G$, $|\zeta_0|\ge e^{-L^2}$, the curve $\partial\Omega_\zeta$ has a Hausdorff distance of at most $L^C\sqrt\varepsilon$ from this circle by Lemma 5.2, so $|w_{\partial\Omega_\zeta}(-p)-w^\circ(p)|\le L^C\sqrt\varepsilon$. By Lemma 4.1 the numbers $W_i=W_i^{p,\varphi}$, $|p|\le5$, satisfy the hypotheses of Lemma 7.3, and $|H_4(X^{p,\varphi};V)|\le L^C$ on $\mathcal G$. The sets $\mathcal G^c$ and $\{|\zeta_0|<e^{-L^2}\}$ contribute at most $e^{-L^2}\mathcal N$. With Lemma 7.3
$$b_\rho=\frac1{9\pi}\int_{|p|\le5}w^\circ(p)\,\mathbb E_\varphi\mathbb E'\big[D\mathbf 1_MH_4(X_*^{p,\varphi};V_*^{p,\varphi})\big]dp+O(\mathcal N).\tag{8.1}$$

*Step 2 (the confined modes).* Let $\varphi'=\varphi+p_1$, $\hat p=n_e/K$, $\mathsf s=\hat p\cos^2\varphi'+(1-\hat p)\sin^2\varphi'$. By (4.1) and Lemma 4.1, $W_0=\cos\varphi'+O(e^{-m})$ and $V_*=n_e\cos^2\varphi'+n_o\sin^2\varphi'+O(1)=K\mathsf s+O(1)$: every confined even frequency $k$ belongs to two indices and contributes $w_{k,c}^2+w_{k,s}^2=2\cos^2\varphi'$, every confined odd one $2\sin^2\varphi'$; the index $0$, the frequency $1$ and the transitional frequencies contribute $O(1)$. On $M\cap\mathcal G\cap\{|\zeta_0|\ge e^{-L^2}\}$ the confined modes contribute at most $CKL^{-2}\le1$ to $X_*$ (Corollary 6.3(c)). Let $0<\delta<1$. Outside of a set of $\mu$-measure $e^{-c_\delta K}+e^{-L^3}$ we have $|\zeta_0^2-K|\le\delta K$, and the transitional modes contribute at most $C\sqrt{\delta K}$ to $X_*$; so there
$$H_4(X_*;V_*)=K^2\big(\cos^4\varphi'-6\,\mathsf s\cos^2\varphi'+3\,\mathsf s^2\big)+O(\sqrt\delta K^2)\qquad(\varepsilon\le\varepsilon(\delta)).$$
On the exceptional set $|H_4(X_*;V_*)|\le L^C$, as long as $\zeta\in\mathcal G$, and $\mathcal G^c$ is negligible as before. Now $\varphi'$ is uniformly distributed, $\mathbb E\cos^4\varphi'=\mathbb E\sin^4\varphi'=\frac38$, $\mathbb E\cos^2\varphi'\sin^2\varphi'=\frac18$, so
$$\mathbb E_\varphi\big[\cos^4\varphi'-6\,\mathsf s\cos^2\varphi'+3\,\mathsf s^2\big]=\frac38-\frac{6(1+2\hat p)}8+\frac{3(4\hat p^2-4\hat p+3)}8=\frac34\big(2\hat p^2-4\hat p+1\big),$$
which tends to $-\frac7{12}$, because $\hat p\to\frac23$. Since $\delta$ is arbitrary, $\mathbb E_\varphi\mathbb E'[D\mathbf 1_MH_4(X_*;V_*)]=-(\frac7{12}+o(1))K^2\mathcal N$, uniformly in $|p|\le5$.

*Step 3.* $\int w^\circ(p)dp=1$, $\mathcal N=\pi\nu_\rho(0)$ and $K\to\infty$; so (8.1) gives
$$b_\rho=-\frac1{9\pi}\Big(\frac7{12}+o(1)\Big)K^2\mathcal N=-\Big(\frac7{108}+o(1)\Big)K^2\,\nu_\rho(0),$$
and $K^2=(\frac94+o(1))(L/\log L)^2$ by Lemma 6.1. $\square$

*Order of the choices:* the exponents $C$ in Sections 5 and 7; $C_2$; then the constants in Section 6; $\delta$, $\delta_3$; $\varepsilon$.

---

## 9. Sanity checks

1. *Order 2.* The same computation with $H_2(X;V)=X^2-V$ must give $0$, because $\nu_\rho(T)$ has no term of order $T^2$ ([T], Lemma 6.1). It does to leading order: $\mathbb E_\varphi[\cos^2\varphi'-\mathsf s]=\frac12-\frac12=0$ for every $\hat p$.
2. *The width formula (5.3)* was compared with a direct computation of level sets of $J_0+q$ (`code_A8/width_expansion.py`): for odd modes of size $10^{-2}$ and even modes of size $10^{-4}$ the difference is $7\cdot10^{-8}$, with $\max|\mathsf W-2j|=2\cdot10^{-4}$.
3. *The limit model* (independent normal $\zeta_i$, weight $\zeta_0^2$, constraint $2Q_e+\mathfrak Q(Q_o)\le\varepsilon$) was simulated (`code_A8/confined_model_mcmc.py`, output in the `.txt` file). For $\varepsilon=10^{-2},10^{-4},10^{-8},10^{-12}$, that is $K=6,12,18,24$, the mean of $H_2$ is $0$ within the errors, and the mean of $H_4$, averaged over $\varphi$, is $-1.51K^2$, $-0.73K^2$, $-0.71K^2$, $-0.68K^2$. With exactly $K$ confined modes and no other effects ($\zeta_0^2$ has a $\chi^2$ law with $K+3$ degrees of freedom) the values are $-0.83K^2$, $-0.72K^2$, $-0.68K^2$, $-0.65K^2$, and the limit is $-\frac7{12}K^2=-0.583K^2$.
4. *Sign.* The simulations in [T], Section 9.1, for $\rho\ge5.05$ give $b_\rho<0$ as well.
5. *Proportion of even modes.* The sign does not depend on the exact value of $\hat p$: $2\hat p^2-4\hat p+1<0$ for $1-\frac1{\sqrt2}<\hat p\le1$.

## 10. Match with sheet N088, and what stays open

The sheet: "That $b_\rho\ne0$ is not proved" and "Also open: whether $b_\rho\neq0$, and the behaviour of $b_\rho$ as $\rho\to\infty$." Theorem J proves $b_\rho<0$ for $\rho$ in an interval $(2j,\rho_1)$. For these $\rho$ the theorem on the sheet becomes unconditional: variance of exact order $n^2\log n$, central limit theorem, correlation with $h_n$ tending to $-1$. *Open:* $b_\rho\neq0$ for all $\rho>2j$; the behaviour for $\rho\to\infty$; the number of all components.

## 11. Novelty and credit

*Known.* The theorem of [T] (this project). The lead that $\rho\downarrow2j$ should give a negative coefficient with the factor $\frac{2p^2-4p+1}{32}K^2$: auditor C, `audit_hostile_C.md`, Section 3 (heuristic there). Quantitative stability of the isodiametric and the Faber–Krahn inequality is well known; Section 3 contains elementary proofs of what is needed.
*New as far as I can tell:* Theorem J and the Corollary. For the number of all nodal components, or of those of bounded size, I know of no other unconditional limit theorem for random spherical harmonics (searches on the sheets N088 and N096).

## 12. Steps an auditor should attack hardest

1. Lemma 4.1: the change from the marker $w_\gamma$ of [T] to the critical point, and the uniformity of the constant in (6.1) of [T] for $\rho\downarrow2j$.
2. Lemma 5.2: the a priori estimate near the boundary ($\beta=L^{-3}$, $\varkappa=L^{5/2}$, modes $k>\varkappa$ controlled by $\mathcal G'$, also for $\zeta_0$ as small as $e^{-L^2}$).
3. (6.1): the use of the Brunn–Minkowski inequality and of the rotation invariance.
4. Lemma 6.2(b): the shrinking of the odd modes in $\mathcal X$; $n_{\mathcal X}\log\log K=o(K)$; the logarithm from $\Pi_>$.
5. Lemma 7.1: anti-concentration at all scales $\eta$, not only at the scale of the error terms, because (7.1) is a statement on derivatives.
6. Lemma 7.3: that all sums over the free modes are small compared with $\mathcal N$, although $\mathcal N$ is smaller than every power of $\varepsilon$.

## 13. Proposed sheet text for N088 (LaTeX)

```latex
\textbf{Theorem (the smallest components).} Let $\nu_\rho(0)$ be the density of the components of diameter at most $\rho$ of the nodal set of the random
plane wave. As $\rho\downarrow2j$, with $\varepsilon=\rho-2j$,
\[
b_\rho=-\Bigl(\frac7{48}+o(1)\Bigr)\Bigl(\frac{\log(1/\varepsilon)}{\log\log(1/\varepsilon)}\Bigr)^2\nu_\rho(0).
\]
In particular there is $\rho_1>2j$ with $b_\rho<0$ for $2j<\rho<\rho_1$. For these $\rho$, $\operatorname{Var}N_\rho(f_n)\sim576\,b_\rho^2\,n^2\log n$, and
$N_\rho(f_n)$ is asymptotically normal, without further conditions.

\emph{Idea.} A component of diameter $2j+\varepsilon$ is nearly a circle around a critical point. In the Fourier--Bessel modes about this point the even modes $k$
with $J_k(j)\gtrsim\varepsilon$ and the odd ones with $J_k(j)\gtrsim\sqrt\varepsilon$ must be small; their number $K$ tends to infinity, and two thirds of them are
even. The other modes are free and do not contribute to $b_\rho$. The coefficient of $T^4$ is then $K^2/32$ times $2p^2-4p+1$ with $p=\frac23$, which is negative.
```
