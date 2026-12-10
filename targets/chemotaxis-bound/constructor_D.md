# Constructor D (fourth pass) — chemotaxis-bound, the non-radial exponent (Q2(a'))

Status: version 1 (2026-12-10, written in one 75-minute pass). Unaudited. No numerics were run (none were needed for the proofs).

Notation as in `NOTE.md` §2 and `constructor_C.md`: $r_1=2^{-1/2}$, $X$ solves $dX=\nabla H(X)\,dt+\sqrt2\,dB$ in $\mathbb R^2$,
$p_t(x,y)$ its transition density (density at $y$ of $X_t$ started at $x$), $\|P_t\|_{1\to\infty}=\operatorname{ess\,sup}_{x,y}p_t(x,y)$,
$N(\gamma,T)=\sup_{t\ge T}\|P_t\|_{1\to\infty}=\|P_T\|_{1\to\infty}$ (nonincreasing in $T$, since $P_s$ is an $L^1$ contraction).
$R=|X|$ (the radial process), $m(r)=re^{H(r)}$, $q_t$ = transition density of $R$ w.r.t. $m(r)\,dr$, $D_t(r_0,r)=e^{H(r)}q_t(r_0,r)$
(so $\mathbb P_{r_0}(R_t\in dr)=D_t(r_0,r)\,r\,dr$, and $D_t/2\pi$ is the planar density of $X_t$ started uniformly on $\{|y|=r_0\}$),
$\tau_a$ = hitting time of $a$ by $R$, $a_1=r_1+\gamma^{-1/2}$, $C_F\le0.655$. New notation:
$$A_t:=\int_0^t\frac{du}{R_u^2},\qquad M_t:=\sup_{u\le t}R_u,\qquad \vartheta(a):=\sum_{l\in\mathbb Z}e^{-l^2a}\le1+\sqrt{\pi/a},$$
$$K_\gamma:=\max\{640\pi,\ 66.9+60.9\gamma^{1/4}\},\qquad \kappa_\gamma:=K_\gamma/2\pi\le\max\{320,\ 10.7+9.7\gamma^{1/4}\}.$$

## 0. Summary

0. **Correction to the target.** The task's primary goal "$N(\gamma,1)\le C\gamma^{1/4}$ for all data" is **false**: constructor A's
   Theorem A1 (verified in the first pass, `AUDIT.md`) gives $\|P_{t_*}\|_{1\to\infty}\ge2.4\cdot10^{-4}\gamma^{1/2}/T$ at some
   $t_*\in[T,T(1+12\gamma^{-1/2})]$ for $\gamma\ge10^8$, $1\le T\le10^{-4}\gamma^{1/2}$ (point-like data at distance $\approx(\gamma T/2)^{1/2}$).
   So $\beta\ge\frac12$, not just $\beta\ge\beta_{\rm rad}=\frac14$. Before this pass: $\frac12\le\beta\le1$. **[proved, first pass]**
1. **Lemma 2.1 (skew product).** Given the radial path, $\arg X_t-\arg X_0$ is a centred Gaussian with variance $2A_t$; hence
   $\mathbb E_x f(X_t)\le\frac1{2\pi}\mathbb E_{|x|}\big[\vartheta(A_t)\int_0^{2\pi}f(R_te^{i\theta})d\theta\big]$ for $f\ge0$. **[proved]** (standard)
2. **Theorem D1 (angular–radial domination).** Let $\gamma\ge100$, $s>0$, $t\ge s+1$, $x\ne0$. For a.e. $y$,
   $$p_t(x,y)\le\frac1{2\pi}\mathbb E_{|x|}\big[\vartheta(A_s)\,D_{t-s}(R_s,|y|)\big]\le\kappa_\gamma\,\mathbb E_{|x|}[\vartheta(A_s)]\le\kappa_\gamma\Big(12.2+1.78\,\frac{|x|}{\sqrt s}\Big).$$
   **[proved]** (uses constructor C's Theorem 5.1, verified in the third pass).
3. **Corollary D1′ (data in a ball).** For $\gamma\ge100$, $t\ge2$ and $\rho_0\in L^1$ supported in $\bar B_\rho$:
   $\|P_t\rho_0\|_\infty\le\kappa_\gamma(12.2+1.78\rho)\|\rho_0\|_1$. In particular non-radial data in any fixed ball obey the radial rate
   $O(\gamma^{1/4})$, and data in $B_{c\gamma^{1/2}}$ obey $O(\gamma^{3/4})$. **[proved]** (Upper bound only; for a fixed ball the true
   order at $t\ge2$ is probably $O(1)$ — not claimed.)
4. **Theorem D2 (all data).** For $\gamma\ge100$ and $t\ge2$: $\|P_t\|_{1\to\infty}\le10^3\gamma^{3/4}$ (asymptotically
   $(48.9+o(1))\gamma^{3/4}$). Hence, with item 0, **$\frac12\le\beta_2\le\frac34$** for the exponent $\beta_2$ of $N(\gamma,2)$. **[proved]**
   For $N(\gamma,1)$ itself: the same proof gives $N(\gamma,1)\le C\gamma^{3/4}$ **[conditional on]** the radial bound
   $\sup_{t\ge1/2}\|P_t\|^{\rm rad}_{1\to\infty}\le C\gamma^{1/4}$ (Theorem 5.1 of C at time $\frac12$ instead of $1$; not checked here).
   Any fixed $T>1$ works with a $T$-dependent constant **[proved]** (take $s=t-1\ge T-1$).
5. **Q2(b).** Granting the route of Remark 6.3 in the form of the paper's Remark rem:route (as in B's Corollary D), Theorem D2 lowers the
   coefficient of $\log\gamma$ in the delay for general nonnegative data from $2/c$ to $3/(2c)$, and Corollary D1′ gives $1/(2c)$ for data in a
   fixed ball. The route cannot remove $\log\gamma$ for general data (it keeps $\ge(1/c)\log\gamma$ by item 0). **[conditional on rem:route]**
6. **Smallest missing lemma for $\beta=\frac12$:** (M2D), an integrated short-time bound for the planar kernel from a circle,
   $\sup_{|y|\le a}\int_0^2\sup_{|z|=a}p_u(z,y)\,du\le C\log\gamma$ ($a\ge1$). With it, $\|P_t\|_{1\to\infty}\le C\gamma^{1/2}\log\gamma$ for
   $t\ge3$, which matches A's numerics $N\sim\gamma^{1/2}\log\gamma/(16\pi^{3/2})$. **[conditional on (M2D)]**; (M2D) itself: heuristic +
   consistent with A's numerics, **open**.
7. **[failed]** (i) Reversibility + Cauchy–Schwarz alone (needs $\int p_t(x,w)^2e^{H(0)-H(w)}dw$, astronomically large for far starts);
   (ii) Theorem D1's product structure at short times (loses a factor $\gamma^{1/2}$); see §6.

## 1. Cited results (exact statements used)

- **(C5.1)** [C, Theorem 5.1; verified third pass] $\gamma\ge100$, $t\ge1$: $D_t(r_0,r)\le K_\gamma$ for all $r_0,r>0$ (continuous versions).
- **(C4.1)** [C, Theorem 4.1; verified] all $\gamma,x,u>0$: $D_u(x,x)\le8x^{-2}+4x^{-1}u^{-1/2}$.
- **(C4.2)** [C, Corollary 4.2; verified] $0<y\le z$, $v>0$: $e^{H(z)}q_v(z,y)\le\frac zy\big(\frac8{z^2}+\frac4{z\sqrt v}\big)$. Also $q_v$ is symmetric.
- **(C4.3)** [C, Lemma 4.3; verified] $0<a<r_0$, $t>0$: $D_t(r_0,a)\le\frac8{a^2}\mathbb P_{r_0}(\tau_a<t)+\frac4a\mathbb E_{r_0}[(t-\tau_a)^{-1/2};\tau_a<t]$.
- **(C2.3)** [C, Remark 2.3 (a),(b); verified] $\gamma\ge100$, $a\ge1$, $r_0>a$: the law of $\tau_a$ under $\mathbb P_{r_0}$ has a density $\le C_F\gamma^{1/2}/u$ for all $u>0$.
- **(C4.5)** [C, Lemma 4.5; verified] $\gamma\ge100$, $a\ge a_1$, $r_0>a$: the law of $\tau_a$ restricted to $[\frac12,\infty)$ has density $\le A(\gamma)\le7.76\gamma^{1/2}$.
- **(Cζ)** [C, proof of Theorem 5.1, case (ζ); verified] for $y\in[r_1/2,a_1)$, $v>0$: $e^{H(y)}q_v(a_1,y)\le e^{1/4}(40+8.5v^{-1/2})$; hence for
  $r_0>a_1$, by first passage at $a_1$: $D_t(r_0,y)\le e^{1/4}\big(40\,\mathbb P_{r_0}(\tau_{a_1}<t)+8.5\,\mathbb E_{r_0}[(t-\tau_{a_1})^{-1/2};\tau_{a_1}<t]\big)$.
- **(PC)** [A, Proposition C; verified first pass] every $\gamma>0$, $0\le\rho_0\in L^1$ (any, not only radial), $\delta\in(0,r_1]$, $|x_0|\le r_1-\delta$,
  $t_0\ge\delta^2$: $\rho(x_0,t_0)\le40\delta^{-2}\|\rho_0\|_1$. With $\delta=r_1/2$: $p_t(x,y)\le320$ for $|y|\le r_1/2$, $t\ge\frac18$, all $x$.
- **(A1)** [A, Theorem A1; verified first pass], item 0 above.
- Standard: Lévy's characterisation, Dambis–Dubins–Schwarz [Revuz–Yor, Ch. V, Thm 1.6], Doob's $L^2$ maximal inequality, pathwise
  uniqueness for SDEs with locally Lipschitz coefficients; Poisson summation for the wrapped normal law.

## 2. The skew product

**Lemma 2.1.** Let $x=r_xe^{i\theta_x}\ne0$. Then a.s. $X_t\ne0$ for all $t$, and there are independent Brownian motions $W^r,W^\theta$ such
that $dR=(H'(R)+R^{-1})dt+\sqrt2\,dW^r$ and $\Theta_t=\theta_x+\int_0^t\sqrt2R_u^{-1}dW^\theta_u$ is a continuous determination of $\arg X_t$.
Conditionally on $\sigma(W^r)$ (which contains $\sigma(R)$), $\Theta_t-\theta_x\sim N(0,2A_t)$. Consequently, for Borel $f\ge0$ and $0\le s\le t$,
$$\mathbb E_xf(X_t)=\mathbb E\Big[\int_0^{2\pi}f(R_te^{i\theta})\varphi_{2A_t}(\theta-\theta_x)d\theta\Big]\le\frac1{2\pi}\mathbb E_{r_x}\big[\vartheta(A_s)F(R_t)\big],\qquad F(r):=\int_0^{2\pi}f(re^{i\theta})d\theta,$$
where $\varphi_v(\theta)=\sum_k(2\pi v)^{-1/2}e^{-(\theta+2\pi k)^2/2v}=\frac1{2\pi}\sum_le^{-l^2v/2}\cos l\theta$ is the wrapped normal density.

*Proof.* $\nabla H$ is globally Lipschitz ($H\in C^{1,1}$), so $X$ is a strong solution. $\nabla H=0$ on $B_{r_1}$, so inside $B_{r_1}$ the
path is $\sqrt2\times$ planar Brownian motion, which a.s. does not hit $0$; hence $X_t\ne0$ for all $t$. Away from $0$, $|x|$ and $\arg x$
are smooth (locally), $\Delta|x|=1/|x|$, $\Delta\arg x=0$, $\nabla\arg x=x^\perp/|x|^2$. Put $W^r=\int(X/|X|)\cdot dB$,
$W^\theta=\int(X^\perp/|X|)\cdot dB$: continuous local martingales with $\langle W^r\rangle_t=\langle W^\theta\rangle_t=t$,
$\langle W^r,W^\theta\rangle=0$, so $(W^r,W^\theta)$ is a planar Brownian motion (Lévy) and $W^r,W^\theta$ are independent. Itô's formula
(diffusion matrix $2I$): $dR=\frac XR\cdot(\nabla H\,dt+\sqrt2dB)+\frac12\cdot2\,\Delta|x|\,dt=(H'(R)+R^{-1})dt+\sqrt2dW^r$, and
$d\Theta=\frac{X^\perp}{R^2}\cdot(\nabla H\,dt+\sqrt2dB)=\sqrt2R^{-1}dW^\theta$ because $X^\perp\cdot\nabla H(X)=0$ ($\nabla H$ is radial).
The radial SDE has locally Lipschitz coefficients on $(0,\infty)$ and $R$ never leaves $(0,\infty)$, so by pathwise uniqueness $R$ is a
measurable functional of $(r_x,W^r)$ and is independent of $W^\theta$. The integrand $u\mapsto\sqrt2/R_u$ is continuous and positive on
$[0,t]$; the Riemann sums $\sum\sqrt2R_{u_i}^{-1}(W^\theta_{u_{i+1}}-W^\theta_{u_i})$ converge in probability to $\Theta_t-\theta_x$ and,
conditionally on $\sigma(W^r)$, are centred Gaussians with variances $\sum2R_{u_i}^{-2}\Delta u_i\to2A_t$; conditional characteristic
functions converge, so $\Theta_t-\theta_x\mid\sigma(W^r)\sim N(0,2A_t)$. Reducing mod $2\pi$ gives the density $\varphi_{2A_t}(\cdot-\theta_x)$
(Poisson summation gives the Fourier series). All Fourier coefficients $e^{-l^2v/2}$ are positive, so $\varphi_v(\theta)\le\varphi_v(0)=
\frac1{2\pi}\vartheta(v/2)$, and $\vartheta$ is decreasing; since $A_t\ge A_s$, $\varphi_{2A_t}(\theta-\theta_x)\le\frac1{2\pi}\vartheta(A_s)$. ∎

The bound $\vartheta(a)\le1+\sqrt{\pi/a}$: $e^{-l^2a}\le\int_{l-1}^le^{-w^2a}dw$ for $l\ge1$, so $\vartheta(a)\le1+2\int_0^\infty e^{-w^2a}dw$.

## 3. Theorem D1 and data in a ball

**Theorem D1.** Let $\gamma\ge100$, $s>0$, $t\ge s+1$, $x\ne0$. Then for a.e. $y\in\mathbb R^2$
$$p_t(x,y)\le\frac1{2\pi}\mathbb E_{|x|}\big[\vartheta(A_s)D_{t-s}(R_s,|y|)\big]\le\kappa_\gamma\mathbb E_{|x|}[\vartheta(A_s)]\le\kappa_\gamma\Big(12.2+1.78\frac{|x|}{\sqrt s}\Big).\tag{3.1}$$

*Proof.* By Lemma 2.1 and the Markov property of $R$ at time $s$ ($A_s$ is $\sigma(R_u,u\le s)$-measurable),
$\mathbb E_xf(X_t)\le\frac1{2\pi}\mathbb E_{r_x}[\vartheta(A_s)(Q_{t-s}F)(R_s)]$ with $(Q_vF)(\rho)=\mathbb E_\rho F(R_v)=\int_0^\infty F(r)q_v(\rho,r)m(r)dr
=\int_{\mathbb R^2}f(y)D_v(\rho,|y|)dy$ (polar coordinates, $m(r)=re^{H(r)}$). Tonelli gives
$\mathbb E_xf(X_t)\le\int f(y)\,\frac1{2\pi}\mathbb E_{r_x}[\vartheta(A_s)D_{t-s}(R_s,|y|)]\,dy$ for all Borel $f\ge0$, i.e. the first inequality.
Since $t-s\ge1$, (C5.1) gives $D_{t-s}\le K_\gamma$: the second. The third is Lemma 3.1 with $\vartheta(a)\le1+\sqrt\pi a^{-1/2}$,
$1+6.3\sqrt\pi\le12.17$, $\sqrt\pi\le1.78$. ∎

**Lemma 3.1.** For every $\gamma>0$, $r>0$, $s>0$: $\mathbb E_r[M_s^2]\le(\sqrt{8s}+\sqrt{r^2+12s})^2$, hence
$\mathbb E_r[A_s^{-1/2}]\le\mathbb E_r[M_s]/\sqrt s\le r/\sqrt s+6.3$.

*Proof.* Itô for $|X|^2$: $dR^2=(4+2RH'(R))dt+dN$, $N=2\sqrt2\int R\,dW^r$, $\langle N\rangle_t=8\int_0^tR^2$. As $H'\le0$, $R_u^2\le r^2+4u+N_u$.
With $\sigma_n=\inf\{u:R_u\ge n\}$ and $m_n:=\mathbb E\sup_{u\le s}R^2_{u\wedge\sigma_n}\le n^2$, Doob's inequality gives
$\mathbb E\sup_{u\le s}|N_{u\wedge\sigma_n}|\le2(\mathbb E\langle N\rangle_{s\wedge\sigma_n})^{1/2}\le2(8sm_n)^{1/2}$, so $m_n\le r^2+4s+\sqrt{32s\,m_n}$,
i.e. $\sqrt{m_n}\le\sqrt{8s}+\sqrt{r^2+12s}$. Let $n\to\infty$ (no explosion; monotone convergence). Finally $A_s\ge s/M_s^2$ and
$\sqrt{8s}+\sqrt{r^2+12s}\le r+(2\sqrt2+2\sqrt3)\sqrt s\le r+6.3\sqrt s$. ∎

**Corollary D1′.** For $\gamma\ge100$, $t\ge2$ and $x\ne0$: $\operatorname{ess\,sup}_yp_t(x,y)\le\kappa_\gamma(12.2+1.78|x|/\sqrt{t-1})\le\kappa_\gamma(12.2+1.78|x|)$.
Hence $\|P_t\rho_0\|_\infty\le\kappa_\gamma(12.2+1.78\rho)\|\rho_0\|_1$ for $\rho_0\in L^1$ supported in $\bar B_\rho$. *Proof.* (3.1) with $s=t-1\ge1$. ∎

*Remarks.* (a) For starts with $|x|\le2(\gamma t)^{1/2}$ this gives $\kappa_\gamma(12.2+5.04\gamma^{1/2})$ ($t\ge2$, $t/(t-1)\le2$).
(b) The mechanism (ii) of the task, made precise: each angular mode $l$ of the kernel is the radial kernel weighted by $e^{-l^2A_t}$
(Feynman–Kac with killing $l^2/r^2$), and $\sum_l e^{-l^2A}=\vartheta(A)$. The Markov split at time $s$ decouples the angular weight
(first part of the path) from the radial kernel (second part), which is then bounded uniformly by the verified radial theorem.

## 4. Far starts and Theorem D2

**Lemma 4.1 (tails).** Let $\gamma\ge2$, $t>0$ and $\rho>0$ with $\rho^2\ge2\gamma t$. Then
(i) $\mathbb P_\rho(M_t>2\rho)\le e^{-\rho^2/16t}$; (ii) $\mathbb P_\rho(\tau_{\rho/2}<t)\le e^{-\rho^2/16t}+e^{-\rho^2/256t}\le2e^{-\rho^2/256t}$.

*Proof.* $N$ as in Lemma 3.1; by Dambis–Dubins–Schwarz $N_u=W_{\langle N\rangle_u}$ for a Brownian motion $W$ (on an extension). Note
$\rho^2\ge2\gamma t\ge4t$. (i) On $\{\sigma:=\inf\{u:R_u\ge2\rho\}\le t\}$: $4\rho^2\le\rho^2+4t+N_\sigma$, so $N_\sigma\ge3\rho^2-4t\ge2\rho^2$, while
$\langle N\rangle_\sigma\le8(2\rho)^2t=32\rho^2t$. Thus $\{\sigma\le t\}\subset\{\sup_{v\le32\rho^2t}W_v\ge2\rho^2\}$, of probability
$2\mathbb P(W_{32\rho^2t}\ge2\rho^2)\le e^{-(2\rho^2)^2/(64\rho^2t)}=e^{-\rho^2/16t}$. (ii) $2rH'(r)\ge-\gamma/2$ for all $r$ ($=-\gamma/2$ on $r\ge1$,
$=-\gamma(r^2-\frac12)\in[-\frac\gamma2,0]$ on $[r_1,1]$, $0$ on the plateau), so $R_u^2\ge\rho^2-\frac\gamma2u+N_u$. On
$\{\tau:=\tau_{\rho/2}<t\}\cap\{M_t\le2\rho\}$: $N_\tau\le\frac{\rho^2}4-\rho^2+\frac{\gamma t}2\le-\frac{\rho^2}2$ and $\langle N\rangle_\tau\le32\rho^2t$, so
this event lies in $\{\inf_{v\le32\rho^2t}W_v\le-\rho^2/2\}$, of probability $\le e^{-(\rho^2/2)^2/(64\rho^2t)}=e^{-\rho^2/256t}$. Add (i). ∎

**Lemma 4.2 (bathtub with mass).** Let $t>0$, $\tau\ge0$ random, $P:=\mathbb P(\tau<t)$, and let the law of $\tau$ restricted to $[t/2,t)$ have
density $\le A$. Then $\mathbb E[(t-\tau)^{-1/2};\tau<t]\le\sqrt{2/t}\,P+2\sqrt{AP}$.
*Proof.* On $\{\tau<t/2\}$ the integrand is $\le\sqrt{2/t}$. On $[t/2,t)$ the law has mass $m\le P$ and density $\le A$; the integral of the
decreasing function $w\mapsto w^{-1/2}$ ($w=t-u$) is at most $\int_0^{m/A}Aw^{-1/2}dw=2\sqrt{Am}$ (bathtub principle). ∎

**Proposition 4.3 (far starts).** Let $\gamma\ge100$, $t\ge2$, $|x|=\rho\ge2(\gamma t)^{1/2}$. Then for a.e. $y$:
$p_t(x,y)\le18.3\,\kappa_\gamma+700+680\gamma^{1/4}$.

*Proof.* If $|y|\le r_1/2$: $p_t(x,y)\le320$ by (PC). Let $r:=|y|\ge r_1/2$ and $s:=t-1\in[t/2,t)$. Note $\rho\ge2\sqrt{200}>28$,
$z:=\rho/\sqrt t\ge2\gamma^{1/2}\ge20$, $\rho/\sqrt s\le\sqrt2z$, and $\rho^2\ge4\gamma t$, so Lemma 4.1 applies with margin.
By (3.1), split on $G=\{M_s\le2\rho\}$. On $G$, $\vartheta(A_s)\le1+\sqrt\pi M_s/\sqrt s\le1+2\sqrt{2\pi}z$, and by Chapman–Kolmogorov
$\mathbb E_\rho[D_{t-s}(R_s,r)]=D_t(\rho,r)$. On $G^c$ use $D_{t-s}\le K_\gamma$, Cauchy–Schwarz, Lemma 3.1 and Lemma 4.1(i):
$\mathbb E[\vartheta(A_s);G^c]\le\mathbb P(G^c)+\sqrt{\pi/s}\,(\mathbb EM_s^2)^{1/2}\mathbb P(G^c)^{1/2}\le1+\sqrt\pi(\sqrt2ze^{-z^2/32}+6.3)\le18.3$
($\max_zze^{-z^2/32}=4e^{-1/2}$). Hence
$$p_t(x,y)\le\frac{1+2\sqrt{2\pi}z}{2\pi}D_t(\rho,r)+18.3\kappa_\gamma .\tag{4.1}$$
Bound $D_t(\rho,r)$ in four cases.
(a) $r\ge\rho$: by (C4.2) with $(z,y)\to(r,\rho)$ and symmetry, $D_t(\rho,r)\le\frac8{r\rho}+\frac4{\rho\sqrt t}$; then
$(1+2\sqrt{2\pi}z)D_t\le\frac8{\rho^2}+\frac4{\rho\sqrt t}+\frac{16\sqrt{2\pi}}{\rho\sqrt t}+\frac{8\sqrt{2\pi}}t\le11.2$ ($\rho\sqrt t\ge2\gamma^{1/2}t\ge40$).
(b) $\rho/2\le r<\rho$ (so $r>14>1$): (C4.3) with $P\le1$, and by (C2.3) the density of $\tau_r$ on $[t/2,t)$ is $\le2C_F\gamma^{1/2}/t$, so
Lemma 4.2 gives $\mathbb E[(t-\tau_r)^{-1/2};\tau_r<t]\le(\sqrt2+2\sqrt{2C_F}\gamma^{1/4})t^{-1/2}\le(1.42+2.29\gamma^{1/4})t^{-1/2}$ and
$D_t\le\frac{32}{\rho^2}+\frac8\rho(1.42+2.29\gamma^{1/4})t^{-1/2}$; then $(1+2\sqrt{2\pi}z)D_t\le\frac{16\sqrt{2\pi}}t(1.42+2.29\gamma^{1/4})+4.1+0.4+0.5\gamma^{1/4}
\le33+47\gamma^{1/4}$.
(c) $a_1\le r<\rho/2$: paths from $\rho$ pass $\rho/2$ first, so $P:=\mathbb P_\rho(\tau_r<t)\le2e^{-z^2/256}\le0.42$; by (C4.5) the density
of $\tau_r$ on $[t/2,t)\subset[\frac12,\infty)$ is $\le7.76\gamma^{1/2}$. (C4.3), Lemma 4.2, $8/r^2\le16$, $4/r\le4\sqrt2$:
$D_t\le21.7P+31.6\gamma^{1/4}\sqrt P$. With $zP\le2\max_zze^{-z^2/256}\le13.8$ and $z\sqrt P\le\sqrt2\max_zze^{-z^2/512}\le13.8$:
$(1+2\sqrt{2\pi}z)D_t\le9.2+20.6\gamma^{1/4}+5.02(21.7+31.6\gamma^{1/4})13.8\le1513+2210\gamma^{1/4}$.
(d) $r_1/2\le r<a_1$: (Cζ) with $P':=\mathbb P_\rho(\tau_{a_1}<t)\le2e^{-z^2/256}$ and Lemma 4.2 (density $\le7.76\gamma^{1/2}$ by (C4.5)):
$D_t\le e^{1/4}(48.5P'+47.4\gamma^{1/4}\sqrt{P'})$, so as in (c) $(1+2\sqrt{2\pi}z)D_t\le e^{1/4}(48.5+47.4\gamma^{1/4})(0.65+69.3)\le4360+4260\gamma^{1/4}$.
The largest case is (d); divide by $2\pi$ and insert in (4.1). ∎

**Theorem D2.** For $\gamma\ge100$ and $t\ge2$: $\|P_t\|_{1\to\infty}\le\kappa_\gamma(30.5+5.04\gamma^{1/2})+700+680\gamma^{1/4}\le10^3\gamma^{3/4}$.

*Proof.* Starts with $|x|\le2(\gamma t)^{1/2}$: Remark (a) after Corollary D1′. Starts with $|x|>2(\gamma t)^{1/2}$: Proposition 4.3.
Both bounds are below the stated sum. With $\kappa_\gamma\le320+9.7\gamma^{1/4}$ and $\gamma^{1/4}\ge\sqrt{10}$ the sum is
$\le(308.7+510+29.6+48.9+22.2+68)\gamma^{3/4}\le10^3\gamma^{3/4}$; the leading term is $9.7\cdot5.04\gamma^{3/4}\le48.9\gamma^{3/4}$. The data
class: $\|P_t\rho_0\|_\infty\le\|P_t\|_{1\to\infty}\|\rho_0\|_1$ for every $\rho_0\in L^1$, signed or not. ∎

*Exponent statement.* By (A1) with $T=2$ and Theorem D2: $c\gamma^{1/2}\le N(\gamma,2)\le10^3\gamma^{3/4}$ ($\gamma\ge10^8$), so
$\beta_2\in[\frac12,\frac34]$. For $N(\gamma,1)$: Theorem D1 needs the radial bound at times $t-s\ge1$; with $t=1$ there is no room for
$s>0$. If (C5.1) holds for $t\ge\frac12$ with $K_\gamma$ replaced by $C\gamma^{1/4}$, the same proof (with $s=t-\frac12$, $t\ge1$) gives
$N(\gamma,1)\le C\gamma^{3/4}$ [conditional]. (C's proof of Theorem 5.1 uses $t\ge1$ in Lemma 4.4/4.5 and Prop. 3.1 on $[\frac14,\infty)$;
moving to $t\ge\frac12$ needs Prop. 3.1 on $[\frac18,\infty)$, which I have not checked.)

**Where the exponent $\frac34$ comes from (and is lost).** The worst starts are $|x|\asymp(\gamma t)^{1/2}$, whose mass reaches the rim near
time $t$: (3.1) multiplies the angular concentration $\mathbb E\vartheta(A_s)\asymp\gamma^{1/2}$ by the radial burst $\sup D\asymp\gamma^{1/4}$.
The truth (A's model, §8.1 of `constructor_A.md`) is $\asymp\gamma^{1/2}\log\gamma$: after arrival, tangential spreading over the time
$u$ since arrival reduces the angular concentration to $u^{-1/2}$, and the arrival window $\asymp\gamma^{-1/2}$ gives
$\gamma^{1/2}\int_{\gamma^{-1}\log\gamma}^{\gamma^{-1/2}}du/u$. The Markov split at a fixed time cannot see this correlation.

## 5. Consequences for Q2(b)

The delay of Theorem 6.2 contains $t_{13}=\frac1c\log(Q_1/Z^\sigma)$ with $Q_1=C\gamma^2\|\rho_0\|_1^2e^{-H(0)}$, where $\gamma^2$ is the square of the
$L^\infty$ constant of Theorem 3.1 (`NOTE.md` §3). **[conditional on the paper's Remark rem:route, as used in B's Corollary D, and
nonnegative data]**: replacing the constant $C\gamma$ (valid for $t\ge1$) by $10^3\gamma^{3/4}$ (valid for $t\ge2$; the route's start time moves
from $1$ to $2$, a bounded shift) replaces $\gamma^2$ by $10^6\gamma^{3/2}$, so the $\log\gamma$ coefficient in $t_{13}$ drops from $2/c$ to
$3/(2c)$. For data supported in a fixed ball, Corollary D1′ gives $1/(2c)$ (as B's Corollary D for radial data). **[proved, given the
same conditional]**: the route cannot remove $\log\gamma$ for general data, because by (A1) every admissible $L^\infty$ constant is
$\ge c\gamma^{1/2}$, which keeps $t_{13}\ge\frac1c\log\gamma-O(1)$; with (M2D) the coefficient would be $1/c$ (up to $\log\log\gamma$).
Nothing here removes $\log\gamma$ from $t_1$; Q2(b) stays open.

## 6. The smallest missing lemma for $\beta=\frac12$

**(M2D)** There is an absolute $C$ such that for $\gamma\ge100$, every $a\ge1$ and every $|y|\le a$:
$$\int_0^2\sup_{|z|=a}p_u(z,y)\,du\le C\log\gamma .$$

**Conditional Theorem D3.** Assume (M2D). Then $\|P_t\|_{1\to\infty}\le C'(\gamma^{1/2}\log\gamma+\gamma^{1/4})$ for $\gamma\ge100$, $t\ge3$.

*Proof (complete modulo (M2D)).* Detailed balance $e^{H(x)}p_t(x,y)=e^{H(y)}p_t(y,x)$ and $H$ nonincreasing in $|\cdot|$ give
$p_t(x,y)\le p_t(y,x)$ when $|y|\ge|x|$, so let $|x|\ge|y|$. If $|x|\le1$: Corollary D1′ gives $\le14\kappa_\gamma$. Otherwise put
$a=\max(1,|y|)$; if $|x|=a$ use Theorem D1 directly (below), else let $T=\tau_a<\infty$. By the strong Markov property (the path must cross
$\{|w|=a\}$ to be in $\bar B_a$), $p_t(x,y)=\mathbb E_x[p_{t-T}(X_T,y);T<t]$. On $\{T\le t-2\}$: for $|w|=a$, $u\ge2$, (3.1) with $s=u-1$
gives $p_u(w,y)\le\kappa_\gamma(12.2+1.78a)$ if $a\le2\sqrt u$; if $a>2\sqrt u$ then $|y|=a$ and the proof of Proposition 4.3, case (a) with
$r=\rho=a$ (Lemma 4.1 needs only $a^2\ge4u$ for (i)), gives $O(\kappa_\gamma)$. On $\{t-2<T<t\}$: by (C2.3) $T$ has density $\le C_F\gamma^{1/2}/(t-2)
\le C_F\gamma^{1/2}$ there, so this part is $\le C_F\gamma^{1/2}\int_0^2\sup_{|w|=a}p_u(w,y)du\le CC_F\gamma^{1/2}\log\gamma$. ∎

*Evidence for (M2D).* Heuristic: from $|z|=1$ the mass crosses the annulus in time $\approx\frac{\log\gamma}{2\gamma}$, reaching the rim layer
(width $\gamma^{-1/2}$) with angular spread $(2A)^{1/2}\approx(2\gamma^{-1}\log\gamma)^{1/2}$; so $p_u\lesssim\gamma(\log\gamma)^{-1/2}$ for
$u\lesssim\gamma^{-1}\log\gamma$ (contributing $O((\log\gamma)^{1/2})$) and $p_u\lesssim u^{-1}$ afterwards (planar spreading against the rim,
which acts as a reflecting wall), contributing $\log\gamma$. A's numerics for point data (`constructor_A.md` §8.2: peaks match
$\gamma^{1/2}(\log\frac\sigma{r_1^2V}+1.64)/44.5$ within 3% for $\gamma\le3\cdot10^4$, and independently confirmed by the first hostile audit)
are exactly the profile (M2D)+(C2.3) predicts. For larger $a$ the circle is outside the unit disc and the transit is longer, which only
spreads the mass more. *Evidence against / difficulty.* (M2D) is a genuinely planar, short-time, $\gamma$-uniform statement through the
compressive annulus, where $\Delta H=-\gamma$ (Carlen–Loss gives $p_u\le C\max(u^{-1},\gamma)$, whose integral over $[0,2]$ is $\ge2C\gamma$
and diverges on the diagonal). Heuristically, Theorem D1's product structure would give only $\int_0^2\sup_zp_u\approx\gamma^{1/2}$ times logs,
because the sup over the radial starting point includes radial bursts (and it would also need the radial bound at times $<1$). A proof probably needs a 2D analogue of B's Theorem K (one-ball resistance estimate in the metric adapted to
the layer) for the on-diagonal kernel near the rim, plus Cauchy–Schwarz from the circle. Not attempted beyond this sketch.

**[failed] routes.** (i) Reversibility: $p_{2t}(x,y)\le e^{(H(y)-H(x))/2}(p_{2t}(x,x)p_{2t}(y,y))^{1/2}$ reduces $N(\gamma,2t)$ to
$\sup_x\int p_t(x,w)^2e^{H(0)-H(w)}dw$, which is $\ge e^{H(0)}|x|^{\gamma/4}\cdot(\ldots)$ for far $x$ (the mass is still at radius
$\approx|x|$); it is only useful for starts in a bounded region, where Theorem D1 is simpler. (ii) Using Theorem D1 at short times inside
the strong-Markov decomposition of Theorem D3 needs the radial bound at times $v<1$, where $\sup_\rho D_v(\rho,r)$ is of order
$\gamma^{1/2}v^{-1/2}$ near the rim (radial bursts) [heuristic]; the product then gives $\int_0^2\sup_zp_u$ of order $\gamma^{1/2}\log\gamma$ and
hence only $\gamma\log\gamma$ [heuristic], no better than Carlen–Loss.

## 7. Novelty remarks

The skew-product representation and its Feynman–Kac form (angular modes killed at rate $l^2/r^2$) are standard. Its use here — a Markov
split that bounds the angular concentration by $\mathbb E[\vartheta(A_s)]$ and the radial part by the $\gamma$-uniform radial theorem — is,
as far as I know, new for this problem; no non-radial upper bound better than $C\gamma$ (Theorem 3.1 of the source, Carlen–Loss) was
known in the project or, per the third-pass literature check (none of the 17 citing works addresses the $L^1\to L^\infty$ constant), in the
literature. The tail bounds (Lemma 4.1) and the bathtub variant (Lemma 4.2) are routine. The exponent gap $[\frac12,\frac34]$ for
non-radial data is NEW AS FAR AS I CAN TELL; a literature check of the citing works for non-radial $L^\infty$ bounds should be repeated.

## 8. Ledger

| # | Claim | Status |
|---|---|---|
| D0 | Goal "$N(\gamma,1)\le C\gamma^{1/4}$ for all data" is false: $\beta\ge\frac12$ (A's Thm A1) | [proved] (first pass, verified) |
| D-L2.1 | Skew product: $\arg X_t\mid R\sim\theta_x+N(0,2A_t)$; $\mathbb E_xf(X_t)\le\frac1{2\pi}\mathbb E[\vartheta(A_s)F(R_t)]$ | [proved] §2 (standard) |
| D-L3.1 | $\mathbb E_r[A_s^{-1/2}]\le r/\sqrt s+6.3$, all $\gamma$ | [proved] §3 |
| D1 | $p_t(x,y)\le\kappa_\gamma(12.2+1.78|x|/\sqrt s)$, $\gamma\ge100$, $t\ge s+1$ | [proved] §3 (uses C's Thm 5.1) |
| D1′ | data in $\bar B_\rho$, $t\ge2$: $\|P_t\rho_0\|_\infty\le\kappa_\gamma(12.2+1.78\rho)\|\rho_0\|_1$ | [proved] §3 |
| D-L4.1 | tails $\mathbb P_\rho(M_t>2\rho)$, $\mathbb P_\rho(\tau_{\rho/2}<t)\le2e^{-\rho^2/256t}$ ($\rho^2\ge2\gamma t$) | [proved] §4 |
| D-P4.3 | far starts $|x|\ge2(\gamma t)^{1/2}$: $p_t\le18.3\kappa_\gamma+700+680\gamma^{1/4}$ | [proved] §4 |
| **D2** | **$\gamma\ge100$, $t\ge2$: $\|P_t\|_{1\to\infty}\le10^3\gamma^{3/4}$; so $\frac12\le\beta_2\le\frac34$** | **[proved]** §4 |
| D2′ | $N(\gamma,1)\le C\gamma^{3/4}$ | [conditional on C's Thm 5.1 at $t\ge\frac12$] |
| D5 | delay: $\log\gamma$ coefficient $2/c\to3/(2c)$ (general), $1/(2c)$ (fixed ball); not removable on this route | [conditional on rem:route] |
| D3 | $\|P_t\|_{1\to\infty}\le C(\gamma^{1/2}\log\gamma+\gamma^{1/4})$, $t\ge3$ | [conditional on (M2D)] §6 |
| M2D | $\int_0^2\sup_{|z|=a}p_u(z,y)du\le C\log\gamma$ | open; heuristic + consistent with A's [numerical] peaks |
| F1 | reversibility/Cauchy–Schwarz alone; D1 at short times | [failed] §6 |
