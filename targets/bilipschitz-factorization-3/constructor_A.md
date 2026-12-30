Curated by Paata Ivanisvili

# N082, third folder, constructor A: the map h in F = φ·(U∘h) can be chosen bi-Lipschitz with controlled differential

Tuesday 29 December 2026, evening, PT. The working log (ideas, failed lines, heuristics) is in `log_A.md`; it is not needed for the proof.

## 0. Status and claims

**Status: complete written proof of a positive answer to the question of Nazarov, Polterovich and Sodin as it is printed in the source** (φ = a positive function with two-sided bounds). No outside check yet.

### Notation
𝔻 = {|z| < 1}, r𝔻 = {|z| < r}, D(z,s) = open disc, dA = area. For a real function F: f = 2∂_zF = F_x − iF_y. Complex numbers are identified with vectors, V·∇F = Re(Vf). A homeomorphism h is L-bi-Lipschitz on X if L^{-1}|z_1−z_2| ≤ |h(z_1)−h(z_2)| ≤ L|z_1−z_2| for z_1, z_2 ∈ X. "Solution of ΔF + qF = 0" with q ∈ L^∞ means F ∈ W^{2,2}_loc and the equation a.e.; then F ∈ W^{2,p}_loc for all p < ∞ and F ∈ C^{1,β}_loc for all β < 1. All solutions are real. C, c denote positive absolute constants.

### Theorem 1 (main theorem)
There are absolute constants ε_0 > 0, α ∈ (0,1) and C_0 < ∞ with the following property. Let q ∈ L^∞(𝔻) be real, ‖q‖ := sup|q| ≤ ε_0, and let F ≢ 0 be a real solution of ΔF + qF = 0 in 𝔻. Then there are
- a harmonic function U: 𝔻 → ℝ,
- a homeomorphism h of the closed disc onto itself, h(𝔻) = 𝔻, h(0) = 0, of class C^{1,α} up to the boundary, with ‖h − id‖_{C^{1,α}(𝔻̄)} ≤ C_0‖q‖ ≤ ½,
- a function φ ∈ C^α(𝔻̄) with ‖φ − 1‖_{C^α(𝔻̄)} ≤ C_0‖q‖ ≤ ½,

such that **F = φ·(U∘h) in 𝔻**. In particular h is a C¹-diffeomorphism of the closed disc, ‖dh‖, ‖dh^{-1}‖ ≤ 1 + 2C_0‖q‖ everywhere, h is (1+2C_0‖q‖)-bi-Lipschitz, and ½ ≤ φ ≤ 3/2. (‖u‖_{C^α} = sup|u| + sup|u(z)−u(z')||z−z'|^{-α}, ‖u‖_{C^{1,α}} = sup|u| + ‖Du‖_{C^α}.)

### Theorem 2 (the linear theorem)
For μ ∈ L^∞(𝔻), complex valued, put
 𝒞μ(z) = (1/π)∫_𝔻 μ(ζ)/(z−ζ) dA(ζ), V_0(z) = 𝒞μ(z) − (z³/π)∫_𝔻 conj(μ(ζ))/(1−conj(ζ)z) dA(ζ),
 𝒱μ(z) = V_0(z) − V_0(0) + conj(V_0(0))·z².
Then V = 𝒱μ is continuous on the closed disc, V_{z̄} = μ in 𝔻, V(0) = 0, and Re(z̄V(z)) = 0 for |z| = 1 (Section 1).

*There are absolute constants ε_1 > 0, α ∈ (0,1), C_2 < ∞ such that the following holds. Let Q ∈ L^∞(𝔻) be real with |Q| ≤ ε_1, let F ≢ 0 be a real solution of ΔF + QF = 0 in 𝔻, and let e ∈ L^∞(𝔻) be real. Then there are a real function ψ and a complex function μ in C^α(𝔻̄), which vanish on the circle, such that*
 L_F(ψ,μ) := Δ(ψF) + QψF + 4Re ∂_z(μf) = eF in the sense of distributions in 𝔻, (0.1)
 ‖ψ‖_{C^α(𝔻̄)} + ‖μ‖_{C^α(𝔻̄)} + ‖∂_z𝒱μ‖_{C^α(𝔻̄)} ≤ C_2‖e‖_∞. (0.2)

So V = 𝒱μ is a vector field of class C^{1,α} on the closed disc, with DV = O(‖e‖_∞). (0.1) is the linearization of F = φ·(U∘h): ψ is the change of φ and V the change of h.

### Comparison with the source, word by word
Source: Amer. J. Math. 127 (2005), §7.1, p. 30 of arXiv v2: "for any solution F to the Schrödinger equation ΔF + qF = 0 in the disc 𝔻 with small smooth potential q, there exist a harmonic function U: 𝔻 → ℝ, a positive function φ, and a quasi-conformal homeomorphism h of 𝔻 such that F = φ·(U∘h). It remains unclear to us whether h can be chosen to be C¹-smooth (or Lipschitz) with controlled differential: ‖dh‖, ‖dh^{-1}‖ ≤ C(‖q‖)." In v1 (p. 31): "a positive function φ, 0 < C^{-1}(ε) ≤ φ ≤ C(ε)", and ‖dh‖, ‖dh^{-1}‖ ≤ C(ε) for ‖q‖ ≤ ε.

| Source | Theorem 1 |
|---|---|
| any solution F, small smooth potential q | any real solution F ≢ 0, q ∈ L^∞ real, ‖q‖ = sup|q| ≤ ε_0 |
| the disc 𝔻 | the whole unit disc, estimates up to the boundary |
| U: 𝔻 → ℝ harmonic | yes |
| φ positive, C^{-1} ≤ φ ≤ C | |φ−1| ≤ C_0‖q‖, φ Hölder continuous on the closed disc |
| h a homeomorphism of 𝔻 | h maps 𝔻 onto 𝔻, h(0) = 0 |
| C¹-smooth (or Lipschitz), ‖dh‖, ‖dh^{-1}‖ ≤ C(‖q‖) | yes, C¹: ‖dh − I‖ ≤ C_0‖q‖ everywhere, with an absolute constant C_0 |

*Relation to the sheet.* The sheet says after (A3): "The same is open if φ may be any positive function, not necessarily a solution." This is the version that Theorem 1 answers, and it is the version printed in the source (§7.1 says "a positive function φ").

*What is not claimed.* φ is in general **not** a solution of ΔF+qF = 0. In Lemma 3.4 of the source φ is a solution constructed from q alone; for such a φ, given before F, the answer is negative ((A1) on the sheet). If φ must be a positive solution, but may be chosen after F, the question stays open; there the constant cannot be 1+O(‖q‖) ((A3) on the sheet; at least 1+c‖q‖log(1/‖q‖) by `constructor_B.md`). Theorem 1 does not contradict these results, because its φ depends on F and is not a solution. Only small ‖q‖ is treated, as in the source.

*Consequence for the purpose of the question.* Since φ > 0, h maps {F > 0} onto {U > 0}, and areas change at most by the factor (1+2C_0‖q‖)². So the area estimates for harmonic functions carry over without the double logarithm, as the source says after the question (that factor has been removed before in another way, problem N081).

### Claim ledger
| Item | Tag |
|---|---|
| Lemma 3.1 (one-step lemma) | [proved, Sections 1–3] |
| Theorem 2, its truncated form (Proposition 4.2) and Corollary 4.3 | [proved, Section 4] |
| Proposition 5.1 (one step of the path) | [proved, Section 5] |
| Theorem 1 | [proved, Section 6] |
| Section 7.1 (an inequality that is false) | [proved] |
| the other remarks in Section 7 | [remarks, not used] |

### Idea of the proof
*Path method.* Let F_s move with the flow of a vector field V and be multiplied by a factor, ∂_sF = ψF + V·∇F, while the potential is transported and shrinks to 0. Then F = φ·(F_1∘h), with bounds for φ and h that come from the bounds for ψ and DV, and F_1 is harmonic if at each time (0.1) holds with a suitable e. So a *linear* theorem with a constant independent of F is enough.
*Linear theorem.* eF is a "source" that must be transported to ∂𝔻. There are two moves. *P-move:* where F does not vanish, ψF may be a Green potential. *V-move:* where ∇F is not small, any flow j can be realized by μ = j/f. The plateau radius s(x) is the radius of the largest disc around x on which F stays within ½|F(x)| of F(x). A source of mass m at x has the strength m/|F(x)|. In one step a source is replaced by sources of smaller total strength, in a sense that is precise at every place and at every scale; the weights are F·(harmonic measure). The sum over all steps is a geometric series, and small scales contribute little; this gives Hölder bounds.

## 1. Preliminaries

**Constants.** κ := 1/8. ε_1 ∈ (0,1) is an absolute constant that is fixed at the end of Section 3; "if ε_1 is small" means smaller than an absolute constant.

### 1.1 The operator 𝒱

**Lemma 1.1.** Let μ ∈ L^∞(𝔻), V = 𝒱μ.
(a) V ∈ W^{1,p}(𝔻) for all p < ∞, ‖V‖_{W^{1,p}} ≤ C_p‖μ‖_∞, |V| ≤ C‖μ‖_∞; V is continuous on the closed disc, V_{z̄} = μ, V(0) = 0, and Re(z̄V(z)) = 0 for |z| = 1. 𝒱 is real linear.
(b) Let x ∈ 𝔻, 0 < s ≤ 1, N ≥ 1, 0 < β ≤ ½. Let μ be supported in {ζ: |ζ−x| ≤ Ns, 1−|ζ| ≥ s/N}, |μ| ≤ A, and |μ(ζ)−μ(ζ')| ≤ A(|ζ−ζ'|/s)^β for all ζ, ζ' ∈ ℂ (μ = 0 outside 𝔻). Then
 |∂_z𝒱μ(z)| ≤ C(N,β)·A·s/(s+|z−x|) for z ∈ 𝔻,
 |∂_z𝒱μ(z)−∂_z𝒱μ(z')| ≤ C(N,β)·A·(|z−z'|/s)^β·s/(s+|z−x|) for z, z' ∈ 𝔻, |z−z'| ≤ s.

*Proof.* (a) 𝒞μ is the Cauchy transform of a bounded function with compact support: it is continuous, belongs to W^{1,p}_loc(ℂ), and ∂_{z̄}𝒞μ = μ. For z ≠ 0 one has 𝒞μ(1/z̄) = (1/π)∫μ(ζ)z̄/(1−ζz̄)dA(ζ), so V_0(z) = 𝒞μ(z) − z²·conj(𝒞μ(1/z̄)) for z ∈ 𝔻, z ≠ 0. The second term is holomorphic in 𝔻, bounded together with its derivative in L^p, and continuous up to the circle. For |z| = 1 we get z̄V_0(z) = z̄𝒞μ(z) − z·conj(𝒞μ(z)) ∈ iℝ; also z̄(−a+āz²) = −(az̄ − conj(az̄)) ∈ iℝ for a = V_0(0). The rest is clear.
(b) *First term.* ∂_z𝒞μ(z) = −(1/π)p.v.∫μ(ζ)(z−ζ)^{-2}dA(ζ). If |z−x| ≥ 2Ns, it is ≤ N²s²A·4|z−x|^{-2}. If |z−x| < 2Ns, the support of μ lies in D(z,3Ns), the principal value of the constant μ(z) over this disc is 0, and the rest is ≤ (1/π)∫_{|ζ−z|<3Ns}A(|ζ−z|/s)^β|ζ−z|^{-2}dA ≤ C(N,β)A.
*Second term.* |∂_z(z³/(1−ζ̄z))| ≤ 3|1−ζ̄z|^{-1}+|1−ζ̄z|^{-2} ≤ 7|1−ζ̄z|^{-2}. Since |1−ζ̄z|² = |z−ζ|²+(1−|z|²)(1−|ζ|²), we have |1−ζ̄z| ≥ |z−ζ| and |1−ζ̄z| ≥ 1−|ζ| ≥ s/N on supp μ. So this term is ≤ C(N)A·min(1, s²/|z−x|²).
*Third term.* |2conj(V_0(0))z| ≤ (2/π)∫|μ||ζ|^{-1}dA ≤ (2A/π)∫_{|ζ|<Ns}|ζ|^{-1}dA = 4NAs ≤ 12NA·s/(s+|z−x|), because s+|z−x| ≤ 3.
*Differences.* The operator μ ↦ ∂_z𝒞μ is bounded on Hölder spaces (after scaling s to 1 and for supports in a disc of radius N); this gives the estimate of the first term for |z−x| ≤ 4Ns. For |z−x| > 4Ns the derivative of ∂_z𝒞μ on the segment [z,z'] is ≤ C(N)As²|z−x|^{-3}. For the second term we use |∂_z²(z³/(1−ζ̄z))| ≤ C|1−ζ̄z|^{-3}, so its derivative on [z,z'] is ≤ C(N)As^{-1}min(1,(s/|z−x|)³). The third term is linear in z with the coefficient ≤ 4NAs. ∎

### 1.2 Solutions

**Lemma 1.2.** Let ΔF+QF = 0 in D(z_0,ρ), |F| ≤ M, |Q| ≤ ερ^{-2}, 0 < ε ≤ 1.
(a) In D(z_0,ρ/2): |∇F| ≤ CM/ρ and |∇F(z)−∇F(z')| ≤ C(M/ρ)(|z−z'|/ρ)^{1/2}.
(b) There is a harmonic function H in D(z_0,ρ) with |F−H| ≤ CεM, |∇(F−H)| ≤ CεM/ρ.
*Proof.* Let P(z) = −(1/2π)∫_{D(z_0,ρ)}log(|z−ζ|/2ρ)(QF)(ζ)dA(ζ). Then ΔP = −QF, |P| ≤ CεM, |∇P| ≤ CεM/ρ, and ∇P is Hölder continuous with exponent ½ and constant CεMρ^{-3/2}. H = F−P is harmonic, |H| ≤ CM; (a) follows from the interior estimates for H. ∎

**Lemma 1.3.** Let ΔF+QF = 0 in 𝔻, |Q| ≤ 1, λ > 0, and let 𝒪 be a connected component of {z ∈ 𝔻: |F(z)| > λ} with sup_𝒪|F| > 2λ. Then the closure of 𝒪 is not a compact subset of 𝔻.
*Proof.* Suppose it is compact, and let F > 0 in 𝒪 (otherwise take −F), M = max F there. Then F = λ on ∂𝒪, and u = F−λ−(M/4)(1−|z|²) satisfies Δu = −QF+M ≥ 0 in 𝒪, u ≤ 0 on ∂𝒪. So F ≤ λ+M/4 in 𝒪, M ≤ (4/3)λ, a contradiction. ∎

### 1.3 The plateau radius

Let |Q| ≤ ε_1, F ≢ 0 a solution of ΔF+QF = 0 in 𝔻, P := {z ∈ 𝔻: F(z) ≠ 0}. P is open and not empty. For z ∈ P let
 **s(z) := sup{ s ∈ (0,(1−|z|)/4] : |F(w)−F(z)| ≤ ½|F(z)| for all w ∈ D(z,s) }.**
So 0 < s(z) ≤ (1−|z|)/4 ≤ ¼, and |F−F(z)| ≤ ½|F(z)| on the closed disc D̄(z,s(z)); if s(z) < (1−|z|)/4, then max over D̄(z,s(z)) of |F−F(z)| is equal to ½|F(z)|.

**Lemma 1.4.** If ε_1 is small, then
(a) z ∈ P, |w−z| ≤ s(z)/8 imply w ∈ P and s(w) ≥ s(z)/4;
(b) s(w) ≤ 8(s(z)+|z−w|) for all z, w ∈ P;
(c) for every compact K ⊂ 𝔻 there is C_K (depending on F) with |F(z)| ≤ C_Ks(z) for z ∈ K∩P.
*Proof.* (a) By translation, scaling and multiplication by a constant let z = 0, s(z) = 1, F(0) = 1; the potential becomes s(z)²Q, so it is still ≤ ε_1. By Lemma 1.2(b) and the Schwarz lemma for harmonic functions (|H(y)−H(0)| ≤ (4/π)m·arctan|y| if |H−H(0)| ≤ m in the unit disc), |F(y)−1| ≤ (2/π)arctan|y|+Cε_1 for |y| < 1. This is ≤ 0.08+Cε_1 at y = w, and ≤ 0.23+Cε_1 on D(w,¼) ⊂ D(0,⅜). So |F−F(w)| ≤ 0.31+2Cε_1 ≤ ½|F(w)| on D(w,¼). The distance of w to the boundary of the (rescaled) domain is ≥ 4−⅛ ≥ 4·¼. Hence s(w) ≥ ¼.
(b) If s(w) > 8(s(z)+|z−w|), then |z−w| ≤ s(w)/8, and (a) gives s(z) ≥ s(w)/4 > 2s(z), a contradiction.
(c) If s(z) = (1−|z|)/4, then s(z) ≥ c_K. Otherwise ½|F(z)| = |F(w)−F(z)| ≤ s(z)·sup|∇F| for some w with |w−z| = s(z) ≤ (1−|z|)/4, and |∇F| is bounded on the compact set of all these discs. ∎

**Lemma 1.5.** There are countably many points z_i ∈ P and disjoint Borel sets B_i ⊂ D(z_i,s(z_i)/8) with ∪B_i = P and Σ_is(z_i)² ≤ 1600.
*Proof.* By Vitali's covering lemma there are disjoint discs D(z_i,s(z_i)/40), z_i ∈ P, such that the discs D(z_i,s(z_i)/8) cover P. The discs D(z_i,s(z_i)/40) lie in 𝔻, so Σπs(z_i)²/1600 ≤ π. Put B_i = P∩D(z_i,s(z_i)/8)∖∪_{j<i}B_j. ∎

## 2. The two moves

### 2.1 Normalized situation and constants

Let F, Q be as in 1.3, |Q| ≤ ε_1, x ∈ P and s = s(x). In the variable w, z = x+sw, we consider
 𝒟 = (𝔻−x)/s, F_*(w) = F(x+sw)/F(x), Q_*(w) = s²Q(x+sw), f_* = 2∂_wF_*.
𝒟 is an open disc, D(0,4) ⊂ 𝒟, ΔF_*+Q_*F_* = 0, |Q_*| ≤ ε_1, F_*(0) = 1, |F_*−1| ≤ ½ on D̄(0,1). The plateau radius of F_* in 𝒟 (defined with (1/4)dist(w,∂𝒟)) is s_*(w) = s(x+sw)/s; s_*(0) = 1, and Lemma 1.4 (a), (b) hold for s_*.
(0.1) is invariant: L_F(ψ,μ)(x+sw)·s²/F(x) = L_{F_*}(ψ_*,μ_*)(w) with ψ_*(w) = ψ(x+sw), μ_*(w) = μ(x+sw).

*Order of the constants.* First R_0 ≥ 100 (absolute, large; conditions in Section 3). Then
 R_1 := R_0², Λ := R_0^{10}.
Then r_0 ∈ (0,1/100), small depending on R_0. Then the mesh ℓ = 2^{-k} with r_0/2000 < ℓ ≤ r_0/1000. Then the numbers N_2, ϑ, τ below. At the end ε_1. All of them are absolute constants. C_* denotes constants that depend only on R_0, r_0, ℓ, N_2, τ (so they are absolute, too, but they are never used in the choice of R_0 and r_0).

*Grid regions.* Grid squares are the closed squares [iℓ,(i+1)ℓ]×[jℓ,(j+1)ℓ]. A *grid region* G is a connected open set G = int(∪σ_k), σ_k finitely many grid squares contained in D̄(0,R_1). There are only finitely many grid regions. Let G^♯ = {w: dist(w,G) < ℓ}.

### 2.2 A lower bound for the gradient

**Lemma 2.1.** There are N_2 ∈ ℕ (depending only on R_0, ℓ) and, for every τ' ∈ (0,ℓ/10), a number c(τ') > 0 (depending only on R_0, ℓ, τ') such that the following holds if ε_1 ≤ c'(R_0,ℓ,τ'). Let G be a grid region with G^♯ ⊂ 𝒟, |F_*| ≤ Λ on G^♯ and osc_GF_* ≥ ½. Then there are at most N_2 points ζ_j such that |f_*| ≥ c(τ') on G∖∪_jD(ζ_j,τ').

*Proof.* Let P(w) = −(1/2π)∫_{G^♯}log(|w−ζ|/4R_1)(Q_*F_*)(ζ)dA(ζ). Then H = F_*−P is harmonic in G^♯ and |P|+|∇P| ≤ C(R_0)ε_1 there. So for small ε_1, H belongs to
 ℋ_G = {H harmonic in G^♯: |H| ≤ 2Λ, osc_GH ≥ ¼}.
ℋ_G is compact for locally uniform convergence, since Ḡ is a compact subset of G^♯. For H ∈ ℋ_G the function h = 2∂_wH is holomorphic and ≢ 0 in the connected set G^♯. Let G^♭ = {w: dist(w,G) ≤ ℓ/2}.
(i) The number of zeros of h in G^♭ (with multiplicities) is bounded on ℋ_G: otherwise there are H_n ∈ ℋ_G with at least n zeros in G^♭ and H_n → H_∞ ∈ ℋ_G; h_∞ has finitely many zeros in a compact neighbourhood of G^♭, and Hurwitz' theorem gives a contradiction. Let N_2 be the maximum of these numbers over the finitely many G.
(ii) The infimum of |h(w)| over H ∈ ℋ_G and all w ∈ Ḡ whose distance to the zeros of h in G^♭ is ≥ τ' is positive: otherwise there are H_n → H_∞ and w_n → w_∞ ∈ Ḡ with h_n(w_n) → 0, so h_∞(w_∞) = 0, and by Hurwitz' theorem h_n has zeros in G^♭ that tend to w_∞, a contradiction. Let 2c(τ') be the minimum of these infima over the finitely many G.
Now f_* = h+2∂_wP and |2∂_wP| ≤ C(R_0)ε_1 ≤ c(τ') for small ε_1. ∎

**Choice of ϑ and τ.** ϑ := ℓ/(100(N_2+1)), τ := ℓ/(10⁴(N_2+1)²). We use Lemma 2.1 with τ' = τ. Note 4τ < ϑ/2, and the sum of the diameters of the discs D̄(ζ_j,4τ) is ≤ 8τN_2 ≤ ϑ/12.

### 2.3 V-moves

Let G and ζ_j be as in Lemma 2.1. A point w ∈ G is called *admissible* if |w−ζ_j| ≥ ϑ for all j and either dist(w,∂σ) ≥ ℓ/8 for a grid square σ ⊂ Ḡ that contains w, or dist(w,∂G) ≥ 2ℓ. Every grid square σ ⊂ Ḡ contains admissible points of the first kind, because N_2πϑ² < (¾ℓ)². Let b_τ ≥ 0 be a fixed smooth radial function with support in D(0,τ) and ∫b_τ = 1.

**Lemma 2.2.** Let G be a grid region as in Lemma 2.1.
(a) Any two admissible points can be joined by a polygonal path in G with length ≤ C_*, whose distance to ∂G is ≥ ℓ/10 and whose distance to each ζ_j is ≥ 4τ.
(b) Let a be a real bounded function which vanishes outside of a set of admissible points, and let w_1,…,w_n be admissible points, p_1,…,p_n ∈ ℝ, Σp_i = ∫a dA. Then there is a function μ_* on ℂ with support in {w ∈ G: dist(w,∂G) ≥ ℓ/20} such that
 4Re ∂_w(μ_*f_*) = a − Σ_ip_ib_τ(·−w_i), |μ_*| ≤ C_*M_a, |μ_*(w)−μ_*(w')| ≤ C_*M_a|w−w'|^{1/2}, M_a := ‖a‖_∞+Σ|p_i|.

*Proof.* (a) For a square σ ⊂ Ḡ let σ^c = {w ∈ σ: dist(w,∂σ) ≥ ℓ/8}. If σ, σ' ⊂ Ḡ have a common side, let W be the closed rectangle {w ∈ σ∪σ': dist(w,∂(σ∪σ')) ≥ ℓ/8}, with sides ¾ℓ and (7/4)ℓ; W ⊃ σ^c∪σ'^c. Because G is connected and is the interior of a union of squares, any two squares in Ḡ are connected by a chain of squares in Ḡ with common sides. If dist(w,∂G) ≥ 2ℓ, let W be the closed square with centre w and sides of length 2ℓ, parallel to the grid; it lies in G, its distance to ∂G is ≥ ℓ/2, and it contains a grid square. So it is enough to join two points w, w' of one W with |w−ζ_j|, |w'−ζ_j| ≥ ϑ. All but a set of measure ≤ ϑ/12 of the horizontal lines, and of the vertical lines, do not meet the discs D̄(ζ_j,4τ); call these lines free. D(w,ϑ/2) does not meet these discs. So we can go from w inside D(w,ϑ/2)∩W on a vertical segment to a free horizontal line, on it to a free vertical line, and in the same way to w'. The number of rectangles W is bounded.
(b) *Local part.* Cover the support of a by ≤ C_* discs D(w'_k,τ) with admissible centres and write a = Σa_k, a_k = a·1_{E_k}, E_k ⊂ D(w'_k,τ) disjoint. By Bogovskii's theorem there is a vector field 𝐣_k ∈ W^{1,4}_0(D(w'_k,2τ)) with div 𝐣_k = a_k−m_kb_τ(·−w'_k), m_k = ∫a_k, and ‖𝐣_k‖_{W^{1,4}} ≤ C_*‖a‖_∞; so 𝐣_k is Hölder continuous with exponent ½.
*Transport.* If γ:[0,1] → G is a polygonal path from w' to w'', then 𝐣_γ(w) = ∫_0^1b_τ(w−γ(t))γ'(t)dt satisfies div 𝐣_γ = b_τ(·−w')−b_τ(·−w''), and its support is in the τ-neighbourhood of γ. We join all w'_k and all w_i with one admissible point w_0 by paths as in (a) and take 𝐣 = Σ𝐣_k+Σm_k𝐣_{γ(w'_k→w_0)}+Σp_i𝐣_{γ(w_0→w_i)}. Then div 𝐣 = a−Σp_ib_τ(·−w_i).
The support of 𝐣 has distance ≥ 2τ from all ζ_j and ≥ ℓ/20 from ∂G. There |f_*| ≥ c(τ), and by Lemma 1.2(a) f_* is bounded and Hölder continuous with exponent ½ and constants C_*. For j := ½(𝐣^{(1)}+i𝐣^{(2)}) we have 4Re ∂_wj = div 𝐣. So μ_* := j/f_* has the stated properties. ∎

### 2.4 P-moves

G_Ω(w,ζ) is the Green function of a bounded open set Ω (−ΔG_Ω(·,ζ) = δ_ζ, zero boundary values, extended by 0). If Ω is a grid region or a disc and ρ is a bounded function (or one of the measures ν_i of 3.5) in Ω, then w_ρ = −∫G_Ω(·,ζ)ρ(ζ)dA(ζ) satisfies
 Δw_ρ = ρ − ω_ρ in 𝒟'(ℂ), ω_ρ(E) = ∫ω_Ω(ζ,E)ρ(ζ)dA(ζ), (2.1)
where ω_Ω(ζ,·) is the harmonic measure of Ω at ζ. If F_* ≠ 0 on Ω and |w_ρ| ≤ C|F_*|, then ψ_* := w_ρ/F_* (0 outside Ω) is bounded and
 L_{F_*}(ψ_*,0) = ρ − ω_ρ + Q_*w_ρ. (2.2)

**Lemma 2.3 (P-move in the plateau disc).** Let ρ be bounded with support in D̄(0,¼), and let I ⊂ [⅜,½] be an interval. Then there is a function ψ_* with support in D̄(0,½), |ψ_*| ≤ C‖ρ‖_∞, and
 L_{F_*}(ψ_*,0) = ρ − ρ^* + Q_*ψ_*F_*, ρ^* supported in {|w| ∈ I}, ‖ρ^*‖_1 ≤ ‖ρ‖_1, ‖ρ^*‖_∞ ≤ (3/|I|)‖ρ‖_1, ∫ρ^* = ∫ρ.
*Proof.* Average (2.1) for Ω = D(0,t) over t ∈ I. The mean of the functions w_ρ is bounded by C‖ρ‖_∞, and F_* ≥ ½ on D(0,½). The mean of the measures ω_ρ has at the point w, |w| = t ∈ I, the density |I|^{-1}∫(t²−|ζ|²)(2πt|w−ζ|²)^{-1}ρ(ζ)dA(ζ), and the Poisson kernel is ≤ (t+¼)/(2πt(t−¼)) ≤ 3 for t ≥ ⅜, |ζ| ≤ ¼. ∎

## 3. The one-step lemma

### 3.1 Sources, strengths, the functions Φ

Let F, Q, P, s(·) be as in 1.3. K_0 ≥ 1 is a constant C_* (fixed in 3.5). A **source** is a triple (x,m,ρ) with x ∈ P, m ≥ 0, and a real function ρ ∈ L^∞(𝔻) with
 supp ρ ⊂ D̄(x,s(x)/4), ‖ρ‖_1 ≤ m, ‖ρ‖_∞ ≤ K_0·m/s(x)².
Its **strength** is e := m/|F(x)|. (ρ may change sign; m is only an upper bound for the mass.) For x ∈ P, z ∈ ℂ let
 **Φ_x(z) := ( s(x)/(s(x)+|z−x|) )^κ, κ = 1/8.**

**Lemma 3.1 (one step).** There are absolute constants ε_1 > 0, K_0, C_1 such that for |Q| ≤ ε_1 and for every source (x,m,ρ) of strength e there are finitely many (at most C_*) sources (x_i,m_i,ρ_i) with strengths e_i, a real function ψ and a complex function μ, both with compact support in 𝔻, such that
 (a) L_F(ψ,μ) = ρ − Σ_iρ_i in 𝒟'(𝔻);
 (b) Σ_ie_iΦ_{x_i}(z) ≤ ¾·e·Φ_x(z) for **all** z ∈ ℂ;
 (c) |ψ|+|μ|+|∂_z𝒱μ| ≤ C_1eΦ_x in 𝔻;
 (d) with an absolute constant c_8 > 0: s(x_i) ≥ c_8s(x); the supports of ψ and μ have distance ≥ c_8s(x) from ∂𝔻; and each of the functions X = ψ, μ, ∂_z𝒱μ satisfies
 |X(z)−X(z')| ≤ C_1eΦ_x(z)(|z−z'|/s(x))^{1/4} for z, z' ∈ 𝔻, |z−z'| ≤ s(x).

*Reduction.* All notions are invariant under the normalization of 2.1 and homogeneous in e. So we work with F_*, Q_*, 𝒟, s_* and with a source at x = 0, s_*(0) = 1, F_*(0) = 1, e = 1: supp ρ ⊂ D̄(0,¼), ‖ρ‖_1 ≤ 1, ‖ρ‖_∞ ≤ K_0; Φ_0(w) = (1+|w|)^{-κ}. **We omit the stars from now on (F, Q, f, s mean F_*, Q_*, f_*, s_*).** It is enough to find ψ, μ, bounded by C_*, Hölder continuous on ℂ with exponent ¼ and constant C_*, with supports in D̄(0,R_1+1) and at distance ≥ ℓ/20 from ∂𝒟, and sources with s(x_i) ≥ r_0/4: then (c) and (d) hold for ψ and μ because Φ_0 ≥ c_* on D̄(0,R_1+2), and for ∂_z𝒱μ by Lemma 1.1(b) with β = ¼, since t ≤ t^κ for 0 < t ≤ 1. The conditions on the supports, on s(x_i) and on the Hölder continuity of ψ and μ are discussed at the end of the proof.

Three facts are used all the time. By Lemma 1.4(b), s(w) ≤ 8(1+|w|). If s(w) ≥ r_0, then on D(w,8ℓ) ⊂ D(w,s(w)/64) we have ½ ≤ F/F(w) ≤ 3/2 and s ≥ r_0/4. And there is an absolute constant c_7 > 0 with s ≥ c_7 on D(0,0.6), because ½ ≤ F ≤ 3/2 on D(0,1), |∇F| ≤ C on D(0,0.8), and dist(w,∂𝒟) ≥ 3 for |w| ≤ 0.6. We always take r_0 ≤ c_7/4.

### 3.2 Error sources

**Lemma 3.2.** Let β be a real function, |β| ≤ β_0, supported in a set E ⊂ D̄(0,R_1+1)∩{s ≥ r_0/4}. Then βF is a sum of at most C_* sources (w_k,m_k,ρ_k) with strengths e_k = 2β_0ℓ², and Σe_kΦ_{w_k} ≤ C_*β_0Φ_0.
*Proof.* Let σ_k be the grid squares with σ_k∩E ≠ ∅, w_k ∈ σ_k∩E, ρ_k = βF·1_{σ_k} (squares made disjoint), m_k = 2β_0|F(w_k)|ℓ². Since √2ℓ ≤ r_0/16 ≤ s(w_k)/4, ρ_k has its support in D̄(w_k,s(w_k)/4), and |F| ≤ (3/2)|F(w_k)| there. So ‖ρ_k‖_1 ≤ m_k and ‖ρ_k‖_∞ ≤ m_k/ℓ² ≤ K_0m_k/s(w_k)², if K_0 ≥ (8(2+R_1)/ℓ)². Finally Φ_{w_k} ≤ C_*Φ_0, because |w_k| ≤ R_1+1 and s(w_k) ≤ 8(2+R_1). ∎

In all cases below β = −Qψ with |ψ| ≤ C_*. So β_0 ≤ C_*ε_1, and for small ε_1 the error sources contribute at most ¼Φ_0 to (b).

### 3.3 The tame case

**(T)** dist(0,∂𝒟) > 2R_0 and |F| ≤ Λ on D(0,2R_0).

*A place where F is large.* Since s(0) = 1 < ¼dist(0,∂𝒟), we have max_{D̄(0,1)}|F−1| = ½. Let M = max_{D̄(0,R_0)}|F| = |F(w_1)|, |w_1| ≤ R_0. By Lemma 1.2(b) there is a harmonic H in D(0,R_0) with |F−H| ≤ Cε_1R_0²M, and by the Schwarz lemma ½ ≤ (4/π)·2(1+Cε_1R_0²)M·arctan(1/R_0)+Cε_1R_0²M. Since M ≤ Λ, for small ε_1 this gives **M ≥ R_0/8**. Moreover |∇F| ≤ CΛ on D(w_1,½), so s(w_1) ≥ c/Λ. We require r_0 ≤ c/Λ; then 8ℓ ≤ s(w_1)/4.

*The moves.* Let G be the interior of the union of the grid squares that meet D̄(0,R_0). G is a grid region, G^♯ ⊂ D(0,2R_0), and osc_GF ≥ ½. Lemma 2.1 gives points ζ_j. Choose t_0 ∈ [⅜+ϑ,½−ϑ] with ||ζ_j|−t_0| ≥ 2ϑ for all j (possible, since 4ϑN_2 ≤ ℓ/25), and I = [t_0−ϑ,t_0+ϑ]. All points with |w| ∈ I are admissible. Lemma 2.3 gives ψ and ρ^*. Let w_1' be an admissible point in a grid square that contains w_1, and let μ be the function of Lemma 2.2(b) for a = ρ^*, the single target w_1' and p_1 = ∫ρ^* = ∫ρ, |p_1| ≤ 1. Then
 L_F(ψ,μ) = ρ − p_1b_τ(·−w_1') + QψF.
The new sources are (w_1,|p_1|,p_1b_τ(·−w_1')), if K_0 ≥ C(8(1+R_0)/τ)², and the error sources for β = −Qψ. The strength of the first one is ≤ 1/|F(w_1)| ≤ 8/R_0.

*Property (b).* Let e_1 ≤ 8/R_0. If |w| ≤ 2R_0, then e_1Φ_{w_1}(w) ≤ 8/R_0 ≤ ¼(1+2R_0)^{-κ} ≤ ¼Φ_0(w) for large R_0. If |w| > 2R_0, then |w−w_1| ≥ |w|/2 and Φ_{w_1}(w)/Φ_0(w) ≤ (4s(w_1))^κ ≤ (32(1+R_0))^κ, so e_1Φ_{w_1}(w) ≤ ¼Φ_0(w) for large R_0. With the error sources the sum is ≤ ½Φ_0.

### 3.4 The wild case: the region T and its harmonic measure

Suppose that (T) does not hold.

*The barrier.* There is a closed, connected, unbounded set 𝖪 ⊂ ℂ with 𝖪∩D̄(0,2R_0) ≠ ∅ and 𝖪 ⊂ (ℂ∖𝒟)∪closure{w ∈ 𝒟: |F(w)| > Λ/2}. If dist(0,∂𝒟) ≤ 2R_0, take 𝖪 = ℂ∖𝒟. Otherwise there is w_a ∈ D(0,2R_0) ⊂ 𝒟 with |F(w_a)| > Λ. Let 𝒪 be the component of {|F| > Λ/2} that contains w_a. By Lemma 1.3 its closure is not a compact subset of 𝒟, so it meets ∂𝒟, and 𝖪 = 𝒪̄∪(ℂ∖𝒟) has the properties.

*The region.* A grid square σ is called good if σ ⊂ D̄(0,R_1)∩𝒟, 0 < F ≤ Λ/2 on σ, and s ≥ r_0 on σ. All squares that meet D̄(0,0.55) are good. Let **T be the component of int(∪{σ: σ good}) that contains 0**. Then D(0,0.55) ⊂ T, and T is the interior of the union of the squares σ ⊂ T̄, so T is a grid region. For w ∈ T̄ we have s(w) ≥ r_0, hence D(w,4r_0) ⊂ 𝒟, T^♯ ⊂ 𝒟, and 0 < F ≤ Λ on T^♯. T does not meet 𝖪.

*Exits.* Let w ∈ ∂T. Not all grid squares that contain w are good (otherwise w ∈ T). So there is w' with |w−w'| ≤ √2ℓ in a square that is not good and does not meet T, where one of the conditions fails:
 (iii) w' ∉ D̄(0,R_1): then |w| ≥ R_1−2ℓ;
 (ii) F(w') > Λ/2: then F(w) ≥ Λ/3;
 (i) s(w') < r_0: then s(w) ≤ 4s(w') < 4r_0 by Lemma 1.4(a).
(w' ∉ 𝒟 and F(w') ≤ 0 are impossible, because |w−w'| < r_0 ≤ s(w).)

*Harmonic measure.* Let ω_ζ = ω_T(ζ,·), ζ ∈ D̄(0,¼).
**(H1)** ω_ζ({|w| ≥ R_1−3ℓ}) ≤ C_3(R_0/R_1)^{1/2} = C_3R_0^{-1/2}. Indeed a Brownian path from ζ that leaves T there has reached the circle |w| = R_1−1 before it met 𝖪, and 𝖪 contains a connected set that joins D̄(0,2R_0) to this circle. By Beurling's projection theorem the probability is not larger than for the segment [2R_0,R_1−1] and the starting point −|ζ|, that is ≤ C(R_0/R_1)^{1/2}.
**(H2)** ω_ζ(D(w_0,t)) ≤ log(16R_1)/log(1/t) for w_0 ∈ ℂ, 0 < t < 1/16. If D(w_0,t) meets ∂T, then |w_0| ≥ 0.55−t, |ζ−w_0| ≥ 3/16, T ⊂ D(w_0,3R_1), and the probability to hit D(w_0,t) before leaving D(w_0,3R_1) is log(3R_1/|ζ−w_0|)/log(3R_1/t).
**(H3)** |∫F dω_ζ − F(ζ)| = |∫G_T(ζ,·)QF dA| ≤ Cε_1ΛR_1² ≤ 1/16 for small ε_1.
**(H4)** ω_ζ(D(w_0,t)) ≤ C(t/ℓ)^{1/2} for w_0 ∈ ℂ, 0 < t ≤ ℓ: if D(w_0,t) contains a point w ∈ ∂T, then D(w_0,t) ⊂ D(w,2t), and w belongs to a closed square of side ℓ that does not meet T; Beurling's theorem again.

∂T is the union of at most C_* sides λ_i of grid squares, with centres x_i ∈ ∂T; two sides have at most an end point in common, and points have harmonic measure 0. We say that λ_i is of type (i), (ii) or (iii) if x_i satisfies s(x_i) < 4r_0, F(x_i) ≥ Λ/3 or |x_i| ≥ R_1−2ℓ, respectively. Each side has at least one type. On D(x_i,8ℓ) we have ½ ≤ F/F(x_i) ≤ 3/2.

### 3.5 The wild case: the moves

**Case 1: F ≥ ¼ on T.** *P-move.* w_ρ = −∫G_T(·,ζ)ρ(ζ)dA(ζ) satisfies |w_ρ| ≤ C_*, so ψ_1 = w_ρ/F (0 outside T) satisfies |ψ_1| ≤ C_* and L_F(ψ_1,0) = ρ − ω_ρ + Qψ_1F by (2.2).
*Smoothing.* Let ν_i be the restriction of ω_ρ to λ_i and p_i = ∫ω_ζ(λ_i)|ρ(ζ)|dA(ζ); so |ν_i|(ℂ) ≤ p_i and Σp_i ≤ 1. Let w_i be the mean over t ∈ [2ℓ,4ℓ] of the functions −∫G_{D(x_i,t)}(·,ζ)dν_i(ζ). As in Lemma 2.3, Δw_i = ν_i−ρ_i with ρ_i supported in D̄(x_i,4ℓ), ‖ρ_i‖_1 ≤ p_i, ‖ρ_i‖_∞ ≤ p_i/ℓ². By (H4), |w_i| ≤ ∫(1/2π)log(8ℓ/|·−ζ|)d|ν_i|(ζ) ≤ C. Since F ≥ ⅛ on D(x_i,4ℓ) and these discs have bounded overlap, ψ_2 = Σw_i/F is bounded by C, and L_F(ψ_2,0) = Σ(ν_i−ρ_i)+Qψ_2F. With ψ = ψ_1+ψ_2, μ = 0:
 L_F(ψ,0) = ρ − Σρ_i + QψF.
The new sources are (x_i,p_i,ρ_i) (16ℓ ≤ r_0 ≤ s(x_i); K_0 ≥ (8(2+R_1)/ℓ)²) and the error sources for β = −Qψ (on the support of ψ we have s ≥ r_0/4). Strengths: e_i = p_i/F(x_i) ≤ 4p_i.

**Case 2: F < ¼ somewhere on T.** Then osc_TF ≥ ¾, and Lemma 2.1 applies to G = T. As in 3.3 we choose I such that the points with |w| ∈ I are admissible, and get ψ and ρ^* from Lemma 2.3. For every i let w_i be an admissible point in the square σ ⊂ T̄ that has the side λ_i; then D(w_i,τ) ⊂ D(x_i,2ℓ). Put
 **π_i := ∫_{λ_i}F dω_0 / ∫F dω_0, p_i := π_i∫ρ dA.**
Σπ_i = 1. Lemma 2.2(b) with a = ρ^* gives μ with
 L_F(ψ,μ) = ρ − Σp_ib_τ(·−w_i) + QψF.
The new sources are (x_i,|p_i|,p_ib_τ(·−w_i)) (K_0 ≥ C(8(1+R_1)/τ)²) and the error sources. Strengths: ∫F dω_0 ≥ 15/16 by (H3), so
 e_i ≤ π_i/F(x_i) ≤ (3/2)ω_0(λ_i)/∫F dω_0 ≤ 2ω_0(λ_i).

*Property (b), both cases.* Let η be the measure |ρ|dA in Case 1 and δ_0 in Case 2; η(D̄(0,¼)) ≤ 1. Then e_i ≤ 4∫ω_ζ(λ_i)dη(ζ). Let Y = Σe_iΦ_{x_i}, without the error sources.
 Type (ii): e_i ≤ 3|p_i|/Λ with Σ|p_i| ≤ 1, so Σ_{(ii)}e_i ≤ 3/Λ.
 Type (iii): Σ_{(iii)}e_i ≤ 4C_3R_0^{-1/2} by (H1).
 Type (i): Φ_{x_i}(w) ≤ (4r_0/(4r_0+|w−x_i|))^κ.
*Let |w| ≤ 2R_1.* Then Φ_0(w) ≥ (1+2R_1)^{-κ} ≥ ½R_0^{-1/4}. Types (ii) and (iii) give at most 3R_0^{-10}+4C_3R_0^{-1/2} ≤ ⅛Φ_0(w) for large R_0. The sides of type (i) with |x_i−w| ≤ √r_0 lie in D(w,2√r_0) and give at most 4log(16R_1)/log(1/(2√r_0)) by (H2); the others give at most 4(4√r_0)^κ. Both terms tend to 0 as r_0 → 0 for fixed R_0. So Y(w) ≤ ¼Φ_0(w).
*Let |w| > 2R_1.* Then |w−x_i| ≥ |w|/2 and Φ_{x_i}(w)/Φ_0(w) ≤ (4s(x_i))^κ. For type (i) this is ≤ (16r_0)^κ, for the other types ≤ (32(1+R_1))^κ ≤ 2R_0^{1/4}. So Y(w)/Φ_0(w) ≤ 4(16r_0)^κ+2R_0^{1/4}(3R_0^{-10}+4C_3R_0^{-1/2}) ≤ ¼ for large R_0 and then small r_0.
With the error sources, Σe_iΦ_{x_i} ≤ ½Φ_0 in all cases. This proves (a) and (b).

*Supports and Hölder continuity.* All new sources, and all supports of ψ, lie in {s ≥ r_0/4}, and s ≤ dist(·,∂𝒟)/4; the supports of μ are given by Lemma 2.2. μ is Hölder continuous by Lemma 2.2. The functions ψ are quotients of the following functions by F, which on their supports is bounded below by a constant c_* and has a gradient ≤ C_*. (α) The function in Lemma 2.3 is the logarithmic potential of ρ−ρ^*, a bounded function with compact support. (β) w_ρ in Case 1 is bounded and has the bounded Laplacian ρ in the grid region T; as in (H4), |w_ρ(w)| ≤ C_*dist(w,∂T)^{1/2} near ∂T, so w_ρ is Hölder continuous on ℂ with exponent ½. (γ) w_i is the logarithmic potential of ν_i−ρ_i, where |ν_i|(D(w,t)) ≤ C_*t^{1/2} by (H4); so it is Hölder continuous with exponent ¼. This proves (c) and (d), and Lemma 3.1. ∎

*Summary of the order of the constants:* R_0 (Sections 3.3, 3.5: absolute numbers and C_3 only); r_0 (depends on R_0, c_7); ℓ; N_2, ϑ, τ, c(τ); K_0; at the end ε_1.

**Remark 3.3 (why the lemma needs both moves).** In Case 1 the mass is distributed by harmonic measure and one uses that F is bounded below on T. In Case 2 harmonic measure would bring too much mass to places where F is small. The weights π_i are the exit probabilities of the F-transform of Brownian motion; the corresponding flow is not a gradient of a potential of the form ψF with zero boundary values, but it can be realized by μ = j/f, because F is not almost constant on T.

## 4. The linear theorem

G_𝔻(z,ζ) = (1/4π)log(1+(1−|z|²)(1−|ζ|²)/|z−ζ|²) is the Green function of 𝔻. We use the elementary bounds
 sup_z∫_𝔻G_𝔻(z,ζ)(1−|ζ|)^{-1}dA(ζ) ≤ C, sup_z∫_𝔻|∇_ζG_𝔻(z,ζ)|dA(ζ) ≤ C, sup_z∫_{1−|ζ|<h}G_𝔻(z,ζ)dA(ζ) ≤ Ch². (4.0)
(For the first and the third one the integral is a radial function of z, the solution of −Δu = (1−|ζ|)^{-1} or 1_{1−|ζ|<h} with zero boundary values; it is largest at z = 0, where it is ∫_0^1log(1/t)(1−t)^{-1}t dt or ∫_{1−h}^1log(1/t)t dt.)

### 4.1 The potential of a source

**Lemma 4.1.** Let |F| ≤ M in 𝔻. For every source (x,m,ρ) of strength e
 ∫_𝔻G_𝔻(z,ζ)|ρ(ζ)|dA(ζ) ≤ C_*·M·e·Φ_x(z) for z ∈ 𝔻.
*Proof.* Let s = s(x), d = 1−|x| ≥ 4s, t = |z−x|. First, |F(x)| ≤ CMs/d: this is clear if s = d/4; otherwise ½|F(x)| = |F(w)−F(x)| for some w with |w−x| = s ≤ d/4, and |∇F| ≤ CM/d in D(x,d/2) by Lemma 1.2(a). So **m ≤ CeMs/d**. For ζ ∈ D̄(x,s/4) we have (1−|z|²)(1−|ζ|²) ≤ 5d(d+t).
If t ≥ s/2, then |z−ζ| ≥ t/2 and G_𝔻 ≤ (1/4π)log(1+20d(d+t)/t²). This is ≤ Cd/t if t ≥ d, and ≤ C(1+log(d/t)) ≤ Cd/t if t < d. So the integral is ≤ CeM(s/d)(d/t) = CeMs/t ≤ 3CeMs/(s+t) ≤ 3CeMΦ_x(z).
If t < s/2, then |z−ζ| ≤ s and the integral is ≤ Cm(1+log(d/s))+C‖ρ‖_∞∫_{|z−ζ|<s}log(s/|z−ζ|)dA ≤ C_*m(1+log(d/s)) ≤ C_*eM(s/d)(1+log(d/s)) ≤ C_*eM, and Φ_x(z) ≥ (2/3)^κ. ∎

### 4.2 The tree of sources

Let e ∈ L^∞(𝔻), ‖e‖_∞ ≤ 1. Let z_i, B_i be as in Lemma 1.5, s_i = s(z_i). *Initial sources:* ρ_i := eF·1_{B_i}, m_i := 2|F(z_i)|s_i². On B_i ⊂ D(z_i,s_i/8) we have |F| ≤ (3/2)|F(z_i)|; so ‖ρ_i‖_1 ≤ m_i, ‖ρ_i‖_∞ ≤ m_i/s_i², and (z_i,m_i,ρ_i) is a source of strength 2s_i². Σρ_i = eF almost everywhere.
Let 𝔖_0 be the family of the initial sources, and let 𝔖_{n+1} be the family of all sources that are obtained by applying Lemma 3.1 to the sources in 𝔖_n. Each source has at most C_* children, so all these families are countable, and no measurable choice is needed. For S = (x,m,ρ) ∈ 𝔖 := ∪𝔖_n let e_S, Φ_S = Φ_x, ρ_S = ρ, and let ψ_S, μ_S be the functions of Lemma 3.1. By Lemma 1.5 and Lemma 3.1(b)
 A_n(z) := Σ_{S∈𝔖_n}e_SΦ_S(z) ≤ (3/4)^nA_0(z), A_0(z) ≤ 2Σs_i² ≤ 3200 for all z ∈ ℂ. (4.1)
By Lemma 3.1(c)
 Σ_{S∈𝔖}(|ψ_S|+|μ_S|+|∂_z𝒱μ_S|) ≤ C_1ΣA_n ≤ 4·3200·C_1 in 𝔻. (4.2)
**Small scales.** There are absolute constants c ∈ (0,1/16) and C such that for 0 < δ < 1
 Σ_{S=(x,m,ρ)∈𝔖, s(x)<δ}e_SΦ_S(z) ≤ Cδ^c for all z ∈ ℂ. (4.3)
*Proof.* Let S ∈ 𝔖_n, s(x) < δ, and let z_i be the point of its initial ancestor. By Lemma 3.1(d), s(x) ≥ c_8^ns_i. If s_i ≥ δ^{1/2}, then c_8^n ≤ δ^{1/2}, n ≥ n_1 := log(δ^{-1/2})/log(1/c_8), and by (4.1) all these sources contribute at most Σ_{n≥n_1}(3/4)^nA_0 ≤ C(3/4)^{n_1}, which is a power of δ. By Lemma 3.1(b), used along the tree, the sources with s_i < δ^{1/2} contribute at most 4A_0^<(z), A_0^<(z) = Σ_{s_i<δ^{1/2}}2s_i²Φ_{z_i}(z). For ζ ∈ D(z_i,s_i/40) we have Φ_{z_i}(z) ≤ 2(s_i/(s_i+|z−ζ|))^κ ≤ 2(δ^{1/2}/(δ^{1/2}+|z−ζ|))^κ, and these discs are disjoint subsets of 𝔻; so A_0^<(z) ≤ C∫_𝔻(δ^{1/2}/(δ^{1/2}+|z−ζ|))^κdA(ζ) ≤ Cδ^{κ/2}. ∎
**Hölder bound.** Let 𝔖' ⊂ 𝔖 be any subfamily, and let X be one of the sums Σ_{S∈𝔖'}ψ_S, Σ_{S∈𝔖'}μ_S, Σ_{S∈𝔖'}∂_z𝒱μ_S. Then with α := c/2
 |X(z)−X(z')| ≤ C|z−z'|^α for z, z' ∈ 𝔻. (4.4)
*Proof.* Let δ = |z−z'| < 1 (for δ ≥ 1 use (4.2)). By Lemma 3.1(d) the sources with s(x) ≥ δ^{1/2} contribute at most ΣC_1e_SΦ_S(z)(δ/s(x))^{1/4} ≤ Cδ^{1/8}. By Lemma 3.1(c) and (4.3) the other sources contribute at most C_1Σ_{s(x)<δ^{1/2}}e_S(Φ_S(z)+Φ_S(z')) ≤ Cδ^{c/2}. ∎
Let C_2 be the sum of the constants in (4.2) and (4.4) (for the three sums together).

### 4.3 Proof of Theorem 2

By homogeneity let ‖e‖_∞ = 1. Put ψ = Σ_{S∈𝔖}ψ_S, μ = Σ_{S∈𝔖}μ_S. The series converge absolutely at every point.
*The field V.* The kernels of 𝒱 are bounded by C(1/|z−ζ|+1/|ζ|), because |1−ζ̄z| ≥ |z−ζ|. By (4.2) and dominated convergence, 𝒱μ(z) = Σ𝒱μ_S(z), where the series converges absolutely for every z and its partial sums are bounded by C. So ∂_z𝒱μ = Σ∂_z𝒱μ_S in 𝒟'(𝔻). By (4.2) this series of functions converges absolutely at every point, with bounded partial sums; hence its distributional limit is the function Σ∂_z𝒱μ_S. So (4.2) and (4.4) give (0.2). ψ and μ vanish on the circle: for |z| > 1−δ only sources with s(x) ≤ C_*δ contribute, because dist(supp ψ_S∪supp μ_S,∂𝔻) ≥ c_8s(x); so (4.3) applies.
*The equation.* Let n ≥ 1. By Lemma 3.1(a), summed over 𝔖_0∪…∪𝔖_{n−1},
 L_F(Σ_{gen<n}ψ_S, Σ_{gen<n}μ_S) = eF − Σ_{S∈𝔖_n}ρ_S in 𝒟'(𝔻). (4.5)
(Tested with χ ∈ C_c^∞(𝔻), the left side is ∫ψF(Δχ+Qχ)dA−4Re∫μf∂_zχ dA, and dominated convergence applies. The sums over 𝔖_j of ρ_S converge in L^1_loc by the next estimate.) Let K ⊂ 𝔻 be compact. If supp ρ_S meets K, S = (x,m,ρ), then x belongs to a compact set K' ⊂ 𝔻, because s(x) ≤ (1−|x|)/4. By Lemma 1.4(c), m = e_S|F(x)| ≤ C_{K'}e_Ss(x) ≤ C_{K'}e_Ss(x)^κ, and Φ_S(0) ≥ (s(x)/2)^κ. So
 Σ_{S∈𝔖_n}∫_K|ρ_S|dA ≤ 2^κC_{K'}A_n(0) ≤ C_{K,F}(3/4)^n → 0.
For n → ∞ the left side of (4.5) tends to L_F(ψ,μ) in 𝒟'(𝔻). This proves (0.1). ∎

### 4.4 A truncated form with uniform regularity

**Proposition 4.2.** For every η ∈ (0,1) there is a number B(η) < ∞ (it depends only on η) with the following property. Let |Q| ≤ ε_1, F ≢ 0 a solution of ΔF+QF = 0 in 𝔻 with |F| ≤ M, and ‖e‖_∞ ≤ 1. There are a real function ψ and a complex function μ on ℂ such that
 (i) ‖ψ‖_{C^α(𝔻̄)}+‖μ‖_{C^α(𝔻̄)}+‖∂_z𝒱μ‖_{C^α(𝔻̄)} ≤ C_2;
 (ii) ψ and μ vanish where 1−|z| < 1/B(η), and |ψ(z)−ψ(z')|+|μ(z)−μ(z')| ≤ B(η)|z−z'|^{1/4};
 (iii) eF−L_F(ψ,μ) = ρ_res ∈ L^1_loc(𝔻), and N(z) := ∫_𝔻G_𝔻(z,ζ)ρ_res(ζ)dA(ζ) is a continuous function on the closed disc, N = 0 on the circle, |N| ≤ ηM, ΔN = −ρ_res.
*Proof.* Let δ_* ∈ (0,1) and n_* ∈ ℕ. A source S = (x,m,ρ) ∈ 𝔖_n is *processed* if n < n_*, s(x) ≥ δ_*, and all its ancestors are processed. Let ψ, μ be the sums of ψ_S, μ_S over the processed sources. There are at most 1600/δ_*² processed initial sources (Lemma 1.5), so there are at most N(δ_*,n_*) processed sources, and (ii) follows from Lemma 3.1(d), because e_S ≤ 3200 by (4.1) with z = x. (i) follows from (4.2) and (4.4). Let ℜ be the set of the sources that are not processed but are initial or children of a processed source. Then eF−L_F(ψ,μ) = Σ_{S∈ℜ}ρ_S. A source (x,m,ρ) in ℜ belongs to 𝔖_{n_*} or has s(x) < δ_*. So by (4.1) and (4.3)
 A_ℜ(z) := Σ_{S∈ℜ}e_SΦ_S(z) ≤ C((3/4)^{n_*}+δ_*^c) for all z.
By Lemma 4.1, Σ_{S∈ℜ}∫G_𝔻(z,ζ)|ρ_S(ζ)|dA(ζ) ≤ C_*MA_ℜ(z) ≤ ηM, if δ_* and 1/n_* are small enough, depending only on η. The series converges uniformly in z: ℜ contains only finitely many sources that are not initial, and an initial source contributes at most 2C_*Ms_i². Its terms are continuous and vanish on the circle. This gives (iii). ∎

**Corollary 4.3.** There is an absolute ε_2 ∈ (0,ε_1] such that for every η ∈ (0,1) there is B'(η) < ∞ (depending only on η) with the following property. Let 0 < λ ≤ ε_2, |Q| ≤ λ, |E| ≤ λ in 𝔻 (real, bounded), F ≢ 0 a solution of ΔF+QF = 0 in 𝔻, |F| ≤ M. There are ψ ∈ C_c^∞(𝔻) real, μ ∈ C_c^∞(𝔻) complex, V = 𝒱μ ∈ C^∞(closed disc) with
 (i) ‖ψ‖_{C^α(𝔻̄)}+‖V_z‖_{C^α(𝔻̄)}+‖V_{z̄}‖_{C^α(𝔻̄)} ≤ 3C_2λ;
 (ii) ψ = 0 and μ = V_{z̄} = 0 where 1−|z| < 1/B'(η); the derivatives of order ≤ 3 of ψ and V are bounded by B'(η) in 𝔻;
 (iii) L_F(ψ,μ) − (E+2Re(V_z)Q)F = ΔN_0 in 𝒟'(𝔻), with N_0 continuous on the closed disc, N_0 = 0 on the circle, |N_0| ≤ ηM.
*Proof.* Let 12C_2ε_2 ≤ 1. Put e^{(0)} = E. Given e^{(j)}, let ψ^{(j)}, μ^{(j)} be the functions of Proposition 4.2 for e^{(j)} (by homogeneity; the constants C_2, B, η are multiplied by sup|e^{(j)}|) and for a number η' instead of η, and let e^{(j+1)} = 2Re(∂_z𝒱μ^{(j)})Q. Then sup|e^{(j+1)}| ≤ 2C_2λsup|e^{(j)}| ≤ ½sup|e^{(j)}|, so sup|e^{(j)}| ≤ 2^{-j}λ. Let ψ' = Σ_{j≤J}ψ^{(j)}, μ' = Σ_{j≤J}μ^{(j)}. The sum of the C^α-norms of ψ', μ', ∂_z𝒱μ' is ≤ 2C_2λ, and
 L_F(ψ',μ') = (E+2Re(∂_z𝒱μ')Q)F − e^{(J+1)}F − Σ_{j≤J}ρ_res^{(j)}.
The Green potential of the last two terms is ≤ M2^{-J}+2η'M in absolute value. Choose J and η' depending on η such that this is ≤ ηM/2.
*Mollification.* Let ψ = ψ'*b, μ = μ'*b with a smooth mollifier b supported in a disc of radius h' (ψ' and μ' are 0 outside 𝔻; since they vanish on the circle, their C^α-norms on ℂ and on 𝔻̄ are equal). The C^α-norms of ψ and μ are not larger than those of ψ' and μ'. By (ii) of Proposition 4.2, ψ−ψ' and μ−μ' are bounded by λC_ηh'^{1/4}, and μ−μ' is Hölder continuous with exponent ⅛ and constant λC_ηh'^{1/8}. So by Lemma 1.1(b) with x = 0, s = 1, β = ⅛ (note α ≤ 1/32) the C^α-norm of ∂_z𝒱(μ−μ') is ≤ λC_ηh'^{1/8}. For small h' = h'(η) this gives (i). The function
 (ψ−ψ')F−∫_𝔻G_𝔻(·,ζ)[Q(ψ−ψ')F−2Re(∂_z𝒱(μ−μ'))QF]dA(ζ)+4Re∫_𝔻∂_ζG_𝔻(·,ζ)(μ−μ')f dA(ζ)
is continuous on the closed disc and vanishes on the circle. Its Laplacian is the change of L_F(ψ,μ)−(E+2Re(∂_z𝒱μ)Q)F, if ψ', μ' are replaced by ψ, μ. By (4.0), and since |f| ≤ C_ηM on the supports of μ and μ', it is ≤ C_ηMh'^{1/8} ≤ ηM/2 for small h'(η). This gives (iii). The support of μ ∈ C_c^∞(𝔻) has a distance ≥ c(η) from the circle, so the kernels of the second and third term of 𝒱 are smooth on the closed disc, and V = 𝒱μ is smooth there with bounds depending on η. This gives (ii). ∎


## 5. One step of the path

Let ε_2, C_2, B'(η) be as in Corollary 4.3 and, for 0 < λ ≤ ε_2, **A := 3C_2λ** ≤ ¼.

**Proposition 5.1.** Let 0 < λ ≤ ε_2, 0 ≤ s < 1. Let E be a real Lipschitz function on 𝔻, |E| ≤ λ, |E(z)−E(z')| ≤ Λ'|z−z'|, Q := (1−s)E, and let G ≢ 0 be a solution of ΔG+QG = 0 in 𝔻, |G| ≤ M. For every γ ∈ (0,1) there is τ_0 > 0, which depends only on γ, M, Λ' (not on G, E, s, λ), such that for 0 < τ ≤ min(τ_0,1−s) there are
- a vector field V of class C^∞ on the closed disc, tangential on the circle, V(0) = 0, and a real function ψ ∈ C_c^∞(𝔻), with ‖ψ‖_{C^α(𝔻̄)}+‖V_z‖_{C^α(𝔻̄)}+‖V_{z̄}‖_{C^α(𝔻̄)} ≤ A,
- a solution G' of ΔG'+Q'G' = 0 in 𝔻 with **Q' := (1−s−τ)·E∘g_τ**, where g_t is the flow of V (∂_tg_t = V(g_t), g_0 = id),

such that **|G' − ϕ·(G∘g_τ)| ≤ γτ** in 𝔻, where ϕ := exp∫_0^τψ(g_t)dt.

*Proof.* Put η := γ/(8(M+1)) and take ψ, μ, V, N_0 from Corollary 4.3 for F = G. Let B := B'(η). C_B denotes constants that depend only on B, M, Λ', and C_{B,h} constants that may depend also on the parameter h ∈ (0,1/(8B)) below. f = 2∂_zG.

**Flow.** V is smooth on the closed disc and tangential to the circle, V(0) = 0; so g_t is a diffeomorphism of the closed disc, g_t(0) = 0. By (i) of Corollary 4.3 the operator norm of DV is ≤ A, so ‖Dg_t−I‖ ≤ e^{At}−1, also for g_t^{-1} = g_{-t}, and e^{-At}(1−|z|) ≤ 1−|g_t(z)| ≤ e^{At}(1−|z|): the radial component ⟨V(z),z/|z|⟩ vanishes at the point z/|z| of the circle, so |⟨V(z),z/|z|⟩| ≤ A(1−|z|). Let
 a_t(z) = ∫_0^tψ(g_{t'}(z))dt', G_t := e^{a_t}·(G∘g_t), w := ψG+V·∇G; so ϕ = e^{a_τ}.
Then ∂_tG_t = ψG_t+V·∇G_t. (Indeed ∂_t(G∘g_t) = V·∇(G∘g_t), and ∂_ta_t = V·∇a_t+ψ.)

**The linearized equation.** For a function G ∈ W^{2,2}_loc and a smooth V we have
 Δ(V·∇G) = 4Re ∂_z(V_{z̄}f) + 2Re(V_z)ΔG + V·∇ΔG in 𝒟'. (5.1)
(Δ(V·∇G) = 4Re ∂_z∂_{z̄}(Vf) = 4Re ∂_z(V_{z̄}f+½VΔG), because f_{z̄} = ½ΔG is real, and 2∂_zu = u_x−iu_y for u = ΔG.) With ΔG = −QG and V·∇(QG) = Q(V·∇G)+(V·∇Q)G it follows that (Δ+Q)w = L_G(ψ,μ)−2Re(V_z)QG−(V·∇Q)G. By (iii) of Corollary 4.3
 (Δ+Q)w = ΔN_0 + EG − (V·∇Q)G in 𝒟'(𝔻). (5.2)

**The remainder.** Let G̃ := G_τ and R := (Δ+Q')G̃ ∈ 𝒟'(𝔻). We look for a continuous function N on the closed disc with
 ΔN = R in 𝔻, N = 0 on the circle, |N| ≤ ½γτ. (5.3)
Put q̂ := Q'−Q+τE−τV·∇Q and θ := τ^{-1}(G̃−G)−w, so that G̃ = G+τw+τθ. By (5.2)
 (Δ+Q')(G+τw) = (Q'−Q)G+τ(Δ+Q)w+τ(Q'−Q)w = τΔN_0+q̂G+τ(Q'−Q)w. (5.4)

*Interior.* Since QG is Lipschitz on compact subsets, the norm of G in C^{2,1/2} on {1−|z| ≥ h/4} is ≤ C_{B,h}. For τ ≤ 1, g_t maps {1−|z| ≥ h/2} into {1−|z| ≥ h/4}. Hence G_t−G = O(t) and ∇(G_t−G) = O(t), D²(G_t−G) = O(t^{1/2}) on {1−|z| ≥ h/2}, with constants C_{B,h}. Because τθ = ∫_0^τ[(ψG_t+V·∇G_t)−(ψG+V·∇G)]dt, we get
 |θ| ≤ C_{B,h}τ, |∇θ| ≤ C_{B,h}τ^{1/2} on {1−|z| ≥ h/2}. (5.5)

*Boundary layer.* In {1−|z| < 1/B} we have ψ = 0 and V is holomorphic. If 1−|z| < 1/(2B), then g_t(z) stays in {1−|z| < 1/B} for 0 ≤ t ≤ τ ≤ 1. So in {1−|z| < 1/(2B)} the map g_τ is holomorphic, G̃ = G∘g_τ, ΔG̃ = −|g_τ'|²(Q∘g_τ)G̃, |g_τ'|² = exp(2∫_0^τRe V_z(g_t)dt), and R = [Q'−|g_τ'|²Q∘g_τ]G̃ is a bounded function, |R| ≤ C_Bτ. There ΔN_0 = −(E+2Re(V_z)Q)G is bounded by C_B, too. Moreover |q̂| ≤ C_Bτ, |Q'−Q| ≤ C_Bτ, and |w| = |V·∇G| ≤ C_B/(1−|z|) by Lemma 1.2(a). So by (5.4)
 Θ := (Δ+Q')(τθ) satisfies |Θ| ≤ C_Bτ+C_Bτ²/(1−|z|) in {1−|z| < 1/(2B)}. (5.6)

*Construction of N.* Let χ ∈ C_c^∞(𝔻), 0 ≤ χ ≤ 1, χ = 1 for 1−|z| ≥ h, χ = 0 for 1−|z| ≤ h/2. Then
 Θ = Δ(χτθ)+Q'χτθ+(1−χ)Θ−2τ∇χ·∇θ−τθΔχ.
So R = ΔN for N := τN_0+τχθ−∫_𝔻G_𝔻(·,ζ)[ q̂G+τ(Q'−Q)w+τQ'χθ+(1−χ)Θ−2τ∇χ·∇θ−τθΔχ ](ζ)dA(ζ). We estimate the terms with (4.0):
- |τN_0| ≤ τηM ≤ γτ/8, and |τχθ| ≤ C_{B,h}τ².
- *Term q̂G.* We have q̂ = (1−s)[E∘g_τ−E−τV·∇E]−τ[E∘g_τ−E]. The second bracket is ≤ C_Bτ. With the bounded function α = V·∇E, the first bracket is ∫_0^τ(α∘g_t−α)dt. For k_z := G_𝔻(z,·)G a change of variables gives |∫k_z(α∘g_t−α)dA| = |∫α(k_z∘g_{-t}·det Dg_{-t}−k_z)dA| ≤ C_B(∫|k_z∘g_{-t}−k_z|dA+t∫|k_z|dA) ≤ C_Bt(∫|∇k_z|dA+∫|k_z|dA) ≤ C_Bt, because |∇k_z| ≤ M|∇_ζG_𝔻(z,ζ)|+CM·G_𝔻(z,ζ)/(1−|ζ|). So this term contributes at most C_Bτ².
- |τ(Q'−Q)w| ≤ C_Bτ²/(1−|ζ|) contributes at most C_Bτ²; τQ'χθ at most C_{B,h}τ².
- By (5.6), (1−χ)Θ contributes at most C_Bτh²+C_Bτ².
- By (5.5), the last two terms contribute at most C_{B,h}τ^{3/2}.
Together |N| ≤ τ(γ/8+C_Bh²)+C_{B,h}τ^{3/2}. First choose h (depending on B, M, Λ', γ) with C_Bh² ≤ γ/8, and then τ_0 with C_{B,h}τ_0^{1/2} ≤ γ/8. This gives (5.3) for τ ≤ τ_0. All integrands are bounded by C/(1−|ζ|), so N is continuous on the closed disc and vanishes on the circle.

**The exact solution.** Since |Q'| ≤ λ is small, there is a continuous M_1 with (Δ+Q')M_1 = Q'N in 𝔻, M_1 = 0 on the circle, |M_1| ≤ sup|N|. Put G' := G̃−N+M_1. Then (Δ+Q')G' = R−ΔN−Q'N+Q'N = 0, and |G'−ϕ·(G∘g_τ)| = |M_1−N| ≤ γτ. G' is bounded, so ΔG' is bounded and G' ∈ W^{2,p}_loc. ∎

## 6. Proof of Theorem 1

Let C_0 := 21C_2, ε_0 := min(ε_2,1/(2C_0)), let λ := ‖q‖ > 0 (for q = 0 take h = id, φ = 1) and A = 3C_2λ, so 7A = C_0λ ≤ ½.

### 6.1 Bounded F, Lipschitz potential
Let F be bounded, M_0 = sup|F|, and let q be Lipschitz with constant Λ_q, |q| ≤ λ. Let 0 < γ < 1, M_* := e^A(M_0+1), Λ' := e^AΛ_q, and let N ∈ ℕ with τ := 1/N ≤ τ_0(γ,M_*,Λ'). Put G_0 = F, E_0 = q. For k = 0,…,N−1 apply Proposition 5.1 with s = kτ, E = E_k, G = G_k. It gives V_k, ψ_k, the flow g_{k,t} of V_k, g_k := g_{k,τ}, ϕ_k, and
 G_{k+1} := G', E_{k+1} := E_k∘g_k.
Then (Δ+(1−kτ)E_k)G_k = 0, |E_k| ≤ λ, E_k has the Lipschitz constant ≤ e^{Akτ}Λ_q ≤ Λ', and sup|G_{k+1}| ≤ e^{Aτ}sup|G_k|+γτ, so sup|G_k| ≤ M_*. Let
 H_{k+1} := H_k∘g_k, Φ_{k+1} := ϕ_k·(Φ_k∘g_k), H_0 = id, Φ_0 = 1.
Then e_k := sup|G_k−Φ_k·(F∘H_k)| satisfies e_{k+1} ≤ e^{Aτ}e_k+γτ, so e_k ≤ γe^A. (In particular G_k ≢ 0 if γe^{2A} < M_0; we consider only such γ.)
For k = N the potential is (1−1)E_N = 0. So **U_γ := G_N is harmonic in 𝔻**, |U_γ| ≤ M_*. Let h_γ := H_N^{-1} and φ_γ := 1/(Φ_N∘h_γ). Then
 |F−φ_γ·(U_γ∘h_γ)| ≤ γe^{2A} in 𝔻. (6.1)
*Bounds for h_γ and φ_γ.* We have h_γ = g_{N−1}^{-1}∘…∘g_0^{-1}. So h_γ = X_1, where X_t(z) is the solution of ∂_tX_t = −V_k(X_t) for kτ ≤ t < (k+1)τ, X_0(z) = z. Moreover Φ_N = Π_kϕ_k∘g_{k+1}∘…∘g_{N−1}, so Φ_N∘h_γ = Π_kϕ_k∘X_{(k+1)τ}, and g_{k,t}(X_{(k+1)τ}) = X_{(k+1)τ−t}. This gives
 log φ_γ = −Σ_k∫_{kτ}^{(k+1)τ}ψ_k(X_t)dt.
The Jacobi matrix J_t = DX_t satisfies ∂_tJ_t = −DV_k(X_t)J_t, ‖DV_k‖ ≤ A, ‖DV_k(z)−DV_k(z')‖ ≤ A|z−z'|^α. By Gronwall's lemma ‖J_t‖ ≤ e^A, ‖J_t−I‖ ≤ e^A−1 ≤ 2A, and ‖J_t(z)−J_t(z')‖ ≤ e^{3A}A|z−z'|^α ≤ 3A|z−z'|^α. Since h_γ(0) = 0, it follows that ‖h_γ−id‖_{C^{1,α}(𝔻̄)} ≤ 7A = C_0λ. In the same way |log φ_γ| ≤ A, |log φ_γ(z)−log φ_γ(z')| ≤ A(e^A|z−z'|)^α, so ‖φ_γ−1‖_{C^α(𝔻̄)} ≤ 5A ≤ C_0λ.
*Limit γ → 0.* By the theorem of Arzelà and Ascoli there is a sequence γ → 0 such that h_γ → h in C¹(𝔻̄), φ_γ → φ uniformly on 𝔻̄, and U_γ → U locally uniformly in 𝔻, U harmonic. The bounds remain true for h and φ; h maps the closed disc into itself and the circle into the circle, and it is injective because ‖Dh−I‖ ≤ ½; so h is a homeomorphism of the closed disc onto itself with h(𝔻) = 𝔻, h(0) = 0. From (6.1) we obtain F = φ·(U∘h) in 𝔻.

### 6.2 The general case
Let q ∈ L^∞(𝔻), λ = ‖q‖ ≤ ε_0, and let F ≢ 0 be a solution in 𝔻. Let r_n ↑ 1. For fixed n choose a Lipschitz function q_n on 𝔻 with |q_n| ≤ λ, so close to q in L²(r_n𝔻) that the solution D_n of (Δ+q_n)D_n = (q−q_n)F in r_n𝔻, D_n = 0 on the boundary, satisfies |D_n| ≤ 1/n (F is bounded in r_n𝔻, and |D_n| ≤ C‖(q−q_n)F‖_{L²(r_n𝔻)}). Then F_n := F+D_n solves (Δ+q_n)F_n = 0 in r_n𝔻, and F_n → F locally uniformly in 𝔻. The function F_n(r_nz) is a bounded solution in 𝔻 with the Lipschitz potential r_n²q_n(r_nz), which is bounded by λ, and it is ≢ 0 for large n. By 6.1
 F_n(r_nz) = φ_n(z)U_n(h_n(z)), ‖φ_n−1‖_{C^α(𝔻̄)} ≤ C_0λ, ‖h_n−id‖_{C^{1,α}(𝔻̄)} ≤ C_0λ, h_n(0) = 0, h_n(𝔻) = 𝔻.
For a subsequence h_n → h in C¹(𝔻̄) and φ_n → φ uniformly, with the same bounds, and h is a homeomorphism of the closed disc as in 6.1. If K ⊂ 𝔻 is compact, then the sets h_n^{-1}(K) lie in one compact subset K' of 𝔻, and |U_n| ≤ 2sup_{K'}|F_n(r_n·)| on K. So U_n is locally bounded and, for a subsequence, U_n → U locally uniformly, U harmonic. For n → ∞ we get F = φ·(U∘h) in 𝔻. This proves Theorem 1. ∎

## 7. Remarks

**7.1 P-moves (or local vector fields) alone do not suffice.** A natural attempt is to look for w with Δw = ρ and |w| ≤ C·S_F, where S_F is the local size of F, that is, to use only the factor φ and displacements V of the order of the local scale. By duality this leads to inequalities of the following type (this step is only the motivation and is heuristic). For a harmonic function H in 𝔻 let S_H = |H|+(1−|z|)|∇H|. *The inequality S_H(0)S_Ψ(0) ≤ C∫_{|z|=1−s}S_HS_Ψ s^{-1}|dz| for all harmonic H, Ψ and all small s is false.* Example: H = P[δ_i−δ_{−i}], Ψ = P[δ_1−δ_{−1}] (P = Poisson integral). Then S_H(0) = |∇H(0)| ≠ 0 and S_Ψ(0) ≠ 0. On |z| = 1−s, at the distance t ≥ s from i, we have S_H ≤ Cs/t², and S_Ψ ≤ Cst, because Ψ = 0 on the imaginary axis; at distance ≤ s, S_HS_Ψ ≤ Cs^{-1}s². The same holds near −i, ±1, and elsewhere S_HS_Ψ ≤ Cs². So the integral is ≤ Cs^{-1}·s²log(1/s) = Cs·log(1/s) → 0. In the proof above this problem does not occur, because the fields V = 𝒱μ of the V-moves are not small at small scales (they move the small-scale structure almost rigidly; only their strain and rotation are controlled).

**7.2 Where the case "φ given" is different.** If φ is prescribed, then ψ is prescribed (u = F/φ replaces F and ψ = 0), and only V-moves are allowed. On a plateau of u with a level ≠ 0, where ∇u is almost 0, no mass can pass. This is the mechanism of (A1), (A4) on the sheet. The factor φ of Theorem 1 is used exactly on such plateaus (Case 1).

**7.3 Zeros of F.** Zeros of F, multiple zeros and critical zeros need no special treatment: near them s(x) is small, the initial strengths 2s(x)² are small, V-moves are exact (w = Re(Vf) is the exact infinitesimal effect of moving the zero set), and P-moves are used only where F ≠ 0. In the nonlinear step no property of the zero set is used.

**7.4 Regularity.** The exponent α comes only from the size of the constants in Lemma 3.1 (c_8 and κ); it is not optimal, and we do not know the best exponent. If only bi-Lipschitz h is needed, the Hölder estimates (part (d) of Lemma 3.1, (4.3), (4.4)) can be omitted except in Section 4.4.

## 8. Points that a reader should attack first

1. **Lemma 3.1(b)**, the contraction for *all* z, and the order of the constants: R_0 (uses only the absolute constant C_3 of Beurling's estimate and the Schwarz lemma), then r_0, ℓ, N_2, ϑ, τ, K_0, and ε_1 last. In particular the exponent κ = 1/8 < 1/4 in type (iii), and that K_0 does not enter into (b).
2. **Case 2:** the lower bound for |f| off small discs (Lemma 2.1, compactness over finitely many grid regions), and that sources and targets are admissible points of the same connected grid region T.
3. **Case 1:** (2.1), the smoothing of the exit measure, and that F ≥ ¼ on T is all that is used.
4. **The barrier** in 3.4: Lemma 1.3, T∩𝖪 = ∅, and Beurling's theorem.
5. **Lemma 1.1(b)**: ∂_z𝒱μ (not only its real part) is bounded, including the reflected term and the term with V_0(0); then (4.2).
6. **Lemma 4.1 and Proposition 4.2:** the residual potential is small on the whole disc, uniformly in F, although F may be large or wild near ∂𝔻.
7. **Proposition 5.1:** (5.1), (5.2), the boundary layer (conformal flow), and that τ_0 does not depend on G.
8. **Section 6:** the composition order G_{k+1} ≈ ϕ_k·(G_k∘g_k), the formula for log φ_γ, and the Gronwall estimates.
9. **(4.3), (4.4):** the Hölder estimate for the sums, which gives C^{1,α} instead of Lipschitz.

## 9. Tools, literature, credit

* *Question:* F. Nazarov, L. Polterovich, M. Sodin, Amer. J. Math. 127 (2005), 879–910, §7.1; arXiv:math/0402412. The factorization with a quasiconformal h: Lemma 3.4 there; see also G. Alessandrini, R. Magnanini, SIAM J. Math. Anal. 25 (1994), 1259–1268. A neighbouring result (one bi-Lipschitz map for all solutions of div(A∇u) = 0 if det A is constant): Y. Cai, J. Zhu, J. Zhuge, arXiv:2512.07297 (preprint), Section 6; for A = φ²I it applies only if φ is constant.
* *Classical tools:* Schwarz lemma for harmonic functions; Beurling's projection theorem (A. Beurling, thesis, 1933; L. Ahlfors, Conformal Invariants, Ch. 3; J. Garnett, D. Marshall, Harmonic Measure, Ch. III); Hurwitz' theorem; Bogovskii's operator (M. E. Bogovskii 1979; G. P. Galdi, An Introduction to the Mathematical Theory of the Navier–Stokes Equations, Section III.3); similarity principle (L. Bers; I. N. Vekua); Vitali's covering lemma; interior Schauder estimates.
* *From this project:* the reduction of the question to a linear problem and the obstruction for φ given before F: `targets/bilipschitz-factorization-2` (A1)–(A4); lower bounds for φ a solution chosen after F: `constructor_B.md` in this folder.
* *New as far as we can tell:* Theorems 1 and 2, the path method for this question, the one-step lemma. The searches of 6 and 22 December 2026 (see the sheet) found no paper on bi-Lipschitz versions of the factorization; no new search was made for this text.
