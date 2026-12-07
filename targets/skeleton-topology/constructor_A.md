# constructor_A — skeleton-topology (P037-Q6 / N068)

Mechanism assigned (self): explicit robust configurations + support lemma; reduction of the key test case (isthmus = loop
saddle) to a deterministic construction. Status: IN PROGRESS (third save, 00:29 UTC).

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
