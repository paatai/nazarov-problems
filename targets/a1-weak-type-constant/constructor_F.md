Curated by Paata Ivanisvili

# N027: the free boundary at (C(Q),C(Q)), and two-sided bounds for C(Q) from one function of one variable (constructor F)

**Status: 29 December 2026, 22:31 PT.** Sections 1-4 PROVED by hand, not yet checked by a second reader. Section 5: numerical. d = 1, multipliers ±1 (same function as for |ε_J| ≤ 1, sheet N026).
Notation: z = (a,b), x = (b−a)/2, U(z,s), 1 ≤ s ≤ Q, as on the sheet; g = U(·,Q); C = C(Q) = min{c : g(c,c) = 0}; X_p(z) = max_s[U(z,s)+p(Q−s)] = W_p+pQ. "Biconcave" = concave in a and in b. The *gain of a jump* is
 S(z) = sup{ ½g(z₊)+½X_p(z₋) : z = ½(z₊+z₋) on a horizontal or vertical line, g(z₊) > 0, p = g(z₊)/Q }.

## 1. Results

**The class 𝒫_Q.** Nodes 0 = t₀ < t₁ < … < t_n = c, slopes 0 < q₁ < … < q_n, φ continuous and piecewise linear on [0,c], φ' = −q_i on (t_{i−1},t_i), φ(c) = 0, with
 φ(0)² = Q and ∫₀^c φ'² = ½. (1)
Put φ_i = φ(t_i), σ(a) = ∫_a^c φ'², σ_i = σ(t_i), c_i = t_i+φ_i/q_i for 1 ≤ i ≤ n (so φ = q_i(c_i−a) on [t_{i−1},t_i] and c₁ > c₂ > … > c_n = c), c₀ = ∞.
By (1), c²Var(φ') = c∫φ'²−(∫φ')² = c/2−Q (Var for the uniform distribution on [0,c]). So
 **c = 2Q+2c²Var(φ').** (2)

**The function F_φ.** For 0 ≤ a ≤ b let F(a,b) = φ(a)²−(b−a)σ(a) if a ∈ [t_{i−1},t_i], b ≤ c_i ("zone b"), and F(a,b) = −λ(b)(b−a), λ(b) = σ_i−φ_i²/(b−t_i), if c_{i+1} ≤ b ≤ c_i, a ≥ t_i, 0 ≤ i < n ("zone a"); F(b,a) = F(a,b); F = Q−|x| if min(a,b) ≤ 0.

**Theorem F1 (upper bound).** Let φ ∈ 𝒫_Q. If F_φ ≥ S at all points with a,b > 0, then g ≤ F_φ and C(Q) ≤ c. (S may be replaced by any upper bound of S.)

**Theorem F2 (lower bound).** Let φ ∈ 𝒫_Q. If for every i = 1,…,n−1 there is β_i ∈ [0,c_{i+1}] with
 g(t_i,β_i) ≥ φ_i²−(β_i−t_i)σ_i, (3)
then g ≥ F_φ in zone a, and C(Q) ≥ c.

So a finite number of values of g (n−1 explicit strategies) gives a lower bound of the exact form (2), and one inequality for the jumps gives an upper bound of the same form. In the limit of many nodes: σ' = −φ'², free boundary b = a+φ/|φ'|; see Section 5.

## 2. Facts

(P) (Paper, Proposition "rec".) g is the least function that is biconcave, equals Q−|x| for min(a,b) ≤ 0, is ≥ 0 at (b,b) for b ≥ 2, and satisfies g(z) ≥ ½g(z₊)+½X_p[g](z₋), p = g(z₊)/Q, for all z, z_± as above with g(z₊) ≥ 0. Here X_p[g] is the least biconcave function that equals Q−|x| for min(a,b) ≤ 0, is ≥ g, and is ≥ p(Q−1) at (b,b), b ≥ 2; X_p[g] = X_p. By this definition X_p[f] does not decrease in p and in f.

**Lemma 1.** If f is biconcave, f = Q−|x| for min(a,b) ≤ 0, f(b,b) ≥ 0 for b ≥ 2 and f ≥ S where a,b > 0, then g ≤ f.
*Proof.* Let h = min(f,g). It is biconcave with the right boundary values. Let h(z₊) ≥ 0, p' = h(z₊)/Q. If p' = 0, the inequality in (P) for h is concavity, since X₀[h] = h. If p' > 0, then p = g(z₊)/Q ≥ p' and ½h(z₊)+½X_{p'}[h](z₋) ≤ ½g(z₊)+½X_p(z₋) ≤ S(z) ≤ h(z), because S ≤ g and S ≤ f. (If a ≤ 0 or b ≤ 0 at z, then h = g there.) By (P) g ≤ h ≤ f. ∎

**Lemma 2.** (a) g(a,b) ≤ 0 for 0 ≤ a ≤ b, b ≥ C. (b) g(a,b) ≤ −½(1−C/b)(b−a) for 0 ≤ a ≤ b, b ≥ C.
*Proof.* (a) By continuity let b > C, a < b, and suppose g(a,b) > 0. Take a' ∈ (max(a,C),b) so close to b that g(a,a') > 0. Then g(a',a) > 0 by symmetry, and g(a',b) > 0 by concavity in the first variable between a and b, as g(b,b) ≥ 0. Since a < a' < b, concavity on the line {first variable = a'} gives g(a',a') > 0; but a' > C. (b) For 0 < K ≤ 1 we have g(Kz) ≥ g(z)+(1−K)|x|: multiply φ and ψ of the data by K; the set {ψ ≥ 0} does not change and the cost E|φ|ω ≥ |x| gets the factor K. Take K = C/b and use (a) at Kz = (Ka,C). ∎

## 3. F_φ is biconcave; proof of Theorem F1

**Lemma 3.** F_φ is continuous and biconcave on ℝ², F(b,b) = φ(b)² for b ≤ c and F(b,b) = 0 for b ≥ c.
*Proof.* Put λ_i = σ_i−q_iφ_i. On [t_{i−1},t_i] we have σ(a)−q_iφ(a) = λ_i, and λ_i ≥ 0 because σ_i = Σ_{j>i}q_j(φ_{j−1}−φ_j) ≥ q_iφ_i. So in zone b with a ∈ [t_{i−1},t_i]
 F = P_i := q_i²(c_i−a)(c_i−b)−λ_i(b−a), (4)
which is affine in a and in b. In zone a F is affine in a, and λ(b) ≥ 0, since φ_i²/(b−t_i) ≤ q_{i+1}φ_i ≤ σ_i.
*Continuity.* On a = t_i all formulas give φ_i²−(b−t_i)σ_i. On b = c_{i+1} the formulas of zone a for i and for i+1 and (4) for i+1 give −λ_{i+1}(b−a), because φ_i = q_{i+1}(c_{i+1}−t_i), φ_{i+1} = q_{i+1}(c_{i+1}−t_{i+1}) and σ_i−q_{i+1}φ_i = λ_{i+1}.
*In a, for fixed b > 0, 0 ≤ a ≤ b.* The slope of P_i in a at a = t_i is σ_i−2q_iφ_i+q_i²(b−t_i), that of P_{i+1} is the same with q_{i+1}. At a = t_i the slope changes, for b ≤ c_{i+1}, by (q_{i+1}−q_i)[(b−t_i)(q_i+q_{i+1})−2φ_i] ≤ 0, since (b−t_i)q_i ≤ (b−t_i)q_{i+1} ≤ φ_i; for c_{i+1} ≤ b ≤ c_i it changes from the slope of P_i to λ(b), by −(φ_i−(b−t_i)q_i)²/(b−t_i) ≤ 0.
*In b, for fixed a ≥ 0, b ≥ a.* In zone b the slope is −σ(a). In zone a F = −σ_i(b−a)+φ_i²(1−(a−t_i)/(b−t_i)) has the slope −σ_i+φ_i²(a−t_i)/(b−t_i)², which does not increase in b, as a ≥ t_i. At b = c_{i+1} this slope is −σ_i+q_{i+1}²(a−t_i); for a ∈ [t_i,t_{i+1}] it is −σ(a), and for a ≥ t_{i+1} it equals the slope −σ_{i+1}+q_{i+1}²(a−t_{i+1}) from below. So there is no jump.
*At the diagonal,* on a line b = const, the slope in a changes from ∂_aF(b−,b) to ∂_bF(b,b+): for b < c from σ(b)−2qφ(b), q one of the slopes q_i at b, to −σ(b), and σ(b) ≥ qφ(b); for b ≥ c from λ(b) ≥ 0 to −λ(b) (λ(c) = λ_n = 0).
*At a = 0.* F(0,b) = Q−b/2 for all b ≥ 0 in both zones, by (1). The slope in a is ½ for a < 0; for a = 0+ it is ½−2q₁√Q+q₁²b ≤ ½−q₁√Q if b ≤ c₁ and λ(b) = ½−Q/b otherwise. For b ≤ 0 F = Q−|x|. By symmetry everything holds with a and b exchanged. ∎

*Proof of Theorem F1.* Lemmas 1 and 3 give g ≤ F_φ; so g(c,c) ≤ 0, and C(Q) ≤ c. ∎

## 4. Proof of Theorem F2

*Claim:* g ≥ F in {c_{i+1} ≤ b ≤ c_i, t_i ≤ a ≤ b}, i = 0,…,n−1. For i = 0 this is concavity in a between (0,b), where g = Q−b/2 = F, and (b,b), where g ≥ 0 = F; F is affine there. Let the claim hold for i−1, 1 ≤ i ≤ n−1. The point (t_i,c_i) belongs to the region with index i−1 (t_i ≥ t_{i−1}, and t_i < c_i because φ_i > 0), so g(t_i,c_i) ≥ F(t_i,c_i) = φ_i²−(c_i−t_i)σ_i. With (3) and concavity in b, g(t_i,b) ≥ φ_i²−(b−t_i)σ_i = F(t_i,b) for β_i ≤ b ≤ c_i, in particular for c_{i+1} ≤ b ≤ c_i. For such b concavity in a between (t_i,b) and (b,b) gives g ≥ F for t_i ≤ a ≤ b. This proves the claim.
For i = n−1 and b = c: g(a,c) ≥ −λ(c)(c−a) = 0 for t_{n−1} ≤ a ≤ c. If C(Q) < c, this contradicts Lemma 2(b). ∎

## 5. What the exact solution looks like (numerical, with a formal derivation)

*Certified lower bounds.* `code_F/lowcert.cpp` computes lower bounds of g on a lattice by admissible operations, each rounded down by 2·10⁻¹³ (more than its rounding error). Theorem F2 is then checked in exact rational arithmetic by `code_F/check_F2.py` on the files `code_F/certificates/*.json`:

| Q | 1.05 | 1.1 | 1.2 | 1.5 | 2 | 3 | 4 |
|---|---|---|---|---|---|---|---|
| C(Q) ≥ | 2.107784 | 2.222095 | 2.460523 | 3.218190 | 4.571677 | 7.503413 | 10.650504 |
| anchors | 144 | 149 | 155 | 136 | 104 | 91 | 86 |

*The two theorems meet (NUMERICAL).* For the φ found in this way F_φ ≥ g holds on the whole region a < b, not only in zone a, up to the tolerance of the computation: max(g−F_φ) = 1·10⁻⁶, 3·10⁻⁶, 4·10⁻⁵, 7·10⁻⁵ for Q = 1.2, 1.5, 2, 3, and |g−F_φ| ≤ 10⁻⁵ in zone a (`meet2.py`; g on the lattice). As g ≥ S, this is the hypothesis of Theorem F1. So numerically there is a concave φ = φ_Q with g ≤ F_φ everywhere, equality in zone a, and **C(Q) = 2Q+2C(Q)²Var(φ_Q')**. The nodes with a change of slope fill [0,C]; so φ_Q is not piecewise linear.

*Continuous form.* With q = −φ', σ(a) = ∫_a^C q²: φ(0)² = Q, σ(0) = ½, φ(C) = σ(C) = 0, σ' = −φ'²; free boundary B(a) = a+φ/q; g(a,b) = φ(a)²−(b−a)σ(a) just below it and g(a,b) = −λ(b)(b−a), λ(B(a)) = σ−φq, above it; φ is determined by the jumps through φ(a)² = sup_b[S(a,b)+(b−a)σ(a)]. For Q = 1 (and to leading order for Q → 1) φ is linear, g = (2Q−a)(2Q−b)/(4Q), C = 2Q. *Formal derivation:* let g be C¹, affine in a above a decreasing curve b = B(a) and affine in b below it. The second derivatives jump across the curve by a multiple k·n⊗n of its normal n, n_an_b > 0; g_aa jumps from ≤ 0 to 0, so k ≥ 0, g_bb jumps from 0 to ≤ 0, so k ≤ 0. Hence g_aa = g_bb = 0 on the curve; writing this out gives σ' = −φ'².

*Above the first jump the picture closes, below it does not (NUMERICAL).* The first jump from the line a = const starts at the top B₂(a) of the jump zone; its light child lies on a segment from (α,b₋,Q), α < a, to (b₋,b₋,1), and (α,b₋) is in zone b or α = 0. But the heavy child (a,b₊) jumps again (3 to 4 more times before the diagonal is crossed, for 1.05 ≤ Q ≤ 8), and the light children of these jumps land inside the jump zone at new points. So I found no closed equation for φ alone, and I do not expect one like the equation for r.

## 6. What is not proved

1. That a φ with equality in both theorems exists for every Q (numerically yes for the Q above). What is missing: jumps are never optimal in zone a, and enough regularity of g at the free boundary.
2. An equation for φ that does not contain the function S below the free boundary.
3. A certified upper bound from Theorem F1. It needs an upper bound of S with an error that is small also near (C,C); constructor E works on tables of this kind.
