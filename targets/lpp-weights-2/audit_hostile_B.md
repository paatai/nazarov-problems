Curated by Paata Ivanisvili

**Verdict B1: VALID. Verdict B2: VALID.** Fatal 0, major 0, minor 0, cosmetic 6 (Section 3). Together with part A the theorem holds for every non-degenerate law.
Hostile audit of `constructor_B_frozen.md`, md5 613098489d485d256366652f0b0c903f. Started 31 December 2026, 06:18 PT, finished 06:24 PT. Every step was derived again by me; Sections 2 and 3 were also tested by a program that builds the walk literally from the text.

## 1. Statement by statement
| Item | Verdict | What was checked |
|---|---|---|
| Reduction | VALID | part A and [P, Remark 7.2(b)] use no integrability; the three cases (no atom; upper moment missing; atom and upper moment) are complete |
| 1.1 | VALID | (E e^{tY}-1)/t tends to E Y = -infinity: monotone on Y < 0, dominated by (e^{t_0 Y}-1)/t_0 on Y >= 0 |
| 1.2 | VALID | the proof of [P, Lemma 9.8] uses the threshold only through the bound e^{-c l} for disjoint intervals |
| 1.3 | VALID | Phi is injective; the rule for left and right sides was checked for all four directions |
| (2.1) to (2.5) | VALID | see Section 2; for the triangle (2.3) is claimed and used only if F has no site on level N |
| (3.1), (3.2) | VALID | parity; the walk cannot leave (s,t) while its height is > w; end lines excluded by height |
| Lemma 3.3 | VALID | selection, disjointness, counting, union bound: see Section 2 |
| Section 4, (M) | VALID | constants can be chosen in the given order; C and R depend on the weights on pi, blocking on those off pi |
| Section 5, (M') | VALID | no conditioning is needed: the contour event depends only on the weights in D; N-h > N/8 >= m_1 |
| Section 6, (6.1), I < infinity | VALID | |L minus C| = n+2-d <= n; [P, Corollary 2.2] needs only I < infinity |
| Section 6, I = infinity | VALID | (6.2) for all n >= n_0, because (T2) is assumed for all large x in the cone; product bound; the intervals cover [(n_0+1)V_0, infinity) |
| (T1) in B2 | VALID | one factor, constant c = delta/2 |

## 2. The points of attack
- **Upper vertices, start and end of the walk.** At an upper vertex all sites of K lie on the path, so the only possible edge there is e. The successor map on directed edges is injective, hence no edge is used twice, and the walk can stop only where one of the four sites is missing: r = -1, p = b, or level N in the triangle. If F has no site on level N, both edges at such a vertex are in the boundary or none, and the walk turns down. Correct.
- **Turn rule.** Only its consistency matters: with "turn left" in the program all claims remain true.
- **Contacts.** v lies in D and has height <= g-2, so v+(1,0) cannot be on the path; a contact is always a step to the right under the path. The cut after the last contact is necessary: without it (2.4) is false.
- **(3.2).** The walk reaches height w before it can reach level s or t, by (3.1), (2.4) and parity. On the bottom line the height is -1-p < -s <= w, on the right line it is < w. Correct.
- **Lemma 3.3, disjointness.** The proof gives more than it says: the pieces have no common vertex. If b_j contains c^i, then b_j is in D_i and Gamma''_i has crossed it; if not, Gamma''_i has to come from outside of (s,t) below height w, so it crosses b_j. Correct.
- **Lemma 3.3, counting.** Each vertex belongs to at most one chord; at least half of the steps lower the height; each bad site has two possible edges (left side, lower side). So at least Lambda/4 different bad sites. The families are determined by the set of starting vertices (4^(N+1)), the lengths (2^(Lambda+N)) and the steps (4^Lambda). Correct.
- **Blocked chords.** A contact at h' >= t would give a good path from pi_{s_1}, s_1 <= s, to pi_{h'}. For a maximal path the replaced portion is an atypical interval that contains t-1 and has length >= m-1 = m_1. Correct.
- **Coupling given E_L.** E_L is a product event, so the conditional law is a product law; the density factor is at most 1/(1-q) <= 2. Correct.
- **The sequence n_k.** n_{k+1}+2 >= (n_k+2)^2 holds for all k if it holds from n_0 on; then the exponents 1/2+1/4+... give v_{n_k} <= v_{n_0}(n_k+2). E omega_0^+ = infinity plays no role, since only tails are used. Correct.

## 3. Remarks (all cosmetic)
1. (2.2): the cases p > b, p <= -2 and r <= -2 are not mentioned (no site of K at u, so no edge). One sentence.
2. Lemma 3.3: say "no common vertex" instead of "no common edges"; this is proved, and it is used for the crossed chords.
3. Lemma 3.3: in the bound 2^(Lambda+N) say that the number of active j is at most r_0 <= N.
4. Section 4: "by independence, given the weights on pi" should be said before Lemma 3.3 is applied, because the lemma is stated for a fixed set of chords.
5. Section 6: (6.2) needs n_0 so large that (4/3)^(1/(d-1)) e^{-delta n/(4(d-1))} <= 1; "some n_0" is right, but the constant 4/3 comes from the probability 3/4.
6. Header: "from 06:18 PT", but the frozen copy is of 06:18:18 PT.

## 4. Tests of Sections 2 and 3
- **Random.** 24,000 paths in the rectangle (N = 10 to 70, also mountain profiles with several peaks inside large chords) and 12,000 in the triangle (N = 16 to 40), density of the bad sites 0.1 to 0.9: about 430,000 walks, 7.3 million vertices for (3.1), 1.47 million pairs for (3.2), 201,000 blocked chords, 37,530 instances of Lemma 3.3 (up to 32 more chords than minimal ones; in 363,000 cases an outer chord had been crossed by an earlier contour). Checked: left end of e, upper vertices, no edge twice, end lines, contacts, (2.4), (2.5), (3.1), (3.2), contacts of blocked chords, all chords crossed, no common vertex, starting vertices, Lambda >= |C|-r_0, number of bad sites >= Lambda/4, and the heights and lengths in Section 5. No failure.
- **Complete enumeration.** Rectangle case: all paths and all sets of bad sites for N = 7 (29,212 cases) and N = 8 (417,199 cases), with all blocked lower chords and with one random subset of them. No failure. (Upper chords are the reflected case and were not run separately.)
- **Controls.** Without the cut at the last contact (2.4), (2.5) and the counting fail; without the condition "blocked" chords are not crossed. So the program can see errors.

## 5. Not checked
Novelty, and the numerical size of the constants. The probability bounds were derived, not simulated.
