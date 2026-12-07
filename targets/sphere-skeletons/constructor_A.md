# constructor_A — sphere-skeletons (N069 = P037-Q7)

Constructor A, session of 2026-12-07. Notation as in `NOTE.md` §2. Tags: [proved] = full proof written here (not yet
audited); [proved, known] = known result, re-proved or quoted with hypotheses; [conditional on X]; [numerical];
[conjecture]; [failed]. "New" = not found in NSV07, HPZ21 or the project papers `paper/gef-basins` [Iva1],
`paper/skeleton-topology` [Iva3].

**Summary of results (details below).**
- Thm 1 [proved; transfer of Iva3 Thm 1.4 with sphere-specific changes]: structure of the skeleton for MS configurations.
- Prop 2 [proved]: nondegeneracy of all critical points almost surely. Prop 3 [proved, standard]: realisation principle.
  Almost sure absence of saddle connections: [conditional on Lemma P (no persistent saddle connection)].
- Thm 4 [proved, new for this model; argument of Khavinson–Neumann]: critical points = fixed points of an anti-holomorphic
  rational map of degree $N-1$; maxima = attracting fixed points; hence $M\le 2N-4$ for $N\ge3$, sharp for $N=3,4,6,12$.
- Thm 5 [proved]: $\mathcal T_1$, $\mathcal T_2$ exactly; for $N=3$ both the figure-eight and the theta occur; every other
  candidate has a doubled edge or a loop in the dual zero graph.
- Families [proved]: dipoles $D_N$ ($N\ge3$); skeletons $K_4$, cube, dodecahedron (zeros at the vertices of the regular
  tetrahedron, octahedron, icosahedron).
- Numerics [numerical]: $N=3,4,6$ (20000/20000/10000 samples): only types whose dual zero graph is simple occur.
- Conjecture C [conjecture, new]: for every MS configuration the zero graph $G$ (zeros joined by saddles) is a simple plane
  graph; equivalently $K$ is 3-edge-connected. For $N=3,4$ this predicts exactly the observed type lists.

---------------------------------------------------------------------------------------------------------------------

## 0. Conventions

$S^2\subset\mathbb R^3$ the unit sphere, $a=(a_1,\dots,a_N)$ distinct points of $S^2$, and
$$U_a(x)=\sum_{i=1}^N\log|x-a_i|\qquad(x\in S^2),$$
Euclidean distance in $\mathbb R^3$. Under stereographic projection $z\leftrightarrow x$, $a_i\leftrightarrow\alpha_i\in\mathbb C$
(all finite), $|x-a_i|=2|z-\alpha_i|/\sqrt{(1+|z|^2)(1+|\alpha_i|^2)}$, hence
$$U_a=V-\tfrac12\textstyle\sum_i\log(1+|\alpha_i|^2)+N\log 2,\qquad V(z)=\sum_i\log|z-\alpha_i|-\tfrac N2\log(1+|z|^2). \tag{0.1}$$
So $V$ and $U_a$ have the same gradient lines; $U_a$ is defined on all of $S^2$, and $U_{\rho a}\circ\rho=U_a$ for every
$\rho\in O(3)$. Below we write $U$ and use whichever chart is convenient. Facts used throughout:

(U1) $U$ is real-analytic on $S^2\setminus\{a_i\}$ and $U(x)=\log|x-a_i|+(\text{real-analytic near }a_i)$.

(U2) $\Delta_SU=2\pi\sum_i\delta_{a_i}-\frac N2$ (Laplace–Beltrami, distributions). Proof: for fixed $y$, $g(x)=\log|x-y|=
\frac12\log(2-2t)$, $t=x\cdot y$, is zonal; for zonal $g$, $\Delta_Sg=(1-t^2)g''(t)-2tg'(t)=-\frac{1+t}{2(1-t)}+\frac{t}{1-t}
=-\frac12$ for $x\neq y$, and near $y$, $g=\log\operatorname{dist}(x,y)+O(\operatorname{dist}^2)$, giving the mass $2\pi\delta_y$.
In a chart: $\Delta V=2\pi\sum\delta_{\alpha_i}-2N(1+|z|^2)^{-2}$.

(U3) $\nabla_S\log|x-y|=\dfrac{x(x\cdot y)-y}{2(1-x\cdot y)}$, so $X:=-\nabla_SU=\sum_i\dfrac{a_i-x(x\cdot a_i)}{2(1-x\cdot a_i)}$.

(U4) For any metric $e^{2w}g_S$ conformal to the round metric the gradient is $e^{-2w}\nabla_S$: trajectories, basins and the
skeleton do not depend on the conformal metric (in particular on the chart used to draw them).

Off the zeros $\Delta_SU=-N/2<0$, so the Hessian of $U$ at a critical point has negative trace: a nondegenerate critical point is
a local maximum ($\det>0$) or a saddle ($\det<0$); there are no local minima.

**Dynamics.** Let all critical points of $U$ be nondegenerate (then they are finitely many). Every backward (ascending) trajectory
stays in the compact set $\{U\ge U(x_0)\}\subset S^2\setminus\{a_i\}$; its $\alpha$-limit set is a connected set of critical points,
hence one critical point (a maximum or a saddle). Every forward (descending) trajectory either has $U\to-\infty$, and then enters
a small disc around some $a_i$ in which $X$ points strictly inward and reaches $a_i$ (in finite time, $|X|\asymp 1/|x-a_i|$), or
has $U$ bounded below and converges to a critical point, necessarily a saddle (a maximum repels forward trajectories). The
*descending separatrices* $\delta_{1,2}(s)$ of a saddle $s$ are the two branches of its unstable curve for $X$, the
*ascending separatrices* $\sigma_{1,2}(s)$ the two branches of its stable curve. Basin: $B_i=\{a_i\}\cup\{x:\ \text{the descending
trajectory of $x$ reaches $a_i$}\}$. A configuration is **MS** if all critical points are nondegenerate and no separatrix joins two
saddles. For MS configurations each $\sigma_k(s)$ rises to a maximum $m_k(s)$ and each $\delta_k(s)$ descends to a zero
$a_{j_k(s)}$. The **zero graph** $G$ has vertices $a_1,\dots,a_N$ and one edge $\delta_1(s)\cup\{s\}\cup\delta_2(s)$ per saddle.

## 1. Structure theorem on the sphere

**Theorem 1** [proved; (a)–(e) transfer Iva3 Thm 1.4 and HPZ Prop. 1, (f) is sphere-specific]. Let $a$ be MS, $M$ = number of
maxima, $S$ = number of saddles.
- (a) $S=N+M-2$ (this only needs nondegeneracy).
- (b) $K$ is a connected graph embedded in $S^2$ with $M$ vertices and $S$ edges; $S^2\setminus K=\bigsqcup_iB_i$, every $B_i$ is
  homeomorphic to an open disc and contains exactly one zero. So $K$ has exactly $N$ faces, and $G$ is the dual map $K^*$
  (vertices of $G$ = faces of $K$, faces of $G$ = maxima).
- (c) Every basin has area $4\pi/N$.
- (d) An edge $e_s$ is an isthmus of $K$ $\iff$ the same face lies on both sides of $e_s$ $\iff$ $j_1(s)=j_2(s)$ (a *loop saddle*;
  equivalently a loop of $G$). Two edges $e_s,e_{s'}$ form a minimal edge cut of $K$ $\iff$ $s,s'$ join the same two zeros
  (a double edge of $G$).
- (e) If $\deg m=1$, the edge at $m$ is an isthmus; with $a_i$ the common endpoint of $\delta_{1,2}(s)$, the component $D$ of
  $S^2\setminus(\delta_1(s)\cup\delta_2(s)\cup\{s,a_i\})$ containing $m$ contains no zero and has area $2\theta/N$, $\theta\in(0,2\pi)$
  the angle of $D$ at $a_i$.
- (f) Let $e_s$ be a loop at $m$. Both components of $S^2\setminus\bar e_s$ contain a zero. If $\deg m=2$ then $N=2$ and $K=\bar e_s$.
  If $\deg m=3$ then the third edge at $m$ is an isthmus (so its saddle is a loop saddle).

*Proof.* (a) Put $Y=\big(\prod_j|x-a_j|^2\big)X$. Since $|x-a_i|^2=2(1-x\cdot a_i)$, the $i$-th term of $X$ times $|x-a_i|^2$ is
$P_xa_i:=a_i-x(x\cdot a_i)$, the tangential projection of $a_i$; so $Y=\prod_{j\ne i}|x-a_j|^2\,P_xa_i+|x-a_i|^2Z_i(x)$ with $Z_i$
smooth near $a_i$. $Y$ is a smooth tangent field on $S^2$ with the same trajectories as $X$ off the zeros, $Y(a_i)=0$, and for
$v\in T_{a_i}S^2$, $\frac{d}{d\varepsilon}P_{a_i+\varepsilon v+O(\varepsilon^2)}a_i|_{\varepsilon=0}=-v$, so $DY(a_i)=-c_i\,\mathrm{Id}$ with
$c_i=\prod_{j\ne i}|a_i-a_j|^2>0$. So the zeros are hyperbolic sinks of index $+1$, maxima are sources ($+1$), saddles have index
$-1$; Poincaré–Hopf gives $N+M-S=\chi(S^2)=2$.

(b) By the dynamics paragraph and MS, $S^2=\bigsqcup_iB_i\sqcup\{\text{maxima}\}\sqcup\bigsqcup_s(\{s\}\cup\sigma_1(s)\cup\sigma_2(s))
=\bigsqcup_iB_i\sqcup K$. Fix a small round disc $D_i$ around $a_i$, containing no critical point, on whose boundary $X$ points
strictly inward (possible by (U1)); every point of $D_i$ flows to $a_i$, and every trajectory in $B_i\setminus\bar D_i$ crosses
$\partial D_i$ exactly once, transversally. Hence the entrance time $\tau(x)$ into $\bar D_i$ is continuous on $B_i$, $B_i$ is open,
it is connected (a union of trajectories through the connected set $D_i$), and $H(x,u)=\varphi_{u\tau(x)}(x)$ ($\varphi$ the flow of
$X$) deformation retracts $B_i$ onto $\bar D_i$, so $B_i$ is simply connected. An open connected simply connected proper subset of
$S^2$ is homeomorphic to a disc. Edges are pairwise disjoint open arcs (distinct
trajectories), and meet $K$'s vertex set only at their ends; so $K$ is an embedded graph with faces the components of
$S^2\setminus K$, i.e. the $B_i$. $K$ is connected: if $K=K_1\sqcup K_2$ with $K_j$ nonempty and closed, there is a Jordan curve
$\gamma\subset S^2\setminus K$ separating $K_1$ from $K_2$ (Newman, *Elements of the topology of plane sets of points*, V.14 / Janiszewski);
$\gamma$ lies in one $B_i$, which is simply connected, so one component of $S^2\setminus\gamma$ lies in $B_i$, contradicting that
both components meet $K$. Duality: each edge $e_s$ is crossed exactly once, at $s$, by $\delta_1(s)\cup\delta_2(s)$, which
leaves $s$ into the faces on the two sides of $e_s$; this is the standard dual map.

(c) This is HPZ Prop. 1 (valid for any $n$ distinct points). Direct proof: $B_i$ is a disc bounded by finitely many trajectory arcs,
on which $\partial_nU=0$; Green's formula on $B_i\setminus D_\varepsilon(a_i)$ and (U2) give
$-\frac N2\,|B_i\setminus D_\varepsilon|=-\oint_{\partial D_\varepsilon}\partial_rU\,ds=-2\pi+o(1)$, so $|B_i|=4\pi/N$.

(d) Cycle–bond duality for connected plane multigraphs (Diestel, *Graph Theory*, 5th ed., Prop. 4.6.1): a set of edges of $K$ is a
minimal cut iff the dual edges form a cycle of $K^*=G$. A cycle of length 1 is a loop of $G$, i.e. an edge of $K$ with the same face
on both sides; a cycle of length 2 is a pair of edges of $G$ with the same two ends. By (b) the faces on the two sides of $e_s$ are
$B_{j_1(s)}$ and $B_{j_2(s)}$.

(e) $K\setminus e_s$ has $\{m\}$ as a component, so $e_s$ is an isthmus and $j_1(s)=j_2(s)=:i$ by (d). $J=\delta_1\cup\delta_2\cup\{s,a_i\}$
is a Jordan curve (the $\delta_k$ are disjoint arcs with distinct limiting directions at $a_i$, because near $a_i$,
$X=-\nabla\log|x-a_i|+O(1)$ and every trajectory arrives with a limiting direction). $K\cap J=\{s\}$ and $e_s$ crosses $J$ at $s$,
so $m$ and the other end $m'$ lie in different components; $K\setminus\bar e_s$ is connected (or empty), contains $m'$ and misses
$J$, so the component $D\ni m$ satisfies $D\cap K=\{m\}\cup\sigma_m$, where $\sigma_m$ is the half-edge from $s$ to $m$. Then
$D\setminus(\sigma_m\cup\{m\})$ is connected, misses $K$, and abuts $\delta_1$, so it lies in $B_i$; as $a_i\in J$, $D$ has no
zero. Green on $D\setminus D_\varepsilon(a_i)$: the boundary is made of trajectories except the arc $\partial D_\varepsilon\cap D$ of angle
$\theta+o(1)$, through which the outward flux of $\nabla U$ is $-\theta+o(1)$; with (U2), $-\frac N2|D|=-\theta$.

(f) If a component $\Omega$ of $S^2\setminus\bar e_s$ contained no zero, Green on $\Omega$ (boundary made of two trajectories and the
regular points $m,s$) would give $-\frac N2|\Omega|=0$. Let $\deg m=2$: no other edge is incident to $m$, $\bar e_s$ is a Jordan
curve and every other vertex of $K$ lies in one of the two components, but cannot be joined to $m$ without crossing $\bar e_s$;
since $K$ is connected, $K=\bar e_s$, so $M=1$, $S=1$ and $N=S-M+2=2$. Let $\deg m=3$ and let $e_t$ be the third edge; a simple
cycle through $e_t$ would have to leave $m$ through a second edge at $m$ other than $e_t$, and the only one is the loop, which
returns to $m$; so $e_t$ lies on no cycle, i.e. it is an isthmus. $\square$

*Remark (what changes from the plane).* In the plane, [Iva1, Lemma bridge(ii)] gives $\deg\ge3$ at every loop vertex, because $K$ is
infinite; on $S^2$ the case $N=2$ is a genuine exception ($K$ = one loop). Everything else in (b)–(e) transfers verbatim, with the
planar density $1/\pi$ replaced by $N/4\pi$.

## 2. Genericity and the realisation principle

**Proposition 2** [proved]. For almost every configuration (uniform law, equivalently Lebesgue measure in charts) all critical points of $U_a$
are nondegenerate.

*Proof.* Work with all $\alpha_i$ in a chart $\mathbb C$ and critical points $z\in\mathbb C$; the event that some $a_i$ or some critical
point is the north pole is handled by a second chart (or: $\infty$ is critical iff $\sum\alpha_i=0$, a null set). On
$W=\{(\alpha,z)\in\mathbb C^N\times\mathbb C:\ \alpha_i\ne\alpha_j,\ z\ne\alpha_i\}$ let $F(\alpha,z)=2\partial_zV=\sum_i\frac1{z-\alpha_i}-\frac{N\bar z}{1+|z|^2}$.
$F$ is holomorphic in $\alpha_1$ with $\partial_{\alpha_1}F=(z-\alpha_1)^{-2}\neq0$, so $D_\alpha F$ is onto $\mathbb C\cong\mathbb R^2$ at every point
and $Z=F^{-1}(0)$ is a smooth submanifold of real dimension $2N$. Let $\pi:Z\to\mathbb C^N$ be the projection. If $D_zF(\alpha,z)$
(the real $2\times2$ Jacobian in $z$) is invertible then $d\pi$ is onto at $(\alpha,z)$; if it is singular, pick a nonzero covector
$\lambda$ vanishing on its range, then $d\pi(T Z)\subset\{\dot\alpha:\lambda(D_\alpha F\,\dot\alpha)=0\}$, a proper subspace because
$\lambda\circ D_\alpha F\neq0$. So the critical values of $\pi$ are exactly the configurations having a critical point with singular
$D_zF$, and $D_zF$ is singular iff $\det\operatorname{Hess}V=|F_{\bar z}|^2-|F_z|^2=0$ (since $F=V_x-iV_y$, $F_z=2V_{zz}$,
$F_{\bar z}=2V_{z\bar z}$). By Sard's theorem this set is null. $\square$

**Proposition 3 (realisation principle)** [proved, standard]. The set $\mathcal{MS}$ of MS configurations is open and the skeleton
type is locally constant on it. Consequently a type occurs with positive probability iff it is the type of some MS configuration.

*Proof.* With $Y_a$ as in the proof of Thm 1(a), $a\mapsto Y_a$ is a smooth family of smooth vector fields on $S^2$. For $a$ MS,
$Y_a$ is a Morse–Smale field: finitely many hyperbolic singularities (sinks $a_i$, sources = maxima, saddles), no closed orbits
($U$ strictly decreases along nonconstant orbits off the sinks), no saddle connections. Morse–Smale fields on a closed surface are
structurally stable and form an open set (Peixoto 1962; Palis–de Melo, *Geometric theory of dynamical systems*, Ch. 4, Thm 3.5 and
§4): for $a'$ near $a$ there is a homeomorphism $h$ of $S^2$ mapping orbits of $Y_a$ to orbits of $Y_{a'}$ preserving time
orientation. $h$ maps sinks, sources, saddles to sinks, sources, saddles and stable/unstable separatrices to stable/unstable
separatrices, hence $K_a$ onto $K_{a'}$. If a type is realised at $a\in\mathcal{MS}$, it is realised on a neighbourhood of $a$, which has
positive probability because the law of $a$ has a positive density on $(S^2)^N$. $\square$

**Saddle connections.** Let $\mathcal C$ be the set of configurations with nondegenerate critical points and a saddle connection. Near a
configuration $a_0\in\mathcal C$ with a connection $s\to s'$, the saddles continue real-analytically, and the signed distance
$\Delta(a)$, measured along a fixed short transversal through a point of the connecting orbit, between the descending separatrix of
$s$ and the ascending separatrix of $s'$, is real-analytic near $a_0$ (analytic dependence of invariant manifolds of hyperbolic
saddles on parameters for an analytic family, plus analytic dependence of trajectories on initial data over a finite time).
$\mathcal C$ is covered by countably many such neighbourhoods, and in each it is contained in a finite union of zero sets of
functions $\Delta$.

**Lemma P (missing).** *For every $a_0\in\mathcal C$ and every connection at $a_0$, the function $\Delta$ is not identically zero near
$a_0$; equivalently, no saddle connection persists on an open set of configurations.*

**Corollary** [conditional on Lemma P]. Almost every configuration is MS; then $\mathcal T_N$ is the set of types of MS
configurations and the skeleton is defined almost surely. (A real-analytic function $\not\equiv0$ on a connected open set has a null
zero set.)

*Evidence and obstructions.* (i) The first variation of $\Delta$ under moving the zeros is a Melnikov integral
$\dot\Delta=\int_\gamma w(t)\,\partial_n\big(\mathrm{Re}\,\tfrac{q}{p}\big)(\gamma(t))\,dt$ over the connecting orbit $\gamma$, for
$q=-\sum_i\dot\alpha_i\prod_{j\ne i}(z-\alpha_j)\in\mathcal P_{N-1}$; it vanishes for the 3 rotation directions, so it gives
$2N-3$ real conditions, which can all hold at special points: the first-order argument of [Iva1] (Walsh approximation by all
polynomials) has no finite-dimensional analogue. (ii) Within the null family of configurations on one great circle, connections are
robust (a minimum of $U$ restricted to the invariant circle between two maxima of the restriction is a saddle whose ascending
separatrices run along the circle into the neighbouring saddles), so a proof of Lemma P must use perturbations off the circle.
(iii) Numerically (§6) the classification never met an ambiguous case in $\ge5\cdot10^4$ samples; this is consistent with, but
of course does not prove, Lemma P.

## 3. Critical points as fixed points of an anti-holomorphic map; the bound $M\le2N-4$

Rotate so that all $\alpha_i$ are finite and $\infty$ is not a critical point (equivalently $\sum\alpha_i\ne0$). Let
$p(z)=\prod_i(z-\alpha_i)=\sum_{k=0}^Nc_kz^k$, $c_N=1$, and
$$R(z)=\frac{p'(z)}{Np(z)-zp'(z)},\qquad Np-zp'=\sum_{k=0}^{N-1}(N-k)c_kz^k. \tag{3.1}$$
$p'$ and $Np-zp'$ have no common zero (it would be a zero of $p$ and $p'$), $\deg p'=N-1$, so for $N\ge2$, $R$ is a rational map of
degree exactly $N-1$; $R(\infty)=N/c_{N-1}$ is finite.

**Lemma 3.1** [proved]. $z\in\mathbb C\setminus\{\alpha_i\}$ is a critical point of $V$ iff $\bar z=R(z)$. No $\alpha_i$ satisfies
$\bar z=R(z)$. Hence the critical points of $V$ are exactly the fixed points in $\widehat{\mathbb C}$ of the anti-holomorphic map
$f(z)=\overline{R(z)}$.

*Proof.* $2\partial_zV=\frac{p'}p-\frac{N\bar z}{1+|z|^2}=0\iff p'(1+z\bar z)=N\bar zp\iff p'=\bar z(Np-zp')$; if $Np-zp'=0$ at such a
point then $p'=0$ and then $p=0$, impossible; so the condition is $\bar z=R(z)$. $R(\alpha_i)=-1/\alpha_i$ (or $\infty$ if
$\alpha_i=0$), and $\bar\alpha_i=-1/\alpha_i$ would mean $|\alpha_i|^2=-1$. $\infty$ is not fixed since $R(\infty)$ is finite. $\square$

**Lemma 3.2** [proved]. At a critical point $z_0$: $\det\operatorname{Hess}V(z_0)=\varphi(z_0)^2\big(1-|R'(z_0)|^2\big)$ with
$\varphi(z_0)=N(1+|z_0|^2)^{-2}>0$. So $z_0$ is nondegenerate iff $|R'(z_0)|\ne1$, a local maximum iff $|R'(z_0)|<1$, a saddle iff
$|R'(z_0)|>1$.

*Proof.* With $\varphi=\frac{Np-zp'}{p(1+|z|^2)}$ we have the identity $2\partial_zV=\varphi\cdot(R-\bar z)$. At a zero of $R-\bar z$:
$F:=2\partial_zV$ has $F_z=\varphi R'$, $F_{\bar z}=-\varphi$, and $\det\operatorname{Hess}V=|F_{\bar z}|^2-|F_z|^2$. Using
$p'/p=N\bar z_0/(1+|z_0|^2)$: $\varphi(z_0)=\frac{N-z_0p'/p}{1+|z_0|^2}=\frac N{(1+|z_0|^2)^2}$ (consistent with
$F_{\bar z}=\frac12\Delta V=-N(1+|z_0|^2)^{-2}$). $\square$

**Theorem 4** [proved; new for this model, the argument is that of Khavinson–Neumann, Proc. AMS 134 (2006), for $r(z)=\bar z$].
For $N\ge3$ distinct points, $V$ has at most $2N-4$ nondegenerate local maxima. If all critical points are nondegenerate, then
$M\le2N-4$, $S\le3N-6$ and the number of critical points is at most $5N-10$.

*Proof.* $n:=N-1\ge2$. Let $R^*(w)=\overline{R(\bar w)}$ (conjugated coefficients) and $Q=f\circ f=R^*\circ R$, a rational map of
degree $n^2\ge4$. If $z_0$ is a nondegenerate maximum, $f(z_0)=z_0$ and $Q'(z_0)=(R^*)'(R(z_0))R'(z_0)=\overline{R'(z_0)}\,R'(z_0)=|R'(z_0)|^2<1$
(Lemma 3.2), so $z_0$ is an attracting fixed point of $Q$. Let $A_0$ be its immediate basin. *Fatou's theorem* (Milnor, *Dynamics in
one complex variable*, 3rd ed., Thm 8.6; hypothesis: rational map of degree $\ge2$): $A_0$ contains a critical point $c$ of $Q$. Since
$f\circ Q=Q\circ f$ and $f$ is continuous with $f(z_0)=z_0$, $f(A_0)$ is a connected subset of the basin of $z_0$ containing $z_0$,
so $f(A_0)\subset A_0$. Now $c\in\operatorname{crit}Q$ means $R'(c)=0$ or $(R^*)'(R(c))=0$; in the second case
$\overline{R(c)}=f(c)$ is a critical point of $R$ (as $(R^*)'(w)=\overline{R'(\bar w)}$). Either way $A_0$ contains a critical point of
$R$. Immediate basins of distinct attracting fixed points are disjoint, and $R$ has at most $2n-2=2N-4$ critical points
(Riemann–Hurwitz). The rest follows from Thm 1(a): $S=N+M-2$. $\square$

*Remarks.* (1) The critical points of $R$ in $\mathbb C$ are the zeros of $Np\,p''-(N-1)p'^2=N^2p^{2-1/N}(p^{1/N})''$, a polynomial
of degree $\le2N-4$ with $z^{2N-4}$-coefficient $c_{N-1}^2-N\sum\alpha_i^2$.
(2) Since $2S=\sum_v\deg v$, Thm 4 is equivalent to $\sum_{v}(\deg v-3)=2N-4-M\ge0$: the average degree of $K$ is at least 3. It is
exactly the bound that "$G$ is a simple plane graph" would give (Euler: a simple plane graph on $N\ge3$ vertices has at most $2N-4$
faces); see Conjecture C. It does not by itself exclude vertices of degree 1 or 2.
(3) Sharpness: $N=3,4,6,12$ by §5 (theta, $K_4$, cube, dodecahedron have $M=2N-4$).
(4) HPZ bound $\mathbb E M\asymp N/\log N$; Thm 4 is a deterministic bound, linear in $N$.
