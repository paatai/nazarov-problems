Curated by Paata Ivanisvili

# Hostile audit A5: `constructor_A_part5.md` (N210, high dimension at and above the critical value)

File audited: `constructor_A_part5.md`, md5 4e770278cc8c14fed9289f22f4add6cc. Read besides it: part 1 (Section 3), part 4 (Section 2), `targets/saw-maximal-paths-4/constructor_A2.md`, `NOTE_A3.md`, the audit record of `targets/saw-maximal-paths` (S14'). No `blind_*` file was opened. First version 14:33 PT, final version 14:39 PT, 22 December 2026. Programs: `code_audit_A5/`.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| **L** (d >= d_0, p_c <= P(max) <= c_1 log d/d: the conjecture holds, critical value included) | **VALID**; one false sentence that is not used (F1) |
| **L'** (the same for open paths) | **VALID**; it holds also for p = p_c (F4) |
| **M** (every d >= 2, p_c <= p < 1: the conjecture follows from (Pl)) | **VALID WITH FIXES (F2).** The implication is proved as stated. But (Pl) is not the property of `NOTE_A3.md`, item 1: it is strictly stronger, and it is false for p close to 1. So in this form Claim M does not reduce the open cases, as Section 7, item 2 says. With the property of the note the same proof works. |

No fatal error. Novelty: NEW AS FAR AS WE CAN TELL (Section 6).

## 2. Required fixes

**F1 (Section 5.1, false sentence).** "A path from u to v with all other sites in U_eps starts with (0,1),(0,2),(0,3) and ends with (1,3),(1,2),(1,1)" is false for exactly two of the 127 passages: (0,1),(1,1) and (0,1),(0,2),(1,2),(1,1). Write "A passage that contains all 20 sites starts with ...". Nothing else changes: no passage has more than 20 sites in U, and the two passages written there have 20, so (4.2) holds.

**F2 (Claim M and Section 5.2: the property).** Call (Pl) the property of the text and (Pl*) the property of the note:
- *(Pl*) for an M-box b: for every box Q that contains b\*, every configuration outside b\*, and every path s without ends in Q that visits b, is open in Q and whose strands in Q are the unique longest open filling of L_Q(s), these strands have a place in b\*.*

The definitions of a place are the same in both files. The properties differ in two points; the text mentions only the first one.
1. (Pl) concerns every path that is open in b\*; (Pl*) only paths whose strands are the unique longest filling of some Q.
2. In (Pl) no *open site of b\** except u, v may be in U or next to U; in (Pl*) no *site of these strands*. Other open sites next to U are allowed there; the surgery closes them.

(Pl) implies (Pl*): the sites of s in Q are open, so a step and a set U as in (Pl) give (4.1).
*(Pl) is false for large p: for every d >= 2 and every M the probability of (Pl) is at most 1/6 if 1-p <= 80^{-25}/(2d+1).* Proof in Section 4. This bound for 1-p is much larger than q_0(d) from `saw-maximal-paths-4`. So the cases that stay open (p up to 1-q_0(d)) contain an interval of p in which the hypothesis of Claim M as stated is false. For d = 3 a simulation indicates this already from about p = 0.84 on.
*Correction:* put (Pl*) in Claim M, and in 6.3 replace the two sentences "For each of them s starts and ends outside b\* ... they have a place in b\*" by "For each of them the strands of s in Q are the unique longest open filling of L_Q(s), because Q is in V''; so by (Pl*) they have a place in b\*." (Pl*) depends only on the configuration in b\*, so 6.1 does not change. Add to 5.2 that (Pl) implies (Pl*); so Lemma 5.2 gives Claims L and L' as before.

**F3 (sheet text).** Say that the interval is not empty for large d, with a reference: H. Kesten, *Asymptotics in high dimensions for percolation*, in: Disorder in Physical Systems, Oxford Univ. Press, 1990, 219-240, Theorem 1: 1/(2d-1) <= p_c^site(Z^d) <= 1/(2d)+O((log log d)^2/(d log d)). It also contains the lower bound used after Lemma 5.2. Say that d_0 is not computed and that the interval is empty with c_1 = 1/400 unless log d > 200.

**F4 (optional).** Claim L' holds for p_c <= p, with the same proof; the lower bound p >= 1/(2d) is all that is used.

## 3. The points of attack

**The place at one step (Sections 4, 5.1).** W_eps(u,v) contains every site different from u, v that is in U or has a neighbour in U. If it has no open site, then U is disjoint from every open path, and no other site of s, on the same strand or on another one, has a neighbour in U. The surgery then only opens the 20 sites of U. The rooms of (u,v) and (v,u) are the same. Lemma 4.1 also holds for general places with open sites beside U; these sites are closed. Its proof is correct: the only open sites outside U_a with a neighbour in U_a are u_a and v_a, also after the other surgeries, since the cubes are disjoint; a second block of t in U_a would close a cycle; every site of t' was open before; so |t'| <= |r| with equality only for r.

**The count (Lemmas 5.1 and 5.2).** Two sets W_eps, W_eps' (eps' not equal to +-eps) have exactly the two common sites u+ae+eps+eps', a = 0, 1; three sets have none (checked for d = 2 to 8 and all directions). Given these sites, the rest of the sets are disjoint, so the events are independent. (e/4)^{1/4} <= e^{-1/11}. (1-p)^{41d} >= d^{-82/400} >= d^{-1/4}. m >= 2d^{3/4} gives both terms <= exp(-d^{1/2}) for d >= 916. "Bad" uses all open sites, not those of s. The chain has steps of l^1-length exactly 19 and mutual distances >= 19, so the j+1 events depend on disjoint balls of radius 9; the number of chains is at most (2d)^{19j} for given x_0. So the factor per link is (2d)^{19} * 2d beta = (2d)^{20} beta, which is <= 1/2 from about d = 54 453 on. J >= M/5 for M >= 145.

**Range of p.** The lower bound p_c >= 1/(2d-1) is correct (first moment). It is used only for m <= d/8, so that there are m directions. The upper bound is used only for d^{-1/4} and for m >= 2d^{3/4}.

**Lemma 2.1 at p = p_c.** S14' is used for p' > p_c only; then p' -> p. No assumption on theta(p_c). Correct for every p in [p_c,1).

**Recovery (Lemma 4.2 (iii)).** Proved for every p in (0,1), every d, and all places in the sense of Section 4, without a further hypothesis: the set of the longest fillings for w' depends on w' only; by Lemma 4.1 the steps that belong to some but not to all of them lie in the sets U u {u,v} of the changed places, and each place has such a step. This gives at most (9^d 2^{9^d})^m sets of boxes, and w and the boxes determine S because the N places were fixed for each w. The constant does not depend on K.

**Section 6.** Order of the constants: pi (depends on d), M, c_M, K, eps = rho, n; there is no circle. Shares of the boxes: 1/8 + 1/16 + 1/16 = 1/4. Each strand in a box of V'' starts after a step between K-boxes, so there are at most 3nM/K strands. The union bound is over the partition, V_K, V'' and the link sets; Omega does not depend on s otherwise. Lemma 3.1: the g sites removed at the end are among the last K^d m' sites, which the chosen boxes do not contain, and each has weight at most 1.

## 4. Proof that (Pl) is false for p close to 1 (this proof is by the auditor)

Call x *full* if x and all its neighbours are open. *If a path s starts and ends outside b\*, visits b and has only full sites in b\*, then (Pl) fails for b.* Otherwise there are a step (u,v) of s and a set U as in (Pl). The site u is in b\* and has a neighbour z in U. z is not u or v, it is in b\*, and it is open because u is full. This contradicts (Pl).
*Such a path exists with probability >= 5/6, for every M, if 1-p <= 80^{-25}/(2d+1).* Fix x_0 in b and a plane H through x_0 parallel to two axes. If there are no two paths of full sites in H from x_0 to the boundary of b\* that are disjoint except for x_0, then x_0 is not full, or by Menger's theorem one site y meets all these paths. In the second case there is a circuit in H (steps to the eight neighbours) around x_0 all of whose sites, except at most one, are not full. There are at most l 8^l circuits with l sites. Among l-1 given sites there are at least (l-1)/25 with mutual maximum distance >= 3, and these are full or not independently of each other.
So the probability that no such path exists is at most (2d+1)(1-p) + sum over l >= 4 of l^2 8^l ((2d+1)(1-p))^{(l-1)/25}, where the summand for l is l choices of the exceptional site times the number of circuits. With ((2d+1)(1-p))^{1/25} <= 1/80 this is at most 0.152 (`inequalities.py`). Two such paths can be continued to different sites outside b\*, because a site outside b\* has at most one neighbour in b\*; together they form s. []

*Comparison with q_0(d).* Lemma 6.1 of `constructor_A2.md` needs ((2D_1+1)^d q_0)^{(4D_1+1)^{-d}} <= e^{-d-2}3^{-d} with D_1 >= 4, so the q_0(d) of that proof is at most (e^{-d-2}3^{-d})^{17^d} < 80^{-25}/(2d+1).

## 5. Tests (evidence only)

- `room_check.py`: 127 passages, 4 longest ones with 20 sites; the two exceptions of F1; the sets W_eps and their intersections for d = 2 to 8.
- `surgery_check.cpp`: complete enumeration of all fillings before and after the surgeries, random configurations in Z^2 and Z^3, rooms of Section 5.1 and random sets U, open sites beside U in almost all cases. 18 236 configurations, no failure, neither for the longest fillings nor for the recovery of the places. Two controls that violate the definition (open sites beside U not closed; a further contact with the strands) fail in most cases, so the test has power. With planted strands (`surgery_planted.out`): 11 779 further configurations, 1 269 of them with two or three places at once, no failure; a control fails in 1 439 of 1 600. Configurations with more than 4 000 000 enumeration steps were skipped (mainly in the two planted runs with rooms: 86 and 153).
- `pl_large_p.cpp`: d = 3, share of the cubes b\* with a path of full sites as in Section 4. For p = 0.84: 0.18, 0.45, 0.65, 0.90, 1.00 for M = 1 to 5; for p >= 0.88: 1.00 for all M >= 3 (40 samples each).
- `chain_check.py`: 144 walks in d = 2, 3, 4, 6: all statements on the chain hold.
- `inequalities.py`: the inequalities of Lemma 5.1 and 5.2 for log d = 200 to 700, at four values of p each.

## 6. Bearing, novelty, text for the sheet

*Bearing.* Claim L answers the question of the source for these laws completely, with the exponential count and the exponential probability. As far as we know, it is the first case with d >= 3 at the critical value. The proof does not use theta(p_c) = 0 (for large d this is known: Heydenreich and Matzke, J. Stat. Phys. 181 (2020), 816-853). With c_1 = 1/400 the claim is empty for log d <= 200. For p > p_c Claim L also follows from Claim L' by S14'; only at p = p_c is Lemma 2.1 needed.
*Novelty.* Searches of 22 December 2026 (arXiv; web) for the number of maximal or open self-avoiding paths, for longest open paths, and for high dimension: nothing closer than the works named on the sheet. arXiv:1709.03647 (Nakajima) treats first-passage percolation without a length constraint. **NEW AS FAR AS WE CAN TELL.** The surgery and the one-to-many map are those of part 4 and of `saw-maximal-paths-4`; new is the choice of a free direction at one step.

*Accepted wording.*
> **Theorem (high dimension).** There are absolute constants d_0 and c_1 > 0 such that the following holds for d >= d_0. If omega_0 has finite support and p_c^site(Z^d) <= P(omega_0 = max) <= c_1 log d/d, then there is delta > 0, which depends on d and on the law, with P(|Pi_max^(n)| <= 2^{delta n}) <= e^{-delta n} for all large n. For site percolation with such a density p of open sites, P(1 <= N_n <= 2^{delta n}) <= e^{-delta n} for all large n.
> The interval is not empty for large d, since p_c^site(Z^d) = (1+o(1))/(2d) [Kesten 1990]. The constant d_0 is not computed; the proof needs log d > 200.

> **Proposition (reduction, every d >= 2).** Let p_c^site(Z^d) <= P(omega_0 = max) < 1. The conjecture holds for this law if for every pi > 0 there is M such that (Pl*) has probability at least 1-pi.

The brief proof in Section 10 of the text is correct. The proposition must be stated with (Pl*); the form with (Pl) is a weaker statement, and it is empty for p close to 1.
