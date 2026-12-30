Curated by Paata Ivanisvili

# N082, third folder, constructor B (negative side): one F against all φ for potentials that are small in the scale-invariant norm; the lower bound 1 + c‖q‖log(1/‖q‖) for small bounded potentials; one-sided bounds

Tuesday 29 December 2026, PT. Conventions: ∂_z = ½(∂_x−i∂_y), dA = area, ⨍ = mean value, C, c = positive constants. "Harmonic after h" means: (F/φ)∘h^{−1} is harmonic, that is F = φ·(U∘h) with U harmonic.

## 0. Status and claims

**Status: PARTIAL (negative answer in the scale-invariant setting; the question for small ‖q‖_∞ stays open).** All proofs are complete and written below; no outside check yet.

* *One F against all φ, for every constant L.* **Negative** if the smallness of q is measured by the conformally invariant norm ‖q‖_* = sup(1−|z|²)²|q|, or by sup|φ₀−1|, the quantity that controls the quasiconformal constant of the map of the source (Theorem 4: one F defeats all solutions φ with two-sided bounds and all quasiconformal h, with no constant at all; q may even satisfy (1−|z|²)²q → 0 at the circle). **Open** if ‖q‖_∞ is small, the setting of the source. There the constant must be at least 1+c‖q‖log(1/‖q‖) (Theorem 2), a generic F defeats all φ outside a set of first category (Theorem 3), and heuristics speak for a positive answer (Part VI).
* *One-sided bounds, φ given before F* (second open item of the sheet): **negative** (Theorem 1), in particular for the function φ of Lemma 3.3 of the source and for (Q2-Lip) with this φ.

### Claims (self-contained)
Let q ∈ C^∞(𝔻̄) be real, 𝔻 = {|z| < 1}. A homeomorphism h of a domain onto a plane domain is K-quasiconformal if h ∈ W^{1,2}_loc and |Dh|² ≤ K|J_h| a.e. (operator norm; both orientations allowed). All solutions are real.

**Theorem 1 (one-sided bounds, φ given before F).** Let φ > 0 solve Δφ+qφ = 0 in 𝔻 and let φ be not constant in ½𝔻. Let K ≥ 1, L < ∞. There is a solution F of ΔF+qF = 0 in 𝔻 such that every K-quasiconformal homeomorphism h of 𝔻 onto 𝔻 with h(0) = 0 and F = φ·(U∘h), U harmonic in 𝔻, satisfies
 ess sup_{½𝔻}|Dh| > L and ess sup_{h(½𝔻)}|D(h^{−1})| > L.
Hence also ess sup_{½𝔻}|J_h| > L²/K: the area of h(E) is not bounded by a constant times the area of E.

**Theorem 2 (one F against all φ, constants close to 1).** Let q₀ ∈ C^∞(𝔻̄) be real, q₀ ≢ 0 in ½𝔻. There are c > 0, λ₀ > 0, depending only on q₀, such that for 0 < |λ| ≤ λ₀ there is a solution F of ΔF+λq₀F = 0 in 𝔻 with the following property: for every positive solution φ of Δφ+λq₀φ = 0 in 𝔻 (φ may depend on F, no bounds are assumed) and every homeomorphism h of ½𝔻 onto a plane domain for which (F/φ)∘h^{−1} is harmonic, h is not (1+c|λ|log(1/|λ|))-bi-Lipschitz.

**Theorem 2' (the same, one-sided, for the maps of the source).** In the situation of Theorem 2 the solution F has also the following property, with κ = c|λ|log(1/|λ|): for every positive solution φ in 𝔻 and every (1+κ)-quasiconformal homeomorphism h of 𝔻 onto 𝔻 with h(0) = 0 and F = φ·(U∘h), U harmonic in 𝔻, ess sup_{½𝔻}|Dh| > 1+κ and ess sup_{h(½𝔻)}|D(h^{−1})| > 1+κ. (The maps of the source are (1+C‖q‖)-quasiconformal, so they are included for small |λ|.)

**Theorem 3 (one F against almost every φ, category).** Suppose that there is a positive solution. Let Sol be the Fréchet space of all solutions in 𝔻 (locally uniform convergence) and let 𝒫 be the compact convex set {φ ∈ Sol: φ > 0, φ(0) = 1}, or {φ ∈ Sol: C^{−1} ≤ φ ≤ C} for a constant C for which this set has more than one element. (a) For all F in a dense G_δ subset of Sol there is a dense G_δ subset 𝒫(F) of 𝒫 such that for φ ∈ 𝒫(F) every quasiconformal homeomorphism h of 𝔻 onto a plane domain with F = φ·(U∘h), U harmonic, has ess sup_𝔻|Dh| = ∞ and ess sup_{h(𝔻)}|D(h^{−1})| = ∞. (b) If φ ∈ 𝒫 is fixed and not constant in any annulus {1−ϵ < |z| < 1}, then the same conclusion holds for this φ and all F in a dense G_δ subset of Sol.

**Theorem 4 (one F against all φ, scale-invariant smallness).** Let 0 < ε < ¼. (a) There are a real radial q ∈ C^∞(𝔻) with sup_𝔻(1−|z|²)²|q(z)| ≤ ε and (1−|z|²)²q(z) → 0 as |z| → 1, a radial solution φ₀ of Δφ₀+qφ₀ = 0 in 𝔻 with |φ₀−1| ≤ ε, and **one** solution F of ΔF+qF = 0 in 𝔻 such that for **every** solution φ with 0 < inf_𝔻φ ≤ sup_𝔻φ < ∞ and every quasiconformal homeomorphism h of 𝔻 onto 𝔻 with F = φ·(U∘h), U harmonic in 𝔻, ess sup_𝔻|Dh| = ∞ and ess sup_𝔻|D(h^{−1})| = ∞; and there is no bi-Lipschitz homeomorphism h of 𝔻 onto any plane domain with F = φ·(U∘h). (b) For given K, L, C < ∞ there are a real radial q ∈ C_c^∞(𝔻) and φ₀ with the same bounds, and one solution F, such that for every solution φ with C^{−1} ≤ φ ≤ C and every K-quasiconformal homeomorphism h of 𝔻 onto 𝔻 with h(0) = 0 and F = φ·(U∘h): ess sup_𝔻|Dh| > L and ess sup_𝔻|D(h^{−1})| > L. (Here ‖q‖_∞ depends on K, L, C, ε.)

**Theorem 5 (large potentials).** For every L < ∞ there is N₀ such that for N ≥ N₀, q ≡ −N² and F(x+iy) = sinh(Nx) no positive solution φ of Δφ+qφ = 0 in 𝔻 admits an L-bi-Lipschitz homeomorphism h of ½𝔻 for which (F/φ)∘h^{−1} is harmonic. So a function C(‖q‖) as in the question must tend to ∞ as ‖q‖ → ∞, also for φ chosen after F.

**Theorem 6 (the map of the source, φ chosen after F).** Let q ≢ 0 in ½𝔻, 1 < C, L < ∞. There is one solution F such that for every solution φ with C^{−1} ≤ φ ≤ C in 𝔻 the map h_φ: 𝔻 → 𝔻 of the source (h_φ(0) = 0, Beltrami coefficient ((1−φ²)/(1+φ²))·conj(u_z)/u_z, u = F/φ) satisfies ess sup_{½𝔻}|Dh_φ| > L and ess sup_{h_φ(½𝔻)}|D(h_φ^{−1})| > L.

**What is not claimed.** (i) Nothing is said about one F against *all* φ with an arbitrary constant L for potentials with small ‖q‖_∞ in 𝔻; Theorem 3 does not exclude that every F has a good φ, and Theorem 4 needs potentials that are unbounded at the circle, or (b) bounded with a norm that depends on L. Part VI explains why I expect that a good φ exists for small ‖q‖_∞. (ii) In Theorems 1, 3 and 4 the map h is quasiconformal (as in the source; bi-Lipschitz maps are quasiconformal). (iii) No statement about functions φ that are not solutions.

---

# Part I. One-sided bounds, φ given before F

Conventions. ∂_z = ½(∂_x − i∂_y); for real u the gradient is the complex number ∇u = 2u_z̄, and 2u_z = u_x − iu_y is the *complex gradient*; ∇u·∇v = Re(∇u · conj ∇v) = 2Re(∇u · v_z)·… is used only through ∇l·∇u = l_z̄w + l_zw̄ for w = 2u_z. ℍ = {y > 0}, z = x+iy.
A homeomorphism h of a domain onto a plane domain is K-quasiconformal (K-qc) if h ∈ W^{1,2}_loc and |Dh|² ≤ K|J_h| a.e.; both orientations are allowed.

## I.0 Statement

𝓗_K = set of K-qc homeomorphisms h of 𝔻 onto plane domains with h(0) = 0, |h(½)| = 1.

**Theorem 1.** Let q ∈ C^∞(𝔻̄) be real, let φ > 0 be a solution of Δφ + qφ = 0 in 𝔻 that is not constant in ½𝔻, and let 1 ≤ K < ∞, L < ∞. There is a real solution F of ΔF + qF = 0 in 𝔻 such that for every h ∈ 𝓗_K for which (F/φ)∘h^{-1} is harmonic in h(𝔻)
 (a) ess sup_{½𝔻} |Dh| > L, and (b) ess sup_{h(½𝔻)} |Dh^{-1}| > L.

**Corollary 1.** With the same F for a suitable L' = L'(K,L) in place of L: (a) and (b) hold for every K-qc homeomorphism h of 𝔻 onto 𝔻 with h(0) = 0 and F = φ·(U∘h), U harmonic in 𝔻. Moreover ess sup_{½𝔻}|J_h| > L²/K and ess inf_{½𝔻}|J_h| < K/L². So for no constant C all F admit such a factorization with Area h(E) ≤ C Area E for all measurable E ⊂ ½𝔻.

*Proof of the corollary.* By Mori's theorem for h^{-1}, c_K ≤ |h(½)| ≤ 1 for these h, c_K > 0. Put s = |h(½)|. Then h/s ∈ 𝓗_K, D(h/s) = s^{-1}Dh, and the inverse of h/s is w ↦ h^{-1}(sw) with derivative sDh^{-1}. Theorem 1 with L' = L/c_K gives |Dh| > sL' ≥ L and |Dh^{-1}| > L'/s ≥ L somewhere (in the sense of ess sup). Finally |Dh|² ≤ K|J_h| and |Dh^{-1}|²∘h ≤ K/|J_h| a.e. ∎

*Remarks.* (1) Quasiconformality with some fixed K is part of the question in the source (h is a quasiconformal homeomorphism of 𝔻). K may be as large as one likes; it only has to be independent of F. (2) Without a normalization one-sided bounds are empty (replace h by εh). (3) (A1) of the sheet says that no h satisfies |Dh| ≤ L and |Dh^{-1}| ≤ L at the same time; there no quasiconformality has to be assumed, because it follows from the two bounds.

*Compactness of 𝓗_K* [standard: Lehto–Virtanen, Quasiconformal mappings in the plane, Ch. II, §5]: every sequence in 𝓗_K has a subsequence that converges locally uniformly in 𝔻 to an element of 𝓗_K, and then h_n^{-1} → h^{-1} uniformly on compact subsets of h(𝔻). The same holds for K-qc embeddings of a disc {|ζ| < R} normalized by h(0) = 0, |h(1)| = 1 (R > 1), and for such embeddings of discs with radii R_n → ∞ (the limit is then a homeomorphism of ℂ).

## I.1 Structures (imported, with a mirror image)

**Lemma 1.** Let θ₀ ∈ (−π/2,π/2), η ∈ (0,1), 𝒞 ≥ 0, ς ∈ {1,−1}, σ ∈ {1,−1}. There are η₂ > 0 and C₁, which depend only on θ₀, η, 𝒞, ς, and for every M ≥ 1 there are functions g, b, holomorphic in a half plane {y > −κ'}, κ' > 0, 2π-periodic, with limit 0 as y → ∞, such that with T = θ₀ + Im g
 (S1) sup_ℍ y|b'| ≤ 1/16;
 (S2) |T| ≤ π/2 − η₂ and −σRe g ≤ C₁ on ℍ̄;
 (S3) ςT + 𝒞cos T ≤ ςθ₀ + 3η − σM^{-1}Re b on ℝ.

*Proof.* For σ = −1 this is Lemma 2 of `../bilipschitz-factorization-2/blind_reconstruction_A.md` ((S1), (S2), (S4) there; audited; b is there essentially −iςMg). For σ = +1 let (g₋,b₋) be the functions for σ = −1 and the parameters −θ₀, −ς, and put g = −g₋, b = −b₋. Then T = θ₀ + Im g = −(−θ₀ + Im g₋) = −T₋, so |T| ≤ π/2 − η₂, −Re g = Re g₋ ≤ C₁, and ςT + 𝒞cos T = (−ς)T₋ + 𝒞cos T₋ ≤ (−ς)(−θ₀) + 3η + M^{-1}Re b₋ = ςθ₀ + 3η − M^{-1}Re b. ∎

*Meaning.* σ = −1 is used for (b) (h^{-1} Lipschitz: |∇U| ≤ C|∇u|), σ = +1 for (a) (h Lipschitz: |∇u| ≤ C|∇U|).

**Lemma 2** (Lemma 3 of the same file). For b as in Lemma 1 the function Γ(z) = z + ∫_{i∞}^z (e^b − 1) is injective on {y ≥ −κ'}, Γ(z+2π) = Γ(z)+2π, and |Γ(z) − z| is bounded and tends to 0 as y → ∞. We write Γ_δ(z) = δΓ(z/δ); so Γ_δ → id uniformly, Γ_δ'(z) = e^{b(z/δ)}.

## I.2 The angle at the boundary for quasiconformal maps

A *configuration with constant K* consists of: a bounded Jordan domain Q ⊂ ℍ with J = (−1,1) ⊂ ∂Q that coincides with ℍ near J; a homeomorphism Z of Q̄ onto the closure of a Jordan domain, conformal in Q, C¹ on Q∪J, Z' ≠ 0 on J; an orientation preserving K-qc homeomorphism h of an open set O ⊃ Z(Q̄) onto an open set; a function U, harmonic in Ω₁ = h(Z(Q)), such that 𝐮 = U∘h∘Z is C¹ on Q∪J and F := 𝐮_x − i𝐮_y satisfies Re F > 0 on J; a conformal map Y: ℍ → Ω₁, extended to the closures, with χ(J) ⊂ (0,∞) for χ = Y^{-1}∘h∘Z. Let 𝐔 = U∘Y, F₁ = 𝐔_s − i𝐔_t (w = s+it), and suppose Re(wF₁(w)) > 0 in ℍ. So arg(wF₁) ∈ (−π/2,π/2), and as z → x₀ ∈ J (then arg χ(z) → 0) arg F₁(χ(z)) has a branch with limit points in [−π/2,π/2]; arg F(x₀) ∈ (−π/2,π/2).

**Lemma 3.** For K ≥ 1 and η > 0 there is 𝒞 = 𝒞(K,η) such that for every configuration with constant K and every x₀ ∈ J
 limsup_{Q∋z→x₀} |arg F₁(χ(z)) − arg F(x₀)| ≤ η + 𝒞cos arg F(x₀).

*Proof.* The left side is ≤ π. So it is enough to show that it is ≤ η if cos arg F(x₀) is small enough, depending on K and η. Otherwise there are configurations, numbered by k, points x_k ∈ J with cos arg F_k(x_k) → 0, and points z ∈ Q_k arbitrarily close to x_k with |arg F_{1,k}(χ_k(z)) − arg F_k(x_k)| > η. We may assume arg F_k(x_k) → −π/2 (the case π/2 is the same with other signs) and, after a rotation of the plane of Z_k, μ_k := Z_k'(x_k) > 0. For fixed k, Z_k is injective on Q̄_k and all functions are C¹ up to J. So we can choose z_k = x'_k + iy_k of this kind so close to x_k that, with B_k = {|ζ| ≤ k, Im ζ ≥ 0},
 (i) x'_k + y_kB_k ⊂ Q_k∪J, and on B_k the functions Ẑ_k(ζ) = (Z_k(x'_k+y_kζ) − Z_k(x'_k))/(μ_ky_k) and 𝐮̂_k(ζ) = (𝐮_k(x'_k+y_kζ) − 𝐮_k(x'_k))/(|F_k(x_k)|y_k) are 1/k-close in C¹ to ζ and to Re(e^{i arg F_k(x_k)}ζ);
 (ii) the points of Z_k(Q̄_k) outside Z_k(x'_k + y_kB_k) have distance ≥ kμ_ky_k/2 from Z_k(x'_k), and the disc with centre Z_k(x'_k) and radius kμ_ky_k lies in O_k;
 (iii) t_k/s_k ≤ 1/k, where s_k + it_k = χ_k(z_k).

*Limit of h.* Let ĥ_k(w) = (h_k(Z_k(x'_k)+μ_ky_kw) − h_k(Z_k(x'_k)))/ρ_k, |w| < k, with ρ_k > 0 such that |ĥ_k(1)| = 1. For a subsequence ĥ_k → ĥ locally uniformly, ĥ a K-qc homeomorphism of ℂ, ĥ(0) = 0. Let Ω̂ = ĥ(ℍ), a domain bounded by the curve ĥ(ℝ), which together with ∞ is a Jordan curve on the sphere, and let Ω̂_k = ρ_k^{-1}(Ω_{1,k} − h_k(Z_k(x'_k))). By (ii), Ω̂_k∩ĥ_k({|w| < k/2}) = ĥ_k(Ẑ_k(B_k∩ℍ)∩{|w| < k/2}), and ĥ_k({|w| < k/2}) contains discs about 0 with radii → ∞. Since Ẑ_k → id, every compact subset of Ω̂ lies in Ω̂_k for large k, and every point of ĥ(ℝ) is a limit of points of ∂Ω̂_k. So Ω̂ is the kernel of (Ω̂_k), and of each of its subsequences, with respect to ĥ(i).

*Limit of Y.* The maps Ŷ_k(ŵ) = ρ_k^{-1}(Y_k(s_k+t_kŵ) − h_k(Z_k(x'_k))) are conformal maps of ℍ onto Ω̂_k with Ŷ_k(i) = ĥ_k(Ẑ_k(i)) → ĥ(i). By Koebe's theorem |Ŷ_k'(i)| is comparable with dist(ĥ(i), ĥ(ℝ)) for large k. By Carathéodory's kernel theorem Ŷ_k → Ŷ locally uniformly for a subsequence, Ŷ a conformal map of ℍ onto Ω̂; it extends to a homeomorphism of the closures on the sphere.

*Limit of 𝐔.* The functions 𝐔̂_k(ŵ) = (𝐔_k(s_k+t_kŵ) − 𝐮_k(x'_k))/(|F_k(x_k)|y_k) = 𝐮̂_k∘(ĥ_k∘Ẑ_k)^{-1}∘Ŷ_k(ŵ) converge locally uniformly in ℍ to 𝐔̂ = Û∘Ŷ, where Û∘ĥ(ζ) = Re(−iζ) = Im ζ on ℍ. So 𝐔̂ is a positive harmonic function in ℍ which has the boundary value 0 at all points of ℝ∪{∞} with the exception of the point ω* that corresponds to ∞ ∈ ∂Ω̂. By Herglotz' theorem 𝐔̂ = ct if ω* = ∞ and 𝐔̂ = ct/((s−ω*)²+t²) if ω* ∈ ℝ, c > 0. The condition Re(wF_{1,k}) > 0 at w = s_k+t_kŵ says Re((s_k/t_k + ŵ)F̂_{1,k}(ŵ)) > 0, where F̂_{1,k} is the complex gradient of 𝐔̂_k, a positive multiple of F_{1,k}. Since s_k/t_k → ∞, ∂_s𝐔̂ ≥ 0 in ℍ, and the second case is impossible. So F̂_{1,k}(i) → −ic, that is arg F_{1,k}(χ_k(z_k)) → −π/2. This contradicts the choice of z_k. ∎

## I.3 The one-sided comparison

Fix K ≥ 1 and ε' ∈ (0,1). θ₀ ∈ {π/4,−π/4}, ς, σ ∈ {1,−1}. D₀ = {|z| < 8, y ≥ 0}, D_* = {|ζ| < 16}.
𝓔 = compact set of K-qc embeddings h of D_* into ℂ, h(0) = 0, |h(1)| = 1, orientation preserving.

*Choice of constants, I.* η = ε'/100, 𝒞 = 𝒞(K,η) from Lemma 3; η₂, C₁ from Lemma 1 for (θ₀,η,𝒞,ς), the worst of the eight cases; ω₀ = min(η₂/8, η/(2+2𝒞), 1/100). These numbers depend on K and ε' only.

**Limit configurations.** For η₃ ∈ (0,1) let 𝒦(η₃) be the set of all (h, r, r_*, m') with h ∈ 𝓔; r continuous on D₀, |r − r_*| ≤ η₃, |arg r| ≤ ω₀, r_* ∈ ℂ, ½ ≤ |r_*| ≤ 2, such that re^{iθ₀} is the complex gradient of a real function 𝐮 on D₀, 𝐮(0) = 0, and U = 𝐮∘h^{-1} is harmonic in h(D₀∩ℍ); m' ∈ [−4K,4K]; and for the conjugate V of U with V(h(0)) = 0
 |V(h(x)) − (Im F₀ + m')x| ≤ η₃ for real |x| ≤ 7, F₀ := r_*e^{iθ₀}.
(V∘h extends continuously to D₀∩ℝ: (U+iV)∘h is K-quasiregular, so |∇(V∘h)| ≤ K|∇𝐮| ≤ 3K a.e.) Put Q = {0 < y < 1, 𝐮(−1) < 𝐮(z) < 𝐮(1)}. Since |arg(re^{iθ₀})| ≤ π/4 + ω₀, 𝐮_x > 0, the level curves of 𝐮 through ±1 are graphs over the y-axis with slope |dx/dy| ≤ 1.1, and Q is a Jordan domain with {|z| < ½, y > 0} ⊂ Q ⊂ {|x| < 3}. Let P_± be the points of these graphs with y = ½, Y: ℍ → h(Q) the conformal map whose extension maps 0, 1, ∞ to h(P₋), h(0), h(P₊), χ = Y^{-1}∘h, 𝐔 = U∘Y, F₁ = 𝐔_s − i𝐔_t.
As in (β) below, Re(wF₁) > 0 in ℍ; let Ψ = arg(wF₁) ∈ (−π/2,π/2) and H = −log|∇U∘Y|, both harmonic in ℍ.

**Lemma 4.** There are y_* ∈ (0,½), η₃ ∈ (0,1) and C₂ < ∞, depending on K and ε' only, such that for all elements of 𝒦(η₃), with w_* = χ(iy_*):
 (i) the harmonic measure of ℝ∖χ(J) in ℍ at w_* is ≤ ε'/100, J = (−1,1);
 (ii) |Ψ(w_*) − arg(F₀+im')| ≤ ε'/20; (iii) |H(w_*)| ≤ C₂.
Here arg(F₀+im') ∈ (−π/2,π/2), because Re F₀ > 0.

*Proof.* (i) The harmonic measure of ∂Q∖J in Q at iy_* is at most that of the half circle in {|z| < ½, y > 0}, hence ≤ Cy_*. Map Q and ℍ conformally onto 𝔻 such that iy_* and w_* go to 0. Then χ becomes a K-qc homeomorphism of 𝔻 that fixes 0, and by Mori's theorem arcs of length t go to arcs of length ≤ C t^{1/K}. So (i) holds for all y_* ≤ y_*(K,ε'); fix this y_*.
(ii), (iii) *for η₃ = 0.* Then 𝐮(z) = Re(F₀z), and 𝐖 = 𝐔 + i𝐕 (𝐕 = V∘Y) satisfies 𝐖(χ(x)) = F_*x on J, F_* = F₀+im'. χ is increasing on J. So 𝐖/F_* is real and increasing on the interval χ(J), 𝐖 is analytic across χ(J) by reflection, and F₁/F_* = 𝐖'/F_* ≥ 0 there, with isolated zeros. Hence the bounded harmonic function Ψ has the boundary value arg F_* on χ(J) except at isolated points, and by (i) |Ψ(w_*) − arg F_*| ≤ πε'/100. H(w_*) is finite, because F₁ ≠ 0 in ℍ.
*For small η₃:* if (ii) or (iii) fails for every η₃ > 0 and C₂ < ∞, take a sequence of elements of 𝒦(η₃^{(n)}), η₃^{(n)} → 0, with |Ψ_n(w_{*,n}) − arg F_{*,n}| > ε'/20 or |H_n(w_{*,n})| → ∞. For a subsequence h_n → h ∈ 𝓔, r_n → r_*, m'_n → m', 𝐮_n → Re(F₀z) in C¹(D₀), U_n → U locally uniformly in h(D₀∩ℍ), V_n∘h_n → V∘h uniformly for |z| ≤ 7. The curves h_n(∂Q_n) converge to h(∂Q) (as parametrized curves), so Y_n → Y and χ_n → χ uniformly on the closures by Radó's theorem. So 𝐔_n → 𝐔 and F_{1,n} → F₁ locally uniformly in ℍ, w_{*,n} → w_*, and the limit is an element of 𝒦(0). There (ii) holds with πε'/100 < ε'/20 and H(w_*) is finite: a contradiction. ∎

**Proposition 1.** Let η₃, ω₀, C₁, C₂ be as above. For θ₀ ∈ {±π/4}, ς, σ ∈ {±1} and Λ₀ ≥ 1 let (g,b) be the functions of Lemma 1 for (θ₀,η,𝒞,ς,σ) and
 M = 2(log Λ₀ + log 3 + C₁ + C₂ + 1)/ε'.
Suppose that for i → ∞
 (D1) δ_i → 0, x_i ∈ ℝ; Z^i is a homeomorphism of D₀ onto its image, conformal in the interior, C¹ on D₀, Z^i(0) = 0, Z^i → id uniformly on D₀, and (Z^i)'(z) = e^{b((z+x_i)/δ_i)}(1+o(1)) uniformly on D₀;
 (D2) h^i: D_* → ℂ is an orientation preserving K-qc embedding, h^i(0) = 0, with ess sup|D(h^i)^{-1}| ≤ Λ₀ if σ = −1 and ess sup|Dh^i| ≤ Λ₀ if σ = +1; U^i is harmonic in the interior of h^i(Z^i(D₀)), and 𝐮^i = U^i∘h^i∘Z^i ∈ C¹(D₀), 𝐮^i(0) = 0, has the complex gradient F^i(z) = r_i(z)e^{iθ₀+g((z+x_i)/δ_i)}, where r_i is continuous and r_i → r uniformly on D₀;
 (D3) h^i → h locally uniformly in D_*, and with 𝐮 = Re∫₀^z re^{iθ₀}dz, some r_*, and some m' the quadruple (h,r,r_*,m') belongs to 𝒦(η₃).
Then ς arg(F₀+im') ≤ ςθ₀ + ε', F₀ = r_*e^{iθ₀}.

*Remark.* g(·/δ_i) is bounded and tends to 0 uniformly for y ≥ y₀ > 0. So 𝐮^i → 𝐮 uniformly on D₀, and U^i → U = 𝐮∘h^{-1} locally uniformly in h(D₀∩ℍ); in particular re^{iθ₀} is a complex gradient and U is harmonic.

*Proof.* Let T = θ₀ + Im g as in Lemma 1 and T^i(z) = T((z+x_i)/δ_i).
(α) *Domains.* For large i, |arg r_i| ≤ 2ω₀ ≤ η₂/4, so |arg F^i| ≤ π/2 − η₂/2 and 𝐮^i_x > 0 on D₀. Let Q^i = {0 < y < 1, 𝐮^i(−1) < 𝐮^i(z) < 𝐮^i(1)}. As 𝐮^i → 𝐮 uniformly and 𝐮_x ≥ c > 0, Q^i is for large i a Jordan domain bounded by J̄ = [−1,1], by a segment on y = 1 and by two graphs over 0 ≤ y ≤ 1 on which 𝐮^i is constant, and ∂Q^i → ∂Q uniformly as parametrized curves. On ∂Q^i the function 𝐮^i has its minimum exactly on the left graph and its maximum exactly on the right graph, and it increases from left to right on both horizontal sides. Let P^i_± be the points of the graphs with y = ½, Y_i: ℍ → h^iZ^i(Q^i) conformal with 0, 1, ∞ ↦ h^iZ^i(P^i₋), h^iZ^i(0) = 0, h^iZ^i(P^i₊), χ_i = Y_i^{-1}∘h^i∘Z^i, 𝐔^i = U^i∘Y_i, F₁^i = 𝐔^i_s − i𝐔^i_t. The orientations agree, so χ_i(J) ⊂ (0,∞). By Radó's theorem Y_i → Y and χ_i → χ uniformly on the closures (spherical metric), and 𝐔^i → 𝐔, F₁^i → F₁ locally uniformly in ℍ.
(β) *Positivity.* On (0,∞) 𝐔^i is nondecreasing, on (−∞,0) nonincreasing. So for τ > 0 the bounded harmonic function 𝐔^i(e^τw) − 𝐔^i(w) is ≥ 0 on ℝ, hence in ℍ. The derivative at τ = 0 is Re(wF₁^i(w)) ≥ 0. It is a harmonic function and not identically 0, because 𝐔^i is not constant on (0,∞). So Re(wF₁^i) > 0, F₁^i ≠ 0. Hence Ψ_i = arg(wF₁^i) ∈ (−π/2,π/2) and H_i = −log|∇U^i∘Y_i| = −log|F₁^i/Y_i'| are harmonic in ℍ, and (Q^i, Z^i, h^i, U^i, Y_i) is a configuration with constant K. (The same argument, with 𝐮 in place of 𝐮^i, proves Re(wF₁) > 0 for the limit configurations above.)
(γ) *Use of the one-sided bound.* Let u^i = U^i∘h^i on Z^i(D₀∩ℍ), a C¹ function. If σ = −1, then (h^i)^{-1} is locally Λ₀-Lipschitz, and |∇U^i(h^i(ζ))| ≤ Λ₀|∇u^i(ζ)|. If σ = +1, then h^i is locally Λ₀-Lipschitz, and |∇u^i(ζ)| ≤ Λ₀|∇U^i(h^i(ζ))|. (Compare increments near one point.) In both cases σH_i(χ_i(z)) ≤ log Λ₀ − σlog|∇u^i(Z^i(z))|, z ∈ Q^i. Now |∇u^i(Z^i(z))| = |F^i(z)|/|(Z^i)'(z)| = |r_i(z)|e^{Re(g−b)((z+x_i)/δ_i)}(1+o(1)) and |log|r_i|| ≤ log 3 for large i. So
 σH_i(χ_i(z)) ≤ log Λ₀ + log 3 − σRe(g−b)((z+x_i)/δ_i) + o(1), uniformly for z ∈ Q^i, **(1)**
and by (S2) −σRe g ≤ C₁:
 σH_i(χ_i(z)) ≤ log Λ₀ + log 3 + C₁ + σRe b((z+x_i)/δ_i) + o(1). **(2)**
Consider the harmonic functions Φ_i = ςΨ_i + M^{-1}σH_i in ℍ. By (1) they are bounded from above by a number C_b that depends on g, b, Λ₀ but not on i.
(δ) *Boundary values.* Let x ∈ J, s = χ_i(x), and let w → s in ℍ, z = χ_i^{-1}(w) → x. By Lemma 3, and since |arg F^i(x) − T^i(x)| ≤ 2ω₀,
 limsup ςΨ_i(w) ≤ ς arg F^i(x) + η + 𝒞cos arg F^i(x) ≤ ςT^i(x) + 𝒞cos T^i(x) + η + 2ω₀(1+𝒞) ≤ ςT^i(x) + 𝒞cos T^i(x) + 2η.
b is continuous up to ℝ. So by (S3) and (2), the terms with Re b cancel:
 limsup_{w→s}Φ_i(w) ≤ ςθ₀ + 5η + M^{-1}(log Λ₀ + log 3 + C₁) + o(1) for all s ∈ χ_i(J). **(3)**
Next choose N₀ such that |g|+|b| ≤ 1 for y ≥ N₀. At the points of ℝ∖χ_i(J̄) that correspond to points of ∂Q^i with y ≥ N₀δ_i, (1) gives limsup Φ_i ≤ π/2 + M^{-1}(log Λ₀ + log 3 + 1) + o(1) ≤ 2.1 + o(1) by the choice of M. The remaining set E_i ⊂ ℝ corresponds to the parts y < N₀δ_i of the two graphs. It shrinks to the two points χ(±1), and there Φ_i ≤ C_b.
(ε) *Conclusion.* Let w^i_* = χ_i(iy_*) → w_* = χ(iy_*). The right side of (3) is ≥ −1. By the maximum principle for harmonic functions bounded from above
 Φ_i(w^i_*) ≤ ςθ₀ + 5η + M^{-1}(log Λ₀ + log 3 + C₁) + 4ω_i(ℝ∖χ_i(J)) + C_bω_i(E_i) + o(1),
where ω_i is the harmonic measure at w^i_*. Let i → ∞. ω_i(E_i) → 0, and by Lemma 4(i) the limit of ω_i(ℝ∖χ_i(J)) is ≤ ε'/100. As Φ_i → ςΨ + M^{-1}σH locally uniformly, Lemma 4(ii),(iii) gives
 ς arg(F₀+im') ≤ ςΨ(w_*) + ε'/20 ≤ ςθ₀ + 5η + 4ε'/100 + ε'/20 + M^{-1}(log Λ₀ + log 3 + C₁ + C₂) ≤ ςθ₀ + ε'/20 + 4ε'/100 + ε'/20 + ε'/2 < ςθ₀ + ε'. ∎

*Where the two bounds of (A1) went.* Only one of the inequalities |∇U| ≤ C|∇u|, |∇u| ≤ C|∇U| is used on ∂Q^i, where the structure oscillates. The other one is used at the single point iy_* on the macroscopic scale; there it holds with a constant C₂ = C₂(K,ε') for all K-qc maps that are normalized on this scale.

## I.4 Proof of Theorem 1: the macroscopic data

Let q, φ, K, L be as in Theorem 1, l = log φ. For u = F/φ: ΔF+qF = 0 ⇔ div(φ²∇u) = 0 ⇔ Δu = −2∇l·∇u ⇔ w = 2u_z satisfies
 w_z̄ = −(l_z̄w + l_zw̄). **(4)**
Conversely, a solution w of (4) in a simply connected domain is 2u_z for such a real u, because w_z̄ is real.
**Assume that the theorem is false for (K,L).** Then for every solution F in 𝔻 there is h ∈ 𝓗_K with (F/φ)∘h^{-1} harmonic in h(𝔻) and either (type σ = +1) |Dh| ≤ L a.e. in ½𝔻 or (type σ = −1) |Dh^{-1}| ≤ L a.e. in h(½𝔻).

**Step 1 (two polygons).** {z ∈ ½𝔻: ∇φ ≠ 0} is open and not empty; choose two points p^{(+1)} ≠ p^{(−1)} in it. The place at p^{(σ)} will be used against maps of type σ. We describe the construction for one place and drop σ.
Let n₀ = ∇l(p) ≠ 0 and let u₀ be a solution of div(φ²∇u₀) = 0 near p with ∇u₀(p) = n₀/|n₀|, w₀ = 2∂_zu₀. In a small disc about p: ½ ≤ |w₀| ≤ 2 and ∇l·∇u₀ ≥ c₂ := |n₀|/2. The unit fields τ^{(k)} = e^{i(π/4+kπ/2)}w̄₀/|w₀|, k = 0,…,3, are smooth, τ^{(k)} = i^kτ^{(0)}, and w₀τ^{(k)} = |w₀|e^{i(π/4+kπ/2)}. For small ℓ > 0 let S be a positively oriented curvilinear square with vertex p whose sides are integral curves of τ^{(0)},…,τ^{(3)} of length ℓ+O(ℓ²). Fix ℓ so small that S lies in this disc, c₂ℓ ≤ 1, |S| ≥ ℓ²/2, the perimeter is ≤ 5ℓ, and the contraction property in Step 3 holds. The two squares have disjoint closures. Write e^{i(π/4+kπ/2)} = ς_ke^{iθ_k}, ς_k = ±1, θ_k = ±π/4, and put
 ε = c₂ℓ/40, ε' = c₃ε,
where c₃ ∈ (0,1) is an absolute constant such that for ½ ≤ |F| ≤ 2, |arg F| ≤ π/3 and real m' > ε: arg(F+im') ≥ arg F + 2c₃ε and arg(F−im') ≤ arg F − 2c₃ε. Now ω₀, C₁, C₂, η₃, y_* are defined by (K,ε') as in I.3.
Replace every side of S by a chain of chords of length ≤ ℓ₁. This gives a polygon G. A chord on side k has a direction τ with |τ−τ^{(k)}| ≤ Cℓ₁ on it. Fix ℓ₁ so small that |G| ≥ 3ℓ²/8, the perimeter is ≤ 6ℓ, and on the chords of type k
 w₀τ = ς_kre^{iθ_k} with |arg r| ≤ min(ω₀/2, c₃ε/2). **(5)**
Flux: ∮_{∂G}Im(w₀dz) = ∫_GΔu₀ = −2∫_G∇l·∇u₀ ≤ −2c₂|G|. (Im(w₀dz) = u_xdy − u_ydx is the outward flux element.)
Let ρ > 0 be small: small compared with the sides of G, such that (number of sides)·100ρ·(2K+2) ≤ c₂ℓ²/8 and such that the polygon G^ρ with cut corners of Step 2 has area ≥ ℓ²/4.

**Step 2 (mismatch on a definite scale).** Let p_j, τ_j, ℓ_j, k(j) be the initial vertex, direction, length and type of side j of G. G^ρ is the Jordan domain bounded by the segments p_j+τ_j[2ρ,ℓ_j−2ρ] and, near each vertex v, by an arc of length ≤ 50ρ in {|z−v| < 10ρ} that consists of the segments p_j+τ_j(ℓ_j−2ρ+iy), p_{j+1}+τ_{j+1}(2ρ+iy), 0 ≤ y ≤ ρ/2, and of a smooth curve in G at distance ≥ ρ/4 from ∂G.
Let 𝒳 be the set of the orientation preserving h₀ ∈ 𝓗_K for which U₀ = u₀∘h₀^{-1} is harmonic in h₀(G^ρ). It is a closed subset of the compact space 𝓗_K. Let V₀ be a conjugate of U₀. (U₀+iV₀)∘h₀ is K-quasiregular in G^ρ, so |∇(V₀∘h₀)| ≤ K|∇u₀| ≤ 2K a.e.; hence V₀∘h₀ extends continuously to the closure of G^ρ and is Lipschitz with constant 2K along ∂G^ρ. **No Lipschitz property of h₀ is used here.** Put
 𝔪_j(x) = V₀(h₀(p_j+τ_jx)) − ∫_{2ρ}^x Im(w₀(p_j+τ_jt)τ_j)dt, 2ρ ≤ x ≤ ℓ_j−2ρ, |𝔪_j'| ≤ 2K+2.

**Lemma 5.** (a) For every h₀ ∈ 𝒳 there is j such that 𝔪_j' > ε on a set of positive measure in (4ρ,ℓ_j−4ρ). (b) For η₄, r₁ ∈ (0,1) there is r₀ ∈ (0,r₁] such that for every h₀ ∈ 𝒳 there are j, r ∈ [r₀,r₁], x' with [x'−8r,x'+8r] ⊂ (4ρ,ℓ_j−4ρ), and m' ∈ (ε,2K+2] with |𝔪_j(x'+rx)−𝔪_j(x')−m'rx| ≤ η₄r for |x| ≤ 7.
*Proof.* (a) ∮_{∂G^ρ}d(V₀∘h₀) = 0 and ∮_{∂G^ρ}Im(w₀dz) = ∫_{G^ρ}Δu₀ ≤ −2c₂ℓ²/4. So the integral of d(V₀∘h₀)−Im(w₀dz) over ∂G^ρ is ≥ c₂ℓ²/2. The arcs near the vertices and the parts x < 4ρ, x > ℓ_j−4ρ of the sides contribute at most c₂ℓ²/8 by the choice of ρ. If 𝔪_j' ≤ ε a.e. on the rest for all j, the integral is ≤ 6ℓε + c₂ℓ²/8 < c₂ℓ²/2, a contradiction.
(b) For one h₀ take a point x' of differentiability with 𝔪_j'(x') = m' > ε; then (b) holds with η₄/2 in place of η₄ for some r = r(h₀) ≤ r₁. If h_n → h₀ in 𝒳, then V_n∘h_n → V₀∘h₀ uniformly on the closure of G^ρ (with suitable constants), because U_n → U₀ and V_n → V₀ locally uniformly in h₀(G^ρ) and the functions V_n∘h_n are uniformly Lipschitz. So the same (j,x',r,m') satisfy (b) for all elements of 𝒳 in a neighbourhood of h₀. Finitely many of these neighbourhoods cover 𝒳; let r₀ be the least of the r(h₀). ∎

*Choice of constants, II* (for each of the two places). Let η₄ = η₃/2. Let r₁ be so small that 100r₁ ≤ ρ, that p+16r₁𝔻 ⊂ ½𝔻 for p ∈ G, and that |w₀(z)−w₀(z')| ≤ min(η₃/16, ω₀/8) for z ∈ G, |z−z'| ≤ 8r₁. Let r₀ be given by Lemma 5, and let S be such that S^{-1} ≤ |h(z)−h(z')|/|z−z'| ≤ S for all h ∈ 𝓗_K and all z, z' ∈ ½𝔻 with r₀ ≤ |z−z'| ≤ r₁ (compactness of 𝓗_K). Let Λ₀ = LS and let (g_k,b_k), k = 0,…,3, be the functions of Proposition 1 for θ₀ = θ_k, ς = ς_k, the type σ of the place, and Λ₀. Let Γ_k be the function of Lemma 2 for b_k.

**Step 3 (oscillating data; as in Section 6, Step 2 of the audited file, repeated for completeness).** Let Z_j(z) = p_j+τ_jΓ_{k(j),δ}(z). Let G_δ be the Jordan domain whose boundary is obtained from ∂G^ρ if p_j+τ_jz is replaced by Z_j(z) for z ∈ [2ρ,ℓ_j−2ρ] and for z = 2ρ+iy, ℓ_j−2ρ+iy (0 ≤ y ≤ ρ/2), the remaining smooth curves being moved by o(1). For δ → 0, G_δ → G^ρ. Since the b_k, g_k are holomorphic for y > −κ', all functions below are defined in a simply connected neighbourhood G_δ⁺ of Ḡ_δ.
Let κ_j be cut-off functions of z = Z_j^{-1}(ζ), equal to 1 for 3ρ ≤ x ≤ ℓ_j−3ρ, y ≤ ρ/8, and to 0 unless 5ρ/2 ≤ x ≤ ℓ_j−5ρ/2, y ≤ ρ/4; their supports are disjoint. Let 𝓛_δ = Σ_jκ_j·(g_k−b_k)(Z_j^{-1}/δ), k = k(j). Since |(g_k−b_k)(z)| = O(e^{−y}) and |Z_j'| is bounded from above and below, ∂_z̄𝓛_δ → 0 in L⁴(G_δ⁺). Let 𝒯h(z) = π^{-1}∫h(ζ)(z−ζ)^{-1}dA(ζ); on bounded sets ‖𝒯h‖_∞ ≤ C‖h‖_{L⁴}. So σ_δ := 𝒯[1_{G_δ⁺}∂_z̄𝓛_δ] → 0 uniformly, and e_δ = exp(𝓛_δ−σ_δ) is holomorphic in G_δ⁺, bounded from above and below uniformly in δ, and e_δ → 1 in L⁴(G_δ⁺).
We look for a solution of (4) of the form w_δ = w₀e_δe^{ϱ}. By (4) for w₀ this means ϱ_z̄ = l_z(w̄₀/w₀)(1−(ē_δ/e_δ)e^{ϱ̄−ϱ}), and it is sufficient that
 ϱ = 𝒯[1_{G_δ⁺}l_z(w̄₀/w₀)(1−(ē_δ/e_δ)e^{ϱ̄−ϱ})].
As ϱ̄−ϱ is imaginary, |e^{ϱ̄₁−ϱ₁}−e^{ϱ̄₂−ϱ₂}| ≤ 2|ϱ₁−ϱ₂|; and ‖𝒯[1_{G_δ⁺}h]‖_∞ ≤ Cℓ‖h‖_∞. So for small ℓ (the condition on ℓ in Step 1) the right side is a contraction of L^∞ with constant ½. Its fixed point satisfies ‖ϱ_δ‖_∞ ≤ 2‖𝒯[1_{G_δ⁺}l_z(w̄₀/w₀)(1−ē_δ/e_δ)]‖_∞ ≤ C‖1−ē_δ/e_δ‖_{L⁴} → 0. So w_δ = w₀e_δ(1+o(1)) uniformly, w_δ = 2∂_zu_δ with a real solution u_δ of div(φ²∇u_δ) = 0 in G_δ⁺ (smooth by elliptic regularity), normalized by u_δ(p_*) = u₀(p_*) at a fixed point p_* ∈ G^ρ. Then u_δ → u₀ uniformly on Ḡ_δ, and since κ_j = 1 there,
 w_δ(Z_j(z))Z_j'(z) = w₀(Z_j(z))τ_je^{g_k(z/δ)}(1+o(1)) uniformly for 3ρ ≤ x ≤ ℓ_j−3ρ, 0 ≤ y ≤ ρ/8. **(6)**

**Step 4 (use of the assumption).** Do all this at both places, with G_δ^{(+1)}, u_δ^{(+1)} at p^{(+1)} and G_δ^{(−1)}, u_δ^{(−1)} at p^{(−1)}. Fix δ. The complement of Ḡ_δ^{(+1)}∪Ḡ_δ^{(−1)} in 𝔻 is connected, and φu_δ^{(±1)} solves ΔF+qF = 0 near Ḡ_δ^{(±1)}. By the approximation theorem of Lax and Malgrange there are real solutions F_m in 𝔻 with F_m → φu_δ^{(±1)} uniformly on Ḡ_δ^{(±1)}. (A direct proof is in Section 6, Step 3 of the audited file.) By the assumption there are h_m ∈ 𝓗_K with (F_m/φ)∘h_m^{-1} harmonic, of type +1 or −1. For a subsequence the type is constant, the orientation is constant (we may assume that it is preserved; otherwise replace h_m by h̄_m), and h_m → h_δ ∈ 𝓗_K. The limit has the same type: if |Dh_m| ≤ L a.e. in the convex set ½𝔻, then h_m is L-Lipschitz there, and so is h_δ; if |Dh_m^{-1}| ≤ L a.e. in h_m(½𝔻), then for every closed disc B ⊂ h_δ(½𝔻) and large m, B ⊂ h_m(½𝔻), h_m^{-1} is L-Lipschitz on B and h_m^{-1} → h_δ^{-1} on B. Moreover u_δ^{(±1)}∘h_δ^{-1} is harmonic in h_δ(G_δ^{(±1)}) as a locally uniform limit of harmonic functions.
Now let δ → 0 along a sequence δ_i for which the type is a constant σ and h_{δ_i} → h₀ ∈ 𝓗_K. **From now on only the place p^{(σ)} is used,** and we drop σ from G, u, w. Let U_i = u_{δ_i}∘h_{δ_i}^{-1}. Then U_i → U₀ = u₀∘h₀^{-1} locally uniformly in h₀(G^ρ). So h₀ ∈ 𝒳.

**Step 5 (contradiction).** Let j, r ∈ [r₀,r₁], x', m' be given by Lemma 5(b) for h₀; these numbers do not depend on i. Let k = k(j), p' = p_j+τ_jx', s = |h₀(p'+rτ_j)−h₀(p')|, so S^{-1} ≤ s/r ≤ S. For z ∈ D₀ and |ζ| < 16 put
 Z^i(z) = (Z_j(x'+rz)−Z_j(x'))/(rτ_j) (with δ = δ_i in Z_j), h^i(ζ) = (h_{δ_i}(Z_j(x')+rτ_jζ)−h_{δ_i}(Z_j(x')))/s_i, U^i(w) = (U_i(h_{δ_i}(Z_j(x'))+s_iw)−u_{δ_i}(Z_j(x')))/r,
where s_i = |h_{δ_i}(Z_j(x')+rτ_j)−h_{δ_i}(Z_j(x'))| → s.
*(D1):* Z^i(z) = Γ_{k,δ_i/r}(z+x'/r)−Γ_{k,δ_i/r}(x'/r), so (Z^i)'(z) = e^{b_k((z+x_i)/δ_i')} with δ_i' = δ_i/r → 0, x_i = x'/r, and Z^i → id.
*(D2):* h^i is a K-qc embedding of D_* with |h^i(1)| = 1. By the choice of S, S^{-1} ≤ s_i/r ≤ S. If σ = +1, |Dh^i| ≤ Lr/s_i ≤ LS = Λ₀; if σ = −1, |D(h^i)^{-1}| ≤ Ls_i/r ≤ Λ₀. U^i is harmonic in h^i(Z^i(D₀∩ℍ)), because Z_j(x'+r(D₀∩ℍ)) ⊂ G_{δ_i}. The complex gradient of 𝐮^i = U^i∘h^i∘Z^i is by (6)
 w_{δ_i}(Z_j(x'+rz))Z_j'(x'+rz) = w₀(p'+rτ_jz)τ_je^{g_k((z+x_i)/δ_i')}(1+o(1)) = ς_kr_i(z)e^{iθ_k+g_k((z+x_i)/δ_i')}, r_i → r_∞(z) := ς_ke^{−iθ_k}w₀(p'+rτ_jz)τ_j uniformly on D₀.
*(D3):* h^i → h^∞(ζ) = (h₀(p'+rτ_jζ)−h₀(p'))/s ∈ 𝓔. Let r_* = r_∞(0), F_* = r_*e^{iθ_k}. By (5) and the choice of r₁: |arg r_∞| ≤ ω₀, ½ ≤ |r_*| ≤ 2, |r_∞−r_*| ≤ η₃/16. The limit of the 𝐮^i is 𝐮(z) = (u₀(p'+rτ_jz)−u₀(p'))/r. The conjugate function of 𝐮∘(h^∞)^{-1} on the real axis is
 [V₀(h₀(p'+rτ_jx))−V₀(h₀(p'))]/r = ∫₀^x Im(w₀(p'+rτ_jt)τ_j)dt + [𝔪_j(x'+rx)−𝔪_j(x')]/r = ς_k(Im F_*)x + m'x + O(7η₃/16+η₄), |x| ≤ 7,
and 7η₃/16+η₄ < η₃. Also |m'| ≤ 2K+2 ≤ 4K.
*Case ς_k = 1.* Proposition 1 applies with θ₀ = θ_k, ς = 1 and gives arg(F_*+im') ≤ θ_k + ε' = θ_k + c₃ε. But |arg F_* − θ_k| ≤ c₃ε/2 by (5), and m' > ε, so arg(F_*+im') ≥ arg F_* + 2c₃ε ≥ θ_k + 3c₃ε/2.
*Case ς_k = −1.* Apply Proposition 1 with θ₀ = θ_k, ς = −1 to the functions −U^i. The complex gradients are r_ie^{iθ_k+g_k}, and the conjugate function is (Im F_*)x − m'x + O(…). So −arg(F_*−im') ≤ −θ_k + c₃ε. But arg(F_*−im') ≤ arg F_* − 2c₃ε ≤ θ_k − 3c₃ε/2.
Both cases are impossible. This proves Theorem 1. ∎

**Corollary 2 (finitely many F exclude every φ, one-sided).** If q ≢ 0 in ½𝔻, then for all K, L there are finitely many solutions F₁,…,F_m such that for every positive solution φ in 𝔻 there is j such that (a) and (b) of Theorem 1 hold for F_j and all h ∈ 𝓗_K with (F_j/φ)∘h^{-1} harmonic.
*Proof.* Let φ(0) = 1. The set of these φ is compact (Harnack), and none is constant in ½𝔻. For fixed F the set of the φ for which some h ∈ 𝓗_K of type +1 or −1 (constant L) makes (F/φ)∘h^{-1} harmonic is closed, by the limit argument of Step 4. So the F of Theorem 1 for φ₀ works for all φ in a neighbourhood of φ₀, and finitely many neighbourhoods suffice. ∎

---

# Part II. One F against all positive solutions, constants 1 + c|λ|log(1/|λ|)

## II.0 Statement

**Theorem 2.** Let q₀ ∈ C^∞(𝔻̄) be real, q₀ ≢ 0 in ½𝔻. There are c > 0 and λ₀ ∈ (0,1), depending on q₀ only, such that for every real λ with 0 < |λ| ≤ λ₀ there is a real solution F of ΔF + λq₀F = 0 in 𝔻 with the following property. If φ > 0 is *any* positive solution of Δφ + λq₀φ = 0 in 𝔻 and h is a homeomorphism of ½𝔻 onto a plane domain for which (F/φ)∘h^{-1} is harmonic, then h is not (1 + c|λ|log(1/|λ|))-bi-Lipschitz.

φ may depend on F, and no bound for φ is assumed. For q₀ = 1 the constants are absolute. So if the question of the source (φ chosen after F, positive solutions) has a positive answer with a function C(‖q‖), then C(t) ≥ 1 + ct log(1/t) for small t. Theorem (A3) of the sheet gave 1 + M|λ| under the assumption |φ−1| ≤ C₀|λ|.

*Idea.* The dual functions ψ, Θ of the linear problem (gain Λ) are built at the scale of a disc of radius r and tested with u = F/φ. A change of φ changes the complex gradient f of u only by O(|a|r), a = ∇log φ; this error is multiplied by ∫|ψ_z| ≤ e^{2Λ}·(power of Λ). So one place serves all a with |a| ≈ A as long as e^{2Λ} ≤ A^{−1/32}, that is Λ ≈ c log(1/A). The nonlinear terms are of order κ²(log of the smallest scale)², κ = L − 1, and the smallest scale is exp(−CΛ⁵). Hence κ ≥ cAΛr.

## II.1 The dual functions, with explicit scales

For 0 < a ≤ ½ let Λ = 1/(4a) ≥ ½, n = ⌈40a^{−2}log(1/a)⌉ (so n ≥ 110), X = ⌈e^{C₃n}⌉, N_j = X^j (j ≤ n), μ_j(θ) = ∏_{i≤j}(1+a cos N_iθ), P_j = Poisson extension of μ_j to 𝔻. C₃ is a large absolute constant; C denotes absolute constants.

**Lemma 6.** (i) μ_n > 0, ⨍μ_n = 1, and |k| ≥ N₁ for all frequencies k ≠ 0 of μ_n; (ii) (1−|z|²)|∇P_n(z)| ≤ 5aP_n(z) in 𝔻; (iii) ⨍μ_n^{1/2} ≤ (1−a²/20)^n ≤ a²; (iv) Σ_k|μ̂_n(k)| ≤ (3/2)^n, |k| ≤ 2N_n for all frequencies.

*Proof.* This is Lemma 1 of `../bilipschitz-factorization-2/constructor_A.md`; only the size of N_{j+1}/N_j has to be checked. (i), (iv) are clear (the Wiener norm of 1+a cos N_jθ is 1+a; if j is the largest index that occurs in k = Σ±N_i, then |k| ≥ N_j − Σ_{i<j}N_i ≥ N₁).
(ii) Let N = N_{j+1}, d = N₁+…+N_j ≤ 2N/X, m_j = (3/2)^j ≥ max μ_j, and note min μ_j ≥ 2^{−j}. P_{j+1} = P_j + a Re β, β = Σ_{|k|≤d}μ̂_j(k)z^{N+k}, z = re^{iθ}. From |r^{N+k}−r^N| ≤ |k|(1−r)r^{N−d}, sup(1−r)r^m ≤ 1/m and sup(1−r)²r^m ≤ 4/m² we get
 |β − r^Ne^{iNθ}μ_j(θ)| ≤ Cm_jd/N, (1−r²)|β'| ≤ (1−r²)Nr^{N−1}μ_j(θ) + Cm_jd/N, (1−r²)Nr^{N−1} ≤ 2.
Let κ_j = sup(1−|z|²)|∇P_j|/P_j and let H = 20(j+1).
If N(1−r) ≥ H, then r^N ≤ e^{−H}, (1−r²)Nr^{N−1} ≤ 2eHe^{−H}, and since P_j ≥ 2^{−j} the quotient for P_{j+1} is at most (κ_j+ϵ)/(1−ϵ) with ϵ = Ca3^j(He^{−H}+1/X) ≤ a2^{−j−4}.
If N(1−r) ≤ H, then |P_j(z)−μ_j(θ)| + (1−r²)|∇P_j(z)| ≤ Cm_jdH/N, so the quotient is at most (2a+ϵ)/(1−a−ϵ) with ϵ = C3^jH/X ≤ a2^{−j−6}; this is ≤ 4a + a2^{−j−1}. (X ≥ e^{C₃n} and n ≥ a^{−2}, so 1/X is smaller than all these quantities.)
Hence κ_{j+1} ≤ max(κ_j,4a) + a2^{−j−1}, and κ_n ≤ 5a.
(iii) (1+a cos t)^{1/2} = Σc_me^{imt}, c₀ ≤ 1−a²/16, Σ|c_m| ≤ C. So ⨍μ_{j+1}^{1/2} ≤ c₀⨍μ_j^{1/2} + C sup_{m≠0}|(μ_j^{1/2})^(mN)|, and the last term is ≤ C sup|(μ_j^{1/2})'|/N ≤ C2^{j/2}m_jd/N ≤ C3^j/X ≤ (a²/80)2^{−j/2} ≤ (a²/80)⨍μ_j^{1/2}. Finally (1−a²/20)^n ≤ e^{−2log(1/a)}. ∎

**The functions.** Let 𝓗(z) = 1+2Σ_{k≥1}μ̂_n(k)z^k, so Re 𝓗 = P_n, |𝓗'| = |∇P_n|; S = e^{−𝓗}. Then |S| = e^{−P_n} < 1 and (1−|z|²)|S'| ≤ 5aP_ne^{−P_n} ≤ 2a. Let b(z) = −Λ∫₀^zwS'(w)dw, Z(z) = ∫₀^ze^b. Then:
 (1−|z|²)|zZ''/Z'| = Λ(1−|z|²)|z|²|S'| ≤ ½, so Z is univalent in 𝔻 (Becker); |b| ≤ ¼log(1/(1−|z|²)), so |Z'| ≤ (1−|z|²)^{−1/4} and Ω := Z(𝔻) ⊂ {|ζ| < 4/3}; b = −Λ(zS−∫₀^zS), so |b| ≤ 2Λ and e^{−2Λ} ≤ |Z'| ≤ e^{2Λ}.
Let f₀ = (S/Z')∘Z^{-1}, holomorphic in Ω. Let χ ∈ C^∞([0,1]), χ(ϱ) = log(1/ϱ) for ϱ ≥ ½, χ constant near 0. Let t = N_n^{−1}e^{−6n} and let β = β(|z|) be smooth, decreasing, β = 1 for |z| ≤ 1−2t, β = 0 for |z| ≥ 1−t, |β'| ≤ 2/t. Put
 Ψ = βΛP_n, Ξ(z) = −∫_{|z|}^1χ'(ϱ)β(ϱ)dϱ, ψ₀ = Ψ∘Z^{-1}, Θ₀ = Ξ∘Z^{-1} ∈ C_c^∞(Ω), real.

**Lemma 7.** With absolute constants C:
 (i) ∫_Ω|ΔΘ₀|dA + ∫_Ω|f₀∂_ζψ₀−∂_ζ²Θ₀|dA ≤ C;
 (ii) |∫_Ωf₀ψ₀dA − πΛ/e| ≤ Λ/100, ∫_Ω|f₀ψ₀|dA + ∫_Ω|ψ₀|dA ≤ CΛ;
 (iii) ∫_Ω|f₀∂_ζψ₀|dA ≤ CΛ⁶, ∫_Ω|∂_ζψ₀|dA ≤ Ce^{2Λ}Λ⁶;
 (iv) let s₀ = (1/40)te^{−2Λ}; then log(1/s₀) ≤ CΛ⁵, and with E*(ζ) = sup{E(ζ₁): |ζ₁−ζ| ≤ s₀}
 ∫(|ΔΘ₀|)* + ∫(|f₀∂_ζψ₀|)* ≤ CΛ⁶, ∫(|∂_ζψ₀|)* ≤ Ce^{2Λ}Λ⁶.
 (v) f₀ = 2∂_ζ𝒰₀ in Ω with a harmonic function 𝒰₀, |𝒰₀| ≤ 1.

*Proof.* Change of variables ζ = Z(z): (∂_ζ²Θ₀∘Z)Z'² = Ξ_zz − b'Ξ_z, ((f₀∂_ζψ₀)∘Z)Z'² = SΨ_z, (ΔΘ₀∘Z)|Z'|² = ΔΞ.
(i) Let Ψ₁ = ΛP_n = −Λlog|S|. For |z| ≥ ½, with Ξ₁ = log(1/|z|): S∂_zΨ₁ = −½ΛS', ∂_zΞ₁ = −1/(2z), ∂_z²Ξ₁ = 1/(2z²), b'∂_zΞ₁ = ½ΛS'. So S∂_zΨ₁−∂_z²Ξ₁+b'∂_zΞ₁ = −1/(2z²): *the terms with S' cancel.* For |z| ≤ ½ we have Λ|S'| ≤ 1, and the same expression (with χ(|z|) for Ξ₁) is bounded by C. Since Ξ_z = βχ_z, Ξ_zz = βχ_zz+β_zχ_z,
 SΨ_z−Ξ_zz+b'Ξ_z = β(S∂_zΨ₁−χ_zz+b'χ_z) + β_z(SΨ₁−χ_z), ΔΞ = βΔχ+∇β·∇χ.
∫|∇β| ≤ C, |χ_z| ≤ 1 near the circle, Δχ = 0 for |z| ≥ ½. So the two integrals in (i) are ≤ C + ∫|∇β||SΨ₁|dA ≤ C + C sup_{1−2t≤ϱ≤1−t}∫₀^{2π}ΛP_n^{1/2}(ϱe^{iθ})dθ, because xe^{−x} ≤ x^{1/2}. By Lemma 6(iv) |P_n(ϱe^{iθ})−μ_n(θ)| ≤ 2t·2N_n(3/2)^n ≤ e^{−4n}, and by Lemma 6(iii) the last term is ≤ CΛ(a²+e^{−2n}) ≤ C.
(ii) ∫f₀ψ₀dA = ∫_𝔻S·conj(Z')·Ψ dA. Let ϵ = e^{−n}. For |z| ≤ 1−ϵ: |𝓗−1| ≤ 2(3/2)^n(1−ϵ)^{N₁} ≤ e^{−n}, since ϵN₁ ≥ e^{(C₃−1)n}. So S = e^{−1}+O(e^{−n}), P_n = 1+O(e^{−n}), b = O(Λe^{−n}), and this part of the integral is Λ(π/e+O(e^{−n/2})). The rest is ≤ Λ∫_{1−ϵ<|z|<1}P_ne^{−P_n}(1−|z|²)^{−1/4}dA ≤ CΛϵ^{3/4}. Next, ∫|f₀ψ₀| ≤ Λ∫P_ne^{−P_n}|Z'| ≤ CΛ and ∫|ψ₀| ≤ Λ∫P_n(1−|z|²)^{−1/2}dA ≤ CΛ, because the mean of P_n over circles is 1.
(iii) For |z| ≤ 1−t: |SΨ_z| ≤ C(1+Λ)/(1−|z|²), by (1−|z|²)|S||∇P_n| ≤ 2a and |S|P_n ≤ 1; so ∫|f₀∂_ζψ₀| = ∫|SΨ_z| ≤ CΛlog(1/t). And ∫|∂_ζψ₀| = ∫|Ψ_z||Z'| ≤ e^{2Λ}∫_{|z|≤1−t}(5aΛP_n/(1−|z|²)+Λ|∇β|P_n)dA ≤ Ce^{2Λ}Λlog(1/t). Finally log(1/t) = n log X+6n ≤ Cn² ≤ CΛ⁴(1+log Λ)² ≤ CΛ⁵ (Λ ≥ ½).
(iv) Let ζ = Z(z), |z| ≤ 1−t. By Koebe's theorem dist(ζ,∂Ω) ≥ ¼(1−|z|²)|Z'(z)| ≥ ¼te^{−2Λ} = 10s₀. So the points ζ₁ = Z(z₁) with |ζ₁−ζ| ≤ s₀ have hyperbolic distance ≤ C from ζ, hence 1−|z₁|², |Z'(z₁)|, P_n(z₁) are comparable with 1−|z|², |Z'(z)|, P_n(z). So the bounds used in (iii), and |ΔΞ| ≤ C1_{|z|≤1/2}+Ct^{−1}1_{1−2t≤|z|≤1−t}, hold for the maximal functions on a slightly larger set, with other constants, and the same integrals bound them.
(v) 𝒰₀ = Re∫f₀dζ, and in the coordinate z this is Re∫₀^zS dw. ∎

## II.2 The inequality for bi-Lipschitz maps

**Lemma 8.** Let 0 < κ ≤ ½, let h: D(z_c,4r) → ℂ be an orientation preserving (1+κ)-bi-Lipschitz map. After a rotation of the image plane, for every 0 < s ≤ r and every bounded Borel function E ≥ 0 that vanishes outside D(z_c,3r/2), with E*(z) = sup_{D(z,s)}E,
 ∫|Dh−I|E dA ≤ Cκ(1+log(r/s))∫E*dA, ∫|Dh−I|²E dA ≤ Cκ²(1+log(r/s))²∫E*dA.
*Proof.* The singular values of Dh lie in [(1+κ)^{−1},1+κ] and det Dh > 0 a.e. By the rigidity theorem of Friesecke, James and Müller (Theorem 3.1 of [FJM]; for discs the constant is scale invariant) there are rotations R_{z,ϱ} with ⨍_{D(z,ϱ)}|Dh−R_{z,ϱ}|² ≤ Cκ² for all D(z,ϱ) ⊂ D(z_c,4r). So |R_{z,ϱ}−R_{z,2ϱ}| ≤ Cκ, and |R_{z,r}−R_{z_c,4r}| ≤ Cκ for z ∈ D(z_c,2r). Rotate the image plane so that R_{z_c,4r} = I. Then |R_{z,s}−I| ≤ Cκ(1+log(r/s)) and ⨍_{D(z,s)}|Dh−I|² ≤ Cκ²(1+log(r/s))² for z ∈ D(z_c,2r) (for s ≤ r choose 2^m s ∈ [r/2,r]). Since E(w) ≤ E*(z) for |z−w| < s, ∫|Dh−I|^pE ≤ ∫E*(z)⨍_{D(z,s)}|Dh−I|^p dA(z), p = 1, 2, where only |z−z_c| < 3r/2+s matters; for s ≤ r/2 this gives the claim, and for s ∈ [r/2,r] we use it with s/2 in place of s. ∎

**Lemma 9.** Let h be as in Lemma 8 (after the rotation), let u be real and C² in D(z_c,3r/2), let u∘h^{-1} be harmonic in h(D(z_c,3r/2)), f_u = 2u_z, and let ψ, Θ ∈ C_c^∞(D(z_c,3r/2)) be real, m₀ > 0, E := m₀^{−1}f_uψ_z − Θ_zz. Then for 0 < s ≤ r
 |∫Δu ψ dA| ≤ Cm₀{ κ∫|E| + κ∫|ΔΘ| + κ²(1+log(r/s))²∫[(|ΔΘ|)* + (m₀^{−1}|f_uψ_z|)*] }.
*Proof.* Let μ = h_z̄/h_z, |μ| ≤ κ. Harmonicity of U = u∘h^{-1}, tested with ψ∘h^{-1}, gives ∫A∇u·∇ψ dA = 0 with A = det(Dh)(Dh)^{-1}(Dh)^{-T}. As a map of complex numbers A v = (1−|μ|²)^{−1}((1+|μ|²)v − 2μv̄) (for h(z) = z+μz̄ this is a direct computation, and A does not change if h is multiplied by a complex constant). So |A∇u−∇u+2μ·conj(∇u)| ≤ 4κ²|∇u|. With ∇u = conj(f_u) and X·∇ψ = 2Re(Xψ_z):
 |∫Δu ψ + 4Re∫μf_uψ_z| = |∫∇u·∇ψ − 4Re∫μf_uψ_z| ≤ 8κ²∫|f_uψ_z|.
[∫∇u·∇ψ = −∫Δuψ.] Next μ = h_z̄ + μ(1−h_z), so |∫μf_uψ_z − ∫h_z̄f_uψ_z| ≤ κ∫|h_z−1||f_uψ_z|, and by Lemma 8 this is ≤ Cκ²(1+log(r/s))∫(|f_uψ_z|)*. Finally f_uψ_z = m₀(Θ_zz+E), |h_z̄| ≤ 2κ, and integrating by parts twice
 ∫h_z̄Θ_zz = ∫h_zΘ_zz̄ = ¼∫(h_z−1)ΔΘ.
Since |h_z−1|² = |h_z|²+1−2Re h_z, |Re(h_z−1)| ≤ ½|h_z−1|² + ½||h_z|²−1| ≤ ½|h_z−1|² + 2κ (|h_z| is the mean of the singular values). By Lemma 8, |Re∫h_z̄Θ_zz| ≤ κ∫|ΔΘ| + Cκ²(1+log(r/s))²∫(|ΔΘ|)*. Add up. ∎

The point of Lemma 9 is that a large rotation of Dh at small scales enters only quadratically, with the factor (log of the scale)².

## II.3 Where a positive solution is visibly non-constant

From now on C, c > 0 denote constants that depend on q₀ only. Let |λ| ≤ 1. Fix ϱ₀ ∈ (0,½) with q₀ ≢ 0 in ϱ₀𝔻 and put ϱ_m = ½−(½−ϱ₀)2^{−m}, m = 0,1,2,…, γ₀ = ½−ϱ₀. So ϱ_{m+1}−ϱ_m = γ₀2^{−m−1}.

**Lemma 10.** There are a₀, c₉ ∈ (0,1) and C₅ with the following property. For every solution φ > 0 of Δφ+λq₀φ = 0 in 𝔻 with φ(0) = 1, 0 < |λ| ≤ 1, we have C₅^{−1} ≤ φ ≤ C₅ on ½𝔻, and there are m ≥ 0, a point z₁ with |z₁| ≤ ϱ₀ if m = 0 and |z₁| = ϱ_m if m ≥ 1, and a number A with
 4^ma₀|λ| ≤ A ≤ C₅, |∇φ(z₁)| ≥ A/2, |∇φ| ≤ C₅A and |∇φ−∇φ(z₁)| ≤ C₅2^mA|z−z₁| for |z−z₁| ≤ c₉2^{−m}.
*Proof.* The bounds for φ, and |∇φ| ≤ C₅ on ½𝔻, follow from Harnack's inequality and interior estimates. Let 𝖬(ϱ) = max_{|z|≤ϱ}|∇φ|.
*Lower bound:* let ξ ∈ C_c^∞(ϱ₀𝔻) be real with ∫q₀ξ = 1. Then ∫∇φ·∇ξ = λ∫q₀φξ = λ(1+∫q₀(φ−1)ξ) and |φ−1| ≤ 𝖬(ϱ₀) on ϱ₀𝔻, so |λ| ≤ 𝖬(ϱ₀)(‖∇ξ‖₁+‖q₀ξ‖₁) and 𝖬(ϱ₀) ≥ a₀|λ|.
Let G₀ be a large constant (chosen below). *If 𝖬(ϱ₁) ≤ G₀𝖬(ϱ₀)*, let m = 0, A = 𝖬(ϱ₀), and let z₁ be a point of ϱ₀𝔻̄ with |∇φ(z₁)| = A. *Otherwise* let m ≥ 1 be the least number with 𝖬(ϱ_{m+1}) ≤ 4𝖬(ϱ_m); it exists because 𝖬 ≤ C₅. Put A = 𝖬(ϱ_m). Then A ≥ 4^{m−1}G₀a₀|λ| ≥ 4^ma₀|λ|. The function γ = 2φ_z satisfies γ_z̄ = ½Δφ = −½λq₀φ, |γ_z̄| ≤ C|λ|. So γ is the sum of a holomorphic function in ϱ_m𝔻 and of a function bounded by C|λ| ≤ C(G₀a₀)^{−1}A ≤ A/10, if G₀ is large. By the maximum principle there is z₁ with |z₁| = ϱ_m and |∇φ(z₁)| = |γ(z₁)| ≥ A−A/5 ≥ A/2.
In both cases |γ| ≤ (G₀+4)A in ϱ_{m+1}𝔻, which contains D(z₁,γ₀2^{−m−1}), and the C¹ norm of γ_z̄ is ≤ C|λ| ≤ CA. Interior estimates give |Dγ| ≤ C2^mA in D(z₁,γ₀2^{−m−2}). ∎

## II.4 The places and the solution F

*Net.* For m = 0 let {p_{0,k}} be a finite set in ϱ₀𝔻̄, for m ≥ 1 let {p_{m,k}} be a finite set on the circle |z| = ϱ_m, such that every point of ϱ₀𝔻̄, respectively of this circle, has distance ≤ c₁₀2^{−m} from one of the points, and such that the discs D(p_{m,k},c₁₁2^{−m}) are pairwise disjoint for all (m,k) and contained in ½𝔻; c₁₀ ≤ c₉/2, c₁₁ ≤ c₉/2 are small constants with C₅(c₁₀+c₁₁) ≤ 1/8. (For different m the circles have distance ≥ γ₀2^{−m−1}.)
*Levels.* A_ν = 2^νa₀|λ|, ν = 0,1,…, as long as A_ν ≤ C₅. Λ_ν = max(½, (1/64)log(1/A_ν)); so e^{2Λ_ν} ≤ max(e, A_ν^{−1/32}).
*Places.* For every (m,k), every ν ≥ 2m with A_ν ≤ C₅, and ω ∈ {0,π/2,π,3π/2} choose a disc D(z_c,4r) ⊂ D(p_{m,k},c₁₁2^{−m}), all these discs disjoint, with
 r = r_{m,ν} = r_*2^{−m}2^{−(ν−2m)/2},
where r_* ∈ (0,1) is a small constant (chosen below, depending on q₀ only). This is possible for r_* ≤ cc₁₁, because Σ_{ν≥2m}r_{m,ν} ≤ 4r_*2^{−m}. We have
 A_νr_{m,ν} = a₀r_*|λ|2^{ν/2}. **(9)**
In the place D(z_c,4r) let Ω, f₀, ψ₀, Θ₀, 𝒰₀ be the objects of II.1 for a = 1/(4Λ_ν), and with ζ' = e^{−iω}(ζ−z_c)/r put
 f(ζ) = e^{−iω}f₀(ζ'), ψ(ζ) = ψ₀(ζ'), Θ(ζ) = rΘ₀(ζ'), 𝒰(ζ) = r𝒰₀(ζ') on Ω' = z_c+re^{iω}Ω ⊂ D(z_c,3r/2).
So f = 2∂_ζ𝒰, |𝒰| ≤ r, and fψ_ζ−Θ_ζζ = r^{−1}e^{−2iω}(f₀∂ψ₀−∂²Θ₀)(ζ').
*Solution.* Let w solve Δw+λq₀w = −λq₀𝒰1_{Ω'} in D(z_c,2r), w = 0 on the boundary. Then |w|+r|∇w| ≤ C|λ|r³, and 𝒰+w solves ΔF+λq₀F = 0 in Ω'. Let 𝖪 be the union of the supports of the functions ψ, Θ of all places, more precisely of the finitely many disjoint closed Jordan domains z_c+re^{iω}Z({|z| ≤ 1−t}). 𝔻∖𝖪 is connected. By the theorem of Lax and Malgrange, and interior estimates, there is a real solution F in 𝔻 with |F−(𝒰+w)|+|∇(F−𝒰−w)| ≤ |λ|r² on the part of 𝖪 in each place. **This is the solution F of Theorem 2.** Hence, on the part of 𝖪 in a place with radius r,
 |F| ≤ 2r, |2F_z−f| ≤ C|λ|r². **(10)**

## II.5 End of the proof

Let φ > 0 be a solution in 𝔻 and let h be a homeomorphism of ½𝔻 for which (F/φ)∘h^{-1} is harmonic. Suppose that h is (1+κ)-bi-Lipschitz with κ = c₀|λ|log(1/|λ|); c₀ ≤ 1 is chosen at the end. A constant factor in φ does not matter; so let φ(0) = 1. We may assume that h preserves the orientation.
*Choice of the place.* Take m, z₁, A from Lemma 10, p_{m,k} with |z₁−p_{m,k}| ≤ c₁₀2^{−m}, ν with A_ν ≤ A < 2A_ν (then ν ≥ 2m and A_ν ≤ C₅), and ω ∈ {0,π/2} such that |Re(∇φ(z₁)e^{−iω})| ≥ G/√2, G := |∇φ(z₁)| ∈ [A/2,C₅A]. We work in the place (m,k,ν,ω) and write r, Λ, z_c, … . In this place |z−z₁| ≤ (c₁₀+c₁₁)2^{−m}, hence |∇φ(z)−∇φ(z₁)| ≤ A/8 ≤ G/4.
*The function u = F/φ.* Let m₀ = 1/φ(z_c). By (10), |∇φ| ≤ C₅A and |λ| ≤ A/a₀, on the supports of ψ and Θ
 f_u = 2u_z = φ^{−1}(2F_z − 2F∂_zlog φ) = m₀(f+e₁), |e₁| ≤ CAr(1+|f|). **(11)**
Moreover Δu = −2∇log φ·∇u = −2Re(∇log φ·f_u) (product of complex numbers), and |∇log φ(z)−∇log φ(z_c)| ≤ C2^mAr ≤ Cr_*A.
*Lower bound.* By Lemma 7(ii), ∫fψdA = r²e^{−iω}∫f₀ψ₀ = r²Λe^{−iω}(π/e+ϑ/100), |ϑ| ≤ 1, and ∫(|f|+1)|ψ| ≤ Cr²Λ. Since |Re(∇φ(z_c)e^{−iω})| ≥ (0.70−0.25)G and |∇φ(z_c)| ≤ 1.25G,
 |Re(∇φ(z_c)∫fψ)| ≥ r²ΛG(0.45·π/e − 0.02) ≥ r²ΛA/5.
So |∫Δuψ| ≥ 2m₀(r²ΛA/(5C₅) − Cr_*Ar²Λ − CA·Ar·r²Λ) ≥ c₁₂m₀Ar²Λ, if r_* is small enough (depending on q₀). **This fixes r_*.**
*Upper bound.* Apply Lemma 9 with s = s₀r. By the scaling formulas ∫|ΔΘ| = r∫|ΔΘ₀| ≤ Cr, ∫|fψ_z−Θ_zz| = r∫|f₀∂ψ₀−∂²Θ₀| ≤ Cr, and by (11) and Lemma 7(iii)
 ∫|e₁ψ_z| ≤ CAr·r(∫|∂ψ₀|+∫|f₀∂ψ₀|) ≤ CAe^{2Λ}Λ⁶r² ≤ Cr²,
because A < 2A_ν and A_νe^{2Λ_ν}Λ_ν⁶ is bounded: either Λ_ν = ½, or e^{2Λ_ν} = A_ν^{−1/32}. So ∫|E| ≤ Cr. In the same way Lemma 7(iv) bounds the integrals of the maximal functions in Lemma 9 by CrΛ⁶, and 1+log(r/s) ≤ CΛ⁵. Therefore
 c₁₂m₀Ar²Λ ≤ Cm₀r(κ + κ²Λ^{16}).
Since Λ ≤ C log(1/|λ|), κΛ^{16} ≤ 1 for |λ| ≤ λ₀. So by (9)
 κ ≥ c₁₃ArΛ ≥ c₁₃A_νr_{m,ν}Λ_ν = c₁₃a₀r_*|λ|·2^{ν/2}Λ_ν.
If A_ν ≤ |λ|^{1/2}, then Λ_ν ≥ (1/128)log(1/|λ|). If A_ν > |λ|^{1/2}, then 2^ν = A_ν/(a₀|λ|) ≥ |λ|^{−1/2} and 2^{ν/2}Λ_ν ≥ ½|λ|^{−1/4}. In both cases 2^{ν/2}Λ_ν ≥ c₁₄log(1/|λ|) for |λ| ≤ λ₀, so κ ≥ c₁₅|λ|log(1/|λ|) with c₁₅ > 0 depending on q₀ only. With c₀ = min(1,c₁₅/2) this is a contradiction. Theorem 2 holds with c = c₀. ∎

*Remarks.* (1) F depends on λ, but not on φ and h. (2) The number of places is ≤ C|λ|^{−1/2}·log(1/|λ|), their total area is ≤ Cr_*². (3) The order |λ|log(1/|λ|) is the limit of the method: a place of size r with gain Λ excludes only κ ≤ cArΛ, and it is robust only for e^{CΛ} ≤ 1/A. By the counting argument in Part VI one cannot gain by using more places. (4) h need not be defined outside ½𝔻, and U need not extend.

## II.6 One-sided version in the class of maps of the source

**Theorem 2'.** Let q₀ be as in Theorem 2. There are c > 0, λ₀ > 0, depending on q₀ only, such that for 0 < |λ| ≤ λ₀ the solution F constructed above has, with κ = c|λ|log(1/|λ|), also the following property. If φ is any positive solution of Δφ+λq₀φ = 0 in 𝔻 and h is a (1+κ)-quasiconformal homeomorphism of 𝔻 onto 𝔻 with h(0) = 0 for which (F/φ)∘h^{-1} is harmonic, then
 ess sup_{½𝔻}|Dh| > 1+κ and ess sup_{h(½𝔻)}|D(h^{-1})| > 1+κ.

The maps of the source have K ≤ 1+c₂‖q‖, so they belong to this class for small |λ|. Thus in the version (Q2-int) of the sheet (K ≤ 1+C‖q‖, h(𝔻) = 𝔻, h(0) = 0) both one-sided constants are at least 1+c‖q‖log(1/‖q‖), for every choice of φ after F.

**Lemma 8'.** There is κ₀ > 0 such that for every orientation preserving (1+κ)-qc homeomorphism h of 𝔻 onto 𝔻, h(0) = 0, κ ≤ κ₀, after a rotation of the image
 ⨍_{D(z,s)}|h_z−1|²dA ≤ Cκ²(1+log(1/s))² for all D(z,s) ⊂ ¾𝔻 with κ(1+log(1/s)) ≤ κ₀.
*Proof.* Extend h by reflection to a (1+κ)-qc homeomorphism of ℂ that fixes 0 and ∞. By compactness and the representation of normalized solutions of the Beltrami equation, (1+κ)-qc homeomorphisms of ℂ which fix 0, 1, ∞ satisfy |h(w)−w| ≤ Cκ for |w| ≤ 4. Applied after normalization on each disc: for every D(z,2s) there is an affine map A(w) = a_{z,s}w+b with |h−A| ≤ Cκ|a_{z,s}|s on D(z,2s); on 𝔻 itself, after a rotation, |h(w)−w| ≤ Cκ. So |a_{z,s}/a_{z,2s}−1| ≤ Cκ, and |a_{z,s}−1| ≤ Cκ(1+log(1/s)) ≤ 1 for the s in question, if κ₀ is small. Let μ be the Beltrami coefficient of h and f the principal solution for μ1_{D(z,2s)}: f_z = 1+𝒮b, b = μ1_{D(z,2s)}(1+𝒮b), 𝒮 the Beurling transform, an isometry of L². So ‖f_z−1‖_{L²} ≤ Cκs, and |f(w)−w| ≤ Cκs. h = 𝖦∘f with 𝖦 conformal in f(D(z,2s)), and |𝖦−A| ≤ Cκ|a_{z,s}|s there. By Cauchy's inequality |𝖦'−a_{z,s}| ≤ Cκ|a_{z,s}| on f(D(z,s)). Since h_z = 𝖦'(f)f_z, ⨍_{D(z,s)}|h_z−a_{z,s}|² ≤ Cκ²|a_{z,s}|² ≤ Cκ². ∎

*Proof of Theorem 2'.* We may assume that h preserves the orientation. Choose the function χ in II.1 such that Δχ ≤ 0: χ'(ϱ) = −m(ϱ)/ϱ with a smooth nondecreasing m, m = 0 near 0, m = 1 for ϱ ≥ ½. Since ΔΞ = βΔχ+β'χ', where β'χ' ≥ 0, in every place ΔΘ = ν₊−ν₋ with ν_± ≥ 0, ∫ν₊ = ∫ν₋ = 2πr, and ν₋ has a density ≤ C/r and support in D(z_c,r). The proof of Lemma 9 (with Lemma 8' instead of Lemma 8; the quantity 1+log(r/s) is replaced by 1+log(1/s)) gives
 |∫Δu ψ dA + m₀∫Re(h_z−1)ΔΘ dA| ≤ Cm₀{κ∫|E| + κ²(1+log(1/s))²∫(|m₀^{−1}f_uψ_z|)*}. **(9')**
The place is chosen as in II.5, but now with the direction ω ∈ {0,π/2,π,3π/2} for which ∫Δuψ has a prescribed sign and |∫Δuψ| ≥ c₁₂m₀Ar²Λ. As in II.5 the right side of (9') is ≤ Cm₀κr, because log(1/s) ≤ C(Λ⁵+log(1/r)) is at most a power of log(1/|λ|).
(a) Suppose |Dh| ≤ 1+κ a.e. in ½𝔻. Then Re(h_z−1) ≤ |h_z|−1 ≤ κ, so ∫Re(h_z−1)ν₊ ≤ 2πκr, and by Lemma 8' (with s = r) ∫Re(h_z−1)ν₋ ≥ −Cκr(1+log(1/r)). So ∫Re(h_z−1)ΔΘ ≤ Cκr(1+log(1/r)). Choose ω such that ∫Δuψ < 0. Then (9') gives
 c₁₂Ar²Λ ≤ Cκr(1+log(1/r)). **(9'')**
(b) Suppose |D(h^{-1})| ≤ 1+κ a.e. in h(½𝔻). Then the smaller singular value |h_z|−|h_z̄| of Dh is ≥ (1+κ)^{−1}, so |h_z| ≥ 1−κ, and Re(h_z−1) ≥ −κ−C|h_z−1|², because |ζ|−Re ζ ≤ C|ζ−1|² for complex ζ. By Lemma 8' the quadratic term contributes at most Cκ²(1+log(1/s))²∫(|ΔΘ|)* ≤ κr. So ∫Re(h_z−1)ΔΘ ≥ −Cκr(1+log(1/r)). Choose ω such that ∫Δuψ > 0. Then (9') gives (9'') again.
By (9), (9'') says κ(1+log(1/r_{m,ν})) ≥ c₁₃a₀r_*|λ|2^{ν/2}Λ_ν. As ν ≥ 2m, log(1/r_{m,ν}) ≤ C(1+ν). If A_ν ≤ |λ|^{1/2}, then Λ_ν ≥ (1/128)log(1/|λ|) and 2^{ν/2}/(1+ν) ≥ c; if A_ν > |λ|^{1/2}, then 2^{ν/2} ≥ |λ|^{−1/4} and 1+ν ≤ C log(1/|λ|). In both cases κ ≥ c₁₆|λ|log(1/|λ|) for |λ| ≤ λ₀. With c < c₁₆ this is a contradiction. ∎

---

# Part III. One F against almost every φ in the sense of Baire category

## III.0 Statement

Let q ∈ C^∞(𝔻̄) be real and suppose that ΔF+qF = 0 has a positive solution in 𝔻. Let Sol be the space of all real solutions in 𝔻 with locally uniform convergence (a separable Fréchet space, closed in C(𝔻)), and let 𝒫 be one of the following sets with the same topology:
 𝒫₁ = {φ ∈ Sol: φ > 0, φ(0) = 1}, or, for a constant C, 𝒫_C = {φ ∈ Sol: C^{−1} ≤ φ ≤ C in 𝔻}, if it has more than one element.
𝒫 is a compact metrizable space (Harnack's inequality and interior estimates; a locally uniform limit of elements of 𝒫₁ is ≥ 0 with value 1 at 0, hence > 0), and it is convex, so it has no isolated points.

**Theorem 3.** (a) There is a dense G_δ set 𝒮 ⊂ Sol such that for every F ∈ 𝒮 there is a dense G_δ set 𝒫(F) ⊂ 𝒫 with the following property: if φ ∈ 𝒫(F) and h is a quasiconformal homeomorphism of 𝔻 onto a plane domain with F = φ·(U∘h), U harmonic, then
 ess sup_𝔻|Dh| = ∞ and ess sup_{h(𝔻)}|Dh^{−1}| = ∞.
In particular, no bi-Lipschitz h, with whatever constant, exists for (F,φ).
(b) *φ given before F, without any constant.* Let φ ∈ 𝒫 be fixed and not constant in any annulus {1−ϵ < |z| < 1}, ϵ > 0 (this holds for all φ if q does not vanish identically near ∂𝔻). Then the set of the F ∈ Sol for which the conclusion of (a) holds for this φ and all h is a dense G_δ.

So for one and the same F, all φ outside a set of first category fail completely on 𝔻, in both one-sided senses. This does not exclude that a good φ exists for every F; it says that for a generic F the good φ form a set of first category, in particular a set without interior points. (For q = 0 the function φ = 1 is good for every F.)

**Theorem 1' (local form of Theorem 1).** Let φ > 0 be a solution of Δφ+qφ = 0 in 𝔻, D a disc with D̄ ⊂ 𝔻 in which φ is not constant, K ≥ 1, L < ∞. There are a compact set 𝖪 ⊂ D for which 𝔻∖𝖪 is connected and a real solution F_𝖪 of ΔF+qF = 0 near 𝖪 such that no h ∈ 𝓗_K has the properties
 (F_𝖪/φ)∘h^{−1} is harmonic in the interior of h(𝖪), and [|Dh| ≤ L a.e. in D or |Dh^{−1}| ≤ L a.e. in h(D)].

*Proof.* In Sections I.4 replace ½𝔻 by D everywhere. For δ > 0 let 𝖪_δ = Ḡ_δ^{(+1)}∪Ḡ_δ^{(−1)} and F_{𝖪_δ} = φu_δ^{(±1)} on Ḡ_δ^{(±1)}. If for a sequence δ → 0 there were h_δ ∈ 𝓗_K with the two properties, then the last paragraph of Step 4 and Step 5 give a contradiction; only the h_δ are used there. ∎

## III.1 Proof of Theorem 3

For K, L ∈ ℕ let 𝒢_{K,L} be the set of all (F,φ) ∈ Sol×𝒫 for which there is h ∈ 𝓗_K such that (F/φ)∘h^{−1} is harmonic in h(𝔻) and [|Dh| ≤ L a.e. in 𝔻 or |Dh^{−1}| ≤ L a.e. in h(𝔻)].

*𝒢_{K,L} is closed.* Let (F_i,φ_i) → (F,φ), (F_i,φ_i) ∈ 𝒢_{K,L} with maps h_i. For a subsequence h_i → h ∈ 𝓗_K locally uniformly and the same one of the two bounds holds for all i. F_i/φ_i → F/φ locally uniformly in 𝔻, and h_i^{−1} → h^{−1} locally uniformly in h(𝔻), so (F/φ)∘h^{−1} is harmonic. The bounds pass to the limit (they are Lipschitz conditions on discs, see Step 4 in I.4).

*The complement of 𝒢_{K,L} is dense.* Let (F₀,φ₀) ∈ Sol×𝒫 and ϵ ∈ (0,1). We look for (F,φ) ∉ 𝒢_{K,L} with |F−F₀| < ϵ and |φ−φ₀| < ϵ on (1−ϵ)𝔻.
(1) *Choice of φ.* Let 𝒜 = {1−ϵ < |z| < 1}. At most one element of 𝒫 up to constant factors is constant on 𝒜: if φ₀ = c₀ and φ₁ = c₁ on 𝒜, then φ₁−(c₁/c₀)φ₀ ∈ Sol vanishes on 𝒜, hence everywhere. If φ₀ is not constant on 𝒜, let φ = φ₀. If φ₀ = c₀ on 𝒜, let φ₁ ∈ 𝒫 be an element that is not a multiple of φ₀ [see (4)], and φ = (1−η)φ₀+ηφ₁ with small η > 0. Then φ ∈ 𝒫 is not constant on 𝒜 and |φ−φ₀| < ϵ on (1−ϵ)𝔻.
(2) *Choice of F.* Let D be a disc with D̄ ⊂ 𝒜 in which φ is not constant (φ is not locally constant on the connected set 𝒜). Let 𝖪 ⊂ D, F_𝖪 be given by Theorem 1' for φ, D, K, L. The compact set 𝖪' = {|z| ≤ 1−ϵ}∪𝖪 has a connected complement in 𝔻. By the theorem of Lax and Malgrange there are F_i ∈ Sol with F_i → F₀ uniformly on {|z| ≤ 1−ϵ} and F_i → F_𝖪 uniformly on 𝖪.
(3) *For large i, (F_i,φ) ∉ 𝒢_{K,L}.* Otherwise there are h_i ∈ 𝓗_K with (F_i/φ)∘h_i^{−1} harmonic and one of the two bounds, for infinitely many i the same one. A limit h ∈ 𝓗_K of a subsequence has this bound in D, and (F_𝖪/φ)∘h^{−1} is harmonic in the interior of h(𝖪). This contradicts Theorem 1'.
(4) *The element φ₁.* It is needed only if φ₀ = c₀ on 𝒜; then 0 < inf φ₀ ≤ sup φ₀ < ∞. Let G ∈ Sol be bounded in 𝔻 and not a multiple of φ₀ (for example the restriction of a solution in a larger disc, to which q is extended smoothly; these form an infinite-dimensional space). For 𝒫 = 𝒫₁ take φ₁ = (φ₀+ηG)/(φ₀+ηG)(0) with small η > 0. For 𝒫 = 𝒫_C suppose that all elements are multiples of φ₀. Then 𝒫_C = {sφ₀: s₁ ≤ s ≤ s₂}, s₁ < s₂, because it is convex, compact and has more than one element. For s₁ < s < s₂ we have inf sφ₀ > C^{−1} and sup sφ₀ < C, so sφ₀+ηG ∈ 𝒫_C for small η, a contradiction.

*Conclusion.* The sets (Sol×𝒫)∖𝒢_{K,L}, K, L ∈ ℕ, are open and dense in the Polish space Sol×𝒫. Their intersection ℛ is a dense G_δ. By the theorem of Kuratowski and Ulam (𝒫 has a countable base) there is a dense G_δ set 𝒮 ⊂ Sol such that for F ∈ 𝒮 the section 𝒫(F) = {φ ∈ 𝒫: (F,φ) ∈ ℛ}, which is a G_δ, is dense in 𝒫. Let F ∈ 𝒮, φ ∈ 𝒫(F), and let h be K'-quasiconformal with F = φ(U∘h). Choose an integer K ≥ K' and normalize: h^♯ = (h−h(0))/|h(½)−h(0)| ∈ 𝓗_K, and (F/φ)∘(h^♯)^{−1} is harmonic. Since (F,φ) ∉ 𝒢_{K,L} for all L, |Dh^♯| and |D(h^♯)^{−1}| are unbounded, and so are |Dh| and |Dh^{−1}|. ∎

*Proof of (b).* For fixed φ the sets {F ∈ Sol: (F,φ) ∉ 𝒢_{K,L}} are open, and by (2) and (3) (step (1) is not needed) they are dense. Take the intersection over K, L ∈ ℕ and normalize h as above. ∎

*Remarks.* (1) In (A1) of the sheet F depends on L; in (b) one F excludes all constants at the same time, but the bounds are asked on 𝔻 and not on ½𝔻. On ½𝔻 one should not expect this, because F is smooth there. (2) On ½𝔻, for given K, L and for finitely many nonempty open subsets of 𝒫 (q ≢ 0 in ½𝔻), there is one F such that each of these sets contains a nonempty open set of functions φ which fail for F on ½𝔻 with the constants K, L: put finitely many places into ½𝔻 and use that 𝒢_{K,L} is closed. So for every ε > 0 there is one F for which the functions φ that fail contain an open ε-dense subset of 𝒫.

---

# Part IV. One F against all φ with two-sided bounds, for potentials that are small in the scale-invariant norm

## IV.0 Statement

For q ∈ C^∞(𝔻) let ‖q‖_* = sup_𝔻(1−|z|²)²|q(z)|. This norm is invariant under the automorphisms τ of 𝔻 (F∘τ solves the equation with |τ'|²q∘τ).

**Theorem 4.** Let ε ∈ (0,¼).
(a) There are a real radial function q ∈ C^∞(𝔻) with ‖q‖_* ≤ ε and (1−|z|²)²q(z) → 0 as |z| → 1, a radial solution φ₀ of Δφ₀+qφ₀ = 0 with |φ₀−1| ≤ ε and φ₀(z) → 1 as |z| → 1, and **one** solution F of ΔF+qF = 0 in 𝔻 such that for **every** solution φ with 0 < inf_𝔻φ ≤ sup_𝔻φ < ∞ and every quasiconformal homeomorphism h of 𝔻 onto 𝔻 with F = φ·(U∘h), U harmonic in 𝔻,
 ess sup_𝔻|Dh| = ∞ and ess sup_𝔻|D(h^{−1})| = ∞.
The same F admits, for no such φ, a bi-Lipschitz homeomorphism h of 𝔻 onto any plane domain with F = φ·(U∘h).
(b) Let K, L, C < ∞. There are a real radial q ∈ C_c^∞(𝔻) with ‖q‖_* ≤ ε, a radial solution φ₀ with |φ₀−1| ≤ ε, and **one** solution F such that for **every** solution φ with C^{−1} ≤ φ ≤ C in 𝔻 and every K-quasiconformal homeomorphism h of 𝔻 onto 𝔻 with h(0) = 0 and F = φ·(U∘h), U harmonic,
 ess sup_𝔻|Dh| > L and ess sup_𝔻|D(h^{−1})| > L.

*What this says about the question.* The map of the source, constructed with φ₀, is K-quasiconformal with K ≤ 1+C'sup|φ₀−1| ≤ 1+C'ε. So the smallness that controls the quasiconformal constant (sup|φ₀−1|, or ‖q‖_*) does **not** control the differential, also if φ is chosen after F among all solutions with two-sided bounds. The class in (a) contains potentials with (1−|z|²)²q → 0 at the circle. For the potentials of the source, |q| ≤ ε₀ in 𝔻, one has (1−|z|²)²|q| ≤ ε₀(1−|z|²)², and the theorem says nothing; there the question stays open (Part VI). In (b) ‖q‖_∞ is finite but depends on K, L, C, ε. Equivalently (scaling): for |q| ≤ ε on a disc of radius R there is no bound that is uniform in R.

*Idea.* Near the circle φ₀ oscillates at every scale s_k with a relative amplitude ε_k that is constant or tends to 0 slowly. Any other solution is φ = φ₀H, and log H is bounded. A bounded function log H of this kind has finite energy ∫(1−|z|)|∇log H|²dA, so it is almost constant on most Whitney squares near the circle: there φ ≈ const·φ₀ for *every* φ. In all these squares F has the structure of Theorem 1' for the known function φ₀.

## IV.1 The potential

Let κ ∈ C_c^∞((½,2)), 0 ≤ κ ≤ 1, κ'(1) ≠ 0, s_k = 2^{−4k} (k ≥ 1), and for a sequence ε_k ∈ [0,ε]
 φ₀(z) = 1+Σ_kε_kκ((1−|z|)/s_k), q = −Δφ₀/φ₀.
The rings R_k = {s_k/2 < 1−|z| < 2s_k} are disjoint, so φ₀, q ∈ C^∞(𝔻) are radial and |φ₀−1| ≤ ε. On R_k |q| ≤ C₇ε_ks_k^{−2} with an absolute constant C₇ ≥ 1, and (1−|z|²)² ≤ 16s_k². Let ε_* = ε/(16C₇). We shall take ε_k ∈ {0}∪{ε_*/m: m ∈ ℕ}; then ‖q‖_* ≤ ε. We say that the ring k is *active with index m* if ε_k = ε_*/m, and inactive if ε_k = 0.

**Lemma 11.** Let φ > 0 be a solution in 𝔻, v = log(φ/φ₀), |v| ≤ B. Then ∫_𝔻(1−|z|)|∇v|²dA ≤ 40B.
*Proof.* H = φ/φ₀ satisfies div(φ₀²∇H) = φ₀Δφ−φΔφ₀ = 0. So div(φ₀²∇v) = −φ₀²|∇v|². Let 𝗆(ϱ) be the mean of v over |z| = ϱ. Since φ₀ is radial, integration over |z| < ϱ gives 2πϱφ₀(ϱ)²𝗆'(ϱ) = −∫_{|z|<ϱ}φ₀²|∇v|²dA. As ¾ ≤ φ₀ ≤ 5/4, −𝗆'(ϱ) ≥ (0.36/2π)∫_{|z|<ϱ}|∇v|²dA. Integrate over 0 < ϱ < 1 and use 𝗆(0)−𝗆(ϱ) ≤ 2B. ∎

*Whitney discs.* Let J_k = ⌊2π/s_k⌋ ≥ 5/s_k, θ_j = 2πj/J_k, and
 z_{k,j}(ζ) = e^{iθ_j}(1−s_k(1+ζ)), ζ ∈ B := {|ζ| < 1/3}, 1 ≤ j ≤ J_k.
The discs z_{k,j}(B) have radius s_k/3, are pairwise disjoint and lie in R_k. For a function v on 𝔻 let v̂ = v∘z_{k,j} and e_{k,j}² = ∫_B|∇v̂|²dA = ∫_{z_{k,j}(B)}|∇v|²dA. Since 1−|z| ≥ s_k/2 on these discs, Lemma 11 gives Σ_ks_kΣ_je_{k,j}² ≤ 80B, hence
 Σ_{k≥1} ⨍_j e_{k,j}² ≤ 16B, ⨍_j = mean over 1 ≤ j ≤ J_k. **(12)**

**Lemma 12.** There is an absolute constant C₈ such that for v = log(φ/φ₀) as in Lemma 11 osc_{|ζ|≤1/4}v̂ ≤ C₈e_{k,j} for all k, j.
*Proof.* Ĥ = H∘z_{k,j} > 0 solves div(φ̂²∇Ĥ) = 0 in B with φ̂ = φ₀∘z_{k,j}, and φ̂ is bounded in C²(B), uniformly in k, j, and in the choice of the ε_k. By Harnack's inequality Ĥ is comparable with Ĥ(0) for |ζ| ≤ 0.3. So ‖∇Ĥ‖_{L²(|ζ|<0.3)} ≤ CĤ(0)e_{k,j}, and by interior estimates (for Ĥ minus its mean) |∇Ĥ| ≤ CĤ(0)e_{k,j} for |ζ| ≤ ¼. ∎

## IV.2 The local structures

If the ring k has the index m, then φ₀(z_{k,j}(ζ)) = φ̂^{(k)}(ζ) := 1+(ε_*/m)κ((1−|1−s_k(1+ζ)|)/s_k), which does not depend on j. For k → ∞ (m fixed) it converges in C^∞(B̄) to φ̂_m(ζ) := 1+(ε_*/m)κ(1+Re ζ). A solution F gives F̂ = F∘z_{k,j} with ΔF̂+q̂^{(k)}F̂ = 0, q̂^{(k)} = −Δφ̂^{(k)}/φ̂^{(k)} → q̂_m := −Δφ̂_m/φ̂_m. The function φ̂_m is not constant in D := {|ζ| < ¼}, because κ'(1) ≠ 0.
Let 𝓗'_m be the set of the m-qc homeomorphisms ĥ of B onto plane domains with ĥ(0) = 0, |ĥ(1/6)| = 1, and
 (∗) |Dĥ| ≤ m a.e. in D, or |D(ĥ^{−1})| ≤ m a.e. in ĥ(D).

**Lemma 13.** For every m ∈ ℕ there are a compact set 𝖪_m ⊂ D with B∖𝖪_m connected, a solution F̂_m of ΔF̂+q̂_mF̂ = 0 near 𝖪_m, η_m ∈ (0,1) and k_m ∈ ℕ such that
(i) there are no φ̂ ∈ C(D̄), F̂ ∈ C(𝖪_m), ĥ ∈ 𝓗'_m, c ∈ ℝ with |log(φ̂/φ̂_m)−c| ≤ 2η_m in D, |F̂−F̂_m| ≤ 2η_m on 𝖪_m, for which (F̂/φ̂)∘ĥ^{−1} is harmonic in the interior of ĥ(𝖪_m);
(ii) if k ≥ k_m and the ring k has the index m, then |log(φ̂^{(k)}/φ̂_m)| ≤ η_m in D, and there is a solution F̂_{m,k} of ΔF̂+q̂^{(k)}F̂ = 0 near 𝖪_m with |F̂_{m,k}−F̂_m| ≤ η_m on 𝖪_m.
*Proof.* Apply Theorem 1' in the disc B instead of 𝔻 (scale by the factor 3) with φ̂_m, D and the constants K = L = m. It gives 𝖪_m and F̂_m such that for no ĥ ∈ 𝓗'_m the function (F̂_m/φ̂_m)∘ĥ^{−1} is harmonic in the interior of ĥ(𝖪_m). If (i) were false for η_m = 1/i, i = 1, 2, …, with φ̂_i, F̂_i, ĥ_i, c_i, then we may replace φ̂_i by e^{−c_i}φ̂_i, and a subsequence of the ĥ_i converges to some ĥ ∈ 𝓗'_m (compactness of normalized qc maps; (∗) passes to the limit as in Step 4 of I.4). So (F̂_m/φ̂_m)∘ĥ^{−1} is harmonic, a contradiction. (ii) The first statement is clear. For the second one let N be a neighbourhood of 𝖪_m in which F̂_m is a bounded solution, and let w_k solve Δw+q̂^{(k)}w = (q̂_m−q̂^{(k)})F̂_m1_N in B, w = 0 on ∂B (|q̂^{(k)}| is small, so this is possible); w_k → 0 uniformly as k → ∞. Let F̂_{m,k} = F̂_m+w_k. ∎

## IV.3 The potential is fixed, and F is constructed

Choose N_m ≥ 16C₈²m/η_m². *For (a):* let the active rings with index m = 1, 2, 3, … form consecutive finite blocks 𝔅₁, 𝔅₂, …, where 𝔅_m consists of N_m rings k ≥ k_m and all rings of 𝔅_m lie before those of 𝔅_{m+1}; the other rings are inactive. Then ε_k → 0, so φ₀ → 1 and (1−|z|²)²q → 0 at the circle. *For (b):* only the block 𝔅_m with one index m = m(K,L,C), chosen in IV.5, is active; then q ∈ C_c^∞(𝔻).

**Lemma 14.** There is a solution F of ΔF+qF = 0 in 𝔻 such that |F(z_{k,j}(ζ))−F̂_m(ζ)| ≤ 2η_m for ζ ∈ 𝖪_m, for all active rings k (m the index of k) and all j.
*Proof.* Let k(1) < k(2) < … be the active rings, m(i) the index of k(i), and T_i = {|z| ≤ 1−s_{k(i)}/3}; T_i contains the rings k(1),…,k(i) and does not meet R_{k(i+1)}, because 2s_{k+1} = s_k/8. We find solutions G₁, G₂, … in 𝔻 with
 |G_i| ≤ 2^{−i−1}min_{i'<i}η_{m(i')} on T_{i−1}, |G₁+…+G_i−F̂_{m(i),k(i)}∘z_{k(i),j}^{−1}| ≤ ½η_{m(i)} on z_{k(i),j}(𝖪_{m(i)}) for all j.
Suppose that G₁,…,G_{i−1} are constructed. The compact set T_{i−1}∪⋃_jz_{k(i),j}(𝖪_{m(i)}) has a connected complement in 𝔻 (T₀ = ∅). The function which is 0 near T_{i−1} and F̂_{m(i),k(i)}∘z_{k(i),j}^{−1}−(G₁+…+G_{i−1}) near z_{k(i),j}(𝖪_{m(i)}) solves the equation there. So G_i exists by the theorem of Lax and Malgrange. [Here q is smooth in 𝔻 but not up to the circle. The direct proof in Section 6, Step 3 of the audited file applies to every disc r𝔻̄, r < 1: solutions near a compact set with connected complement are limits of solutions near r𝔻̄, and solutions near r_i𝔻̄ are limits of solutions near r_{i+1}𝔻̄. With r_i ↑ 1 and a telescoping sum one gets solutions in 𝔻.] F = ΣG_i converges locally uniformly in 𝔻, and on z_{k(i),j}(𝖪_{m(i)}) it differs from F̂_{m(i),k(i)}∘z_{k(i),j}^{−1} by at most ½η_{m(i)}+Σ_{i'>i}2^{−i'−1}η_{m(i)} ≤ η_{m(i)}. Now use Lemma 13(ii). ∎

## IV.4 Squares with bounded stretch

**Lemma 15.** For K, L ≥ 1 there are S = S(K,L) ≥ 1 and c₆ = c₆(K,L) > 0 with the following property. Let h be a K-qc homeomorphism of 𝔻 onto 𝔻, h(0) = 0, and let |Dh| ≤ L a.e. in 𝔻 or |D(h^{−1})| ≤ L a.e. in 𝔻. Put ρ_{k,j} = |h(z_{k,j}(1/6))−h(z_{k,j}(0))|. Then for every k ≥ 1 at least c₆J_k of the indices j satisfy s_k/S ≤ ρ_{k,j} ≤ Ss_k.
*Proof.* Extend h by reflection to a K-qc homeomorphism of ℂ that fixes 0 and ∞. It is quasisymmetric with a distortion function that depends on K only. Let I_{k,j} be the arc of 𝕋 with centre e^{iθ_j} and half-length 2s_k. The points z_{k,j}(0), z_{k,j}(1/6) and the points of I_{k,j} have mutual distances ≤ Cs_k, and |z_{k,j}(0)−z_{k,j}(1/6)| = s_k/6, |z_{k,j}(0)−e^{iθ_j}| = s_k. So ρ_{k,j} is comparable with diam h(I_{k,j}), with constants depending on K. The arcs I_{k,j}, 1 ≤ j ≤ J_k, cover 𝕋 at least once and at most 5 times, and h maps 𝕋 homeomorphically onto 𝕋. Hence C_K^{−1} ≤ Σ_jρ_{k,j} ≤ C_K.
If |Dh| ≤ L, then ρ_{k,j} ≤ Ls_k, and C_K^{−1} ≤ Ls_k·#{j: ρ_{k,j} ≥ s_k/S}+J_ks_k/S with J_ks_k ≤ 7; for S = 14C_K (and S ≥ L) this gives #{…} ≥ (2C_KLs_k)^{−1} ≥ c₆J_k. If |D(h^{−1})| ≤ L, then h^{−1} is L-Lipschitz in the convex set 𝔻, so ρ_{k,j} ≥ s_k/(6L), and #{j: ρ_{k,j} > Ss_k} ≤ C_K/(Ss_k) ≤ ½J_k for S ≥ C_K; take also S ≥ 6L. ∎

## IV.5 End of the proof of Theorem 4

(a) Let φ be a solution with 0 < inf φ ≤ sup φ < ∞ and suppose that there is a K-qc homeomorphism h of 𝔻 onto 𝔻, for some K < ∞, with F = φ(U∘h), U harmonic, and with |Dh| ≤ L or |D(h^{−1})| ≤ L a.e. in 𝔻, for some L < ∞. We may assume h(0) = 0 (compose h with an automorphism τ of 𝔻, and U with τ^{−1}; this changes L by a finite factor) and that K, L ≥ 1. Let v = log(φ/φ₀) and B = sup|v| < ∞, and let S, c₆ be given by Lemma 15. Choose m ≥ max(K,LS) so large that B/m < c₆. By (12) there is a ring k ∈ 𝔅_m with ⨍_je_{k,j}² ≤ 16B/N_m ≤ Bη_m²/(C₈²m). So C₈e_{k,j} > η_m holds for at most (B/m)J_k < c₆J_k of the indices j. By Lemma 15 there is an index j with
 C₈e_{k,j} ≤ η_m and s_k/S ≤ ρ_{k,j} ≤ Ss_k.
Fix these k, j and put φ̂ = φ∘z_{k,j}, F̂ = F∘z_{k,j}, ĥ = (h∘z_{k,j}−h(z_{k,j}(0)))/ρ_{k,j} on B. Then ĥ is an m-qc embedding, ĥ(0) = 0, |ĥ(1/6)| = 1, and |Dĥ| ≤ Ls_k/ρ_{k,j} ≤ LS ≤ m, respectively |D(ĥ^{−1})| ≤ Lρ_{k,j}/s_k ≤ LS ≤ m a.e. So ĥ ∈ 𝓗'_m. (F̂/φ̂)∘ĥ^{−1} is harmonic in ĥ(B). By Lemma 12, |log(φ̂/φ̂^{(k)})−v̂(0)| = |v̂−v̂(0)| ≤ η_m in D, and with Lemma 13(ii) |log(φ̂/φ̂_m)−v̂(0)| ≤ 2η_m. By Lemma 14 |F̂−F̂_m| ≤ 2η_m on 𝖪_m. This contradicts Lemma 13(i).
*Bi-Lipschitz maps onto other domains.* If h is an L-bi-Lipschitz homeomorphism of 𝔻 onto a plane domain with F = φ(U∘h), then it is L²-qc, s_k/(6L) ≤ ρ_{k,j} ≤ Ls_k/6 for all k, j, and the same argument, with S = 6L and all indices j in place of Lemma 15, gives a contradiction.
(b) Let B = log C+1, let S, c₆ be given by Lemma 15 for (K,L), and choose the index m of the only active block 𝔅_m such that m ≥ max(K,LS) and B/m < c₆. For a solution φ with C^{−1} ≤ φ ≤ C we have |log(φ/φ₀)| ≤ B. The rest of the argument is the same. ∎

*Remarks.* (1) The bound sup φ < ∞ and inf φ > 0 is essential for Lemma 11: for φ = φ₀H with H like a Poisson kernel, |∇log H|(1−|z|) does not tend to 0 anywhere. (2) What is needed is Σ_kη_{(k)}² = ∞ along the rings, where η_{(k)} is the tolerance of the local structure for the amplitude ε_k. By the heuristics of Part VI η_{(k)} ≈ exp(−C(L)/ε_k), so ε_k ≥ C'(L)/log k, that is (1−|z|)²|q| ≳ 1/loglog(1/(1−|z|)), would be the natural limit of the method; for bounded q, ε_k ≈ s_k². (3) (A1), (A2) of the sheet and Theorem 1 hold for every nonconstant φ₀; the new point here is only that the harmonic freedom of φ is exhausted near the circle. (4) *Conformally invariant form.* The proof shows also that the norms of dh and of dh^{−1} with respect to the hyperbolic metric of 𝔻 (in the source and in the image) are unbounded, for all φ and h as in (a). Then Lemma 15 is not needed: a K-qc homeomorphism of 𝔻 onto 𝔻 changes hyperbolic distances of size ≈ 1 by bounded factors, so ρ_{k,j} ≈ 1−|h(z_{k,j}(0))|² for all k, j. In this form everything is conformally invariant, and 𝔻 may be replaced by any simply connected domain Ω ≠ ℂ, with sup|q|/(hyperbolic density)² ≤ ε. (5) *Conjectural criterion.* For radial q with amplitudes ε_k at the scales s_k = 2^{−4k} I expect: there is one F against all φ with two-sided bounds, for all L, if and only if Σ_kexp(−C/ε_k) = ∞ for every C. If the sum is finite for some C, one can choose H with |∇log H|(1−|z|) ≥ exp(−C'/ε_k) on all rings (a lacunary series), and the obstruction of Theorem 4 disappears. Bounded q are far on the good side. (6) *Weaker assumptions on φ, bi-Lipschitz h.* Let the index of the active rings be a sequence in which every m ∈ ℕ occurs infinitely often, with k ≥ k_m for every ring k of index m (then ‖q‖_* ≤ ε, but (1−|z|²)²q does not tend to 0). Then the F of Lemma 14 excludes all bi-Lipschitz h (onto any plane domain) for **every positive solution φ for which φ/φ₀ has a finite positive nontangential limit at one point e^{iθ} of the circle**. Proof: if h is L-bi-Lipschitz, fix m ≥ 6L², consider the rings k → ∞ with the index m and the discs z_{k,j}(B) nearest to e^{iθ}; there osc v̂ → 0, so osc v̂ ≤ η_m for some k, all ρ_{k,j}/s_k lie in [1/(6L),L/6], and the contradiction is the same as above; Lemmas 11, 12, 15 are not needed. By Fatou's theorem (for the operator div(φ₀²∇·), whose harmonic measure at 0 is the normalized arc length, because φ₀ is radial) this covers all positive solutions φ that are bounded from above or bounded away from 0 (a bounded H > 0 has a positive limit on a set of positive measure, because H(0) is the mean of the limits). (7) *Independence of Theorem 1 for bi-Lipschitz maps.* For the statements on bi-Lipschitz h, Theorem 1' in Lemma 13 can be replaced by the local form of (A1), which is proved in `../bilipschitz-factorization-2/constructor_A.md`, Section 9, Steps 1–4 (audited): there is a solution near a closed Jordan domain 𝖪 ⊂ D for which no L-bi-Lipschitz map of 𝖪 works. So this part of Theorem 4 rests only on audited results and on Sections IV.1–IV.3, IV.5.

---

# Part V. Two complements: large potentials, and the map of the source with φ chosen after F

## V.1 Large potentials: one explicit F against all φ, for every L

**Theorem 5.** For every L < ∞ there is N₀ such that for N ≥ N₀ and q ≡ −N² the single solution F(x+iy) = sinh(Nx) of ΔF+qF = 0 has the following property: for no positive solution φ of Δφ+qφ = 0 in 𝔻 there is an L-bi-Lipschitz homeomorphism h of ½𝔻 onto a plane domain for which (F/φ)∘h^{-1} is harmonic.
So if q may have any size, a function C(‖q‖) as in the question must tend to ∞ as ‖q‖ → ∞, also if φ is chosen after F and no bounds for φ are required. This says nothing about small ‖q‖, the case of the source.

*Proof.* Suppose that this is false for some L. Then there are N_i → ∞, positive solutions φ_i, and L-bi-Lipschitz maps h_i. Let φ̂_i(z) = φ_i(z/N_i)/φ_i(0) in N_i𝔻 and ĥ_i(z) = N_i(h_i(z/N_i)−h_i(0)) in ½N_i𝔻. Then Δφ̂_i = φ̂_i, ĥ_i is L-bi-Lipschitz, and (sinh x/φ̂_i)∘ĥ_i^{-1} is harmonic. By Harnack's inequality and by equicontinuity there is a limit (φ,h): φ > 0, Δφ = φ in ℝ², h an L-bi-Lipschitz homeomorphism of ℝ² onto ℝ², and U = u∘h^{-1}, u = sinh x/φ, is harmonic in ℝ².
*U is affine.* Let γ = h({x = 0}) and D = h({x > 0}). U > 0 in D, U < 0 in ℝ²∖D̄, U = 0 on γ. γ∪{∞} is a quasicircle, so the conformal map Y: ℍ → D with Y(∞) = ∞ extends to a quasiconformal map of the plane, and |Y(z)| ≥ c|z|^κ for large |z|, with some κ > 0. The positive harmonic function U∘Y vanishes on ℝ, so U∘Y = cy, and U(w) = c·Im Y^{-1}(w) ≤ C(1+|w|)^{1/κ} in D. The same holds for −U in the other domain. So U is a harmonic polynomial, of degree d ≥ 1. Outside a large disc its zero set consists of 2d arcs that tend to ∞. It is equal to γ, which has two ends. So d = 1.
*Consequence.* γ is a straight line and |U(w)| = c₀dist(w,γ), c₀ > 0. Since h is L-bi-Lipschitz, L^{-1}|x| ≤ dist(h(z),γ) ≤ L|x| for z = x+iy. So c₀|x|/L ≤ |sinh x|/φ ≤ c₀L|x|, that is, with S(x) = sinh|x|/|x| (S(0) = 1),
 (c₀L)^{-1}S(x) ≤ φ(x,y) ≤ (L/c₀)S(x) for all (x,y) ∈ ℝ².
Let φ_R(x,y) = R^{-1}∫₀^Rφ(x,y+t)dt. These functions satisfy the same bounds and Δφ_R = φ_R, and ∂_yφ_R → 0 locally uniformly as R → ∞. A limit Φ of a subsequence depends on x only, Φ'' = Φ, so Φ = ae^x+be^{−x}. As S(x)e^{−|x|} → 0 for |x| → ∞, the upper bound gives a = b = 0. But Φ(0) ≥ (c₀L)^{-1} > 0, a contradiction. ∎

## V.2 The map of the source: φ chosen after F does not help

For a positive solution φ and u = F/φ (not constant) let h_φ: 𝔻 → 𝔻 be the map of the source: the homeomorphism of 𝔻 onto 𝔻 with h_φ(0) = 0 and (h_φ)_z̄ = μ_φ·(h_φ)_z, μ_φ = m_φ·conj(u_z)/u_z, m_φ = (1−φ²)/(1+φ²) (unique up to a rotation).

**Theorem 6.** Let q ∈ C^∞(𝔻̄) be real, q ≢ 0 in ½𝔻, 1 < C, L < ∞. There is **one** solution F of ΔF+qF = 0 in 𝔻 such that for every solution φ with C^{−1} ≤ φ ≤ C in 𝔻
 ess sup_{½𝔻}|Dh_φ| > L and ess sup_{h_φ(½𝔻)}|D(h_φ^{-1})| > L.
(On the sheet, Part B (1), (5), F depends on φ. The constant factor in φ matters here, because m_φ depends on it; all normalizations are included.)

*Proof.* 𝒫_C = {φ: C^{−1} ≤ φ ≤ C} is compact, and no φ ∈ 𝒫_C is ≡ 1 in ½𝔻, because q ≢ 0 there. So there are different points z₁,…,z_J ∈ ½𝔻 and c₁ > 0 with max_j|m_φ(z_j)| ≥ 2c₁ for all φ ∈ 𝒫_C. Choose for every j two different points z_j^{0}, z_j^{1} so close to z_j that, whenever |m_φ(z_j)| ≥ 2c₁, |m_φ(z_j^{0})| and |m_φ(z_j^{1})| are ≥ c₁ and m_φ has the same sign at both points; all 2J points are different. |μ_φ| ≤ k := (C²−1)/(C²+1), and h_φ is K-qc with K = (1+k)/(1−k).

*The solution F.* Let z₀ be one of the points z_j^{ν}, ϖ = νπ/2. Let 0 < s₁ < s₂ and η > 0 be small, A = {s₁ < |z−z₀| < s₂, |arg(z−z₀)| < π−η}, H = Re(e^{iϖ}log(z−z₀)) in A. Let w solve Δw+qw = −qH1_A in D(z₀,2s₂), w = 0 on the boundary. ‖H1_A‖_{L⁴} ≤ 1 for small s₂, so |w|+|∇w| ≤ C₁. H+w solves ΔF+qF = 0 in A. Let A' ⊂ A be the closed set defined by 2s₁, s₂/2, 2η in place of s₁, s₂, η. The complement of the union of the sets A' of all places is connected. By the theorem of Lax and Malgrange there is a solution F in 𝔻 which differs from H+w by at most 1 in C¹(A') at every place. So in A', with s = |z−z₀|: |F| ≤ C₁log(1/s), 2F_z = e^{iϖ}(z−z₀)^{−1}+O(1), and for **every** φ ∈ 𝒫_C and u = F/φ
 2u_z = φ^{−1}(2F_z−2F∂_zlog φ) = φ^{−1}e^{iϖ}(z−z₀)^{−1}(1+O(s log(1/s))), m_φ(z) = m_φ(z₀)+O(s),
 μ_φ(z) = β·(z−z₀)/conj(z−z₀) + O(s log(1/s)), β = m_φ(z₀)e^{−2iϖ} = (−1)^ν m_φ(z₀), **(13)**
with constants that do not depend on φ, s₁, s₂, η.

*Growth.* Let ℓ_φ(s) = max_{|z−z₀|=s}|h_φ(z)−h_φ(z₀)|/s. **Claim.** There are T, s₂, η, depending only on c₁, C, q, z₀, such that for all s₁ < s₂, all φ ∈ 𝒫_C with |m_φ(z₀)| ≥ c₁, and all s with s₁e^{4T} ≤ s ≤ s₂e^{−4T}
 ℓ_φ(se^{−T}) ≥ 2ℓ_φ(se^T) if β < 0, ℓ_φ(se^{−T}) ≤ ½ℓ_φ(se^T) if β > 0.
*Proof of the claim.* Let T be fixed (chosen below) and suppose that the claim fails for s₂ = η = 1/i, i = 1, 2, …, with φ_i, s^{(i)}, β_i. The maps ĥ_i(w) = (h_{φ_i}(z₀+s^{(i)}w)−h_{φ_i}(z₀))/ρ_i, |ĥ_i(1)| = 1, are K-qc embeddings of discs with radii → ∞. For a subsequence they converge locally uniformly to a K-qc homeomorphism ĥ of ℂ, ĥ(0) = 0, and β_i → β, c₁ ≤ |β| ≤ k. By (13) their Beltrami coefficients converge to βw/w̄ a.e. in {e^{−3T} < |w| < e^{3T}}, so ĥ has this coefficient there (convergence theorem for Beltrami coefficients, Lehto–Virtanen, Ch. IV, §5). The map R(w) = w|w|^{2κ}, κ = β/(1−β), is a homeomorphism of ℂ with R_w̄ = β(w/w̄)R_w. So ĥ = 𝖦∘R with a homeomorphism 𝖦 of ℂ, 𝖦(0) = 0, which is conformal in {e^{−3pT} < |ζ| < e^{3pT}}, p = 1+2κ = (1+β)/(1−β) > 0. The function 𝗀(ξ) = log 𝖦(e^ξ) − ξ is holomorphic and 2πi-periodic in |Re ξ| < 3pT; 𝖦 is quasiconformal, so |𝖦(ζ')| ≤ C₃|𝖦(ζ)| for |ζ|/2 ≤ |ζ'| ≤ 2|ζ|, and Koebe's theorem gives |ζ𝖦'(ζ)/𝖦(ζ)| ≤ C₄, that is |𝗀'| ≤ C₄+1, for |Re ξ| ≤ 3pT−1. The mean of 𝗀 over a period does not depend on Re ξ. So 𝗀 = const + 𝗀₁, where the Laurent series of 𝗀₁ (in e^ξ) has no constant term and |𝗀₁| ≤ C₅ for |Re ξ| ≤ 3pT−1; hence |𝗀₁| ≤ C₆e^{−pT} for |Re ξ| ≤ pT. So |ĥ(w)| = c|w|^{1+2κ}(1+O(e^{−pT})) for e^{−T} ≤ |w| ≤ e^T, and the quotient of max_{|w|=e^{−T}}|ĥ(w)|/|w| and max_{|w|=e^T}|ĥ(w)|/|w| is e^{−4κT}(1+O(e^{−pT})). Here |κ| ≥ c(c₁,k) and p ≥ (1−k)/(1+k). So for T large, depending on c₁ and k only, this quotient is ≥ 3 if β < 0 and ≤ ⅓ if β > 0. This contradicts the choice of the φ_i. ∎(claim)

*End of the proof.* Fix T, s₂, η for all places. By Mori's theorem there is C₂ = C₂(K,s₂,T) with C₂^{−1} ≤ ℓ_φ(s) ≤ C₂ for s₂e^{−7T} ≤ s ≤ s₂. Iterating the claim from s₂ down to s₁, we find at every place a number s ≥ s₁ with ℓ_φ(s) ≥ C₂^{−1}2^{n} if β < 0, ℓ_φ(s) ≤ C₂2^{−n} if β > 0, n ≥ (2T)^{−1}log(s₂/s₁) − 10. Choose s₁ so small that C₂^{−1}2^n > L. This fixes F. Let φ ∈ 𝒫_C. Choose j with |m_φ(z_j)| ≥ 2c₁. For one of the two points z₀ = z_j^{0}, z_j^{1} we have β < 0, for the other one β > 0. In the first case |h_φ(z)−h_φ(z₀)| > L|z−z₀| for some z, so |Dh_φ| > L on a set of positive measure. In the second case let w be a point of h_φ({|z−z₀| = s}) with the least distance from h_φ(z₀). The segment from h_φ(z₀) to w lies in the closure of h_φ(D(z₀,s)), and |w−h_φ(z₀)| ≤ ℓ_φ(s)s < s/L, whereas |h_φ^{-1}(w)−z₀| = s. So |D(h_φ^{-1})| > L on a set of positive measure. ∎

*Meaning.* Near z₀ the function u looks like Re(e^{iϖ}log(z−z₀)) for all φ at the same time, because the gradient is large there. So this obstruction is robust in φ. It concerns only the canonical map; other maps h (with a different free amplitude, Part B (2) of the sheet) avoid it, since φ is almost constant near z₀. A positive answer for φ chosen after F therefore needs maps h that are different from the ones of the source.

---

# Part VI. What remains of the main question: one F against all φ, arbitrary L, for potentials with small ‖q‖_∞ (obstruction report; heuristic unless marked)

### VI.1 What the source allows
* v1 of the source (p. 31): "a positive function φ, 0 < C^{-1}(ε) ≤ φ ≤ C(ε)", after "for any solution F"; ‖q‖ ≤ ε. The published text: "a positive function φ". The sheet's restatement: φ > 0 solves the same equation.
* *q cannot be used to make φ (almost) unique.* If φ is a positive solution with C^{−1} < inf φ ≤ sup φ < C, then so is φ(1+εw) for every bounded solution w of div(φ²∇w) = 0 and small ε. So ∇log φ(z₀) fills an open set for every z₀, and at finitely many points it can be prescribed independently (Runge). [proved] A strongly oscillating q with |q| ≤ ε₀ changes ∇log φ at the scale s only by O(ε₀s). Uniqueness occurs for solutions in the whole plane, for q close to the first eigenvalue together with a *sharp* constant in the bounds for φ, or for ‖q‖ → ∞. None of this is allowed by a bound C(‖q‖) that may be chosen large. So the reduction to "φ given before F" is not possible.

### VI.2 The mechanism of (A1) and Theorem 1 as a barycentre argument
Let X = log|f|, f = 2u_z, and T = angle of the complex gradient relative to ∂G (harmonic in G, lifted). For an L-bi-Lipschitz h: X₁∘h = X+O(log L), and T₁∘h = T where u is locally constant along ∂G (T ∈ π/2+πℤ). (A1) works because the boundary values (X,T) lie near *one line* X = −M(T−θ₀)+O(C), M large: then every probability measure on these values with barycentre X = O(1) has the barycentre T = θ₀+O(C/M). So ∂G must contain *plateaus* (T = π/2, |f| ≈ e^{−cM}) and *out-pieces* (T = −π/2, |f| ≈ e^{+cM}), both with harmonic measure ≥ c from inside. For a place of size δ the deficit of the flux is ≈ δ|a|, a = ∇log φ, so M ≥ C(L)/(δ|a|) is needed.

### VI.3 Why these structures cannot serve all φ
For u_a = F/φ_a the complex gradient is f−α, α = āF (leading order). The out-pieces are the same for all a; the plateaus are the places with |f−α| ≤ e^{−cM}.
(1) *Disjoint places.* A place serves an e^{−cM}-neighbourhood of one a; there are ≤ δ^{−2} disjoint places of size δ and M ≥ C(L)/δ. So the measure of the set of all a that are excluded is ≤ C sup_δδ^{−2}e^{−cC(L)/δ}, which tends to 0 as L → ∞.
(2) *Overlapping places: winding numbers.* Along Brownian paths in the domain, f is a planar Brownian motion w_t. On an out-piece one needs A_α+arg(f−α) = −π/2 for the lifted direction A_α of ∂G_α. For two values α, α' and one path from a common interior point to a common out-piece the two lifted directions agree up to O(1): two curves that join this boundary point to ∞ outside of the two domains do not cross the path, so they have almost the same winding. Hence w_t must have almost the same winding number around α and α' when it reaches |w| = R = e^{cM}. For a planar Brownian motion this has probability O(1/M). By the pigeonhole principle the cores of the domains G_α of more than N₀ separated values α have no common point, and (1) applies again. [Constructor A found a second counting argument, with the Green functions of the G_α and the number of visits of w_t to small discs.]
(3) *Consequence:* a covering map f that omits a net of values has plateaus for all α of the net at the same time, but the wrong winding numbers on the out-pieces. So "universal" functions of this kind do not work.

### VI.4 Other mechanisms that were examined
* *Boundary of 𝔻.* Near ∂𝔻 the boundary is smooth on both sides (no log ϕ'), a flux ε can be moved at the cost O(ε/|F|), and near boundary zeros of the complex gradient it is enough to shift the zero by ε times its own scale. No obstruction. [fails]
* *Zero sets.* On {F = 0} all φ are equivalent, |∇(F/φ)| = |∇F|/φ. But if ∂G is (mostly) a zero set, then the macroscopic u vanishes and there is no deficit; plateaus at the level 0 near a macroscopic boundary value u₀(x) ≠ 0 force critical points between them, and then the macroscopic flux can be changed at no cost. [fails]
* *Large gradients only* (|f| ≥ R at most boundary points, so that all α look alike): the boundary values (X,T) do not lie near a line. [fails]
* *Baire category.* This gives Theorem 3, but not all φ: the set of good φ for given F and L is closed, and a residual argument can never show that it is empty.
* *Diffusion model of the opponent* (dp = p Re(κdZ) for the change of the boundary parameter, dm = −Im(κ·conj(F+im)dZ) for the mismatch, holomorphic martingales log f, log ϕ' with coefficients x, b): the opponent loses only if x and b keep the fixed ratio of (A1) for a long time; for f−α and f−α' this cannot happen simultaneously once |f−α| ≲ |α−α'|. Constructor A has an explicit winning strategy in this model for generic a.

### VI.5 Conclusion
For small ‖q‖_∞ I expect that for every F a good positive solution φ exists (chosen generically after F), with a constant C(‖q‖) that satisfies C(t) ≥ 1+ct log(1/t) by Theorem 2, and that this order is sharp. The set of good φ is then large in measure and, for generic F (and h on all of 𝔻), small in category (Theorem 3). For potentials that are only small in the scale-invariant norm the answer is negative (Theorem 4), because there bounded φ have no freedom left near the circle; for bounded q the amplitude of φ₀ at the scale s is ≈ s², while the harmonic factor H contributes ≈ s, so the unknown part of ∇log φ dominates at all small scales.
*Smallest missing statement on the negative side:* a function f, holomorphic in 𝔻, such that for every α in a disc the linear problem 4Re ∂_z(V_z̄(f−α)) = ρ, |ρ| ≤ |f−α|, has no solution with strain ≤ C. By VI.3 it cannot be built from the structures known so far.

---

# Ledger, credits, points to attack, sheet text

## Claims ledger

| Item | Tag | Depends on |
|---|---|---|
| Lemma 1 (structures, both signs) | proved | Lemma 2 of `../bilipschitz-factorization-2/blind_reconstruction_A.md` (audited), reflection g → −g |
| Lemma 2 (univalence) | proved | Lemma 3 of the same file |
| Lemma 3 (angle at the boundary for K-qc maps) | proved | Carathéodory, Herglotz, compactness of K-qc maps |
| Lemma 4, Proposition 1 (one-sided comparison) | proved | Mori, Radó, maximum principle |
| Lemma 5 (mismatch on a definite scale) | proved | compactness of 𝓗_K, Rademacher in one variable |
| Theorem 1, Theorem 1', Corollaries 1, 2 | proved | all of the above, theorem of Lax and Malgrange |
| Lemma 6, Lemma 7 (dual functions with explicit scales) | proved | constructor_A of the second folder, Section 3 (audited), here with explicit frequencies |
| Lemma 8, Lemma 9 (inequality for bi-Lipschitz maps) | proved | rigidity theorem of Friesecke, James and Müller |
| Lemma 10, Theorem 2 | proved | Harnack, Lax–Malgrange |
| Lemma 8', Theorem 2' | proved | (1+κ)-qc maps are Cκ-close to affine maps on every disc |
| Theorem 3 (a), (b) | proved | Theorem 1', Kuratowski–Ulam |
| Lemma 11 (energy of log(φ/φ₀)), (12) | proved | φ₀ radial |
| Lemmas 12–15, Theorem 4 (a), (b) | proved | Theorem 1', Lax–Malgrange, quasisymmetry |
| Theorem 5 | proved | Harnack, quasicircles, Herglotz |
| Theorem 6 | proved | Lax–Malgrange, compactness of K-qc maps, convergence of Beltrami coefficients |
| Part VI | heuristic (except the first two items of VI.1) | – |
| One F against all φ, arbitrary L; φ not a solution | open | – |

No numerics were used.

## Points that a hostile reader should attack first
1. Proposition 1: only one of the two inequalities between |∇U| and |∇u| is used on ∂Q^i; the other one at the single macroscopic point iy_*. Order of the choices: (K,ε') → η, 𝒞, η₂, C₁, ω₀, y_*, η₃, C₂; polygon G, ρ; then r₁, r₀, S, Λ₀ = LS; then M, (g,b); then δ → 0.
2. Lemma 5(b): the lower bound r₀ for the scale is uniform in h₀; without it Λ₀ would not be finite (a K-qc map need not be differentiable along the sides of G).
3. V₀∘h₀ is Lipschitz by quasiconformality alone (|∇(V∘h)| ≤ K|∇(U∘h)|).
4. Lemma 3 for K-qc maps: normalization of the blow-up in the image.
5. Theorem 2: the rotation of Dh at the smallest scale s₀r, log(1/s₀) ≤ CΛ⁵, enters only quadratically (Lemma 9); the term e₁ψ_z costs Ae^{2Λ}Λ⁶r², which is harmless because of e^{2Λ} ≤ A^{−1/32}.
6. Lemma 10: positive solutions φ with rapidly growing gradient (the levels m).
7. Theorem 3: density of the complement of 𝒢_{K,L}; the places lie near ∂𝔻.
8. Theorem 4: Lemma 11 (energy), the order of the choices m → (𝖪_m,F̂_m,η_m,k_m) → N_m → blocks → F, and Lemma 15 (a positive fraction of the squares of a ring has bounded stretch). The structure of ring k is built for the limit profile φ̂_m; the tolerance η_m takes care of the difference.
9. Theorem 6: the order of the choices c₁ → T → s₂, η → s₁, and the uniformity in φ of (13).

## Literature and credit
* Question and factorization: Nazarov, Polterovich, Sodin, Amer. J. Math. 127 (2005), Section 7.1, Lemmas 3.3 and 3.4; see also Alessandrini, Magnanini (1994).
* The structures g, b and the comparison through T₁+M^{−1}log|∇U| are from the blind reconstruction in the second folder; the dual functions with Riesz products are from constructor A of the second folder. New here: the one-sided version (only one inequality on the boundary, mirror structure, finite scale r₀, K-qc maps instead of bi-Lipschitz maps), the quantitative version with M ≈ log(1/|λ|) against all positive solutions, the category theorem, and the observation that the harmonic freedom of a bounded φ is exhausted near the circle (Theorem 4). Lemma 11 is the standard energy estimate for bounded solutions; for harmonic functions it is the Littlewood–Paley identity.
* Classical tools: Becker's criterion; Koebe, Carathéodory, Radó, Mori theorems; compactness of quasiconformal maps (Lehto, Virtanen, Ch. II); rigidity theorem [FJM] G. Friesecke, R. D. James, S. Müller, Comm. Pure Appl. Math. 55 (2002), 1461–1506, Theorem 3.1; approximation theorem of P. Lax (1956) and B. Malgrange (1956); theorem of Kuratowski and Ulam (Fund. Math. 19 (1932), 247–251).
* Novelty: Theorems 1–6 are new as far as I can tell. The literature searches of the earlier passes (6 and 22 December 2026) found no paper that studies bi-Lipschitz or one-sided versions of this factorization. Two web searches of 29 December 2026 for this text gave the same result. They showed the papers that use the factorization with the quasiconformal map (Logunov, Malinnikova, Nadirashvili, Nazarov, Invent. Math. 241 (2025); Le Balc'h, Souza, Anal. PDE 19 (2026)) and a new preprint on a neighbouring question, I. Kukavica, Q. Xu, *The sharp logarithmic loss in vanishing order for real planar Schrödinger equations*, arXiv:2611.33801 (November 2026): for *large* potentials the loss √log M that comes from the quasiconformal map in the method of Logunov et al. is sharp. It does not treat small potentials, bi-Lipschitz maps or the factorization itself. Papers on Lipschitz properties of harmonic quasiconformal maps (Kalaj, Saksman and others) concern maps with a bounded Laplacian and are not related to the statements here.

## Proposed sheet text (LaTeX)

```latex
\textbf{Our progress (third pass):} \emph{audit pending.}
\begin{theorem*}[A5: one-sided bounds, $\varphi$ given before $F$]
Let $\varphi>0$ be a solution of $\Delta\varphi+q\varphi=0$ in $\mathbb D$ that is not constant in $\frac12\mathbb D$, and let $K,L<\infty$. There is a solution $F$ of $\Delta F+qF=0$ in $\mathbb D$ such that every
$K$-quasiconformal homeomorphism $h$ of $\mathbb D$ onto $\mathbb D$ with $h(0)=0$ and $F=\varphi\,(U\circ h)$, $U$ harmonic, satisfies $\|dh\|_{L^\infty(\frac12\mathbb D)}>L$ and $\|dh^{-1}\|_{L^\infty(h(\frac12\mathbb D))}>L$.
In particular the Jacobian of $h$ is not bounded by a constant that is independent of $F$.
\end{theorem*}
\begin{theorem*}[A6: $\varphi$ chosen after $F$, small bounded potentials]
Let $q_0\in C^\infty(\overline{\mathbb D})$, $q_0\not\equiv0$ in $\frac12\mathbb D$. There are $c,\lambda_0>0$ such that for $0<|\lambda|\le\lambda_0$ there is one solution $F$ of $\Delta F+\lambda q_0F=0$ in $\mathbb D$ with the
following property: for every positive solution $\varphi$ in $\mathbb D$ and every homeomorphism $h$ of $\frac12\mathbb D$ for which $(F/\varphi)\circ h^{-1}$ is harmonic, $h$ is not $\bigl(1+c|\lambda|\log\frac1{|\lambda|}\bigr)$-bi-Lipschitz.
\end{theorem*}
\begin{theorem*}[A7: $\varphi$ chosen after $F$, scale-invariant smallness]
For every $\varepsilon>0$ there are a real radial $q\in C^\infty(\mathbb D)$ with $(1-|z|^2)^2|q|\le\varepsilon$ in $\mathbb D$ and $(1-|z|^2)^2q\to0$ at the circle, a solution $\varphi_0$ with $|\varphi_0-1|\le\varepsilon$, and one solution $F$ of $\Delta F+qF=0$
in $\mathbb D$ such that for every solution $\varphi$ with $0<\inf\varphi\le\sup\varphi<\infty$ and every quasiconformal homeomorphism $h$ of $\mathbb D$ onto $\mathbb D$ with $F=\varphi\,(U\circ h)$, $U$ harmonic, both $dh$ and $dh^{-1}$ are unbounded in $\mathbb D$.
If $K,L,C$ are given, one can take $q\in C_c^\infty(\mathbb D)$ and one $F$ that excludes all $\varphi$ with $C^{-1}\le\varphi\le C$ and all $K$-quasiconformal $h$, $h(0)=0$, with $\|dh\|_\infty\le L$ or $\|dh^{-1}\|_\infty\le L$.
\end{theorem*}
\begin{theorem*}[A8: Baire category]
Let $\mathcal P$ be the compact set of the positive solutions with $\varphi(0)=1$. For all $F$ in a dense $G_\delta$ subset of the space of solutions in $\mathbb D$ there is a dense $G_\delta$ set $\mathcal P(F)\subset\mathcal P$ such that for
$\varphi\in\mathcal P(F)$ no quasiconformal $h$ with $F=\varphi\,(U\circ h)$ on $\mathbb D$ has a bounded $dh$ or a bounded $dh^{-1}$.
\end{theorem*}
\noindent (A5) answers the question on one-sided bounds in the negative if $\varphi$ is given before $F$, in particular for the function $\varphi$ of \cite[Lemma~3.3]{NPS}. For $\varphi$ chosen after $F$, (A7) gives a negative answer, for all constants at the same time, if
$\|q\|=\max|q|$ is replaced by the conformally invariant norm $\sup(1-|z|^2)^2|q|$ or by $\sup|\varphi_0-1|$, the quantity that controls the quasiconformal constant of the map of \cite{NPS}. For the potentials of the source, $\max_{\mathbb D}|q|\le\varepsilon_0$, the question
stays open; (A6) shows that a function $C(\|q\|)$ as in the question satisfies $C(t)\ge1+ct\log\frac1t$ for small $t$ (also for each of the two one-sided bounds, if $h$ is $(1+C\|q\|)$-quasiconformal), and it contains (A3).
Two complements: for $q\equiv-N^2$ and $F=\sinh(Nx)$ no positive solution $\varphi$ admits an $L$-bi-Lipschitz $h$ if $N\ge N_0(L)$; and one $F$ defeats the maps $h_\varphi$ of the source for all $\varphi$ with $C^{-1}\le\varphi\le C$.
\emph{Idea of} (A7): $\varphi_0$ oscillates at all scales near the circle, and every other $\varphi$ is $\varphi_0H$ with a bounded $\log H$, whose energy $\int(1-|z|)|\nabla\log H|^2$ is finite; so near the circle most Whitney squares see $\varphi\approx{\rm const}\cdot\varphi_0$, for every $\varphi$, and there $F$ has the structure of (A1) for $\varphi_0$.
\emph{Still open:} one $F$ against all $\varphi$, for small $\max|q|$ and an arbitrary constant $L$; we expect that a good $\varphi$ exists.
```
