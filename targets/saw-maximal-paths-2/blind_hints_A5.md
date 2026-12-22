Curated by Paata Ivanisvili

# Hints of level 2 for the blind reconstruction of part 5 (N210, high dimension at and above the critical value)
To be read only after an attempt with `blind_statements_A5.md` alone. No proofs here; only the main idea and the order of the lemmas.

## Main idea
Statement M: as in part 4 (second fillings with the same end points, exact surgery, multi-valued map in boxes with given end points), but the surgery replaces one step (u,v) of the path by a passage through a small set U which has no contact with the rest of the path.
Statement P: a step has 2(d-1) orthogonal directions. In each direction try the same planar room of 20 sites. The room and its neighbours have about 40d sites, so a direction is free of open sites with probability at least d^{-1/4} if p <= c log d / d with small c. The directions are almost independent.

## Order of the lemmas
1. Maximal paths have at most eps n closed sites (thin an almost open path for p' > p, p' -> p; concentration).
2. The end pays: linearly many boxes with a second filling of at least the same size give exponentially many maximal paths.
3. Exact surgery at one step: a competitor uses U completely or not at all; map it back by putting in the step (u,v). Then the multi-valued map; the constant does not depend on the size of the boxes in which one optimises.
4. The room: neck 2 x 2 and chamber 4 x 4 in the plane of the step and the direction; two passages through all 20 sites.
5. A step is blocked in all directions with probability at most 2 exp(-d^{1/2}): two directions share only the sites a e + eps + eps'; use about 1/(16p) directions, so that few of them see an open shared site.
6. If a path that crosses b* has no place, all its steps in the inner part are blocked. Choose a chain of sites of the path at mutual l^1-distance at least 19 (always continue after the last visit to the ball around the last chosen site). At most (2d)^{19} choices per link.
7. End as in part 4, Section 7: partition with few crossings, number of data, order of the constants pi, M, K, eps, n.
