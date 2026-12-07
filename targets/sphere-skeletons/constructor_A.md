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
$S^2\setminus K$, i.e. the $B_i$. $K$ is connected: $K$ is a finite graph, hence a compact locally contractible proper subset of $S^2$, and Alexander duality
(Hatcher, *Algebraic topology*, Thm 3.44) gives $\tilde H^0(K)\cong\tilde H_1(S^2\setminus K)=\bigoplus_iH_1(B_i)=0$. Duality: each edge $e_s$ is crossed exactly once, at $s$, by $\delta_1(s)\cup\delta_2(s)$, which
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
structurally stable and form an open set (Peixoto, Topology 1 (1962); Palis–de Melo, *Geometric theory of dynamical systems*,
Ch. 4 on Morse–Smale fields): for $a'$ near $a$ there is a homeomorphism $h$ of $S^2$ mapping orbits of $Y_a$ to orbits of $Y_{a'}$ preserving time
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
one complex variable*, 3rd ed., §8; hypothesis: rational map of degree $\ge2$; conclusion: the immediate basin of an attracting
periodic orbit contains a critical point): $A_0$ contains a critical point $c$ of $Q$. Since
$f\circ Q=Q\circ f$ and $f$ is continuous with $f(z_0)=z_0$, $f(A_0)$ is a connected subset of the basin of $z_0$ containing $z_0$,
so $f(A_0)\subset A_0$. Now $c\in\operatorname{crit}Q$ means $R'(c)=0$ or $(R^*)'(R(c))=0$; in the second case
$\overline{R(c)}=f(c)$ is a critical point of $R$ (as $(R^*)'(w)=\overline{R'(\bar w)}$). Either way $A_0$ contains a critical point of
$R$. Immediate basins of distinct attracting fixed points are disjoint, and $R$ has at most $2n-2=2N-4$ critical points
(Riemann–Hurwitz). The rest follows from Thm 1(a): $S=N+M-2$. $\square$

**Lemma 3.3 (total count; re-proof of the Khavinson–Neumann bound in the form needed)** [proved]. Let $N\ge3$. If $V$ has $k$
nondegenerate critical points and at least one further critical point, then $k+1\le5N-10$. In particular, if $V$ has $5N-10$
nondegenerate critical points, it has no other critical point.

*Proof.* $n=N-1\ge2$. Let $F(z)=R(z)-\bar z$ on $\mathbb C$ minus the poles of $R$; its zeros are the critical points (Lemma 3.1). As a
map $\mathbb R^2\to\mathbb R^2$, $\det DF=|F_z|^2-|F_{\bar z}|^2=|R'|^2-1$, which does not vanish identically on any open set (else
$|R'|\equiv1$, $R$ affine, $n\le1$). Let $z_1,\dots,z_k$ be the nondegenerate zeros and $x^*$ another zero; take disjoint small discs
$U_1,\dots,U_k,U^*$ around them. By the inverse function theorem $F(U_j)$ contains a disc $\{|w|<\eta\}$ and, for $|w|<\eta$,
$F-w$ has a nondegenerate zero in $U_j$. Points $\zeta\in U^*$ with $\det DF(\zeta)\ne0$ exist arbitrarily close to $x^*$; $F$ is a local
diffeomorphism at them, so $F(U^*)$ contains open balls arbitrarily close to $0=F(x^*)$. By Sard, almost every $w$ is a regular
value of $F$; pick such a $w$ with $|w|<\eta$ in one of these balls. Then all zeros of $F-w$ are nondegenerate and there are at least
$k+1$ of them. They are the fixed points of $f_w=\overline{R-w}$, an anti-holomorphic self-map of $\widehat{\mathbb C}$ of degree $-n$
with $f_w(\infty)$ finite. At a fixed point $\zeta$, $Df_w$ is the anti-linear map $v\mapsto\overline{R'(\zeta)v}$, whose eigenvalues
are $\pm|R'(\zeta)|$, so the fixed-point index is $\operatorname{sign}\det(I-Df_w)=\operatorname{sign}(1-|R'(\zeta)|^2)$. The
Lefschetz–Hopf theorem (Dold, *Lectures on algebraic topology*, Ch. VII) gives $n_+-n_-=L(f_w)=1+\deg f_w=1-n$, where $n_\pm$ count the
fixed points with $|R'|<1$, resp. $>1$. The proof of Thm 4 applies verbatim to the rational map $R-w$ of degree $n$ and gives
$n_+\le2n-2$. Hence $k+1\le n_++n_-=2n_++n-1\le5n-5=5N-10$. $\square$

*Remarks.* (1) The critical points of $R$ in $\mathbb C$ are the zeros of $Np\,p''-(N-1)p'^2=N^2p^{2-1/N}(p^{1/N})''$, a polynomial
of degree $\le2N-4$ with $z^{2N-4}$-coefficient $c_{N-1}^2-N\sum\alpha_i^2$.
(2) Since $2S=\sum_v\deg v$, Thm 4 is equivalent to $\sum_{v}(\deg v-3)=2N-4-M\ge0$: the average degree of $K$ is at least 3. It is
exactly the bound that "$G$ is a simple plane graph" would give (Euler: a simple plane graph on $N\ge3$ vertices has at most $2N-4$
faces); see Conjecture C. It does not by itself exclude vertices of degree 1 or 2.
(3) Sharpness: $N=3,4,6,12$ by §5 (theta, $K_4$, cube, dodecahedron have $M=2N-4$).
(4) HPZ bound $\mathbb E M\asymp N/\log N$; Thm 4 is a deterministic bound, linear in $N$.

## 4. Small $N$

**Theorem 5** [proved]. (i) $N=1$: $U=\log|x-a|$ has exactly one critical point, the maximum $-a$; $\mathcal T_1=\{$one vertex, no edge$\}$.
(ii) $N=2$, $a_1\ne\pm a_2$ (antipodal pairs form a null set): exactly two critical points, the maximum $-c$ and the saddle $c$,
$c=(a_1+a_2)/|a_1+a_2|$; $K$ is the great circle through $\pm c$ orthogonal to the arc $a_1a_2$, one vertex with one loop.
$\mathcal T_2=\{$one vertex with one loop$\}$.
(iii) $N=3$: $M\in\{1,2\}$. $M=1$ iff $K$ is the figure-eight (one vertex, two loops, face degrees $1,1,2$). If $M=2$, $K$ is one of:
theta (three parallel edges), digon-with-loop, dumbbell, lollipop$_1$ (face degrees $1,2,3$), lollipop$_2$ (face degrees $1,1,4$).
In the family $a(t)=\{t,-t,\infty\}$ ($t>0$): for $t^2<2/3$ the configuration is MS with skeleton theta, for $t^2>2/3$ it is MS with
skeleton figure-eight. Hence $\{\text{figure-eight},\text{theta}\}\subset\mathcal T_3\subset\{\text{the six maps above}\}$.
The four maps other than figure-eight and theta are exactly those whose dual zero graph is not simple (digon-with-loop: a double
edge; dumbbell, lollipops: a loop saddle). So $\mathcal T_3=\{$figure-eight, theta$\}$ [conditional on Conjecture C for $N=3$].

*Proof.* (i) $\nabla_S\log|x-a|=0$ iff $a=x(x\cdot a)$ iff $x=\pm a$. (ii) Rotate so that $c\mapsto0$ and $a=\{r,-r\}$, $0<r<1$.
$p=z^2-r^2$, $R=p'/(2p-zp')=-z/r^2$, so $\bar z=R(z)$ forces $z=0$; $\infty$ is critical since $\sum\alpha_i=0$. $|R'(0)|=r^{-2}>1$: saddle.
At $\infty$, in $\zeta=1/z$, $V=\log|1-r^2\zeta^2|-\log(1+|\zeta|^2)=-(1+r^2)\xi^2-(1-r^2)\eta^2+O(|\zeta|^3)$: nondegenerate maximum. On the
imaginary axis $V(iy)=\log\frac{y^2+r^2}{1+y^2}$ increases in $y^2$, and the axis is invariant (symmetry $z\mapsto-\bar z$); so both
ascending separatrices of $0$ run along the imaginary axis to $\infty$. One saddle: no saddle connection.
(iii) $M\le2$ by Thm 4, $S=M+1$. $M=1$: a planar bouquet of two loops with $3$ faces; the only planar cyclic order of the darts
$l_1,l_1',l_2,l_2'$ (up to symmetry) is $(l_1l_1'l_2l_2')$, the figure-eight. $M=2$: two vertices and three edges, $k\ge1$ of them
joining the two vertices: $k=3$ theta; $k=2$ plus a loop: digon-with-loop (unique embedding up to homeomorphism); $k=1$: the joining
edge is an isthmus, the two loops are at different vertices (dumbbell) or at the same vertex (the pendant edge lies in a face of degree
1 or of degree 2 of the bouquet: lollipop$_1$, lollipop$_2$). The duals are read off directly.
Family: $p=z^2-t^2$ with the third zero at $\infty$ ($V=\log|z^2-t^2|-\frac32\log(1+|z|^2)$). The critical equation
$2z(1+|z|^2)=3\bar z(z^2-t^2)$ has the solution $z=0$ and, writing $z=\rho e^{i\phi}\ne0$, $(2-\rho^2)e^{2i\phi}=-3t^2$, so $e^{2i\phi}=\pm1$:
$z=\pm x_0$, $x_0=\sqrt{2+3t^2}$, and (only if $t^2<2/3$) $z=\pm iy_0$, $y_0=\sqrt{2-3t^2}$. Here $R=2z/(z^2-3t^2)$,
$R'=-(2z^2+6t^2)/(z^2-3t^2)^2$: $|R'(0)|=\frac2{3t^2}$, $|R'(\pm x_0)|=1+3t^2$, $|R'(\pm iy_0)|=|1-3t^2|$. So for $t^2<2/3$: maxima
$\pm iy_0$, saddles $0,\pm x_0$; for $t^2>2/3$: maximum $0$, saddles $\pm x_0$; all nondegenerate. The real axis (great circle through
the three zeros) and the imaginary axis are invariant (symmetries $z\mapsto\bar z$, $z\mapsto-\bar z$). Every saddle lies on the real
axis with $U|_{\mathbb R}$ maximal there between two consecutive zeros, so its descending separatrices run along the real circle to
zeros and its stable curve $W^s(s)$ (for the ascending flow: its descending separatrices) lies in the real circle; an ascending
separatrix starting off the circle never enters it, hence converges to a maximum, never to a saddle. So both configurations are MS.
For $t^2>2/3$ all four ascending separatrices end at the unique maximum $0$: two loops, figure-eight. For $t^2<2/3$: the ascending
separatrices of $0$ run along the imaginary axis to $\pm iy_0$; those of $\pm x_0$ leave the real axis into the upper and lower half
planes, which are invariant and contain exactly one maximum each ($iy_0$, resp. $-iy_0$): three edges joining $iy_0$ to $-iy_0$, theta.
$\square$

*Remark.* At $t^2=2/3$ the two maxima $\pm iy_0$ and the saddle $0$ merge (pitchfork); the theta–figure-eight transition in this
symmetric family happens through a degenerate critical point, not through a saddle connection. (For $t=1$ the configuration is
$\{e_1,-e_1,e_3\}$ with the maximum at $-e_3$.)

**$N=4$** [partly proved]. By Thm 4, $M\le4$. Proved members of $\mathcal T_4$ (§5): nested chain (bouquet of 3 loops, face degrees
$1,2,2,1$; real cluster), three petals ($1,1,1,3$; pyramid), $D_4$, $K_4$ (regular tetrahedron). Observed numerically in addition:
theta-with-loop (degrees $3,5$; faces $1,2,2,3$) and the map with $M=3$, degrees $3,3,4$, faces $2,2,3,3$ (dual of the diamond
$K_4-e$). These six maps are exactly the duals of the six connected simple plane maps on four vertices ($P_4$, $K_{1,3}$, $C_4$, paw,
diamond, $K_4$), so Conjecture C predicts $|\mathcal T_4|=6$; the numerics (30000 samples) show exactly these six. Maps allowed by
Thm 1 and Thm 4 but never observed include: digon with a loop at each end (both embeddings), the $M=3$ map with face degrees
$1,2,3,4$, the "doubled square" ($M=4$, faces $2,2,4,4$), and all maps with an isthmus — each has a non-simple dual.

## 5. Families

**5.1 Dipoles** [proved]. For $N\ge3$, $r>0$, $a=\{r\omega^k\}_{k<N}$, $\omega=e^{2\pi i/N}$ (a regular $N$-gon on a circle of latitude): MS,
$K=D_N$ (two vertices, $N$ parallel edges). *Proof.* $p=z^N-r^N$, $Np-zp'=-Nr^N$, $R=-z^{N-1}/r^N$. $\bar z=R(z)$: $z=0$, or $|z|^{N-2}=r^N$
and $e^{iN\arg z}=-1$: $N$ points $s_k=\rho e^{i\pi(2k+1)/N}$, $\rho=r^{N/(N-2)}$, with $|R'(s_k)|=N-1>1$ (saddles); $R'(0)=0$ (maximum);
$\infty$ is critical ($\sum\alpha_i=0$) and in $\zeta=1/z$, $V=-\frac N2|\zeta|^2+O(|\zeta|^3)$ (power sums $\sum\alpha_i^k=0$ for
$1\le k\le N-1$): maximum. Count: $S-M=N-2$. The meridian through $s_k$ is a mirror line; the open meridian arcs $(0,s_k)$, $(s_k,\infty)$
contain no critical point, so they are the ascending separatrices of $s_k$ (edges $0\!-\!\infty$). The stable curve of the descending
flow at any $s_j$ consists of these two meridian arcs, which come from maxima; so no descending separatrix of $s_k$ ends at a saddle:
MS. Faces: the sector between consecutive meridians contains exactly one $r\omega^k$. $\square$

**5.2 Platonic configurations** [proved for tetrahedron, octahedron, icosahedron]. Zeros at the vertices of the regular tetrahedron,
octahedron, icosahedron ($N=4,6,12$): MS; maxima = face centres ($M=4,8,20=2N-4$), saddles = edge midpoints, no other critical point;
$K$ = the dual solid's 1-skeleton: $K_4$, cube, dodecahedron. [numerical] Cube ($N=8$) and dodecahedron ($N=20$): $K$ = octahedron,
icosahedron.
*Proof.* Let $\Gamma$ be the full symmetry group. (1) At a face centre or edge midpoint $x$, the stabiliser contains a rotation about
$x$ of order $\ge2$, which fixes no nonzero tangent vector; $\nabla U(x)$ is fixed, so $x$ is critical. (2) At a face centre the
stabiliser contains a rotation of order $3$ (or $4$, $5$), so $\operatorname{Hess}U(x)$ is scalar, $=-\frac N4\,\mathrm{Id}$ by
(U2): nondegenerate maximum. (3) Edge midpoints: for a critical point $x_0$ and unit tangent $v$, along the great circle
$\gamma(t)=x_0\cos t+v\sin t$, with $u_i=x_0\cdot a_i$, $w_i=v\cdot a_i$:
$$\operatorname{Hess}U(x_0)(v,v)=\sum_i\Big[\frac{u_i}{2(1-u_i)}-\frac{w_i^2}{2(1-u_i)^2}\Big]$$
(trace check: $\sum_i\frac{u_i-1}{2(1-u_i)}=-\frac N2$). The two mirror planes through $x_0$ diagonalise the Hessian. Tetrahedron
($x_0=e_1$, $v_\parallel=(0,1,1)/\sqrt2$ along the edge, $v_\perp=(0,1,-1)/\sqrt2$): eigenvalues $1-(2+\sqrt3)=-1-\sqrt3$ and
$1-(2-\sqrt3)=\sqrt3-1$. Octahedron ($x_0=(e_1+e_2)/\sqrt2$): $2-6=-4$ and $2-1=1$. Icosahedron (vertices $(0,\pm1,\pm\phi)$ and cyclic
permutations, normalised; $x_0=e_3$): $6-13.9194=-7.9194$ and $6-4.0807=1.9193$ (twelve explicit terms; trace $-6$). All
nondegenerate saddles. (4) This gives $M_0+S_0=5N-10$ nondegenerate critical points ($10,20,50$); by Lemma 3.3 there are no others.
(5) MS: the edge great arcs and the arcs from an edge midpoint to the two adjacent face centres lie on mirror circles (invariant), and
contain no other critical point; so the descending separatrices of each saddle are its two half-edges (ending at zeros) and the
ascending ones end at the two adjacent face centres. $\square$

**5.3 Pyramids: petals and wheels** [proved for the petals]. $N\ge3$, $m=N-1$, $a=\{\infty\}\cup\{r\omega^k\}_{k<m}$, $\omega=e^{2\pi i/m}$.
If $Nr^m>2(m-2)^{(m-2)/2}$ (for $m=2$: $r^2>2/3$), the configuration is MS and $K$ is the bouquet of $m$ petals (face degrees
$1,\dots,1,m$; the dual of the star $K_{1,m}$). *Proof.* $p=z^m-r^m$, critical equation $\bar z=R(z)=mz^{m-1}/(z^m-Nr^m)$. For $z=\rho e^{i\phi}\ne0$
it reads $e^{im\phi}\rho^{m-2}(m-\rho^2)=-Nr^m$. On the zero rays ($e^{im\phi}=1$): $\rho^{m-2}(\rho^2-m)=Nr^m$, a unique root $\rho_0>\sqrt m$,
and $\rho_0>r$. On the bisecting rays ($e^{im\phi}=-1$): $h(\rho)=\rho^{m-2}(m-\rho^2)=Nr^m$; $\max_{(0,\sqrt m)}h=2(m-2)^{(m-2)/2}$, so
there is no root under the hypothesis. $R'(0)=0$ ($m\ge3$; $|R'(0)|=\frac2{3r^2}<1$ for $m=2$): maximum; at $\rho_0\omega^k$,
$|R'|=\rho_0^2-m+1>1$: saddles. The zero rays are mirror lines: descending separatrices of $\rho_0\omega^k$ run along them to $r\omega^k$
and to $\infty$; ascending ones leave the rays and end at the unique maximum $0$. Each loop crosses its ray only at $0$ and at
$\rho_0\omega^k$, so it encloses exactly the zero $r\omega^k$. $\square$
For $Nr^m<2(m-2)^{(m-2)/2}$ ($m\ge3$) there are $N$ maxima ($0$ and $\rho_+e^{i\pi(2k+1)/m}$, $|R'|=|\rho_+^2-m+1|<1$) and $2m$ saddles
($\rho_0\omega^k$ and $\rho_-e^{i\pi(2k+1)/m}$); the skeleton is the wheel $W_m$ provided the ascending separatrices of $\rho_0\omega^k$
end at the outer maxima (not proved in general; true for the regular tetrahedron by 5.2; [numerical] for the samples tested).

**5.4 Real clusters: nested chains** [proved]. Let $b_1<\dots<b_N$ be real with $\sum b_i\ne0$, and $a=\varepsilon b$ (in a chart). For all small
$\varepsilon>0$ the configuration is MS with $M=1$ and $K$ is the nested chain: $N-1$ loops, face degrees $1,2,\dots,2,1$ (the dual of the
path $P_N$). *Proof.* (Cluster count.) $R_a(\varepsilon w)=\varepsilon^{-1}R_b(w)$, so critical points $z=\varepsilon w$ solve $R_b(w)=\varepsilon^2\bar w$.
$p_b'$ has $N-1$ simple real zeros $w_k$ (Rolle) and $Np_b-wp_b'\ne0$ there, so $R_b(w_k)=0\ne R_b'(w_k)$; by the implicit function
theorem there is exactly one solution near each $w_k$, it is real (the conjugate of a solution is a solution), and $|R_a'|=\varepsilon^{-2}
|R_b'|\to\infty$: saddles. $R_b(\infty)=N/c_{N-1}(b)\ne0$, so $|R_b|\ge c>0$ off small neighbourhoods of the $w_k$ for $|w|\le\delta/\varepsilon$,
while $\varepsilon^2|w|\le\delta\varepsilon$: no other solution with $|z|\le\delta$. On $\delta\le|z|\le1/\rho_1$, $V_a\to N\log|z|-\frac N2\log(1+|z|^2)$
in $C^1$, whose gradient $\frac N{2z(1+|z|^2)}$ does not vanish: no critical point. In $\zeta=1/z$, $|\zeta|\le\rho_1$, $V_a\to-\frac N2
\log(1+|\zeta|^2)$ in $C^2$, which has a nondegenerate maximum at $0$: exactly one critical point, a maximum, real by uniqueness.
(Skeleton.) All critical points lie on the real circle; each saddle $s_k\in(\varepsilon b_k,\varepsilon b_{k+1})$ is the only critical point on that
arc, so its descending separatrices are the two arcs to $\varepsilon b_k$, $\varepsilon b_{k+1}$, and its stable curve for the ascending flow lies in
the circle; ascending separatrices leave the circle and end at the unique maximum. MS holds, $G$ is the path
$\varepsilon b_1-\dots-\varepsilon b_N$, and $K=G^*$ is the nested chain. $\square$
*Remark.* For a cluster $a=\varepsilon b$ with general $b$ (simple critical points of $p_b$, no saddle connection in the flow of
$\log|p_b|$), the same count shows $M=1$ and $G$ is the "Newton tree" of $p_b$. Realising every plane tree in this way would give
$\mathcal T_N\supset\{$all planar bouquets with $N$ faces$\}$ (all observed for $N\le5$); not proved here.

## 6. Numerics [numerical]
Code: `code_A/skel.py` (classifier), `run.py` (sampling; drivers `runall1.sh`, `runall2.sh`), `analyze.py`, `enum_simple.py`,
`plat_num.py`; outputs
`code_A/out/*.json` (all $<0.1$ MB). Method: critical points as the solutions of $\bar z=R(z)$ (union over random charts of the roots of
the degree-$(N-1)^2+1$ resultant polynomial of $R^*\circ R(z)=z$, Newton-polished; fallbacks: Newton from midpoints of pairs of zeros
and from winding-number grid cells), accepted only if Poincaré–Hopf $S-M=N-2$ holds; separatrices by adaptive RK45 on $S^2\subset\mathbb R^3$
with exact crossing of trapping circles; rotation system from crossing angles (near-ties resolved by face labels); each sample is
accepted only if $K$ has exactly $N$ faces and each face carries exactly one zero, consistently with the descending separatrices.

| $N$ | samples (uniform + clustered) | rejected | $M$ histogram (uniform) | types seen | non-simple $G$ | loop saddles | degree-2 maxima |
|---|---|---|---|---|---|---|---|
| 3 | 20000 + 10000 | 0 | 1: 19167, 2: 833 | 2 (of 2 predicted) | 0 | 0 | 0 |
| 4 | 20000 + 10000 | 0 | 1: 18214, 2: 1766, 3: 16, 4: 4 | 6 (of 6) | 0 | 0 | 0 |
| 5 | 15000 + 10000 | 1 | 1: 12896, 2: 2026, 3: 73, 4: 5 | 14 (of 25) | 0 | 0 | 0 |
| 6 | 10000 | 1 | 1: 8107, 2: 1799, 3: 86, 4: 7 | 31 | 0 | 0 | 0 |
| 7 | 6000 | 40 | 1: 4583, 2: 1275, 3: 96, 4: 6 | 70 | 0 | 0 | 0 |
| 8 | 3000 | 63 | 1: 2099, 2: 761, 3: 71, 4: 6 | 114 | 0 | 0 | 0 |

"Predicted" = number of duals of connected simple plane maps on $N$ vertices (enumerated in `enum_simple.py`). For $N=5$ the 11
predicted-but-unseen types have $M=2$ (1 of 7), $M=3$ (3 of 7), $M=4$ (4 of 5), $M=5$ (2 of 2), $M=6$ (1 of 1); uniform sampling
almost never produces $M\ge4$ (yet $M=8$ is realised for $N=6$ by 5.2, so rare types exist). Rejections ($\le2\%$, $N\ge7$) are failures of
the critical-point stage; they are excluded, not classified. Platonic configurations: classifier output agrees with 5.2 (and gives
octahedron/icosahedron for the cube/dodecahedron).

## 7. Conjecture C and the remaining gap
**Conjecture C** [conjecture, new]. For $N\ge3$ and every MS configuration, the zero graph $G$ is simple: no saddle has both descending
separatrices in the same zero, and no two saddles join the same two zeros. Equivalently, $K$ is 3-edge-connected: no isthmus and no
two edges forming an edge cut; equivalently, two basins share at most one edge of $K$ and no basin lies on both sides of an edge.
Consequences: $K$ has minimum degree $\ge3$ (a vertex of degree $d$ without loops gives a cut of size $d$; with a loop, Thm 1(f)),
$M\le2N-4$ (recovering Thm 4), and $\mathcal T_3$, $\mathcal T_4$ are exactly the 2, resp. 6, observed types.
**Characterisation conjecture** [conjecture]. $\mathcal T_N=\{G^*:\ G$ a connected simple plane map on $N$ vertices$\}$ for $N\ge3$.
The inclusion "$\supset$" is supported for $N\le4$ (proved for 4 of the 6 types of $N=4$, numerically all) and partially for
$N=5$; it is the finite analogue of the soft realisation theorem of [Iva3] and needs constructions (cluster splitting, deformation of
symmetric configurations) that are only sketched here.
**Contrast with the plane.** For the GEF, [Iva1, Thm B] realises double edges of $G$ with positive probability ($g_D=(z^2-41/20)e^{z^4/5}$), so
Conjecture C fails in the planar limit; for large $N$, local configurations at scale $N^{-1/2}$ mimicking $g_D$ (two close zeros and a
fourfold far field) may produce double edges. Conjecture C is therefore stated for all $N$ but tested only for $N\le8$; it may hold only
for small $N$. This is the main open question.
**Smallest missing lemmas.** (P) no persistent saddle connection (gives a.s. MS). (C$_3$) for $N=3$ and $M=2$, no loop at a maximum
(this alone excludes digon-with-loop, dumbbell and lollipops and gives $\mathcal T_3=\{$figure-eight, theta$\}$). Facts available for
(C$_3$): a loop at a maximum bounds a region of area exactly $4\pi/3$ containing exactly one zero (Green), and the other maximum
then lies outside it or has degree one (zero-free bulb of area $2\theta/3$, Thm 1(e)).

## 8. Claims ledger
| id | claim | tag | new? |
|---|---|---|---|
| A1 | Thm 1 (a)–(e): structure of $K$ on $S^2$ (connected, $N$ disc faces of area $4\pi/N$, $S=N+M-2$, isthmus/loop-saddle, bulb) | [proved] | transfer of Iva3/HPZ |
| A2 | Thm 1 (f): loop vertex of degree 2 iff $N=2$; degree 3 ⇒ isthmus | [proved] | new (sphere-specific) |
| A3 | Prop 2: a.s. all critical points nondegenerate | [proved] | new for this model (standard method) |
| A4 | Prop 3: realisation principle (MS open, type locally constant) | [proved, standard] | — |
| A5 | a.s. MS (no saddle connections) | [conditional on Lemma P] | — |
| A6 | Lemma 3.1–3.2: critical points = fixed points of $\overline{R}$, $R=p'/(Np-zp')$; max iff $\lvert R'\rvert<1$ | [proved] | new |
| A7 | Thm 4: $M\le2N-4$, $S\le3N-6$, $\#\mathrm{crit}\le5N-10$ ($N\ge3$) | [proved] | new for this model (KN argument) |
| A8 | Lemma 3.3: $5N-10$ nondegenerate critical points exclude any other | [proved] | re-proof of KN in needed form |
| A9 | Thm 5: $\mathcal T_1$, $\mathcal T_2$ exactly | [proved] | new |
| A10 | Thm 5: figure-eight, theta $\in\mathcal T_3$; $\mathcal T_3\subset$ six maps | [proved] | new |
| A11 | $\mathcal T_3=\{$figure-eight, theta$\}$ | [conditional on (C$_3$) / Conjecture C] | — |
| A12 | $D_N\in\mathcal T_N$ ($N\ge3$) | [proved] | new |
| A13 | $K_4\in\mathcal T_4$, cube $\in\mathcal T_6$, dodecahedron $\in\mathcal T_{12}$ (sharpness of A7) | [proved] | new |
| A14 | petals (dual of star) $\in\mathcal T_N$; nested chain (dual of path) $\in\mathcal T_N$ ($N\ge3$) | [proved] | new |
| A15 | wheels $W_{N-1}$ from pyramids; octahedron/icosahedron skeletons from cube/dodecahedron | [numerical] | — |
| A16 | $N=4$: theta-with-loop and dual-of-diamond occur | [numerical] | — |
| A17 | no non-simple $G$ in $\approx1.04\cdot10^5$ samples, $N\le8$; observed type lists = predicted for $N=3,4$ | [numerical] | new |
| A18 | Conjecture C; characterisation conjecture | [conjecture] | new |
| A19 | first-order Melnikov argument proves a.s. MS | [failed] (finitely many conditions; see §2) | — |
