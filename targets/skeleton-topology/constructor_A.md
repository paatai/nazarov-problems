# constructor_A — skeleton-topology (P037-Q6 / N068)

Mechanism assigned (self): explicit robust configurations + support lemma; reduction of the key test case (isthmus = loop
saddle) to a deterministic problem. Status: STOPPED at 02:41 UTC (final save of this session; honest state as recorded below). Nothing here is audited.

References to `paper/gef-basins/main.tex` are by label: `prop:global`, `lem:sink`, `lem:sides`, `lem:S0`, `lem:NS`,
`lem:sectors`, `lem:bridge`, `lem:trap`, `lem:zerodisk`, `lem:support`, `thm:B`, `lem:maxmod` (section "Open problems"),
section "Numerical evidence". $\mathcal P_0$ is the full-measure class of section "Neighbours, sectors and bridges"
(conditions of `prop:global`, bounded basins, finite degrees).

## 0. Plan / outcome summary
1. Structure of $K$ (C1): §1 [proved, assembling cited results]. Isthmuses = loop saddles. A bridge vertex has degree
   $\ge4$ or carries an isthmus (§1.3 Corollary) [proved].
2. Soft realisation principle (C3): §4 [proved modulo routine continuous-dependence details].
3. Loop saddles (C4): reduced to a deterministic Neumann problem (§3.3, §3.5) [proved modulo routine points: the extension
   near $a_0$, the trapping-disc estimate, a Melnikov sign; plus the corner gap of §3.5];
   partial obstruction (§3.4) [proved]. Numerics (§2, §1.3) [numerical]: none found anywhere.
   - Zero-free margin: $U_{nn}\le-1.3$ at the global boundary maximum.
   - Margin with interior sinks: $-0.49$.
   - Bridge vertices: degree $\ge9$ in 441 bridges.
   UNDECIDED.
4. General realisability (C5): conjecture + realised families only (§4.2, §5). All finite patches of the three regular
   tilings are realised [proved, computer-assisted, unaudited]. Vertices of degree $\ge N$ and monogons are realised
   [proved modulo routine continuity].
5. A second candidate restriction, (R2) "cut vertices of $K$ only at loops", comes from gef-basins' open question on
   $\deg-M$ (§5 Caveat). It would contradict Conjecture A, for example on a "theta" blob. Open.

## 1. Structure of the skeleton and the patch formulation

### 1.1 Lemma C1 [proved, assembling cited results]
For $f\in\mathcal P_0$ (a.s.):
(a) $\mathbb C\setminus K=\bigsqcup_{a\in\mathcal Z_f}B(a)$, and each $B(a)$ is a bounded simply connected domain. So the
faces of $K$ are exactly the basins.
(b) The two sides of the edge $e_s$ lie in $B(a_1(s))$ and $B(a_2(s))$ (`lem:sides`(b)).
(c) $K$ is connected, and locally finite (every compact set meets finitely many edges); $1\le\deg(m)<\infty$ for every
vertex (`lem:sectors`(ii)).

*Proof.* (a) Zeros lie in their basins. A point outside every basin is therefore a critical point (a saddle or a maximum:
$U$ is superharmonic off $\mathcal Z_f$, so it has no local minima) or lies on an ascending separatrix (`prop:global`, last
sentence); in both cases it lies in $K$. Conversely, points of $K$ do not flow to zeros. Basins are open, connected and
pairwise disjoint, so they are the components of $\mathbb C\setminus K$. They are bounded by (N2), and
$B(a)=\bigcup_{t\ge0}\phi_{-t}(\overline{D}(a,\delta))$ is an increasing union of closed topological disks (`lem:sink`),
so it is simply connected.
(c) Connectedness: the boundary of a bounded simply connected domain is connected, so each $\partial B(a)$ lies in one
component of $K$. Two basins sharing an edge have boundaries in the same component. Join two points of $K$ by a path
that meets $K$ finitely often and transversally; all face boundaries it meets lie in one component. Local finiteness: let
$E_n$ be the event of the proof of `prop:global`(a) (a gradient arc joining $\partial Q(0,2^n)$ to $\partial Q(0,2^{n+1})$);
a.s. it fails for $n\ge n_0$. If $B(a)$ met $Q(0,2^n)$ and left $Q(0,2^{n+2})$, the gradient curve to $a$ from a point
of $Q(0,2^n)$ or from a point outside $Q(0,2^{n+2})$ would realise $E_n$ or $E_{n+1}$. So the basins meeting
$Q(0,2^n)$ lie in $Q(0,2^{n+2})$; they are disjoint with area $\pi$, hence finitely many, and each closure contains
finitely many saddles (`lem:NS`). $\square$

### 1.2 Configurations and trivial constraints
A *configuration* is $(\Gamma,\Phi)$: $\Gamma$ a finite plane multigraph (loops and multiple edges allowed) and $\Phi$ a set
of bounded faces, up to orientation-preserving homeomorphisms of $\mathbb C$. The *patch* of a finite set $F$ of zeros is
$(\bigcup_{a\in F}\partial B(a),\{B(a)\}_{a\in F})$. By Lemma C1 every patch satisfies:
(T1) $\Gamma=\bigcup_{\Phi}\partial F$;
(T2) every marked face is an open disk, i.e. its boundary is connected.
These are the *admissible* configurations. Remarks [proved]:
- The degree bound of `lem:bridge`(ii) ($\deg\ge3$ at the vertex of a loop of $K$) is a consequence of (T1)–(T2) for patch
  vertices all of whose sectors are marked. If $\deg=2$, the face outside the loop has the loop alone as the part of its
  boundary through $m$, and is then unbounded or not a disk.
- An edge of $\Gamma$ with the same face on both sides has that face marked by (T1), so both sides lie in one basin, i.e. it
  is a loop saddle. Conversely (by C1(b)), **loop saddles = isthmuses (cut-edges) of $K$**. Proof of "loop
  saddle $\Rightarrow$ isthmus": a closed curve crossing $e_s$ once and otherwise inside $B(a)$ meets any cycle through
  $e_s$ an odd number of times, which is impossible. In $G$ (dual: zeros, saddles) these are the loop edges.

### 1.3 Lemma (isthmus structure) [proved]
Let $s$ be a loop saddle at $a$, $J=\delta_1\cup\delta_2\cup\{s,a\}$ (Jordan curve), $D$ its bounded complementary
component (the *bulb*). Then:
(i) $D$ and the exterior are invariant. Exactly one of $\sigma_1,\sigma_2$ lies in $D$, say $\sigma_1$. $K-e_s$ has
exactly two components: $K_{in}\subset D$ (finite, containing the start $m_1$ of $\sigma_1$) and $K_{out}$ (infinite,
outside $D$).
(ii) $K_{in}$ is a tree iff $D$ contains no zero. In that case $K_{in}$ has a leaf $m\ne m_1$, or $K_{in}=\{m_1\}$; in
both cases there is a vertex of $K$ of degree 1 in $D$.
(iii) Conversely, if $\deg(m)=1$ with edge $e_s$, then $s$ is a loop saddle, $m\in D$, and $D$ is zero-free with
$K\cap D=\{m\}\cup\sigma_1$.
**Hence: degree-1 vertices exist $\iff$ loop saddles with zero-free bulb exist.**
*Proof.* (i) $J$ consists of trajectories and critical points. $K-e_s$ does not meet $J$, since ascending separatrices of
other saddles do not meet $\delta_i$ and $a\notin K$. So each component of $K-e_s$ lies on one side of $J$. A component in
$D$ is finite ($D$ is bounded, and $\overline D$ has finitely many critical points). $K$ is infinite and connected (`lem:S0`,
C1), so the component of $m_2$ (start of $\sigma_2$, outside) is infinite, and $K_{in}\ni m_1$ is the other one.
(ii) The faces of $K$ inside $D$ are the basins of the zeros in $D$, plus $B(a)\cap D$, which touches $J$. A cycle of
$K_{in}$ bounds a region in $D$ containing a face, i.e. a zero. Conversely a zero $b\in D$ gives a bounded face $B(b)$ whose
boundary lies in $K_{in}$, and a forest has no bounded face. A finite tree with $\ge2$ vertices has $\ge2$ leaves, and
leaves other than $m_1$ have no edges outside $K_{in}$. If $K_{in}=\{m_1\}$, then $\deg_K(m_1)=1$.
(iii) The unique sector at $m$ lies in one basin, which is on both sides of $e_s$ near $m$, so $s$ is a loop saddle
(`lem:maxmod` Remark). $K-e_s$ has the component $\{m\}$, which is finite, so it is $K_{in}$ by (i). If $D$ contained a
zero, (ii) would give a cycle in $K_{in}$. $\square$
So "isthmus" splits into: (Q-a) zero-free bulbs (equivalently, degree-1 vertices), and (Q-b) bulbs containing zeros with
$K_{in}$ not a tree.

**Corollary (bridges) [proved].** An edge-end $e$ at a vertex $m$ belongs to an isthmus iff the two sectors of $m$
adjacent to $e$ lie in the same basin (`lem:sides`(b)). Let $m$ be the vertex of a bridge $s'$ (a loop of $K$), with
ends $e_1,e_2$, and let $C$ be the Jordan curve $e_{s'}\cup\{m\}$. The other edge-ends at $m$ form two cyclic blocks,
one inside $C$ and one outside. The sectors adjacent to $e_1,e_2$ on the outer side of $C$ lie in $B(a_{\rm out})$,
and those on the inner side in $B(a_{\rm in})$ (`lem:sides`(b)). Hence, if a block has exactly one edge-end, that edge
is an isthmus (a loop saddle at $a_{\rm out}$, resp. $a_{\rm in}$). The outer block is nonempty a.s. (`lem:bridge`(ii)).
So **a.s., every bridge vertex has degree $\ge4$, or carries an isthmus.** In particular Conjecture A (§5) implies
$\deg\ge4$ at every bridge vertex, sharpening the bound $\deg\ge3$ of `lem:bridge`(ii). Conversely, a robust bridge at
a degree-3 vertex would give $\mathbb P(\text{isthmus})>0$ by §4.1: this is a constructive route to (Q-b). Then
$K_{in}=\{m\}\cup e_{s'}$, a "lollipop", which is the minimal (Q-b) configuration.
[numerical] `code_A/bridge_degrees.py` uses the gef-basins Monte Carlo pipeline (read-only import), on 300 fresh samples
(seeds 500000–500299, window $|z|<8$; `bridge_degrees.txt`).
- There are 6437 maxima, 264 of them of degree 3, and 441 bridge vertices.
- **Every bridge vertex has degree between 9 and 25 (median 14); none has degree $<9$.** About 18 of degree 3 would be
  expected if bridge vertices had the overall degree distribution.
- There are 0 loop saddles.

So the lollipop is far from occurring. Bridges sit at high-degree maxima, a margin not explained by anything proved here.

## 2. Numerical exploration (evidence only) — log
- `code_A/lattice_model.py`: $U_\sigma(z)=\log|\theta_1(\sqrt\pi z,e^{-\pi})|-y^2$ is exactly $\sqrt\pi(\mathbb Z+i\mathbb Z)$-periodic
  (checked to $4\cdot10^{-16}$; gradient checked against finite differences); local modifications
  $g=\sigma(z-c)\prod(z-b_j)/(z-a_j)$.
- `scan_A.py`: one interstitial zero on a ridge line destroys all real critical points nearby (its pull dominates). No loop.
- `scan_B.py` (seeds 1,2; 6000 random conjugation-symmetric configurations: two conjugate lattice pairs removed, two real
  zeros and one conjugate pair added): **0 loop saddles** (`scanB_1.txt`, `scanB_2.txt`).
- `poly_model.py` reproduces the gef-basins double edge of $g_D$ (saddles $\pm0.26777i$, max $0$, $U(0)-U(s)=4.4\cdot10^{-4}$).
- `scan_C.py` (seeds 11,12; 8000 random polynomials $\prod_{j\le n}(z-a_j)$, $2\le n\le6$, zeros uniform in a disc of
  radius $0.8$–$2.5$; both descending separatrices of every saddle traced): **0 loop saddles** (`scanC_11.txt`,
  `scanC_12.txt`).
- `spur.py`: $g=z\,e^{p(z)}$, $p$ real cubic forcing a real max / vertical-descent saddle / max triple on $(0,\infty)$:
  the upper separatrix always escapes to $\infty$ (6/6 designs). `crater_spur.py`: same with a ring of $N\in\{6,8,12\}$
  zeros of radius $\rho\in\{1.6,2.2\}$ around $0$ (blocks escape): the upper separatrix ends at a NON-real ring zero or
  escapes (24/24).
- `realgef_scan.py` (real GEF, $\xi_k$ iid real $N(0,1)$, 110 terms; real critical points on $[-4,4]$; upper descending
  separatrix of every real saddle with $w>1$ traced by vectorised RK4, step $0.004$): 2000 samples, 8765 real critical
  points (2924 maxima, 4032 horizontal-descent saddles, 1809 vertical-descent saddles); **all 1809 upper separatrices end
  at a non-real zero, none at a real zero, none escape** (`rgef_2.txt`). By §3.2 a single real-zero endpoint would have been
  a loop saddle.
- `neumann.py`, `neumann_search.py`, `neumann_opt.py` (§3.3): over univalent polynomial maps $\Phi$ of degree $\le10$
  (3000 random shapes, greedy refinement, 8 Nelder–Mead runs of 1500 evaluations) the smallest value of $U_{\tau\tau}$ at
  a boundary maximum is $\approx-0.68$ (`nopt_uni.txt`: $-0.6628$); a zero-free loop needs $<-2$; the disc gives exactly
  $-1/2$ (validation).
- `neumann_interior.py`: Neumann potential reconstructed inside $\mathbb D$ (Fourier series; boundary match $\sim10^{-5}$), 407
  random univalent shapes (degrees 6 and 12): **no interior local maximum; interior max $<$ boundary max in every case**
  (`nint_6.txt`, `nint_12.txt`). Supports the missing lemma of §3.6.
- `neumann_bie.py`: single-layer Nyström solver for arbitrary smooth Jordan curves (Fourier curves; smoothed polygons
  "mushroom", "heart", "C", "comb", "dent", "L"). Validated: exact on the disc ($10^{-15}$); agrees with `neumann.py` up to
  a constant ($10^{-8}$). Results:
  - 96 (designed shape, outlet) pairs (16 outlets each) and 616 random pairs: **no interior local maximum**
    (`nbie_designed.txt`, `nbie_random.txt`). The 58 "flags" in the random file have 0 interior maxima: the grid max sits
    at the edge of the masked boundary layer.
  - `nbie_inward0.py`, 488 zero-free cases, sign of $U_{nn}$ at the boundary maximum: 1 flag (`nbie_inward0.txt`). Resolved
    by `check_rnd20*.py` at $N=4096$: the flagged point is not a boundary maximum but a point of an inward bump
    ($\kappa\approx-9$) where $b''<-2$. At both true boundary maxima $U$ decreases inward, and there is no interior
    maximum. Not a counterexample.
  - `neumann_bie_sink.py` (Q-b: 1 or 2 interior sinks, $|D|=\pi/2+k\pi$, 448 cases): **the boundary maximum is never
    saddle-type**; max inward increment $-2.2\cdot10^{-3}$ (`nbie_sink.txt`).
  Caveat: grid tests cannot see hot spots within $\sim0.03$ of the boundary. The $U_{\tau\tau}$ optimisation of
  `neumann_opt.py` is the sharp test there.
- `bie_opt.py`: Nelder–Mead over 16-parameter Fourier curves ($N=384$). The objective is $U_{nn}$ at the global boundary
  maximum, from a three-depth fit along the inward normal; a positive value would force an interior maximum.
  - The first runs returned $U_{nn}$ up to $82$. These were artefacts: fit points across necks of width $0.05$
    (`bopt_6*_unguarded.txt`), and, after a neck guard, curvature up to $140$, under-resolved at $N=384$
    (`bopt_6*_neckguard.txt`).
  - Re-checked at $N=1024$ and $2048$ by `check_bopt.py` (`check_bopt_guarded.txt`), the same shapes give $-1.35$ to
    $-1.60$, and the interior grid maximum stays below the boundary-layer maximum.
  - With an added resolution guard ($\max|\kappa|\,h\le0.15$), 7 starts: the best value at $N=384$ is $-1.24$
    (`bopt_61.txt`, `bopt_62.txt`). Re-checked at $N=2048$, the two best shapes give $-1.30$ and $-1.32$
    (`check_bopt_kguard.txt`), i.e. $U_{\tau\tau}\approx-0.70$. This is the same margin as `neumann_opt.py`. Over two quite
    different shape classes, the largest $U_{nn}$ found at the global boundary maximum is $\approx-1.3$, against the
    threshold $0$.
  - Lesson for audit: the optimiser finds discretisation artefacts quickly, so any positive value must be re-checked at
    higher $N$.
- `bie_opt_sink.py` (Q-b: $k=1,2$ interior sinks at distance $\ge0.3$ from $\partial D$, $|D|=\pi/2+k\pi$, same guards).
  - Random sampling, 300 cases for each $k$: the maximum of $U_{nn}$ at the global boundary maximum is $-0.99$ ($k=1$) and
    $-0.93$ ($k=2$), with median $-1.43$ (`bsink_sample_k*.txt`).
  - Nelder–Mead, 8 starts: best $-0.515$ ($k=1$). Re-checked by `check_sink.py` (`check_sink.txt`): $-0.494$ at
    $N=1024$, at the same point. That shape has two nearly equal $b$-maxima; at $N=2048$ the global one switches to the
    other, where $U_{nn}=-0.75$. The interior grid maximum stays below the boundary-layer maximum.
  - So the margin is thinner than in the zero-free case ($-0.49$ against $-1.3$), but still max-type. This is a narrow
    test for (Q-b): loops around zeros can also arise from interior saddles of potentials with sinks, which only the
    sampling of §2 and of gef-basins covers.
- `cut_vertices.py` (test of (R2), §5 Caveat; gef-basins pipeline, read-only import; window $|z|<8$).
  - 600 fresh samples (seeds 700000–700599): 12,796 maxima tested, 1,008 bridges at them.
  - $\deg(m)-M(m)\ne\#\{\text{bridges at }m\}$ at **0** maxima (`cut_vertices.txt`).
  - Together with gef-basins: 0 exceptions in 25,734 maxima (95% bound about $1.2\cdot10^{-4}$ per maximum).
  - `deg3_faces.py`, same seeds: of 509 degree-3 maxima, 478 have no bigon face, 31 have one, and 0 have two or three
    (`deg3_faces.txt`). This is although 38.3% of all basins are bigons. Two bigon faces at a degree-3 maximum make a
    theta (§5 Caveat).
  - So bigons avoid degree-3 maxima: about 2% per face. With independent faces at that rate, about 0.6 thetas would be
    expected in this sample (about 1.3 with the gef-basins sample), so this sample alone is not significant. An
    earlier benchmark in this file ("about 25 expected", based on moats around $\ge2$ basins) was wrong and is
    withdrawn.
  - Theta search, 3000 further seeds (701000–703999, `deg3_search.txt`): 2509 degree-3 maxima; 2333 with no bigon
    face, 176 with one, **0 with two or more**. In 182 of them two edges share their far end; 6 of these faces are
    not bigons.
  - Pooled over 3018 fresh degree-3 maxima: 207 have one bigon face, so $p\approx0.023$ per face. Independent faces
    would give about $3Np^2\approx4.7$ thetas; 0 are seen (Poisson probability about $0.01$; about $0.004$ with the
    gef-basins maxima). Thetas are therefore **suppressed relative to independence**. Whether they are impossible
    or only rare is not decided: a geometric anticorrelation would also explain it.
- CPU: from 01:28 every run was pinned to one BLAS thread per process (at most two processes). Earlier numpy runs did not
  pin threads and may have exceeded the two-core budget for short periods.

## 3. Results on loop saddles (C4)

### 3.1 Local bending at a fold [proved, elementary]
Let $p$ be a fold point: $\nabla U(p)=0$, Hess$\,U(p)=\mathrm{diag}(0,-2)$ in coordinates $(x,y)$ centred at $p$, and
$U_{xxx}(p)=\alpha\neq0$. Since $U+\tfrac12|z|^2$ is harmonic, its cubic Taylor part is $\mathrm{Re}(cz^3)$, so
$U=U(p)+\tfrac{\alpha}{6}x^3-\tfrac{\alpha}{2}xy^2-\mathrm{Im}(c)(3x^2y-y^3)-y^2+O(|z|^4)$, whence
$U_x(0,y)=-\tfrac{\alpha}{2}y^2+O(y^3)$. The strong-unstable trajectories $W^{uu}_\pm(p)$ leave along $\pm y$ and satisfy
$x\approx\tfrac{\alpha}{8}y^2$: **both bend towards the uphill side of the centre manifold** (the side the flow comes
from). In the real spur $a_0<M<V<M'$ the upper separatrix of $V$ starts by bending towards $M'$, away from $a_0$.
Consistent with every failed design in §2; not an obstruction. If both $W^{uu}_\pm(p)$ end at one zero, unfolding the fold
gives a loop saddle (open condition).

### 3.2 Real-symmetry criterion [proved, elementary]
If $g$ is real on $\mathbb R$, $V\in\mathbb R$ is a saddle with $w(V)>1$ (descending directions $\pm i$), then
$\delta_2=\overline{\delta_1}$, so $V$ is a loop saddle iff $\delta_1$ ends at a real zero; this is open under complex
perturbations. Along $\mathbb R$ critical points alternate Z / M ($|w|<1$) / H ($w<-1$) / V ($w>1$); generically a V is
flanked by two M's and an H by two Z's. Minimal real loop pattern: Z M V M' with $\delta_1(V)\to$ Z.

### 3.3 Neumann reformulation of zero-free loops [proved modulo the routine points flagged]
Let $s$ be a loop saddle at $a_0$ with zero-free bulb $D$. Then:
(i) $\partial_nU=0$ on $\partial D\setminus\{s,a_0\}$, so $U|_D$ solves $\Delta U=-2$ in $D$, $\partial_nU=0$ on
$\partial D\setminus\{a_0\}$, $U-\log|z-a_0|$ bounded near $a_0$. Solvable iff $|D|=\theta/2$ ($\theta$ = angle of $D$ at
$a_0$); unique up to constants. **The structure inside $D$ depends only on the shape of $D$.**
(ii) $b=U|_{\partial D}$ is strictly monotone on each arc from $s$ to $a_0$, with unique maximum $s$; $U_{\tau n}(s)=0$ and
$U_{\tau\tau}+U_{nn}=-2$, so $s$ is a saddle iff $U_{\tau\tau}(s)<-2$, otherwise a local maximum of $U$.
(iii) Converse: let $D$ be a Jordan domain with real-analytic boundary, smooth at $a_0$ ($\theta=\pi$), $|D|=\pi/2$, and
suppose $U_D$ has unimodal boundary values with maximum $s$, $U_{\tau\tau}(s)<-2$. Then $h=U_D+\tfrac12|z|^2-\log|z-a_0|$
extends harmonically to a simply connected neighbourhood of $\overline D$. Both traces of $h$ are real-analytic along
$\partial D$, including at $a_0$, where $\partial_n\log|z-a_0|\to\kappa(a_0)/2$ analytically. So the Cauchy problem
extends $h$ across $\partial D$.
Runge gives polynomials $p_n$ with $\mathrm{Re}\,p_n\to h$ in $C^2$ near $\overline D$. For large $n$, $g_n=(z-a_0)e^{p_n}$
has a loop saddle: $s$ persists, its separatrices stay $C^0$-close to $\partial D$ until a trapping disc of $a_0$
(`lem:zerodisk`). By openness (§4.1) and `lem:support`, $\mathbb P(\text{loop saddle})>0$. [Routine points: the extension
near $a_0$; the trapping-disc estimate.]
(iv) Formula: $D=\Phi(\mathbb D)$, $a_0=\Phi(1)$,
$\tilde U=U\circ\Phi=\log|\zeta-1|-\tfrac12p_\mu(\zeta)-\tfrac12p_\mu(1/\bar\zeta)-\tfrac12\log|\zeta|+C$,
$p_\mu(\zeta)=\int\log|\zeta-\eta|\,d\mu(\eta)$, $d\mu=\tfrac2\pi|\Phi'|^2dA$ (probability), Neumann kernel
$\log|\zeta-\eta|+\log|1-\zeta\bar\eta|$. On the circle $b(t)=\log|e^{it}-1|-p_\mu(e^{it})+C$,
$U_{\tau\tau}(s)=b''(t_s)/|\Phi'(e^{it_s})|^2$. Disc: $U=\log|z-a_0|-\tfrac12|z|^2$ (recentred bridge $g_B$), $s$ = antipode,
$U_{\tau\tau}(s)=-\tfrac12$: a maximum.
(v) Probabilistic form: $U(z)=\lim_{\varepsilon\to0}(\mathbb E_z\tau_\varepsilon+\log\varepsilon)+$const, where
$\tau_\varepsilon$ is the hitting time of $D(a_0,\varepsilon)$ by Brownian motion (generator $\frac12\Delta$) reflected on
$\partial D$. So $U$ = expected time to reach the outlet $a_0$. A zero-free loop is a domain in which the point that
takes longest to reach the outlet is an interior point (a "hot spot" for reflected Brownian motion with a point outlet).

### 3.4 Vector-field obstruction [proved]
Let $G=2\partial_zU=U_x-iU_y$; then $\partial_{\bar z}G=\tfrac12\Delta U=-1$ in $D$ (zero-free). For $q$ holomorphic near
$\overline D$ put $\Pi_q=\mathrm{Re}(qG)=Y_q\cdot\nabla U$ ($Y_q$ = the vector field $q$). Then
$\Delta\Pi_q=4\,\mathrm{Re}\,\partial_z\partial_{\bar z}(qG)=-4\,\mathrm{Re}\,q'$.
**Proposition.** Let $s$ be a loop saddle at $a_0$ with zero-free bulb $D$, and let $v$ denote the unit tangent of
$\delta_1,\delta_2$ in the direction of the flow (towards $a_0$). There is no holomorphic $q$ near $\overline D$ with
(1) $\mathrm{Re}\,q'\ge0$ on $D$; (2) $Y_q\cdot v\le0$ on $\delta_1\cup\delta_2$; (3) $\liminf_{z\to a_0}\Pi_q(z)\ge0$ (e.g.
$q(a_0)=0$, $\mathrm{Re}\,q'(a_0)\ge0$; or $q(a_0)\cdot e>0$ for all directions $e$ of the sector of $D$ at $a_0$).
*Proof.* On $\partial D\setminus\{s,a_0\}$, $\nabla U=-|\nabla U|v$, so $\Pi_q=-|\nabla U|(Y_q\cdot v)\ge0$. Near $a_0$,
$U=\log|z-a_0|+O(1)$ in $C^1$, because $\log|f/(z-a_0)|$ is smooth, so $\Pi_q=\mathrm{Re}(q(z)/(z-a_0))+O(1)$ and (3) is
meaningful. By (1), $\Pi_q$ is superharmonic. The minimum principle gives $\Pi_q>0$ in $D$ (strictly, since it is not
constant), so $\nabla U\ne0$ in $D$. But $D$ is bounded and invariant, and almost every point of $D$ converges in
backward time to a critical point in $\overline D$ other than $s$ (only $\sigma_1$ goes to $s$), i.e. to a local
maximum in $D$. Contradiction. $\square$
**Corollary (dilations, $q=z-c$).** If $c=a_0$, or $c\ne a_0$ with $(a_0-c)\cdot e>0$ for every direction $e$ of the sector
of $D$ at $a_0$, then $|z-c|$ is **not** nonincreasing along both $\delta_1$ and $\delta_2$ (from $s$ to $a_0$). The limit
$c\to\infty$ gives the same for the height functions $e\cdot z$, $e$ in the dual cone of the sector. So the bulb of a
zero-free loop is never "radially monotone" about its outlet, or about any point behind it. This is consistent with
§3.1, where the separatrices first bend away from $a_0$. For $q$ vanishing at all zeros in $D$, the same argument covers
bulbs with zeros (Q-b), but (1) together with several zeros of $q$ fails on convex $D$ (Noshiro–Warschawski).

### 3.5 Equivalence theorem [proved modulo the routine points of §3.3(iii), §4.1 and a Melnikov sign]
Consider:
(A) $\mathbb P(K$ has a vertex of degree 1$)>0$;
(B) some entire function has a nondegenerate loop saddle with zero-free bulb;
(C$_{\rm wide}$) there are a Jordan domain $D$ and $a_0\in\partial D$, with $\partial D$ analytic off $a_0$, angle
$\theta\in(0,2\pi)$ at $a_0$ and $|D|=\theta/2$, whose Neumann potential with outlet $a_0$ has a critical point in $D$;
(C$_{\rm smooth}$) the same with $\partial D$ real-analytic also at $a_0$ ($\theta=\pi$).
Then (A)$\iff$(B)$\Rightarrow$(C$_{\rm wide}$), and (C$_{\rm smooth}$)$\Rightarrow$(B).
- (A)$\Rightarrow$(B): §1.3(iii). Nondegeneracy holds a.s.
- (B)$\Rightarrow$(A): the loop is an open condition. The perturbed bulb stays zero-free, because the only zero of $f$
  near $\overline D$ is the perturbed $a_0$, which lies on the perturbed boundary. Then use §4.1 and §1.3(ii).
- (B)$\Rightarrow$(C$_{\rm wide}$): the bulb. Its boundary is analytic off $a_0$, including at $s$, since the unstable
  manifold of an analytic saddle is analytic. It contains a maximum (§3.4 proof). The two separatrices reach the simple
  zero $a_0$ along limit directions, which are distinct after a small perturbation, so $\theta\in(0,2\pi)$.
- (C$_{\rm smooth}$)$\Rightarrow$(B): perturb $D$ slightly (analytically, keeping the interior critical point), so that all
  critical points on $\overline D$ are nondegenerate and there are no connections other than those along $\partial D$.
  Write $M,S$ for the numbers of interior maxima and saddles, and $R,Q,P$ for the numbers of $b$-maxima with
  $U_{\tau\tau}>-2$ (maxima of $U$ on $\overline D$), of saddle-type $b$-maxima ($U_{\tau\tau}<-2$), and of $b$-minima;
  $R+Q=P+1$. Doubling $D$ across $\partial D$ to a sphere (Poincaré–Hopf, $a_0$ counted $+1$) gives
  $2(M-S)+R-Q-P+1=2$, i.e. **$M-S=Q$**. An interior critical point therefore forces $M\ge1$.
  * $S\ge1$: an interior saddle. Interior descending trajectories end at $a_0$, at an interior saddle, or at a
    saddle-type $b$-maximum along its inward normal; $b$-minima attract only along $\partial D$. The last two are
    connections, so both descending separatrices end at $a_0$: a zero-free loop saddle of $U_D$ inside $D$. Runge
    approximation as in §3.3(iii) gives (B).
  * $S=0$, $P=0$: $b$ is unimodal and $Q=1$, so $\partial D$ itself is a zero-free loop of $U_D$; apply §3.3(iii).
  * $S=0$, $P\ge1$: $Q=M\ge1$. A saddle-type $b$-maximum $q$ is a nondegenerate saddle of the harmonic extension
    $U_{\rm ext}$ of $U_D$ across $\partial D$. Its descending separatrices run along $\partial D$ to the neighbouring
    $b$-minima (saddles of $U_{\rm ext}$) or to $a_0$. These are saddle connections. Each $b$-minimum $p$ has a
    descending separatrix along its inward normal, which ends at $a_0$. Choose $\eta$ harmonic near $\overline D$ with
    $\partial_n\eta>0$ on the two arcs from $q$ (outward normal; the flux is compensated elsewhere). The Melnikov
    integral of the perturbation $U_{\rm ext}+\varepsilon\eta$ along each connection then has the sign that breaks it into
    $D$. So for small $\varepsilon>0$, $q_\varepsilon$ is a loop saddle at $a_0$ whose bulb (close to the cell of $q$,
    bounded by the arcs and the normal separatrices) is zero-free. Runge approximation with error $\ll\varepsilon$ in
    $C^2$ gives (B).
  [Routine points: as in §3.3(iii), plus the Melnikov sign for planar gradient flows in the last case. The Melnikov
  integral converges at $q$ because the unstable rate $-U_{\tau\tau}(q)$ exceeds the divergence $2$, which is exactly the
  saddle-type condition.] [failed] The shortcut "two maxima force an interior saddle" is false: the inward separatrices
  of $b$-minima also separate ascending basins.
**Gap.** (C$_{\rm wide}$)$\Rightarrow$(C$_{\rm smooth}$), i.e. the corner version of the extension in §3.3(iii), is not
proved. The generic loop of an entire function has $\theta\ne\pi$, since trajectories reach a simple zero from all
directions. For the conjecture the needed direction is "hot-spot lemma for all (C$_{\rm wide}$) domains $\Rightarrow$ no
degree-1 vertices", which holds.

### 3.5' Births of max–saddle pairs [proved for generic folds; elementary]
In a generic one-parameter family $g_t$, max–saddle pairs are born at fold points $p$ (§3.1), where $W^{uu}_\pm(p)$
terminate at zeros $a_\pm$ (assume this happens transversally).
- If $a_+\ne a_-$: for $t<0$ the points just above and below the slow centre trajectory through $p$ go to $a_+$ and $a_-$.
  So that trajectory is an edge $e_{s'}$ of $K$ (from $m_{old}$ to a saddle $s'$ joining $a_\pm$). For $t>0$ the new
  saddle joins $a_+,a_-$, and the new maximum takes over the downstream part of $e_{s'}$. The result is **a double edge of
  $G$ with a degree-2 middle vertex** (the pattern of $g_D$ in gef-basins).
- If $a_+=a_-$: the unstable parabolic sector of $p$ is a zero-free region flowing to $a_\pm$. For $t>0$ the new saddle
  is a loop saddle and **the new maximum has degree 1**.
Hence the conjecture (no degree-1 vertices) $\iff$ "max–saddle pairs are born only on edges of $K$". At the fold, the
sector is a Neumann domain with $U_{\tau\tau}(p)=-2$ exactly, so this is the borderline case of §3.3(ii). It is not an
independent route to existence. Consistent with gef-basins: double edges are rare and nearly degenerate.

### 3.6 The smallest missing lemma
**Neumann hot-spot lemma (conjectural).** For every Jordan domain $D$ and $a_0\in\partial D$ (any angle $\theta$, $|D|=\theta/2$),
the Neumann potential $U_D$ ($\Delta U=-2$, $\partial_nU=0$, logarithmic outlet at $a_0$) has no critical point in $D$.
Equivalently: the expected exit time through a point outlet of reflected Brownian motion has no interior maximum.
By §3.5 this lemma $\iff$ a.s. no vertex of degree 1 (Q-a). For (Q-b) one needs the version with interior sinks: for $D$,
zeros $b_1..b_k\in D$, $|D|=\theta/2+k\pi$, the boundary maximum of $U$ on $\partial D$ is not a saddle.
Status:
- [proved] for the disc (explicit).
- [proved] for every domain on which $U_D$ and $|z-c|^2$ are co-monotone along $\partial D$, for some admissible $c$ (§3.4).
  For a bulb this is the geometric condition "radially monotone about $a_0$ or about a point behind it".
- [numerical] for 407 random and optimised polynomial shapes, plus about 1200 boundary-integral cases with arbitrary
  smooth shapes (designed non-convex ones included), with and without interior sinks (§2). There is also a direct
  optimisation over Fourier curves (`bie_opt.py`, converged values re-checked at $N=2048$). Observed margin, in both
  optimisations: $U_{\tau\tau}\ge-0.70$ at the global boundary maximum, against the threshold $-2$. With interior sinks
  the margin is thinner: $U_{\tau\tau}\approx-1.5$ ($U_{nn}\approx-0.49$, `bie_opt_sink.py`). So the interior-sink
  version is the less supported half.
Interpretations: $U_D$ is the regular part of the Neumann Green function with a boundary pole, i.e. the "narrow escape"
mean first-passage time. The lemma is a hot-spots statement of the same flavour as Rauch's, for a different functional.
Attempted proofs that did not close [failed]:
- Rotation function $R=\partial_\varphi U$: harmonic, with signs on the two arcs for star-shaped $D$. It only places the
  critical points on one nodal arc from $a_0$ to $s$, and it is compatible with an axis maximum.
- Pohozaev-type identities.
- Hopf lemma at $s$.
- Payne-type $P$-function $P=|\nabla U|^2+2U$: it is subharmonic ($\Delta P=2|D^2U|^2-4\ge0$), and on convex $D$
  $\partial_nP=-2\kappa U_\tau^2\le0$ on the Neumann part. So $\sup P$ is attained only at the outlet, where
  $P\to+\infty$, and nothing follows at an interior maximum.
- Symmetry of the Neumann Green function, $U=\frac12N(\cdot,a_0)$: the critical points of $U$ are the points where
  $\zeta\mapsto N(a_0,\zeta)$ is stationary in the pole variable. This only restates the problem.

## 4. Soft realisation and realised configurations (C3)

### 4.1 Soft realisation principle [proved modulo routine continuous-dependence details]
Let $g$ be entire and $F_g$ a finite set of zeros of $g$ such that: (S1) the zeros in $F_g$ are simple; (S2) the basins
$B_g(a)$, $a\in F_g$, are bounded; (S3) all critical points on $\Gamma_g=\bigcup\partial B_g(a)$ are nondegenerate; (S4) no
saddle connection lies on $\Gamma_g$ (each boundary arc runs from a saddle to a maximum). Let $(\Gamma,\Phi)$ be the patch.
Then $\mathbb P((\Gamma,\Phi)\text{ occurs})>0$.
*Proof sketch.* Fix $R$ with $\overline{\bigcup B_g(a)}$ well inside $D(0,R-1)$. For $\sup_{|z|\le R}|f-g|\le\varepsilon$
(probability $>0$ by `lem:support`; $C^2$ control by `lem:cauchy`) and $\varepsilon$ small:
- The zeros $a'$ and the critical points on $\Gamma_g$ move continuously, by the implicit function theorem.
- No new critical points appear near $\overline{\bigcup B_g(a)}$, since $g$ has none in the open basins (fixed points do
  not flow to $a$).
- Each boundary arc is a compact separatrix piece from a saddle to a trapping disc of a maximum (`lem:trap`, as in
  `lem:maxdisk`). By the stable manifold theorem and continuous dependence on a finite time interval, the perturbed arc ends
  at the perturbed maximum.
- The cyclic orders at the vertices (crossing points of a small level circle) are preserved. So the perturbed arcs form a
  plane graph $\Gamma_f$ with the same rotation system and nesting, hence equivalent.
Each marked face $\Omega_f$ of $\Gamma_f$ is invariant (bounded by trajectories and critical points). It contains exactly
one zero $a'$, by Rouché, since $g\ne0$ near $\partial B_g(a)$ and other zeros of $g$ are at positive distance from
$\overline{B_g(a)}$, and no critical point. Every point of $\Omega_f$ therefore terminates at $a'$: it cannot converge to
a boundary saddle (whose stable set is on $\Gamma_f$) or to a maximum. So $\Omega_f\subset B_f(a')$. Conversely
$B_f(a')$ is connected and disjoint from $\Gamma_f$, so $B_f(a')=\Omega_f$. Descending separatrices on the unmarked side stay
outside all $\Omega_f$ (invariance), so no new adjacencies arise. On the full-measure set $\mathcal P_0$ this is the patch
of $F_f$. $\square$
(Positivity means: the occurrence event contains $\{\sup_{|z|\le R}|f-g|\le\varepsilon\}\cap\mathcal P_0$.)

### 4.2 Configurations realised with positive probability
- Loop of $K$ ("bridge" of gef-basins) and double edge of $G$ (two edges of $K$ separating the same two basins, meeting
  at a degree-2 vertex): `thm:B` (computer-assisted) [proved, cited]. Monogon faces ($S(a)=1$): 2.5% of zeros in the
  gef-basins numerics [numerical].
- Faces with $\ge N$ neighbours, any $N$: `paper/basin-tails` flower [proved, cited].
- Vertices of degree $\ge N$, any $N\ge3$ [proved, modulo the routine continuity of §4.1]. Let $g=z^N-1$ and
  $U=\log|z^N-1|-\frac12|z|^2$.
  - $0$ is critical with $w(0)=0$, so it is a nondegenerate maximum.
  - On the ray at angle $\pi/N$ (a mirror line), $U(r)=\log(1+r^N)-r^2/2$, and $U'(r)=0\iff h(r):=Nr^{N-2}-1-r^N=0$.
    Here $h(0)=-1$, $h(1)=N-2>0$, and $h'=Nr^{N-3}(N-2-r^2)>0$ on $(0,1)$. So there is a unique simple root
    $r_1\in(0,1)$, with $U'<0$ on $(0,r_1)$.
  - At $r_1e^{i\pi/N}$: $U_{rr}>0$, hence $U_{\varphi\varphi}/r^2=-2-U_{rr}<-2$. This is a nondegenerate saddle whose
    inward ascending separatrix runs along the ray to $0$.
  - By $N$-fold symmetry, $\deg(0)\ge N$ for $g$. The $N$ edges persist under $\sup_{|z|\le2}|f-g|\le\varepsilon$
    (stable manifolds, trapping disc of the maximum), so $\mathbb P(\exists$ a vertex of degree $\ge N)>0$.
- Monogon faces ($S(a)=1$): $g_B$ has only the two critical points of its bridge, so the loop encloses one zero and no
  critical point. For $\varepsilon$ small no critical point appears inside, and Rouché keeps one zero there, so the
  enclosed basin is a monogon [proved: `thm:B` plus routine continuity].
- Finite patches of the square tiling (all faces 4-gons, all interior degrees 4). Take $g=\sigma$, the Weierstrass sigma
  function of $\sqrt\pi(\mathbb Z+i\mathbb Z)$. It is entire, and $U_\sigma$ is periodic (`lattice_model.py`).
  - [proved] The cell centres are critical and are nondegenerate maxima, because 90° symmetry forces Hess
    $=-\mathrm{Id}$ ($w=0$).
  - [proved] The edge midpoints are nondegenerate saddles. They are critical by 180° symmetry, and with
    $q=e^{-\pi}$, $\theta_1'(\pi/2)=0$ gives
    $w=1+\pi\theta_1''(\pi/2)/\theta_1(\pi/2)=1-\pi\sum(2n+1)^2q^{(n+1/2)^2}/\sum q^{(n+1/2)^2}\le1-\pi<-1$
    (numerically $-2.18844$).
  - [proved] Their ascending (descending) separatrices run along the invariant symmetry lines to the adjacent centres
    (zeros), so there are no saddle connections.
  - [proved, computer-assisted] There are no other critical points: `cert_square.py` (python-flint ball arithmetic,
    output `cert_square_output.txt`).
    - $U$ is invariant under p4m: it is periodic, a periodic solution with these singularities is unique up to a
      constant, and finite-order symmetries fix the constant. So it suffices to treat the triangle
      $T=\{0\le y\le x\le\sqrt\pi/2\}$.
    - On boxes around the centre $C$ and the midpoint $E$, $|w-w(C)|\le0.26<1$ and $|w-w(E)|\le0.29<|w(E)|-1=1.19$.
      Since $G(z+h)-G(z)=\int(wh-\bar h)$, $G$ is injective on each box.
    - The rest of $T$ is covered by 101 boxes on which a ball enclosure of $G$, or of $zG$ near the zero $0$, excludes
      $0$ (mean-value form $|G(z)-G(z_b)|\le(\sup|w|+1)|z-z_b|$). The theta tails are bounded explicitly.
    - Negative control: without the two boxes the cover fails exactly at $C$.
    - Newton from 4900 seeds per cell (`lattice_crit.txt`) agrees. Torus index count: $1+1-2=0$.
  So the basins are the squares around the zeros, (S1)–(S4) hold for every finite set of zeros, and §4.1 applies to
  $g=\sigma$: **every finite patch of the square tiling occurs with positive probability** [proved, computer-assisted,
  modulo §4.1; unaudited].
- Finite patches of the honeycomb (hexagonal faces, all interior degrees 3). Take the hexagonal lattice
  $\Lambda=\omega_1(\mathbb Z+\tau\mathbb Z)$, $\tau=e^{i\pi/3}$, covolume $\pi$, $a=\pi/\omega_1$, and
  $U=\log|\theta_1(az|\tau)|-(\mathrm{Im}\,az)^2/(\pi\,\mathrm{Im}\,\tau)$. It is $\Lambda$-periodic with $\Delta U=-2$, equals
  $\log|g|-\frac12|z|^2$ with $g=\theta_1(az)e^{a^2z^2/(2\pi\mathrm{Im}\tau)}$ entire, and has zeros at $\Lambda$
  (`hex_lattice.py`).
  - [proved] Triangle centres: $w=0$ by 3-fold symmetry, so nondegenerate maxima.
  - [proved] Edge midpoints: $v=\pi/2$, $q^2=-e^{-\pi\sqrt3}$ is real, and
    $w=1-\frac{\pi\sqrt3}{2}\cdot\frac{1-9\epsilon+O(\epsilon^3)}{1-\epsilon+O(\epsilon^3)}$ with $\epsilon=e^{-\pi\sqrt3}$,
    so $w\in[-1.72,-1.61]$: nondegenerate saddles. Separatrices run along the reflection lines.
  - [proved, computer-assisted] No other critical points: `cert_hex.py` (output `cert_hex_output.txt`). Same method
    on the p6m triangle $\mathrm{conv}\{0,\omega_1/2,\omega_1(\frac12+\frac{i}{2\sqrt3})\}$ (area $\pi/12$). Box
    bounds: $|w-w(C)|\le0.61<1$ and $|w-w(E)|\le0.17<0.626$; the rest is covered by 97 boxes. Negative control fails
    at $C$. Newton (`hex_crit.txt`) agrees: 2 maxima and 3 saddles per cell, $|w|=1.625964$; index count $1+2-3=0$.
  So **every finite patch of the honeycomb occurs with positive probability** [same tag as the square tiling].
- Finite patches of the triangular tiling (triangular faces, all interior degrees 6). Place the zeros on the honeycomb
  vertex set: Bravais lattice $\omega(\mathbb Z+\tau\mathbb Z)$ with $\omega^2\,\mathrm{Im}\,\tau=2\pi$, zeros at
  $\mp\omega(1+\tau)/6$ modulo the lattice. Then $U=\sum_j\log|\theta_1(a(z-p_j)|\tau)|-y^2$, $a=\pi/\omega$, is periodic
  (the offsets sum to $0$) with $\Delta U=-2$, and $f=\prod_j\theta_1(a(z-p_j))e^{z^2/2}$ (`cert_tri.py`).
  - [proved] The hexagon centres $X$ have $w=0$ (6-fold symmetry), so they are maxima.
  - [proved] The edge midpoints $M$ are critical, with $|w(M)|=3.2519>1$: saddles. Their ascending directions point to
    the two adjacent hexagon centres and their descending directions along the edge, both along mirror lines.
  - [proved, computer-assisted] There are no other critical points: `cert_tri.py` on the p6m triangle $\{M,Z,X\}$
    (output `cert_tri_output.txt`). Box bounds: $|w-w(X)|\le0.10<1$ and $|w-w(M)|\le0.37<2.25$; the rest is
    covered by 210 boxes. Negative control fails at $X$.
  So $K$ is the triangular lattice of hexagon centres, the basins are its triangles, and **every finite patch of the
  triangular tiling occurs with positive probability** [same tag]. With the square tiling and the honeycomb, all three
  regular tilings are realised.
Degree-2 vertices: by C1 and §1.3, a degree-2 vertex is either the middle of a double edge of $G$, or lies on a path of
isthmuses. A loop at a degree-2 vertex is excluded by (T1)–(T2).

## 5. Statement chosen and conjectural answer
**Precise question.** $\mathcal R$ = set of configurations (finite plane multigraph $\Gamma$ + set $\Phi$ of marked bounded
faces) that occur with positive probability as patches $(\bigcup_{a\in F}\partial B(a),\{B(a)\}_{a\in F})$.
**Trivial constraints:** (T1), (T2). **Proved structure:** C1, §1.3, §4.1, §3.3–3.5.
**Conjecture A (answer).** $\mathcal R$ = admissible configurations whose graph $\Gamma$ has no isthmus (cut-edge). Equivalently:
a.s. no loop saddles (so in particular no vertex of degree 1, and every edge of $K$ separates two different basins), and
every admissible isthmus-free configuration is realised stably by some entire function.
**Alternative.** If the hot-spot lemma fails, degree-1 vertices occur, and then (by §4.1 + §1.3) $\mathcal R$ contains
configurations with isthmuses. The answer to NSV's question would then be "no non-trivial restriction" provided C5 holds.
**Caveat: a second candidate restriction (cut vertices).** gef-basins (section "Open problems") asks whether
$\deg(m)-M(m)$ equals the number of bridges at $m$ a.s.; their data has no exception among 12,938 maxima.
- Suppose a basin occupies two non-adjacent sectors at $m$. A closed curve through $m$ inside the basin makes $m$ a cut
  vertex of $K$, with a finite subgraph $H$ hanging at $m$ [proved, as in §1.3(i)].
- If $H$ is a tree it has a leaf, i.e. an isthmus. If $H$ is one loop, it is a bridge.
- A positive answer to gef-basins' question therefore excludes every admissible, isthmus-free configuration with a
  non-loop blob at a cut vertex. Every blob vertex $v\ne m$ has all its other edges inside the blob, since an edge into
  the surrounding basin would be an isthmus. Two simple blobs:
  - the *digon*: two edges $m$–$v$ around one bigon basin, with $\deg v=2$;
  - the *theta*: three edges $m$–$v$ around two bigon basins, with $\deg v=3$.

  In both, the surrounding basin is pinched at $m$, and $m$ has $\ge2$ further edges (as in the bridge corollary).
  These configurations are admissible and isthmus-free, so **Conjecture A would then be false**, and the answer would
  be "no isthmus, and cut vertices only at loops".
- Evidence [numerical]: no exception among 12,938 maxima in gef-basins, and none among 12,796 further maxima on fresh
  seeds (`cut_vertices.py`, §2). The digon needs a degree-2 maximum (rate
  about $3\cdot10^{-6}$ per maximum), so its absence says little.
- [proved] A degree-3 maximum with two bigon faces is exactly a theta. All three of its edges then end at one vertex
  $m$, and the third face is pinched at $m$ (since $K$ is infinite, $\deg m\ge4$). So (R2) implies that **every
  degree-3 maximum has at most one bigon face**, a concrete and testable statement.
- [numerical, §2] Bigon faces are rare at degree-3 maxima: about 2.3% per face, against 38% of all basins. Among
  3018 fresh degree-3 maxima none has two, where independence predicts about 4.7 ($P\approx0.01$). This is moderate
  evidence that thetas are suppressed, possibly excluded. No mechanism and no construction is known.
- So the robust part of the conjecture is the inclusion $\mathcal R\subseteq\{$admissible, isthmus-free$\}$. Which of
  the two answers holds for the blobs is open.
**Answer to Question 12.5 as far as established.** There are two candidate non-trivial a.s. restrictions.
- (R1) "No isthmus / no loop saddle"; for degree-1 vertices, "no max–saddle births inside basins". This is the one
  analysed below, and it is reduced to the hot-spot lemma.
- (R2) "Cut vertices of $K$ only at loops" (the Caveat above). It is untouched here: no reduction yet.

The smallest visible consequences of (R1) are no
vertex of degree 1 and no bridge at a vertex of degree 3 (§1.3 Corollary). The second is the minimal case of (Q-b): a
"lollipop", where an isthmus ends at a vertex whose only other edge is a loop around a monogon basin.
- [proved, modulo routine points] It holds a.s. for degree-1 vertices if the hot-spot lemma holds for all corner domains,
  and it fails if the lemma fails for some smooth domain.
- For general isthmuses one also needs the interior-sink version.
- [proved] It holds for radially monotone bulbs.
- [numerical] It holds in every experiment. The margin is wide for zero-free bulbs ($U_{nn}\le-1.3$ at the global
  boundary maximum) and thinner with interior sinks ($-0.49$).

## 6. Claims ledger (constructor A)
| id | claim | tag |
|---|---|---|
| C1 | a.s. $K$ connected, locally finite; faces = basins; sides of $e_s$ = $B(a_1(s)),B(a_2(s))$ | [proved, assembled from cited lemmas] |
| C1' | loop saddle $\iff$ isthmus of $K$; degree-1 vertex $\iff$ loop saddle with zero-free bulb | [proved] |
| C1'' | a.s. every bridge vertex has degree $\ge4$ or carries an isthmus (so Conjecture A $\Rightarrow$ bridge vertices have $\deg\ge4$) | [proved] (§1.3 Corollary) |
| C2 | patches satisfy (T1),(T2); `lem:bridge`(ii) is implied by (T1)-(T2) | [proved] / definitional |
| C3 | soft realisation principle §4.1 | [proved modulo routine continuous dependence] |
| C4a | zero-free loop $\iff$ interior critical point of a Neumann potential (§3.3, §3.5) | [proved modulo §3.3(iii) routine + Melnikov sign (§3.5, case $S=0,P\ge1$) + §3.5 corner gap] |
| C4b | no zero-free loop with radially monotone bulb (§3.4) | [proved] |
| C4c | loop saddles a.s. absent | [conjecture; numerical support §2, gef-basins numerics, and bridge-vertex degrees $\ge9$ in 441 bridges (§1.3)] |
| C4d | max–saddle births: double edge if $W^{uu}_\pm$ of the fold end at different zeros, degree-1 vertex otherwise (§3.5') | [proved, generic folds] |
| C5 | every admissible isthmus-free configuration occurs with positive probability | [conjecture; realised families §4.2; in tension with gef-basins' open question on $\deg-M$ (cut vertices), §5 Caveat] |
| C5b | vertices of degree $\ge N$ (any $N$) and monogon faces occur with positive probability (§4.2) | [proved modulo routine continuity] |
| C6 | (R2): a.s. $\deg(m)-M(m)=\#$bridges at $m$, i.e. cut vertices of $K$ only at loops; a yes refutes Conjecture A (theta blob) | [proved: (R2) $\Rightarrow$ no degree-3 maximum has two bigon faces] / [numerical: 0 exceptions in 25,734 maxima; 0 thetas among 3018 degree-3 maxima where independence predicts 4.7]; OPEN, no mechanism, no construction (§5 Caveat) |
| C5a | every finite patch of each regular tiling (square, honeycomb, triangular) occurs with positive probability | [proved, computer-assisted (`cert_square.py`, `cert_hex.py`, `cert_tri.py`), modulo the routine points of §4.1; unaudited] |

## 7. Points for audit and blind reconstruction
- Routine points, each to be written out:
  - §3.3(iii): analytic continuation of $h$ across $\partial D$ at $a_0$.
  - The trapping-disc estimate at $a_0$ for the Runge approximants.
  - The Melnikov sign in §3.5 (case $S=0$, $P\ge1$).
  - §4.1: continuity of the patch under sup-norm perturbations (implicit function theorem, continuity of stable
    manifolds, Rouché).
- The corner gap (C$_{\rm wide}\Rightarrow$C$_{\rm smooth}$) is open. The direction needed for the conjecture
  (hot-spot lemma $\Rightarrow$ no degree-1 vertices) does not use it.
- Known pitfalls:
  - The shortcut in §3.5 (two maxima force an interior saddle) is false; the case analysis replaces it.
  - The rotation-function argument of §3.6 does not exclude axis maxima.
  - At $N=384$ the boundary-integral optimiser produces artefacts near thin necks and high curvature. All quoted
    optimisation values were re-checked at $N=1024$ and $2048$.
- The lattice certificates (§4.2) need checking:
  - the theta tail bounds (`tail()`, factor 4 for the geometric tail);
  - the sinc form near $0$;
  - the mean-value inequalities;
  - that the box cover contains $T$.
  An independent re-implementation (e.g. with mpmath intervals) would be the natural blind check.
- (R2) is new in this session's last part (§5 Caveat). The separation step (a basin in two non-adjacent sectors at $m$
  makes $m$ a cut vertex) uses only the argument of §1.3(i). The claim that the digon and theta are admissible and
  isthmus-free should be checked by hand. A robust realisation of a theta blob would refute (R2), answer the gef-basins
  question in the negative, and is the natural next construction; none was attempted.
