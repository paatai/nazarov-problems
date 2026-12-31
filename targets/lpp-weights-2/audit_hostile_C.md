Curated by Paata Ivanisvili

**Verdict C: VALID WITH FIXES.** Fatal 0, major 0, minor 1 (a false sentence in Section 4, not used in the proof), cosmetic 6. Theorem C is proved.
Hostile audit of `constructor_C_frozen.md`, md5 e0cc66d867f0bbab3b2ab207020bfec5. Started 31 December 2026, 06:41 PT, finished 06:44 PT. Every step was derived again; `blind_reconstruction_C.md` was not opened.

## 1. Statements
| Item | Verdict | What was checked |
|---|---|---|
| Example in (I): E(w^+)^q finite, q > d | VALID | s^(-q/d) is integrable |
| Lemma C1 | VALID | scaled dyadic bound; s_k <= 1/(2d) and q_k <= (s_k/c_d)^d, as [P, Lemma 2.1(a)] needs; sum of 2^k theta s_k <= eta/8 + theta/d <= 3 eta/16; total 1/4 + 3/16 + 1/4 = 11/16 < 1; for fixed k_0 the finite sum tends to 0 because s_k >= 4^(-k)/(2d) > 0, then the tail of a convergent series |
| (2.1) | VALID | w - w^K = (w-K)^+ |
| 2.1(a) | VALID | the weak law is uniform, because both groups have at least beta' n and n/2 members; mu - eta = (mu+mu')/2 > mu'; [P, Prop. 3.2] for the law of w^K; mu and eta are fixed before K |
| 2.1(b) | VALID | the count d(d-1)^j binom(N-1,j) in [P, Prop. 3.2] is for all paths with N steps, whatever their end |
| 2.2(a), constants | VALID | beta', M, eta = beta'/64, then K, then c, m_1, m, c_*, kappa: no circle; the gain (1 per site) comes from M+1 against M and does not depend on K |
| (2.2) | VALID | see Section 2 |
| many blocked chords | VALID | 2^n * 2 * 8^(n+1) * (16e)^(-n) = 16 e^(-n) |
| (2.3) and the comparison | VALID | beta'/32 - beta'/64 > 0 and W_max^K <= W_max; the bound is uniform in x |
| 2.2(b), first part | VALID | K (for eta = 1/32) before c, m_1, beta; gain N-h > N/8 > N/32 |
| 2.2(b), second part | VALID | second K and kappa for the beta just found; (N+1)^d e^(-kappa N) tends to 0; G_N does not depend on x |
| Section 3 | VALID | see Section 2 |
| Section 4 | WRONG SENTENCE | issue 1 |

## 2. The points of attack
- **(2.2).** J contains t-1, which is not in U, and |J| >= m_1; so J is not atypical and the sum of w^K over J on the path is below -(M+1)|J|, while the good path has at least -M|J|: gain more than |J| >= (t_1-s_1)/2. A finite family of intervals has a disjoint subfamily with at least half of the length of the union (minimal cover, odd or even members). Disjoint open intervals share at most an end point, which stays on the path, so all replacements can be made together. The unit intervals (t-1,t) are different, so the union has length at least |U|, U the set of unblocked chords. Gain at least |U|/2/2. Correct.
- **Union over subsets of C.** Given the weights on pi, C is fixed; the weights off pi are independent of them. For each subset C' with at least beta' n/8 elements the number of minimal elements is at most the number of turns, so less than beta' n/16. Correct.
- **Triangle case.** Two cases for a fixed path: A_sigma reaches level N (then gain N-h on R), or not (then the contour bound of [B, Section 5], which needs only M with 4 q_M^(1/4) <= e^(-4)). Maximality of pi is not used for the second case. Correct.
- **Section 3.** epsilon, K, a_0, b, D_0, m, R in [A, Section 3] are defined from kappa and the law alone. The event B_n is about all directed paths in Lambda_n; partners of turns lie in Lambda_n. The deterministic part of [A, Lemma 6] never uses that pi is maximal. [A, Lemma 5] has no moment condition and holds for all x with ||x|| large, also outside of the cones; this is needed for the union over all ends.
- **Case II.** If the top is an atom, w is bounded above, and [A] and [B] give even a rate for every lower tail. Correct.

## 3. Issues with exact texts
1. **minor, not used in the proof. Section 4.** The last sentence is false in the sense of the theorem (in probability). Example: P(w_0 > s) = 1/(s^d ln s) for large s. Then E(w_0^+)^d = infinity, but P(max over Lambda_n > eta n) <= (n+1)^d/((eta n)^d ln(eta n)) tends to 0 for every eta > 0.
   Old: `If E(ω_0^+)^d = ∞, already the largest weight in Λ_n is not O(n), and the cut in Section 1 is not possible.`
   New: `If s^dP(ω_0 > s) does not tend to 0 as s → ∞, then Lemma C1 is false: for every η > 0 and K the largest weight in Λ_n exceeds ηn+K with a probability that does not tend to 0. For the laws between this case and (I) we have no result.`
2. **cosmetic. Lemma C2(b).** The proof gives κN, N = n−1.
   Old: `(b) There is κ > 0 such that P(some π ∈ Π_max^{(n)} has fewer than κn turns) → 0.`
   New: `(b) There is κ > 0 such that P(some π ∈ Π_max^{(n)} has fewer than κ(n−1) turns) → 0.`
3. **cosmetic. Section 3, end.** Old: `+P(𝓑_N^c)+(N+1)^de^{−δ_4N} → 0. ∎`
   New: `+P(𝓑_N^c)+(N+1)^de^{−δ_4N} → 0, and 2^{δn} ≤ 2^{δ_4N} for δ = δ_4/2 and n ≥ 2. ∎`
4. **cosmetic. Section 3, two meanings of K.** Old: `take ε, K, a_0, b, D_0, m, R for this κ as in [A, Section 3] (law`
   New: `take ε, K_0, a_0, b, D_0, m, R for this κ as in [A, Section 3], where K_0 is the number K of [A], not the level K of Section 2 (law`; and `ω_{y*} < −K. By` becomes `ω_{y*} < −K_0. By`.
5. **cosmetic. Section 3, good turns.** [A] defines them for maximal paths. Old: `has at least κn/2 good turns. By [A, Lemma 5]`
   New: `has at least κn/2 good turns ((g1)–(g3) make sense for every directed path from 0 to x, and the proof of [A, Lemma 6] does not use that π is maximal). By [A, Lemma 5]`
6. **cosmetic. 2.2(a), blocked chords.** Old: `[B, Lemma 3.3] (with r_0 ≤ κn ≤ β′n/16) gives`
   New: `[B, Lemma 3.3], applied to every subset of 𝒞 with at least β′n/8 elements (r_0 is at most the number of turns, so r_0 ≤ κn ≤ β′n/16), gives`
7. **cosmetic. 2.1(a), uniformity.** Old: `By the weak law of large numbers for these two laws, with`
   New: `By the weak law of large numbers for these two laws (both groups have at least β′n and n/2 members), with`

## 4. Test
Program for (2.2) and for the triangle case, d = 2, N = 12 to 60, lower chords, exact integer weights, W_max^K by dynamic programming. (a) Random heavy negative weights: 16,682 rectangles with 18,260 unblocked chords, 495 triangles. (b) Critical weights (on the path just below −(M+1), good sites exactly −M, all other sites forbidden, so that only the replacements of the proof give a gain): 16,671 rectangles with 48,932 unblocked chords (up to 29 at once), 7,237 triangles, in 4,664 of them A_σ reaches level N. No failure: W_max^K ≥ W_π^K + |U|/4 always (in (b) the gain was at least 8 times |U|/4), the disjoint intervals had at least half of the length of the union, and in the triangle the gain was at least N−h. Case (a) alone says little, since there the gain was more than 50 times the claimed one. The probability statements were derived, not simulated.

## 5. Not checked
Novelty. The parts of [A] and [B] that are quoted were audited before (audit_hostile_A.md, audit_hostile_B.md).
