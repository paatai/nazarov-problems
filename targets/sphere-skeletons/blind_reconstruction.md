# Blind reconstruction (level 1) — sphere-skeletons, claims S1–S4

Status line (2026-12-07, 18:07 UTC): COMPLETE — all sections written and proof-read; S1 VALID, S2 VALID, S3 VALID with one
correction (degenerate maxima), S4 VALID.
Inputs used: `blind_statements.md`, `NOTE.md` §§1–5 only, `paper/skeleton-topology/main.tex` [Iva3], general literature.
Not opened: `constructor_A.md`, `NOTE.md` §6, any audit file, `code_A/`. Level: **1** (statements only).
**Blindness incident (disclosed):** at 17:57 UTC a keyword search over the whole of `NOTE.md` (meant to re-check the definition of
$\mathcal T_N$ in §2) also displayed nine lines of the §6 ledger (lines 120–128: one-line statements and tags of its items L4, L6,
L7, L7′, L9, L10; no proofs). At that time §§1–5 of this file, including the six-map list of (5.4) and its computer enumeration,
were already written. Nothing in §§1–5 was changed in response; later edits are rigor/citation fixes only and are listed in §6.
Own code: `code_blind/` (numerical evidence and exact sympy checks; single-threaded, tiny).

## 0. Verdicts

| claim | verdict | one-line key idea |
|---|---|---|
| S1 | **VALID** | polynomial model field $Y_a=-\prod_j\lvert x-x_j\rvert^2\,\nabla_SV$ (hyperbolic sinks at the points); basins are flow-outs of trapping discs, area $4\pi/N$ by ${\rm div}_S(-\nabla_SV)=N/2$ + Green; faces/connectedness from $\partial B(a_i)$ connected; Poincaré–Hopf; isthmus via Jordan + Euler |
| S2 | **VALID** | $\partial_zV$ is a submersion in the parameters; Sard for the projection of the critical set |
| S3 | **VALID with one correction** | $\partial_zV=0\iff\bar z=R(z)$, and $R'=-\partial^2V/\partial\bar\partial V$ at critical points; maxima are attracting fixed points of $\bar R$, each immediate basin of $\bar R\circ R$ holds a critical point of $R$ (Fatou), at most $2N-4$; Platonic cases by symmetry + exact counts. Correction: "local max iff $\lvert R'\rvert<1$" fails at degenerate maxima ($a=\{\pm1/\sqrt3,\pm i\}$, $z=0$); true for nondegenerate ones, which is all the bounds need |
| S4 | **VALID** | $N=1,2$ explicit; $N=3$: $a=\{-t,0,t\}$ with mirror circle gives figure-eight ($t=1$) and theta ($t=\sqrt3$), MS checked; positive probability by structural stability; six-map list from S1 + $M\le2$ + rotation systems |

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
$e_s$ onto the $y$-axis part; $K$ is a union of orbits, and $K\cap U$ is exactly the $y$-axis part of $U$, because by (a) every
other point of $U$ lies in a basin; so $K$ meets the neighbourhood of $p$ only in the pulled-back arc of $e_s$. Pull back the two
half-boxes (basins are invariant). Consistency along $e_s$ follows from connectedness of $e_s$ and local constancy. $\square$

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
(not a loop), $\Gamma-e$ has $2$ components, $V$ vertices, $E-1$ edges, so by Euler's formula $V-E+F=1+c$ for a finite graph with
$c$ components embedded in $S^2$ (Alexander duality [Hatcher, *Algebraic Topology*, Thm 3.44]: $\tilde H_0(S^2\setminus\Gamma)\cong
H^1(\Gamma)\cong\mathbb Z^{E-V+c}$; the same fact is [Diestel, *Graph Theory*, Lemma 4.2.2(iii)] for polygonal embeddings) it has
$F(\Gamma-e)=F(\Gamma)$ faces. The faces of $\Gamma-e$ are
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

## 4. S3 (critical points via an anti-holomorphic map; $M\le 2N-4$) — proof, with one correction

**(4.1) The equation and the map.** Chart as in (1.1) (it also works if $\infty$ is one of the points, with $\deg p=N-1$).
For $z\in\mathbb C\setminus\{a_i\}$: $\partial_zV=0\iff L(1+|z|^2)=N\bar z$. If this holds then $zL=N|z|^2/(1+|z|^2)\ne N$, so
$\bar z=L/(N-zL)=p'/(Np-zp')=R(z)$; conversely $\bar z=R(z)\in\mathbb C$ gives $\bar z(N-zL)=L$, i.e. the equation. The points
$a_i$ never satisfy $\bar z=R(z)$: $R(a_i)=-1/a_i$ (and $R(0)=\infty$ if $a_i=0$), and $\bar a_i=-1/a_i$ is impossible.
$p'$ and $Np-zp'$ have no common zero (it would be a multiple zero of $p$), $\deg p'=N-1$ (or $N-2$ if $\infty\in a$) and
$Np-zp'=\sum_k(N-k)c_kz^k$ ($p=\sum c_kz^k$) has degree $\le N-1$ with $z^{N-1}$-coefficient $c_{N-1}=-\sum a_i$ (or $=1$ if
$\infty\in a$); so **$\deg R=N-1$**, and if $\infty\notin a$, $R(\infty)=\infty\iff\sum a_i=0\iff\infty$ is critical (1.2).
So, with $f(z)=\overline{R(z)}$ (anti-holomorphic, of degree $N-1$ on $\widehat{\mathbb C}$), **the critical points of $V$ are
exactly the fixed points of $f$ in $\widehat{\mathbb C}$** (in a chart with $\infty\notin a$). This is the first part of S3. ✔

**(4.2) The Hessian identity.** $R'=(NL'+L^2)/(N-zL)^2$. At a critical point $N-zL=N/(1+|z|^2)$ and $L=N\bar z/(1+|z|^2)$, so
$$R'(z)=\frac{(1+|z|^2)^2}{N}L'(z)+\bar z^2=-\frac{\partial_z^2V(z)}{\partial_z\partial_{\bar z}V(z)}.$$
By (1.1): **a critical point is a nondegenerate maximum iff $|R'(z)|<1$, a nondegenerate saddle iff $|R'(z)|>1$, and degenerate iff
$|R'(z)|=1$.** (Numerically confirmed to $10^{-13}$ on random configurations, `code_blind/crit.py`.)

*Correction to the literal wording of S3.* "A critical point is a local maximum iff $|R'(z)|<1$": the "if" direction always holds;
the "only if" holds for nondegenerate critical points (in particular for all MS configurations, the setting in which $M$ is used),
but **fails at degenerate local maxima, which exist.** Counterexample: $N=4$, $a=\{1/\sqrt3,-1/\sqrt3,i,-i\}$ (no point at $\infty$).
$V$ is even ($a=-a$), $L(0)=-\sum 1/a_i=0$, so $0$ is critical, and $R'(0)=L'(0)/N=-\frac14\sum a_i^{-2}=-\frac14(3+3-1-1)=-1$:
$|R'(0)|=1$. Taylor expansion ($\log|z-a|=\log|a|-{\rm Re}\sum_k (z/a)^k/k$, $\sum a_i^{-2}=4$, $\sum a_i^{-4}=20$, odd sums $0$):
$$V(z)-V(0)=-2{\rm Re}(z^2)-2|z|^2-5{\rm Re}(z^4)+|z|^4+O(|z|^6)=-4x^2-4x^4+32x^2y^2-4y^4+O(|z|^6).$$
For $|z|^2\le1/16$, $32x^2y^2\le2x^2$, so $V(z)-V(0)\le-2x^2-4x^4-4y^4+C|z|^6<0$ for $0<|z|<r$: **$0$ is a strict (degenerate) local
maximum with $|R'(0)|=1$.** (Numerically $\max_{|z|=r}(V-V(0))\approx-4r^4$, `crit.py`.) Such configurations form a null set (S2), so
nothing else in S1–S4 is affected.

**(4.3) Finiteness ($N\ge3$).** $Q=f\circ f=\bar R\circ R$ ($\bar R(w)=\overline{R(\bar w)}$) is a rational map of degree $(N-1)^2\ge4$,
hence $\ne{\rm id}$, with $(N-1)^2+1$ fixed points counted with multiplicity; fixed points of $f$ are fixed points of $Q$. So for
$N\ge3$ every configuration has finitely many critical points (all isolated). At a fixed point $z_0$ of $f$,
$Q'(z_0)=\bar R'(\bar z_0)R'(z_0)=|R'(z_0)|^2$.

**(4.4) Fatou count.** *Claim: for $N\ge3$, $f$ has at most $2N-4$ attracting fixed points ($|R'|<1$) in $\widehat{\mathbb C}$.*
Let $z_0$ be one. It is an attracting fixed point of $Q$ ($0\le Q'(z_0)<1$); let $A$ be its immediate basin for $Q$. By Fatou's
theorem [Milnor, *Dynamics in one complex variable*, 3rd ed., Thm 8.6: for a rational map of degree $\ge2$ the immediate basin of
every attracting cycle contains a critical point] $A$ contains a critical point $c$ of $Q$. Since $f\circ Q=Q\circ f$ and $f(z_0)=z_0$,
$f$ maps the basin of $z_0$ into itself and, being continuous, maps the component $A$ into $A$. $Q$ is not locally injective at
$c$ iff $R$ is not locally injective at $c$ or $\bar R$ is not at $R(c)$, i.e. $R$ is not at $\overline{R(c)}=f(c)$. So $c$ or
$f(c)$ is a critical point of $R$ lying in $A$. Immediate basins of distinct attracting fixed points are disjoint, and $R$ has at most
$2\deg R-2=2N-4$ critical points (Riemann–Hurwitz). $\square$

**(4.5) Bounds for nondegenerate (in particular MS) configurations, $N\ge3$.** Choose (by a rotation, which changes nothing in the
counts) a chart in which $\infty$ is neither a point nor critical. Then the critical points are the fixed points of $f$ in
$\mathbb C$, the maxima are the attracting ones (4.2), so **$M\le2N-4$**; by Poincaré–Hopf (3.8, which needs only nondegeneracy)
**$S=N+M-2\le3N-6$**, and the total is **$M+S=N+2M-2\le5N-10$**. ✔

**(4.6) Arbitrary configurations ($N\ge3$; beyond what the MS reading needs).**
(i) *$M\le2N-4$ for every configuration, degenerate maxima included.* The critical points are finite (4.3), so each local maximum
$z_k$ is a strict local maximum (an isolated critical point that is a non-strict maximum would have nearby points of equal value,
which are maxima, hence critical). Take disjoint closed discs $\Delta_k\ni z_k$ avoiding the $a_i$ with $\max_{\partial\Delta_k}V<V(z_k)$.
$V_{a'}\to V_a$ uniformly on $\bigcup\Delta_k$ as $a'\to a$, so for $a'$ close to $a$ each $\Delta_k$ contains an interior local
maximum of $V_{a'}$; by S2 such $a'$ can be taken nondegenerate, and (4.5) gives $M(a)\le M(a')\le2N-4$.
(ii) *Total $\le5N-10$ for every configuration.* (Remark; this is the Khavinson–Neumann bound $5n-5$, $n=N-1$, for
$\bar z=R(z)$; my own route:) a degenerate critical point $z_0$ has Hessian of rank exactly $1$ (trace $<0$), so its index is
$\iota\in\{-1,0,1\}$ (implicit function theorem: in suitable coordinates $\nabla V\sim(u,g(y))$). It is a parabolic fixed point of
$Q$ with multiplier $|R'(z_0)|^2=1$, so by the parabolic analogue of Fatou's theorem [Milnor, 3rd ed., §10] each
immediate parabolic basin of $z_0$ contains a critical point of $Q$; $f$ permutes these basins with $f^2=Q$ fixing each, and as in
(4.4) the union of the immediate basins of $z_0$ contains a critical point of $R$. All these unions (over attracting and parabolic
fixed points) are pairwise disjoint, so $A+D\le2N-4$, where $A$, $D$ count nondegenerate maxima and degenerate critical points.
Poincaré–Hopf: $B=A+N-2+\sum_{\rm deg}\iota_j$ for the number $B$ of nondegenerate saddles, so the total is
$A+B+D=2A+N-2+\sum_j(1+\iota_j)\le2(A+D)+N-2\le5N-10$, and $B\le(A+D)+N-2\le3N-6$. (Only this remark uses the parabolic
theorem.)

**(4.7) Attainment.** *$N=3$:* $a=\{0,\sqrt3,-\sqrt3\}$ (three equally spaced points on a great circle) has $M=2$ (§5.3; the two
poles $\pm i$ are fixed by a rotation of order $3$, hence nondegenerate maxima by (1.3)); it is MS (§5.3).
*$N=4,6,12$ (vertices of the regular tetrahedron, octahedron, icosahedron).* Each face centre is fixed by a rotation of order $3$
preserving the vertex set, so by (1.3) the $F=2N-4$ face centres ($3F=2E$, $N-E+F=2$) are nondegenerate maxima: $M\ge2N-4$, and
$M=2N-4$ by (4.6)(i) (or by (4.5) once nondegeneracy is known). So the bound is attained. Moreover these configurations are **MS**:
* each edge midpoint is fixed by a rotation of order 2 preserving the vertex set, hence critical (1.3); exact computation
  (`code_blind/platonic_exact.py`, sympy, with ${\rm Hess}_SV(t,t')=\sum_i\big[\frac{t\cdot t'}{2(1-c_i)}-\frac{(x_i\cdot t)(x_i\cdot t')}
  {2(1-c_i)^2}\big]-\frac N2t\cdot t'$, $c_i=x_0\cdot x_i$, derived from $V=\sum\log|x-x_i|$) gives Hessian eigenvalues
  (along the edge, across it) $=(-1-\sqrt3,\ \sqrt3-1)$, $(-4,1)$, $(-3-\tfrac{11}{5}\sqrt5,\ -3+\tfrac{11}{5}\sqrt5)$, so the $3N-6$
  edge midpoints are nondegenerate saddles; face centres give $-\frac N4 I$ as predicted;
* there are no other critical points: $2N-4+3N-6=5N-10$ and the exact count of solutions of $\bar z=R(z)$ in a chart is $5N-10$:
  tetrahedron with vertices $0,\sqrt2\omega^k$ ($\omega=e^{2\pi i/3}$): $R=(r^3-4z^3)/(3r^3z)$, $r^3=2\sqrt2$, the equation becomes
  $z^3=r^3(1-3|z|^2)/4\in\mathbb R$, i.e. $4\rho^3+6\sqrt2\rho^2-2\sqrt2=0$ (one positive root) for $z^3>0$ and
  $4\rho^3-6\sqrt2\rho^2+2\sqrt2=0$ (two positive roots) for $z^3<0$: $9$ points, plus $\infty$ ($\sum a_i=0$): $10$;
  octahedron with vertices $0,\pm1,\pm i,\infty$: $R=(5z^4-1)/(z^5-5z)$, the equation is $z^4=(5|z|^2-1)/(|z|^2-5)\in\mathbb R$,
  giving $u=|z|^2\in\{3\pm2\sqrt2\}$ ($z^4>0$) and $u\in\{1,2\pm\sqrt3\}$ ($z^4<0$): $20$ points;
  icosahedron with vertices $0,\infty$ and the zeros of $z^{10}+11z^5-1$ (Klein's form): with $w=z^5$, $r=|z|^2$ the equation is
  $(r-11)w^2+66(r-1)w+1-11r=0$; complex roots need $r^6-11r^5+11r-1=0$ and negative discriminant $400(11r^2-23r+11)$, which leaves
  only $r=1$, $w=\pm i$ ($10$ points); real roots $w=\pm\rho^5$ lead to two degree-12 integer polynomials with exactly $4$ positive
  roots each (exact Sturm count, `code_blind/ico_count.py`; residuals $<10^{-29}$): $40$ points; total $50$;
* every edge $[v,v']$ lies on a mirror great circle; the open arc $(v,v')$ contains exactly one critical point, its midpoint, so
  $V|_{(v,v')}$ (which $\to-\infty$ at both ends) has its maximum there, the negative eigendirection is along the edge, and the two
  half-arcs are the descending separatrices; they terminate at $v,v'$. So no saddle connection exists.

**S3 verdict: VALID** for the intended reading (fixed-point characterisation; max/saddle criterion for nondegenerate critical
points; $M\le2N-4$, $S\le3N-6$, total $\le5N-10$ for MS — indeed all nondegenerate — configurations; attainment for $N=3,4,6,12$ by
MS configurations). **Correction:** the literal biconditional "local maximum iff $|R'|<1$" is false for degenerate critical points
(explicit counterexample above); $M\le2N-4$ nevertheless holds for every configuration ((4.6)(i)).

## 5. S4 (small $N$) — proof

**(5.0) Realisation principle.** *The set of MS configurations is open in the space of $N$-tuples of distinct points, and the
skeleton type is locally constant on it.* Hence $\{a:\ a \text{ MS},\ {\rm type}(a)=T\}$ is open, so "$T$ is the type of some MS
configuration" and "$T$ occurs with positive probability" are equivalent (the uniform product law has a positive continuous
density), and the two definitions of $\mathcal T_N$ (blind statements vs. NOTE §2) coincide.
*Proof.* By (1.4), $a$ is MS iff $Y_a$ is a Morse–Smale vector field on $S^2$: its zeros are hyperbolic iff $a$ is nondegenerate;
it has no closed orbits and its nonwandering set is its zero set (strict Lyapunov function $\Psi$); and stable/unstable manifolds
are transversal iff there is no saddle connection (on a surface the only possibly non-transversal pairs are the 1-dimensional
$W^u(s)$, $W^s(s')$ of saddles, which meet iff they share an orbit; $W^u(s)\cap W^s(s)=\{s\}$ as $V$ decreases strictly). Morse–Smale
fields on a closed surface form an open set of $\mathfrak X^1(S^2)$ and are structurally stable [Peixoto, Topology 1 (1962) 101–120;
Palis–Smale, Proc. Symp. Pure Math. 14 (1970); Palis–de Melo, *Geometric theory of dynamical systems*, Ch. 4], and $a\mapsto Y_a$ is
continuous into $\mathfrak X^1(S^2)$ (polynomial in $(x,a)$). So for $a'$ near $a$, $a'$ is MS and some homeomorphism $h$ of $S^2$
maps orbits of $Y_a$ onto orbits of $Y_{a'}$, preserving their orientation. $h$ maps sinks to sinks, sources to sources and saddles to
saddles (topological characterisations); the sinks of $Y_{a'}$ are exactly the points $a'_j$ (no local minima of $V_{a'}$), the
sources its maxima; $h(W^s(s))=W^s(h(s))$, so $h(e_s)=e_{h(s)}$, $h(K_a)=K_{a'}$ with vertices to vertices. $\square$

**(5.1) $\mathcal T_1$.** Rotate $a_1$ to $0$: $V=\log|z|-\frac12\log(1+|z|^2)$ increases with $|z|$; the only critical point is
$\infty$, a nondegenerate maximum ((1.2): $\sum a_i=0$, $|\sum a_i^2|=0<1$); no saddles, so MS; $K=\{\infty\}$: **one vertex, no
edge**, for every configuration. ✔

**(5.2) $\mathcal T_2$.** By 3.10, the MS configurations with $N=2$ are exactly the non-antipodal pairs (a set of full measure), and
each has $M=S=1$ with $K$ = **one vertex carrying one loop**. (In the normal form $a=(t,-t)$, $t\ne1$, $K$ is the great circle
$i\mathbb R\cup\{\infty\}$: it is a mirror circle for $z\mapsto-\bar z$, and its two arcs between $0$ and $\infty$ contain no other
critical point, so they are the ascending separatrices of the saddle; the two faces are the two hemispheres, of area $2\pi$ each.)
So $\mathcal T_2$ consists of exactly this one type (in agreement with the case "one vertex, one loop" quoted in NOTE §5). ✔

**(5.3) $N=3$: the figure-eight and the theta occur.** Let $a_t=\{-t,0,t\}$, $t>0$ (three points on the great circle
$\mathbb R\cup\{\infty\}$, the middle one equidistant from the others; $t=\sqrt3$ is the equilateral case). Then $p=z^3-t^2z$,
$R=(t^2-3z^2)/(2t^2z)=\frac1{2z}-\frac{3z}{2t^2}$, $R'=-\frac1{2z^2}-\frac3{2t^2}$, and $\bar z=R(z)\iff z^2=t^2(1-2|z|^2)/3\in\mathbb R$:
* $z=x$ real: $x^2=t^2/(3+2t^2)$, two points $\pm x_0\in(-t,t)\setminus\{0\}$, with $|R'|=(3+t^2)/t^2>1$: nondegenerate saddles;
* $z=iy$: $y^2=t^2/(2t^2-3)$, solvable iff $t^2>3/2$; then $|R'(\pm iy_0)|=|t^2-3|/t^2<1$: nondegenerate maxima;
* $\infty$: critical ($\sum a_i=0$) with $|\sum a_i^2|/N=2t^2/3$: a nondegenerate maximum if $t^2<3/2$, a saddle if $t^2>3/2$.

(These agree with the numerics in `crit.py`.) The circle $C=\mathbb R\cup\{\infty\}$ is a mirror circle ($z\mapsto\bar z$ preserves
$a_t$), so at points of $C$ the Hessian eigendirections are tangent and normal to $C$.
*Saddles $\pm x_0$:* $(0,t)$ contains no critical point but $x_0$, and $V\to-\infty$ at $0,t$, so $V|_{(0,t)}$ is maximal at $x_0$; the
tangent eigenvalue is $\le0$, hence $<0$ (nondegenerate saddle), so the invariant arcs $(0,x_0)$ and $(x_0,t)$ are the descending
separatrices of $x_0$; they terminate at $0$ and $t$. Same for $-x_0$.
*Case $t^2<3/2$ (e.g. $t=1$):* $M=1$ (at $\infty$), $S=2$; all descending separatrices end at points of $a_t$, so $a_t$ is MS; both edges
are loops at the only vertex: $K$ is the **figure-eight**.
*Case $t^2>3/2$ (e.g. $t=\sqrt3$):* $M=2$ ($\pm iy_0$), $S=3$ ($\pm x_0,\infty$). The arc $(t,+\infty]\cup[-\infty,-t)$ of $C$ contains no
critical point but $\infty$, so the descending separatrices of $\infty$ are $(t,\infty)$ and $(-\infty,-t)$; hence $a_t$ is MS. Each
saddle on $C$ has one ascending separatrix in the invariant open half-plane $H=\{{\rm Im}\,z>0\}$ and one in $-H$; the one in $H$
converges backward to a maximum in $\overline H$ (MS), and the only one is $iy_0$; similarly in $-H$. So all three edges join $iy_0$ to
$-iy_0$: $K$ is the **theta**.
Both configurations ($t=1$ and $t=\sqrt3$) are MS, so by (5.0) the figure-eight and the theta belong to $\mathcal T_3$. ✔
(For $t=\sqrt3$, $M=2=2N-4$: the case $N=3$ of the attainment in S3.)

**(5.4) $\mathcal T_3$ is contained in a list of six maps.** Let $a$ be MS, $N=3$. By S1, $K$ is a connected tame plane multigraph
in $S^2$ with exactly $3$ faces and $S=M+1$ edges; by S3 (4.5), $M\le2N-4=2$. So $(M,S)\in\{(1,2),(2,3)\}$. A connected graph embedded
in $S^2$ is determined up to homeomorphism of $S^2$ by its rotation system, up to isomorphism and global reversal (rotation principle,
[Mohar–Thomassen, *Graphs on surfaces*, §3.2]; the embeddings are tame by 3.6 and cellular since $K$ is connected). Enumeration:
* $M=1$: two loops $\ell_1,\ell_2$ at one vertex $m$; they cannot interlace in the rotation at $m$ (otherwise the two darts of
  $\ell_2$ would leave $m$ into different components of $S^2\setminus\ell_1$, while $\ell_2\setminus\{m\}$ is connected and disjoint
  from $\ell_1$), so the unique map is the figure-eight.
* $M=2$, $k\ge1$ edges $u$–$v$ and $3-k$ loops: up to $u\leftrightarrow v$, $(k,\ell_u,\ell_v)\in\{(3,0,0),(2,1,0),(1,1,1),(1,2,0)\}$;
  each gives one map except $(1,2,0)$, where the pendant edge lies in one of the three faces of the figure-eight, two of which are
  equivalent: two maps.

The six maps (vertex degrees; numbers of sides of the three faces):

| # | map | degrees | faces | isthmus? |
|---|---|---|---|---|
| 1 | figure-eight (one vertex, two loops) | 4 | 1,1,2 | no |
| 2 | theta (two vertices, three parallel edges) | 3,3 | 2,2,2 | no |
| 3 | digon $u$–$v$ with a loop at $u$ inside one digon face | 4,2 | 1,2,3 | no |
| 4 | barbell: loops at $u$ and $v$ joined by an edge | 3,3 | 1,1,4 | yes |
| 5 | figure-eight with a pendant edge in the face bounded by both loops | 5,1 | 1,1,4 | yes |
| 6 | figure-eight with a pendant edge inside one monogon | 5,1 | 1,2,3 | yes |

They are pairwise non-homeomorphic (degree and face data), and a brute-force enumeration of all rotation systems with $\le2$
vertices, $M+1$ edges and genus $0$ (`code_blind/maps_n3.py`) finds exactly these six. The other conditions of S1 exclude none of
them for $N=3$ (a degree-2 loop vertex would force $M=S=1$; "isthmus iff loop saddle" constrains the flow, not the abstract map).
Hence $\{1,2\}\subset\mathcal T_3\subset\{1,\dots,6\}$. ✔ (Maps 4–6 need a loop saddle by 3.9, map 3 a vertex of degree 2; I have not
decided whether they occur — this is not part of S4.)

**S4 verdict: VALID** ($\mathcal T_1$ and $\mathcal T_2$ determined, figure-eight and theta realised by explicit MS configurations,
the six-map list derived; the realisation principle (5.0) via structural stability of Morse–Smale fields is used for "positive
probability").

## 6. Limits, tools used, edit log

* **Not claimed / not proved here:** that a.e. configuration is MS (S2 is only nondegeneracy, and nothing in S1–S4 needs more);
  which of the maps 3–6 of (5.4) occur in $\mathcal T_3$; the degenerate-configuration bounds of (4.6)(ii) are a remark (they rely
  on the parabolic analogue of Fatou's theorem, or equivalently on the Khavinson–Neumann bound) and are not needed for S3 as
  intended.
* **Tools:** Sard's theorem; stable-manifold and Hartman–Grobman theorems for the polynomial model field $Y_a$; Liouville's
  formula and Green's formula (areas); Jordan curve theorem and Alexander duality (faces, isthmi); Poincaré–Hopf; Fatou's
  theorem on attracting basins and Riemann–Hurwitz (the bound $2N-4$); structural stability of Morse–Smale fields on surfaces
  (realisation); rotation systems (maps). Numerics only as evidence or to locate configurations; the exact facts used
  (Platonic Hessians, critical-point counts, map enumeration) come from exact sympy/Sturm computations or exhaustive enumeration
  in `code_blind/`.
* **Comparison with the constructor's written proofs:** not done (blindness rule); left to the coordinator.
* **Edits made after the 17:57 UTC incident** (none concerns the content of the displayed ledger lines): Lemma 3.5(b) now derives
  "$K\cap U$ is the local stable arc" from 3.5(a); Prop. 3.9 cites Alexander duality for $V-E+F=1+c$; remark (4.6)(ii) drops a
  theorem number in a citation and adds $B\le3N-6$; (5.2) identifies $K$ as a great circle for $N=2$; (5.3) wording; (5.4) spells
  out the non-interlacing argument.
