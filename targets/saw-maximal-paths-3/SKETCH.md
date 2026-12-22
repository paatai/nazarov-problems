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
