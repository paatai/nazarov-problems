Curated by Paata Ivanisvili

# Hostile audit A of `semi-one-sided-6/constructor_A.md` (N134, sixth pass)

Tuesday 22 December 2026, PT. Started 10:58; first version 11:27; this is the final version.
Audited: `constructor_A.md` (md5 000826e7c8e72aac94b7b3f943bedc51), `blind_statements_A.md` (md5 7928ac87dc7b48cab6676015fb8fb365; the same statements).
Not opened: `blind_hints_A.md`, `blind_reconstruction_A.md`, `code_blind_A/`. "[SOS, …]" is `paper/semi-one-sided/main.tex`, version 4 (md5 8fa5288ac0c72b190b266bdc13015100). Programs and outputs: `code_audit_A/`.

## 1. Verdict

| claim | verdict |
|---|---|
| Lemmas 2.1–2.5 | VALID |
| Theorem 1, Corollaries 2 and 3 | VALID |
| Theorem 4, Corollary 5 | VALID |
| Remarks 3.1, 3.2, 3.4, implication in 3.5 | VALID |
| Remark 3.3 | VALID, except one sentence (F1) |

No fatal error and no gap. The fixes F1–F6 (Section 4) are minor and concern remarks, references and one sentence of the summary. Status PARTIAL is right: N134 and (L\*) stay open.

**New for the question itself?** The proved claims contain no new case of N134 by themselves. But Corollary 5 gives one with little work (Remark 3.6 of the report mentions it without proof): [SOS, Theorem I] with a larger range of lengths, and with boundedly many additional long intervals. Combined with a known step for one scale, Theorem 1 gives more: *the logarithm is not needed if the spectral set consists of a window of length O(b), of a set of measure at most b whose distribution over the scales has bounded entropy, and of any number of sets of diameter at most c/a, c < 1/R(η), at lacunary distances* (Theorem J in Section 8.3, my proof, one reader so far). This contains [SOS, Theorem I and Corollary D.2] up to constants.

## 2. Check of the proofs

**Lemma 2.1.** All four parts verified, with complex δ. (d): the least norm of v with ⟨v,C_0⟩ = 1, ⟨v,C_k⟩ = 0 (k ∈ K) is the reciprocal of dist(C_0, span C_K).

**Lemma 2.2 (attack: the rank-one term for complex δ).** C_{y+1+t} = zC_{y+t} + λ_t with λ_t = conj δ̂(y+1+t), and constants are orthogonal to zH². So ⟨C_{y+1+s},C_{y+1+t}⟩ = ⟨C_{y+s},C_{y+t}⟩ + λ_s·conj λ_t. The added matrix is λλ\*, a positive semidefinite matrix; with the other order of conjugation it would be the transposed one, also positive. det(G+λλ\*) = det G·(1+λ\*G^{−1}λ) ≥ det G. Correct.

**Lemma 2.3 (attack: the block G(y+T) changes too).** D(y+W)/D(y+T) = det S(y), S(y) the Schur complement of the block T in G(y+W). v\*S(y)v = min_u of the form of G(y+W) at (u,v). The form of the whole matrix increases with y, so the minimum increases, no matter how the block T changes. So det S is non-decreasing, and it is positive. This is the claim. Correct. (Only the pattern T ⊂ W is fixed while y moves; in Theorem 1 each step uses its own T_j, but always the same W, so the potential E is the same in all steps.)

**Lemma 2.4.** cost(A∪B)²/cost(A)² = det U/det V: correct (four determinants, D(S∪B) = D(S)·det Gram(P_S C_B)). Q = QP_{A∪{0}} holds because 1−P_{A∪{0}} projects into polynomials of degree ≤ κ, which Q kills; it needs κ ≥ max A only. QC_k = z^{κ+1}C_{k−κ−1}, k > κ. U−V is the Gram matrix of vectors in the range of P_A−P_{A∪{0}}, which has dimension one; so det(V^{−1/2}UV^{−1/2}) = 1+λ is the largest eigenvalue. Both bounds correct. For A = ∅, κ = 0 or any κ < min B is allowed.

**Theorem 1 (attack: r > 1, overlapping index sets, case y_j ≥ x_{j−r}, head [1,L]).** For j = 1 one has κ_0 = L = max[1,L], y_1 = x_1−L−1 ≥ 0. For j ≥ 2, max A = max K_{j−1}, because x_1 > L and the clusters are ordered. The factor of step j is D(x_j+T_j)/D(y_j+T_j) ≤ E(x_j)/E(y_j), by Lemma 2.3 with T_j ⊂ W = [0,w] and y_j ≤ x_j. For j > r, y_j ≥ x_{j−r}, and E is non-decreasing; so E(y_j) ≥ E(x_{j−r}). For j ≤ r, E(y_j) ≥ E(0) = 1. The product is ∏_{j≤q}E(x_j)/∏_{i≤q−r}E(x_i), and every E(x_i), i ≤ q−r, is cancelled exactly once, also when several y_j lie in the same cluster range. The remaining factors are j = q−s+1,…,q. That [x_j,x_j+w] may reach beyond max K_j, or even into K_{j+1}, does not matter: E is only a function of y. Correct.

**Corollary 2.** x_{i−1} ≤ max K_{i−1} ≤ ηx_i gives x_{j−r} ≤ η^r x_j < (1−η)x_j ≤ x_j − max K_{j−1}; the numbers are integers. Correct.

**Corollary 3 (attack: choice of δ, exponents).** δ = ψ, |ψ| = ρ^{−(1−ν)} on F, ρ^ν off F, ψ(0) = 1. For 1 ≤ k ≤ N either k ∈ K' and (ψv)^(k) = 0, or k > L, k ∉ ∪K_j and ĥ(N−k) = 0. ∫|h|²|Ω|² ≤ 2. (2.4): log|ψ(z)| = ((1−ν)−∫_{F^c}P_z)·log(1/ρ), P_z ≤ 3. The powers are ν − s(w+1)(1−ν) and ν − 2(1−ν) − s(w+1)(1−ν). The threshold ν > R(w+1)/(R(w+1)+1) is right. For w = 0 this is [SOS, Proposition 11.4], as claimed. Correct.

**Lemma 2.5.** The matrix of p ↦ P_+(δ̄p) on 𝒫_{σ−1} is T_σ(δ)\*, T_σ(δ)^{−1} = T_σ(1/δ) = Δ^{−1}T_σ(g)Δ, ‖Δ^{−1}‖‖Δ‖ = 2^{σ−1}, ‖g‖_∞ = b by the maximum principle in {|z| ≤ ½}. The step from C_{y+t} to C_t is (2.1), used y times. Correct.

**Theorem 4 (attack: arbitrary width, zero-free disc).** Long clusters: second bound of Lemma 2.4 and Lemma 2.5, factor (2^{s_j−1}ab)². Short clusters: κ is the maximum of the preceding cluster, long or short, and this is what the hypothesis uses. The telescoping runs over j_1 < … < j_m only. In the lacunary case j_{i−r} ≤ j_i−r and the x_j increase. a ≤ e^M, b ≤ e^{2M} for δ_μ: P[μ] ≤ 3M on |z| = ½. Correct. **Corollary 5:** ab ≤ ρ^{−3(1−ν)}. Correct.

**Remarks.** 3.1: correct (complex circular variables, nats). 3.2, 3.4: correct. 3.3(ii): G([y,y+w]) tends to the Toeplitz matrix of |δ|², correct. 3.5: y_j ≥ max K_{j−r} follows from max K_{j−r} ≤ η^r x_j; the implication is correct, but its hypothesis fails (F4). 4(c): the formula for D(S) as a hole probability is correct.

## 3. Computations

1. `check_exact.py` (rational arithmetic, complex coefficients, δ an arbitrary polynomial, no measure behind it): 3000 cases of Theorem 1 with r = 1, 2, 3, w ≤ 3, L ≤ 3, q ≤ 5, condition (1.1) sharp in 2121 steps; 3000 cases each of Lemmas 2.2 and 2.3; 8416 steps of Lemma 2.4. All inequalities hold exactly. (The programs of the report test only r = 1.)
2. `check_psi.py` (60 digits, δ = ψ for unions of arcs): least norm from the linear system = determinant formula; both bounds of Lemma 2.4; both bounds of Lemma 2.5; (2.4); Theorem 1; Theorem 4 and Corollary 5 with up to three long clusters and r ≤ 2. No violation in 120 cases.
3. The programs of the report were read; they test what they say.
4. `remark_3_3.py`, `flatness_fails.py`, `product_fails.py`, `check_scale_step.py`, `check_combined.py`: see F1, F4 and Section 8.

## 4. Fixes

- **F1 (Remark 3.3(i)).** "The loss comes from the second inequality in (2.2)" is not exact. Both inequalities in (2.2) lose. Example (point mass 20, earlier cluster at j = 2, new one at j = 5): the first one loses e^{4.5}, the second one e^{8.4} in the square, for each residue class that costs nothing. Write: "The loss comes from (2.2), where the earlier C_a are ignored in the first inequality and replaced by all polynomials of degree at most κ in the second one."
- **F2 (Section 1, "Relation to earlier results").** "[SOS, Theorem C] allows any structure inside each scale, but only boundedly many scales": Theorem C is about one scale; the reference is [SOS, Theorem D and Corollary D.2].
- **F3 (Remark 3.6).** The range c < 1/(4R(η)) can be improved to c < 1/R(η): in the reduction |F| ≥ 1−ωa_k, and an interval of length c/a_k gives positions in an interval of width at most c/(a_kω), with the same ω. So w(1−ν) ≤ c. See Section 8.3.
- **F4 (Remark 3.5).** The last question there has a negative answer for the functions ψ of Corollary 3: for w = 2 the best β in (3.1) is at most Ce^{−3M/4}, M = (1−ν)log(1/ρ), for suitable F (Section 8.5(b)). So no bound β ≥ (1+M/w)^{−C(w+1)} holds.
- **F5 (Section 1, "Relation to earlier results").** "This answers the question at the end of [SOS, Remark 12.1(b)] for blocks of bounded length" is correct. For blocks of arbitrary length the answer is negative (Section 8.5(a)). So "a bound in which the coefficient of the mass does not depend on w" cannot come from Lemma 2.4 alone.
- **F6 (summary).** "No new case of the question itself except better constants in [SOS, Theorem I]" does not agree with Remark 3.6, which also adds boundedly many intervals of length O(Λ_k). That is a new case; the proof is in Section 8.3.

Wording only: in Lemmas 2.2 and 2.3 say "finite sets of nonnegative integers".

## 5. Known and new

*Known:* the determinant formula (Pourahmadi, Bondon); Hadamard, Schur complements, triangular Toeplitz matrices; the case w = 0 ([SOS]). *New as far as I can tell:* Theorem 1 for w ≥ 1, the use of the shift monotonicity as a potential, Theorem 4. The proofs are short and elementary; I rate the novelty as moderate. Searches (prediction with missing observations in blocks or at lacunary times; Gram determinants of partial sums; sparse lower coefficients and sets of positive measure; one-sided uniqueness without the logarithm) found no overlap. Closest: Bondon 2002 and 2005 (formula and simple bounds for the prediction error in terms of autoregressive coefficients), Abakumov 1995, Theorem 2.1 (finite unions of Hadamard sets, cyclicity; qualitative, whole circle). Nothing on the question itself was found.

## 6. What is new for N134

1. *For the lemma (L\*):* its inequality for |F| ≥ ν, ν close to 1, for a new class of heads: clusters of bounded width at lacunary distances, any number of them. [verified]
2. *For the question, from Corollary 5 alone:* [SOS, Theorem I] for every c < 1/R(η) instead of c < 1/(4(R(η)+3)), and with boundedly many additional intervals of length O(b_k). [proof in 8.3; one reader]
3. *For the question, Theorem 1 combined with the step for one scale:* Theorem J in full. [one reader]

The open part is unchanged in kind: many scales with about equally many terms in each of them, and intervals longer than 1/a at unboundedly many lacunary distances.

## 7. Accepted wording for the sheet

The text in Section 7 of the report is correct. I accept it as part (a) with two changes: "each K_j is a nonempty set of positive integers in an interval of length w", and after the first formula "(new for w ≥ 1; the exponent is positive only if w(1−|F|) is small)".

Part (b), only after a second reader has checked Section 8.3: "*For the problem itself.* Let 0 < c < 1/R(θ) and κ ≥ 1. The logarithm is not needed if e^{Ca_kb_k}(α_f(a_k)+∫_{ℝ_−∖Σ_k}|f̂|²) → 0 with a large constant C = C(θ,c,κ) for sets Σ_k that consist of a window [−κb_k,0), of a set S with |S| ≤ b_k and Σ_i|S∩D_i|log(b_k/|S∩D_i|) ≤ κb_k, D_i = [−2^i,−2^{i−1}), and of any number of sets of diameter at most c/a_k at lacunary distances, as in (8)(b)." Until then: no sentence on the question itself.

Status line: "sixth pass: the inequality of the missing lemma for clusters of bounded width at lacunary distances; the question stays open". Do not write that the question of [SOS, Remark 12.1(b)] is answered, except "for blocks of bounded length".

## 8. Additions of the auditor (NOT part of the verified record; each has one proof and needs a second reader)

### 8.1 A sharper form of Theorem 1
Let W be a finite set of nonnegative integers with K_j − x_j ⊂ W for all j. Then in Theorem 1 the number w+1 can be replaced by #W: cost_δ([1,L]∪K_1∪…∪K_q) ≤ cost_δ([1,L])·‖δ‖^{s·#W}. *Proof.* Use E(y) = D(y+W). It is non-decreasing, E(0) = D(W) ≥ 1 because the C_k have leading coefficient 1 and different degrees, and E ≤ ‖δ‖^{2#W}. The rest is unchanged. ∎ For example, for pairs {x_j, x_j+t} with a fixed distance t the exponent is 2R(η), whatever t is.

### 8.2 Lemma 8.2 (all head terms of one scale at once)
This is the dual form of the step in [SOS, Lemma 6.1]. In the form without loss from step to step it was found before in `targets/semi-one-sided/blind_reconstruction.md` (Lemmas E and M there, for h itself; not audited there). The dual form is needed to combine it with Lemma 2.4.

Let ℓ ≥ 0, let φ_1 be a real function on 𝕋 with values in an interval of length ℓ, φ = ℋ[φ_1] and ψ = e^{φ−φ(0)}. (For the ψ of Corollary 3, ℓ = log(1/ρ).) Let 0 < η ≤ 1, let B ⊂ [ηX,X] be a set of d ≥ 1 positive integers, and let A ⊂ [1,X] be finite. Then

  cost_ψ(A∪B) ≤ 2·(e(5+2ℓ/d)/η)^d·cost_ψ(A).

*Proof.* Let v be the minimizer for A, P(x) = ∏_{b∈B}(1−x/b), θ = z d/dz, V = ψ^{−1}P(θ)(ψv) and v' = Σ_{k≤X}V̂(k)z^k. Then v'(0) = 1, and for k ≤ X, (ψv')^(k) = (ψV)^(k) = P(k)(ψv)^(k), which is 0 for k ∈ A∪B. So cost_ψ(A∪B) ≤ ‖v'‖ ≤ r^{−X}‖V_r‖ for 0 < r < 1, V_r(z) = V(rz).
 (i) ‖(θ^jv)_r‖ ≤ sup_k k^jr^k·‖v‖ ≤ j!(1−r)^{−j}‖v‖.
 (ii) |(θ^jφ)(rz)| ≤ (j−1)!(2/(1−r))^j·ℓ/2 for |z| = 1, j ≥ 1. For |w| < 1, (θφ)(w) = ∫2wζ(ζ−w)^{−2}(φ_1(ζ)−c)dm, where c is the midpoint of the interval, so |(θφ)(w)| ≤ ℓ|w|/(1−|w|²). This is the case j = 1. For j > 1 apply Cauchy's formula to t ↦ (θφ)(rze^t) on |t| = ½log(1/r) ≥ (1−r)/2.
 (iii) e^{−φ}θ^i(e^φv) = Σ_l C(i,l)Y_l(θφ,…,θ^lφ)θ^{i−l}v with the complete Bell polynomials Y_l. By (ii) and Σ_π∏(|B|−1)!λ^{#π} = λ(λ+1)…(λ+l−1), λ = ℓ/2, |(Y_l)_r| ≤ (Y/(1−r))^l for l ≤ d, Y = 2(λ+d). With (i), ‖[e^{−φ}θ^i(e^φv)]_r‖ ≤ (Y/(1−r))^iΣ_m(i/Y)^m‖v‖ ≤ 2(Y/(1−r))^i‖v‖ for i ≤ d, since Y ≥ 2i.
 (iv) P(θ) = Σ(−1)^iσ_iθ^i with the elementary symmetric functions σ_i ≥ 0 of the numbers 1/b. So ‖V_r‖ ≤ 2∏_b(1+Y/(b(1−r)))‖v‖. Take 1−r = d/(2X) ≤ ½ (d ≤ X). Then r^{−X} ≤ e^d and Y/(b(1−r)) ≤ 4(1+λ/d)/η. ∎

No gap between A and B is needed. *Several scales:* let K_1 < K_2 < … < K_q be nonempty, K_j ⊂ [η max K_j, max K_j], d_j = #K_j, n = Σd_j, and 0 < ϑ ≤ 1/8. Then the product of the factors satisfies

  **(8.1)**  ∏_j2(e(5+2ℓ/d_j)/η)^{d_j} ≤ (8/(ϑη))^n·exp(Σ_jd_j log(n/d_j))·e^{ϑℓ}.

Indeed (2ℓ/d_j)^{d_j} ≤ (2/(eϑ_j))^{d_j}e^{ϑ_jℓ} and 5 ≤ 2/(eϑ_j) for ϑ_j = ϑd_j/n; so (5+2ℓ/d_j)^{d_j} ≤ (4n/(eϑd_j))^{d_j}e^{ϑℓd_j/n}; and 2^q ≤ 2^n. The loss is governed by the entropy of the distribution of the head terms over the scales, not by the number of scales. Tests: `check_scale_step.py` (300 cases, also with A inside the scale), `check_combined.py` (160 heads that mix blocks of one scale, short clusters and [1,L]).

### 8.3 Theorem J (a new case of the question)
**Theorem J.** Let 0 < η < 1, R = R(η), 0 < c < 1/R and κ ≥ 1. There is a constant C_1 = C_1(η,c,κ) with the following property. Let f ∈ L²(ℝ), a_k → ∞, b_k → ∞, Λ_k → ∞, Λ_k ≤ κb_k. For every k let Σ_k = [−Λ_k,0)∪S_1∪S_2∪… (finitely or infinitely many sets, which may depend on k), where S_i ⊂ [−t_i',−t_i] is measurable, 0 ≤ t_1 ≤ t_1' ≤ t_2 ≤ t_2' ≤ …, and let 𝒫 = 𝒫_k be a set of indices such that
 - for i ∉ 𝒫: t_i'−t_i ≤ c/a_k, and t_{i−1}' ≤ ηt_i if i ≥ 2;
 - for i ∈ 𝒫: t_i ≥ ηt_i';
 - Σ_{i∈𝒫}|S_i| ≤ b_k and Σ_{i∈𝒫}|S_i|log(b_k/|S_i|) ≤ κb_k.
If e^{C_1a_kb_k}(α_f(a_k)+∫_{ℝ_−∖Σ_k}|f̂|²) → 0, then f ≡ 0.

For 𝒫 = ∅ this is [SOS, Theorem I] with the larger range of c. If all i ∈ 𝒫 and #𝒫 ≤ p, the last sum is at most b_k(1+log p), so [SOS, Corollary D.2] (hence Theorem C) is contained, up to constants. New already without short sets: infinitely many scales are allowed, for instance measure 2^{−j}b_k in the j-th occupied scale, in any order.

*Proof.* We follow [SOS, Section 12]. Let ‖f‖ = 1, |E_k| ≤ a_k, δ_{E_k} = α_f(a_k); it is enough to show f̂_{E_k}(λ) → 0 for every fixed λ. Let M_0 = ⌈4(R+3)/(1−Rc)⌉, a = M_0a_k, Λ = Λ_k+|λ|, and choose T > Λ with ∫_{−∞}^{−T}|f̂(ξ+λ)|²dξ ≤ e^{−(C_1+1)a_kb_k}. Let S = (−T,−Λ)∩∪_i(S_i−λ). If −T < ξ < −Λ and ξ ∉ S, then ξ+λ ∈ ℝ_−∖Σ_k. So the hypothesis of [SOS, Lemma 2.6] holds for f^{(λ)}, E_k, a, Λ, S with δ = α_f(a_k)+∫_{ℝ_−∖Σ_k}|f̂|²+e^{−(C_1+1)a_kb_k}. We use its proof with u = ¼, but replace its third event by two others. For i ∈ 𝒫 let d_i' = #{m ≤ −L−1: mω ∈ S∩(S_i−λ)}. By [SOS, Lemma 2.2(e)], 𝔼d_i' ≤ 4a|S_i|. Let n_0 = 16ab_k. The event Σd_i' > n_0 has probability at most ¼. Let g(x) = x log(en_0/x) for 0 < x ≤ n_0, g(0) = 0 and g(x) = n_0 for x ≥ n_0; this function is non-decreasing and concave. So 𝔼Σg(d_i') ≤ Σg(4a|S_i|) = 4aΣ|S_i|log(4eb_k/|S_i|) ≤ 4a(κ+3)b_k, and the event Σg(d_i') > 32a(κ+3)b_k has probability at most ⅛. The four events together have probability less than 1. (The set of all m ≤ −L−1 with mω ∈ S is finite, because S is bounded.) We obtain ω ∈ [1/(4a),1/(2a)], F, h, N = D, ρ² = (5/3)δ, and the head K = {|m|} ⊂ (L,N], L = ⌊4aΛ⌋ ≥ 1, with |f̂_{E_k}(λ)| ≤ 2(9.6a)^{1/2}|ĥ(N)|.
 *Measure.* |F| ≥ 1−ω|E_k| ≥ 1−ωa_k =: ν, and 1−ν = ωa_k ≤ 1/(2M_0). We pass to a subset of measure ν.
 *Head.* For k ∈ K there is an i with −kω ∈ S_i−λ, so t_i ≤ kω−λ ≤ t_i'; let i(k) be the smallest one, and K_i = {k: i(k) = i}. These sets are ordered like the t_i, and kω > Λ ≥ Λ_k for all k ∈ K. Fix η' ∈ (η,1) with (η')^R < 1−η'. Let K_i ≠ ∅, x = min K_i, X = max K_i. If i ∉ 𝒫, then X−x ≤ c/(a_kω) = c/(1−ν). If moreover K_{i'} ≠ ∅ and i' < i, then max K_{i'}·ω−λ ≤ t_{i'}' ≤ t_{i−1}' ≤ ηt_i ≤ η(xω−λ), and so max K_{i'} ≤ η'x for large k, since xω ≥ Λ_k → ∞. If i ∈ 𝒫, then xω−λ ≥ η(Xω−λ), and so x ≥ (2η/3)X for large k. For i ∈ 𝒫, #K_i ≤ d_i'. So n = Σ_{i∈𝒫}#K_i ≤ n_0 and Σ_{i∈𝒫}#K_i log(n/#K_i) ≤ Σg(#K_i) ≤ 32a(κ+3)b_k.
 *Cost.* We add the sets K_i in their order to [1,L] and bound the quotient of the costs in each step. For i ∈ 𝒫 we use Lemma 8.2 with 2η/3 in place of η. For i ∉ 𝒫 we use the first bound of Lemma 2.4 and Lemma 2.3 with w = ⌊c/(1−ν)⌋, as in the proof of Theorem 4; the condition on the short clusters holds with r = R as in Corollary 2, with η'. So by (8.1) with ϑ = (1−Rc)/8,

  cost_ψ([1,L]∪K) ≤ 2^Lρ^{−2(1−ν)}·(12/(ϑη))^{16M_0a_kb_k}e^{32M_0(κ+3)a_kb_k}ρ^{−ϑ}·ρ^{−R(w+1)(1−ν)}.

By (2.3), |ĥ(N)| ≤ √2ρ^ν·cost. As (w+1)(1−ν) ≤ c+1/(2M_0), the total exponent of ρ is at least 1−Rc−(R+3)/(2M_0)−(1−Rc)/8 ≥ ¾(1−Rc). Now L ≤ 4M_0a_k(κb_k+|λ|) and δ ≤ 2e^{−C_1a_kb_k} for large k. So log|f̂_{E_k}(λ)| ≤ C_2a_kb_k−(3/8)(1−Rc)C_1a_kb_k+O(a_k|λ|+log a_k+1), where C_2 = M_0(4κlog2+16log(12/(ϑη))+32(κ+3)) does not depend on C_1. This tends to −∞ if C_1 > 8C_2/(3(1−Rc)). ∎

*The part that needs only the verified results.* Let 𝒫 have at most p elements and let the S_i, i ∈ 𝒫, be intervals of length at most Hb_k; the condition t_i ≥ ηt_i' is not needed. Then use Corollary 5 for these blocks, with 2^{s_i−1} ≤ 2^{4HM_0a_kb_k} and a larger M_0 (depending on p).

### 8.4 The weak form with log log
By (8.1) with η = ½, applied to the dyadic blocks of the head and ϑ = ε, [SOS, Corollary D.1] holds for every C_0 > 16 (there: 1600). (L = 0, ν = ½, n ≤ 4(1+ε)a_k(b_k+|λ|) terms in O(log(a_kb_k)) dyadic blocks, so |ĥ(N)| ≤ (C log(a_kb_k)/ε)^nρ^{1/2−ε}.) This constant was already obtained in `targets/semi-one-sided/blind_reconstruction.md`, Theorem 4.1, by another version of the argument. It now has two proofs, and could go into the next version of the paper.

### 8.5 The one-step factors cannot give more
**Proposition N.** Let ½ ≤ ν < 1.
(a) For all C ≥ 1, τ ≥ 0 and 0 < η < 1 there are F with |F| = ν, ρ ∈ (0,1) and blocks B_1,…,B_A of consecutive positive integers with max B_{a−1} ≤ η·min B_a such that the product of the factors in [SOS, (12.1)] for ψ is larger than C^nρ^{−τ(1−ν)}, n = Σ#B_a. So the answer to the question at the end of [SOS, Remark 12.1(b)] is negative. The same holds for the first bound in Lemma 2.4, which is larger.
(b) There is a constant C such that for every M ≥ 1 there are F with |F| = ν and ρ with (1−ν)log(1/ρ) = M such that the best constant β in (3.1) for δ = ψ, w = 2 is at most Ce^{−3M/4}.

*Proof.* Let β_0 = 1−ν ≤ ½, ℓ = log(1/ρ), M = β_0ℓ, e(x) = e^{2πix}.
*One period.* Let F_0 = [β_0,1) ⊂ 𝕋, g = exp(ℓ(ℋ[χ_{F_0}]−ν)) and Γ_g(x)² = Σ_{i≤x}|ĝ(i)|². So Γ_g(0) = 1 and Γ_g ≤ e^M. *Claim:* for every integer Q ≥ 2 and all large M there is an integer J > M/20 with Γ_g(J) ≥ e^{c_QM}Γ_g(⌊(1−1/Q)J⌋), c_Q = 1/(15Q). Indeed the coefficients of g are dominated by those of exp(2Mw/(1−w)), so |ĝ(i)| ≤ 9^ie^{M/4}, and Γ_g(J) ≤ 1.01e^{0.36M} for J ≤ M/20. At the point ζ_0 opposite to the midpoint of [0,β_0), |g(rζ_0)| ≥ exp(M−M(1−r²)) = e^{Mr²}; with r² = ¾ and |g(rζ_0)| ≤ 2Γ_g(J)+2e^Mr^{J+1} this gives Γ_g(J) ≥ ¼e^{3M/4} for J ≥ 4M. From ⌈4M⌉ one reaches [0,M/20] in at most 5Q steps J ↦ ⌊(1−1/Q)J⌋, and log Γ_g drops by at least M/3. So one of the steps has a drop of at least M/(15Q).
*The set F.* Let Q > 1/η, let A ≥ 2 and H ≥ 4A be integers, ζ_a = e(a/A), I_a = [a/A,a/A+1/H) for 1 ≤ a ≤ A, N_a = Q^a, and let N = JQ^{A+1} on the rest I_∞ of 𝕋. For T divisible by 2AH let F_T be the set of all t with {N_aTt} ≥ β_0, where I_a ∋ t (a = ∞: N in place of N_a). Then |F_T| = ν. As T → ∞, the function ψ of F_T differs from Ψ(t) = g(e(N_aTt)), t ∈ I_a, by o(1) in L²(𝕋): for j > 0 the projection to positive frequencies changes χ_{I_a}(t)e(jN_aTt) by o(1), for j < 0 it maps it to o(1), and the logarithms have bounded real parts. So for every polynomial y, every integer j ≥ 0 and 0 < θ < 1

  Σ_{i≤(j+θ)T+O(1)}|(yψ)^(i)|² → ∫_𝕋|y|²W_j dm,  W_j = Γ_g(⌊j/N_a⌋)² on I_a,

uniformly for y in the unit ball of polynomials of bounded degree.
*(a).* Let X_a = (JQ^a+a/(2A))T, s_a = (a−1)m+1, B_a = {X_a−s_a+1,…,X_a}. For large T and J the blocks satisfy max B_{a−1} ≤ η·min B_a. By the last formula the square of the factor of B_a, a ≥ 2, tends to the supremum of ∫|y|²W_{JQ^a}/∫|y|²W_{J(Q^a−Q^{a−1})} over the polynomials y of degree < s_a. We take y = ∏_{b<a}(z−ζ_b)^m. On I_b, b < a, |y| ≤ (2^A·7/H)^m and W ≤ e^{2M}; on I_b, b ≥ a, W_{J(Q^a−Q^{a−1})} ≤ Γ_g(⌊(1−1/Q)J⌋)²; on I_∞ it is 1; and |y| ≤ 2^{(a−1)m} everywhere. On I_a, |y| ≥ (2/A)^{(a−1)m} and W_{JQ^a} = Γ_g(J)². With m = ⌈M/log(H/(7·2^A))⌉ the limit is at least (2H)^{−1}A^{−2(a−1)m}e^{2c_QM}. So for large T the factor Λ_a of B_a satisfies log Λ_a ≥ c_QM−½log(2H)−Am log A−1 for 2 ≤ a ≤ A, and Λ_1 ≥ 1. Choose first Q, then A with (A−1)c_Q/2 ≥ τ+2, then H so large that A² log(CA)/log(H/(7·2^A)) ≤ c_Q/8, then M large. Then log Λ_a ≥ c_QM/2 and n log C ≤ M, so Σlog Λ_a ≥ (τ+2)M > n log C+τM, and ρ^{−τ(1−ν)} = e^{τM}.
*(b).* Take one arc I_1 = [0,1/H), H = ⌈7e^{M/2}⌉, N_1 = 1, y = (J_0+½)T with J_0 so large that Γ_g(J_0)² ≥ ½‖g‖² ≥ (ν/2)e^{2M}, and N > J_0 on the rest. Then Γ(y)² → ∫W_{J_0} ≥ (ν/(2H))e^{2M} ≥ c_0e^{3M/2}. For p = (z−1)², ‖p‖² = 6 and ‖P_+(ψ̄z^yp)‖² → ∫|p|²W_{J_0} ≤ (7/H)⁴e^{2M}+16 ≤ 17. ∎

Tests: `product_fails.py` (limit formula against finite examples; the constants of the last step), `flatness_fails.py` (M = 2, 4, 6: best β² = 0.33, 0.024, 0.0012).

*Meaning.* In the example of (a) the true cost is small: by Lemma 8.2 it is at most ∏2(e(5+2ℓ/s_a)/η')^{s_a}, and its logarithm divided by M tends to 0 as H → ∞. The one-step bounds are bad because they forget the earlier blocks. So for (L\*) one needs an argument that keeps more information than Lemma 2.4. In [SOS, Remark 12.1(b)] the sentence "We do not know whether this is true" can be replaced once (a) has a second reader.

## 9. Suggestions for the next pass (not checked, no claims)

1. Theorem 1 and Lemma 8.2 both bound the quotient cost(A∪B)/cost(A) for one block. So in each step one may take the better of the two. The bad case for the first one (8.5(a)) is harmless for the second one. The remaining bad case is: q scales with n/q terms each, log(1/ρ) comparable to n, q → ∞.
2. The example in 8.5(a) shows where the first bound loses: in each step it pays again for making a polynomial small on the set where |ψ| is already large. A function v that is kept small there from the beginning costs only a power of ρ^{−(1−ν)}.
3. For heads whose scales are separated by large factors one can look at h without the blocks farther than scale j, and at its modulus on circles between two scales. If L_j denotes the logarithm of this modulus, then ∬|L_j(t)−L_j(t')|dt dt' does not increase under averaging to a coarser scale, and it decreases when L_j has large local oscillation on a large set. This may control the sum of the losses over the scales.
