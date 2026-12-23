Curated by Paata Ivanisvili

# Blind reconstruction B (level 1), target nodal-variance-cubic: exponent 8/3 and better

First version: 22 December 2026, 02:41 PT (complete proofs, before any search for this statement). Final version: 02:43 PT.

## 0. Verdict

| Statement | Verdict | Where |
|---|---|---|
| $\operatorname{Var}N(f_n)\le Cn^{8/3}$ | **VALID** | follows from the next line |
| **Theorem 1.** $\operatorname{Var}N(f_n)\le Cn^{5/2}$ for all $n\ge1$, $C$ absolute | **proved here** | Sections 2–4 |
| **Theorem 2.** If $n\ge40$, $A\ge1$, $a\in[0,1]$ and $m_n(L)\le AL^a$ for $1\le L\le n/40$, then $\operatorname{Var}N(f_n)\le C_aA^2n^{3/2+a}$ for $a>\frac12$, $\le CA^2n^2(\log n)^3$ for $a=\frac12$, $\le C_aA^2n^2\log n$ for $a<\frac12$ | **proved here** | Section 4 |
| **Theorem 3.** $\operatorname{Var}N(R)\le CR^{5/2}$, $R\ge1$, for the random plane wave | **proved here** | Section 5 |

Here $m_n(L)$ is, as in the statements file A, the $L^2$ norm of the number of components of $\{f_n=0\}$ in a disc of radius $4L/n$ with diameter in $[\frac L{4n},\frac{4L}n]$.

**Route.** The proof is the one of report A (`blind_reconstruction_A.md`) with a better estimate for the chaos of order $\ge4$. Two local functionals of range $L$ at distance $r$ are correlated only through waves that travel along the line between them. Report A used the bound $(CL^2/r)^2$ for the correlation of all four factors. Here two of the four factors give $CL^2/r$, and for the remaining two one integrates first over the position: this is a one-particle operator, and it gains a factor $L$. So $\operatorname{Var}N_L\lesssim n^2L^{-1}m_n(L)^2$ for $L\le\sqrt n$ and $\lesssim(n/L)^3m_n(L)^2$ for $L\ge\sqrt n$. With the trivial bound $m_n(L)\le CL$ the maximum is $n^{5/2}$, at $L=\sqrt n$.

The main inequality is (sums over powers of two, $n\ge40$)
$$(\operatorname{Var}N(f_n))^{1/2}\le C\sum_{L\le\sqrt n}\frac n{L^{1/2}}\Bigl(1+\log\frac n{L^2}\Bigr)^{1/2}m_n(L)+C\sum_{\sqrt n<L\le n/40}\Bigl(\frac nL\Bigr)^{3/2}m_n(L)+Cn(\log n)^{1/2}.\tag{$**$}$$

## 1. What is used from report A

All conventions are those of report A: distances and areas on the sphere are scaled by $n$ (total area $4\pi n^2$), $r(x,y)=n\sin\angle(x,y)$, $H$ is the space with reproducing kernel $K$, $(e_m^x)$ are the angular modes about $x$, $V_x^M=\operatorname{span}\{e_m^x:|m|\le M\}$ with projection $\Pi_x=\Pi_x^M$ and $\sigma$-algebra $\mathcal F_x^M$, $Q_k$ is the projection to the chaos of order $k$, $n\ge n_0$. I use:

* **(A1)** Lemma 1: $\mathbb E[I_k(s)I_k(t)]=k!\langle s,t\rangle$; if $u$ is $\mathcal F_x^M$-measurable, then $Q_ku=I_k(\tau)$ with $\tau\in\operatorname{Sym}^k(V_x^M)$; conditional expectations on $\mathcal F_x^M$ commute with $Q_k$.
* **(A2)** The proof of Lemma 2: with $\nu=n+\frac12$, $u=R_m\sqrt{\sin\theta}$, $q=\nu^2-\frac{m^2-1/4}{\sin^2\theta}$, $S=u^2+u'^2/q$, $W=qS$ one has $u''+qu=0$, $\int_0^{\pi/2}u^2d\theta=\frac1{2\nu}$, $W'=q'u^2$; if $|m|\le M\le c_1n$, then on $[\frac{4M}\nu,\frac\pi2]$ $q$ is between $\frac56\nu^2$ and $\frac76\nu^2$, and any two values of $S$ differ at most by the factor $\frac75$.
* **(A3)** Lemma 2(b) and Lemma 3: $\Pi_y\le\frac CM\int_{B(y,C_1M)}K_z\otimes K_z\,dz$ and $\|\Pi_x\Pi_y\|^2\le w(x,y):=\min\bigl(1,\frac{C_2M^2}{r(x,y)}\bigr)$, $C_2\ge1$ (on the sphere for $1\le M\le c_1n$).
* **(A4)** The local functionals $U_x=U_x^L$ with $N_L=\int U_x\,dx$ and $\|U_x\|\le CL^{-2}m_n(L)$, see (2.3); $N(f_n)=\sum_LN_L+N_\infty$ with $\|N_\infty-\mathbb EN_\infty\|\le Cn$.
* **(A5)** The stability estimate (2.6): $\|U_x-\mathbb E[U_x|\mathcal F_x^M]\|\le CL^{-2}e^{-c_2M}$ for $M\ge C_0L$. Report A states it on the sphere for $L\le\sqrt n$. It holds for $1\le L\le c_3n$ with a small absolute constant $c_3$: the proof (Lemmas 4–6 there) uses only that $B(x,6L)$ is a disc of small geodesic radius and that $M\ge C_0L$; the restriction $L\le\sqrt n$ is never used in it.
* **(A6)** Section 4, Step 1: $N_L-\mathbb EN_L=Q_{\ge4}N_L=\int Q_{\ge4}U_x\,dx$, because $N_L$ is even, isotropic and invariant under $f\mapsto\lambda f$.
* **(A7)** Section 3: $m_n(L)\le CL$ (and $m(L)\le CL$ for the plane wave).

## 2. The mass of one mode

**Lemma 1.** *Let $M\ge1$ (on the sphere $M\le c_1n$) and $|m|\le M$. Then for all $\rho\ge0$*
$$\int_{\{z:\,r(x,z)\le\rho\}}e^x_m(z)^2\,dz\le C(\rho+M).$$

*Proof.* On the sphere $|e^x_m|$ takes the same values at $z$ and $-z$, so it is enough to consider $\theta=\angle(x,z)\le\frac\pi2$, where $n\theta\le\frac\pi2r$. The mass of $\{\theta\le\theta_1\}$ is $2\pi n^2\int_0^{\theta_1}u^2d\theta$. Let $\alpha=4\max(|m|,1)/\nu$.

*(i) $u^2\le C/\nu$ on $[\alpha,\frac\pi2]$.* Use (A2) with $\max(|m|,1)$ in place of $M$. From $(uu')'=u'^2-qu^2$ and $uu'=0$ at $\frac\pi2$ (symmetry),
$$\int_\alpha^{\pi/2}W\,d\theta=2\int_\alpha^{\pi/2}qu^2\,d\theta-(uu')(\alpha)\le\tfrac73\nu^2\cdot\tfrac1{2\nu}+C\nu\sup S .$$
The left side is at least $c\nu^2\sup S$, where the supremum is over $[\alpha,\frac\pi2]$. So $\sup S\le C/\nu$ for $n\ge n_0$, and $u^2\le S$.

*(ii) $\int_0^\alpha u^2d\theta\le C\max(|m|,1)/\nu^2$.* For $m=0$ use $u^2\le\theta$. Let $m\ne0$. Then $u=O(\theta^{|m|+1/2})$ at $0$, so $W(0+)=0$ and
$$C\nu\ge\nu^2\cdot\tfrac76S(\alpha)\ge W(\alpha)=\int_0^\alpha q'u^2\,d\theta,\qquad q'=\frac{2(m^2-\frac14)\cos\theta}{\sin^3\theta}\ge\frac{cm^2}{\alpha^3}\quad\text{on }(0,\alpha).$$
Hence $\int_0^\alpha u^2\le C\nu\alpha^3m^{-2}\le C|m|\nu^{-2}$.

Adding (i) and (ii) we get for $\theta_1=\frac{\pi\rho}{2n}$ the bound $Cn^2(\frac M{\nu^2}+\frac{\theta_1}\nu)\le C(M+\rho)$. In the plane the same proof works with $u=\sqrt rJ_m(r)$, $q=1-\frac{m^2-1/4}{r^2}$ and $\nu=1$; there $S\to\frac2\pi$ at infinity gives (i). $\square$

## 3. The key estimate

Let $\Omega$ be the sphere, $D=n$, or $\Omega=D_R$ in the plane, $D=R\ge1$, as in report A.

**Proposition 2.** *Let $M\ge1$ (on the sphere $M\le c_1n$) and let $u_x$, $x\in\Omega$, be jointly measurable, $u_x$ measurable with respect to $\mathcal F_x^M$, $\|u_x\|\le s$. Then*
$$\Bigl\|\int_\Omega Q_{\ge4}u_x\,dx\Bigr\|^2\le C\,D^2s^2\,M\min\Bigl\{M^2\Bigl(1+\log_+\frac D{M^2}\Bigr),\,D\Bigr\}.$$

(Report A has $M^4(1+\log_+\frac D{M^2})$ here.)

*Proof.* If $M>D$ (possible only in the plane), the triangle inequality gives $|\Omega|^2s^2\le CD^4s^2\le CD^3Ms^2$. Let $M\le D$.

*Step 1: two factors are enough for the decay.* Let $k\ge4$ and $Q_ku_x=I_k(\tau_x)$, $\tau_x\in\operatorname{Sym}^k(V_x^M)$. For an operator $B$ on $H$ let $B^{(i)}$ be $B$ acting on the $i$-th factor of $H^{\otimes k}$. Put $A=\Pi_x\Pi_y$. Since $\Pi_x^{(i)}\tau_x=\tau_x$ and $\Pi_y^{(i)}\tau_y=\tau_y$ for all $i$,
$$\langle\tau_x,\tau_y\rangle=\langle\tau_x,A^{(1)}A^{(2)}\cdots A^{(k)}\tau_y\rangle=\bigl\langle\Pi_y^{(1)}\tau_x,\;A^{(3)}\cdots A^{(k)}\,\Pi_x^{(2)}\tau_y\bigr\rangle .$$
Here I used $(A^{(1)})^*\tau_x=\Pi_y^{(1)}\Pi_x^{(1)}\tau_x=\Pi_y^{(1)}\tau_x$ and $A^{(2)}\tau_y=\Pi_x^{(2)}\tau_y$. By the symmetry of $\tau_y$, $\|\Pi_x^{(2)}\tau_y\|=\|\Pi_x^{(1)}\tau_y\|$. There are $k-2\ge2$ remaining factors $A$, and $\|A\|^2\le w(x,y)\le1$. So
$$|\langle\tau_x,\tau_y\rangle|\le w(x,y)\,\|\Pi_y^{(1)}\tau_x\|\,\|\Pi_x^{(1)}\tau_y\|\le\tfrac12w(x,y)\bigl(\|\Pi_y^{(1)}\tau_x\|^2+\|\Pi_x^{(1)}\tau_y\|^2\bigr).\tag{3.1}$$

*Step 2: reduction to one particle.* $\|\Pi_y^{(1)}\tau_x\|^2=\langle\Pi_y^{(1)}\tau_x,\tau_x\rangle$. Multiply (3.1) by $k!$, integrate over $x,y\in\Omega$, and use the symmetry in $x,y$:
$$k!\iint_{\Omega\times\Omega}|\langle\tau_x,\tau_y\rangle|\,dx\,dy\le\int_\Omega k!\,\langle\mathcal T_x^{(1)}\tau_x,\tau_x\rangle\,dx,\qquad\mathcal T_x=\int w(x,y)\,\Pi_y\,dy,$$
where $y$ runs over the sphere, or over $\{|y-x|\le2R\}$ in the plane. Since $\tau_x\in(V_x^M)^{\otimes k}$, the integrand is at most $\|\Pi_x\mathcal T_x\Pi_x\|\,k!\|\tau_x\|^2$. Summing over $k\ge4$ and using $\sum_kk!\|\tau_x^{(k)}\|^2\le\|u_x\|^2\le s^2$,
$$\Bigl\|\int_\Omega Q_{\ge4}u_x\,dx\Bigr\|^2\le|\Omega|\,s^2\,\sup_x\|\Pi_x\mathcal T_x\Pi_x\| .\tag{3.2}$$

*Step 3: the eigenvalues of $\mathcal T_x$.* The operator $\mathcal T_x$ is self-adjoint and commutes with the rotations about $x$, because $w(x,y)$ depends only on the distance and $\Pi_{Oy}=O\Pi_yO^{-1}$. The spaces $\operatorname{span}(e_m^x,e_{-m}^x)$, $m\ge0$, are irreducible and pairwise inequivalent. So $\|\Pi_x\mathcal T_x\Pi_x\|=\max_{|m|\le M}t_m$ with $t_m=\langle\mathcal T_xe_m^x,e_m^x\rangle$. By (A3)
$$t_m=\int w(x,y)\,\langle\Pi_ye_m^x,e_m^x\rangle\,dy\le\frac CM\int w(x,y)\int_{B(y,C_1M)}e_m^x(z)^2\,dz\,dy .$$
If $d(y,z)<C_1M$, then $w(x,y)\le C\min(1,\frac{M^2}{r(x,z)})$. Indeed $|r(x,y)-r(x,z)|\le C_1M$; if $r(x,z)\ge2C_1M$, then $r(x,y)\ge\frac12r(x,z)$; otherwise the right side is at least $\frac C{2C_1}\ge1$. Integrating over $y$ first,
$$t_m\le CM\int\min\Bigl(1,\frac{M^2}{r(x,z)}\Bigr)e_m^x(z)^2\,dz .$$
By Lemma 1 the mass of $\{r(x,z)\le\rho\}$ is at most $C\rho$ for $\rho\ge M$. If $M^2\le D$, split at $r=2^jM^2$, $0\le j\le C+\log_2\frac D{M^2}$: every piece contributes at most $C2^{-j}2^jM^2$, so $t_m\le CM^3(1+\log\frac D{M^2})$. If $M^2>D$, the integral is at most the whole mass, $t_m\le CMD$. With $|\Omega|\le CD^2$ and (3.2) the proposition follows. $\square$

## 4. Proof of Theorems 1 and 2

**Step 1.** Let $1\le L\le c_3n$, $c_3$ small. I claim
$$\|N_L-\mathbb EN_L\|\le\frac{Cn}{L^2}\bigl(m_n(L)+e^{-cL}\bigr)\Bigl(L\min\Bigl\{L^2\Bigl(1+\log_+\frac n{L^2}\Bigr),\,n\Bigr\}\Bigr)^{1/2}.\tag{4.1}$$
Let $M_0$ be the least integer $\ge C_0L$, $M_j=2^jM_0$, and let $J$ be the largest $j$ with $M_j\le c_1n$ ($J\ge0$ if $c_3$ is small). Decompose
$$U_x=D^0_x+\sum_{j=1}^JD_x^j+\mathcal R_x,\qquad D^0_x=\mathbb E[U_x|\mathcal F_x^{M_0}],\quad D_x^j=\mathbb E[U_x|\mathcal F_x^{M_j}]-\mathbb E[U_x|\mathcal F_x^{M_{j-1}}].$$
By (A4), (A5): $\|D_x^0\|\le CL^{-2}m_n(L)$, $\|D_x^j\|\le CL^{-2}e^{-c_2M_j/2}$, $\|\mathcal R_x\|\le Ce^{-cn}$. The term $\mathcal R_x$ contributes at most $4\pi n^2Ce^{-cn}$, which is less than the right side of (4.1) with $m_n(L)$ replaced by $e^{-cL}$, if $c$ in (4.1) is small. Write $\Psi(M)=M\min\{M^2(1+\log_+\frac n{M^2}),n\}$. Since $\Psi(M_j)\le C(M_j/L)^3\Psi(L)$, Proposition 2 gives
$$\Bigl\|\int Q_{\ge4}D_x^0dx\Bigr\|\le\frac{Cn}{L^2}m_n(L)\Psi(L)^{1/2},\qquad\sum_{j\ge1}\Bigl\|\int Q_{\ge4}D_x^jdx\Bigr\|\le\frac{Cn}{L^2}\Psi(L)^{1/2}\sum_{j\ge1}\Bigl(\frac{M_j}L\Bigr)^{3/2}e^{-c_2M_j/2},$$
and the last sum is at most $Ce^{-cL}$. With (A6) this proves (4.1).

**Step 2.** For $c_3n<L\le n/40$ the triangle inequality gives $\|N_L-\mathbb EN_L\|\le4\pi n^2\cdot CL^{-2}m_n(L)\le C(n/L)^{3/2}m_n(L)$. For $L\le\sqrt n$ the last factor in (4.1) is $L^{3/2}(1+\log\frac n{L^2})^{1/2}$, for $L\ge\sqrt n$ it is at most $(Ln)^{1/2}$. Add over $L=2^i\le n/40$ and use (A4) for $N_\infty$. The terms $e^{-cL}$ contribute at most $Cn(\log n)^{1/2}$. This is $(**)$.

**Step 3 (Theorem 1).** By (A7) $m_n(L)\le CL$. With $L\in(2^{-l-1}\sqrt n,2^{-l}\sqrt n]$ in the first sum,
$$\sum_{L\le\sqrt n}nL^{1/2}\Bigl(1+\log\frac n{L^2}\Bigr)^{1/2}\le n^{5/4}\sum_{l\ge0}2^{-l/2}(3+2l)^{1/2}\le Cn^{5/4},\qquad\sum_{L>\sqrt n}n^{3/2}L^{-1/2}\le Cn^{5/4}.$$
So $\operatorname{Var}N(f_n)\le Cn^{5/2}$ for $n\ge n_0$, and for $n<n_0$ use $N(f_n)\le n^2$. In particular $\operatorname{Var}N(f_n)\le Cn^{8/3}$. $\square$

**Step 4 (Theorem 2).** Let $m_n(L)\le AL^a$. The second sum in $(**)$ is at most $CAn^{3/2}\sum_{L>\sqrt n}L^{a-3/2}\le CAn^{3/4+a/2}$, since $a-\frac32\le-\frac12$. The first sum is $CAn\sum_{L\le\sqrt n}L^{a-1/2}(1+\log\frac n{L^2})^{1/2}$. This is at most $C_aAn^{3/4+a/2}$ if $a>\frac12$, at most $CAn(\log n)^{3/2}$ if $a=\frac12$, and at most $C_aAn(\log n)^{1/2}$ if $a<\frac12$. The remainder $Cn(\log n)^{1/2}$ is smaller than these bounds up to constants, as $A\ge1$. For $40\le n<n_0$ everything is trivial. $\square$

## 5. The random plane wave

**Proof of Theorem 3.** I use Section 5 of report A: $N(R)=\sum_LN_L(R)$ with $N_L(R)=0$ for $L\ge4R$, and $F_L=\int_{D_R}U_x^L\,dx$. For $1\le L\le R$ three estimates hold.

* *Boundary.* $\|N_L(R)-F_L\|\le C(1+\frac RL)m(L)\le CR$. This is (5.2) there; it was stated for $L\le\sqrt R$, but the annulus $\{||z|-R|<8L\}$ is covered by $C(1+R/L)$ discs of radius $4L$ for all $L\le R$.
* *Second chaos.* $\|Q_2F_L\|^2\le CRL$. This is (5.6) there, and its proof does not use $L\le\sqrt R$. Odd chaos vanishes.
* *Chaos of order $\ge4$.* Decompose $U_x=\sum_{j\ge0}D_x^j$ with $M_j=2^jM_0$, $M_0$ the least integer $\ge C_0L$, as in Section 4, now with infinitely many $j$. Proposition 2 for $\Omega=D_R$ gives, exactly as in (4.1),
$$\|Q_{\ge4}F_L\|\le\frac{CR}{L^2}\bigl(m(L)+e^{-cL}\bigr)\Bigl(L\min\Bigl\{L^2\Bigl(1+\log_+\frac R{L^2}\Bigr),R\Bigr\}\Bigr)^{1/2}.$$

For $R<L<4R$ we have $\|N_L(R)\|\le Cm(L)\le CR$. Adding over $L=2^i$,
$$(\operatorname{Var}N(R))^{1/2}\le C\sum_{L\le\sqrt R}\frac R{L^{1/2}}\Bigl(1+\log\frac R{L^2}\Bigr)^{1/2}m(L)+C\sum_{\sqrt R<L\le R}\Bigl(\frac RL\Bigr)^{3/2}m(L)+CR\log(2R).\tag{5.1}$$
With $m(L)\le CL$ the right side is at most $CR^{5/4}$. $\square$

*Addition.* By Step 5 of Section 5 of report A, $m(L)=o(L)$ as $L\to\infty$. As in Step 6 there, (5.1) gives $\lim_{R\to\infty}R^{-5/2}\operatorname{Var}N(R)=0$.

## 6. A second derivation of the exponent 8/3

This is a check of the claim that does not use Section 2 or Proposition 2. Notation as in Section 3, $1\le M\le c_1n$, on the sphere.

*(a)* $\ \bigl\|\int Q_{\ge4}u_x\,dx\bigr\|^2\le Cn^3Ms^2$. Let $T_x=\int_{B(x,C_1M)}K_z\otimes K_z\,dz$. By (A3) $T_x\ge\frac MC\Pi_x$, and $T_x$ commutes with $\Pi_x$. So every $v\in V_x^M$ can be written as $v=\int K_z\varphi(z)\,dz$ with $\varphi=1_{B(x,C_1M)}w$, $w=T_x^{-1}v\in V_x^M$, and $\|\varphi\|_{L^2(dz)}^2=\langle T_xw,w\rangle=\langle T_x^{-1}v,v\rangle\le\frac CM\|v\|^2$. Let $v_x\in V_x^M$ with corresponding $\varphi_x$. Then $\int v_xdx=\int K_z\Phi(z)dz$, $\Phi=\int\varphi_xdx$. Since only $x\in B(z,C_1M)$ contribute to $\Phi(z)$, $\|\Phi\|^2\le CM^2\int\|\varphi_x\|^2dx\le CM\int\|v_x\|^2dx$. The integral operator with kernel $K$ has norm $\frac{4\pi n^2}{2n+1}\le2\pi n$ on $L^2(dz)$. So $\|\int v_xdx\|^2\le CnM\int\|v_x\|^2dx$. The same holds for vectors with values in another Hilbert space, hence for $\tau_x\in V_x^M\otimes H^{\otimes(k-1)}$. Multiply by $k!$ and sum over $k$.

*(b)* $\ \bigl\|\int Q_{\ge4}u_x\,dx\bigr\|^2\le Cn^2M^4\bigl(1+\log_+\frac n{M^3}\bigr)s^2$. Let $\varrho=M^3\le n$ and take a partition of unity $(\beta_i)$ with at most $C(n/\varrho)^2$ functions, each supported in a disc of radius $\varrho$ and with bounded overlap. Let $\Xi_i=\int\beta_iQ_{\ge4}u_xdx$. The proof of (a), with $K$ replaced by $K(z,w)\chi(d(z,w)/\varrho)$ for a smooth cut-off $\chi$, an operator of norm at most $C\varrho$, gives $\|\Xi_i\|^2\le C\varrho M\cdot\varrho^2s^2$. For neighbouring $i,i'$ use $|\mathbb E\,\Xi_i\Xi_{i'}|\le\frac12(\|\Xi_i\|^2+\|\Xi_{i'}\|^2)$; the sum is at most $C(n/\varrho)^2\varrho^3Ms^2=Cn^2M^4s^2$. For all other pairs the points have distance at least $c\varrho$, and by Lemmas 1 and 3 of report A the sum is at most $n^2s^2\int_{\{r\ge c\varrho\}}\frac{CM^4}{r^2}dy\le Cn^2M^4s^2(1+\log\frac n\varrho)$. (Near the antipodal point the same estimate holds, because $f_n(-x)=(-1)^nf_n(x)$; there neighbouring discs are taken modulo $x\mapsto-x$.)

With $s\le CL^{-2}m_n(L)\le CL^{-1}$ and $M\sim L$, as in Section 4,
$$\|N_L-\mathbb EN_L\|^2\le C\min\Bigl\{n^2L^2\Bigl(1+\log_+\frac n{L^3}\Bigr),\ \frac{n^3}L\Bigr\}+(\text{terms with }e^{-cL}).$$
Both bounds are $n^{8/3}$ at $L=n^{1/3}$, and the sum of the square roots over $L=2^i$ is geometric on both sides. This gives $\operatorname{Var}N(f_n)\le Cn^{8/3}$ once more. (The norm bound for the kernel with cut-off. On the sphere the operator is a multiplier with the values $\lambda_l=n^2\int P_lP_n\,\chi(n\theta/\varrho)\,d\sigma$. For $l\ge\frac n2$ use $|P_l(\cos\theta)P_n(\cos\theta)|\le C(ln)^{-1/2}/\sin\theta$, which gives $|\lambda_l|\le C\varrho$. For $l<\frac n2$ Green's formula gives
$$\bigl(n(n+1)-l(l+1)\bigr)\int P_lP_n\chi\,d\sigma=\int(P_l\nabla P_n-P_n\nabla P_l)\cdot\nabla\chi\,d\sigma,$$
where $|P_l\nabla P_n|+|P_n\nabla P_l|\le Cn\varrho^{-1/2}$ and $|\nabla\chi|\le Cn/\varrho$ on a set of area $C(\varrho/n)^2$; so $|\lambda_l|\le C\varrho^{1/2}$.)

## 7. Tests

* **The key estimate in the critical order $k=4$** (`code_blind_A/check_order4.py`). For arbitrary $\tau\in(V^M)^{\otimes4}$ the integral of $\rho(g)\tau$ over the rotation group is the projection of $\tau$ to the invariant tensors, which is known explicitly in terms of Clebsch–Gordan coefficients. So the best constant in Proposition 2 for $k=4$ on the sphere can be computed: it is $\Lambda(n,M)=4\pi n^2\lambda_{\max}$ of an explicit $(2n+1)\times(2n+1)$ matrix, and the claim is $\Lambda\le CM^3(1+\log_+\frac n{M^2})$. For $n=40,80,160,320$ and $M\ge3$, $M^2\le n$, the quotient $\Lambda/\bigl(M^3(1+\log\frac n{M^2})\bigr)$ lies between $4.9$ and $6.7$. The quotient with $M^4$ decreases like $1/M$. So Proposition 2 is correct in this test and has the right order; the exponent $3$ of $M$ cannot be improved for general functionals.
* **One-particle estimates** (`code_blind_A/check_mass.py`, $n=100,300,600$, $M\le32$). The mass in Lemma 1 is at most $3.2(\rho+M)$. The integral that bounds $t_m/M$ in Step 3 of Section 3 is at most $6.2\,M^2(1+\log_+\frac n{M^2})$. The norm of the kernel with cut-off in Section 6 is about $3\varrho$ for $\varrho=10,30,90$.
* **Extremal example.** The order $M^3\log$ comes from tensors concentrated near $(\omega,\omega,-\omega,-\omega)$, that is from the square of the energy which waves of direction $\omega$ have in a disc of radius $L$. Such an energy is nearly constant along beams of width $L$ and length $L^2$.
* **Simulation of $N(f_n)$** (report A, Section 6): $\operatorname{Var}N(f_n)/n^2\approx0.11,0.14,0.12,0.12$ for $n=10,20,40,80$. No contradiction.

## 8. Remarks

* *What limits the exponent.* Only scales near $L=\sqrt n$ contribute $n^{5/2}$, and there the proof uses the trivial bound $m_n(L)\le CL$ (nodal length). By Theorem 2 a bound $m_n(L)\le AL^{1-c}$ with $c<\frac12$ gives $\operatorname{Var}N(f_n)\le CA^2n^{5/2-c}$. It is enough to know it for $n^{1/2-\delta}\le L\le n^{1/2+\delta}$ with some $\delta>0$: the other scales contribute at most $Cn^{5/2-\delta'}$ with the trivial bound. In particular every power saving in the number of disjoint nodal arcs of span $L$ in a disc of radius $L$, for spherical harmonics, improves $\frac52$.
* *Theorem C of the statements file A* is contained in Theorem 2, with a better exponent: $\frac32+a$ instead of $2+a$, and $2$ (up to $\log n$) already for $a<\frac12$.
* No Kac–Rice formula, no four-arm estimate and no percolation input is used.

## 9. Disclosure and literature

Opened for this task: my own report A and its code, and `/tmp/work/RULES_BLIND2.md`. Not opened or listed: `targets/nodal-large-components`, any other file on N091, N096, N225, the audit of the cubic target. In the task (1)–(2) of the same night I read the statements file of `nodal-half-plane`; it quotes a bound for the number of disjoint nodal arcs of span $R$ of planar fields. I do not use that bound here.

Literature (one more search after the first version was saved, 02:42 PT; see also Section 9 of report A). The best published bounds I know are $n^{4-2/15}$ for the sphere (Nazarov–Sodin) and $R^{7/2}$ for the plane wave (Beliaev–McAuley–Muirhead, Ann. Inst. Henri Poincaré Probab. Stat. 61 (2025), Corollary 1.12). I found neither the exponent $\frac83$ nor $\frac52$. The conjectured order is $n^2$. No text from a copy of this repository appeared in the results.
