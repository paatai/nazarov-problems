Curated by Paata Ivanisvili

**Verdict: VALID WITH FIXES.** Fatal 0, major 0, minor 1, cosmetic 4. The theorem and all six lemmas are correct; the one minor point is a null set in Section 5 (Case II). In particular Question 11.3 of the paper has the answer yes, for nu = 1/2 delta_0 + 1/2 Unif[1,2] and for every law in the claim.
Hostile audit A of `constructor_A_frozen.md`, md5 aaedbd0a52e6f29edd8b09c104a4b1e4. Started 31 December 2026, 06:02 PT, finished 06:12 PT. Every step below was derived again by me; the tests are in Section 4.

## 1. Statement by statement
| Item | Verdict | What was checked |
|---|---|---|
| Necessity | VALID | no atom: W_pi - W_pi' is a non-empty signed sum of independent atomless variables, so ties have probability 0; the moment: [P, Prop. B], whose proof I read, holds for every law with E|omega_0| < infinity |
| Reduction to (T2) | VALID | [P, Remark 7.2(b)] uses no atoms |
| (M), (M') for laws with a continuous part | VALID | Sections 9.1 to 9.4 of the paper read completely: only independence, the bounds of Lemma 2.3 (last statement: any law) and Markov's inequality are used, no atom |
| Lemma 1 | VALID | Raise_b has the law nu(.|[b,infinity)), Lower_a the law nu(.|(-infinity,a]); density at most 1/p; products over a set M that depends only on F |
| Lemma 2 | VALID | uses the law of T_F(omega, xi) for omega under the full measure P, which is right because the operations depend only on F; G_F is an explicit Borel set, so no image of a set has to be measurable |
| Lemma 3 | VALID | 4^(delta n) paths times 2^(3 delta n) subsets; needs only (L1), (L2) for one realization |
| Facts (F1) to (F3), (G) | VALID | the 2|S| windows are disjoint and contain no site of S; the growth of a window counts also if its site y is not on P |
| Lemma 4, case A | VALID | |
| Lemma 4, case B | VALID | see Section 2 |
| Lemma 4, case C | VALID | see Section 2 |
| Lemma 4, bifurcations | VALID | partners of different turns are on different levels; a turn z and z* have the same distance from y |
| Lemma 5 | VALID | constant: 32 L delta / (p_*^(L^d) delta_3) = e^(-2); |B(0)| <= L^d; delta_4 does not depend on x |
| Lemma 6, Section 4 | VALID | discarded turns: 6 eps n + 4R + 4; both parts of (g2) follow from D_0 = max(a_0+K, a_0-a) |
| Section 5 (Case II) | VALID WITH FIX | issue 1 |

## 2. The points of attack
- **Case B, radius of the ball.** The new surgery lowers the weight at y, so an excursion that starts and ends within R of y and avoids y* is dangerous. It lies in the box [pi_s, pi_t], so its sites have distance at most t-s <= 2R from y. The radius 2R+2 is sufficient, and the old radius R+2 is **not**: my program finds configurations in which the old path stops being maximal (Section 4). If P contains one whole window of y, the gain is larger than the loss. For |P| = 1 the excursion is y* itself. Correct.
- **Case B with q >= 2, case C with several sites of S on P.** For q sites on P the text uses q windows in case B (w+ of the first q-1 sites, w- of the last), q+1 in P_0 (w+ of each of them and w- of y_0), q+2 in P_2. All of them lie completely in the portion, because sites of S have distance at least 4R+5, and they are different. Losses: q D_0, plus D_0 (P_0) or 2 D_0 (P_2) from omega_y - omega_{y*} <= D_0. The inequalities are strict, since at least one whole window is present. Correct.
- **Excursions that end near a modified turn.** If exactly one of z_0, z_1 is close to a site y of S on P, the window on the other side of y is complete and pays for the loss at y. If both are close, y is the only site of S on P, and the box argument of the first point applies. Correct.
- **Position of the atom.** Atom = lowest point: Lower_a sets the weight to a, nothing else changes. Atom in the middle: only omega' <= a off the path and omega' >= b on it are used. Atom = highest point: Case II. Infinite top: b is finite, and arbitrarily large new weights on the path only help. Signs: only sums over equally many sites are compared.
- **d = 2 and d >= 3.** For a turn there are exactly two sites between pi_{k-1} and pi_{k+1} in every dimension; [P, Lemma 2.8] holds for all d.
- **Randomized Lower_a in Sections 4 and 6 of the paper.** Every deterministic step uses only omega' <= omega and omega' <= a at these sites, for every value of xi. In [P, Lemma 6.1] one site can be a shield site of two turns; it is one site of M with one operation (issue 3).

## 3. Issues
1. **minor. Section 5, proof for [P, Lemma 6.2].** "For each omega' at most 2^(delta n) e^((n+1)H(s_0)) pairs satisfy omega' in G_(pi,S)" is false if omega' may have weights above 1: then the paths with all weights 1 need not be maximal, and there can be exponentially many of them although |Pi_max(omega')| = 1. Lemma 2 takes the supremum over all omega'. Fix: replace "G_(pi,S) = {omega' : omega' = 1 on pi, |Pi_max(omega')| <= 2^(delta n)}" by "G_(pi,S) = {omega' : omega' <= 1 on V, omega' = 1 on pi, |Pi_max(omega')| <= 2^(delta n)}". This holds almost surely for T_F(omega, xi), because omega <= 1 almost surely, and then every pi with omega' = 1 on pi is maximal.
2. **cosmetic. Lemma 2.** S(omega) is a family of pairs and S a set of turns; another letter for one of them would help. Say also that T_F(omega, xi) is measurable in (omega, xi) and defined for all omega, not only on the event.
3. **cosmetic. Section 5.** Add: "a site that is a shield site of several y in S gets one operation Lower_a". (For min(.,a) this did not matter.)
4. **cosmetic. Section 2.** nu((-infinity,a]) >= nu({a}) >= p_* should be said, because Lemma 1 needs it for Lower_a.
5. **cosmetic. Header.** "06:05 to 06:12 PT" is later than the time of the frozen copy (06:06:28 PT).

## 4. Tests (d = 2 and 3, exact integer weights)
- **Randomized operations, d = 2, radius 2R+2, distance of the turns at least 4R+5.** Laws: 1/2 delta_0 + 1/2 Unif[1,2] (atom at the bottom); 0.3 delta_0 + 0.7 Unif[-1,1] (in the middle); 0.3 delta_0 + 0.7 (Exp(1) - 1/2) (infinite top); an isolated negative atom between two intervals; atom at the bottom with rare values near 10. n = 40 to 60, R = 2 and 3, about 207,000 surgeries, more than half of them with several turns; Raise_b by independent samples, Lower_a with its largest possible value min(omega,a), the hardest case. About 43,000 further surgeries with Lower_a by independent samples (three laws with values below the atom). The old path stayed maximal in all of them, the bifurcations were S and old ones only, and 2^|S| <= |Pi_max(omega')| <= 2^|S| |Pi_max(omega)|.
- **Case II, d = 2.** Laws p_1 delta_1 + (1-p_1) Unif[-1,1] with p_1 = 0.5 and 0.15; surgery of the paper with radius R+2, y and y* set to 1, Lower_0 by independent samples (0 is not an atom), n = 40 and 50: about 31,900 surgeries, no failure in the same four points.
- **Critical configurations (deterministic Lemma 4).** Chosen turns, loss up to 4 at y, every window sum larger than the loss by one unit (10^-6) only, partner weight up to the limit, and all other weights off the path raised until each site lies on a maximal path. Radius 2R+2, R = 1, 2, 3: 8,582 cases for d = 2 (n = 30 to 52) and 1,698 cases for d = 3 (n = 27, 30). No failure: old path maximal, (L2) true for all checked excursions (about 502,000; in 8 cases the list was cut off), bifurcations and counts right. For d = 3 several turns occur almost only for R = 1.
- **Control: a smaller ball fails.** Radius R+2, as in the paper: the old path is not maximal in 332 of 1,490 cases (R = 3) and 294 of 1,490 (R = 4) for d = 2, and in 9 of 197 for d = 3. Radius 2R-1: 245 of 1,485 (R = 4). Radius 2R: no failure. So the test can see a wrong radius, and 2R is the right order.
- **Issue 1.** Box 10 x 10, omega' = 1 except omega' = 2 at the corner (10,0): one maximal path, but 184,755 paths with all weights 1.
- My first runs were weaker: one hung, because I had put b at the top of a bounded law, and the first control did not find the failures of the small ball. The numbers above are from the improved program.

## 5. Not checked
The statements quoted from the earlier literature, and novelty. Of the paper I read Sections 2 to 9 with the proofs; the introduction and the numerical section were not read.
