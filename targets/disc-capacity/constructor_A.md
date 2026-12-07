STATUS (2026-12-07 21:10 UTC): constructor A, v1 (first pass, complete for this time box). Proved (unaudited): Thm A (Green capacity, ideal bound exact),
Thm B (log capacity, interior and boundary-distance form), Prop C (Möbius family: Q-unif and Q-κ false), Lemma S (one-atom
background bound). Open: Q-δ₀ / Q-log; missing lemma in §8. Numerics in §7 (evidence only).

# Constructor A — N147 (P026-Q2), mechanism: exact potential theory in the disc

Author: Curated by Paata Ivanisvili. Notation as in NOTE.md §2: $U_\mu(z)=\int\log|z-\zeta|\,d\mu$, $G(z,w)=\log|\frac{1-\bar wz}{z-w}|$,
$G[\nu](z)=\int G(z,w)\,d\nu(w)$, $P(b,e^{i\theta})=\frac{1-|b|^2}{|e^{i\theta}-b|^2}$, $d\sigma=d\theta/2\pi$ on $\mathbb T$,
$\varphi_a(z)=\frac{z-a}{1-\bar az}$, $A_t=\{z\in\mathbb D:u(z)\le-t\}$.

## 0. Facts used (with hypotheses)
* (F0) Logarithmic capacity: for compact $K$, $\log\frac1{\operatorname{cap}K}=\inf\{I(\lambda)\}$ over probability measures on $K$,
  $I(\lambda)=\iint\log\frac1{|z-w|}d\lambda d\lambda$; for Borel $F$, $\operatorname{cap}F=\sup\{\operatorname{cap}K:K\subset F\text{ compact}\}$.
  Closed disc of radius $R$: capacity $R$ (Ransford, *Potential Theory in the Complex Plane*, Cor. 5.2.2 / Thm 5.2.1).
* (F1) Capacitary potential in $\mathbb D$ (Armitage–Gardiner, *Classical Potential Theory*, 2001, §§5.3–5.5). For compact $K\subset\mathbb D$
  let $R^K_1=\inf\{s\ \text{superharmonic on}\ \mathbb D,\ s\ge0,\ s\ge1\ \text{on}\ K\}$ and $\omega_K=\widehat R^K_1$ (lower
  regularization). Then $\omega_K\le R^K_1$, $\omega_K$ is superharmonic, $0\le\omega_K\le1$, $\omega_K=1$ on $K$ outside a polar set,
  $\omega_K$ is harmonic on $\mathbb D\setminus K$, and $\omega_K=G[\mu_K]$ for a positive measure $\mu_K$ on $K$. Write
  $C(K)=\mu_K(\mathbb D)$ (Green capacity of the condenser $(K,\mathbb D)$); $K$ is polar iff $C(K)=0$.
* (F2) $V_{\mathbb D}(K):=\inf_\lambda\iint G\,d\lambda d\lambda=1/C(K)$, the infimum over probability measures on $K$ (same reference).
  For Borel $F$ put $C_*(F)=\sup_{K\subset F}C(K)$ and $\operatorname{cap}_{\mathbb D}F=e^{-1/C_*(F)}$.
* (F3) If $\nu\ge0$ is concentrated on a Borel set $F\subset\mathbb D$ and $G[\nu]\le1$ on $\mathbb D$, then $\nu(F)\le C_*(F)$.
  Proof: for compact $K'\subset F$, $\nu|_{K'}$ does not charge polar sets (bounded potential, F4), so
  $\nu(K')=\int\omega_{K'}d\nu|_{K'}=\int G[\nu|_{K'}]\,d\mu_{K'}\le\mu_{K'}(\mathbb D)=C(K')$; then use inner regularity of $\nu$.
* (F4) A positive measure with bounded Green (or logarithmic) potential has finite energy and does not charge polar sets.
* (F5) For a positive finite $\nu$ on $\mathbb D$ and $0<\rho<1$: $\int G[\nu](\rho e^{i\theta})d\sigma=\int\log\frac1{\max(\rho,|w|)}d\nu(w)$.
  (The mean of $\log|1-\bar wz|$ over $|z|=\rho$ is $0$, and the mean of $\log|z-w|$ is $\log\max(\rho,|w|)$; Tonelli.)
* (F6) Riesz decomposition (Armitage–Gardiner Thm 4.4.1): a superharmonic $s\ge0$ on $\mathbb D$ equals $G[\tau]+h$ with $\tau\ge0$ its Riesz
  measure and $h$ its greatest harmonic minorant; if $0\le s\le G[\mu]$ then $h=0$.
* (F7) Non-thinness (Ransford Thm 3.8.3): a connected set with more than one point is non-thin at each point of its closure, so for $u$
  subharmonic near $\zeta\in\mathbb T$: $u(\zeta)=\limsup_{z\to\zeta,z\in\mathbb D}u(z)$.
* (F8) Poisson integrals of harmonic functions: if $w\mapsto h(w)$ is harmonic on a neighbourhood of $\overline{\mathbb D}$ then
  $\int h(e^{i\theta})P(b,e^{i\theta})d\sigma=h(b)$. Exterior version: if $h$ is harmonic on $\{|w|>1\}\cup\{\infty\}$ and continuous up to
  $\mathbb T$ then $\int h\,P(1/\bar\zeta,\cdot)\,d\sigma=h(\zeta)$ for $|\zeta|>1$ (inversion).

## 1. Reductions [proved]
(R1) $A_\delta\supset E$ and $A_\delta$ is Borel, so any lower bound in terms of $\operatorname{cap}A_\delta$ implies the same with
$\operatorname{cap}E$ (monotonicity). (R2) $u\le0$ on $\mathbb D$ ⟹ $u\le0$ on $\overline{\mathbb D}$ by (F7); conversely $u\le0$ on
$\mathbb T$ ⟹ $u\le0$ on $\mathbb D$ (maximum principle). (R3) $u\le m\log^+|z|$ on $\mathbb C$, $m=\mu(\mathbb C)$: $u-m\log|z|$ is
subharmonic on $|z|>1$, $\le0$ on $\mathbb T$ by (R2), and tends to $-M\le0$ at $\infty$ ($M\ge\int\log^+|\zeta|d\mu\ge0$ by Jensen, since
$\int u\,d\sigma=\int\log^+|\zeta|\,d\mu-M\le0$); apply the maximum principle on $\{|z|>1\}\cup\{\infty\}$. (R4) trivial bound:
$A_{c\delta}\supset A_\delta\supset E$ gives $\operatorname{cap}A_{c\delta}\ge\operatorname{cap}E$.

## 2. Theorem A (Green capacity: the ideal bound holds exactly) [proved]
**Theorem A.** Let $u$ be subharmonic on $\mathbb D$, $u\le0$ on $\mathbb D$, $\delta>0$, $E\subset\mathbb D$ Borel with
$u\le-\delta$ on $E$. Then for every $c\in(0,1)$, $C_*(A_{c\delta})\ge C_*(E)/c$, i.e.
$$\operatorname{cap}_{\mathbb D}(A_{c\delta})\ \ge\ (\operatorname{cap}_{\mathbb D}E)^c .$$
No mass bound and no global structure of $u$ is used. Equality holds for $u=-mG(\cdot,a)=m\log|\varphi_a|$, for which
$A_t=\{|\varphi_a|\le e^{-t/m}\}$ and $\operatorname{cap}_{\mathbb D}A_t=e^{-t/m}$ (conformal invariance of $G$ and the case $a=0$:
$\omega_{\overline D(0,\rho)}=\min(1,\log\frac1{|z|}/\log\frac1\rho)$, $C=1/\log\frac1\rho$).

*Proof.* If $C_*(E)=0$ there is nothing to prove. Let $K\subset E$ be compact and non-polar, and $K\subset\overline D(0,r_0)$, $r_0<1$.

Step 1 (two constants). $s=-u/\delta$ is superharmonic, $s\ge0$ on $\mathbb D$, $s\ge1$ on $K$. By definition of $R^K_1$,
$-u/\delta\ge R^K_1\ge\omega_K$. So $u\le-\delta\,\omega_K$ on $\mathbb D$ and $T:=\{z\in\mathbb D:\omega_K(z)\ge c\}\subset A_{c\delta}$.

Step 2. $w:=\min(\omega_K,c)$ is superharmonic and $0\le w\le\omega_K=G[\mu_K]$, so $w=G[\tau]$ with $\tau$ its Riesz measure (F6).

Step 3 (where $\tau$ lives). $O_1=\{\omega_K>c\}$ is open ($\omega_K$ is l.s.c.) and $w\equiv c$ there, so $\tau(O_1)=0$.
$O_2=\{z\in\mathbb D\setminus K:\omega_K(z)<c\}$ is open ($\omega_K$ is continuous on the open set $\mathbb D\setminus K$) and $w=\omega_K$ is
harmonic there, so $\tau(O_2)=0$. The rest is $Z_1\cup Z_2$ with $Z_1=\{z\in\mathbb D\setminus K:\omega_K=c\}$ and
$Z_2=\{z\in K:\omega_K\le c\}$. $Z_2$ is polar (F1) and $\tau$ does not charge polar sets (F4; $G[\tau]\le c$). So $\tau$ is concentrated on
$Z_1\subset T$, and $G[\tau]=c$ on $Z_1$.

Step 4 (mass of $\tau$). $s_0(z)=\min\{1,\log\frac1{|z|}/\log\frac1{r_0}\}$ is superharmonic and $\ge0$ on $\mathbb D$, and $s_0=1$ on $K$, so
$\omega_K\le s_0$. Hence $\omega_K<c$ on $\{r_0^c<|z|<1\}$, so $Z_1\subset\overline D(0,r_0^c)$ and $G[\tau]=w=\omega_K=G[\mu_K]$ on that
annulus. By (F5), for $\rho\in(r_0^c,1)$: $\tau(\mathbb D)\log\frac1\rho=\mu_K(\mathbb D)\log\frac1\rho$, so $\tau(\mathbb D)=C(K)$.

Step 5. $\nu=\tau/c$ is concentrated on $T$ and $G[\nu]=w/c\le1$. By (F3), $C_*(A_{c\delta})\ge C_*(T)\ge\nu(T)=C(K)/c$. Take the
supremum over $K\subset E$. $\square$

Remark A1. With $V=1/C$ the statement reads $V_{\mathbb D}(A_{c\delta})\le c\,V_{\mathbb D}(E)$: the Green energy of the sublevel set
satisfies the exact "ideal" convexity in the level. This is the disc analogue of the logarithmic convexity that BNS (§2, after the
spreading lemma) call too good to be true for intervals and polynomials. So for the disc
the natural capacity (Green capacity relative to $\mathbb D$) makes the ideal bound true, with constant $1$ and sharp.

## 3. Theorem B (logarithmic capacity, interior / boundary-distance form) [proved]
**Theorem B.** Under the hypotheses of Theorem A, assume $E\subset\overline D(0,r)$, $r<1$, and put
$\sigma_E=\sup_{z,w\in E}|1-\bar wz|\ (\le1+r^2)$. Then
$$\operatorname{cap}A_{c\delta}\ \ge\ (1-r^{2c})\,\sigma_E^{-c}\,(\operatorname{cap}E)^c\ \ge\ 2^{-c}(1-r^{2c})(\operatorname{cap}E)^c .$$

*Proof.* Take $K\subset E$ compact non-polar and $\tau$ as in the proof of Theorem A; $\lambda:=\tau/C(K)$ is a probability measure
concentrated on $Z_1\subset T\cap\overline D(0,r_0^c)$, $r_0=\max_K|z|\le r$. Its Green energy is
$\iint G\,d\lambda d\lambda=C(K)^{-2}\int w\,d\tau=C(K)^{-2}\,c\,\tau(\mathbb D)=c/C(K)=c\,V_{\mathbb D}(K)$.
Since $|1-\bar wz|\ge1-r_0^{2c}$ on $\overline D(0,r_0^c)^2$,
$I(\lambda)=\iint G\,d\lambda d\lambda-\iint\log|1-\bar wz|\,d\lambda d\lambda\le c\,V_{\mathbb D}(K)+\log\frac1{1-r^{2c}}$.
$T$ is Borel and $\lambda$ is concentrated on it, so $\operatorname{cap}T\ge e^{-I(\lambda)}$: choose compact $K_n\subset T$ with
$\lambda(K_n)\to1$; since $\log\frac1{|z-w|}+\log2\ge0$ on $\mathbb D^2$, monotone convergence gives
$I(\lambda|_{K_n}/\lambda(K_n))\to I(\lambda)$, and $\operatorname{cap}K_n\ge e^{-I(\lambda|_{K_n}/\lambda(K_n))}$ by (F0).
Next, with $\omega$ the logarithmic equilibrium measure of $K$,
$V_{\mathbb D}(K)\le\iint G\,d\omega d\omega=\log\frac1{\operatorname{cap}K}+\iint\log|1-\bar wz|\,d\omega d\omega\le\log\frac{\sigma_E}{\operatorname{cap}K}$.
Hence $\log\frac1{\operatorname{cap}A_{c\delta}}\le\log\frac1{\operatorname{cap}T}\le c\log\frac{\sigma_E}{\operatorname{cap}K}+\log\frac1{1-r^{2c}}$;
take the supremum over $K$. $\square$

**Corollary B1 (separated boundary case).** If $E\subset\overline D(a,s)$ with $\eta:=1-|a|$ and $s\le\eta/2$, then
$\operatorname{cap}A_{c\delta}\ge\frac c2\,3^{-c}\,\eta^{1-c}(\operatorname{cap}E)^c$.
*Proof.* $r\le1-\eta/2$, so $1-r^{2c}\ge c(1-r^2)\ge c(1-r)\ge c\eta/2$ (use $1-x^c\ge c(1-x)$ on $[0,1]$). For $z,w\in\overline D(a,s)$:
$1-\bar wz=(1-|a|^2)+\bar a(a-z)+(\bar a-\bar w)z$, so $|1-\bar wz|\le2\eta+2s\le3\eta$. $\square$

Remark B2. As $r\to0$ the constant tends to $1$: near the centre the ideal bound is asymptotically exact ($u=m\log|z|$ is extremal).
The factor $\eta^{1-c}$ in B1 is sharp, even with the mass bound (Prop. C: ratio $\asymp(1-|a|^2)^{1-c}$).

## 4. Proposition C (the Möbius family) [proved]
**Lemma C0.** Let $a\in\mathbb D$, $m>0$, $q:=\frac{1+|a|}{1-|a|}$, and $\nu=f\,d\sigma$ on $\mathbb T$ with
$f(\theta)=m\,(q-P(a,e^{i\theta}))\ge0$ (as $\max P(a,\cdot)=q$). Then $\mu:=m\delta_a+\nu$ has mass $mq=m\frac{1+|a|}{1-|a|}$, and
$U_\mu=m\log|\varphi_a|$ on $\overline{\mathbb D}$.
*Proof.* For $z\in\mathbb D$, $|z-e^{i\theta}|=|1-\bar ze^{i\theta}|$ and $w\mapsto\log|1-\bar zw|$ is harmonic near $\overline{\mathbb D}$,
so by (F8) $\int\log|z-e^{i\theta}|\,d\sigma=0$ and $\int\log|z-e^{i\theta}|P(a,e^{i\theta})d\sigma=\log|1-\bar az|$. Hence
$U_\nu(z)=-m\log|1-\bar az|$ on $\mathbb D$, and on $\overline{\mathbb D}$ by continuity of $U_\nu$ ($f$ is bounded). Add $m\log|z-a|$. $\square$

So if $mq\le1$, $u:=U_\mu$ ($M=0$) is admissible and $A_t=\{|\varphi_a|\le e^{-t/m}\}$. This is the closed Euclidean disc with centre
$\frac{(1-\rho^2)a}{1-\rho^2|a|^2}$ and radius $R(\rho)=\frac{\rho(1-|a|^2)}{1-\rho^2|a|^2}$, $\rho=e^{-t/m}$. (Expand
$|z-a|^2\le\rho^2|1-\bar az|^2$; the squared radius is $\rho^2(1-|a|^2)^2/(1-\rho^2|a|^2)^2$.) Thus
$\operatorname{cap}A_t=R(e^{-t/m})$ exactly.

**Proposition C.** Take $0<m<1$, $|a|=\frac{1-m}{1+m}$ (so $\mu(\mathbb C)=1$, $1-|a|^2=\frac{4m}{(1+m)^2}$), $\delta>0$, $L=\delta/m$,
$E=A_\delta$. Then for every $\gamma\in[c,1]$
$$\frac{\operatorname{cap}A_{c\delta}}{(\operatorname{cap}E)^\gamma}\ \le\ \frac{e^{(\gamma-c)L}(4m)^{1-\gamma}}{1-e^{-2cL}},\qquad
\frac{\operatorname{cap}A_{c\delta}}{(\operatorname{cap}E)^c}\ \ge\ \Bigl(\frac{4m}{(1+m)^2}\Bigr)^{1-c}(1-e^{-2L})^{c}.$$
Consequently: (i) **Q-unif is false**: with $L=1$ ($\delta=m$) and $m\to0$ the first ratio tends to $0$ for every $\gamma<1$, while
$\operatorname{cap}E\to0$. Only the trivial exponent $1$ survives uniformly in $\delta$. (ii) **Q-κ (hence Q-ideal) is false for every
fixed $\delta>0$**: with $\gamma=c$ and $m\to0$, the ratio is $\le(4m)^{1-c}/(1-e^{-2c\delta/m})\to0$. Here
$\log\frac1{\operatorname{cap}E}\ge L$, so
$\operatorname{cap}A_{c\delta}\le(1+o(1))\,(4\delta/\log\frac1{\operatorname{cap}E})^{1-c}(\operatorname{cap}E)^c$. (iii) The family is
consistent with Q-log: by the lower bound and $\log\frac1{\operatorname{cap}E}\le L+\log\frac{(1+m)^2}{4m}$, the loss is exactly of order
$(\delta/\log\frac1{\operatorname{cap}E})^{1-c}$, which is $\gg(\operatorname{cap}E)^{\varepsilon}$.

*Proof.* $\operatorname{cap}E=e^{-L}\frac{1-|a|^2}{1-e^{-2L}|a|^2}\ge e^{-L}(1-|a|^2)$, and
$\operatorname{cap}A_{c\delta}=e^{-cL}\frac{1-|a|^2}{1-e^{-2cL}|a|^2}\le\frac{e^{-cL}(1-|a|^2)}{1-e^{-2cL}}$. Divide and use
$1-|a|^2\le4m$. For the lower bound use $1-e^{-2cL}|a|^2\le1$ and $1-e^{-2L}|a|^2\ge1-e^{-2L}$. For (ii):
$\frac{1-|a|^2}{1-e^{-2L}|a|^2}\le1$ (as $|a|^2\le1$), so $\operatorname{cap}E\le e^{-L}$. $\square$

Remark C1 (mechanism). The dip is a pure Green potential $-mG(\cdot,a)$, for which Theorem A is an equality. The loss is
entirely the conversion factor $(1-|a|^2)^{1-c}$ between Green and logarithmic capacity at distance $\eta\approx2m$ from $\mathbb T$.
The mass bound only forces $\eta\gtrsim m$, because flattening the boundary values to $0$ costs mass $2m|a|/(1-|a|)$ on $\mathbb T$.
This is the disc counterpart of the N146 family ($(2m)^{1-c}$ there).

## 5. Lemma S (background at one atom; the mass bound) [proved]
**Lemma S.** Let $0<m\le1$, $a\in\mathbb D$, $\mu'\ge0$ compactly supported with $\mu'(\mathbb C)\le1$, $M\in\mathbb R$, and
$u=m\log|z-a|+U_{\mu'}-M\le0$ on $\mathbb T$. Then
$$U_{\mu'}(a)-M\ \le\ \min\Bigl\{m\log\frac1{1-|a|^2},\ m\log\frac em\Bigr\}.$$
*Proof.* Balayage onto $\mathbb T$: for $|\zeta|<1$ let $\beta_\zeta=P(\zeta,\cdot)\,d\sigma$, for $|\zeta|>1$ let
$\beta_\zeta=P(1/\bar\zeta,\cdot)\,d\sigma$, and for $|\zeta|=1$ let $\beta_\zeta=\delta_\zeta$. By (F8):
for $|\zeta|<1$, $U_{\beta_\zeta}(z)=\log|z-\zeta|$ on $|z|\ge1$ and $U_{\beta_\zeta}(z)=\log|1-\bar\zeta z|\ge\log|z-\zeta|$ on $|z|<1$
(use $|1-\bar\zeta z|^2-|z-\zeta|^2=(1-|z|^2)(1-|\zeta|^2)$). For $|\zeta|>1$, $U_{\beta_\zeta}(z)=\log|z-\zeta|-\log|\zeta|$ on $|z|\le1$
(apply the exterior version to $w\mapsto\log|z-w|-\log|w|$). Put $\beta'=\int\beta_\zeta\,d\mu'(\zeta)$ (mass $\le1$),
$K_{out}=\int_{|\zeta|>1}\log|\zeta|\,d\mu'$, $M'=M-K_{out}$. By Tonelli (all kernels are bounded above on compacts):
$U_{\beta'}=U_{\mu'}-K_{out}$ on $\mathbb T$ and $U_{\beta'}(a)\ge U_{\mu'}(a)-K_{out}$. So
$F(\theta):=m\log|e^{i\theta}-a|+U_{\beta'}(e^{i\theta})-M'\le0$ on $\mathbb T$, and $U_{\mu'}(a)-M\le U_{\beta'}(a)-M'$.
Test measure: for $b\in\mathbb D$, integrate $F\le0$ against the probability measure $P(b,\cdot)d\sigma$. Since
$\int\log|e^{i\theta}-a|P(b,e^{i\theta})d\sigma=\log|1-\bar ba|$ and $\int U_{\beta'}P(b,\cdot)d\sigma=\int\log|e^{i\varphi}-b|\,d\beta'(\varphi)$
(Tonelli and $U_{\beta_b}=\log|\cdot-b|$ on $\mathbb T$),
$$\int\log|e^{i\varphi}-b|\,d\beta'(\varphi)\le M'-m\log|1-\bar ba| .$$
Also $U_{\beta'}(a)-\int\log|e^{i\varphi}-b|\,d\beta'=\int\log\frac{|e^{i\varphi}-a|}{|e^{i\varphi}-b|}d\beta'\le\max(0,\kappa_{a,b})$, where
$\kappa_{a,b}=\max_\varphi\log\frac{|e^{i\varphi}-a|}{|e^{i\varphi}-b|}$ and we used $\beta'(\mathbb T)\le1$. Hence
$U_{\beta'}(a)-M'\le\max(0,\kappa_{a,b})+m\log\frac1{|1-\bar ba|}$.
Take $b=s\,a/|a|$, $0\le s\le|a|$ (if $a=0$ use $b=0$; then the bound is $0$). With $x=\cos(\varphi-\arg a)$, the ratio
$\frac{1-2|a|x+|a|^2}{1-2sx+s^2}$ has $x$-derivative of the sign of $(s-|a|)(1-s|a|)\le0$, so it is maximal at $x=-1$:
$\kappa_{a,b}=\log\frac{1+|a|}{1+s}\le|a|-s$. And $|1-\bar ba|=1-s|a|$. So
$U_{\beta'}(a)-M'\le(|a|-s)+m\log\frac1{1-s|a|}$ for all $s\in[0,|a|]$.
$s=|a|$ gives the Jensen bound $m\log\frac1{1-|a|^2}\ (\le m\log\frac1m$ if $1-|a|^2\ge m)$. If $1-|a|^2<m$ take $s=(1-m)/|a|\in[0,|a|)$:
then $1-s|a|=m$ and $|a|-s=|a|-\frac{1-m}{|a|}\le1-(1-m)=m$ ($x\mapsto x-\frac{1-m}x$ is increasing). This gives $m+m\log\frac1m$. $\square$

Remark S1 (meaning). Near $a$, $u=m\log|z-a|+h$, $h=U_{\mu'}-M$. If $h\approx h(a)$ on the relevant disc, then
$A_t\approx D(a,e^{-(t+h(a))/m})$, and the ratio $\operatorname{cap}A_{c\delta}/(\operatorname{cap}A_\delta)^c\approx e^{-(1-c)h(a)/m}\ge(m/e)^{1-c}$.
So the effective local scale at an isolated atom of mass $m$ is at least $m/e$. Prop. C (scale $\approx2m$, with $\eta\approx2m$) and the
LP optimum of §7 (scale $\approx1.5m$ for every $\eta\to0$) show that this is sharp up to constants. A hand-made configuration also
reaches scale $\asymp m$: uniform density on $\mathbb T$ with a hole of mass $m$ near $a/|a|$ gives scale $\approx\pi m$ [heuristic]. Turning S1 into a theorem for one isolated atom needs a Harnack
step: $h\le m\log\frac1R$ on $D(a,R)\subset\mathbb D$ if $\mu'(D(a,R))=0$, so $H=m\log\frac1R-h\ge0$ is harmonic there. This is routine and
not written out here, so the corresponding NOTE claim C4′ is withdrawn.

## 6. Untruncated sets (side remark) [proved part / sketch part]
[proved] For any $\mu$ (mass $m$) and $t$ with $L_t=\{z\in\mathbb C:u\le-t\}$ non-polar: $\operatorname{cap}L_t\le e^{(M-t)/m}$. Proof: for compact
non-polar $K\subset L_t$ with equilibrium measure $\omega$ (Frostman: $U_\omega\ge\log\operatorname{cap}K$ on $\mathbb C$),
$-t\ge\int u\,d\omega=\int U_\omega\,d\mu-M\ge m\log\operatorname{cap}K-M$. For finitely atomic $\mu$, equality holds (openness remark), and
$\operatorname{cap}L_{c\delta}\ge(\operatorname{cap}L_\delta)^c$ follows from $M\ge0$.
[sketch, not claimed] For continuous $u$, $u+t=m\,g_{L_t}-G_{\Omega_t}[\mu|_{\Omega_t}]$ on $\Omega_t=\widehat{\mathbb C}\setminus L_t$,
whence $m\log\operatorname{cap}L_t=M-t-\int g_{L_t}d\mu$. This was checked on three examples (arc length on $\mathbb T$; two circles; disc
area measure). The untruncated ideal bound for general $\mu$ would follow from concavity of $t\mapsto\log\operatorname{cap}L_t$, which I
expect but have not proved. NOTE claim C5 is downgraded accordingly.

## 7. Numerics (evidence only) [numerical] — `code_A/lemma_S_lp.py`
Linear program: maximize $U_{\beta'}(a)-M'$ over $\beta'=\sum_kw_k\delta_{e^{i\varphi_k}}$, $w_k\ge0$, $\sum w_k\le1$, subject to
$m\log|e^{it_j}-a|+U_{\beta'}(e^{it_j})-M'\le0$ on a grid ($\approx800$ points, geometric near $t=0$), $a=1-\eta$. Constraints are imposed only
at grid points, so the output is a heuristic discretization, not a bound. Output (optimum divided by $m$):

| $m$ | $\eta=10^{-1}$ | $10^{-2}$ | $10^{-3}$ | $10^{-4}$ | $\log(1/m)$ | Lemma S: $\log(e/m)$ |
|---|---|---|---|---|---|---|
| 0.2  | 1.187 | 1.379 | 1.397 | 1.399 | 1.609 | 2.609 |
| 0.05 | 1.657 | 2.556 | 2.641 | 2.650 | 2.996 | 3.996 |
| 0.01 | 1.657 | 3.718 | 4.164 | 4.207 | 4.605 | 5.605 |

For large $\eta$ the Jensen bound $\log\frac1{1-|a|^2}=1.661$ is attained; as $\eta\to0$ the optimum saturates at $\approx\log\frac1m-0.4$.
So the optimal background is $m\log\frac1m+O(m)$, uniformly in $\eta$, and the effective local scale is $\approx1.5m$. Lemma S is sharp up
to the additive $O(m)$, and the local scale at an atom of mass $m$ is $\asymp m$. Runtime 8 s, one core.

## 8. What is open; the smallest missing lemma
Q-δ₀ (and Q-log) remain open. Summary of what is settled:
* the Green-capacity version: true, sharp, constant $1$ (Thm A);
* log capacity for $E$ in a fixed compact subdisc, and for $E$ small compared with its distance $\eta$ to $\mathbb T$: true with the
  factor $\eta^{1-c}$, which is sharp (Thm B, Cor. B1, Prop. C);
* uniformity in $\delta$ (Q-unif) and constant-factor ideal bounds (Q-κ): false (Prop. C);
* the background at one atom of mass $m$ is at most $m\log(e/m)$, so the local scale is $\gtrsim m$ (Lemma S, sharp by §7).

Why Thm B plus Lemma S is not enough [heuristic, supported by §7]. There are one-atom configurations with $\eta\ll m$ in which $E=A_\delta$ is separated
($\operatorname{diam}E\ll\eta$) but $A_{c\delta}$ is not. Take the atom $m$ at distance $\eta\in[me^{-L},m]$ with background near the Lemma S
maximum ($L=\delta/m$). Then $A_\delta\approx D(a,\asymp me^{-L})$ and $A_{c\delta}\approx D(a,\asymp me^{-cL})\cap\mathbb D$ (it reaches
$\mathbb T$). The true ratio is $\asymp m^{1-c}$ (consistent with Q-log), but the two-constants set of Theorem A is a pseudo-hyperbolic disc
of Euclidean radius $\asymp\eta^{1-c}(me^{-L})^c$, so Thm B only gives $\eta^{1-c}$. The extra information is Bernstein–Walsh-type:
the background is nearly constant on $D(a,\asymp m)$, which reaches outside $\mathbb D$. In general this has to be organized over all
scales, as in the BNS dyadic stopping time (and as in N146, where the same step is open).

**Missing Lemma (ML: scale lemma for many atoms).** There is an absolute $C$ with the following property. Let $(u,E,\delta)\in\mathcal A$,
$z_0\in A_\delta$, and $r\in(0,1)$, and put $\mu_r=\mu|_{D(z_0,r)}$, $m_r=\mu_r(\mathbb C)$, $h_r=U_{\mu-\mu_r}-M$. If $m_r\ge Cr$, then
$$\operatorname{cap}\Bigl(A_{c\delta}\cap\overline D(z_0,\tfrac{m_r}{C})\Bigr)\ \ge\ \tfrac1C\,m_r^{\,1-c}\,
\Bigl(\operatorname{cap}\bigl(A_\delta\cap\overline D(z_0,r)\bigr)\Bigr)^c .$$
Evidence for ML. (a) Prop. C and §7: for one atom ($r\to0$, $m_r=m$) the factor $m^{1-c}$ is attained, so the order cannot be improved.
(b) The analogue of the first step of the proof of Lemma S works verbatim with $m\log|z-a|$ replaced by $U_{\mu_r}$ and $b$ on the ray
of $z_0$ with $1-|b||z_0|=m_r$. For $\zeta\in D(z_0,r)$ we have $|1-\bar b\zeta|\ge m_r-r$, which gives the background bound
$h_r(z_0)\le m_r\log\frac{2e}{m_r}$ when $m_r\ge2r$ [sketch, not checked line by line]. (c) What is missing is the passage from this
background bound to a capacity bound when $\mu_r$ is spread out, i.e. a version of Theorem A localized to $D(z_0,\asymp m_r)$ that may
leave $\mathbb D$. Evidence against: none found. The natural way to fail is that sublevel sets just outside $\mathbb D$ steal capacity:
atoms on $|z|=1+\beta$ create lemniscate-like sublevel sets outside $\mathbb D$, so a localized two-constants argument in $D(0,1+\beta)$
cannot be used blindly.
Caveat: ML was formulated at the end of the first pass. Its constants and the exact localization ($D(z_0,m_r/C)$) were only checked on
one-atom configurations, and they may need adjustment. ML does not cover diffuse dips ($m_r<Cr$ at all small scales, e.g. area measure);
there, flat bottoms make $(\operatorname{cap}E)^c$ easy to beat, but no argument is written.
How ML would close Q-log: choose, by a stopping time over dyadic scales, $z_0$ and $r$ with $m_r\ge Cr$ and
$\operatorname{cap}(A_\delta\cap D(z_0,r))\ge(\operatorname{cap}A_\delta)^{1+o(1)}$. Since $\log\frac1{\operatorname{cap}A_\delta}\gtrsim\delta/m_r$ near an
isolated cluster, this gives $m_r\gtrsim\delta/\log(1/\operatorname{cap}E)$. The stopping-time step is also unproved; it is the
disc counterpart of the open step in N146.

## 9. Claim summary (tags)
* Reductions R1–R4 — [proved] (§1).
* Thm A (Green capacity, ideal bound with constant 1, sharp, no mass condition) — [proved] (§2).
* Thm B and Cor. B1 (log capacity; interior; separated boundary case with sharp $\eta^{1-c}$) — [proved] (§3).
* Prop. C (Möbius family; Q-unif false for every $\gamma<1$; Q-κ false for every fixed $\delta$; loss
  $\asymp(\delta/\log\frac1{\operatorname{cap}E})^{1-c}$) — [proved] (§4).
* Lemma S (one-atom background $\le m\log(e/m)$) — [proved] (§5); sharpness up to $O(m)$ — [numerical] (§7).
* Untruncated: $\operatorname{cap}L_t\le e^{(M-t)/m}$ — [proved]; exact formula for continuous $u$ — [sketch, not claimed] (§6).
* Q-δ₀, Q-log — open; ML (§8) — [conditional/unproved], background part (b) — [sketch].
