Curated by Paata Ivanisvili

# Paper audit 1: `paper/constant-section-perimeters-r3`, draft 1

22 December 2026, 15:23 PT (start 14:19 PT; the version of 15:08 PT, on which the merge is based, differs only in the outcome of the last run in Section 5, which was not finished then). Audited: `main.tex`, md5 `1be22960086bfe55fde1dfd396fed972` (draft 1), 15 pages, and `anc/`. At 15:06 PT the second auditor merged the fixes; I read the changes, see Section 9. My programs, their outputs and `fixes.diff` are in `code_audit1/`. No file of the author was changed.

## 1. Verdict

**ACCEPT WITH FIXES: 0 FATAL, 0 MAJOR, 4 MINOR** (Section 6; `code_audit1/fixes.diff`, tested: it applies, the paper compiles without warnings, 15 pages).

- Every statement and every step of every proof was derived again, in particular the reduction of the second blind reader (Lemmas 5.1 and 5.2, Section 3 below). No gap in the mathematics.
- `anc/run_all.sh` was run in a copy: all three outputs end with VERIFIED and agree with the files in `anc/`.
- The pointwise inequalities (6.3) were proved again with my own program in ball arithmetic. It uses the definitions (4.2), (4.3) and not the formulas (4.5)–(4.7).
- The table of Proposition 5.3 was proved again with a second program of mine, in ball arithmetic and with another reduction. So neither of the two finite verifications rests on one program.

## 2. Proofs, statement by statement

"Complete" means: I derived the statement and each step again, and there is no gap.

| Statement | Result | What was checked in particular |
|---|---|---|
| Corollary 2 | complete | |
| (2.4), Lemma 2.1 | complete | monotonicity of m, ι; in (c) the points of norm ϱ exist in both cases, q(0.54) = −0.0077, r > 0.5778; in (d) a_0 = ⟨v_0,τ⟩ |
| Lemma 3.1, (3.2), (3.3) | complete | acceleration −hh′τ, the sums over e, partial integration; the terms with Q_nn cancel |
| (3.4) | complete | the orientation (τ,n) → (−τ,−n) leaves ∂_τ[G] unchanged because G is odd |
| Lemma 3.2 | complete | multiplier (3.5), λ_l; in (b) the trace gives (Δ+2)w_0 = (Δ+2)w |
| Lemma 3.3 | complete | β_j(−2) = −4π(−1)^j j by the recursion; multiplier −8π²/λ_l at s = −2; the factor 1/4π |
| Lemma 3.4, (3.10) | complete | (3.8): div q = ∇ tr q, ⟨T,q⟩ = 2 det q, T(Qv,v) = pX det Q; (3.9): Lemma 3.1 with Ψ = Fξ² |
| Proposition 4.1 | complete | also numerically, see Section 4 |
| (4.4)–(4.7) | complete | all coefficients derived again by hand; my programs do not use them and give the same values |
| Lemma 5.1 | complete | dD_0/da_0 = 2 sinh(μ cos φ_0); Γκ = 1/(μ sin r) on the arc; the two segments lie on supporting lines |
| (5.4), (5.5) | complete | |
| **Lemma 5.2** | complete | Section 3 |
| Proposition 5.3 | complete (with the program) | Section 5 |
| Proposition 6.1, Steps 1–5 | complete (with the program) | majorant on the strip, aliasing, trapezoidal rule for (·)^−, directions: distance ≤ π/128, so the loss is ≤ \|b\|(1−cos(π/64)) |
| Section 7 | complete | (7.4): signs and the curvature term; constants do not depend on ε′; order of the limits; the limit of (ρ_ε, v_ε, A^{ρ_ε′}) is admissible because the limit plane supports K |

## 3. Lemma 5.2 (the reduction of the second blind reader)

- *Set R.* Convex; it contains both arcs. The first edge has a direction angle ≥ that of l_−, and later edges turn to the left; so the ray from W_{k−1} in (ii) meets l_+, or W_k can move outwards until |W_k| = M. The list of end points is complete.
- *Step 1 (i).* The radius on an edge is 1/(A/d+B) with A, B ≥ 0, hence concave in d. In a minimizer with the smallest number of vertices no vertex is flat, so d is not the lower end. If W_i moves towards l_+ with i < k, W_{i+1} becomes flat first.
- *(ii), (iii).* With K = Z_p+ρ_0−ρ_0Y_p/h one has det = KY−ρ_0(Y−Y_p), and the bracket and the constant follow. The substitution gives κ^{−2}∫2q²/(κ(1−q)+q) dq < κ^{−2}. At W_1 → E_1 the bracket stays finite. Correct.
- *Step 2.* The two identities for the triangle, Jensen's inequality, the reduction to β = π/2 and the final inequality (1−ζ)(2ζ+½) ≥ 0 are correct. The ratio 2 is attained in the limit x_1, x_2 → 0, β = π/2, so λ ≤ 2 cannot be improved by this argument.
- *Direct test* (`lemma52_test.py`): for 400 random (ρ_0,h,M,λ) the functional g−λe was minimized over convex polygons in R with up to 4 free vertices. The minimum was never below min(0, min G); the smallest difference is 10⁻⁹. In 150 of the cases min G < −0.001, so the test is not trivial.

## 4. Pointwise inequalities: own program

`own_point.cpp` (Arb, 100 bits; sums over nodes in double precision with upward rounding). Differences to `anc/verify_point.cpp`:
1. G is computed from (4.2), with the total derivatives of a·k(ρ,a²,b²), and L from (4.3). The division by X is done numerically, at X = 0 with a power series.
2. The left sides are computed at the corners of the cells [ρ_a,ρ_b]×[x_a,x_b]. A function f of (ρ,X) differs from its bilinear interpolation by at most Δρ²/8 sup|f_ρρ| + ΔX²/8 sup|f_XX|, and (·)^− is convex; so the minimum of the corners minus the error is a lower bound. The second derivatives are bounded with interval power series; for g = (G(X)−G(0))/X one uses g_XX = ∫t²G_XXX(tX)dt. For the product with δ, which is affine in ρ, the mixed term ¼|ΔP||Δδ| is added.
3. 96 nodes instead of 64, own majorant (error of |D|g below 2·10⁻⁹), 65 directions, and for the directions in between q(ω) = l_1q(ω_o)+l_2q(ω_{o+1})−½tr·(l_1+l_2−1).

| run | cells | not accepted | smallest lower bounds of the left sides: L_0, L_1, L_2 |
|---|---|---|---|
| x-step 0.01, 127 intervals (`own_point_1.txt`) | 14 247 | **0** | 0.0021 (needed 2⁻⁹ = 0.00195), 0.0161, 0.0102 |
| x-step 0.005, 254 intervals (`own_point_2.txt`) | 56 868 | **0** | **0.0071, 0.0180, 0.0129** |

Both runs cover 0.577 ≤ ρ ≤ M_0, 0 ≤ x ≤ x_max; x_max and log D are computed by the program itself. Input: `certificate.txt`, `lower_table.txt`, `mu_table.txt`. *Negative control:* with one coefficient of Φ_1 changed by 4.5 % or one of Θ_3 by 9 % the program does not accept.

*Floating point* (`own_identity.py`, written from (4.2), (4.3)): (1) Proposition 4.1 for two bodies without symmetry and for two sets of multipliers (Table 1; random): both sides agree to 2·10⁻¹¹. (2) For 1500 random (ρ,v), with the worst admissible function A: L_0/X ≥ 0.0110, L_1/X ≥ 0.0200, L_2/X ≥ 0.0154, the numbers of Section 8. At 7 points the certified bounds of `verify_point` are below these values, by at most 0.005.

## 5. The author's programs and Proposition 5.3

- *Read line by line:* `iv.h`, `gen_tables.py`, `verify_lower.cpp`, `verify_point.cpp`. They do what Sections 5 and 6 say. The coverings have no gaps (ρ_0-intervals, h, angles, pairs α ≤ β, x), and the directions of rounding are right. Table 1 agrees with `certificate.txt` (42 numbers).
- *Run:* rectangles 31 866 + 36 818 = 68 684, boxes 139 299 513, 36 715 rectangles in (ρ,x), as printed; 2 minutes of processor time.
- *Rounding mode.* `verify_lower.cpp` changes it around the calls of log, sin, cos, and the compiler does not promise to keep operations on their side of such a change. I compiled it without optimization, where this cannot happen: again VERIFIED, with the same 68 684 rectangles and 139 299 513 boxes. See fix 3. In a run of `verify_point.cpp` the mode is not changed after the start.
- **Second proof of the table of Proposition 5.3** (`own_lower.cpp`, `run_own_lower.sh`; Arb, 128 bits). It uses the other reduction (convex arcs with vertices on the circle |V| = max ρ), which I checked line by line in `targets/central-section-perimeters-3/check_planar_lower_1.md`, with ρ ≥ 0.577 and this table as target. ρ_0 ≤ 1.1: 138 539 + 59 713 cells, all accepted. ρ_0 ≥ 1.1: 190 912 cells, 1 055 left; 3 898 finer cells, 782 left; 4 927 still finer cells, **all accepted**. The table is close to the truth only near ρ_0 = 1.144, where the smallest A that I know lies 0.048 above it.
- `planar_test.py`: 60 000 random polygons satisfy Lemma 5.1 (smallest difference 0.013); 26 208 of them satisfy (5.4), (5.5) and lie above the table (smallest difference 0.019).

## 6. Issues

**MINOR 1 (Section 1.2, bodies of revolution).** As printed, the sentence on [HNRZ] is false: without "origin-symmetric" by [RY13, Theorem 2.4], whose examples can be bodies of revolution, and without "among such bodies" by [NU, Theorem 1], where one of the two bodies is a body of revolution. New: "two origin-symmetric star bodies of revolution with C¹ radial functions coincide if their central sections have equal perimeters". Also "origin-symmetric" in the next sentence.

**MINOR 2 (after Proposition 5.3).** The upper row is not rounded like the lower one: the values are 0.0531 and −0.4263, so 0.05 and −0.43 instead of 0.06 and −0.42. The rhombus has A = −1.00280…, not "−1.003…".

**MINOR 3 (Section 8, Arithmetic).** Say where the rounding mode is changed, and that the result does not depend on the optimization of the compiler (checked, see Section 5).

**MINOR 4 (Section 8).** "The last line of each output file begins with VERIFIED" is not true for `gen_tables.out`. The same in the comment of `anc/run_all.sh`, line 4 (please change it there; it is not in the diff).

*Outside this paper.* The abstracts of `central-section-perimeters` and `section-perimeters-nonuniqueness`, the list of open questions at the end of the first one and Section 1.4 of the second one still say that the case of a ball is open. They need a dated note when this paper is final.

## 7. Credit, literature, style

- Compared with the sources: Problem 3 of [ANRY23] (verbatim, p. 22), the sentence of [Gar26] (verbatim, p. 12) and its report on [HNRZ], [RYZ13, §3], [Rus08] (Conjecture 2, Theorem 7), the quotation from [Yas10, §1] (verbatim), [RY13, Theorem 2.4], and Theorems 1, 3, C and Corollary B.1 of [CSP], Theorem 1 of [NU]. Correct, except MINOR 1. Not seen: [Gar06] itself (number, page and Corollary 7.2.7 agree with [Yas10] and [RY13]), [HNRZ] (unpublished), [Gro96].
- A web search on 22 December 2026 found no earlier or parallel solution of the existence question. "New as far as we know" is fair.
- Title, abstract and introduction claim nothing beyond Theorem 1 and Corollary 2. The author line, pdfauthor and the acknowledgment are as required. The md5 table of `STATUS.md` is correct. No warnings, no overfull lines.

## 8. Files in `code_audit1/`

| File | md5 | Content |
|---|---|---|
| `own_point.cpp` | `a064549e1729a474f5d1b4731ad0bccb` | program of Section 4; outputs `own_point_1.txt`, `own_point_2.txt` |
| `own_lower.cpp` | `55ebb6778451f5eed32c2a02f7a45e2e` | second proof of Proposition 5.3; outputs `own_lower_1.txt` … `own_lower_5.txt`, cells left `own_lower_left1.txt` … `own_lower_left5.txt` |
| `run_own_lower.sh` | `d63bca84deb721ce4bceb7d4e8d89f60` | the five runs |
| `own_identity.py` | `588d1f009916069fbab83ec8e8d72e7b` | Proposition 4.1 and the left sides of (6.3) from the definitions; output `own_identity.txt` |
| `lemma52_test.py` | `fc8bc9c4b2ce1385fe990514780b0ab7` | Section 3; output `lemma52_test.txt` |
| `planar_test.py` | `bfc43e0d1990e4e83f26f60d74ebbd3d` | Section 5; output `planar_test.txt` |
| `fixes.diff` | `3b8dc9aa587882aece190458b8fcfe63` | the fixes of Section 6 for `main.tex` |

## 9. The merged version (`main.tex`, md5 `f39e665ce3bbef0d3476518e8a8dacf1`, 15:06 PT)

I compared it with draft 1 line by line. MINOR 1–4 are applied. The other changes are correct: Lemma 2.1 (c), (d) and Sections 5, 7 without the assumption that K is not the unit ball (for r ≥ 1 there is nothing to prove in (c)); "bounded measurable", "supremum norm"; the case "lower end" in Step 1 (i) of Lemma 5.2; the reference to (3.2) after (7.4); the new open question for C¹ star bodies (the case of bodies of revolution is Corollary B.1(b) of [CSP]). It compiles without warnings, 15 pages. The programs and data in `anc/` are unchanged (only a comment in `run_all.sh`). *One thing to do:* the bibliography cites version 2.1 of [CSP]; at 15:08 PT that folder contained version 2.
