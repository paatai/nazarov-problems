# constructor_A — skeleton-topology (P037-Q6 / N068)

Mechanism assigned (self): explicit robust configurations + support lemma; reduction of the key test case (isthmus = loop
saddle) to a deterministic construction. Status: IN PROGRESS (first save, 00:06 UTC).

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
