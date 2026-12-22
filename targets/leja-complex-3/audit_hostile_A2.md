Curated by Paata Ivanisvili

# Hostile audit A2 of `leja-complex-3`: Key Lemma on flat convex arcs, polynomial Lebesgue constants on sets with corners (N162)

Audited file: `constructor_A2.md`, **md5 ab11e6fcf3e3bd4b017bb7a41549a819** (the version of 05:07 PT, declared frozen in `MAIN_READY_A2.txt`). Audit from 05:02 PT, Tuesday 22 December 2026.
*Versions.* The task names md5 a069774fa8d819722de7a6246a197673 (05:04 PT). I audited that version line by line; the constructor replaced it during the audit. I then compared both versions (they are in the history of the repository) and checked every changed passage: the proof of Lemma 0 (now with the numbers P_l; correct), the word "heuristic" in the remark after Theorem A, the proof of Corollary (b) (now with r_1 = ½ diam K_i; correct) and one word in (c), one sentence of Section 7, the range π/2 < β < 3π/4 in Section 7.1 and in the sheet text, and "abscissas" instead of "distances" in the sheet text. The definitions, Theorems A and B, Lemmas 1–3 and the proof of Theorem A are identical in the two versions. The verdicts below hold for both.
Read: `constructor_A2.md` (complete), `SKETCH_A2.md`, `MAIN_READY_A2.txt`, `NOTE.md`, the sheet N162, the parts of `paper/leja-complex` on I_τ, the real Key Lemma, the separated Key Lemma and the open problems; [AN] = Andrievskii–Nazarov, arXiv:2111.04607v1, complete; [Po] = Pouchol, arXiv:2607.01836, the parts on the Key Lemma. The file names in the target folder were listed; no `blind_*` file was opened.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Lemma 0, Separation Lemma for K ⊂ ℂ | **VALID** |
| Lemma 1 (normal form), Lemma 2 (two balanced references), Lemma 3 (one reference) | **VALID** |
| **Theorem A** (I_τ ≤ C_0 τ^{−3}(D/Δ)^{C_0+15 log(1/τ)} on convex arcs of turning ≤ arctan(1/6)) | **VALID** |
| **Theorem B** (Λ_n and w_n'(x_k) for τ-Leja sequences of regular K on such arcs; polynomial if K is uniformly perfect) | **VALID** |
| Corollary (a)–(d) | **VALID** |
| Section 7.1, far-field formula and failure of Lemma 2(i) for angles in (π/4, 3π/4) | **VALID**; the rest of Section 7 is heuristic and labelled so |
| Novelty | new as far as I can tell |

No mathematical fix is required. Five small fixes of credit and wording: Section 5. The full question of N162 stays open; status PARTIAL is right.

## 2. Line-by-line check

**Lemma 0.** P_l ≤ τ^{−1}P_{l−1}∏ uses y_i = x_{k+i} for i ≤ q−1, y_{n_l} ∈ K, and the τ-Leja property at the index k+n_{l−1} if this is ≥ 1; if it is 0 (k = 0, l = 1) the inequality is 1 ≤ τ^{−1}. There are m steps, so the factor is τ^{−m}. So nothing is used about x_0. The quotient is the one of [AN, (3.1)]. x = x_j with j > k gives L_{k,n}(x) = 0, consistent with I_τ = 0.

**Separation Lemma.** The proof of [AN, Lemma 1] uses the maximum principle on ℂ∖K and Cauchy's estimate; for K ⊂ ℂ it holds with g extended by 0 to the bounded components, and G(δ) is defined with 2δ as in the source.

**Lemma 1.** σ_0 is the right derivative at t_0 (or, at the right end point, the supremum of the left slopes) and lies in [σ_1,σ_2]; both one-sided inequalities for the supporting line are right; the rotated chords have angles in [−θ,θ]; the cross-product test preserves convexity. At a corner any supporting line would do; the chosen one is admissible. Base points at the ends of the arc are included (then all nodes are on one side and q′ = 0).

**Lemma 2(i), case A (named as the weakest step).** I recomputed everything by hand.
- (3.2), (3.3) are identities. The first-order combination is exactly (ab/(a+b))·[(a+b)(s_+−η_+) − t(η_++η_−)]/(t(t+a)); the two terms ±tη_+ are both used, and no term is lost. Here convexity enters twice: η_± ≥ 0 and η_+ ≤ s_0 ≤ s_+. Since f′(s_0) ≥ 0, a negative first-order part may be dropped.
- (3.4): ½·4T²xy/(1+x)² = 2T²xy/(1+x)² and ½·T²xy²/(x+y): correct.
- (3.5): α(x − x²/(2(1+x))) − β(y + y²/2) with αx = βy = xy/(x+y): correct.
- x ≤ 1: bracket of (3.5) ≥ (x+y)/2, bracket of (3.4) ≤ 7/2; needs T² ≤ 1/14.
- x > 1 (left reference farther than the node): 2/(1+x)² ≤ 2/x, y/(2(x+y)) ≤ 1/(2x), x + y < 2x; needs T² ≤ 1/28. With T² = 1/36 there is room. As x → ∞ both sides are O(y), of the same order, with the constants 7/72 < 1/8. No degeneration.
**Case B.** αa² = βab and t + a ≥ e^{−κ}(a+b) give Ψ ≤ βT²(e^{2κ}+1)/2 < 0.035β; Φ_0 ≤ β(e^κ + log(e^κ−1)) < −0.28β. Correct. The hypothesis κ < λ of [AN] is satisfied (1/5 < 0.2456).
**(ii).** The three sub-cases cover everything; C_2 is right.
**Weights.** a and b are abscissas (projections to the supporting line), not distances. The balance αa = βb holds for these projections, and this is what cancels the first order. The text is consistent about this everywhere.

**Lemma 3.** 2e^{−1/5} − 1 − 1/36 = 0.609… > 0. Correct.

**Theorem A.** (4.1) is the quotient of [AN, Section 5]; every N ⊂ {1,…,q−1} is a switching sequence. (4.3) telescopes. Step 2: the marginal law of X_{j−1} after a change is (α_{s+1},β_{s+1}) (α_{s+1} < α_s after a change on the right); the state is deterministic; the cost at step j involves the reference before the step, so it is Φ(t_j;a_s,b_s). (4.4) telescopes; (4.5): −log|Y_1^+| − log|Y_1^−| + log(|Y_1^+|+|Y_1^−|) is the logarithm of 1/|Y_1^−| + 1/|Y_1^+|. Case I and Case II are complete (b_1 < Δ′ forces S_1 = 0 and b_1 = t_q, and no change on the right can occur); in Case II log b_1 cancels. The bounds 𝔼|N|+1 ≤ 2+15𝓛 and C_3 = 3C_2+2 are right. Coinciding nodes only make I_τ = 0. C_0 depends on nothing.

**Theorem B.** The nodes x_k,…,x_{n−1} and x lie on the arc, Δ = τδe^{−nG(δ)}; part 2 follows from |w_n(x)| = |x−x_k||w_n′(x_k)||L_{k,n}(x)|. For n ≥ 2 the exceptional case De^{nG(δ)} < τδ does not occur. Uniformity: the constant is absolute, x_0 ∈ K is arbitrary, and the τ-dependence is explicit. Passage to uniformly perfect K: δ = min(δ_1/2, n^{−1/b}) gives nG(δ) ≤ 2^bA. The Hölder property for uniformly perfect K ⊂ ℂ is Carleson–Totik, Theorem 1.7 with the discussion on pp. 562–563 (precise reference in `paper/leja-complex`, Lemma "Carleson and Totik"). Capacity enters only through this property. An arc does not separate the plane, so g is the Green function of ℂ∖K.

**Corollary.** (a) slopes tan β ≤ 0 and 0, turning π − β; (b) the union of uniformly perfect sets: the constant ½γ_i diam K_i/diam K works; (c) slopes in [−ε,ε] and jumps 2^{1−k}ε; (d) slopes 0 and tan φ. All correct.

By-product not stressed by the constructor: for regular K on such an arc that are not uniformly perfect, Theorem B gives an explicit subexponential bound in terms of G(δ); this is a special case of item 6 of the list of open cases in `NOTE.md`.

## 3. Numerics (own programs, evidence only; `code_audit_A2/`)

- `phi_extremal.py`: maximum of Φ/min(ab,b) (node at t = 1) over a deterministic grid of (a,b) and of the heights: −0.192 for slope 0, **−0.183 for slope 1/6**, −0.058 for slope 0.7. So Lemma 2(i) holds with a margin comparable to the main term, not only up to rounding. For κ = 1/5 the first failure is at slope ≈ 0.88. The bounds (3.4), (3.5), the exact first-order identity (4·10^6 random points) and the two bounds of case B (4·10^6 points) hold.
- `structured_and_bookkeeping.py`: the switching rule implemented from the text; each inequality of the proof ((4.3), law of the reference, cost of each step, (4.4), (4.5), number of switches, final bound for τ = 1, 1/2, 1/100) tested on 6000 configurations (2728 in Case II, base points at corners, all nodes on one side, up to 200 corners, x_q much closer than the nodes, repeated nodes); in 1800 cases 𝔼 log Π_N was also computed by enumeration of all random outcomes. No violation. The nearly extremal real family x_j = (−2)^{j−1} of [Po, Remark 1.1], bent by arctan(1/6): exponent 0.581 (straight: 0.585).
- `key_lemma_adversary.py`: random local search for large I_τ (weak for q ≥ 16): largest log I_1/log(D/Δ) found 0.62 on bent sets, 0.56 on a segment.
- `greedy_sequences.py`: τ-Leja sequences on five sets (bent segments, two Cantor sets, two segments, a polygonal arc with 23 corners), n ≤ 512, τ = 1, 1/2, 1/10, for τ < 1 with an adversary (nearest to the corner, to an old node, to an end, random). 35 runs. Λ_512 is between 27 and 100 for τ = 1, at most 290 for τ = 1/2 and at most 8.1·10^3 for τ = 1/10 (log Λ_n/log n ≤ 1.45 there); max_k‖L_{k,n}‖ is at most 1.91, 7.9 and 267 in the three cases. |L_{k,n}(x)| ≤ I_τ (Lemma 0, exact I_τ) held for each maximizing pair, with log I_τ/log(D/Δ) ≤ 0.3, 0.61, 2.26. The sets are finite grids and n is small, so this is an illustration only.
- `sign_contrast.py`: with references above, on, below the supporting line the two-reference cost of far nodes is most negative, negative, less negative or positive; with exchanged weights it is large and positive. A second test in this file was **inconclusive**: exact I_1 is very small for convex and for non-convex flat configurations, because the exact minimum uses better references. So I have no evidence that the Key Lemma fails on flat non-convex arcs.
- The three scripts of the constructor were run again; the outputs are identical.

## 4. Literature (05:09–05:15 PT)

12 arXiv queries (Leja with Lebesgue, corner, polygon, quasiconformal, uniformly perfect, Jordan curve, greedy energy), 6 web searches, papers citing [AN] (10) and Totik 2023 (11, of which the database returned 9). The list of papers citing Taylor–Totik could not be loaded (server limit); the sweep of 21 December covers it (`catalog/recheck/sweep2_E2.md`). Checked in the sources: [AN] Lemmas 1, 2, (3.1), Elementary Inequalities 1 and 4; [Po] Lemma 1.1, Remark 1.1, Section 3.1 and the closing remark (extension to K ⊂ ℂ "requires significantly new ideas"); arXiv:1612.00519 (quasiconformal arcs, subexponential, nodes with a separation condition; Leja points satisfy it). Totik 2023, Taylor–Totik 2010 and Carleson–Totik 2004 were not opened by me; I rely on the abstracts, on the quotations in 1612.00519 and on earlier audits of this project.
Nearest results: none gives a polynomial bound for genuine Leja sequences on a set with a corner. For other nodes on an arc of two segments: C. K. Chui, L. Zhong, J. Geom. Anal. 31 (2021), 9276–9294, arXiv:2209.04550 (adjusted Fejér points; numerically Λ_n of order log² n, no proof; Leja points do not occur). C. Pouchol, *Random Leja points*, arXiv:2406.11499: numerics for randomized Leja points on polygons, no bound there.
**Novelty: Theorems A and B are new as far as I can tell.** The scheme is that of [AN]; the new point is the sign of the first-order term for points in convex position.

## 5. Fixes (all minor)

- **F1 (credit).** The formulation of the switching argument with a random reference that has a two-point law is in [Po, Section 3.1]. Say so in Section 8 and on the sheet (the averaging itself is from [AN]).
- **F2 (scope of a sentence).** Section 7 "no polynomial bound was known before for a set whose outer boundary has a corner": add "for Leja sequences". (Weaker bounds were known: subexponential growth, Taylor–Totik and Totik, and Λ_n ≤ exp(C√n log n) by this project.)
- **F3 (remark after the proof of Theorem A; the frozen version already calls it heuristic).** "Why the convexity is needed" → "where the proof uses the convexity". It is not shown, and my test does not suggest, that the Key Lemma fails on flat non-convex arcs.
- **F4 (sheet text).** "Cantor subsets of it" → "uniformly perfect Cantor subsets of it, for example 𝒞 ∪ e^{iβ}𝒞"; in the last sentence say that what fails for π/2 < β < 3π/4 is the inequality for two references, while nothing is known there about the Key Lemma or about polynomial growth of Λ_n.
- **F5 (numerics).** Section 6: the script uses up to 6 corners, not 7.

## 6. Accepted wording for the sheet

> **Flat convex arcs, corners allowed.** *Let Γ ⊂ ℂ be, up to a rigid motion, the graph of a convex function on a compact interval whose chord slopes lie in an interval [σ_1,σ_2] with arctan σ_2 − arctan σ_1 ≤ arctan(1/6). There is an absolute constant C_0 such that I_τ(x_0,…,x_q) ≤ C_0τ^{−3}(D/Δ)^{C_0+15 log(1/τ)} for all τ ∈ (0,1] and all x_0,…,x_q ∈ Γ with x_j ≠ x_0, |x_j−x_0| ≤ D for 1 ≤ j ≤ q and |x_j−x_0| ≥ Δ for 1 ≤ j ≤ q−1. Hence, for every regular compact K ⊂ Γ, every τ-Leja sequence of K with any starting point, all n ≥ 2 and δ > 0, Λ_n ≤ C_0τ^{−3}n[diam(K)e^{nG(δ)}/(τδ)]^{C_0+15 log(1/τ)}; if K is uniformly perfect, Λ_n ≤ Cn^C and |w_n′(x_k)| ≥ C^{−1}n^{−C}‖w_n‖_K for 0 ≤ k < n, with C depending only on K and τ.* Γ may have corners, even a dense set of them. Examples: the bent segment [e^{iβ},0] ∪ [0,1] with π − β ≤ arctan(1/6), and 𝒞 ∪ e^{iβ}𝒞 with the middle-third Cantor set 𝒞.

Credit: scheme, averaging over the choices and Elementary Inequality 1 from [AN]; random formulation also in [Po]; new as far as we can tell: the inequality for points in convex position and the sets with corners. Still open: larger turning, in particular closed curves with corners (the boundary of a square), cusps, general uniformly perfect K. Nothing stronger should be said; in particular not "sets with corners" without "flat convex arcs".

Final version 05:20 PT, 22 December 2026, before any blind file of this target was opened.
