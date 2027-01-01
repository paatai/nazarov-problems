Curated by Paata Ivanisvili

# AUDIT: target `turan-measurable-sharp` (problem N129; 29 December 2026, PT)

**Subject.** The best absolute constant A in Nazarov's inequality (∗), sup_I|p| ≤ (A|I|/|E|)^{n−1} sup_E|p|, for sums p of n exponentials with real frequencies, when E ⊂ I is an arbitrary measurable set. For intervals E the best constant is 4 (target `turan-exact-l2`). For measurable sets the question is open for n ≥ 3. This target has partial results only: N129 stays **partial**.

L = |I|, N = n − 1. H = hostile auditor, R = blind reader (level 1: statements only, own proofs), I = integrator (derived every step again). **The hostile auditor of the second report and the integrator are the same reader.**

## 1. First report, `constructor_A.md`: sets of small relative measure

| claim | H (16:59–17:53 PT) | R (17:18–18:05 PT) | where it is stated |
|---|---|---|---|
| Theorem A: for every η > 0 there is δ₀ > 0 such that (∗) holds with 4 + η for all n, all real frequencies and all E with \|E\| ≤ δ₀\|I\| | VALID WITH FIXES | PROVED | sheet, one sentence; no paper yet |
| Theorem A′: the same for level sets | VALID WITH FIXES (same fix; p ≢ 0) | PROVED (p ≢ 0) | not stated |
| Theorem B: δ^{n−1}G_n(δ) → 2^{2n−3} for fixed n | VALID | PROVED | used in Theorem R (Section 3) |

- **The gap and its repair.** The proof of Lemma 7(a) used that an interval on which arg Ξ has the total variation v contains at most 1 + v/2π points with Ξ = 1. This is false if arg Ξ is not monotone; H gives an explicit exponential sum. H also gives the complete repair with Jensen's formula (Issue 1; error 35ε_BN in place of 4ε_BN). `constructor_A.md` was not changed: read it together with `audit_hostile_A.md`, Section 3.
- **Second proof.** The proof of R is different (one frequency is removed at a time, with a fixed "canonical" probability measure on E). It does not use Lemma 7. So Theorem A does not depend on the repair.
- Not claimed: an explicit δ₀(η), or a constant for E with \|E\| > δ₀\|I\|.

## 2. Second report, `constructor_A2.md`: progressions and products

H = `audit_hostile_P.md`, 19:55–20:20 PT, fatal 0. R = `blind_reconstruction_P.md`, 19:55–20:49 PT.

| claim | H | R | paper `turan-measurable-progressions`, version 1.1 |
|---|---|---|---|
| Theorem P: frequencies in a progression with n terms, all E, all \|I\|: constant 4 | VALID; own proof with ½·4^N | PROVED with ½(4\|I\|/\|E\|)^N | Theorem 1.1 |
| ½·4^N is best possible for every N | own proof | PROVED | Theorem 1.1, Section 5.1 |
| strict inequality for p ≢ 0 | not examined | PROVED | Section 5.2 |
| Theorem P′: products of N factors with different steps | VALID for \|h_k\| ≤ 2/\|I\| | PROVED for \|h_k\| ≤ 2π/\|I\|, with ½ | Theorem 1.2(b) |
| example against the logarithmic mean, sin πt | VALID (limit 0.0215137…) | PROVED for every δ ∈ (0, 1) | Theorem 1.3(b) |
| the logarithmic mean form is true for polynomials | derived | not asked; it follows from his Section 5.3(ii) as h → 0 | Theorem 1.3(b) |
| Proposition 2: extremal sums | VALID | PROVED | Proposition 9.1 |
| logarithmic mean in the cyclic order (result of R, Section 5.3) | not examined | PROVED | Remark 7.1 |

I has checked every line of the table. Two results that R found in addition, Theorems U and Q, are in Section 4.

**Which proof was taken.** The proof of R, because it is shorter and gives the exact number for every N: concavity of the sine for one factor, the cut of I at the maximum point t₀, Chebyshev's theorem. It uses no quoted theorem on the circle. H and the constructor use Pólya's inequality for short steps and the theorem of Tikhonov and Yuditskii for long ones; this is now only Remark 4.1 of the paper. The integrator simplified the lemma on one factor and the case \|I\| > 2π/h (list of all deviations: `STATUS.md` of the paper). Nobody else has read these parts yet. *(Added on 31 December 2026: both auditors of version 1.1 of `paper/turan-measurable-progressions` have derived them again: valid, see `AUDIT_paper_1.md` and `AUDIT_paper_2.md` there.)*

**Not taken into the paper** (R, all read by I, correct): Section 5.1 (second proof with the two quoted theorems), 5.2 (a direct estimate on the circle), 5.3(ii) (the linear order is also admissible for \|h_k\| ≤ π/\|I\|).

### Fixes asked for by H

| fix | content | carried out |
|---|---|---|
| I1 (credit) | the estimate for the circle is due to Andrievskii (2002, (1.7)–(1.8)); Ganzburg (2012, Theorem 1) for even degree | paper, Section 1.3, "One period"; sheet, section on known results, and bibliography [And], [Gan], [TY] |
| I2 | "4 + o(1)" if the frequencies fill a progression up to o(n) places | the remark is not used |
| I3, I7 | the case sup_E\|p\| = 0; the constant in Pólya's inequality | not needed: paper, Section 4, M₀ > 0 and no division by sup_E\|p\| |
| I4 | 4/π for long intervals only as a limit | paper, Remark 4.1 states exact inequalities |
| I5 | why E has no points near the maximum point | paper, Proposition 9.1, first sentence of the proof |
| I6 | the maximum at an end point of I is no restriction | paper, paragraph after Proposition 9.1 |

## 3. Third report, `constructor_A3.md`: Theorem R (reduction for general frequencies)

Checked by I only (all parts (a)–(d), 29 December 2026); **no hostile audit and no blind reconstruction**. Result: correct. It uses Nazarov's Theorem 1.5 and Theorem B of Section 1. For frequencies in an interval of length K(n−1)/\|I\| it reduces the constant 4 (with a factor C√n) to one inequality for extremal pairs: \|E\| ess sup_E\|p\|² ≥ (2n−1)∫_E\|p\|². I confirmed this inequality for algebraic polynomials (scaling argument; `code_integration/polyS.py`, N ≤ 8). **For exponential sums it is not proved**, so nothing follows for the constant. The sheet mentions it as a remark and says that only one reader has checked it. It is not in the paper.

## 4. Theorems U and Q: products with arbitrary real steps (found by the blind reader of the second report)

p is a product of N factors a_k + b_ke^{ih_kt} with arbitrary real h_k, E ⊂ I is measurable, \|E\| > 0.

HQ = `audit_hostile_Q.md` (another reader than H/I), 21:03–21:20 PT. R = `blind_reconstruction_P.md`, Sections 5.4 and 5.5. R2 = second blind reader, level 1, `blind_reconstruction_Q.md`.

| claim | R | HQ | I | R2 | paper, version 1.1 |
|---|---|---|---|---|---|
| Theorem U: sup_I\|p\| ≤ (2e\|I\|/\|E\|)^N exp(\|E\|^{−1}∫_E log\|p\|); 2e is best possible for every N | proof | VALID | correct | PROVED, level 1 | Proposition 1.4 |
| Theorem Q: sup_I\|p\| ≤ (4\|I\|/\|E\|)^N sup_E\|p\| | proof | VALID | correct | PROVED, level 1 (own proof: one measure on E for all factors, the arcsine law transplanted to E) | Theorem 1.2(a) |
| logarithmic form of Theorem Q, with a measure μ on E that depends only on E, I and t₀ | contained in the proof | contained in the proof | correct | — | Theorem 1.3(a) |

The verdict of R2 on Theorems U and Q was entered here, on the sheet and in INTEGRATION.md on 29 December 2026, 22:20 PT (md5 of the report: a4d86043a6ff4d34889089c6e9fa821f).

**Which proof was taken.** For Theorem Q the short proof of HQ (Section 5 of his report). It replaces Lemma 8, the parameter s = 0.36 and the two cases m = 2, m ≥ 3 of R by one average over a probability measure λ. The last inequality is 4/√(πe) = 1.3688 < log 4 = 1.3863 (in the first proof the reserve was 0.005). This text has two readers: its author HQ and I. I derived every step again and tested it with an own program (`code_integration/short_Q.py`): no gap, no violation. For Theorem U the proof of R, unchanged.

**Cosmetic points of HQ**

| point | carried out |
|---|---|
| 1. p ≢ 0 in Theorem U | paper, Proposition 1.4 |
| 2. what happens outside the neighbourhoods of the minimum points | paper: (6.6) is stated for all t, because log(1/g) ≤ 0 there by (6.3) |
| 3. the maximum over all W > 0; existence of the integral of log M | paper, proof of Lemma 6.1(b) |
| 4. the division of E at t₀ is essential | paper, text after Theorem 1.3; sheet, last sentence of the item on progressions |

**Not proved:** the factor ½ in Theorem Q. HQ found no counterexample in 840 optimised products (N ≤ 12). The paper asks it as a question (Section 9).

**Names.** "Theorem U" here is not the Theorem U of the target `turan-measurable-all-ratios`.

## 5. Files

| file | md5 | content |
|---|---|---|
| `constructor_A.md` | 93b863017dfc0849b373cdb651638b1a | first report: Theorems A, A′, B |
| `blind_statements_A.md` | 1d283fd074caaa5a1370e1120570fab7 | statements for the blind reader |
| `audit_hostile_A.md` | 740fab906d3f81d19ac25d413c1742ac | hostile audit; contains the repair of Lemma 7(a) |
| `blind_reconstruction_A.md` | 9b3c7d128b3d7ebde7b60bbd8bc87c67 | blind reconstruction, different proof |
| `constructor_A2.md` | eb314d91eb5d6971bf4797b208208cfc | second report: Theorems P, P′, example, Proposition 2 |
| `statements_A2.md` | a9c6b4087f79839133f10de7a34165ff | statements for the blind reader |
| `audit_hostile_P.md` | d115e91e0549ddb64cd3fe42f3a1c4b3 | hostile audit; programs `code_audit_P/` |
| `blind_reconstruction_P.md` | d6a018b12a4cbe183b7e5351a0e645e6 | blind reconstruction, with Theorems U and Q; programs `code_blind_P/` |
| `constructor_A3.md` | e3d1b008ab0919601d65b7809245d1db | third report: Theorem R |
| `statements_A3.md` | d6e3f2616b753f88cce0ff1eed4a3bce | its statements |
| `audit_hostile_Q.md` | a05731a89ce08dc51084a082837e3c9d | hostile audit of Theorems U and Q, with the short proof; programs `code_audit_Q/` |
| `NOTE.md` | 324c9a275066824289204b3ae99ce1e0 | note of the coordinator |
| `blind_reconstruction_Q.md` | a4d86043a6ff4d34889089c6e9fa821f | second blind reconstruction of Theorems U and Q; programs `code_blind_Q/` |

Programs of the integrator, `code_integration/` (numerical tests, not part of any proof; the output of `x.py` is `x_output.txt`; all but `remez_prog.py` were run again from this folder on 29 December 2026):

| program | content | result |
|---|---|---|
| `short_Q.py` | Section 6 of the paper: Lemma 6.1(a), (b); Lemma 6.2 for 18,846 random configurations; κ(K) ≤ mK/(1+q); (6.9) | no violation |
| `check_paper.py` | Theorem 1.3(a), Remark 7.1, Proposition 1.4 and the bound (4.3), 6000 random cases, N ≤ 4 | no violation |
| `verify_blind.py` | lemmas and theorems of `blind_reconstruction_P.md` | no violation |
| `geom.py` | the inequality (3.6) for one factor, many positions of I and t₀ | no violation |
| `theoremQ_check.py` | numbers of the first (long) proof of Theorem Q; direct tests with N ≤ 8 | no violation |
| `polyS.py` | the inequality of Section 3 for polynomials | true for N ≤ 8 |
| `remez_prog.py` (needs `lp.py`) | is T_N(2r − 1) the right bound for progressions? N ≤ 5 | quotients up to 1.01, all at \|E\| = \|I\|, where the true quotient is 1 (grid error); so no violation; open, (9.1) of the paper |

## 6. What remains

1. (Done) The second blind reader has proved Theorems U and Q at level 1.
2. (Done: version 1.2 is final, two independent paper audits, 29 December 2026, 23:03 PT. Version 1.3, 30 December 2026: only the abstract changed. Section 10 is verified: blind reconstruction with a different proof, all four claims PROVED (`blind_reconstruction_O1.md`).) An independent audit of the paper. Points of attack: `STATUS.md` of the paper.
3. Theorem R: a second reader, if it is used for more than a remark.
4. Open: whether (∗) holds with A = 4 for all sums with n ≥ 3 terms, all real frequencies and all measurable sets. Known now: yes for products of n − 1 factors with two terms (in particular for progressions with n terms), and 4 + o(1) as \|E\|/\|I\| → 0. Known from the literature for all frequencies: 316.
