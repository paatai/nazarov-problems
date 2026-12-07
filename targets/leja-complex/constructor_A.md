STATUS: in progress (2026-12-07 20:05 UTC) — v1: §1–§3 written (Lemmas 1–2, Theorem A); §4–§8 pending.

# N162 — constructor A: Möbius transfer of the Andrievskii–Nazarov Key Lemma to circles

Author: Curated by Paata Ivanisvili. Constructor A, first pass (2026-12-07). Target: `NOTE.md`, problem (P) and partial targets (T1), (T2).
Mechanism: a complex substitute for the AN Key Lemma on a concrete class beyond the disc. The AN ratio is covariant under Möbius maps
with an explicit, **one-signed** distortion factor. Sending the antipode of the base point to infinity makes the factor at most 1.

## 1. Notation and imported facts

$y=(y_0,\dots,y_q)$ distinct points of $\mathbb C$, $q\ge1$. A *switching sequence* is $\mathbf n=(0=n_0<n_1<\dots<n_m=q)$;
$$R_{\mathbf n}(y)=\frac{\prod_{l=0}^{m-1}\prod_{n_l\le j<n_{l+1}}|y_{n_{l+1}}-y_j|}{\prod_{j=1}^q|y_0-y_j|},\qquad
I_\tau(y)=\min_{\mathbf n}\tau^{-m(\mathbf n)}R_{\mathbf n}(y).$$
$I_\tau$ is invariant under similarities $z\mapsto az+b$ ($a\ne0$): numerator and denominator both have $q$ factors.

Imported facts (hypotheses checked):
- **(R1)** [AN §3, lines 228–271]. Let $K\subset\mathbb C$ be compact, $(x_j)_{j<n}$ $\tau$-Leja in $K$, $0\le k\le n-1$, $x\in K\setminus\{x_k,\dots,x_{n-1}\}$.
  Then $|L_{k,n}(x)|\le I_\tau(x_k,x_{k+1},\dots,x_{n-1},x)$. Proof (re-checked; no real structure is used): with $x_n:=x$,
  $|L_{k,n}(x)|=\prod_{j<n}|x_n-x_j|\,/\prod_{j\le n,j\ne k}|x_k-x_j|$. For $k=n_0<\dots<n_m=n$, applying the $\tau$-Leja property at the indices
  $n_{m-1},\dots,n_1,n_0$ (for $n_0=k=0$ the step is $1\le\tau^{-1}$) gives
  $\prod_{j<n}|x_n-x_j|\le\tau^{-m}\prod_{j<k}|x_k-x_j|\prod_{l<m}\prod_{n_l\le j<n_{l+1}}|x_{n_{l+1}}-x_j|$. Divide; $\prod_{j<k}|x_k-x_j|$ cancels.
- **(R2)** Separation Lemma [AN Lemma 1, lines 325–347]. If $K\subset\mathbb C$ is regular and $(x_j)_{j<n}$ is $\tau$-Leja, then
  $|x_i-x_j|\ge\Delta:=\tau\delta e^{-nG(\delta)}$ for all $i\ne j<n$ and all $\delta>0$. (Bernstein–Walsh on $|z-x_k|\le2\delta$, Cauchy estimate for
  $p'$ on $|z-x_k|\le\delta$, and $\Delta\le\delta$; valid in $\mathbb C$.)
- **(KL$_\mathbb R(\kappa)$)** Real Key Lemma with exponent $\kappa=\kappa(\tau)$. Let $t_0,\dots,t_q\in\mathbb R$ be distinct, $D\ge\Delta>0$,
  $|t_j-t_0|\le D$ for $1\le j\le q$ and $|t_j-t_0|\ge\Delta$ for $1\le j\le q-1$. Then $I_\tau(t)\le\frac2{\tau^2}(D/\Delta)^{\kappa}$.
  Valid exponents: $\kappa_{AN}(\tau)=\frac98+\frac2\lambda\log\frac1\tau$ [AN Lemma 2, refereed]; $\gamma_\tau=\gamma^\star+\frac2\lambda\log\frac1\tau$,
  $\gamma^\star\approx0.6304$ [Pouchol, arXiv:2607.01836, Lemma 2.1, stated for $q\ge2$, unrefereed; for $q=1$, $I_\tau=\tau^{-1}\le2\tau^{-2}$].
  Every statement below holds with any valid $\kappa$; the [proved] tag refers to $\kappa=\kappa_{AN}$, the $\gamma_\tau$ versions are
  [conditional on Pouchol Lemma 2.1].

## 2. Möbius covariance of the AN ratio

**Lemma 1 (exact bookkeeping).** Let $\varphi$ be a Möbius map, finite at $y_0,\dots,y_q$. Then for every switching sequence $\mathbf n$,
$$R_{\mathbf n}(y)=R_{\mathbf n}(\varphi(y))\prod_{i=1}^q\Big(\frac{|\varphi'(y_0)|}{|\varphi'(y_i)|}\Big)^{e_i/2},\qquad
e_i=\begin{cases}n_l-n_{l-1},& i=n_l,\ 1\le l\le m-1,\\ n_m-n_{m-1}-1,& i=q,\\ 0,&\text{otherwise,}\end{cases}$$
so that $e_i\in\mathbb Z_{\ge0}$ and $\sum_{i\ge1}e_i=q-1$.

*Proof.* For $\varphi(z)=\frac{az+b}{cz+d}$: $\varphi(z)-\varphi(w)=\frac{(ad-bc)(z-w)}{(cz+d)(cw+d)}$ and $\varphi'(z)=\frac{ad-bc}{(cz+d)^2}$, hence
$$|z-w|=|\varphi(z)-\varphi(w)|\,|\varphi'(z)|^{-1/2}|\varphi'(w)|^{-1/2}.\tag{2.1}$$
Apply (2.1) to every factor of $R_{\mathbf n}(y)$. The point $y_i$ then contributes $|\varphi'(y_i)|^{-(\mu_N(i)-\mu_D(i))/2}$, where $\mu_N(i)$ and
$\mu_D(i)$ count the factors containing $y_i$ in the numerator and in the denominator. In the numerator every $j\in[0,q)$ occurs once as the
subtracted point ($[n_l,n_{l+1})$ partition $[0,q)$), and $y_{n_{l+1}}$ occurs $n_{l+1}-n_l$ times as reference point; in the denominator $y_0$
occurs $q$ times and each $y_i$, $i\ge1$, once. Hence $\mu_N(0)-\mu_D(0)=1-q$; for $i=n_l$, $1\le l\le m-1$: $1+(n_l-n_{l-1})-1$; for $i=q$:
$0+(q-n_{m-1})-1$; for other $i\ge1$: $1-1=0$. These are the $e_i$; $\sum_{i\ge1}e_i=(n_{m-1}-n_0)+(q-n_{m-1}-1)=q-1$, so
$|\varphi'(y_0)|^{-(1-q)/2}=\prod_{i\ge1}|\varphi'(y_0)|^{e_i/2}$, which gives the formula. $\square$ [proved]

**Lemma 2 (antipodal transfer).** Let $S=\{|z-c|=r\}$, $y_0,\dots,y_q\in S$ distinct, $p\in S\setminus\{y_0,\dots,y_q\}$, and $\varphi$ a Möbius map
with $\varphi(p)=\infty$ and $\varphi(S\setminus\{p\})\subset\mathbb R$. Then for every $\mathbf n$
$$R_{\mathbf n}(y)=R_{\mathbf n}(\varphi(y))\prod_{i=1}^q\Big(\frac{|y_i-p|}{|y_0-p|}\Big)^{e_i}\le R_{\mathbf n}(\varphi(y))\Big(\frac{2r}{|y_0-p|}\Big)^{q-1},
\qquad I_\tau(y)\le\Big(\frac{2r}{|y_0-p|}\Big)^{q-1}I_\tau(\varphi(y)).$$
If $p=y_0^*:=2c-y_0$ (the antipode), then $R_{\mathbf n}(y)\le R_{\mathbf n}(\varphi(y))$ for every $\mathbf n$ and $I_\tau(y)\le I_\tau(\varphi(y))$.
Such $\varphi$ exist: $\varphi(z)=i\frac{1+w}{1-w}$, $w=\frac{z-c}{p-c}$, maps $S\setminus\{p\}$ onto $\mathbb R$ (for $w=e^{it}$ it equals $-\cot\frac t2$).

*Proof.* A Möbius map with finite pole $p$ is $\varphi(z)=A+B/(z-p)$ with $B\ne0$, so $|\varphi'(z)|=|B|/|z-p|^2$ and
$|\varphi'(y_0)|/|\varphi'(y_i)|=|y_i-p|^2/|y_0-p|^2$. Insert this into Lemma 1, and use $e_i\ge0$, $|y_i-p|\le2r$, $\sum e_i=q-1$. The
$\tau^{-m}$ prefactor does not depend on the points, so the inequality passes to the minimum over $\mathbf n$. For $p=y_0^*$, $|y_0-p|=2r$. $\square$ [proved]

*Checks.* [numerical] `code_A/ikey.py` computes $I_\tau$ exactly by an $O(q^2)$ dynamic programme. It reproduces
$I_1(0,1,-2,4,\dots)=(3/2)^{q-1}$ (Pouchol, Remark 2.1) to $10^{-12}$. Over 2000 random circle configurations ($q\le40$,
$\tau\in\{1,0.9,0.5\}$, clustered and spread points, random centre and radius), $\max[\log I_\tau(y)-\log I_\tau(\varphi(y))]=-8\cdot10^{-8}<0$.

*Remark.* Lemma 1 is an identity for every Möbius map. Only the sign $e_i\ge0$ ($i\ge1$) and the choice of the pole make the factor one-signed.
That sign is the structural fact that replaces the order of $\mathbb R$. For a general conformal map, (2.1) holds only up to a factor
$1+O(|Sf|\,|z-w|^2)$ ($Sf$ the Schwarzian), and the errors accumulate over $\asymp q$ factors (see §7).

## 3. Theorem A: antipode-free subsets of circles

For compact $K\subset S$ let $d^*(K):=\min_{x\in K}\operatorname{dist}(x^*,K)$, where $x^*=2c-x$. If $K$ lies in a closed arc of angular length $\Theta<\pi$,
then $d^*(K)\ge2r\cos(\Theta/2)>0$ (the antipode of $x\in K$ is at angular distance $\ge\pi-\Theta$ from $K$).

**Theorem A.** Let $K\subset S$ be a regular compact set with $d^*(K)>0$. Let $\tau\in(0,1]$, $\kappa$ a valid real Key Lemma exponent,
$(x_j)$ a $\tau$-Leja sequence in $K$, $n\ge2$ and $\delta>0$. Then
$$\Lambda_n\le\frac{2n}{\tau^2}\Big[\frac{2r\operatorname{diam}(K)}{d^*(K)}\cdot\frac{e^{nG(\delta)}}{\tau\delta}\Big]^{\kappa}.$$
If $K$ lies in an arc of angular length $\Theta<\pi$, then $\frac{2r\operatorname{diam}K}{d^*(K)}\le\frac{\operatorname{diam}K}{\cos(\Theta/2)}$, so
$\Lambda_n\le\frac{2n}{\tau^2}\big[\frac{\operatorname{diam}K}{\cos(\Theta/2)}\frac{e^{nG(\delta)}}{\tau\delta}\big]^{\kappa}$. As $r\to\infty$ with $K$ fixed in size, $\cos(\Theta/2)\to1$ and this
recovers [AN, Thm 2] (with $\kappa_{AN}$).

*Proof.* Let $\Delta=\tau\delta e^{-nG(\delta)}$. Fix $0\le k\le n-2$ and $x\in K\setminus\{x_0,\dots,x_{n-1}\}$. Put $q=n-k\ge2$, $y_i=x_{k+i}$ ($0\le i\le q-1$),
$y_q=x$. These points are distinct by (R2). Let $p=y_0^*$. Since $\operatorname{dist}(p,K)\ge d^*>0$, $p\notin\{y_i\}$. Let $\varphi$ be as in Lemma 2
(pole $p$), $t_i=\varphi(y_i)\in\mathbb R$ (distinct, since $\varphi$ is injective). By Lemma 2, $I_\tau(y)\le I_\tau(t)$. Write $\varphi(z)=A+B/(z-p)$, so
$|t_i-t_0|=|B|\,|y_i-y_0|/(|y_i-p|\,|y_0-p|)$ with $|y_0-p|=2r$. For $1\le i\le q$: $|y_i-y_0|\le\operatorname{diam}K$ and $|y_i-p|\ge d^*$, so
$|t_i-t_0|\le D':=|B|\operatorname{diam}K/(2rd^*)$. For $1\le i\le q-1$: $|y_i-y_0|\ge\Delta$ by (R2) and $|y_i-p|\le2r$, so
$|t_i-t_0|\ge\Delta':=|B|\Delta/(4r^2)$. Also $D'\ge|t_1-t_0|\ge\Delta'$. By (KL$_\mathbb R(\kappa)$),
$$|L_{k,n}(x)|\overset{(R1)}\le I_\tau(y)\le I_\tau(t)\le\frac2{\tau^2}\Big(\frac{D'}{\Delta'}\Big)^\kappa=\frac2{\tau^2}\Big(\frac{2r\operatorname{diam}K}{d^*\Delta}\Big)^\kappa=:\frac2{\tau^2}B_n^\kappa .$$
For $x\in\{x_0,\dots,x_{n-1}\}$, $|L_{k,n}(x)|\in\{0,1\}$. For $k=n-1$, $|L_{n-1,n}(x)|=\prod_{j<n-1}|x-x_j|/\prod_{j<n-1}|x_{n-1}-x_j|\le\tau^{-1}$ by the $\tau$-Leja property.
Since $\Delta\le|x_0-x_1|\le\operatorname{diam}K\le2r\operatorname{diam}K/d^*$ (because $d^*\le2r$), we have $B_n\ge1$, and $\frac2{\tau^2}B_n^\kappa\ge\max(1,\tau^{-1})$. Hence
$\Lambda_n\le\sup_x\sum_{k<n}|L_{k,n}(x)|\le\tau^{-1}+(n-1)\frac2{\tau^2}B_n^\kappa\le\frac{2n}{\tau^2}B_n^\kappa$. For the arc case, $\operatorname{diam}K\le2r\sin(\Theta/2)$ and
$d^*\ge2r\cos(\Theta/2)$, so $2r\operatorname{diam}K/d^*\le\operatorname{diam}K/\cos(\Theta/2)$ (using the first bound for $\operatorname{diam}K$ only inside $d^*$'s ratio:
$2r\operatorname{diam}K/d^*\le2r\operatorname{diam}K/(2r\cos(\Theta/2))$). $\square$ [proved, with $\kappa=\kappa_{AN}$]

**Corollary A1 (uniformly perfect antipode-free subsets of circles).** If moreover $G(\delta)\le M\delta^\beta$ for $0<\delta\le\delta_0$, then with
$\delta=n^{-1/\beta}$ (for $n\ge\delta_0^{-\beta}$): $\Lambda_n\le\frac{2}{\tau^2}\big[\frac{2r\operatorname{diam}K\,e^M}{d^*\tau}\big]^\kappa n^{1+\kappa/\beta}$. [proved]

**Lemma 3 (Green function of a circular arc).** Let $A\subsetneq S$ be a closed arc. Then there are $C,\delta_0>0$ with $G_A(\delta)\le C\delta^{1/2}$ for
$\delta\le\delta_0$.

*Proof.* Let $M$ be a Möbius map with $M(\mathbb R\cup\{\infty\})=S$ and $M([-1,1])=A$. Then $w^*:=M^{-1}(\infty)$ is a finite point of
$\mathbb R\setminus[-1,1]$: $M(\infty)$ lies on $S$, hence is finite, and $M(\infty)\notin A$. By conformal invariance, $g_A(z)=g(M^{-1}z,w^*)$, where
$g(\cdot,w^*)$ is the Green function of $\overline{\mathbb C}\setminus[-1,1]$ with pole $w^*$. With $J(\zeta)=\frac12(\zeta+\zeta^{-1})$ mapping $\{|\zeta|>1\}$ onto
$\overline{\mathbb C}\setminus[-1,1]$, and $\zeta^*=J^{-1}(w^*)\in\mathbb R$, $|\zeta^*|>1$, we get $g(w,w^*)=h(J^{-1}w)$ with
$h(\zeta)=\log\big|\frac{1-\bar\zeta^*\zeta}{\zeta-\zeta^*}\big|$. The function $h$ is harmonic in $\{1<|\zeta|<(1+|\zeta^*|)/2\}$, continuous up to $|\zeta|=1$, and vanishes
there; hence $h(\zeta)\le C_1(|\zeta|-1)$ for $1\le|\zeta|\le\rho_1:=(1+3|\zeta^*|)/4$ (smoothness up to the circle). Next, $|J^{-1}(w)|-1\le e^{g_{[-1,1]}(w)}-1$ and
$g_{[-1,1]}(w)\le C_2\operatorname{dist}(w,[-1,1])^{1/2}$ for $\operatorname{dist}\le1$ (explicit $g_{[-1,1]}(w)=\log|w+\sqrt{w^2-1}|$). Finally $M^{-1}$ is Lipschitz on the
$\delta_1$-neighbourhood of $A$, where $\delta_1=\frac12\operatorname{dist}(M(\infty),A)>0$ (the only pole of $M^{-1}$ is $M(\infty)$). Combining these for
$\operatorname{dist}(z,A)\le2\delta\le2\delta_0$ small gives $g_A(z)\le C\delta^{1/2}$. $\square$ [proved; standard ingredients]

**Corollary A2 (circular arcs shorter than a semicircle).** For the closed arc $A_\alpha=\{c+re^{i\theta}:|\theta-\theta_c|\le\alpha\}$ with $\alpha<\pi/2$, and
any $\tau$-Leja sequence: $\Lambda_n\le C(\alpha,r,\tau)\,n^{1+2\kappa}$. In particular $\Lambda_n=O(n^{13/4})$ for Leja sequences ($\kappa_{AN}(1)=9/8$), and
$O(n^{1+2\gamma^\star})=O(n^{2.261})$ [conditional on Pouchol Lemma 2.1]. The same holds for finite unions of closed arcs, and for
uniformly perfect compact subsets, of such an arc, with $1+\kappa/\beta$. [proved]
