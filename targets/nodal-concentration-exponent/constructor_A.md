Curated by Paata Ivanisvili

# The optimal exponent in the exponential concentration of the number of nodal components of random spherical harmonics is $1$ (N087)

Constructor A. Started Tuesday 22 December 2026, 01:55 PT.

**Status: PROVED (audit and blind reconstruction pending).** In the theorem of Nazarov and Sodin, $\mathbb P\{|N(f_n)/n^2-a|>\varepsilon\}\le C(\varepsilon)e^{-c(\varepsilon)n}$, one can take $c(\varepsilon)=c\,\varepsilon/\log^{5/2}(1/\varepsilon)$, and one cannot take $c(\varepsilon)$ larger than $C\varepsilon$. So the optimal exponent of $\varepsilon$ is $p_*=1$. This answers the question of the sheet completely, up to the logarithmic factor.
**Not claimed:** that $c(\varepsilon)=c\varepsilon$ is admissible (the logarithm is not removed); bounds that are uniform in $n$ (the upper bound is for $n\ge n_0(\varepsilon)$, which is what the theorem of Nazarov and Sodin requires).

---

## 1. Claims

*Notation.* $f_n$ is the random spherical harmonic of degree $n$: the centred Gaussian random function on the unit sphere $\mathbb S^2$ with covariance $P_n(\cos\angle(x,y))$. $N(f_n)$ is the number of connected components of $\{f_n=0\}$, and $a=\lim_{n\to\infty}n^{-2}\mathbb EN(f_n)>0$ (Nazarov–Sodin).

> **Theorem 1.** There are absolute constants $c,\varepsilon_0>0$, and for every $\varepsilon\in(0,\varepsilon_0]$ there is $n_0(\varepsilon)$, such that for $n\ge n_0(\varepsilon)$
> $$\mathbb P\Big\{\Big|\frac{N(f_n)}{n^2}-a\Big|>\varepsilon\Big\}\le2\exp\Big(-\frac{c\,\varepsilon}{\log^{5/2}(1/\varepsilon)}\,n\Big).$$
>
> **Theorem 2.** There are absolute constants $C,\varepsilon_0>0$, and for every $\varepsilon\in(0,\varepsilon_0]$ there is $n_0(\varepsilon)$, such that for $n\ge n_0(\varepsilon)$
> $$\mathbb P\Big\{\frac{N(f_n)}{n^2}<a-\varepsilon\Big\}\ge\exp(-C\varepsilon n).$$
>
> **Corollary 3.** Let $p_*$ be the infimum of all $p$ for which there is $c_0>0$ such that for every $\varepsilon\in(0,1)$, with some $C(\varepsilon)<\infty$, $\mathbb P\{|N(f_n)/n^2-a|>\varepsilon\}\le C(\varepsilon)e^{-c_0\varepsilon^pn}$ for all $n$. Then $p_*=1$.

Theorem 1 follows from an estimate for the change of the mean under a change of the law. $H(Q|P)=\int\log\frac{dQ}{dP}dQ$ is the relative entropy, $P$ the law of $f_n$, $\mathbb E_Q$ the mean with respect to $Q$.

> **Theorem 4.** There are absolute constants $C,\eta_0>0$, and for every $\eta\in(0,\eta_0]$ there is $n_1(\eta)$, such that for $n\ge n_1(\eta)$ and all probability measures $Q$ on the space of spherical harmonics of degree $n$ with $H(Q|P)\le\eta\,(2n+1)$
> $$|\mathbb E_QN-\mathbb E_PN|\le C\,\eta\,\log^{5/2}(1/\eta)\;n^2 .$$

## 2. Claim ledger and idea

| Claim | Tag |
|---|---|
| Section 3: averaging identities, local entropies, second-order entropy inequality (Proposition 3.4) | [proved] |
| Section 4: local functionals for the components of diameter about $L$; truncations under $Q$ | [proved] |
| Theorem 4 and Theorem 1 (Section 5) | [proved] |
| Theorem 2 (Section 6) | [proved] |
| $c(\varepsilon)=c\varepsilon$ admissible? | [open] |

*Idea for Theorem 1.* If a deviation of size $\varepsilon$ has probability $e^{-\eta D}$, $D=2n+1$, then the conditional law $Q$ has relative entropy $\eta D$ and changes the mean of $N/n^2$ by at least $\varepsilon$. So one needs an upper bound for the change of the mean in terms of the entropy. The number of components of diameter about $L/n$ is $n^2$ times the average $G$ over the sphere of a local functional $F$ of about $L$ modes. (i) *First order.* The average over $x$ of the relative entropy of the law of $d$ modes at $x$ is at most $d\eta$. With Pinsker's inequality this gives $|\mathbb E_QG-\mathbb E_PG|\le C\sqrt{d\eta}$ and the exponent $p=2$. (ii) *Second order.* For $N$ the chaoses of order $1$ and $2$ vanish, by symmetry and scaling. Represent $Q$ by a Brownian motion with drift $u_t$, $\frac12\mathbb E\int|u_t|^2=H(Q|P)$ (Föllmer), and let $M_t$ be the martingale of $G$ under $P$. Then $\mathbb E_QG-\mathbb E_PG=\int\mathbb E\langle\nabla M_t,u_t\rangle dt$. The gradient $\nabla M_t$ and the Hessian $\nabla^2M_t$ vanish at $t=0$; along the process they are driven by the drift, up to third-order terms which are negligible for $n\to\infty$. Because of the averaging over the sphere, $\mathbb E|\nabla M_t|^2\lesssim\frac{d^2\eta}{D(1-t)}\sup|F|^2$, and Cauchy–Schwarz gives $|\mathbb E_QG-\mathbb E_PG|\lesssim d\,\sup|F|\,\eta$, up to a logarithm: *linear* in $\eta$. $F$ need not be smooth. For components of size $L$ one has $d\approx L$, and $\sup|F|\approx L^{-1}$ after a truncation. So each of the $\log(1/\eta)$ dyadic scales $L\le1/\eta$ contributes $O(\eta)$ up to logarithms, and there are at most $C\eta n^2$ components of diameter larger than $1/(\eta n)$.

*Idea for Theorem 2.* Multiply the variance of the harmonics that are concentrated near one great circle by $C/\varrho$. This costs relative entropy $C\varrho n$, and it destroys most of the nodal components in the $\varrho$-neighbourhood of this circle, because the field becomes a small perturbation of a plane wave there.

---

## 3. Averages over the sphere and relative entropy

*Conventions.* $n$ is large, $D=2n+1$. $\nu=\sqrt{n(n+1)}$, $X=\{x\in\mathbb R^3:|x|=\nu\}$ with geodesic distance $d(\cdot,\cdot)$ and area $dx$, $f(x)=f_n(x/\nu)$, so $\Delta f=-f$ on $X$. $H$ is the *real* space of spherical harmonics of degree $n$ on $X$ with the inner product whose reproducing kernel is $K(x,y)=P_n(\cos(d(x,y)/\nu))$; $\dim H=D$, and $f$ is a standard Gaussian vector in $H$, with law $P$. $\gamma_m$ is the standard Gaussian measure on $\mathbb R^m$. $C,c$ are absolute positive constants.

*Modes.* For $x\in X$ and a unit tangent vector $e$ at $x$ let $a_k=a_k(x,e)$, $|k|\le n$, be the modes of $f$ at $x$: $f=\sum_ka_kE_k$ with $E_k=\lambda_k(r)e^{ik\varphi}$ as in Section 3 of `targets/nodal-variance-cubic/constructor_A.md`; $\mathbb E_Pa_k\overline{a_l}=\delta_{kl}$, $a_{-k}=(-1)^k\overline{a_k}$. For $K\ge0$ let $d=2K+1$ and let
$$\Pi_x=\Pi_{x,e}^{(K)}:H\to\mathbb R^d$$
be the map that sends $f$ to its real coordinates $(a_0,\sqrt2\operatorname{Re}a_k,\sqrt2\operatorname{Im}a_k)_{1\le k\le K}$. So $\Pi_x\Pi_x^*=I_d$. We write $\operatorname{avg}_x$ for the average over $x\in X$ and $e$ with respect to the normalized invariant measure (the Haar measure of $SO(3)$). Since $\operatorname{avg}_x\Pi_x^*\Pi_x$ commutes with $SO(3)$ and $H$ is irreducible,
$$\operatorname{avg}_x\Pi_x^*\Pi_x=\frac dD\,I_H,\qquad\operatorname{avg}_x|\Pi_xh|^2=\frac dD|h|^2,\qquad\operatorname{avg}_x|a_k(x)|^2=\frac{|f|^2}D . \tag{3.1}$$

**Lemma 3.1 (averaging).** Let $v_x\in\mathbb R^d$ and $A_x\in\mathbb R^{d\times d}$ depend measurably and boundedly on $(x,e)$. Then
$$\big|\operatorname{avg}_x\Pi_x^*v_x\big|^2\le\frac dD\operatorname{avg}_x|v_x|^2,\qquad\big\|\operatorname{avg}_x\Pi_x^*A_x\Pi_x\big\|_{HS}^2\le\frac dD\operatorname{avg}_x\|A_x\|_{HS}^2 .$$

*Proof.* For $|w|=1$, $\langle w,\operatorname{avg}\Pi_x^*v_x\rangle=\operatorname{avg}\langle\Pi_xw,v_x\rangle\le(\operatorname{avg}|\Pi_xw|^2)^{1/2}(\operatorname{avg}|v_x|^2)^{1/2}$; use (3.1). For $\|B\|_{HS}=1$, $\operatorname{tr}(B^*\operatorname{avg}\Pi_x^*A_x\Pi_x)\le(\operatorname{avg}\|\Pi_xB\Pi_x^*\|_{HS}^2)^{1/2}(\operatorname{avg}\|A_x\|^2_{HS})^{1/2}$, and $\operatorname{avg}\|\Pi_xB\Pi_x^*\|_{HS}^2\le\operatorname{avg}\|\Pi_xB\|_{HS}^2=\operatorname{tr}(B^*\operatorname{avg}(\Pi_x^*\Pi_x)B)=\frac dD$. $\square$

*The Föllmer drift.* Let $Q$ be a probability measure on $H$ with $H(Q|P)<\infty$. There are a Brownian motion $(B_t)_{0\le t\le1}$ in $H$ and an adapted process $(u_t)$ such that
$$X_t=B_t+\int_0^tu_s\,ds,\qquad X_1\sim Q,\qquad H(Q|P)=\frac12\,\mathbb E\int_0^1|u_t|^2dt .\tag{3.2}$$
Conversely, for a Brownian motion $B'$ in $\mathbb R^m$ and an adapted process $u'$ with $\mathbb E\int|u'_t|^2dt<\infty$, $H(\operatorname{law}(B_1'+\int_0^1u_t'dt)\,|\,\gamma_m)\le\frac12\mathbb E\int_0^1|u_t'|^2dt$. (H. Föllmer 1985; see J. Lehec, *Representation formula for the entropy and functional inequalities*, Ann. Inst. H. Poincaré Probab. Stat. 49 (2013) 885–899.)

**Lemma 3.2 (local entropies).** Let $H(Q|P)\le\eta D$ and let $Q_x$ be the law of $\Pi_xf$ under $Q$. Then $\operatorname{avg}_xH(Q_x|\gamma_d)\le d\,\eta$. If $\Phi:\mathbb R^d\to[0,\infty)$ is measurable and $\theta>0$, then $\operatorname{avg}_x\mathbb E_Q\Phi(\Pi_xf)\le\frac1\theta\big(\log\int e^{\theta\Phi}d\gamma_d+d\eta\big)$. If $\mathcal B\subset\mathbb R^d$ is measurable with $\gamma_d(\mathcal B)\le p<1$, then
$$\operatorname{avg}_xQ(\Pi_xf\in\mathcal B)\le\frac2{\log(1/p)}\big(\sqrt p+d\eta\big).$$

*Proof.* $\Pi_xX_1=\Pi_xB_1+\int\Pi_xu_tdt$, and $\Pi_xB$ is a Brownian motion in $\mathbb R^d$, adapted to the same filtration. So $H(Q_x|\gamma_d)\le\frac12\mathbb E\int|\Pi_xu_t|^2dt$. Average over $x$ and use (3.1) and (3.2). (This is a case of the geometric Brascamp–Lieb inequality in the entropic form of E. Carlen and D. Cordero-Erausquin.) The second claim is the Gibbs variational inequality $\theta\int\Phi\,dq\le H(q|\gamma_d)+\log\int e^{\theta\Phi}d\gamma_d$ for $q=Q_x$. For the third one take $\Phi=\mathbf 1_{\mathcal B}$, $\theta=\frac12\log\frac1p$: $\log\int e^{\theta\Phi}d\gamma_d\le p\,e^\theta=\sqrt p$. $\square$

**Lemma 3.3.** For $x,y\in X$ let $t_{xy}=\Pi_x\Pi_y^*$ and $\tau_3=\operatorname{avg}_x\operatorname{avg}_y\|t_{xy}\|_{op}^3$. If $K^2\le n$, then $D\,\tau_3\le CK^3n^{-1/2}$.

*Proof.* $\|t_{xy}\|_{op}\le\min(1,C_1K\,(\nu\sin\frac{d(x,y)}\nu)^{-1/2})$ by Lemma 3.2 and Corollary 3.3 of `targets/nodal-variance-cubic/constructor_A.md` (the operator norm of the correlation matrix of the modes). So $\operatorname{avg}_y\|t_{xy}\|^3\le\frac C{n^2}\int_0^{Cn}\min(1,\frac{K^2}r)^{3/2}r\,dr\le\frac C{n^2}(K^4+K^3\sqrt n)$. $\square$

**Proposition 3.4 (second-order entropy inequality).** Let $F:\mathbb R^d\to\mathbb R$ be measurable and even, $|F|\le M$, $0<s_0\le\frac12$,
$$\bar F(a)=\int F(a+\sqrt{s_0}\,z)\,d\gamma_d(z),\qquad\bar G(h)=\operatorname{avg}_x\bar F(\Pi_xh)\quad(h\in H).$$
Let $\varpi=\int\bar F(z)(|z|^2-d)\,d\gamma_d(z)$. Then for every $Q$ with $H(Q|P)\le\eta D$
$$|\mathbb E_Q\bar G-\mathbb E_P\bar G|\le C\Big(\sqrt\eta\,|\varpi|+M\sqrt{\eta\,D\tau_3\,\ell_0}+M\,d\,\eta\sqrt{\ell_0}\Big),\qquad\ell_0=\log\frac2{s_0}.$$

*Proof.* Let $B,u,X$ be as in (3.2), and for $0\le t\le1$ let $\sigma_t=1-t+s_0$ and
$$M_t(h)=\mathbb E\,\bar G\big(h+\sqrt{1-t}\,Z\big)=\operatorname{avg}_xF_t(\Pi_xh),\qquad F_t(a)=\int F(a+\sqrt{\sigma_t}\,z)\,d\gamma_d(z),$$
$Z$ a standard Gaussian vector in $H$. $M$ is smooth with bounded derivatives, $\partial_tM_t+\frac12\Delta M_t=0$, $M_1=\bar G$, $M_0(0)=\mathbb E_P\bar G$. The chaos expansion of $z\mapsto F(a+\sqrt{\sigma}z)$ gives, for the tensors of the derivatives of order $j$ with the Hilbert–Schmidt norm,
$$\|\nabla^jF_t(a)\|_{HS}\le\sqrt{j!}\,\sigma_t^{-j/2}M\qquad(j=1,2,3). \tag{3.3}$$
(The components are $\sigma^{-j/2}\int F(a+\sqrt\sigma z)\mathsf H_{i_1\dots i_j}(z)d\gamma_d$ with Hermite polynomials, and $\sum(\cdot)^2=j!$ times the square of the norm of the chaos component of order $j$.) The derivatives of $M_t$ are $\nabla M_t=\operatorname{avg}\Pi_x^*\nabla F_t(\Pi_x\cdot)$, $\nabla^2M_t=\operatorname{avg}\Pi_x^*\nabla^2F_t(\Pi_x\cdot)\Pi_x$, $\nabla^3M_t[u]=\operatorname{avg}\Pi_x^*\big(\nabla^3F_t(\Pi_x\cdot)[\Pi_xu]\big)\Pi_x$. By Lemma 3.1, (3.1) and (3.3), for $u\in H$,
$$|\nabla^2M_t\,u|^2\le\frac dD\operatorname{avg}_x|\nabla^2F_t\,\Pi_xu|^2\le\frac{2M^2}{\sigma_t^2}\frac{d^2}{D^2}|u|^2,\qquad\|\nabla^3M_t[u]\|_{HS}^2\le\frac{6M^2}{\sigma_t^3}\frac{d^2}{D^2}|u|^2, \tag{3.4}$$
$$\|\nabla^3M_t\|_{HS}^2=\operatorname{avg}_x\operatorname{avg}_y\big\langle\nabla^3F_t(\Pi_x\cdot),\,t_{xy}^{\otimes3}\,\nabla^3F_t(\Pi_y\cdot)\big\rangle\le\frac{6M^2}{\sigma_t^3}\,\tau_3 . \tag{3.5}$$
Let $y_1(t)=\mathbb E|\nabla M_t(X_t)|^2$, $y_2(t)=\mathbb E\|\nabla^2M_t(X_t)\|_{HS}^2$, $e_t=\mathbb E|u_t|^2$; so $\int_0^1e_tdt\le2\eta D$. All derivatives of $M$ solve the backward heat equation, so by Itô's formula $dM_t(X_t)=\langle\nabla M_t,dB_t+u_tdt\rangle$, $d\nabla M_t(X_t)=\nabla^2M_t(dB_t+u_tdt)$, $d\nabla^2M_t(X_t)=\nabla^3M_t[dB_t+u_tdt]$, and
$$y_1'=y_2+2\,\mathbb E\langle\nabla M_t,\nabla^2M_tu_t\rangle,\qquad y_2'=\mathbb E\|\nabla^3M_t\|_{HS}^2+2\,\mathbb E\langle\nabla^2M_t,\nabla^3M_t[u_t]\rangle .$$
If $y'\le\alpha+2\beta\sqrt y$ with $\alpha,\beta\ge0$, then $\sqrt{y(t)}\le(y(0)+\int_0^t\alpha)^{1/2}+\int_0^t\beta$. With (3.4), (3.5), $\int_0^t\sigma_s^{-3}ds\le\frac1{2\sigma_t^2}$ and the Cauchy–Schwarz inequality in $s$,
$$\sqrt{y_2(t)}\le\Big(y_2(0)+\frac{3M^2\tau_3}{\sigma_t^2}\Big)^{1/2}+\sqrt6M\frac dD\Big(\frac1{2\sigma_t^2}\Big)^{1/2}(2\eta D)^{1/2},\quad\text{so}\quad y_2(t)\le C\Big(y_2(0)+\frac{M^2}{\sigma_t^2}\Big(\tau_3+\frac{d^2\eta}D\Big)\Big).$$
Since $F$ is even, $\nabla M_0(0)=0$, $y_1(0)=0$. With $\int_0^t\sigma_s^{-2}ds\le\sigma_t^{-1}$,
$$\sqrt{y_1(t)}\le\Big(\int_0^ty_2\Big)^{1/2}+\sqrt2M\frac dD\,\sigma_t^{-1/2}(2\eta D)^{1/2},\quad\text{so}\quad y_1(t)\le C\Big(y_2(0)+\frac{M^2}{\sigma_t}\Big(\tau_3+\frac{d^2\eta}D\Big)\Big).$$
Finally $\int_0^1\sigma_t^{-1}dt\le\ell_0$ and
$$|\mathbb E_Q\bar G-\mathbb E_P\bar G|=\Big|\int_0^1\mathbb E\langle\nabla M_t(X_t),u_t\rangle dt\Big|\le\Big(\int_0^1y_1\Big)^{1/2}(2\eta D)^{1/2}\le C\Big((\eta D\,y_2(0))^{1/2}+M\big(\eta D\tau_3\ell_0\big)^{1/2}+M\,d\,\eta\,\ell_0^{1/2}\Big).$$
It remains to compute $y_2(0)=\|\nabla^2M_0(0)\|_{HS}^2$. $\nabla^2M_0(0)=\mathbb E\nabla^2\bar G(Z)$ commutes with $SO(3)$, because $\bar G$ is invariant; so it is $bI_H$ with $Db=\mathbb E\Delta\bar G(Z)=\mathbb E\,\bar G(Z)(|Z|^2-D)=\operatorname{avg}_x\mathbb E\bar F(\Pi_xZ)(|\Pi_xZ|^2-d)=\varpi$. Hence $y_2(0)=Db^2=\varpi^2/D$. $\square$

(That $\bar G$ is invariant under $SO(3)$ is clear from the average over $x$ and $e$.)

---

## 4. Components of diameter about $L$: truncations

In this section $0<\eta\le\eta_0$ with a small absolute $\eta_0\le e^{-1}$, $\ell=\log(1/\eta)\ge1$, $L$ is a power of $2$ with $1\le L\le2/\eta$, $n\ge n_1(\eta)$ is large, and $Q$ is a probability measure on $H$ with $H(Q|P)\le\eta D$. The choice $Q=P$ is allowed. References "[C, …]" are to `targets/nodal-variance-cubic/constructor_A.md`.

*The functional $\psi^L$.* As in [C, Section 4], a closed nodal curve of $u$ is a component $\gamma$ of $\{u=0\}$ that is a smooth Jordan curve with $\nabla u\neq0$ on $\gamma$; $\chi_1=\chi$ and $\chi_L=\chi(\cdot/L)-\chi(2\cdot/L)$, where $\chi$ is $1$ on $[0,1]$, $0$ on $[2,\infty)$ and linear between; and
$$\psi_x^L(u)=\sum_\gamma\chi_L(\operatorname{diam}\gamma)w_\gamma^L(x),\qquad w^L_\gamma(x)=\frac{(1-d(x,\gamma)/L)_+}{\int_X(1-d(z,\gamma)/L)_+dz}\le\frac C{L^2} .$$
Only curves $\gamma\subset B(x,3L)$ with $\frac L2<\operatorname{diam}\gamma<2L$ (for $L=1$: $\operatorname{diam}\gamma<2$) contribute; $0\le\psi_x^L\le C$; $\psi^L$ is equivariant under isometries, and $\psi_x^L(tu)=\psi_x^L(u)$ for real $t\ne0$ [C, Lemma 4.3].

**Lemma 4.1.** There are an absolute $J$ and, for every $(x,e)$, points $q_j=q_j(x,e)\in B(x,4L)$ and complete geodesics $\mathbf c_j$ with $\mathbf c_j(0)=q_j$, $1\le j\le J$, depending equivariantly on $(x,e)$, such that for every $u\in H\setminus\{0\}$
$$\psi_x^L(u)\le\frac C{L^2}\big(L+W_x(u)\big),\qquad W_x(u)=\sum_{j\le J}\Big(\log^+S_j+\log^-|u(q_j)|\Big),\qquad S_j=e^{-16L}\sup_{t\in\mathbb C,|t|\le16L}|u(\mathbf c_j(t))| ,$$
and $\operatorname{avg}_xS_j(u)^2\le CL^2|u|^2/D$.

*Proof.* For $L=1$, $\psi^L\le C$. Let $L\ge2$. The lines $\{y_1=\frac{iL}4\}$ and $\{y_2=\frac{iL}4\}$, $|i|\le12$, cut the disc $|y|<3L$ of $\mathbb R^2$ into pieces of diameter at most $\frac{\sqrt2}4L<\frac L2$. Let $\mathbf c_j$ be the geodesics on $X$ which start at the images under $\exp_x$ (in the frame $e$) of the points of these lines nearest to $0$, in the corresponding directions. For $n\ge n_1(\eta)$ they are so close to the images of the lines that a connected subset of $B(x,3L)$ of diameter $>\frac L2$ meets one of the arcs $\mathbf c_j([-8L,8L])$. So the number of curves that contribute to $\psi_x^L(u)$ is at most the number of zeros of the functions $h_j(t)=u(\mathbf c_j(t))$ on $[-8L,8L]$. $h_j$ is entire, and by Jensen's formula it has at most $\frac1{\log2}\log\big(\sup_{|t|\le16L}|h_j|/|h_j(0)|\big)\le C(L+\log^+S_j+\log^-|u(q_j)|)$ zeros in $|t|\le8L$. For fixed $t\in\mathbb C$, $h_j(t)=\langle u,\mathbf k\rangle$ with a vector $\mathbf k$ of the complexification of $H$, $|\mathbf k|^2=P_n(\cosh\frac{2\operatorname{Im}t}\nu)\le e^{2|\operatorname{Im}t|}$, and by irreducibility $\operatorname{avg}_x|h_j(t)|^2=|\mathbf k|^2|u|^2/D$. Since $|h_j|^2$ is subharmonic, $S_j^2\le e^{-32L}\frac1\pi\int_{|t|\le16L+1}|h_j(t)|^2dt$; the last claim follows. $\square$

**Lemma 4.2 (large values).** There is an absolute $A$ such that with $\hat\psi_x^L=\min(\psi_x^L,A\ell/L)$: $\ \mathbb E_Q\operatorname{avg}_x(\psi_x^L-\hat\psi_x^L)\le C\eta$.

*Proof.* If $\psi_x^L>A\ell/L$, then by Lemma 4.1 $W_x\ge\kappa\ell L$ with $\kappa=\frac AC-1$, so $L\le W_x$ (if $\kappa\geq1$) and $\psi_x^L-\hat\psi_x^L\le\frac{2C}{L^2}W_x\mathbf 1\{W_x\ge\kappa\ell L\}$. $W_x$ is a sum of $2J$ non-negative terms $w_i$; so $W_x\mathbf 1\{W_x\ge\kappa\ell L\}\le2J\sum_iw_i\mathbf 1\{w_i\ge\kappa_1\ell L\}$, $\kappa_1=\frac\kappa{2J}$. Choose $A$ with $\kappa_1\ge3$.
*Terms $\log^-|f(q_j)|$.* The point $q_j(x,e)$ is uniformly distributed on $X$ under $\operatorname{avg}$. By Lemma 3.2 with $K=0$, $\theta=\frac12$ and $\Phi(z)=\log^-|z|\,\mathbf 1\{\log^-|z|\ge\kappa_1\ell L\}$,
$$\mathbb E_Q\operatorname{avg}_x\Phi(f(q_j))\le2\Big(\int_{|z|\le\eta^{\kappa_1L}}|z|^{-1/2}d\gamma_1(z)+\eta\Big)\le C(\eta^{\kappa_1L/2}+\eta)\le C\eta .$$
*Terms $\log^+S_j$.* If $S\ge e^T$, then $\log S\le S\le e^{-T}S^2$. So the mean is at most $\eta^{\kappa_1L}\,\mathbb E_Q\operatorname{avg}_xS_j(f)^2\le CL^2\eta^{3L}\,\mathbb E_Q|f|^2/D$. By the Gibbs inequality $\mathbb E_Q|f|^2\le4(\log\mathbb E_Pe^{|f|^2/4}+\eta D)\le CD$, and $L^2\eta^{3L}\le C\eta$. $\square$

*Truncation of the modes.* Let $C_3$ be a large absolute constant,
$$K=\lceil C_3(L+\ell)\rceil,\qquad d=2K+1\le C(L+\ell),\qquad\beta_0=\eta^{20},\qquad s_0=\beta_0^{20},\qquad B=B(x,4L+4).$$
For $a\in\mathbb R^d$ let $u_a=\Pi_x^*a$, the solution with the modes $a$ of order $\le K$ at $x$ and no others; $f=u_{\Pi_xf}+f_{>K}$. Let $f'_{>K}$ be the part $\sum_{|k|>K}a_k'E_k$ of an independent copy $f'$ of $f$ (under $P$), and
$$F(a)=\mathbb E'\,\hat\psi_x^L(u_a+f'_{>K}),\qquad a\in\mathbb R^d .$$
By invariance $F$ does not depend on $(x,e)$; it is even, and $0\le F\le A\ell/L$. $\bar F(a)=\int F(a+\sqrt{s_0}z)d\gamma_d(z)$ as in Proposition 3.4. By [C, proof of Corollary 4.5], if $C_3$ is large,
$$\|E_k\|_{C^2(B)}\le C8^{-|k|}\quad(|k|>K),\qquad\text{so}\quad\|f_{>K}\|_{C^2(B)}^2\le C8^{-K}\sum_{|k|>K}8^{-|k|}|a_k|^2,\quad\mathbb E_Q\operatorname{avg}_x\|f_{>K}\|^2_{C^2(B)}\le C64^{-K}, \tag{4.1}$$
by (3.1) and $\mathbb E_Q|f|^2\le CD$. Let $\mathcal N\subset\mathbb R^d$ be the set of the $a$ with
$$\inf_{B(x,3L+2)}\big(|u_a|+|\nabla u_a|\big)<\beta_0\quad\text{or}\quad\|u_a\|_{C^2(B)}>\beta_0^{-1/10}.$$

**Lemma 4.3.** (a) $\gamma_d(\mathcal N)\le\eta^5$. (b) If $a\notin\mathcal N$ and $v$ is a $C^2$ function with $\|v\|_{C^2(B)}\le\beta_0^4$, then $|\hat\psi_x^L(u_a+v)-\hat\psi_x^L(u_a)|\le C\beta_0$.

*Proof.* (a) If the first inequality holds at $z$ and the second one does not, then $|u_a|,|\nabla u_a|\le3\beta_0$ at a point $z'$ of a net of $B(x,3L+2)$ with spacing $\beta_0^{1.1}$, which has at most $CL^2\beta_0^{-2.2}$ points. Under $\gamma_d$ the vector $(u_a,\nabla u_a)(z')$ is Gaussian with a covariance close to $\operatorname{diag}(1,\frac12,\frac12)$ (by (4.1) for $P$). So the probability is at most $CL^2\beta_0^{-2.2}\beta_0^3\le C\eta^{-2}\eta^{16}$. The second inequality has probability at most $CL^2\exp(-c\beta_0^{-1/5})$. (b) is the deformation argument of [C, Lemma 4.4]: on $\{u_a+sv=0\}\cap B(x,3L+2)$ we have $|u_a|\le\beta_0^4$, hence $|\nabla(u_a+sv)|\ge\frac{\beta_0}2$, so the zero sets move with speed at most $2\beta_0^3$; the diameters of the closed nodal curves and their distances to $x$ change by at most $C\beta_0^3$, there are at most $CL^2$ relevant curves of $u_a$ by [C, Lemma 4.2], and each summand changes by at most $CL^{-3}\beta_0^3$. Taking the minimum with $A\ell/L$ does not increase differences. $\square$

**Lemma 4.4.** $\mathbb E_Q\operatorname{avg}_x\big|\hat\psi_x^L(f)-\bar F(\Pi_xf)\big|\le C\big(1+\frac\ell L\big)\eta$.

*Proof.* Let $a=\Pi_xf$. If $a\notin\mathcal N$ and $\|f_{>K}\|_{C^2(B)}\le\beta_0^4$, then $|\hat\psi_x^L(f)-\hat\psi_x^L(u_a)|\le C\beta_0$. If $a\notin\mathcal N$, then, since $\bar F(a)=\mathbb E\hat\psi^L_x(u_a+\sqrt{s_0}u_z+f'_{>K})$ with $z\sim\gamma_d$, also
$$|\bar F(a)-\hat\psi_x^L(u_a)|\le C\beta_0+\frac{A\ell}L\,\mathbb P\big(\|\sqrt{s_0}u_z+f'_{>K}\|_{C^2(B)}>\beta_0^4\big).$$
The last probability is at most $CL^2\exp(-c\beta_0^{-12})+C\beta_0^{-8}64^{-K}\le\eta^5$ if $C_3$ is large. In all cases the difference is at most $\frac{A\ell}L$. So the left side is at most
$$C\beta_0+C\eta^5+\frac{2A\ell}L\Big(\operatorname{avg}_xQ(\Pi_xf\in\mathcal N)+\operatorname{avg}_xQ\big(\|f_{>K}\|_{C^2(B)}>\beta_0^4\big)\Big).$$
By Lemma 3.2 with $p=\eta^5$ the first average is at most $\frac2{5\ell}(\eta^{5/2}+d\eta)\le C\frac{L+\ell}\ell\eta$. By (4.1) and Chebyshev's inequality the second one is at most $C\beta_0^{-8}64^{-K}\le\eta^5$. $\square$

**Lemma 4.5.** $\varpi=\int\bar F(z)(|z|^2-d)\,d\gamma_d(z)$ satisfies $|\varpi|\le\eta^2$.

*Proof.* Let $z,z'\sim\gamma_d$ be independent and $y=(z+\sqrt{s_0}z')/\sqrt{1+s_0}\sim\gamma_d$. Then $\mathbb E[|z|^2-d\,|\,y]=\frac{|y|^2-d}{1+s_0}$, so $(1+s_0)\varpi=\mathbb E\,F(\sqrt{1+s_0}\,y)(|y|^2-d)$. Let $f=u_y+f'_{>K}$; under the product measure it has the law $P$, and $\Pi_xf=y$. By the definition of $F$ and the scaling invariance $\hat\psi_x^L(tu)=\hat\psi_x^L(u)$,
$$(1+s_0)\varpi=\mathbb E\,\hat\psi_x^L(f)(|\Pi_xf|^2-d)+\mathbb E\big(\hat\psi_x^L(\tilde f)-\hat\psi_x^L(f)\big)(|\Pi_xf|^2-d),\qquad\tilde f=f-\big(1-(1+s_0)^{-1/2}\big)f_{>K}.$$
*First term.* $|\Pi_xf|^2-d=\sum_{|k|\le K}(|a_k|^2-1)$. Let $\hat\sigma_k=\mathbb E_P\hat\psi_x^L(f)(|a_k|^2-1)$. $\sum_{|k|\le n}\hat\sigma_k=\mathbb E_P\hat\psi_x^L(f)(|f|^2-D)=0$, because $\hat\psi^L_x(f)$ is a function of $f/|f|$. By [C, Corollary 4.5], which holds for $\hat\psi^L$ as well, $|\hat\sigma_k|\le C2^{-|k|/12}$ for $|k|>K$. So the first term is $-\sum_{|k|>K}\hat\sigma_k=O(2^{-K/12})$. *Second term.* By [C, Lemma 4.4] with $\varepsilon=2^{-K}$ and (4.1), $\|\hat\psi_x^L(\tilde f)-\hat\psi_x^L(f)\|_{L^2(P)}^2\le C(4^K64^{-K}+L^22^{-K/5})\le C2^{-K/6}$, and $\||\Pi_xf|^2-d\|_2=\sqrt{2d}$. Altogether $|\varpi|\le C\sqrt K\,2^{-K/12}\le\eta^2$ if $C_3$ is large. $\square$

---

## 5. Proof of Theorems 4 and 1

**Proposition 5.1.** For $L\le2/\eta$ and $n\ge n_1(\eta)$: $\ \big|\mathbb E_Q\operatorname{avg}_x\psi_x^L-\mathbb E_P\operatorname{avg}_x\psi_x^L\big|\le C\big(\ell+\frac{\ell^2}L\big)\sqrt\ell\,\eta$.

*Proof.* By Lemmas 4.2 and 4.4, for $Q$ and for $P$, we may replace $\psi_x^L$ by $\bar F(\Pi_xf)$ with an error $C(1+\frac\ell L)\eta$. Apply Proposition 3.4 with $M=A\ell/L$. Here $\ell_0=\log\frac2{s_0}\le C\ell$, $|\varpi|\le\eta^2$, $Md\le C\ell(1+\frac\ell L)$, and $D\tau_3\le CK^3n^{-1/2}$ (Lemma 3.3), where $K\le C/\eta$; so $M\sqrt{\eta D\tau_3\ell_0}\le\eta$ for $n\ge n_1(\eta)$. $\square$

*Proof of Theorem 4.* Let $L_1$ be the power of $2$ with $\frac1\eta\le L_1<\frac2\eta$. $Q$-almost surely ($Q\ll P$) $0$ is a regular value of $f$, all components of $\{f=0\}$ are closed nodal curves, and
$$N(f_n)=\sum_{L\le L_1}\int_X\psi_x^L(f)\,dx+N_>,\qquad0\le N_>\le\#\{\gamma:\operatorname{diam}\gamma>L_1\}\le\frac{2\pi\nu n}{2L_1}\le C\eta n^2,$$
because the total length of $\{f=0\}$ on $X$ is at most $2\pi\nu n$ [C, proof of Theorem A]. By Proposition 5.1
$$|\mathbb E_QN-\mathbb E_PN|\le|X|\sum_{L\le L_1}C\Big(\ell+\frac{\ell^2}L\Big)\sqrt\ell\,\eta+C\eta n^2\le C\ell^{5/2}\eta\,n^2,$$
since there are at most $C\ell$ powers of $2$ up to $L_1$. $\square$

*Proof of Theorem 1.* Let $\varepsilon$ be small, $\eta=c_1\varepsilon\log^{-5/2}(1/\varepsilon)$ with a small absolute $c_1$, so that $C\eta\log^{5/2}(1/\eta)\le\frac\varepsilon4$ with the constant $C$ of Theorem 4. Let $\mathcal A$ be one of the events $\{N>(a+\varepsilon)n^2\}$, $\{N<(a-\varepsilon)n^2\}$, and suppose $P(\mathcal A)>e^{-\eta D}$. Then $Q=P(\,\cdot\,|\mathcal A)$ has $H(Q|P)=\log\frac1{P(\mathcal A)}\le\eta D$. For $n\ge n_1(\eta)$ Theorem 4 gives $|\mathbb E_QN-\mathbb E_PN|\le\frac\varepsilon4n^2$. But $|\mathbb E_QN-an^2|\geq\varepsilon n^2$, and $|\mathbb E_PN-an^2|\le\frac\varepsilon4n^2$ for $n\ge n_2(\varepsilon)$: a contradiction. So $P(\mathcal A)\le e^{-\eta D}$ for both events and $n\ge n_0(\varepsilon)$. $\square$

---

## 6. Proof of Theorem 2 and of Corollary 3

*Coordinates.* Fix an axis; let $\phi$ be the longitude and $\psi\in(-\frac\pi2,\frac\pi2)$ the latitude on $X$, $\partial_1=\frac1{\nu\cos\psi}\partial_\phi$, $\partial_2=\frac1\nu\partial_\psi$ (derivatives with respect to arc length to the east and to the north). Let $(Y_m)_{|m|\le n}$ be the real orthonormal basis of $H$ consisting of the functions $q_{|m|}(\psi)\cos m\phi$, $q_{|m|}(\psi)\sin|m|\phi$; more precisely let the pair for $m$ and $-m$ span the functions of frequency $|m|$ in $\phi$. Let $v_m(\psi)$ be such that $\sum_{\pm m}Y_{\pm m}^2=2v_m$, $v_{-m}=v_m$, $v_0=Y_0^2$. So $\sum_mv_m=K(x,x)=1$. Let
$$0<\varrho\le\varrho_0,\qquad\mathsf B=\{m\in\mathbb Z:\ n\cos\varrho\le|m|\le n\},\qquad\mathfrak m=\frac{C_0}\varrho,\qquad v_{\mathsf B}=\sum_{m\in\mathsf B}v_m ,$$
with a large absolute $C_0$ and $\varrho_0=\varrho_0(C_0)$ small. Let $P'$ be the law of $f'=f+\sqrt{\mathfrak m-1}\,h$, where $h$ is the projection of an independent copy of $f$ to $\operatorname{span}\{Y_m:m\in\mathsf B\}$. So under $P'$ the coordinates with $m\in\mathsf B$ have the variance $\mathfrak m$, the others $1$, all independent.

**Step 1 (cost).** $\#\mathsf B\le2n(1-\cos\varrho)+2\le\varrho^2n+2$, so $H(P'|P)=\#\mathsf B\cdot\frac12(\mathfrak m-1-\log\mathfrak m)\le C_0\varrho n$ for $n\ge n_0(\varrho)$. If $\mathcal A$ is an event with $P'(\mathcal A)\ge\frac12$, then by the data processing inequality $H(P'|P)\ge\frac12\log\frac1{P(\mathcal A)}-\log2$, that is,
$$P(\mathcal A)\ge\tfrac14\exp(-2C_0\varrho n).\tag{6.1}$$

**Step 2 (the spectral picture).** *For every even polynomial $\varphi\ge0$ on $[-1,1]$ and every latitude $\psi\in(-\frac\pi2,\frac\pi2)$, as $n\to\infty$,*
$$\sum_m\varphi\big(\tfrac mn\big)Y_m(z)Y_m(z')\ \longrightarrow\ \int_0^{2\pi}\varphi(\cos\psi\cos\vartheta)\,e^{iy\cdot\xi(\vartheta)}\frac{d\vartheta}{2\pi},\qquad\xi(\vartheta)=(\cos\vartheta,\sin\vartheta), \tag{6.2}$$
*with all derivatives, where $z$ has latitude $\psi$ and $z'$ has the coordinates $y$ (to the east and to the north) relative to $z$, locally uniformly in $y$ and in $\psi$.* Indeed the left side is $\varphi(\frac1{in}\partial_\phi)K(z,z')$, $K(z,z')\to J_0(|y|)=\int e^{iy\cdot\xi}\frac{d\vartheta}{2\pi}$ with all derivatives (Mehler–Heine), and $\frac1n\partial_\phi=\frac{\nu\cos\psi}n\partial_1$. Since the law of $\cos\psi\cos\vartheta$ has no atoms, we may approximate $\mathbf 1\{|t|\ge\cos\varrho\}$ by even polynomials from above and from below, and obtain for sums of non-negative terms: for every fixed $\psi$
$$v_{\mathsf B}(\psi)\to v(\psi):=\int\mathbf 1\{|\cos\psi\cos\vartheta|\ge\cos\varrho\}\frac{d\vartheta}{2\pi},\qquad\mathbb E|\partial_2h|^2\to\int\mathbf 1\{|\cos\psi\cos\vartheta|\ge\cos\varrho\}\sin^2\vartheta\frac{d\vartheta}{2\pi}\le\varrho^2v(\psi). \tag{6.3}$$
$v(\psi)=0$ for $|\psi|\ge\varrho$, and $v(\psi)=\frac2\pi\arccos\frac{\cos\varrho}{\cos\psi}\ge c\sqrt{\varrho^2-\psi^2}$ for $|\psi|<\varrho$. Moreover, for $|\psi|\ge\varrho+\frac\delta2$ and every $j$, $v_{\mathsf B}(\psi)\le\sum_m\big(\frac{m}{n\cos\varrho}\big)^{2j}v_m(\psi)\to\int\big(\frac{\cos\psi\cos\vartheta}{\cos\varrho}\big)^{2j}\frac{d\vartheta}{2\pi}$, uniformly in $\psi\in[-\frac\pi2,\frac\pi2]$, poles included: $\sum_mm^{2j}v_m(\psi)=(-\partial_\phi^2)^jP_n\big(1-2\cos^2\psi\sin^2\frac\phi2\big)\big|_{\phi=0}$, and $P_n\big(1-2\cos^2\psi\sin^2\frac s{2n}\big)\to J_0(s\cos\psi)=\int e^{is\cos\psi\cos\vartheta}\frac{d\vartheta}{2\pi}$ uniformly in $\psi$ and in $s$ in compact subsets of $\mathbb C$. The last integral is at most $\big(\frac{\cos(\varrho+\delta/2)}{\cos\varrho}\big)^{2j}$, which is small for large $j$; so
$$\sup_{|\psi|\ge\varrho+\delta/2}v_{\mathsf B}(\psi)\to0\qquad(n\to\infty)\ \text{for every }\delta>0. \tag{6.4}$$

**Step 3 (splitting).** Let $\rho$ be a large power of $2$ and $\delta\in(0,\varrho)$; they will depend on $\varrho$ only. Let $\theta_x=\sum_{L\le\rho}\psi_x^L$. Then $0\le\theta_x\le C_\rho$, $\theta_x(u)$ is a sum of non-negative contributions of the closed nodal curves of $u$, and the contribution of a curve with $\operatorname{diam}\gamma\le\rho$ has the integral $1$ over $X$ and vanishes outside the $2\rho$-neighbourhood of $\gamma$. Let $S=\{|\psi|<\varrho\}$, $S^\pm=\{|\psi|<\varrho\pm\delta\}$ (subsets of $X$). For $n\ge n_0$ a curve with $\operatorname{diam}\gamma\le\rho$ which contributes to $\theta_x$ for some $x\in S^-$ is contained in $S$. At most $\frac{2\pi\nu n}{2\rho}$ components have a diameter $>\rho$. On a closed curve $\gamma\subset S$ the latitude has a maximum, at which $\partial_1f'=0$. Hence, $P'$-almost surely,
$$N(f')\le\int_{X\setminus S^-}\theta_x(f')\,dx+\mathcal T+\frac{Cn^2}\rho,\qquad\mathcal T=\#\{z\in S:\ f'(z)=0,\ \partial_1f'(z)=0\}. \tag{6.5}$$

*(i) The region $X\setminus S^+$.* For $x\in X\setminus S^+$, by (6.4) and elliptic estimates, $\mathbb E\|h\|_{C^2(B(x,4\rho+4))}^2\le C_\rho\sup_{|\psi|\ge\varrho+\delta/2}v_{\mathsf B}\to0$, uniformly in $x$. By [C, Lemma 4.4] (with $u=f$, $u'=f'$, for the finitely many $L\le\rho$) $\mathbb E|\theta_x(f')-\theta_x(f)|\to0$ uniformly in $x\in X\setminus S^+$. The mean of $\theta_x(f)$ does not depend on $x$, and $|X|\mathbb E\theta_x(f)\le\mathbb EN(f_n)$. The variance of $\int_{X\setminus S^+}\theta_x(f)dx$ is $o(n^4)$: by [C, Corollaries 3.3 and 4.5] $\operatorname{Cov}(\theta_x(f),\theta_y(f))\to0$ uniformly as $\nu\sin(d(x,y)/\nu)\to\infty$. Since $|X\setminus S^+|\le(1-\sin\varrho)|X|$, we get $\int_{X\setminus S^+}\theta_x(f')dx\le(1-\sin\varrho)an^2+o(n^2)$ in $P'$-probability.
*(ii) The strip $S^+\setminus S^-$* contributes at most $C_\rho|S^+\setminus S^-|\le C_\rho'\delta n^2$.

*(iii) The band.* We show
$$\limsup_{n\to\infty}n^{-2}\,\mathbb E_{P'}\mathcal T\le\frac{C_4\varrho}{C_0}\tag{6.6}$$
with an absolute constant $C_4$. The Kac–Rice formula gives
$$\mathbb E_{P'}\mathcal T=\int_S\mathsf p_z\,\mathbb E\big[|\partial_2f'(z)|\,|\partial_1^2f'(z)|\ \big|\ f'(z)=0,\partial_1f'(z)=0\big]dz ,$$
where $\mathsf p_z$ is the density of $(f'(z),\partial_1f'(z))$ at $(0,0)$ and $\partial_1^2=(\nu\cos\psi)^{-2}\partial_\phi^2$. (The Jacobian of $(f',\partial_1f')$ is $\partial_1f'\,\partial_2\partial_1f'-\partial_2f'\,\partial_1^2f'$.) $f'$ is stationary in $\phi$, so $f'(z)$ and $\partial_1f'(z)$ are independent. $\operatorname{Var}f'(z)=1+(\mathfrak m-1)v_{\mathsf B}$ and $\operatorname{Var}\partial_1f'(z)=\frac12+(\mathfrak m-1)\sum_{\mathsf B}\frac{m^2}{\nu^2\cos^2\psi}v_m\ge c\,(1+(\mathfrak m-1)v_{\mathsf B})$. So $\mathsf p_z\le\frac C{1+(\mathfrak m-1)v_{\mathsf B}(\psi)}$. Put $\lambda=\frac{n^2}{\nu^2\cos^2\psi}$. On $\{f'(z)=0\}$ we have $\partial_1^2f'=\partial_1^2f'+\lambda f'$, and the conditional second moment of a linear functional, given that other ones vanish, is at most its second moment. So by Cauchy–Schwarz the conditional expectation is at most the square root of
$$\mathbb E|\partial_2f'|^2\cdot\mathbb E|\partial_1^2f'+\lambda f'|^2,\qquad\mathbb E|\partial_1^2f'+\lambda f'|^2=\sum_m\mathfrak m_m\Big(\frac{n^2-m^2}{\nu^2\cos^2\psi}\Big)^2v_m\le C(1+\mathfrak m\varrho^4)\le C,$$
($\mathfrak m_m=\mathfrak m$ for $m\in\mathsf B$, $1$ otherwise; on $\mathsf B$, $n^2-m^2\le n^2\sin^2\varrho$). All factors are bounded by constants that depend on $\varrho$ and $C_0$ only ($\mathbb E|\partial_2f'|^2\le\mathbb E|\nabla f'|^2\leq C\mathfrak m$). By (6.3) and dominated convergence
$$\limsup_{n\to\infty}\frac{\mathbb E_{P'}\mathcal T}{|X|}\le C\int_{-\varrho}^\varrho\frac{\big(\frac12+\mathfrak m\varrho^2v(\psi)\big)^{1/2}}{1+(\mathfrak m-1)v(\psi)}\,d\psi\le\frac C{\mathfrak m}\int_{-\varrho}^\varrho\frac{d\psi}{\sqrt{\varrho^2-\psi^2}}=\frac{C\varrho}{C_0},$$
because $\mathfrak m\varrho^2=C_0\varrho\le1$. This is (6.6).

**Step 4 (conclusion).** Choose first $C_0$ (absolute) with $8C_4/C_0\le\frac a8$, then $\varrho\le\varrho_0$, then $\rho$ with $\frac C\rho\le\frac{a\varrho}{16}$ in (6.5), then $\delta$ with $C'_\rho\delta\le\frac{a\varrho}{16}$. By Markov's inequality $\mathcal T\le\frac{a\varrho}8n^2$ with $P'$-probability at least $\frac34$ for large $n$. With (i), (ii) and $\sin\varrho\ge\frac{9}{10}\varrho$, (6.5) gives
$$N(f')\le\Big(a-\frac{9a\varrho}{10}+\frac{a\varrho}{16}+\frac{a\varrho}8+\frac{a\varrho}{16}+o(1)\Big)n^2<\Big(a-\frac{a\varrho}2\Big)n^2$$
with $P'$-probability at least $\frac12$ for $n\ge n_0(\varrho)$. For given small $\varepsilon$ take $\varrho=2\varepsilon/a$; (6.1) gives $\mathbb P\{N(f_n)<(a-\varepsilon)n^2\}\ge\frac14e^{-4C_0\varepsilon n/a}\ge e^{-C\varepsilon n}$ for $n\ge n_0(\varepsilon)$. This proves Theorem 2. $\square$

*Proof of Corollary 3.* Let $p>1$. For $\varepsilon\le\varepsilon_0$ and $n\ge n_0(\varepsilon)$ Theorem 1 gives the bound $2e^{-c_0\varepsilon^pn}$ with some $c_0=c_0(p)>0$; for $n<n_0(\varepsilon)$ enlarge $C(\varepsilon)$; for $\varepsilon\in(\varepsilon_0,1)$ use the bound for $\varepsilon_0$ and decrease $c_0$. So $p_*\le1$. Let $p$ be admissible. By Theorem 2, $e^{-C\varepsilon n}\le C(\varepsilon)e^{-c_0\varepsilon^pn}$ for all large $n$, so $c_0\varepsilon^p\le C\varepsilon$ for all small $\varepsilon$, and $p\ge1$. $\square$

---

## 7. Remarks (not part of the claims)

**7.1. First order only.** Lemma 3.2 and Pinsker's inequality alone give, for a functional $G=\operatorname{avg}_xF(\Pi_xf)$ with $|F|\le M$, $|\mathbb E_QG-\mathbb E_PG|\le M\sqrt{2d\eta}$, for all $n$. This already leads to the exponent $2$ for $N$, without using that the second chaos vanishes. At a level $\ell\ne0$, where the second chaos does not vanish, one expects that $2$ is the optimal exponent.

**7.2. Why isoperimetry gives only $3$.** The earlier proofs (Nazarov–Sodin; $p\le3+\gamma$ in this project) use that $N(f+g)\ge N(f)-\varepsilon n^2$ for all $g$ with $\|g\|\le\rho$. An adversarial $g$ would have to be large at a given set of $\varepsilon n^2$ nearly critical points, which is impossible for a spherical harmonic of degree $n$, a function with $2n+1$ parameters. The present proof compares laws, and the averaging identities of Lemma 3.1 express this lack of freedom.

**7.3. The threshold $n_0(\varepsilon)$ and centering at the mean.** The proof of Theorem 4 needs $n\ge\eta^{-C}$ only (the main restriction is $D\tau_3\ell_0M^2\le\eta$). So with $\mathbb EN(f_n)$ instead of $an^2$ Theorem 1 holds for $n\ge\varepsilon^{-C}$.

**7.4. Strategies for a deviation $-\varepsilon$.** The zonal strategy mentioned on the sheet (a large zonal harmonic that dominates in a cap of radius $\sqrt\varepsilon$) costs $e^{-c\sqrt\varepsilon n}$. The strategy of Section 6 costs $e^{-C\varepsilon n}$, which is cheaper, and by Theorem 1 it is optimal up to the logarithm. If the density of components has a non-degenerate maximum at the isotropic spectral measure (Conjecture 2.1 of Kurlberg–Wigman, Adv. Math. 330 (2018) 516–552, in a quantitative form), then a smooth change of the variances by a factor $1+O(\sqrt\varepsilon)$ has the same order of cost.

**7.5. The random plane wave.** With averages over a disc $B_R$ instead of the sphere, $R$ in the place of $n$, and the inequality $\frac1{|B_R|}\int_{B_R}\Pi_x^*\Pi_xdx\le\frac{Cd}R$ (Agmon–Hörmander) in the place of (3.1), the same proof should give the optimal exponent $1$ for the number of nodal components of the random plane wave in $B_R$, instead of the $\varepsilon^{16}$ of Priya and the $\varepsilon^{3+\gamma}$ on the sheet of N225. This is not written out here.

## 8. Match with the sheet, literature, novelty

*N087* asks to "prove Theorem 1.1 with $c(\varepsilon)\ge c_0\varepsilon^p$ for some $p<15$; ideally determine the optimal exponent $p_*$". Corollary 3 determines it: $p_*=1$. The statement of Theorem 1.1 of Nazarov and Sodin has the form "$\le C(\varepsilon)e^{-c(\varepsilon)n}$ for all $n$"; Theorem 1 with $n\ge n_0(\varepsilon)$ is equivalent to it. The sheet records $p_*\le3$ (proved in this project) and $p_*\ge\frac12$ (heuristic).

*Known.* F. Nazarov, M. Sodin (Amer. J. Math. 131 (2009) 1337–1357): $p_*\le15$, and $\mathbb P\{N<\kappa n^2\}\ge e^{-C(\kappa)n}$ without a rate in $a-\kappa$. Y. Rozenshein (IMRN 2017): arithmetic random waves. L. Priya (Ann. Inst. H. Poincaré Probab. Stat. 62 (2026) 1926–1968): local versions with exponents $15.625$ and $16$. This project: $p_*\le3$. The papers on the variance and the law of $N$ (Nazarov–Sodin 2020; Beliaev–McAuley–Muirhead; McAuley) contain no bound of the form $e^{-c(\varepsilon)n}$ with a better exponent. No lower bound for $p_*$ was proved before; the bound $p_*\ge\frac12$ on the sheet is heuristic.

*Tools.* The Föllmer drift and the subadditivity of relative entropy (Föllmer; Lehec; Carlen–Cordero-Erausquin, Geom. Funct. Anal. 19 (2009) 373–405) are known. Concentration inequalities of second order for smooth functions with bounded Hessian and vanishing low order chaos are known (R. Adamczak, P. Wolff, Probab. Theory Related Fields 162 (2015) 531–586). *New as far as we can tell:* Theorems 1, 2 and 4; the second-order entropy inequality of Proposition 3.4 for averages of *discontinuous* local functionals over a group orbit, in which the singularity of the derivatives is integrated in time and the third-order term vanishes because the number of parameters $D$ is small compared with the number of locations; and the strategy of Section 6. *Searches:* the literature sweeps recorded in `catalog/recheck/sweep2_C2.md` for N087 (21 December 2026: no exponent below $15$ in the literature; works citing Nazarov–Sodin 2009 and Priya); a web search of 22 December 2026 is recorded below in Section 11.

## 9. Steps an auditor should attack hardest

1. Proposition 3.4: Itô's formula for $\nabla M_t$ and $\nabla^2M_t$, the factors $\frac dD$ in (3.4), and the time integrals. Only $\int\mathbb E|u_t|^2dt\le2\eta D$ is known about the drift; no bound for $u_t$ at fixed $t$ is used.
2. (3.5) and Lemma 3.3: $D\tau_3\to0$ for fixed $K$. This is where $n\to\infty$ is used, and where the vanishing of the chaos of order $3$ is *not* needed.
3. $\nabla M_0(0)=0$ and $\nabla^2M_0(0)=\frac\varpi DI$, and Lemma 4.5: the second chaos of the *truncated* functional.
4. Section 4 under $Q$: the truncations use only $\mathbb E_Q\operatorname{avg}|a_k|^2=\mathbb E_Q|f|^2/D$ and the local entropies of $d$ modes. In particular Lemma 4.4 needs $\gamma_d(\mathcal N)$ to be a high power of $\eta$, and the factor $\frac1\ell$ from Lemma 3.2 is used to compensate $M=A\ell/L$.
5. The count of scales: $d\,M\lesssim\ell(1+\ell/L)$, so every dyadic $L\le1/\eta$ costs $\eta$ up to logarithms.
6. Section 6, Step 3(iii): the Kac–Rice bound in the band, and the pointwise limits (6.3).
7. Step 3(i): the coupling $f'=f+\sqrt{\mathfrak m-1}\,h$ and the law of large numbers for $\int_{X\setminus S^+}\theta_x$.

## 10. Proposed text for the sheet N087

```latex
\begin{quote}
\textbf{Answer: $p_*=1$.} There are absolute constants $c,C,\varepsilon_0>0$ such that for $0<\varepsilon\le\varepsilon_0$ and
$n\ge n_0(\varepsilon)$
\[
\mathbb P\Bigl\{\Bigl|\frac{N(f_n)}{n^2}-a\Bigr|>\varepsilon\Bigr\}\le2\exp\Bigl(-\frac{c\,\varepsilon}{\log^{5/2}(1/\varepsilon)}\,n\Bigr),
\qquad
\mathbb P\Bigl\{\frac{N(f_n)}{n^2}<a-\varepsilon\Bigr\}\ge e^{-C\varepsilon n}.
\]
So Theorem~1.1 of \cite{NS09} holds with $c(\varepsilon)=c_p\varepsilon^p$ for every $p>1$ and for no $p<1$.
\end{quote}
\noindent\emph{Mechanism (upper bound).} Let $Q$ be the law of $f_n$ conditioned on the deviation, with relative entropy $\eta(2n+1)$. The number of
components of diameter about $L/n$ is $n^2$ times an average over the sphere of a functional of about $L$ modes of the field at a point.
The local entropies are $O(L\eta)$ on average. Since the first two chaoses of the count vanish (symmetry and scaling), a second-order
argument along the F\"ollmer drift of $Q$ shows that the mean of this average changes by at most $C\eta$ times logarithms; components of
diameter larger than $1/(\eta n)$ are at most $C\eta n^2$ in number. Summing over $L$ gives
$|\mathbb E_QN-\mathbb EN|\le C\eta\log^{5/2}(1/\eta)\,n^2$. \emph{(Lower bound.)} Multiplying the variance of the harmonics $Y_{n,m}$ with
$|m|\ge n\cos\varrho$ by $C/\varrho$ costs relative entropy $C\varrho n$ and removes most nodal components from the band of width $\varrho$
around the equator, where the field becomes a small perturbation of a plane wave.
\emph{Open:} whether $c(\varepsilon)=c\varepsilon$ is admissible.
```

## 11. Searches of 22 December 2026 (02:15 PT)

Three web searches (exponential concentration of the number of nodal domains and the optimal exponent; large deviations of nodal counts with the Föllmer drift or second-order entropy arguments; large deviations at speed $n$ with a rate function for nodal counts of monochromatic waves). Found: Nazarov–Sodin 2009 (exponent $15$, "it would be nice to reduce the power $15$"), Priya (exponent $16$), Rozenshein ($(d+2)^2-1$ in dimension $d$, i.e. $15$ for $d=2$), Eldan's nonlinear large deviations with the Föllmer drift (Geom. Funct. Anal. 28 (2018) 1548–1596; smooth functionals of low complexity, a different setting), Macci–Rossi–Vidotto (moderate deviations of the nodal length). No result on the optimal exponent, and no second-order entropy inequality for averages of discontinuous local functionals.

## 12. Hostile re-reading by the constructor (02:14–02:17 PT)

Checked line by line: Schur averaging (3.1) and Lemma 3.1; the constants $j!$ in (3.3); the Itô equations for $y_1,y_2$ and the comparison lemma; $y_2(0)=\varpi^2/D$; the Gibbs bounds in Lemmas 3.2 and 4.2; the powers of $\eta$ in Lemmas 4.3–4.5; the hypotheses of [C, Lemma 4.4] ($u'$ arbitrary) in Step 3(i); the variances in (6.3), (6.6) and the constants in Step 4. One gap was closed: the uniformity of (6.4) near the poles.

---

## Errata after the audit (22 December 2026, 03:07 PT)

The hostile audit and the blind reconstruction found no error; nothing above was changed. Editorial points and one simplification:

- **E1** (Lemma 4.2). Let $A$ be at least the constant in $\psi_x^L\le C$. Then nothing is truncated for $L=1$, and the argument is needed only for $L\ge2$.
- **E2** (Lemma 4.1). If $u$ vanishes on a whole geodesic $\mathbf c_j$, then $\log^-|u(q_j)|=\infty$ and the bound is trivially true.
- **E3** (Section 6, Step 1). The condition "$n\ge n_0(\varrho)$" for the cost is $n\ge2/\varrho^2$.
- **E4** (Theorem 2). The lower bound is for the lower tail only. Nothing is claimed about a lower bound for $\mathbb P\{N/n^2>a+\varepsilon\}$. It is not needed for $p_*=1$.
- **E5** (Remark 7.3). All conditions on $n$ in the proof of Theorem 4 follow from $n\ge C\ell^{12}\eta^{-4}$. So Theorem 1, centred at $\mathbb EN(f_n)$ instead of $an^2$, holds for $n\ge\varepsilon^{-5}$, $\varepsilon\le\varepsilon_0$. (Checked by the auditor only.)
- **E6** (Section 10). In the text for the sheet: $p=1$ itself is open. The sheet has its own text.
- **S1** (simplification, from the blind reconstruction). In Section 4 one can drop the modes of order $>K$ instead of averaging over them: with $F(a)=\hat\psi_x^L(u_a)$ in place of $\mathbb E'\hat\psi_x^L(u_a+f'_{>K})$ one has $F(ta)=F(a)$ for $t\ne0$, hence $\varpi=0$ exactly, and Lemma 4.5 is not needed.
- **S2** (from the blind reconstruction). Theorem 2 has a shorter proof without the Kac–Rice formula: count nodal domains by the integral of $1/|\Omega_x|$ and use Markov's inequality and the explicit density of the two laws.
