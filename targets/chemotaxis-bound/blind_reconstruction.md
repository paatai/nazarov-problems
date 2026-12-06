# Blind reconstruction — target `chemotaxis-bound`

- Role: blind reconstructor (fresh agent). **Level 1**: I was given only the original hypotheses and the claimed conclusions.
- Phase 1 (Sections 0–4) was written **before opening any file in `targets/chemotaxis-bound/`**. Sources used in Phase 1:
  `targets/ROLES.md` and the survey TeX `data/src/P126/main.tex` (Kiselev–Nazarov–Ryzhik–Yao, "Chemotaxis and reactions in
  biology", arXiv:2004.06441). Scratch Monte Carlo code was kept outside the repository (evidence only, never used as proof).
- Phase 2 (Section 5) was written after reading `constructor_A.md`.

---

## 0. The setting, made precise from the survey

Equation and theorem numbers below are the survey's (computed from the TeX source: theorem-like environments share one counter
per section).

**Potential (4.11).** Let $r_1:=1/\sqrt2$, $g:=\theta(\chi_{B_1}-\chi_{B_{r_1}})$, $\gamma:=\chi\theta$, $H:=\chi(-\Delta)^{-1}g$,
with $(-\Delta)^{-1}$ normalized by the kernel $-\frac1{2\pi}\log|x|$ (so that $H=-\frac{\|g\|_1\chi}{2\pi}\log r=-\frac\gamma4\log r$ for
$r\ge1$). Then (4.11) reads
$$
H(r)=\begin{cases}\frac\gamma8(1-\log2), & 0\le r<r_1,\\ \frac\gamma4(\log r+1-r^2), & r_1\le r<1,\\ -\frac\gamma4\log r, & r\ge1,\end{cases}
\qquad
h(r):=H'(r)=\begin{cases}0, & r\le r_1,\\ -\frac{\gamma(r-r_1)(r+r_1)}{2r}, & r_1\le r\le1,\\ -\frac{\gamma}{4r}, & r\ge1.\end{cases}
$$
$H\in C^{1,1}(\mathbb R^2)$: $\nabla H(x)=h(|x|)\,x/|x|$ is globally Lipschitz and $|\nabla H|\le\gamma/4$ (attained at $r=1$);
$\Delta H=-\gamma$ a.e. on the annulus $r_1<|x|<1$ and $\Delta H=0$ elsewhere. The ground state $e^H$ is (5.2); it is integrable
iff $\gamma>8$, it is constant ($=(e/2)^{\gamma/8}$) on the "flat top" $B_{r_1}$, and $\int e^H\big/\big(\pi r_1^2 e^{H(0)}\big)=1+O(\gamma^{-1/2})$.

**Fokker–Planck flow** ((1.8), (4.1), (5.1)): $\partial_t\rho-\Delta\rho+\nabla\cdot(\rho\nabla H)=0$, $\rho(0)=\rho_0$. The drift
$\nabla H$ points to the origin; mass is conserved; $\rho\to e^H\int\rho_0/\int e^H$.

**What is known / asked.** Since $\Delta H\ge-\gamma$, Theorem 3.1 gives $\|\rho(t)\|_\infty\le C\max\{t^{-1},\gamma\}\|\rho_0\|_1$, i.e.
$\le C\gamma\|\rho_0\|_1$ for $t\ge1$. This factor $\gamma$ is the source of the $\log\gamma$ in $t_1=C(1+\log\sigma^{-1}+\log\gamma)$ of
Theorem 6.2. **Remark 6.3** observes that, the top of $e^H$ being flat ($\|e^H\|_1\sim\|e^H\|_\infty$), one "should have"
$\|f(\cdot,t)e^H\|_\infty\le C\|f_0e^H\|_1$, i.e.
$$\|\rho(t)\|_\infty\le C\|\rho_0\|_1\quad(t\ge1),\qquad C \text{ independent of }\gamma, \tag{R6.3}$$
and states "We can not show this".

**Nonlinear problem.** System (1.4) (`eq:original_system`):
$\partial_t\rho_1-\Delta\rho_1+\chi\nabla\cdot(\rho_1\nabla(-\Delta)^{-1}\rho_2)=-\epsilon\rho_1\rho_2$, $\partial_t\rho_2=-\epsilon\rho_1\rho_2$,
$\rho_2(\cdot,0)=\theta\eta$ with $\eta\in C_c^\infty$ radial, $\chi_{B_1}\le\eta\le1$, $\eta$ $L^1$-close to $\chi_{B_1}$;
$\rho_1(\cdot,0)\ge0$ smooth, "at distance $\sim L$" (1.5): $\int_{B_L}\rho_1(0)\ge M_0$, $\int_{B_1}\rho_1(0)\ll M_0$ (in Section 4 the survey
sets $M_0=\|\rho_1(\cdot,0)\|_1$, eq. (4.9)). **$\tau_C$** is the first time at which $\|\rho_2(t)\|_1$ has decreased by $\pi\theta/2$
($\tau_C=\infty$ if never). **Theorem 1.1**: for radial data, if $\chi\gamma/\epsilon\ge c>0$ and $M_0\epsilon/\gamma,\ \gamma,\ M_0/\theta\ge
B(c)$, then $\tau_C\lesssim L^2/\gamma+\log\gamma$.

**Precise statements I reconstruct.**

- **Claim 1 (general data).** For every $\gamma\ge10^8$ and every $T\in[1,10^{-4}\gamma^{1/2}]$ there is $\rho_0\ge0$,
  $\rho_0\in L^1\cap L^\infty$ (a normalized indicator of a small disc) with $\|\rho(T)\|_\infty\ge c_1\gamma^{1/2}T^{-1}\|\rho_0\|_1$.
  Claimed: $c_1=2.4\cdot10^{-4}$. **I prove $c_1=4.5\cdot10^{-4}$.**
- **Claim 1 (radial data).** Same range, radial $\rho_0$, $\|\rho(T)\|_\infty\ge c_2\gamma^{1/4}T^{-1/2}\|\rho_0\|_1$. **I prove
  $c_2=4.9\cdot10^{-3}$.**
- Consequently (take $T=1$, $\gamma\to\infty$) **(R6.3) is false**, already within the radial class used in Theorem 1.1.
- **Claim 2.** There is a nonempty set of parameters satisfying all hypotheses of Theorem 1.1, with $L^2/\gamma\ge\log\gamma$, and
  admissible radial data, for which $\tau_C\ge L^2/(82\gamma)$; there Theorem 1.1 gives $\tau_C\le C(L^2/\gamma+\log\gamma)\le2CL^2/\gamma$,
  so $\tau_C\asymp L^2/\gamma$.

---

## 1. Standard facts used (all classical)

**(F1) Probabilistic representation.** $b:=\nabla H$ is bounded and globally Lipschitz, so $dX_t=\nabla H(X_t)\,dt+\sqrt2\,dW_t$ has a
unique strong solution; it is a strong Markov (Feller) process; for $\rho_0\in L^1\cap L^\infty$, $\rho_0\ge0$, the solution of the
Fokker–Planck flow is $\rho(t,x)=\int\rho_0(y)\,p_t(y,x)\,dy$, where $p_t(y,\cdot)$ is the density of the law of $X_t$ under $X_0=y$
(uniqueness of bounded / probability-measure-valued solutions of the forward equation with bounded Lipschitz drift; e.g. by duality
with the backward equation $\partial_tu=\Delta u+b\cdot\nabla u$, which has classical solutions for $C_c^\infty$ data). Hence, for
every Borel $D$ with $0<|D|<\infty$,
$$\|\rho(T)\|_\infty\ \ge\ \frac1{|D|}\int_D\rho(T)\,dx=\frac1{|D|}\int\rho_0(y)\,\mathbb P_y(X_T\in D)\,dy. \tag{1.1}$$

**(F2) Lower semicontinuity.** For open $D$, $y\mapsto\mathbb P_y(X_T\in D)$ is lower semicontinuous ($X^{y_n}_T\to X^y_T$ in
probability by Lipschitz dependence on the initial point; Fatou along a.s. convergent subsequences, $1_D$ being l.s.c.).

**(F3) Polar coordinates.** If $X_0\ne0$ then a.s. $X_t\ne0$ for all $t$ (the drift is bounded, so by Girsanov the law of
$X|_{[0,t]}$ is equivalent to that of $X_0+\sqrt2W|_{[0,t]}$, and planar Brownian motion does not hit points). With $R=|X|$, $S=R^2$ and a continuous lift $\Theta$ of
$\arg X$, Itô's formula gives
$$dR=\Big(h(R)+\frac1R\Big)dt+\sqrt2\,d\beta,\qquad dS=\big(2Rh(R)+4\big)dt+2\sqrt2\,R\,d\beta,\qquad d\Theta=\frac{\sqrt2}{R}\,d\beta',$$
where $\beta=\int\frac{X}{|X|}\cdot dW$ and $\beta'=\int\frac{X^\perp}{|X|}\cdot dW$ are standard Brownian motions (Lévy). (For $\Theta$:
$\nabla\theta=x^\perp/|x|^2$, $\Delta\theta=0$, $\nabla\theta\cdot\nabla H=0$ because $\nabla H$ is radial.) For $R\ge1$:
$2Rh(R)=-\gamma/2$, so with $\nu:=\gamma/2-4$,
$$dS=-\nu\,dt+2\sqrt2\sqrt S\,d\beta\qquad(S\ge1). \tag{1.2}$$

**(F4) Brownian tail bounds** ($\beta$ standard, $s>0$, $x>0$, $\mu>0$):
(a) $\mathbb P(\sup_{[0,s]}|\beta|\ge x)\le 2e^{-x^2/(2s)}$; hence the maximal drawdown $\sup_{0\le g\le u\le s}(\beta_g-\beta_u)$ and
the maximal draw-up are $\le2\sup_{[0,s]}|\beta|$ and each exceeds $x$ with probability $\le2e^{-x^2/(8s)}$;
(b) $\mathbb P(\sup_{v\ge0}(\sqrt2\beta_v-\mu v)\ge x)=e^{-\mu x}$;
(c) $\mathbb P(N(0,1)\ge y)\le\frac12e^{-y^2/2}$, $y\ge0$.

---

## 2. Claim 1: failure of (R6.3), with rates

### 2.1 Mechanism (heuristic)

Start a unit mass far away, at $|y_0|=R_0\approx(\gamma T/2)^{1/2}$. Outside $B_1$ the drift $-\frac\gamma{4r}e_r$ is divergence-free
($\log r$ is harmonic), so $S=|X|^2$ decreases at the deterministic rate $\nu\approx\gamma/2$ with relatively small noise: the arrival
time at $\partial B_1$ is $\approx T$ with spread only $\approx2\sqrt2\,T/\sqrt\gamma$. Moreover, angular diffusion happens mostly at
large radius, so the angle at arrival has variance only $\frac8\gamma\log R_0$. After arrival the mass is pushed (in time
$O(\log\gamma/\gamma)$) to the edge of the flat top and then diffuses freely. During the arrival window of length
$\tau\sim T/\sqrt\gamma$ it is therefore contained in a box of side $\sim\sqrt\tau$, which forces density $\gtrsim1/\tau\sim\sqrt\gamma/T$.
For radial data the angular focusing is irrelevant, the box is a thin annulus of width $\sim\sqrt\tau$, and density
$\gtrsim\tau^{-1/2}\sim\gamma^{1/4}T^{-1/2}$.

### 2.2 Lemma A (arrival at the unit circle)

**Lemma A.** Let $\gamma\ge24$ (so $\nu\ge8$), $X_0=y$ with $|y|^2=s_0>1$, $\sigma:=\inf\{t\ge0:|X_t|\le1\}$. Then $\sigma<\infty$ a.s.,
$$\mathbb E\sigma=\frac{s_0-1}{\nu},\qquad \operatorname{Var}\sigma=\frac{4(s_0^2-1)}{\nu^2(\nu-4)},\qquad
\mathbb E(\Theta_\sigma-\Theta_0)^2=\mathbb E\!\int_0^\sigma\!\frac{2}{R_u^2}\,du=\frac4\gamma\log s_0 .$$

*Proof.* On $[0,\sigma)$, $S$ solves (1.2); its generator is $\mathcal A=-\nu\partial_s+4s\partial_s^2$.

*Step 1 (a priori bounds).* $d(S^p)=p\,(4(p-1)-\nu)S^{p-1}dt+2\sqrt2\,pS^{p-1/2}d\beta$, and $4(p-1)-\nu\le0$ for $p\le3$. Stopping
at $\tau_n=\inf\{t:S_t\ge n\}$ (bounded integrands, true martingales):
$\mathbb E S^p_{t\wedge\sigma\wedge\tau_n}\le s_0^p$ ($p=1,2,3$) and $\mathbb E S_{t\wedge\sigma\wedge\tau_n}+\nu\,\mathbb E(t\wedge\sigma\wedge\tau_n)=s_0$.
Hence $\mathbb P(\tau_n\le t\wedge\sigma)\le s_0/n\to0$, and letting $n\to\infty$ (Fatou, monotone convergence):
$\mathbb ES^p_{t\wedge\sigma}\le s_0^p$ for $p\le3$, $\nu\,\mathbb E\sigma\le s_0$; so $\sigma<\infty$ a.s.

*Step 2 (mean).* $N_t=\int_0^{t\wedge\sigma}2\sqrt2\sqrt S\,d\beta$ has $\mathbb E\langle N\rangle_t\le8ts_0$, so it is a martingale and
$\mathbb ES_{t\wedge\sigma}=s_0-\nu\mathbb E(t\wedge\sigma)$. As $t\to\infty$, $S_{t\wedge\sigma}\to S_\sigma=1$ a.s. and is uniformly
integrable ($\sup_t\mathbb ES^2_{t\wedge\sigma}\le s_0^2$). Thus $\mathbb E\sigma=(s_0-1)/\nu=:u(s_0)$.

*Step 3 (second moment).* $v(s):=\frac{(s-1)^2}{\nu(\nu-4)}+\frac{8(s-1)}{\nu^2(\nu-4)}$ satisfies $\mathcal Av=-2u$ (direct check:
$\mathcal Av=(8\alpha-2\nu\alpha)(s-1)+(8\alpha-\nu\beta_0)$ with $\alpha=\frac1{\nu(\nu-4)}$, $\beta_0=\frac{8}{\nu^2(\nu-4)}$). By Itô,
$v(S_{t\wedge\sigma})+2\int_0^{t\wedge\sigma}u(S_r)dr-v(s_0)$ is a martingale (the integrand $v'(S)2\sqrt2\sqrt S$ has square $\le C(S^3+S)$,
integrable by Step 1). Letting $t\to\infty$ ($v(S_{t\wedge\sigma})\to v(1)=0$, uniformly integrable since $|v(S)|\le CS^2$ and
$\mathbb ES^3_{t\wedge\sigma}\le s_0^3$): $2\,\mathbb E\int_0^\sigma u(S_r)dr=v(s_0)$. By the Markov property, on $\{r<\sigma\}$,
$\mathbb E[\sigma-r\mid\mathcal F_r]=u(S_r)$ (Step 2 for the restarted process), so by Fubini
$\mathbb E\int_0^\sigma u(S_r)dr=\mathbb E\int_0^\sigma(\sigma-r)dr=\frac12\mathbb E\sigma^2$. Hence $\mathbb E\sigma^2=v(s_0)$ and
$\operatorname{Var}\sigma=v(s_0)-u(s_0)^2=\frac{4(s_0-1)^2+8(s_0-1)}{\nu^2(\nu-4)}=\frac{4(s_0^2-1)}{\nu^2(\nu-4)}$.

*Step 4 (angle).* $w(s):=\frac4\gamma\log s$ satisfies $\mathcal Aw=-\frac4\gamma\frac{\nu+4}{s}=-\frac2s$ (as $\nu+4=\gamma/2$). The
martingale part of $w(S_{t\wedge\sigma})$ has bounded integrand ($S\ge1$); letting $t\to\infty$ ($|w(S)|\le\frac4\gamma S$, uniformly
integrable) gives $\mathbb E\int_0^\sigma\frac2{S_r}dr=w(s_0)$. Since $\Theta_{t\wedge\sigma}-\Theta_0=\int_0^{t\wedge\sigma}\frac{\sqrt2}{R}d\beta'$
and $\mathbb E\int_0^\sigma2R^{-2}\le2\mathbb E\sigma<\infty$, the Itô isometry gives $\mathbb E(\Theta_\sigma-\Theta_0)^2=w(s_0)$. $\square$

(Monte Carlo of (1.2) at $\gamma\in\{4\cdot10^2,10^4,10^6\}$ reproduces the three formulas to within sampling error — evidence only.)

### 2.3 Lemma B (after arrival)

**Lemma B.** Let $0<\rho_+\le0.29$, $0<\rho_-\le r_1-0.4$, $b>0$, and assume $\mu:=0.4267\,\gamma\rho_+-\sqrt2>0$; put $t_a:=0.6/\mu$.
Start at $|z|=1$. For every $s\ge t_a$:

1. $\mathbb P_z(R_s\ge r_1+\rho_+)\le 2e^{-1/(16s)}+\tfrac12e^{-0.0375\mu}+e^{-\mu\rho_+/2}$;
2. $\mathbb P_z(\min_{[0,s]}R\le r_1-\rho_-)\le2e^{-\rho_-^2/(16s)}$ (this bound holds for every $s>0$);
3. $\mathbb P_z(|\Theta_s-\Theta_0|\ge b,\ \min_{[0,s]}R>r_1-\rho_-)\le\dfrac{2s}{(r_1-\rho_-)^2b^2}$.

*Proof.* **Drift bounds.** For $r\in[r_1+\rho_+/2,1]$: $\frac{r+r_1}{2r}=\frac12+\frac{r_1}{2r}\ge\frac{1+r_1}2>0.8535$, $r-r_1\ge\rho_+/2$,
$1/r\le\sqrt2$, so $h(r)+1/r\le\sqrt2-0.4267\gamma\rho_+=-\mu$. For $r\in[1,2]$: $h(r)+1/r=(1-\gamma/4)/r\le\frac12-\frac\gamma8\le-\mu$
because $0.4267\rho_+\le1/8$. For $r<r_1$: $h(r)+1/r=1/r>0$.

**(1)** Let $E=\{R_s\ge r_1+\rho_+\}$. (i) If $R$ reaches $2$ before $s$, at the first such time $u_2$, with $g'$ the last time
before $u_2$ at which $R=1$: on $(g',u_2]$ the drift is $<0$, so $1\le\sqrt2(\beta_{u_2}-\beta_{g'})$; the draw-up of $\beta$ on
$[0,s]$ is $\ge1/\sqrt2$: probability $\le2e^{-1/(16s)}$ (F4a). (ii) Otherwise $R\le2$ on $[0,s]$. Let
$g=\sup\{u\le s:R_u\le r_1+\rho_+/2\}$. (ii-a) If the set is empty, the drift is $\le-\mu$ on $[0,s]$, so on $E$:
$\sqrt2\beta_s\ge\mu s+r_1+\rho_+-1\ge\mu s-0.2929>\mu s/2$ (as $\mu s\ge\mu t_a=0.6$); probability $\le\frac12e^{-\mu^2s/16}\le\frac12e^{-0.0375\mu}$
(F4c). (ii-b) Otherwise $R_g=r_1+\rho_+/2$ and $R>r_1+\rho_+/2$ on $(g,s]$, so on $E$:
$\rho_+/2\le R_s-R_g\le-\mu(s-g)+\sqrt2(\beta_s-\beta_g)$. With the time-reversed Brownian motion $W_v=\beta_s-\beta_{s-v}$ this gives
$\sup_{v\ge0}(\sqrt2W_v-\mu v)\ge\rho_+/2$: probability $\le e^{-\mu\rho_+/2}$ (F4b).

**(2)** If $R_{u^*}\le r_1-\rho_-$ at some first $u^*\le s$, let $g=\sup\{v\le u^*:R_v\ge r_1\}$ (exists, $R_0=1$; $R_g=r_1$). On
$(g,u^*]$ the drift $1/R$ is positive, so $R_{u^*}-r_1\ge\sqrt2(\beta_{u^*}-\beta_g)$, i.e. the drawdown of $\sqrt2\beta$ is
$\ge\rho_-$: probability $\le2e^{-\rho_-^2/(16s)}$ (F4a with $x=\rho_-/\sqrt2$).

**(3)** Let $\vartheta=\inf\{u:R_u\le r_1-\rho_-\}$. On $\{\vartheta>s\}$, $\Theta_s-\Theta_0=M_{s\wedge\vartheta}$ with
$M=\int\frac{\sqrt2}Rd\beta'$ and $\mathbb EM^2_{s\wedge\vartheta}=\mathbb E\int_0^{s\wedge\vartheta}2R^{-2}\le2s/(r_1-\rho_-)^2$; Chebyshev. $\square$

(A Monte Carlo at $\gamma=10^6$, $\tau=10^{-3}$, started on $|z|=1$, shows these three bounds are very conservative — evidence only.)

### 2.4 Assembly — general data

Fix $\gamma\ge10^8$, $T\in[1,10^{-4}\sqrt\gamma]$, and put
$$\tau:=\frac{12\,T}{\sqrt\gamma}\in\Big[\frac{12}{\sqrt\gamma},\,1.2\cdot10^{-3}\Big],\quad a:=\sqrt\tau,\quad b:=7\sqrt\tau,\quad
\rho_+:=\sqrt\tau,\quad\rho_-:=7\sqrt\tau,$$
$$m:=T-\tau/2,\qquad s_0=R_0^2:=1+\nu m,\qquad y_0:=(R_0,0),$$
$$D:=\{(r,\varphi):\ r_1-\rho_-<r<r_1+\rho_+,\ |\varphi|<a+b\}\ \ (\text{open polar box}).$$
Checks: $\sqrt\tau\le0.03465$, so $\rho_+\le0.29$, $\rho_-\le0.2425\le r_1-0.4$, $r_1-\rho_-\ge0.4646$, $a+b\le0.28<\pi$;
$\gamma\rho_+=\gamma\sqrt\tau\ge\sqrt{12}\,\gamma^{3/4}\ge3.46\cdot10^6$, so $\mu\ge0.4266\gamma\sqrt\tau$ and
$t_a=0.6/\mu\le1.41/(\gamma\sqrt\tau)\le0.1\tau$ (since $\gamma\tau^{3/2}\ge41.5\gamma^{1/4}\ge4150$).

*Arrival.* By Lemma A with $s_0<1+\nu T$, $T\ge1$, $\nu-4=\frac\gamma2(1-\frac{16}\gamma)$:
$\operatorname{Var}\sigma<\frac{4(T+1/\nu)^2}{\nu-4}\le8.000002\,\frac{T^2}{\gamma}$, hence
$$P_1:=\mathbb P(|\sigma-m|>0.4\tau)\le\frac{8.000002\,T^2/\gamma}{0.16\cdot144\,T^2/\gamma}<0.34723 .$$
Also $s_0<\gamma T/2$, so $P_2:=\mathbb P(|\Theta_\sigma|\ge a)\le\frac{4\log s_0}{\gamma\tau}<\frac{\log(\gamma T/2)}{3T\sqrt\gamma}\le\frac{\log(\gamma/2)}{3\sqrt\gamma}<5.91\cdot10^{-4}$
(both maps $T\mapsto T^{-1}\log(\gamma T/2)$ and $\gamma\mapsto\gamma^{-1/2}\log(\gamma/2)$ are decreasing on the relevant ranges).

*Good event.* $G:=\{|\sigma-m|\le0.4\tau,\ |\Theta_\sigma|<a\}\in\mathcal F_\sigma$, $\mathbb P(G)\ge1-P_1-P_2$. On $G$:
$T-\sigma\in[0.1\tau,0.9\tau]\subset[t_a,\tau]$ and $X_\sigma=e^{i\Theta_\sigma}$ with $|\Theta_\sigma|<a$.

*Post-arrival.* For $|z|=1$, $|\arg z|<a$, $s\in[0.1\tau,0.9\tau]$, the event
$\{r_1-\rho_-<R_s<r_1+\rho_+,\ |\Theta_s-\Theta_0|<b\}$ implies $X_s\in D$; by Lemma B its complement has probability at most
$$2e^{-49/(16\cdot0.9)}+\frac{2\cdot0.9}{0.21587\cdot49}+\Big(2e^{-1/(16\cdot0.9\cdot1.2\cdot10^{-3})}+\tfrac12e^{-0.0375\mu}+e^{-\mu\rho_+/2}\Big)
\le0.06657+0.17017+10^{-24},$$
using $\mu\ge1.47\cdot10^6$ and $\mu\rho_+/2\ge2.5\cdot10^4$.

*Strong Markov at $\sigma$:* $\mathbb P_{y_0}(X_T\in D)\ge\mathbb E\big[1_G\,\psi(T-\sigma,X_\sigma)\big]$ with $\psi(s,z)=\mathbb P_z(X_s\in D)$, so
$$\mathbb P_{y_0}(X_T\in D)\ \ge\ (1-0.34723-0.00060)(1-0.06657-0.17017)=:p_*\ \ge\ 0.4977 .$$
*Area:* $|D|=(a+b)\big[(r_1+\rho_+)^2-(r_1-\rho_-)^2\big]=8\sqrt\tau\cdot8\sqrt\tau\,(\sqrt2-6\sqrt\tau)\le64\sqrt2\,\tau\le1086.2\,T/\sqrt\gamma$.

*From a point to $L^1\cap L^\infty$ data.* By (F2) there is $\delta>0$ with $\mathbb P_y(X_T\in D)>p_*-7\cdot10^{-4}$ for
$|y-y_0|<\delta$. Take $\rho_0:=1_{B_\delta(y_0)}/|B_\delta|$. By (1.1):

> **Theorem 1 (general data).** For $\gamma\ge10^8$ and $1\le T\le10^{-4}\gamma^{1/2}$ there is $0\le\rho_0\in L^1\cap L^\infty$ with
> $$\|\rho(T)\|_\infty\ \ge\ \frac{0.4970}{1086.2}\,\frac{\sqrt\gamma}{T}\,\|\rho_0\|_1\ \ge\ 4.5\cdot10^{-4}\,\frac{\gamma^{1/2}}{T}\,\|\rho_0\|_1 .$$

(Also $f_0=\rho_0e^{-H}\in L^\infty\cap L^2(e^H)$, so this $\rho_0$ lies in the class used in Theorems 6.2/6.4.)

### 2.5 Radial data

Same parameters. Let $D_{\rm rad}:=\{r_1-\rho_-<|x|<r_1+\rho_+\}$; no angular condition is needed, so for every $y$ with $|y|=R_0$
(rotation invariance) $\mathbb P_y(X_T\in D_{\rm rad})\ge(1-P_1)(1-0.06657-10^{-24})\ge0.6093$. By (F2) and rotation invariance this
exceeds $0.6086$ for $||y|-R_0|<\delta$; take $\rho_0:=$ normalized indicator of $\{||y|-R_0|<\delta\}$ (radial). Since
$|D_{\rm rad}|=\pi\big[(r_1+\rho_+)^2-(r_1-\rho_-)^2\big]\le8\sqrt2\,\pi\sqrt\tau\le123.13\sqrt T\,\gamma^{-1/4}$:

> **Theorem 1′ (radial data).** For $\gamma\ge10^8$ and $1\le T\le10^{-4}\gamma^{1/2}$ there is a radial $0\le\rho_0\in L^1\cap L^\infty$
> with $\ \|\rho(T)\|_\infty\ \ge\ 4.9\cdot10^{-3}\,\gamma^{1/4}T^{-1/2}\,\|\rho_0\|_1 .$

> **Corollary.** (R6.3) fails: at $T=1$ the ratio is $\ge4.5\cdot10^{-4}\gamma^{1/2}$ (general data) and $\ge4.9\cdot10^{-3}\gamma^{1/4}$
> (radial data), both unbounded as $\gamma\to\infty$. Both are consistent with the upper bound $C\gamma$ of Theorem 3.1.

**Remarks.** (i) The bad initial datum is exactly of the Theorem 1.1 type: a ring/bump at distance $L=R_0\approx(\gamma T/2)^{1/2}$,
and the bad time $T\approx2L^2/\gamma$ is the transport time. (ii) The failure of (R6.3) does not by itself refute Theorem 1.1 or
Theorem 6.2 (which do not use (R6.3)). (iii) Heuristically the true order for general data may carry an extra $\log\gamma$; not
needed. (iv) Constants were not optimized; Chebyshev in $P_1$ is the main loss.

---

## 3. Claim 2: $\tau_C\gtrsim L^2/\gamma$ in a nonempty regime

**Proposition 2.** Consider (1.4) with radial data: $\rho_2(\cdot,0)=\theta\eta$, $\eta$ radial, smooth, $\chi_{B_1}\le\eta\le1$,
$\operatorname{supp}\eta\subset B_2$, $\omega:=\|\eta\|_1/\pi\ (\ge1)$; $\rho_1(\cdot,0)\ge0$ radial, smooth,
$\|\rho_1(\cdot,0)\|_1=M_0$, $\operatorname{supp}\rho_1(\cdot,0)\subset\{|x|\ge L/2\}$, $L\ge8$, $\gamma\ge1$. Put
$t_*:=L^2/(16(\omega+4)\gamma)$. Then for $0\le t\le t_*$:
$$\int_{B_2}\rho_1(x,t)\,dx\le2M_0e^{-\gamma/8},\qquad \|\rho_2(0)\|_1-\|\rho_2(t)\|_1\le2\epsilon\theta M_0\,t\,e^{-\gamma/8}.$$
Consequently, if $\epsilon M_0L^2<4\pi(\omega+4)\gamma e^{\gamma/8}$, then $\tau_C>t_*\ (\ge L^2/(82\gamma)$ when $\omega\le1.1)$.

*Proof.* Radial symmetry is preserved, so (Newton) $\nabla\Phi=\chi\nabla(-\Delta)^{-1}\rho_2(t)=-\frac{\chi m(|x|,t)}{2\pi|x|^2}x$ with
$0\le m(r,t)=\int_{B_r}\rho_2(t)\le\theta\|\eta\|_1$; hence $x\cdot\nabla\Phi\ge-\gamma\omega/2$. Let $\lambda=\gamma/L^2$,
$c=\gamma(\omega+4)$, $\varphi(x,t)=e^{-\lambda(|x|^2+ct)}$. Testing the $\rho_1$-equation against $\varphi$ (justified by a cutoff
$\zeta(x/n)$, $n\to\infty$, using $\rho_1\in C(L^1\cap H^m)$ from Theorem 3.3 and $\|\rho_1\nabla\Phi\|_1\le C\|\rho_1\|_1(\|\rho_2\|_1+\|\rho_2\|_\infty)$
from Lemma 3.2):
$$\frac{d}{dt}\int\rho_1\varphi=\int\rho_1\big(\partial_t\varphi+\Delta\varphi+\nabla\Phi\cdot\nabla\varphi\big)-\epsilon\int\rho_1\rho_2\varphi
\le\int\rho_1\,\lambda\big(-c+4\lambda|x|^2+\gamma\omega\big)\varphi ,$$
since $\Delta\varphi=(4\lambda^2|x|^2-4\lambda)\varphi$ and $\nabla\Phi\cdot\nabla\varphi=-2\lambda(x\cdot\nabla\Phi)\varphi\le\lambda\gamma\omega\varphi$.
For $|x|^2\le L^2$ the bracket is $\le0$; for $|x|^2>L^2$ ($\ge1/\lambda$) the integrand is $\le4\lambda^2|x|^2e^{-\lambda|x|^2}\le4\lambda^2L^2e^{-\gamma}$.
With $\|\rho_1(t)\|_1\le M_0$ and $\int\rho_1(0)\varphi(0)\le M_0e^{-\lambda L^2/4}$:
$\int\rho_1(t)\varphi(t)\le M_0e^{-\gamma/4}+4M_0\lambda^2L^2te^{-\gamma}$. On $B_2$, $\varphi(t)\ge e^{-\lambda(4+ct)}$, and for $t\le t_*$,
$4+ct\le L^2/16+L^2/16$; therefore
$\int_{B_2}\rho_1(t)\le M_0e^{-\gamma/8}+M_0\frac{\gamma}{4(\omega+4)}e^{-7\gamma/8}\le2M_0e^{-\gamma/8}$ (as $\frac\gamma{20}e^{-3\gamma/4}<1$).
Finally $0\le\rho_2(t)\le\theta\eta\le\theta1_{B_2}$, so $-\frac{d}{dt}\|\rho_2\|_1=\epsilon\int\rho_1\rho_2\le\epsilon\theta\int_{B_2}\rho_1\le2\epsilon\theta M_0e^{-\gamma/8}$.
Integrating up to $t_*$, the consumed mass is $\le\frac{\epsilon\theta M_0L^2e^{-\gamma/8}}{8(\omega+4)\gamma}<\frac{\pi\theta}2$ under the stated
condition. $\square$

**Nonempty regime.** Take $\theta=1$, $\chi=\gamma$, $\epsilon=1$, $M_0=B\gamma$, $\eta$ with $\operatorname{supp}\eta\subset B_{1.04}$
(so $\omega\le1.04^2<1.1$), and $\gamma\log\gamma\le L^2\le\frac{20\pi}{B}e^{\gamma/8}$ (nonempty once $\gamma\ge\gamma_1(B)$), $\rho_1(0)$ radial
smooth supported in $\{L/2\le|x|\le L\}$ with mass $M_0$. Then $\chi\gamma/\epsilon=\gamma^2\ge c$, $M_0\epsilon/\gamma=B$, $\gamma\ge B$,
$M_0/\theta=B\gamma\ge B$, (1.5) holds ($\int_{B_L}\rho_1(0)=M_0$, $\int_{B_1}\rho_1(0)=0$), and $\epsilon M_0L^2\le20\pi\gamma e^{\gamma/8}<4\pi(\omega+4)\gamma e^{\gamma/8}$
(strict because $\omega>1$: a smooth $\eta\ge\chi_{B_1}$ is positive on a neighbourhood of $\overline{B_1}$).
So $\tau_C\ge L^2/(82\gamma)$, while Theorem 1.1 gives $\tau_C\le C(L^2/\gamma+\log\gamma)\le2CL^2/\gamma$. Hence $\tau_C\asymp L^2/\gamma$:
**Claim 2 holds** (the "matching" relies on Theorem 1.1 as published; the lower bound itself is self-contained).

---

## 4. Phase-1 conclusion (written before reading any target file)

- Claim 1 (general): independently reconstructed, **true**, with constant $4.5\cdot10^{-4}$ on $\gamma\ge10^8$, $1\le T\le10^{-4}\sqrt\gamma$
  (this implies the claimed $2.4\cdot10^{-4}$).
- Claim 1 (radial): independently reconstructed, **true**, constant $4.9\cdot10^{-3}$, same range.
- (R6.3) is false (even radially).
- Claim 2: independently reconstructed, **true** (lower bound $L^2/(82\gamma)$ in an explicit nonempty sub-regime of Theorem 1.1).
- Inputs not proved here: standard SDE/Fokker–Planck facts (F1)–(F4); Theorem 1.1 itself (only for the word "matching").

---

## 5. Phase 2 — comparison with `constructor_A.md` and verdicts (level 1)

Written after Sections 0–4 were complete; Sections 0–4 were not changed after reading `constructor_A.md`. Per the task instructions
the verdict is recorded here (this is the only file I was allowed to write); it can be copied to `AUDIT.md` unchanged.

### 5.1 Claim 1 (A's Lemmas 1–5, Theorem A)

**Same mechanism.** A and I use the same mechanism:
- start at radius $\ell\approx(\gamma T/2)^{1/2}$;
- the hitting time of the unit circle has mean $\approx T$ and standard deviation $\approx2\sqrt2\,T/\sqrt\gamma$;
- the angle accumulated by that time has variance $\frac4\gamma\log r_0^2$;
- after arrival the particle is captured in an $O(\sqrt{T}\gamma^{-1/4})$-neighbourhood of the rim $|x|=r_1$, where its angular spread is
  $O(\sqrt T\gamma^{-1/4})$;
- so a set of area $\asymp T/\sqrt\gamma$ carries probability $\ge1/2$.

**Line-by-line check of A.**
- **Lemma 2** coincides with my Lemma A. A's bound (b) equals my exact variance $4(s_0^2-1)/(\nu^2(\nu-4))$ with $\nu=(\gamma-8)/2$.
  A's proof avoids my uniform-integrability step: it localizes, uses $Z_\tau\ge1$, then monotone convergence and an $L^2$-bounded
  martingale. I checked the Itô identities $d(Z^2)=(16-\gamma)Z\,dt+dM'$ and $d\log Z=-\frac\gamma2Z^{-1}dt+2\sqrt2R^{-1}dW$. Correct.
- **Lemma 3** (drawdown, via Lévy's $M-W\overset d=|W|$) is correct and sharper than my (F4a): exponent $x^2/(2u)$ instead of $x^2/(8u)$.
- **Lemma 4** (drawup of $\sqrt2W-\beta t$) is correct. The scale function is $e^{\beta v}$, and the level-crossing probability is
  $(e^{\beta\delta}-1)/(e^{\beta h}-1)$. The union bound over the levels $-j\delta$, $j<\lceil m/\delta\rceil$, followed by
  $\delta\to0$, gives $\beta m/(e^{\beta h}-1)$. I also checked the covering argument on $\{-I_u<K\delta\}$.
- **Lemma 5** is correct. I checked:
  - the drift bounds (F1), including $b-\sqrt2=-(r-r_1)[\frac1{rr_1}+\frac\gamma2(1+\frac{r_1}r)]$;
  - the three failure modes (G1)–(G3) via last-passage decompositions;
  - the angular bound by Doob's $L^2$ inequality, stopped at the exit below $r_1-w$.
- **Theorem A** is correct. I checked:
  - $\mathbb E_yT_1\in[T,T+\delta_m]$ and $\operatorname{Var}_yT_1\le\sigma_*^2$ uniformly on $D$;
  - Chebyshev on the window $\mathcal W$ (probability $\le1/4$) and on the angle (probability $\le1/8$);
  - capture by the strong Markov property at $T_1$, plus rotation invariance;
  - $t_*-T_1\in[u_0,u_1]$ on $E_1\cap E_2$;
  - $|A|=4r_1w\alpha$.
- **Arithmetic** (Step 0). I recomputed it from A's exact definitions (40-digit arithmetic, $\gamma\in\{10^8,10^{10},10^{12},10^{20}\}$,
  $T$ from $1$ to $10^{-4}\gamma^{1/2}$) and obtained:
  - $\Delta\sqrt\gamma/T=11.3137$, $w\le0.1771<r_1-\frac12$, $u_0/\Delta\le7\cdot10^{-5}$, $(\alpha_0+\alpha_1)/\alpha_2\le0.0063$;
  - total tail $\le9.1\cdot10^{-5}$;
  - general data: probability $\ge0.5078$, $|A|\sqrt\gamma/T\le1918.3$, hence a constant $\ge2.647\cdot10^{-4}\ (\ge2.4\cdot10^{-4})$;
  - radial data: probability $\ge0.7031$, $|A_{\rm rad}|\gamma^{1/4}T^{-1/2}\le157.38$, hence a constant $\ge4.467\cdot10^{-3}\
    (\ge4.4\cdot10^{-3})$.

  These agree with A's stated values.

**Differences (none affects validity).**
- **Time of the bound.** A obtains the bound at a deterministic time $t_*\in[T,T(1+12\gamma^{-1/2})]$, not at the prescribed $T$.
  Since $t_*\ge T$, A's bound also reads $\ge2.4\cdot10^{-4}\gamma^{1/2}/t_*$ at the time $t_*\ge1$, which is what the claim asserts.
  My Theorem 1 gives the bound at exactly $T$ (constant $4.5\cdot10^{-4}$).
- **Capture argument.** A uses a capture event that is uniform in time on $[u_0,u_1]$ (Lemmas 4–5). I use a fixed-time estimate after
  arrival, via $\psi(T-\sigma,X_\sigma)$.
- **Initial data.** A bounds all starting points of a small polar box uniformly. I use one point plus lower semicontinuity (F2).
- **Constants.** A's radial constant ($4.4\cdot10^{-3}$) and mine ($4.9\cdot10^{-3}$) are consistent with each other and with A's
  conjectured sharp value $0.0771$ (§8, numerical).

### 5.2 Claim 2 (A's Theorem B, Corollary B′)

**Different route, same conclusion.** A compares $\rho_1$ with the linear flow in the frozen potential $H_+=\gamma(-\Delta)^{-1}\eta$
and then uses an exact hitting-time bound for the squared Bessel process. I used a Gaussian Lyapunov weight together with Newton's
theorem.

**Checks of A's proof.**
- **Step 1** is correct: $\partial_r\Phi\ge H_+'$, by $\rho_2(t)\le\theta\eta$ and (4.2).
- **Step 2** is correct:
  - $\rho_1\le\hat\rho$ by positivity of the linear flow with source $\epsilon\rho_1\rho_2\ge0$;
  - mass comparison either by Prop. 4.2 (its hypotheses hold: $H_2=\Phi$ radial, $\partial_rH_2\ge\partial_rH_1$, equal data), or
    by 1D pathwise comparison with a time-dependent drift, which is Lipschitz on compact subsets of $(0,\infty)$; neither process
    hits $0$.
- **Step 3** is correct.
- **Step 4** is correct:
  - $f=q^{\nu-1}e^{-\lambda y/q}$ with $q=1+2\lambda(s-t)$ satisfies $\partial_tf+2yf_{yy}+(2-2\nu)f_y=0$ (verified);
  - optimizing over $\lambda$ gives $e^{-(\nu-1)\mathsf h(y_0/(2s(\nu-1)))}$;
  - the factor 2 comes from $\mathbb E_{y_\eta}T_0\le y_\eta/(2\nu-2)$ and Markov's inequality at $s'$.
- **(B3) arithmetic.** I rechecked: $u\ge3.125/0.3025=10.3306$, $\mathsf h(10.3306)=6.9955$, $0.3025\,\mathsf h=2.1161$. The map
  $n\mapsto n\,\mathsf h(c/n)$ is decreasing for $n<c$, since its derivative is $-\log(c/n)$. Also $25\pi=78.54$.
- **(B4)** is correct ($\mathsf h(u)\ge u/2$ for $u\ge6$).
- **Corollary B′.** The regime $\theta=\chi=\gamma^{1/2}$, $\epsilon=1$, $M_0=B\gamma$, $\max(303,\gamma\log\gamma)\le L^2<78e^{2.11\gamma}/B$,
  with data in $\{L/2\le|x|\le L\}$, satisfies every hypothesis of Theorem 1.1 and of (B3). So it gives
  $L^2/(100\gamma)<\tau_C\le C(L^2/\gamma+\log\gamma)$.

**Comparison with mine.** A's smallness condition ($\epsilon M_0L^2/\gamma<25\pi e^{2.11\gamma}$) is much weaker than mine
($\epsilon M_0L^2<4\pi(\omega+4)\gamma e^{\gamma/8}$). In both, the lower bound is self-contained, and Theorem 1.1 (as published)
is used only for the matching upper bound.

### 5.3 Side remarks on parts of A outside the two claims

- **Corollary A3.** Its last sentence holds only for $t_0\ge1$, which its first sentence assumes; as a free-standing statement it is
  false for $t_0<1$. Counterexample: Theorem 3.1 gives $\|P_t\|_{1\to\infty}\le K:=C\gamma$ for all $t\ge t_0:=1/\gamma$, while
  $\min\{10^{-4},2.4\cdot10^{-4}/K\}\gamma^{1/2}=2.4\cdot10^{-4}/(C\gamma^{1/2})>1/\gamma$ as soon as $\gamma^{1/2}>4167\,C$. For
  $t_0<1$ the correct conclusion is $K\ge2.4\cdot10^{-4}\gamma^{1/2}$. Wording fix: restrict to $t_0\ge1$ (or to a γ-free $K$ and
  $\gamma\ge\max\{10^8,(K/2.4\cdot10^{-4})^2\}$).
- **Proposition C.** I rechecked the constant: $\frac1\pi+\frac{512}{\pi e^2}+\frac{128}{\pi e}\approx37.4\le40$.
- **Not audited line by line here:** A4, E1, and §8. They are not part of the claims under review.

### 5.4 Verdicts (level 1)

| Claim | Verdict | Basis |
|---|---|---|
| (1) general data: (R6.3) false; ratio $\ge2.4\cdot10^{-4}\gamma^{1/2}/T$ for $\gamma\ge10^8$, $1\le T\le10^{-4}\gamma^{1/2}$ | **VALID** | independent proof (Theorem 1, constant $4.5\cdot10^{-4}$ at exactly $T$); A's proof checked, its constants recomputed ($\ge2.647\cdot10^{-4}$) |
| (1) radial data: ratio $\gtrsim\gamma^{1/4}T^{-1/2}$ | **VALID** | independent proof (Theorem 1′, $4.9\cdot10^{-3}$); A's $4.4\cdot10^{-3}$ rechecked ($\ge4.467\cdot10^{-3}$) |
| (2) radial: $\tau_C\gtrsim L^2/\gamma$ on a nonempty regime, matching $\tau_C\lesssim L^2/\gamma+\log\gamma$ | **VALID** | independent proof (Proposition 2, $\tau_C\ge L^2/(82\gamma)$); A's Theorem B / B′ checked ($\tau_C>L^2/(100\gamma)$); the matching upper bound is the published Theorem 1.1 |
