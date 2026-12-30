Curated by Paata Ivanisvili

# N082, literal question: the map h in F = φ·(U∘h) can be chosen C¹ with ‖Dh−I‖ ≤ C‖q‖ (constructor C)

Problem N082 (Nazarov, Polterovich, Sodin 2005, Section 7.1). Started Tuesday 29 December 2026, 18:34 PT.

## 0. Result

𝔻 = unit disc, D(z,r) = open disc, D̄(z,r) = closed disc.

**Theorem 1.** There are absolute constants ε₀ ∈ (0,1) and C₀ with the following property. Let q ∈ L^∞(𝔻) be real, ‖q‖ := ess sup|q| ≤ ε₀, and let F ≢ 0 be a real solution of ΔF + qF = 0 in 𝔻 (in particular q smooth, F a classical solution). Then there are
 a harmonic function U: 𝔻 → ℝ, a C¹ diffeomorphism h of 𝔻 onto 𝔻 with h(0) = 0, and a continuous function φ: 𝔻 → (0,∞)
such that
 F = φ·(U∘h), |φ(z)−1| ≤ C₀‖q‖ and ‖Dh(z)−I‖ ≤ C₀‖q‖ for all z ∈ 𝔻.

(If C₀ε₀ ≤ ½, which we may assume, then ‖dh‖, ‖dh^{-1}‖ ≤ 1+2C₀‖q‖, and h is (1+2C₀‖q‖)-bi-Lipschitz.)

*Meaning.* This answers the printed question of the source in the affirmative, also in the C¹ version: "for any solution F … there exist a harmonic function U: 𝔻 → ℝ, a positive function φ, and a quasi-conformal homeomorphism h of 𝔻 such that F = φ·(U∘h). It remains unclear to us whether h can be chosen to be C¹-smooth (or Lipschitz) with controlled differential ‖dh‖, ‖dh^{-1}‖ ≤ C(‖q‖)." Here φ is a positive function with two-sided bounds, as in the first arXiv version. *Not claimed:* that φ solves the equation Δφ+qφ = 0. For a solution φ that is given before F the statement is false (sheet, Theorem A1).

*Idea.* (1) With G = (1+ψ)F the condition "G∘h^{-1} is harmonic" is an exact equation for ψ and for the Beltrami coefficient μ of h, whose nonlinear part is quadratic. (2) The disc is divided into cells on which F is simple (almost constant or almost linear). For ψ, μ we use a norm which is a weighted ℓ¹-sum over the cells; in this norm products are harmless and the Beurling transform is bounded in L^∞. (3) The linear problem is solved in this norm by moving the sources from cell to cell, with probabilities given by harmonic measure; every step gains the factor ½. (4) Banach's fixed point theorem.

## 1. Conventions

Vector fields and complex functions are identified, b = b₁+ib₂; then div b = 2Re ∂_z b, ∇w = 2∂_z̄ w, Δ = 4∂_z∂_z̄. f := 2∂_zF = F_x−iF_y, so |f| = |∇F|. Z := {z ∈ 𝔻: F(z) = 0, ∇F(z) = 0} (critical zeros); Z is a discrete closed subset of 𝔻 (Section 7). C, c, C₁, … are absolute constants. Constants C_* , c_* , N_* may depend on the parameters Λ, R, r of Section 5 (which are fixed at the end as absolute numbers). kD is the disc with the same centre and k times the radius of D.

For a disc D of radius d and a function v on D let [v]_D = sup |v(z)−v(w)|·|z−w|^{-1/2} and
 |v|_D := sup_D|v| + d^{1/2}[v]_D, |v|^{(1)}_D := sup_D|v| + d·|∇v|_D.
Then |vw|_D ≤ |v|_D|w|_D. If v ∈ C^{1/2}(ℂ) vanishes outside D we also use |v|_* := sup|v|+d^{1/2}[v]_ℂ. For v ∈ C^{1/2}(D) and such a w ∈ C^{1/2}(ℂ) one has |wv|_* ≤ C|w|_*|v|_D (for z ∈ D, z' ∉ D use w(z') = 0).

*Interior estimates.* F ∈ W^{2,p}_loc for all p < ∞. If D(z,2ρ) ⊂ 𝔻 and M = sup_{D(z,2ρ)}|F| < ∞, then for w, w' ∈ D(z,1.7ρ)
 ρ|∇F(w)| ≤ C₁M, ρ|∇F(w)−∇F(w')| ≤ C₁M(|w−w'|/ρ)^{1/2}. **(1.1)**
(Rescale to ρ = 1; |ΔF| ≤ |F|.)

*A positive solution.* If ‖q‖ ≤ 1/4 there is φ₀ with Δφ₀+qφ₀ = 0 in 𝔻, 0.9 ≤ φ₀ ≤ 1.1 (φ₀ = 1+w, w = 𝔾(q+qw), where 𝔾 is the Green operator, |𝔾v| ≤ ¼‖v‖_∞). Then u := F/φ₀ satisfies div(φ₀²∇u) = 0, so u satisfies the maximum principle: |u| ≤ max_{∂N}|u| in N for open N with N̄ ⊂ 𝔻.

## 2. The local scale and the cells

**2.1 Simple discs.** Let w ∈ 𝔻, 0 < ρ ≤ (1−|w|)/10. The disc D(w,ρ) is called *simple* if
 sup_{D(w,2ρ)}|F| ≤ 4(|F(w)|+ρ|∇F(w)|).
Fix A ≥ 100 so large that C₁(2.02/A)+C₁(2.02/A)^{1/2} ≤ 1/8, and put
 δ(z) := sup({0} ∪ {ρ−A|z−w|: D(w,ρ) simple}), z ∈ 𝔻.

**Lemma 2.1.** (i) |δ(z)−δ(z')| ≤ A|z−z'|. (ii) δ(z) ≤ (1−|z|)/10. (iii) δ(z) = 0 if and only if z ∈ Z. (iv) If δ(z) > 0, |z'−z| ≤ δ(z)/A and 0 < s ≤ 1.5δ(z), then sup_{D(z',s)}|F| ≤ C₂(|F(z')|+s|∇F(z')|). (v) If δ(z) > 0 and 2δ(z) ≤ (1−|z|)/10, then D(z,2δ(z)) is not simple.

*Proof.* (i) is clear (supremum of A-Lipschitz functions). (ii) ρ−A|z−w| ≤ (1−|w|)/10−A|z−w| ≤ (1−|z|)/10. (v) Otherwise δ(z) ≥ 2δ(z).
(iv) Choose a simple disc D(w,ρ) with ρ−A|z−w| ≥ 0.99δ(z). Then ρ ≥ 0.99δ(z), |z−w| < ρ/A, |z'−w| ≤ 2.02ρ/A. Let M = sup_{D(w,2ρ)}|F|; M > 0 by unique continuation. By (1.1) and the choice of A, |F(z')|+ρ|∇F(z')| ≥ |F(w)|+ρ|∇F(w)|−M/8 ≥ M/4−M/8 = M/8. Since s ≤ 1.52ρ, D(z',s) ⊂ D(w,1.6ρ), and there by (1.1) |F| ≤ |F(z')|+sC₁M/ρ ≤ |F(z')|+8C₁(s/ρ)|F(z')|+8C₁s|∇F(z')|.
(iii) If δ(z) > 0, then z ∉ Z by (iv) with z' = z. Let z ∉ Z. If F(z) ≠ 0, then D(z,ρ) is simple for small ρ, because the supremum tends to |F(z)|. If F(z) = 0 ≠ ∇F(z), then sup_{D(z,2ρ)}|F| ≤ 2ρ|∇F(z)|+O(ρ^{3/2}) ≤ 4ρ|∇F(z)| for small ρ. ∎

**Lemma 2.2 (growth).** Let δ(z) > 0, M ≥ 1, ρ₁ = 80C₁Mδ(z) (C₁ ≥ 1). If D(z,ρ₁) ⊂ 𝔻, then sup_{D(z,ρ₁)}|F| ≥ M·sup_{D(z,δ(z))}|F|.

*Proof.* Let δ = δ(z), m = sup_{D(z,δ)}|F| > 0, and suppose D(z,ρ₁) ⊂ 𝔻 and sup_{D(z,ρ₁)}|F| < Mm. By (1.1) with 2ρ = ρ₁, |∇F| ≤ 2C₁Mm/ρ₁ = m/(40δ) in D(z,4δ). So |F−F(z)| ≤ m/10 in D(z,4δ), hence m ≤ |F(z)|+m/10, and sup_{D(z,4δ)}|F| ≤ |F(z)|+m/10 ≤ (10/9)|F(z)|. Moreover 1−|z| ≥ ρ₁ ≥ 80δ. So D(z,2δ) is simple, which contradicts Lemma 2.1 (v). ∎

**2.2 Size and height.** Let c₀ ∈ (0,10^{-4}/A] be a small absolute constant (chosen in the proof of (2.4)). For z ∈ 𝔻∖Z put
 d(z) := c₀δ(z), S(z) := sup_{D(z,d(z))}|F|.
Then
 |d(z)−d(z')| ≤ 10^{-4}|z−z'|, d(z) ≤ 10^{-7}(1−|z|), δ(z) ≥ 10⁶d(z); **(2.1)**
 sup_{D(z,1.5δ(z))}|F| ≤ C₃S(z); **(2.2)**
 |F|^{(1)}_{D(z,5d(z))} ≤ C S(z), |f|_{D(z,5d(z))} ≤ C S(z)/d(z); **(2.3)**
 |F| ≥ c₁S(z) on D(z,2d(z)) ("type P") or |f| ≥ c₁S(z)/d(z) on D(z,2d(z)) ("type G"). **(2.4)**

*Proof.* (2.1) is clear. (2.2): by Lemma 2.1 (iv) the left side is ≤ C₂(|F(z)|+1.5δ(z)|∇F(z)|), and |∇F(z)| ≤ 2C₁S(z)/d(z) by (1.1). (2.3) follows from (1.1) and (2.2). (2.4): Let S' = sup_{D(z,δ(z))}|F|. By Lemma 2.1 (iv) S' ≤ C₂(|F(z)|+δ(z)|∇F(z)|). By (1.1), F and δ(z)∇F change on D(z,2c₀δ(z)) at most by C(c₀+c₀^{1/2})S' ≤ S'/(4C₂), if c₀ is small (C does not depend on c₀). So |F| ≥ S'/(4C₂) on this disc if |F(z)| ≥ S'/(2C₂); and δ(z)|∇F| ≥ S'/(4C₂) on this disc if δ(z)|∇F(z)| ≥ S'/(2C₂). As S' ≥ S(z), (2.4) holds with c₁ = c₀/(4C₂). ∎

**2.3 Cells.** Choose a maximal family of points z_x ∈ 𝔻∖Z (x ∈ X) for which the discs D(z_x,d_x/10), d_x := d(z_x), are pairwise disjoint. X is countable. The elements x of X are called cells. Write S_x = S(z_x), D_x = D(z_x,d_x), B_x = D̄(z_x,d_x/20), and x ~ y if D_x∩D_y ≠ ∅.

**Lemma 2.3.** (a) The discs D(z_x,d_x/4) cover 𝔻∖Z, and Σ_x d_x² ≤ 100. (b) If 20D_x∩20D_y ≠ ∅, then d_y ≤ 1.01d_x and S_y ≤ C₃S_x; for every x there are at most N₀ such y (N₀ absolute). (c) d_x ≤ d_y+10^{-4}|z_x−z_y| for all x, y. (d) There are η_x ∈ C_c^∞(D_x), η_x ≥ 0, supp η_x ⊂ D̄(z_x,0.9d_x), Σ_xη_x = 1 on 𝔻∖Z, |∇^kη_x| ≤ C d_x^{-k} (k ≤ 3), such that η_x = 1 and η_y = 0 (y ≠ x) on D(z_x,d_x/12). (e) A compact subset of 𝔻∖Z meets only finitely many D_x.

*Proof.* (c) is (2.1). (a) Let z ∈ 𝔻∖Z. By maximality |z−z_x| < (d(z)+d_x)/10 for some x; then |d(z)−d_x| ≤ 10^{-5}(d(z)+d_x), so |z−z_x| < d_x/4. The disjoint discs D(z_x,d_x/10) lie in 𝔻, so Σπd_x²/100 ≤ π. (b) |z_x−z_y| ≤ 20(d_x+d_y) gives |d_x−d_y| ≤ 0.002(d_x+d_y), so d_y ≤ 1.01d_x; D_y ⊂ D(z_x,50d_x) ⊂ D(z_x,δ(z_x)), so S_y ≤ C₃S_x by (2.2). The number is bounded, because the discs D(z_y,d_y/10) are disjoint, have radius ≥ d_x/11 and lie in D(z_x,50d_x). (e) d is bounded below on a compact set; use (a), (b). (d) Let β_x ∈ C_c^∞(D(z_x,0.9d_x)) with β_x = 1 on D(z_x,d_x/2), κ_x ∈ C_c^∞(D(z_x,d_x/10)) with κ_x = 1 on D(z_x,d_x/12), values in [0,1], with the natural bounds for the derivatives. Put β'_x = β_x∏_{y≠x}(1−κ_y); at every point at most one factor is ≠ 1. On D(z_y,d_y/10) we have β'_y = β_y = 1, and outside of these discs β'_x = β_x. So Σβ'_x ≥ 1 on 𝔻∖Z by (a), and η_x = β'_x/Σ_yβ'_y has all properties. ∎

## 3. Weights, spaces, and the reduction of Theorem 1

**3.1 Weights.** Φ_x(z) := (d_x/(d_x+|z−z_x|))^{1/6}, z ∈ ℂ. For all x, y ∈ X and z ∈ ℂ
 Φ_x(z) ≤ (1+|z_x−z_y|/d_y)^{1/6}Φ_y(z). **(3.1)**
Indeed, with R' = 1+|z_x−z_y|/d_y we have d_x ≤ R'd_y, so d_x/(d_x+|z−z_x|) ≤ R'd_y/(R'd_y+|z−z_x|), and R'd_y+|z−z_x| = d_y+|z_x−z_y|+|z−z_x| ≥ d_y+|z−z_y|. In particular Φ_x ≤ 2Φ_y if x ~ y.

**3.2 Sources.** For x ∈ X let 𝒳_x be the space of all distributions ρ = a+div b with a ∈ L^∞, b ∈ C^{1/2} (real), both zero outside D̄(z_x,0.95d_x), with the norm
 ‖ρ‖_x := S_x^{-1}·inf{d_x²sup|a| + d_x|b|_*}, |b|_* = sup|b|+d_x^{1/2}[b].
Let m(ρ) := ⟨ρ,1⟩ = ∫a. Then |m(ρ)| ≤ πS_x‖ρ‖_x. Let 𝒳 be the space of all families ρ⃗ = (ρ_x)_{x∈X}, ρ_x ∈ 𝒳_x, with
 ‖ρ⃗‖_𝒳 := sup_{z∈ℂ}Σ_x‖ρ_x‖_xΦ_x(z) < ∞.

**3.3 Unknowns.** Let 𝒴 be the space of all pairs Y = (ψ,μ), ψ: 𝔻∖Z → ℝ of class C¹, μ: 𝔻∖Z → ℂ continuous, with
 ‖Y‖_𝒴 := sup_{z∈ℂ}Σ_x‖Y‖_{(x)}Φ_x(z) < ∞, ‖Y‖_{(x)} := |ψ|^{(1)}_{D_x}+|μ|_{D_x}.
𝒳 and 𝒴 are Banach spaces. As Φ_x(z_x) = 1, ‖Y‖_{(x)} ≤ ‖Y‖_𝒴 for all x; in particular |ψ|, |μ| ≤ ‖Y‖_𝒴.

**Theorem 2 (linear problem).** There are absolute constants ε₁ > 0, C₄ such that for ‖q‖ ≤ ε₁ there is a linear operator 𝒮: 𝒳 → 𝒴 with norm ≤ C₄ such that (ψ,μ) = 𝒮ρ⃗ satisfies
 Δ(ψF) − 4Re ∂_z(μf) = Σ_xρ_x in 𝒟'(𝔻∖Z). **(3.2)**

**3.4 The exact equation.**

**Lemma 3.1.** Let μ: 𝔻 → ℂ be measurable, sup|μ| < 1, and let h be a quasiconformal homeomorphism of 𝔻 onto 𝔻 with h_z̄ = μh_z a.e. Let O ⊂ 𝔻 be open, G ∈ W^{1,2}_loc(O) real, p := 2G_z, and suppose
 ΔG = 4Re ∂_z𝒥 in 𝒟'(O), 𝒥 := (μp−|μ|²p̄)/(1−|μ|²). **(3.3)**
Then G∘h^{-1} is harmonic in h(O).

*Proof.* The statement is local; let O be a disc. Put X := p−𝒥̄ = (p−μ̄p̄)/(1−|μ|²). Then μX = 𝒥. In 𝒟'(O) we have ∂_z̄p = ½ΔG, so ∂_z̄X−∂_z(μX) = ½ΔG−conj(∂_z𝒥)−∂_z𝒥 = ½ΔG−2Re ∂_z𝒥 = 0. So there is 𝒲 ∈ W^{1,2}_loc(O) with 𝒲_z = X, 𝒲_z̄ = μX = μ𝒲_z. By Stoilow's factorization theorem 𝒲 = W∘h with W holomorphic in h(O). Moreover 2∂_z(Re 𝒲) = 𝒲_z+conj(𝒲_z̄) = X+𝒥̄ = p = 2G_z. So G−Re 𝒲 is constant and G∘h^{-1} = Re W+const. ∎

**3.5 The nonlinear problem.** For Y = (ψ,μ) ∈ 𝒴 with ‖Y‖_𝒴 ≤ ½ let G = (1+ψ)F. Then p = 2G_z = (1+ψ)f+2ψ_zF and
 𝒥−μf = 𝒩(Y) := μ(ψf+2ψ_zF)+|μ|²(μp−p̄)/(1−|μ|²).
Since ΔG = −qF+Δ(ψF), equation (3.3) for G in 𝔻∖Z is equivalent to
 Δ(ψF)−4Re ∂_z(μf) = qF+4Re ∂_z𝒩(Y) in 𝒟'(𝔻∖Z). **(3.4)**

**Proposition 3.2.** There are absolute constants ε₀ > 0, C₅ such that for ‖q‖ ≤ ε₀ equation (3.4) has a solution Y = (ψ,μ) ∈ 𝒴 with ‖Y‖_𝒴 ≤ C₅‖q‖.

*Proof (from Theorem 2).* The solution is a small fixed point. Put ρ_x(Y) := η_xqF+div(2η_x𝒩(Y)). Since 4Re ∂_zb = div(2b), Σ_xρ_x(Y) is the right side of (3.4). On D_x we have by (2.3) |F| ≤ S_x, |F|^{(1)}_{D_x} ≤ CS_x, |f|_{D_x} ≤ CS_x/d_x, and d_x|ψ_z|_{D_x} ≤ ‖Y‖_{(x)} ≤ ½. As |·|_{D_x} is submultiplicative, |p|_{D_x} ≤ CS_x/d_x and |𝒩(Y)|_{D_x} ≤ C(S_x/d_x)‖Y‖²_{(x)}: every term of 𝒩 contains at least two of the factors μ, μ̄, ψ, d_xψ_z. So
 ‖ρ_x(Y)‖_x ≤ C(‖q‖d_x²+‖Y‖²_{(x)}), ‖ρ_x(Y)−ρ_x(Y')‖_x ≤ C(‖Y‖_{(x)}+‖Y'‖_{(x)})‖Y−Y'‖_{(x)}.
Multiply by Φ_x(z), sum over x, and use ‖Y‖_{(x)} ≤ ‖Y‖_𝒴, Φ_x ≤ 1, Σd_x² ≤ 100:
 ‖ρ⃗(Y)‖_𝒳 ≤ C(‖q‖+‖Y‖²_𝒴), ‖ρ⃗(Y)−ρ⃗(Y')‖_𝒳 ≤ C(‖Y‖_𝒴+‖Y'‖_𝒴)‖Y−Y'‖_𝒴.
So for small ‖q‖ the map Y ↦ 𝒮ρ⃗(Y) is a contraction of the ball {‖Y‖_𝒴 ≤ 2CC₄‖q‖} into itself. Its fixed point solves (3.4) by (3.2). ∎

**3.6 The map, and the end of the proof of Theorem 1.**

**Proposition 3.3.** There are absolute constants κ₀ > 0, C₆ such that: if (0,μ) ∈ 𝒴 and κ := ‖(0,μ)‖_𝒴 ≤ κ₀, then there is a homeomorphism h of 𝔻 onto 𝔻, h(0) = 0, which is quasiconformal with h_z̄ = μh_z a.e., is a C¹ diffeomorphism of 𝔻 onto 𝔻, and satisfies ‖Dh(z)−I‖ ≤ C₆κ for all z ∈ 𝔻.

*Proof of Theorem 1 from Propositions 3.2 and 3.3.* Let ε₀ be so small that also C₅ε₀ ≤ min(κ₀,½). Take (ψ,μ) from Proposition 3.2 and h from Proposition 3.3 (μ := 0 on Z). By Lemma 3.1 the function U := ((1+ψ)F)∘h^{-1} is harmonic in 𝔻∖h(Z). The set h(Z) is discrete and closed in 𝔻, and U is bounded near its points (|ψ| ≤ ½). So U extends to a harmonic function in 𝔻. For z ∈ 𝔻∖Z we have F = φ·(U∘h) with φ := 1/(1+ψ), |φ−1| ≤ 2‖Y‖_𝒴 ≤ C‖q‖. For z₀ ∈ Z we have ψ(z) → 0 as z → z₀ (Lemma 7.1 (ii)); so φ(z₀) := 1 makes φ continuous, and U(h(z₀)) = lim (1+ψ(z))F(z) = 0 = F(z₀). ∎

It remains to prove Theorem 2 (Sections 4, 5) and Proposition 3.3 (Sections 6, 7).

## 4. The one-step lemma and the proof of Theorem 2

**Lemma 4.1 (one step).** There are absolute constants ε₁ > 0, C₇ such that for ‖q‖ ≤ ε₁ and every Q ∈ X there are linear maps ρ ↦ (ψ,μ) and ρ ↦ (ρ'_x)_{x∈X} defined on 𝒳_Q, with ψ ∈ C_c^1(𝔻∖Z;ℝ), μ ∈ C_c(𝔻∖Z;ℂ), ρ'_x ∈ 𝒳_x, ρ'_x = 0 for all but finitely many x, such that for all ρ ∈ 𝒳_Q
 Δ(ψF)−4Re ∂_z(μf) = ρ−Σ_xρ'_x, **(4.1)**
 Σ_x‖(ψ,μ)‖_{(x)}Φ_x(z) ≤ C₇‖ρ‖_QΦ_Q(z) for all z ∈ ℂ, **(4.2)**
 Σ_x‖ρ'_x‖_xΦ_x(z) ≤ ½‖ρ‖_QΦ_Q(z) for all z ∈ ℂ. **(4.3)**

*Proof of Theorem 2 from Lemma 4.1.* Let ρ⃗ = (ρ_Q) ∈ 𝒳, and let (ψ_Q,μ_Q), (ρ'_{Q,x})_x belong to ρ_Q. Put 𝒮₀ρ⃗ := Σ_Q(ψ_Q,μ_Q) and (𝒯ρ⃗)_x := Σ_Qρ'_{Q,x}. By (4.2), (4.3) with z = z_x these sums converge absolutely in the norms ‖·‖_{(x)} and ‖·‖_x, for every x; and summing (4.2), (4.3) over Q we get ‖𝒮₀ρ⃗‖_𝒴 ≤ C₇‖ρ⃗‖_𝒳, ‖𝒯ρ⃗‖_𝒳 ≤ ½‖ρ⃗‖_𝒳. A test function with compact support in 𝔻∖Z meets only finitely many D_x. So (4.1) may be summed over Q: (ψ,μ) = 𝒮₀ρ⃗ satisfies Δ(ψF)−4Re ∂_z(μf) = Σ_xρ_x−Σ_x(𝒯ρ⃗)_x in 𝒟'(𝔻∖Z). Hence 𝒮 := 𝒮₀Σ_{n≥0}𝒯ⁿ is well defined, ‖𝒮‖ ≤ 2C₇, and (3.2) holds. ∎

## 5. Proof of Lemma 4.1

**5.1 The region T.** We use parameters Λ, R ≥ 100 and r ∈ (0,1/100). They are chosen in this order, and then ε₁; the choice is made in 5.8 and depends on absolute constants only. Let Q ∈ X be fixed. A cell x is *good* if
 S_x < ΛS_Q, d_x > rd_Q, |z_x−z_Q| < Rd_Q.
Q is good (S_Q > 0, because F ≢ 0 has no open set of zeros). Let 𝒞 be the set of all x for which there is a chain Q = x₀ ~ x₁ ~ … ~ x_n = x of good cells. Let ∂𝒞 be the set of all y ∉ 𝒞 with y ~ x for some x ∈ 𝒞, and 𝒞̄ := 𝒞∪∂𝒞. If y ∈ ∂𝒞, then y is not good, so y belongs to at least one of the three sets
 ∂_a = {y ∈ ∂𝒞: S_y ≥ ΛS_Q}, ∂_c = {y ∈ ∂𝒞: |z_y−z_Q| ≥ Rd_Q}, ∂_b = {y ∈ ∂𝒞: d_y ≤ rd_Q, |z_y−z_Q| < Rd_Q}.
Put T⁰ := ∪_{x∈𝒞}D_x and T := T⁰∖∪_{y∈∂𝒞}B_y, and Δ₀ := D(z_Q,25d_Q).

**Lemma 5.1.** Suppose Λ > C₃. (i) For x ∈ 𝒞̄: rd_Q/2 ≤ d_x ≤ Rd_Q, |z_x−z_Q| ≤ 2Rd_Q, S_x ≤ C₃ΛS_Q, S_x ≥ S_Q/C_*; and #𝒞̄ ≤ N_*. (ii) Every cell x with D_x∩Δ₀ ≠ ∅ is in 𝒞; Δ₀ ⊂ T, and D_y∩Δ₀ = ∅ for y ∈ ∂𝒞. (iii) ∂T ⊂ ∪_{y∈∂𝒞}D_y. (iv) |F| < ΛS_Q on T⁰.

*Proof.* (iv) is clear: |F| ≤ S_x on D_x. (i) For x ∈ 𝒞 use Lemma 2.3 (c): d_x ≤ d_Q+10^{-4}Rd_Q. A cell y ∈ ∂𝒞 is a neighbour of some x ∈ 𝒞, so d_y ≥ d_x/1.01, d_y ≤ 1.01d_x, |z_y−z_x| ≤ 2.01d_x, S_y ≤ C₃S_x. The discs D(z_x,d_x/10) are disjoint and lie in D(z_Q,3Rd_Q); this bounds #𝒞̄. A chain in 𝒞̄ from Q to x without repetitions has at most N_* elements, so S_Q ≤ C₃^{N_*}S_x.
(ii) Let D_x∩Δ₀ ≠ ∅. By Lemma 2.3 (c), 0.99d_Q ≤ d_x ≤ 1.01d_Q; |z_x−z_Q| ≤ 27d_Q; D_x ⊂ D(z_Q,30d_Q) ⊂ D(z_Q,δ(z_Q)), so S_x ≤ C₃S_Q < ΛS_Q. So x is good. Δ₀ ∩ Z = ∅ (δ > 0 on Δ₀), so these discs D_x cover the connected set Δ₀, hence any two of them are joined by a chain of such discs. So they all belong to 𝒞. The rest follows.
(iii) Let ζ ∈ ∂T. If ζ ∈ B_y with y ∈ ∂𝒞, we are done. Otherwise ζ ∉ T⁰ and ζ ∈ ∂D_x for some x ∈ 𝒞 (𝒞 is finite). As δ(ζ) > 0, ζ ∈ D_y for some y ∈ X; y ∉ 𝒞, and D_y∩D_x ≠ ∅. So y ∈ ∂𝒞. ∎

**5.2 Exit from T.** Let 𝐁 be a planar Brownian motion, P_ζ its law when it starts at ζ, τ its exit time from T, and ω(E) := P_{z_Q}(𝐁_τ ∈ E) the harmonic measure of T at z_Q. For y ∈ ∂𝒞 put ω_y := ω(3D_y). By Lemma 2.3 (b) a point lies in at most N₀ of the discs 3D_y, so Σ_{y∈∂𝒞}ω_y ≤ N₀.

**Lemma 5.2.** Suppose ‖q‖ ≤ 1/4, Λ > C₃. There is an absolute constant C₈ such that
(i) for ρ > 0: P_{z_Q}(𝐁 leaves D(z_Q,ρd_Q) before the time τ) ≤ C₈(Λ/ρ)^{1/2};
(ii) if |z−z_Q| ≥ 2d_Q, 0 < s ≤ d_Q and ρ ≥ |z−z_Q|/d_Q, then P_{z_Q}(𝐁 hits D̄(z,s) at a time ≤ τ) ≤ C₈(Λ/ρ)^{1/2}+log(2ρ)/log(2ρd_Q/s).

*Proof.* (i) Let u = F/φ₀ (Section 1) and K := {z ∈ 𝔻: |u(z)| ≥ 1.2ΛS_Q}∪(ℂ∖𝔻), a closed subset of ℂ. On T we have |u| ≤ |F|/0.9 < 1.12ΛS_Q, so T∩K = ∅.
 Every component of K is unbounded. Suppose that K₁ is a bounded component. It does not meet the unbounded connected set ℂ∖𝔻, so K₁ is a compact subset of 𝔻, and it has an open neighbourhood N with N̄ ⊂ 𝔻, ∂N∩K = ∅. So |u| < 1.2ΛS_Q on ∂N and |u| ≥ 1.2ΛS_Q on K₁ ⊂ N, a contradiction to the maximum principle for u.
 Let ρ₁ = 160C₁Λδ(z_Q). By Lemma 2.2 with M = 2Λ, either D(z_Q,ρ₁) ⊄ 𝔻, or there is a point in D(z_Q,ρ₁) with |F| ≥ 1.9ΛS_Q, hence |u| ≥ (1.9/1.1)ΛS_Q > 1.2ΛS_Q. In both cases dist(z_Q,K) ≤ ρ₁ = CΛd_Q. So K contains a connected set which joins a point at distance ≤ CΛd_Q from z_Q to ∞. By Beurling's projection theorem (Garnett–Marshall, *Harmonic Measure*, Theorem III.9.2 and Corollary III.9.3), 𝐁 leaves D(z_Q,ρd_Q) before it hits K with probability at most C(Λ/ρ)^{1/2}. Before the time τ, 𝐁 does not hit K.
(ii) By (i) we may consider the event that 𝐁 hits D̄(z,s) before it leaves D(z_Q,ρd_Q) ⊂ D(z,2ρd_Q). Its probability is at most log(2ρd_Q/|z−z_Q|)/log(2ρd_Q/s) ≤ log(2ρ)/log(2ρd_Q/s) (if |z−z_Q| > s; this holds as s ≤ d_Q). ∎

(The exponent ½ is not important. An elementary argument, a loop in every dyadic annulus with probability ≥ p > 0, gives some exponent β > 0, and then the weights Φ_x with an exponent α < β/3 can be used.)

**5.3 The cut-off function.** Let χ := Σ_{x∈𝒞}η_x and Σ₁ := {z ∈ 𝔻∖Z: 0 < χ(z) < 1}. By Lemma 2.3 (d) and Lemma 5.1 (ii), χ = 1 on Δ₀; χ = 0 on D(z_y,d_y/12) for y ∈ ∂𝒞; so supp χ is a compact subset of T.

**Lemma 5.3.** Let ζ ∈ Σ₁. Then there is y ∈ ∂𝒞 with ζ ∈ 0.9D_y. For every such y: D(ζ,d_y/100) ⊂ T∖Δ₀ and G_T(z_Q,ζ) ≤ C₉ω_y, where G_T ≥ 0 is the Green function of T, −ΔG_T(·,ζ) = δ_ζ (zero if the two points lie in different components of T).

*Proof.* As 0 < χ(ζ) < 1 = Σ_xη_x(ζ), there are x ∈ 𝒞 with ζ ∈ 0.9D_x and y ∉ 𝒞 with ζ ∈ 0.9D_y; then x ~ y and y ∈ ∂𝒞. Now let y be any such cell. D(ζ,d_y/100) ⊂ D_x ⊂ T⁰. If B_{y'}, y' ∈ ∂𝒞, meets this disc, then ζ ∈ D_{y'}, d_y ≤ 1.01d_{y'}, |ζ−z_{y'}| ≤ d_{y'}/20+d_y/100 < d_{y'}/12, so χ(ζ) = 0, a contradiction. So D(ζ,d_y/100) ⊂ T, and D_y∩Δ₀ = ∅.
 Let s = d_y/200, h_y(ξ) := P_ξ(𝐁_τ ∈ 3D_y), and |ξ−ζ| = s. Then |ξ−z_y| ≤ 0.905d_y. With probability log(3/0.905)/log 60 > ¼ the process started at ξ hits B_y before it leaves 3D_y. As B_y∩T = ∅, then 𝐁_τ ∈ 3D_y. So h_y(ξ) ≥ ¼. On the other hand G_T(ξ,ζ) is at most the Green function of ℂ∖B_y, which at these points is (2π)^{-1}log|(t²−ξ'ζ̄')/(t(ξ'−ζ'))| ≤ C with t = d_y/20, ξ' = ξ−z_y, ζ' = ζ−z_y. So G_T(·,ζ) ≤ C₉h_y on ∂D(ζ,s), and by the maximum principle this holds in T∖D(ζ,s) (G_T(·,ζ) vanishes at ∂T except for a set of capacity zero). Take the value at z_Q. ∎

**5.4 Weighted sums.**

**Lemma 5.4.** Suppose ‖q‖ ≤ 1/4, Λ > C₃. Let a := Σ_{y∈∂_a}ω_y (a ≤ N₀). For all z ∈ ℂ
 (A) Σ_{y∈∂_a}ω_yΦ_y(z) ≤ C₁₀Λ^{1/6}a^{2/3}Φ_Q(z);
 (C) Σ_{y∈∂_c}ω_yΦ_y(z) ≤ C₁₀Λ^{1/2}R^{-1/3}Φ_Q(z);
 (B) Σ_{y∈∂_b}ω_yΦ_y(z) ≤ ϑΦ_Q(z), where ϑ = ϑ(r;Λ,R) does not depend on q, F, Q, and ϑ → 0 as r → 0 for fixed Λ, R.

*Proof.* For y ∈ ∂𝒞 let R_y := 1+|z_y−z_Q|/d_Q. By (3.1), Φ_y(z) ≤ R_y^{1/6}Φ_Q(z). By Lemma 5.1 (ii), |z_y−z_Q| ≥ 25d_Q; and d_y ≤ d_Q+10^{-4}|z_y−z_Q|. So |ζ−z_Q| ≥ |z_y−z_Q|−3d_y ≥ R_yd_Q/2 for ζ ∈ 3D_y, and by Lemma 5.2 (i)
 Σ_{y∈∂𝒞, R_y≥ρ}ω_y ≤ N₀ω({|ζ−z_Q| ≥ ρd_Q/2}) ≤ C(Λ/ρ)^{1/2} for all ρ > 0. **(5.1)**
(A) Let a > 0, W(ρ) := Σ_{y∈∂_a, R_y≥ρ}ω_y ≤ min(a, C(Λ/ρ)^{1/2}). For ρ₀ > 0
 Σ_{∂_a}ω_yR_y^{1/6} = ∫₀^∞(1/6)ρ^{-5/6}W(ρ)dρ ≤ aρ₀^{1/6}+CΛ^{1/2}ρ₀^{-1/3},
and ρ₀ = Λa^{-2} gives (A). (C) Now R_y ≥ R, so W_c(ρ) := Σ_{y∈∂_c, R_y≥ρ}ω_y ≤ C(Λ/max(ρ,R))^{1/2}, and Σ_{∂_c}ω_yR_y^{1/6} ≤ CΛ^{1/2}R^{-1/2+1/6}.
(B) Let y ∈ ∂_b: d_y ≤ rd_Q, |z_y−z_Q| < Rd_Q. *First case:* |z−z_Q| ≥ 3Rd_Q. Then |z−z_y| ≥ ⅔|z−z_Q| ≥ ½(d_Q+|z−z_Q|), so Φ_y(z) ≤ (2r)^{1/6}Φ_Q(z), and the sum is ≤ N₀(2r)^{1/6}Φ_Q(z). *Second case:* |z−z_Q| < 3Rd_Q. Then Φ_Q(z) ≥ (4R)^{-1/6}. Let s = r^{1/2}d_Q. The y with |z_y−z| ≥ s contribute at most N₀(rd_Q/s)^{1/6} = N₀r^{1/12}. For the y with |z_y−z| < s we have 3D_y ⊂ D(z,4s). If there is such a y, then |z−z_Q| ≥ 24d_Q, and these y contribute at most N₀ω(D(z,4s)) ≤ N₀[C₈(Λ/ρ)^{1/2}+log(2ρ)/log(ρ/(2r^{1/2}))] for every ρ ≥ 3R, by Lemma 5.2 (ii) with 4s in place of s (4s ≤ d_Q if r ≤ 1/16). Altogether we may take
 ϑ := N₀(2r)^{1/6}+N₀(4R)^{1/6}(r^{1/12}+inf_{ρ≥3R}[C₈(Λ/ρ)^{1/2}+log(2ρ)/log(ρ/(2r^{1/2}))]).
Given a bound, choose first ρ and then r. ∎

**5.5 Two cases.** *Case 1:* |F−F(z_Q)| ≤ S_Q/4 on T⁰. *Case 2:* |F(z)−F(z_Q)| > S_Q/4 for some z ∈ T⁰.

**5.6 Case 1.** Suppose Λ > 2C₃. As S_Q = sup_{D_Q}|F| ≤ |F(z_Q)|+S_Q/4, we have |F(z_Q)| ≥ ¾S_Q, so |F| ≥ ½S_Q on T⁰. For x ∈ 𝒞: ½S_Q ≤ S_x ≤ (5/4)S_Q. For y ∈ ∂𝒞 therefore S_Q/(2C₃) ≤ S_y ≤ (5/4)C₃S_Q < ΛS_Q; so ∂_a = ∅.
 Let ρ = a₀+div b ∈ 𝒳_Q. (In this subsection G denotes the following Green potential.) Let G be the solution of ΔG = ρ in T with zero boundary values, that is
 G(ζ) = −∫G_T(ζ,ξ)a₀(ξ)dA(ξ)+∫∇_ξG_T(ζ,ξ)·b(ξ)dA(ξ).
Put w := χG (zero outside T). As χ = 1 on Δ₀ ⊃ supp ρ, and G is smooth (harmonic) in T∖D_Q,
 Δw = ρ−ρ', ρ' := −(2∇χ·∇G+GΔχ), ρ' = 0 a.e. outside Σ₁. **(5.2)**
*Estimate of ρ'.* Let ζ ∈ Σ₁, ζ ∈ 0.9D_y, y ∈ ∂𝒞 (Lemma 5.3), and |ζ'−ζ| ≤ d_y/200. The function G_T(ζ',·) is non-negative and harmonic in Δ₀ = 25D_Q, so on D_Q it is ≤ CG_T(ζ',z_Q) and its gradient is ≤ Cd_Q^{-1}G_T(ζ',z_Q). Hence |G(ζ')| ≤ CS_Q‖ρ‖_QG_T(ζ',z_Q) ≤ C'S_Q‖ρ‖_QG_T(ζ,z_Q) ≤ C''S_Q‖ρ‖_Qω_y (Harnack in D(ζ,d_y/100) and Lemma 5.3). Then also d_y|∇G(ζ)| ≤ CS_Q‖ρ‖_Qω_y, and
 |ρ'(ζ)| ≤ C d_y^{-2}S_Q‖ρ‖_Qω_y for a.e. ζ ∈ Σ₁∩0.9D_y, y ∈ ∂𝒞.
*Decomposition.* For x ∈ X put ρ'_x := η_xρ' (a bounded function with support in D̄(z_x,0.9d_x)), so ρ' = Σ_xρ'_x. If ρ'_x ≠ 0, then at almost every point where ρ'_x ≠ 0 the estimate above holds for some y ∈ ∂𝒞 with y = x or y ~ x. So ‖ρ'_x‖_x ≤ S_x^{-1}d_x²sup|ρ'_x| ≤ C‖ρ‖_QΣ_y(S_Q/S_x)ω_y, summed over these y. As S_y ≤ C₃S_x, Φ_x ≤ 2Φ_y, and every y has at most N₀ neighbours x,
 Σ_x‖ρ'_x‖_xΦ_x(z) ≤ C‖ρ‖_QΣ_{y∈∂𝒞}(S_Q/S_y)ω_yΦ_y(z) for all z ∈ ℂ. **(5.3)**
Here S_Q/S_y ≤ 2C₃ and ∂𝒞 = ∂_b∪∂_c. By Lemma 5.4 the right side is ≤ C(Λ^{1/2}R^{-1/3}+ϑ)‖ρ‖_QΦ_Q(z).

*The pair (ψ,μ).* Put ψ := w/F on T⁰, ψ := 0 elsewhere, and μ := 0. By (5.2), Δ(ψF) = ρ−ρ', which is (4.1). It remains to bound ψ; here the constants may depend on Λ, R, r.
 (α) *|G| ≤ C_*S_Q‖ρ‖_Q in T.* We have T ⊂ D(z_Q,2Rd_Q), so 0 ≤ G_T(ζ,ξ) ≤ ℓ(ζ,ξ) := (2π)^{-1}log(4Rd_Q/|ζ−ξ|). For fixed ζ ∈ T the function ℓ(ζ,·)−G_T(ζ,·) is non-negative and harmonic in T ⊃ Δ₀. Its value at z_Q is ≤ C_*: if |ζ−z_Q| ≥ 2d_Q, already ℓ(ζ,z_Q) ≤ C_*; if |ζ−z_Q| < 2d_Q, use G_T ≥ G_{Δ₀} and ℓ(ζ,z_Q)−G_{Δ₀}(ζ,z_Q) ≤ C_*. So by Harnack's inequality its gradient on D_Q is ≤ C_*/d_Q. Hence |G(ζ)| ≤ sup|a₀|∫_{D_Q}ℓ(ζ,ξ)dA(ξ)+sup|b|∫_{D_Q}(|∇_ξℓ(ζ,ξ)|+C_*/d_Q)dA(ξ) ≤ C_*(d_Q²sup|a₀|+d_Qsup|b|), and we take a representation of ρ for which the norm is almost attained.
 (β) If ζ ∈ supp χ, then |ζ−z_x| ≤ 0.9d_x for some x ∈ 𝒞, and |ζ−z_y| ≥ d_y/12 for all y ∈ ∂𝒞; so D(ζ,d_x/100) ⊂ T as in the proof of Lemma 5.3. Interior estimates for ΔG = a₀+div b in these discs (a₀ bounded, b ∈ C^{1/2}, so G ∈ C^{1,1/2}) and (α) give |w|^{(1)}_{D_v} ≤ C_*S_Q‖ρ‖_Q for all v ∈ X. As |F| ≥ ½S_Q on T⁰ ⊃ supp w and (2.3) holds, |ψ|^{(1)}_{D_v} ≤ C_*‖ρ‖_Q.
 (γ) ψ = 0 on D_v if v ∉ 𝒞̄. For v ∈ 𝒞̄ we have Φ_v ≤ (1+2R)^{1/6}Φ_Q by (3.1), and #𝒞̄ ≤ N_*. This gives (4.2) with a constant C_*. The maps ρ ↦ ψ, ρ ↦ ρ'_x are linear.

**5.7 Case 2.** *Lower bound for the mean height.* Put S_* := Σ_{y∈∂𝒞}ω_yS_y. Suppose ‖q‖Λ ≤ 1. Then
 S_* ≥ c₂S_Q, and S_* ≥ ΛaS_Q. **(5.4)**
The second inequality is clear. For the first one let z* ∈ D̄_Q, |F(z*)| = S_Q. By Kato's inequality Δ|F| ≥ −|q||F| ≥ −‖q‖ΛS_Q in T, so |F|+¼‖q‖ΛS_Q|z|² is subharmonic in T and continuous on T̄. Hence S_Q ≤ ∫_{∂T}|F|dω_{z*}+¼S_Q, where ω_{z*} is the harmonic measure at z*. By Harnack's inequality in Δ₀, ω_{z*} ≤ Cω. By Lemma 5.1 (iii), ∫_{∂T}|F|dω ≤ Σ_{y∈∂𝒞}S_yω(D_y) ≤ S_*. This proves (5.4).
 Put p_y := ω_yS_y/S_* for y ∈ ∂𝒞, so p_y ≥ 0, Σp_y = 1. Let β ∈ C_c^∞(D(0,0.9)), β ≥ 0, ∫β = 1, and β_y(z) := d_y^{-2}β((z−z_y)/d_y). The new sources are
 ρ'_y := p_ym(ρ)β_y (y ∈ ∂𝒞), ρ'_x := 0 (x ∉ ∂𝒞).
Then ‖ρ'_y‖_y ≤ CS_y^{-1}p_y|m(ρ)| ≤ C‖ρ‖_QS_Qω_y/S_*, and by Lemma 5.4 and (5.4)
 Σ_y‖ρ'_y‖_yΦ_y(z) ≤ C‖ρ‖_QΦ_Q(z)[min(1,1/(Λa))Λ^{1/6}a^{2/3}+Λ^{1/2}R^{-1/3}+ϑ],
and min(1,1/(Λa))Λ^{1/6}a^{2/3} ≤ Λ^{-1/2} (consider a ≤ 1/Λ and a ≥ 1/Λ).

*The pair (ψ,μ).* This is the content of the next lemma, which is applied to (x,y) = (Q,y), y ∈ ∂𝒞: if (ψ_y,μ_y) belongs to ρ and the target y, then (ψ,μ) := Σ_{y∈∂𝒞}p_y(ψ_y,μ_y) satisfies (4.1). The cells v which meet the supports satisfy |z_v−z_Q| ≤ 3Rd_Q, and there are at most N₀N_* of them; so (4.2) holds with a constant C_* by (3.1).

**Lemma 5.5 (transport in Case 2).** Let Λ > C₃, R, r be fixed. There are ε₂ > 0 and C_*, depending only on Λ, R, r, such that if ‖q‖ ≤ ε₂ and Q is in Case 2, then for all x, y ∈ 𝒞̄ there is a linear map 𝒳_x ∋ ρ ↦ (ψ,μ), ψ ∈ C¹_c, μ ∈ C_c, supported in ∪_{v∈𝒞̄}1.5D_v, with
 Δ(ψF)−4Re ∂_z(μf) = ρ−m(ρ)β_y and ‖(ψ,μ)‖_{(v)} ≤ C_*‖ρ‖_x for all v ∈ X.

*Proof. Step 1 (a network on which |f| is not small).* For c ∈ (0,10^{-3}r) consider the following statement N(c) about (q,F,Q): there are a connected set O, which is the union of at most c^{-4} discs O_k of radius cd_Q with |f| ≥ cS_Q/d_Q on 2O_k and 2O_k ⊂ ∪_{v∈𝒞̄}1.5D_v, and numbers s_v ∈ [1.1d_v,1.3d_v] (v ∈ 𝒞̄), such that the annuli {| |ζ−z_v|−s_v | ≤ ½cd_Q} are contained in O.
 *Claim:* there are ε₂ > 0 and c_* > 0, depending only on Λ, R, r, such that N(c) holds for some c ≥ c_* whenever ‖q‖ ≤ ε₂ and Q is in Case 2.
 Suppose that the claim is false. Then there are (q_i,F_i,Q_i) in Case 2, ‖q_i‖ → 0, such that N(c) fails for all c ≥ 1/i. Rescale: F̂_i(ζ) = F_i(z_{Q_i}+d_{Q_i}ζ)/S_{Q_i}, and denote by ẑ_v, d̂_v the rescaled centres and sizes of the cells v ∈ 𝒞̄_i. By Lemma 5.1 (i), |ẑ_v| ≤ 2R, r/2 ≤ d̂_v ≤ R, #𝒞̄_i ≤ N_*. After passing to a subsequence we may assume that 𝒞̄_i = {1,…,n} with a fixed n, that 𝒞_i and the relation ~ do not depend on i, and that ẑ_v → z_v^∞, d̂_v → d_v^∞. By (2.2) and Lemma 5.1 (i), |F̂_i| ≤ C₃²Λ on D(ẑ_v,100d̂_v), and |ΔF̂_i| ≤ ‖q_i‖C₃²Λ there. So by (1.1) a subsequence converges in C¹ on a neighbourhood of V := ∪_vD̄(z_v^∞,10d_v^∞) to a harmonic function F^∞. V is connected, because 𝒞̄ is connected with respect to ~ and |z_v^∞−z_w^∞| ≤ d_v^∞+d_w^∞ for v ~ w. By the definition of Case 2, |F^∞(ζ)−F^∞(0)| ≥ ¼ for some ζ ∈ V. So F^∞ is not constant, and f^∞ = 2∂_zF^∞ is holomorphic near V with finitely many zeros in V. The open set V₁ := ∪_vD(z_v^∞,1.4d_v^∞) ⊂ V is connected, and so is V₂ := V₁∖{f^∞ = 0}. Choose s_v ∈ [1.15d_v^∞,1.25d_v^∞] such that the circle γ_v = {|ζ−z_v^∞| = s_v} contains no zero of f^∞, and a compact connected set K ⊂ V₂ which contains all γ_v. Let c > 0 be so small that c < 10^{-3}r, that the closed 3c-neighbourhood of K lies in V₂, that |f^∞| ≥ 2c on it, and that K has a c/8-net 𝒢 ⊂ K with at most c^{-4} points. Let O be the union of the discs D(p,c), p ∈ 𝒢. O is connected (K is connected and every disc meets K) and contains the (7/8)c-neighbourhood of K. For large i, the numbers s_v lie in [1.1d̂_v,1.3d̂_v], the ½c-annuli around the circles {|ζ−ẑ_v| = s_v} lie in O, |f̂_i| ≥ c on the discs D(p,2c), and these discs lie in ∪_v1.5D̂_v. So N(c) holds for (q_i,F_i,Q_i), i large, with a fixed c > 0. This is a contradiction, and the claim is proved.

*Step 2 (transport in O).* Let g ∈ L^∞, g = 0 outside O, ∫g = 0. Then there is μ, depending linearly on g, supported in ∪2O_k, with −4Re ∂_z(μf) = g and ‖(0,μ)‖_{(v)} ≤ C_*S_Q^{-1}d_Q²sup|g| for all v.
 Write g = Σ_kg_k, g_k = g·1_{O_k∖∪_{j<k}O_j}. Let b_k ≥ 0 be a smooth bump in O_k with ∫b_k = 1. If O_k∩O_l ≠ ∅ and m is the midpoint of the centres, then D(m,cd_Q) ⊂ 2O_k∩2O_l; let b_{kl} be a bump in this disc with ∫b_{kl} = 1. The functions g_k−(∫g_k)b_k, b_k−b_{kl}, b_{kl}−b_l are bounded, have mean value zero, and each of them lives in one disc 2O_j. As O is connected, every O_k is joined to the first disc (k = 1) by a chain of intersecting discs. So g = g−(∫g)b₁ is a sum of at most C_* functions of mean zero, each supported in one disc 2O_j. For a disc E and e ∈ L⁴(E), ∫e = 0, Bogovskii's operator gives, linearly in e, a field j ∈ W₀^{1,4}(E;ℝ²) with div j = e, ‖∇j‖₄ ≤ C‖e‖₄; extended by zero, j ∈ C^{1/2}(ℝ²). Put μ = −½j/f. Then −4Re ∂_z(μf) = 2Re ∂_zj = div j = e. As |f| ≥ cS_Q/d_Q on 2O_j and by (2.3), |μ| and its scaled Hölder norm are ≤ C_*S_Q^{-1}d_Q²sup|g|. Add up.

*Step 3 (from ρ to the network, and back).* Let v ∈ 𝒞̄ and ρ ∈ 𝒳_v. Let G_v solve ΔG_v = ρ in 1.5D_v, G_v = 0 on the boundary. Let χ_v be a smooth function of |ζ−z_v| with χ_v = 1 for |ζ−z_v| ≤ s_v−½cd_Q, χ_v = 0 for |ζ−z_v| ≥ s_v+½cd_Q, and w_v := χ_vG_v. Since supp ρ ⊂ D_v and s_v ≥ 1.1d_v, Δw_v = ρ−ρ^♯, where ρ^♯ = −(2∇χ_v·∇G_v+G_vΔχ_v) is supported in the annulus, hence in O, |ρ^♯| ≤ C_*S_Qd_Q^{-2}‖ρ‖_v, and m(ρ^♯) = m(ρ) because ∫Δw_v = 0. Also |w_v|^{(1)} ≤ C_*S_Q‖ρ‖_v at the scale d_v. If the cell v is of type P, put (ψ_v,μ_v) := (w_v/F,0); if it is of type G, put (ψ_v,μ_v) := (0,−∂_z̄w_v/f). In both cases Δ(ψ_vF)−4Re ∂_z(μ_vf) = Δw_v = ρ−ρ^♯, and by (2.3), (2.4) the norms are ≤ C_*‖ρ‖_v.
 For given x, y apply this to ρ ∈ 𝒳_x and to β_y ∈ 𝒳_y (‖β_y‖_y ≤ C/S_y ≤ C_*/S_Q), and write
 ρ−m(ρ)β_y = (ρ−ρ^♯)+(ρ^♯−m(ρ)β_y^♯)−m(ρ)(β_y−β_y^♯).
The bracket in the middle has mean value zero and lives in O: Step 2. ∎

**5.8 Choice of the parameters.** In both cases we have shown: if ‖q‖ ≤ 1/4, ‖q‖Λ ≤ 1, Λ > 2C₃, and in Case 2 also ‖q‖ ≤ ε₂(Λ,R,r), then
 Σ_x‖ρ'_x‖_xΦ_x(z) ≤ C₁₁(Λ^{-1/2}+Λ^{1/2}R^{-1/3}+ϑ(r;Λ,R))‖ρ‖_QΦ_Q(z) for all z ∈ ℂ,
with an absolute constant C₁₁. Choose Λ ≥ 100, Λ > 2C₃, with C₁₁Λ^{-1/2} ≤ 1/6; then R ≥ 100 with C₁₁Λ^{1/2}R^{-1/3} ≤ 1/6; then r < 1/100 with C₁₁ϑ(r;Λ,R) ≤ 1/6; and finally ε₁ := min(1/4, 1/Λ, ε₂(Λ,R,r)). Now Λ, R, r, ε₁ are absolute constants, all constants C_* are absolute constants, and (4.1)–(4.3) hold. This proves Lemma 4.1 and Theorem 2. ∎

## 6. The map h

Let 𝖢ω(z) = −π^{-1}∫ω(ζ)(ζ−z)^{-1}dA(ζ), 𝖡ω = ∂_z𝖢ω (Cauchy and Beurling transforms), so ∂_z̄𝖢ω = ω. For discs D_j = D(z_j,d_j) write Φ_j(z) = (d_j/(d_j+|z−z_j|))^{1/6}. For v ∈ C^{1/2}(ℂ) with v = 0 outside D_j let |v|_* = sup|v|+d_j^{1/2}[v]_ℂ.

**Lemma 6.1.** For K ≥ 1 there are κ₁ > 0 and C, depending only on K, with the following property. Let D_j = D(z_j,d_j) ⊂ D(0,4), j ∈ J, be countably many discs with
 d_j ≤ Kd_i+|z_j−z_i|/10 for all i, j ∈ J. **(6.1)**
Let μ_j ∈ C^{1/2}(ℂ), μ_j = 0 outside D_j, e_j := |μ_j|_*, κ := sup_{z∈ℂ}Σ_je_jΦ_j(z) ≤ κ₁. Then μ := Σμ_j converges absolutely, |μ| ≤ 2κ, and the principal solution g(z) = z+O(1/|z|) of g_z̄ = μg_z, a quasiconformal homeomorphism of ℂ, satisfies |g(z)−z| ≤ Cκ, |g_z̄| ≤ Cκ a.e., and g_z = 1+γ a.e., where |γ| ≤ Cκ on ℂ and |γ|_{D_*} ≤ Cκ for every disc D_* = D(z_*,d_*) with d_* ≤ Kd_i+|z_*−z_i|/10 for all i ∈ J.

*Proof.* Let D_* be such a disc. For z ∈ D_* we have d_* ≤ Kd_i+(|z−z_i|+d_*)/10, so
 d_* ≤ 2K(d_i+|z−z_i|) for z ∈ D_*, i ∈ J; **(6.2)**
in particular d_i+|z−z_i| changes on D_* at most by the factor 1+4K.
(a) Let ω_i ∈ C^{1/2}(ℂ), ω_i = 0 outside D_i. Then |𝖡ω_i(z)| ≤ C|ω_i|_*(d_i/(d_i+|z−z_i|))² for all z ∈ ℂ, and |𝖡ω_i|_{D_*} ≤ C(K)|ω_i|_*·inf_{D_*}(d_i/(d_i+|z−z_i|))². Indeed, sup|𝖡ω_i| ≤ C|ω_i|_* and [𝖡ω_i]_ℂ ≤ C[ω_i]_ℂ are classical, and for |z−z_i| ≥ 3d_i we have |𝖡ω_i(z)| ≤ Cd_i²sup|ω_i|·|z−z_i|^{-2}, |∂_z𝖡ω_i(z)| ≤ Cd_i²sup|ω_i|·|z−z_i|^{-3}, ∂_z̄𝖡ω_i(z) = 0. This gives the first bound. If D_*∩3D_i = ∅, then d_*^{1/2}[𝖡ω_i]_{D_*} ≤ 2d_*sup_{D_*}|∂_z𝖡ω_i|, and (6.2) gives the second bound. If D_*∩3D_i ≠ ∅, then d_* ≤ 8Kd_i, the quotient d_i/(d_i+|z−z_i|) is ≥ c(K) on D_*, and d_*^{1/2}[𝖡ω_i]_{D_*} ≤ C(K)d_i^{1/2}[ω_i]_ℂ.
(b) Let 𝒲 be the Banach space of the families ω⃗ = (ω_j), ω_j ∈ C^{1/2}(ℂ), ω_j = 0 outside D_j, with |||ω⃗||| := sup_zΣ_j|ω_j|_*Φ_j(z) < ∞. As (d_i/(d_i+|z−z_i|))² ≤ Φ_i(z), (a) gives
 Σ_i|𝖡ω_i(z)| ≤ C|||ω⃗||| (z ∈ ℂ), Σ_i|𝖡ω_i|_{D_*} ≤ C(K)|||ω⃗|||. **(6.3)**
By (6.1) this holds for D_* = D_j. For a function v on D_j we have |μ_jv|_* ≤ Ce_j|v|_{D_j}, because μ_j vanishes outside D_j. So for small κ the map ω⃗ ↦ (μ_j(1+Σ_i𝖡ω_i))_j is a contraction in the ball {|||ω⃗||| ≤ Cκ} of 𝒲. Let ω⃗ be the fixed point and ω := Σω_j. As Φ_j ≥ ½ on D_j, Σ|ω_j| ≤ 2|||ω⃗|||, and likewise |μ| ≤ 2κ. The series Σω_j converges in L²(ℂ), so 𝖡ω = Σ𝖡ω_i =: γ a.e., and ω = μ(1+𝖡ω) a.e. Put g := z+𝖢ω. Then g_z̄ = ω, g_z = 1+γ, g_z̄ = μg_z, and g(z)−z → 0 as z → ∞. So g is the principal solution (uniqueness and the homeomorphism property: measurable Riemann mapping theorem). |g(z)−z| = |𝖢ω(z)| ≤ C sup|ω|, and (6.3) gives the bounds for γ. ∎

**Lemma 6.2.** For K ≥ 1 there are κ₂ > 0 and C, depending only on K, with the following property. Let D_j = D(z_j,d_j), j ∈ J, be countably many discs with
 ½ ≤ |z_j| < 1, d_j ≤ (1−|z_j|)/100, d_j ≤ Kd_i+|z_j−z_i|/100 for all i, j.
Let μ_j, e_j, κ be as in Lemma 6.1, κ ≤ κ₂, μ = Σμ_j. Then there is a quasiconformal homeomorphism g of 𝔻 onto 𝔻 with g(0) = 0, g_z̄ = μg_z a.e., ‖Dg−I‖ ≤ Cκ a.e. in 𝔻, such that g_z coincides a.e. with a function 1+γ, where |γ|_{D_*} ≤ Cκ for every disc D_* = D(z_*,d_*) with |z_*| < 1, d_* ≤ (1−|z_*|)/100 and d_* ≤ Kd_i+|z_*−z_i|/10 for all i.

*Proof.* Reflection: let z_j^♯ := 1/z̄_j, d_j^♯ := 8d_j, and μ_j^♯(z) := (z/z̄)²·conj(μ_j(1/z̄)) for |z| > 1, μ_j^♯ := 0 for |z| ≤ 1. For z' ∈ D_j, |1/z̄'−1/z̄_j| = |z'−z_j|/(|z'||z_j|) ≤ 4.1d_j. So μ_j^♯ = 0 outside D_j^♯ := D(z_j^♯,d_j^♯), and |μ_j^♯|_* ≤ Ce_j.
 *The family {D_j}∪{D_j^♯} satisfies (6.1).* We have |z_j^♯−z_i^♯| ≥ |z_j−z_i|, so 8d_j ≤ K·8d_i+(8/100)|z_j^♯−z_i^♯|. Next d_j ≤ (1−|z_j|)/100 ≤ |z_j−z_i^♯|/100, and 8d_j ≤ (8/100)(1−|z_j|) ≤ (8/100)|z_j^♯−z_i|, as |z_j^♯| = 1/|z_j| ≥ 2−|z_j|.
 *Weights.* For |z| ≤ 1: |z−z_j^♯| = |1−z̄_jz|/|z_j| ≥ |1−z̄_jz| ≥ |z−z_j|. For |z| > 1 put z° = 1/z̄; then |z−z_j| ≥ |z°−z_j| (the same inequality with z° and z_j exchanged) and |z−z_j^♯| = |z°−z_j|/(|z°||z_j|) ≥ |z°−z_j|. So the sum of the weighted norms of the whole family is ≤ Cκ on ℂ.
 Let g₁ be the principal solution for μ^♮ := Σ(μ_j+μ_j^♯) (Lemma 6.1) and g := (g₁−g₁(0))/(g₁(1)−g₁(0)); here |g₁(1)−g₁(0)−1| ≤ Cκ. g is a quasiconformal homeomorphism of the sphere with coefficient μ^♮, which fixes 0, 1, ∞. The map g^♮(z) := 1/conj(g(1/z̄)) fixes 0, 1, ∞, too, and its coefficient is (z/z̄)²conj(μ^♮(1/z̄)) = μ^♮(z). By uniqueness g^♮ = g. So |g| = 1 on the unit circle, and g maps 𝔻 onto 𝔻. The estimates follow from Lemma 6.1; the discs D_* are admissible there because |z_*−z_i^♯| ≥ 1−|z_*| ≥ 100d_*. ∎

**6.3 Proof of Proposition 3.3 (without the C¹ statement).** Let μ_x := η_xμ (zero outside D_x), e_x := |μ_x|_* ≤ C|μ|_{D_x}. Then μ = Σ_xμ_x a.e. and Σ_xe_xΦ_x(z) ≤ Cκ on ℂ. By (2.1), d_x ≤ 10^{-7}(1−|z_x|) and d_x ≤ d_y+10^{-4}|z_x−z_y|. Let X₂ := {x: |z_x| ≥ 2/3}, X₁ := X∖X₂, μ^{(i)} := Σ_{x∈X_i}μ_x.
 *Step 1.* Lemma 6.2 (K = 1, J = X₂) gives G₂: 𝔻 → 𝔻 with coefficient μ^{(2)}, G₂(0) = 0, ‖DG₂−I‖ ≤ Cκ, and |(G₂)_z−1|_{D_x} ≤ Cκ for **all** x ∈ X. So G₂ and G₂^{-1} are (1+Cκ)-Lipschitz and |G₂(z)−z| ≤ Cκ.
 *Step 2.* For x ∈ X₁ put
 ν_x := [μ_x·(1−conj(μ^{(2)})μ)^{-1}·(G₂)_z/conj((G₂)_z)]∘G₂^{-1}, ν := Σ_{x∈X₁}ν_x.
If G₁ is a quasiconformal homeomorphism of 𝔻 onto 𝔻 with coefficient ν, then the coefficient of G₁∘G₂ is (μ^{(2)}+t)/(1+conj(μ^{(2)})t) with t = μ^{(1)}/(1−conj(μ^{(2)})μ) = (μ−μ^{(2)})/(1−conj(μ^{(2)})μ), and this is μ. On D_x only the μ_y with y ~ x are different from 0, so |μ|_{D_x}, |μ^{(2)}|_{D_x} ≤ Cκ. Hence ν_x = 0 outside D(z'_x,d_x), z'_x := G₂(z_x), and |ν_x|_* ≤ Ce_x (scale d_x). Also |z'_x| < 0.7.
 *Step 3.* Let M(z) = (z+t₀)/(1+t₀z), t₀ = 19/20, an automorphism of 𝔻. On D̄(0,¾) we have ½ < 0.69 ≤ |M| ≤ 0.993, 0.03 ≤ |M'| ≤ 1.2, and |M(z)−M(z')| = |M'(z)M'(z')|^{1/2}|z−z'|. Put N = M^{-1}, w_x := M(z'_x), and ν̂_x := (ν_x∘N)·conj(N')/N' for x ∈ X₁. This is zero outside D(w_x,2d_x), and |ν̂_x|_* ≤ Ce_x. The discs D(w_x,2d_x), x ∈ X₁, satisfy the hypotheses of Lemma 6.2 with K = 1: 2d_x ≤ 2·10^{-7} ≤ (1−|w_x|)/100, and |z_x−z_y| ≤ 40|w_x−w_y| gives 2d_x ≤ 2d_y+2·10^{-4}·40|w_x−w_y|. *Weights:* for w ∈ ℂ let w' = M(G₂(z)) be the point of the closed disc M(D̄(0,¾)) nearest to w; then |w−w_x| ≥ |w'−w_x| ≥ c|z−z_x|, so the weight of D(w_x,2d_x) at w is ≤ CΦ_x(z). So the weighted sum for the ν̂_x is ≤ Cκ, and Lemma 6.2 gives G̃: 𝔻 → 𝔻 with coefficient Σν̂_x, G̃(0) = 0, ‖DG̃−I‖ ≤ Cκ. Then G₁ := N∘G̃∘M maps 𝔻 onto 𝔻 and has the coefficient ν. As M, N are smooth on 𝔻̄ and |G̃(w)−w| ≤ Cκ, ‖DG₁−I‖ ≤ Cκ.
 *Step 4.* g := G₁∘G₂ maps 𝔻 onto 𝔻, has the coefficient μ, ‖Dg−I‖ ≤ Cκ, and a := g(0) satisfies |a| ≤ Cκ. Put h := (g−a)/(1−āg). Then h(𝔻) = 𝔻, h(0) = 0, h_z̄ = μh_z and ‖Dh−I‖ ≤ C₆κ a.e. in 𝔻.
 *Regularity off Z.* As μ ∈ C^{1/2}_loc(𝔻∖Z), h ∈ C^{1,1/2}_loc(𝔻∖Z) (classical regularity of solutions of the Beltrami equation with Hölder continuous coefficient; for instance Astala–Iwaniec–Martin, *Elliptic partial differential equations and quasiconformal mappings in the plane*, Theorem 15.0.7). So ‖Dh−I‖ ≤ C₆κ everywhere in 𝔻∖Z. The points of Z are treated in Section 7. ∎

## 7. The critical zeros

**Lemma 7.1.** Let z₀ ∈ Z. (i) z₀ is an isolated point of Z, and there are c > 0, s₀ > 0 (depending on F and z₀) with d(z) ≥ c|z−z₀| for |z−z₀| < s₀. (ii) For Y ∈ 𝒴, Σ_{x: |z_x−z₀|<s}‖Y‖_{(x)} → 0 as s → 0. In particular ψ(z) → 0 and μ(z) → 0 as z → z₀, z ∉ Z, if Y = (ψ,μ).

*Proof.* (i) By the theorem of Hartman and Wintner there are an integer k ≥ 1 and a complex number a ≠ 0 such that F = P+o(|z−z₀|^k), ∇F = ∇P+o(|z−z₀|^{k−1}) as z → z₀, where P(z) := Re(a(z−z₀)^k) (F ≢ 0 cannot vanish of infinite order). Here k ≥ 2, since ∇F(z₀) = 0. As |∇P(z)| = k|a||z−z₀|^{k−1}, z₀ is isolated in Z. Let t = |z−z₀|, ρ = θt with small θ = θ(k). For |ζ| ≤ 2ρ we have |P(z+ζ)−P(z)| ≤ |a|t^k((1+2θ)^k−1) ≤ |a|t^k(2kθ+C_kθ²), whereas 4ρ|∇P(z)| = 4kθ|a|t^k. So sup_{D(z,2ρ)}|P| ≤ 4(|P(z)|+ρ|∇P(z)|)−kθ|a|t^k if θ is small. For fixed θ and small t the error terms o(t^k) do not matter: D(z,θt) is simple for F. So d(z) = c₀δ(z) ≥ c₀θt.
(ii) If |z_x−z₀| < s₀, then Φ_x(z₀) ≥ (c/(1+c))^{1/6}. So Σ_{|z_x−z₀|<s₀}‖Y‖_{(x)} ≤ C(F,z₀)‖Y‖_𝒴 < ∞, and the sum over |z_x−z₀| < s tends to 0. If z → z₀ and z ∈ D_x, then d_x ≤ 10^{-4}|z_x−z₀| (d is 10^{-4}-Lipschitz and tends to 0 at z₀), so z_x → z₀, and |ψ(z)|+|μ(z)| ≤ ‖Y‖_{(x)}. ∎

**7.2 End of the proof of Proposition 3.3.** Let z₀ ∈ Z and let s > 0 be small. Let X(s) := {x: |z_x−z₀| < s} and τ(s) := Σ_{x∈X(s)}|η_xμ|_*. By Lemma 7.1 (ii), τ(s) → 0. In D(z₀,s/2) we have μ = μ_s := Σ_{x∈X(s)}η_xμ a.e. Let g_s be the principal solution for μ_s. By Lemma 6.1 (K = 1; Φ_x ≤ 1), ‖Dg_s−I‖ ≤ Cτ(s) a.e. in ℂ. The map H := h∘g_s^{-1} is conformal in g_s(D(z₀,s/2)) ⊃ D(w₀,s/3), w₀ := g_s(z₀), and |H'| ≤ ‖Dh‖‖Dg_s^{-1}‖ ≤ 3. So |H''| ≤ 18/s in D(w₀,s/6). For 0 < θ ≤ 1/10 and almost all z ∈ D(z₀,θs), Dh(z) = H'(g_s(z))Dg_s(z) (complex numbers acting by multiplication) differs from H'(w₀) by at most C(θ+τ(s)). So the oscillation of Dh in D(z₀,θs)∖Z is ≤ C(θ+τ(s)). Let first s → 0 and then θ → 0: Dh has a limit L₀ at z₀, and L₀ is multiplication by a complex number. As h is Lipschitz, h is differentiable at z₀ with differential L₀. So h ∈ C¹(𝔻), ‖Dh−I‖ ≤ C₆κ everywhere, and for C₆κ₀ < ½ the bijection h is a C¹ diffeomorphism. ∎

This completes the proof of Theorem 1. ∎

## 8. Remarks

(1) *What is answered.* The question of the source, read literally (φ a positive function with C^{-1} ≤ φ ≤ C, chosen together with h after F; U harmonic in 𝔻; h a homeomorphism of 𝔻; ‖q‖ small), has the answer yes, for C¹ maps and hence for Lipschitz maps, with C(‖q‖) = 1+C‖q‖. The restatement of the sheet, in which φ has to solve Δφ+qφ = 0 as well, is not answered. In fact the φ of Theorem 1 is in general not a solution: by (A3) of the sheet there are small constants q = λ and solutions F for which no solution φ with |φ−1| ≤ C|λ| admits a (1+M|λ|)-bi-Lipschitz h.
(2) *Smoothness of q is not used,* only |ΔF| ≤ ε₀|F| a.e. and F ∈ W^{2,p}_loc for some p > 2.
(3) *Area estimates.* {F > 0} = h^{-1}({U > 0}), h(0) = 0, and the Jacobian of h is close to 1. So estimates for harmonic functions pass to F without any loss; this is the application named in the source (Theorems 3.2 and 1.4 there without the factor √loglog). The nodal set of F is the image of the nodal set of a harmonic function under a C¹ diffeomorphism that is C⁰-close and C¹-close to the identity.
(4) *Why the freedom of φ is essential.* If φ is prescribed, then ψ is not at our disposal, and a source can be moved with μ only, that is, by flows j = −μf with |j| ≤ C|∇F|. This is impossible through regions where F is almost constant and ≠ 0; this is the origin of (A1) and (A4) on the sheet. In the proof above such regions are crossed with ψ (Case 1).
(5) *Weights.* The exponent 1/6 of the weights Φ_x must be smaller than a third of the exponent in Lemma 5.2 (i). With the natural exponent 2 of the Beurling kernel the one-step inequality (4.3) is false: a cell x at distance ρd_Q may carry the fraction ≈ ρ^{-1/2} of the source, while Φ_Q(z_x) ≈ ρ^{-2}.

## 9. Ledger

| Item | Status | Depends on |
|---|---|---|
| Lemmas 2.1–2.3 (scale, growth, cells) | proved | interior estimates, unique continuation |
| Lemma 3.1 (exact equation) | proved (also checked symbolically for an explicit h and U) | Stoilow factorization |
| Proposition 3.2 (nonlinear problem) | proved from Theorem 2 | Banach fixed point |
| Lemmas 5.1–5.4 (region T, exit probabilities, sums) | proved | maximum principle for F/φ₀, Beurling's projection theorem |
| Case 1, Case 2, Lemma 5.5 (one step) | proved | Harnack, Kato, compactness, Bogovskii operator |
| Theorem 2 (linear problem) | proved | Lemma 4.1 |
| Lemmas 6.1, 6.2, Proposition 3.3 (the map) | proved | measurable Riemann mapping theorem, Hölder bounds for the Beurling transform |
| C¹ at the critical zeros (Section 7) | proved | expansion of solutions at a zero (Hartman–Wintner, Bers) |
| Theorem 1 | proved | all of the above |
| φ a solution of the same equation, chosen after F | open (not treated) | – |

No numerics were used. Not yet audited by other readers.

## 10. Points that a hostile reader should attack first

1. *Order of the constants.* C₁ → A, C₂ → c₀ → c₁, C₃, N₀ → C₈, C₉, C₁₀, C₁₁ (all independent of Λ, R, r) → Λ → R → r → ε₂ (compactness) → ε₁ → C_*, C₇, C₄ → ε₀. In particular C₁₁ in 5.8 must not depend on Λ, R, r.
2. Lemma 2.2 and Lemma 5.2 (i): near every cell Q (at distance ≤ CΛd_Q) there is a point of the set {|F| ≥ 1.2·1.1ΛS_Q} or of the unit circle, and this set is joined to the circle. This gives the decay (Λ/ρ)^{1/2} of the exit probabilities.
3. Lemma 5.3: the lower bound of ω_y by the Green function uses the removed cores B_y (T alone could have small exit probability near a cell y ∈ ∂𝒞, if D_y were covered by cells of 𝒞).
4. (4.3) must hold for every z ∈ ℂ, also for z close to a small cell (Lemma 5.4 (B)) and for z near a far cell (Lemma 5.4 (C)).
5. Case 2: the target distribution p_y ∝ ω_yS_y; the lower bounds (5.4); smallness of the part with S_y ≥ ΛS_Q (Lemma 5.4 (A) with the factor S_Q/S_*).
6. Lemma 5.5: for q ≠ 0 the gradient of F may vanish on curves; this is excluded in Case 2 for ‖q‖ ≤ ε₂ by comparison with the harmonic limit. Here ε₂ depends on Λ, R, r only.
7. Proposition 3.2: the quadratic terms are estimated cell by cell, ‖Y‖²_{(x)} ≤ ‖Y‖_𝒴‖Y‖_{(x)}; the L^∞-norm of (ψ,μ) alone would not be enough.
8. Lemma 6.1: the full derivative g_z−1 is bounded, not only its real part, because the sum Σe_xΦ_x(z) controls the Beurling transform absolutely.
9. Lemma 6.2 and the splitting in 6.3: behaviour at the unit circle, h(𝔻) = 𝔻.
10. Section 7: continuity of Dh at the points of Z.

## 11. Literature and credit

* Question, factorization with a quasiconformal h, and motivation: Nazarov, Polterovich, Sodin, Amer. J. Math. 127 (2005), 879–910, Lemmas 3.3, 3.4 and Section 7.1; see also Alessandrini, Magnanini, SIAM J. Math. Anal. 25 (1994).
* This project: the reformulation with a free positive φ, the idea of moving the mismatch from cell to cell with harmonic measure in regions with F ≈ const and with μ elsewhere, and a plan of the linear part are in `../bilipschitz-factorization-3/constructor_A.md`, Steps 9–14 (read before this work); suggestions of the coordinator (decay in the physical scale). New here: the exact nonlinear equation (3.4) with free ψ and a fixed point argument (no path in time, no regularity in time), the cells of Section 2, the ℓ¹-type norms with weights of small exponent, the proof of the one-step lemma, the Lipschitz (not only strain) bound for the map, h(𝔻) = 𝔻, and the C¹ statement.
* Tools: Beurling's projection theorem [Garnett–Marshall, Harmonic Measure, Theorem III.9.2, Corollary III.9.3]; Bogovskii's operator; measurable Riemann mapping theorem, Stoilow factorization and Schauder regularity for the Beltrami equation [Astala, Iwaniec, Martin 2009, Chapter 5, Theorem 15.0.7]; expansions at zeros [Hartman, Wintner 1953; Bers 1955].
* Novelty: new as far as I can tell. Four web searches of 29 December 2026 (bi-Lipschitz or C¹ versions of the factorization, nodal sets of Schrödinger solutions and of harmonic functions in the plane) found only papers that use the quasiconformal factorization (for instance Roy-Fortin, Anal. PDE 8 (2015); Logunov, Malinnikova, Nadirashvili, Nazarov, Invent. Math. 241 (2025)) and the statement of the question in the source.

## 12. Proposed sheet text (LaTeX)

```latex
\begin{theorem*}[A5: the question of the source, $\varphi$ a positive function]
There are absolute constants $\varepsilon_0>0$ and $C$ with the following property. If $\|q\|\le\varepsilon_0$ and $F\not\equiv0$ is a real solution of
$\Delta F+qF=0$ in $\mathbb D$, then $F=\varphi\cdot(U\circ h)$ with a harmonic function $U\colon\mathbb D\to\R$, a $C^1$ diffeomorphism $h$ of $\mathbb D$
onto $\mathbb D$, $h(0)=0$, and a continuous function $\varphi$ such that
\[
 \|dh-I\|\le C\|q\|,\qquad |\varphi-1|\le C\|q\|\qquad\text{in }\mathbb D .
\]
In particular $\|dh\|,\|dh^{-1}\|\le1+C'\|q\|$.
\end{theorem*}
\noindent So the printed question has the answer yes. Here $\varphi$ is a positive function with two-sided bounds, as in the first arXiv version of the source; it is
chosen after $F$, and in general it does not solve the equation. For a solution $\varphi$ given before $F$ the answer is no (A1).

\noindent\emph{Idea of the proof.} Put $G=(1+\psi)F$, $f=2\partial_zF$, and let $\mu$ be the Beltrami coefficient of $h$. Then $G\circ h^{-1}$ is harmonic if and
only if $\Delta(\psi F)-4\operatorname{Re}\partial_z(\mu f)=qF+4\operatorname{Re}\partial_z\mathcal N$, where $\mathcal N$ is quadratic in $(\mu,\psi,\nabla\psi)$.
The disc is divided into cells $D(z_x,d_x)$ on which $F$ is almost constant or almost linear at the scale $d_x$. The unknowns are measured by
$\sup_z\sum_xe_x\bigl(d_x/(d_x+|z-z_x|)\bigr)^{1/6}$, where $e_x$ is a scaled H\"older norm on the cell $x$. In this norm the quadratic term is again an admissible
source, and the Beurling transform of $\mu$ is bounded, so that $h$ is Lipschitz. For the linear problem a source in a cell is moved to other cells by means of
harmonic measure: with $\psi$ (Green's function) if $F$ is almost constant around the cell, with $\mu$ otherwise. The set where $|F|$ is much larger than in the
cell is close to the cell and connected with the unit circle; so by Beurling's theorem far cells get little, and the total weighted strength decreases by the factor $\frac12$ in every step.
Banach's fixed point theorem gives $(\psi,\mu)$.
```

## 13. History of this file
First complete version: Tuesday 29 December 2026, 19:15 PT. Written from scratch after reading the sheet, `constructor_A.md` (Steps 1–14), `IDEAS.md` and Part V of `constructor_B.md` in `../bilipschitz-factorization-3/`.
