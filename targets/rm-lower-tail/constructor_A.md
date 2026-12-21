Curated by Paata Ivanisvili

**STATUS: PROVED**

For every dimension $m\ge2$ (in particular every $m\ge3$) and every kernel $q$ with (W1$_m$) ($q\in C^3(\mathbb R^m)$, $\partial^\alpha q\in L^2$ for $|\alpha|\le3$), (W2$_m$) ($|q(x)|\le A(1+|x|)^{-\beta}$ with $\beta>m$) and (W3) ($q\not\equiv0$), the number of components of $\{F=\ell\}$, $F=q*W$, contained in $RS$ has a lower tail at speed $R^m$ around its mean density, at every level $\ell\in\mathbb R$. Theorem A is the case $\ell=0$ (constant $\nu$ of Nazarov–Sodin); Theorem C is the case of a general level, with the constant $\nu(\ell)=\lim_{t\to\infty}t^{-m}\mathbb E N(F-\ell;\Lambda^\circ(0,t))$, which we prove exists, equals the supremum over $t$, is positive and finite, is the $L^1$-limit of the normalized count in cubes, and coincides with McAuley's law-of-large-numbers constant whenever his hypotheses hold. The proof is the planar proof of N095 (1) with the all-$m$ tools of `targets/kostlan-lower-tail/constructor_A.md` §9; no extra smoothness is needed in higher dimensions, and the only hypothesis that changes with $m$ is the decay exponent: $\beta>m$ is used only to make the variance proxy of the remainder (a row sum of its covariance) finite. This exponent is sharp: Proposition D shows that for every $\beta\in(m/2,m]$ the kernel $(1+|x|^2)^{-\beta/2}$ satisfies (W1$_m$), (W3) and the bound of (W2$_m$) with that $\beta$, while $\mathbb P\{N_S(R;F)=0\}\ge e^{-o(R^m)}$; for $m=2$ this shows that $\beta>2$ in the planar item (1) cannot be relaxed to $\beta\ge2$. Theorem B gives, for the Bargmann–Fock field on $\mathbb R^m$ and every level, $\mathbb P\{N_S(R;F-\ell)=0\}\ge e^{-C\operatorname{vol}(RS)}$, so the speed $R^m$ is optimal. The planner's note (item 5 of "Notes for the coordinator" in `targets/SEVENTH_PASS_CANDIDATES.md`) is confirmed for $\ell=0$ with one correction (the decay $\beta>2$ must become $\beta>m$). For $\ell\ne0$ it is confirmed in outcome but not as a corollary: three inputs lie outside the toolkit (the constant $\nu(\ell)$ with its positivity and finiteness, and Bulinskaya's lemma at level $\ell$), and all three are proved here. Literature verdict: NEW AS FAR AS WE CAN TELL for $m\ge3$, and for $\ell\ne0$ in every $m\ge2$; the best previous lower-tail bounds for these fields are those of Beliaev–Muirhead–Rivera (BMR20, Corollary 1.6): polynomial for power-law covariances and speed $R^{2m/(m+2)}$ for Bargmann–Fock.

---

## 0. Claim ledger

Pointers "planar Lemma x.y" refer to `paper/nodal-concentration-bf/main.tex` (final); "Kostlan 9.k" to §9 of
`targets/kostlan-lower-tail/constructor_A.md` (verified, sheet item (8)); NS16 = Nazarov–Sodin, arXiv:1507.02017.

| Claim | Statement (short) | Tag | Where |
|---|---|---|---|
| Theorem A | lower tail at speed $R^m$ for $N_S(R;q*W)$, all $m\ge2$, under (W1$_m$), (W2$_m$) with $\beta>m$, (W3) | [proved] | §7 |
| Theorem B | Bargmann–Fock on $\mathbb R^m$: $\mathbb P\{N_S(R;F-\ell)=0\}\ge p_0^{(1+\sqrt m/(r_SR))^m\operatorname{vol}(RS)}$, $p_0>0$; speed $R^m$ optimal | [proved] | §9 |
| Theorem C(a) | $\nu(\ell)$ exists, equals $\sup_t t^{-m}\mathbb EN(F-\ell;\Lambda^\circ(0,t))$, $0<\nu(\ell)\le C(q)<\infty$ uniformly in $\ell$, $\nu(0)=\nu$ | [proved] | §6, §8 |
| Theorem C(b) | lower tail at speed $R^m$ for components of $\{F=\ell\}$, every $\ell$ | [proved] | §7 |
| Theorem C(c) | a.s. $\liminf N_S(R;F-\ell)/\operatorname{vol}(RS)\ge\nu(\ell)$; $L^1$ law of large numbers in cubes | [proved] | §8.3 |
| Theorem C(d) | if also $q\in C^5$, $\partial^\alpha q\in L^2$ ($|\alpha|\le5$): $\nu(\ell)$ is McAuley's constant, convergence a.s. and in $L^2$ | [proved] (cites McA26, Thm 2.2; hypotheses checked) | §8.4 |
| Proposition D | for $\beta\in(m/2,m]$, $q=(1+|x|^2)^{-\beta/2}$: $\mathbb P\{N_S(R;F)=0\}\ge\frac14e^{-CR^{2\beta-m}\log R}$ ($\beta<m$), $\ge\frac14e^{-CR^m/\log R}$ ($\beta=m$); so $\beta>m$ is sharp | [proved] | §10 |
| Lemma 3.1 | white noise on $\mathbb R^m$: $C^j$ versions, locality | [proved; planar Lemma 2.1, moment order changed] | §3.2 |
| Lemma 3.2 | NS16 hypotheses $(\rho1)$–$(\rho4)$ in $\mathbb R^m$; $\nu>0$; $\Sigma>0$; density bound $D$ | [proved; planar Lemma 2.2(a) and NS16 App. C.1] | §3.3 |
| Lemma 3.3 | Bulinskaya at every level, uniform in $\ell$ | [proved; new in this form, modelled on Kostlan Lemma 10.2] | §3.3 |
| Lemma 3.5 | remainder bounds in $\mathbb R^m$ (Morrey with $p=2m$); no decay of $q$ used | [proved; planar Lemma 2.4 transplanted] | §3.4 |
| Lemma 3.8(c) | $\bar S(R)+\bar B(0,\tau)\subset(R+\tau/r_S)\bar S$ | [proved; elementary] | §3.6 |
| Lemma 5.1 | variance proxy $\sigma_W^2<\infty$ for $\beta>m$ | [proved; planar Lemma 4.2, exponent changed] | §5 |
| Lemma 6.1 | superadditivity: $\lim_t t^{-m}a_\ell(t)=\sup_t t^{-m}a_\ell(t)$ | [proved; elementary] | §6 |
| Proposition 6.2 | mean of the truncated counts at level $\ell$ | [proved; planar Proposition 5.1 with $\nu\to\nu(\ell)$] | §6 |
| Proposition 8.1 | $\nu(\ell)>0$ for every $\ell$ | [proved; NS16 Lemma 11 and App. C.1, plus a scaling] | §8.1 |
| Proposition 8.2 | $\nu(\ell)\le C(q)$ uniformly in $\ell$ | [proved; NS16 Lemmas 8, 10 and §5.8 run at level $\ell$] | §8.2 |
| Remark 8.5(a) | Theorem A gives the "nodal lower concentration property" of BMW19 (Definition 1.4) for these fields, with an exponential bound | [proved] | §8.4 |
| Remark 8.5(b) | if also $\partial^\alpha q\in L^2$ for $\lvert\alpha\rvert\le4$: mean volume of nodal domains $\to1/\nu$ in mean | [conditional on BMW19, Thm 1.5(b) as stated there (statement read, proof not checked)] | §8.4 |
| Planner's note | item 5 of SEVENTH_PASS_CANDIDATES | $\ell=0$: confirmed with a correction; $\ell\ne0$: confirmed in outcome, not as a corollary | §11 |
| Numerics | sanity checks of the elementary inequalities and of the series $\sigma_W^2$ | [numerical] | §14 |

Nothing is tagged [failed]. No claim below depends on an unproved lemma.

---

## 1. Statements

**Setting.** $m\ge2$. $W$ is white noise on $\mathbb R^m$ (an isonormal process on $L^2(\mathbb R^m)$), and $F=q*W$, i.e.
$F(x)=W(q(x-\cdot))$, where

- (W1$_m$) $q\in C^3(\mathbb R^m)$ and $\partial^\alpha q\in L^2(\mathbb R^m)$ for every multi-index $\alpha$ with $|\alpha|\le3$;
- (W2$_m$) $|q(x)|\le A(1+|x|)^{-\beta}$ for all $x$, for some $A<\infty$ and $\beta>m$;
- (W3) $q\not\equiv0$.

(W1$_m$) is (W1) of the sheet with $\mathbb R^2$ replaced by $\mathbb R^m$: **no extra smoothness is needed in higher dimensions**
(§3.2, §3.4). $S\subset\mathbb R^m$ is a bounded open convex set containing $0$, $S(R)=RS$, $\operatorname{vol}$ is Lebesgue measure,
$\operatorname{per}$ is surface area ($\mathcal H^{m-1}$ of the boundary), so $\operatorname{vol}S(R)=R^m\operatorname{vol}S$ and
$\operatorname{per}S(R)=R^{m-1}\operatorname{per}S$. For a continuous $u$ and a bounded open $U$, $N(u;U)$ is the number of components of
$Z(u)=u^{-1}(0)$ contained in $U$, and $N_S(R;u)=N(u;S(R))$. Thus $N_S(R;F-\ell)$ is the number of components of the level set $\{F=\ell\}$
contained in $S(R)$. $\Lambda(x,t)=x+[-\frac t2,\frac t2]^m$, $\Lambda^\circ(x,t)$ is its interior, and
$$a_\ell(t)=\mathbb E\,N(F-\ell;\Lambda^\circ(0,t))\in[0,\infty],\qquad \nu(\ell)=\lim_{t\to\infty}t^{-m}a_\ell(t)$$
(the limit exists in $[0,\infty]$ and equals $\sup_{t>0}t^{-m}a_\ell(t)$ by Lemma 6.1). $\nu$ is the Nazarov–Sodin constant of $F$
(NS16, Theorem 1); $\nu(0)=\nu$ by Lemma 3.2(a).

**Theorem A (lower tail at speed $R^m$).** Assume (W1$_m$), (W2$_m$), (W3). For every $\varepsilon>0$ there are $c=c(\varepsilon,q)>0$ and
$R_0=R_0(\varepsilon,q,S)<\infty$ such that
$$\mathbb P\{N_S(R;F)<(\nu-\varepsilon)\operatorname{vol}S(R)\}\le2e^{-c\operatorname{vol}S(R)}\qquad(R\ge R_0).$$
In particular this holds for the Bargmann–Fock field on $\mathbb R^m$, $q(x)=(2/\pi)^{m/4}e^{-|x|^2}$, whose covariance is $e^{-|x-y|^2/2}$.

**Theorem B (the speed $R^m$ is optimal for Bargmann–Fock).** Let $F$ be the Bargmann–Fock field on $\mathbb R^m$, $p_0=\mathbb P\{\min_{[0,1]^m}F>0\}$,
and let $r_S>0$ with $B(0,r_S)\subset S$. Then $0<p_0\le\frac12$ and, for every $R>0$ and every $\ell\in\mathbb R$,
$$\mathbb P\{N_S(R;F-\ell)=0\}\ge p_0^{(1+\sqrt m/(r_SR))^m\operatorname{vol}S(R)}.$$
Hence $\mathbb P\{N_S(R;F-\ell)=0\}\ge e^{-C\operatorname{vol}S(R)}$ for $R\ge1$, with $C=(1+\sqrt m/r_S)^m\log(1/p_0)$, and, with Theorems A and C,
for $0<\varepsilon<\nu(\ell)$ the probabilities $\pi_R=\mathbb P\{N_S(R;F-\ell)<(\nu(\ell)-\varepsilon)\operatorname{vol}S(R)\}$ satisfy
$-\infty<\liminf R^{-m}\log\pi_R\le\limsup R^{-m}\log\pi_R<0$.

**Theorem C (all levels).** Assume (W1$_m$), (W2$_m$), (W3), and let $\ell\in\mathbb R$.
- (a) $\nu(\ell)=\lim_{t\to\infty}t^{-m}a_\ell(t)=\sup_{t>0}t^{-m}a_\ell(t)$ exists and $0<\nu(\ell)\le C(q)<\infty$, where $C(q)$ does not
  depend on $\ell$; moreover $\nu(0)=\nu$. [(a) uses only (W1$_m$) and (W3).]
- (b) For every $\varepsilon>0$ there are $c=c(\varepsilon,\ell,q)>0$ and $R_0=R_0(\varepsilon,\ell,q,S)$ with
  $$\mathbb P\{N_S(R;F-\ell)<(\nu(\ell)-\varepsilon)\operatorname{vol}S(R)\}\le2e^{-c\operatorname{vol}S(R)}\qquad(R\ge R_0).$$
- (c) Almost surely $\liminf_{R\to\infty}N_S(R;F-\ell)/\operatorname{vol}S(R)\ge\nu(\ell)$, and
  $N(F-\ell;\Lambda^\circ(0,R))/R^m\to\nu(\ell)$ in $L^1$ (hence in probability) as $R\to\infty$.
- (d) If in addition $q\in C^5(\mathbb R^m)$ with $\partial^\alpha q\in L^2$ for $|\alpha|\le5$, then $N(F-\ell;\Lambda^\circ(0,R))/R^m\to\nu(\ell)$
  almost surely and in $L^2$, and $\nu(\ell)$ is the constant $c(\ell/\|q\|_2)$ of McAuley's law of large numbers (McA26, Theorem 2.2,
  arXiv:2601.04002v2) for the normalized field $F/\|q\|_2$.

**Proposition D (the decay exponent $\beta>m$ is sharp).** Let $m\ge2$, $\frac m2<\beta\le m$ and $q_\beta(x)=(1+|x|^2)^{-\beta/2}$. Then
$q_\beta$ satisfies (W1$_m$), (W3) and the bound of (W2$_m$) with this $\beta$ (and $A=2^{\beta/2}$), $F=q_\beta*W$ has $\nu>0$, and there are
$C,R_0<\infty$ (depending on $m,\beta,S$) such that for $R\ge R_0$
$$\mathbb P\{N_S(R;F)=0\}\ \ge\ \mathbb P\{\min_{\bar S(R)}F>0\}\ \ge\ \begin{cases}\tfrac14\exp(-CR^{2\beta-m}\log R),&\beta<m,\\[2pt]\tfrac14\exp(-CR^m/\log R),&\beta=m.\end{cases}$$
Consequently, for $0<\varepsilon<\nu$ and every $c>0$, $\mathbb P\{N_S(R;F)<(\nu-\varepsilon)\operatorname{vol}S(R)\}>2e^{-c\operatorname{vol}S(R)}$ for all
large $R$: the conclusion of Theorem A fails. So the weakest decay exponent for which (W1$_m$)+(W2$_m$)+(W3) imply Theorem A is exactly
the open condition $\beta>m$; for $m=2$, $\beta>2$ in item (1) of the sheet is sharp in the same sense.

---

## 2. Readings, numbering, and what is reused

- Planar paper `paper/nodal-concentration-bf/main.tex` (final; counters per section). Lemma 2.1 (`lem:wn`, white noise, $C^2$ versions,
  locality), (2.1) (`eq:krsmall`, $\|\partial^\alpha k_r\|_2\to0$), Lemma 2.2 (`lem:NS`), Lemma 2.3 (`lem:morrey`), Lemma 2.4
  (`lem:remainder`), (2.2) (`eq:BTIS`, Borell–TIS in the form of AT07, Thm 2.1.1), Lemma 2.5 (`lem:hoeffding`), Lemma 2.6
  (`lem:convex`), Lemma 3.1 (`lem:stab`), Corollary 3.2 (`cor:count`), Lemma 4.1 (`lem:fewbad`), Lemma 4.2 (`lem:sigma`), Proposition 5.1
  (`prop:mean`), (5.1) (`eq:tiles`), (5.2) (`eq:det`), proof of Theorem 1.1, Remark 5.2, Proposition 1.2 and its proof (§6, Steps 1–3),
  Remark 6.1, and open problem (3) of §8 ("we expect that the proof of Theorem 1.1 extends to ... $\mathbb R^m$ ... $\beta>m$ ... and to
  components of level sets for which a law of large numbers is available; we have not written out these extensions").
- `targets/nodal-concentration-bf/constructor_A.md` (the planar constructor file). Its §5 remarks list the $\mathbb R^m$ extension as
  "[claimed, not written out]", with derivatives of $q$ up to order $\lfloor m/2\rfloor+3$ in $L^2$ (Sobolev embedding) and $\beta>m$. The
  extra derivatives are not needed: three suffice in every dimension (Lemmas 3.1 and 3.5; Morrey's inequality is applied pathwise with
  $p=2m$, and only $L^2$ norms of derivatives of $k_r$ up to order two enter).
- `targets/kostlan-lower-tail/constructor_A.md` §9 (verified, see `targets/kostlan-lower-tail/AUDIT.md`): 9.1 stability in $\mathbb R^m$,
  9.2 counting facts, 9.3 Morrey with $p=2m$, 9.4 Hoeffding over colour classes, 9.5 few bad cells, 9.6 convex sets in $\mathbb R^m$; and
  Lemma 10.2 (net-argument Bulinskaya), used here only as a model.
- NS16 (arXiv:1507.02017): Theorem 1 (`thm:Euclid-version`), Lemma 4 (`lemma:indep`), Lemma 6 (`lemma:Bulinskaya`), Lemma 8
  (`lemma:abstract`), Lemma 10 (`lemma:small-components`), §5.8 (`subsubsect:moment_estimate`), Lemma 11 (`lemma:gauss-funct-anal`, §6.3.1),
  the positivity proof §6.3.2, Appendix C.1 (quadratic hypersurface criterion).
- Third-party sources were read from `/tmp` only (NS16, RV19 arXiv:1711.05009, BMR20 arXiv:1811.08169v3, McA26 arXiv:2601.04002v2, BDFZ
  arXiv:1709.06760, FFM26 arXiv:2605.20587); nothing was copied into the repository.

---

## 3. Preliminaries in $\mathbb R^m$

### 3.1 Notation
$|x|$ Euclidean norm, $|x|_\infty$ max norm, $B(x,t)$/$\bar B(x,t)$ open/closed balls, $\omega_m=\operatorname{vol}B(0,1)$,
$|\mathbb S^{m-1}|=m\omega_m$. $\|\cdot\|$ and $\langle\cdot,\cdot\rangle$ are the norm and inner product of $L^2(\mathbb R^m)$. $c_p=\mathbb E|Z|^p$ for
$Z\sim N(0,1)$. For $u\in C^1$, $\mu>0$ and $A\subset\mathbb R^m$:
$\mathrm{Crit}_\mu(u;A)=\{x\in A:\ |u(x)|\le\mu,\ |\nabla u(x)|\le\mu\}$. $\|\nabla^2u(x)\|$ is the operator norm of the Hessian.

### 3.2 White noise and truncation

For a Borel $V\subset\mathbb R^m$, $\mathcal F(V)$ is the completed $\sigma$-algebra generated by $W(\varphi)$, $\varphi\in L^2$ vanishing a.e. outside
$V$; for pairwise disjoint $V_1,\dots,V_n$ these $\sigma$-algebras are independent (jointly Gaussian, uncorrelated generators).

**Lemma 3.1 [proved; planar Lemma 2.1 transplanted].** Let $j\ge0$ and $k\in C^{j+1}(\mathbb R^m)$ with $\partial^\alpha k\in L^2$ for
$|\alpha|\le j+1$. Then $k*W$ has a version with $C^j$ paths, and for $|\alpha|\le j$ the field $\partial^\alpha(k*W)$ is a version of
$(\partial^\alpha k)*W$. If $\operatorname{supp}k\subset\bar B(0,a)$, then for every closed $E$ the restriction $(k*W)|_E$ is
$\mathcal F(E+\bar B(0,a))$-measurable.

*Proof.* The planar proof (case $m=2$, $j=2$) with two changes. (i) For $|\alpha|\le j$ let $Z_\alpha=(\partial^\alpha k)*W$. As there,
$\mathbb E|Z_\alpha(x)-Z_\alpha(y)|^2\le|x-y|^2\|\nabla\partial^\alpha k\|^2$; the increments are centred Gaussian, so
$\mathbb E|Z_\alpha(x)-Z_\alpha(y)|^{2m}=(2m-1)!!\,(\mathbb E|Z_\alpha(x)-Z_\alpha(y)|^2)^m\le(2m-1)!!\,\|\nabla\partial^\alpha k\|^{2m}|x-y|^{m+m}$,
and the Kolmogorov–Chentsov theorem for fields indexed by $\mathbb R^m$ (moment exponent $2m$, excess $m>0$; e.g. Kallenberg,
*Foundations of Modern Probability*, 2nd ed., Theorem 3.23) gives continuous versions. (In the plane the fourth moment was used; in
$\mathbb R^m$ a moment of order $>m$ is needed, and Gaussianity makes every moment available at no cost.) (ii) The Riemann-sum argument of
the planar proof, run in each coordinate direction $e_1,\dots,e_m$ for $|\alpha|\le j-1$, shows $Z_\alpha\in C^1$ with
$\partial_iZ_\alpha=Z_{\alpha+e_i}$; by induction $Z_0\in C^j$ with $\partial^\alpha Z_0=Z_\alpha$. Locality is verbatim. $\square$

We use $j=2$ throughout, and $j=4$ only in §8.4. Fix a radial $\chi\in C_c^\infty(\mathbb R^m)$, $0\le\chi\le1$, $\chi=1$ on $B(0,1)$,
$\operatorname{supp}\chi\subset B(0,2)$; for $r\ge1$ put $\chi_r=\chi(\cdot/r)$ and
$$q_r=q\chi_r,\quad k_r=q(1-\chi_r),\quad F_r=q_r*W,\quad G_r=k_r*W.$$
Exactly as in the planar paper (the Leibniz rule and dominated convergence; nothing depends on $m$),
$$\|\partial^\alpha k_r\|\le C_\chi\sum_{\gamma\le\alpha}\|\partial^\gamma q\,\mathbf 1_{\{|x|\ge r\}}\|\xrightarrow[r\to\infty]{}0\qquad(|\alpha|\le3),\tag{3.1}$$
$F,F_r,G_r$ have $C^2$ versions, $F=F_r+G_r$ everywhere almost surely, $F_r$ and $G_r$ are stationary, $F_r|_E$ is
$\mathcal F(E+\bar B(0,2r))$-measurable, so **restrictions of $F_r$ to closed sets at mutual distances $>4r$ are independent**, and
$K_{G_r}(y)=\mathbb E G_r(x+y)G_r(x)=\int k_r(y+w)k_r(w)\,dw$.

### 3.3 Nazarov–Sodin in $\mathbb R^m$, and Bulinskaya at every level

**Lemma 3.2 [proved; planar Lemma 2.2 transplanted].** Assume (W1$_m$) and (W3) (no decay is needed here).
- (a) The spectral measure $\rho=|\hat q(\lambda)|^2d\lambda$ of $F$ satisfies $(\rho1)$–$(\rho3)$ of NS16, Theorem 1, and $(\rho4)$. Hence $\nu>0$
  and $a_0(t)/t^m\to\nu$ as $t\to\infty$.
- (b) $\mathbb E F(x)\partial_iF(x)=0$, and $\Sigma=(\langle\partial_iq,\partial_jq\rangle)_{i,j\le m}$, the covariance matrix of $\nabla F(x)$, is positive
  definite. So $(F(x),\nabla F(x))\sim N(0,\operatorname{diag}(\|q\|^2,\Sigma))$ has a density bounded by
  $D=(2\pi)^{-(m+1)/2}(\|q\|^2\det\Sigma)^{-1/2}$, for every $x$.

*Proof.* (a) With $\hat q(\lambda)=\int q(x)e^{-2\pi ix\cdot\lambda}dx$, Plancherel gives $\mathbb EF(x)F(0)=\int q(x+w)q(w)\,dw=\int e^{2\pi ix\cdot\lambda}|\hat q(\lambda)|^2d\lambda$,
which is the normalization of NS16 ($k=\mathcal F\rho$ with $e^{2\pi ix\cdot\lambda}$); $F$ is a continuous centred stationary Gaussian field.
$(\rho1)$: $\int|\lambda|^4|\hat q|^2d\lambda=(2\pi)^{-4}\sum_{i,j=1}^m\|\partial_i\partial_jq\|^2<\infty$ (because
$\widehat{\partial_i\partial_jq}=-4\pi^2\lambda_i\lambda_j\hat q$ and $\sum_{i,j}\lambda_i^2\lambda_j^2=|\lambda|^4$). $(\rho2)$: $\rho$ is absolutely continuous,
so it has no atoms. $(\rho3)$: $\rho\ne0$ by (W3) and Plancherel, and linear hyperplanes are Lebesgue-null. $(\rho4)$: NS16, Appendix C.1
(stated and proved in $\mathbb R^m$) shows that if $(\rho4)$ fails then $\operatorname{spt}\rho$ is contained in a set $\{\lambda:A\lambda\cdot\lambda=b\}$
with $A$ a symmetric $m\times m$ matrix and $b\in\mathbb R$ not both zero (its proof: otherwise the vectors $(1,\lambda_i\lambda_j)_{i\le j}$,
$\lambda\in\operatorname{spt}\rho$, span $\mathbb R^{m(m+1)/2+1}$, and two finite cosine sums with frequencies in $\operatorname{spt}\rho$ produce the
required function). Such a set is the zero set of a nonzero polynomial, hence Lebesgue-null, whereas
$\rho(\operatorname{spt}\rho)=\rho(\mathbb R^m)>0$ and $\rho\ll d\lambda$ force $\operatorname{vol}(\operatorname{spt}\rho)>0$. So $(\rho4)$ holds and NS16,
Theorem 1 gives $\nu>0$; its $L^1$ convergence with $S=\Lambda^\circ(0,1)$ gives $a_0(t)/t^m\to\nu$.
(b) By Lemma 3.1, $\mathbb E F(x)\partial_iF(x)=\langle q,\partial_iq\rangle=\partial_ik(0)$ with $k(y)=\langle q(\cdot+y),q\rangle$ even and
differentiable, so it is $0$ (this is also NS16, Lemma 4). $a^{\mathsf T}\Sigma a=\|a\cdot\nabla q\|^2$; if it vanishes for a unit vector $a$,
then $q$ is constant on every line parallel to $a$, and since $q\in L^2$, Fubini gives $q=0$ a.e. on almost every such line, so $q\equiv0$
by continuity, contradicting (W3). (The planar proof used (W2) here; $q\in L^2$ suffices.) The density bound is the Gaussian density
at its maximum. $\square$

**Lemma 3.3 (Bulinskaya at every level, uniform in the level) [proved; modelled on Kostlan Lemma 10.2].** Assume (W1$_m$), (W3). Let
$Q=\Lambda(x_0,s)$ with $s\ge1$, $\mu\in(0,1]$, $A\ge1$ and $\ell\in\mathbb R$. Then
$$\mathbb P\{\mathrm{Crit}_\mu(F-\ell;Q)\ne\varnothing\}\le\mathbb P\{\sup_Q|\nabla F|>A\}+\mathbb P\{\sup_Q\|\nabla^2F\|>A\}+2^{m+1}D(s+1)^m(1+A\sqrt m)^{m+1}\mu .$$
Consequently: (a) $\sup_{\ell\in\mathbb R}\mathbb P\{\mathrm{Crit}_\mu(F-\ell;Q)\ne\varnothing\}\to0$ as $\mu\downarrow0$; (b) for every $\ell$, almost surely there is no
$x\in\mathbb R^m$ with $F(x)=\ell$ and $\nabla F(x)=0$.

*Proof.* Tile $Q$ into $n=\lceil s/\mu\rceil^m\le((s+1)/\mu)^m$ closed cubes of side $s/\lceil s/\mu\rceil\le\mu$, with centres $u_l$. On the
event $\{\sup_Q|\nabla F|\le A,\ \sup_Q\|\nabla^2F\|\le A\}$, a point $x\in\mathrm{Crit}_\mu(F-\ell;Q)$ in the cube of $u_l$ has
$|x-u_l|\le\sqrt m\mu/2$, hence (segments stay in the convex cube $Q$) $|F(u_l)-\ell|\le\mu+A\sqrt m\mu$ and $|\nabla F(u_l)|\le\mu+A\sqrt m\mu$.
By Lemma 3.2(b) the probability that $(F(u_l)-\ell,\nabla F(u_l))\in[-a,a]^{m+1}$, $a=(1+A\sqrt m)\mu$, is at most $D(2a)^{m+1}$, for every
$\ell$. Summing over $l$ gives the third term. (a) By stationarity the first two terms do not depend on $x_0$ or $\ell$, and they tend to $0$
as $A\to\infty$ because $\nabla F,\nabla^2F$ are continuous and $Q$ is compact; choose $A$, then $\mu$. (b) As $\mu\downarrow0$ the events
$\{\mathrm{Crit}_\mu(F-\ell;Q)\ne\varnothing\}$ decrease to $\{\exists x\in Q:F(x)=\ell,\nabla F(x)=0\}$ (compactness, continuity); its probability is at
most the first two terms for every $A$, hence $0$. Countably many cubes cover $\mathbb R^m$. (Measurability: the minimum over $Q$ of a
continuous random function is an infimum over a countable dense set.) $\square$

This replaces, and extends to all levels, the use of NS16, Lemma 6 (which is stated for the centred field at level $0$) in planar Lemma
2.2(b). Only $C^2$ paths are used; no quantitative bound on $\nabla^2F$ is needed.

### 3.4 The remainder is uniformly small (no decay used)

**Lemma 3.4 (Morrey, $p=2m$) = Kostlan 9.3 [proved there].** There is $C_{M,m}$ with
$\sup_U|\phi|^{2m}\le C_{M,m}\int_U(|\phi|^{2m}+\sum_{i=1}^m|\partial_i\phi|^{2m})\,dx$ for every closed unit cube $U\subset\mathbb R^m$ and
$\phi\in C^1(\mathbb R^m)$. (From GT01, Lemma 7.16, $|\phi(x)-\phi_U|\le\frac{(\sqrt m)^m}{m}\int_U|x-y|^{1-m}|\nabla\phi(y)|dy$, and Hölder's
inequality; the kernel $|x-y|^{(1-m)p/(p-1)}$ is integrable on $U$ because $p=2m>m$.)

**Lemma 3.5 [proved; planar Lemma 2.4 transplanted].** Assume (W1$_m$). Let $s\ge1$, $Q$ a closed cube of side $s$, $r\ge1$, $i\le m$, $p=2m$. Then
$$\mathbb E\sup_Q|G_r|^p\le c_pC_{M,m}(s+1)^m\sum_{|\alpha|\le1}\|\partial^\alpha k_r\|^p,\qquad\mathbb E\sup_Q|\partial_iG_r|^p\le c_pC_{M,m}(s+1)^m\sum_{|\alpha|\le1}\|\partial^\alpha\partial_ik_r\|^p,$$
and both tend to $0$ as $r\to\infty$. Consequently $m_r(s):=(\mathbb E\sup_QG_r^2)^{1/2}\to0$, and for every $\mu>0$ both
$\mathbb P\{\sup_Q|G_r|\ge\mu\}$ and $\mathbb P\{\sup_Q|\nabla G_r|\ge\mu\}$ tend to $0$.

*Proof.* $Q$ is a union of at most $\lceil s\rceil^m\le(s+1)^m$ closed unit cubes contained in $Q$ (possible because $s\ge1$). Apply
Lemma 3.4 pathwise to $\phi=G_r\in C^2$ and to $\phi=\partial_iG_r\in C^1$ on each, take expectations, use Fubini, stationarity and
$\mathbb E|\partial^\alpha G_r(x)|^p=c_p\|\partial^\alpha k_r\|^p$ for $|\alpha|\le2$ (Lemma 3.1). The bounds tend to $0$ by (3.1) (derivatives of $k_r$ up
to order $2$ are used). Then $m_r(s)^2\le(\mathbb E\sup_Q|G_r|^p)^{2/p}$; Markov's inequality gives $\mathbb P\{\sup_Q|G_r|\ge\mu\}\le\mu^{-p}\mathbb E\sup_Q|G_r|^p$ and
$\mathbb P\{\sup_Q|\nabla G_r|\ge\mu\}\le\sum_i\mathbb P\{\sup_Q|\partial_iG_r|\ge\mu/\sqrt m\}\le m^m\mu^{-p}\sum_i\mathbb E\sup_Q|\partial_iG_r|^p$. $\square$

**The truncation remainder bound under (W2$_m$).** Lemma 3.5 uses only (W1$_m$): the remainder $G_r$ is small in sup norm on a fixed cube
because $\|\partial^\alpha k_r\|\to0$, which is an $L^2$-tail statement. The decay (W2$_m$) enters only through the *covariance* of $G_r$,
uniformly in $r$: since $0\le1-\chi_r\le1$,
$$|K_{G_r}(y)|\le\int|q(y+w)||q(w)|\,dw\le2^{\beta+1}c_{\beta,m}A^2(1+|y|)^{-\beta},\qquad c_{\beta,m}=\int_{\mathbb R^m}(1+|x|)^{-\beta}dx=|\mathbb S^{m-1}|\int_0^\infty\frac{\rho^{m-1}d\rho}{(1+\rho)^\beta},\tag{3.2}$$
(split the integral at $|w|=|y|/2$: on $|w|\ge|y|/2$ use $(1+|w|)^{-\beta}\le2^\beta(1+|y|)^{-\beta}$, on $|w|<|y|/2$ use $|y+w|\ge|y|/2$),
and $c_{\beta,m}<\infty$ **iff $\beta>m$**. This bound is used only in Lemma 5.1.

### 3.5 Probabilistic tools (dimension-free)

- *Borell–TIS* (planar (2.2); AT07, Theorem 2.1.1): for a centred Gaussian process on a countable set $T$ with $\sup_TZ_t<\infty$ a.s.,
  $\mathbb E\sup_TZ_t<\infty$ and $\mathbb P\{\sup Z-\mathbb E\sup Z>u\}\le e^{-u^2/(2\sigma_T^2)}$, $\sigma_T^2=\sup_T\mathbb EZ_t^2$.
- **Lemma 3.6 (Hoeffding over classes) = planar Lemma 2.5** (its statement already allows any number $P$ of classes; see also Kostlan 9.4):
  if $X_j\in[0,M]$, $j\in J$, have a common mean $m_X$, $J=\bigsqcup_{a}J_a$ with $P$ classes and $(X_j)_{j\in J_a}$ independent for each $a$,
  then $\mathbb P\{\sum_JX_j\le|J|(m_X-t)\}\le e^{-2t^2|J|/(PM^2)}$.
- **Lemma 3.7 (few bad cubes) = planar Lemma 4.1 in $\mathbb R^m$ (= Kostlan 9.5).** Let $s\ge1$, $J\subset\mathbb Z^m$ finite nonempty, $(Q_j)_{j\in J}$
  closed cubes of side $s'\in[s,s+4]$ with $Q_j\subset\Lambda(sj,s+4)$, $H$ a centred stationary Gaussian field on $\mathbb R^m$ with continuous
  paths and covariance $K_H$, $m_H^2=\max_j\mathbb E\sup_{Q_j}H^2$, $\sigma_H^2=\max_j\sum_k\sup_{x\in Q_j,y\in Q_k}|K_H(x-y)|$. If $\mu>0$,
  $\delta\in(0,1]$ and $\mu\sqrt\delta\ge2m_H$, then $\mathbb P\{\#\{j:\sup_{Q_j}|H|\ge\mu\}\ge\delta|J|\}\le\exp(-\mu^2\delta|J|/(8\sigma_H^2))$.
  *Proof:* the planar proof verbatim ($t_j$ runs over $Q_j\cap\mathbb Q^m$; Schur test for $(K_H(t_j-t_k))_{j,k}$; $\mathbb E\Phi\le\sqrt{|J|}m_H$;
  Borell–TIS). No dimension enters.

### 3.6 Convex geometry in $\mathbb R^m$

**Lemma 3.8.** Let $K\subset\mathbb R^m$ be bounded, open, convex, and $\tau,s>0$.
- (a) $\operatorname{vol}\{x\in K:\operatorname{dist}(x,\mathbb R^m\setminus K)\le\tau\}\le\tau\operatorname{per}K$. [Kostlan 9.6; planar Lemma 2.6(a).]
- (b) $s^m\#\{j\in\mathbb Z^m:\Lambda(sj,s)\subset K\}\ge\operatorname{vol}K-\sqrt m\,s\operatorname{per}K$. [Kostlan 9.6: a point at distance $>\sqrt ms$ from
  $K^c$ lies in a cube $\Lambda(sj,s)$ of diameter $\sqrt ms$, which is then inside $K$; apply (a).]
- (c) [new, elementary] If $0\in S$ and $B(0,r_S)\subset S$, then $\bar S(R)+\bar B(0,\tau)\subset(R+\tau/r_S)\bar S$ for $R>0$, hence
  $\operatorname{vol}(\bar S(R)+\bar B(0,\tau))\le(R+\tau/r_S)^m\operatorname{vol}S=(1+\tau/(r_SR))^m\operatorname{vol}S(R)$.

*Proof of (c).* For $x\in\bar S(R)$ and $|v|\le\tau$, with $\lambda=R/(R+\tau/r_S)$,
$x+v=(R+\tau/r_S)\,[\lambda\,(x/R)+(1-\lambda)(r_Sv/\tau)]$, a dilate of a convex combination of $x/R\in\bar S$ and $r_Sv/\tau\in\bar B(0,r_S)\subset\bar S$.
The boundary of a bounded convex set is Lebesgue-null, so $\operatorname{vol}\bar S=\operatorname{vol}S$. $\square$

### 3.7 Stability and counting (dimension-free, deterministic)

**Lemma 3.9 (stability) = Kostlan 9.1 (planar Lemma 3.1 in $\mathbb R^m$).** Let $u\in C^2(\mathbb R^m)$, $g\in C(\mathbb R^m)$, $\mu,\lambda>0$, $l=\mu/\lambda$,
$\Gamma$ a compact component of $Z(u)$, $W_\Gamma=\{x:\operatorname{dist}(x,\Gamma)<l\}$; assume (a) every $x\in W_\Gamma$ has $|u(x)|>\mu$ or
$|\nabla u(x)|>\lambda$, and (b) $\sup_{W_\Gamma}|g|<\mu$. Let $A_\Gamma$ be the component of $\{|u|<\mu\}$ containing $\Gamma$. Then $A_\Gamma\subset W_\Gamma$,
$Z(u+g)$ has a component $C_\Gamma\subset A_\Gamma$, and distinct $\Gamma,\Gamma'$ satisfying (a) have disjoint $A_\Gamma,A_{\Gamma'}$, so $\Gamma\mapsto C_\Gamma$ is
injective.

**Corollary 3.10 (counting) = Kostlan 9.2 (planar Corollary 3.2 in $\mathbb R^m$).** For bounded open $U\subset\mathbb R^m$: (a) locality — $N(u;U)$
depends only on $u|_{\bar U}$; (b) superadditivity over pairwise disjoint open subsets; (c) lower semicontinuity for $u\in C^2$ with
$|u|+|\nabla u|>0$ on $\bar U$; (d) measurability of $N(\Phi;U)$ for a random field $\Phi$ with $C^2$ paths and $|\Phi|+|\nabla\Phi|>0$ on
$\bar U$ almost surely.

These are statements about deterministic functions, so levels cost nothing: we apply them to $u=F-\ell$, $u=F_r-\ell$, $g=\pm G_r$.
By Lemma 3.3(b) and Corollary 3.10(d), $N(F-\ell;U)$ is a random variable for every bounded open $U$ and every $\ell$. The truncated counts
below are measurable by the argument after planar Corollary 3.2: each count of $F_r-\ell$ is multiplied by the indicator of an event on
which $|F_r-\ell|+|\nabla F_r|>0$ on the closed cube.

---

## 4. The scheme (planar proof of Theorem 1.1, read in $\mathbb R^m$ at level $\ell$)

Split $F=F_r+G_r$ with $F_r$ of finite range $4r$. Cut $S(R)$ into cubes $Q_j=\Lambda(sj,s)$. In each cube count the components of
$Z(F_r-\ell)$ in the slightly smaller open cube, truncated at $M$ and switched off when $F_r-\ell$ has a $\mu$-near-critical point in $Q_j$.
(i) Deterministically (stability), every such component produces a distinct component of $Z(F-\ell)$ inside $Q_j$, unless
$\sup_{Q_j}|G_r|\ge\mu$; so $N_S(R;F-\ell)\ge\sum_jX_j-M\cdot\#\{\text{bad }j\}$. (ii) The $X_j$ are bounded and independent in each of $p^m$
residue classes, so Hoeffding gives speed $|J|\asymp R^m$. (iii) The number of bad cubes exceeds $\delta|J|$ only with probability
$e^{-c|J|}$, by one Borell–TIS inequality for $(\sum_j\sup_{Q_j}G_r^2)^{1/2}$, whose variance proxy is a covariance row sum, finite iff
$\beta>m$ (Lemma 5.1). (iv) The mean $\mathbb EX_j$ is close to $s^m\nu(\ell)$ (Proposition 6.2). Steps (i)–(iii) are dimension-free apart
from bookkeeping; step (iv) is where $\ell\ne0$ needs the new inputs.

---

## 5. The variance proxy: where $\beta>m$ is used

**Lemma 5.1 [proved; planar Lemma 4.2 with the exponent changed].** Assume (W2$_m$) with $\beta>m$. Let
$n_m(t)=(2t+1)^m-(2t-1)^m\le2m(2t+1)^{m-1}$ (the number of $k\in\mathbb Z^m$ with $|k|_\infty=t\ge1$) and
$$\sigma_W^2=2^{\beta+1}c_{\beta,m}A^2\Bigl(11^m+\sum_{t\ge6}n_m(t)\,(1+t/6)^{-\beta}\Bigr)<\infty .$$
Then for all $r\ge1$, $s\ge1$, finite $J\subset\mathbb Z^m$ and cubes $Q_j$ as in Lemma 3.7, the field $H=G_r$ has $\sigma_H^2\le\sigma_W^2$.

*Proof.* By (3.2), $|K_{G_r}(y)|\le2^{\beta+1}c_{\beta,m}A^2(1+|y|)^{-\beta}$, uniformly in $r$. If $|j-k|_\infty=t\ge6$, then
$Q_j-Q_k\subset s(j-k)+[-(s+4),s+4]^m$, so every $y\in Q_j-Q_k$ has $|y|\ge|y|_\infty\ge st-s-4\ge t-5\ge t/6$ (as $(s-1)(t-1)\ge0$ and $t\ge6$).
There are $11^m$ indices $k$ with $|j-k|_\infty\le5$ (bounded by $2^{\beta+1}c_{\beta,m}A^2$ each) and $n_m(t)$ with $|j-k|_\infty=t$; the mean value
theorem gives $n_m(t)\le2m(2t+1)^{m-1}$. The series converges because $n_m(t)(1+t/6)^{-\beta}=O(t^{m-1-\beta})$ and $\beta>m$. $\square$

*Where the hypotheses are used (R$^m$ version of planar Remark 5.2(a)).* $\beta>m$ is used twice in Lemma 5.1, both times in the same
way: $c_{\beta,m}<\infty$ (integrability of $(1+|x|)^{-\beta}$ on $\mathbb R^m$) and summability of the row sum over $\mathbb Z^m$. Nowhere else in
Theorems A and C(b) is decay used. (In Theorem C(d) the decay is used once more, only to get $q\in L^1$; see §8.4.) Proposition D shows
that $\beta>m$ cannot be weakened to $\beta\ge m$.

---

## 6. The mean density at level $\ell$, and the mean of the truncated counts

**Lemma 6.1 (superadditivity) [proved].** Assume (W1$_m$), (W3) and let $\ell\in\mathbb R$. For $0<t\le t'$, $a_\ell(t')\ge\lfloor t'/t\rfloor^m a_\ell(t)$.
Consequently $\lim_{t\to\infty}t^{-m}a_\ell(t)$ exists in $[0,\infty]$ and equals $\sup_{t>0}t^{-m}a_\ell(t)$.

*Proof.* Let $k=\lfloor t'/t\rfloor$. The $k^m$ open cubes $\Lambda^\circ(x_i,t)$ obtained by cutting $\Lambda(0,kt)$ into cubes of side $t$ are
pairwise disjoint and contained in $\Lambda^\circ(0,t')$. By Corollary 3.10(b), $N(F-\ell;\Lambda^\circ(0,t'))\ge\sum_iN(F-\ell;\Lambda^\circ(x_i,t))$,
and by stationarity each term has mean $a_\ell(t)$. Hence
$t'^{-m}a_\ell(t')\ge(kt/t')^m\,t^{-m}a_\ell(t)\ge(1-t/t')^m\,t^{-m}a_\ell(t)$, so $\liminf_{t'\to\infty}t'^{-m}a_\ell(t')\ge t^{-m}a_\ell(t)$ for every $t>0$.
Thus $\liminf\ge\sup\ge\limsup$. $\square$

So $\nu(\ell)=\sup_{t>0}t^{-m}a_\ell(t)$, and $\nu(0)=\nu$ by Lemma 3.2(a). No law of large numbers is used to *define* $\nu(\ell)$.

For $s\ge8$, $M\in\mathbb N$, $\mu\in(0,1]$, $r\ge1$ and $\ell\in\mathbb R$ let $Q=\Lambda(0,s)$, $Q^-=\Lambda^\circ(0,s-2)$ and
$$Y=\mathbf 1[\mathrm{Crit}_\mu(F_r-\ell;Q)=\varnothing]\cdot N(F_r-\ell;Q^-),\qquad X=\min(Y,M).$$
By Corollary 3.10, $X$ is a $[0,M]$-valued random variable and a function of $F_r|_Q$.

**Proposition 6.2 [proved; planar Proposition 5.1 with $\nu$ replaced by $\nu(\ell)$].** Assume (W1$_m$), (W3). Let $\ell\in\mathbb R$, $\kappa\ge0$ and $\eta>0$
with $\kappa+7\eta<\nu(\ell)$. There are $s\ge8$, $M\in\mathbb N$ with $M\ge\eta s^m$, $\mu\in(0,\frac12]$ and $r_0\ge1$, depending only on $\kappa,\eta,\ell,q$, such
that $\mathbb EX\ge(\kappa+4\eta)s^m$ for every $r\ge r_0$.

*Proof.* The parameters are chosen in the order $s,M,\mu,r_0$.
(1) By Lemma 6.1, $t^{-m}a_\ell(t)\to\nu(\ell)>\kappa+7\eta$, and $(1-4/s)^m\to1$; choose $s\ge8$ with $a_\ell(s-4)\ge(\kappa+7\eta)(s-4)^m$ and
$(s-4)^m\ge\frac{\kappa+6\eta}{\kappa+7\eta}s^m$. Then $N_0=N(F-\ell;\Lambda^\circ(0,s-4))$ has $\mathbb EN_0\ge(\kappa+6\eta)s^m$.
(2) By monotone convergence choose $M\ge\eta s^m$ with $\mathbb E\min(N_0,M)\ge(\kappa+5\eta)s^m$ (finiteness of $\mathbb EN_0$ is not needed).
(3) By Lemma 3.3(a), applied with threshold $2\mu$, choose $\mu\in(0,\frac12]$ with $\mathbb P\{\mathrm{Crit}_{2\mu}(F-\ell;Q)\ne\varnothing\}\le\eta s^m/(2M)$.
(4) By Lemma 3.5 choose $r_0$ with $\mathbb P\{\sup_Q|G_r|\ge\mu\}+\mathbb P\{\sup_Q|\nabla G_r|\ge\mu\}\le\eta s^m/(2M)$ for all $r\ge r_0$.
Let $r\ge r_0$ and $B=\{\mathrm{Crit}_{2\mu}(F-\ell;Q)=\varnothing\}\cap\{\sup_Q|G_r|<\mu\}\cap\{\sup_Q|\nabla G_r|<\mu\}$, so $\mathbb P(B^c)\le\eta s^m/M$. On $B$:
(i) $\mathrm{Crit}_\mu(F_r-\ell;Q)=\varnothing$, since $|F(x)-\ell|>2\mu$ implies $|F_r(x)-\ell|\ge|F(x)-\ell|-|G_r(x)|>\mu$ and $|\nabla F(x)|>2\mu$
implies $|\nabla F_r(x)|>\mu$;
(ii) for every component $\Gamma$ of $Z(F-\ell)$ contained in $\Lambda^\circ(0,s-4)$ (compact, being closed and bounded), Lemma 3.9 applies with
$u=F-\ell$, $g=-G_r$, thresholds $2\mu,2\mu$, $l=1$: the $1$-neighbourhood $W_\Gamma$ lies in $\Lambda^\circ(0,s-2)=Q^-\subset Q$, (a) holds because
$\mathrm{Crit}_{2\mu}(F-\ell;Q)=\varnothing$, and (b) because $\sup_Q|G_r|<\mu$. The components $C_\Gamma\subset W_\Gamma\subset Q^-$ of
$Z(F-\ell-G_r)=Z(F_r-\ell)$ are distinct.
Hence $Y\ge N_0$ on $B$, and $\mathbb EX\ge\mathbb E[\min(N_0,M);B]\ge\mathbb E\min(N_0,M)-M\mathbb P(B^c)\ge(\kappa+5\eta)s^m-\eta s^m=(\kappa+4\eta)s^m$. $\square$

As in the plane, the constant of the truncated field $F_r$ is never used, and all parameters except $r$ are fixed before $r$: the
control of near-critical points of $F_r-\ell$ is uniform in the truncation radius.

---

## 7. The lower tail at speed $R^m$: proof of Theorem A and of Theorem C(b)

**Theorem 7.1 [proved].** Assume (W1$_m$), (W2$_m$), (W3), let $\ell\in\mathbb R$ and $0<\kappa<\nu(\ell)$. There are $c=c(\kappa,\ell,q)>0$ and
$R_0=R_0(\kappa,\ell,q,S)$ such that $\mathbb P\{N_S(R;F-\ell)<\kappa\operatorname{vol}S(R)\}\le2e^{-c\operatorname{vol}S(R)}$ for $R\ge R_0$.

*Proof.* Let $\eta=(\nu(\ell)-\kappa)/8$ if $\nu(\ell)<\infty$ and $\eta=1$ otherwise, so $\kappa+7\eta<\nu(\ell)$, and take $s,M,\mu,r_0$ from
Proposition 6.2. Put $\delta=\eta s^m/M\in(0,1]$. Fix $r\ge r_0$ so large that $m_r(s)\le\mu\sqrt\delta/2$ (Lemma 3.5), and put $p=\lceil4r/s\rceil+2$.

*Tiles.* $Q_j=\Lambda(sj,s)$, $Q_j^-=\Lambda^\circ(sj,s-2)$, $J=\{j\in\mathbb Z^m:Q_j\subset S(R)\}$. By Lemma 3.8(b) and disjointness of interiors,
$$\operatorname{vol}S(R)\ge|J|s^m\ge\operatorname{vol}S(R)-\sqrt m\,sR^{m-1}\operatorname{per}S.\tag{7.1}$$
$Y_j,X_j$ are $Y,X$ with $Q,Q^-$ replaced by $Q_j,Q_j^-$, and $D=\#\{j\in J:\sup_{Q_j}|G_r|\ge\mu\}$.

*Deterministic step.* Let $j\in J$ with $\mathrm{Crit}_\mu(F_r-\ell;Q_j)=\varnothing$ and $\sup_{Q_j}|G_r|<\mu$. For each component $\Gamma$ of
$Z(F_r-\ell)$ contained in $Q_j^-$, Lemma 3.9 applies with $u=F_r-\ell$, $g=G_r$, thresholds $\mu,\mu$, $l=1$: $W_\Gamma\subset\Lambda^\circ(sj,s)$,
(a) holds because $\mathrm{Crit}_\mu(F_r-\ell;Q_j)=\varnothing$, (b) because $\sup_{Q_j}|G_r|<\mu$. It gives components $C_\Gamma\subset\Lambda^\circ(sj,s)$ of
$Z(F_r+G_r-\ell)=Z(F-\ell)$, distinct for distinct $\Gamma$. The tiles have disjoint interiors and lie in $S(R)$, so all these components, over
all such $j$, are distinct components of $Z(F-\ell)$ contained in $S(R)$. Since $Y_j=0$ when $\mathrm{Crit}_\mu(F_r-\ell;Q_j)\ne\varnothing$, and
$Y_j\ge X_j$, $X_j\le M$,
$$N_S(R;F-\ell)\ge\sum_{j\in J}Y_j\mathbf 1[\sup_{Q_j}|G_r|<\mu]\ge\sum_{j\in J}X_j-MD.\tag{7.2}$$

*Probabilistic step.* The $X_j$ take values in $[0,M]$, have the common mean $\mathbb EX$ (stationarity of $F_r$), and $X_j$ is a function of
$F_r|_{Q_j}$. For $a\in\{0,\dots,p-1\}^m$ let $J_a=\{j\in J:j\equiv a\bmod p\}$ ($P=p^m$ classes). Distinct $j,k\in J_a$ have $|j-k|_\infty\ge p$, so
$\operatorname{dist}(Q_j,Q_k)\ge(p-1)s\ge4r+s>4r$, and $(X_j)_{j\in J_a}$ are independent (§3.2). Lemma 3.6 with $t=\eta s^m$ gives
$$\mathbb P\Bigl\{\sum_JX_j\le|J|(\mathbb EX-\eta s^m)\Bigr\}\le\exp\Bigl(-\frac{2\eta^2s^{2m}|J|}{p^mM^2}\Bigr).$$
Lemma 3.7 with $H=G_r$ (so $m_H=m_r(s)$ by stationarity and $\mu\sqrt\delta\ge2m_r(s)$) and Lemma 5.1 give
$$\mathbb P\{D\ge\delta|J|\}\le\exp\Bigl(-\frac{\mu^2\delta|J|}{8\sigma_W^2}\Bigr).$$

*Conclusion.* Outside these two events, (7.2), Proposition 6.2, $M\delta=\eta s^m$ and (7.1) give
$$N_S(R;F-\ell)\ge|J|(\mathbb EX-\eta s^m)-M\delta|J|\ge(\kappa+2\eta)|J|s^m\ge(\kappa+2\eta)\bigl(\operatorname{vol}S(R)-\sqrt m\,sR^{m-1}\operatorname{per}S\bigr),$$
which is at least $\kappa\operatorname{vol}S(R)$ as soon as $R\ge R_2:=(\kappa+2\eta)\sqrt m\,s\operatorname{per}S/(2\eta\operatorname{vol}S)$. For
$R\ge R_1:=2\sqrt m\,s\operatorname{per}S/\operatorname{vol}S$, (7.1) gives $|J|\ge\operatorname{vol}S(R)/(2s^m)$. Hence for $R\ge R_0:=\max(R_1,R_2)$,
$$\mathbb P\{N_S(R;F-\ell)<\kappa\operatorname{vol}S(R)\}\le2e^{-c\operatorname{vol}S(R)},\qquad c=\min\Bigl(\frac{\eta^2s^m}{p^mM^2},\ \frac{\mu^2\eta}{16M\sigma_W^2}\Bigr).$$
$c$ depends only on $\kappa,\ell,q$ (and $m$); $R_0$ depends also on $S$. $\square$

**Proof of Theorem A.** If $\varepsilon\ge\nu$ the event is empty. Otherwise apply Theorem 7.1 with $\ell=0$ and $\kappa=\nu-\varepsilon$, using
$\nu(0)=\nu$ (Lemma 3.2(a) and Lemma 6.1). $\square$

**Proof of Theorem C(b).** If $\varepsilon\ge\nu(\ell)$ the event is empty; otherwise apply Theorem 7.1 with $\kappa=\nu(\ell)-\varepsilon$ ($\nu(\ell)<\infty$ by
Proposition 8.2). $\square$

**Remark 7.2 (every change from the plane, and the $m$-dependence of the exponents).**

| Item | plane ($m=2$), planar paper | $\mathbb R^m$, this file |
|---|---|---|
| smoothness of $q$ | (W1): $C^3$, $L^2$ derivatives to order 3 | (W1$_m$): the same; no extra derivatives |
| Kolmogorov–Chentsov | 4th moments | moments of order $2m>m$ (Lemma 3.1) |
| Morrey exponent | $p=4$ (Lemma 2.3) | $p=2m$ (Lemma 3.4 = Kostlan 9.3) |
| remainder bound | $3C_M(s+1)^2\sum\|\partial^\alpha k_r\|^4$ | $c_{2m}C_{M,m}(s+1)^m\sum\|\partial^\alpha k_r\|^{2m}$; no decay used (Lemma 3.5) |
| decay | $\beta>2$ | $\beta>m$, used only in Lemma 5.1; sharp (Proposition D) |
| $c_\beta$ | $2\pi/((\beta-1)(\beta-2))$ | $c_{\beta,m}=|\mathbb S^{m-1}|\int_0^\infty\rho^{m-1}(1+\rho)^{-\beta}d\rho=|\mathbb S^{m-1}|\,\Gamma(m)\Gamma(\beta-m)/\Gamma(\beta)$ |
| near / shell counts in $\sigma_W^2$ | $121$ / $8t$ | $11^m$ / $n_m(t)\le2m(2t+1)^{m-1}$ |
| residue classes | $p^2$ | $p^m$ |
| tile count (7.1) | $\sqrt2\,sR\operatorname{per}S$ | $\sqrt m\,sR^{m-1}\operatorname{per}S$ (surface area) |
| Bulinskaya | NS16 Lemma 6, level $0$ | Lemma 3.3, every level, uniform in $\ell$ |
| mean density | $\nu$ from NS16 Theorem 1 | $\nu(\ell)=\sup_tt^{-m}a_\ell(t)$ (Lemma 6.1); $=\nu$ at $\ell=0$ |
| rate | $c=\min(\frac{\eta^2s^2}{p^2M^2},\frac{\mu^2\eta}{16M\sigma_W^2})$ | $c=\min(\frac{\eta^2s^m}{p^mM^2},\frac{\mu^2\eta}{16M\sigma_W^2})$ |
| $R_0$ | $\max(\frac{2\sqrt2s\operatorname{per}S}{\operatorname{vol}S},\frac{\sqrt2\nu s\operatorname{per}S}{3\eta\operatorname{vol}S})$ | $\max(\frac{2\sqrt ms\operatorname{per}S}{\operatorname{vol}S},\frac{(\kappa+2\eta)\sqrt ms\operatorname{per}S}{2\eta\operatorname{vol}S})$ |

As in the plane, $c$ is not explicit ($s$ comes from the unquantified limit $t^{-m}a_\ell(t)\to\nu(\ell)$, $M$ from the tail of $N_0$, $\mu$ from
the qualitative Lemma 3.3); per the owner directive no constant is chased.

---

## 8. The constant $\nu(\ell)$: existence, positivity, finiteness, identification (Theorem C(a), (c), (d))

Existence of the limit and $\nu(\ell)=\sup_t$ is Lemma 6.1; $\nu(0)=\nu$ is Lemma 3.2(a). Where the literature stands: NS16, Theorem 1 is
stated for the zero set only. McAuley (McA26, arXiv:2601.04002v2, §1) remarks: "Although the result was stated only for the level set at
$\ell=0$, the proof holds verbatim for excursion sets and arbitrary levels", and proves a law of large numbers at every level by another
method (McA26, Theorem 2.2), under assumptions that include $C^4$ paths (§8.4). Under (W1$_m$) alone we prove what is needed.

### 8.1 Positivity

**Proposition 8.1 [proved; NS16 Lemma 11 and App. C.1, with a scaling].** Assume (W1$_m$), (W3). For every $\ell\in\mathbb R$ there is $t>0$ with
$a_\ell(t)>0$; hence $\nu(\ell)\ge t^{-m}a_\ell(t)>0$.

*Proof.* By Lemma 3.2(a) and NS16, App. C.1, there are a finite compactly supported Hermitian measure $\mu$ with
$\operatorname{spt}\mu\subset\operatorname{spt}\rho$, a bounded domain $D$ and $u_0\in D$ with $h=\mathcal F\mu$ real, $h(u_0)=:a>0$ and $h|_{\partial D}<0$; put
$b=\max_{\partial D}h<0$ ($\partial D$ is compact and nonempty). Choose $\lambda>(|\ell|+1)/a$ and $\mu_\pm=\pm\lambda\mu$ (again compactly supported,
Hermitian, with support in $\operatorname{spt}\rho$), with the sign $+$ if $\ell\ge0$ and $-$ if $\ell<0$; let $h_\pm=\mathcal F\mu_\pm=\pm\lambda h$.
If $\ell\ge0$: $h_+(u_0)-\ell>1$ and $h_+-\ell\le\lambda b-\ell<0$ on $\partial D$. If $\ell<0$: $h_-(u_0)-\ell=-\lambda a+|\ell|<-1$ and
$h_--\ell\ge\lambda|b|+|\ell|>0$ on $\partial D$. In both cases there is $\epsilon>0$ such that every continuous $G$ with
$\|G-h_\pm\|_{C(\bar D)}<\epsilon$ has $G-\ell$ of one strict sign at $u_0$ and of the opposite strict sign on $\partial D$. For such $G$, $Z(G-\ell)\cap\partial D=\varnothing$
and $Z(G-\ell)\cap D\ne\varnothing$ ($D$ is connected, and $G-\ell$ takes the sign of its boundary values at points of $D$ near $\partial D$); the set
$Z(G-\ell)\cap D=Z(G-\ell)\cap\bar D$ is open and closed in $Z(G-\ell)$, so every component of $Z(G-\ell)$ meeting $D$ is contained in $D$. Choose a
closed ball $\bar B\supset\bar D$ and $t$ with $\bar D\subset\Lambda^\circ(0,t)$. NS16, Lemma 11 gives
$\mathbb P\{\|F-h_\pm\|_{C(\bar B)}<\epsilon\}>0$, and on this event $N(F-\ell;\Lambda^\circ(0,t))\ge1$. So $a_\ell(t)>0$. $\square$

(NS16 §6.3.2 is the case $\ell=0$, $\lambda=1$.)

### 8.2 Finiteness, uniformly in $\ell$

**Proposition 8.2 [proved; NS16 Lemmas 8, 10 and §5.8 run at level $\ell$].** Assume (W1$_m$), (W3). There is $C_0(q)<\infty$ with
$\mathbb EN(F-\ell;B(0,R))\le C_0(q)R^m$ for all $R\ge2$ and all $\ell\in\mathbb R$. Hence $a_\ell(t)\le C_0(q)(\sqrt m\,t/2)^m$ for $t\ge4/\sqrt m$, and
$\nu(\ell)=\lim_tt^{-m}a_\ell(t)\le C(q):=C_0(q)(m/4)^{m/2}$.

*Proof.* Let $f=F/\|q\|$ and $\ell'=\ell/\|q\|$; the components of $\{F=\ell\}$ are those of $\{f=\ell'\}$.
*Standing assumptions of NS16 §5.1 (with $U=\mathbb R^m$, any $R$; $f$ is normalized).* (i) $K_f(x,y)=\langle q(x-\cdot),q(y-\cdot)\rangle/\|q\|^2$ is
$C^{2,2}$ (indeed $C^{3,3}$), with $\partial_x^\alpha\partial_y^\gamma K_f(x,y)=\langle(\partial^\alpha q)(x-\cdot),(\partial^\gamma q)(y-\cdot)\rangle/\|q\|^2$ (Lemma 3.1), so
$\max_{|\alpha|\le2}|\partial_x^\alpha\partial_y^\alpha K_f(x,y)|_{y=x}|=\max_{|\alpha|\le2}\|\partial^\alpha q\|^2/\|q\|^2=:M_f$;
(ii) the covariance matrix $C_x$ of $\nabla f(x)$ is $\Sigma/\|q\|^2$, with $\det C_x=\kappa_f:=\det\Sigma/\|q\|^{2m}>0$ (Lemma 3.2(b)). Both are independent of
$x$, $R$ and $\ell$. By Lemma 3.3(b), almost surely $\ell'$ is not a critical value of $f$, so $Z(f-\ell')$ is a closed $C^2$ hypersurface.
*Step 1 (NS16 §5.8 at level $\ell'$).* Each component $\gamma\subset B_R$ of $Z(f-\ell')$ is the outer boundary of a component $G$ of
$\mathbb R^m\setminus Z(f-\ell')$ with $\bar G\subset B_R$, and distinct $\gamma$ give distinct $G$; NS16's argument uses only that the zero set is a
closed $C^1$ hypersurface, true for $Z(f-\ell')$. The components $G$ with $\operatorname{vol}G\ge\operatorname{vol}B(1)$ and $\bar G\subset B_R$ number at most $R^m$.
Hence $N(f-\ell';B_R)\le N_{\rm reg}(B_R;f-\ell')+R^m$, where $N_{\rm reg}$ counts the components $Y$ of $\mathbb R^m\setminus Z(f-\ell')$ with
$\bar Y\subset B_R$ and $\operatorname{vol}Y<\operatorname{vol}B(1)$.
*Step 2 (NS16 Lemma 10 at level $\ell'$).* $\mathbb E^*N_{\rm reg}(B_R;f-\ell')^{q_0}\le C_1R^{q_0m}$ with $q_0>1$ and $C_1$ depending only on
$m,M_f,\kappa_f$. The proof of NS16 Lemma 10 applies with two changes. First, in each regular domain $Y_i$, $f-\ell'$ has a strict sign and
vanishes on $\partial Y_i\ne\varnothing$, so $|f-\ell'|$ has an interior maximum at a point $z_i$ with $\nabla f(z_i)=0$; and for the nearest point
$p\in\partial Y_i\cap X_j$ one has $f(p)=\ell'$ (instead of $f(p)=0$), so the bound on $|f(x)|$ in that proof becomes the same bound on
$|f(x)-\ell'|$ (it only uses $\nabla f$). Second, NS16's $\Phi=|f|^{-t}|\nabla f|^{-tm}$ is replaced by $\Phi_{\ell'}=|f-\ell'|^{-t}|\nabla f|^{-tm}$, and NS16
Lemma 8 needs $\sup_x\mathbb E\Phi_{\ell'}(x)^{q_0}<\infty$ for some $t<1<q_0$ with $tq_0<1$. By independence of $f(x)$ and $\nabla f(x)$ (Lemma 3.2(b))
$$\mathbb E\Phi_{\ell'}(x)^{q_0}=\mathbb E|f(x)-\ell'|^{-tq_0}\cdot\mathbb E|\nabla f(x)|^{-tmq_0}\le\Bigl(1+\frac{2(2\pi)^{-1/2}}{1-tq_0}\Bigr)\,\mathbb E|\nabla f(0)|^{-tmq_0},$$
(the density of $f(x)\sim N(0,1)$ is at most $(2\pi)^{-1/2}$; split at $|f-\ell'|=1$), and the last factor is finite because $tmq_0<m$ and
$\nabla f(0)$ has a bounded density on $\mathbb R^m$. This is uniform in $\ell'$ and $x$. The Hölder-norm moments
$\sup_x\mathbb E\|f\|_{\bar B(x,1),1+\beta'}^p<\infty$ used there depend only on $M_f$ (NS16 §5.1 and its appendix), not on the level.
Combining, $\mathbb EN(F-\ell;B(0,R))\le C_1^{1/q_0}R^m+R^m=:C_0(q)R^m$. Since $\Lambda^\circ(0,t)\subset B(0,\sqrt m\,t/2)$, the bound on $a_\ell(t)$ follows,
and Lemma 6.1 gives $\nu(\ell)=\lim_tt^{-m}a_\ell(t)\le C_0(q)(m/4)^{m/2}$. $\square$

### 8.3 The law of large numbers in cubes, and the a.s. liminf

**Proposition 8.3 [proved].** Assume (W1$_m$), (W2$_m$), (W3) and $\ell\in\mathbb R$. Then almost surely
$\liminf_{R\to\infty}N_S(R;F-\ell)/\operatorname{vol}S(R)\ge\nu(\ell)$, and $Z_R:=N(F-\ell;\Lambda^\circ(0,R))/R^m\to\nu(\ell)$ in $L^1$.

*Proof.* Let $0<\kappa<\nu(\ell)$. By Theorem 7.1 and Borel–Cantelli, almost surely $N_S(n;F-\ell)\ge\kappa\operatorname{vol}S(n)$ for all large integers $n$.
For $n\le R<n+1$, $S(n)\subset S(R)$ ($S$ is convex and contains $0$), so $N_S(R;F-\ell)/\operatorname{vol}S(R)\ge\kappa(n/(n+1))^m$. Letting $\kappa\uparrow\nu(\ell)$
along a countable set gives the liminf. With $S=\Lambda^\circ(0,1)$ this says $\liminf Z_R\ge\nu(\ell)$ a.s.; also $\mathbb EZ_R=R^{-m}a_\ell(R)\le\nu(\ell)<\infty$
(Lemma 6.1, Proposition 8.2). So $(\nu(\ell)-Z_R)^+\to0$ a.s. and is bounded by $\nu(\ell)$, hence $\mathbb E(\nu(\ell)-Z_R)^+\to0$, and
$\mathbb E|Z_R-\nu(\ell)|=2\mathbb E(\nu(\ell)-Z_R)^++\mathbb E(Z_R-\nu(\ell))\le2\mathbb E(\nu(\ell)-Z_R)^+\to0$. $\square$

### 8.4 Identification with McAuley's constant (Theorem C(d))

McA26 (arXiv:2601.04002v2), Theorem 2.2 (label `t:lln`; the first theorem of §2, after Definition 2.1; amsart counters per section):
*Let $f$ satisfy Assumption (Basic) and $\ell\in\mathbb R$, and suppose Assumption (CovDecay-Weak) holds. Then there is $c=c(\ell)\in\mathbb R$
with $\Phi(\Lambda_R,f)/R^d\to c$ almost surely and in $L^2$*, for every bounded excursion/level-set functional $\Phi$ (Definition 2.1),
where $\Lambda_R=[-R/2,R/2]^d$ and the components counted are those of $\{f=\ell\}$ that intersect $\Lambda_R$ but not $\partial\Lambda_R$.
(Basic): $d\ge2$; $\mathbb Ef(0)=0$, $\operatorname{Var}f(0)=1$; $f$ is $C^4$ a.s.; $\sup_{|\alpha|\le2}|\partial^\alpha K(x)|\to0$ as $|x|\to\infty$; the support
of the spectral measure contains an open set. (CovDecay-Weak): $\int_{\Lambda_R^2}\widetilde K(x-y)\,dx\,dy=O(R^{2d}(\log R)^{-1-\epsilon})$,
$\widetilde K(x)=\sup_{|y-x|\le1}|K(y)|$; McAuley notes that $|K(x)|\le C(1+|x|)^{-\beta}$ with some $\beta>0$ suffices.

*Check for $f=F/\|q\|$ under (W1$_m$), (W2$_m$), (W3) and $q\in C^5$, $\partial^\alpha q\in L^2$ ($|\alpha|\le5$):* $d=m\ge2$; centred with unit
variance; $C^4$ paths by Lemma 3.1 with $j=4$; $\partial^\alpha k(y)=\langle\partial^\alpha q(\cdot+y),q\rangle\to0$ as $|y|\to\infty$ for $|\alpha|\le2$ (inner
products of a fixed $L^2$ function with translates of another; approximate both by compactly supported functions); by (W2$_m$) with
$\beta>m$, $q\in L^1$, so $\hat q$ is continuous and, by (W3) and Plancherel, not identically $0$: $\{\hat q\ne0\}$ is a nonempty open set
inside $\operatorname{spt}\rho$ (this is the only use of decay in (d); under (W1$_m$) alone the support of $|\hat q|^2d\lambda$ has positive measure but
need not contain an open set); finally $|K(x)|\le2^{\beta+1}c_{\beta,m}A^2(1+|x|)^{-\beta}/\|q\|^2$ by (3.2). The component count is a bounded
level-set functional ($\varphi\equiv1$), and a component meeting the closed cube but not its boundary lies in the open cube, so
$\Phi(\Lambda_R,f)=N(F-\ell;\Lambda^\circ(0,R))$ at McAuley's level $\ell/\|q\|$. McA26, Theorem 2.2 gives a.s. and $L^2$ convergence to
$c(\ell/\|q\|)$; by Proposition 8.3 the $L^1$ limit is $\nu(\ell)$, so $c(\ell/\|q\|)=\nu(\ell)$. $\square$

**Proof of Theorem C.** (a): Lemma 6.1, Lemma 3.2(a), Propositions 8.1 and 8.2. (b): §7. (c): Proposition 8.3. (d): §8.4. $\square$

**What is not claimed at level $\ell\ne0$.** Almost sure convergence of $N_S(R;F-\ell)/\operatorname{vol}S(R)$ for general convex $S$ under (W1$_m$) alone
(we prove the a.s. liminf for every $S$, and $L^1$ convergence for cubes; a.s. convergence for cubes under $C^5$ via McA26). None of this is
needed for the lower tail.

**Remark 8.5 (nodal lower concentration).** Beliaev–Muirhead–Wigman (BMW19, arXiv:1901.09000, Definition 1.4) say that a field has the
*nodal lower concentration property* if $\mathbb P\{\mathcal N(F;R)/\operatorname{vol}B(R)<c_{NS}-\epsilon\}=o(R^{-d})$ for every $\epsilon>0$, where $\mathcal N(F;R)$ is the
number of nodal domains (components of $\mathbb R^d\setminus Z(F)$) lying in $B(R)$ and $c_{NS}$ is its mean density. They note that it holds when the
covariance is at most $|x|^{-3d-\delta}$, and that it is plausible for all fields satisfying their axioms.
(a) [proved] For every $q*W$ with (W1$_m$), (W2$_m$), (W3), the property holds, with an exponential bound. Indeed, almost surely $0$ is a
regular value (Lemma 3.3(b)), and then sending a nodal domain $G$ with $\bar G\subset B(R)$ to its outer boundary is a bijection onto the
components of $Z(F)$ contained in $B(R)$: the outer boundary lies in one component $\gamma\subset\partial G$ (a component of $Z(F)$ meeting $\partial G$
lies in $\partial G$, because $G$ occupies exactly one side of $Z(F)$ near each of its boundary points), distinct components give distinct domains
(NS16 §5.8), and the inverse sends $\gamma$ to the domain adjacent to $\gamma$ on its bounded side, whose closure lies in the bounded component
of $\mathbb R^m\setminus\gamma$, hence in the convex set $B(R)$. A domain lying in $B(R)$ has its closure in $B(R)$ unless $Z(F)$ is tangent to
$\partial B(R)$, a null event (NS16, Lemma 6(ii), applied to $F/\|q\|$). So $\mathcal N(F;R)=N(R;F)$ almost surely, $c_{NS}=\nu$, and Theorem A with
$S$ the unit ball applies.
(b) [conditional on BMW19, Theorem 1.5(b) as stated there; statement read, proof not checked] Their axioms also ask for a spectral moment
of order $p>6$ (their $(\rho2)$, giving $C^3$ paths), which holds if moreover $q\in C^4$ with $\partial^\alpha q\in L^2$ for $|\alpha|\le4$ (then
$\int|\lambda|^8|\hat q|^2<\infty$), and $c_{NS}>0$ (Lemma 3.2(a)). Under that extra assumption their Theorem 1.5(b) gives
$\mathbb E\bigl|\operatorname{vol}B(R)\,\mathbf 1_{\{\mathcal N(F;R)>0\}}/\mathcal N(F;R)-1/\nu\bigr|\to0$.
Proposition D shows that the exponential form of the property fails for some fields satisfying all these axioms (it says nothing about the
weaker $o(R^{-d})$ form).

---

## 9. Proof of Theorem B (Bargmann–Fock on $\mathbb R^m$)

Let $q=(2/\pi)^{m/4}e^{-|x|^2}$. Then $q*\tilde q(y)=(2/\pi)^{m/2}\int e^{-|x-z|^2-|y-z|^2}dz$ with $|x-z|^2+|y-z|^2=2|z-\frac{x+y}2|^2+\frac12|x-y|^2$ and
$\int e^{-2|w|^2}dw=(\pi/2)^{m/2}$, so the covariance is $K(x-y)=e^{-|x-y|^2/2}>0$. $q$ satisfies (W1$_m$), (W2$_m$) for every $\beta$, and (W3); so
Theorems A and C apply and $\nu,\nu(\ell)>0$. Let $Q_0=[0,1]^m$. Clearly $p_0\le\mathbb P\{F(0)>0\}=\frac12$.

*Step 1: $p_0>0$ [planar Step 1, dimension-free].* Let $h=\mathbf 1_{B(0,1)}$, $e=h/\|h\|$, $g=q*h$ (continuous and positive since $q>0$),
$\gamma=\min_{Q_0}g>0$, $\xi=W(e)\sim N(0,1)$ and $F^\perp=F-\xi(q*e)$. Since $\mathbb EF(x)\xi=(q*e)(x)$, the continuous Gaussian field $F^\perp$ is
independent of $\xi$, and $F+tg=(\xi+t\|h\|)(q*e)+F^\perp$. The laws $N(t\|h\|,1)$ and $N(0,1)$ are mutually absolutely continuous, so the laws
of $F+tg$ and $F$ on $C(Q_0)$ are. Choose $t$ with $\mathbb P\{\sup_{Q_0}|F|<t\gamma\}>0$; there $\min_{Q_0}(F+tg)>0$. Hence $p_0>0$.

*Step 2: association [planar Step 2; Pitt's theorem holds for Gaussian vectors of any size].* For distinct lattice cubes
$Q_i=z_i+Q_0$, $z_i\in\mathbb Z^m$ ($i\le n$), $\eta>0$, $L\in\mathbb N$, let $A_i^{L,\eta}=\{F(x)>\eta\ \forall x\in Q_i\cap2^{-L}\mathbb Z^m\}$. The Gaussian vector
$(F(x))_{x\in\bigcup_iQ_i\cap2^{-L}\mathbb Z^m}$ has positive covariances, so it is associated (Pitt 1982), and for the increasing events
$A_i^{L,\eta}$ (Esary–Proschan–Walkup 1967) and stationarity,
$\mathbb P(\bigcap_iA_i^{L,\eta})\ge\prod_i\mathbb P(A_i^{L,\eta})\ge\mathbb P\{\min_{Q_0}F>\eta\}^n$. Let $L\to\infty$ (the events decrease to "$F>\eta$ at all dyadic
points of $\bigcup Q_i$", contained in $\{\min_{\bigcup Q_i}F>0\}$ by continuity), then $\eta\downarrow0$: $\mathbb P\{\min_{\bigcup Q_i}F>0\}\ge p_0^n$.

*Step 3: counting [planar Step 3 with Lemma 3.8(c)].* Let $Q_1,\dots,Q_n$ be the lattice cubes $z+Q_0$ meeting $\bar S(R)$. They cover $\bar S(R)$,
have disjoint interiors, diameter $\sqrt m$, and lie in $\bar S(R)+\bar B(0,\sqrt m)$; by Lemma 3.8(c) with $\tau=\sqrt m$,
$n\le(1+\sqrt m/(r_SR))^m\operatorname{vol}S(R)$. *Level $\ell$:* if $\ell\le0$, then on $\{\min_{\bigcup Q_i}F>0\}$ the set $\{F=\ell\}$ misses $\bar S(R)$;
if $\ell>0$, then on $\{\max_{\bigcup Q_i}F<0\}$ it misses $\bar S(R)$, and this event has the same probability as $\{\min_{\bigcup Q_i}F>0\}$
because $-F$ has the law of $F$. In both cases $N_S(R;F-\ell)=0$ there, so, as $p_0<1$,
$\mathbb P\{N_S(R;F-\ell)=0\}\ge p_0^n\ge p_0^{(1+\sqrt m/(r_SR))^m\operatorname{vol}S(R)}$.

*Optimality.* For $R\ge1$ the exponent is at most $(1+\sqrt m/r_S)^m\operatorname{vol}S(R)$, so $\mathbb P\{N_S(R;F-\ell)=0\}\ge e^{-C\operatorname{vol}S(R)}$ with
$C=(1+\sqrt m/r_S)^m\log(1/p_0)$. For $0<\varepsilon<\nu(\ell)$, $\{N_S(R;F-\ell)=0\}\subset\{N_S(R;F-\ell)<(\nu(\ell)-\varepsilon)\operatorname{vol}S(R)\}$, and
Theorem C(b) (Theorem A at $\ell=0$) gives the matching upper bound. $\square$

(As in planar Remark 6.1, Steps 1–3 use only $K\ge0$, $p_0>0$ and stationarity, so Theorem B holds for every $q*W$ with (W1$_m$)–(W3) and
$q*\tilde q\ge0$, with $h$ in Step 1 replaced by $\sum_l\tilde q(\cdot-y_l)$ over a fine grid.)

---

## 10. Proof of Proposition D (sharpness of $\beta>m$)

Let $\frac m2<\beta\le m$ and $q=q_\beta=(1+|x|^2)^{-\beta/2}>0$. Then $q\in C^\infty$ with $|\partial^\alpha q(x)|\le C_\alpha(1+|x|)^{-\beta-|\alpha|}$, so
$\partial^\alpha q\in L^2$ for all $\alpha$ (as $2\beta>m$): (W1$_m$) and (W3) hold, and $(1+|x|)^2\le2(1+|x|^2)$ gives $|q(x)|\le2^{\beta/2}(1+|x|)^{-\beta}$.
Lemma 3.2 (which uses no decay) gives $\nu>0$. Let $\rho_S=\max_{x\in\bar S}|x|$ and $R'=\rho_SR$, so $\bar S(R)\subset\bar B(0,R')$.

*The shift.* For $a>0$ let $h=a\mathbf 1_{B(0,2R')}$, $e=h/\|h\|$, $\xi=W(e)\sim N(0,1)$, $F^\perp=F-\xi(q*e)$, independent of $\xi$ as in §9, Step 1,
and $F+q*h=(\xi+\|h\|)(q*e)+F^\perp$. For a Borel set $E$ of continuous functions on $\bar S(R)$, writing $\mathbf 1_E(F)=\Psi(\xi,F^\perp)$ and
changing variables in the independent coordinate $\xi$,
$$\mathbb P\{F+q*h\in E\}=\mathbb E\bigl[\mathbf 1_E(F)\,e^{\|h\|\xi-\|h\|^2/2}\bigr]\le\mathbb P\{F\in E\}^{1/2}\bigl(\mathbb Ee^{2\|h\|\xi-\|h\|^2}\bigr)^{1/2}=\mathbb P\{F\in E\}^{1/2}e^{\|h\|^2/2},$$
i.e. $\mathbb P\{F\in E\}\ge\mathbb P\{F+q*h\in E\}^2e^{-\|h\|^2}$, with $\|h\|^2=a^2\omega_m(2R')^m$.

*The shift is large on $\bar S(R)$.* For $|x|\le R'$, $B(x,R')\subset B(0,2R')$ and $q>0$, so
$(q*h)(x)\ge a\int_{B(0,R')}q\ge a\,2^{-\beta/2}|\mathbb S^{m-1}|\int_1^{R'}\rho^{m-1-\beta}d\rho$ (using $1+|z|^2\le2|z|^2$ for $|z|\ge1$). Hence, for $R'\ge R'_0$,
$$\min_{\bar S(R)}q*h\ \ge\ a\,\theta(R'),\qquad \theta(R')=\begin{cases}c_1R'^{\,m-\beta},&c_1=\frac{2^{-\beta/2}|\mathbb S^{m-1}|}{2(m-\beta)},\ \beta<m,\\ c_2\log R',&c_2=2^{-m/2}|\mathbb S^{m-1}|,\ \beta=m.\end{cases}$$

*The field is not too large on $\bar S(R)$.* Let $T_1=\mathbb E\sup_{\Lambda(0,1)}|F|<\infty$ (Borell–TIS applied to $\pm F$ on a countable dense subset
of the cube) and $\sigma^2=\|q\|^2$. The $n\le(2R'+2)^m$ closed unit cubes $\Lambda(z,1)$, $z\in\mathbb Z^m$, meeting $\bar B(0,R')$ cover $\bar S(R)$; by
Borell–TIS for the process $\pm F$ on each of them and stationarity, $\mathbb P\{\sup_{\Lambda(z,1)}|F|>T_1+u\}\le e^{-u^2/(2\sigma^2)}$. With
$u=\sigma\sqrt{2\log(2(2R'+2)^m)}$ and $H=T_1+u$, a union bound gives $\mathbb P\{\sup_{\bar S(R)}|F|\le H\}\ge\frac12$, and $H^2\le C_3\log R$ for
$R\ge2$.

*Conclusion.* Choose $a=2H/\theta(R')$, so $q*h\ge2H$ on $\bar S(R)$. With $E=\{w:\min_{\bar S(R)}w>0\}$: on $\{\sup_{\bar S(R)}|F|\le H\}$ we have
$\min_{\bar S(R)}(F+q*h)\ge H>0$, so $\mathbb P\{F+q*h\in E\}\ge\frac12$ and
$$\mathbb P\{N_S(R;F)=0\}\ge\mathbb P\{\min_{\bar S(R)}F>0\}\ge\tfrac14\exp\Bigl(-\frac{4H^2\omega_m2^mR'^m}{\theta(R')^2}\Bigr)
=\begin{cases}\tfrac14\exp(-O(R^{2\beta-m}\log R)),&\beta<m,\\ \tfrac14\exp(-O(R^m/\log R)),&\beta=m.\end{cases}$$
Since $2\beta-m<m$, in both cases the exponent is $o(R^m)=o(\operatorname{vol}S(R))$, which contradicts any bound
$\mathbb P\{N_S(R;F)<(\nu-\varepsilon)\operatorname{vol}S(R)\}\le C'e^{-c\operatorname{vol}S(R)}$ for large $R$. $\square$

*Remarks.* (i) For these kernels the covariance $k=q*\tilde q$ is not integrable: elementary estimates give $k(y)\asymp|y|^{m-2\beta}$ for
$\beta<m$ and $k(y)\asymp|y|^{-m}\log|y|$ for $\beta=m$ (large $|y|$). The order $R^{2\beta-m}\log R$ is that of the persistence probabilities of
fields whose covariance decays like $|x|^{-(2\beta-m)}$: Feldheim–Feldheim–Muirhead (arXiv:2605.20587, Theorem 1) give
$-\log\mathbb P(\text{persistence on }B(T))\sim\|\mu_{a.c.}\|(d-\alpha)\operatorname{cap}_f(B(T))\log T$ for fields on $\mathbb R^d$ with spectral measure $\mu$
having a singularity of order $\alpha\in[0,d)$ at the origin, under regularity conditions that we did not check for $q_\beta$ (for a positive
covariance with $K(x)\asymp(1+|x|)^{-\alpha}$ one has $\operatorname{cap}_f(B(T))\asymp T^\alpha$, by comparing the energy of the uniform measure on $B(T)$
with $\min_{|x|\le2T}K(x)$; for $q_\beta$ with $\beta<m$, $\alpha=2\beta-m$). We use only our elementary lower bound. (ii) The same proof gives,
for every $q\ge0$ with (W1$_m$) and (W3), $\mathbb P\{N_S(R;F)=0\}\ge\frac14\exp(-CR^m\log R/(\int_{B(0,R')}q)^2)$ for large $R$; hence speed $R^m$
fails for every such $q$ with $(\int_{B(0,r)}q)^2/\log r\to\infty$ as $r\to\infty$. We state Proposition D only for the family $q_\beta$.

---

## 11. The planner's note, checked step by step

The note (`targets/SEVENTH_PASS_CANDIDATES.md`, "Notes for the coordinator", item 5): "the $\mathbb R^m$ ($m\ge3$) and $\ell\ne0$ versions of the
N095 lower tail (1) for $q*W$ look like corollaries of the all-$m$ Kostlan lower-tail proof (cells, uniform remainder bounds, flow box,
Hoeffding, Borell–TIS are dimension-free)."

1. *What the extension is a corollary of.* Of the **planar proof** of N095 (1) together with the **Kostlan §9 toolkit**, not of the Kostlan
   theorem. Kostlan §§6–8 and 10–11 (the spherical white-noise representation, the charts and cells on $\mathbb S^m$, the bounds uniform in the
   degree $n$, the local limit) are not used, except that Kostlan Lemma 10.2 serves as the model for Lemma 3.3: in flat space the cells are
   lattice cubes and uniformity comes from stationarity.
2. *Cells.* CONFIRMED: lattice cubes $\Lambda(sj,s)$, $j\in\mathbb Z^m$; the count (7.1) uses Kostlan 9.6 with surface area and $\sqrt m$.
3. *Uniform remainder bounds.* CONFIRMED with a change of exponent: Morrey with $p=2m$ (Kostlan 9.3), Kolmogorov–Chentsov with moments of
   order $>m$. No extra smoothness: (W1$_m$) has three derivatives in every dimension (Lemmas 3.1, 3.5). The remainder bound uses no decay.
4. *Flow box.* CONFIRMED: Kostlan 9.1 (compact $C^2$ hypersurfaces), applied to $u=F-\ell$ or $F_r-\ell$.
5. *Hoeffding.* CONFIRMED: $P=p^m$ residue classes (planar Lemma 2.5 already allows any $P$).
6. *Borell–TIS.* The inequality and planar Lemma 4.1 are dimension-free (Kostlan 9.5), **but the variance proxy is not**: $\sigma_W^2<\infty$
   needs $\beta>m$ (Lemma 5.1), and Proposition D shows that $\beta>m$ is necessary within (W2$_m$). The note's implicit hypothesis (the
   planar $\beta>2$) is therefore wrong for $m\ge3$; this is the one correction for $\ell=0$. (In the Kostlan proof this issue is invisible
   because the Kostlan remainder has Gaussian covariance decay.)
7. *Inputs the note does not list (for $\ell=0$).* The Nazarov–Sodin hypotheses and $\nu>0$ in $\mathbb R^m$ (Lemma 3.2(a), via NS16 App. C.1 in
   $\mathbb R^m$), Bulinskaya (Lemma 3.3), $\Sigma>0$ (Lemma 3.2(b)). All are dimension-free checks. **Verdict for $\mathbb R^m$, $\ell=0$: CONFIRMED,
   with the correction $\beta>2\to\beta>m$.**
8. *$\ell\ne0$.* The tools transfer by $u\mapsto u-\ell$, but three inputs are not tools: (a) the constant $\nu(\ell)$ — NS16, Theorem 1 states
   $\ell=0$ only, and the planar Proposition 5.1 takes its $s$ from NS16's $L^1$ convergence; here $\nu(\ell)$ is defined by superadditivity
   (Lemma 6.1), which needs no law of large numbers; (b) its positivity and finiteness (Propositions 8.1, 8.2; the first needs a scaling of
   the NS16 measure, the second NS16's Lemma 10 at level $\ell$); (c) Bulinskaya for the non-centred field $F-\ell$ (NS16 Lemma 6 is for level
   $0$; Lemma 3.3 here). **Verdict for $\ell\ne0$: CONFIRMED in outcome (Theorem C), REFUTED as stated ("corollaries"): the extra inputs are
   short but genuinely needed.** The a.s. law of large numbers at level $\ell$ is not needed; the $L^1$ law for cubes comes out of the lower
   tail (Proposition 8.3).

---

## 12. Literature

**Searches (all run on Mon Dec 21 2026, completed by 05:20 PT; third-party sources kept in `/tmp` only).**
arXiv API (export.arxiv.org, sorted by submission date; entries from 2023-06 to 2026-12 inspected):
`abs:nodal AND abs:concentration`; `abs:"nodal components" AND abs:"lower tail"` (no hits); `abs:"Nazarov-Sodin" AND abs:concentration`;
`abs:"number of connected components" AND abs:"Gaussian field" AND abs:concentration`; `cat:math.PR AND abs:nodal`;
`cat:math.PR AND abs:"excursion set"`; `cat:math.PR AND abs:"level set" AND abs:components`; `cat:math.PR AND abs:"Bargmann-Fock"`;
`cat:math.PR AND abs:"connected components" AND abs:Gaussian`; `cat:math.PR AND abs:"large deviation" AND abs:"Gaussian field" AND abs:components`
(no hits); `cat:math.PR AND abs:"lower concentration"` (no recent hits); author queries `au:McAuley`, `au:Muirhead_S`, `au:Rivera_A`,
`au:Vanneuville`, `au:Beliaev`, `au:Sodin`, `au:Wigman`, `au:Feldheim`, `au:Priya` (2024–2026 entries inspected). Web searches:
"exponential concentration number of nodal components Gaussian field higher dimensions lower tail 2025 2026 arXiv";
"\"level set\" components Gaussian field \"lower concentration\" OR \"lower tail\" \"Nazarov-Sodin\" R^d arXiv 2026". Abstracts read:
arXiv:2606.15630, 2507.06255, 2605.20587, 2612.12353, 2602.20434, 2610.37240, 2512.17524, 2012.10302, 1901.09000, 2501.14707. Full
sources read in `/tmp`: NS16, RV19, BMR20 (v3), McA26 (v2), BDFZ, FFM26.

**What is known.**
- *NS16* (arXiv:1507.02017, Theorem 1): in $\mathbb R^m$, every $m$, the law of large numbers (a.s. and $L^1$) for the zero set; $\nu>0$ under $(\rho4)$.
  No rate. Level $0$ only.
- *Rivera–Vanneuville* (RV19, arXiv:1711.05009, Theorem 1.4): **planar** lower tail, $C_0e^{-c_0s}$ for covariance $\le Ce^{-c|x|^2}$ and $C_0s^{4-\alpha+\delta}$
  for $|\kappa|\le C|x|^{-\alpha}$, $\alpha>4$. Nothing in $\mathbb R^m$, $m\ge3$.
- *Beliaev–Muirhead–Rivera* (BMR20, arXiv:1811.08169v3, Corollary 1.6): in $\mathbb R^d$, for super-additive topological counts that satisfy a law
  of large numbers (this includes components of level sets at any level; non-centred fields are covered by their Remark 1.4):
  $c_4s^{2d-\alpha+\delta}$ if $\kappa(x)\le c_2|x|^{-\alpha}$, and $c_4\exp(-\gamma s^{d\alpha/(d+\alpha)})$ for every $\gamma$ if $\kappa(x)\le c_2e^{-\beta|x|^\alpha}$. For
  Bargmann–Fock on $\mathbb R^m$ ($\alpha=2$) this is speed $R^{2m/(m+2)}<R^m$; for $q*W$ with power-law kernels (covariance $O(|x|^{-\beta})$) it
  is polynomial. The law of large numbers is an input there.
- *McAuley* (McA26, arXiv:2601.04002v2): Theorem 2.2, the law of large numbers at every level (a.s. and $L^2$) under (Basic) ($C^4$ paths) and
  (CovDecay-Weak); Corollary 2.5, two-sided super-polynomial concentration $O(R^{-N})$ for $C^\infty$ fields whose covariance decays faster
  than every power, in the setting of his Theorem 2.4; for level-set functionals in $d\ge3$ that setting requires (ArmDecay-NonCrit), which
  he notes holds for $|\ell|>\ell_c$ and which is not available at $\ell=0$ when $\ell_c>0$ (so it does not cover the nodal count for $m\ge3$).
  His introduction describes the lower concentration known for general fields as weaker, citing RV19 and BMR20.
- *BDFZ* (arXiv:1709.06760): $m=1$, zeros of stationary processes; the source of the finite-range/Hoeffding scheme.
- Eigenfunction ensembles (exponential concentration, dimension two): NS09 (spherical harmonics), Rozenshein (arithmetic waves), Lakshmi
  Priya (arXiv:2012.10302: planar monochromatic waves on growing balls).
- *Beliaev–Muirhead–Wigman* (arXiv:1901.09000): define the much weaker "nodal lower concentration" ($o(R^{-d})$), known under covariance
  $\le|x|^{-3d-\delta}$; see Remark 8.5.
- Related but different functionals, 2024–2026: Hegde (arXiv:2612.12353, probability of no critical point in a ball; speed $R^{d+o(1)}$ for
  short-range fields), Feldheim–Feldheim–Muirhead (arXiv:2605.20587, persistence for long-range fields; compare Proposition D),
  McAuley–Muirhead (arXiv:2501.14707, cluster counts of the lattice free field), Muirhead–Wigman (arXiv:2406.09659, giant component on
  spheres), Beliaev–Hegde (arXiv:2606.15630, 2602.20434), Gass–Peccati (arXiv:2512.17524), Cheng–Liu–Shao–Xu (arXiv:2610.37240). None gives a
  lower tail for component counts at speed $R^m$, $m\ge3$, or at a nonzero level.

**Verdicts.**
- *Theorem A for $m\ge3$:* **NEW AS FAR AS WE CAN TELL.** Previous best for these fields: BMR20, Corollary 1.6 (speed $R^{2m/(m+2)}$ for Bargmann–Fock,
  polynomial for power-law covariances). The planar paper's open problem (3) anticipated the statement and the condition $\beta>m$; the
  novelty is in writing it out, in showing that no extra smoothness is needed, and in the sharpness (Proposition D).
- *Theorem C ($\ell\ne0$, every $m\ge2$, including the plane):* **NEW AS FAR AS WE CAN TELL.** The existence of the constant is known
  (McA26, Theorem 2.2, under $C^4$; NS16 "verbatim" according to McA26); positivity at $\ell\ne0$ is the NS16 argument with a scaling
  (no novelty claimed); the route "lower tail $\Rightarrow$ $L^1$ law of large numbers in cubes" is elementary.
- *Theorem B:* elementary (planar Proposition 1.2 in $\mathbb R^m$); no novelty claimed.
- *Proposition D:* the persistence lower bound is elementary and of the order given by Feldheim–Feldheim–Muirhead for this class (no
  novelty claimed for it); the consequence that $\beta>m$ is sharp for Theorem A (and $\beta>2$ for item (1)) is new as far as we can tell.

---

## 13. Proposed text for the N095 sheet

A new item after (10), in the style of (1)–(2):

> \item[(11)] \emph{All dimensions and all levels.} Let $m\ge2$, let $W$ be white noise on $\R^m$ and $F=q*W$, where (W1$_m$)
> $q\in C^3(\R^m)$ and $\partial^\alpha q\in L^2(\R^m)$ for $|\alpha|\le3$; (W2$_m$) $|q(x)|\le A(1+|x|)^{-\beta}$ for some $A<\infty$ and $\beta>m$;
> (W3) $q\not\equiv0$. Let $S\subset\R^m$ be a bounded open convex set containing the origin. For $\ell\in\R$ and an open set $U\subset\R^m$ let
> $N(F-\ell;U)$ be the number of components of $\{F=\ell\}$ contained in $U$, and $N_S(R;F-\ell)=N(F-\ell;RS)$. Then $\nu(\ell)=\lim_{t\to\infty}t^{-m}\E N(F-\ell;(-\frac t2,\frac t2)^m)$ exists, equals the supremum over
> $t$, satisfies $0<\nu(\ell)<\infty$ and $\nu(0)=\nu$, and $N(F-\ell;(-\frac R2,\frac R2)^m)/R^m\to\nu(\ell)$ in $L^1$. For every $\varepsilon>0$ there are
> $c=c(\varepsilon,\ell,q)>0$ and $R_0=R_0(\varepsilon,\ell,q,S)$ with
> \[\P\{N_S(R;F-\ell)<(\nu(\ell)-\varepsilon)\operatorname{vol}(RS)\}\le2e^{-c\operatorname{vol}(RS)}\qquad(R\ge R_0).\]
> The decay condition is sharp: for every $\beta\in(\frac m2,m]$ the kernel $(1+|x|^2)^{-\beta/2}$ satisfies (W1$_m$), (W3) and the bound in
> (W2$_m$) with this $\beta$, and $\P\{N_S(R;F)=0\}\ge\frac14e^{-CR^{2\beta-m}\log R}$ ($\beta<m$), $\ge\frac14e^{-CR^m/\log R}$ ($\beta=m$); in particular
> $\beta>2$ in (1) cannot be replaced by $\beta\ge2$. For the Bargmann--Fock field on $\R^m$ and every $\ell$,
> $\P\{N_S(R;F-\ell)=0\}\ge p_0^{(1+\sqrt m/(r_SR))^m\operatorname{vol}(RS)}$, where $p_0=\P\{\min_{[0,1]^m}F>0\}>0$ and $B(0,r_S)\subset S$; so the
> speed $R^m$ is optimal at every level.

Proposed additions elsewhere on the sheet:
- *Answer (partial)*, first sentence: replace "in the plane, the lower tail in part (a) holds at the optimal speed $R^2$ for the white-noise
  fields $q*W$ with a $C^3$ kernel, $|q(x)|\le A(1+|x|)^{-\beta}$, $\beta>2$, among them the Bargmann--Fock field" by
  "in every dimension $m\ge2$ and at every level, the lower tail in part (a) holds at the optimal speed $R^m$ for the white-noise fields $q*W$
  with a $C^3$ kernel, $|q(x)|\le A(1+|x|)^{-\beta}$, $\beta>m$ (sharp), among them the Bargmann--Fock field on $\R^m$".
- *Novelty paragraph:* "(11) is new as far as we can tell for $m\ge3$, and for $\ell\ne0$ in every dimension: the previous lower-tail bounds
  in $\R^m$ were polynomial, or of speed $R^{2m/(m+2)}$ for the Bargmann--Fock field \cite[Corollary~1.6]{BMR20}, and McAuley's super-polynomial
  bounds \cite[Corollary~2.5]{McA26} need covariance decay faster than every power and, for level sets in $m\ge3$, an arm-decay hypothesis
  that fails at $\ell=0$ whenever the critical level $\ell_c$ is positive (expected for $m\ge3$, and proved under fast covariance decay, as
  recalled in \cite{McA26}). The existence of $\nu(\ell)$ is known under $C^4$ smoothness \cite[Theorem~2.2]{McA26}; here it follows from
  superadditivity, NS16's positivity argument and NS16's moment bound run at level $\ell$. The proof is that of (1) with Morrey's inequality
  for $p=2m$, $p^m$ residue classes and the covariance row sum, which is where $\beta>m$ is used. The sharpness example is a Cameron--Martin
  shift; compare the persistence asymptotics of Feldheim--Feldheim--Muirhead (arXiv:2605.20587)."
- *Still open:* replace "dimensions $m\ge3$, other levels and long-range fields, which are not treated" by "the lower tail for long-range
  fields ($\beta\le m$ in (W2$_m$), where speed $R^m$ fails by (11)): the correct speed, which for the kernels $(1+|x|^2)^{-\beta/2}$,
  $\frac m2<\beta<m$, is at most $R^{2\beta-m}\log R$ by (11)".
- *Audit record:* "item (11): `targets/rm-lower-tail/AUDIT.md`" (once audited).
- *Bibliography:* add FFM26: N.~Feldheim, O.~Feldheim, S.~Muirhead, *Persistence and entropic repulsion of stationary Gaussian fields with
  spectral singularity at the origin*, arXiv:2605.20587 (2026).

---

## 14. Numerics, and remarks

**[numerical] Sanity checks** (`code_A/check_elementary.py`, pure Python, about 3 seconds, writes nothing). They check, on finite ranges:
$n_m(t)=(2t+1)^m-(2t-1)^m$ equals $\#\{k\in\mathbb Z^m:|k|_\infty=t\}$ (brute force, $m\le5$, small $t$) and $n_m(t)\le2m(2t+1)^{m-1}$ ($m\le10$,
$t\le2000$); $st-s-4\ge t-5\ge t/6$ ($1\le s\le100$, $6\le t\le1000$); $c_{\beta,m}=|\mathbb S^{m-1}|B(m,\beta-m)$, which is $2\pi/((\beta-1)(\beta-2))$ for
$m=2$; the homothety inclusion of Lemma 3.8(c) at $20000$ random points each for an ellipsoid, a box and a simplex in $\mathbb R^3$; the radial
lower bound $\int_{B(0,R')}q_\beta\ge\theta(R')$ of §10 ($m=3,4$; $R'=10,10^2,10^3$); and the negative-moment bound used in Proposition 8.2. The
partial sums $\sum_{6\le t\le T}n_3(t)(1+t/6)^{-\beta}$ for $T=10^3,10^4,10^5,10^6$ are $4495.6,5039.2,5212.6,5267.6$ ($\beta=3.5$),
$10078.3,13488.0,15655.6,17024.3$ ($\beta=3.2$, converging slowly, tail $\asymp T^{-0.2}$) and $18542.2,30393.1,42321.1,54256.8$ ($\beta=3=m$:
increments $\approx11937\approx24\cdot6^3\log10$ per decade, i.e. logarithmic divergence), as Lemma 5.1 predicts. These are evidence only; every
statement is proved above.

**Remarks.**
- The whole proof of Theorem A uses (W2$_m$) once (Lemma 5.1), and Lemma 5.1 only needs $\sup_r|K_{G_r}(y)|\le\varphi(|y|)$ with $\varphi$
  decreasing and $\int_{\mathbb R^m}\varphi(|y|)\,dy<\infty$ (the row sum is then finite by comparison with the integral). We state the kernel
  form because it is the sheet's.
- Proposition D and Theorem A together say: among kernels with power decay $|q|\le A(1+|x|)^{-\beta}$, speed $R^m$ holds for all of them iff
  $\beta>m$. The correct lower-tail speed for $\beta\in(m/2,m]$ is open (Proposition D gives at most $R^{2\beta-m}\log R$).
- Upper tail in $\mathbb R^m$: not addressed.
