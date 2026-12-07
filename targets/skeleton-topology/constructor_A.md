# constructor_A — skeleton-topology (P037-Q6 / N068)

Mechanism assigned (self): explicit robust configurations + support lemma; reduction of the key test case (isthmus = loop
saddle) to a deterministic construction. Status: IN PROGRESS (fourth save, 00:47 UTC).

## 0. Plan
1. Structure of $K$ (claim C1) from gef-basins Prop 4.1 + NSV Thm 1.2/1.4.
2. Soft realisation principle (C3).
3. Loop saddles (C4): mechanisms (fold inside a basin; slide of a double edge), numerical search in a lattice model
   (Weierstrass sigma of the square lattice of covolume $\pi$, locally modified), then a proof.
4. General realisability (C5): as far as time permits.

## 1. First observations (to be turned into proofs below)
- An edge $e_s$ of $K$ has the faces $B(a_1(s))$, $B(a_2(s))$ on its two sides (gef-basins Lemma 6.1(b)). So $e_s$ has the
  same face on both sides iff $s$ is a loop saddle; in a plane graph whose faces are all bounded this is exactly an isthmus.
- Fold mechanism: at a fold point $p$ (degenerate critical point, $|w(p)|=1$, Hess $U(p)\sim\mathrm{diag}(0,-2)$) the two
  strong-unstable (descending) trajectories $W^{uu}_\pm(p)$ leave in opposite directions. If both terminate at the same zero
  $a_0$, then unfolding the fold creates a nondegenerate saddle whose descending separatrices are $C^0$-close to
  $W^{uu}_\pm$, hence both terminate at $a_0$ (open condition): a loop saddle.
- Slide mechanism: a saddle connection $\delta(s_1)=\sigma(s_2)$ moves the endpoint of the $G$-edge $s_1$ along the $G$-edge
  $s_2$. If $(s_1,s_2)$ is a double edge between $a\neq b$, sliding $s_1$ across $s_2$ turns $s_1$ into a loop at $b$, and the
  maximum between them drops from degree 2 to degree 1.

## 2. Numerical exploration (evidence only) — log
- `code_A/lattice_model.py`: $U_\sigma(z)=\log|\theta_1(\sqrt\pi z,e^{-\pi})|-y^2$ is exactly $\sqrt\pi(\mathbb Z+i\mathbb Z)$-periodic
  (checked to $4\cdot10^{-16}$; gradient checked against finite differences); local modifications
  $g=\sigma(z-c)\prod(z-b_j)/(z-a_j)$.
- `scan_A.py`: one interstitial zero on a ridge line destroys all real critical points nearby (its pull dominates). No loop.
- `scan_B.py` (seeds 1,2; 6000 random conjugation-symmetric configurations: two conjugate lattice pairs removed, two real
  zeros and one conjugate pair added): **0 loop saddles** (outputs `scanB_1.txt`, `scanB_2.txt`).
  Consistent with the "Voronoi heuristic": a saddle between two nearby zeros sends its separatrices to those two zeros.
- `poly_model.py` reproduces the gef-basins double edge of $g_D$ (saddles $\pm0.26777i$, max $0$, $U(0)-U(s)=4.4\cdot10^{-4}$).
- `scan_C.py` (seeds 11,12; 8000 random polynomials $\prod_{j\le n}(z-a_j)$, $2\le n\le6$, zeros uniform in a disc of
  radius $0.8$–$2.5$; both descending separatrices of every saddle traced): **0 loop saddles** (`scanC_11.txt`,
  `scanC_12.txt`).
- `spur.py`: $g=z\,e^{p(z)}$, $p$ real cubic forcing a real max / vertical-descent saddle / max triple on $(0,\infty)$:
  the upper separatrix always escapes to $\infty$ (6/6 designs). `crater_spur.py`: same with a ring of $N\in\{6,8,12\}$
  zeros of radius $\rho\in\{1.6,2.2\}$ around $0$ (blocks escape): the upper separatrix ends at a NON-real ring zero or
  escapes (24/24). Reason (see §3): the curvature $w(s)>1$ needed at a vertical-descent saddle must be supplied either by a
  zero in the vertical cone above $s$ (which captures $\delta_1$) or by a large harmonic term (which tilts the whole
  neighbourhood and sends $\delta_1$ away).
- `realgef_scan.py` (real GEF, $\xi_k$ iid real $N(0,1)$, 110 terms; real critical points on $[-4,4]$; upper descending
  separatrix of every real saddle with $w>1$ traced by vectorised RK4, step $0.004$): 2000 samples, 8765 real critical
  points (2924 maxima, 4032 horizontal-descent saddles, 1809 vertical-descent saddles); **all 1809 upper separatrices end
  at a non-real zero, none at a real zero, none escape** (`rgef_2.txt`). By the real-symmetry criterion (§3.2) a single
  real-zero endpoint would have been a loop saddle.
- `neumann.py`, `neumann_search.py`, `neumann_opt.py`: see §3.3. Over univalent polynomial maps of degree $\le10$
  (3000 random shapes, greedy refinement, 8 Nelder–Mead runs of 1500 evaluations) the smallest value of $U_{\tau\tau}$ at
  a boundary maximum is $\approx-0.68$; a loop needs $<-2$; the disc gives exactly $-1/2$.

## 3. Results on loop saddles (C4)

### 3.1 Local bending at a fold [proved, elementary]
Let $p$ be a fold point: $\nabla U(p)=0$, Hess$\,U(p)=\mathrm{diag}(0,-2)$ in coordinates $(x,y)$ centred at $p$, and
$U_{xxx}(p)=\alpha\neq0$. Since $U+\tfrac12|z|^2$ is harmonic, its cubic Taylor part is $\mathrm{Re}(cz^3)$, so
$U=U(p)+\tfrac{\alpha}{6}x^3-\tfrac{\alpha}{2}xy^2-\mathrm{Im}(c)(3x^2y-y^3)-y^2+O(|z|^4)$, whence
$U_x(0,y)=-\tfrac{\alpha}{2}y^2+O(y^3)$. The strong-unstable trajectories $W^{uu}_\pm(p)$ leave along $\pm y$ and satisfy
$x\approx\tfrac{\alpha}{8}y^2$: **both bend towards the uphill side of the centre manifold** (the side the flow comes
from). In the real-symmetric spur $a_0<M<V<M'$ the upper separatrix of $V$ therefore starts by bending towards $M'$, away
from $a_0$, and must make a U-turn to return to $a_0$. (This is consistent with every failed design in §2. It is not an
obstruction.)

### 3.2 Real-symmetry criterion [proved, elementary]
If $g$ is real on $\mathbb R$, $V\in\mathbb R$ is a saddle of $U$ with $w(V)>1$, so that the descending directions are
$\pm i$, then $\delta_2=\overline{\delta_1}$. Hence $V$ is a loop saddle iff $\delta_1$ ends at a real zero. When this
holds, the property persists under all small complex perturbations (openness, §1). Along $\mathbb R$ the critical points
alternate: Z (zero) / M (max, $|w|<1$) / H (saddle, $w<-1$) / V (saddle, $w>1$); generically a V is flanked by two M's and
an H by two Z's. The minimal real loop is the "spur" pattern Z M V M' with $\delta_1(V)\to$ Z.

### 3.3 Neumann reformulation of zero-free loops [proved modulo the routine points flagged]
Let $s$ be a loop saddle at $a_0$ whose bulb $D$ (bounded component of $\mathbb C\setminus J$, $J=\delta_1\cup\delta_2\cup
\{s,a_0\}$) contains no zero. Then:
(i) $J$ is made of gradient lines, so $\partial_nU=0$ on $J\setminus\{s,a_0\}$. Therefore $U|_D$ solves the Neumann
problem $\Delta U=-2$ in $D$, $\partial_nU=0$ on $\partial D\setminus\{a_0\}$, $U-\log|z-a_0|$ bounded near $a_0$. This
problem is solvable iff $|D|=\theta/2$, with $\theta$ the angle of $D$ at $a_0$, and the solution is unique up to a
constant. **The structure inside $D$ depends only on the shape of $D$; zeros outside $D$ are invisible.**
(ii) $b=U|_{\partial D}$ is strictly monotone on each arc from $s$ to $a_0$, and $s$ is its unique maximum. Hess$\,U(s)$
is diagonal in the frame (tangent $\tau$, normal $n$), because differentiating $\partial_nU=0$ along $\partial D$ gives
$U_{\tau n}(s)=0$, and $U_{\tau\tau}+U_{nn}=-2$. So $s$ is a saddle iff $U_{\tau\tau}(s)<-2$; otherwise $s$ is a local
maximum of $U$.
(iii) Conversely, let $D$ be a Jordan domain with real-analytic boundary that is smooth at $a_0$ (so $\theta=\pi$) and
has $|D|=\pi/2$. Suppose the Neumann potential $U_D$ has unimodal boundary values $b$ whose maximum $s$ satisfies
$U_{\tau\tau}(s)<-2$. Then $\partial D\setminus\{s,a_0\}$ consists of the two descending separatrices of the saddle $s$.
The Neumann data are analytic, so $U_D$ extends across $\partial D$; near $a_0$ the extension is by even reflection in
the tangent line, using analyticity. So $h=U_D+\tfrac12|z|^2-\log|z-a_0|$ is harmonic on a simply connected neighbourhood
$N$ of $\overline D$. Runge gives polynomials $p_n$ with $\mathrm{Re}\,p_n\to h$ in $C^2$ near $\overline D$. For large
$n$, $g_n=(z-a_0)e^{p_n}$ has a loop saddle: $s$ persists, its separatrices stay $C^0$-close to $\partial D$ until they
enter a small trapping disc of $a_0$, and $a_0$ is an exact zero of $g_n$. By openness and the support lemma
(gef-basins §10), **$\mathbb P(\text{GEF has a loop saddle})>0$.** [Routine points to write out: the analytic extension
near $a_0$, and the trapping-disc estimate.]
(iv) Explicit formula. Write $D=\Phi(\mathbb D)$ and $a_0=\Phi(1)$. Then
$\tilde U=U\circ\Phi=\log|\zeta-1|-\tfrac12p_\mu(\zeta)-\tfrac12p_\mu(1/\bar\zeta)-\tfrac12\log|\zeta|+C$, where
$p_\mu(\zeta)=\int\log|\zeta-\eta|\,d\mu(\eta)$ and $d\mu=\tfrac2\pi|\Phi'|^2dA$ is a probability measure on
$\mathbb D$. This uses the Neumann kernel $\log|\zeta-\eta|+\log|1-\zeta\bar\eta|$, whose radial derivative on the circle
is $\equiv1$. On the circle $b(t)=\log|e^{it}-1|-p_\mu(e^{it})+C$ and $U_{\tau\tau}(s)=b''(t_s)/|\Phi'(e^{it_s})|^2$. For
the disc ($\Phi=\zeta/\sqrt2$): $U=\log|z-a_0|-\tfrac12|z|^2$ (the gef-basins bridge $g_B$, recentred), $s$ is the
antipode of $a_0$, and $U_{\tau\tau}(s)=-\tfrac12$, so $s$ is a maximum.
**Consequence:** zero-free loop saddles exist (equivalently, by §1, degree-1 maxima of $K$ exist) iff there is such a
domain with $U_{\tau\tau}(s)<-2$. The direction "loop exists $\Rightarrow$ such a domain exists" holds for corner angles
$\theta\ne\pi$ too. Numerically (§2) $\inf U_{\tau\tau}\approx-0.68$ over polynomial shapes of degree $\le10$.
**Heuristic for an inequality:** in $\zeta$-coordinates, $s$ is a saddle iff the tidal (trace-free) Hessian of the mass
$\tilde\mu$ (with $\mu$ reflected in the circle) at $s$ beats the local density, $H_{\tau\tau}(s)<-|\Phi'(s)|^2$. That
needs mass along the normal through $s$ and little along the circle near $s$. But $\log|\Phi'|^2$ is harmonic, so the
density has no interior maxima. Moreover $b$ is large only where mass is nearby, and that pushes maxima of $b$ to
points where the density is high.
