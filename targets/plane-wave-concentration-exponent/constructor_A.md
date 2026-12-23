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

*Proof.* (a) is [E, Lemma 3.2] with Lemma 3.1 in place of [E, (3.1)]: $\Pi_xX_1=\Pi_xB_1+\int\Pi_xu_tdt$, $\Pi_xB$ is a Brownian motion in $\mathbb R^d$, and $\operatorname{avg}_x\frac12\mathbb E\int|\Pi_xu_t|^2dt\le\frac dDH(Q|P)$. (b) The same for the single (complex) mode $k$: the map $u\mapsto(\sqrt2\operatorname{Re}a_k(x),\sqrt2\operatorname{Im}a_k(x))$ has squared norm $2|a_k(x)|^2$, so by Lemma 3.1 the average of the local entropies of $a_k(x)$ is at most $\frac{2C_1}RH(Q|P)\le2\eta$. Take $\Phi=|z|^2$, $\theta=\frac14$. $\square$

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

## 4. Components of diameter about $L$: truncations

As in [E, Section 4], $0<\eta\le\eta_0$, $\ell=\log\frac1\eta$, $L$ is a power of $2$ with $L\le\frac2\eta$, and $R\ge R_1(\eta)$ is large; $\operatorname{avg}_x$ is over $D(R)$, and $Q$ is as in Section 3 (with $H(Q|P)\le\eta D$; $Q=P$ is allowed). $\psi_x^L$ is the functional of [C, Section 4] for $n=\infty$: a closed nodal curve $\gamma$ of $F$ with $\frac L2<\operatorname{diam}\gamma<2L$ (for $L=1$: $<2$) contributes $\chi_L(\operatorname{diam}\gamma)w_\gamma^L(x)$, $w_\gamma^L$ has integral $1$ and vanishes at distance $\ge L$ from $\gamma$; $0\le\psi_x^L\le C$, and $\psi_x^L$ is invariant under $F\mapsto tF$ and under the isometries of the plane that fix $x$ [C, Lemma 4.3]. The parameters $K=\lceil C_3(L+\ell)\rceil$, $d=2K+1$, $\beta_0=\eta^{20}$, $s_0=\beta_0^{20}$, $M=A\ell/L$, the truncation $\hat\psi_x^L=\min(\psi_x^L,A\ell/L)$ and
$$F_*(a)=\mathbb E'\hat\psi_x^L\big(\Pi_x^*a+F'_{>K}\big),\qquad F'_{>K}=\sum_{|k|>K}a_k'(x)E_k^x\text{ of an independent copy }F'\text{ of }F,$$
are as there. $F_*$ is even, bounded by $M$, does not depend on $x$, and is invariant under $a_k\mapsto e^{ik\alpha}a_k$ (rotation about $x$).

**Proposition 4.1.** For $L\le\frac2\eta$ and $R\ge R_1(\eta)$: $\big|\mathbb E_Q\operatorname{avg}_x\psi_x^L(F)-\mathbb E_P\operatorname{avg}_x\psi_x^L(F)\big|\le C\big(\ell+\frac{\ell^2}L\big)\sqrt\ell\,\eta$.

*Proof.* The proof is that of [E, Prop. 5.1] with the following changes in [E, Section 4]. Averages over $x$ of functionals at the points $x+p$, $|p|\le4L$, are at most twice the averages over $D(R+4L)$.
*[E, Lemma 4.1].* The grid lines $\{y_1=\frac{iL}4\}$, $\{y_2=\frac{iL}4\}$, $|i|\le12$, at $x$ are now straight lines $\mathbf c_j(t)=x+p_j+t\mathbf e_j$, $|p_j|\le3L$. The bound $\psi_x^L\le\frac C{L^2}(L+W_x)$ has the same proof. In place of the average over the group we use: $E_k^{x+p_j}(\mathbf c_j(t))=J_k(t)e^{ik\theta_j}$ and $|J_k(t)|\le e^{|\operatorname{Im}t|}\min\big(1,\frac{(|t|/2)^{|k|}}{|k|!}\big)$ for complex $t$ give
$$S_j(x)^2\le CL\sum_{|k|\le CL}|a_k(x+p_j)|^2+C\sum_{|k|>CL}2^{-|k|}|a_k(x+p_j)|^2,$$
so $\mathbb E_Q\operatorname{avg}_xS_j(x)^2\le CL^2$ by Lemma 3.2(b).
*[E, Lemma 4.2]* uses this bound and the local entropy of the mode $a_0(x+p_j)=F(x+p_j)$; use Lemma 3.2(a) with $d=1$.
*[E, (4.1)]:* $\mathbb E_Q\operatorname{avg}_x\|F_{>K}\|^2_{C^2(B(x,4L+4))}\le C64^{-K}$ follows from Lemma 3.2(b).
*[E, Lemma 4.3]* is a statement about $\gamma_d$ and has the same proof; *[E, Lemma 4.4]* uses Lemma 3.2(a) and (4.1).
*[E, Lemma 4.5]:* $|\varpi|\le\eta^2$. Only the first term in its proof changes. Let $\hat\sigma_k=\mathbb E_P\hat\psi_x^L(F)(|a_k(x)|^2-1)$. For $m\ge K$, $\hat\psi_x^L(\sum_{|k|\le m}a_kE_k^x)$ is homogeneous of degree $0$ in the $2m+1$ real standard Gaussian coordinates of $(a_k)_{|k|\le m}$, so its correlation with $\sum_{|k|\le m}(|a_k|^2-1)$ is $0$; it differs from $\hat\psi_x^L(F)$ by at most $C2^{-m/12}$ in $L^2(P)$ [C, proof of Corollary 4.5]. Hence $\sum_{|k|\le m}\hat\sigma_k\to0$ as $m\to\infty$, and as in [E] $\sum_{|k|\le K}\hat\sigma_k=-\sum_{|k|>K}\hat\sigma_k=O(2^{-K/12})$.
Finally [E, Prop. 3.4] is replaced by Proposition 3.4, which needs the rotation invariance of $F_*$. The additional term $C\sqrt\eta K^3M/D$ is at most $\eta$ for $R\ge R_1(\eta)$, and $M\sqrt{\eta D\tau_3\ell_0}\le\eta$ by Lemma 3.3. $\square$

---

## 5. Counting, and proof of Theorems 4 and 1

Let $L_1$ be the power of $2$ with $\frac1\eta\le L_1<\frac2\eta$. Let $\Lambda(F;E)$ be the length of $\{F=0\}\cap E$.

**Lemma 5.1.** $\mathbb E_Q\Lambda(F;D(R+10L_1))\le CR^2$ if $\eta\le1$ and $R\ge R_1(\eta)$.

*Proof.* $\Lambda(F;D(R'))\le\frac1\pi\int_{D(R'+1)}\Lambda(F;B(z,1))dz$. By Crofton's formula $\Lambda(F;B(z,1))$ is at most $C$ times an average, over the lines meeting $B(z,1)$, of the number of zeros of $F$ on the chord. With $c$ the midpoint of the chord and $h(t)=F(c+te)$ Jensen's formula bounds this number by $C(\log^+\sup_{|t|\le2,\,t\in\mathbb C}|h(t)|+\log^-|F(c)|)$. As in the proof of Proposition 4.1, $\log^+\sup_{|t|\le2}|h|\le C\sum_k2^{-|k|}|a_k(c)|^2$, whose mean is bounded by Lemma 3.2(b) after averaging over $z$; and $\mathbb E_Q\operatorname{avg}\log^-|F(c)|\le2\big(\log(1+\int|z|^{-1/2}d\gamma_1)+\eta\big)$ by Lemma 3.2(a) with $d=1$. $\square$

**Lemma 5.2.** For $R\ge R_1(\eta)$: $\ \mathbb E_Q\Big|N(R)-\sum_{L\le L_1}\int_{D(R)}\psi_x^L(F)\,dx\Big|\le C\eta R^2$.

*Proof.* Almost surely $0$ is a regular value of $F$. A closed nodal curve $\gamma$ contributes to the sum the number $\sum_L\chi_L(\operatorname{diam}\gamma)\int_{D(R)}w_\gamma^L\in[0,1]$, which is $1$ if $\operatorname{diam}\gamma\le L_1$, $\gamma\subset D(R)$ and $\operatorname{dist}(\gamma,\partial D(R))\ge L_1$, and $0$ if $\operatorname{diam}\gamma\ge2L_1$ or if $\gamma$ does not come within distance $L_1$ of $D(R)$. So the difference is at most the number of closed nodal curves $\gamma\subset D(R+4L_1)$ with $\operatorname{diam}\gamma>L_1$, plus the number of those with $\operatorname{diam}\gamma\le L_1$ and $\operatorname{dist}(\gamma,\partial D(R))\le L_1$. The first number is at most $\Lambda(F;D(R+4L_1))/(2L_1)$; use Lemma 5.1. For the second one, each such $\gamma$ contributes $1$ to $\sum_{L\le L_1}\int_{\mathsf A}\psi_x^L(F)dx$ with $\mathsf A=\{||x|-R|\le3L_1\}$; as $\psi_x^L\le C$, the number is at most $C\log L_1\cdot RL_1\le\eta R^2$ for $R\ge R_1(\eta)$. $\square$

*Proof of Theorem 4.* Let $H(Q|P)\le\eta R=(C_1\eta)D$. By Lemma 5.2 for $Q$ and for $P$ and Proposition 4.1 (with $C_1\eta$ in place of $\eta$)
$$|\mathbb E_QN(R)-\mathbb E_PN(R)|\le\pi R^2\sum_{L\le L_1}C\Big(\ell+\frac{\ell^2}L\Big)\sqrt\ell\,\eta+C\eta R^2\le C\ell^{5/2}\eta R^2 .\qquad\square$$

*Proof of Theorem 1.* Let $\eta=c_1\varepsilon\log^{-5/2}(1/\varepsilon)$ with a small absolute $c_1$, and let $\mathcal A$ be one of the events $\{N(R)>(\kappa+\varepsilon)\pi R^2\}$, $\{N(R)<(\kappa-\varepsilon)\pi R^2\}$. Suppose $P(\mathcal A)>e^{-\eta R}$. Then $Q=P(\,\cdot\,|\mathcal A)$ has a bounded density and $H(Q|P)=\log\frac1{P(\mathcal A)}\le\eta R$, so by Theorem 4 $|\mathbb E_QN(R)-\mathbb E_PN(R)|\le\frac\varepsilon4\pi R^2$ if $R\ge R_0(\varepsilon)$ and $c_1$ is small. But $|\mathbb E_QN(R)-\kappa\pi R^2|\ge\varepsilon\pi R^2$, while $|\mathbb E_PN(R)-\kappa\pi R^2|\le\frac\varepsilon4\pi R^2$ for large $R$ by the theorem of Nazarov and Sodin: a contradiction. So $P(\mathcal A)\le e^{-\eta R}$ for both events. (By Faber–Krahn $N(R)\le CR^2$, so all means are finite.) $\square$

---

## 6. Proof of Theorem 2 and of Corollary 3

*Parameters.* $C_0$ is a large absolute constant, $W=C_2\varepsilon R$, $\varrho=C_5/\varepsilon$, $A=C_6\log\frac1\varepsilon$ with absolute constants chosen in Step 4 in the order $C_0,C_2,C_5,C_6$; $\varepsilon$ is small, and $R\ge R_0(\varepsilon)$ is large. Put
$$\vartheta_0=\frac W{AR},\qquad\mathfrak m=\frac{C_0}{\vartheta_0},\qquad q=\frac{A^2R}{W^2} .$$
For fixed $\varepsilon$, $\vartheta_0$ is a small constant, $\vartheta_0W=\frac{W^2}{AR}\to\infty$ and $q\to0$ as $R\to\infty$.

*Wave packets.* Let $\chi\in C_c^\infty(-1,1)$ be real with $\int\chi^2=1$. For $c\in\mathbb R$ let
$$V_c(x)=\int_{-\vartheta_0}^{\vartheta_0}\psi_c(\vartheta)e^{ix\cdot\xi(\vartheta)}\frac{d\vartheta}{2\pi},\qquad\psi_c(\vartheta)=2\sqrt\pi\,\vartheta_0^{-1/2}\chi(\vartheta/\vartheta_0)e^{-ic\vartheta}.$$
$\operatorname{Re}V_c$ and $\operatorname{Im}V_c$ belong to $\mathcal H$ and have norm $1$ (their densities $\phi$ live on two arcs of length $2\vartheta_0$ around $\pm e_1$, and $\|\operatorname{Re}V_c\|^2=\frac12\int|\psi_c|^2\frac{d\vartheta}{2\pi}$). Let $c_l=l\pi/\vartheta_0$, $l\in\mathbb Z$, and
$$B=\sqrt{\mathfrak m}\sum_{|c_l|\le W}\big(g_l\operatorname{Re}V_{c_l}+g_l'\operatorname{Im}V_{c_l}\big),\qquad F'=F+B,$$
with independent standard Gaussian $g_l,g_l'$, independent of $F$. $P'$ is the law of $F'$. $F'$ solves $\Delta u=-u$.

**Step 1 (cost).** $F'$ is a Gaussian field that differs from $F$ in at most $2(\frac{2W\vartheta_0}\pi+1)$ directions of $\mathcal H$. Let $\Gamma\ge0$ be the operator on $\mathcal H$ such that $B$ has the covariance $\langle u,\Gamma v\rangle$; then $H(P'|P)=\frac12(\operatorname{tr}\Gamma-\log\det(1+\Gamma))\le\frac12\operatorname{tr}\Gamma\le\mathfrak m\big(\frac{2W\vartheta_0}\pi+1\big)=C_0\big(\frac{2W}\pi+\frac{AR}W\big)\le2C_0W$ for $R\ge R_0(\varepsilon)$. As in [E, (6.1)], for every event $\mathcal A$ with $P'(\mathcal A)\ge\frac12$
$$P(\mathcal A)\ge\tfrac14\exp(-2H(P'|P))\ge\tfrac14\exp(-4C_0W). \tag{6.1}$$

**Step 2 (the packets in space).** *Parseval.* For multi-indices $\alpha,\beta$ and every $x$
$$\sum_{l\in\mathbb Z}\partial^\alpha V_{c_l}(x)\overline{\partial^\beta V_{c_l}(x)}=\frac2\pi\int_{-\vartheta_0}^{\vartheta_0}\chi(\vartheta/\vartheta_0)^2(i\xi(\vartheta))^\alpha\overline{(i\xi(\vartheta))^\beta}\,d\vartheta, \tag{6.2}$$
because the functions $e^{-ic_l\vartheta}$, $l\in\mathbb Z$, are orthogonal on $[-\vartheta_0,\vartheta_0]$ (with norm$^2$ $2\vartheta_0$).
*Localization.* Let $x\in D(R)$ and $c\in\mathbb R$ with $\lambda:=|x_2-c|\ge\frac{3W}A$. The phase $\Phi(\vartheta)=x\cdot\xi(\vartheta)-c\vartheta$ satisfies $|\Phi'(\vartheta)|=|x_2\cos\vartheta-c-x_1\sin\vartheta|\ge\lambda-R\vartheta_0^2-R\vartheta_0\ge\frac\lambda2$ on $[-\vartheta_0,\vartheta_0]$, since $R\vartheta_0=\frac WA$; its higher derivatives are at most $2R$. Integrating by parts $N$ times (each step costs a factor of order $\frac1{\vartheta_0\lambda}+\frac R{\lambda^2}$; here $\frac1{\vartheta_0\lambda}=q\,\frac{W/A}\lambda$ and $\frac R{\lambda^2}=q\big(\frac{W/A}\lambda\big)^2\le\frac q3\,\frac{W/A}\lambda$),
$$|\partial^\alpha V_c(x)|\le C_{N,\alpha}\sqrt{\vartheta_0}\Big(\frac{q\,W/A}{|x_2-c|}\Big)^N\qquad\text{if }|x_2-c|\ge\tfrac{3W}A. \tag{6.3}$$
Let
$$\mathsf S=\{x\in D(R):|x_2|\le(1-\tfrac4A)W\},\quad\mathsf O=\{x\in D(R):|x_2|\ge(1+\tfrac4A)W\},\quad\mathsf T=D(R)\setminus(\mathsf S\cup\mathsf O).$$
On $\mathsf O$ all centres $|c_l|\le W$ have $|x_2-c_l|\ge\frac{4W}A$. By (6.3), $\mathbb E|\partial^\alpha B(x)|^2\le C\mathfrak m\vartheta_0(\vartheta_0W+1)q^{2N}\to0$ as $R\to\infty$ (for $N$ large, $q=\frac A{\vartheta_0W}$), and by elliptic estimates
$$\sup_{x\in\mathsf O}\mathbb E\|B\|_{C^2(B(x,r))}^2\to0\qquad(R\to\infty,\ r\text{ fixed}). \tag{6.4}$$
(The part of $B(x,r)$ outside $\mathsf O$ is contained in the set where $|x_2-c_l|\ge\frac{3W}A$ for large $R$.) On $\mathsf S$ the centres with $|c_l|>W$ have $|x_2-c_l|\ge\frac{4W}A$. By (6.2) and (6.3), uniformly on $\mathsf S$,
$$\operatorname{Cov}(\partial^\alpha B(x),\partial^\beta B(x))=\operatorname{Re}\Big(\frac{2\mathfrak m}\pi\int\chi(\vartheta/\vartheta_0)^2(i\xi)^\alpha\overline{(i\xi)^\beta}d\vartheta\Big)+o(1). \tag{6.5}$$
In particular on $\mathsf S$, with $b_0:=\frac{2C_0}\pi$: $\operatorname{Var}B=b_0+o(1)$, $\operatorname{Var}\partial_1B\ge\frac{b_0}2+o(1)$, $\operatorname{Cov}(B,\partial_1B)=o(1)$, $\mathbb E|\partial_2B|^2\le b_0\vartheta_0^2+o(1)$, $\mathbb E|\partial_1^2B+B|^2\le b_0\vartheta_0^4+o(1)$. Moreover on $D(R)$ all second moments of derivatives of $B$ up to order $3$ are at most $C(C_0)$, by (6.2).

**Step 3 (counting).** Let $\theta_x=\sum_{L\le\varrho'}\psi_x^L$ with $\varrho'$ the power of $2$ in $[\varrho,2\varrho)$ and $\psi_x^L$ as in Section 4. Each closed nodal curve $\gamma\subset D(R)$ of $F'$ belongs to at least one of the following classes.
*(a) $\gamma\subset\mathsf S$.* On such a curve $x_2$ attains its maximum at a point where the tangent is horizontal and hence $\partial_1F'=0$. So the number of these curves is at most $\mathcal T=\#\{x\in\mathsf S:F'(x)=\partial_1F'(x)=0\}$. By the Kac–Rice formula, the conditional bounds of [E, Step 3(iii)] and Step 2,
$$\mathbb E\mathcal T\le\int_{\mathsf S}\frac{C}{\sqrt{\operatorname{Var}F'\operatorname{Var}\partial_1F'}}\big(\mathbb E|\partial_2F'|^2\,\mathbb E|\partial_1^2F'+F'|^2\big)^{1/2}dx\le\frac{C_4}{C_0}|\mathsf S|\qquad(R\ge R_0(\varepsilon)),$$
since $\operatorname{Var}F',\operatorname{Var}\partial_1F'\ge cC_0$ and $\operatorname{Cov}(F',\partial_1F')=o(1)$ there, while $\mathbb E|\partial_2F'|^2\le1+b_0\vartheta_0^2+o(1)\le2$ and $\mathbb E|\partial_1^2F'+F'|^2\le C$ for small $\vartheta_0$. (On $\{F'=0\}$, $\partial_1^2F'=\partial_1^2F'+F'$.)
*(b) $\gamma$ meets $\partial\mathsf S$.* Their number is at most the number of zeros of $F'$ on two segments of length at most $2R$; its mean is at most $C(C_0)R=o(R^2)$.
*(c) $\operatorname{diam}\gamma>\varrho'$.* Their number is at most $\Lambda(F';D(R))/(2\varrho')$, and $\mathbb E\Lambda(F';D(R))\le C(C_0)R^2$ (Kac–Rice; $\operatorname{Var}F'\ge1$ and the second moments of $\nabla F'$ are bounded by Step 2). So with probability at least $\frac78$ it is at most $C_7(C_0)R^2/\varrho$.
*(d) $\operatorname{diam}\gamma\le\varrho'$ and $\gamma$ meets $\mathsf T$.* Each such $\gamma$ contributes $1$ to $\int\theta_x(F')dx$ over the $3\varrho'$-neighbourhood of $\mathsf T$. Since $0\le\psi_x^L\le C$ for every solution [C, Lemma 4.3], their number is at most $C\log(2\varrho)\big(|\mathsf T|+C\varrho R\big)$, and $|\mathsf T|\le\frac{32WR}A$.
*(e) $\operatorname{diam}\gamma\le\varrho'$ and $\gamma\subset\mathsf O$.* Their number is at most $\int_{\mathsf O}\theta_x(F')dx+C\log(2\varrho)\varrho R$. By (6.4) and [C, Lemma 4.4] $\sup_{x\in\mathsf O}\mathbb E|\theta_x(F')-\theta_x(F)|\to0$, and by [C, Corollaries 3.3 and 4.5] $\operatorname{Cov}(\theta_x(F),\theta_y(F))\to0$ as $|x-y|\to\infty$; so $\int_{\mathsf O}\theta_x(F)dx=|\mathsf O|\,\mathbb E\theta_0(F)+o(R^2)$ in probability. Finally $\mathbb E\theta_0(F)\le\kappa$: comparing $\int_{D(R)}\theta_xdx$ with the number of closed nodal curves of diameter at most $2\varrho'$ meeting $D(R)$ gives $\pi R^2\mathbb E\theta_0\le\mathbb EN(R+C\varrho)$ for all $R$.

**Step 4 (conclusion).** With probability at least $\frac12$, for $R\ge R_0(\varepsilon)$,
$$N(R;F')\le\kappa|\mathsf O|+\frac{8C_4}{C_0}|\mathsf S|+\frac{C_7(C_0)R^2}\varrho+C\log(2\varrho)\frac{32WR}A+o(R^2).$$
($\mathcal T\le8\mathbb E\mathcal T$ with probability $\ge\frac78$.) For small $\varepsilon$, $|\mathsf S|\le4.1\,WR$ and $|\mathsf O|=\pi R^2-|\mathsf S\cup\mathsf T|\le\pi R^2-3.9\,WR$. Choose $C_0$ with $\frac{8C_4}{C_0}\le\frac\kappa{41}$, then $C_2$ with $3\kappa C_2=2\pi$, then $C_5$ with $C_7(C_0)/C_5\le\frac{\kappa C_2}{10}$, then $C_6$ so large that $\frac{32C\log(2C_5/\varepsilon)}{C_6\log(1/\varepsilon)}\le\frac\kappa{10}$ for small $\varepsilon$. Then
$$N(R;F')\le\kappa\pi R^2-\kappa WR\Big(3.9-0.1-0.1-0.1\Big)+o(R^2)\le\kappa\pi R^2-3\kappa WR+o(R^2)=(\kappa-2\varepsilon)\pi R^2+o(R^2).$$
So $P'\{N(R)<(\kappa-\varepsilon)\pi R^2\}\ge\frac12$ for $R\ge R_0(\varepsilon)$, and (6.1) with $W=C_2\varepsilon R$ gives Theorem 2. $\square$

*Proof of Corollary 3.* As [E, Corollary 3]: for $p>1$ Theorem 1 gives the bound with exponent $\varepsilon^p$ for small $\varepsilon$ and $R\ge R_0(\varepsilon)$, and for $R<R_0(\varepsilon)$ and for $\varepsilon$ not small one enlarges $C(\varepsilon)$ and decreases $c_0$. If $p$ is admissible, Theorem 2 gives $c_0\varepsilon^p\le C\varepsilon$ for all small $\varepsilon$, so $p\ge1$. $\square$

---

## 7. Remarks (not part of the claims)

**7.1. The variance.** Theorem 1 holds only for $R\ge R_0(\varepsilon)$ (the proof gives $R_0(\varepsilon)=\varepsilon^{-C}$), so integrating it gives a bound for $\operatorname{Var}N(R)$ that is weaker than $O(R^3)$ from `targets/nodal-variance-cubic`. The two results are independent.

**7.2. The sphere and the plane.** On the sphere the cheapest strategy found in [E] uses the harmonics concentrated near one great circle. In the plane the analogue is a strip through the centre. A packet that travels along the strip over a distance $2R$ spreads by $2R\vartheta_0$, so one needs $R\vartheta_0\ll W$. The packets that stay in the strip number about $W\vartheta_0$, and each must be enlarged by a factor of order $1/\vartheta_0$ to dominate the field, so the cost is of order $W$ whatever $\vartheta_0$ is, as long as $\vartheta_0W\gg1$. The strategy with modes concentrated near the boundary circle $|x|=R$ only gives $\exp(-C\sqrt\varepsilon R)$.

**7.3. Other counts.** Theorem 4 holds for the number of components of bounded diameter and, with the same proof, for discs replaced by bounded convex domains $R\mathcal D$ (only the Agmon–Hörmander inequality on balls and the boundary estimate of Lemma 5.2 are used).

## 8. Match with the sheet, literature, novelty

*N225, item (1)* records, for every $\gamma>0$, $\mathbb P(|N(R)-m_R|>\varepsilon R^2)\le C_\gamma\exp(-c_\gamma\varepsilon^{3+\gamma}R)$ (this project). Theorem 1 improves the exponent to $1$ up to a logarithm, for $R\ge R_0(\varepsilon)$, and Theorem 2 shows that it cannot be improved further. (A bound uniform in $R\ge1$ with $\varepsilon^{3+\gamma}$, as in item (1), is not implied by Theorem 1 for small $R$.)

*Known.* L. Priya (Ann. Inst. H. Poincaré Probab. Stat. 62 (2026) 1926–1968, Theorem 1.6): $\mathbb P\{|N(R)/(\pi R^2)-\kappa|>\varepsilon\}\le A e^{-a\varepsilon^{16}R}$, and lower bounds of the form $e^{-C(\kappa')R}$ for the probability of a small count (Theorem 1.8), without a rate as the deviation tends to $0$. F. Nazarov, M. Sodin: exponential concentration for random spherical harmonics with $\varepsilon^{15}$. No upper bound with a power of $\varepsilon$ below $3$, and no lower bound of the form $e^{-C\varepsilon^pR}$ with a definite $p$ was found (the searches in [E, Section 11], and the searches recorded for N225 in `catalog/recheck/sweep2_C2.md`). *New as far as we can tell:* Theorems 1, 2, 4 and Corollary 3 for the plane wave; the transfer of the entropy method of [E] from an average over a compact group to an average over a disc, where the second-order term at time $0$ is controlled by its trace and by the decay of $\kappa_R$; the strip strategy of Section 6.

## 9. Steps an auditor should attack hardest

1. Proposition 3.4: the Hessian at time $0$, which on the sphere is a multiple of the identity; here only its trace is small, and the rest is estimated through $|\widehat A(\alpha)-\widehat A(0)|\le CK^3M\alpha^2$ and the decay of $\kappa_{R'}$.
2. Itô's formula for functions of infinitely many coordinates, and the reduction to laws $Q_m$ with a finite-dimensional drift.
3. Lemma 3.2(b) and its use in Section 4 for the points $x+p$ outside $D(R)$; the length bound of Lemma 5.1 under $Q$.
4. Lemma 5.2: components near $\partial D(R)$, and large components.
5. Step 2 of Section 6: the localization of the packets over the whole strip of length $2R$ (non-stationary phase with $q\to0$), and the identity (6.2), which gives the exact local covariance in the strip.
6. Step 3 (d): the transition region; its area is made small through $A=C_6\log\frac1\varepsilon$, because only the deterministic bound $\theta_x\le C\log\varrho$ is available there.
7. Dependence on [E]: any error in [E, Prop. 3.4 or Section 4] would also affect Theorem 1 here. Theorem 2 depends only on [C, Lemmas 4.3, 4.4, Corollaries 3.3, 4.5].

## 10. Proposed text for the sheet N225 (item (1))

```latex
\item[(1$'$)] \emph{Concentration with the optimal power.} Let $\kappa$ be the mean number of nodal components of the random plane wave per
unit area. There are absolute constants $c,C,\varepsilon_0>0$ such that for $0<\varepsilon\le\varepsilon_0$ and $R\ge R_0(\varepsilon)$
\[
\P\Bigl\{\Bigl|\frac{N(R)}{\pi R^2}-\kappa\Bigr|>\varepsilon\Bigr\}\le2\exp\Bigl(-\frac{c\,\varepsilon}{\log^{5/2}(1/\varepsilon)}R\Bigr),
\qquad
\P\Bigl\{\frac{N(R)}{\pi R^2}<\kappa-\varepsilon\Bigr\}\ge e^{-C\varepsilon R}.
\]
So, up to the logarithm, the exponent $\varepsilon$ is optimal (before: $\varepsilon^{16}$ in \cite{Pri26}, $\varepsilon^{3+\gamma}$ in (1),
where the bound holds for all $R\ge1$). \emph{Proof in brief.} Upper bound: the entropy argument of N087 with averages over the disc in place
of the sphere and the Agmon--H\"ormander inequality in place of Schur's lemma. Lower bound: enlarge the variance of the wave packets that
travel along a strip of width $W\sim\varepsilon R$ through the centre; this costs relative entropy $O(W)$ and removes most components in the
strip, where the field becomes a small perturbation of a plane wave (tangency count by Kac--Rice).
```

## Errata after the audit (22 December 2026, 05:13 PT)

The hostile audit and the blind reconstruction found no error in the proofs; nothing above was changed. Editorial corrections and simplifications:

- **F1** (Section 5, proof of Theorem 4). Proposition 4.1 is applied with $\eta'=C_1\eta$, $C_1\ge1$. Then $\eta'$ is to be used in all of Sections 4 and 5, also in the choice $\frac1{\eta'}\le L_1<\frac2{\eta'}$.
- **F2** (Section 6). (6.3) is needed, and proved in the same way, for $|x|\le R+r+1$ with a fixed $r$, because (6.4) uses balls that may leave $D(R)$.
- **F3** (wording). In the status paragraph "see 8.1" should be "see 7.1". The source "[S, …]" is not used. In Step 3 of Section 6 class (b) is not needed: a curve that meets $\partial\mathsf S$ and is not contained in $\mathsf S$ meets $\mathsf T$.
- **S1** (from the audit). Theorem 2 has a complete proof of half a page that does not use [C]: shift $F$ by $h(x)=a\cos(x_1)g(x_2/W)+o(1)$ with a fixed large $a$ and a flat-topped cut-off $g$; $\|h\|^2\le2a^2W$. It is enough to bound the mean of the count of $F+h$; then use Markov's inequality and the Cameron–Martin formula. This proof is on the sheet N225; details in `audit_hostile_A.md`, Section 6.
- **S2** (from the audit). Lemma 3.1 in one line: $\operatorname{avg}_x|a_k(x)|^2$ is the quadratic form of the convolution with $\frac{2J_1(s)}s$, $s=2R'|\sin\frac\alpha2|$, whose integral over $\alpha$ is $O(1/R)$.
- **S3** (as in [E, S1]). With $F_*(a)=\hat\psi_x^L(\Pi_x^*a)$ the number $\varpi$ is exactly $0$, and the replacement of [E, Lemma 4.5] is not needed.
- **B1** (from the blind reconstruction, checked line by line by the auditor). In Theorems 1 and 4 $\log^{5/2}$ can be replaced by $\log$. Two changes: (i) in the proof of Proposition 3.4 use Hardy's inequality in time, $\int_0^1v(t)\int_0^t\frac{v(r)}{1-r}drdt\le2\|v\|_2^2$ and its second-order version, instead of the Cauchy–Schwarz inequality; then $\sqrt{\ell_0}$ disappears, and no smoothing of $F_*$ is needed; (ii) treat all components of diameter at most $4\log(1/\eta)$ in one window, and only the larger ones dyadically, with the cut-off $C/L$. See `blind_reconstruction_A.md`, Section 4. The sheet has this version.
- **Effective form** (checked by the auditor only). In Theorem 1, with $\log^{5/2}$ as stated above, one can take $R_0(\varepsilon)=\varepsilon^{-5}$.
- **Credit.** Lemma 3.1 for $k=0$ is used for the same purpose in Priya's paper.
