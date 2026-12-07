# constructor_A — skeleton-topology (P037-Q6 / N068)

Mechanism assigned (self): explicit robust configurations + support lemma; reduction of the key test case (isthmus = loop
saddle) to a deterministic construction. Status: IN PROGRESS (second save, 00:26 UTC).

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
