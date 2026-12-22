Curated by Paata Ivanisvili

# The optimal exponent in the exponential concentration of the number of nodal components of the random plane wave is $1$ (N225, item (1))

Constructor A. Started Tuesday 22 December 2026, 03:45 PT.

**Status: PROVED, given the results of `targets/nodal-concentration-exponent/constructor_A.md` (the sphere, N087) and `targets/nodal-variance-cubic/constructor_A.md` that are quoted; audit and blind reconstruction pending.** For the number $N(R)$ of nodal components of the random plane wave in a disc of radius $R$ the probability of a deviation of relative size $\varepsilon$ is at most $\exp(-c\varepsilon R/\log^{5/2}(1/\varepsilon))$ and, for negative deviations, at least $\exp(-C\varepsilon R)$. So the optimal power of $\varepsilon$ is $1$, up to the logarithm; the sheet N225 has $\varepsilon^{3+\gamma}$ and the literature $\varepsilon^{16}$ (Priya).
**Not claimed:** that the logarithm can be removed; uniformity in $R$ (the bounds hold for $R\ge R_0(\varepsilon)$); any improvement of the variance bound (the range of $\varepsilon$ is too small for that, see 8.1).

---

## 1. Claims

*Notation.* $F$ is the random plane wave: the centred Gaussian random function on $\mathbb R^2$ with covariance $J_0(|x-y|)$. $D(R)=\{|x|<R\}$, and $N(R)$ is the number of connected components of $\{F=0\}$ contained in $D(R)$. By Nazarov and Sodin $N(R)/(\pi R^2)$ converges to a constant $\kappa>0$ almost surely and in mean.

> **Theorem 1.** There are absolute $c,\varepsilon_0>0$, and for $\varepsilon\in(0,\varepsilon_0]$ there is $R_0(\varepsilon)$, such that for $R\ge R_0(\varepsilon)$
> $$\mathbb P\Big\{\Big|\frac{N(R)}{\pi R^2}-\kappa\Big|>\varepsilon\Big\}\le2\exp\Big(-\frac{c\,\varepsilon}{\log^{5/2}(1/\varepsilon)}\,R\Big).$$
>
> **Theorem 2.** There are absolute $C,\varepsilon_0>0$, and for $\varepsilon\in(0,\varepsilon_0]$ there is $R_0(\varepsilon)$, such that for $R\ge R_0(\varepsilon)$
> $$\mathbb P\Big\{\frac{N(R)}{\pi R^2}<\kappa-\varepsilon\Big\}\ge\exp(-C\varepsilon R).$$
>
> **Corollary 3.** Let $p_*$ be the infimum of all $p$ for which there is $c_0>0$ such that for every $\varepsilon\in(0,1)$, with some $C(\varepsilon)<\infty$, $\mathbb P\{|N(R)/(\pi R^2)-\kappa|>\varepsilon\}\le C(\varepsilon)e^{-c_0\varepsilon^pR}$ for all $R\ge1$. Then $p_*=1$.

As on the sphere, Theorem 1 follows from an estimate for the change of the mean. $P$ is the law of $F$, $H(Q|P)$ the relative entropy.

> **Theorem 4.** There are absolute $C,\eta_0>0$, and for $\eta\in(0,\eta_0]$ there is $R_1(\eta)$, such that for $R\ge R_1(\eta)$ and every probability measure $Q\ll P$ with a bounded density and $H(Q|P)\le\eta R$: $\ |\mathbb E_QN(R)-\mathbb E_PN(R)|\le C\,\eta\log^{5/2}(1/\eta)\,R^2$.

## 2. Claim ledger and idea

| Claim | Tag |
|---|---|
| Section 3: entropy inequality in the plane (Prop. 3.4) | [proved], with the proof of [E, Prop. 3.4] |
| Section 4: truncations under $Q$ | [proved], with the proofs of [E, Section 4] |
| Theorems 4 and 1 (Section 5) | [proved], given [E], [C] |
| Theorem 2 (Section 6) | [proved], given [C, Lemmas 4.3, 4.4, Corollaries 3.3, 4.5] |
| optimal power $1$ without the logarithm | [open] |

Quoted: "[E, …]" is `targets/nodal-concentration-exponent/constructor_A.md`, "[C, …]" is `targets/nodal-variance-cubic/constructor_A.md` (all its statements hold for the plane wave, $n=\infty$ there), "[S, …]" is `targets/nodal-small-components-clt/constructor_A.md`.

*Idea.* The upper bound is the entropy argument of [E]: the conditional law $Q$ given a deviation has relative entropy $\eta R$, and a second-order expansion along the Föllmer drift shows that the mean of the count changes by at most $C\eta\log^{5/2}(1/\eta)R^2$. On the sphere the average over the points $x$ of the projections to the modes at $x$ is a multiple of the identity (Schur's lemma). In the plane one averages over the disc, and the identity becomes the Agmon–Hörmander inequality; the "number of parameters" is of order $R$. The lower bound uses a different geometry than on the sphere: the field is made to look like a plane wave in a strip of width $W\sim\varepsilon R$ through the centre, by enlarging the variance of the wave packets which travel along the strip. There are about $W^2/R$ such packets, and each must be enlarged by a factor of order $R/W$; so the cost is of order $W\sim\varepsilon R$.

---

## 3. The entropy inequality in the plane

*The Cameron–Martin space.* Let $\mathcal H$ be the real Hilbert space of the functions $u(x)=\int_0^{2\pi}e^{ix\cdot\xi(\vartheta)}\phi(\vartheta)\frac{d\vartheta}{2\pi}$, $\xi(\vartheta)=(\cos\vartheta,\sin\vartheta)$, $\phi\in L^2(\mathbb T;\mathbb C)$, $\phi(\vartheta+\pi)=\overline{\phi(\vartheta)}$, with $\|u\|^2=\int|\phi|^2\frac{d\vartheta}{2\pi}$. It has the reproducing kernel $J_0(|x-y|)$. If $(\mathbf e_i)$ is an orthonormal basis of $\mathcal H$, then $F=\sum_i\zeta_i\mathbf e_i$ with independent standard Gaussian $\zeta_i$, almost surely in $C^\infty(\mathbb R^2)$. The modes at $x$ are $a_k(x)=i^k\int e^{-ik\vartheta}e^{ix\cdot\xi(\vartheta)}\phi(\vartheta)\frac{d\vartheta}{2\pi}$ for $u\in\mathcal H$ (Jacobi–Anger), and they extend to the realizations of $F$ and to all solutions of $\Delta u=-u$. For $K\ge0$, $d=2K+1$, let $\Pi_x:\mathcal H\to\mathbb R^d$ be the map to the real coordinates $(a_0,\sqrt2\operatorname{Re}a_k,\sqrt2\operatorname{Im}a_k)_{1\le k\le K}$; $\Pi_x\Pi_x^*=I_d$, $|\Pi_xu|^2=\sum_{|k|\le K}|a_k(x)|^2$, and $\Pi_xF\sim\gamma_d$ (standard Gaussian on $\mathbb R^d$).

Let $R\ge1$; $\operatorname{avg}_x$ is the average over $x\in D(R')$ with a fixed $R'\in[R,2R]$, except where another set is indicated.

**Lemma 3.1.** There is an absolute $C_1$ such that $\operatorname{avg}_x|a_k(x)|^2\le\frac{C_1}R\|u\|^2$ for all $u\in\mathcal H$, $k\in\mathbb Z$. With $D:=R/C_1$: $\operatorname{avg}_x\Pi_x^*\Pi_x\le\frac dDI$, and for measurable bounded $v_x\in\mathbb R^d$, $A_x\in\mathbb R^{d\times d}$
$$\big\|\operatorname{avg}_x\Pi_x^*v_x\big\|^2\le\frac dD\operatorname{avg}_x|v_x|^2,\qquad\big\|\operatorname{avg}_x\Pi_x^*A_x\Pi_x\big\|_{HS}^2\le\frac dD\operatorname{avg}_x\|A_x\|_{HS}^2 .$$

*Proof.* $a_k(x)$ is $i^k$ times the Fourier transform at $x$ of the measure $e^{-ik\vartheta}\phi(\vartheta)\frac{d\vartheta}{2\pi}$ on the circle, whose density has the same $L^2$ norm as $\phi$. By the inequality of Agmon and Hörmander (*Asymptotic properties of solutions of differential equations with simple characteristics*, J. Anal. Math. 30 (1976), 1–38; L. Hörmander, *The Analysis of Linear Partial Differential Operators I*, Theorem 7.1.26) $\int_{D(R')}|a_k(x)|^2dx\le CR'\|\phi\|^2$. Sum over $|k|\le K$. The two inequalities follow as in [E, Lemma 3.1], where only the upper bound for $\operatorname{avg}\Pi_x^*\Pi_x$ was used. $\square$

*The Föllmer drift.* Let $Q\ll P$ have a bounded density and $H(Q|P)\le\eta D$. For $m\ge1$ let $dQ_m/dP=\mathbb E_P[dQ/dP\,|\,\zeta_1,\dots,\zeta_m]$. Then $H(Q_m|P)\le H(Q|P)$, $Q_m\to Q$ in total variation, and $\mathbb E_{Q_m}\Psi\to\mathbb E_Q\Psi$ for every $\Psi\in L^2(P)$, since the densities are uniformly bounded. So it is enough to prove the estimates below for $Q_m$, with constants that do not depend on $m$; we write $Q$ for $Q_m$. Under $Q$ the vector $(\zeta_1,\dots,\zeta_m)$ has a law $\mu$ with $H(\mu|\gamma_m)=H(Q|P)$ and is independent of the independent standard $\zeta_i$, $i>m$. By [E, (3.2)] in $\mathbb R^m$ there are independent Brownian motions $B^i$, $i\ge1$, and an adapted process $u_t\in\operatorname{span}(\mathbf e_1,\dots,\mathbf e_m)$ with
$$X_t=\sum_{i\ge1}B^i_t\mathbf e_i+\int_0^tu_sds,\qquad X_1\sim Q,\qquad H(Q|P)=\frac12\mathbb E\int_0^1\|u_t\|^2dt\le\eta D .\tag{3.1}$$

**Lemma 3.2 (local entropies).** (a) Let $Q_x$ be the law of $\Pi_xF$ under $Q$. Then $\operatorname{avg}_xH(Q_x|\gamma_d)\le d\eta$, and for $\Phi\ge0$, $\theta>0$: $\operatorname{avg}_x\mathbb E_Q\Phi(\Pi_xF)\le\frac1\theta(\log\int e^{\theta\Phi}d\gamma_d+d\eta)$; if $\gamma_d(\mathcal B)\le p<1$, then $\operatorname{avg}_xQ(\Pi_xF\in\mathcal B)\le\frac2{\log(1/p)}(\sqrt p+d\eta)$.
(b) For every $k\in\mathbb Z$: $\operatorname{avg}_x\mathbb E_Q|a_k(x)|^2\le C$, if $\eta\le1$.

*Proof.* (a) is [E, Lemma 3.2] with Lemma 3.1 in place of [E, (3.1)]: $\Pi_xX_1=\Pi_xB_1+\int\Pi_xu_tdt$, $\Pi_xB$ is a Brownian motion in $\mathbb R^d$, and $\operatorname{avg}_x\frac12\mathbb E\int|\Pi_xu_t|^2dt\le\frac dDH(Q|P)$. (b) The same for the single (complex) mode $k$: by Lemma 3.1 the average of the local entropies of $a_k(x)$ is at most $\frac{C_1}RH(Q|P)\le\eta$. Take $\Phi=|z|^2$, $\theta=\frac14$. $\square$

**Lemma 3.3.** For $x,y$ let $t_{xy}=\Pi_x\Pi_y^*$ and $\tau_3=\operatorname{avg}_x\operatorname{avg}_y\|t_{xy}\|_{op}^3$. If $K^2\le R$, then $D\tau_3\le CK^3R^{-1/2}$.

*Proof.* $\|t_{xy}\|_{op}\le\min(1,CK|x-y|^{-1/2})$ by [C, Lemma 3.2 and the proof of Corollary 3.3] for $n=\infty$. Hence $\tau_3\le\frac C{R^2}\int_{|z|\le4R}\min(1,K|z|^{-1/2})^3dz\le\frac C{R^2}(K^4+K^3R^{1/2})$. $\square$

**Proposition 3.4.** Let $F_*:\mathbb R^d\to\mathbb R$ be measurable and even, $|F_*|\le M$, invariant under the rotations $a_k\mapsto e^{ik\alpha}a_k$, $0<s_0\le\frac12$, $\bar F(a)=\int F_*(a+\sqrt{s_0}z)d\gamma_d(z)$, $\bar G(u)=\operatorname{avg}_x\bar F(\Pi_xu)$, $\varpi=\int\bar F(z)(|z|^2-d)d\gamma_d(z)$ and $\ell_0=\log\frac2{s_0}$. If $Q$ has a bounded density and $H(Q|P)\le\eta D$, then
$$|\mathbb E_Q\bar G(F)-\mathbb E_P\bar G(F)|\le C\Big(\sqrt\eta\,|\varpi|+\frac{\sqrt\eta K^3M}D+M\sqrt{\eta D\tau_3\ell_0}+M\,d\,\eta\sqrt{\ell_0}\Big).$$

*Proof.* We follow the proof of [E, Prop. 3.4]. Let $\sigma_t=1-t+s_0$, $F_t=F_**\gamma^{(\sigma_t)}$ (convolution with the centred Gaussian law of covariance $\sigma_tI$) and $M_t(u)=\mathbb E\bar G(u+\sqrt{1-t}F')=\operatorname{avg}_xF_t(\Pi_xu)$, $F'$ an independent copy of $F$. The gradient, the Hessian and the third derivative of $M_t$ in the directions of $\mathcal H$ are $\operatorname{avg}\Pi_x^*\nabla F_t$, $\operatorname{avg}\Pi_x^*\nabla^2F_t\Pi_x$ and $\operatorname{avg}(\Pi_x^*)^{\otimes3}\nabla^3F_t$, evaluated at $\Pi_xu$; the Hessian is a Hilbert–Schmidt operator. With $\operatorname{tr}\nabla^2M_t=\operatorname{avg}\Delta F_t(\Pi_x\cdot)$ (because $\Pi_x\Pi_x^*=I$) and $\partial_tF_t=-\frac12\Delta F_t$, Itô's formula gives along (3.1)
$$dM_t(X_t)=\langle\nabla M_t,d\mathsf B_t+u_tdt\rangle,\quad d\nabla M_t(X_t)=\nabla^2M_t(d\mathsf B_t+u_tdt),\quad d\nabla^2M_t(X_t)=\nabla^3M_t[d\mathsf B_t+u_tdt],\quad\mathsf B_t=\sum_iB^i_t\mathbf e_i ;$$
these are the formulas for functions of finitely many coordinates $\zeta_i$, and they extend by approximation, since the coefficients are bounded in the norms of $\mathcal H$ and of Hilbert–Schmidt operators. The estimates (3.3)–(3.5) of [E] and the differential inequalities for $y_1(t)=\mathbb E\|\nabla M_t(X_t)\|^2$ and $y_2(t)=\mathbb E\|\nabla^2M_t(X_t)\|_{HS}^2$ hold verbatim with Lemma 3.1 (they use only $\operatorname{avg}|\Pi_xu|^2\le\frac dD\|u\|^2$ and the definition of $\tau_3$), and $y_1(0)=0$ since $F_*$ is even. So
$$|\mathbb E_Q\bar G-\mathbb E_P\bar G|\le C\Big((\eta D\,y_2(0))^{1/2}+M(\eta D\tau_3\ell_0)^{1/2}+Md\eta\ell_0^{1/2}\Big),\qquad y_2(0)=\|\nabla^2M_0(0)\|_{HS}^2 .$$
*The Hessian at time $0$.* $\nabla^2M_0(0)=\operatorname{avg}_x\Pi_x^*A\Pi_x$ with $A=\nabla^2F_0(0)=\int\bar F(z)(zz^T-I)d\gamma_d(z)$. By the rotation invariance of $F_*$, $A$ commutes with the maps $a_k\mapsto e^{ik\alpha}a_k$; so $A$ is $\alpha_0$ on the coordinate $a_0$ and $\alpha_kI$ on the plane of $a_k$, $1\le k\le K$. Hence $\langle u,\nabla^2M_0(0)u\rangle=\sum_{|k|\le K}\alpha_{|k|}\operatorname{avg}_x|a_k(x)|^2$, and in terms of $\phi$ this is the quadratic form of the integral operator on $L^2(\mathbb T)$ with the kernel $\kappa_{R'}(\vartheta-\vartheta')\widehat A(\vartheta-\vartheta')$,
$$\kappa_{R'}(\alpha)=\operatorname{avg}_{x\in D(R')}e^{ix\cdot(\xi(\vartheta)-\xi(\vartheta'))}=\frac{2J_1(s)}s\Big|_{s=2R'|\sin(\alpha/2)|},\qquad\widehat A(\alpha)=\sum_{|k|\le K}\alpha_{|k|}\cos k\alpha .$$
We have $|\kappa_{R'}(\alpha)|\le C\min(1,(R|\alpha|)^{-3/2})$ for $|\alpha|\le\pi$. Moreover $\widehat A(0)=\operatorname{tr}A=\varpi$, $|\alpha_k|\le\|A\|\le\sqrt2M$, and $|\widehat A(\alpha)-\widehat A(0)|\le\frac{\alpha^2}2\sum_{|k|\le K}k^2|\alpha_{|k|}|\le CK^3M\alpha^2$. So
$$y_2(0)\le\int_{-\pi}^\pi|\kappa_{R'}\widehat A|^2\frac{d\alpha}{2\pi}\le C\int_0^\pi\min(1,(R\alpha)^{-3})\big(\varpi^2+K^6M^2\alpha^4\big)d\alpha\le C\Big(\frac{\varpi^2}R+\frac{K^6M^2}{R^3}\Big).$$
As $D=R/C_1$, this proves the claim. $\square$

---
