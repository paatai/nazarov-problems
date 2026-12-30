Curated by Paata Ivanisvili

# Blind reconstruction N142 (A8)

Started 29 December 2026, 23:18 PT. Level 1: only the statements file `blind_statements_A.md` (md5 30c065a3beb9d4ddb6f28ca42103f481) was used, no sheets, no papers on the problem.

| Statement | Verdict |
|---|---|
| Theorem 1 | PROVED, with the same C (Section 2) |
| Corollary 2.3 | PROVED (Section 3) |
| Theorem 2 | PROVED, even for every δ ∈ (0,1) (Section 4) |
| Corollary 3.1 | PROVED (Section 5) |
| Corollary 3.2 | PROVED (Section 6) |
| Proposition 3 | PROVED; convexity and symmetry of K are not needed (Section 7) |
| Proposition 4 | PROVED with the stated constants, also the remark in brackets (Section 8) |

## 1. A lemma on convex sets

For a sign sequence s and C > 0 let
 U_{s,C} = {u ∈ ℓ² : there is f ∈ X with ‖f‖ ≤ C and u_j ≤ s_jx_j(f) for all j}.
By Bessel's inequality (s_jx_j(f))_j ∈ ℓ², ‖Σ_{j∈A}c_jx_j‖_{X*} ≤ |c1_A| for all A ⊂ ℕ, and Σ_jc_js_jx_j converges in X* for c ∈ ℓ².

**Lemma 1.** Let b_0 ∈ ℓ², r > 0 and suppose that
 (1.1) ⟨c,b_0⟩ + r|c| ≤ C‖Σ_jc_js_jx_j‖_{X*} for all c ∈ c_00^+.
Then every b ∈ ℓ² with |b−b_0| < r belongs to U_{s,C}.

*Proof.* Write U = U_{s,C}. It is convex.
*Step 1: the closed ball B(b_0,r) is contained in the closure of U.* By truncation, (1.1) holds for all c ∈ ℓ²_+. Suppose that b_0+h, |h| ≤ r, is not in the closure of U. By the Hahn–Banach theorem there is c ∈ ℓ² with ⟨c,b_0+h⟩ > sup_{u∈U}⟨c,u⟩. If u ∈ U, then u−te_j ∈ U for t ≥ 0; since the supremum is finite, c_j ≥ 0 for all j. As (s_jx_j(f))_j ∈ U for ‖f‖ ≤ C, the supremum is at least C‖Σc_js_jx_j‖ ≥ ⟨c,b_0⟩ + r|c| ≥ ⟨c,b_0+h⟩, a contradiction.
*Step 2.* Let |b−b_0| < r and choose σ > 0 with B(b,σ) ⊂ B(b_0,r). Put z_1 = b. If z_k ∈ B(b,σ) is given, choose by Step 1 a point u_k ∈ U with |z_k−u_k| < 2^{−k−1}σ and put z_{k+1} = 2z_k−u_k = z_k+(z_k−u_k). Then |z_{k+1}−b| ≤ Σ_{l≤k}2^{−l−1}σ < σ, so the construction does not stop. From z_k = ½u_k+½z_{k+1} we get b = Σ_{k≤n}2^{−k}u_k + 2^{−n}z_{n+1}, hence b = Σ_{k≥1}2^{−k}u_k in ℓ². Let f_k ∈ X, ‖f_k‖ ≤ C, belong to u_k. The series f = Σ2^{−k}f_k converges absolutely in the Banach space X, ‖f‖ ≤ C, and s_jx_j(f) = Σ_k2^{−k}s_jx_j(f_k) ≥ Σ_k2^{−k}(u_k)_j = b_j for all j. So b ∈ U. ∎

## 2. Theorem 1: PROVED

Let a ∈ ℓ²_+, |a| < 1. For s ∈ 𝒮 let N_s be the set of all b ∈ ℓ²_+ with |b| ≤ 1 such that for every n some F ∈ X, ‖F‖ ≤ C, satisfies s_jx_j(F) ≥ b_j for j ≤ n. Let E = {b ∈ ℓ² : b_j ≥ a_j for all j, |b| ≤ 1}. This is a non-empty complete metric space, and by hypothesis E = ∪_{s∈𝒮}(N_s∩E). As 𝒮 is countable, Baire's theorem gives s ∈ 𝒮, b_1 ∈ E and r_1 > 0 such that {b ∈ E : |b−b_1| < r_1} is contained in the closure of N_s. Let b_0 = a+t(b_1−a) with t < 1 so close to 1 that |b_0−b_1| < r_1/2. Then b_0 ≥ a and |b_0| ≤ (1−t)|a|+t|b_1| < 1. Let 0 < r < min(r_1/2, 1−|b_0|). If h ∈ ℓ²_+ and |h| ≤ r, then b_0+h ∈ E and |b_0+h−b_1| < r_1, so b_0+h is in the closure of N_s.
If b ∈ N_s and c ∈ c_00^+ is supported in [1,n], choose F for this n; then ⟨c,b⟩ ≤ Σc_js_jx_j(F) ≤ C‖Σc_js_jx_j‖. This inequality extends to the closure of N_s. For b = b_0+rc/|c| it is (1.1). By Lemma 1, b_0 ∈ U_{s,C}: there is F ∈ X with ‖F‖ ≤ C and s_jx_j(F) ≥ (b_0)_j ≥ a_j for all j. ∎

## 3. Corollary 2.3: PROVED

Let C = 1/c. By hypothesis |b| ≤ C‖Σb_js_jx_j‖ for b ∈ c_00^+. This is (1.1) with b_0 = 0, r = 1. By Lemma 1 every a with |a| < 1 is in U_{s,1/c}. ∎

## 4. Theorem 2: PROVED (for every δ ∈ (0,1))

We may assume M ≥ 0. Put ε = δ/4, θ = δ/(4(M+1)), λ_k = θ(1−θ)^{k−1} (k ≥ 1). Then Σλ_k = 1 and Σ_{l>k}λ_l = (1−θ)^k. Let ε_k = (δ/2)(1−θ)^{k−1}. We choose indices i_1, i_2, … and integers 0 = J_0 < J_1 < … one after the other. If J_{k−1} is chosen, choose i_k by (1) with
 (4.1) t_{i_k,j} ≥ 1−ε for all j ≤ J_{k−1};
then choose J_k > J_{k−1} by (2) and by a_j/|v_j| → 0 with
 (4.2) t_{i_l,j} ≥ −ε_{k+1} for all l ≤ k, and a_j/|v_j| ≤ (1−θ)^k, for all j > J_k.
The series F = Σ_kλ_kF_{i_k} converges absolutely in X and ‖F‖ ≤ B. Since x_j is continuous, x_j(F)/v_j = Σ_lλ_lt_{i_l,j}. Let J_{k−1} < j ≤ J_k, k ≥ 1. For l > k we have j ≤ J_{l−1}, so t_{i_l,j} ≥ 1−ε by (4.1); for l = k we use (3); for l < k, (4.2) with k−1 in place of k gives t_{i_l,j} ≥ −ε_k. Hence
 x_j(F)/v_j ≥ (1−θ)^k(1−ε) − Mθ(1−θ)^{k−1} − ε_k ≥ (1−θ)^{k−1}(1−θ−ε−Mθ−δ/2) ≥ (1−δ)(1−θ)^{k−1},
because θ(1+M) + ε = δ/2. If k = 1, this is ≥ (1−δ)a_j/|v_j|, since a_j ≤ |v_j|. If k ≥ 2, then a_j/|v_j| ≤ (1−θ)^{k−1} by (4.2), and the same bound follows. In all cases |x_j(F)| ≥ (1−δ)a_j. ∎

## 5. Corollary 3.1: PROVED

Let a_j ≥ 0, Σa_j² ≤ 1, C′ > B_0C, and let ε, δ > 0 be so small that B_0C(1+ε)^{1/2}/(1−δ) ≤ C′.
*Weights.* Choose N_1 < N_2 < … with Σ_{j>N_k}a_j² ≤ ε2^{−k−1}. Let w_j² = 1 for j ≤ N_1 and w_j² = 1+k for N_k < j ≤ N_{k+1}. Then Σ(w_j²−1)a_j² = Σ_{k≥1}Σ_{j>N_k}a_j² ≤ ε/2. Let a′_j = w_ja_j if a_j > 0 and a′_j = (ε2^{−j−1})^{1/2} if a_j = 0. So a′_j > 0, a′_j ≥ a_j, Σa′_j² ≤ 1+ε, a_j/a′_j → 0.
*The numbers v_j.* X is finitely C-large; so for every N there is G_N ∈ X, ‖G_N‖ ≤ C, with |x_j(G_N)| ≥ a′_j(1+ε)^{−1/2} for j ≤ N. As |x_j(G_N)| ≤ C, we may pass to a subsequence such that v_j = lim_Nx_j(G_N) exists for every j. Then |v_j| ≥ a′_j(1+ε)^{−1/2} > 0.
*The elements F_n.* T_n is weakly compact; so by the Eberlein–Šmulian theorem a subsequence of (T_nG_N)_N converges weakly to some F_n ∈ X. We have ‖F_n‖ ≤ B_0C and x_j(F_n) = lim_N(T_n^*x_j)(G_N) = t_{nj}v_j for all j.
So Theorem 2 can be used with B = B_0C and ã_j = a_j(1+ε)^{−1/2}: |v_j| ≥ ã_j, ã_j/|v_j| ≤ a_j/a′_j → 0, and (1)–(3) are the assumptions on t_{nj}. It gives F with ‖F‖ ≤ B_0C and |x_j(F)| ≥ (1−δ)(1+ε)^{−1/2}a_j. The element (1+ε)^{1/2}(1−δ)^{−1}F has the norm at most C′ and the required property. ∎

## 6. Corollary 3.2: PROVED

Let T_n = P_{1/n}|_X. For f ∈ X, |(f,ψ_j)| ≤ ‖f‖_2 ≤ ‖f‖_X, and Bessel's inequality in L²(μ) gives Σ|x_j(f)|² ≤ ‖f‖_X². Further ‖T_n‖ ≤ B_0, T_n is weakly compact on X, and x_j(T_nf) = (P_{1/n}f,ψ_j) = (f,P_{1/n}ψ_j) = e^{−λ_j/n}x_j(f). So t_{nj} = e^{−λ_j/n} ∈ (0,1]; t_{nj} → 1 as n → ∞, and t_{nj} → 0 as j → ∞, because λ_j → ∞. Corollary 3.1 with M = 0 applies. ∎

## 7. Proposition 3: PROVED

Let g_j(β) = |w_j(β)|/a_j; these are continuous functions on Δ. The sets A_j = {β ∈ Δ : g_j(β) ≥ 1} are closed. Let β belong to the face of Δ spanned by e_j, j ∈ A (A ≠ ∅). Then Σ_{j∈A}β_jg_j(β) ≥ 1 and Σ_{j∈A}β_j = 1, so g_j(β) ≥ 1 for some j ∈ A. Hence every face conv{e_j : j ∈ A} is contained in ∪_{j∈A}A_j. By the theorem of Knaster, Kuratowski and Mazurkiewicz there is β ∈ ∩_{j≤m}A_j. Then w_0 = w(β) ∈ ΛK satisfies |w_{0,j}| ≥ a_j for all j. (Convexity and symmetry of K are not used.) ∎

## 8. Proposition 4 (level game): PROVED as stated

**Idea.** The adversary keeps nested reserve sets Y_0 ⊃ Y_1 ⊃ … on which the levels are at most L_j = 4Λ(1−η/4)^j. An expensive move of the solver lets him refill one of these sets from the previous one and set a new small set to 0. A cheap move cannot destroy the sets, because the total cost is bounded. A reserve set of measure q is safe for moves of cost up to about q/Λ. So the logarithm of the measure doubles from one set to the next.

**8.1. Notation.** |A| = #A/m for A ⊂ {1,…,m}; ρ = 1−η/4 ∈ [7/8,1); L_j = 4Λρ^j; A_j = ηL_j/4, so L_{j+1} = L_j−A_j and A_j ≤ L_j/8; I = min{j : L_j < 1}. As 4Λρ ≥ 3.5, I ≥ 2; L_j ≥ 1 for j ≤ I−1, and L_I ≥ ρ ≥ 7/8. A point j is *dead* if x_j < 1. We use all the time: if a move has cost c, then the set of the points that it sets to a value > ℓ has measure < c²/ℓ² (≥ ℓ: at most c²/ℓ²). The moves have costs c_1, c_2, … with Σc_t ≤ Λ, so Σc_t² ≤ Λ², and the moves with c_t ≤ b have Σc_t² ≤ bΛ.

**8.2. Configuration.** Between two moves the adversary has an integer s ∈ {0,…,I−1}, sets Y_0 ⊃ Y_1 ⊃ … ⊃ Y_{s+1} with x ≤ L_j on Y_j, and numbers q_1,…,q_{s+1} > 0. Y_{s+1} is called the *last* set. The thresholds are b_0 = ∞ and
 b_j = q_jL_j²/(10Λ) for 1 ≤ j ≤ s, and for j = s+1 = I; b_{s+1} = q_{s+1}/(10Λ) if s+1 < I.
*Start:* x = 0, s = 0, Y_0 = all points, Y_1 a set of ⌊m/2⌋ points, q_1 = |Y_1|.

**8.3. Answer to a move (S,y) of cost c.** Let Y_j′ be the set of the points of Y_j whose level after the resetting x_j := y_j is still ≤ L_j. Let i be the largest index in {0,…,s+1} with c ≤ b_i.

(R1) *i = s+1.* He names δ = 0. New configuration: Y_j := Y_j′; s and the q_j do not change.

(R2) *i ≤ s,* so b_{i+1} < c ≤ b_i. Let
 n = ⌊3c²m/(2L_i²)⌋, k = ⌊2η²c²m/(5L_i²)⌋ if i+1 < I, k = 0 if i+1 = I.
He chooses disjoint sets P⁺, P⁻ ⊂ Y_i′∖Y_{i+1}′ with n points each and K^± ⊂ P^± with k points each (k ≤ n, because 2η²/5 ≤ 1/10), and names δ_j = ±A_i on P^±∖K^±, δ_j = ±x_j on K^±, δ_j = 0 elsewhere. This is allowed:
 ‖δ‖² ≤ (2n/m)A_i² + (2k/m)L_i² ≤ c²(3η²/16 + 4η²/5) < η²c².
The solver chooses ε. Let P, K be those of the sets P^±, K^± on which εδ ≤ 0, and P̄, K̄ the other ones. On K the new level is 0; on P∖K it is |x_j−A_i| ≤ max(A_i, L_i−A_i) = L_{i+1}. New configuration:
- Y_j := the points of Y_j′ whose new level is ≤ L_j (j ≤ i); Y_{i+1} := Y_{i+1}′ ∪ P; the old sets Y_{i+2}, Y_{i+3}, … are discarded;
- if i+1 < I: Y_{i+2} := K, q_{i+2} := |K|, s := i+1; if i+1 = I: s := I−1 = i, and Y_I is the last set;
- q_j does not change for j ≤ i; q_{i+1} := max(q*, n/m), where q* = (9/10)q_{i+1} if Y_{i+1} was the last set and i+1 < I, and q* = q_{i+1} otherwise.

The sets are nested again: Y_{i+1}′ is not touched by δ, and on P the level is ≤ L_{i+1} < L_i.

We shall show, as long as the total cost is ≤ Λ: (A) there are always enough points for the choice of P^±; (B) k ≥ 1 in (R2) if i+1 < I; (C) after every move there is a dead point. So the solver does not win.

**8.4. The sizes of the sets.** *Claim 1.* At all times q_1 ≤ 1/2, q_{j+1} ≤ q_j; so b_0 > b_1 > … > b_{s+1}. *Claim 2.* If Y_j (j ≥ 1) is not the last set, or j = I, then |Y_j| ≥ (3/4)q_j. If Y_{s+1} is the last set and s+1 < I, then |Y_{s+1}| ≥ (9/10)q_{s+1}. *Claim 3.* |Y_0| ≥ 1−5/32. *Claim 4.* In (R2) the set Y_i′∖Y_{i+1}′ has at least 2n points.

*Losses in one move.* Consider a move of cost c with index i and a set Y_j that is not discarded.
(a) j ≤ i, that is, c ≤ b_j (j ≥ 1) or j = 0. The resetting removes a set of measure ≤ c²/L_j². In (R2) also points of P̄ can be lost. If j = i, these are at most n points, of measure ≤ 3c²/(2L_j²). If j < i, then the new level on P̄∖K̄ is ≤ (1+η/4)L_i ≤ (1+η/4)(1−η/4)L_j < L_j, so no point is lost there; on K̄ it is ≤ 2L_i, so points are lost only if L_j < 2L_i, and then their measure is ≤ 2η²c²/(5L_i²) ≤ 8η²c²/(5L_j²) ≤ 2c²/(5L_j²). So the loss of Y_j is at most (5/2)c²/L_j², and at most c²/L_j² in (R1).
(b) j = i+1 in (R2). At most ⌊c²m/L_{i+1}²⌋ points are lost, and the n points of P are gained. Since 3ρ²/2 ≥ 147/128 > 1, n ≥ ⌊c²m/L_{i+1}²⌋. So |Y_{i+1}| does not decrease, and afterwards |Y_{i+1}| ≥ n/m.

*Proof of Claim 2.* Call *era* of Y_j a maximal time interval in which Y_j is not discarded, q_j does not change, and Y_j does not change from last to not last. At the beginning of an era |Y_j| ≥ q_j: this is clear at the start and at the creation Y_{i+2} = K. If q_{i+1} changes in (R2) or Y_{i+1} stops being the last set, then by (b) |Y_{i+1}| ≥ n/m, and |Y_{i+1}| is at least its old value, which is ≥ (9/10)q_{i+1} if Y_{i+1} was the last set and i+1 < I. If it was not, a change means that q_{i+1} = n/m now. During the era Y_j loses points only in moves with c ≤ b_j, by (a) and (b). For these moves Σc² ≤ b_jΛ. So if Y_j is not last or j = I, the total loss is ≤ (5/2)b_jΛ/L_j² = q_j/4. If Y_j is the last set and j < I, all moves with c ≤ b_j are of type (R1), and the loss is ≤ b_jΛ/L_j² ≤ q_j/10. ∎
*Claim 3:* the total loss of Y_0 is ≤ (5/2)Σc²/L_0² ≤ (5/2)Λ²/(16Λ²) = 5/32. ∎
*Proof of Claim 1.* Since L_i ≤ 4Λ, in (R2) with i ≥ 1
 (8.1) n/m ≤ 3b_i²/(2L_i²) = 3q_i²L_i²/(200Λ²) ≤ (6/25)q_i² ≤ (3/25)q_i if q_i ≤ 1/2;
for i = 0, n/m ≤ 3Λ²/(32Λ²) = 3/32 < (9/10)q_1. So q_{i+1} = max(q*,n/m) ≤ q_i for i ≥ 1, and q_1 never grows. For the new set K let Q = c²m/L_i². If k ≥ 1, then Q ≥ 5/(2η²) ≥ 10, k ≤ Q/10 and n ≥ 3Q/2−1 ≥ 7Q/5, so
 (8.2) k ≤ n/14, hence q_{i+2} ≤ (n/m)/14 ≤ q_{i+1}/14. ∎
*Proof of Claim 4.* *Case i = 0.* Let σ be the sum of c² over all moves up to the present one. By the proof of Claim 3, |Y_0′| ≥ 27/32. Y_1 is never discarded; it gains points only in earlier moves with index 0, at most 3c²/(2L_0²) each. So |Y_1′| + 2n/m ≤ 1/2 + 3σ/L_0² ≤ 1/2 + 3/16 = 22/32. *Case i ≥ 1.* Y_i is not the last set, so |Y_i′| ≥ (3/4)q_i (the present resetting is included in the proof of Claim 2). Y_{i+1} was created in a move of index i−1, and by (8.2) its measure was then ≤ q_i/14. Since then there was no move of index i−1 (it would have created Y_{i+1} again); so the era of Y_i is the same, and all moves had c ≤ b_i. In this time Y_{i+1} gained points only in moves of index i, together at most (3/2)Σc²/L_i² ≤ (3/2)b_iΛ/L_i² = (3/20)q_i. With (8.1), |Y_{i+1}′| + 2n/m ≤ (1/14+3/20+6/25)q_i < (1/2)q_i. ∎

**8.5. Lower bounds; choice of m.** Let β = 10^{−4}η²/Λ⁴, τ_1 = 49/100, τ_j = βτ_{j−1}² (2 ≤ j ≤ I). *Claim 5.* If 2mτ_I ≥ 1 and m ≥ 50, then k ≥ 1 in every (R2) with i+1 < I, and q_j ≥ τ_j as long as Y_j is a last set, q_j ≥ (9/10)τ_j always. *Proof.* For j = 1, q_1 = ⌊m/2⌋/m ≥ 49/100 at the start. The number q_j can become smaller only once after the creation of Y_j, by the factor 9/10, when Y_j stops being the last set. Consider an (R2) with i+1 < I. As L_{i+1} ≥ 1, c > b_{i+1} ≥ (9/10)τ_{i+1}/(10Λ), hence
 2η²c²m/(5L_i²) ≥ (2η²/5)(81τ_{i+1}²/(10⁴Λ²))m/(16Λ²) = 2.025·10^{−4}η²Λ^{−4}τ_{i+1}²m ≥ 2mτ_{i+2} ≥ 1.
So k ≥ 1, and since k is the integer part of the left side and ⌊z⌋ ≥ z/2 for z ≥ 1, q_{i+2} = k/m ≥ τ_{i+2}. ∎

**8.6. There is always a dead point.** *After (R2) with i+1 < I:* K ≠ ∅, and x = 0 on K. *If Y_I is the last set after the move:* |Y_I| ≥ (3/4)q_I > 0, and x ≤ L_I < 1 on Y_I. *After (R1), when the last set Y_{s+1} has s+1 < I* (this includes the time after the start): at its creation x = 0 on Y_{s+1}, and |Y_{s+1}| = q_{s+1}. Since then all moves were of type (R1), because every (R2) creates another last set. So δ = 0 and c ≤ b_{s+1} in these moves. A point of the original set can have x_j ≥ 1 now only if one of these moves set it to a value ≥ 1. These points have measure ≤ Σc² ≤ b_{s+1}Λ = q_{s+1}/10. So a dead point is left. Hence the solver has not won, as long as the total cost is ≤ Λ. ∎

**8.7. The constants.** From βτ_j = (βτ_{j−1})² we get ln(1/τ_I) ≤ 2^{I−1}ln(1/(βτ_1)) and ln(1/(βτ_1)) ≤ 9.93 + 2ln(1/η) + 4lnΛ. As L_{I−1} ≥ 1, (I−1)ln(1/ρ) ≤ ln 4Λ, and ln(1/ρ) ≥ η/4+η²/32. So 2^{I−1} ≤ (4Λ)^κ with κ = ln2/ln(1/ρ) ≤ 2.7726/(η(1+η/8)). Since 1/(1+u) ≤ 1−u+u²,
 2.8/η − κ ≥ 0.0274/η + 0.3465 − 0.0434η ≥ 0.37 for 0 < η ≤ 1/2, and (4Λ)^{0.37} ≥ 1.67·Λ^{0.37} ≥ 1.67(1+0.37lnΛ).
Therefore 2(4Λ)^{2.8/η}ln(80Λ/η) ≥ (4Λ)^κ·1.67(1+0.37lnΛ)·(8.76+2ln(1/η)+2lnΛ) ≥ (4Λ)^κ(14.6+3.3ln(1/η)+8.7lnΛ) ≥ ln(1/τ_I).
So ln m ≥ 2(4Λ)^{2.8/η}ln(80Λ/η)+1 implies m ≥ 1/τ_I ≥ 1/(2τ_I), and m ≥ 50. This proves the claim. ∎

**8.8. The remark in brackets.** A win costs at least 1: if the total cost is < 1, the adversary names δ = 0, and Σc² < 1 shows that some point was never set to a value ≥ 1. Let Λ = c(η)(ln m)^{η/3}. If Λ ≥ 1, then (4Λ)^{2.8/η} = (4c(η))^{2.8/η}(ln m)^{14/15}, and ln(80Λ/η) grows like ln ln m. So for small c(η) the condition on m holds, and every winning strategy costs more than Λ in the worst case. If Λ < 1, the cost is ≥ 1 > Λ. ∎

## 9. Remarks and checks

*Quoted theorems:* Hahn–Banach, Baire, Eberlein–Šmulian, and the covering theorem of Knaster, Kuratowski and Mazurkiewicz (Fund. Math. 14 (1929), 132–137).

*Where the hypotheses are used.* Theorem 1: Bessel's inequality makes the convex set U a subset of ℓ²; the completeness of X is used in Step 2 of Lemma 1; no weak compactness is needed. The countability of 𝒮 is used only for Baire's theorem. Theorem 2: the condition a_j/|v_j| → 0 is needed for this proof, because x_j(F)/v_j has only the lower bound (1−δ)(1−θ)^(k−1), which tends to 0.

*Points that decide the validity.* Lemma 1, Step 2 (from the closure of U to U, with the same C); in Section 4 the order of the choices i_1, J_1, i_2, J_2, …; in Section 8 the eras in the proof of Claim 2, and the two kinds of thresholds: the last set has the smaller threshold q/(10Λ), because the solver can raise its points to the level 1 at a low price.

*Numerical checks for Proposition 4 (no part of the proof).* The final inequality of 8.7 was computed for 12,000 pairs (η,Λ), 10⁻³ ≤ η ≤ 1/2, 1 ≤ Λ ≤ 10⁶: the right side is larger by a factor of at least 1.58. The strategy of 8.3 was simulated against four types of solvers (repair all dead points; repair all low points; repair random parts; small moves), m = 10⁶, η = 1/2, Λ ∈ {1, 2, 3.5}, 487 moves: ‖δ‖ ≤ ηc, the supply of points, the nesting and the bounds of Claim 2 held in every move, and there was a dead point after every move. For such a small m only indices s ≤ 3 occur.

*Not checked:* whether the statements are new, and what they say about problem N142 itself.

Finished 29 December 2026, 23:38 PT.
