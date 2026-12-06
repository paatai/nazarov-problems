# Constructor B — Theorem B via certified double edges and skeleton loops

First pass, 2026-12-06. Not yet audited. The other constructor's files were not read.
Tags: **[proved]**, **[proved — computer-assisted]** (the proof reduces to finitely many explicit inequalities, certified
in ball arithmetic by the code in `code_B/`; audit pending), **[conditional on X]**, **[numerical]**, **[failed]**, **[open]**.

## 0. Summary

**Configurations found.**

* **Double edge.** $g_D(z)=\bigl(z^2-\tfrac{41}{20}\bigr)e^{z^4/5}$. Every entire $f$ with $\sup_{|z|\le 3}|f-g_D|\le10^{-7}$ has
  simple zeros $a_\pm$ near $\pm1.4318$ and two saddles $s_\pm$ near $\pm0.2678\,i$. Each $s_\pm$ sends one descending separatrix to
  $a_+$ and the other to $a_-$ (Proposition D, §4).
* **Bridge (skeleton loop).** $g_B(z)=z\,e^{z}$. Every entire $f$ with $\sup_{|z|\le 3.5}|f-g_B|\le10^{-7}$ has a saddle $s$ near
  $(1-\sqrt5)/2$ whose two ascending separatrices both end at the same local maximum $m$ near $(1+\sqrt5)/2$ (Proposition B, §5).

| # | Statement | Tag |
|---|---|---|
| Prop. D (§4) | double edge for all $f$ with $\sup_{\lvert z\rvert\le3}\lvert f-g_D\rvert\le10^{-7}$ | [proved — computer-assisted] |
| Prop. B (§5) | bridge for all $f$ with $\sup_{\lvert z\rvert\le3.5}\lvert f-g_B\rvert\le10^{-7}$ | [proved — computer-assisted] |
| Lemma 6.1 | support: $P(\sup_{\lvert z\rvert\le R}\lvert f-g\rvert<\varepsilon)>0$ for every entire $g$ | [proved] |
| Lemma 7.2 | $N(a)\le S(a)$; $N(a)\le S(a)-1$ at an end of a double edge | [proved, conditional on (S1)–(S3)] |
| Lemma 7.4 | $M(m)\le\deg(m)$ | [proved, conditional on (S1)–(S4)] |
| Lemma 7.5 | at a bridge: $\deg(m)\ge3$ and $M(m)\le\deg(m)-1$ | [proved, conditional on (S0)–(S4)] |
| Theorem B (§8) | $P(N_0<S_0)\ge P(A_D)>0$, $\ E N_0\le\frac83-P(A_D)<\frac83$; $\ P^0_{\max}(M<\deg)\ge3\pi P(A_B)>0$, $\ E^0_{\max}M\le 8-3\pi P(A_B)<8$ | [conditional on Theorem A, (S0)–(S4), measurability of $N_0$ and $M$; computer-assisted parts audit pending] |
| (L) loop saddles | no construction; structural restrictions §9; none observed | [open]; §9 [proved]; §10 [numerical] |

**Relation to the ledger.** The killer's K1 realises a double adjacency with a different $g$, citing continuity of strong unstable
manifolds. Here the perturbation step uses no parameter-dependent invariant-manifold theory. For each fixed $f$ in an explicit ball,
the only dynamical inputs are:

* the stable manifold theorem at one hyperbolic saddle;
* degree theory;
* trapping regions with certified inflow.

All quantitative input is a finite list of inequalities, certified for every $f$ in the ball at once. The bridge $g_B$ is the
killer's suggested repair ($z e^{cz}$ with $c=1$), proved here. Lemma 7.5 shows that a bridge automatically has $\deg(m)\ge3$,
which the repair needs.

**What remains.**

1. Hostile audit and blind reconstruction of §§2–8, including an independent re-implementation of the ball-arithmetic checks.
2. Loop saddles (L) remain open (§9).
3. $P(A_D)$ and $P(A_B)$ are positive but astronomically small. No useful numerical value of $\frac83-EN_0$ or $8-E^0_{\max}M$ is
   claimed.

## 1. Setting and facts used

### 1.1 Notation
$f$ is entire, $U=\log|f|-\frac12|z|^2$ off the zeros, $L=f'/f$, $w=L'=(f'/f)'$. Complex numbers are vectors with
$\langle a,b\rangle=\mathrm{Re}(a\bar b)$. Since $2\partial U=L-\bar z$,
$$\nabla U=U_x+iU_y=\overline{L(z)}-z,\qquad U_x=\mathrm{Re}\,L-x,\quad U_y=-\mathrm{Im}\,L-y,$$
$$U_{xx}=\mathrm{Re}\,w-1,\quad U_{yy}=-\mathrm{Re}\,w-1,\quad U_{xy}=-\mathrm{Im}\,w,\qquad \det\mathrm{Hess}\,U=1-|w|^2 .$$
(From $\partial_x(U_x-iU_y)=\partial_x(L-\bar z)=w-1$ and $\Delta U=-2$.) A critical point is a non-degenerate saddle iff $|w|>1$ and
a non-degenerate local maximum iff $|w|<1$. The eigenvalues of $\mathrm{Hess}\,U$ are $-1\pm|w|$. Critical points of $U$ are the
solutions of $f'(z)=\bar z f(z)$.

Descending flow: $\dot z=-\nabla U$. Ascending flow: $\dot z=+\nabla U$. For a non-degenerate saddle $s$:

* the **descending separatrices** are the two branches of the unstable manifold of $s$ for $-\nabla U$;
* the **ascending separatrices** are the two branches of the unstable manifold of $s$ for $+\nabla U$.

Basins $B(a)$, $S(a)$, $N(a)$, $\deg(m)$, $M(m)$ are as in NOTE §3. Neighbouring basins share a gradient curve on the boundary.
$N_0=N(a_0)$ and $S_0=S(a_0)$, where $a_0$ is the sink of the basin $B_0$ containing $0$.

### 1.2 Translations [proved]
For $p\in\mathbb C$ put $T_pf(z)=f(z+p)\,e^{-z\bar p-|p|^2/2}$. Then $U_{T_pf}(z)=U_f(z+p)$. To see this, note
$\log|T_pf(z)|=\log|f(z+p)|-\mathrm{Re}(z\bar p)-\frac12|p|^2$ and $\frac12|z+p|^2=\frac12|z|^2+\mathrm{Re}(z\bar p)+\frac12|p|^2$.
For the GEF, $T_pf$ is a centred complex Gaussian process with
$E\,T_pf(z)\overline{T_pf(\zeta)}=e^{(z+p)\overline{(\zeta+p)}-z\bar p-\bar\zeta p-|p|^2}=e^{z\bar\zeta}$, so $T_pf\overset{d}{=}f$.
Consequently, if the configuration of $T_pf$ is located at $z$, the configuration of $f$ is the same one moved to $z+p$.

### 1.3 Almost-sure structure: the event $\Omega_0$
Let $\Omega_0$ be the probability-one event on which the following hold.

* **(S1)** All critical points of $U$ are non-degenerate (NSV Lemma 7.2).
* **(S2)** Every gradient curve starts at a critical point and terminates at a zero or at a critical point; no curve escapes to
  infinity (NSV Lemma 7.3 and the long gradient curve theorem, as recorded in NOTE §2).
* **(S3)** No saddle–saddle connection exists: C2, part of Theorem A, [proved — verified] in the ledger. With (S2), every
  descending separatrix ends at a zero and every ascending separatrix ends at a local maximum.
* **(S4)** $\deg(m)<\infty$ for every maximum and $S(a)<\infty$ for every zero. This follows from Theorem A:
  $E\sum_{m\in[0,1)^2}\deg(m)=8/(3\pi)<\infty$ and the analogous identity for $S$; take a countable union of translated unit
  squares.
* **(S0)** There are infinitely many saddles. By NSV Thm 1.1 there are infinitely many basins: each has area $\pi$, and together
  they cover $\mathbb C$ up to a null set. Each basin $B(a)$ is bounded, so $\partial B(a)\ne\emptyset$. Assume (S2), (S3).
  - A point of $\partial B(a)$ lies in no basin, so it is a critical point or lies on an ascending separatrix of a saddle.
  - Not all of $\partial B(a)$ can consist of critical points: the boundary of a bounded planar domain is not discrete.
  - Hence $\partial B(a)$ contains a point of an ascending separatrix $\sigma$ of some saddle $s$. By Lemma 7.1, $\sigma\subset
    \partial B(a)$, so $s\in\partial B(a)$.
  - By Lemma 7.1 again, a small disk around a saddle $s$ meets only the basins of the two ends of its descending separatrices.

  So each saddle lies on the boundary of at most two basins, and every basin has a saddle on its boundary. Hence there are
  infinitely many saddles.

  [proved, given NSV Thm 1.1, (S2), (S3). Alternatively: the saddle process is stationary with intensity $4/(3\pi)>0$ under an
  ergodic translation action.]

Measurability of $N_0$ and of $m\mapsto M(m)$ is taken from the same framework as $S_0$ and $\deg$ in Theorem A. **[assumed]**

### 1.4 Theorem A (assumed; ledger: [proved — verified])
(A-i) $E S_0=8/3$.

(A-ii) $E^0_{\max}\deg=8$, where for measurable $\varphi\ge0$
$$E^0_{\max}\varphi:=\frac1{\lambda_{\max}}\,E\sum_{m\in\Pi_{\max}\cap[0,1)^2}\varphi(m,f),\qquad \lambda_{\max}=\frac1{3\pi},$$
and $P^0_{\max}(E):=E^0_{\max}\mathbf 1_E$. Any normalisation equivalent to this one by the refined Campbell theorem works
equally well below.

## 2. Deterministic toolkit

In this section $f$ is holomorphic near the compact sets considered, and $V=\nabla U$.

**Lemma 2.1 (saddle box). [proved]** Let $Q=[x_0,x_1]\times[y_0,y_1]$ with $f\ne0$ on $Q$. Assume:

* (a) $\mathrm{Re}\,w<-1$ on $Q$;
* (b) $U_y>0$ on the top side, $U_y<0$ on the bottom side, $U_x>0$ on the left side and $U_x<0$ on the right side (closed sides).

Then:

1. $U$ has exactly one critical point $s$ in $Q$. It lies in $\mathrm{int}\,Q$ and is a non-degenerate saddle.
2. One descending separatrix of $s$ leaves $Q$ through the open right side and the other through the open left side. Before
   leaving, each stays in $Q$.
3. One ascending separatrix leaves $Q$ through the open top side and the other through the open bottom side.

*Proof.*

(i) Count critical points by degree theory.
- By (a), $U_{xx}<-2$, $U_{yy}>0$ and $\det\mathrm{Hess}=1-|w|^2<0$ on $Q$. So every critical point in $Q$ is a non-degenerate
  saddle, and its index (the sign of $\det DV$) is $-1$.
- By (b), $V\ne0$ on $\partial Q$. Let $A(x,y)=(-(x-x_c),\,y-y_c)$, where $(x_c,y_c)$ is the centre of $Q$.
- On each side, the component of $V$ named in (b) and the same component of $A$ have the same strict sign. So
  $(1-t)V+tA\ne0$ on $\partial Q$ for $t\in[0,1]$, and $\deg(V,Q)=\deg(A,Q)=-1$.
- The critical points are isolated, hence finitely many, and each contributes $-1$. So there is exactly one.

(ii) Follow the right-hand descending separatrix.
- Let $s=(x_s,y_s)$. Since $U_{yy}>0$, the function $y\mapsto U(x_s,y)$ is strictly convex on $[y_0,y_1]$ with a critical point at
  $y_s$. Hence $U(x_s,y)>U(s)$ for $y\ne y_s$.
- Let $v=(v_x,v_y)$ be an eigenvector for $\lambda_-=-1-|w(s)|$. Then $v_x\ne0$: otherwise $(0,1)$ would be an eigenvector, so
  $\mathrm{Im}\,w(s)=0$ and its eigenvalue $U_{yy}(s)>0\neq\lambda_-$.
- By the stable manifold theorem (real-analytic field, hyperbolic equilibrium), the descending separatrices are $C^1$ curves
  leaving $s$ tangent to $\pm v$. Let $\gamma$ be the one tangent to the direction with positive $x$-component.
- Along $\gamma$, $U<U(s)$, so $\gamma$ never meets the vertical segment through $s$. Near $s$, $x(\gamma)>x_s$; by continuity,
  $x(\gamma(t))>x_s$ as long as $\gamma$ stays in $Q$.
- $\gamma$ cannot stay in $Q$ forever. $Q$ contains no zero. If $\gamma$ stayed in $Q$, its $\omega$-limit set would be a non-empty
  set of critical points in $Q$ (LaSalle; $U$ is a strict Lyapunov function). That set would be $\{s\}$, which is impossible
  because $U(\gamma(t))\le U(\gamma(t_0))<U(s)$.
- Let $t^*=\sup\{t:\gamma((-\infty,t])\subset Q\}$. On the closed top side $-V$ has $y$-component $-U_y<0$. So if $\gamma(t^*)$
  were there, then $y(\gamma(t))>y_1$ for $t<t^*$ close to $t^*$, a contradiction. The closed bottom side is excluded the same
  way, and the left side by $x>x_s$.
- So $\gamma(t^*)$ lies on the open right side. There $-V$ has positive $x$-component, so $\gamma$ leaves $Q$.
- The other branch is symmetric.

(iii) The same argument with $x$ and $y$ exchanged.
- $U_{xx}<0$ gives $U(x,y_s)<U(s)$ for $x\ne x_s$.
- The $\lambda_+$-eigenvector has a non-zero $y$-component.
- On the left and right sides, $+V$ points into $Q$. $\square$

**Lemma 2.2 (trap). [proved]** Let $J$ be a Jordan curve made of finitely many segments and circular arcs, and let $K$ be the closed
region it bounds. Let $X$ be a $C^1$ field near $J$ such that $\langle X(p),\nu\rangle>0$ at every $p\in J$, for the inward
normal $\nu$ of every arc containing $p$ (at a corner, for both arcs). Then a trajectory of $\dot z=X(z)$ in $K$ at time $t_0$
lies in $\mathrm{int}\,K$ for all later times in its interval of existence.

*Proof.*
- Near a smooth boundary point $p$, $K=\{\phi\ge0\}$ with $\nabla\phi(p)=\nu$, and $\frac d{dt}\phi(z(t))>0$ when $z(t)=p$.
- Near a corner, $K$ is locally $\{\phi_1\ge0\}\cap\{\phi_2\ge0\}$ (convex corner) or $\{\phi_1\ge0\}\cup\{\phi_2\ge0\}$ (reflex
  corner), and both derivatives are $>0$.
- Hence the times at which $z(t)\in J$ are isolated. At each such time the trajectory passes from $\mathbb C\setminus K$ into
  $\mathrm{int}\,K$, never the other way. $\square$

**Lemma 2.3 (zero disk). [proved]** Let $D$ be a closed disk with centre $z_0$, and assume:

* (a) $f$ has exactly one zero $a$ in $D$, counted with multiplicity, and none on $\partial D$;
* (b) $|f'(z)|>|z|\,|f(z)|$ on $D$;
* (c) $\langle\nabla U(z),z-z_0\rangle>0$ on $\partial D$.

Then $a$ is simple and $U$ has no critical point in $D$. Every descending trajectory that meets $D$ stays in $D$ and terminates at
$a$. In particular $D\subset B(a)$.

*Proof.*
- (b) at $a$ gives $f'(a)\ne0$. A critical point satisfies $f'=\bar zf$, hence $|f'|=|z||f|$, which (b) excludes.
- (c) makes $D$ a trap for $-\nabla U$ (Lemma 2.2).
- Consider a descending trajectory in $D$ that never reaches $a$. If $U\to-\infty$ along it, it approaches $a$, because $U$ is
  bounded below on $D\setminus B(a,\rho)$. Near a simple zero, $-\nabla U=-(z-a)/|z-a|^2+O(1)$, so then
  $\frac{d}{dt}|z-a|^2=-2+O(|z-a|)$ and $a$ is reached in finite time.
- Otherwise its $\omega$-limit set would consist of critical points in $D\setminus\{a\}$, and there are none. $\square$

**Lemma 2.4 (maximum disk). [proved]** Let $D$ be a closed disk with centre $z_0$, with $f\neq0$ on $D$. Assume:

* (a) $|w|<1$ on $D$;
* (b) $\langle\nabla U(z),z-z_0\rangle<0$ on $\partial D$.

Then $U$ has exactly one critical point $m$ in $D$. It lies in $\mathrm{int}\,D$ and is a non-degenerate local maximum, and every
ascending trajectory meeting $D$ stays in $D$ and converges to $m$.

*Proof.*
- By (a), $\mathrm{Hess}\,U$ has eigenvalues $-1\pm|w|<0$, so $U$ is strictly concave on the convex set $D$. Hence $U$ has at most
  one critical point there.
- The maximum of $U$ over $D$ is not attained on $\partial D$, because $\nabla U$ points strictly inward there. So it is attained
  at an interior critical point $m$.
- Ascending trajectories are trapped (Lemma 2.2), and $U$ increases along them while staying bounded. By LaSalle they converge
  to $m$. $\square$

**Lemma 2.5 (Cauchy). [proved]** If $\sup_{|z|\le R}|f-g|\le\varepsilon$ and $h=f-g$, then on $|z|\le R-1$:
$|h|\le\varepsilon$, $|h'|\le\varepsilon$, $|h''|\le2\varepsilon$ (Cauchy estimates on circles of radius $1$).

**Lemma 2.6 (symmetries). [proved]** Put $f^*(z)=\overline{f(\bar z)}$ and $f^R(z)=\overline{f(-\bar z)}$.

* $U_{f^*}(z)=U_f(\bar z)$ and $U_{f^R}(z)=U_f(-\bar z)$. The isometries $z\mapsto\bar z$ and $z\mapsto-\bar z$ carry gradient
  curves, their orientation, separatrices and critical-point types of $U_f$ to those of $U_{f^*}$ and $U_{f^R}$.
* If $g$ has real Taylor coefficients, then $\sup_{|z|\le R}|f^*-g|=\sup_{|z|\le R}|f-g|$.
* If $g$ is moreover even, the same holds for $f^R$, since $\overline{g(-\bar z)}=g(-z)=g(z)$.

**Lemma 2.7 (topology of the trap regions). [proved]** Let $D$ be a closed disk and $\alpha$ a simple arc with endpoints
$c_1\ne c_2$ on $\partial D$ and $\alpha\cap D=\{c_1,c_2\}$. Let $A',A''$ be the two arcs of $\partial D$ from $c_1$ to $c_2$.
Suppose some ray starts at an interior point of $A''$ and meets $\alpha\cup D$ only at its starting point. Let $T$ and $T''$ be the
closed Jordan regions bounded by $\alpha\cup A'$ and $\alpha\cup A''$. Then:

* (a) $T''=T\cup D$.
* (b) Let $\beta\subset D$ be a polygonal path from $c_2$ to $c_1$, and let $P$ be the even–odd interior (plus boundary) of the
  closed polygon $\alpha\cup\beta$. Then $T\setminus D\subset P$. ($P$ need not be simple.)

*Proof.*
(a) By the $\theta$-graph lemma (a standard consequence of the Jordan curve theorem), $\mathbb C\setminus(\alpha\cup A'\cup A'')$
has exactly three components, with boundaries $\alpha\cup A'$, $\alpha\cup A''$ and $\partial D$.
- The ray puts points just outside $A''$ in the unbounded component, so the unbounded component has boundary $\alpha\cup A''$.
- The two bounded components are therefore $\mathrm{int}\,D$ and $\mathrm{int}\,T$.
- Hence $\mathrm{int}\,T''=\mathrm{int}\,T\cup\mathrm{int}\,D\cup A'^{\circ}$, so $T''=T\cup D$.

(b) Take $p\in\mathrm{int}\,T\setminus D$ and a ray from $p$ in general position.
- Its crossings with $\alpha\cup\beta$ have the parity of crossings with $\alpha\cup A'$ (odd, since $p$ is inside that Jordan
  curve) plus crossings with the closed curve $\beta\cup A'$ (even, since that curve lies in the convex set $D\not\ni p$).
- So $p$ is even–odd-inside $P$. Points of $\alpha$ lie on $\partial P$. $\square$

## 3. What the computer checks certify

The code in `code_B/` (`ivlib.py`, `verify_D.py`, `verify_B.py`) uses python-flint 0.9.0 `arb`/`acb` ball arithmetic at 96 bits.
Every operation returns a ball containing the exact result.

**Enclosing $f$ and its derivatives.** For $g=q\,e^{P}$ (with $q,P$ explicit polynomials) and a box $Z$:
- `Model.g012` encloses $g$, $g'=(q'+qP')e^P$ and $g''=(q''+2q'P'+qP''+qP'^2)e^P$ over $Z$.
- `Model.f012` adds the squares $E_k=[-\varepsilon_k,\varepsilon_k]+i[-\varepsilon_k,\varepsilon_k]$ with $\varepsilon_0=\varepsilon_1=
  \varepsilon_r$, $\varepsilon_2=2\varepsilon_r$. Here $\varepsilon_r=1.0000001\cdot10^{-7}$ is a double $\ge10^{-7}$; the double
  `1e-7` lies slightly below $10^{-7}$ and is not used for balls. These squares contain the discs of Lemma 2.5.
- From $f,f',f''$ it computes $L=f'/f$, $\nabla U=(\mathrm{Re}\,L-x,\,-\mathrm{Im}\,L-y)$ and $w=f''/f-L^2$.
- `Model.f012` raises an error unless the box lies in $|z|<R-1$, where Lemma 2.5 applies ($R-1=2$ for D, $2.5$ for B).

**Predicates.** A predicate is a strict inequality between balls. python-flint comparisons return True only if the inequality holds
for all points of the balls (`ivlib.selftest`). If the enclosure of $f$ contains $0$, the division returns an indeterminate ball and
every predicate is False. So **True certifies the inequality at every point of the box, for every holomorphic $h=f-g$ with the
bounds above, and certifies $f\ne0$ there.**

**Coverings.**
- `check_box_adaptive`: bisection of a closed rectangle.
- `check_segment`: bounding boxes of dyadic sub-segments, padded by $10^{-12}$. This covers the exact segment between the given
  double endpoints.
- `check_arc`: rigorous enclosures of $e^{i\varphi}$ on sub-intervals of $\varphi$. This covers the exact circle with the given
  double centre and radius.

**Data.** All geometric data are the IEEE doubles in the code and in the certificate files `scratch_B/verify_*_wall*.txt`; decimals
below are rounded. The walls were produced by RK4 integration of a slightly rotated normalised field of $g$. They enter the proof
only as explicit polylines whose inflow property is certified.

**Plain floating-point checks.** Geometric facts about these polylines are checked in double precision with margins far above
rounding error ($\sim10^{-15}$):
- simplicity: non-adjacent segments at distance $>10^{-9}$;
- disjointness of two walls: distance $>10^{-9}$;
- only the last segment meets the target disk: other segments at distance $>r+10^{-6}$ from the centre, last vertex at distance
  $<r-10^{-6}$;
- half-plane conditions: margin $10^{-9}$.

## 4. Proposition D (double edge)

**Data.**
- $g_D(z)=(z^2-\frac{41}{20})e^{z^4/5}$, $\varepsilon=10^{-7}$, $\mathcal F_D=\{f\text{ entire}:\sup_{|z|\le3}|f-g_D|\le\varepsilon\}$.
- $d_x=0.01$, $d_y=0.02$, $y^*=0.26777$.
- $Q_+=[-d_x,d_x]\times[y^*-d_y,y^*+d_y]$ and $Q_-=\overline{Q_+}$.
- $Z_0=1.43178$, $r=0.15$, $D_\pm=\{|z\mp Z_0|\le r\}$.
- $L=\{d_x\}\times[-(y^*+d_y),\,y^*+d_y]$.
- $W_+$ is the polyline $w_0=d_x+i(y^*+d_y),w_1,\dots,w_{726}$ (`scratch_B/verify_D_wall.txt`), and $W_-=\overline{W_+}$.

**Reference values for $g_D$ itself [numerical].**
- Zeros $\pm\sqrt{41/20}=\pm1.4317821$.
- Saddles $\pm0.2677668\,i$ with $w=-1.05101$.
- Local maximum at $0$ with $w(0)=-40/41$, and $U(0)-U(\pm0.2678i)=4.44\cdot10^{-4}$.
- Mechanism: a pitchfork on the imaginary axis, $U(iy)=\log(c+y^2)-\frac12y^2+by^4$, with unfolding $A=\frac12-\frac1c=\frac1{82}$
  and $B=b-\frac1{2c^2}=0.0810$.
- $W_+$ runs from $0.01+0.288i$ through $\mathrm{Im}\le0.36$ to $1.3523+0.1269i$.

**Certified checks, for every $f\in\mathcal F_D$** (`verify_D.py`: 5,095 boxes, about 8 s):

* **(D1)** On each of $Q_+$ and $Q_-$: $\mathrm{Re}\,w<-1$; $U_y>0$ on the top side, $U_y<0$ on the bottom side, $U_x>0$ on the
  left side, $U_x<0$ on the right side.
* **(D2)** $U_x<0$ on $L$.
* **(D3)** On each segment $[w_k,w_{k+1}]$: $\langle-\nabla U,-i(w_{k+1}-w_k)\rangle>0$ (right normal). On each segment
  $[\bar w_k,\bar w_{k+1}]$: $\langle-\nabla U,\,i\overline{(w_{k+1}-w_k)}\rangle>0$ (left normal).
* **(D4)** $\langle\nabla U(z),z-Z_0\rangle>0$ on $\partial D_+$; $|f'|>|z||f|$ on $D_+$ (on padded grid cells covering $D_+$);
  $|g_D|>\varepsilon_r$ on $\partial D_+$.
* **(D5)** $\nabla U\ne0$ and $f\ne0$ on every cell of the $0.02$-grid (aligned at $x=d_x$) that meets the polygon $P$ and is not
  contained in $\mathrm{int}\,D_+$. Here $P$ is the closed polygon $L,\ W_+,\ $ 58 points of $\partial D_+$ on the arc of
  arguments from $\varphi_p$ to $2\pi-\varphi_p$ through $\pi$ (with $\varphi_p=\arg(w_{726}-Z_0)$), then $\overline{W_+}$ reversed.
  Membership in $P$ uses the even–odd rule; edge–cell intersection tests are padded by $10^{-9}$.
* **(D6)** [floating-point geometry]
  - $W_+$ is simple.
  - $\mathrm{Re}\,w_k>d_x+10^{-9}$ and $\mathrm{Im}\,w_k>0$ for $k\ge1$.
  - Only $[w_{725},w_{726}]$ meets $D_+$, and $w_{726}\in\mathrm{int}\,D_+$.
  - $\max\mathrm{Re}\,w_k<Z_0+r$ and $|w_k|<2$.

**Proposition D. [proved — computer-assisted]** For every $f\in\mathcal F_D$:

1. $f$ has exactly one zero $a_\pm$ in $D_\pm$; it is simple, and $D_\pm\subset B(a_\pm)$.
2. $U$ has exactly one critical point $s_\pm$ in $Q_\pm$, a non-degenerate saddle.
3. Each of $s_+$ and $s_-$ has one descending separatrix terminating at $a_+$ and the other at $a_-$.

So $(s_+,s_-)$ is a double edge between $a_+\ne a_-$, located in $|z|\le1.6$.

*Proof.*

*Zeros.* On $\partial D_+$, $|f-g_D|\le\varepsilon<\varepsilon_r<|g_D|$ by (D4). By Rouché, $f$ has as many zeros in $D_+$ as $g_D$,
namely one: $|\sqrt{41/20}-Z_0|<3\cdot10^{-6}$, and $-\sqrt{41/20}\notin D_+$. Lemma 2.3 with (D4) gives (i) for $D_+$. Since
$f^R\in\mathcal F_D$ (Lemma 2.6) and $R(D_-)=D_+$, the same conclusion holds on $D_-$.

*Saddles.* Lemma 2.1 with (D1) gives (ii). Let $\delta^{r}_\pm$ and $\delta^{l}_\pm$ be the descending separatrices of $s_\pm$ that
leave $Q_\pm$ through the open right and left sides.

*Trap.*
- Let $c_+$ be the unique point where $[w_{725},w_{726}]$ crosses $\partial D_+$ (one end is outside the disk, the other inside),
  and let $c_-=\bar c_+$.
- Let $\alpha$ be the path from $c_-$ along $\overline{W_+}$ back to $\bar w_0$, then up $L$ to $w_0$, then along $W_+$ to $c_+$.
- By (D6), $\alpha$ is a simple arc with $\alpha\cap D_+=\{c_+,c_-\}$:
  - $W_+$ lies in the open upper half-plane and $W_-$ in the lower;
  - $L$ meets them only at $w_0,\bar w_0$;
  - $L$ is far from $D_+$.
- Let $A_l$ and $A_r$ be the arcs of $\partial D_+$ between $c_\pm$ through $Z_0-r$ and through $Z_0+r$ respectively.
- The ray $\{Z_0+r+t:t>0\}$ misses $\alpha$ (since $\mathrm{Re}\,\alpha<Z_0+r$) and meets $D_+$ only at $Z_0+r$. By Lemma 2.7(a),
  the closed region $T'$ bounded by $J_r=\alpha\cup A_r$ equals $T\cup D_+$, where $T$ is bounded by $\alpha\cup A_l$.
- Orientation: the leftward ray from $d_x-\delta$ misses $J_r$, so $T'$ lies to the right of $L$ traversed upward. Hence
  $J_r$ traversed as $L\uparrow,\ W_+,\ A_r,\ W_-$ (reversed) has $T'$ on its right. The inward normals are therefore $+1$ on $L$,
  $-i\,d$ on $W_+$, $i\,\bar d$ on $W_-$ (for its natural direction $\bar d$), and radially inward on $A_r$.
- These are exactly the inequalities in (D2), (D3), (D4). Every closed segment is checked, so the corners are covered. By
  Lemma 2.2, $T'$ is a trap for $-\nabla U$.

*$T'$ contains no critical point and no zero other than $a_+$.* $T'\setminus\mathrm{int}\,D_+\subset(T\setminus D_+)\cup
\partial D_+$. By Lemma 2.7(b), $T\setminus D_+\subset P$; the part of the boundary of $P$ that is not on $\alpha$ is a path inside
$D_+$. A grid cell containing a point $p\in P\setminus D_+$ either meets an edge of $P$, or lies entirely even–odd-inside $P$; in
both cases it is selected. It is not skipped by the disk test, since $p\notin D_+$. So (D5) excludes zeros and critical points on
$T'\setminus D_+$, and (D4) with Lemma 2.3 handles $D_+$.

*Right separatrices.*
- $\delta^r_+$ leaves $Q_+$ at a point of $\{d_x\}\times(y^*-d_y,y^*+d_y)$, which lies in the relative interior of $L$. There
  $-\nabla U$ points into $T'$ by (D2).
- So $\delta^r_+$ enters $T'$ and stays there. $T'$ is compact, contains no critical point, and contains only the zero $a_+$. So
  $\delta^r_+$ terminates at $a_+$: either $U\to-\infty$, which forces arrival at $a_+$, or LaSalle gives a contradiction.
- The same holds for $\delta^r_-$, which leaves $Q_-$ through its open right side, also inside $L$.

*Left separatrices.* Apply the right-separatrix argument to $f^R\in\mathcal F_D$.
- $R$ preserves $Q_\pm$, maps $D_-$ to $D_+$, and reverses $x$.
- So the right separatrices of $f^R$ at $R(s_\pm)$, which end at its zero $R(a_-)\in D_+$, are the images of $\delta^l_\pm$.
- Hence $\delta^l_\pm$ terminate at $a_-$. $\square$

## 5. Proposition B (bridge / skeleton loop)

**Data.**
- $g_B(z)=z e^{z}$, $\varepsilon=10^{-7}$, $\mathcal F_B=\{f\text{ entire}:\sup_{|z|\le3.5}|f-g_B|\le\varepsilon\}$.
- $d_x=d_y=0.05$, $S_0=-0.61803$, $Q_s=[S_0-d_x,S_0+d_x]\times[-d_y,d_y]$.
- $M_0=1.61803$, $r_m=0.4$, $D_m=\{|z-M_0|\le r_m\}$.
- $W_1$ is the polyline $v_0=S_0-d_x+id_y$ (top-left corner of $Q_s$), ..., $v_{754}$ (`scratch_B/verify_B_W1.txt`). It rises
  to $\mathrm{Im}\approx1.05$ and ends at $1.5737+0.3971i$.
- $W_2$ is the polyline $u_0=S_0+d_x+id_y$ (top-right corner), ..., $u_{613}$ (`scratch_B/verify_B_W2.txt`). It ends at
  $1.3717+0.3140i$.

**Reference values [numerical, and elementary].** Critical points of $g_B$ solve $1+z=|z|^2$, so they are real.
- There is one zero, $0$.
- There is one saddle $s^*=\frac{1-\sqrt5}2$, with $w=-1/s^{*2}=-2.618$.
- There is one maximum $m^*=\frac{1+\sqrt5}2$, with $|w|=0.382$.
- For $g_B$ itself both ascending separatrices of $s^*$ end at $m^*$; the loop encloses the zero $0$.

**Certified checks, for every $f\in\mathcal F_B$** (`verify_B.py`: 9,157 boxes, about 30–40 s):

* **(B1)** On $Q_s$: $\mathrm{Re}\,w<-1$; $U_y>0$ on the top side and $U_y<0$ on the bottom side; $U_x>0$ on the left side and
  $U_x<0$ on the right side.
* **(B2)** On each segment of $W_1$: $\langle\nabla U,-i(v_{k+1}-v_k)\rangle>0$. On each segment of $W_2$:
  $\langle\nabla U,\,i(u_{k+1}-u_k)\rangle>0$.
* **(B3)** $\langle\nabla U(z),z-M_0\rangle<0$ on $\partial D_m$, and $|w|<1$ on $D_m$.
* **(B4)** $\nabla U\ne0$ and $f\ne0$ on every cell of the $0.02$-grid (aligned at $y=d_y$) that meets the polygon $P_B$ and is not
  contained in $\mathrm{int}\,D_m$. Here $P_B$ is $W_2$, then 28 points of $\partial D_m$ on the short arc from $\arg(u_{613}-M_0)
  \approx128.1^\circ$ down to $\arg(v_{754}-M_0)\approx96.4^\circ$, then $W_1$ reversed.
* **(B5)** [floating-point geometry]
  - $W_1$ and $W_2$ are simple and disjoint.
  - All vertices after the first have $\mathrm{Im}>d_y+10^{-9}$.
  - Only the last segment of each wall meets $D_m$, and the last vertices lie in $\mathrm{int}\,D_m$.
  - $|W_i|<2.5$.

**Proposition B. [proved — computer-assisted]** For every $f\in\mathcal F_B$:

1. $U$ has exactly one critical point $s$ in $Q_s$, a non-degenerate saddle.
2. $U$ has exactly one critical point $m$ in $D_m$, a non-degenerate local maximum.
3. Both ascending separatrices of $s$ terminate at $m$.

*Proof.* (i) follows from Lemma 2.1 and (B1); (ii) from Lemma 2.4 and (B3).

(iii) Set up the trap.
- Let $c_1,c_2$ be the crossing points of the last segments of $W_1,W_2$ with $\partial D_m$.
- Let $\alpha_B$ be the path from $c_1$ back along $W_1$ to $v_0$, across the top side of $Q_s$ to $u_0$, and along $W_2$ to
  $c_2$. By (B5) it is a simple arc with $\alpha_B\cap D_m=\{c_1,c_2\}$.
- Let $A_{\rm long}$ be the arc of $\partial D_m$ through $M_0-ir_m$. The downward ray from $M_0-ir_m$ misses $\alpha_B\subset
  \{\mathrm{Im}\ge d_y\}$.
- By Lemma 2.7(a), the region $T_a'$ bounded by $\alpha_B\cup A_{\rm long}$ equals $T_a\cup D_m$, where $T_a$ is bounded by
  $\alpha_B$ and the short arc.
- The downward ray from $S_0+i(d_y-\delta)$ misses the boundary, so $T_a'$ lies above the top side. So the boundary, traversed as
  top side ($\to$), $W_2$, $A_{\rm long}$, $W_1$ reversed, has $T_a'$ on its left. The inward normals are $+i$ on the top side,
  $i\,d$ on $W_2$, $-i\,d$ on $W_1$ (natural direction), and radially inward on $A_{\rm long}$.

Now apply it.
- (B1) top side, (B2) and (B3) are exactly ascending inflow. By Lemma 2.2, $T_a'$ is a trap for $+\nabla U$.
- By Lemma 2.7(b) and (B4), $T_a'\setminus D_m$ contains no zero and no critical point. By (B3), the only critical point in $D_m$
  is $m$, and $f\ne0$ there.
- The upper ascending separatrix leaves $Q_s$ through the open top side (Lemma 2.1(iii)), where $\nabla U$ points into $T_a'$. It
  then stays in the compact set $T_a'$, on which $U$ is bounded, so by LaSalle it converges to $m$.
- For the lower separatrix, use $f^*\in\mathcal F_B$ (Lemma 2.6). $Q_s$ and $D_m$ are conjugation-invariant, and the maximum of
  $U_{f^*}$ in $D_m$ is $\bar m$. The upper separatrix of $f^*$ ends at $\bar m$; conjugating back, the lower separatrix of $f$
  ends at $m$. $\square$

## 6. Support lemma

**Lemma 6.1. [proved]** For every entire $g$ and all $R,\varepsilon>0$: $P\bigl(\sup_{|z|\le R}|f(z)-g(z)|<\varepsilon\bigr)>0$.

*Proof.* Write $g=\sum g_kz^k$.
- **Tail of $g$.** Choose $N$ with $\sum_{k>N}|g_k|R^k<\varepsilon/3$.
- **Tail of $f$.** Since $E|\xi_k|=\sqrt\pi/2$,
  $$E\sup_{|z|\le R}\Bigl|\sum_{k>N}\xi_kz^k/\sqrt{k!}\Bigr|\le\frac{\sqrt\pi}2\sum_{k>N}\frac{R^k}{\sqrt{k!}}\to0 .$$
  Enlarging $N$, Markov's inequality makes the event $E_{\rm tail}=\{\sup_{|z|\le R}|\sum_{k>N}\dots|<\varepsilon/3\}$ have
  probability $\ge1/2$.
- **Head.** The event $E_{\rm head}=\{|\xi_k-\sqrt{k!}\,g_k|\,R^k/\sqrt{k!}<\varepsilon/(3(N+1)),\ k\le N\}$ has positive
  probability, because complex Gaussians have positive density everywhere.
- $E_{\rm head}$ is independent of $E_{\rm tail}$. On $E_{\rm head}\cap E_{\rm tail}$ the three error terms sum to less than
  $\varepsilon$. The supremum is over a countable dense set, so all events are measurable. $\square$

Hence $P(A_D)>0$ and $P(A_B)>0$, where
$$A_D=\{\sup_{|z|\le3}|f-g_D|\le10^{-7}\}\quad\text{and}\quad A_B=\{\sup_{|z|\le3.5}|f-g_B|\le10^{-7}\}.$$

## 7. Counting lemmas (on $\Omega_0$)

**Lemma 7.1 (sides of separatrices). [proved; standard, sketched]** Let $s$ be a saddle with descending separatrices
$\delta_1,\delta_2$ ending at zeros $a_1,a_2$ (by (S3)), and ascending separatrices $\sigma_1,\sigma_2$.

* (a) Near $s$, the four open quadrants cut out by the $C^1$ curves $\delta_1\cup\{s\}\cup\delta_2$ and
  $\sigma_1\cup\{s\}\cup\sigma_2$ lie in $B(a_j)$, according to which $\delta_j$ bounds the quadrant.
* (b) For $p\in\sigma_i$ and small $\rho$, the two components of $B(p,\rho)\setminus\sigma_i$ lie in $B(a_1)$ and $B(a_2)$. In
  particular $\sigma_i$ lies in no basin and $\sigma_i\subset\partial B(a_1)\cap\partial B(a_2)$.
* (c) The same holds for the ascending flow, with maxima in place of zeros and ascending basins $A(m)$ in place of basins.

*Sketch.*
- Every zero has a closed disk around it into which $-\nabla U$ flows radially, since $\nabla U\sim k\,\overline{(z-a)^{-1}}$.
  So trajectories entering that disk end at $a$.
- By Hartman–Grobman (a $C^1$ field with a hyperbolic equilibrium is locally topologically conjugate to its linearisation), a
  point of a quadrant close to $\sigma_i$ leaves a small neighbourhood of $s$ close to the $\delta_j$ bounding that quadrant.
- By continuous dependence on initial data over the finite time $\delta_j$ needs to reach the disk around $a_j$, the point then
  follows $\delta_j$ into that disk.
- For (b), follow $\sigma_i$ backwards from $p$ to a neighbourhood of $s$ (finite time, continuous dependence) and apply (a).
- (c) is identical, using a trapping disk at each non-degenerate maximum. $\square$

**Lemma 7.2 ($N\le S$). [proved, conditional on (S1)–(S3)]** For every zero $a$,
$$N(a)\le\#\{\text{saddles with exactly one descending separatrix ending at }a\}\le S(a).$$
If $a$ is an end of a double edge, the first inequality is strict, so $N(a)\le S(a)-1$ when $S(a)<\infty$.

*Proof.* Let $B(b)$, $b\ne a$, be a neighbour of $B(a)$, sharing a gradient curve $\gamma\subset\partial B(a)\cap\partial B(b)$.
- Points of $\partial B(a)$ lie in no basin. By (S2), (S3) such a point is critical or lies on an ascending separatrix. So
  $\gamma$ is an ascending separatrix of some saddle $s$.
- By Lemma 7.1(b), the points of $B(a)$ near $\gamma$ lie in $B(a_1(s))\cup B(a_2(s))$, so $a\in\{a_1(s),a_2(s)\}$; likewise
  for $b$. As $a\ne b$, the saddle $s$ has exactly one descending separatrix at $a$, and the other one ends at $b$.
- Choosing one such $s$ for each neighbour gives an injective map, because $b$ is determined by $s$.
- For a double edge $(s_+,s_-)$ between $a$ and $b$, both saddles are in the set but only one neighbour, $B(b)$, corresponds to
  them. This gives the strict inequality. $\square$

**Remark 7.3 (where (S3) enters). [proved]** If a descending separatrix of $s$ ends at a saddle $s'$, the two sides of the
ascending separatrices of $s$ may meet up to three basins, and the injection above breaks. We do not claim an explicit
counterexample to $N\le S$.

**Lemma 7.4 (sectors; $M\le\deg$). [proved, conditional on (S1)–(S4)]** Let $m$ be a maximum and let $V_\eta$ be the component of
$\{U>U(m)-\eta\}$ containing $m$, for small $\eta$. Then:

1. $V_\eta$ is an open disk with smooth boundary (Morse lemma), every ascending trajectory entering it converges to $m$, and each of the
   $k=\deg(m)$ separatrices ending at $m$ meets $V_\eta$ in one arc from $\partial V_\eta$ to $m$.
2. $k\ge1$, and these arcs cut $V_\eta$ into $k$ sectors, each contained in one basin.
3. The basins having $m$ in their closure are exactly the basins of the sectors. Hence $M(m)\le\deg(m)$.

*Proof.*
- $U$ increases along ascending trajectories, so $V_\eta$ traps them; LaSalle gives convergence to $m$.
- Points of $V_\eta\setminus\{m\}$ either lie in a basin or descend to a saddle, i.e. lie on an ascending separatrix, which must
  end at $m$.
- $k\ge1$: otherwise a punctured neighbourhood of $m$ lies in one basin $B(a)$. But $B(a)=\bigcup_t\varphi_{-t}(\Delta_a)$ is an
  increasing union of topological disks, hence simply connected, and $m\notin B(a)$. Contradiction.
- Sectors are connected and disjoint from separatrices, hence each lies in one basin.
- A basin $B$ with $m\in\overline B$ meets $V_\eta$ off the separatrices, so it contains a sector. $\square$

**Lemma 7.5 (bridges). [proved, conditional on (S0)–(S4)]** Let both ascending separatrices $\sigma_1,\sigma_2$ of a saddle $s$ end
at the same maximum $m$, and let $C=\sigma_1\cup\sigma_2\cup\{s,m\}$ (a Jordan curve). Then:

1. The descending separatrices of $s$ end at zeros $a_{\rm in}\in\mathrm{int}\,C$ and $a_{\rm out}\in\mathrm{ext}\,C$, so
   $a_{\rm in}\ne a_{\rm out}$.
2. $\deg(m)\ge3$.
3. $M(m)\le\deg(m)-1$.

*Proof.*

(i) The local unstable manifold of the ascending flow at $s$ is a $C^1$ arc of $C$, transverse to the descending directions. So
$\delta_{\rm in}$ and $\delta_{\rm out}$ start on opposite sides of $C$. They cannot cross $C$, which consists of two
trajectories and two equilibria; so $\mathrm{int}\,C$ and $\mathrm{ext}\,C$ are invariant. Hence each separatrix ends at a zero
on its own side (zeros are not on $C$).

(ii) Let $A(m)$ be the (open) ascending basin of $m$, and $S_m$ the set of saddles having an ascending separatrix that ends at
$m$.
- *Claim:* $\partial A(m)\subset Z_f\cup\bigcup_{s'\in S_m}(\{s'\}\cup\text{descending separatrices of }s')$. Take $p\in\partial
  A(m)$ that is not a zero.
  - If $p$ is not critical, its ascending end (S2) is not $m$ (since $A(m)$ is open) and not another maximum $m'$ (since $A(m')$
    is open and disjoint from $A(m)$). So it is a saddle $s'$, and $p$ lies on a descending separatrix of $s'$.
  - By Lemma 7.1(c), the points of $A(m)$ near $p$ force one ascending separatrix of $s'$ to end at $m$.
  - Critical $p$ are saddles in $S_m$ by the same argument.
- Suppose $S_m=\{s\}$. Then $\partial A(m)\subset X:=Z_f\cup\overline{\delta_{\rm in}\cup\delta_{\rm out}}\cup\{s\}$.
  - $X$ is an arc from $a_{\rm in}$ to $a_{\rm out}$ together with a closed discrete set, so $\mathbb C\setminus X$ is open and
    connected (arcs do not separate the plane).
  - $A(m)\setminus X$ is open and closed in $\mathbb C\setminus X$, and it is non-empty (it contains $m$). So $A(m)\supset
    \mathbb C\setminus X$.
  - By (S0) this set contains a saddle $s''\ne s$, which is not on $X$. But $s''\notin A(m)$. Contradiction.
- Hence $|S_m|\ge2$ and $\deg(m)\ge3$.

(iii) Inside $V_\eta$, the cross-cut $(\sigma_1\cup\sigma_2)\cap V_\eta$ splits $V_\eta$ into $V_{\rm in}\subset\mathrm{int}\,C$
and $V_{\rm out}\subset\mathrm{ext}\,C$.
- Since $\mathrm{int}\,C$ is invariant, points of $V_{\rm in}$ descend inside $C$. So by Lemma 7.1(b), the inner side of each
  $\sigma_i$ near $m$ lies in $B(a_{\rm in})$; likewise the outer sides lie in $B(a_{\rm out})$.
- By (ii) a third separatrix $\tau$ ends at $m$; it lies in $V_{\rm in}$ or in $V_{\rm out}$. On that side, the sector adjacent
  to $\sigma_1$ and the sector adjacent to $\sigma_2$ are different (they are separated by $\tau$) but lie in the same basin.
- So the $\deg(m)$ sectors carry at most $\deg(m)-1$ distinct basins (Lemma 7.4). $\square$

## 8. Theorem B

**Theorem B. [conditional on Theorem A (A-i, A-ii), (S0)–(S4), measurability of $N_0$ and $M$; Props. D and B are
computer-assisted, audit pending]**

1. $P(N_0<S_0)\ge P(A_D)>0$, and $E N_0\le\frac83-P(A_D)<\frac83$.
2. $P^0_{\max}(M<\deg)\ge3\pi P(A_B)>0$, and $E^0_{\max}M\le8-3\pi P(A_B)<8$.

*Proof.*

(i) Let $q=-Z_0$ and $A_D^q=\{T_qf\in\mathcal F_D\}$. Then $P(A_D^q)=P(A_D)$ by §1.2.
- On $A_D^q\cap\Omega_0$, Proposition D applies to $T_qf$. Since $U_f(z)=U_{T_qf}(z-q)$, the function $f$ has a double edge
  $(s_\pm+q)$ between $a_\pm+q$, and $D_++q=\{|z|\le0.15\}\subset B_f(a_++q)$.
- So the sink of $B_0$ is $a_0=a_++q$. By Lemma 7.2, $N_0\le S_0-1$, with $S_0<\infty$ by (S4).
- Therefore $P(N_0<S_0)\ge P(A_D)$, which is positive by Lemma 6.1. Moreover $E(S_0-N_0)\ge P(S_0-N_0\ge1)\ge P(A_D)$ because
  $S_0-N_0\ge0$ (Lemma 7.2), and $ES_0=8/3$ by (A-i).

(ii) Let $q'=\frac12+\frac i2-M_0$ and $A_B^{q'}=\{T_{q'}f\in\mathcal F_B\}$.
- On $A_B^{q'}\cap\Omega_0$, Proposition B gives a bridge of $f$ at a maximum $m\in D_m+q'=\{|z-\frac{1+i}2|\le0.4\}\subset
  [0,1)^2$.
- Lemma 7.5 gives $(\deg-M)(m)\ge1$. Since $\deg-M\ge0$ everywhere (Lemma 7.4),
  $$E\sum_{m\in\Pi_{\max}\cap[0,1)^2}(\deg-M)(m)\ \ge\ P(A_B).$$
- Multiplying by $1/\lambda_{\max}=3\pi$ and using (A-ii) ($E^0_{\max}\deg=8<\infty$) gives both claims of (ii). $\square$

**Remarks.**
- As the killer noted, a double edge alone never gives $M<\deg$: the face of the degree-2 maximum carries two distinct basins.
  The bridge is what drives (ii).
- After the translation by $q$, the double edge (its two saddles, its two zeros and the zero disks) lies within distance $3.1$ of
  the origin ("near the origin"), and the origin lies in the basin of one of its ends. The configuration in (i) is case (D) of
  the task; case (L) is not used.

## 9. Loop saddles (L): restrictions and status

Fix a saddle $s$ and put $G_s(z)=f(z)e^{-z\bar s}$ and
$$W_s(z):=U(z)+\tfrac12|z-s|^2=\log|G_s(z)|+\tfrac12|s|^2 .$$
$W_s$ is harmonic off the zeros, $W_s(s)=U(s)$, and $G_s'(s)=0$ (because $\nabla W_s(s)=\nabla U(s)=0$).
$\mathrm{Hess}\,W_s=\mathrm{Hess}\,U+I$ has eigenvalues $\pm|w(s)|$, with the same eigenvectors as $\mathrm{Hess}\,U(s)$.

**Lemma 9.1 (two-zero lemma). [proved]** If $\Omega$ is a Jordan domain with rectifiable boundary, $s\in\Omega$, and $U>U(s)$ on
$\partial\Omega$, then $f$ has at least two zeros in $\Omega$, counted with multiplicity.

*Proof.* On $\partial\Omega$, $W_s\ge U>U(s)$, i.e. $|G_s|>|G_s(s)|$. By Rouché, $G_s$ and $G_s-G_s(s)$ have the same number of
zeros in $\Omega$. The latter has a zero of order $\ge2$ at $s$. $\square$

**Lemma 9.2 (max-modulus obstruction). [proved]** The two descending directions at $s$ lie in different components of
$\{W_s<U(s)\}$. Consequently, if $s$ is a loop saddle (both descending separatrices end at the same zero), some point $z$ on them
satisfies
$$U(s)-U(z)\le\tfrac12|z-s|^2 .$$

*Proof.*
- Components of $\{|G_s|>c\}$ are unbounded by the maximum principle.
- If the two local sectors of $\{W_s<U(s)\}$ at $s$ were joined inside $\{W_s<U(s)\}$, the joining path plus $s$ would be a
  closed curve enclosing one of the two local sectors of $\{W_s>U(s)\}$ in a bounded component. That is impossible.
- For a loop at $a$, the curve $\delta_1\cup\delta_2\cup\{a\}$ (where $W_s(a)=-\infty$) would be such a joining path, unless
  $W_s\ge U(s)$ somewhere on it. $\square$

**Lemma 9.3 (area identities). [proved — sketch; on $\Omega_0$, simple zeros]** These are not used for Theorem B. Use
$\Delta U=2\pi\sum\delta_a-2$ and the divergence theorem on the region minus small disks around the zeros on its boundary.
- Gradient curves carry zero flux of $\nabla U$.
- A corner of interior angle $\theta$ at a simple zero contributes flux $-\theta+O(r)$, since $\partial_rU=1/r+O(1)$.
- Saddle corners have angle $\pi$ and contribute $O(r)$.

1. A loop pocket bounded by $\delta_1\cup\delta_2\cup\{s,a\}$, with $k$ zeros inside and interior angle $\theta$ at $a$, has area
   $\pi k+\theta/2$.
2. A face $A(m)$ has area $\frac12\sum$ (its interior angles at the zeros on its boundary).
3. A region containing exactly one zero, with $-\nabla U$ pointing strictly inward on its boundary, has area $<\pi$.

**Status of (L). [open]**
- No explicit $g$ with a robust loop saddle was found. Lemma 9.2 explains the difficulty: along descending separatrices $U$
  usually drops faster than $\frac12|z-s|^2$.
- The smallest concrete missing piece is an explicit entire $g$ with a saddle $s$ of $U_g$ whose two descending separatrices
  both enter the same zero-disk of Lemma 2.3 type, with positive margins. Positive margins means that one can draw trapping walls
  with strict inflow along each separatrix, as in §4. By Lemma 9.2, such a $g$ must have a point $z$ on the loop with
  $U_g(s)-U_g(z)\le\frac12|z-s|^2$.

  Once such a $g$ is found, the machinery of §§2–4 would certify it verbatim (two walls per separatrix, a saddle box, a zero
  disk, and a cover of the two corridors).

## 10. Numerical evidence [numerical]

All runs are exploration only (float RK4 tracing, Taylor degree 150, window $|z|\le3$). The repository ignores `*.log`, so
all logs named below are also concatenated in `scratch_B/numerics_logs.txt`.

* `explore_gef.py`: 210 samples, 4,415 saddles, 1,101 maxima. No loop saddles and no double edges; 2 near-ties flagged as
  unresolved by the tracer (logs `scratch_B/explore_*.log`).
* `degstats.py`: 420 further samples, 11,373 saddles. No loops, no double edges, 2 flagged (logs `deg_*.log`). The degree
  histogram of maxima has its mode at 7–8.
* `check_deg2.py`: all 14 maxima to which the fast tracer gave degree $\le2$ were re-traced with a stiff-safe tracer and have
  degree 3 or 4 (`chk2_*.log`).
* `realgef.py`: 84 real-coefficient samples, no loops, no multi-edges (`real_*.log`).
* `births2.py`: along homotopies $\cos t\,g_0+\sin t\,g_1$, 10 births of saddle–maximum pairs, with newborn maxima of degree 3–7
  (`births_*.log`).
* `wcheck.py` (seeds 500–505): the strict inequality $W_s<U(s)$ holds along the whole descending separatrix for 167 of 168
  separatrices. The exception has $\max(W_s-U(s))=0.0595$. So Lemma 9.2 alone cannot exclude loops (`wcheck_500.log`).
* `moat_lp.py`: an LP template for a real-symmetric loop. It places a zero at $0$, an inner maximum, a saddle, a low "moat"
  circle and a high outer circle, with $U=\log|z|-\frac12|z|^2+\sum_{k\le K}\beta_k\mathrm{Re}\,z^k$ and $|\beta_k|\le100$. It
  is infeasible with positive margin for all 30 parameter sets tried; the best optimal margin is $-0.052$ (`moat_lp_scan.log`).
* Consistent with the ledger: double edges are rare, while bridges are common (the killer reports about 8% of maxima).

## 11. Failed routes [failed]

* Symmetric fold / cusp $g=(z^2-1)e^{b_1z^2+b_2z^4}$ (`sym_fold.py`, `cusp_design.py`). With $b_1\ge\frac12$ (origin a
  maximum), the parameter range producing the saddle pair required $b_2\gtrsim0.55$. There the descending separatrices of the
  axis saddles escaped to the diagonal sinks created by $e^{b_2z^4}$ instead of reaching $\pm1$.
* Pitchfork family $(z^2-c)e^{az^2+bz^4}$ with unfolding $A\ge0.03$ (`cusp3.py`). The separatrices escape, driven by the outward
  drift of $-\frac12|z|^2$ and the diagonal sinks. The side-saddle barrier hugs the imaginary axis, so only a thin corridor
  remains. Hence the weak unfolding $A=1/82$ in Proposition D, and the small wall angle ($0.02$) of its walls.
* Even designs $(z^2-a^2)(z^2+b^2)e^{H(z^2)}$ with 3–4 free coefficients of $H$ (`even_design*.py`): no configuration with
  margins above about $10^{-5}$. A near-degenerate sextic triple-edge candidate (margins about $10^{-5}$) was not pursued.
* Loop designs: `explore_spur*.py`, `explore_lens.py`, `fold_scan.py`, `explore_sym.py`, and the moat LP. Nothing robust was
  found.

## 12. Reproducibility

Environment: Python 3.12.3, python-flint 0.9.0, numpy 2.5.5, scipy 1.18.1, mpmath 1.3.0.

```
cd targets/gef-basins/code_B
python3 verify_D.py --load     # certifies (D1)-(D6) for the stored wall; ~8 s;  prints ALL CHECKS PASSED
python3 verify_B.py --load     # certifies (B1)-(B5) for the stored walls; ~30-40 s; prints ALL CHECKS PASSED
python3 verify_D.py            # regenerates the wall (design_D.rotated_curve) and re-certifies
python3 verify_B.py            # regenerates W1, W2 (design_B.walls) and re-certifies
```

- Regeneration reproduced the stored certificates bit-for-bit on this machine.
- The certificate files are `scratch_B/verify_D_wall.txt` (727 vertices), `scratch_B/verify_B_W1.txt` (755) and
  `scratch_B/verify_B_W2.txt` (614). The outputs of the last runs are `scratch_B/verify_D_output.txt` and
  `scratch_B/verify_B_output.txt`.

**Audit checklist for the code.**

1. `ivlib.Model`: the formulas for $g',g''$, and the perturbation squares (radius $\varepsilon_r\ge10^{-7}$; $2\varepsilon_r$ for
   $f''$).
2. Comparison semantics (`selftest`) and the NaN-on-zero-division behaviour.
3. The coverings `check_segment` (padding $10^{-12}$) and `check_arc` ($\varphi$-range $[0,2\pi+0.01]$).
4. The normals in (D3) and (B2) against the orientations derived in §4 and §5.
5. The disk grids: cells skipped only if they miss the disk by $>10^{-6}$.
6. Cover selection: even–odd polygon membership plus padded Liang–Barsky edge tests; cells skipped only if all four corners are
   in the open disk with margin $10^{-9}$.
7. The radius guard in `Model.f012`.

An independent re-implementation with `mpmath.iv` of the predicates in (D1)–(D5) and (B1)–(B4) is the most effective audit.


## Post-audit fixes (coordinator, 2026-12-06 02:45 PT; from audit_hostile_B.md, verdict VALID WITH FIXES)
- F1: measurability of N_0 and M follows from Theorem A's Lemma 6.2 (constructor_A.md, with its post-audit fix F3): N and M are
  measurable functions of the (measurable) saddle–zero and saddle–maximum incidence point processes.
- Caveat made explicit: at the bridge configuration, deg(m) ≥ 3 and M(m) ≤ deg(m) − 1 hold for every f in the certified ball that lies
  in the almost-sure event of Theorem A / NSV (generic f); the unperturbed g_B itself has deg 2. The positive-probability conclusion only
  uses the ball intersected with the full-measure event, so the deduction is unaffected.
