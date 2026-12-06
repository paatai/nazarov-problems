# Constructor A — burgers-continuity (P046-Q4 / N171)

Mechanism assigned: scalar structure (comparison / Oleinik / translation-$L^1$ ideas). Mechanism used: **Galilean-boosted
$L^1$-comparison + Oleinik one-sided bound + layer-cake (level-set) representation of the Gagliardo seminorm.** No $L^\infty$
bound, no energy estimate, no Fourier analysis of the nonlinearity is used.

## 0. Result in one paragraph
For every real $u_0\in H^r(\mathbb T)$, $0<r<\frac12$, the solution of KNS Theorem 5.3 satisfies $\|u(t)-u_0\|_{H^r}\to0$ as
$t\to0^+$, and $u\in C([0,\infty);H^r)$. Moreover $\sup_{t>0}[u(t)]_r^2\le K_r[u_0]_r^2$ with
$K_r=2^{1+2r}+\frac{3^{1+2r}}{2(1-2r)}+\frac{2^{3+4r}}{3}$ (any data size, all times). So the answer to the question of
KNS Remark 1 is **YES**. Status: [claimed, proof written below; audit + blind reconstruction pending]. Key new identities:
(i) the *rarefaction half* $R$ of the Gagliardo seminorm never increases; (ii) the *compression half* $C$ obeys
$C(u(t))\le(1+\frac1M)^{1+2r}C(u_0)+o(1)$ as $t\to0$, the $o(1)$ being the $H^r$-energy carried by data differences with
slope $\gtrsim1/t$.

## 1. Setting and statement

**Conventions.** $\mathbb T=\mathbb R/\mathbb Z$, Lebesgue measure $dx$ (total mass 1). $\Lambda=(-\partial_{xx})^{1/2}$,
$\widehat{\Lambda f}(k)=2\pi|k|\hat f(k)$. KNS (79) is $u_t=uu_x-\Lambda u$; $u$ solves (79) iff $-u$ solves
$$\textbf{(B)}\qquad u_t+uu_x+\Lambda u=0 .$$
All norms below are invariant under $u\mapsto-u$, so we work with (B) throughout. (KNS take period 1 in §2 and period $2L$
in §5; the period plays no role.) $s_+=\max(s,0)$. For $f$ on $\mathbb T$ and $h\in\mathbb R$: $\delta_hf(x)=f(x+h)-f(x)$.

**$H^r$ and the Gagliardo seminorm.** $\|f\|_{H^r}^2:=|\hat f(0)|^2+\sum_{k\ne0}|k|^{2r}|\hat f(k)|^2$ (equivalent to any standard
$H^r$ norm). For $0<r<1$ and $f\in L^2(\mathbb T)$,
$$[f]_r^2:=\int_{\mathbb R}\frac{\|\delta_hf\|_{L^2(\mathbb T)}^2}{|h|^{1+2r}}\,dh=c_r\sum_{k\in\mathbb Z}|k|^{2r}|\hat f(k)|^2,\qquad
c_r=\int_{\mathbb R}\frac{4\sin^2(\pi s)}{|s|^{1+2r}}ds\in(0,\infty). \tag{1.1}$$
*Proof.* Parseval: $\|\delta_hf\|_2^2=\sum_k|\hat f(k)|^2\,4\sin^2(\pi kh)$; integrate in $h$ (Tonelli) and substitute $s=kh$ for $k\ne0$. $\square$
Note $h$ ranges over $\mathbb R$ (not over $\mathbb T$); $h\mapsto\|\delta_hf\|_2$ is 1-periodic and even.

**The solution (interpretation fixed in NOTE.md §2).** Let $u_0\in H^r(\mathbb T)$ real, $0<r<\frac12$; then $u_0\in L^p$,
$p:=\frac2{1-2r}\in(2,\infty)$ (Sobolev embedding on $\mathbb T$). KNS Theorem 5.3 produces $u$ as a subsequential limit of smooth
global solutions $u^N$ with $C^\infty$ data $u^N_0\to u_0$ in $L^p$. Proposition 6 below shows the whole sequence converges in
$C([0,\infty);L^1)$, the limit does not depend on the approximating sequence (nor on $p$), and it coincides with the KNS solution.

> **Theorem A.** Let $0<r<\frac12$, $u_0\in H^r(\mathbb T)$ real, and $u$ the solution of KNS Theorem 5.3 (equivalently, up to
> the sign change of §1, $u=S(\cdot)u_0$ of Proposition 6). Then
> (a) $[u(t)]_r^2\le K_r\,[u_0]_r^2$ for all $t>0$, with $K_r=2^{1+2r}+\frac{3^{1+2r}}{2(1-2r)}+\frac{2^{3+4r}}{3}$;
> (b) $\limsup_{t\to0^+}[u(t)]_r\le[u_0]_r$;
> (c) $\|u(t)-u_0\|_{H^r}\to0$ as $t\to0^+$; moreover $u\in C([0,\infty);H^r(\mathbb T))$.

## 2. Input taken from the source (exact statements used)
- **(KNS-A)** KNS Theorem 3.1 (p. 11, TeX label `critcase`): *Assume $\alpha=1/2$ and $u_0\in H^s$, $s>1/2$. Then there exists a
  global solution $u$ of (1) which belongs to $C([0,\infty),H^s)\cap C((0,\infty),C^\infty)$.* [+ uniqueness among weak solutions in
  $C([0,T],L^2)\cap L^{3/2\delta}([0,T],H^\delta)$, $\delta\in(\frac12,1]$.] KNS work on mean-zero functions (§1, TeX l. 178–182). The
  solution solves (1) classically for $t>0$ (KNS Remark 1 after Thm 1.2). We use (with $s=1$): **for $u_0\in C^\infty(\mathbb T)$ with
  mean zero there is a solution $u\in C([0,\infty);H^1)\subset C([0,\infty);C(\mathbb T))$ of (79), smooth on $\mathbb T\times(0,\infty)$, i.e.
  all $\partial_x^m u$, $\partial_x^m u_t$ are continuous on $\mathbb T\times(0,\infty)$ (from $C((0,\infty),C^\infty)$ and $u_t=uu_x-\Lambda u$), solving
  (79) classically there.** Data with mean $c\ne0$: $u(x-ct,t)+c$ (Lemma 3).
- **(KNS-B)** KNS §5: the approximations $u^N$ of (80) are these solutions for data $u^N_0\in C^\infty$, $\|u^N_0-u_0\|_{L^p}\to0$;
  Theorem 5.3 (95)–(97) for the subsequential limit; (97) (TeX l. 2047): $\|u(t)\|_{W^1_\infty}\le C(\|u_0\|_{L^p})F(t)$ for $0<t\le1$,
  where $F(t)=(\int_0^tG)^{-1}$ (TeX l. 1898) with $G(t)=Ct^{-1/p}/\omega^{-1}(Ct^{-1/p})>0$, so $F$ is finite and non-increasing on
  $(0,1]$ (used only for continuity at $t>0$, Theorem A(c)). [The display at TeX l. 1946, "$F(t)\|u^N\|_{W^1_\infty}\le C$", is a typo
  for $F(t)^{-1}\|u^N\|_{W^1_\infty}\le C$: it follows from the modulus of continuity $\omega(F(t)\xi)$, and matches (97).]
  Lemma 5.1: $\|w(t)\|_{L^q}\le\|w_0\|_{L^q}$, $1<q\le\infty$, for smooth solutions (we re-prove what we need, Lemma 1').

## 3. Scalar structure for smooth solutions

Throughout this section "smooth solution on $[t_1,t_2]$" means a real function $u$ on $\mathbb T\times[t_1,t_2]$ such that all
$\partial_x^mu$ and $\partial_x^mu_t$ are continuous on $\mathbb T\times[t_1,t_2]$ and (B) holds pointwise.

**Kernel formula.** For $f\in C^2(\mathbb T)$ put $\Lambda_\varepsilon f(x)=\frac1\pi\int_{|y|>\varepsilon}\frac{f(x)-f(x+y)}{y^2}dy$ (absolutely
convergent). Then $\Lambda_\varepsilon f\to\Lambda f$ uniformly as $\varepsilon\to0$, and
$\Lambda f(x)=\frac1\pi\int_{\mathbb R}\frac{f(x)-\frac12(f(x+y)+f(x-y))}{y^2}dy$.
*Proof.* Symmetrizing in $y$, $\Lambda_\varepsilon f(x)=\frac1\pi\int_{|y|>\varepsilon}\frac{f(x)-\frac12(f(x+y)+f(x-y))}{y^2}dy$, whose integrand is
bounded by $\min(\frac12\|f''\|_\infty,2\|f\|_\infty y^{-2})$; so $\Lambda_\varepsilon f$ converges uniformly to the last integral, call it $Tf$.
For $f=e^{2\pi ikx}$, $Tf=\frac1\pi\int_{\mathbb R}\frac{1-\cos 2\pi ky}{y^2}dy\,f=2\pi|k|f$ (using $\int_{\mathbb R}\frac{1-\cos ay}{y^2}dy=\pi|a|$).
$T$ is linear and $\|Tf\|_\infty\le C(\|f\|_\infty+\|f''\|_\infty)$; for $f\in C^2$ the Fejér means $\sigma_nf\to f$ in $C^2$, and
$T\sigma_nf=\Lambda\sigma_nf\to\Lambda f$ in $\mathcal D'$, so $Tf=\Lambda f$. $\square$

**Consequences.** (P1) If $q\in C^2(\mathbb T)$ attains its maximum at $x_0$ then $\Lambda q(x_0)\ge0$ (integrand $\ge0$).
(P2) $\Lambda$ commutes with translations and $\Lambda c=0$ for constants $c$.

**Lemma 1 (positivity).** Let $w\in C^2(\mathbb T)$ and $\phi:\mathbb R\to\mathbb R$ non-decreasing and bounded on the range of $w$
(Borel). Then $\int_{\mathbb T}\phi(w)\,\Lambda w\,dx\ge0$.
*Proof.* For $\varepsilon>0$ the function $(x,y)\mapsto\phi(w(x))\frac{w(x)-w(x+y)}{y^2}$ is integrable on $\mathbb T\times\{|y|>\varepsilon\}$. The map
$(x,y)\mapsto(x+y,-y)$ is a measure-preserving bijection of $\mathbb T\times\{|y|>\varepsilon\}$, so
$\int\phi(w)\Lambda_\varepsilon w=\frac1{2\pi}\int_{\mathbb T}\int_{|y|>\varepsilon}\frac{(\phi(w(x))-\phi(w(x+y)))(w(x)-w(x+y))}{y^2}dydx\ge0$.
Let $\varepsilon\to0$ (uniform convergence of $\Lambda_\varepsilon w$, boundedness of $\phi(w)$). $\square$

**Lemma 1' ($L^q$ bounds).** For a smooth solution on $[t_1,t_2]$ and $1\le q<\infty$: $\|u(t_2)\|_{L^q}\le\|u(t_1)\|_{L^q}$.
*Proof.* For $q>1$, $\frac d{dt}\int|u|^q=q\int|u|^{q-2}u\,u_t=-q\int\partial_x\Gamma(u)-q\int|u|^{q-2}u\,\Lambda u\le0$, where
$\Gamma(s)=\int_0^s|\sigma|^{q-2}\sigma^2d\sigma$ ($\int\partial_x\Gamma(u)=0$ on $\mathbb T$) and Lemma 1 with $\phi(s)=|s|^{q-2}s$. The case
$q=1$ is the limit $q\downarrow1$. $\square$

**Lemma 2 ($L^1$-comparison).** Let $u,v$ be smooth solutions of (B) on $[t_1,t_2]$. Then
$\int_{\mathbb T}(u(t_2)-v(t_2))_+dx\le\int_{\mathbb T}(u(t_1)-v(t_1))_+dx$.
*Proof.* $w=u-v$, $a=\frac12(u+v)$. Since $uu_x-vv_x=\frac12\partial_x(u^2-v^2)=\partial_x(aw)$, $w_t+\partial_x(aw)+\Lambda w=0$. For
$\varepsilon>0$ let $\phi_\varepsilon(s)=\min(s_+/\varepsilon,1)$ (non-decreasing, Lipschitz), $\eta_\varepsilon(s)=\int_0^s\phi_\varepsilon$ ($C^1$, convex,
$0\le s_+-\eta_\varepsilon(s)\le\varepsilon/2$) and $\Psi_\varepsilon(s)=\int_0^s\sigma\phi_\varepsilon'(\sigma)d\sigma=\frac1\varepsilon\int_0^{s}\sigma\mathbf 1_{(0,\varepsilon)}(\sigma)d\sigma$, so
$0\le\Psi_\varepsilon\le\varepsilon/2$, $\Psi_\varepsilon$ Lipschitz. Then (differentiation under the integral is legitimate: $\eta_\varepsilon\in C^1$, $w_t$
continuous on the compact set $\mathbb T\times[t_1,t_2]$)
$$\frac d{dt}\int\eta_\varepsilon(w)=\int\phi_\varepsilon(w)w_t=-\int\phi_\varepsilon(w)\partial_x(aw)-\int\phi_\varepsilon(w)\Lambda w .$$
The last term is $\le0$ by Lemma 1. In the first, $x\mapsto\phi_\varepsilon(w(x,t))$ is Lipschitz with a.e. derivative
$\phi'_\varepsilon(w)w_x$, so integrating by parts on $\mathbb T$:
$-\int\phi_\varepsilon(w)\partial_x(aw)=\int\phi_\varepsilon'(w)w_x\,a\,w=\int a\,\partial_x[\Psi_\varepsilon(w)]=-\int a_x\Psi_\varepsilon(w)\le\frac\varepsilon2\|a_x(t)\|_{L^1}$.
Integrating over $[t_1,t_2]$: $\int\eta_\varepsilon(w(t_2))\le\int\eta_\varepsilon(w(t_1))+\frac\varepsilon2\int_{t_1}^{t_2}\|a_x\|_{L^1}dt$. Let $\varepsilon\to0$. $\square$

**Lemma 3 (Galilean invariance).** If $u$ is a smooth solution of (B) on $[t_1,t_2]$ and $b,\lambda\in\mathbb R$, then
$v(x,t):=u(x+b-\lambda t,t)+\lambda$ is a smooth solution of (B) on $[t_1,t_2]$.
*Proof.* With $y=x+b-\lambda t$: $v_t=(u_t-\lambda u_x)(y,t)$, $v_x=u_x(y,t)$, $\Lambda v(\cdot,t)=(\Lambda u)(y,t)$ by (P2). Hence
$v_t+vv_x+\Lambda v=(u_t-\lambda u_x+(u+\lambda)u_x+\Lambda u)(y,t)=0$. $\square$

**Notation.** For $f\in L^1(\mathbb T)$, $h,\lambda\in\mathbb R$:
$$\Phi_f(h,\lambda):=\int_{\mathbb T}\big(f(x)-f(x+h)-\lambda\big)_+dx .$$
$\Phi_f$ is continuous in $(h,\lambda)$, non-increasing and 1-Lipschitz in $\lambda$, 1-periodic in $h$, and
$|\Phi_f(h,\lambda)-\Phi_g(h,\lambda)|\le2\|f-g\|_{L^1}$ (since $s\mapsto s_+$ is 1-Lipschitz).

**Corollary 4 (Galilean $L^1$-comparison).** Let $u$ be a smooth solution of (B) on $[t_1,t_2]$. For all $h,\lambda\in\mathbb R$:
$$\Phi_{u(t_2)}(h,\lambda)\le\Phi_{u(t_1)}\big(h+\lambda(t_2-t_1),\lambda\big). \tag{3.1}$$
*Proof.* Apply Lemma 2 to $u$ and $v(x,t):=u(x+h+\lambda t_2-\lambda t,t)+\lambda$, a smooth solution by Lemma 3. At $t=t_2$,
$\int(u-v)_+=\int(u(x,t_2)-u(x+h,t_2)-\lambda)_+dx=\Phi_{u(t_2)}(h,\lambda)$; at $t=t_1$,
$\int(u-v)_+=\int(u(x,t_1)-u(x+h+\lambda(t_2-t_1),t_1)-\lambda)_+dx$. $\square$

*Sanity check (inviscid analogue).* Stationary shock $u=\mathrm{sgn}(-x)$ on $\mathbb R$: $\Phi_{u}(h,\lambda)=h(2-\lambda)_+$ ($h>0$), and (3.1)
reads $h(2-\lambda)_+\le(h+\lambda t)(2-\lambda)_+$. The boosted copy is the shock with states $1+\lambda,-1+\lambda$, speed $\lambda$.

**Lemma 5 (Oleinik one-sided bound).** Let $u$ be a smooth solution of (B) on $[t_1,t_2]$, $t_1\ge0$. Then
$u_x(x,t)\le\frac1{t-t_1}$ for all $x\in\mathbb T$, $t\in(t_1,t_2]$.
*Proof.* $q:=u_x$ satisfies $q_t+uq_x+q^2+\Lambda q=0$ (differentiate (B); $\partial_x\Lambda u=\Lambda u_x$). Let
$m(t)=\max_xq(x,t)$. Since $|q(x,t)-q(x,s)|\le\|q_t\|_\infty|t-s|$, $m$ is Lipschitz on $[t_1,t_2]$; $m\ge0$ because $\int_{\mathbb T}q=0$.
At a point $t\in(t_1,t_2)$ of differentiability of $m$, choose $x_t$ with $q(x_t,t)=m(t)$. For small $\tau>0$,
$m(t-\tau)\ge q(x_t,t-\tau)$, hence $m'(t)=\lim_{\tau\downarrow0}\frac{m(t)-m(t-\tau)}{\tau}\le q_t(x_t,t)=-m(t)^2-\Lambda q(x_t,t)\le-m(t)^2$,
using $q_x(x_t,t)=0$ and (P1). So $m'\le-m^2\le0$ a.e.; $m$ is non-increasing. If $m(t)>0$ for some $t\in(t_1,t_2]$ then $m\ge m(t)>0$ on
$[t_1,t]$, $1/m$ is Lipschitz there with $(1/m)'=-m'/m^2\ge1$ a.e., so $\frac1{m(t)}\ge\frac1{m(t_1)}+(t-t_1)>t-t_1$. $\square$

*Remark.* With KNS's sign convention (79) this reads $u_x\ge-1/t$.

## 4. The rough solution and its scalar structure

By (KNS-A) and Lemma 3, every $\psi\in C^\infty(\mathbb T)$ (any mean) is the datum of a solution $U_\psi\in C([0,\infty);C(\mathbb T))$ of
(B) which is a smooth solution on every $[t_1,t_2]\subset(0,\infty)$. Two such solutions with the same datum coincide (Lemma 2 on
$[\varepsilon,t]$ in both directions, then $\varepsilon\to0$ using continuity into $C(\mathbb T)$). Passing to $t_1=\varepsilon\to0$ in Lemma 2,
Corollary 4, Lemma 1' and Lemma 5 (all quantities are continuous for $L^1$-convergence, e.g.
$|\Phi_f(h,\lambda)-\Phi_g(h',\lambda)|\le2\|f-g\|_1+\|f(\cdot+h)-f(\cdot+h')\|_1$) gives, for $U=U_\psi$, all $t>0$, $h,\lambda\in\mathbb R$:
$$\textstyle\int(U_\psi(t)-U_\chi(t))_+\le\int(\psi-\chi)_+,\quad \Phi_{U(t)}(h,\lambda)\le\Phi_\psi(h+\lambda t,\lambda),\quad
\|U(t)\|_q\le\|\psi\|_q,\quad U_x(\cdot,t)\le\frac1t. \tag{4.1}$$

**Proposition 6 (the solution).** Let $u_0\in L^1(\mathbb T)$ real, $\psi_N\in C^\infty(\mathbb T)$, $\psi_N\to u_0$ in $L^1$, $u^N:=U_{\psi_N}$.
(a) $\sup_{t\ge0}\|u^N(t)-u^M(t)\|_{L^1}\le\|\psi_N-\psi_M\|_{L^1}$; hence $u^N\to u$ in $C_b([0,\infty);L^1)$ for some $u$ with $u(0)=u_0$. The
limit $u=:S(\cdot)u_0$ does not depend on the sequence $(\psi_N)$, and $\|S(t)u_0-S(t)v_0\|_1\le\|u_0-v_0\|_1$.
(b) Semigroup: $S(t)S(s)u_0=S(t+s)u_0$.
(c) If $u_0\in L^p$, $1<p<\infty$: $\|u(t)\|_{L^q}\le\|u_0\|_{L^q}$ ($1\le q\le p$) and $u\in C([0,\infty);L^q)$ for $1\le q<p$.
(d) If $u_0\in L^p$, $1<p<\infty$, the solution of KNS Theorem 5.3 equals $u$ on $(0,1]$ (whatever smooth $L^p$-approximation
   KNS use), after the sign change of §1: KNS's solution of (79) with datum $u_0$ is $-S(\cdot)(-u_0)$. In particular "the
   solution of Theorem 5.3" is well defined, and does not depend on $p$.
*Proof.* (a) First claim of (4.1) applied to $(\psi_N,\psi_M)$ and $(\psi_M,\psi_N)$, added. Completeness of $C_b([0,\infty);L^1)$;
independence by interlacing two approximating sequences; contraction by passing to the limit. (b) $u^N(s)$ is smooth and
$\to S(s)u_0$ in $L^1$; the solution with datum $u^N(s)$ is $u^N(s+\cdot)$ (uniqueness above); so $S(t)S(s)u_0=\lim_Nu^N(s+t)$.
(c) $L^q$ bound: (4.1) for $u^N$ and Fatou along an a.e.-convergent subsequence ($\psi_N$ chosen $\to u_0$ in $L^p$). Continuity:
$\|f\|_q\le\|f\|_1^{\vartheta}\|f\|_p^{1-\vartheta}$ with $\frac1q=\vartheta+\frac{1-\vartheta}p$, $\vartheta>0$ for $q<p$, applied to $f=u(t)-u(s)$,
$\|f\|_p\le2\|u_0\|_p$, and $u\in C([0,\infty);L^1)$. (d) KNS obtain their $u$ as the limit of a subsequence $u^{N_j}$ of the smooth
solutions with data $u^N_0\to u_0$ in $L^p$ (hence in $L^1$), the convergence being in $C([\varepsilon,1];H^s)$ (proof of their
Theorem 2.5, invoked in §5 Step II, TeX l. 1957–1962); any mode of convergence implying convergence in $\mathcal D'(\mathbb T)$ for each $t$
suffices, since $u^N(t)\to S(t)u_0$ in $L^1$ by (a). $\square$

For $u_0\in H^r$, $0<r<\frac12$: $p=\frac2{1-2r}>2$, so $u\in C([0,\infty);L^2)$ by (c). **This $L^2$-continuity at $t=0$ is the only
continuity input used below.**

**Lemma 7 (structure of the rough solution).** Let $u_0\in L^1(\mathbb T)$, $u=S(\cdot)u_0$. For all $t>0$, $h,\lambda\in\mathbb R$:
(i) $\Phi_{u(t)}(h,\lambda)\le\Phi_{u_0}(h+\lambda t,\lambda)$;
(ii) for every $h>0$: $u(x+h,t)-u(x,t)\le h/t$ for a.e. $x\in\mathbb T$.
*Proof.* (i) is (4.1) for $u^N$, passed to the limit with $|\Phi_f-\Phi_g|\le2\|f-g\|_1$. (ii) By (4.1) and the mean value theorem,
$\int(u^N(x+h,t)-u^N(x,t)-h/t)_+dx=0$; the left side converges to $\int(u(x+h,t)-u(x,t)-h/t)_+dx$. $\square$

*Remark.* Only (i), (ii), and $L^2$-continuity at $t=0$ are used in §§5–8. No $L^\infty$ bound (KNS (96)) is needed.

## 5. Level-set (layer-cake) form of the Gagliardo seminorm

For $a\in\mathbb R$: $(a_+)^2=2\int_0^\infty(a-\lambda)_+d\lambda$. Hence, for $f\in L^2(\mathbb T)$ and $h\in\mathbb R$ (Tonelli, and $x\mapsto x-h$):
$$\int_{\mathbb T}\big((f(x)-f(x+h))_+\big)^2dx=2\int_0^\infty\Phi_f(h,\lambda)d\lambda,\qquad
\|\delta_hf\|_2^2=2\int_0^\infty\big[\Phi_f(h,\lambda)+\Phi_f(-h,\lambda)\big]d\lambda. \tag{5.1}$$
Integrating against $|h|^{-1-2r}dh$ over $\mathbb R$ and using the symmetry $h\mapsto-h$:
$$[f]_r^2=R(f)+C(f),\quad C(f):=4\int_0^\infty\!\!\int_0^\infty\frac{\Phi_f(h,\lambda)}{h^{1+2r}}d\lambda\,dh,\quad
R(f):=4\int_0^\infty\!\!\int_0^\infty\frac{\Phi_f(-h,\lambda)}{h^{1+2r}}d\lambda\,dh. \tag{5.2}$$
Equivalently $C(f)=2\int_0^\infty\|(f-f(\cdot+h))_+\|_2^2\,h^{-1-2r}dh$ (compressive differences at positive steps: $f$ decreases from
$x$ to $x+h$ — shock-like for (B)) and $R(f)=2\int_0^\infty\|(f(\cdot+h)-f)_+\|_2^2\,h^{-1-2r}dh$ (rarefactive differences).
Also $\Phi_f(-h,\lambda)=\int(f(x+h)-f(x)-\lambda)_+dx$ (substitute $x\mapsto x+h$).

## 6. The rarefaction half never increases

**Proposition 8.** Let $u_0\in L^1(\mathbb T)$, $u=S(\cdot)u_0$. For every $t>0$: $R(u(t))\le R(u_0)$ (both sides possibly $+\infty$).
*Proof.* Fix $h>0$, $\lambda\ge0$. By Lemma 7(ii), $\Phi_{u(t)}(-h,\lambda)=\int(u(x+h,t)-u(x,t)-\lambda)_+dx=0$ when $\lambda\ge h/t$. For
$0\le\lambda<h/t$, Lemma 7(i) with step $-h$ gives $\Phi_{u(t)}(-h,\lambda)\le\Phi_{u_0}(-(h-\lambda t),\lambda)$, where $h-\lambda t>0$. By Tonelli
and the substitution $k=h-\lambda t$ (for fixed $\lambda$):
$$R(u(t))=4\int_0^\infty\!\!\frac{dh}{h^{1+2r}}\int_0^{h/t}\Phi_{u(t)}(-h,\lambda)d\lambda\le4\int_0^\infty\!\!d\lambda\int_{\lambda t}^\infty
\frac{\Phi_{u_0}(-(h-\lambda t),\lambda)}{h^{1+2r}}dh=4\int_0^\infty\!\!d\lambda\int_0^\infty\frac{\Phi_{u_0}(-k,\lambda)}{(k+\lambda t)^{1+2r}}dk\le R(u_0).\ \square$$

*Remark.* The same computation for $C$ fails: Lemma 7(i) at a positive step $h$ and level $\lambda>0$ refers to the datum at
the *larger* step $k=h+\lambda t$, and $h^{-1-2r}=(k-\lambda t)^{-1-2r}$ is not integrable at $k=\lambda t$. Physically: a shock of strength
$>\lambda$ present at time $t$ at arbitrarily small step $h$ was assembled from data differences at step $\approx\lambda t$. Section 7
supplies the missing linear-in-$h$ decay.

## 7. Subdivision: linear decay of compressive differences at small steps

**Lemma 9.** Let $f\in L^1(\mathbb T)$, $h>0$, $\sigma\ge0$ with $f(x+h)-f(x)\le\sigma$ for a.e. $x$. Then for every integer $N\ge1$ and
every $\lambda\ge-\sigma$:
$$N\,\Phi_f(h,\lambda)\le\Phi_f\big(Nh,\lambda-(N-1)\sigma\big).$$
*Proof.* Put $a_i(x)=f(x+ih)-f(x+(i+1)h)$, $0\le i\le N-1$, so $a_i\ge-\sigma$ a.e. and $\sum_ia_i=f(x)-f(x+Nh)$. Let $b_i=a_i+\sigma\ge0$,
$\mu=\lambda+\sigma\ge0$. Elementary inequality: for $b_i\ge0$, $\mu\ge0$, $\sum_i(b_i-\mu)_+\le(\sum_ib_i-\mu)_+$ (if no $b_i$ exceeds $\mu$
the left side is 0; otherwise, with $S=\{i:b_i>\mu\}\ne\emptyset$, the left side is $\sum_{i\in S}b_i-|S|\mu\le\sum_ib_i-\mu$). Since
$(a_i-\lambda)_+=(b_i-\mu)_+$ and $\sum_ib_i-\mu=f(x)-f(x+Nh)-(\lambda-(N-1)\sigma)$, a.e. in $x$:
$\sum_{i=0}^{N-1}(a_i(x)-\lambda)_+\le\big(f(x)-f(x+Nh)-[\lambda-(N-1)\sigma]\big)_+$. Integrate over $\mathbb T$; by translation invariance
$\int(a_i-\lambda)_+=\Phi_f(h,\lambda)$ for each $i$. $\square$

**Corollary 10.** Let $u_0\in L^1(\mathbb T)$, $u=S(\cdot)u_0$, $t>0$, $h>0$, $\lambda>0$, $\theta\in(0,1)$. Then
$$\Phi_{u(t)}(h,\lambda)\le\Phi_{u_0}(h+\lambda t,\lambda)\quad\text{and}\quad
\Phi_{u(t)}(h,\lambda)\le\frac{h}{\theta\lambda t}\,\Phi_{u_0}\big(h+\lambda t,(1-\theta)\lambda\big). \tag{7.1}$$
*Proof.* The first is Lemma 7(i). For the second let $N=\lfloor1+\theta\lambda t/h\rfloor\ge1$. Lemma 9 with $f=u(t)$, $\sigma=h/t$
(Lemma 7(ii)) gives $\Phi_{u(t)}(h,\lambda)\le\frac1N\Phi_{u(t)}(Nh,\lambda')$ with $\lambda'=\lambda-(N-1)h/t\ge(1-\theta)\lambda>0$ (as
$N-1\le\theta\lambda t/h$). Lemma 7(i): $\Phi_{u(t)}(Nh,\lambda')\le\Phi_{u_0}(Nh+\lambda't,\lambda')$, and $Nh+\lambda't=h+\lambda t$. Since
$\Phi_{u_0}(k,\cdot)$ is non-increasing, $\Phi_{u_0}(h+\lambda t,\lambda')\le\Phi_{u_0}(h+\lambda t,(1-\theta)\lambda)$. Finally $N>\theta\lambda t/h$. $\square$

Remark: the level loss $(N-1)h/t$ is exactly the Oleinik allowance over $N-1$ sub-steps; the step on the data side is always
$h+\lambda t$, independent of $N$ — this is what makes the bound useful.

## 8. The compression half: quantitative bound

**Data functionals.** For $k>0$, $\mu>0$ let $g(k,\mu):=\int_{\{u_0(x)-u_0(x+k)>\mu\}}\big(u_0(x)-u_0(x+k)\big)^2dx$. Then:
- (G1) $\Phi_{u_0}(k,\mu)\le\frac{g(k,\mu)}{4\mu}$, because $(a-\mu)_+\le\frac{a^2}{4\mu}\mathbf 1_{\{a>\mu\}}$ for $a\in\mathbb R$, $\mu>0$
  (if $a>\mu$: $a^2-4\mu(a-\mu)=(a-2\mu)^2\ge0$).
- (G2) $0\le g(k,\mu)\le\|\delta_ku_0\|_2^2$; $g(k,\cdot)$ is non-increasing; $g(k,\mu)\to0$ as $\mu\to\infty$ for each fixed $k$ (dominated
  convergence, $\delta_ku_0\in L^2$).
- (G3) $\int_0^\infty k^{-1-2r}\|\delta_ku_0\|_2^2dk=\frac12[u_0]_r^2<\infty$ for $u_0\in H^r$.

**Theorem 11.** Let $0<r<\frac12$, $u_0\in H^r(\mathbb T)$, $u=S(\cdot)u_0$, $t>0$, $\theta\in(0,1)$, $M\ge\theta$. Then
$$C(u(t))\le\Big(1+\frac1M\Big)^{1+2r}C(u_0)+A_1\int_0^\infty\frac{g\big(k,\frac{(1-\theta)k}{(1+\theta)t}\big)}{k^{1+2r}}dk
+A_2\int_0^\infty\frac{g\big(k,\frac{k}{(M+1)t}\big)}{k^{1+2r}}dk,$$
$$A_1=\frac{(1+\theta)^{1+2r}}{\theta^{2r}(1-\theta)(1-2r)},\qquad A_2=\frac{(M+1)^{2+2r}}{(1+\theta)\theta^{1+2r}}.$$
*Proof.* $C(u(t))=4\int_0^\infty d\lambda\int_0^\infty\Phi_{u(t)}(h,\lambda)h^{-1-2r}dh$. For each $\lambda>0$ split the $h$-line into
$\mathrm I=(0,\theta\lambda t]$, $\mathrm{II}=(\theta\lambda t,M\lambda t)$, $\mathrm{III}=[M\lambda t,\infty)$; all integrands are $\ge0$ (Tonelli throughout).

*Region I* (second bound in (7.1), then (G1) at level $(1-\theta)\lambda$):
$I\le4\int_0^\infty d\lambda\int_0^{\theta\lambda t}\frac{h^{-2r}}{\theta\lambda t}\frac{g(h+\lambda t,(1-\theta)\lambda)}{4(1-\theta)\lambda}dh$. Change variables
$(\lambda,h)\mapsto(k,h)$, $k=h+\lambda t$ ($d\lambda=dk/t$). The region $\{0<h\le\theta\lambda t\}$ becomes $\{0<h\le\frac{\theta k}{1+\theta}\}$, on which
$\lambda t=k-h\ge\frac{k}{1+\theta}$; hence $\frac1{\lambda t}\cdot\frac1{\lambda}\cdot\frac1t=\frac1{(\lambda t)^2}\le\frac{(1+\theta)^2}{k^2}$ and, by (G2) monotonicity,
$g(k,(1-\theta)\lambda)\le g(k,\frac{(1-\theta)k}{(1+\theta)t})$. Therefore
$I\le\int_0^\infty\frac{(1+\theta)^2}{\theta(1-\theta)k^2}\,g\big(k,\tfrac{(1-\theta)k}{(1+\theta)t}\big)\int_0^{\theta k/(1+\theta)}h^{-2r}dh\,dk
=A_1\int_0^\infty k^{-1-2r}g\big(k,\tfrac{(1-\theta)k}{(1+\theta)t}\big)dk$, using $\int_0^{a}h^{-2r}dh=\frac{a^{1-2r}}{1-2r}$ (**here $r<\frac12$ is used**).

*Region II* (first bound in (7.1), then (G1) at level $\lambda$):
$II\le4\int_0^\infty d\lambda\int_{\theta\lambda t}^{M\lambda t}\frac{g(h+\lambda t,\lambda)}{4\lambda h^{1+2r}}dh$. With $k=h+\lambda t$ ($dh=dk$), for fixed $k$ the
constraint is $\frac{k}{(M+1)t}<\lambda<\frac{k}{(1+\theta)t}$ (an interval of length $<\frac{k}{(1+\theta)t}$), on which $h>\theta\lambda t>\frac{\theta k}{M+1}$,
$\frac1\lambda<\frac{(M+1)t}{k}$, $g(k,\lambda)\le g(k,\frac{k}{(M+1)t})$. Hence
$II\le\int_0^\infty\frac{k}{(1+\theta)t}\cdot\frac{(M+1)t}{k}\cdot\big(\frac{M+1}{\theta k}\big)^{1+2r}g\big(k,\tfrac{k}{(M+1)t}\big)dk=A_2\int_0^\infty k^{-1-2r}g\big(k,\tfrac{k}{(M+1)t}\big)dk$.

*Region III* (first bound in (7.1)): with $k=h+\lambda t\ge(M+1)\lambda t$ we have $h=k-\lambda t\ge\frac{M}{M+1}k$, so
$h^{-1-2r}\le(1+\frac1M)^{1+2r}k^{-1-2r}$ and
$III\le(1+\frac1M)^{1+2r}\,4\int_0^\infty d\lambda\int_0^\infty\Phi_{u_0}(k,\lambda)k^{-1-2r}dk=(1+\frac1M)^{1+2r}C(u_0)$. $\square$

## 9. Proof of Theorem A

(a) By (G2)–(G3) each integral in Theorem 11 is $\le\frac12[u_0]_r^2$; with Proposition 8, $C(u_0)+R(u_0)=[u_0]_r^2$:
$[u(t)]_r^2\le R(u_0)+(1+\frac1M)^{1+2r}C(u_0)+\frac{A_1+A_2}2[u_0]_r^2\le\big[(1+\frac1M)^{1+2r}+\frac{A_1+A_2}2\big][u_0]_r^2$.
With $\theta=\frac12$, $M=1$: $A_1=\frac{3^{1+2r}}{1-2r}$, $A_2=\frac{2^{4+4r}}3$, giving $K_r=2^{1+2r}+\frac{3^{1+2r}}{2(1-2r)}+\frac{2^{3+4r}}3$
(e.g. $K_r\le15+\frac{9}{2(1-2r)}$).

(b) Fix $\theta\in(0,1)$, $M\ge\theta$. As $t\to0^+$, for each $k>0$ both levels $\frac{(1-\theta)k}{(1+\theta)t}$ and $\frac k{(M+1)t}$ tend to $+\infty$,
so the integrands $k^{-1-2r}g(k,\cdot)$ tend to $0$ pointwise (G2) and are dominated by $k^{-1-2r}\|\delta_ku_0\|_2^2\in L^1(0,\infty)$ (G3).
By dominated convergence both error integrals tend to $0$, so $\limsup_{t\to0}C(u(t))\le(1+\frac1M)^{1+2r}C(u_0)$ for every $M$, i.e.
$\limsup_{t\to0}C(u(t))\le C(u_0)$. With Proposition 8: $\limsup_{t\to0}[u(t)]_r^2\le R(u_0)+C(u_0)=[u_0]_r^2$.

(c) *Convergence at $t=0$.* Let $t_n\downarrow0$. By (1.1), $\|f\|_{H^r}^2=|\hat f(0)|^2+c_r^{-1}[f]_r^2$. By Proposition 6(c),
$u(t_n)\to u_0$ in $L^2$, so $\hat u(t_n)(k)\to\hat u_0(k)$ for every $k$; by (b), $B:=\sup_{n\ge n_0}\|u(t_n)\|_{H^r}<\infty$ and
$\limsup_n\|u(t_n)\|_{H^r}\le\|u_0\|_{H^r}$. For the inner product $\langle f,g\rangle=\hat f(0)\overline{\hat g(0)}+\sum_{k\ne0}|k|^{2r}\hat f(k)\overline{\hat g(k)}$,
split at $|k|=K$: the finite part converges, and the tail is $\le B\,(\sum_{|k|>K}|k|^{2r}|\hat u_0(k)|^2)^{1/2}$, uniformly small in $n$
for large $K$. Hence $\langle u(t_n),u_0\rangle\to\|u_0\|_{H^r}^2$ and
$\limsup_n\|u(t_n)-u_0\|_{H^r}^2\le\|u_0\|^2_{H^r}-2\|u_0\|^2_{H^r}+\|u_0\|^2_{H^r}=0$.

*Continuity at $t_0>0$* (not part of the question; uses KNS (97)). For $s>0$, $S(\cdot)u(s)=u(s+\cdot)$ (Proposition 6(b)), and by
Proposition 6(d) this is KNS's solution with datum $u(s)\in L^p$, $\|u(s)\|_p\le\|u_0\|_p$. Given $t_0>0$ take $s=\max(0,t_0-\frac12)$
and $J=[s+\frac{t_0-s}2,\,s+1]$; then $t_0$ is an interior point of $J$ and $t-s\in[\frac{t_0-s}2,1]$ for $t\in J$. By (97) applied to the
datum $u(s)$ (with its own constants $C$, $F$) and since $F$ is non-increasing,
$\sup_{t\in J}\|u(t)\|_{W^{1,\infty}}\le C\,F(\frac{t_0-s}2)<\infty$, so $\sup_J\|u(t)\|_{H^1}<\infty$. Interpolation
$\|f\|_{H^r}\le\|f\|_{L^2}^{1-r}\|f\|_{H^1}^r$ (Hölder on the Fourier side) and $L^2$-continuity (Proposition 6(c)) give continuity of
$u:J\to H^r$ at $t_0$. $\square$

## 10. Remarks

1. **What is used.** Only: (i) the Galilean $L^1$-comparison of Lemma 7(i); (ii) the Oleinik bound of Lemma 7(ii);
   (iii) $u\in C([0,\infty);L^2)$ near $t=0$ (and KNS (97) for continuity at $t>0$). No $L^\infty$ bound, no dissipation
   estimate. The dissipation enters only through the comparison principle and the sign of $\Lambda q$ at a maximum.
2. **Where $r<\frac12$ enters.** Only in Region I: $\int_0^ah^{-2r}dh<\infty$; $A_1\sim\frac{3^{1+2r}}{1-2r}$ blows up as $r\uparrow\frac12$. This is
   consistent with the inviscid equation (to which the argument applies verbatim, see 4): shocks belong to $H^r$ iff $r<\frac12$,
   and a sawtooth has $[\cdot]_r^2$ larger than a sine of the same amplitude by the factor $\frac{4}{\pi^2}\zeta(2-2r)\to\infty$ as
   $r\uparrow\frac12$. At $r=\frac12$ the argument breaks down (Region I diverges logarithmically); the critical-space result of
   KNS §6 uses the dissipation in an essential way.
3. **The compression half can increase** (shock formation): numerically $C(u(t))/C(u_0)$ reaches $1.48$ (§11), so the error
   terms in Theorem 11 cannot be dropped; only their vanishing as $t\to0$ is claimed. The rarefaction half is monotone for all $t$.
4. **Extensions (same proof; [sketch], not audited).**
   (a) Any dissipation $\mathcal L$ that is a translation-invariant Lévy operator with nonnegative symmetric kernel (e.g.
   $(-\Delta)^\alpha$, $0<\alpha\le1$, or $\Lambda+\nu(-\partial_{xx})$), for any solution concept that is the $L^1$-limit of smooth
   solutions: Lemmas 1–5 hold verbatim. For $\frac12<\alpha<\frac34$ this gives $H^r$-continuity in the supercritical range
   $0<r<\frac32-2\alpha$ (KNS Thm 6.1 covers $s\ge\frac32-2\alpha$); existence of the rough solutions is "similar" by KNS §1.
   (b) Inviscid Burgers, entropy solutions, $u_0\in H^r\cap L^\infty$ (Kružkov $L^1$-contraction, Galilean invariance, Oleinik):
   $u\in C([0,\infty);H^r)$ and $\sup_t[u(t)]_r^2\le K_r[u_0]_r^2$, $0<r<\frac12$.
   (c) $W^{r,q}$ (Gagliardo), $1<q<\infty$, $0<r<\frac1q$: use $(a_+)^q=q(q-1)\int_0^\infty\lambda^{q-2}(a-\lambda)_+d\lambda$ and
   $(a-\mu)_+\le\frac{(q-1)^{q-1}}{q^q}\frac{a^q}{\mu^{q-1}}\mathbf 1_{a>\mu}$; Region I needs $\int_0^ah^{-rq}dh<\infty$, i.e. $rq<1$; conclude by uniform
   convexity of $W^{r,q}$ (isometric to a closed subspace of an $L^q$ space).
   (d) The line $\mathbb R$: needs an $L^1$-comparison for pairs whose difference is not integrable (only its positive part is);
   standard via Kato's inequality with cut-offs, not written.
5. **Relation to N170.** Proposition 6 shows uniqueness in the class of $L^1$-limits of smooth solutions; with Lemma 2 also in
   the class "smooth (in the sense of §3) on every $[t_1,t_2]\subset(0,T]$, $L^1$-continuous at $t=0$" (the catalogue's observation).
6. **Possible further statement.** Continuity of the data-to-solution map $H^r\to C([0,T];H^r)$ is not claimed (would need the
   error terms of Theorem 11 to be uniformly small on $H^r$-compact sets of data, plausible from (G2)–(G3) and Vitali).

## 11. Numerical evidence ([numerical], code in `code_A/`)
Pseudo-spectral ETDRK4 solver for $u_t+uu_x+\Lambda u=\nu u_{xx}$ on $\mathbb T$, 2/3 dealiasing (`burgers.py`). The added viscosity
keeps every structural property used (comparison principle, Galilean invariance, Oleinik); it only resolves fronts.
- `checks.py 2048 0.02` ($r=0.3$; rough random-phase data $|\hat u_0(k)|\propto|k|^{-0.85}$, $\|u_0\|_\infty=5$; $5\sin2\pi x$; four steep
  decreasing ramps): at $t\in\{10^{-3},\dots,10^{-1}\}$ no violation of (3.1) (both signs of $h$, 6 levels, 138 steps), of Lemma 9,
  or of Oleinik ($t\max u_x\le0.74$); $R/R_0<1$ throughout (max $0.978$); quadrature check $R+C=187.43$ vs Fourier $187.54$.
- `checks2.py 8192 0.004 10 0.45` (shock formation from $10\sin2\pi x+3\sin(6\pi x+1)$, $r=0.45$, times $0.25$–$5\,t_s$,
  $t_s=1/(20\pi)$): max ratio LHS/RHS in (3.1) $=0.972$; in Lemma 9 $=0.864$; $t\max u_x\le0.758$; $R/R_0$ decreasing from $0.83$
  to $0.07$; $C/C_0$ rises to $1.484$ at $t=t_s$, then decays; Theorem 11's right side ($\theta=\frac12$, $M=1$) is $14$–$51\times C_0$
  (valid, not sharp). $[u(t)]_r^2/[u_0]_r^2\le1.004$.
These only test the inequalities on resolved smooth solutions; they are not evidence about the limit $t\to0$ for rough data
beyond consistency.

## 12. Claims ledger (constructor A)
- A1 [claimed, proof §3–4] Galilean $L^1$-comparison (Corollary 4, Lemma 7(i)). [numerical: no violation]
- A2 [claimed, proof §3–4] Oleinik $u(x+h,t)-u(x,t)\le h/t$ (Lemma 5, Lemma 7(ii)). Standard.
- A3 [claimed, proof §6] $R(u(t))\le R(u_0)$ for all $t>0$, any $u_0\in L^1$ (Proposition 8). New as far as I know.
- A4 [claimed, proof §7] Subdivision Lemma 9 and Corollary 10.
- A5 [claimed, proof §8] Theorem 11 (compression bound with explicit $A_1,A_2$).
- A6 [claimed, proof §9] **Theorem A**: for $u_0\in H^r$, $0<r<\frac12$, the KNS Theorem 5.3 solution converges to $u_0$ in $H^r$ as
  $t\to0^+$; $u\in C([0,\infty);H^r)$; $\sup_{t>0}[u(t)]_r^2\le K_r[u_0]_r^2$. **Answers KNS Remark 1 affirmatively.**
- A7 [sketch] Extensions in Remark 10.4.
- Points an auditor should attack first: the passage $t_1=\varepsilon\to0$ in (4.1) (needs KNS-A continuity at $t=0$ into
  $C(\mathbb T)$); the identification of the KNS solution (Prop. 6(d)); the change of variables in Regions I–II; Lemma 9.
- Missing lemma for the main question: none identified. Literature check needed for A3/A6 (Galilean-$L^1$ + layer-cake
  arguments for $L^2$-based Besov norms of entropy solutions might exist for inviscid Burgers).
