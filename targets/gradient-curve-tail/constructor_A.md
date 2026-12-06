# Constructor A — gradient-curve-tail (NSV Question 12.2)

Author role: note-writer + constructor A (first pass). Tags: [proved] / [conditional on X] / [numerical] / [heuristic] / [failed].
Notation as in `NOTE.md` §2. References: [NSV] = Nazarov–Sodin–Volberg, GAFA 17 (2007), arXiv:math/0510654v3 (numbering checked in
`data/pdf/P037.txt`); [Iva] = `paper/gef-basins/main.tex` (verified companion paper; we use its §2 notation, Lemma `flow`,
Lemma `sink`, Prop. `global`, the set $\mathcal P$ of §6.1, Lemma `meas`, Lemma `mtp`, Prop. `palm`).

## 0. Summary

Write $\Lambda(R)=-\log\mathbb P(\ell_0>R)$. Known before: $\Lambda(R)\le CR^{8/5}$ (from $\ell_0\ge|a_0|$ and [NSV, Thm 1.5]).

| claim | statement | status |
|---|---|---|
| Lemma 2.2 | $\mathbb P(\tau_0>t)=e^{-2t}$ for $t\ge0$ (NSV §12.2 assert this without proof) | [proved] §2 |
| Lemma 2.5 | Palm formula: $\mathbb E\sum_{a\in\mathcal Z\cap Q}\varphi(T_af)=\frac1\pi\mathbb E[\lvert\xi_1\rvert^2\varphi(f^{(0)})]$, $f^{(0)}=\sum_{k\ge1}\xi_kz^k/\sqrt{k!}$ | [proved] §2 (standard Kac–Rice) |
| **Theorem 1** | $\mathbb P(\ell_z>R)\le C\,R\,e^{-2R}$ for $R\ge1$; i.e. $\Lambda(R)\ge2R-\log R-C$ | [proved] §2 |
| Prop. 3 | reduction: $\mathbb P(\ell_0>2L)\le e^{-L^2/M}+e^{-e^{2M}}+\mathbb P^*(\mathrm{SL}_{M,L})$ (long arcs in deep sublevel sets) | [proved] §3 |
| Conjecture | $\Lambda(R)=R^{3/2+o(1)}$; the length tail is strictly heavier than the distance tail $e^{-R^{8/5}}$ | [heuristic] §4–5 |
| Spiral model | explicit entire function with an Archimedean-spiral crest; long gradient curve of small diameter | [numerical] §6 |
| Missing lemmas | (SL) sublevel length–area estimate (upper bound $3/2$); (RS) robust spiral lemma (lower bound $3/2$) | §7 |

So after this file: $\;2R-\log R-C\;\le\;\Lambda(R)\;\le\;CR^{8/5}$ [proved], conjecturally $\Lambda(R)=R^{3/2+o(1)}$.

## 1. Setting

$H$, $\gamma$ (law of $f$), $T_w$, $\langle a,b\rangle=\Re(a\bar b)$, $\nabla U=U_x+iU_y=\overline{f'/f}-z$, $X=-\nabla U$,
$\operatorname{div}X=-\Delta U=2$ on $\mathbb C\setminus\mathcal Z_f$: as in [Iva, §2]. $\mathcal P$ = the set of [Iva, §6.1]:
$f\in\mathcal G$ ([Iva, Prop. `global`]: every gradient curve bounded in both time directions, critical points nondegenerate
and isolated, zeros simple, no saddle connection) such that the conclusions of [NSV, Thm 1.2] hold (every basin is bounded by
finitely many smooth gradient curves and has area $\pi$; basins cover $\mathbb C$ up to a null set). $\mathcal P$ is invariant under
all $T_w$ and under unimodular multiplication and contains a Borel set of full measure. For fixed $z$, a.s. $z\notin\mathcal Z_f\cup
\operatorname{Crit}(f)$ and $z$ lies in a basin [NSV §1], [Iva (N2)]. For such $z$: $\Gamma_z$ = the gradient curve with $Z(0)=z$,
$a_z$ its sink, $\tau_z\in(0,\infty)$ the time at which it reaches $a_z$ (finite by [Iva, Lemma `sink`]: inside $D(a,\delta)$,
$\frac{d}{d\tau}|Z-a|^2\le-1$), $\ell_z=\int_0^{\tau_z}|\nabla U(Z(\tau))|\,d\tau$ its length. Since the zeros, basins and the flow of
$T_zf$ are those of $f$ shifted by $-z$, with the same time parametrisation ($U_{T_zf}=U_f(\cdot+z)$), we have
$\tau_z(f)=\tau_0(T_zf)$, $\ell_z(f)=\ell_0(T_zf)$, so the laws of $\tau_z,\ell_z$ do not depend on $z$.

## 2. Theorem 1: an exponent-one upper bound [proved]

### Lemma 2.1 (Liouville) [proved]
Let $f\in\mathcal P$, $a\in\mathcal Z_f$, $t\ge0$, $\Omega_a=B(a)\setminus\{a\}$, $E_t(a)=\{z\in\Omega_a:\tau_z>t\}$. Then $m_2(E_t(a))=\pi e^{-2t}$.

*Proof.* $\Omega_a$ is open and invariant under the flow $\Phi^\tau$ of $X$ in both time directions (points of one gradient curve have the
same forward limit). For $y\in\Omega_a$ the backward orbit $\{\Phi^{-\tau}(y):\tau\ge0\}$ is bounded ($f\in\mathcal G$) and lies in
$\{U\ge U(y)\}$, a closed set at positive distance from $\mathcal Z_f$ on bounded sets (since $U\to-\infty$ at zeros). So it stays in a
compact subset of $\mathbb C\setminus\mathcal Z_f$, and by [Iva, Lemma `flow`(b)] it is defined for all $\tau\ge0$. Hence
$\Phi^t:E_t(a)\to\Omega_a$ is defined, injective, and onto ($z=\Phi^{-t}(y)$ has $\tau_z=t+\tau_y>t$). $E_t(a)$ is open (the flow domain
is open and $\Omega_a$ is open), $\Phi^t$ is a $C^1$ diffeomorphism onto $\Omega_a$, and by Liouville's formula
$\det D\Phi^t(z)=\exp\int_0^t\operatorname{div}X(\Phi^sz)\,ds=e^{2t}$. Change of variables: $\pi=m_2(\Omega_a)=e^{2t}m_2(E_t(a))$. $\square$

### Lemma 2.2 (travel time) [proved]
$\mathbb P(\tau_0>t)=e^{-2t}$ for every $t\ge0$.

*Proof.* *Measurability.* On the open set $W_k$ of [Iva, proof of Lemma `meas`(c)], the time $\sigma_k(z,f)$ at which the gradient
curve through $z$ reaches the level $U_f(z)-k$ is continuous (implicit function theorem: $\frac{d}{d\tau}U(Z)=-|\nabla U|^2<0$, and
continuous dependence on $(z,f)$). For $f\in\mathcal P$ and $z$ in a basin, $\sigma_k\uparrow\tau_z$: $\sigma_k$ increases and is
$<\tau_z$; if $\sigma=\sup_k\sigma_k<\tau_z$ then $Z(\sigma)=\lim_kZ(\sigma_k)=a_z$ (the points at level $U(z)-k$ converge to $a_z$
[Iva, Lemma `meas`(c)]), impossible since $Z(\sigma)\notin\mathcal Z_f$. So $(z,f)\mapsto\tau_z(f)$ agrees on $\mathcal P$ with a Borel
function (set to $0$ off the basin set).

*Mass transport.* For $f\in\mathcal P$ let $\mu_f(E)=\sum_{a\in\mathcal Z_f}\int\mathbf 1_E(a,z)\mathbf 1_{E_t(a)}(z)\,dz$ ($E\subset\mathbb C^2$
Borel). It is measurable in $f$ (as in [Iva, Lemma `meas`(d)], with the extra Borel factor $\mathbf 1\{\tau_z>t\}$) and covariant:
$\mu_{T_kf}(B_1\times B_2)=\mu_f((B_1+k)\times(B_2+k))$ for $k\in\mathbb Z[i]$. With $Q=[0,1)^2$, Lemma 2.1 gives
$\mu_f(Q\times\mathbb C)=\pi e^{-2t}\#(\mathcal Z_f\cap Q)$, whose expectation is $\pi e^{-2t}\cdot\frac1\pi=e^{-2t}$ (the zero
intensity is $1/\pi$ [NSV §1], [Iva, Thm A3]). Since a.e. $z\in Q$ lies in a basin, $\mu_f(\mathbb C\times Q)=\int_Q\mathbf 1\{\tau_z>t\}dz$,
and by Tonelli and stationarity its expectation is $\mathbb P(\tau_0>t)$. [Iva, Lemma `mtp`] gives equality. $\square$

### Lemma 2.3 (Cauchy–Schwarz) [proved]
If $Z:[\tau_1,\tau_2]\to\mathbb C\setminus\mathcal Z_f$ is a piece of a gradient curve of length $\lambda$, then
$\lambda^2\le(\tau_2-\tau_1)\,\bigl(U(Z(\tau_1))-U(Z(\tau_2))\bigr)$.

*Proof.* $\lambda=\int|\nabla U(Z)|\,d\tau\le(\tau_2-\tau_1)^{1/2}(\int|\nabla U(Z)|^2d\tau)^{1/2}$ and $\frac{d}{d\tau}U(Z)=-|\nabla U(Z)|^2$. $\square$

### Definition (cone radius, depth)
For a simple zero $a$ of $f$ and $\rho>0$, say $\mathrm C(a,\rho)$ holds if for all $z\in\bar D(a,\rho)\setminus\{a\}$:
$f(z)\ne0$ and $\langle\nabla U(z),z-a\rangle\ge\frac12|\nabla U(z)|\,|z-a|>0$. Clearly $\mathrm C(a,\rho)\Rightarrow\mathrm C(a,\rho')$ for $\rho'<\rho$.
Put $\rho(a)=\max\{2^{-j}:j\ge1,\ \mathrm C(a,2^{-j})\}$ ($\max\emptyset=0$) and, if $\rho(a)>0$, $\mathrm{Dep}(a)=-\min_{|z-a|=\rho(a)}U(z)$.

### Lemma 2.4 (terminal disc) [proved]
Let $a$ be a simple zero. (i) $\rho(a)>0$. Let $\rho=\rho(a)$. (ii) A gradient curve that meets $\bar D(a,\rho)\setminus\{a\}$ at time
$\tau_1$ stays in $\bar D(a,\rho)$ afterwards, terminates at $a$, and its length after $\tau_1$ is at most $2|Z(\tau_1)-a|\le2\rho\le1$.
(iii) For each $\theta$, $r\mapsto U(a+re^{i\theta})$ is strictly increasing on $(0,\rho]$. (iv) If $z\in B(a)\setminus\{a\}$ then
$\ell_z\le\sqrt{\tau_z\,\max(0,U(z)+\mathrm{Dep}(a))}+1$.

*Proof.* (i) Write $f=(z-a)g$, $g(a)\ne0$. Then $\nabla U(z)\,\overline{(z-a)}=1+e(z)$ with
$e(z)=(\overline{g'/g}-z)\overline{(z-a)}$, so $|\nabla U||z-a|=|1+e|$ and $\langle\nabla U,z-a\rangle=\Re(1+e)$. If $|e|\le\frac14$ then
$\Re(1+e)\ge\frac34>\frac58\ge\frac12|1+e|$. For small $\rho$, $g\ne0$ on $\bar D(a,\rho)$ and $\rho\sup_{\bar D(a,\rho)}|g'/g-\bar z|\le\frac14$;
so $\mathrm C(a,2^{-j})$ holds for large $j$. (ii) On $\bar D(a,\rho)\setminus\{a\}$, $X\ne0$ and along a gradient curve
$\frac{d}{d\tau}|Z-a|=-\langle\nabla U,Z-a\rangle/|Z-a|\le-\frac12|\nabla U|=-\frac12|\dot Z|<0$. Let
$\tau^*=\sup\{\tau\ge\tau_1:Z([\tau_1,\tau])\subset\bar D(a,\rho)\}$; then $\tau^*>\tau_1$ (the derivative is $<0$ at $\tau_1$) and
$|Z-a|$ decreases on $[\tau_1,\tau^*)$; if $\tau^*<\tau_+$ then $|Z(\tau^*)-a|<\rho$ and $Z$ stays in the disc a bit longer, a
contradiction. So $Z$ stays in $\bar D(a,\rho)$; its length after $\tau_1$ is $\int|\dot Z|\le2\int(-\frac{d}{d\tau}|Z-a|)\le2|Z(\tau_1)-a|$.
If $\liminf|Z-a|>0$, $Z$ would stay in a compact subset of $\bar D(a,\rho)\setminus\{a\}$ without critical points, contradicting
[Iva, Lemma `flow`(b)]; so it terminates at $a$ [Iva, Lemma `sink`]. (iii) $\partial_rU(a+re^{i\theta})=\langle\nabla U,z-a\rangle/r>0$.
(iv) If $z\in\bar D(a,\rho)$, $\ell_z\le1$ by (ii). Otherwise let $\tau_1$ be the first time with $Z(\tau_1)\in\bar D(a,\rho)$ (it exists,
$Z\to a$), $q=Z(\tau_1)$, $|q-a|=\rho$, so $U(q)\ge-\mathrm{Dep}(a)$. By Lemma 2.3 the length of $Z[0,\tau_1]$ is
$\le\sqrt{\tau_1(U(z)-U(q))}\le\sqrt{\tau_z(U(z)+\mathrm{Dep}(a))}$, and by (ii) the rest has length $\le1$. $\square$

*Measurability.* For $g\in H$ with $g(0)=0$ put $\psi=g/z$ (continuous in $g$ on this closed subspace). For $z\ne0$,
$\nabla U_g(z)\bar z=1+e(z)$, $e=\overline{z\psi'/\psi}-|z|^2$. The set of $g$ with $\mathrm C(0,\rho)$ is the intersection of the open set
$\{\psi\ne0\text{ on }\bar D(0,\rho),\ 1+e\ne0\text{ on }\bar D(0,\rho)\}$ with the relatively closed set
$\{\Re(1+e)\ge\frac12|1+e|\text{ on }\bar D(0,\rho)\}$; hence $g\mapsto\rho_g(0)$ and $g\mapsto\mathrm{Dep}_g(0)$ are Borel on
$\{g(0)=0,\ g'(0)\ne0\}$. They depend on $g$ only through $U_g$ (phase invariant), and by covariance
$\rho_f(a)=\rho_{T_af}(0)$, $\mathrm{Dep}_f(a)=\mathrm{Dep}_{T_af}(0)$.

### Lemma 2.5 (Palm formula) [proved; standard Kac–Rice]
For every Borel $\varphi:H\to[0,\infty]$, with $Q=[0,1)^2$ and $f^{(0)}(z)=\sum_{k\ge1}\xi_kz^k/\sqrt{k!}$,
$$\mathbb E\sum_{a\in\mathcal Z_f\cap Q}\varphi(T_af)=\frac1\pi\,\mathbb E\bigl[|\xi_1|^2\varphi(f^{(0)})\bigr].$$

*Proof.* Step 1 (bounded continuous $\varphi$, pathwise). A.s. all zeros are simple and none lies on $\partial Q$. For $\varepsilon>0$ put
$$I_\varepsilon(f)=\int_Q\frac{1}{\pi\varepsilon^2}\mathbf 1\{|f(w)|e^{-|w|^2/2}<\varepsilon\}\,|f'(w)|^2e^{-|w|^2}\varphi(T_wf)\,dm(w).$$
Around each of the finitely many zeros $a_i\in Q$ take disjoint discs $D_i\subset Q^\circ$ on which $f$ is injective; off $\cup D_i$ the
indicator vanishes for small $\varepsilon$. On $D_i$ the set $S_\varepsilon=\{|f(w)|<\varepsilon e^{|w|^2/2}\}$ lies in $D(a_i,C\varepsilon)$, and by
the change of variables $y=f(w)$, $\int_{S_\varepsilon}|f'|^2dm=m_2(f(S_\varepsilon))=\pi\varepsilon^2e^{|a_i|^2}(1+o(1))$; since $w\mapsto T_wf$ is
continuous into $H$ and $\varphi$ is continuous, the contribution of $D_i$ tends to $\varphi(T_{a_i}f)$. So
$I_\varepsilon\to I:=\sum_{a\in\mathcal Z\cap Q}\varphi(T_af)$ a.s.

Step 2 (expectation). For fixed $w$ put $g=T_wf$ ($\sim f$): $f(w)e^{-|w|^2/2}=g(0)$ and $f'(w)e^{-|w|^2/2}=g'(0)+\bar wg(0)$. Hence
by Tonelli, $\mathbb EI_\varepsilon=\int_Q\frac1{\pi\varepsilon^2}\mathbb E[\mathbf 1\{|\xi_0|<\varepsilon\}|\xi_1+\bar w\xi_0|^2\varphi(\xi_0+f^{(0)})]\,dm(w)$. As
$\xi_0$ is independent of $f^{(0)}$ with density $\pi^{-1}e^{-|u|^2}$, dominated convergence ($\varphi$ bounded continuous,
$|\xi_1+\bar wu|^2\le2|\xi_1|^2+2|w|^2|u|^2$) gives $\mathbb EI_\varepsilon\to\frac1\pi\mathbb E[|\xi_1|^2\varphi(f^{(0)})]$.

Step 3 (uniform integrability). With $\varphi\equiv1$, $J_\varepsilon:=I_\varepsilon|_{\varphi\equiv1}\to\#(\mathcal Z\cap Q)$ a.s. and
$\mathbb EJ_\varepsilon\to\frac1\pi=\mathbb E\#(\mathcal Z\cap Q)$; by Scheffé's lemma $J_\varepsilon\to\#(\mathcal Z\cap Q)$ in $L^1$, so
$\{J_\varepsilon\}$ is uniformly integrable along every sequence $\varepsilon_n\to0$. Since $0\le I_\varepsilon\le\|\varphi\|_\infty J_\varepsilon$ and
$I_\varepsilon\to I$ a.s., $\mathbb EI_\varepsilon\to\mathbb EI$. This proves the formula for bounded continuous $\varphi\ge0$, hence (linearity) for
bounded continuous $\varphi$.

Step 4. $A\mapsto\mathbb E\sum_{a\in\mathcal Z\cap Q}\mathbf 1_A(T_af)$ and $A\mapsto\frac1\pi\mathbb E[|\xi_1|^2\mathbf 1_A(f^{(0)})]$ are finite Borel
measures on the metrisable space $H$ that agree on bounded continuous functions, hence are equal; monotone convergence extends the
formula to Borel $\varphi\ge0$. $\square$

### Corollary 2.6 (law of the sink) [proved]
For Borel phase-invariant $\varphi\ge0$: $\mathbb E\,\varphi(T_{a_0}f)=\mathbb E[|\xi_1|^2\varphi(f^{(0)})]$.

*Proof.* [Iva, Prop. `palm`] gives $\mathbb E\varphi(T_{a_0}f)=\pi\,\mathbb E\sum_{a\in\mathcal Z\cap Q}\varphi(T_af)$; apply Lemma 2.5. $\square$

### Lemma 2.7 (Palm tail of the depth) [proved]
For all $K\ge0$: $\mathbb P(\mathrm{Dep}(a_0)>K)\le C_1e^{-2K}$ with $C_1=14620$.

*Proof.* By Corollary 2.6 it suffices to bound $\mathbb E[|\xi_1|^2\mathbf 1\{\mathrm{Dep}(0)>K\}]$ for $g=f^{(0)}=z\psi(z)$,
$\psi(z)=\xi_1+\sum_{k\ge2}\xi_kz^{k-1}/\sqrt{k!}$. Put $s=|\xi_1|$ and $B=\sum_{k\ge2}|\xi_k|(k-1)2^{2-k}/\sqrt{k!}\ge\sup_{|z|\le1/2}|\psi'|$;
$B$ is independent of $\xi_1$. Assume $s>0$ and let $\rho_*=\min(\frac1{2\sqrt2},\frac{s}{16B})$. For $0<|z|\le\rho_*$: $|\psi(z)|\ge s-|z|B\ge
\frac s2$, so $g(z)\ne0$, and $|e(z)|\le|z|\frac{|\psi'|}{|\psi|}+|z|^2\le\frac{2\rho_*B}{s}+\rho_*^2\le\frac18+\frac18=\frac14$, so $\mathrm C(0,\rho)$
holds for $\rho\le\rho_*$ (proof of Lemma 2.4(i)). Hence $\rho(0)\ge\rho_1:=\rho_*/2$ (some dyadic radius lies in $[\rho_*/2,\rho_*]$). By
Lemma 2.4(iii), $\min_{|z|=\rho(0)}U\ge\min_{|z|=\rho_1}U\ge\log(\rho_1s/2)-\rho_1^2/2\ge\log(\rho_*s/4)-\frac1{16}$. So
$\mathrm{Dep}(0)\le\log\max(8\sqrt2/s,\,64B/s^2)+\frac1{16}$, and $\mathrm{Dep}(0)>K$ implies $s^2<X:=\max(128e^{1/8}e^{-2K},\,64e^{1/16}Be^{-K})$.
Since $|\xi_1|^2\sim\mathrm{Exp}(1)$, $\mathbb E[|\xi_1|^2\mathbf 1\{|\xi_1|^2<x\}]=\int_0^xue^{-u}du\le x^2/2$; by independence,
$\mathbb E[|\xi_1|^2\mathbf 1\{\mathrm{Dep}(0)>K\}]\le\frac12\mathbb EX^2\le\frac12(128^2e^{1/4}e^{-4K}+64^2e^{1/8}e^{-2K}\mathbb EB^2)$. By Minkowski,
$(\mathbb EB^2)^{1/2}\le\sum_{k\ge2}(k-1)2^{2-k}/\sqrt{k!}\le1.3291$, so $\mathbb EB^2\le1.7665$ and the bound is
$\le\frac12(21038+8199)e^{-2K}\le14620e^{-2K}$. $\square$

### Theorem 1 [proved]
For all $R\ge1$: $\;\mathbb P(\ell_z>R)\le C\,R\,e^{-2R}$ with $C=e^{2}(C_1+2)\le1.1\cdot10^5$.

*Proof.* Take $z=0$. On the a.s. event $\{f\in\mathcal P,\ 0\text{ in a basin}\}$, Lemma 2.4(iv) with $a=a_0$ gives
$\ell_0\le\sqrt{\tau_0\max(0,U(0)+\mathrm{Dep}(a_0))}+1$. Let $S\ge2$, $K_1=\log S$, and let $x>0$ solve $x^2+xK_1=S^2$; then
$2x=\sqrt{K_1^2+4S^2}-K_1\ge2S-K_1$, i.e. $x\ge S-\frac12\log S$. If $\ell_0>S+1$ then $U(0)+\mathrm{Dep}(a_0)>0$ and
$\tau_0(U(0)+\mathrm{Dep}(a_0))>S^2=x(x+K_1)$, so $\tau_0>x$ or $U(0)>K_1$ or $\mathrm{Dep}(a_0)>x$. By Lemma 2.2,
$\mathbb P(\tau_0>x)=e^{-2x}\le Se^{-2S}$; $\mathbb P(U(0)>K_1)=\mathbb P(|\xi_0|>S)=e^{-S^2}\le Se^{-2S}$; by Lemma 2.7,
$\mathbb P(\mathrm{Dep}(a_0)>x)\le C_1Se^{-2S}$. Hence $\mathbb P(\ell_0>S+1)\le(C_1+2)Se^{-2S}$ for $S\ge2$; with $S=R-1$ this is
$\le CRe^{-2R}$ for $R\ge3$, and for $1\le R<3$ the bound exceeds $Ce^{-6}>1$. $\square$

*Remarks.* (a) The proof uses [NSV] only through $\mathcal P$ (Thm 1.2 and, via [Iva, Prop. `global`], Thm 1.4); it does not use
Thm 1.5. (b) The exponent $2R$ is the limit of the method: a sink of depth $K$ costs only $e^{-2K}$ (a nearby second zero), and
$\mathbb P(\tau_0>t)=e^{-2t}$; Cauchy–Schwarz cannot tell a drop of $U$ concentrated near the sink from a drop spread along the curve.
(c) Window now: $2R-\log R-C\le\Lambda(R)\le CR^{8/5}$.

## 3. Reduction of the upper bound to deep sublevel sets [proved]

For $L\ge1$, $M>0$ let $\mathrm{SL}_{M,L}$ be the event that some gradient curve contains an arc of length $\ge L$ contained in
$\bar D(0,2L)\cap\{U\le-M\}$.

### Proposition 3 [proved]
$\mathbb P(\ell_0>2L)\le e^{-L^2/M}+e^{-e^{2M}}+\mathbb P^*(\mathrm{SL}_{M,L})$ ($\mathbb P^*$ = outer probability).

*Proof.* Work on $\{f\in\mathcal P,\ 0\text{ in a basin},\ \ell_0>2L\}$. Let $p=0$ if $U(0)\le-M$, else the first point of $\Gamma_0$ with
$U(p)=-M$ (it exists, $U\to-\infty$ at $a_0$). If the arc $0\to p$ has length $>L$, Lemma 2.3 gives $L^2<\tau_0(U(0)+M)$, so
$\tau_0>L^2/(2M)$ or $U(0)>M$, of probabilities $e^{-L^2/M}$ (Lemma 2.2) and $e^{-e^{2M}}$. Otherwise $|p|\le L$, the arc
$p\to a_0$ has length $>L$ and lies in $\{U\le-M\}$, and its initial sub-arc of length $L$ lies in $\bar D(0,2L)$. $\square$

### Corollary 3.1 [conditional on Lemma SL of §7]
If $\mathbb P^*(\mathrm{SL}_{M,L})\le C\exp(-cLM/(\log L)^{C})$ for $M=\sqrt L$, then $\Lambda(R)\ge cR^{3/2}/(\log R)^{C}$.

*Remarks.* (a) This is the length analogue of the NSV §8.2 decomposition (there: first point at level $-R^\delta$, then
[NSV, Thm 4.3] for the deep part). For a deep arc of *large diameter* Thm 4.3 already gives what is needed: an arc of diameter
$\ge\beta\rho$ in $\rho^4\mathbb D\cap\{U<-M\}$ costs $e^{-c\rho M^{3/2}}$ ($\log^2\rho\le M\le\rho^2$), which is $\le e^{-cLM}$ once
$\rho\ge L/\sqrt M$. So Lemma SL is only needed for *winding* deep arcs: length $L$, diameter $\le L/\sqrt M$.
(b) Without Lemma SL, Proposition 3 with $\mathbb P^*(\mathrm{SL}_{M,L})\le1$ gives nothing; Theorem 1 is the best proved bound.

## 4. Mechanisms for long gradient curves: cost accounting [heuristic]

Throughout, "cost" means $-\log$ of the probability, up to constant factors unless stated. Three ingredients, all visible in
[NSV §9] (source labels `lemma8.2`, `lemma8.3`, i.e. the lower bound in Thm 1.5):

1. **Crest with drift.** If, in a strip of width $\asymp1$ around a curve $\Sigma$, $-\nabla U$ points out of the strip on its two
   boundary curves (size $\ge1$) and has tangential component in $[v/2,2v]$, then the set of points whose gradient curves run along
   the whole strip (length $L$, time $T\asymp L/v$) has area $\ge e^{-CL/v}$ (NSV flux argument: the area beyond a cross-section is
   half the flux through it, $A(s)\asymp v\,h(s)$, $|A'(s)|\lesssim h(s)$, so $A(s)\ge A(0)e^{-Cs/v}$). By stationarity this costs
   $\asymp L/v$; it matches the Liouville law $\mathbb P(\tau>T)=e^{-2T}$.
2. **Depth.** Along the crest $U$ drops by $vL$ in total (the drift is $v$). The depth must be paid for: for a *thin* region at
   depth $M$ the cost per unit length is $\asymp M^{3/2}$ ([NSV, Thm 4.3] and `lemma8.3`: pinning $\asymp R\sqrt M$ Taylor coefficients
   at precision $e^{-M}$); for a *fat* region (width $\gg\sqrt M$) at depth $D(z)$ varying slowly, the cost is
   $\approx\frac2\pi\int D\,dm_2$. Reason: the $k$-th Taylor coefficient of $f$ governs $|z|\approx\sqrt k$, and
   $|f-g|e^{-|z|^2/2}\lesssim e^{-D}$ near $|z|=\sqrt k$ forces $|\xi_k-c_k|\lesssim e^{-D(\sqrt k)}$, of cost $2D(\sqrt k)$; summing,
   $\sum_k2D(\sqrt k)\approx\int2D(\rho)\,2\rho\,d\rho=\frac2\pi\int D\,dm_2$. A boundary layer at depth $M$ adds $\asymp(\text{length})M^{3/2}$.
3. **Structure.** Pinning the shape (precision $\eta$ relative) costs $\asymp\log(1/\eta)$ per unit area of the configuration.

**Straight crest (NSV).** Length $R$, drift $v$, depth $M=vR$ on a thin region: cost $\asymp RM^{3/2}+R/v=R^{1+3\delta/2}+R^{2-\delta}$
($v=R^{\delta-1}$), optimal at $\delta=\frac25$: $R^{8/5}$. This is sharp for the *distance* $|a_0|$ [NSV, Thm 1.5].

**Spiral crest (new).** Wind a crest of length $L$ into an Archimedean spiral with arm spacing $g$ in a disc of radius $r$,
$\pi r^2\approx gL$; the curve enters at the outer end and spirals inwards, the depth $D=vs$ growing with the arclength $s$ from the
outer end. The deep region is now *fat* (the arms fill the disc), with no deep boundary layer (the outer arm is shallow). Cost:
$$\tfrac2\pi\!\int D\,dm_2+\tfrac{2L}{v}+O(gL\log L)=\tfrac{g}{\pi}vL^2+\tfrac{2L}{v}+O(gL\log L),$$
using $\int D\,dm_2=v\int_0^r\frac{\pi(r^2-\rho^2)}{g}2\pi\rho\,d\rho=\frac{\pi^2v}{2g}r^4=\frac{v\,gL^2}{2}$. Optimum
$v=\sqrt{2\pi/(gL)}$, cost $\approx2\sqrt{2g/\pi}\,L^{3/2}$.
The arm spacing is limited below by interference: with coherent-state arms (§5) the neighbouring arm changes $U$ near a crest by
$\approx2e^{-g^2}\cos(2gx)$ (exact for straight parallel crests, a theta function), and inside the strip $|y|\le g/4$ the induced
tangential slope is $\lesssim2ge^{-g^2/2}$, which must be $\le v/2$: $g\asymp\sqrt{\log L}$. Adjacent turns differ in depth by
$2\pi\rho v\le2\pi rv\approx2\pi\sqrt2=O(1)\ll g^2$, so the deeper arm is not swamped. Net heuristic cost:
$$\Lambda(L)\lesssim L^{3/2}(\log L)^{1/4}.$$

**Why not cheaper.** Let the curve have length $2L$ and travel time $T$ (cost $2T$, Lemma 2.2). By Proposition 3, if $T<L^2/(2M)$
then (up to the negligible event $U(0)>M$) a sub-arc of length $L$ lies in $\{U\le-M\}$. If arcs of one gradient curve cannot be
packed at mutual distance $\ll1$ inside a deep sublevel set, that sub-arc forces a region of area $\gtrsim L$ at depth $\ge M$,
of cost $\gtrsim LM$ (item 2). Hence cost $\gtrsim\min_M\max(L^2/M,\,LM)=L^{3/2}$. The two unproved inputs (the packing claim
and the area×depth cost) together make up Lemma SL (§7).

### Conjecture 4.1 [heuristic]
$\Lambda(R)=-\log\mathbb P(\ell_z>R)=R^{3/2+o(1)}$; more precisely $cR^{3/2}(\log R)^{-C}\le\Lambda(R)\le CR^{3/2}(\log R)^{C}$.
In particular the length tail is much heavier than the distance tail: $\mathbb P(\ell_z>R)\gg\mathbb P(|z-a_z|>R)\approx e^{-R^{8/5}}$.
