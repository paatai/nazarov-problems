# Blind reconstruction F (sixth pass) — level 1

Target: `targets/chemotaxis-bound/` (problem N178), statements R1–R6 of `blind_statements_F.md`.
Reconstruction level: **1** (complete proofs from the verified black boxes listed in §0.3; no use of the sixth-pass write-up).

## 0. Summary, sources, disclosure

### 0.1 Status

| | status | hypotheses / constants obtained |
|---|---|---|
| R1 | **proved** | $\gamma\ge\gamma_0$ (huge, about $10^{11}$), every $1\le T\le\gamma^{1/2}$, absolute $c$ ($c\approx10^{-6}$, not optimized); $\rho_0$ = normalized indicator of a small polar rectangle at radius $\approx(\gamma T/2)^{1/2}$ |
| R2 | **proved** | every $\gamma\ge100$, $t\ge1$, absolute $C$; uses R4 (proved here) |
| R3 | **proved** | from R1 and R2, $\gamma\ge\gamma_0$ |
| R4 | **proved** | every $\gamma\ge100$, $t\ge\frac14$; $K$ absolute ($K\le745$ using the numerical value $C_{16}\le10^3$ of §4; finiteness of $C_{16}$ is proved) |
| R5 | **proved** | $\gamma\ge10^4$, $c_1=\frac1{100}$, $c_2=0.036$, $c_3=0.075$ |
| R6 | **proved** | $\mathbb E_1\tau_{r_1}\le1.25\,\gamma^{-1}\log\gamma$ for every $\gamma\ge100$ |

No statement is false, and none needs a hypothesis beyond those stated in `blind_statements_F.md` ("$\gamma$ large" / $\gamma_0$ huge, as the
owner directive allows).

### 0.2 Sources and disclosure

Read: `targets/ROLES.md`, `blind_statements_F.md`, `NOTE.md`, `blind_statements_E.md`, `AUDIT.md` up to and including "Coordinator's
verdict, fifth pass", `constructor_A.md`, `constructor_C.md`, `constructor_D.md`, `constructor_E.md`, the paper `main.tex` (most of
§§2–9), and a keyword search in `blind_reconstruction_C.md` (flux lemma; not used in the end).
Not read: `constructor_F.md`, `code_F/`, `audit_hostile_F.md`, any sixth-pass audit.

**Disclosure.** One search over the whole workspace returned a single line of `AUDIT.md` beyond the fifth-pass verdict (line 181, a
sixth-pass claims summary). It contained only claim names: a Corollary "F9" (exact order $\gamma^{1/2}\log\gamma$ for every $t\in[1,2]$) and
"Lemmas F-A, F2 (arrival-window lower bound matching Theorem J)". It contained no proof text. After that I searched only inside named,
allowed files. The arrival-window idea is also in the allowed `constructor_E.md` §6 (ingredient (L-a)). My proof of it (Lemma 4.2:
deconvolution of the Gamma law of the hitting time of 0) is my own.

### 0.3 Verified black boxes used (exact hypotheses)

Notation as in NOTE / constructor C: $R=|X|$, $dR=b(R)dt+\sqrt2d\beta$, $b=H'+1/r$; $m(r)=re^{H(r)}$, scale $s'=1/m$; $q_t$ the
continuous symmetric kernel of $R$ w.r.t. $m(r)dr$; $D_t(r_0,r)=e^{H(r)}q_t(r_0,r)$ (density of $R_t$ w.r.t. $r\,dr$); $A_t=\int_0^tR_u^{-2}du$;
$R^*_s=\max_{[0,s]}R$; $\tau_a$ the hitting time of $a$; $\kappa=\gamma(1+r_1)/2$; $a_1=r_1+\gamma^{-1/2}$; $\mu=\gamma/8$;
$\vartheta(a)=\sum_le^{-l^2a}\le1+\sqrt{\pi/a}$; $w_a$ the wrapped normal density with variance $2a$.

- **(K)** Kernel facts (NOTE; C §1; paper §2): $q_t$ continuous, symmetric, Chapman–Kolmogorov; Dirichlet form $\mathcal E(f,f)=\int f'^2m$;
  **eq:inward** $D_t(r_0,r)\le D_t(r,r_0)$ for $r_0\le r$; **eq:firstpassage** $q_t(r_0,y)=\mathbb E_{r_0}[q_{t-\tau_a}(a,y);\tau_a<t]$ for $m$-a.e. $y<a<r_0$;
  strong Markov property of $R$; no explosion, $0$ not hit.
- **(Res)** From the proof of C Theorem 4.1 (verified): $|f(x)-f(y)|^2\le|s(x)-s(y)|\,\mathcal E(f,f)$ for $f$ in the form domain, and
  $\mathcal E(P_tg,P_tg)\le\|g\|^2_{L^2(m)}/(2et)$.
- **(H)** $H$ nonincreasing; $H'=0$ on $(0,r_1)$; $b\le\sqrt2-\kappa(r-r_1)$ on $[r_1,1]$; $b=(1-\gamma/4)/r$ on $[1,\infty)$; $-b\le\gamma/4$ on
  $[r_1,\infty)$; $H(0)-H(a_1)\le\frac12$.
- **(BM)** paper Lemma BM (a) $\mathbb P(\beta_s\ge x)\le\frac12e^{-x^2/(2s)}$; (b) $\mathbb P(\sup_{0\le u\le v\le s}|\beta_v-\beta_u|\ge x)\le2e^{-x^2/(8s)}$;
  (c) $\mathbb P(\sup_{v\ge0}(\sqrt2\beta_v-\mu v)\ge x)=e^{-\mu x}$.
- **(Skew)** D Lemma 2.1 = paper Lemma skew: for $x\ne0$, $t>0$, Borel $f\ge0$:
  $\mathbb E f(X^x_t)=\mathbb E\big[\int_0^{2\pi}f(R_te^{i\theta})w_{A_t}(\theta-\theta_x)d\theta\big]\le\frac1{2\pi}\mathbb E[\vartheta(A_s)\int_0^{2\pi}f(R_te^{i\theta})d\theta]$, $0<s\le t$.
- **(Dom)** First inequality of D Theorem D1 / paper Theorem domination, valid for every $\gamma>0$, $0<s<t$:
  $p_t(x,y)\le\frac1{2\pi}\mathbb E_{|x|}[\vartheta(A_s)D_{t-s}(R_s,|y|)]$ for a.e. $y$.
- **(Mom)** D Lemma 3.1 / paper Lemma moment: $\mathbb E(R^*_s)^2\le(\sqrt{8s}+\sqrt{r^2+12s})^2$, $\mathbb E\vartheta(A_s)\le12.2+1.78r/\sqrt s$ (all $\gamma,r,s>0$).
- **(PC)** A Proposition C (with D's fix F3): $p_t(x,y)\le320$ for $|y|\le r_1/2$, $t>\frac18$, every $x$, a.e. $y$.
- **(C4.1)** $D_u(x,x)\le8/x^2+4/(x\sqrt u)$ ($\gamma>0$, $x,u>0$). **(C4.2)** for $0<y\le z$: $e^{H(y)}q_v(z,y)\le(e^{H(y)-H(z)}D_v(z,z)D_v(y,y))^{1/2}$ and
  $e^{H(z)}q_v(z,y)\le\frac zy(\frac8{z^2}+\frac4{z\sqrt v})$. **(C4.3)** for $0<a<r_0$, $t>0$:
  $D_t(r_0,a)\le\frac8{a^2}\mathbb P_{r_0}(\tau_a<t)+\frac4a\mathbb E_{r_0}[(t-\tau_a)^{-1/2};\tau_a<t]$.
- **(C3.2)** Girsanov bound: $\gamma>8$, $a\ge r_1$, $x>a$: $\mathbb P_x(\tau_a\in A)\le\int_A\Psi^a_x$. **(C3.3)** lag: $\gamma\ge100$, $a\ge r_1$,
  $\ell=16\gamma^{-2}$: $\sup_{x>a}\sup_{[\ell,2\ell]}\Psi^a_x\le\bar M\le0.0915\gamma^2$.
- **(J)** C Theorem 2.2: $\gamma\ge100$, $y_0>\frac12$: $s f(s;y_0)\le C_F\gamma^{1/2}$, $C_F\le0.655$, $f$ the density of $T_{1/2}$ for
  BESQ$^{2-2\mu}$. **(AD)** with BESQ scaling (paper Cor arrivaldensity, used in C Lemma 4.5): for $\gamma\ge100$, $a\ge1$, $r_0>a$, the
  law of $\tau_a$ under $\mathbb P_{r_0}$ has density $\le C_F\gamma^{1/2}/s$. Here $\tau_1$ under $\mathbb P_{r_0}$ equals $T_{1/2}$ under $\mathbb P_{r_0^2/2}$
  (since $Y=R^2/2$ solves $dY=(2-2\mu)dt+2\sqrt Y d\beta$ while $R\ge1$).
- **(GJY)** classical (Göing-Jaeschke–Yor 2003; derived in A's (E1), used in the paper's §besq): for BESQ$^{2-2\mu}$, $\mu>1$, the
  hitting time $T_0$ of $0$ under $\mathbb P_y$ has the law of $y/(2G_\mu)$, $G_\mu\sim$ Gamma$(\mu,1)$; $T_0<\infty$ a.s.
- **(E)** Constructor E (verified, fifth pass): shells $\mathcal L$, $S_a$ with (S1) $\bigcup_aS_a\supset[r_1/2,\infty)$ and (S2); the two-clock
  identity (2.3) (proved there for final time 2; the proof, strong Markov at $\tau_a$ and $A_{\tau_a+v}=A_{\tau_a}+A_v\circ\theta_{\tau_a}$, is the
  same for any final time); Lemma E2 (upcrossing, $\gamma>8$, $c\ge1$, $0<r\le c$: $\mathbb P_r(\tau_{2c}<V)\le\varepsilon(\gamma,V)\le C\gamma^2e^{-3\gamma/32}$ for
  $\gamma\ge100$, $V\le2$); Lemma E3; Lemma E4 (3.2) ($\gamma\ge100$, $a\in\mathcal L$, $h\ge0$ supported in $S_a$, $\alpha,V>0$).

A small **oscillation remark** is used repeatedly. Let $p<q$. (O−) If $b\ge0$ on $(p,q)$ and the path of $R$ started at $R_0\ge q$ reaches $p$
before time $s$, take the first hitting time $u_-$ of $p$ and the last time $g<u_-$ with $R_g=q$. Then $p-q=R_{u_-}-R_g\ge\sqrt2(\beta_{u_-}-\beta_g)$.
(O+) If $b\le0$ on $(p,q)$ and the path started at $R_0\le p$ reaches $q$ before time $s$, the same argument gives
$q-p\le\sqrt2(\beta_{u_+}-\beta_g)$. In both cases $\sup_{0\le u\le v\le s}|\beta_v-\beta_u|\ge(q-p)/\sqrt2$, which has probability
$\le2e^{-(q-p)^2/(16s)}$ by (BM b).

---

## 1. R6 (proved): $\mathbb E_1\tau_{r_1}\le1.25\,\gamma^{-1}\log\gamma$ for $\gamma\ge100$

Let $M(z):=\int_z^\infty m$, which is finite for $\gamma>8$ because $m(y)=e^{H(1)}y^{1-\gamma/4}$ for $y\ge1$. Put $\varphi(x):=\int_{r_1}^xM(z)/m(z)\,dz$
for $x>0$. $m\in C^1$ ($H\in C^{1,1}$), so $\varphi\in C^2$, and $(m\varphi')'=M'=-m$, i.e. $\varphi''+b\varphi'=-1$.

*Optional stopping.* For $x>r_1$, $N>x$ and $t>0$ let $\sigma=t\wedge\tau_{r_1}\wedge\tau_N$. By Itô,
$\varphi(R_\sigma)=\varphi(x)-\sigma+\int_0^\sigma\sqrt2\varphi'(R)d\beta$. The integrand is bounded, and $\varphi\ge0$ on $[r_1,\infty)$, so
$\mathbb E_x\sigma\le\varphi(x)$. Letting $t,N\to\infty$ (no explosion, monotone convergence) gives $\mathbb E_x\tau_{r_1}\le\varphi(x)$.

*Estimate of $M/m$ on $[r_1,1]$.* For $r_1\le z\le y\le1$ write $\zeta=z-r_1$ and $w=y-z$. By (H),
$\log\frac{m(y)}{m(z)}=\int_z^yb\le\sqrt2w-\frac\kappa2\big((y-r_1)^2-\zeta^2\big)=-(\kappa\zeta-\sqrt2)w-\frac\kappa2w^2$. Hence
$\int_z^1\frac{m(y)}{m(z)}dy\le\min\Big\{e^{1/\kappa}\sqrt{2\pi/\kappa},\ \frac1{\kappa\zeta-\sqrt2}\ (\text{if }\kappa\zeta>\sqrt2)\Big\}$,
by completing the square, respectively by dropping the quadratic term. The same bound with $y=1$ gives
$\log\frac{m(1)}{m(z)}\le(1-z)\big(\sqrt2-\frac\kappa2(1+z-2r_1)\big)\le(1-z)(\sqrt2-\frac\gamma8)\le0$, using $\kappa(1-r_1)=\gamma/4$. So
$\int_1^\infty\frac{m(y)}{m(z)}dy\le\int_1^\infty\frac{m(y)}{m(1)}dy=\frac4{\gamma-8}$.

*Integration.* Split at $\zeta_c=2\sqrt2/\kappa$:
$$\mathbb E_1\tau_{r_1}\le\varphi(1)\le\zeta_ce^{1/\kappa}\sqrt{2\pi/\kappa}+\frac1\kappa\int_{\zeta_c}^{1-r_1}\frac{\kappa\,d\zeta}{\kappa\zeta-\sqrt2}+\frac{4(1-r_1)}{\gamma-8}
=\frac{2\sqrt2\sqrt{2\pi}e^{1/\kappa}}{\kappa^{3/2}}+\frac{\log\frac{\gamma}{4\sqrt2}}{\kappa}+\frac{4(1-r_1)}{\gamma-8}.$$
With $\kappa=0.85355\gamma$, multiply each term by $\gamma$: the first is $\le7.2\cdot1.268\,\gamma^{-1/2}\le9.13\gamma^{-1/2}$; the second is
$1.1716(\log\gamma-1.733)$; the third is $1.1716\,\gamma/(\gamma-8)$. Hence
$\gamma\,\varphi(1)/\log\gamma\le1.1716+\big(9.13\gamma^{-1/2}+1.1716\gamma/(\gamma-8)-2.030\big)/\log\gamma$. The bracket decreases in $\gamma$ and equals
$0.157$ at $\gamma=100$, so for $\gamma\ge100$ the ratio is $\le1.1716+0.157/\log100\le1.21$. Numerically (quadrature of $\varphi(1)$, `code_blind_F/check_R5_R6.py`) the true
value of $\gamma\,\mathbb E_1\tau_{r_1}/\log\gamma$ is $0.45$–$0.47$ for $\gamma\in[10^2,10^6]$, and the bound above is $1.09$–$1.21$. ∎

---

## 2. R5 (proved)

**Claim.** Let $\gamma\ge10^4$, $8/\gamma\le v\le\frac1{100}$ and $r_1-0.036\sqrt v\le\rho\le r_1$. Then $D_v(r_1,\rho)\ge0.075\,v^{-1/2}$.

**Step 1 (exits from $r_1$ by time $s=v/2$).** Put $d=5\sqrt v$ ($<r_1$), $w=6\gamma^{-1/2}$ ($\le0.06$) and $\mu_w=\kappa w/2-\sqrt2=3\kappa\gamma^{-1/2}-\sqrt2$.
(a) $b=1/r>0$ on $(0,r_1)$, so by (O−) with $(p,q)=(r_1-d,r_1)$: $\mathbb P_{r_1}(\min_{[0,s]}R\le r_1-d)\le2e^{-d^2/(16s)}=2e^{-25/8}$.
(b) On $(r_1+w/2,1]$, (H) gives $b\le\sqrt2-\kappa w/2=-\mu_w$. On $[1,2)$, $b\le(1-\gamma/4)/2\le-\mu_w$, because
$\gamma/8-\frac12\ge2.561\gamma^{1/2}\ge\mu_w$ for $\gamma\ge10^4$. Consider the event that $R_s\ge r_1+w$. Either $R$ reaches 2 before $s$:
by (O+) on $(1,2)$, where $b<0$, this has probability $\le2e^{-1/(16s)}$. Or $R<2$ on $[0,s]$: then with $g=\sup\{u\le s:R_u\le r_1+w/2\}$
we get $w/2\le R_s-R_g\le-\mu_w(s-g)+\sqrt2(\beta_s-\beta_g)$. So the Brownian motion $\hat\beta_u=\beta_s-\beta_{s-u}$ satisfies
$\sup_u(\sqrt2\hat\beta_u-\mu_wu)\ge w/2$, which has probability $e^{-\mu_ww/2}$ by (BM c). Here $\mu_ww/2=9\kappa/\gamma-3\sqrt2\gamma^{-1/2}\ge7.64$.
So with $J:=(r_1-d,r_1+w)$:
$$\mathbb P_{r_1}(R_{v/2}\in J)\ge1-2e^{-25/8}-2e^{-1/(8v)}-e^{-7.64}\ge0.911\qquad(v\le\tfrac1{100}).$$

**Step 2 (on-diagonal lower bound).** By Chapman–Kolmogorov, symmetry and Cauchy–Schwarz,
$q_v(r_1,r_1)=\int q_{v/2}(r_1,z)^2m(dz)\ge\mathbb P_{r_1}(R_{v/2}\in J)^2/m(J)$. Since $H\le H(0)$ and $w\le6(v/8)^{1/2}=2.122\sqrt v$ (as $v\ge8/\gamma$),
$m(J)\le e^{H(0)}(r_1+w)(d+w)\le e^{H(0)}\cdot0.768\cdot7.122\sqrt v$. Hence
$$Q:=D_v(r_1,r_1)=e^{H(0)}q_v(r_1,r_1)\ge\frac{0.911^2}{5.47\sqrt v}\ge0.151\,v^{-1/2}.$$

**Step 3 (from the diagonal to $\rho<r_1$).** Let $f=q_v(r_1,\cdot)=P_{v/2}g$ with $g=q_{v/2}(r_1,\cdot)$ and $\|g\|^2=q_v(r_1,r_1)$. By (Res),
$\mathcal E(f,f)\le q_v(r_1,r_1)/(ev)$ and
$|q_v(r_1,\rho)-q_v(r_1,r_1)|^2\le(s(r_1)-s(\rho))\,\mathcal E(f,f)$ with $s(r_1)-s(\rho)=e^{-H(0)}\log(r_1/\rho)$. The continuous version of $f$ is the
one in the form domain. For $\rho\le r_1$ we have $D_v(r_1,\rho)=e^{H(0)}q_v(r_1,\rho)$, so multiplying by $e^{2H(0)}$:
$$|D_v(r_1,\rho)-Q|^2\le\log(r_1/\rho)\,Q/(ev).$$
For $r_1-\rho\le0.036\sqrt v$ (and $v\le\frac1{100}$) we have $\log(r_1/\rho)\le(r_1-\rho)/\rho\le0.0513\sqrt v\le e vQ/4$, because
$evQ/4\ge0.1026\sqrt v$. So $|D_v(r_1,\rho)-Q|\le Q/2$, and $D_v(r_1,\rho)\ge Q/2\ge0.075\,v^{-1/2}$. ∎

Numerical evidence (`check_R5_R6.out`): $\min_\rho\sqrt v\,D_v(r_1,\rho)$ over the stated range is $0.73$–$0.89$ for $\gamma=10^3,10^4$.

---

## 3. R1 (proved)

**Theorem.** There are absolute $c>0$ and $\gamma_0$ such that for $\gamma\ge\gamma_0$ and $1\le T\le\gamma^{1/2}$ there is a bounded,
compactly supported probability density $\rho_0$ with $\|P_T\rho_0\|_\infty\ge c\gamma^{1/2}T^{-1}\log\gamma$.

**Parameters.** $\gamma\ge\gamma_0$, $\mu=\gamma/8$. $C_6=1.25$ (R6). $v_0:=4C_6\gamma^{-1}\log\gamma=5\gamma^{-1}\log\gamma$ ($\ge8/\gamma$).
$u_{\rm lo}:=2v_0$, $\bar u:=1/(256\log\gamma)$ ($\le\frac1{100}$), $\ell:=16/\gamma$, $s_m:=\ell/2$, $T':=T-u_{\rm lo}\in[\frac12,T]$.
$\eta=\varepsilon:=\gamma^{-2}$, $\delta:=\eta+\varepsilon$.
$$U:=\{re^{i\theta}:\ r^2/2\in[2\mu T',2\mu T'+2T'],\ |\theta|<\varepsilon\},\qquad E:=\{\rho e^{i\theta}:\ \rho\in I,\ |\theta|<\eta\},\quad I:=[r_1-c_2\sqrt{v_0},\,r_1),$$
$\rho_0:=\mathbf 1_U/|U|$, $\alpha_*:=\frac4\gamma\log(4\mu T'+4T')$, which is $\ge\frac4\gamma\log|x|^2$ for every $x\in U$ and $\le6\gamma^{-1}\log\gamma$.
$\varphi(u):=(\alpha_*+8u)^{-1/2}u^{-1/2}$, which is decreasing.
$|E|=2\eta\int_I\rho\,d\rho\le2\eta\,r_1c_2\sqrt{v_0}$, and $\int_I\rho\,d\rho\ge\frac{r_1}2c_2\sqrt{v_0}$.

**Step 1 (skew product, exact).** Let $x\in U$, $r_0=|x|>1$, $\theta_x=\arg x$. By (Skew) with $f=\mathbf 1_E$, and keeping only the $n=0$ term
of the wrapped normal ($|\theta-\theta_x|<\delta<\pi$):
$$\mathbb P_x(X_T\in E)=\mathbb E_{r_0}\Big[\mathbf 1_I(R_T)\int_{-\eta}^{\eta}w_{A_T}(\theta-\theta_x)d\theta\Big]\ge2\eta\,\mathbb E_{r_0}\big[\mathbf 1_I(R_T)F(A_T)\big],\qquad F(a):=\frac{e^{-\delta^2/(4a)}}{(4\pi a)^{1/2}}.$$

**Step 2 (strong Markov at $\tau_1$).** $I\subset(0,1)$, so $\{R_T\in I\}\subset\{\tau_1<T\}$. Since $A_{\tau_1+u}=A_{\tau_1}+A_u\circ\theta_{\tau_1}$,
$$\mathbb E_{r_0}[\mathbf 1_I(R_T)F(A_T)]=\mathbb E_{r_0}[\Psi(T-\tau_1,A_{\tau_1});\tau_1<T],\qquad\Psi(u,\alpha):=\mathbb E_1[\mathbf 1_I(R_u)F(\alpha+A_u)]\ge0.$$

**Step 3 (after the arrival).** *Claim:* for $\gamma\ge\gamma_0$, $u\in[u_{\rm lo},\bar u]$ and $\alpha\ge0$,
$\Psi(u,\alpha)\ge c_4v_0^{1/2}(\alpha+8u)^{-1/2}u^{-1/2}$ with $c_4:=0.99(4\pi)^{-1/2}c_3c_2r_1/4$.
Let $G'_u:=\{r_1/2\le R\le2\text{ on }[0,u]\}$. On $G'_u$ we have $u/4\le A_u\le8u$, hence
$F(\alpha+A_u)\ge(4\pi(\alpha+8u))^{-1/2}e^{-\delta^2/u}\ge0.99(4\pi(\alpha+8u))^{-1/2}$.
Next, $\mathbb P_1(G_u'^c)\le2e^{-1/(128u)}+2e^{-1/(16u)}\le4\gamma^{-2}$. This uses (O−) with $(p,q)=(r_1/2,r_1)$, where $(r_1/2)/\sqrt2=\frac14$,
and (O+) with $(p,q)=(1,2)$, together with $u\le\bar u$.
Finally, with $\tau=\tau_{r_1}$: by strong Markov at $\tau$ and R5 (applicable since $u-\tau\in[v_0,u]\subset[8/\gamma,\frac1{100}]$, and
$I\subset[r_1-c_2\sqrt{u-\tau},r_1]$),
$$\mathbb P_1(R_u\in I)\ge\mathbb E_1\Big[\int_ID_{u-\tau}(r_1,\rho)\rho\,d\rho;\ \tau\le u-v_0\Big]\ge c_3u^{-1/2}\tfrac{r_1}2c_2\sqrt{v_0}\ \mathbb P_1(\tau\le v_0)\ge\tfrac38c_3c_2r_1(v_0/u)^{1/2},$$
since $u\ge2v_0$ and $\mathbb P_1(\tau>v_0)\le\mathbb E_1\tau/v_0\le\frac14$ by R6. As $(v_0/\bar u)^{1/2}=(1280)^{1/2}\gamma^{-1/2}\log\gamma\gg\gamma^{-2}$,
$\mathbb P_1(R_u\in I,G'_u)\ge\frac23\mathbb P_1(R_u\in I)$ for $\gamma\ge\gamma_0$. This proves the claim. In particular, for $\alpha\le\alpha_*$ and
$u\in[u_{\rm lo},\bar u]$: $\Psi(u,\alpha)\ge c_4v_0^{1/2}\varphi(u)$.

**Step 4 (arrival-window lower bound).** *Lemma 4.2.* Let $\mu\ge16$, $T'\ge\frac12$, $y_0=r_0^2/2\in[2\mu T',2\mu T'+2T']$, and
$W:=[T'(1-\mu^{-1/2}),T']$. For every interval $[a,a+\ell]$ with $[a+s_m,a+\ell]\subset W$:
$$\mathbb P_{r_0}(\tau_1\in[a,a+\ell])\ge c_0\gamma^{1/2}T'^{-1}s_m-\frac{2^\mu}{\Gamma(\mu+1)}-8C_F\gamma^{1/2}\ell\,(0.53)^\mu,\qquad c_0=0.0195 .$$
*Proof.* $\tau_1=T_{1/2}$ for $Y$ started at $y_0$. By strong Markov at $T_{1/2}$, $T_0=T_{1/2}+S$ with $S$ independent of $T_{1/2}$ and $S$ distributed as
$1/(4G_\mu)$ (GJY from $\frac12$). By (GJY), $T_0$ has density $f_0(t)=g_\mu(y_0/(2t))\,y_0/(2t^2)$, where $g_\mu$ is the Gamma$(\mu)$ density.
For $t\in W$, $x_t:=y_0/(2t)\in[\mu,(\mu+1)/(1-\mu^{-1/2})]\subset[\mu,\mu+\frac43(1+\sqrt\mu)]$.
Stirling ($\Gamma(z+1)\le\sqrt{2\pi z}z^ze^{-z}e^{1/(12z)}$) gives $g_\mu(\mu-1)\ge0.994(2\pi\mu)^{-1/2}$. Since $\log(1+z)-z\ge-z^2/2$ for $z\ge0$,
$g_\mu(x)/g_\mu(\mu-1)\ge\exp(-(x-\mu+1)^2/(2(\mu-1)))\ge e^{-1.96}$ on that range ($\mu\ge16$). So
$f_0(t)\ge0.140(2\pi\mu)^{-1/2}\mu/T'=0.140\gamma^{1/2}/(4\sqrt\pi T')\ge c_0\gamma^{1/2}/T'$ on $W$.
Put $J=[a+s_m,a+\ell]$. If $T_0\in J$ and $S\le s_m$, then $T_{1/2}\in[a,a+\ell]$. Hence
$\mathbb P(T_{1/2}\in[a,a+\ell])\ge\mathbb P(T_0\in J)-\mathbb P(T_0\in J,S>s_m)$.
By independence, $\mathbb P(T_0\in J,S>s_m)\le\mathbb P(S>a/2)+\sup_{s\le a/2}\mathbb P(T_{1/2}\in J-s)\,\mathbb P(S>s_m)$.
Here $a\ge\frac34T'-s_m\ge\frac14$, so $\mathbb P(S>a/2)\le\mathbb P(G_\mu<2)\le2^\mu/\Gamma(\mu+1)$.
For $s\le a/2$, $J-s\subset[a/2,\infty)$, so by (J) $\mathbb P(T_{1/2}\in J-s)\le2C_F\gamma^{1/2}|J|/a\le8C_F\gamma^{1/2}\ell$.
And $\mathbb P(S>s_m)=\mathbb P(G_\mu<\mu/4)\le(e^{3/4}/4)^\mu\le0.53^\mu$ (Chernoff). ∎
The numerical minimum of $f_0T'/\gamma^{1/2}$ over the stated ranges is $\ge0.0627$ (script). Since $\gamma^{1/2}T'^{-1}s_m\ge8/\gamma$ while the error
terms are $O(\gamma^{1/2}e^{-c\gamma})$, for $\gamma\ge\gamma_0$:
$$\mathbb P_{r_0}(\tau_1\in[a,a+\ell])\ge\tfrac{c_0}4\gamma^{1/2}T'^{-1}\ell\qquad\text{for all such intervals and all }x\in U.\tag{4.1}$$

**Step 5 (summation over the window).** Let $u_k:=u_{\rm lo}+k\ell$ and $N:=\lfloor\min(T'\mu^{-1/2},\bar u-u_{\rm lo})/\ell\rfloor$.
For $0\le k<N$ the event $\{T-\tau_1\in[u_k,u_{k+1}]\}$ is $\{\tau_1\in[T'-(k+1)\ell,T'-k\ell]\}$, an interval as in (4.1) (because
$(k+1)\ell\le T'\mu^{-1/2}$), and $u_{k+1}\le\bar u$. Since $\varphi$ decreases, $\varphi(u_{k+1})\ell\ge\int_{u_{k+1}}^{u_{k+2}}\varphi$, and
$$\mathbb E_{r_0}\big[\varphi(T-\tau_1);T-\tau_1\in[u_{\rm lo},\bar u]\big]\ge\sum_{k<N}\varphi(u_{k+1})\tfrac{c_0}4\gamma^{1/2}T'^{-1}\ell\ge\tfrac{c_0}4\gamma^{1/2}T^{-1}\int_{u_{\rm lo}+\ell}^{u_{\rm lo}+N\ell}\varphi .$$
Since $T'\mu^{-1/2}\ge\sqrt2\gamma^{-1/2}$ and $\bar u-u_{\rm lo}\ge\sqrt2\gamma^{-1/2}$, we get $u_{\rm lo}+N\ell\ge\gamma^{-1/2}$ for $\gamma\ge\gamma_0$.
For $u\ge\alpha_*$, $\varphi(u)\ge1/(3u)$. Also $\max(u_{\rm lo}+\ell,\alpha_*)\le11\gamma^{-1}\log\gamma$. So the integral is
$\ge\frac13\log\frac{\gamma^{1/2}}{11\log\gamma}\ge\frac1{12}\log\gamma$ once $\gamma^{1/4}\ge11\log\gamma$ (e.g. $\gamma\ge10^{11}$). Thus the main term is
$\ge\frac{c_0}{48}\gamma^{1/2}T^{-1}\log\gamma$.

**Step 6 (the pre-arrival clock).** On $[0,\tau_1]$, $R\ge1$, and Itô for $\log R^2$ gives $d\log R^2=-\frac\gamma2R^{-2}dt+2\sqrt2R^{-1}d\beta$. Hence
$A_{\tau_1}=\frac2\gamma(\log r_0^2+2\sqrt2N)$ with $N=\int_0^{\tau_1}R^{-1}d\beta$ and $\mathbb EN^2=\mathbb EA_{\tau_1}=\frac2\gamma\log r_0^2$. This is an
$L^2$-bounded martingale, as $A_{\tau_1}\le\tau_1\in L^1$ for $\gamma>16$ (Lemma arrival). By Chebyshev,
$\mathbb P_{r_0}(A_{\tau_1}>\alpha_*)\le\mathbb P(2\sqrt2N>\log r_0^2)\le16/(\gamma\log r_0^2)\le32/(\gamma\log\gamma)$, using $r_0^2\ge\gamma/4\ge\gamma^{1/2}$.
On the relevant range $\varphi\le\varphi(u_{\rm lo})\le(8u_{\rm lo}^2)^{-1/2}=\gamma/(10\sqrt8\log\gamma)$. So
$$\mathbb E_{r_0}\big[\varphi(T-\tau_1);T-\tau_1\in[u_{\rm lo},\bar u],A_{\tau_1}\le\alpha_*\big]\ge\tfrac{c_0}{48}\gamma^{1/2}T^{-1}\log\gamma-\frac{1.14}{(\log\gamma)^2}\ge\tfrac{c_0}{96}\gamma^{1/2}T^{-1}\log\gamma,$$
because $\gamma^{1/2}T^{-1}\ge1$; this is the only place where $T\le\gamma^{1/2}$ is used.

**Step 7 (conclusion; positivity and ess sup).** Steps 1–3 are identities or lower bounds of nonnegative quantities restricted to
sub-events. Steps 3, 4 and 6 subtract quantities bounded above (exit probabilities, the event $S>s_m$, the event $A_{\tau_1}>\alpha_*$), and
each of these is shown to be smaller than the main term. Combining, for every $x\in U$:
$$\frac{\mathbb P_x(X_T\in E)}{|E|}\ge\frac{2\eta\,c_4v_0^{1/2}\,\mathbb E_{r_0}[\varphi(T-\tau_1);\dots]}{2\eta\,r_1c_2\sqrt{v_0}}\ge\frac{c_4c_0}{96\,r_1c_2}\gamma^{1/2}T^{-1}\log\gamma .$$
By duality, $\frac1{|E|}\int_EP_T\rho_0=\frac1{|U|}\int_U\frac{\mathbb P_x(X_T\in E)}{|E|}dx$, and $\|P_T\rho_0\|_\infty$ is at least this average. Hence R1
holds with $c=c_4c_0/(96r_1c_2)=0.99(4\pi)^{-1/2}c_3c_0/384\approx10^{-6}$. ∎

*Remark (mechanism).* The logarithm is $\int_{\gamma^{-1}\log\gamma}^{\gamma^{-1/2}}\frac{du}u$. It has three factors: the arrival density
$\asymp\gamma^{1/2}/T$ (Lemma 4.2), the angular concentration $(\alpha+8u)^{-1/2}$ after arrival, where $\alpha\lesssim\gamma^{-1}\log\gamma$ by
Step 6, and the radial concentration $u^{-1/2}$ at the rim (R5). This matches the upper-bound mechanism of constructor E, §4.

---

## 4. R4 (proved): $D_t\le K\gamma^{1/4}$ for $\gamma\ge100$, $t\ge\frac14$

**Lemma 5.1 (tail; C Lemma 3.4, re-proved because the paper marks it one-pass).** Let $\gamma\ge100$, $a\in[a_1,1)$, $r_0\in(a,1]$,
$v_*:=\kappa\gamma^{-1/2}-\sqrt2$ ($\ge7.12$) and $R_*:=(\gamma/4-1)/v_*$ ($>1$). If $v_*t>1-a$, then
$\mathbb P_{r_0}(\tau_a>t)\le\frac{(1-a)v_*}{e^{\gamma/4-1-v_*}-1}+\frac12e^{-(v_*t-(1-a))^2/(4t)}$.
*Proof.* By (H), $b\le-v_*$ on $[a,R_*]$: on $[a,1]$ because $a-r_1\ge\gamma^{-1/2}$, and on $[1,R_*]$ because $b=-(\gamma/4-1)/r$. Hence $m$ decreases
there and $m(r_0)/m(r)\ge e^{v_*(r-r_0)}$ for $r\ge r_0$. So
$\mathbb P_{r_0}(\tau_{R_*}<\tau_a)=\frac{s(r_0)-s(a)}{s(R_*)-s(a)}\le\frac{(r_0-a)/m(r_0)}{(e^{v_*(R_*-r_0)}-1)/(v_*m(r_0))}\le\frac{(1-a)v_*}{e^{\gamma/4-1-v_*}-1}$.
On $\{\tau_a>t,\tau_a<\tau_{R_*}\}$, comparison with $\tilde R_u=r_0-v_*u+\sqrt2\beta_u$ (we have $R\le\tilde R$ up to $\tau_a\wedge\tau_{R_*}$) gives
$\sqrt2\beta_t>a-r_0+v_*t\ge v_*t-(1-a)>0$. Apply (BM a). ∎

**Lemma 5.2 (density after a lag).** Let $\gamma\ge100$, $a\ge r_1$, $r_0>a$, $t_0\ge\ell=16\gamma^{-2}$. For Borel $B\subset[t_0,\infty)$:
$\mathbb P_{r_0}(\tau_a\in B)\le\bar M|B|\,\mathbb P_{r_0}(\tau_a>t_0-\ell)$.
*Proof.* Write $B_j=B\cap[t_j,t_j+\ell)$ with $t_j=t_0+j\ell$. Apply the Markov property at $t_j-\ell$ on $\{\tau_a>t_j-\ell\}$; there $R_{t_j-\ell}>a$. By
(C3.2)–(C3.3), $\mathbb P_z(\tau_a\in B_j-(t_j-\ell))\le\bar M|B_j|$ for $z>a$, since $B_j-(t_j-\ell)\subset[\ell,2\ell)$. Sum over $j$. ∎

**Lemma 5.3 (density of $\tau_a$ on $[\frac18,\infty)$; extends C Lemma 4.5 from $[\frac12,\infty)$).** Let $\gamma\ge100$, $a\ge a_1$, $r_0>a$. The law of
$\tau_a$ under $\mathbb P_{r_0}$ restricted to $[\frac18,\infty)$ has density at most
$$A_8(\gamma):=16C_F\gamma^{1/2}+C_{16},\qquad C_{16}:=\sup_{\gamma\ge100}\varepsilon_{16}(\gamma)<\infty,$$
$$\varepsilon_{16}(\gamma):=\bar M\Big[\frac{(1-a_1)v_*}{e^{\gamma/4-1-v_*}-1}+\frac12e^{-(v_*t_{16}-(1-a_1))^2/(4t_{16})}\Big],\qquad t_{16}:=\tfrac1{16}-\ell .$$
$\varepsilon_{16}$ is continuous on $[100,\infty)$ and tends to $0$ (as $\gamma^2e^{-c\gamma}$), so $C_{16}<\infty$. Numerically $C_{16}\approx982$, attained near
$\gamma\approx290$ (script).
*Proof.* (a) $a\ge1$: by (AD), the density is $\le C_F\gamma^{1/2}/s\le8C_F\gamma^{1/2}$ on $[\frac18,\infty)$.
(b) $a\in[a_1,1)$, $r_0\in(a,1]$: Lemma 5.2 with $t_0=\frac1{16}$ and Lemma 5.1 at $t=t_{16}$ give density $\le\varepsilon_{16}(\gamma)$ on $[\frac1{16},\infty)$. The
condition $v_*t_{16}\ge7.12\cdot0.0609>1-a_1$ holds, and the bound of Lemma 5.1 is monotone in $a$.
(c) $a\in[a_1,1)$, $r_0>1$: $\tau_a=\tau_1+\sigma$, where $\sigma=\tau_a\circ\theta_{\tau_1}$ is independent of $\tau_1$ and has the $\mathbb P_1$-law of $\tau_a$. For
Borel $B\subset[\frac18,\infty)$, $\tau_1+\sigma\in B$ forces $\tau_1\ge\frac1{16}$ or $\sigma\ge\frac1{16}$. Conditioning on $\sigma$, resp. on $\tau_1$,
$\mathbb P(\tau_a\in B)\le16C_F\gamma^{1/2}|B|+\varepsilon_{16}(\gamma)|B|$, by (AD) with level $1$ on $[\frac1{16},\infty)$ and by (b) with $r_0=1$. ∎

**Lemma 5.4 (bathtub, window $\frac18$).** Let $t\ge\frac14$, and let $\tau$ be a random time whose law restricted to $[t-\frac18,t)$ has density $\le A$.
Then $\mathbb E[(t-\tau)^{-1/2};\tau<t]\le\sqrt8+2\sqrt A$. If moreover $\mathbb P(\tau<t)\le p$, then $\mathbb E[(t-\tau)^{-1/2};\tau<t]\le\sqrt8p+2\sqrt{Ap}$.
*Proof.* Before $t-\frac18$ the integrand is $\le\sqrt8$. On the window, the integral of $w^{-1/2}$ against a measure of density $\le A$ and
mass $\le p\ (\le1)$ is $\le\int_0^{p/A}Aw^{-1/2}dw=2\sqrt{Ap}$ if $p/A\le\frac18$, and $\le A\int_0^{1/8}w^{-1/2}dw=A/\sqrt2\le2\sqrt{Ap}$ otherwise. ∎

**Theorem (R4).** For $\gamma\ge100$, $t\ge\frac14$ and all $r_0,r>0$:
$$D_t(r_0,r)\le K_4(\gamma):=\max\{640\pi,\ 2.954(16+5.66(\sqrt8+2\sqrt{A_8}))\}\le745\,\gamma^{1/4}$$
(the last inequality uses $C_{16}\le10^3$). This follows the case structure of C Theorem 5.1, with window $\frac18$.
- ($\alpha$) $r\le r_1/2$: $D_t(r_0,r)/2\pi$ is the planar density at $|y|=r$ for the initial law "uniform on the circle of radius $r_0$". By (PC)
  (applied to the law at time $\varepsilon$, then to time $t-\varepsilon>\frac18$) and continuity of $D_t$, $D_t\le640\pi$.
- ($\beta$) $r>r_0$: $D_t(r_0,r)\le D_t(r,r_0)$ (eq:inward), so it suffices to treat $r\le r_0$.
- ($\gamma$) $r=r_0\ge r_1/2$: (C4.1) gives $D_t(r,r)\le32+8/r\le55$.
- ($\delta$) $a_1\le r<r_0$: (C4.3), Lemma 5.4 and Lemma 5.3 give $D_t\le8/r^2+(4/r)(\sqrt8+2\sqrt{A_8})\le16+5.66(\sqrt8+2\sqrt{A_8})$.
- ($\varepsilon$) $r_1/2\le r<r_0\le a_1$: (C4.2), $H(r)-H(r_0)\le H(0)-H(a_1)\le\frac12$, and ($\gamma$): $D_t\le e^{1/4}\cdot55\le71$.
- ($\zeta$) $r_1/2\le r<a_1<r_0$: by eq:firstpassage at $a_1$ and Lemma E3 ($a=a_1$, $S_{a_1}=[r_1/2,a_1)$), for a.e. such $r$,
  $D_t(r_0,r)\le2.954\,\mathbb E[16+5.66(t-\tau_{a_1})^{-1/2};\tau_{a_1}<t]\le2.954(16+5.66(\sqrt8+2\sqrt{A_8}))$. Continuity of $D_t(r_0,\cdot)$ extends
  this to every such $r$.

Numerically, $A_8\le10.5\gamma^{1/2}+982$ and $K_4\le\max\{2011,1143+108.2\gamma^{1/4}\}\le745\gamma^{1/4}$ (as $\gamma^{1/4}\ge3.16$). ∎

---

## 5. R2 (proved): $\|P_t\|_{1\to\infty}\le C\gamma^{1/2}\log\gamma$ for $\gamma\ge100$, $t\ge1$

This is the fifth-pass proof (constructor E, Theorem E at time 2) run at time **1**. The obstacle recorded in the paper's Remark Lnew(d) for
$t<2$ is the need for radial bounds at times $<1$ and for hitting densities on $[\frac14,\frac12)$. That obstacle is removed by R4
($t\ge\frac14$) and Lemma 5.3 (window $[\frac18,\infty)$).

**Step 0.** It suffices to show $\mathbb P_x(X_1\in E)\le M|E|$ for all $x\ne0$ and Borel $E$. Then for $t>1$, the Markov property at $t-1$
($X_{t-1}\ne0$ a.s.) and duality give $\|P_t\|_{1\to\infty}\le M$; $t=1$ is direct, and $\{0\}$ is a null set.

**Step 1.** By (Skew) with $s=t=1$: $\mathbb P_x(X_1\in E)\le\frac1{2\pi}\mathbb E_{r_0}[\vartheta(A_1)g_E(R_1)]$, where $g_E(\rho)=\int\mathbf 1_E(\rho e^{i\theta})d\theta$ and
$\int g_E\rho\,d\rho=|E|$. Split $E$ into the target regions below (and the shells into a disjointification $S'_a\subset S_a$). Every bound has the form
$M_{\rm piece}|E_{\rm piece}|$, so they add.

**(a) Targets $|y|\le r_1/2$:** $p_1\le320$ by (PC).

**(b) Far starts $r_0>4\gamma^{1/2}$, targets $|y|=r\ge r_1/2$.**
By (Dom) with $s=\frac12$, $t=1$: $p_1(x,y)\le\frac1{2\pi}\mathbb E[\vartheta(A_{1/2})D_{1/2}(R_{1/2},r)]$.
Let $\Delta$ be the maximal drawup of $\beta$ on $[0,\frac12]$. Since $b<0$ on $(1,\infty)$ and $r_0>1$, the last-exit argument gives $R^*_{1/2}\le r_0+\sqrt2\Delta$.
Then $\vartheta(A_{1/2})\le1+\sqrt{2\pi}R^*_{1/2}$ (as $A_{1/2}\ge\frac12(R^*_{1/2})^{-2}$), $\mathbb E\Delta\le2\,\mathbb E\sup_{u\le1/2}|\beta_u|\le2\sqrt2$, Chapman–Kolmogorov
($\mathbb ED_{1/2}(R_{1/2},r)=D_1(r_0,r)$) and R4 give
$$p_1(x,y)\le\tfrac1{2\pi}\big[(1+\sqrt{2\pi}r_0)D_1(r_0,r)+4\sqrt{2\pi}K_4\gamma^{1/4}\big].$$
Before $\tau_{r_0/4}$ we have $b>-\gamma/r_0>-r_0/16$, so on $\{\tau_{r_0/4}<1\}$, $\min_{[0,1]}\beta<-\frac{11r_0}{16\sqrt2}$. Hence
$p:=\mathbb P(\tau_{r_0/4}<1)\le e^{-0.118r_0^2}$. Bound $(1+\sqrt{2\pi}r_0)D_1(r_0,r)\le3.6r_0D_1(r_0,r)$ by cases:
- $r\ge r_0$: (C4.2) second claim with symmetry gives $D_1\le8/r_0^2+4/r_0$, so the term is $\le29/r_0+15$.
- $r_0/4\le r<r_0$ ($r>1$): (C4.3) and the bathtub on $[\frac12,1)$ with density $\le2C_F\gamma^{1/2}$ (AD) give
  $D_1\le128/r_0^2+(16/r_0)(\sqrt2+2(2C_F)^{1/2}\gamma^{1/4})$, so the term is $O(\gamma^{1/4})$.
- $a_1\le r<r_0/4$: $\mathbb P(\tau_r<1)\le p$ and Lemma 5.4 with mass $p$ and density $A_8\le C\gamma^{1/2}\le Cr_0$ (Lemma 5.3) give
  $3.6r_0D_1\le Cr_0(p+\sqrt{A_8p})\le C'$.
- $r_1/2\le r<a_1$: first passage at $a_1$ and Lemma E3, then the same bound.

So $p_1=O(\gamma^{1/4})$ for far starts.

From now on $r_0\le4\gamma^{1/2}$.

**(c) Large targets $r=|y|\ge\gamma^{1/4}$.** (Dom) with $s=t-s=\frac12$ and (Mom) give
$p_1\le\frac1{2\pi}(12.2+1.78\sqrt2r_0)\sup_\rho D_{1/2}(\rho,r)$, with:
- $\rho>r$: (C4.3) and Lemma 5.4 with density $\le\frac83C_F\gamma^{1/2}$ on $[\frac38,\frac12)$ (AD) give $D\le8/r^2+(4/r)(\sqrt8+2(\frac83C_F)^{1/2}\gamma^{1/4})=O(1)$.
- $\rho=r$: (C4.1) gives $O(1)$.
- $r/2\le\rho<r$: $D_{1/2}(\rho,r)\le D_{1/2}(r,\rho)$ (eq:inward), and the case $\rho>r$ with target $\rho\ge r/2>1$ gives $O(1)$.
- $\rho<r/2$: $D_{1/2}(\rho,r)=e^{H(r)-H(\rho)}D_{1/2}(r,\rho)\le2^{-\gamma/4}K_4\gamma^{1/4}$.

Hence $p_1=O(\gamma^{1/2})$.

**(d) Targets $|y|\in S'_a$, $a\in\mathcal L$, $r_1/2\le|y|<\gamma^{1/4}$ (so $a<\gamma^{1/4}+2/\gamma$).**
- If $r_0<2a$: (Dom) ($s=\frac12$), R4 and (Mom) give $p_1\le\frac1{2\pi}K_4\gamma^{1/4}(12.2+1.78\sqrt2\cdot2a)=O(\gamma^{1/2})$.
- If $r_0\ge2a$: **Proposition E5′ (time 1).** For $h\ge0$ supported in $S_a$, $\|h\|=\int h\rho\,d\rho$:
  $\mathbb E_{r_0}[\vartheta(A_1)h(R_1)]\le C(\gamma^{1/2}\log\gamma+\gamma^{1/4}a+1)\|h\|$.
  *Proof.* Let $\tau=\tau_a$ ($r_0\ge2a_1>1$), $G=\{R^*_{1/4}\le2r_0\}\in\mathcal F_{1/4}$ and $\alpha_0=1/(16r_0^2)$. The events $G^c$, $\{\tau<\frac14\}$ and
  $G\cap\{\frac14\le\tau<1\}$ cover $\{\tau<1\}\supset\{h(R_1)\ne0\}$.
  (i) $G^c$: since $\vartheta(A_1)\le\vartheta(A_{1/4})$, the Markov property at $\frac14$ and R4 at time $\frac34$ give
  $\le K_4\gamma^{1/4}\|h\|\,\mathbb E[\vartheta(A_{1/4});G^c]$. By Cauchy–Schwarz, $\vartheta^2\le2+2\pi/\alpha$ and (Mom),
  $\mathbb E[\vartheta(A_{1/4})^2]\le2+8\pi(r_0+2.2)^2$, and $\mathbb P(G^c)\le\mathbb P(\tau_{2r_0}<\frac14)\le\varepsilon(\gamma,\frac14)$ (E2 with $c=r=r_0\ge1$). The
  contribution is $\le C\gamma^{1/4}\gamma^{1/2}\gamma e^{-3\gamma/64}\|h\|\le C'\|h\|$.
  (ii) $\{\tau<\frac14\}\in\mathcal F_\tau$: the two-clock identity (2.3) at final time 1 and monotonicity in $\alpha$ give $\le\sup_{v\in(3/4,1]}\Phi_h(v,0)$. Moreover
  $\Phi_h(v,0)\le\mathbb E_a[\vartheta(A_{v-1/2})\,\mathbb E_{R_{v-1/2}}h(R_{1/2})]\le K_4\gamma^{1/4}(12.2+3.56a)\|h\|$ (Markov at $v-\frac12\in(\frac14,\frac12]$, R4 at time $\frac12$, (Mom)).
  (iii) $\Omega_2=G\cap\{\frac14\le\tau<1\}\in\mathcal F_\tau$: on $\Omega_2$, $A_\tau\ge A_{1/4}\ge\frac14(R^*_{1/4})^{-2}\ge\alpha_0$. So (2.3) and monotonicity give
  $\le\mathbb E[\Phi_h(1-\tau,\alpha_0);\frac14\le\tau<1]\le A_8\int_0^{3/4}\Phi_h(v,\alpha_0)dv$ (Lemma 5.3).
  Lemma E4 (3.2) with $V=\frac34$ bounds the integral by
  $2.954[J(\frac34)+\sqrt\pi(16b\sqrt{3/4}/a^2+(8b/a)\operatorname{arcsinh}(12r_0^2/b^2)^{1/2})+\vartheta(\alpha_0)\varepsilon(\gamma,\frac34)J(\frac34)]\|h\|$, where
  $J(\frac34)\le21.8$ and $b/a^2\le4$, $b/a\le2\sqrt2$ (as in E). Also $12r_0^2/b^2\le48\gamma$, $\operatorname{arcsinh}z\le\log(3z)$ for $z\ge1$, and
  $\vartheta(\alpha_0)\le1+4\sqrt\pi r_0\le1+29\gamma^{1/2}$, so $\vartheta(\alpha_0)\varepsilon\le C$. The contribution is $\le A_8\,C(1+\log\gamma)\|h\|\le C'\gamma^{1/2}\log\gamma\|h\|$. ∎
  By Step 1, $p_1\le\frac1{2\pi}C(\gamma^{1/2}\log\gamma+\gamma^{1/4}a+1)=O(\gamma^{1/2}\log\gamma)$ on these targets.

By (S1) the targets in (a), (c) and (d) cover $\mathbb R^2\setminus\{0\}$; the starts are covered by (b) and (c)–(d). So
$M\le C\gamma^{1/2}\log\gamma$ for every $\gamma\ge100$ ($\log\gamma\ge4.6$), and R2 follows by Step 0. ∎

---

## 6. R3 (proved)

For $\gamma\ge\max(\gamma_0,4)$ and $t\in[1,2]\subset[1,\gamma^{1/2}]$: R1 at $T=t$ gives
$\|P_t\|_{1\to\infty}\ge\|P_t\rho_0\|_\infty\ge c\gamma^{1/2}t^{-1}\log\gamma\ge\frac c2\gamma^{1/2}\log\gamma$. R2 gives $\|P_t\|_{1\to\infty}\le C\gamma^{1/2}\log\gamma$. ∎

---

## 7. Numerics (evidence only)

`code_blind_F/check_R5_R6.py` (single thread, about 8 s), output in `code_blind_F/check_R5_R6.out`:
- R6: $\gamma\,\mathbb E_1\tau_{r_1}/\log\gamma=0.451,0.447,0.457,0.465,0.471$ for $\gamma=10^2,\dots,10^6$ (quadrature of the exact formula $\varphi(1)$).
  The analytic bound of §1 gives $1.20,1.09,1.09,1.10,1.11$.
- R5: implicit conservative finite-volume solution of $\partial_tu=m^{-1}(mu')'$ from $\delta_{r_1}$. $\min_\rho\sqrt v\,D_v(r_1,\rho)$ over
  $\rho\in[r_1-0.036\sqrt v,r_1]$ is $0.76$–$0.79$ ($\gamma=10^3$) and $0.73$–$0.89$ ($\gamma=10^4$) for $v\in[8/\gamma,10^{-2}]$, against
  $c_3=0.075$. $\sqrt v\,D_v(r_1,r_1)$ is close to $0.8\approx(\pi)^{-1/2}r_1^{-1}$.
- Lemma 4.2: the window constant is $\ge0.0627$ for $\mu\in[16,1.25\cdot10^5]$, against the proved $0.0195$.
- Lemma 5.3: $\sup_{\gamma\in[100,10^7]}\varepsilon_{16}=982$ at $\gamma\approx290$; it is negligible beyond.

## 8. Remarks and discrepancies

1. No discrepancy with the statements. R4 holds from $t=\frac14$ with an absolute $K$. The only new ingredient beyond the verified C
   Theorem 5.1 is Lemma 5.3, the hitting density on $[\frac18,\infty)$, which includes the case $a<1<r_0$ flagged in the fifth-pass verdict;
   it is proved here from (AD), (C3.2), (C3.3) and a re-proof of C Lemma 3.4.
2. R2 for $t\in[1,2)$ resolves the gap recorded in the paper's Remark Lnew(d). The fifth-pass two-clock proof is run at time 1, with the
   split at $\frac14$ instead of $\frac12$, R4 in place of C Theorem 5.1, and Lemma 5.3 in place of C Lemma 4.5.
3. R1's thresholds: R5 needs $\gamma\ge10^4$; Step 5 needs $\gamma^{1/4}\ge11\log\gamma$, i.e. about $\gamma\ge10^{11}$; Steps 3, 4 and 6 need "$\gamma$ large"
   with explicit exponentially or polynomially small errors. The constant $c\approx10^{-6}$ is far from optimal and was not optimized.
4. Black boxes used outside their verified range: none. The two-clock identity (2.3) and Lemma E4 are used at final time 1. They are
   proved for an arbitrary final time (strong Markov at $\tau_a$), and Lemma E4 is stated for all $V>0$.
