**STATUS: PROVED** — Theorem A: for $F=q*W$ on $\mathbb R^d$, $d\ge2$, with $q\in C^3$, $q\not\equiv0$ and $|\partial^\alpha q(x)|\le A(1+|x|)^{-\beta}$ ($|\alpha|\le3$) for some $\beta>d$, and **no condition on $\int q$** ($\int q=0$ allowed), $\operatorname{Var}N_\star(\Lambda_R,\ell)\ge cR^d$ for all $R\ge R_0$, at every level $\ell$, for both the level-set and the excursion-set component counts. The threshold is $\beta_0=d$ (integrability of $q$), and only first moments (Kac–Rice) are used. Corollary B: with [BMM25, Theorem 3] (decay for $|\alpha|\le4$, so that $F\in C^3$), $\sigma^2>0$, so BMM25's Question 1 has a positive answer for this whole class. Inputs cited without proof are all published: BMM25 Lemmas 2 and 12 (stratified Morse lemmas, used in Lemma 5.4), the Kac–Rice formula, the Gaussian support theorem, and BMM25 Theorem 3 (for Corollary B only). Constants are ineffective: $c$ contains $P(\xi\in[t_1,t_1+1])$ with $t_1\asymp ML^{d/2}$. This is the constructor's claim; independent audit pending.

Version 2 (Mon Dec 21, 2026, 05:19 PT): applies F1 and R1–R7 of `audit_hostile_A.md` and nothing else (version 1: md5 851696daf78b007649309c815c1cd8fc, 634 lines).

**Overview.** Let $F=q*W$ on $\mathbb R^d$, $d\ge2$, where $W$ is white noise, $q\in C^3$, $q\not\equiv0$, and
$|\partial^\alpha q(x)|\le A(1+|x|)^{-\beta}$ for $|\alpha|\le3$, for **some $\beta>d$** (so $\beta_0=d$). There is **no condition on $\int q$**; in particular
$\int q=0$ is allowed. We prove (Theorem A) that for every level $\ell\in\mathbb R$ and for both the level-set count and the excursion-set count,
$\operatorname{Var}N_\star(\Lambda_R,\ell)\ge cR^d$ for all $R\ge R_0$, where $N_\star(\Lambda_R,\ell)$ counts the components of $\{F=\ell\}$ (resp. $\{F\ge\ell\}$) contained in
the open cube $(-R,R)^d$. With [BMM25, Theorem 3] this gives $\sigma^2>0$ (Corollary B; needs the decay for $|\alpha|\le4$ so that $F\in C^3$), i.e. a positive answer to
Question 1 of BMM25 for this whole class of white-noise fields. The scheme is BMM24's (Hoeffding projection onto independent local pieces of
the white noise, plus a large local "bump" that destroys the components inside a box), in the form of the rank-1 Kostlan file. The two new ingredients
are: (1) the level shift (which needs $\hat q(0)=\int q\ne0$) is replaced by an **oscillating plane-wave bump** $\varphi_j\propto\mathbf 1_{Q_j}\cos(\omega\cdot y)$
with $\hat q(\omega)\ne0$; inside $Q_j$ it produces $M\cos(\omega\cdot x+\theta)$ up to a relative error that is uniformly small outside a boundary layer of
fixed width; (2) the critical-point count, which fails for a plane wave (it has $\asymp L^d$ critical points regardless of $M$), is replaced by a
**tangency count**: every compact level/excursion component has a point where the normal is parallel to a fixed $v\perp\omega$; for the bumped field
this point is atypical, so its Kac–Rice density is $\lesssim M^de^{-cM^2}$. The far field costs $o(L^d)$ for every $\beta>d$, and the gain (components
of $F$ inside the box) is supplied by the Gaussian support theorem, without NS16. Everything uses first moments (Kac–Rice) only.

Curated by Paata Ivanisvili.

---

## Status log (Pacific time, from `TZ=America/Los_Angeles date`)

- 03:34 start. Read ROLES.md, SEVENTH_PASS_CANDIDATES.md §3, the rank-1 file `targets/kostlan-variance-lower/constructor_A.md`
  (version read: md5 9687cdbf863a8bdb32bb76748b78cacd, 737 lines; it was later updated by its owner to md5 e4199606101f4d6bf190cbd00ff74e1d,
  747 lines, and the sections cited here, §§6, 7, 10.2, 10.4, are still present), BMM24 positivity proof, BMM25 (Question 1, Theorem 3, Remark on $\int K>0$, Section 5
  topological lemmas), HLR24, McAuley 2026.
- 03:50 NS16 Theorem 1 hypotheses checked. Novelty search (arXiv API by keyword and by author; web search): no 2025–2026 result proving
  $\sigma^2>0$ for component counts without $\int q\ne0$. Found and credited: McAuley–Muirhead 2025 (GFF on $\mathbb Z^d$), Prop. 5.1, the discrete prototype
  of the Hoeffding + big-bump scheme.
- 03:58 first save (skeleton).
- 04:07 second save: complete write-up (Sections 1–16); self-check and numerics pending.
- 04:18 self-check of every proof done. Fixes: $\Lambda_0$ now bounds directional second derivatives (needed for rotated bases in Lemma 7.1); Lemma 7.1
  takes $\mu\in C^3$ (so Lemma 6.2 applies) and a Borel subset $S$; constant $C_\omega$ in term (I) enlarged; the support of $k_*$ in term (IV) stated exactly
  ($\operatorname{dist}(x,Q)>w'$); $\mathbb EN(R)<\infty$ justified. Numerics done (§13, `code_A/`): volume-order variance and the bump's drop confirmed for
  $q=\Delta e^{-|x|^2/2}$ ($\int q=0$). BMM25 Theorem 3 / Assumption 1 and the HLR24 title re-checked against the sources.
- 04:20 STATUS set to PROVED (constructor's claim).
- 04:21 final save. Re-read BMM25 Lemmas 1, 2, 12 (statements and proofs) in the source: the paraphrases are faithful. Their Lemma 2 proof at boundary
  points needs $\nabla g(x)\ne0$, which is why we assume strong non-degeneracy at vertices (note added under Lemma 2). Measurability remark in §3 sharpened.

---

## 1. Results

**Setting.** $d\ge2$. $W$ is white noise on $\mathbb R^d$, i.e. an isonormal Gaussian process on $L^2(\mathbb R^d)$. $q:\mathbb R^d\to\mathbb R$ is $C^3$, $q\not\equiv0$, and
$$(\mathrm H_\beta)\qquad |\partial^\alpha q(x)|\le A(1+|x|)^{-\beta}\qquad(x\in\mathbb R^d,\ |\alpha|\le3)$$
for some $A<\infty$ and $\beta>d$. Put $F(x):=W(q(x-\cdot))$ ("$F=q*W$"). $F$ is centred and stationary with covariance
$K(x)=\int q(x+z)q(z)\,dz$. Fix a level $\ell\in\mathbb R$ and $\star\in\{\mathrm{LS},\mathrm{ES}\}$, and set $X_\star(u):=\{u=\ell\}$ (LS) or $\{u\ge\ell\}$ (ES).
For a bounded open $O$, $N_\star(O;u)$ is the number of connected components of $X_\star(u)$ contained in $O$. For a closed box $B$,
$N_\star(B;u):=N_\star(B^\circ;u)$, which is the number of components that meet $B$ but not $\partial B$ (the convention of BMM24/BMM25). Let
$\Lambda_R:=[-R,R]^d$ and $N(R):=N_\star(\Lambda_R;F)$.

**Theorem A (volume-order variance, no sign condition).** Assume $d\ge2$, $q\in C^3$, $q\not\equiv0$, and $(\mathrm H_\beta)$ with $\beta>d$. Then for every
$\ell\in\mathbb R$ and $\star\in\{\mathrm{LS},\mathrm{ES}\}$ there are $c>0$ and $R_0<\infty$ (depending on $d,q,\ell,\star$) such that
$$\operatorname{Var}N_\star(\Lambda_R;F)\ \ge\ c\,R^d\qquad\text{for all }R\ge R_0 .$$

**Corollary B ($\sigma^2>0$).** If in addition $q\in C^4$ and $(\mathrm H_\beta)$ holds for $|\alpha|\le4$ (any $\beta>d$), then $F$ satisfies Assumption 1 of
[BMM25] and $K\in L^1$, and the constant $\sigma^2=\sigma^2_\star(\ell)$ of [BMM25, Theorem 3] is strictly positive for every $\ell$ and $\star$.

So Question 1 of [BMM25] ("is $\sigma^2>0$ in general?") has a positive answer for all white-noise fields $q*W$ with $q\in C^4$, $q\not\equiv0$, and
$\max_{|\alpha|\le4}|\partial^\alpha q(x)|\le A(1+|x|)^{-\beta}$, $\beta>d$, whatever the sign of $\int q$. Examples with $\int q=0$, outside all previous
positivity results: $q=\Delta(e^{-|x|^2/2})$ (spectral density $\propto|\lambda|^4e^{-|\lambda|^2}$, vanishing at $0$), $q=\partial_1(e^{-|x|^2/2})$, or any
Schwartz $q\not\equiv0$ with $\hat q(0)=0$.

**Remarks.** (1) *Threshold.* $\beta>d$ is exactly integrability of $q$; it is used to have $\hat q$ continuous (to choose $\omega$) and to make the
bump's tail cost $o(L^d)$ (Lemma 9.1(c)). BMM24 prove $\sigma>0$ for $\beta>9d$ when $\int q>0$; their argument gives positivity of the expression
(e:sigma) for $\beta>5d/2$, and their closing remark suggests volume-order variance for all $\beta>d$. Theorem A proves the variance lower bound for all
$\beta>d$ and any $\int q$. Corollary B gives $\sigma^2>0$ in BMM25's sense under $C^4$ decay.
(2) Only first moments enter (Kac–Rice upper bounds); no higher moment bounds for critical points are used.
(3) The lower bound holds for every $R\ge R_0$, not only asymptotically.
(4) $(F(0),\nabla F(0))$ is automatically non-degenerate (Lemma 4.1(c)), so no extra hypothesis is needed.
(5) Not claimed: long-range fields ($K\notin L^1$, e.g. the random plane wave), the order of the variance when $\beta\le d$, and domains other than
boxes; for balls see §12.

---

## 2. Claims ledger

| Label | Statement (short) | Tag | Depends on |
|---|---|---|---|
| Thm A | $\operatorname{Var}N_\star(\Lambda_R;F)\ge cR^d$, $R\ge R_0$, all $\ell,\star$, $\beta>d$, no sign condition | [proved] | 4.1–4.4, 5.1–5.5, 6.1–6.3, 7.1–7.2, 8.1, 9.1–9.2 |
| Cor B | $\sigma^2_\star(\ell)>0$ in [BMM25, Thm 3] under $(\mathrm H_\beta)$ for $\lvert\alpha\rvert\le4$ | [proved, conditional on BMM25 Thm 3 as published] | Thm A, [BMM25, Thm 3] |
| L4.1 | regularity ($C^{2,\gamma}$ paths), non-degeneracy of $(F,\nabla F)$ | [proved — standard] | Kolmogorov–Chentsov |
| L4.2 | decomposition $F=F^{(j)}+\xi_j\psi_j$, independence, uniform non-degeneracy | [proved] | — |
| L4.3 | first-order Hoeffding bound | [proved] | — |
| L4.4 | one-dimensional variance bound | [proved] | — |
| L5.1 | tangency lemma (compact components contain a $v$-tangency point) | [proved] | — |
| L5.2 | components meeting a box $\le$ tangencies on all faces (+1 per edge) | [proved] | L5.1 |
| L5.3 | locality and superadditivity of $N_\star$ | [proved] | — |
| L5.4 | multi-point jump lemma along a line in a stratified box | [proved, conditional on [BMM25, Lemmas 2 and 12]] | BMM25 L2, L12 |
| P5.5 | accounting inequality (box version) | [proved] | L5.3, L5.4, [BMM25, L12] |
| L6.1 | Bulinskaya (no zeros in excess codimension) | [proved — standard] | — |
| L6.2 | no degenerate zeros for $C^{1,\gamma}$ fields | [proved] | — |
| C6.3 | the hypotheses of P5.5 hold a.s. | [proved] | L6.1, L6.2 |
| L7.1 | Kac–Rice bound for tangency points | [proved] | [AW09, Thm 6.2], L6.2 |
| L7.2 | Kac–Rice bound for path events on faces | [proved] | [AW09, Thm 6.2], L6.2 |
| L8.1 | gain: $\mathbb EN_\star(Q^\circ;F)\ge c_*L^d$ | [proved] | Gaussian support theorem [Bog98, Thm 3.6.1] |
| L9.1 | plane-wave approximation and tail bounds | [proved] | — |
| P9.2 | key estimate $\Psi_j(t)\le\mathbb EN(R)-1$ on $[t_1,t_1+1]$ | [proved] | all of §§4–9 |
| §12 | same result for balls $B(R)$ | [conditional on ball versions of BMM25 L2, L12] | — |
| §13 | Monte Carlo illustration ($d=2$, $\int q=0$) | [numerical] | — |

---

## 3. Notation and standing facts

- $|\cdot|$ is the Euclidean norm, $\|\cdot\|$ the operator norm. For $f\in C^2$: $|f|_2(x):=|f(x)|+|\nabla f(x)|+\|\nabla^2f(x)\|\le C_d\max_{|\alpha|\le2}|\partial^\alpha f(x)|$,
  with $C_d:=1+2d$.
- $\tau(r):=\int_{|z|\ge r}(1+|z|)^{-\beta}dz$ for $r\ge0$. It is non-increasing, $\tau(0)<\infty$ (as $\beta>d$), and
  $\tau(r)\le\frac{|S^{d-1}|}{\beta-d}r^{d-\beta}$ for $r>0$.
- $\hat q(\omega):=\int q(z)e^{-i\omega\cdot z}dz$.
- **Boxes and strata** (as in [BMM25, §2.1]). A closed box $B=\prod[a_i,b_i]$ is stratified by its open faces of dimensions $0,\dots,d$ (its *strata*;
  $B^\circ$ is the $d$-dimensional stratum, the vertices are the $0$-dimensional ones). $T_f$ is the tangent space of the stratum $f$, $\nabla_fu$ the gradient of
  $u|_f$ (orthogonal projection of $\nabla u$ to $T_f$), $\nabla_f^2u$ the Hessian of $u|_f$. A point $x\in f$ is a *stratified critical point* of $u$ if
  $\nabla_fu(x)=0$; every vertex is one by convention; its *level* is $u(x)$. Following [BMM25], a stratified critical point $x\in f$ ($\dim f\ge1$) of
  $u\in C^2$ is *non-degenerate* if $\det\nabla_f^2u(x)\ne0$ and $P_{T_{f'}}\nabla u(x)\ne0$ for every stratum $f'\ne f$ with $x\in\overline{f'}$. A vertex is
  non-degenerate by BMM25's convention; we call a stratified critical point *strongly non-degenerate* if it is non-degenerate and, when it is a vertex,
  also $P_{T_{f'}}\nabla u(x)\ne0$ for every stratum $f'$ with $x\in\overline{f'}$, $f'\ne\{x\}$. A function $u$ is *$\ell$-regular on $B$* if it has no stratified
  critical point at level $\ell$ in $B$.
- $\#\mathrm{meet}_\star(u;B)$ is the number of components of $X_\star(u)$ that meet $B$, and $b_0(S)$ the number of connected components of a set $S$.
- For an open stratum $f$ of dimension $k\ge1$ and a unit $v\in T_f$:
  $\mathrm{Tan}_v(u;f):=\{x\in f:\ u(x)=\ell,\ \nabla_fu(x)\in\mathbb Rv\}$. For $k=1$ this is $f\cap\{u=\ell\}$.
- *Measurability.* Fix a bounded open $U_R\supset\Lambda_R$ and let $\mathrm{Reg}$ be the set of $u\in C^2(\overline{U_R})$ that are $\ell$-regular on
  $\Lambda_R$, with the norm $\|u\|_{C^1}:=\sup_{U_R}|u|+\sup_{U_R}|\nabla u|$. $\mathrm{Reg}$ is open (lower semicontinuity of
  $\Theta_u(x):=|\nabla_{F_x}u(x)|+|u(x)-\ell|$, see the proof of Lemma 5.4), and $N_\star(\Lambda_R;\cdot)$ is locally constant on $\mathrm{Reg}$: if
  $\Theta_u\ge\varepsilon$ on $\Lambda_R$ and $\|u'-u\|_{C^1}<\varepsilon/2$, then $u+\theta(u'-u)$ is $\ell$-regular on $\Lambda_R$ for every $\theta\in[0,1]$, and
  [BMM25, Lemma 12] gives $N_\star(\Lambda_R;u')=N_\star(\Lambda_R;u)$. (This is [BMM25, Lemma 1]; BMM25 state it for $C^1$ functions but prove it
  through their Lemma 12, which needs $C^2$; all fields here are $C^2$.) Hence $N_\star(\Lambda_R;\cdot)$ is Borel on $\mathrm{Reg}$, and likewise
  $N_\star(B;\cdot)$ on the set of $u\in C^2(\overline{U_R})$ that are $\ell$-regular on a closed box $B\subset\Lambda_R$. Every random field to which we apply $N_\star$ lies in $\mathrm{Reg}$ a.s. (Corollary 6.3), so all counts below are
  random variables (up to null sets). Also, $(t,\omega)\mapsto N_\star(\Lambda_R;F^{(j)}(\omega)+t\psi_j)$ is jointly measurable on the measurable set
  $\{(t,\omega):F^{(j)}(\omega)+t\psi_j\in\mathrm{Reg}\}$, whose $t$-sections have full probability. This suffices for Fubini and for $\Psi_j(t)$ below.

**Two Gaussian facts** (elementary; also in the rank-1 file, §7). (R) If $(X,Y)$ is jointly Gaussian, $X\in\mathbb R$, $Y\in\mathbb R^k$ and
$\Sigma:=\operatorname{Cov}Y\ge\lambda I$, then given $Y=y$, $X$ is Gaussian with variance $\le\operatorname{Var}X$ and mean
$\mathbb EX+\operatorname{Cov}(X,Y)\Sigma^{-1}(y-\mathbb EY)$. Moreover $|\operatorname{Cov}(X,Y)\Sigma^{-1}z|=|\mathbb E[(X-\mathbb EX)\langle\Sigma^{-1}z,Y-\mathbb EY\rangle]|
\le\sqrt{\operatorname{Var}X}\,|\Sigma^{-1/2}z|\le\sqrt{\operatorname{Var}X/\lambda}\,|z|$. (D) A Gaussian vector $Z\in\mathbb R^k$ with
$\lambda I\le\operatorname{Cov}Z\le\Lambda I$ has density $\le(2\pi\lambda)^{-k/2}\exp(-|z-\mathbb EZ|^2/(2\Lambda))$ at $z$.

**Kac–Rice formula** [AW09, Theorem 6.2]. *Let $U\subset\mathbb R^n$ be open and $Z:U\to\mathbb R^n$ a Gaussian field (mean allowed) with $C^1$ paths, such that
$\operatorname{Cov}Z(x)$ is non-degenerate for every $x\in U$ and $P(\exists x\in U: Z(x)=0,\ \det DZ(x)=0)=0$. Then for every Borel $A\subset U$,
$\mathbb E\#\{x\in A:Z(x)=0\}=\int_A\mathbb E[|\det DZ(x)|\mid Z(x)=0]\,p_{Z(x)}(0)\,dx$.* It is applied on open faces after an affine isometry
onto $\mathbb R^k$.

---

## 4. Probabilistic preliminaries

**Lemma 4.1 (regularity and non-degeneracy).** Assume $(\mathrm H_\beta)$ with $\beta>d$, $q\not\equiv0$.
(a) $\partial^\alpha q\in L^1\cap L^2$ for $|\alpha|\le3$; $\hat q$ is continuous and $\hat q\not\equiv0$.
(b) $F$ has a version with $C^2$ paths such that, a.s. for all $x$, $\partial^\alpha F(x)=W(\partial^\alpha q(x-\cdot))$ for $|\alpha|\le2$, and each
$\partial^\alpha F$ ($|\alpha|\le2$) is locally $\gamma$-Hölder for every $\gamma<1$.
(c) $\operatorname{Cov}(F(0),\nabla F(0))\ge\lambda_0I_{d+1}$ for some $\lambda_0>0$. With
$\Lambda_0:=\|q\|_2^2+\sum_i\|\partial_iq\|_2^2+\sum_{i,j}\|\partial_i\partial_jq\|_2^2$: $\operatorname{Cov}(F(x),\nabla F(x))\le\Lambda_0I$ and $\operatorname{Var}\partial_a\partial_bF(x)\le\Lambda_0$ for all
unit vectors $a,b$ (directional derivatives).

*Proof.* (a) Immediate from $(\mathrm H_\beta)$; $\hat q$ is continuous by dominated convergence and not identically $0$ by Fourier uniqueness.
(b) For $|\alpha|\le2$ the map $x\mapsto\partial^\alpha q(x-\cdot)\in L^2$ is Lipschitz: writing
$\partial^\alpha q(x-\cdot)-\partial^\alpha q(y-\cdot)=\int_0^1\nabla\partial^\alpha q(y+\theta(x-y)-\cdot)\cdot(x-y)\,d\theta$ and using Minkowski's integral inequality,
its $L^2$ norm is $\le|x-y|\,\sum_i\|\partial_i\partial^\alpha q\|_2$. Hence $G_\alpha(x):=W(\partial^\alpha q(x-\cdot))$ is Gaussian with
$\mathbb E|G_\alpha(x)-G_\alpha(y)|^{2p}\le C_p|x-y|^{2p}$, and by Kolmogorov–Chentsov it has a version that is locally $\gamma$-Hölder for every $\gamma<1$.
For fixed $x,i,h$ the $L^2$-identity $\partial^\alpha q(x+he_i-\cdot)-\partial^\alpha q(x-\cdot)=\int_0^h\partial_i\partial^\alpha q(x+\theta e_i-\cdot)\,d\theta$ (Bochner integral)
and the linearity and continuity of $W$ give $G_\alpha(x+he_i)-G_\alpha(x)=\int_0^hG_{\alpha+e_i}(x+\theta e_i)\,d\theta$ a.s. Both sides are continuous in $(x,h)$, so the identity
holds for all $(x,h)$ simultaneously a.s. Hence $G_\alpha\in C^1$ with $\partial_iG_\alpha=G_{\alpha+e_i}$ for $|\alpha|\le1$, and $F=G_0\in C^2$. (Standard; cf.
[NS16, Appendix A], [AT07, §1.4].)
(c) $\mathbb EF(0)\partial_aF(0)=\langle q,\partial_aq\rangle=\frac12\int\partial_a(q^2)=0$, $\operatorname{Var}F(0)=\|q\|_2^2>0$, and by Plancherel
$\operatorname{Cov}(\partial_aF(0),\partial_bF(0))=\langle\partial_aq,\partial_bq\rangle=(2\pi)^{-d}\int\omega_a\omega_b|\hat q(\omega)|^2d\omega$. This is positive definite because $|\hat q|^2>0$ on a
non-empty open set, which no hyperplane contains. Upper bounds: $\operatorname{Cov}(F,\nabla F)(x)$ is block diagonal with blocks $\|q\|_2^2$ and $(\langle\partial_aq,\partial_bq\rangle)_{a,b}$,
whose largest eigenvalue is at most its trace $\sum_i\|\partial_iq\|_2^2$; and $\operatorname{Var}\partial_a\partial_bF(x)=(2\pi)^{-d}\int(\omega\cdot a)^2(\omega\cdot b)^2|\hat q(\omega)|^2d\omega\le(2\pi)^{-d}\int|\omega|^4|\hat q|^2=\sum_{i,j}\|\partial_i\partial_jq\|_2^2$. $\square$ [proved — standard]

**Pieces.** For $L>0$ and $j\in\mathbb Z^d$ let $c_j:=Lj$, $Q_j:=c_j+[-L/2,L/2]^d$, and $J_R:=\{j: Q_j\subset\Lambda_{R/2}\}$. For $R\ge4L$,
$\#J_R\ge(R/(2L))^d$. Fix $\omega\in\mathbb R^d$ with $\hat q(\omega)\ne0$ (possible by Lemma 4.1(a); $\omega=0$ is allowed iff $\int q\ne0$), write
$\hat q(\omega)=|\hat q(\omega)|e^{i\theta_0}$, and set
$$\varphi_j(y):=a_L\mathbf 1_{Q_j}(y)\cos(\omega\cdot(y-c_j)),\qquad a_L:=\Big(\int_{[-L/2,L/2]^d}\cos^2(\omega\cdot y)\,dy\Big)^{-1/2},$$
$\xi_j:=W(\varphi_j)$, $\psi_j:=q*\varphi_j$ (so $\psi_j(x)=\langle q(x-\cdot),\varphi_j\rangle$), and $F^{(j)}:=F-\xi_j\psi_j$. The $\varphi_j$ are orthonormal (disjoint supports).

**Lemma 4.2 (decomposition).** (a) $(\xi_j)_{j\in J_R}$ are i.i.d. $N(0,1)$. (b) $\psi_j\in C^3$ with $\partial^\alpha\psi_j=(\partial^\alpha q)*\varphi_j$, and
$|\partial^\alpha\psi_j|\le a_L\|\partial^\alpha q\|_1$ for $|\alpha|\le3$. (c) $F^{(j)}$ is a Gaussian field with $C^{2}$ (indeed locally $C^{2,\gamma}$) paths, independent of
$\xi_j$, with covariance $K(x-y)-\psi_j(x)\psi_j(y)$. (d) If $a_L^2(\|q\|_1+\|\nabla q\|_1)^2\le\lambda_0/2$, then for all $x$:
$\frac{\lambda_0}2I\le\operatorname{Cov}(F^{(j)}(x),\nabla F^{(j)}(x))\le\Lambda_0I$ and $\operatorname{Var}\partial_a\partial_bF^{(j)}(x)\le\Lambda_0$ for all unit vectors $a,b$.

*Proof.* (a) $W$ is an isometry. (b) Differentiation under the integral sign (dominated by $A(1+|\cdot|)^{-\beta}*|\varphi_j|$), and
$|\varphi_j|\le a_L$. (c) $F^{(j)}(x)=W\big(q(x-\cdot)-\psi_j(x)\varphi_j\big)$ and $\langle q(x-\cdot)-\psi_j(x)\varphi_j,\varphi_j\rangle=0$, so the jointly Gaussian
family $(F^{(j)}(x))_x\cup\{\xi_j\}$ has $\xi_j$ uncorrelated with, hence independent of, every finite-dimensional marginal of $F^{(j)}$. The paths are those of
$F$ minus the smooth function $\xi_j\psi_j$. The covariance is $\langle q(x-\cdot)-\psi_j(x)\varphi_j,\,q(y-\cdot)-\psi_j(y)\varphi_j\rangle=K(x-y)-\psi_j(x)\psi_j(y)$.
(d) $\operatorname{Cov}(F^{(j)},\nabla F^{(j)})(x)=\operatorname{Cov}(F,\nabla F)(x)-VV^T$ with $V=(\psi_j,\nabla\psi_j)(x)$ and $|V|^2\le\lambda_0/2$ by (b). Subtracting a positive
semi-definite matrix only lowers the upper bounds. $\square$ [proved]

**Lemma 4.3 (first-order Hoeffding bound).** Let $Y,\xi_1,\dots,\xi_n$ be independent random elements and $\Phi=\Phi(Y,\xi_1,\dots,\xi_n)\ge0$ with
$\mathbb E\Phi<\infty$. Then $\operatorname{Var}\Phi\ge\sum_{j=1}^n\operatorname{Var}\mathbb E[\Phi\mid\xi_j]$ (the left side may be $+\infty$).

*Proof.* If $\mathbb E\Phi^2=\infty$ there is nothing to prove. Otherwise the closed subspaces $H_j:=\{h(\xi_j)\in L^2:\mathbb Eh(\xi_j)=0\}$ are pairwise orthogonal
(independence), and the orthogonal projection of $\Phi-\mathbb E\Phi$ onto $H_j$ is $\mathbb E[\Phi\mid\xi_j]-\mathbb E\Phi$. Bessel's inequality gives the claim. $\square$ [proved]

**Lemma 4.4.** Let $\xi\sim N(0,1)$, $\Psi\ge0$ measurable with $\mathbb E\Psi(\xi)<\infty$, and $\Psi(t)\le\mathbb E\Psi(\xi)-1$ for all $t\in[t_1,t_1+1]$. Then
$\operatorname{Var}\Psi(\xi)\ge p(t_1):=P(t_1\le\xi\le t_1+1)>0$.

*Proof.* $\operatorname{Var}\Psi(\xi)\ge\mathbb E[(\Psi(\xi)-\mathbb E\Psi(\xi))^2;\ \xi\in[t_1,t_1+1]]\ge p(t_1)$. $\square$ [proved]

---

## 5. Deterministic topology

**Lemma 5.1 (tangency lemma).** Let $V$ be a $k$-dimensional affine space ($k\ge1$), $O\subset V$ open, $u\in C^1(O)$ with $\ell$ a regular value of $u$
(i.e. $\nabla u\ne0$ on $O\cap\{u=\ell\}$), and $v\in T_V$ a unit vector. Let $C\subset O$ be compact and connected, and a connected component of
$\{x\in O:u(x)=\ell\}$ (resp. of $\{x\in O:u(x)\ge\ell\}$). Then every $p\in C$ with $v\cdot p=\max_C v\cdot x$ satisfies $u(p)=\ell$ and $\nabla u(p)\in\mathbb Rv$.
In particular $C\cap\mathrm{Tan}_v(u;O)\ne\emptyset$.

*Proof.* The maximum exists as $C$ is compact. *ES, $u(p)>\ell$ is impossible:* a ball $B(p,r)\subset O\cap\{u>\ell\}$ is connected and contains $p$, so it lies in
$C$, but $p+\frac r2v\in C$ has a larger value of $v\cdot x$. So $u(p)=\ell$ in both cases, and $\nabla u(p)\ne0$. By the implicit function theorem there is a
neighbourhood $N$ of $p$ in $O$ and $C^1$ coordinates on $N$ in which $u-\ell$ is a coordinate function and $N$ is a ball. Then $N\cap\{u=\ell\}$ (a disc) and
$N\cap\{u\ge\ell\}$ (a half-ball) are connected and contain $p$, so they lie in $C$ in the respective cases. In both cases the $C^1$ hypersurface
$S:=N\cap\{u=\ell\}$ lies in $C$, so $x\mapsto v\cdot x$ restricted to $S$ has a local maximum at $p$. By Lagrange's rule $v\perp T_pS=\nabla u(p)^\perp$, i.e.
$v\in\mathbb R\nabla u(p)$. (For $k=1$, $S=\{p\}$ and the statement is trivial.) $\square$ [proved]

**Lemma 5.2 (components meeting a box).** Let $B\subset\mathbb R^d$ be a closed box, $u\in C^1$ on a neighbourhood of $B$, $\ell$-regular on $B$, and for each
stratum $f$ with $\dim f\ge2$ fix a unit $v_f\in T_f$. Put $X:=X_\star(u)$ and, for a closed face $\bar f$, $\beta(\bar f):=b_0(X\cap\bar f)$. Then:
(a) $\#\mathrm{meet}_\star(u;B)\le\beta(B)$;
(b) for $\dim f\ge2$: $\beta(\bar f)\le\#\mathrm{Tan}_{v_f}(u;f)+\sum_{\bar f'\text{ facet of }\bar f}\beta(\bar f')$; for an edge $e$: $\beta(\bar e)\le\#(e\cap\{u=\ell\})+1$;
(c) consequently
$$\#\mathrm{meet}_\star(u;B)\le\#\mathrm{Tan}_{v}(u;B^\circ)+\sum_{f\subset\partial B,\ \dim f\ge2}(d-\dim f)!\,\#\mathrm{Tan}_{v_f}(u;f)+\sum_{e\text{ edge}}(d-1)!\,\big(\#(e\cap\{u=\ell\})+1\big).$$

*Proof.* (a) A component $Y$ of $X$ meeting $B$ contains a component of $X\cap B$ (the one through a point of $Y\cap B$, which is connected and inside $X$, hence
inside $Y$); distinct $Y$ are disjoint, so this is injective. (b) Let $Z$ be a component of $X\cap\bar f$. If $Z\subset f$, then $Z$ is a compact component of $X\cap f$:
the component of $X\cap f$ containing $Z$ is connected and lies in $X\cap\bar f$, hence equals $Z$. Since $u|_f$ has $\ell$ as a regular value
($\ell$-regularity), Lemma 5.1 with $O=f$ gives a point of $\mathrm{Tan}_{v_f}(u;f)$ in $Z$; distinct $Z$ are disjoint. If $Z$ meets $\partial\bar f=\bigcup\bar f'$, it
contains a component of $X\cap\bar f'$ for some facet; again injective. For an edge $\bar e=[a,b]$: $u(a),u(b)\ne\ell$ and the zeros of $u|_e-\ell$ are simple, hence finite.
In the LS case $X\cap\bar e$ is this finite set; in the ES case it is a union of at most $\#(e\cap\{u=\ell\})/2+1$ closed intervals. (c) Unwind (b) starting from
$\bar f=B$. A face $f$ of dimension $k$ is reached along exactly $(d-k)!$ chains of successive facets (orders in which the $d-k$ frozen coordinates are
frozen), and the first step contributes $\#\mathrm{Tan}_v(u;B^\circ)$ with coefficient $1$. $\square$ [proved]

**Lemma 5.3 (locality and superadditivity).** (a) If $O_1,O_2\subset O$ are open and disjoint, then $N_\star(O;u)\ge N_\star(O_1;u)+N_\star(O_2;u)$.
(b) If $O$ is bounded and open and $u=u'$ on $\bar O$ (both continuous), then $N_\star(O;u)=N_\star(O;u')$.
(c) Let $\Lambda$ be a closed box, $B\subset\Lambda^\circ$ a closed box and $u=u'$ on $\Lambda\setminus B^\circ$. Then
$N_\star(\Lambda;u')-N_\star(\Lambda;u)\le\#\mathrm{meet}_\star(u';B)-N_\star(B^\circ;u)$.

*Proof.* (a) Components contained in $O_1$ or in $O_2$ are distinct components contained in $O$.
(b) We show that the components of $X:=X_\star(u)$ contained in $O$ are exactly the components of $Y:=X\cap\bar O$ contained in $O$. Since $Y$ depends only on
$u|_{\bar O}$, this proves (b). If $C$ is a component of $X$ with $C\subset O$, the component $D$ of $Y$ containing $C$ is connected in $X$, so $D\subset C$, and $D=C$.
Conversely let $D$ be a component of $Y$ with $D\subset O$, and let $C\supset D$ be the component of $X$ containing it. $Y$ is compact Hausdorff, so $D$ is the
intersection of the clopen subsets of $Y$ containing it (components equal quasi-components). These clopen sets are closed under finite intersections and
their intersection $D$ misses the compact set $X\cap\partial O$, so some clopen $V\subset Y$ with $D\subset V$ misses $X\cap\partial O$, i.e. $V\subset X\cap O$. $V$ is closed
in $X$ (closed in $Y$, and $Y$ is closed). $V$ is open in $X$: $V=Y\cap G$ with $G$ open, and since $V\subset O$, $V=X\cap(G\cap O)$. Hence the connected set $C$
lies in $V\subset O$, and then $C\subset Y$ is connected and contains $D$, so $C=D$.
(c) Let $O:=\Lambda^\circ\setminus B$, open, with $\bar O=\Lambda\setminus B^\circ$. A component of $X_\star(u')$ contained in $\Lambda^\circ$ either meets $B$ or is contained in
$O$, so $N_\star(\Lambda;u')\le\#\mathrm{meet}_\star(u';B)+N_\star(O;u')$. By (b), $N_\star(O;u')=N_\star(O;u)$. By (a), $N_\star(\Lambda;u)\ge N_\star(O;u)+N_\star(B^\circ;u)$. $\square$ [proved]

We use two results of [BMM25, Section 5] (stated for $\star\in\{\mathrm{ES},\mathrm{LS}\}$, a stratified box $B$ and an open $U\supset B$):

- **[BMM25, Lemma 12]** (Morse continuity; proved there via Thom's first isotopy lemma). *If $g,h\in C^2(U)$ and $g+th$ has no stratified critical point in $B$
  at level $\ell$ for every $t\in[0,1]$, then $N_\star(B;g+th)$ is constant on $[0,1]$.*
- **[BMM25, Lemma 2]** (change near critical points). *If $g\in C^2(U)$ has a non-degenerate stratified critical point $x$ at level $\ell$, then there is a pair
  $(k,k')$ with $|k-k'|\le1$ such that for every sufficiently small open neighbourhood $W$ of $x$, every $h\in C^2_c(W)$ with $h(x)>0$ and every sufficiently small
  $\delta>0$: $N_\star(B;g-\delta h)=k$ and $N_\star(B;g+\delta h)=k'$.* (BMM25 declares every vertex non-degenerate. Their proof for $x\in\partial B$ picks a small box
  $B'\ni x$ on which $g$ has no level-$\ell$ stratified critical point, and this needs $\nabla g(x)\ne0$. At non-vertex boundary points their non-degeneracy gives
  this (take $F'=B^\circ$). At vertices it is exactly what our strong non-degeneracy adds, so we only use Lemma 2 under hypotheses its proof covers.)

**Lemma 5.4 (multi-point jump lemma).** Let $B$ be a closed box, $U\supset B$ open, $g,k\in C^2(U)$. Suppose the stratified critical points of $g$ at level $\ell$ in $B$
are finitely many points $x_1,\dots,x_r$, each strongly non-degenerate, with $k(x_i)\ne0$ for all $i$. Then there is $\kappa_0>0$ such that
$|N_\star(B;g+\kappa k)-N_\star(B;g-\kappa k)|\le r$ for all $0<\kappa<\kappa_0$.

*Proof.* *Lower semicontinuity.* For $u\in C^1(U)$ let $\Theta_u(x):=|\nabla_{F_x}u(x)|+|u(x)-\ell|$ ($F_x$ the stratum of $x$; $\nabla_{F_x}:=0$ at vertices). $\Theta_u$ is lower
semicontinuous on $B$: if $x_n\to x$ with $x_n$ in a stratum $f'$, then $x\in\overline{f'}$, $T_{F_x}\subset T_{f'}$, and
$|\nabla_{f'}u(x_n)|\to|P_{T_{f'}}\nabla u(x)|\ge|\nabla_{F_x}u(x)|$. Hence if $u$ has no level-$\ell$ stratified critical point on a compact $S\subset B$, then
$\Theta_u\ge\varepsilon>0$ on $S$, and every $u'$ with $\|u'-u\|_{C^1(U)}<\varepsilon/2$ has none on $S$ either.

*Set-up.* Choose disjoint open neighbourhoods $V_i\ni x_i$ on which $k$ has constant sign $\sigma_i$, and $\rho_i\in C^\infty_c(V_i)$, $0\le\rho_i\le1$, with $\rho_i=1$ on a
neighbourhood $N_i$ of $x_i$. Put $k_0:=(1-\sum_i\rho_i)k$, which vanishes on $\bigcup N_i$, and for $a=(a_0,\dots,a_r)\in\mathbb R^{r+1}$ let
$g_a:=g+a_0k_0+\sum_ia_i\rho_ik$. Then $g\pm\kappa k=g_{\pm\kappa(1,\dots,1)}$, and on $N_i$, $g_a=g+a_ik$.

*Claim 1. There is $a_*>0$ such that for $|a|_\infty<a_*$, the level-$\ell$ stratified critical points of $g_a$ in $B$ are exactly the $x_i$ with $a_i=0$.*
Let $f_i$ be the stratum of $x_i$ and $m:=\dim f_i$. Shrinking $N_i$, it meets only strata whose closure contains $x_i$. On such strata $f'\ne f_i$,
$|P_{T_{f'}}\nabla g|\ge c>0$ near $x_i$ (strong non-degeneracy), so $g+a_ik$ has no stratified critical point in $f'\cap N_i$ for small $|a_i|$. In $f_i\cap N_i$ (if $m\ge1$),
$\det\nabla^2_{f_i}g(x_i)\ne0$ and the implicit function theorem give, for small $|a_i|$, a unique critical point $y(a_i)$ of $(g+a_ik)|_{f_i}$ near $x_i$, $C^1$ in $a_i$, with $y(0)=x_i$.
Its value $c(a_i):=(g+a_ik)(y(a_i))$ satisfies $c'(a_i)=k(y(a_i))+\nabla_{f_i}(g+a_ik)(y(a_i))\cdot y'(a_i)=k(y(a_i))$, so $c(a_i)=\ell+a_ik(x_i)+o(a_i)\ne\ell$ for small $a_i\ne0$.
If $m=0$, the value at the vertex is $\ell+a_ik(x_i)$. Outside $\bigcup N_i$, $g$ has no level-$\ell$ stratified critical point on the compact set $B\setminus\bigcup N_i$, and
$\|g_a-g\|_{C^1}\le|a|_\infty C$, so the semicontinuity remark applies.

*Claim 2. On each set $A_\epsilon:=\{|a|_\infty<a_*,\ \operatorname{sign}a_i=\epsilon_i\ (1\le i\le r)\}$, $\epsilon\in\{\pm1\}^r$, $N_\star(B;g_a)$ is constant.* $A_\epsilon$ is convex, and for
$a,a'\in A_\epsilon$, $g_{a+\theta(a'-a)}=g_a+\theta(g_{a'}-g_a)$ has no level-$\ell$ stratified critical point for $\theta\in[0,1]$ (Claim 1). Apply [BMM25, Lemma 12].

*Claim 3. If $|a|_\infty<a_*$, $a_i=0$ and $a_j\ne0$ for $j\ne i$ ($j\ge1$), then $|N_\star(B;g_{a+\kappa'e_i})-N_\star(B;g_{a-\kappa'e_i})|\le1$ for small $\kappa'>0$.* By Claim 1, $x_i$
is the only level-$\ell$ stratified critical point of $g_a$, and $g_a=g$ on $N_i$, so it is strongly non-degenerate for $g_a$. Let $(k,k')$ be the pair of [BMM25, Lemma 2] for
$(g_a,x_i)$, and take $W\subset N_i$ small enough for that lemma and $\rho'\in C^\infty_c(W)$, $0\le\rho'\le1$, $\rho'=1$ near $x_i$. Then $h_W:=\rho'|k|\in C^2_c(W)$ and
$h_W(x_i)=|k(x_i)|>0$ ($|k|=\sigma_ik$ is $C^2$ on $V_i$). Consider $u_\theta:=g_a+\kappa'\sigma_i[(1-\theta)\rho_i+\theta\rho']|k|$, $\theta\in[0,1]$, so that
$u_0=g_{a+\kappa'e_i}$. Near $x_i$ (where $\rho_i=\rho'=1$), $u_\theta=g+\kappa'k$ is independent of $\theta$, and by the analysis of Claim 1 its only stratified critical point
near $x_i$ has value $\ell+\kappa'k(x_i)+o(\kappa')\ne\ell$. On the rest of $B$, $g_a$ has no level-$\ell$ stratified critical point, and $\|u_\theta-g_a\|_{C^1}=O(\kappa')$. So for small
$\kappa'$ no $u_\theta$ has one, and [BMM25, Lemma 12] gives $N_\star(B;g_{a+\kappa'e_i})=N_\star(B;g_a+\kappa'\sigma_ih_W)$. Likewise
$N_\star(B;g_{a-\kappa'e_i})=N_\star(B;g_a-\kappa'\sigma_ih_W)$. By Lemma 2 these two numbers are $k$ and $k'$ in some order.

*Conclusion.* Let $0<\kappa<a_*$. Go from $a^-:=-\kappa(1,\dots,1)$ to $a^+:=\kappa(1,\dots,1)$ by flipping $a_1,\dots,a_r$ one at a time from $-\kappa$ to $+\kappa$, and finally $a_0$.
Flipping $a_i$ moves between two sets $A_\epsilon$ that differ only in the sign of $a_i$. By Claim 2 the count equals its value at $b\mp\kappa'e_i$, where $b$ is the
current point with $a_i$ set to $0$. By Claim 3 these differ by at most $1$. Flipping $a_0$ stays inside one $A_\epsilon$. In total
$|N_\star(B;g+\kappa k)-N_\star(B;g-\kappa k)|\le r$. $\square$ [proved, conditional on BMM25 Lemmas 2 and 12]

**Proposition 5.5 (accounting inequality).** Let $\Lambda$ be a closed box, $B\subset\Lambda^\circ$ a closed box, and $\chi\in C^\infty(\mathbb R^d)$ with $0\le\chi\le1$ and $\chi=0$ off $B^\circ$.
Let $\phi,k\in C^2(\mathbb R^d)$, $s_0\ne t$, $I:=[s_0\wedge t,s_0\vee t]$, $h_s:=\phi+sk$, $k_*:=(1-\chi)k$, and
$$\gamma_s:=\phi+(t\chi+s(1-\chi))k=\gamma_{s_0}+(s-s_0)k_*,\qquad g:=\gamma_{s_0},\qquad\gamma_t=h_t,\qquad g=h_{s_0}\text{ on }\mathbb R^d\setminus B^\circ.$$
Assume (i) $g$ is $\ell$-regular on $B$; (ii) the event set $\mathcal E:=\{(s,x)\in I\times\Lambda: x\text{ is a stratified critical point of }\gamma_s\text{ (strata of }\Lambda)\text{ at level }\ell\}$
is finite and contained in $I^\circ\times\Lambda$, and each $(s,x)\in\mathcal E$ has $k_*(x)\ne0$ with $x$ strongly non-degenerate for $\gamma_s$. Then
$$N_\star(\Lambda;h_t)-N_\star(\Lambda;h_{s_0})\ \le\ \#\mathcal E+\#\mathrm{meet}_\star(g;B)-N_\star(B^\circ;h_{s_0}),$$
and $\#\mathrm{meet}_\star(g;B)$ is bounded by Lemma 5.2(c) applied to $u=g$.

*Proof.* (1) Let $s_1<\dots<s_m$ be the distinct times occurring in $\mathcal E$ (all in $I^\circ$). On each closed interval of $I$ containing no $s_i$, $\gamma_s=\gamma_{s'}+(s-s')k_*$ has
no level-$\ell$ stratified critical point in $\Lambda$, so $N_\star(\Lambda;\gamma_s)$ is constant there by [BMM25, Lemma 12]. At $s_i$, Lemma 5.4 applied to $\gamma_{s_i}$ and $k_*$ gives
$|N_\star(\Lambda;\gamma_{s_i+\kappa})-N_\star(\Lambda;\gamma_{s_i-\kappa})|\le\#\{x:(s_i,x)\in\mathcal E\}$ for small $\kappa$. Summing,
$|N_\star(\Lambda;h_t)-N_\star(\Lambda;g)|\le\#\mathcal E$. (2) Lemma 5.3(c) with $u=h_{s_0}$, $u'=g$. $\square$ [proved]

---

## 6. Genericity

**Lemma 6.1 (no zeros in excess codimension; Bulinskaya).** Let $U\subset\mathbb R^n$ be open, $K\subset U$ compact, and $Y:U\to\mathbb R^{n'}$, $n'>n$, a random field with
$C^1$ paths such that each $Y(x)$ has a density bounded by $D_0$ on $\{|y|\le1\}$, uniformly in $x\in U$. Then a.s. $Y$ has no zero in $K$.

*Proof.* (As in the rank-1 file, Lemma 6.1.) Take $U''$ open with $K\subset U''\Subset U$, $r_0:=\operatorname{dist}(K,\mathbb R^n\setminus U'')$, and
$E_A:=\{\sup_{\bar U''}|DY|\le A\}$. On $E_A$, a zero $x_0\in K$ forces $|Y|\le\epsilon$ on $B(x_0,\epsilon/A)$ for $\epsilon\le Ar_0\wedge1$, so
$\operatorname{Leb}\{x\in U'':|Y(x)|\le\epsilon\}\ge\omega_n(\epsilon/A)^n$. The expectation of this measure is $\le\operatorname{Leb}(U'')D_0\omega_{n'}\epsilon^{n'}$, so by Markov's inequality
$P(E_A\cap\{\exists\text{ zero in }K\})\le C(A)\epsilon^{n'-n}\to0$. Then let $A\to\infty$. $\square$ [proved — standard]

**Lemma 6.2 (no degenerate zeros, Hölder version).** Same setting with $n'=n$, and $C^{1,\gamma}_{loc}$ paths for some $\gamma\in(0,1]$. Then a.s. there is no $x\in K$
with $Y(x)=0$ and $\det DY(x)=0$.

*Proof.* Let $E_A:=\{\sup_{\bar U''}|DY|\le A,\ [DY]_{\gamma,\bar U''}\le A\}$. Suppose $E_A$ holds, $x_0\in K$, $Y(x_0)=0$ and $DY(x_0)e=0$ for a unit vector $e$. For
$x=x_0+\sigma e+w$ with $w\perp e$, $|w|\le\epsilon/A$ and $|\sigma|\le(\epsilon/A)^{1/(1+\gamma)}$ (and $\epsilon\le A$ small enough that $x\in B(x_0,r_0)$):
$|Y(x)|\le|DY(x_0)w|+A|\sigma e+w|^{1+\gamma}\le\epsilon+A\,(2(\epsilon/A)^{1/(1+\gamma)})^{1+\gamma}\le5\epsilon$. This set has volume
$\ge c_n(\epsilon/A)^{1/(1+\gamma)}(\epsilon/A)^{n-1}$, while $\mathbb E\operatorname{Leb}\{x\in U'':|Y(x)|\le5\epsilon\}\le\operatorname{Leb}(U'')D_0\omega_n(5\epsilon)^n$. Markov's inequality gives
probability $\le C(A,n,D_0,U'')\,\epsilon^{\gamma/(1+\gamma)}\to0$. Then let $A\to\infty$. $\square$ [proved]

**Corollary 6.3 (genericity).** Let $\Phi$ be a Gaussian field on $\mathbb R^d$ with locally $C^{2,\gamma}$ paths and $\operatorname{Cov}(\Phi(x),\nabla\Phi(x))\ge\lambda I_{d+1}$ for all $x$
($\lambda>0$). Let $\Lambda,B,\chi$ be as in Proposition 5.5, $\psi\in C^3$ deterministic, $s_0\ne t$ deterministic, and $\gamma_s:=\Phi+(t\chi+s(1-\chi))\psi$,
$h_s:=\Phi+s\psi$, $k_*:=(1-\chi)\psi$. Then a.s.: (a) $h_{s_0}$, $h_t$, $g:=\gamma_{s_0}$ are $\ell$-regular on $\Lambda$, $g$ is $\ell$-regular on $B$, and $h_{s_0}$ is $\ell$-regular on $B$; (b) hypothesis (ii) of
Proposition 5.5 holds (with $\phi=\Phi$, $k=\psi$).

*Proof.* For a stratum $f$ of dimension $m$ (of $\Lambda$ or of $B$), coordinates $e_{i}$ spanning $T_f$, and any field $u=\Phi+\mu$ with $\mu$ deterministic, the vector
$(u(x)-\ell,\nabla_fu(x))$ is Gaussian with covariance a principal submatrix of $\operatorname{Cov}(\Phi,\nabla\Phi)(x)\ge\lambda I$, so its density is $\le(2\pi\lambda)^{-(m+1)/2}$.
(a) Lemma 6.1 for $x\mapsto(u-\ell,\nabla_fu)$ on the affine hull of $f$ ($n'=m+1>m=n$; compact $K=\bar f$), for each stratum (of $\Lambda$ and of $B$, which covers $h_{s_0}$ on $B$) and each $u\in\{h_{s_0},h_t,g\}$. At
vertices, $P(u(v)=\ell)=0$.
(b) Fix a stratum $f$ of $\Lambda$, $m=\dim f$, and let $Z_f(s,x):=(\gamma_s(x)-\ell,\nabla_f\gamma_s(x))$ on $\mathbb R\times\operatorname{aff}(f)\cong\mathbb R^{m+1}$. Its covariance does not
depend on $s$ and is $\ge\lambda I$, and its paths are $C^{1,\gamma}$. ($b_1$) For $m\ge1$, Lemma 6.2 on $K=I\times\bar f$: every zero is non-degenerate. At a zero,
$D_{(s,x)}Z_f=\begin{pmatrix}k_*(x)&0\\ \nabla_fk_*(x)&\nabla_f^2\gamma_s(x)\end{pmatrix}$ (first row $(\partial_s\gamma_s,\nabla_f\gamma_s)$), so $k_*(x)\ne0$ and
$\det\nabla^2_f\gamma_s(x)\ne0$. ($b_2$) For every coordinate $e\perp T_f$, Lemma 6.1 applied to $(s,x)\mapsto(\gamma_s(x)-\ell,\nabla_f\gamma_s(x),\partial_e\gamma_s(x))$
($n'=m+2>m+1$) shows $\partial_e\gamma_s(x)\ne0$ at every zero of $Z_f$ in $I\times\bar f$. Hence $P_{T_{f'}}\nabla\gamma_s(x)\ne0$ for every higher stratum $f'$ with
$x\in\overline{f'}$, including at vertices ($m=0$). ($b_3$) At a vertex $v$, if $k_*(v)=0$ then $\gamma_s(v)=g(v)\ne\ell$ for all $s$ by (a); so vertex events have $k_*(v)\ne0$.
($b_4$) By (a), no event has $s\in\partial I$ ($\gamma_{s_0}=g$, $\gamma_t=h_t$). ($b_5$) *Finiteness.* If $\mathcal E$ were infinite, there would be distinct events $(s_n,x_n)$ in one
stratum $f$ converging to some $(s,x)$, $x\in\bar f$. If $x\in f$, then $(s,x)$ is a zero of $Z_f$, and by ($b_4$) $s\in I^\circ$. Non-degenerate zeros are isolated, a contradiction.
If $x$ lies in a lower stratum $f''\subset\partial f$, then $\gamma_s(x)=\ell$, $\nabla_{f''}\gamma_s(x)=0$ (as $T_{f''}\subset T_f$) and also $\nabla_f\gamma_s(x)=\lim\nabla_f\gamma_{s_n}(x_n)=0$,
contradicting ($b_2$) for the pair $f''\subset\bar f$. $\square$ [proved]

---

## 7. Kac–Rice estimates

**Lemma 7.1 (tangency points).** Let $V$ be an affine subspace of dimension $k\ge1$, $O\subset V$ relatively open, $v\in T_V$ a unit vector, and $P$ the orthogonal
projection of $T_V$ onto $v^\perp\cap T_V$. Let $\Phi$ be a centred Gaussian field with locally $C^{2,\gamma}$ paths near $\bar O$, with
$\lambda I_{k+1}\le\operatorname{Cov}(\Phi(x),\nabla_V\Phi(x))\le\Lambda I_{k+1}$ and $\operatorname{Var}\partial_a\partial_b\Phi(x)\le\Lambda$ (all unit $a,b\in T_V$), $x\in O$. Let
$\mu\in C^3$ be deterministic (so that $T$ below has $C^{1,\gamma}$ paths) and $g:=\Phi+\mu$. Then for every Borel $S\subset O$
$$\mathbb E\#\big(\mathrm{Tan}_v(g;O)\cap S\big)\le C(k,\lambda,\Lambda)\int_S\big(1+|\mu-\ell|+|\mu|_2\big)^k\exp\Big(-\frac{(\mu-\ell)^2+|P\nabla_V\mu|^2}{2\Lambda}\Big)\,d\sigma_V .$$
(In (I)–(II) below it is used with $O=B^\circ$ and $S=Q^-$, resp. $S=B^\circ\setminus Q^-$.)

*Proof.* Take orthonormal coordinates on $V$ with $e_1=v$. Then $\mathrm{Tan}_v(g;O)$ is the zero set of $T:=(g-\ell,\partial_2g,\dots,\partial_kg):O\to\mathbb R^k$. $T$ is Gaussian
with $C^{1,\gamma}$ paths, and $\lambda I\le\operatorname{Cov}T(x)\le\Lambda I$ (principal submatrix). By Lemma 6.2 (on compact exhaustions of $O$; both sides of Kac–Rice are
monotone in the domain) the Kac–Rice formula applies. By (D), $p_{T(x)}(0)\le(2\pi\lambda)^{-k/2}e^{-|m|^2/(2\Lambda)}$, with
$m:=\mathbb ET(x)=(\mu-\ell,\partial_2\mu,\dots,\partial_k\mu)$, $|m|^2=(\mu-\ell)^2+|P\nabla_V\mu|^2$. At a zero the first row of $DT$ is $\nabla g^T=(\partial_1g,0,\dots,0)$, so
$\det DT=\partial_1g\cdot\det H$, $H:=(\partial_{ab}g)_{a,b=2}^k$ (for $k=1$, $\det DT=\partial_1 g$). Conditionally on $T(x)=0$, i.e. on
$(\Phi,\partial_2\Phi,\dots,\partial_k\Phi)(x)=-m$, (R) shows that $\partial_1g$ and each entry of $H$ are Gaussian with variance $\le\Lambda$ and means bounded by
$|\nabla\mu|+\sqrt{\Lambda/\lambda}|m|$ and $\|\nabla^2\mu\|+\sqrt{\Lambda/\lambda}|m|$ respectively. Cauchy–Schwarz, the expansion of $\det H$ into $(k-1)!$ products, and Hölder's
inequality give $\mathbb E[|\partial_1g||\det H|\mid T=0]\le C(k,\lambda,\Lambda)(1+|\mu|_2+|m|)^k$. Finally $|m|\le|\mu-\ell|+|\nabla\mu|$. $\square$ [proved]

**Lemma 7.2 (path events).** Let $\Phi$ satisfy the hypotheses of Lemma 7.1 with $V=\mathbb R^d$ (hence on every face). Let $\Lambda$, $\chi$, $\psi$, $s_0\ne t$, $I$ be as in
Corollary 6.3, $\mu_s:=(t\chi+s(1-\chi))\psi$, $\gamma_s:=\Phi+\mu_s$, $k_*:=(1-\chi)\psi$. For a stratum $f$ of $\Lambda$ with $m:=\dim f\ge1$:
$$\mathbb E\#\{(s,x)\in I^\circ\times f:\gamma_s(x)=\ell,\ \nabla_f\gamma_s(x)=0\}\le C(m,\lambda,\Lambda)\int_I\int_f|k_*(x)|\,\big(1+|\mu_s(x)-\ell|+|\mu_s|_2(x)\big)^m\,d\sigma_f(x)\,ds,$$
and for a vertex $v$: $\mathbb E\#\{s\in I:\gamma_s(v)=\ell\}\le(2\pi\lambda)^{-1/2}|I|\,|k_*(v)|$.

*Proof.* Kac–Rice for $Z_f$ of Corollary 6.3 on $I^\circ\times f$ (Gaussian, $C^{1,\gamma}$, $\operatorname{Cov}\ge\lambda I_{m+1}$, no degenerate zeros by Lemma 6.2). At a zero,
$|\det DZ_f|=|k_*(x)||\det\nabla^2_f\gamma_s(x)|$ and $p_{Z_f(s,x)}(0)\le(2\pi\lambda)^{-(m+1)/2}$. Conditionally on
$(\Phi,\nabla_f\Phi)(x)=-(\mu_s(x)-\ell,\nabla_f\mu_s(x))$, the entries of $\nabla^2_f\gamma_s(x)$ are Gaussian with variance $\le\Lambda$ and means
$\le\|\nabla^2\mu_s\|+\sqrt{\Lambda/\lambda}(|\mu_s-\ell|+|\nabla\mu_s|)$ by (R). The expected absolute determinant is $\le C(1+|\mu_s-\ell|+|\mu_s|_2)^m$ (rank-1 file,
Lemma 7.1, or the expansion used above). Vertex: $s\mapsto\gamma_s(v)$ is affine with slope $k_*(v)$, so it has at most one zero if $k_*(v)\ne0$ (and a.s. none
otherwise). A zero in $I$ forces $\ell-\Phi(v)$ to lie in an interval of length $|I||k_*(v)|$, and $\Phi(v)$ has density $\le(2\pi\lambda)^{-1/2}$. $\square$ [proved]

---

## 8. The gain

**Lemma 8.1 (many components inside a box).** Assume $q\in L^1\cap L^2$, $q\not\equiv0$, and that $F=q*W$ has continuous paths. For every $\ell\in\mathbb R$ and $\star$ there is
$c_*>0$ such that $\mathbb EN_\star(Q^\circ;F)\ge c_*L^d$ for every closed cube $Q$ of side $L\ge4$.

*Proof.* (i) *The Cameron–Martin space is dense.* Let $D$ be a compact cube. The law of $F|_D$ is a centred Gaussian measure on the separable Banach space
$C(D)$. Its Cameron–Martin space is $H_D:=\{(q*\phi)|_D:\phi\in L^2\}$, since $F(x)=W(q(x-\cdot))$ and $\mathbb E[F(x)W(\phi)]=(q*\phi)(x)$. If a finite signed measure $\nu$ on $D$
annihilates $H_D$, then $\int(q*\phi)\,d\nu=\int\phi(y)\big(\int q(x-y)\,d\nu(x)\big)dy=0$ for all $\phi\in L^2$. So the continuous function $y\mapsto\int q(x-y)\,d\nu(x)=(\check q*\nu)(y)$,
$\check q(z):=q(-z)$, vanishes. Taking Fourier transforms, $\hat q(-\eta)\hat\nu(\eta)=0$ for all $\eta$, so $\hat\nu=0$ on the non-empty open set $\{\eta:\hat q(-\eta)\ne0\}$. Since $\nu$
has compact support, $\hat\nu$ is real-analytic (indeed entire), hence $\hat\nu\equiv0$ and $\nu=0$. By Hahn–Banach, $H_D$ is dense in $C(D)$.
(ii) *Support theorem.* The topological support of a centred Gaussian measure on a separable Banach space is the closure of its Cameron–Martin space
[Bog98, Theorem 3.6.1]. By (i) it is all of $C(D)$, so $P(\|F-h\|_{C(D)}<\epsilon)>0$ for every $h\in C(D)$ and $\epsilon>0$.
(iii) Let $D=x_0+[-1,1]^d$. For LS take $h(x):=\ell+|x-x_0|^2-\frac12$, so $h(x_0)=\ell-\frac12$ and $h\ge\ell+\frac12$ on $\partial D$. If $\|F-h\|_{C(D)}<\frac14$, then $F(x_0)<\ell<F$ on
$\partial D$. By the intermediate value theorem $\{F=\ell\}$ meets $D^\circ$ and misses $\partial D$, and any connected set that meets $D^\circ$ but not $\partial D$ lies in $D^\circ$. So
$N_{\mathrm{LS}}(D^\circ;F)\ge1$. For ES take $h(x):=\ell-|x-x_0|^2+\frac12$: then $F(x_0)>\ell>F$ on $\partial D$, and the component of $\{F\ge\ell\}$ through $x_0$ lies in $D^\circ$. By
stationarity $p_*:=P(N_\star(D^\circ;F)\ge1)>0$ does not depend on $x_0$.
(iv) A cube $Q$ of side $L\ge4$ contains $\lfloor L/2\rfloor^d\ge(L/4)^d$ grid cubes of side $2$ with pairwise disjoint interiors in $Q^\circ$. By Lemma 5.3(a),
$\mathbb EN_\star(Q^\circ;F)\ge(L/4)^dp_*$. Take $c_*:=4^{-d}p_*$. $\square$ [proved]

(Alternatively, for the nodal count ($\ell=0$, LS) the law of large numbers of [NS16, Theorem 1] applies: its hypotheses $(\rho1)$–$(\rho3)$ hold for
$\rho\propto|\hat q|^2d\lambda$, and $\nu>0$ by the quadric criterion of [NS16, Appendix C]. Lemma 8.1 avoids the "verbatim extension" of NS16 to other
levels and to excursion sets.)

---

## 9. Plane-wave bumps; proof of Theorem A

**Lemma 9.1 (the plane-wave bump).** Let $Q=c+[-L/2,L/2]^d$, $\varphi:=a_L\mathbf 1_Q\cos(\omega\cdot(\cdot-c))$, $\psi:=q*\varphi$, $\hat q(\omega)=|\hat q(\omega)|e^{i\theta_0}\ne0$, and
$r(x):=\operatorname{dist}(x,\mathbb R^d\setminus Q)$ for $x\in Q$. Then:
(a) for $x\in Q$: $\big|\psi-a_L|\hat q(\omega)|\cos(\omega\cdot(\cdot-c)+\theta_0)\big|_2(x)\le C_dA\,a_L\,\tau(r(x))$;
(b) for $x\notin Q$: $|\psi|_2(x)\le C_dA\,a_L\,\tau(\operatorname{dist}(x,Q))$; for all $x$: $|\psi|_2(x)\le C_dA\,a_L\,\tau(0)$;
(c) for $w'>0$: $\int_{\{\operatorname{dist}(x,Q)>w'\}}|\psi(x)|\,dx\le2dA\,a_L\,L^{d-1}\,\mathcal J(w',L)$, where $\mathcal J(w',L):=\int_0^{L/2}\tau(w'+\delta)\,d\delta$;
(d) $\mathcal J(w',L)=o(L)$ as $L\to\infty$ for fixed $w'>0$: it is $\le C w'^{d+1-\beta}$ if $\beta>d+1$, $\le C\log(1+L/w')$ if $\beta=d+1$, and $\le C(w'+L)^{d+1-\beta}$ if
$d<\beta<d+1$;
(e) $L^{-d/2}\le a_L\le2L^{-d/2}$ if $\omega=0$ or $L\ge2\sqrt d/|\omega|$.

*Proof.* (a) Substituting $y=x-z$, $\int_{\mathbb R^d}q(x-y)\cos(\omega\cdot(y-c))\,dy=\operatorname{Re}\big[e^{i\omega\cdot(x-c)}\hat q(\omega)\big]=|\hat q(\omega)|\cos(\omega\cdot(x-c)+\theta_0)$. Hence the difference
is $-a_L\int_{\mathbb R^d\setminus Q}q(x-y)\cos(\omega\cdot(y-c))\,dy$, whose derivatives of order $\le2$ are bounded by $a_L\int_{|x-y|\ge r(x)}A(1+|x-y|)^{-\beta}dy=a_LA\tau(r(x))$.
(b) The same with the integral over $Q$. (c) For $y\in Q$ and $\operatorname{dist}(x,Q)>w'$, the segment $[y,x]$ leaves $Q$ at a point $z\in\partial Q$, so
$|x-y|=|x-z|+|z-y|\ge w'+r(y)$. Hence the integral is $\le a_L\int_QA\,\tau(w'+r(y))\,dy$. Since $|\{y\in Q:r(y)\le\delta\}|=L^d-(L-2\delta)^d$ has derivative
$\le2dL^{d-1}$ and $\tau$ is non-increasing, this is $\le2dAa_LL^{d-1}\mathcal J(w',L)$. (d) Insert $\tau(r)\le Cr^{d-\beta}$. (e)
$\int_{[-L/2,L/2]^d}\cos^2(\omega\cdot y)dy=\frac{L^d}2+\frac12\prod_i\frac{\sin(\omega_iL)}{\omega_i}$ (with $\frac{\sin(0)}{0}:=L$). If $\omega\ne0$, the product is $\le L^{d-1}\sqrt d/|\omega|\le L^d/2$ in
absolute value, so the integral lies in $[L^d/4,L^d]$. If $\omega=0$ it equals $L^d$. $\square$ [proved]

**Choice of parameters.** All constants below depend only on $d,q$ (through $A,\beta$, the $\|\partial^\alpha q\|_{1,2}$, $\lambda_0,\Lambda_0$), $\ell,\star$ and $\omega$.
1. Fix $\omega$ with $\hat q(\omega)\ne0$ and a unit $v\perp\omega$ (possible as $d\ge2$; any $v$ if $\omega=0$). Put $\varepsilon_\omega:=\min(\frac18,\frac{|\omega|}4)$ and
   $\kappa_\omega:=\min(\frac14,\frac{|\omega|}2)$ if $\omega\ne0$, and $\varepsilon_0:=\frac18$, $\kappa_0:=\frac14$.
2. $c_*>0$ from Lemma 8.1.
3. **$M$**: choose $M\ge\max(1,8|\ell|)$ with $C_{7.1}\big(C_\omega(M+1)+|\ell|+1\big)^de^{-\kappa_\omega^2M^2/(2\Lambda_0)}\le c_*/4$, where $C_{7.1}=C(d,\lambda_0/2,\Lambda_0)$ is the
   constant of Lemma 7.1 and $C_\omega:=3(1+|\omega|+|\omega|^2)$.
4. **$w$** (inner layer, independent of $M$ and $L$): $w$ so large that $C_dA\,\tau(w)\le\varepsilon_\omega|\hat q(\omega)|$.
5. **$w'$** (outer layer, depends on $M$ only): $w'\ge1$ so large that $C_dA\,(M+1)\,\tau(w')\le|\hat q(\omega)|$.
6. **$L$**: large, as specified in the proof of Proposition 9.2 (only finitely many conditions, each of the form "$L\ge$ constant").
7. **$R_0$**: large, as specified there.

Write $Q=Q_j$, $c=c_j$, $\psi=\psi_j$, $\xi=\xi_j$, $\Phi:=F^{(j)}$, $t_1:=M/(a_L|\hat q(\omega)|)$, and for $t\in[t_1,t_1+1]$: $M_t:=ta_L|\hat q(\omega)|\in[M,M+1]$ (once
$a_L|\hat q(\omega)|\le1$). Let $\chi(x):=\prod_{i=1}^d\chi_0(|x_i-c_i|-L/2-w')$ with $\chi_0\in C^\infty(\mathbb R)$ non-increasing, $\chi_0=1$ on $(-\infty,0]$, $\chi_0=0$ on $[1,\infty)$. Then $\chi$ is
smooth, $\chi=1$ on $Q^{+}:=c+[-L/2-w',L/2+w']^d$, $\chi=0$ off $B^\circ$ where $B:=c+[-L/2-w'-1,L/2+w'+1]^d$, and $\sup|\partial^\alpha\chi|\le C_\chi$ ($|\alpha|\le2$) uniformly in
$c,L,w'$. Let $Q^{-}:=c+[-L/2+w,L/2-w]^d=\{x\in Q:r(x)\ge w\}$ (the core).

**Proposition 9.2 (key estimate).** With the choices above, there are $L$ and $R_0$ such that for all $R\ge R_0$, all $j\in J_R$ and all $t\in[t_1,t_1+1]$:
$\Psi_j(t):=\mathbb EN_\star(\Lambda_R;F^{(j)}+t\psi_j)\le\mathbb EN(R)-1$.

*Proof.* Require $L\ge L_1$ so that Lemma 4.2(d) holds (by Lemma 9.1(e), $a_L^2\le4L^{-d}$), $L\ge2\sqrt d/|\omega|$ (if $\omega\ne0$), $a_L|\hat q(\omega)|\le1$, $L\ge4$ and $L>2w$.
Require $R_0\ge4L$ and $R_0>2(w'+1)$, so that $B\subset\Lambda_{R/2+w'+1}\subset\Lambda_R^\circ$ and $\operatorname{dist}(\partial\Lambda_R,Q)\ge R/2\ge w'$.

Fix $s_0\ne t$. By Lemma 4.2, $\Phi$ satisfies the hypotheses of Corollary 6.3 and Lemmas 7.1–7.2 with $\lambda=\lambda_0/2$, $\Lambda=\Lambda_0$. By Corollary 6.3, a.s. the
hypotheses of Proposition 5.5 hold for $\phi=\Phi$, $k=\psi$ and $\Lambda=\Lambda_R$. With $h_{s_0}=\Phi+s_0\psi$ and $h_t=\Phi+t\psi$, Proposition 5.5 and Lemma 5.2(c) give a.s.
$$N_\star(\Lambda_R;h_t)\le N_\star(\Lambda_R;h_{s_0})+\#\mathcal E+\#\mathrm{Tan}_v(g;Q^-)+\#\mathrm{Tan}_v(g;B^\circ\setminus Q^-)+\mathcal B(g)-N_\star(B^\circ;h_{s_0}),$$
where $\mathcal B(g)$ is the boundary sum of Lemma 5.2(c) (faces of $\partial B$ and edges), and $g=\gamma_{s_0}=\Phi+\mu$ with $\mu:=(t\chi+s_0(1-\chi))\psi$.

*Taking expectations.* For each fixed $s_0\ne t$, take $\mathbb E$ over $\Phi$ in this a.s. inequality. All terms are non-negative with finite expectation
($N_\star(B^\circ;h_{s_0})\le N_\star(\Lambda_R;h_{s_0})$ by Lemma 5.3(a), and $\mathbb EN_\star(\Lambda_R;h_{s_0})<\infty$ by Lemmas 5.2(c) and 7.1). The expected middle terms are
bounded by the explicit $s_0$-dependent bounds of Lemmas 7.1–7.2 in (I), (II), (IV), (V) below, where we keep writing $\xi$ for $s_0$: "conditionally on $\xi$"
means "for fixed $s_0=\xi$", and "$\mathbb E$ over $\xi$" means the integral in $s_0$ against $N(0,1)$. For (III), $g=h_{s_0}$ on $\partial B$, so the integral in $s_0$ of
$\mathbb E\mathcal B(g)$ is $\mathbb E\mathcal B(F)$ by the Fubini step below. Then integrate in $s_0$ against $N(0,1)$ (the point $s_0=t$ is a null set). The maps
$s_0\mapsto\mathbb EN_\star(\Lambda_R;\Phi+s_0\psi)$ and $s_0\mapsto\mathbb EN_\star(B^\circ;\Phi+s_0\psi)$ are measurable by the measurability remark of §3 and joint
measurability. Since $\xi\sim N(0,1)$ is independent of $\Phi$ and $\Phi+\xi\psi=F$, Fubini turns their integrals into $\mathbb EN(R)$ and $\mathbb EN_\star(B^\circ;F)$,
while the left side is $\mathbb EN_\star(\Lambda_R;h_t)=\Psi_j(t)$ for every $s_0$. Hence
$$\Psi_j(t)-\mathbb EN(R)\le\mathrm{(I)}+\mathrm{(II)}+\mathrm{(III)}+\mathrm{(IV)}+\mathrm{(V)}-\mathbb EN_\star(B^\circ;F),$$
where (I)–(V) are the integrals in $s_0$ of the five expected middle terms, bounded as follows. Write $u:=\omega\cdot(x-c)+\theta_0$.

**(I) Core:** $\mathbb E\#\mathrm{Tan}_v(g;Q^-)\le\frac{c_*}4L^d$. On $Q^-\subset Q^+$, $\chi=1$ and $\mu=t\psi$. By Lemma 9.1(a) and step 4,
$\mu=M_t(\cos u+e_0)$, $\nabla\mu=M_t(-\omega\sin u+e_1)$, $\nabla^2\mu=M_t(-\omega\omega^T\cos u+e_2)$ with $|e_0|+|e_1|+\|e_2\|\le ta_LC_dA\tau(w)/M_t\le\varepsilon_\omega$. Hence
$|\mu|_2\le M_t(\frac98+|\omega|+|\omega|^2)$ and $1+|\mu-\ell|+|\mu|_2\le1+|\ell|+2|\mu|_2\le1+|\ell|+C_\omega(M+1)$. *Lower bound for the exponent.* If $|\cos u|\ge\frac12$: $|\mu-\ell|\ge M_t(\frac12-\varepsilon_\omega)-|\ell|\ge\frac{M_t}4$ (as
$\varepsilon_\omega\le\frac18$ and $|\ell|\le M/8\le M_t/8$). If $|\cos u|<\frac12$ (only possible when $\omega\ne0$): $|\sin u|>\frac{\sqrt3}2$, and since $v\perp\omega$, $P\omega=\omega$, so
$|P\nabla\mu|\ge M_t(|\omega|\frac{\sqrt3}2-\varepsilon_\omega)\ge M_t\frac{|\omega|}2$. In both cases $(\mu-\ell)^2+|P\nabla\mu|^2\ge\kappa_\omega^2M_t^2\ge\kappa_\omega^2M^2$. (If $\omega=0$,
$\cos u=\cos\theta_0=\pm1$ since $\hat q(0)\in\mathbb R$.) Lemma 7.1 ($k=d$, $O=B^\circ$, $S=Q^-$) and step 3 give, for every value of $\xi$,
$\mathbb E[\#\mathrm{Tan}_v(g;Q^-)\mid\xi]\le\frac{c_*}4|Q^-|\le\frac{c_*}4L^d$.

**(II) Transition region** $B^\circ\setminus Q^-$, of volume $\le d(2w+2w'+2)(L+2w'+2)^{d-1}$. There $|\mu|_2\le C_\chi'(t+|\xi|)|\psi|_2\le C_\chi'C_dA\tau(0)(t+|\xi|)a_L$ (Lemma 9.1(b)),
and $ta_L\le(M+1)/|\hat q(\omega)|$, $a_L\le1$. Lemma 7.1 (dropping the exponential) and $\mathbb E(1+|\xi|)^d<\infty$ give
$\mathrm{(II)}\le C(1+|\ell|+M)^d(w+w'+1)(L+2w'+2)^{d-1}$.

**(III) Boundary of $B$.** On $\partial B$, $\chi=0$ and $g=F$. For each face $f\subset\partial B$ with $\dim f\ge2$, Lemma 7.1 applied to $\Phi=F$, $\mu=0$ (by Lemma 4.1(c),
$\lambda_0\le\operatorname{Cov}(F,\nabla F)\le\Lambda_0$) gives $\mathbb E\#\mathrm{Tan}_{v_f}(F;f)\le C(1+|\ell|)^{d}\sigma(f)$. The case $k=1$ of Lemma 7.1 gives
$\mathbb E\#(e\cap\{F=\ell\})\le C(1+|\ell|)|e|$ for edges. Hence $\mathrm{(III)}:=\mathbb E\mathcal B(g)\le C(1+|\ell|)^d(L+2w'+2)^{d-1}$.

**(IV) Path events in $\Lambda_R^\circ$.** $k_*(x)=(1-\chi(x))\psi(x)\ne0$ forces $\chi(x)<1$, i.e. $|x_i-c_i|>L/2+w'$ for some $i$, hence $\operatorname{dist}(x,Q)>w'$. There,
Lemma 9.1(b) and step 5 give $|t\psi|_2\le C_dA(M+1)\tau(w')/|\hat q(\omega)|\le1$. For $s\in I$, $|s|\le t+|\xi|$, so
$|\mu_s|_2\le C_\chi'(t+|s|)|\psi|_2\le C_\chi'(2+|\xi|/t)$. Lemma 7.2 ($m=d$) gives, conditionally on $\xi$, at most
$C|t-\xi|(1+|\ell|+|\xi|/t)^d\int_{\{\operatorname{dist}(x,Q)>w'\}}|\psi|\,dx$. Since $t\ge1$ (as $t_1=M/(a_L|\hat q(\omega)|)\ge M\ge1$),
$\mathbb E[|t-\xi|(1+|\ell|+|\xi|/t)^d]\le\mathbb E[(t+|\xi|)(1+|\ell|+|\xi|)^d]\le C_\ell t$. By Lemma 9.1(c) and $ta_L\le(M+1)/|\hat q(\omega)|$:
$\mathrm{(IV)}\le C_\ell\frac{(M+1)}{|\hat q(\omega)|}2dA\,L^{d-1}\mathcal J(w',L)=o(L^d)$ by Lemma 9.1(d).

**(V) Path events on $\partial\Lambda_R$.** For $x\in\partial\Lambda_R$, $\operatorname{dist}(x,Q)\ge R/2\ge w'$, so the bound on $|\mu_s|_2$ in (IV) holds, and
$|k_*(x)|=|\psi(x)|\le a_L\int_Q|q(x-y)|dy\le a_LAL^d(1+R/2)^{-\beta}$. Summing Lemma 7.2 over the faces of dimension $1\le m\le d-1$ (total measure $\le C_dR^{d-1}$ for
$R\ge1$) and over the $2^d$ vertices, and taking $\mathbb E$ over $\xi$: $\mathrm{(V)}\le C_\ell\frac{M+1}{|\hat q(\omega)|}A\,L^dR^{d-1-\beta}$.

**Gain.** By Lemma 5.3(a) and Lemma 8.1, $\mathbb EN_\star(B^\circ;F)\ge\mathbb EN_\star(Q^\circ;F)\ge c_*L^d$.

**Conclusion.** Choose $L$ (beyond the conditions above) so large that $\mathrm{(II)}+\mathrm{(III)}+\mathrm{(IV)}\le\frac{c_*}4L^d$ and $\frac{c_*}4L^d\ge2$. This is possible since (II), (III) are
$O(L^{d-1})$ and (IV) is $o(L^d)$, with $M,w,w'$ fixed. Then choose $R_0$ so that also $\mathrm{(V)}\le1$ for $R\ge R_0$ (possible as $\beta>d-1$). Then
$\Psi_j(t)-\mathbb EN(R)\le\frac{c_*}4L^d+\frac{c_*}4L^d+1-c_*L^d=1-\frac{c_*}2L^d\le-1$. $\square$ [proved]

**Proof of Theorem A.** $\mathbb EN(R)<\infty$: a.s. $F$ is $\ell$-regular on $\Lambda_R$ (Lemma 6.1 as in Corollary 6.3(a)), so Lemma 5.2(c) and Lemma 7.1 (with $\mu=0$) apply. By Lemma 4.2, $N(R)=N_\star(\Lambda_R;F^{(j)}+\xi_j\psi_j)$ with $F^{(j)}$ independent of
$\xi_j$, so $\mathbb E[N(R)\mid\xi_j]=\Psi_j(\xi_j)$ a.s. (Fubini) and $\mathbb E\Psi_j(\xi_j)=\mathbb EN(R)$. Lemma 4.3 (with $Y:=$ the Gaussian field
$W(P^\perp q(x-\cdot))$, $P^\perp$ the orthogonal projection of $L^2(\mathbb R^d)$ onto $\operatorname{span}\{\varphi_j:j\in J_R\}^\perp$, and $\xi=(\xi_j)_{j\in J_R}$; then
$F=Y+\sum_{j\in J_R}\xi_j\psi_j$ with $Y$ independent of $(\xi_j)_{j\in J_R}$, and $N(R)$ is a function of $(Y,\xi)$), Proposition 9.2 and Lemma 4.4 give, for
$R\ge R_0$,
$$\operatorname{Var}N(R)\ \ge\ \sum_{j\in J_R}\operatorname{Var}\Psi_j(\xi_j)\ \ge\ \#J_R\,p(t_1)\ \ge\ (2L)^{-d}p(t_1)\,R^d .\qquad\square$$
[proved]

---

## 10. Proof of Corollary B

Assume $(\mathrm H_\beta)$ for $|\alpha|\le4$. Lemma 4.1(b), applied with one more derivative, gives $F\in C^3$ a.s. (Assumption 1(1) of BMM25).
$\partial^\alpha K(x)=\int\partial^\alpha q(x+z)q(z)dz$ satisfies $|\partial^\alpha K(x)|\le A^2\int(1+|x+z|)^{-\beta}(1+|z|)^{-\beta}dz\le C(1+|x|)^{-\beta}\to0$ for $|\alpha|\le2$
(split according to $|z|\ge|x|/2$ or not; Assumption 1(2)). The spectral measure is $(2\pi)^{-d}|\hat q(\lambda)|^2d\lambda$ (in BMM25's normalization
$K=\int e^{i\lambda\cdot x}\mu(d\lambda)$), and its support contains the non-empty open set $\{\hat q\ne0\}$ (Assumption 1(3)(i)). Also $\|K\|_1\le\|q\|_1^2<\infty$. So
[BMM25, Theorem 3] applies: $\operatorname{Var}N_\star([-R/2,R/2]^d;F)=\sigma^2R^d+o(R^d)$. Our $\Lambda_R=[-R,R]^d$, so Theorem A gives
$\sigma^2(2R)^d+o(R^d)\ge cR^d$ for $R\ge R_0$, whence $\sigma^2\ge2^{-d}c>0$. $\square$ [proved, conditional on BMM25 Theorem 3 as published]

---

## 11. The coordinator's pitfalls 1–5 (verified, not trusted)

1. **Pieces and bumps.** $\varphi_j$ are orthonormal with disjoint supports, $\xi_j$ are i.i.d., $F^{(j)}\perp\!\!\!\perp\xi_j$ (Lemma 4.2(c)), and the non-degeneracy of $F^{(j)}$ is uniform in $j$ and $R$
   once $L\ge L_1$ (Lemma 4.2(d)). The bump $\psi_j$ is not compactly supported. Its tails are controlled by Lemma 9.1(b)–(d), which is why two layers
   ($w$ inside, $w'$ outside) are needed.
2. **The plane-wave bump makes the crude critical-point count fail.** Confirmed. For $g=\Phi+M\cos(\omega\cdot x)$, Kac–Rice for $\nabla g$ gives density
   $\asymp e^{-M^2|\omega|^2\sin^2u/(2\Lambda)}\cdot M|\omega|^2$ near each crest hyperplane ($\sin u=0$); integrating across a crest gives an $M$-independent constant per unit
   area. So $\mathbb E\#\mathrm{Crit}(g;Q)\asymp L^d$, the same order as the gain, with no favourable constant. These critical points sit at levels $\approx\pm M$. The
   rank-1 Lemma 5.1 counts critical points of all levels, so it cannot exploit this. The fix is Lemma 5.1 here (a level-$\ell$ tangency point in every
   compact component) plus the estimate (I) $\lesssim M^de^{-\kappa^2M^2/(2\Lambda)}$ per unit volume. With a flat bump ($\omega=0$, only if $\int q\ne0$), both methods work.
3. **Polynomial tails.** Handled for every $\beta>d$: the inner layer $w$ depends on neither $M$ nor $L$ (step 4), the outer layer $w'$ only on $M$ (step 5), and
   the far-field path cost is $\lesssim ML^{d-1}\mathcal J(w',L)=o(L^d)$ in all three regimes $\beta\gtrless d+1$ (Lemma 9.1(d)).
4. **NS16 hypotheses and $\nu>0$.** Checked: [NS16, Thm 1] needs $(\rho1)$ $\int|\lambda|^4d\rho<\infty$, $(\rho2)$ no atoms, $(\rho3)$ not supported on a hyperplane, and
   $\nu>0$ under $(\rho4)$. For $\rho\propto|\hat q|^2d\lambda$ all hold ($(\rho4)$ by the quadric criterion of App. C). But NS16 is stated for the nodal set only.
   Lemma 8.1 replaces it, giving a crude but sufficient $c_*L^d$ at every level and for ES.
5. **Box-boundary events.** The count is on the stratified box $\Lambda_R$. Events on faces and vertices of $\Lambda_R$ are counted in $\mathcal E$, and the jump bound there
   (Lemma 5.4) uses [BMM25, Lemma 2] at boundary points, which needs $\nabla\gamma_s\ne0$ there (guaranteed a.s., Corollary 6.3 ($b_2$)). Their cost is
   $O(L^dR^{d-1-\beta})\to0$ (term (V)). The faces of the auxiliary box $B$ enter only through Lemma 5.2(c), at cost $O(L^{d-1})$ (term (III)).

---

## 12. Extensions and what is not claimed

- **Balls (Sodin's formulation).** The only box-specific inputs are [BMM25, Lemmas 2, 12] and the strata in Lemma 5.2/Corollary 6.3. For $B(R)$ with
  strata $\{B(R)^\circ,\partial B(R)\}$, the analogues are standard in stratified Morse theory [GM88], and the rest of the proof transfers: path events on
  $\partial B(R)$ cost $O(L^dR^{d-1-\beta})$. [conditional on the ball versions of BMM25 Lemmas 2 and 12, not written out here]
- **Not claimed:** anything for $\beta\le d$ or for long-range fields (random plane wave); upper bounds; a CLT. For $\beta\in(d,9d]$ the existence of
  $\lim\operatorname{Var}/R^d$ is [BMM25, Theorem 3] (needs $F\in C^3$); Theorem A gives the lower bound for every $R\ge R_0$ regardless.

---

## 13. Numerical evidence [numerical — illustration only, not used in any proof]

Code: `code_A/wn_mc.py` (seed 20261221, about 2 minutes on one core); raw output: `code_A/wn_mc_results.json`. Setting: $d=2$,
$q=\Delta e^{-|x|^2/2}=(|x|^2-2)e^{-|x|^2/2}$, so $\int q=0$ and $\hat q(\lambda)=-2\pi|\lambda|^2e^{-|\lambda|^2/2}$; this field lies outside all earlier positivity results. The white noise is
discretised on a grid of spacing $h=0.2$ ($W(\text{cell})=hZ$, $Z$ i.i.d. $N(0,1)$) on a torus with a margin $\ge10$ around the box, and $F$ is computed by FFT.
Components are grid components (4-connectivity for $\{F\ge\ell\}$ and $\{F>0\}$; 8-connectivity for $\{F\le0\}$). Those touching the box boundary are discarded,
which is the count $N_\star(\Lambda_R)$ by Lemma 5.3(b). The nodal count LS(0) is computed as the number of nodal domains contained in the box (planar duality).

*Experiment 1 (volume order).* $\widehat{\operatorname{Var}}N/(2R)^2$ over 3000 samples per $R$ (standard errors $\le6\cdot10^{-4}$):

| $R$ | ES, $\ell=0$ | ES, $\ell=1$ | LS, $\ell=0$ |
|---|---|---|---|
| 5 | 0.0027 | 0.0134 | 0.0046 |
| 10 | 0.0043 | 0.0189 | 0.0065 |
| 20 | 0.0059 | 0.0213 | 0.0081 |
| 40 | 0.0067 | 0.0211 | 0.0083 |
| 60 | 0.0078 | 0.0223 | 0.0094 |

The ratio stays bounded away from $0$. At $\ell=1$ it has settled at $\approx0.022$; at the critical level $\ell=0$ it is still slowly increasing at $R=60$
(slow finite-size convergence at criticality; it is consistent with [BMM25, Theorem 3] and Theorem A).

*Experiment 2 (the mechanism of Proposition 9.2).* $R=40$, $Q=[-16,16]^2$ ($L=32$, $Q\subset\Lambda_{R/2}$), $\omega=(\sqrt2,0)$ (maximiser of $|\hat q|$), $v=e_2$. Over 1000
samples, using the same white noise for both counts ("paired"), we compare $\mathbb EN(R)$ with $\Psi(t_1)=\mathbb EN_\star(\Lambda_R;F^{(j)}+t_1\psi)$, where $t_1=M/\max_Q|\psi|$ (so the bump has
amplitude $M$; $\operatorname{sd}F(0)=\sqrt{2\pi}\approx2.5$):

| count | $\mathbb EN(R)$ | gain $\mathbb EN_\star(Q^\circ;F)$ | drop $\mathbb EN(R)-\Psi(t_1)$: $M=5$ / $10$ / $15$ (s.e. $\le0.2$) |
|---|---|---|---|
| ES, $\ell=0$ | 35.0 | 4.7 | 4.8 / 5.6 / 4.2 |
| ES, $\ell=1$ | 205.4 | 28.0 | 28.2 / 38.3 / 37.6 |
| LS, $\ell=0$ | 68.1 | 9.2 | 8.9 / 11.8 / 11.7 |

So the plane-wave bump removes about as many components as $F$ has inside $Q$ (somewhat more, because $\psi$ also acts in a layer around $Q$), and the
required drop $\ge1$ holds with a wide margin, with $\int q=0$. The slight decrease of the ES($0$) drop from $M=10$ to $M=15$ matches the
transition-layer cost $(1+M)^dL^{d-1}$ in term (II): the proof fixes $M$ first and then takes $L$ large. The actual constant $c$ of Theorem A, which contains
$p(t_1)$ with $t_1\asymp ML^{d/2}$, is astronomically small; the numerics say nothing about it.

---

## 14. Literature and novelty

- **BMM24** (Beliaev–McAuley–Muirhead, arXiv:2205.09085, Ann. Probab.): CLT for $N_\star$ for $q*W$ with $\beta>9d$. Theorem 1.3: $\sigma>0$ *if $\int q>0$*. Its proof
  conditions on independent local averages of the white noise and uses a level shift, and therefore needs $\hat q(0)\ne0$ (their Remark 1.4: "we do not
  expect this condition to be necessary"). BMM24 prove $\sigma>0$ for $\beta>9d$ when $\int q>0$; their argument gives positivity of the expression (e:sigma)
  for $\beta>5d/2$, and their closing remark suggests volume-order variance for all $\beta>d$. Theorem A proves the variance lower bound for all $\beta>d$ and
  any $\int q$. Corollary B gives $\sigma^2>0$ in BMM25's sense under $C^4$ decay. **The core idea used here — resample
  independent local pieces of the white noise and show that a large local perturbation removes order-volume many components — is theirs.**
- **BMM25** (arXiv:2303.07823, published 2025): covariance formula; Theorem 3: $\operatorname{Var}N_\star(R)=\sigma^2R^d+o(R^d)$ for $K\in L^1$; **Question 1: is $\sigma^2>0$ in general?**
  It gives a heuristic route to $\sigma^2>0$ under $\int K>0$ and $\hat I^+\ne\hat I^-$; "we do not believe [$\int K>0$] to be necessary". We use its stratified
  Morse lemmas (Lemmas 2 and 12).
- **BMM22** (planar; needs $\int K>0$ and $\mu_\star'(\ell)\ne0$), **HLR24** (Hirsch–Lachièze-Rey, arXiv:2411.11429; positivity under $\int q\ne0$), and **McAuley 2026**
  (arXiv:2601.04002; takes $\sigma>0$ from BMM22/BMM24/HLR24). None covers $\int q=0$.
- **McAuley–Muirhead 2025** (arXiv:2501.14707, GFF on $\mathbb Z^d$), Proposition 5.1 ("extensivity of the variance" at every level): the reverse Efron–Stein
  inequality over independent local Gaussian vectors plus a big local bump. This is the discrete prototype of the scheme, where boundary effects
  are trivially $\le|\partial\Lambda|$ and a constant bump is available.
- **Rank-1 file** (`targets/kostlan-variance-lower/constructor_A.md`): the Hoeffding/bump/accounting-inequality architecture on the sphere (Lemmas 4.1–4.2,
  Theorem 3, Lemmas 6.1–6.2, 7.1–7.2). We re-prove everything we use, in the Euclidean box setting. Its §10.2 box version was a sketch, now done here
  (Lemma 5.4, Proposition 5.5). Its §10.4 remark that radially decreasing kernel bumps fail under power decay is bypassed by the plane wave plus the
  tangency count.
- **New here (as far as our searches show, Dec 2026):** (1) plane-wave bumps, which exist for every $q\not\equiv0$; (2) the tangency lemma (Lemma 5.1/5.2), which
  makes the bump's internal cost exponentially small in $M$ although the bumped field has $\asymp L^d$ critical points; (3) the box accounting inequality with
  a complete multi-point jump lemma (Lemma 5.4, assembled from BMM25 Lemmas 2 and 12); (4) the gain via the Gaussian support theorem (standard idea,
  avoids NS16); (5) the threshold $\beta>d$ with first moments only. (Note that in $d=2$, BMM22 (Theorem 2.7, Corollaries 2.12 and 2.14, using BMM20
  (arXiv:1905.09759) and the one-arm bounds they cite) already give $\operatorname{Var}N_\star\ge cR^2$ for some fields with $\int q\ne0$ under polynomial decay,
  at certain level ranges, which do not include the nodal level for LS. Those fields are isotropic and positively correlated, with spectral density positive
  at $0$. So in the plane the new part of "$\beta>d$" is: $\int q=0$, the remaining levels (including LS at $\ell=0$), and fields outside BMM22's
  assumptions.) Consequence: **Question 1 of BMM25 is answered positively for all $q*W$ with
  $q\in C^4$, $\max_{|\alpha|\le4}|\partial^\alpha q|\le A(1+|x|)^{-\beta}$, $\beta>d$, $q\not\equiv0$.** Novelty search: arXiv API (keywords "excursion"+"variance"+"components",
  "nodal", "component count", "level set components"; authors Muirhead, McAuley, Beliaev, Lachièze-Rey in math.PR, newest first) and web search, December
  2026.

---

## 15. Steps an auditor should attack hardest

1. **Lemma 5.4 (multi-point jump lemma).** The $(r+1)$-parameter family $g_a$: Claim 1 (only the $x_i$ with $a_i=0$ are level-$\ell$ critical points; the envelope
   computation $c'(a_i)=k(y(a_i))$; the role of strong non-degeneracy at vertices). Claim 3: the homotopy from $\rho_ik$ to the small bump $\rho'|k|$ required by
   BMM25 Lemma 2, and whether BMM25 Lemma 2's proof at boundary points and vertices really only needs $\nabla g(x)\ne0$.
2. **Corollary 6.3 ($b_5$): finiteness of the event set**, and the use of Lemma 6.1/6.2 on $\mathbb R\times\operatorname{aff}(f)$ for every stratum, including vertices.
3. **Lemma 5.1 for excursion components** (the half-ball argument), and **Lemma 5.2's recursion**: injectivity, the $+1$ per edge, the multiplicities $(d-k)!$.
4. **Lemma 5.3(b) (locality)** via quasi-components.
5. **Term (I):** the lower bound $(\mu-\ell)^2+|P\nabla\mu|^2\ge\kappa_\omega^2M^2$ uses $v\perp\omega$, $\varepsilon_\omega\le\min(\frac18,\frac{|\omega|}4)$ and $M\ge8|\ell|$. Check that the inner
   layer $w$ is independent of $M$ and $L$: the relative error in Lemma 9.1(a) is $C_dA\tau(w)/|\hat q(\omega)|$, independent of $t$.
6. **Term (IV):** $\mathcal J(w',L)=o(L)$ in the regime $d<\beta\le d+1$, and that $|\mu_s|_2$ stays bounded on $\operatorname{supp}(1-\chi)$ for all $s\in I$ (not only $s=t$).
7. **Lemma 8.1:** identification of the Cameron–Martin space of $F|_D$, the analyticity argument, and the support theorem's hypotheses (separable Banach
   space $C(D)$, centred Gaussian measure).
8. **Corollary B:** BMM25 uses $\Lambda_R=[-R/2,R/2]^d$ and needs $F\in C^3$, which needs the decay for $|\alpha|\le4$, not $3$.

---

## 16. References

- [AT07] R. J. Adler, J. E. Taylor, *Random Fields and Geometry*, Springer, 2007.
- [AW09] J.-M. Azaïs, M. Wschebor, *Level Sets and Extrema of Random Processes and Fields*, Wiley, 2009 (Theorem 6.2: Kac–Rice formula).
- [BMM22] D. Beliaev, M. McAuley, S. Muirhead, Fluctuations of the number of excursion sets of planar Gaussian fields, Probab. Math. Phys. 3 (2022); arXiv:1908.10708.
- [BMM24] D. Beliaev, M. McAuley, S. Muirhead, A central limit theorem for the number of excursion set components of Gaussian fields, Ann. Probab. 52 (2024); arXiv:2205.09085.
- [BMM25] D. Beliaev, M. McAuley, S. Muirhead, A covariance formula for the number of excursion set components of Gaussian fields and applications, Ann. Inst. Henri Poincaré Probab. Stat. (2025); arXiv:2303.07823.
- [Bog98] V. I. Bogachev, *Gaussian Measures*, AMS, 1998 (Theorem 3.6.1: the support of a centred Gaussian measure is the closure of its Cameron–Martin space).
- [GM88] M. Goresky, R. MacPherson, *Stratified Morse Theory*, Springer, 1988.
- [HLR24] C. Hirsch, R. Lachièze-Rey, Functional central limit theorem for topological functionals of Gaussian critical points, arXiv:2411.11429.
- [McA26] M. McAuley, Limit theorems for non-local functionals of smooth Gaussian fields via quasi-association, arXiv:2601.04002.
- [MM25] M. McAuley, S. Muirhead, Limit theorems for the number of sign and level-set clusters of the Gaussian free field, arXiv:2501.14707.
- [NS16] F. Nazarov, M. Sodin, Asymptotic laws for the spatial distribution and the number of connected components of zero sets of Gaussian random functions, J. Math. Phys. Anal. Geom. 12 (2016); arXiv:1507.02017.
- [NS20] F. Nazarov, M. Sodin, Fluctuations in the number of nodal domains, J. Math. Phys. 61 (2020).
- [Sod16] M. Sodin, Lectures on random nodal portraits, in *Probability and Statistical Physics in St. Petersburg*, AMS, 2016.
- Rank-1 file: `targets/kostlan-variance-lower/constructor_A.md` (read at md5 9687cdbf863a8bdb32bb76748b78cacd; current md5 e4199606101f4d6bf190cbd00ff74e1d).
