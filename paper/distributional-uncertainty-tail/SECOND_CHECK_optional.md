Curated by Paata Ivanisvili

# Second check of the optional proof of Theorem 3 with C = π²

22 December 2026, 05:47–05:58 PT, by the author of paper audit 2, who also made the merge. The proof was written by the author of paper audit 1. The numbers are those of the final version.

| Addition | Author | In the paper | Verdict |
|---|---|---|---|
| `code_audit1/optional.diff` (md5 3230999c2e4b09d2cda8440f363c3c0e) | paper audit 1 | Theorem 3, Corollary 4(iii), Lemma 5.2, Sections 5.2–5.4 | **VALID**, no repair needed |

**Statement.** If f ∈ L²(ℝ) and f ≢ 0, then e^{π²ab}(T̃_f(a)+β_f(b)) → ∞ as a, b → ∞. Draft 1 had this only with every C > π² in place of π², with another end of the proof. I read the whole new proof line by line and derived every estimate again.

## 1. Lemma 5.2

1. *Step 1.* Jensen's inequality for e^{±πiaξ}φ gives log|φ(ξ)| ≤ πa|y| + E log|φ(X_0)|. Each further step costs πac (Lemma 5.1). D₋ has finite measure and k_c > 0, so P{N > n} decays exponentially, and the part on {N > n} is at most log Λ · P{N > n} → 0.
2. *Step 2.* κ is nondecreasing, κ(s) ≥ s, and |κ(s)−κ(t)| ≤ |s−t| for all signs of s and t. It maps the open set D₋ injectively into (−b,0) and preserves the measure there. P_{i|y|} and k_c are even and do not increase on (0,∞). So both inequalities in (5.3) have the right direction, and P{X_N < 0} = 1 − P{X_N ≥ 0} ≥ P{X*_{N*} ≤ −b}.
3. *Step 3, the two inequalities.* With p = −b−δ and q = δ the distance of s ∈ (−b,0) from ℝ∖(p,q) is larger than δ, and the distance of s < 0 from [q,∞) is larger than δ. W and u are bounded in the strip. cos(π/4) = 1/√2 gives P{ζ_2 < ζ_1} ≤ √2/cosh(πδ/4c) ≤ 3e^{−πδ/4c}. The first two terms in (5.4) are exactly E W(B_{ζ_1}).
4. *Step 3, the sum.* For y ≠ 0: W(ξ*) = πa|y| + E W(X*_0) and u(ξ) = E u(X_0). For y = 0 and x ∈ D₋ the point κ(x) lies in the open interval (−b,0). W ≥ −M on (−∞,−b], and W ≥ −Mh(0) on [0,∞), because h does not increase. ε_δ ≥ 0, because the difference is 0 at the point δ. The error is Ce^{−πδ/8c}·E N* ≤ Ce^{−πδ/8c}/c, so c → 0 is allowed for fixed δ.
5. *Step 3, δ → 0.* h(0) = (2/π)arcsin√(δ/(b+2δ)) → 0. The harmonic measure of the slit plane scales, so ε_δ → 0 by the continuity of log⁺|φ| at 0.
6. *Step 4.* 2log⁺|φ| ≤ log⁺(|φ|²/w) + log⁺w, ∫w log⁺(|φ|²/w) ≤ ∫|φ|² ≤ 1, and 2vw(v²) = P_z(v)+P_z(−v) ≤ 2/(π Im z). The last integral is a Poisson integral of log|(v+i)/v|, and z/(z+i) is outer. The proof even gives A(ξ)/2.

## 2. Sections 5.2 and 5.3

1. *(5.7) and the set D_k.* |D_k∖Σ_k| ≤ a_k^{−2} by Chebyshev's inequality. On ℝ₋∖D_k: |φ_k| ≤ e^{−M} with M = M_k − log a_k. M ≥ ½π²ab − 2log a, because ½π²a(b−b_k) = π²/(2a_k) is small.
2. *(5.8).* With t = −ξ/b: G_b = b Re√(t(1−t)) and h_b = (2/π)Re arcsin√t, so the main term is −πab Re g(t) = −(2π/3)ab^{−1/2}Re(−ξ)^{3/2} + O(ab^{−3/2}|ξ|^{5/2}). The rest is 2log a·h_b ≤ C log a·|ξ/b|^{1/2}. Both are of the form printed in (5.8).
3. *(5.9).* a_ke^{−M_k} → 0 and Fatou's lemma.
4. *λ = ∞.* Almost every x < 0 with f̂(x) ≠ 0 has the three properties that are used. Then Re(−x_k*)^{3/2} ≥ (µ(x)/2)^{3/2} > 0, and (5.8) tends to −∞. So f̂ = 0 on ℝ₋, and (1.4) with K = 1 contradicts the hypothesis. (1.4) does not depend on Section 5, so there is no circle.

## 3. Section 5.4

1. *Bounds.* With √ξ = u+iv we have |y| = 2|u|v, hence Im√ξ ≥ |y|/(2|ξ|^{1/2}). The means of A over discs of radius 1 are at most C + log(1+|ξ_0|). So the φ_k are locally bounded, and Montel's theorem applies.
2. *The limit.* |F| = |f̂| almost everywhere, so F ≢ 0 and f̂ ≠ 0 almost everywhere. Hence µ(x) = |x| and ξ_k* → ξ.
3. *λ = 0.* F grows at most linearly, so it is a polynomial in L²(ℝ), that is, 0.
4. *0 < λ < ∞, signs.* (−w²)^{3/2} = iw³ for Im w > 0, and Re(iw³) = −Im w³. So V(w) ≤ A(w²) ≤ 1 + log 2 < 2 for Im w ≥ 1, and V(iv) = log|F(−v²)| + (2π/3)λv³.
5. *The set J_i.* |D_i′∖Σ_i| ≤ ¼ by (5.7) for f̂ itself, which is equal to F in modulus. (3/2)b − 4 − b − ¼ ≥ b/3 for b ≥ 25.5. So |J_i|/T_i ≥ 1/9.
6. *The gain.* M_i = ½π²λ_ib_i^{3/2} − C_0, and π²/2 = 4.93 > (2π/3)(3/2)^{3/2} = 3.85. So V(iv) ≤ −½λb_i^{3/2} on J_i for large i.
7. *The potential.* i(2−v) is the mirror image of iv in the line Im w = 1, so p_i ≥ 0 and p_i = 0 on this line. p_i ≤ 1.77·T_i on iJ_i. The maximum principle holds with the boundary values 0 ≥ V−2 on the line, −½λb_i^{3/2} on iJ_i, and limsup ≤ 2 at ∞.
8. *The end.* x = 2(τ−1)/v ≤ 1 and log(1+x) ≥ x/2, so p_i(iτ) ≥ (τ−1)/9. b_i^{3/2}/T_i is of the order b_i → ∞, while V(iτ) does not depend on i. So F = 0 on (−4,−1), a contradiction.

## 4. Corollary 4(iii) and the text

C ≥ π² is admissible for T̃_f+β_f by Theorem 3, and then for the larger sum T_f+β_f. C < π² is not, by (1.6). The last paragraph on Theorem 3 in Section 1.4 describes the new proof correctly. The sentence in Section 1.5 that called the case C = π² open is removed.

## 5. Numerical tests (evidence only)

- `code_audit1/check_complex_points.py` and `check_lemma_walk.py` were run again: the same output as in the recorded files.
- `code_audit2/second_check_constants.py` (own test, 5 seconds; output in the file `.txt`): the identity and the expansion before (5.8), Step 4 for 300 random points, both bounds for p_i for random sets J, and the numbers of Section 5.4. No contradiction.

## 6. Not taken over

`code_audit2/optional_1.diff` (md5 3fc8ae8c7a237f47ea84a4cdcd19dd9d), my own addition with a second-order term for Theorem 3, has only one check. It changes the proof of draft 1, which is no longer in the paper.
