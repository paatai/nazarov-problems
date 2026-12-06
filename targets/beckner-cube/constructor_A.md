# Constructor A — beckner-cube (P117-Q1)

Statement attacked: Q1-cube and Q1-2pt of `NOTE.md` §2, for **all** p ∈ (1,2).
Mechanism: a Barthe–Maurey-type stochastic argument applied *directly to M* (not to the dual Bellman function U), with the
process $(x+B_t,\ \sqrt{(y+\beta B_t)^2+t})$; the hypotheses reduce to the Gaussian matrix condition, $M_y\le0$, and convexity of
$\tau\mapsto M(x,\sqrt\tau)$, which for $M_p$ is a Turán inequality for Hermite functions.

## 0. Results (tags)
- **Theorem 1** [proved, audit pending]. For every $p\in(1,2)$ the Ivanisvili–Volberg function $M_p$ satisfies the cube two-point
  inequality (P117 (8)) for all $N\ge1$, $x\pm a\ge0$, $y,b\in\mathbb R^N$. Consequently, for all $n\ge1$ and all
  $f:\{-1,1\}^n\to[0,\infty)$,
  $$\mathbb E\,M_p(f,|\nabla f|)\le(\mathbb Ef)^p .$$
  This answers P117-Q1 affirmatively in the strong reading fixed in NOTE.md (same function as in Gauss space).
- **Lemma 2** (stochastic two-point lemma) [proved, audit pending]. If $M$ is continuous on $[0,\infty)^2$, $C^2$ on $(0,\infty)^2$,
  of polynomial growth, and on $(0,\infty)^2$: (i) $A:=\begin{pmatrix}M_{xx}+M_y/y&M_{xy}\\M_{xy}&M_{yy}\end{pmatrix}\le0$, (ii) $M_y\le0$,
  and (iii) $\tau\mapsto M(x,\sqrt\tau)$ is convex on $[0,\infty)$ for every $x\ge0$, then $M$ satisfies (8) (all $N$).
- **Lemma 3** (Hermite facts on $(R_k,\infty)$: zero ordering, two Turán inequalities) [proved; uses only the integral
  representation $H_\nu(x)=\mathbb E\,\mathrm{Re}(x+iY)^\nu$, $x>0$].
- **Corollary 4** [proved]. For $p\in(1,2)$ and $f:\{-1,1\}^n\to(0,\infty)$:
  $\mathbb Ef^p-(\mathbb Ef)^p\le\mathbb E\,f^p\big(1-F_k(|\nabla f|/f)\big)\le\frac{p(p-1)}2\,\mathbb E f^{p-2}|\nabla f|^2$.
- **Proposition 5** (why P117 §4 got stuck) [proved]. The exact dual of $M_p$ is $U_k(P,s)=-c_k s^{k+1}H_{k+1}(P/s)$. For
  $p\in(1,3/2)$ it violates the martingale main inequality (P117 (11)) at every point of the open cone $\{P>R_ks\}$ for all small
  steps: $2U_k(P,s)-\sum_\pm U_k(P\pm a,\sqrt{s^2+a^2})=\frac{a^4}6\partial_P^4U_k(P,s)+O(a^6)$ with $\partial_P^4U_k<0$. So the P117
  duality route (Thm 2.3) cannot produce $M_p$ from its exact dual for $p<3/2$, although (8) holds. For $p\in[3/2,2)$ that
  route also works (Remark 7.3, sketch only).
- **Remark 6** [numerical + Taylor sketch]. For $p\in(2,9/4)$ hypothesis (iii) fails and the cube analogue of the
  Ivanisvili–Volberg inequality is *false* already for $n=1$, so the transfer from Gauss space to the cube is not automatic.
- Numerics (evidence only, §9): (8) scanned for p ∈ {1.1,…,1.75}; random functions on $\{-1,1\}^n$, $n\le4$; symbolic check of
  the Itô drift.

## 1. Setting and notation
Cube: $\{-1,1\}^n$, $\mathbb E$ uniform average, $\partial_jf(x)=\frac{f(x)-f(S_jx)}2$, $|\nabla f|^2=\sum_j(\partial_jf)^2$.
Two-point inequality (P117 (8)) for $M:[0,\infty)\times[0,\infty)\to\mathbb R$ (domain $J=[0,\infty)$):
$$2M(x,\|y\|)\ \ge\ M\big(x+a,\sqrt{a^2+\|y+b\|^2}\big)+M\big(x-a,\sqrt{a^2+\|y-b\|^2}\big),\qquad x\pm a\ge0,\ y,b\in\mathbb R^N.\tag{8}$$
P117 Theorem 1.4 (proof recalled in §5): if $M$ satisfies (8) for all $N$ on $J$, then $\mathbb E M(f,|\nabla f|)\le M(\mathbb Ef,0)$
for every $n$ and every $f:\{-1,1\}^n\to J$.

## 2. Lemma 2 (stochastic two-point lemma) and proof

**Lemma 2.** Let $M\in C([0,\infty)^2)\cap C^2((0,\infty)^2)$ with $|M(x,y)|\le C_0(1+x^m+y^m)$ for some $C_0,m>0$. Assume
(i) $A(x,y)\le0$ (negative semidefinite) for all $(x,y)\in(0,\infty)^2$, where $A=\begin{pmatrix}M_{xx}+M_y/y&M_{xy}\\M_{xy}&M_{yy}\end{pmatrix}$;
(ii) $M_y\le0$ on $(0,\infty)^2$;
(iii) for every $x\ge0$ the function $\tau\mapsto M(x,\sqrt\tau)$ is convex on $[0,\infty)$.
Then (8) holds with $N=1$: for all $x,a\in\mathbb R$ with $x\ge|a|$, all $y\ge0$ and $b\in\mathbb R$,
$$2M(x,y)\ge M\big(x+a,\sqrt{a^2+(y+b)^2}\big)+M\big(x-a,\sqrt{a^2+(y-b)^2}\big).\tag{2.1}$$
Moreover $M(x,\cdot)$ is nonincreasing on $[0,\infty)$, and (8) holds for every $N\ge1$.

*Proof.* **Reductions.** Both sides of (2.1) are continuous in $(x,a,y,b)$ on $\{x\ge|a|,\ y\ge0\}$ (continuity of $M$). Hence it
suffices to prove (2.1) for $a\ne0$ and $y>0$. Swapping $(a,b)\to(-a,-b)$ exchanges the two terms on the right, so we may assume
$a>0$; then $x-a\ge0$. Put $\beta:=b/a$.

**The process.** Let $(B_t)_{t\ge0}$ be a standard Brownian motion, $\tau:=\inf\{t:|B_t|=a\}$, and for $0<\varepsilon<a$,
$\tau_\varepsilon:=\inf\{t:|B_t|=a-\varepsilon\}$. Set
$$X_t=x+B_t,\qquad u_t=y+\beta B_t,\qquad Y_t=\sqrt{u_t^2+t},\qquad G_t=M(X_t,Y_t).$$
$Y_t>0$ for all $t\ge0$ ($Y_0=y>0$, and $Y_t\ge\sqrt t$). For $t\le\tau_\varepsilon$, $X_t\in[x-a+\varepsilon,x+a-\varepsilon]\subset(0,\infty)$.
For $n\in\mathbb N$ let $\sigma_n:=\inf\{t:Y_t\le1/n\}\wedge n$ and $\rho:=\tau_\varepsilon\wedge\sigma_n$. On $[0,\rho]$ the pair
$(X_t,Y_t)$ stays in the compact set $K=[x-a+\varepsilon,x+a-\varepsilon]\times[1/n,\sqrt{(y+|\beta|a)^2+n}]\subset(0,\infty)^2$, on which
$M$ is $C^2$ with bounded derivatives, and $(u,t)\mapsto\sqrt{u^2+t}$ is smooth near the path (it is smooth off $\{u=t=0\}$).

**Itô.** $dX=dB$, $du=\beta\,dB$, and with $f(u,t)=\sqrt{u^2+t}$ ($f_u=u/f$, $f_t=1/(2f)$, $f_{uu}=t/f^3$):
$dY=\frac{\beta u}{Y}dB+\big(\frac1{2Y}+\frac{\beta^2t}{2Y^3}\big)dt$, $d\langle X\rangle=dt$, $d\langle X,Y\rangle=\frac{\beta u}Ydt$,
$d\langle Y\rangle=\frac{\beta^2u^2}{Y^2}dt$. Itô's formula for $G=M(X,Y)$ on $[0,\rho]$ gives
$G_{t\wedge\rho}=G_0+\int_0^{t\wedge\rho}\big(M_x+M_y\tfrac{\beta u_s}{Y_s}\big)dB_s+\int_0^{t\wedge\rho}D_s\,ds$ with
$$D=\tfrac12M_{xx}+M_{xy}\tfrac{\beta u}{Y}+\tfrac12M_{yy}\tfrac{\beta^2u^2}{Y^2}+M_y\Big(\tfrac1{2Y}+\tfrac{\beta^2t}{2Y^3}\Big)
=\tfrac12\big\langle A(X,Y)\xi,\xi\big\rangle+\frac{\beta^2t}{2Y^3}M_y(X,Y),\qquad \xi=\Big(1,\frac{\beta u}{Y}\Big).$$
(The identity was also checked symbolically: `code_A/ito_drift_check.py`.) By (i) and (ii), $D_s\le0$ for all $s<\rho$. The
$dB$-integrand is bounded on $K$, so the stochastic integral stopped at $\rho\le n$ is a true martingale with mean $0$. Hence
$\mathbb E\,G_\rho\le G_0=M(x,y)$.

**Removing the localisation.** For a.e. path, $\inf_{[0,T]}Y>0$ for every $T$ (continuous positive function), so $\sigma_n\to\infty$
and $\rho\to\tau_\varepsilon$ a.s. as $n\to\infty$ ($\tau_\varepsilon<\infty$ a.s.). For $t\le\tau$, $X_t\in[x-a,x+a]$ and
$Y_t\le\sqrt{(y+|\beta|a)^2+\tau}$, so $\sup_{t\le\tau}|G_t|\le C(1+\tau^{m/2})$, which is integrable ($\tau$ has exponential
moments). Dominated convergence gives $\mathbb E G_{\tau_\varepsilon}\le M(x,y)$; letting $\varepsilon\downarrow0$ ($\tau_\varepsilon\uparrow\tau$,
continuity of $M$ and of paths, same domination) gives
$$\mathbb E\,G_\tau\le M(x,y).\tag{2.2}$$

**Exit distribution and Jensen.** $B_\tau\in\{a,-a\}$, $u_\tau=y\pm b$, $Y_\tau=\sqrt{(y\pm b)^2+\tau}$ on $\{B_\tau=\pm a\}$. The
reflection $B\mapsto-B$ preserves the law of $B$ and maps $(\tau,B_\tau)$ to $(\tau,-B_\tau)$; hence for bounded measurable $g$,
$\mathbb E[g(\tau)\mathbf 1_{B_\tau=a}]=\mathbb E[g(\tau)\mathbf 1_{B_\tau=-a}]=\frac12\mathbb Eg(\tau)$, i.e. $\tau$ is independent of
$\mathrm{sign}(B_\tau)$, which is a fair sign. Also $\mathbb E\tau=a^2$ (Wald: $B_t^2-t$ is a martingale; optional stopping at
$\tau\wedge T$ and monotone/dominated convergence). Let $\phi_\pm(\tau'):=M\big(x\pm a,\sqrt{(y\pm b)^2+\tau'}\big)$, $\tau'\ge0$. By
(iii) (applied at the point $x\pm a\ge0$ and translated by $(y\pm b)^2\ge0$), $\phi_\pm$ is convex on $[0,\infty)$. Therefore, by
(2.2), independence, and Jensen's inequality,
$$M(x,y)\ge\mathbb EG_\tau=\tfrac12\mathbb E\phi_+(\tau)+\tfrac12\mathbb E\phi_-(\tau)\ge\tfrac12\phi_+(a^2)+\tfrac12\phi_-(a^2),$$
which is (2.1).

**Monotonicity and general $N$.** By (ii), $M(x,\cdot)$ is nonincreasing on $(0,\infty)$ for $x>0$, hence on $[0,\infty)$ by
continuity, and for $x=0$ by continuity in $x$. Given $y,b\in\mathbb R^N$, put $y'=\frac{\|y+b\|+\|y-b\|}2\ge\|y\|$ and
$b'=\frac{\|y+b\|-\|y-b\|}2$, so $y'\pm b'=\|y\pm b\|$. Applying (2.1) at $(x,y',a,b')$ and then monotonicity:
$\frac12\sum_\pm M(x\pm a,\sqrt{a^2+\|y\pm b\|^2})\le M(x,y')\le M(x,\|y\|)$ (the argument of P120, Corollary `selfimpr`). $\square$

*Remarks on Lemma 2.* (a) Hypothesis (i) is exactly the infinitesimal form of (8) (P120 §3.2, display with TeX label
`matrica`; [6], display `matrica`), which is the condition proved in Gauss space; (ii) and (iii) are the extra conditions. The
Barthe–Maurey lemma (P120 appendix "Heat inequality", TeX label `barko`) is the case $b=0$ of the same argument applied to a
function of $(p,q)$; the new point is the term $\beta B_t$ inside $Y_t$, which realises the shift $b$ and whose Itô correction
$\frac{\beta^2t}{2Y^3}M_y$ has the right sign because $M_y\le0$. With $b=0$ only, one would get (8) for $b=0$, which is not
enough for tensorization. (b) Any interval $J$ instead of $[0,\infty)$ works verbatim (with $x\pm a\in J$).
(c) The general-$N$ step is P120 Corollary `selfimpr`; there it is stated for the dual-defined $M$, but its proof uses only
(8) for $N=1$ and monotonicity in $y$.

## 3. Lemma 3: Hermite functions on $(0,\infty)$ [proved]
Everything below takes place on $(0,\infty)$ (indeed on $(R_k,\infty)$), so we *define*, for $\nu\in\mathbb R$ and $x>0$,
$$H_\nu(x):=\mathbb E\,\mathrm{Re}\,(x+iY)^\nu,\qquad Y\sim N(0,1),$$
with the principal branch ($\mathrm{Re}(x+iY)=x>0$). *Identification* (cited, needed only to say that our $M_p$ is the function of
[6]): this is the Hermite function of [6] ($=e^{x^2/4}D_\nu(x)$, DLMF 12.2, 12.7): both solve the ODE in (H1) on $(0,\infty)$ and
are $x^\nu(1+o(1))$ as $x\to+\infty$ ((H2) and DLMF 12.9.1); any other solution of the ODE is a multiple of $H_\nu$ plus a nonzero
multiple of a solution growing like $x^{-\nu-1}e^{x^2/2}$ (DLMF 12.2, 12.9.2).

**(H1)** $H_\nu$ is real-analytic on $(0,\infty)$, $H_\nu'=\nu H_{\nu-1}$, $H_{\nu+1}=xH_\nu-H_\nu'$, and $H_\nu''-xH_\nu'+\nu H_\nu=0$.
*Proof.* For $x$ in a compact subset of $(0,\infty)$, $|\partial_x^j(x+iY)^\nu|\le C_{\nu,j}|x+iY|^{\nu-j}$ is dominated by an integrable
function of $Y$ (since $|x+iY|\ge x$), so we may differentiate under $\mathbb E$: $H_\nu'=\nu H_{\nu-1}$. Gaussian integration by parts
$\mathbb E[Yg(Y)]=\mathbb E[g'(Y)]$ with $g(Y)=(x+iY)^\nu$ gives $\mathbb E[iY(x+iY)^\nu]=-\nu\,\mathbb E(x+iY)^{\nu-1}$, hence
$\mathbb E(x+iY)^{\nu+1}=x\,\mathbb E(x+iY)^\nu-\nu\,\mathbb E(x+iY)^{\nu-1}$; taking real parts, $H_{\nu+1}=xH_\nu-\nu H_{\nu-1}=xH_\nu-H_\nu'$.
Differentiating this and using $H_{\nu+1}'=(\nu+1)H_\nu$ gives the ODE. A solution of a linear ODE with analytic coefficients is
analytic. $\square$

**(H2)** As $x\to+\infty$, $H_\nu(x)=x^\nu\big(1-\frac{\nu(\nu-1)}{2x^2}+O(x^{-4})\big)$; in particular $H_\nu>0$ near $+\infty$ and
$x^{-m}e^{-x^2/2}\cdot(\text{polynomial in }H_\mu,\ \mu\in\mathbb R)\to0$.
*Proof.* $(x+iY)^\nu=x^\nu(1+iw)^\nu$, $w=Y/x$. On $\{|w|\le\frac12\}$, $\mathrm{Re}(1+iw)^\nu=1-\binom\nu2w^2+O(w^4)$ uniformly. On
$\{|w|>\frac12\}$, $|(1+iw)^\nu|\le(1+w^2)^{|\nu|/2}$ and $\mathbb P(|Y|>x/2)\le2e^{-x^2/8}$, so by Cauchy–Schwarz that part
contributes $O(e^{-x^2/16})$. Since $\mathbb E w^2=x^{-2}$ and $\mathbb E w^4=3x^{-4}$, the claim follows. $\square$

**(H3)** If $\nu\in[-1,1]$ then $H_\nu>0$ on $(0,\infty)$; if $\nu<0$ then $H_\nu(x)=\frac1{\Gamma(-\nu)}\int_0^\infty r^{-\nu-1}e^{-rx-r^2/2}dr>0$
for $x>0$, and the right side is a positive continuous extension to $x\ge0$.
*Proof.* $\mathrm{Re}(x+iY)^\nu=|x+iY|^\nu\cos(\nu\theta)$ with $|\theta|<\pi/2$, positive if $|\nu|\le1$. For $\nu<0$ and $\mathrm{Re}\,\zeta>0$,
$\zeta^\nu=\frac1{\Gamma(-\nu)}\int_0^\infty r^{-\nu-1}e^{-r\zeta}dr$; put $\zeta=x+iY$, take $\mathbb E$ (Fubini, absolute convergence) and use
$\mathbb Ee^{-irY}=e^{-r^2/2}$. $\square$ (Used only in §7.)

**(H4)** Let $k>1$. Then $H_k$ has a zero in $(0,\infty)$; with $R_k$ the largest one, $H_k>0$ on $(R_k,\infty)$ and $H_k'(R_k)>0$.
*Proof.* Zeros of the nontrivial solution $H_k$ are isolated and, by (H2), $H_k>0$ on some $[X_0,\infty)$; so if zeros exist, a largest
one $R_k$ exists, $H_k>0$ on $(R_k,\infty)$, and $H_k'(R_k)\neq0$ (else $H_k\equiv0$ by uniqueness), hence $H_k'(R_k)>0$. Existence:
$H_k$ and $H_k'=kH_{k-1}$ extend continuously to $x=0$ (dominated convergence, $k-1>0$). Let $w(x)=e^{-x^2/2}(xH_k'-H_k)$. Using
the ODE, $w'=-(k-1)\,x\,e^{-x^2/2}H_k$. If $H_k>0$ on $(0,\infty)$, then $H_k(0)\ge0$, $w(0^+)=-H_k(0)\le0$ and $w$ is strictly
decreasing, so $w(x)\le w(1)<0$ for $x\ge1$; but $w(x)\to0$ as $x\to\infty$ by (H2). Contradiction. $\square$
(Consistent with [6] Lemma 1 = Elbert–Muldoon, Thm 3.1: for $n<k\le n+1$ there are $n+1$ real zeros, increasing in $k$.)

**(H5) (zero ordering)** Let $\nu>0$, $c>0$, and $H_\nu>0$ on $(c,\infty)$. Then $H_{\nu-1}>0$ on $(c,\infty)$.
*Proof.* $H_{\nu-1}>0$ near $+\infty$ (H2) and its zeros are isolated. Suppose $H_{\nu-1}$ vanishes somewhere in $(c,\infty)$ and let
$z_1$ be its largest zero there. On $(z_1,\infty)$, $H_\nu'=\nu H_{\nu-1}>0$. At $z_1$: $H_\nu'(z_1)=0$ and, by the ODE,
$H_\nu''(z_1)=-\nu H_\nu(z_1)<0$, so $H_\nu'<0$ just to the right of $z_1$. Contradiction. $\square$
*Consequences* for $k>1$: $H_{k-1}>0$ on $[R_k,\infty)$ (at $R_k$ by (H4)); $H_{k-2}>0$ on $(R_k,\infty)$ ($\nu=k-1$); and if $k>2$,
$H_{k-3}>0$ on $(R_k,\infty)$ ($\nu=k-2$).

**(H6) (Turán)** For $\nu\in\mathbb R$ put $T_\nu=H_\nu^2-H_{\nu-1}H_{\nu+1}$. Then $\frac{d}{dx}\big(e^{-x^2/2}T_\nu\big)=-e^{-x^2/2}H_\nu H_{\nu-1}$.
Consequently, for $k>1$: $T_k>0$ and $T_{k-1}>0$ on $(R_k,\infty)$.
*Proof.* From (H1): $T_\nu'=2\nu H_\nu H_{\nu-1}-(\nu-1)H_{\nu-2}H_{\nu+1}-(\nu+1)H_{\nu-1}H_\nu$. Substitute $(\nu-1)H_{\nu-2}=xH_{\nu-1}-H_\nu$ and
$H_{\nu+1}=xH_\nu-\nu H_{\nu-1}$: $T_\nu'-xT_\nu=H_\nu\big[(\nu-1)H_{\nu-1}+H_{\nu+1}-xH_\nu\big]=-H_\nu H_{\nu-1}$. For $\nu=k$ (resp. $k-1$) the right
side is $<0$ on $(R_k,\infty)$ by (H4), (H5); since $e^{-x^2/2}T_\nu\to0$ at $+\infty$ (H2), $e^{-x^2/2}T_\nu>0$ on $(R_k,\infty)$. $\square$
(The same identity is the proof of [6] Lemma 2, borrowed there from a classical argument.)

**(H7)** For $k>1$, $t(z):=kH_{k-1}(z)/H_k(z)=H_k'(z)/H_k(z)$ is a real-analytic, strictly decreasing bijection $(R_k,\infty)\to(0,\infty)$,
with $t'(z)=-kT_k(z)/H_k(z)^2$ and $t(z)=\frac kz(1+O(z^{-2}))$ as $z\to\infty$.
*Proof.* $t'=(H_k''H_k-H_k'^2)/H_k^2$ and, with $H_k''=zH_k'-kH_k$, $H_k''H_k-H_k'^2=kzH_{k-1}H_k-kH_k^2-k^2H_{k-1}^2=-kT_k$ (using
$H_{k+1}=zH_k-kH_{k-1}$). Limits: $t\to+\infty$ as $z\downarrow R_k$ ($H_k\downarrow0$, $H_{k-1}(R_k)>0$); $t\to0$ as $z\to\infty$ (H2). $\square$

**(H8)** For $k>1$, $\psi(z):=H_k(z)^{1-1/k}/H_{k-1}(z)$ is strictly increasing on $(R_k,\infty)$, $\psi(z)\to1$ as $z\to\infty$; so $0<\psi<1$.
*Proof.* $(\log\psi)'=(k-1)\frac{H_{k-1}}{H_k}-(k-1)\frac{H_{k-2}}{H_{k-1}}=(k-1)\frac{T_{k-1}}{H_kH_{k-1}}>0$ by (H6), (H5). The limit is (H2). $\square$

## 4. The function $M_p$ and hypotheses (i)–(iii) [proved]
Fix $p\in(1,2)$, $k=\frac1{p-1}\in(1,\infty)$, $c=c_k=\frac{k^k}{(k+1)^{k+1}}$, $C:=c(k+1)=\big(\frac k{k+1}\big)^k$. Note
$$ck=\Big(\frac k{k+1}\Big)^{k+1}=C^{1+1/k}=C^p.\tag{4.1}$$
**Definition** ([6], display `bdef`): $F_k(t(z)):=H_{k+1}(z)/H_k(z)^{1+1/k}$ for $z\in(R_k,\infty)$ (well defined by (H7)), $F_k(0):=1$;
$M_p(x,y):=x^pF_k(y/x)$ for $x>0$, $y\ge0$; $M_p(0,y):=-\kappa y^p$ with $\kappa:=H_k'(R_k)^{1-p}>0$.

**4.1 Parametrisation.** Let $\Omega_0=(R_k,\infty)\times(0,\infty)$ and $\Phi(z,s):=\big(Cs^kH_k(z),\ Cks^kH_{k-1}(z)\big)$.
(a) $\Phi:\Omega_0\to(0,\infty)^2$ is a real-analytic diffeomorphism, with
$\det D\Phi=C^2k^2s^{2k-1}\big[(k-1)T_{k-1}(z)+H_{k-1}(z)^2\big]>0$.
(b) $M_p(\Phi(z,s))=ck\,s^{k+1}H_{k+1}(z)$; hence $M_p$ is real-analytic on $(0,\infty)^2$.
*Proof.* (a) Positivity of both components: (H4), (H5). Injective and onto: $y/x=t(z)$ determines $z$ uniquely (H7), and then
$s=(x/(CH_k(z)))^{1/k}$. Jacobian: $\partial_zx=Cks^kH_{k-1}$, $\partial_sx=Cks^{k-1}H_k$, $\partial_zy=Ck(k-1)s^kH_{k-2}$,
$\partial_sy=Ck^2s^{k-1}H_{k-1}$, so $\det=C^2k^2s^{2k-1}[kH_{k-1}^2-(k-1)H_kH_{k-2}]$, positive by (H6). Inverse function theorem.
(b) With $(x,y)=\Phi(z,s)$: $y/x=t(z)$ and, by (4.1), $x^p=C^ps^{k+1}H_k^{1+1/k}=ck\,s^{k+1}H_k^{1+1/k}$, so
$x^pF_k(y/x)=ck\,s^{k+1}H_{k+1}(z)$. $\square$

**4.2 Dual function and first derivatives.** Let $\Omega=\{(P,s):s>0,\ P>R_ks\}$ and $U(P,s):=-c\,s^{k+1}H_{k+1}(P/s)$ on $\Omega$
($=-c\,\mathbb E\,\mathrm{Re}(P+isY)^{k+1}$). With $z=P/s$, by (H1):
$U_P=-c(k+1)s^kH_k(z)$, $U_s=c(k+1)k\,s^kH_{k-1}(z)$, $U_{PP}=-c(k+1)k\,s^{k-1}H_{k-1}(z)<0$, and $U_{PP}+U_s/s=0$.
Hence $(x,y)=\Phi(P/s,s)=(-U_P,U_s)$, and $\Psi:(P,s)\mapsto(-U_P,U_s)$ is a diffeomorphism $\Omega\to(0,\infty)^2$ (composition of
$(P,s)\mapsto(P/s,s)$, Jacobian $1/s$, with $\Phi$). Moreover $M_p(x,y)=Px-sy+U(P,s)$ at $(x,y)=\Psi(P,s)$
(indeed $Px-sy+U=s^{k+1}[C(zH_k-kH_{k-1})-cH_{k+1}]=(C-c)s^{k+1}H_{k+1}=ck\,s^{k+1}H_{k+1}$). Differentiating,
$dM_p=P\,dx+x\,dP-s\,dy-y\,ds+U_PdP+U_sds=P\,dx-s\,dy$, i.e.
$$\partial_xM_p=P,\qquad\partial_yM_p=-s\qquad\text{at }(x,y)=\Psi(P,s).\tag{4.2}$$
In particular **(ii)** $\partial_yM_p<0$ on $(0,\infty)^2$.

**4.3 Hypothesis (i): $A\le0$, of rank one.** Let $J=D\Psi=\begin{pmatrix}-U_{PP}&-U_{Ps}\\U_{Ps}&U_{ss}\end{pmatrix}$, $\det J=U_{Ps}^2-U_{PP}U_{ss}=\det D\Phi/s>0$.
By (4.2), $\begin{pmatrix}M_{xx}&M_{xy}\\M_{yx}&M_{yy}\end{pmatrix}=\begin{pmatrix}1&0\\0&-1\end{pmatrix}J^{-1}=\frac1{\det J}\begin{pmatrix}U_{ss}&U_{Ps}\\U_{Ps}&U_{PP}\end{pmatrix}$, and
$M_y/y=-s/U_s=1/U_{PP}$ by the heat equation. Hence $A_{11}=\frac{U_{ss}}{\det J}+\frac1{U_{PP}}=\frac{U_{Ps}^2}{U_{PP}\det J}$ and
$$A=\frac1{U_{PP}\det J}\begin{pmatrix}U_{Ps}\\U_{PP}\end{pmatrix}\begin{pmatrix}U_{Ps}&U_{PP}\end{pmatrix}\le0,\qquad\text{since }U_{PP}<0<\det J.$$
(This is the computation behind [6] displays `matrica`, `determinant`, `trace`, redone in the dual variables.)

**4.4 Hypothesis (iii).** For $x>0$, $g(\tau):=M_p(x,\sqrt\tau)$ is $C^1$ on $(0,\infty)$ with $g'(\tau)=\frac{\partial_yM_p(x,y)}{2y}=-\frac s{2y}$,
$y=\sqrt\tau$. From $y=Cks^kH_{k-1}(z)$ and $s^k=x/(CH_k(z))$:
$$\frac sy=\frac{(x/C)^{(1-k)/k}}{Ck}\,\psi(z),\qquad z=t^{-1}(y/x).$$
For fixed $x$, $z$ decreases as $y$ increases (H7) and $\psi$ is increasing (H8); so $s/y$ is nonincreasing in $y$, $g'$ is
nondecreasing, and $g$ is convex on $(0,\infty)$, hence on $[0,\infty)$ by continuity (4.5). For $x=0$, $g(\tau)=-\kappa\tau^{p/2}$
is convex because $p/2<1$.

**4.5 Boundary behaviour, continuity, growth.** (a) $F_k$ is continuous on $[0,\infty)$, $C^1$ on $[0,\infty)$ with
$F_k'(t)=-\frac{k+1}kH_k(z)^{-1/k}$ ($t=t(z)$), $F_k'(0)=0$. (b) $F_k(t)=-\kappa t^p(1+o(1))$ as $t\to\infty$.
(c) $M_p\in C([0,\infty)^2)$, $M_p(x,0)=x^p$, and $|M_p(x,y)|\le C_1(x^p+y^p)$.
*Proof.* (a) $\frac{d}{dz}\frac{H_{k+1}}{H_k^{1+1/k}}=(k+1)\frac{H_k^2-H_{k-1}H_{k+1}}{H_k^{2+1/k}}=(k+1)\frac{T_k}{H_k^{2+1/k}}$; divide by
$t'(z)=-kT_k/H_k^2$. As $t\to0$, $z\to\infty$: $F_k\to1$ and $F_k'\to0$ by (H2). (b) As $z\downarrow R_k$:
$H_k(z)=H_k'(R_k)(z-R_k)(1+o(1))$, $t=H_k'/H_k=(1+o(1))/(z-R_k)$, and $H_{k+1}(R_k)=R_kH_k(R_k)-H_k'(R_k)=-H_k'(R_k)$; so
$F_k(t)=-H_k'(R_k)\,[H_k'(R_k)/t]^{-p}(1+o(1))=-H_k'(R_k)^{1-p}t^p(1+o(1))$. (c) By (a), (b), $|F_k(t)|\le C_1(1+t^p)$, which gives
the growth bound. Continuity on $\{x>0\}$ is clear; at $(0,y_0)$, $y_0>0$: $x^pF_k(y/x)=y^p\,F_k(t)/t^p\to-\kappa y_0^p$ as
$(x,y)\to(0,y_0)$, $x>0$; at $(0,0)$ use the growth bound. (This is the asymptotics stated in [6] after display `ivo1`.) $\square$

**Summary of §4.** $M_p$ satisfies all hypotheses of Lemma 2: continuity and growth (4.5), $C^2$ (4.1b), (i) (4.3), (ii) (4.2),
(iii) (4.4).

## 5. Theorem 1 and proof [proved, audit pending]
**Theorem 1.** Let $p\in(1,2)$. (a) For all $N\ge1$, $x,a\in\mathbb R$ with $x\pm a\ge0$, and $y,b\in\mathbb R^N$,
$$2M_p(x,\|y\|)\ge M_p\big(x+a,\sqrt{a^2+\|y+b\|^2}\big)+M_p\big(x-a,\sqrt{a^2+\|y-b\|^2}\big).$$
(b) For all $n\ge1$ and all $f:\{-1,1\}^n\to[0,\infty)$: $\ \mathbb E\,M_p(f,|\nabla f|)\le(\mathbb Ef)^p$, i.e. (for $f>0$)
$\mathbb E\,f^pF_{1/(p-1)}(|\nabla f|/f)\le(\mathbb Ef)^p$, the exact cube analogue of [6] Theorem 1.

*Proof.* (a) is Lemma 2 applied to $M=M_p$ (hypotheses verified in §4). (b) Tensorisation (P117 Theorem 1.4; recalled for
completeness). Induction on $n$; for $n=0$ there is nothing to prove ($M_p(c,0)=c^p$). Write $x=(x',x_n)$, $f_\pm(x')=f(x',\pm1)$,
$g=\frac{f_++f_-}2$, $h=\frac{f_+-f_-}2$. Then $\partial_nf(x',\pm1)=\pm h(x')$ and $\partial_jf(x',\pm1)=\partial_jg(x')\pm\partial_jh(x')$ for
$j<n$. With $y=(\partial_jg(x'))_{j<n}$, $b=(\partial_jh(x'))_{j<n}\in\mathbb R^{n-1}$ (use $N=\max(n-1,1)$ and zero vectors if $n=1$):
$|\nabla f(x',\pm1)|=\sqrt{h^2+\|y\pm b\|^2}$ and $f(x',\pm1)=g\pm h\ge0$. By (a) at $(g(x'),h(x'),y,b)$,
$\mathbb E_{x_n}M_p(f,|\nabla f|)(x')\le M_p(g(x'),|\nabla g(x')|)$. Average over $x'$ and apply the induction hypothesis to
$g:\{-1,1\}^{n-1}\to[0,\infty)$, $\mathbb Eg=\mathbb Ef$. $\square$

Constants: none to track; the inequality is sharp in the sense that $M_p(x,0)=x^p$ and (b) is an equality for constant $f$.
Since the Gaussian inequality of [6] is the central-limit consequence of (b) for $f$ smooth bounded and positive (standard, as in
P117 Introduction), Theorem 1(b) also reproves [6] Theorem 1 for $p\in(1,2)$ [remark; CLT step not written here].

## 6. Corollary 4 (Beckner on the cube, with improvement) [proved]
**(6.1)** For $k>1$ and $t\ge0$: $F_k(t)\ge1-\frac{p(p-1)}2t^2$, strictly for $t>0$ ($p=1+\frac1k$). (Same as [6] Proposition 1; proof via (H8).)
*Proof.* $p(p-1)=\frac{k+1}{k^2}$, so with $t=t(z)$ and 4.5(a): $F_k'(t)+p(p-1)t=\frac{k+1}k\Big[\frac{H_{k-1}}{H_k}-H_k^{-1/k}\Big]
=\frac{k+1}k\frac{H_{k-1}}{H_k}\,(1-\psi(z))>0$ by (H8). Integrate from $0$ ($F_k\in C^1[0,\infty)$, $F_k(0)=1$). $\square$

**Corollary 4.** For $p\in(1,2)$, $n\ge1$, $f:\{-1,1\}^n\to[0,\infty)$:
$\mathbb Ef^p-(\mathbb Ef)^p\le\mathbb E\big[f^p-M_p(f,|\nabla f|)\big]$, and if $f>0$ the right side equals
$\mathbb E f^p\big(1-F_k(|\nabla f|/f)\big)\le\frac{p(p-1)}2\mathbb E f^{p-2}|\nabla f|^2$. (Theorem 1(b) and (6.1).)
Novelty of the last (weakest) inequality is *not* claimed; it is of $\Phi$-Sobolev type and may be classical.

## 7. Proposition 5: the P117 duality route for $M_p$ [proved, except 7.3 which is a sketch]
P117 Theorem 2.3: if $U$ on $I\times[0,\infty)$ is concave in $P$, convex in $q$, coercive, and satisfies
$$2U(P,q)\ge U(P+a,\sqrt{q^2+a^2})+U(P-a,\sqrt{q^2+a^2})\qquad(P\pm a\in I,\ q\ge0),\tag{11}$$
then $M(x,y)=\min_{q\le0}\sup_{P\in I}(Px+qy+U(P,|q|))$ satisfies (8). By §4.2, the Legendre-type dual of $M_p$ is $U_k=U$ of §4.2,
i.e. $M_p(x,y)=Px-sy+U_k(P,s)$ with $x=-\partial_PU_k$, $y=\partial_sU_k$ (this is P120 §3.2's representation with $q=-s$).

**7.1 Fourth-order expansion.** Let $V$ be $C^6$ near $(P,s)$, $s>0$, with $V_{PP}+V_s/s=0$ there. Then
$$2V(P,s)-V(P+a,\sqrt{s^2+a^2})-V(P-a,\sqrt{s^2+a^2})=\tfrac{a^4}6\,\partial_P^4V(P,s)+O(a^6).$$
*Proof.* Let $W(P,\theta)=V(P,\sqrt\theta)$; then $W_\theta=-\frac12W_{PP}$ (heat equation), hence $W_{PP\theta}=-\frac12W_{PPPP}$,
$W_{\theta\theta}=\frac14W_{PPPP}$. Taylor-expand $S(a):=\sum_\pm W(P\pm a,\theta+a^2)$, $\theta=s^2$: odd powers of $a$ cancel; the
$a^0$ coefficient is $2W$; the $a^2$ coefficient is $2(\frac12W_{PP}+W_\theta)=0$; the $a^4$ coefficient is
$2(\frac1{24}W_{PPPP}+\frac12W_{PP\theta}+\frac12W_{\theta\theta})=2W_{PPPP}(\frac1{24}-\frac14+\frac18)=-\frac16W_{PPPP}$. Hence
$2W-S(a)=\frac{a^4}6W_{PPPP}+O(a^6)$, and $W_{PPPP}=\partial_P^4V$. $\square$

**7.2 Obstruction for $p\in(1,3/2)$.** Here $k>2$ and, on $\Omega$, $\partial_P^4U_k=-c(k+1)k(k-1)(k-2)\,s^{k-3}H_{k-3}(P/s)<0$ by
(H5) (consequences, $k>2$). By 7.1, at every $(P,s)\in\Omega$, $U_k$ violates (11) for all $0<|a|<a_0(P,s)$. Thus the exact dual of
$M_p$ fails the hypothesis of P117 Theorem 2.3; this explains the remark in P117 §4 (the route works at $p=3/2$ only through the
algebraic identity (16)). Theorem 1 shows that (8) nevertheless holds: the duality route (8) $\Leftarrow$ (11) is lossy here.
[proved for $U_k$; that *no* admissible $U$ produces $M_p$ is only heuristic (saddle-function conjugacy), not claimed.]
[numerical] confirmation (`code_A/check_U_11.py`, mpmath 40 digits, $s=1$): $D(a)/a^4$ vs. $\frac16\partial_P^4U_k$ agree to
5–6 digits at $a=0.02$: $p=1.4$, $z=3$: $-0.0751183$ vs $-0.0751188$; $p=1.3$, $z=3$: $-1.05121$ vs $-1.05121$; $p=1.6$, $z=3$:
$+0.0056826$ vs $+0.0056828$ (positive, as 7.3 predicts).

**7.3 Remark ($p\in[3/2,2)$, sketch, not needed).** For $k\in(1,2]$, $U_k$ extends to $[0,\infty)\times(0,\infty)$; it is concave in
$P$ there ($H_{k-1}>0$ on $(0,\infty)$ by (H3), $k-1\in(0,1]$), $\partial_\theta^2U_k(P,\sqrt\theta)=\frac14\partial_P^4U_k\ge0$ since
$(k-1)(k-2)\le0$ and $H_{k-3}>0$ (H3), so the Barthe–Maurey lemma (P120 `barko`) gives (11) on $I=[0,\infty)$; together with
convexity in $s$ and coercivity ($H_{k+1}(0)<0$), the P117 transform should coincide with $M_p$ (interior saddle points
$z>R_k>0$). Not verified in full detail; Theorem 1 does not depend on it.

## 8. Remark 6: the range $p>2$ (outside the target) [numerical + Taylor sketch]
For $p>2$ ($k\in(0,1)$) the same computation gives $(\log\psi)'=(k-1)T_{k-1}/(H_kH_{k-1})<0$ wherever $T_{k-1}>0$, so hypothesis (iii)
fails, and indeed the cube analogue of [6] Theorem 1 is **false** for $p\in(2,9/4)$ already for $n=1$: with $f=(1+a,1-a)$,
$|\nabla f|\equiv|a|$ and, from $F_k(t)=1-\frac{p(p-1)}2t^2+\frac{p(p-1)^2(2-p)}8t^4+O(t^6)$,
$$\tfrac12\big[M_p(1+a,|a|)+M_p(1-a,|a|)\big]-1=\frac{p(p-1)(2-p)(8p-18)}{24}\,a^4+O(a^6),$$
which is $>0$ for $p\in(2,9/4)$. [The $a^4$ algebra is checked by hand; the $t^4$ coefficient of $F_k$ is not written out here.]
`code_A/check_p_gt_2.py` (mpmath, 30 digits): $p=2.1$, $a=0.05$: LHS$-1=+7.18\cdot10^{-8}$, $(\text{LHS}-1)/a^4=0.01148$ vs. predicted
$0.01155$; $p=2.2$: $+0.00868$ vs $0.0088$; $p=2.4$: $-0.0672$ vs $-0.0672$; $p=1.3$, $1.7$: negative, as Theorem 1 requires.
So the passage Gauss $\to$ cube is genuinely restricted, and the convexity hypothesis (iii) is the operative one. For $p\in(1,2)$
the $a^4$ coefficient is negative, consistent with Theorem 1. No claim is made for $p>2$ beyond this remark, nor for $p<1$.

## 9. Numerical evidence (evidence only; all code in `code_A/`, ≤ 2 cores, small files)
- `hermite_M.py` (mpmath; $H_\nu$ via the ${}_1F_1$ representation with extra precision): at $p=3/2$, $F_2(t)$ agrees with
  $\mathrm{Re}(1+it)^{3/2}$ to ~27 digits ($F(1)=0.6435942529\ldots$). $R_k$: $p=1.6$: $0.7092374168$; $p=1.25$: $2.3344142183$;
  $p=1.2$: $R_5=2.85697001387=\sqrt{5+\sqrt{10}}$ (exact for the Hermite polynomial $He_5$). $\kappa(1.6)=0.7852687929$,
  $\kappa(1.25)=0.4572688484$.
- `fastM.py` (double precision, scipy parabolic-cylinder functions). Caveat found and fixed: scipy's `pbdv` loses accuracy for orders
  within ~$10^{-6}$ of an integer (a false "violation" at $p=1.2$, $k=5+10^{-15}$, was traced to this; mpmath gives $E=+0.011356$).
  The class now snaps $k$ to the nearest integer when $|k-n|<10^{-9}$ and refuses when $10^{-9}\le|k-n|<10^{-4}$.
- `scan_2pt.py`: random scan of $E(y,a,b)=2M_p(1,y)-\sum_\pm M_p(1\pm a,\sqrt{a^2+(y\pm b)^2})$ for
  $p\in\{1.1,1.15,1.2,1.25,1.3,1.35,1.4,1.45,1.55,1.6,1.75\}$: minimum $\ge0$ in every case; along the null direction of $A$,
  $E(\varepsilon v)/\varepsilon^4>0$ (e.g. at $y=1$: $0.0222$ for $p=1.1$, $0.0670$ for $p=1.3$, $0.0777$ for $p=1.6$).
- `check_conditions.py`: (i) exact $A$ from the dual derivatives is rank one ($\lambda_{\max}/|\lambda_{\min}|\le3\cdot10^{-16}$) and
  $\le0$; $\det J>0$; $\psi$ increasing on a grid of $(R_k,R_k+30]$, for $p\in\{1.1,\ldots,1.95\}$; random $f\ge0$ on
  $\{-1,1\}^n$, $n\le4$ (≈1000 functions per $p$): $\max(\text{LHS}-\text{RHS})/\text{RHS}<0$, the closest cases being nearly constant $f$.
- `ito_drift_check.py` (sympy): the drift identity in the proof of Lemma 2 holds symbolically for a generic $C^2$ function.
- `check_U_11.py`: §7.2; `check_p_gt_2.py`: §8.

## 10. Audit checklist, novelty, remaining gap
**Points a hostile auditor should check first.**
1. Lemma 2: Itô's formula up to the exit time of a compact subset of $(0,\infty)^2$; the localisation $\sigma_n$ (needed because
   $(u,t)\mapsto\sqrt{u^2+t}$ is singular only at $u=t=0$, which is avoided since $Y_t\ge\sqrt t$ and $Y_0=y>0$); the domination
   $\sup_{t\le\tau}|G_t|\le C(1+\tau^{m/2})$; independence of $\tau$ and $\mathrm{sign}(B_\tau)$ (reflection); $\mathbb E\tau=a^2$; Jensen.
2. §4.3: sign bookkeeping in $\nabla^2M_p=\mathrm{diag}(1,-1)J^{-1}$ and $M_y/y=1/U_{PP}$.
3. (H5)–(H8): the inequalities are needed only on $(R_k,\infty)$, and each proof uses only (H1), (H2), and $R_k>0$.
4. 4.4: the direction of monotonicity ($z\downarrow$ as $y\uparrow$; $\psi\uparrow$ in $z$) gives convexity, not concavity.
5. 4.5: continuity of $M_p$ at $\{x=0\}$ (needed in Lemma 2 when $x-a=0$, i.e. for $f$ with zeros).

**Novelty flags (for the literature role).** (a) Is Lemma 2 known, i.e. the Barthe–Maurey/Davis stopping argument run on $M$ with
the shifted process $\sqrt{(y+\beta B_t)^2+t}$? The $b=0$ version is P120's Barthe–Maurey lemma applied to $M$; P120 §3.2 even
remarks that one may use $U:=M$, but it does not treat $b\neq0$. (b) Is Theorem 1 for any $p\in(1,2)\setminus\{3/2\}$ in the
literature after 2017? (The openness file records searches up to 2026 with nothing found; Hariya 2026 is Gaussian only.)

**Remaining gap.** No mathematical gap is known to me in the chain Lemma 3 → §4 → Lemma 2 → Theorem 1. What remains: an
independent audit and blind reconstruction of Lemma 2 and §4, and the literature/novelty check above. Not attempted: the CLT
remark in §5, the full P117-duality version for $p\ge3/2$ (7.3), whether *some* other $U$ satisfying (11) produces $M_p$ for
$p<3/2$, and the range $p>2$ beyond Remark 6.
