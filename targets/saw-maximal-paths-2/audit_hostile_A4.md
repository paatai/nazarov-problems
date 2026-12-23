Curated by Paata Ivanisvili

# Hostile audit A4: N210, part 4 (the plane, P(max) = p_c^site(Z^2))

22 December 2026, PT. First version 12:43 (its head said 12:46); this is the final version, 12:53. Audited: `constructor_A_part4.md`, md5 87353f72cd738fde4072f773f58c72aa (unchanged at the end). Read for it: `blind_statements_A4.md` (named in the task), parts 1 to 3, the record of the bound S14'. No other blind file was opened.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| **I**: d = 2, P(max) = p_c^site(Z^2): P(N_n <= 2^{delta n}) <= e^{-delta n} for all large n | **VALID WITH FIXES**: F1 repairs one sentence in the proof of Lemma 6.1; F2, F3 are a reference and a short proof |
| **J**: the conjecture in the plane for every law with finite support | **VALID**, given parts 1 and 3 and Claim I with F1. Constant laws: N_n is the number of all paths, at least 2^{n-1}. Otherwise 0 < P(max) < 1, and one of the three parts applies |
| **K**: Lemma 4.1 (exact surgery), Lemma 5.1 (entrances) | **VALID** |
| Lemmas 2.1, 3.1, 4.2, Section 7 | **VALID** |

*Quantifiers.* delta and n_0 depend only on the law, as in the problem. No constant is uniform near p_c, and none has to be.

## 2. Fixes

- **F1 (Lemma 6.1, Step 3, the room D). A gap in the text, repaired by one sentence.** The text asks for "a straight piece of 12 sites that belongs to an edge of the tree and has distance >= 20 from u and u'". This is not enough. Before it reaches u, the path from c can run parallel to Gamma at distance 2 without having a neighbour on Gamma, and D (two more rows on each side) then contains sites of this path. Then D has more than two neighbours in the rest of U, and the description of the passages fails. Explicit example: `room_conflict_example.py` (s a hairpin with tip y = (0,0), xi = (80,60), rho = 100; the piece has distance 24 from u, and D contains 5 sites of lambda). Moreover "five of its inner sites" may lie next to the end of the piece, where Gamma can turn; this happens often in the tests.
  *New text:* "On the arc choose a straight piece of 12 sites that belongs to an edge of the tree and has distance >= 110 from xi and xi' (R is large, and only boundedly many sites of Gamma are closer), and let D be the 5 x 5 square whose middle row consists of the sites number 4 to 8 of this piece." The two connecting paths lie within distance 101 of xi and xi', so D is not next to them; other parts of Gamma have distance >= 3 from D. Nothing else changes.
- **F2 (Section 6, a(t) <= Ct^{-eta}).** Precise reference for site percolation on Z^2: H. Kesten, *Scaling relations for 2D-percolation*, Comm. Math. Phys. 109 (1987), 109-156, (2.15) to (2.19): at p_c circuits of closed sites on the matching graph (Z^2 with diagonals) surround the inner square of an annulus with probability bounded below. A self-contained proof of the crossing estimate: X. Zeng, arXiv:1309.2273, Theorem 1.1.
- **F3 (Step 1, dX is connected with diagonals).** The component X can be infinite, while the cited lemmas are usually stated for finite sets. In the plane: X and its complement are connected, so the lattice edges between them are crossed by one simple closed curve on the dual lattice (a bond of a planar graph is a cycle of the dual graph). Two successive edges of this curve are sides of one unit square, so their end points in X are equal or neighbours with diagonals.

## 3. The attacks

1. **Lemma 2.1.** S14' is used for the indicator of {U_x <= p'}, p' > p_c, which percolates; with m = n^{1/2} the exceptional probability tends to 0. Given this set the path is fixed, and its p'-open sites are open independently with probability p/p'. So liminf EM_n/n >= p/p' for every p' > p_c, and EM_n/n -> 1. The concentration bound of part 1 (one-sided, exponent proportional to n) gives the rest. This is the argument that I had noted in Section 4 of `audit_hostile_A3.md`, by another route.
2. **Lemma 3.1.** At most K^2m' <= m/2 boxes meet the last K^2m' sites. The total gain g is at most K^2m', so only sites of this last part are removed, each of weight at most 1. The boxes in A can be read off from the result. Fillings of the same size (g = 0) are included.
3. **Lemma 4.1.** (a) After the surgery the open sites next to U are exactly tau_i and tau_j: by (4.1) the other sites of r next to U lie in the segment, which is closed as well. No other site of r is closed. (b) The end points of the link set are ends of the paths of r, so they are never closed; a pair {x,x} is a path without an index pair i < j. (c) A competitor t can visit U only once: a second visit would need tau_i and tau_j again. (d) The map t -> t' uses only sites that were open before. Nothing is assumed on t outside the squares; uniqueness of r is used once, for |t'| = |r|. (e) Several places in one box Q, also on the same strand, are independent, because U, its neighbours and the segment lie in disjoint squares.
4. **Lemma 4.2.** The original configuration is not recovered uniquely, and this is not needed: at most C'^m pairs (w,S) lead to the same w'. From w' one reads off all longest fillings, hence the steps that lie in some but not in all of them; every place in S produces such steps inside its square and there are no others, because r_a was the unique longest filling for w. This gives the squares up to the factor (81*2^{81})^m; inside them all configurations are allowed. The choice of N places for w is a fixed function on a finite space. The constants contain M and p only. The map changes only open/closed, so laws with several values cause no problem.
5. **Lemma 5.1.** All cases checked by hand and, for all positions of xi with 100 <= rho < 160, by an exact computation. Ties (other sites of s at the same distance rho) are allowed: only sites at distance < rho are called free. Small b is harmless, because a - b >= 2 then.
6. **Lemma 6.1.** Step 1: the number of squares is sufficient (for M >= 100R there are at least 0.104 M^2/R^2 disjoint squares of side 6R+1); the sites of s found there lie in Z_M, because s is open until it leaves b*, at distance >= 2M. Step 2: (6.2) is used at xi_0, which depends on s; therefore it is required for all x in b*, and M is only a power of R. The index sets of length R/4 exist, because s leaves b* far away. Step 3 is correct with F1. (4.1): c touches s in s_i and possibly s_{i+2}, c' in s_j and possibly s_{j-2}; both extra sites are in the segment since j-i >= 198. (Pl) depends on b* only, although (6.1) does not.
7. **Section 7.** Order: pi, M, K, eps = rho, n. c_M is fixed before K, and the entropy of the data per site is C(M/K)log K. The link sets are sets of pairs of boundary sites, because the boxes in V'' contain no end of s. Boxes with an end or a closed site of s are at most eps n+2 and are discarded; eps is chosen after K.

## 4. Tests (evidence only, except for the second one; own programs in `code_audit_A4/`, outputs in `outputs.txt`)

- `surgery_check.cpp` (Lemma 4.1 by brute force): random configurations and link sets with 1 to 3 pairs in boxes from 6 x 6 to 12 x 5; all open fillings are enumerated before and after the surgery. The lemma is confirmed for 9370 single surgeries and 146 pairs of surgeries, no failure. Controls (the prediction must fail sometimes): one more contact of U with r outside the segment, 5998 failures in 8732 cases; r not unique, 5923 in 9216; the neighbours of U not closed, 8806 in 9287.
- `touching_check.py` (Lemma 5.1): complete check, in integers, of the geometric facts for all xi with 100 <= rho < 160, in particular for the 77 positions (up to symmetry) with rho < 101 that are used.
- `corridor_check.cpp` (Lemma 6.1, Steps 1 and 3): shortest and depth-first open paths across critical configurations; the whole construction with my own version of Lemma 5.1, checked site by site. With the rule of F1 all 2119 corridors are correct: Gamma is one induced cycle, C is an induced path, U touches s only as in (4.1), D has exactly two neighbours in U. The inner boundaries of all 63 components of F are connected with diagonals. With the rule of the text, a room that touches another part of U was allowed in every one of the 2119 cases, and in 17 cases also with the five sites in the middle of the piece.
- `room_conflict_example.py`: the example for F1.
- *Not testable:* the count in Step 2 (two touching sites within R/4 steps) is asymptotic; it needs R^2/2000 to be larger than the number of sites of s at scale R.

## 5. Novelty and wording

NEW AS FAR AS I CAN TELL. Today's searches for part 3 (eight arXiv queries, two web searches) also cover this case; nothing on maximal or longest self-avoiding paths at the critical value. The multi-valued map is the method of the source. Sections 9.2 and 9.3 of the constructor's file (p slightly above p_c; d >= 3) are remarks and should not be recorded as results.

*Accepted wording for the sheet.* "Let d = 2 and let omega_0 take finitely many values. Then there are delta > 0 and n_0, depending on the law of omega_0, with P(|Pi_max^(n)| <= 2^{delta n}) <= e^{-delta n} for all n >= n_0." So the conjecture is settled in the plane for all laws. Open: every law that is not constant in dimension d >= 3, and the point-to-point version. The status of the problem stays partial, because the question is asked for all d >= 2.
