Curated by Paata Ivanisvili

# N029, question (b), the endpoint for balls in dimension three: at $p=\frac n{n-2}=3$ the gain of $M_\lambda$ is of the exact order $\lambda$ for all functions

Problem: N029 (Ivanisvili--Jaye--Nazarov 2017, §1.1). Role: constructor A, eighteenth pass, 22 December 2026. Sixth file of this target; it continues `constructor_A5.md` (cited as [A5]), which is not changed.

**Status: PROVED for $n=3$ (constructor's claim; not yet audited).** For $n=3$, $p=3$: $\ \|M_\lambda f\|_3^3\ge(1+c\lambda)\|f\|_3^3$ for all $0\le f\in L^3(\mathbb R^3)$, $0\le\lambda\le1$. With the upper bound $(1+\lambda)^3-1$ of the first file (§6) the order is exactly $\lambda$. The missing step of [A5], §5 (additivity of the fluxes) is proved here in the form that is needed for $n=3$ (Lemma B). The proof uses two earlier results of this target: [A5], Theorem 1, and [A3], Proposition B; both are audited (Errata of these files).
**Not proved:** $n\ge4$. The proof uses $p_0-1=\frac2{n-2}>1$ in two places (§7); for $n=4$ both are borderline.

## 1. Statement, conventions

$n=3$, $B(x,r)$ are Euclidean balls, $A_rf(x)$ is the mean of $f$ over $B(x,r)$, $F=M_\lambda f$, $g=F-f$, $M_0f=\sup_rA_rf\le F$.

> **Theorem.** There is an absolute constant $c>0$ with $\|M_\lambda f\|_3^3\ge(1+c\lambda)\|f\|_3^3$ for all $0\le f\in L^3(\mathbb R^3)$ and $0\le\lambda\le1$.

*Reductions.* $M_\lambda$ is bounded and sublinear on $L^3$, so it is continuous, and we may assume $0\le f\in C_c(\mathbb R^3)$, $f\not\equiv0$. Then $0\le g\le F\le\|f\|_\infty$ everywhere, and $F=O(|x|^{-3})$ at infinity. $M_\lambda f$ increases with $\lambda$, so we may assume $0<\lambda\le\lambda_0$, with $\lambda_0$ from [A5], Theorem 1; $\beta$ is the number of that theorem, $c\lambda\le\beta\le C\lambda$, and $\lambda_0$ is so small that $\beta\le1$. Since $F^3-f^3\ge gF^2$, it is enough to prove
$$\int f^3\,dx\le\frac C\beta\int gF^2dx\tag{1.1}$$
or $\|M_0f\|_3\ge(1+c)\|f\|_3$. By [A3], Proposition B (stated there for $p\ge4$; it holds for $p\ge3$, Errata, item 1, of that file), $(\frac32)^{1/3}\|f\|_3\le\|M_0f\|_3+C\,\mathfrak D^{1/3}$ with $\mathfrak D=\int_0^\infty\int(\sqrt\tau|\nabla P_\tau f|)^3dx\frac{d\tau}\tau$, $P_\tau=e^{\tau\Delta/2}$. So from now on we may assume
$$\mathfrak D\ge c_1\int f^3dx .\tag{1.2}$$
$C,c$ are absolute constants. Fixed constants are chosen in the order $K,\vartheta,\Lambda,R,\eta$ (§2), then $\kappa_0$ and the numerical constants of §§3, 4, then $\varpi$ (§2). None of them depends on $\lambda$ or $f$.

*Notation.* $\Gamma(v)=\frac1{4\pi|v|}$; $u_{y,r}$ is the uniform probability measure on $B(y,r)$; $\Gamma_r=\Gamma-\Gamma*u_{0,r}$. So $\Gamma_r\ge0$, $\Gamma_r=0$ outside $B(0,r)$, $\Gamma_r\le\Gamma$, and $\Gamma_r(v)\ge\frac cr$ for $|v|\le\frac r2$. For $y\in\mathbb R^3$, $s>0$:
$$a(y,s)=s\,A_sf(y),\qquad \Delta_s(y)=A_sf(y)-A_sA_{\Lambda s}A_{\Lambda s}f(y),\qquad H_{y,s}(t)=\int_{|x-y|<t}\frac{g(x)\,dx}{\max(|x-y|,s)^2}.$$
$a$ is the flux at the scale $s$. We call $(y,s)$ an *own pair*, $y\in\mathcal O_s$, if $\Delta_s(y)\ge\eta A_sf(y)$ and $s^{-2}\int_{B(y,C_*s)}g\le\kappa_*a(y,s)$; here $C_*$ (large) and $\kappa_*$ (small) are fixed in §4.

## 2. Most of $\|f\|_3^3$ is seen by own pairs

> **Lemma A.** If (1.2) holds, then $\displaystyle\int f^3\le C\int_0^\infty\int_{\mathcal O_s}\bigl(A_sf(y)\bigr)^3dy\,\frac{ds}s+C\int gF^2dx .$

*Proof.* Let $D=D(x,\tau)=\sqrt\tau|\nabla P_\tau f(x)|$, $U=P_{K\tau}f(x)$, $K\ge64$; $p_\tau$ is the kernel of $P_\tau$.

**(a)** $\int\!\!\int_{D<\epsilon U}D^3dx\frac{d\tau}\tau\le\epsilon\int\sup_\tau P_\tau f\cdot\int_0^\infty D^2\frac{d\tau}\tau dx\le C\epsilon\|f\|_3^3$ by Hölder's inequality and the $L^3$ bounds for the maximal function and the square function of the heat semigroup; $C$ does not depend on $K$. Fix $\epsilon$ with $C\epsilon\le\frac{c_1}2$. Then $\frac{c_1}2\int f^3\le\int\!\!\int_{D\ge\epsilon U}D^3dx\frac{d\tau}\tau\le C\int\!\!\int_{D\ge\epsilon U}U^3dx\frac{d\tau}\tau$, since $D\le CP_{2\tau}f\le C_KU$.

**(b)** Let $s=\vartheta\sqrt\tau$, $r=\Lambda s=\frac12\sqrt{K\tau}$ and $h=\Delta_s=A_sf-A_sA_rA_rf$. Then
$$\nabla P_\tau f=\nabla P_\tau h+\nabla P_\tau(1-A_s)f+\nabla P_\tau A_sA_rA_rf .$$
The second term is at most $C\vartheta^2\tau^{-1/2}P_{2\tau}f\le C\vartheta^2K^{3/2}\tau^{-1/2}U$ (Taylor's formula for $p_\tau$, $s\le\sqrt\tau$). Moreover $|\nabla A_r(A_rf)|\le\frac Cr A_{2r}f$, so the third term is at most $\frac CrP_\tau A_sA_{2r}f\le\frac C{\sqrt{K\tau}}U$. Choose first $K$, then $\vartheta$ (and $\Lambda=\frac{\sqrt K}{2\vartheta}$) such that each of the two is at most $\frac\epsilon4\tau^{-1/2}U$. If $D\ge\epsilon U$, then $\frac\epsilon2U\le\sqrt\tau|\nabla P_\tau h|\le CP_{2\tau}|h|$, i.e.
$$P_{2\tau}|h|(x)\ge4c_2U(x).\tag{2.1}$$

**(c)** $h^+\le A_sf$. As $A_rA_rf\le A_r(f+g)\le f+g+A_rg$, we have $h^-\le\min\bigl(A_sA_rA_rf,\ A_s(g+A_rg)\bigr)$. The part of the integral $P_{2\tau}|h|(x)=\int p_{2\tau}(v)|h|(x-v)dv$ over $|v|>R\sqrt\tau$ is at most $C_Ke^{-R^2/16}U(x)\le c_2U(x)$ if $R$ is large, because $|h|\le A_sf+A_sA_rA_rf$. Let $R_1=R+C_*+\sqrt K+1$. We call $(x,\tau)$ with $D\ge\epsilon U$ a *payer* if
$$\int_{B(x,R_1\sqrt\tau)}g\ge\varpi\tau^{3/2}U(x).$$
If $(x,\tau)$ is not a payer and $\varpi$ is small, then the part of (2.1) with $h^-$, $|v|\le R\sqrt\tau$, is at most $C\varpi U\le c_2U$; so $\int_{|v|\le R\sqrt\tau}p_{2\tau}(v)h^+(x-v)dv\ge2c_2U(x)$. On $B(x,R\sqrt\tau)$ we have $h^+\le A_sf\le C_3U(x)$. Hence the set $E_{x,\tau}=\{y\in B(x,R\sqrt\tau):h(y)\ge c_2U(x)\}$ has measure $\ge c\tau^{3/2}$. For $y\in E_{x,\tau}$: $\Delta_s(y)\ge c_2U(x)\ge\frac{c_2}{C_3}A_sf(y)$; this fixes $\eta=\frac{c_2}{C_3}$. Also $A_sf(y)\ge h(y)\ge c_2U(x)$, and $s^{-2}\int_{B(y,C_*s)}g\le s^{-2}\varpi\tau^{3/2}U(x)\le C\varpi\,a(y,s)\le\kappa_*a(y,s)$ if $\varpi$ is small. So $y\in\mathcal O_s$. Therefore the integral of $U^3$ over the non-payers is at most
$$C\int\!\!\int U(x)^3\tau^{-3/2}|E_{x,\tau}|\,dx\frac{d\tau}\tau\le C\int_0^\infty\int_{\mathcal O_s}(A_sf(y))^3dy\,\frac{ds}s .$$

**(d) Payers.** Fix a dyadic number $\Phi$ and let $\mathcal P_\Phi$ be the set of payers with $\Phi\le U<2\Phi$; on it $\tau$ is bounded, since $U\le C\tau^{-3/2}\|f\|_1$. By Vitali's lemma there are disjoint balls $\mathfrak B_m=B(x_m,R_1\sqrt{\tau_m})$, $(x_m,\tau_m)\in\mathcal P_\Phi$, such that every $(x,\tau)\in\mathcal P_\Phi$ satisfies $|x-x_m|\le3R_1\sqrt{\tau_m}$, $\tau\le4\tau_m$ for some $m$. *Claim:* the measure $dx\frac{d\tau}\tau$ of the part of $\mathcal P_\Phi$ that belongs to $m$ is at most $C\tau_m^{3/2}$. *Proof.* On $\mathcal P_\Phi$ we have $D\ge\epsilon\Phi$, and $c\Phi\le u\le C\Phi$ for $u=P_\tau f(x)$: the upper bound is clear, and $\epsilon U\le D\le\int\frac{|v|}{\sqrt\tau}p_\tau(v)f(x-v)dv\le Nu+\frac\epsilon2U$ for a large constant $N$. Let $\varphi\ge0$ be a convex $C^2$ function on $[0,\infty)$, $\varphi=0$ near $0$, $\varphi''=1$ on $[c\Phi,C\Phi]$, $\varphi''=0$ outside $[\frac c2\Phi,2C\Phi]$; so $\varphi(u)\le C\Phi u$. Let $\chi(x)=\exp\bigl(-\frac{|x-x_m|^2}{2(K-5)\tau_m}\bigr)$. From $\partial_\tau u=\frac12\Delta u$,
$$\frac d{d\tau}\int\chi\varphi(u)=\frac12\int\varphi(u)\Delta\chi-\frac12\int\chi\varphi''(u)|\nabla u|^2 .$$
Integrate over $0<\tau<4\tau_m$. As $\chi+\tau_m|\Delta\chi|\le C\exp\bigl(-\frac{|x-x_m|^2}{2(K-4)\tau_m}\bigr)=:C\chi_1$ and $P_\tau\chi_1\le C\tau_m^{3/2}p_{K\tau_m}(\cdot-x_m)$ for $\tau\le4\tau_m$, we get $\int\!\!\int_0^{4\tau_m}\chi\varphi''(u)|\nabla u|^2d\tau dx\le C\Phi\sup_{\tau\le4\tau_m}\int\chi_1P_\tau f\le C\Phi\tau_m^{3/2}U(x_m,\tau_m)\le C\Phi^2\tau_m^{3/2}$. On the part of $\mathcal P_\Phi$ that belongs to $m$, $\chi\ge c$ and $|\nabla u|^2\ge\epsilon^2\Phi^2/\tau$. This proves the claim.
So $\int\!\!\int_{\mathcal P_\Phi}U^3\le C\Phi^3\sum_m\tau_m^{3/2}\le C\Phi^2\sum_m\int_{\mathfrak B_m}g$. On $\mathfrak B_m$ we have $\Phi\le P_{K\tau_m}f(x_m)\le CP_{2K\tau_m}f(z)\le CM_0f(z)\le CF(z)$. Since $\sum_\Phi\Phi^2\mathbf 1\{F(z)\ge c\Phi\}\le CF(z)^2$ over dyadic $\Phi$, the payers contribute at most $C\int gF^2$. ∎

## 3. Additivity of the fluxes at a point

Let $L=2\Lambda+1$, $\omega_{y,s}=u_{y,s}*u_{0,\Lambda s}*u_{0,\Lambda s}$ (supported in $B(y,Ls)$), so $\Delta_s(y)=\int f\,d(u_{y,s}-\omega_{y,s})$.

> **Lemma B.** There are absolute constants $C_4\ge4L$, $C_5,C_6\ge1$ and $\kappa_0,c_4>0$ with the following property. Let $z\in\mathbb R^3$ and $0<d_1<\dots<d_M$ with $d_{l+1}\ge C_5d_l$. For every $l$ let $0<s_l\le d_l/C_4$ and let $Y_l\subset B(z,d_l)$ be a finite non-empty set, such that $|y-y'|\ge2Ls_l$ for $y\ne y'$ in $Y_l$, and
> $$\Delta_{s_l}(y)\ge\eta A_{s_l}f(y),\qquad H_{y,s_l}(C_6d_l)\le\kappa_0\,a(y,s_l)\qquad(y\in Y_l).$$
> Then $\displaystyle A_{2d_1}f(z)\ge c_4\sum_{l=1}^M\frac1{d_l}\sum_{y\in Y_l}a(y,s_l).$

*Idea.* A walk starts near $z$ and jumps to uniformly distributed points of balls around its position. A jump from $x$ costs $g(x)$. The jumps are chosen so large that the cost is controlled by the numbers $H$; at every $y\in Y_l$ the own mass of $f$ is collected.

*Proof.* **One stage.** Fix $l$ and omit it: $d,s,Y$. Let $\varepsilon=\frac1{10}$, $\delta(x)=\operatorname{dist}(x,Y)$, $\varrho(x)=\varepsilon\max(\delta(x),s)$, $G=B(z,20d)$. The kernel $P$ moves a point $x\in G$ to a uniformly distributed point of $B(x,\varrho(x))$; the walk stops when it leaves $G$. For a (signed) measure $m$ on $G$ with bounded density let $\mathcal Gm=\sum_{k\ge0}m(\mathbf 1_GP)^k$ be the density of the visits in $G$. The series converges geometrically in $L^1$, because the jumps have radius $\ge\varepsilon s$ and $G$ is bounded; $W=\mathcal Gm$ is the only integrable solution of $W=m+(WP)\mathbf 1_G$. Let $\pi=(WP)\mathbf 1_{G^c}$ be the exit measure. Summation of $\Gamma*\delta_x-\Gamma*u_{x,\varrho(x)}=\Gamma_{\varrho(x)}(\cdot-x)$ gives
$$\Gamma*m-\Gamma*\pi=O_W,\qquad O_W(x)=\int_GW(x')\Gamma_{\varrho(x')}(x-x')dx' .\tag{3.1}$$
Let $m_0$ be a probability measure on $B(z,3d)$ with density $\le C d^{-3}$, and for $0\le t\le1$
$$m_t=m_0+t\,c_*\frac sd\sum_{y\in Y}(\omega_{y,s}-u_{y,s}),\qquad W_t=\mathcal Gm_t,\quad \pi_t,\quad O_t=O_{W_t}.$$
Here $c_*\in(0,1]$ is an absolute constant that is chosen below. The balls $B(y,Ls)$, $y\in Y$, are disjoint and contained in $B(z,\frac32d)$, since $Ls\le\frac d4$. Put $\mathcal K=\bigcup_{y\in Y}B(y,s)$, $\phi_y=\Gamma*(u_{y,s}-\omega_{y,s})$. We have $0\le\phi_y\le\frac Cs\mathbf 1_{B(y,Ls)}$, because $\Gamma$ is superharmonic and $\Gamma*u_{y,s}=\Gamma*\omega_{y,s}$ outside $B(y,Ls)$. So by (3.1)
$$O_t=\Gamma*m_0-\Gamma*\pi_t-tc_*\frac sd\sum_{y}\phi_y,\qquad 0\le\frac sd\sum_y\phi_y\le\frac Cd .\tag{3.2}$$

*Claim: $W_1\ge0$.* **(i)** Suppose $W_t\ge0$ for some $t$. Then $\pi_t\ge0$, and its mass is $m_t(\mathbb R^3)=1$. By (3.2) $O_t\le\Gamma*m_0\le\frac Cd$. For $x\in G$ and $|x'-x|\le\frac14\varrho(x)$ we have $|x'-x|\le\frac12\varrho(x')$, as $\varrho$ is $\varepsilon$-Lipschitz; so $O_t(x)\ge\frac c{\varrho(x)}\int_{B(x,\varrho(x)/4)}W_t$. Therefore $\int_{B(x,\varrho(x)/4)}W_t\le C\frac{\varrho(x)}d$ for all $x\in G$. If $x\in\mathbb R^3$ can be reached from $x'\in G$, i.e. $|x-x'|<\varrho(x')$, then $\varrho(x')\le\frac{\varrho(x)}{1-\varepsilon}$ and $\varrho(x')\ge\frac{\varrho(x)}{1+\varepsilon}$. A covering of $G\cap B(x,\frac{\varrho(x)}{1-\varepsilon})$ by a bounded number of the balls above gives
$$(W_tP)(x)\le\frac C{d\,\varrho(x)^2}\quad(x\in\mathbb R^3),\qquad W_t(x)\le\frac{C_7}{d\,\max(\delta(x),s)^2}\quad(x\in G);\tag{3.3}$$
for the second estimate note that $m_0\le Cd^{-3}$, that $\varrho\le3d$ on $G$, and that $\frac sd\omega_{y,s}\le\frac C{ds^2}\mathbf 1_{B(y,Ls)}$. $C_7$ does not depend on $c_*\le1$.
**(ii)** Still let $W_t\ge0$. For $x\in B(z,\frac32d)$: $\Gamma*m_0(x)\ge\frac1{4\pi\cdot4.5d}=\frac1{18\pi d}$, and $\Gamma*\pi_t(x)\le\frac1{4\pi\cdot18.5d}=\frac1{74\pi d}$. If $c_*$ is small, (3.2) gives $O_t(x)\ge\frac{c_5}d$ with an absolute constant $c_5$. Let $x\in\mathcal K$; then $\varrho(x)=\varepsilon s$. By (3.3) the part of $O_t(x)$ with $|x'-x|<\theta s$ is at most $\frac{C_7}{ds^2}\int_{|v|<\theta s}\Gamma(v)dv\le\frac{C_7\theta^2}{2d}\le\frac{c_5}{2d}$ for a small constant $\theta$. In the rest $\Gamma_{\varrho(x')}\le\frac1{4\pi\theta s}$, so $\int_{|x'-x|<\varrho(x')}W_t(x')dx'\ge2\pi\theta c_5\frac sd$. As $\varrho(x')\le2\varepsilon s$ there,
$$(W_tP)(x)=\int_{|x'-x|<\varrho(x')}\frac{W_t(x')}{|B(0,\varrho(x'))|}dx'\ge\frac{c_6}{ds^2}\qquad(x\in\mathcal K),\tag{3.4}$$
where $c_6>0$ does not depend on $c_*$. Now fix $c_*$ so small that also $c_*\frac sd|B(0,s)|^{-1}\le\frac{c_6}{2ds^2}$.
**(iii)** $W_t$ is affine in $t$, $W_{t'}=W_t+(t'-t)E$ with $E=\mathcal G\bigl(c_*\frac sd\sum(\omega_{y,s}-u_{y,s})\bigr)$, a bounded function ($E\in L^1$, and $P$ has a bounded density). Let $T$ be the largest number in $[0,1]$ with $W_t\ge0$ for $0\le t\le T$ ($W_0=\mathcal Gm_0\ge0$; closedness is clear). Suppose $T<1$, and let $t'>T$ be close to $T$. On $\mathcal K$, by (3.4) for $t=T$, $W_{t'}\ge-\frac{c_6}{2ds^2}+(W_TP)-(t'-T)\sup|EP|\ge0$. On $G\setminus\mathcal K$ we have $m_{t'}\ge0$, so $W_{t'}\ge W_{t'}P$. Hence the negative part $N$ of $W_{t'}$ satisfies $N\le(NP)\mathbf 1_G$, and by iteration $N\le N(\mathbf 1_GP)^k\mathbf 1_G\to0$ in $L^1$. So $W_{t'}\ge0$, a contradiction. This proves the claim, and (3.3) holds for $t=1$.

*The inequality of the stage.* For every $x$, $A_{\varrho(x)}f(x)\le f(x)+g(x)$. Integrate this with the weight $W=W_1\ge0$: $\int f\,d(WP)\le\int_GW(f+g)$. As $WP=(W-m_1)$ on $G$ and $WP=\pi_1$ outside,
$$\int f\,dm_0\ \ge\ \int f\,d\pi_1+c_*\frac sd\sum_{y\in Y}\Delta_s(y)-\int_GWg .\tag{3.5}$$
Here $\frac sd\Delta_s(y)\ge\frac{\eta}d\,a(y,s)$. For $x\in G$ let $y$ be the point of $Y$ next to $x$; then $|x-y|=\delta(x)\le21d$. So by (3.3) $\int_GWg\le\frac{C_7}d\sum_{y\in Y}H_{y,s}(22d)\le C_7\kappa_0\frac1d\sum_Ya(y,s)$ if $C_6\ge22$.

**The stages together.** Stage 1 has $m_0=u_{z,2d_1}$. If $\pi_1^{(l)}$ is the exit measure of stage $l$, take $m_0^{(l+1)}=\pi_1^{(l)}*u_{0,2d_{l+1}}$. This is a probability measure with density $\le Cd_{l+1}^{-3}$; since the jumps have radius $\le2.1d_l$ inside $G_l$, $\pi_1^{(l)}$ is supported in $B(z,23d_l)$, and so $m_0^{(l+1)}$ is supported in $B(z,3d_{l+1})$ if $C_5\ge23$. Moreover
$$\int f\,dm_0^{(l+1)}=\int A_{2d_{l+1}}f\,d\pi_1^{(l)}\le\int(f+g)\,d\pi_1^{(l)},\qquad\int g\,d\pi_1^{(l)}\le\frac C{d_l^3}\int_{B(z,23d_l)}g\le\frac{C\kappa_0}{d_l}a(y,s_l)$$
for every $y\in Y_l$, by (3.3) ($\varrho\ge\varepsilon\cdot19d_l$ outside $G_l$) and with $C_6=25$, because $B(z,23d_l)\subset B(y,24d_l)$. Add (3.5) over $l$. The terms $\int fd\pi_1^{(l)}$ cancel, and
$$A_{2d_1}f(z)\ge\sum_l\bigl(c_*\eta-C\kappa_0\bigr)\frac1{d_l}\sum_{y\in Y_l}a(y,s_l)+\int f\,d\pi_1^{(M)}.$$
Choose $\kappa_0$ with $C\kappa_0\le\frac12c_*\eta$. ∎

## 4. Growth of the flux, the payment radius, early payers

**Lemma C (growth).** There are $\kappa_2,c>0$ with: if $R\ge4s$ and $H_{y,s}(2R)\le\kappa_2\,a(y,s)$, then for all $x$ with $|x-y|\le R$
$$F(x)\ge A_{3R}f(x)\ge c\Bigl(\frac Rs\Bigr)^\beta\frac{a(y,s)}R .\tag{4.1}$$
Moreover $\lim_{t\to\infty}H_{y,s}(t)\ge\kappa_2\,a(y,s)$, with strict inequality if $a(y,s)>0$.

*Proof.* Let $b(w,\varrho)=\frac1{4\pi}\int_{\varrho/e<|x-w|<\varrho}f(x)|x-w|^{-2}dx$. [A5], Theorem 1, with the centre $w\in B(y,s)$ and $r=\frac s2$, says $b(w,\frac{es}2)\le C(\frac sR)^\beta b(w,R)+C\int_{s/2<|x-w|<R}g(x)|x-w|^{-2}dx$ (the factor $(r/|x-w|)^\beta\le1$ is dropped; $R\ge4s\ge e^2\frac s2$). Take the mean over $w\in B(y,s)$. For every $x\in B(y,s)$ the set of $w\in B(y,s)$ with $\frac s2<|x-w|<\frac{es}2$ has measure $\ge cs^3$; so the left side becomes $\ge cs^{-2}\int_{B(y,s)}f=c'a(y,s)$. The mean over $w$ of $\mathbf 1\{|x-w|>\frac s2\}|x-w|^{-2}$ is at most $C\max(|x-y|,s)^{-2}$, so the last term becomes $\le CH_{y,s}(R+s)\le C\kappa_2a(y,s)$. If $C\kappa_2\le\frac{c'}2$, some $w\in B(y,s)$ has $b(w,R)\ge c(\frac Rs)^\beta a(y,s)$. As $B(w,R)\subset B(x,3R)$ and $b(w,R)\le CR^{-2}\int_{B(w,R)}f$, (4.1) follows. For the last statement let $R\to\infty$: $b(w,R)\le CR^{-2}\|f\|_1\to0$. ∎

**Constants.** Decrease $\kappa_0$ of Lemma B so that $\kappa_0\le\frac12\kappa_2$. Let $C_8=C_4$, $C_9=4C_6+8$, $C_*=C_8C_9$, $\kappa_*=\frac12\kappa_0$; then choose $\varpi$ in §2.

**The payment radius.** Let $y\in\mathcal O_s$; then $a(y,s)>0$ or the pair does not contribute to the integral in Lemma A. $H_{y,s}$ is continuous, $H_{y,s}(0)=0$, so there is a smallest $t=t(y,s)>0$ with
$$H_{y,s}(C_9t)=\kappa_0\,a(y,s).\tag{4.2}$$
As $H_{y,s}(C_*s)\le s^{-2}\int_{B(y,C_*s)}g\le\kappa_*a<\kappa_0a$, we have $t>C_8s$. Two cases:
- *(I) early payers:* $H_{y,s}(t)\ge\frac12\kappa_0a(y,s)$;
- *(II) late payers:* $H_{y,s}(t)<\frac12\kappa_0a(y,s)$. Then $\int_{t\le|x-y|<C_9t}g|x-y|^{-2}dx\ge\frac12\kappa_0a$, hence
$$\int_{B(y,C_9t)}g\ \ge\ \tfrac12\kappa_0\,a(y,s)\,t^2 .\tag{4.3}$$

Since $(A_sf)^3=a^3s^{-3}$, the integral in Lemma A is $S_{\rm I}+S_{\rm II}$, $\ S_{\rm I}=\int_0^\infty\int_{(y,s)\in{\rm I}}a(y,s)^3s^{-3}dy\frac{ds}s$.

> **Lemma D.** $S_{\rm I}\le\frac C\beta\int gF^2dx$.

*Proof.* For $(y,s)\in{\rm I}$ we have $a^3\le\frac2{\kappa_0}a^2H_{y,s}(t)$. So $S_{\rm I}\le C\int g(x)\mathcal U(x)dx$ with
$$\mathcal U(x)=\int_0^\infty\int_{(y,s)\in{\rm I},\,|x-y|<t(y,s)}\alpha^2s^{-3}dy\frac{ds}s,\qquad\alpha=\alpha(x;y,s)=\frac{a(y,s)}{\max(|x-y|,s)} .$$
Fix $x$. Write $s=2^i\theta$, $1\le\theta<2$, $i\in\mathbb Z$, so $\int_0^\infty\frac{ds}s=\int_1^2\frac{d\theta}\theta\sum_i$, and split the $y$ into the shells $2^{j-1}s\le|x-y|<2^js$ ($j\ge1$) and $|x-y|<s$ ($j=0$). Fix $\theta$ and $j$.

*Size.* Let $R=\max(|x-y|,4s)$. As $|x-y|<t$ and $t>C_8s$, $2R\le C_9t$, so $H_{y,s}(2R)\le\kappa_0a\le\kappa_2a$ and (4.1) gives $\alpha\le C2^{-j\beta}F(x)$.

*Sum.* We claim
$$\sum_{i\in\mathbb Z}\int_{(y,s)\in{\rm I},\ y\in\text{shell }j,\ |x-y|<t(y,s)}\alpha\,s^{-3}dy\le CF(x)\qquad(s=2^i\theta).\tag{4.4}$$
Let $d=d(i)=\max(2^j,2^{j_0})s$, where $2^{j_0}$ is the smallest power of $2$ that is $\ge C_4$. Then $|x-y|\le d$, $s\le\frac d{C_4}$ and $\alpha\le C\frac{a(y,s)}d$. Also $H_{y,s}(C_6d)\le\kappa_0a$: if $d=2^js$, $j\ge1$, then $t>|x-y|\ge\frac d2$ and $C_9t\ge C_6d$; if $d=2^{j_0}s\le2C_4s$, then $C_9t\ge C_9C_8s\ge C_6d$. Divide $\mathbb R^3$ into cubes of side $s$, and the cubes into $C$ classes such that points in different cubes of one class have distance $\ge2Ls$. In every cube choose a point $y$ of the domain of integration where $\alpha$ is at least half of its supremum. So for finitely many $i$ the left side of (4.4) is at most $C$ times a sum over one class and over the $i$ in one residue class mod $m_0$, $2^{m_0}\ge C_5$, of the numbers $\frac{a(y,s)}{d(i)}$ at the chosen points. By Lemma B ($z=x$; the values of $i$ without points are omitted) this is at most $CA_{2d_1}f(x)\le CF(x)$. This proves (4.4).

Since $\alpha^2\le C2^{-j\beta}F(x)\alpha$, we get $\mathcal U(x)\le C\sum_{j\ge0}2^{-j\beta}F(x)^2\le\frac C\beta F(x)^2$. ∎

## 5. Late payers

> **Lemma E.** $S_{\rm II}\le\frac C\beta\int gF^2dx$.

*Proof.* Fix $\theta\in[1,2)$ and let $\mathcal D_\theta$ be the nested grid of dyadic cubes with sides $2^m\theta$, $m\in\mathbb Z$. For $(y,s)\in{\rm II}$, $s=2^i\theta$, let $j\ge1$ be the integer with $2^{j-1}s\le t(y,s)<2^js$. Fix also $j$. For a cube $Q\in\mathcal D_\theta$ of side $d$ let $s=2^{-j}d$ and
$$Y(Q)=\{y\in Q:\ (y,s)\in{\rm II},\ \tfrac d2\le t(y,s)<d\} .$$
We only consider the cubes with $a(y,s)>0$ for some $y\in Y(Q)$ (*active* cubes). Let $z_Q$ be the centre of $Q$ and
$$\alpha_Q=\sup_{y\in Y(Q)}\frac{a(y,s)}d,\qquad\sigma_Q=\max\Bigl(\alpha_Q,\ \frac1d\int_{Y(Q)}a(y,s)s^{-3}dy\Bigr),\qquad\Phi_Q=\sup_{r\ge13d}A_rf(z_Q),\qquad Q^*=B(z_Q,(C_9+2)d).$$
Then $\int_{Y(Q)}a^3s^{-3}dy\le(\alpha_Qd)^2\sigma_Qd=\alpha_Q^2\sigma_Q|Q|$, so $S_{\rm II}\le\int_1^2\frac{d\theta}\theta\sum_{j\ge1}\sum_Q\alpha_Q^2\sigma_Q|Q|$. We collect four facts about active cubes.

**(F1)** $\int_{Q^*}g\ge c\,\alpha_Q|Q|$. This is (4.3) for a point $y\in Y(Q)$ with $a(y,s)\ge\frac12\alpha_Qd$.
**(F2)** $\alpha_Q\le C2^{-j\beta}\Phi_Q$, and $F\ge c\,\Phi_Q$ on $Q^*$. *Proof.* Use Lemma C for $y\in Y(Q)$ with $R=\max(\frac d2,4s)$, $x=y$: $2R\le C_9t$, so $\frac{a(y,s)}R\le C(\frac sR)^\beta A_{3R}f(y)$. As $\frac d2\le R\le2d$ ($j\ge1$) and $B(y,3R)\subset B(z_Q,7d)$, $A_{3R}f(y)\le CA_{13d}f(z_Q)$. For $x\in Q^*$ and $r\ge13d$, $B(z_Q,r)\subset B(x,Cr)$.
**(F3)** For every $z\in\mathbb R^3$: $\ \sum_{Q\ni z}\sigma_Q\le CF(z)$; and $\sigma_Q\le C\Phi_Q$. *Proof.* This is Lemma B again. For $z\in Q$, $y\in Y(Q)$ we have $|y-z|\le2d$. Let $d'=\max(2d,2^{j_0}s)$. Then $s\le d'/C_4$, and $H_{y,s}(C_6d')\le\kappa_0a(y,s)$, because $C_9t\ge\frac12C_9d\ge2C_6d$ and $C_9t\ge C_9C_8s\ge2C_4C_6s\ge C_62^{j_0}s$. For each $d$ at most one cube of side $d$ contains $z$. As in the proof of (4.4), $\sigma_Q$ is at most $C$ times a sum of numbers $\frac{a(y,s)}{d'}$ over a set of points $y\in Y(Q)$ with mutual distances $\ge2Ls$ (for $\sigma_Q=\alpha_Q$ one point is enough), and Lemma B gives the first claim. With one stage only and $z=z_Q$ it gives $\sigma_Q\le CA_{2d'}f(z_Q)\le C\Phi_Q$, since $d'\le Cd$.
**(F4)** There is a constant $T$ with $|\{z\in Q:F(z)\le T\Phi_Q\}|\ge\frac12|Q|$. *Proof.* Let $z\in Q$, $|w-z|\le\lambda r$. If $r\ge13d$, then $B(w,r)\subset B(z_Q,3r)$ and $A_rf(w)\le27\Phi_Q$. If $r<13d$, then $B(w,r)\subset B(z,2r)\subset B(z_Q,27d)$ and $A_rf(w)\le8M_0(f\mathbf 1_{B(z_Q,27d)})(z)$; by the weak type inequality the last function is $>T'\Phi_Q$ on a set of measure at most $\frac C{T'\Phi_Q}\int_{B(z_Q,27d)}f\le\frac C{T'}|Q|$.

*Packing.* Let $\Phi,\alpha,\Sigma$ be dyadic numbers and $\mathcal C$ the class of the active cubes with $\Phi_Q\in[\Phi,2\Phi)$, $\alpha_Q\in[\alpha,2\alpha)$, $\sigma_Q\in[\Sigma,2\Sigma)$. The sides of the cubes in $\mathcal C$ are bounded, since $\Phi_Q\le Cd^{-3}\|f\|_1$. So every cube of $\mathcal C$ is contained in a maximal one; the maximal cubes $Q_1,Q_2,\dots$ are disjoint. Let $\mathcal N(z)$ be the number of cubes of $\mathcal C$ that contain $z$. By (F3) $\mathcal N(z)\le C\frac{F(z)}\Sigma$, and by (F4)
$$\sum_{Q\in\mathcal C,\,Q\subset Q_m}|Q|\le2\int_{Q_m\cap\{F\le2T\Phi\}}\mathcal N(z)dz\le C\frac\Phi\Sigma|Q_m| .\tag{5.1}$$
By Vitali's lemma there is a disjoint subfamily $\{Q_{m'}^*\}$ of the balls $Q_m^*$ with $\bigcup_mQ_m^*\subset\bigcup_{m'}5Q_{m'}^*$. With (F1) and (F2)
$$\sum_m|Q_m|\le C\sum_{m'}|Q_{m'}|\le\frac C\alpha\sum_{m'}\int_{Q_{m'}^*}g\le\frac C\alpha\int_{\{F\ge c\Phi\}}g .$$
Hence
$$\sum_{Q\in\mathcal C}\alpha_Q^2\sigma_Q|Q|\le C\alpha^2\Sigma\cdot\frac\Phi\Sigma\sum_m|Q_m|\le C\,\alpha\,\Phi\int_{\{F\ge c\Phi\}}g .$$
*Summation.* For given $\Phi,\alpha$ there are at most $C(1+\log\frac{C\Phi}\alpha)$ values of $\Sigma$, since $\alpha_Q\le\sigma_Q\le C\Phi_Q$. By (F2) $\alpha\le C2^{-j\beta}\Phi$, and $\sum_\alpha\alpha(1+\log\frac{C\Phi}\alpha)\le C(1+j\beta)2^{-j\beta}\Phi$. Finally $\sum_\Phi\Phi^2\mathbf 1\{F(x)\ge c\Phi\}\le CF(x)^2$. So for fixed $\theta,j$
$$\sum_Q\alpha_Q^2\sigma_Q|Q|\le C(1+j\beta)2^{-j\beta}\int gF^2dx ,$$
and $\sum_{j\ge1}(1+j\beta)2^{-j\beta}\le\frac C\beta$. ∎

## 6. End of the proof

By Lemmas A, D, E, $\int f^3\le C(S_{\rm I}+S_{\rm II})+C\int gF^2\le\frac C\beta\int gF^2$. This is (1.1). So $\|M_\lambda f\|_3^3-\|f\|_3^3\ge\int gF^2\ge c\beta\|f\|_3^3\ge c'\lambda\|f\|_3^3$ for $\lambda\le\lambda_0$. If (1.2) fails, then $\|M_\lambda f\|_3\ge\|M_0f\|_3\ge(1+c)\|f\|_3$. For $\lambda_0<\lambda\le1$ use $M_\lambda f\ge M_{\lambda_0}f$. ∎

**Corollary.** For balls in $\mathbb R^3$ and $p=3$ the best constant $\varepsilon^*(3,3,\lambda)$ in $\|M_\lambda f\|_3\ge(1+\varepsilon)\|f\|_3$ satisfies $c\lambda\le\varepsilon^*\le(1+\lambda)^3-1$ for $0\le\lambda\le1$.

## 7. Remarks

1. *Where $n=3$ is used.* With $p_0=\frac n{n-2}$, $q=p_0-1=\frac2{n-2}$, $a(y,s)=s^{n-2}A_sf(y)$, the arguments of §§3, 4 up to (4.4), and (F1)--(F4), do not seem to need $n=3$ (other numerical constants; we did not write this out and do not claim it). (i) Lemma A, step (a), needs $p_0>2$. (ii) In Lemma D the sum over $j$ is $\sum_j2^{-j\beta(q-1)}$, which is $\le\frac C{\beta(q-1)}$ only for $q>1$; the same in Lemma E. For $n=4$ ($q=1$) both steps are borderline. For $n\ge5$ a further idea is needed: $\sum a_i^q$ is not controlled by $(\sum a_i)^q$. For $n\ge4$ the order stays between $\lambda^2$ and $\lambda$.
2. *Sanity checks.* (a) $f=\min(1,\frac1{|x|})\mathbf 1_{|x|<R}$, $\log R\gg\frac1\lambda$. Own pairs: $|y|\lesssim s$, $1\lesssim s\lesssim R$, $a\approx1$, and $\int\int(A_sf)^3dy\frac{ds}s\approx\log R\approx\int f^3$. Here $g\approx\lambda f$ for $1<|x|<R$, so $H_{y,s}(t)\approx\lambda\log\frac ts$ and $t(y,s)\approx s\,e^{\kappa/\lambda}$ (except near the end $R$): the pairs are early payers, and $\int gF^2\approx\lambda\log R$. This is (1.1) with equality of orders. (b) For $\lambda=0$, $\beta=0$ the constant in (1.1) is infinite, as it must be: for this $f$ the gain of $M_0$ is $O(1)$, while $\int f^3\approx\log R$. (c) Many poles: $f=\sum_{k\le N}N^{-1}|x-x_k|^{-1}$ in the unit ball. Every pole is alive up to the scale 1, and (F3) says $\sum_kN^{-1}\le CF$, with no loss of a factor per scale.
(d) *Numerics* (evidence only; `code_A/lemma_B_walk_check.py`, output in `code_A/lemma_B_walk_check_output.txt`): the walk of Lemma B for one point $y=z$, $\Lambda=6$, $s/d=\frac1{60},\frac1{300},\frac1{2000}$. For $c_*=0.05$: $W_1\ge0$, the exit mass is $1$, and $d\,W_t\max(\delta,s)^2$ stays between $43$ and $81$ in $|x|<\frac32d$ for $t=0,1$, uniformly in $s$, as (3.3), (3.4) say. For $c_*=0.5$, $s/d=\frac1{2000}$ the computed $W_1$ is negative at some points of the core: $c_*$ must be small.
3. *Literature.* The exact order at the endpoint was not found in the searches of 22 December 2026 (see the first file). Tools: stopped random walks and potentials of their occupation measures (standard), Vitali's lemma, Littlewood--Paley theory. The packing argument of §5 is of the type of the Carleson packing condition.

## 8. The steps to attack hardest

1. §3 (iii): the continuity argument for $W_t\ge0$; in (ii) the independence of $c_6$ from $c_*$; the cancellation of the exit terms between consecutive stages.
2. §2 (b), (c): the order of the constants $K,\vartheta,\Lambda,R,\eta,\kappa_0,C_*,\varpi$, and the payers in (d).
3. §4: the choice of $t(y,s)$ by (4.2), and that Lemma B is used only for points $x$ with $|x-y|<t(y,s)$.
4. §5: (F3) for all $z$, and the cancellation of $\Sigma$ in the packing argument.

## 9. For the sheet

At the endpoint $p=\frac n{n-2}$ for balls: for $n=3$ ($p=3$) $\ c\lambda\le\varepsilon^*(3,3,\lambda)\le(1+\lambda)^3-1$; for $n\ge4$ $\ c\lambda^2\le\varepsilon^*\le C\lambda$, and the order is exactly $\lambda$ on radial non-increasing functions.

## Errata after the audit (22 December 2026, 09:42 PT; the text above is unchanged, md5 f5b0f688b465f863feb99e27c6d28351)

Hostile audit (`audit_hostile_A6.md`) and blind reconstruction (`blind_reconstruction_A6.md`, level 1): the Theorem, the Corollary and Lemmas A–E are VALID. No change in a proof is needed. Remarks of the audit, all optional:

- E1 (§2 (d)). Vitali's lemma is used with balls whose radius is at least half of the supremum of the remaining radii; this gives τ ≤ 4τ_m.
- E2 (§4). The set {t(y,s) > τ} = {H_{y,s}(C₉τ) < κ₀a(y,s)} is open; so the sets I, II and Y(Q) are measurable.
- E3 (§3). The constants of Lemma B depend on η and Λ, which are fixed in §2.
- E4 (§5). The dyadic cubes are half-open, so that every pair belongs to exactly one cube.
- E5. By linear invariance the Theorem holds for ellipsoids in ℝ³.
- E6 (from the blind reconstruction, Section 2). Another walk gives Lemma B with explicit constants. Let δ(x) be the distance from x to Y. The jump is uniform in B(x,δ(x)/2) if δ(x) > 2s, and uniform in B(x,3s) if s < δ(x) ≤ 2s; if δ(x) ≤ s, the walk makes two jumps of radius Λs. The occupation measure of this walk is at least s/(216d) times the uniform distribution on every B(y,s), y ∈ Y. No parameter c_* is needed, and C₄ = max(4,2Λ), C₅ = 11, C₆ = 12, c₄ = η/432 are possible.
- E7. The status line "not yet audited" refers to the time of writing. The result is item (xvii) of the sheet N029.
- E8 (22 December 2026, 11:27 PT). §7, item 1, and §9: the case n ≥ 4 is settled in `constructor_A7.md`, by another summation over the places; the order is λ for every n ≥ 3.
