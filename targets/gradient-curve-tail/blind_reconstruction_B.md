# N064 — Blind reconstruction B (level 1, second pass): tentacle lemma, robust spiral, and $\Lambda(R)\le CR^{3/2}(\log R)^{1/4}$

Curated by Paata Ivanisvili

**Level 1.** Material read: `targets/ROLES.md`; `paper/gradient-curve-tail/main.tex` (setting, notation, Lemma `lem:meas`,
eq. `eq:cov`, Corollary `cor:window`); lines 1–125 of `targets/gradient-curve-tail/constructor_B.md`, i.e. §0 and §1.1–1.4
(notation, parameters, the conditions of Lemma C with their values, the statements of Theorem RS′ and Corollary 5.3′), stopping
before the heading "1.5 Differences from A's Lemma RS". Not read: §1.5 and later of `constructor_B.md`, `constructor_A.md`,
`NOTE.md`, `AUDIT.md`, any audit or other blind-reconstruction file, any code directory other than mine.
Scratch code: `code_blind_B/` (my own).

Since I may not read the written proofs, the "compare with the written proof" step of the protocol is left to the coordinator.
Below, every statement gets an independent proof. Tags: [proved] = complete proof here; [numerical] = a finite arithmetic check
done by my scripts (each such check is a finite evaluation of explicit closed-form quantities, plus a monotonicity argument
given in the text).

**Verdicts (details in §5).**

| statement | verdict |
|---|---|
| H1 (tentacle lemma) | VALID |
| H2 (averaging) | VALID |
| H3 (Theorem RS′) | VALID |
| H4 ($\Lambda(R)\le CR^{3/2}(\log R)^{1/4}$, $C=26$ for $R\ge5\cdot10^{11}$) | VALID |

Conventions: $\langle a,b\rangle=\operatorname{Re}(a\bar b)$; $X=-\nabla U$ (the flow field), $\operatorname{div}X=2$ off the zeros
($\Delta\log|f|=0$ there and $\Delta\frac{|z|^2}2=2$); $\Phi^\tau$ is the local flow of $X$ on $\mathbb C\setminus\mathcal Z_f$.
For a unit vector $t$ and $n=it$, every $u\in\mathbb C$ satisfies
$$u\bar t=\langle u,t\rangle+i\langle u,n\rangle,\qquad \bar u t=\langle u,t\rangle-i\langle u,n\rangle .\tag{0.1}$$

---

## 1. H1 — the tentacle lemma

**Setting.** $p:[s_a,s_b]\to\mathbb C$ is $C^2$ with $|p'|=1$, $t=p'$, $n=it$, $t'=\kappa n$, $|\kappa|\le\kappa_0$, $s_b\ge s_a+1$;
$0<W\le1/(2\kappa_0)$; $\Psi(s,y)=p(s)+yn(s)$ is injective on $Q=[s_a,s_b]\times[-W,W]$; $S=\Psi(Q)$; $J(s)=\Psi(\{s\}\times[-W,W])$;
$f\ne0$ on $S$; (i′) $\langle X(\Psi(s,\pm W)),\pm n(s)\rangle>0$; (ii′) $v/2\le\langle X(\Psi(s,y)),t(s)\rangle\le2v$ on $Q$.
$\mathcal T$ = set of $z\in S$ whose forward curve stays in $S$ until it meets $J(s_b)$. Put $S_a=\Psi([s_a,s_a+1]\times[-W,W])$.

**Claim.** $m_2(\mathcal T\cap S_a)\ge\frac W4e^{-6(s_b-s_a)/v}$, and $\ell_z\ge\frac12(s_b-s_a-1)$ for every $z\in\mathcal T\cap S_a$ lying in a basin.

### 1.1 Coordinates
$n'=i t'=i\kappa n=-\kappa t$, so $\partial_s\Psi=(1-\kappa y)t$, $\partial_y\Psi=n$, and $\det D\Psi=1-\kappa y\in[\frac12,\frac32]$ for
$|y|\le W\le\frac1{2\kappa_0}$. Extend $p$ to a $C^2$ map on an open interval containing $[s_a,s_b]$ (e.g. by second-order Taylor
polynomials at the end points) and $\Psi$ by the same formula; then $D\Psi$ is invertible at every point of $Q$, hence on an open
set $N_0\supset Q$. Since $\Psi$ is injective on the compact set $Q$ and a local homeomorphism near $Q$, it is injective on some open
$N\supset Q$ (if $\Psi(q_k)=\Psi(q_k')$ with $q_k\ne q'_k$, $\operatorname{dist}(q_k,Q),\operatorname{dist}(q'_k,Q)\to0$, a subsequence has
$q_k\to q$, $q'_k\to q'$, $\Psi(q)=\Psi(q')$, so $q=q'$, contradicting local injectivity at $q$). So $\Psi:N\to\Psi(N)$ is a $C^1$
diffeomorphism onto an open set, and $\Psi(N\setminus Q)\cap S=\varnothing$.

Since $f\ne0$ on the compact set $S$, $X$ is real-analytic on a neighbourhood of $S$. If a $C^1$ curve $Z(\tau)=\Psi(s(\tau),y(\tau))$
solves $\dot Z=\pm X(Z)$ and $(s,y)\in Q$ at time $\tau$, then, since $t\perp n$,
$$\dot s=\pm\frac{\langle X,t(s)\rangle}{1-\kappa(s)y},\qquad\dot y=\pm\langle X,n(s)\rangle,\qquad |\dot Z|\ge(1-\kappa y)|\dot s|\ge\tfrac12|\dot s|.\tag{1.1}$$
By (ii′), in forward time $\dot s\in[\frac{v/2}{3/2},\frac{2v}{1/2}]=[\frac v3,4v]$, in backward time $\dot s\in[-4v,-\frac v3]$.

### 1.2 Backward curves cross the strip
**Lemma 1.1.** Let $w\in S$ and $Z(\tau)=\Phi^{-\tau}(w)$ (backward curve). There is $T(w)\le3(s_b-s_a)/v$ such that $Z$ is defined
on $[0,T(w)]$, $Z([0,T(w)])\subset S$, $s(Z(T(w)))=s_a$, and $s(Z(\tau))$ is strictly decreasing on $[0,T(w)]$.

*Proof.* Let $A=\{\tau\ge0:\ Z\text{ is defined on }[0,\tau]\text{ and }Z([0,\tau])\subset S\}$, an interval containing $0$, closed in the
domain because $S$ is closed. While $Z\in S$, $s$ decreases at rate $\ge v/3$, so $A\subset[0,3(s_b-s_a)/v]$. If $Z$ stayed in $S$ on its
whole maximal interval, that interval would be infinite (a solution confined to a compact subset of the domain of a smooth field is
global), which is impossible; so $A=[0,T]$ with $T$ strictly inside the maximal interval, and there are $\tau_k\downarrow T$ with
$Z(\tau_k)\notin S$. Near $\tau=T$, $(s,y)=\Psi^{-1}(Z)$ is $C^1$ (chart $N$), $(s(T),y(T))\in Q$, and $(s(\tau_k),y(\tau_k))\notin Q$.
Suppose $s(T)>s_a$. Then $\dot s(T)<0$ gives $s(\tau)\in(s_a,s_b)$ for $\tau\in(T,T+\delta)$. If $|y(T)|<W$, also $|y(\tau)|<W$ there. If
$y(T)=W$, then $\dot y(T)=-\langle X(\Psi(s(T),W)),n(s(T))\rangle<0$ by (i′), so $y(\tau)<W$ for $\tau\in(T,T+\delta)$, and $y(\tau)>-W$ by
continuity; the case $y(T)=-W$ is symmetric ($\dot y(T)=\langle X,-n\rangle>0$). In all cases $(s,y)\in Q$ on $(T,T+\delta)$,
contradicting the choice of $\tau_k$. Hence $s(T)=s_a$. $\square$ [proved]

### 1.3 The flux parametrisation
For $\eta\in[-W,W]$ (in §1 only, $\eta$ is a coordinate on $J(s_b)$, unrelated to $\eta=L^{-2}$ of §3) let $w_\eta=\Psi(s_b,\eta)\in J(s_b)$,
$T(\eta)=T(w_\eta)$, and
$$D=\{(\eta,\tau):\ \eta\in[-W,W],\ 0\le\tau\le T(\eta)\},\qquad G(\eta,\tau)=\Phi^{-\tau}(w_\eta).$$
* $D$ is compact: $\tau\le3(s_b-s_a)/v$, and $D$ is closed: if $(\eta_k,\tau_k)\in D\to(\eta,\tau)$ and $\tau>T(\eta)$, pick
  $\tau'\in(T(\eta),\tau)$ with $\Phi^{-\tau'}(w_\eta)=\Psi(s',y')$, $s'<s_a$ (it lies in the chart $N$ just after time $T(\eta)$, with
  $\dot s<0$), hence $\notin S$; by continuity of the flow, $\Phi^{-\tau'}(w_{\eta_k})\notin S$ for large $k$, while $\tau'<\tau_k$,
  contradicting $(\eta_k,\tau_k)\in D$.
* $G(D)=\mathcal T$. If $(\eta,\tau)\in D$, the forward curve of $z=G(\eta,\tau)$ is $\sigma\mapsto G(\eta,\tau-\sigma)\in S$, and it meets
  $J(s_b)$ at $\sigma=\tau$ and not before ($s$ is strictly increasing along it); so $z\in\mathcal T$. Conversely if $z\in\mathcal T$ meets
  $J(s_b)$ at $w_\eta$ at time $\tau$, then $\Phi^{-\sigma}(w_\eta)=\Phi^{\tau-\sigma}(z)\in S$ for $\sigma\in[0,\tau]$, so $\tau\le T(\eta)$ and $z=G(\eta,\tau)$.
* $G$ is injective on $D$: if $G(\eta,\tau)=G(\eta',\tau')$ with $\tau\le\tau'$, then $w_{\eta'}=\Phi^{\tau'-\tau}(w_\eta)$, i.e. the backward
  curve of $w_{\eta'}$ (which stays in $S$ up to time $\tau'$) passes through $w_\eta$ at time $\tau'-\tau$; both points have $s=s_b$ and
  $s$ is strictly decreasing along it, so $\tau=\tau'$ and $\eta=\eta'$.
* $G$ is $C^1$ on an open set containing $D$ (smooth dependence of the flow; $\eta\mapsto w_\eta$ is affine), with
  $\partial_\tau G=-X(G)=-D\Phi^{-\tau}(w_\eta)X(w_\eta)$ and $\partial_\eta G=D\Phi^{-\tau}(w_\eta)\,n(s_b)$. By Liouville's formula
  $\det D\Phi^{-\tau}(w_\eta)=\exp(-\int_0^\tau\operatorname{div}X)=e^{-2\tau}$ (the curve stays in $S$, where $f\ne0$). Hence
  $$|\det DG(\eta,\tau)|=e^{-2\tau}\,|\det(n(s_b),X(w_\eta))|=e^{-2\tau}\langle X(w_\eta),t(s_b)\rangle\ \ge\ \tfrac v2e^{-2\tau}.$$

### 1.4 The area bound
For $(\eta,\tau)\in D$ let $s(\eta,\tau)$ be the $s$-coordinate of $G(\eta,\tau)$; it decreases strictly from $s_b$ to $s_a$ on $[0,T(\eta)]$
at speed in $[v/3,4v]$. So $\{\tau:\ G(\eta,\tau)\in S_a\}=[\tau_1(\eta),T(\eta)]$ with $s(\eta,\tau_1)=s_a+1$, of length
$\ge\frac1{4v}$, and $T(\eta)\le3(s_b-s_a)/v$. The set $D_a=\{(\eta,\tau)\in D:\ G(\eta,\tau)\in S_a\}$ is closed. By the area formula for the
injective $C^1$ map $G$,
$$m_2(\mathcal T\cap S_a)=\int_{D_a}|\det DG|\ \ge\ \int_{-W}^W\frac v2\int_{\tau_1(\eta)}^{T(\eta)}e^{-2\tau}d\tau\,d\eta
\ \ge\ 2W\cdot\frac v2\cdot\frac1{4v}e^{-6(s_b-s_a)/v}=\frac W4e^{-6(s_b-s_a)/v}.$$

### 1.5 The length bound
Let $z=G(\eta,\tau)\in\mathcal T\cap S_a$ lie in a basin. Its forward curve on $[0,\tau]$ stays in $S$ (where $f\ne0$), so $\tau<\tau_z$, and
by (1.1) its length on $[0,\tau]$ is $\ge\frac12\int_0^\tau\dot s=\frac12(s_b-s(z))\ge\frac12(s_b-s_a-1)$. Hence
$\ell_z=\int_0^{\tau_z}|X(\Phi^\sigma z)|d\sigma\ge\frac12(s_b-s_a-1)$. $\square$

**Verdict H1: VALID** (the constant $\frac W4e^{-6(s_b-s_a)/v}$ is reproduced exactly: $2W$ from the width of $J(s_b)$, $v/2$ from the
flux through $J(s_b)$, $1/(4v)$ from the residence time in $S_a$, $e^{-2T}$ with $T\le3(s_b-s_a)/v$ from $\operatorname{div}X=2$).

---

## 2. H2 — from one configuration to the probability

**Claim.** If $E$ is Borel and every $f\in E$ satisfies the hypotheses of H1 with the same $p,W,v,s_a,s_b$ and $S\subset D(0,r)$, then
$\mathbb P(\ell_0\ge\lambda)\ge\mathbb P(E)\frac W{4\pi r^2}e^{-6(s_b-s_a)/v}$, $\lambda=\frac12(s_b-s_a-1)$.

*Proof.* By `lem:meas`(b) of the paper there are a Borel set $\mathfrak B\subset\mathbb C\times H$ and a Borel $\hat\ell$ with
$\{z:(z,f)\in\mathfrak B\}=\mathcal B_f$ and $\hat\ell(z,f)=\ell_z(f)$ on $\mathcal B_f$ for $f\in\mathcal P$. Put
$F(z,f)=\mathbf 1_{\mathfrak B}(z,f)\mathbf 1\{\hat\ell(z,f)\ge\lambda\}$, Borel. For each fixed $z$, a.s. $f\in\mathcal P$ and $z\in\mathcal B_f$, so
$\mathbb EF(z,f)=\mathbb P(\ell_z\ge\lambda)=\mathbb P(\ell_0\ge\lambda)$ by `eq:cov`. By Tonelli,
$$\mathbb P(\ell_0\ge\lambda)=\frac1{\pi r^2}\,\mathbb E\int_{D(0,r)}F(z,f)\,dz\ \ge\ \frac1{\pi r^2}\,\mathbb E\big[\mathbf 1_{E\cap\mathcal P_0}(f)\,m_2(\mathcal T_f\cap S_a\cap\mathcal B_f)\big],$$
where $\mathcal P_0\subset\mathcal P$ is Borel of full measure: for $f\in E\cap\mathcal P_0$ every $z\in\mathcal T_f\cap S_a\cap\mathcal B_f$ lies in
$S\subset D(0,r)$ and has $\ell_z\ge\lambda$ by H1, so $F(z,f)=1$ there. By (P2), $m_2(\mathbb C\setminus\mathcal B_f)=0$, hence
$m_2(\mathcal T_f\cap S_a\cap\mathcal B_f)=m_2(\mathcal T_f\cap S_a)\ge\frac W4e^{-6(s_b-s_a)/v}$ by H1 (the set $\mathcal T_f=G(D)$ is compact,
so measurable). With $\mathbb P(E\cap\mathcal P_0)=\mathbb P(E)$ the claim follows. $\square$ [proved]

**Verdict H2: VALID.**

---

## 3. H3 — Theorem RS′ (robust spiral)

Throughout $L\ge L_0=10^{12}$ and the parameters are those of §1.2 of `constructor_B.md`:
$g=2\sqrt{\log L}$, $b=g/2\pi$, $\rho_{\rm in}=L^{1/4}$, $\rho_{\rm out}=\sqrt{gL/\pi}$, $v=(gL)^{-1/2}$, $\sigma_c=2g$, $W=\frac12$, $\eta=L^{-2}$,
$a=3\sqrt{\log L}$; spiral $P(\theta)=b\theta e^{i\theta}$, $\theta\in[\theta_{\rm in},\theta_{\rm out}]=[\rho_{\rm in}/b,\rho_{\rm out}/b]$, traversed
inwards; $s$ = arclength from the outer end; $s_a=2g$, $s_b=L_{\rm arm}-2g$; $\psi'=\operatorname{Im}(\bar pp')$;
$w(s)=e^{-vs+i\psi(s)}$; $g_*=\int_0^{L_{\rm arm}}w(s)k_{p(s)}ds$; $c_k=\langle g_*,e_k\rangle$; $D(\rho)=\frac{v\pi}g(\rho_{\rm out}^2-\rho^2)$,
$\varepsilon_k=\eta e^{-D(\sqrt k)}$, $K_0=\lfloor(\rho_{\rm out}+a)^2\rfloor$, $E$ as in (1.2) there; $\bar\kappa=(1+\theta_{\rm in}^{-2})/\rho_{\rm in}$,
$\bar\kappa'=b(1+4\theta_{\rm in}^{-2})/\rho_{\rm in}^3$. Write $r(s)=|p(s)|=b\theta(s)$, $F:=g_*$, $k^\flat_q(z)=k_q(z)e^{-|z|^2/2}$, and recall
$$k^\flat_q(z)=e^{-|z-q|^2/2+i\operatorname{Im}(z\bar q)},\qquad F^\flat(z)=\int_0^{L_{\rm arm}}w\,k^\flat_{p(s)}(z)\,ds,\qquad
F^\sharp(z)=\int_0^{L_{\rm arm}}w\,(\overline{p(s)}-\bar z)\,k^\flat_{p(s)}(z)\,ds,\qquad\overline{\nabla U_F}=F^\sharp/F^\flat .$$
(Pointwise evaluation and differentiation commute with the Fock-space integral, the integrand being smooth on a compact interval.)
Numbers quoted "at $L_0$" are from `code_blind_B/constants_B.txt`; §3.8 explains why each condition, once checked at $L_0$, holds
for all $L\ge L_0$. [numerical items are marked]

### 3.1 Facts about the spiral

**(S1) Arclength.** $P'(\theta)=be^{i\theta}(1+i\theta)$, $|P'|=b\sqrt{1+\theta^2}$. From
$u^2+\frac12-\frac1{8u^2}\le u\sqrt{1+u^2}\le u^2+\frac12$ and $\log2u\le\operatorname{asinh}u\le\log2u+\frac1{4u^2}$,
$\mathsf F(u)=\frac b2(u^2+\log2u+\frac12)+e(u)$ with $-\frac b{16u^2}\le e(u)\le\frac b{8u^2}$. As $\frac b2\theta^2=\frac\pi g r^2$:
$$s_0=\tfrac\pi g(\rho_{\rm out}^2-r_0^2)+\tfrac b2\log\tfrac{\rho_{\rm out}}{r_0}+O^*\Big(\tfrac{3b}{16\theta_{\rm in}^2}\Big),\qquad
D(r_0)-\tfrac{3vb}{16\theta_{\rm in}^2}\le vs_0\le D(r_0)+\varepsilon_1+\tfrac{3vb}{16\theta_{\rm in}^2},\tag{3.1}$$
($r_0=r(s_0)$, $\varepsilon_1=\frac{vg}{4\pi}\log\frac{\rho_{\rm out}}{\rho_{\rm in}}$, $O^*(x)$ = a quantity of modulus $\le x$), and, since
$\frac\pi g\rho_{\rm out}^2=L$, $\frac\pi g\rho_{\rm in}^2=\pi\sqrt L/g$ and $\pi\sqrt L/g\ge\frac b2\log\frac{\rho_{\rm out}}{\rho_{\rm in}}+1$:
$$L-\pi\sqrt L/g-1\ \le\ L_{\rm arm}\ \le\ L .\tag{3.2}$$
If $\theta\ge\theta'$ (i.e. $s\le s'$): $(\theta-\theta')\,b\theta'\le s'-s\le(\theta-\theta')(b\theta+b)$. $\quad(3.3)$

**(S2) Curvature.** Inwards the spiral turns clockwise: $\kappa=-\frac{2+\theta^2}{b(1+\theta^2)^{3/2}}<0$. With $x=\theta^{-2}$,
$1-\frac x2\le(1+2x)(1+x)^{-3/2}\le1+\frac x2$, so $|\kappa|\le(1+\frac{\theta^{-2}}2)/r\le\bar\kappa$, and $R_0:=1/|\kappa(s_0)|\ge1/\bar\kappa\ge999$.
Also $|\frac{d\kappa}{ds}|=\frac{\theta(4+\theta^2)}{b^2(1+\theta^2)^3}\le\frac{b(1+4\theta^{-2})}{r^3}\le\bar\kappa'$ on all of $[0,L_{\rm arm}]$.
Let $\varphi$ be a continuous tangent angle: $t=e^{i\varphi}$, $\varphi'=\kappa$.

**(S3) Near geometry.** Let $s_0,s\in[0,L_{\rm arm}]$, $\sigma=s-s_0$, $\bar\kappa|\sigma|\le\pi$, $t_0=t(s_0)$, $n_0=n(s_0)$.
(a) $|p(s)-p(s_0)|\ge\frac2{\bar\kappa}\sin\frac{\bar\kappa|\sigma|}2\ge|\sigma|(1-\frac{\bar\kappa^2\sigma^2}{24})$ (project on $t$ at the midpoint
$m$: $\int\cos(\varphi(u)-\varphi(m))du\ge\int_{-|\sigma|/2}^{|\sigma|/2}\cos(\bar\kappa w)dw$); hence $|p(s)-p(s_0)|^2\ge\sigma^2(1-\frac{\bar\kappa^2\sigma^2}{12})$.
(b) $\langle t(u),n(w)\rangle=\sin(\varphi(u)-\varphi(w))$ and $|\varphi(u)-\varphi(w)|\le\bar\kappa|u-w|$ give
$|\langle p(s)-p(s_0),n_0\rangle|\le\frac{\bar\kappa\sigma^2}2$, $|\langle p(s)-p(s_0),n(s)\rangle|\le\frac{\bar\kappa\sigma^2}2$, $1-\frac{\bar\kappa^2\sigma^2}2\le\langle n_0,n(s)\rangle\le1$.
Hence, for $z=p(s_0)+yn_0$, $|y|\le\frac12$, $|\sigma|\le\sigma_c$ (note $\bar\kappa\sigma_c=0.021$ at $L_0$):
$$\big||z-p(s)|^2-\sigma^2-y^2\big|\le\sigma^2\big(\tfrac{\bar\kappa^2\sigma^2}{12}+\bar\kappa|y|\big)\le\varepsilon_a\sigma^2,\quad
\varepsilon_a:=\tfrac{\bar\kappa^2\sigma_c^2}{12}+\tfrac{\bar\kappa}2,\quad\text{so}\quad|z-p(s)|^2\ge\beta\sigma^2+y^2,\ \beta:=1-\varepsilon_a .\tag{3.4}$$

**(S4) Far geometry.** *Lemma 3.1.* Let $s_0,s\in[0,L_{\rm arm}]$, $\theta_0=\theta(s_0)$, $\alpha=\theta(s)-\theta_0$, and write $\alpha=2\pi m+\alpha'$,
$m\in\mathbb Z$, $\alpha'\in(-\pi,\pi]$. Put $\lambda_A=\rho_{\rm in}/(\rho_{\rm in}+b(1+\frac\pi2))$, $c_A=\frac{2\sqrt2}\pi\lambda_A$,
$c_B=(1+\frac{\pi^2b^2}{8\rho_{\rm in}^2})^{-1/2}$, $\omega=(1+b/\rho_{\rm out})/\sqrt\pi$. Then
* (F1) if $m=0$, $|\alpha|\le\frac\pi2$: $|p(s)-p(s_0)|\ge c_A|s-s_0|$;
* (F2) if $|\alpha'|>\frac\pi2$: $|p(s)-p(s_0)|^2\ge2\rho_{\rm in}^2+b^2\alpha^2$;
* (F3) if $m\ne0$, $|\alpha'|\le\frac\pi2$: $|p(s)-p(s_0)|\ge c_Bg|m|$;
* (weights) $v(s_0-s)\le\omega\alpha$ if $\alpha>0$, $v(s_0-s)<0$ if $\alpha<0$; and $|ds|\le(\rho_{\rm out}+b)|d\theta|$.

*Proof.* $|p(s)-p(s_0)|^2=b^2\alpha^2+4rr_0\sin^2\frac{\alpha'}2$ ($r=r(s)$). For $|x|\le\frac\pi4$, $\sin^2x\ge\frac8{\pi^2}x^2$.
(F1): $4rr_0\sin^2\frac\alpha2\ge\frac8{\pi^2}rr_0\alpha^2$ and, by (3.3), $|\alpha|\ge|s-s_0|/(\max(r,r_0)+b)$ with $|r-r_0|=b|\alpha|\le\frac{b\pi}2$,
so $\sqrt{rr_0}/(\max(r,r_0)+b)\ge\lambda_A$. (F2): $\sin^2\frac{\alpha'}2\ge\frac12$ and $rr_0\ge\rho_{\rm in}^2$. (F3): with $x=|\alpha'|$,
$b^2\alpha^2+4rr_0\sin^2\frac{\alpha'}2\ge b^2(2\pi|m|-x)^2+Kx^2\ge\frac{b^2K}{b^2+K}(2\pi m)^2=c_B^2g^2m^2$, $K=\frac8{\pi^2}\rho_{\rm in}^2$.
Weights: by (3.3), for $\alpha>0$, $s_0-s\le\alpha(r+b)\le\alpha(\rho_{\rm out}+b)$, and $v\rho_{\rm out}=\pi^{-1/2}$. $\square$ [proved]

At $L_0$: $c_A=0.8965$, $c_B=0.999998$, $\omega=0.5642$.

**Far-field integrals.** Fix $s_0\in[0,L_{\rm arm}]$, $|y|\le\frac12$, $z=p(s_0)+yn_0$, and let "far" be $\{s\in[0,L_{\rm arm}]:|s-s_0|>\sigma_c\}$.
Points with $|\alpha|>\frac\pi2$ satisfy $|s-s_0|\ge\frac\pi2\rho_{\rm in}>\sigma_c$ by (3.3), so far $=$ (F1 with $|s-s_0|>\sigma_c$) $\cup$ (F2) $\cup$
(F3). With $h_j(d)=(1+d)^je^{-d^2/2}$ (decreasing for $d\ge1$), $|z-p(s)|\ge|p(s)-p(s_0)|-\frac12$, and for $D\ge\sqrt2\rho_{\rm in}$,
$h_j(D-\frac12)\le e^{-0.49D^2}$ ($j\le2$), Lemma 3.1 gives, for $j=0,1$,
$$\mathrm{Far}_j:=\sup_{s_0,y}\ e^{vs_0}\!\int_{\rm far}e^{-vs}h_j(|z-p(s)|)\,ds\ \le\ I_1+I_2+I_3,\tag{3.5}$$
$I_1=\int_{|\sigma|>\sigma_c}e^{v|\sigma|}h_j(c_A|\sigma|-\frac12)d\sigma$, $I_2=(\rho_{\rm out}+b)e^{-0.98\rho_{\rm in}^2}\int_{\mathbb R}e^{\omega|\alpha|-0.49b^2\alpha^2}d\alpha$,
$I_3=\pi(\rho_{\rm out}+b)\sum_{m\ge1}(e^{\omega(2\pi m+\pi/2)}+1)h_j(c_Bgm-\frac12)$ (for fixed $m$ the set $|\alpha'|\le\frac\pi2$ has
$s$-length $\le\pi(\rho_{\rm out}+b)$; the weight is $\le e^{\omega(2\pi m+\pi/2)}$ for $m\ge1$ and $\le1$ for $m\le-1$). All three bounds stay
valid without the weight $e^{v(s_0-s)}$ (they use weight bounds $\ge1$). The same case analysis gives the pointwise bound, for
$|s-s_0|\ge\sigma_c$:
$$e^{v(s_0-s)}e^{-|z-p(s)|^2/2}\le P_B:=\max\Big(e^{v\sigma_c-\beta\sigma_c^2/2},\,e^{v\sigma_c-(c_A\sigma_c-\frac12)^2/2},\,
e^{-0.98\rho_{\rm in}^2+\frac{\omega^2}{1.96b^2}},\,\max_{m\ge1}e^{\omega(2\pi m+\frac\pi2)-\frac12(c_Bgm-\frac12)^2}\Big)\tag{3.6}$$
(the F1 exponent decreases in $|\sigma|\ge\sigma_c$; $|\sigma|=\sigma_c$ is covered by (3.4)). At $L_0$ [numerical]:
$\mathrm{Far}_0\le8.3\cdot10^{-14}$, $\mathrm{Far}_1\le9.2\cdot10^{-13}$ (dominated by the adjacent arm, $I_3$), $P_B\le1.5\cdot10^{-20}$.

### 3.2 Item 1 (geometry of the strip) [proved]
* $p$ is the arclength reparametrisation of a regular real-analytic curve, so $C^\infty$ with $|p'|=1$; $|\kappa|\le\bar\kappa=\kappa_0$, and
  $\bar\kappa=1.000\cdot10^{-3}\le0.002$ at $L_0$ ($\bar\kappa\le1.01L^{-1/4}$ decreases), so $W=\frac12\le\frac1{2\kappa_0}$.
* $\Psi$ is injective on $Q$ (even on $[0,L_{\rm arm}]\times[-\frac12,\frac12]$). If $\Psi(s,y)=\Psi(s',y')=z$ then $|p(s)-p(s')|\le1$. In polar
  form $b|\alpha|\le1$, so $|\alpha|\le2\pi/g<0.6$ and $\frac8{\pi^2}rr'\alpha^2\le1$, i.e. $|\alpha|\le\pi/(2\sqrt2\sqrt{rr'})$; with
  $|r-r'|\le1$ and (3.3), $|s-s'|\le\frac\pi{2\sqrt2}(1+\frac{1+b}{\rho_{\rm in}})\le1.114$. Let $h(\sigma)=\langle z-p(\sigma),t(\sigma)\rangle$; then
  $h(s)=h(s')=0$ and $h'(\sigma)=-1+\kappa\langle z-p(\sigma),n(\sigma)\rangle\le-1+\bar\kappa(\frac12+1.114)<0$ between $s$ and $s'$
  ($|z-p(\sigma)|\le|z-p(s)|+|\sigma-s|$). So $s=s'$, then $y=y'$.
* $s_b-s_a=L_{\rm arm}-4g\ge L-\pi\sqrt L/g-1-4g\ge1$ by (3.2).
* $|\Psi(s,y)|\le r(s)+\frac12<\rho_{\rm out}+\frac12$ because $r(s)<\rho_{\rm out}$ for $s\ge s_a>0$.

### 3.3 An exact identity for the model function
**Lemma 3.2 (exact drift identity).** For every $z\in\mathbb C$,
$$\int_0^{L_{\rm arm}}w(s)\,k^\flat_{p(s)}(z)\,\big[(z-p(s))\overline{p'(s)}-v\big]\,ds=B^\flat(z):=\Big[w(s)k^\flat_{p(s)}(z)\Big]_{s=0}^{s=L_{\rm arm}} .$$
*Proof.* $\frac d{ds}\big(z\bar p-\frac12|p|^2\big)=z\bar p'-\operatorname{Re}(\bar pp')$ and $\frac d{ds}(-vs+i\psi)=-v+i\operatorname{Im}(\bar pp')$; the sum is
$-v+z\bar p'-\overline{\bar pp'}=-v+(z-p)\bar p'$. Integrate $\frac d{ds}(wk^\flat_p)$. $\square$

Fix $s_0\in[s_a,s_b]$, $|y|\le\frac12$, $z=p(s_0)+yn_0$, and let $c=p(s_0)-R_0n_0$ be the centre of curvature ($\kappa(s_0)=-1/R_0<0$, so
$c=p(s_0)+n_0/\kappa(s_0)$). Then $z-c=(R_0+y)n_0$. Define
$$\varepsilon(s)=(z-p)\bar p'-\tfrac i{R_0}\big((z-c)\overline{(p-c)}-R_0^2\big).$$
Using $\int wk^\flat_p\overline{(p-c)}=F^\sharp+\overline{(z-c)}F^\flat$, Lemma 3.2 becomes the **master identity**
$$\tfrac i{R_0}\Big[(z-c)F^\sharp(z)+(|z-c|^2-R_0^2)F^\flat(z)\Big]=vF^\flat(z)+B^\flat(z)-\int_0^{L_{\rm arm}}wk^\flat_p\,\varepsilon\,ds .\tag{3.7}$$
Put $\Xi=\big(B^\flat-\int wk^\flat_p\varepsilon\big)/F^\flat$ (once $F^\flat(z)\ne0$ is known). Dividing (3.7) by $F^\flat$, writing
$\zeta=(z-c)\overline{\nabla U_F}=(R_0+y)n_0\overline{\nabla U_F}$ and using $\operatorname{Im}(n_0\bar u)=\langle t_0,u\rangle$, $\operatorname{Re}(n_0\bar u)=\langle n_0,u\rangle$
(by (0.1)), the imaginary and real parts of $\zeta+|z-c|^2-R_0^2=-iR_0(v+\Xi)$ give **exactly**
$$\langle-\nabla U_F(z),t_0\rangle=\frac{R_0}{R_0+y}\,(v+\operatorname{Re}\Xi),\qquad
\langle-\nabla U_F(z),n_0\rangle=\frac{y(2R_0+y)}{R_0+y}-\frac{R_0}{R_0+y}\operatorname{Im}\Xi .\tag{3.8}$$
So the tangential drift is $v$ up to the factor $R_0/(R_0+y)\in[1-\frac1{2R_0+1},1+\frac1{2R_0-1}]\subset[0.9994,1.0006]$ and the error $\Xi$;
the curvature itself (of order $L^{-1/4}\gg v$) does not enter, only its *variation*, through $\varepsilon$. For a circle centred at $c$
(constant curvature), $\varepsilon\equiv0$: this is the rotation invariance of the Fock space around $c$.

**Bounds for $\varepsilon$.** *Everywhere:* since $(z-c)\overline{(p-c)}=|z-c|^2-(z-c)\overline{(z-p)}$ and $|z-c|^2-R_0^2=2R_0y+y^2$,
$$|\varepsilon(s)|\le\big(2+\tfrac{\bar\kappa}2\big)|z-p(s)|+1+\tfrac{\bar\kappa}4\le2.001\,(1+|z-p(s)|).\tag{3.9}$$
*Near $s_0$:* let $q$ be the osculating circle, $q(s)=c+R_0n_q(s)$ with tangent angle $\varphi_q=\varphi(s_0)+\kappa(s_0)\sigma$ (unit speed,
$q(s_0)=p(s_0)$, $q'(s_0)=t_0$, $q'=-in_q$). For $q$ the same expression vanishes identically (as $\overline{q'}=i\bar n_q$:
$(z-q)\overline{q'}=i(z-c)\bar n_q-iR_0=\frac i{R_0}((z-c)\overline{(q-c)}-R_0^2)$). Subtracting, with $\delta=p-q$,
$$\varepsilon=(z-p)\bar\delta'-\delta\,\overline{q'}-\tfrac i{R_0}(z-c)\bar\delta,\qquad|\delta'(s)|\le|\varphi(s)-\varphi_q(s)|\le\tfrac{\bar\kappa'\sigma^2}2,\quad|\delta(s)|\le\tfrac{\bar\kappa'|\sigma|^3}6,$$
so, with $|z-p|\le|\sigma|+|y|$ and $|z-c|/R_0\le1+\frac{\bar\kappa}2$,
$$|\varepsilon(s)|\le\bar\kappa'\big(A_3|\sigma|^3+A_2\sigma^2\big),\qquad A_3=\tfrac12+\tfrac{2+\bar\kappa/2}6,\ A_2=\tfrac{|y|}2\le\tfrac14 .\tag{3.10}$$

### 3.4 Lower bound for $|F^\flat(z)|$ [proved; constants numerical]
$F^\flat(z)=\int_0^{L_{\rm arm}}e^{-vs}e^{-|z-p|^2/2}e^{i\Theta(s)}ds$ with $\Theta=\psi+\operatorname{Im}(z\bar p)$, and
$\Theta'=\operatorname{Im}((\bar p-\bar z)p')=\langle z-p(s),n(s)\rangle=:N(s)$ by (0.1). By (S3)(b), $|N(s)-y|\le\frac{\bar\kappa\sigma^2}2(1+\bar\kappa|y|)$,
so $|\Theta(s)-\Theta(s_0)-y\sigma|\le\frac{\bar\kappa}6(1+\frac{\bar\kappa}2)|\sigma|^3$. Compare with the model
$m(\sigma)=e^{-v(s_0+\sigma)}e^{-(\sigma^2+y^2)/2}e^{i(\Theta(s_0)+y\sigma)}$, $M=\int_{\mathbb R}m=\sqrt{2\pi}e^{-vs_0+i\Theta(s_0)}e^{-y^2/2}e^{(iy-v)^2/2}$,
$|M|\ge\sqrt{2\pi}e^{-vs_0}e^{-y^2}$. Using $|e^{A}-e^{B}|\le|A-B|\max(e^{\operatorname{Re}A},e^{\operatorname{Re}B})$, (3.4), and the Gaussian moments
$\int\sigma^2e^{-\beta\sigma^2/2}=\sqrt{2\pi}\beta^{-3/2}$, $\int|\sigma|^3e^{-\beta\sigma^2/2}=4\beta^{-2}$, $\int\sigma^4e^{-\beta\sigma^2/2}=3\sqrt{2\pi}\beta^{-5/2}$:
$$\Big|\int_{|\sigma|\le\sigma_c}\!\!(\cdots)-m\Big|\le e^{-vs_0}e^{-y^2/2}J_F,\quad
J_F=e^{v\sigma_c}\bar\kappa\Big[\tfrac{3\sqrt{2\pi}\bar\kappa}{24\beta^{5/2}}+\tfrac{\sqrt{2\pi}}{4\beta^{3/2}}+\tfrac{4(1+\bar\kappa/2)}{6\beta^2}\Big]\ (=1.30\cdot10^{-3}\text{ at }L_0).$$
The model tail is $\le e^{-vs_0}e^{-y^2/2}T_0$, $T_0=2\int_{\sigma_c}^\infty e^{v\sigma-\sigma^2/2}\le\frac{2e^{v\sigma_c-\sigma_c^2/2}}{\sigma_c-v}$, and the far part is
$\le e^{-vs_0}\mathrm{Far}_0$. Hence, using $e^{y^2/2}\le e^{1/8}$,
$$|F^\flat(z)|\ge\sqrt{2\pi}\,e^{-vs_0}e^{-y^2}(1-\varepsilon_F),\qquad\varepsilon_F=\frac{e^{1/8}(J_F+T_0)+e^{1/4}\mathrm{Far}_0}{\sqrt{2\pi}}\ (=5.9\cdot10^{-4}\text{ at }L_0).\tag{3.11}$$

### 3.5 The error $\Xi$ [proved; constants numerical]
The endpoints $s=0,L_{\rm arm}$ satisfy $|s-s_0|\ge\sigma_c$, so $|B^\flat|\le2P_Be^{-vs_0}$ by (3.6). Near part: by (3.10) and
$|wk^\flat_p|\le e^{-vs_0}e^{v|\sigma|}e^{-(\beta\sigma^2+y^2)/2}$,
$|\int_{|\sigma|\le\sigma_c}wk^\flat_p\varepsilon|\le e^{-vs_0}e^{-y^2/2}\bar\kappa'J_\varepsilon$ with
$J_\varepsilon=e^{v\sigma_c}(4A_3\beta^{-2}+\frac14\sqrt{2\pi}\beta^{-3/2})=3.964$. Far part: by (3.9), $\le2.001\,e^{-vs_0}\mathrm{Far}_1$. With (3.11),
$$|\Xi|\le\bar\Xi:=\frac{e^{1/8}\bar\kappa'J_\varepsilon+e^{1/4}(2.001\,\mathrm{Far}_1+2P_B)}{\sqrt{2\pi}(1-\varepsilon_F)}\ \le\ 1.794\,\bar\kappa'+10^{-11}v .\tag{3.12}$$
At $L_0$: $\bar\kappa'/v=5.43\cdot10^{-3}$, so $\bar\Xi\le9.74\cdot10^{-3}\,v$ [numerical]. (Condition (A8) of Lemma C, $1.28\bar\kappa'\le v/40$, would give
$\bar\Xi\le0.036v$, also enough.)

### 3.6 Perturbation: from $g_*$ to $f\in E$ [proved; constants numerical]
Let $\Delta=f-g_*=\sum_k(\xi_k-c_k)e_k$ (both series converge locally uniformly with derivatives; $g_*\in\mathcal F$). With $r=|z|$,
$u=u_k=\sqrt k-r$, (1.1) of `constructor_B.md` (re-derived: Stirling and $\chi\ge0$; I checked the two elementary inequalities) gives
$|e_k^\flat(z)|\le e^{-\gamma(u)u^2}$ and $|e_k^\sharp(z)|=|u|\frac{u+2r}r|e_k^\flat(z)|\le|u|(2+\frac{u^+}r)|e_k^\flat(z)|$.

*Size of $\varepsilon_k$ relative to $e^{-vs_0}$.* $D(r)-D(\sqrt k)=\frac{v\pi}gu(u+2r)$; $|r-r_0|\le\frac12$ gives
$D(r_0)-D(r)\le\varepsilon_r:=\frac{v\pi}g(\rho_{\rm out}+\frac14)$; with (3.1), $vs_0-D(r)\le\varepsilon_D:=\varepsilon_1+\varepsilon_r+\frac{3vb}{16\theta_{\rm in}^2}$ ($=0.1686$ at
$L_0$). For $-r\le u<0$, $u(u+2r)\le0$; for $u\ge0$, $\frac{v\pi}gu(u+2r)\le\beta_1u+\nu_2u^2$ with $\beta_1=\frac{2v\pi}g(\rho_{\rm out}+\frac12)$,
$\nu_2=\frac{v\pi}g$. So $\varepsilon_k|e^\flat_k(z)|\le\eta e^{\varepsilon_D}e^{-vs_0}G(u_k)$ with $G(u)=e^{-u^2/2}$ ($u<0$), $G(u)=G_+(u)=e^{\beta_1u-(1-\nu_2)u^2}$
($u\ge0$).

*Summation.* If $H\ge0$ on $[0,\infty)$ has $N$ monotone pieces, $\sum_{k\ge0}H(k)\le\int_0^\infty H+N\sup H$; here $H(x)=h(\sqrt x-r)$ and
$\int_0^\infty H=\int_{-r}^\infty2(r+u)h(u)du$. With $\mu_j=\int_0^\infty u^jG_+$ and $r\le r_{\rm hi}=\rho_{\rm out}+\frac12$, $r\ge\rho_{\rm in}-\frac12$:
$$\sum_{k\le K_0}\varepsilon_k|e^\flat_k(z)|\le\eta e^{\varepsilon_D}e^{-vs_0}\big[2r_{\rm hi}(\sqrt{\pi/2}+\mu_0)+2\mu_1+e^{\beta_1^2/4(1-\nu_2)}\big],$$
$$\sum_{k\le K_0}\varepsilon_k|e^\sharp_k(z)|\le\eta e^{\varepsilon_D}e^{-vs_0}\big[4r_{\rm hi}+4r_{\rm hi}\mu_1+6\mu_2+\tfrac2{\rho_{\rm in}-1/2}\mu_3+8\big]$$
($G$ is unimodal; $|u|(2+u^+/r)G(u)$ has 4 monotone pieces and is $\le2$). At $L_0$ the brackets are $8.55\cdot10^6$ and $1.24\cdot10^7$.

*Tail $k>K_0$.* Here $\sqrt k>\rho_{\rm out}+a$, so $|e_k^\flat(p(s))|\le e^{-a^2}$ and $|c_k|\le L_{\rm arm}e^{-a^2}\le L\cdot L^{-9}\le1$; on $E$,
$|\xi_k|+|c_k|\le2+\log k\le2+2\log r_{\rm hi}+2u$. Also $u>a-\frac12$, and
$D(r)=\frac{v\pi}g(\rho_{\rm out}-r)(\rho_{\rm out}+r)\le\beta_0(\rho_{\rm out}-r)$ with $\beta_0=\frac{2v\pi\rho_{\rm out}}g=\frac{2\sqrt\pi}g$ (if $r\le\rho_{\rm out}$ use
$\rho_{\rm out}+r\le2\rho_{\rm out}$; if $r>\rho_{\rm out}$ use $\rho_{\rm out}+r\ge2\rho_{\rm out}$), and $\rho_{\rm out}-r<u-a$; so $e^{vs_0}\le e^{\varepsilon_D+D(r)}\le e^{\varepsilon_D+\beta_0u}$. The terms $h(u)=(2+2\log r_{\rm hi}+2u)e^{\beta_0u-u^2}\cdot(1\text{ or }u(2+\frac u{\rho_{\rm in}-1/2}))$
decrease for $u\ge u_0=a-\frac12$, so the tail sums are $\le e^{-vs_0}e^{\varepsilon_D}[h(u_0)+\int_{u_0}^\infty2(r_{\rm hi}+u)h]$, which is
$\le3\cdot10^{-91}e^{-vs_0}$ at $L_0$.

Altogether $|\Delta^\flat(z)|\le\varepsilon_P^\flat e^{-vs_0}$, $|\Delta^\sharp(z)|\le\varepsilon_P^\sharp e^{-vs_0}$ with $\varepsilon_P^\flat=1.02\cdot10^{-17}$,
$\varepsilon_P^\sharp=1.46\cdot10^{-17}$ at $L_0$ [numerical].

### 3.7 Items 2–4 [proved]
By (3.8) and (3.12), $|\nabla U_F(z)|\le\frac{R_0}{R_0+y}(v+2\bar\Xi)+\frac{2R_0+1/2}{2R_0-1}\le1.01$. By (3.11) and §3.6,
$|f^\flat(z)|\ge|F^\flat(z)|-|\Delta^\flat(z)|>0$ for every $z\in S$: **item 2.** Since $\overline{\nabla U_f}-\overline{\nabla U_F}=(\Delta^\sharp-\overline{\nabla U_F}\Delta^\flat)/f^\flat$,
$$|\nabla U_f(z)-\nabla U_F(z)|\le\delta_P:=\frac{\varepsilon_P^\sharp+1.01\varepsilon_P^\flat}{\sqrt{2\pi}e^{-1/4}(1-\varepsilon_F)-\varepsilon_P^\flat}\quad(=1.3\cdot10^{-17}=4\cdot10^{-11}v\text{ at }L_0).$$
**Item 3:** by (3.8), $\langle-\nabla U_f(z),t_0\rangle\in[0.9994(v-\bar\Xi)-\delta_P,\ 1.0006(v+\bar\Xi)+\delta_P]\subset[0.9v,1.1v]$, since
$\bar\Xi+\delta_P\le0.0098v\le0.09v$. In particular (ii′) of H1 holds with this $v$.
**Item 4:** at $y=\frac12$, $\frac{y(2R_0+y)}{R_0+y}=\frac{2R_0+1/2}{2R_0+1}\ge0.99975$; at $y=-\frac12$, $-\frac{y(2R_0+y)}{R_0+y}=\frac{2R_0-1/2}{2R_0-1}>1$. Hence
$\langle-\nabla U_f(\Psi(s,\pm\frac12)),\pm n(s)\rangle\ge0.99975-1.0006\bar\Xi-\delta_P\ge0.9997\ge0.99$. In particular (i′) holds.
Item 1 was §3.2. So every $f\in E$ satisfies all hypotheses of H1 with the same $p,W,v,s_a,s_b$. $\square$

### 3.8 Why the check at $L_0$ suffices, and independent numerical confirmation
Each numerical condition used is "an explicit quantity $\le$ a threshold" where the quantity, as a function of $L\ge L_0$, is a product
or sum of decreasing factors: $\bar\kappa\le1.01L^{-1/4}$; $\bar\kappa'/v=\frac{g^{3/2}}{2\pi}L^{-1/4}(1+4\theta_{\rm in}^{-2})$ with
$g^{3/2}L^{-1/4}=2^{3/2}\ell^{3/4}e^{-\ell/4}$ decreasing for $\ell=\log L\ge3$; $J_F,J_\varepsilon,\varepsilon_a$ are increasing functions of
$\bar\kappa$ and $v\sigma_c$, which decrease; $\mathrm{Far}_j/v$ and $P_B/v$ are dominated by $\rho_{\rm out}\sqrt{gL}\,e^{\omega\cdot2.5\pi}h_1(c_Bg-\frac12)$
$=O(L\,g^2e^{g/2}e^{-g^2/2})=O(L^{-1}g^2e^{g/2})$ (since $e^{-g^2/2}=L^{-2}$), decreasing; $\varepsilon_P/v\lesssim\eta\rho_{\rm out}\sqrt{gL}=O(gL^{-1})$;
the tail terms contain $e^{-(a-1/2)^2}=O(L^{-9}e^{3\sqrt\ell})$. The script also evaluates everything at
$L=10^{12},10^{13},10^{15},10^{20},10^{30},10^{50},10^{100},10^{200},10^{300}$: $(\bar\Xi+\delta_P)/v$ is
$9.7\cdot10^{-3},\,5.8\cdot10^{-3},\,2.0\cdot10^{-3},\,1.4\cdot10^{-4},\dots,1.1\cdot10^{-73}$ (`constants_B.txt`).

*Sanity check of the identity (numerical, not used).* `code_blind_B/drift_check.py` integrates $g_*^\flat,g_*^\sharp$ by quadrature
(40 digits) over the window $|s-s_0|\le40$ at $L=10^{12}$, at the inner end ($R_0\approx1000$, the worst curvature), at $r_0=10^4,10^5$ and
at the outer end, for $y=-\frac12,0,\frac12$. It finds $\langle-\nabla U,t_0\rangle/v\in[0.99928,1.00073]$ (inner end), $\in[0.99995,1.00005]$
($r_0=10^4$), and $\langle-\nabla U,n_0\rangle$ equal to $y(2R_0+y)/(R_0+y)$ to all 6 printed digits, $|g_*^\flat|e^{vs_0}$ equal to
$\sqrt{2\pi}e^{-y^2}$ to $10^{-4}$. The observed $|\operatorname{Re}\Xi|\approx2.3\cdot10^{-4}v$ at the inner end is well inside the bound
$\bar\Xi\le9.7\cdot10^{-3}v$.

**Verdict H3: VALID.** Key idea of my proof: the IBP identity of Lemma 3.2 is exact for the weight $e^{-vs+i\psi}$; rewriting it around
the centre of the osculating circle gives (3.8), in which the curvature cancels exactly and only $\kappa'$ (via $\varepsilon$) remains;
$\kappa'\approx b/r^3\ll v$ is what makes the drift exact to $1\%$, while the curvature $\approx1/r\gg v$ only affects
$|g_*^\flat|$ and the normal component at relative order $10^{-3}$.

---

## 4. H4 — $\Lambda(R)\le CR^{3/2}(\log R)^{1/4}$

### 4.1 The cost of the pinning event (own proof)
**Lemma 4.1.** For $L\ge10^{12}$,
$$-\log\mathbb P(E)\ \le\ \frac{v\pi}g\Big(\rho_{\rm out}^2+\frac12\Big)^2+4\big((\rho_{\rm out}+a)^2+1\big)\log L+C_K\sqrt{gL}+1,\qquad
C_K=\sqrt{2\pi/\beta}+\mathrm{Far}_0\le2.52,$$
and $\frac{v\pi}g\rho_{\rm out}^4=\frac{vgL^2}\pi=\frac{\sqrt g\,L^{3/2}}\pi$.

*Proof.* The coordinates $\xi_k$ are independent, so $\mathbb P(E)=\prod_{k\le K_0}\mathbb P(|\xi_k-c_k|\le\varepsilon_k)\cdot\prod_{k>K_0}\mathbb P(|\xi_k|\le1+\log k)$.
(i) $\mathbb P(|\xi-c|\le\varepsilon)\ge\pi^{-1}\cdot\pi\varepsilon^2\cdot e^{-(|c|+\varepsilon)^2}\ge\varepsilon^2e^{-2|c|^2-2\varepsilon^2}$, and
$-2\log\varepsilon_k=4\log L+2D(\sqrt k)$. (ii) $\sum_{k=0}^{K_0}2D(\sqrt k)=\frac{2v\pi}g(K_0+1)(\rho_{\rm out}^2-\frac{K_0}2)\le\frac{v\pi}g(\rho_{\rm out}^2+\frac12)^2$, since
$(K+1)(\rho^2-\frac K2)\le\frac12(\rho^2+\frac12)^2$ for all real $K$. (iii) $K_0+1\le(\rho_{\rm out}+a)^2+1$. (iv) $\sum_k|c_k|^2\le\|g_*\|_{\mathcal F}^2$ and, by
$|\langle k_q,k_{q'}\rangle|=e^{-|q-q'|^2/2}$ and Schur's test ($\varphi(s)\varphi(s')\le\frac12(\varphi(s)^2+\varphi(s')^2)$),
$\|g_*\|^2\le\int\!\!\int e^{-v(s+s')}e^{-|p(s)-p(s')|^2/2}\le\frac1{2v}\sup_s\int_0^{L_{\rm arm}}e^{-|p(s)-p(s')|^2/2}ds'\le\frac{C_K}{2v}$, where the last
step is (3.4) with $y=0$ on $|s'-s|\le\sigma_c$ and (3.5) (valid without weights, any base point in $[0,L_{\rm arm}]$) beyond.
(v) $\varepsilon_k\le\eta e^{\frac{v\pi}g((\rho_{\rm out}+a)^2-\rho_{\rm out}^2)}\le\eta e^{3\sqrt\pi(1+a/2\rho_{\rm out})}\le205\eta$, so $2\sum_{k\le K_0}\varepsilon_k^2\le10^{-30}$.
(vi) $-\log\prod_{k>K_0}(1-e^{-(1+\log k)^2})\le2\sum_{k>K_0}e^{-1}k^{-2}e^{-\log^2k}\le10^{-100}$. Summing gives the claim. $\square$ [proved]

So the dominant cost of $E$ is $\frac1\pi\sqrt gL^{3/2}$, against $6\sqrt gL^{3/2}$ for the factor $e^{-6(s_b-s_a)/v}$ of H1–H2.

### 4.2 Assembly
Let $R\ge R_0=5\cdot10^{11}$ and $L:=2R+2\sqrt R\ (\ge10^{12})$. By (3.2) and $g\ge10.5$,
$\lambda:=\frac12(s_b-s_a-1)=\frac12(L_{\rm arm}-4g-1)\ge\frac12(L-\pi\sqrt L/g-4g-2)>R$, because
$\pi\sqrt L/g+4g+2\le0.3\cdot1.4143\sqrt R+0.01\sqrt R<2\sqrt R$ (as $8\sqrt{\log L}+2\le0.01\sqrt R$ for $R\ge R_0$).
By H3 every $f\in E$ satisfies the hypotheses of H1 with $S\subset D(0,\rho_{\rm out}+\frac12)$, so H2 ($W=\frac12$, $r=\rho_{\rm out}+\frac12$) gives
$$\mathbb P\{\ell_0>R\}\ \ge\ \mathbb P\{\ell_0\ge\lambda\}\ \ge\ \mathbb P(E)\,\frac{e^{-6(s_b-s_a)/v}}{8\pi(\rho_{\rm out}+\frac12)^2},\qquad
\frac{6(s_b-s_a)}v\le6L_{\rm arm}\sqrt{gL}\le6\sqrt g\,L^{3/2} .$$
With Lemma 4.1:
$$\Lambda(R)\le\Big(6+\frac{(1+\frac1{2\rho_{\rm out}^2})^2}\pi\Big)\sqrt gL^{3/2}+4\big((\rho_{\rm out}+a)^2+1\big)\log L+2.52\sqrt{gL}+1+\log\big(8\pi(\rho_{\rm out}+\tfrac12)^2\big).$$
Since $\sqrt gL^{3/2}=\sqrt2(\log L)^{1/4}(2R)^{3/2}(1+R^{-1/2})^{3/2}=4(\log L)^{1/4}R^{3/2}(1+R^{-1/2})^{3/2}$,
$$\frac{\Lambda(R)}{R^{3/2}(\log R)^{1/4}}\le Q(R):=4\Big(6+\frac{(1+\frac1{2\rho_{\rm out}^2})^2}\pi\Big)(1+R^{-1/2})^{3/2}\Big(\frac{\log(2R+2\sqrt R)}{\log R}\Big)^{1/4}+Q_{\rm rest}(R),$$
where $Q_{\rm rest}$ collects the remaining terms divided by $R^{3/2}(\log R)^{1/4}$. Every factor of the first term decreases in $R$
($\frac{\log(2R+2\sqrt R)}{\log R}=1+\frac{\log(2+2R^{-1/2})}{\log R}$), and each term of $Q_{\rm rest}$ is $O(R^{-1/2}(\log R)^{5/4})$, decreasing for
$R\ge R_0$. At $R_0$ [numerical, `constants_B.txt`]: first term $25.4343$, $Q_{\rm rest}=4.6\cdot10^{-4}$, $Q(R_0)=25.4348$; on the grid
$R=10^{12},10^{13},10^{15},10^{20},10^{40},10^{80},10^{150},10^{299}$, $Q=25.431,25.418,25.399,25.368,25.321,25.297,25.286,25.280$. Hence
$$\Lambda(R)\le26\,R^{3/2}(\log R)^{1/4}\quad(R\ge5\cdot10^{11}),\qquad\limsup_{R\to\infty}\frac{\Lambda(R)}{R^{3/2}(\log R)^{1/4}}\le4\Big(6+\frac1\pi\Big)=25.273 .$$
*All $R\ge2$.* $\Lambda$ is nondecreasing, so for $2\le R<R_0$: $\Lambda(R)\le\Lambda(R_0)\le26R_0^{3/2}(\log R_0)^{1/4}\le C\,R^{3/2}(\log R)^{1/4}$ with
$C=26R_0^{3/2}(\log R_0)^{1/4}/(2^{3/2}(\log2)^{1/4})\approx8.1\cdot10^{18}$; this $C$ (which exceeds 26) works for all $R\ge2$. With
Corollary `cor:window`: $4R-4\log R-\log(1.5\cdot10^6)\le\Lambda(R)\le CR^{3/2}(\log R)^{1/4}$ for $R\ge2$. $\square$

**Verdict H4: VALID**, including the constants $26$ ($R\ge5\cdot10^{11}$) and $4(6+\frac1\pi)$ (limsup). The order
$R^{3/2}(\log R)^{1/4}$ comes from: arm length $L\approx2R$, drift $v=(gL)^{-1/2}$, flow cost $6L_{\rm arm}/v=6\sqrt gL^{3/2}$, pinning cost
$\frac1\pi\sqrt gL^{3/2}$, and $g=2\sqrt{\log L}$, which is forced by the need to suppress the adjacent arm ($e^{-g^2/2}=L^{-2}$).

---

## 5. Summary of verdicts (level 1)

| statement | verdict | key idea of my reconstruction |
|---|---|---|
| H1 | VALID | Backward curves cannot leave through the sides (i′) and cross the strip in time $\le3(s_b-s_a)/v$ (ii′). Parametrise $\mathcal T$ by (exit point on $J(s_b)$, time); the Jacobian is $e^{-2\tau}\langle X,t\rangle$ (Liouville, $\operatorname{div}X=2$). Width $2W$ × flux $v/2$ × residence time $1/(4v)$ × $e^{-6(s_b-s_a)/v}$ gives exactly $\frac W4e^{-6(s_b-s_a)/v}$. |
| H2 | VALID | Stationarity plus Tonelli: $\mathbb P(\ell_0\ge\lambda)=\frac1{\pi r^2}\mathbb E\,m_2\{z\in D(0,r):\ell_z\ge\lambda\}$, with the measurability from `lem:meas`(b) and (P2). |
| H3 | VALID | Exact integration-by-parts identity for $\int e^{-vs+i\psi}k_{p(s)}$, rewritten around the osculating centre: the tangential drift equals $\frac{R_0}{R_0+y}(v+\operatorname{Re}\Xi)$ and the normal one $\frac{y(2R_0+y)}{R_0+y}-\frac{R_0}{R_0+y}\operatorname{Im}\Xi$; $|\Xi|\le1.8\bar\kappa'\le0.01v$. Far arms are $\le10^{-12}$; the pinning error is $\le10^{-17}$, relative to $e^{-vs_0}$. |
| H4 | VALID | $-\log\mathbb P(E)\le\frac1\pi\sqrt gL^{3/2}(1+o(1))$ (product of disc probabilities, Schur bound for $\|g_*\|^2$); flow cost $6\sqrt gL^{3/2}$; $L=2R+2\sqrt R$ gives $Q(R)\le25.435<26$ for $R\ge5\cdot10^{11}$, limsup $\le4(6+\frac1\pi)$, and monotonicity of $\Lambda$ handles $2\le R<5\cdot10^{11}$. |

**Comparison.** I could not compare with the written proofs (blindness rules). I can only compare with the statements and with the list of
conditions (A1)–(A13) of Lemma C (§1.3, which I was allowed to read). My proof uses its own explicit conditions, which match those
conditions in kind: (A2), (A3) correspond to my $\bar\kappa$ and $\varepsilon_a$, $J_F$; (A8) to my $\bar\kappa'/v$; (A9) to my adjacent-arm term
$I_3$; (A10) to my $\varepsilon_P$ and tail; (A11) to my $T_0$ and $I_1$; (A7) to the $\varepsilon_1$ inside my $\varepsilon_D$; (A12), (A13) to the
$K_0$ terms in Lemma 4.1. My drift error needs only $\bar\kappa'\lesssim0.05v$. (A8) asks for $\bar\kappa'\le v/51.2$, which is
stronger, so the written proof presumably has a cruder constant for this term; both hold at $L_0$, where $\bar\kappa'/v=5.4\cdot10^{-3}$.
I did not need (A5) or (A6) separately.

**Points an auditor may want to re-check in my reconstruction** (none is a known gap):
1. The far-field Lemma 3.1 is crude: it uses $\rho_{\rm in}$ in the angular term and the length $\pi(\rho_{\rm out}+b)$ per arm. It still gives
   $\mathrm{Far}_1\le10^{-12}\ll v$ at $L_0$, and the ratio to $v$ decreases like $O(g^2e^{g/2}/L)$.
2. Every numerical condition is a finite evaluation at $L_0$ (resp. $R_0$) plus a monotonicity argument given term by term in §3.8
   (resp. §4.2). The script also confirms each condition on a grid up to $L=10^{300}$.
3. H2 and H4 use the preliminaries of the paper: `lem:meas`(b), (P2), `eq:cov`, and the full-measure Borel set of $\mathcal P$.

No statement was found false; no counterexample. Level 1 throughout (no lemma statements were supplied or used beyond those
quoted in the task and in §1.1–1.4 of `constructor_B.md`).

Files: this report; `code_blind_B/constants_B.py` (+ `constants_B.txt`), `code_blind_B/drift_check.py` (+ `drift_check.txt`).
