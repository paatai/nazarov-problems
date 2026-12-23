Curated by Paata Ivanisvili

# SKETCH — N190, second wave (Constructor A), started 00:20 PT Tuesday 22 December 2026

**Main problem chosen: option (2), N190(b) for Pisot pairs covered by neither criterion of the sheet.** Option (1) is killed by kill test K1 below (structural, not computational).

Notation as on the sheet: C_a = {(1−a)Σω_ja^j}, θ = 1/a Pisot, Λ(θ), criterion (i): Λ(1/a) + Λ(1/b) < 1 ⟹ null for a dense G_δ of λ; criterion (ii): (1/a − 2)(1/b − 2) ≤ 1 ⟹ intervals for all λ.

## Ideas and kill tests

**K1 (option (1): recurrent-set certificate for integer pairs at λ = 1).** For multiplicatively independent integers p, q ≥ 3, 1/(p−1) + 1/(q−1) < 1 always holds, so {λ : Leb(C_{1/p} + λC_{1/q}) = 0} is a dense G_δ (Branch / sheet). A recurrent compact set L of positive area in the (s, x)-plane proves "C_a ∩ (sC_b + t) ≠ ∅ for all (s, x) ∈ L", hence intervals in C_a + sC_b for every s in the s-projection of L (an interval). That interval contains null scalings. **Killed:** no certificate of this type exists for any independent integer pair, at any λ; in particular not for (1/3, 1/4). A proof at λ = 1 must be non-robust (it must use the arithmetic of λ = 1). Same conclusion as Proposition 3 of `targets/cantor-convolution-integers`.

**Idea A (refined H-set criterion).** The sheet's proof only needs that the compact set G_a + G_b + [−η, η] (mod 1) is not the whole circle, where G_a = {Σ_{n∈ℤ} ω_n g_n} is the set of subsums of the "Pisot remainders" g_n = cθ^n (n < 0), g_n = −c'θ'^n (n ≥ 0) — not that the convex hulls have total length < 1. When G_a is a Cantor set with gaps, this can hold although Λ(1/a) + Λ(1/b) ≥ 1.
 *Kill test K2 (the sheet's example (1+√2, q), q = 5, 6, 7):* is G_{1+√2}(c) an interval for every admissible multiplier c? G = G_− + G_+, both pieces have ratio 0.414 and thickness 1+√2 = 2.414, so by the gap lemma G is an interval of length ≥ (2+√2)/4, and G + H covers the circle for q ≤ 7. Expected: **killed** for these pairs (to be written as a precise statement).
 *Test K3 (candidate new pair ((3+√13)/2, 3)):* θ = 3.3028, conjugate −0.3028, Λ(θ) = 0.518, Λ(3) = 1/2, sum 1.018 > 1; (θ−2)(3−2) = 1.30 > 1; d_a + d_b = 1.21 > 1. Here both pieces of G have thickness 0.768 and G has a first-level gap (0.148, 0.185). The hulls overlap mod 1 by only 0.018, so the deeper structure may leave an uncovered interval. Decide by a short interval-arithmetic computation of G + H at level ≈ 10–14. If it misses an interval: new pair for (b). If not: try other multipliers and other uncovered pairs; else record the limit.

**Idea B (opposite direction: intervals for all λ, so the answer to (b) is "no" for the pair).** Recurrent-set certificate as in `cantor-sums-2`, Theorem 1. *Kill test K4:* the thickness product of (1+√2, 5) is 0.805; earlier runs failed for Pisot pairs with products 0.973–0.998. Run at most one short search; abandon if cells keep being deleted.

**Idea C (null λ for (1+√2, q) by a multi-scale mechanism).** At aligned scales the picture mod 1 is G + H = T, so a proof would have to use the window-by-window content (integer parts), which is the original problem at a smaller scale. No concrete handle; recorded as the obstruction.

## Results of the kill tests (01:00 PT)
- K1: killed (structural). Evidence in addition (`code_A/sum_structure.py`): outer approximations of C_{1/3} + C_{1/4} at levels (6,5) … (13,10) have measure 1.70 → 1.64 (slowly decreasing) but the longest gap-free component shrinks 0.28 → 0.11 → 0.058 → 0.012 → 0.0094: the sum looks nowhere dense (possibly a fat Cantor set). So "(1/3,1/4) contains an interval" is probably false, independently of K1.
- K3: killed numerically. For θ = (3+√13)/2, q = 3, the set G is a genuine Cantor set (54/486/4374 components at levels 4/6/8) but G + H covers ℝ/ℤ at every level tested (L ≤ 8, M ≤ 11), for all unit multipliers θ^k, k = −2…3, both signs. With d_a + d_b > 1, G + H has dimension > 1 and fills the circle; Idea A gives nothing new in practice.
- K2: holds as expected (G_{1+√2} is an interval for every unit multiplier; to be written as a lemma).
- **Idea B revived for (1+√2, 5).** `code_A/survey.py`: for 65 values of λ log-spaced in [1, 5] (a fundamental range), the longest component of the outer approximation of C_{√2−1} + λC_{1/5} at level (15,8) is ≥ 0.146 and the measure changes by < 0.01 from level (11,6). For q = 6 and q = 7 the longest component drops to 0.0097 and 0.0035 (λ ≈ 2.11 and 1.63) with tens of thousands of components. **New main target:** a recurrent-set certificate (method of `cantor-sums-2`, Theorem 1) proving that C_{√2−1} + λC_{1/5} contains an interval for every λ ≠ 0 — so the answer to (b) is "no" for this pair, which is covered by neither criterion. q = 6, 7: open (evidence of fragmentation).

## Plan and times
1. 00:30–01:15: K3 computation (one process, a few minutes); K2 statement and proof.
2. 01:15–03:30: if K3 succeeds, Theorem (refined criterion) + certificate + exact statement for the new pair(s); search a few further uncovered pairs with the same program.
3. 03:30–05:00: blind statements, report, re-read as a hostile referee, MAIN_READY. If K3 fails: NOTE.md with K1, K2 and the exact limits of the H-set method.

## Results after 01:30 PT (22 December 2026)
- (1+√2, 5): the rational model b̃ = a^{42/23} (error 3·10^{−5}) shows no recurrent family with single-move margin ≥ 10^{−5} (code_A/robust_1d.py) and an eroding one with words of length ≤ 24 and margin 10^{−3} (code_A/robust_words_1d.py). A certificate at grid resolution is out of reach.
- Screening of Pisot pairs of degree ≤ 4 just below the thickness line with simplified models (code_A/screen_words.cpp: exact scale classes; code_A/semi2d.cpp: rows in s, landing rows rounded): several pairs looked stable, e.g. (1+√2, root of x³−4x²−x−4), ((3+√5)/2, root of x³−3x²−2x−1), (root of x³−3x²+x−1, (3+√13)/2). These models are too optimistic: they do not see configurations close to the tips of the holes (e.g. s = 1/(1−2b), x = 1/2, and its preimage s = a/(1−2b), x ≈ 1/3), where escaping needs arbitrarily long words.
- True grid search (code_A/search_words_ab.cpp, adapted from targets/cantor-sums-2): the control pair (0.2826, 0.3755) stabilizes in 3 rounds at 5120 × 640 (middle strip x ∈ [0.34, 0.66], s from about 1−2a to 1/(1−2b)), but dies at 2560 × 320; at 5120 × 640 the Pisot pairs above lose more and more cells (see constructor_A.md, Section 5.2).
- Main result instead: **zero–one law** (constructor_A.md, Theorem 1): the null scalings form an empty set or a dense G_δ. K1 becomes a theorem (Corollary 4).
