# Blind reconstruction A — target `maxima-basin-tails` (N067(b)), claims G1–G6

Role: blind reconstructor, level 1 (statements only). Started 2026-12-21 01:19 PST.

Reading record (kept to the brief's whitelist): `targets/maxima-basin-tails/blind_statements_A.md` (the brief),
`targets/ROLES.md`, `problems/N067-*/problem.tex`, `problems/N066-*/problem.tex`, `paper/gef-basins/main.tex` (cited as [P]),
`targets/basin-tails/{NOTE.md, constructor_A.md, AUDIT.md, audit_hostile.md, blind_reconstruction.md}` (cited as [BT]).
No other file of `targets/maxima-basin-tails/` was opened (its directory listing was not inspected either), and
`targets/SIXTH_PASS_CANDIDATES.md` was not opened. Literature: NSV (arXiv:math/0510654) and Gass–Stecconi
(arXiv:2305.17586) read in source (downloaded to /tmp, outside the repository); arXiv:2510.06821 (Theorem 1.1); the
other items of §8 through abstracts and search-result excerpts only.

Status: complete. Verdicts (§9): G1 VALID, G2 VALID, G3 VALID, G4 VALID, G5 VALID, G6 VALID.

## 0. Conventions and imported results

$f(z)=\sum_{k\ge0}\xi_kz^k/\sqrt{k!}$ with i.i.d. standard complex Gaussians $\xi_k$; $\gamma$ is its law on the space $H$
of entire functions (locally uniform topology). $U_f=\log|f|-\frac12|z|^2$; *gradient curves* are integral curves of
$-\nabla U_f$ (descending), *ascending* curves are integral curves of $+\nabla U_f$. In complex notation
$\nabla U_f=\overline{f'/f}-z$, $w=(f'/f)'$, and at a critical point the Hessian has eigenvalues $-1\pm|w|$; so
$|w|<1$ means nondegenerate local maximum, $|w|>1$ nondegenerate saddle. For a simple zero $a$ of an entire $f$,
$B_f(a)=\{a\}\cup\{z:\text{the gradient curve through }z\text{ terminates at }a\}$ ([P, §2]). $\mathcal M_f$ is the set of
local maxima, $M_f(m)$ the number of distinct basins whose closures contain $m$. $Q_0=[0,1)^2$; $Q(w,s)$ is the closed
square with centre $w$ and side $2s$ (NSV's notation).

**Translations.** $T_wf(z)=f(z+w)e^{-z\bar w-|w|^2/2}$. Then $U_{T_wf}=U_f(\cdot+w)$ exactly (expand $|z+w|^2$),
$T_{-w}T_w=\mathrm{id}$, $T_w$ is a homeomorphism of $H$ and preserves $\gamma$ ([P, §2]). Hence basins, maxima and $M$
are covariant: $M_{T_wf}(z)=M_f(z+w)$, and $T_w$ preserves outer probability $\mathbb P^*$ as well.

**Palm probability.** As in [P, §5.1]: for Borel $\varphi\ge0$ on $H$,
$\mathbb E^0_{\mathcal M}[\varphi]=\lambda_M^{-1}\,\mathbb E\sum_{m\in\mathcal M_f\cap Q_0}\varphi(T_mf)$ with
$\lambda_M=\mathbb E\#(\mathcal M_f\cap Q_0)=\frac1{3\pi}$ ([P, Theorem A3]); this is a probability ($\varphi\equiv1$ gives 1).
$\mathcal P_0$ is the translation-invariant set of [P, §6] (all of $\mathcal G$, (N2), finite degrees), containing a
Borel set $\mathcal P_0'$ of full measure. By [P, Lemma Nmeas] there is a Borel $\mathfrak M:H\to[0,\infty]$ with
$\mathfrak M(g)=M_g(0)$ whenever $g\in\mathcal P_0$ and $0\in\mathcal M_g$; we define
$\mathbb P^0\{M\ge N\}:=\mathbb E^0_{\mathcal M}[\mathbf 1\{\mathfrak M\ge N\}]$. For $f\in\mathcal P_0$ and
$m\in\mathcal M_f$ we have $T_mf\in\mathcal P_0$, so $\mathfrak M(T_mf)=M_f(m)$; therefore, with
$$Y_N(f):=\sum_{m\in\mathcal M_f\cap Q_0}\mathbf 1\{\mathfrak M(T_mf)\ge N\},\qquad
\mathbb P^0\{M\ge N\}=3\pi\,\mathbb E Y_N,\qquad Y_N=\#\{m\in\mathcal M_f\cap Q_0:\ M_f(m)\ge N\}\ \text{on }\mathcal P_0 .$$
$Y_N$ and $X:=\#(\mathcal M_f\cap Q_0)$ are Borel ([P, Lemma meas(b)]; Borel versions agree with them on $\mathcal P_0$).

**Imported results (exact statements used).**
* (NSV1.2) [NSV, Thm 1.2, partition] Almost surely each basin is bounded by finitely many smooth gradient curves and has
  area $\pi$, and the basins cover $\mathbb C$ up to a null set. (Holds on $\mathcal P_0$, by its definition via (N2).)
* (NSV1.4) [NSV, Thm 1.4, long gradient curve] For $R\ge1$, the probability that there exists a gradient curve joining
  $\partial Q(0,R)$ with $\partial Q(0,2R)$ is at most $C_0e^{-c_0R(\log R)^{3/2}}$, $C_0,c_0$ absolute. The event is
  not shown to be measurable in [NSV]; I read the bound with outer probability $\mathbb P^*$, as [P] does for (N3) in the
  proof of its Proposition global.
  By translation invariance (above), the same bound holds for $\partial Q(w,R),\partial Q(w,2R)$, any $w\in\mathbb C$.
* (GS) [Gass–Stecconi, arXiv:2305.17586; Probab. Theory Related Fields 190 (2024) 1167–1197, Thm 1.1] Let $p,d\ge1$ be integers, $\mathcal U\subset\mathbb R^d$ open,
  $F:\mathcal U\to\mathbb R^d$ a Gaussian random field with almost surely $C^p$ sample paths, such that for every
  $x\in\mathcal U$ the Gaussian vector $(\partial^\alpha F(x))_{|\alpha|\le p-1}$ is non-degenerate. Then for every compact
  $K\subset\mathcal U$, $\mathbb E[\#Z(F,K)^p]<\infty$, where $Z(F,K)=F^{-1}(0)\cap K$. (I checked in the source that the
  proof localises to small convex neighbourhoods using only continuity of the jet covariance, so no condition on pairs of
  distinct points is needed beyond these.)
* [P] toolkit for a general entire $f$ (holomorphic near the sets considered): Lemma flow (gradient curves: (a) $U$ strictly
  decreasing; (b) a curve staying in a compact subset of $\mathbb C\setminus\mathcal Z_f$ for $\tau\ge\tau_0$ has
  $\tau_+=\infty$ and nonempty $\omega$-limit set made of critical points; same for $\tau\le\tau_0$ and the $\alpha$-limit
  set), Lemma sink, Lemma saddle (two descending and two ascending separatrices), Lemma trap, Lemma maximum disk.
  I re-derive the box lemma in the orientation I need (Lemma 4.3 below).

## 1. Claim G2 (a basin of diameter $\ge c\sqrt N$)

**Proposition G2.** Let $f$ be entire, every basin of $U_f$ of area $\pi$ (true on $\mathcal P_0$, a.s.). If $N$ distinct
basins $B_1,\dots,B_N$ contain the point $m$ in their closures, then $\max_i\operatorname{diam}B_i\ge\sqrt N$ ($c=1$).

*Proof.* Distinct basins are disjoint (a point's gradient curve terminates at most at one zero; a zero $a$ lies in no
other basin because it is not on any nonconstant gradient curve). Let $d=\max_i\operatorname{diam}B_i$; if $d=\infty$
we are done. Since $m\in\overline{B_i}$, $B_i\subset\overline{B_i}\subset\bar D(m,\operatorname{diam}B_i)\subset\bar D(m,d)$.
So $N$ disjoint sets of area $\pi$ lie in a disk of area $\pi d^2$: $N\pi\le\pi d^2$. $\square$

Nothing about $m$ being a maximum is used. **Verdict G2: VALID** (with $c=1$).

## 2. Claim G3 ($\mathbb E X^2<\infty$)

**Proposition G3.** $\mathbb E[X^2]<\infty$, $X=\#(\mathcal M_f\cap[0,1)^2)$.

*Proof.* Let $F=f'-\bar zf$, viewed as a map $\mathbb R^2\to\mathbb R^2$. Critical points of $U_f$ are exactly the zeros
of $F$ off $\mathcal Z_f$ (since $\nabla U_f=\overline{F/f}$), so $X\le\#Z(F,[0,1]^2)$ pointwise. I apply (GS) with
$p=d=2$, $\mathcal U=\mathbb R^2$, $K=[0,1]^2$:

1. *Gaussian, $C^2$ paths.* On the full-measure event where $\sum\xi_kz^k/\sqrt{k!}$ converges locally uniformly,
   $F$ is real-analytic; every $\partial^\alpha F(x)$ is an a.s. limit of real-linear combinations of finitely many
   $\xi_k$, so all finite families are jointly (centred) Gaussian, and the law of $F$ is a centred Gaussian measure on
   $C^2(\mathbb R^2,\mathbb R^2)$.
2. *Non-degenerate 1-jet at every point.* The real vector $(F,\partial_xF,\partial_yF)(x)\in\mathbb R^6$ is the image
   of $(F,\partial F,\bar\partial F)(x)\in\mathbb C^3\cong\mathbb R^6$ under the invertible real-linear map
   $(a,b,c)\mapsto(a,b+c,i(b-c))$. At $x=0$: $F(0)=\xi_1$, $\partial F(0)=f''(0)=\sqrt2\,\xi_2$,
   $\bar\partial F(0)=-f(0)=-\xi_0$ — independent non-degenerate complex Gaussians, so the vector is non-degenerate.
   At a general $z$, with $g=T_zf$ (again a GEF), one checks directly from the definitions that
   $F_f(z+u)=e^{u\bar z+|z|^2/2}F_g(u)$; differentiating in $u$ at $u=0$ ($u\mapsto e^{u\bar z}$ is holomorphic),
   $$(F_f,\partial F_f,\bar\partial F_f)(z)=e^{|z|^2/2}\big(F_g(0),\ \bar zF_g(0)+\partial F_g(0),\ \bar\partial F_g(0)\big),$$
   an invertible linear image of a non-degenerate Gaussian vector. Hence non-degenerate for every $z$.

(GS) gives $\mathbb E[\#Z(F,[0,1]^2)^2]<\infty$; $X$ is measurable and $X^2\le\#Z(F,[0,1]^2)^2$, so $\mathbb E X^2<\infty$.
$\square$

*Remarks.* (i) (GS) cannot be used here with $p=3$: $\bar\partial F=-f$ is holomorphic, so $\bar\partial^2F\equiv0$
and the 2-jet of $F$ is degenerate; only the second moment is obtained, which is all that G1 needs. (ii) The quantity is the number of all critical points, which dominates $X$.
(iii) Independent second route (found in the literature check, §8): arXiv:2510.06821 (v2, 2025), Theorem 1.1,
eq. (1.9), states $c\rho^7\le\mathbb E[\mathcal N^{c,-}_\rho(\mathcal N^{c,-}_\rho-1)]\le C\rho^7$ for $0<\rho<1$, where
$\mathcal N^{c,-}_\rho$ counts the zeros of index $-1$ of $\bar zf-f'=-F$ in $|z|<\rho$; since
$\operatorname{Jac}(-F)=\operatorname{Jac}F$, these are exactly the local maxima of $U$ ([P, proof of Thm A3]: maxima
$\iff\det DF<0$). The maxima form a stationary process ([P, Thm A3]), so covering $[0,1)^2$ by four disks of radius
$0.36$ and using $(\sum_{j\le4}Y_j)^2\le4\sum Y_j^2$ gives $\mathbb EX^2\le16(\mathbb E[Y(Y-1)]+\mathbb EY)<\infty$. This
route rests on a recent preprint; the (GS) route rests on a refereed paper (Probab. Theory Related Fields 190 (2024)
1167–1197). (iv) A third route, a direct two-point Kac–Rice bound near the diagonal, was not written out.

**Verdict G3: VALID** (resting on (GS), whose hypotheses are checked above; confirmed by route (iii)).

## 3. Claim G1 (upper bound)

**Lemma 3.1 (a long basin forces a long gradient curve near $Q_0$).** Let $f\in\mathcal P_0$, $m\in[0,1]^2$, and let
$B=B_f(b)$ be a basin with $m\in\overline B$ and $\operatorname{diam}B\ge D\ge64$. Put $R=D/32$. Then for some
$w\in\mathbb Z[i]$ with $|w|\le D/8+3$, a gradient curve of $U_f$ joins $\partial Q(w,R)$ with $\partial Q(w,2R)$.

*Proof.* Points of $Q(w,2R)$ are within Euclidean distance $2\sqrt2R=\sqrt2D/16<0.0884D$ of $w$, and every point of
$\mathbb C$ is within $1/\sqrt2$ of $\mathbb Z[i]$; $R\ge2$. Recall that for $z\in B\setminus\{b\}$ the gradient
curve $\Gamma_z$ terminates at $b$, and that along $\Gamma_z$ the function $t\mapsto\|\Gamma_z(t)-w\|_\infty$ is
continuous; so if it takes a value $>2R$ and a value $<R$ (or has $\liminf<R$, $\limsup>2R$), the curve meets both
$\partial Q(w,R)$ and $\partial Q(w,2R)$.

*Case $|b-m|\le D/8$.* Since $\sup_{z\in B}|z-b|\ge D/2$, pick $z\in B$ with $|z-b|>D/2-1$. Pick $w\in\mathbb Z[i]$ with
$|w-b|\le1/\sqrt2<R$, so $b\in\operatorname{int}Q(w,R)$ and $\Gamma_z(t)\to b$ ends inside $Q(w,R)$; and
$|z-w|>D/2-1.71>0.0884D$, so $z\notin Q(w,2R)$. Also $|w|\le|m|+D/8+1\le D/8+3$.

*Case $|b-m|>D/8$.* Pick $z_1\in B$ with $|z_1-m|<1$ (so $z_1\ne b$) and $w\in\mathbb Z[i]$ with $|w-z_1|\le1/\sqrt2$,
so $z_1\in\operatorname{int}Q(w,R)$. Then $|b-w|>D/8-1.71>0.0884D$ for $D\ge64$, so $b\notin Q(w,2R)$ and
$\Gamma_{z_1}$, which converges to $b$, ends outside $Q(w,2R)$. Here $|w|\le|m|+2\le D/8+3$. $\square$

**Proposition G1.** There are absolute $C,c>0$ with $\mathbb P^0\{M\ge N\}\le Ce^{-c\sqrt N(\log N)^{3/2}}$, $N\ge2$.

*Proof.* Let $N\ge N_1:=2^{20}$, $D=\sqrt N\ (\ge1024)$, $R=D/32\ (\ge32)$, $A_N=\{Y_N\ge1\}$ (Borel). Let
$f\in A_N\cap\mathcal P_0'$: there is $m\in\mathcal M_f\cap Q_0$ with $M_f(m)\ge N$. By Proposition G2 one of these
basins has diameter $\ge D$, and Lemma 3.1 puts $f$ in $E(w,R):=\{$a gradient curve joins $\partial Q(w,R)$ with
$\partial Q(w,2R)\}$ for some $w\in W:=\{w\in\mathbb Z[i]:|w|\le D/8+3\}$, $\#W\le(D/4+7)^2\le N$. Since
$f\in E(w,R)\iff T_wf\in E(0,R)$ and $T_w$ preserves $\mathbb P^*$, (NSV1.4) and countable subadditivity of $\mathbb P^*$ give
$$\mathbb P(A_N)=\mathbb P(A_N\cap\mathcal P_0')\le\sum_{w\in W}\mathbb P^*(E(w,R))\le C_0N\,e^{-c_0R(\log R)^{3/2}} .$$
Since $Y_N\le X\mathbf 1_{A_N}$, Cauchy–Schwarz and G3 give
$$\mathbb P^0\{M\ge N\}=3\pi\,\mathbb EY_N\le3\pi\,(\mathbb EX^2)^{1/2}\,\mathbb P(A_N)^{1/2}
\le3\pi(\mathbb EX^2C_0)^{1/2}\sqrt N\,e^{-\frac{c_0}2R(\log R)^{3/2}} .$$
For $N\ge2^{20}$, $\log R=\frac12\log N-5\log2\ge\frac14\log N$, so $R(\log R)^{3/2}\ge\sqrt N(\log N)^{3/2}/256$, and the
factor $\sqrt N$ is absorbed by halving the exponent. For $2\le N<N_1$ use $\mathbb P^0\{M\ge N\}\le1$ and enlarge $C$.
$\square$

*Hypotheses checked.* Palm conversion: by definition of $\mathbb E^0_{\mathcal M}$ in [P] with $Q_0$ the unit square,
$\lambda_M=1/(3\pi)$ (Theorem A3), and $\mathfrak M(T_mf)=M_f(m)$ on $\mathcal P_0$ (covariance + Lemma Nmeas). Measurability:
$Y_N$, $X$, $A_N$ Borel; $E(w,R)$ handled by outer probability. (NSV1.4) is applied with $R\ge1$ and is a statement
about gradient curves of $U_f$ for the GEF, exactly our setting. **Verdict G1: VALID** (given NSV Thm 1.4 and G3).

## 4. Claim G4 (deterministic robust star)

I prove G4 exactly as stated (tolerance $(R/2)^N/(100N)$, range $\frac12\le R\le\sqrt N/3$), with $N_0=10^4$ (not
optimised). Throughout: $g(z)=z^N-R^N$, $h=f-g$, $\varepsilon=(R/2)^N/(100N)=R^N\eta$ with $\eta=2^{-N}/(100N)$, so
$|h|\le\varepsilon$ on $|z|\le R+\frac12$; $\kappa=R^2/N\in[\frac1{4N},\frac19]$; $x_c=\log\frac{\kappa}{1-\kappa}\in[-\log(4N),-\log8]$;
$\omega=e^{2\pi i/N}$. Numerical constants are crude and rounded in the safe direction.

### 4.1 Logarithmic coordinates
$\phi(v)=Re^{v/N}$, $v=x+iy$. Then $g(\phi(v))=R^N(e^v-1)$, $\phi(v+2\pi i)=\omega\phi(v)$, and $\phi$ is conformal and
injective on every horizontal strip of height $<2\pi N$. Where $f\circ\phi\ne0$ put $V_f=U_f\circ\phi$. Since
$\nabla(U\circ\phi)=\overline{\phi'}\,(\nabla U)\circ\phi$ and $\phi'=\phi/N$,
$$\nabla V_f(v)=\tfrac1N\big(\overline{zf'(z)/f(z)}-|z|^2\big)_{z=\phi(v)},$$
and $\phi$ maps integral curves of $-\nabla V_f$ onto gradient curves of $U_f$ up to an increasing time change (the
velocity is multiplied by $|\phi'|^2>0$). For the model, with $\Lambda(v)=e^v/(e^v-1)$ and $\kappa N=R^2$:
$$V_g=N\log R+\log|e^v-1|-\tfrac{N\kappa}2e^{2x/N},\quad \nabla V_g=\overline{\Lambda}-\kappa e^{2x/N},\quad
\Re\Lambda=\frac{e^{2x}-e^x\cos y}{|e^v-1|^2},\quad \partial_yV_g=-\Im\Lambda=\frac{e^x\sin y}{|e^v-1|^2},$$
$\partial_{xx}V_g=\Re\Lambda'-\frac{2\kappa}Ne^{2x/N}$, $\partial_{yy}V_g=-\Re\Lambda'$, $\Lambda'=-e^v/(e^v-1)^2$.
*Perturbation identities.* Where $f,g\ne0$: $zf'/f-zg'/g=E:=(zh'-h\,zg'/g)/f$, so $|\nabla V_f-\nabla V_g|=|E\circ\phi|/N$.
Where $|h|<|g|$ on a disk, $\Psi=\log(1+h/g)\circ\phi$ is holomorphic there, $V_f=V_g+\Re\Psi$, $\Psi'=\frac1NE\circ\phi$,
and the diagonal second derivatives of $V_f-V_g$ are $\pm\Re\Psi''$, so they are bounded by $|\Psi''|$.

### 4.2 Uniform estimates on the working region
Let $\hat G=[x_c-\frac54,\frac94]\times[-\pi+\frac14,3\pi-\frac14]$ (height $<2\pi N$) and
$\hat G'=\hat G\setminus(D(0,1)\cup D(2\pi i,1))$.

(L1) $|e^v-1|\ge3-e>0.28$ on $\hat G'$ and on the circles $|v|=1$, $|v-2\pi i|=1$. *Proof.* For $x\le-1$ it is
$\ge1-e^{-1}$, for $x\ge1$ it is $\ge e-1$. For $|x|\le1$ reduce $y$ modulo $2\pi$ to $u=x+i\theta$, $|\theta|\le\pi$,
$|u|\ge1$; $e^u-1$ has no zero in the bounded region $\{|\Re u|<1,|\Im u|<\pi,|u|>1\}$, so by the minimum modulus
principle its minimum is on the boundary: on $|u|=1$, $|e^u-1|\ge|u|-\sum_{n\ge2}|u|^n/n!=3-e$; on $\Re u=\pm1$ it is
$\ge1-e^{-1}$; on $\Im u=\pm\pi$ it is $1+e^x\ge1$.

(L2) On $\hat G$: $|z|=|\phi(v)|\le Re^{9/(4N)}\le R+\frac14$ (as $R\le\sqrt N/3$, $N\ge10$), and
$|2x/N|\le2(\log(4N)+\frac54)/N\le0.0025$, so $e^{2x/N}\in[0.99,1.01]$.

(L3) For $v\in\hat G'$, $z=\phi(v)$: Cauchy on $D(z,\frac14)\subset D(0,R+\frac12)$ gives $|h'(z)|\le4\varepsilon$;
$|g(z)|\ge0.28R^N$, $|f(z)|\ge0.27R^N$, $|zg'/g|=N|\Lambda(v)|=Ne^x/|e^v-1|\le10N$ (it is $\le0.59$ for $x\le-1$,
$\le e/0.28$ for $|x|\le1$, $\le e/(e-1)$ for $x\ge1$). Hence
$$|\nabla V_f-\nabla V_g|\le\frac{\eta(4|z|+10N)}{0.27N}\le40\eta=:\tau_1\quad\text{on }\hat G',$$
and, if $\bar D(v,\frac14)\subset\hat G'$, Cauchy's estimate for $\Psi'$ on $D(v,\frac14)$ (where $|h/g|\le\eta/0.28<1$)
gives $|\Psi''(v)|\le160\eta=:\tau_2$. Note $\tau_1,\tau_2\le2^{1-N}/N\ll\kappa/10^3$ for $N\ge N_0$, since $\kappa\ge1/(4N)$.

### 4.3 The central maximum and the inner region
(I1) *Maximum disk.* On $D_m=\bar D(0,2^{-N})$, with Cauchy on radius $\frac12$ ($|h'|\le2\varepsilon$, $|h''|\le8\varepsilon$)
and $R^N\ge2^{-N}$: $|f|\ge R^N-2^{-N^2}-\varepsilon\ge0.99R^N$,
$|f'/f|\le\frac{N2^{-N(N-1)}+2\varepsilon}{0.99R^N}\le\frac{2^{-N}}{40N}$ and
$|f''/f|\le\frac{N^22^{-N(N-2)}+8\varepsilon}{0.99R^N}<0.01$, so $|w|=|f''/f-(f'/f)^2|<1$, $f\ne0$, and on $|z|=2^{-N}$:
$\langle\nabla U_f(z),z\rangle=\Re(zf'/f)-|z|^2\le|z|(\frac{2^{-N}}{40N}-2^{-N})<0$. By [P, Lemma maximum disk], $U_f$ has
exactly one critical point $m$ in $D_m$, a nondegenerate local maximum with $|m|<2^{-N}$, and every ascending curve that
meets $D_m$ stays in $D_m$ and converges to $m$.

(I2) *Annulus.* Let $\rho_1=Re^{(x_c-1)/N}$ (the image of the line $x=x_c-1$) and $A=\{2^{-N}\le|z|\le\rho_1\}$. Put
$q=|z/R|^N\le q_1:=e^{x_c-1}=\frac{\kappa}{e(1-\kappa)}<0.046$. Then $|zg'/g|\le\frac{Nq}{1-q}$, $|f|\ge0.95R^N$, and
$|E|\le\frac{\eta}{0.95}(2|z|+\frac{Nq}{1-q})$. Since $|z|^2=N\kappa q^{2/N}$ and $q\mapsto q^{1-2/N}/(1-q)$ is increasing,
$\frac{Nq}{1-q}\le0.45|z|^2$ on $A$: indeed at $q=q_1$, $q_1^{-2/N}=e^{\frac2N(1+\log\frac{1-\kappa}\kappa)}\le1.003$ and
$\frac{1.003q_1}{1-0.046}\le\frac{1.0514\cdot1.125}{e}\kappa<0.45\kappa$. Hence on $A$
$$\langle\nabla U_f(z),z\rangle\le|zg'/g|+|E|-|z|^2\le0.46|z|^2+2.2\eta|z|-|z|^2<0 \qquad(|z|\ge2^{-N}),$$
and $f\ne0$ on $\bar D(0,\rho_1)$.

(I3) *Consequence.* $\bar D(0,\rho_1)$ contains no zero and no critical point other than $m$, and every ascending curve
$Z$ that meets $\bar D(0,\rho_1)$ stays there and converges to $m$. Indeed $\frac{d}{dt}|Z|^2=2\langle\nabla U_f(Z),Z\rangle<0$
on $A$, so $|Z|$ cannot reach $\rho_1$ from inside (at a first time with $|Z|=\rho_1$ after being inside we would need
$\frac d{dt}|Z|^2\ge0$), and while in $A$ it moves in a compact zero-free set without critical points, so by
[P, Lemma flow(b)] (ascending version) it reaches $D_m$, and (I1) applies. Moreover $|Z|$ is strictly monotone while in
$A$, so an ascending curve meets the circle $|z|=\rho_1$ at most once.

### 4.4 The saddle box
**Lemma 4.3 (box, vertical orientation).** Let $Q=[x_0,x_1]\times[y_0,y_1]$, $V=U_f\circ\phi$ with $\phi$ injective near
$Q$ and $f\circ\phi\ne0$ on $Q$. Assume $V_{xx}>0>V_{yy}$ on $Q$; $V_x<0$ on the closed left side, $V_x>0$ on the closed
right side, $V_y>0$ on the closed bottom side, $V_y<0$ on the closed top side. Then $V$ has exactly one critical point
$s$ in $Q$; it is interior and a nondegenerate saddle. Its two descending separatrices leave $Q$ through the open top
side and the open bottom side respectively, its two ascending separatrices through the open left side and the open
right side respectively, and before leaving each stays in $Q$.

*Proof.* $\det\operatorname{Hess}V<0$ on $Q$, so critical points in $Q$ are nondegenerate saddles of index $-1$. On
$\partial Q$ the named component of $\nabla V$ has the strict sign of the same component of $A(x,y)=(x-\bar x,\bar y-y)$,
$(\bar x,\bar y)$ the centre, so the linear homotopy has no zero on $\partial Q$, the degree is $\deg A=-1$, and there
is exactly one critical point $s=(x_s,y_s)$. As $V_{xx}>0$, $V(x,y_s)>V(s)$ for $x\ne x_s$; descending separatrices have
$V<V(s)$, so inside $Q$ they avoid the horizontal segment through $s$. A Hessian eigenvector $u$ for the negative
eigenvalue has $u_y\ne0$ (else the eigenvalue would be $V_{xx}(s)>0$); the descending separatrix tangent to $u$ with
$u_y>0$ stays in $\{y>y_s\}$ while in $Q$, cannot stay in $Q$ forever (by Lemma flow(b) it would converge to $s$ while
$V$ decreases from values $<V(s)$), cannot leave through the closed left or right sides (there $-\nabla V$ points into
$Q$: a curve reaching $x=x_0$ from $x\ge x_0$ needs $\dot x\le0$, but $\dot x=-V_x>0$), so it leaves through the open
top side (where $-V_y>0$ makes it exit). Symmetrically for $u_y<0$. For ascending separatrices use $V_{yy}<0$
($V(x_s,y)<V(s)$ for $y\ne y_s$), the eigenvector of the positive eigenvalue (which has nonzero $x$-component), the
$\alpha$-limit version of Lemma flow(b), and the fact that $+\nabla V$ points into $Q$ on the closed top and bottom
sides. $\square$

**Application.** $Q:=[x_c-1,x_c+1]\times[\pi-\frac12,\pi+\frac12]$. For $v\in Q$, $\bar D(v,\frac14)\subset\hat G'$ (its
distance to $0$ and $2\pi i$ is $\ge\pi-\frac34>1$), so (L3) applies with $\tau_1,\tau_2$. Write $\theta=y-\pi\in[-\frac12,\frac12]$,
$t=e^x\in[t_-,t_+]$, $t_\pm=e^{\pm1}\frac{\kappa}{1-\kappa}$, so $t_-\in[e^{-1}\kappa,\,0.414\kappa]$, $t_-\le0.046$,
$t_+\in[e\kappa,\,0.34]$, and $e^v=-\zeta$ with $\zeta=te^{i\theta}$: $\Lambda=\frac{\zeta}{1+\zeta}$,
$\Lambda'=\frac{\zeta}{(1+\zeta)^2}$.
* (B1) $\Re\Lambda'=\frac{t\cos\theta(1+t^2)+2t^2}{|1+\zeta|^4}\ge\frac{0.877\,t}{(1+t)^4}\ge0.877\min\{\frac{t_-}{(1+t_-)^4},0.105\}\ge0.26\kappa$
  ($t/(1+t)^4$ increases on $[0,\frac13]$; at $t\in[\frac13,0.34]$ it is $\ge0.105\ge0.94\kappa$). Hence
  $V_{f,yy}\le-0.26\kappa+\tau_2<0$ and $V_{f,xx}\ge0.26\kappa-\frac{2.02\kappa}N-\tau_2>0$.
* (B2) Top side $\theta=\frac12$: $\partial_yV_g=\frac{-t\sin\theta}{|1+\zeta|^2}\le-0.479\frac{t_-}{(1+t_-)^2}\le-0.161\kappa$, so
  $V_{f,y}\le-0.161\kappa+\tau_1<0$; bottom side: $V_{f,y}\ge0.161\kappa-\tau_1>0$.
* (B3) Left side $t=t_-$: $\Re\Lambda=\frac{t\cos\theta+t^2}{|1+\zeta|^2}\le\frac{t(1+t)}{(1-t)^2}\le1.15t_-\le0.476\kappa$ and
  $\kappa e^{2x/N}\ge0.99\kappa$, so $V_{f,x}\le-0.51\kappa+\tau_1<0$. Right side $t=t_+$:
  $\Re\Lambda\ge\frac{t(0.877+t)}{(1+t)^2}\ge0.678t_+$ (the quotient decreases in $t$; value at $0.34$), and
  $\kappa e^{2x/N}\le\kappa\le t_+/e$ (here $x<0$), so $V_{f,x}\ge0.31t_+-\tau_1\ge0.84\kappa-\tau_1>0$.

So Lemma 4.3 applies: there is a unique critical point $s_0\in\phi(Q)$, a nondegenerate saddle, with descending
separatrices $\delta^+$ (leaving through the open top side $y=\pi+\frac12$) and $\delta^-$ (open bottom side
$y=\pi-\frac12$), and ascending separatrices $\sigma_L$ (open left side $x=x_c-1$, i.e. the circle $|z|=\rho_1$) and
$\sigma_R$ (open right side).

### 4.5 The two traps
$\Omega^+=[x_c-1,2]\times[\pi+\frac12,3\pi-\frac12]\ni2\pi i$ and $\Omega^-=[x_c-1,2]\times[-\pi+\frac12,\pi-\frac12]\ni0$;
both lie in the interior of $\hat G$, their sides lie in $\hat G'$, and $D(2\pi i,1)\subset\Omega^+$, $D(0,1)\subset\Omega^-$.
The top side of $Q$ lies on the bottom side of $\Omega^+$, the bottom side of $Q$ on the top side of $\Omega^-$.
* (T1) Horizontal sides: $|\sin y|=\sin\frac12$, with $\sin y<0$ on the bottom sides ($y=\pi+\frac12$, $y=-\pi+\frac12$)
  and $>0$ on the top sides. $|\partial_yV_g|\ge0.479\frac{e^x}{(1+e^x)^2}\ge0.479\min\{0.336\kappa,\ 0.105\}\ge0.161\kappa$
  ($e^x/(1+e^x)^2$ decreases in $|x|$; values at $x=x_c-1$ and $x=2$). So $-\nabla V_f$ points into $\Omega^\pm$.
* (T2) Left side $x=x_c-1$: as in (B3), $V_{f,x}\le-0.51\kappa+\tau_1<0$.
* (T3) Right side $x=2$: $\Re\Lambda\ge\frac{e^4-e^2}{(1+e^2)^2}\ge0.67$ and $\kappa e^{2x/N}\le0.113$, so $V_{f,x}\ge0.5$.
* (T4) Zeros: on $|v-2\pi i|=1$, $|f\circ\phi-g\circ\phi|\le\varepsilon<0.28R^N\le|g\circ\phi|$, so by Rouché $f\circ\phi$
  has exactly one zero in $D(2\pi i,1)$; on $\Omega^+\setminus D(2\pi i,1)\subset\hat G'$, $|f\circ\phi|\ge0.27R^N$. Same for $\Omega^-$ and $0$.
* (T5) No critical points; simple zeros. On $\Omega^+\setminus D(2\pi i,1)$, with $s=\kappa e^{2x/N}\le0.113$:
  $|\nabla V_g|=|\Lambda-s|=\frac{|1-s+se^{-v}|}{|1-e^{-v}|}$; since $\arg e^{-v}=-y$ lies within $\pi-\frac12$ of $0$
  modulo $2\pi$, $|1-s+se^{-v}|\ge(1-s)\sin\frac12\ge0.42$, while $|1-e^{-v}|\le1+e^{1-x_c}\le(\kappa+e)/\kappa$; so
  $|\nabla V_f|\ge0.42\kappa/2.83-\tau_1>0$. On $\phi(\bar D(2\pi i,1))$: $|z|\in[Re^{-1/N},Re^{1/N}]$,
  $|f'|\ge N|z|^{N-1}-4\varepsilon\ge0.36NR^{N-1}$ and $|z||f|\le1.01R\,(R^N(e-1)+\varepsilon)\le1.75R^{N+1}$; since
  $R^2\le N/9<0.2N$, $|f'|>|z||f|$, so there is no critical point ($f'=\bar zf$ fails) and the zero is simple.
  Same for $\Omega^-$.
* (T6) *Termination.* Every gradient curve $\gamma$ of $U_f$ with $\gamma(t_0)\in\phi(\Omega^+)$ terminates at the zero
  $a_1\in\phi(D(2\pi i,1))$. Let $t^*=\sup\{t:\gamma([t_0,t])\subset\phi(\Omega^+)\}$. If $t^*<\tau_+$, then near $t^*$,
  $\gamma$ lies in the open set $\phi(\operatorname{int}\hat G)$, where $\phi^{-1}\circ\gamma$ is a time-changed integral curve
  of $Y=-\nabla V_f$, which is $C^1$ near $\partial\Omega^+$; by (T1)–(T3) and [P, Lemma trap], $\phi^{-1}\circ\gamma$
  is in $\operatorname{int}\Omega^+$ on $(t_0,t^*+\eta)$, contradicting the definition of $t^*$. So $\gamma$ stays in
  $\phi(\Omega^+)$. If $\liminf\operatorname{dist}(\gamma,a_1)>0$, it stays in a compact subset of
  $\phi(\Omega^+)\setminus\{a_1\}\subset\mathbb C\setminus\mathcal Z_f$ without critical points, contradicting Lemma flow(b);
  so by Lemma sink it terminates at $a_1$. Likewise for $\Omega^-$ and the zero $a_0\in\phi(D(0,1))$.

Hence $\delta^+$ terminates at $a_1$ and $\delta^-$ at $a_0$. By (I3), $\sigma_L$, which reaches the circle $|z|=\rho_1$,
converges in ascending time to $m$; i.e. $\sigma_L$ "starts at $m$".

### 4.6 The maximum lies on the boundary of both basins
**Lemma 4.6.** $m\in\overline{B_f(a_0)}\cap\overline{B_f(a_1)}$.

*Proof.* Work in $v$-coordinates on $L=\{x_c-1\}\times[\pi-\frac12,\pi+\frac12]$ (left side of $Q$). Let $p_0$ be the
point where $\sigma_L$ leaves $Q$; it lies on the open left side, and $\sigma_L\cap L=\{p_0\}$: before $p_0$ (ascending
time) $\sigma_L$ is in $Q$ and the first contact with $L$ is an exit since $V_{f,x}<0$ there; after $p_0$ it is in
$\bar D(0,\rho_1)$ and never returns to $|z|=\rho_1$ by (I3). For $q\in L$ let $\gamma_q$ be the descending curve from
$q$. It cannot leave $Q$ through the closed left or right sides, and the top-left (bottom-left) corner already lies on
the bottom side of $\Omega^+$ (top side of $\Omega^-$). If $\gamma_q$ never leaves $Q$, then (compact, zero-free, one
critical point) it converges to $s_0$, so it is a terminal piece of $\sigma_L$ or $\sigma_R$ (Lemma saddle). It is not
in $\sigma_R$: in descending time $\sigma_R$ enters $Q$ at a point $p_R$ of the open right side and from $p_R$ to $s_0$
lies in $Q\cap\{x>x_s\}$ (Lemma 4.3), while $x(q)=x_c-1<x_s$; so $q$ would precede $p_R$ and $\gamma_q$ would reach
$p_R$ from inside $Q$, impossible because $\dot x=-V_{f,x}<0$ on the right side. So $q\in\sigma_L\cap L=\{p_0\}$.
Hence for $q\in L\setminus\{p_0\}$, $\gamma_q$ reaches the top or bottom side of $Q$, enters $\Omega^\pm$, and by (T6)
terminates at $a_1$ or $a_0$. The sets $L^\pm=\{q\in L:\gamma_q\text{ terminates at }a_{1}\text{ resp. }a_0\}
=L\cap\phi^{-1}(B_f(a_{1\text{ resp. }0}))$ are relatively open (basins are open: Lemma sink and continuous dependence),
disjoint, and cover $L\setminus\{p_0\}$. The connected set $\{x_c-1\}\times(y(p_0),\pi+\frac12]$ contains the top-left
corner, which is in $L^+$; so it lies in $L^+$. Likewise $\{x_c-1\}\times[\pi-\frac12,y(p_0))\subset L^-$. Thus $\phi(p_0)\in
\overline{B_f(a_1)}\cap\overline{B_f(a_0)}$. Finally, every point $p$ of $\sigma_L$ between $m$ and $\phi(p_0)$ is
$\Phi^{-T}(\phi(p_0))$ for some $T>0$, where $\Phi$ is the descending flow; $\Phi^{-T}$ is a homeomorphism between
neighbourhoods of $\phi(p_0)$ and $p$ (the arc avoids $\mathcal Z_f$), and it maps points of a basin into the same
basin. So $p\in\overline{B_f(a_1)}\cap\overline{B_f(a_0)}$, and letting $p\to m$ along $\sigma_L$ gives the claim. $\square$

(This replaces the Hartman–Grobman argument of [P, Lemma sides(b)], which would also do.)

### 4.7 Rotation and conclusion
For $k\in\mathbb Z$, $f_k(z):=f(\omega^kz)$ satisfies the hypothesis of G4, because $g(\omega^kz)=g(z)$ and
$|\omega^kz|=|z|$; and $U_{f_k}=U_f(\omega^k\cdot)$, so rotation by $\omega^k$ maps gradient curves, basins and critical points
of $U_{f_k}$ onto those of $U_f$. Let $a_k$ be the unique zero of $f$ in $\phi(D(2\pi ik,1))$ ($=\omega^k\phi(D(0,1))$).
Applying §§4.3–4.6 to $f_k$: the maximum of $U_{f_k}$ in $D_m$ is $\omega^{-k}m$ (uniqueness in $D_m$), the zeros found
are $\omega^{-k}a_k,\omega^{-k}a_{k+1}$, and so $m\in\overline{B_f(a_k)}\cap\overline{B_f(a_{k+1})}$ for every $k$. The
$a_k$, $0\le k<N$, are distinct (the disks $D(2\pi ik,1)$ are disjoint and $\phi$ is injective on
$\{-\pi<y<2\pi N-\pi\}$) and simple. On $|z|=Re^{2/N}$, $|g|\ge R^N(e^2-1)>\varepsilon$, so by Rouché $f$ has exactly $N$
zeros in $|z|<Re^{2/N}$: these are $a_0,\dots,a_{N-1}$, all in $Re^{-1/N}<|z|<Re^{1/N}$ — "the $N$ zeros near the circle".
Their basins are distinct and all contain $m$ in their closures, so $M_f(m)\ge N$. $\square$

**Verdict G4: VALID** (as stated, with $N_0=10^4$). Remark: every margin above is $\ge0.1\kappa\ge1/(40N)$ and every
error is $O(\eta)$, so the same proof works with tolerance $R^N\eta$ for any $\eta\le c/N$ (taking $D_m=\bar D(0,5\eta)$
and concluding $|m|<5\eta$ instead of $|m|<2^{-N}$); the exponentially small tolerance of the brief is not needed but is harmless.

## 5. Claim G5 (small-ball cost)

Let $\mathcal F_{N,R}=\{F\in H:\sup_{|z|\le R+\frac12}|F-g|\le\varepsilon\}$ (closed in $H$) and
$A_{N,R}=\{f:\exists\lambda\ne0,\ \lambda f\in\mathcal F_{N,R}\}=\bigcup_n\{f:\exists\lambda,\ \frac1n\le|\lambda|\le n,\ \lambda f\in\mathcal F_{N,R}\}$,
an $F_\sigma$ (each set is closed by compactness of the $\lambda$-annulus), hence Borel. With $\mu=1/\sqrt{N!}$ and
$\lambda=1/\mu$, $A_{N,R}\supset\{\sup_{|z|\le S}|f-\mu g|\le\beta\}$, $S=R+\frac12$, $\beta=\mu\varepsilon$. Note
$\mu g=\sum_kc_kz^k/\sqrt{k!}$ with $c_N=1$, $c_0=-R^N/\sqrt{N!}$, other $c_k=0$, and $|c_0|\le1$ since
$R^{2N}\le(N/9)^N\le N!$.

**Lemma 5.1 (small ball; as [BT, Lemma 4.1], re-proved).** Let $S>0$, $0<\beta\le1$, $|c_k|\le1$ with $c_k=0$ for $k>n$,
$\rho_k=S^k/\sqrt{k!}$, $K\ge n$ an integer with $\sum_{k>K}\rho_k\le\beta/(2\sqrt\pi)$, and
$\delta_k=\min\{1,\beta/(2(K+1)\rho_k)\}$. Then
$$\mathbb P\Big(\sup_{|z|\le S}\Big|f-\sum_kc_k\tfrac{z^k}{\sqrt{k!}}\Big|\le\beta\Big)\ge\tfrac12e^{-4(K+1)}\prod_{k\le K}\delta_k^2 .$$
*Proof.* The events $G_k=\{|\xi_k-c_k|\le\delta_k\}$ ($k\le K$) and $G_\infty=\{\sum_{k>K}|\xi_k|\rho_k\le\beta/2\}$ are
independent; on their intersection the sup is $\le\sum_{k\le K}\delta_k\rho_k+\beta/2\le\beta$. $\mathbb P(G_k)\ge
\delta_k^2e^{-(|c_k|+\delta_k)^2}\ge\delta_k^2e^{-4}$, and by Markov ($\mathbb E|\xi|=\sqrt\pi/2$)
$\mathbb P(G_\infty^c)\le\frac2\beta\frac{\sqrt\pi}2\sum_{k>K}\rho_k\le\frac12$. $\square$

Hence $-\log\mathbb P\le\log2+4(K+1)+2\sum_{k\le K}\big(\log(2(K+1))+\log^+(\rho_k/\beta)\big)$. I use
$\log k!\ge k\log(k/e)$, $\log N!\le N\log N-N+\frac12\log N+1$, and that $\rho_{k+1}/\rho_k=S/\sqrt{k+1}\le\frac12$ once
$k+1\ge4eS^2$ (then $\sum_{k>K}\rho_k\le2\rho_{K+1}$ and $\log\rho_{K+1}\le\frac{K+1}2\log\frac{eS^2}{K+1}\le-(K+1)\log2$).

**(a) $R=\sqrt N/3$.** $S^2\le N/8$ and $\max_k\log\rho_k\le\max_k\frac k2\log\frac{eS^2}k=\frac{S^2}2\le\frac N{16}$;
$\log\frac1\beta=N\log\frac2R+\log(100N)+\frac12\log N!\le N(\log6-\frac12)+\log(100N)+\frac14\log N+\frac12\le1.3N$
(for $N\ge N_0$). $K+1=2N$ satisfies $K+1\ge4eS^2$ and $(K+1)\log2\ge1.3N+\log(4\sqrt\pi)$, so the tail condition
holds, and
$$-\log\mathbb P(A_{N,R})\le\log2+8N+4N\big(\log(4N)+\tfrac N{16}+1.3N\big)\le6N^2 .$$

**(b) $R=\frac12$.** $S=1$, $\rho_k=1/\sqrt{k!}$, $\log\frac1\beta=N\log4+\log(100N)+\frac12\log N!$. Tail:
$2/\sqrt{(K+1)!}\le\beta/(2\sqrt\pi)$ follows from $(K+1-N)\log(N+1)\ge2(N\log4+\log(100N)+2)$, which holds for
$K+1=N+\lceil3N/\log N\rceil$. For $k\le N$, $\log(\rho_k/\beta)=\frac12(\log N!-\log k!)+N\log4+\log(100N)$; for $k>N$ it is
$\le N\log4+\log(100N)$. Since $\sum_{k=0}^N(\log N!-\log k!)=\sum_{j=1}^Nj\log j\le\int_1^{N+1}t\log t\,dt\le
\frac12N^2\log N-\frac14N^2+2N\log N$,
$$-\log\mathbb P(A_{N,R})\le\tfrac12N^2\log N-\tfrac14N^2+2(K+1)(N\log4+\log(100N))+O(N\log N)\le\tfrac12N^2\log N+4N^2$$
for $N\ge N_0$ ($2(K+1)N\log4\le2.78N^2(1+3/\log N)\le3.7N^2$).

For $1\le N<N_0$ Lemma 5.1 still gives a positive lower bound, so enlarging $C$ covers all $N\ge1$.
**Verdict G5: VALID** ($C=6$ and $C=4$ for $N\ge N_0$).

## 6. Claim G6 (lower bound) and which lower bound the method gives

**Proposition G6.** $\mathbb P^0\{M\ge N\}\ge e^{-CN^2}$ for all $N\ge1$; hence also $\ge e^{-\frac12N^2\log N-CN^2}$.

*Proof.* Let $N\ge N_0$, $R=\sqrt N/3$, $q=\frac{1+i}2$, $A'=T_q^{-1}(A_{N,R})$ (Borel; $\mathbb P(A')=\mathbb P(A_{N,R})\ge
e^{-6N^2}$ since $T_q$ preserves $\gamma$). Let $f\in A'\cap\mathcal P_0'$ and $\lambda\ne0$ with
$\lambda T_qf\in\mathcal F_{N,R}$. Since $U_{\lambda F}=U_F+\log|\lambda|$, the gradient flow, basins and maxima of
$\lambda T_qf$ are those of $T_qf$. G4 gives a local maximum $m'$ of $U_{T_qf}$ with $|m'|<2^{-N}$ and
$M_{T_qf}(m')\ge N$. By covariance $m=m'+q$ is a local maximum of $U_f$, $m\in Q_0$, and $M_f(m)\ge N$; as
$f\in\mathcal P_0$, $Y_N(f)\ge1$. So $\mathbb P^0\{M\ge N\}=3\pi\,\mathbb EY_N\ge3\pi\,\mathbb P(A')\ge e^{-6N^2}$. For
$1\le N<N_0$, monotonicity gives $\mathbb P^0\{M\ge N\}\ge\mathbb P^0\{M\ge N_0\}\ge e^{-6N_0^2}\ge e^{-6N_0^2N^2}$. $\square$

Checked: the Palm conversion is the definition (§0) with $Q_0$ and $\lambda_M=1/(3\pi)$; the event is Borel; the
maximum found lies in $Q_0=[0,1)^2$; the Borel version $\mathfrak M$ is evaluated only at $T_mf$ with $f\in\mathcal P_0$.
**Verdict G6: VALID.**

**Which lower bound is right for this method.** The method gives $\exp(-CN^2)$, and this is its correct output; the
bound $\exp(-\frac12N^2\log N-CN^2)$ is what it gives at $R=\frac12$ and is strictly weaker. Reason: with $R$ fixed,
the hypothesis of G4 forces $N$ zeros into a disk of bounded radius, an overcrowding event whose probability is
$\exp(-(\frac12+o(1))N^2\log N)$ (Krishnapur's overcrowding asymptotics), and the computation (b) pays exactly this
$\frac12N^2\log N$ through $\sum_{k\le N}\log(N!/k!)$. With $R=\sqrt N/3$ the $N$ zeros sit on a circle enclosing area
$\approx\pi N/9$, where the GEF already expects $\approx N/9$ zeros; the event is a constant-factor deviation of the
zero count, together with a hole of radius $\approx R$, both on area $\asymp N$, and such large deviations cost
$e^{-\Theta(R^4)}=e^{-\Theta(N^2)}$ (Sodin–Tsirelson; for the hole, $e^{-(e^2/4+o(1))R^4}$ by Nishry). Conversely the
method cannot give better than $e^{-cN^2}$: for every admissible $R\le\sqrt N/3$ the event forces $n(Re^{2/N})=N$ zeros
in $D(0,Re^{2/N})$, whose expected number is $R^2e^{4/N}\le N/9+o(N)$; for $R\asymp\sqrt N$ this is a large deviation at
scale $R^4\asymp N^2$, and for $R=o(\sqrt N)$ an overcrowding event, heuristically of cost $\ge\frac12N^2\log(N/R^2)$
(both statements quoted as heuristics, not used in any proof). So, for this construction, $e^{-\Theta(N^2)}$ is
sharp; whether $\mathbb P^0\{M\ge N\}$ itself decays like $e^{-\Theta(N^2)}$ is not decided by G1–G6 (the gap with G1 is large).

## 7. Numerics (evidence only; `code_blind_A/`, run with `nice -n 10`, at most 2 threads)

* `check_g4_margins.py` (40 s). Model quantities of §4 on fine grids, for $N\in\{10^4,10^5,10^6\}$ and 60 log-spaced
  $\kappa\in[\frac1{4N},\frac19]$. Worst values found versus the proved bounds: (B1) $\min\Re\Lambda'/\kappa=0.323$ ($\ge0.26$);
  (B2)/(T1) $|\partial_yV_g|/\kappa\ge0.176$ ($\ge0.161$); (B3) left $\max V_x/\kappa=-0.604$ ($\le-0.51$), right
  $\min V_x/\kappa=1.17$ ($\ge0.84$); (T2) $-0.646$ ($\le-0.51$); (T3) $0.78$ ($\ge0.5$); (T5) $\min|\nabla V_g|/\kappa=0.436$
  ($\ge0.148$); (I2) ratio $0.434$ ($\le0.45$); (L1) $\min|e^v-1|=0.632$ ($\ge0.28$). No violation.
* `star_sim.py` (minutes). $f=z^N-R^N+h$ for $N\in\{24,40\}$, $R\in\{\frac12,\sqrt N/3\}$, with $h$ either a random
  polynomial of degree $3N$ or a single monomial $c(z/S)^j$, $j\in\{1,2,N/2,N-1,N,N+1,2N\}$, and
  $\sup_{|z|\le R+\frac12}|h|\le(\eta N)R^N/N$ for $\eta N\in\{10^{-3},10^{-1},1,10\}$ (far above the proved tolerance).
  The script finds $m$ ($|w(m)|<1$), the $N$ saddles ($|w|>1$) and the $N$ zeros, and traces separatrices by RK4. In
  every case but one, each saddle's descending separatrices end at two consecutive zeros, all $N$ zeros are reached,
  and all $N$ inward ascending separatrices converge to $m$, so $M(m)\ge N$. The exception is $N=24$, $R=\frac12$,
  $h\propto z$, $\eta N=10$ (a linear perturbation of size $0.42R^N$), where the maximum moves to $|m|=0.35$
  ($|w(m)|=0.94$), only 8 of the 24 inward ascending separatrices reach $m$, and the star breaks (re-run confirmed).
  The construction is therefore robust far beyond what G4 needs.
* `g5_cost.py` (under 1 s). Exact value of the bound of Lemma 5.1 with the smallest admissible $K$:

  | $N$ | 100 | 1000 | 10000 | 30000 |
  |---|---|---|---|---|
  | $-\log P/N^2$, $R=\sqrt N/3$ | 3.66 | 2.83 | 2.69 | 2.67 |
  | $(-\log P-\frac12N^2\log N)/N^2$, $R=\frac12$ | 3.91 | 3.13 | 2.94 | 2.90 |

  consistent with the proved $6N^2$ and $\frac12N^2\log N+4N^2$.
* `mc_x2.py` (20 s). 40000 GEF samples; maxima counted as index $-1$ cells of $F$ on a $64\times64$ grid of $[0,1]^2$,
  checked against a $160\times160$ grid on the first 2000 samples (no difference). Raw output: distribution of $X$
  $\{0:35820,\ 1:4175,\ 2:4,\ 4:1\}$, saddles $0.4225$ per sample (exact $4/(3\pi)=0.4244$). The sample with $X=4$
  has $X=2$ on a $600\times600$ grid (a coarse-grid artifact); after correcting it, $\mathbb EX\approx0.1046\pm0.0015$
  (exact $1/(3\pi)=0.1061$), $\mathbb EX^2\approx0.1049$, $\max X=2$.

## 8. Literature check: is any tail bound for $M$ known?

No. What I found:
* NSV (GAFA 2007, arXiv:math/0510654), §12.3: defines $M$, expects mean 8, asks for the decay of its tails, and suggests
  that "some lower bound can be extracted from the analysis of perturbations of the polynomial $z^n-1$ similar to the
  one we did in Section 9". No bound is stated. G4–G6 carry out exactly this suggestion (with $z^N-R^N$, $R\asymp\sqrt N$).
* Nazarov–Sodin, ICM 2010 survey (arXiv:1003.4237), §2.2.3 "Comments and questions": repeats the expectation that
  the mean of $M$ is 8; tails are not discussed.
* Abreu, "Local maxima of white noise spectrograms and Gaussian entire functions", J. Fourier Anal. Appl. 28 (2022)
  (arXiv:2210.06721): intensities $\frac1{3\pi}$, $\frac4{3\pi}$ of maxima and saddles, the mean 8 as a heuristic
  identity (Remark 6 says it remains to be shown); no tails.
* "Local repulsion between zeros and critical points of the Gaussian Entire Function", arXiv:2510.06821 (2025): second
  factorial moments of critical-point counts on small disks (used in §2 as a second route to G3); nothing on basins.
* Gass–Stecconi, "The number of critical points of a Gaussian field: finiteness of moments" (PTRF 2024): used for G3.
* "Distinct neighbours of Gaussian entire function basins have mean strictly below eight thirds", Zenodo
  10.5281/zenodo.25026503 (2026-12-09): about $\mathbb EN_z$; its abstract says that no neighbour-count tail or
  maximum-degree law is asserted.
* In the verified material of this repository: [P] proves $\mathbb E^0M<8$ (while the Palm mean of the number of
  boundary curves ending at a maximum is exactly 8) and no tail bound; the N067 sheet says "No upper bound is known",
  records the heuristic lower bound $e^{-Cm^2}$ (unverified), and reports that none of the 11 works citing Abreu (2022)
  in OpenAlex (as of 2026-12-06) treats the tails of $M$; the two-sided tail bounds of [BT] concern $N_z$ (N066), not $M$.

Searches: three web searches (on the number of basins meeting at a local maximum of the GEF potential and its tails;
on gravitational allocation, basins and critical points of the GEF; on moments of the number of critical points of
Gaussian fields), arXiv API queries (allocation AND Gaussian AND entire; basins AND Gaussian AND entire; maxima AND
Gaussian AND entire AND zeros), and the references of the papers above. My own OpenAlex citation search failed (rate
limit), so for citing works I rely on the sheet's check of 2026-12-06. So G1 and G6 would be, as far as I can tell, the
first tail bounds for $M$.

## 9. Verdicts and weakest points

| Claim | Verdict | What the proof rests on |
|---|---|---|
| G1 | **VALID** | G2, G3, NSV Thm 1.4 (outer probability), [P] Palm framework (Thm A3, Lemmas meas, Nmeas) |
| G2 | **VALID** ($c=1$) | NSV Thm 1.2 (all basins have area $\pi$) |
| G3 | **VALID** | Gass–Stecconi Thm 1.1 with $p=d=2$ (hypotheses checked); second route via arXiv:2510.06821, (1.9) |
| G4 | **VALID** (as stated, $N_0=10^4$) | [P] toolkit (flow, sink, saddle, trap, maximum disk), Lemmas 4.3 and 4.6 here |
| G5 | **VALID** ($6N^2$ for $R=\sqrt N/3$; $\frac12N^2\log N+4N^2$ for $R=\frac12$; $N\ge N_0$) | Lemma 5.1 (elementary) |
| G6 | **VALID** | G4, G5, Palm framework; the method's right output is $e^{-CN^2}$ (§6) |

Weakest points of my own proofs:
1. G1 imports two theorems I did not re-prove: NSV Thm 1.4 (long, with the event's measurability not addressed in
   [NSV]; I use outer probability, as [P] does) and Gass–Stecconi Thm 1.1 (I checked its hypotheses and the
   localisation step of its proof, not the whole proof). The constant in G1 involves $\mathbb EX^2$, which is not computed.
2. G4 consists of many explicit but crude inequalities (§4.2–§4.5); the ones most exposed to arithmetic slips are the
   perturbation bound (L3) (it needs $|e^v-1|\ge0.28$ on $\hat G'$ and Cauchy estimates on radius $\frac14$ inside
   $|z|\le R+\frac12$) and the annulus estimate (I2). They are cross-checked numerically for the model only, not for
   the perturbation terms. $N_0=10^4$ is not optimised, and G4 is not proved for smaller $N$ (numerics suggest it holds
   at $N=24,40$).
3. Lemma 4.6 (the maximum lies on the boundary of both basins) is a topological argument specific to the box
   geometry; it uses that $\sigma_L$ crosses the left side of the box exactly once and that a descending curve staying
   in the box cannot reach its right side. [P, Lemma sides(b)] (Hartman–Grobman) gives the same conclusion.
4. Measurability relies on [P]: the Borel version $\mathfrak M$ of $M$ (Lemma Nmeas) and the full-measure Borel subset
   $\mathcal P_0'$ of $\mathcal P_0$; the event $A_N$ of G1 is Borel only through $Y_N$.
5. The discussion of which lower bound is right for the method (§6) quotes large-deviation and overcrowding asymptotics
   for zero counts as heuristics; it is not used in any proof.

Completed 2026-12-21 01:56 PST.

