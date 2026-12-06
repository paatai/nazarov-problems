# Constructor B — P134-Q3: backward uniqueness fails for small-Lipschitz $\mathcal G$ (transport construction)

Role: alternate constructor (first pass; `constructor_A.md` not read). Inputs read: `targets/ROLES.md`, `NOTE.md`, source
`data/src/P134/main.tex` (§1, §2 step 1–2, Lemma 2.1 = `2.1lem`, Lemma `Tbds`, §4, §5). Numerics: `scratch_B/*.py`.
Tags: **[proved]** = complete written proof below, *pending* the audit + blind reconstruction required by `ROLES.md`;
**[proved mod cited]** = proof complete up to precisely stated standard theorems; **[numerical]**; **[heuristic]**; **[failed]**; **[open]**.

## 0. Results at a glance

**Answer to P134-Q3: backward uniqueness FAILS** (NOTE B1, in the form below). The mechanism is *not* a spiral through coordinate planes:
$A$ is the multiplication operator $(A\varphi)(s)=s\varphi(s)$ on $L^2(0,1)$ (purely continuous spectrum $[0,1]$), and $x(t)$ is a bump that
travels toward $s=0$, self-similarly in the variable $u=\log s$, with amplitude decaying at the natural local rate. It reaches $s=0$ at a finite time $t'$.
Every pair of times, including far-apart pairs and the pair involving the end point $x(t')=0$, is handled by **one exact algebraic identity** (Lemma 3.2).

| # | Statement | Tag |
|---|---|---|
| T1 | For all $\gamma\in(0,1]$, $\varepsilon>0$: explicit $x\in C^1([0,\infty);L^2(0,1))$, $x\ne0$ on $[0,t')$, $x=0$ on $[t',\infty)$, $\sup\|x\|\le\varepsilon$, and $\mathcal G$ with $\mathrm{Lip}\le\gamma$, $\mathcal G(0)=0$ solving $(Ax)'=-x+\mathcal G(x)$, with $A=M_s$. Parameters $\delta=\gamma/16$, $\mu=\delta^2$, $t'=256/(e\gamma^2)$. | [proved] |
| C4.1 | Same for every $A$ having a reducing subspace on which it is unitarily equivalent to $M_s$ on $L^2(0,\eta)$; e.g. the kinetic $A=\xi_1/\langle\xi\rangle$ on a weighted $L^2(\mathbb R^3)$ (indefinite). | [proved] |
| P4.2 | If $A\le0$, backward uniqueness HOLDS for every Lipschitz $\mathcal G$ with $\mathrm{Lip}<1$ (no smallness of solutions needed). | [proved] |
| T4.3 | Compact version: $A=\mathrm{diag}(e^{-nh_0})$ on $\ell^2$ with explicit $h_0=h_0(\gamma)$; the solution is a wave packet over $\gtrsim 2\delta/h_0$ modes. | [proved] |
| P5.1 | (Q2/B3) The curve of T1 cannot be realised by any $\mathcal G$ that is Fréchet differentiable at $0$. | [proved] |
| P5.2 | (Q2) $A\ge0$, $\mathcal G=L$ linear, $\|L\|<1$: backward uniqueness HOLDS (analytic semigroup). | [proved mod cited] |
| P5.3 | (Q2) $A\ge0$, $\mathcal G\in C^2$ with $D\mathcal G(z)$ self-adjoint $\forall z$, $\sup\|D\mathcal G\|<1$: backward uniqueness HOLDS among $C^1$ solutions, hence among $L^\infty$ solutions when $\mathcal G$ is as in the paper's main theorem. | [proved] |
| R5.4 | (Q2, $A\ge0$) Reduction of Q2 to an explicit missing lemma ML (nonautonomous, non-symmetric, $C^1$-in-time coefficient). | [proved] reduction; ML [open] |

Numerics (evidence only): the exact global Lipschitz constant of the T1 curve is $\approx 2.09\,\delta$, i.e. $\approx0.13\gamma$ for $\delta=\gamma/16$
[numerical]; the equation residual in the original variables is at finite-difference level [numerical] (§6).

## 1. Setting and conventions

$\mathbb H$ is a real separable Hilbert space (for a complex space, regard it as real with $\mathrm{Re}\langle\cdot,\cdot\rangle$: norms, hence Lipschitz
constants and Kirszbraun's theorem, are unchanged). $A$ is bounded self-adjoint. Equation (1.1): $\frac{d}{dt}(Ax)=-x+\mathcal G(x)$. A *weak
$L^2_{loc}$ solution* (NZ §1) is $x\in L^2_{loc}((0,\infty);\mathbb H)$ with $Ax\in H^1_{loc}((0,\infty);\mathbb H)$ and (1.1) in $L^2_{loc}$.

Notation: $(T_cf)(u)=f(u-c)$ (unitary on $L^2(\mathbb R)$, $T_aT_b=T_{a+b}$); $\|\cdot\|$ is the $L^2$ norm; $\hat f(\xi)=\int f(v)e^{-iv\xi}dv$, so that
$\|f\|^2=\frac1{2\pi}\|\hat f\|^2$. Throughout,
$$\psi(w):=\cos^2(\pi w/2)\ \ (|w|\le1),\qquad \psi(w):=0\ \ (|w|>1).$$
Then $\psi\in C^1(\mathbb R)$, $\psi'(w)=-\frac\pi2\sin(\pi w)$ on $[-1,1]$ is Lipschitz, so $\psi\in H^2(\mathbb R)$, with $\psi''=-\frac{\pi^2}2\cos(\pi w)$
on $(-1,1)$ and $\psi''=0$ outside $[-1,1]$.

## 2. Main theorem (explicit parameters)

Fix $\gamma\in(0,1]$ and $\varepsilon>0$ (for $\gamma>1$ use $\gamma=1$). Put
$$\delta:=\gamma/16,\quad \mu:=\delta^2,\quad \lambda_0:=e^{-1},\quad t':=\lambda_0/\mu=\frac{256}{e\,\gamma^2},\quad b_0:=\varepsilon\,\delta^{-1/2},\quad
\lambda(t):=\lambda_0(1-t/t').$$
Let $\mathbb H=L^2(0,1)$ and $(A\varphi)(s)=s\varphi(s)$: bounded, self-adjoint, positive, injective, not boundedly invertible (spectrum $[0,1]$), not compact.
For $0\le t<t'$ and $s\in(0,1)$, with $w:=\delta^{-1}\log(s/\lambda(t))$, define
$$x(t)(s):=b_0\,s^{-1/2}\,(1-t/t')^{1/\mu}\,\psi(w),$$
$$g(t)(s):=b_0\,s^{-1/2}\,(1-t/t')^{1/\mu}\Big[\big(1-\tfrac{s}{\lambda(t)}\big)\psi(w)+\delta\,\tfrac{s}{\lambda(t)}\,\psi'(w)\Big],$$
and $x(t):=0$, $g(t):=0$ for $t\ge t'$. ($x(t)$ is supported in $s\in[\lambda(t)e^{-\delta},\lambda(t)e^{\delta}]$, which moves linearly to $0$; note $\mu/\delta=\delta$.)

**Theorem 1.** [proved]
(a) $x\in C^1([0,\infty);\mathbb H)$ and $g\in C([0,\infty);\mathbb H)$; in particular $x\in L^2_{loc}$, $Ax\in C^1\subset H^1_{loc}$, and $\frac{d}{dt}(Ax)(t)=-x(t)+g(t)$
holds for **every** $t\ge0$ (so (1.1) holds in $L^2_{loc}$ once $g=\mathcal G(x)$).
(b) $x(t)\ne0$ for $0\le t<t'$, $x(t)=0$ for $t\ge t'$, and $\sup_{t\ge0}\|x(t)\|=\|x(0)\|=\tfrac{\sqrt3}{2}\varepsilon$.
(c) $\|g(t_1)-g(t_2)\|\le\gamma\|x(t_1)-x(t_2)\|$ for **all** $t_1,t_2\ge0$; and $t\mapsto x(t)$ is injective on $[0,t']$.
(d) There is $\mathcal G:\mathbb H\to\mathbb H$ with $\mathrm{Lip}(\mathcal G)\le\gamma$, $\mathcal G(0)=0$ and $\mathcal G(x(t))=g(t)$ for all $t\ge0$; it may also be taken
bounded, $\sup\|\mathcal G\|\le\gamma\varepsilon$.

Consequently $x_1:=x$ and $x_2:\equiv0$ are two weak $L^2_{loc}$ solutions of (1.1) (even classical $C^1$ solutions, in $L^2(0,\infty)$) with
$\sup\|x_i\|\le\varepsilon$, $x_1=x_2$ on $[t',\infty)$ and $x_1(t)\ne x_2(t)$ for every $t\in[0,t')$. This answers NOTE §2 / B1 (except compactness of $A$,
which is supplied by Theorem 4.3).

## 3. Proof of Theorem 1

### 3.1 Logarithmic coordinates and intrinsic time

$U:L^2(0,1)\to L^2(-\infty,0)$, $(U\varphi)(u):=e^{u/2}\varphi(e^u)$, is unitary (substitute $s=e^u$, $ds=e^u\,du$), and $UAU^{-1}$ is multiplication by
$e^u$. We identify $L^2(-\infty,0)$ with the closed subspace of $L^2(\mathbb R)$ of functions vanishing a.e. on $(0,\infty)$.

*Intrinsic time.* For $0\le t<t'$ put $\tau(t):=-\mu^{-1}\log(1-t/t')$: a smooth increasing bijection $[0,t')\to[0,\infty)$ with
$\tau'(t)=\big(\mu t'(1-t/t')\big)^{-1}=1/\lambda(t)$ (as $\mu t'=\lambda_0$). Along it,
$$e^{-\tau}=(1-t/t')^{1/\mu},\qquad \ell(\tau):=\log\lambda(t)=-1-\mu\tau .$$

*Profiles.* $\Psi(v):=\psi(v/\delta)$ and $\Gamma(v):=(1-e^v)\Psi(v)+\mu e^v\Psi'(v)$. Both are supported in $[-\delta,\delta]$, $\Psi\in H^2(\mathbb R)\cap C^1$,
$\Gamma\in H^1(\mathbb R)$. Since $\Psi'(v)=\delta^{-1}\psi'(v/\delta)$ and $\mu/\delta=\delta$,
$$\Gamma(v)=\delta\,\tilde\Gamma(v/\delta),\qquad \tilde\Gamma(w):=p(w)\psi(w)+e^{\delta w}\psi'(w),\quad p(w):=\frac{1-e^{\delta w}}{\delta}. \tag{3.1}$$

*The curve in these coordinates.* For $t<t'$, writing $\tau=\tau(t)$, $\ell=\ell(\tau)$, a direct substitution ($u=\log s$, $w=(u-\ell)/\delta$) gives
$$X(\tau):=Ux(t)=b_0e^{-\tau}\,T_{\ell(\tau)}\Psi,\qquad Y(\tau):=Ug(t)=b_0e^{-\tau}\,T_{\ell(\tau)}\Gamma. \tag{3.2}$$
(For $Y$: $\big(1-\tfrac s\lambda\big)\psi(w)+\delta\tfrac s\lambda\psi'(w)=(1-e^{v})\Psi(v)+\mu e^{v}\Psi'(v)$ at $v=u-\ell$.) All these functions are supported in
$[\ell-\delta,\ell+\delta]\subset(-\infty,-1+\delta]\subset(-\infty,0)$ (since $\ell\le-1$), so they lie in $L^2(-\infty,0)$ and $U^{-1}$ applies.
Put $X(\infty):=Y(\infty):=0$ (the images of $x(t),g(t)$ for $t\ge t'$).

### 3.2 Regularity and the equation (Theorem 1(a),(b))

**Lemma 3.1.** If $f\in H^1(\mathbb R)$, then $c\mapsto T_cf$ belongs to $C^1(\mathbb R;L^2(\mathbb R))$ with derivative $-T_cf'$. [proved]

*Proof.* $\big\|h^{-1}(T_{c+h}f-T_cf)+T_cf'\big\|=\big\|h^{-1}(T_hf-f)+f'\big\|$ by unitarity. By Plancherel this is $(2\pi)^{-1/2}$ times the $L^2$ norm of
$\big(\frac{e^{-ih\xi}-1}{h}+i\xi\big)\hat f(\xi)$, which tends to $0$ pointwise and is dominated by $2|\xi||\hat f(\xi)|\in L^2$; dominated convergence gives the
derivative. Continuity of $c\mapsto T_cf'$ is strong continuity of translations. $\square$

By Lemma 3.1, the chain rule and $\ell'=-\mu$, $\tau\mapsto X(\tau)$ is $C^1([0,\infty);L^2(\mathbb R))$ with
$$X'(\tau)=b_0e^{-\tau}\,T_{\ell(\tau)}\big(-\Psi+\mu\Psi'\big),$$
again supported in $(-\infty,0)$. Hence $x=U^{-1}X\circ\tau\in C^1([0,t');\mathbb H)$ with $x'(t)=\lambda(t)^{-1}U^{-1}X'(\tau(t))$.

*Equation on $[0,t')$.* $U(Ax'(t))=e^u\lambda^{-1}X'(\tau)=b_0e^{-\tau}e^{u-\ell}\,T_\ell(-\Psi+\mu\Psi')=b_0e^{-\tau}T_\ell\big(e^v(-\Psi+\mu\Psi')\big)$, using
$e^{u-\ell}(T_\ell f)(u)=(T_\ell(e^vf))(u)$. Adding $Ux(t)=b_0e^{-\tau}T_\ell\Psi$ gives $b_0e^{-\tau}T_\ell\Gamma=Ug(t)$ by (3.2). So $Ax'+x=g$ on $[0,t')$, and
$(Ax)'=Ax'$ because $A$ is bounded.

*At $t'$.* $\|x(t)\|=b_0e^{-\tau}\|\Psi\|=b_0(1-t/t')^{1/\mu}\delta^{1/2}\|\psi\|\to0$, and $\|x(t)\|/(t'-t)\to0$ as $t\uparrow t'$ because $1/\mu\ge256>1$.
Further $\|x'(t)\|=\lambda^{-1}b_0e^{-\tau}\|\Psi-\mu\Psi'\|=(b_0/\lambda_0)e^{-(1-\mu)\tau}\|\Psi-\mu\Psi'\|\to0$ (as $\lambda=\lambda_0e^{-\mu\tau}$). Hence $x$,
extended by $0$, is differentiable at $t'$ with $x'(t')=0$ and $x'$ is continuous there: $x\in C^1([0,\infty);\mathbb H)$. Then $g=Ax'+x$ on $[0,\infty)$
(both sides vanish for $t\ge t'$), so $g\in C([0,\infty);\mathbb H)$. This proves (a). For (b): $\|x(t)\|=b_0e^{-\tau(t)}\delta^{1/2}\|\psi\|$ is positive and
decreasing on $[0,t')$, with value $\varepsilon\|\psi\|=\varepsilon\sqrt{3/4}$ at $t=0$ ($\|\psi\|^2=\int_{-1}^1\cos^4(\pi w/2)dw=3/4$). $\square$

### 3.3 Exact reduction of the global Lipschitz bound to two profile inequalities

**Lemma 3.2 (identity).** If $T$ is a linear isometry of a real Hilbert space, $f$ a vector and $a\in\mathbb R$, then
$\|f-aTf\|^2=(1-a)^2\|f\|^2+a\|f-Tf\|^2$. [proved]

*Proof.* LHS $=(1+a^2)\|f\|^2-2a\langle f,Tf\rangle$ and $\|f-Tf\|^2=2\|f\|^2-2\langle f,Tf\rangle$; substitute. $\square$

**Lemma 3.3 (reduction).** Assume
$$\text{(P1)}\ \ \|\Gamma\|\le\gamma\|\Psi\|,\qquad\qquad \text{(P2)}\ \ \|\Gamma-T_c\Gamma\|\le\gamma\|\Psi-T_c\Psi\|\ \ \text{for all }c\ge0 .$$
Then $\|Y(\tau_1)-Y(\tau_2)\|\le\gamma\|X(\tau_1)-X(\tau_2)\|$ for all $\tau_1,\tau_2\in[0,\infty]$. Moreover
$\|X(\tau_1)-X(\tau_2)\|\ge b_0e^{-\tau_1}(1-e^{-(\tau_2-\tau_1)})\|\Psi\|>0$ for $\tau_1<\tau_2\le\infty$. [proved]

*Proof.* Let $\tau_1<\tau_2<\infty$, $h:=\tau_2-\tau_1$, $a:=e^{-h}\in(0,1)$. Since $\ell(\tau_2)=\ell(\tau_1)-\mu h$, (3.2) gives
$X(\tau_1)-X(\tau_2)=b_0e^{-\tau_1}T_{\ell(\tau_1)}\big(\Psi-aT_{-\mu h}\Psi\big)$ and the same with $(Y,\Gamma)$. Translations are unitary, so by Lemma 3.2 with $T=T_{-\mu h}$:
$$\|X(\tau_1)-X(\tau_2)\|^2=b_0^2e^{-2\tau_1}\big[(1-a)^2\|\Psi\|^2+a\|\Psi-T_{-\mu h}\Psi\|^2\big],$$
and the same with $(Y,\Gamma)$. As $\|f-T_{-c}f\|=\|T_cf-f\|$, (P1) and (P2) with $c=\mu h$ bound the $\Gamma$-bracket by $\gamma^2$ times the
$\Psi$-bracket (both terms carry nonnegative coefficients since $a>0$). If $\tau_2=\infty$: $\|Y(\tau_1)\|=b_0e^{-\tau_1}\|\Gamma\|\le\gamma b_0e^{-\tau_1}\|\Psi\|=\gamma\|X(\tau_1)\|$ by (P1).
The lower bound is the first bracket term (for $\tau_2=\infty$ it is $\|X(\tau_1)\|$). $\square$

Remark. Lemma 3.3 needs no chord-arc estimate and no case split into near and far pairs. By translation invariance and homogeneity, the Lipschitz ratio of a pair depends only on $h=\tau_2-\tau_1\in(0,\infty]$.

### 3.4 Profile estimates

**Lemma 3.4 (translation lower bound for $\psi$).** Let $R(c):=\int\psi(w)\psi(w-c)\,dw$ and $\rho(c):=\|\psi-T_c\psi\|^2=2(R(0)-R(c))$. Then
$$R(c)=\tfrac14\Big[(2-c)\big(1+\tfrac12\cos\pi c\big)+\tfrac{3}{2\pi}\sin\pi c\Big]\ (0\le c\le2),\qquad R(c)=0\ (c\ge2),\qquad R(-c)=R(c),$$
and $\rho(c)\ge\frac13\min(c^2,1)$ for all $c\in\mathbb R$. [proved]

*Proof.* For $0\le c\le2$ the supports overlap on $[c-1,1]$, where
$\psi(w)\psi(w-c)=\frac14\big[1+\cos\pi w+\cos\pi(w-c)+\frac12\cos\pi(2w-c)+\frac12\cos\pi c\big]$. Over $[c-1,1]$ the five terms integrate to
$2-c$, $\frac{\sin\pi c}{\pi}$, $\frac{\sin\pi c}{\pi}$, $-\frac{\sin\pi c}{2\pi}$ and $\frac{(2-c)\cos\pi c}{2}$. This gives $R$. Differentiating,
$R'(c)=\frac14\big[-1+\cos\pi c-\frac\pi2(2-c)\sin\pi c\big]$, so for $0\le c\le 2$
$$\rho(c)=-2\!\int_0^cR'=\tfrac12\!\int_0^c\Big[1-\cos\pi y+\tfrac\pi2(2-y)\sin\pi y\Big]dy .$$
(i) $0\le c\le\frac12$: on $[0,\frac12]$ the integrand is $\ge\frac\pi2\cdot\frac32\cdot2y$ (because $1-\cos\ge0$, $2-y\ge\frac32$ and $\sin\pi y\ge2y$), so $\rho(c)\ge\frac{3\pi}{8}c^2\ge\frac{c^2}3$.
(ii) $\frac12\le c\le1$: the integrand is $\ge0$ on $[0,1]$, so
$\rho(c)\ge\frac12\int_0^{1/2}\big[1-\cos\pi y+\frac\pi2\sin\pi y\big]dy=\frac12\big(1-\frac1\pi\big)>0.34>\frac13\ge\frac{c^2}3$.
(iii) $1\le c\le2$: $\sin\pi c\le0$ and $(2-c)(1+\frac12\cos\pi c)\le\frac32$, so $R(c)\le\frac38$ and $\rho(c)\ge2(\frac34-\frac38)=\frac34$.
(iv) $c\ge2$: $\rho=2R(0)=\frac32$. The case $c<0$ follows by evenness. $\square$

(Numerically $\min_c\rho(c)/\min(c^2,1)=5/4$, attained at $c=1$; the formula for $R$ matches quadrature to $7\cdot10^{-12}$ [numerical].)

**Lemma 3.5 (size of $\tilde\Gamma$).** For $0<\delta\le\frac1{16}$, $\tilde\Gamma\in H^1(\mathbb R)$, $\|\tilde\Gamma\|\le1.94$ and $\|\tilde\Gamma'\|\le7.17$. Hence
$M:=\max(\|\tilde\Gamma'\|,2\|\tilde\Gamma\|)\le7.2$. [proved]

*Proof.* On $[-1,1]$, $e^{\delta w}\le e^{1/16}<1.0645$ and $|p(w)|\le|w|e^{\delta|w|}\le1.0645|w|$ (from $|1-e^x|\le|x|e^{|x|}$). A.e.
$\tilde\Gamma'=-e^{\delta w}\psi+p\psi'+\delta e^{\delta w}\psi'+e^{\delta w}\psi''$. The exact values
$\|\psi\|^2=\frac34$, $\|\psi'\|^2=\frac{\pi^2}4$, $\|\psi''\|^2=\frac{\pi^4}4$, $\|w\psi\|^2=\frac18\big(2-\frac{15}{\pi^2}\big)$ and $\|w\psi'\|^2=\frac{\pi^2}{12}-\frac18$
follow from $\cos^4x=\frac{3+4\cos2x+\cos4x}8$, $\int_{-1}^1w^2\cos(\pi w)dw=-\frac4{\pi^2}$ and $\int_{-1}^1w^2\cos(2\pi w)dw=\frac1{\pi^2}$. Hence
$\|\tilde\Gamma\|\le1.0645(\|w\psi\|+\|\psi'\|)\le1.0645(0.2450+1.5708)<1.94$ and
$\|\tilde\Gamma'\|\le1.0645(\|\psi\|+\|w\psi'\|+\tfrac1{16}\|\psi'\|+\|\psi''\|)\le1.0645(0.8661+0.8352+0.0982+4.9349)<7.17$. $\square$

(Numerically $\|\tilde\Gamma\|\approx1.812$ and $\|\tilde\Gamma'\|\approx5.703$ at $\delta=1/16$ [numerical].)

### 3.5 Verification of (P1), (P2), and Theorem 1(c)

With the unitary dilation $(S_\delta f)(v):=\delta^{-1/2}f(v/\delta)$ we have $T_cS_\delta=S_\delta T_{c/\delta}$, $\Psi=\delta^{1/2}S_\delta\psi$ and, by (3.1),
$\Gamma=\delta^{3/2}S_\delta\tilde\Gamma$. Hence, with $b:=c/\delta$,
$$\|\Psi\|=\delta^{1/2}\|\psi\|,\quad\|\Gamma\|=\delta^{3/2}\|\tilde\Gamma\|,\quad \|\Psi-T_c\Psi\|=\delta^{1/2}\rho(b)^{1/2},\quad \|\Gamma-T_c\Gamma\|=\delta^{3/2}\|\tilde\Gamma-T_b\tilde\Gamma\|.$$
Since $\tilde\Gamma\in H^1$, $\|\tilde\Gamma-T_b\tilde\Gamma\|\le\min(|b|\,\|\tilde\Gamma'\|,2\|\tilde\Gamma\|)\le M\min(|b|,1)$ (Minkowski applied to
$\tilde\Gamma(w)-\tilde\Gamma(w-b)=\int_0^1b\,\tilde\Gamma'(w-\theta b)d\theta$). By Lemma 3.4, $\rho(b)^{1/2}\ge3^{-1/2}\min(|b|,1)$. Therefore

* (P2) holds if $\delta M\le\gamma/\sqrt3$. Indeed $\delta M\le\frac{\gamma}{16}\cdot7.2=0.45\gamma<0.577\gamma$.
* (P1) holds if $\delta\|\tilde\Gamma\|\le\gamma\|\psi\|$. Indeed $\frac{\gamma}{16}\cdot1.94<0.13\gamma<0.86\gamma$.

By Lemma 3.3, $\|Y(\tau_1)-Y(\tau_2)\|\le\gamma\|X(\tau_1)-X(\tau_2)\|$ on $[0,\infty]$. For $t_1,t_2\ge0$ let $\tau_i:=\tau(t_i)$ if $t_i<t'$ and $\tau_i:=\infty$ otherwise.
Then $x(t_i)=U^{-1}X(\tau_i)$ and $g(t_i)=U^{-1}Y(\tau_i)$, and $U$ is unitary, so (c) follows. Injectivity on $[0,t']$ is the lower bound in Lemma 3.3. $\square$

### 3.6 Kirszbraun extension (Theorem 1(d)) and conclusion

On $S:=\{x(t):t\ge0\}$ define $\mathcal G_0(x(t)):=g(t)$. This is well defined: if $x(t_1)=x(t_2)$ then (c) forces $g(t_1)=g(t_2)$; injectivity is not even needed here.
$\mathcal G_0$ is $\gamma$-Lipschitz on $S$, and $\mathcal G_0(0)=g(t')=0$.

*Kirszbraun–Valentine theorem* (Kirszbraun 1934 for $\mathbb R^n$; Valentine, Amer. J. Math. 67 (1945) for arbitrary Hilbert spaces; see Benyamini–Lindenstrauss,
*Geometric Nonlinear Functional Analysis I*, Thm 1.12): if $H_1,H_2$ are Hilbert spaces, $S\subset H_1$ and $f:S\to H_2$ is $L$-Lipschitz, then $f$ has an $L$-Lipschitz
extension $F:H_1\to H_2$. Hypotheses hold with $H_1=H_2=\mathbb H$, $L=\gamma$. Hence $\mathcal G$ exists with $\mathrm{Lip}(\mathcal G)\le\gamma$, $\mathcal G(0)=0$ and $\mathcal G(x(t))=g(t)$.

*Bounded variant.* Let $r$ be the metric projection onto the closed ball $\bar B_\varepsilon$. It is $1$-Lipschitz (projection onto a closed convex set) and
fixes $S\subset\bar B_\varepsilon$ by (b). So $\mathcal G\circ r$ is $\gamma$-Lipschitz, agrees with $\mathcal G$ on $S$, vanishes at $0$, and $\|\mathcal G(r(z))\|\le\gamma\|r(z)\|\le\gamma\varepsilon$.

*Conclusion.* $x_2\equiv0$ solves (1.1) because $\mathcal G(0)=0$; $x_1=x$ solves it by (a) and $g=\mathcal G(x)$. Smallness holds by (b); coincidence on
$[t',\infty)$ and difference on $[0,t')$ hold by (b). $\blacksquare$

*Why this is not the coordinate-plane spiral.* The spectrum is continuous, there are no modes, and the solution is a transport profile
$X(\tau)=b_0e^{-\tau}T_{-1-\mu\tau}\Psi$ in $u=\log s$. Smallness of $\mathcal G$ comes from two balanced errors on the bump of log-width $2\delta$: the
mismatch of natural decay rates across the bump ($|1-e^v|\le2\delta$) and the transport term ($\mu|\Psi'|/|\Psi|\sim\mu/\delta$). The choice $\mu=\delta^2$
balances them at $O(\delta)$. The price is the extinction time $t'=\lambda_0/\delta^2\sim\gamma^{-2}$.

## 4. Other operators $A$

### 4.1 Transfer to any $A$ with a Lebesgue-type spectral piece at $0^+$ (kinetic case included)

**Corollary 4.1.** [proved] Let $A'$ be bounded self-adjoint on a real separable Hilbert space $\mathbb H'$. Suppose there are $\eta>0$ and a linear isometry
$V:L^2(0,\eta)\to\mathbb H'$ with $A'V=VM_s$, where $M_s$ is multiplication by $s$. Then for all $\gamma\in(0,1]$ and $\varepsilon>0$ the conclusions of
Theorem 1 hold for $A'$: there are a $\gamma$-Lipschitz $\mathcal G'$ with $\mathcal G'(0)=0$ and a solution $\hat x\in C^1$ with $\hat x\ne0$ on $[0,\hat t')$,
$\hat x=0$ on $[\hat t',\infty)$ and $\sup\|\hat x\|\le\varepsilon$.

*Proof.* Run §2–3 on $L^2(0,\eta)$ with $\lambda_0:=\eta e^{-1}$, so that $U$ maps onto $L^2(-\infty,\log\eta)$, $\ell(\tau)=\log\eta-1-\mu\tau$, and all supports
lie in $u\le\log\eta-1+\delta<\log\eta$. Every step is unchanged; only the extinction time becomes $\hat t'=\lambda_0/\mu$. Put $\hat x:=Vx$ and $\hat g:=Vg$.
Then $(A'\hat x)'=A'Vx'=VM_sx'=V(g-x)=\hat g-\hat x$. Distances are preserved by $V$, so (c) and injectivity transfer. Apply Kirszbraun in $\mathbb H'$. $\square$

*Sufficient condition.* The hypothesis holds if some $\varphi_0\in\mathbb H'$ has $A'$-spectral measure $\mu_{\varphi_0}$ supported in $[0,\eta]$ and mutually
absolutely continuous with Lebesgue measure on $(0,\eta)$. The cyclic subspace of $\varphi_0$ is then unitarily equivalent, with $A'\leftrightarrow M_s$, to
$L^2((0,\eta),\mu_{\varphi_0})$, which is isometric to $L^2(0,\eta)$ via $f\mapsto f\,(d\mu_{\varphi_0}/ds)^{1/2}$.

*Kinetic example (NZ §4: $A=\xi_1/\langle\xi\rangle$, a multiplication operator on a weighted $L^2$ space $L^2(\mathbb R^3,m(\xi)d\xi)$, $m>0$).* Let
$a(\xi)=\xi_1/\langle\xi\rangle$, $E=\{\xi_1>0,\ (\xi_2,\xi_3)\in[0,1]^2\}$, and
$(V\varphi)(\xi):=m(\xi)^{-1/2}\mathbf 1_E(\xi)\,\varphi(a(\xi))\,(\partial_{\xi_1}a(\xi))^{1/2}$. Here $\partial_{\xi_1}a=(1+\xi_2^2+\xi_3^2)/\langle\xi\rangle^3>0$, and for fixed
$(\xi_2,\xi_3)$ the map $\xi_1\mapsto a$ is a bijection of $(0,\infty)$ onto $(0,1)$. So $\|V\varphi\|^2=\int_{[0,1]^2}\int_0^1|\varphi(s)|^2ds=\|\varphi\|^2_{L^2(0,1)}$
and $aV\varphi=V(s\varphi)$. Hence backward uniqueness fails, for Lipschitz $\mathcal G$ of arbitrarily small constant, with the kinetic operator
itself (indefinite and injective). This does *not* concern the bilinear $\mathcal G=B(x,x)$ of the Boltzmann application.

### 4.2 Sign obstruction: if $A\le0$, backward uniqueness holds

**Proposition 4.2.** [proved] Let $A\le0$ be bounded self-adjoint, $\mathrm{Lip}(\mathcal G)\le\gamma<1$, and let $x_1,x_2$ be weak $L^2_{loc}$ solutions of (1.1)
on $(0,\infty)$ with $x_1=x_2$ a.e. on $[t',\infty)$. Then $x_1=x_2$ a.e. on $(0,\infty)$. No smallness or boundedness of $x_i$ is needed.

*Proof.* $e:=x_1-x_2$ satisfies $e\in L^2_{loc}$, $Ae\in H^1_{loc}$ and $(Ae)'=-e+f$ with $\|f(t)\|=\|\mathcal G(x_1)-\mathcal G(x_2)\|\le\gamma\|e(t)\|$. By NZ Lemma 2.1
(`2.1lem`; it only needs $e\in L^2_{loc}$, $Ae\in H^1_{loc}$ and $A$ bounded self-adjoint), $Q(t):=\langle Ae,e\rangle$ is absolutely continuous with
$Q'=2\langle(Ae)',e\rangle=-2\|e\|^2+2\langle f,e\rangle\le-2(1-\gamma)\|e\|^2\le0$ a.e. Hence $Q$ is nonincreasing and $Q(t')=0$, so $Q\ge0$ on $(0,t']$. But
$Q\le0$ because $A\le0$. So $Q\equiv0$ on $(0,t']$, and $0=Q(t')-Q(t)\le-2(1-\gamma)\int_t^{t'}\|e\|^2$, giving $e=0$ a.e. $\square$

Together with Corollary 4.1, failure of backward uniqueness lives in the positive spectral part. Theorem 1 uses $A\ge0$.

### 4.3 Compact $A$: a sampled wave packet (NOTE B1 with "$A$ compact")

Let $\psi_4(w):=\cos^4(\pi w/2)$ for $|w|\le1$ and $0$ otherwise. Then $\psi_4\in C^3$, and $\psi_4''''$ is bounded and piecewise continuous, so
$\psi_4\in H^3(\mathbb R)$. $\psi_4$ is even and nonincreasing on $[0,\infty)$, and $|\psi_4'(w)|=\pi\cos^2(\pi w/2)\sin(\pi w)\ge\pi/4$ on $[\frac16,\frac12]$.

**Lemma 4.4 (translation lower bound, general).** [proved] Let $\phi\ge0$ be continuous, even, nonincreasing on $[0,\infty)$, supported in $[-1,1]$, absolutely
continuous with $|\phi'|\ge m>0$ a.e. on $[a,b]\subset[0,1]$, $a<b$. Then $\|\phi-T_c\phi\|^2\ge K\min(c^2,1)$ for all $c$, with $K:=(b-a)^3m^2/4$.
For $\phi=\psi_4$: $K_4:=\pi^2/1728$.

*Proof.* (1) *Monotonicity.* $\rho_\phi(c):=\|\phi-T_c\phi\|^2=2(R_\phi(0)-R_\phi(c))$, where $R_\phi(c)=\int\phi(w)\phi(w-c)dw$. By the layer-cake formula
$\phi=\int_0^\infty\mathbf 1_{\{\phi>y\}}dy$, where each $\{\phi>y\}$ is an open interval $(-r(y),r(y))$ or empty. Tonelli gives
$R_\phi(c)=\iint|(-r(y),r(y))\cap(c-r(y'),c+r(y'))|\,dy\,dy'$. The overlap length of two intervals centred at $0$ and $c$ is nonincreasing in $c\ge0$, by
direct case check: it equals $2\min(r,r')$ for $c\le|r-r'|$ and $(r+r'-c)_+$ afterwards. So $\rho_\phi$ is nondecreasing on $[0,\infty)$ and even.
(2) For $0<c\le(b-a)/2$ and $w\in[a+c,b]$ we have $\phi(w-c)-\phi(w)=\int_{w-c}^w(-\phi')\ge mc$; symmetrically $|\phi(w)-\phi(w-c)|\ge mc$ on $[-b+c,-a]$. So
$\rho_\phi(c)\ge2(b-a-c)m^2c^2\ge(b-a)m^2c^2$. (3) For $c\ge(b-a)/2$, $\rho_\phi(c)\ge\rho_\phi((b-a)/2)\ge(b-a)^3m^2/4$. Since $b-a\le1$, (2) and (3) give the
claim. For $\psi_4$ take $[a,b]=[\frac16,\frac12]$ and $m=\pi/4$. $\square$

*Constants* (all are explicit finite numbers computed from $\psi=\psi_4$; numerical values are [numerical], but the proof only uses their definitions):
$K':=\min(\|\psi\|^2,K_4)=K_4$ (since $\|\psi_4\|^2=35/64$), and, with $e_*:=e^{1/16}$,
$$B_0:=e_*(\|w\psi\|+\|\psi'\|),\quad B_1:=e_*(\|\psi\|+\|w\psi'\|+\tfrac1{16}\|\psi'\|+\|\psi''\|),\quad
B_2:=e_*(\tfrac1{16}\|\psi\|+2\|\psi'\|+\|w\psi''\|+\tfrac18\|\psi''\|+\|\psi'''\|),$$
$$M_0:=\max(B_1,2B_0)\approx9.05,\qquad M_1:=\max(\|\psi''\|,2\|\psi'\|)\approx6.98,\qquad M_2:=\max(B_2,2B_1)\approx44.4 .$$
For $0<\delta\le\frac1{16}$, with $\tilde\Gamma$ as in (3.1) but built from $\psi_4$, Leibniz' rule gives $\|\tilde\Gamma\|\le B_0$, $\|\tilde\Gamma'\|\le B_1$ and
$\|\tilde\Gamma''\|\le B_2$. Here $\tilde\Gamma''=-\delta e^{\delta w}\psi+(\delta^2-2)e^{\delta w}\psi'+p\psi''+2\delta e^{\delta w}\psi''+e^{\delta w}\psi'''$, and the bounds
use $|p|\le e_*|w|$, $e^{\delta w}\le e_*$ and $|\delta^2-2|\le2$.

**Theorem 4.3.** [proved] Given $\gamma\in(0,1]$ and $\varepsilon>0$ put
$$\delta:=\min\Big\{\tfrac1{16},\ \tfrac{\gamma\sqrt{K'}}{2M_0}\Big\},\quad\mu:=\delta^2,\quad h_0:=\min\Big\{\tfrac{\delta\sqrt{K'}}{4M_1},\ \tfrac{\gamma\sqrt{K'}}{4M_2},\ \tfrac12\Big\},\quad
b_0:=\frac{\varepsilon}{\sqrt{5/4}\,\delta^{1/2}\|\psi_4\|}.$$
Let $\mathbb H=\ell^2(\mathbb N)$ and $Ae_n=e^{-nh_0}e_n$ ($n\ge1$): compact, positive, injective, not boundedly invertible. Let $\Psi,\Gamma,\ell,\tau,t'=\lambda_0/\mu$
be as in §3 (with $\psi_4$, $\lambda_0=e^{-1}$). Put $X(\tau,u):=b_0e^{-\tau}\Psi(u-\ell(\tau))$, $Y(\tau,u):=b_0e^{-\tau}\Gamma(u-\ell(\tau))$, $u_n:=-nh_0$, and
$$x_n(t):=\sqrt{h_0}\,X(\tau(t),u_n),\qquad g_n(t):=\sqrt{h_0}\,Y(\tau(t),u_n)\quad(0\le t<t'),\qquad x(t)=g(t)=0\ (t\ge t').$$
Then statements (a)–(d) of Theorem 1 hold, with $\sup_t\|x(t)\|\le\varepsilon$ in (b).

*Proof.* *Equation.* $X(\cdot,u)$ is $C^1$ pointwise with $\partial_\tau X=b_0e^{-\tau}(-\Psi+\mu\Psi')(u-\ell)$, since $\Psi\in C^1$. As $e^{-nh_0}\lambda(t)^{-1}=e^{u_n-\ell}$,
$$e^{-nh_0}x_n'+x_n=\sqrt{h_0}\,b_0e^{-\tau}\big[e^{v}(-\Psi+\mu\Psi')(v)+\Psi(v)\big]_{v=u_n-\ell}=g_n .$$
*Regularity.* For $t\in[0,t_1]$ with $t_1<t'$ only finitely many $n$ (those with $u_n\in[\ell(\tau(t_1))-\delta,-1+\delta]$) have $x_n\not\equiv0$, so $x\in C^1([0,t_1];\ell^2)$.
At most $2\delta/h_0+1$ coordinates are nonzero at a time, so $\|x(t)\|\le(2\delta+h_0)^{1/2}b_0e^{-\tau}\|\psi_4\|_\infty$ and
$\|x'(t)\|\le(2\delta+h_0)^{1/2}\lambda^{-1}b_0e^{-\tau}(\|\psi_4\|_\infty+\delta\|\psi_4'\|_\infty)=O(e^{-(1-\mu)\tau})$. As in §3.2, $x\in C^1([0,\infty);\ell^2)$,
$g=Ax'+x$ is continuous, and the equation holds for every $t$.

*Sampling lemma.* Let $(SF)_n:=\sqrt{h_0}F(u_n)$. If $F\in H^1(\mathbb R)$ vanishes on $(-h_0,\infty)$, then
$\big|\|SF\|^2-\|F\|^2\big|\le2h_0\|F\|\|F'\|$. Proof: the cells $C_n=[u_n,u_n+h_0)$, $n\in\mathbb Z$, tile $\mathbb R$, and for $\varphi:=F^2$ (absolutely continuous)
$|h_0\varphi(u_n)-\int_{C_n}\varphi|\le h_0\int_{C_n}|\varphi'|$. Sum, and use $\|\varphi'\|_{L^1}\le2\|F\|\|F'\|$; the terms with $n\le0$ vanish.
All differences below are supported in $u\le-1+\delta<-h_0$.

*Profile bounds.* Fix $\tau_1<\tau_2\le\infty$, $h=\tau_2-\tau_1$, $a=e^{-h}$ ($a=0$ if $h=\infty$), $b=\mu h/\delta=\delta h$, and $[\,\cdot\,]:=(1-a)^2+a\min(b^2,1)$.
Let $F_X:=X(\tau_1)-X(\tau_2)=b_0e^{-\tau_1}T_{\ell(\tau_1)}D\Psi$ and $F_Y:=b_0e^{-\tau_1}T_{\ell(\tau_1)}D\Gamma$, where $Df:=f-aT_{-\mu h}f$. Then
$F_X'=b_0e^{-\tau_1}T_{\ell(\tau_1)}D\Psi'$ and likewise for $F_Y'$. Apply Lemma 3.2 to $f\in\{\Psi,\Psi',\Gamma,\Gamma'\}$, together with the dilation identities
$\Psi^{(j)}=\delta^{1/2-j}S_\delta\psi^{(j)}$, $\Gamma^{(j)}=\delta^{3/2-j}S_\delta\tilde\Gamma^{(j)}$, the bounds $\|f-T_cf\|\le\min(|c|\|f'\|,2\|f\|)$ and Lemma 4.4:
$$\|D\Psi\|^2\ge\delta K'[\,\cdot\,],\ \ \|D\Psi'\|^2\le\delta^{-1}M_1^2[\,\cdot\,],\ \ \|D\Gamma\|^2\le\delta^3M_0^2[\,\cdot\,],\ \ \|D\Gamma'\|^2\le\delta M_2^2[\,\cdot\,].$$
For instance $\|\Gamma'-T_c\Gamma'\|\le\delta^{1/2}\min(|b|\|\tilde\Gamma''\|,2\|\tilde\Gamma'\|)\le\delta^{1/2}M_2\min(|b|,1)$ and $\|\Gamma'\|=\delta^{1/2}\|\tilde\Gamma'\|\le\delta^{1/2}M_2/2$.
This step uses $\tilde\Gamma\in H^2$, i.e. $\psi_4\in H^3$. Hence
$$\|F_X'\|\le\tfrac{M_1}{\delta\sqrt{K'}}\|F_X\|,\qquad\|F_Y\|\le\tfrac{\delta M_0}{\sqrt{K'}}\|F_X\|\le\tfrac\gamma2\|F_X\|,\qquad\|F_Y'\|\le\tfrac{M_2}{\sqrt{K'}}\|F_X\|.$$
*Conclusion.* By the sampling lemma and the choice of $h_0$:
$\|SF_X\|^2\ge\|F_X\|^2\big(1-\tfrac{2h_0M_1}{\delta\sqrt{K'}}\big)\ge\tfrac12\|F_X\|^2$ and
$\|SF_Y\|^2\le\|F_Y\|^2+2h_0\|F_Y\|\|F_Y'\|\le\big(\tfrac{\gamma^2}4+\tfrac{h_0\gamma M_2}{\sqrt{K'}}\big)\|F_X\|^2\le\tfrac{\gamma^2}2\|F_X\|^2$.
So $\|g(t_1)-g(t_2)\|=\|SF_Y\|\le\gamma\|SF_X\|=\gamma\|x(t_1)-x(t_2)\|$, and $\|SF_X\|>0$ gives injectivity. Similarly
$\|x(t)\|^2=\|SX(\tau)\|^2\le(1+\tfrac{h_0M_1}{\delta\sqrt{K'}})\|X(\tau)\|^2\le\tfrac54b_0^2\delta\|\psi_4\|^2=\varepsilon^2$. Kirszbraun as in §3.6. $\square$

With the rigorous (crude) constants, $h_0/\delta\approx2.7\cdot10^{-3}$, so the packet covers $\sim740$ modes. Numerically $h_0\le\delta/4$ already reproduces the
continuous Lipschitz ratio, $h_0=\delta$ inflates it by a factor $\approx2.6$, and $h_0=2\delta$ destroys injectivity: the bump fits between two sample points
[numerical]. The mechanism needs spectral log-gaps $\lesssim\delta\lesssim\gamma$; see the heuristic in §5.4.

<!-- CONTINUE-5 -->
