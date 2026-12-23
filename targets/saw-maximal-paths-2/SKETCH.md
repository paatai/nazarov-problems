Curated by Paata Ivanisvili

# N210, second attack (non-directed case): SKETCH

Started 22:24 PT, 21 December 2026; interrupted by technical errors; resumed 06:00 PT, 22 December 2026.
Main problem: N210 (the only one of the task).

## Read so far
- Rules, sheet N210, audit record `targets/saw-maximal-paths/AUDIT.md`, sweep block (catalog/recheck/sweep2_F.md, N210 and lead L9).
- Source (Duminil-Copin, Kesten, Nazarov, Peres, Sidoravicius, arXiv:1801.05777): full proof.
- Jacquet, arXiv:2204.02021: Theorem 1.4 and the sketch of its proof.

## Differences from the directed and from the first-passage case
1. Fixed number of sites n: a local change of the path must keep the number of sites.
2. A sub-path of a maximal path is maximal only among paths with the same end points, the same number of sites, and avoiding the rest.
3. After a local change of the weights the new maximal path may visit a completely different region (no localisation).

## Ideas
- I1. Multi-valued map with a surgery that forces every new maximal path to be a local modification of an old one: FAILS as in the first
  attack (paths that use the raised sites in a different order).
- I2 (MAIN IDEA). **Penalised maximum + concentration + resampling of ONE box.** Fix disjoint boxes B of side K. For a path s let
  X(s) = number of boxes B in which s is flexible (another filling of B with the same outside part, the same number of sites and the same
  weight). Lemma (known, entropy or induction): if every maximal path has X >= k then there are >= 2^k maximal paths.
  For h > 0 put M^{-h} = max_s [W_s - h X(s)]. Both M and M^{-h} are Lipschitz and certified by O(n) sites, so they are concentrated on the
  scale e^{-c t^2/n} (Talagrand). If some maximal path has X < rho n, then M^{-h} > M - h rho n. So
      E[M - M^{-h}] >= 2 h rho n   ==>   P(some maximal path has X < rho n) <= e^{-cn}.
  And M - M^{-h} >= h X(s) for a penalised maximiser s. So one needs only E[X(s)] >= 2 rho n for ONE penalised maximiser, an estimate in
  expectation. It follows by resampling one box at a time: if the new weights in B raise W_s by the largest amount possible for any path (up to
  h), then EVERY new penalised maximiser must collect that gain in B, whatever it does elsewhere. No locality is needed.
  What remains is a deterministic gadget problem: given the trace of a path in B, find weights in B such that every path whose gain in B is
  at least gain(s) - h is flexible in B.
- I3. Opposite direction: laws for which the maximal path is unique with probability at least e^{-o(n)} (confined regions, frozen patterns).
- I4. High dimension or a restricted model.

## State after the long thinking session (I2 works when the top value does not percolate)
Target theorem A: for every d >= 2 and every finite law with P(omega_0 = max) < p_c^site(Z^d) the conjecture holds (P(N_n <= 2^{delta n}) <= e^{-delta n}).
Scheme (0 = min, 1 = max, mu = lim E M_n / n):
1. mu < 1 iff the top value does not percolate (p < p_c: exponential decay of cluster size + BK inequality).
2. Lagrangian instead of the fixed length: Lambda(k) = mu k + eps|k - n0| (slopes mu -+ eps inside (0,1)); L^h = max over ALL self-avoiding paths
   from 0 (any length) of W - Lambda(|s|) - h X(s). E L^0 = o(n0), L^0 - L^h >= h X(s^h), and M^h_{n0} <= L^h + mu n0. Hence
   E X(s^h) >= c n0  ==>  E M^h_{n0} <= E M_{n0} - h c n0/2  ==>  (Talagrand) P(some maximal path of length n0 has X < c' n0) <= e^{-c'' n0}.
   So the length constraint disappears: a local change may change the number of sites, at a price per site strictly between 0 and 1.
3. Clearing lemma (2-opt moves): in a box Q any path can be re-linked so that it keeps everything outside Q and uses only O(K^{d-1}) sites near the
   boundary of Q; the outside pieces are re-ordered and reversed. Then a long "highway" H of ones in a sea of zeros is inserted.
4. H carries many symmetric cores (a fork, invariant under a reflection that fixes entry and exit). A path that maximises W - Lambda - hX and
   visits Q must cross some core cleanly (else clear Q and insert the whole of H: strict gain, since a missed one costs 1 - price and a wasted zero costs the
   price). Reflection of the core gives another path of the same length and weight: flexible.
5. Resampling of one box Q: linear number of boxes for which the highway forces a visit. So E X(s^h) >= c n0.
Not covered: p >= p_c (saturated case, (Sat)); there the price per site is 1 and nothing can be forced.

## 22 Dec, morning: comparison with the second reader (catalog/recheck/reverse_audit_3.md, N210)
Same functional (X = number of boxes with a second filling, M_n^h, concentration, one resampled box). Two differences:
- the average over n is replaced by the Lagrangian Lambda(k) = mu k + eps|k - n|, so every n is reached directly and the price per site is
  strictly between 0 and 1 for every local change;
- the missing statement (V) (empty blocks along the path) is not needed: a deterministic CLEARING LEMMA re-links the pieces of the path outside
  a box Q inside a thin boundary layer of Q (cost O(K^{d-1}) sites), for an arbitrary path, dense or not.
Clearing lemma in d = 2: ports on the boundary ring in cyclic order, neighbours linked along ring 1 (around the corners as well), components merged by
2-opt moves along ring 2. In d >= 3 the edges of the cube need more care (inward neighbours of ports next to an edge collide).
Decision: write d = 2 completely first (all finite laws with P(top value) < p_c^site(Z^2), e.g. the fair coin); then d >= 3.

## d = 2: all steps found (to be written in constructor_A.md)
- Re-linking lemma (deterministic): Q square of side K, 0 not in Q, D = sites of Q at distance >= 6 from the complement. If a SAW s from 0 visits D,
  there are neighbours e1, e2 on the boundary ring of D such that for EVERY SAW z inside D from e1 to e2 there is a SAW s^z from 0 with
  s^z \ Q = s \ Q and s^z cap D = z. (Ports on ring 1 in cyclic order; neighbours linked on ring 1; components merged by 2-opt along ring 2; strands
  inside the corner sets {c,p,q,d}, {c,p,a}, {c,q,b} are kept; a corner conflict a,p,q,b all ports is impossible. The routing in the 6x6 corner blocks
  is a finite check.)
- Gadget: long path H of ones in D, zeros elsewhere in Q, H runs through J ~ K^2/100 full 5x5 blocks from the middle of the left side to the middle of the
  right side. A maximiser of W - Lambda - hX that visits D misses at most C K / l0 ones of H and wastes at most C K / l0 zeros (compare with s^z,
  z = H plus O(K) sites). So one 5x5 block is crossed cleanly; its mirror image is a second path of the same length and weight.
- X counts ALL translates of the box (weight h = eps/(100 K^2)), so no path can hide in the corridors between boxes of one partition.
- Boxes that force a visit: W_Q(s) - mu |s cap Q| <= beta K^2 and s visits D; there are >= c n of them by averaging.
- d >= 3: only the re-linking lemma is missing (convex edges of the cube).

## After the first result (07:42 PT): two continuations
(A) (R_d), d >= 3. Tried: ring scheme in 2-dimensional slices (fails on the faces x_3 = 0, K-1), spindle-shaped regions (tips), keeping the strands with ports
   near edges (they can fill the layers near a face, "parallel" case), lines perpendicular to the edges with linked corner pairs (works along straight edges; the points where
   three faces meet stay open). No proof yet.
(B) (Sat) in the plane for p close to 1. NEW ROUTE:
   1. "Robustly flexible" box: for every way in which the pieces outside are joined there is a second filling with the same number of open sites. Then modifications in
      disjoint boxes can be made one after the other, so N_n >= 2^{number of disjoint robustly flexible boxes}, also when the order of the pieces changes.
   2. If an open path s with n sites leaves slack >= C K in a K-box that has a circuit of fully open blocks near its boundary, the re-linking lemma along this circuit gives robust
      flexibility (choose the length of the inserted path). So a path with few flexible boxes is nearly as long as possible in the union R of the boxes that it visits.
   3. For nearly longest paths in R (value +1 for an open site, -(A-1) for a closed one, no length constraint) the resampling argument of constructor_A.md works, because a box
      made of large open rooms has a higher density than the typical maximal density lambda_p < 1. So all nearly longest paths have linearly many flexible boxes.
   4. Union bound over R at scale K (e^{C|R|/K^2} regions), errors C/K + eps(K) smaller than the constant of step 3.
   With the verified equivalence (conjecture <=> (Sat) if the top value percolates) this would give the conjecture for all planar laws with P(max) >= p_0.

## (Sat) in the plane for p close to 1: all steps found (to be written in constructor_A_part2.md)
Every open path s with n sites has (outside an event of probability e^{-cn}) linearly many places of one of four types: bump (+2 open sites; the end of the
path pays), free turn, flexible K_0-box, free region (re-linking with the same number of sites, robust under changes elsewhere).
- S2 fill lemma: without bumps and free turns, a free open site next to s with no closed neighbour has all four neighbours in s. So in a typical 3K-box s fills the
  giant component of the complement of Z^+ (closed sites and their neighbours): |s cap Q| >= 0.65 K^2.
- S3: regions R, R' made of 40-blocks whose boundary blocks are good (3b x 3b open); re-linking inside R along dR and, for a longest trace, outside R' along dR'.
  All lengths between 0.05 K^2 and m(Q) - eps K^2 can be inserted (fully open 1000-squares as adjusters). So slack >= eps K^2 makes R free.
- S4: density lambda of longest traces; gadget of m1 x m1 rooms: lambda^h < lambda.
- S5: counting over the visited K-boxes (animals, atypical boxes <= eps V).

## After part 2 (08:25 PT): what was tried for the rest
- p_c <= P(max) < 1-q_0, plane. For every p < 1 and every d: (a) paths that are geometrically frozen (unique longest filling of their links in most boxes, all sites allowed) are
  excluded by a first-moment bound, because their number is e^{C n log K/K}; (b) isolated bumps and isolated free turns can be created by a surgery that is exactly local
  (close all other neighbours, open y* or the two bump sites), so rigid paths have few places for them. Remaining: crowded paths that are not frozen. There the local surgery can create a longer
  path elsewhere. In part 2 this is solved by filling + re-linking, which needs q small.
- d >= 3, sparse laws: replacing the segments between consecutive sites of positive weight by axis-parallel geodesics gives independent choices when the positive sites are in general
  position. The difficulty is the segments that cross the boundary of the box where one re-routes. Not finished.

## (R_d), d >= 3: new idea (08:50 PT) that avoids mergers
"Valid pair" trick: a piece has only two ends, so among three consecutive ports a, b, c on a line either (a,b) or (b,c) can be linked without closing a cycle. Greedy linking along lines on the boundary leaves at
most about one third of the ports, and next to a remaining port the sites of the line are free. No cycle is ever closed, so no mergers are needed; the remaining strands go one layer deeper and the step is repeated.
Edges of the cube: first follow the ORIGINAL strands inside the zone N_1 (boundary sites at distance <= 1 from the strata of codimension >= 2). Then the plates (rest of the faces) have private inward neighbours, and the
inner cube has ports that are dense only on its strata of codimension >= 2 and sparse on its faces. A port on a stratum has at least two inward neighbours and at most one forbidden partner.
To do: assignment of the remaining strata ports for all d.

## d >= 3 (08:50 PT): two routes
Route 1, (R_d) for all laws with P(max) < p_c: valid pairs + 2-layer shell cut into hypercubes; property "every pairing of an even set of vertices of a hypercube can be completed by disjoint paths to one cycle"
  (for perfect matchings this is Fink's theorem on hypercubes). Faces and straight edges work; vertices of the cube (three or more faces) still need an argument.
Route 2, sparse laws (P(w != min) small), every d >= 3: keep the sites of positive weight z_1,...,z_m of a maximal path in their order and choose the segments between them anew, at random among shortest
  paths. In d >= 3 two such random segments meet with small probability (xi^{2-d}), so the Lovasz local lemma gives a choice without intersections, and in fact exponentially many. Weight does not
  decrease, length does not increase, free sites can be added at an extreme hyperplane. Difficulty: positive sites that are very close to each other (keep the old path near them).

## Part 3, plane, intermediate range: a new route that does not use renormalised blocks (idea stage, not proved)
"Rigid" = in every K-box s is the unique longest open filling of its own links L (ports and pairs on the boundary of the box). Not rigid in many boxes => exponentially many (the end pays).
(1) The number of link data per K-box is e^{CK log K}, so it is enough to show: in a typical K-box (probability -> 1) no rigid s exists; then animals.
(2) Exactly local surgery: replace the strands of s in a K_0-box by mutually isolated corridors with the same links, each at least as long as the old strand, with one symmetric room. Then every longest filling of the new
    environment is a flip of the changed s (map corridors back). Multi-valued map: P <= e^{-cK^2}. Works whenever (density of s) + (number of crossing strands per unit length) < 1. This holds for ALL s if
    p + nu(p) < 1, nu(p) <= p^3 = max flow constant, so for p < 0.682. CANDIDATE THEOREM: (Sat) for all p <= 0.68 (includes p_c).
(3) Crowded systems (p larger): closed sites allowed at price A (concentration), interpolation of two strand systems with the same links by tree-valued height functions (Lipschitz for the metric "number of open sites
    crossed", Robertson-Seymour cut condition), rigid systems have strictly subcritical slope because tight cuts pass through corridors with symmetric rooms (van den Berg-Kesten patterns).

## Part 3 (10:28 PT): BETTER ROUTE, all p > p_c in the plane (to be written in constructor_A_part3.md)
Same scheme as part 2, but the re-linking lemma is replaced by a topological one that needs only "all closed *-clusters in Q have diameter < w" (true for every p > p_c, w = (log K)^2):
- Circuit Gamma (closed *-path) in Q that minimises T(Gamma) + kappa |Q \ Int Gamma|, T = number of open sites on Gamma, kappa = c/w^2. Then the area outside is <= C K w^2 << K^2, and Gamma is locally minimal: a *-path
  gamma inside with at most 5 open sites that cuts off an arc of Gamma has T(gamma) >= T(arc) >= number of ports on the arc.
- Ports = places where s enters Int(Gamma). Outermost open paths between neighbouring ports are automatically disjoint: a common site v would give a cut with T = 1 and at least 2 ports. The same for the outer links of the
  mergers (cost 1 + i_1 + i_2 against at least 2 + i_1 + i_2 ports). Access by Menger. No corners, no computer check.
- "The end pays": a free region needs only a second trace with AT LEAST as many sites; so no filling lemma, no adjusters, no parity.
- lambda^h < lambda: gadget in the deep interior of a K_0-box, the layer near Gamma stays as it is (no condition on corners). lambda > 0 by a contour of a tree of good M-blocks.
- Conclusion as in part 2, Section 7.
p = p_c: not covered (closed *-clusters are critical).

### Structure of part 3 (all p > p_c, plane), state of the design
- Curves ("nooses") that meet the lattice drawing only in sites; T = number of open sites on the curve. Property (NV) of a disc D with boundary curve J: every chord of D with at most 5 open sites has a side whose arc of J has
  at most as many open sites as the chord. Obtained by cutting off (inside version) or filling in (outside version) as long as (NV) fails; T decreases, so the process stops. The shape theorem for T (first passage metric with
  passage time 1 for open and 0 for closed sites, positive time constant for p > p_c) shows that nothing macroscopic is cut off, so J stays near the boundary of the box.
- Linking lemma: in a disc with (NV) all ports can be linked by disjoint open paths near J so that the outside pieces form one path. Outermost paths; a common site would give a chord with fewer open sites than ports.
- z = longest trace in the box, joined to one cycle by the linking lemma for the outside of a slightly smaller curve J'. Two disjoint open paths join it to the links of s.
- Then: a path with |s cap Q| < m(Q) - eps K^2 can be improved in Q (the end pays). Remaining steps as in part 2 (lambda^h < lambda, counting).

### 11:xx PT: all steps of part 3 checked by hand (every p in (p_c,1), plane); now writing constructor_A_part3.md
Key points: J = minimiser of T(J) + (kappa_1/K)|Int J (sym. diff.) S| (S a square at depth 2 theta K resp. 5 theta K); macroscopic bulbs and fjords excluded by the shape theorem + Crofton formula for planar norms; then every
chord with at most 5 open sites has a side with T(arc) <= T(chord). Links = outermost open paths. Access: two disjoint open paths from a top pair {a,b} to an open circuit Omega (degree argument).
Consequence: with part 1 the conjecture holds in the plane for every finite law with P(max) != p_c^site(Z^2).

## P(max) = p_c in the plane (not proved; ideas of 11:32-11:50 PT, 22 December)
- mu = lim M_n/n = 1, and by concentration P(some maximal path has more than eps n sites with w < 1) <= e^{-c(eps) n} for every eps > 0. So in most visited boxes of a fixed size a maximal path is open.
- Part 3 does not work: g = 0, longest traces have density 0 (fractal), the comparison of densities lambda^h < lambda is empty.
- Better: EXACTLY LOCAL SURGERY. Let s(i..j) be a short segment of s; close its interior sites and all sites near it that are not in s, and join s_i to s_j by a new corridor that is not adjacent to any other site of s and has one symmetric
  room and at least as many sites as the segment. Every path t' in the new environment uses the corridor completely or not at all; replacing it by the old segment maps t' back. So the longest fillings of the new environment are exactly
  the two flips of the changed s, and a multi-valued map gives probability e^{-cn} (union bound over the link data at a larger scale K costs only e^{C n log K/K}).
- So one needs in most boxes that s visits one place where s borders on a large region without sites of s in a non-degenerate way. At p_c open paths of large diameter are sparse, so large s-free squares near s exist. If such a square touches s
  in the middle of a side, a step of s with a free side exists: done. Open: s-free regions with diagonal sides formed by the tips of hairpins of different strands (then s is locally dense; dense places do not percolate). A finite analysis
  or a compactness argument seems to be possible.
- The same surgery works for every p as long as s is not crowded; it is not needed for p > p_c (part 3).

## Part 4: P(max) = p_c in the plane. ALL STEPS FOUND (to be written in constructor_A_part4.md)
1. mu(p_c) = 1 (thinning of an almost open path at p' > p_c), so up to e^{-cn} every maximal path has at most eps n sites that are not open.
2. K-boxes in which s is open: s cap Q is a filling of its links L_Q. If it is not the unique longest open filling, the box is improvable (the end pays). So assume uniqueness in most boxes. The number of link data is e^{o(n)} for K large.
3. Exactly local surgery: replace a segment s(i..j) by a longer isolated corridor from s_i to s_j with one symmetric 5 x 5 room; close the neighbours of the corridor and the old segment. Mapping the corridor back shows that the longest
   fillings of the new environment are exactly the flips of the changed s. Multi-valued map: P <= e^{-c n} with c independent of K.
4. Existence of surgery places at p_c: density of the sites on long open paths tends to 0 with the scale. Roll a ball of radius 100 along s (centres in a component X_c of the set of points at distance >= 100 from s). Every touching site s_m has
   for each direction an entrance c next to s_m whose only other neighbour in s can be s_{m+2} (resp. s_{m-2}). Along a piece of length R of the boundary of X_c there are cR touching sites at mutual distance >= 100; if no two of them had index
   distance <= R/4, s would have c R^2 sites in a box of side 4R, too many at p_c. So two touching sites are close along s; join them through the free tube along the boundary (contour of a tree of boxes), length >= R - 70.
Then with parts 1 and 3 the conjecture holds in the plane for every law with finite support.

## Part 5, d >= 3 by exact surgery (13:40 PT): what survives, what fails
- Survives in every d: (1) maximal paths are almost open for P(max) >= p_c; (2) second fillings (the end pays); (3) exact surgery and the multi-valued map; (4) the geometry: if the sites on long open paths have density < c_d at all scales >= t_0, then in most boxes that s visits there are two
  touching sites s_i, s_j of ONE component of the free space, on one strand, with j-i not larger than the length of a corridor in this component (isoperimetric inequality + Vitali covering for the case that all components are small; differential inequality V' >= c V^{(d-1)/d} for the giant component).
- Fails: the entrance. A free site c next to s can be adjacent to several strands. In d = 2 the second contact is s_{i+-2} on the same strand. In d >= 3 there are periodic systems of strands for which EVERY entrance touches two different strands: zigzags in the two layers x_1+x_2+x_3 in {1,2} (honeycomb lattice).
  Walls of this type can form a foam (rhombic dodecahedra, octahedra) of arbitrarily small density. So no deterministic lemma with "small density" as the only hypothesis can give clean entrances.
- Good: contacts of c with s_i and s_k on the SAME strand are harmless if the two entrances have non-nested contact intervals (corridor from the smaller min to the larger max).

## Part 5 (13:55 PT): THEOREM IN HIGH DIMENSION, p_c <= P(max) <= c log d / d, d >= d_0 (critical value included, no hypothesis on theta(p_c))
- One step (u,v) of s and one direction eps orthogonal to it are enough: planar room U_eps of 20 sites (neck 2 x 2, chamber 4 x 4, two Hamiltonian passages). It is a place if no OPEN site other than u, v is in U_eps or next to it. There are 2(d-1) directions, each is free with probability >= e^{-C d p};
  so a step is blocked in all directions with probability <= 2 exp(-sqrt d) if p <= c log d / d.
- Paths all of whose steps are blocked: chain of sites at mutual l^1-distance >= 19, (2d)^{19} choices per link, against 2d * 2exp(-sqrt d). So a path that crosses b* has a place. Then Sections 2, 3, 4, 7 of part 4 in Z^d.
