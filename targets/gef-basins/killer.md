# gef-basins — KILLER report

Role: killer (2026-12-06). Task: (K1) try to prove that loop saddles and double adjacencies are impossible
(a.s. or deterministically); (K2) try to break C1–C4 of `NOTE.md` and the auxiliary claims.
Code, logs: `targets/gef-basins/scratch_K/` (experiment numbers `expN_*.py` below).
Tags: **[proved here]** = complete argument in this file, using only the a.s. facts of NSV quoted in NOTE §2 and
the hypotheses stated; **[conditional on X]**; **[numerical]** (evidence only); **[heuristic]**; **[failed]**.

## Notation and dictionary

$U=\log|f|-\tfrac12|z|^2$, $q=(f'/f)'$. At a critical point: $\det\mathrm{Hess}\,U=1-|q|^2$, eigenvalues $-1\pm|q|$,
ascending eigendirection $e^{-i\arg q/2}$, descending eigendirection $ie^{-i\arg q/2}$ (saddle iff $|q|>1$).

$G$ = skeleton (vertices = maxima, edges = saddles via their two ascending separatrices, faces = basins).
$G^*$ = dual map (vertices = zeros, edges = saddles via their two descending separatrices, faces = ascending basins
$A(m)$ of the maxima). Under the a.s. hypotheses (C2, no escape) these are dual plane multigraphs.

| configuration | in $G^*$ | in $G$ | effect |
|---|---|---|---|
| loop saddle (both descending separatrices at one zero) | loop | bridge | $N<S$ at that zero; $M<\deg$ at the maximum on the outer side of the loop |
| double adjacency (two saddles joining the same two zeros) | multiple edge | 2-edge cut | $N<S$ at both zeros; **no** effect on $M$ by itself |
| **skeleton loop** (both ascending separatrices of a saddle at one maximum) | bridge | loop | **$M<\deg$** at that maximum; no direct effect on $N$ (but see Lemma K1(4)) |

Exact criteria [proved here, §2.5]: $N(a)<S(a)$ iff $a$ carries a loop or a multiple edge of $G^*$;
$M(m)<\deg(m)$ iff the boundary walk of the face $A(m)$ of $G^*$ visits some zero twice.
NSV §12.3 themselves write that the skeleton "may have multiple edges and loops". If skeleton loops occur with
positive probability, then (given C3) this already contradicts their expectation $\mathbb E M=8$ (see §1.4).

## 0. Verdicts

| item | verdict | key reason |
|---|---|---|
| K1: obstruction to double adjacencies | **FAILS — no obstruction can exist** | explicit robust example $g_\delta(z)=(z^2+1)e^{-(1/2+\delta)z^2+z^4}$: a degree-2 maximum at $0$, saddles $\pm x_\delta$, $x_\delta\sim\sqrt\delta$, each joined to both $i$ and $-i$ (§1.2) |
| K1: obstruction to loop saddles | **OPEN** (no proof, no example) | every identity listed in the task is consistent with a petal (§1.1); loop saddles are forced in some configurations (Lemma K1) but none was found numerically (§1.3) |
| C1 Kac–Rice densities | **SURVIVES** | recomputed; Monte Carlo 0.4258 vs $4/(3\pi)=0.4244$, 0.1061 vs $1/(3\pi)=0.1061$ |
| C2 no saddle–saddle connection | **SURVIVES** | the Melnikov integral converges at both ends and is non-zero for some monomial (Mergelyan). The real-coefficient analogue is **false** (exp8), so the proof must perturb with complex coefficients |
| ascending separatrices end at maxima | **SURVIVES** (given C2) | NSV Lemma 7.3(i) is stated for both time directions; limit sets are single critical points |
| C3 mass transport / Palm identification | **SURVIVES** (given C2) | $U(\cdot+w)\overset d=U$ exactly; MTP with $\lvert B(a)\rvert=\pi$ for all basins |
| $N\le S$, $M\le\deg$ | **SURVIVES** | proofs in §2.5 ($\deg\ge1$ a.s.) |
| C4 $N$-part (double adjacency $\Rightarrow\mathbb E N_0<8/3$) | **SURVIVES** [conditional on C2, C3, Lemma K3] | the effect is numerically invisible: no $N<S$ among 1 797 zeros (exp10), and no loop or double adjacency among 13 108 saddles (exp6) |
| C4 $M$-part ("similarly $\mathbb E^0_{\max}M<8$") | **KILLED as an inference — REPAIRED** | a double adjacency never produces $M<\deg$. Fix: skeleton loops (Lemma K1(2)–(3) + Lemma K2, e.g. $g=ze^{cz}$) force $M\le\deg-1$. They are common: 0.080 per maximum, and 2.5% of zeros have $S=1$ (exp10) |

---

## 1. K1

### 1.1 The identities, and why none of them obstructs a petal

Petal = bounded region $\Omega$ enclosed by the two descending separatrices $\sigma_1,\sigma_2$ of a loop saddle $s$ at
a zero $a$; interior angle $\theta\in(0,2\pi)$ at $a$, angle $\pi$ at $s$; $k$ = number of zeros in $\Omega$.

- (I1) Flux identity (NSV area argument applied to $\Omega$): $|\Omega|=k\pi+\theta/2$. Every petal with $k=0$
  contains an innermost one: one maximum, no other critical points. Indeed, inside a zero-free petal the number of
  maxima minus the number of saddles is 1 (index count), and every saddle inside is a loop saddle at $a$, since $a$
  is the only zero in $\bar\Omega$. An innermost petal is the ascending basin of a degree-1 maximum (a leaf of $G$),
  and $|\Omega|=\theta/2<\pi$.
- (I2) Put $a=0$ via the isometry $T_a$ and write $g=z\,e^{\Phi}$ near $\bar\Omega$. With $\Psi=\mathrm{Im}\,\Phi$ and polar
  coordinates $(r,\phi)$ at $a$, every gradient curve satisfies $d\Psi=(r^2-1)\,d\phi$. This is the statement
  $*dU=d\Theta-r^2d\phi=0$ on gradient curves, with $\Theta=\arg g$. Integrating it around $\partial\Omega$ gives back
  exactly (I1); integrating along the inner curves from the maximum $m$ to $a$ gives
  $\int_{\Gamma_\alpha}r^2d\phi=\mathrm{const}+\alpha$, which is the differential form of (I1).
  **[failed as an obstruction]**
- (I3) Index identity: a Jordan curve just inside $\partial\Omega$ encloses one maximum (index $+1$). One just outside
  encloses the maximum, the zero and the saddle ($1+1-1=+1$). Consistent. **[failed]**
- (I4) **Torsion bound [proved here]:** if $m$ is a maximum in a petal (any $k$), then $U(m)-U(s)\le|\Omega|/(2\pi)$.
  *Proof.* Let $w=U-U(s)$ and $h$ the torsion function, $\Delta h=-2$ in $\Omega$, $h=0$ on $\partial\Omega$. Then
  $\Delta(w-h)=2\pi\sum_{b\in\Omega}\delta_b\ge0$, $w-h$ is bounded above, and $w-h\le0$ on $\partial\Omega\setminus\{a\}$
  (since $U<U(s)$ along $\sigma_j$). The maximum principle (one boundary point is polar) gives $w\le h$. Talenti's
  comparison gives $\max h\le R^2/2$ with $\pi R^2=|\Omega|$. $\square$
  For $k=0$: $U(m)-U(s)\le\theta/(4\pi)<\tfrac12$. This is a constraint, not a contradiction.
- (I5) Hopf lemma at the boundary point $s$, where $\partial\Omega$ is smooth (the two separatrices form the
  $C^\infty$ unstable manifold): $\partial_\nu(w-h)(s)=-\partial_\nu h(s)>0$, consistent with $\nabla U(s)=0$. **[failed]**
- (I6) Maximum principle for the harmonic function $\log|g|=U+\tfrac12|z-w|^2+\mathrm{const}$ on $\Omega$, for every
  centre $w$: $U(m)-U(s)\le\tfrac12\max_{\zeta\in\partial\Omega}|\zeta-m|^2$, which is weaker than (I4). **[failed]**
- (I7) Superharmonicity and convexity: $U$ has no interior minimum, which is consistent with a petal (the petal
  contains only a maximum). The argument principle for $F=f'-\bar zf$ is (I3). **[failed]**

**Why the identities cannot see the difference — a degenerate petal.** For $f(z)=z$, $U_0=\log|z|-|z|^2/2$, the
sector $\{|\arg z|<\theta/2,\ |z|<1\}$ is bounded by two gradient curves and by the circle $|z|=1$ of (degenerate)
critical points. It satisfies (I1) with equality ($\theta/2$) and (I2)–(I7). A genuine petal is a non-degenerate
version of it. However, a small harmonic perturbation $\varepsilon\psi$ splits the critical circle into alternating
maxima and saddles whose descending directions are radial: one separatrix to $0$, one outwards. So at first order
in $\varepsilon$ there are no loops. Any obstruction must be non-perturbative, and any construction needs an
$O(1)$ deformation. **[heuristic]**

**Flux heuristic for the scarcity of petals.** In a nearly radial region around a zero (descending flux
$(1-r^2)$ per radian through the circle of radius $r$), a thin petal of angle $\theta$ closing off at radius $\rho$
has area about $\theta\rho^2/2+(\text{head})$. (I1) then forces the head to have area about $\theta(1-\rho^2)/2$,
which means the petal must reach the zero-flux radius $r\approx1$, where the surrounding ring of maxima and saddles
lives. So a fold localised strictly inside a basin cannot give an empty petal. A petal must either reach the ridge
of its basin or funnel (narrow neck, wide head). **[heuristic]**

### 1.2 Double adjacency: explicit robust example (the obstruction attempt fails)

$g_\delta(z)=(z^2+1)\exp\!\big(-(\tfrac12+\delta)z^2+z^4\big)$ is entire with real coefficients and even, so the gradient
flow commutes with $z\mapsto\bar z$ and $z\mapsto-\bar z$. Near $0$:
$U_\delta=(\tfrac12-\delta)\mathrm{Re}\,z^2+\tfrac12\mathrm{Re}\,z^4+\tfrac13\mathrm{Re}\,z^6-\tfrac12|z|^2+O(|z|^8)$, so
$U_\delta(x)=-\delta x^2+\tfrac12x^4+O(x^6)$ on $\mathbb R$ and $U_\delta=-\delta x^2-(1-\delta)y^2+O(|z|^4)$.

**Lemma K3** [conditional on continuity of strong unstable manifolds in a pitchfork unfolding, e.g.
Hirsch–Pugh–Shub, *Invariant manifolds*, LNM 583, Thm 5.1; numerically verified for
$\delta\in\{10^{-3},3\cdot10^{-3},10^{-2}\}$]. For all small $\delta>0$: $0$ is a non-degenerate maximum
($\mathrm{Hess}=\mathrm{diag}(-2\delta,-2+2\delta)$); $\pm x_\delta$ ($x_\delta^2=\delta+O(\delta^2)$) are non-degenerate saddles with
vertical descending directions; and the upper (lower) descending separatrices of both saddles end at $i$ ($-i$). Hence
the max $0$ has degree 2 and $\{i,-i\}$ is a double adjacency.

*Proof sketch.*
- On $(0,i)$: $U_\delta(iy)=\log(1-y^2)+\delta y^2+y^4$, and $\tfrac{d}{dy}=2y\big(\delta+2y^2-\tfrac1{1-y^2}\big)<0$ for
  $y\in(0,1)$, $\delta<\tfrac12$ (since $(2t+\delta)(1-t)\le\tfrac12+\delta<1$). So the segment $(0,i)$ is a regular
  descending trajectory from $0$ to $i$.
- At $\delta=0$, the descending linearisation at $0$ has eigenvalues $2$ (vertical) and $0$ (horizontal). By symmetry
  its strong unstable manifold is the imaginary axis.
- The local unstable manifolds of the saddles $x_\delta\to0$ (eigenvalue $1+|q|\to2$) converge in $C^1$ to it. So the
  upper separatrix passes within $o(1)$ of $i/2$. By continuous dependence on initial data it then enters a trapping
  disc of the simple zero $i$.
- The symmetries $z\mapsto\bar z$ and $z\mapsto-\bar z$ handle the three other separatrices. $\square$

Numerics (exp3, exp7):
- With $\delta=10^{-3},3\cdot10^{-3},10^{-2}$ the saddles sit at $\pm0.0316,\pm0.0547,\pm0.0995$, and all four
  separatrices end at $\pm i$.
- The lens area equals $(\theta_i+\theta_{-i})/2$, as (I1) requires.
- The exp6 detector, run on the Taylor polynomial of $g_\delta$, reports exactly one double adjacency.

Robustness (exp7): I added random non-symmetric GEF-type perturbations $\varepsilon\sum\xi_kz^k/\sqrt{k!}$ at
$\delta=10^{-2}$. Whenever the maximum and both saddles survived, the double adjacency survived: 3/4 runs at
$\varepsilon=10^{-3}$, 1/4 at $3\cdot10^{-3}$, 0/4 at $10^{-2}$. Larger tilts collapse the three critical points into one
saddle; the tolerance scales like $\delta^{3/2}$. So the configuration is open, but its region is small, which matches
its numerical rarity.

**Positive probability for the GEF** [conditional on standard structural stability; C2 is not needed here]: the GEF has full
support in $H(\mathbb C)$ (locally uniform topology), so $\mathbb P(\sup_{|z|\le r}|f-g_\delta|<\varepsilon)>0$ for every $r$
and $\varepsilon$. Then:
- $\log|f/g_\delta|$ is $C^2$-small on compacts avoiding $\pm i$ (Cauchy estimates).
- Hurwitz gives simple zeros near $\pm i$, with trapping discs where $\nabla U$ points inwards.
- Hyperbolic critical points and finite separatrix arcs persist.

So double adjacencies have positive intensity, hence $\mathbb P^0(N<S)>0$.

### 1.3 Loop saddles: forced by some configurations, never observed

**Lemma K1 (skeleton loops)** [proved here; uses NSV Lemma 7.3, a.s. boundedness of ascending basins from the
proof of NSV Thm 1.1 (all curves meeting a compact $K$ stay in a compact $\tilde K$), and C2].

Setup. Let $s$ be a saddle whose ascending separatrices $\gamma_1,\gamma_2$ both end at the same maximum $m$. Let
$J=\gamma_1\cup\gamma_2\cup\{s,m\}$ and $R$ its interior. Let $a$ and $b$ be the sinks of the descending separatrices of
$s$ pointing into and out of $R$.

Claims:
1. $a\ne b$.
2. $\deg(m)\ge3$.
3. $M(m)\le\deg(m)-1$.
4. Let $j$ be the number of further ascending separatrices arriving at $m$ inside $R$, or outside $R$.
   - If $j=1$, that separatrix belongs to a loop saddle (at $a$, respectively $b$).
   - If $j=2$, its two saddles $s',s''$ form a double adjacency (or loops), unless $s'=s''$.

*Proof.*
- **Sectors at $m$.** Take $V$ = the component of $\{U>U(m)-\epsilon\}$ containing $m$, which is forward invariant for
  the ascending flow. The singular curves meeting $V$ are exactly the ascending separatrices arriving at $m$, and
  they are finitely many. So each component ("sector") of $V\setminus(\{m\}\cup\text{separatrices})$ lies in a single
  basin. On each side of $\gamma_i$, a thin strip from near $s$ to near $m$ is connected and free of singular curves.
  Near $s$, the strip lies in the quadrant of the descending separatrix on that side. So the sides of $\gamma_i$
  facing $R$ lie in $B(a)$, and the other sides lie in $B(b)$.
- **Claim 1.** The outer separatrix cannot cross $J$, which is made of trajectories, $s$ and $m$. So $b\notin\bar R$
  while $a\in R$.
- **Claim 2.** If $\deg(m)=2$, the only saddle on $\partial A(m)$ is $s$: each saddle on $\partial A(m)$ sends an ascending
  separatrix into $A(m)$, and that separatrix ends at $m$. Boundary points of $A(m)$ ascend to saddles, so
  $\partial A(m)$ lies in the arc $\Lambda=\bar\sigma_{in}\cup\bar\sigma_{out}$. Since $\mathbb C\setminus\Lambda$ is connected,
  $A(m)=\mathbb C\setminus\Lambda$, which is unbounded. That contradicts the a.s. boundedness of $A(m)$.
- **Claim 3.** By claim 2, $R$ or its exterior contains at least two sectors at $m$. Its two extreme sectors (adjacent
  to $\gamma_1$ and $\gamma_2$) are distinct and lie in the same basin, $B(a)$ or $B(b)$.
- **Claim 4.**
  - $j=1$: both sides of the extra separatrix lie in the same basin, $B(b)$ (or $B(a)$). The two sides of an ascending
    separatrix lie in the basins of the two sinks of its saddle, so that saddle is a loop saddle.
  - $j=2$: the sectors read $B(b)\,|\,B(c)\,|\,B(b)$, so $s'$ and $s''$ both join $b$ and $c$. $\square$

So an obstruction to loop saddles would imply the following odd rule: at every skeleton-loop maximum, each side
carries either no extra separatrices or at least two. (Exactly two, from different saddles, would give a double
adjacency.) Numerically, the 15 maxima with $M<\deg$ in exp10 have degree 10–20, and 14 of them carry a detected
skeleton loop. The basin $B(b)$ wraps around the island $B(a)$, so the maximum sits on a long boundary and has high
degree, far above 3 or 4. That explains why loops and double adjacencies are invisible while skeleton loops are
common. **[numerical]**

**Lemma K2 (deterministic skeleton loop)** [proved here]. Let $g(z)=ze^{cz}$ with $c>0$, so
$U=\log|z|-\tfrac12|z-c|^2+\tfrac{c^2}2$.
- Critical points satisfy $1+cz=|z|^2$, so $z$ is real and $x^2-cx-1=0$. This gives exactly the maximum
  $x_+=\frac{c+\sqrt{c^2+4}}2>1$ ($|q|=x_+^{-2}<1$) and the saddle $x_-\in(-1,0)$ ($q=-x_-^{-2}<-1$, ascending direction vertical).
- $U\to-\infty$ at $\infty$ and at $0$, so every ascending curve stays in a compact superlevel set and converges to
  a critical point of larger value. Hence both ascending separatrices of $x_-$ end at $x_+$.
- They enclose $B(0)$, and $S(0)=1$. Numerically (exp9), the enclosed area is $3.141591$ for $c=0.3,1,2$.
- The configuration involves only $C^1$ data on a compact set avoiding $0$ (hyperbolic saddle, non-degenerate
  maximum, compact separatrix arcs entering its attraction neighbourhood). So it persists under small perturbations,
  and by the support theorem **skeleton loops have positive intensity for the GEF** [conditional only on standard
  structural stability].

Why real-symmetric constructions of loop saddles fail [heuristic + numerical]:
- A real critical point $x$ with $q>1$ (a "dip": vertical descending directions, mirror-image separatrices) is a loop
  saddle iff its upper separatrix ends at a real zero.
- With Hadamard-type expansions, $q(x)=-\sum_a(x-a)^{-2}+\dots$. A conjugate pair $x+u\pm iy$ contributes
  $2(y^2-u^2)/(u^2+y^2)^2$, which is positive only inside the 45° cone above $x$; real zeros contribute negatively.
  So every dip is produced by a nearby conjugate pair in its cone, and that pair captures the vertical separatrix.
- exp11b (real GEF, 24 dips): the end zero $c$ always satisfies $|\mathrm{Re}\,c-x|\le0.153$ and $\mathrm{Im}\,c\le0.944$
  (median 0.57).
- exp11 tried pushing the end pair onto the axis, which would turn the separatrix into a loop if the dip survived.
  In 36/36 attempts the dip was destroyed (it is the pair's own dip).
- exp4: 0 loops among 1 071 real dips of the real GEF (every upper separatrix ended at a non-real zero; no
  inconclusive traces).

Other families tried (all **[failed]** to produce a loop):
- exp1, $ze^{cz^3/3}$: the outer real saddle's separatrices escape to $\infty$.
- exp2, $ze^{\alpha z+\beta z^2/2}$ ($|\beta|<1$; at most 4 critical points): no loop saddle at the zero in any of
  the 462 scanned configurations with two saddles.
- exp5/exp5b, threefold $z\exp(H(z^3))$, $H$ cubic, with prescribed critical points $x_m<x_s<x_2$ on the ray
  $\arg z=0$, $x_s$ a dip: the vertical separatrix of $x_s$ is confined to the sector $0<\arg z<\pi/3$, where $0$ is
  the only zero. In all 1 311 designs it escaped to $\infty$ (only 11 designs make both $x_m,x_2$ genuine maxima; in
  the others they are saddles, which does not matter for the loop property).
- exp12, $z(z-b)e^{cz+dz^3}$ with an island-plus-ring design: 400 configurations, 34 dips; every separatrix escaped
  through the cubic's sectors.

Complex GEF (exp6: 800 samples, $N=170$ terms, window $|z|<3.5$): 13 108 saddles, 3 266 maxima, **0 loop saddles,
0 double adjacencies** [numerical; the detector was validated on $g_\delta$, exp7].

**Smallest missing lemma (loops):** one entire $g$ with a hyperbolic loop saddle. The support theorem and stability
then give positive intensity. By Lemma K1 it suffices to find a skeleton-loop maximum with exactly one extra
separatrix on one side. Conversely, an obstruction must explain why this never happens.

### 1.4 Consequences for Theorem B
- $\mathbb E N_0<8/3$: follows from double adjacencies alone (Lemma K3 + support + C2 + C3). Loop saddles are **not**
  needed. Numerically the deficit is below about $10^{-3}$ (exp6/exp10: no zero with $N<S$ seen).
- $\mathbb E^0_{\max}M<8$: does **not** follow from double adjacencies. It does follow from skeleton loops
  (Lemma K1(2)–(3) + Lemma K2 + C3 for maxima): $\mathbb E^0_{\max}M\le8-\mathbb P^0_{\max}(\text{skeleton loop at }m)<8$.
  Numerically (exp10, 200 samples): skeleton loops have intensity 0.00849 per unit area, i.e. 0.080 per maximum.
  So $8-\mathbb E^0_{\max}M\gtrsim0.08$, assuming distinct skeleton loops mostly sit at distinct maxima.
  Among the 464 maxima whose polygon was complete in the window (a selection biased towards low degree, mean
  degree 7.12), $\mathbb P(M<\deg)=0.032$ and the mean deficit is $0.037$. **[numerical]**

---

## 2. K2

### 2.1 C1 (intensities) — SURVIVES
- $F=f'-\bar zf$; $F(0)=\xi_1$, $\partial F(0)=f''(0)=\sqrt2\xi_2$, $\bar\partial F(0)=-\xi_0$, independent.
- $\det DF(0)=2|\xi_2|^2-|\xi_0|^2=-|f(0)|^2\det\mathrm{Hess}\,U(0)$, so saddle $\iff X:=2E_2-E_0>0$, with $E_i$ i.i.d.
  Exp(1).
- $\mathbb P(X>t)=\mathbb E e^{-(t+E_0)/2}=\tfrac23e^{-t/2}$ gives $\mathbb EX_+=\tfrac43$. $\mathbb P(X<-t)=\mathbb E e^{-t-2E_2}=\tfrac13e^{-t}$
  gives $\mathbb EX_-=\tfrac13$.
- Kac–Rice: densities $\pi^{-1}\mathbb EX_\pm$ = $\frac4{3\pi}$ (saddles), $\frac1{3\pi}$ (maxima); zeros $\frac1{4\pi}\Delta\log e^{|z|^2}=\frac1\pi$.
  Euler: $\tfrac13-\tfrac43+1=0$.
- NOTE has the correct $1-|q|^2$; the source's Lemma 7.1 omits the square. At a critical point $|q|^2=2|\xi_2|^2/|\xi_0|^2$,
  consistent.
- Monte Carlo (exp6): saddle density $13108/30787.6=0.4258$, maximum density $3266/30787.6=0.1061$.

### 2.2 C2 (no saddle–saddle connection) — SURVIVES (with a warning)
Splitting derivative along a connection $\gamma$ from $s_1$ to $s_2$, with $X=-\nabla U$ ($\mathrm{div}X=2$) and
$\psi=\mathrm{Re}(h/f)$:
$M(h)=\int_{\mathbb R}e^{-2\tau}\,\nabla U\wedge\nabla\psi\,(\gamma(\tau))\,d\tau$. This is the formula of the NOTE ledger,
since $\nabla U\wedge\nabla\psi=\mathrm{Im}\,(G\,\overline{(h/f)'})$ with $G=f'/f-\bar z$.

Convergence:
- As $\tau\to-\infty$, $|X|\asymp e^{(1+|q_1|)\tau}$, so the integrand is $O(e^{(|q_1|-1)\tau})$.
- As $\tau\to+\infty$, $|X|\asymp e^{(1-|q_2|)\tau}$, so the integrand is $O(e^{-(1+|q_2|)\tau})$.
- Both are integrable because $|q_j|>1$.

Non-vanishing:
- $\bar\gamma$ is an arc, so Mergelyan gives polynomials $p_n\to\chi$ uniformly on $\bar\gamma$ for any continuous $\chi$.
  Then $f\cdot(c+\int^zp_n)$ (entire), followed by its Taylor polynomials, gives polynomials $h_n$ with
  $(h_n/f)'\to\chi$ on $\bar\gamma$.
- Take $\chi$ with $-\bar\chi=i\rho X$, $\rho>0$. The integrand tends to $\rho|X|^2e^{-2\tau}>0$ (dominated convergence),
  so $M\not\equiv0$.
- $M(cz^j)=\mathrm{Re}(c\mu_j)$ is real-linear in $c$, so some $\mu_j\ne0$. The bad set of $\xi_j\in\mathbb C$ then lies
  locally in $C^1$ curves, and Fubini gives probability 0.
- The ingredients cited but not proved ($C^1$ dependence of local invariant manifolds on parameters; a countable
  cover of the bad set) are standard.

**Warning (verified):** for **real** coefficients ($\xi_k\sim N(0,1)$) the statement is false with positive probability.
The real axis is invariant. A dip ($q>1$, ascending along $\mathbb R$) next to a real saddle with $q<-1$ (descending
along $\mathbb R$) is joined to it by the real segment between them. exp8 found 76 such connections in 150 samples on
$[-3.5,3.5]$, about $0.072$ per unit length. So the proof must use non-real perturbations; Fubini over complex
$\xi_j$ does.

### 2.3 Every ascending separatrix ends at a maximum — SURVIVES (given C2)
- Escape. NSV Lemma 7.3(i) says curves "cannot escape to or come from infinity". The long gradient curve theorem
  is about unoriented curves joining $\partial Q(0,R)$ to $\partial Q(0,2R)$, and with Borel–Cantelli over dyadic $R$ every
  ascending curve is bounded a.s.
- Accumulation. The limit set is connected (bounded trajectory) and contained in the isolated set
  $\mathrm{Crit}\cup f^{-1}(0)$ (Lemma 7.2), so it is a single point. Along an ascending curve $U$ increases, so the point
  is not a zero, and gradient flows have no cycles. Saddles are excluded by C2; degenerate points have probability 0.

### 2.4 C3 (mass transport, Palm identification) — SURVIVES (given C2)
- With $\tilde f(z)=f(z+w)e^{-\bar wz-|w|^2/2}$ (again a GEF):
  $U(z+w)=\log|\tilde f(z)|+\mathrm{Re}(\bar wz)+\tfrac12|w|^2-\tfrac12|z+w|^2=\log|\tilde f(z)|-\tfrac12|z|^2$. So the whole flow
  structure is stationary, with no correction term.
- For $\Phi\ge0$, MTP with the transport "zero $a$ → Lebesgue on $B(a)$" and $|B(a)|=\pi$ for **all** basins
  (NSV Thm 1.1) gives $\mathbb E\Phi(\tau_{a_0}\omega)=\pi\cdot\frac1\pi\,\mathbb E^0\Phi$.
- Saddle → separatrix ends gives $\mathbb E^0S=2\cdot\frac{4/(3\pi)}{1/\pi}=\frac83$ (a loop saddle counts 2, consistently).
  Saddle → maxima gives $\mathbb E^0_{\max}\deg=8$.
- Hypotheses actually used: C2, no escape, a.e. point in a basin, finite intensities.
- Hidden-quantifier check: "area $\pi$" is needed simultaneously for all basins. NSV give this a.s. ✓.

### 2.5 $N\le S$ and $M\le\deg$ — SURVIVES [proved here]
- **Basin boundaries.** They consist of singular curves, i.e. ascending separatrices (NSV proof of Thm 1.1).
- **$N\le S$.** The two sides of an ascending separatrix of $s$ lie in the basins of the two sinks of $s$ (sector
  argument of Lemma K1). So $B(b)$ neighbours $B(a)$ iff some saddle has one descending separatrix to $a$ and one to
  $b\ne a$. Distinct $b$ give distinct saddles, each contributing 1 to $S(a)$, so $N(a)\le S(a)$. Equality fails iff
  there is a loop or a multiple edge at $a$.
- **$M\le\deg$.** The sectors at $m$ (Lemma K1) number $\deg(m)$, each in one basin, so $M(m)\le\deg(m)$, with $M<\deg$
  iff some basin occupies two sectors.
- **$\deg(m)\ge1$.** If no saddle lay on $\partial A(m)$, then $\partial A(m)$ would consist of zeros only, and
  $A(m)=\mathbb C$ minus a discrete set, which is impossible.
- **Kites.** Sector $i$ at $m$ is the kite $(m,s_i,a_i,s_{i+1})$ draining to $a_i$. So $M(m)$ is the number of distinct
  zeros on the polygon of $A(m)$, which gives the criterion in the dictionary.

### 2.6 C4 — see §1.2–1.4
- $N$-part: SURVIVES (double adjacency).
- $M$-part: the inference from a double adjacency is invalid. A multiple edge creates neither a loop nor a cut vertex
  in $G^*$, so no face walk repeats a zero. It is repaired by skeleton loops.

## 3. Numerical record (all in `scratch_K/`)
| exp | what | result |
|---|---|---|
| 3, 7 | pitchfork double adjacency $g_\delta$; detector validation; perturbations | double adjacency for $\delta=10^{-3},3\cdot10^{-3},10^{-2}$; robust whenever the 3 critical points survive |
| 4 | real GEF ($N=160$), real dips $q>1$; 9 runs (seeds 1, 11–18) | 0 loops / 1 071 dips |
| 6 | complex GEF, 800 samples | 13 108 saddles, 3 266 max; 0 loops, 0 double adjacencies; densities match C1 |
| 8 | real GEF saddle connections | 76 in 150 samples (C2 fails for real coefficients) |
| 9 | $ze^{cz}$ | skeleton loop, enclosed area $\pi$ to $2\cdot10^{-6}$ |
| 10 | complex GEF, full graph ($S,N,\deg,M$); 200 samples, statistics in $\lvert z\rvert<3$, critical points in $\lvert z\rvert<4.6$; only zeros/maxima with complete polygons counted | 1 797 zeros: mean $S=2.6633$ ($8/3=2.6667$), $N=S$ always; $S$-distribution $\{1:45,2:716,3:839,4:193,5:4\}$. 48 skeleton loops (0.080 per maximum). 464 complete maxima: 15 with $M<\deg$ (degrees 10–20; 14 at a detected skeleton loop). 0 loop saddles, 0 double adjacencies. Densities 0.4239 / 0.1054 |
| 11, 11b | push conjugate pair to the axis | 0/36; dips always captured by their own pair |
| 1, 2, 5/5b, 12 | designed families | no loop saddle (exp2: 462 two-saddle configurations; exp5b: 1 311 designs, all escape) |

Precision: DOP853 with rtol $10^{-10}$ to $10^{-11}$; zeros identified by Newton to $10^{-13}$. In exp10, 4 of
roughly 11 000 ascending traces (all saddles in $|z|<4.6$) failed to reach a maximum; the zeros and maxima whose
polygons involve them fail the completeness checks and were excluded.
Truncation at $N=160$–$170$ terms: the relative error of $f$ is below $10^{-40}$ on $|z|\le4.6$ (where critical points
are located) and below $10^{-8}$ on $|z|\le9$ (the tracing cut-off). Numerics are evidence only.

## 4. Recommendations to the coordinator
1. Replace "similarly $\mathbb E^0_{\max}M<8$" in C4 by the skeleton-loop route (Lemmas K1, K2). It is elementary and
   deterministic, and needs no loop saddle.
2. For the $N$-part, use the double adjacency of Lemma K3. The constructor should write the pitchfork limit
   rigorously (strong unstable manifold continuity), or give another model where the endpoints are forced by
   symmetry and invariant lines.
3. Do not claim loop saddles exist (OPEN). Do not quote numerical gaps for $8/3-\mathbb E N_0$ beyond "positive, below
   about $10^{-3}$ numerically".
4. In C2 state explicitly that complex coefficient perturbations are used. The real-coefficient analogue is false.
5. Cross-check with `computation.md` (independent code): it also finds no loop and no double edge (about
   $1.5\times10^6$ saddles), pendant zeros $\mathbb P(S=1)=0.02545$ (exp10: $45/1797=0.025$), and the same model
   $ze^{\beta z}$ for what it calls bridges (= skeleton loops here). Its suggestion to prove that the zero–saddle graph
   is a.s. simple is **false for double edges** by Lemma K3. That configuration needs a near-pitchfork (perturbation
   tolerance about $\delta^{3/2}$), so its probability is presumably tiny, which is consistent with both null counts
   **[heuristic]**. Only the loop half of that suggestion is still viable.
