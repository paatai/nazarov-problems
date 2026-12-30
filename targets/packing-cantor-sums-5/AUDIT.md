Curated by Paata Ivanisvili

# AUDIT — target `packing-cantor-sums-5` (problem N191; 29 December 2026, PT)

**Subject.** Nazarov, Peres and Shmerkin (Israel J. Math. 187 (2012), arXiv:0905.3850, Section 5) ask whether C_a + C_b has positive packing measure of dimension s = d_a + d_b when log b/log a is irrational. The sheet had positivity for almost every pair, for comeager many b, for almost every badly approximable ratio in a range, and for Lebesgue-almost every dilation λ in C_a + λC_b (items (1)–(10)). This target gives exceptional sets of Hausdorff dimension 0 and a reduction for a given pair.

## Verdict (29 December 2026, 23:16 PT): VERIFIED (hostile audit and blind reconstruction passed; Theorem F′ passed a second reading)

**The problem stays PARTIAL.** Positivity is open for every pair with s < 1 that is given by a formula.

Notation: 0 < a, b < 1/2, s = d_a + d_b < 1, θ = log a/log b (α on the sheet and in the paper).

1. **Lemma 1, Theorem P (every pair).** The expected number of construction pieces of size a^n that project close to a random piece is at most C + C Σ_{J<n} S(J, n−J), where S(J,m) is the total weight 2^{−(number of nonzero digit differences)} of the near-coincidences of depth m at J. If this is bounded for infinitely many n, up to boundedly many J, then P^s(C_a + λC_b) > 0.
2. **Theorem E.** For a, b < 1/3 and θ irrational: dim_H{λ > 0 : P^s(C_a + λC_b) = 0} = 0. Known before: ≤ s (Peres–Simon–Solomyak).
3. **Theorem F.** For a < 1/3, [b_1,b_2] ⊂ (0,1/3), d_a + d_{b_2} < 1 and every Ahlfors regular measure of positive dimension on [b_1,b_2]: P^{d_a+d_b}(C_a + C_b) > 0 for almost every b.
4. **Theorem F′** (found by the hostile auditor, confirmed by a second reader). For every a < 1/3 the set of all b ∈ (0,1/2) with d_a + d_b < 1 and P^{d_a+d_b}(C_a + C_b) = 0 has Hausdorff dimension 0. It contains Theorem F. The range b ≥ 1/3 uses a theorem of Hochman.
5. **Lemma 2, Lemma 3, Theorem H (a, b algebraic).** Near-coincidences with at most M nonzero digits in each string occur at a bounded number of places J for most n (Matveev's theorem).
6. **Corollaries C, D, Proposition G, Corollary G.** For a given pair (θ of finite type, a, b < 1/3) positivity follows if the near-coincidences of depth > A log N with fewer than ρ·depth nonzero digits have bounded averages over N < n ≤ 2N along a sequence of N, for one A > 0 and one ρ > 0. For algebraic a, b those with at most M nonzero digits per string need not be counted.

## Files

| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | f0d7654da400580ebcf6c974eb871be2 | the audited text (403 lines), unchanged; the fixes below are carried out in the paper |
| `blind_statements_A.md` | ea267b3aea101966127144de00e086f1 | statements given to the blind reader |
| `audit_hostile_A.md` | d252de5966bc0d0622d8359d4956f2e9 | hostile audit, 22:53–23:08 PT; Section 6: Theorem F′ with proof |
| `blind_reconstruction_A.md` | d08c01e110a13019a583a5b22722e35e | blind reconstruction, level 1, 22:53–23:04 PT |
| `second_reader_Fprime.md` | 20082b7529a47d8fb9df5e4e4cba1b7a | second reading of Theorem F′, 23:13–23:16 PT |
| `code_audit_A/`, `code_blind_A/` | – | small sanity checks, no proof value |

The integrator is the hostile auditor of this target; so the paper needs readers who did not take part.

## Verdicts claim by claim

| Claim | Hostile audit | Blind reconstruction | In the paper |
|---|---|---|---|
| Lemma 1, Theorem P | VALID | PROVED | Lemma 3.1, Theorem 1.5 |
| Lemmas 4, 5 (tilted digit probabilities, Shmerkin's theorem) | VALID; quotation, weights and uniformity checked in arXiv:1609.07802v3 | own proof (Lemmas A, B) | Lemma 4.2, Proposition 4.3 |
| Theorem E | VALID | PROVED | Theorem 1.1 |
| Theorem F | VALID WITH FIXES 1, 2 | PROVED | contained in Theorem 1.2 / Corollary 1.3 |
| Lemma 2, Lemma 3, Theorem H | VALID (fix 3) | PROVED | Lemmas 8.2, 8.3, Theorem 1.6 |
| Corollary C, Corollary D, Proposition G, Corollary G | VALID; hypotheses weakened (item 8) | PROVED | Proposition 6.2, Theorem 1.7 |
| Theorem F′ | (author: the auditor) | second reader: VALID, replacements R1, R2 | Theorem 1.2 |
| "The printed question is not answered" | correct | consistent | Section 1.1, Section 9.3 |

## Fixes of the audit and where they were carried out

1. *Order of constants in Theorem F (cutting of I).* Not needed any more: the paper follows the blind reconstruction and R2, in which the dense part is bounded for each b separately; no cutting of I, no measurability of the constants.
2. *Windows in Theorem F.* Not needed any more: Theorem 1.2 uses no lower regularity.
3. *Lemma 2: C_3 ≥ 1, T > t.* The paper takes the version of the blind reconstruction (geometric intervals (Y^r, Y^{r+1}], Y = C_M log(2d) ≥ 2, one height estimate); the point does not occur there.
8. *Corollaries D and G: only pairs with N < J+m ≤ 2N.* Carried out in Theorem 1.7 and in item (13) of the sheet.
R1, R2 of the second reader: carried out in Section 6.3 (the Borel set E = {lim A_N = ∞}; dense part for each b).
Remark (d) of the audit (any A in place of c_G), confirmed by the second reader: carried out in Proposition 6.2 and Theorem 1.7.

## Differences between the paper and the audited texts (for the paper auditors)

- The function φ_m is not used. Lemma 3.1 bounds the expectation directly by S_λ(j,m), for all j ≥ 0; so J_λ, the continuity of φ_m, Koksma's inequality and Proposition G in its old form are not needed.
- Theorem 1.1 and Theorem 1.7 are stated under the separation condition (S) for the digits −1, 0, 1, which holds for a, b < 1/3 (constructor, Remark 8.1; audit, Section 6 (b)).
- Theorem 1.2 works with C_a + C_b itself and with large j, not with the subset C_a + b^{m_0}C_b (as in the blind reconstruction).
- Section 9.2 (the exceptional set of dilations is empty or dense) follows from the two inequalities in the proof of sheet item (9); the argument is known (Pourbarat, arXiv:1306.5880, for Hausdorff measures).

## Credits

P. Shmerkin (uniform L^q theorem); Y. Peres, K. Simon, B. Solomyak (averaging, lower densities and packing measure, bound s); P. Shmerkin and B. Solomyak (zero-dimensional exceptional set for Lebesgue measure when d_a + d_b > 1, the counterpart of Theorem E; this comparison was missing in the audit); M. Hochman (exponential separation outside dimension 0); E. M. Matveev; S. Hokanson (Lemma 4.3 of his preprint, model for Lemma 2); K. I. Eroğlu. The PSS article was not accessible; its Proposition 1.3 was checked through the quotation in T. Orponen, arXiv:1204.2121, formula (1.11). M. Pourbarat's papers arXiv:1306.5880v12 and arXiv:2411.14861v4 were searched: they do not treat packing measures.

Integration: 23:14–23:34 PT, 29 December 2026. See `INTEGRATION.md`.
