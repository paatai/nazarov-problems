# Blind reconstruction (level 1) — sphere-skeletons, claims S1–S4

Status line (2026-12-07, 17:50 UTC): IN PROGRESS — §§0–2 written (setting, S2); S1 being written; S3, S4 next.
Inputs used: `blind_statements.md`, `NOTE.md` §§1–5 only, `paper/skeleton-topology/main.tex` [Iva3], general literature.
Not opened: `constructor_A.md`, `NOTE.md` §6, any audit file, `code_A/`. Level: **1** (statements only).
Own code: `code_blind/` (numerical evidence and exact sympy checks; single-threaded, tiny).

## 0. Verdicts (to be confirmed at the end)

| claim | verdict | one-line key idea |
|---|---|---|
| S1 | (pending) | |
| S2 | (pending) | |
| S3 | (pending) | |
| S4 | (pending) | |

## 1. Setting, notation, elementary formulae (my own derivations)

Points $a=(a_1,\dots,a_N)$, distinct, on $\widehat{\mathbb C}\cong S^2$ (unit sphere, stereographic chart, spherical metric
$ds=2|dz|/(1+|z|^2)$, area $dA=4\,dm/(1+|z|^2)^2$, total $4\pi$). Chordal distance $d(z,b)=2|z-b|/\sqrt{(1+|z|^2)(1+|b|^2)}$,
$d(z,\infty)=2/\sqrt{1+|z|^2}$. Put $V=V_a=\sum_i\log d(\cdot,a_i)$; it differs from $U_a$ of the statements by a constant
$C(a)$, so critical points, Hessians, flow lines and basins are the same. Hence $V$ is real-analytic on $S^2\setminus\{a_i\}$,
$V\to-\infty$ at each $a_i$, and $V_{\rho a}\circ\rho=V_a$ for every rotation $\rho$ (chordal distance is rotation invariant).

**(1.1) Chart formula.** If $\infty\notin a$, $V(z)=\log|p(z)|-\frac N2\log(1+|z|^2)+C$, $p=\prod(z-a_i)$. If $\infty=a_k$ the
same formula holds with $p=\prod_{i\ne k}(z-a_i)$ of degree $N-1$ (because $\log d(z,\infty)=\log2-\frac12\log(1+|z|^2)$).
In both cases, with $L=p'/p$,
$$\partial_zV=\tfrac12\Big(L-\frac{N\bar z}{1+|z|^2}\Big),\qquad \partial_z\partial_{\bar z}V=-\frac{N}{2(1+|z|^2)^2},\qquad
\partial_z^2V=\tfrac12\Big(L'+\frac{N\bar z^2}{(1+|z|^2)^2}\Big).$$
So $\Delta_{\rm flat}V=4\partial\bar\partial V=-2N/(1+|z|^2)^2$ and $\Delta_SV=\frac{(1+|z|^2)^2}{4}\Delta_{\rm flat}V=-N/2$ off the
$a_i$; in the sense of distributions $\Delta_SV=2\pi\sum_i\delta_{a_i}-\frac N2$.
The eigenvalues of the flat Hessian are $2(\partial\bar\partial V\pm|\partial^2V|)$ (write $u_{xx}+u_{yy}=4u_{z\bar z}$,
$u_{xx}-u_{yy}=4\,\mathrm{Re}\,u_{zz}$, $u_{xy}=-2\,\mathrm{Im}\,u_{zz}$). At a critical point the spherical Hessian is the flat one
(the metric is conformal and $dV=0$), with eigenvalues rescaled by a positive factor. Since $\partial\bar\partial V<0$:
a critical point is a nondegenerate maximum iff $|\partial^2V|<|\partial\bar\partial V|$, a nondegenerate saddle iff $>$,
degenerate iff $=$; there are no local minima off the $a_i$ (trace $<0$).

**(1.2) The point $\infty$ when $\infty\notin a$.** With $w=1/z$: $V=\sum_i\log|1-a_iw|-\frac N2\log(1+|w|^2)+C'$, so
$\partial_wV(0)=-\frac12\sum a_i$, $\partial_w^2V(0)=-\frac12\sum a_i^2$, $\partial_w\partial_{\bar w}V(0)=-\frac N2$. Thus $\infty$ is
critical iff $\sum a_i=0$, and then it is a nondegenerate max iff $|\sum a_i^2|<N$, a nondegenerate saddle iff $|\sum a_i^2|>N$.

**(1.3) Rotation symmetry.** If a rotation $\rho\ne{\rm id}$ maps the set $\{a_i\}$ onto itself and fixes $c\notin\{a_i\}$, then
$V\circ\rho=V$, so $\nabla_SV(c)$ is fixed by the rotation $d\rho_c\neq{\rm id}$ of $T_cS^2$, hence $c$ is critical; if $\rho$ has
order $k\ge3$, the symmetric matrix ${\rm Hess}_SV(c)$ commutes with a rotation by $2\pi/k\notin\{0,\pi\}$, so it is scalar, equal to
$\frac12\Delta_SV(c)\,I=-\frac N4 I$: $c$ is a **nondegenerate local maximum**. A reflection (mirror plane) preserving $\{a_i\}$
gives a mirror great circle $C$; $\nabla_SV$ is tangent to $C$ on $C$, so $C\setminus\{a_i\}$ is invariant, and critical points
of $V|_C$ are critical points of $V$.

**(1.4) A smooth model of the flow.** In $\mathbb R^3$, with $x_i\in S^2$ the points and $P_x=I-xx^{T}$, let
$$Y_a(x)=-P_x\sum_i (x-x_i)\prod_{j\ne i}|x-x_j|^2\qquad(x\in S^2).$$
This is a *polynomial* tangent vector field on $S^2$, depending polynomially on $a$. On $S^2\setminus\{x_j\}$,
$Y_a=-w\,\nabla_SV$ with $w=\prod_j|x-x_j|^2>0$ (because $V=\sum\log|x-x_i|$ and $\nabla_S=P_x\nabla$), so $Y_a$ and the descending
gradient field $X=-\nabla_SV$ have the same oriented trajectories off the $a_i$. At $x_k$: $Y_a(x_k)=0$ and
$DY_a(x_k)=-\prod_{j\ne k}|x_k-x_j|^2\,{\rm Id}$ (all other terms vanish to second order): a **hyperbolic sink**. At a critical point
$c$ of $V$: $DY_a(c)=-w(c){\rm Hess}_SV(c)$; so nondegenerate maxima are hyperbolic sources and nondegenerate saddles hyperbolic
saddles of $Y_a$. The zeros of $Y_a$ are exactly the $a_i$ and the critical points of $V$.
$\Psi=e^{2V}$ is smooth on $S^2$ and $\frac{d}{dt}\Psi=-2\Psi w|\nabla_SV|^2<0$ along non-constant orbits of $Y_a$ off the $a_i$
(strict Lyapunov function); in particular $Y_a$ has no closed orbits and its nonwandering set is its zero set.

Index sum (Poincaré–Hopf) when all zeros of $Y_a$ are isolated: $\sum{\rm ind}=\chi(S^2)=2$, sinks and sources have index $+1$,
hyperbolic saddles $-1$.

## 2. S2 (nondegeneracy) — proof

**Claim.** For Lebesgue-a.e. $a\in\mathbb C^N$ with distinct entries (hence for a.e. configuration of $N$ i.i.d. uniform points),
all critical points of $V_a$ on $S^2$ are nondegenerate.

*Proof.* Uniform points are a.s. finite and distinct, and the uniform law has density $\pi^{-1}(1+|z|^2)^{-2}$ in the chart, so it
suffices to prove the statement for Lebesgue-a.e. $a\in\mathbb C^N$.
Let $\Omega=\{(z,a)\in\mathbb C\times\mathbb C^N: a_i \text{ distinct},\ z\ne a_i\ \forall i\}$ and
$G(z,a)=2\partial_zV_a(z)=\sum_i\frac1{z-a_i}-\frac{N\bar z}{1+|z|^2}$, a real-analytic map $\Omega\to\mathbb C\cong\mathbb R^2$.
Its derivative in the $a_j$-direction is the complex-linear map $\alpha\mapsto\alpha/(z-a_j)^2$ (and $\partial G/\partial\bar a_j=0$),
which is onto $\mathbb C$. So $D G$ is onto at every point; $W=G^{-1}(0)$ is a real-analytic submanifold of dimension $2N$, and
$\pi:W\to\mathbb C^N$, $\pi(z,a)=a$, is smooth between manifolds of equal dimension. By Sard's theorem the critical values of $\pi$
form a null set. If $a$ is a regular value of $\pi$ and $G(z,a)=0$, then for every $\alpha\in\mathbb C^N$ there is $\zeta$ with
$D_zG\,\zeta+D_aG\,\alpha=0$; since $D_aG$ is onto, $D_zG$ (the real $2\times2$ Jacobian of $z\mapsto G(z,a)$) is onto, i.e.
invertible. Its determinant is $|\partial_zG|^2-|\partial_{\bar z}G|^2=4(|\partial^2V|^2-|\partial\bar\partial V|^2)$, so $z$ is a
nondegenerate critical point by (1.1). This covers all critical points in $\mathbb C$. The point $\infty$ is critical only if
$\sum a_i=0$ (1.2), a null set. $\square$

Remark. Nothing beyond Sard is needed; MS (absence of saddle connections) is *not* claimed in S2 and not proved here.

## 3. S1 (structure on the sphere) — proof

Throughout, $N\ge2$ and $a$ is MS. Nondegenerate critical points are isolated and none accumulates at an $a_i$ (there
$|\nabla V|\to\infty$), so the set of maxima $\mathcal M$ ($M$ points) and of saddles $\mathcal S$ ($S$ points) is finite.
For a saddle $s$: $W^u(s)=\{s\}\cup\delta_1(s)\cup\delta_2(s)$ (descending separatrices), $W^s(s)=\{s\}\cup\sigma_1(s)\cup\sigma_2(s)$
(ascending separatrices), $e_s=\sigma_1(s)\cup\{s\}\cup\sigma_2(s)$, $K=\mathcal M\cup\bigcup_se_s$. $X=-\nabla_SV$, flow $\Phi_t$.

**Lemma 3.1 (trapping discs).** There are pairwise disjoint closed geodesic discs $D_i\ni a_i$, free of critical points, with
$\partial_nV>0$ on $\partial D_i$ ($n$ outer normal), such that every $X$-trajectory meeting $D_i\setminus\{a_i\}$ stays in $D_i$, the
geodesic distance to $a_i$ decreasing strictly, and reaches $a_i$ in finite time.
*Proof.* Rotate $a_i$ to $0$: $V=\log|z|+h(z)$ with $h$ real-analytic near $0$, so $\langle\nabla_{\rm flat}V,z\rangle=1+O(|z|)\ge\frac12$
for $|z|\le r_0$; since $X=-\lambda^{-2}\nabla_{\rm flat}V$ ($\lambda=2/(1+|z|^2)$), $\frac{d}{dt}|z|^2\le-c<0$ there. Euclidean discs
about $0$ are geodesic discs. $\square$

**Lemma 3.2 (limits).** Let $x$ be neither a zero nor a critical point. (a) The backward trajectory of $x$ exists for all
$t\le0$ and converges to a critical point $c$ with $V(c)>V(x)$; if $c$ is a saddle, the trajectory is $\delta_1(c)$ or $\delta_2(c)$.
(b) Forward, either the trajectory terminates at some $a_i$, or it exists for all $t\ge0$ and converges to a saddle $s$, and then it is
$\sigma_1(s)$ or $\sigma_2(s)$.
*Proof.* $\frac{d}{dt}V=-|\nabla_SV|^2$. (a) Backward the orbit stays in $\{V\ge V(x)\}$, a compact subset of $S^2\setminus\{a_i\}$, so
it exists for all $t\le0$, and its $\alpha$-limit set is nonempty, compact, connected and consists of critical points (LaSalle), hence
is one point $c$; the rest is the stable/unstable manifold theorem for the hyperbolic zero $c$ of $Y_a$ (1.4). (b) If the orbit
never meets $\bigcup D_i$, it stays in the compact set $S^2\setminus\bigcup\mathrm{int}\,D_i$ and converges to a critical point $c$ as
before; $c$ is not a maximum, since maxima are hyperbolic sources of $Y_a$; so $c$ is a saddle and $x\in W^s(c)$. Otherwise use 3.1. $\square$

*Consequences of MS.* Each $\delta_j(s)$ terminates at a zero $a_j(s)$ (otherwise, by 3.2(b), it would be an ascending separatrix of
some saddle $s'$, a saddle connection; $s'=s$ is impossible since $V$ decreases strictly). Each $\sigma_i(s)$ converges backward to a
maximum $m_i(s)$ (otherwise, by 3.2(a), it is a descending separatrix of a saddle).

**Lemma 3.3 (partition).** $S^2=B(a_1)\sqcup\dots\sqcup B(a_N)\sqcup K$. (By 3.2(b) a point that is not critical and not a zero lies
in a basin or on some $\sigma_i(s)$; points of $K$ never reach a zero.)

**Lemma 3.4 (basins: open discs of area $4\pi/N$; valid for every configuration of distinct points).**
*Proof.* Fix $i$, $D=D_i$. For $q\in\partial D$ the backward orbit exists for all time (3.2(a)); put $\psi(q,t)=\Phi_{-t}(q)$,
$(q,t)\in\partial D\times[0,\infty)$. By 3.1, a trajectory that is in $D$ at some time has strictly smaller distance to $a_i$ later,
so it meets $\partial D$ at most once and never returns outside: $\psi$ is injective with image $B(a_i)\setminus{\rm int}\,D$ (a point of
$B(a_i)\setminus{\rm int}\,D$ flows into $D$, crossing $\partial D$ at a unique time $\tau\ge0$). $\psi$ extends smoothly and injectively
to $\partial D\times(-\eta,\infty)$, and it is an immersion because $X$ is transversal to $\partial D$ and $\Phi_{-t}$ is a
diffeomorphism; by invariance of domain this extension is a homeomorphism onto an open set. Hence $B(a_i)={\rm int}\,D\cup
\psi(\partial D\times(-\eta,\infty))$ is open, and gluing geodesic polar coordinates on $D$ with $\psi(q,t)\mapsto(r_0+t)e^{i\theta(q)}$
on $B(a_i)\setminus{\rm int}\,D$ (pasting lemma; inverse continuous by invariance of domain) gives a homeomorphism $B(a_i)\to\mathbb R^2$.
*Area.* Off the zeros ${\rm div}_SX=-\Delta_SV=N/2$, so (Liouville) $\det D\Phi_{-t}=e^{-Nt/2}$ for the area form. Since
$\psi(q,t)=\Phi_{-t}(\psi(q,0))$, the Jacobian of $\psi$ with respect to $d\ell(q)\,dt$ is $e^{-Nt/2}|\langle X(q),n(q)\rangle|=
e^{-Nt/2}\partial_nV(q)$. By the change of variables formula and Green's formula on $D\setminus D(a_i,\epsilon)$, $\epsilon\to0$
(the inner boundary term tends to $2\pi$ because $V=\log d(\cdot,a_i)+$smooth):
$${\rm Area}(B(a_i)\setminus D)=\frac2N\int_{\partial D}\partial_nV\,d\ell=\frac2N\Big(2\pi-\frac N2{\rm Area}(D)\Big),
\qquad {\rm Area}(B(a_i))=\frac{4\pi}N.\quad\square$$

**Lemma 3.5 (the two sides of an edge).** Let $s$ be a saddle. (a) There is a neighbourhood $U$ of $s$, cut by
$W^s_{\rm loc}\cup W^u_{\rm loc}$ into four quadrants, such that the closed half $\{$quadrants adjacent to $\delta_j(s)\}\cup
(\delta_j(s)\cap U)$, minus $e_s$, lies in $B(a_j(s))$, $j=1,2$. (b) Every $p\in e_s$ has an open neighbourhood $N_p$, homeomorphic to
a disc, with $N_p\cap K=N_p\cap e_s$ an arc cutting $N_p$ into two components, one in $B(a_1(s))$ and one in $B(a_2(s))$; following
$e_s$ these sides are consistent. Hence the faces of $K$ on the two sides of $e_s$ are $B(a_1(s))$ and $B(a_2(s))$.
*Proof.* Hartman–Grobman for the hyperbolic saddle $s$ of $Y_a$ gives a homeomorphism $H$ of a neighbourhood of $s$ onto $(-1,1)^2$
taking orbit arcs to orbit arcs of $(\dot x,\dot y)=(x,-y)$, $W^u_{\rm loc}$ to the $x$-axis, $W^s_{\rm loc}$ to the $y$-axis; say
$\delta_1\leftrightarrow\{x>0\}$. The point $q=H^{-1}(\frac12,0)\in\delta_1(s)$ flows into ${\rm int}\,D_{a_1(s)}$; by continuous
dependence a neighbourhood $W\supset H^{-1}(\{\frac12\}\times(-\varepsilon,\varepsilon))$ of $q$ does too, so $W\subset B(a_1(s))$. A
linear orbit from $(x_0,y_0)$, $0<x_0<\frac12$, $|y_0|<\varepsilon$, reaches $x=\frac12$ at height $2x_0y_0\in(-\varepsilon,\varepsilon)$
without leaving the box; basins are invariant, so $H^{-1}((0,\frac12)\times(-\varepsilon,\varepsilon))\subset B(a_1(s))$. Take
$U=H^{-1}((-\frac12,\frac12)\times(-\varepsilon,\varepsilon))$. (b) For $p=s$ use (a). For $p\in\sigma_i(s)$, $\Phi_T(p)\in U\cap W^s_{\rm loc}$
for some $T$, and $\Phi_T$ is a homeomorphism of a neighbourhood of $p$ onto a small box around $\Phi_T(p)$ in $U$, mapping
$e_s$ onto the $y$-axis part; $K$ is a union of orbits, and for $U$ and the neighbourhood of $p$ small, $K$ meets them only in $e_s$
(the other closed edges $\bar e_{s'}$ and the maxima are finitely many compact sets not containing $s$, resp. $p$). Pull back the two
half-boxes. Consistency along $e_s$ follows from connectedness of $e_s$ and local constancy. $\square$

**Lemma 3.6 ($K$ is a finite plane multigraph; every vertex has degree $\ge1$).** Each $\sigma_i(s)\cup\{s,m_i(s)\}$ is an arc
($V$ is strictly monotone on it, so $V$ restricted to this compact set is a homeomorphism onto $[V(s),V(m_i(s))]$); $\sigma_1(s)\cap
\sigma_2(s)=\emptyset$; so $\bar e_s$ is an arc from $m_1(s)$ to $m_2(s)$ if these differ and a Jordan curve (a loop) otherwise.
Distinct orbits are disjoint, so distinct edges are disjoint and contain no vertex. Near a vertex $m$ (a hyperbolic source of $Y_a$,
topologically conjugate to $\dot x=x$) $K$ is a finite star of arcs (the darts), so $K$ is a tame finite plane multigraph with $M$
vertices and $S$ edges. *Degree $\ge1$.* If no ascending separatrix started at a maximum $m$, a small punctured disc $U_m^*$ around
$m$, all of whose points converge backward to $m$, would miss $K$, so (being connected) lie in one basin $B(a_i)$. A small circle
$\gamma\subset U_m^*$ around $m$ lies in the open disc $B(a_i)$, so one of the two components of $S^2\setminus\gamma$ lies in $B(a_i)$
(pull back by a homeomorphism $B(a_i)\cong\mathbb R^2$ the bounded component of the complement of the image of $\gamma$). The small
one contains $m\notin B(a_i)$, the large one contains $a_k$, $k\ne i$ (here $N\ge2$), and $a_k\notin B(a_i)$. Contradiction. $\square$

**Proposition 3.7 (faces, connectedness).** (i) The faces (components of $S^2\setminus K$) are exactly the $N$ basins.
(ii) $K=\bigcup_i\partial B(a_i)$, each $\partial B(a_i)$ is connected, and $K$ is connected.
*Proof.* (i) By 3.3 the basins are disjoint connected open sets (3.4) whose union is $S^2\setminus K$. (ii) $\partial B(a_i)$ is
disjoint from all basins (they are open and disjoint), so $\partial B(a_i)\subset K$. Conversely, points of edges lie in
$\partial B(a_1(s))$ by 3.5(b), and vertices are endpoints of edges (3.6), hence in the closed set $\partial B(a_1(s))$. If
$\varphi:\mathbb D\to B(a_i)$ is a homeomorphism, $\partial B(a_i)=\bigcap_{0<r<1}\overline{\varphi(\{r<|z|<1\})}$ (a point of the
intersection lying in $B(a_i)$, $=\varphi(z_0)$, has the neighbourhood $\varphi(\{|z|<r\})$, $|z_0|<r$, missing $\varphi(\{r<|z|<1\})$;
conversely boundary points are limits of $\varphi(z_k)$ with $|z_k|\to1$), a decreasing intersection of compact connected sets,
hence connected (and nonempty as $B(a_i)\ne S^2$). If $K=A\sqcup A'$ with $A,A'$ closed and nonempty, each $\partial B(a_i)$ lies in
one of them; $W=A\cup\bigcup\{B(a_i):\partial B(a_i)\subset A\}$ and the analogous $W'$ are closed (finite unions of closures),
disjoint, nonempty and cover $S^2$, contradicting connectedness of $S^2$. $\square$

**Proposition 3.8 ($S=N+M-2$).** Poincaré–Hopf for $Y_a$ (1.4): $N$ sinks and $M$ sources of index $+1$, $S$ saddles of index $-1$,
so $N+M-S=2$. (Only nondegeneracy is used. Equivalently Euler's formula for the connected map $K$ with $M$ vertices, $S$ edges and $N$
faces.) $\square$

**Proposition 3.9 (isthmus $\Leftrightarrow$ loop saddle).** For a saddle $s$: $e_s$ is an isthmus of $K$ (deleting the open edge
$e_s$ disconnects $K$) iff $a_1(s)=a_2(s)$.
*Proof.* By 3.5 the faces on the two sides of $e_s$ are $B(a_1(s))$ and $B(a_2(s))$; they coincide iff $a_1(s)=a_2(s)$. It remains to
use the plane-graph fact: *in a connected finite tame plane multigraph $\Gamma\subset S^2$, an edge $e$ is a cut edge iff the faces on
its two sides coincide.* ($\Leftarrow$ contrapositive) If $e$ is not a cut edge, it lies on a cycle $Z$ (the loop itself, or $e$ plus a
path in $\Gamma-e$ joining its ends); $Z$ is a Jordan curve containing the smooth open arc $e$, so by the Jordan curve theorem the two
local sides of $e$ lie in different components of $S^2\setminus Z$, hence in different faces. ($\Rightarrow$) If $e$ is a cut edge
(not a loop), $\Gamma-e$ has $2$ components, $V$ vertices, $E-1$ edges, so by Euler's formula $V-E+F=1+c$ for plane multigraphs
[Diestel, *Graph Theory*, Thm 4.2.9; multigraphs by subdivision] it has $F(\Gamma-e)=F(\Gamma)$ faces. The faces of $\Gamma-e$ are
the components of $(S^2\setminus\Gamma)\cup e$; if the two sides of $e$ were different faces $F_1\neq F_2$, then $F_1\cup e\cup F_2$ would
be one face of $\Gamma-e$ (open and connected by 3.5(b)-type neighbourhoods of the points of $e$, with boundary in $\Gamma-e$) and all
other faces of $\Gamma$ would persist, so $F(\Gamma-e)=F(\Gamma)-1$, a contradiction. Apply this to $\Gamma=K$ (connected by 3.7). $\square$

(The planar paper [Iva3, Thm 1.4(b)] has the same equivalence; its proof transfers, the only change being that on $S^2$ all
faces are bounded and finitely many, which only simplifies it.)

**Proposition 3.10 (degree-2 loop vertex $\Leftrightarrow N=2$).** For MS configurations with $N\ge2$: some vertex of degree $2$
carries a loop iff $N=2$.
*Proof.* If $m$ has degree $2$ and carries the loop $e_s$, both darts at $m$ belong to $e_s$, so $\bar e_s$ is a connected component
of $K$; $K$ is connected (3.7), so $K=\bar e_s$, $M=S=1$, and $N=S-M+2=2$ by 3.8. Conversely let $N=2$. By rotation invariance
$a=(t,-t)$ with $t>0$; antipodal pairs are $t=1$. Here $p=z^2-t^2$, $p'=2z$, $2p-zp'=-2t^2$, $R(z)=-z/t^2$ (see (4.1)), so the finite
critical points solve $\bar z=-z/t^2$: for $t\ne1$ only $z=0$, with $|R'(0)|=t^{-2}$; and $\infty$ is critical ($\sum a_i=0$) with
$|\sum a_i^2|/N=t^2$ (1.2). So for $t\neq1$ there are exactly one nondegenerate maximum and one nondegenerate saddle
($t>1$: max $0$, saddle $\infty$; $t<1$: the reverse), the configuration is MS (one saddle, no homoclinic orbit since $V$ decreases
strictly), $M=S=1$, and the unique edge is a loop at the unique vertex, of degree $2$. (For $t=1$, $V\equiv{\rm const}$ on the great
circle $i\mathbb R\cup\{\infty\}$, a circle of degenerate maxima: not MS.) $\square$

**S1 verdict: VALID** (all parts reconstructed; MS used for: descending separatrices end at zeros and ascending ones start at maxima,
which gives the partition 3.3, the sides 3.5 and the faces; S2-type nondegeneracy alone gives 3.4 and 3.8).
