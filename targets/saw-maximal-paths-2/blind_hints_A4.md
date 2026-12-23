Curated by Paata Ivanisvili

# Hints of level 2 for the blind reconstruction of part 4 (N210, the critical case in the plane)
To be read only after an attempt with `blind_statements_A4.md` alone. No proofs here; only the main idea and the order of the lemmas.

## Main idea
At p_c maximal paths are open in most boxes, and the sites on long open paths have density 0. So next to the path there is free space, and a short segment of the path can be replaced by a longer corridor that touches the rest of the path only at its two ends and contains a symmetric room (two longest passages). This surgery is exactly local: a competitor uses the corridor completely or not at all, and is mapped back
by putting in the old segment. So one knows all optimal fillings after the surgery, and a multi-valued map (many possible places, few preimages) shows that a unique optimal filling with many places has probability e^{-cN}. The constant does not depend on the size K of the boxes in which the optimisation is made, while the number of the boundary data is only e^{C n (M/K) log K}.

## Order of the lemmas
1. (I1) lim E max / n = 1 at p_c: thin a path that is almost open for a slightly larger parameter. Then concentration.
2. (The end pays.) In a box in which s is open, a second open filling of the same pairs with at least the same size gives a second maximal path. Linearly many such boxes give exponentially many paths.
3. (K1), then the multi-valued map for a union of boxes with given link sets. Recover the places from the steps in which the longest fillings differ.
4. (K2) Elementary computation with the nearest site; the only delicate case is a diagonal staircase, where the second neighbour of c is s_{m+2} or s_{m-2}.
5. (K3) Take the points at distance >= 100 from s and a component of this set with a long boundary (otherwise s would be too dense at a large scale). Walk along the boundary over a distance R: there are cR nearest sites far from each other. If no two of them were close along s, s would have cR^2 sites in a box of side 4R. Join two that are close along s by a long corridor in the free tube along the boundary
   (contour of a tree of boxes of side 20); use K2 with sign + at one end and sign - at the other.
6. (End.) Choose a partition into K-boxes (unions of M-boxes) with few crossings by averaging; count the data; order of the constants: pi, M, K, eps, n.
