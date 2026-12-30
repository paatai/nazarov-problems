Curated by Paata Ivanisvili

# N141 is equivalent to the finite-dimensional question FD-Q3, and FD-Q3 implies N142. Two loss-free classes for N142 (constructor A)

Target duality-coefficient-problem-8. Started 29 December 2026, 21:28 Pacific. Status: PARTIAL. N141 and N142 remain open in general, but both are now reduced to one question on finite-dimensional convex bodies (Theorem A).

## 0. Table of claims

| Claim | Content | Status |
|---|---|---|
| **Theorem A, Corollaries A.1, A.2** | **N141 ⟺ FD-Q3; FD-Q3 ⟹ N142** (the infinite-dimensional part disappears) | proof in Section 1A |
| Theorem 1 | N142 true, unconditionally and without loss, if the signs come from a countable list | proof in Section 2 |
| Theorem 2, Corollaries 3.1, 3.2 | one-sided domination criterion; N142 true for eigenvector systems | proof in Section 3 |
| Proposition 3 | topological (KKM) criterion for FD-Q3 | proof in Section 4 |
| Proposition 4 | level game: the loss (ln m)^{eta/3} of the correction method | proof in Section 5 |

## 1. Setting

X is a real Banach space, x_1, x_2, … ∈ X* with Σ_j|x_j(f)|² ≤ ‖f‖² for all f ∈ X (Bessel); for example x_j = (·,ψ_j) for an orthonormal system and ‖f‖_2 ≤ ‖f‖_X. |·| is the norm of ℓ², ℓ²_+ the set of a ∈ ℓ² with all a_j ≥ 0, c_00^+ the set of finitely supported c ≥ 0. By duality ‖Σ_jy_jx_j‖_{X*} ≤ |y| for y ∈ ℓ² (the series converges in X*).
X is *finitely C-large* if for every finite J and all a_j ≥ 0 with Σ_Ja_j² ≤ 1 some F ∈ X, ‖F‖ ≤ C, has |x_j(F)| ≥ a_j for j ∈ J. X is *C-large* if the same holds for J = N. N142: does finitely C-large for some C imply C'-large for some C'?
A sign sequence is s = (s_j) ∈ {−1,1}^N. For complex scalars see Remark 2.3.

## 1A. Main theorem: N141 is a finite-dimensional question

For a compact convex symmetric K ⊂ B_2^m let (as on the sheet of N141) d(K) = min_b max_{v∈K}Σb_j|v_j| and L(K) = max_a min{λ ≥ 0 : some v ∈ λK has |v_j| ≥ a_j for all j}, where a, b run through the vectors with entries ≥ 0 and |a| = |b| = 1. For 0 < c ≤ 1 put
φ(c) = sup{L(K) : m ∈ N, K ⊂ B_2^m compact, convex, symmetric, d(K) ≥ c} ∈ [1,∞].
FD-Q3 asks whether φ(c) < ∞ for all c > 0. The *dual condition* of N141 with the constant c is
(D_c) sup_{‖f‖≤1}Σ_jb_j|x_j(f)| ≥ c|b| for all b ∈ c_00^+
(the left side is the largest of the norms ‖Σ±b_jx_j‖_{X*}). A finitely C-large space satisfies (D_{1/C}): solve for a = b/|b|.

On the sheet: N141 has a positive answer if and only if FD-Q3 and N142 both have positive answers. The next theorem removes N142 from this statement.

**Theorem A (compact reduction).** Let X be a Banach space and x_1, x_2, … ∈ X* with Bessel's inequality and (D_c), 0 < c ≤ 1. Let a ∈ ℓ²_+, |a| < 1, and 0 < δ ≤ 1/2. There are numbers 1 ≥ τ_1 ≥ τ_2 ≥ … > 0 with Σ_ja_j²/τ_j² ≤ 1 and a **norm-compact** convex symmetric set W ⊂ X, W ⊂ 8δ^{−3/2}c^{−1}B_X, with
(A1) Σ_j|x_j(F)|²/τ_j² ≤ 1 for all F ∈ W;
(A2) sup_{F∈W}Σ_jb_j|x_j(F)|/τ_j ≥ (1−δ)c|b| for all b ∈ c_00^+.

So the functionals x_j/τ_j on the compact set W satisfy the same two hypotheses, with almost the same constant, and the target a_j/τ_j still has norm ≤ 1.

**Corollary A.1.** Let X satisfy Bessel's inequality and (D_c), and let φ(c_0) < ∞ for some c_0 < c, c_0 ≥ c/2. Then for every a ∈ ℓ²_+ with |a| < 1 there is F ∈ X with |x_j(F)| ≥ a_j for all j and ‖F‖ ≤ 8δ^{−3/2}c^{−1}φ(c_0), δ = 1−c_0/c.

**Corollary A.2.** (a) N141 has a positive answer if and only if FD-Q3 has a positive answer. (b) If FD-Q3 has a positive answer, then so has N142. More precisely, every finitely C-large space is C'-large with C' = C'(C), if φ(c_0) < ∞ for some c_0 < 1/C. So a counterexample to N142 with the constant C gives finite-dimensional bodies K_n with d(K_n) ≥ c_0 and L(K_n) → ∞, for every c_0 < 1/C.

*Proof of Corollary A.1 from Theorem A.* Take W and τ from Theorem A. For n ∈ N let K_n = {(x_j(F)/τ_j)_{j≤n} : F ∈ W}. This is a compact convex symmetric set, K_n ⊂ B_2^n by (A1), and d(K_n) ≥ (1−δ)c = c_0 by (A2) for b supported in {1,…,n}. There is a vector a' ∈ R^n with |a'| = 1 and a'_j ≥ a_j/τ_j for j ≤ n. So some F_n ∈ φ(c_0)W has |x_j(F_n)|/τ_j ≥ a'_j ≥ a_j/τ_j for j ≤ n. Since W is norm-compact, a subsequence of (F_n) converges in X to some F ∈ φ(c_0)W, and |x_j(F)| ≥ a_j for all j. ∎

*Proof of Corollary A.2.* *Large spaces satisfy (D_c) for some c.* If X is large, it is C-large for some C: otherwise for every n there is a^n ∈ ℓ²_+, |a^n| ≤ 1, without a solution of norm ≤ 8^n; the sequence a = sup_n2^{−n}a^n is in ℓ², and if F solves a, then 2^nF solves a^n, so ‖F‖ > 4^n for all n, a contradiction. And C-large spaces satisfy (D_{1/C}).
*If FD-Q3 has a positive answer*, then by Corollary A.1 (D_c) implies largeness for every c > 0. So N141 is true; also N142, because finite C-largeness implies (D_{1/C}); this gives (b), too.
*If FD-Q3 fails*, there are c > 0 and bodies K_n ⊂ B_2^{m_n} with d(K_n) ≥ c and L(K_n) ≥ 4^n. Let X be the ℓ²-sum of the spaces (span K_n, gauge of K_n), with the coordinates as functionals x_j (this is item (i)(a) of the sheet of N141). Bessel's inequality is clear. (D_c): for b = (b^n) take v_n ∈ |b^n|K_n with Σ_jb^n_j|v_{n,j}| ≥ c|b^n|²; then ‖(v_n)‖ ≤ |b| and Σ_nΣ_jb^n_j|v_{n,j}| ≥ c|b|². X is not large: let |a^n| = 1 be such that no v ∈ λK_n with λ < 4^n has |v_j| ≥ a^n_j for all j; a solution (v_n) ∈ X for the target (2^{−n}a^n)_n would have ‖v_n‖ ≥ 2^n for all n. ∎

### Proof of Theorem A

Write |x(G)|_J² = Σ_{j∈J}|x_j(G)|² for G ∈ X. Let β = δ/4 ≤ 1/8, r = 1+β, σ_k = r^{1−k} for k ≥ 1.

**Blocks.** We choose integers 0 = n_0 < n_1 < n_2 < … and finite sets W_1, W_2, … ⊂ B_X in the order n_1, W_1, n_2, W_2, …; J_k = {n_{k−1}+1,…,n_k}. The conditions are, for all k ≥ 1:
(i) Σ_{j>n_k}a_j² ≤ (1−|a|²)2^{−k}r^{−2k};
(ii) for every b ≥ 0 supported in J_k some G ∈ W_k has Σ_{j∈J_k}b_j|x_j(G)| ≥ (1−β)c|b|;
(iii) Σ_{j>n_k}|x_j(G)|² ≤ β2^{−k}r^{−2k} for all G ∈ W_1∪…∪W_{k−1}.
(i) and (iii) hold for large n_k, because a ∈ ℓ², the sets W_1,…,W_{k−1} are finite and Bessel's inequality holds. For (ii): for each unit vector b ≥ 0 of R^{J_k} there is by (D_c) some G ∈ B_X with Σb_j|x_j(G)| > (1−β)c; the same G works in a neighbourhood of b, and the set of these b is compact; so finitely many G are enough.
Let τ_j = σ_k for j ∈ J_k. Then Σa_j²/τ_j² ≤ |a|²+Σ_{k≥1}r^{2k}Σ_{j>n_k}a_j² ≤ |a|²+(1−|a|²) = 1.

**The elements F_b.** For F ∈ X let N(F) = (Σ_j|x_j(F)|²/τ_j²)^{1/2} ∈ [0,∞]. Fix b ∈ c_00^+ with |b| = 1. Let θ_k = |b1_{J_k}|, so Σθ_k² = 1. For θ_k > 0 choose G_k ∈ W_k by (ii) for the vector b1_{J_k}. For independent random signs ε_k let
F_ε = Σ_kε_kσ_kθ_kG_k (a finite sum), A(F_ε) = Σ_jb_j|x_j(F_ε)|/τ_j ≤ N(F_ε).

*Upper bound for N.* By the independence of the signs
E N(F_ε)² = Σ_lΣ_{j∈J_l}Σ_k(σ_k/σ_l)²θ_k²|x_j(G_k)|² = Σ_kθ_k²Σ_lr^{2(l−k)}|x(G_k)|²_{J_l}.
For l ≤ k+1 the factor r^{2(l−k)} is ≤ r², and Σ_l|x(G_k)|²_{J_l} ≤ 1. For l ≥ k+2 the block J_l lies behind n_{l−1}, and G_k ∈ W_k with k ≤ l−2, so by (iii) r^{2(l−k)}|x(G_k)|²_{J_l} ≤ r^{2(l−k)}β2^{−(l−1)}r^{−2(l−1)} ≤ β2^{−(l−1)}. The sum over l ≥ k+2 ≥ 3 is ≤ β/2. Hence E N(F_ε)² ≤ r²+β/2 ≤ 1+3β and E N(F_ε) ≤ 1+3β/2.

*Lower bound for A.* For numbers z_k we have E|Σ_kε_kz_k| ≥ |E ε_lΣ_kε_kz_k| = |z_l|. For j ∈ J_l we use this with z_k = σ_kθ_kx_j(G_k)/τ_j; since τ_j = σ_l, z_l = θ_lx_j(G_l). So
E A(F_ε) ≥ Σ_lθ_lΣ_{j∈J_l}b_j|x_j(G_l)| ≥ Σ_lθ_l(1−β)cθ_l = (1−β)c.
*This is the point of the proof: the coordinates of G_k outside J_k (the spill) are not small, but in the mean over the signs they do not decrease the dual quantity A.*

*Choice of the signs.* Let c_1 = (1−4β)c = (1−δ)c. Then E[A(F_ε)−c_1N(F_ε)] ≥ c[(1−β)−(1−4β)(1+3β/2)] = c[3β/2+6β²] ≥ βc. So for some choice of the signs
A(F_ε) ≥ c_1N(F_ε)+βc; in particular N(F_ε) ≥ A(F_ε) ≥ βc > 0.
Put F_b = F_ε/N(F_ε). Then N(F_b) = 1 and Σ_jb_j|x_j(F_b)|/τ_j ≥ c_1.

**The set W.** Every F_b belongs to
𝒞 = {Σ_kσ_ks_kG_k : G_k ∈ W_k, s_k ∈ R, Σs_k² ≤ (βc)^{−2}}.
Since ‖G_k‖ ≤ 1, Σ_{k>n}σ_k|s_k| ≤ (βc)^{−1}(Σ_{k>n}σ_k²)^{1/2} → 0 uniformly on 𝒞 as n → ∞, and for fixed n the partial sums Σ_{k≤n} form a bounded subset of a finite-dimensional space. So 𝒞 is totally bounded in X. Let W be the closed convex hull of {±F_b : b ∈ c_00^+, |b| = 1}. By Mazur's theorem W is norm-compact, because X is complete. N ≤ 1 holds on the generators, and {F : N(F) ≤ 1} is convex and closed (N is a supremum of continuous seminorms); this gives (A1). (A2) holds by the choice of F_b. Finally Σσ_k² = (1−r^{−2})^{−1} ≤ (3β/2)^{−1}, because 1−r^{−2} = β(2+β)/(1+β)² ≥ 3β/2 for β ≤ 1/8; so ‖F_b‖ ≤ (βc)^{−1}(3β/2)^{−1/2} ≤ β^{−3/2}c^{−1} = 8δ^{−3/2}c^{−1}. ∎

**Remark A.3.** (a) For complex scalars the proof is the same (W the closed absolutely convex hull; the bodies K_n ⊂ C^n are absolutely convex). (b) The completeness of X is used only in Mazur's theorem. By item (v) of the sheet of N142 it cannot be omitted. (c) The solution F that Corollary A.1 gives belongs to a compact set that depends on a. No hypothesis on X** or on the shape of K is needed. (d) Theorem A does not prove N142: for a finitely C-large space X we know that all bodies {(x_j(F))_{j≤n} : ‖F‖ ≤ 1} satisfy L ≤ C, but for the bodies K_n of the proof we know only d(K_n) ≥ (1−δ)/C. In the proof of (A2) the spill is removed by random signs, in the mean; for one solution F it cannot be removed in this way.

## 2. Signs from a countable list

**Theorem 1.** Let 𝒮 be a finite or countable set of sign sequences and C < ∞. Suppose that for every a ∈ ℓ²_+ with |a| ≤ 1 there is s ∈ 𝒮 such that
(S) for every n some F ∈ X with ‖F‖ ≤ C satisfies s_jx_j(F) ≥ a_j for all j ≤ n.
Then for every a ∈ ℓ²_+ with |a| < 1 there are s ∈ 𝒮 and F ∈ X, ‖F‖ ≤ C, with s_jx_j(F) ≥ a_j for all j. In particular X is C'-large for every C' > C.

So N142 has a positive answer, without any loss, whenever the signs of the finite solutions can be chosen from a countable list that does not depend on the finite subsystem. In particular this is so if all finite solutions can have one and the same sign pattern (for instance x_j(F) ≥ a_j > 0).

*Proof.* For s ∈ 𝒮 and y ∈ ℓ² let ζ_s(y) = Σ_jy_js_jx_j ∈ X*, and
A_s = {a ∈ ℓ²_+ : |a| ≤ 1, ⟨c,a⟩ ≤ C‖ζ_s(c)‖ for all c ∈ c_00^+}.
A_s is closed in ℓ². If (S) holds for a and s, then a ∈ A_s: for c supported in {1,…,n} and F as in (S), ⟨c,a⟩ ≤ Σc_js_jx_j(F) = ζ_s(c)(F) ≤ C‖ζ_s(c)‖. So {a ∈ ℓ²_+ : |a| ≤ 1} = ∪_{s∈𝒮}A_s.

*Step 1 (Baire).* Fix a ∈ ℓ²_+ with |a| < 1. The set U = {a' ∈ ℓ² : a'_j ≥ a_j for all j, |a'| ≤ 1} is closed in ℓ², hence a complete metric space, not empty, and U = ∪_{s∈𝒮}(A_s∩U). By Baire's theorem there are s ∈ 𝒮, a_0 ∈ U and r > 0 with {a' ∈ U : |a'−a_0| < r} ⊂ A_s. Let a_1 = (1−τ)a_0+τa with a small τ ∈ (0,1): then a_1 ≥ a, |a_1| < 1 and |a_1−a_0| < r/2. Choose ρ > 0 with ρ < r/2 and |a_1|+ρ ≤ 1. For h ∈ ℓ²_+ with |h| ≤ ρ we have a_1+h ∈ U and |a_1+h−a_0| < r, so a_1+h ∈ A_s. With h = ρc/|c| this gives
(2.1) ⟨c,a_1⟩+ρ|c| ≤ C‖ζ_s(c)‖ for all c ∈ c_00^+, c ≠ 0,
and by continuity for all c ∈ ℓ²_+.

*Step 2 (approximate solutions near a_1).* Let Q = {g ∈ ℓ² : there is F ∈ X, ‖F‖ ≤ C, with g_j ≤ s_jx_j(F) for all j}. Q is convex. *Every g_0 ∈ ℓ² with |g_0−a_1| ≤ ρ lies in the closure of Q.* Otherwise, by the Hahn–Banach theorem, some y ∈ ℓ² has ⟨y,g_0⟩ > sup_{g∈Q}⟨y,g⟩. Since −te_i ∈ Q for all t ≥ 0 (take F = 0), y_i ≥ 0 for all i. For every F with ‖F‖ ≤ C the sequence (s_jx_j(F)) is in ℓ² by Bessel's inequality, so it is in Q, and sup_Q⟨y,·⟩ ≥ sup_{‖F‖≤C}ζ_s(y)(F) = C‖ζ_s(y)‖ ≥ ⟨y,a_1⟩+ρ|y| ≥ ⟨y,g_0⟩ by (2.1), a contradiction.

*Step 3 (exact solution in X).* Let e_0 = a_1. Suppose |e_k−a_1| ≤ ρ(1−2^{−k}). By Step 2 there is g_k ∈ Q with |e_k−g_k| ≤ 2^{−k−1}ρ. Put e_{k+1} = 2e_k−g_k; then |e_{k+1}−a_1| ≤ |e_k−a_1|+|e_k−g_k| ≤ ρ(1−2^{−k−1}). So the construction goes on for all k, and e_k = ½g_k+½e_{k+1} gives a_1 = Σ_{k=0}^K2^{−k−1}g_k+2^{−K−1}e_{K+1} → Σ_{k≥0}2^{−k−1}g_k, because (e_k) is bounded. Let F_k ∈ X, ‖F_k‖ ≤ C, g_{k,j} ≤ s_jx_j(F_k). The series F = Σ_{k≥0}2^{−k−1}F_k converges in X, ‖F‖ ≤ C, and s_jx_j(F) = Σ2^{−k−1}s_jx_j(F_k) ≥ Σ2^{−k−1}g_{k,j} = a_{1,j} ≥ a_j for all j. ∎

**Remark 2.1 (what a counterexample to N142 looks like).** Let X be finitely C-large, a ∈ ℓ²_+, |a| < 1, and suppose that no F ∈ X satisfies |x_j(F)| ≥ a_j for all j. For a' ∈ ℓ²_+, |a'| ≤ 1, let S(a') = {s : a' ∈ A_s} (A_s as in the proof). S(a') is not empty: finite C-largeness gives solutions F_n of the first n inequalities, and a cluster point s of their sign patterns in {−1,1}^N satisfies (S) for a'. Steps 2 and 3 used only (2.1), and (2.1) fails for (a_1,s,ρ) if and only if a_1+h ∉ A_s for some h = ρc/|c|. Hence:
 *for every a_1 ≥ a with |a_1| < 1, every sign sequence s and every small ρ > 0 there is a finitely supported h ≥ 0, |h| = ρ, with s ∉ S(a_1+h).*
So an arbitrarily small increase of the target forces a change of the signs, at every target a_1 ≥ a and for every choice of s. On the other hand the graph of S is closed, so S is upper semicontinuous with compact values in the compact metric space {−1,1}^N; by Fort's theorem S is continuous at all points of a dense G_δ-subset of {a_1 ≥ a, |a_1| ≤ 1}. At such a point, for s ∈ S(a_1) and every n there is ρ_n > 0 such that for |h| ≤ ρ_n some s' ∈ S(a_1+h) agrees with s on {1,…,n}: the forced changes take place only at coordinates that tend to infinity as h → 0. Finally, a list that is countable modulo finite changes is countable, so in a counterexample the signs come from uncountably many classes modulo finite changes.

**Remark 2.2 (the hypothesis is not necessary).** By item (xi) of the N141 sheet, for every i there are m_i and a compact symmetric convex K_i ⊂ B_2^{m_i} with L(K_i) = 1 such that for any i sign vectors τ^1,…,τ^i some unit vector b ≥ 0 satisfies max_{v∈K_i}Σ_jτ^k_jb_jv_j ≤ 2^{−i} for k ≤ i. Let X be the ℓ²-sum of the spaces with unit balls K_i. X is C'-large for every C' > 1 (item (iii) of the N142 sheet), but no countable list s^1, s^2, … has the property in Theorem 1, whatever C is: choose unit vectors b^i for the restrictions of s^1,…,s^i to the block i, and a = c_0Σ_ii^{−1}b^i with |a| ≤ 1. If (S) held for a and s^k with the constant C, then testing with c = b^i would give c_0/i ≤ C2^{−i} for all i ≥ k, which is false for large i. So Theorem 1 does not contain all large spaces; it shows that the difficulty of N142 is exactly the dependence of the signs on the target.

**Corollary 2.3 (N141 with fixed signs).** Let c > 0 and let s be one sign sequence with ‖Σ_jb_js_jx_j‖ ≥ c|b| for all b ∈ c_00^+. Then for every a ∈ ℓ²_+ with |a| < 1 some F ∈ X with ‖F‖ ≤ 1/c satisfies s_jx_j(F) ≥ a_j for all j.
*Proof.* For all c' ∈ c_00^+ and a_1 ∈ ℓ²_+, ρ > 0 with |a_1|+ρ ≤ 1: ⟨c',a_1⟩+ρ|c'| ≤ |c'| ≤ c^{−1}‖ζ_s(c')‖. This is (2.1) with C = 1/c and a_1 = a; use Steps 2 and 3. ∎
(The dual condition (D) of N141 says that for each b ≥ 0 there are signs s(b) with this inequality. The corollary treats the case in which s does not depend on b. A countable list of signs in (D) is not covered: the Baire argument then gives the inequality only near one b.)

**Remark 2.4 (complex scalars).** If X is complex, replace {−1,1} by the unit circle and s_jx_j(F) by Re(s_jx_j(F)). The proof is the same (ζ_s(y) real-linear, Hahn–Banach for the real space X). Since each complex number z satisfies Re(ωz) ≥ cos(π/k)|z| for one of the k-th roots of unity ω, countable lists of sequences of k-th roots of unity may be used, with the loss 1/cos(π/k).

## 3. One-sided domination

The weak limit of the finite solutions solves the problem in X**. The following criterion says when a convex combination of elements of X can replace it. (Bessel's inequality is not used in Theorem 2.)

**Theorem 2.** Let a_j ≥ 0, let v_j ≠ 0 be real numbers with |v_j| ≥ a_j for all j and a_j/|v_j| → 0, and let B, M < ∞. Suppose that there are F_1, F_2, … ∈ X with ‖F_i‖ ≤ B such that the numbers t_{ij} = x_j(F_i)/v_j satisfy
(1) lim_{i→∞}t_{ij} = 1 for every j; (2) liminf_{j→∞}t_{ij} ≥ 0 for every i; (3) t_{ij} ≥ −M for all i, j.
Then for every δ ∈ (0,1/2] there is F ∈ X with ‖F‖ ≤ B and |x_j(F)| ≥ (1−δ)a_j for all j.

*Proof.* Let θ = 1/(8M+8), λ_i = θ(1−θ)^{i−1}, Λ_i = Σ_{l≥i}λ_l = (1−θ)^{i−1}; so Λ_1 = 1, λ_i = θΛ_i, Mλ_i ≤ Λ_i/8 and Λ_i = Λ_{i+1}/(1−θ) ≤ (8/7)Λ_{i+1}. We choose finite sets E_1 ⊂ E_2 ⊂ … with i ∈ E_i and indices k_1 < k_2 < … in the order E_1, k_1, E_2, k_2, … such that for all i ≥ 1
(α) |v_j| ≥ 5a_j/Λ_{i+1} for j ∉ E_i; (β) t_{k_l,j} ≥ −Λ_{i+1}/8 for j ∉ E_i and l ≤ i−1; (γ) t_{k_i,j} ≥ 1−δ for j ∈ E_i.
(α) and (β) hold for a large finite set E_i because a_j/|v_j| → 0 and by (2); (γ) holds for large k_i by (1). Let F = Σ_iλ_iF_{k_i}. The series converges in X, ‖F‖ ≤ B, and x_j(F)/v_j = Σ_lλ_lt_{k_l,j}.
If j ∈ E_1, then all terms have t_{k_l,j} ≥ 1−δ by (γ), so x_j(F)/v_j ≥ 1−δ and |x_j(F)| ≥ (1−δ)a_j.
If j ∈ E_{i+1}∖E_i, i ≥ 1, then t_{k_l,j} ≥ 1/2 for l ≥ i+1 by (γ); t_{k_i,j} ≥ −M by (3); t_{k_l,j} ≥ −Λ_{i+1}/8 for l ≤ i−1 by (β). Hence
x_j(F)/v_j ≥ ½Λ_{i+1}−Mλ_i−Λ_{i+1}/8 ≥ Λ_{i+1}(1/2−1/7−1/8) ≥ Λ_{i+1}/5,
and |x_j(F)| ≥ Λ_{i+1}|v_j|/5 ≥ a_j by (α). ∎

Only negative values of t_{ij} are restricted: the approximations F_i may be much too large at far coordinates, or have the right sign and any size, but they must not be much larger than v with the wrong sign. Bounded truncations (t_{ij} ∈ {0,1}) and Fejér means (t_{ij} ∈ [0,1]) are special cases.

**Corollary 3.1 (diagonal operators).** Let X be finitely C-large, and let T_n: X → X be weakly compact operators with ‖T_n‖ ≤ B_0 and T_n^*x_j = t_{nj}x_j, where the real numbers t_{nj} satisfy t_{nj} ≥ −M, lim_nt_{nj} = 1 for every j and liminf_jt_{nj} ≥ 0 for every n. Then X is C'-large for every C' > B_0C.

*Proof.* Let a_j ≥ 0, Σa_j² ≤ 1, δ ∈ (0,1/2]. Replacing a_j by a_j+δ2^{−j−2} (this changes |a| by at most δ) we may assume a_j > 0 and |a| ≤ 1+δ. Choose w_j ≥ 1, w_j → ∞, with Σw_j²a_j² ≤ (1+2δ)². For every n some F_n ∈ X, ‖F_n‖ ≤ (1+2δ)C, has |x_j(F_n)| ≥ w_ja_j for j ≤ n. Let F** ∈ X** be a weak* cluster point, v_j = F**(x_j); then |v_j| ≥ w_ja_j. Since T_n is weakly compact, G_n = T_n**F** belongs to X, ‖G_n‖ ≤ (1+2δ)B_0C, and x_j(G_n) = F**(T_n^*x_j) = t_{nj}v_j. Theorem 2 gives F ∈ X, ‖F‖ ≤ (1+2δ)B_0C, with |x_j(F)| ≥ (1−δ)a_j for all j. Divide by 1−δ and let δ be small. ∎

**Corollary 3.2 (eigenfunctions).** Let (T,μ) be a probability space, {ψ_j} an orthonormal system in L²(T), λ_j ≥ 0, λ_j → ∞, and (P_t)_{0<t≤1} self-adjoint bounded operators on L²(T) with P_tψ_j = e^{−tλ_j}ψ_j. Let X ⊂ L²(T) be a Banach space, ‖f‖_2 ≤ ‖f‖_X, such that P_t(X) ⊂ X, sup_t‖P_t‖_{X→X} ≤ B_0 and every P_t is weakly compact on X. If X is finitely C-large with respect to {ψ_j}, then it is C'-large for every C' > B_0C.
*Proof.* (P_tf,ψ_j) = (f,P_tψ_j) = e^{−tλ_j}(f,ψ_j). Use Corollary 3.1 with T_n = P_{1/n}, t_{nj} = e^{−λ_j/n} ∈ (0,1], M = 0. ∎

*Examples.* (a) T a compact Riemannian manifold, P_t the heat semigroup, ψ_j any orthonormal system of eigenfunctions of the Laplacian (in every eigenspace an arbitrary orthonormal family), X = C(T), or any closed subspace of C(T) that is invariant under the heat semigroup, for instance the continuous functions on the sphere S^d whose spherical harmonics have degrees in a given set Λ; here P_t is compact and B_0 = 1. The sheet names the spaces C_Λ with systems that do not consist of characters as natural test cases; for spherical harmonics the answer is yes. (b) T a compact metrizable group and X a homogeneous Banach space of functions on it: central approximate identities act on every isotypic component as a scalar t_{nπ} with t_{nπ} → 1 (n → ∞) and t_{nπ} → 0 (π → ∞), and convolution operators with trigonometric polynomials have finite rank; (take k_n ≥ 0 central trigonometric polynomials with k_n(g^{−1}) = k_n(g), ∫k_n = 1, concentrating at the unit; then t_{nπ} is real, |t_{nπ}| ≤ 1, B_0 = 1, and each isotypic component has finite dimension); so ψ_j may be any orthonormal system of functions each of which lies in one isotypic component (characters on the circle, matrix coefficients). For characters on the circle this is the case known before (sheet, "The characters: yes, by convolution").

**Remark 3.3 (what is missing for general systems).** Let X have a bounded sequence of weakly compact operators T_n with ‖T_n^*x_j−x_j‖ → 0 for each j, let F** ∈ X** be a weak limit of finite solutions and v_j = F**(x_j). Then (1) and (2) of Theorem 2 can usually be arranged for F_n = T_n**F**, and only (3) is missing: F**(T_n^*x_j) ≥ −M|v_j| in the direction of the sign of v_j.

## 4. A topological criterion for FD-Q3

K ⊂ B_2^m compact, convex, symmetric; a ∈ R^m, a_j > 0, |a| = 1; Δ = {β ∈ R^m : β_j ≥ 0, Σβ_j = 1}; for β ∈ Δ and w ∈ R^m let f_β(w) = Σ_jβ_j|w_j|/a_j. This is linear in β and a seminorm in w.

If d(K) ≥ c, then *for every β ∈ Δ there is w ∈ c^{−1}K with f_β(w) ≥ 1*: put b_j = β_j/a_j; some v ∈ K has Σb_j|v_j| ≥ c|b| ≥ cΣa_jb_j = c. Largeness asks for one w that is good for all β at the same time.

**Proposition 3.** Suppose that for some Λ there is a continuous map w: Δ → ΛK with f_β(w(β)) ≥ 1 for all β ∈ Δ. Then some w_0 = w(β_0) ∈ ΛK satisfies |w_{0,j}| ≥ a_j for all j.

*Proof.* The sets A_j = {β ∈ Δ : |w_j(β)| ≥ a_j} are closed. If β is in the face Δ_J (β_j = 0 for j ∉ J), then Σ_{j∈J}β_j|w_j(β)|/a_j ≥ 1, so |w_j(β)| ≥ a_j for some j ∈ J. Hence Δ_J ⊂ ∪_{j∈J}A_j for all J, and by the theorem of Knaster, Kuratowski and Mazurkiewicz ∩_jA_j ≠ ∅. ∎

So FD-Q3 asks whether the selection β ↦ w(β) given by (D) can be made continuous at the cost of a constant. The half-spaces O_w = {β ∈ Δ : f_β(w) > 1}, w ∈ c^{−1}K·(1+ε), cover Δ; they are convex, so there is no obstruction in the cover itself (its nerve is contractible). The obstruction is the cancellation in convex combinations Σρ_i(β)w_i. For two vectors it can always be avoided by the choice of a sign:

**Lemma 4.1.** Let f be a seminorm on a real vector space and f(w) = f(w') = 1. For one of the two signs, f(cos θ·w ± sin θ·w') ≥ 1/4 for all θ ∈ [0,π/2].

*Proof.* Otherwise there are θ_1, θ_2 ∈ [0,π/2] with f(u_1) < 1/4, f(u_2) < 1/4 for u_1 = cos θ_1w+sin θ_1w', u_2 = cos θ_2w−sin θ_2w'. Since f(u_i) ≥ |cos θ_i−sin θ_i| = √2|sin(θ_i−π/4)|, we get |θ_i−π/4| < 10.2° for i = 1, 2, and θ_1+θ_2 ∈ (69°,111°). From sin θ_2u_1+sin θ_1u_2 = sin(θ_1+θ_2)w we get sin(θ_1+θ_2) ≤ (sin θ_2+sin θ_1)/4 ≤ 1/2, but sin(θ_1+θ_2) > sin 69° > 0.9. ∎

(So for every β any two points of {w ∈ c^{−1}K : f_β(w) ≥ 1} can be joined, after a change of the sign of one of them, by a path in {w ∈ √2c^{−1}K : f_β(w) ≥ 1/4}: scale both to f_β = 1 and use the lemma. For k+1 overlapping vectors with k ≥ 2 I have no bound for the loss that does not grow with k; the dimension k of the nerve can be as large as m−1.)


## 5. The level game: why successive corrections lose a power of the logarithm

*Motivation.* Suppose that K has the property: for every b ≥ 0 some v ∈ |b|K satisfies ||v|−b| ≤ η|b| (this holds with η² = 2ε if d(K) ≥ 1−ε). The method of successive corrections keeps a vector w ∈ RK, chooses b on a set S of coordinates where |w_j| is too small, and replaces w by w+v or w−v. On S, a guaranteed new level y_j needs b_j ≥ |w_j|+y_j, because the signs of v_j are not known; outside S the vector w is changed by ±v_j, |v1_{S^c}| ≤ η|b|. The following game contains exactly this information, for a = (1,…,1)/√m, and charges the solver only for y.

**Level game LG(η,m), 0 < η ≤ 1/2.** Every j ∈ {1,…,m} has mass 1/m; ‖u‖ = (m^{−1}Σu_j²)^{1/2}. A state is x ∈ [0,∞)^m; at the start x = 0. *One move:* the solver chooses S ⊂ {1,…,m} and y_j ≥ 0 (j ∈ S) and sets x_j := y_j on S; the cost is c = ‖y1_S‖. The adversary names δ ∈ R^m with ‖δ‖ ≤ ηc. The solver chooses ε ∈ {−1,1}, and x_j := |x_j+εδ_j| for all j. The solver has won when x_j ≥ 1 for all j after a move.

**Proposition 4.** Let Λ ≥ 1 and ln m ≥ 2(4Λ)^{2.8/η}ln(80Λ/η)+1. Then the adversary can prevent a win as long as the total cost is ≤ Λ. Hence every winning strategy has worst-case total cost ≥ c(η)(ln m)^{η/3}, c(η) > 0.

*Proof.* **Parameters.** θ = η/4 ≤ 1/8, q = 1−θ, t_0 = 4Λ, t_k = t_0q^k, n = min{k : t_k < 1} ≤ (4/η)ln(4Λ)+1. So t_k ≥ 1 for k < n and t_n ≥ 7/8. Let κ = η²/(96Λ²), N_1 = ⌊m/16⌋, N_{k+1} = ⌊κN_k²/m⌋. Then ΣN_k ≤ m/8.
*N_n ≥ 2:* let p_1 = 1/32, p_{k+1} = κp_k²/2. Then ln(1/p_{k+1}) = 2ln(1/p_k)+ln(2/κ), so ln(1/p_k) ≤ 2^{k−1}ln(64/κ) ≤ 2^nln(80Λ/η) for k ≤ n, and 2^n ≤ 2(4Λ)^{2.8/η}. By the assumption mp_k ≥ e for k ≤ n. By induction N_k ≥ mp_k: κN_k²/m ≥ mκp_k² = 2mp_{k+1} > 1, and ⌊z⌋ ≥ z/2 for z ≥ 1.

**Reserves.** The adversary keeps disjoint sets R_1,…,R_n with R_k ⊂ {j : x_j ≤ t_k}; at the start |R_k| = N_k. He will maintain N_k/2 ≤ |R_k| ≤ N_k. At every moment let R_0 be the set of all j ∉ R_1∪…∪R_n with x_j ≤ t_0. A move with cost c increases ‖x‖ by at most (1+η)c, also at the moment before δ is named; so ‖x‖ ≤ 2Λ, #{x_j > t_0} ≤ m/4 and |R_0| ≥ m/2.

**Answer to one move.** Let l_k ≤ N_k be the number of elements of R_k that the solver has put above t_k. They are removed from R_k. We have
(5.1) c² ≥ m^{−1}Σ_kl_kt_k².
For every k with l_k > 0 the adversary replaces them as follows. He chooses a supply: the set R_{k−1} if k = 1 or if at least N_{k−1}/4 elements of R_{k−1} are left (*normal case*), and R_0 otherwise (*exceptional case*). He takes 2l_k elements of the supply (possible, see below). If at least l_k of them have x_j ≤ t_k, then l_k of these are put into R_k and nothing else is done. If only u < l_k have x_j ≤ t_k, these are put into R_k; of the others he takes two disjoint sets A, B with l_k−u elements each and names δ_j = −(x_j−t_k) on A, δ_j = x_j−t_k on B. For ε = 1 the elements of A, for ε = −1 the elements of B arrive exactly at the level t_k and are put into R_k. At most 2l_k elements leave the supply (the new elements of R_{k−1} are added only after this). All other δ_j are 0. So R_k gets back exactly l_k elements.

**The supplies suffice.** Normal case, k ≥ 2: 2l_k ≤ 2N_k ≤ 2κN_{k−1}²/m ≤ N_{k−1}/4. From R_0 at most 2ΣN_k ≤ m/4 ≤ |R_0| elements are needed in one move.

**The energy.** *Normal case:* the elements used satisfy t_k < x_j ≤ t_{k−1}, so |δ_j| ≤ t_{k−1}−t_k = (θ/q)t_k ≤ (2η/7)t_k. By (5.1) all normal cases of the move together contribute at most m^{−1}Σ_k2l_k(2η/7)²t_k² ≤ 0.17η²c² to ‖δ‖². *Exceptional case for k ≥ 2:* before the move |R_{k−1}| ≥ N_{k−1}/2, after it fewer than N_{k−1}/4 elements are left, so l_{k−1} ≥ N_{k−1}/4, and by (5.1), since t_{k−1} ≥ 1, c² ≥ N_{k−1}/(4m). Here |δ_j| ≤ t_0 = 4Λ, so the contribution is at most
m^{−1}·2N_k·16Λ² ≤ 32Λ²κN_{k−1}²/m² ≤ 128Λ²κc²N_{k−1}/m.
The sum over k is ≤ 128Λ²κc²/8 = 16Λ²κc² = η²c²/6. Together ‖δ‖² ≤ (0.17+0.17)η²c² ≤ η²c².

**The invariant.** R_k (1 ≤ k < n) loses elements for good only when it is the supply of R_{k+1}. Let c_i be the cost of the i-th move and l^{(i)} the number l_{k+1} in it. By (5.1) and l^{(i)} ≤ N_{k+1}: l^{(i)} ≤ (N_{k+1}l^{(i)})^{1/2} ≤ (N_{k+1}m)^{1/2}c_i/t_{k+1} ≤ (8/7)(N_{k+1}m)^{1/2}c_i. So the total loss is at most 2Σ_il^{(i)} ≤ (16/7)Λ(N_{k+1}m)^{1/2} ≤ (16/7)Λκ^{1/2}N_k ≤ N_k/2, since Λκ^{1/2} = η/√96 ≤ 0.06. Hence |R_k| ≥ N_k/2 after every move.

**End.** R_n is never a supply, so |R_n| = N_n ≥ 2 after every move, and x_j ≤ t_n < 1 on R_n. The solver has not won.
If a strategy wins with total cost ≤ Λ (Λ ≥ 1) against every adversary, then ln m < 2(4Λ)^{2.8/η}ln(80Λ/η)+1, that is Λ ≥ c(η)(ln m)^{η/3}, because 1/2.8 > 1/3. ∎

**What Proposition 4 says and what it does not say.** (i) It is a statement about a method and not about N141. It shows that near isometry (d(K) ≥ 1−ε) with successive corrections, using of every new vector only ||v|−b| ≤ η|b|, cannot give a bounded L(K). The known upper bound for this case, (ln m)^{C√ε}, has the same form with η = (2ε)^{1/2}; so for this method the form is right. (ii) A positive answer for d(K) close to 1 has to use the convexity of K on two different vectors v, v' (averages), or the exact position of the errors. (iii) The adversary's answers are not known to come from one convex set K. To build such a K is exactly the task of a counterexample; Section 6 says why the first attempts fail. (iv) Moves that raise one half of a set and lower the other half by the same amount cost here as much as the raise; a solver that is allowed such moves at a lower price is not covered.

## 6. What remains open; notes for the other constructors

**6.0. The state after Theorem A.** N141 ⟺ FD-Q3 ⟹ N142. So a proof of FD-Q3 settles everything, and a negative answer to N142 would be a negative answer to FD-Q3. Open: FD-Q3 itself (known: L(K) grows at most like a power of ln m for fixed d(K)); N142 without FD-Q3; and whether N142 implies FD-Q3, that is, whether the failure of FD-Q3 can be used to build a finitely C-large space that is not large. (A simple attempt with bodies K_n' as in FD-Q3 and a common parameter q in all blocks fails: if the blocks can be solved with parameters of size O(norm of the target), then the difference of two solutions with the same parameter, one of which dominates the other, is a solution with parameter 0.)

**6.1. N142 without FD-Q3: the exact gap.** Put K = {(F**(x_j))_j : ‖F**‖_{X**} ≤ 1}, the closure in ℓ² of K_0 = {(x_j(F))_j : F ∈ X, ‖F‖ ≤ 1}. Finite C-largeness says: every a ∈ ℓ²_+, |a| ≤ 1, is dominated by some |v|, v ∈ CK. N142 asks for v ∈ C'K_0. For F ∈ X** let d(F) be the distance to X.
(a) *The distance alone is no obstruction.* Suppose that X contains vectors u_i with x_j(u_i) = 1 for i = j and = 0 for i ≠ j. Then for every a and every τ > 0 there is F ∈ X** with |F(x_j)| ≥ a_j for all j and d(F) ≤ τ: take z ∈ X** with |z(x_j)| ≥ a_j for j > n, ‖z‖ ≤ C|a1_{(n,∞)}| ≤ τ, and add a combination of u_1,…,u_n that makes the first n coordinates large. The norms of these F are not bounded as τ → 0 if one does it naively; with bounded norms one needs a solution F for which every later correction of small norm keeps the signs.
(b) *One step of a compactness proof.* Let F ∈ X**, ‖F‖ ≤ C, |F(x_j)| ≥ a_j. By Mazur's theorem there is G ∈ X, ‖G‖ ≤ C, with |(x_j(G)−F(x_j))_j| as small as we like. If the next solution F' dominates max(a,|x_j(G)|/M) (cost C/M in the norm of the target) and has at coordinate j the sign of x_j(G), then G can be used with the weight 1/(8M+8) in the proof of Theorem 2. With M = M_i ~ i the total cost ΣC²/M_i² is finite and the total weight Σ1/M_i is infinite. So Theorem 2 would give a solution in X, if for each coordinate j the signs of the solutions F_i, F_{i+1}, … did not change any more, except for a set of i with Σ1/M_i < ∞. **Only this sign coherence is missing.** By Remark 2.1 a counterexample must violate it for every way of choosing the F_i.
(c) *Two one-sided cases (sketch, not used elsewhere).* Cut N into blocks. If every solution for a block has no coordinates before the block, choose the blocks one after the other from left to right, each next block so far away that the tails of all previous vectors (approximated in X) are small there. If every solution has no coordinates behind its block, choose from right to left with |a1_{block i}| decreasing faster than (2+2C)^{−i} and use compactness. The difficulty is the simultaneous presence of both spills.

**6.2. N141: a reformulation as a discrepancy question.** For a matrix Z with m columns let K_Z = {v ∈ R^m : |v| ≤ 1, ‖Zv‖_∞ ≤ 1}. Every compact symmetric K ⊂ B_2^m is the intersection of B_2^m with such a set (with infinitely many rows). d(K_Z) ≥ c says: for every b ≥ 0, |b| = 1, some v with |v| ≤ 1, ‖Zv‖_∞ ≤ 1 has Σb_j|v_j| ≥ c. This is a weighted, hereditary *partial colouring* property. L(K_Z) ≤ Λ says: for every a ≥ 0, |a| = 1, some v with |v_j| ≥ a_j has |v| ≤ Λ and ‖Zv‖_∞ ≤ Λ: a *full colouring* of bounded discrepancy with weights at our disposal upwards. So N141 asks whether partial colourings with discrepancy O(1) for all weights give full colourings with discrepancy O(1), if the size of each colour may be increased. The iteration of partial colourings loses the logarithm; Proposition 4 is the quantitative form of this loss.
*Why classical examples do not decide it.* Three permutations have partial colourings with discrepancy O(1), while every ±1 colouring has discrepancy ≥ c log m. But (i) with the normalization in which discrepancy O(1) of ±1 colourings corresponds to v_j = ±m^{−1/2}, the rows of Z carry the factor m^{1/2}, and (D) fails for concentrated weights (b = one unit vector needs a vector v ∈ B_2^m with |v_1| ≥ c and all partial sums O(m^{−1/2})); (ii) the lower bound for full colourings uses that the colours are ±1 (parity), and I do not know it for free sizes |v_j| ≥ 1.
*The averaging attack.* If the errors of the partial colourings on far coordinates are independent for different choices of the vectors, then the mean of N vectors with equal signs on S has errors smaller by N^{−1/2}, and successive corrections with such means are bounded. So in a counterexample to N141 the errors must be *forced*: for every pair of vectors with the same signs on S the errors outside S must be positively correlated.

**6.3. Consequences for the search.** By Theorem A one should look only for finite-dimensional bodies: a sequence K_n with d(K_n) ≥ c and L(K_n) → ∞ decides N141 negatively, and nothing else can. A counterexample to N142 is harder: besides such bodies it needs uncountably many sign classes, changes of the signs under arbitrarily small increases of the target (Remark 2.1), both spills (6.1(c)), and wrong signs of size ≫ |v_j| in all approximations by elements of X (Theorem 2).
