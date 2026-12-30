Curated by Paata Ivanisvili

# Blind reconstruction A: stratified profiles (statements file `blind_statements_A.md`)

Status: complete proof, self-checked. Started 29 December 2026, 3:38 PM PT.

Read for Sections 0–7: only `targets/CHECK_BRIEF.md` and `targets/positivity-volume-smooth/blind_statements_A.md`. For Section 8 (after 4:41 PM PT): `constructor_A.md`, on the coordinator's request.

## Verdict table (final, 4:41 PM PT, 29 December 2026; written before the constructor's file was opened)

| claim | verdict | level | where |
|---|---|---|---|
| P1 (profiles of every fineness, uniform power version) | **PROVED** as stated (with a constant function ρ in property 4; c_V depends only on n) | 1 | §§0–6 |
| P2 (finite version) | **PROVED** (special case of P1) | 1 | end of §6 |
| P3 (literature) | not a mathematical claim; not checked | – | – |

No level 2 request was made; no lemma statement was received from outside.

## Log of steps
- step 0: skeleton saved.
- step 1 (plan found, level 1, before writing details):
  * Island model: x + eps*|y|^{1/2} has, for n >= 3, J > 0 at every y != 0 (choose v orthogonal to y and to the gradient), one saddle, and a compact sublevel component around 0 (= island). It is glued to x + (small) w^2/2 through a supersolution of the one-dimensional heat equation with time s = -r^2/2 (r = distance to the x-axis), because for functions of (x,r) the direction theta gives J >= phi_xx + phi_r/r = phi_xx - phi_s.
  * Ridge move: add m h^2 g(omega/h), g'' = 1 on most of the period and very negative on a thin ridge; on the ridge use v tangent to the ridge (old direction), elsewhere use v = grad omega (gain m). Phase omega constant on the gradient lines and corrected so that the first order loss vanishes. This improves the quality q to q^{1-c} on most of the volume and never below q^C.
  * Iteration: potential integral of q^{-a} s^{-b} (q = quality, s = side of the cube), stopping when q or s is too small. Gives P2 and P1 together.
- step 2 (4:10 PM PT): Sections 0–6 written, complete proof of P1 and P2 at level 1.
- self-check, Section 0 (4:23 PM PT): checked line by line, no change.
- self-check, Section 1: checked line by line; only change: c_6 ≤ 1/8 is now demanded where c_6 is chosen (it is used in 1.2(a)). Numerical test (`blind_code_A/check_model.py`, n = 3, 4·10^5 random points): min of Ĵ(ψ) found = 0.004 > 0.
- self-check, Section 2 (4:27 PM PT): every term of (2.5) recomputed by hand, checked, no change.
- self-check, Section 3 (4:29 PM PT): all exponents in (3.1), (G1)/(G2) for the three kinds of children, the volume count and Corollary 3.2 recomputed; checked, no change.
- self-check, Section 4 (4:31 PM PT): checked; one correction in the proof of 4.1(e): Y_0 must be the nearest point of the island (then the segment avoids the point 0, where ∇Φ is unbounded). Order of constants of 4.1 and 4.3 checked: no circularity.
- self-check, Section 5 (4:33 PM PT): potential, frozen cubes, rests, (5.3) and its inheritance recomputed; checked, no change.
- self-check, Section 6 (4:34 PM PT): properties 1–5 compared word by word with the statements file; cases (i)–(iv) of the claim, disjointness of the balls B_k, the choice τ = σ⁴ checked, no change.
- step 3 (4:41 PM PT): Section 7 and the final verdict table written; blind version closed (md5 b9c2e094e00920387228cbdff93bbf0b). No other file of this target was opened before.
- step 4 (4:42–4:44 PM PT): `constructor_A.md` read, Section 8 (comparison) written. Sections 0–6 were not changed after that.

## 0. Conventions, good cubes, three elementary lemmas

n ≥ 3 is fixed. C, C′, … and c, c′, … are positive constants that depend only on n (they may change from line to line); constants with an index are fixed. |D^jφ(y)| is the norm of the symmetric j-linear form D^jφ(y) (sup over unit vectors). "Cube" = closed axis-parallel cube; s_Q = side, p_Q = centre. Dyadic cubes are those of the standard dyadic grids. For ∇φ(y) ≠ 0, ν = ν_φ(y) = ∇φ/|∇φ|.

For a unit vector c with |c·ν(y)| < 1 put v_c(y) = (c−(c·ν)ν)/|c−(c·ν)ν| (a unit vector ⊥ ν) and
 H_{φ,c}(y) = D²φ(ν,ν)+D²φ(v_c,v_c). Obviously **J_φ ≥ H_{φ,c}**.

J and H are compatible with scaling: for φ̃(Y) = (φ(y₀+λ𝒪Y)−φ(y₀))/(λA) (𝒪 orthogonal, λ, A > 0) one has ∇φ̃ = A^{-1}𝒪ᵀ∇φ, D²φ̃ = (λ/A)𝒪ᵀD²φ𝒪, J_φ̃ = (λ/A)J_φ.

**Definition 0.1 (good cube).** Fix numbers K_2 = 1/(8√n), K_3 = K_4 = 1 and K_j ≥ 1 (j ≥ 5; chosen in 4.3, they depend only on n and j). Let φ be C^∞ near the cube Q, s = s_Q, p = p_Q, A = A_Q := |∇φ(p)|. (φ,Q) is *q-good* (0 < q ≤ 1) if A > 0 and
 (G1) |D^jφ| ≤ K_j A s^{1−j} on Q for all j ≥ 2;
 (G2) there is a unit vector c ⊥ ∇φ(p) with H_{φ,c} ≥ qA/s on Q.
By (G1), j = 2: |∇φ−∇φ(p)| ≤ K_2(A/s)(√n s/2) = A/16 on Q; hence 15A/16 ≤ |∇φ| ≤ 17A/16 on Q, and |c·ν| ≤ 1/15 on Q, so v_c is defined on Q.

**Lemma 0.2 (algebra).** Let M be a symmetric n×n matrix (n ≥ 3) with eigenvalues λ_1 < 0 < λ_2 ≤ … ≤ λ_n. Then for every unit vector ν: max{M(ν,ν)+M(v,v): |v| = 1, v ⊥ ν} ≥ λ_n+λ_1.
*Proof.* Let u_1, u_n be unit eigenvectors for λ_1, λ_n. Take a 3-dimensional space L containing ν, u_1, u_n and spanned by u_1, u_n and a unit vector ζ ⊥ u_1, u_n (if ν ∈ span(u_1,u_n) take for ζ any unit vector orthogonal to both). M restricted to L (as a quadratic form) is diagonal in the basis u_1, u_n, ζ, because M(u_i,ζ) = λ_i u_i·ζ = 0, with entries λ_1, λ_n, β = M(ζ,ζ) ≥ λ_2 > 0. For a unit vector w ∈ L, w ⊥ ν, let v ∈ L be the unit vector orthogonal to ν and w; then M(ν,ν)+M(v,v) = λ_1+λ_n+β−M(w,w). By the min-max principle the minimum of M(w,w) over the unit vectors w of the plane L∩ν^⊥ is at most the second smallest eigenvalue of M|_L, i.e. ≤ min(λ_n,β) ≤ β. So the maximum is ≥ λ_1+λ_n. ∎

**Lemma 0.3 (from a point to a cube).** There is C_0 = C_0(n) such that: let φ be C^∞ near a cube Q′ with centre p′ and side s′, A′ = |∇φ(p′)| > 0, |D²φ| ≤ M_2, |D³φ| ≤ M_3 on Q′, M_2√n s′ ≤ A′/8, and let c ⊥ ∇φ(p′) be a unit vector with D²φ(p′)(ν,ν)+D²φ(p′)(c,c) ≥ G. Then H_{φ,c} ≥ G−C_0(M_3s′+M_2²s′/A′) on Q′.
*Proof.* On Q′ we have |∇φ| ≥ 15A′/16, hence |ν(y)−ν(p′)| ≤ CM_2s′/A′, and, as v_c(p′) = c, |v_c(y)−c| ≤ C|ν(y)−ν(p′)| ≤ CM_2s′/A′. Replacing D²φ(y) by D²φ(p′) costs ≤ 2M_3√n s′, replacing the vectors costs ≤ CM_2·M_2s′/A′. ∎

In particular, if J_φ(p′) ≥ G we may take for c a maximiser in the definition of J_φ(p′).

## 1. The model island

Coordinates Y = (x,w,z) ∈ ℝ×ℝ×ℝ^{n−2}, y_⊥ = (w,z) ∈ ℝ^{n−1}. For a C² function ψ put Ĵ(ψ) = ψ_xx+max{D²ψ(v,v): |v| = 1, v ⊥ e_x} (this is the first order part of J_{x+εψ} as ε → 0).

*Observation.* If U(Y) = 𝒰(x,s) with the "time" s = −|y_⊥|²/2 ≤ 0, and θ is a unit vector orthogonal to e_x and to y_⊥ (it exists because n−1 ≥ 2), then U_θθ = −𝒰_s, because ∂_i∂_jU = −δ_ij𝒰_s+y_iy_j𝒰_ss for the coordinates i, j of y_⊥. Hence for ψ = w²/2−U:
 (1.1) ψ_xx+ψ_θθ = (θ·e_w)²+𝒰_s−𝒰_xx ≥ 𝒰_s−𝒰_xx.
So supersolutions 𝒰 of the heat equation 𝒰_s = 𝒰_xx are useful; they may start from 0 at s = −1 (i.e. at |y_⊥|² = 2).

**Lemma 1.1 (linear profile).** There are R ≥ 3, r_1 ∈ (0,1/2), C_1 ∈ ℝ (depending on n only) and ψ ∈ C(ℝ^n)∩C^∞(ℝ^n∖{0}) with
 ψ = w²/2 for |Y| ≥ R−1; ψ = w²/2+|Y|^{1/2}−C_1 for |Y| ≤ r_1; Ĵ(ψ) > 0 on ℝ^n∖{0}.

*Proof.* (i) Let η(s) = e^{−1/(s+1)} for s > −1, η = 0 for s ≤ −1, g(x,s) = (s+2)^{−1/2}exp(−x²/(4(s+2))) (s > −2; g_s = g_xx), and W(Y) = η(s)g(x,s), s = −|y_⊥|²/2 (W = 0 for |y_⊥|² ≥ 2). W ∈ C^∞(ℝ^n), and as a function of (x,s): W_s−W_xx = η′g ≥ 0, with > 0 for s > −1. For s ∈ (−1,0] the function η(s)(s+2)^{−1/2} is strictly increasing (its logarithmic derivative is (s+1)^{−2}−½(s+2)^{−1} ≥ 1−½), and g(x,s) < g(0,s) for x ≠ 0; so W(Y) < W(0) for Y ≠ 0. At 0: W_xx = −W(0)/4 and, for i in y_⊥, W_ii = −∂_sW = −(1−¼)W(0). So D²W(0) is negative definite and c_W := inf{(W(0)−W(Y))/|Y|²: 0 < |Y| ≤ 1} > 0.

(ii) Put V = |Y|^{1/2} = (x²−2s)^{1/4}. Then V_xx−V_s = |Y|^{−3/2}−(3/4)x²|Y|^{−7/2} ≥ ¼|Y|^{−3/2} > 0. Let M = 10/c_W, C_1 = MW(0)−1, a = C_1−V, b = MW, D = a−b = −1+M(W(0)−W)−V. Then a_s−a_xx = V_xx−V_s > 0 for Y ≠ 0, b_s−b_xx = Mη′g > 0 for s > −1. D → −1 as Y → 0, so D ≤ −1/2 for |Y| ≤ r_1, some r_1 < 1/2; for 1/2 ≤ |Y| ≤ 1 we have D ≥ −1+Mc_W/4−1 = 1/2. Fix μ ∈ C^∞(ℝ), concave, nondecreasing, μ(t) = t for t ≤ −1/2 and μ(t) = 0 for t ≥ 1/2 (so 0 ≤ μ′ ≤ 1). Define U = b+μ(D) for |Y| ≤ 1 and U = b for |Y| ≥ 1/2; the two definitions agree on 1/2 ≤ |Y| ≤ 1; U = a for |Y| ≤ r_1. U is a function of (x,s), smooth for Y ≠ 0, and for 0 < |Y| ≤ 1 (there s ≥ −1/2)
 U_s = (1−μ′)b_s+μ′a_s, U_xx = (1−μ′)b_xx+μ′a_xx+μ″D_x² ≤ (1−μ′)b_xx+μ′a_xx,
so U_s−U_xx ≥ (1−μ′)(b_s−b_xx)+μ′(a_s−a_xx) > 0. Hence U_s−U_xx > 0 at every Y ≠ 0 with s > −1.

(iii) On the support of W we have 1 ≤ s+2 ≤ 2, so all derivatives of W of order ≤ 2 are ≤ C(1+x²)e^{−x²/8}. Let ζ ∈ C^∞(ℝ) be a cutoff, ζ = 1 for |x| ≤ X_0, ζ = 0 for |x| ≥ X_0+1, |ζ′|, |ζ″| ≤ C, and U_1 = ζ(x)U. Choose X_0 ≥ 1 so large that |D²U_1| ≤ 1/4 on |x| ≥ X_0 (there U = MW). Put ψ = w²/2−U_1, R = X_0+4. U_1 vanishes for |y_⊥|² ≥ 2 and for |x| ≥ X_0+1, hence for |Y| ≥ R−1. For Y ≠ 0:
 – |x| ≥ X_0: with v = e_w, ψ_xx+ψ_ww ≥ 1−2/4 > 0;
 – |x| < X_0, |y_⊥|² < 2: U_1 = U near Y, so (1.1) gives ψ_xx+ψ_θθ ≥ U_s−U_xx > 0;
 – |x| < X_0, |y_⊥|² ≥ 2: U_1 vanishes at Y with all derivatives, ψ_xx+ψ_ww = 1. ∎

From now on ψ, R, r_1 are fixed. For ε ∈ (0,1] let F_ε = x+εψ, κ = ε²/4, p_ε = −κe_x. For |Y| ≤ r_1: F_ε = F_ε(0)+x+ε|Y|^{1/2}+εw²/2. Outside B(0,R−1): F_ε = x+εw²/2.

**Lemma 1.2 (the island, stable form).** There are numbers ε_0, c_3, c_4, c_6 ∈ (0,1), r_3 ∈ (0,1/100) depending only on n such that the following holds for 0 < ε ≤ ε_0 and every E ∈ C^∞ near B̄(0,R) with E(0) = 0, |∇E| ≤ c_3, |D²E| ≤ c_3ε on B̄(0,R). Put Φ = F_ε+E, L = F_ε(0)+κ/2, I = {|Y| ≤ κ/2: Φ(Y) ≤ L}.
(a) I = {te: |e| = 1, 0 ≤ t ≤ t_I(e)} with t_I ∈ C^∞(S^{n−1}), κ/32 < t_I < (1−c_6)κ/2; e·∇Φ(te) ≥ 0.3 for κ/64 ≤ t ≤ κ/2; Φ < L in the interior of I and Φ > L on B̄(0,κ/2)∖I.
(b) Φ has exactly one critical point p in B̄(0,R)∖B(0,κ/64), and |p−p_ε| ≤ r_3κ/2. On B(p,r_3κ): D²Φ has one eigenvalue in [−0.55/κ,−0.45/κ] and n−1 eigenvalues in [0.95/κ,1.05/κ]; 0.4|Y−p|/κ ≤ |∇Φ(Y)| ≤ 1.1|Y−p|/κ; and J_Φ ≥ 0.4/κ for Y ≠ p.
(c) |∇Φ| ≥ c_6 on B̄(0,R)∖(B(0,κ/64)∪B(p,r_3κ)).
(d) J_Φ ≥ c_4ε on B̄(0,R)∖{0,p}.

*Proof.* (d), region |Y| < r_1. With e = Y/|Y|: D²(ε|Y|^{1/2}) = (ε/2)|Y|^{−3/2}(Id−(3/2)e⊗e). For *any* unit vector ν choose a unit vector v ⊥ ν, e (n ≥ 3). Since D²(w²/2) ≥ 0,
 (1.2) D²F_ε(ν,ν)+D²F_ε(v,v) ≥ (ε/2)|Y|^{−3/2}(1−(3/2)(e·ν)²+1) ≥ (ε/4)|Y|^{−3/2} ≥ ε/4.
Subtracting 2|D²E| ≤ 2c_3ε leaves ≥ ε/8 (c_3 ≤ 1/16).
(d), region r_1 ≤ |Y| ≤ R. By continuity Ĵ(ψ) ≥ c_1 > 0 and |∇ψ|, |D²ψ| ≤ C there. So |∇Φ−e_x| ≤ Cε+c_3. Let v_0 ⊥ e_x be a maximiser in Ĵ(ψ)(Y), ν = ∇Φ/|∇Φ|, v = normalised projection of v_0 to ν^⊥; |ν−e_x|+|v−v_0| ≤ C(ε+c_3), and D²Φ(ν,ν)+D²Φ(v,v) ≥ εc_1−Cε(ε_0+c_3)−2c_3ε ≥ εc_1/2 if ε_0 and c_3 are small.

(c) Let G(Z) = e_x+|Z|^{−3/2}Z. G(Z) = 0 only if |Z| = 1, Z = −e_x, and |G| → 1 at infinity. As ε/2 = κ^{1/2}: ∇(x+ε|Y|^{1/2}) = G(Y/κ), and D²(x+ε|Y|^{1/2}) = κ^{−1}M(Y/κ), M(Z) = |Z|^{−3/2}(Id−(3/2)e⊗e), M_0 := M(−e_x) = diag(−½,1,…,1). Fix r_3 ∈ (0,1/100) with |M(Z)−M_0| ≤ 1/100 for |Z+e_x| ≤ 2r_3, and let 2c_6 ≤ 1/4 be a lower bound of |G| on {|Z| ≥ 1/64, |Z+e_x| ≥ r_3/2}. For κ/64 ≤ |Y| ≤ r_1, ∇F_ε = G(Y/κ)+εwe_w; the w-component of G(Y/κ) is a positive multiple of w, so |∇F_ε| ≥ |G(Y/κ)|. For |Y| ≥ r_1, |∇F_ε| ≥ 1−Cε ≥ 3/4. Hence, if c_3 ≤ c_6, |∇Φ| ≥ c_6 on B̄(0,R)∖(B(0,κ/64)∪B(p_ε,r_3κ/2)). With (b) this is (c).

(b) Let ε_0 be so small that 2κ ≤ r_1 and 2εκ ≤ 1/100. On B(p_ε,2r_3κ): |D²Φ−κ^{−1}M_0| ≤ κ^{−1}/100+2ε ≤ 1/(50κ). The map T(Y) = Y−κM_0^{−1}∇Φ(Y) has |DT| = |κM_0^{−1}(κ^{−1}M_0−D²Φ)| ≤ 2/50 there (|M_0^{−1}| = 2), and |T(p_ε)−p_ε| = κ|M_0^{−1}∇E(p_ε)| ≤ 2c_3κ. If c_3 ≤ r_3/8, T maps B̄(p_ε,r_3κ/2) into itself; so there is exactly one critical point p in B(p_ε,2r_3κ), and |p−p_ε| ≤ r_3κ/2. On B(p,r_3κ) ⊂ B(p_ε,2r_3κ) the eigenvalue statement is Weyl's inequality; ∇Φ(Y) = κ^{−1}M_0(Y−p)+O(|Y−p|/(50κ)) gives the bounds of |∇Φ|; Lemma 0.2 gives J_Φ ≥ (0.98−0.52)/κ. By (c) there is no other critical point.

(a) For κ/64 ≤ |Y| ≤ κ/2: e·∇F_ε ≥ −1+(ε/2)|Y|^{−1/2} = −1+(κ/|Y|)^{1/2} ≥ √2−1, so e·∇Φ ≥ 0.3 (c_3 ≤ 0.1). For |Y| ≤ κ/32: Φ−F_ε(0) ≤ |Y|(1+ε+c_3)+2κ^{1/2}|Y|^{1/2} ≤ κ/16+0.36κ < κ/2. For (1−c_6)κ/2 ≤ |Y| ≤ κ/2 (c_6 ≤ 1/8): Φ−F_ε(0) ≥ −κ/2+2κ^{1/2}(7κ/16)^{1/2}−c_3κ/2 > κ/2. So t ↦ Φ(te) crosses the level L exactly once on [0,κ/2], and the implicit function theorem gives (a). ∎

**Smoothing inside the island.** Let k_1 ∈ C^∞(ℝ^n) be radial, k_1(Z) = |Z|^{1/2} for |Z| ≥ 1/128 and 0 ≤ k_1 ≤ 128^{−1/2} for |Z| ≤ 1/128. Let F̃_ε = F_ε for |Y| ≥ κ/128 and F̃_ε = F_ε(0)+x+εκ^{1/2}k_1(Y/κ)+εw²/2 for |Y| ≤ r_1. Then F̃_ε ∈ C^∞(ℝ^n), and Φ̃ = F̃_ε+E satisfies Φ̃ < L in int I (for |Y| ≤ κ/32 by the same estimate as in (a)). Φ̃ = Φ outside B(0,κ/128).

## 2. The ridge lemma

**2.1 Setting.** P is a closed cube of side ℓ ≤ 1 (any position of its sides with respect to the vectors e_i below), its centre is translated to 0. φ_0 is C^∞ near P,
 |∇φ_0(0)| = 1, |D²φ_0| ≤ 1/(4√n), |D³φ_0| ≤ 2 on P.
Hence |∇φ_0−∇φ_0(0)| ≤ ℓ/8, α_0 := |∇φ_0| ∈ [7/8,9/8]; ν_0 = ∇φ_0/α_0. Let v: P → S^{n−1}, v ⊥ ∇φ_0, |v(y)−v(0)| ≤ 4|y|, and suppose with 0 < q ≤ 1
 H := D²φ_0(ν_0,ν_0)+D²φ_0(v,v) ≥ q on P.
Put e_1 = ∇φ_0(0), e_2 = v(0), let e_3 be any unit vector ⊥ e_1, e_2; complete to an orthonormal basis. B = D²φ_0(0), B_ik = B(e_i,e_k), b_0 = |B_23|.

*Phase.* ω(y) = y·e_3+½C_ω(y,y), where the symmetric matrix C_ω has the entries C_1k = C_k1 = −B_3k (1 ≤ k ≤ n), C_22 = −B_13, all others 0. So ∇ω = e_3+C_ωy, |C_ω| ≤ C and
 (2.1) |∇ω·∇φ_0| ≤ C|y|², because ∇φ_0 = e_1+By+O(|y|²) and the linear part of the product is (C_ωe_1+Be_3)·y = 0;
 (2.2) Λ := C_ω(ν_0,ν_0)+C_ω(v,v)+(2/α_0)D²φ_0(ν_0,∇ω) satisfies |Λ(y)| ≤ C|y|, because Λ is Lipschitz and Λ(0) = C_11+C_22+2B_13 = −B_13−B_13+2B_13 = 0.

*Profile.* Let ϑ ∈ C_c^∞((−1,1)) be even, ≥ 0, nonincreasing on [0,1], ∫ϑ = 1; for δ ∈ (0,1/8] let g″(t) = 1−Σ_{k∈ℤ}δ^{−1}ϑ((t−k)/δ), g(0) = g′(0) = 0. As ∫_0^1g″ = 0 and g″ is even, g′ is odd and 1-periodic, g is even and 1-periodic. On [0,1/2]: g′(t) = t−∫_0^{t/δ}ϑ ∈ [−1/2,δ]. Thus
 (2.3) g″ = 1 where dist(t,ℤ) ≥ δ; g″ ≥ −C/δ; |g′| ≤ 1/2; |g(t)| ≤ ½dist(t,ℤ) ≤ 1/4; |g^{(j)}| ≤ C_jδ^{1−j} (j ≥ 2); g(t) = ½(t−k−½)²−g_0 for k+δ ≤ t ≤ k+1−δ, with a constant g_0 ∈ [1/16,1/8].

*Cutoff.* T := 12. For m ≥ 4T, η ∈ (0,1/8]: X = 2Tχ_1+(m−2T)χ_2 with χ_1, χ_2 ∈ C_c^∞(int P;[0,1]), χ_1 = 1 on (1−η)P, χ_2 = 1 on (1−2η)P, {χ_2 > 0} = interior of (1−η)P, |D^jχ_i| ≤ C_j(ηℓ)^{−j} ((1−η)P = concentric cube of side (1−η)ℓ). Then 0 ≤ X ≤ m, X = m on (1−2η)P, and
 (2.4) |D^jX| ≤ C_jm(ηℓ)^{−j}; at points where X ≤ 2T even |D^jX| ≤ C_j(ηℓ)^{−j} (j ≥ 1).
Indeed χ_2 > 0 implies χ_1 = 1 and X > 2T; so X ≤ 2T implies χ_2 = 0, and all derivatives of χ_2 vanish at the zeros of χ_2.

Put **Ψ = h²g(ω/h)X, φ_1 = φ_0+Ψ** (h > 0).

**Lemma 2.1 (ridge lemma).** There are c_7 ∈ (0,1), C_7 ≥ 1 (depending on n) and C_j (depending on n, j) such that, if ℓ ≤ c_7, m ≥ 48, δ, η ∈ (0,1/8] and
 (R1) mh ≤ c_7ηℓ,
 (R2) C_7[ℓ²+b_0ℓ+mℓ⁴/δ+m³h²/δ+(mh)²/(ηℓ)+h²/(ηℓ)²+mδh²/(ηℓ)²] ≤ q/2,
then:
(a) Ψ has compact support in int P, |∇Ψ| ≤ C_7mh ≤ 1/8, |D^jΨ| ≤ C_jmh(δh)^{1−j} on P for all j ≥ 1;
(b) J_{φ_1} ≥ q/2 on P;
(c) J_{φ_1} ≥ X/4 at all points with X ≥ T and dist(ω/h,ℤ) ≥ δ. At points with X = m and dist(ω/h,ℤ) ≥ δ: Ψ = (m/2)(ω−(k+½)h)²−mh²g_0, k = ⌊ω/h⌋.

*Proof.* All O(·) and C depend only on n. By (R1), h ≤ mh ≤ c_7ηℓ ≤ ηℓ ≤ 1.

(a) ω is a quadratic polynomial with bounded coefficients, so |D^i[g(ω/h)]| ≤ C_ih^{−i}δ^{1−i} for i ≥ 1. In D^jΨ = h²ΣD^i[g(ω/h)]·D^{j−i}X the terms i ≥ 1 are ≤ C_jh²h^{−i}δ^{1−i}m(ηℓ)^{i−j} ≤ C_jmh^{2−j}δ^{1−i} ≤ C_jmh(δh)^{1−j}, the term i = 0 is ≤ C_jh²m(ηℓ)^{−j} ≤ C_jmh^{2−j}. For j = 1 this gives |∇Ψ| ≤ C_7mh ≤ C_7c_7 ≤ 1/8.

(b), (c). Fix y ∈ P and write a = ν_0(y), v = v(y), B_y = D²φ_0(y), N = ∇φ_1(y) = α_0a+∇Ψ, ν′ = N/|N|. We have
 ∇Ψ = hg′X∇ω+h²g∇X = O(mh),
 D²Ψ = g″X∇ω⊗∇ω+hg′XC_ω+hg′(∇ω⊗∇X+∇X⊗∇ω)+h²gD²X,
 ν′ = a+α_0^{−1}(∇Ψ)_{⊥a}+O((mh)²), v·ν′ = α_0^{−1}v·∇Ψ+O((mh)²) = O(mh) (as v ⊥ a),
 ∇ω·a = O(ℓ²) by (2.1), ∇ω·v = O(ℓ) (as ∇ω(0)·v(0) = e_3·e_2 = 0), ∇ω·ν′ = O(ℓ²+mh).
Let f be the normalised projection of ∇ω to ν′^⊥; f = e_3+O(ℓ+mh) and ∇ω ∈ span(ν′,f).

*Region R2 = {X ≥ T, dist(ω/h,ℤ) ≥ δ}.* Here g″ = 1 and (∇ω·ν′)²+(∇ω·f)² = |∇ω|² ≥ 3/4 (c_7 small). So
 D²φ_1(ν′,ν′)+D²φ_1(f,f) ≥ (3/4)X−2|B_y|−ChX−Ch|∇X|−Ch²|g||D²X|.
2|B_y| ≤ 1, ChX ≤ X/8; if X ≤ 2T then h|∇X| ≤ Ch/(ηℓ) ≤ Cc_7, if X > 2T then h|∇X| ≤ Cmh/(ηℓ) ≤ Cc_7; h²|D²X| ≤ Cmh²/(ηℓ)² ≤ Cc_7². With c_7 small the right side is ≥ (5/8)X−2 ≥ X/4, since X ≥ 12. This is the first part of (c); the second part is (2.3).

*Region R1 = {X ≤ 2T}∪{dist(ω/h,ℤ) ≤ 2δ}.* By (2.3), (2.4), in both cases
 |g||D^jX| ≤ C(1+mδ)(ηℓ)^{−j} (j = 1,2), and always |∇X| ≤ Cm/(ηℓ).
Let v″ = v−(v·ν′)ν′−(v·f)f and v′ = v″/|v″|: a unit vector orthogonal to ν′ **and to ∇ω**. Here v·f = O(ℓ+(mh)²) and |v″|² = 1−(v·ν′)²−(v·f)² = 1+O((mh)²+ℓ²). Since B_y(v,ν′) = B_y(v,a)+O(mh) and B_y(v,f) = B_23+O(ℓ+mh):
 B_y(v′,v′) = B_y(v,v)−2(v·ν′)B_y(v,a)+O((mh)²+ℓ²+ℓb_0),
 B_y(ν′,ν′) = B_y(a,a)+2B_y(a,ν′−a)+O((mh)²).
Let Π be the projection to {a,v}^⊥. Then ν′−a−(v·ν′)v = α_0^{−1}Π∇Ψ+O((mh)²) and Π∇ω = ∇ω+O(ℓ). Adding the two lines,
 B_y(ν′,ν′)+B_y(v′,v′) = H(y)+(2hg′X/α_0)B_y(a,∇ω)+O(h²|g||∇X|+(mh)²+ℓ²+ℓb_0).
Next, because v′ ⊥ ∇ω,
 D²Ψ(ν′,ν′)+D²Ψ(v′,v′) = g″X(∇ω·ν′)²+hg′X[C_ω(a,a)+C_ω(v,v)]+O(mh(mh+ℓ)+h|∇ω·ν′||∇X|+h²|g||D²X|),
and g″X(∇ω·ν′)² ≥ −C(m/δ)(ℓ⁴+(mh)²). The first order terms add up to hg′XΛ(y) = O(mhℓ) by (2.2). Altogether
 (2.5) D²φ_1(ν′,ν′)+D²φ_1(v′,v′) ≥ q−C[ℓ²+b_0ℓ+(mh)²+(m/δ)(ℓ⁴+m²h²)+(ℓ²+mh)mh/(ηℓ)+h²(1+mδ)/(ηℓ)²].
As (mh)² ≤ (mh)²/(ηℓ) and ℓ²mh/(ηℓ) ≤ ℓ², the bracket is at most 3 times the bracket of (R2); so for C_7 large the right side is ≥ q/2, i.e. J_{φ_1} ≥ q/2 on R1.

Finally P = R1∪R2 and on R2 J_{φ_1} ≥ X/4 ≥ 3 ≥ q/2. This proves (b). ∎

*Remark (why this works).* The oscillation Ψ has second derivative ≈ +m in the direction e_3 except on thin ridges where it is ≈ −m/δ. On the ridges the direction e_3 is not used; the old direction v, turned to be tangent to the ridge, is used. The losses are of second order because (2.1), (2.2) remove all first order terms and because |g| ≤ δ on the ridges makes the cutoff harmless there.

## 3. Improvement of a low quality

**Lemma 3.1 (improvement).** There is q_* ∈ (0,1/e) depending only on n such that the following holds, provided the K_j, j ≥ 5, are ≥ the constants C_j of Lemma 2.1(a). Let Q be a dyadic cube, s = s_Q, (φ,Q) q-good, 0 < q ≤ q_*. There are φ̃ ∈ C^∞ near Q with φ̃−φ compactly supported in int Q, and a finite partition of Q into dyadic cubes Q′ (disjoint interiors, union Q), s_{Q′} ≤ s/2, such that
(a) every (φ̃,Q′) is q′-good with some q′ = q′(Q′) ≥ q⁶, and s_{Q′} ≥ q⁵s;
(b) the cubes Q′ with q′ < q^{127/128} have total volume ≤ q^{1/128}|Q|;
(c) A_Q/2 ≤ |∇φ̃| ≤ 2A_Q on Q.

*Proof.* By scaling and translation s = 1, A_Q = 1, p_Q = 0 ("dyadic" then means: from the dyadic subdivision of Q). c_8, c_9, … are small constants depending on n; q_* is chosen at the end, small in terms of them. Let c be the vector of (G2), v = v_c, H = H_{φ,c} ≥ q on Q. As |D²φ| ≤ K_2, |∇φ| ∈ [15/16,17/16], the fields ν and v are Lipschitz with constant ≤ 4. For p ∈ Q let φ_0(y) = (φ(p+y)−φ(p))/|∇φ(p)|. Then |D²φ_0| ≤ (16/15)K_2 ≤ 1/(4√n), |D³φ_0| ≤ 2, and H_{φ_0} ≥ 16q/17. So 2.1 applies to every cube P ⊂ Q with centre p, with 16q/17 instead of q.

*Step 1.* Divide Q into dyadic cubes P* of side ℓ* ∈ (½,1]·c_8q^{13/64}, centre p*. Let b* be the maximum of |D²φ(p*)(v(p*),w)| over the unit vectors w ⊥ ν(p*), v(p*).

*Case 1: b* ≥ q^{13/64}.* On P* we keep φ̃ = φ. Let w be a maximiser with D²φ(p*)(v(p*),w) = b*, ŵ(y) the normalised projection of w to {ν(y),v(y)}^⊥, ϑ = q^{13/64}, ṽ = (v+ϑŵ)/√(1+ϑ²) ⊥ ν. On P*, D²φ(v,ŵ) ≥ b*−Cℓ* ≥ ϑ/2 (c_8 small), so
 D²φ(ṽ,ṽ)−D²φ(v,v) = [2ϑD²φ(v,ŵ)+ϑ²(D²φ(ŵ,ŵ)−D²φ(v,v))]/(1+ϑ²) ≥ (ϑ²−2K_2ϑ²)/2 ≥ ϑ²/4,
hence J_φ ≥ H+ϑ²/4 ≥ G := q^{26/64}/4 on P*. Divide P* into dyadic cubes Q′ of side s′ ∈ (½,1]·c_9q^{26/64}. By Lemma 0.3 (M_2 = K_2, M_3 = 1, c a maximiser for J_φ(p′)) (G2) holds on Q′ with H ≥ G−Cs′ ≥ G/2 (c_9 small). (G1) holds since |D^jφ| ≤ K_j ≤ K_jA′s′^{1−j}. So (φ,Q′) is q′-good with q′ = (G/2)s′/A′ ≥ c·q^{52/64} ≥ q^{127/128}.

*Case 2: b* < q^{13/64}.* Divide P* into dyadic cubes P of side ℓ ∈ (½,1]·q^{52/64}. Let p be the centre of P, φ_0 as above, e_1 = ν(p), e_2 = v(p), e_3 any unit vector ⊥ e_1, e_2. Then b_0 ≤ C(b*+ℓ*) ≤ Cq^{13/64}. Put
 (3.1) m = q^{−24/64}, h = q^{86/64}, δ = q^{28/64}, η = ζ = q^{1/64}.
(R1): mh = q^{62/64}, ηℓ ≥ ½q^{53/64}. (R2): divided by q, the seven terms are ≤ C times the powers of q with exponents (in units 1/64)
 ℓ²: 40; b_0ℓ: 1; mℓ⁴/δ: 92; m³h²/δ: 8; (mh)²/(ηℓ): 7; h²/(ηℓ)²: 2; mδh²/(ηℓ)²: 6.
All are positive; so (R1), (R2) (with 16q/17), m ≥ 48, δ, η ≤ 1/8, ℓ ≤ c_7 hold for q ≤ q_*. Take φ_1 = φ_0+Ψ from §2 and φ̃(p+y) = φ(p)+|∇φ(p)|φ_1(y) on P. We get |∇φ_1| ∈ [3/4,5/4], |∇φ̃| ∈ [0.7,1.4], J_{φ_1} ≥ (8/17)q ≥ 0.4q on P.
*Good subcubes of P.* Let 𝒢 be the set of the dyadic cubes Q′ ⊂ (1−2η)P of side s_g ∈ (½,1]·c_10ζh with dist(ω/h,ℤ) ≥ ζ/2 on Q′. Since ζ/2 ≥ δ, on Q′ we have φ_1 = φ_0+(m/2)(ω−(k+½)h)²+const (k constant on Q′, as Q′ is connected). Because (ω−const)² is a polynomial of degree 4 with |ω−(k+½)h| ≤ h/2: |D²φ_1| ≤ 3m, |D³φ_1|, |D⁴φ_1| ≤ Cm, D^jφ_1 = D^jφ_0 for j ≥ 5. By Lemma 2.1(c), J_{φ_1} ≥ m/4. Lemma 0.3 (M_2 = 3m, M_3 = Cm, A′ ≥ 3/4) gives (G2) with H ≥ m/4−C(ms_g+m²s_g) ≥ m/8, because ms_g ≤ mh is as small as we like. (G1): for j = 2, 3, 4, C m ≤ K_jA′s_g^{1−j} because Cms_g ≤ K_j·3/4; for j ≥ 5, |D^jφ_0| ≤ (16/15)K_j ≤ K_jA′s_g^{1−j}. So Q′ is q′-good for φ_1 (hence for φ̃: goodness is invariant under multiplication of φ by constants) with
 q′ = (m/8)s_g/A′ ≥ c·mζh = c·q^{(−24+1+86)/64} = c·q^{63/64} ≥ q^{127/128}.

*Remaining subcubes.* Every other dyadic cube of side s_g in P is divided into dyadic cubes Q′ of side s_b ∈ (½,1]·c_11qσ², σ := δh = q^{114/64}. On P, by Lemma 2.1(a), |D^jφ_1| ≤ 2K_j+C_jmhσ^{1−j} ≤ (2K_jσ^{j−1}+C_j)σ^{1−j}. With M_2 = C/σ, M_3 = C/σ², Lemma 0.3 gives (G2) with H ≥ 0.4q−Cs_bσ^{−2} ≥ 0.2q (c_11 small). (G1): (s_b/σ)^{j−1}(2K_jσ^{j−1}+C_j) ≤ (3/4)K_j, for j = 2, 3, 4 because s_b/σ is small, for j ≥ 5 because C_j ≤ K_j and s_b/σ ≤ 1/2. So Q′ is q′-good with q′ = 0.2qs_b/A′ ≥ c·q²σ² = c·q^{2+228/64} ≥ q⁶; s_b ≥ c·q^{1+228/64} ≥ q⁵; also s_g ≥ q⁵ and the cubes of Case 1 have side ≥ q⁵.

*Volume.* Let Q″ ⊂ P be a dyadic cube of side s_g that is not in 𝒢. Either Q″ ⊄ (1−2η)P, then Q″ ⊂ P∖int(1−3η)P (s_g ≤ ηℓ/2), a set of volume ≤ 3nη|P|; or dist(ω/h,ℤ) < ζ/2 at some point of Q″, then dist(ω/h,ℤ) < ζ/2+2√n s_g/h ≤ ζ on Q″ (c_10 small). On a line parallel to e_3, ∂_3ω ∈ [1/2,2] on P; the line meets P in a segment of length ≤ √nℓ, so ω/h runs through an interval of length ≤ 2√nℓ/h, which meets at most 2√nℓ/h+2 of the intervals (k−ζ,k+ζ), and each of these corresponds to a length ≤ 4ζh. Hence |{y ∈ P: dist(ω/h,ℤ) < ζ}| ≤ C(ℓ/h+1)ζh·ℓ^{n−1} ≤ Cζ|P|. So the remaining subcubes have total volume ≤ C(η+ζ)|P| ≤ q^{1/128}|P|.

Summing over all P and P* gives (a), (b), (c). ∎

**Corollary 3.2.** Let 0 < a ≤ 1/1536, b = a/2560, and for a q-good cube put w(Q,q) = |Q|q^{−a}s_Q^{−b}. If q_* is small enough (depending only on n, not on a), then in Lemma 3.1
 Σ_{Q′}w(Q′,q′) ≤ (1−a/1024)w(Q,q).
*Proof.* Let f ≤ q^{1/128} be the volume fraction of the cubes with q′ < q^{127/128}, t = a·log(1/q) ≥ a. Since s_{Q′}^{−b} ≤ q^{−5b}s^{−b} and 5b = a/512, the quotient of the two sides is at most
 (1−f)q^{a−127a/128−a/512}+f·q^{a−6a−a/512} ≤ (1−f)e^{−3t/512}+f·e^{6t}.
If t ≤ 1: e^{−3t/512} ≤ 1−3t/1024 and e^{6t} ≤ 1+6e⁶t, so the quotient is ≤ 1−3t/1024+f(6e⁶+1)t ≤ 1−t/1024 when q_*^{1/128}(6e⁶+1) ≤ 2/1024. If t > 1: f·e^{6t} ≤ q^{1/128−6a} ≤ q_*^{1/256}, and the quotient is ≤ e^{−3/512}+q_*^{1/256} ≤ 1−1/1024 for q_* small. ∎

## 4. Creation of an island in a cube of quality ≥ q_*

From now on q_* is fixed (Lemma 3.1, Corollary 3.2); it depends only on n. So constants may depend on q_*.

**Lemma 4.1 (island move).** There are c_I, c_15, r_I ∈ (0,1) depending on n and C′_j depending on n, j such that: let Q be dyadic, s = s_Q, A = A_Q, (φ,Q) q-good with q ≥ q_*. There are φ̃ ∈ C^∞ near Q with φ̃−φ compactly supported in int Q, a compact set I ⊂ int Q, a number ℓ_I and a point p_I ∈ int Q∖I with:
(a) I is star-shaped with C^∞ boundary (a similar copy of the set of Lemma 1.2(a)), |I| ≥ c_I|Q|, φ̃ = ℓ_I and ∇φ̃ ≠ 0 on ∂I, φ̃ < ℓ_I in int I, φ̃ > ℓ_I outside I near I;
(b) p_I is the only critical point of φ̃ in Q∖I; B(p_I,r_Is) ⊂ Q∖I. Let Λ be the largest eigenvalue of D²φ̃(p_I); then c_15A/s ≤ Λ ≤ A/(c_15s), one eigenvalue of D²φ̃(p_I) lies in [−0.6Λ,−0.4Λ], the others in [0.9Λ,Λ]; on B(p_I,r_Is): 0.3Λ|y−p_I| ≤ |∇φ̃(y)| ≤ 1.2Λ|y−p_I|, and J_φ̃(y) ≥ 0.3Λ for y ≠ p_I;
(c) |D^jφ̃| ≤ (K_j+C′_j)As^{1−j} on Q (j ≥ 2), |∇φ̃| ≤ A/c_15 on Q; |∇φ̃(y)| ≥ c_15A·min(1,|y−p_I|/s) for y ∈ Q∖I and for y ∈ I with dist(y,∂I) ≤ r_Is;
(d) J_φ̃ ≥ c_15A/s on Q∖(I∪{p_I});
(e) |{y ∈ Q∖I: dist(y,I∪{p_I}) < τs}| ≤ τ|Q|/c_15 for all τ > 0.

*Proof.* Let s = 1, A = 1, p_Q = 0; so |∇φ(0)| = 1. Let P = ℓQ (centre 0), φ_0 = φ, v = v_c with c from (G2), H ≥ q_*. We use §2 on P with b_0 ≤ 1, δ = η = 1/8 and the following parameters, chosen in this order (all depend only on n):
 – m ≥ 48 so large that 2C_E/m ≤ c_3/4, where C_E = C_E(n) is the constant in (4.2) below;
 – ℓ = c_13q_* with c_13 so small that ℓ ≤ c_7, C_Eℓ² ≤ c_3/4 and C_7(ℓ²+ℓ+8mℓ⁴) ≤ q_*/4;
 – ξ = c_14q_*^{3/2} and h = ξ/m, with c_14 so small that ξ ≤ c_7ℓ/8, C_7[8mξ²+8ξ²/ℓ+64ξ²/(mℓ)²+8ξ²/(mℓ²)] ≤ q_*/4, and with ε := ξ/(16R): ε ≤ ε_0, 2C_Eε ≤ c_3/4.
As mh = ξ, (R1) and (R2) hold with q = q_*. Let φ_1 = φ+Ψ. By Lemma 2.1, J_{φ_1} ≥ q_*/2 and 3/4 ≤ |∇φ_1| ≤ 5/4 on P.

Let y_c = (h/2)e_3. Since the entry C_33 of C_ω is 0, ω(y_c) = h/2. In B(y_c,h/8), |ω−h/2| ≤ (5/4)(h/8), so dist(ω/h,ℤ) ≥ 1/2−5/32 ≥ 1/8, and the ball lies in (1−2η)P; so there
 (4.1) φ_1 = φ+(m/2)(ω−h/2)²−mh²g_0, in particular ∇φ_1(y_c) = ∇φ(y_c).
Let A_1 = |∇φ(y_c)| ∈ [7/8,9/8], a_1 = ∇φ(y_c)/A_1, and write ∇ω(y_c) = g_1a_1+g_3a_3 with a unit vector a_3 ⊥ a_1, g_3 > 0. By (2.1) |g_1| ≤ Cℓ², so g_3 ∈ [3/4,9/8]. Put
 λ = εA_1/(mg_3²) ∈ [ε/(2m),2ε/m]; then Rλ ≤ 2Rε/m = h/8.
Let 𝒪 be orthogonal with 𝒪e_x = a_1, 𝒪e_w = a_3 and define E on B̄(0,R) by
 φ_1(y_c+λ𝒪Y) = φ_1(y_c)+λA_1[x+εw²/2+E(Y)].
Then E(0) = 0, ∇E(0) = 0. The contribution of φ to E is (λA_1)^{−1}[φ(y_c+λ𝒪Y)−φ(y_c)−λ∇φ(y_c)·𝒪Y], its second derivatives are ≤ λ|D²φ|/A_1 ≤ λ. Since ω−h/2 = λ(g_1x+g_3w+(λ/2)C_ω(𝒪Y,𝒪Y)), the contribution of (m/2)(ω−h/2)² minus εw²/2 is
 (ε/(2g_3²)){[g_3w+g_1x+(λ/2)C_ω(𝒪Y,𝒪Y)]²−g_3²w²},
a polynomial of degree ≤ 4 whose coefficients are ≤ Cε(|g_1|+λ). Hence
 (4.2) |∇E|, |D²E| ≤ C_E(λ+εℓ²+ελ) ≤ C_Eε(2/m+ℓ²+2ε) ≤ c_3ε on B̄(0,R).
So Lemma 1.2 applies to Φ = F_ε+E. Define
 φ̃(y_c+λ𝒪Y) = φ_1(y_c)+λA_1[F̃_ε(Y)+E(Y)] for |Y| ≤ R, φ̃ = φ_1 on the rest of P, φ̃ = φ on Q∖P.
As F̃_ε = x+εw²/2 for |Y| ≥ R−1, φ̃ is C^∞ near Q, φ̃−φ has compact support in int P ⊂ int Q.

Let 𝒮(Y) = y_c+λ𝒪Y, I = 𝒮(I_Y), p_I = 𝒮(p_Y), ℓ_I = φ_1(y_c)+λA_1L, where I_Y, p_Y, L are the island, the critical point and the level of Lemma 1.2. All of λ, ε, κ, A_1 lie between positive constants depending on n.

(a) is Lemma 1.2(a) and the remark on the smoothing; |I| ≥ λ^n|B(0,κ/64)|.
(b) On 𝒮(B(p_Y,r_3κ)): D²φ̃ = (A_1/λ)𝒪D²Φ𝒪ᵀ, ∇φ̃ = A_1𝒪∇Φ, J_φ̃ = (A_1/λ)J_Φ, and Lemma 1.2(b) gives everything, with Λ ∈ [0.95,1.05]·A_1/(λκ) (0.45/1.05 ≥ 0.4, 0.55/0.95 ≤ 0.6, 0.95/1.05 ≥ 0.9, 0.4/1.05 ≥ 0.3, 1.1/0.95 ≤ 1.2). This ball does not meet I, because |p_Y| ≥ (1−r_3)κ and I_Y ⊂ B(0,κ/2). There is no other critical point in Q∖I: on Q∖P by (G1), on P∖𝒮(B̄(0,R)) because |∇φ_1| ≥ 3/4, on the rest by Lemma 1.2(b).
(c) φ̃ = φ+Ψ+λA_1(F̃_ε−x−εw²/2)∘𝒮^{−1} (the last two terms extended by 0), the last function is a fixed C_c^∞ function of Y (for the fixed ε); with Lemma 2.1(a) this gives the first two bounds. Lower bound of |∇φ̃|: it is ≥ 3/4 outside 𝒮(B̄(0,R)); inside it is A_1|∇Φ|, and Lemma 1.2(b),(c) apply for |Y| ≥ κ/64; as t_I > κ/32 the points of I with distance ≤ λκ/64 from ∂I are of this kind.
(d) J_φ̃ ≥ q_* on Q∖P, ≥ q_*/2 on P∖𝒮(B(0,R)), and inside J_φ̃ = (A_1/λ)J_Φ ≥ (A_1/λ)c_4ε = c_4mg_3² by Lemma 1.2(d).
(e) For p_I this is trivial. If Y ∉ I_Y and dist(Y,I_Y) < τ′ ≤ c_6κ/2, let Y_0 ∈ ∂I_Y be a point of I_Y nearest to Y; then the segment ]Y_0,Y] does not meet I_Y ⊃ B̄(0,κ/32), so |∇Φ| ≤ C on it. By Lemma 1.2(a) |Y_0| < (1−c_6)κ/2, so κ/32 < |Y| ≤ κ/2 and Φ(Y) ≤ L+Cτ′, and Lemma 1.2(a) gives t_I(e) < |Y| ≤ t_I(e)+Cτ′/0.3, e = Y/|Y|. So the volume is ≤ Cτ′. For larger τ′ the claim is trivial (choose c_15 small). ∎

**Lemma 4.2 (cubes around the island).** Suppose K_j ≥ C′_j for j ≥ 5. There are c_17, c_18, c_19, a_1 ∈ (0,1) depending on n such that in the situation of Lemma 4.1, with d_I(y) = dist(y,I∪{p_I}): let 𝒲 be the family of the maximal cubes among the dyadic cubes Q′ ⊂ Q with s_{Q′} ≤ c_17·min{s,dist(Q′,I∪{p_I})}. Then
(a) the cubes of 𝒲 have disjoint interiors, their union is Q∖(I∪{p_I}), and s_{Q′} ≥ c_18d_I(y) for y ∈ Q′ ∈ 𝒲;
(b) every (φ̃,Q′), Q′ ∈ 𝒲, is q′-good with q′ = c_19s_{Q′}/s; and s_{Q′} ≤ s/2;
(c) with w(Q,q) = |Q|q^{−a}s_Q^{−b}: Σ_{Q′∈𝒲}w(Q′,q′) ≤ (1−c_I/2)w(Q,q) whenever 0 < a, b ≤ a_1;
(d) for 0 < t ≤ 1 let 𝒲_t = {Q′ ∈ 𝒲: s_{Q′} ≥ ts}. It is finite, dist(Q′,I∪{p_I}) ≥ ts for Q′ ∈ 𝒲_t, the points of Q∖(I∪⋃𝒲_t) satisfy d_I < ts/c_18, and |Q∖(I∪⋃𝒲_t)| ≤ t|Q|/(c_15c_18).

*Proof.* s = 1, A = 1. (a) Every y ∈ Q∖(I∪{p_I}) lies in a small dyadic cube of the required kind, so in a maximal one. Let Q′ ∈ 𝒲, y ∈ Q′. If s_{Q′} > c_17/2, then s_{Q′} ≥ c_17d_I(y)/(2√n). Otherwise the dyadic parent Q″ ⊂ Q of Q′ has side 2s_{Q′} ≤ c_17, so by maximality 2s_{Q′} > c_17dist(Q″,I∪{p_I}), and d_I(y) ≤ dist(Q″,I∪{p_I})+2√n s_{Q′} ≤ 4s_{Q′}/c_17 if c_17 ≤ 1/√n. Take c_18 = c_17/(4√n).
(b) Let p′ be the centre and s′ the side of Q′ ∈ 𝒲, D = min(1,|p′−p_I|). Then s′ ≤ c_17D and, by 4.1(c), c_15D ≤ A′ := |∇φ̃(p′)| ≤ 1/c_15; so A′/s′ ≥ c_15/c_17. (G1): for j ≥ 2, K_jA′s′^{1−j} ≥ K_j(c_15/c_17)s′^{2−j} ≥ K_jc_15/c_17, which is ≥ K_j+C′_j for j = 2, 3, 4 if c_17 is small, and for j ≥ 5 if c_15/c_17 ≥ 2 because C′_j ≤ K_j. (G2): J_φ̃(p′) ≥ c_15, and by Lemma 0.3 (M_2, M_3 ≤ C) H ≥ c_15−C(s′+s′/A′) ≥ c_15−C(c_17+c_17/c_15) ≥ c_15/2 on Q′ for c_17 small. So Q′ is q′-good for q′ = (c_15/2)s′/A′, hence for every smaller number, e.g. c_19s′ with c_19 = c_15²/2.
(c) With t = a+b, w(Q,q) ≥ 1, and by (a), 4.1(e)
 Σw(Q′,q′) = c_19^{−a}Σ|Q′|s_{Q′}^{−t} ≤ c_19^{−a}c_18^{−t}∫_{Q∖I}d_I^{−t}dy, ∫_{Q∖I}d_I^{−t}dy ≤ |Q∖I|+∫_0^1tτ^{−t−1}|{y ∈ Q∖I: d_I < τ}|dτ ≤ 1−c_I+t/(c_15(1−t)).
The right side tends to 1−c_I as a, b → 0. (d) follows from (a), (b) (s_{Q′} ≤ c_17dist) and 4.1(e). ∎

**4.3 Choice of the K_j.** K_2, K_3, K_4 are given. The constants C_j of Lemma 2.1(a), then q_* (it uses only K_2, K_3, K_4 and C_j, j ≤ 4), then the parameters of 4.1 and C′_j are determined by n. For j ≥ 5 let **K_j = max{j!, C_j, C′_j}**. No circularity occurs: C_j, C′_j, q_*, c_15, c_17 do not depend on K_i with i ≥ 5.

## 5. The iteration

Γ ≥ 1 denotes constants depending on n, ε₁, r₀ (they may change); all other named constants depend only on n. Fix
 a = min{1/1536, a_1}, b = a/2560, γ = min{a/1024, c_I/2}, w(Q,q) = |Q|q^{−a}s_Q^{−b}.

**5.1 The start.** φ_in = |y′|^{ε₁} is real analytic near the closure of G₀; so |D^jφ_in| ≤ Γ_0^jj! there (j ≥ 1), and Γ^{−1} ≤ |∇φ_in| = ε₁|y′|^{ε₁−1} ≤ Γ. With ν = y′/|y′| and v the angular direction in the plane of y′, J_{φ_in} ≥ (ε₁(ε₁−1)+ε₁)|y′|^{ε₁−2} = ε₁²|y′|^{ε₁−2} ≥ Γ^{−1} on G₀. Let k_0 = k_0(n,ε₁,r₀) ≤ r₀/√n be small and let 𝒲⁰ be the family of the maximal dyadic cubes Q ⊂ Q₀ with s_Q ≤ k_0·min{1,dist(Q,∂Q₀)}. As in Lemma 4.2: they have disjoint interiors, union Q₀ (an open set), s_Q ≥ Γ^{−1}dist(y,∂Q₀) for y ∈ Q. Every (φ_in,Q), Q ∈ 𝒲⁰, is q-good with q = Γ^{−1}s_Q: (G1) Γ_0^jj! ≤ K_jA_Qs_Q^{1−j} holds for j ≥ 5 because K_j ≥ j! and (Γ_0²k_0)^{j−1} ≤ Γ^{−1}, for j = 2, 3, 4 because k_0 is small; (G2) follows from Lemma 0.3. Since |{y ∈ Q₀: dist(y,∂Q₀) < τ}| ≤ Γτ and a+b ≤ 1/2,
 (5.1) Σ_{Q∈𝒲⁰}w(Q,Γ^{−1}s_Q) ≤ Γ∫_{Q₀}dist(y,∂Q₀)^{−a−b}dy ≤ Γ_1.
For t ∈ (0,1] let 𝒲⁰_t = {Q ∈ 𝒲⁰: s_Q ≥ t}: a finite family; |Q₀∖⋃𝒲⁰_t| ≤ Γt; dist(Q,∂Q₀) ≥ t for Q ∈ 𝒲⁰_t.

**5.2 The steps.** Let V ∈ (0,1/4) and
 q_V = V^{1/a}, s_V = V^{1/b}, t = V², N = ⌈γ^{−1}log(1/V)⌉.
We construct functions φ_0 = φ_in, φ_1, …, φ_N ∈ C^∞(G₀), finite families 𝒜_k ("active") and ℱ_k ("frozen") of dyadic cubes Q ⊂ Q₀ with labels q(Q) ∈ (0,1], finitely many islands I_i and points p_i, such that the cubes of 𝒜_k∪ℱ_k have disjoint interiors and (φ_k,Q) is q(Q)-good for each of them. 𝒜_0 = 𝒲⁰_t with labels Γ^{−1}s_Q, ℱ_0 = ∅.
*Step k → k+1.* The cubes Q ∈ 𝒜_k with q(Q) < q_V or s_Q < s_V are put into ℱ_{k+1}, together with ℱ_k. Let 𝒜′_k be the rest of 𝒜_k. In every Q ∈ 𝒜′_k we make one move:
 – if q(Q) ≤ q_*: the change of Lemma 3.1; the children of Q are the cubes Q′ of that lemma with their q′;
 – if q(Q) > q_*: the change of Lemma 4.1; it creates an island I and a point p_I; the children are the cubes of 𝒲_t of Lemma 4.2 with q′ = c_19s_{Q′}/s_Q; the set Q∖(I∪⋃𝒲_t) is called the *rest* of Q.
𝒜_{k+1} is the set of all children. The changes have compact supports in the interiors of different cubes; so they can be made simultaneously, and they do not change the function near any frozen cube, nor on the rests and islands of earlier steps (later moves happen inside the children).

**5.3 The volume.** By Corollary 3.2 and Lemma 4.2(c) (a restriction to a subfamily only decreases the sum), W_k := Σ_{Q∈𝒜_k}w(Q,q(Q)) satisfies W_{k+1} ≤ (1−γ)W_k, so W_k ≤ Γ_1e^{−γk}. Note w(Q,q) ≥ |Q|. The set Ω = Q₀∖⋃I_i is covered by
 – the cubes of 𝒜_N: volume ≤ W_N ≤ Γ_1V;
 – the frozen cubes: if q(Q) < q_V then |Q| ≤ q_V^aw(Q,q(Q)) = Vw(Q,q(Q)); if s_Q < s_V then |Q| ≤ s_V^bw(Q,q(Q)) = Vw(Q,q(Q)); total ≤ VΣ_kW_k ≤ ΓV;
 – Q₀∖⋃𝒲⁰_t and the rests: ≤ Γt+N·Ct|Q₀| ≤ ΓV²(1+log(1/V)) ≤ ΓV.
Hence (5.2) |Ω| ≤ Γ_2V.

**5.4 The scales.** Let κ_1 = 2+6/a+1/b and σ = V^{κ_1}. *Every cube Q that ever occurs satisfies*
 (5.3) s_Q ≥ σ, q(Q) ≥ Γ^{−1}σ, Γ^{−1}s_Q² ≤ A_Q ≤ Γ/s_Q (A_Q computed with the function of the step in which Q appears; it does not change before a move in Q).
For 𝒜_0: s_Q ≥ t. If Q′ is a child of Q ∈ 𝒜′_k, then q(Q) ≥ q_V, s_Q ≥ s_V and, by Lemma 3.1, s_{Q′} ≥ q_V⁵s_V, q′ ≥ q_V⁶, or, by Lemma 4.2, s_{Q′} ≥ ts_V, q′ ≥ c_19t. All this is ≥ σ or ≥ Γ^{−1}σ. The last statement of (5.3) holds in 𝒜_0, and it is inherited, because A_{Q′}s_{Q′}^{−2} ≥ A_Qs_Q^{−2} and A_{Q′}s_{Q′} ≤ A_Qs_Q: in Lemma 3.1 A_Q/2 ≤ A_{Q′} ≤ 2A_Q and s_{Q′} ≤ s_Q/2; in Lemma 4.2, with centre p′ of Q′, 4.1(c) gives A_{Q′} ≥ c_15A_Qmin(1,|p′−p_I|/s_Q) ≥ (c_15/c_17)A_Qs_{Q′}/s_Q ≥ A_Q(s_{Q′}/s_Q)² and A_{Q′}s_{Q′} ≤ (A_Q/c_15)c_17s_Q ≤ A_Qs_Q (we take c_17 ≤ c_15).

## 6. Verification of P1 and P2

Let φ = φ_N, I_i, p_i, 𝒜_N, ℱ_N from §5, Ω = Q₀∖⋃I_i. For an island I_k with point p_k let Q_k be the cube of its creation, s_k = s_{Q_k} ≥ s_V ≥ σ, A_{Q_k} = |∇φ(p_{Q_k})| before the move. In the rest R_k of Q_k, on I_k, and on B(p_k,ts_k) the function φ equals (near these points, or at least with all derivatives) the function φ̃ of Lemma 4.1, because all later changes inside Q_k have compact support in the interiors of cubes of 𝒲_t, which have distance ≥ ts_k from I_k∪{p_k}. Put
 **ρ_* = r_Iσ, ρ(y) ≡ ρ_1 = ρ_*/2 (a constant function), B_k = B(p_k,ρ_*), τ = σ⁴.**
Note ρ_* ≤ r_Is_k and ρ_* < ts_k (as σ ≤ ts_V). All statements below hold if V ≤ V_* = V_*(n,ε₁,r₀).

*Property 1.* All changes are supported in the cubes of 𝒲⁰_t, which have distance ≥ t from ∂Q₀; they are finitely many smooth functions. So φ ∈ C^∞(G₀) and φ = |y′|^{ε₁} on G₀∖Q₀ and near ∂Q₀.

*Property 2.* I_k ⊂ int Q_k has diameter ≤ √n s_k ≤ √n k_0 ≤ r₀. The I_k are pairwise disjoint, because an island created later lies in a child of Q_k (disjoint from I_k) or in a cube with interior disjoint from Q_k. The other statements are Lemma 4.1(a). B_k ⊂ int Q_k∖I_k by 4.1(b), and B_k does not meet the children of Q_k. So the balls B_k are pairwise disjoint, disjoint from all islands, B_k ⊂ Ω.

*Property 3.* Let A_k be the largest eigenvalue of D²φ(p_k). By 4.1(b) and (5.3): c_15A_{Q_k}/s_k ≤ A_k ≤ A_{Q_k}/(c_15s_k), so Γ^{−1}σ² ≤ A_k ≤ Γσ^{−2}, which lies in [τ,1/τ]. The eigenvalues are −a₂ ∈ [−0.6A_k,−0.4A_k] and n−1 numbers in [0.9A_k,A_k]; so A_k−a₂ ≥ 0.4A_k. On B_k, by 4.1(b), 0.3A_k|y−p_k| ≤ |∇φ| ≤ 1.2A_k|y−p_k| and J_φ ≥ 0.3A_k for y ≠ p_k; by 4.1(c), for j ≥ 2, |D^jφ| ≤ (K_j+C′_j)A_{Q_k}s_k^{1−j} ≤ (K_j+C′_j)c_15^{−1}A_ks_k^{2−j} ≤ C_jA_kρ_*^{2−j}. So c₀ = min(0.3,…) and these C_j depend only on n (and j). That the p_k are the only critical points in Ω̄ follows from the next step (∇φ ≠ 0 on Ω̄∖⋃B_k).

*Property 4.* **Claim.** Let y ∈ Ω̄∖⋃B_k and |z−y| < ρ_1. Then z ∈ G₀, ∇φ(z) ≠ 0 and |D^jφ(z)| ≤ Γ_j|∇φ(z)|ρ_*^{1−j} for all j ≥ 2.
*Proof.* Ω̄ ⊂ Q̄₀ and ρ_1 < r₀/2, so z ∈ G₀. Also |z−p_k| ≥ ρ_*/2 for all k. By construction Q₀ is the union of Q₀∖⋃𝒲⁰_t, the cubes of 𝒜_N∪ℱ_N, the islands and the rests R_k. So one of the following holds.
(i) z ∉ Q₀ or z ∈ Q₀∖⋃𝒲⁰_t: the derivatives of φ at z are those of φ_in: |D^jφ(z)| ≤ Γ_0^jj! ≤ Γ_j|∇φ(z)|.
(ii) z ∈ Q ∈ 𝒜_N∪ℱ_N: |D^jφ(z)| ≤ K_jA_Qs_Q^{1−j} ≤ (16/15)K_j|∇φ(z)|σ^{1−j} by (G1) and (5.3).
(iii) z ∈ R_k. By 4.1(c) and |z−p_k| ≥ ρ_*/2, |∇φ(z)| ≥ c_15A_{Q_k}ρ_*/(2s_k), hence for j ≥ 2 |D^jφ(z)| ≤ C_jA_{Q_k}s_k^{1−j} ≤ C_j|∇φ(z)|ρ_*^{−1}s_k^{2−j} ≤ C_j|∇φ(z)|ρ_*^{1−j}.
(iv) z ∈ I_k. Since y ∉ int I_k, the segment [y,z] meets ∂I_k, so dist(z,∂I_k) < ρ_1 ≤ r_Is_k and 4.1(c) applies to z; the estimate is the same as in (iii). ∎
Now let y ∈ Ω̄∖⋃B_k, A = |∇φ(y)|. The claim with j = 2 shows that log|∇φ| has Lipschitz constant ≤ Γ_2/ρ_* on B(y,ρ_1); so |∇φ| ≤ e^{Γ_2}A on B(y,ρ_1) ⊂ G₀, and |D^jφ| ≤ Γ_je^{Γ_2}Aρ_*^{1−j} ≤ C_jAρ_1^{1−j} there for all j ≥ 1, with C_j = C_j(n,ε₁,r₀).
Lower bound of J_φ(y) and the size of A, in the cases (i)–(iv) for z = y (in case (iv) y ∈ ∂I_k): (i) J_φ ≥ Γ^{−1} ≥ Γ^{−1}A, A ∈ [Γ^{−1},Γ]; (ii) J_φ ≥ q(Q)A_Q/s_Q ≥ Γ^{−1}σA, A ∈ [Γ^{−1}σ²,Γσ^{−1}] by (5.3); (iii), (iv) J_φ ≥ c_15A_{Q_k}/s_k ≥ c_15²A by 4.1(d) (on ∂I_k by continuity), Γ^{−1}σ³ ≤ c_15A_{Q_k}ρ_*/(2s_k) ≤ A ≤ A_{Q_k}/c_15 ≤ Γσ^{−1}. So always
 J_φ(y) ≥ Γ^{−1}σA and Γ^{−1}σ³ ≤ A ≤ Γσ^{−1}.
Since τ = σ⁴ and ρ_1 = r_Iσ/2: τA/ρ_1 = 2σ³A/r_I ≤ Γ^{−1}σA, τ ≤ A ≤ 1/τ, and ρ_*, ρ_1 ∈ [τ,1], when V ≤ V_*. The Lipschitz constant of ρ is 0.

*Property 5.* By (5.2) |Ω| ≤ Γ_2V = Γ_2τ^{c_V} with **c_V = 1/(4κ_1) = 1/(8+24/a+4/b)**, which depends only on n.

Given τ ∈ (0,τ_*], τ_* = V_*^{4κ_1}, we take V = τ^{1/(4κ_1)}. **This proves P1.**

**P2** follows: choose τ = τ(ε) ∈ (0,τ_*] with C_Vτ^{c_V} < ε. ∎

## 7. What was not checked, remarks

1. Numerics: only two small tests (folder `blind_code_A/`). `check_model.py`: positivity of Ĵ(ψ) for the explicit profile of Lemma 1.1 (n = 3). `check_ridge.py`: for random cubic polynomials φ_0 and random parameters with (R1), n = 3 and 4, the loss H−[D²φ_1(ν′,ν′)+D²φ_1(v′,v′)] on R1 divided by the bracket of (R2), and the gain on R2 divided by X. Results: `check_model.py` min Ĵ(ψ) = 0.004 > 0 (4·10^5 points); `check_ridge.py` loss/bracket ≤ 0.69 for n = 3 (400 random cases, up to 60 points each) and ≤ 1.30 for n = 4 (60 cases; a longer run for n = 4 was stopped because the machine was overloaded), gain/X ≥ 0.98. They are not part of the proof. The numbers q_*, ε, m, h of the proof are far too small for a direct numerical picture of a whole step.
2. Constants were not optimised and not computed; c_V = 1/(8+24/a+4/b) is explicit only in terms of a (Lemma 4.2(c)).
3. P3 (not in print; what the two manuscripts contain) was not checked; no literature search was made. Outside tools used in the proof: the min-max principle and Weyl's inequality for eigenvalues, the contraction principle, the implicit function theorem, the heat kernel in one variable.
4. Remarks on the statement. (i) Property 4 is proved with a *constant* function ρ ≡ ρ_1. This is allowed by the statement ("there is a function ρ with values in [τ,1] and Lipschitz constant ≤ 1/10"), but if a later part needs a variable ρ (large where φ is smooth on a large scale), that is a stronger statement which is not in P1. (ii) c₀ in property 3 and the C_j of property 3 depend only on n (and j) here. (iii) The hypothesis n ≥ 3 is used three times: Lemma 0.2, the direction v ⊥ ν, y in (1.2) (and θ in (1.1)), and the third direction e_3 of the ridge lemma.

## 8. Comparison with `constructor_A.md` (opened only after Sections 0–7 and the verdict table were final; the blind version had md5 b9c2e094e00920387228cbdff93bbf0b, 4:41 PM PT)

**Same statement.** Theorem 1 and Corollary 2 of the constructor are word for word P1 and P2. The proof above was found without knowledge of the constructor's text, so it confirms the result independently. In the constructor's proof I found no gap in one reading (see "Errors").

**Same main idea, found independently:** a corrugation with sharp concave ridges, where the old direction survives, and a new good direction elsewhere; an island in the convex trough between two ridges, from the potential |·|^{1/2}; Whitney cubes; the potential Σ|Q|(quality)^{−a}(side)^{−b}; stopping at small quality or side.

**Different in the details:**

| step | constructor | here |
|---|---|---|
| measure of quality | type G(s): Hessian ≤ s, margin ≥ s^{3/2}, one vector ξ for the cube | margin q with Hessian ≤ const; bounds of all derivatives in the definition |
| first order loss at a ridge | s·s = s² ≪ s^{3/2}, so a straight corrugation in x·e₂ suffices | removed by a quadratic phase ω, (2.1), (2.2), and by the case distinction b* ≷ q^{13/64} |
| gain | s → s^{4/5} off a fraction s^{1/10}; s³ on it | q → q^{127/128} off a fraction q^{1/128}; q⁶ on it |
| island | F = y₁+μ(y″)ψ(y₁,y₂); strong condition λ_max+λ_min > 0 | x+ε(w²/2+(norm of Y)^{1/2}+…), v ⊥ ν, Y; glued with a heat supersolution |
| all derivatives | Lemma D (induction over the generations) | constants K_j restored in every step (4.3) |
| size of the gradient | few generations, J ≤ c₉log(1/τ) | A_Q ≥ Γ^{−1}s_Q² for every number of steps |
| property 4 | variable ρ(y) (11.3) | constant ρ |

**Errors.** I found none in Sections 4–11 of the constructor's file. Recomputed: the exponents of (5.2) (31/20, 19/10, 43/20 > 3/2), (R3), (R4), Case 1 of Lemma P, (6.3) with |∇μ| ≤ Cμ^{1/2}, the critical points of F, (W2), the powers in 11.2–11.4. This was one reading, not a full audit. In my own proof the comparison showed no error, but one superfluous step: Lemma 1.1 needs no heat equation. As in the constructor's Lemma I, a small amplitude pays for the cutoff: ψ = w²/2+a₀χ(|Y|)(|Y|^{1/2}−1), χ = 1 for |Y| ≤ 1, χ = 0 for |Y| ≥ 2, a₀ small, has Ĵ(ψ) > 0 for Y ≠ 0 (|Y| ≤ 1: v ⊥ e_x, Y as in (1.2); |Y| ≥ 1: v = e_w). Then ε is replaced by εa₀ in κ. The constructor's proof is shorter; I recommend it for the paper.

**For Part II.** (1) If only properties 1–5 are used, both proofs serve equally. (2) My ρ is constant, of size ≈ τ^{1/4}; the constructor's ρ is comparable to the local scale. Part II may use only what property 4 says, not that ρ is large where φ is smooth. (3) The constructor's extra fact that the bounds of property 3 hold on B(p_k,2ρ_*) is also true here if ρ_* = r_Iσ/2 is taken instead of r_Iσ (4.1(b),(c) hold on B(p_k,r_Is_k), and nothing changes later in B(p_k,ts_k)). (4) In both proofs the margin in property 4 is only a power of τ; a margin c₀A/ρ with c₀ independent of τ is not proved by either.
