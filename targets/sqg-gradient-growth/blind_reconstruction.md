STATUS (2026-12-07 21:54 UTC, v1.0, complete): blind reconstruction, LEVEL 1, of claims S1–S4 of `blind_statements.md`.
Read: `targets/ROLES.md`, `blind_statements.md`, `NOTE.md` §§1–3 only, the P039 sources, and Drivas–Elgindi–Jeong arXiv:2305.09582
(v3 of 2 Dec 2026, downloaded to /tmp only). Not read: `NOTE.md` §4 and later, `constructor_A.md`, `code_A/`, any audit file.
Verdicts: S1 VALID · S2 VALID (claimed value confirmed; a larger value is proved) · S3 VALID · S4 VALID WITH FIXES.

# Blind reconstruction (level 1) — target sqg-gradient-growth

## Verdict table

| Claim | Verdict | Key idea of the independent proof |
|---|---|---|
| S1 | VALID | Amplitude rescaling turns large $M$ into viscosity $\varepsilon=1/M$; an $L^2$ stability estimate $\|\Theta^\varepsilon(S)-\Theta(S)\|_{L^2}\le\varepsilon SPe^{L}$ plus lower semicontinuity of the Lipschitz constant under $L^2$ convergence gives $\liminf_M G\ge\|\nabla\Theta(S)\|_\infty/\|\nabla\Theta_0\|_\infty$. DEJ Thm 3.10 + the BKM-type criterion give inviscid data with $\sup_{[0,T^*)}\|\nabla\Theta\|_\infty=\infty$, hence $G_{\mathbb T}(M)\to\infty$, with no rate. |
| S2 | VALID | At a maximum point of $\lvert\nabla\theta\rvert^2$: $\partial_t\lvert g\rvert^2\le 2\lvert S\rvert\lvert g\rvert^2-D(g)$; nonlinear lower bound $D(g)\ge\frac{4\pi}{57}\lvert g\rvert^3/m$ and strain bound $\lvert S\rvert\le\sqrt{\rho D/2}+\frac{4m}{\pi\rho}$ ($m=\frac12\mathrm{osc}\,\theta$). Proved threshold $m_*=\big(\frac{2\pi^{3/2}}{171\sqrt3}\big)^{2/3}\approx0.1122$; the claimed $m_0\approx0.0608<m_*$ is therefore correct, and its three constants are reproduced as valid (cruder) instances of the same two lemmas. |
| S3 | VALID | Explicit Fourier computation; the maximum of $\lvert\nabla\theta_0\rvert$ is attained exactly at the 4 points $(x_1,x_2)\in\{-\frac\pi6,-\frac{5\pi}6\}^2$; Danskin's theorem gives the right derivative $=\max$ over these points of $-\hat g^{T}\nabla u\,\hat g-\hat g\cdot\Lambda g/\lvert g\rvert$, which is $\frac M8-\frac43$ at the two "diagonal" points and $-\frac M8-\frac43$ at the other two. On $\mathbb R^2$: a cut-off that is constant on small discs around the maximum points keeps the maximum at a diagonal point; nonlocal errors are $O((M+1)/R)$. |
| S4 | VALID WITH FIXES | Same $L^2$ estimate; a large gradient of $\Theta(S)$ with Hessian $\le H$ forces an $L^2$ discrepancy $\ge\frac{\sqrt\pi}{64}\Gamma^3/H^2$ if the viscous gradient were small. Correct form: $G_{\mathbb T}(M)\ge K$ for $M\ge\frac{64}{\sqrt\pi}\,S_KP_Ke^{L_K}H_K^2/(K^3\|\nabla\Theta_0\|_\infty^3)$ (with $\|\Theta_0\|_\infty\le1$). **Fix:** the Type-I corollary needs a Type-I bound on the Hessian ($\|\nabla^2\Theta\|_\infty\lesssim(T^*-s)^{-2}$) in addition to the two-sided gradient bound; then $G_{\mathbb T}(M)\gtrsim M^{1/(2+c_2)}$, $c_2$ the upper Type-I constant. A two-sided bound on the gradient alone does not control $H_K$ and does not give a power rate by this route. |

(Section numbers below: §0 conventions and standing facts; §1–§4 the claims; §5 numerics; §6 flags.)

---

## §0. Conventions and standing facts

$\mathbb T^2=(\mathbb R/2\pi\mathbb Z)^2$; periodic functions are identified with $2\pi\mathbb Z^2$-periodic functions on $\mathbb R^2$; $\|\cdot\|$ is the
$L^2(\mathbb T^2)$ norm (area $4\pi^2$). $\Lambda$ has symbol $|k|$, $R_j$ has symbol $ik_j/|k|$ ($0$ at $k=0$), $u=R^\perp\theta=(-R_2\theta,R_1\theta)=\nabla^\perp\Lambda^{-1}\theta$,
$\nabla^\perp=(-\partial_2,\partial_1)$; on $\mathbb R^2$ the same symbols with $\xi\in\mathbb R^2$. (Other sign conventions are equivalent, `NOTE.md` §2.)
$z^\perp=(-z_2,z_1)$, $K(z)=z^\perp/|z|^3$. For a matrix, $|\cdot|$ is the operator norm. $(\nabla u)_{ij}=\partial_ju_i$, $S=\frac12(\nabla u+\nabla u^T)$; $\operatorname{tr}S=\operatorname{div}u=0$.

**(F1) Kernel formulas.** For $\theta\in C^2_b(\mathbb R^2)$ (bounded, with bounded derivatives up to order 2), $x\in\mathbb R^2$, $\rho>0$, put
$$\Lambda\theta(x)=\tfrac1{4\pi}\!\int\!\frac{2\theta(x)-\theta(x+z)-\theta(x-z)}{|z|^3}dz,\qquad
T_{ij}\theta(x)=\tfrac1{2\pi}\Big[\int_{|z|<\rho}\!K_i(z)\big(\partial_j\theta(x+z)-\partial_j\theta(x)\big)dz-\int_{|z|=\rho}\!K_i(z)\tfrac{z_j}{\rho}\theta(x+z)\,d\sigma-\int_{|z|>\rho}\!\partial_jK_i(z)\,\theta(x+z)\,dz\Big].$$
All integrals converge absolutely ($|K|=|z|^{-2}$, $|\nabla K|\le4|z|^{-3}$). $T_{ij}\theta$ does not depend on $\rho$ (divergence theorem on the annulus
$\rho<|z|<\rho'$, and $\int_{\rho<|z|<\rho'}K_i=0$ by oddness), and $T_{ij}1=0$ (let $\rho\to\infty$: the boundary term is $O(1/\rho)$). Hence $T_{ij}\theta=T_{ij}(\theta-c)$ for every constant $c$.

*Claim:* if $\theta$ is Schwartz on $\mathbb R^2$, or smooth and $2\pi$-periodic, then $\Lambda\theta$ is the Fourier multiplier $|\xi|$ applied to $\theta$, and
$T_{ij}\theta=\partial_ju_i$, $u=\nabla^\perp\Lambda^{-1}\theta$ (multiplier $m_{ij}(\xi)=-\xi_j\xi_i^\perp/|\xi|$, $m_{ij}(0)=0$).
*Proof.* For a plane wave $e_\xi(x)=e^{i\xi\cdot x}$, translation invariance gives $\Lambda e_\xi=\lambda(\xi)e_\xi$, $T_{ij}e_\xi=\mu_{ij}(\xi)e_\xi$, with $\lambda,\mu_{ij}$
continuous on $\mathbb R^2$ (dominated convergence). Directly, $\lambda(\xi)=\frac1{2\pi}\int\frac{1-\cos(\xi\cdot z)}{|z|^3}dz=|\xi|\cdot\frac1{2\pi}\int_{\mathbb R}(1-\cos s)\frac{2}{s^2}ds=|\xi|$.
For Schwartz $\theta$, the classical representation $R_jf(x)=\frac1{2\pi}\mathrm{p.v.}\!\int z_j|z|^{-3}f(x+z)dz$ (equivalent to `NOTE.md` §2) gives
$u(x)=\frac1{2\pi}\mathrm{p.v.}\!\int K(z)\theta(x+z)dz$; differentiating and integrating by parts outside $B_\rho$ gives $\partial_ju_i=T_{ij}\theta$; on the other
hand Fubini gives $T_{ij}\theta=\int\hat\theta(\xi)\mu_{ij}(\xi)e_\xi\,d\xi/(2\pi)^2$. Hence $\mu_{ij}=m_{ij}$ on $\xi\ne0$, and $\mu_{ij}(0)=T_{ij}1=0$. For smooth periodic
$\theta=\sum_k\hat\theta_ke_k$ the series converges in $C^2_b$ and $|T_{ij}f|\le C_\rho(\|\nabla^2f\|_\infty+\|f\|_\infty)$, $|\Lambda f|\le C(\|\nabla^2f\|_\infty+\|f\|_\infty)$, so both
operators act termwise. $\square$

**(F2) Maximum principle** (Córdoba–Córdoba 2004, given): for the critical equation on $\mathbb T^2$ or $\mathbb R^2$, $\max\theta(t)$ is non-increasing and
$\min\theta(t)$ non-decreasing; so $m(t):=\frac12\mathrm{osc}\,\theta(t)\le m(0)$, and with $c(t)=\frac12(\max\theta(t)+\min\theta(t))$, $|\theta(t)-c(t)|\le m(t)$.

**(F3) Danskin.** Let $X$ be compact, $F,\partial_tF\in C(X\times[0,T])$, $\varphi(t)=\max_XF(\cdot,t)$. Then for $t\in[0,T)$ the right derivative $\varphi'_+(t)$ exists and
equals $\max\{\partial_tF(x,t):x\in\arg\max F(\cdot,t)\}$. *Proof.* "$\ge$": $\varphi(t+h)\ge F(\bar x,t+h)$ for each maximiser $\bar x$. "$\le$": with $x_h$ a maximiser at $t+h$,
$\varphi(t+h)-\varphi(t)\le F(x_h,t+h)-F(x_h,t)=h\,\partial_tF(x_h,t+\tau h)$; along a sequence realising the $\limsup$, $x_h\to x^*\in\arg\max F(\cdot,t)$ (compactness,
continuity), and $\partial_tF$ is continuous. $\square$ A continuous function whose right derivative is $\le0$ everywhere is non-increasing.

**(F4) Regularity** (given). Critical SQG: unique global smooth solutions for smooth data on $\mathbb T^2$ (KNV) and Schwartz data on $\mathbb R^2$ (Choi);
we use $\theta\in C([0,T];H^r)\cap C^1([0,T];H^{r-1})$ for all $r$ and $T$. Inviscid SQG: local well-posedness in $H^r$, $r>2$, and the BKM-type criterion
(Constantin–Majda–Tabak 1994): the maximal $H^r$ solution on $[0,T^*)$ has $\int_0^{T^*}\|\nabla\Theta\|_\infty=\infty$ if $T^*<\infty$; since the criterion does not depend
on $r$, smooth data give a solution in $C([0,S];H^r)$ for all $r$ and all $S<T^*$. "$\Theta$ smooth on $[0,S]$" means $S<T^*$.

**(F5) Scaling** (checked). $\theta(x,t)=M\Theta(x,Mt)$ gives $\theta_t+u\cdot\nabla\theta+\Lambda\theta=M^2\big[\Theta_s+U\cdot\nabla\Theta+\frac1M\Lambda\Theta\big]$
($u=MU$, $\theta_t=M^2\Theta_s$, $\Lambda\theta=M\Lambda\Theta$). So $\theta$ solves the critical equation with $\theta_0=M\Theta_0$ iff $\Theta=\Theta^\varepsilon$ solves the
equation with viscosity $\varepsilon=1/M$ and $\Theta^\varepsilon(0)=\Theta_0$; and $\|\nabla\theta(t)\|_\infty/\|\nabla\theta_0\|_\infty=\|\nabla\Theta^\varepsilon(Mt)\|_\infty/\|\nabla\Theta_0\|_\infty$.
The inviscid equation is also invariant under $\Theta\mapsto c^{-1}\Theta(x,s/c)$, which preserves $\|\nabla\Theta(s)\|_\infty/\|\nabla\Theta_0\|_\infty$ at corresponding times.

**(F6) Pointwise gradient identity.** For a smooth solution of $\theta_t+u\cdot\nabla\theta+\kappa\Lambda\theta=0$ ($\kappa\ge0$), $g=\nabla\theta$ satisfies
$g_t+(u\cdot\nabla)g+(\nabla u)^Tg+\kappa\Lambda g=0$, hence
$$\tfrac12(\partial_t+u\cdot\nabla)|g|^2=-g^TSg-\kappa\,g\cdot\Lambda g,\qquad g\cdot\Lambda g=\tfrac12\Lambda|g|^2+\tfrac12D(g),\quad D(g)(x)=\tfrac1{2\pi}\int\frac{|g(x)-g(x+z)|^2}{|z|^3}dz .$$
(The second identity: the p.v. integrands differ by $\frac12|g(x)-g(x+z)|^2|z|^{-3}\ge0$, which is integrable.) At a maximum point of $|g|^2$, $\nabla|g|^2=0$ and
$\Lambda|g|^2\ge0$.

---

## §1. S1 — large $M$ by vanishing-viscosity transfer: VALID

**Lemma 1 ($L^2$ stability).** Let $\Theta$ be an inviscid solution smooth on $[0,S]$, $\varepsilon>0$, and $\Theta^\varepsilon$ the (global, smooth) solution of
$\Theta^\varepsilon_s+U^\varepsilon\cdot\nabla\Theta^\varepsilon+\varepsilon\Lambda\Theta^\varepsilon=0$, $\Theta^\varepsilon(0)=\Theta(0)$, on $\mathbb T^2$. Then for $0\le s\le S$
$$\|\Theta^\varepsilon(s)-\Theta(s)\|\le\varepsilon\int_0^s\|\nabla\Theta(\tau)\|\,e^{\int_\tau^s\|\nabla\Theta\|_\infty}\,d\tau\le\varepsilon\,S\,P\,e^{L},\qquad P=\max_{[0,S]}\|\nabla\Theta\|,\ L=\int_0^S\|\nabla\Theta\|_\infty .$$
*Proof.* $w=\Theta^\varepsilon-\Theta$, $W=R^\perp w$ satisfy $w_s+U^\varepsilon\cdot\nabla w+W\cdot\nabla\Theta+\varepsilon\Lambda w=-\varepsilon\Lambda\Theta$. Multiply by $w$ and integrate:
$\int(U^\varepsilon\cdot\nabla w)w=0$ ($\operatorname{div}U^\varepsilon=0$), $\int w\Lambda w=\|\Lambda^{1/2}w\|^2\ge0$, $|\int(W\cdot\nabla\Theta)w|\le\|\nabla\Theta\|_\infty\|W\|\|w\|\le\|\nabla\Theta\|_\infty\|w\|^2$
($R^\perp$ has symbol of modulus $\le1$), $|\int w\Lambda\Theta|\le\|\Lambda\Theta\|\|w\|=\|\nabla\Theta\|\|w\|$. So $\frac{d}{ds}\|w\|^2\le2\|\nabla\Theta\|_\infty\|w\|^2+2\varepsilon\|\nabla\Theta\|\|w\|$.
For $\eta>0$, $z=(\|w\|^2+\eta^2)^{1/2}$ satisfies $z'\le\|\nabla\Theta\|_\infty z+\varepsilon\|\nabla\Theta\|$; Gronwall and $\eta\to0$ give the claim ($w(0)=0$). $\square$

**Lemma 2 (lower semicontinuity).** If $f_n,f\in C^1(\mathbb T^2)$ and $f_n\to f$ in $L^2$, then $\|\nabla f\|_\infty\le\liminf_n\|\nabla f_n\|_\infty$.
*Proof.* For $C^1$ functions $\|\nabla f\|_\infty$ is the Lipschitz constant for the flat distance $d$ of $\mathbb T^2$. Take a subsequence with
$\|\nabla f_n\|_\infty\to\ell:=\liminf$ (if finite) and $f_n\to f$ a.e. Then $|f(x)-f(y)|\le\ell\,d(x,y)$ for a.e. $(x,y)$, hence for all $(x,y)$ by continuity. $\square$

**Theorem S1.** Let $\Theta_0\in C^\infty(\mathbb T^2)$ be non-constant with $\|\Theta_0\|_\infty\le1$, and let its inviscid solution be smooth on $[0,S]$. Then
$\lim_{M\to\infty}G_{\mathbb T}(M)\ \ge\ \|\nabla\Theta(S)\|_\infty/\|\nabla\Theta_0\|_\infty$.

*Proof.* For $M>0$ let $\theta^M$ be the critical solution with $\theta^M_0=M\Theta_0$; $\|\theta^M_0\|_\infty\le M$, so by (F5)
$G_{\mathbb T}(M)\ge\mathcal R(M\Theta_0)\ge\|\nabla\theta^M(S/M)\|_\infty/\|\nabla\theta^M_0\|_\infty=\|\nabla\Theta^{1/M}(S)\|_\infty/\|\nabla\Theta_0\|_\infty$.
By Lemma 1, $\Theta^{1/M}(S)\to\Theta(S)$ in $L^2$ (rate $O(1/M)$); by Lemma 2, $\liminf_M\|\nabla\Theta^{1/M}(S)\|_\infty\ge\|\nabla\Theta(S)\|_\infty$.
$G_{\mathbb T}$ is non-decreasing, so $\liminf=\lim$. $\square$

*The sense of the vanishing-viscosity limit.* For one fixed smooth datum and one fixed $S$ inside the inviscid lifespan: $\sup_{[0,S]}\|\Theta^{1/M}-\Theta\|\le SPe^L/M$.
(Convergence also holds in $C([0,S];H^k)$, $k\ge3$: for $y=\|w\|_{H^k}$, Leibniz, $H^{k-1}$ being an algebra and $H^k\subset W^{1,\infty}$ give
$y'\le C_k(A+y)y+\varepsilon A$ with $A=\max_{[0,S]}\|\Theta\|_{H^{k+1}}$, hence $y\le\varepsilon ASe^{C_k(A+1)S}$ on $[0,S]$ once this is $\le1$; this is not needed below.) It is not
uniform in the datum or in $S$, and in physical variables it concerns the short time interval $t\in[0,S/M]$ of the critical solution $\theta^M(x,t)=M\Theta^{1/M}(x,Mt)$.

**What Drivas–Elgindi–Jeong provide (checked in arXiv:2305.09582v3).** Main text, Theorem 3.10 (verbatim, $\alpha\ge\frac12$; the SQG case is $\alpha=\frac12$,
$\omega_t+u\cdot\nabla\omega=0$, $u=\nabla^\perp(-\Delta)^{-\alpha}\omega$ on $\mathbb T^2$): *"Assume that $\omega_0$ is odd in $y$ on $\mathbb T^2$, sufficiently close in $L^2$
to $\sin(y)$, and has two distinct level sets in $[-\pi,\pi]\times[0,\pi]$ with different values and enclosing areas sufficiently close to $2\pi^2$. Then, the unique
solution $\omega$ … either becomes singular in finite time or there exists a constant $c>0$ so that $\|\nabla\omega(t)\|_{L^1}\ge ct$ as $t\to\infty$."*
**Caveat (v3, 2 Dec 2026, appendix "Correction"):** Theorem 1.1 of the published version (stability of twisting under general non-autonomous perturbations)
is false as stated (explicit counterexample given); the authors state that the applications are unchanged, that the proof of Thm 3.10 goes through near
$\sin x\sin y$ in an odd–odd symmetric class, and they give a new proof near $\sin(x_2)$ ("There exist $\omega_0\in C^\infty(\mathbb T^2)$ arbitrarily close to
$\omega^*$ in $L^2$ such that the corresponding solution … either blows up in finite time, or … $\|\nabla\omega(t,\cdot)\|_{L^1(\mathbb T^2)}\ge c_0t$", with
$\|\omega_0\|_{L^\infty}\le2$ and extra symmetries; there $u=\nabla^\perp\psi$, $\psi=-(-\Delta)^{-1/2}\omega$, the opposite sign convention). What is used below, taken as
given per the task: **(DEJ\*)** *there is a non-constant $\omega_0\in C^\infty(\mathbb T^2)$ whose inviscid SQG solution either has finite maximal time $T^*$ of smooth
existence, or is global with $\|\nabla\omega(t)\|_{L^1}\ge ct$ for large $t$.* Sign conventions are immaterial ($\omega\mapsto-\omega$, `NOTE.md` §2).

**Corollary S1.** $G_{\mathbb T}(M)\to\infty$ as $M\to\infty$.
*Proof.* Let $\omega$ be as in (DEJ\*), $c=\|\omega_0\|_\infty$, $\Theta(x,s)=c^{-1}\omega(x,s/c)$ (F5): an inviscid solution with $\|\Theta_0\|_\infty=1$ and lifespan
$cT^*$. If $T^*<\infty$, BKM gives $\int_0^{T^*}\|\nabla\omega\|_\infty=\infty$, so $\sup_{[0,T^*)}\|\nabla\omega\|_\infty=\infty$. If $T^*=\infty$,
$\|\nabla\omega(t)\|_\infty\ge\|\nabla\omega(t)\|_{L^1}/(4\pi^2)\ge ct/(4\pi^2)\to\infty$. Either way, for every $K$ there is $S$ inside the lifespan of $\Theta$ with
$\|\nabla\Theta(S)\|_\infty\ge K\|\nabla\Theta_0\|_\infty$, and Theorem S1 gives $\lim G_{\mathbb T}\ge K$. $\square$

**Why no rate.** (DEJ\*) gives no upper bound on the time $S_K$ needed to reach ratio $K$, nor on $L_K,P_K,H_K$ (§4), nor even which alternative occurs. In
the global alternative it gives only $\|\nabla\Theta\|_\infty\gtrsim s$, so $L_K\gtrsim S_K^2$ at least, and nothing about $H_K$. So the quantitative transfer of §4
cannot be fed, and Theorem S1 is purely qualitative. The DEJ conclusion is an $L^1$ statement; the step to $L^\infty$ uses $|\mathbb T^2|<\infty$. Lemmas 1–2
and Theorem S1 have verbatim $\mathbb R^2$ analogues (Schwartz data, $L^2(\mathbb R^2)$), but DEJ provide no inviscid $\mathbb R^2$ datum with unbounded gradient, so
Corollary S1 is a $\mathbb T^2$ statement only ($G_{\mathbb R}(M)\to\infty$ is not obtained).

---

## §2. S2 — small $M$, no growth: VALID

Throughout, $\theta$ is smooth and bounded (periodic, or Schwartz), $g=\nabla\theta$, $m=\frac12\mathrm{osc}\,\theta>0$, $c$ the mid-range, $|\theta-c|\le m$.

**Lemma 3 (nonlinear lower bound).** If $g(x)\ne0$, then $D(g)(x)\ge\frac{4\pi}{57}\,|g(x)|^3/m$.

*Proof.* Let $e=g(x)/|g(x)|$, $f=e\cdot g=\partial_e\theta$, $A=f(x)=|g(x)|$. Since $|g(x)-g(y)|\ge|f(x)-f(y)|$, $D(g)(x)\ge\frac1{2\pi}\int(A-f(x+z))^2|z|^{-3}dz$.
For $s\in[0,1]$: $(A-B)^2\ge(2s-s^2)A^2-2sAB$ (the difference is $((1-s)A-B)^2$). Take $s=s(|z|)=(1-\ell/|z|)_+$, $\ell>0$. Then
$\frac1{2\pi}\int(2s-s^2)|z|^{-3}dz=\int_\ell^\infty(1-\ell^2r^{-2})r^{-2}dr=\frac2{3\ell}$. For the cross term, integrate by parts (the weight $s|z|^{-3}$ is Lipschitz,
vanishes on $|z|\le\ell$, decays like $|z|^{-3}$; constants integrate to $0$):
$\big|\int s|z|^{-3}\partial_e\theta(x+z)dz\big|=\big|\int\partial_e(s|z|^{-3})(\theta(x+z)-c)dz\big|\le m\int_0^{2\pi}|\cos\phi|d\phi\int_0^\infty|(sr^{-3})'|\,r\,dr
=4m\,\ell^{-2}\!\int_1^\infty|4-3t|t^{-4}dt=4m\ell^{-2}\big(\tfrac{11}{96}+\tfrac{27}{96}\big)=\tfrac{19m}{12\ell^2}.$
Hence $D(g)(x)\ge\frac23\frac{A^2}{\ell}-\frac1{2\pi}\cdot2A\cdot\frac{19m}{12\ell^2}=\frac{2A^2}{3\ell}-\frac{19Am}{12\pi\ell^2}$. With $\ell=\frac{19}{4\pi}\frac mA$ (the maximiser),
$D(g)(x)\ge\frac{(2A^2/3)^2}{4\cdot19Am/(12\pi)}=\frac{4\pi}{57}\frac{A^3}m$. $\square$

**Lemma 4 (strain bound).** For every $x$ and $\rho>0$: $|S(x)|\le\sqrt{\rho D(g)(x)/2}+\frac{4m}{\pi\rho}$. Hence $|S(x)|\le3(2\pi)^{-1/3}\big(D(g)(x)\,m\big)^{1/3}$.

*Proof.* $S$ is symmetric, so $|S|=\sup_{|v|=1}|v^TSv|=\sup_{|v|=1}|v^T\nabla u\,v|$. By (F1) with $\theta-c$ in place of $\theta$,
$$v^T\nabla u(x)v=\tfrac1{2\pi}\Big[\int_{|z|<\rho}(v\cdot K)\,v\cdot(g(x+z)-g(x))dz-\int_{|z|=\rho}(v\cdot K)\tfrac{v\cdot z}{\rho}(\theta(x+z)-c)d\sigma-\int_{|z|>\rho}(v\cdot\nabla)(v\cdot K)\,(\theta(x+z)-c)dz\Big].$$
Near part (Cauchy–Schwarz): $(v\cdot K)^2|z|^3=\sin^2\phi/|z|$, $\int_{|z|<\rho}\sin^2\phi\,|z|^{-1}dz=\pi\rho$, so it is $\le\frac1{2\pi}\sqrt{\pi\rho}\sqrt{2\pi D(g)(x)}=\sqrt{\rho D/2}$.
By rotation covariance ($K(Rz)=RK(z)$) take $v=e_1$: $v\cdot K=-z_2|z|^{-3}$, $(v\cdot\nabla)(v\cdot K)=3z_1z_2|z|^{-5}$. Boundary part $\le\frac m{2\pi}\int_0^{2\pi}\frac{|\sin\phi\cos\phi|}{\rho}d\phi=\frac m{\pi\rho}$;
far part $\le\frac m{2\pi}\int_0^{2\pi}|\sin\phi\cos\phi|d\phi\int_\rho^\infty3r^{-2}dr=\frac{3m}{\pi\rho}$. Minimising $a\sqrt\rho+b/\rho$ ($=3\cdot2^{-2/3}a^{2/3}b^{1/3}$) with
$a=\sqrt{D/2}$, $b=4m/\pi$ gives the second form. $\square$

**Proposition 5.** If $m\le m_*:=\big(\frac{2\pi^{3/2}}{171\sqrt3}\big)^{2/3}=0.11224\ldots$, then $|S(x)|\,|g(x)|^2\le\frac12D(g)(x)$ at every $x$.
*Proof.* If $g(x)=0$ trivial. Else with $A=|g(x)|$, $D=D(g)(x)$, by Lemma 4 it suffices that $3(2\pi)^{-1/3}m^{1/3}A^2\le\frac12D^{2/3}$, i.e.
$D\ge\frac{6\sqrt3}{\sqrt\pi}\sqrt m\,A^3$; by Lemma 3 this holds if $\frac{4\pi}{57m}\ge\frac{6\sqrt3}{\sqrt\pi}\sqrt m$, i.e. $m^{3/2}\le\frac{4\pi}{57}\cdot\frac{\sqrt\pi}{6\sqrt3}=\frac{2\pi^{3/2}}{171\sqrt3}$. $\square$

**Theorem S2.** On $\mathbb T^2$ (smooth data) and on $\mathbb R^2$ (Schwartz data): if $\frac12\mathrm{osc}\,\theta_0\le m_*\approx0.1122$, then $t\mapsto\|\nabla\theta(t)\|_\infty$ is
non-increasing on $[0,\infty)$. Hence $G_{\mathbb T}(M)=G_{\mathbb R}(M)=1$ for $0<M\le m_*$, and in particular for $0<M\le m_0\approx0.0608$ as claimed.

*Proof.* By (F2), $m(t)\le m(0)\le m_*$ for all $t$. Let $F=|g|^2$. At any maximiser $\bar x$ of $F(\cdot,t)$, (F6) with $\kappa=1$ gives
$\partial_tF(\bar x,t)=-2g^TSg-\Lambda|g|^2-D(g)\le2|S||g|^2-D(g)\le0$ (Proposition 5). On $\mathbb T^2$, (F3) with $X=\mathbb T^2$ shows that $\varphi(t)=\|g(t)\|_\infty^2$
has non-positive right derivative everywhere, hence is non-increasing. On $\mathbb R^2$: $g,\partial_tg\in C([0,T];C_0(\mathbb R^2))$ (F4 and Sobolev), so
$\{g(t)\}_{t\le T}$ is uniformly small outside a large ball; if $\varphi(t_0)>0$ all maximisers at times near $t_0$ lie in a fixed closed ball $X$, and (F3)
applies on $X$; if $\varphi(t_0)=0$ then $\theta\equiv0$ hereafter. If $\|\theta_0\|_\infty\le M\le m_*$ then $\frac12\mathrm{osc}\,\theta_0\le M$, so $\mathcal R(\theta_0)=1$. $\square$

**Check of the claimed value.** $m_0=(c_D/(8\alpha_1\sqrt{\alpha_2}))^{2/3}$ with $c_D=\frac{3(\ln2)^2}{14}$, $\alpha_1=\sqrt{2/3}$, $\alpha_2=\frac{5\ln2}\pi$ equals $0.06083$; since
$m_0<m_*$ the claim as stated is true. The structure is reproduced exactly: if $D\ge c_D|g|^3/m$ and $|S|\le\alpha_1\sqrt{\rho D}+\alpha_2m/\rho$ for all $\rho$, the choice
$\rho=4\alpha_2m|g|^2/D$ gives $|S||g|^2\le2\alpha_1\sqrt{\alpha_2m}|g|^3+D/4\le D/2$ as soon as $m^{3/2}\le c_D/(8\alpha_1\sqrt{\alpha_2})$. The three constants are valid,
non-optimised instances of Lemmas 3–4 (normalisation of $D$ as in (F6)): with the weight $s(r)=0$ on $[0,\ell]$, $(r-\ell)/\ell$ on $[\ell,2\ell]$, $1$ on $[2\ell,\infty)$, the cruder inequality
$(A-B)^2\ge A^2-2AB$ and $|\partial_e(s|z|^{-3})|\le|\nabla(s|z|^{-3})|$ one gets exactly $c_D=\frac18\frac{(\ln2)^2}{7/12}=\frac{3(\ln2)^2}{14}$; with the linear cut-off
$\chi=1$ on $[0,\rho]$, $2-r/\rho$ on $[\rho,2\rho]$ in the near/far split of Lemma 4 and the triangle inequality one gets exactly $\alpha_1=\frac1{\sqrt2}(\int\chi^2)^{1/2}=\sqrt{2/3}$
and $\alpha_2=\frac1{2\pi}\big(6(\ln2-\frac12)+3+4\ln2\big)=\frac{5\ln2}\pi$. (Optimising $\rho$ replaces $8$ by $3\sqrt6\approx7.35$.)

**Remark (a better constant, same method).** Averaging the sharp formula of (F1) over $\rho'$ with the probability weight $-\chi'(\rho'/\rho)/\rho$ gives the smooth split
$v^T\nabla u\,v=\frac1{2\pi}\big[\int\chi(\frac{|z|}\rho)(v\cdot K)\,v\cdot(g(x+z)-g(x))dz-\int\partial_v\big[(1-\chi(\frac{|z|}\rho))(v\cdot K)\big](\theta(x+z)-c)dz\big]$ for any
non-increasing Lipschitz $\chi$ with $\chi=1$ near $0$ and $\chi=0$ near $\infty$. With the linear cut-off above and *without* the triangle inequality
($\partial_v[(1-\chi)(v\cdot K)]=\cos\phi\sin\phi\,\big(3(1-\chi)r^{-3}+\chi'(r/\rho)\rho^{-1}r^{-2}\big)$ for $v=e_1$, and the two terms cancel partly) one gets
$|S|\le\sqrt{2/3}\sqrt{\rho D}+\alpha_2'm/\rho$ with $\alpha_2'=\frac1\pi\big(\int_1^2\frac{|2t-3|}{t^2}dt+\frac32\big)=\frac{2(1+\ln(8/9))}\pi\approx0.5616$, and with $c_D=\frac{4\pi}{57}$ and the
optimal $\rho$ the threshold becomes $\big(c_D/(3\sqrt6\,\alpha_1\sqrt{\alpha_2'})\big)^{2/3}\approx0.1340$. Theorem S2 therefore holds with $0.134$ in place of $0.112$
(not needed for the verdict).

---

## §3. S3 — explicit growth at $t=0^+$: VALID

$f(x)=\sin x+\frac14\cos2x=\frac14+s-\frac12s^2$ with $s=\sin x$, increasing in $s\in[-1,1]$: $\max f=\frac34$ ($x=\frac\pi2$), $\min f=-\frac54$ ($x=-\frac\pi2$). So
$\theta_0=\frac M2(f(x_1)-f(x_2))$ has $\max\theta_0=M=-\min\theta_0$, $\|\theta_0\|_\infty=M$, $\frac12\mathrm{osc}\,\theta_0=M$.

*Gradient and its maxima.* $f'(x)=\cos x(1-\sin x)$, $f'(x)^2=(1-s)^3(1+s)$, whose derivative in $s$ is $(1-s)^2(-2-4s)$: unique maximum on $[-1,1]$ at
$s=-\frac12$, value $\frac{27}{16}$. So $|\nabla\theta_0|^2=\frac{M^2}4(f'(x_1)^2+f'(x_2)^2)\le\frac{M^2}4\cdot\frac{27}8$, with equality **exactly at the four points
$(x_1,x_2)\in\{-\frac\pi6,-\frac{5\pi}6\}^2$** (mod $2\pi$), where $f'(-\frac\pi6)=\frac{3\sqrt3}4$, $f'(-\frac{5\pi}6)=-\frac{3\sqrt3}4$; $\|\nabla\theta_0\|_\infty=\frac{3\sqrt6}8M$.

*Nonlocal terms* ($\Lambda$ multiplies the mode $e^{ik\cdot x}$ by $|k|$). $\Lambda^{-1}\theta_0=\frac M2(F(x_1)-F(x_2))$, $F=\sin x+\frac18\cos2x$;
$u=\nabla^\perp\Lambda^{-1}\theta_0=\frac M2(F'(x_2),F'(x_1))$, so $\partial_1u_1=\partial_2u_2=0$, $\partial_2u_1=\frac M2F''(x_2)$, $\partial_1u_2=\frac M2F''(x_1)$,
$F''=-\sin x-\frac12\cos2x$. $\Lambda g=\frac M2((\Lambda f)'(x_1),-(\Lambda f)'(x_2))$, $(\Lambda f)'=\cos x-\sin2x$. At $\sin x=-\frac12$: $F''=\frac14$,
$f'(\Lambda f)'=\cos^2x\,(1-\sin x)(1-2\sin x)=\frac34\cdot\frac32\cdot2=\frac94$.

*Rates at the maximisers* (by (F6) with $\kappa=1$ and $\nabla|g|^2=0$ there): $\frac{\partial_t|g|^2}{2|g|^2}=-\frac{g^T\nabla u\,g}{|g|^2}-\frac{g\cdot\Lambda g}{|g|^2}$, with
$g^T\nabla u\,g=g_1g_2\frac M2(F''(x_1)+F''(x_2))=\frac M4g_1g_2$ and $g\cdot\Lambda g=\frac{M^2}4\cdot\frac92$, $|g|^2=\frac{M^2}4\cdot\frac{27}8$. So
$-\frac{g\cdot\Lambda g}{|g|^2}=-\frac43$, and $-\frac{g^T\nabla ug}{|g|^2}=-\frac M4\frac{g_1g_2}{|g|^2}=+\frac M8$ at the **diagonal** maximisers $(-\frac\pi6,-\frac\pi6)$,
$(-\frac{5\pi}6,-\frac{5\pi}6)$ (where $g\parallel(1,-1)$), and $-\frac M8$ at the two off-diagonal ones (where $g\parallel(1,1)$).

**Theorem S3 ($\mathbb T^2$).** $\frac{d}{dt}\Big|_{t=0^+}\log\|\nabla\theta(t)\|_\infty=\frac M8-\frac43$ exactly. Hence $G_{\mathbb T}(M)>1$ for $M>\frac{32}3$.
*Proof.* (F3) with $X=\mathbb T^2$, $F=|\nabla\theta|^2$ ($F,\partial_tF$ continuous on $\mathbb T^2\times[0,T]$ by F4): $\varphi'_+(0)=\max$ over the four maximisers of
$\partial_tF=2|g|^2(\pm\frac M8-\frac43)$, i.e. $2\varphi(0)(\frac M8-\frac43)$; and $(\log\sqrt\varphi)'_+=\varphi'_+/(2\varphi)$. If $M>\frac{32}3$, $\|\nabla\theta(t)\|_\infty>\|\nabla\theta_0\|_\infty$ for small
$t>0$, so $G_{\mathbb T}(M)\ge\mathcal R(\theta_0)>1$. $\square$

**Theorem S3 ($\mathbb R^2$).** $G_{\mathbb R}(M)>1$ for every $M>\frac{32}3$.
*Proof.* A naive cut-off $\theta_0\eta(x/R)$ is not enough as it stands: in the transition region the term $\theta_0\nabla\eta$ can push $|\nabla(\theta_0\eta)|$ slightly
above $\|\nabla\theta_0\|_\infty=:\gamma$, moving the maximum to a point where the rate is not controlled. Use instead an **adapted cut-off**. Let $Q$ be the set of
maximisers of $|\nabla\theta_0|$ in $\mathbb R^2$ (a lattice translate family; distinct points are $\ge\frac{2\pi}3$ apart), fix $r_0=\frac\pi8$, a bump $\beta\in C_c^\infty(B_{2r_0})$
with $\beta=1$ on $B_{r_0}$, $\Psi(x)=x-\sum_{q\in Q}\beta(x-q)(x-q)$ (smooth, $|\nabla\Psi|\le C$, $|\Psi(x)-x|\le2r_0$, $\Psi\equiv q$ on $B(q,r_0)$), and
$\eta_R=\eta_1(\Psi/R)$ with $\eta_1\in C_c^\infty(B_3)$ radial, $0\le\eta_1\le1$, $\eta_1=1$ on $B_2$. Then $\theta_0^R=\eta_R\theta_0\in C_c^\infty$, $\|\theta_0^R\|_\infty\le M$,
$\eta_R$ is constant on each $B(q,r_0)$, $|\nabla\eta_R|\le C/R$, and $\eta_R=1$ on $B(0,R)$. On $B(q,r_0)$: $|\nabla\theta_0^R|=\eta_R(q)|\nabla\theta_0|\le\gamma$. Off
$\bigcup_qB(q,r_0)$: $|\nabla\theta_0|\le\gamma-\delta_1$ for some $\delta_1>0$ (periodicity, continuity, isolated maxima), so $|\nabla\theta_0^R|\le\gamma-\delta_1+CM/R<\gamma$ for
$R$ large. Hence $\|\nabla\theta_0^R\|_\infty=\gamma$, attained at every $q\in Q\cap B(0,R-r_0)$, in particular at the diagonal point $\bar x=(-\frac\pi6,-\frac\pi6)$.
Let $h=\theta_0^R-\theta_0$ ($=0$ on $B(\bar x,R/2)$ for $R\ge4$). By (F1) (linearity; Schwartz identity for $\theta_0^R$, periodic identity for $\theta_0$), with $\rho<R/2$:
$|\nabla u^R(\bar x)-\nabla u(\bar x)|\le\max_{ij}|T_{ij}h(\bar x)|\le\frac1{2\pi}\int_{|z|>R/2}4|z|^{-3}\cdot2M\,dz=\frac{16M}R$ (entrywise), and
$|\Lambda\nabla h(\bar x)|=\big|\frac1{2\pi}\int_{|z|>R/2}\nabla h(\bar x+z)|z|^{-3}dz\big|\le\frac{2\gamma\cdot2}{R}$. So for the $\mathbb R^2$ solution $\theta^R$ (F4), with
$F^R=|\nabla\theta^R|^2$: $\nabla F^R(\bar x,0)=0$ and $\frac{\partial_tF^R(\bar x,0)}{2\gamma^2}=\frac M8-\frac43+O\big(\frac{M+1}R\big)>0$ for $R$ large. Since
$\|\nabla\theta^R(t)\|_\infty^2\ge F^R(\bar x,t)$ and $F^R(\bar x,0)=\gamma^2=\|\nabla\theta^R_0\|_\infty^2$, we get $\|\nabla\theta^R(t)\|_\infty>\|\nabla\theta^R_0\|_\infty$ for small $t>0$. $\square$
(For the cut-off datum the right derivative is $\ge\frac M8-\frac43-O(\frac{M+1}R)$; the exact value $\frac M8-\frac43$ is a $\mathbb T^2$ statement.)

*Normalisation remark.* The value $\frac M8-\frac43$ refers to period $2\pi$ and $\Lambda$ with symbol $|k|$, $k\in\mathbb Z^2$. For period $2\pi/\lambda$ the datum
$\theta_0(\lambda x)$ has right derivative $\lambda(\frac M8-\frac43)$ (scaling $\theta(\lambda x,\lambda t)$), so the threshold $M>\frac{32}3$ is period-independent. At $M=\frac{32}3$
the first-order rate vanishes and the numerics (§5) show a slightly negative second-order term; S3 says nothing at $M=\frac{32}3$.

---

## §4. S4 — explicit transfer; conditional rates: VALID WITH FIXES

**Lemma T (quantitative transfer).** Let $\Theta$ be inviscid and smooth on $[0,S]$ on $\mathbb T^2$, $\|\Theta_0\|_\infty\le1$, $G_0=\|\nabla\Theta_0\|_\infty>0$,
$\Gamma=\|\nabla\Theta(S)\|_\infty$, $H=\|\nabla^2\Theta(S)\|_\infty$ (sup of the operator norm), $P,L$ as in Lemma 1. Let $0<\lambda<1$. Then
$$M\ \ge\ M_\lambda:=\frac{64}{\sqrt\pi}\,\frac{S\,P\,e^{L}H^2}{(1-\lambda)^3\Gamma^3}\quad\Longrightarrow\quad G_{\mathbb T}(M)\ \ge\ \mathcal R(M\Theta_0)\ \ge\ \lambda\,\Gamma/G_0 .$$
*Proof.* Let $\varepsilon=1/M$, $w=\Theta^\varepsilon(S)-\Theta(S)$, and suppose $\|\nabla\Theta^\varepsilon(S)\|_\infty<\lambda\Gamma$. Pick $x^*$ with $|\nabla\Theta(S,x^*)|=\Gamma$, $e$ its
direction, and $\delta=r=(1-\lambda)\Gamma/(4H)$. For $y\in B(x^*,\delta)$ and $0\le\tau\le r$, $\partial_e\Theta(S,y+\tau e)\ge\Gamma-H(\delta+r)$, so
$\Theta(S,y+re)-\Theta(S,y)\ge r(\Gamma-H(\delta+r))$, while $\Theta^\varepsilon(S,y+re)-\Theta^\varepsilon(S,y)<r\lambda\Gamma$. Hence
$w(y)-w(y+re)>r\big((1-\lambda)\Gamma-H(\delta+r)\big)=\frac{(1-\lambda)^2\Gamma^2}{8H}$ on $B(x^*,\delta)$, and
$\frac{\pi(1-\lambda)^6\Gamma^6}{1024H^4}<\int_{B(x^*,\delta)}|w(y)-w(y+re)|^2dy\le2\int_{B(x^*,\delta)}|w|^2+2\int_{B(x^*+re,\delta)}|w|^2\le4\|w\|^2$
(the discs embed in $\mathbb T^2$: $\partial_e\Theta(S)$ has mean $0$, so it is $\le0$ at some $p$ with $|p-x^*|\le\pi\sqrt2$, whence $H\ge\Gamma/(\pi\sqrt2)$ and
$\delta<\pi$). So $\|w\|>\frac{\sqrt\pi}{64}\frac{(1-\lambda)^3\Gamma^3}{H^2}$, contradicting Lemma 1 when $M\ge M_\lambda$. Thus $\|\nabla\Theta^\varepsilon(S)\|_\infty\ge\lambda\Gamma$, and (F5)
gives $\mathcal R(M\Theta_0)\ge\lambda\Gamma/G_0$; $\|M\Theta_0\|_\infty\le M$. $\square$

**Corrected form of S4 (transfer).** With $\Gamma\ge2KG_0$ and $\lambda=\frac12$:
$$G_{\mathbb T}(M)\ge K\qquad\text{for all}\qquad M\ \ge\ \frac{64}{\sqrt\pi}\cdot\frac{S_K\,P_K\,e^{L_K}\,H_K^2}{K^3\,\|\nabla\Theta_0\|_\infty^3}\qquad(\|\Theta_0\|_\infty\le1).$$
This is the claimed statement with $C=64/\sqrt\pi\approx36.1$ and the normalisation factor made explicit: it is $\|\nabla\Theta_0\|_\infty^{-3}$ (dimensionally forced:
$\varepsilon$ has the units of $\Theta$). On $\mathbb T^2$ one cannot normalise $\|\Theta_0\|_\infty\le1$ and $\|\nabla\Theta_0\|_\infty=1$ simultaneously by scaling, so this factor must
be kept. (Lemma T with $\lambda\uparrow1$ also re-proves Theorem S1, without Lemma 2.)

**Corollary T (conditional rate).** Hypothesis (TI): an inviscid solution, smooth on $[0,T^*)$, $T^*<\infty$, with $\|\Theta_0\|_\infty\le1$ and, for $s\in[s_0,T^*)$,
$$\frac{c_1}{T^*-s}\le\|\nabla\Theta(s)\|_\infty\le\frac{c_2}{T^*-s},\qquad\|\nabla^2\Theta(s)\|_\infty\le\frac{c_3}{(T^*-s)^2}.$$
Then there are $C_*,M_*$ with $G_{\mathbb T}(M)\ge(M/C_*)^{1/(2+c_2)}$ for $M\ge M_*$; if moreover $\sup_s\|\nabla\Theta(s)\|<\infty$, the exponent is $1/(1+c_2)$.
*Proof.* For $K\ge K_0$ put $S_K=T^*-\frac{c_1}{2KG_0}\ (\ge s_0)$; then $\|\nabla\Theta(S_K)\|_\infty\ge2KG_0$,
$e^{L_K}\le e^{L(s_0)}\big(\frac{2KG_0(T^*-s_0)}{c_1}\big)^{c_2}$, $P_K\le2\pi\max\big(\max_{[0,s_0]}\|\nabla\Theta\|_\infty,\frac{2c_2KG_0}{c_1}\big)$ (as $\|\cdot\|\le2\pi\|\cdot\|_\infty$),
$H_K\le c_3(2KG_0/c_1)^2$, $S_K\le T^*$. So the threshold is $\le C_*K^{1+c_2+4-3}=C_*K^{2+c_2}$ (resp. $C_*K^{1+c_2}$ if $P_K$ is bounded). Given $M\ge C_*K_0^{2+c_2}$ apply this with
$K=(M/C_*)^{1/(2+c_2)}$. $\square$
The exponent $a=1/(2+c_2)$ is not universal: $c_2$ is scale-invariant (unchanged by $\Theta\mapsto c^{-1}\Theta(x,s/c)$ and $\Theta(\lambda x,\lambda s)$), so it is a genuine
parameter of the hypothetical blow-up.

**What fails as written.** (i) The normalisation: the threshold needs the factor $\|\nabla\Theta_0\|_\infty^{-3}$ (harmless once stated). (ii) "Two-sided Type-I"
must include the **Hessian**: the two-sided gradient bound controls $S_K$, $L_K$ (polynomially, through the upper bound) and $P_K$, but not $H_K=\|\nabla^2\Theta(S_K)\|_\infty$,
and Lemma T genuinely needs a lower bound on the size of the region where $|\nabla\Theta(S_K)|$ is large: a steep but very thin layer is invisible in $L^2$.
Without a polynomial bound on $H_K$ in $K$ the route gives no power rate (only whatever general a priori bounds on $\|\nabla^2\Theta\|_\infty$ in terms of $L_K$ give;
the standard BKM-type bounds are double-exponential in $L_K$, which would give at best a power of $\log M$ — not claimed here). (iii) Inviscid Type-I blow-up on
$\mathbb T^2$ is hypothetical; the corollary is conditional.

---

## §5. Numerics (evidence only; code in `code_blind/`, single-threaded numpy/sympy/mpmath, runs in < 1 min in total)

- `constants.py` (exact, sympy; angular integrals by mpmath): $I_1=\frac23$, $I_2=\frac{19}{48}$, $c_D=\frac{4\pi}{57}$; $\int_0^{2\pi}|\cos|=4$, $\int_0^{2\pi}|\sin\cos|=2$, $\int_0^{2\pi}\sin^2=\pi$;
  $m_*=0.112235964916$; claimed $m_0=0.0608393629943$; the claimed $c_D=\frac{3(\ln2)^2}{14}$, $\alpha_1=\frac{\sqrt6}3$, $\alpha_2=\frac{5\ln2}\pi$ are reproduced *exactly* by the cruder
  variants described in §2; the linear cut-off with cancellation gives $\alpha_2'=\frac{2(1+\ln(8/9))}\pi=0.5616$ and threshold $0.13396$ (Remark in §2);
  $\Lambda$-kernel normalisation $\frac1{2\pi}\int\frac{1-\cos z_1}{|z|^3}dz=1$.
- `s3_rate.py` (S3): at $N=96$ (grid contains $-\frac\pi6,-\frac{5\pi}6$) the maximisers of $|\nabla\theta_0|$ are exactly the four predicted points, $\|\theta_0\|_\infty=M$,
  $\|\nabla\theta_0\|_\infty=\frac{3\sqrt6}8M$, and the instantaneous rates are $\frac M8-\frac43$ (diagonal) and $-\frac M8-\frac43$ (off-diagonal) to 12 digits for
  $M=1,8,\frac{32}3,16$. RK4 runs (sup over a $384^2$ spectrally refined grid), Richardson-extrapolated slopes of $\log\|\nabla\theta\|_\infty$ at $0^+$:
  $M=8$: $-0.333345$ (pred. $-0.333333$); $M=10$: $-0.083353$ ($-0.083333$); $M=\frac{32}3$: $-0.000023$ ($0$); $M=11.5$: $+0.104139$ ($+0.104167$); $M=16$: $+0.666607$ ($+0.666667$).
- `s2_lemmas.py` (Lemmas 3–4, Prop. 5) on 300 random trigonometric polynomials ($64^2$, exact products) and 23 structured shapes (tanh fronts, products, bumps;
  $256^2$): smallest observed $D(g)m/|g|^3=0.609$ (proved bound $0.2205$); largest observed $|S|/(3(2\pi)^{-1/3}(Dm)^{1/3})=0.545$ (proved bound $1$); smallest
  observed critical half-oscillation for the pointwise condition $|S||g|^2\le\frac D2$ at *all* points $1.11$, and at the maximiser of $|g|$ only $2.28$ (proved $0.112$).
  So the lemmas hold with room to spare, and the method itself (pointwise at all points) cannot certify more than about $1.1$.
- `s2_run.py`: critical SQG from random data ($64^2$, $t\le2$) with $\frac12\mathrm{osc}\,\theta_0=0.11,1,4$: $\sup|\nabla\theta|$ decreased between all consecutive records
  in all 12 runs (random data are not designed to grow; this says nothing about $G$ for $M>m_*$).
- `s1_transfer.py` (S1/S4 mechanism), $\Theta_0=\frac12(f(x_1)-f(x_2))$, $128^2$, $s\le2$: inviscid ratio $\|\nabla\Theta(2)\|_\infty/\|\nabla\Theta_0\|_\infty=1.2252$; the viscous ratios at
  $s=2$ are $0.9101$ ($M=10$), $1.1883$ ($M=100$), $1.2215$ ($M=1000$), increasing to the inviscid value; $\max_s\|w(s)\|/(\text{Lemma 1 bound})=0.974$–$0.977<1$ (the bound is
  nearly sharp at small $s$, where $w\approx-\varepsilon s\Lambda\Theta_0$).

## §6. Flags and comparison

- S1: correct; DEJ's Thm 3.10 is used through its v3 re-proof (published Thm 1.1 false as stated; see §1). No rate; $\mathbb T^2$ only.
- S2: correct; the claimed $m_0\approx0.0608$ is valid; this reconstruction proves $m_*\approx0.1122$.
- S3: correct on $\mathbb T^2$ exactly; on $\mathbb R^2$ the conclusion $G_{\mathbb R}(M)>1$ for $M>32/3$ holds, but with a naive radial cut-off the maximum location is not
  controlled; use the adapted cut-off of §3. The exact identity $\frac M8-\frac43$ is not claimed for the cut-off datum.
- S4: correct after the fixes of §4 (explicit constant $64/\sqrt\pi$, factor $\|\nabla\Theta_0\|_\infty^{-3}$, Hessian part of the Type-I hypothesis).
- Comparison with the constructor's written proof: not performed (that file is forbidden at this stage).
