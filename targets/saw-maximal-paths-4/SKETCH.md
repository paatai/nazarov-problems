Curated by Paata Ivanisvili

# SKETCH: (Sat) for site percolation in Z^d, d >= 3 (N210, third part of the split)

Constructor A, Tuesday 22 December 2026, 09:21–12:05 PT (thinking), written at 12:05 PT. Main problem: N210 in the form (Sat), d >= 3, p close to 1 first.

## Ideas and how they fail or survive

1. *Copy part 2 (plane) to d >= 3.* Part 2 needs (i) a filling lemma (a path without bumps and free turns fills typical boxes), (ii) re-linking along the boundary of a
   domain R whose boundary layer is open, (iii) the gadget lambda^h < lambda, (iv) counting. (iii) needs only (R_d) for cubes with an open shell; (iv) is dimension free. (ii) is a domain version of (R_d):
   K-cubes always contain closed sites near their boundary when K is large, so R must be a cube with dents. **Can (ii) be done with small fully open cubes only? No** (the scale obstruction, Section 5.3 of the report):
   the slack that one must detect is of the order of lambda - lambda^h, which is exponentially small in q^{-1}, while cubes of side k with an open shell have k <= q^{-1/(d-1)}, and re-linking in such a cube costs a
   fraction 1/k of its volume. So a re-linking lemma for cubes with dents is needed even if (R_d) is known.
2. *Filling lemma in d >= 3.* In the plane every free site next to a crowded path has all four neighbours on the path. In d = 3 this fails: a free site has at least three neighbours on the path (an oriented cycle in the
   graph of orthogonal directions), and there are crowded paths (no bump, no free turn) that leave whole lines of free sites ("tunnels"), with positive density. **Survives as an obstruction** (example in the report, checked by computer).
3. *Entropy of frozen paths* (hint in the sketch of part 2). Paths that are frozen in most K-boxes when all sites are allowed are excluded by a first moment, because their number is e^{Cn log K/K} and they are open with probability p^n. But a
   path can be rigid because closed sites block its alternatives. With K^d q >> 1 almost every box contains closed sites, and with K^d q << 1 the entropy e^{Cn log K/K} beats p^n. **Fails** at both scales. A box with few closed sites that blocks
   all alternatives is a priori cheap (factor K^d q), but the number of traces in such a box is e^{cK^d}. Summing over the trace given the boundary data costs nothing (the open filling is unique), but then one would need that for EVERY boundary
   data the probability of a unique open filling is at most e^{-CK^{d-1} log K}; not proved.
4. *Multi-valued map (open the blocking sites).* Opening is cheap, but the preimages cannot be identified, because the image has many open paths. **Fails** (same reason as in the first attack).
5. *Opposite direction.* Regions with a single Hamiltonian path cost p^{volume}, so they are no counterexample. A counterexample would need closed sites at typical density that leave only e^{o(n)} paths in a region with small boundary; none found.
6. *Unconfined case.* If 0 is joined to a site at chemical distance >= n-1, a geodesic gives an open path with n sites and without shortcuts; for q small such a path has linearly many bumps, by a union bound that works in every dimension.
   **Survives:** Theorem 1 of the report (all d >= 2). The remaining event has probability e^{-cn^{(d-1)/d}}, which gives a weak form of the conjecture in d >= 3.

Decision (12:05 PT): record 6 with complete proofs, the example of 2 and the scale obstruction of 1. No theorem on (Sat) with an exponential rate for confined clusters.
