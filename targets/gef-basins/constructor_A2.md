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
  $w$, $|w|\ne1$, the bad $\xi_1$ lie on a circle or line; the map $w\mapsto\xi_0=g'(w)/\bar w-g(w)$ is $C^1$ on
  $\mathbb C\setminus\{0\}$ and hence maps null sets to null sets. The argument is correct.) Also, a.s. all zeros of $f$
  are simple (standard), so $\Phi=f'\ne0$ on $\mathcal Z_f$.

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

<!-- CONTINUE -->
