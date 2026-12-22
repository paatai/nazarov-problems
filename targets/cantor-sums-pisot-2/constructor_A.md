Curated by Paata Ivanisvili

# N190(b): a zero–one law for the null scalings of C_a + λC_b, and what it says about certificates for Pisot pairs

Problem N190 (F. Nazarov, Y. Peres, P. Shmerkin, arXiv:0905.3850, Section 5). Constructor A, second wave, 22 December 2026.
Start 00:20 PT; this version: see the end of the file.

**Status: PARTIAL.** Proved: for every pair 0 < a, b < 1/2 with log b/log a irrational, the set of λ ≠ 0 with Leb(C_a+λC_b) = 0 is either empty or a dense G_δ, and the same holds for the set of λ for which C_a+λC_b has empty interior and for the set of λ for which the natural measure ν^λ is singular (Theorem 1). Consequences: one null λ gives a dense G_δ of null λ; positive measure (or an interval) for λ in one nonempty open set gives it for every λ ≠ 0; and for every pair with one null λ, in particular for all independent integer pairs with (p−2)(q−2) > 1, no recurrent-set certificate can exist, at any λ, including λ = 1 (Corollaries 2–4). Not claimed: a decision of the open case of (b) (Pisot pairs with (1/a−2)(1/b−2) > 1 and Λ*(1/a)+Λ*(1/b) ≥ 1) for any single pair; the numerical experiments of Section 5 prove nothing.

---

## Claims (self-contained)

**Definitions.** For 0 < a < 1/2 let C_a = {(1−a)Σ_{j≥0} ω_j a^j : ω_j ∈ {0,1}}, and let μ_a be the law of (1−a)Σ ω_j a^j with independent fair ω_j. For λ ∈ J := ℝ∖{0} let D(λ) = C_a + λC_b and let ν^λ = μ_a * (μ_b∘S_λ^{−1}), S_λ(x) = λx (the law of X+λY for independent X ~ μ_a, Y ~ μ_b). Leb is Lebesgue measure on ℝ. "Interval" means nondegenerate interval.

**Theorem 1 (zero–one law).** Let 0 < a, b < 1/2 with log b/log a ∉ ℚ. Each of the following subsets of J is invariant under multiplication by a, a^{−1}, b, b^{−1} and −1, is a G_δ, and is therefore either empty or a dense G_δ in J:
 (a) N = {λ ∈ J : Leb D(λ) = 0};
 (b) N_0 = {λ ∈ J : D(λ) contains no interval};
 (c) N_s = {λ ∈ J : ν^λ is singular with respect to Leb}.

**Corollary 2.** Let 0 < a, b < 1/2, log b/log a ∉ ℚ. If D(λ) contains an interval for every λ in some nonempty open set U ⊂ J, then D(λ) contains an interval for every λ ≠ 0. If Leb D(λ) > 0 for every λ in some nonempty open U ⊂ J, then Leb D(λ) > 0 for every λ ≠ 0, in particular Leb(C_a+C_b) > 0.

**Corollary 3 (question N190(b)).** For a pair as in Theorem 1, the answer to "is there λ ≠ 0 with Leb(C_a+λC_b) = 0?" is yes if and only if the set of such λ is a dense G_δ of ℝ∖{0}.

**Corollary 4 (no certificates for pairs with a null scaling).** Let 0 < a, b < 1/2, log b/log a ∉ ℚ, and suppose Leb D(λ_0) = 0 for some λ_0 ≠ 0. Then there is no set L ⊂ ℝ² with nonempty interior such that C_a ∩ (sC_b + t) ≠ ∅ for every (s,t) ∈ L. In particular no recurrent compact set (in the sense of Moreira and Yoccoz, for C_a and sC_b+t) has nonempty interior. This applies to all pairs a = 1/p, b = 1/q with multiplicatively independent integers p, q ≥ 3 and (p−2)(q−2) > 1, for example (1/3, 1/4), by Theorem B(i) of the sheet.

---

## Claim ledger

| Claim | Tag |
|---|---|
| Theorem 1 (a), (b), (c) | [proved] |
| Corollaries 2, 3 | [proved] |
| Corollary 4 | [proved]; its last sentence uses Theorem B(i) of the sheet (proved in `targets/cantor-sums-pisot`) |
| Section 5.1: for 1/a = 1+√2, 1/b = 5 no recurrent family with margin ≥ 10^{−5} in a rational model | [numerical] |
| Section 5.2: certificate search for three Pisot pairs with thickness products 0.994–0.998 | [numerical] |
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

*Corollary 3* is Theorem 1(a). ∎

*Corollary 4.* If L has an interior point (s_0, t_0) with s_0 ≠ 0 (interior points with s_0 ≠ 0 exist, because the interior of L is open), choose ε > 0 with (s_0−ε, s_0+ε)×(t_0−ε, t_0+ε) ⊂ L and 0 ∉ (s_0−ε, s_0+ε). For these s the set C_a − sC_b = D(−s) contains (t_0−ε, t_0+ε). So N_0 does not meet the open set −(s_0−ε, s_0+ε); by Theorem 1(b) N_0 = ∅. But D(λ_0) is a null set and has empty interior, so λ_0 ∈ N_0, a contradiction. For independent integers p, q ≥ 3 with (p−2)(q−2) > 1 we have Λ(p)+Λ(q) = 1/(p−1)+1/(q−1) < 1 (the inequalities are equivalent), so Theorem B(i) of the sheet gives λ_0. ∎

**Remark (what the corollaries are good for).** (1) The proof of the certificate theorem in `targets/cantor-sums-2` covers a range of s with ratio larger than max(1/a, 1/b), so that every λ can be moved into it. By Corollary 2 this is not needed: one row of cells of a recurrent set is enough. (2) By Corollary 2, positivity for λ in an arbitrarily short interval already gives Leb(C_a+C_b) > 0, that is, a positive answer to N190(a) for the pair. (3) Theorem 4.1 of the source gives a dense G_δ of λ with singular ν^λ for Pisot pairs; Theorem 1(c) shows that for this conclusion a single λ is enough.

---

## 5. Computations for the open Pisot pairs (floating point; nothing in this section is proved)

FILLED IN BELOW AFTER THE RUNS.
