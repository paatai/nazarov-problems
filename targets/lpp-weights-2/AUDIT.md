Curated by Paata Ivanisvili

# AUDIT — target `lpp-weights-2` (problem N211, catalogue P121-Q2; 31 December 2026, PT)

**Subject.** Duminil-Copin, Kesten, Nazarov, Peres and Sidoravicius (Ann. Probab. 48 (2020), Theorems 1 and 2) proved for i.i.d. weights with finitely many values that the number of maximal directed paths is exponentially large, outside an event of exponentially small probability: (T1) for paths of length n, (T2) for paths from 0 to a point x of a cone. They remark that the argument may extend to countable value sets and to unbounded weights. `targets/lpp-weights` and `paper/lpp-weights` (version 2) settle this for purely atomic laws with E|ω₀| < ∞: (T1) and (T2) hold if and only if E e^{tω₀⁺} < ∞ for some t > 0. Laws with a continuous part and atoms only lower in the support, for example ½δ₀ + ½Unif[1,2], were left open (Question 11.3 of the paper), and so were laws with E ω₀⁻ = ∞ (Question 11.1) and the necessity of the upper tail without E|ω₀| < ∞ (Remark 8.1(2)). Part A settles the first point, part B the two others. Part C settles Question 11.2: exponentially many maximal paths, without the exponential rate, under weaker upper moments.

## Verdict, part A (31 December 2026, 06:12 PT): VERIFIED (hostile audit: valid with fixes, all fixes entered; blind reconstruction from the statement alone, level 1)

**Theorem.** Let d ≥ 2 and let ν be a non-degenerate law with E|ω₀| < ∞. Then each of (T1) and (T2) holds **if and only if ν has at least one atom and E e^{tω₀⁺} < ∞ for some t > 0.** More precisely: every non-degenerate law with an atom which satisfies (M) (every maximal path has linearly many turns) satisfies (T2), and with (M′) (maximal paths of length n end in a cone) also (T1); (M) and (M′) hold under the two moment conditions, by Theorems 9.11 and 9.13 of the paper.

Question 11.3 of the paper is answered: yes. The theorem contains Theorems A, C and 1.1 of the paper; it uses Proposition B, Theorems 9.11 and 9.13 and parts of Sections 2 to 7 there.

## Verdict, part B (31 December 2026): VERIFIED (hostile audit, 06:24 PT: valid; blind reconstruction from the statement alone, level 1, 06:36 PT: proved)

**Theorem.** Let d ≥ 2 and let ν be ANY non-degenerate law on ℝ. Then (T1) ⟺ (T2) ⟺ ν has at least one atom and E e^{tω₀⁺} < ∞ for some t > 0.

The two new steps: **B1.** (M) and (M′) hold also if E e^{t₀ω₀⁺} < ∞ for some t₀ > 0 and E ω₀⁻ = ∞. **B2.** If E e^{tω₀⁺} = ∞ for every t > 0, then (T1) fails, and the conclusion of (T2) fails for every β ∈ (0, 1 − 1/d), without any assumption on ω₀⁻ and also if E ω₀⁺ = ∞. More precisely, for every δ > 0 the probability that there is only one maximal path is at least e^{−δn} for infinitely many n, for paths of length n and for paths to suitable points x of the cone with ‖x‖ = n, as in Proposition B of the paper: the proof uses (T1) and (T2) only through bounds for this probability, and the blind reconstruction proves B2 in this form. Questions 11.1 and 11.3 and Remark 8.1(2) of the paper are answered.

## Verdict, part C (31 December 2026): VERIFIED (hostile audit, 06:44 PT: valid with fixes, all carried out; blind reconstruction from the statement alone, level 1, 06:47 PT: proved)

**Theorem C.** Let d ≥ 2 and let ν be a non-degenerate law with at least one atom and ∫₀^∞ P(ω₀ > s)^{1/d} ds < ∞, for example with E(ω₀⁺)^q < ∞ for some q > d. Nothing is assumed on the lower tail. Then there is δ > 0 with P(|Π_max^{(n)}| ≤ 2^{δn}) → 0, and for every β > 0 there is δ > 0 with sup{P(|Π_max^{(x)}| ≤ 2^{δn}) : x ∈ C_β, ‖x‖ = n} → 0.

So Question 11.2 of the paper (purely atomic laws with all moments) is answered: yes. By part B there is an exponential rate if and only if E e^{tω₀⁺} < ∞ for some t > 0.

## Files

| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | a4027660a3dacab4be769d8e0d0f8a64 | statement and complete proof, version 2, with the fixes of the audit; version 1, which was audited: aaedbd0a52e6f29edd8b09c104a4b1e4 (06:06 PT) |
| `blind_statements_A.md` | dde4ec8a033cfb02d4896b4f8a47694b | statement given to the blind reader |
| `audit_hostile_A.md` | 4e0a17cef17c003a0a79ce67714fb384 | hostile audit A |
| `blind_reconstruction_A.md` | 46aba0f7f14e5f9711a8976111a13baf | blind reconstruction A |
| `constructor_B.md` | c872e1d90fc5ba970817185602ddf74b | part B: statement and complete proof, version 2, with the points of the audit; version 1, which was audited: 613098489d485d256366652f0b0c903f (06:18 PT) |
| `blind_statements_B.md` | 4273db7f14e07ea23661865b2be0cfbf | statements B1, B2 given to the blind reader |
| `audit_hostile_B.md` | 4d91b5137fdbe144b742d63a99bf470c | hostile audit B |
| `blind_reconstruction_B.md` | 15a3b2edc2a0fd3bae6338dc75df3b38 | blind reconstruction B (final version, 06:36 PT; until 11:51 PT the state of 06:32 PT was here, md5 363bf8a0b279261ecc9318738a08ae06: same proofs, some steps are written out now) |
| `constructor_C.md` | 8cd3fc7f410b891f729ba13e6975a263 | part C: statement and complete proof, with the seven text changes of the audit (06:45 PT); the version that was audited: e0cc66d867f0bbab3b2ab207020bfec5 (06:41 PT) |
| `blind_statements_C.md` | f254b541e5e938feeda2e1c410860e9f | statement given to the blind reader |
| `audit_hostile_C.md` | 1c2d8071c33324ac64b88fb4d116acbc | hostile audit C |
| `blind_reconstruction_C.md` | 97f41e062247b379803d478aacea7cfe | blind reconstruction C |
| `code/contour_test.py` | 801409a62f89fd125fb8a3cb1cd0c65e | program: test of Sections 2 and 3 of part B |
| `code/contour_test_output.txt` | 6bbe3d8fb4cedbdc2fd97ed851d092e0 | its output for the seeds 1 to 8 |
| `code/unblocked_chords_test.py` | 6ce5860b94051ae54f2f3a332b30898e | program of the auditor: test of the simultaneous replacements in part C |
| `code/unblocked_chords_output.txt` | 45e2f6f043b800bf9ff6ca862c6ca3f6 | its output for the seeds 1 to 6 |

All three proofs are also printed in the appendix of the sheet N211, with all steps.

## The new point in part A

In the paper the two sites of a new bifurcation get a high value, an atom b close to the top of the support. If the only atoms lie low, this is impossible. Here they get the value of any atom a. The path loses at most D₀ at such a turn; this is compensated by raising its weights to at least b in a window of R sites before the turn and in one after it. The balls in which the weights off the path are lowered to at most a have the radius 2R+2 (the paper: R+2); the smaller radius is not sufficient here (audit, Section 4). Set, raise and lower are random operations: values are drawn again from ν restricted to [b,∞) or to (−∞,a]; the multi-valued map principle is proved for them, for arbitrary laws. If the top of the support is an atom, Sections 4 and 6 of the paper hold with these operations.

## The new point in part B

**B1.** If E ω₀⁻ = ∞, the comparison of Section 9 of the paper with zigzag paths is not available, because E ω₀ = −∞. But then a typical portion of a fixed path π has a weight below −M times its length, for every M. If π is maximal and has few turns, linearly many of its long chords cannot be bypassed by a directed path of good sites (weight ≥ −M). In a planar picture that contains π (an injective image of ℤ₊² in ℤ^d) this gives contours along bad sites; they can be chosen without common vertices and with a linear total length, and a union bound as in percolation shows that this has a small probability, since the density of the bad sites is as small as one likes. **B2.** The lower tail is controlled by the event that no weight on one fixed path is below −K, at the cost of a factor e^{−δn/4}. If the upper tail is so heavy that the best weight of a path is not of order n, a bootstrap shows that (T2) would make it light.

## The new point in part C

The surgery of part A has its own exponential bound for every law; the upper tail is needed only to show that maximal paths have linearly many turns. For this the weights are cut at a high level K. The cut weights are bounded from above, so a union bound over all paths with few turns is possible. It shows that, with a probability that tends to 1, each of these paths is worse than the best path by at least cn, where c does not depend on K. If E ω₀⁻ = ∞, this comes from the contours of part B: few chords are blocked, and all the others can be improved at the same time. What was cut off has along every path a sum of at most ηn, with a probability that tends to 1 (chain bound of the paper, for a dyadic sum over the levels).

## Checks

- **Hostile audit A** (06:02 to 06:12 PT): theorem and all six lemmas correct; fatal 0, major 0, minor 1, cosmetic 4. Tests with exact integer weights, d = 2 and 3: about 280,000 random surgeries and 10,280 critical configurations without a failure; controls with smaller balls do fail.
- **Blind reconstruction A** (06:02 to 06:09 PT, from the statement and the paper, no hints): PROVED, level 1, for (T1) and (T2), both directions. Its surgery is a common form of both cases: the value at the bifurcation is any atom θ with a ≤ θ ≤ b. All steps of Section 6 of the paper are written out for general laws.
- **Part B, hostile audit:** (06:18 to 06:24 PT): valid; fatal 0, major 0, minor 0, cosmetic 6. Every step was derived again. Tests of Sections 2 and 3 with a program that builds the walk from the text: 36,000 random paths (about 430,000 walks), and all paths with all sets of bad sites for N = 7 and N = 8 (446,411 cases); no failure. *(Added on 31 December 2026: the complete enumeration was for paths to a given point, that is, for the rectangle.)* Two controls, in which one condition is left out, do fail.
- **Part B, blind reconstruction:** (06:18 to 06:36 PT, from the statement and the paper, no hints): PROVED, level 1, for B1 and B2, by another argument (tree of the lower chords of the profile, percolation with contours under every chord, restarts; for the upper tail a growth argument for the quantile function if the integral in the lattice-animal bound is infinite). It proves B2 in the explicit form of Proposition B of the paper. The coordinator derived its steps again and found no gap.
- **Part B, program of the author** (`code/contour_test.py`, seeds 1 to 8): 48,000 random paths in the rectangle and 48,000 in the triangle; all assertions held. Seed 1 was run again for this record, with the same output.
- **The text on the sheet** was written from `constructor_A.md` and `constructor_B.md`; for part A one more reader compared it with the constructor's text, went through Sections 4 and 6 of the paper again and found no other place that uses a purely atomic law; his corrections (three formal ones in the appendix) are entered.
- **Part B on the sheet:** the same reader derived every step of the appendix again and found no error. Two places were not complete as printed (upper vertices of the triangle; in (6.1) the independence of A and the weights at the corners has to be used first); they are corrected. His own programs, written from the appendix: 313,536 walks and 86,273 sets of blocked chords, no failure.
- **Part C, hostile audit:** (06:41 to 06:44 PT): valid with fixes; fatal 0, major 0, minor 1 (a false sentence on the laws that are not covered, not used in the proof), cosmetic 6. Every step was derived again. Test of the gain from the replacements of portions of a path with a program: 41,085 cases with exact integer weights, no failure.
- **Part C, blind reconstruction:** (06:41 to 06:47 PT, from the statement and the paper, no hints): PROVED, level 1, for both statements and for every lower tail. For the part above the level of the cut it uses a concentration inequality (McDiarmid, on the levels); a path with few turns is improved by zigzag paths if the mean is finite, and by percolation otherwise. The coordinator read it and found no gap.
- **Part C on the sheet:** one more reader compared the appendix with `constructor_C.md` and derived every step again (06:51 PT): no error. Two texts are corrected after his remarks: Appendix B is applied to the cut weights (one missing sentence), and the idea of the proof (if the mean is finite, the proof has a probability that tends to 1 at this place, by the weak law, and no exponential bound; the idea in `constructor_C.md` is worded for the case E ω₀⁻ = ∞). His own program: 69,257 random planar paths with cut weights; in all 58,665 cases with chords that are not blocked the gain was at least a quarter of their number.
- **Part C on the sheet, a second comparison** (06:46 to 06:50 PT, 31 December 2026; entered here on the same day, 22:14 PT): another reader compared the item on the first page and the appendix with `constructor_C.md`: correct with fixes; no fatal and no major point, minor 2, cosmetic 3. The two minor points (Appendix B is applied to the cut weights; the wording of the open question) were on the sheet already, with a different wording. The three cosmetic ones are on the sheet now: a probability that tends to 1 in the sketch of the idea; the enumeration for paths to a given point; the reason why no union over the ends of the paths is needed in the proof of the theorem. In `constructor_C.md`, Section 2.2, the same words on the cut weights are missing at the place where part B is used; the text is not changed.
- Quoted from the paper and not checked again by the blind reader of part A: (M), (M′), Proposition B, the chain bound (all verified in the second pass). The hostile auditor read Sections 2 to 9 of the paper again for laws with a continuous part and found no use of atoms in Section 9.
- All checks were made by automated readers. There has been no paper audit of the new parts.

## Fixes of the hostile audit

| Issue | Content | Where carried out |
|---|---|---|
| 1 (minor) | Section 5, for Lemma 6.2 of the paper: the set G of configurations must contain the condition ω′ ≤ 1 on V; otherwise the number of pairs is not bounded for every ω′ | `constructor_A.md`, Section 5; sheet, appendix |
| 2 (cosmetic) | another letter for the family of pairs; the random configuration is measurable and defined for all ω | both |
| 3 (cosmetic) | a site that is a shield site of several turns gets one operation | both |
| 4 (cosmetic) | ν((−∞,a]) ≥ ν({a}) ≥ p_* | both |
| 5 (cosmetic) | time in the header | `constructor_A.md` |

**Part B.** The six cosmetic points of the hostile audit are carried out in `constructor_B.md`, and in the appendix of the sheet where they apply: 1 (vertices without a site of K), 2 ("no common vertices"), 3 (number of active contours), 4 (independence, given the weights on π), 5 (the factor 4/3 in the choice of n₀), 6 (time in the header). The two places of the reader (see Checks) are worded more exactly in both texts.

**Part C.** The seven points of the hostile audit are carried out in `constructor_C.md`, and in the appendix of the sheet where they apply: 1 (what is not covered), 2 and 3 (κ(n−1) turns, and δ = δ₄/2 for paths with n sites), 4 (two meanings of K), 5 (good turns), 6 (all subsets of the set of chords), 7 (uniform law of large numbers).

## Known and new

As far as we can tell the three theorems are new. The question is the remark of the authors quoted above; the method (local changes, multi-valued map principle) is theirs. For first-passage percolation Nakajima (J. Stat. Phys. 174 (2019), Theorem 1) needs only one atom, too; his theorem is almost sure, without a rate. No new search of the literature was made for this step.

## What stays open

Laws with an atom and ∫₀^∞ P(ω₀ > s)^{1/d} ds = ∞: are there still exponentially many maximal paths, with a probability that tends to 1? This is a further question of this project, not one of the source or of the paper. If s^d P(ω₀ > s) does not tend to 0 as s → ∞, the cut of the weights in part C fails; for the laws between this case and Theorem C we have no result.
