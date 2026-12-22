Curated by Paata Ivanisvili

# N078, t ≍ r: the pressure at the critical point −2/π, and when the linear part of the rate is present

Addition to `constructor_A.md` (md5 91471e32b6acddfadcff3301fc7eecf7, unchanged). Constructor A, 22 December 2026 (Pacific time). Notation, lemma and formula numbers are those of `constructor_A.md`.

**Status: PROVED (awaiting audit): Theorem 4 and Corollary 5.** They decide the question left open there: p(−2/π) is always finite, p'(s) → −∞ as s ↓ −2/π, and κ_c is finite for generic h (for instance if h ∈ C⁴ and the maxima of −Δh are non-degenerate) and infinite if −Δh attains its maximum on a set of positive measure. As a by-product the finiteness of p on (−2/π,0) is proved without the Seip–Wallstén theorem, so that Theorems 1–3 no longer depend on a black box other than the Gärtner–Ellis theorem.

---

## 1. Claims

> **Theorem 4.** (a) There is an absolute constant C with p(s) ≤ C for −2/π < s < 0. Hence p(−2/π) := lim_{s↓−2/π}p(s) = sup_LL^{−2}log Z_L(−2/π) is finite.
> (b) For −2/π < s < 0 the one-sided derivatives satisfy p'_±(s) ≤ ½log(1+πs/2)+γ/2. In particular p'(s) → −∞ as s ↓ −2/π.
>
> **Corollary 5.** Let h, A_+, P_+, κ_c be as in Theorems 2 and 3. Then P_+(4/A_+) < ∞ for every h. Let N(τ) = |{x ∈ ℂ : −Δh(x) ≥ A_+−τ}|.
> (a) If N(τ) ≤ C_0τ for 0 < τ ≤ τ_0, then κ_c < ∞; so J_+(κ) = 4κ/A_+−P_+(4/A_+) for κ ≥ κ_c. This holds if h ∈ C⁴ and all maximum points of −Δh are non-degenerate.
> (b) κ_c ≥ (1/2π)∫_{Δh<0}|Δh|(½log(A_+/(A_+−|Δh|))−γ/2)dA. So κ_c = ∞ if ∫_{Δh<−A_+/2}log(1/(A_++Δh))dA = ∞, in particular if −Δh = A_+ on a set of positive measure; then the supremum in Theorem 2 is attained at some θ < 4/A_+ for every κ > 0, and there is no linear part.

*Meaning.* For generic h the large deviation at the scale t ≍ r has a condensation transition: up to κ_c the deviation is spread over the whole support of Δh, beyond κ_c the excess κ−κ_c is carried by one well near a maximum point of −Δh.

## 2. A lower bound for Gram determinants of well distributed points
Γ(z_1,…,z_N) denotes the matrix (E F̂(z_i)F̂(z_j)‾)_{i,j}; its diagonal entries are 1.

**Lemma 15.** For all C_0, δ_0 > 0 there is C such that the following holds. Let N ≥ 1, D_1 = D(0,√N), let C_1,…,C_N be a partition of D_1 (up to null sets) into sets of area π, and let z_j ∈ D_1 satisfy |z_j−x| ≤ C_0 for all x ∈ C_j, and |z_i−z_j| ≥ δ_0 for i ≠ j. Then det Γ(z_1,…,z_N) ≥ e^{−CN}. Moreover det Γ(z_j, j ∈ I) ≥ e^{−CN} for every I ⊂ {1,…,N}.
*Proof.* The second statement follows from the first: by the inequalities of Fischer and Hadamard det Γ(z_1,…,z_N) ≤ det Γ(z_j,j∈I)·Π_{j∉I}1.
Γ = BB*, B = (e_k(z_j))_{j; k≥0}, e_k(z) = z^ke^{−|z|²/2}/√k!. By the Cauchy–Binet formula and Vandermonde's determinant
 det Γ ≥ |det(e_k(z_j))_{k<N}|² = e^{−𝓔}, 𝓔 = Σ_j|z_j|²−Σ_{i≠j}log|z_i−z_j|+Σ_{k<N}log k!.
We show 𝓔 ≤ CN. Let β = π^{−1}1_{D_1}dA = Σν_j, ν_j = π^{−1}1_{C_j}dA (probability measures), V(z) = ∫log|z−y|dβ(y). For |z| ≤ √N, V(z) = ½|z|²−½N+½N log N; so |z_j|² = 2V(z_j)+N−N log N. Also ∫V dβ = ½N²log N−¼N², and Σ_{k<N}log k! = ½N²log N−¾N²+O(N) by Stirling's formula. Put ρ_j = δ_{z_j}−ν_j. Expanding,
 Σ_{i≠j}∬log|x−y|dρ_i(x)dρ_j(y) = Σ_{i≠j}log|z_i−z_j|−2Σ_iV(z_i)+∫V dβ+O(N),
the error coming from the omitted diagonal terms ∫log|z_i−y|dν_i(y) and ∬log|x−y|dν_idν_i, which are O(1). Hence
 𝓔 = −Σ_{i≠j}∬log|x−y|dρ_idρ_j+[N²−N²log N+(½N²log N−¼N²)+(½N²log N−¾N²)]+O(N) = −Σ_{i≠j}∬log|x−y|dρ_idρ_j+O(N).
Replace δ_{z_j} by the uniform probability measure κ_j on D(z_j,δ_0/4), ρ̃_j = κ_j−ν_j. As the discs are disjoint, ∬log|x−y|dκ_idκ_j = log|z_i−z_j| for i ≠ j; the potential of κ_i differs from log|·−z_i| only in D(z_i,δ_0/4), so the mixed terms change by O(1) for each i after summation over j; and the diagonal terms ∬log|x−y|dρ̃_jdρ̃_j are O(1). So with ρ̃ = Σρ̃_j, 𝓔 = −∬log|x−y|dρ̃dρ̃+O(N).
ρ̃ is a bounded function with compact support and integral 0. With φ = ∫log|·−y|dρ̃(y) = O(1/|x|) we have Δφ = 2πρ̃ and −∬log|x−y|dρ̃dρ̃ = (1/2π)∫|∇φ|²dA. Each ρ̃_j has a bounded density, integral 0 and support in the disc B_j = D(z_j,C_0+δ_0); let u_j solve Δu_j = ρ̃_j in B_j with zero Neumann data and let G_j = ∇u_j in B_j, G_j = 0 elsewhere. Then div G_j = ρ̃_j on ℝ² and ‖G_j‖_{L²} ≤ C. Every point lies in at most C of the B_j (the z_j are δ_0-separated), so 𝐆 = ΣG_j satisfies ‖𝐆‖²_{L²} ≤ CN and div 𝐆 = ρ̃. Hence ∫|∇φ|² = −∫φΔφ = 2π∫∇φ·𝐆 ≤ 2π‖∇φ‖‖𝐆‖, that is ‖∇φ‖_{L²} ≤ 2π‖𝐆‖_{L²}, and 𝓔 ≤ 2π‖𝐆‖²+CN ≤ CN. ∎

## 3. Proof of Theorem 4(a)
**Geometry.** Let n ≥ 20. Tile the plane by half-open squares ("tiles") of side √π and area π such that the square 𝓡 = [−½n√π,½n√π)² is a union of n² tiles. Let η = √π/2. For every y the lattice y+ηℤ² has exactly 4 points in each tile. Let G_y = (y+ηℤ²)∩𝓡; it is a 2n×2n grid. Call a set Λ ⊂ G_y *admissible* if |Λ| = n² and there is a bijection of Λ to the tiles of 𝓡 such that each point is at distance ≤ η from its tile.

**Lemma 16.** There is an absolute C such that det Γ(Λ') ≥ e^{−Cn²} for every subset Λ' of an admissible set Λ.
*Proof.* Let N = 16n², R_1 = √N = 4n, D_1 = D(0,R_1); 𝓡 ⊂ D(0,2n) (half diagonal n√(π/2)). Let 𝓘 be the union of the tiles contained in D(0,R_1−10); it contains 𝓡, and {R_1−10 < |x| < R_1} ⊂ D_1∖𝓘 ⊂ {R_1−13 < |x| < R_1} up to null sets, because a tile that meets D(0,R_1−10−√(2π)) lies in D(0,R_1−10). The area of D_1∖𝓘 is a multiple of π; cut it by rays from 0 into pieces of area π. The opening angle of a piece lies between π/(13R_1) and 2π/(15R_1) (areas of the two annuli). So the pieces have diameters ≤ C. In each piece take the point of modulus R_1−5 on its bisector; two such points have distance ≥ 2(R_1−5)/(13R_1) ≥ 0.1. In each tile of 𝓘 outside 𝓡 take the centre, and for the tiles of 𝓡 take the points of Λ according to the bijection. The points of Λ lie in 𝓡 and in a lattice of mesh η, so all these N points are 0.1-separated, and Lemma 15 applies with absolute C_0, δ_0. ∎

**The averaged field.** Let S(z) = −(1/π)∫_{D(z,1)}U dA. As log|F| is subharmonic and the mean of |y|²/2 over D(z,1) is |z|²/2+¼,
 (3.1) |F̂(z)| ≤ e^{1/4−S(z)} for all z ∈ ℂ.
Let y be fixed, G = G_y, and s = (s_z)_{z∈G} ∈ ℤ^G. For an admissible Λ let Λ_+ = {z ∈ Λ : s_z > 0}. By (3.1), the density bound for (F̂(z))_{z∈Λ_+} and Lemma 16,
 (3.2) P{S(z) ≥ s_z ∀z ∈ G} ≤ P{|F̂(z)| ≤ e^{1/4−s_z} ∀z ∈ Λ_+} ≤ det Γ(Λ_+)^{−1}Π_{z∈Λ_+}e^{1/2−2s_z} ≤ exp(Cn²−2Σ_{z∈Λ}(s_z)_+).

**Lemma 17.** For u : G → [0,∞) there is an admissible Λ with Σ_{z∈Λ}u_z ≥ ¼Σ_{z∈G}u_z+(3/64)Σ_{z~z'}|u_z−u_{z'}|, the last sum over the edges (pairs of neighbours) of the grid G.
*Proof.* The edges of a grid are the disjoint union of four matchings. Fix one, 𝓜. Choose in each tile of 𝓡 one of its 4 points of G, uniformly and independently; let Λ_0 be the set of chosen points. For each edge {z,z'} ∈ 𝓜 that has exactly one endpoint in Λ_0, replace this endpoint by the one with the larger value of u. The edges of 𝓜 are disjoint, so the new set Λ is admissible. The expectation of Σ_Λu is at least ¼Σ_Gu+Σ_{{z,z'}∈𝓜}(3/16)|u_z−u_{z'}|: for an edge with u_z ≤ u_{z'} the gain is u_{z'}−u_z if z ∈ Λ_0, z' ∉ Λ_0, an event of probability ≥ ¼·¾. So for each 𝓜 there is a Λ with at least this value; take the best of the four matchings. ∎

**Sum over profiles.** Let 0 < ϵ ≤ ½. As ∫_𝓡S dA is the mean over y ∈ [0,η)² of η²Σ_{z∈G_y}S(z), and (2/π)η² = ½, Jensen's inequality gives
 E exp((1−ϵ)(2/π)∫_𝓡S dA) ≤ sup_yE exp(½(1−ϵ)Σ_{z∈G_y}S(z)).
Split according to the integer parts s_z = ⌊S(z)⌋. As |G| = 4n², by (3.2) and Lemma 17 with u_z = (s_z)_+ the right side is at most
 e^{Cn²}Σ_{s∈ℤ^G}exp(½(1−ϵ)Σ_Gs_z−½Σ_G(s_z)_+−(3/32)Σ_{z~z'}|u_z−u_{z'}|) = e^{Cn²}Σ_sexp(−½ϵΣ(s_z)_+−½(1−ϵ)Σ(s_z)_−−(3/32)Σ_{z~z'}|u_z−u_{z'}|).
Since |s_z−s_{z'}| ≤ |u_z−u_{z'}|+(s_z)_−+(s_{z'})_− and each point has at most 4 neighbours, (1/32)Σ_{z~z'}|s_z−s_{z'}| ≤ (1/32)Σ|u_z−u_{z'}|+(1/8)Σ(s_z)_−. So the exponent is at most −(1/32)Σ_{z~z'}|s_z−s_{z'}|−½ϵΣ(s_z)_+−(1/8)Σ(s_z)_−. Keep only the edges of a spanning tree of G and, in the last two sums, one point z_0:
 Σ_s… ≤ (Σ_{m∈ℤ}e^{−|m|/32})^{|G|−1}Σ_{m∈ℤ}e^{−½ϵm_+−m_−/8} ≤ C^{n²}·C/ϵ.
Altogether
 (3.3) log E exp((1−ϵ)(2/π)∫_𝓡S dA) ≤ Cn²+log(C/ϵ), C absolute.

**Conclusion.** Let s' = −(1−ϵ)2/π. By Fubini's theorem ∫_𝓡S dA = −∫Uw dA, w = 1_𝓡*(π^{−1}1_{D(0,1)}), 0 ≤ w ≤ 1, w = 1 on a square 𝓡' of side L' = n√π−2. The proof of Lemma 4 applies without change to weights (replace a_j, b_j by ∫_{square_j}w_1, ∫_{square_j}w_2): E exp(s'∫(w_1+w_2)U) ≥ E exp(s'∫w_1U)·E exp(s'∫w_2U) for bounded w_1,w_2 ≥ 0 with bounded supports. With w_1 = 1_{𝓡'} and w_2 = w−w_1, and E exp(s'∫w_2U) ≥ exp(|s'|(γ/2)∫w_2) ≥ 1,
 L'²a_{L'}(s') = log E exp(s'∫_{𝓡'}Ū dA) ≤ log E exp(s'∫_{𝓡'}U dA) ≤ log E exp(s'∫wU dA) ≤ Cn²+log(C/ϵ)
(s'γ/2 < 0). Divide by L'² and let n → ∞ with ϵ fixed: p(s') ≤ C, for every ϵ ∈ (0,½]. For −1/π ≤ s < 0 use convexity and p(0) = 0. By lower semicontinuity p(−2/π) ≤ C. **Theorem 4(a) is proved.** ∎

(The zero mode of the profile, i.e. the depth of a well that covers everything, produces only the factor C/ϵ, that is, nothing per unit area. The proof used neither (SW) nor Lemma 3(a) for s < 0.)

## 4. Proof of Theorem 4(b)
Fix −2/π < s < 0. For ϱ ≥ 1 let D = D(0,ϱ), Z_D(s) = E exp(s∫_DŪ dA), b_ϱ(s) = |D|^{−1}log Z_D(s).

(4.1) *b_ϱ(s) → p(s) as ϱ → ∞.* D contains disjoint translates of Q_ℓ that cover all but o(ϱ²) of its area, so by Lemma 4 and Jensen's inequality liminf b_ϱ(s) ≥ a_ℓ(s) for every ℓ. Conversely let Q be a square of side 2ϱ containing D; in the same way 4ϱ²p(s) ≥ log Z_Q(s) ≥ |D|b_ϱ(s)+(4ϱ²−|D|−o(ϱ²))a_ℓ(s); let ϱ → ∞, then ℓ → ∞. By convexity p'_−(s) ≤ liminf b_ϱ'(s). Also Z_D(s'') ≤ Z_Q(s'') ≤ e^{4ϱ²p(s'')} for −2/π < s'' < 0.

*Scaling.* Let R be the law with density e^{s∫_DŪ}/Z_D(s) with respect to P; so b_ϱ'(s) = |D|^{−1}E_R∫_DŪ dA and log Z_D(s) = sE_R∫_DŪ dA−H(R|P). Let a > 0, n = ⌈ϱ²+ϱ^{1.6}⌉, F = F_<+F_≥ with F_< = Σ_{k<n}ζ_kz^k/√k!, and let R_a be the image of R under the map ζ_k ↦ e^{−a}ζ_k (k < n), ζ_k ↦ ζ_k (k ≥ n). A change of variables gives
 H(R_a|P) = H(R|P)+2an−(1−e^{−2a})E_RΣ_{k<n}|ζ_k|².
Since log|e^{−a}F_<+F_≥| = −a+log|F|+log|1+(e^a−1)F_≥/F|, the Gibbs inequality log Z_D(s) ≥ sE_{R_a}∫_DŪ dA−H(R_a|P) becomes, with |D| = πϱ² and Ξ = ∫_Dlog(1+(e^a−1)|F̂_≥|/|F̂|)dA,
 (4.2) (1−e^{−2a})E_RΣ_{k<n}|ζ_k|² ≤ 2an−|s|a|D|+|s|E_RΞ = aϱ²(2−π|s|)+2a(n−ϱ²)+|s|E_RΞ.

*E_RΞ ≤ C for large ϱ.* Let σ = exp(−ϱ^{1.1}), C_a = e^a−1, and 𝓑 = {max_D|F̂_≥| > σ²}∪{∫_DR_σ(F̂)dA > 1}. Off 𝓑, if C_aσ ≤ 1: where |F̂| ≥ σ the integrand of Ξ is ≤ C_aσ, and where |F̂| < σ it is ≤ log(1+σ/|F̂|) ≤ R_σ(F̂)+½log 2 ≤ 2R_σ(F̂). So Ξ ≤ C_aσ|D|+2 ≤ 3. For |z| ≤ ϱ+2, Var F̂_≥(z) ≤ P{Poisson((ϱ+2)²) ≥ n} ≤ exp(−cϱ^{1.2}), so P{max_D|F̂_≥| > σ²} ≤ Cϱ²exp(−c exp(cϱ^{1.2}−4ϱ^{1.1})) (as in Lemma 1(a) of `targets/jlm-critical-scale/constructor_A.md`: subharmonicity of |F_≥|² and Jensen's inequality); and by Lemma 14 with T = ϱ^{1.1}, applied to Cϱ² unit discs, P{∫_DR_σ(F̂) > 1} ≤ exp(−ϱ^{2.15}) for large ϱ. So P(𝓑) ≤ 2exp(−ϱ^{2.15}). Choose p' > 1 with p'|s| < 2/π and q' = p'/(p'−1). For a variable Y ≥ 0, as Z_D(s) ≥ 1, Hölder's inequality gives
 (4.3) E_R[Y;𝓑] ≤ (Z_D(p's))^{1/p'}(E Y^{2q'})^{1/2q'}P(𝓑)^{1/2q'} ≤ e^{C(s)ϱ²}(E Y^{2q'})^{1/2q'}exp(−cϱ^{2.15}),
which tends to 0 for Y = Ξ and for Y = ∫_D|F̂_≥|²dA, whose moments grow at most polynomially in ϱ. Hence E_RΞ ≤ 4 for large ϱ, and E_R∫_D|F̂_≥|²dA → 0.

*Lower bound for the left side.* As π^{−1}∫_ℂ|e_k|²dA = 1 and the e_k are orthogonal, Σ_{k<n}|ζ_k|² = π^{−1}∫_ℂ|F̂_<|²dA ≥ π^{−1}∫_D|F̂_<|²dA. For δ > 0, |F̂|² ≤ (1+δ)|F̂_<|²+(1+δ^{−1})|F̂_≥|². By Jensen's inequality
 |D|^{−1}E_R∫_D|F̂|²dA ≥ exp(|D|^{−1}E_R∫_D2U dA) = exp(2b_ϱ'(s)−γ).
So E_RΣ_{k<n}|ζ_k|² ≥ (1+δ)^{−1}ϱ²e^{2b_ϱ'(s)−γ}−o(1). Insert this in (4.2), divide by ϱ² and let ϱ → ∞, using liminf b_ϱ'(s) ≥ p'_−(s); then δ → 0:
 (1−e^{−2a})e^{2p'_−(s)−γ} ≤ a(2−π|s|).
Divide by 2a and let a → 0: e^{2p'_−(s)−γ} ≤ 1−π|s|/2 = 1+πs/2. This is the claim for p'_−. For p'_+ let s_j ↓ s: p'_+(s) ≤ p'_−(s_j) ≤ ½log(1+πs_j/2)+γ/2. **Theorem 4(b) is proved.** ∎

## 5. Proof of Corollary 5
Let g = Δh, θ_1 = 4/A_+. Since p is bounded on [−2/π,2A_−/(πA_+)] by Theorem 4(a) and continuity, P_+(θ_1) = ∫p(θ_1g/2π)dA < ∞. As in Section 11 of `constructor_A.md`, κ_c is the limit as θ ↑ θ_1 of D^−P_+(θ) = ∫(g/2π)m_θ^−dA, where (g/2π)m_θ^− ≥ 0 increases to (g/2π)m; on {g < 0}, |m(x)| = f(v(x)), v = A_++g ≥ 0, f(τ) := |p'_+(−2/π+2τ/(πA_+))| for τ > 0, f(0) = lim_{τ↓0}f(τ) = ∞ (Theorem 4(b)); note θ_1g/2π = 2g/(πA_+) = −2/π+2v/(πA_+).
(a) f is non-increasing on (0,A_+). On {g > 0} and on {−A_++τ_0 ≤ g < 0} m is bounded. On {v < τ_0} (N(0+) = 0, so v > 0 a.e. there), for λ > 0 the set {v < τ_0, f(v) > λ} is contained in {v ≤ τ_λ}, τ_λ = sup{τ ≤ τ_0 : f(τ) > λ}, and has measure ≤ C_0τ_λ. So
 ∫_{v<τ_0}f(v)dA ≤ C_0∫_0^∞τ_λdλ = C_0∫_0^{τ_0}f(τ)dτ = C_0(πA_+/2)[p(−2/π)−p(−2/π+2τ_0/(πA_+))] < ∞.
Hence κ_c < ∞, and Theorem 3(a) applies. If h ∈ C⁴ and all maximum points of −g ∈ C² are non-degenerate, they are isolated, hence finitely many, x_1,…,x_m; v ≥ c|x−x_i|² near x_i and v ≥ c elsewhere; so N(τ) ≤ πmτ/c for small τ.
(b) By Theorem 4(b), with 1+(π/2)·2g/(πA_+) = (A_+−|g|)/A_+ for g < 0, |m| ≥ ½log(A_+/(A_+−|g|))−γ/2 on {g < 0}, and (g/2π)m ≥ 0 everywhere. Integrate. The negative part of the integrand is bounded with bounded support, so the integral in (b) is +∞ under the condition stated. If κ_c = ∞, then κ < κ_c for every κ, and the supremum is attained by Theorem 3(a). ∎

## 6. Checks
1. *Consistency of (b) with a direct lower bound.* The Gaussian trial law with variances e^{−2a} gives p(s) ≥ π^{−1}sup_a(1−e^{−2a}−aπ(s+2/π)) = π^{−1}(1−τ+τ log τ), τ = 1+πs/2 (as in Lemma 8). So p(−2/π) ≥ 1/π.
2. *Numerical check* (evidence only; `code_A/pressure_mc.py`): Monte Carlo values of a_L(s) for L = 1, 2, 4, 6 increase with L for s < 0, as Lemma 4 requires: at s = −0.5 they are 0.033, 0.070, 0.113, 0.120 (statistical error ≤ 0.004 at L = 6), and the bound of item 1 is p(−0.5) ≥ 0.145. The slope of a_6 between −0.6 and −0.4 is about −0.5; the bound (b) at −0.5 is −0.48.
3. *Why one well.* In (3.3) the cost of a difference of the depths in neighbouring cells is linear in the difference; a common depth of a large region costs nothing extra per unit area at s = −2/π. This is the reason why at the critical slope an arbitrarily deep well can be added at the price 2/π per unit of ∫|Ū|.
4. *h ∈ C²_0 only:* then N(τ) can have any behaviour. Between the conditions of (a) and (b) nothing is claimed.

## 7. Consequences for the text of Theorem 3
For generic h the rate function J_+ is affine on [κ_c,∞) with κ_c < ∞, and the same for J_− with the maxima of Δh. If h is, for example, a function with Δh constant equal to −A_+ on an open set (a paraboloid cap), then J_+ is not affine on any half-line, and J_+(κ) < 4κ/A_+−P_+(4/A_+)+ϵ(κ) with ϵ(κ) → 0.

## 8. Literature
The energy estimate in Lemma 15 is the standard splitting of the energy of the one-component plasma into neutral cells; the use of the Vandermonde determinant as a lower bound for det Γ is natural for the Gaussian entire function (compare Ghosh–Nishry 2018, Section 2). The comparison of a well with a height function above a wall is known for interface models ("entropic repulsion"). No statement on p(−2/π) or on a condensation transition for linear statistics of zeros was found in the searches listed in `constructor_A.md`. *Verdict:* NEW AS FAR AS WE CAN TELL.

## 9. Steps an auditor should attack hardest
1. Lemma 15: the cancellation of the terms of order N²log N and N², and the L² bound for ∇φ.
2. Lemma 16: that every admissible Λ can be completed to N separated points with cells of bounded diameter.
3. (3.2) and Lemma 17: Λ may depend on s but not on F.
4. (4.2): the change of variables and the sign of each term.
5. (4.3): that E_RΞ is bounded although R has a density of size e^{O(ϱ²)}.

## Errata and notes (22 December 2026, added after the audit had started; nothing above was changed)
1. Section 7, last sentence: read "J_+(κ) = 4κ/A_+−P_+(4/A_+)+ϵ(κ) with ϵ(κ) > 0 and ϵ(κ) → 0 as κ → ∞" (J_+(κ) ≥ 4κ/A_+−P_+(4/A_+) always holds; equality for one κ would mean that the supremum is attained at 4/A_+, that is, κ ≥ κ_c).
2. `constructor_A3.md`, Theorem 7, gives a second proof of Theorem 4(b), which does not use Lemma 14, and the better bound p'_±(s) ≤ ½log(1+πs/2) (no term γ/2). The bound in Corollary 5(b) improves accordingly (Corollary 8(c) there). Theorem 4(b) and Corollary 5 as stated above remain correct.
