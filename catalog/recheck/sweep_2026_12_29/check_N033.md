Curated by Paata Ivanisvili

# N033: check of a preprint that determines the constant c (29 December 2026, one automated reader)

**Text.** Lluis Eriksson, *The sharp Gaussian comparison constant for dyadic martingales with bounded square function*, AIRR.SCIENCE ARR-2026-2M2WDV9TGY8A4SVH, version 1, 26 December 2026, 15 pages; https://airr.science/papers/ARR-2026-2M2WDV9TGY8A4SVH/ . Working paper, not refereed; automated assistance disclosed. No other text on this question was found (arXiv, Hexagon, Zenodo, aiXiv, AIRR, the other collections of the report).

**Statement (Theorem 1), in the notation of the sheet.** s = √3, Q(x) = Φ(x)/√(2π) (normal tail), M(a,b) = (a+b)/√(4+(b−a)²). Put F₀ = Q on [1,∞) and, for 1 ≤ a < s,

F_{n+1}(a) = min_{b ∈ I(a)} { 2F_n(M(a,b)) − Q(b) },  F_{n+1} = Q on [s,∞),

where I(a) is an explicit short interval; the minimum over all b ≥ s is the same. Then F_n decreases to a limit F with 0 ≤ F_n − F ≤ 16⁻ⁿ(s−a)⁵, and

𝔹 = C·Q on [√3,∞) with C = 1/(2F(1)) = 3.223805900304169219804067605349188657847282217…

So **c = C/√(2π) = 1.286112477438938997772157301903210333769684…** The sheet has 1.286112477243 ≤ c ≤ 1.286114748407 (upper bound conditional) and the uncertified value 1.28611247743893. They agree.

**Does it answer the question?** The source says that the exact value of c is unknown. The sheet asks for "a closed form, or a characterization from which it can be computed exactly". Theorem 1 is such a characterization: a fixed point of an explicit contraction, with a proved rate and 45 proved decimals. It is not a closed form. The second open item of the sheet, an upper bound that does not use the computer-assisted identity 𝔹 = 1 − 𝔄⁻¹ on [0,1], is also settled: the proof uses only 𝔹(1) = ½ and the majorant 1/(1+x²).

**N034.** Partial information only: 𝔹 ≤ C·F on [1,∞); 𝔹(a_i) = C·F(a_i) at the points a₀ = 1, a_{i+1} = M(a_i, b_i), where b_i is the minimizer for a_i (so 𝔹 is known exactly at infinitely many points of [1,√3)); Theorem 6: liminf_{x↑√3} (C·Q(x) − 𝔹(x))/(C·φ(√3)(√3−x)⁵) = 0.0819728…, the limsup is finite. The author says that 𝔹 between these points is open.

## What was checked

All pages were read, and the following steps were redone.

1. **Lemma 2** (𝔹/Q is non-decreasing on [0,∞) and constant on [√3,∞)): the drift of the normalized state is at least yτ²/2, so the exit time is O(τ⁻²); the error per step is O(τ³) because Q″+xQ′ = 0. For x ≥ √3 the sign of the τ-derivative of Q(a)+Q(b) follows from 3^j ≥ 2j+1. The least-majorant argument for the second half is right. This reproves facts of the source.
2. **Section 3.** The formulas for ∂m/∂a, ∂m/∂b, R_a = (U/V)P_b, m²−1 = (ab−1)/(1+h²), equation (12), ∂P/∂h and the three polynomials p, q, w were verified symbolically (`check_N033_sym.py`).
3. **Lemma 3** (all sign conditions): the 16 polynomial tests of Section 6 were programmed independently from the printed description, in exact rational arithmetic (`check_N033_poly.py`). All pass; all 16 bidegrees agree with the printed ones. The reductions of the inequalities (6)–(8), of the bounds for log U, log V, log d and of k ≤ c/e to these polynomials were redone by hand.
4. **Lemma 4** (17/25·(s−a)³ ≤ L_n′(a) ≤ 5/2·(s−a)³, unique interior minimum, independence of the interval): each inequality was followed, including the cases V ≤ 0, z > z₊ and the sum 5/16 + 35/16 = 5/2. The contraction factor 2·(1/2)⁵ = 1/16 is right.
5. **Lemma 5** (D on (−∞,1], c_*F on [1,∞) is a majorant): the cases m ≤ 1; a ≥ 1; 0 < a ≤ 7/10; 7/10 ≤ a < 1 were followed; the bounds (17)–(20) were recomputed.
6. **Section 5**: 𝔹 ≤ C·F_n for all n by induction gives ½ = 𝔹(1) ≤ C·F(1); Lemma 5 gives C ≤ 1/(2F(1)). Both directions are right, also the statement on the contact points.
7. **Decimals**: the recursion (21)–(23) was evaluated with 150 digits (`check_N033_dec.py`, ordinary, not interval arithmetic): d₀ = 2.05·10⁻⁴⁹, 10⁴⁵·C lies between N + 0.4922 and N + 0.4965 with the printed integer N. An independent value iteration on a grid in double precision (`check_N033_iter.py`) gives 3.2238059003042.
8. Theorem 6 and Corollary 7 (crossing probabilities for conditionally symmetric increments) were read; the constant 0.0819728 agrees with the numerical values of (Q−F)/(φ(√3)(√3−a)⁵).

**Result: no gap found.** The formal proof (Lean) that accompanies the text covers only parts and was not run. A second independent reading is still needed under the rules of this project.

**Date.** The posted version is of 26 December 2026. Our bounds (6 December) are earlier but do not determine c.

**Version 2 (note of 31 December 2026, 07:00 PT).** The author posted a second version on 30 December 2026, 19:11 PT (31 December, 03:11 UTC; 18 pages, called a major revision). The text was compared with version 1; it was not read completely, and the check above is a check of version 1. The main theorem has the same constant and the same 45 decimals, and the line of the proof is the same (monotone ratio, reverse iteration, majorant made of D and C·F, decimals). New in version 2: the contraction factor 2(223/500)⁵ < 1/28 in place of 1/16; the minimizers are unique and F is C^(1,1); the exact rate 2λ⁵ = 0.000648… of the iteration at every point, λ = 0.2005… the root of 1 − 5y + 8y⁵ = 0; an upper bound 5.220821 for the limes superior whose limes inferior is 0.0819728… . The values of λ, 2λ⁵, of the limes inferior and of the upper bound were computed again from the printed formulas and agree. The description of 𝔹 between the contact points is called open in version 2 as well, so N034 is not touched. No label changes.
