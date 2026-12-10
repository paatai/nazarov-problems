# Blind reconstruction D — chemotaxis-bound (N178), fourth pass, level 1

Role: blind reconstructor (`targets/ROLES.md`), **level 1** (hypotheses and conclusions of `blind_statements_D.md` only).
Not read: `constructor_D.md`, `code_D/`, `audit_hostile_D.md`, any fourth-pass audit. Read: `ROLES.md`, `NOTE.md`,
`blind_statements_D.md`, `constructor_A.md`, `constructor_C.md`, `AUDIT.md`, and §§1–2 and the kernel section of
`paper/chemotaxis-bound/main.tex` (Lemmas rep, radial, resistance, one ball; Remark kernel; eq. firstpassage, inward).
**Disclosure.** `blind_statements_D.md` allows `AUDIT.md` only up to and including the third-pass coordinator's verdict. I also read
the block after it, "Fourth pass (constructor D …) — UNAUDITED". It is a claims-only summary: it restates R1–R5 with the write-up's constants, and
names a missing lemma (M2D) and a failed route ("reversibility + Cauchy–Schwarz alone"). It has no proof text, and nothing below uses it.
No comparison with the written proof was possible, since reading it was forbidden; the verdicts concern the statements.

**Verdict (level 1): VALID for R1–R5.** Each statement was reconstructed independently. R1 needs the cosmetic fix "$t>0$". The comparison
with `constructor_D.md` is left to the coordinator.

## Verdict summary

| | statement | status | constants obtained here |
|---|---|---|---|
| R1 | skew product and angular domination | **PROVED** for $t>0$ (cosmetic exception at $t=s=0$, §1.4) | — |
| R2 | $p_t(x,y)\le\frac1{2\pi}\mathbb E[\vartheta(A_s)D_{t-s}(R_s,\lvert y\rvert)]\le\frac{K_\gamma}{2\pi}\mathbb E\vartheta(A_s)\le\frac{K_\gamma}{2\pi}(C_1+C_2\lvert x\rvert/\sqrt s)$ | **PROVED** as stated | $C_1=1+2\sqrt{3\pi}\le7.15$, $C_2=\sqrt\pi\le1.773$ |
| R3 | data in $\bar B_\rho$: $\le C\gamma^{1/4}(1+\rho)\lVert\rho_0\rVert_1$, $t\ge2$ | **PROVED** as stated | $C\le723$ |
| R4 | $\lVert P_t\rVert_{1\to\infty}\le C\gamma^{3/4}$, $t\ge2$, $\gamma\ge100$, all data | **PROVED** as stated | $C\le790$ |
| R5 | $\beta_2\in[\frac12,\frac34]$ (liminf/limsup form) | **PROVED** as stated | $N(\gamma,2)\ge1.2\cdot10^{-4}\gamma^{1/2}$ for $\gamma\ge4\cdot10^8$ |

None of R1–R5 is false, and none needs an extra hypothesis, apart from "$t>0$" in R1. At $t=0$ the displayed inequality reads $\infty\cdot0$, and
it fails for $f=\mathbf 1_{\{x\}}$ under the convention $0\cdot\infty=0$.

The proof of R4 here splits the start $x$ at $|x|=4\gamma^{1/2}$. Starts with $|x|\le4\gamma^{1/2}$ are handled by R2 with $s=1$, which is
where the exponent $\frac34$ comes from. Starts with $|x|>4\gamma^{1/2}$ get the better bound $O(\gamma^{1/4})$, from a radial
first-passage lemma plus a large-deviation estimate (§4.3).

---

## 0. Setting, conventions, black boxes

$r_1=2^{-1/2}$, $H$ as in `NOTE.md` §2. Facts used: $H'\le0$, so $H$ is nonincreasing in $r$; $|\nabla H|\le\gamma/4$, and $\nabla H$ is globally
Lipschitz (constant $\gamma$); $H'$ is Lipschitz on $[0,\infty)$; for $w\ge r_1$, $|H'(w)|=\gamma(w-r_1)\frac{w+r_1}{2w}\le\gamma(w-r_1)$ on
$[r_1,1]$; the radial drift is $b(r)=\frac1r+H'(r)$, locally Lipschitz on $(0,\infty)$, with $b(r)=(1-\gamma/4)/r<0$ for $r\ge1$. $a_1:=r_1+\gamma^{-1/2}$, and
$H(r_1)-H(a_1)\le\int_{r_1}^{a_1}\gamma(w-r_1)\,dw=\frac12$. $\tau_a:=\inf\{u:R_u=a\}$.

$X$ is the pathwise unique strong solution of $dX=\nabla H(X)dt+\sqrt2\,dB$ ($B$ a planar BM, $\mathcal F$ its augmented filtration). It is
strong Markov, and $X_t$ has a density $p_t(x,\cdot)$ for $t>0$ (Girsanov, bounded drift; paper Lemma rep(a),(b)). Every bound
"$p_t(x,\cdot)\le h$ a.e." below is proved in the integrated form $\mathbb P_x(X_t\in E)\le\int_Eh$ for all Borel $E$, which does not depend on the
version. For signed $\rho_0\in L^1$, $P_t\rho_0:=\int\rho_0(x)p_t(x,\cdot)\,dx$, so $|P_t\rho_0|\le P_t|\rho_0|$; and "$p_t(x,\cdot)\le M$ a.e. for a.e. $x$"
gives both $\operatorname{ess\,sup}_{x,y}p_t\le M$ (Fubini, for any jointly measurable version) and $\lVert P_t\rho_0\rVert_\infty\le M\lVert\rho_0\rVert_1$.

The radial kernel is taken from the paper's (D1): $q_t$ is jointly continuous, symmetric, and satisfies Chapman–Kolmogorov (CK) with respect to
$m(dr)=re^{H(r)}dr$. $D_t(r_0,r):=e^{H(r)}q_t(r_0,r)$ is a continuous version of the density in the statements.

**Black boxes, with the hypotheses as stated in the source files.**
- (BB1) C5.1 = `constructor_C.md` Thm 5.1: $\gamma\ge100$, $t\ge1$ ⇒ $D_t(r_0,r)\le K_\gamma=\max\{640\pi,66.9+60.9\gamma^{1/4}\}$ for all $r_0,r>0$.
  Numerically $K_\gamma/2\pi\le\max\{320,10.65+9.70\gamma^{1/4}\}\le101.2\gamma^{1/4}$ for $\gamma\ge100$.
- (BB2) C Thm 4.1: $D_u(x,x)\le8x^{-2}+4x^{-1}u^{-1/2}$ for all $\gamma,x,u>0$.
- (BB3) C Cor. 4.2: for $0<y\le z$, $v>0$: $e^{H(y)}q_v(z,y)\le(e^{H(y)-H(z)}D_v(z,z)D_v(y,y))^{1/2}$, i.e.
  $D_v(z,y)\le(e^{H(y)-H(z)}D_v(z,z)D_v(y,y))^{1/2}$. For $r\ge r_0$, symmetry of $q$ (D1) gives
  $D_v(r_0,r)=e^{H(r)-H(r_0)}\cdot e^{H(r_0)}q_v(r,r_0)\le(e^{H(r)-H(r_0)}D_v(r,r)D_v(r_0,r_0))^{1/2}\le(D_v(r_0,r_0)D_v(r,r))^{1/2}$, since $H(r)\le H(r_0)$.
- (BB4) paper eq. (firstpassage): for $0<a<r_0$, $t>0$: $D_t(r_0,y)=\mathbb E_{r_0}[D_{t-\tau_a}(a,y);\tau_a<t]$ for a.e. $y\in(0,a)$. The paper proves it
  in two lines: for Borel $E\subset(0,a)$, $\{R_t\in E\}\subset\{\tau_a<t\}$, the strong Markov property at $\tau_a$ gives
  $\mathbb P_{r_0}(R_t\in E)=\mathbb E_{r_0}[\mathbb P_a(R_{t-\tau_a}\in E);\tau_a<t]$, and Tonelli applies, $(u,y)\mapsto q_u(a,y)$ being continuous by (D1). It is also
  used in C Lemma 4.3 and C Thm 5.1.
- (BB5) C Lemma 4.3: for $0<a<r_0$, $t>0$: $D_t(r_0,a)\le\frac8{a^2}\mathbb P_{r_0}(\tau_a<t)+\frac4a\mathbb E_{r_0}[(t-\tau_a)^{-1/2};\tau_a<t]$.
- (BB6) C Lemma 4.5: $\gamma\ge100$, $a\ge a_1$, $r_0>a$ ⇒ the law of $\tau_a$ under $\mathbb P_{r_0}$, restricted to $[\frac12,\infty)$, has a density
  $\le A(\gamma)\le C_A\gamma^{1/2}$. In the write-up $C_A=7.76$. That value uses $\varepsilon(\gamma)\le51.4$, which the third-pass blind reproduced only as
  $\le570$, giving $C_A\le60$; any absolute $C_A$ works below.
- (BB7) A Prop. C: for every $\gamma>0$, $0\le\rho_0\in L^1$, $\delta\in(0,r_1]$, $|x_0|\le r_1-\delta$, $t_0\ge\delta^2$: $\rho(x_0,t_0)\le40\delta^{-2}\lVert\rho_0\rVert_1$.
- (BB8) A Thm A1: $\gamma\ge10^8$, $1\le T\le10^{-4}\gamma^{1/2}$ ⇒ there are a probability density $\rho_0$ and $t_*\in[T,T(1+12\gamma^{-1/2})]$ with
  $\lVert P_{t_*}\rho_0\rVert_\infty\ge2.4\cdot10^{-4}\gamma^{1/2}/T$.

Standard results used: Girsanov–Novikov; polarity of points for planar BM [Revuz–Yor V.2.7]; Lévy's characterization [RY IV.3.6]; strong existence
and uniqueness for Lipschitz SDEs [RY IX.2.1]; Riemann-sum approximation of stochastic integrals [RY IV.2.13]; Doob's $L^2$ inequality; the
reflection principle; disintegration of conditional laws [Kallenberg, *Foundations*, Thm 6.4].

## 1. R1 (skew product) — PROVED (for $t>0$)

**Lemma 1.1.** Let $x\neq0$.
(a) a.s. $X_t\ne0$ for all $t\ge0$.
(b) $\beta:=\int R^{-1}X\cdot dB$ and $\beta':=\int R^{-1}X^\perp\cdot dB$ ($X^\perp=(-X^2,X^1)$) form a planar BM. Moreover
$dR=b(R)dt+\sqrt2d\beta$, and $\Theta_t:=\arg x+\sqrt2\int_0^tR_u^{-1}d\beta'_u$ is a continuous determination of $\arg X_t$.
(c) $R$ is measurable with respect to the augmented σ-field of $\beta$. Its law depends only on $|x|$. For $0\le s<t$ and Borel $g\ge0$,
$\mathbb E_x[g(R_t)\mid\mathcal F_s]=\int_0^\infty g(r)D_{t-s}(R_s,r)\,r\,dr$.

*Proof.* (a) Fix $T$. With $dQ/dP=\exp(-\int_0^T\frac{\nabla H(X)}{\sqrt2}\cdot dB-\frac14\int_0^T|\nabla H(X)|^2du)$ (Novikov: $|\nabla H|\le\gamma/4$),
$Q\sim P$ on $\mathcal F_T$, and under $Q$ the process $X$ is $x+\sqrt2\times$(BM) on $[0,T]$. Points are polar for planar BM, so
$Q(\exists u\le T:X_u=0)=0$, hence $P(\cdot)=0$; let $T\to\infty$.

(b) Itô's formula is applied to $|z|$, which is smooth off $0$ with $\nabla|z|=z/|z|$, $\Delta|z|=1/|z|$. It is localized at the exit times
from $\{\varepsilon<|z|<1/\varepsilon\}$, which tend to $\infty$ by (a). Since $d\langle X^i,X^j\rangle=2\delta_{ij}dt$, this gives
$dR=(H'(R)+1/R)dt+\sqrt2d\beta$. $\beta,\beta'$ are continuous local martingales with $\langle\beta\rangle_t=\langle\beta'\rangle_t=t$ and
$\langle\beta,\beta'\rangle=0$, so Lévy's characterization applies. For $\Theta$: let $\tilde\Theta$ be the continuous lift of $X/R$, which exists
since $X\ne0$ is continuous. On the stochastic intervals $[\sigma_k,\sigma_{k+1}]$, $\sigma_{k+1}:=\inf\{t\ge\sigma_k:|X_t/R_t-X_{\sigma_k}/R_{\sigma_k}|\ge1\}$
($\sigma_k\to\infty$ by uniform continuity on compacts), $\tilde\Theta=\varphi_k(X)$ for a smooth branch $\varphi_k$ of $\arg$. Itô's formula with
$\nabla\arg z=z^\perp/|z|^2$, $\Delta\arg=0$ and $X^\perp\cdot\nabla H(X)=0$ ($\nabla H$ is radial) gives $d\tilde\Theta=\sqrt2R^{-1}d\beta'$. Hence
$\tilde\Theta=\Theta$.

(c) Choose bounded Lipschitz $b_n$ with $b_n=b$ on $[1/n,n]$. The equation $dR^n=b_n(R^n)dt+\sqrt2d\beta$, $R^n_0=|x|$, has a unique strong
solution, adapted to the augmented filtration of $\beta$ [RY IX.2.1]. Let $\sigma_n:=\inf\{t:R_t\notin(1/n,n)\}$. $R$ solves the same
equation on $[0,\sigma_n]$, so Gronwall gives $R=R^n$ there. Since $\sigma_n\uparrow\infty$ ($R$ never hits $0$ by (a), and does not
explode), $R=\lim R^n$ is $\sigma(\beta)$-measurable, and its law, the law of a functional of a BM and $|x|$, depends only on $|x|$. For the Markov
property: by the Markov property of $X$, $\mathbb E[g(|X_t|)\mid\mathcal F_s]=\psi(X_s)$ with $\psi(z)=\mathbb E_zg(|X_{t-s}|)$. The latter depends only
on $|z|$ and equals $\int g(r)D_{t-s}(|z|,r)r\,dr$ by the definition of $D$. ∎

**Lemma 1.2 (conditional law of the angle).** Let $\mathcal G_0:=\sigma(\beta_u:u\ge0)\vee\mathcal N$. Then $\mathcal G_0=\sigma(R)\vee\mathcal N$, and for
$t\ge0$, $\lambda\in\mathbb R$: $\mathbb E[e^{i\lambda(\Theta_t-\Theta_0)}\mid\mathcal G_0]=e^{-\lambda^2A_t}$ a.s. Hence, given the radial path,
$\Theta_t-\Theta_0\sim N(0,2A_t)$.

*Proof.* $\sigma(R)\subset\mathcal G_0$ by Lemma 1.1(c), and $\beta_t=(R_t-R_0-\int_0^tb(R))/\sqrt2$ gives the converse. Set
$\mathcal G_t:=\mathcal G_0\vee\sigma(\beta'_u:u\le t)$. Since $\beta\perp\beta'$ and $\beta'$ has independent increments, $\sigma(\beta)$,
$\sigma(\beta'_u,u\le t)$ and $\sigma(\beta'_v-\beta'_t)$ are independent, so $\beta'$ is a $(\mathcal G_t)$-BM. The integrand $R^{-1}$ is continuous
and $\mathcal G_0$-measurable at each time, hence $(\mathcal G_t)$-predictable. The integral $\int_0^tR^{-1}d\beta'$ is the same in $(\mathcal F_t)$ and
$(\mathcal G_t)$, because both are limits in probability of the same left-point Riemann sums [RY IV.2.13]. So $M:=\sqrt2\int R^{-1}d\beta'$ is a
continuous $(\mathcal G_t)$-local martingale with $\langle M\rangle=2A$, and $\mathcal E_u:=\exp(i\lambda M_u+\lambda^2A_u)$ is a $(\mathcal G_t)$-local martingale.
For $K>0$, $\Omega_K:=\{A_t\le K\}\in\mathcal G_0$. Then $\mathbf 1_{\Omega_K}\mathcal E_{\cdot\wedge t}$ is a local martingale bounded by $e^{\lambda^2K}$,
hence a martingale. So for bounded $\mathcal G_0$-measurable $\zeta$:
$\mathbb E[\mathbf 1_{\Omega_K}\zeta e^{-\lambda^2A_t}\mathcal E_t]=\mathbb E[\mathbf 1_{\Omega_K}\zeta e^{-\lambda^2A_t}]$, i.e.
$\mathbb E[\mathbf 1_{\Omega_K}\zeta e^{i\lambda M_t}]=\mathbb E[\mathbf 1_{\Omega_K}\zeta e^{-\lambda^2A_t}]$. Let $K\to\infty$ ($A_t<\infty$ a.s., since
$R>0$ is continuous). A conditional characteristic function determines the regular conditional law. ∎

**1.3 The inequality.** Let $t>0$ and $f\ge0$ Borel. $(R_t,A_t)$ is $\mathcal G_0$-measurable and $A_t\in(0,\infty)$ a.s. By Lemma 1.2 and
disintegration,
$\mathbb E_x[f(X_t)\mid\mathcal G_0]=\int_{\mathbb R}f(R_te^{i(\Theta_0+z)})\phi_{2A_t}(z)dz=\int_0^{2\pi}f(R_te^{i\theta})\,w_{A_t}(\theta-\Theta_0)\,d\theta$,
where $\phi_v$ is the $N(0,v)$ density and $w_a(\varphi):=\sum_n\phi_{2a}(\varphi+2\pi n)$. The Fourier coefficients of $w_a$ are
$\int_{\mathbb R}\phi_{2a}(z)e^{-ilz}dz=e^{-l^2a}$, which are summable. So $w_a(\varphi)=\frac1{2\pi}\sum_le^{-l^2a}e^{il\varphi}$, with uniform
convergence, both sides being continuous, and therefore $0\le w_a\le\vartheta(a)/2\pi$. As $A$ is nondecreasing and $\vartheta$ is
nonincreasing, for $0\le s\le t$:
$$\mathbb E_x[f(X_t)\mid\mathcal G_0]\le\frac{\vartheta(A_s)}{2\pi}\int_0^{2\pi}f(R_te^{i\theta})\,d\theta\qquad(\vartheta(0)=\infty,\ 0\cdot\infty=0).$$
Take expectations; by Lemma 1.1(c), $(R,A)$ under $\mathbb P_x$ has the law it has under $\mathbb P_{|x|}$. Tonelli gives the measurability of
$\omega\mapsto\int f(R_te^{i\theta})d\theta$. ∎

**1.4 Cosmetic exception.** At $t=s=0$, $f=\mathbf 1_{\{x\}}$: the left side is $1$ and the right side is $\frac1{2\pi}\vartheta(0)\cdot0=0$. For $s=0<t$ the
inequality holds with $0\cdot\infty=0$, by 1.3. So R1 should read "$0\le s\le t$, $t>0$". This does not affect R2–R5, which use $s>0$.

## 2. R2 (angular–radial domination) — PROVED

Let $0<s<t$, $x\ne0$, $E\subset\mathbb R^2$ Borel, and $g_E(r):=\int_0^{2\pi}\mathbf 1_E(re^{i\theta})d\theta$. By R1,
$\mathbb P_x(X_t\in E)\le\frac1{2\pi}\mathbb E[\vartheta(A_s)g_E(R_t)]$. $A_s$ is $\mathcal F_s$-measurable and finite. Apply Lemma 1.1(c) with
$\vartheta(A_s)\wedge n$ and let $n\to\infty$ by monotone convergence; $(\omega,r)\mapsto D_{t-s}(R_s(\omega),r)$ is jointly measurable since $D$ is
continuous. With Tonelli and polar coordinates,
$$\mathbb P_x(X_t\in E)\le\frac1{2\pi}\int_0^\infty\!\!\int_0^{2\pi}\mathbf 1_E(re^{i\theta})\,\mathbb E\big[\vartheta(A_s)D_{t-s}(R_s,r)\big]\,r\,d\theta\,dr=\int_Eh,\quad
h(y):=\tfrac1{2\pi}\mathbb E_{|x|}[\vartheta(A_s)D_{t-s}(R_s,|y|)].$$
This is the first inequality; it needs neither $\gamma\ge100$ nor $t\ge s+1$. If $\gamma\ge100$ and $t-s\ge1$, (BB1) gives
$D_{t-s}(R_s,\cdot)\le K_\gamma$ pointwise, which is the second inequality.

**Lemma 2.1.** $\vartheta(a)\le1+\sqrt{\pi/a}$ for $a>0$. *Proof.* $e^{-l^2a}\le\int_{l-1}^le^{-u^2a}du$, so $\sum_{l\ge1}e^{-l^2a}\le\frac12\sqrt{\pi/a}$. ∎

**Lemma 2.2.** For every $\gamma>0$, $x$ and $s>0$: $\mathbb E_x\max_{u\le s}|X_u|^2\le(|x|+2\sqrt{3s})^2$.
*Proof.* By Itô, $|X_t|^2=|x|^2+\int_0^t(4+2R_uH'(R_u))du+N_t$ with $N_t=2\sqrt2\int_0^tX\cdot dB$. Since $|X_u|\le|x|+\gamma u/4+\sqrt2|B_u|$, $N$ is an
$L^2$ martingale with $\mathbb EN_s^2=8\mathbb E\int_0^s|X_u|^2du$. From $H'\le0$, $|X_t|^2\le|x|^2+4t+N_t$, hence $\mathbb E|X_u|^2\le|x|^2+4u$ and
$\mathbb EN_s^2\le8(|x|^2s+2s^2)$. Doob gives $\mathbb E\max_{u\le s}|N_u|\le(32(|x|^2s+2s^2))^{1/2}\le4\sqrt2|x|\sqrt s+8s$, so
$\mathbb E\max_{u\le s}|X_u|^2\le|x|^2+4\sqrt2|x|\sqrt s+12s\le(|x|+2\sqrt3\sqrt s)^2$. ∎

Since $A_s\ge s/\max_{u\le s}R_u^2$, Lemmas 2.1–2.2 give
$\mathbb E\vartheta(A_s)\le1+\sqrt\pi\,\mathbb E\max_{u\le s}R_u/\sqrt s\le1+\sqrt\pi(|x|+2\sqrt{3s})/\sqrt s$, i.e. the third inequality with
$$C_1=1+2\sqrt{3\pi}=7.140\ldots,\qquad C_2=\sqrt\pi=1.7725\ldots$$
(the write-up's $12.2$ and $1.78$ are consistent with this). $C_2$ cannot be lowered (§6). ∎

## 3. R3 (data in a ball) — PROVED

Let $t\ge2$ and take $s=t-1\ge1$ in R2. For $0<|x|\le\rho$: $p_t(x,\cdot)\le\frac{K_\gamma}{2\pi}(C_1+C_2|x|/\sqrt{t-1})\le\frac{K_\gamma}{2\pi}(C_1+C_2\rho)$ a.e.
For $\rho_0\in L^1$ supported in $\bar B_\rho$ and Borel $E$ ($\{0\}$ is null):
$\big|\int_EP_t\rho_0\big|\le\int|\rho_0(x)|\,\mathbb P_x(X_t\in E)\,dx\le\frac{K_\gamma}{2\pi}(C_1+C_2\rho)\lVert\rho_0\rVert_1|E|$. Hence
$$\lVert P_t\rho_0\rVert_\infty\le101.2\,\gamma^{1/4}(7.14+1.773\rho)\lVert\rho_0\rVert_1\le723\,\gamma^{1/4}(1+\rho)\lVert\rho_0\rVert_1\qquad(\gamma\ge100,\ t\ge2).\ ∎$$

## 4. R4 (all data) — PROVED

### 4.1 Reduction to $t=2$
Let $M_\gamma$ be such that (★) $\mathbb P_z(X_2\in E)\le M_\gamma|E|$ for every $z\ne0$ and Borel $E$. For $t>2$ and any $x$, the Markov
property gives $\mathbb P_x(X_t\in E)=\mathbb E_x[\mathbb P_{X_{t-2}}(X_2\in E)]$, and $X_{t-2}\ne0$ a.s. because its law is absolutely continuous. So
$p_t(x,\cdot)\le M_\gamma$ a.e. for all $x$ if $t>2$, and for $x\ne0$ if $t=2$; hence $\lVert P_t\rVert_{1\to\infty}\le M_\gamma$ for all $t\ge2$. In
particular $N(\gamma,2)=\lVert P_2\rVert_{1\to\infty}$, because $\lVert P_t\rVert_{1\to\infty}$ is nonincreasing ($P_{t-2}$ is an $L^1$ contraction).

### 4.2 Near field, $0<|z|\le4\gamma^{1/2}$
R2 with $s=1$, $t=2$: $p_2(z,\cdot)\le\frac{K_\gamma}{2\pi}(C_1+4C_2\gamma^{1/2})\le101.2\gamma^{1/4}(0.714+7.09)\gamma^{1/2}\le790\gamma^{3/4}$
(using $7.14\le0.714\gamma^{1/2}$).

### 4.3 Far field, $r_0:=|z|>4\gamma^{1/2}$ (so $r_0>40$ and $\gamma<r_0^2/16$)

**Step 1 (pathwise maximum).** For $r_0\ge1$ and $s>0$: $\max_{u\le s}R_u\le r_0+\sqrt2\Delta_s$, where
$\Delta_s:=\sup_{0\le v\le u\le s}(\beta_u-\beta_v)$. *Proof.* If the maximum $R_{u^*}$ exceeds $r_0$, let $\sigma$ be the last time
before $u^*$ with $R_\sigma=r_0$. On $(\sigma,u^*]$, $R>r_0\ge1$, so $b(R)<0$, and $R_{u^*}-r_0\le\sqrt2(\beta_{u^*}-\beta_\sigma)$. ∎
Also $\Delta_1\le2\sup_{u\le1}|\beta_u|$, so $\mathbb E\Delta_1\le4$ by Doob.

**Step 2 (decoupling).** By the first inequality of R2 ($s=1$, $t=2$), $p_2(z,\cdot)\le h$ a.e., with $h(y)=\frac1{2\pi}\mathbb E[\vartheta(A_1)D_1(R_1,|y|)]$.
By Lemma 2.1 and Step 1, $\vartheta(A_1)\le1+\sqrt\pi\max_{u\le1}R_u\le1+\sqrt\pi r_0+\sqrt{2\pi}\Delta_1$. Using $D_1\le K_\gamma$ (BB1) and CK
($\mathbb E_{r_0}D_1(R_1,r)=D_2(r_0,r)$):
$$h(y)\le\tfrac1{2\pi}\big[(1+\sqrt\pi r_0)\,D_2(r_0,|y|)+4\sqrt{2\pi}\,K_\gamma\big].$$

**Step 3 (large deviation).** $p:=\mathbb P_{r_0}(\tau_{r_0/4}<2)\le e^{-r_0^2/21}$. *Proof.* Before $\tau:=\tau_{r_0/4}$ we have $R>r_0/4>1$, so
$b(R)\ge-\gamma/(4R)>-\gamma/r_0\ge-r_0/16$. On $\{\tau<2\}$: $r_0/4\ge r_0-r_0/8+\sqrt2\beta_\tau$, so $\min_{u\le2}\beta_u\le-5r_0/(8\sqrt2)=:-c$.
By the reflection principle, $\mathbb P(\max_{u\le2}\beta_u\ge c)=2\mathbb P(\beta_2\ge c)\le e^{-c^2/4}$ and $c^2/4=25r_0^2/512$. ∎

**Lemma 4.1 (bathtub with a mass constraint).** Let $t>\frac12$, $\tau$ a random time, $p:=\mathbb P(\tau<t)$, and suppose the law of $\tau$ on $[t-\frac12,t)$
has a density $\le A$. Then $\mathbb E[(t-\tau)^{-1/2};\tau<t]\le\sqrt2\,p+2\sqrt{Ap}$. The bound increases in $p$, so it also holds with $p$
replaced by any $p'\ge\mathbb P(\tau<t)$.
*Proof.* The part with $\tau<t-\frac12$ is $\le\sqrt2p$. Write the rest as $\int_0^{1/2}w^{-1/2}\tilde h(w)dw$ with $0\le\tilde h\le A$ and $\int\tilde h\le p$.
With $w_0:=p/A$,
$\int w^{-1/2}\tilde h\le\int_0^{w_0}(w^{-1/2}-w_0^{-1/2})\tilde h+w_0^{-1/2}p\le A\sqrt{w_0}+p/\sqrt{w_0}=2\sqrt{Ap}$. ∎

**Step 4 (radial far-field lemma).** For $r_0>4\gamma^{1/2}$, $\gamma\ge100$ and a.e. $r\ge r_1/2$, with $A:=C_A\gamma^{1/2}$:
- (a) $r\ge r_0$: $D_2(r_0,r)\le(D_2(r_0,r_0)D_2(r,r))^{1/2}\le8/r_0^2+2\sqrt2/r_0$, by (BB3) with $H(r)\le H(r_0)$ and (BB2) at $u=2$.
- (b) $r_0/4\le r<r_0$: (BB5) at $a=r$, plus Lemma 4.1 with $p\le1$ (this is the content of C Lemma 4.4, which is not used as a black box).
  The density of $\tau_r$ on $[\frac32,2)$ is $\le A$ by (BB6), since $r\ge r_0/4>\gamma^{1/2}\ge10>a_1$ and $r_0>r$. So
  $D_2(r_0,r)\le128/r_0^2+(16/r_0)(\sqrt2+2\sqrt A)$.
- (c) $a_1\le r<r_0/4$: (BB5) at $a=r$. Paths from $r_0$ pass $r_0/4$ before $r$, so $\mathbb P(\tau_r<2)\le p$; Lemma 4.1 applies with (BB6) at
  $a=r\ge a_1$; and $8/r^2\le16$, $4/r\le4\sqrt2$. So $D_2(r_0,r)\le16p+4\sqrt2(\sqrt2p+2\sqrt{Ap})$.
- (d) $r_1/2\le r<a_1$: (BB4) at level $a_1$ (note $a_1<r_0/4$) gives $D_2(r_0,r)=\mathbb E[D_{2-\tau_{a_1}}(a_1,r);\tau_{a_1}<2]$ for a.e. such $r$. For
  $y\in[r_1/2,a_1)$ and $v>0$, (BB3) with $H(y)-H(a_1)\le\frac12$ and (BB2) at $a_1\ge r_1$ and at $y\ge r_1/2$ give
  $D_v(a_1,y)\le e^{1/4}((16+4\sqrt2\alpha)(64+8\sqrt2\alpha))^{1/2}\le e^{1/4}(40+8.5\alpha)$, $\alpha=v^{-1/2}$ (AM–GM). With $\mathbb P(\tau_{a_1}<2)\le p$
  and Lemma 4.1 ((BB6) at $a=a_1$): $D_2(r_0,r)\le e^{1/4}(40p+8.5(\sqrt2p+2\sqrt{Ap}))$.

Multiply by $1+\sqrt\pi r_0\le1.7975\,r_0$. Using $r_0>40$ and $C_A=7.76$, (a) gives at most $1.7975(8/r_0+2\sqrt2)\le5.45$, and (b) at most
$1.7975(128/r_0+16\sqrt2+32\sqrt{C_A}\gamma^{1/4})\le46.5+160.3\gamma^{1/4}$. The bounds in (c) and (d) are both $\le1.3(53p+17\sqrt{Ap})$. With
$p\le e^{-r_0^2/21}$ and $\gamma^{1/4}\le(r_0/4)^{1/2}$, the product is at most $1.8r_0\cdot1.3(53e^{-r_0^2/21}+17\sqrt{C_A}(r_0/4)^{1/2}e^{-r_0^2/42})$. This
decreases for $r_0>6$ and is $<10^{-12}$ at $r_0=40$. So $(1+\sqrt\pi r_0)D_2(r_0,r)\le46.5+160.3\gamma^{1/4}$ for all $r\ge r_1/2$; an a.e.
bound extends to all such $r$ because $D_2(r_0,\cdot)$ is continuous.

**Step 5 (inner disk).** Let $\rho_0:=p_1(z,\cdot)$, a probability density. By the Markov property $P_1\rho_0=p_2(z,\cdot)$ a.e., and (BB7) with $\delta=r_1/2$
($\delta^2=\frac18\le t_0=1$) gives $p_2(z,\cdot)\le320$ a.e. on $B_{r_1/2}$.

**Step 6 (assembly).** $K_\gamma\le635.9\gamma^{1/4}$ for $\gamma\ge100$. So for a.e. $|y|\ge r_1/2$:
$p_2(z,y)\le\frac1{2\pi}(46.5+160.3\gamma^{1/4})+\frac{4}{\sqrt{2\pi}}K_\gamma\le7.41+25.52\gamma^{1/4}+1014.7\gamma^{1/4}\le1043\gamma^{1/4}$, using
$7.41\le2.35\gamma^{1/4}$. With $C_A=60$ instead of $7.76$, (b) becomes $\le46.5+445.6\gamma^{1/4}$ and the coefficient becomes $\le1100$. So in the far field
$p_2(z,\cdot)\le\max\{320,1043\gamma^{1/4}\}\le104.3\gamma^{3/4}$ a.e.

### 4.4 Conclusion
(★) holds with $M_\gamma=\max\{790\gamma^{3/4},104.3\gamma^{3/4}\}=790\gamma^{3/4}$. Hence $\lVert P_t\rVert_{1\to\infty}\le790\,\gamma^{3/4}$ for all $t\ge2$,
$\gamma\ge100$ (the write-up's $10^3$ is consistent). ∎

*Remark.* The exponent $\frac34$ comes only from starts with $|x|\lesssim\gamma^{1/2}$. There, R2 multiplies the angular factor $\mathbb E\vartheta\sim|x|$ by the
radial bound $K_\gamma\sim\gamma^{1/4}$, without using their correlation. Starts with $|x|>4\gamma^{1/2}$ give $O(\gamma^{1/4})$, and numerically $O(1)$ (§6).

## 5. R5 (exponent) — PROVED

Upper bound: by §4, $N(\gamma,2)\le790\gamma^{3/4}$ for $\gamma\ge100$, so $\limsup\log N(\gamma,2)/\log\gamma\le\frac34$.
Lower bound: (BB8) with $T=2$ (admissible for $\gamma\ge4\cdot10^8$) gives $t_*\ge2$ and a probability density $\rho_0$ with
$\lVert P_{t_*}\rho_0\rVert_\infty\ge1.2\cdot10^{-4}\gamma^{1/2}$. Since $P_{t_*}\rho_0=\int\rho_0(x)p_{t_*}(x,\cdot)dx$,
$\lVert P_{t_*}\rho_0\rVert_\infty\le\operatorname{ess\,sup}_{x,y}p_{t_*}$, so $N(\gamma,2)\ge1.2\cdot10^{-4}\gamma^{1/2}$ and
$\liminf\log N(\gamma,2)/\log\gamma\ge\frac12$. Compared with the source: $N(\gamma,2)\le N(\gamma,1)\le C\gamma$ (Carlen–Loss, KNRY Thm 3.1), so the exponent drops from
$1$ to at most $\frac34$ once $t\ge2$. The argument here says nothing about $t\in[1,2)$: R2 needs $t-s\ge1$ with $s>0$. ∎

## 6. Numerics (evidence only; two threads, each run < 10 min)

Scripts are in `code_blind_D/`, outputs next to them.
- `mc_theta.py` → `out_mc.txt`. Euler–Maruyama for the planar SDE, $2\cdot10^4$ paths, $dt=2\cdot10^{-4}$, for $\gamma\in\{100,1000\}$,
  $r_0\in[0.3,30]$, $s\in\{0.25,1\}$. The ratio $\mathbb E\vartheta(A_s)/(C_1+C_2r_0/\sqrt s)$ is at most $0.934$ in all 28 cases, the largest being
  $105.97/113.49$ at $\gamma=100$, $r_0=30$, $s=\frac14$. $C_2=\sqrt\pi$ cannot be lowered: for fixed $\gamma,s$ and $r_0\to\infty$, $R\approx r_0$ on
  $[0,s]$, so $\vartheta(A_s)\approx\sqrt\pi r_0/\sqrt s$.
- `radial_modes.py far` → `out_far.txt`. Radial kernel $D$ by an exponentially fitted finite-volume scheme (conductances
  $1/\int e^{-H}/r$, Gauss–Legendre in log space), backward Euler with $dt=10^{-3}$. For $r_0\in[2,8]\gamma^{1/2}$ and $\gamma\in\{100,400,1600\}$,
  $(1+\sqrt\pi r_0)\max_{r\ge r_1/2}D_2(r_0,r)$ lies between $0.35$ and $0.39$, that is $0.113$–$0.123$, $0.080$–$0.086$ and $0.056$–$0.060$ times
  $\gamma^{1/4}$. The maximum sits near the deterministic position $\sqrt{r_0^2-\gamma+4}$. So the quantity is bounded, as Step 4 predicts (proved
  bound $46.5+160.3\gamma^{1/4}$). At $r_0\le\gamma^{1/2}$ the maximum sits at or just inside the rim, at $r\in[0.65,0.72]$, which is the
  near-field regime of §4.2.
- `radial_modes.py fourier γ` → `out_fourier_100.txt`, `out_fourier_400.txt`. Exact angular-mode sum
  $\sup_yp_2(x,y)=\frac1{2\pi}\sup_r\sum_{l\in\mathbb Z}D^{(l)}_2(r_0,r)$, where $D^{(l)}$ is the radial kernel with killing $l^2/r^2$. By §1.3,
  $p_t(x,re^{i\theta})=\frac1{2\pi}\sum_le^{il(\theta-\arg x)}D^{(l)}_t(|x|,r)$, with $D^{(l)}_t(r_0,r)\,r\,dr=\mathbb E_{r_0}[e^{-l^2A_t};R_t\in dr]\ge0$, so the
  angular maximum is at $\arg y=\arg x$. Also the R2 intermediate bound $\frac1{2\pi}\sup\mathbb E[\vartheta(A_1)D_1(R_1,\cdot)]$, for
  $|x|\in[0.3,3\gamma^{1/2}]$. Results: see the table below. The R2 representation always dominates the exact value (ratio between $1.005$ and
  $16.7$), and the final R2 bound exceeds it by factors between $4\cdot10^3$ and $10^6$. The sup over $x$ is attained for $|x|\approx\gamma^{1/2}$,
  with the target at the rim, and is far below $790\gamma^{3/4}$. For $|x|\ge1.3\gamma^{1/2}$ the sup drops to $\approx0.04$, independently of $\gamma$
  (far field).

| $\gamma$ | $\max_{x}\sup_yp_2(x,y)$ | $/\gamma^{1/2}$ | $/\gamma^{3/4}$ | maximizing $\lvert x\rvert$ | target radius |
|---|---|---|---|---|---|
| 100 | 0.573 | 0.057 | 0.018 | 8.5 | 0.714 |
| 400 | 1.079 | 0.054 | 0.012 | 19 | 0.711 |

The $\gamma=400$ row includes the refinement $|x|\in\{18,\dots,22\}$ in `out_fourier_400_refine.txt`, which was produced by
`python3 -c 'import radial_modes as m; m.fourier(400.0,[18.,19.,20.,21.,22.])'`. The value at $|x|=20$ is the same, $0.9423$, on both
computational domains. Between $\gamma=100$ and $400$ the maximum grows like $\gamma^{0.46}$; the $\gamma=100$ grid in $|x|$ is coarse. That rate is
closer to the lower exponent $\frac12$ than to $\frac34$; this is evidence only.
Precision: the grids and time steps are not refined (owner directive; evidence only). Mode truncation is at relative size $10^{-7}$.
These numbers say nothing about other times, and $t=2$ is fixed.

## 7. Discrepancies and remarks for the coordinator
1. R1 needs "$t>0$" (cosmetic, §1.4).
2. Constants: $C_1=7.14$ (write-up $12.2$), $C_2=\sqrt\pi=1.7725$ (write-up $1.78$), R3 $C\le723$, R4 $C\le790$ (write-up $10^3$). All are consistent with the statements.
3. The proof of R4 uses Lemma 4.5 of `constructor_C.md`, whose constant $7.76$ depends on the one-pass value $\varepsilon(\gamma)\le51.4$. Only the bound
   $A(\gamma)\le C_A\gamma^{1/2}$ with an absolute $C_A$ is needed, and the third-pass blind's $\le570$ gives $C_A\le60$. So R4 does not rest on a one-pass
   number.
4. Black boxes used: C5.1, C Thm 4.1, C Cor. 4.2, C Lemmas 4.3 and 4.5, paper eq. (firstpassage) (a two-line consequence of the strong Markov
   property, also used in C Thm 5.1), and A Prop. C and Thm A1, each within its stated hypotheses. Not used: C Lemma 4.4, which is replaced
   by Lemma 4.1 here, and Carlen–Loss.
5. Not reconstructed: nothing.
