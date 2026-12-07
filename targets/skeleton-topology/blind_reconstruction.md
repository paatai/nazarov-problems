# Blind reconstruction — skeleton-topology (level 1)

Curated by Paata Ivanisvili

**Role.** Blind reconstructor, **level 1** (original hypotheses and claimed conclusions only).
**Not read:** `constructor_A.md`, `code_A/`, `NOTE.md` §§4–6, any audit file.
**Read:** `NOTE.md` §§1–3, `paper/gef-basins/main.tex` (cited below as [GB]), `paper/basin-tails/main.tex` (not needed in the end),
NSV = Nazarov–Sodin–Volberg, arXiv:math/0510654v3 (source kept in /tmp only).
**Comparison with the written proof:** not possible for me (reading `constructor_A.md` is forbidden); it is left to the coordinator.

## Verdicts

| Claim | Verdict (level 1) | Key idea |
|---|---|---|
| S1 | VALID | edges = closures of ascending separatrices; complement = basins ([GB] Prop. `prop:global`); connectedness from unicoherence of the sphere (each basin boundary is connected) + a clopen argument; local finiteness from the NSV "no long gradient arcs" property |
| S2(a) | VALID | [GB] `lem:sides`: the two sides of $e_s$ lie in $B(a_1(s))$, $B(a_2(s))$ |
| S2(b) | VALID (literal reading; see the reading note) | $\deg m=1\Rightarrow$ loop saddle ([GB] Remark); the bulb curve meets $K$ only at $s$, $K$ connected and unbounded $\Rightarrow$ $m$ is inside the bulb and $K\cap$bulb is an arc $\Rightarrow$ no zero inside. Converse: a bridge has $\deg\ge3$ |
| S2(c) | VALID | if $\deg m=3$ at a bridge maximum, the third separatrix has $B(a_{\rm in})$ (or $B(a_{\rm out})$) on both sides ([GB] `lem:bridge`(iii) argument), so its saddle is a loop saddle |
| S3 | VALID | robust trapping disks/boxes + continuous dependence $\Rightarrow$ basin control $B_f(a(f))\subset U_\eta(\overline{B_g(a)})$ and preservation of all incidences and rotations; faces matched via box sides + Euler count; equivalence by the rotation-system theorem; support lemma |
| S4(a) | VALID (given S3; no computer needed) | $g=z^N-1$ ($N\ge4$): patch of all zeros = wheel $W_N$ (hub of degree $N$), via explicit critical points, levels and invariant sectors; $g=ze^z$: patch of $\{0\}$ = monogon |
| S4(b) square | VALID (given S3; analytic, constants certified in `code_blind/constants.py`) | $G(z)=\theta_1(\sqrt\pi z\,|\,i)\,e^{z^2/2}$: zeros $\sqrt\pi\mathbb Z[i]$, $U_G$ periodic and $D_4$-symmetric, $U_x>0$ on a half-strip $\Rightarrow$ basins are the squares |
| S4(b) hexagonal (optional) | VALID (given S3; analytic) | $\theta_1(\kappa z\,|\,e^{i\pi/3})e^{z^2/2}$, $\kappa^2=\pi\sqrt3/2$: basins are regular hexagons |
| S4(b) triangular (optional) | VALID (given S3; computer-assisted, rigorous: `code_blind/verify_triangular.py`) | $G_{T'}/G_T$ with $T=(1+\omega)T'$: zeros on the honeycomb $T'\setminus T$; certified: no rest points in a fundamental triangle except the vertex maximum, the edge saddle and the zero |

---

## 0. Conventions and established inputs

$f(z)=\sum\xi_kz^k/\sqrt{k!}$, $U=\log|f|-|z|^2/2$, $X=-\nabla U=z-\overline{f'/f}$ (descending field), $L=f'/f$, $w=L'$.
At a critical point the Hessian of $U$ has eigenvalues $-1\pm|w|$ (max iff $|w|<1$, saddle iff $|w|>1$). Notation of [GB]:
$\delta_1(s),\delta_2(s)$ descending separatrices of a saddle $s$, terminating at zeros $a_1(s),a_2(s)$; $\sigma_1(s),\sigma_2(s)$ ascending
separatrices, starting at maxima $m_1(s),m_2(s)$; $n(s,a)$, $n'(s,m)$, $\deg(m)=\sum_sn'(s,m)$. Edge $e_s=\sigma_1(s)\cup\{s\}\cup\sigma_2(s)$,
$\overline{e_s}=e_s\cup\{m_1(s),m_2(s)\}$. The skeleton is $K=\mathcal M_f\cup\bigcup_s e_s$.

**Almost sure set.** [GB] §"Neighbours, sectors and bridges" defines $\mathcal P_0$ (full measure): zeros simple; critical points
nondegenerate, no accumulation; every gradient curve bounded; no saddle–saddle connection ([GB] Thm `thm:A1`); conclusions of NSV
Thm 1.2 (basins bounded by finitely many smooth curves, area $\pi$, cover $\mathbb C$ up to a null set); $\deg(m)<\infty$.
The proof of [GB] `prop:global` shows more: outside a null set there is $n_0$ such that for $n\ge n_0$ **no gradient curve contains an arc
joining $\partial Q(0,2^n)$ to $\partial Q(0,2^{n+1})$** (NSV Thm 1.4 + Borel–Cantelli). Let $\mathcal P_1\subset\mathcal P_0$ be the set where this
also holds (contains a Borel set of full measure). Consequence used repeatedly:

> (L) for $f\in\mathcal P_1$ and $n\ge n_0$, every gradient curve meeting $Q(0,2^n)$ lies in $Q(0,2^{n+1})$. Hence a compact set meets
> only finitely many basins (their zeros lie in $Q(0,2^{n+1})$) and finitely many edges $e_s$ (their saddles lie in $\overline{Q(0,2^{n+1})}$,
> or they end at one of the finitely many maxima in the set, each of finite degree).

**Lemmas of [GB] used** (all checked, hypotheses hold in the uses below): `lem:flow`, `lem:sink` (trap disk at a simple zero; basins
are open and homeomorphic to a disk), `lem:saddle`, `thm:SM`, `prop:global` (every descending separatrix terminates at a zero, every
ascending one starts at a maximum, every non-critical non-zero point outside all basins lies on an ascending separatrix), `lem:sides`,
`lem:S0` (infinitely many saddles), `lem:sectors`, `lem:bridge`, the Remark after `lem:maxmod` ($\deg m=1\Rightarrow$ loop saddle),
`lem:zerodisk`, `lem:maxdisk`, `lem:trap`, `lem:cauchy`, `lem:support`.

**Topological facts.**
(T1) Unicoherence of $S^2$: if $S^2=P\cup Q$ with $P,Q$ closed and connected, then $P\cap Q$ is connected. Hence for a bounded simply
connected domain $\Omega$ (so $\hat{\mathbb C}\setminus\Omega$ is connected) $\partial\Omega=\overline\Omega\cap(\hat{\mathbb C}\setminus\Omega)$ is connected.
(T2) The complement of an arc in the plane is connected.
(T3) Jordan curve theorem; Euler's formula $V-E+F=1+c$ for a finite plane multigraph with $c$ components (loops, multiple edges allowed).
(T4) *Rotation-system theorem.* Let $\Gamma,\Gamma'$ be finite plane multigraphs without isolated vertices and $\psi$ an isomorphism of
abstract multigraphs (bijection of vertices and of darts compatible with incidence and reversal) preserving the counterclockwise cyclic
order of darts at every vertex. Suppose there is a bijection $\psi_*$ from the faces of $\Gamma$ to the faces of $\Gamma'$ with
$\psi_*(\text{left face of }d)=\text{left face of }\psi(d)$ for every dart $d$, and $\psi_*(\text{unbounded})=\text{unbounded}$. Then there is an
orientation-preserving homeomorphism $h$ of $\mathbb C$ with $h(\Gamma)=\Gamma'$, inducing $\psi$ and $\psi_*$.
*Sketch.* For connected graphs this is the classical fact that a cellular embedding in $S^2$ is determined up to orientation-preserving
homeomorphism by its rotation system (Heffter–Edmonds; Mohar–Thomassen, *Graphs on Surfaces*, §3.2–3.3); every embedded finite graph
in $S^2$ is tame (Schoenflies), and the unbounded face can then be fixed by an isotopy. If $\Gamma$ is disconnected, pick a face $\Phi$
whose boundary meets two components and join them by an arc in $\Phi$ between two corners lying in $\Phi$; do the same in $\psi_*(\Phi)$
between the corresponding corners (which lie in $\psi_*(\Phi)$ by the dart–face condition). The new rotation systems correspond, the face
bijection extends, and the number of components drops; iterate, then apply the connected case. $\square$

---

## S1. Structure of $K$ — VALID

**Claim.** For $f\in\mathcal P_1$: $K$ is a locally finite, connected plane multigraph and $\mathbb C\setminus K=\bigsqcup_aB(a)$; the faces of
$K$ are exactly the basins.

*Edges.* $\sigma_1(s)\ne\sigma_2(s)$ are disjoint injective gradient curves converging to $s$ forward and to $m_i(s)$ backward
([GB] `prop:global`). So $\overline{e_s}$ is the image of a continuous injection of $[0,1]$ (if $m_1\ne m_2$) or of $S^1$ (a loop, if
$m_1=m_2$), hence an arc or a Jordan curve. Distinct edges are disjoint (uniqueness of trajectories; $s\notin e_{s'}$ for $s\ne s'$), and no
maximum lies on an edge. Every maximum has $\deg\ge1$ ([GB] `lem:sectors`), so there are no isolated vertices.

*Local finiteness, closedness.* By (L) and $\deg(m)<\infty$, a compact set meets finitely many $\overline{e_s}$ and finitely many maxima;
so $K$ is a locally finite union of closed sets, hence closed.

*Complement.* A point of $K$ is a maximum, a saddle, or lies on some $\sigma_i(s)$ (converges to $s$); none of these lies in a basin.
Conversely, a point outside $K$ is a zero (in its basin), or a non-critical point which, if in no basin, lies on an ascending separatrix
([GB] `prop:global`), i.e. in $K$; critical points are in $K$. So $\mathbb C\setminus K=\bigcup_aB(a)$, a disjoint union of connected open sets.
Each $B(a)$ is open and its complement in $\mathbb C\setminus K$ (the other basins) is open, so $B(a)$ is a component: **faces = basins**.

*Basin boundaries.* For each zero $a$: $B(a)$ is bounded and homeomorphic to a disk ([GB] `lem:sink`, NSV Thm 1.2), so by (T1)
$\partial B(a)$ is connected; it is nonempty and lies in $K$ (a boundary point is in no basin, as basins are open and disjoint). Moreover
$$\partial B(a)=\textstyle\bigcup\{\overline{e_s}: n(s,a)\ge1\}.\tag{1.1}$$
($\supseteq$: [GB] `lem:sides`(b). $\subseteq$: a point $p\in\partial B(a)$ on $\sigma_i(s)$ has $a\in\{a_1(s),a_2(s)\}$ by `lem:sides`(b); if
$p=s$, use `lem:sides`(a); if $p=m$ is a maximum, `lem:sectors`(iii) gives a sector at $m$ inside $B(a)$, bounded by an arc of some
$\sigma_i(s)$ with $n(s,a)\ge1$, by the proof of `lem:sectors`(iii).)

*Connectedness.* Suppose $K=A\sqcup B$ with $A,B$ nonempty, disjoint and closed. Each connected $\partial B(a)\subset K$ lies in $A$ or in $B$.
Put $\Omega_A=A\cup\bigcup\{B(a):\partial B(a)\subset A\}$ and $\Omega_B$ likewise; then $\mathbb C=\Omega_A\sqcup\Omega_B$, both nonempty. $\Omega_A$ is
closed: let $p_k\in\Omega_A$, $p_k\to p$. If $p$ lies in a basin $B(b)$ (open), then $p_k\in B(b)$ for large $k$, so $B(b)\subset\Omega_A$ and $p\in\Omega_A$.
If $p\in K$ and $p\in B$, take a bounded neighbourhood $N$ of $p$ disjoint from $A$; the $p_k\in N$ lie in basins with boundary in $A$, and by
(L) only finitely many basins meet $N$, so a subsequence lies in one $B(a)$ with $\partial B(a)\subset A$; then
$p\in\overline{B(a)}\setminus B(a)=\partial B(a)\subset A$, a contradiction. So $\Omega_A$, and likewise $\Omega_B$, is closed, contradicting the
connectedness of $\mathbb C$. Hence $K$ is connected. $\square$

*Remark.* $K$ is unbounded: it contains all saddles, an infinite ([GB] `lem:S0`) closed discrete set.

---

## S2. Local structure — VALID

**(a)** By [GB] `lem:sides`(b) (points of $\sigma_i$) and (a) (near $s$), the two sides of $e_s$ lie, along the whole edge, in $B(a_1(s))$
and in $B(a_2(s))$ respectively. By S1 these are the faces on the two sides. Same face on both sides $\iff a_1(s)=a_2(s)\iff s$ is a loop
saddle. $\square$

**(b)** *Reading.* "A maximum $m$ has degree 1 iff it is incident to exactly one saddle $s$ (i.e. $S_m=\{s':n'(s',m)\ge1\}=\{s\}$) and this
$s$ is a loop saddle whose bulb contains no zero." Bulb: for a loop saddle with $a_1=a_2=a_0$, $J=\delta_1\cup\delta_2\cup\{s,a_0\}$ is a Jordan
curve and the bulb is its interior $\Omega$.

($\Leftarrow$) If $S_m=\{s\}$ then $\deg m=n'(s,m)\in\{1,2\}$; $n'(s,m)=2$ would make $s$ a bridge, with $a_{\rm in}\ne a_{\rm out}$
([GB] `lem:bridge`(i)), contradicting the loop property (also $\deg\ge3$ by `lem:bridge`(ii)). So $\deg m=1$.

($\Rightarrow$) Let $\deg m=1$, $S_m=\{s\}$, $n'(s,m)=1$. By the [GB] Remark after `lem:maxmod`, $s$ is a loop saddle at some $a_0$.
* $J\cap K=\{s\}$, because $J\setminus\{s\}=\delta_1\cup\delta_2\cup\{a_0\}\subset B(a_0)$. $J$ consists of trajectories and two rest points, so
  $\Omega$ and the exterior are invariant. Near $s$ the $C^1$ arc $\sigma_1\cup\{s\}\cup\sigma_2$ crosses $J$ transversally, so $\sigma_1,\sigma_2$
  start on opposite sides of $J$; let $\sigma_m$ be the one ending at $m$.
* $K_{\rm in}=K\cap\overline\Omega$ and $K_{\rm out}=K\setminus\Omega$ are closed, $K=K_{\rm in}\cup K_{\rm out}$, $K_{\rm in}\cap K_{\rm out}=\{s\}$. Each is
  connected: if, e.g., $K_{\rm out}=P\sqcup Q$ (relatively clopen, $s\in P$), then $K=(K_{\rm in}\cup P)\sqcup Q$ contradicts S1.
* Suppose $m\notin\Omega$. In the graph $K_{\rm out}$ the points $s$ and $m$ both have degree 1 (only $\sigma_m$), so by local finiteness
  $\sigma_m\cup\{s,m\}$ is clopen in $K_{\rm out}$, hence equal to it. Then $K=K_{\rm in}\cup K_{\rm out}\subset\overline\Omega\cup\overline{\sigma_m}$ is
  bounded, contradicting the Remark in S1. So $m\in\Omega$, and by the same argument $K_{\rm in}=\sigma_m\cup\{s,m\}=:A_m$, an arc.
* If a zero $b$ lay in $\Omega$, then $B(b)$ (connected, disjoint from $K\ni s$ and from $B(a_0)\supset J\setminus\{s\}$) would lie in $\Omega$, with
  $\partial B(b)\subset K\cap\overline\Omega=A_m$. Then $B(b)$ is open and closed in $\mathbb C\setminus A_m$, which is connected (T2) and unbounded;
  so $B(b)=\mathbb C\setminus A_m$ is unbounded, contradicting NSV Thm 1.2. Hence the bulb contains no zero (and also no saddle and no other
  maximum, as $K_{\rm in}=A_m$). $\square$

*Reading note (stronger reading not claimed).* The statement "the inner maximum of **every** loop saddle with a zero-free bulb has degree 1"
is *not* proved here. What the same argument gives: if $s$ is a loop saddle with a zero-free bulb $\Omega$, then $K\cap\overline\Omega$ is a finite
tree with leaf $s$ (a cycle in it would enclose a face, i.e. a basin, inside $\Omega$, hence a zero in $\Omega$), so **some** maximum in $\Omega$
has degree 1; it is the inner maximum iff $\Omega$ contains no saddle. Clean corollary: *$K$ has a vertex of degree 1 iff $U$ has a loop
saddle whose bulb contains no zero.*

**(c)** Let $s$ be a bridge at $m$ (both $\sigma_i(s)$ start at $m$; this is exactly "K has a loop at $m$"). By [GB] `lem:bridge`(ii),
$\deg m\ge3$. If $\deg m=3$, the third ascending separatrix $\tau$ at $m$ belongs to a saddle $s'\ne s$. In the notation of the proof of
`lem:bridge`(iii), $\tau\cap V_\eta$ lies in $V_{\rm in}$ (say), the two sectors of $V_{\rm in}$ (adjacent to $\sigma_1,\tau$ and to $\sigma_2,\tau$)
both lie in $B(a_{\rm in})$. These are exactly the two sectors adjacent to $\tau$, so the points near $\tau$ (near $m$) on both sides lie in
$B(a_{\rm in})$. By `lem:sides`(b) for $s'$, $a_1(s')=a_2(s')=a_{\rm in}$: $s'$ is a loop saddle, and by (a) the edge $e_{s'}$, incident to $m$,
has the same face on both sides. ($V_{\rm out}$ is symmetric with $a_{\rm out}$.) $\square$

---

## S3. Soft realisation — VALID

Hypotheses: $g$ entire, $F=F_g$ a finite set of simple zeros of $g$ with bounded basins $B_g(a)$, all critical points of $U_g$ on
$\Gamma_g=\bigcup_{a\in F}\partial B_g(a)$ nondegenerate, no saddle connection contained in $\Gamma_g$. Put $X_g=\bigcup_{a\in F}\overline{B_g(a)}$
(compact). Basins of simple zeros of any entire $g$ are open and homeomorphic to a disk (proof of [GB] `lem:sink`, valid for any entire
function); near a multiple zero all points also flow into it, so no zero lies on any $\partial B_g(a)$.

### S3.1 The patch of $F_g$ is a finite plane multigraph with marked faces
$\partial B_g(a)$ is compact, invariant and zero-free, so trajectories in it exist for all time and (`lem:flow`(b)) converge, in both
directions, to the finitely many (nondegenerate, hence isolated) critical points on it.
1. A non-critical $p\in\partial B_g(a)$ converges forward to a critical point which is not a maximum (`lem:flow`(c)), i.e. a saddle $s$, so $p$
   lies on an ascending separatrix of $s$. Backward it converges to a maximum (a saddle would give a saddle connection on $\Gamma_g$).
2. For a saddle $s\in\partial B_g(a)$ some $\delta_j(s)$ terminates at $a$. Otherwise points of $B_g(a)$ accumulating at $s$ lie in a quadrant
   adjacent to some $\delta_j$ which does not terminate at $a$; if $\delta_j$ terminated at another zero, that quadrant would lie in its basin;
   so $\delta_j$ terminates at no zero, and by continuous dependence $\delta_j\subset\overline{B_g(a)}\setminus B_g(a)$, i.e. $\delta_j\subset\partial B_g(a)$.
   Then $\delta_j$ converges to a saddle inside $\partial B_g(a)$: a saddle connection on $\Gamma_g$. Contradiction.
3. If $\delta_j(s)$ terminates at $a$, the two quadrants adjacent to $\delta_j$ lie in $B_g(a)$ (as in [GB] `lem:sides`(a)), so
   $\sigma_1(s),\sigma_2(s)\subset\partial B_g(a)$ (invariance), and so are their end maxima.
4. A maximum $m\in\partial B_g(a)$ is an end of some $\sigma_i(s)$, $s\in\partial B_g(a)$: otherwise, with $V_\eta$ as in [GB] `lem:sectors`(i),
   $V_\eta\setminus\{m\}$ misses $\partial B_g(a)$ (points of $\partial B_g(a)$ there lie on ascending separatrices ending at $m$ by item 1), so the
   connected set $V_\eta\setminus\{m\}$ lies in $B_g(a)$, and a small circle around $m$ contradicts simple connectivity of $B_g(a)$.
5. A descending separatrix $\delta$ of a saddle $s\in\Gamma_g$ that does not terminate at a zero of $F$ is **disjoint from $X_g$**: it misses every
   $B_g(a)$, and if it met $\partial B_g(a)$ it would lie in it (invariance) and be a saddle connection on $\Gamma_g$ as in item 2.

Hence, with $S_\Gamma,M_\Gamma$ the (finite) sets of saddles and maxima on $\Gamma_g$ and $S_a=\{s:n_g(s,a)\ge1\}$,
$\partial B_g(a)=\bigcup_{s\in S_a}\overline{e_s}$, $S_\Gamma=\bigcup_aS_a$, and $\Gamma_g$ is a finite plane multigraph (vertices $M_\Gamma$, edges
$\overline{e_s}$, $s\in S_\Gamma$, no isolated vertices). Each $B_g(a)$, $a\in F$, is connected, disjoint from $\Gamma_g$ and has boundary in $\Gamma_g$,
hence is a face. So the patch of $F_g$ is $(\Gamma_g,\{B_g(a)\}_{a\in F})$.

### S3.2 Robust local pieces
Let $\|f-g\|$ denote $\sup_{|z|\le R}|f-g|$; by `lem:cauchy` it controls $f-g$ in $C^2$ on $|z|\le R-1$, hence $X_f-X_g$ in $C^1$ on compact
sets where $|g|$ is bounded below. All sets below lie in a fixed compact neighbourhood of $X_g$ inside $|z|<R-1$.
* (Z) For $a\in F$ a closed disk $D_a=\bar D(a,\delta)$ satisfying the hypotheses of [GB] `lem:zerodisk` for $g$; these are open conditions,
  so for $\|f-g\|$ small $f$ has exactly one zero $a(f)$ in $D_a$ and $D_a\subset B_f(a(f))$, every $f$-curve meeting $D_a$ terminating at $a(f)$.
* (M) For $m\in M_\Gamma$ a closed disk $D_m=\bar D(m,r_m)$ with $|w_g|<1$ on $D_m$ and $\langle\nabla U_g,z-m\rangle<0$ on $\partial D_m$ (possible as
  $m$ is a nondegenerate maximum). Robust: by [GB] `lem:maxdisk`, $U_f$ has a unique critical point $m(f)\in D_m$, a nondegenerate maximum,
  and every ascending $f$-curve meeting $D_m$ stays in $D_m$ and converges to $m(f)$.
* (S) For $s\in S_\Gamma$: by [GB] `thm:SM` the local stable/unstable manifolds of $X_g$ at $s$ are $C^1$ graphs; a $C^1$ change of
  coordinates $\Psi_s$ near $s$ ($D\Psi_s(s)=I$) maps them to the coordinate axes ($W^u$: $x$-axis, $W^s$: $y$-axis). Then
  $X_g=(x\,\alpha,\ y\,\beta)$ with $\alpha,\beta$ continuous, $\alpha>\lambda_u/2>0$, $\beta<\lambda_s/2<0$ on $[-r_0,r_0]^2$. For $0<r_1\le r_0$ let
  $Q_s=[-r_1,r_1]\times[-r_0,r_0]$ (in these coordinates), with vertical sides $L_s,R_s$. On $L_s\cup R_s$ the field points out, on the
  horizontal sides it points in, with margins $r_1\lambda_u/2$ and $r_0|\lambda_s|/2$; so the same holds for $X_f$ once $\|f-g\|$ is small
  (depending on $r_1$). Moreover (`thm:SM` (SM1)–(SM3)): $X_f$ has a unique zero $s(f)\in Q_s$, a saddle; its local stable and unstable
  manifolds are $C^1$-close to the axes. Consequently: (i) a backward $f$-orbit starting in $Q_s$ either converges to $s(f)$ (the point is on
  a descending separatrix of $s(f)$) or leaves $Q_s$ through the top or bottom side, i.e. **within distance $r_1$ of $(0,\pm r_0)$**
  (it cannot leave through $L_s\cup R_s$); (ii) a backward $f$-orbit through a point within $\rho'\ll r_1$ of $(\pm r_1,0)$ enters $Q_s$ through
  $R_s$ or $L_s$ (the $x$-component of $X_f$ is bounded away from $0$ near $R_s,L_s$).

Order of choices: $\delta,r_m$; then $r_0$ (boxes, disks pairwise disjoint and $Q_s$ disjoint from $e_{s'}$, $s'\ne s$); then, by continuous
dependence on initial data and on the field (Gronwall) along the compact pieces of the separatrices of $g$ outside the boxes, a time $T$ and
a radius $\rho$; then $r_1\le\rho/C$ ($C$ the Lipschitz constant of $\Psi_s^{-1}$); then $\rho'$, the tolerance $\nu$ for the curves, $\eta$;
finally $\|f-g\|\le\varepsilon$.

### S3.3 Basin control
**(B)** For $\|f-g\|\le\varepsilon$: $B_f(a(f))\subset U_\eta(\overline{B_g(a)})$ (the open $\eta$-neighbourhood), and every compact subset of $B_g(a)$
fixed in advance lies in $B_f(a(f))$.

*Proof.* The second statement is continuous dependence (points of a compact subset of $B_g(a)$ reach $\operatorname{int}D_a$ in bounded
time). For the first: every point of $B_f(a(f))\setminus D_a$ lies on the backward $f$-orbit of a point of $C_\delta=\partial D_a$. The descending
separatrices of $g$ terminating at $a$ cross $C_\delta$ at finitely many points $q_i$ (each once, transversally). Let $J_i$ be small open arcs
around $q_i$. For $q$ in the compact set $C_\delta\setminus\bigcup J_i$ the backward $g$-orbit stays in $B_g(a)$, and converges to a critical point
of $\partial B_g(a)$ which is not a saddle (otherwise $q$ is on a descending separatrix), i.e. to some $m\in M_\Gamma$; so it enters
$\operatorname{int}D_m$ in finite time, uniformly on this compact set, and the same holds for $f$ (continuous dependence), after which the
orbit stays in $D_m$ (M). For $q\in J_i$ ($J_i$ chosen so small that backward $g$-orbits from $J_i$ pass within $\rho'/2$ of the point where
$\delta$ leaves $Q_s$): the backward $f$-orbit enters $Q_s$ through a vertical side (S)(ii), then converges to $s(f)$ or leaves near
$(0,\pm r_0)$ (S)(i), then follows $\sigma_{1}$ or $\sigma_2$ within $\nu$ until it enters $D_{m_i(s)}$, where it stays. In every case the backward
$f$-orbit is within $\nu$ of a $g$-orbit in $\overline{B_g(a)}$, or inside a disk $D_m$ or box $Q_s$ centred on $\partial B_g(a)$. With
$\nu,r_m,r_0+r_1<\eta/3$ the claim follows. $\square$

### S3.4 Critical points and incidences
For $\eta$ small, $\overline{U_{2\eta}(X_g)}$ contains no zero of $g$ other than $F$ and no critical point other than those on $\Gamma_g$
(nondegenerate critical points are isolated, $\Gamma_g$ is compact, basins contain no critical point). Outside the disks and boxes,
$|\nabla U_g|$ is bounded below on this compact set, so for $f$ close to $g$ the critical points of $U_f$ in $U_\eta(X_g)$ are exactly the
$m(f)$, $s(f)$.
* If $\delta_j(s)$ terminates at $a\in F$, then $\delta_j(s(f))$ leaves $Q_s$ near $\delta_j(s)$ (SM3) and follows it into $D_a$: it terminates at $a(f)$.
* If $\delta_j(s)$ does not terminate at a zero of $F$, it is disjoint from $X_g$ (S3.1 item 5); at a fixed time after leaving $Q_s$ it is at
  distance $d>0$ from $X_g$. With $\eta,\nu<d/2$, $\delta_j(s(f))$ passes outside $U_\eta(X_g)\supset\bigcup_{a'}B_f(a'(f))$, so it terminates at no $a'(f)$.
* A saddle of $U_f$ with a descending separatrix terminating at $a(f)$ lies in $\overline{B_f(a(f))}\subset U_\eta(X_g)$, so it is some $s(f)$.

Hence $n_f(s(f),a(f))=n_g(s,a)$ for all $s\in S_\Gamma$, $a\in F$, and no other saddle serves the $a(f)$. Similarly $\sigma_i(s(f))$ leaves $Q_s$
within $r_1$ of the exit point of $\sigma_i(s)$, follows it within $\nu$ and enters $D_{m_i(s)}$: $m_i(s(f))=m_i(s)(f)$.

### S3.5 Equivalence of the patches (for $f\in\mathcal P_1$, $\|f-g\|\le\varepsilon$)
Put $F_f=\{a(f):a\in F\}$. By (1.1) and S3.4, $\Gamma_f:=\bigcup_{a}\partial B_f(a(f))=\bigcup_{s\in S_\Gamma}\overline{e_{s(f)}}$, with vertex set
$\{m(f):m\in M_\Gamma\}$; $m\mapsto m(f)$, $e_s\mapsto e_{s(f)}$ (darts labelled by $i=1,2$) is an isomorphism of abstract multigraphs.
Also $\Gamma_f\cap Q_s$ is the local stable manifold of $s(f)$ (a graph within $\nu<r_1$ of the $y$-axis), $\Gamma_f\cap D_m$ is a union of arcs from
$\partial D_m$ to $m(f)$, and outside the boxes and disks $\Gamma_f$ lies within $\nu$ of $\Gamma_g$; the same holds for $\Gamma_g$.
* *Rotations.* Each dart at $m$ crosses $\partial D_m$ exactly once ((M) and $s\notin D_m$), at $c_d$ for $g$ and $c_d(f)$ for $f$, with
  $|c_d(f)-c_d|<\nu$; the rotation at $m$ (resp. $m(f)$) is the cyclic order of these points on $\partial D_m$. With $\nu$ below half the minimal
  gap, the rotations agree.
* *Faces.* $L_s$ and $R_s$ miss $\Gamma_g$ and $\Gamma_f$ and lie in the left/right face of $e_s$, resp. $e_{s(f)}$ (same orientation convention).
  Add a far point $p_\infty$ (in the unbounded face of both). If two of these "markers" lie in the same face of $\Gamma_g$, join them by a
  compact path in that face; any excursion into a disk $D_m$ stays in one sector and can be replaced by an arc of $\partial D_m$ between two
  consecutive crossing points, so the path avoids $\operatorname{int}D_m$; it has positive distance $d_P$ from $\Gamma_g$. Choosing $\nu<d_P$ for
  the finitely many pairs, the path misses $\Gamma_f$: the markers lie in the same face of $\Gamma_f$. Every face of $\Gamma_g$ (and of $\Gamma_f$)
  contains a marker (it is the left or right face of some edge). So $\psi_*(\Phi)=$ face of $\Gamma_f$ containing the markers of $\Phi$ is a
  well-defined surjection; both graphs have the same $V,E,c$, so by Euler (T3) the same number of faces, and $\psi_*$ is a bijection. It
  respects dart–face incidences and the unbounded face by construction. Choosing a compact connected $K_a\subset B_g(a)$ containing $D_a$ and
  the markers in $B_g(a)$, (B) gives $K_a\subset B_f(a(f))$; as $B_f(a(f))$ is a face of $\Gamma_f$ (S1), $\psi_*(B_g(a))=B_f(a(f))$.
* By (T4) there is an orientation-preserving homeomorphism $h$ with $h(\Gamma_g)=\Gamma_f$ and $h(B_g(a))=B_f(a(f))$: the patch of $F_f$ is
  equivalent to the patch of $F_g$.

### S3.6 Probability
$\mathbb P(\|f-g\|\le\varepsilon)>0$ by [GB] `lem:support`, and $\mathcal P_1$ has full measure; on the intersection the patch of $F_g$ occurs. $\square$

---

## S4(a). High degree and monogon — VALID (given S3; purely analytic)

### Wheel: $g=z^N-1$, $N\ge4$, $F=$ all $N$ zeros
$L=Nz^{N-1}/(z^N-1)$, $w=L'=-Nz^{N-2}(z^N+N-1)/(z^N-1)^2$. Critical points: $L=\bar z$. $z=0$ is one ($w=0$: maximum, $U(0)=0$). For
$z=te^{i\theta}$, $t>0$: $e^{iN\theta}(Nt^{N-2}-t^N)=-1$, so $e^{iN\theta}=\pm1$. With $h(t)=Nt^{N-2}-t^N$ (increasing on $(0,\sqrt{N-2})$, decreasing
after, $h(0)=0$, $\max h=2(N-2)^{(N-2)/2}>1$, $h(\sqrt N)=0$):
* $\theta=(2k+1)\pi/N$, $h(t)=1$: two roots $t_1<\sqrt{N-2}<t_2$; $t_1<1$ as $h(1)=N-1>1$;
* $\theta=2k\pi/N$, $h(t)=-1$: one root $t_3>\sqrt N$, $t_3^2=N+t_3^{2-N}\in(N,N+1)$.

Types (using $Nt^{N-2}=1+t^N$ on between-rays, $=t^N-1$ on zero-rays): $|w|=|N-1-t^N|/(1+t^N)$ resp. $(t^N+N-1)/(t^N-1)$. At $t_1$:
$|w|>(N-2)/2\ge1$ (saddle $s_1$). At $t_2$: $t_2^N>(N-2)/2$ gives $|w|<1$ (maximum $m_2$). At $t_3$: $|w|>1$ (saddle $s_3$). All
nondegenerate. Levels: $t_1^{N-2}<2/N$ gives $\log(1+t_1^N)\le t_1^N<\tfrac2Nt_1^2\le t_1^2/2$, so $U(s_1)<0$; and
$U(s_3)=\log N+(N-2)\log t_3-t_3^2/2>\tfrac N2\log N-\tfrac{N+1}2\ge0.27$ ($N\ge4$; increasing in $N$). (For $N=3$ this fails:
$U(s_3)\approx-0.0365<U(s_1)\approx-0.0193$; not needed.)

Symmetries: $U(\bar z)=U(z)=U(e^{2\pi i/N}\bar z)=U(e^{2\pi i/N}z)$, so the rays $\arg z\in\frac\pi N\mathbb Z$ are invariant and the sector
$S=\{0<\arg z<\pi/N\}$ is invariant. Along the zero-ray $(1,\infty)$, $s_3$ is the only critical point and $U\to-\infty$ at both ends, so the
real direction is descending at $s_3$ and its ascending separatrix $\sigma^+$ enters $S$. $\{U\ge c\}$ is compact, so $\sigma^+$ starts at a
critical point of $\bar S$ with $U>U(s_3)>0$: not $0$, not $s_1$, so $m_2=t_2e^{i\pi/N}$. Along the between-ray, $s_1$ is a minimum of $U$
between the maxima $0$ and $m_2$, so the ascending separatrices of $s_1$ are the segments $(0,s_1)$, $(s_1,m_2)$, and one descending separatrix
$\delta^+$ enters $S$.

Let $A\subset S$ be the interior of the Jordan curve $[0,t_3]\cup\sigma^+\cup[m_2,0]$. Its boundary consists of invariant pieces, so $A$ is invariant;
$A$ contains no critical point and no zero (they all lie on the rays). $\delta^+\subset A$ and descends to a rest point of $\partial A$ with
$U<U(s_1)<0$: only the zero $1$ qualifies. Every $p\in A$ converges to a rest point of $\partial A$; not to the maxima $0,m_2$, not to $s_1,s_3$
(their ascending separatrices lie on $\partial A$ or outside $S$), so to $1$. With the mirror image $A^*$ and the segment $(0,t_3)$ (which flows
to $1$), the interior of the curved triangle $C_1=[0,m_2]\cup\sigma^+\cup\sigma^-\cup[\bar m_2,0]$ lies in $B(1)$, while $C_1$ (ascending
separatrices and critical points) misses every basin; $B(1)$ is connected, so $B(1)=\operatorname{int}C_1$. By rotation,
$B(e^{2\pi ik/N})=e^{2\pi ik/N}\operatorname{int}C_1$.

So $\Gamma_g=\bigcup_kC_k$ is the **wheel $W_N$**: hub $0$ (degree $N$: the spokes $e_{s_1^{(k)}}$), rim vertices $m_2^{(k)}$, rim edges
$e_{s_3^{(k)}}$; all $N$ bounded faces marked. S3 hypotheses: zeros simple, basins bounded, critical points on $\Gamma_g$ nondegenerate, no
saddle connection on $\Gamma_g$ (the descending separatrices of $s_1$ end at zeros, those of $s_3$ go to a zero and to $\infty$ along the
real ray). By S3 the configuration $(W_N,\text{all bounded faces})$ occurs with positive probability; for $N\le3$ use $W_4$. $\square$
(Numerical sanity check of all of this: `/tmp` script, results agree; the only rigorous constant, $\frac N2\log N-\frac{N+1}2>0$ at $N=4$,
is certified in `code_blind/constants.py`.)

### Monogon: $g=ze^z$, $F=\{0\}$
$L=1/z+1$, $w=-1/z^2$. Critical points: $1+z=|z|^2$, so $z$ is real: $s=\frac{1-\sqrt5}2$ ($|w|=2.618$, saddle), $m=\frac{1+\sqrt5}2$
($|w|=0.382$, maximum). The real axis is invariant; on $(-\infty,0)$, $U\to-\infty$ at both ends and $s$ is the only critical point, so the real
direction descends at $s$ (to $0$ and to $-\infty$) and the ascending separatrices $\sigma^\pm$ enter the half-planes. $\{U\ge c\}$ is compact
and $m$ is the only other critical point, so $\sigma^\pm$ start at $m$ (this is also [GB] Prop. `prop:B` for $g$ itself). The loop
$C=\sigma^+\cup\sigma^-\cup\{s,m\}$ is a Jordan curve around $(s,m)\ni0$; its interior is invariant, contains no critical point, and its points
converge to $0$; $C$ misses all basins. Hence $B(0)=\operatorname{int}C$, $\partial B(0)=C$: the patch of $\{0\}$ is a **monogon** (one vertex, one
loop, inner face marked). S3 hypotheses hold (one saddle, so no saddle connection). By S3 it occurs with positive probability. $\square$

---

## S4(b). Tilings — square, hexagonal, triangular: VALID (given S3)

### Common tools
*Theta facts* (DLMF §20.2, §20.5): $\theta_1(u|\tau)=2\sum_{n\ge0}(-1)^nq^{(n+1/2)^2}\sin(2n+1)u$, $q=e^{i\pi\tau}$; zeros exactly $\pi\mathbb Z+\pi\tau\mathbb Z$, all
simple; $\theta_1(u+\pi)=-\theta_1(u)$, $\theta_1(u+\pi\tau)=-q^{-1}e^{-2iu}\theta_1(u)$; and for $|\operatorname{Im}u|<\pi\operatorname{Im}\tau$
$$\frac{\theta_1'}{\theta_1}(u)=\cot u+4\sum_{n\ge1}c_n\sin 2nu,\qquad c_n=\frac{q^{2n}}{1-q^{2n}}$$
(log-derivative of the product $\theta_1=2q^{1/4}\sin u\prod(1-q^{2n})(1-2q^{2n}\cos2u+q^{4n})$ and
$\frac{r\sin\phi}{1-2r\cos\phi+r^2}=\sum_{k\ge1}r^k\sin k\phi$ for $|r|e^{|\operatorname{Im}\phi|}<1$).

*Model.* For $\kappa^2=\pi\operatorname{Im}\tau$ put $G(z)=\theta_1(\kappa z|\tau)e^{z^2/2}$. Its zeros are $\Lambda=\frac\pi\kappa(\mathbb Z+\tau\mathbb Z)$, simple, of
covolume $\pi$, and $U_G=\log|\theta_1(\kappa z)|-y^2$ is $\Lambda$-periodic (the factor $|q|^{-1}e^{2\operatorname{Im}u}$ from the quasi-period cancels
against $y^2\mapsto(y+\frac\pi\kappa\operatorname{Im}\tau)^2$ exactly because $\kappa^2=\pi\operatorname{Im}\tau$). With $u=\kappa z=a+ib$:
$U_x=\kappa\operatorname{Re}\frac{\theta_1'}{\theta_1}(u)$, $U_y=-\kappa\operatorname{Im}\frac{\theta_1'}{\theta_1}(u)-2y$, and $w=1+\kappa^2(\theta_1'/\theta_1)'(u)$.

*Symmetry lemma.* If $\tilde G$ is entire with the same (simple) zeros and $U_{\tilde G}$ is $\Lambda$-periodic, then $U_{\tilde G}-U_G=\log|\tilde G/G|$ is
harmonic, periodic, bounded, hence constant. Applying this to $G(\rho z)$ (rotation $\rho$ with $\rho\Lambda=\Lambda$) and to $\overline{G(\bar z)}$
(when $\bar\Lambda=\Lambda$), and using that the constant $c$ satisfies $kc=0$ for an element of finite order $k$: **$U_G$ is invariant under the full
symmetry group of $\Lambda$** (point group and translations). In particular all mirror lines of $\Lambda$ are invariant under the flow.

*Real part formula.* $\operatorname{Re}\cot(a+ib)=\frac{\sin2a}{\cosh2b-\cos2a}$, $\operatorname{Re}\sin2n(a+ib)=\sin2na\cosh2nb$,
$\sin 2na=\sin2a\,U_{n-1}(\cos2a)$ with $|U_{n-1}|\le n$, $U_0=1$. Hence
$$\operatorname{Re}\tfrac{\theta_1'}{\theta_1}(a+ib)=\sin2a\Big[\tfrac1{\cosh2b-\cos2a}+4\textstyle\sum_nc_nU_{n-1}(\cos2a)\cosh2nb\Big].\tag{4.1}$$

### S4(b).1 Square tiling: $\tau=i$, $q=e^{-\pi}$, $\kappa=\sqrt\pi$, $\Lambda=\sqrt\pi\,\mathbb Z[i]$
* *Key inequality.* For $0<a<\pi/2$, $|b|\le\pi/2$ ($c_n>0$): bracket in (4.1) $\ge\frac1{\cosh\pi+1}-4\sum_{n\ge2}nc_n\cosh n\pi
  \ge0.07941-0.01597>0$ (using $c_n\cosh n\pi\le e^{-n\pi}/(1-e^{-4\pi})$; certified in `code_blind/constants.py`). So
  **$U_x>0$ on $\{0<x<\sqrt\pi/2,\ |y|\le\sqrt\pi/2\}$**, and by the rotation $z\mapsto iz$, $U_y(x,y)=U_x(y,-x)>0$ on $\{0<y<\sqrt\pi/2,\ |x|\le\sqrt\pi/2\}$.
* *Basins.* $Q_+=(0,\sqrt\pi/2)^2$ is bounded by mirror segments, hence invariant; in it $x$ and $y$ strictly decrease along descending curves.
  The rest points in $\overline{Q_+}$ are $0$ (zero), $e_1=\sqrt\pi/2$, $e_2=ie_1$, $c=(1+i)\sqrt\pi/2$ (critical by symmetry; no other critical
  points on $\partial Q_+$ by the inequalities). A descending curve from $Q_+$ has $x,y<\sqrt\pi/2$ decreasing, so it cannot converge to
  $e_1,e_2,c$; it terminates at $0$ (`lem:flow`(b), `lem:sink`). The open axis segments also flow to $0$. By $D_4$ symmetry
  $S_0=(-\sqrt\pi/2,\sqrt\pi/2)^2\subset B(0)$; the sides of $S_0$ flow to the midpoints (they are ascending separatrices), so $\partial S_0$ misses
  all basins and $B(0)=S_0$, $B(\omega)=\omega+S_0$.
* *Types.* $c$ is fixed by the rotation $z\mapsto iz+\sqrt\pi$, so $\operatorname{Hess}U(c)$ is scalar: $w(c)=0$, maximum. At $e_1$ ($u=\pi/2$):
  $w=1-\pi-8\pi\sum(-1)^{n+1}nc_n\le1-\pi<-1$ ($nc_n$ decreasing), saddle.
* So $K_G$ is the square grid, and for a finite set of tiles $T_\omega=\omega+S_0$, $\omega\in F$, the patch of $F$ is $(\bigcup\partial T_\omega,\{T_\omega\})$.
  S3 hypotheses: simple zeros, bounded basins, nondegenerate critical points, no saddle connection on $\Gamma$ (descending separatrices of the
  midpoints end at the two adjacent zeros). By S3 **every finite set of square tiles occurs with positive probability**. $\square$

### S4(b).2 Hexagonal tiling (optional): $\tau=e^{i\pi/3}$, $\kappa^2=\pi\sqrt3/2$
$q=ie^{-\pi\sqrt3/2}$, $q^2=-p$, $p=e^{-\pi\sqrt3}\approx0.00433$; $c_n=(-p)^n/(1-(-p)^n)$ real, $d_n:=(-1)^nc_n=p^n/(1-(-p)^n)>0$.
$\Lambda=\ell(\mathbb Z+\tau\mathbb Z)$, $\ell=\pi/\kappa$. Let $e=\ell/2$ (edge midpoint), $h=\ell/2+i\ell/(2\sqrt3)$ (deep hole) and $\Delta$ the open
triangle $(0,e,h)$; its sides lie on three mirror lines (real axis, $x=\ell/2$, the line at angle $\pi/6$), so $\Delta$ is invariant.
* For $0<a<\pi/2$, $|b|\le b_0=\pi/(2\sqrt3)$ (i.e. $0<x<\ell/2$, $|y|\le\ell/(2\sqrt3)$), the bracket in (4.1) is
  $\ge\frac1{\cosh2b_0+1}-4p\cosh2b_0-\frac{4}{1-p^2}\sum_{n\ge2}np^n\cosh2nb_0\ge0.1865-0.0059>0$ (`constants.py`): **$U_x>0$ there**, in
  particular on $\Delta\cup(0,e)\cup(0,h)$.
* On $x=\ell/2$: $U_y=\kappa\varphi(b)$, $\varphi(b)=\tanh b-4\sum d_n\sinh2nb-2b/\kappa^2$; $\varphi''=-2\operatorname{sech}^2b\tanh b-16\sum n^2d_n\sinh2nb<0$
  for $b>0$, $\varphi(0)=0=\varphi(b_0)$ ($h$ is critical: fixed by a rotation of order 3 and on a mirror line). So $\varphi>0$ on $(0,b_0)$:
  **$U_y>0$ on the open segment $(e,h)$**.
* Hence the only rest points in $\overline\Delta$ are $0,e,h$; points of $\Delta,(0,e),(0,h)$ descend to $0$ (not to the maximum $h$, and not to
  $e$, whose ascending separatrices lie on $x=\ell/2$), points of $(e,h)$ to $e$. By $D_6$ symmetry $B(0)$ is the open regular hexagon with
  vertices the six deep holes around $0$. Types: $w(h)=0$ (order-3 rotation), maximum; $w(e)=1-\kappa^2(1-8\sum nd_n)\approx-1.626$, and
  $\kappa^2(1-8\sum nd_n)>2$ with $\sum nd_n\le p/(1-p)^3$ (`constants.py`), saddle.
* $K$ is the honeycomb; the S3 hypotheses hold as in the square case; **every finite set of hexagonal tiles occurs with positive
  probability**. $\square$

### S4(b).3 Triangular tiling (optional) — VALID (given S3; computer-assisted, rigorous)
*Model.* $T'=\ell'(\mathbb Z+\omega\mathbb Z)$, $\omega=e^{i\pi/3}$, covolume $2\pi/3$ ($\ell'^2=4\pi/(3\sqrt3)$); $T=(1+\omega)T'$ (index 3, covolume $2\pi$,
again a hexagonal lattice, rotated by $\pi/6$). For a lattice $\Lambda=\ell(\mathbb Z+\omega\mathbb Z)$ of covolume $A$ (rotated by $\rho$ if needed),
$G_\Lambda(z)=\theta_1(\frac\pi\ell\rho^{-1}z|\omega)e^{\frac\pi{2A}\rho^{-2}z^2}$ has simple zeros exactly at $\Lambda$ and
$\log|G_\Lambda|-\frac\pi{2A}|z|^2$ is $\Lambda$-periodic (same computation as above). Put $G=G_{T'}/G_T$: entire, simple zeros exactly at the
honeycomb $T'\setminus T$ (density $1/\pi$), and $U_G=U_{T'}-U_T$ is $T$-periodic (the Gaussian weights $\frac34-\frac14=\frac12$ match).
By the symmetry lemma (zero set invariant under $D_6$ about $0\in T$ and under $T$), $U_G$ is invariant under the symmetry group of the
triangular tiling with vertex set $T$.

*Fundamental triangle.* $D$ = open triangle with vertices $0$ (a vertex of the tiling), $M=(1+\omega)\ell'/2$ (edge midpoint),
$c=\omega\ell'$ (centre of the tile with vertices $0,(1+\omega)\ell',(\omega+\omega^2)\ell'$). Its sides lie on mirror lines (angles $\pi/6$ and $\pi/3$
through $0$; the perpendicular bisector of $[0,(1+\omega)\ell']$), so $D$ is invariant.

*Certified facts* (`code_blind/verify_triangular.py`, Arb ball arithmetic for $\theta_1,\theta_1',\theta_1''$, about 3 s on one core):
(V2) $|w|<1$ on $|z|=0.35$, hence on the disk (maximum principle; $w$ is analytic there): $U$ strictly concave, $0$ its only critical point
there, a nondegenerate maximum. (V3) $\operatorname{Re}(we^{i\pi/3})>1$ on $|z-M|=0.16$, hence on the disk (minimum principle): with $s$ along
the edge direction $e^{i\pi/6}$, $U_{ss}=\operatorname{Re}(we^{i\pi/3})-1>0>U_{tt}$, so $\nabla U$ is injective on the disk; $M$ is its only critical
point, a saddle ($|w|>1$) at which $U$ restricted to the edge has a minimum. (V4) $\sup_{|z-c|=0.12}|L-\frac1{z-c}|\le3.26$, so
$|L(z)|\ge1/0.12-3.26>|c|+0.12\ge|z|$ on the punctured disk: no critical point there. (V1) $\nabla U\ne0$ on 10457 boxes covering $\overline D$
minus the three disks. (The formulas for $L$ and $w$ in the script were cross-checked against finite differences of $U$.)

*Conclusion.* The rest points in $\overline D$ are exactly $0$ (maximum), $M$ (saddle) and the zero $c$. The invariant segment $(0,M)$ flows
from $0$ to $M$ (ascending separatrix of $M$, along the edge); $(M,c)$ and $(0,c)$ flow to $c$; points of $D$ descend to a rest point of
$\partial D$, not $0$ and not $M$ (whose ascending separatrices lie on the edge line), hence to $c$. The six images of $\overline D$ under the
stabiliser of $c$ ($D_3$; e.g. $z\mapsto\omega^2z+(1+\omega)\ell'$ is the rotation about $c$) tile the equilateral tile of side $\sqrt3\ell'$ (area $\pi$),
which is therefore $B(c)$. So $K_G$ is the triangular grid with vertices $T$; vertices are nondegenerate maxima, edge midpoints saddles,
and the descending separatrices of the midpoints end at the two adjacent zeros. By S3 **every finite set of triangular tiles occurs with
positive probability**. $\square$

---

## Code (`code_blind/`, single core, files < 10 kB)
* `constants.py` — certifies (Arb) every numerical constant used in S4(a) and S4(b).1–2. Output: ALL CHECKS PASSED.
* `verify_triangular.py` — the computer-assisted step of S4(b).3. Output: ALL CHECKS PASSED.
Numerical (non-rigorous) sanity checks of the wheel, square, hexagonal and triangular pictures were run from `/tmp` and agree.

## Points the coordinator may want to compare with the written proof
1. S1 needs, besides $\mathcal P_0$, the "no long gradient arcs" property from the proof of [GB] `prop:global` (for local finiteness and for
   "only finitely many basins meet a compact set"); $\mathcal P_0$ as defined in [GB] only records boundedness of gradient curves.
2. S2(b) is true in the literal reading; the stronger reading (the inner maximum of every loop saddle with a zero-free bulb has degree 1)
   is equivalent to "zero-free bulbs contain no saddle" and is not established.
3. S3 uses a rotation-system theorem (T4) for possibly disconnected plane multigraphs, with the face–dart incidence data and the
   unbounded face; the face bijection comes from the Euler count after a one-sided path argument.
4. S4(a) with $z^N-1$ needs $N\ge4$ (for $N=3$ the level comparison fails; the structure still holds numerically).
