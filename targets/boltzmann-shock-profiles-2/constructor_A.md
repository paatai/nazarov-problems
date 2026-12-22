Curated by Paata Ivanisvili

# Constructor A (second folder) — shock profiles of the Boltzmann equation for hard spheres at every Mach number, with uniform moment bounds (problem N183)

Started 04:34 PT, Tuesday 22 December 2026; end time in MAIN_READY.txt.

**STATUS: PROVED [claimed; audit pending].** Theorem 5 is the statement of `../boltzmann-shock-profiles/blind_statements_A2.md`; the proof below was found and written without access to the proof in that folder (files with the ending A2 or B2 were not opened, except the statements). Theorem 6 (bounds of all moments, entropy bound for the density) is additional. Not claimed: uniqueness, monotonicity, smoothness or stability of the profile; a pointwise bound of the density; other collision kernels.

---

## 1. Claims

> **Setting.** v = (ξ,v_⊥) ∈ ℝ×ℝ², e₁ = (1,0,0). For v,v_* ∈ ℝ³, σ ∈ S²: v′ = (v+v_*)/2+|v−v_*|σ/2, v′_* = (v+v_*)/2−|v−v_*|σ/2; dσ is the normalized surface measure. Q⁺(f,f)(v) = ∬|v−v_*|f′f′_*dσdv_*, ν(f)(v) = ∫|v−v_*|f_*dv_*, Q(f,f) = Q⁺(f,f)−ν(f)f. Equation:
> (1) ξ∂_xf = Q(f,f), x ∈ ℝ, v ∈ ℝ³.
> *Mild solution*: f ≥ 0 is measurable on ℝ×ℝ³; for almost every v the functions Q⁺(f,f)(·,v) and (ν(f)f)(·,v) are in L¹_loc(ℝ), f(·,v) is, after a change on a null set, locally absolutely continuous, and (1) holds for almost every x.
>
> Let ρ₋,u₋,T₋ > 0 with u₋² > (5/3)T₋, let (ρ₊,u₊,T₊) be the other solution, with ρ₊,T₊ > 0, of the jump conditions ρ₊u₊ = ρ₋u₋, ρ₊(u₊²+T₊) = ρ₋(u₋²+T₋), u₊²+5T₊ = u₋²+5T₋, let M_±(v) = ρ_±(2πT_±)^{−3/2}exp(−|v−u_±e₁|²/2T_±), and j = ρ₋u₋, P = ρ₋(u₋²+T₋), E = ρ₋u₋(u₋²+5T₋), a = P/j.
>
> **Theorem 5.** (1) has a mild solution f with f > 0 almost everywhere such that:
> (a) f depends on v_⊥ only through |v_⊥|; for a.e. x: ∫ξf dv = j, ∫ξ²f dv = P, ∫ξ|v|²f dv = E.
> (b) ∫|v|²f(x,v)dv ≤ C₀P for a.e. x, C₀ an absolute constant. ρ(x) = ∫f dv satisfies j²/P ≤ ρ(x) < ∞ for a.e. x, ρ ∈ L¹_loc(ℝ), and ∫_ℝ∭|v−v_*|(f′f′_*−ff_*)log(f′f′_*/(ff_*))dσdvdv_*dx < ∞.
> (c) As x → −∞ (sign −) and x → +∞ (sign +): ∫ψf(x,v)dv → ∫ψM_±dv for every continuous ψ with compact support in {ξ ≠ 0}; and for every ϵ > 0 the measure of {x ∈ [y,y+1]: ‖f(x,·)−M_±‖_{L¹(ℝ³)} > ϵ} tends to 0 as y → ∓∞ (y → −∞ for M₋, y → +∞ for M₊).
>
> **Theorem 6 (more bounds).** The solution of Theorem 5 can be chosen such that in addition:
> (d) for every real s ≥ 2 and a.e. x: ∫|v|^sf(x,v)dv ≤ C_sPa^{s−2}, where C_s depends only on s. In particular |∫ξ|v|^sf dv| ≤ C_{s+1}Pa^{s−1}.
> (e) There are R₁, C₁, depending only on (j,P,E), such that ∫_Iρ dx ≤ C₁(1+|I|) for every interval I, and ∫_ℝρ log₊(ρ/R₁)dx ≤ C₁.
> (f) ∫|v|³f(x,v)dv ≥ c₁ > 0 for a.e. x, c₁ depending only on (j,P,E).
>
> **Lemma S (weak limits, axially symmetric form of S2).** Let μ be a finite measure on ℝ³ with ∫|v|dμ < ∞, invariant under rotations about e₁. Let Π be the image of |v−v_*|μ(dv)μ(dv_*)dσ in the variables (v,v_*,v′,v′_*), let Π′ be the image of Π under (v,v_*,v′,v′_*) ↦ (v′,v′_*,v,v_*), and suppose ∫(dΠ/dλ−dΠ′/dλ)log(dΠ/dΠ′)dλ < ∞, λ = Π+Π′. Then μ is a multiple of a Dirac mass or absolutely continuous with respect to dv.

There is no smallness condition.

**Claim ledger.**

| id | claim | tag | where |
|---|---|---|---|
| T5 | existence of the profile, (a)–(c) | [proved] | §§3–8 |
| T6 | (d)–(f) | [proved] | §§5, 7 |
| S1 | energy bound for smooth solutions | [proved] | Prop. 5.3; the proof for (1) itself is the same without the truncations |
| S | Lemma S | [proved] | §7.1 |
| FS | finite systems: orbit between two rest points (Theorem 2 of `../boltzmann-shock-profiles/constructor_A.md`) | [known in this project; proof included] | §4 |

**External input:** only textbook facts (local stable manifold theorem, singular homology, lower semicontinuity of convex functionals of measures). No averaging lemma, no result on the regularity of Q⁺, no fixed point theorem in function spaces.

**Idea.** All bounds come from three exact properties of hard spheres in ℝ³. (i) In a collision ξ′ is uniformly distributed on an interval of length |v−v_*| (Archimedes). So the factor |v−v_*| of the kernel cancels, and the gain term, integrated over v_⊥, is bounded for every value of ξ, also at ξ = 0. (ii) The test function |ξ| has the flux ∫ξ|ξ|f, which lies in [−P,P] whatever f is, and its production is at least c∬ff_*|v−v_*|²−CρP. (iii) The dissipation of the moment |v|^s controls its flux. In the variable y with dy = ρdx, (ii) gives ∫_Y∫|v|²f ≤ CP(1+|Y|); with (i) this becomes a pointwise bound for the energy; with (iii) all moments follow. Since a fixed amount of energy has to be transported at every x, cold dense gas can fill only a bounded number of mean free paths, and it produces much entropy; so ρ is bounded in L log L. For the existence, f is discretized in the variables (ξ,|v|²), in which all conservation laws are linear; so a lattice has exact collisions.

*Conventions.* C, c > 0 are absolute constants, C_s, c_s depend only on s; they may change from line to line. If they depend on (j,P,E) this is said. g := |v−v_*|, r := g/2, 𝓔 := |v|²+|v_*|², V := (v+v_*)/2, m := (ξ+ξ_*)/2. "Symmetric" means invariant under rotations about e₁. E_σ, P_σ: expectation and probability for σ uniform on S².

---

## 2. Collisions of hard spheres

If e is a unit vector then σ·e is uniformly distributed on [−1,1] (Archimedes). Hence:

(2.1) ξ′ = m+rσ₁ is uniformly distributed on [m−r,m+r], ξ′_* = 2m−ξ′; and |v′|² = 𝓔/2+2r|V|μ with μ uniform on [−1,1], where 2r|V| ≤ 𝓔/2 because |V|²+r² = 𝓔/2.

(2.2) E_σ(|ξ′|+|ξ′_*|) ≥ E_σ|ξ′−ξ′_*| = 2rE_σ|σ₁| = r.

(2.3) For ψ ≥ 0: gE_σψ(v′) = ∫_{m−r}^{m+r}E_σ[ψ(v′)|ξ′ = t]dt ≤ ∫_{|t|≤√𝓔}sup{ψ(w): w₁ = t, |w| ≤ √𝓔}dt.

(2.4) P_σ(|ξ′| < δ) ≤ δ/r, P_σ(|v′_⊥| < δ) ≤ P_σ(|v′·e₂| < δ) ≤ δ/r, P_σ(|v′| < δ) ≤ 4δ²/r².
(The last one: if |V| ≤ r/2, then |v′| ≥ r/2. If |V| ≥ r/2, use the law of |v′|² in (2.1): the probability is ≤ δ²/(4r|V|).) The same holds for v′_*.

(2.5) For s ≥ 2: E_σ(|v′|^s+|v′_*|^s) ≤ (4/(s+2))𝓔^{s/2}.
(By (2.1) the left side is twice the mean of z^{s/2} on an interval with centre 𝓔/2 contained in [0,𝓔]. By convexity it is at most twice the mean over [0,𝓔].)

(2.6) *The kernel K.* For s ≥ 2 there is C_s with ∫_{|t|≤√𝓔}|t|^{−1}sup_{|t|≤z≤√𝓔}(z^se^{−τz/2|t|})dt ≤ C_s𝓔^{s/2}K(τ), K(τ) := (1+log₊(1/τ))e^{−τ/4}, τ > 0.
(Put t = √𝓔t′, z = √𝓔ζ; the factor is 𝓔^{s/2}. For t′ ≤ τ, ζ^se^{−τζ/2t′} ≤ e^{−τ/4}ζ^se^{−τζ/4t′} ≤ C_se^{−τ/4}(t′/τ)^s since ζ ≥ t′, and ∫₀^τ(t′/τ)^sdt′/t′ = 1/s. For τ < t′ ≤ 1 the supremum is ≤ 1, and ∫_τ^1dt′/t′ = log(1/τ).)

*Entropy.* For A,B > 0 and L ≥ 2
(2.7) (A−B)log(A/B) ≥ ½log L·(A−LB).
(If A ≤ LB the right side is ≤ 0. Otherwise the left side is ≥ (1−1/L)A log L.)

---

## 3. The approximating finite systems

**3.1. Reduced variables.** For a symmetric function or measure use z = z(v) := (ξ,|v|²) ∈ Par := {(ξ,e): e ≥ ξ²}. For z = (ξ,e) ∈ Par let κ_z be the uniform probability measure on the ring {v: v₁ = ξ, |v|² = e}. If f is symmetric, f dv = πf dξde, since dv = ½dξ d(|v_⊥|²)dϕ. In a collision *all conservation laws are linear in z*: z(v)+z(v_*) = z(v′)+z(v′_*).
For Z ∈ ℝ², w ∈ ℝ² with (Z±w)/2 ∈ Par let v ~ κ_{(Z+w)/2}, v_* ~ κ_{(Z−w)/2}, σ be independent, and w′ := z(v′)−z(v′_*). Let 𝒲_Z(dw,dw′) := dw·E[g1_{w′∈dw′}] on ℝ²×ℝ² (zero if (Z±w)/2 ∉ Par).

**Lemma 3.1.** *For every Z the measure 𝒲_Z is invariant under (w,w′) ↦ (w′,w), (w,w′) ↦ (−w,w′) and (w,w′) ↦ (w,−w′). It does not charge ℓ×ℝ² and ℝ²×ℓ for a line ℓ.*
*Proof.* The measure g dvdv_*dσ is invariant under (v,v_*,σ) ↦ (v′,v′_*,(v−v_*)/g). In the variables z it is a constant times dZ𝒲_Z(dw,dw′) after integration over the angles. So the first symmetry holds for a.e. Z. For φ,ψ ∈ C_c(ℝ²) the function Z ↦ ∬φ(w)ψ(w′)𝒲_Z(dw,dw′) is continuous, because the law of w′ depends continuously on (Z,w) as long as the rings exist, and {w: (Z+w)/2 ∈ ∂Par or (Z−w)/2 ∈ ∂Par} is a null set. So it holds for every Z. The other two are obvious (exchange of v,v_*, and σ → −σ). 𝒲_Z(ℓ×ℝ²) = 0 as dw(ℓ) = 0; then use the first symmetry. ∎

**3.2. Lattice and rates.** Let n be a large integer, N := n, η := 1/n, κ_n := n^{−n}, and let ϵ = ϵ_n > 0 be so small that all finitely many requirements below hold ("ϵ small" always means: smaller than a positive number depending on n). Let
D_n := {(ξ,e): |ξ| ≥ η, e ≥ ξ²+η², e ≤ N²}, 𝖵 = 𝖵_n := {z ∈ ϵ(ℤ+½)×ϵℤ: z+[−2ϵ,2ϵ]² ⊂ D_n}.
This is a finite set, symmetric under ξ → −ξ. For i ∈ 𝖵 write i = (ξ_i,e_i), |v_i| := √e_i. Let □ := [−ϵ,ϵ)². For i,j,k,l ∈ 𝖵 with i+j = k+l =: Z put
(3.1) Γ_{ij}^{kl} := (2ϵ)^{−2}𝒲_Z((i−j+□)×(k−l+□)), and Γ_{ij}^{kl} := 0 if i+j ≠ k+l.
By Lemma 3.1 Γ_{ij}^{kl} = Γ_{kl}^{ij} = Γ_{ji}^{kl} = Γ_{ij}^{lk}.
*Meaning.* Given i,j, choose h ∈ □ uniformly, v ~ κ_{i+h/2}, v_* ~ κ_{j−h/2} and σ. For i,j ∈ 𝖵 these rings lie in D_n. The outcome w′ lies in exactly one of the cells k−l+□ with k+l = i+j; then |z(v′)−k| ≤ ϵ, |z(v′_*)−l| ≤ ϵ. The collision is *allowed* if k,l ∈ 𝖵; let 𝒜 be this event. So for every function φ on 𝖵
(3.2) Σ_{k,l}Γ_{ij}^{kl}(φ_k+φ_l−φ_i−φ_j) = 𝐄_{ij}[g1_𝒜(φ_k+φ_l−φ_i−φ_j)],
where 𝐄_{ij} is the expectation over h, the two angles and σ. If ϵ is small, then 𝒜 contains the event
𝒜₀ := {|ξ′|,|ξ′_*| ≥ 2η; |v′_⊥|,|v′_{*⊥}| ≥ 2η; |v′|²,|v′_*|² ≤ N²−1}.
By (2.4) and (2.1)
(3.3) P_σ(𝒜^c) ≤ 8η/r+2N^{−2}+2λ² if |v|,|v_*| ≤ N and min(|v|,|v_*|) ≤ λN.
(The first four conditions cost at most 2η/r each. With H := (N²−1−𝓔/2)/(2r|V|), P_σ(|v′|² > N²−1) = ½(1−H)₊, and H ≥ (N²−1)/(𝓔/2)−1 ≥ 2(1−N^{−2})/(1+λ²)−1 ≥ 1−2λ²−2N^{−2}.) If |v_*| ≤ |v|/A the same proof gives (3.3) with λ = 1/A.

**3.3. The system.** For F = (F_i) ∈ [0,∞)^𝖵 put ρ = ΣF_i, m_s = ΣF_i|v_i|^s (s > 0). Let φ_i := (1,ξ_i,e_i), J := (j,P,E),
𝒦 = 𝒦_n := {F ∈ [0,∞)^𝖵: Σξ_iF_iφ_i = J}.
𝒦 is compact, because Σξ_i²F_i = P and |ξ_i| ≥ η; so ρ ≤ Pn² on 𝒦. A *Maxwellian* is M = (e^{α·φ_i})_i, α ∈ ℝ³. We consider
(3.4) ξ_iF_i′ = 𝒩_i(F) := Q_i(F)+β(F)(M_i[F]−F_i), Q_i(F) = Σ_{j,k,l}Γ_{ij}^{kl}(F_kF_l−F_iF_j), β(F) = κ_n+(ρm₂)^{1/2}θ(m₂/(ρN²)),
where M[F] is the Maxwellian with ΣM_iφ_i = ΣF_iφ_i, and θ ∈ C^∞(ℝ;[0,1]), θ = 0 on (−∞,c_h], θ = 1 on [2c_h,∞), c_h := 10^{−6}. (The second part of β acts only on very hot states. It will turn out that such states do not occur.)
By the symmetries of Γ, for every function φ on 𝖵
(3.5) ΣQ_i(F)φ_i = ½Σ_{i,j}F_iF_j𝐄_{ij}[g1_𝒜(φ_k+φ_l−φ_i−φ_j)].
So ΣQ_iφ_i = 0 for the three invariants.

**Lemma 3.2.** *For n large (depending on (j,P,E)): (i) J = Σg_iφ_i with some g_i > 0. (ii) M[F] exists, is unique and C^∞ in F near 𝒦 (within the affine space Σξ_iF_iφ_i = J). (iii) If F ∈ 𝒦 and F_i = 0 then 𝒩_i(F) > 0. (iv) For F ∈ 𝒦, F > 0, and h(F) := Σξ_i(F_ilog F_i−F_i), one has along (3.4) h′ = −𝔇(F),*
𝔇(F) := ¼ΣΓ_{ij}^{kl}(F_kF_l−F_iF_j)log(F_kF_l/F_iF_j)+βΣ(M_i−F_i)log(M_i/F_i) ≥ 0,
*and 𝔇(F) = 0 if and only if F is a Maxwellian; Maxwellians are rest points. (v) A Maxwellian M ∈ 𝒦 for which the 3×3 matrix Σξ_iM_iφ_i⊗φ_i is invertible is a hyperbolic rest point of (3.4) on {Σξ_iF_iφ_i = J}.*
*Proof.* (i) J = j(1,a,E/j), and E/j−a² = T₋(3−T₋/u₋²) > 0. So (a,E/j) is an interior point of Par, hence for large n of the convex hull of 𝖵_n, and an interior point of the convex hull of a finite set is a combination of all its points with positive weights.
(ii) Let 𝗆 = ΣF_iφ_i. If 𝗆 is not in the open cone {Σg_iφ_i: g_i > 0}, there is b ≠ 0 with b·𝗆 ≤ 0 ≤ b·φ_i for all i, not all b·φ_i = 0. Then F_i = 0 whenever b·φ_i > 0, so b·J = Σξ_iF_ib·φ_i = 0, but b·J > 0 by (i). For 𝗆 in the open cone the function α ↦ Σe^{α·φ_i}−α·𝗆 is strictly convex and tends to ∞ at infinity; its critical point gives M[F]; smoothness by the implicit function theorem.
(iii) The gain terms of Q_i are ≥ 0, the loss terms vanish for F_i = 0, and βM_i > 0.
(iv) h′ = Σ𝒩_ilog F_i. For Q use (3.5) with φ = log F and the symmetry (ij) ↔ (kl). Moreover Σ(M_i−F_i)log M_i = 0. If 𝔇 = 0 then F = M[F] because β > 0. If F = M is a Maxwellian then M_iM_j = M_kM_l whenever i+j = k+l, so 𝒩(M) = 0.
(v) Let ⟨Y,Y′⟩ = ΣY_iY̅′_i/M_i and 𝒯 = {(M_ib·φ_i)}. The linearization of 𝒩 at M is 𝖫 = 𝖫_Q+β(M)(Π−1), where 𝖫_Q is symmetric and ≤ 0 with 𝖫_Q𝒯 = 0, and Π is the orthogonal projection onto 𝒯 (the derivative of M[·] at M). Let iωξY = 𝖫Y, ω ∈ ℝ, Y ≠ 0, Σξ_iY_iφ_i = 0. Then iω⟨ξY,Y⟩ = ⟨𝖫Y,Y⟩ ≤ −β‖Y−ΠY‖²; the left side is imaginary, so Y = ΠY ∈ 𝒯⊗ℂ, 𝖫Y = 0 and ωY = 0. So ω = 0 and Y = (M_ib·φ_i) with Σξ_iM_i(b·φ_i)φ_i = 0, i.e. b = 0. Contradiction. ∎

An *orbit* is a solution F: ℝ → 𝒦 of (3.4); constant orbits are allowed. For an orbit F_i > 0 everywhere: if F_i(x₀) = 0, then by (iii) F_i < 0 immediately before (ξ_i > 0) or after (ξ_i < 0) x₀.

---

## 4. Finite systems: an orbit between two rest points

**Proposition 4.1.** *Let n be as in Lemma 3.2 and suppose that (3.4) has exactly two rest points M₋,M₊ in 𝒦, that h(M₋) > h(M₊), and that M₋ is hyperbolic. Then there is an orbit F with F(x) → M₋ as x → −∞ and F(x) → M₊ as x → +∞.*

This is Theorem 2 of `../boltzmann-shock-profiles/constructor_A.md` (with credit there to Ważewski and Conley); here is the proof for two rest points. Let Λ = {F: Σξ_iF_iφ_i = J}, 𝒦° = 𝒦∩{F > 0}, and let ϕ^t be the flow of (3.4) on Λ, cut off outside a neighbourhood of 𝒦. Homology is singular with coefficients ℤ/2.

*(1) Boundary.* Let 𝒦⁻ := {F ∈ 𝒦: F_i = 0 for some i with ξ_i < 0}. By Lemma 3.2(iii) F_i′ = 𝒩_i/ξ_i has the sign of ξ_i where F_i = 0. So points of 𝒦⁻ leave 𝒦 immediately; points of 𝒦∖𝒦⁻ are in 𝒦° for small t > 0; and an orbit in 𝒦 lies in 𝒦°.

*(2) 𝒦⁻ is a strong deformation retract of 𝒦.* Let y_i := g_i/ξ_i with g from Lemma 3.2(i). Then Σξ_iy_iφ_i = J, so y ∈ Λ, and y_i has the sign of ξ_i. For F ∈ 𝒦 put t(F) := max_{ξ_i<0}|y_i|/(F_i+|y_i|) ∈ (0,1] and r(F) := y+t(F)(F−y). If ξ_i > 0, r(F)_i = (1−t)y_i+tF_i ≥ 0. If ξ_i < 0, r(F)_i = t(F_i+|y_i|)−|y_i| ≥ 0, with equality where the maximum is attained. So r(F) ∈ 𝒦⁻, r = id on 𝒦⁻, and 𝒦 is convex.

*(3)* Let 𝖹 := {F ∈ 𝒦: ϕ^t(F) ∈ 𝒦 for all t ≥ 0}, a compact set. By (1) the exit time is finite and continuous on 𝒦∖𝖹, so 𝒦⁻ is a strong deformation retract of 𝒦∖𝖹. With (2): H_*(𝒦,𝒦∖𝖹) = 0.

*(4)* For F ∈ 𝖹 the ω-limit set is connected and consists of orbits in 𝒦 on which h is constant, i.e. of rest points. So 𝖹 is the disjoint union of A₋ and A₊, A_± := {F ∈ 𝖹: ϕ^t(F) → M_±}. Suppose that there is no orbit from M₋ to M₊.
*Claim: A₋ and A₊ are closed.* Otherwise there are {a,b} = {+,−}, z_k ∈ A_a, z_k → z ∈ A_b. Let 𝖡 be a small closed ball around M_b, M_a ∉ 𝖡. For suitable t_k → ∞, ϕ^{t_k}(z_k) → M_b. The forward orbits of these points leave 𝖡; at the first exit times s_k → ∞ we have, along a subsequence, ϕ^{t_k+s_k}(z_k) → w ∈ ∂𝖡∩𝖹, and ϕ^{−t}(w) ∈ 𝖡∩𝒦 for all t ≥ 0. So the orbit of w lies in 𝒦, tends to M_b as t → −∞, and is not constant. As h decreases strictly on it, it tends to the other rest point as t → ∞ and h(M_b) > h(M_a). So b = −, a = +, and we have an orbit from M₋ to M₊. Contradiction.
By excision H_*(𝒦,𝒦∖𝖹) is the direct sum of H_*(O,O∖A₋) and H_*(O′,O′∖A₊) for disjoint open neighbourhoods O, O′ of A₋, A₊ in 𝒦. So H_*(O,O∖A₋) = 0 for every small open neighbourhood O of A₋.

*(5)* Let T = T^s⊕T^u be the splitting of the tangent space at M₋, k = dim T^u. By the local stable manifold theorem there are an open neighbourhood 𝖴 ⊂ 𝒦° of M₋ and a C¹ map π: 𝖴 → T^u whose derivative at M₋ is the projection along T^s, such that for z ∈ 𝖴: π(z) = 0 if and only if ϕ^t(z) ∈ 𝖴 for all t ≥ 0, and then ϕ^t(z) → M₋. There is t₀ with ϕ^{t₀}(A₋) ⊂ 𝖴∩{π = 0}: otherwise there are z_k ∈ A₋ and times θ_k → ∞ with ϕ^{θ_k}(z_k) ∉ 𝖴, z_k → z ∈ A₋, and, as in (4), we get a nonconstant orbit in 𝒦 starting from M₋; it ends in M₊. Contradiction. As A₋∩𝒦⁻ = ∅, there is an open neighbourhood O of A₋ in 𝒦 with ϕ^{[0,t₀]}(O) ⊂ 𝒦, ϕ^{t₀}(O) ⊂ 𝖴, O∩A₊ = ∅. Let Φ := π∘ϕ^{t₀}: O → T^u. Then Φ^{−1}(0) = A₋. For a small ball 𝖡 ⊂ T^u around 0 and σ(b) := M₋+b, the map Φ∘σ has the invertible derivative e^{t₀L}|_{T^u} at 0 (L = linearization). So (𝖡,𝖡∖0) → (T^u,T^u∖0) induces an isomorphism of H_k = ℤ/2, which factors through H_k(O,O∖A₋) = 0. Contradiction. ∎

---

## 5. A priori estimates for orbits

n₀, n₀(s) denote large integers that depend on (j,P,E) (and s); C, c absolute; C_s, c_s depend on s only. For F ∈ 𝒦: ρ_* := j²/P, u := j/ρ. By Cauchy–Schwarz
(5.1) ρ ≥ ρ_*, 0 < u ≤ a, ρu² = ju ≤ P, ΣF_i|ξ_i| ≤ (ρP)^{1/2}, m₂ ≥ P, P/ρ ≤ P/ρ_* = a².
Let 𝖥 := {i ∈ 𝖵: |v_i| > N/51}, 𝖲 := 𝖵∖𝖥. If m₂ ≤ 2c_hρN² then Σ_𝖥F_i ≤ 2601m₂/N² ≤ ρ/100.
For an orbit we use the variable y with dy = ρdx (y(x) = ∫₀^xρ); by (5.1) and ρ ≤ Pn² this is a bi-Lipschitz bijection of ℝ. In this variable
(5.2) ξ_idF_i/dy = ρ^{−1}(𝖦_i−L_iF_i), 𝖦_i := ΣΓ_{ij}^{kl}F_kF_l+βM_i, L_i := ΣΓ_{ij}^{kl}F_j+β.

**Lemma 5.1 (hot Maxwellians).** *Let n ≥ n₀, F ∈ 𝒦, m₂ ≥ c_hρN², M = M[F]. Then ΣM_i|ξ_i| ≥ c_H(ρm₂)^{1/2}, and Σ_{i:ξ_i=ξ₀}M_i ≤ C_Hρϵ/N for every ξ₀. The constants c_H,C_H > 0 are absolute.*
*Proof.* Let p_i = M_i/ρ = exp(α₀+α₁ξ_i+α₂e_i). This is a probability on 𝖵, Σp_iξ_i = u ∈ (0,a], Σp_ie_i = m₂/ρ ≥ c_hN². Put N₁ := c_h^{1/2}N/4 and 𝖧 := {e_i ≥ c_hN²/2}. As e_i ≤ N², p(𝖧) ≥ c_h/2. If i ∈ 𝖧 and η+2ϵ ≤ |ξ′| ≤ 2N₁, ξ′ ∈ ϵ(ℤ+½), then (ξ′,e_i) ∈ 𝖵, because ξ′² ≤ c_hN²/4.
(1) *p(|ξ| ≥ N₁/5) ≥ c_h/4.* This is clear if p(𝖧∩{|ξ| > N₁/4}) ≥ p(𝖧)/2. Otherwise shift the points of 𝖧∩{|ξ| ≤ N₁/4} by (±Δ,0), Δ ≈ N₁/2, with the sign of α₁. This is injective and does not decrease p. (1) gives the first claim, as (ρm₂)^{1/2} ≤ ρN.
(2) *0 < α₁ ≤ 1/N.* By the symmetry ξ → −ξ of 𝖵, u = Σ_{ξ_i>0}ξ_ip_i(1−e^{−2α₁ξ_i}). So α₁ > 0, hence p(ξ ≥ N₁/5) ≥ c_h/8, and a ≥ u ≥ (N₁/5)(c_h/8)(1−e^{−2α₁N₁/5}). As N₁ → ∞, α₁N₁ → 0 for n → ∞.
(3) *α₂ ≥ −C/N².* Let α₂ = −A/N², A > 0. Moving the points of 𝖧∩{|ξ| ≤ 2N₁} by (0,−Δ), Δ ≈ c_hN²/8, multiplies p by at least e^{Ac_h/9}; so p(𝖧∩{|ξ| ≤ 2N₁}) ≤ e^{−Ac_h/9}. A point (ξ,e) with |ξ| > 2N₁ is mapped to a point of 𝖵 next to (ξ/2,e−ξ²/2); this map is at most 6 to 1, and multiplies p by at least e^{−2}e^{A(2N₁)²/2N²} = e^{−2}e^{Ac_h/8}. So c_h/2 ≤ p(𝖧) ≤ (1+6e²)e^{−Ac_h/9}, and A ≤ C.
(4) *Columns.* Let |ξ₀| ≤ N₁. Shifting the points (ξ₀,e) ∈ 𝖧 to all (ξ′,e), |ξ′| ≤ 2N₁, changes p at most by a factor e, by (2). So p({ξ₀}×[c_hN²/2,N²]) ≤ Cϵ/N₁. Moving the points (ξ₀,e), e < c_hN²/2, by (0,Δ), Δ ≈ c_hN²/2, multiplies p by at least e^{−C}, by (3). So p({ξ = ξ₀}) ≤ Cϵ/N. If |ξ₀| > N₁, compare with the columns ξ′ of the same sign, N₁/2 ≤ |ξ′| ≤ |ξ₀|, which contain the same values e; again p changes at most by a factor e. ∎

**Lemma 5.2 (production of |ξ|).** *For n ≥ n₀ and F ∈ 𝒦: Σ𝒩_i(F)|ξ_i| ≥ c₂ρm₂−C₂ρP, with absolute constants c₂,C₂ > 0.*
*Proof.* Let 𝗉 := E_σ[g1_𝒜(|ξ′|+|ξ′_*|−|ξ|−|ξ_*|)] for v,v_* with z(v),z(v_*) ∈ D_n.
(i) *If min(|v|,|v_*|) ≤ N/50, then 𝗉 ≥ g²/4−C(ξ²+ξ_*²).* Let r ≥ 256η. By (3.3) P_σ(𝒜^c) ≤ 1/16. As |ξ′|+|ξ′_*| ≤ 2|m|+2r ≤ |ξ|+|ξ_*|+2r, (2.2) gives 𝗉 ≥ 2r[r−(|ξ|+|ξ_*|+2r)/16−|ξ|−|ξ_*|] ≥ r²−C(ξ²+ξ_*²). If r < 256η, then g ≤ 512|ξ|, and 𝗉 ≥ −g(|ξ|+|ξ_*|) gives the claim.
(ii) *Always 𝗉 ≥ −g(|ξ|+|ξ_*|) ≥ −δg²−δ^{−1}(ξ²+ξ_*²), 0 < δ ≤ 1.*
Now use (3.5) with φ_i = |ξ_i|. Replacing lattice values by the values at v,v_*,v′,v′_* costs at most 8ϵN per pair, in total ≤ 8ϵNρ² ≤ ρP for ϵ small (ρ ≤ Pn²). Moreover, by symmetry in the angles, Σ_{i,j}F_iF_j𝐄_{ij}g² = 2ρm₂−2j²+O(ϵNρ²) and Σ_{i,j}F_iF_j𝐄_{ij}(ξ²+ξ_*²) = 2ρP+O(ϵNρ²); recall j² ≤ ρP.
*Case m₂ ≤ 2c_hρN².* (i) applies to all pairs outside 𝖥×𝖥. For the pairs in 𝖥×𝖥 use (ii) with δ = 1; Σ_{i,j∈𝖥}F_iF_j𝐄_{ij}g² ≤ 4(ρ/100)m₂. So ΣQ_i|ξ_i| ≥ ½[¼·2ρm₂−(5/4)ρm₂/25−CρP] ≥ ρm₂/5−CρP. Next, κ_nΣ(M_i−F_i)|ξ_i| ≥ −κ_n(ρP)^{1/2} ≥ −ρP. The second part of β vanishes unless m₂ ≥ c_hρN²; then by Lemma 5.1 ΣM_i|ξ_i| ≥ c_H(ρm₂)^{1/2} ≥ (ρP)^{1/2} ≥ ΣF_i|ξ_i| for n ≥ n₀, since m₂/P ≥ c_hρ_*N²/P. So it contributes ≥ 0.
*Case m₂ ≥ 2c_hρN².* By (ii) ΣQ_i|ξ_i| ≥ −δρm₂−Cδ^{−1}ρP. Now θ = 1, and the second part of β contributes (ρm₂)^{1/2}Σ(M_i−F_i)|ξ_i| ≥ ½c_Hρm₂ for n ≥ n₀. Take δ = c_H/4. ∎

**Proposition 5.3 (energy).** *Let n ≥ n₀. For every orbit: (i) ∫_Ym₂dy ≤ CP(1+|Y|) for every interval Y of the variable y; (ii) m₂(x) ≤ C₀P for all x, C₀ absolute. So m₂ < c_hρN², and β = κ_n along every orbit.*
*Proof.* (i) (d/dx)Σξ_i|ξ_i|F_i = Σ𝒩_i|ξ_i|, and |Σξ_i|ξ_i|F_i| ≤ Σξ_i²F_i = P. Integrate Lemma 5.2 and use dy = ρdx.
(ii) *Damping.* Let 𝖳 := {i ∈ 𝖵: |v_{i⊥}| ≥ max(|ξ_i|,1100η)}, |v_{i⊥}|² = e_i−ξ_i². We show
(5.3) L_i ≥ c₃ρ|v_i| for i ∈ 𝖳, F ∈ 𝒦.
If m₂ ≥ 2c_hρN², then β ≥ (ρm₂)^{1/2} ≥ cρN. Let m₂ ≤ 2c_hρN², so Σ_𝖲F_j ≥ 0.99ρ. For j ∈ 𝖲, by (3.3), Σ_{k,l}Γ_{ij}^{kl} = 𝐄_{ij}[g1_𝒜] ≥ ½𝐄_{ij}[g1_{g≥512η}] ≥ ½(𝐄_{ij}g−512η), and 𝐄_{ij}g ≥ 𝐄_{ij}|v_⊥−v_{*⊥}| ≥ 𝐄_{ij}|v_⊥| ≥ |v_{i⊥}|−η by Jensen's inequality for the angle of v_*. So L_i ≥ 0.99ρ·½(|v_{i⊥}|−513η) ≥ cρ|v_i|.
*Gain.* Let ψ_τ(i) := (e_i/|ξ_i|)e^{−τ|v_i|/|ξ_i|}, τ > 0. We show
(5.4) Σ_iψ_τ(i)𝖦_i ≤ CK(τ)ρm₂ for F ∈ 𝒦.
The collision part is Σ_{k,l}F_kF_l𝐄_{kl}[g1_𝒜ψ_τ(i)], where i is the lattice point next to z(v′). On 𝒜, ψ_τ(i) ≤ 2(|v′|²/|ξ′|)e^{−τ|v′|/2|ξ′|} for ϵ small, since |ξ_i| ≥ η. By (2.3) and (2.6) gE_σ of this is ≤ C𝓔K(τ), and 𝓔 = e_k+e_l. So the collision part is ≤ 2CK(τ)ρm₂. The part with κ_n is ≤ κ_n(N²/η)e^{−τ}ρ ≤ K(τ)ρP. The second part of β is zero unless m₂ ≥ c_hρN²; it is ≤ (ρm₂)^{1/2} ≤ ρN; and by Lemma 5.1 Σψ_τ(i)M_i ≤ (C_Hρ/N)Σ_{ξ₀}(ϵ/|ξ₀|)sup_{|ξ₀|≤z≤N}z²e^{−τz/|ξ₀|} ≤ C(ρ/N)N²K(τ) (compare the sum with the integral in (2.6), 𝓔 = 4N²). So it contributes ≤ CN²ρ²K(τ) ≤ CK(τ)ρm₂.
*Conclusion.* If i ∉ 𝖳, then e_i ≤ Cξ_i² (recall |ξ_i| ≥ η), so Σ_{i∉𝖳}e_iF_i ≤ CP. If i ∈ 𝖳, then by (5.2), (5.3) and the boundedness of F_i
F_i(y) ≤ ∫_ℝ|ξ_i|^{−1}e^{−c₃|v_i||y−y′|/|ξ_i|}(𝖦_i/ρ)(y′)dy′
(for ξ_i > 0 only y′ < y is needed, for ξ_i < 0 only y′ > y). Multiply by e_i, sum over 𝖳 and use (5.4) with τ = c₃|y−y′|:
(5.5) m₂(y) ≤ CP+C∫_ℝK(c₃|y−y′|)m₂(y′)dy′.
The function K̃(y) := K(c₃|y|) satisfies Σ_{k∈ℤ}‖K̃‖_{L²[k,k+1]} ≤ C. By (i) the L¹ norms of m₂ on intervals of length 1 are ≤ CP. So by Young's inequality its L² norms on such intervals are ≤ CP, and then (5.5) and Cauchy–Schwarz give m₂ ≤ C₀P. Finally m₂/ρ ≤ C₀P/ρ_* < c_hN² for n ≥ n₀. ∎

*Remark (S1).* For smooth rapidly decreasing solutions of (1) the same proof, with 𝒜 = everything, no β, 𝖳 = {|v_⊥| ≥ |ξ|}, gives ∫|v|²f ≤ C₀P. Then (5.3) is ν(f)(v) ≥ ρ|v_⊥|.

**Proposition 5.4 (all moments).** *Let s ≥ 2, n ≥ n₀(s). For every orbit m_s(x) ≤ C_sPa^{s−2} for all x. For s > 2, with Ψ_s := Σξ_i|v_i|^sF_i,*
(5.6) dΨ_s/dy ≤ −c_sm_{s+1}+C_sP(P/ρ)^{(s−1)/2}+ζ_n(s), ζ_n(s) → 0 *(n → ∞; ζ_n(s) depends on n, s, j, P, E only).*
*Proof.* *Step 1: (5.6).* Let |v_*| ≤ |v|, z(v),z(v_*) ∈ D_n, 𝗉_s := E_σ[g1_𝒜(|v′|^s+|v′_*|^s−|v|^s−|v_*|^s)]. There is A = A_s ≥ 2 with 𝗉_s ≤ −c_s|v|^{s+1} if |v_*| ≤ |v|/A and |v| ≥ Aη. Indeed then g ≥ |v|/2, r ≥ |v|/4, by (3.3) P_σ(𝒜^c) ≤ 32/A+2N^{−2}+2A^{−2}, and by (2.5)
𝗉_s ≤ g|v|^s[(4/(s+2))(1+A^{−2})^{s/2}−1+P_σ(𝒜^c)], where 4/(s+2) < 1. In all other cases 𝗉_s ≤ 2g𝓔^{s/2} ≤ C_s|v|^{s+1}.
By (3.5), ΣQ_i|v_i|^s = Σ over unordered pairs. Fix v = v_i and sum over v_* with |v_*| ≤ |v|. By Proposition 5.3 Σ_{|v_j|>|v|/2A}F_j ≤ 4A²C₀P/|v|². So there is B = B_s such that for |v| ≥ B(P/ρ)^{1/2} and |v| ≥ Aη the good targets have mass ≥ ρ/2, and the bad ones have mass ≤ δ_sρ with δ_s as small as we like; the sum is ≤ −c_sρ|v|^{s+1}. For |v| < B(P/ρ)^{1/2} it is ≤ C_sρ|v|^{s+1} ≤ C_sρ(P/ρ)^{(s−1)/2}|v|². For |v| < Aη it is ≤ C_sρη^{s−1}|v|². Summing over v_i with the weights F_i, using m₂ ≤ C₀P, and dividing by ρ we get (5.6); ζ_n(s) contains the term with η^{s−1}, the term κ_nN^s from β, and the error of replacing lattice values, ≤ C_sϵN^{s+1}ρ ≤ C_sϵN^{s+3}P.
*Step 2.* Let B′ := (C_sPa^{s−1}+ζ_n(s))/c_s. By (5.1) and |Ψ_s| ≤ m_{s+1}, dΨ_s/dy ≤ −c_s(|Ψ_s|−B′). If Ψ_s(y₀) > B′ then Ψ_s(y)−B′ ≥ (Ψ_s(y₀)−B′)e^{c_s(y₀−y)} for y ≤ y₀; if Ψ_s(y₀) < −B′ then −Ψ_s(y)−B′ grows exponentially for y ≥ y₀. Both contradict the boundedness of the orbit. So |Ψ_s| ≤ B′, and integration of (5.6) gives ∫_Ym_{s+1}dy ≤ C_sPa^{s−1}(1+|Y|). With Hölder's inequality and m₂ ≤ C₀P: ∫_Ym_sdy ≤ C_sPa^{s−2}(1+|Y|) for all s ≥ 2.
*Step 3.* For |v_i| ≥ 4a, L_i ≥ c₃ρ|v_i|. Indeed, the mean velocity of 𝖲 is u_𝖲e₁ with |u_𝖲| ≤ (ρP)^{1/2}/0.99ρ ≤ 1.02a by (5.1), and by Jensen's inequality Σ_{j∈𝖲}F_j𝐄_{ij}g ≥ 0.99ρ(|v_i|−1.1a); then argue as for (5.3). As for (5.4), with (2.6) for the exponent s and 𝓔^{s/2} ≤ C_s(|v_k|^s+|v_l|^s), Σ_i(|v_i|^s/|ξ_i|)e^{−τ|v_i|/|ξ_i|}𝖦_i ≤ C_sK(τ)ρm_s; here β = κ_n and its part is ≤ κ_n(N^s/η)e^{−τ}ρ ≤ K(τ)ρm_s for n ≥ n₀(s), since m_s ≥ ρ(m₂/ρ)^{s/2} ≥ Pn^{2−s}. So as in (5.5)
m_s(y) ≤ (4a)^{s−2}C₀P+C_s∫_ℝK(c₃|y−y′|)m_s(y′)dy′,
and Step 2 gives the bound as in Proposition 5.3. ∎

**Proposition 5.5 (transport of energy; mass).** *There are c₁,C₁ > 0 and δ > 0, depending only on (j,P,E), such that for n ≥ n₀ and every orbit: (i) Σ_{|v_i|>δ}|v_i|³F_i ≥ c₁ for all x; (ii) ∫_Iρdx ≤ C₁(1+|I|) for every interval I.*
*Proof.* (i) c₀ := E−P²/j > 0 (proof of Lemma 3.2(i)). For every x, Σξ_i|v_i−ue₁|²F_i = E−2uP+u²j = c₀+j(u−a)² ≥ c₀. The terms with |v_i| ≤ δ contribute at most 2δ(m₂+ρu²) ≤ 2δ(C₀+1)P, those with |v_i| > δ at most 2(1+a²/δ²)Σ_{|v_i|>δ}|v_i|³F_i. Take δ := c₀/(4(C₀+1)P).
(ii) By (i) and Cauchy–Schwarz m₄ ≥ m₃²/m₂ ≥ c₁²/(C₀P) =: c₆. Integrate (5.6) with s = 3 over the image Y of I. Let A_I := |Y| = ∫_Iρdx. For every R > 0 the part of Y where ρ ≤ R has length ≤ R|I|. So
c₃c₆A_I ≤ 2sup|Ψ₃|+CP(P/R)A_I+CPa²R|I|+ζ_n(3)A_I (here c₃ is the constant c_s for s = 3).
Choose R large and n ≥ n₀, so that the second and the last term are ≤ ¼c₃c₆A_I each. ∎

**Proposition 5.6 (entropy production of dense gas).** *There are c₅,R₁ > 0, depending only on (j,P,E), such that for n ≥ n₀ and every orbit 𝔇(F(x)) ≥ c₅ρ(x)log(ρ(x)/R₁) for all x.*
*Proof.* Constants in this proof depend on (j,P,E). Let δ be as in Proposition 5.5, ℓ := Σ_{|v_i|>δ}|v_i|F_i. By Hölder c₁ ≤ ℓ^{1/3}m₄^{2/3}, so ℓ ≥ c. Let λ := 2(C₀P/ρ)^{1/2}; then Σ_{|v_j|≤λ}F_j ≥ ¾ρ. Let ρ be so large that λ ≤ δ/8. Put κ₀ := δ/100 and let 𝖰 be the set of all (i,j,k,l) with |v_i| > δ, |v_j| ≤ λ, |v_k|,|v_l| ≥ κ₀. All terms of 𝔇 are ≥ 0. So by (2.7), for L ≥ 2,
𝔇 ≥ (1/8)log L Σ_𝖰Γ_{ij}^{kl}(F_iF_j−LF_kF_l).
*First sum.* For v,v_* belonging to i,j: g ≥ |v_i|/2, r ≥ δ/5, and by (2.4), (3.3) the probability that 𝒜 occurs and |v′|,|v′_*| ≥ 2κ₀ is ≥ ½. So Σ_𝖰ΓF_iF_j ≥ ¼·¾ρℓ ≥ cρ.
*Second sum.* By the symmetry of Γ it is ≤ Σ_{|v_k|,|v_l|≥κ₀}F_kF_l𝐄_{kl}[gP_σ(|v′_*| ≤ 2λ)], and gP_σ(|v′_*| ≤ 2λ) ≤ g·min(1,16λ²/r²) ≤ 8λ by (2.4). So Σ_𝖰ΓF_kF_l ≤ 8λ(m₂/κ₀²)² ≤ Cρ^{−1/2}.
Hence 𝔇 ≥ (1/8)log L(cρ−LCρ^{−1/2}). For L := (c/2C)ρ^{3/2} and ρ large this is ≥ c₅ρlog(ρ/R₁). Enlarge R₁ to include all other ρ. ∎
