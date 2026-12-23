Curated by Paata Ivanisvili

# N210, d >= 3, p_c <= P(max) < 1-q_0(d): what exactly is missing, and why small theta(p) is not enough by itself

Constructor A, 22 December 2026, 13:05 PT. Notation of `constructor_A2.md` (A2). No theorem for this range.

**1. Reduction [proved].** Let d >= 2, let the law of w_0 be finite, p = P(w_0 = max) in [p_c^site(Z^d),1); "open" means w = max. Consider
**(Pl)** For every pi > 0 there is M such that, with probability >= 1-pi, the open/closed configuration in b* has this property: for every box Q containing b*, every configuration outside b*, and every path s without ends in Q that visits b, is open in Q and whose strands in Q are the unique longest open filling of L_Q(s), these strands have a place in b*.
*If (Pl) holds, the conjecture holds for this law.*
*Proof.* Lemma 2.1 of `saw-maximal-paths-2/constructor_A_part4.md` holds in every dimension, with the same proof (S14' for all p' > p_c, and the concentration estimate 3.3 of part 1, are available for all d): for every eps > 0, outside an event of probability e^{-cn}, every maximal path has at most eps n closed sites. Lemma 3.1 of A2 holds for maximal paths s and boxes in which s is open: one adds g sites of maximal weight and
removes the last g sites, so the weight does not decrease. Now Section 7 of A2 applies to all maximal paths, with (Pl) in place of Lemma 6.2; at most eps n boxes of V_K contain a closed site of s, they are added to the two boxes with ends, and eps = rho = 1/(40K^d). Lemmas 4.1 and 4.2 hold for all p in (0,1). []
So, if the case P(max) < p_c (`targets/saw-maximal-paths-3`) is confirmed, (Pl) for d >= 3 and p_c <= p < 1-q_0(d) is all that is left of N210.

**2. One flat minimum is enough [proved].** (Pl) follows if s has a site y with B(y,9) in b* that minimises x_i+|x-y-(x_i-y_i)e_i|_1/4, or -x_i+|x-y-(x_i-y_i)e_i|_1/4, over the sites x of s in B(y,9), for some i (proof of Lemma 5.2 of A2). Two touching points that are close along s are not needed: a flat minimum has a path neighbour beside it.

**3. Small density does not give a flat minimum [exact example, `code_A/sheet_example.py`].** In Z^3 there is a path that visits all sites with x_1+x_2+x_3 in {0,1} in a large region. In its inner part no site is a flat minimum in any of the 6 directions, and every free site next to it has three neighbours on the path. Its share of the sites of a cube of side R is O(1/R). So the count of touching points around an empty ball does not lead to a place: at every touching point
the first site of a corridor touches three sites of s, in general on different strands. This is an obstruction to the argument, not to (Pl): in a random environment with p < 1 such a sheet is interrupted by closed sites. To use this one has to compare the number of possible sheets with the probability that they are open; not done.

**4. Contacts and exactness [sketch].** If the first site c' of the corridor touches other strands, one can give the corridor a very large length; then every new longest filling uses it. But it may enter the corridor from another strand and differ from the old filling far away; then the places cannot be recovered, and Lemma 4.2 (iii) of A2 fails. Resampling with concentration (part 1) does not need recovery, but for given link sets the longest open filling is not a Lipschitz function (it may not exist after one change), so the
concentration estimate is not available.

**5. What I would try next.** (a) Small p: Peierls count for paths without flat minimum in b*; from each of their sites there are chains of steps of size <= 9 inside s that go down in each of the 6 (2d) directions. (b) p > p_c: use that a unique longest filling has no long detour through the free part of the infinite cluster, so two sites of s that are joined to it by disjoint paths are far apart along s.
