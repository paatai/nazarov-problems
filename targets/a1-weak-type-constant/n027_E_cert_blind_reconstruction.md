Curated by Paata Ivanisvili

# Blind reconstruction N027, statements E1, E2, E4 (constructor E): bounds for C(Q)

Started: 30 December 2026, 01:20 PT. Level 1. Input: only `blind_inputs/n027_E_cert_blind_statements.md` (md5 99a1aa739ff4970d5c1cd7bcfd97376e), `briefs/CHECK_BRIEF.md`, `briefs/OWN_VM_RULES.md`. No other file on this problem was opened.

Final version: 30 December 2026, 04:46 PT. All proofs are level 1.

**The word "averages" has three possible readings.** A: finitely many points with arbitrary weights λ_i. B: (w,m) jumps only at the same point z. C (the intended one: inferred here from the numbers at 02:11 PT, confirmed by the coordinator at 04:40 PT): two points with weights 1/2, 1/2, i.e. dyadic trees. For the least functions U_B ≤ U_C ≤ U_A, so C_B(Q) ≤ C_C(Q) ≤ C_A(Q).

| claim | verdict | where |
|---|---|---|
| E1 | **PROVED** in the intended reading C (and in A and B), with the better constant U(c,c,Q) ≥ (C−c)²/(4C(1+C/Q)) | Sections 2, 6 |
| E2 | **PROVED** in the intended reading C (and in A and B); the hypothesis is needed only for min(a,b) ≤ c_1 ≤ max(a,b) | Sections 1, 6 |
| E3 | **NOT CHECKED**: the conditions (K0)–(K6) are not in the statements file. A similar statement (Theorem B with explicit conditions (V1)–(V5)) is PROVED, but only for reading B | Section 5 |
| E4 | Intended reading C: **NOT DONE**, i.e. not reproduced independently; the numbers agree in size with my numerics. Proved in reading C: 3.125 < C(3/2) ≤ 4.4591, 4.4375 < C(2) ≤ 6.9547, 7.125 < C(3) ≤ 12.7164. Reading B: own bounds 3.2845, 4.6193, 7.7433 PROVED (exact arithmetic); since U_B ≤ U_C they are NOT upper bounds for reading C. Reading A: E4 is **REFUTED** | Sections 3–6 |
| E5 | not part of the task (lower bounds of another constructor); nothing found that contradicts it in reading C | Section 6 |

**Wording for the sheet:** "V(z,w,m) = m U(z,w/m), z = (a,b) ∈ ℝ², 0 < m ≤ w ≤ Qm, is the least function with V(z,m,m) ≥ m(1_{a+b≤0} − |a−b|/2) and V((z_1+z_2)/2, (w_1+w_2)/2, min(m_1,m_2)) ≥ ½V(z_1,w_1,m_1) + ½V(z_2,w_2,m_2) for any two points with m_i ≤ w_i ≤ Qm_i, z_1 and z_2 on one horizontal or on one vertical line, and (w_1+w_2)/2 ≤ Q min(m_1,m_2) (weights 1/2, 1/2 only, i.e. dyadic trees; for arbitrary weights U is larger and the upper bounds E4 are false)."

## 0. Setting and basic facts

Ω = {(z,w,m) : z = (a,b) ∈ ℝ², 0 < m ≤ w ≤ Qm}, h(z) = 1_{a+b≤0} − |x|, x = (b−a)/2.
(MI) If X_i = (z_i,w_i,m_i) ∈ Ω, λ_i > 0, Σλ_i = 1, all z_i on one horizontal or on one vertical line, and X = (Σλ_iz_i, Σλ_iw_i, min m_i) ∈ Ω, then V(X) ≥ Σλ_iV(X_i).  (TC) V(z,m,m) ≥ m h(z).
*The least function exists.* V₀ = w − m|x| satisfies (MI) and (TC). Every V with (MI), (TC) is ≥ w h(z) (split w = λm+(1−λ)w', points (z,m,m), (z,w',w')). An infimum of functions with (MI) has (MI). So the infimum V of all of them is the least one; it is homogeneous in (w,m), V = m U(z,w/m), and
(F0) s h(z) ≤ U(z,s) ≤ s−|x|, U(a,b,s) = U(b,a,s). In particular U(c,c,s) ≥ 0 for c > 0.
(F1) U(·,b,s), U(a,·,s) are concave ((MI) with all m_i = 1, w_i = s).
(F2) U(z,s) ≤ (s/Q)U(z,Q), 1 ≤ s ≤ Q. For s < Q take X_1 = (z,s,1) with weight λ and X_2 = (z,Qm_2,m_2) with weight 1−λ, (1−λ)m_2 = 1−λs/Q, so m_2 > 1 and X = (z,Q,1). (MI): U(z,Q) ≥ λU(z,s)+(1−λs/Q)U(z,Q).
(F3) U(z,s) ≤ U(Kz,s)−(1−K)|x| for 0 < K ≤ 1. The function V(Kz,w,m)−(1−K)m|x| has (MI), because −m|x| has it, and (TC), because h(Kz)−(1−K)|x| = h(z).
(F4) D(c) := U(c,c,Q), c > 0, is nonnegative, nonincreasing ((F3) with x = 0) and **convex**. For κ > 0 let U_κ be the least function for h_κ = 1_{y≥0}−κ|x| in (TC); since h_κ(z) = h(κz), U_κ(z,s) = U(κz,s). If κ = (1−τ)κ_1+τκ_2, then (1−τ)U_{κ_1}+τU_{κ_2} belongs to a function with (MI) and (TC) for h_κ, so U_κ ≤ (1−τ)U_{κ_1}+τU_{κ_2}. Hence κ ↦ D(κc) is convex. So D is continuous, and C(Q) = min{c : D(c) = 0} makes sense if D has a zero; then D = 0 on [C(Q),∞).

## 1. E2: PROVED (the hypothesis is needed only for min(a,b) ≤ c_1 ≤ max(a,b))

Let ρ = η/(Qθ) < 1. If η = 0, then D(c_1) ≤ 0 and we are done. Let η > 0, z̃ = z−(c_1,c_1), and
 G(z,w,m) = (η/Q)V(z̃/ρ,w,m); F = V if min(a,b) ≤ c_1, F = min(V,G) if min(a,b) > c_1.
*F has (MI) and (TC).* G has (MI). On the set {min(a,b) ≤ c_1 ≤ max(a,b)} we have V ≤ G: there min(z̃) ≤ 0, so V(z̃/ρ,w,m) = w−m|x|/ρ by (F5) below, G = (η/Q)w−θm|x|, and this is the hypothesis. Let X be the average of the X_i. If min(a,b) ≤ c_1, then F(X) = V(X) ≥ Σλ_iV(X_i) ≥ Σλ_iF(X_i). If min(a,b) > c_1 and the points are on a horizontal line, then b_i = b > c_1 for all i; so for each i either a_i > c_1 and F(X_i) ≤ G(X_i), or a_i ≤ c_1 < b_i and F(X_i) = V(X_i) ≤ G(X_i). Hence Σλ_iF(X_i) ≤ min(V(X),G(X)) = F(X). (TC): for min(a,b) > c_1 > 0 we have h(z) = −|x| and G(z,m,m) ≥ (η/Q)m h(z̃/ρ) ≥ −(η/Q)m|x|/ρ = −θm|x| ≥ m h(z).
So V ≤ F, that is, U(z,s) ≤ (η/Q)U(z̃/ρ,s) for min(a,b) > c_1. For c > c_1: D(c) ≤ (η/Q)D((c−c_1)/ρ). If c ≥ c_1/(1−ρ), then (c−c_1)/ρ ≥ c, and D is nonincreasing, so D(c) ≤ (η/Q)D(c), η/Q < θ ≤ 1, hence D(c) = 0. ∎
(c_1 > 0 is automatic: for z = (0,0) the hypothesis would give s ≤ (s/Q)η < s.)
(F5) U(z,s) = s−|x| if min(a,b) ≤ 0. *Proof.* "≤" is (F0). Let a ≤ 0, a ≤ b; then x ≥ 0 on the part {b' ≥ a} of the vertical line through z, and x is affine there. We use at most three points on this line: (a,a) with probability λ_2 > 0 and w_2 = m_2 = (s−1+λ_2)/λ_2 ≥ 1; (a,b_1) with probability λ_1 and w = m = 1, where a ≤ b_1 ≤ |a|; and, only if b ≥ |a|, the point (a,B) with a large B, probability λ_3, w = m = 1, and b_1 = |a|. (If b < |a|, take λ_3 = 0 and b_1 = (b−λ_2a)/(1−λ_2), which is ≤ |a| for small λ_2.) The average of w is s and min m_i = 1. At the first two points y ≥ 0, so the payoff is λ_2w_2+λ_1−Σλ_ix_i = s−λ_3−x, since x = 0 at (a,a). As B → ∞, λ_3 → 0. ∎

## 2. E1: PROVED, with the better constant D(c) ≥ (C−c)²/(4C(1+C/Q))

Let C = C(Q) < ∞. Since C/Q ≤ C ≤ (1+√C)²−1, this contains E1.
**Lemma 1.** Let a < b, b > 0, x = (b−a)/2. Then U(a,b,Q) ≤ D(b)+|D'(b−)|x, D'(b−) the left derivative of the convex function D.
*Proof.* Let c = (1−p)a+pb, p = 1−ε, ε small, so that c > 0, and v = U(a,b,Q) = U(b,a,Q). By (F1), first on the horizontal line through (c,c), then on the vertical lines through (a,c) and (b,c),
 D(c) ≥ (1−p)U(a,c,Q)+pU(b,c,Q) ≥ (1−p)²U(a,a,Q)+2p(1−p)v+p²D(b), and U(a,a,Q) ≥ 0.
As c = b−2εx: 2ε(1−ε)v ≤ D(b−2εx)−(1−ε)²D(b). Divide by 2ε and let ε → 0: v ≤ D(b)−xD'(b−). ∎
**Proof of E1.** Let 0 < c < C (c = 0 follows by continuity: D(0) := U(0,0,Q) = Q ≥ D(0+)), u = D(c), 0 < δ < C−c, c_1 = c+δ, η = D(c_1), g = |D'(c_1−)|. By convexity
 η+δg ≤ u. (2.1)
Since D and |D'(·−)| are nonincreasing, Lemma 1 and symmetry give U(z,Q) ≤ η+g|x| whenever max(a,b) ≥ c_1. Let θ > 0, t = g+θ. *Claim:* C−c_1 ≤ C(t+η/(Qθ)). This is trivial if t ≥ 1 or η ≥ Qθ. Otherwise let K = 1−t. If max(a,b) ≥ c_1/K, then by (F3), (F2)
 U(z,s) ≤ U(Kz,s)−t|x| ≤ (s/Q)U(Kz,Q)−t|x| ≤ (s/Q)η+g|x|−t|x| = (s/Q)η−θ|x|,
0 < θ < 1. By E2: C ≤ (c_1/K)/(1−η/(Qθ)), so c_1 ≥ C(1−t)(1−η/(Qθ)) ≥ C(1−t−η/(Qθ)). ∎ (Claim)
Since c_1 < C, we have η > 0. Take θ = (η/Q)^{1/2} ≤ 1. With g ≤ (u−η)/δ we get for every δ ∈ (0,C−c), with η = η(δ) = D(c+δ),
 C−c ≤ δ+C(u−η(δ))/δ+2C(η(δ)/Q)^{1/2}. (2.2)
*Choice of δ.* If (C−c)² ≤ Cu, we are done. Otherwise the continuous function f(δ) = δ²−C(u−η(δ)) is positive at δ = C−c (η = 0 there), and it is negative for small δ > 0, because D'(c+) < 0 (if D'(c+) = 0, then D is constant on [c,∞) and D(c) = 0). So there is δ ∈ (0,C−c) with δ² = C(u−η(δ)). For this δ, by (2.2) and the Cauchy–Schwarz inequality,
 C−c ≤ 2(C(u−η))^{1/2}+2C(η/Q)^{1/2} ≤ 2(Cu)^{1/2}(1+C/Q)^{1/2},
that is, D(c) = u ≥ (C−c)²/(4C(1+C/Q)). ∎

## 3. WARNING on E4: with arbitrary weights (reading A) the upper bounds are false

If (MI) is read as written (any weights λ_i, any m_i ≤ w_i ≤ Qm_i, m = min m_i), then a large weight can be put at ANOTHER point z_2 of the line with a small probability:
(J) U(z,s+τ) ≥ U(z,s)+(τ/Q)U(z_2,Q) for 1 ≤ s < s+τ ≤ Q and every z_2 on the horizontal or vertical line through z.
*Proof.* Points X_1 = (z_1,s,1) with weight 1−λ and X_2 = (z_2,w_2,w_2/Q) with weight λ, λw_2 = s+τ−(1−λ)s, z_1 = z−λ(z_2−z)/(1−λ). For small λ we have w_2 ≥ Q, so min m_i = 1. (MI): U(z,s+τ) ≥ (1−λ)U(z_1,s)+(λw_2/Q)U(z_2,Q). Let λ → 0; U(·,s) is concave and finite on the line, so it is continuous there. ∎
A lower iteration (only averages and (J)) gives C(2) > 5.5 and C(3/2) > 3.5 already on a grid of step 1/4 (exact numbers at the end of this section). So E4 and E5 are statements about a smaller function, the one with weights 1/2, 1/2 only (Section 6).

**Theorem R (E4 is false for Q = 3/2 and Q = 2 if (MI) is read as written).** For 0 < a < c, c > 2,
 U(a,c,Q) ≥ (1−a/c)(Q−c/2)+(a/c)(1−1/Q)(Q−a/2), and D(c) ≥ (1−1/Q)U(a,c,Q).
Hence C(2) ≥ 3+√3 = 4.732… > 4.6122 (take a = 2) and C(3/2) ≥ 3.39 > 3.2511 (take a = 3/2).
*Proof.* (1) (MI) on the horizontal line of height c with the points (0,c), s = Q, and (c,c), s = 1 (all m_i = 1), weights 1−a/c and a/c: with s_0 = Q−(a/c)(Q−1), U(a,c,s_0) ≥ (1−a/c)U(0,c,Q)+(a/c)U(c,c,1) ≥ (1−a/c)(Q−c/2), because U(0,c,Q) = Q−c/2 by (F5) and U(c,c,1) ≥ 0.
(2) (J) at (a,c) with z_2 = (a,0) on the vertical line, U(a,0,Q) = Q−a/2, τ = Q−s_0 = (a/c)(Q−1): the first claim.
(3) (J) at (c,c) with z_2 = (a,c), s = 1, τ = Q−1, U(c,c,1) ≥ 0: the second claim.
Q = 2, a = 2: c·U(2,c,2) ≥ (c−2)(2−c/2)+1 = −c²/2+3c−3 > 0 for c < 3+√3. Q = 3/2, a = 3/2: c·U ≥ −c²/2+(9/4)c−15/8 > 0 for c < 9/4+√21/4 = 3.395…. So D(c) > 0 for these c. ∎
A longer tree (exact integer arithmetic, `n027_E_cert_blind_code/lowint.c`) gives C(2) > 6, C(3/2) > 3.75, C(3) > 9.5 in this reading (so E4 is false for Q = 3 too). Commands: `lowint 2 1 1 8 64 16 4`, `lowint 3 2 1 4 24 8 2`, `lowint 3 1 1 2 26 8 2`.

## 4. Reading A (any averages, as printed): own upper bounds, PROVED: C(3/2) ≤ 4.4591, C(2) ≤ 6.9547, C(3) ≤ 12.717

**Lemma 2 (criterion, reading A).** Let F: ℝ²×[1,Q] → ℝ satisfy (a) F(·,b,·) is concave in (a,s), F(a,·,·) is concave in (b,s); (d) ∂_sF(z,Q−) ≥ M(z)⁺/Q, M(z) = sup of F(·,Q) over the horizontal and the vertical line through z; (TC) F(z,1) ≥ h(z). Then U ≤ F.
*Proof.* M(z) ≥ F(z,Q). By concavity sF_s−F is nonincreasing in s, and it is ≥ 0 at s = Q. So F(z,s)/s is nondecreasing, that is, G(z,w,m) = mF(z,w/m) is nonincreasing in m; also F is nondecreasing in s. We check (MI) for G, with min m_i = 1. Replace each m_i > 1 by max(1,w_i/Q); G(X_i) does not decrease. Now all points have either m_i = 1, or w_i = Qm_i = Q+e_i, e_i > 0, and then G(X_i) = F(z_i,Q)+(e_i/Q)F(z_i,Q). Put e_i = 0 for the first kind and e = Σλ_ie_i. By (a) for the points (z_i,min(w_i,Q)), Σλ_iG(X_i) ≤ F(z,s−e)+(e/Q)M(z)⁺ (s−e ≥ 1, since all min(w_i,Q) ≥ 1), and by concavity in s and (d) this is ≤ F(z,s). So G has (MI) and (TC), and U ≤ F. ∎

**Lemma 3 (filling a quadrant).** Let t ≥ 0, f concave and nonincreasing on [t,∞), f' ≥ −1/2, f(t) > L, f(b_0) = L, b_0 > t. For b ≥ b_0 put δ(b) = L, and for t < b < b_0
 δ(b) = f(b)−(b−t)²T(b), T(b) = ∫_b^{b_0}|f'(v)|(v−t)^{−2}dv.
Let B(a,b) = B(b,a) = f(b)+((a−t)/(b−t))(δ(b)−f(b)) for t ≤ a ≤ b, b > t. Then B is concave in a and in b on [t,∞)², B(t,b) = f(b), and L−|x| ≤ B ≤ f(t).
*Proof.* Let β = b−t, ϑ = (a−t)/(b−t). On (t,b_0) partial integration gives (δ/β²)' = −2f/β³, so βδ' = 2(δ−f), δ(b_0) = L, δ'(b_0) = 0; differentiate twice: βD³δ = −2D²f (as measures). *Smaller variable a:* B is affine in a on [t,b]. *Larger variable b < b_0:* B = f+(a−t)δ'/2, B_bb = (1−ϑ)D²f ≤ 0. *b > b_0:* B = f+(a−t)(L−f)/β, B_bb = (1−ϑ)D²f+2(a−t)β^{−3}(βf'+L−f), and L−f(b) ≤ |f'(b)|(b−b_0) ≤ β|f'(b)|. At b = b_0 the slopes from both sides are f'(b_0)(1−ϑ). *At the diagonal:* the slope in a from the left is (δ−f)/β, from the right f'+[(δ'−f')−(δ−f)/β] = δ'−(δ−f)/β; for b < b_0 they are equal, for b > b_0 (δ' = 0) the left one is (L−f)/β ≥ 0 ≥ the right one. *Bounds:* for b < b_0, δ is an average of L and of values of f on [b,b_0], so L ≤ δ ≤ f(t); for b > b_0 use f(b) ≥ L−(b−b_0)/2 ≥ L−(b−t)/2: B ≥ L−(1−ϑ)(b−t)/2 = L−|x|. ∎

**Scheme.** Let 0 = t_0 < t_1 < … < t_K, f_0(b) = Q−b/2, p_0 = 1. Let f_k be concave, nonincreasing, f_k' ≥ −1/2 on [t_k,∞), 1 = p_0 ≥ p_1 ≥ … ≥ p_K > 0, L_k = (Q−1)p_k < f_k(t_k), B_k the function of Lemma 3 for (t_k,f_k,L_k), and suppose
 (A1) f_{k+1}(b) ≥ B_k(t_{k+1},b) for b ≥ t_{k+1}; (A2) p_kQ ≥ f_j(t_k) for all j ≤ k.
Then U(z,s) ≤ min_{j≤k}(B_j(z)−p_j(Q−s)) if min(a,b) > t_k; in particular U(a,b,Q) ≤ B_k(a,b) there.
*Proof.* Let F^{(−1)} = s−|x|; F^{(k)} = min(F^{(k−1)},B_k−p_k(Q−s)) on {min(a,b) > t_k} and F^{(k)} = F^{(k−1)} elsewhere. (a) *Gluing.* Fix b > t_k. A = F^{(k−1)}(·,b,·) is concave on ℝ×[1,Q], C = B_k(·,b)−p_k(Q−s) is concave on [t_k,∞)×[1,Q], and C ≥ A on {a = t_k} by (A1) and p_{k−1} ≥ p_k (for k = 0 there is equality). At a point X with a > t_k and C(X) < A(X) take an affine ℓ ≥ C on {a ≥ t_k} with ℓ(X) = C(X). If Y has a < t_k and Z = (1−τ)Y+τX lies on {a = t_k}, then (1−τ)A(Y) ≤ A(Z)−τA(X) ≤ ℓ(Z)−τℓ(X) = (1−τ)ℓ(Y). So ℓ is an affine majorant of the glued function that touches it at X. At all other points A is a concave majorant that touches it. Hence F^{(k)} is concave in (a,s), and by symmetry in (b,s). (d) Let t_k < min(a,b) ≤ t_{k+1} (or k = K). All slopes in s at z are ≥ p_k. The points (a',b) of the horizontal line (b > t_k) satisfy F^{(K)}(·,Q) ≤ Q−b/2 ≤ f_0(t_k) ≤ p_kQ if a' ≤ 0; ≤ max(f_j(b),f_{j+1}(b)) ≤ p_kQ if t_j < a' ≤ t_{j+1} ≤ t_k, because B_j is affine in a' there and B_j(t_{j+1},b) ≤ f_{j+1}(b); ≤ B_k ≤ f_k(t_k) ≤ p_kQ if a' > t_k. The vertical line is the same. If min(a,b) ≤ 0, the slope is 1 and F ≤ Q. (TC) B_j−p_j(Q−1) = B_j−L_j ≥ −|x|. Now apply Lemma 2. ∎

**Closing step.** Let c_1 = t_K, η = f_K(t_K), and let g ≥ −1 satisfy f_j(b) ≤ η+g(b−t_j)/2 for all j ≤ K, b ≥ c_1. As B_j is affine in a between t_j and t_{j+1}, U(z,Q) ≤ η+g|x| on the cross {min(a,b) ≤ c_1 ≤ max(a,b)} (for a ≤ 0 use U = Q−|x|). For 0 < κ < 1, (F3) and (F2) give U(z,s) ≤ U(κz,s)−(1−κ)|x| ≤ (s/Q)η−θ|x|, θ = 1−κ−κg⁺, on the cross at c_1/κ, and E2 (Section 1) gives C(Q) ≤ c_1/(κ(1−η/(Qθ))) if 0 < θ ≤ 1, η < Qθ.

**Computation** (`upA.py`, integers with rounding up). t_k = kh, f_k piecewise linear with nodes ih. For b ≤ b_0 the function B_k(t_{k+1},·) is again piecewise linear with the same nodes (B_bb = (1−ϑ)D²f). On a cell beyond b_0 it differs from its interpolation by at most h²|B_bb|/8, B_bb = −2hc/β³, c = value at t of the line through the cell minus L; this is added. Then a concave majorant with integer slopes is taken. p_k is defined by L_k, rounded up, from (A2). Beyond the last node all functions are continued with the last slope (majorant, by concavity). Commands: `upA.py 3 2 200 8`, `upA.py 2 1 200 12`, `upA.py 3 1 100 20` (seconds). Results:

| Q | h | c_1 | η | g | κ | **C(Q) ≤** | lower bound (Section 3) |
|---|---|---|---|---|---|---|---|
| 3/2 | 1/200 | 4.355 | 8.6·10⁻⁵ | 0.0085 | 0.984 | **4.4591** | 3.75 |
| 2 | 1/200 | 6.755 | 1.7·10⁻⁴ | 0.0110 | 0.980 | **6.9547** | 6 |
| 3 | 1/100 | 12.03 | 1.0·10⁻³ | 0.0189 | 0.964 | **12.7164** | 9.5 |

## 5. Reading B (jumps of (w,m) only at the same point z): E1, E2 hold too; own bounds PROVED: C(3/2) ≤ 3.2845, C(2) ≤ 4.6193, C(3) ≤ 7.7433 (they do not bound C(Q) in reading C)

**Definition.** U = U_B is the least function on ℝ²×[1,Q] with (a) U(·,b,·) concave in (a,s), U(a,·,·) concave in (b,s); (b) U(z,s)/s nondecreasing in s; (TC) U(z,1) ≥ h(z). (For V this is (MI) for points with m_i = m, together with V(z,w,m) nonincreasing in m.) Since U_B satisfies fewer inequalities, U_B ≤ U_A.
*The facts of Section 0 hold.* s−|x| satisfies (a), (b), (TC); (F1) and (F2) are (a) and (b); (F3): same proof. (F5): for a ≤ 0, a ≤ b, 1 ≤ s < Q write s = λQ+1−λ; (a) with the points (a,a), s = Q and (a,b_1), s = 1, b = λa+(1−λ)b_1, gives U(z,s) ≥ λQ+(1−λ)U(a,b_1,1), and U(a,b_1,1) ≥ 1−|x_1| (for b_1 ≤ |a| this is (TC), for b_1 > |a| use concavity in b between (a,|a|) and (a,B), B → ∞), so U(z,s) ≥ s−|x|; for s = Q use (b): U(z,Q) ≥ (Q/s)(s−|x|), s → Q. (F4): same proof.
*E2 and E1.* In the proof of E2, F = min(U,G) on every horizontal line of height b > c_1 (for a ≤ c_1 the hypothesis says U ≤ G) and F = U on the others; so F has (a), (b), (TC). The proof of E1 uses only (F1)–(F4) and E2.

**Certificate.** p_k = (k/K)³, 0 ≤ k ≤ K; h = B/n. W_k: ℝ² → ℝ symmetric, bilinear on the cells of the grid (ih,jh), 0 ≤ i,j ≤ n, W_k = Q(1−p_k)−|x| if min(a,b) ≤ 0, and W_k(z) = W_k(κz)−(1−κ)|x|, κ = B/max(a,b), if min(a,b) > 0, max(a,b) > B. F = min_k(W_k+p_ks), Φ_k = W_k+p_kQ. Finite conditions (W_k(i,j) are the values at the nodes):
(V1) W_k(i−1,j)+W_k(i+1,j) ≤ 2W_k(i,j) for 1 ≤ i < n, j ≥ 1; W_k(1,j)−W_k(0,j) ≤ h/2.
(V2) with Δ_i = W_k(i+1,n)−W_k(i,n): n(W_k(m,n)−W_k(m,n−1))+nh/2+m(Δ_i−h/2) ≥ 0 for m ∈ {i,i+1}, 0 ≤ i < n; Δ_{n−1} ≥ 0.
(V3) for every cell and every l with W_l > 0 at one of its corners there is k with W_k ≤ 0 and Φ_k ≤ Φ_l at all four corners.
(V4) W_k+p_k ≥ −|x| at all nodes with i,j ≥ 1, and W_k+p_k ≥ 0 at the corners of the diagonal cells.
(V5) for c_1 = i_1h and numbers −1 ≤ g < 0, 0 < η < Q|g|: every cell of [0,c_1]×[c_1,B] has a k with W_k+p_k ≤ η/Q+g|x| and Φ_k ≤ η+g|x| at all four corners; and Q−η ≤ (1+g)c_1/2.

**Theorem B.** If (V1)–(V5) hold, then C(Q) ≤ c_1/(1−η/(Q|g|)) in reading B.
*Proof.* **1. (a).** On the box, W_k(·,b) is for fixed b an average of two concave piecewise linear functions (V1), so W_k is concave in each variable there; at a = 0 the slope jumps from 1/2 down (V1). Let f(ξ) = W_k(ξ,B); then f' ≤ 1/2. *Beyond the box, a < b, b ≥ B:* W_k(a,b) = f(aB/b)−(1−B/b)(b−a)/2 is concave in a, and as a function of b ≥ B its second derivative is f''·(aB/b²)²+(2aB/b³)(f'−1/2) ≤ 0. At b = B, 0 < a < B, the right derivative is −1/2−(a/B)(f'(a)−1/2); on a cell i the left derivative and this number are affine in a (f' is constant there), so it is enough to compare them at the end points of the cell: this is (V2). *Diagonal, a = b ≥ B:* with κ = B/b the slope in a is κf'(B−)+(1−κ)/2 from the left and minus this number from the right; Δ_{n−1} ≥ 0 gives f'(B−) ≥ 0. At a = 0, b > B the slope is κf'(0+)+(1−κ)/2 ≤ 1/2. So each W_k is concave in a and in b, W_k+p_ks is concave in (a,s) and in (b,s), and so is F.
**2. (b).** By concavity in s it is enough that ∂_sF(z,Q−) ≥ F(z,Q)/Q. Let Φ_l(z) = min_kΦ_k(z) = F(z,Q). If W_l(z) ≤ 0, then F(z,Q) ≤ p_lQ, and the left derivative is ≥ p_l. If W_l(z) > 0 and z lies in a cell, W_l > 0 at a corner; take k from (V3): W_k(z) ≤ 0 and Φ_k(z) ≤ Φ_l(z), so k is minimal too, and we argue with k. Beyond the box W_k(z) and Φ_k(z) differ from the values at κz by the same number −(1−κ)|x| ≤ 0, so the statement at κz implies it at z. If min(a,b) ≤ 0, F = s−|x|.
**3. (TC).** For min(a,b) ≤ 0, F(z,1) = 1−|x|. In the box h = −|x| (or z = 0); |x| is affine on the cells off the diagonal, and on diagonal cells W_k+p_k ≥ 0 by (V4). Beyond the box use κz.
**4.** So U ≤ F. On the cross {min(a,b) ≤ c_1 ≤ max(a,b)} we have U(z,s) ≤ (s/Q)η+g|x|: in the box by (V5) at s = 1 and s = Q (affine in s, one k for the cell; |x| is affine on these cells); beyond the box F(z,s) = F(κz,s)−(1−κ)|x| and g ≥ −1; for min(a,b) ≤ 0, s−|x| ≤ (s/Q)η+g|x| because (1+g)|x| ≥ (1+g)c_1/2 ≥ Q−η ≥ s(1−η/Q). Now E2 with θ = −g. ∎

**Data and results.** `solveB.c` (floating point, conditions with a margin 2·10⁻⁹) produces W_k(i,j), rounded to multiples of 10⁻¹²; `verifyB.py` checks (V1)–(V5) in exact integer arithmetic.

| Q | box | n | K | c_1 | η | θ = −g | **C(Q) ≤** | md5 of the data |
|---|---|---|---|---|---|---|---|---|
| 3/2 | 9/2 | 144 | 40 | 103/32 | 0.00105 | 0.035 | **2575/784 < 3.2845** | e2cf08bc6bdc4fa4935fad20e789fd08 |
| 2 | 6 | 192 | 40 | 145/32 | 0.001715 | 0.045 | **163125/35314 < 4.6193** | e7a8639e1bf2a49e11661231c3b49262 |
| 3 | 10 | 200 | 40 | 149/20 | 0.0142 | 0.125 | **55875/7216 < 7.7433** | 45edb7e2c7ee23d26b047da27de5971b |

Commands: `solveB 3 2 4.5 144 40 1e12 w1.bin 3`, `solveB 2 1 6 192 40 1e12 w2.bin 3`, `solveB 3 1 10 200 40 1e12 w3.bin 3`; `verifyB.py w1.bin 3 2 9 2 144 40 103 -35 1050`, `verifyB.py w2.bin 2 1 6 1 192 40 145 -45 1715`, `verifyB.py w3.bin 3 1 10 1 200 40 149 -125 14200`. (The files are 7–13 MB and are not in the shared folder; the solver reproduces them in minutes.)

## 6. Reading C (two points, weights 1/2, 1/2; the intended reading): E1, E2 PROVED, E4 not reproduced

**Definition.** (MI½): V(X) ≥ ½V(X_1)+½V(X_2) if X_1, X_2 ∈ Ω, z_1, z_2 lie on one horizontal or on one vertical line, and X = ((z_1+z_2)/2, (w_1+w_2)/2, min(m_1,m_2)) ∈ Ω. V_C = mU_C(z,w/m) is the least function with (MI½) and (TC). (A jump of the weight to another point of the line is now possible only with w_2 ≤ (2Q−1)m.)

**The facts of Section 0 hold for U = U_C.** *Existence, (F0).* If V has (MI½) and (TC), take X_1 = (z,m,m), X_2 = (z,2w−m,2w−m): V(z,w,m) ≥ w h(z). Also w−m|x| has (MI½) and (TC). So the infimum of all such V is the least one, it is homogeneous and symmetric, and (F0) holds.
*(F1).* With m_1 = m_2 = 1, U(·,b,·) is midpoint concave on ℝ×[1,Q]. By (F0) it is bounded below on bounded sets, hence it is concave (Bernstein–Doetsch on every segment). So U(·,b,·) is concave in (a,s) and U(a,·,·) in (b,s).
*(F2).* X_1 = (z,s,1), X_2 = (z,2Q−s,(2Q−s)/Q), X = (z,Q,1): U(z,Q) ≥ ½U(z,s)+½((2Q−s)/Q)U(z,Q), that is, U(z,s) ≤ (s/Q)U(z,Q). As U is concave in s, U(z,s)/s is nondecreasing.
*Order.* So U_C has the properties (a), (b), (TC) of Section 5, and U_A has (MI½): U_B ≤ U_C ≤ U_A.
*(F5).* For min(a,b) ≤ 0: s−|x| = U_B ≤ U_C ≤ s−|x|. *(F3), (F4).* Same proofs; −m|x| has (MI½), because min(m_1,m_2)|x| ≤ ½m_1|x_1|+½m_2|x_2|.

**E2, E1.** In Section 1, (MI) is used only to show that F inherits it from V and G; the argument is the same for two points with weights 1/2. Section 2 uses only (F1)–(F5) and E2. So both statements are proved in the intended reading. ∎

**E4.** I have no proof of upper bounds of the printed size for reading C.

| Q | proved: C(Q) > | printed E5, lower | printed E4, upper | proved: C(Q) ≤ (from U_C ≤ U_A, Section 4) | bound for the smaller function U_B (Section 5) |
|---|---|---|---|---|---|
| 3/2 | 3.125 | 3.2181 | 3.251067 | 4.4591 | 3.2845 |
| 2 | 4.4375 | 4.5716 | 4.612177 | 6.9547 | 4.6193 |
| 3 | 7.125 | 7.5034 | 7.711651 | 12.7164 | 7.7433 |

*Lower bounds* (`lowdy.c`, integers, every operation rounded down; D(c) > 0 at a grid point c). The program starts from (F5) and U(z,s) ≥ −|x| and uses only (a), (b) and (MI½). [U(z,s) ≥ −|x| for a < b, b > 0: for s < Q use (a) with the point (b,b), s = Q, value ≥ 0, weight λ = (s−1)/(Q−1), and (a_1,b), s = 1, value ≥ −|x_1|, (1−λ)x_1 = x; for s = Q use (F2).] Commands: `lowdy 3 2 1 16 60 16 2`, `lowdy 2 1 1 16 80 16 2`, `lowdy 3 1 1 8 72 16 2` (seconds).
*Numerics, not rigorous* (`dualdy.c`, floating point): D(c) > 0 up to c ≈ 3.19 (Q = 3/2, h = 1/32), 4.55 (Q = 2, h = 1/64), 7.44 (Q = 3, h = 1/16). This is 1–4 % below the printed upper bounds and just below the printed lower bounds. The same program without the midpoint jumps (reading B) gives 3.13, 4.41, 7.13. So the printed numbers fit reading C.
*What is missing.* A certificate as in Section 5 needs one more condition, for w_2 > Qm at a second point of the line. A first version gave only C(3/2) ≤ 3.42 in floating point (`solveH.c`, `midH.h`, `closeC.py`, B = 4, n = 100, K = 200). It was not checked in exact arithmetic and no proof is written; this work was stopped at the request of the coordinator (no work on constants).

## 7. Answer to the question for the reader

*Plausible?* E1 and E2 are true. E4 and E5 are plausible for dyadic trees; E4 is false for arbitrary weights. *Shortest proofs.* E2: in the quadrant min(a,b) > c_1 replace V by min(V,G), G a shifted and scaled copy of V (Section 1). E1: concavity on three lines gives U(a,b,Q) ≤ D(b)+|D'(b−)||x| (Lemma 1), the scaling (F3) adds −t|x|, then E2 (Section 2). E4: I see no way without a finite certificate. *Known?* I did not search the literature; I do not know a published version of E1, E2 or of these numbers.
