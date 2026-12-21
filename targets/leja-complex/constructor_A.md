STATUS: v2 final for this pass (2026-12-07 20:55 UTC) — §1–§9 complete: Lemmas 1–3, Prop. 4.1, Theorems A, B, C [proved]; numerics §6 (incl. Thm C check); missing lemma §7. Unaudited.

# N162 — constructor A: Möbius transfer of the Andrievskii–Nazarov Key Lemma; circles and discs

Author: Curated by Paata Ivanisvili. Constructor A, first pass (2026-12-07). Target: `NOTE.md`, problem (P) and partial targets (T1), (T2), (T5).

## 0. Summary

Mechanism. The AN ratio $R_{\mathbf n}$ is covariant under Möbius maps, and the distortion factor has an exact, **one-signed** form
(Lemma 1). For points on a circle, put the pole at the antipode of the base point. The circle then becomes a line and the factor is $\le1$
(Lemma 2). After that, the real Key Lemma applies verbatim. No new real-variable input is needed.

| # | statement | class | tag |
|---|---|---|---|
| Lemma 1 | $R_{\mathbf n}(y)=R_{\mathbf n}(\varphi y)\prod_{i\ge1}(\lvert\varphi'(y_0)\rvert/\lvert\varphi'(y_i)\rvert)^{e_i/2}$ with $e_i\ge0$, $\sum e_i=q-1$ | all Möbius $\varphi$ | [proved] |
| Lemma 2 | $I_\tau(y)\le I_\tau(\varphi y)$ for the antipodal Cayley map | points on a circle | [proved] |
| Thm A | $\Lambda_n\le\frac{2n}{\tau^2}\big[\frac{2r\,\mathrm{diam}K}{d^*(K)}\frac{e^{nG(\delta)}}{\tau\delta}\big]^{\kappa}$, exactly the AN exponent | antipode-free $K\subset$ circle (e.g. arcs $<$ semicircle) | [proved] |
| Cor A2 | $\Lambda_n=O(n^{1+2\kappa})$: $O(n^{13/4})$ for Leja; $O(n^{2.261})$ with Pouchol's exponent | circular arcs of angle $<\pi$ | [proved] / [conditional on Pouchol L2.1] |
| Prop 4.1 | separated complex Key Lemma, $I_\tau\le\frac{2.6}{\tau^2}(17\pi D^2/\Delta^2)^{\kappa}$ | configurations on a circle | [proved] |
| Thm B | $\Lambda_n\le\frac{2.6n}{\tau^2}\big[\sqrt{17\pi}\,\mathrm{diam}K\frac{e^{nG(\delta)}}{\tau\delta}\big]^{2\kappa}$ | every regular compact subset of a circle; $\tau$-Leja on $\mathbb T$ | [proved] |
| Thm C | $\Lambda_n\le(1+\Lambda'_{n-1})^{1+\frac{4\lvert a\rvert}{1-\lvert a\rvert^2}}+\frac{1+\lvert a\rvert}{1-\lvert a\rvert}\Lambda'_{n-1}=O(n^{A(a)})$ | Leja on $\mathbb T\subset K\subset\overline{\mathbb D}$, any $x_0=a\in\mathbb D$ | [proved] |
| Prop 7.4 | golden rotation on $\mathbb T$ with $y_0=0$: $D/\Delta=1$ but $I_1\approx q^{0.9}$ | AN-form complex Key Lemma fails | identity [proved], growth [numerical] |
| §7 | **missing lemma CKL$_{\rm sep}$** (mutually separated configurations); open beyond lines and circles | general $K\subset\mathbb C$ | open |

Novelty (not audited). The literature checked in `NOTE.md` §3 has no polynomial bound for the following cases. It has
Leja on $\mathbb T$ / $\overline{\mathbb D}$ only with $x_0\in\mathbb T$, $\tau=1$; for general $K$ it has subexponential bounds (Totik) and pseudo-Leja results
without polynomial rates.
- (i) $\tau$-Leja, $\tau<1$, on $\mathbb T$.
- (ii) Leja or $\tau$-Leja on circular arcs, unions of arcs, or Cantor subsets of circles.
- (iii) Leja on $\overline{\mathbb D}$ (or an annulus, or $\mathbb T\cup\{a\}$) with $x_0\in\mathbb D\setminus\{0\}$.

## 1. Notation and imported facts

$y=(y_0,\dots,y_q)$ are distinct points of $\mathbb C$, $q\ge1$. A *switching sequence* is $\mathbf n=(0=n_0<n_1<\dots<n_m=q)$, and
$$R_{\mathbf n}(y)=\frac{\prod_{l=0}^{m-1}\prod_{n_l\le j<n_{l+1}}|y_{n_{l+1}}-y_j|}{\prod_{j=1}^q|y_0-y_j|},\qquad
I_\tau(y)=\min_{\mathbf n}\tau^{-m(\mathbf n)}R_{\mathbf n}(y).$$
$I_\tau$ is invariant under similarities $z\mapsto az+b$ ($a\ne0$), since numerator and denominator both have $q$ factors.

Imported facts (hypotheses checked against the TeX source):
- **(R1)** [AN §3, TeX lines 228–271]. Let $K\subset\mathbb C$ be compact, $(x_j)_{j<n}$ $\tau$-Leja in $K$, $0\le k\le n-1$ and $x\in K\setminus\{x_k,\dots,x_{n-1}\}$.
  Then $|L_{k,n}(x)|\le I_\tau(x_k,\dots,x_{n-1},x)$.
  - Proof (re-checked; no real structure is used). Put $x_n:=x$. Then $|L_{k,n}(x)|=\prod_{j<n}|x_n-x_j|/\prod_{j\le n,\,j\ne k}|x_k-x_j|$.
  - For $k=n_0<\dots<n_m=n$, apply the $\tau$-Leja property at $n_{m-1},\dots,n_0$ (for $n_0=k=0$ the step is the trivial $1\le\tau^{-1}$). This gives
    $\prod_{j<n}|x_n-x_j|\le\tau^{-m}\prod_{j<k}|x_k-x_j|\prod_{l<m}\prod_{n_l\le j<n_{l+1}}|x_{n_{l+1}}-x_j|$.
  - Divide; the factor $\prod_{j<k}|x_k-x_j|$ cancels.
- **(R2)** Separation Lemma [AN Lemma 1, lines 299–347]. If $K\subset\mathbb C$ is regular and $(x_j)_{j<n}$ is $\tau$-Leja, then
  $|x_i-x_j|\ge\Delta:=\tau\delta e^{-nG(\delta)}$ for all $i\ne j<n$ and every $\delta>0$. The proof uses Bernstein–Walsh on $|z-x_k|\le2\delta$ and the
  Cauchy estimate on $|z-x_k|\le\delta$, so it is valid in $\mathbb C$. Note $\Delta\le\min_{i\ne j}|x_i-x_j|$.
- **KL$_\mathbb R(\kappa)$**, the real Key Lemma [AN Lemma 2, lines 309–320].
  - Statement: let $t_0,\dots,t_q\in\mathbb R$ be distinct, $D\ge\Delta>0$, with $|t_j-t_0|\le D$ for $1\le j\le q$ and $|t_j-t_0|\ge\Delta$ for $1\le j\le q-1$.
    Then $I_\tau(t)\le\frac2{\tau^2}(D/\Delta)^{\kappa}$.
  - Valid exponents:
    - $\kappa=\kappa_{AN}(\tau)=\frac98+\frac2\lambda\log\frac1\tau$, where $\lambda=0.24566\ldots$ is the root of $e^{e^\lambda}(e^\lambda-1)=1$ [AN, refereed].
    - $\kappa=\gamma_\tau=\gamma^\star+\frac2\lambda\log\frac1\tau$, $\gamma^\star\approx0.6304$ [Pouchol, arXiv:2607.01836, Lemma 2.1, unrefereed]. It is stated for
      $q\ge2$; for $q=1$, $I_\tau=\tau^{-1}\le2\tau^{-2}$ trivially.
  - Everything below holds with any valid $\kappa$. **[proved]** refers to $\kappa_{AN}$; numerical exponents with $\gamma_\tau$ are [conditional on Pouchol L2.1].

## 2. Möbius covariance of the AN ratio

**Lemma 1 (exact bookkeeping).** Let $\varphi$ be a Möbius map, finite at $y_0,\dots,y_q$. Then for every switching sequence $\mathbf n$,
$$R_{\mathbf n}(y)=R_{\mathbf n}(\varphi(y))\prod_{i=1}^q\Big(\frac{|\varphi'(y_0)|}{|\varphi'(y_i)|}\Big)^{e_i/2},\qquad
e_i=\begin{cases}n_l-n_{l-1},& i=n_l,\ 1\le l\le m-1,\\ n_m-n_{m-1}-1,& i=q,\\ 0,&\text{otherwise,}\end{cases}$$
so $e_i\in\mathbb Z_{\ge0}$ and $\sum_{i\ge1}e_i=q-1$.

*Proof.* For $\varphi(z)=\frac{az+b}{cz+d}$ we have $\varphi(z)-\varphi(w)=\frac{(ad-bc)(z-w)}{(cz+d)(cw+d)}$ and $\varphi'(z)=\frac{ad-bc}{(cz+d)^2}$. Hence
$$|z-w|=|\varphi(z)-\varphi(w)|\,|\varphi'(z)|^{-1/2}|\varphi'(w)|^{-1/2}.\tag{2.1}$$
Apply (2.1) to every factor of $R_{\mathbf n}(y)$. Then $y_i$ contributes $|\varphi'(y_i)|^{-(\mu_N(i)-\mu_D(i))/2}$, where $\mu_N(i)$ and $\mu_D(i)$ count the factors
containing $y_i$ in the numerator and in the denominator.
- Numerator: every $j\in[0,q)$ occurs once as the subtracted point, because the blocks $[n_l,n_{l+1})$ partition $[0,q)$. The reference point $y_{n_{l+1}}$
  occurs $n_{l+1}-n_l$ times.
- Denominator: $y_0$ occurs $q$ times, and each $y_i$, $i\ge1$, occurs once.

Hence $\mu_N-\mu_D$ equals:
- $1-q$ at $i=0$;
- $1+(n_l-n_{l-1})-1$ at $i=n_l$, $1\le l\le m-1$;
- $(q-n_{m-1})-1$ at $i=q$;
- $0$ at every other $i\ge1$.

These are the $e_i$, and $\sum_{i\ge1}e_i=(n_{m-1}-n_0)+(q-n_{m-1}-1)=q-1$, so $|\varphi'(y_0)|^{(q-1)/2}=\prod_{i\ge1}|\varphi'(y_0)|^{e_i/2}$. $\square$ [proved]

**Lemma 2 (antipodal transfer).** Let $S=\{|z-c|=r\}$, let $y_0,\dots,y_q\in S$ be distinct, let $p\in S\setminus\{y_i\}$, and let $\varphi$ be a Möbius map with
$\varphi(p)=\infty$ and $\varphi(S\setminus\{p\})\subset\mathbb R$. Then for every $\mathbf n$,
$$R_{\mathbf n}(y)=R_{\mathbf n}(\varphi(y))\prod_{i=1}^q\Big(\frac{|y_i-p|}{|y_0-p|}\Big)^{e_i}\le\Big(\frac{2r}{|y_0-p|}\Big)^{q-1}R_{\mathbf n}(\varphi(y)),\qquad
I_\tau(y)\le\Big(\frac{2r}{|y_0-p|}\Big)^{q-1}I_\tau(\varphi(y)).$$
In particular, for $p=y_0^*:=2c-y_0$ (the antipode), $I_\tau(y)\le I_\tau(\varphi(y))$. Such $\varphi$ exist: $\varphi(z)=i\frac{1+w}{1-w}$ with $w=\frac{z-c}{p-c}$ maps
$S\setminus\{p\}$ onto $\mathbb R$ (for $w=e^{it}$, $\varphi=-\cot\frac t2$). For every such $\varphi$,
$$|\varphi(z)-\varphi(y_0)|=\frac{|B|\,|z-y_0|}{|z-p|\,|y_0-p|}.\tag{2.2}$$

*Proof.* A Möbius map with finite pole $p$ has the form $\varphi(z)=A+B/(z-p)$, $B\ne0$. So $|\varphi'(z)|=|B|/|z-p|^2$, which gives (2.2) and
$|\varphi'(y_0)|/|\varphi'(y_i)|=|y_i-p|^2/|y_0-p|^2$. Insert this into Lemma 1 and use $e_i\ge0$, $|y_i-p|\le2r$ and $\sum e_i=q-1$. The prefactor $\tau^{-m}$
does not depend on the points, so the inequality passes to the minimum over $\mathbf n$. $\square$ [proved]

*Checks.* [numerical] `code_A/ikey.py` computes $I_\tau$ exactly by an $O(q^2)$ recursion:
$F(j,s)=\log|y_s-y_j|+\min(F(j-1,s),F(j-1,j)+\log\frac1\tau)$ and $\log I_\tau=F(q-1,q)+\log\frac1\tau-\sum\log|y_0-y_j|$.
- It reproduces $I_1(0,1,-2,4,\dots)=(3/2)^{q-1}$ (Pouchol, Remark 2.1) for $q=5,10,20$.
- Over 2000 random circle configurations ($q\le40$; $\tau\in\{1,0.9,0.5\}$; full-circle, short-arc and antipode-clustered samples),
  $\max[\log I_\tau(y)-\log I_\tau(\varphi y)]=-8\cdot10^{-8}\le0$.

*Remark (why this replaces the order of $\mathbb R$).* Lemma 1 is an identity for every Möbius map. All that is used is the sign $e_i\ge0$ for $i\ge1$:
every non-base point appears in the numerator at least as often as in the denominator. Choosing the pole then makes the factor one-signed. For a
general conformal map, (2.1) holds only up to factors $1+O(|Sf|\,|z-w|^2)$ (Schwarzian $Sf$), and these accumulate over $\asymp q$ factors; see §7.

## 3. Theorem A: antipode-free subsets of circles

For compact $K\subset S$, let $x^*=2c-x$ and $d^*(K):=\min_{x\in K}\operatorname{dist}(x^*,K)\le2r$. If $K$ lies in a closed arc of angular length $\Theta<\pi$, then
$d^*(K)\ge2r\cos(\Theta/2)$: the antipode of $x\in K$ is at angular distance $\ge\pi-\Theta$ from $K$.

**Theorem A.** Let $K\subset S$ be regular and compact with $d^*(K)>0$. Let $\tau\in(0,1]$, let $\kappa$ be a valid real exponent, let $(x_j)$ be $\tau$-Leja in $K$, and let $n\ge2$ and $\delta>0$. Then
$$\Lambda_n\le\frac{2n}{\tau^2}\Big[\frac{2r\operatorname{diam}K}{d^*(K)}\cdot\frac{e^{nG(\delta)}}{\tau\delta}\Big]^{\kappa}.$$
If $K$ lies in an arc of angle $\Theta<\pi$, the bracket is $\le\frac{\operatorname{diam}K}{\cos(\Theta/2)}\frac{e^{nG(\delta)}}{\tau\delta}$. Letting $r\to\infty$ with $\operatorname{diam}K$ fixed gives back [AN, Thm 2]
exactly.

*Proof.*
1. Let $\Delta=\tau\delta e^{-nG(\delta)}$. Fix $0\le k\le n-2$ and $x\in K\setminus\{x_j\}$. Put $q=n-k\ge2$, $y_i=x_{k+i}$ for $i<q$, and $y_q=x$. These are distinct by (R2).
2. Let $p=y_0^*$. Then $\operatorname{dist}(p,K)\ge d^*>0$, so $p\ne y_i$. Take $\varphi$ as in Lemma 2 and $t_i=\varphi(y_i)\in\mathbb R$; these are distinct.
3. Lemma 2 gives $I_\tau(y)\le I_\tau(t)$.
4. By (2.2) with $|y_0-p|=2r$:
   - for $1\le i\le q$: $|y_i-y_0|\le\operatorname{diam}K$ and $|y_i-p|\ge d^*$, so $|t_i-t_0|\le D':=\frac{|B|\operatorname{diam}K}{2rd^*}$;
   - for $1\le i\le q-1$: $|y_i-y_0|\ge\Delta$ and $|y_i-p|\le2r$, so $|t_i-t_0|\ge\Delta':=\frac{|B|\Delta}{4r^2}$;
   - $D'\ge|t_1-t_0|\ge\Delta'$.
5. KL$_\mathbb R(\kappa)$ then gives
$$|L_{k,n}(x)|\overset{(R1)}\le I_\tau(y)\le I_\tau(t)\le\frac2{\tau^2}\Big(\frac{D'}{\Delta'}\Big)^\kappa=\frac2{\tau^2}B_n^\kappa,\qquad B_n:=\frac{2r\operatorname{diam}K}{d^*\Delta}.$$
6. At the nodes, $|L_{k,n}|\in\{0,1\}$. For $k=n-1$, the $\tau$-Leja property gives $|L_{n-1,n}(x)|=\prod_{j<n-1}\frac{|x-x_j|}{|x_{n-1}-x_j|}\le\tau^{-1}$.
7. Since $\Delta\le|x_0-x_1|\le\operatorname{diam}K$ and $d^*\le2r$, we have $B_n\ge1$, so $\frac2{\tau^2}B_n^\kappa\ge\tau^{-1}$.
8. Hence $\Lambda_n\le\tau^{-1}+(n-1)\frac2{\tau^2}B_n^\kappa\le\frac{2n}{\tau^2}B_n^\kappa$. The arc case follows from $d^*\ge2r\cos(\Theta/2)$. $\square$ [proved]

**Corollary A1.** If in addition $G(\delta)\le M\delta^\beta$ for $\delta\le\delta_0$, then for $n\ge\delta_0^{-\beta}$
$$\Lambda_n\le\frac2{\tau^2}\Big[\frac{2r\operatorname{diam}K\,e^{M}}{d^*\tau}\Big]^\kappa n^{1+\kappa/\beta}.$$
This follows by taking $\delta=n^{-1/\beta}$. [proved]

**Lemma 3 (Green function of a circular arc).** For a closed arc $A\subsetneq S$ there are $C,\delta_0>0$ with $G_A(\delta)\le C\delta^{1/2}$ for $\delta\le\delta_0$.

*Proof.*
1. Choose a Möbius map $M$ with $M(\widehat{\mathbb R})=S$ and $M([-1,1])=A$. Then $M(\infty)\in S\setminus A$ is finite.
2. The pole $w^*:=M^{-1}(\infty)$ of $M$ is a finite non-real point, because $\infty\notin S$.
3. By conformal invariance, $g_A(z)=g(M^{-1}z,w^*)$, where $g(\cdot,w^*)$ is the Green function of $\widehat{\mathbb C}\setminus[-1,1]$ with pole $w^*$.
4. Let $J(\zeta)=\frac12(\zeta+\zeta^{-1})$, which maps $\{|\zeta|>1\}$ conformally onto $\widehat{\mathbb C}\setminus[-1,1]$, and let $\zeta^*=J^{-1}(w^*)$, so $|\zeta^*|>1$.
   Then $g(w,w^*)=h(J^{-1}w)$ with $h(\zeta)=\log\big|\frac{1-\bar\zeta^*\zeta}{\zeta-\zeta^*}\big|$.
5. $h$ is real-analytic on $1\le|\zeta|\le\rho_1:=\frac{1+3|\zeta^*|}4$ and vanishes on $|\zeta|=1$, so $h(\zeta)\le C_1(|\zeta|-1)$ there.
6. $|J^{-1}(w)|=e^{g_{[-1,1]}(w)}$ and $g_{[-1,1]}(w)=\log|w+\sqrt{w^2-1}|\le C_2\operatorname{dist}(w,[-1,1])^{1/2}$ for $\operatorname{dist}\le1$.
7. $M^{-1}$ is $L$-Lipschitz on the $\delta_1$-neighbourhood of $A$, where $\delta_1=\frac12\operatorname{dist}(M(\infty),A)$; its only pole is $M(\infty)$.
8. For $\operatorname{dist}(z,A)\le2\delta$ with $\delta$ small, put $w=M^{-1}z$. Then $\operatorname{dist}(w,[-1,1])\le2L\delta$, so $|J^{-1}w|-1\le2C_2(2L\delta)^{1/2}$ and
   $|J^{-1}w|\le\rho_1$. Therefore $g_A(z)\le2C_1C_2(2L\delta)^{1/2}$. $\square$ [proved; standard ingredients]

**Corollary A2 (arcs shorter than a semicircle).** Let $A=\{c+re^{i\theta}:|\theta-\theta_c|\le\alpha\}$ with $\alpha<\pi/2$, and let $(x_j)$ be any $\tau$-Leja sequence. Then
$\Lambda_n\le C(\alpha,r,\tau)n^{1+2\kappa}$. This means:
- $\Lambda_n=O(n^{13/4})$ for Leja sequences [proved];
- $O(n^{1+2\gamma^\star})=O(n^{2.261})$ [conditional on Pouchol L2.1].

The same holds for finite unions of closed subarcs of such an arc (their Green function is again $O(\delta^{1/2})$ by the same argument applied to each
component), with exponent $1+\kappa/\beta$ for subsets satisfying $G\le M\delta^\beta$. [proved; the union case uses the standard fact that $g_{E_1\cup E_2}\le g_{E_1}$]

## 4. The separated Key Lemma on a circle; Theorem B (all compact subsets of circles)

**Proposition 4.1 (CKL$_{\rm sep}$ on circles).** Let $y_0,\dots,y_q$ ($q\ge1$) be distinct points on a circle $S$ of radius $r$. Assume $|y_i-y_j|\ge\Delta>0$ for
$0\le i<j\le q-1$, and $|y_i-y_0|\le D$ for $1\le i\le q$. Then
$$\text{(a)}\ \ I_\tau(y)\le\frac{2.6}{\tau^2}\Big(\frac{50\pi r^2}{\Delta^2}\Big)^{\kappa};\qquad\text{(b)}\ \ I_\tau(y)\le\frac{2.6}{\tau^2}\Big(\frac{17\pi D^2}{\Delta^2}\Big)^{\kappa}.$$
Here $y_q$ is not required to be separated from anything.

*Proof of (a).* Use angular coordinates relative to $c$. Points at chordal distance $\ge\Delta$ are at angular distance $\ge\Delta/r$, since chord $\le r\cdot$angle.

1. *Choice of the pole.* Fix $\eta\in(0,\frac12]$. Let $J$ and $J_2$ be the closed arcs of angular half-width $\eta$ and $2\eta$ centred at $y_0^*$.
   - $J_2$ has angular length $4\eta<\pi$, so $y_0\notin J_2$.
   - $J_2$ contains at most $N:=4\eta r/\Delta+2$ of the points $y_1,\dots,y_q$: the $(\Delta/r)$-separated points $y_1,\dots,y_{q-1}$ give at most $4\eta r/\Delta+1$, plus possibly $y_q$.
   - Let $\beta=\eta/(2N)$. The points in $J_2$ exclude from $J$ a set of angular measure $\le2N\beta=\eta<2\eta=|J|$.
   - Points outside $J_2$ are at angular distance $\ge\eta\ge\beta$ from $J$.
   - Hence there is $p\in J$ at angular distance $\ge\beta$ from every $y_i$, and $\rho:=\min_i|y_i-p|\ge2r\sin\frac\beta2\ge\frac{2r\beta}\pi=\frac{r\eta}{\pi N}$.
2. *Transfer.* $|y_0-p|=2r\cos(s/2)\ge2r\cos(\eta/2)$, where $|s|\le\eta$ is the angular offset of $p$ from $y_0^*$. Lemma 2 gives
   $I_\tau(y)\le\cos(\eta/2)^{-(q-1)}I_\tau(t)$ with $t=\varphi(y)$.
3. *Images.* By (2.2):
   - for $1\le i\le q$: $|t_i-t_0|\le\frac{|B|\cdot2r}{\rho\cdot2r\cos(\eta/2)}=:D''$;
   - for $1\le i\le q-1$: $|t_i-t_0|\ge\frac{|B|\Delta}{4r^2}=:\Delta''$;
   - $D''\ge\Delta''$.

   So KL$_\mathbb R$ gives
$$I_\tau(y)\le\cos(\eta/2)^{-(q-1)}\frac2{\tau^2}\Big(\frac{4r^2}{\cos(\eta/2)\,\rho\,\Delta}\Big)^\kappa.\tag{4.1}$$
4. *Case $q\le9$.* Take $\eta=\frac12$.
   - Here $N=2r/\Delta+2$, so $\rho\ge\frac{r}{2\pi N}=\frac{\Delta}{4\pi(1+\Delta/r)}\ge\frac{\Delta}{12\pi}$, since $\Delta\le2r$.
   - $\cos(1/4)^{-8}\le1.29$.
   - Then (4.1) gives $I_\tau\le1.29\cdot\frac2{\tau^2}\big(\frac{48\pi r^2}{0.9689\,\Delta^2}\big)^\kappa\le\frac{2.6}{\tau^2}(50\pi r^2/\Delta^2)^\kappa$.
5. *Case $q\ge10$.* Take $\eta=q^{-1/2}\le0.317$.
   - The $q$ points $y_0,\dots,y_{q-1}$ are mutually $\Delta$-separated on $S$. By pigeonhole two of them are at angular distance $\le2\pi/q$, so $\Delta\le2\pi r/q$.
   - Hence $\Delta/(\eta r)\le2\pi/\sqrt q\le1.987$, and $\rho\ge\frac{r\eta}{\pi N}=\frac{\Delta}{\pi(4+2\Delta/(\eta r))}\ge\frac{\Delta}{8\pi}$.
   - For $u\le\frac12$, $-\log\cos u\le\frac47u^2$, because $-\log\cos u/u^2$ is increasing and equals $0.522$ at $u=\frac12$. So
     $\cos(\eta/2)^{-(q-1)}\le e^{(q-1)\eta^2/7}\le e^{1/7}\le1.16$.
   - Also $\cos(\eta/2)\ge0.987$.
   - Then (4.1) gives $I_\tau\le1.16\cdot\frac2{\tau^2}(33\pi r^2/\Delta^2)^\kappa$.

   Both cases give (a).

*Proof of (b).*
- If $D\le\sqrt3\,r$, take $p=y_0^*$. Then $|y_i-p|=\sqrt{4r^2-|y_i-y_0|^2}\ge r$ for $i\ge1$. By (2.2), $D'/\Delta'\le\frac{D/(r\cdot2r)}{\Delta/(4r^2)}=2D/\Delta$, and
  Lemma 2 with KL$_\mathbb R$ gives $I_\tau\le\frac2{\tau^2}(2D/\Delta)^\kappa\le\frac{2.6}{\tau^2}(17\pi D^2/\Delta^2)^\kappa$, using $D\ge\Delta$.
- If $D>\sqrt3\,r$, then $r^2<D^2/3$ and (a) gives the claim, since $50/3<17$. $\square$ [proved]

**Theorem B.** Let $K$ be a regular compact subset of a circle $S$ of radius $r$, let $\tau\in(0,1]$, let $(x_j)$ be $\tau$-Leja in $K$, and let $n\ge2$ and $\delta>0$. Then
$$\Lambda_n\le\frac{2.6\,n}{\tau^2}\Big[\sqrt{17\pi}\,\operatorname{diam}K\,\frac{e^{nG(\delta)}}{\tau\delta}\Big]^{2\kappa}
\quad\text{and}\quad\Lambda_n\le\frac{2.6\,n}{\tau^2}\Big[\sqrt{50\pi}\,r\,\frac{e^{nG(\delta)}}{\tau\delta}\Big]^{2\kappa}.$$
This is exactly the AN form required in (P), with constant $\frac{2.6}{\tau^2}(17\pi)^\kappa$ and exponent $2\kappa$, for the class of all compact subsets of circles.

*Proof.* As in the proof of Theorem A, set $y=(x_k,\dots,x_{n-1},x)$. By (R2), $y_0,\dots,y_{q-1}$ are mutually $\Delta$-separated, and $|y_i-y_0|\le\operatorname{diam}K$. So (R1) and
Proposition 4.1 give $|L_{k,n}(x)|\le\frac{2.6}{\tau^2}(17\pi\operatorname{diam}K^2/\Delta^2)^\kappa$ for $k\le n-2$. For $k=n-1$, $|L_{n-1,n}|\le\tau^{-1}$, which is smaller than that bound.
Summing over $k$ gives the result. $\square$ [proved]

**Corollaries B1–B3.** [proved]
- **B1** (the full circle $\mathbb T$, any $\tau$). Here $G(\delta)=\log(1+2\delta)\le2\delta$. Taking $\delta=1/n$ gives
  $\Lambda_n\le\frac{2.6}{\tau^2}(50\pi e^4/\tau^2)^{\kappa}n^{1+2\kappa}$.
  - For $\tau=1$ this is weaker than the known $\Lambda_n\le2n$ (Chkifa).
  - For $\tau<1$ it is, as far as checked, the first polynomial bound. Exponent: $1+\frac94+\frac4\lambda\log\frac1\tau$.
- **B2** (uniformly perfect subsets of circles). If $G(\delta)\le M\delta^\beta$, then $\Lambda_n=O(n^{1+2\kappa/\beta})$. This covers Cantor sets on a circle
  (Hölder continuity of $g$ for uniformly perfect sets is classical; see the `NOTE.md` caveat on the exact reference).
- **B3** (arbitrary arcs, including arcs of angle $\ge\pi$, and finite unions of arcs): $\Lambda_n=O(n^{1+4\kappa})$, i.e. $O(n^{11/2})$ for Leja. Arcs of angle
  $<\pi$ get the better $O(n^{1+2\kappa})$ from Corollary A2.

*Remark (where $2\kappa$ comes from).* The pole must avoid all $y_i$. Near the antipode of $y_0$, the nodes can be as dense as $\Delta$ allows, so only
$\rho\gtrsim\Delta$ is guaranteed, and $D''/\Delta''\asymp r^2/(\rho\Delta)\asymp(r/\Delta)^2$. A quantitative discrepancy estimate for Leja points near
$y_0^*$ would give $\rho\gtrsim r/n$ and restore the exponent $\kappa$ in the regime $\Delta\asymp n^{-2}$. Equidistribution alone has no rate.

## 5. Theorem C: the disc with an arbitrary starting point

**Theorem C.** Let $K$ be compact with $\mathbb T\subset K\subset\overline{\mathbb D}$; examples are $\overline{\mathbb D}$, closed annuli $\{\rho\le|z|\le1\}$ and $\mathbb T\cup F$ with $F\subset\mathbb D$ finite.
Let $(x_j)$ be a Leja sequence ($\tau=1$) in $K$ with $x_0=a$, $|a|<1$. Put $\tau_a=\frac{1-|a|}{1+|a|}$, and let $\Lambda'_{n-1}$ be the Lebesgue constant of the nodes
$x_1,\dots,x_{n-1}$ on $\mathbb T$. Then for $n\ge2$:
1. $x_k\in\mathbb T$ for $k\ge1$, and $(x_1,x_2,\dots)$ is a $\tau_a$-Leja sequence on $\mathbb T$;
2. $\Lambda_n\le(1+\Lambda'_{n-1})^{1+\frac{4|a|}{1-|a|^2}}+\tau_a^{-1}\Lambda'_{n-1}$;
3. by Theorem B, $\Lambda'_{n-1}\le\frac{2.6}{\tau_a^2}(50\pi e^4/\tau_a^2)^{\kappa_a}(n-1)^{1+2\kappa_a}$ with $\kappa_a=\kappa(\tau_a)$. Hence
   $\Lambda_n\le C(a)\,n^{(1+2\kappa_a)(1+4|a|/(1-|a|^2))}$.

The same holds after any similarity, i.e. for any closed disc and any interior starting point.

*Proof.*

(1)
- For $k\ge1$, $\max_K\prod_{j<k}|z-x_j|=\max_{\overline{\mathbb D}}$, because $\mathbb T\subset K\subset\overline{\mathbb D}$ and by the maximum principle.
- A maximiser in $\mathbb D$ would make the non-constant polynomial $\prod_{j<k}(z-x_j)$ attain its maximum modulus over $\overline{\mathbb D}$ at an interior point,
  which is impossible. So $x_k\in\mathbb T$.
- For $k\ge2$ and $z\in\mathbb T$, the Leja property gives $\prod_{1\le j<k}|x_k-x_j|\ge\frac{|z-a|}{|x_k-a|}\prod_{1\le j<k}|z-x_j|$, and $\frac{|z-a|}{|x_k-a|}\ge\frac{1-|a|}{1+|a|}$.

(2)
1. $\sum_k|L_{k,n}|$ is subharmonic, so $\Lambda_n=\sup_{\mathbb T}\sum_k|L_{k,n}|$.
2. Let $Q(z)=\prod_{j=1}^{n-1}(z-x_j)$ (monic, zeros on $\mathbb T$), and let $L'_k$ ($1\le k\le n-1$) be the Lagrange basis for $x_1,\dots,x_{n-1}$.
3. For $k\ge1$: $L_{k,n}(z)=\frac{z-a}{x_k-a}L'_k(z)$, so on $\mathbb T$, $|L_{k,n}|\le\tau_a^{-1}|L'_k|$.
4. For $k=0$: $L_{0,n}=Q/Q(a)$.
5. *Lower bound for $|Q(a)|$.*
   - For $b\in\mathbb T$ and $s>1$, $\log|z-sb|$ is harmonic near $\overline{\mathbb D}$, so $\log|a-sb|=\int_{\mathbb T}P(a,\zeta)\log|\zeta-sb|\,dm(\zeta)$, with $P(a,\zeta)=\frac{1-|a|^2}{|\zeta-a|^2}$.
   - Since $|\zeta-sb|^2-|\zeta-b|^2=(s-1)(s+1-2\operatorname{Re}\zeta\bar b)\ge0$, we have $\log|\zeta-b|\le\log|\zeta-sb|\le\log3$ for $s\le2$. Dominated convergence as $s\downarrow1$
     gives the Poisson representation $\log|Q(a)|=\int P(a,\cdot)u\,dm$ with $u=\log|Q|$.
   - Jensen gives $\int_{\mathbb T}\log|\zeta-b|\,dm=\log\max(1,|b|)=0$, so $\int u\,dm=0$. Hence $\int u^-=\int u^+\le M:=\log\|Q\|_{\mathbb T}$.
   - With $P_{\min}=\frac{1-|a|}{1+|a|}$ and $P_{\max}=\frac{1+|a|}{1-|a|}$:
     $\log|Q(a)|=\int(P-P_{\min})u\ge-\int(P-P_{\min})u^-\ge-(P_{\max}-P_{\min})M$, and $P_{\max}-P_{\min}=\frac{4|a|}{1-|a|^2}$.
6. So $|L_{0,n}|\le\|Q\|_{\mathbb T}^{1+4|a|/(1-|a|^2)}$ on $\mathbb T$.
7. $z^{n-1}-Q(z)$ has degree $\le n-2$ and equals $z^{n-1}$ at the nodes, so $z^{n-1}-Q=\sum_{k\ge1}x_k^{n-1}L'_k$ and $\|Q\|_{\mathbb T}\le1+\Lambda'_{n-1}$.

(3) Apply Theorem B to the $\tau_a$-Leja sequence $(x_1,\dots,x_{n-1})$ on $\mathbb T$ ($r=1$, $n'=n-1\ge2$, $\delta=1/(n-1)$, $n'G(\delta)\le2$). The case $n=2$ is trivial. $\square$ [proved]

*Remarks.*
- For $a=0$, $|z-0|=1$ on $\mathbb T$, so $(x_k)_{k\ge1}$ is an honest Leja sequence on $\mathbb T$ and $\Lambda_n\le1+2\Lambda'_{n-1}\le1+4(n-1)$ (Chkifa's $2k$).
- For $0<|a|<1$ the sequence $(x_k)_{k\ge1}$ is Leja for the weight $|z-a|$. It is not one of the bit-reversal sequences treated in the literature.
- The exponent $A(a)$ blows up as $|a|\to1$. It is certainly not sharp: the numerics in §6 give fitted slopes $\le0.75$.
- Theorem C needs $\tau=1$. For $\tau<1$ the $\tau$-Leja points of $\overline{\mathbb D}$ can lie at any depth in $\mathbb D$. For example, with $p=z^k-1$,
  $|p|\ge\frac12\|p\|$ near $0$. This genuinely planar case is open (§7).

## 6. Numerics ([numerical] throughout; code in `code_A/`, all single-threaded)

**6.1 Lebesgue constants of discrete Leja sequences** (`leja_num.py`).
- Setup: grids of 20000 (curves) or 40000 (ellipse) points; $\Lambda_n$ is evaluated on the grid. Modes: 'max' (Leja on the grid, hence $\tau\approx1$ for the continuum),
  'rand' and 'near' (adversarial admissible $\tau$-Leja choices: a random admissible point, or the one nearest the previous point).
- The slope is the log–log slope over $n\in[64,256]$, where $n$ runs over powers of 2. This is too short a range for exponents; the table is evidence only.

| set, sequence | slope | $\Lambda_{256}$ |
|---|---|---|
| arc $\{e^{i\theta}:\lvert\theta\rvert\le0.5\}$, Leja, $x_0$ = endpoint or midpoint (identical node sets for $n\ge3$) | 0.79 | 34.4 |
| arc of half-angle 1.2 (same remark) | 0.83 | 44.4 |
| arc of half-angle 2.0 ($>\pi/2$, contains antipodal pairs), $x_0$ = endpoint / midpoint | 0.91 / 0.47 | 51.1 / 43.8 |
| arc of half-angle 3.0, $x_0$ = endpoint / midpoint | 1.10 / 0.74 | 19.6 / 44.1 |
| $\mathbb T$, Leja | 0.17 | 4.6 |
| $\mathbb T$, $\tau=0.9$, random / nearest | 0.72 / 1.02 | 44.7 / 66.8 |
| $\mathbb T$, $\tau=0.5$, random / nearest | 0.43 / 0.70 | 63.5 / 92.5 |
| $\overline{\mathbb D}$, Leja, $x_0=0.3,\ 0.7,\ 0.95$ | 0.71, 0.56, 0.35 | 63.3, 37.7, 10.3 |
| ellipse with semi-axes $1\times0.5$, Leja | 0.86 | 45.2 |
| two unit discs centred at $\pm1.5$, Leja | 0.60 | 48.3 |

All growth is modest (slope $\lesssim1$). For $\mathbb T$ the values of $n$ are powers of 2, which are the favourable values ($\Lambda_{2^m-1}=2^m-1$ is the worst case).

**6.2 AN-form complex Key Lemma** (separation from $y_0$ only; `ckl_search.py`, `ckl_search2.py`).
- Hill-climbing and annealing over $y_0=0$, $1\le|y_j|\le2$ (so $D/\Delta=2$) give, for $q=10,20,40,80$:
  - $\tau=1$: $\max\log I_1=3.09,3.51,3.57$ (the $q=80$ run did not converge: 0.40);
  - $\tau=0.5$: $\max\log I_{1/2}=5.37,6.80,8.49,9.25$, i.e. $\approx q^{2.2}$.
- So the searches found growth in $q$ at fixed $D/\Delta$ that is polynomial, not exponential.

**6.3 Golden rotation, exact** (`sudler.py`, `ckl_search2.py`). See Proposition 7.4. For $y_0=0$, $y_j=e^{2\pi i(j-1)\varphi_g}$ ($\varphi_g=\frac{\sqrt5-1}2$), $D/\Delta=1$.
- The exact DP gives $\log I_1$ at $q-1=F_k-1$ ($F_k$ Fibonacci):
  - $q-1=88$: 4.02; $986$: 6.25; $6764$: 8.00; $17710$: 8.88.
  - Increments are $\approx0.45$ per index, i.e. $I_1\approx q^{0.92}$.
- $\min_{1\le\ell\le20000}P_\ell(\varphi_g)=P_1=1.864$.
- Every computed value is an exact evaluation up to floating point, so for $q=17711$ there is a configuration with $D/\Delta=1$ and $I_1\ge e^{8.8}>6000$.

**6.4 Separated configurations** (`ckl_sep.py`). *[Superseded 2026-12-20 PT: CKL$_{\rm sep}$ is false on $\overline{\mathbb D}$ for every $\tau$, $A$, $C$; this small lattice search (D ≤ 8) is far from the counterexamples, which are binary Leja blocks stacked on concentric circles. See `AUDIT.md`.]* Lattice points of $\mathbb Z^2$ in $1\le|z|\le D$ (mutually 1-separated), with the order and $y_q$ optimised by swap annealing:

| $D$ (#points) | 2 (12) | 3 (28) | 4 (48) | 6 (112) | 8 (196) |
|---|---|---|---|---|---|
| $\max\log I_1$ | 2.80 | 3.81 | 4.09 | 3.51 | 2.84 |
| $\max\log I_{1/2}$ | 5.29 | 8.00 | 8.90 | 9.12 | 8.34 |

- There is no sign of growth exponential in #points $\asymp D^2$.
- The decrease at large $D$ reflects the weaker search (fewer sweeps per point), so this evidence is weak.

**6.5 Theorem C check** (`check_thmC.py`). Leja sequences for $\overline{\mathbb D}$ with $x_0=a\in\{0.3,0.7,0.9\}$ and $n\in\{16,33,64\}$, on a grid of $2\cdot10^4$ points.
- Both $|Q(a)|\ge\|Q\|_{\mathbb T}^{-4|a|/(1-|a|^2)}$ and the bound in Theorem C(2) hold in every case.
- Numerically $|Q(a)|\in[0.7,7.6]$, far above the proven lower bound, which drops below $10^{-26}$. So the exponent $A(a)$ is very pessimistic: a bound
  $|Q(a)|\ge n^{-C}$ would bring it down to $1+2\kappa_a+C$.

## 7. The missing lemma

**CKL$_{\rm sep}(A,C)$ (separated complex Key Lemma).** For all $q\ge1$, $D\ge\Delta>0$ and distinct $y_0,\dots,y_q\in\mathbb C$ with $|y_i-y_j|\ge\Delta$ for $0\le i<j\le q-1$ and
$|y_i-y_0|\le D$ for $1\le i\le q$,
$$I_\tau(y)\le C_\tau(D/\Delta)^{A_\tau}.$$

**Proposition 7.1 (CKL$_{\rm sep}$ ⇒ (P)).** If CKL$_{\rm sep}(A,C)$ holds, then for every regular compact $K\subset\mathbb C$, every $\tau$-Leja sequence and every $\delta>0$,
$$\Lambda_n\le\max(C_\tau,\tau^{-1})\,n\,[\operatorname{diam}K\,e^{nG(\delta)}/(\tau\delta)]^{A_\tau}.$$
Hence $\Lambda_n=O(n^{1+A_\tau/\beta})$ whenever $G(\delta)=O(\delta^\beta)$, in particular for uniformly perfect $K$. The proof is that of Theorem B, with (R1) and (R2) only. [proved]

**Proposition 7.2 (packing).** Under the hypotheses of CKL$_{\rm sep}$, $q\le(1+2D/\Delta)^2$, because the discs of radius $\Delta/2$ around $y_0,\dots,y_{q-1}$ are disjoint and lie in $D(y_0,D+\Delta/2)$.
So CKL$_{\rm sep}$ is equivalent to the *weak* complex Key Lemma "$I_\tau\le C(qD/\Delta)^{A}$ for mutually separated configurations". [proved]

**Proposition 7.3 (status).**
- CKL$_{\rm sep}$ holds for configurations on a line [AN] and on a circle (Proposition 4.1, with $A=2\kappa$).
- It holds with $A=\kappa$ when $D\le\sqrt3\,r$.
- It is open for general planar configurations. [proved / open]

**Proposition 7.4 (the AN form fails without mutual separation).** Let $y_0=0$ and $y_j=e^{2\pi i(j-1)\alpha}$, $1\le j\le q$, with $\alpha$ irrational. Then
$$I_1(y)=\min\Big\{\prod_{i}P_{\ell_i}(\alpha):\ \ell_1+\dots+\ell_m=q-1,\ \ell_i\ge1\Big\},\qquad P_\ell(\alpha)=\prod_{d=1}^{\ell}|2\sin\pi d\alpha|\ \ \text{(Sudler products)}.$$
*Proof.*
- The denominator of $R_{\mathbf n}$ is $1$.
- In block $[n_l,n_{l+1})$ with $l\ge1$, $|y_{n_{l+1}}-y_j|=|2\sin\pi(n_{l+1}-j)\alpha|$ with $n_{l+1}-j$ running over $1,\dots,n_{l+1}-n_l$, which gives $P_{n_{l+1}-n_l}$.
- In block $[0,n_1)$, the factor $j=0$ equals $|y_{n_1}|=1$ and the remaining factors give $P_{n_1-1}$, with $P_0=1$.
- The lengths add up to $q-1$. $\square$ [proved]

Consequences:
- For this configuration $D=\Delta=1$ in the AN hypotheses (separation from $y_0$ only), and §6.3 gives $I_1\approx q^{0.92}$ along $q=F_k$ [numerical, exact DP].
- So any AN-form complex Key Lemma (uniform in $q$) fails quantitatively, as asserted in [AN]. A rigorous $\sup_q=\infty$ would follow from lower bounds of
  Zeckendorf type for Sudler products of the golden ratio [heuristic: $\log P_\ell\gtrsim c\cdot\#\{\text{Zeckendorf digits of }\ell\}$ with $c\approx\log2.4$, and $F_k-1$ has
  $\asymp k/2$ digits, consistent with the observed slope $0.45\approx\frac12\log2.4$].
- The example is $2\pi/(\sqrt5q)$-separated mutually, so it is consistent with CKL$_{\rm sep}$ for any $A\ge0.92$.
- Mutual separation is therefore the right hypothesis, and (R2) provides it.

**Smallest open cases (refined missing lemmas), in increasing difficulty.**
1. **ML-2C (two circles).** CKL$_{\rm sep}$ for configurations on $S_1\cup S_2$, two disjoint circles. It would give polynomial $\Lambda_n$ for finite unions of discs (T3),
   by (R3) and (R1)–(R2).
   - Obstruction: no Möbius map sends both circles to lines. Lemma 1 still applies, but the factor $\prod(|\varphi'(y_0)|/|\varphi'(y_i)|)^{e_i/2}$ is then bounded only by
     $(\max_K|\varphi'|/\min_K|\varphi'|)^{(q-1)/2}$, which is exponential in $q$.
   - One needs the $e_i$-weighted mass of switching points to sit on the circle containing $y_0$ (or near the pole). Concretely, a near-optimal switching
     sequence must have $\sum_{y_i\in S_2}e_i=O(\log(D/\Delta))$. The real proof in [AN] gives no control of where switches occur.
2. **ML-curve (analytic Jordan curves and arcs, T4).** CKL$_{\rm sep}$ on a fixed analytic curve $\Gamma$.
   - Locally $\Gamma$ is a circle up to $O(|z-w|^2)$ Schwarzian errors in (2.1). These accumulate over $\asymp q$ factors to $\exp(C\sum|a-b|^2)$, which is bounded only
     if the factors used by a near-optimal $\mathbf n$ satisfy $\sum|y_{s(j)}-y_j|^2+\sum|y_j-y_0|^2=O(\log(D/\Delta))$.
   - A *localisation principle* for $I_\tau$ (splitting into dyadic scales around $y_0$ with $O(1)$ cost per scale) would suffice, and would also give ML-2C.
3. **ML-disc ($\tau$-Leja on $\overline{\mathbb D}$, $\tau<1$; T2 second half).** This is a genuinely two-dimensional CKL$_{\rm sep}$. The lattice search of §6.4 is the relevant evidence.

*[Superseded 2026-12-20 PT: CKL$_{\rm sep}$ is false in the plane; see `AUDIT.md`.]* Evidence for CKL$_{\rm sep}$: Propositions 4.1 and 7.3 (exact on lines and circles); the searches of §6.4 and §6.2 (no exponential growth); the Lebesgue constants of
§6.1 on an ellipse and on two discs (slopes $\le0.9$).

Evidence against: none found. The only super-constant growth found at fixed $D/\Delta$ (§6.3) disappears under mutual separation.

## 8. Failed or abandoned routes

- [failed] *Möbius transfer for arcs containing antipodal pairs with the exponent $\kappa$.* The pole must avoid the nodes, and $\rho\gtrsim\Delta$ is all that holds
  without a discrepancy estimate. This costs exponent $2\kappa$ (Theorem B). See the remark after Corollaries B1–B3.
- [failed] *Pole at a fixed point $p\in S\setminus K$ for all $k$.* This is fine if $d^*$-type quantities are bounded, but for $K=\mathbb T$ no such $p$ exists. Lemma 2's factor
  $(2r/|y_0-p|)^{q-1}$ forces $|y_0-p|\ge2r(1-O(1/q))$, i.e. $p$ within $O(q^{-1/2})$ of $y_0^*$. This is why $\eta=q^{-1/2}$.
- [failed] *Proving that the AN form fails rigorously* (Proposition 7.4 with $\sup_q I_1=\infty$). It needs lower bounds for Sudler products over all compositions; left at [numerical].
- [abandoned] *Lower bounds for $\Lambda_n$* (target T5). Pouchol's $\limsup\Lambda_n\sqrt{W_n/n}\ge1/\sqrt2$ is real-line specific and polynomial, and nothing super-polynomial was
  found numerically (§6.1).

## 9. Ledger for the coordinator

| id | claim | tag | where |
|---|---|---|---|
| A-L1 | Möbius bookkeeping identity, $e_i\ge0$ | [proved] | §2 |
| A-L2 | antipodal transfer $I_\tau(y)\le I_\tau(\varphi y)$ | [proved], [numerical] check | §2 |
| A-L3 | $G_A(\delta)=O(\delta^{1/2})$ for circular arcs | [proved] (standard) | §3 |
| A-ThA | AN bound with exponent $\kappa$ on antipode-free subsets of circles; arcs $<\pi$: $O(n^{1+2\kappa})$ | [proved] ($\kappa_{AN}$); [conditional on Pouchol L2.1] for $\gamma_\tau$ | §3 |
| A-P4.1 | CKL$_{\rm sep}$ on circles | [proved] | §4 |
| A-ThB | AN form with exponent $2\kappa$ on all compact subsets of circles; $\tau$-Leja on $\mathbb T$: $O(n^{1+2\kappa(\tau)})$ | [proved] | §4 |
| A-ThC | Leja on $\mathbb T\subset K\subset\overline{\mathbb D}$ with interior $x_0$: polynomial | [proved] | §5 |
| A-P7.4 | golden-rotation identity; $I_1\approx q^{0.92}$ at $D/\Delta=1$ | [proved] identity; [numerical] growth | §7, §6.3 |
| A-ML | missing lemma CKL$_{\rm sep}$; refinements ML-2C, ML-curve, ML-disc | open; [numerical] evidence for | §7 |
| A-nov | novelty of Theorem B ($\tau<1$; arcs; Cantor subsets of circles) and Theorem C ($a\ne0$) | unverified beyond `NOTE.md` §3 | §0 |
