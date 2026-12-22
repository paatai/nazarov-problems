Curated by Paata Ivanisvili

# Hostile audit of `targets/saw-maximal-paths-4/constructor_A2.md` (N210, closed density q <= q_0(d), confined case included)

Final version, 22 December 2026, 13:45 PT. Started 13:33 PT, first version 13:42 PT. Audited file: md5 `715ce314a25120b5c0987390402833e8`; `NOTE_A3.md`: md5 `370924351a3a7f91ebf889b7f65c681f`. No blind file was opened. I did not read `constructor_A.md`, `SKETCH_A2.md` or the files of `saw-maximal-paths-2` and `-3`.
*Possible bias:* I wrote `blind_reconstruction_A.md` and `check_section6.md` of this target. The method audited here is a different one, and none of my results is used in it.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Theorem A: (Sat) with an exponential rate for every d >= 2 and 0 < q <= q_0(d), finite clusters included | **VALID** |
| Corollary B: the conjecture of N210 for finite laws with P(max) >= 1-q_0(d) | **VALID** |
| Lemma C: Lemmas 4.1, 5.1, 5.2 | **VALID** |
| Lemmas 3.1, 4.2, 6.1, 6.2 and Section 7 | **VALID** |
| `NOTE_A3.md`, item 1: (Pl) implies the conjecture, p_c <= P(max) < 1 | **CORRECT** |

No fatal error, no gap, no required correction in the mathematics. Four small changes of wording are listed in Section 5.

## 2. The points named in the task

**Lemma 4.1 (exact surgery).** *Closing near U:* only sites with a neighbour in U and outside U u {u,v} are closed; by (4.1) none of them is in V(r), so r stays open. *Several places, neighbouring cubes:* U_a, u_a, v_a and all neighbours of U_a lie in B_a, and the cubes are disjoint. So a surgery neither opens nor closes a site that matters for another place, also if the cubes touch. *Competitors that use a part of U:* every block of a filling t in U_a has two different open neighbours outside U_a, and the only candidates are u_a and v_a. So the block together with u_a, v_a is a passage in the sense of the definition, long or short, and there is only one such block (two would close a cycle). After the replacement t' is a filling of the same link set with sites that were open before, so |t'| <= |r|. The gain in U_a is at most g_a. Equality forces t' = r. Correct. That end points of paths of t are never in U_a is used and true (they belong to L).

**Lemma 4.2 (recovery).** The longest fillings for w' = w^S are determined by w' and by the data (Q_a, L_a). By Lemma 4.1 they are the fillings r_a with free choices in the rooms. Two different longest passages have the same number of steps, so each has a step that is not in the other one; hence every changed cube b* contains a disagreeing step, and no other M-box does. From the at most 9^d m boxes found in this way one recovers the set of the m centres up to the factor (9^d 2^{9^d})^m, then w up to 2^{(9M)^d m}, and then S, because for each w the N boxes and one place in each were fixed beforehand. The count of pairs, the direction of the inequality P(w) <= C^m P(w^S) and the choice of m are correct. *The constant c_M = 1/(eCC') depends on M, p, d only*: the size of Q_a enters neither in C nor in C'. This is the decisive point, and it is right. (Overlapping cubes b* do not occur: they are chosen disjoint.)

**Lemma 5.1 (compactness).** *Ends:* no end lies in B(y,k), so in the first limit every vertex has two neighbours. *Half-space:* the ball has radius >= k and distance at most 1 from y, and it does not contain y; so the limit contains an open half-space {x.nu < -beta}, 0 <= beta <= 1. *Second limit:* the infimum of x.nu over V is finite; after the translation and the limit it is attained at 0. Bumps and free turns are local, so there are none in the limit graph. Step (1): for each i in I either g is orthogonal to e_i, and then g = e_j with j in I, j != i, or g = e_i; so both neighbours of y have the form y+e_j, j in I. For |I| = 1 this is impossible, because they are different. Steps (2) and (3) were checked for |I| >= 2. In (3) the site x-e_i-e_j has the value -mu < 0, so it is free. The count gives |S_0(m+2)| >= 2|S_0(m)| with |S_0(0)| = 1, against polynomial growth. Correct for every d >= 2. The infinite paths with unvisited lines from `blind_statements_A.md`, Statement 4, are no counterexample: their empty balls have bounded radius.

**Lemma 5.2 (is the room free?).** y minimises f over the sites of s in R, an unbounded region, and B(y,9) is contained in R. So every site of B(y,9) with a smaller value of f is not in s. I recomputed f on U and on all neighbours of U: D has values <= f(y)-3/2, y-e_1 and y+a-e_1 have f(y)-1 and f(y)-3/4, all neighbours except y and y+a have values <= f(y)-1/2. This includes y-e_1-a and y+2a-e_1 and the sites above the outer columns of D. So there is no contact with any other site of s, also not with other strands. y is not in T, and it is not an end, because |y'|_1 <= 4(C-1). The step y+a exists because at most one path neighbour is y+e_1. The two passages are Hamiltonian in the 4x4 square; by enumeration there are exactly 4 longest passages.

**Lemmas 6.1 and 6.2, order of the constants.** k_d, D_1, C, t depend on d only; then q_0(d); then (for fixed q) pi, M, c_M; then K; then rho; then n. There is no circle: typical boxes and c_M do not know K. (G1): independence of the bad events at distance > 2D_1, union bound, exponent -1. (G2): probability at least cM^{-1/2} for each of c(M/log M)^d disjoint places. In 6.2(b) I checked the *-connectedness of dA (cycle space of a cube, modulo 2), that Y \\ H is connected, and that Gamma cannot lie in H since J is longer. In 6.2(c) it is x' that is good, and B(y,k) is contained in B(x',2k). In 6.2(d) y_0 lies above the face, and C is large enough.

**Section 7.** *Link sets:* every strand in a box of V'' begins after one of at most 3nM/K steps between K-boxes, and its two end sites lie on the inner boundary. So the logarithm of the number of data is at most C_d n (M/K) log K. It has to be compared with c_M N, N >= 3n/(4*17^d M^d), where neither c_M nor N depends on K. So K can be chosen. The averaging over the (K/M)^d partitions (two Markov bounds with the factor 3), the numbers 1/8+1/16+1/16 and the constant 17^d are correct. The boxes with ends of s and the boxes in I are not in V'', so Lemma 6.2 is applied only where the filling is unique and longest.

**Ends of the path.** Lemma 3.1: the last K^d m' sites are not in the chosen boxes, so removing g <= K^d m' sites does not change these boxes. Different sets A give different paths. The first site 0 is never touched.

**S14'.** Used only in Corollary B. The corollary also follows directly, which makes it independent of the exact form of S14' and S8: let pi be the first maximal path in a fixed order, A its non-maximal sites, w' the configuration with A opened. The open paths of w' with n sites are the maximal paths of w that contain A. So 1 <= N_n(w') <= N^max_n(w), and pi is the first one of them; so A is a subset of a path that is known from w'. If |A| <= en, this gives P(N^max_n <= 2^{dn}, |A| <= en) <= e^{(h(e)+e log(1/p))n} P(1 <= N_n <= 2^{dn}), h(e) -> 0. And |A| > en has probability at most (1-theta(p))^{c e n}, since there is a path with few closed sites (disjoint closed cut sets, van den Berg-Kesten) and the law is finite.

## 3. Other lines that were checked

Lemma 3.1 with the box count; the averages in 7.2; the exclusion in 7.1 (at most (2de)^v connected sets, blocks with disjoint b*); 7.4. The case p = 1. For d = 2 nothing special is needed: Sh is a connected ring, and in Lemma 5.2 the vector a is +-e_2.
*Attempt to break the statement:* I looked for a lower bound for P(1 <= N_n <= 2^{dn}) that decays more slowly than e^{-cn}. It fails for a clear reason: a finite cluster of about n sites costs only e^{-c n^{(d-1)/d}}, but in linearly many of its boxes the local environment would have to be such that the longest filling is unique, and Lemma 4.2 charges a constant factor for each of them.

## 4. Tests (`code_audit_A2/audit_surgery.py`, output in `audit_surgery.txt`; evidence only)

Written without looking at the constructor's code. (1) Enumeration of the room: 4 longest passages. (2) Lemma 4.1 by brute force over all open fillings, one or two links, 410 surgeries in random planar boxes with a unique longest filling, 150 of them at two places at once, 8 kinds of rooms: the longest fillings afterwards are exactly the predicted ones, and the disagreeing steps lie in the rooms and meet every room. No failure. (3) Lemma 5.2 for 100 random dense paths in d = 2 and 3: no contact. No failure.

## 5. Changes of wording (none is needed for correctness)

1. Section 11: "the old one with one of two passages" -> "the old one with one of at least two longest passages".
2. Section 11: "the number of possible end points is e^{o(n)} as this size grows" -> "is at most e^{a(K)n} with a(K) -> 0 as the size K of the boxes grows".
3. On the sheet: say that q_0(d) comes from a compactness argument and is not explicit, and that delta depends on the law (also for fixed d: no uniformity as P(max) -> 1 is claimed or proved).
4. Lemma 6.2(b): add "since H does not reach from one side of Y to the opposite one" after "Y \\ H is connected".

## 6. `NOTE_A3.md`, item 1

**Correct.** (Pl) is a property of the configuration in b*, so it can replace "typical" in 7.1. Lemma 3.1 holds for maximal paths and boxes in which s is open: the g added sites have maximal weight and the g removed sites have at most this weight. The boxes with a closed site of s are excluded together with the boxes with ends; with eps = rho = 1/(40K^d) the count in 7.3 is unchanged. Lemmas 4.1 and 4.2 hold for all p in (0,1), and one gets the bound for N^max_n directly.
The note quotes "at most eps n closed sites, outside an event of probability e^{-cn}" from a file that I did not read. A short proof for all p >= p_c: if p > p_c let p' = p; if p = p_c let p' > p_c be close to p_c, and couple the two densities. For p' there is a path with n sites from 0 and at most e'n closed sites, except with probability e^{-cn} (S14'); choose one as a function of the p'-configuration. Given this configuration, each p'-open site is p-open with probability p/p', independently. So at density p this path has at most e'n+2(1-p/p')n closed sites, except with probability e^{-cn}. As the law is finite, every maximal path has at most a constant times this number. For p = p_c the number is as small as desired if p' is close enough to p_c.
*Wording:* (Pl) is sufficient. "All that is left" should read "it would suffice to prove (Pl)"; the converse is not claimed. Item 2 of the note (one flat minimum is enough) is also correct. Items 3-5 were not checked.

## 7. Novelty

Searches on 22 December 2026: number of open or longest self-avoiding paths in percolation clusters; maximisers for self-avoiding paths with finitely many values; papers that cite the source. Closest: Duminil-Copin, Kesten, Nazarov, Peres, Sidoravicius (Ann. Probab. 48 (2020), directed paths; the non-directed case is announced there as likely); Nakajima (arXiv:1709.03647, first passage percolation, optimal paths between fixed points, almost sure statement, supercritical regime excluded); Lacoin (arXiv:1203.6051, 1212.4641, growth rate of the number of open paths, no tail bounds); Chang and Zheng (arXiv:2202.07558, law of large numbers for the maximal weight). None contains Theorem A or Corollary B. **New as far as I can tell**, for d >= 3 and for the confined case.

## 8. Accepted wording for the sheet

"For every d >= 2 there is q_0(d) > 0 such that the conjecture holds for every law with finite support and P(omega_0 = max) >= 1-q_0(d): there is delta > 0, depending on d and the law, with P(|Pi_max^(n)| <= 2^{delta n}) <= e^{-delta n} for all large n. The constant q_0(d) comes from a compactness argument and is not explicit. For d >= 3 the conjecture remains open for p_c <= P(omega_0 = max) < 1-q_0(d); there it would suffice to prove that in typical boxes a unique longest choice always leaves room for a local change (property (Pl))."
The sentence on P(omega_0 = max) < p_c has to follow the status of `saw-maximal-paths-3`, which was not audited here.

*What a blind reconstruction should concentrate on:* Lemma 4.2 with the independence of K, Lemma 5.1, and the order of the constants in Section 7.
