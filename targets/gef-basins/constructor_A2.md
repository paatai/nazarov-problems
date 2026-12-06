# Constructor A2 — `gef-basins`: Theorem A via coefficient–Fubini (A1′) and spatial ergodic averages (A2′)

Role: alternate constructor A2, first pass, written without reading `constructor_A.md` / `constructor_B.md`.
Sources used: `ROLES.md`, `NOTE.md`, NSV TeX (`intro_a`, `section2`–`4`, `6_c`, `7`, `8_b`, `12`).
Scratch: `scratch_A2/kacrice_check.py` (symbolic Kac–Rice constants), `scratch_A2/melnikov_check.py` (+ `.out`, numerical
test of the first-variation formula of Lemma 3.3).

## 0. Result, main ideas, ledger

**Theorem A (as proved here).** Let $f(z)=\sum_{k\ge0}\xi_kz^k/\sqrt{k!}$ be the GEF, $U=\log|f|-\frac12|z|^2$, and
$F:=-\nabla U$.

* **(A1′)** Almost surely $U$ has no saddle–saddle connection. Consequently, a.s. both descending separatrices of every
  saddle terminate at zeros of $f$, and both ascending separatrices of every saddle emanate from local maxima of $U$
  (Cor. 3.10).
* **(A2′)** $\mathbb E\,S(a_0)=\frac83<\infty$, where $a_0$ is the zero whose basin contains $0$. Moreover the Palm
  expectations (Def. 6.0) are $\mathbb E^0_{\mathcal Z}S=\frac83$ and $\mathbb E^0_{\max}\deg=8$, and almost surely
  $$\frac{\sum_{a\in\mathcal Z\cap D_R}S(a)}{\#(\mathcal Z\cap D_R)}\to\frac83,\qquad
    \frac{\sum_{m\in{\rm Max}\cap D_R}\deg(m)}{\#({\rm Max}\cap D_R)}\to 8\qquad(R\to\infty).$$

**Status.** [proved], modulo: (i) the NSV results of §1.2 used as black boxes; (ii) the standard theorems of §1.3 (each
stated with its hypotheses); (iii) the routine measurability Lemma 3.9 (proof sketched). Not yet audited.

**Main idea of A1′.** Let $\gamma$ be a connection between nondegenerate saddles. Changing $(\xi_0,\dots,\xi_N)$ changes
$f$ to $f+\varepsilon P$, with $P$ an arbitrary polynomial of degree $\le N$. The splitting function $d$ of $\gamma$ (signed
distance on a transversal between the continued unstable branch and the continued stable branch) is $C^1$ in
$(\xi_0,\dots,\xi_N)$, and
$$\partial_P d=\frac{1}{|F(x_0)|}\,{\rm Im}\int_{-\infty}^{\infty}e^{-2t}\Big(\frac Pf\Big)'(\gamma(t))\,\dot\gamma(t)\,dt$$
(first variation; the weight is $e^{-2t}$ because ${\rm div}F\equiv2$). If this vanished for every polynomial $P$, then
approximating $Qf$ by its Taylor polynomials would show that the finite complex measure $e^{-2t}\dot\gamma\,dt$ on the
arc $\bar\gamma$ annihilates all polynomials $Q'$. By Mergelyan's theorem on the arc, that measure would then be $0$, which
is absurd. So for $N$ large the parameters with a connection lie, locally, on a $C^1$ hypersurface of $\mathbb C^{N+1}$. A
countable labelling by rational data, together with Fubini over $(\xi_0,\dots,\xi_N)$ (whose law has a density and is
independent of the tail), gives probability $0$. No Cameron–Martin shift by kernel functions is used.

**Main idea of A2′.** The translation action on the law of $U$ is mixing (Wick formula + density of polynomials). Use
Wiener's ergodic theorem, and count incidences (saddle, branch, endpoint) in $D_R$. The boundary terms are confined to an
annulus of width $O((\log R)^2)$ by NSV Theorem 1.2 (via an area-$\pi$ counting argument and Borel–Cantelli). Truncation
gives integrability, and the identity $\int_{D_R}S(a_z)\,dz=\sum_aS(a)\,|B(a)\cap D_R|$ identifies the limit with
$\mathbb E S(a_0)$.

**Ledger** (claims of this file).

| id | claim | tag | where |
|---|---|---|---|
| A2-1 | intensities: saddles $4/(3\pi)$, maxima $1/(3\pi)$, zeros $1/\pi$ | [proved] (Kac–Rice; constants re-checked symbolically) | §4 |
| A2-2 | no-escape: a.s. all gradient curves bounded | [proved] from NSV Thm 1.3 | L. 1.1 |
| A2-3 | limit sets: $\alpha$-limit = max or saddle, $\omega$-limit = zero or saddle | [proved] (deterministic) | L. 1.2 |
| A2-4 | chart + first variation of the splitting function | [proved mod (S1),(S2)]; [numerical] check | L. 3.2–3.3 |
| A2-5 | gates (branch identification) | [proved] | L. 3.4 |
| A2-6 | Mergelyan nondegeneracy: some polynomial $P$ has $\Lambda_\gamma(P)\ne0$ | [proved] | L. 3.5 |
| A2-7 | deterministic nullity of $Z_N(h)\subset\mathbb C^{N+1}$ | [proved] | Prop. 3.6 |
| A2-8 | A1′ (no saddle–saddle connection a.s.) | [proved mod L. 3.9 (measurability, sketched)] | Thm 3.8 |
| A2-9 | separatrix endpoints (asc. → maxima, desc. → zeros) a.s. | [proved] | Cor. 3.10 |
| A2-10 | mixing of translations on the law of $U$ | [proved] | Prop. 5.1 |
| A2-11 | diameter control of basins meeting $D_{3R}$ | [proved] from NSV Thms 1.1, 1.2 | L. 6.2 |
| A2-12 | A2′ (all four identities + a.s. empirical limits) | [proved] | Thm 6.4 |

---

## 1. Setting, conventions, imported results

### 1.1 Notation and deterministic facts

Vectors in $\mathbb R^2$ are written as complex numbers; $v\wedge w:={\rm Im}(\bar v w)=\det[v\,|\,w]$. For an entire
$f\not\equiv0$ put $U=\log|f|-\frac12|z|^2$ and $g:=f'/f$. On $\mathbb C\setminus\mathcal Z_f$:
$$\nabla U=\overline{g}-z=\overline{\Phi/f},\qquad F:=-\nabla U=z-\overline{g},\qquad \Phi(z):=f'(z)-\bar z f(z).$$
$F$ is real-analytic on $\mathbb C\setminus\mathcal Z_f$ and ${\rm div}F=-\Delta U=2$ there. The flow of $\dot z=F(z)$ is
$\varphi_t$; $U$ strictly decreases along non-constant orbits. A *gradient curve* (NSV) is any arc of an orbit.

*Hessian.* As a quadratic form, ${\rm Hess}\,U(v)={\rm Re}(g'v^2)-|v|^2$. So its eigenvalues are $-1\pm\rho$ with
$\rho:=|g'(w)|$, and $\det{\rm Hess}\,U=1-|g'|^2$, ${\rm tr}=-2$. A critical point $w$ (i.e. $\Phi(w)=0$, $f(w)\ne0$) is a
*nondegenerate saddle* iff $\rho>1$ and a *nondegenerate local maximum* iff $\rho<1$; there are no local minima. At a
nondegenerate saddle, $DF=-{\rm Hess}\,U$ has eigenvalues
$$\lambda_u=1+\rho>2,\qquad \lambda_s=1-\rho<0 .\tag{1.1}$$
At a critical point, $D(\nabla U)(w)v=\overline{D\Phi(w)v/f(w)}$, hence
$$\det{\rm Hess}\,U(w)=-\det D\Phi(w)/|f(w)|^2\qquad(\Phi(w)=0).\tag{1.2}$$
So $w$ is a saddle iff $\det D\Phi(w)>0$.

*Separatrices.* For a nondegenerate saddle $s$: $W^u(s)=\{x:\varphi_t(x)\to s,\ t\to-\infty\}$ and
$W^s(s)=\{x:\varphi_t(x)\to s,\ t\to+\infty\}$. Each of $W^u(s)\setminus\{s\}$, $W^s(s)\setminus\{s\}$ consists of exactly
two orbits (branches) (S2). The *descending separatrices* of $s$ are the branches of $W^u(s)$ ($U$ decreases away from
$s$). The *ascending separatrices* are the branches of $W^s(s)$, run backwards. A **saddle–saddle connection** is an orbit
that is a branch of $W^u(s_1)$ and of $W^s(s_2)$ for saddles $s_1,s_2$; necessarily $U(s_1)>U(s_2)$, so $s_1\ne s_2$.

*Counting functions* (NOTE §3). $S(a)$ = number of pairs (saddle $s$, descending branch $b$ of $s$) such that $b$ terminates
at the zero $a$; $\deg(m)$ = number of pairs (saddle $s$, ascending branch $c$ of $s$) such that $c$ emanates from the
local maximum $m$ (i.e. $\varphi_t(x)\to m$ as $t\to-\infty$ for $x\in c$).

### 1.2 Imported results (NSV = Nazarov–Sodin–Volberg, GAFA 17 (2007); hypotheses: $f$ is the GEF)

* **(NSV-2)** (Lemmas 2.4–2.6.) For $T_wf(z):=f(z+w)e^{-z\bar w-|w|^2/2}$: $\log|T_wf(z)|-\frac12|z|^2=U(z+w)$;
  $T_{w'+w''}=e^{i\,{\rm Im}\,w'\overline{w''}}T_{w'}T_{w''}$; $T_wf$ is again a GEF.
* **(NSV-1.1)** (Partition theorem.) A.s. each basin $B(a)=\{z:\nabla U(z)\ne0,\ \varphi_t(z)\to a\}$ is bounded, has area
  exactly $\pi$, the basins are pairwise disjoint and open, and their union has full measure. A fixed $z$ lies a.s. in a
  basin $B_z$; $a_z$ denotes its sink.
* **(NSV-1.2)** (Diameter of the basin.) For every $z\in\mathbb C$ and $R\ge1$:
  $\Pr\{{\rm diam}\,B_z>R\}\le Ce^{-cR(\log R)^{3/2}}$.
* **(NSV-1.3)** (Long gradient curve.) For $R\ge1$, the probability that some gradient curve joins $\partial Q(0,R)$
  with $\partial Q(0,2R)$ is at most $Ce^{-cR(\log R)^{3/2}}$ ($Q(0,R)$ = square of side $2R$ centred at 0).
* **(NSV-7.2)** A.s. every critical point of $U$ is nondegenerate, and ${\rm Crit}\,U$ is discrete. (I re-checked the
  proof: on ${\rm Crit}$, $\det{\rm Hess}\,U=1-|\bar w h''/(h'+\xi_1)-\bar w^2|^2$ does not involve $\xi_0$; for fixed
  $w$, $|w|\ne1$, the bad $\xi_1$ lie on a circle or line; with $G:=\xi_1z+h$, the map $w\mapsto\xi_0=G'(w)/\bar w-G(w)$
  is $C^1$ on $\mathbb C\setminus\{0\}$ and hence maps null sets to null sets. The argument is correct.) Also, a.s. all
  zeros of $f$ are simple (standard), so $\Phi=f'\ne0$ on $\mathcal Z_f$.

### 1.3 Standard theorems used (with hypotheses)

* **(S1) Smooth dependence** (e.g. Hartman, *Ordinary Differential Equations*, Ch. V). If $V(\eta,x)$ is $C^k$
  ($k\ge1$) on an open $\mathcal O\subset\mathbb R^m\times\mathbb R^2$, then $(t,\eta,x)\mapsto\varphi^\eta_t(x)$ is $C^k$
  on its open domain. For fixed $(\eta,x)$ and $q\in\mathbb R^m$, $y(t)=\partial_q\varphi^\eta_t(x)$ solves
  $\dot y=D_xV\,y+\partial_qV$ along the orbit.
* **(S2) Local stable/unstable manifolds with parameters** (Hirsch–Pugh–Shub, *Invariant Manifolds*, LNM 583, 1977;
  Palis–de Melo, *Geometric Theory of Dynamical Systems*, Ch. 2 §6). Let $V$ be $C^k$ ($k\ge1$) and let $x_*$ be a
  hyperbolic zero of $V(\eta_0,\cdot)$ in $\mathbb R^2$ with eigenvalues $\lambda_s<0<\lambda_u$. Then there are a
  neighbourhood $W$ of $\eta_0$, a compact neighbourhood $N_*$ of $x_*$, $r_1>0$, a $C^k$ family $x_*(\eta)$ of
  hyperbolic zeros, and $C^k$ maps $w^u,w^s:(-r_1,r_1)\times W\to\mathbb R^2$ with the following properties.
  $w^{u}(0,\eta)=x_*(\eta)$; $\partial_uw^u(0,\eta)$ spans the $\lambda_u(\eta)$-eigenline;
  $W^u_{\rm loc}(\eta):=w^u((-r_1,r_1),\eta)$ is the set of $x\in N_*$ whose backward orbit stays in $N_*$; and
  $W^u(x_*(\eta))=\bigcup_{t\ge0}\varphi^\eta_t(W^u_{\rm loc}(\eta))$. Symmetrically for $w^s$, $W^s$. Since our fields
  are $C^\infty$, we may take $k=3$.
* **(S3) Hartman–Grobman** (Palis–de Melo, Ch. 2, Thm 4.10). Near a hyperbolic zero of a $C^1$ planar field, the flow is
  $C^0$-conjugate to its linearisation.
* **(S4) Mergelyan** (Rudin, *Real and Complex Analysis*, 3rd ed., Thm 20.5). If $K\subset\mathbb C$ is compact and
  $\mathbb C\setminus K$ is connected, every function continuous on $K$ and holomorphic in ${\rm int}\,K$ is a uniform
  limit on $K$ of polynomials. *Arcs:* if $K$ is an arc (homeomorphic image of $[0,1]$), then ${\rm int}\,K=\varnothing$
  (invariance of domain) and $\mathbb C\setminus K$ is connected. (Alexander duality gives
  $\tilde H_0(S^2\setminus K)\cong\check H^1(K)=0$, since $K$ is contractible; removing $\infty$ from a connected open
  subset of $S^2$ keeps it connected.)
* **(S5) Kac–Rice** (Azaïs–Wschebor, *Level Sets and Extrema of Random Processes and Fields*, 2009, Thm 6.2, and Thm 6.4
  for the weighted version). Let $Z:\mathbb R^2\to\mathbb R^2$ be a Gaussian field with $C^1$ paths. Assume $Z(t)$ has a
  nondegenerate law for every $t$, and that a.s. there is no $t$ with $Z(t)=0$ and $\det Z'(t)=0$. Then for Borel $B$ and
  bounded continuous $g$,
  $\mathbb E\sum_{t\in B,Z(t)=0}g(Z'(t))=\int_B\mathbb E[|\det Z'(t)|\,g(Z'(t))\mid Z(t)=0]\,p_{Z(t)}(0)\,dt$.
* **(S6) Wiener's ergodic theorem for $\mathbb R^2$-flows** (N. Wiener, Duke Math. J. 5 (1939); M. E. Becker, Ann. Probab.
  9 (1981) 504–509). Let $(\tau_w)_{w\in\mathbb R^2}$ be measurable maps of a probability space $(X,\mathbf P)$ with
  $\tau_{w+w'}=\tau_w\tau_{w'}$, $(w,x)\mapsto\tau_wx$ jointly measurable, and $\mathbf P\circ\tau_w^{-1}=\mathbf P$. If
  $G\in L^1(\mathbf P)$, then $\frac1{\pi R^2}\int_{D_R}G(\tau_wx)\,dw\to\mathbb E[G\mid\mathcal I]$ a.s. as
  $R\to\infty$, where $\mathcal I$ is the invariant $\sigma$-algebra (trivial if the action is ergodic).
* **(S7) Polynomial density** (Janson, *Gaussian Hilbert Spaces*, 1997, Ch. II). Polynomials in the variables of a Gaussian
  Hilbert space $H$ are dense in $L^2(\Omega,\sigma(H),\mathbb P)$.
* **(S8) Wick formula for circular complex Gaussians** (e.g. Hough–Krishnapur–Peres–Virág, *Zeros of Gaussian Analytic
  Functions and Determinantal Point Processes*, §2.1). Let $(X_1,\dots,X_n,Y_1,\dots,Y_m)$ be a centred complex Gaussian
  vector all of whose pseudo-covariances $\mathbb E[\cdot\,\cdot]$ (without conjugation) vanish. Then
  $\mathbb E\prod X_i\prod\overline{Y_j}=0$ if $n\ne m$, and $=\sum_{\pi\in S_n}\prod_i\mathbb E X_i\overline{Y_{\pi(i)}}$
  if $n=m$.
* **(S9) Measure theory.** Analytic (Souslin) subsets of Polish spaces are universally measurable (Kechris, *Classical
  Descriptive Set Theory*, Thm 21.10). Fubini–Tonelli holds for the completion of a product of $\sigma$-finite measures
  (Folland, *Real Analysis*, 2nd ed., Thm 2.39): for a set $E$ in the completed product, a.e. section is measurable
  (completed factor measure) and $\mu(E)=\int\nu(E_y)\,d\lambda(y)$.

### 1.4 No escape and limit sets

**Lemma 1.1 (no escape) [proved].** Almost surely there is $k_0$ such that, for $k\ge k_0$, every gradient curve meeting
$Q(0,2^k)$ is contained in $Q(0,2^{k+1})$. In particular every orbit has bounded closure, and for every compact $K$ the
union of all orbits meeting $K$ is bounded.

*Proof.* Let $E_k$ be the event of NSV-1.3 with $R=2^k$. Then $\sum_k\Pr(E_k)\le\sum_kCe^{-c2^k}<\infty$, so by
Borel–Cantelli a.s. $E_k$ fails for $k\ge k_0$. Suppose an orbit meets $Q(0,2^k)$ at a point $p$ and also contains a point
$p'\notin Q(0,2^{k+1})$. The orbit arc between $p$ and $p'$ is a connected gradient curve, so it contains a sub-arc joining
$\partial Q(0,2^k)$ with $\partial Q(0,2^{k+1})$. That is the event $E_k$, a contradiction. $\square$

The direction of time plays no role, so this covers ascending (backward) curves as well.

**Lemma 1.2 (limit sets) [proved; deterministic].** Let $f\not\equiv0$ be entire, with ${\rm Crit}\,U$ discrete and every
orbit of bounded closure. Let $x$ be regular ($f(x)\ne0$, $F(x)\ne0$).
(a) The backward orbit exists for all $t\le0$, and $\varphi_t(x)\to p$ as $t\to-\infty$ for a critical point $p$, which is
a local maximum or a saddle.
(b) Forward, either $\varphi_t(x)$ converges to a zero of $f$ (possibly in finite time), or $\varphi_t(x)\to p$ as
$t\to+\infty$ for a critical point $p$, which is not a local maximum.

*Proof.* (a) For $t\le0$, $U(\varphi_tx)\ge U(x)>-\infty$. The set $K_x:=\overline{\{\varphi_tx\}}\cap\{U\ge U(x)\}$ is
compact and contained in $\mathbb C\setminus\mathcal Z_f$ ($U\to-\infty$ at zeros). $F$ is bounded on $K_x$, so the
backward solution exists for all $t\le0$. The $\alpha$-limit set $A$ is nonempty, compact, connected and invariant, and
$A\subset K_x$. $U(\varphi_tx)$ increases as $t\downarrow-\infty$ and is bounded above on $K_x$, so it has a limit $U^*$,
and $U\equiv U^*$ on $A$. If $y\in A$ had $F(y)\ne0$, then $U(\varphi_sy)<U^*$ for $s>0$, although $\varphi_sy\in A$; this
is impossible. Hence $A\subset{\rm Crit}\,U$, which is discrete, and connectedness gives $A=\{p\}$. Since there are no
minima, $p$ is a maximum or a saddle.
(b) Let $U_*=\lim U(\varphi_tx)$ as $t\uparrow T^+$ (maximal time). If $U_*>-\infty$, the argument of (a) gives $T^+=\infty$
and $\varphi_tx\to p\in{\rm Crit}$. If $p$ were a strict local maximum, then $U(\varphi_tx)<U(p)=U_*$ for large $t$
(points near $p$, other than $p$, have $U<U(p)$), whereas $U(\varphi_tx)>U_*$ always; contradiction. If $U_*=-\infty$, the
limit points of $\varphi_tx$ as $t\uparrow T^+$ form a connected set, being a nested intersection of compact connected sets
$\overline{\varphi([t,T^+))}$. This set lies in $\mathcal Z_f$ (on bounded sets $U$ is bounded below away from
$\mathcal Z_f$), which is discrete, so it is a single zero. $\square$

This agrees with NSV Lemma 7.3; the new information is the type of the endpoints. In particular, a branch of $W^s(s)$ has
$\alpha$-limit a maximum or a saddle $s'$, and in the latter case it is a saddle–saddle connection $s'\to s$. A branch of
$W^u(s)$ has $\omega$-limit a zero or a saddle $s'$, and in the latter case it is a connection $s\to s'$.

---

## 3. (A1′) No saddle–saddle connections: the coefficient–Fubini argument

(The section numbering skips 2. The densities, used only in A2′, are in §4.)

### 3.0 Set-up

Fix $N\ge0$ and an entire function $h$. Let $E_N:=\mathbb C^{N+1}\cong\mathbb R^{2N+2}$ with Lebesgue measure, and
$$p_\eta(z):=\sum_{k=0}^N\eta_k\frac{z^k}{\sqrt{k!}},\qquad f_\eta:=p_\eta+h,\qquad U_\eta=\log|f_\eta|-\tfrac12|z|^2,
\qquad F(\eta,z):=z-\overline{f_\eta'(z)/f_\eta(z)} .$$
$F$ is real-analytic on the open set $\mathcal O:=\{(\eta,z):f_\eta(z)\ne0\}$. For a real direction $q\in E_N$ put
$P_q:=p_q$. Every polynomial of degree $\le N$ equals $P_q$ for exactly one $q$ (namely $q_k=\sqrt{k!}\,\times$ the $k$-th
coefficient). Also $f_{\eta+\varepsilon q}=f_\eta+\varepsilon P_q$, and since
$\partial_\varepsilon\frac{(f+\varepsilon P)'}{f+\varepsilon P}\big|_0=\frac{P'f-Pf'}{f^2}=(P/f)'$,
$$\partial_qF(\eta,z)=-\overline{(P_q/f_\eta)'(z)} .\tag{3.1}$$
In the probabilistic application, $\eta=(\xi_0,\dots,\xi_N)$ and $h=h_\zeta=\sum_{k>N}\xi_kz^k/\sqrt{k!}$ with
$\zeta=(\xi_{N+1},\xi_{N+2},\dots)$.

**Definition 3.0 (the measure $\mu_\gamma$ and the functional $\Lambda_\gamma$).** Let $f\not\equiv0$ be entire, and let
$\gamma:\mathbb R\to\mathbb C$, $\dot\gamma=F(\gamma)$, be a saddle–saddle connection of $U_f$ from $s_1$ to $s_2$, both
nondegenerate. Put $K_\gamma:=\gamma(\mathbb R)\cup\{s_1,s_2\}$. Define a complex measure on $K_\gamma$ by
$\int\psi\,d\mu_\gamma:=\int_{\mathbb R}e^{-2t}\psi(\gamma(t))\dot\gamma(t)\,dt$ for $\psi\in C(K_\gamma)$, and for
polynomials $P$ define
$$\Lambda_\gamma(P):={\rm Im}\int\Big(\frac Pf\Big)'d\mu_\gamma
={\rm Im}\int_{-\infty}^\infty e^{-2t}\Big(\frac Pf\Big)'(\gamma(t))\,\dot\gamma(t)\,dt .$$
Shifting the time origin multiplies $\mu_\gamma$ and $\Lambda_\gamma$ by a positive constant, so whether
$\Lambda_\gamma(P)=0$ does not depend on the parametrisation.

**Lemma 3.1 [proved mod (S2)].** In the situation of Def. 3.0:
(a) $\bar\gamma:[-\infty,\infty]\to K_\gamma$ (with $\bar\gamma(-\infty)=s_1$, $\bar\gamma(\infty)=s_2$) is a homeomorphism.
So $K_\gamma$ is an arc, and $f\ne0$ on $K_\gamma$.
(b) There are $C<\infty$ and $\kappa>2$ with $|\dot\gamma(t)|\le Ce^{\kappa t}$ for $t\le0$, and $\dot\gamma$ is bounded.
Hence $\int e^{-2t}|\dot\gamma(t)|\,dt<\infty$, and $\mu_\gamma$ is a finite measure.

*Proof.* (a) $\gamma$ is injective ($U$ strictly decreases along it). Its limits $s_1\ne s_2$ are not on $\gamma(\mathbb R)$.
So $\bar\gamma$ is a continuous injection of a compact space into a Hausdorff space, hence a homeomorphism onto its image.
$U\ge U(s_2)>-\infty$ on $K_\gamma$, so $f\ne0$ there.
(b) By (S2) at $s_1$, for $t\le-T_0$ we have $\gamma(t)=w^u(u(t))$ with $\dot u=a(u)$, $a(0)=0$,
$a'(0)=\lambda_u=1+\rho_1>2$ by (1.1); here $a(u)=\langle F(w^u(u)),\partial_uw^u\rangle/|\partial_uw^u|^2$, and
$a'(0)=\lambda_u$ because $\partial_uw^u(0)$ is a $\lambda_u$-eigenvector. Fix $\kappa\in(2,\lambda_u)$ and $u_*>0$ with
$a(u)/u\ge\kappa$ for $0<|u|\le u_*$. Since $u(t)\to0$ as $t\to-\infty$, there is $t_*\le-T_0$ with $|u(t)|\le u_*$ for
$t\le t_*$. There $\frac{d}{dt}|u|\ge\kappa|u|$, so Grönwall backwards gives $|u(t)|\le u_*e^{\kappa(t-t_*)}$ for
$t\le t_*$. Also
$|\dot\gamma|=|F(w^u(u))|\le C|u|$, because $F(s_1)=0$ and $F\circ w^u$ is Lipschitz. Finally $\dot\gamma=F(\gamma)$ is
bounded on the compact set $K_\gamma\subset\mathbb C\setminus\mathcal Z_f$. $\square$

### 3.1 The chart of a connection and its splitting function

**Lemma 3.2 (chart) [proved mod (S1),(S2)].** Let $\eta_0\in E_N$. Let $\gamma_0$ be a connection of $U_{\eta_0}$ from the
nondegenerate saddle $s_1$ to the nondegenerate saddle $s_2$, with $x_0:=\gamma_0(0)$. Put $F_0:=F(\eta_0,x_0)$,
$n:=iF_0/|F_0|$, and $\Sigma:=\{x_0+\sigma n:|\sigma|<\sigma_0\}$. For $\sigma_0>0$ small there are a neighbourhood $W$ of
$\eta_0$, a radius $r>0$, $C^1$ functions $\sigma^u,\sigma^s:W\to(-\sigma_0,\sigma_0)$, and maps
$x^u:(-\infty,0]\times W\to\mathbb C$, $x^s:[0,\infty)\times W\to\mathbb C$ with the following properties.

* (a) For $\eta\in W$ and $i=1,2$, $F(\eta,\cdot)$ has exactly one zero $s_i(\eta)$ in $\bar D(s_i,r)$. It is a
  nondegenerate saddle of $U_\eta$, depends $C^1$ on $\eta$, and $f_\eta\ne0$ on $\bar D(s_i,r)$.
* (b) $t\mapsto x^u(t,\eta)$ is a solution of $\dot z=F(\eta,z)$ with $x^u(t,\eta)\to s_1(\eta)$ as $t\to-\infty$ and
  $x^u(0,\eta)=x_0+\sigma^u(\eta)n$. Likewise $x^s(t,\eta)\to s_2(\eta)$ as $t\to+\infty$ and
  $x^s(0,\eta)=x_0+\sigma^s(\eta)n$. At $\eta_0$, $x^u(\cdot,\eta_0)=\gamma_0|_{(-\infty,0]}$,
  $x^s(\cdot,\eta_0)=\gamma_0|_{[0,\infty)}$, and $\sigma^u(\eta_0)=\sigma^s(\eta_0)=0$. Write $b^+(\eta)$, $c^+(\eta)$
  for the orbits of $x^u(0,\eta)$, $x^s(0,\eta)$ (a branch of $W^u(s_1(\eta))$, resp. of $W^s(s_2(\eta))$).
* (c) For each $t$, $x^u(t,\cdot)$ and $x^s(t,\cdot)$ are $C^1$ on $W$. For $q\in E_N$, $y^u(t):=\partial_qx^u(t,\eta_0)$
  is bounded on $(-\infty,0]$ and $y^s(t):=\partial_qx^s(t,\eta_0)$ is bounded on $[0,\infty)$. Both solve
  $\dot y=D_zF(\eta_0,\gamma_0(t))\,y+\partial_qF(\eta_0,\gamma_0(t))$.
* (d) For $\eta\in W$, the orbit $b^+(\eta)$ meets $\Sigma$ only at $x^u(0,\eta)$, and $c^+(\eta)$ meets $\Sigma$ only at
  $x^s(0,\eta)$.

Consequently, **if $b^+(\eta)=c^+(\eta)$ then $\sigma^u(\eta)=\sigma^s(\eta)$.** We call $d:=\sigma^u-\sigma^s$ the
*splitting function*.

*Proof.* (a) $D_zF(\eta_0,s_i)=-{\rm Hess}\,U_{\eta_0}(s_i)$ is invertible (nondegeneracy). The implicit function theorem
gives a $C^1$ (real-analytic) family $s_i(\eta)$. Uniqueness in $\bar D(s_i,r)$ holds for small $r$ and $W$, because
$F(\eta,\cdot)$ is $C^1$-close to $F(\eta_0,\cdot)$, which is injective near $s_i$. The saddle property persists by
continuity of $|g_\eta'(s_i(\eta))|>1$, and $f_\eta\ne0$ near $s_i$ by continuity.

(b),(c), unstable side. Apply (S2) at $s_1$ with $k=3$; choose the sign of $u$ so that $\gamma_0$ is the orbit of
$w^u(u,\eta_0)$ for $u>0$. Fix $u_1\in(0,r_1)$ small, with $p_1:=w^u(u_1,\eta_0)=\gamma_0(-t_1)$, $t_1>0$. Let
$Y(t,\eta):=\varphi^\eta_t(w^u(u_1,\eta))$. By (S1) $Y$ is $C^1$ on its domain; this domain contains
$(-\infty,t_1+1]\times W$, after shrinking $W$, because the backward orbit stays in $W^u_{\rm loc}$. Then
$\Theta(t,\eta):={\rm Re}\big((Y(t,\eta)-x_0)\overline{F_0}\big)$ satisfies $\Theta(t_1,\eta_0)=0$ and
$\partial_t\Theta(t_1,\eta_0)=|F_0|^2>0$. The implicit function theorem gives a $C^1$ function $\tau$ with
$\tau(\eta_0)=t_1$ and $\Theta(\tau(\eta),\eta)=0$. Set $x^u(t,\eta):=Y(t+\tau(\eta),\eta)$ and
$\sigma^u(\eta):={\rm Re}\big((x^u(0,\eta)-x_0)\bar n\big)$; then $x^u(0,\eta)=x_0+\sigma^u(\eta)n$.

For $t+\tau(\eta)\le0$ we have $x^u(t,\eta)=w^u(u(t+\tau(\eta),\eta),\eta)$, where $u(\cdot,\eta)$ solves the
one-dimensional equation $\dot u=a(u,\eta)$, $u(0,\eta)=u_1$, on $W^u_{\rm loc}(\eta)$. Here
$a=\langle F(\eta,w^u),\partial_uw^u\rangle/|\partial_uw^u|^2$ is $C^2$, $a(0,\eta)=0$, $\partial_ua(0,\eta)=\lambda_u(\eta)$.
Shrinking $u_1$ and $W$, $\partial_ua\ge\lambda':=\frac12\lambda_u(\eta_0)>0$ for $|u|\le u_1$. Hence $|u(s,\eta)|\le
u_1e^{\lambda's}$ for $s\le0$, and $|\partial_\eta a(u,\eta)|\le C|u|$ (because $\partial_\eta a(0,\eta)=0$).
$v(s):=\partial_qu(s,\eta_0)$ solves $\dot v=A(s)v+B(s)$, $v(0)=0$, with $A=\partial_ua$, $B=\partial_qa$. Variation of
constants backwards gives $v(s)=-\int_s^0e^{-\int_s^{s'}A}B(s')\,ds'$, so
$|v(s)|\le\int_s^0e^{-\lambda'(s'-s)}Cu_1e^{\lambda's'}ds'=Cu_1|s|e^{\lambda's}\to0$ as $s\to-\infty$. Therefore
$\partial_qx^u=\partial_uw^u\,(a\,\partial_q\tau+v)+\partial_qw^u$ is bounded on $(-\infty,0]$. On compact time intervals
(S1) gives $C^1$ dependence and the variational equation. The stable side is identical, with $w^s$ and
$\partial_vb(0,\eta)=\lambda_s(\eta)<0$, forward in time.

(d) Choose $\delta>0$ and $t_\pm$ with $U_0(\gamma_0(t_-))=U_0(x_0)+2\delta$ and $U_0(\gamma_0(t_+))=U_0(x_0)-2\delta$,
where $U_0=U_{\eta_0}$. The arc $\gamma_0([t_-,t_+])$ is compact, embedded, and transversal to $\Sigma$ at $x_0$. For
$\sigma_0$ small it meets $\bar\Sigma$ only at $x_0$, and $|U_\eta-U_0(x_0)|<\delta$ on $\bar\Sigma$ for $\eta\in W$.
As $\eta\to\eta_0$, $x^u(\cdot,\eta)\to\gamma_0$ uniformly on $(-\infty,t_++1]$: by (S1) on compact intervals, and by the
representation through $w^u$ near $-\infty$. Hence for $t\le t_-$ (resp. $t\ge t_+$) we get
$U_\eta(x^u(t,\eta))>U_0(x_0)+\delta$ (resp. $<U_0(x_0)-\delta$), using monotonicity of $U_\eta$ along orbits. So
$b^+(\eta)$ can meet $\bar\Sigma$ only for $t\in(t_-,t_+)$. There $x^u(\cdot,\eta)$ is $C^1$-close to $\gamma_0$, which meets
$\bar\Sigma$ only at $t=0$, transversally; hence $b^+(\eta)$ meets $\Sigma$ exactly once. The same holds for $c^+(\eta)$.
If $b^+(\eta)=c^+(\eta)$, both $x^u(0,\eta)$ and $x^s(0,\eta)$ are points of this single orbit on $\Sigma$, so they
coincide. $\square$

**Lemma 3.3 (first variation of the splitting function) [proved mod (S1),(S2)].** In the setting of Lemma 3.2, for every
$q\in E_N$,
$$\partial_q d(\eta_0)=\frac{1}{|F_0|}\int_{-\infty}^{\infty}e^{-2t}\,F(\eta_0,\gamma_0(t))\wedge\partial_qF(\eta_0,\gamma_0(t))\,dt
=\frac{\Lambda_{\gamma_0}(P_q)}{|F_0|}. \tag{3.2}$$

*Proof.* Write $F(t):=F(\eta_0,\gamma_0(t))=\dot\gamma_0(t)$, $A(t):=D_zF(\eta_0,\gamma_0(t))$ (a real $2\times2$ matrix) and
$G(t):=\partial_qF(\eta_0,\gamma_0(t))$. Then $\dot F=AF$. For a $2\times2$ matrix,
$Av\wedge w+v\wedge Aw=({\rm tr}A)\,v\wedge w$, and ${\rm tr}A={\rm div}F=2$. So for $\Delta^{u}(t):=F(t)\wedge y^{u}(t)$,
Lemma 3.2(c) gives
$$\dot\Delta^u=AF\wedge y^u+F\wedge(Ay^u+G)=2\Delta^u+F\wedge G,\qquad\text{i.e.}\qquad
\frac{d}{dt}\big(e^{-2t}\Delta^u\big)=e^{-2t}F\wedge G .$$
The same holds for $\Delta^s:=F\wedge y^s$. By Lemma 3.1(b) and the boundedness of $y^u$,
$|e^{-2t}\Delta^u(t)|\le Ce^{(\kappa-2)t}\to0$ as $t\to-\infty$. Since $F$ and $y^s$ are bounded, $e^{-2t}\Delta^s(t)\to0$
as $t\to+\infty$. Integrating,
$$\Delta^u(0)=\int_{-\infty}^0e^{-2t}F\wedge G\,dt,\qquad \Delta^s(0)=-\int_0^\infty e^{-2t}F\wedge G\,dt .$$
The integrals converge absolutely: $|G|$ is bounded on the compact set $K_{\gamma_0}$ (it is a smooth function there), and
Lemma 3.1(b) applies. Next, $x^u(0,\eta)-x^s(0,\eta)=d(\eta)\,n$, so $y^u(0)-y^s(0)=(\partial_qd)\,n$. Since
$F_0\wedge n={\rm Im}(\overline{F_0}\,iF_0)/|F_0|=|F_0|$,
$$|F_0|\,\partial_qd(\eta_0)=F_0\wedge(y^u(0)-y^s(0))=\Delta^u(0)-\Delta^s(0)=\int_{\mathbb R}e^{-2t}F\wedge G\,dt.$$
Finally, by (3.1), $F\wedge G={\rm Im}\big(\overline{\dot\gamma_0}\cdot(-\overline{(P_q/f)'})\big)
={\rm Im}\big((P_q/f)'(\gamma_0)\,\dot\gamma_0\big)$, which gives the second form in (3.2). $\square$

*Numerical check [numerical].* `scratch_A2/melnikov_check.py` uses the symmetric toy
$f=((z-1)^2+0.09)((z+1)^2+0.09)$. The real segment from the saddle $0$ to the saddle $\approx1.001$ is a connection.
For $P\in\{1,\ i,\ iz,\ (1+2i)z^2\}$, formula (3.2) gives $0,\ 0.81964182,\ 1.28412246,\ 2.14025592$. Central finite
differences of the numerically computed splitting give $0,\ 0.81964182,\ 1.28412246,\ 2.14025592$ ($\varepsilon=10^{-5}$),
agreeing to 8 digits. $P=1$ (real) preserves the symmetry and hence the connection, so the zero is expected. This is
evidence for the sign and weight conventions, not part of the proof.

**Lemma 3.4 (gates) [proved].** In the setting of Lemma 3.2 there are points $g_1,g_2\in\gamma_0(\mathbb R)$ and $\varrho>0$
such that, after shrinking $W$, for every $\eta\in W$ the following hold.
(i) Every orbit with $\alpha$-limit $s_1(\eta)$ that meets $G_1:=D(g_1,\varrho)$ is $b^+(\eta)$.
(ii) Every orbit with $\omega$-limit $s_2(\eta)$ that meets $G_2:=D(g_2,\varrho)$ is $c^+(\eta)$.
The same then holds for every smaller disc containing $g_i$.

*Proof.* (i) By (S2), $W^u(s_1(\eta))\setminus\{s_1(\eta)\}=b^+(\eta)\cup b^-(\eta)$, where $b^\pm(\eta)$ is the orbit of
$w^u(\pm u,\eta)$ ($0<u<r_1$). An orbit with $\alpha$-limit $s_1(\eta)$ lies in $W^u(s_1(\eta))$, so it is $b^+$ or
$b^-$; we show $b^-(\eta)\cap G_1=\varnothing$. Fix $u_2\in(0,r_1)$. Then
$b^-(\eta)=\{w^u(u,\eta):-u_2\le u<0\}\cup\{\varphi^\eta_t(w^u(-u_2,\eta)):t>0\}$ (on $W^u_{\rm loc}$ the flow moves $u$ away
from $0$). Let $\kappa_2:=U_0(s_1)-U_0(w^u(-u_2,\eta_0))>0$. Choose $u_1'\in(0,u_2)$ so small that
$g_1:=w^u(u_1',\eta_0)$ has $U_0(s_1)-U_0(g_1)<\kappa_2/3$ (possible by continuity, since $g_1\to s_1$ as $u_1'\to0$).
On the second part of $b^-(\eta)$, $U_\eta<U_\eta(w^u(-u_2,\eta))<U_0(s_1)-\frac23\kappa_2$ for $\eta$ near $\eta_0$. On
$G_1$, $U_\eta>U_0(s_1)-\frac12\kappa_2$ if $\varrho$ and $W$ are small. The first part of $b^-(\eta)$ is a compact arc
depending continuously on $\eta$. At $\eta_0$ it does not contain $g_1$ (injectivity of $w^u(\cdot,\eta_0)$), so it stays
at distance $>2\varrho$ from $g_1$ for $\varrho$ and $W$ small. Hence $b^-(\eta)\cap G_1=\varnothing$.
(ii) Symmetric: on the ascending side $U$ increases away from $s_2$ along $W^s_{\rm loc}$, so the two parts of $c^-(\eta)$
are separated from $G_2$ by the level of $U$ and by distance, respectively. $\square$

### 3.2 Nondegeneracy via Mergelyan's theorem

**Lemma 3.5 (Mergelyan nondegeneracy) [proved].** Let $f\not\equiv0$ be entire, and let $\gamma$ be a saddle–saddle
connection of $U_f$ between nondegenerate saddles. Then $\Lambda_\gamma(P)\ne0$ for some polynomial $P$.

*Proof.* Suppose $\Lambda_\gamma(P)=0$ for all polynomials $P$. Replacing $P$ by $iP$ shows
$\int(P/f)'\,d\mu_\gamma=0$ for all $P$.

*Step 1: $\mu_\gamma$ annihilates all polynomials.* Let $q$ be a polynomial and $Q$ a polynomial with $Q'=q$. The function
$Qf$ is entire; let $P_n$ be its Taylor polynomials, so $P_n\to Qf$ locally uniformly on $\mathbb C$. Since $K_\gamma$ is a
compact subset of the open set $\mathbb C\setminus\mathcal Z_f$ (Lemma 3.1(a)), $P_n/f\to Q$ uniformly on a compact
neighbourhood of $K_\gamma$. By Cauchy's estimates, $(P_n/f)'\to Q'=q$ uniformly on $K_\gamma$. As $\mu_\gamma$ is finite
(Lemma 3.1(b)), $\int q\,d\mu_\gamma=\lim_n\int(P_n/f)'\,d\mu_\gamma=0$.

*Step 2: $\mu_\gamma=0$.* $K_\gamma$ is an arc (Lemma 3.1(a)), so ${\rm int}\,K_\gamma=\varnothing$ and
$\mathbb C\setminus K_\gamma$ is connected (S4). By Mergelyan's theorem, polynomials are dense in $C(K_\gamma)$. So
$\int\psi\,d\mu_\gamma=0$ for every $\psi\in C(K_\gamma)$, and $\mu_\gamma=0$ by the uniqueness part of the Riesz
representation theorem.

*Step 3: contradiction.* $\mu_\gamma=\bar\gamma_*\nu$, where $\nu=e^{-2t}\dot\gamma(t)\,dt$ is the complex measure on
$[-\infty,\infty]$ (no mass at $\pm\infty$). Since $\bar\gamma$ is a homeomorphism (Lemma 3.1(a)),
$\nu=(\bar\gamma^{-1})_*\mu_\gamma=0$. But $\nu$ has the continuous density $e^{-2t}\dot\gamma(t)$, which never vanishes
($\dot\gamma=F(\gamma)\ne0$ on regular points). Contradiction. $\square$

*Remark 3.5′ (why not $\xi_0$ alone).* With $N=0$ the admissible directions are $P=q_0\in\mathbb C$, and
$\Lambda_\gamma(q_0)={\rm Im}\big(q_0\int(1/f)'d\mu_\gamma\big)$. So $c=\xi_0$ alone detects $\gamma$ iff
$\int e^{-2t}(f'/f^2)(\gamma)\dot\gamma\,dt\ne0$. I see no reason why this complex number cannot vanish for some
connection, and the same applies to $(\xi_0,\xi_1)$. Lemma 3.5 removes the issue by allowing $N=N(\gamma)$. The countable
union over $N$ costs nothing in the Fubini step. (In the numerical toy, $P=i$ already suffices.) When $N=0$ does suffice,
the proof below shows that the bad $c$-set lies in countably many $C^1$ curves of the $c$-plane, which is the picture
suggested in the task. Those curves are in fact real-analytic, by the analytic version of (S2), but this is not needed.

### 3.3 Deterministic nullity in coefficient space

**Proposition 3.6 [proved].** For an entire $h$ and $N\ge0$, let $Z_N(h)$ be the set of $\eta\in E_N$ such that
$f_\eta\not\equiv0$ and $U_\eta$ has a saddle–saddle connection $\gamma$ between nondegenerate saddles with
$\Lambda_\gamma(P)\ne0$ for some polynomial $P$ of degree $\le N$. Then $Z_N(h)$ is contained in a Lebesgue-null Borel
subset of $E_N$.

*Proof.* *Labels.* Let $\mathcal L$ be the countable set of tuples $\ell=(\beta,D_1,D_2,G_1,G_2)$ such that $\beta\subset E_N$
is an open ball with centre in $(\mathbb Q[i])^{N+1}$ and rational radius, and $D_1,D_2,G_1,G_2\subset\mathbb C$ are open
discs with centres in $\mathbb Q[i]$ and rational radii. For $\ell\in\mathcal L$, let $A_\ell$ be the set of $\eta\in\beta$
such that $U_\eta$ has a saddle–saddle connection whose $\alpha$-limit is a critical point in $D_1$, whose $\omega$-limit
is a critical point in $D_2$, and whose orbit meets both $G_1$ and $G_2$. $A_\ell$ depends only on $\ell$.

*Claim.* Every $\eta_0\in Z_N(h)$ lies in some $A_\ell$ that is contained in a Lebesgue-null Borel set.

Granting the claim, let $\mathcal L^*\subset\mathcal L$ be the labels with $A_\ell\subset\mathcal N_\ell$, $\mathcal N_\ell$
Borel and null. Then $Z_N(h)\subset\bigcup_{\ell\in\mathcal L^*}\mathcal N_\ell$, a countable union of null Borel sets.

*Proof of the claim.* Take $\gamma_0$ (from $s_1$ to $s_2$) and $P_0=P_{q_0}$ with $\Lambda_{\gamma_0}(P_0)\ne0$,
$\deg P_0\le N$. Let $W$, $r$ and $d=\sigma^u-\sigma^s$ be given by Lemma 3.2. By Lemma 3.3,
$\partial_{q_0}d(\eta_0)=\Lambda_{\gamma_0}(P_0)/|F_0|\ne0$. Shrink $W$ so that Lemma 3.4 holds and $\nabla d\ne0$ on $W$
($d\in C^1$). Choose rational discs $D_i$ with $s_i\in D_i\subset D(s_i,r)$, rational discs $G_i'$ with
$g_i\in G_i'\subset G_i$ (from Lemma 3.4), and a rational ball $\beta\ni\eta_0$ with $\bar\beta\subset W$ and
$s_i(\eta)\in D_i$ for all $\eta\in\beta$. Put $\ell:=(\beta,D_1,D_2,G_1',G_2')$. Then $\eta_0\in A_\ell$, as witnessed by
$\gamma_0$, which passes through $g_1$ and $g_2$.

Let $\eta\in A_\ell$ and let $O$ be a connection as in the definition of $A_\ell$. Its $\alpha$-limit is a zero of
$F(\eta,\cdot)$ in $D_1\subset D(s_1,r)$, hence equal to $s_1(\eta)$ by Lemma 3.2(a); similarly its $\omega$-limit is
$s_2(\eta)$. Since $O$ meets $G_1'\subset G_1$ and $G_2'\subset G_2$, Lemma 3.4 gives $O=b^+(\eta)=c^+(\eta)$, so
$d(\eta)=0$ by Lemma 3.2. Thus $A_\ell\subset H:=\{\eta\in\beta:d(\eta)=0\}$.

$H$ is relatively closed in $\beta$, hence Borel. Since $\nabla d\ne0$ on $\beta$, the implicit function theorem shows that
every point of $H$ has a neighbourhood in which $H$ is the graph of a $C^1$ function of $2N+1$ real variables. Such a graph
is Lebesgue-null by Fubini, and countably many such neighbourhoods cover $H$ (Lindelöf). So $H$ is null. $\square$

### 3.4 Fubini over $(\xi_0,\dots,\xi_N)$

Let $\Omega_e:=\{\xi\in\mathbb C^{\mathbb N}:\sum_k|\xi_k|R^k/\sqrt{k!}<\infty\ \forall R\}$. It is a Borel subset of the
Polish space $\mathbb C^{\mathbb N}$ and has full measure ($|\xi_k|=O(\sqrt{\log k})$ a.s. by Borel–Cantelli). For
$\xi\in\Omega_e$, $f_\xi$ is entire. For $N\ge0$ write $\xi=(\eta,\zeta)$ with $\eta=(\xi_0,\dots,\xi_N)\in E_N$, so that
$f_\xi=p_\eta+h_\zeta$. The coefficients are independent, so the law of $\xi$ is $\gamma_N\otimes\mathbf P_{\rm tail}$,
where $\gamma_N(d\eta)=\pi^{-N-1}e^{-|\eta|^2}d\eta$ is absolutely continuous with respect to Lebesgue measure on $E_N$.

**Lemma 3.7 (reduction) [proved].** Let $\mathbf B$ be the set of $\xi\in\Omega_e$ for which $U_{f_\xi}$ has a
saddle–saddle connection. Let ${\rm Deg}$ be the set of $\xi$ for which some critical point is degenerate, and let
$\mathbf B_N$ be the set of $\xi\in\Omega_e$ with $f_\xi\not\equiv0$ for which $U_{f_\xi}$ has a connection $\gamma$
between nondegenerate saddles with $\Lambda_\gamma(P)\ne0$ for some $P$ of degree $\le N$. Then
$\mathbf B\subset{\rm Deg}\cup\bigcup_{N\ge0}\mathbf B_N$, and for every tail $\zeta$ with $h_\zeta$ entire, the section
$(\mathbf B_N)_\zeta=\{\eta:(\eta,\zeta)\in\mathbf B_N\}$ equals $Z_N(h_\zeta)$.

*Proof.* If $\xi\in\mathbf B\setminus{\rm Deg}$, the connection is between nondegenerate saddles. By Lemma 3.5 some
polynomial $P$ has $\Lambda_\gamma(P)\ne0$; take $N\ge\deg P$. The statement about sections is the definition of $Z_N$.
$\square$

**Theorem 3.8 (A1′) [proved mod Lemma 3.9].** Almost surely, $U$ has no saddle–saddle connection.

*Proof.* $\Pr({\rm Deg})=0$ by NSV-7.2. Fix $N$. By Lemma 3.9, $\mathbf B_N$ lies in the completion of
$\gamma_N\otimes\mathbf P_{\rm tail}$, so by Fubini–Tonelli (S9)
$\Pr(\mathbf B_N)=\int\gamma_N\big((\mathbf B_N)_\zeta\big)\,d\mathbf P_{\rm tail}(\zeta)$. For $\mathbf P_{\rm tail}$-a.e.
$\zeta$, $h_\zeta$ is entire and $(\mathbf B_N)_\zeta=Z_N(h_\zeta)$ is contained in a Lebesgue-null set (Lemma 3.7,
Prop. 3.6). Since $\gamma_N\ll{\rm Leb}$, the integrand is $0$, so $\Pr(\mathbf B_N)=0$. By Lemma 3.7, $\mathbf B$ is
contained in the null set ${\rm Deg}\cup\bigcup_N\mathbf B_N$. $\square$

The only probabilistic input is that $(\xi_0,\dots,\xi_N)$ has a Lebesgue-absolutely-continuous law independent of
$(\xi_{N+1},\dots)$. This is the NSV Lemma 7.2 mechanism, extended to finitely many coefficients; no quasi-invariance
under shifts by kernel functions is used.

**Lemma 3.9 (measurability) [proved; routine, sketched].** $\mathbf B_N$ is an analytic subset of the standard Borel
space $\Omega_e$, hence universally measurable (S9). (By the same argument, so are $\mathbf B$ and all events and random
variables of §6.)

*Sketch.* The map $\xi\mapsto f_\xi$, $\Omega_e\to H(\mathbb C)$ (compact-open topology; Polish) is Borel: it is the
pointwise limit of the continuous maps $\xi\mapsto\sum_{k\le n}\xi_kz^k/\sqrt{k!}$. Let $\mathcal C$ be the set of
$(g,s_1,s_2,x,q)\in H(\mathbb C)\times\mathbb C^3\times E_N$ such that:

1. $g(s_i)\ne0$, $\Phi_g(s_i)=0$ and $|(g'/g)'(s_i)|>1$;
2. $g(x)\ne0$ and $F_g(x)\ne0$;
3. the maximal solution $\varphi^g_t(x)$ exists for all rational $t$ (hence all real $t$), tends to $s_1$ as $t\to-\infty$
   and to $s_2$ as $t\to+\infty$;
4. ${\rm Im}\int_{\mathbb R}e^{-2t}(P_q/g)'(\varphi^g_tx)\,F_g(\varphi^g_tx)\,dt\ne0$.

The flow $(g,t,x)\mapsto\varphi^g_t(x)$ is continuous on its open domain, because $F_g$ depends continuously on $g$ in
$C^1$ on compact subsets of $\{(g,z):g(z)\ne0\}$. Conditions 1–3 are therefore countable Boolean combinations of open and
closed conditions (e.g. "$\to s_2$" is $\bigcap_j\bigcup_T\bigcap_{t\in\mathbb Q,t\ge T}\{|\varphi^g_tx-s_2|<1/j\}$).
Under 1–3 the integral in 4 converges absolutely (Lemma 3.1) and is the limit of the integrals over $[-n,n]$, each
continuous where defined. So $\mathcal C$ is Borel. Since $\Lambda_\gamma(P_q)$ is the integral in 4 for the
parametrisation with $\gamma(0)=x$, $\mathbf B_N$ is the projection to $\Omega_e$ of the Borel set
$\{(\xi,s_1,s_2,x,q):(f_\xi,s_1,s_2,x,q)\in\mathcal C\}$. $\square$

**Corollary 3.10 (separatrix endpoints) [proved].** Almost surely, for every saddle $s$ of $U$:
(i) each of the two descending separatrices of $s$ terminates at a zero of $f$;
(ii) each of the two ascending separatrices of $s$ emanates from a local maximum of $U$ (it cannot come from infinity, nor
from another saddle).
Moreover $S(a)<\infty$ for every zero $a$ and $\deg(m)<\infty$ for every local maximum $m$.

*Proof.* Work on the intersection of the a.s. events of NSV-7.2, Lemma 1.1 and Theorem 3.8, and apply Lemma 1.2 with the
remark after it. A branch of $W^s(s)$ has $\alpha$-limit a maximum or a saddle, and the latter would be a connection.
A branch of $W^u(s)$ has $\omega$-limit a zero or a saddle, and the latter is excluded likewise. Finiteness of $S(a)$:
the saddles counted lie in $\overline{B(a)}$, which is bounded (Lemma 1.1), and ${\rm Crit}$ is discrete. Finiteness of
$\deg(m)$: the ascending separatrices from $m$ meet a small disc around $m$, so by Lemma 1.1 they lie in a bounded set,
which contains finitely many saddles. $\square$

So the claim "ascending separatrices end at local maxima" needs exactly two inputs: no escape (Lemma 1.1, from NSV-1.3)
and no saddle–saddle connections (Theorem 3.8). It is equivalent to Theorem 3.8 once no-escape is known.

---

## 4. Intensities (Kac–Rice) [proved]

**Proposition 4.1.** For every Borel $B\subset\mathbb C$:
$\mathbb E\#({\rm Sad}\cap B)=\frac{4}{3\pi}|B|$, $\mathbb E\#({\rm Max}\cap B)=\frac1{3\pi}|B|$, and
$\mathbb E\#(\mathcal Z\cap B)=\frac1\pi|B|$.

*Proof.* $\Phi=f'-\bar zf$ is a $C^\infty$ Gaussian field $\mathbb R^2\to\mathbb R^2$; its real and imaginary parts are
jointly Gaussian, being real-linear functionals of the $\xi_k$. A.s. ${\rm Crit}\,U=\Phi^{-1}(0)$: if $\Phi(z)=0$ and
$f(z)=0$, then $f'(z)=0$, which would be a double zero.

*Hypotheses of (S5).* The definition of $T_w$ gives $\Phi_{T_wf}(z)=\Phi_f(w+z)e^{-z\bar w-|w|^2/2}$. So
$\Phi_f(w)=e^{|w|^2/2}\,\Phi_{T_wf}(0)=e^{|w|^2/2}(T_wf)'(0)$, and $(T_wf)'(0)$ is standard complex Gaussian (NSV-2); the
law is nondegenerate. Degenerate zeros of $\Phi$ a.s. do not exist: by (1.2), $\det D\Phi=-|f|^2\det{\rm Hess}\,U\ne0$ at
critical points (NSV-7.2).

*Saddles only.* Take continuous $0\le g_k\uparrow\mathbf 1\{\det>0\}$, e.g. $g_k(M)=\min(1,k(\det M)_+)$, and apply (S5)
with weight $g_k(D\Phi)$. Let $k\to\infty$ by monotone convergence on both sides (there are no zeros with $\det D\Phi=0$).
This gives $\mathbb E\#({\rm Sad}\cap B)=\int_B\mathbb E[(\det D\Phi(w))_+\mid\Phi(w)=0]\,p_{\Phi(w)}(0)\,dw$, using (1.2):
saddle $\iff\det D\Phi>0$. Maxima are handled the same way with $(\det)_-$.

*The integrand is constant.* Let $m(z):=e^{z\bar w+|w|^2/2}$, so $\Phi_f(w+z)=m(z)\Phi_{T_wf}(z)$. Then
$p_{\Phi_f(w)}(0)=|m(0)|^{-2}p_{\Phi_{T_wf}(0)}(0)$. On $\{\Phi_f(w)=0\}$ we have $D\Phi_f(w)=m(0)\,D\Phi_{T_wf}(0)$ (the
term $(Dm)\Phi$ vanishes), so $\det D\Phi_f(w)=|m(0)|^2\det D\Phi_{T_wf}(0)$, with the same sign. As $T_wf$ is a GEF, the
integrand at $w$ equals the integrand at $0$.

*At $0$.* $\Phi(0)=\xi_1$, $\partial\Phi(0)=f''(0)=\sqrt2\,\xi_2$, $\bar\partial\Phi(0)=-f(0)=-\xi_0$. Hence
$\det D\Phi(0)=|\partial\Phi|^2-|\bar\partial\Phi|^2=2|\xi_2|^2-|\xi_0|^2$ (re-checked symbolically,
`scratch_A2/kacrice_check.py`). Since $(\xi_0,\xi_2)$ is independent of $\xi_1$, conditioning is trivial, and
$p_{\xi_1}(0)=1/\pi$. With $E_0,E_2$ i.i.d. Exp(1) and $X=2E_2-E_0$:
$\mathbb EX_+=\int_0^\infty(2a-1+e^{-2a})e^{-a}da=\frac43$ and $\mathbb EX_-=\int_0^\infty(b-2+2e^{-b/2})e^{-b}db=\frac13$.
So the intensities are $\frac4{3\pi}$ and $\frac1{3\pi}$.

*Zeros.* Apply the same formula to $f$ (holomorphic, $\det Df=|f'|^2$):
$\mathbb E[|f'(0)|^2\mid f(0)=0]\,p_{f(0)}(0)=\mathbb E|\xi_1|^2/\pi=1/\pi$, constant in $w$ by the same $T_w$ argument
(this is the classical Edelman–Kostlan / Sodin–Tsirelson value).

*Checks.* Euler: $\frac1\pi-\frac4{3\pi}+\frac1{3\pi}=0$. Maxima of $U$ are the maxima of $|f|^2e^{-|z|^2}=e^{2U}$, in
agreement with Abreu (J. Fourier Anal. Appl. 28 (2022), arXiv:2210.06721) and Haimi–Koliander–Romero (2022), as quoted in
NOTE. $\square$

---

## 5. Mixing of the translation action [proved]

*The dynamical system.* Let $H_*:=H(\mathbb C)\setminus\{0\}$, with $S^1$ acting by multiplication, and $X:=H_*/S^1$.
The metric $d(g_1,g_2)=\sum_j2^{-j}\min(1,\max_{|z|\le j}|g_1-g_2|)$ is complete and $S^1$-invariant; the quotient metric
$\bar d([g_1],[g_2])=\min_\theta d(e^{i\theta}g_1,g_2)$ makes $X$ Polish. Put $\tau_w[g]:=[T_wg]$. This is well defined,
$\tau_{w+w'}=\tau_w\tau_{w'}$ (the phase in NSV-2 disappears), and $(w,[g])\mapsto\tau_w[g]$ is continuous. The law
$\mathbf P$ of $[f]$ is $\tau$-invariant (NSV-2). Moreover $U_{[g]}=\log|g|-\frac12|z|^2$ depends only on $[g]$, and
$U_{\tau_w[g]}=U_{[g]}(\cdot+w)$ (NSV-2). All objects of §6 (zeros, critical points, separatrices, basins, $S$, $\deg$)
are functions of $U$, and translating them by $-w$ corresponds to applying $\tau_w$.

**Proposition 5.1.** For all $G_1,G_2\in L^2(X,\mathbf P)$, $\mathbb E[G_1\cdot G_2\circ\tau_w]\to\mathbb EG_1\,\mathbb EG_2$
as $|w|\to\infty$. In particular $(\tau_w)$ is ergodic.

*Proof.* *Step 1: invariant monomials.* Let $G_1[g]=\prod_{i\le p}g(z_i)\overline{g(z_i')}$ and
$G_2[g]=\prod_{k\le m}g(u_k)\overline{g(u_k')}$; both are $S^1$-invariant, hence functions on $X$. Then
$\mathbb E[G_1\cdot G_2\circ\tau_w]=\mathbb E\big[\prod_if(z_i)\overline{f(z_i')}\prod_kT_wf(u_k)\overline{T_wf(u_k')}\big]$.
All entries are complex-linear functionals of the $\xi_j$, so all pseudo-covariances vanish, and (S8) expresses the
expectation as a sum over bijections between unbarred and barred factors of products of covariances.

Covariances within a group do not depend on $w$ ($T_wf$ is a GEF, with covariance $e^{u\bar u'}$). Cross covariances
satisfy
$$\big|\mathbb Ef(z)\overline{T_wf(u)}\big|=\big|e^{z(\bar w+\bar u)}e^{-w\bar u-|w|^2/2}\big|
\le e^{|w|(|z|+|u|)+|z||u|-|w|^2/2}\xrightarrow[|w|\to\infty]{}0,$$
and they are bounded uniformly in $w$ by $e^{|z||u|+(|z|+|u|)^2/2}$ (the same for $\mathbb ET_wf(u)\overline{f(z)}$).
The bijections that preserve the two groups contribute $\mathbb EG_1\cdot\mathbb EG_2$ (by (S8) for $G_1$ and $G_2$
separately, and $T_wf\overset{d}{=}f$). Every other bijection contains a cross factor, which tends to $0$, while the
remaining factors are bounded. By bilinearity, the convergence holds on the span $\mathcal P$ of such monomials.

*Step 2: $\mathcal P$ is dense in $L^2(X,\mathbf P)$.* The Borel $\sigma$-algebra of $H(\mathbb C)$ is generated by the
evaluations $g\mapsto g(z)$, $z\in\mathbb Q[i]$: indeed $d(g,g_0)$ is a function of these evaluations (the maxima can be
taken over $\mathbb Q[i]$), and $H(\mathbb C)$ is separable. These evaluations, together with their real and imaginary
parts, lie in the Gaussian Hilbert space of $f$. Given $G\in L^2(X,\mathbf P)$, let $\hat G:=G\circ\pi$ ($\pi:H_*\to X$).
By (S7) there are polynomials $Q_n$ in finitely many $g(z),\overline{g(z)}$ with $Q_n\to\hat G$ in $L^2$ of the GEF law.
The averaging operator $(\mathcal AQ)(g)=\frac1{2\pi}\int_0^{2\pi}Q(e^{i\theta}g)\,d\theta$ is an $L^2$-contraction
(Jensen, and rotation invariance of the law). It fixes $\hat G$, and it maps a monomial with $p$ unbarred and $p'$ barred
factors to $\delta_{pp'}$ times itself. Hence $\mathcal AQ_n\in\mathcal P\circ\pi$ and
$\|\mathcal AQ_n-\hat G\|\le\|Q_n-\hat G\|\to0$.

*Step 3: extension.* For $G_i^\varepsilon\in\mathcal P$ with $\|G_i-G_i^\varepsilon\|_2<\varepsilon$,
$|\mathbb E[G_1G_2\circ\tau_w]-\mathbb E[G_1^\varepsilon G_2^\varepsilon\circ\tau_w]|
\le\|G_1-G_1^\varepsilon\|\,\|G_2\|+\|G_1^\varepsilon\|\,\|G_2-G_2^\varepsilon\|$, using $\|G\circ\tau_w\|=\|G\|$.
Ergodicity: if $\tau_w^{-1}A=A$ for all $w$, then $\mathbf P(A)=\mathbf P(A\cap\tau_w^{-1}A)\to\mathbf P(A)^2$. $\square$

*Remark.* NSV's almost independence theorem (Thm 3.1) would give the same conclusion; the Wick computation is shorter.

---

## 6. (A2′) $\mathbb E S(a_0)=8/3$ and $\mathbb E^0_{\max}\deg=8$ via spatial ergodic averages

Throughout, $\Omega^*$ denotes the a.s. event on which the following all hold: NSV-1.1; NSV-7.2; all zeros are simple;
Lemma 1.1; Theorem 3.8; Lemma 6.2 below; and the a.s. conclusions of the ergodic theorem used in Theorem 6.4. On
$\Omega^*$, Cor. 3.10 applies.

**Definition 6.0 (Palm expectation of a mark).** For a stationary point process of intensity $\lambda\in(0,\infty)$ with
nonnegative marks $M$, set $\mathbb E^0[M]:=(\lambda|A|)^{-1}\,\mathbb E\sum_{p\in A}M(p)$ for Borel $A$ with
$0<|A|<\infty$. This is independent of $A$ as soon as the translation-invariant measure $A\mapsto\mathbb E\sum_{p\in A}M(p)$
is finite on bounded sets; it is then a multiple of Lebesgue measure. We write $\mathbb E^0_{\mathcal Z}S$ for the marks
$S$ on $\mathcal Z$ ($\lambda=1/\pi$) and $\mathbb E^0_{\max}\deg$ for the marks $\deg$ on ${\rm Max}$
($\lambda=1/(3\pi)$). This is the Campbell definition only; no further Palm calculus is used.

**Lemma 6.0 (ergodic theorem for stationary random measures) [proved from (S6) and Prop. 5.1].** Let $\nu$ be a locally
finite random measure on $\mathbb C$, measurable as a function of $x=[g]\in X$, with $\nu_{\tau_wx}(A)=\nu_x(A+w)$. If
$\mathbb E\nu(D_1)<\infty$, then a.s. $\nu(D_r)/(\pi r^2)\to\mathbb E\nu(D_1)/\pi$ as $r\to\infty$ ($r$ real).

*Proof.* Let $G:=\nu(D_1)\in L^1$. By Tonelli,
$\int_{D_R}G(\tau_wx)\,dw=\int_{D_R}\nu_x(D(w,1))\,dw=\int|D(y,1)\cap D_R|\,d\nu_x(y)$, which lies in
$[\pi\nu_x(D_{R-1}),\pi\nu_x(D_{R+1})]$. By (S6) and ergodicity, $\frac1{\pi R^2}\int_{D_R}G\circ\tau_w\,dw\to\mathbb EG$
a.s. Hence $\limsup_r\nu(D_r)/r^2\le\mathbb EG\le\liminf_r\nu(D_r)/r^2$, using $(R\pm1)^2/R^2\to1$. $\square$

**Lemma 6.1 (separatrices lie in basin closures) [proved].** On $\Omega^*$, let $s$ be a saddle whose descending
separatrices $b_\pm$ terminate at the zeros $a_\pm$ (possibly $a_+=a_-$).
(i) $b_\pm\subset B(a_\pm)$, so $s,a_\pm\in\overline{B(a_\pm)}$ and $|s-a_\pm|\le{\rm diam}\,B(a_\pm)$.
(ii) Every ascending separatrix $c$ of $s$ satisfies $c\subset\overline{B(a_+)}\cup\overline{B(a_-)}$. Hence the maximum
$m$ from which $c$ emanates lies in $\overline{B(a_\epsilon)}$ for some $\epsilon\in\{+,-\}$, and
$|m-s|\le{\rm diam}\,B(a_\epsilon)$.

*Proof.* (i) Points of $b_\pm$ are regular and flow to $a_\pm$, so they lie in $B(a_\pm)$; $s$ and $a_\pm$ are limits of
points of $b_\pm$.
(ii) Let $x\in c$, and choose $T$ with $\varphi_Tx$ in a Hartman–Grobman neighbourhood $V$ of $s$ (S3). Let
$h:V\to(-1,1)^2$ conjugate the flow to $\dot u=\lambda_uu$, $\dot v=\lambda_sv$, with $W^s_{\rm loc}=\{u=0\}$ and
$W^u_{\rm loc}=\{v=0\}$. Then $e_\pm:=h^{-1}(\pm\frac12,0)\in b_\pm\subset B(a_\pm)$. Basins are open (NSV-1.1), so
$h^{-1}(D((\pm\frac12,0),\varepsilon))\subset B(a_\pm)$ for some $\varepsilon>0$. In the model, the orbit of $(u_0,v_0)$
with $0<|u_0|$ small and $|v_0|<1$ reaches $\{u=\pm\frac12\}$ (sign of $u_0$) at height
$v_0(2|u_0|)^{|\lambda_s|/\lambda_u}$, which is $<\varepsilon$ for $|u_0|$ small. Take $y$ close to $x$ with
$y\notin W^s(s)$; such $y$ exist arbitrarily close to $x$, because $W^s(s)$ is a union of two curves and a point. Then
$h(\varphi_Ty)=(u_0,v_0')$ with $u_0\ne0$ small, so the orbit of $y$ enters $B(a_+)\cup B(a_-)$, and hence
$y\in B(a_+)\cup B(a_-)$ (basins are unions of orbits). Thus $x\in\overline{B(a_+)\cup B(a_-)}$. Finally,
$m\in\bar c\subset\overline{B(a_+)}\cup\overline{B(a_-)}$, and $s$ lies in both closures by (i). $\square$

**Lemma 6.2 (diameter control) [proved from NSV-1.1, NSV-1.2].** Almost surely there is $R_0$ such that for every real
$R\ge R_0$, every basin meeting $D_{3R}$ has diameter $\le\ell(R):=(\log(R+1))^2$.

*Proof.* For an integer $R\ge6$ put $D:=(\log R)^2$ (so $D\ge e$), and let $N_{R,k}$ ($k\ge0$) be the number of basins meeting $D_{3R}$
with $2^kD<{\rm diam}\le2^{k+1}D$. Each such basin lies in $D_{3R+2^{k+1}D}$. The basins are disjoint with area $\pi$,
and $B_z$ is that basin for every $z$ in it. So on the event of NSV-1.1,
$$\pi N_{R,k}\le\int_{D_{3R+2^{k+1}D}}\mathbf 1\{{\rm diam}\,B_z>2^kD\}\,dz .$$
By Tonelli and NSV-1.2, and since $\log(2^kD)\ge1$,
$\mathbb EN_{R,k}\le(3R+2^{k+1}D)^2\,Ce^{-c2^kD}\le C(18R^2+8\cdot4^kD^2)e^{-c2^kD}$. For $D\ge1$,
$\sum_{k\ge0}4^ke^{-c2^kD}\le e^{-cD}\sum_k4^ke^{-c(2^k-1)}=C'e^{-cD}$. Hence the number $N_R$ of basins meeting $D_{3R}$
with diameter $>D$ satisfies $\mathbb EN_R\le C''(R^2+D^2)e^{-cD}\le C'''R^2e^{-c(\log R)^2}$, which is summable over
$R\in\mathbb N$. By Borel–Cantelli, a.s. $N_R=0$ for all integers $R\ge R_0$. For real $R\ge R_0$, a basin meeting $D_{3R}$
meets $D_{3\lceil R\rceil}$, so its diameter is $\le(\log\lceil R\rceil)^2\le\ell(R)$. $\square$

**Lemma 6.3 (incidence counting with boundary terms) [proved; deterministic on $\Omega^*$].** Let $R\ge R_0$ with
$\ell:=\ell(R)<R/2$. For $\rho>0$ let $n_\rho:=\#\big({\rm Sad}\cap\{R-\rho\le|z|\le R+\rho\}\big)$. Define $\phi(z):=S(a_z)$
for $z\in\bigcup_aB(a)$ and $\phi:=0$ elsewhere (a null set). Then
$$\text{(a)}\ \Big|\sum_{a\in\mathcal Z\cap D_R}S(a)-2\#({\rm Sad}\cap D_R)\Big|\le2n_\ell,\qquad
\text{(b)}\ \Big|\sum_{m\in{\rm Max}\cap D_R}\deg(m)-2\#({\rm Sad}\cap D_R)\Big|\le2n_\ell,$$
$$\text{(c)}\ \Big|\int_{D_R}\phi(z)\,dz-\pi\sum_{a\in\mathcal Z\cap D_R}S(a)\Big|\le2\pi\,n_{2\ell}.$$

*Proof.* Let $I_d$ be the set of pairs $(s,b)$ with $s$ a saddle and $b$ a descending branch of $s$; by Cor. 3.10, $b$ has an
endpoint $e(s,b)\in\mathcal Z$. Let $I_a$ be the set of pairs $(s,c)$ with $c$ an ascending branch; $c$ emanates from a
maximum $e'(s,c)$. Each saddle contributes exactly two pairs to $I_d$ and two to $I_a$.

(a) $\sum_{a\in D_R}S(a)=\#\{(s,b)\in I_d:e(s,b)\in D_R\}$ and $2\#({\rm Sad}\cap D_R)=\#\{(s,b)\in I_d:s\in D_R\}$. The
difference is at most the number of pairs with exactly one of $s$, $a:=e(s,b)$ in $D_R$. For such a pair,
$s,a\in\overline{B(a)}$ (Lemma 6.1(i)), and one of them lies in $D_R$, so $B(a)$ meets $D_{R+1}\subset D_{3R}$. Lemma 6.2
gives $|s-a|\le\ell$, hence $R-\ell\le|s|\le R+\ell$. Each saddle gives at most two pairs.

(b) The same argument with $I_a$. For $(s,c)$ with $m=e'(s,c)$ and exactly one of $s,m$ in $D_R$, Lemma 6.1(ii) gives
$\epsilon$ with $m,s\in\overline{B(a_\epsilon)}$. This basin meets $D_{R+1}$, so $|m-s|\le\ell$ by Lemma 6.2.

(c) The basins are disjoint, cover $\mathbb C$ up to a null set, and $\phi\equiv S(a)$ on $B(a)$. Hence
$\int_{D_R}\phi=\sum_aS(a)\,|B(a)\cap D_R|$. If $|a|<R-\ell$: $a\in\overline{B(a)}$, so $B(a)$ meets $D_{3R}$, has
diameter $\le\ell$, and $B(a)\subset\bar D(a,\ell)\subset D_R$; thus $|B(a)\cap D_R|=\pi$. If $|a|>R+\ell$: were
$B(a)\cap D_R\ne\varnothing$, then ${\rm diam}\,B(a)\le\ell$ and $B(a)\subset\bar D(a,\ell)$, which misses $D_R$; so
$|B(a)\cap D_R|=0$. Therefore the difference is at most $\pi\sum_{a:\,R-\ell\le|a|\le R+\ell}S(a)$. This sum counts pairs
$(s,b)\in I_d$ with $e(s,b)$ in that annulus; for them $|s-a|\le\ell$ as in (a), so $s$ lies in the annulus of half-width
$2\ell$. $\square$

**Theorem 6.4 (A2′) [proved].**
(i) Almost surely, as $R\to\infty$,
$\frac1{\pi R^2}\sum_{a\in\mathcal Z\cap D_R}S(a)\to\frac8{3\pi}$ and $\frac1{\pi R^2}\sum_{m\in{\rm Max}\cap D_R}\deg(m)\to\frac8{3\pi}$.
Hence $\frac{\sum_{a\in\mathcal Z\cap D_R}S(a)}{\#(\mathcal Z\cap D_R)}\to\frac83$ and
$\frac{\sum_{m\in{\rm Max}\cap D_R}\deg m}{\#({\rm Max}\cap D_R)}\to8$.
(ii) $\mathbb E\,S(a_0)=\frac83$ (in particular $S(a_0)\in L^1$).
(iii) $\mathbb E\sum_{a\in\mathcal Z\cap A}S(a)=\frac8{3\pi}|A|$ for Borel $A$, i.e. $\mathbb E^0_{\mathcal Z}S=\frac83$.
(iv) $\mathbb E\sum_{m\in{\rm Max}\cap A}\deg(m)=\frac8{3\pi}|A|$, i.e. $\mathbb E^0_{\max}\deg=8$.

*Proof.* *Step 0 (counts per area).* The counting measures of ${\rm Sad}$, ${\rm Max}$ and $\mathcal Z$ are stationary
random measures on $(X,\mathbf P,\tau)$ (§5). By Prop. 4.1 their means on $D_1$ are $\frac43,\frac13,1$. By Lemma 6.0, a.s.
$\#({\rm Sad}\cap D_r)/(\pi r^2)\to\frac4{3\pi}$, $\#({\rm Max}\cap D_r)/(\pi r^2)\to\frac1{3\pi}$ and
$\#(\mathcal Z\cap D_r)/(\pi r^2)\to\frac1\pi$.

*Step 1 (boundary terms vanish).* Since $\ell(R)=O((\log R)^2)$,
$n_{2\ell}\le\#({\rm Sad}\cap D_{R+2\ell+1})-\#({\rm Sad}\cap D_{R-2\ell})$, and by Step 0,
$n_{2\ell}/(\pi R^2)\to\frac4{3\pi}\big(\lim\frac{(R+2\ell+1)^2}{R^2}-\lim\frac{(R-2\ell)^2}{R^2}\big)=0$; also
$n_\ell\le n_{2\ell}$. Lemma 6.3(a),(b) and Step 0 give
$\frac1{\pi R^2}\sum_{D_R}S=\frac2{\pi R^2}\#({\rm Sad}\cap D_R)+o(1)\to\frac8{3\pi}$, and likewise for $\deg$. Dividing by
the zero and maximum counts from Step 0 gives the ratios $\frac{8/(3\pi)}{1/\pi}=\frac83$ and
$\frac{8/(3\pi)}{1/(3\pi)}=8$. This proves (i).

*Step 2 (identification with $\mathbb E S(a_0)$; integrability by truncation).* $\phi_0:=S(a_0)$ is a nonnegative
random variable on $X$, finite a.s. (Cor. 3.10). By translation covariance (the basin of $\tau_z[g]$ containing $0$ is
$B_z-z$, with sink $a_z-z$), $\phi(z)=\phi_0\circ\tau_z$ for every $z$ in the union of the basins. Joint measurability of
$(z,x)\mapsto\phi_0(\tau_zx)$ holds because $\tau$ is jointly continuous; if $\phi_0$ is only universally measurable,
replace it by a Borel version, which changes $\int_{D_R}\phi_0\circ\tau_z\,dz$ only for $x$ in a null set (by invariance
and Tonelli).

For each $K\in\mathbb N$ (countably many a.s. events), (S6) and ergodicity give
$\frac1{\pi R^2}\int_{D_R}\min(\phi_0,K)\circ\tau_z\,dz\to\mathbb E\min(\phi_0,K)$ a.s.
The left side is at most $\frac1{\pi R^2}\int_{D_R}\phi$, which by Lemma 6.3(c), Step 1 and (i) tends to
$\pi\cdot\frac8{3\pi}=\frac83$. So $\mathbb E\min(\phi_0,K)\le\frac83$ for all $K$, and by monotone convergence
$\mathbb E\phi_0\le\frac83<\infty$. Now (S6) applies to $\phi_0\in L^1$: $\frac1{\pi R^2}\int_{D_R}\phi\to\mathbb E\phi_0$
a.s., and the same averages converge to $\frac83$. Hence $\mathbb E S(a_0)=\frac83$.

*Step 3 (Palm forms).* $\nu_S:=\sum_{a\in\mathcal Z}S(a)\delta_a$ and $\nu_{\deg}:=\sum_{m\in{\rm Max}}\deg(m)\delta_m$ are
stationary and locally finite (Cor. 3.10). The truncation $\nu_{S,K}:=\sum_a\min(S(a),K)\delta_a$ has
$\mathbb E\nu_{S,K}(D_1)\le K$. By Lemma 6.0 and $\nu_{S,K}\le\nu_S$, together with (i),
$\mathbb E\nu_{S,K}(D_1)/\pi\le\frac8{3\pi}$, so $\mathbb E\nu_S(D_1)\le\frac83$ by monotone convergence. Lemma 6.0 applied
to $\nu_S$ and (i) then give $\mathbb E\nu_S(D_1)=\frac83$. The measure $A\mapsto\mathbb E\nu_S(A)$ is translation
invariant and finite on bounded sets, hence equal to $\frac{8}{3\pi}|A|$ (uniqueness of Haar measure). Dividing by
$\lambda_{\mathcal Z}|A|=|A|/\pi$ gives $\mathbb E^0_{\mathcal Z}S=\frac83$. The same argument for $\nu_{\deg}$ gives
$\frac{8}{3\pi}|A|$ and $\mathbb E^0_{\max}\deg=\frac{8/(3\pi)}{1/(3\pi)}=8$. $\square$

**Remarks.**
1. Integrability was never assumed: $\mathbb E S(a_0)\le\frac83$ comes first, by truncation and Fatou-type monotonicity,
   and equality follows. The same holds for $\mathbb E^0_{\max}\deg$.
2. Part (ii) is the rigorous form of NSV's heuristic, with $N_z$ replaced by $S(a_z)$. Since $N(a)\le S(a)$ (NOTE §3), we
   get $\mathbb E N_0\le\frac83$, with equality iff a.s. $N(a_0)=S(a_0)$ (no loop saddle and no double adjacency at
   $a_0$). That is claim C4 of NOTE, which this file does not address. Similarly $\mathbb E^0_{\max}M\le8$.
3. (ii) together with (iii) gives NOTE C3's "Palm of zeros = law seen from the sink of the basin of the origin" for the
   mark $S$, with no Palm calculus: both sides are identified with the same a.s. spatial limit. The only geometric input is
   that every basin has area exactly $\pi$ (Lemma 6.3(c)).
4. The boundary control used NSV-1.2 (basin diameters) through the area-$\pi$ counting of Lemma 6.2. Using NSV-1.3
   directly on gradient curves would work equally well.

---

## 7. What remains (smallest lemmas) and audit checklist

No mathematical gap is known to me. The points an auditor should check, in decreasing order of risk:

1. **(S2) with parameters, as used in Lemma 3.2(c).** The proof needs: $w^u\in C^3$ jointly in $(u,\eta)$, the
   one-dimensional reduction $\dot u=a(u,\eta)$ with $a\in C^2$, and $\partial_\eta a(0,\eta)=0$. These are standard
   consequences of the $C^k$ stable manifold theorem with parameters (e.g. apply HPS to the time-one map, with $C^k$
   dependence of the fixed point of the graph transform on parameters). I cite it rather than reprove it. *Minimal lemma:*
   for a $C^\infty$ family of planar vector fields with a hyperbolic saddle, the local unstable manifold admits a
   parametrisation $w^u(u,\eta)$ that is $C^3$ jointly in $(u,\eta)$.
2. **Lemma 3.2(d) / Lemma 3.4.** These are routine uniformity arguments (window of $U$-levels, continuity of local
   manifolds); written as sketches with all choices specified.
3. **Measurability (Lemma 3.9).** Standard analytic-set argument, sketched. Without it, Fubini cannot be applied to
   $\mathbf B_N$ (a set with null sections need not be null).
4. **Black boxes from NSV.** Theorems 1.1, 1.2, 1.3 and Lemma 7.2 (the proof of 7.2 was re-checked above). Openness of
   basins (NSV intro, "clearly").
5. **Kac–Rice hypotheses** (§4): checked (nondegenerate law via $T_w$; no degenerate zeros via NSV-7.2 and (1.2)).

*Not proved here / out of scope:* whether $c=\xi_0$ alone (or $(\xi_0,\xi_1)$) suffices in the Fubini step (Remark
3.5′); C4 (strict inequality for $N_0$); tails (Question 12.4).

---

## 8. References

* F. Nazarov, M. Sodin, A. Volberg, *Transportation to random zeroes by the gradient flow*, GAFA 17 (2007) 887–935.
* L. D. Abreu, *Local maxima of white noise spectrograms and Gaussian entire functions*, J. Fourier Anal. Appl. 28 (2022);
  arXiv:2210.06721. Haimi–Koliander–Romero (2022), as quoted in NOTE.
* J.-M. Azaïs, M. Wschebor, *Level Sets and Extrema of Random Processes and Fields*, 2009 (Ch. 6).
* M. E. Becker, *Multiparameter groups of measure-preserving transformations: a simple proof of Wiener's ergodic
  theorem*, Ann. Probab. 9 (1981) 504–509; N. Wiener, *The ergodic theorem*, Duke Math. J. 5 (1939) 1–18.
* G. B. Folland, *Real Analysis*, 2nd ed., 1999.
* P. Hartman, *Ordinary Differential Equations*, 1964 (reprinted 2002).
* M. Hirsch, C. Pugh, M. Shub, *Invariant Manifolds*, Lecture Notes in Math. 583, 1977.
* J. B. Hough, M. Krishnapur, Y. Peres, B. Virág, *Zeros of Gaussian Analytic Functions and Determinantal Point
  Processes*, Univ. Lecture Ser. 51, 2009.
* S. Janson, *Gaussian Hilbert Spaces*, Cambridge Tracts in Math. 129, 1997.
* A. S. Kechris, *Classical Descriptive Set Theory*, Grad. Texts in Math. 156, 1995.
* J. Palis, W. de Melo, *Geometric Theory of Dynamical Systems*, 1982.
* W. Rudin, *Real and Complex Analysis*, 3rd ed., 1987.

