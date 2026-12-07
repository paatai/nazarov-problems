# Constructor A — target rough-burgers (P046-Q3, problem N170)

Mechanism: complex-analytic integration of the stationary equation (a parabola condition on boundary values of an analytic function)
for the negative answer; an exact $L^2$ bound for the critical Duhamel operator for the positive partial result.
Every claim is tagged. **[claimed]** = complete written proof below, audit + blind reconstruction pending (nothing is [proved] yet).

## 0. Summary
Notation and classes as in `NOTE.md` §2: $\mathbb T=\mathbb R/\mathbb Z$, $\Lambda$ has symbol $2\pi|k|$, $\tilde H$ (conjugate function) has
symbol $-i\,\mathrm{sgn}\,k$, $\Lambda=\partial_x\tilde H$; equation **(B)** $u_t+uu_x+\Lambda u=0$ ($u$ solves KNS (79) iff $-u$ solves (B)).

- **Theorem 1 [claimed, new as far as we can tell].** $V(x)=\frac2\pi\log\cot\frac{\pi x}2$ ($0<x<1$, extended 1-periodically) lies in
  $L^p(\mathbb T)$ for every $p<\infty$, is unbounded, and satisfies $\frac12V^2+\tilde HV=\frac12$ a.e.; hence $V$ is a stationary
  distributional solution of (B), and $-V(x)=\frac2\pi\log\tan\frac{\pi x}2$ is a stationary solution of (79), also a weak solution in KNS's own
  sense (§1 of KNS). $V$ violates the Oleinik condition (an upward jump from $-\infty$ to $+\infty$ at $x=0$): it is a non-entropic
  "expansion shock", the critical-order analogue of the Alibaud–Andreianov stationary solution, but with infinite traces.
- **Theorem 2 [claimed, new as far as we can tell]. Answer to the residual question Q: NO.** For the datum $V$ the KNS solution $S(t)V$
  and the stationary solution $V$ are two different distributional solutions in $C([0,\infty);L^p)$ for every $p\in(1,\infty)$
  (indeed in $C([0,\infty);H^s)$ for every $s<\frac12$); switching from $V$ to $S(\cdot-t_0)V$ at any time $t_0\in[0,\infty]$ gives a
  one-parameter family of distinct solutions. So uniqueness fails in $\mathcal W_p(T)$ for every $p$ — even simultaneously for all
  $p<\infty$ and in the exponential class $\{e^{c|u|}\in L^1\}$, $c<\frac\pi2$.
- **Proposition 3 [claimed; the conformal map is classical, the use is new as far as we can tell].** The real $L^2$ stationary
  distributional solutions of (B) are exactly the constants and the functions $\mathrm{Im}\,q(I^*)$, $I$ a non-constant inner function,
  $q(z)=1+\frac8{\pi^2}(\mathrm{artanh}\sqrt z)^2$. Every bounded one is constant. So no stationary mechanism produces a bounded
  counterexample at the critical order (in contrast with order $\lambda<1$).
- **Theorem 4 [claimed; elementary, novelty to be checked].** Two distributional solutions $u,v\in L^2(\mathbb T\times(0,T))$ with the
  same datum coincide if $|u+v-2c(t)|\le2\theta<2$ a.e. for some function $c$. Consequently: bounded distributional solutions whose
  oscillations satisfy $\mathrm{osc}_xu(t)+\mathrm{osc}_xv(t)\le4\theta<4$ coincide; for $u_0\in L^\infty$ with $\mathrm{osc}\,u_0<2$ the
  KNS/entropy solution is the only bounded distributional solution obeying the maximum principle.
- **Theorem 5 [claimed; classical duality method, novelty to be checked].** For every $u_0\in L^p$, $1<p<\infty$, the KNS solution is the unique
  distributional solution in $C([0,T];L^1)\cap L^2_{loc}$ satisfying, for each $\varepsilon>0$, a one-sided Lipschitz (Oleinik) bound
  $v(x+h,t)-v(x,t)\le\kappa_\varepsilon h$ for $t>\varepsilon$ (any finite $\kappa_\varepsilon$). This is exactly the condition that $V$ violates.
- **Remaining gap [open].** Uniqueness among distributional solutions that are bounded for $t>0$ ($\mathcal W^b_p$, the class in which the KNS
  solution naturally lies), in the energy class $\mathcal E$, and among bounded solutions of large oscillation. The first and last follow from one
  missing lemma (§7, Lemma M): *at order one, every bounded distributional solution satisfies the Oleinik bound* (equivalently, by Theorem 5,
  is the entropy solution).

## 1. Conventions and facts used
- Functions on $\mathbb T$ are 1-periodic functions on $\mathbb R$; $\int f=\int_0^1f$; $\hat f(k)=\int_0^1f(x)e^{-2\pi ikx}dx$. For $f\in L^2$ real,
  $\int fg=\sum_k\hat f(k)\hat g(-k)$.
- $\tilde H$: $\widehat{\tilde Hf}(k)=-i\,\mathrm{sgn}(k)\hat f(k)$ ($\mathrm{sgn}\,0=0$); $\tilde H\cos2\pi kx=\sin2\pi kx$, $\tilde H\sin2\pi kx=-\cos2\pi kx$
  ($k\ge1$); $\tilde Hf(x)=\mathrm{p.v.}\int_0^1f(y)\cot\pi(x-y)\,dy$. It is an isometry of $\{f\in L^2:\hat f(0)=0\}$, and
  **(F1)** $\int(\tilde Hf)g=-\int f\,\tilde Hg$ for $f,g\in L^2$ (both sides equal $\sum_k(-i\,\mathrm{sgn}\,k)\hat f(k)\hat g(-k)$).
  **(F2)** $\tilde H\partial_x\varphi=\partial_x\tilde H\varphi=\Lambda\varphi$ for $\varphi\in C^\infty(\mathbb T)$ (symbols $2\pi ik\cdot(-i\,\mathrm{sgn}\,k)=2\pi|k|$).
- $D=\{|z|<1\}$. $H^2(D)$ = power series $F(z)=\sum_{n\ge0}c_nz^n$ with $\sum|c_n|^2<\infty$; then $F(re^{2\pi ix})\to F^*(x):=\sum c_ne^{2\pi inx}$ in
  $L^2(\mathbb T)$ as $r\to1$, and $F$ is the Poisson integral of $F^*$ (e.g. Duren, *Theory of $H^p$ spaces*, Ch. 1–2).
- **Definition D** (`NOTE.md`): $u\in L^2_{loc}(\mathbb T\times[0,T))$ is a distributional solution of (B) with datum $u_0\in L^1$ if
  $$\int_0^T\!\!\int_{\mathbb T}\big(u\varphi_t+\tfrac12u^2\varphi_x-u\Lambda\varphi\big)\,dx\,dt+\int_{\mathbb T}u_0\varphi(\cdot,0)\,dx=0\qquad\forall\varphi\in C_c^\infty(\mathbb T\times[0,T)).\tag{D}$$
- **The KNS solution** $S(t)u_0$ (companion paper `paper/burgers-continuity/main.tex`, Prop. 4.2 `prop:S`, audited VALID in
  `targets/burgers-continuity/AUDIT.md`): for $u_0\in L^1(\mathbb T)$, $S(\cdot)u_0\in C([0,\infty);L^1)$ is the $L^1$-limit, uniformly in $t$, of the
  smooth solutions with smooth data $\psi_N\to u_0$ in $L^1$; facts used:
  (S1) $\|S(t)u_0-S(t)v_0\|_1\le\|u_0-v_0\|_1$ and $\int(S(t)u_0-S(t)v_0)_+\le\int(u_0-v_0)_+$; constants are fixed points;
  (S2) $\|S(t)u_0\|_2\le\|u_0\|_2$ (Prop. 4.2(c));
  (S3) for $u_0\in L^p$, $1<p<\infty$: $S(t)u_0\in H^1(\mathbb T)\subset C(\mathbb T)$ for $t>0$ (Prop. 4.2(f)) and $S(\cdot)u_0$ is a smooth (classical) solution
  of (B) on $\mathbb T\times[t_1,t_2]$ for all $0<t_1<t_2$ (Prop. 4.2(a),(b),(f) and Lemma 2.6 `lem:smooth`, which rests on KNS Thm 3.1);
  (S4) for mean-zero $u_0\in L^p$, $-S(t)(-u_0)$ is the solution of KNS Theorem 5.3 (Prop. 4.2(d)); in particular $S(t)u_0\to u_0$ in $L^p$.
  (S5) For $1\le q<\infty$: $\|S(t)u_0\|_q\le\|u_0\|_q$. [Proof: KNS Lemma 5.1 for the smooth approximants $U_{\psi_N}$, $\psi_N\to u_0$ in $L^q$
  (Fejér means), then a.e. convergence of a subsequence (S1) and Fatou; for $q=1$ use (S1) with $v_0=0$.]

## 2. The explicit stationary solution
Let $O_n=\sum_{m=0}^{n-1}\frac1{2m+1}$ and
$$q(z):=1+\frac8{\pi^2}\big(\mathrm{artanh}\sqrt z\big)^2=1+\frac8{\pi^2}\sum_{n\ge1}\frac{O_n}nz^n,\qquad V(x):=\frac2\pi\log\cot\frac{\pi x}2\ \ (0<x<1).$$

**Lemma 2.1 [claimed].** (a) $(\mathrm{artanh}\,w)^2=\sum_{n\ge1}\frac{O_n}nw^{2n}$ for $|w|<1$; hence $q$ is holomorphic in $D$, has real Taylor
coefficients, $q(0)=1$, and $q\in H^2(D)$.
(b) $q$ extends continuously to $\overline D\setminus\{1\}$, and for $0<x<1$: $q(e^{2\pi ix})=\frac12+\frac12V(x)^2+iV(x)$.
(c) $q^*(x)=q(e^{2\pi ix})$ for a.e. $x$; i.e. $V=\mathrm{Im}\,q^*$ and $\frac12+\frac12V^2=\mathrm{Re}\,q^*$ a.e.

*Proof.* (a) $\mathrm{artanh}\,w=\sum_{m\ge0}\frac{w^{2m+1}}{2m+1}$ for $|w|<1$. The Cauchy product gives the coefficient of $w^{2n}$ ($n\ge1$) as
$\sum_{m=0}^{n-1}\frac1{(2m+1)(2n-2m-1)}=\frac1{2n}\sum_{m=0}^{n-1}\big(\frac1{2m+1}+\frac1{2n-2m-1}\big)=\frac{2O_n}{2n}$, since both $2m+1$ and $2n-2m-1$ run
over $1,3,\dots,2n-1$. So $(\mathrm{artanh}\sqrt z)^2=\sum_n\frac{O_n}nz^n$ is a power series in $z$ (independent of the branch of $\sqrt z$) with radius of
convergence $\ge1$. Since $O_n\le1+\frac12\log(2n)$, $\sum_n(O_n/n)^2<\infty$, so $q\in H^2$.
(b) For $|w|\le1$, $w\ne\pm1$, put $g(w)=(\frac12\mathrm{Log}\frac{1+w}{1-w})^2$ (principal logarithm). The Möbius map $w\mapsto\frac{1+w}{1-w}$ sends
$\overline D\setminus\{\pm1\}$ into $\{\mathrm{Re}\,\zeta\ge0\}\setminus\{0\}$, where $\mathrm{Log}$ is continuous, and $\frac12\mathrm{Log}\frac{1+w}{1-w}=\mathrm{artanh}\,w$ on $D$ (both
holomorphic, equal near $0$). So $g$ is continuous on $\overline D\setminus\{\pm1\}$, even, and equals $(\mathrm{artanh}\,w)^2$ in $D$. Hence $z\mapsto g(\sqrt z)$
(any branch) is well defined and continuous on $\overline D\setminus\{1\}$ (near $z_0\ne0$ use a continuous local branch; at $0$, $g(\sqrt z)\to0$), and
equals $q(z)-1$ times $\pi^2/8$ in $D$. For $0<x<1$ take $w=e^{i\theta}$, $\theta=\pi x\in(0,\pi)$. Then
$\frac{1+e^{i\theta}}{1-e^{i\theta}}=\frac{2\cos(\theta/2)}{-2i\sin(\theta/2)}=i\cot\frac\theta2$ with $\cot\frac\theta2>0$, so
$\mathrm{artanh}(e^{i\theta})=\frac12\ell+\frac{i\pi}4$, $\ell:=\log\cot\frac{\pi x}2$, and
$q(e^{2\pi ix})=1+\frac8{\pi^2}\big(\frac{\ell^2}4-\frac{\pi^2}{16}+\frac{i\pi\ell}4\big)=\frac12+\frac2{\pi^2}\ell^2+\frac{2i}\pi\ell=\frac12+\frac12V^2+iV$.
(c) $q(re^{2\pi ix})\to q^*$ in $L^2$, so a.e. along a sequence $r_j\to1$; by (b) the pointwise limit is $q(e^{2\pi ix})$ for every $x\in(0,1)$. $\square$

**Theorem 1 [claimed].** (a) $V$ is odd ($V(1-x)=-V(x)$), strictly decreasing on $(0,1)$ from $+\infty$ to $-\infty$, $0\le V(x)\le\frac2\pi\log\frac2{\pi x}$
for $0<x\le\frac12$; hence $V\in L^p(\mathbb T)$ for all $p<\infty$, $\int e^{c|V|}<\infty$ iff $c<\frac\pi2$, $V\notin L^\infty$, $\hat V(0)=0$.
(b) $V(x)=\frac8{\pi^2}\sum_{n\ge1}\frac{O_n}n\sin2\pi nx$ in $L^2$; $V\in H^s(\mathbb T)$ iff $s<\frac12$.
(c) $\frac12V^2+\tilde HV=\frac12$ a.e. on $\mathbb T$.
(d) $\int_{\mathbb T}\big(\frac12V^2\varphi_x-V\Lambda\varphi\big)dx=0$ for all $\varphi\in C^\infty(\mathbb T)$, i.e. $(\frac12V^2)_x+\Lambda V=0$ in $\mathcal D'(\mathbb T)$. Hence
$u(x,t):=V(x)$ satisfies (D) with $u_0=V$, $T=\infty$. Likewise $U:=-V$ satisfies $\int(-\frac12U^2\varphi_x-U\Lambda\varphi)=0$, i.e. $U$ is a stationary
solution of (79) $u_t=uu_x-\Lambda u$; it is a weak solution of (79) in the sense of KNS §1 (TeX l. 214–222) on every $[0,T]$.
(e) (Non-entropic.) For every $t>0$, $V$ violates the Oleinik inequality $V(x+h)-V(x)\le h/t$ ($h>0$, a.e. $x$), which every entropy solution
of (B) satisfies (Alibaud–Andreianov 2010, Prop. 3.1 for $\lambda<1$; for $S(t)u_0$ on $\mathbb T$ at $\lambda=1$: companion paper Lemma 4.4(ii)).

*Proof.* (a) $\cot\frac{\pi(1-x)}2=\tan\frac{\pi x}2$, so $V(1-x)=-V(x)$; $\cot$ is decreasing on $(0,\frac\pi2)$. For $0<x\le\frac12$: $\cot\frac{\pi x}2\ge1$ and
$\tan\frac{\pi x}2\ge\frac{\pi x}2$, so $0\le V(x)\le\frac2\pi\log\frac2{\pi x}$, and $V(x)\ge\frac2\pi\log\frac{\cos(\pi/4)}{\pi x/2}$ since $\sin y\le y$. Thus $\int_0^{1/2}V^p<\infty$ for all
$p<\infty$, $\int_0^{1/2}e^{cV}<\infty$ iff $\int_0x^{-2c/\pi}dx<\infty$ iff $c<\frac\pi2$; by oddness the same on $(\frac12,1)$. $V(x)\to+\infty$ as $x\downarrow0$.
(b) By Lemma 2.1, $q^*=1+\frac8{\pi^2}\sum_n\frac{O_n}ne^{2\pi inx}$ with real coefficients, so $V=\mathrm{Im}\,q^*$ has the stated sine series. The
$H^s$-norm is $\asymp\sum_nn^{2s}(O_n/n)^2$, and $O_n\asymp\log n$: finite iff $2s-2<-1$.
(c) From (b), $\tilde HV=-\frac8{\pi^2}\sum_n\frac{O_n}n\cos2\pi nx=1-\mathrm{Re}\,q^*$, and $\mathrm{Re}\,q^*=\frac12+\frac12V^2$ a.e. (Lemma 2.1(c)). So
$\frac12V^2+\tilde HV=\frac12+\frac12V^2-\mathrm{Re}\,q^*+\frac12=\frac12$. [Equivalently $\mathrm{Re}\,q^*-\frac12(\mathrm{Im}\,q^*)^2=\frac12$: the boundary values of $q$ lie on the parabola
$\partial\Omega$, $\Omega:=\{X+iY:X>\frac12+\frac12Y^2\}$.]
(d) $V\in L^4$, so $\frac12V^2\in L^2$. By (c), (F1), (F2) and $\int\varphi_x=0$:
$\int\frac12V^2\varphi_x=\int(\frac12-\tilde HV)\varphi_x=\int V\,\tilde H\varphi_x=\int V\Lambda\varphi$. For $u(x,t)=V(x)$ and $\varphi\in C_c^\infty(\mathbb T\times[0,\infty))$, Fubini gives
$\int_0^\infty\!\int V\varphi_t=-\int V\varphi(\cdot,0)$ and $\int_0^\infty\big[\int(\frac12V^2\varphi_x-V\Lambda\varphi)dx\big]dt=0$, which is (D). For $U=-V$:
$-\frac12U^2\varphi_x-U\Lambda\varphi=-(\frac12V^2\varphi_x-V\Lambda\varphi)$. KNS's definition asks $u\in L^2([0,T],L^2)\cap C_w([0,T],L^2)$, $du/dt\in L^1([0,T],H^{-1})$
and $(u,\varphi)_t=-\frac12(u^2,\varphi_x)-(u,\Lambda\varphi)$ a.e. $t$, $(u,\varphi)(0)=(u_0,\varphi)$: for $u\equiv U$ both sides of the identity vanish.
(e) $V(h/2)-V(-h/2)=2V(h/2)\to\infty$ as $h\downarrow0$, and $V$ is continuous on $(0,1)$; so $\{x:V(x+h)-V(x)>h/t\}$ contains an interval around $-h/2$ for small $h$. $\square$

**Remark 2.2 (why order one forces infinite traces).** For the ansatz $u=A\,\mathrm{sgn}(x)\log\frac1{|x|}$ on $\mathbb R$ one has
$H(\mathrm{sgn}\,x\log|x|)=\frac1\pi\log^2|x|+c$ (Hilbert transform with $\Lambda=H\partial_x$), and $\frac12u^2+Hu$ is constant iff $A=\frac2\pi$; $V$ is the
periodic version ($V(x)\sim\frac2\pi\,\mathrm{sgn}(x)\log\frac1{|x|}$ near $0$). With finite traces, $\Lambda$ of a jump $J$ is $\frac J\pi\,\mathrm{p.v.}\frac1x$, which
$(\frac12u^2)_x$ can only balance if $\frac12u^2\approx-\frac J\pi\log|x|$, i.e. if the traces are infinite. This is why the Alibaud–Andreianov
construction (traces $\pm1$) needs $\lambda<1$.

## 3. Non-uniqueness in $C([0,T];L^p)$ (answer to Q)

**Lemma 3.1 (the KNS solution is a distributional solution) [claimed; standard].** Let $u_0\in L^2(\mathbb T)$ and $u(t)=S(t)u_0$. Then $u$ satisfies
(D) with datum $u_0$ and $T=\infty$. If moreover $u_0\in L^p$ for some $p\in(1,\infty)$ then $u\in C([0,\infty);L^r)$ for every $r\in[1,\infty)$ with
$u_0\in L^{r'}$ for some $r'>r$ (in particular for every $r<\infty$ if $u_0\in\bigcap_{q<\infty}L^q$).

*Proof.* Let $\varphi\in C_c^\infty(\mathbb T\times[0,\infty))$ with $\varphi=0$ for $t\ge T_1$, and $0<\varepsilon<T_1$. By (S3) $u$ is classical on $\mathbb T\times[\varepsilon,T_1]$, so
multiplying (B) by $\varphi$ and integrating by parts in $t$ (boundary term at $t=\varepsilon$), in $x$ (periodicity), and using $\int(\Lambda u)\varphi=\int u\Lambda\varphi$
for smooth functions,
$$\int_\varepsilon^\infty\!\!\int\big(u\varphi_t+\tfrac12u^2\varphi_x-u\Lambda\varphi\big)+\int u(\varepsilon)\varphi(\varepsilon)=0 .$$
As $\varepsilon\to0$: $u(\varepsilon)\to u_0$ in $L^1$ (S1) and $\varphi(\varepsilon)\to\varphi(0)$ uniformly, so the last term tends to $\int u_0\varphi(0)$; and
$\int_0^\varepsilon\!\int|u\varphi_t+\frac12u^2\varphi_x-u\Lambda\varphi|\le C_\varphi\varepsilon(\|u_0\|_1+\|u_0\|_2^2)\to0$ by (S5) and (S2). This is (D).
Continuity in $L^r$: for $t_0>0$, $u$ is uniformly continuous on $\mathbb T\times[t_0/2,2t_0]$ (S3), hence continuous at $t_0$ into $C(\mathbb T)$. At $t_0=0$:
$\|u(t)-u_0\|_r\le\|u(t)-u_0\|_1^{\gamma}\|u(t)-u_0\|_{r'}^{1-\gamma}$ with $\frac1r=\gamma+\frac{1-\gamma}{r'}$, and $\|u(t)-u_0\|_{r'}\le2\|u_0\|_{r'}$ by (S5).
Supplement for $u_0\in L^p$, $1<p<2$ (used in §6): the same proof works, because $\int_0^\varepsilon\|u(t)\|_2^2dt\to0$. Indeed, with $m=\hat u_0(0)$,
$S(t)u_0=\tau_{-mt}S(t)(u_0-m)+m$ (companion Prop. 4.2(e)), and for mean-zero data KNS (96) with (S4), (S5) give
$\|S(t)u_0\|_2^2\le\|S(t)u_0\|_\infty^{2-p}\|S(t)u_0\|_p^p\le Ct^{-(2-p)/p}$ for $0<t\le1$, which is integrable since $p>1$. So $S(\cdot)u_0$ is a distributional
solution in $C([0,\infty);L^p)\cap L^2_{loc}(\mathbb T\times[0,\infty))$ for every $u_0\in L^p$, $1<p<\infty$. $\square$

**Theorem 2 [claimed]. (Non-uniqueness at the critical order.)** Let $V$ be as in Theorem 1. For $t_0\in[0,\infty]$ define
$$u^{t_0}(t):=V\ \ (0\le t\le t_0),\qquad u^{t_0}(t):=S(t-t_0)V\ \ (t>t_0).$$
Then:
(a) every $u^{t_0}$ is a distributional solution of (B) with datum $V$ (Definition D, $T=\infty$), and $u^{t_0}\in C([0,\infty);L^p(\mathbb T))$ for every
$p\in[1,\infty)$; moreover $u^{t_0}\in C([0,\infty);H^s(\mathbb T))$ for every $s\in(0,\frac12)$;
(b) $u^{t_0}\ne u^{t_1}$ for $t_0\ne t_1$; precisely $u^{t_0}(t)\ne u^{t_1}(t)$ for all $t\in(\min(t_0,t_1),\max(t_0,t_1)]$ (for every $t>t_0$ if $t_1=\infty$);
(c) $u^0=S(\cdot)V$ is the KNS solution (real analytic for $t>0$, bounded for $t>0$, the unique solution in the natural class $\mathcal S$), and
$u^\infty\equiv V$ is stationary and unbounded at every time.
In particular, for every $p\in(1,\infty)$ and $T>0$ the class $\mathcal W_p(T)$ of `NOTE.md` contains infinitely many solutions with datum $V$,
so the answer to Question Q is **negative** for every $p$. The same holds for (79) with datum $-V(x)=\frac2\pi\log\tan\frac{\pi x}2$ (solutions $-u^{t_0}$),
also for KNS's own notion of weak solution (KNS §1, TeX l. 214–222).

*Proof.* (a) For $t_0=\infty$ this is Theorem 1(d) (and $u^\infty$ is constant in time). For $t_0=0$ it is Lemma 3.1 ($V\in\bigcap_{q<\infty}L^q$ by
Theorem 1(a)). Let $0<t_0<\infty$ and $\varphi\in C_c^\infty(\mathbb T\times[0,\infty))$. On $[0,t_0]$, Fubini and $\int(\frac12V^2\varphi_x-V\Lambda\varphi)dx=0$ (Thm 1(d)) give
$$\int_0^{t_0}\!\!\int\big(V\varphi_t+\tfrac12V^2\varphi_x-V\Lambda\varphi\big)=\int V\varphi(t_0)-\int V\varphi(0).$$
The function $\tilde\varphi(x,s):=\varphi(x,s+t_0)$ lies in $C_c^\infty(\mathbb T\times[0,\infty))$, so Lemma 3.1 for $S(\cdot)V$ gives
$\int_{t_0}^\infty\!\int(u\varphi_t+\frac12u^2\varphi_x-u\Lambda\varphi)+\int V\varphi(t_0)=0$ with $u=u^{t_0}$. Adding the two identities gives (D) with datum $V$.
Continuity: on $[0,t_0]$ constant; on $[t_0,\infty)$ it is $S(\cdot-t_0)V$, continuous into every $L^p$ by Lemma 3.1, with value $V$ at $t_0$.
$H^s$: $V\in H^s$ for $s<\frac12$ (Theorem 1(b)), and $S(\cdot)V\in C([0,\infty);H^s)$ for $0<s<\frac12$ by the companion Theorem A (VERIFIED, `targets/
burgers-continuity/AUDIT.md`; it applies to every real $u_0\in H^s$, here of mean zero).
(b) Let $t_0<t_1$ and $t\in(t_0,t_1]$. Then $u^{t_0}(t)=S(t-t_0)V\in C(\mathbb T)$ is bounded by (S3), while $u^{t_1}(t)=V\notin L^\infty$ (Theorem 1(a)).
(c) By (S4) $S(\cdot)V=-(\text{KNS solution of (79) with datum }-V)$; real analyticity for $t>0$ is KNS Theorem 5.3. Uniqueness in $\mathcal S$: K3 of
`NOTE.md` (companion paper Remark 4.3). For (79): $u$ solves (D) for (B) iff $-u$ solves the corresponding identity for (79), and KNS's
conditions ($C_w([0,T],L^2)$, $du/dt\in L^1([0,T],H^{-1})$, the identity for a.e. $t$) hold for $-u^{t_0}$: on $[0,t_0]$ trivially; on $(t_0,T]$,
$du/dt=(\frac12u^2)_x-\Lambda u$ with $\|(\frac12u^2)_x\|_{H^{-1}}\le C\|u\|_4^2\le C\|V\|_4^2$ (S5) and $\|\Lambda u\|_{H^{-1}}\le C\|u\|_2$; the identity for a.e. $t$ follows
from the space-time identity by testing with $\varphi(x)\psi(t)$, $\psi\in C_c^\infty((0,T))$. $\square$

**Remark 3.2 (what the counterexample does and does not touch).**
(i) The failure is not caused by the behavior at $t=0$ alone: $u^\infty$ is singular at all times. It is excluded by any condition forcing
boundedness for some $t>0$, e.g. $u\in L^\infty_{loc}((0,T];L^\infty)$, and by the energy class: $V\notin H^{1/2}$ (Theorem 1(b)), so
$u^\infty\notin L^2(0,T;H^{1/2})$, while $S(\cdot)V\in\mathcal E$. So Q-b and Q-E of `NOTE.md` are untouched (§7).
(ii) The data $V$ lie in $H^s$ for all $s<\frac12$, in every $L^p$, $p<\infty$, and in $\exp(cL)$ for $c<\frac\pi2$, but not in $H^{1/2}$, BMO or $L^\infty$
($V$ is odd and $\frac1{2r}\int_{-r}^r|V|\sim\frac2\pi\log\frac1r$, so $V\notin$ BMO). Uniqueness of weak solutions is known for data in $H^s$, $s>\frac12$, within
$C([0,T],L^2)\cap L^{3/(2\delta)}([0,T],H^\delta)$, $\delta>\frac12$ (KNS Thm 2.8 = K2); Theorem 2 shows that without such a condition uniqueness
fails already in $C([0,T];H^s)$, every $s<\frac12$.
(iii) Galilean boosts $u(x,t)\mapsto u(x-ct,t)+c$ and the dilations/rotations of $\mathbb T$ (and the inner-function family of Prop. 3) give
travelling and multi-shock versions; e.g. $V(nx)$ ($n\ge1$) is stationary (critical scaling).
(iv) The proof uses no smallness and no fine estimate: only the exact solution and the fact that the KNS solution is bounded for $t>0$.

## 4. All $L^2$ stationary solutions; bounded ones are constant

Let $\Omega:=\{X+iY:\ X>\frac12+\frac12Y^2\}$ (convex; $\partial\Omega=\{\frac12+\frac12y^2+iy:y\in\mathbb R\}$).

**Lemma 4.1 [claimed; classical].** $q$ maps $D$ conformally onto $\Omega$ and extends to a homeomorphism of $\overline D$ onto $\overline\Omega\cup\{\infty\}$
(closure in the Riemann sphere) with $q(1)=\infty$ and $q(\partial D\setminus\{1\})=\partial\Omega$.
(The map is the one used for "parabolic starlike functions" in geometric function theory, $1+\frac2{\pi^2}(\log\frac{1+\sqrt z}{1-\sqrt z})^2$.)

*Proof.* $L(w):=\mathrm{Log}\frac{1+w}{1-w}=2\,\mathrm{artanh}\,w$ maps $D$ conformally onto the strip $\Sigma=\{|\mathrm{Im}\,\zeta|<\frac\pi2\}$ (Möbius map onto the right half
plane, then $\mathrm{Log}$), and is odd. Hence $\psi(z):=L(\sqrt z)^2$ is well defined on $D$ and $q=1+\frac2{\pi^2}\psi$. *Injective:* if $\psi(z_1)=\psi(z_2)$ then
$L(w_1)=\pm L(w_2)=L(\pm w_2)$ ($w_j^2=z_j$), so $w_1=\pm w_2$ and $z_1=z_2$. *Image:* $\psi(D)=\{\zeta^2:\zeta\in\Sigma\}$. Let
$P=\{X'+iY':X'>Y'^2/\pi^2-\pi^2/4\}$. For $\zeta=\sigma+i\tau$, $X'+iY':=\zeta^2=\sigma^2-\tau^2+2i\sigma\tau$ satisfies the identity
$X'-Y'^2/\pi^2+\pi^2/4=(1-4\tau^2/\pi^2)(\sigma^2+\pi^2/4)$, so $\zeta^2\in P$ iff $|\tau|<\frac\pi2$. Hence $\Sigma^2\subset P$, and every $w\in P$ is the square of
some $\zeta$, which then lies in $\Sigma$: $\psi(D)=P$. Finally $1+\frac2{\pi^2}P=\Omega$ (with $X=1+2X'/\pi^2$, $Y=2Y'/\pi^2$:
$X-\frac12-\frac12Y^2=\frac2{\pi^2}(X'-Y'^2/\pi^2+\pi^2/4)$).
*Boundary:* by Lemma 2.1(b), $x\mapsto q(e^{2\pi ix})=\frac12+\frac12V^2+iV$ is a bijection of $(0,1)$ onto $\partial\Omega$ ($V$ is a decreasing bijection
onto $\mathbb R$), $q$ is continuous on $\overline D\setminus\{1\}$, and $|q(z)|\to\infty$ as $z\to1$ ($|\mathrm{artanh}\sqrt z|\ge\frac12\log\frac{|1+\sqrt z|}{|1-\sqrt z|}\to\infty$).
A continuous bijection of the compact $\overline D$ onto the Hausdorff $\overline\Omega\cup\{\infty\}$ is a homeomorphism. $\square$

**Proposition 3 [claimed].** For real $u\in L^2(\mathbb T)$ the following are equivalent:
(i) $(\frac12u^2)_x+\Lambda u=0$ in $\mathcal D'(\mathbb T)$ (stationary distributional solution of (B));
(ii) $\frac12u^2+\tilde Hu=C$ a.e., for a constant $C$ (then $C=\frac12\int u^2$, and $u\in L^4$);
(iii) $u$ is constant, or $u=\mathrm{Im}\,q(I^*)$ a.e. for a non-constant inner function $I$ (boundary function $I^*$).
Moreover, every bounded $u$ satisfying (i) is constant. For $I(z)=z$ one gets $V$; for $I(z)=z^n$, $V(nx)$.

*Proof.* (i)⇔(ii): for $u\in L^2$ and $\varphi\in C^\infty$, $\int u\Lambda\varphi=\int u\tilde H\varphi_x=-\int(\tilde Hu)\varphi_x$ by (F1)–(F2), so (i) says
$\partial_x(\frac12u^2+\tilde Hu)=0$ in $\mathcal D'(\mathbb T)$, i.e. $\frac12u^2+\tilde Hu$ is a.e. constant; integrating, $C=\frac12\int u^2$ ($\int\tilde Hu=0$), and $u^2=2(C-\tilde Hu)\in L^2$.
(ii)⇒(iii): put $G^*:=\frac12+C-\tilde Hu+iu\in L^2$. For $k<0$: $\widehat{G^*}(k)=-i\hat u(k)+i\hat u(k)=0$. So $G(z):=\sum_{k\ge0}\widehat{G^*}(k)z^k\in H^2(D)$ has
boundary function $G^*$, and $\mathrm{Re}\,G^*-\frac12(\mathrm{Im}\,G^*)^2=\frac12+C-\tilde Hu-\frac12u^2=\frac12$ a.e., i.e. $G^*\in\partial\Omega$ a.e. With $P_z$ the Poisson kernel,
$\mathrm{Re}\,G=P_z*\mathrm{Re}\,G^*$, $\mathrm{Im}\,G=P_z*u$, and $(P_z*u)^2\le P_z*u^2$ (Cauchy–Schwarz, $P_z\ge0$, $\int P_z=1$); hence
$\mathrm{Re}\,G-\frac12(\mathrm{Im}\,G)^2\ge P_z*(\mathrm{Re}\,G^*-\frac12u^2)=\frac12$, i.e. $G(D)\subset\overline\Omega$. If $G$ is constant, $u=\mathrm{Im}\,G^*$ is constant. Otherwise $G(D)$ is
open, so $G(D)\subset\Omega$, and $I:=q^{-1}\circ G:D\to D$ is holomorphic (Lemma 4.1). $G$ has nontangential limits $G^*(x)\in\partial\Omega$ for a.e. $x$ (Fatou's theorem
for $H^2$), and $q^{-1}$ is continuous on $\overline\Omega\cup\{\infty\}$, so $I$ has nontangential limits $q^{-1}(G^*(x))\in\partial D$ a.e.: $I$ is inner and $u=\mathrm{Im}\,G^*=\mathrm{Im}\,q(I^*)$.
(iii)⇒(ii): constants satisfy (ii). Let $I$ be a non-constant inner function. (1) $|\{I^*=e^{i\alpha}\}|=0$ for each $\alpha$: otherwise $I-e^{i\alpha}\in H^\infty$, not $\equiv0$,
has zero boundary values on a set of positive measure, contradicting $\int\log|I^*-e^{i\alpha}|>-\infty$ (F. and M. Riesz/Jensen). (2) $G:=q\circ I\in H^2$ by
Littlewood's subordination principle (Duren, Thm 1.7; for $I(0)\ne0$ compose with a disc automorphism, which preserves $H^2$). (3) At a.e. $x$,
$I\to I^*(x)\in\partial D\setminus\{1\}$ nontangentially and $q$ is continuous there, so $G^*=q(I^*)\in\partial\Omega$ a.e. (4) For $F\in H^2$ with $F^*=A+iB$:
$\hat A(k)=i\,\mathrm{sgn}(k)\hat B(k)$ for $k\ne0$ (from $\widehat{F^*}(k)=0$, $k<0$, and reality of $A,B$), i.e. $A=-\tilde HB+\hat A(0)$. With $B=u=\mathrm{Im}\,q(I^*)$,
$A=\frac12+\frac12u^2$: $\frac12u^2+\tilde Hu=\mathrm{Re}\,G(0)-\frac12$.
Bounded ⇒ constant: let $u$ satisfy (i), $u\in L^\infty$, and suppose $u$ is not constant; then $u=\mathrm{Im}\,q(I^*)$ with $I$ non-constant inner. Let $M>\|u\|_\infty$.
Since $|V(x)|\to\infty$ as $x\to0^+$ or $x\to1^-$, there is an open arc $J\ni1$ of $\partial D$ with $|\mathrm{Im}\,q(\zeta)|>M$ for $\zeta\in J\setminus\{1\}$. Let $h=P[1_J]$ (Poisson
integral of the indicator), harmonic with $0<h<1$ in $D$, continuous on $\overline D$ minus the two endpoints of $J$. Then $h\circ I$ is bounded and harmonic,
so it is the Poisson integral of its boundary function, which equals $1_J(I^*)$ a.e. (by (1) the endpoints and the point $1$ are taken on null sets). If
$|\{I^*\in J\}|=0$, then $h\circ I\equiv0$, contradicting $h>0$. So $|\{I^*\in J\setminus\{1\}\}|>0$ and $|u|>M$ there, a contradiction. $\square$

**Remark 4.2.** (a) The proposition is a hidden symmetry of the critical stationary problem: composition with boundary maps of inner functions
(in particular with Möbius maps of the disc) maps stationary solutions to stationary solutions. (b) Consequences for the residual: the stationary
non-entropic mechanism of Alibaud–Andreianov (which at order $\lambda<1$ gives *bounded* counterexamples) gives no bounded counterexample at
$\lambda=1$; every non-constant stationary solution is unbounded. This is evidence for Lemma M of §7. (c) Travelling waves $u=W(x-ct)$ satisfy
$\frac12(W-c)^2+\tilde HW=C'$, i.e. $W-c$ is stationary: they are Galilean boosts of the above, and are unbounded unless constant.

## 5. Uniqueness for solutions of small oscillation (positive partial result)

**Lemma 5.1 (scalar ODE in distributions) [claimed; standard].** Let $0<T<\infty$, $\beta\in L^2(0,T)$, $g\in L^2(0,T)$, $h\in L^1(0,T)$ (complex valued) with
$$\int_0^T\big(g\psi'-\beta g\psi+h\psi\big)\,dt=0\qquad\forall\psi\in C_c^\infty([0,T)).$$
Then, with $B(t)=\int_0^t\beta$, $g(t)=\int_0^te^{-(B(t)-B(s))}h(s)\,ds$ for a.e. $t\in(0,T)$.

*Proof.* (1) The identity extends to every $\psi\in H^1(0,T)$ vanishing on $[T-\delta,T)$ for some $\delta>0$: extend $\psi$ evenly across $0$ and mollify
(radius $<\delta/2$); the mollified $\psi_n$ are in $C_c^\infty([0,T))$ (restricted), $\psi_n'\to\psi'$ in $L^2$ and $\psi_n\to\psi$ uniformly ($H^1\subset C$), while
$g\in L^2$, $\beta g\in L^1$, $h\in L^1$. (2) For $\chi\in C_c^\infty([0,T))$ take $\psi=e^{B}\chi$ ($e^B\in H^1$ since $B'=\beta\in L^2$): $\psi'-\beta\psi=e^B\chi'$, so
$\int(G\chi'+K\chi)=0$ with $G=e^Bg$, $K=e^Bh\in L^1$. (3) $R:=G-\int_0^\cdot K$ satisfies $\int R\chi'=0$ for all such $\chi$ (Fubini:
$\int_0^T(\int_0^tK)\chi'(t)dt=-\int_0^TK\chi$). Taking $\chi'$ an arbitrary element of $C_c^\infty((0,T))$ with integral $0$ shows $R=r$ a.e. for a constant $r$;
taking $\chi$ with $\chi(0)=1$ gives $-r=0$. So $G(t)=\int_0^tK$ a.e. $\square$

**Theorem 4 [claimed]. (Uniqueness below oscillation 2.)** Let $0<T<\infty$, $u_0\in L^1(\mathbb T)$, and let $u,v\in L^2(\mathbb T\times(0,T))$ be distributional
solutions of (B) on $[0,T)$ with datum $u_0$. Assume there are a measurable $c:(0,T)\to\mathbb R$ and $\theta\in[0,1)$ with
$$|u(x,t)+v(x,t)-2c(t)|\le2\theta\qquad\text{for a.e. }(x,t)\in\mathbb T\times(0,T).$$
Then $u=v$ a.e. More precisely, for any two such solutions with possibly different data (both defined on $(t_1,T)$, attaining $w(t_1):=u(t_1)-v(t_1)\in L^2$
in the sense of (D) on $[t_1,T)$): $\|u-v\|_{L^2(\mathbb T\times(t_1,T))}\le(1-\theta)^{-1}(T-t_1)^{1/2}\|w(t_1)\|_{L^2}$.

*Proof.* Let $w=u-v$, $a=\frac12(u+v)$, $\tilde a=a-c$, so $|\tilde a|\le\theta$. Since $\frac12(u^2-v^2)=aw$, subtracting the identities (D) gives
$\int_0^T\!\int(w\varphi_t+aw\varphi_x-w\Lambda\varphi)=0$ for all $\varphi\in C_c^\infty(\mathbb T\times[0,T))$. Note $c\in L^2(0,T)$: $|c(t)|\le|a(x,t)|+\theta$, integrate in $x$.
Fix $k\in\mathbb Z$ and test with $\varphi=e^{-2\pi ikx}\psi(t)$ (real and imaginary parts separately), $\psi\in C_c^\infty([0,T))$: $\varphi_x=-2\pi ik\varphi$, $\Lambda\varphi=2\pi|k|\varphi$.
With $\hat w(k,t)=\int w(x,t)e^{-2\pi ikx}dx$ and $f:=\tilde aw$ (so $\widehat{aw}(k,t)=c(t)\hat w(k,t)+\hat f(k,t)$):
$$\int_0^T\Big(\hat w\psi'-\big(2\pi|k|+2\pi ikc\big)\hat w\psi-2\pi ik\hat f\psi\Big)dt=0 .$$
Here $\hat w(k,\cdot)\in L^2(0,T)$, $\hat f(k,\cdot)\in L^2(0,T)$ ($|f|\le\theta|w|$), $\beta:=2\pi|k|+2\pi ikc\in L^2(0,T)$. Lemma 5.1 with $h=-2\pi ik\hat f(k,\cdot)$ gives, for a.e. $t$,
$$\hat w(k,t)=-2\pi ik\int_0^te^{-2\pi|k|(t-s)}e^{-2\pi ik\int_s^tc}\,\hat f(k,s)\,ds,\qquad |\hat w(k,t)|\le\int_0^t\rho_k(t-s)|\hat f(k,s)|\,ds,$$
$\rho_k(\tau)=2\pi|k|e^{-2\pi|k|\tau}$, and $\hat w(0,t)=0$. Since $\int_0^\infty\rho_k=1$ ($k\ne0$), Young's inequality on $(0,T)$ gives
$\|\hat w(k,\cdot)\|_{L^2(0,T)}\le\|\hat f(k,\cdot)\|_{L^2(0,T)}$. Summing over $k$ (Parseval for a.e. $t$, Tonelli):
$\|w\|_{L^2(\mathbb T\times(0,T))}^2\le\sum_{k\ne0}\|\hat f(k,\cdot)\|^2_{L^2(0,T)}\le\|f\|^2_{L^2}\le\theta^2\|w\|^2_{L^2}$. As $\theta<1$ and $\|w\|_{L^2}<\infty$, $w=0$.
For nonzero $w(t_1)$ the same computation on $(t_1,T)$ (Lemma 5.1 with initial term, i.e. applied to $g-e^{-(B-B(t_1))}\hat w(k,t_1)$) adds
$e^{-2\pi|k|(t-t_1)-2\pi ik\int_{t_1}^tc}\,\hat w(k,t_1)$, whose $L^2(t_1,T)$ norm is $\le(T-t_1)^{1/2}|\hat w(k,t_1)|$; then $\|w\|\le(T-t_1)^{1/2}\|w(t_1)\|_2+\theta\|w\|$. $\square$

**Corollary 5.2 [claimed].** (a) If $u,v\in L^\infty(\mathbb T\times(0,T))$ are distributional solutions with the same datum and
$\operatorname{ess\,osc}_xu(\cdot,t)+\operatorname{ess\,osc}_xv(\cdot,t)\le4\theta$ for a.e. $t$, with $\theta<1$, then $u=v$.
(b) Let $u_0\in L^\infty(\mathbb T)$ with $\delta_0:=\operatorname{ess\,sup}u_0-\operatorname{ess\,inf}u_0<2$. Then $S(t)u_0$ takes values in $[\operatorname{ess\,inf}u_0,\operatorname{ess\,sup}u_0]$ and is the only
distributional solution $v\in L^\infty(\mathbb T\times(0,T))$ with datum $u_0$ such that $\operatorname{ess\,osc}_xv(\cdot,t)\le\delta$ for a.e. $t$, for any fixed $\delta<4-\delta_0$
(in particular, the only one obeying the maximum principle $\operatorname{ess\,inf}u_0\le v\le\operatorname{ess\,sup}u_0$).
(c) Scale invariance: the hypothesis of Theorem 4 is invariant under $u(x,t)\mapsto u(Bx,Bt)$ and under Galilean boosts; on a circle of length $P$
(with $\Lambda=(-\partial_{xx})^{1/2}$) the threshold is the same.

*Proof.* (a) $m(t):=\operatorname{ess\,inf}_x(u+v)(\cdot,t)$ and $M(t):=\operatorname{ess\,sup}_x(u+v)(\cdot,t)$ are measurable (for bounded $F$ and $K\ge\|F\|_\infty$,
$\operatorname{ess\,sup}_xF(\cdot,t)=\lim_{j\to\infty}\|F(\cdot,t)+K\|_{L^j(\mathbb T)}-K$, measurable by Tonelli), $M-m\le\operatorname{osc}u+\operatorname{osc}v\le4\theta$; take $c=\frac{m+M}4$.
(b) The constants $m_0=\operatorname{ess\,inf}u_0$, $M_0=\operatorname{ess\,sup}u_0$ are solutions, $S(t)M_0=M_0$, so by (S1) $\int(S(t)u_0-M_0)_+\le\int(u_0-M_0)_+=0$, and similarly
below. $S(\cdot)u_0$ is a distributional solution (Lemma 3.1), bounded, with oscillation $\le\delta_0$. Apply (a) with $4\theta:=\delta_0+\delta<4$.
(c) Both sides scale correctly ($u$ is dimensionless under the critical scaling); boosts change $c(t)$ only. $\square$

**Remark 5.3 (sharpness of the method; relation to the counterexample).** (a) The constant $1$ is the exact $L^2((0,T)\times\mathbb T)$ operator norm of
$f\mapsto\int_0^t\partial_xe^{-(t-s)\Lambda}f(s)\,ds$ (supremum over $k$ of $\|\rho_k\|_{L^1}$, approached as $|k|\to\infty$), so $\theta<1$ cannot be relaxed by this
argument. (b) The counterexample of Theorem 2 has infinite oscillation (and $u+v$ unbounded), so it is consistent with Theorem 4. Whether
oscillation $\ge2$ allows bounded counterexamples is open (§7). At order $\lambda<1$ the operator $\int_0^t\partial_xe^{-(t-s)\Lambda^\lambda}ds$ is unbounded on
$L^2$ (its symbol has size $|k|^{1-\lambda}$), consistent with the Alibaud–Andreianov bounded counterexamples (values in $[-1,1]$). (c) For rough data
$u_0\in L^p\setminus L^\infty$ Theorem 4 says nothing directly: $\operatorname{osc}S(t)u_0$ is of order $t^{-1/p}$ as $t\to0$ (KNS (96) and the scaling).

## 6. Uniqueness in the one-sided Lipschitz (Oleinik) class, for every $L^p$ datum

**Lemma 6.1 (linear adjoint problem) [claimed; standard].** Let $t_1<T$, $b\in C^\infty(\mathbb T\times[t_1,T])$, $\varphi_T\in C^\infty(\mathbb T)$. There is a unique
$\varphi\in C^\infty(\mathbb T\times[t_1,T])$ with $\varphi_t+b\varphi_x-\Lambda\varphi=0$ on $\mathbb T\times[t_1,T]$, $\varphi(T)=\varphi_T$, and for $t\in[t_1,T]$:
(i) $\|\varphi(t)\|_\infty\le\|\varphi_T\|_\infty$; (ii) if $b_x\le\kappa$ on $\mathbb T\times[t_1,T]$ with $\kappa\ge0$, then $\|\varphi_x(t)\|_\infty\le e^{\kappa(T-t)}\|\partial_x\varphi_T\|_\infty$.

*Proof.* Existence/uniqueness/smoothness: in $s=T-t$ the problem is $\varphi_s=b\varphi_x-\Lambda\varphi$, a linear equation with smooth coefficients; Fourier–Galerkin
approximations satisfy $\frac d{ds}\|\partial_x^m\varphi^N\|_2^2\le C_m(\|b\|_{C^{m+1}})\|\varphi^N\|_{H^m}^2$ for every $m$ (the top-order term is
$\int b\,\partial_x^{m+1}\varphi\,\partial_x^m\varphi=-\frac12\int b_x(\partial_x^m\varphi)^2$, and $\int\partial^m_x\varphi\,\Lambda\partial_x^m\varphi\ge0$); Gronwall, compactness and the equation give a
solution in $C^1([0,T-t_1];H^m)$ for all $m$, hence smooth; uniqueness by the $L^2$ estimate. (i) At a point where $\varphi(\cdot,s)$ attains its maximum,
$\varphi_x=0$ and $\Lambda\varphi\ge0$ (companion Lemma 2.2), so $\varphi_s\le0$; with the Danskin-type argument of companion Lemma 3.5 (the maximum $M(s)$ is
Lipschitz and $M'(s)=\varphi_s(x_s,s)$ at a.e. $s$) $M$ is non-increasing; same for the minimum. (ii) $\psi=\varphi_x$ solves $\psi_s=b\psi_x+b_x\psi-\Lambda\psi$. At a
maximum point of $\psi(\cdot,s)$ with $\psi>0$: $\psi_s\le b_x\psi\le\kappa\psi$; at a minimum point with $\psi<0$: $\psi_s\ge b_x\psi\ge\kappa\psi$. So
$(\max\psi)_+$ and $(\min\psi)_-$ satisfy $f'\le\kappa f$ a.e., hence grow at most like $e^{\kappa s}$. $\square$

**Theorem 5 [claimed; novelty to be checked — classical duality method of Oleinik].** Let $1<p<\infty$, $u_0\in L^p(\mathbb T)$, $T>0$, and let
$v\in C([0,T];L^1(\mathbb T))\cap L^2_{loc}(\mathbb T\times[0,T))$ be a distributional solution of (B) with datum $u_0$ such that for every $\varepsilon\in(0,T)$ there is $\kappa_\varepsilon<\infty$ with
$$v(x+h,t)-v(x,t)\le\kappa_\varepsilon h\qquad\text{for a.e. }t\in(\varepsilon,T),\ \text{every }h>0,\ \text{a.e. }x.\tag{O}$$
Then $v(t)=S(t)u_0$ for all $t\in[0,T]$. In particular the KNS solution is the unique distributional solution in $C([0,T];L^1)$ satisfying the
Oleinik bound $v(x+h,t)-v(x,t)\le h/t$ (which it satisfies: companion Lemma 4.4(ii)). For (79) the condition reads $v(x+h,t)-v(x,t)\ge-\kappa_\varepsilon h$.

*Proof.* Step 0 (boundedness). If a 1-periodic $f$ satisfies $f(x+h)-f(x)\le\kappa h$ for every $h>0$ and a.e. $x$, then for a.e. $(x,y)$ (Fubini), with
$h=(y-x)\bmod1\in[0,1)$, $f(y)\le f(x)+\kappa$; so $\operatorname{ess\,osc}f\le\kappa$ and $\|f\|_\infty\le\|f\|_1+\kappa$. Hence $v\in L^\infty(\mathbb T\times(\varepsilon,T))$ for every $\varepsilon>0$.
The same holds for $u:=S(\cdot)u_0$ with $\kappa_\varepsilon=1/\varepsilon$ (companion Lemma 4.4(ii)), and $u$ is a distributional solution (Lemma 3.1 and its supplement).
Step 1 (weak form on $[\varepsilon,T]$). Fix $\varepsilon\in(0,T)$. For $\varphi\in C^\infty(\mathbb T\times[\varepsilon,T])$ (extended smoothly to $t<\varepsilon$), use (D) with $\varphi\chi_\delta$, where
$\chi_\delta$ is the piecewise linear function of $t$ equal to $0$ on $[0,\varepsilon]$, rising linearly to $1$ on $[\varepsilon,\varepsilon+\delta]$, equal to $1$ on $[\varepsilon+\delta,T-2\delta]$,
falling linearly to $0$ on $[T-2\delta,T-\delta]$, and $0$ after. This is allowed: $\varphi\chi_\delta$ is a uniform limit of test functions $\varphi\,(\chi_\delta*\eta_n)$ with
$C_c^\infty$ time mollifications whose time derivatives converge in $L^1(dt)$, and $v\in L^\infty(\mathbb T\times(\varepsilon/2,T))$ (Step 0). Letting $\delta\to0$, the derivative of
$\chi_\delta$ produces $\frac1\delta\int_\varepsilon^{\varepsilon+\delta}\!\int v\varphi-\frac1\delta\int_{T-2\delta}^{T-\delta}\!\int v\varphi\to\int v(\varepsilon)\varphi(\varepsilon)-\int v(T)\varphi(T)$, by continuity of $v$ in $L^1$:
$\int_\varepsilon^T\!\int(v\varphi_t+\frac12v^2\varphi_x-v\Lambda\varphi)+\int v(\varepsilon)\varphi(\varepsilon)-\int v(T)\varphi(T)=0$; likewise for $u$. With $w=v-u$, $a=\frac12(u+v)$:
$$\int_\varepsilon^T\!\!\int w(\varphi_t+a\varphi_x-\Lambda\varphi)+\int w(\varepsilon)\varphi(\varepsilon)-\int w(T)\varphi(T)=0 .\tag{6.1}$$
Here $a,w\in L^\infty(\mathbb T\times(\varepsilon,T))$ and $a(x+h,t)-a(x,t)\le\kappa h$ with $\kappa:=\max(\kappa_\varepsilon,1/\varepsilon)$.
Step 2 (regularized adjoint). Extend $a$ by $0$ outside $\mathbb T\times(\varepsilon,T)$ and let $a^\mu=a*\rho_\mu$ (space-time mollifier). Then $a^\mu\in C^\infty$, $\|a^\mu\|_\infty\le\|a\|_\infty$,
$a^\mu\to a$ in $L^1(\mathbb T\times(\varepsilon,T))$, and $a^\mu(x+h,t)-a^\mu(x,t)\le\kappa h$ for all $x,t,h>0$ (an average of functions with this property; $0$ has it), so $a^\mu_x\le\kappa$.
Given $\varphi_T\in C^\infty(\mathbb T)$, let $\varphi^\mu$ be the solution of Lemma 6.1 with $b=a^\mu$ on $[\varepsilon,T]$. Insert $\varphi^\mu$ in (6.1): since $\varphi^\mu_t-\Lambda\varphi^\mu=-a^\mu\varphi^\mu_x$,
$$\int w(T)\varphi_T=\int w(\varepsilon)\varphi^\mu(\varepsilon)+\int_\varepsilon^T\!\!\int w\,(a-a^\mu)\,\varphi^\mu_x .$$
The last term is at most $\|w\|_{L^\infty(\mathbb T\times(\varepsilon,T))}\|a-a^\mu\|_{L^1}e^{\kappa T}\|\partial_x\varphi_T\|_\infty\to0$ as $\mu\to0$ (Lemma 6.1(ii)); the first is at most
$\|w(\varepsilon)\|_1\|\varphi_T\|_\infty$ (Lemma 6.1(i)). Hence $|\int w(T)\varphi_T|\le\|w(\varepsilon)\|_1\|\varphi_T\|_\infty$ for every $\varepsilon\in(0,T)$.
Step 3. $\|w(\varepsilon)\|_1\le\|v(\varepsilon)-u_0\|_1+\|u_0-u(\varepsilon)\|_1\to0$ as $\varepsilon\to0$. So $\int w(T)\varphi_T=0$ for all $\varphi_T$, i.e. $v(T)=u(T)$; the same on $[0,T']$ for $T'<T$. $\square$

**Remark 6.2.** (a) [sketch, not claimed] Steps 0–3 use the order of $\Lambda$ only through the maximum principle in Lemma 6.1, which holds for
$(-\partial_{xx})^{\lambda/2}$, $\lambda\in(0,2]$. So the same proof should give, at every order: two distributional solutions in $C([0,T];L^1)\cap L^2_{loc}$ with the same
datum, both satisfying (O), coincide. Since entropy solutions satisfy (O) (Alibaud–Andreianov Prop. 3.1, on $\mathbb R$, $\lambda<1$), this is the
uniqueness half of the belief stated in Alibaud–Andreianov Remark 3.1 (arXiv numbering; Remark 3.2 in the journal version): "the Oleinik
inequality gives a necessary and sufficient condition for a weak solution to be an entropy solution". The adaptation to $\mathbb R$ (decay of
the adjoint solution, $L^1_{loc}$ data) is not checked. (b) Together with Theorem 2: at the critical order, distributional solutions in $C([0,T];L^p)$ are
non-unique, but (O) — a one-sided Lipschitz bound for $t>0$ at any rate — restores uniqueness for every $L^p$ datum, with no smallness and no
regularity at $t=0$. The singular behavior as $t\to0$ (KNS Remark 2) plays no role: only $\|w(\varepsilon)\|_1\to0$ is used. (c) (O) implies boundedness for
$t>0$ (Step 0), so the Oleinik class is contained in $\mathcal W^b_p$; the converse is the open part (§7).

## 7. What remains: the class $\mathcal W^b_p$ and the smallest missing lemma

The KNS solution lies in: $\mathcal S$ (classical for $t>0$), $\mathcal W_p$, $\mathcal W^b_p$ (bounded for $t>0$), the Oleinik class (O) with $\kappa_\varepsilon=1/\varepsilon$, the energy
class $\mathcal E$ when $u_0\in L^2$, $C([0,T];H^r)$ when $u_0\in H^r$ ($0<r<\frac12$, K8), and the entropy/kinetic class. Uniqueness status:

| class | status |
|---|---|
| $\mathcal S$ (classical for $t>0$, $C([0,T];L^1)$) | unique — K3 (known in substance; companion Remark 4.3) |
| Oleinik class (O), any locally bounded rate | unique — Theorem 5 [claimed] |
| bounded with $\operatorname{osc}u+\operatorname{osc}v<4$ | unique — Theorem 4 [claimed] (bounded data only) |
| $\mathcal W_p(T)$, every $p\in(1,\infty)$; $C([0,T];H^s)$, $s<\frac12$ | **not unique** — Theorem 2 [claimed] |
| $\mathcal W^b_p(T)$ (bounded for $t>0$); $\mathcal W^\infty$ with large oscillation | open |
| energy class $\mathcal E$ | open (the counterexample is not in $\mathcal E$) |

**Lemma M (smallest missing lemma) [open].** If $t_1<t_2$ and $v\in L^\infty(\mathbb T\times(t_1,t_2))\cap C([t_1,t_2];L^1)$ is a distributional solution of (B) on $[t_1,t_2)$ with
datum $v(t_1)$, then $v(t)=S(t-t_1)v(t_1)$ for $t\in[t_1,t_2]$ (equivalently, by Theorem 5 and companion Lemma 4.4(ii): $v$ satisfies (O) on $(t_1+\varepsilon,t_2)$
with $\kappa=1/\varepsilon$; equivalently: bounded distributional solutions of the critical equation are entropy solutions).

**Proposition 7.1 (reduction) [claimed].** Lemma M implies uniqueness in $\mathcal W^b_p(T)$ for every $p\in(1,\infty)$ (and in $\mathcal W^\infty$).

*Proof.* Let $v\in\mathcal W^b_p(T)$ with datum $u_0$. For $0<\varepsilon<T$, $v$ is bounded on $\mathbb T\times(\varepsilon,T)$, and by Step 1 of the proof of Theorem 5 it is a distributional
solution on $[\varepsilon,T)$ with datum $v(\varepsilon)$; Lemma M gives $v(t)=S(t-\varepsilon)v(\varepsilon)$. By the semigroup property (companion Prop. 4.2(b)) and (S1),
$\|v(t)-S(t)u_0\|_1=\|S(t-\varepsilon)v(\varepsilon)-S(t-\varepsilon)S(\varepsilon)u_0\|_1\le\|v(\varepsilon)-u_0\|_1+\|u_0-S(\varepsilon)u_0\|_1\to0$. $\square$

Evidence for Lemma M (none against):
1. Theorem 4: Lemma M holds whenever $\operatorname{ess\,sup}_t\operatorname{osc}_xv(t)+\operatorname{osc}v(t_1)<4$ (the comparison solution $S(t-t_1)v(t_1)$ has oscillation $\le\operatorname{osc}v(t_1)$
   by (S1); apply Corollary 5.2(a)).
2. Proposition 3 and Remark 4.2(c): bounded stationary solutions and bounded travelling waves are constant, so the mechanism that produces
   bounded counterexamples for $\lambda<1$ (Alibaud–Andreianov) produces none at $\lambda=1$.
3. Heuristic (Remark 2.2): write (B) as $v_t+\partial_xP=0$, $P=\frac12v^2+\tilde Hv$. A jump $J(t)$ of a bounded $v$ at $x_0$ gives $P\approx\frac{J}\pi\log|x-x_0|$, so
   $v_t\approx-\frac{J}{\pi(x-x_0)}$, incompatible with boundedness unless $J$ averages out in time. Non-entropic discontinuities at order one must be
   unbounded (as for $V$).
4. Lemma M is false for $\lambda<1$ (Alibaud–Andreianov), so a proof must use $\lambda=1$ sharply; the norm-one Duhamel bound of Theorem 4 is such a
   tool. The missing step is a localization of Theorem 4 (oscillation $<2$ only at small scales and in a moving frame), which for a general bounded
   distributional solution is not available. A first sub-case to try: Lemma M for $v$ continuous on $\mathbb T\times(t_1,t_2]$.

*Literature status of Lemma M.* The introduction of Alibaud–Andreianov (arXiv:0907.3695, §1) says that for $\lambda>1$ weak solutions
(their Definition 2.2 in arXiv numbering, 2.4 in the journal: $u\in L^\infty$) are unique (Droniou–Gallouët–Vovelle), and "Such a result has been generalized to the critical case
$\lambda=1$ by Kiselev, Nazarov and Shterenberg [24], Dong, Du and Li [15], Miao and Wu [27] and Chan and Czubak [12] for a large class of initial
data (either periodic or $L^2$ or in critical Besov spaces)." Read literally for bounded weak solutions, this is Lemma M. We did not find it proved
in the cited works: KNS prove only the conditional uniqueness K2; Chan–Czubak prove existence of a smooth solution for $L^2$ data (no uniqueness
statement; text searched); Dong–Du–Li and Miao–Wu prove well-posedness in critical spaces, i.e. uniqueness within their solution classes
(abstracts only, not re-checked). Theorem 2 shows the sentence is false without boundedness. Auditors: please check Dong–Du–Li and Miao–Wu
for a proof of Lemma M; if one exists, Proposition 7.1 settles Q-b and Q-∞.

**Remark 7.2 (Serrin-type classes) [sketch, not claimed].** KNS's own conditional class also works for rough data, by the same restart device: if
$v\in C([0,T];L^2)\cap L^{3/(2\delta)}(0,T;H^\delta)$, $\frac12<\delta\le1$, is a weak solution with datum $u_0\in L^2$, then for a.e. $t_0>0$, $v(t_0)\in H^\delta$ and KNS Thm 2.8
(applied from $t_0$, repeatedly, with the global smooth solution of KNS Thm 3.1, after the Galilean reduction to mean zero) gives
$v=S(\cdot-t_0)v(t_0)$ on $[t_0,T]$; then (S1) gives $v=S(\cdot)u_0$. So this class contains at most one solution. (Whether $S(\cdot)u_0$ belongs to it for
rough $u_0$ is not checked: KNS (97) only gives $\|u_x(t)\|_\infty\lesssim F(t)$, which is very large as $t\to0$.)

## 8. Numerical evidence (`code_A/`)
- `stationary_check.py`: the sine coefficients $\frac8{\pi^2}O_n/n$ of $V$ agree with quadrature to all printed digits ($n=1,2,3,10,50$); the truncated
  series ($2^{16}$ modes) gives $\max|\frac12V^2+\tilde HV-\frac12|=4.5\cdot10^{-4}$ on $[0.05,0.95]$ (truncation error near the log singularity).
- `weak_form_mp.py` (25 digits): $\int\frac12V^2\varphi'=\int V\Lambda\varphi$ for $\varphi=\sin2\pi kx,\cos2\pi kx$, $k=1,2,5$, with differences $\le10^{-29}$; the pointwise identity
  $\frac12V^2+\tilde HV=\frac12$ via the principal-value integral $\tilde Hf(x)=\mathrm{p.v.}\int_0^1f(y)\cot\pi(x-y)\,dy$ returns $0.5$ to 15 digits at
  $x=0.1,0.25,0.5,0.8,0.97$.
These are checks of Lemma 2.1/Theorem 1, which are proved by the exact computation in §2; the numerics are not used in any proof.

## 9. New versus known
- Known (used): KNS Thm 5.3, Lemma 5.1, Thm 2.8, Thm 3.1; the $L^1$-theory of the companion paper (Lemmas 2.2, 3.2, 3.5, 4.1, 4.4; Prop. 4.2;
  audited; known in substance: Kato inequality, $L^1$-contraction, Oleinik bound); Hardy-space facts (Fatou, Poisson representation,
  F. and M. Riesz, Littlewood subordination); the conformal map $q$ onto a parabolic region (geometric function theory); Oleinik's duality method
  for uniqueness under one-sided Lipschitz bounds (inviscid case).
- New as far as we can tell (literature check pending): the stationary solution $V$ and the parabola reformulation $\frac12u^2+\tilde Hu=C$ (Theorem 1);
  non-uniqueness of distributional solutions in $C([0,T];L^p)$, all $p<\infty$, at the critical order (Theorem 2), which answers the residual of the
  openness block negatively; the inner-function classification and the rigidity of bounded stationary solutions (Proposition 3); uniqueness for
  oscillation $<2$ (Theorem 4, elementary); uniqueness in the Oleinik class for $L^p$ data at critical order (Theorem 5; the method is classical,
  the statement at fractional order may exist in the literature — Alibaud–Andreianov Remark 3.1 state the related characterization as a belief).
- Searches by constructor A (quick; not a literature report). Web searches: (1) "critical fractional Burgers equation stationary solution
  logarithmic singularity non-uniqueness weak solutions half Laplacian"; (2) "fractal Burgers equation Oleinik one-sided Lipschitz uniqueness
  weak solutions entropy duality fractional Laplacian"; (3) Dong–Du–Li, critical case, uniqueness. No hit contains a stationary solution at
  $\lambda=1$, a non-uniqueness result at $\lambda=1$, or an Oleinik-class uniqueness theorem at fractional order. The returned works were
  Alibaud–Andreianov (K5), Alibaud 2007 (K4), Chan–Czubak, Dong–Du–Li, a critical-Besov global well-posedness paper (Ann. IHP AN 32 (2015)
  687ff.), an analyticity paper at critical order (Ann. IHP AN, doi 10.1016/j.anihpc.2020.02.003), and arXiv:2107.11761 (forced steady states,
  $\lambda\in(1,\frac32)$). An arXiv API search was attempted but rate-limited.

## 10. Ledger (for `NOTE.md` §6)
- C1 → Theorem 1 + Lemma 2.1 [claimed; complete proof §2] [numerical: §8].
- C2 → Theorem 2 [claimed; complete proof §3]. Answer to Q: **NO** for every $p\in(1,\infty)$ (also in $C([0,T];H^s)$, $s<\frac12$, and for KNS's own
  weak-solution notion). Uses the companion results (audited) and KNS Thm 5.3.
- C3 → Proposition 3 + Lemma 4.1 [claimed; complete proof §4].
- C4 → Theorem 4 + Corollary 5.2 [claimed; complete proof §5].
- C6 (new) → Theorem 5: uniqueness in the Oleinik class (O) for every $u_0\in L^p$, $1<p<\infty$ [claimed; complete proof §6].
- C5 → Q-b, Q-∞ reduced to Lemma M (Proposition 7.1 [claimed]); Q-E open. Remark 7.2 [sketch].
