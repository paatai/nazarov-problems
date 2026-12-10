# Blind reconstruction E — chemotaxis-bound (N178), fifth pass, level 1

Role: blind reconstructor (`targets/ROLES.md`), **level 1** (hypotheses and conclusions of `blind_statements_E.md` only).
**Not read:** `constructor_E.md`, `code_E/`, `audit_hostile_E.md`, any fifth-pass audit.
**Read:** `ROLES.md`, `blind_statements_E.md`, `NOTE.md`, `AUDIT.md` (it ends at "Coordinator's verdict, fourth pass"; nothing later was
read), `constructor_A.md`, `constructor_C.md`, `constructor_D.md`, `blind_statements_D.md`, `blind_reconstruction_D.md`, the (M2D)
section of `audit_hostile_D.md`, and §§2–7 of `paper/chemotaxis-bound/main.tex` (Lemmas rep, BM, capture, radial, resistance, one ball;
(D1), (D2), eq:inward, eq:firstpassage; Prop C). No comparison with the written proof was possible; the verdicts concern the statements.

**Verdict (level 1): R1, R2, R3, R4 all PROVED (VALID).** None is false. None needs an extra hypothesis beyond what the statements say,
once R3's "thin shell" and "relevant range" are made precise (§2). R4 holds with the better exponent $\gamma/8$.

## Verdict summary

| | statement | status | what is obtained here |
|---|---|---|---|
| R1 | $\lVert P_t\rVert_{1\to\infty}\le C\gamma^{1/2}\log\gamma$, $\gamma\ge100$, $t\ge2$ | **PROVED** | $C\le269+45.1C_A$, where $C_A$ is the constant of C's Lemma 4.5. This gives $C\le620$ with C's $C_A=7.76$, and $C\le2975$ with the third-pass blind's $C_A\le60$ |
| R2 | $\lim_{\gamma\to\infty}\log N(\gamma,2)/\log\gamma=\frac12$ | **PROVED** | $1.2\cdot10^{-4}\gamma^{1/2}\le N(\gamma,2)\le C\gamma^{1/2}\log\gamma$ for $\gamma\ge4\cdot10^8$ |
| R3 | angular-weighted short-time bound from a circle | **PROVED** | for $\gamma\ge100$, two kinds of level: (i) every level $a\ge r_1$ with the shell $[a-4/\gamma,a)$; (ii) the level $a_1=r_1+\gamma^{-1/2}$ with the shell $[r_1/2,a_1)$. Constant $C=727$, and $\log^+\frac V\alpha$ can be improved to $\log^+\frac V{4c^2\alpha}$. The error term is $\varepsilon(\gamma,V)=0.028(1+V)\gamma^2e^{-\gamma/8}$ |
| R4 | $\mathbb P_r(\tau_{2c}<V)\le C(1+V)\gamma^2e^{-3\gamma/32}$ | **PROVED**, stronger | $\mathbb P_r(\tau_{2c}\le V)\le0.15(1+V)\gamma^2e^{-\gamma/8}$ for $\gamma>8$, $c\ge1$, $0<r\le c$, $V>0$ |

The proof of R1 is short given the black boxes. It cuts the planar path at the first hitting of a circle of radius $a$ just outside the
target. It keeps the angular variance $2A_{\tau_a}$ accumulated before arrival, and bounds it below by $1/(8|x|^2)$. It then integrates
the R3 bound against the arrival density $\lesssim\gamma^{1/2}$ of $\tau_a$. The fourth pass's (M2D) dropped the angular weight; here
it is kept.

---

## 0. Setting, conventions, black boxes

$r_1=2^{-1/2}$, $a_1:=r_1+\gamma^{-1/2}$. $H$ is radial, $C^{1,1}$, nonincreasing in $r$, with $|H'|\le\gamma/4$ everywhere (on $[r_1,1]$,
$|H'(r)|=\gamma(\frac r2-\frac1{4r})$ increases to $\gamma/4$ at $r=1$; on $[1,\infty)$, $|H'|=\gamma/(4r)$). The radial drift is $b=1/r+H'$,
with $b(r)=-(\gamma/4-1)/r<0$ for $r\ge1$. For $x\ne0$, Lemma rep(f) of the paper gives $X_t=R_te^{i\Theta_t}$ with
$dR=b(R)dt+\sqrt2d\beta$ and $d\Theta=\sqrt2R^{-1}d\beta'$, where $\beta,\beta'$ are independent Brownian motions. $(\mathcal F_t)$ is the
augmented filtration of $\beta$. $R$ is the pathwise unique strong solution, hence adapted, and it is strong Markov in $(\mathcal F_t)$:
at a stopping time $\tau$, on $\{\tau<\infty\}$, the conditional law of $R_{\tau+\cdot}$ given $\mathcal F_\tau$ is $\mathbb P_{R_\tau}$.
(The shifted path solves the same equation, driven by $\beta_{\tau+\cdot}-\beta_\tau$, which is independent of $\mathcal F_\tau$. Pathwise
uniqueness, localized as in `blind_reconstruction_D.md` Lemma 1.1(c), makes it a measurable functional of $R_\tau$ and that Brownian
motion. This is the same step as the paper's eq:firstpassage.) Notation: $M_t:=\max_{u\le t}R_u$, $\tau_a:=\inf\{t\ge0:R_t=a\}$,
$A_t:=\int_0^tR_u^{-2}du$, $\vartheta(a)=\sum_le^{-l^2a}$, which is nonincreasing with $\vartheta(a)\le1+\sqrt{\pi/a}$. The kernel is
$D_t(r_0,r)=e^{H(r)}q_t(r_0,r)$, jointly continuous, with $q$ symmetric (paper (D1)), so that $\mathbb E_{r_0}f(R_t)=\int f(r)D_t(r_0,r)\,r\,dr$.
For Borel $F\subset\mathbb R^2$ put $g_F(r):=\int_0^{2\pi}\mathbf 1_F(re^{i\theta})d\theta$; then $\int_0^\infty g_F(r)\,r\,dr=|F|$.

**Black boxes** (hypotheses as in the source files):
- **(S)** [D, Lemma 2.1, verified for $t>0$]: given $\sigma(\beta)$, $\Theta_t-\Theta_0\sim N(0,2A_t)$, and the wrapped density is $\le\vartheta(A_t)/2\pi$.
  Since $R_t,A_t$ are $\sigma(\beta)$-measurable, disintegration gives, for $t>0$, $0<s\le t$, $G\in\sigma(\beta)$ and Borel $F$:
  $$\mathbb P_x(X_t\in F,\ G)\le\tfrac1{2\pi}\,\mathbb E_{|x|}\big[\mathbf 1_G\,\vartheta(A_s)\,g_F(R_t)\big].$$
- **(D1′)** [D, Cor. D1′]: $\gamma\ge100$, $t\ge2$, $x\ne0$ ⇒ $p_t(x,\cdot)\le\kappa_\gamma(12.2+1.78|x|/\sqrt{t-1})$ a.e., where $\kappa_\gamma=K_\gamma/2\pi$.
- **(D4.3)** [D, Prop. 4.3]: $\gamma\ge100$, $t\ge2$, $|x|\ge2(\gamma t)^{1/2}$ ⇒ $p_t(x,\cdot)\le18.3\kappa_\gamma+700+680\gamma^{1/4}$ a.e.
- **(D3.1)** [D, Lemma 3.1, all $\gamma$]: $\mathbb E_r M_s^2\le(\sqrt{8s}+\sqrt{r^2+12s})^2$; hence $\mathbb E_r\vartheta(A_s)\le1+\sqrt\pi\,\mathbb E_rM_s/\sqrt s\le12.2+1.78\,r/\sqrt s$.
- **(D4.2)** [D, Lemma 4.2, bathtub]: if the law of $\tau$ on $[t/2,t)$ has density $\le A$, then $\mathbb E[(t-\tau)^{-1/2};\tau<t]\le\sqrt{2/t}\,P+2\sqrt{AP}$, where $P=\mathbb P(\tau<t)$.
- **(C5.1)** [C, Thm 5.1]: $\gamma\ge100$, $t\ge1$ ⇒ $D_t\le K_\gamma=\max\{640\pi,66.9+60.9\gamma^{1/4}\}\le636\gamma^{1/4}$ (so $\kappa_\gamma\le101.2\gamma^{1/4}$).
- **(C4.1)** [C, Thm 4.1, all $\gamma,x,u>0$]: $D_u(x,x)\le8x^{-2}+4x^{-1}u^{-1/2}$.
- **(C4.2)** [C, Cor. 4.2]: for $0<y\le z$, $v>0$: $e^{H(y)}q_v(z,y)\le(e^{H(y)-H(z)}D_v(z,z)D_v(y,y))^{1/2}$ and $e^{H(z)}q_v(z,y)\le\frac zy(\frac8{z^2}+\frac4{z\sqrt v})$.
- **(C4.3)** [C, Lemma 4.3]: $0<a<r_0$ ⇒ $D_t(r_0,a)\le\frac8{a^2}\mathbb P_{r_0}(\tau_a<t)+\frac4a\mathbb E_{r_0}[(t-\tau_a)^{-1/2};\tau_a<t]$.
- **(C4.5)** [C, Lemma 4.5, with SOME absolute constant]: $\gamma\ge100$, $a\ge a_1$, $r_0>a$ ⇒ the law of $\tau_a$ under $\mathbb P_{r_0}$, restricted to $[\frac12,\infty)$, has density $\le C_A\gamma^{1/2}$.
- **(C2.3)** [C, Remark 2.3]: $\gamma\ge100$, $a\ge1$, $r_0>a$ ⇒ the density of $\tau_a$ is $\le C_F\gamma^{1/2}/u$, with $C_F\le0.655$.
- **(Cζ)** [C, Thm 5.1 case (ζ)]: for $y\in[r_1/2,a_1)$, $v>0$: $D_v(a_1,y)\le e^{1/4}(40+8.5v^{-1/2})$. Re-checked: (C4.2) with $z=a_1$,
  $H(y)-H(a_1)\le\frac12$, and (C4.1) at $a_1\ge r_1$ and $y\ge r_1/2$ give $e^{1/4}((16+4\sqrt2\alpha)(64+8\sqrt2\alpha))^{1/2}$; and
  $1024+543\alpha+64\alpha^2\le(40+8.5\alpha)^2$.
- **(PC)** [A, Prop. C]: for data $0\le\rho_0\in L^1$, $|x_0|\le r_1/2$, $t_0\ge\frac18$: $\rho(x_0,t_0)\le320\|\rho_0\|_1$.
- **(L4)** [A, Lemma 4, drawup]: for $Y_t=\sqrt2W_t-\beta_*t$ and $\beta_*,h,u,m>0$:
  $\mathbb P(\sup_{0\le s\le t\le u}(Y_t-Y_s)\ge h)\le\frac{\beta_*m}{e^{\beta_*h}-1}+\mathbb P(\sup_{t\le u}(-Y_t)\ge m)$, and the last term is $\le e^{-(m-\beta_*u)^2/4u}$ if $m\ge\beta_*u$.
- **(BM)** [paper Lemma BM(b)]: $\mathbb P(\sup_{0\le u\le v\le s}|\beta_v-\beta_u|\ge z)\le2e^{-z^2/(8s)}$.
- **(A1)** [A, Thm A1]: $\gamma\ge10^8$, $1\le T\le10^{-4}\gamma^{1/2}$ ⇒ there are a probability density $\rho_0$ and $t_*\in[T,T(1+12\gamma^{-1/2})]$ with $\|P_{t_*}\rho_0\|_\infty\ge2.4\cdot10^{-4}\gamma^{1/2}/T$.

All constants below are crude; any absolute constant suffices (owner directive).

---

## 1. R4 (upcrossings) — PROVED, with the exponent $\gamma/8$

**Proposition R4.** Let $\gamma>8$, $c\ge1$, $0<r\le c$, $V>0$. Then $\mathbb P_r(\tau_{2c}\le V)\le0.15\,(1+V)\gamma^2e^{-\gamma/8}$. In particular
$\mathbb P_r(\tau_{2c}<V)\le0.15(1+V)\gamma^2e^{-3\gamma/32}$.

*Proof.* Put $\beta_*:=(\gamma/4-1)/(2c)>0$ and $Y_u:=\sqrt2\beta_u-\beta_*u$. On $\{\tau_{2c}\le V\}$ let $\sigma:=\sup\{u\le\tau_{2c}:R_u\le c\}$.
Since $R_0=r\le c<2c=R_{\tau_{2c}}$ and $R$ is continuous, $0\le\sigma<\tau_{2c}$, $R_\sigma=c$, and $R_u\in(c,2c]$ for $u\in(\sigma,\tau_{2c}]$. There
$R_u\ge c\ge1$, so $b(R_u)=-(\gamma/4-1)/R_u\le-\beta_*$. Hence, pathwise,
$$c=R_{\tau_{2c}}-R_\sigma=\int_\sigma^{\tau_{2c}}b(R_u)\,du+\sqrt2(\beta_{\tau_{2c}}-\beta_\sigma)\le Y_{\tau_{2c}}-Y_\sigma ,$$
so $\{\tau_{2c}\le V\}\subset\{\sup_{0\le s\le t\le V}(Y_t-Y_s)\ge c\}$. ($\sigma$ need not be a stopping time; the inclusion is pathwise.) Apply (L4)
with $(h,u)=(c,V)$ and $m:=\beta_*V+\sqrt{\gamma V/2}$; the second term is then exactly $e^{-\gamma/8}$. For the first term:
$\beta_*c=\frac\gamma8-\frac12>\frac12$, so $e^{\beta_*c}-1\ge(1-e^{-1/2})e^{\beta_*c}$ and $(e^{\beta_*c}-1)^{-1}\le\frac{e^{1/2}}{1-e^{-1/2}}e^{-\gamma/8}\le4.19e^{-\gamma/8}$.
Also $\beta_*\le\gamma/8$ (as $c\ge1$), $\gamma^{3/2}\le\gamma^2/\sqrt8$ and $\sqrt V\le\frac{1+V}2$, so
$\beta_*m\le\frac{\gamma^2V}{64}+\frac{\gamma^{3/2}\sqrt V}{8\sqrt2}\le\frac{\gamma^2V}{64}+\frac{\gamma^2(1+V)}{64}\le\frac{\gamma^2(1+V)}{32}$. Altogether
$\mathbb P_r(\tau_{2c}\le V)\le(\frac{4.19}{32}+\frac1{64})\gamma^2(1+V)e^{-\gamma/8}\le0.15(1+V)\gamma^2e^{-\gamma/8}$, using $1\le\gamma^2(1+V)/64$. ∎

*Remarks.* (a) The true rate is $e^{-(H(c)-H(2c))}=2^{-\gamma/4}$ ($\log2/4=0.1733$). The numerics of §5 find $\log\mathbb P/\gamma\to-0.1733$. Only
exponential smallness is used below. (b) Combined with the strong Markov property: for every stopping time $\tau$ with $R_\tau=a\le c$
on $\{\tau<\infty\}$, we have $\mathbb P(\tau<\infty,\ \tau_{2c}\circ\theta_\tau\le V)\le\mathbb P_a(\tau_{2c}\le V)$.

---

## 2. R3 (angular-weighted short-time bound from a circle) — PROVED

**Levels and shells.** Let $\gamma\ge100$. We use the pairs $(a,S)$:
- (i) any level $a\ge r_1$, with the shell $S=S_a:=[a-4/\gamma,\,a)$;
- (ii) the level $a=a_1$, with the shell $S=[r_1/2,\,a_1)$. This shell is not thin; it is needed for targets on the rim and on the plateau.

Put $c:=\max\{a,1\}$.

**Lemma 2.1 (kernel from the circle into the shell).** For $y\in S$ and $v>0$: $D_v(a,y)\le K(v):=k_0+k_1v^{-1/2}$. Here
$(k_0,k_1)=(14.1/a^2,\ 7.1/a)$ in case (i) and $(51.4,\ 10.95)$ in case (ii). In both cases $k_0,\ ck_0\le51.4$ and $k_1,\ ck_1\le10.95$.

*Proof.* (i) $y<a$, so (C4.2) with $z=a$ gives $D_v(a,y)=e^{H(y)}q_v(a,y)\le e^{(H(y)-H(a))/2}(D_v(a,a)D_v(y,y))^{1/2}$. By the mean value
theorem and $|H'|\le\gamma/4$, $H(y)-H(a)\le\frac\gamma4(a-y)\le1$. Since $4/\gamma\le0.04$ and $a\ge r_1>0.667$, $y\ge a-0.04\ge0.94a$, so by
(C4.1) $D_v(y,y)\le0.94^{-2}(8a^{-2}+4a^{-1}v^{-1/2})$. Hence $D_v(a,y)\le\frac{e^{1/2}}{0.94}(8a^{-2}+4a^{-1}v^{-1/2})$, and
$e^{1/2}/0.94\le1.755$. (ii) is (Cζ), with $e^{1/4}40\le51.4$ and $e^{1/4}8.5\le10.95$. The uniform bounds use $1/a\le\sqrt2$, $1/a^2\le2$,
and $c/a=\max\{1,1/a\}$, $c/a^2=\max\{1/a,1/a^2\}$. ∎

**Lemma 2.2 (elementary).** For $\alpha,c,V>0$ put $w(v):=1+\sqrt\pi\min\{\alpha^{-1/2},2cv^{-1/2}\}$. Then
$$\int_0^Vw(v)\big(k_0+k_1v^{-1/2}\big)dv\le k_0V+2k_1\sqrt V+4\sqrt\pi\,ck_0\sqrt V+2\sqrt\pi\,ck_1\Big(2+\log^+\frac V{4c^2\alpha}\Big).$$
*Proof.* $\int_0^V\min\{\cdot\}k_0\le k_0\int_0^V2cv^{-1/2}=4ck_0\sqrt V$. With $v_*:=4c^2\alpha$, $\min\{\alpha^{-1/2}v^{-1/2},2cv^{-1}\}$ equals the first entry for
$v\le v_*$ and the second for $v\ge v_*$. So $\int_0^V\min\{\cdot\}k_1v^{-1/2}\le k_1(2\alpha^{-1/2}v_*^{1/2}+2c\log^+(V/v_*))=k_1(4c+2c\log^+(V/v_*))$. ∎

**Theorem R3.** Let $\gamma\ge100$, let $(a,S)$ be as in (i) or (ii), $c=\max\{a,1\}$, $h\ge0$ Borel with $h=0$ off $S$, $\alpha>0$, $0<V\le2$. Then
$$\int_0^V\mathbb E_a\big[\vartheta(\alpha+A_v)\,h(R_v)\big]\,dv\le\Big(727+38.9\log^+\frac V{4c^2\alpha}+133.8\,\vartheta(\alpha)\,\mathbb P_a(\tau_{2c}<V)\Big)\int_0^\infty h(r)\,r\,dr .$$
With Proposition R4 ($r=a\le c$) this is R3 with $C=727$ and $\varepsilon(\gamma,V)=0.028(1+V)\gamma^2e^{-\gamma/8}$, since
$\log^+\frac V{4c^2\alpha}\le\log^+\frac V\alpha$.

*Proof.* Write $\|h\|:=\int h(r)r\,dr$, and fix $v\in(0,V]$.
*On $\{\tau_{2c}>v\}$:* $R_0=a<2c$, so $R_u<2c$ on $[0,v]$ and $A_v\ge v/(4c^2)$. As $\vartheta$ is nonincreasing and $\vartheta(b)\le1+\sqrt{\pi/b}$,
$\vartheta(\alpha+A_v)\le\vartheta(\max\{\alpha,v/4c^2\})\le w(v)$. Hence, by Lemma 2.1,
$\mathbb E_a[\vartheta(\alpha+A_v)h(R_v);\tau_{2c}>v]\le w(v)\int h(y)D_v(a,y)\,y\,dy\le w(v)K(v)\|h\|$.
*On $\{\tau_{2c}\le v\}$:* $\vartheta(\alpha+A_v)\le\vartheta(\alpha)$. By Tonelli and the strong Markov property at $\tau_{2c}$ ($R_{\tau_{2c}}=2c$),
$$\int_0^V\mathbb E_a[h(R_v);\tau_{2c}\le v]\,dv=\mathbb E_a\Big[\mathbf 1_{\tau_{2c}<V}\int_{\tau_{2c}}^Vh(R_v)dv\Big]=\mathbb E_a\big[\mathbf 1_{\tau_{2c}<V}\Psi(V-\tau_{2c})\big],\qquad\Psi(V'):=\mathbb E_{2c}\int_0^{V'}h(R_w)\,dw .$$
Since $h=0$ off $S\subset(0,a)$ and $a<2c$, under $\mathbb P_{2c}$ the integrand vanishes before $\tau_a$. The strong Markov property at $\tau_a$ gives
$\Psi(V')=\mathbb E_{2c}[\mathbf 1_{\tau_a<V'}\phi(V'-\tau_a)]$ with $\phi(s):=\mathbb E_a\int_0^sh(R_u)du$, so for $V'\le V$
$$\Psi(V')\le\phi(V)\le\int_0^VK(u)\,du\,\|h\|=(k_0V+2k_1\sqrt V)\|h\|.$$
Adding the two parts and applying Lemma 2.2 with $V\le2$ and the uniform bounds of Lemma 2.1 gives the constants: $k_0V\le102.8$,
$2k_1\sqrt V\le31.0$, $4\sqrt\pi ck_0\sqrt V\le515.4$, $4\sqrt\pi ck_1\le77.7$, $2\sqrt\pi ck_1\le38.9$ and $k_0V+2k_1\sqrt V\le133.8$. ∎

*Remarks.* (a) The diagonal singularity of (M2D) is absent because the factor $\vartheta(\alpha+A_v)\le\min\{\vartheta(\alpha),\,1+2\sqrt\pi cv^{-1/2}\}$
turns $\int_0^V(\cdots)v^{-1/2}dv$ into $\log(V/\alpha)$; with $\alpha=0$ the integral would diverge like $\int dv/v$. (b) Any shell
$[a-w,a)$ with $\gamma w\le C$ and $a-w\ge a/2$ works, with $C$-dependent constants. (c) The bound is used below with a random
$\alpha=A_{\tau_a}$ through monotonicity, i.e. with a deterministic lower bound $\alpha_0\le A_{\tau_a}$.

---

## 3. R1 (main bound) — PROVED

**Theorem R1.** For $\gamma\ge100$ and $t\ge2$: $\|P_t\|_{1\to\infty}\le(269+45.1C_A)\,\gamma^{1/2}\log\gamma$.

### 3.0 Reductions
(a) *To $t=2$.* Suppose (★): $\mathbb P_z(X_2\in E)\le M|E|$ for every $z\ne0$ and Borel $E$. For $t\ge2$ the Markov property gives
$\mathbb P_x(X_t\in E)=\mathbb E_x[\mathbb P_{X_{t-2}}(X_2\in E)]\le M|E|$. Here $X_{t-2}\ne0$ a.s.: for $t>2$ its law is absolutely continuous, and
for $t=2$, $x\ne0$, by Lemma rep(f). So for every $t\ge2$, $p_t(x,\cdot)\le M$ a.e. for a.e. $x$ (for any jointly measurable version).
Hence $\operatorname{ess\,sup}_{x,y}p_t\le M$ and $\|P_t\rho_0\|_\infty\le M\|\rho_0\|_1$ for all $\rho_0\in L^1$.
(b) *To shells.* If $(0,\infty)=\bigsqcup_kJ_k$ (countable, Borel) and $\mathbb P_z(X_2\in F)\le M|F|$ for every Borel $F\subset\{y:|y|\in J_k\}$ and every
$k$, then (★) holds (countable additivity; $\{0\}$ is null).

Fix $x\ne0$ and put $\rho:=|x|$.

### 3.1 Near starts, $\rho\le\gamma^{1/4}$
(D1′) at $t=2$: $p_2(x,\cdot)\le\kappa_\gamma(12.2+1.78\gamma^{1/4})\le101.2(12.2/3.162+1.78)\gamma^{1/2}\le571\gamma^{1/2}$ a.e.

### 3.2 Far starts, $\rho\ge2\sqrt{2\gamma}$
(D4.3) at $t=2$: $p_2(x,\cdot)\le18.3\kappa_\gamma+700+680\gamma^{1/4}\le2753\gamma^{1/4}$ a.e.

### 3.3 Middle starts, $\gamma^{1/4}<\rho<2\sqrt{2\gamma}$ (so $\rho>3.16$)
Shells of target radii: $J_{\rm in}=(0,r_1/2)$, $J_{\rm rim}=[r_1/2,a_1)$, $J_k=[\max\{a_1,a_k-4/\gamma\},a_k)$ with $a_k:=\gamma^{1/4}-4k/\gamma$ for
$k=0,\dots,k_*$, where $k_*$ is the first $k$ with $a_k-4/\gamma\le a_1$, and $J_{\rm out}=[\gamma^{1/4},\infty)$. These partition $(0,\infty)$, and
every $a_k\in(a_1,\gamma^{1/4}]$.

**(T-in) $F\subset\{|y|<r_1/2\}$.** Let $\rho_0:=p_1(x,\cdot)$, a probability density. Then $P_1\rho_0=p_2(x,\cdot)$ a.e. by the Markov property, and (PC) with
$t_0=1$ gives $\mathbb P_x(X_2\in F)=\int_FP_1\rho_0\le320|F|$.

**(T-out) $F\subset\{|y|\ge\gamma^{1/4}\}$.**

*Lemma 3.1.* For $\gamma\ge100$, $r'\ge\gamma^{1/4}$ and every $r_0>0$: $D_1(r_0,r')\le11.8$.
*Proof.* There are four cases.
- $r_0>r'$: (C4.3) at $a=r'$, $t=1$. By (C2.3) (level $r'\ge3.16>1$) the density of $\tau_{r'}$ on $[\frac12,1)$ is $\le2C_F\gamma^{1/2}$, so
  (D4.2) with $t=1$, $P\le1$ gives $\mathbb E[(1-\tau_{r'})^{-1/2};\tau_{r'}<1]\le\sqrt2+2\sqrt{2C_F}\gamma^{1/4}\le1.415+2.29\gamma^{1/4}$. Hence
  $D_1\le8\gamma^{-1/2}+4\gamma^{-1/4}(1.415+2.29\gamma^{1/4})\le11.75$.
- $r_0=r'$: (C4.1) gives $\le8/r'^2+4/r'\le2.07$.
- $r'/2<r_0<r'$: by symmetry of $q$ and the second form of (C4.2) with $(z,y)=(r',r_0)$, $D_1(r_0,r')=e^{H(r')}q_1(r',r_0)\le\frac{r'}{r_0}(\frac8{r'^2}+\frac4{r'})\le4.14$.
- $r_0\le r'/2$: $D_1(r_0,r')=e^{H(r')-H(r_0)}D_1(r',r_0)$, and $H(r_0)\ge H(r'/2)$ with $r'/2\ge1$, so $H(r')-H(r_0)\le-\frac\gamma4\log2$. With (C5.1),
  $D_1\le2^{-\gamma/4}K_\gamma\le10^{-4}$. ∎

By (S) with $s=1$, $G=\Omega$, the Markov property of $R$ at time $1$ and Lemma 3.1:
$\mathbb P_x(X_2\in F)\le\frac1{2\pi}\mathbb E_\rho[\vartheta(A_1)\int g_F(r')D_1(R_1,r')r'dr']\le\frac{11.8}{2\pi}|F|\,\mathbb E_\rho\vartheta(A_1)$. By (D3.1),
$\mathbb E_\rho\vartheta(A_1)\le12.2+1.78\rho\le12.2+5.04\gamma^{1/2}\le6.26\gamma^{1/2}$. So $\mathbb P_x(X_2\in F)\le11.8\,\gamma^{1/2}|F|$.

**(T-shell) $F\subset\{|y|\in S\}$, with $(a,S)=(a_1,J_{\rm rim})$ (case (ii)) or $(a,S)=(a_k,J_k)$ with $J_k\subset S_{a_k}$ (case (i)).**
Then $a\in[a_1,\gamma^{1/4}]$, $c=\max\{a,1\}\le\gamma^{1/4}$, $\rho>\gamma^{1/4}\ge a$, $g_F=0$ off $S\subset(0,a)$, and $\{R_2\in S\}\subset\{\tau_a<2\}$. Define
$$G_1:=\{M_{1/2}\le2\rho\}\in\mathcal F_{1/2},\qquad E_1:=G_1^c,\quad E_2:=G_1\cap\{\tau_a<\tfrac12\},\quad E_3:=G_1\cap\{\tfrac12\le\tau_a<2\}.$$
These are disjoint, lie in $\sigma(\beta)$, and $\{R_2\in S\}\subset E_1\cup E_2\cup E_3$, so $\mathbb P_x(X_2\in F)=\sum_i\mathbb P_x(X_2\in F,E_i)$.

*($E_1$: overshoot before time $\frac12$.)* By (S) with $s=\frac12$, the Markov property at $\frac12$ ($E_1\in\mathcal F_{1/2}$) and (C5.1) at time $\frac32$:
$\mathbb P_x(X_2\in F,E_1)\le\frac{K_\gamma}{2\pi}|F|\,\mathbb E_\rho[\vartheta(A_{1/2});E_1]$. Here $A_{1/2}\ge1/(2M_{1/2}^2)$, so $\vartheta(A_{1/2})\le1+\sqrt{2\pi}M_{1/2}$.

Since $\rho\ge1$ and $b<0$ on $(1,\infty)$, the last-passage argument of §1 gives $M_{1/2}\le\rho+\sqrt2\sup_{0\le u\le v\le1/2}(\beta_v-\beta_u)$ pathwise. So
(BM) with $z=\rho/\sqrt2$, $s=\frac12$ gives $\mathbb P(E_1)\le2e^{-\rho^2/8}$. By (D3.1), $\|M_{1/2}\|_2\le\rho+4.45$. Cauchy–Schwarz gives
$\mathbb E[\vartheta(A_{1/2});E_1]\le2e^{-\rho^2/8}+\sqrt{4\pi}(\rho+4.45)e^{-\rho^2/16}\le15.1$ for $\rho\ge3.16$. Hence this part is $\le2.41K_\gamma|F|\le1533\gamma^{1/4}|F|$.

*($E_2$: early arrival.)* Split $E_2=E_2'\sqcup E_2''$ with $E_2':=E_2\cap\{\max_{[\tau_a,1]}R<2c\}$; both lie in $\mathcal F_1$.
- On $E_2'$: $A_2\ge A_1\ge\int_{\tau_a}^1R_u^{-2}du\ge\frac{1-\tau_a}{4c^2}>\frac1{8c^2}$, so $\vartheta(A_2)\le1+\sqrt{8\pi}c\le(0.32+5.02)\gamma^{1/4}$. By (S) with
  $s=2$: $\mathbb P_x(X_2\in F,E_2')\le\frac{5.34\gamma^{1/4}}{2\pi}\mathbb E_\rho g_F(R_2)\le0.85\gamma^{1/4}K_\gamma|F|\le541\gamma^{1/2}|F|$, using
  $\mathbb E_\rho g_F(R_2)=\int g_FD_2(\rho,\cdot)\,r\,dr\le K_\gamma|F|$.
- On $E_2''$: by (S) with $s=1$, the Markov property at $1$ and (C5.1), this part is $\le\frac{K_\gamma}{2\pi}|F|\,\mathbb E[\vartheta(A_1);E_2'']$, with
  $\vartheta(A_1)\le1+\sqrt\pi M_1$. By the strong Markov property at $\tau_a$ and Proposition R4 ($r=a\le c$, $V=1$),
  $\mathbb P(E_2'')\le\mathbb P_a(\tau_{2c}\le1)\le0.3\gamma^2e^{-\gamma/8}$. By (D3.1), $\|M_1\|_2\le\rho+6.3\le3.46\gamma^{1/2}$. So
  $\mathbb E[\vartheta(A_1);E_2'']\le0.3\gamma^2e^{-\gamma/8}+\sqrt\pi\cdot3.46\cdot0.548\,\gamma^{3/2}e^{-\gamma/16}\le6.6$; here $\gamma^{3/2}e^{-\gamma/16}\le1.93$ for
  $\gamma\ge100$. This part is $\le1.05K_\gamma|F|\le668\gamma^{1/4}|F|$.

*($E_3$: arrival during $[\frac12,2)$; the main term.)* On $E_3$, $A_{\tau_a}\ge A_{1/2}\ge\frac1{2M_{1/2}^2}\ge\alpha_0:=\frac1{8\rho^2}$. Write
$R'_u:=R_{\tau_a+u}$ and $A'_u:=\int_0^u(R'_w)^{-2}dw$. On $\{\tau_a<2\}$, $A_2=A_{\tau_a}+A'_{2-\tau_a}$ and $R_2=R'_{2-\tau_a}$, so on $E_3$, by monotonicity of
$\vartheta$, $\vartheta(A_2)g_F(R_2)\le\vartheta(\alpha_0+A'_{2-\tau_a})\,g_F(R'_{2-\tau_a})$.

$E_3\in\mathcal F_{\tau_a}$: for each $t$, $E_3\cap\{\tau_a\le t\}$ is empty if $t<\frac12$, and equals $G_1\cap\{\frac12\le\tau_a\le t\}\cap\{\tau_a<2\}\in\mathcal F_t$ if $t\ge\frac12$.
By (S) with $s=2$ and the strong Markov property at $\tau_a$ ($R_{\tau_a}=a$; the functional $(u,\omega')\mapsto\vartheta(\alpha_0+A_{2-u}(\omega'))g_F(\omega'(2-u))\mathbf 1_{u<2}$
is jointly measurable),
$$\mathbb P_x(X_2\in F,E_3)\le\tfrac1{2\pi}\mathbb E_\rho\big[\mathbf 1_{E_3}\Phi(2-\tau_a)\big],\qquad\Phi(v):=\mathbb E_a\big[\vartheta(\alpha_0+A_v)\,g_F(R_v)\big].$$
Drop $G_1$ and use (C4.5) (level $a\ge a_1$, start $\rho>a$; density $\le C_A\gamma^{1/2}$ on $[\frac12,\infty)$):
$\mathbb E_\rho[\mathbf 1_{\{1/2\le\tau_a<2\}}\Phi(2-\tau_a)]\le C_A\gamma^{1/2}\int_{1/2}^2\Phi(2-u)du=C_A\gamma^{1/2}\int_0^{3/2}\Phi(v)\,dv$. Apply Theorem R3 with
$V=\frac32$, $\alpha=\alpha_0$, $h=g_F$ ($\|h\|=|F|$):
- $\frac{3/2}{4c^2\alpha_0}=\frac{3\rho^2}{c^2}<24\gamma$, so $\log^+(\cdot)\le\log(24\gamma)\le1.7\log\gamma$;
- $\vartheta(\alpha_0)\le1+\sqrt{8\pi}\rho\le14.3\gamma^{1/2}$ and $\mathbb P_a(\tau_{2c}<\frac32)\le0.375\gamma^2e^{-\gamma/8}$ (R4), so the error term is
  $\le133.8\cdot14.3\cdot0.375\,\gamma^{5/2}e^{-\gamma/8}\le270$ (as $\gamma^{5/2}e^{-\gamma/8}\le0.373$ for $\gamma\ge100$).

Hence $\int_0^{3/2}\Phi\le(997+66.2\log\gamma)|F|\le283\log\gamma\,|F|$ (as $997\le216.6\log\gamma$), and
$\mathbb P_x(X_2\in F,E_3)\le\frac{283}{2\pi}C_A\gamma^{1/2}\log\gamma\,|F|\le45.1C_A\gamma^{1/2}\log\gamma\,|F|$.

*Sum for (T-shell):* $(1533+668)\gamma^{1/4}+541\gamma^{1/2}+45.1C_A\gamma^{1/2}\log\gamma\le(1237+45.1C_A\log\gamma)\gamma^{1/2}\le(269+45.1C_A)\gamma^{1/2}\log\gamma$.

### 3.4 Assembly
By 3.1–3.3 and 3.0(b), (★) holds with
$M=\max\{571\gamma^{1/2},\,2753\gamma^{1/4},\,320,\,11.8\gamma^{1/2},\,(269+45.1C_A)\gamma^{1/2}\log\gamma\}=(269+45.1C_A)\gamma^{1/2}\log\gamma$ for $\gamma\ge100$.
For example $2753\gamma^{1/4}\le189\gamma^{1/2}\log\gamma$. By 3.0(a) the bound holds for every $t\ge2$. ∎

*Where the logarithm comes from.* Only from $\log^+(V/\alpha_0)$ in ($E_3$): the angular variance accumulated before arrival is
$\gtrsim\gamma^{-1}$, and after arrival the angular concentration $\min\{\alpha_0^{-1/2},v^{-1/2}\}$ is integrated against the radial density
$\lesssim v^{-1/2}$ near the circle. Every other part is $O(\gamma^{1/2})$.

---

## 4. R2 (the exponent) — PROVED

$\|P_t\|_{1\to\infty}$ is nonincreasing in $t$, because $P_{s}$ is an $L^1$ contraction; so $N(\gamma,2)=\sup_{t\ge2}\|P_t\|_{1\to\infty}\le(269+45.1C_A)\gamma^{1/2}\log\gamma$ by R1.

Lower bound: for $\gamma\ge4\cdot10^8$, $T=2$ satisfies $1\le T\le10^{-4}\gamma^{1/2}$, and (A1) gives $t_*\ge2$ and a probability density $\rho_0$ with
$\|P_{t_*}\rho_0\|_\infty\ge1.2\cdot10^{-4}\gamma^{1/2}$. Since $P_{t_*}\rho_0=\int\rho_0(x)p_{t_*}(x,\cdot)dx\le\operatorname{ess\,sup}p_{t_*}$, we get $N(\gamma,2)\ge1.2\cdot10^{-4}\gamma^{1/2}$.

Hence $\frac12+\frac{\log(1.2\cdot10^{-4})}{\log\gamma}\le\frac{\log N(\gamma,2)}{\log\gamma}\le\frac12+\frac{\log(269+45.1C_A)+\log\log\gamma}{\log\gamma}$, and both sides tend to $\frac12$.
So the limit exists and equals $\frac12$. (Whether the factor $\log\gamma$ is needed is not decided here.) ∎

---

## 5. Numerics (evidence only; two threads, each run < 10 min)

Script `code_blind_E/r3_r4_check.py`, outputs `code_blind_E/out_r3.txt`, `out_r4.txt`. The scheme is an exponentially fitted
finite-volume discretisation of the radial generator $m^{-1}(mf')'$, with exact conductances $1/\int dr/m$ and Gauss–Legendre
quadrature in log space; cell size $10^{-3}$ near $a$ and $4\cdot10^{-3}$ elsewhere.

- **R3.** $J(\alpha)=\int_0^{3/2}\mathbb E_a[\vartheta(\alpha+A_v)\mathbf 1_{S_a}(R_v)]dv/\int_{S_a}r\,dr$ is computed exactly in angular modes. One uses
  $\mathbb E_a[e^{-l^2(\alpha+A_v)}h(R_v)]=e^{-l^2\alpha}\times$(the radial semigroup with killing $l^2/r^2$ applied to $h$), and integrates in time
  in the eigenbasis; modes $|l|\le159$, reflecting at $2c+1$. For $(\gamma,a)\in\{100,400\}\times\{1,2\}$ and $\alpha\in[10^{-3},1]$:
  $J/(1+\log^+(V/\alpha))\le0.22$ in all 28 cases. $J$ grows logarithmically as $\alpha\to0$: at $\gamma=100$, $a=1$, $J=0.28,\,0.53,\,1.06,\,1.80$ at
  $\alpha=1,\,10^{-1},\,10^{-2},\,10^{-3}$. Without the angular weight the integral would diverge on the diagonal. Consistent with R3; the
  proved constant $727$ is very generous.
- **R4.** $\mathbb P_c(\tau_{2c}\le V)$ by backward Euler (absorbing at $2c$), for $\gamma\in\{50,100,200,400\}$, $c\in\{1,2\}$, $V\in\{1,2\}$. The maximum
  over $r\le c$ is attained at $r=c$. $\log\mathbb P/\gamma\to-0.1733=-\frac{\log2}4$, i.e. $\mathbb P\approx2^{-\gamma/4}$, e.g. $8.2\cdot10^{-31}$ at $\gamma=400$. The ratio
  to the proved bound $0.15(1+V)\gamma^2e^{-\gamma/8}$ is $\le8\cdot10^{-4}$, and $\le10^{-5}$ for $\gamma\ge100$.
- For R1 itself, `blind_reconstruction_D.md` §6 computed $\max_x\sup_yp_2(x,y)\approx0.57$ ($\gamma=100$) and $1.08$ ($\gamma=400$), which is
  $\approx0.055\gamma^{1/2}$. Not recomputed here.

Precision: grids not refined; evidence only.

## 6. Discrepancies and remarks for the coordinator
1. **R4** holds with $e^{-\gamma/8}$ (and $C=0.15$), stronger than the stated $e^{-3\gamma/32}$; the true rate is $2^{-\gamma/4}$.
2. **R3** as stated says "say $1\le a$". The proof of R1 here also needs levels $a\in(a_1,1)$ and the rim shell $[r_1/2,a_1)$ at level $a_1$,
   to cover targets in the annulus and on the plateau edge. Both are included in Theorem R3 (cases (i), (ii)). If the written R3 covers only
   $a\ge1$, check how the written R1 handles targets with $r_1/2\le|y|<1$.
3. **Ingredients of R1 that a written proof must contain, in some form.** (a) A deterministic lower bound for $A_{\tau_a}$; here
   $A_{\tau_a}\ge1/(8|x|^2)$ on $\{M_{1/2}\le2|x|,\ \tau_a\ge\frac12\}$, with the overshoot event costing $O(K_\gamma)$. (b) Early arrivals
   ($\tau_a<\frac12$) via R4 and $\vartheta(A_1)\lesssim c$. This costs $\gamma^{1/4}c$, so it needs levels $a\lesssim\gamma^{1/4}$. (c) Hence
   targets with $|y|\ge\gamma^{1/4}$ need a separate argument; here it is Lemma 3.1 ($\sup_{r_0}D_1(r_0,r')=O(1)$) plus (S) at $s=1$. (d) The
   arrival density of $\tau_a$ on $[\frac12,2)$, which is C's Lemma 4.5 for levels below $1$. Only its form $C_A\gamma^{1/2}$ with SOME absolute
   $C_A$ is used.
4. Black boxes used, each within its stated hypotheses: D Lemma 2.1 (at $t=2$), Cor. D1′, Prop. 4.3, Lemmas 3.1, 4.2; C Thm 5.1, Thm 4.1,
   Cor. 4.2, Lemma 4.3, Lemma 4.5, Remark 2.3, case (ζ) of Thm 5.1 (re-derived from Thm 4.1 and Cor. 4.2); A Prop. C, Thm A1 and Lemma 4
   (drawup); the paper's Lemmas rep(f) and BM(b); the strong Markov property of the radial strong solution. Not used: (M2D), detailed balance
   for the planar kernel, Carlen–Loss.
5. Not reconstructed: nothing.
