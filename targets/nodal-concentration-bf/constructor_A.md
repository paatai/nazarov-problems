# Constructor A — nodal-concentration-bf (P100-Q3 / N095): lower tail at speed R² for Bargmann–Fock and white-noise fields

Author role: constructor A (first pass, 2026-12-08). Mechanism: white-noise representation $F=q*W$; truncation $q\mapsto q\chi_r$ gives an
exactly finite-range field $F_r$; box counts of $F_r$, made bounded by truncation at $M$ and made "stable" by discarding boxes with
near-critical points of $F_r$, are finite-range dependent bounded variables (Hoeffding at speed = number of boxes); the remainder
$G_r=F-F_r$ enters only through $\#\{\text{boxes where }\sup|G_r|\ge\mu\}$, which Borell–TIS controls at the same speed. A deterministic
tube lemma transfers components from $F_r$ to $F$. Tags: **[proved — audit pending]**, [conditional on X], [heuristic], [open].

## 0. Results of this pass
- **Theorem 1 (lower tail, optimal speed) [proved — audit pending]** (§5). Let $F=q*W$ satisfy (W1)–(W3) below (e.g. Bargmann–Fock,
  $q=\sqrt{2/\pi}e^{-|x|^2}$), $\nu$ its Nazarov–Sodin constant, $S\subset\mathbb R^2$ bounded open convex with $0\in S$. For every $\varepsilon>0$ there are
  $c=c(\varepsilon,q,S)>0$ and $R_0$ such that for $R\ge R_0$
  $$\mathbb P\{N_S(R;F)<(\nu-\varepsilon)\operatorname{vol}S(R)\}\le2\exp(-c\operatorname{vol}S(R)).$$
  Known before: $e^{-c_0R}$ (RV19 Thm 1.4(1)), $e^{-\gamma R}$ for all γ (BMR20 Cor. 1.6) for BF; polynomial in $R$ for $|K(x)|\lesssim|x|^{-\alpha}$, $\alpha>4$.
  Here: speed $R^2$ for BF and for every white-noise field with $|q(x)|\lesssim(1+|x|)^{-\beta}$, $\beta>2$.
- **Proposition 5 (speed optimal) [proved — audit pending]** (§6). For BF, $\mathbb P\{N_S(R;F)=0\}\ge p_0^{\operatorname{vol}S(R)+\sqrt2R\operatorname{per}S+2\pi}$, $p_0>0$.
- **Theorem 2 (upper tail) [conditional on Lemma U]** (§7). For BF: $\mathbb P\{N_S(R;F)>(\nu+\varepsilon)\operatorname{vol}S(R)\}\le7e^{-c\operatorname{vol}S(R)}$, provided
  Lemma U (joint exponential moments of unit-box counts) holds.
- **Proposition 6 (Lemma U is necessary) [proved — audit pending]** (§8). For finite-range white-noise fields, an upper tail bound at
  speed $R^2$ forces $\mathbb P\{N(F;\Lambda(0,1))\ge k\}\le Ce^{-ck}$.
- [heuristic/sketch] (§8) The edge-zero half of Lemma U follows from Jensen's formula + bounded joint densities; the remaining
  missing lemma is a two-variable "local Bezout" bound for analytic functions plus a joint small-ball estimate.

## 1. Setting, notation, standard facts
$W$ = white noise on $\mathbb R^2$ (isonormal Gaussian process on $L^2(\mathbb R^2)$). For $k\in L^2$, $(k*W)(x):=W(k(x-\cdot))$; covariance
$\mathbb E(k*W)(x)(k*W)(y)=\int k(x-z)k(y-z)\,dz$.

**Hypotheses.** $F=q*W$ with
(W1) $q\in C^3(\mathbb R^2)$ and $\partial^\alpha q\in L^2(\mathbb R^2)$ for $|\alpha|\le3$;
(W2) $|q(x)|\le A(1+|x|)^{-\beta}$ for all $x$, some $A<\infty$, $\beta>2$;
(W3) $q\not\equiv0$.
BF: $q(x)=\sqrt{2/\pi}e^{-|x|^2}$, $q*q(x)=\frac2\pi e^{-|x|^2/2}\int e^{-2|y-x/2|^2}dy=e^{-|x|^2/2}$.

**Truncation.** Fix a radial $\chi\in C_c^\infty(\mathbb R^2)$, $0\le\chi\le1$, $\chi=1$ on $B_1$, $\operatorname{supp}\chi\subset B_2$; $\chi_r=\chi(\cdot/r)$, $r\ge1$. Put
$q_r=q\chi_r$, $k_r=q(1-\chi_r)$, $F_r=q_r*W$, $G_r=k_r*W$.

Notation. $\Lambda(x,t)=x+[-t/2,t/2]^2$ (closed). For a function $u$ and a set $A$: $N(u;A)$ = number of connected components of
$Z(u)=u^{-1}(0)$ **contained in** $A$; $\mathrm{Crit}_\mu(u;A)=\{x\in A:|u(x)|\le\mu,\ |\nabla u(x)|\le\mu\}$ (μ-near-critical points).
$N_S(R;u)$ = number of components of $Z(u)$ contained in the open set $S(R)=RS$ (as in NS).

Standard facts used (with hypotheses).
- (F1) [Kolmogorov–Chentsov for Gaussian processes; e.g. Azaïs–Wschebor, *Level sets and extrema of random processes and fields*,
  2009, §1.4] If $k\in C^3$ with $\partial^\alpha k\in L^2$ for $|\alpha|\le3$, then $k*W$ has a version with $C^2$ sample paths and
  $\partial^\alpha(k*W)=(\partial^\alpha k)*W$ a.s. for $|\alpha|\le2$ (indeed $\mathbb E|\partial^\alpha(k*W)(x)-\partial^\alpha(k*W)(y)|^2\le|x-y|^2\|\nabla\partial^\alpha k\|_2^2$). Applies to
  $q$, $q_r$, $k_r$ (each $\partial^\alpha(q\chi_r)$, $\partial^\alpha(q(1-\chi_r))$, $|\alpha|\le3$, is in $L^2$ by Leibniz and (W1)). We use these versions;
  $F=F_r+G_r$ holds pointwise a.s. for a countable dense set, hence everywhere a.s. by continuity.
- (F2) [independence] If $V_1,\dots,V_k$ are pairwise disjoint Borel sets, the σ-algebras $\sigma\{W(\varphi):\varphi\in L^2(V_i)\}$ are independent
  (jointly Gaussian, uncorrelated). Since $\operatorname{supp}q_r\subset\bar B_{2r}$, $F_r|_A$ is measurable w.r.t. $W$ on $A+\bar B_{2r}$; hence families
  $F_r|_{A_1},\dots,F_r|_{A_k}$ with pairwise distances $>4r$ are independent. $F_r$ is stationary.
- (F3) [NS 2016, Theorem 1] $\rho=|\hat q|^2d\lambda$ satisfies $(\rho1)$ ($\int|\lambda|^4|\hat q|^2=c\sum_{|\alpha|=2}\|\partial^\alpha q\|_2^2<\infty$), $(\rho2)$ (absolutely
  continuous), $(\rho3)$ ($|\hat q|^2$ is a nonzero $L^1$ function). Hence with $S_\square=(-\frac12,\frac12)^2$: $\mathbb EN_{S_\square}(t;F)/t^2\to\nu$ and, for every bounded open
  convex $S\ni0$, $N_S(R;F)/\operatorname{vol}S(R)\to\nu$ in $L^1$.
- (F4) [Bulinskaya; NS 2016 §4.3, Lemma "zero is not a critical value"; Azaïs–Wschebor Prop. 6.12] a.s. there is no $x$ with
  $F(x)=0=|\nabla F(x)|$ ($F\in C^2$, $(F(x),\nabla F(x))$ non-degenerate Gaussian with bounded density). Consequence: for a compact $Q$,
  $\mathbb P\{\mathrm{Crit}_\mu(F;Q)\ne\varnothing\}\to0$ as $\mu\downarrow0$ (the events decrease, and by compactness and continuity their intersection is
  $\{\exists x\in Q:F(x)=0=\nabla F(x)\}$).
- (F5) [Borell–TIS; Adler–Taylor, *Random fields and geometry*, Thm 2.1.1] $(Z_t)_{t\in T}$ centered Gaussian, $T$ countable,
  $\sup_TZ_t<\infty$ a.s. Then $\mathbb E\sup_TZ<\infty$ and $\mathbb P\{\sup_TZ-\mathbb E\sup_TZ>u\}\le e^{-u^2/(2\sigma_T^2)}$, $\sigma_T^2=\sup_T\operatorname{Var}Z_t$.
- (F6) [Hoeffding's lemma] $X\in[0,M]$ a.s. ⇒ $\mathbb Ee^{\lambda(X-\mathbb EX)}\le e^{\lambda^2M^2/8}$ for all real λ.
- (F7) [Sobolev embedding $H^2\subset C^0$ in 2D] There is $C_{\rm Sob}$ with $\sup_{U}|\varphi|^2\le C_{\rm Sob}\sum_{|\alpha|\le2}\int_U|\partial^\alpha\varphi|^2$ for every closed
  unit square $U$ and $\varphi\in C^2(U)$. A square $Q$ of side $s\ge1$ is a union of unit squares contained in $Q$, so the same holds on $Q$.
- (F8) [convex geometry] For a convex body $K$ and $t>0$: $\operatorname{vol}\{x\in K:d(x,\partial K)\le t\}\le t\operatorname{per}K$, and $\operatorname{vol}(K+\bar B_t)=\operatorname{vol}K+t\operatorname{per}K+\pi t^2$ (Steiner).

**Lemma 1 (the remainder is uniformly small) [proved — audit pending].** For every $s\ge1$, with $Q=\Lambda(0,s)$:
$\mathbb E\sup_QG_r^2\le C_{\rm Sob}s^2\sum_{|\alpha|\le2}\|\partial^\alpha k_r\|_2^2$ and $\mathbb E\sup_Q|\nabla G_r|^2\le C_{\rm Sob}s^2\sum_{1\le|\alpha|\le3}\|\partial^\alpha k_r\|_2^2$; both tend to $0$ as $r\to\infty$.

*Proof.* (F7), Fubini and stationarity: $\mathbb E\sup_QG_r^2\le C_{\rm Sob}\sum_{|\alpha|\le2}\int_Q\mathbb E|\partial^\alpha G_r(x)|^2dx=C_{\rm Sob}s^2\sum\|\partial^\alpha k_r\|_2^2$, using
$\mathbb E|((\partial^\alpha k_r)*W)(x)|^2=\|\partial^\alpha k_r\|_2^2$ and (F1); same for $\partial_iG_r$. By Leibniz, $\partial^\alpha k_r=\sum_{\gamma\le\alpha}\binom\alpha\gamma\partial^{\alpha-\gamma}q\,\partial^\gamma(1-\chi_r)$ with
$|\partial^\gamma(1-\chi_r)|\le\|\partial^\gamma\chi\|_\infty r^{-|\gamma|}\le C_\chi$, all supported in $\{|x|\ge r\}$; so $\|\partial^\alpha k_r\|_2\le C\sum_{\gamma\le\alpha}\|\partial^{\alpha-\gamma}q\,1_{|x|\ge r}\|_2\to0$ by (W1) and
dominated convergence. $\square$

## 2. The tube lemma (deterministic)
**Lemma 2 (local stability) [proved — audit pending].** Let $u\in C^2(\mathbb R^2)$, $g\in C(\mathbb R^2)$, $\mu,\lambda>0$, $\ell=\mu/\lambda$. Let $\Gamma$ be a compact
connected component of $Z(u)$ and $W_\Gamma=\{x:d(x,\Gamma)<\ell\}$, and assume
(a) every $x\in W_\Gamma$ satisfies $|u(x)|>\mu$ or $|\nabla u(x)|>\lambda$; (b) $\sup_{W_\Gamma}|g|<\mu$.
Let $A_\Gamma$ be the connected component of $\{|u|<\mu\}$ containing Γ. Then $A_\Gamma\subset W_\Gamma$ and $Z(u+g)$ has a connected component
$C_\Gamma\subset A_\Gamma$. If $\Gamma\ne\Gamma'$ both satisfy (a), then $A_\Gamma\cap A_{\Gamma'}=\varnothing$; hence $\Gamma\mapsto C_\Gamma$ is injective.

*Proof* (planar transcription of the audited Lemma 2 of `targets/nodal-concentration/constructor_A.md`). On Γ, $u=0$, so (a) gives $|\nabla u|>\lambda$
on Γ; Γ is a compact $C^2$ closed curve. Let $V=W_\Gamma\cap\{|u|<\mu\}$ (open); by (a) $|\nabla u|>\lambda$ on $V$, so $X=\nabla u/|\nabla u|^2$ is a $C^1$ vector
field on $V$ with $|X|<1/\lambda$ and $Xu\equiv1$; integral curves are unique.
*Flow box.* For $p\in\Gamma$ let $\varphi_p$ be the maximal integral curve of $X$ in $V$, $\varphi_p(0)=p$, defined on $(s_-,s_+)\ni0$. Then $u(\varphi_p(s))=s$ and
$\operatorname{length}\varphi_p([0,s])<|s|/\lambda$. If $s_+<\mu$, then $\varphi_p(s)\to y$ as $s\uparrow s_+$ (finite length in $\mathbb R^2$), $u(y)=s_+\in(-\mu,\mu)$, $d(y,\Gamma)\le s_+/\lambda<\ell$,
so $y\in V$ and the curve extends: contradiction. So $s_+\ge\mu$, and $s_-\le-\mu$. $\Psi(p,s)=\varphi_p(s)$ on $\Gamma\times(-\mu,\mu)$ is $C^1$, injective (apply $u$, then
flow back), with invertible differential ($\partial_s\Psi=X$ is transversal to $\{u=s\}$, the flow maps $T_p\Gamma$ onto the tangent of $\{u=s\}$). So
$A:=\Psi(\Gamma\times(-\mu,\mu))$ is open, connected, $\Gamma\subset A\subset V\subset W_\Gamma$, and $A\cap Z(u)=\Gamma$.
*$A$ is a component of $\{|u|<\mu\}$.* If $\Psi(p_k,s_k)\to x$ with $|u(x)|<\mu$, then $s_k\to u(x)$ and (subsequence) $p_k\to p\in\Gamma$, so $x=\Psi(p,u(x))\in A$.
So $A$ is relatively closed in $\{|u|<\mu\}$, open and connected: $A=A_\Gamma$. Two components that meet coincide, and then
$\Gamma=A_\Gamma\cap Z(u)=\Gamma'$; so distinct Γ have disjoint $A_\Gamma$.
*Zero of $u+g$.* Let $\mu'=\sup_{W_\Gamma}|g|<\mu$. For $p\in\Gamma$, $s\mapsto(u+g)(\Psi(p,s))=s+g(\Psi(p,s))$ is $>0$ on $(\mu',\mu)$ and $<0$ on $(-\mu,-\mu')$. Hence
$\varnothing\ne Z(u+g)\cap A_\Gamma\subset K:=\Psi(\Gamma\times[-\mu',\mu'])$, a compact subset of $A_\Gamma$. If $C$ is a component of $Z(u+g)$ meeting $A_\Gamma$, then
$C\cap A_\Gamma=C\cap K$ is open and closed in $C$ and non-empty, so $C\subset A_\Gamma$. Take $C_\Gamma$ = any such $C$. $\square$

## 3. Two probabilistic lemmas
**Lemma 3 (Hölder–Hoeffding for finite-range bounded variables) [proved — audit pending].** Let $(X_j)_{j\in J}$ ($J$ finite) take values in
$[0,M]$, all with mean $m_X$, and let $J=\bigsqcup_{a\in\mathcal A}J_a$, $|\mathcal A|=P$, with $(X_j)_{j\in J_a}$ independent for each $a$. Then for $t>0$
$$\mathbb P\Big\{\sum_{j\in J}X_j\le|J|(m_X-t)\Big\}\le e^{-2t^2|J|/(PM^2)},\qquad\mathbb P\Big\{\sum_{j\in J}X_j\ge|J|(m_X+t)\Big\}\le e^{-2t^2|J|/(PM^2)}.$$
*Proof.* For θ>0, Markov gives $\mathbb P\{\sum X_j\le|J|(m_X-t)\}\le e^{\theta|J|(m_X-t)}\mathbb E\prod_ae^{-\theta\sum_{J_a}X_j}$. Hölder with $P$ factors (exponents $P$):
$\mathbb E\prod_aY_a\le\prod_a(\mathbb EY_a^P)^{1/P}$; independence inside $J_a$ and (F6) with $\lambda=-\theta P$: $\mathbb Ee^{-\theta PX_j}\le e^{-\theta Pm_X+\theta^2P^2M^2/8}$. Hence
$\mathbb Ee^{-\theta\sum_JX_j}\le\exp(|J|(-\theta m_X+\theta^2PM^2/8))$, and the probability is $\le\exp(-\theta t|J|+\theta^2PM^2|J|/8)$; take $\theta=4t/(PM^2)$.
The upper tail is identical with $+\theta$. $\square$

**Lemma 4 (few boxes where the remainder is large) [proved — audit pending].** Let $(Q_j)_{j\in J}$ be closed squares of side $s\ge1$ with
$Q_j\subset\Lambda(sj,s+4)$, $J\subset\mathbb Z^2$ finite. Let $H$ be a centered stationary Gaussian field with continuous paths and covariance $K_H$,
$m_H^2:=\mathbb E\sup_{Q_j}H^2$ (assume the same for all $j$, or take the max), and
$$\sigma_H^2:=\sup_{j\in J}\sum_{k\in J}\sup_{x\in Q_j,\,y\in Q_k}|K_H(x-y)|.$$
For $\mu>0$, $\delta\in(0,1]$ with $\mu\sqrt\delta\ge2m_H$: $\mathbb P\{\#\{j\in J:\sup_{Q_j}|H|\ge\mu\}\ge\delta|J|\}\le\exp(-\mu^2\delta|J|/(8\sigma_H^2))$.

*Proof.* $\Phi:=(\sum_{j\in J}\sup_{Q_j}H^2)^{1/2}=\sup\{\sum_ja_jH(t_j)\}$ over $a$ in a countable dense subset of the unit ball of $\mathbb R^J$ and $t_j\in Q_j\cap\mathbb Q^2$
(Cauchy–Schwarz and continuity), a supremum of a countable centered Gaussian family, finite a.s. For such $(a,t)$,
$\operatorname{Var}\sum_ja_jH(t_j)=a^{\mathsf T}(K_H(t_j-t_k))_{jk}a\le\|(K_H(t_j-t_k))\|_{op}\le\max_j\sum_k|K_H(t_j-t_k)|\le\sigma_H^2$ (Schur test). $\mathbb E\Phi\le(\mathbb E\Phi^2)^{1/2}\le\sqrt{|J|}m_H$.
On the event, $\Phi\ge\mu\sqrt{\delta|J|}\ge\mathbb E\Phi+\mu\sqrt{\delta|J|}/2$; apply (F5). $\square$

**Variance bounds for $H=G_r$, $H=\partial_iG_r$.** $|K_{G_r}(y)|\le\int|k_r(y-z)||k_r(-z)|dz\le(|q|*|\tilde q|)(y)$ where $\tilde q(z)=q(-z)$. Under (W2),
splitting $\{|x|\ge|y|/2\}$, $\{|x|<|y|/2\}$: $(|q|*|\tilde q|)(y)\le2^{\beta+1}c_\beta A^2(1+|y|)^{-\beta}$, $c_\beta=\int_{\mathbb R^2}(1+|x|)^{-\beta}dx=2\pi/((\beta-1)(\beta-2))$.
For squares as in Lemma 4, $Q_j-Q_k\subset s(j-k)+[-(s+4),s+4]^2$, so for $|j-k|_\infty=t\ge6$ every $y\in Q_j-Q_k$ has $|y|\ge st-s-4\ge t-5\ge t/6$ ($s\ge1$);
hence
$$\sigma_{G_r}^2\le2^{\beta+1}c_\beta A^2\Big(121+\sum_{t\ge6}8t(1+t/6)^{-\beta}\Big)=:\sigma_W^2<\infty,$$
uniformly in $r\ge1$, $s\ge1$, $J$. If also $|\partial_iq(x)|\le A(1+|x|)^{-\beta}$ (true for BF), the same holds for $\partial_iG_r$: $|\partial_ik_r|\le|\partial_iq|+C_\chi|q|$.
For BF explicitly: $0\le K_{G_r}(y)\le\min(\|k_r\|_2^2,K(y))\le\min(e^{-2r^2},e^{-|y|^2/2})$ (as $q>0$, $\int_{|x|\ge r}q^2=e^{-2r^2}$), so $\sigma_{G_r}^2\le C(1+r/s)^2e^{-2r^2}$.

## 4. The mean of the stable, truncated box count
For $s\ge8$, $M\in\mathbb N$, $\mu\in(0,1]$, $r\ge1$, with $Q=\Lambda(0,s)$, $Q^-=\Lambda(0,s-2)$, define
$$Y=1[\mathrm{Crit}_\mu(F_r;Q)=\varnothing]\cdot N(F_r;Q^-)\in[0,\infty],\qquad X=\min(Y,M).$$
$Y$ is a function of $F_r|_Q$ only (a component of $Z(F_r)$ contained in $Q^-$ is a component of $Z(F_r|_Q)$ contained in $Q^-$ and conversely,
since such components do not reach $\partial Q$). Measurability is as in NS 2016 §5.1.2 (or BMR20 Cor. 5.8); $X$ is bounded.

**Proposition 1 [proved — audit pending].** Let $\nu>0$, $\eta\in(0,\nu/8]$. There are $s\ge8$, $M$, $\mu\in(0,1]$, $r_0$ (depending on $\eta$ and $q$) such that
$\mathbb EX\ge(\nu-3\eta)s^2$ for every $r\ge r_0$.

*Proof.* (1) By (F3), $\mathbb EN_{S_\square}(t;F)/t^2\to\nu$; choose $s\ge8$ with $\mathbb EN_{S_\square}(s-4;F)\ge(\nu-\eta)s^2$ (possible as $(s-4)^2/s^2\to1$).
Write $N_0:=N_{S_\square}(s-4;F)$ (components contained in the open square of side $s-4$), $\mathbb EN_0<\infty$.
(2) Choose $M\ge\eta s^2$ with $\mathbb E\min(N_0,M)\ge\mathbb EN_0-\eta s^2$ (monotone convergence).
(3) Choose $\mu\in(0,1]$ with $\mathbb P\{\mathrm{Crit}_{2\mu}(F;Q)\ne\varnothing\}\le\eta s^2/(2M)$ (by (F4)).
(4) Choose $r_0$ with $\mathbb P\{\sup_Q|G_r|\ge\mu\}+\mathbb P\{\sup_Q|\nabla G_r|\ge\mu\}\le\eta s^2/(2M)$ for $r\ge r_0$ (Chebyshev and Lemma 1).
Let $B=\{\mathrm{Crit}_{2\mu}(F;Q)=\varnothing\}\cap\{\sup_Q|G_r|<\mu\}\cap\{\sup_Q|\nabla G_r|<\mu\}$; $\mathbb P(B^c)\le\eta s^2/M$. On $B$:
(i) $\mathrm{Crit}_\mu(F_r;Q)=\varnothing$: for $x\in Q$, $|F(x)|>2\mu$ gives $|F_r(x)|\ge|F(x)|-|G_r(x)|>\mu$, and $|\nabla F(x)|>2\mu$ gives $|\nabla F_r(x)|>\mu$.
(ii) Apply Lemma 2 with $u=F$, $g=-G_r$, thresholds $(2\mu,2\mu)$, $\ell=1$, to each component Γ of $Z(F)$ contained in $(-\frac{s-4}2,\frac{s-4}2)^2$:
$W_\Gamma\subset\operatorname{int}Q^-\subset Q$, (a) holds since $\mathrm{Crit}_{2\mu}(F;Q)=\varnothing$, (b) holds as $\sup_Q|G_r|<\mu<2\mu$. The resulting components
$C_\Gamma\subset W_\Gamma\subset Q^-$ of $Z(F-G_r)=Z(F_r)$ are distinct. Hence $Y\ge N_0$ on $B$.
Therefore $\mathbb EX\ge\mathbb E[\min(N_0,M);B]\ge\mathbb E\min(N_0,M)-M\,\mathbb P(B^c)\ge\mathbb EN_0-2\eta s^2\ge(\nu-3\eta)s^2$. $\square$

## 5. Theorem 1 (lower tail at speed $R^2$)
**Theorem 1 [proved — audit pending].** Assume (W1)–(W3); let ν be the NS constant of $F$ and $S$ a bounded open convex set with $0\in S$.
For every $\varepsilon>0$ there are $c>0$, $R_0<\infty$ such that $\mathbb P\{N_S(R;F)<(\nu-\varepsilon)\operatorname{vol}S(R)\}\le2e^{-c\operatorname{vol}S(R)}$ for $R\ge R_0$.

*Proof.* If $\varepsilon\ge\nu$ the event is empty. Let $\varepsilon<\nu$, $\eta=\varepsilon/8$, and take $s,M,\mu,r_0$ from Proposition 1. Put $\delta=\eta s^2/M\ (\le1)$ and fix
$r\ge r_0$ so large that $m_r:=(\mathbb E\sup_QG_r^2)^{1/2}\le\mu\sqrt\delta/2$ (Lemma 1). Let $p=\lceil4r/s\rceil+2$.
*Tiles.* $Q_j=\Lambda(sj,s)$, $J=\{j\in\mathbb Z^2:Q_j\subset S(R)\}$. Every $x\in S(R)$ with $d(x,\partial S(R))>\sqrt2s$ lies in a tile, which then lies in
$B(x,\sqrt2s)\subset S(R)$; by (F8), $|J|s^2\ge\operatorname{vol}S(R)-\sqrt2sR\operatorname{per}S$. Let $Y_j,X_j$ be $Y,X$ for the box $Q_j$ (i.e. for $F_r(sj+\cdot)$),
$D=\#\{j\in J:\sup_{Q_j}|G_r|\ge\mu\}$.
*Deterministic step.* Fix $j$ with $\mathrm{Crit}_\mu(F_r;Q_j)=\varnothing$ and $\sup_{Q_j}|G_r|<\mu$. For each component Γ of $Z(F_r)$ contained in $Q_j^-=\Lambda(sj,s-2)$,
Lemma 2 ($u=F_r$, $g=G_r$, thresholds $(\mu,\mu)$, $\ell=1$; $W_\Gamma\subset\operatorname{int}Q_j$, (a) from $\mathrm{Crit}_\mu(F_r;Q_j)=\varnothing$, (b) from $\sup_{Q_j}|G_r|<\mu$) gives a
component $C_\Gamma\subset\operatorname{int}Q_j$ of $Z(F_r+G_r)=Z(F)$, injectively in Γ. Tiles have disjoint interiors, so all these $C_\Gamma$ (over all such $j$) are
distinct components of $Z(F)$ contained in $S(R)$. Hence, with $\#$ counted in $[0,\infty]$,
$$N_S(R;F)\ge\sum_{j\in J}Y_j\,1[\sup_{Q_j}|G_r|<\mu]\ge\sum_{j\in J}X_j-M\,D.\tag{5.1}$$
*Probabilistic step.* $X_j\in[0,M]$, $\mathbb EX_j=\mathbb EX$ (stationarity of $F_r$), $X_j$ is a function of $F_r|_{Q_j}$. For $a\in\{0,\dots,p-1\}^2$ let
$J_a=\{j\in J:j\equiv a\bmod p\}$; distinct $j,k\in J_a$ have $d(Q_j,Q_k)\ge(p-1)s>4r$, so $(X_j)_{j\in J_a}$ are independent by (F2). Lemma 3 ($P=p^2$, $t=\eta s^2$):
$\mathbb P\{\sum_JX_j\le|J|(\mathbb EX-\eta s^2)\}\le\exp(-2\eta^2s^4|J|/(p^2M^2))$. Lemma 4 ($H=G_r$, squares $Q_j$, $\sigma_H^2\le\sigma_W^2$, $\mu\sqrt\delta\ge2m_r$):
$\mathbb P\{D\ge\delta|J|\}\le\exp(-\mu^2\delta|J|/(8\sigma_W^2))$.
*Conclusion.* Outside these two events, by (5.1) and Proposition 1,
$N_S(R;F)\ge|J|(\mathbb EX-\eta s^2)-M\delta|J|\ge|J|s^2(\nu-5\eta)\ge(\nu-5\eta)\operatorname{vol}S(R)-\nu\sqrt2sR\operatorname{per}S\ge(\nu-\varepsilon)\operatorname{vol}S(R)$
as soon as $R\ge R_2:=\sqrt2\nu s\operatorname{per}S/(3\eta\operatorname{vol}S)$. For $R\ge R_1:=2\sqrt2s\operatorname{per}S/\operatorname{vol}S$ also $|J|\ge\operatorname{vol}S(R)/(2s^2)$. So for $R\ge R_0=\max(R_1,R_2)$
the claim holds with
$$c=\min\Big(\frac{\eta^2s^2}{p^2M^2},\ \frac{\mu^2\eta}{16M\sigma_W^2}\Big),\qquad\eta=\varepsilon/8.\qquad\square$$

*Remarks.* (1) $c(\varepsilon)$ is not explicit: $s$ comes from the (unquantified) NS convergence, $M$ from the tail of $N_0$, μ from Bulinskaya.
With a quantitative LLN and Kac–Rice bounds one would get explicit (polynomial in ε) $c$; not attempted. (2) Nothing planar is used except
(F7) and the counting of tiles: for stationary $F=q*W$ on $\mathbb R^m$ with (W1) (derivatives up to order $\lfloor m/2\rfloor+3$ in $L^2$, Sobolev in
dimension $m$), (W2) with $\beta>m$, the same proof gives speed $R^m$ [claimed, not written out; Lemma 2 holds verbatim with tubes
around compact hypersurfaces]. (3) Levels: given an NS-type LLN at level ℓ (not verified here), the proof is unchanged for components of $\{F=\ell\}$, and
for components of excursion sets (replace Lemma 2 by its excursion analogue) [not checked in detail].
(4) Why speed $R^2$ and not $R$: the only dependence between tiles is through $G_r$, and $G_r$ is controlled in sup-norm on all but a
δ-fraction of tiles at Gaussian-concentration cost; RV19/BMR20 instead pay additive decorrelation errors $\asymp(\#\text{tiles})^2\sup_{|x|\ge r}|K|$.

## 6. The speed $R^2$ is optimal (BF)
**Proposition 5 [proved — audit pending].** For BF there is $p_0>0$ with $\mathbb P\{N_S(R;F)=0\}\ge p_0^{\operatorname{vol}S(R)+\sqrt2R\operatorname{per}S+2\pi}$ for all $R>0$.

*Proof.* Let $U_i=i+[0,1]^2$, $I_R=\{i\in\mathbb Z^2:U_i\cap S(R)\ne\varnothing\}$; $U_i\subset S(R)+\bar B_{\sqrt2}$, so by (F8) $|I_R|\le\operatorname{vol}S(R)+\sqrt2R\operatorname{per}S+2\pi$.
(i) Pitt (Ann. Probab. 10 (1982) 496–499): a Gaussian vector with nonnegative covariances is associated. $K=e^{-|x|^2/2}>0$. For a finite
$D\subset\bigcup_iU_i$, the indicators $1\{F\ge0\text{ on }D\cap U_i\}$ are nondecreasing in $(F(x))_{x\in D}$, so by association and induction
$\mathbb P\{F\ge0\text{ on }D\}\ge\prod_i\mathbb P\{F\ge0\text{ on }D\cap U_i\}\ge\prod_i\mathbb P\{F\ge0\text{ on }U_i\}=p_0^{|I_R|}$, $p_0:=\mathbb P\{F\ge0\text{ on }U_0\}$ (stationarity).
Letting $D\uparrow$ a countable dense subset, continuity gives $\mathbb P\{F\ge0\text{ on }\bigcup_iU_i\}\ge p_0^{|I_R|}$.
(ii) On $\{F\ge0\text{ on }S(R)\}$ every zero of $F$ in the open set $S(R)$ is a local minimum, hence a critical zero; by (F4) a.s. there is none,
so $N_S(R;F)=0$ a.s. on this event.
(iii) $p_0>0$: let $h=1_{B_1}\in L^2$, $g=q*h>0$ continuous, $\gamma=\min_{U_0}g>0$. Then $\mathbb P\{q*(W+th)\ge0\text{ on }U_0\}\ge\mathbb P\{\sup_{U_0}|F|\le t\gamma\}\to1$
as $t\to\infty$, and $W+th$ has a law equivalent to that of $W$ (Cameron–Martin), so $p_0>0$. $\square$

Hence for BF, $e^{-C(\varepsilon)R^2}\le\mathbb P\{N_S(R;F)<(\nu-\varepsilon)\operatorname{vol}S(R)\}\le2e^{-c(\varepsilon)R^2}$ ($R\ge R_0$): the lower tail is exactly of speed $R^2$.

## 7. Upper tail, conditional on joint exponential moments (Theorem 2)
Unit boxes $U_i=i+[0,1]^2$, $i\in\mathbb Z^2$; $T_i:=N(F;U_i)+\#(Z(F)\cap\partial U_i)$.

**Lemma U (missing) [open].** For BF there are $\theta_0>0$, $C_U<\infty$ with $\mathbb E\exp(\theta_0\sum_{i\in I}T_i)\le C_U^{|I|}$ for every finite $I\subset\mathbb Z^2$.

Deterministic facts. (D1) If $Q$ is a closed square with integer corners, every component of $Z(F)$ contained in $Q$ either lies in one $U_i\subset Q$
or meets $\bigcup_{U_i\subset Q}\partial U_i$; so $N(F;Q)\le\sum_{U_i\subset Q}T_i$ (a.s. $Z(F)\cap\partial U_i$ is finite and each meeting component contains such a point).
(D2) Every component of $Z(F)$ contained in $S(R)$ either lies in the interior of one tile $Q_j$ or meets $\bigcup_j\partial Q_j$.

**Theorem 2 [conditional on Lemma U].** For BF and every $\varepsilon>0$: $\mathbb P\{N_S(R;F)>(\nu+\varepsilon)\operatorname{vol}S(R)\}\le7e^{-c\operatorname{vol}S(R)}$ for $R\ge R_0$, some $c>0$.
Combined with Theorem 1 this is P100-Q3(a) for BF.

*Proof.* $\eta=\varepsilon/16$; $s\in2\mathbb N$, $s\ge8$, so tiles $Q_j=\Lambda(sj,s)$ and $Q_j^{+2}:=\Lambda(sj,s+4)$ have integer corners. $J^+=\{j:Q_j\cap S(R)\ne\varnothing\}$;
by (F8) $|J^+|s^2\le\operatorname{vol}S(R)+\sqrt2sR\operatorname{per}S+2\pi s^2$. Let $I_{\rm grid}$ = unit boxes inside some $Q_j$, $j\in J^+$, having an edge on $\partial Q_j$;
$|I_{\rm grid}|\le4s|J^+|$. By (D2), (D1):
$$N_S(R;F)\le\sum_{j\in J^+}N(F;Q_j)+\sum_{i\in I_{\rm grid}}T_i.\tag{7.1}$$
*Grid term.* Chebyshev–Markov with Lemma U: $\mathbb P\{\sum_{I_{\rm grid}}T_i>\eta s^2|J^+|\}\le\exp(-\theta_0\eta s^2|J^+|+4s|J^+|\log C_U)\le e^{-\theta_0\eta s^2|J^+|/2}$ once
$s\ge8\log C_U/(\theta_0\eta)$.
*Tile term.* Parameters $\mu$, $r$, $M$ as below; $S_j:=\sum_{U_i\subset Q_j^{+2}}T_i$. Good event
$\mathrm{Good}_j=\{\mathrm{Crit}_{2\mu}(F;Q_j^{+2})=\varnothing\}\cap\{\sup_{Q_j^{+2}}|G_r|<\mu,\ \sup_{Q_j^{+2}}|\nabla G_r|<\mu\}$, which implies $\mathrm{Crit}_\mu(F_r;Q_j^{+2})=\varnothing$.
On $\mathrm{Good}_j$: Lemma 2 ($u=F$, $g=-G_r$, thresholds $2\mu$, $\ell=1$) maps components of $Z(F)$ in $Q_j$ injectively to components of $Z(F_r)$ in
$Q_j^{+1}:=\Lambda(sj,s+2)$, so $N(F;Q_j)\le\tilde Y_j:=N(F_r;Q_j^{+1})$; Lemma 2 ($u=F_r$, $g=G_r$, thresholds μ, $\ell=1$) maps components of $Z(F_r)$ in
$Q_j^{+1}$ injectively to components of $Z(F)$ in $Q_j^{+2}$, so $\tilde Y_j\le N(F;Q_j^{+2})\le S_j$ by (D1). Off $\mathrm{Good}_j$: $N(F;Q_j)\le S_j$ by (D1). Hence with
$\tilde X_j:=\min(\tilde Y_j,M)\,1[\mathrm{Crit}_\mu(F_r;Q_j^{+2})=\varnothing]$ (a $[0,M]$-valued function of $F_r|_{Q_j^{+2}}$):
$$N(F;Q_j)\le\tilde X_j+(S_j-M)_++M\,1[\mathrm{Good}_j^c].\tag{7.2}$$
(a) *Mean.* On $\{\mathrm{Crit}_\mu(F_r;Q^{+2})=\varnothing,\ \sup_{Q^{+2}}|G_r|<\mu\}$ the second application of Lemma 2 gives $\tilde Y\le N(F;Q^{+2})$, so
$\mathbb E\tilde X\le\mathbb EN(F;\Lambda(0,s+4))+M\,\mathbb P\{\sup_{Q^{+2}}|G_r|\ge\mu\}$; and $N(F;\Lambda(0,s+4))\le N_{S_\square}(s+5;F)$. Choose $s$ (also) with
$\mathbb EN_{S_\square}(s+5;F)\le(\nu+\eta)s^2$ (F3), then $M$ (below), then μ, then $r$ with $M\,\mathbb P\{\sup_{Q^{+2}}|G_r|\ge\mu\}\le\eta s^2$: $\mathbb E\tilde X\le(\nu+2\eta)s^2$.
Lemma 3 (upper tail, $p=\lceil(4r+4)/s\rceil+2$): $\mathbb P\{\sum_{J^+}\tilde X_j\ge|J^+|(\nu+3\eta)s^2\}\le e^{-2\eta^2s^4|J^+|/(p^2M^2)}$.
(b) *Truncation tails.* Each unit box lies in at most 4 of the $Q_j^{+2}$ ($s\ge8$). For $\theta_1=\theta_0/8$, using $e^{\theta_1(x-M)_+}\le1+e^{2\theta_1x-\theta_1M}$ for $x\ge0$,
expanding the product and Lemma U: $\mathbb Ee^{\theta_1\sum_j(S_j-M)_+}\le\sum_{B\subset J^+}e^{-\theta_1M|B|}\mathbb Ee^{8\theta_1\sum_{i\in I_B}T_i}\le(1+e^{-\theta_1M}C_U^{(s+4)^2})^{|J^+|}$, where
$I_B=\{i:U_i\subset Q_j^{+2}\text{ for some }j\in B\}$, $|I_B|\le(s+4)^2|B|$. Choose $M$ with $e^{-\theta_1M}C_U^{(s+4)^2}\le\theta_1\eta s^2/2$: then
$\mathbb P\{\sum_j(S_j-M)_+>\eta s^2|J^+|\}\le e^{-\theta_1\eta s^2|J^+|/2}$.
(c) *Bad tiles.* If $x\in\mathrm{Crit}_{2\mu}(F;Q_j^{+2})$ and $|G_r(x)|,|\nabla G_r(x)|<\mu$, then $x\in\mathrm{Crit}_{3\mu}(F_r;Q_j^{+2})$. So
$\#\{j:\mathrm{Good}_j^c\}\le\sum_jb_j+D^+$, $b_j=1[\mathrm{Crit}_{3\mu}(F_r;Q_j^{+2})\ne\varnothing]$, $D^+=\#\{j:\sup_{Q_j^{+2}}|G_r|\ge\mu\}+\sum_{i=1,2}\#\{j:\sup_{Q_j^{+2}}|\partial_iG_r|\ge\mu/\sqrt2\}$.
$\mathbb Eb_j\le\mathbb P\{\mathrm{Crit}_{6\mu}(F;Q^{+2})\ne\varnothing\}+\mathbb P\{\sup_{Q^{+2}}(|G_r|\vee|\nabla G_r|)\ge3\mu\}\le\eta s^2/(2M)$ for μ small (F4) and then $r$ large (Lemma 1);
Lemma 3 (upper tail) gives $\mathbb P\{\sum b_j\ge|J^+|\eta s^2/M\}\le e^{-\eta^2s^4|J^+|/(2p^2M^2)}$. Lemma 4 for $G_r$, $\partial_1G_r$, $\partial_2G_r$ on the squares
$Q_j^{+2}$ (variance bounds of §3; BF satisfies the derivative decay), thresholds μ, $\mu/\sqrt2$, $\mu/\sqrt2$, with $\delta=\eta s^2/(3M)$ and $r$ so large that
$m\le\mu\sqrt\delta/(2\sqrt2)$ for all three, gives $\mathbb P\{D^+\ge|J^+|\eta s^2/M\}\le3e^{-\mu^2\delta|J^+|/(16\sigma^2)}$ ($\sigma^2$ = the max of the three variance constants).
*Conclusion.* Outside the seven exceptional events (grid; $\sum\tilde X_j$; truncation; $\sum b_j$; three Lemma 4 counts), (7.1)–(7.2) give
$N_S(R;F)\le|J^+|s^2(\nu+3\eta)+\eta s^2|J^+|+M\cdot2|J^+|\eta s^2/M+\eta s^2|J^+|=(\nu+7\eta)|J^+|s^2$, and
$(\nu+7\eta)(\operatorname{vol}S(R)+\sqrt2sR\operatorname{per}S+2\pi s^2)\le(\nu+\varepsilon)\operatorname{vol}S(R)$ for $R\ge R_0$. Each exceptional probability is
$\le e^{-c|J^+|}\le e^{-c\operatorname{vol}S(R)/s^2}$ ($|J^+|s^2\ge\operatorname{vol}S(R)$); so the bound is $7e^{-c'\operatorname{vol}S(R)}$. $\square$

Remark. The only BF-specific inputs are Lemma U and the decay of $\partial_iq$. Where the proof uses "Good" it never needs $\nu(F_r)$.

## 8. The gap: Lemma U
**Proposition 6 (an exponential single-box tail is necessary) [proved — audit pending, given Theorem 1].** Let $F=q*W$ with (W1)–(W3)
and $\operatorname{supp}q\subset\bar B_a$. If for some $\varepsilon>0$, $c,C>0$: $\mathbb P\{N_S(R;F)>(\nu+\varepsilon)\operatorname{vol}S(R)\}\le Ce^{-cR^2}$ for all large $R$, then
$\mathbb P\{N(F;\Lambda(0,1))\ge k\}\le C'e^{-c'k}$ for all $k\ge1$.

*Proof.* Let $V=S(R)\setminus\bar B(0,4a+3)$ and $R$ so large that $\Lambda(0,1)\subset S(R)$. Components of $Z(F)$ contained in $\Lambda(0,1)$ and in $V$ are distinct
components contained in $S(R)$, so $N_S(R;F)\ge N(F;\Lambda(0,1))+N(F;V)$. Here $F=F_r$ for $r\ge a$ ($q\chi_r=q$), $G_r=0$, and the proof of Theorem 1
applied to the tiles inside $V$ (all tiles of $J$ except at most $K(a,s)$ of them) gives $\mathbb P\{N(F;V)\ge(\nu-\varepsilon)\operatorname{vol}S(R)\}\ge\frac12$ for $R\ge R_0'$.
$N(F;\Lambda(0,1))$ is measurable w.r.t. $W$ on $\Lambda(0,1)+\bar B_a$, $N(F;V)$ w.r.t. $W$ on $V+\bar B_a$; these sets are disjoint, so the two counts are independent.
With $k=2\varepsilon\operatorname{vol}S(R)$: $Ce^{-cR^2}\ge\mathbb P\{N_S(R;F)>(\nu+\varepsilon)\operatorname{vol}S(R)\}\ge\frac12\mathbb P\{N(F;\Lambda(0,1))>2\varepsilon\operatorname{vol}S(R)\}$; as $R$ ranges over $[R_0',\infty)$, $k$ ranges over
$[k_0,\infty)$ and $R^2=k/(2\varepsilon\operatorname{vol}S)$. $\square$

So, as RV19 anticipated via Cramér, exponential moments of the local count are necessary for (U); for non-analytic fields they may fail
(heuristic: a $C^3$ finite-range field whose local count has a stretched-exponential tail $e^{-k^a}$, $a<1$, would have upper tail no better
than $e^{-CR^{2a}}$; no such example constructed).

**What is provable towards Lemma U for BF [sketch, not audited].** (i) *Edge zeros.* For a unit edge $e$ with midpoint $c_e$ and direction τ,
$\zeta\mapsto F(c_e+\zeta\tau)$ is entire; Jensen gives $\#(Z(F)\cap e)\le\log_2(\mathcal M_e/|F(c_e)|)$, $\mathcal M_e=\sup_{|\zeta|=2}|F(c_e+\zeta\tau)|$. Then
$\mathbb E\prod_e(\mathcal M_e/|F(c_e)|)^{\theta}\le(\mathbb E\prod\mathcal M_e^{2\theta})^{1/2}(\mathbb E\prod|F(c_e)|^{-2\theta})^{1/2}$; the first factor is $\le e^{C|I|}$ by Borell–TIS for the
complexified field (its covariance $e^{-(z-\bar w)^2/2}$ has $|\cdot|\le e^{8}e^{-|{\rm Re}(z-w)|^2/2}$ on these sets, summable); the second is $\le C_\theta^{|I|}$ for $2\theta<1$ because
the Gram matrix of $K$ at the (uniformly separated) edge midpoints has smallest eigenvalue $\ge\lambda_0>0$ (positive spectral density;
Narcowich–Ward-type bound), so the joint density is $\le(2\pi\lambda_0)^{-|I|/2}$ and $\mathbb E\prod_e(1+|F(c_e)|^{-2\theta}1_{|F(c_e)|<1})\le(1+C\lambda_0^{-1/2})^{|I|}$.
(ii) *Components inside unit boxes* — the genuinely missing part. A route: (LB2) [open, smallest missing deterministic lemma] *there are
$C,\kappa$ such that every $u$ real-analytic near $U=[0,1]^2$ with a holomorphic extension to $U^{\mathbb C}_2=\{z\in\mathbb C^2:d(z,U)<2\}$ satisfies
$N(u;U)\le C(1+\log(\sup_{U^{\mathbb C}_2}|u|/\sup_U|u|))^\kappa$* (true for polynomials with κ=2 by Harnack's bound and Bernstein–Walsh; the 1D analogue
is Jensen; possibly in the literature on Bernstein classes, e.g. Roytwarf–Yomdin, Ann. Inst. Fourier 47 (1997) — to be checked), plus a
joint small-ball bound $\mathbb P\{\sup_{U_i}|F|<\eta_i\ \forall i\in I\}\le\prod_iC\exp(-c\log^{\kappa}(1/\eta_i))$ for separated boxes (for one box the BF small-ball
exponent is believed to be $\asymp\log^3(1/\eta)$ up to log-log factors, enough for κ ≤ 3) [heuristic]. (LB2) + joint small ball + Borell–TIS ⇒ Lemma U.

## 9. Summary of tags
| claim | tag | where |
|---|---|---|
| Lemma 1 (remainder small), Lemma 2 (tube lemma), Lemmas 3–4 | proved — audit pending | §1–§3 |
| Proposition 1 (mean of the stable truncated count) | proved — audit pending | §4 |
| **Theorem 1: lower tail $\le2e^{-c(\varepsilon)\operatorname{vol}S(R)}$, all (W1)–(W3) fields incl. BF** | **proved — audit pending** | §5 |
| Proposition 5: speed $R^2$ optimal for BF | proved — audit pending | §6 |
| Theorem 2: upper tail at speed $R^2$ for BF | conditional on Lemma U | §7 |
| Proposition 6: exponential single-box tail necessary (finite range) | proved — audit pending | §8 |
| Lemma U edge half | sketch | §8(i) |
| (LB2), joint small ball, Lemma U | open | §8(ii) |
| higher dimensions $m\ge3$ (speed $R^m$), other levels | claimed, not written | §5 Remarks |
