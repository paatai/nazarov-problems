Curated by Paata Ivanisvili

# SKETCH, target saw-maximal-paths-3 (N210, all dimensions d >= 3); 22 December 2026, started 09:20 PT

Aim: the deterministic re-linking property (R_d) of `saw-maximal-paths-2/constructor_A.md`, Section 8, or a weaker one that suffices for Claim C.

## Ideas
1. Cube, shell cut into hypercubes, "every pairing of an even set of vertices of Q_n can be completed to one cycle by disjoint paths" (perfect matchings: Fink).
   Checked by computer for n = 3, 4 (all even port sets, all pairings: no failure). Proof by splitting works when the free vertices have one colour; the
   two-coloured case is not closed (one obstacle and one free vertex of the same colour, separated by every direction). Vertices of the cube have only one free site. Dropped.
2. Follow the original strands and link neighbouring ones: a long strand can touch all others (star), only one link per layer. Dropped.
3. (MAIN) l1-ball instead of the cube. The layers |x|_1 = m have no edges inside, each strand that touches only the first layer is one site. Ports move inwards along
   private neighbours x -> x - sgn(x_i)e_i, i = index of the largest coordinate; conflicts only near |x_i| = |x_k|. Each conflicting site gets a private staircase of at least three
   sites into its region; disjointness by max-flow with explicit weights (geometric weights, errors e^{-cm}, integrality). On a staircase one valid link or one gap repairs the conflict.
   Then: in two consecutive layers (connected graph of bounded degree) a spanning tree gives >= c N disjoint valid links between N ports. So O(log M) layers suffice.
   No corners, no geometry of strata, works for all d >= 2.

## Outcome (12:20 PT)
Idea 3 works completely: Lemma 2 (re-linking in an l1-ball, every d >= 2) and with it the conjecture for all finite laws with P(max) < p_c^site(Z^d), every d >= 2 (`constructor_A.md`). The property (R_d) for cubes is not proved; it is not needed.
Steps that were tried inside idea 3 and changed:
- explicit chains with a fixed direction for each region, or with a direction chosen by a rule from the set of nearly largest coordinates: collisions where the set changes; for four or more nearly largest coordinates a rule of this kind meets a topological
  obstruction. Replaced by the max-flow argument (weights constant on {0,1}, then geometric; exponentially small errors are absorbed by integrality).
- greedy linking at distance <= r (needs a comparison of metrics in different layers): replaced by the spanning tree of two consecutive layers.
- two disjoint paths to the inserted path at the end (needs 2-connectedness of the layers): replaced by the inner component, whose ends retreat along two free rays.
Side result of idea 1 (computer, not used): every even set P of vertices of Q_n, n <= 4, and every pairing of P admit disjoint paths in Q_n that join P in pairs and close the pairing to one cycle (`code_A/hypercube_linking.cpp`).
For n >= 5 this was not proved (an induction by splitting seems to work if the vertices outside P have one colour of the bipartition; not written out, not claimed).

