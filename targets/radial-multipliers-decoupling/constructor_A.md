Curated by Paata Ivanisvili

# constructor_A: radial Fourier multipliers in the decoupling range (problem N157)

Target folder `targets/radial-multipliers-decoupling`. Started 22:27 PT, December 21, 2026. Version and end time: see `MAIN_READY.txt`.

**Status: PROVED.** For d ≥ 3 and 1 < p < 2(d+1)/(d+3) I prove the characterization of radial L^p multipliers supported in an annulus and, with Theorem G, of all bounded radial L^p multipliers. Theorem G (d ≥ 2) says that the annulus inequality at one exponent p₂ implies the full characterization for all 1 < p < p₂. For d ≥ 4 the core inequality (sums of translated spherical measures) is proved with arbitrary coefficients. The only deep input is the ℓ² decoupling theorem for the cone of Bourgain and Demeter (published). Nothing in the proof depends on an unrefereed text.
*Not claimed:* anything for 2(d+1)/(d+3) ≤ p < 2d/(d+1), d ≥ 3; the annulus inequality for d = 2; arbitrary coefficients for d = 3.

**Credit.** The architecture of the proof of Theorem D is due to X. Lai, *Radial Fourier multipliers on a fixed annulus*, Hexagon preprint 2612.04130v2 (hexagonmath.org, not arXiv), 19 December 2026: the iteration of a density decomposition in coordinates adapted to angular caps, the choice of the scales D ≪ X ≪ Z, the level-dependent choice of U, and for d = 3 the counting arguments of Section 7. That preprint covers 1 < p < 2d/(d+1) for product coefficients, but it imports two estimates from unrefereed manuscripts. Here both are replaced by [BD], which restricts the range. The density idea is due to Heo, Nazarov and Seeger. Theorem G is their Section 7 with a new input. Everything taken from the preprint is proved below. Section 13 lists what is different.

---

## 0. Claims

**Conventions.** f̂(ξ) = ∫f(x)e(−⟨x,ξ⟩)dx, e(x) = e^{2πix}. T_m f = F⁻¹[m f̂] for Schwartz f; ‖T_m‖_{p→p} is the best constant in ‖T_m f‖_p ≤ C‖f‖_p for Schwartz f (possibly ∞). σ_r is the surface measure of {|x| = r} (mass |S^{d−1}|r^{d−1}).

(Ann_p): for a fixed annulus {a ≤ |ξ| ≤ b}, 0 < a < b < ∞, there is A with ‖K∗f‖_p ≤ A‖K‖_p‖f‖_p for all radial K ∈ L^p(ℝ^d) with supp K̂ ⊂ {a ≤ |ξ| ≤ b} and all Schwartz f.

(Char_p): for every Schwartz η ≢ 0 there is C with C⁻¹ sup_{t>0} t^{d/p}‖T_m[η(t·)]‖_p ≤ ‖T_m‖_{p→p} ≤ C sup_{t>0} t^{d/p}‖T_m[η(t·)]‖_p for all bounded measurable radial m.

> **Theorem U.** Let d ≥ 3 and 1 < p < 2(d+1)/(d+3). Then (Ann_p) holds for every annulus. So for radial bounded m supported in a fixed annulus, T_m is bounded on L^p iff F⁻¹m ∈ L^p, with equivalent norms. Moreover (Char_p) holds.
>
> **Theorem G.** Let d ≥ 2 and 1 < p₂ < 2d/(d+1). If (Ann_{p₂}) holds for one annulus, then (Char_p) holds for every 1 < p < p₂.
>
> **Theorem D (discrete inequality).** Let d ≥ 3, 1 < p < 2(d+1)/(d+3), χ ∈ C_c^∞((0,∞)), s = (d−1)/2. For P = (y,r) ∈ ℝ^d×[1,∞) let F_P be the function with F̂_P(ξ) = r^s|ξ|^{−s}χ(|ξ|)e(−⟨y,ξ⟩−r|ξ|). There is C = C(d,p,χ) such that ‖Σ_{P∈𝒫}c_P F_P‖_p^p ≤ C Σ_{P∈𝒫}Γ(P)^p r_P^{d−1}, whenever |c_P| ≤ Γ(P) and
> (I) d ≥ 4 and 𝒫 ⊂ ℝ^d×[1,∞) is any finite 1-separated set, Γ: 𝒫 → [0,∞) arbitrary; or
> (II) d = 3, 𝒫 = 𝒴×ℛ with 𝒴 ⊂ ℝ³, ℛ ⊂ [1,∞) finite and 1-separated, and Γ(y,r) = g(y)h(r), g, h ≥ 0.
>
> **Theorem S.** Let d ≥ 4, 1 ≤ p < 2(d+1)/(d+3), and let ψ be a radial Schwartz function with ∂^γψ̂(0) = 0 for |γ| < d. Then ‖∫₁^∞∫h(y,r)(ψ∗σ_r)(·−y)dy dr‖_p ≤ C(∫₁^∞∫|h(y,r)|^p dy r^{d−1}dr)^{1/p} for all measurable h with finite right side. In particular Hypothesis Sph(p,d) of [HNS2] holds.

**Claim ledger.** Theorem D [proved, Sections 1–8]; (Ann_p) in Theorem U [proved, Section 9]; Theorem S [proved, Section 9]; Theorem G [proved, Section 10]; (Char_p) in Theorem U [proved, Section 11]; consequences for N160, N159(b), N219 when d ≥ 4 [proved modulo the quoted published theorems of [HNS], [HNS2], Section 12]. Numerical checks in `code_A/` [numerical, not used].

---

## 1. Notation and the published theorem

**1.1 Notation.** Except in Section 10, d ≥ 3. S = S^{d−1} with surface measure dω, s = (d−1)/2 ≥ 1,

q = 2(d+1)/(d−1), p_* = q′ = 2(d+1)/(d+3), α_* = (d−1)/(d+1), κ = 1/(q−2) = (d−1)/4.

One checks directly:

(1.1) 2d/q−(d−1) = −α_*; (d−1)(1/2−1/q) = α_*; 1/q = α_*/2; (d−1)/p_* = s+α_*; (2−p_*)κ = p_*−1; 1 < p_* < 2d/(d+1).

A *parameter* is a point P = (y,r) ∈ ℝ^d×ℝ; e₀ = (0,1); π_ω(P) = r+⟨y,ω⟩ for ω ∈ S. So π_ω(P+xe₀) = π_ω(P)+x and |π_ω(P)| ≤ 2|P|. If P, P′ are parameters, Δy, Δr denote the components of P−P′. A set is *1-separated* if distinct points have distance ≥ 1; then a ball or cube of size R ≥ 1 in ℝ^{d+1} contains at most CR^{d+1} of its points. *Dyadic* numbers are 2^ν, ν ∈ ℤ. 𝒟_Z is the set of half open dyadic cubes of ℝ^{d+1} of side Z. lg(x) = log(2+x). #E is the cardinality.
C denotes constants that may change from line to line and depend only on d, on the fixed cutoff functions and on parameters that are displayed or declared; A ≲ B means A ≤ CB. For functions b on S, ‖b‖_{C^J} is defined with a fixed finite atlas.

**1.2 The published theorem.** [BD, Theorem 1.2] (Ann. of Math. 182 (2015), 351–389; read in arXiv:1403.5335v3): let C^{n−1} = {(ξ,|ξ|): ξ ∈ ℝ^{n−1}, 1 ≤ |ξ|² ≤ 2} and let 𝒫_δ be the partition of its δ-neighbourhood 𝒩_δ associated with a partition of the sphere of directions into δ^{1/2}-caps. If supp f̂ ⊂ 𝒩_δ and p ≥ 2n/(n−2), then ‖f‖_p ≤ C_ε δ^{−(n−2)/4+n/(2p)−ε}(Σ_{θ∈𝒫_δ}‖f_θ‖_p²)^{1/2}, f_θ the Fourier restriction of f to θ.
We use it with n = d+1 and p = q = 2n/(n−2), the critical exponent. There the exponent of δ is −ε.

**Sectors.** For D ≥ 1, θ ∈ S, K ≥ 1 put Σ_D(θ;K) = {(ξ,ρ) ∈ ℝ^d×ℝ: K⁻¹ ≤ |ξ| ≤ K, |ξ/|ξ|−θ| ≤ K/D, |ρ−|ξ|| ≤ K/D²}.

**Lemma 1.1.** For ε > 0, K ≥ 1 there is C = C(d,ε,K) such that the following holds. Let 1 ≤ D₀ ≤ D, let Θ ⊂ S be finite and D⁻¹-separated, and suppose that Θ ⊂ {|θ−θ₀| ≤ K/D₀} for some θ₀ ∈ S. If f_θ ∈ 𝒮(ℝ^{d+1}) has Fourier support in Σ_D(θ;K) for θ ∈ Θ, then

‖Σ_{θ∈Θ}f_θ‖_q ≤ C(D/D₀)^ε(Σ_{θ∈Θ}‖f_θ‖_q²)^{1/2}.

(If D₀ is bounded by a constant depending on K, d, the restriction on Θ can be dropped after enlarging C.)

*Proof.* If D/D₀ ≤ C(K,d), then #Θ ≤ C and Cauchy–Schwarz suffices. So let D/D₀ be large.

*Case 1: D₀ ≤ C(K,d).* We must prove the bound with CD^ε. Choose finitely many radial ζ_i ∈ C_c^∞(ℝ^d∖{0}) with Σζ_i = 1 on K⁻¹ ≤ |ξ| ≤ K, each supported in an annulus {λ_i ≤ |ξ| ≤ 1.2λ_i}. The multipliers ζ_i(ξ) are bounded on L^q. Hence we may assume that all supports lie over {λ ≤ |ξ| ≤ 1.2λ}, and by a dilation that λ = 1.1 (K is replaced by a constant depending on K). Put δ = (K₁/D)², K₁ = K₁(K,d) large; then all supports lie in 𝒩_δ. There are I = I(d) partitions of S into caps of diameter comparable to δ^{1/2} such that each cap {|ω−θ| ≤ K/D} is contained in a cell of at least one of them. (In a chart take the grids of cubes of side ℓ = cδ^{1/2} shifted by the vectors of (ℓ/3){0,1,2}^{d−1}. In each coordinate an interval of length ≤ ℓ/5 contains a grid point of at most one of the three shifts. Finitely many charts suffice, after splitting Θ accordingly.) Assign to each θ one such partition i(θ) and the cell. For fixed i let f^{(i)} = Σ_{i(θ)=i}f_θ. Its Fourier restriction to the piece over a cell is the sum of those f_θ which are assigned to this cell, exactly, and these are at most C. The theorem gives ‖f^{(i)}‖_q ≤ C_ε δ^{−ε}(Σ_{cells}‖Σ_{θ→cell}f_θ‖_q²)^{1/2} ≤ C D^{2ε}(Σ‖f_θ‖_q²)^{1/2}. Sum over i.

*Case 2: D₀ ≥ C(K,d).* Write ξ = ξ₁θ₀+ξ′, ξ′ ⊥ θ₀, and u = ρ+ξ₁, w = ρ−ξ₁. Let 𝒜 be the linear map (u,w,ξ′) ↦ (u, D₀²w, D₀ξ′) of ℝ^{d+1}, and let g_θ be defined by ĝ_θ = f̂_θ∘𝒜⁻¹. Then ‖Σg_θ‖_q/‖Σf_θ‖_q = ‖g_θ‖_q/‖f_θ‖_q = |det 𝒜|^{1−1/q}. It suffices to show that ĝ_θ is supported in Σ_{D/D₀}(θ̃;K′), where the points θ̃ are c(D₀/D)-separated and K′, c depend on K, d; then Case 1 applies (after splitting into O(1) families that are (D₀/D)-separated).
Let (ξ,ρ) ∈ Σ_D(θ;K), ξ = tω. Then |ω−θ₀| ≤ 2K/D₀ and ρ = t+O(D⁻²). A null vector t(ω,1) has u = t(1+ω₁), w = t(1−ω₁), ξ′ = tω′. Its image is tϱ(ω̃,1), where with V = D₀ω′ and x = V/(1+ω₁) we have, from D₀²(1−ω₁) = |V|²/(1+ω₁),

ϱ = (1+ω₁)(1+|x|²)/2, ω̃′ = 2x/(1+|x|²), ω̃₁ = (1−|x|²)/(1+|x|²).

So ω̃ is the inverse stereographic image of x. As |V| ≤ 2K and ω₁ = (1−|V|²/D₀²)^{1/2}, the map V ↦ x is bi-Lipschitz and ϱ ∈ [1/2, C]. Hence |ω̃(ω)−ω̃(θ)| is comparable to D₀|ω−θ|. The deviation ρ−t = O(D⁻²) changes the image by O((D₀/D)²). So the image of (ξ,ρ) is tϱ(ω̃,1)+O((D₀/D)²), which lies in Σ_{D/D₀}(ω̃(θ);K′). ∎

---

## 2. Half-wave packets

**2.1 Stationary phase.**

**Lemma 2.1.** Let d ≥ 2, b ∈ C^∞(S), ν ∈ S, λ ≥ 1. Then ∫_S b(ω)e(λ⟨ν,ω⟩)dω = e(λ)β₊(λ)+e(−λ)β₋(λ), where β_± depend linearly on b, and for every j ≥ 0, with J = J(j,d),

(2.1) |∂_λ^jβ_±(λ)| ≤ Cλ^{−s−j}‖b‖_{C^J}, |∂_λ^j(β_±(λ)−c_±λ^{−s}b(±ν))| ≤ Cλ^{−s−1−j}‖b‖_{C^J}, c_± = e^{∓πis/2}.

*Proof.* Take a smooth partition of unity 1 = ϑ₊+ϑ₋+ϑ₀ on S, a rotate of a fixed one, with ϑ_± supported in ±⟨ν,ω⟩ > 1/3 and ϑ₀ in |⟨ν,ω⟩| < 1/2. On supp ϑ₊ use the coordinates u ∈ ν^⊥, ω = (1−|u|²/2)ν+(1−|u|²/4)^{1/2}u. Indeed |ω|² = (1−|u|²/2)²+(1−|u|²/4)|u|² = 1 and ⟨ν,ω⟩ = 1−|u|²/2. The Jacobian J₀ is smooth, J₀(0) = 1. With b̃ = ϑ₊bJ₀ and the Fourier transform of a Gaussian,

∫ϑ₊b e(λ⟨ν,ω⟩)dω = e(λ)∫b̃(u)e(−λ|u|²/2)du = e(λ)(iλ)^{−s}∫F[b̃](ζ)e(|ζ|²/(2λ))dζ.

Now ∫F[b̃] = b̃(0) = b(ν), and for λ ≥ 1, |∂_λ^j(e(|ζ|²/(2λ))−1)| ≤ Cλ^{−1−j}(1+|ζ|)^{2j+2}. This gives (2.1) for this part. The part near −ν is the same with −λ. On supp ϑ₀ the gradient of ω ↦ ⟨ν,ω⟩ has length (1−⟨ν,ω⟩²)^{1/2} ≥ 1/2. After division by e(λ) each λ-derivative produces a bounded factor, and integration by parts gives O(λ^{−M}‖b‖_{C^M}) for every M. We add this term to β₊. ∎

For b = 1 we write B(v) = ∫_S e(vω₁)dω. Since B is smooth, a cutoff on 1 ≤ v ≤ 2 gives for all v ≥ 0

(2.2) B(v) = e(v)β₊⁰(v)+e(−v)β₋⁰(v), β_±⁰ ∈ C^∞([0,∞)), |∂^jβ_±⁰(v)| ≤ C_j(1+v)^{−s−j}.

**2.2 The packets.** Fix 0 < c₀ < C₀ and χ ∈ C_c^∞((c₀,C₀)), and let φ(t) = ∫χ(ρ)e(ρt)dρ, a Schwartz function on ℝ with φ̂ = χ. For P = (y,r), r > 0, F_P is given by F̂_P(ρω) = r^sρ^{−s}χ(ρ)e(−ρπ_ω(P)), ρ > 0, ω ∈ S.

**Lemma 2.2.** For r ≥ 1 and every N, |F_P(x)| ≤ C_N(1+||x−y|−r|)^{−N}. Hence ‖F_P‖₁ ≤ Cr^{d−1}, and ∫_{||x−y|−r| ≥ A}|F_P|dx ≤ C_NA^{−N}r^{d−1} for A ≥ 1.

*Proof.* Let R = |x−y|. As −s+(d−1) = s, F_P(x) = r^s∫ρ^sχ(ρ)e(−ρr)B(ρR)dρ. Insert (2.2). The two terms have phases ρ(±R−r) and amplitudes ρ^sχ(ρ)β_±⁰(ρR), whose ρ-derivatives are ≤ C_j(1+R)^{−s}. Integration by parts gives |F_P(x)| ≤ C_{N′}r^s(1+R)^{−s}(1+|R−r|)^{−N′}. If R ≥ r/2 then r^s(1+R)^{−s} ≤ 2^s. If R < r/2 then r ≤ 2|R−r|. Take N′ = N+s+d+1. The other assertions follow by integration in polar coordinates about y. ∎

**2.3 An isometry.** For G ∈ L²(S×ℝ) let Ĝ(ω,ρ) = ∫G(ω,t)e(−ρt)dt. We say that G has frequencies in I ⊂ ℝ if Ĝ(ω,ρ) = 0 for ρ ∉ I. If G has frequencies in [c₀/8, 8C₀], let 𝒱G ∈ L²(ℝ^d) be defined by (𝒱G)^(ρω) = ρ^{−s}Ĝ(ω,ρ). Since ρ^{−2s}ρ^{d−1} = 1, Plancherel's theorem gives

(2.3) ‖𝒱G‖_{L²(ℝ^d)} = ‖G‖_{L²(S×ℝ)} (measure dω dt), (2.4) F_P = r^s𝒱[φ(t−π_ω(P))].

So all L² questions about sums of F_P can be treated on S×ℝ, without any error term.

**Lemma 2.3 (scalar products).** For every N there are J₁ = J₁(d,N), M = M(d,N) such that the following holds. For l = 1, 2 let G_l(ω,t) = g_l(ω,t−π_ω(P_l)), where g_l has frequencies in [c₀/8,8C₀] and |∂_ω^γg_l(ω,t)| ≤ 𝔇^{|γ|}(1+|t|)^{−M} for |γ| ≤ J₁, with 𝔇 ≥ 1. Then, with P₁−P₂ = (Δy,Δr),

|∫∫G₁Ḡ₂ dω dt| ≤ C𝔇^{J₁}(1+|P₁−P₂|)^{−s}(1+||Δy|−|Δr||)^{−N}.

*Proof.* By Plancherel in t the integral is ∫∫b_ρ(ω)e(−ρ(Δr+⟨Δy,ω⟩))dω dρ, where b_ρ = ĝ₁(·,ρ)·conj ĝ₂(·,ρ) vanishes for ρ ∉ [c₀/8,8C₀] and ‖∂_ρ^jb_ρ‖_{C^{J}} ≤ C𝔇^{J} for j ≤ N+s+2 and J ≤ J₁ (M large). Let R = |Δy|. If R ≤ 8/c₀, we include e(−ρ⟨Δy,ω⟩) in the amplitude and integrate by parts in ρ: the bound is C(1+|Δr|)^{−N−s}, which suffices. If R > 8/c₀, then λ = ρR ≥ 1 and Lemma 2.1 with ν = −Δy/R gives Σ_±∫e(ρ(±R−Δr))β_±[b_ρ](ρR)dρ. By (2.1) the ρ-derivatives of β_±[b_ρ](ρR) of order j ≤ N′ = N+⌈s⌉ are ≤ CR^{−s}𝔇^{J₁} for suitable J₁. Integration by parts gives the bound C𝔇^{J₁}R^{−s}(1+|R−|Δr||)^{−N′}, because |±R−Δr| ≥ |R−|Δr||. Finally 1+|P₁−P₂| ≤ CR(1+|R−|Δr||). ∎

**Lemma 2.4 (L¹ on S×ℝ controls L¹ on ℝ^d).** There are C₃, J, M depending only on d with the following property. Let Z ≥ 1, L ≥ Z^{C₃}, P₀ = (y₀,r₀), L/2 ≤ r₀ ≤ 4L, and G(ω,t) = Σ_{l=1}^N g_l(ω,t−π_ω(P_l)), where |P_l−P₀| ≤ Z, g_l has frequencies in [c₀/8,8C₀], and |∂_ω^γg_l(ω,t)| ≤ Z^{|γ|}(1+|t|)^{−M} for |γ| ≤ J. Then ‖𝒱G‖_{L¹(ℝ^d)} ≤ C L^s‖G‖_{L¹(S×ℝ)}+C L^{s−1/2}N.

*Proof.* We may take L large. Let G₀(ω,t) = G(ω,t+π_ω(P₀)) and b_ρ = Ĝ₀(·,ρ) = Σ_lĝ_l(·,ρ)e(−ρπ_ω(P_l−P₀)). Each derivative of b_ρ in ω or ρ costs at most a factor CZ: |∂_ω^γ∂_ρ^jb_ρ| ≤ CZ^{|γ|+j}N for |γ| ≤ J, j ≤ M−2. For σ > 0, ν ∈ S,

𝒱G(y₀+σν) = ∫ρ^se(−ρr₀)∫_S b_ρ(ω)e(ρσ⟨ν,ω⟩)dω dρ.

*σ ≤ L/4.* For each ω the phase ρ(σ⟨ν,ω⟩−r₀) has ρ-derivative of modulus ≥ L/4. d+2 integrations by parts in ρ give |𝒱G| ≤ C(Z/L)^{d+2}N. The integral over |x−y₀| ≤ L/4 is ≤ CL^{−2}Z^{d+2}N ≤ CN.
*σ > L/4.* Apply Lemma 2.1 with λ = ρσ ≥ 1. The term with e(−ρσ) has phase −ρ(σ+r₀); its amplitude ρ^sβ₋[b_ρ](ρσ) has ρ-derivatives of order j ≤ d+2 bounded by Cσ^{−s}Z^{C}N. Hence it is ≤ CZ^{C}Nσ^{−s}(σ+r₀)^{−d−2}, and its L¹ norm is ≤ CZ^{C}L^{−1}N. The term with e(ρσ) has phase ρ(σ−r₀). Its main part c₊(ρσ)^{−s}b_ρ(ν) contributes c₊σ^{−s}∫Ĝ₀(ν,ρ)e(ρ(σ−r₀))dρ = c₊σ^{−s}G₀(ν,σ−r₀). The remainder of the amplitude and its ρ-derivatives of order ≤ d+2 are ≤ Cσ^{−s−1}Z^{C}N by (2.1), so it contributes at most Cσ^{−s−1}Z^{C}N(1+|σ−r₀|)^{−d−2}, with L¹ norm ≤ CL^{d−1−s−1}Z^{C}N = CL^{s−1}Z^{C}N.
The main part has L¹ norm ≤ C∫_{L/4}^{8L}∫_S|G₀(ν,σ−r₀)|σ^{d−1−s}dν dσ + (σ ≥ 8L) ≤ CL^s‖G‖_{L¹(S×ℝ)}+CN, since |G₀(ν,t)| ≤ CN(1+|t|)^{−M} for |t| ≥ 4Z. If C₃ is large, all error terms are ≤ CL^{s−1/2}N. ∎

---

## 3. Local estimates in L^{p_*} from decoupling

**3.1 Coordinates of a cap.** Let D ≥ 10, θ ∈ S. For P = (y,r) put

L_{D,θ}(P) = (b,z,a) = (r+⟨y,θ⟩, (y−⟨y,θ⟩θ)/D, ⟨y,θ⟩/D²) ∈ ℝ×θ^⊥×ℝ ≅ ℝ^{d+1},

and for v ∈ θ^⊥ ≅ ℝ^{d−1}, |v| < D, put ω_θ(v) = θ(1−|v|²/D²)^{1/2}+v/D. Then

(3.1) π_{ω_θ(v)}(P) = b+⟨z,v⟩−aκ_D(v), κ_D(v) = D²(1−(1−|v|²/D²)^{1/2}).

∇κ_D(v) = v(1−|v|²/D²)^{−1/2}, and Hess κ_D ≥ I on |v| < D. On |v| ≤ 3 all derivatives of κ_D are bounded uniformly in D ≥ 10. The linear map L_{D,θ} satisfies |L_{D,θ}P| ≤ 2|P|, L_{D,θ}e₀ = e_b := (1,0,0), and dP = D^{d+1}db dz da. Moreover dω = D^{−(d−1)}J_D(v)dv with J_D smooth and bounded on |v| ≤ 3, uniformly in D. If |ω−θ| ≤ 2/D then ω = ω_θ(v) with |v| ≤ 2, and

(3.2) |π_ω(P)| ≤ C|L_{D,θ}P|, |π_ω(P)−π_θ(P)| ≤ 2|y|/D.

Let Θ_D be a maximal D⁻¹-separated subset of S, and {λ_{D,θ}}_{θ∈Θ_D} a smooth partition of unity on S with 0 ≤ λ_{D,θ} ≤ 1, supp λ_{D,θ} ⊂ {|ω−θ| ≤ 2/D} and derivatives of order j bounded by C_jD^j. The caps have bounded overlap, #Θ_D ≤ CD^{d−1}.

**3.2 One cap.** For g ∈ 𝒮(S×ℝ) (smooth, rapidly decreasing in t) let ℰg(P) = ∫_S g(ω,π_ω(P))dω.

**Lemma 3.1.** Let Z ≥ 100, τ ∈ S, and suppose that g has frequencies in [c₀/4,4C₀] and g(ω,·) = 0 for |ω−τ| > 2Z^{−1/2}. Then for every parameter P₀, ‖(1+|·−P₀|/Z)^{−2}ℰg‖_{L^q(ℝ^{d+1})} ≤ CZ^{−α_*/2}‖g‖_{L^q(S×ℝ)}.

*Proof.* Replacing g(ω,t) by g(ω,t+π_ω(P₀)) we may take P₀ = 0. Let D = Z^{1/2} and (b,z,a) = L_{D,τ}P. By (3.1), ℰg(P) = D^{−(d−1)}∫_{|v|≤2}J_D(v)g(ω_τ(v), b+⟨z,v⟩−aκ_D(v))dv. Fix a and put G(v,t) = J_D(v)g(ω_τ(v),t−aκ_D(v)). Then ℰg(P) = D^{−(d−1)}𝒯G(b,z), 𝒯G(b,z) = ∫_{|v|≤2}G(v,b+⟨z,v⟩)dv. Let φ₃ ∈ 𝒮(ℝ) have φ̂₃ = 1 on [c₀/4,4C₀] and compact support in (0,∞). Then G = φ₃∗_tG. The operator G ↦ 𝒯(φ₃∗_tG) is bounded from L^∞ to L^∞, trivially. It is bounded on L²: we have 𝒯(φ₃∗_tG)(b,z) = ∫∫φ̂₃(ρ)Ĝ(v,ρ)e(ρb+⟨z,ρv⟩)dv dρ, and with ζ = ρv this is an inverse Fourier transform in (ρ,ζ), so by Plancherel its square norm is ∫∫|φ̂₃(ρ)Ĝ(v,ρ)|²ρ^{−(d−1)}dv dρ ≤ C‖G‖₂². By interpolation ‖𝒯G‖_{L^q(db dz)} ≤ C‖G‖_{L^q(dv dt)} ≤ CD^{(d−1)/q}‖g‖_{L^q(S×ℝ)}, uniformly in a. Since |P| ≥ |⟨y,τ⟩| = |a|D² = |a|Z, the weight is ≤ (1+|a|)^{−2}, and ∫(1+|a|)^{−2q}da < ∞. With dP = D^{d+1}db dz da the total factor is D^{−(d−1)+(d−1)/q+(d+1)/q} = D^{−α_*} by (1.1). ∎

**3.3 Sums with masks.** We say that b: ℝ^{d+1} → ℂ is a *c₁-mask* if it is bounded and continuous, |b| ≤ 1, and its distributional Fourier transform is supported in {|ζ| ≤ c₁}. Given D ≥ 10 and c₁-masks b_θ, θ ∈ Θ_D, put

(3.3) m(P,ω) = Σ_{θ∈Θ_D}λ_{D,θ}(ω)b_θ(L_{D,θ}P).

**Lemma 3.2.** Let k ≥ 0. There is c₁ = c₁(k,c₀,C₀) ∈ (0,1) such that for every ε > 0 there is C_ε (depending also on k, d, χ) with the following property. Let 0 ≤ j ≤ k, 10 ≤ D₁ ≤ … ≤ D_j, and let m₁,…,m_j be of the form (3.3) with D = D₁,…,D_j and c₁-masks. Let Z ≥ 100, Z ≥ D_j², and let 𝒬 be a finite 1-separated set of parameters in a cube of side Z. Then for all a_P ∈ ℂ

‖Σ_{P∈𝒬}a_Pφ(t−π_ω(P))∏_{l=1}^jm_l(P+(t−π_ω(P))e₀,ω)‖_{L^{p_*}(S×ℝ)} ≤ C_εZ^ε(Σ_{P∈𝒬}|a_P|^{p_*})^{1/p_*}.

*Proof.* *Duality.* Let g ∈ 𝒮(S×ℝ), ‖g‖_{L^q} ≤ 1. Pair the sum with ḡ and substitute t = π_ω(P)+x. As π_ω(P)+x = π_ω(P+xe₀), the pairing is Σa_PV(P) with

V(P)‾ = ∫φ(x)‾ 𝒢(P+xe₀)dx, 𝒢(P) = ∫_S∏_l m_l(P,ω)‾ g(ω,π_ω(P))dω.

We must show Σ_{P∈𝒬}|V(P)|^q ≤ C_εZ^{ε}. Consider the frequency of 𝒢 in the variable r. A component of g(ω,·) with frequency ρ contributes to 𝒢 only frequencies in [ρ−kc₁,ρ+kc₁], because each mask shifts the r-frequency by at most c₁ (note that L_{D,θ}e₀ = e_b). The integral against φ(x)‾ keeps only the r-frequencies in supp χ ⊂ (c₀,C₀). So, if c₁ is small, we may replace g by φ₁∗_tg with φ̂₁ ∈ C_c^∞((c₀/2,2C₀)), φ̂₁ = 1 on [c₀−kc₁,C₀+kc₁], without changing V. So we assume that g has frequencies in [c₀/2,2C₀] and ‖g‖_q ≤ C.

*Sampling.* Let P₀ be the centre of the cube, and w ∈ 𝒮(ℝ^{d+1}) with |w| ≥ 1 on [−2,2]^{d+1} and supp ŵ ⊂ {|ζ| ≤ c₁} (dilate and multiply a function with small Fourier support that is ≠ 0 at 0). Put w_Z(P) = w((P−P₀)/Z), F = w_Z𝒢. By Hölder |V(P)|^q ≤ C∫|φ(x)||𝒢(P+xe₀)|^qdx. For |x| ≤ Z we have |w_Z(P+xe₀)| ≥ 1. For |x| > Z we use |𝒢| ≤ C sup_t∫|g(ω,t)|dω ≤ C‖g‖_q (reproduce g(ω,·) by φ₃) and the decay of φ. The latter part contributes at most C_NZ^{−N}Z^{d+1} to the sum over 𝒬. F has Fourier support in a fixed ball, so F = F∗Φ with a fixed Schwartz function Φ, and |F(X)|^q ≤ C∫|F(Y)|^q|Φ(X−Y)|dY. Since 𝒬 is 1-separated, Σ_{P∈𝒬}∫|φ(x)||F(P+xe₀)|^qdx ≤ C‖F‖_q^q. It remains to prove

(3.4) ‖F‖_{L^q(ℝ^{d+1})} ≤ C_εZ^ε‖g‖_{L^q(S×ℝ)}.

*Fourier supports.* For θ⃗ = (θ₁,…,θ_j) let λ_θ⃗ = ∏_lλ_{D_l,θ_l}. Then F = Σ_θ⃗(∏_l b_{l,θ_l}(L_{D_l,θ_l}P)‾)w_Zℰ(gλ_θ⃗). Only those θ⃗ occur for which there is ω with |ω−θ_l| ≤ 2/D_l for all l; then |θ_l−θ_i| ≤ 4/D_i for l ≥ i. The function ℰ(gλ_θ⃗) has frequencies (ρω,ρ), ρ ∈ [c₀/2,2C₀], ω ∈ supp λ_θ⃗. Since ⟨ζ,L_{D,θ}P⟩ = ζ_b(r+⟨y,θ⟩)+⟨ζ_z,y⟩/D+ζ_a⟨y,θ⟩/D² (ζ_z ⊥ θ), the l-th mask shifts the frequency by ((ζ_b+ζ_a/D_l²)θ_l+ζ_z/D_l, ζ_b) with |ζ| ≤ c₁, ζ_z ⊥ θ_l. The factor w_Z shifts by O(c₁/Z).
Fix i and consider the product of ℰ(gλ_θ⃗), w_Z and the masks with l ≥ i. Let (Ξ,T) be one of its frequencies. Then T = ρ+Σ_{l≥i}ζ_b^l+O(c₁/Z) ∈ [c₀/4,4C₀] if c₁ is small. We have ⟨ω,θ_i⟩ = 1−|ω−θ_i|²/2 = 1+O(D_i^{−2}), ⟨θ_l,θ_i⟩ = 1+O(D_i^{−2}), and ⟨ζ_z^l,θ_i⟩/D_l = ⟨ζ_z^l,θ_i−θ_l⟩/D_l = O(D_i^{−1}D_l^{−1}) = O(D_i^{−2}). Also D_l^{−2} ≤ D_i^{−2} and Z^{−1} ≤ D_i^{−2}. So ⟨Ξ,θ_i⟩ = T+O(D_i^{−2}). The component of Ξ orthogonal to θ_i is O(D_i^{−1}). Hence |Ξ| = T+O(D_i^{−2}) and |Ξ/|Ξ|−θ_i| = O(D_i^{−1}):

(3.5) all such frequencies lie in Σ_{D_i}(θ_i;K), K = K(k,c₀,C₀,d).

In the same way w_Zℰ(gλ_θ⃗λ_{Z^{1/2},τ}) has Fourier support in Σ_{Z^{1/2}}(τ;K).

*Decoupling.* We apply Lemma 1.1 in θ₁ to F = Σ_{θ₁}F_{θ₁}, where F_{θ₁} collects all terms with first index θ₁; (3.5) with i = 1 gives the supports. Since |b_{1,θ₁}| ≤ 1, the mask b_{1,θ₁}‾ can be removed from ‖F_{θ₁}‖_q. The remaining function is Σ_{θ₂}F_{θ₁,θ₂}, where only the masks with l ≥ 2 are present and only θ₂ with |θ₂−θ₁| ≤ 4/D₁ occur. By (3.5) with i = 2 and Lemma 1.1 with D₀ = D₁, D = D₂ we decouple it with constant C_ε(D₂/D₁)^ε, and remove b_{2,θ₂}. After j steps,

‖F‖_q ≤ C_εD_j^ε(Σ_θ⃗‖w_Zℰ(gλ_θ⃗)‖_q²)^{1/2} (D_j := 1 if j = 0).

Finally write ℰ(gλ_θ⃗) = Σ_{τ∈Θ_{Z^{1/2}}}ℰ(gλ_θ⃗λ_{Z^{1/2},τ}) and apply Lemma 1.1 once more, with D₀ = D_j, D = Z^{1/2} ≥ D_j. With Lemma 3.1,

‖F‖_q ≤ C_εZ^ε(Σ_{θ⃗,τ}‖w_Zℰ(gλ_θ⃗λ_{Z^{1/2},τ})‖_q²)^{1/2} ≤ C_εZ^εZ^{−α_*/2}(Σ_{θ⃗,τ}‖gλ_θ⃗λ_{Z^{1/2},τ}‖_q²)^{1/2}.

For each τ only C = C(k,d) tuples θ⃗ give a non-zero term, so at most CZ^{(d−1)/2} pairs (θ⃗,τ) occur. By Hölder's inequality and Σ_{θ⃗,τ}(λ_θ⃗λ_{Z^{1/2},τ})^q ≤ (Σ_{θ⃗,τ}λ_θ⃗λ_{Z^{1/2},τ})^q = 1, the last sum is ≤ CZ^{((d−1)/2)(1/2−1/q)}‖g‖_q = CZ^{α_*/2}‖g‖_q, by (1.1). This proves (3.4). ∎

**3.4 One dyadic range of radii.**

**Lemma 3.3.** Let L ≥ 1 and let 𝒬 ⊂ ℝ^d×[L,2L) be finite and 1-separated. Then for every ε > 0, ‖Σ_{P∈𝒬}a_PF_P‖_{p_*} ≤ C_εL^ε(L^{d−1}Σ_{P∈𝒬}|a_P|^{p_*})^{1/p_*}.

*Proof.* Let g ∈ 𝒮(ℝ^d), ‖g‖_q ≤ 1. By Plancherel ∫F_Pḡ = r^s·u(P)‾, u(y,r) = ∫|ξ|^{−s}χ(|ξ|)‾ĝ(ξ)e(⟨y,ξ⟩+r|ξ|)dξ. As r^s ≤ CL^s and (d−1)/p_* = s+α_*, it suffices to show (Σ_{P∈𝒬}|u(P)|^q)^{1/q} ≤ C_εL^{α_*+ε}. Take w₀ ∈ 𝒮(ℝ) with |w₀| ≥ 1 on [1,2] and supp ŵ₀ ⊂ [−1,1], and put u_L(y,r) = w₀(r/L)u(y,r). Its Fourier transform is supported within 1/L of the set {(ξ,|ξ|): |ξ| ∈ supp χ}, hence in a fixed ball. By sampling, as before, Σ_{P∈𝒬}|u(P)|^q ≤ C‖u_L‖_{L^q(ℝ^{d+1})}^q. For L ≤ 100 use the trivial bound below with a single cap. For L > 100 put D = L^{1/2} and u^τ for the function defined like u with the additional factor λ_{D,τ}(ξ/|ξ|). Then w₀(r/L)u^τ has Fourier support in Σ_D(τ;K). Lemma 1.1 gives ‖u_L‖_q ≤ C_εL^ε(Σ_τ‖w₀(r/L)u^τ‖_q²)^{1/2}. For fixed r, u^τ(·,r) is a convolution of g with a kernel of L¹ norm ≤ C(1+|r|/L)^C: remove the translation e(r⟨ξ,τ⟩); in the coordinates ξ = ξ₁τ+L^{−1/2}ζ the remaining phase is r(|ξ|−ξ₁) = (r/L)|ζ|²/(|ξ|+ξ₁), whose derivatives on the support of the cutoff are ≤ C|r|/L. The same bound holds with g replaced by g_τ, where ĝ_τ(ξ) = λ̃_τ(ξ/|ξ|)χ̃(|ξ|)ĝ(ξ) with slightly larger cutoffs λ̃_τ, χ̃ equal to one on the supports of λ_{D,τ}, χ. So ‖w₀(r/L)u^τ‖_q ≤ CL^{1/q}‖g_τ‖_q. Now (Σ_τ‖g_τ‖_q^q)^{1/q} ≤ C‖g‖_q for 2 ≤ q ≤ ∞, by interpolation between q = 2 (bounded overlap) and q = ∞. There are ≤ CL^{(d−1)/2} caps, so (Σ_τ‖g_τ‖_q²)^{1/2} ≤ CL^{((d−1)/2)(1/2−1/q)}‖g‖_q = CL^{α_*/2}‖g‖_q. The total power is 1/q+α_*/2 = α_*. ∎

---

## 4. A local decomposition

**4.1 Statement.** Fix k ≥ 1, 0 < ε < 1/4 and an integer B ≥ 10. Let c₁ be the constant of Lemma 3.2 for this k; we also require kc₁ ≤ c₀/8. Put A₀ = 10d. For a dyadic U ≥ 2 define Z₀ = 1 and

(4.1) D_i = (UZ_{i−1})^{A₀}, X_i = (UD_i)^B, T_i = X_i², Z_i = X_i⁴, 1 ≤ i ≤ k.

These are dyadic numbers, all of them powers of U with exponents bounded in terms of d, k, B, and Z_{i−1} ≪ D_i ≪ X_i ≪ T_i ≪ Z_i. For 1 ≤ E ≤ U put m_i = E^{−κ(1−(2/q)^i)}. Since κ(q−2) = 1,

(4.2) m₀ = 1, m_i = (m_{i−1}²/E)^{1/q}, 1 ≥ m_i ≥ E^{−κ} ≥ U^{−κ}.

**Proposition 4.1.** Let U, E be as above, let 𝒫₀ be a finite 1-separated set of N parameters, and |a_P| ≤ 1. There are functions A_P^{(i)}: S×ℝ → [0,1], P ∈ 𝒫₀, 0 ≤ i ≤ k, A_P^{(0)} = 1, such that with h_Q^{(i)}(ω,t) = Σ_{P∈𝒫₀∩Q}a_PA_P^{(i)}(ω,t)φ(t−π_ω(P)) the following holds.
(a) Σ_{Q∈𝒟_{Z_k}}‖h_Q^{(k)}‖_{L¹(S×ℝ)} ≤ CU^εm_kN.
(b) Σ_{Q∈𝒟_{X_i}}‖h_Q^{(i−1)}−h_Q^{(i)}‖²_{L²(S×ℝ)} ≤ CU^{3ε}EN for 1 ≤ i ≤ k.
(c) Ã_P^{(i)}(ω,x) := A_P^{(i)}(ω,π_ω(P)+x) satisfies |∂_ω^γ∂_x^jÃ_P^{(i)}| ≤ C_{γ,j}D_i^{|γ|} (D₀ := 1), and Ã_P^{(i)}(ω,·) has frequencies in [−ic₁,ic₁].
The constants depend on d, χ, k, ε, B (and γ, j) only.

**4.2 An oscillatory integral.** Let c₂-type constants be absorbed in C.

**Lemma 4.2.** There are J₀, M₀ depending on d such that the following holds for D ≥ 10. For l = 1, 2 let u_l(v,x) be functions on ℝ^{d−1}×ℝ which vanish for |v| > 5/2, have frequencies (in x) in [c₀/8,8C₀] and satisfy |∂_v^γu_l(v,x)| ≤ A_l(1+|x|)^{−M₀} for |γ| ≤ J₀. For ℓ = (b,z,a) put P_ℓ(v) = b+⟨z,v⟩−aκ_D(v). Then

|∫∫u₁(v,t−P_{ℓ₁}(v))u₂(v,t−P_{ℓ₂}(v))‾J_D(v)dt dv| ≤ CA₁A₂(1+|ℓ₁−ℓ₂|)^{−s}.

*Proof.* By Plancherel in t the integral equals ∫∫a(v,ρ)e(−ρP_ℓ(v))dv dρ, ℓ = ℓ₁−ℓ₂ = (b,z,a), with a(v,ρ) supported in |v| ≤ 5/2, ρ ∈ [c₀/8,8C₀] and with derivatives of order ≤ J₀ in v and ρ bounded by CA₁A₂. Let R = |ℓ|; we may assume R ≥ 1. Let K₁ ≥ 1 bound |κ_D|+|∇κ_D| on |v| ≤ 3, and c = 1/(100K₁).
*|a| ≤ cR, |z| ≥ R/10.* Then |∇_vP_ℓ| ≥ |z|−K₁|a| ≥ R/20, and the higher derivatives of P_ℓ are O(R). Repeated integration by parts in v gives O(R^{−M}).
*|a| ≤ cR, |z| < R/10.* Then |b| ≥ 4R/5, so |P_ℓ(v)| ≥ 4R/5−3R/10−R/100 ≥ R/3 for |v| ≤ 3. Integration by parts in ρ gives O(R^{−M}).
*|a| > cR.* The function κ_D is convex on |v| < D with Hess κ_D ≥ I, and ∇κ_D maps {|v| < D} onto ℝ^{d−1}. Let ∇κ_D(v₀) = z/a. Then |∇P_ℓ(v)| = |a||∇κ_D(v)−∇κ_D(v₀)| ≥ |a||v−v₀|. The part |v−v₀| ≤ 2|a|^{−1/2} has measure ≤ C|a|^{−s}. On |v−v₀| ≈ h with |a|^{−1/2} ≤ h ≤ 6 use a smooth dyadic cutoff; its derivatives cost h^{−1}, the gradient of the phase is ≥ c|a|h and its higher derivatives are O(|a|), so each integration by parts gains (|a|h²)^{−1}. This part is ≤ Ch^{d−1}(|a|h²)^{−M}. For M > s the sum over dyadic h is ≤ C|a|^{−s} ≤ CR^{−s}. If |v₀| > 6 only the integration by parts with h ≈ 1 or larger is needed. ∎

**4.3 Proof of Proposition 4.1.** We construct A^{(i)} by induction on i and prove (b)_i, (c)_i and

(I_i) Σ_{Q∈𝒟_{Z_i}}‖h_Q^{(i)}‖₁ ≤ C_ηU^ηm_iN for every η > 0.

(I₀) and (c)₀ are trivial. (I_k) with η = ε is (a). Let i ≥ 1 and suppose that A^{(i−1)} is constructed. We abbreviate D = D_i, X = X_i, T = T_i, Z = Z_{i−1}, m = m_{i−1}, A = E/m. So A ≥ 1. We write 𝔠 for the cubes in 𝒟_Z with 𝒫₀∩𝔠 ≠ ∅, choose a point P_𝔠 ∈ 𝒫₀∩𝔠 in each of them, and write h_𝔠 = h_𝔠^{(i−1)}. By (c)_{i−1} and kc₁ ≤ c₀/8 the functions h_𝔠 have frequencies in [c₀/2,2C₀].

*Step 1. Masses.* For θ ∈ Θ_D let h_{𝔠,θ}(v,x) = h_𝔠(ω_θ(v),π_{ω_θ(v)}(P_𝔠)+x), |v| ≤ 3. Explicitly

h_{𝔠,θ}(v,x) = Σ_{P∈𝔠}a_PÃ_P^{(i−1)}(ω_θ(v),x−w_P(v))φ(x−w_P(v)), w_P(v) = π_{ω_θ(v)}(P−P_𝔠).

Here |w_P| ≤ CZ, all v-derivatives of w_P of order ≥ 1 are O(Z/D), and |w_P(v)−w_P(0)| ≤ CZ/D ≤ 1. A v-derivative of Ã_P^{(i−1)}(ω_θ(v),·) costs O(D_{i−1}/D) = O(Z/D). Put for n ∈ ℤ

L_{𝔠,n,θ} = Σ_{P∈𝔠}(1+|n−π_θ(P−P_𝔠)|)^{−M₀}, α_{𝔠,n,θ} = ∫_{|v|≤3}∫_ℝ(1+|n−x|)^{−M₀}|h_{𝔠,θ}(v,x)|dx dv+(Z/D)L_{𝔠,n,θ}.

(i) Σ_{θ∈Θ_D}D^{−(d−1)}Σ_{𝔠,n}α_{𝔠,n,θ} ≤ C_ηU^ηmN. For the first term use dω ≈ D^{−(d−1)}dv, the bounded overlap of the caps and (I_{i−1}). For the second one use #Θ_D ≤ CD^{d−1} and Z/D ≤ U^{−A₀} ≤ U^{−κ} ≤ m.
(ii) For |v| ≤ 5/2, |x−n| ≤ 2 and |γ|+j ≤ J₀: |∂_v^γ∂_x^jh_{𝔠,θ}(v,x)| ≤ Cα_{𝔠,n,θ}. If |γ| ≥ 1, differentiate the sum: the result is ≤ C(Z/D)L_{𝔠,n,θ}. If γ = 0, reproduce h_{𝔠,θ}(v′,·) by convolution with a fixed Schwartz function whose transform is 1 on [c₀/2,2C₀]. So |∂_x^jh_{𝔠,θ}(v′,x)| ≤ C∫(1+|n−x′|)^{−M₀}|h_{𝔠,θ}(v′,x′)|dx′. Average this over |v′| ≤ 3, and use |∂_x^jh_{𝔠,θ}(v,x)−∂_x^jh_{𝔠,θ}(v′,x)| ≤ C(Z/D)L_{𝔠,n,θ}.

Let N₀ = ⌈C_dUZ⌉ with C_d so large that |w_P| ≤ N₀/4. Let ν_θ be the measure on ℝ^{d+1} with mass α_{𝔠,n,θ} at the point L_{D,θ}(P_𝔠+ne₀) = L_{D,θ}P_𝔠+ne_b, for all 𝔠 and all |n| ≤ N₀ (masses at equal points are added).

*Step 2. The cutoff.* Let H₀ be the least power of two ≥ 100U^ε. Call (𝔠,n), |n| ≤ N₀, *dense for θ* if its point lies in a ball 𝐁 of radius H, H₀ ≤ H ≤ T, with ν_θ(𝐁) > AH. Choose one such ball for each dense (𝔠,n), and from these finitely many balls select disjoint ones in the order of decreasing radius. We get disjoint balls 𝐁_j = 𝐁_{j,θ} of radius H_j ∈ [H₀,T] such that every dense point lies in ∪_j3𝐁_j, and

(4.3) Σ_jH_j ≤ A^{−1}ν_θ(ℝ^{d+1}).

If (𝔠,n) is not dense, every ball of radius H ∈ [H₀,T] that contains its point has mass ≤ AH.
Let β ∈ 𝒮(ℝ^{d+1}), β ≥ 0, ∫β = 1, supp β̂ ⊂ {|ζ| ≤ c₁} (a normalized |ϑ̌|², ϑ ∈ C_c^∞(|ζ| < c₁/2)). Put b_θ = β∗1_{∪_j5𝐁_j}. This is a c₁-mask with values in [0,1], and its derivatives of each order are bounded. Since β decreases rapidly and H₀ ≥ U^ε, for every K

(4.4) 1−b_θ ≤ C_KU^{−K} at distance ≤ 2 from ∪3𝐁_j, b_θ ≤ C_KU^{−K} off ∪_j6𝐁_j.

For P ∈ 𝒫₀∩𝔠 define μ_𝔠(ω,t) = Σ_{θ∈Θ_D}λ_{D,θ}(ω)b_θ(L_{D,θ}P_𝔠+(t−π_ω(P_𝔠))e_b) ∈ [0,1] and A_P^{(i)} = A_P^{(i−1)}μ_𝔠. Then

(4.5) h_Q^{(i)} = Σ_{𝔠⊂Q}μ_𝔠h_𝔠 for Q ∈ 𝒟_{Z′}, Z′ ≥ Z dyadic.

(c)_i holds: with t = π_ω(P)+x the argument of b_θ is L_{D,θ}P_𝔠+(x+π_ω(P−P_𝔠))e_b, whose ω-derivatives are O(Z) = O(D); the derivatives of λ_{D,θ} cost D; and the frequency in x of b_θ(…+xe_b) is in [−c₁,c₁].

*Step 3. The L² bound (b)_i.* Let Q ∈ 𝒟_X, N_Q = #(𝒫₀∩Q) ≤ CX^{d+1}, g_Q = h_Q^{(i−1)}−h_Q^{(i)} = Σ_{𝔠⊂Q}(1−μ_𝔠)h_𝔠. As Σ_θλ_{D,θ} = 1, g_Q = Σ_θg_{Q,θ} with

g_{Q,θ}(ω,t) = λ_{D,θ}(ω)Σ_{𝔠⊂Q}(1−b_θ(L_{D,θ}P_𝔠+xe_b))h_𝔠(ω,t), x = t−π_ω(P_𝔠),

and ‖g_Q‖₂² ≤ CΣ_θ‖g_{Q,θ}‖₂² by bounded overlap. g_{Q,θ} has frequencies in [c₀/4,4C₀], so g_{Q,θ} = φ₂∗_tg_{Q,θ} with a fixed φ₂ ∈ 𝒮(ℝ), φ̂₂ = 1 on [c₀/4,4C₀], supp φ̂₂ ⊂ [c₀/8,8C₀]. Let ζ ∈ C_c^∞([−2,2]), Σ_{n∈ℤ}ζ(x−n) = 1, and insert this for each 𝔠 (x = t−π_ω(P_𝔠)) behind φ₂∗_t. We obtain g_{Q,θ} = Σ_{𝔠⊂Q}Σ_ng_{𝔠,n,θ}.
The terms with |n| > N₀, and those with (𝔠,n) dense for θ, are negligible. In the first case |x−w_P| ≥ N₀/2 on the support, and in the second case 1−b_θ ≤ C_KU^{−K} there, by (4.4) and |x−n| ≤ 2. By the triangle inequality in L² over P ∈ 𝒫₀∩Q the sum of these terms has norm ≤ C_KU^{−K}N_Q. Its square, summed over the ≤ CD^{d−1} caps, is ≤ C_KU^{−2K}D^{d−1}X^{d+1}N_Q ≤ CN_Q, if K is large depending on d, k, B.
The other terms are of the form u_{𝔠,n}(v,t−π_{ω_θ(v)}(P_𝔠+ne₀)), ω = ω_θ(v), with

u_{𝔠,n}(v,·) = φ₂∗[λ_{D,θ}(ω_θ(v))ζ(·)(1−b_θ(L_{D,θ}P_𝔠+(·+n)e_b))h_{𝔠,θ}(v,·+n)].

By (ii), u_{𝔠,n} satisfies the hypotheses of Lemma 4.2 with constant Cα_{𝔠,n,θ}. By (3.1), Lemma 4.2 and dω = D^{−(d−1)}J_Ddv the square norm of their sum is at most

CD^{−(d−1)}Σ_{I,I′}α_Iα_{I′}(1+|Y_I−Y_{I′}|)^{−s}, Y_I = L_{D,θ}(P_𝔠+ne₀) for I = (𝔠,n),

the sum being over indices of Q that are not dense for θ. All distances satisfy |Y_I−Y_{I′}| ≤ 2(√(d+1)X+2N₀) ≤ T/2, since N₀ ≤ CUZ ≤ X. Fix I. The masses α_{I′} with |Y_I−Y_{I′}| ≤ H₀ have sum ≤ AH₀, those with H ≤ |Y_I−Y_{I′}| < 2H, H = 2^νH₀ ≤ T/2, have sum ≤ 2AH. As s ≥ 1, Σ_{I′}α_{I′}(1+|Y_I−Y_{I′}|)^{−s} ≤ A(H₀+2Σ_HH^{1−s}) ≤ CA(U^ε+lg T) ≤ CAU^ε. Hence, by (i) and Am = E,

Σ_{Q∈𝒟_X}‖g_Q‖₂² ≤ CAU^εΣ_θD^{−(d−1)}ν_θ(ℝ^{d+1})+CN ≤ C_ηAU^{ε+η}mN+CN ≤ CU^{3ε}EN.

*Step 4. The L¹ bound (I_i).* Let Q ∈ 𝒟_{Z_i}, N_Q = #(𝒫₀∩Q). For θ ∈ Θ_D and a ball 𝐁_{j,θ} let P_{j,θ} = L_{D,θ}^{−1}(centre of 𝐁_{j,θ}). Let 𝒰_Q be the union of the sets {(ω,t): |ω−θ| ≤ 2/D, |t−π_ω(P_{j,θ})| ≤ C₄H_j} over all (θ,j) for which L_{D,θ}^{−1}(7𝐁_{j,θ}) meets Q. The set L_{D,θ}^{−1}(7𝐁_{j,θ}) has diameter ≤ CD²T ≤ Z_i, so it meets at most C cubes Q. By (4.3) and (i)

(4.6) Σ_{Q∈𝒟_{Z_i}}|𝒰_Q| ≤ CΣ_θD^{−(d−1)}Σ_jH_j ≤ C_ηU^η(m/A)N.

*Off 𝒰_Q* h_Q^{(i)} is negligible, if C₄ is large: Let P ∈ 𝒫₀∩Q, P ∈ 𝔠, (ω,t) ∉ 𝒰_Q, x = t−π_ω(P). If |x| ≥ H₀/2 then |φ(x)| ≤ C_KU^{−K}(1+|x|)^{−2}. Let |x| < H₀/2 and λ_{D,θ}(ω) ≠ 0. The argument Y = L_{D,θ}P_𝔠+(t−π_ω(P_𝔠))e_b of b_θ satisfies

(4.7) Y = L_{D,θ}(P+xe₀)+O(Z/D),

because Y−L_{D,θ}(P+xe₀) = −L_{D,θ}(P−P_𝔠)+π_ω(P−P_𝔠)e_b, whose first component is π_ω(P−P_𝔠)−π_θ(P−P_𝔠) = O(Z/D) by (3.2), and whose other components are O(Z/D). So |Y−L_{D,θ}P| ≤ H₀/2+1. If Y ∈ 6𝐁_{j,θ} for some j, then L_{D,θ}P ∈ 7𝐁_{j,θ}, hence |π_ω(P−P_{j,θ})| ≤ CH_j by (3.2) and |t−π_ω(P_{j,θ})| ≤ C₄H_j, and L_{D,θ}^{−1}(7𝐁_{j,θ}) meets Q. This contradicts (ω,t) ∉ 𝒰_Q. So Y ∉ ∪_j6𝐁_{j,θ} and b_θ(Y) ≤ C_KU^{−K}. Therefore A_P^{(i)}(ω,t)|φ(x)| ≤ C_KU^{−K}(1+|x|)^{−2} in all cases, and Σ_Q‖1_{𝒰_Q^c}h_Q^{(i)}‖₁ ≤ C_KU^{−K}N.
*On 𝒰_Q* we compare with a sum as in Lemma 3.2. For l ≤ i let m_l(P,ω) = Σ_{θ∈Θ_{D_l}}λ_{D_l,θ}(ω)b_{l,θ}(L_{D_l,θ}P), where b_{l,θ} are the masks of the l-th step. By construction A_P^{(i)} = ∏_{l≤i}μ^{(l)}, and by (4.7) for each step and the Lipschitz bound for the masks, |μ^{(l)}(ω,t)−m_l(P+xe₀,ω)| ≤ CZ_{l−1}/D_l ≤ CU^{−A₀}. All factors lie in [0,1], so

h_Q^{(i)}(ω,t) = h_Q^♯(ω,t)+err_Q, h_Q^♯ = Σ_{P∈𝒫₀∩Q}a_Pφ(x)∏_{l≤i}m_l(P+xe₀,ω), ‖err_Q‖₁ ≤ CU^{−A₀}N_Q.

Since Z_i ≥ D_i², Lemma 3.2 gives ‖h_Q^♯‖_{p_*}^{p_*} ≤ C_ηU^ηN_Q. By Hölder's inequality for the disjoint union of the sets 𝒰_Q and (4.6),

Σ_Q‖1_{𝒰_Q}h_Q^♯‖₁ ≤ (Σ_Q|𝒰_Q|)^{1/q}(Σ_Q‖h_Q^♯‖_{p_*}^{p_*})^{1/p_*} ≤ C_ηU^η(m/A)^{1/q}N = C_ηU^η(m²/E)^{1/q}N = C_ηU^ηm_iN.

As U^{−A₀} ≤ U^{−κ} ≤ m_i, all other contributions are ≤ Cm_iN. This proves (I_i) and the proposition. ∎

*Remark.* The number η was arbitrary at each step, and there are k steps; so no loss accumulates. The angular masks enter only through Lemma 3.2, that is, through decoupling.

---

## 5. Theorem D: coefficient sizes and density

**5.1 Set-up.** Let 1 < p < p_*, and let 𝒫, Γ, (c_P) be as in Theorem D, case (I) or (II). Points with Γ(P) = 0 can be omitted; in case (II) one omits the y with g(y) = 0 and the r with h(r) = 0, so the set is still a product. (𝒴×ℛ is 1-separated in ℝ^{d+1}.) For dyadic L ≥ 1 and i ∈ ℤ put

E_L^i = {P ∈ 𝒫: L ≤ r_P < 2L, 2^i ≤ Γ(P) < 2^{i+1}}.

Fix j ∈ ℤ and u ∈ {1,2,4,…}. Let Ẽ_L = ∪_{|i−j|≤3}E_L^i, and let S_L = S_{L,j,u} be the set of P ∈ E_L^j such that

u ≤ sup{#(Ẽ_L∩𝐁)/rad(𝐁): 𝐁 a ball in ℝ^{d+1}, P ∈ 𝐁, 1 ≤ rad(𝐁) ≤ L} < 2u.

For fixed L, j the sets S_{L,j,u} form a partition of E_L^j (the supremum is ≥ 1 and finite). By definition

(5.1) if a ball 𝐁 meets S_L and 1 ≤ R = rad(𝐁) ≤ L, then #(Ẽ_L∩𝐁) ≤ 2uR.

(5.2) For R ≥ L and y₀ ∈ ℝ^d: #{(y,r) ∈ S_L: |y−y₀| ≤ R} ≤ CuL(R/L)^d. (Cover by C(R/L)^d balls of radius L and use (5.1) for those which meet S_L.)

*Covering.* For P ∈ S_L choose a ball 𝐁 ∋ P with 1 ≤ rad(𝐁) ≤ L and #(Ẽ_L∩𝐁) ≥ (u/2)rad(𝐁). Selecting disjoint balls in the order of decreasing radius we get a finite family 𝔅_L of disjoint balls with

(5.3) S_L ⊂ ∪_{𝐁∈𝔅_L}3𝐁, Σ_{𝐁∈𝔅_L}rad(𝐁) ≤ (2/u)#Ẽ_L.

*Weights.* Let τ = 1/10. For a set 𝔔 ⊂ ℝ^{d+1} put W_L(𝔔) = Σ_{i≥j−3}2^{τ(i−j)}#(E_L^i∩𝔔), W_L = W_L(ℝ^{d+1}), M_L = L^{2s}W_L, M = M_{j,u} = Σ_LM_L (this does not depend on u). So #S_L ≤ W_L and #Ẽ_L ≤ 2W_L. As τ < 1 < p,

(5.4) Σ_{j∈ℤ}2^{jp}M_j ≤ CΣ_LL^{2s}Σ_i#E_L^i Σ_{j≤i+3}2^{jp+τ(i−j)} ≤ CΣ_LL^{d−1}Σ_i2^{ip}#E_L^i ≤ CΣ_{P∈𝒫}Γ(P)^pr_P^{d−1}.

**5.2 The kernel of scalar products.** For P, P′ with components Δy, Δr of P−P′ let

𝒦(P,P′) = (1+|P−P′|)^{−s}(1+||Δy|−|Δr||)^{−20d}, and let J₁ = J₁(d) be the number J₁ of Lemma 2.3 for N = 20d.

Sections 6 and 7 prove the following. All sums are over S_L = S_{L,j,u} with fixed j, u.

**Proposition 5.1.** There are constants c₃ > 0 and A₃ ≥ 1, depending only on d, and a partition of the set of dyadic numbers ≥ 2 into at most A₃ classes, such that two different numbers of the same class have ratio at least 128 or at most 1/128 and the following holds. Let X ≥ 1 and let L₀ ≥ (A₃(2+u))^{A₃} be dyadic. Then

(5.5) Σ_{L≥L₀}Σ_{P,P′∈S_L,|P−P′|≥X}(r_Pr_{P′})^s𝒦(P,P′) ≤ Cu²X^{−c₃}M,

(5.6) Σ_{t<L; t,L≥L₀ in the same class}Σ_{P∈S_L,P′∈S_t}(r_Pr_{P′})^s𝒦(P,P′) ≤ Cu²L₀^{−c₃}M.

---

## 6. Proof of Proposition 5.1 for d ≥ 4

Now s ≥ 3/2. The classes are the residue classes of log₂L modulo 7.

*(5.5).* Fix P ∈ S_L. For dyadic V with X/2 ≤ V ≤ L there are at most CuV points P′ ∈ S_L with V ≤ |P−P′| < 2V by (5.1) (for L < V ≤ 40L cover by C balls of radius L), and 𝒦 ≤ V^{−s} for them. The sum over V ≤ 40L is ≤ CuX^{1−s} ≤ CuX^{−1/2}. If |P−P′| ≥ V > 40L, then |Δr| ≤ L, |Δy| ≥ V/2 and 𝒦 ≤ CV^{−20d}. By (5.2) there are at most CuL(V/L)^d such points with |P−P′| < 2V, and the sum over dyadic V ≥ max(40L,X/2) is ≤ CuX^{−1}. Multiply by (r_Pr_{P′})^s ≤ (2L)^{2s} and sum over P ∈ S_L.

*(5.6).* Fix P = (Y,r) ∈ S_L and t ≤ L/128, and let P′ = (z,ρ) ∈ S_t. Then Δr = r−ρ ∈ [L/2,2L] and |P−P′| ≥ L/2, so (rρ)^s𝒦(P,P′) ≤ Ct^s(1+||Y−z|−(r−ρ)|)^{−20d}.
Points with ||Y−z|−r| ≤ 5t: the corresponding z lie in ≤ C(L/t)^{d−1} cubes of side t; each of these cubes times [t,2t) is covered by C balls of radius t. By (5.1) there are ≤ Cut(L/t)^{d−1} such P′, and they contribute ≤ Cut^{1+s}(L/t)^{2s} = CuL^{2s}t^{1−s}.
Points with V ≤ ||Y−z|−r| < 2V, V = 2^ν5t ≤ 12L: now ||Y−z|−(r−ρ)| ≥ V−2t ≥ V/2. The z lie in ≤ CL^{d−1}V/t^d cubes of side t. So there are ≤ Cut(L/t)^{d−1}(V/t) such P′, and they contribute ≤ CuL^{2s}t^{1−s}(V/t)V^{−20d}.
Points with V ≤ |Y−z| < 2V, V ≥ 10L: by (5.2) there are ≤ Cut(V/t)^d of them and 𝒦 ≤ CV^{−20d}; they contribute ≤ Cut(V/t)^d(Lt)^sV^{−20d} ≤ CuL^{2s}t^{1−s}V^{−1}.
Altogether Σ_{P′∈S_t}(rρ)^s𝒦(P,P′) ≤ CuL^{2s}t^{1−s} ≤ CuL^{2s}t^{−1/2}. Sum over dyadic t ≥ L₀ and P ∈ S_L, L ≥ L₀. So Proposition 5.1 holds with c₃ = 1/2 if d ≥ 4. ∎

The product structure of the coefficients was not used.

---

## 7. Proof of Proposition 5.1 for d = 3

Here s = 1, and we are in case (II): 𝒫 = 𝒴×ℛ, Γ(y,r) = g(y)h(r). The bound uL^{2s}t^{1−s} of Section 6 has no decay in t. The product structure gives the missing decay. For w ≥ 1 let

(7.1) 𝒦_w(P,P′) = (w+|P−P′|)^{−1}(1+||Δy|−|Δr||/w)^{−20}, K_w(P,P′) = r_Pr_{P′}𝒦_w(P,P′).

As 𝒦 ≤ 𝒦₁, we have to bound sums of K₁. The parameter w is needed in 7.4.

**7.1 Groups.** A *box* is a product 𝔔 = 𝔔′×𝔔″ of a set 𝔔′ ⊂ ℝ³ and an interval 𝔔″. For a box 𝔔 divide S_L∩𝔔 into groups according to the pair (⌊log₂g(y)⌋,⌊log₂h(r)⌋). For a non-empty group 𝔤 let Y_𝔤 ⊂ 𝒴 and R_𝔤 ⊂ ℛ be its projections, and B_𝔤 = #Y_𝔤·#R_𝔤.

**Lemma 7.1.** (i) The sets Y_𝔤×R_𝔤 are disjoint subsets of Ẽ_L∩𝔔, so Σ_𝔤B_𝔤 ≤ 2W_L(𝔔). (ii) Let 𝔔₁, 𝔔₂ be boxes, belonging to the scales L₁, L₂ (possibly equal), with all numbers B_𝔤 ≤ P₀, P₀ ≥ 2, for both. Then Σ_{𝔤₁,𝔤₂}max(B_{𝔤₁},B_{𝔤₂}) ≤ C lg(P₀)²(W_{L₁}(𝔔₁)+W_{L₂}(𝔔₂)).

*Proof.* (i) If 𝔤 has the indices (a,b), then a+b ≤ log₂Γ < a+b+2 on Y_𝔤×R_𝔤. As 𝔤 contains a point with 2^j ≤ Γ < 2^{j+1}, a+b ∈ {j−1,j}. So 2^{j−1} ≤ Γ < 2^{j+2} on Y_𝔤×R_𝔤, which is contained in 𝒫∩𝔔. Different groups have different (a,b), hence disjoint rectangles.
(ii) Let n₀ be the larger of the two numbers of groups. If n₀ ≤ C₅lg(P₀), use max(B,B′) ≤ B+B′ and (i). Let n₀ > C₅lg(P₀), attained by 𝔔₁, say. For each a at most two values of b occur, so there are groups with indices (a,b), (a′,b′), a−a′ ≥ n₀/2−1. Take y ∈ Y_{(a,b)}, r ∈ R_{(a′,b′)}. Then (y,r) ∈ 𝒫∩𝔔₁ and Γ(y,r) ≥ 2^{a+b′} ≥ 2^{j−1+a−a′} ≥ 2^{j+n₀/2−2}, so W_{L₁}(𝔔₁) ≥ 2^{τ(n₀/2−3)}. If C₅ is large this is ≥ n₀²P₀, which bounds the left side. ∎

**7.2 Triple intersections and incidences.**

**Lemma 7.2.** There are absolute constants C₆, C with the following property. Let D ≥ 1, C₆√D ≤ l ≤ D, let x₁,x₂,x₃ ∈ ℝ³ have mutual distances ≥ l, and 0 ≤ R ≤ 10D. A 1-separated set contains at most CD^{7/2}l^{−3} points z with ||x_i−z|−R| ≤ 1 for i = 1,2,3.

*Proof.* The balls of radius 1/2 about these points are disjoint and lie in Ω = {||x_i−X|−R| ≤ 2, i = 1,2,3}. We bound |Ω|, assuming Ω ≠ ∅. For X ∈ Ω, |x_i−X|² = R²+O(D). Let |x₁−x₂| = a be the largest distance and choose coordinates with x₁ = 0, x₂ = (a,0,0), x₃ = (b₁,b₂,0), b₂ ≥ 0. As |x₃|, |x₃−x₂| ≤ a we have 0 ≤ b₁ ≤ a. Let X = (x,y,z) ∈ Ω. Subtracting the equations for x₁ and x₂, x = a/2+O(D/a). Subtracting those for x₁ and x₃, 2b₁x+2b₂y = b₁²+b₂²+O(D), hence

2b₂y = −b₁(a−b₁)+b₂²+O(D).

If b₂ < l/10, then b₁ ≥ 0.99l and a−b₁ ≥ 0.99l because |x₃|, |x₃−x₂| ≥ l, so 2b₂|y| ≥ 0.9l²−O(D) ≥ l²/2 if C₆ is large. As |y| ≤ 12D, b₂ ≥ l²/(48D). If b₂ ≥ l/10, then b₂ ≥ l²/(10D) because l ≤ D. So b₂ ≥ l²/(48D) in all cases. Now x lies in an interval of length O(D/a), for given x the number y lies in an interval of length O(D/b₂), and for given (x,y) the condition z² = R²−x²−y²+O(D) restricts z to a set of measure O(√D). So |Ω| ≤ C(D/a)(D/b₂)√D ≤ CD^{7/2}l^{−3}. ∎

**Lemma 7.3.** Let D ≥ 1, C₆√D ≤ l ≤ D, let 𝒳, 𝒵 ⊂ ℝ³ be finite and 1-separated, and suppose that every ball of radius l centred at a point of 𝒳 contains at most U₀ points of 𝒳, U₀ ≥ 1. Let I ⊂ [0,10D] be an interval of length 1. Then #{(x,z) ∈ 𝒳×𝒵: |x−z| ∈ I} ≤ C(U₀#𝒵+D^{7/6}l^{−1}#𝒳(#𝒵)^{2/3}).

*Proof.* Colour 𝒳 with ≤ U₀ colours such that points of the same colour have distance ≥ l (greedy colouring). For one colour 𝒳′ let d_z be the number of x ∈ 𝒳′ with |x−z| ∈ I. By Lemma 7.2, Σ_z binom(d_z,3) ≤ CD^{7/2}l^{−3}(#𝒳′)³. The z with d_z ≤ 2 contribute at most 2#𝒵. For the others d_z³ ≤ 27binom(d_z,3), so by Hölder Σd_z ≤ CD^{7/6}l^{−1}#𝒳′(#𝒵)^{2/3}. Sum over the colours. ∎

**7.3 Pairs in one scale and in neighbouring scales.** Let ω₀ = 1/1000.

**Lemma 7.4.** Let L, t ≥ 1 be dyadic and 1 ≤ w ≤ min(L,t).
(a) If w ≤ D ≤ 20L then Σ_{P,P′∈S_L, D≤|P−P′|<2D}K_w(P,P′) ≤ CwuD^{−1/40}lg(uD)²M_L.
(b) Σ_{P,P′∈S_L,|P−P′|≥20L}K_w(P,P′) ≤ Cu(w/L)^{20}M_L.
(c) If L^{1−ω₀} ≤ t ≤ L/100 and 𝐬 = L/t, then Σ_{P∈S_L,P′∈S_t}K_w(P,P′) ≤ CwuL^{−1/40}𝐬³lg(uL)²(M_L+M_t).

*Proof.* (b) If |P−P′| ≥ 20L then |Δy| ≥ 19L, |Δr| ≤ L. For |Δy| ≈ V ≥ 10L the kernel is K_w ≤ CL²V^{−1}(w/V)^{20}, and by (5.2) there are ≤ CuL(V/L)³ such P′ for given P. Sum over V and P.

(a) and (c), main part. In (a) put 𝐬 = 1, t = L. In (c) put D = L and consider first the pairs with |Δy| ≤ 10L. If D ≤ D_min, a large absolute constant, the estimate is trivial: for given P there are at most C points P′ to consider, and K_w ≤ CLt ≤ CL². So let D ≥ D_min. Put c₄ = 1/100. On the side of S_L we use boxes which are products of a cube of side c₄D and an interval of length ≤ c₄D. On the side of S_t we use products of a cube of side c₄D and an interval of length ≤ c₄D/𝐬 in [t,2t). So in (c) this length is c₄t. Each box has at most C partners containing points at the distances considered, on either side. We estimate the sum over a pair of partner boxes 𝔔₁, 𝔔₂.
*Sizes of groups.* A box of the first kind which meets S_L is contained in a ball of radius c₄D ∈ [1,L]. By (5.1) and Lemma 7.1(i), B_{𝔤₁} ≤ CuD. For the second kind divide the cube into C𝐬³ cubes of side ≤ c₄D/𝐬. If such a subcube contains a point of Y_{𝔤₂}, then the subcube times the interval meets S_t and lies in a ball of radius c₄D/𝐬 ∈ [1,t], so #(Y_{𝔤₂}∩subcube)·#R_{𝔤₂} ≤ CuD/𝐬. Hence B_{𝔤₂} ≤ CuD𝐬².
*A pair of groups.* Let y_i = #Y_{𝔤_i}, n_i = #R_{𝔤_i}, B_* = max(B_{𝔤₁},B_{𝔤₂}), n_* = max(n₁,n₂), and let Σ₀ be the sum of (1+||Δy|−|Δr||/w)^{−20} over the pairs in question of 𝔤₁×𝔤₂.
First bound. Fix the radii r ∈ R_{𝔤₁}, ρ ∈ R_{𝔤₂}. The number |Δy| lies in [0,10D]. We divide this interval into unit intervals I. The suprema over I of the weight have sum ≤ Cw. For each I apply Lemma 7.3 with l = D^{19/20} to 𝒳 = {y: (y,r) ∈ 𝔤₁}, 𝒵 = {z: (z,ρ) ∈ 𝔤₂}. By (5.1) for balls of radius l centred at points (y,r) ∈ S_L we can take U₀ = 2ul; note 1 ≤ l ≤ D/20 ≤ L and l ≥ C₆√D since D ≥ D_min. The number of pairs is

≤ C(uD^{19/20}y₂+D^{7/6−19/20}y₁y₂^{2/3}) ≤ C(uD^{19/20}+D^{13/60}(uD𝐬²)^{2/3})max(y₁,y₂) ≤ CuD^{19/20}𝐬²max(y₁,y₂),

because 13/60+2/3 = 53/60 < 57/60. Sum over the n₁n₂ pairs of radii: Σ₀ ≤ CwuD^{19/20}𝐬²n₁n₂max(y₁,y₂) ≤ CwuD^{19/20}𝐬²B_*n_*.
Second bound. Let n_* = n₂, say. Fix P ∈ 𝔤₁ (≤ B_* choices) and z ∈ Y_{𝔤₂} (y₂ = B_{𝔤₂}/n₂ ≤ CuD𝐬²/n_* choices). The sum over ρ ∈ R_{𝔤₂} of the weight is ≤ Cw, because ℛ is 1-separated. So Σ₀ ≤ CwuD𝐬²B_*/n_*. The case n_* = n₁ is the same.
The geometric mean of the two bounds is Σ₀ ≤ CwuD^{39/40}𝐬²B_*.
*Conclusion.* r_Pr_{P′} ≤ 4L²/𝐬, and |P−P′| ≥ D in (a), |P−P′| ≥ |Δr| ≥ L/2 in (c). So the sum of K_w over the pair of groups is ≤ C(L²/𝐬)D^{−1}Σ₀ ≤ CwuL²𝐬D^{−1/40}B_*. By Lemma 7.1(ii) with P₀ = CuD𝐬² and summation over the pairs of boxes we get CwuL²𝐬D^{−1/40}lg(uD𝐬)²(W_L+W_t). In (a) this is the claim. In (c) use L²W_t = 𝐬²M_t and lg(uL𝐬) ≤ 2lg(uL).
*(c), pairs with |Δy| > 10L.* For |Δy| ≈ V ≥ 10L we have K_w ≤ CLtV^{−1}(w/V)^{20}, and by (5.2) there are ≤ Cut(V/t)³ such P′ for given P. The sum over V is ≤ CuL³t^{−1}(w/L)^{20} = Cu𝐬(w/L)^{20}L², and (w/L)^{20} ≤ w/L ≤ wL^{−1/40}. ∎

**7.4 Contacts between very different scales.** Fix

(7.2) α = 10^{−4}, β₀ = α/16, c_* = α/4, B_* = 10⁴, T₀(u) = (A₃(2+u))^{A₃},

A₃ a large absolute constant. We use A₃ to have, for t ≥ T₀(u), u ≤ t^{β₀/100} and lg(t)^{10}, C ≤ t^{β₀/100} for every absolute constant C that occurs below. All scales in this subsection are ≥ T₀(u).

*Classes.* Let ϰ = (1−ω₀)^{−1}, let 𝗀(L) be the integer with ϰ^{𝗀(L)} ≤ log₂L < ϰ^{𝗀(L)+1} (*index* of L ≥ 2), and let J be an integer with ϰ^{J−1} ≥ B_*. The class of L is the pair (log₂L mod 7, 𝗀(L) mod J). There are 7J classes. If t < L are in the same class then L/t ≥ 128, and either 𝗀(t) = 𝗀(L), in which case log₂t > (1−ω₀)log₂L, i.e. t ≥ L^{1−ω₀}, or 𝗀(L) ≥ 𝗀(t)+J, in which case log₂L ≥ ϰ^{J−1}log₂t, i.e. L ≥ t^{B_*}.

Fix a finite set 𝒮 of scales of one class with S_L ≠ ∅ for L ∈ 𝒮. For t ∈ 𝒮 let I_>(t) = {L ∈ 𝒮: 𝗀(L) > 𝗀(t)} and M_>(t) = Σ_{L∈I_>(t)}M_L. So L ≥ t^{B_*} for L ∈ I_>(t). For P = (Y,r) ∈ ∪_{L∈I_>(t)}S_L and Q = (z,ρ) ∈ S_t we call (P,Q) a *contact at t* if ||Y−z|−(r−ρ)| ≤ t^{β₀}.

**Lemma 7.5.** There is an absolute constant A₄ such that for all such 𝒮, all t ∈ 𝒮 and all subsets 𝒜 ⊂ ∪_{L∈I_>(t)}S_L, 𝒵 ⊂ S_t, the number I(𝒜,𝒵) of contacts at t in 𝒜×𝒵 satisfies tI(𝒜,𝒵) ≤ A₄t^{−c_*}(M_>(t)+M_t).

First two elementary facts. For P = (Y,r) ∈ S_L, L ≥ 100v, v ≥ 1 dyadic,

(7.3) #{(z,ρ) ∈ S_v: ||Y−z|−r| ≤ 5v} ≤ CuL²/v,

as in Section 6. Moreover, if L ≥ v^{B_*} and 1 ≤ w ≤ v^{β₀}, then

(7.4) Σ{K_w(P,Q): Q = (z,ρ) ∈ S_v, ||Y−z|−(r−ρ)| > v^{β₀}} ≤ Cu(wv^{−β₀})^{10}L².

*Proof of (7.4).* |P−Q| ≥ r−ρ ≥ L/2, so K_w(P,Q) ≤ Cv(1+||Y−z|−(r−ρ)|/w)^{−20}. The Q with ||Y−z|−r| ≤ 5v contribute ≤ C(uL²/v)v(wv^{−β₀})^{20}. For 5v ≤ V ≤ 12L there are ≤ CuL²V/v² points with V ≤ ||Y−z|−r| < 2V, and they contribute ≤ CuL²(V/v)(w/V)^{20}; the sum over V is ≤ CuL²(w/v)^{20}. For |Y−z| ≈ V ≥ 10L we have K_w ≤ CLvV^{−1}(w/V)^{20} and ≤ Cuv(V/v)³ points; the sum is ≤ CuL²(L/v)(w/L)^{20} ≤ CuL²(w/L)^{19}. As w/L, w/v ≤ wv^{−β₀} ≤ 1, (7.4) follows. ∎

*Proof of Lemma 7.5.* We use induction on the number of different values of 𝗀 on 𝒮. If 𝗀(t) is not the smallest value, we may remove from 𝒮 all scales with index < 𝗀(t); this does not change the assertion for t, and the assertion follows from the induction hypothesis. So let 𝗀(t) be minimal. If I_>(t) = ∅ there is nothing to prove. Otherwise the lemma holds, with the constant A₄ ≥ 1, for the set 𝒮_> = I_>(t) and all its scales. Write M_> = M_>(t).

*Step 1: points with many neighbours.* Let H = t^{1/2}. Let 𝒜₁ be the set of those P ∈ 𝒜, P ∈ S_L, for which #(𝒜∩S_L∩{|P′−P| ≤ H}) ≥ t^α, and 𝒜₂ = 𝒜∖𝒜₁. We show

(7.5) tI(𝒜₁,𝒵) ≤ t^{−c_*}M_>.

For P = (Y,r) ∈ 𝒜∩S_L and θ ∈ S² let d_P(θ) be the number of P′ = (Y′,r′) ∈ 𝒜∩S_L with |P′−P| ≤ 3H and |⟨Y′−Y,θ⟩+r′−r| ≤ 20t^{β₀}, and d_P^+(θ) the same number with 21 instead of 20. The function θ ↦ ⟨Y′−Y,θ⟩ is uniformly distributed on [−|Y′−Y|,|Y′−Y|] (Archimedes). If |P′−P| ≈ V ≥ 100t^{β₀}, the condition forces |Y′−Y| ≥ V/4, so its measure in θ is ≤ Ct^{β₀}/V. There are ≤ CuV such P′ by (5.1). Hence ∫_{S²}d_P^+dθ ≤ Cut^{β₀}lg(t). Let Bad_P = {d_P > t^{α/2}}. If |θ−θ′| ≤ t/L and θ ∈ Bad_P then d_P^+(θ′) > t^{α/2}, as 3Ht/L ≤ 1. So the t/L-neighbourhood of Bad_P has measure ≤ Cut^{β₀−α/2}lg(t).
Let (P,Q) be a contact and θ(P,Q) = (z−Y)/|z−Y|. Then ||Y−z|−r| ≤ 3t. *Contacts with θ(P,Q) ∈ Bad_P.* Take a maximal t/L-separated subset of Bad_P. It has ≤ C(L/t)²·ut^{β₀−α/2}lg(t) elements. The z with ||Y−z|−r| ≤ 3t and direction within t/L of a given one lie in C cubes of side t. By (5.1), P has at most Cut·(L/t)²ut^{β₀−α/2}lg(t) contacts of this kind. *Contacts with P ∈ 𝒜₁ and θ(P,Q) ∉ Bad_P.* Count triples (P,Q,P′), where (P,Q) is such a contact, P ∈ S_L, P′ ∈ 𝒜∩S_L, |P−P′| ≤ H. Each (P,Q) has ≥ t^α such P′. Conversely fix P′ = (Y′,r′) ∈ S_L. Then ||Y′−z|−r′| ≤ 3t+2H ≤ 5t, so by (7.3) there are ≤ CuL²/t possible Q. Fix also Q, and let P₀ = (Y₀,r₀) be one of the possible P, θ₀ = θ(P₀,Q). Every other possible P satisfies |P−P₀| ≤ 2H, and by Taylor's formula |z−Y| = |z−Y₀|−⟨Y−Y₀,θ₀⟩+O(H²/L). Subtracting the two contact conditions, |⟨Y−Y₀,θ₀⟩+r−r₀| ≤ 2t^{β₀}+CH²/L ≤ 20t^{β₀}. As θ₀ ∉ Bad_{P₀} there are at most t^{α/2} such P. So the number of these contacts is ≤ t^{−α}Σ_{P′}C(uL²/t)t^{α/2}.
Summing over P or P′ in 𝒜∩S_L and over L, and using L²#S_L ≤ M_L,

tI(𝒜₁,𝒵) ≤ C(u²t^{β₀−α/2}lg(t)+ut^{−α/2})M_>,

which gives (7.5), because β₀−α/2 = −7α/16 and c_* = 4α/16.

*Step 2: two estimates at lower frequencies.* Let W be the least power of two ≥ t^{4α} and V the least one ≥ t^{8α}. For ϱ ∈ ℝ, ω ∈ S² put

𝖠_ϱ(ω) = Σ_{P∈𝒜₂}r_Pe(ϱπ_ω(P)), 𝖡_ϱ(ω) = Σ_{Q∈𝒵}e(ϱπ_ω(Q)).

We claim that for dyadic w with W ≤ w ≤ V

(7.6) ∫_{1/(2w)≤|ϱ|≤2/w}∫_{S²}|𝖠_ϱ(ω)|²dω dϱ ≤ C(1+A₄)t^{−2α}M_>, (7.7) ∫_{1/(2w)≤|ϱ|≤2/w}∫_{S²}|𝖡_ϱ(ω)|²dω dϱ ≤ Cu lg(t)#𝒵.

Let η₁ ∈ C_c^∞((1/4,4)), η₁ ≥ 0, η₁ = 1 on [1/2,2]. For Δ = P−P′ = (Δy,Δr), by Archimedes' theorem ∫_{S²}e(ϱπ_ω(Δ))dω = 2π∫_{−1}^1e(ϱ(Δr+|Δy|τ))dτ. Hence, integrating by parts in wϱ (for |Δy| ≥ w carry out the τ-integral first),

(7.8) |∫η₁(w|ϱ|)∫_{S²}e(ϱπ_ω(Δ))dω dϱ| ≤ C(max(w,|Δy|))^{−1}Σ_±(1+|Δr±|Δy||/w)^{−21} ≤ C𝒦_w(P,P′).

(In the last step w+|Δ| ≤ 2(w+|Δy|)(1+||Δr|−|Δy||/w).) So the left side of (7.7) is ≤ CΣ_{Q,Q′∈𝒵}𝒦_w(Q,Q′), and that of (7.6) is ≤ CΣ_{P,P′∈𝒜₂}K_w(P,P′).
*(7.7).* Fix Q ∈ S_t. By (5.1) there are ≤ Cuw points Q′ ∈ S_t with |Q−Q′| ≤ w and ≤ CuV′ with |Q−Q′| ≈ V′, w ≤ V′ ≤ 10t. As 𝒦_w ≤ 1/max(w,|Q−Q′|), they contribute ≤ Cu for each of the ≤ C lg(t) dyadic ranges. The points with |Q−Q′| ≥ 10t contribute ≤ Cu as in Lemma 7.4(b).
*(7.6).* (α) Pairs in the same S_L with |P−P′| ≤ H: for given P there are less than t^α such P′ ∈ 𝒜₂, and K_w ≤ CL²/w. Total ≤ Ct^αW^{−1}M_L ≤ Ct^{−3α}M_L. (β) Pairs in the same S_L with |P−P′| > H: note w ≤ 4t^{8α} ≤ H. By Lemma 7.4(a),(b), summed over dyadic D ≥ H/2, the total is ≤ C(wuH^{−1/40}lg(uH)²+u(w/L)^{20})M_L ≤ Ct^{−2α}M_L, since H^{−1/40} = t^{−1/80}. (γ) Pairs in S_L×S_v, v < L, 𝗀(v) = 𝗀(L), L ∈ 𝒮_>: by Lemma 7.4(c) with 𝐬 ≤ L^{ω₀} and w, u ≤ 4t^{9α} ≤ L^{1/1000} (as L ≥ t^{B_*}) the total is ≤ CL^{−1/40+6/1000}lg(uL)²(M_L+M_v) ≤ CL^{−1/100}(M_L+M_v). For fixed L there are ≤ log₂L such v; for fixed v the sum over L > v is geometric. The sum over all these pairs of scales is ≤ Ct^{−2α}M_>. (δ) Pairs in S_L×S_v with v ∈ 𝒮_>, L ∈ I_>(v), so v ≥ t^{B_*}, L ≥ v^{B_*}. At a contact at v, K_w ≤ 4LvC/L ≤ Cv. By the induction hypothesis for 𝒮_>, applied to the scale v and the subsets 𝒜₂∩∪_{L∈I_>(v)}S_L and 𝒜₂∩S_v, the contacts contribute ≤ CA₄v^{−c_*}(M_>(v)+M_v) ≤ CA₄v^{−c_*}M_>. The other pairs contribute, by (7.4) (w ≤ 4t^{8α} ≤ v^{β₀} because v^{β₀} ≥ t^{B_*β₀} = t^{1/16}), at most Cu(wv^{−β₀})^{10}M_>. Summing over dyadic v ≥ t^{B_*} we get ≤ C(A₄t^{−1/4}+ut^{10(9α−1/16)})M_> ≤ C(1+A₄)t^{−2α}M_>. Pairs with P, P′ interchanged are the same. This proves (7.6).

*Step 3: conclusion.* Let Ψ ∈ 𝒮(ℝ) be even, Ψ ≥ 0, Ψ ≥ 1 on [−1,1], supp Ψ̂ ⊂ [−1,1]. For b > 0, P = (Y,r) ∈ 𝒜₂, Q = (z,ρ) ∈ 𝒵 put D₀ = |Y−z|, a₀ = r−ρ > 0 and

(7.9) J_b^Ψ(P,Q) = −r∫_{S²}b^{−1}Ψ′(π_ω(P−Q)/b)dω = 2π(r/D₀)[Ψ((D₀−a₀)/b)−Ψ((D₀+a₀)/b)].

The second equality follows from Archimedes' theorem, since π_ω(P−Q) = a₀+⟨Y−z,ω⟩; for D₀ = 0 take the limit. As −b^{−1}Ψ′(x/b) = −2πib∫ϱΨ̂(bϱ)e(ϱx)dϱ, we have for every even Ψ ∈ 𝒮(ℝ)

(7.10) Σ_{P∈𝒜₂,Q∈𝒵}J_b^Ψ(P,Q) = −2πib∫_ℝϱΨ̂(bϱ)∫_{S²}𝖠_ϱ(ω)𝖡_ϱ(ω)‾dω dϱ.

*Positivity.* Let L ∈ I_>(t), P ∈ 𝒜₂∩S_L. At a contact, D₀ ≤ 2r and |D₀−a₀| ≤ t^{β₀} ≤ W, so the first term in (7.9) with b = W is ≥ π. In all cases the first term is ≥ 0 if D₀ ≥ r/2, and the second one is then ≤ C(W/L)^{10}(1+D₀/L)^{−10}. If D₀ < r/2, by evenness the bracket is Ψ((a₀−D₀)/W)−Ψ((a₀+D₀)/W), of modulus ≤ (2D₀/W)sup_{x≥L/(4W)}|Ψ′(x)|, so |J_W^Ψ| ≤ C(W/L)^{10}. By (5.2) there are ≤ Cut(V′/t)³ points Q ∈ S_t with D₀ ≤ V′, V′ ≥ L. So the errors sum up to ≤ Cut(L/t)³(W/L)^{10} ≤ L^{−1} for fixed P, and

(7.11) I(𝒜₂,𝒵) ≤ |Σ_{P∈𝒜₂,Q∈𝒵}J_W^Ψ(P,Q)|+t^{−2}M_>.

*The lowest frequencies.* For Ψ₁ in a bounded set of even functions in 𝒮(ℝ),

(7.12) tΣ_{P∈𝒜₂,Q∈𝒵}|J_V^{Ψ₁}(P,Q)| ≤ CuM_>.

Indeed, for ||Y−z|−r| ≤ 5t we have |J_V^{Ψ₁}| ≤ C and by (7.3) ≤ CuL²/t points Q. For ||Y−z|−r| ≈ V′, 5t ≤ V′ ≤ 12L, D₀ ≥ r/2, there are ≤ CuL²V′/t² points and |J_V^{Ψ₁}| ≤ C(V/V′)^{10}, V ≤ t. The other Q contribute less than L^{−1}, as before.
*Decomposition.* Let ζ₀ ∈ C_c^∞([−2,2]) be even and = 1 on [−1,1]. As Ψ̂(Wϱ) = Ψ̂(Wϱ)ζ₀(Wϱ),

Ψ̂(Wϱ) = Ψ̂(Wϱ)ζ₀(Vϱ)+Σ_{w=W,2W,…,V/2}Ψ̂(Wϱ)(ζ₀(wϱ)−ζ₀(2wϱ)).

Insert this in (7.10) with b = W. The first term gives (W/V)ΣJ_V^{Ψ₁}, Ψ̂₁(ϱ) = Ψ̂(Wϱ/V)ζ₀(ϱ), and Ψ₁ runs in a bounded set. In the term with w the integrand is supported in 1/(2w) ≤ |ϱ| ≤ 2/w; it is at most CW∫∫|ϱ||𝖠_ϱ||𝖡_ϱ| ≤ C(W/w)(∫∫|𝖠_ϱ|²)^{1/2}(∫∫|𝖡_ϱ|²)^{1/2}. By (7.11), (7.12), (7.6), (7.7) and Σ_wW/w ≤ 2,

tI(𝒜₂,𝒵) ≤ C(W/V)uM_>+t^{−1}M_>+C(1+A₄)^{1/2}t^{−α}M_>^{1/2}(u lg(t))^{1/2}·t(#𝒵)^{1/2}.

Here W/V ≤ 2t^{−4α}, and t²#𝒵 ≤ t²W_t = M_t. So tI(𝒜₂,𝒵) ≤ C(1+A₄)^{1/2}t^{−c_*}(M_>+M_t). With (7.5), tI(𝒜,𝒵) ≤ C₇(1+A₄)^{1/2}t^{−c_*}(M_>+M_t), where C₇ is absolute. Choose A₄ with C₇(1+A₄)^{1/2} ≤ A₄. This completes the induction. ∎

**7.5 End of the proof for d = 3.** *(5.5):* sum Lemma 7.4(a) with w = 1 over dyadic D with max(1,X/2) ≤ D ≤ 20L. The result is ≤ CuX^{−1/40}lg(uX)²M_L ≤ Cu²X^{−1/50}M_L. The pairs with |P−P′| ≥ max(X,20L) contribute ≤ CuX^{−1}M_L by the computation in (b). Sum over L.
*(5.6):* let 𝒮 be the set of the scales L ≥ L₀ of one class with S_L ≠ ∅. The class number 7J is absolute. Pairs t < L with 𝗀(t) = 𝗀(L): Lemma 7.4(c) with w = 1, 𝐬 ≤ L^{ω₀} gives ≤ CL^{−1/50}(M_L+M_t), and the sum over the pairs is ≤ CL₀^{−1/100}M. Pairs with L ∈ I_>(t): at contacts K₁ ≤ Ct, so by Lemma 7.5 with 𝒜 = ∪_{L∈I_>(t)}S_L, 𝒵 = S_t they contribute ≤ Ct^{−c_*}(M_>(t)+M_t); the other pairs contribute ≤ Cut^{−10β₀}M_>(t) by (7.4) with w = 1. The sum over dyadic t ≥ L₀ is ≤ C(L₀^{−c_*}+uL₀^{−10β₀})M. This proves Proposition 5.1 for d = 3, with c₃ = min(c_*,10β₀,1/100) and the constant A₃ of (7.2) (enlarged to be at least 7J). ∎

---

## 8. Proof of Theorem D

**8.1 The L² estimate.** Fix j, u and the sets S_L = S_{L,j,u}. Let k ≥ 1, 0 < ε < 1/4. Choose an integer B ≥ 10 with B ≥ (2J₁+2)/c₃, where J₁, c₃ are the constants of 5.2 and Proposition 5.1. For a dyadic U ≥ 2u, 1 ≤ E ≤ U, let D_i, X_i, Z_i be given by (4.1) with this B, and let L₀ be a power of two with

(8.1) L₀ ≥ (A₃(2+u))^{A₃}, L₀ ≥ D_k^{2J₁/c₃}U^{2/c₃}, L₀ ≥ (C₈Z_k)^{C₃}, L₀ ≥ U^{2κ+2},

where C₃ is from Lemma 2.4 and C₈ = C₈(d). Since u ≤ U/2, 2+u ≤ U², we can take L₀ ≤ U^{C₉}, C₉ = C₉(d,k,ε).

Let |a_P| ≤ 1 for P ∈ ∪_LS_L. For each L ≥ L₀ apply Proposition 4.1 to 𝒫₀ = S_L with the coefficients a_P(r_P/(2L))^s, and let A_P^{(i)} be the resulting functions. Put

g_P^{(i)}(ω,t) = a_Pr_P^s(A_P^{(i−1)}−A_P^{(i)})(ω,t)φ(t−π_ω(P)) (1 ≤ i ≤ k), g_P^{(0)}(ω,t) = a_Pr_P^sA_P^{(k)}(ω,t)φ(t−π_ω(P)).

By (2.4), Σ_{L≥L₀}Σ_{P∈S_L}a_PF_P = G₀+G₁+…+G_k with G_i = Σ_{L≥L₀}Σ_{P∈S_L}𝒱g_P^{(i)}.

**Lemma 8.1.** ‖G_i‖₂² ≤ CU^{3ε}EM for 1 ≤ i ≤ k, with C = C(d,χ,k,ε).

*Proof.* Write X = X_i, 𝔇 = D_i. By the isometry (2.3), ‖G_i‖₂ = ‖Σ_LΣ_Pg_P^{(i)}‖_{L²(S×ℝ)}. We split the sum over L into the ≤ A₃ classes of Proposition 5.1 and treat each class separately (Cauchy–Schwarz). For one class,

‖Σ_LΣ_{P∈S_L}g_P^{(i)}‖² ≤ Σ_L‖Σ_{P∈S_L}g_P^{(i)}‖²+2Σ_{t<L}Σ_{P∈S_L,P′∈S_t}|⟨g_P^{(i)},g_{P′}^{(i)}⟩|.

For fixed L let g_Q = Σ_{P∈S_L∩Q}g_P^{(i)}, Q ∈ 𝒟_X. Two cubes of 𝒟_X whose closures are disjoint have distance ≥ X, and each cube has 3^{d+1} neighbours including itself. So

‖Σ_{P∈S_L}g_P^{(i)}‖² ≤ CΣ_{Q∈𝒟_X}‖g_Q‖²+Σ_{P,P′∈S_L,|P−P′|≥X}|⟨g_P^{(i)},g_{P′}^{(i)}⟩|.

Now g_Q = (2L)^s(h_Q^{(i−1)}−h_Q^{(i)}), so by Proposition 4.1(b) the first term is ≤ CU^{3ε}EL^{2s}#S_L ≤ CU^{3ε}EM_L. For the scalar products, r_P^{−s}g_P^{(i)}(ω,π_ω(P)+x) = a_P(Ã_P^{(i−1)}−Ã_P^{(i)})(ω,x)φ(x) has frequencies in [c₀/2,2C₀] and satisfies the hypothesis of Lemma 2.3 with C𝔇^{|γ|}, by Proposition 4.1(c). Hence |⟨g_P^{(i)},g_{P′}^{(i)}⟩| ≤ C𝔇^{J₁}(r_Pr_{P′})^s𝒦(P,P′). By Proposition 5.1 all scalar products together contribute at most C𝔇^{J₁}u²(X^{−c₃}+L₀^{−c₃})M ≤ CM: indeed X^{c₃} = (U𝔇)^{Bc₃} ≥ U²𝔇^{J₁}, and L₀^{c₃} ≥ U²𝔇^{J₁} by (8.1). ∎

**Lemma 8.2.** ‖G₀‖₁ ≤ CU^ε(m_k+U^{−κ})M, m_k = E^{−κ(1−(2/q)^k)}.

*Proof.* For L ≥ L₀ and Q ∈ 𝒟_{Z_k}, Σ_{P∈S_L∩Q}g_P^{(0)} = (2L)^sh_Q^{(k)}. Apply Lemma 2.4 to h_Q^{(k)} = Σ_{P∈S_L∩Q}g_P(ω,t−π_ω(P)), g_P(ω,x) = a_P(r_P/2L)^sÃ_P^{(k)}(ω,x)φ(x), with Z = C₈Z_k and P₀ ∈ S_L∩Q. The hypotheses hold by Proposition 4.1(c), D_k ≤ Z_k, diam Q ≤ C₈Z_k and (8.1). So ‖𝒱h_Q^{(k)}‖₁ ≤ CL^s(‖h_Q^{(k)}‖_{L¹(S×ℝ)}+L^{−1/2}#(S_L∩Q)). Multiply by (2L)^s, sum over Q with Proposition 4.1(a), and over L: ‖G₀‖₁ ≤ CΣ_{L≥L₀}L^{2s}(U^εm_k+L₀^{−1/2})#S_L ≤ C(U^εm_k+U^{−κ})M, by L₀ ≥ U^{2κ+2}. ∎

**8.2 The distribution estimate.** Fix j, u; let G = Σ_LΣ_{P∈S_L}a_PF_P with |a_P| ≤ 1, M = M_j, Λ = (2u)^{1/p_*}.

**Proposition 8.3.** For 0 < δ < 1 there is C_δ = C(δ,d,χ) such that

(8.2) |{|G| ≥ λ}| ≤ C_δu^{−1+δ}(1+λ^{−1})M for all λ > 0, (8.3) |{|G| ≥ λ}| ≤ C_δλ^{−p_*(1−δ)}M for λ ≥ Λ.

*Proof of (8.2).* Let ζ = δ/d. For each 𝐁 ∈ 𝔅_L (see (5.3)) with radius ϱ ∈ [1,L] and centre (y₀,r₀), and each P = (y,r) ∈ S_L∩3𝐁, the set {||x−y|−r| ≤ u^ζ} is contained in the shell {||x−y₀|−r₀| ≤ 6ϱ+u^ζ}, where r₀ ≤ 5L. (If S_L∩3𝐁 = ∅ omit 𝐁.) This shell has measure ≤ C(L+u^ζ)^{d−1}(ϱ+u^ζ) ≤ Cu^{dζ}L^{d−1}ϱ. By (5.3) the union 𝒲 of all these shells has measure ≤ Cu^{δ}Σ_LL^{d−1}(2/u)#Ẽ_L ≤ Cu^{−1+δ}M. By Lemma 2.2, ∫_{𝒲^c}|G| ≤ Σ_LΣ_{P∈S_L}∫_{||x−y|−r|>u^ζ}|F_P| ≤ C_{N}u^{−ζN}Σ_LL^{d−1}#S_L ≤ C_δu^{−1}M. By Chebyshev's inequality (8.2) follows.

*Proof of (8.3).* Let λ ≥ Λ and let U be the least power of two with U ≥ λ^{p_*}. Then 2u ≤ λ^{p_*} ≤ U < 2λ^{p_*}. Put E = λ^{2−p_*}. As 1 < p_* < 2, 1 ≤ E ≤ λ^{p_*} ≤ U. By (1.1), (2−p_*)κ = p_*−1, so

(8.4) λ^{−1}E^{−κ} = λ^{−p_*} = λ^{−2}E.

Choose ε = δ/100, and k = k(δ,d) with κ(2/q)^k ≤ ε. Then m_k ≤ E^{−κ}U^{ε}. Use 8.1 with these k, ε and L₀ = U^{C₉}, C₉ = C₉(d,δ).
*Small scales.* Let G_low be the part of G with L < L₀. By Lemma 3.3 with a small ε′ = ε′(d,δ) and Hölder's inequality for the ≤ C_δlg(U) scales, ‖G_low‖_{p_*}^{p_*} ≤ C_δlg(U)^{p_*−1}Σ_{L<L₀}L_0^{ε′p_*}L^{d−1}#S_L ≤ C_δU^{ε}M. So |{|G_low| ≥ λ/(k+3)}| ≤ C_δλ^{−p_*}U^εM.
*Large scales.* By Lemma 8.2 and (8.4), |{|G₀| ≥ λ/(k+3)}| ≤ C_δλ^{−1}U^{2ε}E^{−κ}M = C_δU^{2ε}λ^{−p_*}M (recall U^{−κ} ≤ E^{−κ}). By Lemma 8.1, |{|G_i| ≥ λ/(k+3)}| ≤ C_δλ^{−2}U^{3ε}EM = C_δU^{3ε}λ^{−p_*}M for 1 ≤ i ≤ k.
Altogether |{|G| ≥ λ}| ≤ C_δU^{3ε}λ^{−p_*}M ≤ C_δλ^{−p_*(1−δ)}M, as U < 2λ^{p_*}. ∎

**8.3 Summation.** Let 1 < p < p_* and choose δ with 0 < δ < 1−p/p_*; p₁ = p_*(1−δ) > p. For j ∈ ℤ, u = 2^ν ≥ 1 let G_{j,u} = Σ_LΣ_{P∈S_{L,j,u}}2^{−j−1}c_PF_P. As |c_P| ≤ Γ(P) < 2^{j+1} on S_{L,j,u}, Proposition 8.3 applies to G_{j,u}. Moreover Σ_Pc_PF_P = 2Σ_uΣ_j2^jG_{j,u}. Fix u, put V_j = Λ^{−1}G_{j,u} and, for n ∈ ℤ, V_{j,n} = V_j1_{2^n≤|V_j|<2^{n+1}}. By (8.2) for n < 0 and (8.3) for n ≥ 0, with λ = 2^nΛ, Λ ≥ 1, Λ^{−p₁} = (2u)^{−1+δ},

|{V_{j,n} ≠ 0}| ≤ C_δu^{−1+δ}ϑ_nM_j, ϑ_n = 2^{−n} (n < 0), ϑ_n = 2^{−p₁n} (n ≥ 0).

At a point x let j₀ be the largest j with V_{j,n}(x) ≠ 0. Then Σ_j2^j|V_{j,n}(x)| ≤ 2^{n+1}Σ_{j≤j₀}2^j = 2^{n+2+j₀}. Hence ‖Σ_j2^jV_{j,n}‖_p^p ≤ 4^p2^{np}Σ_{j₀}2^{j₀p}|{V_{j₀,n} ≠ 0}| ≤ C2^{np}ϑ_nu^{−1+δ}Σ_j2^{jp}M_j. The numbers 2^nϑ_n^{1/p} are summable over n ∈ ℤ, since 1 < p < p₁. Therefore

‖Σ_j2^jG_{j,u}‖_p ≤ CΛu^{−(1−δ)/p}(Σ_j2^{jp}M_j)^{1/p} ≤ Cu^{1/p_*−(1−δ)/p}(Σ_{P∈𝒫}Γ(P)^pr_P^{d−1})^{1/p}

by (5.4). The exponent of u is negative. Sum over u = 1,2,4,…. This proves Theorem D. ∎

---

## 9. Spherical measures, Theorem S and the annulus inequality

**Lemma 9.1.** Let d ≥ 3, 1 < p < p_*, and let ψ₀ be a radial Schwartz function on ℝ^d with ψ̂₀ ∈ C_c^∞(ℝ^d∖{0}). Then for every measurable h on ℝ^d×(0,∞)

(9.1) ‖∫₀^∞∫h(y,r)(ψ₀∗σ_r)(·−y)dy dr‖_p ≤ C(∫₀^∞∫|h(y,r)|^pdy r^{d−1}dr)^{1/p},

if d ≥ 4; if d = 3, the same holds for h(y,r) = f(y)k(r). C depends on d, p, ψ₀.

*Proof.* By density we may assume that h is bounded with compact support in ℝ^d×(0,∞) (for d = 3 the same for f and k). The integral over 0 < r < 1 is easy: ‖ψ₀∗σ_r‖₁ ≤ Cr^{d−1}, so by Young and Hölder its norm is ≤ ∫₀¹‖h(·,r)‖_pCr^{d−1}dr ≤ C(∫₀¹‖h(·,r)‖_p^pr^{d−1}dr)^{1/p}.
Let r ≥ 1. We have σ̂_r(ξ) = r^{d−1}B(r|ξ|). Let c₀ < C₀ be such that supp ψ̂₀ ⊂ {2c₀ < |ξ| < C₀/2}, and χ ∈ C_c^∞((c₀,C₀)) real with χ(|ξ|) = 1 on supp ψ̂₀. By (2.2), with γ_±(v) = v^sβ_±⁰(v), |∂^jγ_±(v)| ≤ C_jv^{−j} for v ≥ c₀, we get ψ̂₀(ξ)σ̂_r(ξ) = r^s|ξ|^{−s}Σ_±e(±r|ξ|)ψ̂₀(ξ)γ_±(r|ξ|). The functions ψ̂₀(ξ)γ_±(r|ξ|) have derivatives bounded uniformly in r ≥ 1. Expand them in a Fourier series on a cube of side a₁ = 2C₀ centred at 0: ψ̂₀(ξ)γ_±(r|ξ|) = χ(|ξ|)Σ_{n∈ℤ^d}c_n^±(r)e(⟨n,ξ⟩/a₁), |c_n^±(r)| ≤ C_N(1+|n|)^{−N}. Hence

(9.2) (ψ₀∗σ_r)(·−y) = Σ_±Σ_nc_n^±(r)F^±_{(y−n/a₁,r)}, F̂^±_{(y,r)}(ξ) = r^s|ξ|^{−s}χ(|ξ|)e(−⟨y,ξ⟩±r|ξ|).

Here F^−_P = F_P, and F^+_P is the complex conjugate of F_P (substitute ξ → −ξ and use that χ is real). So Theorem D holds for the functions F^±_P.
For z ∈ ℤ^d, n′ ∈ {1,2,…} and w ∈ [0,1)^d, τ ∈ [0,1) write y = z+w, r = n′+τ. By Minkowski's inequality the part r ≥ 1 of the left side of (9.1) is at most

Σ_±Σ_n∫_{[0,1)^{d+1}}‖Σ_{z,n′}h(z+w,n′+τ)c_n^±(n′+τ)F^±_{(z+w−n/a₁,n′+τ)}‖_pdw dτ.

For fixed n, w, τ the parameters form a 1-separated set (finite, where h ≠ 0), and for d = 3 it is a product set 𝒴×ℛ, with coefficients bounded by C_N(1+|n|)^{−N}|f(z+w)||k(n′+τ)|. By Theorem D the norm is ≤ C_N(1+|n|)^{−N}(Σ_{z,n′}|h(z+w,n′+τ)|^p(n′+τ)^{d−1})^{1/p}. Sum over n and use Hölder's inequality in (w,τ). ∎

**Proof of (Ann_p) in Theorem U.** Let 1 < p < p_*, let K be radial, K ∈ L^p, supp K̂ ⊂ {a ≤ |ξ| ≤ b}, K(x) = k(|x|). Choose a radial ψ₀ as in Lemma 9.1 with ψ̂₀ = 1 on a neighbourhood of this annulus. Then K = ψ₀∗K. For Schwartz f, K∗f = ψ₀∗K∗f = ∫₀^∞∫f(y)k(r)(ψ₀∗σ_r)(·−y)dy dr, because K = ∫₀^∞k(r)σ_rdr. For k bounded with compact support this is clear, and both sides of the desired inequality depend continuously on K ∈ L^p (‖ψ₀∗H∗f‖_p ≤ ‖ψ₀‖₁‖H‖_p‖f‖₁). By Lemma 9.1, ‖K∗f‖_p ≤ C(∫₀^∞|k(r)|^pr^{d−1}dr)^{1/p}‖f‖_p = C′‖K‖_p‖f‖_p.
If m is bounded, radial and supported in the annulus and K = F⁻¹m ∈ L^p, this gives ‖T_m‖_{p→p} ≤ C‖F⁻¹m‖_p. Conversely, if T_m is bounded on L^p, take a Schwartz function f with f̂ = 1 on the annulus. Then T_mf = F⁻¹m, so ‖F⁻¹m‖_p ≤ ‖f‖_p‖T_m‖_{p→p}. ∎

**Proof of Theorem S.** For p = 1 use ‖ψ∗σ_r‖₁ ≤ Cr^{d−1}. Let d ≥ 4, 1 < p < p_*. Let ζ be radial, smooth, supported in {1/2 ≤ |ξ| ≤ 2}, Σ_{l∈ℤ}ζ(2^{−l}ξ) = 1 for ξ ≠ 0, and ψ̂₀ smooth, radial, real, supported in {1/4 < |ξ| < 4}, equal to 1 on supp ζ. The multiplier ψ̂(ξ)ζ(2^{−l}ξ) has a kernel of L¹ norm ≤ Cγ_l, γ_l = 2^{dl} for l ≤ 0 and γ_l = C_N2^{−Nl} for l > 0: rescale to |ξ| ≈ 1; since ψ̂ vanishes of order d at 0, ψ̂(2^lξ)ζ(ξ) and its derivatives are O(2^{dl}) for l ≤ 0. So it suffices to show that (9.1) for ψ₀^{(l)} = 2^{ld}ψ₀(2^l·) holds with the constant C2^{−ld/p′}: then the left side in Theorem S is ≤ CΣ_lγ_l2^{−ld/p′}(…)^{1/p}, and the sum is finite because p′ > 1. Substituting z = rω in the definition, ψ₀^{(l)}∗σ_r(x) = 2^l(ψ₀∗σ_{2^lr})(2^lx). With y′ = 2^ly, r′ = 2^lr, dy dr = 2^{−l(d+1)}dy′dr′,

∫₀^∞∫h(y,r)(ψ₀^{(l)}∗σ_r)(x−y)dy dr = 2^{−ld}∫₀^∞∫h(2^{−l}y′,2^{−l}r′)(ψ₀∗σ_{r′})(2^lx−y′)dy′dr′.

By (9.1) (used for all radii r′ > 0) its L^p norm is ≤ C2^{−ld−ld/p}(∫∫|h(2^{−l}y′,2^{−l}r′)|^pdy′r′^{d−1}dr′)^{1/p} = C2^{−ld−ld/p+2ld/p}(∫∫|h|^pdy r^{d−1}dr)^{1/p}. The exponent is −ld/p′. ∎
In [HNS2], Hypothesis Sph(p,d) is this inequality for ψ = ψ_∘∗ψ_∘ with ψ̂_∘ vanishing of order 100d at 0. So Sph(p,d) holds for d ≥ 4, 1 ≤ p < 2(d+1)/(d+3).

*Remark (d = 3).* For h(y,r) = f(y)k(r) the same proof gives ‖∫₁^∞∫f(y)k(r)(ψ∗σ_r)(·−y)dy dr‖_p ≤ C‖f‖_p(∫₁^∞|k|^pr²dr)^{1/p} for 1 < p < 4/3.

---

## 10. Theorem G: from one annulus and one exponent to all bounded radial multipliers

In this section d ≥ 2, s = (d−1)/2, 1 < p₂ < 2d/(d+1), and (Ann_{p₂}) holds for {a ≤ |ξ| ≤ b} with constant A. Let 1 < p < p₂.

**10.1 Preparations.** *The annulus {1/4 ≤ |ξ| ≤ 4}.* Choose radial ζ_i ∈ C_c^∞(ℝ^d), i ≤ I, with Σζ_i = 1 on {1/4 ≤ |ξ| ≤ 4} and supp ζ_i ⊂ {at_i ≤ |ξ| ≤ bt_i}. If K ∈ L^{p₂} is radial with supp K̂ ⊂ {1/4 ≤ |ξ| ≤ 4}, then K_i = ζ̌_i∗K is radial, ‖K_i‖_{p₂} ≤ C‖K‖_{p₂}, ΣK_i = K, and a dilation of (Ann_{p₂}) applies to K_i. So (Ann_{p₂}) holds for {1/4 ≤ |ξ| ≤ 4}, with another constant. If λ > 0 and supp K̂ ⊂ {λ/4 ≤ |ξ| ≤ 4λ}, then by dilation

(10.1) ‖K∗f‖_{p₂} ≤ Cλ^{−d/p₂′}‖K‖_{p₂}‖f‖_{p₂}.

(Put K₁ = λ^{−d}K(·/λ), f₁ = f(·/λ). Then (K₁∗f₁)(x) = (K∗f)(x/λ) and K̂₁ = K̂(λ·) is supported in {1/4 ≤ |ξ| ≤ 4}. So ‖K∗f‖_{p₂} = λ^{−d/p₂}‖K₁∗f₁‖_{p₂} ≤ Cλ^{−d/p₂}·λ^{−d+d/p₂}‖K‖_{p₂}·λ^{d/p₂}‖f‖_{p₂}.)

*Cutoffs.* Fix a radial real ψ₀ ∈ C_c^∞({|x| ≤ 1/10}) such that ψ̂₀ vanishes of order ≥ 10d at 0 and ψ̂₀ ≠ 0 on 1/4 ≤ |ξ| ≤ 4 (for instance a power of the Laplacian applied to λ₁^dκ₀(λ₁x), κ₀ ∈ C_c^∞ radial, ∫κ₀ = 1, λ₁ large). Let ψ = ψ₀∗ψ₀. Fix a radial η₀ with η̂₀ ∈ C_c^∞({1/2 < |ξ| < 2}) and Σ_{l∈ℤ}η̂₀(2^{−l}ξ)² = 1 for ξ ≠ 0. Let η_* = F⁻¹[η̂₀/ψ̂], a radial Schwartz function with η̂_* supported in {1/2 < |ξ| < 2}. For a function v and l ∈ ℤ let v_l = 2^{ld}v(2^l·). 𝒲^μ is the set of dyadic cubes of ℝ^d of side 2^μ.

We use three bounds.

(10.2) ‖ψ∗H∗f‖_{p₂} ≤ C‖H‖_{p₂}‖f‖_{p₂} for radial H ∈ L^{p₂} and all Schwartz f.

*Proof.* Let Σ_{l∈ℤ}ζ(2^{−l}ξ) = 1 (ξ ≠ 0) with ζ radial, smooth, supported in {1/2 ≤ |ξ| ≤ 2}, and let ζ̃ be radial, smooth, equal to 1 on supp ζ and supported in {1/4 ≤ |ξ| ≤ 4}. The kernel of ψ̂ζ(2^{−l}·) has L¹ norm ≤ Cγ_l, γ_l = 2^{10dl} (l ≤ 0), γ_l = C_N2^{−Nl} (l > 0). Put K_l = F⁻¹[ζ̃(2^{−l}·)Ĥ], a radial function with ‖K_l‖_{p₂} ≤ C‖H‖_{p₂}. Then ψ∗H∗f = Σ_lF⁻¹[ψ̂ζ(2^{−l}·)]∗(K_l∗f), and by (10.1) the norm is ≤ CΣ_lγ_l2^{−ld/p₂′}‖H‖_{p₂}‖f‖_{p₂} ≤ C‖H‖_{p₂}‖f‖_{p₂}. ∎

(10.3) Let μ ≥ 0 be an integer, H radial with support in {|x| ≥ 2^μ}. Then ‖ψ∗H∗g‖₁ ≤ C2^{−μ(d−1)/2}‖H‖₁Σ_{W∈𝒲^μ}|W|‖g1_W‖_∞.

*Proof.* Writing H = ∫_{2^μ}^∞h(r)σ_rdr, ‖H‖₁ = |S^{d−1}|∫|h|r^{d−1}dr, it suffices by Minkowski's inequality to consider σ_r, r ≥ 2^μ, and a function g supported in one cube W ∈ 𝒲^μ. Then ψ∗σ_r∗g is supported in a shell of radius r and width C2^μ about the centre of W, of measure ≤ Cr^{d−1}2^μ. By (2.2), |σ̂_r(ξ)| ≤ Cr^{d−1}(1+r|ξ|)^{−s}, and |ψ̂(ξ)| ≤ C|ξ|^s, so ‖ψ̂σ̂_r‖_∞ ≤ Cr^{s}. The Cauchy–Schwarz inequality gives ‖ψ∗σ_r∗g‖₁ ≤ C(r^{d−1}2^μ)^{1/2}r^{(d−1)/2}‖g‖₂ ≤ Cr^{d−1}2^{μ/2}2^{μd/2}‖g‖_∞ = Cr^{d−1}2^{−μ(d−1)/2}|W|‖g‖_∞. ∎

**Lemma 10.1.** Let θ ∈ (0,1) be given by 1/p = (1−θ)+θ/p₂ and ε₀ = (1−θ)(d−1)/2 > 0. For integers μ ≥ 0, l, for radial H ∈ L^p supported in {|x| ≥ 2^μ}, and for g ∈ L¹∩L^∞,

‖ψ_l∗H_l∗g‖_p ≤ C2^{−με₀}‖H‖_p(Σ_{W∈𝒲^{μ−l}}|W|‖g1_W‖_∞^p)^{1/p}.

*Proof.* By dilation it suffices to take l = 0. The left side is a bilinear expression that is continuous in H ∈ L^p for fixed g ∈ L¹, so by approximation we may assume that H is bounded with compact support; by dominated convergence (replace g by g1_{|x|≤R}) also that g has compact support. Normalize ‖H‖_p = 1 and Σ_W|W|a_W^p = 1, a_W = ‖g1_W‖_∞. For 0 ≤ Re z ≤ 1 let 1/p(z) = 1−z+z/p₂,

H_z = |H|^{p/p(z)}sgn H, g_z = Σ_{W: a_W≠0}a_W^{p/p(z)−1}g1_W, v_z = |v|^{p′(1−1/p(z))}sgn v,

where v is a simple function with ‖v‖_{p′} = 1 and sgn w = w/|w|. H_z is radial with the same support as H. The function Φ(z) = ∫(ψ∗H_z∗g_z)v_zdx is continuous and bounded in the strip and analytic inside. If Re z = 0, then ‖H_z‖₁ = 1, Σ_W|W|‖g_z1_W‖_∞ = 1 and |v_z| ≤ 1, so |Φ(z)| ≤ C2^{−μ(d−1)/2} by (10.3). If Re z = 1, then ‖H_z‖_{p₂} = 1, ‖g_z‖_{p₂} ≤ (Σ_W|W|‖g_z1_W‖_∞^{p₂})^{1/p₂} = 1 and ‖v_z‖_{p₂′} = 1, so |Φ(z)| ≤ C by (10.2) (which extends to f ∈ L^{p₂}). For z = θ we get p(θ) = p, H_θ = H, g_θ = g, v_θ = v. By the three lines theorem |∫(ψ∗H∗g)v| ≤ C2^{−μ(1−θ)(d−1)/2}. Take the supremum over v. ∎

**10.2 Sufficiency for η = η_*.** Let m be bounded and radial and B = sup_{t>0}‖F⁻¹[m(t·)η̂_*]‖_p < ∞. We show ‖T_mf‖_p ≤ CB‖f‖_p for Schwartz functions f such that f̂ has compact support in ℝ^d∖{0}; these are dense in L^p.
Let H^{[l]} = F⁻¹[η̂_*m(2^l·)]; it is radial, ‖H^{[l]}‖_p ≤ B. Let K^{[l]} = 2^{ld}H^{[l]}(2^l·) and f_l = (η_*)_l∗f. The Fourier transforms of ψ_l, K^{[l]}, f_l are ψ̂(2^{−l}ξ), η̂_*(2^{−l}ξ)m(ξ), η̂_*(2^{−l}ξ)f̂(ξ). As ψ̂²η̂_*² = η̂₀²,

(10.4) T_mf = Σ_lψ_l∗ψ_l∗K^{[l]}∗f_l, a finite sum.

*Atoms.* Let 𝖲f(x) = (Σ_l sup_{|y|≤10d2^{−l}}|f_l(x+y)|²)^{1/2}. By Peetre's maximal inequality for band limited functions, the vector-valued maximal inequality of Fefferman and Stein and Littlewood–Paley theory, ‖𝖲f‖_p ≤ C‖f‖_p. 𝖲f is continuous. For j ∈ ℤ let Ω_j = {𝖲f > 2^j}, an open set of finite measure, and Ω_j^* = {M1_{Ω_j} > 100^{−d}}, where M is the uncentred maximal operator over cubes. Ω_j^* is open, contains Ω_j, and |Ω_j^*| ≤ C|Ω_j|. Let 𝒬_j^l be the set of the dyadic cubes Q of side 2^{−l} with |Q∩Ω_j| ≥ |Q|/2 > |Q∩Ω_{j+1}|. If f_l does not vanish identically on Q, then 𝖲f > 0 on Q; hence Q belongs to exactly one 𝒬_j^l. Let 𝒲_j be the set of the maximal dyadic cubes W with 20W ⊂ Ω_j^* (20W is the concentric dilate). These cubes are disjoint, and the cubes 4W, W ∈ 𝒲_j, have bounded overlap, because dist(x,ℝ^d∖Ω_j^*) is comparable to the side of W for x ∈ 4W. If Q ∈ 𝒬_j^l and x ∈ 20Q, then M1_{Ω_j}(x) ≥ |Q∩Ω_j|/|20Q| ≥ 20^{−d}/2 > 100^{−d}. So 20Q ⊂ Ω_j^*, and Q is contained in a unique W ∈ 𝒲_j; the side of W is 2^{−l+μ} with an integer μ ≥ 0. For W ∈ 𝒲_j let A_{l,W,j} = Σ_{Q∈𝒬_j^l,Q⊂W}f_l1_Q. Then f_l = Σ_jΣ_{W∈𝒲_j}A_{l,W,j} (almost everywhere).

For Q ∈ 𝒬_j^l and x ∈ Q∖Ω_{j+1} we have ‖f_l1_Q‖_∞ ≤ sup_{|y|≤10d2^{−l}}|f_l(x+y)| ≤ 𝖲f(x) ≤ 2^{j+1}, and |Q∖Ω_{j+1}| ≥ |Q|/2. Therefore

(10.5) Σ_{W∈𝒲_j}Σ_l‖A_{l,W,j}‖₂² ≤ 2Σ_lΣ_{Q∈𝒬_j^l}∫_{Q∖Ω_{j+1}}sup_{|y|≤10d2^{−l}}|f_l(x+y)|²dx ≤ 2∫_{Ω_j^*∖Ω_{j+1}}(𝖲f)² ≤ C2^{2j}|Ω_j|,

(10.6) Σ_{W∈𝒲_j}|W|‖A_{l(W),W,j}‖_∞^p ≤ 2^{(j+1)p}|Ω_j^*| ≤ C2^{jp}|Ω_j| for every map W ↦ l(W).

We also need, for 1 ≤ τ ≤ 2,

(10.7) ‖Σ_lψ_l∗v_l‖_τ ≤ C(Σ_l‖v_l‖_τ^τ)^{1/τ}.

This is clear for τ = 1. For τ = 2 use Plancherel, |Σψ̂_lv̂_l|² ≤ (Σ|ψ̂_l|)(Σ|ψ̂_l||v̂_l|²) and Σ_l|ψ̂(2^{−l}ξ)| ≤ C. For 1 < τ < 2 interpolate.

*Short and long range.* For W of side 2^{−l+μ} split H^{[l]} = H^{[l],μ,sh}+H^{[l],μ,lg}, the restrictions to |x| ≤ 2^μ and |x| > 2^μ, and K^{[l]} = K^{[l],μ,sh}+K^{[l],μ,lg} accordingly. By (10.4) T_mf = Σ_jG_j+T^{lg}, where G_j is the sum of ψ_l∗ψ_l∗K^{[l],μ,sh}∗A_{l,W,j} over l and W ∈ 𝒲_j, and T^{lg} is the sum of the corresponding long range terms over j, l, W. All these sums converge absolutely in L^p, because only finitely many l occur, ‖K^{[l]}‖_p < ∞ and Σ_{j,W}‖A_{l,W,j}‖₁ = ‖f_l‖₁.

*Short range.* The term with W is supported in 4W ⊂ Ω_j^*, because ψ_l∗ψ_l and K^{[l],μ,sh} are supported in |x| ≤ (4/10)2^{−l} and |x| ≤ 2^{μ−l} = side(W). By the bounded overlap of the 4W and (10.7) with τ = 2,

‖G_j‖₂² ≤ CΣ_{W∈𝒲_j}‖Σ_lψ_l∗ψ_l∗K^{[l],μ,sh}∗A_{l,W,j}‖₂² ≤ C sup_{l,μ}‖ψ̂·(H^{[l],μ,sh})^‖_∞²Σ_{W∈𝒲_j}Σ_l‖A_{l,W,j}‖₂².

For radial H ∈ L^p, H(x) = h(|x|), |Ĥ(ξ)| = |∫h(r)r^{d−1}B(r|ξ|)dr| ≤ C‖H‖_p(∫₀^∞(1+r|ξ|)^{−sp′}r^{d−1}dr)^{1/p′} = C‖H‖_p|ξ|^{−d/p′}, because sp′ > d for p < 2d/(d+1). As ψ̂ vanishes to high order at 0, ‖ψ̂Ĥ‖_∞ ≤ C‖H‖_p. With (10.5), ‖G_j‖₂² ≤ CB²2^{2j}|Ω_j|. Since |supp G_j| ≤ C|Ω_j|, Hölder's inequality gives

(10.8) ‖G_j‖_τ^τ ≤ CB^τ2^{jτ}|Ω_j| for 0 < τ ≤ 2.

This implies ‖Σ_jG_j‖_p^p ≤ CB^pΣ_j2^{jp}|Ω_j| ≤ CB^p‖𝖲f‖_p^p ([HNS, Lemma 2.2]). For completeness: let G_{j,n} = G_j1_{B2^{j+n}≤|G_j|<B2^{j+n+1}}. For fixed n and x the non-zero numbers |G_{j,n}(x)| lie in different intervals [B2^{j+n},B2^{j+n+1}), so |Σ_jG_{j,n}|^p ≤ CΣ_j|G_{j,n}|^p, and by Chebyshev and (10.8) with τ = p/2 and τ = 2, ‖Σ_jG_{j,n}‖_p^p ≤ CΣ_jB^p2^{(j+n)p}min(2^{−np/2},2^{−2n})|Ω_j|. The factors 2^{np}min(2^{−np/2},2^{−2n}) decrease geometrically as |n| → ∞. Sum over n.

*Long range.* For fixed l and W the functions A_{l,W,j}, j ∈ ℤ, W ∈ 𝒲_j, have disjoint supports. Let A_{l,W} = Σ_{j: W∈𝒲_j}A_{l,W,j}, so ‖A_{l,W}‖_∞^p ≤ Σ_{j:W∈𝒲_j}‖A_{l,W,j}‖_∞^p. By Minkowski's inequality in μ and (10.7) with τ = p,

‖T^{lg}‖_p ≤ CΣ_{μ≥0}(Σ_l‖ψ_l∗K^{[l],μ,lg}∗Σ_{W∈𝒲^{μ−l}}A_{l,W}‖_p^p)^{1/p}.

Apply Lemma 10.1 with H = H^{[l],μ,lg}, H_l = K^{[l],μ,lg}, ‖H‖_p ≤ B (g = Σ_WA_{l,W} is bounded and rapidly decreasing). With l(W) defined by side(W) = 2^{μ−l(W)},

‖T^{lg}‖_p ≤ CBΣ_{μ≥0}2^{−με₀}(Σ_jΣ_{W∈𝒲_j}|W|‖A_{l(W),W,j}‖_∞^p)^{1/p} ≤ CBΣ_{μ≥0}2^{−με₀}(Σ_j2^{jp}|Ω_j|)^{1/p} ≤ CB‖𝖲f‖_p

by (10.6). So ‖T_mf‖_p ≤ CB‖f‖_p.

**10.3 Arbitrary η and necessity.** For a Schwartz function η the Fourier transform of η(t·) is t^{−d}η̂(ξ/t). Hence T_m[η(t·)](x) = F⁻¹[m(t·)η̂](tx) and

(10.9) t^{d/p}‖T_m[η(t·)]‖_p = ‖F⁻¹[m(t·)η̂]‖_p.

*Necessity.* ‖T_m[η(t·)]‖_p ≤ ‖T_m‖_{p→p}‖η(t·)‖_p = ‖T_m‖_{p→p}t^{−d/p}‖η‖_p.
*Sufficiency.* Let η ≢ 0 and B_η = sup_t‖F⁻¹[m(t·)η̂]‖_p < ∞. Choose ϑ ∈ C_c^∞(ℝ^d∖{0}) such that φ₀ = ϑη̂ ≢ 0. Then sup_t‖F⁻¹[φ₀m(t·)]‖_p ≤ CB_η. As m is radial, for a rotation R and λ > 0 we have φ₀(λRξ)m(tξ) = [φ₀m((t/λ)·)](λRξ), so sup_t‖F⁻¹[φ₀(λR·)m(t·)]‖_p ≤ C_λB_η. For each ξ₀ ∈ supp η̂_* there are λ, R with φ₀(λRξ₀) ≠ 0. By compactness there are finitely many (λ_i,R_i) with ζ₀ = Σ_i|φ₀(λ_iR_i·)|² > 0 on supp η̂_*. Now η̂_*m(t·) = Σ_i[(η̂_*/ζ₀)φ₀(λ_iR_i·)‾]·[φ₀(λ_iR_i·)m(t·)]; the first factors are in C_c^∞. So sup_t‖F⁻¹[η̂_*m(t·)]‖_p ≤ CB_η, C independent of m, and 10.2 gives ‖T_m‖_{p→p} ≤ CB_η. This proves Theorem G. ∎

---

## 11. End of the proof of Theorem U; the question N157

Let d ≥ 3 and 1 < p < p_* = 2(d+1)/(d+3). By Section 9, (Ann_{p₂}) holds for every p₂ ∈ (p,p_*), and p_* < 2d/(d+1). By Theorem G, (Char_p) holds. ∎

**Relation to the sheet N157.** The question asks for (Char_p), and in particular for the annulus statement, for all d ≥ 2 and 1 < p < 2d/(d+1).
* Answered here, affirmatively: d ≥ 3 and 1 < p < 2(d+1)/(d+3). For d = 3 this is 1 < p < 4/3 (before: a restricted strong type estimate for p < 13/12 for compactly supported m); for d = 4, 1 < p < 10/7 (before: p < 6/5, and p < 36/29 for compactly supported m); for d ≥ 5 the bound 2−4/(d+3) replaces 2−4/(d+1).
* Theorem G: in every dimension the first question follows from the second ("in particular") one.
* Not answered here: d ≥ 3 and 2(d+1)/(d+3) ≤ p < 2d/(d+1); d = 2. (Two unrefereed 2026 preprints of X. Lai treat these cases; they are not used here.)
* The restriction on p comes only from Section 3 (Lemmas 3.2 and 3.3): ℓ² decoupling is used at its critical exponent q = 2(d+1)/(d−1), and for smaller q > 2d/(d−1) this argument loses a power of the scale.

---

## 12. Consequences for N160, N159(b), N219

**12.1 d ≥ 4, N160.** Theorem S: Hypothesis Sph(p,d) of [HNS2] holds for d ≥ 4 and 1 ≤ p < 2(d+1)/(d+3). Known before: 1 ≤ p < 2(d−1)/(d+1) [HNS, Cor. 3.2]. Remaining: 2(d+1)/(d+3) ≤ p < 2d/(d+1).

**12.2 d ≥ 4, N159(b).** [HNS2, Corollary 1.3]: "Let d ≥ 2 and p₁ > 1, and suppose that Hypothesis Sph(p₁,d) holds. Let ρ_λ be as in (1.5). If λ = d(1/p−1/2)−1/2 and 1 < p < p₁ then ‖F⁻¹[ρ_λf̂]‖_{L^{p,∞}(ℝ^{d+1})} ≤ C_p‖f‖_{L^p(ℝ^{d+1})}." With 12.1: the weak type endpoint (b) holds for d ≥ 4 and 1 < p < 2(d+1)/(d+3). In the same way [HNS2, Theorem 1.1 and Corollary 1.4] hold for these d, p (with Lorentz spaces L^{p,ν}, p ≤ ν ≤ ∞). For d ≥ 4 this gives a second proof of (Char_p).

**12.3 d ≥ 4, N219.** *Claim:* for d ≥ 4, 2(d+1)/(d−1) < q₁ < ∞ and σ = d(1/2−1/q₁)−1/2, ‖e^{it√−Δ}f‖_{L^{q₁}(ℝ^d×[1,2])} ≤ C‖f‖_{L^{q₁}_σ(ℝ^d)}, with no loss of ε derivatives; the known range was q₁ > 2(d−1)/(d−3).
*Proof.* [HNS, Theorem 10.1] is the (stronger) estimate with ℓ¹ sums of Littlewood–Paley pieces on the left and (Σ_k2^{kσq₁}‖P_kf‖_{q₁}^{q₁})^{1/q₁} on the right, for q₁ > 2(d−1)/(d−3). Its proof in [HNS, §10] consists of Lemma 10.2 (d ≥ 2), a duality, Proposition 10.3, and an atomic decomposition which works for all exponents. The restriction on the exponent p = q₁′ enters only in Proposition 10.3, through [HNS, Lemma 6.2]. That lemma holds for 1 < p < 2(d+1)/(d+3), d ≥ 4, in the following form.

**Lemma 12.1.** Let d ≥ 4, 1 < p < 2(d+1)/(d+3), and ψ as in [HNS, §3]. There is ε₀ > 0 such that for all integers μ ≥ 0 and all measurable h

‖∫_{2^μ}^∞∫h(y,r)(σ_r∗ψ)(·−y)dy dr‖_p ≤ C2^{−με₀}2^{μd/p}(∫_{2^μ}^∞Σ_{W∈𝒲^μ}sup_{y∈W}|h(y,r)|^pr^{d−1}dr)^{1/p}.

*Proof.* As Lemma 10.1. Let p < p₂ < 2(d+1)/(d+3), 1/p = 1−θ+θ/p₂, |W| = 2^{μd}. For p = 1 the inequality holds with the gain 2^{−μ(d−1)/2}, by the proof of (10.3) for each r and W. For p₂ it holds without gain by Theorem S and ∫_W|h(y,r)|^{p₂}dy ≤ |W|sup_W|h(·,r)|^{p₂}. We may assume that h is bounded with compact support, since such functions are dense in the space with the norm on the right. Interpolate with h_z(y,r) = h(y,r)a_W(r)^{p/p(z)−1} for y ∈ W, a_W(r) = sup_W|h(·,r)|, which gives ε₀ = (1−θ)(d−1)/2. ∎

With Lemma 12.1 in place of [HNS, Lemma 6.2] the proof in [HNS, §10] applies verbatim. ∎

**12.4 d = 3.** *Nothing follows for N160, N159(b), N219 from this note.* These problems need the inequality of Theorem S for arbitrary h(y,r). For d = 3 it is proved here only for products f(y)k(r): the product structure is used in Lemma 7.1, on which Lemma 7.4 and hence Lemma 7.5 rest. For arbitrary sets of parameters the estimate of Lemma 7.4(a) is false: for the points P_n = (nθ,L+n), 1 ≤ n ≤ N ≤ L, θ ∈ S², on a light ray and equal coefficients one has u ≤ C and Σ_{D≤|P−P′|<2D}K₁(P,P′) ≥ cL²N ≥ c′M_L for every dyadic D ≤ N/4. So a different treatment of the far pairs would be needed for d = 3.

---

## 13. Literature, novelty and credit

*Read:* [BD] (introduction, Theorem 1.2), [HNS] (complete), [HNS2] (Sections 1–4), Lai's preprint (complete), Cladek's paper (introduction), Seeger's notes (Conjectures II–V, Theorem 6.1), Gan–He–Li–Wu arXiv:2502.05973v2 (introduction). *Searched* (December 21, 2026): web search for the statements of Theorems U and S and for endpoint local smoothing in d ≥ 4; arXiv API for "radial Fourier multipliers", "radial multipliers", "endpoint local smoothing", "cone multipliers", "quasiradial". No statement covering the claims below was found.

* **Theorem U, D: NEW AS FAR AS WE CAN TELL** as results that depend on refereed work only. The stronger range p < 2d/(d+1) is claimed for the annulus part in the unrefereed preprint of X. Lai, conditionally on two unrefereed estimates.
* **Theorem S (d ≥ 4), 12.2, 12.3: NEW AS FAR AS WE CAN TELL.** The preprint treats product coefficients only; for d ≥ 4 its method does not need them. Roos–Seeger (arXiv:2511.11283v2, May 2026) still quote p > 2(d−1)/(d−3) as the endpoint range.
* **Theorem G: a short addition to [HNS, §7]; no published statement was found.** With Hypothesis Sph(p₁,d) (arbitrary h) in place of (Ann_{p₂}) the conclusion is [HNS2, Corollary 1.4]. Seeger's notes state that for the multiplier theorems the main inequality is needed "only for tensor product functions", and that the proof of the annulus conjecture "would likely lead to a simple characterization of all radial" multipliers. New is that (Ann_{p₂}) at a single exponent, for band limited kernels, suffices as a black box; the proof is the interpolation in Lemma 10.1 and the bound (10.2).

*What is taken from Lai's preprint 2612.04130v2:* the scheme "density sets with weights W_L, local decomposition with masks, global L² sum, choice of U at the level λ" (his Sections 3, 5, 8, 9); Proposition 4.1 corresponds to his Proposition 5.1, Lemma 4.2 to his (5.12), Lemma 3.2 to his Lemma 4.2; Section 7 follows his Sections 6 and 7, with the same parameters. The representation of spherical means in polar Fourier coordinates is also used in his preprint on the plane (Hexagon 2612.04146v2).
*What is different here:* (1) The local smoothing and square function inputs are replaced by ℓ² decoupling at the critical exponent (Lemma 3.2); this needs no local smoothing estimate as a separate input. (2) By the isometry (2.3) the L² theory on S×ℝ is exact; the curvature error appears only in L¹ (Lemma 2.4), scalar products reduce to stationary phase on the sphere (Lemma 2.3), and only internal tangencies occur in Section 7. (3) The masks act pointwise in (ω,t). This removes the Taylor expansion of the cutoffs; the comparison (4.7) is needed in L¹ only. (4) Arbitrary coefficients for d ≥ 4. (5) Theorem G.

**References.** [BD] J. Bourgain, C. Demeter, Ann. of Math. 182 (2015), 351–389. [HNS] Y. Heo, F. Nazarov, A. Seeger, *Radial Fourier multipliers in high dimensions*, Acta Math. 206 (2011), 55–92. [HNS2] Y. Heo, F. Nazarov, A. Seeger, *On radial and conical Fourier multipliers*, J. Geom. Anal. 21 (2011), 96–117. L. Cladek, *Radial Fourier multipliers in ℝ³ and ℝ⁴*, Anal. PDE 11 (2018), 467–498. A. Seeger, *Notes on radial and quasiradial Fourier multipliers* (version of July 1, 2018). X. Lai, Hexagon preprints 2612.04130v2 and 2612.04146v2 (19 December 2026).

---

## 14. What an auditor should attack hardest

1. **Lemma 3.2**, in particular (3.5): that after removing the masks of the coarser caps the remaining function still has Fourier support in the finer sectors, so that Lemma 1.1 applies with D₀ = D_{l−1}, D = D_l; and the count of the pairs (θ⃗,τ).
2. **Proposition 4.1, Steps 3 and 4**: the order D ≪ X ≪ T ≪ Z_i; that non-dense indices have mass ≤ AH for all H ∈ [H₀,T]; that the comparison (4.7) is used in L¹ only.
3. **Lemma 2.4**: uniformity in L; the error L^{s−1/2}N.
4. **Lemma 7.5**: the induction on the number of groups, with a constant independent of this number, and that M_t occurs only once on the right.
5. **Section 8.3**: that the bounds are summable in u, n and j exactly for p < p_*.
6. **Section 9**: that for d = 3 all reductions preserve the product structure (the Fourier coefficients c_n^±(r) depend on r only).

---

## 15. Proposed text for the sheets

**N157 (LaTeX).**

```latex
\item \emph{Range of decoupling (project note, December 2026).} For $d\ge3$ and $1<p<\frac{2(d+1)}{d+3}$ the characterization holds: for radial $m$ supported in a fixed annulus, $T_m$ is bounded on $L^p(\R^d)$ iff $\cF^{-1}m\in L^p(\R^d)$, and for every bounded radial $m$ and every Schwartz $\eta\not\equiv0$, $\|T_m\|_{L^p\to L^p}\asymp\sup_{t>0}t^{d/p}\|T_m[\eta(t\cdot)]\|_p$. The proof follows the scheme of X.~Lai \cite{La1} (preprint, conditional on unrefereed estimates, all $p<\frac{2d}{d+1}$ for multipliers supported in an annulus); the unrefereed inputs are replaced by the $\ell^2$ decoupling theorem of Bourgain and Demeter \cite{BD}. In addition: in every dimension $d\ge2$ the annulus inequality at one exponent $p_2<\frac{2d}{d+1}$ implies the characterization for all bounded radial $m$ and all $1<p<p_2$.
\item \emph{What remains} (refereed inputs only): $d\ge3$ and $\frac{2(d+1)}{d+3}\le p<\frac{2d}{d+1}$; for $d=2$ see \cite{La2}.
```

**N160.** "For d ≥ 4 Hypothesis Sph(p,d) holds for 1 ≤ p < 2(d+1)/(d+3) (project note, from decoupling). Remaining: d = 3, 1 < p < 3/2; d ≥ 4, 2(d+1)/(d+3) ≤ p < 2d/(d+1)."
**N159(b).** "For d ≥ 4 the weak type endpoint holds for 1 < p < 2(d+1)/(d+3), by [HNS2, Cor. 1.3] and N160."
**N219.** "For d ≥ 4 the endpoint estimate holds for p > 2(d+1)/(d−1), by N160 and the method of [HNS, §10]."
Bibliography entries: see the references in Section 13.

---

## Errata after the audit (22 December 2026)

No argument changes. (F1–F4: `audit_hostile_A1.md`, Section 5.)

* **F1 (Section 1.2, quotation of [BD, Theorem 1.2]).** In arXiv:1403.5335 the truncated cone is {(ξ,|ξ|): 1 ≤ |ξ| ≤ 2}, not 1 ≤ |ξ|² ≤ 2. In Case 1 of Lemma 1.1 the functions live over 1.1 ≤ |ξ| ≤ 1.32, which is contained in both sets.
* **F2 (Theorem S).** Add: the double integral converges absolutely at every point. Since |ψ∗σ_r(x)| ≤ C_N(1+||x|−r|)^{−N}, Hölder's inequality reduces this to ∫₁^∞ r^{(d−1)(2−p′)}dr < ∞, and p′ > 2d/(d−1) > 2+1/(d−1). For general h with finite right side the inequality follows from the case of bounded h with compact support by dominated convergence and Fatou's lemma.
* **F3 (Section 13, literature).** Add: S. Lee, K. M. Rogers, A. Seeger, *Square functions and maximal operators associated with radial Fourier multipliers* (arXiv:1207.6582), Theorem 1.4: a sufficient condition with Besov norms B²_{α,q} for 1 < p < 2(d+1)/(d+3), d ≥ 2; they call the extension of the characterization of [HNS] "an interesting open problem". A. Seeger, Problem 10 in arXiv:1701.06637: with the weight r^{d−1+ε} the inequality of Theorem S follows from decoupling for p ≤ 2(d+1)/(d+3); new in Theorem S is the removal of the loss for p < 2(d+1)/(d+3). J. Kim (arXiv:1511.00019, 1501.07669, 1602.05978): quasiradial multipliers and maximal operators in the range of [HNS], and sufficient Besov conditions in the range of Lee, Rogers and Seeger.
* **F4 (Section 15).** The proposed texts for the sheets are superseded by the texts on the sheets N157, N159, N160, N219.
* **Remark on the exponents.** In Sections 4–9 and 12 the exponent q enters only through Lemmas 3.2 and 3.3 and the relations κ = 1/(q−2), p_* = q′, (2−p_*)κ = p_*−1. So the results hold for every exponent q ≥ 2d/(d−1) for which the assertions of Lemmas 3.2 and 3.3 are known (with an arbitrarily small loss), with q′ in place of 2(d+1)/(d+3). For q = 2d/(d−1) see `constructor_B.md`, Proposition 4.2.
