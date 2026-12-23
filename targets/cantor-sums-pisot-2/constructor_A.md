Curated by Paata Ivanisvili

# N190(b): a zero–one law for the null scalings of C_a + λC_b, and what it says about certificates for Pisot pairs

Problem N190 (F. Nazarov, Y. Peres, P. Shmerkin, arXiv:0905.3850, Section 5). Constructor A, second wave, 22 December 2026.
Start 00:20 PT, finished 04:53 PT (Pacific time).

**Status: PARTIAL.** Proved: for every pair 0 < a, b < 1/2 with log b/log a irrational, the set of λ ≠ 0 with Leb(C_a+λC_b) = 0 is either empty or a dense G_δ, and the same holds for the set of λ for which C_a+λC_b has empty interior and for the set of λ for which the natural measure ν^λ is singular (Theorem 1). Consequences: one null λ gives a dense G_δ of null λ; positive measure (or an interval) for λ in one nonempty open set gives it for every λ ≠ 0; and for every pair with one null λ, in particular for all multiplicatively independent integers p, q ≥ 3, no recurrent compact set in the sense of Moreira and Yoccoz exists, so this method cannot give intervals at any λ, including λ = 1 (Corollaries 2–4). Not claimed: a decision of the open case of (b) (Pisot pairs with (1/a−2)(1/b−2) > 1 and Λ*(1/a)+Λ*(1/b) ≥ 1) for any single pair; the numerical experiments of Section 5 prove nothing.

---

## Claims (self-contained)

**Definitions.** For 0 < a < 1/2 let C_a = {(1−a)Σ_{j≥0} ω_j a^j : ω_j ∈ {0,1}}, and let μ_a be the law of (1−a)Σ ω_j a^j with independent fair ω_j. For λ ∈ J := ℝ∖{0} let D(λ) = C_a + λC_b and let ν^λ = μ_a * (μ_b∘S_λ^{−1}), S_λ(x) = λx (the law of X+λY for independent X ~ μ_a, Y ~ μ_b). Leb is Lebesgue measure on ℝ. "Interval" means nondegenerate interval.

**Theorem 1 (zero–one law).** Let 0 < a, b < 1/2 with log b/log a ∉ ℚ. Each of the following subsets of J is invariant under multiplication by a, a^{−1}, b, b^{−1} and −1, is a G_δ, and is therefore either empty or a dense G_δ in J:
 (a) N = {λ ∈ J : Leb D(λ) = 0};
 (b) N_0 = {λ ∈ J : D(λ) contains no interval};
 (c) N_s = {λ ∈ J : ν^λ is singular with respect to Leb}.

**Corollary 2.** Let 0 < a, b < 1/2, log b/log a ∉ ℚ. If D(λ) contains an interval for every λ in some nonempty open set U ⊂ J, then D(λ) contains an interval for every λ ≠ 0. If Leb D(λ) > 0 for every λ in some nonempty open U ⊂ J, then Leb D(λ) > 0 for every λ ≠ 0, in particular Leb(C_a+C_b) > 0.

**Corollary 3 (question N190(b)).** Let 0 < a, b < 1/2, log b/log a ∉ ℚ and d_a+d_b > 1, where d_a = log 2/log(1/a) = dim_H C_a. Then exactly one of the following holds: (α) Leb(C_a+λC_b) > 0 for every λ ≠ 0; (β) {λ ≠ 0 : Leb(C_a+λC_b) = 0} is a dense G_δ subset of ℝ∖{0} of Hausdorff dimension 0. So the answer to "is there λ ≠ 0 with Leb(C_a+λC_b) = 0?" is yes if and only if (β) holds. (The dimension statement in (β) is Theorem E of Shmerkin and Solomyak.)

**Corollary 4 (no certificates for pairs with a null scaling).** Let 0 < a, b < 1/2, log b/log a ∉ ℚ, and suppose Leb D(λ_0) = 0 for some λ_0 ≠ 0. Then there is no set L ⊂ ℝ² with nonempty interior such that C_a ∩ (sC_b + t) ≠ ∅ for every (s,t) ∈ L. In particular there is no nonempty recurrent compact set in the sense of Moreira and Yoccoz, that is, no compact L ⊂ (0,∞)×ℝ, L ≠ ∅, such that every (s,t) ∈ L is mapped into the interior of L by some nonempty word in the maps M_0(s,t) = (s/a, t/a), M_1(s,t) = (s/a, (t−1+a)/a), M_2(s,t) = (bs, t), M_3(s,t) = (bs, t+(1−b)s). This applies to all pairs a = 1/p, b = 1/q with multiplicatively independent integers p, q ≥ 3, for example (1/3, 1/4), by Theorem B(i) of the sheet.

---

## Claim ledger

| Claim | Tag |
|---|---|
| Theorem 1 (a), (b), (c) | [proved] |
| Corollary 2 | [proved] |
| Corollary 3 | [proved]; the dimension 0 in (β) uses Theorem E of Shmerkin–Solomyak (arXiv:1406.0204, text of the arXiv version read) |
| Corollary 4 | [proved]; its last sentence uses Theorem B(i) of the sheet (proved in `targets/cantor-sums-pisot`) |
| Remark (general homogeneous self-similar sets), Section 4 | [proved] |
| Section 5.1: for 1/a = 1+√2, 1/b = 5 no recurrent family with margin ≥ 10^{−5} in a rational model | [numerical] |
| Section 5.2: no recurrent set found by grid search for three Pisot pairs with thickness products 0.994–0.998, nor for three non-Pisot pairs with product 0.994 | [numerical] |
| Refined H-set criterion for ((3+√13)/2, 3) and for (1+√2, q), q = 5, 6, 7 | [failed] (numerically no gap; see SKETCH.md, K2, K3) |
| Decision of (b) for any pair in the open region | not obtained |

---

## 1. Self-similarity relations

Splitting the first digit ω_0 gives C_a = aC_a ∪ (aC_a + 1−a) and C_b = bC_b ∪ (bC_b + 1−b); replacing every ω_j by 1−ω_j gives C_b = 1 − C_b. For λ ∈ J this yields

 (1) D(λ) = C_a + λ(bC_b ∪ (bC_b+1−b)) = D(bλ) ∪ (D(bλ) + λ(1−b)),
 (2) D(λ) = (aC_a ∪ (aC_a+1−a)) + λC_b = aD(λ/a) ∪ (aD(λ/a) + 1−a),
 (3) D(−λ) = C_a + λ(C_b − 1) = D(λ) − λ.

For the measures: μ_b = ½(μ_b∘S_b^{−1} + (μ_b∘S_b^{−1})*δ_{1−b}), and the same for a; and if Y ~ μ_b then 1−Y ~ μ_b. Hence

 (1′) ν^λ = ½(ν^{bλ} + ν^{bλ}*δ_{λ(1−b)}),
 (2′) ν^λ = ½(ν^{λ/a}∘S_a^{−1} + (ν^{λ/a}∘S_a^{−1})*δ_{1−a}),
 (3′) ν^{−λ} = ν^λ * δ_{−λ}.

[(1′): λY has the law of λbY + λ(1−b)ω with ω ∈ {0,1} fair and independent; add X. (2′): X + λY = a(X′ + (λ/a)Y) + (1−a)ω. (3′): −λY ~ −λ(1−Y) = λY − λ.]

## 2. Invariance

*(a)* By (1), D(bλ) ⊂ D(λ) and D(λ) is a union of two translates of D(bλ); so Leb D(λ) = 0 ⟺ Leb D(bλ) = 0. By (2) in the same way Leb D(λ) = 0 ⟺ Leb D(λ/a) = 0, and by (3) Leb D(−λ) = Leb D(λ). So λ ∈ N ⟺ bλ ∈ N ⟺ λ/a ∈ N ⟺ −λ ∈ N.

*(b)* D(λ) is compact. A union of two closed sets with empty interior has empty interior: if an open U ≠ ∅ were contained in A ∪ B with A, B closed, then U∖A is open; it is nonempty because A has empty interior; and it lies in B, a contradiction. So (1), (2), (3) give λ ∈ N_0 ⟺ bλ ∈ N_0 ⟺ λ/a ∈ N_0 ⟺ −λ ∈ N_0 (translation and dilation preserve "contains an interval").

*(c)* A sum of two positive measures is singular if and only if both are, and translations and dilations preserve singularity. So (1′), (2′), (3′) give λ ∈ N_s ⟺ bλ ∈ N_s ⟺ λ/a ∈ N_s ⟺ −λ ∈ N_s.

In each case, replacing λ by λ/b and by aλ gives invariance under b^{−1} and a as well.

## 3. The three sets are G_δ

*(a)* Since C_b ⊂ [0,1], D(λ′) ⊂ D(λ) + [−|λ′−λ|, |λ′−λ|] for all λ, λ′ ∈ J. So limsup_{λ′→λ} Leb D(λ′) ≤ Leb(D(λ)+[−ε,ε]) for every ε > 0. As ε ↓ 0 the compact sets D(λ)+[−ε,ε] decrease to D(λ), so Leb(D(λ)+[−ε,ε]) → Leb D(λ). Thus λ ↦ Leb D(λ) is upper semicontinuous on J, the sets {λ ∈ J : Leb D(λ) < 1/n} are open, and N is their intersection.

*(b)* For n ≥ 1 let F_n be the set of λ ∈ J such that D(λ) contains a closed interval of length 1/n. F_n is closed in J: let λ_k ∈ F_n, λ_k → λ ∈ J, and let [x_k, x_k+1/n] ⊂ D(λ_k). The sets D(λ_k) lie in a fixed bounded interval, so after passing to a subsequence x_k → x. For y ∈ [x, x+1/n] we have y + x_k − x ∈ D(λ_k) ⊂ D(λ) + [−|λ_k−λ|, |λ_k−λ|], so dist(y, D(λ)) ≤ |x_k−x| + |λ_k−λ| → 0, and y ∈ D(λ) because D(λ) is closed. So [x, x+1/n] ⊂ D(λ). Now J∖N_0 = ⋃_n F_n, and N_0 is a G_δ.

*(c)* If λ_k → λ in J, then for bounded continuous f, ∫f dν^{λ_k} = E f(X+λ_kY) → E f(X+λY) = ∫f dν^λ by dominated convergence; so λ ↦ ν^λ is continuous from J to the probability measures on ℝ with the weak topology. A probability measure μ on ℝ is singular if and only if for every n there is an open set U with Leb U < 1/n and μ(U) > 1−1/n. (If μ is singular, there is a Leb-null Borel set Z with μ(Z) = 1; by outer regularity of Leb there is an open U ⊃ Z with Leb U < 1/n, and μ(U) = 1. Conversely, take U_n for 2^{−n} in place of 1/n; then Z = limsup U_n has Leb Z = 0 and μ(Z) = 1.) For a fixed open U the set {μ : μ(U) > 1−1/n} is weakly open (portmanteau theorem: liminf μ_k(U) ≥ μ(U)). So the singular probability measures form a G_δ, and so does its preimage N_s.

## 4. Density, and the corollaries

*End of the proof of Theorem 1.* Let M be N, N_0 or N_s, and let λ_0 ∈ M. By Section 2, M contains ±a^m b^n λ_0 for all m, n ∈ ℤ. Since log b/log a ∉ ℚ, the numbers m log a + n log b (m, n ∈ ℤ) are dense in ℝ, so the numbers ±a^m b^n λ_0 are dense in J. Hence M is dense in J, and by Section 3 it is a dense G_δ. ∎

*Corollary 2.* If N_0 were nonempty, it would be dense in J and would meet U. So N_0 = ∅. The same argument with N gives the second statement (1 ∈ J). ∎

*Corollary 3.* The dichotomy is Theorem 1(a). C_a and C_b are self-similar sets with dim_H C_a + dim_H C_b = d_a+d_b > 1, so Theorem E of Shmerkin and Solomyak ("if A_1, A_2 are self-similar sets on ℝ with dim_H A_1 + dim_H A_2 > 1, then dim_H{u : L_1(A_1+uA_2) = 0} = 0") shows that N has Hausdorff dimension 0. ∎

*Corollary 4.* If L has an interior point (s_0, t_0) with s_0 ≠ 0 (interior points with s_0 ≠ 0 exist, because the interior of L is open), choose ε > 0 with (s_0−ε, s_0+ε)×(t_0−ε, t_0+ε) ⊂ L and 0 ∉ (s_0−ε, s_0+ε). For these s the set C_a − sC_b = D(−s) contains (t_0−ε, t_0+ε). So N_0 does not meet the open set −(s_0−ε, s_0+ε); by Theorem 1(b) N_0 = ∅. But D(λ_0) is a null set and has empty interior, so λ_0 ∈ N_0, a contradiction. *Recurrent compact sets.* Let L be as in the last part of the corollary. Some point of L is mapped into int L, so L has nonempty interior; by the first part it is enough to show C_a ∩ (sC_b+t) ≠ ∅ for every (s,t) ∈ L. Choose nonempty words w_1, w_2, … such that w_1 maps (s,t) to a point (s_1,t_1) ∈ L, w_2 maps (s_1,t_1) to (s_2,t_2) ∈ L, and so on. The letters M_0, M_1 of w_1…w_k select a piece P_k of C_a (P_k is similar to C_a with ratio a^{m_k}, where m_k is the number of these letters) and the letters M_2, M_3 a piece Q_k of sC_b+t (similar to sC_b with ratio b^{n_k}); the pieces decrease with k, and the similarity that maps P_k to C_a (ratio a^{−m_k}) maps Q_k to s_kC_b+t_k. Since s_k = s a^{−m_k}b^{n_k} stays in a compact subset of (0,∞) and m_k+n_k ≥ k, both m_k and n_k tend to ∞, so the diameters of P_k and Q_k tend to 0. The convex hulls of P_k and Q_k intersect for every k: if they had distance δ > 0, then for j > k the hulls of P_j ⊂ P_k and Q_j ⊂ Q_k would have distance ≥ δ, and after the rescaling the distance between [0,1] and [t_j, t_j+s_j] would be ≥ δa^{−m_j} → ∞, which is impossible because (s_j,t_j) ∈ L and L is bounded. The intervals conv P_k ∩ conv Q_k are compact, nonempty and decreasing, so they have a common point; since diam P_k, diam Q_k → 0 and C_a, sC_b+t are closed, it lies in C_a ∩ (sC_b+t).

For multiplicatively independent integers p, q ≥ 3 one of them is ≥ 4, so (p−2)(q−2) ≥ 2 and Λ(p)+Λ(q) = 1/(p−1)+1/(q−1) < 1 (the two inequalities (p−2)(q−2) > 1 and 1/(p−1)+1/(q−1) < 1 are equivalent), so Theorem B(i) of the sheet gives λ_0. ∎

**Remark (what the corollaries are good for).** (1) The proof of the certificate theorem in `targets/cantor-sums-2` covers a range of s with ratio larger than max(1/a, 1/b), so that every λ can be moved into it. By Corollary 2 this is not needed: one row of cells of a recurrent set is enough. (2) By Corollary 2, positivity for λ in an arbitrarily short interval already gives Leb(C_a+C_b) > 0, that is, a positive answer to N190(a) for the pair. (3) Theorem 4.1 of the source gives a dense G_δ of λ with singular ν^λ for Pisot pairs; Theorem 1(c) shows that for this conclusion a single λ is enough.

**Remark (more general sets).** Let A, B ⊂ ℝ be compact sets with A = ⋃_{i} (aA + u_i), B = ⋃_{j} (bB + v_j) (finite unions), 0 < a, b < 1, log b/log a ∉ ℚ. Then {λ > 0 : Leb(A+λB) = 0} is either empty or a dense G_δ in (0,∞), and the same holds in (−∞,0) and for "contains no interval" instead of "Leb = 0". *Proof.* A+λB = ⋃_j (A+bλB + λv_j) = ⋃_i (a(A+(λ/a)B) + u_i), so both sets are invariant under multiplication by a^{±1}, b^{±1} (finite unions of translates and dilates, as in Section 2), and the proof of Section 3 uses only that A and B are compact. Only the symmetry λ ↦ −λ is lost, so the two half-lines are treated separately. ∎ This covers the sets with integer digits in the recent preprints on zero-length projections; for them one null direction in a half-line gives a dense G_δ of null directions there.

---

## 5. Computations for the open Pisot pairs (floating point; nothing in this section is proved)

**5.1. The pair 1/a = 1+√2, 1/b = 5** (the test case named on the sheet; thickness product 0.805).
 * Intervals for every λ look plausible: outer approximations of D(λ) at level (15,8) for 65 logarithmically spaced λ ∈ [1,5] have a component of length ≥ 0.146 (`code_A/survey.py`); for λ = 3.42885 this component is unchanged from level (25,14) to level (35,19), i.e. down to pieces of length about 10^{−13} (`code_A/deep_outer.py`). For q = 6, 7 the longest components are 0.0097 and 0.0035, and the sets fragment into tens of thousands of components.
 * But a recurrent-set proof is out of reach for q = 5: in the rational model b̃ = a^{42/23} (|b̃/0.2 − 1| < 3·10^{−5}), where all scales s of an orbit lie in one discrete set s_0·(1/a)^{ℤ/23} and the recurrence can be iterated with exact intervals in the other coordinate, the largest family in which every point has a single move landing at distance ≥ ε inside the family is empty for ε = 10^{−5} (in each of the 4 scale classes tested) and for ε = 10^{−6} (one class); with words of length ≤ 24 and margin 10^{−3} it dies or keeps eroding (`code_A/robust_1d.py`, `code_A/robust_words_1d.py`; for Pourbarat's pair (1.0321^{−40}, 1.0321^{−31}) the word version finds a recurrent family at once). So a certificate for q = 5 would need a very fine resolution, if one exists at all.

**5.2. Pisot pairs close to the thickness line.** Grid search for a recurrent set as in `targets/cantor-sums-2` (`code_A/search_words_ab.cpp`, floating point): 5120 × 640 cells, x ∈ [0.34, 0.66], s in a window of ratio 1.045/(ab) around [1−2a, 1/(1−2b)], words of length ≤ 24, at most 5 subdivisions of a cell; deleting, round by round, the cells that cannot be mapped into the remaining ones.

| pair (1/a, 1/b) | Pisot | product of thicknesses | outcome (budget per pair: 10 to 12 minutes) |
|---|---|---|---|
| (3.53857…, 2.66312…) (pair of `cantor-sums-2`, control) | no | 0.980 | **stable after 3 rounds**, 99.95 % of the cells left, longest word 17 |
| (1+√2, root of x³−4x²−x−4) | yes | 0.9937 | 66 % left after 31 rounds, 74,000 cells deleted per round |
| ((3+√5)/2, root of x³−3x²−2x−1) | yes | 0.9943 | 62 % left after 35 rounds, 55,000 per round |
| (root of x³−3x²+x−1, (3+√13)/2) | yes | 0.9978 | 63 % left after 49 rounds, 52,000 per round |
| (2.5, 4.01276…) (non-Pisot control) | no | 0.9937 | 50 % left after 35 rounds, 69,000 per round |
| (2.38095…, 4.64174…) (non-Pisot control) | no | 0.9937 | 53 % left after 46 rounds, 34,000 per round |
| (2.85714…, 3.17411…) (non-Pisot control) | no | 0.9937 | 69 % left after 50 rounds, 19,000 per round |

(The last three pairs are a = 0.40, 0.42, 0.35, with b chosen so that the product of the thicknesses is 1/1.006378.) At 2560 × 320 cells the control pair is also lost, so a success depends sharply on the resolution.

**5.3. Reading.** No recurrent set was found for any of the Pisot pairs, and none for non-Pisot pairs with the same thickness product either; so this failure is not a sign of the Pisot property, and nothing about the existence of null λ can be concluded from it. The control pair is favourable for another reason, as already noted in `targets/cantor-sums-2`: log b/log a = 0.77508… is very close to 31/40, so that a and b are almost powers of one number. If a null λ exists for one of the Pisot pairs, then by Corollary 4 no grid of any resolution can succeed for it; if a recurrent set is ever found for one of them, then by Corollary 2 the answer to (b) for that pair is no, for every λ.

---

## 6. What this means for N190

 * *Part (b), for every pair with log b/log a ∉ ℚ.* The question has only two possible answers: no λ ≠ 0 is null, or a dense G_δ of λ is (Corollary 3). To answer it positively for a pair one null λ is enough; to answer it negatively, positive measure for λ in one arbitrarily short interval is enough (Corollary 2).
 * *Relation to the source.* N ⊂ N_s, because ν^λ is carried by D(λ). For Pisot pairs with log b/log a ∉ ℚ, N_s is a dense G_δ (source, Theorem 4.1); question (b) asks whether the smaller invariant G_δ set N is empty or not, and by Theorem 1 there is nothing in between.
 * *The open question of the sheet* (Pisot pairs with (1/a−2)(1/b−2) > 1 and Λ*(1/a)+Λ*(1/b) ≥ 1) is not decided for any single pair. For such a pair a recurrent set with interior exists only if the answer is "no λ" (Corollary 4).
 * *Part (a), λ = 1.* For independent integers p, q ≥ 3 the recurrent-set method (with a recurrent set whose points are mapped into its interior) cannot work at λ = 1 or at any other λ (Corollary 4); it was the natural candidate for enlarging the set of explicit pairs in (a). For a pair without null λ, on the other hand, positivity on a short interval of λ already gives λ = 1 (Corollary 2).
 * *Not claimed:* anything about λ = 1 for a specific pair; any new explicit pair in (a) or (b).

## 7. Literature and credit

*Read (statements checked in the texts, 22 December 2026):* Shmerkin–Solomyak, arXiv:1406.0204 (Theorem E, Section 1); Nazarov–Peres–Shmerkin, arXiv:0905.3850, Section 4 (Theorem 4.1: a dense G_δ of λ with ν^λ singular for Pisot pairs; Lemma 4.2: the set {λ : |λa^{−n} − b^{−m}| < ε infinitely often} is a dense G_δ) — no statement about invariance or a zero–one law; Anonymous, *Zero-length projections of multiplicatively invariant sets*, 2612.02339 (dense G_δ of null t for sets with aA ⊂ A+ℤ, bB ⊂ B+ℤ and A+B ≠ ℝ mod 1) — no such statement; keyword scans of arXiv:2609.03400, 1303.3992, 1406.0204, 1710.10066. *Searched:* web (zero–one law, dichotomy, dense G_δ of scalings, sums of Cantor sets). *Not opened in this session:* J. Branch's preprint (read earlier in `targets/cantor-sums-pisot`), Moreira–Yoccoz.

*A special case is known:* for the pair (1/3, 1/4) the sheet quotes a web article (Web125, Theorem 3.7(ii)) which gives the exact relation Leb(C_3+4^m3^{−k}C_4) = 3^{−k}#(A_k+B_m)·Leb(C_3+C_4) for k, m ≥ 0, so positivity is constant along that part of one orbit; relations (1)–(2) are the general form of this, for all pairs and all λ (without the exact measure).

*Verdict.* Theorem 1 and Corollaries 2–4: NEW AS FAR AS WE CAN TELL, but the proof is short and elementary, and the statement may be folklore; it should be presented as an observation. *Credit:* the orbit {a^m b^n λ_0} and the Baire category argument are in the spirit of Lemma 4.2 of the source; recurrent compact sets are due to Moreira and Yoccoz; the certificate method for explicit pairs is that of `targets/cantor-sums-2` (after Pourbarat).

## 8. What an auditor should attack

 1. Section 3(c): that the set of singular probability measures is a G_δ in the weak topology, and the continuity of λ ↦ ν^λ.
 2. Section 2(b): that a union of two closed sets with empty interior has empty interior (used for N_0), and that D(λ) is closed.
 3. Section 4, Corollary 4: the passage from "every (s,t) in an open set" to "D(λ) contains an interval for an open set of λ", and the use of Theorem B(i) of the sheet for integers.
 4. Relation (2′), where a dilation by a appears.
 5. Whether Theorem 1 is stated in the literature on arithmetic sums of Cantor sets (projections of product sets, "zero–one law").

## 9. Proposed sheet text (LaTeX)

To be placed in the section "Our progress" after Subsection C (the letter D is free if the sheet still has Subsections A--C), and in "What remains open" the question of part (b) can be completed by: "By the zero--one law above, the answer for a pair is either `no $\lambda$' or `a dense $G_\delta$ of $\lambda$'."

```latex
\subsection*{D. A zero--one law for the scalings}
\begin{quote}
\textbf{Proposition D.} Let $0<a,b<\frac12$ and $\frac{\log b}{\log a}\notin\mathbb Q$. Then the set
$\{\lambda\neq0:\mathrm{Leb}(C_a+\lambda C_b)=0\}$ is either empty or a dense $G_\delta$ subset of $\R\setminus\{0\}$.
The same holds for $\{\lambda\neq0: C_a+\lambda C_b\text{ contains no interval}\}$ and for
$\{\lambda\neq0:\nu^\lambda_{a,b}\text{ is singular}\}$.
\end{quote}

\noindent\emph{Proof.} Put $D(\lambda)=C_a+\lambda C_b$. Splitting off the first digit gives
$D(\lambda)=D(b\lambda)\cup(D(b\lambda)+\lambda(1-b))$, $D(\lambda)=aD(\lambda/a)\cup(aD(\lambda/a)+1-a)$ and, since $C_b=1-C_b$,
$D(-\lambda)=D(\lambda)-\lambda$. Hence the three sets are invariant under multiplication by $a^{\pm1}$, $b^{\pm1}$ and $-1$ (a finite
union of closed sets with empty interior has empty interior; a sum of two positive measures is singular if and only if both are).
They are $G_\delta$: $\lambda\mapsto\mathrm{Leb}(D(\lambda))$ is upper semicontinuous, the sets $\{\lambda:D(\lambda)\text{ contains an
interval of length }1/n\}$ are closed in $\R\setminus\{0\}$, and the singular probability measures form a weak $G_\delta$, while
$\lambda\mapsto\nu^\lambda_{a,b}$ is weakly continuous. If $\lambda_0$ belongs to one of the sets, then so does
$\pm a^mb^n\lambda_0$ for all $m,n\in\Z$, and these numbers are dense because $\log b/\log a\notin\mathbb Q$. $\square$

\smallskip\noindent\emph{Consequences.} (1) For (b), one $\lambda\neq0$ with $\mathrm{Leb}(C_a+\lambda C_b)=0$ gives a dense $G_\delta$ of such
$\lambda$, which has Hausdorff dimension $0$ if $d_a+d_b>1$ (\cite[Theorem~E]{ShSo}); and if $C_a+\lambda C_b$ contains an interval (or has positive measure) for all $\lambda$ in some nonempty open set, then
this holds for every $\lambda\neq0$, in particular for $\lambda=1$. (2) If $\mathrm{Leb}(C_a+\lambda C_b)=0$ for some $\lambda\neq0$,
then there is no set of pairs $(s,t)$ with nonempty interior such that $C_a\cap(sC_b+t)\neq\emptyset$ for all its elements. So for
multiplicatively independent integers $p,q\ge3$ (where null scalings exist by Theorem~B(i)) there is no recurrent compact set in the
sense of \cite{MY} (every point is mapped into the interior), and this method cannot show that $C_{1/p}+\lambda C_{1/q}$ contains an interval, for any $\lambda$, in particular not for
$C_{1/3}+C_{1/4}$. The proposition is elementary; we have not found it in the literature.
```

No new bibliography entries are needed: \texttt{MY} and \texttt{ShSo} are already in the sheet.

(The disclosure sentence at the end of the section stays: "The proofs in this section were generated using Grok Bot using Grok Build.")

---

## Errata after the audit (22 December 2026, 05:12 PT)

From `audit_hostile_A.md`, F1–F7. The blind reconstruction required no correction. No proof changed; the text above is the audited version.

1. *Overlap inside the project (F1), not named in Section 7.* Theorem 1(a) is in `targets/cantor-sums-measure/constructor_A.md`, Section 5 (9 December 2026). Theorem 1(b) is in `targets/cantor-sums-measure/blind_reconstruction_A.md`, R4, item 5. Corollary 2 for intervals is in `targets/cantor-sums-measure/audit_hostile_A.md`, 2.3. `targets/cantor-sums-pisot/audit_hostile_A.md`, 5.2, has Theorem 1(a) in a stronger form (item 3). That robust methods fail for pairs of integers is in `targets/cantor-convolution-integers/constructor_A.md`, Proposition 3.
2. *Novelty (F1, F3).* "NEW AS FAR AS WE CAN TELL" in Section 7 is too strong. The law combines two published arguments. (i) One null scaling gives a dense set of null scalings: M. Pourbarat, arXiv:1306.5880v12, proof of Theorem 1, for the Hausdorff measure of dimension dim K+dim K′ ≤ 1. (ii) The singular parameters form a G_δ and so are residual or miss an interval: Peres–Schlag–Solomyak, *Sixty years of Bernoulli convolutions*, Proposition 8.1; K. Simon, L. Vágó, arXiv:1702.06785, Theorems 9 and 10 and Remark 2. For intervals see also M. Pourbarat, arXiv:2411.14861v4: Lemmas 1 and 2 (invariance), and the remark after Lemma 4, where a gap near an end point is carried from one λ to all λ > 0 by a dense orbit (found by the blind reconstruction). The statement itself was not found.
3. *Criterion (F2).* N ≠ ∅ if and only if inf Leb(C_a+λC_b) = 0 over 1 ≤ λ ≤ 1/b.
4. *Pure type (F4).* By a theorem of Jessen and Wintner ν^λ is singular or absolutely continuous. So Theorem 1(c) says: ν^λ is absolutely continuous for every λ ≠ 0, or singular for a dense G_δ set of λ. This concerns N189.
5. *Corollary 4 (F5).* Better: if there is a null scaling, then C_a and sC_b+t have stable intersection for no s ≠ 0 and no t. In the definition of Moreira and Yoccoz a recurrent compact set lies in a space with two more coordinates (limit geometries). For affine Cantor sets one projects to (s,t), and the proof above applies; negative s are covered by the first part of the corollary.
6. *Section 5.1 (F6).* The value 0.0035 for q = 7 belongs to level (16,8), not (15,8), where it is 0.0209. The values for q = 6, 7 are minima over a grid of 49 scalings; a grid of 65 scalings gives 0.0027 for q = 6.
7. *Section 9 (F7).* The sheet has the shorter text accepted by the audit. The sentence "this method cannot show … for any λ" holds for recurrent sets with interior points only.
