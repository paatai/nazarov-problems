Curated by Paata Ivanisvili

# Paper audit 1 — paper/busemann-petty-8-dimensions-five-six

Tuesday 22 December 2026, Pacific time. First version 16:22 PT, final version 16:30 PT.
Object: `main.tex` md5 87e212088f2806bc0555cbfaa93e617a (written 15:55 PT; md5 at the start of the audit and at the end), 899 lines, 19 pages. All lines were read, including the bibliography. The request named md5 90c4e48123be8e0cdf6a713de4fe02c2; that version differs from the audited one
only in two sentences of the introduction (Section 1.3, item (1), and the last sentence of Section 1.4). I compared both versions; the new sentences are correct and better.

**Verdict: ACCEPT WITH FIXES. FATAL 0, MAJOR 0, MINOR 14.** All numbered statements are correct and all proofs are complete. The places that had fewer than two readers (Section 8, Section 7.5, Lemmas 4.1, 4.2, 6.4) were derived again line by line: each of these proofs is complete and correct (Section 2).
All verifying programs were run once: all certificates are verified. The 14 points concern one superfluous hypothesis that the computation does not satisfy literally (issues 1, 2), places where the text does not describe the programs exactly (3–8, 11, 12), rounding in a table (9), one sentence that is true only
for the first proof (10), a missing credit (13), and a check in the two programs for n = 5 that is strict only up to rounding (14, without consequence for the proof). The exact old and new texts are in `code_audit1/changes.md` (md5 7000c799887e8a5f80ff40036064675b).

## 1. Statements and proofs, line by line

| Item | Verdict | What was checked in particular |
|---|---|---|
| Section 2.1, (2.1)–(2.6) | correct | signs and constants of (2.2), (2.3); the kernel bound in (2.4); (2.5) and the Jacobian ρ^{n−1}z |
| **Proposition 2.1** | proof complete and correct | integrability of a^{n+1}P(h̄) (h̄ has values in a compact interval of (0,∞)); X ≥ 1, X ≤ Ā, e₀ ≥ 0; the direction of all inequalities |
| Remark 2.2 (a), (b) | correct | (b): both sides multiplied by 2ℓ^{−(n−1)}; this gives (7.2) for n = 6 |
| Section 2.3, linear invariance, (2.10) | proof complete and correct | homogeneity −n of the integrand; density of differences of support functions |
| Sign change principle; Lemma 3.1 (a)–(f), (3.5) | proof complete and correct | every case with h(u) < b and h(u) > b; the convention f_u = 0 outside [−h(u), h(u)] |
| Lemma 3.2 (a), (b), (3.6) | proof complete and correct | the claim on the sign pattern −, +, −, all special cases (β = 1, βb > h(u), h(u) > b); measurability of β_u |
| **Lemma 4.1**, (4.3), (4.4) | **proof complete and correct** | Section 2.1 below |
| **Lemma 4.2** and the remark after it | **proof complete and correct** | Section 2.1 |
| Lemma 4.3, (4.6) | proof complete and correct | concavity of Λ(·,θ) up to μ = 1; levels with X_j ≤ s_b y_i |
| Section 5.1, (5.1)–(5.5) | correct | see issue 2 |
| Proposition 5.1 (a)–(c), (E1)–(E3) | proof complete and correct | a ∈ I; 1+E U > 0; case D₁ < 0; the certificates of (E3) may use the inequalities proved before; see issue 1 |
| Lemmas 6.1, 6.2, Proposition 6.3 | proof complete and correct | boundary terms for p ≥ 1, the constant (n−1)(n−2)/6; the kernel 1/sin θ; (6.4); the splitting f = f̂ + f̃ |
| **Lemma 6.4**, (6.5) | **proof complete and correct** | Section 2.1 |
| Section 7.1, Tables 1 and 2 | correct | all numbers compared with the files and the outputs; see issue 9 |
| Remark 7.1 | correct | the inequality has a margin of 0.08; see issue 10 |
| Sections 7.2, 7.3 | correct up to issues 3–8 | Section 3 below |
| Section 7.4, **Theorem 1** | proof complete and correct, with the computation | the cells cover all (λ, N) |
| **Section 7.5** (second proof for n = 6) | **proof complete and correct**, with its computation | Section 2.2 |
| **Proposition 8.1**, (8.2) | **proof complete and correct** | Section 2.3 |
| **Theorem 2(a)** with η_n | **proof complete and correct** | Section 2.3 |
| **Lemmas 8.2, 8.3** | **proof complete and correct** | Section 2.3 |
| **Theorem 2(b)** with ε_n | **proof complete and correct** | Section 2.3 |

## 2. The places with fewer than two readers

### 2.1 Lemmas 4.1, 4.2, 6.4
*Lemma 4.1.* |∇ω(ρ)|² = kρ^{n−3}|∇ρ|² = kρ^{n−1}(z²−1). By (2.5) and h ≥ r₀, 1 ≤ z ≤ ρ/r₀, so v = z is admissible in (4.2). P(ρ/(ℓz)) ≥ P(ρ/(s_a z)) because P is nonincreasing and ℓ ≥ s_a. The last statement: k(x)(v+1) ≤ 1 for r₁ ≤ r₀ and v ≤ x/r₀. The derivatives of (4.3) and (4.4) were checked by hand and
numerically. The argument of P in (4.2) is never smaller than r₀/s_a; this matters for issue 3.
*Lemma 4.2.* |f₂| ≤ F by (2.4), 2zb−b² ≤ L_S(z) for |b| ≤ F, and E f f₂ = E f₂². The case S = ∞ is included. The iteration (first S = ∞, then the bound itself) is correct, because the lemma needs only ‖f₂‖ ≤ S.
*Lemma 6.4.* The remainder in Taylor's formula has the right sign for ξ ≥ 0; the discriminant gives −(n+1)²ξ²/(4C). The hypothesis C ≥ (n+1)/2 is not needed for the inequality; it only makes the bound useful. (6.5): the derivative in x vanishes only at x = 1/v, and
v^{n+1} − ((n+1)/n)vⁿ + 1/n = (v−1)²·(1/n)Σ i v^{i−1} (compared coefficient by coefficient).

### 2.2 Section 7.5
(7.1) is (2.8) with P = (1−x)²/(2x), multiplied by 2, and with the majorant. (7.2) follows from Remark 2.2(b), because (4/(n−2)²)|∇ρ^{(n−2)/2}|² = ¼|∇ρ²|² and ℓ⁴ = N^{2/3}. Degree two: (x+y)² ≤ (1+ε)x²+(1+1/ε)y², and ‖(Q̃)₂‖² ≤ 20B_Q E Q̃ by the second part of (2.4). In "One cell" the energy term is
¼(32(Eρ⁴−(Eρ²)²) − 20‖(ρ²)₂‖²), so the coefficients 8 and 5 are right; the tangent of N^{2/3} at N₀ is above the function; the signs of all terms with N_a, N_b are right (δ ≥ 0, C ≥ 0, Br ≥ 0). For the two cells with λ ≤ 1.03: m₁ ≤ Eρ² ≤ 1 and the product (Eρ²−m₁)(1−Eρ²) ≥ 0; any multiple of y may be subtracted. ψ′(b) = 1/x_v − x_v,
and ψ″ is as stated. In the ball cells δ = β = 0, k₀ = N₀ = 1, d₀ = 0 in the text and in both programs; then the left side of (7.4) minus ½(x−1)² vanishes to second order at x = 1.
*Own program from the text alone* (`second_proof_from_the_text.py`, floating point, not part of the proof): all 105 cells and the 44 pairs of bounds N_−, N_+ are confirmed; the smallest value of F+Σηh−m₁y is 0.0012, the smallest quotient in (7.4) is 1.66 (½ is needed), the smallest slack in (7.1) is 2.5·10⁻⁸, and the cells cover all (λ, N).

### 2.3 Section 8 (Theorem 2 with η_n and ε_n)
*Proposition 8.1.* The indices in the Alexandrov–Fenchel inequality are right: V₂/V₁ ≥ V_n/V_{n−1} = 1−μ and V_n/V₀ ≥ (V_n/V_{n−1})ⁿ. The formula for V₂ holds for all convex bodies by the approximation in the text.
*Theorem 2(a).* Step 0–4 were derived again. In Step 2, ½θΘ ≤ 0.0889 and 0.16096/n ≤ 0.162/n; 0.0068+0.0889 ≤ 0.096. In Step 3 the sign of the term of degree 4 is used correctly, degrees 8, 12, … also have the good sign, and ν_k ≤ ν₆ for the others; ηC_* ≤ 0.0472 for n ≤ 41 and ≤ 0.0510 for n ≥ 42 (the true maximum is 0.0493 at n = 42);
9Θ²·0.052 ≤ 0.6233 < 0.63. In Step 4 the two quadratic inequalities give v < 0.7382 for n ≤ 9 (with v = 0.74 the right side is 4.4693 < 4.5) and v < 0.4234 for n ≥ 10 (with v = 0.43 it is 2.7770 < 3). The final factor is 0.1301 < 1.
*Lemma 8.2.* The normalisation of the density y^{−1/2}(1+y)^{−n/2}, the use of Σλ_i = 0, the bounds for L′, and the mean (n−1)/(n(n+2)) are right; E⟨Aw,w⟩² = (2|A|²+(tr A)²)/(n(n+2)).
*Lemma 8.3.* The maximum is attained at an interior point (0.0262·2.05 < 0.054 < 0.1); the perturbation e^{H₀}e^{2τM}e^{H₀} stays in the admissible set for small τ; (8.9) gives exactly (ρ_{TK}^{n−1})₂ = 0; the steps 0.0193, 0.0151, c(0.0151) < 1.112 are right.
*Theorem 2(b).* The four ranges of n were computed again; ε_n changes its formula at n = 46, η_n at n = 42; the largest value of (e^ζ−1)/η_n is 0.9783 (n = 46).
All numbers were computed for 3 ≤ n ≤ 20000 (`section8_numbers.py`); for larger n the estimates of the text are monotone. Numerical tests on 719 bodies of revolution (Proposition 8.1), on random matrices (Lemma 8.2) and on 40 star bodies in ℝ³ (Lemma 8.3; convexity is not used in its proof) are in `lemmas_numerically.txt`; no contradiction.

## 3. The text and the programs
Compared line by line: `verify5.cpp`, `verify6.cpp`, `region6.cpp`, `second_n6.py`, `second_n6.cpp`, the four `convert*.py`, and the three second verifications `verify_*.py`. The formulas for r₀, R₀, s_a, s_b, s_min, s_max, ĥ, χ_*, I, the list (5.3), ω, g, P, γ, Br, W, U, F, D_T, the function F of Proposition 6.3 and all functions of
Section 7.5 agree with the text, with the right direction of rounding. The differences are issues 1–8, 11, 12 and 14; none of them touches the proof. In particular:
- `verify6.cpp` evaluates the expression in (4.2) in ordinary double precision and subtracts 10⁻¹². This is allowed: P ≤ 50 is enforced, v < 3.2, k < 1, so all terms are below 200 and the rounding errors are together below 10⁻¹³ (issue 5). The search for the index of the step of P is also safe: the argument is rounded upward strictly.
- `verify6.cpp` checks that there are no gaps in λ and prints the first and the last end point (1.0029999999999999 and 2.666666666666667 > 8/3); the comparison with 8/3 and with the end of `region6.cpp` is made by the reader of the output. Correct; no change is necessary.
- `verify5.cpp` compares the last end point with 7/3 only up to 10⁻¹⁵, but it prints it: 2.3333333333333335 > 7/3. Correct.
- *Covering in N for n = 5.* The certificate gives N ≤ 1+m₀. `verify5.cpp` (line 116) accepts the end t of the covering if 1+m₀ ≤ t up to two units in the last place, and `verify_n5.py` compares with the rounded number 1+m₀. In exact arithmetic t < 1+m₀ in 16 of the 31 intervals of λ; the difference is at most 1.2·10⁻¹⁶
  (`covering_n5.txt`). This has no consequence: the certificates hold with a margin of at least 4.3·10⁻⁵, so N < t. I repeated both verifications with this inequality strengthened by 10⁻¹² and with exact comparisons (`strict_covering_n5.diff`): ALL PROVED, 235 of 235, and the outputs do not change (issue 14).
  For n = 6 all comparisons in `verify6.cpp`, `region6.cpp` and `second_n6.py` are rigorous.

*Numbers of the text against the files* (`text_against_files.txt`, `count_multipliers.txt`): Table 1, Table 2, "80 cells", "84 cells", "82 cells", "152 of the cells", "three cells", the ranges of δ, β, C, the numbers of boxes, "44 intervals", "105 cells", "102 cells" are right.

## 4. Runs of the programs (once, one process)

| Program | Result | Time | Compared with the stored output |
|---|---|---|---|
| `convert5.py`, `verify5.cpp` | ALL PROVED, 235 of 235 entries | 11 s | identical |
| `convert_region6.py`, `region6.cpp` | REGION PROVED | < 1 s | identical |
| `convert6.py`, `verify6.cpp` | ALL PROVED, 368 of 368 records | 103 s | identical |
| `second_n6.py` | ALL VERIFIED, 105 cells | 73 s | identical up to times |
| `convert_second_n6.py`, `second_n6.cpp` | ALL VERIFIED | 14 s | identical |
| `verify_n5.py` | 235 of 235 verified, covering complete | 24 s | identical |
| `verify_n6.py` | 368 of 368 verified, covering complete | 187 s | identical up to times |
| `verify_region_n6.py` | ALL VERIFIED | 2 s | identical |

("Identical": apart from the first line of the stored files, which names the curator.)

## 5. Issues (all MINOR); exact old and new texts in `code_audit1/changes.md`

1. **Proposition 5.1, hypothesis b ≥ b′.** In two cells for n = 6 (records 344 and 360) the computed numbers satisfy b′ > b. Then the cell is empty, so the conclusion is true, but the hypothesis as written is not satisfied. The proof does not use b′ ≤ b; delete it.
2. **Section 5.1, λ_b ≤ (n+2)/3.** The last λ_b of the computation is the double precision number above 7/3 (above 8/3). The upper bound is never used; delete it.
3. **Section 7.1.** P has to be defined and nonincreasing on (0,∞); its values on (0, r₀/s_b) are missing. They are never used (Section 2.1).
4. **Section 7.2(4).** The minimum in the definition of P_i can be over the empty set; the program then uses 1 or 0. Say it.
5. **Section 7.2, first paragraph and (5).** "This is done in interval arithmetic" has one exception, the function g in `verify6.cpp`. Say it, with the reason why it is safe.
6. **Section 7.2, first paragraph.** exp is widened by about 45 units, not by eight: "at least eight units".
7. **Section 7.3.** `convert6.py` is not only a change of the format; it adds the levels X_j, which are not in the certificate file.
8. **Section 7.3.** In the second verification not only (5.7) and (6.2) are treated in double precision, but also g, the caps and the numbers A_p+l_p s_max.
9. **Table 1.** C is rounded downward for n = 5 (5.578736… → 5.5787) and upward for n = 6 (8.718347… → 8.7184). Round upward in both cases and state the directions of rounding.
10. **Remark 7.1, last sentence.** "In all certificates at most five of the multipliers are different from zero" is true for the first proof (at most 4 for n = 5, at most 5 for n = 6); the certificates of Section 7.5 have up to 11.
11. **Section 7.5.** p = 20 does not occur in the third line of (5.3); "functions of the form in its third line".
12. **Section 7.5.** The script `convert_second_n6.py` is not mentioned.
13. **Section 1.2, credit.** The planar case was stated without proof already by Petty in 1955, p. 279: "It is also true that if a Minkowski circle has constant curvature then the geometry is euclidean. However, this will be shown elsewhere." [ANRY21] and both companion papers cite him. Add the citation and the bibliography item.
14. **Programs for n = 5** (`verify5.cpp`, `verify_n5.py`; the text of Section 7.2(8) is exact only with this change). The covering in N is checked only up to about 4·10⁻¹⁶ (Section 3). Apply `code_audit1/strict_covering_n5.diff` (tested; outputs unchanged); or, if the programs are not to be touched, use the
   sentence for Section 7.2(8) at the end of `changes.md`.

## 6. Credits, bibliography, house style
- Problem 8 and the interpretation in normed spaces are quoted exactly from Busemann–Petty 1956, p. 92 (compared with the scan). Petty 1955, p. 279: see issue 13. The data of the seven references with a DOI agree with the Crossref records.
- [ANRY21] is credited for the local theorem, for the weak form of (P8), for the linear invariance and for the use of the isotropic position. [BMS19, Theorem 6.2] is right for the plane. [Iv1, Theorem 1], [Iv2, Theorem 2] and [Iv3, Theorem 1] are the right statements of the companion papers.
- Novelty is claimed carefully ("as far as we know"), and the open range 7 ≤ n < n₀ is stated correctly in the abstract, in Sections 1.2 and 1.4.
- Author line, metadata of the PDF and the sentence in the acknowledgments are as prescribed. No internal words and no e-mail addresses in `main.tex` and in `code/`.
- The changed copy compiles without warnings: 19 pages, no undefined references, no overfull or underfull boxes.

## 7. Remarks without a change in main.tex
1. `paper/busemann-petty-8` and `paper/busemann-petty-high-dimensions` still say that Problem 8 is open for 6 ≤ n < n₀ (STATUS.md, "Open points"). They should be updated when this paper is final.
2. After this audit STATUS.md can say for Theorem 2, Section 7.5 and Lemmas 4.1, 4.2, 6.4: one more complete reading (paper audit 1), proofs complete and correct.
3. I have no optional addition: no stronger statement was looked for (the rules say not to chase constants).

## 8. Files in `code_audit1/`
`changes.md` (16 texts for issues 1–13, and a note on issue 14), `apply_changes.py` (checks that every old text occurs exactly once and writes a changed copy), `strict_covering_n5.diff` (issue 14); own scripts with outputs: `covering_n5`, `section8_numbers`, `second_proof_from_the_text`, `text_against_files`, `count_multipliers`, `lemmas_numerically`, `bodies` (Lemmas 3.1, 3.2 on the cube and the cross-polytope in ℝ⁵, ℝ⁶).
