# Constructor A — respectable-interior (N152 = P045-Q1)

Author: Curated by Paata Ivanisvili. First pass, 2026-12-07. Mechanism: **direction (a)**, i.e. build weird functions $L^p$-close
to a given function by gluing a Möbius-concentrated copy of a weird function; tools: Möbius covariance of the whole
problem (§2), compactness of Hankel operators $H^q\to H^2_-$, and a two-scale splitting of $L^q$ norms (§3).
Tags: [proved, unaudited] = complete written proof below, not yet audited; [open]; [numerical].

## 0. Result

**Theorem A** [proved, unaudited]. Let $2\le p<\infty$, $\frac1p+\frac1q=\frac12$, $m,n\ge2$. For $0<r<1$ let
$\phi_r(z)=\frac{z-r}{1-rz}$ and $(V_rF)(\zeta)=F(\phi_r(\zeta))\,\phi_r'(\zeta)^{1/p}$ (principal branch, §2). Let
$W\in L^p(\mathbb M_{m,n})$ be weird. Then for every $\Phi\in L^p(\mathbb M_{m,n})$ and every $\epsilon>0$ there is $r_0<1$ such
that $\Phi+\epsilon V_rW$ is weird for all $r\in(r_0,1)$. Moreover $\|\epsilon V_rW\|_{L^p}=\epsilon\|W\|_{L^p}$.

**Corollary B** [proved, unaudited; uses BNP Thm 5.4]. For $2\le p<\infty$ and $m,n\ge2$ the weird functions are dense in
$L^p(\mathbb M_{m,n})$. Hence the set of respectable functions has **empty interior** (it is nowhere dense, since it is closed in
$L^p\setminus H^p$ and $H^p$ is nowhere dense). In particular $\Phi_0=\operatorname{diag}(\bar z,\mathbf 0)$ is **not** an interior
point: with BNP's unitary-valued weird $U$ (Thm 5.4) and $W=U\oplus\mathbf 0$, the functions
$\Phi_0+\epsilon V_rW$ ($r$ close to 1) are weird and lie at $L^p$-distance exactly $\epsilon$ from $\Phi_0$.

So both questions of the Remark get the answer **NO**. BNP's weaker, relative statement does hold, with an explicit radius
(Proposition 5.1: a p.b.a. weird function is at $L^p$-distance $\ge\frac12$ from $\Phi_0$). The perturbations that work are
small in $L^p$ but large in $L^\infty$: $\|V_rW\|_{L^\infty}\to\infty$ as $r\to1$. Whether $\Phi_0$ is interior for the
$L^\infty$ topology stays open (§7).

Quantitatively (Proposition 3.7, $2<p<\infty$): as $r\to1$,
$\operatorname{dist}(\Phi+\epsilon V_rW,H^p)^p\to\operatorname{dist}(\Phi,H^p)^p+\epsilon^p\operatorname{dist}(W,H^p)^p$ and
$\|H_{\Phi+\epsilon V_rW}\|^p\to\|H_\Phi\|^p+\epsilon^p\|H_W\|^p$: in the limit the two pieces decouple in $\ell^p$ fashion.

## 1. Conventions and the facts used from BNP

Notation as in NOTE.md §2: $m$ = normalized Lebesgue measure on $\mathbb T$; $\|\Phi\|_{L^p}=(\int\|\Phi\|^p\,dm)^{1/p}$ with the
operator norm; $\langle\Phi,\Theta\rangle=\int\operatorname{tr}(\Phi\Theta)\,dm$ for $\Phi\in L^p(\mathbb M_{m,n})$,
$\Theta\in L^{p'}(\mathbb M_{n,m})$; $|\operatorname{tr}(AB)|\le\|A\|\,\|B\|_{\mathbf S_1}$; $H_\Phi f=\mathbb P_-(\Phi f)$ on
$H^q(\mathbb C^n)$. $d_\Phi:=\operatorname{dist}_{L^p}(\Phi,H^p(\mathbb M_{m,n}))$, $h_\Phi:=\|H_\Phi\|$.

Facts used (all in BNP, hypotheses checked):
- **(F1) Duality** (BNP (4.1)). For every $\Phi\in L^p(\mathbb M_{m,n})$,
  $d_\Phi=\sup\{|\langle\Phi,\Theta\rangle|:\Theta\in H^{p'}_0(\mathbb M_{n,m}),\ \|\Theta\|_{L^{p'}(\mathbf S_1)}\le1\}$ and the
  sup is attained. ("$\ge$" in the sup is elementary: $|\langle\Phi,\Theta\rangle|=|\langle\Phi-Q,\Theta\rangle|\le\|\Phi-Q\|_{L^p}
  \|\Theta\|_{L^{p'}(\mathbf S_1)}$ for $Q\in H^p$; "$=$" is Hahn–Banach, since $(L^p(\mathbb M_{m,n}))^*=L^{p'}(\mathbf S_1^{n,m})$
  under $\langle\cdot,\cdot\rangle$ and the annihilator of $H^p(\mathbb M_{m,n})$ is $H^{p'}_0(\mathbb M_{n,m})$; attainment by
  reflexivity.)
- **(F2)** $h_\Phi\le d_\Phi$ (BNP Lemma 4.3: Hölder, $\|\Phi f\|_{L^2}\le\|\Phi\|_{L^p}\|f\|_{L^q}$, and $H_{\Phi-Q}=H_\Phi$).
- **(F3) Compactness** (BNP Lemma 4.1). $H_\Phi:H^q(\mathbb C^n)\to H^2_-(\mathbb C^m)$ is compact for every $\Phi\in L^p$.
  Proof: if $\Phi_j$ is a trigonometric polynomial of degree $\le N$, $H_{\Phi_j}f$ depends only on $\hat f(0),\dots,\hat f(N)$ and
  lies in $\operatorname{span}\{\bar z^ke_i\}$, so $H_{\Phi_j}$ has finite rank; $\|H_\Phi-H_{\Phi_j}\|\le\|\Phi-\Phi_j\|_{L^p}$ by
  (F2)'s Hölder bound; trigonometric polynomials are dense in $L^p$, $p<\infty$.
  For $p=2$ ($q=\infty$) we use the variant (F3'): if $\|f_k\|_{H^\infty}\le1$ and $f_k\to f$ locally uniformly in $\mathbb D$, then
  $H_\Phi f_k\to H_\Phi f$ in $L^2$. Proof: for $\Phi_j$ as above, $H_{\Phi_j}f_k\to H_{\Phi_j}f$ because the Taylor coefficients
  $\hat f_k(l)$, $l\le N$, converge (Cauchy's formula on $|z|=\frac12$); and $\|H_\Phi g-H_{\Phi_j}g\|_{L^2}\le
  \|\Phi-\Phi_j\|_{L^2}\|g\|_{L^\infty}$; then a $3\eta$-argument.
- **(F4) A weird function exists** (BNP Lemma 5.1 + Lemma 5.2 + Theorem 5.4). There is a unitary-valued $U\in L^\infty(\mathbb M_2)$
  with $d_U=\|U\|_{L^p}=1$ and $h_U<1$, for every $p\in[2,\infty)$ (the construction does not involve $p$). I re-checked the
  proof: $U=\bar zQ^{-1}A$ with $A=\Psi\Psi^*$, $B=\Psi^*\Psi$ (Wiener–Masani, $\Psi^{\pm1}\in H^\infty$ because $B$ is bounded
  with bounded inverse), $A^2=QQ^*$ ($Q^{\pm1}\in H^\infty$), so $AU^*=zQ\in H^\infty_0$; p.b.a. by Lemma 5.2; if $h_U=1$, a
  maximizing vector $f$ exists by compactness ((F3), resp. (F3') + Montel when $p=2$), forces $|f|\equiv1$ and $Uf\in H^2_-$, and
  Lemma 5.3 then produces a constant rank-one $C=C^*$ with $\operatorname{tr}(BC)\equiv1$, contradicting Lemma 5.1. (Minor gap in
  BNP's Lemma 5.1: the parametrization of rank-one $C$ assumes $c_{11}\neq0$; if $c_{11}=0$ then $C=\operatorname{diag}(0,d)$ and
  $\operatorname{tr}(BC)=d(1-\alpha)\equiv1$ contradicts the independence of $\alpha$ and $\mathbf 1$. Harmless.)

## 2. Möbius covariance

Fix $r\in(-1,1)$ and $\phi_r(z)=\frac{z-r}{1-rz}$. Then $\phi_r'(z)=\frac{1-r^2}{(1-rz)^2}$ and $\phi_r^{-1}=\phi_{-r}$. For
$s\in\mathbb R$ put $\phi_r'(z)^s:=(1-r^2)^s\exp(-2s\operatorname{Log}(1-rz))$ (principal Log; $\operatorname{Re}(1-rz)>0$ on
$\overline{\mathbb D}$). This is analytic and zero-free near $\overline{\mathbb D}$, $|\phi_r'(\zeta)^s|=|\phi_r'(\zeta)|^s$ and
$\phi_r'^{\,s}\phi_r'^{\,t}=\phi_r'^{\,s+t}$. On $\mathbb T$,
$$|\phi_r'(\zeta)|=\frac{1-r^2}{|1-r\zeta|^2}=:P_r(\zeta)\quad(\text{Poisson kernel at }r),\qquad
\frac{\zeta\,\phi_r'(\zeta)}{\phi_r(\zeta)}=P_r(\zeta)>0, \tag{2.1}$$
the second because $\zeta-r=\zeta(1-r\bar\zeta)$ gives $(1-r\zeta)(\zeta-r)=\zeta|1-r\zeta|^2$. $\phi_r$ is an
orientation-preserving diffeomorphism of $\mathbb T$ with Jacobian $P_r$, so
$$\int_{\mathbb T}G(\phi_r(\zeta))\,P_r(\zeta)\,dm(\zeta)=\int_{\mathbb T}G\,dm\qquad(G\in L^1). \tag{2.2}$$
For $s\ge0$ and a function $F$ on $\mathbb T$ (scalar, vector or matrix valued) define
$$V^s_rF:=(F\circ\phi_r)\cdot(\phi_r')^s .$$

**Lemma 2.1** [proved, unaudited]. Let $X$ be a finite-dimensional normed space, $1\le t<\infty$.
(i) $\|V^{1/t}_rF\|_{L^t(X)}=\|F\|_{L^t(X)}$, and $\|V^0_rF\|_{L^\infty}=\|F\|_{L^\infty}$.
(ii) $V^s_{-r}V^s_r=\mathrm{id}$; so $V^{1/t}_r$ is an isometric bijection of $L^t(X)$ (and $V^0_r$ of $L^\infty(X)$).
(iii) $V^{1/t}_r$ maps $H^t$ onto $H^t$ ($1\le t<\infty$), $V^0_r$ maps $H^\infty$ onto $H^\infty$ (entrywise for vectors/matrices).
(iv) $V^s_rF\cdot V^u_rG=V^{s+u}_r(FG)$ (matrix product, pointwise a.e.).

*Proof.* (i) $|V^{1/t}_rF|^t=|F\circ\phi_r|^tP_r$; apply (2.2). (ii) $1-r\phi_{-r}(w)=\frac{1-r^2}{1+rw}$, so with principal
branches $\phi_r'(\phi_{-r}(w))^{s}=(1-r^2)^{-s}(1+rw)^{2s}$, while $\phi_{-r}'(w)^{s}=(1-r^2)^s(1+rw)^{-2s}$; the product is $1$,
hence $V^s_{-r}V^s_rF=F$. (iii) For a polynomial $F$, $V^{1/t}_rF$ is analytic near $\overline{\mathbb D}$, hence in $H^t$;
polynomials are dense in $H^t$ ($t<\infty$), $V^{1/t}_r$ is isometric and $H^t$ is closed in $L^t$. For $t=\infty$: $F\circ\phi_r$
is bounded analytic, and since $\phi_r$ is conformal across $\mathbb T$ its nontangential boundary values are $F(\phi_r(\zeta))$ a.e.
Ontoness follows from (ii) applied with $-r$. (iv) is the identity $\phi_r'^{\,s}\phi_r'^{\,u}=\phi_r'^{\,s+u}$. $\square$

**Lemma 2.2** [proved, unaudited]. $V^{1/2}_r$ is unitary on $L^2(\mathbb C^m)$ and $V^{1/2}_r\mathbb P_-=\mathbb P_-V^{1/2}_r$.

*Proof.* Unitary by Lemma 2.1(i),(ii). It maps $H^2$ onto $H^2$ (Lemma 2.1(iii)), hence $H^2_-=(H^2)^\perp$ onto $H^2_-$, so it
commutes with the orthogonal projections. $\square$

**Proposition 2.3** (covariance) [proved, unaudited]. Let $2\le p<\infty$, $\Phi\in L^p(\mathbb M_{m,n})$, $V_r:=V^{1/p}_r$.
(a) $H_{V_r\Phi}\,V^{1/q}_r=V^{1/2}_r\,H_\Phi$ on $H^q(\mathbb C^n)$ (with $V^{1/q}_r:=V^0_r$ if $q=\infty$). Hence
$h_{V_r\Phi}=h_\Phi$.
(b) $d_{V_r\Phi}=d_\Phi$.
(c) Put $W_r\Theta:=z\cdot V^{1/p'}_r(\bar z\Theta)$. Then $W_r$ is an isometric bijection of $L^{p'}(\mathbf S_1^{n,m})$ mapping
$H^{p'}_0$ onto $H^{p'}_0$, and $\langle V_r\Phi,W_r\Theta\rangle=\langle\Phi,\Theta\rangle$.
(d) $V_r$ maps $H^p$ onto $H^p$, respectable functions onto respectable functions, weird onto weird.

*Proof.* (a) For $g\in H^q$, $\Phi g\in L^2$ (Hölder, $\frac1p+\frac1q=\frac12$), and by Lemma 2.1(iv) and Lemma 2.2,
$H_{V_r\Phi}(V^{1/q}_rg)=\mathbb P_-\big(V^{1/2}_r(\Phi g)\big)=V^{1/2}_r\mathbb P_-(\Phi g)=V^{1/2}_rH_\Phi g$. As $V^{1/q}_r$ is
an isometric bijection of $H^q$ and $V^{1/2}_r$ is isometric, $h_{V_r\Phi}=h_\Phi$.
(b) $V_r$ is an isometric bijection of $L^p(\mathbb M_{m,n})$ with $V_r(H^p)=H^p$ (Lemma 2.1).
(c) $\Theta\in H^{p'}_0\iff\bar z\Theta\in H^{p'}$, and $V^{1/p'}_r$ preserves $H^{p'}$; the inverse is $zV^{1/p'}_{-r}(\bar z\,\cdot)$;
$\|W_r\Theta(\zeta)\|_{\mathbf S_1}=\|\Theta(\phi_r(\zeta))\|_{\mathbf S_1}P_r(\zeta)^{1/p'}$, so $W_r$ is isometric by (2.2). For
the pairing, $W_r\Theta(\zeta)=\zeta\,\overline{\phi_r(\zeta)}\,\Theta(\phi_r(\zeta))\,\phi_r'(\zeta)^{1/p'}$, hence by
Lemma 2.1(iv) and (2.1)
$$\operatorname{tr}\big(V_r\Phi\cdot W_r\Theta\big)(\zeta)=\operatorname{tr}(\Phi\Theta)(\phi_r(\zeta))\cdot
\frac{\zeta\,\phi_r'(\zeta)}{\phi_r(\zeta)}=\operatorname{tr}(\Phi\Theta)(\phi_r(\zeta))\,P_r(\zeta),$$
and (2.2) gives $\langle V_r\Phi,W_r\Theta\rangle=\langle\Phi,\Theta\rangle$. (d) From (a), (b) and $V_r(H^p)=H^p$. $\square$

(Remark: (c) is not needed for (b), but it is what makes the dual test functions in Proposition 3.5 work.)

## 3. Decoupling of a fixed function and a concentrated one

Throughout §3, $r_k\in(0,1)$, $r_k\to1$; $\phi_k:=\phi_{r_k}$, $P_k:=P_{r_k}$, $V^s_k:=V^s_{r_k}$, and $V_k:=V^{1/p}_k$.
$|\cdot|$ denotes a fixed norm on the relevant finite-dimensional space (Euclidean, operator or trace norm).

**Lemma 3.1** (geometry) [proved, unaudited]. If $K\subset\mathbb T\setminus\{1\}$ is closed, then $\phi_k\to-1$ and $P_k\to0$
uniformly on $K$.

*Proof.* $\phi_r(\zeta)+1=\frac{(1-r)(1+\zeta)}{1-r\zeta}$ and $|1-r\zeta|\ge|1-\zeta|-(1-r)$. If $|1-\zeta|\ge\delta$ on $K$ and
$1-r<\delta/2$, then $|\phi_r(\zeta)+1|\le4(1-r)/\delta$ and $P_r(\zeta)\le4(1-r^2)/\delta^2$. $\square$

**Lemma 3.2** (dislocations are weakly null) [proved, unaudited]. Let $1<t<\infty$, $G\in L^t(X)$, and $a_k\in(-1,1)$ with
$|a_k|\to1$. Then $V^{1/t}_{a_k}G\rightharpoonup0$ weakly in $L^t(X)$.

*Proof.* The sequence is bounded (Lemma 2.1), and $L^\infty$ is dense in the dual $L^{t'}$, so it suffices to show
$I_k:=\int|G\circ\phi_{a_k}|\,P_{a_k}^{1/t}\,dm\to0$. Substituting $\zeta=\phi_{-a_k}(w)$ in (2.2) and using
$|\phi_a'(\phi_{-a}(w))|=1/|\phi_{-a}'(w)|=1/P_{-a}(w)$ (chain rule),
$I_k=\int|G|\,P_{-a_k}^{1/t'}\,dm$. Given $\eta>0$ choose $M$ with $\|\,|G|\mathbf 1_{\{|G|>M\}}\|_{L^t}<\eta$; since
$\|P^{1/t'}\|_{L^{t'}}=1$, $I_k\le\eta+M\int P_{-a_k}^{1/t'}dm$. Pass to a subsequence with $-a_k\to\pm1$, say $\to\zeta_*$; for an
arc $A\ni\zeta_*$, Hölder gives $\int_AP^{1/t'}\le m(A)^{1/t}$, and $P_{-a_k}\to0$ uniformly off $A$ (Lemma 3.1, up to the rotation
$\zeta\mapsto-\zeta$). Hence $\limsup I_k\le\eta+Mm(A)^{1/t}$; let $m(A)\to0$, then $\eta\to0$. Every subsequence has a further
subsequence with $I_k\to0$, so $I_k\to0$. $\square$

**Lemma 3.3** (norm splitting) [proved, unaudited]. Let $1\le t<\infty$ and $A,B\in L^t(X)$. Then
$\|A+V^{1/t}_kB\|^t_{L^t}\to\|A\|^t_{L^t}+\|B\|^t_{L^t}$.

*Proof.* Fix $\eta>0$ and an open arc $N\ni-1$ with $\int_N|B|^t<\eta$. Put $S_k:=\mathbb T\setminus\phi_k^{-1}(N)$. By Lemma 3.1,
for every open arc $N'\ni1$ we have $\phi_k(\mathbb T\setminus N')\subset N$ for large $k$, i.e. $S_k\subset N'$; hence
$m(S_k)\to0$. By (2.2), $\int_{\mathbb T\setminus S_k}|V^{1/t}_kB|^t=\int_N|B|^t<\eta$, so
$\|V^{1/t}_kB\|^t_{L^t(S_k)}\in(\|B\|_t^t-\eta,\|B\|_t^t]$. By Minkowski,
$\big|\,\|A+V^{1/t}_kB\|_{L^t(\mathbb T\setminus S_k)}-\|A\|_{L^t(\mathbb T\setminus S_k)}\big|<\eta^{1/t}$ and
$\big|\,\|A+V^{1/t}_kB\|_{L^t(S_k)}-\|V^{1/t}_kB\|_{L^t(S_k)}\big|\le\|A\|_{L^t(S_k)}\to0$, while
$\|A\|_{L^t(\mathbb T\setminus S_k)}\to\|A\|_t$ (absolute continuity, $m(S_k)\to0$). Adding the $t$-th powers of the two pieces,
$\limsup_k\big|\|A+V^{1/t}_kB\|_t^t-\|A\|_t^t-\|B\|_t^t\big|\le\omega(\eta)$, where $\omega(\eta)\to0$ as $\eta\to0$ (continuity of
$(x,y)\mapsto x^t+y^t$ on bounded sets). $\square$

**Lemma 3.4** (two-profile lower bound) [proved, unaudited]. Let $1<t<\infty$, $f_k\in L^t(\mathbb C^n)$, $g_k:=V^{1/t}_{-r_k}f_k$
(so $f_k=V^{1/t}_kg_k$). If $f_k\rightharpoonup f$ and $g_k\rightharpoonup g$ weakly in $L^t$, then
$\|f\|_t^t+\|g\|_t^t\le\liminf_k\|f_k\|_t^t$.

*Proof.* Let $K\subset\mathbb T\setminus\{1\}$ and $L\subset\mathbb T\setminus\{-1\}$ be closed arcs, and $N\ni-1$ an open arc with
$N\cap L=\varnothing$. By Lemma 3.1, $\phi_k(K)\subset N$ for large $k$, so $K\cap\phi_k^{-1}(L)=\varnothing$ and
$$\|f_k\|_t^t\ge\int_K|f_k|^t+\int_{\phi_k^{-1}(L)}|f_k|^t=\int_K|f_k|^t+\int_L|g_k|^t,$$
the equality by $|f_k|^t=|g_k\circ\phi_k|^tP_k$ and (2.2). Restriction to $K$ (to $L$) is bounded linear, so $f_k|_K\rightharpoonup
f|_K$ in $L^t(K)$ and $g_k|_L\rightharpoonup g|_L$ in $L^t(L)$; norms are weakly lower semicontinuous. Hence
$\liminf\|f_k\|_t^t\ge\int_K|f|^t+\int_L|g|^t$. Let $K\uparrow\mathbb T\setminus\{1\}$, $L\uparrow\mathbb T\setminus\{-1\}$
(monotone convergence). $\square$

(Without the change of frame this fails: weak convergence alone gives no Brezis–Lieb splitting, e.g. $1+z^k\rightharpoonup1$ in
$H^t$ with $\|1+z^k\|_t^t=\int|1+\zeta|^tdm\neq2$ for $t\neq2$. The two frames make the two pieces live on disjoint arcs.)

**Proposition 3.5** (distance, lower bound) [proved, unaudited]. Let $2\le p<\infty$, $\Phi,W\in L^p(\mathbb M_{m,n})$, $\epsilon>0$,
$X_k:=\Phi+\epsilon V_kW$. Then $\liminf_kd_{X_k}^p\ge d_\Phi^p+\epsilon^pd_W^p$.

*Proof.* By (F1) pick $\Theta_1,\Theta_2\in H^{p'}_0(\mathbb M_{n,m})$ with $\|\Theta_j\|_{L^{p'}(\mathbf S_1)}\le1$,
$\langle\Phi,\Theta_1\rangle=d_\Phi$, $\langle W,\Theta_2\rangle=d_W$. For $\alpha,\beta\ge0$, not both $0$, let
$\Xi_k:=\alpha\Theta_1+\beta W_{r_k}\Theta_2\in H^{p'}_0$ ($W_r$ from Proposition 2.3(c)). Then
$$\langle X_k,\Xi_k\rangle=\alpha d_\Phi+\beta\epsilon d_W+\alpha\epsilon\langle V_kW,\Theta_1\rangle+\beta\langle\Phi,W_{r_k}\Theta_2\rangle,$$
using $\langle V_kW,W_{r_k}\Theta_2\rangle=\langle W,\Theta_2\rangle$ (Prop. 2.3(c)). The last two terms tend to $0$: $V_kW\rightharpoonup0$
in $L^p$ and $W_{r_k}\Theta_2=z\,V^{1/p'}_k(\bar z\Theta_2)\rightharpoonup0$ in $L^{p'}$ (Lemma 3.2 with $t=p$, resp. $t=p'\in(1,2]$).
Since $\|\Xi_k(\zeta)\|_{\mathbf S_1}=\|\alpha\bar z\Theta_1(\zeta)+\beta V^{1/p'}_k(\bar z\Theta_2)(\zeta)\|_{\mathbf S_1}$,
Lemma 3.3 ($t=p'$, trace norm) gives $\|\Xi_k\|^{p'}_{L^{p'}(\mathbf S_1)}\to\alpha^{p'}\|\Theta_1\|^{p'}+\beta^{p'}\|\Theta_2\|^{p'}
\le\alpha^{p'}+\beta^{p'}$. By the elementary half of (F1), $d_{X_k}\ge|\langle X_k,\Xi_k\rangle|/\|\Xi_k\|$, so
$$\liminf_kd_{X_k}\ge\frac{\alpha d_\Phi+\beta\epsilon d_W}{(\alpha^{p'}+\beta^{p'})^{1/p'}}.$$
Take $(\alpha,\beta)=(d_\Phi^{p-1},(\epsilon d_W)^{p-1})$ (if both vanish there is nothing to prove): the right side is
$(d_\Phi^p+\epsilon^pd_W^p)^{1-1/p'}=(d_\Phi^p+\epsilon^pd_W^p)^{1/p}$. $\square$

**Proposition 3.6** (Hankel norm, upper bound, $2<p<\infty$) [proved, unaudited]. With $X_k$ as in Proposition 3.5,
$\limsup_kh_{X_k}^p\le h_\Phi^p+\epsilon^ph_W^p$.

*Proof.* Here $2<q<\infty$. Pass to a subsequence along which $h_{X_k}$ converges to the limsup. Choose $f_k\in H^q(\mathbb C^n)$,
$\|f_k\|_q=1$, $\|H_{X_k}f_k\|_2\ge h_{X_k}-\frac1k$, and put $g_k:=V^{1/q}_{-r_k}f_k\in H^q$ (Lemma 2.1), $\|g_k\|_q=1$. $H^q$ is
reflexive and weakly closed in $L^q$; pass to a further subsequence with $f_k\rightharpoonup f$, $g_k\rightharpoonup g$ in $H^q$. By
Proposition 2.3(a), $H_{V_kW}f_k=H_{V_kW}V^{1/q}_kg_k=V^{1/2}_kH_Wg_k$, so
$$H_{X_k}f_k=H_\Phi f_k+\epsilon V^{1/2}_kH_Wg_k=H_\Phi f+\epsilon V^{1/2}_kH_Wg+o(1)\quad\text{in }L^2,$$
because compact operators (F3) map weakly convergent sequences to norm convergent ones and $V^{1/2}_k$ is unitary. Expanding,
$\|H_\Phi f+\epsilon V^{1/2}_kH_Wg\|^2=\|H_\Phi f\|^2+\epsilon^2\|H_Wg\|^2+2\epsilon\operatorname{Re}\langle H_\Phi f,V^{1/2}_kH_Wg\rangle$,
and the cross term $\to0$ by Lemma 3.2 ($t=2$). Hence, with $x=\|f\|_q$, $y=\|g\|_q$,
$$\lim_kh_{X_k}^2\le h_\Phi^2x^2+\epsilon^2h_W^2y^2\le(x^q+y^q)^{2/q}\,(h_\Phi^p+\epsilon^ph_W^p)^{2/p}\le(h_\Phi^p+\epsilon^ph_W^p)^{2/p},$$
by Hölder in $\mathbb R^2$ with the conjugate exponents $\frac q2,\frac p2$ ($\frac2q+\frac2p=1$) and by Lemma 3.4 ($t=q$):
$x^q+y^q\le\liminf\|f_k\|_q^q=1$. $\square$

**Proposition 3.6′** (Hankel norm, upper bound, $p=2$) [proved, unaudited]. For $p=2$ ($q=\infty$),
$\limsup_kh_{X_k}^2\le h_\Phi^2+\epsilon^2h_W^2$.

*Proof.* Same as 3.6 with $g_k:=f_k\circ\phi_{-r_k}$, $\|g_k\|_\infty=\|f_k\|_\infty=1$, and Montel's theorem instead of weak
compactness: along a subsequence $f_k\to f$, $g_k\to g$ locally uniformly in $\mathbb D$, with $\|f\|_\infty,\|g\|_\infty\le1$. By
(F3′), $H_\Phi f_k\to H_\Phi f$ and $H_Wg_k\to H_Wg$ in $L^2$, and $H_{V_kW}f_k=V^{1/2}_kH_Wg_k$ (Prop. 2.3(a) with $V^0$). The
cross term vanishes as before, so $\lim h_{X_k}^2\le h_\Phi^2\|f\|_\infty^2+\epsilon^2h_W^2\|g\|^2_\infty\le h_\Phi^2+\epsilon^2h_W^2$.
No splitting lemma is needed (this is the $p=2$ case of Hölder: $\frac q2=\infty$, $\frac p2=1$). $\square$

**Proposition 3.7** (exact decoupling, $2<p<\infty$) [proved, unaudited]. With $X_k=\Phi+\epsilon V_kW$:
$d_{X_k}^p\to d_\Phi^p+\epsilon^pd_W^p$ and $h_{X_k}^p\to h_\Phi^p+\epsilon^ph_W^p$.

*Proof.* Lower bound for $d$ and upper bound for $h$: Propositions 3.5, 3.6. Upper bound for $d$: let $Q_1,Q_2$ be best
approximants of $\Phi,W$ (they exist: $L^p(\mathbb M_{m,n})$ is reflexive and $H^p$ is weakly closed). Then
$Q_1+\epsilon V_kQ_2\in H^p$ and $X_k-Q_1-\epsilon V_kQ_2=(\Phi-Q_1)+\epsilon V_k(W-Q_2)$, whose $p$-th power norm tends to
$d_\Phi^p+\epsilon^pd_W^p$ by Lemma 3.3 ($t=p$, operator norm). Lower bound for $h$: let $f_1,f_2\in H^q$ be unit maximizing vectors of
$H_\Phi,H_W$ (BNP Cor. 4.2), $\alpha,\beta\ge0$, $F_k:=\alpha f_1+\beta V^{1/q}_kf_2$. Since $V^{1/q}_kf_2\rightharpoonup0$ and
$V^{1/q}_{-r_k}f_1\rightharpoonup0$ in $H^q$ (Lemma 3.2), compactness gives $H_\Phi V^{1/q}_kf_2\to0$ and
$H_{V_kW}f_1=V^{1/2}_kH_W(V^{1/q}_{-r_k}f_1)\to0$; so $H_{X_k}F_k=\alpha H_\Phi f_1+\beta\epsilon V^{1/2}_kH_Wf_2+o(1)$ and
$\|H_{X_k}F_k\|^2\to\alpha^2h_\Phi^2+\beta^2\epsilon^2h_W^2$, while $\|F_k\|_q^q\to\alpha^q+\beta^q$ (Lemma 3.3). Optimizing over
$(\alpha,\beta)$ (equality case of the same Hölder inequality) gives $\liminf h_{X_k}\ge(h_\Phi^p+\epsilon^ph_W^p)^{1/p}$. $\square$

## 4. Main theorem

**Theorem 4.1** (= Theorem A) [proved, unaudited]. Let $2\le p<\infty$, $m,n\ge2$, $W\in L^p(\mathbb M_{m,n})$ weird,
$\Phi\in L^p(\mathbb M_{m,n})$, $\epsilon>0$. There is $r_0<1$ such that $\Phi+\epsilon V^{1/p}_rW$ is weird for every $r\in(r_0,1)$.

*Proof.* If not, there are $r_k\to1$ with $X_k=\Phi+\epsilon V^{1/p}_{r_k}W$ not weird, i.e. $X_k\in H^p$ or $h_{X_k}=d_{X_k}$; in
both cases $h_{X_k}\ge d_{X_k}$. By Propositions 3.5 and 3.6/3.6′,
$$\liminf_kd_{X_k}^p\ge d_\Phi^p+\epsilon^pd_W^p\quad\text{and}\quad\limsup_kh_{X_k}^p\le h_\Phi^p+\epsilon^ph_W^p .$$
(For $p=2$ both are read with exponent 2.) Now $h_\Phi\le d_\Phi$ by (F2) and $h_W<d_W$ because $W$ is weird, so
$h_\Phi^p+\epsilon^ph_W^p<d_\Phi^p+\epsilon^pd_W^p$, hence $h_{X_k}<d_{X_k}$ for large $k$, a contradiction. $\square$

**Lemma 4.2** (embedding) [proved, unaudited]. If $U\in L^p(\mathbb M_2)$ is weird, then
$\widetilde U:=\begin{pmatrix}U&\mathbf 0\\\mathbf 0&\mathbf 0\end{pmatrix}\in L^p(\mathbb M_{m,n})$ is weird ($m,n\ge2$), with
$h_{\widetilde U}=h_U$ and $d_{\widetilde U}=d_U$.

*Proof.* Write $f=(f',f'')$ with $f'\in H^q(\mathbb C^2)$. Then $H_{\widetilde U}f=(H_Uf',0)$ and $\|f'\|_q\le\|f\|_q$, with
equality for $f''=0$; so $h_{\widetilde U}=h_U$. $d_{\widetilde U}\le d_U$ by using $Q\oplus\mathbf 0$. Conversely, for
$\widetilde Q\in H^p(\mathbb M_{m,n})$ with upper-left $2\times2$ block $Q'\in H^p(\mathbb M_2)$, compression to the first two
coordinates does not increase the operator norm, so $\|(\widetilde U-\widetilde Q)(\zeta)\|\ge\|(U-Q')(\zeta)\|$ and
$d_{\widetilde U}\ge d_U$. $\square$

**Corollary 4.3** (= Corollary B) [proved, unaudited; existence input (F4)]. For $2\le p<\infty$ and $m,n\ge2$:
(i) the weird functions form an open dense subset of $L^p(\mathbb M_{m,n})$;
(ii) the respectable set has empty interior (it is nowhere dense);
(iii) $\Phi_0=\operatorname{diag}(\bar z,\mathbf 0)$ is not an interior point. Explicitly, with BNP's $U$ and $\widetilde U$ as in
Lemma 4.2, for each $\epsilon>0$ the function $\Phi_0+\epsilon V^{1/p}_r\widetilde U$ is weird for $r$ close to $1$, and
$\|\epsilon V^{1/p}_r\widetilde U\|_{L^p}=\epsilon$ exactly (because $\|\widetilde U(\zeta)\|=1$ a.e. and Lemma 2.1(i)). Pointwise,
$\|\epsilon V^{1/p}_r\widetilde U(\zeta)\|=\epsilon P_r(\zeta)^{1/p}$: the perturbation is $\epsilon(\frac{1+r}{1-r})^{1/p}$ near
$\zeta=1$ and $\epsilon(\frac{1-r}{1+r})^{1/p}$ near $\zeta=-1$.

*Proof.* Weird is open (NOTE §3, from continuity of $h$ and $d$). Density: Theorem 4.1 with $W=\widetilde U$ (weird by (F4) and
Lemma 4.2). (ii) and (iii) follow. $\square$

**Size of the gap** (from Proposition 3.7, $2<p<\infty$, $\Phi=\Phi_0$, $W=\widetilde U$, so $d_\Phi=h_\Phi=d_W=1$, $h_W=a_*:=h_U<1$):
$$\lim_{r\to1}\big(d_{X_r}-h_{X_r}\big)=(1+\epsilon^p)^{1/p}-(1+\epsilon^pa_*^p)^{1/p}=\tfrac{\epsilon^p}{p}(1-a_*^p)+O(\epsilon^{2p}).$$

**What the weird perturbation does to the best approximant** [proved, unaudited]. Let $X$ be weird, $2\times2$, with
$\|X-\Phi_0\|_{L^p}<\frac12-\delta$, and $Q$ its best approximant (unique, BNP Cor. 6.5). Then $X-Q$ is p.b.a. and weird (BNP §5 Remark), so by
Proposition 5.1 $\|X-Q-\Phi_0\|_{L^p}\ge\frac12$, hence $\|Q\|_{L^p}\ge\delta$. So near $\Phi_0$ the best approximant of a weird
function is never close to $0$, even though $0$ is a best approximant of $\Phi_0$. (Consistent with Prop. 3.7, where $Q=0$ is an
*almost* best approximant of $X_r$: $\|X_r\|_p^p\to1+\epsilon^p$.)

## 5. BNP's relative statement, with an explicit radius

**Lemma 5.0** (matrix lemma; extends BNP Lemma 4.6) [proved, unaudited]. Let $A\in\mathbb M_{m,n}$, $B\in\mathbb M_{n,m}$ with
$|\operatorname{tr}(AB)|=\|A\|\,\|B\|_{\mathbf S_1}$ and $\operatorname{rank}B\ge2$. Then the space of maximizing vectors of $A$ has
dimension $\ge2$, i.e. $s_1(A)=s_0(A)$.

*Proof.* SVD: $B=\sum_{j=1}^R\lambda_jx_jy_j^*$, $R=\operatorname{rank}B$, $\lambda_j>0$, $(x_j)\subset\mathbb C^n$ and
$(y_j)\subset\mathbb C^m$ orthonormal. Then $|\operatorname{tr}(AB)|=|\sum_j\lambda_jy_j^*Ax_j|\le\sum_j\lambda_j\|Ax_j\|\le
\|A\|\sum_j\lambda_j=\|A\|\,\|B\|_{\mathbf S_1}$. Equality forces $\|Ax_j\|=\|A\|$ for all $j\le R$; the maximizing vectors of $A$
(with $0$) form the eigenspace of $A^*A$ for $\|A\|^2$, which then contains the orthonormal $x_1,x_2$. $\square$

**Proposition 5.1** [proved, unaudited]. Let $2\le p<\infty$, $m,n\ge2$. If $\Phi\in L^p(\mathbb M_{m,n})$ is p.b.a. and weird,
then $\|\Phi(\zeta)-\Phi_0(\zeta)\|\ge\frac12$ for a.e. $\zeta$; in particular $\|\Phi-\Phi_0\|_{L^p}\ge\frac12$ and even
$\|\Phi-\Phi_0\|_{L^1}\ge\frac12$. Hence every p.b.a. $\Phi$ with $\|\Phi-\Phi_0\|_{L^p}<\frac12$ is respectable (BNP's claim).

*Proof.* $Q=0$ is a best approximant. Let $\Psi$ be a dual extremal function (F1). Then
$d_\Phi=\langle\Phi,\Psi\rangle\le\int\|\Phi\|\,\|\Psi\|_{\mathbf S_1}dm\le\|\Phi\|_{L^p}\|\Psi\|_{L^{p'}(\mathbf S_1)}\le d_\Phi$, so
$|\operatorname{tr}(\Phi\Psi)|=\|\Phi\|\,\|\Psi\|_{\mathbf S_1}$ a.e. The minors of $\Psi$ lie in Hardy classes, so
$\operatorname{rank}\Psi(\zeta)$ is a.e. constant; it is not $0$ ($\Psi\neq0$) and not $1$ (else $\Phi$ is respectable, BNP Thm
4.4(iii)); so it is $\ge2$ a.e. By Lemma 5.0, $s_0(\Phi(\zeta))=s_1(\Phi(\zeta))=:\rho(\zeta)$ a.e. Since
$s_j(A)=\min_{\operatorname{rank}K\le j}\|A-K\|$, $|s_j(A)-s_j(B)|\le\|A-B\|$; with $s_0(\Phi_0)=1$, $s_1(\Phi_0)=0$ this gives
$\|\Phi-\Phi_0\|\ge\max(|\rho-1|,\rho)\ge\frac12$ a.e. Finally a p.b.a. $\Phi$ with $\|\Phi-\Phi_0\|_{L^p}<\frac12$ is $\neq0$, hence
$d_\Phi=\|\Phi\|_{L^p}>0$, so $\Phi\notin H^p$ and it is respectable. $\square$

So the relative interior of BNP is genuine, but it does not survive in $L^p$ (Corollary 4.3): the weird functions near $\Phi_0$ are
exactly the ones whose best approximant is far from $0$ (end of §4).

## 6. Higher orders (BNP §6)

For square $\Phi\in L^p(\mathbb M_n)$ and $1\le k\le n$, BNP define $H^{\{k\}}_\Phi:H^q(\mathbf S_2^{n,k})\to H^2_-(\mathbf S_2^{n,k})$,
$F\mapsto\mathbb P_-\Phi F$; $\|H^{\{n\}}_\Phi\|=d_\Phi$ (Thm 6.1), $\|H^{\{1\}}_\Phi\|=h_\Phi$, and the order of $\Phi$ is the least $k$
with $\|H^{\{k\}}_\Phi\|=d_\Phi$.

**Proposition 6.1** [proved, unaudited]. For each $k$, the set $\mathcal O_{>k}=\{\Phi:\|H^{\{k\}}_\Phi\|<d_\Phi\}$ of functions of
order $>k$ is open in $L^p(\mathbb M_n)$, and if it is nonempty it is dense. ($k=1$, $n\ge2$: Corollary 4.3.)

*Proof.* Openness: $\Phi\mapsto\|H^{\{k\}}_\Phi\|$ and $\Phi\mapsto d_\Phi$ are 1-Lipschitz ($\|\Phi F\|_{L^2(\mathbf S_2)}\le
\|\Phi\|_{L^p}\|F\|_{L^q(\mathbf S_2)}$ since $\|AF\|_{\mathbf S_2}\le\|A\|\,\|F\|_{\mathbf S_2}$). Density: repeat §2–§4 with
$\mathbb C^n$ replaced by $\mathbf S_2^{n,k}$ (column-by-column action): Proposition 2.3(a) holds verbatim, compactness (F3) holds by
the same trigonometric-polynomial argument, Lemmas 3.2–3.4 hold for any finite-dimensional normed space, and
$\|H^{\{k\}}_\Phi\|\le d_\Phi$ replaces (F2). $\square$

Whether $\mathcal O_{>k}\neq\varnothing$ for $2\le k<n$ is not settled here [open]. BNP construct only order 2 in $\mathbb M_2$.
$U\oplus\mathbf 0$ has order exactly 2 in $\mathbb M_n$: order $\ge2$ by Lemma 4.2 ($h=h_U<1=d$), and order $\le2$ because
restricting $H^{\{2\}}_{U\oplus\mathbf 0}$ to $F=\binom{F'}{\mathbf 0}$, $F'\in H^q(\mathbf S_2^2)$, gives
$\|H^{\{2\}}_{U\oplus\mathbf 0}\|\ge\|\mathbf H_U\|=d_U=1$ (BNP Thm 6.1). The same restriction shows that $U\oplus U$ has order
$\le2$. Block sums of order-2 functions therefore do not obviously raise the order.

## 7. The $L^\infty$ topology (side question S2) — partial result, question open

The perturbations of Corollary 4.3 have $\|\epsilon V_rW\|_{L^\infty}=\epsilon\|W\|_\infty(\frac{1+r}{1-r})^{1/p}\to\infty$. This is
forced in part, as the next result shows.

**Question (S2)** [open]. Is there $\delta>0$ such that every $\Phi$ with $\|\Phi-\Phi_0\|_{L^\infty}<\delta$ is respectable
($2\times2$, distance still in $L^p$)?

**Reduction** [proved, unaudited]. (S2) is equivalent to: (S2-L) there is $\delta>0$ such that no p.b.a. weird $G$ satisfies
$\|G-(\Phi_0-Q)\|_{L^\infty}<\delta$ for some $Q\in H^p(\mathbb M_2)$. (If $\Phi=\Phi_0+E$ is weird with best approximant $Q$, then
$G=\Phi-Q$ is p.b.a. and weird and $G-(\Phi_0-Q)=E$; conversely, given $G,Q$, the function $\Phi=G+Q$ has the respectability of $G$
and $\Phi-\Phi_0=G-(\Phi_0-Q)$.)

**Proposition 7.1** [proved, unaudited]. Let $G\in L^p(\mathbb M_2)$ be p.b.a. and weird, and $\rho:=\|G(\cdot)\|$. Then
$G^*G=\rho^2I$ a.e. (both singular values equal $\rho$: Lemma 5.0 and the proof of Prop. 5.1); moreover $\rho>0$ a.e. by the
equality case of Hölder's inequality in that proof, since $\|\Psi(\zeta)\|_{\mathbf S_1}>0$ a.e. for the nonzero analytic $\Psi$.
So $G=\rho U$ with $U$ unitary a.e. Then for every $Q\in H^p(\mathbb M_2)$,
$$\|G-(\Phi_0-Q)\|_{L^\infty}\ \ge\ \tfrac12\operatorname*{ess\,inf}\rho .$$
Consequently, if $\Phi$ is weird with best approximant $Q$, then $\|\Phi-\Phi_0\|_{L^\infty}\ge\frac12\operatorname{ess\,inf}
\|(\Phi-Q)(\cdot)\|$. In particular a unitary-valued p.b.a. weird function is at $L^\infty$-distance $\ge\frac12$ from
$\Phi_0+H^\infty(\mathbb M_2)$.

*Proof.* Let $\mathcal K_G=\{x\in H^q(\mathbb C^2):Gx\in H^2_-\}$ (a linear space). Let $F$ be a maximizing vector of
$\mathbf H_G:H^q(\mathbf S_2^2)\to H^2_-(\mathbf S_2^2)$ (exists by compactness, as in (F3); for $p=2$ by (F3′) and Montel).
By BNP Thm 6.2(i) with the best approximant $0$, $GF\in H^2_-$, so both columns of $F$ lie in $\mathcal K_G$. (BNP state
Thms 6.2 and 6.4 for $2\le p<\infty$; their proofs are written for $p>2$, with $p=2$ left as an exercise, source lines 123–125.) If $\dim\mathcal K_G\le1$, the columns are
proportional, $\operatorname{rank}F=1$ a.e., and $G$ is respectable by BNP Thm 6.4. So $\dim\mathcal K_G\ge2$ and there is
$x\in\mathcal K_G\setminus\{0\}$ with $x_1(0)=0$. Put $Y=\Phi_0-Q$, $\delta=\|G-Y\|_\infty$ (assume finite), $c=\operatorname{ess\,inf}\rho$.
All of $Gx$, $(G-Y)x$, $Qx$ lie in $L^2$ (Hölder, $q\ge2$), $Qx\in H^2$, and $\mathbb P_-(\Phi_0x)=(\bar z\,x_1(0),0)=0$; hence
$\mathbb P_-(Yx)=0$, i.e. $Yx=\mathbb P_+(Yx)=\mathbb P_+((Y-G)x)$ (using $\mathbb P_+(Gx)=0$). So
$\|Yx\|_2\le\delta\|x\|_2$, while $\|Yx\|_2\ge\|Gx\|_2-\delta\|x\|_2=\|\rho x\|_2-\delta\|x\|_2\ge(c-\delta)\|x\|_2$. As $x\ne0$,
$\delta\ge c/2$. The consequence: $G=\Phi-Q$ is p.b.a. and weird, and $G-(\Phi_0-Q)=\Phi-\Phi_0$. For unitary $G$, $c=1$. $\square$

**Why this does not settle (S2)** [heuristic]. Prop. 7.1 forces a weird $\Phi$ with $\|\Phi-\Phi_0\|_\infty<\delta$ to have a residual
modulus $\rho=\|\Phi-Q\|$ with $\operatorname{ess\,inf}\rho\le2\delta$, and the vector $x$ of the proof must then satisfy
$\int\rho^2|x|^2\le4\delta^2\int|x|^2$, i.e. concentrate on $\{\rho\lesssim\delta\}$. Neither is absurd: residuals of $L^p$ best
approximation are only log-integrable, and already for scalar $p=2$ the residual of $\bar z+e$ is $\bar z+\mathbb P_-e$, where
$\mathbb P_-e$ is only BMO-small and can be large on small sets. The smallest missing statement is therefore:

**Missing lemma (S2-M)** [open]. There is $\delta>0$ such that if $\|\Phi-\Phi_0\|_\infty<\delta$, $Q$ is a best approximant of
$\Phi$ and $\rho=\|\Phi-Q\|$, then $\{x\in H^q(\mathbb C^2):(\Phi-Q)x\in H^2_-,\ x_1(0)=0,\ \int\rho^2|x|^2\le4\delta^2\int|x|^2\}=\{0\}$.

By the proof of Prop. 7.1, (S2-M) implies a positive answer to (S2). It is only a sufficient condition, since it also
constrains respectable $\Phi$. I have no evidence either way; the concentration mechanism of
§3 suggests trying to place a rescaled weird block where $\rho$ is small, which would give a negative answer.

## 8. Claims ledger (constructor A)

| claim | where | status |
|---|---|---|
| Möbius covariance of $d$, $h$, respectability (Prop. 2.3) | §2 | [proved, unaudited] |
| Dislocations weakly null; norm splitting; two-profile lower bound (Lemmas 3.1–3.4) | §3 | [proved, unaudited] |
| $\liminf d^p_{\Phi+\epsilon V_rW}\ge d_\Phi^p+\epsilon^pd_W^p$ (Prop. 3.5, $2\le p<\infty$) | §3 | [proved, unaudited] |
| $\limsup h^p_{\Phi+\epsilon V_rW}\le h_\Phi^p+\epsilon^ph_W^p$ (Props. 3.6, 3.6′) | §3 | [proved, unaudited] |
| exact decoupling limits (Prop. 3.7, $2<p<\infty$) | §3 | [proved, unaudited] |
| **Theorem 4.1**: $\Phi+\epsilon V_rW$ weird for $r$ near 1, any $\Phi$, any weird $W$ | §4 | [proved, unaudited] |
| **Corollary 4.3**: weird set open dense; respectable set has empty interior; $\Phi_0$ not interior ($2\le p<\infty$, $m,n\ge2$) | §4 | [proved, unaudited; input BNP Thm 5.4, re-checked in §1 (F4)] |
| best approximants of weird functions near $\Phi_0$ are $\ge\delta$ away from 0 | §4 end | [proved, unaudited] |
| Prop. 5.1: p.b.a. weird ⇒ $\|\Phi-\Phi_0\|\ge\frac12$ a.e. (BNP's relative claim, radius $\frac12$) | §5 | [proved, unaudited] |
| Prop. 6.1: order $>k$ set open, dense if nonempty | §6 | [proved, unaudited] |
| existence of functions of order $>k$, $2\le k<n$ | §6 | [open] |
| Prop. 7.1: $\|G-(\Phi_0-Q)\|_\infty\ge\frac12\operatorname{ess\,inf}\rho$ for p.b.a. weird $G=\rho U$ | §7 | [proved, unaudited] |
| (S2) $\Phi_0$ interior in the $L^\infty$ topology; missing lemma (S2-M) | §7 | [open] |
| transport identities (2.1), (2.2), Lemmas 2.1–2.2, Prop. 2.3(a),(c); rates in Lemmas 3.2–3.3 | `code_A/` | [numerical] |

**Numerical evidence** [numerical]. `code_A/check_transport.py` (output `check_transport.out`; single core, under 1 s)
tests the exact identities of §2 on random trigonometric polynomials for $r\in\{0.3,-0.5,0.7\}$, $p=3$: (2.1), (2.2), the
branch rule $\phi'^{1/p}\phi'^{1/p'}=\phi'$, $V^s_{-r}V^s_r=\mathrm{id}$ ($s=\frac1p,\frac1q,\frac12,\frac1{p'}$), the isometries
(operator and trace norms), $V(H)\subset H$, $\mathbb P_-V^{1/2}=V^{1/2}\mathbb P_-$, $W_r\Theta\in H_0$, the pairing identity, and
the Hankel covariance. All 51 checks hold to $\le4\cdot10^{-13}$. For $1-r=10^{-1},\dots,10^{-8}$ (graded Gauss–Legendre
quadrature), $|\langle V^{1/t}_rB,C\rangle|$ and the relative splitting error of Lemma 3.3 decay like $(1-r)^{1/3}$ for $t=3$:
the per-decade ratios approach $10^{1/3}\approx2.15$. For $t=\frac32$ the splitting error decays faster, reaching
$\sim3\cdot10^{-5}$ relative error at $1-r=10^{-8}$. This slow rate is the price of concentration. The proofs use only qualitative
convergence.

**Main remaining gap.** None for the question as posed (answer NO for all $2\le p<\infty$, $m,n\ge2$), pending audit. The only
external input is BNP Theorem 5.4 (existence of one weird function), whose proof I re-checked (§1, (F4)). Natural follow-ups:
(S2) the $L^\infty$-topology version, where the answer could differ; and whether functions of order $>2$ exist.
