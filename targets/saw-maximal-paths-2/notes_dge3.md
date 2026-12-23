Curated by Paata Ivanisvili

# Notes on d >= 3 for the constructors of saw-maximal-paths-3 and saw-maximal-paths-4 (09:25 PT, 22 December 2026)
Nothing here is proved unless it is said so. It completes the two sections on d >= 3 in SKETCH.md.

## 0. One remark for both
Prove the re-linking property with a boundary layer of thickness t = O(1) (independent of K), and for domains made of blocks, not only for cubes. For part 1 a layer of thickness eta_0 K is enough, but for (Sat) all
sites that are used must be open, and open layers of constant thickness are what the contour argument gives when q is small. Both versions are needed for (Sat): domain inside (all strands full) and domain
outside (two half strands with one port each). Then Sections 2, 5, 6, 7 of part 2 carry over almost word for word, with the filling lemma of Section 3 below.

## 1. Re-linking, d >= 3: pieces, ports, valid pairs
- Cut every strand of s in the cube; what remains outside are pieces. Each piece has two ports on the boundary, except the first and the last piece, which have one. A link between two ports is *valid* if they belong to
  different pieces. If one only ever uses valid links, no cycle is closed, so no mergers are needed. (After a link two pieces become one piece, again with at most two ports.)
- Of three consecutive ports a, b, c on a line at least one of (a,b), (b,c) is valid. Greedy along a line a_1, a_2, ...: link (a_i,a_{i+1}) if valid (go on with i+2); otherwise leave a_i, link (a_{i+1},a_{i+2}) (go on with
  i+3). At most about one third of the ports remains; the segments next to a remaining port are free. Then the remaining strands go one layer inward, and one repeats, until only two ports remain.
- Interior of the faces: every site has its own inward neighbour, so this works. Problem: strata of codimension >= 2, where the inward neighbours of different boundary sites coincide.
- Attempt: (0) follow the ORIGINAL strands in N_1 = boundary sites on strata of codimension >= 2 or adjacent to them, until they leave N_1; strands that stay in N_1 are kept (as in d = 2). (1) Greedy linking on the plates
  [2,K-3]^{d-1} of the faces, then one step inward. (2) Now the ports sit on the boundary of the cube with side K-2, dense only on its strata of codimension >= 2, sparse on its faces. Go from the highest codimension
  down: greedy along the lines of the stratum; a remaining port of codimension k links with, or moves to, one of its k neighbours of codimension k-1 (at most one forbidden partner). For d = 3 the only conflicts that I
  could not exclude by hand are at the 8 vertices (hexagon c^1,c^2,c^3,x^1,x^2,x^3 around a vertex) and single-site strands on the edge lines. For d = 3 a finite computer check at a vertex block (as Lemma 5.5 of part 1)
  looks possible.

## 2. Re-linking by hypercubes (promising for all d)
Tile the cube by translates of {0,1}^d. All ports lie in the boundary tiles. Wanted finite statement:
(H_d) For every set P of vertices of {0,1}^d with |P| even and every perfect matching M of the complete graph on P there are disjoint paths in {0,1}^d with set of end points P, inducing the matching M' on P, such that M u M' is one cycle.
For P = all vertices this is a theorem of J. Fink (J. Combin. Theory Ser. B 97 (2007), 1074-1076; every perfect matching of the complete graph on the vertices of the hypercube extends to a Hamiltonian cycle by edges of the hypercube).
For general P: if the complement of P can be paired by edges of the hypercube, add these edges to M and apply Fink's theorem. For the other sets one needs an induction on d in the style of Fink. d = 2 is trivial; d = 3 and 4 can be checked by computer (not done).
Use: treat the tiles one after the other. In a tile with ports P, some pieces have both ends in P, the others lead elsewhere; pair the latter ones arbitrarily (virtual pairs) and apply (H_d). After removal of the virtual pairs no cycle is
closed if there is at least one virtual pair. If there is none, leave one link open, move its two ends inward and use them as ports of the next layer. If |P| is odd, one port moves inward. Kept strands inside a tile are forbidden sites; this has to be built into (H_d).

## 3. (Sat), d >= 3, q small: filling lemma in every dimension [proved here]
Bumps and free turns as in part 2 (they live in 2-planes). In d = 2 a vacancy (open, no closed neighbour, not in s, next to s) has all four neighbours in s. In d >= 3 this is false, and a vacancy may be next to an
empty region, so the argument of Lemma 3.3 of part 2 does not carry over. Replacement:

**Lemma (no large empty balls).** For every d >= 2 there are r_d < R_d such that the following is impossible: s is a path, B an open Euclidean ball of radius >= r_d without sites of s, y in s at distance <= 1 from B, all sites at distance <= R_d from y are
open, and at distance <= R_d from y there is no end of s and no support of a bump or free turn of s.
*Proof.* Otherwise a limit (translate y to 0, let the radius tend to infinity) gives a non-empty family s of disjoint bi-infinite paths in Z^d, all sites open, without bumps and free turns, and a vector l != 0 with sup_s l < infinity; after another limit
the supremum is attained, say max_s l = 0; by reflections l_i >= 0. Let M = max l_i, I = {i : l_i = M}, S_0 = {y in s : l(y) = 0}. Let y in S_0 and let (y,y+g) be a step of s. If i in I and g is orthogonal to e_i, then y+e_i is not in s (l = M > 0), so y+g+e_i is in s
(no bump), so l(g) <= -M, so g = -e_j with j in I, j != i. Since the two values of g are different and y+e_i is not in s, |I| = 1 is impossible, and for |I| >= 2 every g is orthogonal to some e_i, i in I. So both path neighbours of y have the form w = y-e_j, j in I. Let W be the set of all these w.
(1) w in W is path neighbour of only one site w+e_i, i in I: if w+e_i and w+e_j were path neighbours, the opposite corner w+e_i+e_j has l = M > 0, a free turn. (2) For w = y-e_j in W all sites w+e_i, i in I, are in S_0 (no bump at the step (y,w) in direction e_i). By (1), 2|S_0 cap B_n| <= |W cap B_{n+1}|;
by (2), |I||W cap B_{n+1}| <= |I||S_0 cap B_{n+2}|. So |S_0 cap B_{n+2}| >= 2|S_0 cap B_n| for all n, which contradicts the polynomial growth of Z^d. []

Use: let good blocks be cubes of a side L >> R_d with all sites open around them. If s meets the neighbourhood of a connected set of good blocks and has no bump, free turn or end near it, then every ball of radius r_d+1 in this set contains a site of s: move an empty ball
through the good blocks until it touches s. So |s cap Q| >= c_d K^d in a typical K-cube that s crosses. This replaces Lemma 3.3 of part 2; in Lemma 5.5/5.6 one then needs adjusters whose minimal density is smaller than c_d.

## 4. Sparse laws, every d >= 3 (alternative to (R_d))
P(w_0 != min) small. Keep the sites of positive weight z_1,...,z_m of a maximal path in their order and choose the segments between them anew, at random among shortest paths; two such segments with typical length xi meet with probability of
order xi^{2-d}, so the Lovasz local lemma should give exponentially many disjoint choices. Weight does not decrease and the length does not increase. Difficulty: positive sites at small distance from each other (keep the old path near them), and
the additional free sites needed to restore the length n.

## 5. Exact surgery in d >= 3 (12:32 PT; see constructor_A_part4.md)
- Lemmas 3.1, 4.1 and 4.2 of part 4 (second fillings, exact surgery, multi-valued map in boxes with given link sets) work for OPEN paths in every dimension and need no re-linking. So for (Sat) it is enough that, up to probability e^{-cn}, every open n-path has linearly many places
  or linearly many boxes with a second filling. A place is a segment s(i..j) of bounded length and a longer corridor from s_i to s_j without contact to the rest of s, with one symmetric room. So only crowded paths are a problem.
- **Entrances without contact, every d >= 2 [proved].** Let B be a set of sites, x^0 a point, 0 < e < 1, f(x) = x_1+e*sum_{k>=2}|x_k-x^0_k|, and y a site of s in B with minimal f(y). Then c = y-e_1 and all neighbours of c except y have f < f(y); so those which lie in B are not in s: c is an entrance to y
  whose only neighbour in s is y (if c and its neighbours are in B). Proof: f(y-2e_1) = f(y)-2, f(y-e_1+-e_k) <= f(y)-1+e. (Touching with a flat cone instead of a ball; the diagonal contacts of Lemma 5.1 do not occur.) The same with any other coordinate direction.
- Missing in d >= 3: two such entrances on the same strand at bounded distance along s that are connected through free space. If the sites on long open paths are sparse, count: touching sites against the number of strands in a box. For p close to 1 the paths may be dense; there Section 3 of these notes says where free places must exist.
