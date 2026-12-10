# Constructor F (sixth pass) — chemotaxis-bound (N178): the factor $\log\gamma$ is needed, and times $t\in[1,2]$

Status: version 2, final for this pass (2026-12-10, one 75-minute pass; self-checked once against the paper's statements). Unaudited. Owner directive respected: constants are not chased; explicit
numbers appear only where they make a step checkable. Labels `lem:…`, `thm:…`, `prop:…`, `cor:…`, `eq:…` refer to
`paper/chemotaxis-bound/main.tex` (version 5, read-only). Tags: **[proved]** = complete proof here, from results cited within their
exact hypotheses; **[conditional on …]**; **[numerical]** = evidence, not proof; **[failed]**.

Notation as in `NOTE.md` §2 and `constructor_E.md`: $r_1=2^{-1/2}$; $p_t$ the transition density of $X$; $N(\gamma,T)=\sup_{t\ge T}\|P_t\|_{1\to\infty}=\|P_T\|_{1\to\infty}$;
$R=|X|$, $b=H'+1/r$, $m(r)=re^{H(r)}$, $q_t$ the transition density of $R$ w.r.t. $m(r)dr$ (symmetric, jointly continuous, positive: (D1)),
$D_t(r_0,r)=e^{H(r)}q_t(r_0,r)$, so $\mathbb P_{r_0}(R_t\in dr)=D_t(r_0,r)\,r\,dr$; $\tau_a$ the hitting time of $a$ by $R$;
$\mathcal A_t=\int_0^tR_u^{-2}du$; $R^*_t=\sup_{u\le t}R_u$; $\vartheta(\alpha)=\sum_{l}e^{-l^2\alpha}\le1+\sqrt{\pi/\alpha}$;
$a_1=r_1+\gamma^{-1/2}$; $\mu:=\gamma/8$; $\kappa:=\gamma(1+r_1)/2\approx0.8536\gamma$; $C_F\le0.655$ (Theorem J).
Facts on the potential used below (from `eq:Hprime`, `eq:b1`, `eq:b2`): $H$ is $C^1$ and nonincreasing, constant on $[0,r_1]$;
$H'(w)=-\gamma(w^2-r_1^2)/(2w)\le-\kappa(w-r_1)$ on $[r_1,1]$ (because $(w+r_1)/(2w)\ge(1+r_1)/2$ for $w\le1$); $b\le\sqrt2-\kappa(r-r_1)$ on
$[r_1,1]$; $b=(1-\gamma/4)/r$ and $H(z)=H(1)-\frac\gamma4\log z$ for $r,z\ge1$; $b=1/r$ on $(0,r_1)$.

---

## 0. Summary

**Target 1 (is $\log\gamma$ needed?) — yes.**

- **Theorem F1 (lower bound with the logarithm).** There are absolute constants $c>0$ and $\gamma_0$ such that for all
  $\gamma\ge\gamma_0$ and $1\le T\le\gamma^{1/2}$ there is a bounded, compactly supported probability density $\rho_0$ with
  $$\|P_T\rho_0\|_\infty\ \ge\ c\,\gamma^{1/2}\,T^{-1}\log\gamma .$$
  **[proved]** (§2; $c=4\cdot10^{-6}$ works). This holds at **every fixed time** $T\in[1,\gamma^{1/2}]$, in particular at $T=1$ and $T=2$;
  no supremum over $t$ is needed. It refines Theorem A1 ($\gamma^{1/2}/T$) by the factor $\log\gamma$, and for $T\le\gamma^{1/2}$ it
  is the lower half of `conj:rates` up to the constant ($\log(\gamma T^2)\asymp\log\gamma$ there).
- **Corollary.** $N(\gamma,2)\ge\|P_2\|_{1\to\infty}\ge\frac c2\gamma^{1/2}\log\gamma$; with Theorem E (`thm:L`):
  $N(\gamma,2)\asymp\gamma^{1/2}\log\gamma$ for $\gamma\ge\gamma_0$. **The factor $\log\gamma$ of Theorem E cannot be removed.** **[proved]**

**Target 2 (times $T\in(1,2)$ and $N(\gamma,1)$) — reached for all $t\ge1$.**

- **Theorem F8 (upper bound from time 1).** There is an absolute constant $C$ such that for all $\gamma\ge100$ and $t\ge1$,
  $$\|P_t\|_{1\to\infty}\le C\,\gamma^{1/2}\log\gamma .$$
  **[proved]** (§3), using only results verified in passes 1–5 (listed in §1) and `lem:tail`, which is marked one-pass in the paper and is
  re-derived here (§3.1). This extends Theorem E and the $\gamma^{3/4}$ bound (Theorem I/`thm:Lold`) from $t\ge2$ to $t\ge1$, hence to every
  fixed $T>1$; and $N(\gamma,1)\le C\gamma^{1/2}\log\gamma$.
- **Corollary F9 (exact order on $[1,2]$).** For $\gamma\ge\gamma_0$ and every $t\in[1,2]$:
  $c\,\gamma^{1/2}\log\gamma\le\|P_t\|_{1\to\infty}\le C\gamma^{1/2}\log\gamma$. Thus $N(\gamma,1)\asymp N(\gamma,2)\asymp\gamma^{1/2}\log\gamma$, and
  $\lim_{\gamma\to\infty}\log N(\gamma,T)/\log\gamma=\frac12$ for every $T\in[1,2]$ (`prob:exponent`: $\beta_1=\beta_2=\frac12$). **[proved]**

**Auxiliary results, all [proved]:**
Lemma F-A (the angular clock accumulated before the arrival at $|x|=1$ is $\asymp\gamma^{-1}\log|x|^2$ with overwhelming probability);
Lemma F2 (lower bound $\ge0.023\,\gamma^{1/2}\ell/s$ for the arrival probability in windows of length $\ell$ at time $s$ near the typical arrival
time — the matching lower bound to Theorem J);
Lemma F3 ($\mathbb E_1\tau_{r_1}\le2\gamma^{-1}\log\gamma$);
Lemma F4 (rim kernel: $D_v(r_1,\rho)\ge0.1\,v^{-1/2}$ for $8/\gamma\le v\le10^{-3}$, $r_1-\sqrt v/10\le\rho\le r_1$);
Lemma F5/F6 (hitting-time densities bounded by $C$ resp. $C\gamma^{1/2}$ on $[\frac1{16},\infty)$ resp. $[\frac18,\infty)$);
Proposition F7 (the radial bound $D_t\le K\gamma^{1/4}$ holds for all $t\ge\frac14$; this answers the question left open in `rem:Ltimes`).

**Where the logarithm comes from (both directions).** A start at distance $\asymp(\gamma T)^{1/2}$ arrives at the rim at time $T-v$ with
density $\asymp\gamma^{1/2}/T$ in $v$ (F2, Theorem J) and with a small angular clock ($\lesssim\gamma^{-1}\log\gamma$, F-A, F3); after the arrival,
the radial kernel at the rim is $\asymp v^{-1/2}$ (F4, `thm:F`) and the angular clock grows like $v$, so the angular density is $\asymp v^{-1/2}$.
The product $\gamma^{1/2}T^{-1}v^{-1}$ integrated over the $\asymp\log\gamma$ dyadic scales $\gamma^{-1}\log\gamma\lesssim v\lesssim\gamma^{-1/2}$ gives
$\gamma^{1/2}T^{-1}\log\gamma$. In the upper bound the same integral is the $\operatorname{arcsinh}$ term of `lem:circle`. So `lem:circle` is sharp.

**[numerical]** (§5, `code_F/`): quadrature confirms Lemma F3's bound; the rim kernel of F4 and the constants of F2 and F5 are evaluated. The
point-data peaks at $t=1$ (constructor A, $\gamma\le10^6$) grow like $a+b\log\gamma$ times $\gamma^{1/2}$, as F9 predicts. The flat
$0.055\gamma^{1/2}$ at $t=2$, $\gamma\le1600$ (hostile E) does not contradict F1, which is asymptotic: there the scale range behind the logarithm
spans only about two $e$-folds (§5).

**Not proved / still open:** the decay in $T$ of the upper bound for $T>2$ (upper half of `conj:rates` for general $T$); the constant
$c_*=1/(16\pi^{3/2})$ of `conj:rates`; Q2(b) itself (KNRY Remark 6.3 in its original form). §6 states the smallest missing lemma for the
$T$-decay. The literature status of N178 is unchanged by this note: the results concern the model of the project.

---

## 1. Inputs, with their exact hypotheses

Verified in passes 1–5 (AUDIT.md), used as stated:

- (D1) $q_t$ jointly continuous, positive, symmetric, Chapman–Kolmogorov; `eq:inward`; `eq:firstpassage` ($q_t(r_0,y)=\mathbb E_{r_0}[q_{t-\tau_a}(a,y);\tau_a<t]$ for $m$-a.e. $y\in(0,a)$, $a<r_0$).
  The same proof (continuity of paths and the strong Markov property) gives the mirror statement for $r_0<a$ and $m$-a.e. $y\in(a,\infty)$; we call it (FP′).
- `lem:rep`(c),(d),(f): the semigroup acts by $\int_EP_T\rho_0=\int\rho_0(y)\mathbb P(X^y_T\in E)dy$; $y\mapsto\mathbb P(X^y_T\in D)$ is lower semicontinuous for open $D$; $R$ never hits $0$ and solves $dR=b(R)dt+\sqrt2d\beta$.
- `lem:skew` (identity form, all $x\ne0$, $t>0$): $\mathbb Ef(X^x_t)=\mathbb E\int_0^{2\pi}f(R_te^{i\theta})w_{\mathcal A_t}(\theta-\theta_x)d\theta$, where $w_a$ is the
  wrapped normal density of variance $2a$, so $w_a(\varphi)\ge(4\pi a)^{-1/2}e^{-\varphi^2/(4a)}$ for $|\varphi|\le\pi$; and the inequality form with $\vartheta(\mathcal A_s)$.
- `lem:arrival` ($\gamma>16$, $|y|>1$: $\tau_1<\infty$ a.s.; on $[0,\tau_1]$, $Z=R^2$ satisfies $dZ=-\nu dt+dM$, $d\langle M\rangle=8Zdt$, $\nu=\gamma/2-4$).
- (BESQ) the identification of `lem:W`'s proof / constructor A (E1): for $r_0>1$, $Y=R^2/2$ is a BESQ of dimension $2-2\mu$ from $y_0=r_0^2/2$ up to $\tau_1$;
  $\tau_1\overset d=T_{1/2}$, the hitting time of $\frac12$; the hitting time $T_0$ of $0$ has the law of $y_0/(2G_\mu)$, $G_\mu\sim\Gamma(\mu,1)$; and $T_0=T_{1/2}+S$ with $S$
  independent of $T_{1/2}$ and $S\overset d=1/(4G'_\mu)$, $G'_\mu\sim\Gamma(\mu,1)$.
- Theorem J (`thm:J`), `cor:arrivaldensity`: for $\gamma\ge100$, the density $f$ of $\tau_1$ under $\mathbb P_{r_0}$, $r_0>1$, satisfies $sf(s)\le C_F\gamma^{1/2}$ for all $s>0$ (a);
  the same for $\tau_a$, $a\ge1$, $r_0>a$ (b).
- `lem:capture` and its proof (cases (i), (iii) of (a), and (b)) — used from the start $r_1$; re-checked in §2.5.
- `lem:BM`: (a) $\mathbb P(\sqrt2\beta_s\ge x)\le\frac12e^{-x^2/(4s)}$ ($x\ge0$); (b) $\mathbb P(\sup_{v\le u\le s}|\beta_u-\beta_v|\ge x)\le2e^{-x^2/(8s)}$ (as used in `lem:capture`).
- `thm:F`: $D_u(x,x)\le8/x^2+4/(x\sqrt u)$ for all $u>0$, $x>0$; `cor:offdiag` (first and second bounds, all $v>0$); `lem:target` (all $t>0$, $0<a<r_0$).
- `prop:C` (data in $B_\delta$-free form: $P_t\rho\le320$ on $B_{r_1/2}$ for $t\ge\frac18$ and every probability density $\rho$, via $\delta=r_1/2$); Case 1 of `eq:globalkernel`.
- (Cζ) Case 6 of the proof of `eq:globalkernel`: $e^{H(y)}q_v(a_1,y)\le e^{1/4}(40+8.5v^{-1/2})$ for $y\in[r_1/2,a_1)$, all $v>0$.
- `lem:Girsanov`, `lem:lag` ($\gamma\ge100$, $a\ge r_1$, $\ell=16\gamma^{-2}$, $\bar M\le0.0915\gamma^2$); the first step of the proof of `prop:iii` (valid for all $a\ge r_1$, $r_0>a$).
- `lem:moment` (all $\gamma,r,s>0$); `thm:domination` (first inequality for all $\gamma>0$, $0<s<t$); Steps 0, 2–6 of `thm:Lold`; `lem:upcross` (all $V>0$);
  `lem:circle` (all $V,\alpha>0$); the proof of `prop:twoclock`; the level–shell pairs; the proof of `thm:L`.
- Constructor D Lemma 4.2 (bathtub on $[t/2,t)$, verified pass 4), restated as Lemma F0 below with its two-line proof.

**Lemma F0 (bathtub on $[t/2,t)$).** Let $t>0$, $A>0$, and let $\tau\ge0$ be a random time whose law restricted to $[t/2,t)$ has a density
at most $A$. Then $\mathbb E[(t-\tau)^{-1/2};\tau<t]\le\sqrt{2/t}+2\sqrt A$. *Proof.* On $\{\tau<t/2\}$ the integrand is $\le\sqrt{2/t}$. On $[t/2,t)$, a
measure of mass $\le1$ and density $\le A$ integrates the decreasing function $s\mapsto(t-s)^{-1/2}$ to at most $\int_0^{1/A}Aw^{-1/2}dw=2\sqrt A$. ∎

---

## 2. The lower bound: proof of Theorem F1

### 2.1 Parameters

Let $1\le T\le\gamma^{1/2}$ and put
$$r_0:=(\gamma T/2)^{1/2},\quad s_0:=r_0^2=\gamma T/2,\quad L:=\log s_0\in[\log(\gamma/2),\tfrac32\log\gamma],\quad y_0:=r_0^2/2=2\mu T,$$
$$\varphi_0:=\gamma^{-1/2},\quad \ell_c:=4\gamma^{-1}\log\gamma,\quad \alpha_*:=4L/\gamma+2\ell_c\le14\gamma^{-1}\log\gamma,$$
$$v_{\min}:=C_1\gamma^{-1}\log\gamma\ (C_1:=3\cdot10^4),\quad v_{\max}:=\gamma^{-1/2},\quad K:=\lfloor\log_2(v_{\max}/v_{\min})\rfloor,\quad U_k:=2^kv_{\min}\ (0\le k<K),$$
$$\delta:=v_{\min}^{1/2}/10,\qquad S:=(r_1-\delta,r_1),\qquad B:=\{\rho e^{i\varphi}:\rho\in S,\ |\varphi|<\varphi_0\}.$$
Then $|B|=2\varphi_0|S|_m$ with $|S|_m:=\int_S\rho\,d\rho\in[0.69\delta,r_1\delta]$. We take $\gamma_0$ so large that for $\gamma\ge\gamma_0$:

- (G1) $\gamma\ge10^8$ (so $v_{\max}\le10^{-4}$, $8/\gamma\le v_{\min}$, $4\log\gamma\le0.4\gamma^{1/2}$, and the side conditions of Lemmas F2–F4 hold);
- (G2) $\log_2\big(\gamma^{1/2}/(C_1\log\gamma)\big)\ge1+\frac14\log_2\gamma$, hence $K\ge\frac14\log_2\gamma$;
- (G3) $1/\Gamma(\mu+1)+2.5(\gamma/2)^{-\gamma/256}\le0.01\,C_1\gamma^{-1}$;
- (G4) $2e^{-\gamma^{1/2}/128}\le0.0034\,\gamma^{-1/4}$.

(G1)–(G4) hold for all large $\gamma$; e.g. $\gamma_0=10^{28}$ works ((G2) is the binding one). Not optimized.

Note $v_{\min}\ge\alpha_*$, $v_{\min}\ge2.6\cdot10^4\gamma^{-1}$, $2U_{K-1}\le v_{\max}$, and $\delta\le v^{1/2}/10$ for every $v\ge v_{\min}$.

### 2.2 Step 1: angular lower bound

Let $x_0:=(r_0,0)$. By `lem:skew` (identity form) with $f=\mathbf 1_B$, and $w_a(\theta)\ge(4\pi a)^{-1/2}e^{-\varphi_0^2/(4a)}$ for $|\theta|<\varphi_0$,
$$\mathbb P(X^{x_0}_T\in B)\ge2\varphi_0\,\mathbb E_{r_0}\Big[\mathbf 1_S(R_T)(4\pi\mathcal A_T)^{-1/2}e^{-\varphi_0^2/(4\mathcal A_T)}\Big]\ge2\varphi_0\,\frac{e^{-1/4}}{\sqrt{4\pi}}\,\mathbb E_{r_0}\big[\mathbf 1_S(R_T)\,\mathcal A_T^{-1/2};\ \mathcal A_T\ge\varphi_0^2\big].$$
Since $e^{-1/4}(4\pi)^{-1/2}\ge0.2197$ and $|B|=2\varphi_0|S|_m$:
$$\frac{\mathbb P(X^{x_0}_T\in B)}{|B|}\ \ge\ \frac{0.2197}{|S|_m}\ \mathbb E_{r_0}\big[\mathbf 1_S(R_T)\,\mathcal A_T^{-1/2};\ \mathcal A_T\ge\varphi_0^2\big].\tag{F.1}$$

### 2.3 Lemma F-A (the clock before arrival)

**Lemma F-A.** Let $\gamma>16$ and $r_0^2=s_0\ge e$, $L=\log s_0$. Then
$$\mathbb P_{r_0}\big(\mathcal A_{\tau_1}>4L/\gamma\big)\le\tfrac12s_0^{-\gamma/256}+s_0^{-\gamma/32},\qquad\mathbb P_{r_0}\big(\mathcal A_{\tau_1}<L/\gamma\big)\le s_0^{-\gamma/64}.$$
In particular $\mathbb P_{r_0}(\mathcal A_{\tau_1}\notin[L/\gamma,4L/\gamma])\le2.5\,s_0^{-\gamma/256}$. **[proved]**

*Proof.* By `lem:arrival`, $\tau_1<\infty$ a.s. and on $[0,\tau_1]$ (where $R\ge1$), with $Z=R^2$, Itô's formula gives
$d\log Z=dZ/Z-d\langle M\rangle/(2Z^2)=-(\nu+4)Z^{-1}dt+Z^{-1}dM=-\frac\gamma2R^{-2}dt+2\sqrt2R^{-1}d\beta$, since $\nu+4=\gamma/2$ and $dM=2\sqrt2R\,d\beta$
(Itô's formula for $R^2$ with $dR=b(R)dt+\sqrt2d\beta$, `lem:rep`(f)). Integrating over
$[0,\tau_1]$ and using $\log Z_{\tau_1}=0$:
$$\mathcal A_{\tau_1}=\frac2\gamma\big(L+2\sqrt2\,N_{\tau_1}\big),\qquad N_t:=\int_0^{t\wedge\tau_1}R_u^{-1}d\beta_u,\qquad\langle N\rangle_\infty=\mathcal A_{\tau_1}\le\tau_1<\infty .$$
By the Dambis–Dubins–Schwarz theorem (on an enlarged space) there is a standard Brownian motion $W$ with $N_t=W_{\langle N\rangle_t}$, so with
$a:=\mathcal A_{\tau_1}$: $W_a=(\gamma a-2L)/(4\sqrt2)$.

*Upper tail.* Put $\lambda:=\gamma/(8\sqrt2)$ and $a_0:=4L/\gamma$. If $a\ge a_0$ then $\gamma a-2L\ge\gamma a/2$, so $W_a\ge\lambda a$. Hence
$\{a\ge a_0\}\subset\{\exists u\ge a_0:W_u\ge\lambda u\}\subset\{W_{a_0}\ge\lambda a_0/2\}\cup\{\sup_{u'\ge0}(W_{a_0+u'}-W_{a_0}-\lambda u')\ge\lambda a_0/2\}$
(if $W_{a_0}<\lambda a_0/2$ and $W_{a_0+u'}\ge\lambda(a_0+u')$ then $W_{a_0+u'}-W_{a_0}>\lambda u'+\lambda a_0/2$). The Gaussian tail and
$\mathbb P(\sup_{u\ge0}(W_u-\lambda u)\ge y)=e^{-2\lambda y}$ give the bound $\frac12e^{-\lambda^2a_0/8}+e^{-\lambda^2a_0}$, and $\lambda^2a_0=\gamma L/32$.

*Lower tail.* If $a<L/\gamma$ then $W_a<(L-2L)/(4\sqrt2)=-L/(4\sqrt2)$, so $\inf_{u\le L/\gamma}W_u\le-L/(4\sqrt2)$; by reflection this has
probability $\le e^{-(L^2/32)/(2L/\gamma)}=e^{-\gamma L/64}$. ∎

### 2.4 Lemma F2 (arrival in a window: the lower bound matching Theorem J)

**Lemma F2.** Let $\gamma\ge2000$, $y_0>\frac12$, $r_0=(2y_0)^{1/2}$, and $W_0:=\{t>0:\ |y_0/(2t)-\mu|\le\mu^{1/2}\}$. If $s'\ge\frac12$,
$2.6\cdot10^4\gamma^{-1}\le\ell\le s'/100$ and $[s',s'+\ell]\subset W_0$, then
$$\mathbb P_{r_0}\big(\tau_1\in[s',s'+\ell]\big)\ \ge\ 0.023\,\gamma^{1/2}\,\frac{\ell}{s'}-\frac1{\Gamma(\mu+1)} .$$
**[proved]**

*Proof.* Use (BESQ): $\tau_1\overset d=T:=T_{1/2}$, $T_0=T+S$, $S\perp T$.

(a) *Density of $T_0$ on $W_0$.* $\mathbb P(T_0\le t)=\mathbb P(G_\mu\ge y_0/(2t))$, so $T_0$ has density $f_0(t)=xg_\mu(x)/t$ with $x:=y_0/(2t)$ and
$g_\mu(x)=x^{\mu-1}e^{-x}/\Gamma(\mu)$. For $t\in W_0$ write $x=\mu(1+u)$, $|u|\le\mu^{-1/2}\le\frac12$. Then
$xg_\mu(x)=\frac{\mu^\mu e^{-\mu}}{\Gamma(\mu)}e^{\mu(\log(1+u)-u)}\ge\frac{\mu^\mu e^{-\mu}}{\Gamma(\mu)}e^{-\mu u^2}\ge\frac{\mu^\mu e^{-\mu}}{\Gamma(\mu)}e^{-1}$, because
$h(u):=\log(1+u)-u+u^2$ has $h(0)=0$ and $h'(u)=u(1+2u)/(1+u)$, which is $\le0$ on $[-\frac12,0]$ and $\ge0$ on $[0,\infty)$. Stirling's upper bound
$\Gamma(\mu+1)\le(2\pi\mu)^{1/2}\mu^\mu e^{-\mu}e^{1/(12\mu)}$ gives $\mu^\mu e^{-\mu}/\Gamma(\mu)\ge(2\pi)^{-1/2}\mu^{1/2}e^{-1/(12\mu)}$. Hence on $W_0$
$$f_0(t)\ge e^{-1-1/(12\mu)}(2\pi)^{-1/2}\mu^{1/2}/t\ge0.1467\,\mu^{1/2}/t\ge0.0518\,\gamma^{1/2}/t,$$
and $\mathbb P(T_0\in I)\ge0.0518\gamma^{1/2}\ell/(s'+\ell)\ge0.0512\gamma^{1/2}\ell/s'$ for $I:=[s',s'+\ell]$.

(b) *Deconvolution.* Let $w_2:=50/(\mu-1)$; as $\mu\ge250$, $w_2\le0.201\le s'/2$. Since $\mathbb E[1/G'_\mu]=1/(\mu-1)$, $\mathbb ES=\frac1{4(\mu-1)}$ and
$\mathbb P(S>w_2)\le\frac1{200}$; and $\mathbb P(S>s'/2)\le\mathbb P(G'_\mu<1)\le\int_0^1x^{\mu-1}dx/\Gamma(\mu)=1/\Gamma(\mu+1)$ (as $s'\ge\frac12$). By independence,
$\mathbb P(T_0\in I)=\int\mathbb P(T\in I-w)\,\mathbb P_S(dw)$. By Theorem J ($y_0>\frac12$, $\gamma\ge100$), $T$ has density $\le C_F\gamma^{1/2}/u$. For $w\le w_2$:
$I-w\subset[s'-w_2,s'+\ell]$, so $\mathbb P(T\in I-w)\le\mathbb P(T\in I)+C_F\gamma^{1/2}w_2/(s'-w_2)\le\mathbb P(T\in I)+2C_F\gamma^{1/2}w_2/s'$. For
$w_2<w\le s'/2$: $I-w\subset[s'/2,\infty)$ has length $\ell$, so $\mathbb P(T\in I-w)\le2C_F\gamma^{1/2}\ell/s'$. For $w>s'/2$ use $1$. Hence
$$\mathbb P(T_0\in I)\le\mathbb P(T\in I)+\frac{2C_F\gamma^{1/2}}{s'}\Big(w_2+\frac{\ell}{200}\Big)+\frac1{\Gamma(\mu+1)} .$$
With $C_F\le0.655$: $2C_Fw_2\le65.5/(\mu-1)\le526.4/\gamma\le0.0203\,\ell$ (as $\ell\ge2.6\cdot10^4/\gamma$), and $2C_F/200\le0.0066$. So
$\mathbb P(T\in I)\ge(0.0512-0.0203-0.0066)\gamma^{1/2}\ell/s'-1/\Gamma(\mu+1)\ge0.023\gamma^{1/2}\ell/s'-1/\Gamma(\mu+1)$. ∎

*Window.* With $y_0=2\mu T$ we have $W_0=[T/(1+\mu^{-1/2}),T/(1-\mu^{-1/2})]\supset[T-\tfrac12T\mu^{-1/2},T]=[T-\sqrt2\,T\gamma^{-1/2},T]$
(because $1/(1+x)\le1-x/2$ for $0\le x\le1$).

### 2.5 Lemma F3 (capture) and Lemma F4 (the rim kernel)

**Lemma F3.** For $\gamma\ge100$: $\mathbb E_1\tau_{r_1}\le(0.8285\log\gamma+1.67)/\gamma\le2\gamma^{-1}\log\gamma$; hence
$\mathbb P_1(\tau_{r_1}>\ell_c)\le\frac12$, $\ell_c=4\gamma^{-1}\log\gamma$. **[proved]** (quadrature in §5: **[numerical]** agreement.)

*Proof.* For $x\ge r_1$ let $f(x):=\int_{r_1}^xm(y)^{-1}\int_y^\infty m(z)\,dz\,dy$; the inner integral is finite since $m(z)=e^{H(1)}z^{1-\gamma/4}$ for $z\ge1$.
As $H$ is $C^1$ with piecewise $C^1$ derivative, $f\in C^1$, $mf'$ is $C^1$ with $(mf')'=-m$, so $f\in C^2([r_1,\infty))$ and $Lf:=m^{-1}(mf')'=-1$;
$f\ge0$, $f(r_1)=0$. Itô's formula up to $\tau_{r_1}\wedge\tau_c\wedge n$ ($c>1$) and $f\ge0$ give $\mathbb E_1[\tau_{r_1}\wedge\tau_c\wedge n]\le f(1)$; let $n,c\to\infty$
($R$ does not explode) and use monotone convergence: $\mathbb E_1\tau_{r_1}\le f(1)$.

Fix $y\in[r_1,1]$. For $z\in[y,1]$: $z/y\le\sqrt2$ and $H(z)-H(y)\le-\kappa\int_y^z(w-r_1)dw=-\frac\kappa2((z-r_1)^2-(y-r_1)^2)$; so
$\int_y^1m(z)dz/m(y)\le\sqrt2\,\Phi(y-r_1)$ with $\Phi(u):=e^{\kappa u^2/2}\int_u^\infty e^{-\kappa w^2/2}dw\le\min\{(\pi/(2\kappa))^{1/2},1/(\kappa u)\}$. For $z\ge1$:
$H(z)-H(y)\le H(z)-H(1)=-\frac\gamma4\log z$ and $z/y\le\sqrt2z$, so $\int_1^\infty m(z)dz/m(y)\le\sqrt2/(\gamma/4-2)$. With $u_1:=1-r_1$ and
$u_0:=(2/(\pi\kappa))^{1/2}<u_1$:
$$f(1)\le\sqrt2\int_0^{u_1}\Phi+\frac{\sqrt2u_1}{\gamma/4-2}\le\frac{\sqrt2}{\kappa}\Big[1+\log\big(u_1\sqrt{\pi\kappa/2}\big)\Big]+\frac{\sqrt2u_1}{\gamma/4-2}.$$
With $\kappa=0.85355\gamma$: the first term is $(0.8285\log\gamma-0.1348)/\gamma$; for $\gamma\ge100$, $\gamma/4-2\ge0.23\gamma$, so the second is $\le1.801/\gamma$.
Finally $0.8285\log\gamma+1.67\le2\log\gamma$ for $\log\gamma\ge1.43$. Markov's inequality gives the second claim. ∎

**Lemma F4.** Let $\gamma\ge200$.
(a) For $4/\gamma\le w\le10^{-3}$: $D_w(r_1,r_1)\ge0.112\,w^{-1/2}$.
(b) For $8/\gamma\le v\le10^{-3}$ and $\rho\in[r_1-v^{1/2}/10,\,r_1]$: $D_v(r_1,\rho)\ge0.1\,v^{-1/2}$.
(c) For the same $v$ and any Borel $S'\subset[r_1-v^{1/2}/10,r_1]$:
$\Psi_{S'}(v):=\mathbb P_{r_1}\big(R_v\in S',\ \min_{[0,v]}R\ge r_1/2\big)\ge0.1\,v^{-1/2}|S'|_m-2e^{-1/(128v)}$. **[proved]**

*Proof.* (a) *Exits from the rim.* Let $\rho_+:=4\gamma^{-1/2}\le0.283$ and $\mu':=0.4267\gamma\rho_+-\sqrt2>0$. The proof of `lem:capture` uses the start
$|z|=1$ only in its case (ii) of (a) (paths staying above $r_1+\rho_+/2$); from the start $r_1$ that case is empty, and cases (i), (iii) and part (b)
apply verbatim (they use only `eq:drift`, valid for $\gamma\ge4$, $\rho_+\le0.29$, $\mu'>0$, and last-passage/time-reversal arguments). Hence for all $u>0$:
$\mathbb P_{r_1}(R_u\ge r_1+\rho_+)\le2e^{-1/(16u)}+e^{-\mu'\rho_+/2}$ and $\mathbb P_{r_1}(\min_{[0,u]}R\le r_1-\rho_-)\le2e^{-\rho_-^2/(16u)}$ ($0<\rho_-<r_1$).
Here $\mu'\rho_+/2=3.4136-2.83\gamma^{-1/2}\ge3.21$, so $e^{-\mu'\rho_+/2}\le0.0404$.
*Cauchy–Schwarz.* Let $w=2u$, $u\in[2/\gamma,5\cdot10^{-4}]$, $I:=[r_1-8u^{1/2},r_1+\rho_+]$. By (D1),
$q_{2u}(r_1,r_1)=\int q_u(r_1,z)^2m(z)dz\ge\big(\int_Iq_u(r_1,z)m(z)dz\big)^2/m(I)=\mathbb P_{r_1}(R_u\in I)^2/m(I)$, and $m(I)\le(r_1+\rho_+)e^{H(0)}|I|$ ($H$
nonincreasing). As $H(r_1)=H(0)$: $D_{2u}(r_1,r_1)\ge\mathbb P_{r_1}(R_u\in I)^2/((r_1+\rho_+)|I|)$. Now $\mathbb P_{r_1}(R_u\notin I)\le2e^{-4}+0.0404+2e^{-125}\le0.0771$
(with $\rho_-=8u^{1/2}\le0.18$), $|I|\le8u^{1/2}+4(u/2)^{1/2}\le10.83u^{1/2}$ (as $\gamma^{-1/2}\le(u/2)^{1/2}$), $r_1+\rho_+\le0.990$. So
$D_{2u}(r_1,r_1)\ge0.9229^2/(0.990\cdot10.83)\,u^{-1/2}\ge0.0794u^{-1/2}\ge0.112\,(2u)^{-1/2}$.

(b) If $\rho=r_1$ this is (a). Let $\rho<r_1$. As $H$ is constant on $[0,r_1]$ and $q$ is symmetric, $D_v(r_1,\rho)=D_v(\rho,r_1)$. By (FP′) with the
level $r_1$, for $m$-a.e. $y>r_1$, $q_v(\rho,y)\ge\mathbb E_\rho[q_{v-\tau}(r_1,y);\tau\le v/2]$, $\tau:=\tau_{r_1}$; letting $y\downarrow r_1$ along such points, (D1) and
Fatou's lemma give $D_v(\rho,r_1)\ge\mathbb E_\rho[D_{v-\tau}(r_1,r_1);\tau\le v/2]\ge0.112\,v^{-1/2}\,\mathbb P_\rho(\tau\le v/2)$ by (a), since
$v-\tau\in[v/2,v]\subset[4/\gamma,10^{-3}]$. Below $r_1$ the drift is $1/r>0$, so $R_t\ge\rho+\sqrt2\beta_t$ for $t\le\tau$; hence
$\mathbb P_\rho(\tau\le v/2)\ge\mathbb P(\max_{u\le v/2}\sqrt2\beta_u\ge r_1-\rho)=\mathbb P(|N(0,1)|\ge(r_1-\rho)/v^{1/2})\ge\mathbb P(|N(0,1)|\ge0.1)\ge0.920$.
So $D_v(r_1,\rho)\ge0.103v^{-1/2}$.

(c) $\Psi_{S'}(v)\ge\int_{S'}D_v(r_1,\rho)\rho\,d\rho-\mathbb P_{r_1}(\min_{[0,v]}R<r_1/2)\ge0.1v^{-1/2}|S'|_m-2e^{-(r_1/2)^2/(16v)}$ by (b) and the exit
bound with $\rho_-=r_1/2$; $(r_1/2)^2=\frac18$. ∎

### 2.6 Assembly

Let $\tau:=\tau_{r_1}$ for $R$ from $r_0$. Then $\tau=\tau_1+\kappa_c$ with $\kappa_c:=\tau_{r_1}\circ\theta_{\tau_1}$; by the strong Markov property at $\tau_1$ ($R_{\tau_1}=1$),
$\kappa_c$ is independent of $\mathcal F_{\tau_1}$ and distributed as $\tau_{r_1}$ under $\mathbb P_1$; $\tau<\infty$ a.s. by `lem:arrival` and Lemma F3. Put
$$G_{\rm pre}:=\{\mathcal A_{\tau_1}\in[L/\gamma,4L/\gamma]\}\cap\{\kappa_c\le\ell_c\}\in\mathcal F_\tau,\qquad G_{\rm post}:=\{\min_{[\tau,T]}R\ge r_1/2\}.$$
On $G_{\rm pre}$: $R\ge r_1$ on $[\tau_1,\tau]$, so $\mathcal A_\tau\le4L/\gamma+2\kappa_c\le\alpha_*$; and if $\tau<T$ then $\mathcal A_T\ge\mathcal A_{\tau_1}\ge L/\gamma\ge\varphi_0^2$. On
$G_{\rm pre}\cap G_{\rm post}\cap\{\tau<T\}$: $\mathcal A_T\le\alpha_*+8(T-\tau)$. Hence the expectation in (F.1) is at least
$\mathbb E[\mathbf 1_{G_{\rm pre}}\mathbf 1_{\{\tau<T\}}\mathbf 1_{G_{\rm post}}\mathbf 1_S(R_T)(\alpha_*+8(T-\tau))^{-1/2}]$, and the strong Markov property at $\tau$ (with the
$\mathcal F_\tau$-measurable parameter $T-\tau$; $R_\tau=r_1$) gives
$$\mathbb E_{r_0}\big[\mathbf 1_S(R_T)\mathcal A_T^{-1/2};\mathcal A_T\ge\varphi_0^2\big]\ \ge\ \mathbb E_{r_0}\Big[\mathbf 1_{G_{\rm pre}}\mathbf 1_{\{\tau<T\}}\,(\alpha_*+8(T-\tau))^{-1/2}\,\Psi_S(T-\tau)\Big].\tag{F.2}$$

*Blocks.* Let $J_k:=(T-2U_k,T-U_k]$, $0\le k<K$ (disjoint). On $\{\tau\in J_k\}$, $v:=T-\tau\in[U_k,2U_k)\subset[v_{\min},v_{\max}]\subset[8/\gamma,10^{-3}]$, and:

- $(\alpha_*+8v)^{-1/2}\ge(17U_k)^{-1/2}$, since $\alpha_*\le v_{\min}\le U_k$;
- by Lemma F4(c) with $S'=S$ ($\delta\le v^{1/2}/10$): $\Psi_S(v)\ge0.1(2U_k)^{-1/2}|S|_m-2e^{-\gamma^{1/2}/128}\ge0.0353\,U_k^{-1/2}|S|_m$, because
  $0.05(2U_k)^{-1/2}|S|_m\ge0.05\,v_{\max}^{-1/2}0.69\delta\ge0.0034\gamma^{1/4}v_{\min}^{1/2}\ge0.0034\gamma^{-1/4}$ and (G4).

*Arrival mass per block.* Conditioning on $\kappa_c$ (independent of $\mathcal F_{\tau_1}$),
$$\mathbb P(G_{\rm pre}\cap\{\tau\in J_k\})=\int_{[0,\ell_c]}\mathbb P\big(\mathcal A_{\tau_1}\in[\tfrac L\gamma,\tfrac{4L}\gamma],\ \tau_1\in J_k-w\big)\mathbb P_{\kappa_c}(dw)\ge\int_{[0,\ell_c]}\big[\mathbb P(\tau_1\in J_k-w)-2.5s_0^{-\gamma/256}\big]\mathbb P_{\kappa_c}(dw).$$
For $w\in[0,\ell_c]$, $J_k-w$ is an interval of length $\ell=U_k$ starting at $s'=T-2U_k-w\ge T-v_{\max}-\ell_c\ge\frac12$; $2.6\cdot10^4/\gamma\le U_k\le s'/100$;
and it lies in $[T-v_{\max}-\ell_c,T]\subset[T-\sqrt2T\gamma^{-1/2},T]\subset W_0$ by (G1). $\tau_1$ has a density, so Lemma F2 applies:
$\mathbb P(\tau_1\in J_k-w)\ge0.023\gamma^{1/2}U_k/T-1/\Gamma(\mu+1)$. With $\mathbb P(\kappa_c\le\ell_c)\ge\frac12$ (Lemma F3) and (G3) (note
$\gamma^{1/2}U_k/T\ge v_{\min}\ge C_1/\gamma$ as $T\le\gamma^{1/2}$):
$$\mathbb P(G_{\rm pre}\cap\{\tau\in J_k\})\ge\tfrac12\big(0.023-0.01\big)\gamma^{1/2}U_k/T=0.0065\,\gamma^{1/2}U_k/T .$$

*Sum.* By (F.2), each block contributes at least $0.0065\gamma^{1/2}(U_k/T)(17U_k)^{-1/2}\cdot0.0353U_k^{-1/2}|S|_m\ge5.5\cdot10^{-5}\gamma^{1/2}|S|_m/T$. Summing over $k<K$
and inserting in (F.1), with (G2):
$$\frac{\mathbb P(X^{x_0}_T\in B)}{|B|}\ge0.2197\cdot5.5\cdot10^{-5}\,K\,\frac{\gamma^{1/2}}T\ge1.2\cdot10^{-5}\cdot\frac{\log_2\gamma}{4}\cdot\frac{\gamma^{1/2}}T\ge4.3\cdot10^{-6}\,\frac{\gamma^{1/2}\log\gamma}{T}.$$

*From a point to data.* $B$ is open, so by `lem:rep`(d) there is a ball $B'\ni x_0$ with $\mathbb P(X^y_T\in B)\ge0.93\,\mathbb P(X^{x_0}_T\in B)$ for $y\in B'$.
For $\rho_0:=\mathbf 1_{B'}/|B'|$, `lem:rep`(c) gives $\int_BP_T\rho_0=\int\rho_0(y)\mathbb P(X^y_T\in B)dy\ge4\cdot10^{-6}\gamma^{1/2}T^{-1}\log\gamma\,|B|$, hence
$\|P_T\rho_0\|_\infty\ge4\cdot10^{-6}\gamma^{1/2}T^{-1}\log\gamma$. This proves Theorem F1 with $c=4\cdot10^{-6}$. ∎

**Remarks.** (1) Only one dyadic block is needed for Theorem A1's order $\gamma^{1/2}/T$; the factor $\log\gamma$ is the number $K$ of blocks. Each
block contributes the same amount because the arrival density is flat ($\asymp\gamma^{1/2}/T$) on the window of width $\asymp T\gamma^{-1/2}$ (F2), and the
post-arrival factor is $(\text{radial }v^{-1/2})\times(\text{angular }v^{-1/2})$. (2) The lower end $v_{\min}\asymp\gamma^{-1}\log\gamma$ is where the
pre-arrival clock ($\lesssim\gamma^{-1}\log\gamma$, F-A and F3) stops being negligible, and the upper end $v_{\max}=\gamma^{-1/2}$ is (up to $T$) the width
of the arrival window; the count $K\ge\frac14\log_2\gamma$ is far from optimal (the true number of scales is $\approx\frac12\log_2\gamma$).
(3) The lower bound is attained at a target set of angular width $\gamma^{-1/2}$ next to the rim and a single starting radius $(\gamma T/2)^{1/2}$;
this matches the location of the numerical peaks (|x| close to $\gamma^{1/2}$ at $T=2$, target at the rim; hostile E, `rem:Lconst`(c)).

---

## 3. The upper bound for $t\ge1$: proof of Theorem F8

### 3.1 `lem:tail`, re-derived

`lem:tail` (paper, one-pass): *Let $\gamma\ge100$, $a\in[a_1,1)$, $r_0\in(a,1]$, $v_*:=\kappa\gamma^{-1/2}-\sqrt2$, $R_*:=(\gamma/4-1)/v_*$. Then $R_*>1$ and for $t>0$ with
$v_*t>1-a$: $\mathbb P_{r_0}(\tau_a>t)\le\frac{(1-a)v_*}{e^{\gamma/4-1-v_*}-1}+\frac12\exp(-\frac{(v_*t-(1-a))^2}{4t})$.*

I re-derived each step and found it correct: (1) on $[a,1]$, $b\le\sqrt2-\kappa(a-r_1)\le\sqrt2-\kappa\gamma^{-1/2}=-v_*$; on $[1,R_*]$,
$b=-(\gamma/4-1)/r\le-v_*$; $\gamma/4-1-v_*=\gamma/4-\frac{1+r_1}2\gamma^{1/2}+\sqrt2-1>0$ for $\gamma\ge100$, so $R_*>1$. (2) With the scale function $s'=1/m$
and $m$ decreasing on $[a,R_*]$: $s(r_0)-s(a)\le(r_0-a)/m(r_0)$ and $s(R_*)-s(a)\ge\int_{r_0}^{R_*}e^{v_*(r-r_0)}dr/m(r_0)$, so
$\mathbb P_{r_0}(\tau_{R_*}<\tau_a)\le(1-a)v_*/(e^{v_*(R_*-1)}-1)$ and $v_*(R_*-1)=\gamma/4-1-v_*$. (3) Up to $\tau_a\wedge\tau_{R_*}$, $R\le\tilde R:=r_0-v_*t+\sqrt2\beta_t$;
so $\{\tau_a>t\}\subset\{\tau_{R_*}<\tau_a\}\cup\{\sqrt2\beta_t>v_*t-(1-a)\}$ and `lem:BM`(a) applies. **[proved]**

### 3.2 Hitting-time densities on $[\frac1{16},\infty)$ and $[\frac18,\infty)$

**Lemma F5.** Let $\gamma\ge100$, $a\in[a_1,1)$ and $r_0\in(a,1]$. The law of $\tau_a$ under $\mathbb P_{r_0}$, restricted to $[\frac1{16},\infty)$, has a density at most
$C_5:=\sup_{\gamma'\ge100}\varepsilon_5(\gamma')<\infty$, where
$$\varepsilon_5(\gamma):=\bar M\Big[\frac{0.2929\,v_*}{e^{\gamma/4-1-v_*}-1}+\frac12\exp\Big(-\frac{(0.0609\,v_*-0.2929)^2}{0.2436}\Big)\Big],\qquad\bar M=0.0915\gamma^2 .$$
**[proved]** (finiteness is proved; the value is **[numerical]**: $C_5\approx1351$, attained near $\gamma\approx308$, §5.)

*Proof.* Let $\ell=16\gamma^{-2}\le0.0016$, $t\ge\frac1{16}$, $A\subset[t,t+\ell]$ Borel. Exactly as in the first step of the proof of `prop:iii` (Markov property at
$t-\ell$, `lem:Girsanov` at the point $R_{t-\ell}>a$, and `lem:lag` on $A-(t-\ell)\subset[\ell,2\ell]$; valid for every $a\ge r_1$, $r_0>a$):
$\mathbb P_{r_0}(\tau_a\in A)\le\bar M|A|\,\mathbb P_{r_0}(\tau_a>t-\ell)\le\bar M|A|\,\mathbb P_{r_0}(\tau_a>t_\flat)$, $t_\flat:=0.0609\le t-\ell$. Apply §3.1 at $t_\flat$:
$1-a<0.2929$ and $v_*\ge v_*(100)\ge7.12$, so $v_*t_\flat\ge0.433>1-a$; and $v_*t_\flat-(1-a)\ge0.0609v_*-0.2929>0$. This gives
$\mathbb P_{r_0}(\tau_a>t_\flat)\le\varepsilon_5(\gamma)/\bar M$. Covering $[\frac1{16},\infty)$ by intervals of length $\ell$ gives the density bound. Finally $\varepsilon_5$ is
continuous on $[100,\infty)$ and tends to $0$ (the exponent in the second term is $\ge0.011\gamma-C\gamma^{1/2}$, and $\bar M$ is polynomial), so $C_5<\infty$. ∎

**Lemma F6.** Let $\gamma\ge100$, $a\ge a_1$, $r_0>a$. The law of $\tau_a$ under $\mathbb P_{r_0}$, restricted to $[\frac18,\infty)$, has a density at most
$$A_\flat(\gamma):=10.48\,\gamma^{1/2}+C_5\ \le\ C_6\,\gamma^{1/2}\qquad(C_6:=10.5+C_5/10;\ \text{note }16C_F\le10.48).$$
**[proved]**

*Proof.* If $a\ge1$: `cor:arrivaldensity`(b) gives $C_F\gamma^{1/2}/s\le8C_F\gamma^{1/2}$ on $[\frac18,\infty)$. If $a<1$ and $r_0\le1$: Lemma F5. If $a<1<r_0$:
$\tau_a=\tau_1+\sigma$ with $\sigma\perp\tau_1$, $\sigma\overset d=\tau_a$ under $\mathbb P_1$ (strong Markov at $\tau_1$, as in the proof of `lem:densitya`). For Borel
$B\subset[\frac18,\infty)$, $\{\tau_1+\sigma\in B\}\subset\{\tau_1+\sigma\in B,\tau_1\ge\frac1{16}\}\cup\{\tau_1+\sigma\in B,\sigma\ge\frac1{16}\}$. Conditioning on $\sigma$ and using
`cor:arrivaldensity`(a) on $[\frac1{16},\infty)$ (density $\le16C_F\gamma^{1/2}$) bounds the first by $16C_F\gamma^{1/2}|B|$; conditioning on $\tau_1$ and using Lemma F5
with the start $1\in(a,1]$ bounds the second by $C_5|B|$. ∎

(Lemma F6 also replaces `lem:densitya` — whose case $a<1<r_0$ has had no blind reconstruction — wherever the latter is used on $[\frac12,\infty)$.)

### 3.3 Proposition F7 (the radial bound from time $\frac14$)

**Proposition F7.** For $\gamma\ge100$, $t\ge\frac14$ and all $r_0,r>0$:
$$D_t(r_0,r)\le K_\flat(\gamma):=\max\{640\pi,\ 82.3+21.9\,A_\flat(\gamma)^{1/2}\}\le C_7\gamma^{1/4}.$$
Consequently the radial part satisfies $\sup_{t\ge1/4}\|P_t\|^{\rm rad}_{1\to\infty}\le k_\flat:=K_\flat/(2\pi)$ (as in `lem:radial`). **[proved]** This answers the
question of `rem:Ltimes` ("we do not know whether Theorem I holds for $t\ge\frac12$"): it does, even for $t\ge\frac14$, with the same order $\gamma^{1/4}$.

*Proof.* Follow the six cases of the proof of `eq:globalkernel`:
Case 1 ($r\le r_1/2$): the argument uses `prop:C` at a time $t-\varepsilon\ge\frac18$; for $t\ge\frac14$ take $\varepsilon<t-\frac18$: $D_t\le640\pi$.
Case 2 (reduction by `eq:inward`): unchanged.
Case 3: `thm:F` with $t\ge\frac14$, $r\ge r_1/2$: $D_t(r,r)\le64+16\sqrt2\le86.7$.
Case 4 ($r\ge a_1$, $r_0>r$): `lem:target` (all $t$) and Lemma F0 with Lemma F6 ($[t/2,t)\subset[\frac18,\infty)$):
$D_t\le16+4\sqrt2(2\sqrt2+2A_\flat^{1/2})=32+11.32A_\flat^{1/2}$.
Case 5: $e^{1/4}\cdot86.7\le111.4$ by `cor:offdiag` and Case 3.
Case 6: (Cζ), `eq:firstpassage` at $a_1$ and Lemma F0 with Lemma F6 at the level $a_1$:
$D_t\le e^{1/4}(40+8.5(2\sqrt2+2A_\flat^{1/2}))\le82.3+21.9A_\flat^{1/2}$.
The maximum is $K_\flat(\gamma)$ (note $A_\flat\ge104.8$, so $82.3+21.9A_\flat^{1/2}\ge111.4$, and $32+11.32x\le82.3+21.9x$). With $C_5\le1.4\cdot10^3$ (§5) one may take
$C_7=640$ for all $\gamma\ge100$; only finiteness matters. ∎

### 3.4 Theorem F8

**Theorem F8.** There is an absolute $C$ with $\|P_t\|_{1\to\infty}\le C\gamma^{1/2}\log\gamma$ for all $\gamma\ge100$, $t\ge1$. **[proved]**

*Proof.* We run the proof of `thm:L` at the time $1$ instead of $2$, with the radial bound $k_\gamma$ (valid for times $\ge1$) replaced by $k_\flat$ of Prop. F7
(valid for times $\ge\frac14$), `lem:densitya` replaced by Lemma F6, and every intermediate time halved or adapted as listed. Constants $C$ are
absolute and may change from line to line.

*Reduction.* Step 0 of `thm:Lold` with $1$ in place of $2$ (the argument is identical: $X^x_{t-1}\ne0$ a.s. and the Markov property) reduces the claim to
$\mathbb P(X^z_1\in E)\le M|E|$ for all $z\ne0$, Borel $E$, with $M\le C\gamma^{1/2}\log\gamma$. As in `thm:L`, we may assume $E\subset\{|y|<r_1/2\}$, or
$E\subset\{|y|\ge\gamma^{1/4}\}$, or $E\subset\{|y|\in J\}$ for a level–shell pair $(a,J)$ (so $a_1\le a\le\gamma^{1/4}$). Let $r_0:=|z|$.

*Targets near the origin.* `prop:C` with $\delta=r_1/2$ at the time $\frac12\ge\frac18$, applied to $\rho_1:=p_{1/2}(z,\cdot)$: $p_1(z,\cdot)\le320$ a.e. on $B_{r_1/2}$.

*Far starts, $r_0>4\gamma^{1/2}$* (so $r_0>40$, $\gamma<r_0^2/16$). Steps 3–6 of `thm:Lold` at the time $1$ with $s=\frac34$:
Step 3′: with $\Delta':=\sup_{0\le v\le u\le3/4}(\beta_u-\beta_v)$, the same last-passage argument gives $R^*_{3/4}\le r_0+\sqrt2\Delta'$, so
$\vartheta(\mathcal A_{3/4})\le1+\sqrt{4\pi/3}\,(r_0+\sqrt2\Delta')$, and $\mathbb E\Delta'\le4\sqrt{3/4}\le3.47$. The first inequality of `thm:domination` ($s=\frac34$, $t=1$),
Prop. F7 at the time $\frac14$ for the $\Delta'$ term, and Chapman–Kolmogorov ($\mathbb ED_{1/4}(R_{3/4},r)=D_1(r_0,r)$) give, for a.e. $y$,
$p_1(z,y)\le\frac1{2\pi}[(1+2.05r_0)D_1(r_0,|y|)+10.1K_\flat]$.
Step 4′: $p':=\mathbb P(\tau_{r_0/4}<1)\le\mathbb P(\tau_{r_0/4}<2)\le e^{-r_0^2/21}$ (Step 4 of `thm:Lold`).
Step 5′: $(1+2.05r_0)D_1(r_0,r)\le C\gamma^{1/4}$ for $r\ge r_1/2$ ($1+2.05r_0\le2.1r_0$): (a) $r\ge r_0$: second bound of `cor:offdiag` at $v=1$:
$D_1(r_0,r)\le8/(rr_0)+4/r_0$, product $\le9$. (b) $r_0/4\le r<r_0$: `lem:target` at $t=1$, `cor:arrivaldensity`(b) on $[\frac12,1)$ ($r>\gamma^{1/2}\ge1$),
`lem:bathtub`: $D_1\le128/r_0^2+(16/r_0)(\sqrt2+2(2C_F)^{1/2}\gamma^{1/4})$, product $\le C\gamma^{1/4}$. (c) $a_1\le r<r_0/4$: `lem:target`, `lem:bathtubmass`
($t=1$, $P=p'$) with the density bound $\bar M\le0.0915\gamma^2$ on $[\frac14,\infty)$ (first step of `prop:iii`) or $2C_F\gamma^{1/2}$ ($r\ge1$): product
$\le Cr_0^3e^{-r_0^2/42}\le C$. (d) $r_1/2\le r<a_1$: `eq:firstpassage` at $a_1$, (Cζ), `lem:bathtubmass`, continuity: product $\le C$.
Step 6′: $p_1(z,\cdot)\le\max\{320,C\gamma^{1/4}\}$ a.e. For the rest let $r_0\le4\gamma^{1/2}$.

*Large targets, $E\subset\{|y|\ge\gamma^{1/4}\}$.* Let $r\ge\gamma^{1/4}$ ($r\ge3.16$, $r/2\ge1$). Claim: $D_{1/4}(\rho,r)\le22.7$ for all $\rho>0$. If $\rho>r$:
`cor:arrivaldensity`(b) bounds the density of $\tau_r$ on $[\frac18,\frac14)$ by $8C_F\gamma^{1/2}$; `lem:target` and Lemma F0 at $t=\frac14$ give
$D_{1/4}\le8/r^2+(4/r)(2\sqrt2+2(8C_F)^{1/2}\gamma^{1/4})\le0.8+3.6+18.3$. If $\rho=r$: `thm:F`, $8/r^2+8/r\le3.4$. If $r/2<\rho<r$: `cor:offdiag` (second bound,
$v=\frac14$), $\le2\cdot3.4$. If $\rho\le r/2$: $H(\rho)\ge H(r)+\frac\gamma4\log2$ and Prop. F7: $D_{1/4}(\rho,r)=e^{H(r)-H(\rho)}D_{1/4}(r,\rho)\le2^{-\gamma/4}K_\flat\le1$.
Then `thm:domination` (first inequality, $s=\frac34$, $t=1$) and `lem:moment`: $p_1(z,y)\le\frac{22.7}{2\pi}(12.2+2.06r_0)\le C\gamma^{1/2}$ a.e. on $E$.

*Shell targets, $r_0<2a$.* `thm:domination` (first inequality, $s=\frac34$) with Prop. F7 at time $\frac14$ and `lem:moment`:
$p_1(z,\cdot)\le k_\flat(12.2+2.06\cdot2\gamma^{1/4})\le C\gamma^{1/2}$ a.e.

*Shell targets, $2a\le r_0\le4\gamma^{1/2}$: two clocks at the time 1.* Let $b:=2\max\{a,1\}$, $h(\rho):=\int\mathbf 1_E(\rho e^{i\theta})d\theta$ ($\|h\|=|E|$), and
$\Phi_h$ as in `lem:circle`. By `lem:skew` with $s=t=1$, $\mathbb P(X^z_1\in E)\le\frac1{2\pi}\mathbb E_{r_0}[\vartheta(\mathcal A_1)h(R_1)]$, and `eq:twoclock` holds with $2$
replaced by $1$ (same proof). Put $G:=\{R^*_{1/4}\le2r_0\}\in\mathcal F_{1/4}$, $\alpha_0:=1/(16r_0^2)$. The events $G^c$, $\{\tau_a<\frac14\}$, $G\cap\{\frac14\le\tau_a<1\}$
cover $\{\tau_a<1\}$.
(i) $G^c$: $\vartheta(\mathcal A_1)\le\vartheta(\mathcal A_{1/4})$; Markov at $\frac14$ and Prop. F7 at the time $\frac34$ give $\le2\pi k_\flat\mathbb E[\vartheta(\mathcal A_{1/4});G^c]\|h\|$.
$\mathcal A_{1/4}\ge\frac14(R^*_{1/4})^{-2}$ and `lem:moment` give $\mathbb E\vartheta(\mathcal A_{1/4})^2\le2+8\pi(\sqrt2+\sqrt{r_0^2+3})^2\le Cr_0^2$; $G^c\subset\{\tau_{2r_0}\le\frac14\}$, so
$\mathbb P(G^c)\le\varepsilon(\gamma,\frac14)$ (`lem:upcross`, $c=r=r_0\ge2a_1>1$). Cauchy–Schwarz: contribution $\le Ck_\flat r_0\gamma e^{-\gamma/16}\|h\|\le C\|h\|$.
(ii) $\{\tau_a<\frac14\}\in\mathcal F_{\tau_a}$: contribution $\le\sup\{\Phi_h(v,0):\frac34<v\le1\}$; Markov at $v-\frac14\in(\frac12,\frac34]$, Prop. F7 at time $\frac14$, `lem:moment`:
$\Phi_h(v,0)\le2\pi k_\flat(12.2+2.52a)\|h\|\le C\gamma^{1/2}\|h\|$ (as $a\le\gamma^{1/4}$, $k_\flat\le C\gamma^{1/4}$).
(iii) $\Omega_2:=G\cap\{\frac14\le\tau_a<1\}\in\mathcal F_{\tau_a}$; on it $\mathcal A_{\tau_a}\ge\mathcal A_{1/4}\ge\alpha_0$. By `eq:twoclock`, monotonicity of $\Phi_h$ in $\alpha$, and Lemma F6
on $[\frac14,1)$: contribution $\le A_\flat(\gamma)\int_0^{3/4}\Phi_h(v,\alpha_0)dv$. Apply `eq:circle` with $V=\frac34$, $\alpha=\alpha_0$: $V/(b^2\alpha_0)=12r_0^2/b^2\in[1,48\gamma]$ (the
same value as in `prop:twoclock`), so $\operatorname{arcsinh}\le\frac12\log(432\gamma)$; $J_a(\frac34)\le J_a(\frac32)\le37.9$; $b/a^2\le4$, $b/a\le2\sqrt2$;
$\vartheta(\alpha_0)\le1+4\sqrt\pi r_0\le1+28.4\gamma^{1/2}$; $\mathbb P_a(\tau_b<\frac34)\le\varepsilon(\gamma,\frac34)$. Hence $\int_0^{3/4}\Phi_h(v,\alpha_0)dv\le C\log\gamma\,\|h\|$
($\gamma^{5/2}e^{-\gamma/8}$ bounded), and the contribution is $\le C\gamma^{1/2}\log\gamma\,\|h\|$.
Altogether $\mathbb P(X^z_1\in E)\le C\gamma^{1/2}\log\gamma\,|E|$.

All cases give $M\le C\gamma^{1/2}\log\gamma$ for $\gamma\ge100$. ∎

**Corollary F9.** For $\gamma\ge\gamma_0$ and $t\in[1,2]$: $2\cdot10^{-6}\gamma^{1/2}\log\gamma\le\|P_t\|_{1\to\infty}\le C\gamma^{1/2}\log\gamma$ (lower bound: Theorem F1
at $T=t\le2$ gives $\ge4\cdot10^{-6}\gamma^{1/2}\log\gamma/t$; upper bound: Theorem F8). Hence $N(\gamma,1)\asymp N(\gamma,2)\asymp\gamma^{1/2}\log\gamma$, and for every
$T\in[1,2]$, $\log N(\gamma,T)/\log\gamma=\frac12+O(\log\log\gamma/\log\gamma)$. **[proved]**

**Remark (the route of `rem:route`).** There, $t'_{13}=c^{-1}\log(\pi K_*^2/(2\sigma))$ for any $K_*$ with $\|\rho(\cdot,t)\|_\infty\le K_*\|\rho_0\|_1$ for all data and
$t\ge1$. Every such $K_*$ satisfies $K_*\ge\|P_1\|_{1\to\infty}\ge4\cdot10^{-6}\gamma^{1/2}\log\gamma$ (F1 at $T=1$), and $K_*=C\gamma^{1/2}\log\gamma$ is admissible
(F8, from the time $1$, so the grant "the argument runs from the time 2" of `rem:route` is no longer needed). Hence on this route
$$c^{-1}\big(\log\gamma+2\log\log\gamma+\log\sigma^{-1}-C'\big)\le t'_{13}\le c^{-1}\big(\log\gamma+2\log\log\gamma+\log\sigma^{-1}+C'\big)$$
with an absolute $C'$, for $\gamma\ge\gamma_0$: the coefficient of $\log\log\gamma$ on this route is exactly $2/c$. **[proved]** (A statement about the route only,
not about Q2(b) itself.)

---

## 4. Relation to the open items of version 5

- `prob:exponent` asks three questions: is $N(\gamma,2)\ge c\gamma^{1/2}\log\gamma$; what are the orders of $N(\gamma,1)$ and $N(\gamma,T)$, $1<T<2$; is
  $N(\gamma,1)\le C\gamma^{1/2}\log\gamma$. Answers: yes (F1); all are $\asymp\gamma^{1/2}\log\gamma$ (F9); yes (F8).
- The paragraph after `prob:exponent` says a lower bound $\gamma^{1/2}\log\gamma$ "would need matching lower bounds for all three [factors], for starts at
  distance of order $\gamma^{1/2}$", none of which was proved. Here: the hitting density (Lemma F2, with Theorem J's identification), the angular factor
  after the hit (Step 1 with Lemmas F-A and F3: the clock at the hit is $\le14\gamma^{-1}\log\gamma$ and grows by at most $8v$ afterwards), and the radial factor
  next to the circle (Lemma F4).
- `rem:Lnew`(d) (obstruction for $1<T\le\frac32$: hits with $\tau_a\in[T-1,\frac12)$ are covered neither by `lem:densitya` nor by part (ii)) is removed by
  splitting at $\frac14$ instead of $\frac12$: part (ii) then needs the radial bound at the time $\frac14$ (Prop. F7) and part (iii) the density on $[\frac14,\infty)$ (Lemma F6).
- `rem:Ltimes` ("we do not know whether Theorem I holds for $t\ge\frac12$"): it holds for $t\ge\frac14$ (Prop. F7). Its conditional consequence
  ($C\gamma^{3/4}$ for $t\ge1$) and the bound $C\gamma$ of `eq:CL` for $t\ge1$ are superseded by F8.
- `lem:densitya`, case $a<1<r_0$ (two audits, no blind reconstruction): Lemma F6 gives an independent proof of the weak form, on the larger interval
  $[\frac18,\infty)$, from `cor:arrivaldensity`(a), `lem:Girsanov`, `lem:lag` and `lem:tail` (re-derived in §3.1). Theorem E's proof can use F6 instead.

## 5. Numerics [numerical] (evidence only)

Script `code_F/check_F.py` (one thread, total run time about 2 s); outputs `code_F/out_check_234.txt`, `code_F/out_check_15.txt`.

| check | result |
|---|---|
| Lemma F3: $\gamma f(1)=\gamma\,\mathbb E_1\tau_{r_1}$ by nested quadrature, $\gamma=10^2,\dots,10^8$ | $2.08,\ 3.09,\ 4.21,\ 5.36,\ 6.50,\ 7.65,\ 8.81$; ratio to $\log\gamma$: $0.45$–$0.48$ (bound used: $2$; proved bound $0.8285\log\gamma+1.67$) |
| Lemma F2(a): $\min xg_\mu(x)/\sqrt\mu$ over $\mu-\sqrt\mu\le x\le\mu+\sqrt\mu$, $\mu=250,\dots,10^8$ | $0.2366$–$0.2420$ (bound used: $0.1467$; limit $(2\pi e)^{-1/2}=0.2420$) |
| Lemma F5: $C_5=\sup_{\gamma\ge100}\varepsilon_5(\gamma)$ (grid on $[100,10^5]$; $\varepsilon_5\to0$ beyond) | $\approx1351$ at $\gamma\approx308$; $\varepsilon_5(100)=422$, $\varepsilon_5(3000)=6\cdot10^{-6}$ |
| Theorem F1: first $\log_{10}\gamma$ (grid step $0.25$) where (G2), (G3), (G4) hold | $26.25$, $2$, $6.25$ (so $\gamma_0\approx10^{26.5}$ with the constants of §2; not optimized) |
| Lemma F4: $\sqrt v\,D_v(r_1,\rho)$, $\rho\in[r_1-\sqrt v/10,r_1]$, $\gamma=10^4,10^5$, $v\in[8/\gamma,10^{-3}]$ (backward-Euler radial scheme of `code_blind_D`) | $0.71$–$0.82$ (bounds proved: $0.1$ off-diagonal, $0.112$ diagonal; reflected-Brownian value $1/(r_1\sqrt\pi)=0.80$) |

*Consistency with earlier numerics.* (a) Point-data peaks at the time $1$ (constructor A §8.1, paper `tab:peaks`): $0.088,0.094,0.102,0.111,0.120,0.130,0.140$
times $\gamma^{1/2}$ for $\gamma=10^3,3\cdot10^3,\dots,10^6$; the increments per half-decade are $0.006$–$0.010$, i.e. growth like $a+b\log\gamma$ with
$b\approx0.005$–$0.009$, as F1/F9 predict (a pure $\gamma^{1/2}$ law would be flat). (b) At $t=2$, $\gamma\le1600$, the values $0.057,0.054,0.055$ (times
$\gamma^{1/2}$) are flat. This does not contradict F1, which is asymptotic. Heuristically, the logarithm counts the $e$-folds between the
clock scale $v_{\rm lo}\approx\gamma^{-1}\log(\gamma T/2)$ and the window $v_{\rm hi}\approx\sqrt2T\gamma^{-1/2}$. At $T=2$ that range is about $1.8$ $e$-folds at
$\gamma=100$ and $2.7$ at $\gamma=1600$, so the log term is expected to change by only about $10\%$ of the total there, which is comparable to other
finite-$\gamma$ effects (e.g. the skewness of the $\Gamma(\mu)$ law at $\mu=12.5$). No numerical claim is made about $t=2$.

*Heuristic for the constant (no claim).* Replacing each factor in §2 by its asymptotic value gives
$\|P_1\|_{1\to\infty}\gtrsim(1+o(1))\gamma^{1/2}\log\gamma/(16\pi^{3/2})$, which is the constant of `conj:rates`. The factors are: the peak arrival density
$\gamma^{1/2}/(4\sqrt\pi T)$ (Lemma F2(a) at $x=\mu$), the rim kernel $D_v(r_1,r_1)\approx1/(r_1\sqrt{\pi v})$ (reflected Brownian motion; cf. the table), and the
angular density $(4\pi\cdot2v)^{-1/2}$ ($R\approx r_1$ after the hit). They are integrated over $v$ with $\int dv/v\approx\frac12\log\gamma$. Making this rigorous
requires a sharp form of Lemma F4(a), $D_v(r_1,r_1)\ge(1-o(1))/(r_1\sqrt{\pi v})$ uniformly for $\gamma^{-1}\log^2\gamma\le v\le\gamma^{-1/2}$. That is not proved here.

## 6. What is not proved; the next missing lemma

Both targets are reached. The following remain open:

1. **Decay in $T$ for $T>2$** (upper half of `conj:rates` for general $T$). The proof of F8 run at a time $T\in[2,\gamma^{1/2}]$ gives only $C\gamma^{1/2}\log\gamma$. The
   main term (iii) would decay, since the hitting density on $[T/4,\infty)$ is $\le C\gamma^{1/2}/T+C$ (`cor:arrivaldensity`(b), Lemma F5). The terms that do
   not decay are those using the global radial bound $K_\flat\asymp\gamma^{1/4}$: the domination cases, part (ii) and the far starts. The smallest missing
   statement I can isolate is the radial half of `conj:rates`: *$\sup_{t\ge T}\sup_{r_0,r}D_t(r_0,r)\le C(\gamma^{1/4}T^{-1/2}+1)$ for $1\le T\le\gamma^{1/2}$.*
   Evidence for: integrating the arrival density $C_F\gamma^{1/2}/T$ (Theorem J) against the rim kernel $\lesssim v^{-1/2}$ over the window $v\lesssim T\gamma^{-1/2}$ gives
   $\gamma^{1/4}T^{-1/2}$ (heuristic only; no numerics were run for it in this pass). Against: none known. Note the additive $+1$ is necessary: the radial process has a finite
   invariant measure, so $D_t\to e^{H(r)}/\int m$, and this limit is of order $1$ on the plateau. Even with this statement, part (ii) needs a separate argument
   (the angular factor $\mathbb E_a\vartheta$ is $O(1+a/\sqrt T)$), so the $T$-decay is **not** reduced to it. Status: open, not attempted.
2. **The constant $c_*=1/(16\pi^{3/2})$.** Lower half: see the heuristic in §5 (needs a sharp rim kernel). Upper half: needs sharp constants in
   `lem:circle`, Theorem J and the domination steps. Open.
3. **Q2(b)** (KNRY Remark 6.3 itself): unchanged. The remark in §3.4 pins down the route of `rem:route` exactly. It says nothing about other routes.

## 7. Novelty remarks

- Theorem F1 is the first lower bound in this project that carries the logarithm. It confirms that the three-factor mechanism of `rem:Lnew`(c) is real,
  and it identifies $\log\gamma$ as the number of dyadic scales of the time since arrival at the rim. In particular `lem:circle` is sharp up to constants.
- Lemma F2 is a lower bound for the arrival density in the arrival window. It complements Theorem J and shows that Theorem J is sharp there.
- Lemma F-A rests on the exact identity $\mathcal A_{\tau_1}=\frac2\gamma(\log|x|^2+2\sqrt2N_{\tau_1})$, with $\langle N\rangle_{\tau_1}=\mathcal A_{\tau_1}$, for the angular clock before arrival. The pre-arrival
  clock $\approx\frac2\gamma\log(\gamma T/2)$ sets the lower end of the scale range. This explains the $\log(\gamma T^2)$ of `conj:rates` heuristically: the number of
  scales is $\log\big(T\gamma^{-1/2}/(\gamma^{-1}\log(\gamma T))\big)\approx\frac12\log(\gamma T^2)$.
- Proposition F7 answers the question of `rem:Ltimes`. Lemma F6 is a second, independent route to the weak form of `lem:densitya`.
- Literature: I know of no published statement of these bounds. KNRY Remark 6.3 (problem N178) remains open as stated. The results here concern the model
  potential of the project (NOTE §2).

## 8. Ledger

| # | statement | status | depends on |
|---|---|---|---|
| F0 | bathtub on $[t/2,t)$ | proved (= constructor D L4.2) | — |
| F-A | $\mathbb P(\mathcal A_{\tau_1}\notin[L/\gamma,4L/\gamma])\le2.5s_0^{-\gamma/256}$ | proved | `lem:arrival`, DDS |
| F2 | $\mathbb P(\tau_1\in[s',s'+\ell])\ge0.023\gamma^{1/2}\ell/s'-1/\Gamma(\mu+1)$ in the window | proved | (BESQ), Theorem J |
| F3 | $\mathbb E_1\tau_{r_1}\le2\gamma^{-1}\log\gamma$ | proved; quadrature agrees [numerical] | Dynkin |
| F4 | $D_v(r_1,\rho)\ge0.1v^{-1/2}$; killing bound | proved; scheme agrees [numerical] | (D1), (FP′), `lem:capture` proof |
| **F1** | $\|P_T\|_{1\to\infty}\ge c\gamma^{1/2}T^{-1}\log\gamma$, $1\le T\le\gamma^{1/2}$, $\gamma\ge\gamma_0$ | **proved** | F-A, F2–F4, `lem:skew`, `lem:rep` |
| — | `lem:tail` | re-derived, proved | `eq:b2`, scale function, `lem:BM` |
| F5 | density of $\tau_a$ on $[\frac1{16},\infty)$ $\le C_5$ ($a<1$, $r_0\le1$) | proved ($C_5\approx1351$ [numerical]) | `lem:Girsanov`, `lem:lag`, `lem:tail` |
| F6 | density of $\tau_a$ on $[\frac18,\infty)$ $\le10.48\gamma^{1/2}+C_5$ | proved | F5, `cor:arrivaldensity` |
| F7 | $D_t\le K_\flat\le640\gamma^{1/4}$ for $t\ge\frac14$ | proved | F0, F6, `eq:globalkernel` cases, `prop:C`, `thm:F` |
| **F8** | $\|P_t\|_{1\to\infty}\le C\gamma^{1/2}\log\gamma$, $t\ge1$, $\gamma\ge100$ | **proved** | F6, F7, proofs of `thm:L`, `thm:Lold`, `prop:twoclock` |
| **F9** | $\|P_t\|_{1\to\infty}\asymp\gamma^{1/2}\log\gamma$ for every $t\in[1,2]$ | **proved** | F1, F8 |
| — | route of `rem:route`: $t'_{13}=c^{-1}(\log\gamma+2\log\log\gamma+\log\sigma^{-1})+O(1)$ | proved | F1, F8, `rem:route` |
| — | constant $1/(16\pi^{3/2})$ | heuristic only (no claim) | sharp F4(a) missing |
| — | $T$-decay for $T>2$ | open, not attempted | §6.1 |
| — | flat $t=2$ numerics for $\gamma\le1600$ vs F1 | no conflict (asymptotic regime), [numerical] | §5 |
| — | no item failed in this pass | — | — |
