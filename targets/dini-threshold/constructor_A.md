Curated by Paata Ivanisvili

**STATUS: PROVED** Theorem D is proved with an explicit modulus, and so is Corollary D′. The stretch B6 is **not claimed**: it is
reduced to a frozen-coefficient estimate (Lemma W), and Lemma W is false in general (proved, Proposition WF).

Summary.
- **Theorem D [proved].** Take any bounded self-adjoint $A$ and any $\gamma<1$, and let $\mathcal G\in C^1$ with $\mathcal G(0)=0$,
  $\sup\|D\mathcal G\|\le\gamma$, and $D\mathcal G$ Dini continuous on bounded sets. Then every bounded weak solution of
  $(Ax)'=-x+\mathcal G(x)$ is $C^1$ on $(0,\infty)$. Its local modulus is
  $\|x'(t)-x'(s)\|\le C\int_0^{L|t-s|^{1/2}}\omega_R(r)\frac{dr}r+C|t-s|^{\theta/2}$ for every $\theta<1$ (a sharper form is in §1). Only a Dini
  modulus along the trajectory is used.
- **The planner's weak point holds.** The weak point was an interior estimate for the frozen homogeneous equation, uniform in $A$
  and without commutation. The kernel $K$ of $(i\omega A+I-P_0)^{-1}$ satisfies the exact identity $K'(t)A=-K(t)(I-P_0)$ for $t\ne0$. This
  moves $A$ off the unknown and gives $\sup_{|t-t_0|\le r/2}\|v'\|\le C r^{-2}\inf_q\|v-q\|_{L^1(W_r(t_0))}$ (Lemma I). An $L^2$ Campanato
  iteration then closes with the Dini sum. Only Plancherel is needed, not $L^p$ theory.
- **Corollary D′ [proved].** If $D\mathcal G$ is $\alpha$-Hölder with $0<\alpha<1$, then $x'$ is locally $\alpha$-Hölder. This is the endpoint
  that item (vii) left open.
- **Proposition Cm [proved].** If $D\mathcal G(x(t))$ commutes with $A$, solutions are locally Lipschitz with no modulus assumed.
- **Claim S, sharpness against example (v) [proved].** At the singular point of (v), the modulus of $D\mathcal G$ along the curve is of
  exact order $(\log\frac1r)^{-1/2}$. It is neither Dini nor square-Dini, and no $\mathcal G$ realizing that curve has a Dini modulus
  along it.
- **B6 [not claimed].** Proposition B6-cond [conditional on Lemma W]: square-Dini together with Lemma W gives Lipschitz solutions.
  Lemma W, a weighted square-function bound for the frozen kernel uniform in $A$, is [proved] for $P_0=0$. Proposition WF
  [proved]: Lemma W is false for every $\gamma\in(0,1)$. For a Hilbert-type coupling of $2N$ well-separated scales its constant is at
  least $\frac{1}{4(1+\gamma)}[1+\frac{\gamma^2}{\pi^2}(\log(2N+1)-1)^2]$. The reason is that it controls a triangular truncation of $P_0^*$, which is
  unbounded. This is in line with McIntosh's abstract Kato counterexample, and numerics agree. So this route cannot give B6. Remark S′
  [conditional]: within the type-(v) examples with variable amplitudes, the solution is Lipschitz exactly when the modulus at the
  singular point is square-Dini.
- **Literature.** Theorem D and Corollary D′: NEW AS FAR AS WE CAN TELL; the Hölder endpoint may be reachable from Bu (2015) and
  Arendt–Batty–Bu (2004). B6: OPEN AS FAR AS WE CAN TELL.

# Constructor A — dini-threshold (N180, twelfth pass, reserve R1): a Dini modulus of $D\mathcal G$ forces $C^1$ solutions

Timestamps (Pacific, from `TZ=America/Los_Angeles date`): started Mon Dec 21 11:08 PST 2026 (reading); folder and file created
Mon Dec 21 11:33 PST 2026; checkpoint (sections 0–3 saved) Mon Dec 21 11:35 PST 2026; status checkpoint (all sections 0–11
written, Theorem D proved, B6 not claimed) Mon Dec 21 11:58 PST 2026; Proposition WF (Lemma W fails, proved) added and final
version saved Mon Dec 21 12:11 PST 2026.

## 0. Setting, conventions, imported facts

$\mathbb H$ is a real separable Hilbert space, $\mathbb H_{\mathbb C}$ its complexification; real operators are extended
complex-linearly (norms unchanged). $A$ is bounded self-adjoint, nothing else. A *weak solution* is
$x\in L^2_{loc}((0,\infty);\mathbb H)$ with $Ax\in H^1_{loc}$ and $(Ax)'=-x+\mathcal G(x)$ a.e.; *bounded* means
$x\in L^\infty$. Fourier transform $\hat u(\omega)=\int u(t)e^{-i\omega t}dt$; for bounded measurable
$m:\mathbb R\to\mathcal L(\mathbb H_{\mathbb C})$, $T_mu:=\mathcal F^{-1}(m\hat u)$ on $L^2(\mathbb R;\mathbb H_{\mathbb C})$. For $t_0\in\mathbb R$,
$r>0$: $W_r(t_0):=(t_0-r,t_0+r)$, $W_r:=W_r(0)$. A *modulus of continuity* is a nondecreasing $\omega:[0,\infty)\to[0,\infty)$; it
is *Dini* if $\int_0^1\omega(r)\,dr/r<\infty$ (this forces $\omega(0+)=0$).

**Hypothesis (C$^1_\gamma$).** $\mathcal G\in C^1(\mathbb H;\mathbb H)$ (Fréchet, $D\mathcal G$ continuous in operator norm),
$\mathcal G(0)=0$, $\sup_z\|D\mathcal G(z)\|\le\gamma$.

**Hypothesis (Dini).** For every $R>0$ there is a Dini modulus $\omega_R$ with
$\|D\mathcal G(u)-D\mathcal G(v)\|\le\omega_R(\|u-v\|)$ for $\|u\|,\|v\|\le R$. (Replacing $\omega_R$ by $\min\{\omega_R,2\gamma\}$ we may
assume $\omega_R\le2\gamma$.)

Imported, verified statements (sheet item (vii); `paper/nonsmooth-decay/main.tex`; audit record
`targets/nonsmooth-decay/AUDIT.md`):

- **(H)** [paper Lemma `lem:NZH1`; constructor B Lemma H; NZ steps 1–2 with NZ Remark 1.2] If $\mathcal G(0)=0$ and
  $\mathrm{Lip}(\mathcal G)\le\gamma<1$, every bounded weak solution coincides a.e. with a continuous function in
  $H^1_{loc}((0,\infty);\mathbb H)$. (C$^1_\gamma$) implies $\mathrm{Lip}(\mathcal G)\le\gamma$ by the mean value inequality.
- **(C)** [paper Lemma `lem:diffeq`; constructor B Lemma C] Under (C$^1_\gamma$), $\gamma<1$, for the continuous representative,
  $y:=x'\in L^2_{loc}$, $P(t):=D\mathcal G(x(t))$ is norm-continuous with $\|P(t)\|\le\gamma$, $Ay$ coincides a.e. with the
  continuous function $-x+\mathcal G(x)$, $Ay\in H^1_{loc}$ and $(Ay)'=-y+P(t)y$ a.e.
- **(FI)** [paper Lemma `lem:frozenid`] If $\|P_0\|\le\gamma<1$, $m(\omega):=(i\omega A+I-P_0)^{-1}$, $v\in L^2(\mathbb R;\mathbb H_{\mathbb C})$,
  $Av\in H^1(\mathbb R;\mathbb H_{\mathbb C})$ and $(Av)'+(I-P_0)v=F\in L^2$, then $v=T_mF$. Conversely, for $F\in L^2$, $w:=T_mF$ has
  $w\in L^2$, $Aw\in H^1(\mathbb R)$ and $(Aw)'+(I-P_0)w=F$ (Fourier side: $i\omega Am\hat F+(I-P_0)m\hat F=\hat F$, and
  $\|i\omega Am\|\le2/(1-\gamma)$ by F∞ below). $\|T_m\|_{L^2\to L^2}\le(1-\gamma)^{-1}$ (Plancherel and F∞).
- **(E)** [paper Lemma `lem:energy` = NZ Lemma 2.3] If $u\in L^2_{loc}$ and $Au\in H^1_{loc}$ on an interval, then
  $\langle Au,u\rangle$ coincides a.e. with an absolutely continuous function with derivative $2\langle(Au)',u\rangle$.

## 1. Statements and claim ledger

**Theorem D.** *Let $A$ be a bounded self-adjoint operator on $\mathbb H$, $\gamma<1$, and let $\mathcal G$ satisfy
(C$^1_\gamma$) and (Dini). Let $x\in L^\infty((0,\infty);\mathbb H)$ be a weak solution of $(Ax)'=-x+\mathcal G(x)$, and
$R:=\|x\|_{L^\infty}$. Then the continuous representative of $x$ belongs to $C^1((0,\infty);\mathbb H)$. Quantitatively: let
$[a,b]\subset(0,\infty)$, $\theta\in(0,1)$, $L:=\max_{[a/2,\,b+a/2]}\|x'\|$ $(<\infty$ by the first part$)$. There are $\rho_*\in(0,a/2]$
and $C<\infty$, depending only on $\gamma,\theta,a,b$, $\omega_R$, $L$ and $\|x'\|_{L^2(a/2,\,b+a/2)}$, such that for $s,t\in[a,b]$ with
$\delta:=|t-s|\le\rho_*/2$*
$$\|x'(t)-x'(s)\|\le C\Big[\int_0^{L\delta}\omega_R(\sigma)\frac{d\sigma}\sigma+\delta^\theta\int_\delta^{\rho_*}\omega_R(L\rho)\frac{d\rho}{\rho^{1+\theta}}+\delta^\theta\Big]
\le C'\Big[\int_0^{L\delta^{1/2}}\omega_R(\sigma)\frac{d\sigma}\sigma+\delta^{\theta/2}\Big].$$
*No relation between $A$ and $D\mathcal G$ is assumed, and $C,C'$ do not depend on $A$ except through $L$ and
$\|x'\|_{L^2(a/2,\,b+a/2)}$.*

**Corollary D′ (endpoint of (vii)).** If $D\mathcal G$ is $\alpha$-Hölder on bounded sets with $0<\alpha<1$, then $x'$ is locally
$\alpha$-Hölder (the endpoint $\theta=\alpha$, left open in sheet item (vii) and constructor B §9). If $\alpha=1$, $x'$ is locally
$\theta$-Hölder for every $\theta<1$ (as in (vii)).

**Proposition Cm (commuting case, no modulus).** Under (C$^1_\gamma$) with $\gamma<1$, if $D\mathcal G(x(t))$ commutes with $A$ for
a.e. $t$, then every bounded weak solution is locally Lipschitz, with $\|x'(t)\|^2\le\frac2h\int_{t-h}^{t+h}\|x'\|^2$ for a.e.
$t>h>0$.

| # | Claim | Tag | Where / depends on |
|---|---|---|---|
| F∞ | Mikhlin bounds of every order for the frozen symbol, uniform in $A$, no commutation: $\|\omega^km^{(k)}(\omega)\|\le k!\,(1-\gamma)^{-1}(\frac2{1-\gamma})^k$ | [proved] | §2.1 |
| K | The kernel $K$ of $T_m$: $K\in C^1(\mathbb R\setminus0;\mathcal L(\mathbb H_{\mathbb C}))$, $\|K(t)\|\le C_0/\lvert t\rvert$, $\|K'(t)\|\le C_1/t^2$; off-support representation; and the identity $K'(t)A=-K(t)(I-P_0)$, $t\ne0$ | [proved] | §2.2; F∞ |
| I | Interior estimate for the frozen homogeneous equation, uniformly in $A$ (no commutation): $\sup_{W_{r/2}(t_0)}\|v''\|\le C_Ir^{-3}\|v-q\|_{L^1}$, $\sup_{W_{r/2}(t_0)}\|v'\|\le C_Ir^{-2}\|v-q\|_{L^1}$ for every $q\in\mathbb H$ | [proved] | §3; K, FI |
| P | Campanato iteration for $(Ay)'=-y+P(t)y$ with a Dini modulus of $P$ in time | [proved] | §4; I, FI |
| D | Theorem D | [proved] | §4; H, C, P |
| D′ | Corollary D′ (endpoint Hölder) | [proved] | §5; P |
| Cm | Proposition Cm (commuting case) | [proved] | §6.1; C, E |
| B6-cond | Square-Dini along the trajectory plus Lemma W imply locally Lipschitz solutions | [conditional on Lemma W] | §6.3; I, C, paper `prop:Lp` |
| W0 | Lemma W for $P_0=0$ ($C_W=\frac14$) | [proved] | §6.3 |
| WF | Lemma W fails for every $\gamma\in(0,1)$: for $A_\varepsilon=\operatorname{diag}(\varepsilon^n)_{n<2N}$ and a bipartite Hilbert-type $P_0$, $\liminf_{\varepsilon\to0}$ of its constant is $\ge\frac1{4(1+\gamma)}[1+\frac{\gamma^2}{\pi^2}(\log(2N+1)-1)^2]$ | [proved] | §6.3 (Proposition WF) |
| B6 | Square-Dini suffices for Lipschitz solutions | **not claimed** (neither proved nor refuted) | §6.2 |
| S | Example (v). (a) No $\mathcal G$ realizing the curve has a Dini modulus along it. (b) For the $\mathcal G$ of `cor:C1`, $\|D\mathcal G(x(t_k))-D\mathcal G(x(1))\|\ge ck^{-1/2}$ with $\|x(t_k)-x(1)\|\le r_k=4C_x2^{-k}k^{1/2}$. Hence any modulus valid on the curve near $x(1)$ is neither Dini nor square-Dini, and (with paper Remark `rem:C1`(b)) it is of exact order $(\log\frac1r)^{-1/2}$ there | [proved] | §7; D; paper `lem:local`, `lem:jet` |
| S′ | Type-(v) examples with variable amplitudes $\lambda_n$: Lipschitz iff $\sum\lambda_n^2<\infty$ iff the modulus at the singular point is square-Dini | [conditional on the variable-amplitude chord bound of paper `lem:A-free`] | §7 |
| RW | Lemma W is half of an abstract Kato square root estimate | context only; no claim rests on it | §6.3 |
| N | Numerics for Lemma W: growth for the Hilbert coupling at ratio $2$; the limit formula of Proposition WF | [numerical] | §8 |
| L | Literature: D, D′ NEW AS FAR AS WE CAN TELL; B6 OPEN AS FAR AS WE CAN TELL | see §9 | §9 |

## 2. The frozen symbol and its kernel

Throughout §2–§3: $A$ bounded self-adjoint, $P_0\in\mathcal L(\mathbb H)$ with $\|P_0\|\le\gamma<1$, no relation between them,
$m(\omega):=(i\omega A+I-P_0)^{-1}$.

### 2.1 Lemma F∞ [proved]

*$m$ is real-analytic in operator norm, $m^{(k)}=(-1)^kk!\,m\,(iAm)^k$, and
$\|\omega^km^{(k)}(\omega)\|\le k!(1-\gamma)^{-1}\big(\frac2{1-\gamma}\big)^k$ for all $k\ge0$, $\omega\in\mathbb R$. Moreover
$i\omega\,m(\omega)A=I-m(\omega)(I-P_0)$.*

*Proof.* Invertibility and $\|m\|\le(1-\gamma)^{-1}$: paper Lemma `lem:frozen` (constructor B Lemma F): $I+i\omega A$ is normal with
$\|(I+i\omega A)u\|^2=\|u\|^2+\omega^2\|Au\|^2$, so $\|(I+i\omega A)^{-1}\|\le1$, and $i\omega A+I-P_0=(I+i\omega A)(I-(I+i\omega A)^{-1}P_0)$
with a Neumann series. Since $\omega\mapsto i\omega A+I-P_0$ is affine, $m'=-m(iA)m$. If $m^{(k)}=(-1)^kk!\,m(iAm)^k$, the Leibniz
rule and $(iAm)'=iAm'=-(iAm)^2$ give
$m^{(k+1)}=(-1)^kk!\big[-m(iAm)^{k+1}-k\,m(iAm)^{k+1}\big]=(-1)^{k+1}(k+1)!\,m(iAm)^{k+1}$. Next,
$m\cdot i\omega A=m(i\omega A+I-P_0)-m(I-P_0)=I-m(I-P_0)$, so $\|i\omega\,mA\|\le1+\frac{1+\gamma}{1-\gamma}=\frac2{1-\gamma}$; the same
bound holds for $i\omega Am=I-(I-P_0)m$. Hence $\|\omega^km^{(k)}\|=k!\,\|m(i\omega Am)^k\|\le k!(1-\gamma)^{-1}(\frac2{1-\gamma})^k$.
$\square$

### 2.2 Lemma K (the kernel) [proved]

*There is $K:\mathbb R\setminus\{0\}\to\mathcal L(\mathbb H_{\mathbb C})$, continuously differentiable in operator norm, and constants
$C_0,C_1$ depending only on $\gamma$, such that:*
- *(K1) $\|K(t)\|\le C_0|t|^{-1}$ and $\|K'(t)\|\le C_1t^{-2}$ for $t\ne0$;*
- *(K2) $K'(t)A=-K(t)(I-P_0)$ for every $t\ne0$;*
- *(K3) for every bounded $u\in L^2(\mathbb R;\mathbb H_{\mathbb C})$ with compact support, $T_mu(t)=\int K(t-s)u(s)\,ds$ for a.e.
  $t\notin\operatorname{supp}u$.*

*Proof.* Let $\psi\in C^\infty(\mathbb R)$ be even, $0\le\psi\le1$, $\psi=1$ on $[-1,1]$, $\psi=0$ off $[-2,2]$, nonincreasing on
$[0,\infty)$; $\varphi(\omega):=\psi(\omega)-\psi(2\omega)$ (supported in $\frac12\le|\omega|\le2$), and
$\Psi_J:=\sum_{|j|\le J}\varphi(2^{-j}\cdot)=\psi(2^{-J}\cdot)-\psi(2^{J+1}\cdot)\in[0,1]$, $\Psi_J\to1$ on $\mathbb R\setminus0$. Put
$m_j:=m\,\varphi(2^{-j}\cdot)\in C_c^\infty$ (operator norm), supported in $S_j=\{2^{j-1}\le|\omega|\le2^{j+1}\}$, $|S_j|=3\cdot2^j$,
and $K_j(t):=\frac1{2\pi}\int m_j(\omega)e^{i\omega t}d\omega$. Let $N:=48(1-\gamma)^{-4}$, which bounds $\|\omega^km^{(k)}\|$ for
$k\le3$ (F∞). On $S_j$, $\|m^{(k)}\|\le N|\omega|^{-k}\le2^kN2^{-jk}$; by Leibniz, $\|m_j^{(k)}\|_\infty\le cN2^{-jk}$ for $k\le3$ and
$\|(\omega m_j)'''\|_\infty=\|3m_j''+\omega m_j'''\|_\infty\le cN2^{-2j}$, where $c$ depends only on $\psi$. For $f\in C_c^k$,
$|\int fe^{i\omega t}d\omega|\le|t|^{-k}\int|f^{(k)}|$. Hence, with $c$ renamed,
$$\|K_j(t)\|\le cN\min\{2^j,\,2^{-j}t^{-2}\},\qquad \|K_j'(t)\|=\Big\|\tfrac1{2\pi}\!\int i\omega m_je^{i\omega t}\Big\|\le cN\min\{2^{2j},\,2^{-j}|t|^{-3}\}$$
(first entries: size of the integrand times $|S_j|$; second entries: two, respectively three, integrations by parts). Since
$\sum_j\min\{2^j,2^{-j}t^{-2}\}\le4|t|^{-1}$ and $\sum_j\min\{2^{2j},2^{-j}|t|^{-3}\}\le4t^{-2}$ (split at $2^j=|t|^{-1}$), the series
$\sum_jK_j$ and $\sum_jK_j'$ converge in operator norm uniformly on $\{|t|\ge\delta\}$ for every $\delta>0$; so
$K:=\sum_jK_j\in C^1(\mathbb R\setminus0)$, $K'=\sum_jK_j'$, and (K1) holds with $C_0=C_1=4cN$.

(K2). By F∞, $i\omega m_j(\omega)A=\varphi(2^{-j}\omega)\,I-m_j(\omega)(I-P_0)$. Taking inverse Fourier transforms,
$K_j'(t)A=2^j\check\varphi(2^jt)\,I-K_j(t)(I-P_0)$, where $\check\varphi=\mathcal F^{-1}\varphi$ is a Schwartz function. Summing over
$|j|\le J$: $\sum_{|j|\le J}2^j\check\varphi(2^jt)=\mathcal F^{-1}\Psi_J(t)=2^J\check\psi(2^Jt)-2^{-J-1}\check\psi(2^{-J-1}t)$, which tends to $0$ as
$J\to\infty$ for each $t\ne0$ (the first term by the decay of $\check\psi$, the second because $\check\psi$ is bounded). Letting
$J\to\infty$ gives $K'(t)A=-K(t)(I-P_0)$.

(K3) is hypothesis (a) in constructor B's Lemma M′ and in the proof of paper Lemma `lem:frozenLp`: $K_j\in L^1$ with
$\int K_je^{-i\omega t}dt=m_j$, so $T_{m_j}u=K_j*u$ for $u\in L^1\cap L^2$; $\sum_{|j|\le J}K_j*u\to T_mu$ in $L^2$ (Plancherel, dominated
convergence, $m\Psi_J\to m$ boundedly), hence a.e. along a subsequence; and for $\operatorname{dist}(t,\operatorname{supp}u)=d>0$,
$\sum_j\|K_j(t-s)\|\le4cN/d$ on $\operatorname{supp}u$, so $\sum_{|j|\le J}(K_j*u)(t)\to\int K(t-s)u(s)ds$ by dominated convergence.
$\square$

*Remark.* (K2) is the only new ingredient relative to item (vii). It says that the kernel of $m(\omega)A$ is an antiderivative of
$-K(I-P_0)$ away from $0$; it will be used to move $A$ off the unknown in Lemma I, so that no bound involving $\|A\|$ (which is
unbounded after rescaling a window of length $r$ to length $1$: $A\mapsto A/r$) ever appears. For $P_0=0$ and $A=aI$, $a>0$:
$K(t)=a^{-1}e^{-t/a}\mathbf 1_{t>0}$ and $K'(t)a=-a^{-1}e^{-t/a}=-K(t)$, as (K2) says.

## 3. Lemma I: the interior estimate for the frozen homogeneous equation, uniformly in $A$ [proved]

**Lemma I.** *There is $C_I$ depending only on $\gamma$ with the following property. Let $t_0\in\mathbb R$, $r>0$,
$v\in L^2(W_r(t_0);\mathbb H_{\mathbb C})$ with $Av\in H^1(W_r(t_0);\mathbb H_{\mathbb C})$ and $(Av)'+(I-P_0)v=0$ a.e. on $W_r(t_0)$. Then $v$
coincides a.e. on $W_{3r/4}(t_0)$ with a function $V\in C^2([t_0-\frac{3r}4,t_0+\frac{3r}4];\mathbb H_{\mathbb C})$, and for every $q\in\mathbb H_{\mathbb C}$*
$$\sup_{|t-t_0|\le r/2}\|V''(t)\|\le C_Ir^{-3}\|v-q\|_{L^1(W_r(t_0))},\qquad\sup_{|t-t_0|\le r/2}\|V'(t)\|\le C_Ir^{-2}\|v-q\|_{L^1(W_r(t_0))}.$$

*Reduction to $t_0=0$, $r=1$.* $\tilde v(s):=v(t_0+rs)$ satisfies the hypotheses on $W_1$ with $A$ replaced by $\tilde A:=A/r$, which is
again bounded self-adjoint; $P_0$ is unchanged, and $C_I$ will depend only on $\gamma$. Since $\tilde v^{(k)}(s)=r^kv^{(k)}(t_0+rs)$ and
$\|\tilde v-q\|_{L^1(W_1)}=r^{-1}\|v-q\|_{L^1(W_r(t_0))}$, the case $r=1$ gives the general case. So let $t_0=0$, $r=1$.

*Step 1 (representation and smoothness).* Fix $\chi\in C_c^\infty(W_1)$ with $0\le\chi\le1$, $\chi=1$ on $[-\frac78,\frac78]$,
$\operatorname{supp}\chi\subset[-\frac{15}{16},\frac{15}{16}]$; so $\operatorname{supp}\chi'\subset\{\frac78\le|s|\le\frac{15}{16}\}$. Since $Av$ is
absolutely continuous on $W_1$, $\chi'Av$ is bounded with compact support. The function $\chi v$ (extended by $0$) is in $L^2(\mathbb R)$,
$A(\chi v)=\chi Av\in H^1(\mathbb R)$, and $(A\chi v)'+(I-P_0)\chi v=\chi'Av+\chi[(Av)'+(I-P_0)v]=\chi'Av$. By (FI), $\chi v=T_m[\chi'Av]$,
and by (K3), for a.e. $|t|<\frac78$,
$$v(t)=V(t):=\int K(t-s)\chi'(s)Av(s)\,ds .$$
For $|t|\le\frac34$ and $s\in\operatorname{supp}\chi'$ we have $|t-s|\ge\frac18$, so by (K1) the integrand and its $t$-derivative are
continuous in $t$ and dominated by $64C_1|\chi'(s)|\|Av(s)\|$. Hence $V\in C^1([-\frac34,\frac34])$ and, by (K2),
$$V'(t)=\int K'(t-s)\chi'(s)Av(s)\,ds=-\int K(t-s)(I-P_0)\chi'(s)v(s)\,ds\qquad(|t|\le\tfrac34).$$
The right side is again $C^1$ in $t$ by the same domination (with $v\in L^1(\operatorname{supp}\chi')$), so $V\in C^2([-\frac34,\frac34])$.

*Step 2 ($z:=V'$ solves the same equation).* On $U:=(-\frac34,\frac34)$, $Av=AV$ a.e., and $AV\in C^2$ with $(AV)'=AV'=Az$. So the weak
derivative of $Av$ on $U$ is $Az$, and the equation gives $Az=-(I-P_0)v=-(I-P_0)V$ a.e. on $U$; both sides are continuous, so equality
holds on $U$. Hence $Az\in C^1(\bar U)$ and $(Az)'=-(I-P_0)V'=-(I-P_0)z$ on $U$; also $z$ is bounded on $U$.

*Step 3 (second derivative in terms of $v-q$).* Fix $\chi_2\in C_c^\infty(U)$, $0\le\chi_2\le1$, $\chi_2=1$ on $[-\frac58,\frac58]$.
Step 1 applied to $z$ on $U$ with $\chi_2$ in place of $\chi$ (the argument only used $z\in L^2(U)$, $Az\in H^1(U)$, the homogeneous
equation, and $\operatorname{dist}(t,\operatorname{supp}\chi_2')\ge\frac18$ for $|t|\le\frac12$) shows that $z$ coincides a.e. on
$(-\frac58,\frac58)$ with a $C^1$ function $Z$ on $[-\frac12,\frac12]$, and
$Z'(t)=-\int K(t-s)(I-P_0)\chi_2'(s)z(s)\,ds$. Since $z$ and $Z$ are continuous on $[-\frac12,\frac12]$, $z=Z$ there, so $V''=Z'$ on
$(-\frac12,\frac12)$. Now $z=V'=(V-q)'$ on $\operatorname{supp}\chi_2'$, and $s\mapsto K(t-s)\chi_2'(s)$ is $C^1$ with compact support in
$U$ when $|t|\le\frac12$; integrating by parts,
$$V''(t)=\int\partial_s\big[K(t-s)\chi_2'(s)\big](I-P_0)\big(V(s)-q\big)\,ds,\qquad \partial_s\big[K(t-s)\chi_2'(s)\big]=-K'(t-s)\chi_2'(s)+K(t-s)\chi_2''(s).$$
By (K1) and $|t-s|\ge\frac18$: $\|V''(t)\|\le(1+\gamma)\big(64C_1\|\chi_2'\|_\infty+8C_0\|\chi_2''\|_\infty\big)\|V-q\|_{L^1(U)}\le C_2\|v-q\|_{L^1(W_1)}$
for $|t|\le\frac12$ (by continuity also at $t=\pm\frac12$), with $C_2$ depending only on $\gamma$ (the cut-offs are fixed once and for all).

*Step 4 (first derivative).* Let $E:=\|v-q\|_{L^1(W_1)}$, $z_0:=V'(0)$. For $|t|\le\frac12$, Taylor's formula gives
$V(t)=V(0)+z_0t+\rho(t)$ with $\|\rho(t)\|\le\frac12C_2Et^2$. If $z_0\ne0$, put $e:=z_0/\|z_0\|$ and $\alpha:=\mathrm{Re}\langle V(0)-q,e\rangle$.
Then $\|V(t)-q\|\ge|\alpha+\|z_0\|t|-\|\rho(t)\|$, and since $\beta\mapsto\int_{-1/2}^{1/2}|\beta+bt|\,dt$ is convex and even, it is
minimal at $\beta=0$, with value $|b|/4$. Hence
$$\tfrac14\|z_0\|\le\int_{-1/2}^{1/2}\|V-q\|\,dt+\int_{-1/2}^{1/2}\tfrac12C_2Et^2dt\le E+\tfrac1{24}C_2E ,$$
so $\|z_0\|\le(4+C_2)E$, and $\|V'(t)\|\le\|z_0\|+\frac12C_2E\le(4+2C_2)E$ for $|t|\le\frac12$. Take $C_I:=4+2C_2$. $\square$

*Remarks.* (a) Nothing in the proof uses a bound on $\|A\|$, invertibility, a sign, or commutation of $A$ with $P_0$; $A$ enters
only through (K1)–(K3), which are uniform. (b) Without (K2), Step 1 gives only $\|V'\|\le C\|Av\|_{L^1}$, and after rescaling
$\|\tilde A\|=\|A\|/r$; that is the difficulty flagged by the planner. (c) Constants are not solutions of the frozen equation
(unless $q=0$), so Step 3 cannot subtract $q$ directly from $v$; it subtracts it from $V$ after one differentiation, where
$(V-q)'=V'$. (d) Sanity check, $P_0=0$, $A=aI$, $v=ce^{-t/a}$: for $a\to\infty$, $\|v'\|\approx|c|/a$ and
$\inf_q\|v-q\|_{L^1(W_1)}\approx|c|/a$; for $a\to0+$, $\|v'(0)\|=|c|/a$ while $\inf_q\|v-q\|_{L^1(W_1)}\approx|c|ae^{1/a}$.

## 4. The Campanato iteration and the proof of Theorem D

### 4.1 Proposition P (linear, time-dependent coefficient with a Dini modulus) [proved]

**Proposition P.** *Let $A$ be bounded self-adjoint, $\gamma<1$, $J\subset\mathbb R$ an open interval, $P:J\to\mathcal L(\mathbb H)$ with
$\|P(t)\|\le\gamma$, and $\varpi:[0,\infty)\to[0,2\gamma]$ nondecreasing with $\int_0^1\varpi(\sigma)d\sigma/\sigma<\infty$ and
$\|P(t)-P(s)\|\le\varpi(|t-s|)$ for $s,t\in J$. Let $y\in L^2(J;\mathbb H_{\mathbb C})$ with $Ay\in H^1(J;\mathbb H_{\mathbb C})$ and
$(Ay)'=-y+P(t)y$ a.e. on $J$. Let $[a,b]\subset J$, $d:=\operatorname{dist}([a,b],\mathbb R\setminus J)>0$ and $\theta\in(0,1)$. There
are $\kappa\in(0,\frac12]$ and $C$ depending only on $\gamma,\theta$, and $\rho_*\in(0,d]$ depending only on $\gamma,\theta,\varpi,d$,
such that $y$ coincides a.e. on $[a,b]$ with a continuous $Y$ satisfying, with $M:=\rho_*^{-1/2}\|y\|_{L^2(J)}$,*
$$\|Y(t)\|\le CM,\qquad\|Y(t)-Y(s)\|\le CM\,\Omega(|t-s|)\quad(s,t\in[a,b],\ |t-s|\le\rho_*/2),$$
$$\Omega(\delta):=\Big(\frac\delta{\rho_*}\Big)^\theta+\int_0^\delta\varpi(\sigma)\frac{d\sigma}\sigma+\delta^\theta\int_\delta^{\rho_*}\varpi(\sigma)\frac{d\sigma}{\sigma^{1+\theta}}
\ \le\ \Big(\frac\delta{\rho_*}\Big)^\theta+\int_0^{\delta^{1/2}}\varpi(\sigma)\frac{d\sigma}\sigma+\delta^{\theta/2}\int_0^{\rho_*}\varpi(\sigma)\frac{d\sigma}\sigma .$$
(The last inequality: $(\delta/\sigma)^\theta\le1$ on $[\delta,\delta^{1/2}]$ and $\le\delta^{\theta/2}$ on $[\delta^{1/2},\rho_*]$.)

Notation: for $t_0\in[a,b]$, $0<r\le d$ (so $W_r(t_0)\subset J$), $\bar y_{t_0,r}:=⨍_{W_r(t_0)}y$,
$$\phi(t_0,r):=\Big(⨍_{W_r(t_0)}\|y-\bar y_{t_0,r}\|^2\Big)^{1/2}=\min_{q\in\mathbb H_{\mathbb C}}\Big(⨍_{W_r(t_0)}\|y-q\|^2\Big)^{1/2},\qquad
M(t_0,r):=\Big(⨍_{W_r(t_0)}\|y\|^2\Big)^{1/2}.$$

**Lemma S (one step).** *For $t_0\in[a,b]$, $0<r\le d$ and $0<\kappa\le\frac12$,*
$$\phi(t_0,\kappa r)\le2C_I\kappa\,\phi(t_0,r)+\big(2C_I+\kappa^{-1/2}\big)(1-\gamma)^{-1}\varpi(r)\,M(t_0,r).$$

*Proof.* Write $W:=W_r(t_0)$, $P_0:=P(t_0)$, $\chi:=\mathbf 1_W$. Let $F:=\chi(P-P_0)y\in L^2(\mathbb R)$; $\|F\|_{L^2}\le\varpi(r)\|y\|_{L^2(W)}$.
Let $w:=T_mF$ with $m=(i\omega A+I-P_0)^{-1}$; by (FI), $w\in L^2(\mathbb R)$, $Aw\in H^1(\mathbb R)$, $(Aw)'+(I-P_0)w=F$ and
$\|w\|_{L^2(\mathbb R)}\le(1-\gamma)^{-1}\varpi(r)\|y\|_{L^2(W)}$. On $W$, $v:=y-w$ satisfies $v\in L^2(W)$, $Av\in H^1(W)$ and
$(Av)'+(I-P_0)v=(P-P_0)y-F=0$. Lemma I on $W$ with $q:=\bar y_{t_0,r}$ gives, for $|t-t_0|\le r/2$,
$$\|V'(t)\|\le C_Ir^{-2}\|v-q\|_{L^1(W)}\le C_Ir^{-2}(2r)^{1/2}\|v-q\|_{L^2(W)}\le C_Ir^{-2}(2r)^{1/2}\big(\|y-q\|_{L^2(W)}+\|w\|_{L^2(W)}\big).$$
Since $\|y-q\|_{L^2(W)}=(2r)^{1/2}\phi(t_0,r)$ and $\|y\|_{L^2(W)}=(2r)^{1/2}M(t_0,r)$,
$\sup_{W_{r/2}(t_0)}\|V'\|\le2C_Ir^{-1}\big[\phi(t_0,r)+(1-\gamma)^{-1}\varpi(r)M(t_0,r)\big]$. For $\rho:=\kappa r\le r/2$,
$$\phi(t_0,\rho)\le\Big(⨍_{W_\rho(t_0)}\|v-V(t_0)\|^2\Big)^{1/2}+\Big(⨍_{W_\rho(t_0)}\|w\|^2\Big)^{1/2}
\le\rho\sup_{W_{r/2}(t_0)}\|V'\|+\Big(\frac r\rho\Big)^{1/2}\Big(⨍_W\|w\|^2\Big)^{1/2},$$
and $(⨍_W\|w\|^2)^{1/2}\le(1-\gamma)^{-1}\varpi(r)M(t_0,r)$. Collecting terms gives the claim. $\square$

*Proof of Proposition P.* Fix $\kappa:=\min\{2^{-1/\theta},(2C_I)^{-1/(1-\theta)}\}\le\frac12$; then $2C_I\kappa\le\kappa^\theta\le\frac12$. Put
$C_5:=(2C_I+\kappa^{-1/2})(1-\gamma)^{-1}$ and $S(r):=\sum_{j\ge0}\varpi(\kappa^jr)$. Since $\varpi$ is nondecreasing,
$\varpi(\kappa^jr)\log\frac1\kappa\le\int_{\kappa^jr}^{\kappa^{j-1}r}\varpi\,\frac{d\sigma}\sigma$ for $j\ge1$, so $S(r)\le\varpi(r)+(\log\frac1\kappa)^{-1}\int_0^r\varpi\frac{d\sigma}\sigma$;
as $\varpi$ is Dini, $\varpi(0+)=0$ and $S(r)\to0$ as $r\to0$. Fix $\rho_*\in(0,d]$ with $C_5\kappa^{-1/2}S(\rho_*)\le\frac14$; since $S$ is
nondecreasing, $C_5\kappa^{-1/2}S(r)\le\frac14$ for all $r\le\rho_*$.

Fix $t_0\in[a,b]$ and $r\in(0,\rho_*]$; write $r_j:=\kappa^jr$, $\phi_j:=\phi(t_0,r_j)$, $M_j:=M(t_0,r_j)$, $\bar y_j:=\bar y_{t_0,r_j}$. Then:

1. $\phi_{j+1}\le\kappa^\theta\phi_j+C_5\varpi(r_j)M_j$ (Lemma S);
2. $\|\bar y_{j+1}-\bar y_j\|\le\big(⨍_{W_{r_{j+1}}}\|y-\bar y_j\|^2\big)^{1/2}\le\kappa^{-1/2}\phi_j$, and likewise
   $\|\bar y_{t_0,\rho}-\bar y_j\|\le\kappa^{-1/2}\phi_j$ for $r_{j+1}\le\rho\le r_j$;
3. $M_j\le\|\bar y_j\|+\phi_j\le M_0+\kappa^{-1/2}\sum_{i\le j}\phi_i$ (using 2 and $\|\bar y_0\|\le M_0$).

Summing 1 over $j<J$ and inserting 3:
$\sum_{j=1}^J\phi_j\le\frac12\sum_{j=0}^J\phi_j+C_5S(r)M_0+C_5\kappa^{-1/2}S(r)\sum_{j=0}^J\phi_j$, hence
$\frac14\sum_{j=0}^J\phi_j\le\phi_0+C_5S(r)M_0\le(1+\frac{\kappa^{1/2}}4)M_0$ (as $\phi_0\le M_0$). Therefore
$$\textstyle\sum_{j\ge0}\phi_j\le5M_0,\qquad\sup_jM_j\le M_*:=6\kappa^{-1/2}M_0 .$$
By 2, $\lim_{\rho\to0}\bar y_{t_0,\rho}=:Y(t_0)$ exists, with $\|Y(t_0)-\bar y_{t_0,\rho}\|\le2\kappa^{-1/2}\sum_{i\ge j}\phi_i$ for
$r_{j+1}\le\rho\le r_j$, and $\|Y(t_0)\|\le M_0+5\kappa^{-1/2}M_0\le M_*$. By the Lebesgue differentiation theorem for Bochner integrable
functions, $Y=y$ a.e. on $[a,b]$. With $r=\rho_*$: $M_0\le(2\rho_*)^{-1/2}\|y\|_{L^2(J)}\le M$, which gives $\|Y\|\le6\kappa^{-1/2}M$.

*Decay.* By induction from 1 and $M_j\le M_*$: $\phi_j\le\kappa^{j\theta}\phi_0+C_5M_*\sum_{i<j}\kappa^{(j-1-i)\theta}\varpi(r_i)$. Summing the tail,
with $1-\kappa^\theta\ge\frac12$,
$$\textstyle\sum_{j\ge k}\phi_j\le2\Big[\kappa^{k\theta}M_0+C_5M_*\Big(\sum_{i\ge k}\varpi(r_i)+\sum_{i<k}\kappa^{(k-1-i)\theta}\varpi(r_i)\Big)\Big].$$
Let $\rho:=r_k$ and $\Omega_r(\rho):=(\rho/r)^\theta+\int_0^\rho\varpi\frac{d\sigma}\sigma+\rho^\theta\int_\rho^r\varpi\frac{d\sigma}{\sigma^{1+\theta}}$. Using
monotonicity of $\varpi$ on the intervals $[r_i,r_{i-1}]$: $\sum_{i\ge k+1}\varpi(r_i)\le(\log\frac1\kappa)^{-1}\int_0^\rho\varpi\frac{d\sigma}\sigma$;
for $1\le i\le k-1$ and $\sigma\in[r_i,r_{i-1}]$, $\kappa^{(k-1-i)\theta}\le\kappa^{-2\theta}(\rho/\sigma)^\theta$, so
$\sum_{1\le i\le k-1}\kappa^{(k-1-i)\theta}\varpi(r_i)\le\kappa^{-2\theta}(\log\frac1\kappa)^{-1}\rho^\theta\int_\rho^r\varpi\frac{d\sigma}{\sigma^{1+\theta}}$; the
term $i=0$ is $\le2\gamma\kappa^{-\theta}(\rho/r)^\theta$; and $\varpi(r_k)\le2\gamma(\rho/r)^\theta$ if $k=0$, while for $k\ge1$
$\varpi(r_k)\le(\log2)^{-1}\int_\rho^{2\rho}\varpi\frac{d\sigma}\sigma\le(\log2)^{-1}2^\theta\rho^\theta\int_\rho^r\varpi\frac{d\sigma}{\sigma^{1+\theta}}$. Hence, with $C$
depending only on $\gamma,\theta$ (through $\kappa,C_I,C_5$),
$$\phi(t_0,\rho)+\|Y(t_0)-\bar y_{t_0,\rho}\|\le C\,M(t_0,r)\,\Omega_r(\rho)\qquad(0<\rho\le r),$$
first for $\rho=r_k$, then for $r_{k+1}<\rho\le r_k$ using 2, $\phi(t_0,\rho)\le\kappa^{-1/2}\phi_k$, and $\Omega_r(r_k)\le2\kappa^{-1}\Omega_r(\rho)$
(each of the three terms of $\Omega_r$ grows by at most $\kappa^{-\theta}$ when $\rho$ is replaced by $r_k\le\rho/\kappa$, the middle one
after splitting $\int_0^{r_k}=\int_0^\rho+\int_\rho^{r_k}$ and $\int_\rho^{r_k}\varpi\frac{d\sigma}\sigma\le r_k^\theta\int_\rho^{r}\varpi\frac{d\sigma}{\sigma^{1+\theta}}$).

*Modulus.* Let $s,t\in[a,b]$, $0<\delta:=|t-s|\le\rho_*/2$. Then $W_\delta(t)\subset W_{2\delta}(s)$ and
$\|\bar y_{t,\delta}-\bar y_{s,2\delta}\|\le(⨍_{W_\delta(t)}\|y-\bar y_{s,2\delta}\|^2)^{1/2}\le\sqrt2\,\phi(s,2\delta)$, so
$$\|Y(t)-Y(s)\|\le\|Y(t)-\bar y_{t,\delta}\|+\sqrt2\,\phi(s,2\delta)+\|\bar y_{s,2\delta}-Y(s)\|\le CM\big[\Omega_{\rho_*}(\delta)+(1+\sqrt2)\Omega_{\rho_*}(2\delta)\big]\le11CM\,\Omega(\delta),$$
using $M(\cdot,\rho_*)\le M$, $\Omega=\Omega_{\rho_*}$ and $\Omega(2\delta)\le4\Omega(\delta)$ (same splitting). $\square$

### 4.2 Proof of Theorem D [proved]

Let $x$ be a bounded weak solution, $R:=\|x\|_{L^\infty}$. By (C$^1_\gamma$) and the mean value inequality, $\mathrm{Lip}(\mathcal G)\le\gamma<1$,
so by (H) we may take $x$ continuous, $x\in H^1_{loc}((0,\infty);\mathbb H)$, and $\|x(t)\|\le R$ for all $t>0$ (continuity). Let
$[a,b]\subset(0,\infty)$ and $J:=(a/2,b+a/2)$, so $d=a/2$. Put $L_0:=\|x'\|_{L^2(J)}<\infty$.

*First pass ($C^1$).* For $s,t\in J$, $\|x(t)-x(s)\|\le L_0|t-s|^{1/2}$ (Cauchy–Schwarz). By (C), $y:=x'$ satisfies $y\in L^2(J)$,
$Ay\in H^1(J)$, $(Ay)'=-y+P(t)y$ with $P(t)=D\mathcal G(x(t))$, $\|P\|\le\gamma$, and
$\|P(t)-P(s)\|\le\omega_R(\|x(t)-x(s)\|)\le\varpi_1(|t-s|)$, $\varpi_1(\sigma):=\omega_R(L_0\sigma^{1/2})$. $\varpi_1$ is nondecreasing,
$\le2\gamma$, and Dini: $\int_0^1\omega_R(L_0\sigma^{1/2})\frac{d\sigma}\sigma=2\int_0^{L_0}\omega_R(u)\frac{du}u<\infty$ ($u=L_0\sigma^{1/2}$). By
Proposition P, $y$ coincides a.e. on $[a,b]$ with a continuous $Y$; since $x(t)-x(s)=\int_s^ty$, $x\in C^1([a,b])$ with $x'=Y$. As
$[a,b]$ was arbitrary, $x\in C^1((0,\infty);\mathbb H)$.

*Second pass (modulus).* Now $L:=\max_{[a/2,b+a/2]}\|x'\|<\infty$ and $\|x(t)-x(s)\|\le L|t-s|$ on $J$, so
$\|P(t)-P(s)\|\le\varpi_2(|t-s|)$, $\varpi_2(\sigma):=\omega_R(L\sigma)$, again nondecreasing, $\le2\gamma$ and Dini. Proposition P with
$\varpi_2$ gives, for $s,t\in[a,b]$, $\delta=|t-s|\le\rho_*/2$,
$$\|x'(t)-x'(s)\|\le CM\Big[\Big(\frac\delta{\rho_*}\Big)^\theta+\int_0^{L\delta}\omega_R(u)\frac{du}u+\delta^\theta\int_\delta^{\rho_*}\omega_R(L\sigma)\frac{d\sigma}{\sigma^{1+\theta}}\Big],
\qquad M=\rho_*^{-1/2}L_0,$$
which is the modulus in Theorem D; the simplified form follows from the last display of Proposition P and
$\int_0^{\delta^{1/2}}\omega_R(L\sigma)\frac{d\sigma}\sigma=\int_0^{L\delta^{1/2}}\omega_R(u)\frac{du}u$. $\square$

*Remarks on the proof.* (a) Only Plancherel ($L^2$) is used; the $L^p$/Benedek–Calderón–Panzone machinery of item (vii) is not needed
once Lemma I is available. (b) The first pass is where the Dini condition is really used; the bootstrap from $\omega_R(L_0\sigma^{1/2})$ to
$\omega_R(L\sigma)$ costs nothing because the Dini class is invariant under $\sigma\mapsto\sigma^{1/2}$. (c) Solutions that are only in
$L^2_{loc}$ (not bounded): the proof uses boundedness only to have a single $R$ with $\|x(t)\|\le R$ on $J$; for continuous $H^1_{loc}$
solutions this holds on compacts automatically, so Theorem D holds for every weak solution that is continuous and in
$H^1_{loc}$, provided (Dini) holds on bounded sets. (Item (H) is where boundedness, or the $L^2_{loc}$ strengthening recorded in the
audit, enters.) (d) (Dini) is used only along the trajectory: the proof needs only a Dini $\omega$ with
$\|D\mathcal G(x(t))-D\mathcal G(x(s))\|\le\omega(\|x(t)-x(s)\|)$ for $s,t\in J$. This is what makes the contrapositive in §7 apply to
every $\mathcal G$ realizing example (v).

## 5. Corollary D′ (the endpoint of item (vii)) [proved]

Let $\|D\mathcal G(u)-D\mathcal G(v)\|\le H_R\|u-v\|^\alpha$ for $\|u\|,\|v\|\le R$. Then $\omega_R(\sigma):=\min\{H_R\sigma^\alpha,2\gamma\}$ is a
Dini modulus and Theorem D applies. If $0<\alpha<1$, take $\theta:=\frac{1+\alpha}2\in(\alpha,1)$: the three terms of the modulus are
$\le H_R(L\delta)^\alpha/\alpha$, $\le H_RL^\alpha\delta^\theta\int_\delta^\infty\sigma^{\alpha-1-\theta}d\sigma=H_RL^\alpha\delta^\alpha/(\theta-\alpha)$, and
$\delta^\theta\le\rho_*^{\theta-\alpha}\delta^\alpha$. So $\|x'(t)-x'(s)\|\le C|t-s|^\alpha$ for $|t-s|\le\rho_*/2$, and for $|t-s|>\rho_*/2$ trivially
$\|x'(t)-x'(s)\|\le2L\le2L(2|t-s|/\rho_*)^\alpha$. Hence $x'\in C^{0,\alpha}([a,b])$: the endpoint $\theta=\alpha$ of item (vii), which
gave every $\theta<\alpha$. If $\alpha=1$: for each $\theta<1$ the terms are $\le H_RL\delta$, $\le H_RL\rho_*^{1-\theta}\delta^\theta/(1-\theta)$ and
$\le\delta^\theta$, so $x'\in C^{0,\theta}$ for every $\theta<1$, as in (vii). (Whether $x'$ is Lipschitz when $D\mathcal G$ is Lipschitz is
not addressed; it would need a second-order Campanato iteration.)

## 6. The commuting case, and the stretch B6

### 6.1 Proposition Cm (commuting coefficients: Lipschitz without any modulus) [proved]

*Statement* (§1). *Proof.* By (C), $y=x'$ satisfies $y\in L^2_{loc}$, $Ay\in H^1_{loc}$, $(Ay)'=-(I-P)y$, $P(t)=D\mathcal G(x(t))$ continuous,
so $P(t)$ commutes with $A$ for every $t$. Let $E$ be the spectral measure of $A$. A bounded $B$ commuting with $A$ commutes with
$E(\Delta)$ for every interval $\Delta$: $B$ commutes with $p(A)$ for polynomials $p$, hence with $f(A)$ for continuous $f$ (uniform
approximation on $\sigma(A)$), and if continuous $f_j\to\mathbf 1_\Delta$ pointwise with $|f_j|\le1$, then
$\|(f_j(A)-E(\Delta))u\|^2=\int|f_j-\mathbf 1_\Delta|^2d\mu_u\to0$ for every $u$, so $BE(\Delta)u=\lim Bf_j(A)u=\lim f_j(A)Bu=E(\Delta)Bu$. For
$k\in\mathbb Z$ let $\Delta_k^+:=(2^{-k-1},2^{-k}]$,
$\Delta_k^-:=-\Delta_k^+$, $y_k^\pm:=E(\Delta_k^\pm)y$, $y^0:=E(\{0\})y$. Since $E(\Delta)$ commutes with $A$ and $P(t)$:
$Ay_k^\pm=E(\Delta_k^\pm)Ay\in H^1_{loc}$ and $(Ay_k^\pm)'=-(I-P)y_k^\pm$; and $0=(Ay^0)'=-(I-P)y^0$, so $y^0=0$ a.e. By (E),
$e_k^\pm:=\langle Ay_k^\pm,y_k^\pm\rangle$ is a.e. equal to an absolutely continuous $\tilde e_k^\pm$ with
$(\tilde e_k^\pm)'=-2\langle(I-P)y_k^\pm,y_k^\pm\rangle\le-2(1-\gamma)\|y_k^\pm\|^2\le0$. For the $+$ part, $2^{-k-1}\|y_k^+\|^2\le e_k^+\le2^{-k}\|y_k^+\|^2$,
so for a.e. $t$ (and $0<h<t$)
$$2^{-k-1}\|y_k^+(t)\|^2\le\tilde e_k^+(t)\le\frac1h\int_{t-h}^t\tilde e_k^+\le\frac{2^{-k}}h\int_{t-h}^t\|y_k^+\|^2 .$$
For the $-$ part, $-\tilde e_k^-$ is nondecreasing and $2^{-k-1}\|y_k^-\|^2\le-e_k^-\le2^{-k}\|y_k^-\|^2$, so
$\|y_k^-(t)\|^2\le\frac2h\int_t^{t+h}\|y_k^-\|^2$. Summing over the countably many $k$ and both signs (orthogonal pieces, a countable
union of null sets): $\|y(t)\|^2\le\frac2h\int_{t-h}^{t+h}\|y\|^2$ for a.e. $t>h$. $\square$

So in the commuting case no modulus of $D\mathcal G$ is needed for Lipschitz solutions; every non-Lipschitz example (such as (v)) must
use coefficients $P(t)$ that do not commute with $A$. (In (v), $D\mathcal G(x(t))$ is of rank one with range $\mathbb Rg'(t)$.)

### 6.2 B6: statement and verdict

**Conjecture B6** (constructor B §8). *If $\int_0\omega_R(r)^2\frac{dr}r<\infty$ for every $R$ (square-Dini), every bounded weak solution is
locally Lipschitz.*

**Verdict: not claimed, neither proved nor refuted.** We reduce B6 to one linear, frozen-coefficient estimate (Lemma W below;
Proposition B6-cond, proved). The nonlinear and a priori bookkeeping is handled by the $L^p_{loc}$ theorem of item (vii) and a weighted
$L^p$ absorption with constants independent of $p$. Lemma W holds for $P_0=0$, and in the commuting case B6 holds outright
(Proposition Cm). But Lemma W is **false** for non-commuting $P_0$, for every $\gamma\in(0,1)$ (Proposition WF, proved). For a
Hilbert-type coupling of $2N$ well-separated scales its constant is at least of order $\gamma^2(\log N)^2$, because in the
scale-separated limit it dominates $\|I+T_+P_0^*\|^2$, with $T_+$ the triangular truncation. The numerics of §8 show the same growth for
$A=\operatorname{diag}(2^{-n})_{n<N}$ and $P_0=\gamma H_N/\|H_N\|$, with $H_N$ the discrete Hilbert matrix $(1/(j-k))_{j\ne k}$. So this route
cannot prove B6 uniformly in $A$. The coupling that breaks it is a Hilbert-transform-type coupling across the spectral scales of $A$.
It is the same mechanism as in the failure of the abstract Kato square root estimate (Remark W below), and it is the natural ingredient
to try for a counterexample to B6. We did not attempt that construction.

### 6.3 Proposition B6-cond [conditional on Lemma W]

**Lemma W (missing).** *There is $C_W=C_W(\gamma)$ such that for every bounded self-adjoint $A$ and every $P_0$ with $\|P_0\|\le\gamma$,
the kernel $K$ of Lemma K satisfies*
$$\int_{\mathbb R\setminus0}|\sigma|\,\|K(\sigma)^*u\|^2\,d\sigma\le C_W\|u\|^2\qquad(u\in\mathbb H_{\mathbb C}).$$
Status: [proved] for $P_0=0$ with $C_W=\frac14$ (spectral theorem: for $P_0=0$, $K(\sigma)=\int_{\lambda\ne0}|\lambda|^{-1}e^{-\sigma/\lambda}
\mathbf 1_{\sigma/\lambda>0}\,dE(\lambda)$, and $\int|\sigma|\lambda^{-2}e^{-2|\sigma|/|\lambda|}\mathbf 1_{\sigma/\lambda>0}d\sigma=\frac14$);
**false in general** for non-commuting $P_0$, for every $\gamma\in(0,1)$: [proved] in Proposition WF below, where the constant is at least
of order $\gamma^2(\log N)^2$ for a Hilbert-type coupling of $2N$ well-separated scales. The numerics of §8 agree (for
$A=\operatorname{diag}(2^{-n})_{n<N}$ and $P_0=\gamma H_N/\|H_N\|$ the constant also grows without bound). In our runs it appears bounded
for shift-type and random orthogonal $P_0$. Equivalent forms: for $A>0$ invertible, $K(\sigma)^*u=\zeta(\sigma)$ solves
$(A\zeta)'=-(I-P_0^*)\zeta$, $A\zeta(0)=u$, and the energy identity for $\langle A\zeta,\zeta\rangle$ shows that Lemma W is equivalent (up to
factors $2(1\pm\gamma)$) to $\int_0^\infty\langle A\zeta,\zeta\rangle\,d\sigma\le C\|A\zeta(0)\|^2$; on the Fourier side it says
$\|m(\cdot)^*u\|_{\dot H^{1/2}(\mathbb R;\mathbb H_{\mathbb C})}\le C\|u\|$. It is a scale-invariant (critical) bound: (K1) alone gives
$\|K(\sigma)\|\lesssim|\sigma|^{-1}$, for which the integral diverges logarithmically at both ends, so Lemma W is an orthogonality
statement across time scales. Without commutation, $P_0$ can move mass between spectral scales of $A$, which is exactly what example
(v) exploits.

**Proposition WF (Lemma W fails) [proved].** *Let $0<\gamma<1$ and $N\ge2$. On $\mathbb C^{2N}$ with basis $e_0,\dots,e_{2N-1}$ (a direct
summand of $\mathbb H_{\mathbb C}$, with $A=I$ and $P_0=0$ on its complement) let $A_\varepsilon e_n=\varepsilon^ne_n$ $(0<\varepsilon<1)$, and let
$Q$ have the matrix entries $Q_{2a,2b+1}=\frac\gamma\pi(b-a+\frac12)^{-1}$ $(0\le a,b<N)$, all other entries $0$. Then $\|Q\|\le\gamma$. With
$P_0:=Q^*$, $K_\varepsilon$ the kernel of Lemma K for $(A_\varepsilon,P_0)$, and the unit vector $u:=N^{-1/2}\sum_{b<N}e_{2b+1}$,*
$$\liminf_{\varepsilon\to0}\int_{\mathbb R\setminus0}|\sigma|\,\|K_\varepsilon(\sigma)^*u\|^2d\sigma\ \ge\ \frac1{4(1+\gamma)}\Big[1+\frac{\gamma^2}{\pi^2}\big(\log(2N+1)-1\big)^2\Big].$$
*So for every $\gamma\in(0,1)$ there is no constant $C_W(\gamma)$ in Lemma W.*

*Proof.* (1) $\|Q\|\le\gamma$. The function $\theta\mapsto i\pi e^{-i\theta/2}$ on $(0,2\pi)$ has modulus $\pi$ and Fourier coefficients $(k+\frac12)^{-1}$,
$k\in\mathbb Z$. So the Toeplitz matrix $\big((b-a+\frac12)^{-1}\big)_{a,b\in\mathbb Z}$ has norm $\pi$ on $\ell^2(\mathbb Z)$, and each finite section has norm
at most $\pi$.
$Q$ is $\frac\gamma\pi$ times such a section, placed from the odd to the even coordinates by two isometries.

(2) Reduction to the Fourier side. Write $A=A_\varepsilon$. Since $A>0$ is invertible, $K(\sigma)=e^{-\sigma B}A^{-1}\mathbf 1_{\sigma>0}$ with
$B=A^{-1}(I-P_0)$: this function is in $L^1$ with Fourier transform $m$, so it satisfies (K3), and a kernel continuous off $0$ is
determined on $\mathbb R\setminus0$ by (K3). Hence $\zeta(\sigma):=K(\sigma)^*u=A^{-1}e^{-\sigma B^*}u$ for
$\sigma>0$, $\zeta=0$ for $\sigma<0$. Here $B^*=(I-Q)A^{-1}$ is similar to $A^{-1/2}(I-Q)A^{-1/2}$, whose real part is $\ge(1-\gamma)A^{-1}\ge(1-\gamma)$,
so $\zeta$ decays exponentially. Also $(A\zeta)'=-(I-Q)\zeta$ on $(0,\infty)$ and $A\zeta(0+)=u$. The energy identity and an integration by parts
give $\int_0^\infty\langle A\zeta,\zeta\rangle d\sigma=2\int_0^\infty\sigma\,\mathrm{Re}\langle(I-Q)\zeta,\zeta\rangle d\sigma\le2(1+\gamma)\int_0^\infty\sigma\|\zeta\|^2d\sigma$.
Taking Fourier transforms of $(A\zeta)'+(I-Q)\zeta=0$ on $(0,\infty)$ with the jump $u$ at $0$ gives
$\hat\zeta(\omega)=x(\omega):=(i\omega A+I-Q)^{-1}u$, so by Plancherel
$$\int_0^\infty\langle A\zeta,\zeta\rangle\,d\sigma=\frac1{2\pi}\sum_{n<2N}\int_{\mathbb R}\varepsilon^n|x_n(\omega)|^2d\omega=\frac1{2\pi}\sum_{n<2N}\int_{\mathbb R}|x_n(\varepsilon^{-n}\tau)|^2d\tau .$$

(3) The limit $\varepsilon\to0$ at fixed $n$ and $\tau\ne0$. The vector $x=x(\varepsilon^{-n}\tau)$ solves $(D+I-Q)x=u$ with $D=\operatorname{diag}(i\tau\varepsilon^{k-n})_k$.
Split the indices into $S=\{k<n\}$ and $R=\{k\ge n\}$. On $S$, $|D_{kk}|\ge|\tau|/\varepsilon$, so $\|(D_S+I-Q_{SS})^{-1}\|\le(|\tau|/\varepsilon-2)^{-1}\to0$; on
$R$, $D_R\to i\tau E_n$ with $E_n$ the projection on $e_n$. Eliminating $x_S$ (Schur complement) gives $x_R\to(i\tau E_n+I-Q_{RR})^{-1}u_R$; the limit
matrix is invertible because its real part is $\ge1-\gamma$.

(4) The $n$-th coordinate of the limit. $Q$ maps $\operatorname{span}\{e_{\rm odd}\}$ to $\operatorname{span}\{e_{\rm even}\}$ and kills $e_{\rm even}$. Hence,
with $F=\{k>n\}$: $Q_{nn}=0$, $Q_{FF}^2=0$, $Q_{nF}Q_{FF}=0$ and $Q_{nF}Q_{Fn}=0$ (if $Q_{nk}\ne0$ then $k$ is odd, and row $k$ of $Q$ vanishes).
Eliminating $x_F$ with $(I-Q_{FF})^{-1}=I+Q_{FF}$, the $n$-th coordinate of the limit equals
$$\frac{u_n+Q_{nF}(I+Q_{FF})u_F}{i\tau+1-Q_{nn}-Q_{nF}(I+Q_{FF})Q_{Fn}}=\frac{u_n+\sum_{k>n}Q_{nk}u_k}{1+i\tau}=\frac{((I+T_+Q)u)_n}{1+i\tau},$$
where $T_+Q$ is the strictly upper triangular part of $Q$. By Fatou's lemma,
$$\liminf_{\varepsilon\to0}\int_0^\infty\langle A_\varepsilon\zeta,\zeta\rangle\,d\sigma\ge\frac1{2\pi}\sum_n|((I+T_+Q)u)_n|^2\int_{\mathbb R}\frac{d\tau}{1+\tau^2}=\frac12\|(I+T_+Q)u\|^2 .$$

(5) The triangular truncation. $u$ is supported on odd and $T_+Qu$ on even coordinates, so $\|(I+T_+Q)u\|^2=1+\|T_+Qu\|^2$. With
$v:=N^{-1/2}\sum_{a<N}e_{2a}$ and $(T_+Q)_{2a,2b+1}=Q_{2a,2b+1}\mathbf 1_{b\ge a}$,
$$\|T_+Qu\|\ge\langle T_+Qu,v\rangle=\frac\gamma{\pi N}\sum_{k=0}^{N-1}\frac{N-k}{k+\frac12}\ge\frac\gamma\pi\Big(\sum_{k=0}^{N-1}\frac1{k+\frac12}-1\Big)\ge\frac\gamma\pi\big(\log(2N+1)-1\big).$$
Combining (2), (4) and (5) with $\|u\|=1$ gives the claim. $\square$

The mechanism: in the scale-separated limit, the constant of Lemma W is at least $\frac1{4(1+\gamma)}\|I+T_+P_0^*\|^2$ for couplings of this
bipartite type, and triangular truncation is unbounded on bounded operators (the Hilbert-type matrix is the standard example, with
growth $\log N$). This explains the $(\log N)^2$ growth seen in §8; there the limit formula is also confirmed numerically (`lemmaW_bipartite.py`).

**Proposition B6-cond.** *Assume (C$^1_\gamma$), $\gamma<1$, Lemma W, and let $x$ be a bounded weak solution. Let $J$ be an open
interval with $\bar J\subset(0,\infty)$, and assume $\|D\mathcal G(x(t))-D\mathcal G(x(s))\|\le\omega(\|x(t)-x(s)\|)$ for $s,t\in J$, with
$\int_0\omega(r)^2\frac{dr}r<\infty$. Then $\|x'(t)\|\le C/\operatorname{dist}(t,\partial J)$ for a.e. $t\in J$; in particular $x$ is
locally Lipschitz in $J$.*

*Proof.* Let $y=x'$, $P(t)=D\mathcal G(x(t))$ (item (C)), $L_0:=\|y\|_{L^2(J)}$. As in §4.2, $\|P(t)-P(s)\|\le\varpi(|t-s|)$ with
$\varpi(\sigma):=\min\{\omega(L_0\sigma^{1/2}),2\gamma\}$, and $\int_0^1\varpi^2\frac{d\sigma}\sigma\le2\int_0^{L_0}\omega^2\frac{du}u<\infty$. Put
$k_r(\sigma):=\varpi(|\sigma|)^2|\sigma|^{-1}\mathbf 1_{|\sigma|<r}$, so $\|k_r\|_{L^1}=2\int_0^r\varpi^2\frac{d\sigma}\sigma\to0$ as $r\to0$.

*Step 1 (pointwise bound).* Let $t_0\in J$ be a Lebesgue point of $y$ and of $\|y\|^2$, and $W:=W_r(t_0)\subset J$. Put
$P_0:=P(t_0)$, $w:=T_m[\mathbf 1_W(P-P_0)y]$, $v:=y-w$; as in Lemma S, $v$ solves the frozen homogeneous equation on $W$, and by
Lemma I (with $q=0$) and $\|w\|_{L^2}\le(1-\gamma)^{-1}2\gamma\|y\|_{L^2(W)}$,
$\sup_{W_{r/2}(t_0)}\|V\|\le(1+C_I)r^{-1}\|v\|_{L^1(W)}\le C_V(⨍_W\|y\|^2)^{1/2}$, with $C_V$ depending only on $\gamma$. For $0<\rho<r/4$ split
$w=w_{\rm near}+w_{\rm far}$, $w_{\rm near}:=T_m[\mathbf 1_{W_{2\rho}(t_0)}(P-P_0)y]$. Then
$\|⨍_{W_\rho(t_0)}w_{\rm near}\|\le(2\rho)^{-1/2}\|w_{\rm near}\|_{L^2}\le(1-\gamma)^{-1}\varpi(2\rho)\big(2⨍_{W_{2\rho}(t_0)}\|y\|^2\big)^{1/2}\to0$ as
$\rho\to0$. For $w_{\rm far}$, (K3) (which extends from bounded to all compactly supported $L^2$ functions by truncation, since
$\|K(t-s)\|\le C_0/\rho$ when $|t-s|\ge\rho$) and Fubini give, for $u\in\mathbb H_{\mathbb C}$, with
$K_\rho(\sigma):=⨍_{|\tau|<\rho}K(\sigma+\tau)\,d\tau$,
$$\Big|\Big\langle u,⨍_{W_\rho(t_0)}w_{\rm far}\Big\rangle\Big|\le\int_{2\rho\le|s-t_0|<r}\|K_\rho(t_0-s)^*u\|\,\varpi(|s-t_0|)\|y(s)\|\,ds
\le\Big(\int_{|\sigma|\ge2\rho}|\sigma|\|K_\rho(\sigma)^*u\|^2d\sigma\Big)^{1/2}\big((k_r*\|y\|^2)(t_0)\big)^{1/2}.$$
For $|\sigma|\ge2\rho>2|\tau|$ we have $|\sigma|\le2|\sigma+\tau|$, so by Minkowski's inequality and Lemma W the first factor is at most
$\sqrt{2C_W}\|u\|$. Letting $\rho\to0$ and using $⨍_{W_\rho(t_0)}y\to y(t_0)$, $⨍_{W_\rho(t_0)}v\to V(t_0)$:
$$\|y(t_0)\|\le C_V\Big(⨍_{W_r(t_0)}\|y\|^2\Big)^{1/2}+\sqrt{2C_W}\,\big((k_r*\|y\|^2)(t_0)\big)^{1/2}\qquad(\star)$$
for a.e. $t_0\in J$ and every $r$ with $W_r(t_0)\subset J$.

*Step 2 (weighted absorption, constants independent of $p$).* Let $d(t):=\operatorname{dist}(t,\partial J)$, $F:=d\,\|y\|$ on $J$ and $F:=0$
off $J$. Fix $r_*>0$ with $16C_W\int_0^{r_*}\varpi^2\frac{d\sigma}\sigma\le\frac14$, and apply $(\star)$ with $r=r(t_0):=\min\{r_*,d(t_0)/2\}$. For
$|s-t_0|<r(t_0)$, $d(s)\ge d(t_0)/2$; hence $d(t_0)^2k_{r(t_0)}(t_0-s)\|y(s)\|^2\le4k_{r_*}(t_0-s)F(s)^2$, and
$d(t_0)(⨍_{W_{r(t_0)}(t_0)}\|y\|^2)^{1/2}\le d(t_0)(2r(t_0))^{-1/2}L_0\le B_0:=(|J|^{1/2}+|J|(2r_*)^{-1/2})L_0$. So
$F\le C_VB_0+2\sqrt{2C_W}(k_{r_*}*F^2)^{1/2}$ a.e. on $J$. For $2\le p<\infty$, Young's inequality in $L^{p/2}$ gives
$$\|F\|_{L^p(J)}\le C_VB_0|J|^{1/p}+2\sqrt{2C_W}\,\|k_{r_*}\|_{L^1}^{1/2}\|F\|_{L^p(J)}\le C_VB_0|J|^{1/p}+\tfrac12\|F\|_{L^p(J)} .$$
By item (vii) (paper Proposition `prop:Lp`: $x'\in L^p_{loc}((0,\infty))$ for every $p<\infty$, any $A$, under (C$^1_\gamma$)),
$\|F\|_{L^p(J)}\le|J|\,\|y\|_{L^p(J)}<\infty$, so $\|F\|_{L^p(J)}\le2C_VB_0|J|^{1/p}$. Letting $p\to\infty$, $\|F\|_{L^\infty(J)}\le2C_VB_0$.
$\square$

*What exactly is missing for B6.* The route above needs Lemma W for the operators $P_0=D\mathcal G(z)$, $\|z\|\le R$, which can be
arbitrary operators of norm $\le\gamma$. Every other step is proved. Proposition B6-cond explains why square-Dini is the natural
threshold. In $(\star)$ the perturbation enters through $\varpi^2$ against the weight $|\sigma|^{-1}$, that is, through
$\int\varpi^2d\sigma/\sigma$, provided the frozen kernel has the weighted square-function bound of Lemma W. Theorem D instead uses only
$\|K(\sigma)\|\lesssim|\sigma|^{-1}$, which costs $\int\varpi\,d\sigma/\sigma$. Remark S′ (§7) shows that, in the family of examples of type (v),
the two thresholds "Lipschitz" and "square-Dini at the singular point" coincide. Since Lemma W is false in general (Proposition WF), the
precise state of B6 is as follows.
- (i) [proved] B6 holds whenever Lemma W holds uniformly for $\{D\mathcal G(z):\|z\|\le R\}$. (If $D\mathcal G(x(t))$ commutes with $A$
  along the trajectory, Proposition Cm gives Lipschitz solutions directly, without any modulus.)
- (ii) [proved] Lemma W fails for general non-commuting $P_0$ (Proposition WF), so (i) does not give B6.
- (iii) Open: a proof of B6 would have to use that $P(t)=D\mathcal G(x(t))$ is one coefficient along one trajectory, not a worst case
  over all frozen $P_0$. Proposition WF suggests looking for a counterexample that realizes a bipartite Hilbert-type coupling across
  infinitely many well-separated scales along a non-Lipschitz trajectory with a square-Dini modulus. We did not attempt this.

**Remark W (link with the abstract Kato problem; context only, no claim rests on it).** Let $A>0$ be invertible and $Q=P_0^*$. With
$\xi:=A^{1/2}\zeta$ one gets $\xi'=-S\xi$, $S:=A^{-1/2}(I-Q)A^{-1/2}$, $\xi(0)=A^{-1/2}u$, so
$\int_0^\infty\langle A\zeta,\zeta\rangle=\int_0^\infty\|e^{-sS}A^{-1/2}u\|^2ds$. $S$ is m-sectorial of angle $\le\arctan\frac\gamma{1-\gamma}<\frac\pi2$.
By the square-function theorem for such operators on Hilbert space (A. McIntosh, *Operators which have an $H_\infty$ functional
calculus*, Proc. Centre Math. Anal. Austral. Nat. Univ. 14 (1986), 210–231; data from memory, not re-checked),
$\int_0^\infty\|e^{-sS}w\|^2ds\simeq\|S^{-1/2}w\|^2$. So Lemma W
amounts to $\|A^{-1/2}z\|\lesssim\|(S^*)^{1/2}z\|$ with $S^*=A^{-1/2}(I-P_0)A^{-1/2}$, uniformly. This is one half of Kato's square root
estimate for the accretive form $\langle(I-P_0)A^{-1/2}z,A^{-1/2}z\rangle$, and that estimate is known to fail for general abstract
accretive forms (A. McIntosh, *On the comparability of $A^{1/2}$ and $A^{*1/2}$*, Proc. Amer. Math. Soc. 32 (1972), 430–434,
DOI 10.1090/S0002-9939-1972-0290169-7, checked on the DOI registry). The
numerics of §8 are consistent with this. We have not checked whether McIntosh's construction fits the constraint $\|P_0\|\le\gamma<1$
exactly, or how the constants in the square-function theorem depend on the angle; this remark is for orientation only.

## 7. Sharpness versus example (v)

Notation of paper §`s:A` and §`s:C1` (sheet item (v), paper Corollary `cor:C1`): $Ae_n=2^{-n}e_n$, $\alpha_n=2^{-n}$,
$\tau_n(t)=2^n(t-1)+2$, $I_n=(1-2\alpha_n,1-\alpha_n)$, $x(t)=ae^{-t}e_0+\Lambda\sum_{n\ge1}\alpha_nZ(\tau_n(t))e_n$,
$g(t)=\Lambda\sum_{n\ge1}\alpha_n\psi(\tau_n(t))e_n$, $\operatorname{supp}\psi\subset[0,1]$, $m_1=\max|\psi'|$, $0\le Z\le M_0$, $|Z'|\le M_0$,
$Z=0$ on $(-\infty,0]$, $Z(\tau)=Je^{-\tau}$ for $\tau\ge1$; $N(s)=\lfloor\log_2\frac1{1-s}\rfloor$. The map $\mathcal G$ of `cor:C1` satisfies
$\mathcal G(x(t))=g(t)$, $D\mathcal G=D$ on the curve, $D(x(t))v=\langle v,x'(t)\rangle\|x'(t)\|^{-2}g'(t)$ for $t<1$, $D(x(1))=0$
(paper Lemma `lem:jet`).

**Claim S [proved].** *(a) For every $\mathcal G\in C^1(\mathbb H;\mathbb H)$ with $\mathcal G(0)=0$ and $\sup\|D\mathcal G\|<1$ for which
this $x$ is a solution, there is no Dini modulus $\omega$ with $\|D\mathcal G(x(t))-D\mathcal G(x(s))\|\le\omega(\|x(t)-x(s)\|)$ for
$s,t$ near $1$. (b) For the $\mathcal G$ of `cor:C1` there are $c>0$, $C_x<\infty$ such that, with $r_k:=4C_x2^{-k}k^{1/2}$, for every $k\ge1$
some $t_k\in I_k$ has $\|x(t_k)-x(1)\|\le r_k$ and $\|D\mathcal G(x(t_k))-D\mathcal G(x(1))\|\ge ck^{-1/2}$. Hence every modulus valid on
the curve near $x(1)$ has $\int_0\omega(r)\frac{dr}r=\int_0\omega(r)^2\frac{dr}r=\infty$; together with paper Remark `rem:C1`(b), the
modulus of $D\mathcal G$ at $x(1)$ along the curve is of exact order $(\log\frac1r)^{-1/2}$.*

*Proof.* (a) $x$ is not Lipschitz on any interval $(1-\eta,1)$, since $\|x'(t)\|\ge\Lambda Je^{-2}N(t)^{1/2}\to\infty$ (paper Lemma
`lem:local`). If such a Dini $\omega$ existed, Theorem D (in the form of §4.2, Remarks on the proof, (d), on $J=(1-\eta,1+\eta)$) would give
$x\in C^1$ near $1$; contradiction.

(b) Let $t\in[1-2\alpha_k,1-\alpha_k)$, $k\ge1$; then $N(t)=k-1$, $\tau_n(t)\in[1,2)$ for $n<k$, $\tau_k(t)\in[0,1)$, and $\tau_n(t)<0$ for
$n>k$. Hence $\|x'(t)\|^2\le a^2+\Lambda^2M_0^2+\Lambda^2J^2e^{-2}(k-1)\le C_x^2k$. Let $E\subset(0,1)$ be an open interval on which
$|\psi'|\ge m_1/2$. For $t\in I_k$ with $\tau_k(t)\in E$, $g'(t)=\Lambda\psi'(\tau_k(t))e_k$ and
$\|D\mathcal G(x(t))\|=\|g'(t)\|/\|x'(t)\|\ge\Lambda m_1/(2C_xk^{1/2})$. Also, since $1+N(s)=j$ on $[1-2\alpha_j,1-\alpha_j)$,
$\|x(t)-x(1)\|\le\int_{1-2\alpha_k}^1\|x'\|\le C_x\sum_{j\ge k}2^{-j}j^{1/2}\le4C_x2^{-k}k^{1/2}=r_k$. This proves the first part with
$c=\Lambda m_1/(2C_x)$. For a nondecreasing $\omega$ valid on the curve, $\omega(r_k)\ge ck^{-1/2}$, and $r_k/r_{k+1}=2\sqrt{k/(k+1)}\ge\sqrt2$, so
$\int_0^{r_1}\omega^p\frac{dr}r\ge\sum_k\omega(r_{k+1})^p\log\frac{r_k}{r_{k+1}}\ge\frac{\log2}2\sum_kc^p(k+1)^{-p/2}=\infty$ for $p=1,2$. Since
$\log\frac1{r_k}\sim k\log2$, $\omega(r)\ge c'(\log\frac1r)^{-1/2}$ at $r=r_k$; the matching upper bound
$\|D\mathcal G(x(t))-D\mathcal G(x(1))\|\le C(\log(1/\|x(t)-x(1)\|))^{-1/2}$ is paper Remark `rem:C1`(b). $\square$

*Consequences.* In the scale $\omega(r)=(\log\frac1r)^{-\beta}$: Theorem D gives $C^1$ for $\beta>1$ (Dini); example (v) has $\beta=\frac12$
at its singular point and is not Lipschitz; square-Dini holds iff $\beta>\frac12$. So for the *Lipschitz* question the open window is
$\frac12<\beta\le1$, and conjecture B6 would close it; example (v) fails square-Dini only by a $\log\log$ (for $\beta=\frac12$,
$\int^{1/e}(\log\frac1r)^{-1}\frac{dr}r=\infty$ like $\log\log\frac1r$). For the *$C^1$* question, no example with $\frac12<\beta\le1$ is known
to us, so we do not know whether Dini is sharp for $C^1$.

**Remark S′ (variable amplitudes) [conditional on the variable-amplitude version of paper Lemma `lem:A-free`, not re-proved here].**
Replace $\Lambda$ by $\Lambda\lambda_n$ in the $n$-th mode of $x$ and $g$, with $1\ge\lambda_1\ge\lambda_2\ge\dots>0$. The clock, the
$\Lambda m_1$-Lipschitz bound for $g$ and the bound $\sup\|D\|\le\gamma_0$ are unchanged. If the chord bound of `lem:A-free` holds in
the form $\|x(s)-x(t)\|\ge\Lambda Je^{-2}(\tilde t-s)S_{N(s)}^{1/2}$, $S_k:=\sum_{n\le k}\lambda_n^2$, then the local chord constants at $x(1)$
are $\le(e^2m_1/J)\lambda_k S_{k-1}^{-1/2}\to0$ whenever $S_k\to\infty$ or $\lambda_k\to0$, and the argument of `lem:jet`/`cor:C1` goes through.
The computation in (b) then gives: velocity $\|x'(t)\|^2\asymp1+S_{k-1}$ on $I_k$, so $x$ is Lipschitz near $1$ iff $\sum\lambda_n^2<\infty$
(and then $C^1$, since all velocities converge); and the modulus at $x(1)$ along the curve is $\asymp\lambda_k(1+S_{k-1})^{-1/2}$ at
scale $r_k\asymp2^{-k}(1+S_k)^{1/2}$, so it is square-Dini iff $\sum_k\lambda_k^2/(1+S_{k-1})<\infty$, iff $\sum\lambda_k^2<\infty$
(Abel–Dini theorem). So, within this family, *Lipschitz $\Leftrightarrow$ square-Dini at the singular point*, which is consistent with
B6 and shows that B6, if true, is sharp for examples of type (v). For instance $\lambda_n=n^{-1/2}$ gives a non-Lipschitz solution with
modulus $\asymp(\log\frac1r)^{-1/2}(\log\log\frac1r)^{-1/2}$ at the singular point, and $\lambda_n=n^{-1/2}(\log(n+1))^{-1}$ gives a
$C^1$ solution whose modulus at the singular point is square-Dini but not Dini.

## 8. Numerics [numerical] (code in `code_A/`, run with `nice -n 10`, 2 threads, each run < 4 min)

The quantity is the constant of Lemma W, for $A=\operatorname{diag}(b^{-n})_{n<N}$ (so $A>0$ and $K(s)=e^{-sB}A^{-1}\mathbf 1_{s>0}$,
$B=A^{-1}(I-P_0)$):
$W(A,P_0):=\|\int_0^\infty sK(s)K(s)^*ds\|$. It is computed in two ways. (1) Two Lyapunov solves, $BX_0+X_0B^*=A^{-2}$ and
$BX_1+X_1B^*=X_0$, give $W=\|X_1\|$ (`weighted_kernel*.py`). (2) On the Fourier side, $\|Z\|$ with
$Z=\frac1{2\pi}\int m(\omega)^{*}Am(\omega)\,d\omega$ for $m=(i\omega A+I-P_0^*)^{-1}$, by quadrature in $\log|\omega|$ with step $0.04$
(`lemmaW_freq.py`, `lemmaW_growth.py`); this is well conditioned for many scales. The energy identity gives
$\|Z\|/(2(1+\gamma))\le W\le\|Z\|/(2(1-\gamma))$. Checks: $P_0=0$ gives $W=0.2500$ and $\|Z\|=0.5000$ for every $N$ (exact values $\frac14$,
$\frac12$); at $N=8$, $b=2$, $\gamma=\frac12$, Hilbert coupling, $W=0.358\in[\|Z\|/3,\|Z\|]=[0.239,0.717]$. Below, $W_c:=\frac1{4(1-\gamma)^2}$ is the
value for $P_0=\gamma I$.

| $P_0$ ($\|P_0\|=\gamma$) | $\gamma$ | result |
|---|---|---|
| random orthogonal $\times\gamma$ (max of 20), $b=2$, $N\le14$ | 0.5 | $W/W_c\le1.00$ |
| forward shift $e_n\mapsto e_{n+1}$ (slow to fast), $b=2$, $N=4,8,\dots,24$ | 0.5 | $W/W_c=0.726,0.984,1.080,1.124,1.147,1.161$ (saturating) |
| forward shift, Fourier side, $N=4,8,16,32,64$ | 0.5 | $\|Z\|=0.987,1.214,1.331,1.374,1.386$ (saturating) |
| forward shift, $b=2$, $N=4,\dots,24$ | 0.9 | $W/W_c=0.086\to0.895$ (still growing at $N=24$, increments decreasing) |
| backward shift, $b=2^{1/q}$, $q=1,2,4$ | 0.5, 0.9 | bounded, $W/W_c\le0.91$ |
| local search (L-BFGS, 40 iterations) over all $P_0$, $N\le14$ | 0.5, 0.9 | best $W/W_c\le1.07$ (the search is weak) |
| **Hilbert matrix** $\gamma H_N/\|H_N\|$, $H_N=(1/(j-k))_{j\ne k}$, Fourier side, $N=4,8,16,32,64,128$ | 0.2 | $\|Z\|=0.553,0.583,0.622,0.669,0.723,0.784$ |
| same | 0.5 | $\|Z\|=0.632,0.717,0.835,0.991,1.189,1.438$ |
| same | 0.8 | $\|Z\|=0.705,0.851,1.065,1.368,1.786,2.359$ |
| transposed Hilbert coupling $\gamma H_N^T/\|H_N\|$ | 0.5 | bounded ($\|Z\|\approx0.53$) |

For the Hilbert coupling, the increments of $\|Z\|$ per doubling of $N$ *increase* (for $\gamma=0.5$: $0.085,0.118,0.156,0.198,0.249$). So the
growth is at least of order $(\log N)^2$, and the Lemma W constant, which is $\ge\|Z\|/(2(1+\gamma))$, grows with it. The Lyapunov method
agrees for $N\le24$. For this family (ratio $2$, non-bipartite) this is numerical evidence only; the proof of failure is Proposition WF.

*Check of Proposition WF* (`lemmaW_bipartite.py`; $2N$ scales $\varepsilon^n$, the bipartite $Q$ of Proposition WF, $u$ as there).
The proof predicts $\langle Z_\varepsilon u,u\rangle\to\frac12\|(I+T_+Q)u\|^2$; the same computation suggests $\|Z_\varepsilon\|\to\frac12\|I+T_+Q\|^2$.

| $\gamma$ | $N$ | predicted $\langle Zu,u\rangle$ | $\varepsilon=0.1,\ 0.03,\ 0.01$ | predicted $\|Z\|$ | $\varepsilon=0.1,\ 0.03,\ 0.01$ |
|---|---|---|---|---|---|
| 0.5 | 2 | 0.5704 | 0.5615, 0.5675, 0.5694 | 0.7265 | 0.7012, 0.7183, 0.7236 |
| 0.5 | 16 | 0.6983 | 0.6721, 0.6901, 0.6955 | 0.9381 | 0.8949, 0.9243, 0.9334 |
| 0.9 | 16 | 1.1426 | 1.0575, 1.1159, 1.1336 | 1.4957 | 1.3888, 1.4618, 1.4842 |
| 0.9 | 32 | 1.3650 | 1.2595, 1.3318, 1.3537 | 1.7501 | 1.6256, 1.7106, 1.7367 |

The limit $\frac12\|I+T_+Q\|^2$ itself, for $N=2,4,\dots,4096$: $0.727,0.783,0.854,0.938,1.034,1.140,1.257,1.384,1.522,1.670,1.829,1.998$ at
$\gamma=0.5$ and $0.971,1.105,1.280,1.496,1.750,2.042,2.372,2.739,3.144,3.586,4.067,4.586$ at $\gamma=0.9$. The increments per doubling
increase, as for $(\log N)^2$.

## 9. Literature [verdicts: Theorem D and Corollary D′: NEW AS FAR AS WE CAN TELL; Proposition Cm: elementary, presumably folklore; B6: OPEN AS FAR AS WE CAN TELL]

Searched Mon Dec 21 2026, 11:29–11:52 PST, by a literature search run in parallel with this file; full log in §9.3. Engines: the arXiv
API; an open citation index (until its free daily budget ran out); the DOI-registry metadata API; a second open citation index
(rate-limited); and web search. Bibliographic data below marked "checked" was read from the DOI registry or arXiv records.

### 9.1 What is closest

- **Nazarov–Zumbrun** [NZ], Kinet. Relat. Models 15 (2022) 729–752, DOI 10.3934/krm.2022012, arXiv:2203.14862. Theorem 1.3 gives
  $C^\infty$ for $\mathcal G\in C^\infty$, and Remark 1.4 states $C^{r-1}$ for $\mathcal G\in C^r$, so $C^1$ needs $\mathcal G\in C^2$. Zero citing
  works: the citation-index query `cites:W4293193617` on 2026-12-21 returned 0, and the DOI-registry count is 0. The Zumbrun talk abstract (Princeton,
  Feb 9, 2023) announces $C^1$ for $t>0$ under $|d\mathcal G|\le\gamma<1$, smoothness of $\mathcal G$ unspecified; this is already recorded on
  the sheet. Theorem D is the $C^{1,\rm Dini}$ version of that $C^1$ statement and is not in [NZ].
- **Dini-mean-oscillation $C^1$ theory** (same proof pattern: freezing, interior estimate, dyadic Campanato, $\int\omega/t$). H. Dong,
  S. Kim, *On $C^1$, $C^2$, and weak type-(1,1) estimates for linear elliptic operators*, Comm. Partial Differential Equations 42 (2017),
  no. 3, 417–435, DOI 10.1080/03605302.2017.1278773, arXiv:1607.04361 (checked). Y. Y. Li, *On the $C^1$ regularity of solutions to
  divergence form elliptic systems with Dini-continuous coefficients*, Chin. Ann. Math. Ser. B 38 (2017), no. 2, 489–496,
  DOI 10.1007/s11401-017-1079-4, arXiv:1605.00535 (checked). Also Dong–Escauriaza–Kim (Math. Ann. 370 (2018), parabolic J. Evol.
  Equ. 21 (2021)), Burch (J. Differential Equations 30 (1978)), and Spanne (Ann. SNS Pisa 19 (1965)) for the "Dini mean oscillation
  ⇒ continuity with modulus $\int_0^\delta\phi/t$" lemma. All are elliptic or parabolic PDE with scalar or matrix coefficients. None has an
  abstract degenerate or forward-backward operator in front of the time derivative. **Not implied.** The new ingredient of Theorem D
  is Lemma I (uniform in $A$, via (K2)).
- **Non-autonomous maximal regularity with Dini-type conditions** (Prüss–Schnaubelt 2001; Haak–Ouhabaz, Math. Ann. 363 (2015);
  Ouhabaz 2015; Dier–Zacher 2017; Fackler 2017, 2018; Achache–Ouhabaz 2019). All are parabolic, with $L^p$ conclusions; none is
  degenerate. **Not implied.** Haak–Ouhabaz, Thm 4.1, shows that operator-valued symbols with a square-Dini $x$-modulus give
  $L^2$-bounded pseudo-differential operators. This is the natural $L^2$ (not $L^\infty$) first step toward B6.
- **Degenerate and forward-backward equations** (Favini–Yagi; Paronetto 2004, 2020; Beals 1979; Baouendi–Grisvard 1968; Pyatkov;
  Showalter; Lizama–Ponce 2011; S. Bu, *Well-posedness of degenerate differential equations in Hölder continuous function spaces*,
  Front. Math. China 10 (2015), 239–248, DOI 10.1007/s11464-014-0368-4; Arendt–Batty–Bu, Studia Math. 160 (2004) 23–51,
  DOI 10.4064/sm160-1-2). These are linear, parabolic-type, or autonomous. Bu (2015), with Arendt–Batty–Bu, characterizes
  $C^\alpha$-well-posedness of autonomous $(Mu)'=Au+f$ on $\mathbb R$ by $M$-resolvent bounds, which our frozen operator satisfies. So the
  *Hölder* part of item (vii) and Corollary D′ may be reachable from the literature by localization (not checked in detail). The Dini
  case is not: $C^\omega$-to-$C^\omega$ multiplier bounds lose a factor $\int\omega/t$ at the Dini level. **Not implied.**

### 9.2 Square-Dini (B6)

No result was found in which square-Dini alone gives $L^\infty$ bounds on derivatives in an evolution setting. Known pattern:
square-Dini is the threshold for $L^2$, square-function, $A_\infty$ and $L^p$ conclusions (Haak–Ouhabaz 2015; Achache–Ouhabaz 2019;
Fefferman–Kenig–Pipher 1991; Dahlberg 1986; Auscher–Axelsson, Invent. Math. 184 (2011), for forward-backward first-order systems).
For pointwise gradient bounds it needs an extra stability or cancellation condition. The closest model is V. Maz'ya, R. McOwen,
*Differentiability of solutions to second-order elliptic equations via dynamical systems*, J. Differential Equations 250 (2011),
1137–1168, DOI 10.1016/j.jde.2010.06.023, arXiv:1004.1618 (checked). There, square-Dini plus uniform stability of an averaged
scale-ODE gives Lipschitz solutions, and without the extra condition solutions need not be Lipschitz. The ODE prototype is
Levinson (1948), $L^1$ perturbations, versus Hartman–Wintner (Amer. J. Math. 77 (1955) 45–86), $L^2$ perturbations with a factor
$\exp\int\mathrm{diag}$. Our Lemma W failure (Proposition WF) and McIntosh's abstract Kato counterexample (Remark W) point the same way.
**B6: OPEN AS FAR AS WE CAN TELL**, with some indication that it may need extra structure.

*Proposition WF* is, through Remark W, a failure of one half of an abstract Kato square root estimate. Its mechanism, a Hilbert-type
coupling across well-separated scales whose triangular truncation is unbounded, is presumably the one behind McIntosh's
counterexamples. We did not compare the constructions, so we make no novelty claim for Proposition WF: LIKELY KNOWN in that
language, not checked.

### 9.3 Searches done (condensed from the full log of the parallel search; counts are records returned or looked at)

- Citation index: `cites:W4293193617` (works citing [NZ]) returned 0. Record W4293193617. Title search on the [NZ] title: 2757 hits,
  top 10 looked at.
- arXiv API: `au:Zumbrun AND au:Nazarov` (1); `au:Zumbrun AND abs:degenerate` (10); `au:Zumbrun`, newest first (143, 40 looked at);
  `abs:Dini AND abs:"evolution equation"` (3); `abs:Dini AND abs:"maximal regularity"` (3); `abs:Dini AND abs:degenerate AND abs:"Hilbert
  space"` (1); `abs:"Dini mean oscillation"` (36); `abs:"square-Dini" OR abs:"square Dini"` (11); `au:McOwen AND au:Maz'ya` (8);
  `au:Ouhabaz AND abs:"non-autonomous"` (10); `au:Fackler AND abs:maximal` (10); `au:Dier AND au:Zacher` (3); `au:Auscher AND au:Axelsson`
  (7).
- arXiv API, zero hits: `abs:"forward-backward" AND abs:Dini`; `abs:"mixed type" AND abs:Dini`; `abs:degenerate AND abs:Dini AND
  abs:evolution`; `abs:Campanato AND abs:"operator-valued"`; `abs:Dini AND abs:abstract AND abs:parabolic`; `abs:"Sobolev type
  equation" AND abs:Dini`; `abs:implicit AND abs:evolution AND abs:Dini`; `abs:bisectorial AND abs:Dini`; `abs:"degenerate evolution"
  AND abs:"C^1"`. One hit each: `abs:"operator-valued" AND abs:Dini`; `abs:dichotomy AND abs:Dini AND abs:regularity`. Two hits:
  `abs:Dini AND abs:"non-autonomous"`.
- Full texts grepped (arXiv PDFs): 1402.1136, 1303.1166, 1601.08012, 1709.04216, 1601.05213, 1411.0139, 0911.4344, 2611.31039,
  2608.23056, 2012.00734.
- DOI-registry bibliographic queries (2 records each) for: Dong–Kim and Dong–Escauriaza–Kim (elliptic, parabolic); Y. Y. Li; Burch;
  Sperner; Kovats; Brezis; Hartman–Wintner (both papers); Li–Nirenberg; Ancona; Maz'ya–McOwen (four papers); Kozlov–Maz'ya;
  Paronetto (two); Lizama–Ponce; Showalter; Beals; Baouendi–Grisvard; Pogan–Zumbrun (two); Zumbrun (HYP2016); Favini–Yagi;
  Spanne; Peetre (two); Benedek–Calderón–Panzone; Rubio de Francia–Ruiz–Torrea; Yabuta; Arendt–Batty–Bu; Hytönen–Portal; Bu;
  Fefferman–Kenig–Pipher; Dahlberg; Kenig–Pipher; Levinson; Caffarelli–Fabes–Kenig; Fabes–Jerison–Kenig; Auscher–Axelsson (two);
  Arendt–Chill–Fornaro–Poupaud; Dong (laminates); Biagi–Bramanti–Stroffolini. Also McIntosh 1972 (this file, Remark W).
- Web search, 5 results each: "Zumbrun Princeton 2023 seminar degenerate evolution equation C^1 regularity Boltzmann"; "degenerate
  evolution equation Dini continuous C^1 regularity bounded weak solutions Hilbert space"; "Nazarov Zumbrun instantaneous smoothing
  ... cited ... 2024 2025 2026"; "forward-backward evolution equation (Ax)' self-adjoint indefinite bounded operator regularity Dini or
  Holder nonlinearity"; "Spanne ... mean oscillation over cubes"; "Bu degenerate differential equations (Mu)'=Au+f Holder ...";
  "operator-valued Fourier multipliers modulus of continuity OR Dini ... C^omega maximal regularity"; "abstract non-autonomous
  evolution equation A(t) Dini continuous in time classical solution ... Tanabe Sobolevskii"; "Hilbert space valued linear equation
  coefficient Dini continuous in time ... Campanato iteration operator-valued kernel degenerate"; "linearized steady Boltzmann
  half-space boundary singularity logarithmic derivative ..."; "square Dini condition Lipschitz bound derivative evolution equation
  ..."; "Dini continuity nonlinearity C^1 regularity forward-backward OR mixed type ... 2025 2026"; "Pyatkov forward-backward
  parabolic equations ...".
- Second open citation index: the citations of arXiv:2203.14862 were rate-limited twice (HTTP 429, no data). The citation lists of
  Pogan–Zumbrun KRM 2019 (5 records) and JDE 2018 (3 records) were retrieved; the log records no relevant hit among them.
- Checked by me on the DOI registry (DOI records): Dong–Kim 2017, Y. Y. Li 2017, Arendt–Batty–Bu 2004, Bu 2015, Maz'ya–McOwen 2011,
  McIntosh 1972; the data are as given in §9.1–§9.2 and §11.

## 10. Steps an auditor should attack hardest

1. **(K2) and its limit** (§2.2). Check $\mathcal F^{-1}[i\omega m_j](t)=K_j'(t)$, the identity $i\omega m_jA=\varphi(2^{-j}\cdot)I-m_j(I-P_0)$ (which uses
   $i\omega mA=I-m(I-P_0)$, with $A$ on the *right*), and
   $\sum_{|j|\le J}2^j\check\varphi(2^jt)=2^J\check\psi(2^Jt)-2^{-J-1}\check\psi(2^{-J-1}t)\to0$ for $t\ne0$. Everything uniform in $A$ rests on this.
2. **Lemma I, Steps 1–3** (§3). Check the domination used to differentiate under the integral twice (distance $\ge\frac18$ from
   $\operatorname{supp}\chi'$ and $\operatorname{supp}\chi_2'$). Check that the weak derivative of $Av$ on $U$ is $AV'$, so that $z=V'$ solves the
   homogeneous equation *classically* on $U$. Check the integration by parts that replaces $z$ by $V-q$; the operator order
   $K(t-s)(I-P_0)$ must be kept, since $K$ and $P_0$ do not commute.
3. **Lemma I, Step 4.** Check the one-dimensional inequality $\int_{-1/2}^{1/2}|\beta+bt|\,dt\ge|b|/4$ and the use of a unit vector
   $e=z_0/\|z_0\|$ in a complex Hilbert space (real part of the inner product).
4. **Lemma S and Proposition P** (§4.1). Check that $v=y-w$ satisfies the hypotheses of Lemma I on $W_r(t_0)$; the choice of $\kappa$ and
   $\rho_*$; the summation giving $\sum\phi_j\le5M_0$; the tail estimate with its three integral comparisons; and the passage from
   $\rho=\kappa^kr$ to general $\rho$ and to two points $s,t$.
5. **First pass of Theorem D** (§4.2). The Dini property must survive $\sigma\mapsto\sigma^{1/2}$; it does, since
   $\int_0\omega(L_0\sigma^{1/2})\frac{d\sigma}\sigma=2\int_0\omega(u)\frac{du}u$. If an auditor finds that the $L^2$ route needs more than
   Plancherel somewhere, the fallback is the $L^p$ theorem of item (vii).
6. **Claim S(b)** (§7). Check the ranges of $\tau_n(t)$ on $[1-2\alpha_k,1-\alpha_k)$, the upper bound $\|x'(t)\|^2\le C_x^2k$, and that
   $D\mathcal G(x(t))$ is the rank-one map of `lem:jet` (for (b) only; (a) holds for every $\mathcal G$).
7. **Proposition B6-cond** (§6.3). Check the extension of (K3) to compactly supported $L^2$ functions, the near/far splitting at a
   Lebesgue point, the Minkowski step $|\sigma|\le2|\sigma+\tau|$, and the weighted $L^p$ absorption (Young in $L^{p/2}$, with finiteness
   from paper Prop. `prop:Lp`). The proposition is only as good as Lemma W, which is false in general (Proposition WF).
8. **Proposition WF** (§6.3) and the numerics (§8). Check the orientation: $\zeta(s)=K(s)^*u$ solves $(A\zeta)'=-(I-P_0^*)\zeta$, so $Q=P_0^*$
   enters $\hat\zeta=(i\omega A+I-Q)^{-1}u$. Check the energy inequality $\int\langle A\zeta,\zeta\rangle\le2(1+\gamma)\int s\|\zeta\|^2$ and the
   Schur-complement limit in step (3) (the inverse on the slow block tends to $0$). Check the bipartite cancellations in step (4),
   which make the $n$-th limit coordinate exactly $((I+T_+Q)u)_n/(1+i\tau)$, and the Toeplitz norm bound $\|Q\|\le\gamma$ in step (1).
9. **Novelty of the Hölder endpoint.** Check whether Corollary D′ (and the Hölder part of item (vii)) already follows from Bu (2015)
   and Arendt–Batty–Bu (2004) by localization (§9.1). The Dini statement does not follow from them.
10. **Remark S′** (§7) is conditional. Its missing input is the chord bound of paper Lemma `lem:A-free` with variable amplitudes.

## 11. Proposed text for the N180 sheet

*Placement:* a new item after (vii). The label is left as (N). LaTeX macros as on the sheet (`\cG`, `\bH`).

```latex
\item[(N)] (Dini nonlinearities, any $A$) Let $A$ be any bounded self-adjoint operator, $\gamma<1$, and
$\cG\in C^1$ with $\cG(0)=0$ and $\sup\|D\cG\|\le\gamma$. Suppose that $D\cG$ is Dini continuous on bounded sets:
$\|D\cG(u)-D\cG(v)\|\le\omega_R(\|u-v\|)$ for $\|u\|,\|v\|\le R$, with $\int_0^1\omega_R(r)\,dr/r<\infty$. Then every bounded weak
solution is $C^1$ on $(0,\infty)$. On compact subintervals, $\|x'(t)-x'(s)\|\le C\int_0^{L|t-s|^{1/2}}\omega_R(r)\,dr/r+C|t-s|^{\theta/2}$
for $|t-s|$ small and every $\theta<1$, with $R=\|x\|_{L^\infty}$ and $L$ a local bound for $\|x'\|$. Only a Dini modulus of $D\cG$
along the trajectory is used. If $D\cG$ is $\alpha$-H\"older on bounded sets with $0<\alpha<1$, then $x'$ is locally $\alpha$-H\"older,
which is the endpoint of (vii). If $D\cG(x(t))$ commutes with $A$ for all $t$, every bounded weak solution is locally Lipschitz,
and no modulus is needed. In example (v) the modulus of $D\cG$ along the curve at the singular point is of exact order
$(\log\frac1r)^{-1/2}$. It is neither Dini nor square-Dini, and (N) shows that no choice of $\cG$ realizing that curve has a Dini
modulus along it.
```

*Mechanism paragraph (after "Mechanism of (vii)"):*

```latex
Mechanism of (N): freeze $P(t)=D\cG(x(t))$ at a time $t_0$ on a window of length $r$. The kernel $K$ of
$(i\omega A+I-P(t_0))^{-1}$ satisfies $\|K(t)\|\le C/|t|$, $\|K'(t)\|\le C/t^2$ and the identity $K'(t)A=-K(t)(I-P(t_0))$ for $t\ne0$,
uniformly in $A$ and with no commutation. The identity moves $A$ off the unknown. It gives an interior estimate for the frozen
homogeneous equation that does not see $\|A\|$, which after rescaling a window to unit length becomes $\|A\|/r$. An $L^2$ Campanato
iteration over the windows $\kappa^jr$ then converges when $\sum_j\omega(\kappa^jr)<\infty$, that is, when the modulus is Dini.
```

*Change to "Also open" (replace the sentence beginning "Also open: the weakest modulus"):*

```latex
Also open: the weakest modulus of continuity of $D\cG$ that forces Lipschitz solutions. By (N) a Dini modulus
($\int_0\omega(r)\,dr/r<\infty$) gives even $C^1$ solutions. In example (v) the modulus along the curve at its singular point is of
order $(\log\frac1r)^{-1/2}$, which fails even the square-Dini condition $\int_0\omega(r)^2\,dr/r<\infty$. So in the scale
$\omega(r)=(\log\frac1r)^{-\beta}$, (N) covers $\beta>1$ and (v) sits at $\beta=\frac12$. The range $\frac12<\beta\le1$ is open; in particular
it is not known whether square-Dini suffices. The frozen-coefficient square-function bound that would give this by the method of (N)
is false for general non-commuting couplings, so a proof would have to use the structure of $D\cG(x(t))$ along the trajectory.
Also open: the gap between $c/p$ and $C/\sqrt p$ in (vi).
```

*Novelty and credit paragraph (after the one for (vii)):*

```latex
\noindent\emph{Novelty and credit for (N).} We found no earlier statement of (N). \cite{NZ} has no citing works, and
\cite[Remark~1.4]{NZ} gives $C^1$ solutions only for $\cG\in C^2$. The method is the standard one for Dini-continuous
coefficients in elliptic regularity \cite{DK17,Li17}: freezing, an interior estimate for the frozen problem, and a Campanato
iteration that turns a Dini modulus into $\int_0^r\omega(s)\,ds/s$. The new ingredient is the interior estimate for the frozen
degenerate equation uniformly in $A$, through the identity $K'A=-K(I-P(t_0))$. In the H\"older case the frozen problem also has
$C^\alpha$ maximal regularity by the operator-valued multiplier theorem of \cite{ABB} (see \cite{Bu15} for degenerate equations).
This may give the H\"older statements by a perturbation argument, which we have not checked, but it does not reach the Dini case.
```

(The sheet's existing disclosure sentence, on how the proofs in that section were generated, already covers (N) and should not be
repeated.)

*Bibitems (data checked on the DOI registry, §9.3):*

```latex
\bibitem{DK17} H.~Dong, S.~Kim, \emph{On $C^1$, $C^2$, and weak type-$(1,1)$ estimates for linear elliptic operators}, Comm.\ Partial Differential Equations \textbf{42} (2017), no.~3, 417--435; arXiv:1607.04361.
\bibitem{Li17} Y.~Y.~Li, \emph{On the $C^1$ regularity of solutions to divergence form elliptic systems with Dini-continuous coefficients}, Chin.\ Ann.\ Math.\ Ser.~B \textbf{38} (2017), no.~2, 489--496; arXiv:1605.00535.
\bibitem{ABB} W.~Arendt, C.~Batty, S.~Bu, \emph{Fourier multipliers for H\"older continuous functions and maximal regularity}, Studia Math.\ \textbf{160} (2004), no.~1, 23--51.
\bibitem{Bu15} S.~Bu, \emph{Well-posedness of degenerate differential equations in H\"older continuous function spaces}, Front.\ Math.\ China \textbf{10} (2015), no.~2, 239--248.
```
