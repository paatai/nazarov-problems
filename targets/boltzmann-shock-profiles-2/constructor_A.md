Curated by Paata Ivanisvili

# Constructor A (second folder) — shock profiles of the Boltzmann equation for hard spheres at every Mach number, with uniform moment bounds (problem N183)

Started 04:34 PT, Tuesday 22 December 2026; end time in MAIN_READY.txt.

**STATUS: PROVED [claimed; audit pending].** Theorem 5 is the statement of `../boltzmann-shock-profiles/blind_statements_A2.md`; the proof below was found and written without access to the proof in that folder (files with the ending A2 or B2 were not opened, except the statements). Theorem 6 (bounds of all moments, entropy bound for the density) and Theorem 7 are additional. Theorem 7 is stronger: bounded density, Gaussian tails, and convergence to M_± in L¹ (with Gaussian weight) as x → ±∞. Not claimed: uniqueness, monotonicity, smoothness, L^∞ bounds or stability of the profile; other collision kernels.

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
> **Theorem 7 (Gaussian tails, bounded density, strong limits).** In addition, with constants R₂,R₃,c₉ > 0 depending only on (j,P,E) and absolute constants c₄,C:
> (g) ∫(e^{b₀|v|²}−1)f(x,v)dv ≤ C j²/P for all x, where b₀ = c₄/a², a = u₋+T₋/u₋.
> (h) j²/P ≤ ρ(x) ≤ R₂ for all x; ∫_{ℝ²}f(x,ξ,v_⊥)dv_⊥ ≤ R₃ for all x and a.e. ξ; ν(f)(x,v) ≥ c₉(1+|v|) for all x, v.
> (i) f ∈ C^{1/2}(ℝ;L¹(ℝ³)), and for every b < b₀: ∫e^{b|v|²}|f(x,v)−M_±(v)|dv → 0 as x → ±∞.
> (j) ∫_I∫f|log f|dvdx ≤ C₁₄(1+|I|) for every interval I, C₁₄ depending only on (j,P,E).
>
> **Lemma S (weak limits, axially symmetric form of S2).** Let μ be a finite measure on ℝ³ with ∫|v|dμ < ∞, invariant under rotations about e₁. Let Π be the image of |v−v_*|μ(dv)μ(dv_*)dσ in the variables (v,v_*,v′,v′_*), let Π′ be the image of Π under (v,v_*,v′,v′_*) ↦ (v′,v′_*,v,v_*), and suppose ∫(dΠ/dλ−dΠ′/dλ)log(dΠ/dΠ′)dλ < ∞, λ = Π+Π′. Then μ is a multiple of a Dirac mass or absolutely continuous with respect to dv.

There is no smallness condition.

**Claim ledger.**

| id | claim | tag | where |
|---|---|---|---|
| T5 | existence of the profile, (a)–(c) | [proved] | §§3–8 |
| T6 | (d)–(f) | [proved] | §§5, 7 |
| T7 | (g)–(j) | [proved] | §9 |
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

(2.6) *The kernel K.* For s ≥ 2: ∫_{|t|≤√𝓔}|t|^{−1}sup_{|t|≤z≤√𝓔}(z^se^{−τz/2|t|})dt ≤ C𝓔^{s/2}K(τ), K(τ) := (1+log₊(1/τ))e^{−τ/4}, τ > 0, with C independent of s.
(As z^s ≤ 𝓔^{(s−2)/2}z² let s = 2. Put t = √𝓔t′, z = √𝓔ζ; the factor is 𝓔. For t′ ≤ τ, ζ²e^{−τζ/2t′} ≤ e^{−τ/4}ζ²e^{−τζ/4t′} ≤ Ce^{−τ/4}(t′/τ)² since ζ ≥ t′, and ∫₀^τ(t′/τ)²dt′/t′ = ½. For τ < t′ ≤ 1 the supremum is ≤ 1, and ∫_τ^1dt′/t′ = log(1/τ).)

*Entropy.* For A,B > 0 and L ≥ 2
(2.7) (A−B)log(A/B) ≥ ½log L·(A−LB).
(If A ≤ LB the right side is ≤ 0. Otherwise the left side is ≥ (1−1/L)A log L.)

---

## 3. The approximating finite systems

**3.1. Reduced variables.** For a symmetric function or measure use z = z(v) := (ξ,|v|²) ∈ Par := {(ξ,e): e ≥ ξ²}. For z = (ξ,e) ∈ Par let κ_z be the uniform probability measure on the ring {v: v₁ = ξ, |v|² = e}. If f is symmetric, f dv = πf dξde, since dv = ½dξ d(|v_⊥|²)dϕ. In a collision *all conservation laws are linear in z*: z(v)+z(v_*) = z(v′)+z(v′_*).
For Z ∈ ℝ², w ∈ ℝ² with (Z±w)/2 ∈ Par let v ~ κ_{(Z+w)/2}, v_* ~ κ_{(Z−w)/2}, σ be independent, and w′ := z(v′)−z(v′_*). Let 𝒲_Z(dw,dw′) := dw·E[g1_{w′∈dw′}] on ℝ²×ℝ² (zero if (Z±w)/2 ∉ Par).

**Lemma 3.1.** *For every Z the measure 𝒲_Z is invariant under (w,w′) ↦ (w′,w), (w,w′) ↦ (−w,w′) and (w,w′) ↦ (w,−w′). It does not charge ℓ×ℝ² and ℝ²×ℓ for a line ℓ.*
*Proof.* The measure g dvdv_*dσ is invariant under (v,v_*,σ) ↦ (v′,v′_*,(v−v_*)/g). In the variables z it is a constant times dZ𝒲_Z(dw,dw′) after integration over the angles. So the first symmetry holds for a.e. Z. For φ,ψ ∈ C_c(ℝ²) the function Z ↦ ∬φ(w)ψ(w′)𝒲_Z(dw,dw′) is continuous, because the law of w′ depends continuously on (Z,w) as long as the rings exist, and {w: (Z+w)/2 ∈ ∂Par or (Z−w)/2 ∈ ∂Par} is a null set. So it holds for every Z. The other two are obvious (exchange of v,v_*, and σ → −σ). 𝒲_Z(ℓ×ℝ²) = 0 as dw(ℓ) = 0; then use the first symmetry. ∎

**3.2. Lattice and rates.** Let n be a large integer, N := n, η := 1/n, and let ϵ = ϵ_n ∈ (0,e^{−n³}] be so small that all finitely many requirements below hold ("ϵ small" always means: smaller than a positive number depending on n). Let κ_n := ϵ_ne^{−n³} and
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
(The first four conditions cost at most 2η/r each. With H := (N²−1−𝓔/2)/(2r|V|), P_σ(|v′|² > N²−1) = ½(1−H)₊, and H ≥ (N²−1)/(𝓔/2)−1 ≥ 2(1−N^{−2})/(1+λ²)−1 ≥ 1−2λ²−2N^{−2} if 𝓔/2 ≤ N²−1; if 𝓔/2 > N²−1, then λ² ≥ 1−2N^{−2} and (3.3) is trivial.) If |v_*| ≤ |v|/A the same proof gives (3.3) with λ = 1/A.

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
By excision H_*(𝒦,𝒦∖𝖹) is the direct sum of H_*(O,O∖A₋) and H_*(O′,O′∖A₊) for disjoint open neighbourhoods O, O′ of A₋, A₊ in 𝒦. So H_*(O,O∖A₋) = 0 for every open neighbourhood O of A₋ in 𝒦 with O∩A₊ = ∅ (by excision this group does not depend on O).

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
(3) *α₂ ≥ −C/N².* Let α₂ = −A/N², A > 0. Moving the points of 𝖧∩{|ξ| ≤ 2N₁} by (0,−Δ), Δ ≈ c_hN²/8, multiplies p by at least e^{Ac_h/9}; so p(𝖧∩{|ξ| ≤ 2N₁}) ≤ e^{−Ac_h/9}. A point (ξ,e) with |ξ| > 2N₁ is mapped to a point of 𝖵 next to (ξ/2,e−ξ²/2); this map is at most 6 to 1, and multiplies p by at least e^{−α₁N}exp(A((2N₁)²/2−ϵ)/N²) ≥ e^{−1}e^{Ac_h/9}, as (2N₁)²/2 = c_hN²/8. So c_h/2 ≤ p(𝖧) ≤ (1+6e)e^{−Ac_h/9}, and A ≤ C.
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
If m₂ ≥ 2c_hρN², then β ≥ (ρm₂)^{1/2} ≥ cρN. Let m₂ ≤ 2c_hρN², so Σ_𝖲F_j ≥ 0.99ρ. For all i ∈ 𝖵 and j ∈ 𝖲, by (3.3),
(5.8) Σ_{k,l}Γ_{ij}^{kl} = 𝐄_{ij}[g1_𝒜] ≥ ½𝐄_{ij}[g1_{g≥512η}] ≥ ½(𝐄_{ij}g−512η),
and 𝐄_{ij}g ≥ 𝐄_{ij}|v_⊥−v_{*⊥}| ≥ 𝐄_{ij}|v_⊥| ≥ |v_{i⊥}|−η by Jensen's inequality for the angle of v_*. So L_i ≥ 0.99ρ·½(|v_{i⊥}|−513η) ≥ cρ|v_i|.
*Gain.* Let ψ_τ(i) := (e_i/|ξ_i|)e^{−τ|v_i|/|ξ_i|}, τ > 0. We show
(5.4) Σ_iψ_τ(i)𝖦_i ≤ CK(τ)ρm₂ for F ∈ 𝒦.
The collision part is Σ_{k,l}F_kF_l𝐄_{kl}[g1_𝒜ψ_τ(i)], where i is the lattice point next to z(v′). On 𝒜, ψ_τ(i) ≤ 2(|v′|²/|ξ′|)e^{−τ|v′|/2|ξ′|} for ϵ small, since |ξ_i| ≥ η. By (2.3) and (2.6) gE_σ of this is ≤ C𝓔K(τ), and 𝓔 = e_k+e_l. So the collision part is ≤ 2CK(τ)ρm₂. The part with κ_n is ≤ κ_n(N²/η)e^{−τ}ρ ≤ K(τ)ρP. The second part of β is zero unless m₂ ≥ c_hρN²; it is ≤ (ρm₂)^{1/2} ≤ ρN; and by Lemma 5.1 Σψ_τ(i)M_i ≤ (C_Hρ/N)Σ_{ξ₀}(ϵ/|ξ₀|)sup_{|ξ₀|≤z≤N}z²e^{−τz/|ξ₀|} ≤ C(ρ/N)N²K(τ) (compare the sum with the integral in (2.6), 𝓔 = 4N²; for |t−ξ₀| ≤ ϵ/2 the summand is, for all τ > 0, at most twice the value at t of the integrand in (2.6)). So it contributes ≤ CN²ρ²K(τ) ≤ CK(τ)ρm₂.
*Conclusion.* If i ∉ 𝖳, then e_i ≤ Cξ_i² (recall |ξ_i| ≥ η), so Σ_{i∉𝖳}e_iF_i ≤ CP. If i ∈ 𝖳, then by (5.2), (5.3) and the boundedness of F_i
F_i(y) ≤ ∫_ℝ|ξ_i|^{−1}e^{−c₃|v_i||y−y′|/|ξ_i|}(𝖦_i/ρ)(y′)dy′
(for ξ_i > 0 only y′ < y is needed, for ξ_i < 0 only y′ > y). Multiply by e_i, sum over 𝖳 and use (5.4) with τ = c₃|y−y′|:
(5.5) m₂(y) ≤ CP+C∫_ℝK(c₃|y−y′|)m₂(y′)dy′.
The function K̃(y) := K(c₃|y|) satisfies Σ_{k∈ℤ}‖K̃‖_{L²[k,k+1]} ≤ C. By (i) the L¹ norms of m₂ on intervals of length 1 are ≤ CP. So by Young's inequality its L² norms on such intervals are ≤ CP, and then (5.5) and Cauchy–Schwarz give m₂ ≤ C₀P. Finally m₂/ρ ≤ C₀P/ρ_* < c_hN² for n ≥ n₀. ∎

*Remark (S1).* For smooth rapidly decreasing solutions of (1) the same proof, with 𝒜 = everything, no β, 𝖳 = {|v_⊥| ≥ |ξ|}, gives ∫|v|²f ≤ C₀P. Then (5.3) is ν(f)(v) ≥ ρ|v_⊥|, and Lemma 5.2 reads ∫Q(f,f)|ξ|dv ≥ ¼ρ∫|v|²f dv−(9/4)ρP: by (2.2) the production of a pair is ≥ g²/2−g(|ξ|+|ξ_*|) ≥ g²/4−(|ξ|+|ξ_*|)², and ∬ff_*g² = 2ρm₂−2j². So ∫_Iρ(∫|v|²f dv)dx ≤ P(8+9∫_Iρdx) for every interval I.

**Proposition 5.4 (all moments).** *Let s ≥ 2, n ≥ n₀(s). For every orbit m_s(x) ≤ C_sPa^{s−2} for all x. For s > 2, with Ψ_s := Σξ_i|v_i|^sF_i,*
(5.6) dΨ_s/dy ≤ −c_sm_{s+1}+C_sP(P/ρ)^{(s−1)/2}+ζ_n(s), ζ_n(s) → 0 *(n → ∞; ζ_n(s) depends on n, s, j, P, E only).*
*Proof.* *Step 1: (5.6).* Let |v_*| ≤ |v|, z(v),z(v_*) ∈ D_n, 𝗉_s := E_σ[g1_𝒜(|v′|^s+|v′_*|^s−|v|^s−|v_*|^s)]. There is A = A_s ≥ 2 with 𝗉_s ≤ −c_s|v|^{s+1} if |v_*| ≤ |v|/A and |v| ≥ Aη. Indeed then g ≥ |v|/2, r ≥ |v|/4, by (3.3) P_σ(𝒜^c) ≤ 32/A+2N^{−2}+2A^{−2}, and by (2.5)
𝗉_s ≤ g|v|^s[(4/(s+2))(1+A^{−2})^{s/2}−1+P_σ(𝒜^c)], where 4/(s+2) < 1. In all other cases 𝗉_s ≤ 2g𝓔^{s/2} ≤ C_s|v|^{s+1}.
By (3.5), ΣQ_i|v_i|^s = Σ over unordered pairs. Fix v = v_i and sum over v_* with |v_*| ≤ |v|. By Proposition 5.3 Σ_{|v_j|>|v|/2A}F_j ≤ 4A²C₀P/|v|². So there is B = B_s such that for |v_i| ≥ B(P/ρ)^{1/2} and |v_i| ≥ 2Aη the good targets have mass ≥ ρ/2, and the bad ones have mass ≤ δ_sρ with δ_s as small as we like; the sum is ≤ −c_sρ|v|^{s+1}. For |v| < B(P/ρ)^{1/2} it is ≤ C_sρ|v|^{s+1} ≤ C_sρ(P/ρ)^{(s−1)/2}|v|². For |v| < 2Aη it is ≤ C_sρη^{s−1}|v|². Summing over v_i with the weights F_i, using m₂ ≤ C₀P, and dividing by ρ we get (5.6); ζ_n(s) contains the term with η^{s−1}, the term κ_nN^s from β, and the error of replacing lattice values, ≤ C_sϵN^{s+1}ρ ≤ C_sϵN^{s+3}P; all these tend to 0.
*Step 2.* Let B′ := (C_sPa^{s−1}+ζ_n(s))/c_s. By (5.1) and |Ψ_s| ≤ m_{s+1}, dΨ_s/dy ≤ −c_s(|Ψ_s|−B′). If Ψ_s(y₀) > B′ then Ψ_s(y)−B′ ≥ (Ψ_s(y₀)−B′)e^{c_s(y₀−y)} for y ≤ y₀; if Ψ_s(y₀) < −B′ then −Ψ_s(y)−B′ grows exponentially for y ≥ y₀. Both contradict the boundedness of the orbit. So |Ψ_s| ≤ B′, and integration of (5.6) gives ∫_Ym_{s+1}dy ≤ C_sPa^{s−1}(1+|Y|). With Hölder's inequality and m₂ ≤ C₀P: ∫_Ym_sdy ≤ C_sPa^{s−2}(1+|Y|) for all s ≥ 2.
*Step 3.* We have
(5.7) L_i ≥ c₃ρ|v_i| for |v_i| ≥ 4a.
Indeed, the mean velocity of 𝖲 is u_𝖲e₁ with |u_𝖲| ≤ (ρP)^{1/2}/0.99ρ ≤ 1.02a by (5.1), and by Jensen's inequality Σ_{j∈𝖲}F_j𝐄_{ij}g ≥ 0.99ρ(|v_i|−1.1a); then argue as for (5.3). As for (5.4), with (2.6) for the exponent s and 𝓔^{s/2} ≤ C_s(|v_k|^s+|v_l|^s), Σ_i(|v_i|^s/|ξ_i|)e^{−τ|v_i|/|ξ_i|}𝖦_i ≤ C_sK(τ)ρm_s; here β = κ_n and its part is ≤ κ_n(N^s/η)e^{−τ}ρ ≤ K(τ)ρm_s for n ≥ n₀(s), since m_s ≥ ρ(m₂/ρ)^{s/2} ≥ Pn^{2−s}. So as in (5.5)
m_s(y) ≤ (4a)^{s−2}C₀P+C_s∫_ℝK(c₃|y−y′|)m_s(y′)dy′,
and Step 2 gives the bound as in Proposition 5.3. ∎

**Proposition 5.5 (transport of energy; mass).** *There are c₁,C₁ > 0 and δ > 0, depending only on (j,P,E), such that for n ≥ n₀ and every orbit: (i) Σ_{|v_i|>δ}|v_i|³F_i ≥ c₁ for all x; (ii) ∫_Iρdx ≤ C₁(1+|I|) for every interval I.*
*Proof.* (i) c₀ := E−P²/j > 0 (proof of Lemma 3.2(i)). For every x, Σξ_i|v_i−ue₁|²F_i = E−2uP+u²j = c₀+j(u−a)² ≥ c₀. The terms with |v_i| ≤ δ contribute at most 2δ(m₂+ρu²) ≤ 2δ(C₀+1)P, those with |v_i| > δ at most 2(1+a²/δ²)Σ_{|v_i|>δ}|v_i|³F_i. Take δ := c₀/(4(C₀+1)P).
(ii) By (i) and Cauchy–Schwarz m₄ ≥ m₃²/m₂ ≥ c₁²/(C₀P) =: c₆. Integrate (5.6) with s = 3 over the image Y of I. Let A_I := |Y| = ∫_Iρdx. For every R > 0 the part of Y where ρ ≤ R has length ≤ R|I|. So
c₇c₆A_I ≤ 2sup|Ψ₃|+CP(P/R)A_I+CPa²R|I|+ζ_n(3)A_I, where c₇ is the constant c_s in (5.6) for s = 3.
Choose R large and n ≥ n₀, so that the second and the last term are ≤ ¼c₇c₆A_I each. ∎

**Proposition 5.6 (entropy production of dense gas).** *There are c₅,R₁ > 0, depending only on (j,P,E), such that for n ≥ n₀ and every orbit 𝔇(F(x)) ≥ c₅ρ(x)log(ρ(x)/R₁) for all x.*
*Proof.* Constants in this proof depend on (j,P,E). Let δ be as in Proposition 5.5, ℓ := Σ_{|v_i|>δ}|v_i|F_i. By Hölder c₁ ≤ ℓ^{1/3}m₄^{2/3}, so ℓ ≥ c. Let λ := 2(C₀P/ρ)^{1/2}; then Σ_{|v_j|≤λ}F_j ≥ ¾ρ. Let ρ be so large that λ ≤ δ/8. Put κ₀ := δ/100 and let 𝖰 be the set of all (i,j,k,l) with |v_i| > δ, |v_j| ≤ λ, |v_k|,|v_l| ≥ κ₀. All terms of 𝔇 are ≥ 0. So by (2.7), for L ≥ 2,
𝔇 ≥ (1/8)log L Σ_𝖰Γ_{ij}^{kl}(F_iF_j−LF_kF_l).
*First sum.* For v,v_* belonging to i,j: g ≥ |v_i|/2, r ≥ δ/5, and by (2.4), (3.3) the probability that 𝒜 occurs and |v′|,|v′_*| ≥ 2κ₀ is ≥ ½. So Σ_𝖰ΓF_iF_j ≥ ¼·¾ρℓ ≥ cρ.
*Second sum.* By the symmetry of Γ it is ≤ Σ_{|v_k|,|v_l|≥κ₀}F_kF_l𝐄_{kl}[gP_σ(|v′_*| ≤ 2λ)], and gP_σ(|v′_*| ≤ 2λ) ≤ g·min(1,16λ²/r²) ≤ 8λ by (2.4). So Σ_𝖰ΓF_kF_l ≤ 8λ(m₂/κ₀²)² ≤ Cρ^{−1/2}.
Hence 𝔇 ≥ (1/8)log L(cρ−LCρ^{−1/2}). For L := (c/2C)ρ^{3/2} and ρ large this is ≥ c₅ρlog(ρ/R₁). Enlarge R₁ to include all other ρ. ∎

---

## 6. The approximating orbits

For F ∈ [0,∞)^𝖵 let f_F(dv) := ΣF_iκ_i(dv), a symmetric measure on ℝ³.

**Proposition 6.1.** *For n ≥ n₀ the system (3.4) has exactly two rest points M₋^n, M₊^n in 𝒦_n. Both are hyperbolic, f_{M_±^n} → M_±dv narrowly and with all moments, and h(M₋^n)−h(M₊^n) → H_∞ := ∫ξM₋log M₋dv−∫ξM₊log M₊dv > 0.*
*Proof.* *The jump conditions.* A Maxwellian density with parameters (ρ,u,T) has the fluxes (ρu,ρ(u²+T),ρu(u²+5T)). They are equal to (j,P,E) if and only if ρ = j/u, T = u(a−u), 0 < u < a and 5au−4u² = E/j. The last equation has the roots u₋ and u₊ = 5a/4−u₋. Let u_* := 5a/8. The condition u₋² > (5/3)T₋ means u₋ > u_*; so a/4 < u₊ < u_* < u₋ < a, and there are exactly two solutions. In the coordinates (j,P,u) the map (ρ,u,T) ↦ (j,P,E) is E = 5Pu−4ju², ∂_uE = 5P−8ju = 8j(u_*−u) ≠ 0 at u_±; so its derivative is invertible at both solutions. Next ∫ξMlog M dv = j(log ρ−(3/2)log T)+const·j. Along ρ = j/u, T(u) = u(a−u), S(u) := −log u−(3/2)log T(u) has S′(u_*+t) = 4t/T(u_*+t). With b := u₋−u_*, H_∞/j = S(u₋)−S(u₊) = ∫₀^b4t[1/T(u_*+t)−1/T(u_*−t)]dt > 0, because T(u_*−t)−T(u_*+t) = 2t(2u_*−a) = ta/2 > 0.
*Rest points.* By Lemma 3.2(iii),(iv) they are the Maxwellians in 𝒦_n. Write them as M_i = πϵ²e^{α·φ_i} (so e^{α·φ} is the density with respect to dv, Section 3.1). Let M^{(n)} be Maxwellians in 𝒦_n with parameters α^{(n)}, n → ∞. They are constant orbits. So by Proposition 5.6 (𝔇 = 0) ρ ≤ R₁, and by Proposition 5.4 all moments are bounded.
Suppose |α^{(n)}| → ∞ along a subsequence and α^{(n)}/|α^{(n)}| → b. If b·φ > 0 at an interior point of Par, then M_i/ϵ² → ∞ uniformly on a square, which contradicts ρ ≤ R₁. So b·φ ≤ 0 on Par, and either b·φ is a negative constant, or b·φ = −b′((ξ−w)²+|v_⊥|²)−b″ with b′ > 0, b″ ≥ 0. In both cases, for every neighbourhood 𝖴 of z = (w,w²) (for 𝖴 = ∅ in the first case or if b″ > 0) the mass outside 𝖴 tends to 0: for |v| ≤ R the exponents tend to −∞ uniformly outside 𝖴, and the mass of {|v| > R} is ≤ C₀P/R². As ρ ≥ ρ_*, the measures f_{M^{(n)}} converge to a multiple ρ₀δ_{we₁}, ρ₀ > 0. The fluxes converge, so j = ρ₀w, P = ρ₀w², E = ρ₀w³ and E = P²/j, a contradiction to c₀ > 0.
So α^{(n)} is bounded. Every limit point α has ∫e^{α·φ}dv ≤ R₁, so α₂ < 0, and f_{M^{(n)}} → e^{α·φ}dv with all moments; the fluxes of e^{α·φ} are (j,P,E). So α ∈ {α₋,α₊}, M_± = e^{α_±·φ}.
Near α_± the functions Ψ_n(α) := Σξ_iπϵ²e^{α·φ_i}φ_i converge in C¹ to Ψ(α) := ∫ξe^{α·φ}φdv (Riemann sums, Gaussian decay), and DΨ(α_±) is invertible. So for n ≥ n₀ there is exactly one solution of Ψ_n(α) = J near α₋, one near α₊, no other one, and DΨ_n = Σξ_iM_iφ_i⊗φ_i is invertible there. Use Lemma 3.2(v). Finally h(M) = Σξ_iM_i(log M_i−1) = α·J+(log(πϵ²)−1)j, so h(M₋^n)−h(M₊^n) → (α₋−α₊)·J = H_∞. ∎

By Propositions 6.1 and 4.1, for every n ≥ n₀ there is an orbit F^n with F^n(−∞) = M₋^n, F^n(+∞) = M₊^n, and by Lemma 3.2(iv)
(6.1) ∫_ℝ𝔇(F^n(x))dx = h(M₋^n)−h(M₊^n) ≤ H := H_∞+1.
We write f^n(x,dv) := f_{F^n(x)}(dv), ρ_n(x) for its mass. By Proposition 5.6 and (6.1)
(6.2) ∫_ℝρ_nlog₊(ρ_n/R₁)dx ≤ H/c₅.

---

## 7. Compactness

𝒪 := {v ∈ ℝ³: ξ ≠ 0}, 𝗃(A,B) := (A−B)log(A/B) for A,B ≥ 0 (𝗃(0,0) = 0, 𝗃(A,0) = 𝗃(0,A) = ∞ for A > 0); this is a convex, lower semicontinuous function, homogeneous of degree 1. For measures Π,Π′ put 𝒥(Π,Π′) := ∫𝗃(dΠ/dλ,dΠ′/dλ)dλ, λ = Π+Π′. For a symmetric measure μ with ∫(1+|v|)dμ < ∞ let Π_μ be the image of g μ(dv)μ(dv_*)dσ under (v,v_*,σ) ↦ (z(v),z(v_*),z(v′),z(v′_*)) ∈ (ℝ²)⁴, and let Π′_μ be its image under the exchange of the first two with the last two arguments. If μ = f dv, then Π_μ has the density ff_* and Π′_μ the density f′f′_* with respect to the image of g dvdv_*dσ. So
(7.1) ¼𝒥(Π_μ,Π′_μ) = D(f) := ¼∭g(f′f′_*−ff_*)log(f′f′_*/(ff_*))dσdvdv_*.

**7.1. Lemma S.** *If 𝒥(Π_μ,Π′_μ) < ∞, then μ is a multiple of a Dirac mass or absolutely continuous.*
(The hypothesis of Lemma S in Section 1 implies this one: the functional 𝒥 does not increase under images.)
*Proof.* Let μ not be a multiple of a Dirac mass; then n(v) := ∫|v−v_*|μ(dv_*) > 0 for all v. As 𝒥 < ∞, Π_μ and Π′_μ are mutually absolutely continuous. So are their first marginals, which are the images of nμ and of Q⁺(μ,μ) := the law of v′ under gμ(dv)μ(dv_*)dσ. Both are symmetric, so μ ≪ Q⁺(μ,μ). By (2.4) P_σ(v′_⊥ = 0) = 0 if g > 0; so Q⁺(μ,μ)({v_⊥ = 0}) = 0 and hence μ({v_⊥ = 0}) = 0. By symmetry the directions of v_⊥ and v_{*⊥} are independent and uniformly distributed under μ⊗μ; so V_⊥ ≠ 0 and g > 0 almost everywhere. For such v,v_* the vectors e₁ and V are linearly independent, and (ξ′,|v′|²) = (m+rσ·e₁,𝓔/2+2rσ·V) has an absolutely continuous law in ℝ², because the projection of σ to a plane has the density (2π)^{−1}(1−|p|²)^{−1/2} on the unit disc. So the image of Q⁺(μ,μ) in the variable z is absolutely continuous, and as Q⁺(μ,μ) is symmetric, it is absolutely continuous in ℝ³. ∎

**7.2. Lemma (functional equation).** *(i) Let 0 ≤ G ∈ L¹(ℝ³), G ≠ 0, ∫|v|G dv < ∞, GG_* = G′G′_* for a.e. (v,v_*,σ). Then G(v) = Ae^{−b|v−w|²}, A,b > 0. (ii) If 0 ≤ f ∈ L¹(ℝ³), f ≠ 0 and D(f) < ∞, then f > 0 almost everywhere.*
*Proof.* (i) G(v)G(v_*) is equal a.e. to its average over σ, i.e. the function GG_* on ℝ⁶ is invariant under the maps (V,v−v_*) ↦ (V,R(v−v_*)), R ∈ SO(3). These maps are orthogonal on ℝ⁶ in the variables (v,v_*). So its Fourier transform has the same invariance: Ĝ(ζ)Ĝ(ζ_*) = Ĝ(ζ′)Ĝ(ζ′_*) for *all* ζ,ζ_* and all ζ′,ζ′_* with the same sum and |ζ′−ζ′_*| = |ζ−ζ_*|. Ĝ is C¹ and Ĝ(0) > 0. On a ball around 0 on which Ĝ ≠ 0 let ℓ = log Ĝ (continuous branch). Differentiating at ζ′ = ζ, (∇ℓ(ζ)−∇ℓ(ζ_*))·τ = 0 for τ ⊥ ζ−ζ_*. So X(ζ) := ∇ℓ(ζ)−∇ℓ(0) is of the form λ(ζ)ζ, and for linearly independent ζ,ζ_* the vector λ(ζ)ζ−λ(ζ_*)ζ_* is parallel to ζ−ζ_*, hence λ(ζ) = λ(ζ_*). So λ is constant and Ĝ = exp(α+β·ζ+γ|ζ|²) on the ball. This formula shows Ĝ ≠ 0 on the closed ball; so the largest such ball is ℝ³. As Ĝ → 0 at infinity and G is real, γ < 0 and iβ, α are real. (ii) As 𝗃(A,0) = ∞, 1_X(v)1_X(v_*) = 1_X(v′)1_X(v′_*) a.e. for X = {f > 0}. Apply (i) to G = 1_Xe^{−|v|²}. ∎

**Proposition 7.3.** *Let x_n ∈ ℝ and g^n(x,·) := f^n(x_n+x,·), G^n(x) := F^n(x_n+x). There are a subsequence (not relabelled) and a mild solution f of (1) with (a), (b), (d), (e), (f) of Theorems 5, 6 and f > 0 a.e., such that:*
*(i) ∫ψg^n(x,dv) → ∫ψf(x,dv), locally uniformly in x ∈ ℝ, for every symmetric ψ ∈ C_c(𝒪); here f(x,dv) is, for every x, a symmetric measure on 𝒪, and f(x,dv) = f(x,v)dv for a.e. x;*
*(ii) for a.e. x, g^n(x,·) → f(x,v)dv narrowly on ℝ³ and with all moments;*
*(iii) ∫_ID(f(x,·))dx ≤ liminf_n∫_I𝔇(G^n)dx for every interval I.*

*Proof.* C_ψ denotes constants that depend on (j,P,E) and ψ. By Section 5 and (6.2), for all x: m_s ≤ C_sPa^{s−2} if n ≥ n₀(s), and the functions ρ_n(x_n+·) are uniformly integrable on bounded intervals, uniformly in n and in the position of the interval.

*Step 1: equicontinuity.* Let ψ ∈ C_c¹(𝒪) be symmetric, χ := ψ/ξ, supp χ ⊂ {|ξ| ≥ 2η₀, |v| ≤ R}. Then (d/dx)Σψ_iG_i^n = Σχ_i𝒩_i(G^n) = ½ΣG_iG_j𝐄_{ij}[g1_𝒜(χ_k+χ_l−χ_i−χ_j)]+κ_nΣχ_i(M_i−G_i). If the bracket is not 0, then e_i+e_j ≥ 4η₀², so max(|v_i|,|v_j|) ≥ η₀; and Σ_{|v_i|≥η₀}G_i ≤ m₂/η₀² ≤ C_ψ. The terms with χ_i,χ_j are ≤ C_ψΣ_jG_j(R+|v_j|+1) ≤ C_ψρ_n. For the terms with χ_k,χ_l note that 𝐄_{ij}[g1_{|ξ′|≤R+1}] ≤ 2(R+1) by (2.1); so they are ≤ C_ψΣ_{max(|v_i|,|v_j|)≥η₀}G_iG_j ≤ C_ψρ_n. So
(7.2) |(d/dx)∫ψg^n(x,dv)| ≤ C_ψρ_n(x_n+x).
Hence these functions are bounded and equicontinuous. A diagonal argument over a countable dense set of ψ gives (i), with measures f(x,dv) on 𝒪.

*Step 2.* *Claim: let x ∈ ℝ, and let 𝔇(G^n(x)) be bounded along a subsequence. Then f(x,dv) has a density f(x,v), g^n(x,·) → f(x,v)dv narrowly on ℝ³ and with all moments along this subsequence, and D(f(x,·)) ≤ liminf 𝔇(G^n(x)) along it.* By Proposition 5.6 ρ_n(x_n+x) is bounded. So by the moment bounds every subsequence has a further subsequence along which g^n(x,·) converges narrowly, with all moments, to a symmetric measure μ on ℝ³; μ = f(x,·) on 𝒪, and μ has the fluxes (j,P,E). Let Π^n be the measure with the mass G_iG_jΓ_{ij}^{kl} at (i,j,k,l) ∈ (ℝ²)⁴, and Π′^n its image under the exchange, which has there the mass G_kG_lΓ_{ij}^{kl}. For Φ ∈ C_c((ℝ²)⁴), ∫ΦdΠ^n = ΣG_iG_j𝐄_{ij}[g1_𝒜Φ(i,j,k,l)]. On bounded sets of pairs gP_σ(𝒜^c) ≤ 16η+o(1) → 0 by (3.3), and the lattice points differ from z(v),…,z(v′_*) by at most ϵ. So ∫ΦdΠ^n = ∬g^n(x,dv)g^n(x,dv_*)E[gΦ]+o(1), where E is the expectation over the angles and σ; this is a continuous function of (z(v),z(v_*)) with compact support. Hence Π^n → Π_μ and Π′^n → Π′_μ weakly-*. Since 𝗃 is convex, lower semicontinuous and 1-homogeneous, 𝒥 is lower semicontinuous (Reshetnyak; it is a supremum of functionals (Π,Π′) ↦ ∫pdΠ+∫qdΠ′ with p,q ∈ C_c). So
¼𝒥(Π_μ,Π′_μ) ≤ liminf ¼𝒥(Π^n,Π′^n) ≤ liminf 𝔇(G^n(x)) < ∞.
By Lemma S μ is absolutely continuous or a multiple of a Dirac mass. The second case is impossible: by symmetry μ = ρ₀δ_{we₁}, and the fluxes would give E = P²/j. So μ({ξ = 0}) = 0, μ = f(x,·) does not depend on the subsequence, and (7.1) gives the last assertion.

*Step 3.* By Fatou's lemma and (6.1) liminf_n𝔇(G^n(x)) < ∞ for a.e. x. With Step 2 we get (iii), D(f(x,·)) < ∞ and the existence of the density for a.e. x. Let d_n(x) be the distance of g^n(x,·) and f(x,v)dv in a metric for narrow convergence on ℝ³. For A,δ′ > 0 and a bounded interval I the measure of {x ∈ I: 𝔇(G^n(x)) ≤ A, d_n(x) > δ′} tends to 0: otherwise a set of positive measure of points x belongs to infinitely many of these sets, which contradicts Step 2. The set {𝔇(G^n) > A} has measure ≤ H/A. So d_n → 0 in measure on I. Passing to a subsequence we get d_n → 0 a.e., i.e. (ii). In particular ρ_n(x_n+x) → ρ(x) := ∫f(x,v)dv a.e., and by the uniform integrability in L¹_loc(ℝ).

*Step 4: the equation.* Let χ ∈ C_c¹(ℝ×𝒪) be symmetric in v. By (3.4) and (3.5)
0 = ∫(Σξ_iG_i∂_xχ(x,i)+½ΣG_iG_j𝐄_{ij}[g1_𝒜(χ_k+χ_l−χ_i−χ_j)]+κ_nΣχ_i(M_i−G_i))dx.
By (i), the first term converges to ∬ξf∂_xχ dvdx. The last one tends to 0. For a.e. x the second one converges to ½∬ff_*E_σ[g(χ′+χ′_*−χ−χ_*)]dvdv_* by (ii) and gP_σ(𝒜^c) → 0; and by Step 1 it is ≤ C_χρ_n(x_n+x), which converges in L¹_loc. So its integral converges. The estimates of Step 1 for f instead of g^n show that Q⁺(f,f) and ν(f)f are in L¹_loc(ℝ×𝒪), with ∫_I∫_{suppχ}(Q⁺+νf)dvdx ≤ C_χ∫_Iρdx. Hence ∬(ξf∂_xχ+Q(f,f)χ)dvdx = 0. As f and Q(f,f) are symmetric, this holds for all χ ∈ C_c¹(ℝ×𝒪). So ∂_xf = ξ^{−1}Q(f,f) ∈ L¹_loc(ℝ×𝒪) in the sense of distributions, and f is a mild solution. (The measure f(x,dv)dx on ℝ×𝒪 is absolutely continuous by Fubini's theorem; f(x,v) denotes its density, a measurable function of (x,ξ,|v_⊥|), and for a.e. x it is the density of f(x,dv).) Moreover ∫_I∫_𝖢|∂_xf|dvdx ≤ C_𝖢∫_Iρdx < ∞ for compact sets 𝖢 ⊂ 𝒪. So the version of f that is absolutely continuous in x belongs to C(ℝ;L¹(𝖢)), and with (i) f(x,dv) = f(x,v)dv holds on 𝒪 for *every* x. We use this version.

*Step 5: bounds.* (a), (d), (f) and the bound for ∫|v|²f follow from (ii) and Section 5, for a.e. x; j² ≤ Pρ(x) by Cauchy–Schwarz. (e) follows from Proposition 5.5(ii), (6.2) and Fatou's lemma, (b) from (iii) with I = ℝ and (6.1). Finally f > 0 a.e. by Lemma 7.2(ii). ∎

---

## 8. The limits at ±∞

Let (ψ_m) be a sequence of symmetric functions in C_c(𝒪) with the following property: 𝒪 is the union of an increasing sequence of compact sets 𝖢_k contained in the interior of 𝖢_{k+1}, and for every k the ψ_m with support in 𝖢_{k+1} are dense, in the maximum norm, in the symmetric functions of C_c(𝒪) with support in 𝖢_k. Let d(μ,μ′) := Σ_m2^{−m}min(1,|∫ψ_mdμ−∫ψ_mdμ′|) for symmetric measures on 𝒪. For every n the map x ↦ f^n(x,·) is continuous for d. d(M₋,M₊) > 0. Let ϑ := d(M₋,M₊)/4.

**Lemma 8.1.** *For every ϑ′ > 0 there are n(ϑ′) and 𝗁(ϑ′) > 0 such that for n ≥ n(ϑ′) and x₀ ∈ ℝ: if d(f^n(x₀,·),M_±) ≥ ϑ′ for both signs, then ∫_{x₀−1}^{x₀+1}𝔇(F^n)dx ≥ 𝗁(ϑ′).*
*Proof.* Otherwise there are, for a sequence n → ∞, points x_n with d(f^n(x_n,·),M_±) ≥ ϑ′ and ∫_{x_n−1}^{x_n+1}𝔇(F^n)dx → 0. Apply Proposition 7.3. D(f(x,·)) = 0 for a.e. x ∈ (−1,1), so ff_* = f′f′_* and by Lemma 7.2 f(x,·) is a Maxwellian for a.e. x ∈ (−1,1). Hence Q(f,f) = 0 and ∂_xf = 0 on (−1,1)×𝒪. So f(x,·) = M does not depend on x ∈ (−1,1), and M has the fluxes (j,P,E), i.e. M ∈ {M₋,M₊}. But d(f(0,·),M_±) ≥ ϑ′ by (i). Contradiction. ∎

**8.2. Choice of the shifts.** Let n be large. Take a maximal set of points x₁,…,x_q with mutual distances ≥ 2 in the closed set 𝖡^n := {x: d(f^n(x,·),M_±) ≥ ϑ for both signs}. By Lemma 8.1 and (6.1) q ≤ H/𝗁(ϑ). The set 𝖡^n is contained in the union of the intervals [x_i−2,x_i+2]. The complement of this union consists of at most q+1 open intervals, and on each of them f^n(x,·) stays at a distance < ϑ from exactly one of M₋,M₊ (the two sets are open and disjoint, the interval is connected); we call it of type − or +. By Proposition 6.1 the interval that reaches −∞ is of type −, the one that reaches +∞ is of type +. Along a subsequence the number of these intervals is constant and each length converges in (0,∞] or to 0. Consider only those with length → ∞ (this includes the first and the last one), in their order on the line. The first has type − and the last has type +. So there are two consecutive ones, I′_n of type − and I″_n of type +. The distance between the right end b_n of I′_n and the left end of I″_n is bounded, say ≤ L₁, since only finitely many intervals with bounded lengths lie between them.
Apply Proposition 7.3 with x_n := b_n. For the limit f we get, by (i),
(8.1) d(f(x,·),M₋) ≤ ϑ for all x < 0, d(f(x,·),M₊) ≤ ϑ for all x > L₁.

**8.3. First part of (c).** *d(f(x,·),M₋) → 0 as x → −∞.* Otherwise there are 0 < ϑ₁ < ϑ and points x_k → −∞ with mutual distances ≥ 2 and d(f(x_k,·),M₋) ≥ ϑ₁. Let K be an integer. For n large, d(f^n(b_n+x_k,·),M₋) ≥ ϑ₁/2 and, by (8.1), d(f^n(b_n+x_k,·),M₊) ≥ 4ϑ−2ϑ ≥ ϑ₁/2 for k = 1,…,K. By Lemma 8.1 ∫𝔇(F^n)dx ≥ K𝗁(ϑ₁/2). For large K this contradicts (6.1). In the same way d(f(x,·),M₊) → 0 as x → +∞. As ∫_{|ξ|≥η₀}f(x,dv) ≤ P/η₀², convergence in d implies ∫ψf(x,dv) → ∫ψM_±dv for all symmetric ψ ∈ C_c(𝒪), and for all ψ ∈ C_c(𝒪) by averaging over the rotations about e₁.

**8.4. Second part of (c).** Consider x → +∞; the other case is the same. If the assertion is false, there are ϵ′,ϵ₁ > 0 and y_k → ∞ such that ‖f(x,·)−M₊‖_{L¹} > ϵ′ on a subset X_k of [y_k,y_k+1] of measure ≥ ϵ₁. As ∫_{y_k}^{y_k+1}D(f(x,·))dx → 0 and ∫_{y_k}^{y_k+1}ρdx ≤ 2C₁, there are x_k ∈ X_k such that G_k := f(x_k,·) satisfies D(G_k) → 0, ∫G_kdv ≤ C, and has the moment bounds (d) and the fluxes (j,P,E).
*G_k → M₊ narrowly.* Let μ be a narrow limit of a subsequence. By 8.3 μ = M₊dv on 𝒪. As in Step 2 of Proposition 7.3, 𝒥(Π_μ,Π′_μ) ≤ liminf 4D(G_k) = 0, and by Lemma S μ is absolutely continuous. So μ = M₊dv.
*Q⁺(G_k,G_k)−ν(G_k)G_k → 0 in L¹(ℝ³).* From (√A−√B)² ≤ ¼𝗃(A,B) we get |A−B| ≤ 𝗃(A,B)^{1/2}(A+B)^{1/2}. So the L¹ norm is ≤ (4D(G_k))^{1/2}(2∬gG_kG_{k*}dvdv_*)^{1/2} → 0.
*Q⁺(G_k,G_k) → Q⁺(M₊,M₊) in L¹(ℝ³).* For z₁,z₂ ∈ Par let w(z₁,z₂;·) ∈ L¹(ℝ²) be the density of the law of z(v′), weighted with g, if v ~ κ_{z₁}, v_* ~ κ_{z₂}, σ are independent. It exists if not both rings are points of the axis (proof of Lemma S), and on this set of pairs (z₁,z₂) ↦ w(z₁,z₂;·) is continuous with values in L¹: for fixed angles with g > 0, V_⊥ ≠ 0 the density is an affine image of a fixed integrable function, depending continuously on z₁,z₂, its norm is g, and the exceptional angles form a null set (where g = 0 the norm is 0). Let ω_τ(z₁,z₂) ∈ [0,1] be continuous, with compact support in {|v_⊥|²+|v_{*⊥}|² > 0}, ω_τ ↑ 1 there as τ → 0. Then ∬G_kG_{k*}ω_τw dvdv_* → ∬M₊M_{+*}ω_τw dvdv_* in L¹(ℝ²) as k → ∞, because ω_τw is a continuous function with compact support and values in L¹. The remainder has L¹ norm ∬G_kG_{k*}(1−ω_τ)g dvdv_*, which converges to ∬M₊M_{+*}(1−ω_τ)g dvdv_* as k → ∞, and this tends to 0 as τ → 0.
*Conclusion.* ν(G_k)G_k → Q⁺(M₊,M₊) = ν(M₊)M₊ in L¹. ν(G_k) → ν(M₊) locally uniformly and ν(M₊) > 0. So G_k → M₊ in L¹_loc, and in L¹(ℝ³) by the bound of the second moments. This contradicts ‖G_k−M₊‖_{L¹} > ϵ′.

This proves (c). With Proposition 7.3, Theorems 5 and 6 are proved. ∎

---

## 9. Bounded density, Gaussian tails, strong limits (Theorem 7)

In this section F = F^n is one of the orbits of Section 6 (so ∫𝔇dx ≤ H), except in 9.1 and 9.2, where F is any orbit. n ≥ n₀. In 9.1 and 9.3 the constants are absolute. In 9.2 and from 9.4 on, all constants (C, c, c₈, c₉, …, R₂, R₃) depend on (j,P,E) only, unless they are called absolute. o(1) → 0 as n → ∞, uniformly in the orbit and in x.

**9.1. Gaussian tails.** *There are absolute constants c₄,C > 0 such that, with b₀ := c₄/a², Σ_iF_i(x)(e^{b₀e_i}−1) ≤ Cb₀P = Cc₄ρ_* for every orbit, all x and n ≥ n₀.*
*Proof.* We assume c₄ ≤ 1 from the beginning, so that the constants below are absolute; at the end c₄ is made smaller. For an integer q ≥ 2 and b ∈ (0,b₀] let
𝖾(t) := Σ_{p=1}^q(bt)^p/p!, 𝖾̂(t) := Σ_{p=2}^q(bt)^p/p!, 𝖤 := ΣF_i𝖾(e_i), 𝖨 := ΣF_i|v_i|𝖾(e_i), 𝖪 := ΣF_iξ_i𝖾̂(e_i).
All constants below, and n₀, are independent of q and b. *Bootstrap hypothesis:* 𝖤(y) ≤ ρ(y)/16 for all y. We show that it implies
(9.1) 𝖤(y) ≤ C₁₀bP for all y, C₁₀ absolute.
Since P = a²ρ_* ≤ a²ρ, the right side is ≤ C₁₀c₄ρ ≤ ρ/32 for c₄ := min(1,1/(32C₁₀)). The hypothesis holds for small b (F is bounded), sup_y𝖤/ρ is a continuous function of b; so (9.1) holds for b = b₀ and all q, and q → ∞ proves the claim.
*Step 1.* Write z = |v|², z_* = |v_*|². By (2.5) with s = 2p, E_σ[𝖾̂(|v′|²)+𝖾̂(|v′_*|²)] ≤ Σ_{p=2}^q(2/(p+1))b^p(z+z_*)^p/p!. As (p−1)/(p+1) ≥ 1/3 and 2/(p+1) ≤ 2/3 for p ≥ 2, the binomial formula gives
E_σ[𝖾̂(|v′|²)+𝖾̂(|v′_*|²)]−𝖾̂(z)−𝖾̂(z_*) ≤ −⅓(𝖾̂(z)+𝖾̂(z_*))+⅔𝖾(z)𝖾(z_*).
Use (3.5) with φ_i = 𝖾̂(e_i). With g ≤ |v|+|v_*| the last term contributes at most ⅔𝖨𝖤 ≤ ρ𝖨/24. By Jensen's inequality Σ_jF_j𝐄_{ij}g ≥ ρ(|v_i|−a)−Cnϵρ ≥ ρ(½|v_i|−a1_{|v_i|<2a})−Cnϵρ. The set 𝒜^c contributes at most Σ_iF_i𝖾̂(e_i)Σ_jF_j𝐄_{ij}[gP_σ(𝒜^c)]; by (2.4) and the proof of (3.3), gP_σ(𝒜^c) ≤ 16η+C(1+min(z,z_*))/N, so this is ≤ o(1)ρ𝖤. The errors from the lattice and from κ_n are ≤ bPa·o(1)·ρ, because 𝖾̂ and 𝖾̂′ are bounded by b(1+N²)e^{b₀N²} on [0,N²] and ϵ,κ_n ≤ e^{−n³}. Finally 𝖾̂(t) ≤ C(ba²)bt for t ≤ 4a², |v|𝖾̂(z) = |v|𝖾(z)−b|v|³, m₃ ≤ CPa, and 𝖤 ≤ 𝖨/a+CbP. Dividing by ρ:
d𝖪/dy ≤ −(1/12)𝖨+CbPa.
As |𝖪| ≤ 𝖨, the argument of Step 2 of Proposition 5.4 gives |𝖪| ≤ CbPa and ∫_Y𝖨dy ≤ CbPa(1+|Y|). So ∫_Y𝖤dy ≤ CbP(1+|Y|).
*Step 2.* For |v_i| ≥ 4a we have (5.7). By (2.6), whose constant does not depend on s, applied to every power, gE_σ[(𝖾(|v′|²)/|ξ′|)e^{−τ|v′|/2|ξ′|}] ≤ CK(τ)𝖾(𝓔), and 𝖾(z+z_*) ≤ (1+𝖾(z))(1+𝖾(z_*))−1. So, as for (5.4), Σ_i(𝖾(e_i)/|ξ_i|)e^{−τ|v_i|/|ξ_i|}𝖦_i ≤ CK(τ)(2ρ𝖤+𝖤²+bPρ) ≤ CK(τ)ρ(𝖤+bP). (Replacing 𝖾(e_i) by 𝖾(|v′|²) costs a factor ≤ 1+Cnϵe^{b₀(N²+1)}/η² ≤ 2.) With Duhamel's formula and Σ_{|v_i|<4a}F_i𝖾(e_i) ≤ CbP we get 𝖤(y) ≤ CbP+C∫_ℝK(c₃|y−y′|)𝖤(y′)dy′, and (9.1) follows from Step 1 as in the proof of Proposition 5.3. ∎

**9.2. Damping of all velocities.** *(i) L_i ≥ c₉ for all i ∈ 𝖵. (ii) L_i ≥ c₈ρ|v_i| if |v_i| ≥ 2400η.*
*Proof.* Let δ, ℓ be as in Propositions 5.5, 5.6; ℓ ≥ c. First,
(9.2) Σ_jF_j|v_j−w| ≥ 2c₁₁ for all w ∈ ℝ³ (v_j on its ring, average over the angle).
Indeed c₀ ≤ Σξ_j|v_j−ue₁|²F_j ≤ (Σ|v_j−ue₁|F_j)^{1/2}(Σ|v_j|²|v_j−ue₁|³F_j)^{1/2}, and the last factor is bounded by the moment bounds; so Σ|v_j−ue₁|F_j ≥ 4c₁₁; and Σ|v_j−ue₁|F_j ≤ Σ|v_j−w|F_j+ρ|w−ue₁| ≤ 2Σ|v_j−w|F_j.
(α) *|v_i| < δ/2.* Use only the targets with δ < |v_j| ≤ N/51. For them g ≥ |v_j|/2−Cnϵ, r ≥ δ/5, P_σ(𝒜) ≥ ½. So L_i ≥ ¼ℓ−o(1) ≥ c₁₂.
(β) *All i.* By (5.8), and since Σ_{j∈𝖥}F_j(N+|v_j|) = o(1) by the moment bounds, L_i ≥ ½Σ_jF_j𝐄_{ij}g−256ηρ−o(1) ≥ ½ρ|v_i−ue₁|−256ηρ−o(1).
(γ) *|v_i| ≥ δ/2.* The targets with g < 512η have |v_j| ≥ δ/4, so their mass is ≤ C. So L_i ≥ ½Σ_jF_j𝐄_{ij}g−o(1) ≥ ½max(ρ|v_i−ue₁|,2c₁₁)−o(1).
(α) and (γ) give (i). For (ii) let first |v_i−ue₁| ≥ ½|v_i|. If |v_i| ≥ δ/2, (γ) gives L_i ≥ ¼ρ|v_i|−o(1) ≥ ρ|v_i|/8. If 2400η ≤ |v_i| < δ/2, (β) gives L_i ≥ (¼−256/2400)ρ|v_i|−o(1); together with L_i ≥ c₁₂ this is ≥ cρ|v_i|. Now let |v_i−ue₁| < ½|v_i|. Then |v_i| ≤ 2u = 2j/ρ, so ρ|v_i| ≤ 2j and L_i ≥ c₉ ≥ (c₉/2j)ρ|v_i|. ∎

**9.3. A bound for the gain without weight.** *For all v ≠ v_* and τ > 0: gE_σ[|ξ′|^{−1}e^{−τ|v′|/2|ξ′|}] ≤ CK₀(τ), K₀(τ) := (1+τ^{−1/2})e^{−τ/4}.*
*Proof.* Given ξ′ = t, v′_⊥ is uniformly distributed on a circle of radius r_t := (r²−(t−m)²)^{1/2}. So P_σ(|v′_⊥| ≤ z | ξ′ = t) ≤ Cz/r_t, and E_σ[e^{−τ|v′_⊥|/4|t|} | ξ′ = t] ≤ min(1,C|t|/(τr_t)). As |v′| ≥ |t| and |v′| ≥ |v′_⊥|, the left side is ≤ e^{−τ/4}∫_{m−r}^{m+r}|t|^{−1}min(1,C|t|/(τr_t))dt. The part |t| ≤ τr is ≤ (C/τ)∫_{|t|≤τr}dt/r_t ≤ C(1+τ^{−1/2}), because r_t² ≥ r·dist(t,{m−r,m+r}). The part |t| > τr is ≤ ∫_{τr<|t|≤3r}dt/|t| ≤ C(1+τ^{−1/2}) if |m| ≤ 2r; if |m| > 2r then |t| ≥ r on the interval, and it is ≤ 2. ∎

**9.4. The density.** *ρ(x) ≤ R₂ for all x.*
*Proof.* Let R := supρ < ∞ (R ≤ Pn²) and use the variable y. For |v_i| ≥ 2400η we use 9.2(ii) in Duhamel's formula, for |v_i| < 2400η we use L_i/(ρ|ξ_i|) ≥ c₉/(2400ηR), by 9.2(i). As for (5.4), 9.3 gives Σ_i|ξ_i|^{−1}e^{−τ|v_i|/|ξ_i|}𝖦_i ≤ CK₀(τ)ρ². Moreover Σ_{|v_i|<2400η}|ξ_i|^{−1}𝖦_i ≤ Cρ², because gE_σ[η^{−1}1_{|v′|≤2401η}] ≤ η^{−1}g·min(1,Cη²/g²) ≤ C by (2.4). So, with an absolute constant A₁,
(9.3) ρ(y) ≤ A₁∫_ℝK₀(c₈|y−y′|)ρ(y′)dy′+A₁∫_ℝe^{−c₁₃|y−y′|/(ηR)}ρ(y′)dy′.
In the variable y (6.2) reads ∫_ℝlog₊(ρ/R₁)dy ≤ H/c₅. So for X > R₁ the set {y: ρ(y) > X} has measure at most Λ_X := H/(c₅log(X/R₁)). Choose y₀ with ρ(y₀) ≥ R/2 and split the integrals at ρ(y′) ≤ X and ρ(y′) > X:
R/2 ≤ A₁X‖K₀(c₈|·|)‖_{L¹}+A₁R sup_{|𝖹|≤Λ_X}∫_𝖹K₀(c₈|y|)dy+2A₁XηR/c₁₃+A₁RΛ_X.
Choose X, depending only on (j,P,E), so large that the second and the fourth term are ≤ R/16 each. For n ≥ n₀ the third one is ≤ R/16. So R ≤ CX. ∎

**9.5. The marginal in ξ.** *Σ_{i:ξ_i∈𝖩}F_i(x) ≤ R₃|𝖩| for every x and every interval 𝖩 with |𝖩| ≥ ϵ.*
*Proof.* By 9.2(i), F_i(x) ≤ ∫₀^∞e^{−c₉t}𝖦_i(x−tξ_i)dt. If k is the lattice point belonging to z(v′), then ξ_k = ξ₀ means that ξ′ lies in a certain interval of length ϵ, so by (2.1) 𝐄[g1_{ξ_k=ξ₀}] ≤ ϵ. So Σ_{i:ξ_i=ξ₀}𝖦_i ≤ ϵρ²+κ_nρ ≤ 2ϵR₂² (κ_n ≤ ϵe^{−n³}, n ≥ n₀). Hence Σ_{i:ξ_i=ξ₀}F_i ≤ 2ϵR₂²/c₉. Sum over the ≤ 2|𝖩|/ϵ columns in 𝖩. ∎

**9.6. Proof of Theorem 7(g)–(i).** Let f be the limit in 8.2. By Proposition 7.3(ii), 9.1, 9.4 and 9.5 the bounds in (g) and the first two bounds in (h) hold for a.e. x. The bound ν(f)(x,v) ≥ c(1+|v|) follows from ν(f) ≥ ρ|v−ue₁| ≥ ρ_*(|v|−a) and from (9.2) for f(x,·), whose proof uses only the fluxes and the moments; we decrease c₉ so that ν(f)(x,v) ≥ c₉(1+|v|).
(i) By (h) and (g), ‖Q⁺(f,f)(x,·)‖_{L¹}+‖ν(f)f(x,·)‖_{L¹} ≤ C for a.e. x. As ∂_xf = ξ^{−1}Q(f,f), for a.e. x,x′ and every δ′ > 0
‖f(x,·)−f(x′,·)‖_{L¹} ≤ C|x−x′|/δ′+2·2δ′R₃,
where the second term comes from {|ξ| ≤ δ′}. With δ′ = |x−x′|^{1/2}: ‖f(x,·)−f(x′,·)‖_{L¹(ℝ³)} ≤ C|x−x′|^{1/2} for |x−x′| ≤ 1. So after a change on a null set of x, f ∈ C^{1/2}(ℝ;L¹(ℝ³)), and all bounds hold for every x. If ‖f(x_k,·)−M₊‖_{L¹} ≥ ϵ′ for some x_k → ∞, then ‖f(x,·)−M₊‖_{L¹} ≥ ϵ′/2 on intervals of a fixed length around x_k, which contradicts (c). So f(x,·) → M_± in L¹(ℝ³) as x → ±∞. By (g), also ∫(e^{b₀|v|²}−1)M_±dv < ∞, and for b < b₀, R > 0
∫e^{b|v|²}|f−M_±|dv ≤ e^{bR²}‖f−M_±‖_{L¹}+e^{−(b₀−b)R²}∫_{|v|>R}e^{b₀|v|²}(f+M_±)dv,
where the last integral is bounded for R ≥ 1, uniformly in x. ∎

**9.7. Local entropy (part (j)).** Constants depend on (j,P,E). For an interval I let d_I(x) be the distance of x from I.
*Step 1.* *For a.e. (x,v): f(x,v) ≤ ∫₀^∞e^{−c₉t}Q⁺(f,f)(x−tξ,v)dt.* By (1) and ν(f) ≥ c₉, f(x,v) ≤ e^{−c₉s}f(x−sξ,v)+∫₀^se^{−c₉t}Q⁺(f,f)(x−tξ,v)dt for s > 0. For a bounded interval I, ∫_I∫f(x−sξ,v)dvdx = ∫_ℝ∫f(x′,v)1_I(x′+sξ)dvdx′ ≤ ∫_{d_I≤1}ρdx′+∫_{d_I>1}∫_{|ξ|≥d_I(x′)/s}f dvdx′ ≤ C_I(1+s²) by the moment bounds. So ∫₀^∞e^{−c₉s}f(x−sξ,v)ds < ∞ for a.e. (x,v), and the first term tends to 0 along a sequence s → ∞.
*Step 2.* *∫_I∫(1+|v|³)log₊(1/|v_⊥|)f dvdx ≤ C(1+|I|).* Let |I| = 1, 0 < δ ≤ 1. Since ∫₀^∞e^{−c₉t}1_I(x′+tξ)dt ≤ C(1+|v|²)/(1+d_I(x′)²), Step 1 gives
∫_I∫_{|v_⊥|<δ}(1+|v|³)f dvdx ≤ C∫_ℝ(1+d_I(x′)²)^{−1}∫_{|v_⊥|<δ}(1+|v|⁵)Q⁺(f,f)(x′,v)dvdx′ ≤ Cδ,
because the inner integral is ≤ C∬ff_*(1+𝓔^{5/2})gP_σ(|v′_⊥| < δ)dvdv_* and gP_σ(|v′_⊥| < δ) ≤ 2δ by (2.4). Now log₊(1/|v_⊥|) = ∫₀^11_{|v_⊥|<δ}dδ/δ.
*Step 3.* Let Φ(t) := tlog₊t, a convex increasing function with Φ(0) = 0. By Step 1 and Jensen's inequality Φ(f(x,v)) ≤ ∫₀^∞c₉e^{−c₉t}Φ(c₉^{−1}Q⁺(f,f)(x−tξ,v))dt, so as in Step 2
∫_I∫Φ(f)dvdx ≤ C∫_ℝ(1+d_I(x′)²)^{−1}∫(1+|v|²)Φ(c₉^{−1}Q⁺(f,f)(x′,v))dvdx′.
Fix x′. For given v,v_* with g > 0, V_⊥ ≠ 0 let p := (σ·e₁,σ·V_⊥/|V_⊥|); its density is (2π)^{−1}(1−|p|²)^{−1/2}, and z(v′) = (m+rp₁,𝓔/2+2r(mp₁+|V_⊥|p₂)). So the law of z(v′), multiplied by g, has the density w = (2πr|V_⊥|)^{−1}(1−|p|²)^{−1/2} in ℝ², and Q⁺(f,f)(v′) is π^{−1} times the integral of w, taken at z(v′), with respect to ff_*dvdv_*, a measure of mass ρ² ≤ R₂². By Jensen's inequality the inner integral is ≤ C∬ff_*(1+𝓔)∫Φ(Cw)dz′ dvdv_*, and
∫Φ(Cw)dz′ ≤ Cg(1+log₊(1/r)+log₊(1/|V_⊥|)+E_σlog(1/(1−|p|²))) ≤ C(1+g)(1+log₊(1/|V_⊥|)).
The mean of log₊(1/|V_⊥|) over the angle between v_⊥ and v_{*⊥} is ≤ C+log₊(1/|v_⊥|). So with (g) the inner integral is ≤ C(1+∫(1+|v|³)log₊(1/|v_⊥|)f(x′,v)dv), and Step 2 gives ∫_I∫flog₊f dvdx ≤ C(1+|I|). Finally ∫_{f<1}flog(1/f)dv ≤ ∫|v|²f dv+C. ∎

---

## 10. Remarks

1. *What the proof uses of the kernel.* The uniform law of ξ′ (three dimensions, isotropic scattering) enters in (2.1)–(2.3); the factor |v−v_*| is used three times: it cancels the density 1/g of ξ′, it makes the production of |ξ| quadratic in |v−v_*|, and it makes the dissipation of |v|^s control its flux. For other kernels, for example cut-off Maxwell molecules or |v−v_*|^γ with 0 < γ < 1, at least one of these cancellations fails (for small relative velocities the gain term is then not bounded at fixed ξ; for Maxwell molecules the mean free path grows with |v|). We make no claim about them.
2. *Relation to the known formulation.* An open-problem database (entry OP-00577, October 2026) asks for a nonnegative profile, continuous in x with values in L¹((1+|v|²)dv), with locally finite entropy, solving (1) in the sense of distributions, with f(x,·) → M_± in L¹((1+|v|²)dv). Theorem 7 gives this for every Mach number. (The kernel |(v−v_*)·ω|dω used there equals a constant times |v−v_*|dσ; the constant is removed by scaling x.)
3. *The bound for the temperature.* By (g) the energy density and the tails are controlled by a² = (u₋+T₋/u₋)² alone, uniformly in the Mach number: ∫|v|²f ≤ C₀P. The constants are not computed.
4. *Large Mach numbers.* The constants in (a)–(d), (g) that are called absolute are uniform in the Mach number. Those that depend on (j,P,E) are not: c₀/(Pa) behaves like Mach^{−2}.
5. *Open:* uniqueness up to translation; monotonicity of ρ, u, T; smoothness and L^∞ bounds; rate of convergence for strong shocks; other kernels; stability.

---

## 11. Literature

Searches on 22 December 2026 (web, arXiv; "shock profile" with "Boltzmann", "arbitrary Mach number", "large amplitude", "hard spheres"): no existence proof for strong shocks of the Boltzmann equation found. The database entry above (read 22 December 2026) lists the question as open.
– *Weak shocks:* R. Caflisch, B. Nicolaenko, Comm. Math. Phys. 86 (1982), 161–194; T.-P. Liu, S.-H. Yu, Comm. Math. Phys. 246 (2004), 133–179; G. Métivier, K. Zumbrun, Kinet. Relat. Models 2 (2009), 667–705; A. Pogan, K. Zumbrun, J. Differential Equations 264 (2018), 6752–6808; D. Wynter, arXiv:2411.00971; R. Duan, Z. Li, Z. Zhang, arXiv:2608.23056.
– *Stationary Boltzmann equation in a slab, large data:* L. Arkeryd, A. Nouri, Ann. Scuola Norm. Sup. Pisa (4) 27 (1998), 533–556, and Ann. Fac. Sci. Toulouse (6) 9 (2000), 375–413 (abstracts and introductions read). There, too, the variable y with dy = ρdx is used ("a classical transformation of the space variable") and compactness comes from the entropy production. Their weighted mass is prescribed; the estimates of Section 5 do not occur in what we read. That bounded entropy production excludes singular limits (compare Lemma S) is due to L. Arkeryd, A. Nouri, Indiana Univ. Math. J. 44 (1995), 815–839 (abstract read): weak L¹ compactness from a weighted L¹ bound, the entropy production and a weak lower bound.
– *Moments:* Povzner's inequality in the integrated form (2.5) and the summation of moments for Gaussian tails in the homogeneous problem are due to A. V. Bobylev, J. Statist. Phys. 88 (1997), 1183–1214, and A. V. Bobylev, I. M. Gamba, V. A. Panferov, J. Statist. Phys. 116 (2004), 1651–1682. New here is their use along the stationary flow, where the flux of a moment is bounded by its dissipation.
– *Finite systems:* Section 4 is Theorem 2 of `../boltzmann-shock-profiles/constructor_A.md`.
– *Lower semicontinuity:* Yu. G. Reshetnyak, Siberian Math. J. 9 (1968), 1039–1045.
**Verdict.** Theorem 5: new as far as we can tell in the literature; within this project it was proved first in `../boltzmann-shock-profiles/` (04:59 PT, 22 December 2026), and the present text is an independent second proof. Theorems 6 and 7: NEW AS FAR AS WE CAN TELL.

---

## 12. The steps an auditor should attack hardest

1. **Lemma 3.1 and (3.1)–(3.3):** symmetry of the rates, exact conservation on the lattice, allowed outcomes.
2. **Lemma 5.2:** production of |ξ| for truncated kernels, in particular pairs with both velocities near N, and the role of the second part of β; **Lemma 5.1** for Maxwellians with α₂ ≥ 0 (negative temperature) and with small −1/α₂.
3. **Proposition 5.3:** (5.3), (5.4) and the passage from L¹ bounds in y to a pointwise bound. The constant C₀ must not depend on n and not on ρ.
4. **Proposition 5.4:** the sign of the bad pairs, the dependence of B on P/ρ, and Step 2 (it uses |Ψ_s| ≤ m_{s+1}).
5. **Proposition 5.6:** the two sums over 𝖰; the choice L ~ ρ^{3/2}.
6. **Proposition 6.1:** no spurious rest points.
7. **Proposition 7.3, Steps 2 and 3:** convergence for a.e. x although 𝔇 is only bounded in L¹(dx); Lemma S.
8. **8.2:** the choice of two consecutive long intervals.
9. **9.2 and 9.4:** damping of slow particles by fast ones; the third term in the estimate of R.

**Checks made before the release of this file** (they do not replace the audit). Three independent hostile readings: Sections 2–5 (no error, no gap); Sections 6–9 (no error; four gaps of wording, repaired here: measurability and version of f, choice of the functions ψ_m, order of the constants c₄, C₁₀); attacks by special cases, scaling and computation (no counterexample). Numerical observations, not used in the proof: particle simulations of (1) at the Mach numbers 1.2, 1.35, 2, 3, 10, 100 kept ∫|v|²f/P ≤ 2.51 and ρ ≤ 1.01ρ₊; a lattice system of Section 3 with about 200 points had exactly two hyperbolic rest points and a connecting orbit; the symmetry (3.1) was confirmed statistically for about 70000 pairs of reactions.

---

## 13. Proposed text for the sheet (LaTeX)

```latex
\begin{theorem*}
Let $M_\pm$ be Maxwellians on $\R^3$ whose parameters satisfy the Rankine--Hugoniot relations and
$u_-^2>\frac53T_-$ (Mach number larger than $1$, no other restriction). Then the Boltzmann equation for hard spheres,
$\xi\,\partial_xf=Q(f,f)$, has a solution $f>0$ on $\R\times\R^3$ with $f(x,\cdot)\to M_\pm$ as $x\to\pm\infty$.
More precisely, $f\in C^{1/2}(\R;L^1(\R^3))$, $f$ is symmetric about the $x$ axis, and with $a=u_-+T_-/u_-$,
$P=\rho_-(u_-^2+T_-)$ and constants $R_2$ (depending on $M_-$) and $c,C$ (absolute)
\[
\int(e^{c|v|^2/a^2}-1)f(x,v)\,dv\le C\frac P{a^2},\qquad \frac P{a^2}\le\int f(x,v)\,dv\le R_2\qquad(x\in\R),
\]
\[
\int e^{b|v|^2}\,|f(x,v)-M_\pm(v)|\,dv\to0\quad(x\to\pm\infty,\ b<c/a^2),\qquad
\int_I\!\int f|\log f|\,dv\,dx<\infty\ \ (I\text{ bounded}).
\]
\end{theorem*}
\emph{Idea of the proof.} In a collision of hard spheres $\xi'$ is uniformly distributed on an interval of length $|v-v_*|$. So
the gain term, integrated over $v_\perp$, is bounded for every $\xi$. The test function $|\xi|$ has the flux $\int\xi|\xi|f$, which is
at most $\int\xi^2f=P$, and its production controls $\iint ff_*|v-v_*|^2$. In the variable $y$, $dy=\rho\,dx$, this bounds
the energy locally in mean, and by the first property pointwise. For $s>2$ the dissipation of $\int|v|^sf$ controls its flux; this
bounds all moments. A fixed amount of energy has to be transported at every $x$, so cold dense gas can fill only a bounded number
of mean free paths, and its entropy production is large; this bounds $\rho$. In the variables $(\xi,|v|^2)$ all conservation laws are
linear, so the equation has a discretization with exact collisions, for which the two Maxwellians are joined by an orbit
(a topological argument for finite systems). All bounds are uniform, and compactness follows from the entropy production.
```

## Errata after the audit

*Added on 22 December 2026, 07:39 PT. The version that was audited has the md5 6b3b9005842b86e9eec846691e6308a6; nothing above this line was changed.*

The hostile audit (`audit_hostile_A.md`, 07:09 PT) confirms Theorems 5–7 and Lemma S. The blind reconstruction of level 1 (`blind_reconstruction_A.md`, 07:27 PT) proves Theorems 6 and 7 and Proposition A in another way, and more: (d), (g), the lower bound of ν(f) in (h) for almost every x, and (e) with a constant that depends also on the total entropy production hold for **every** solution as in Theorem 5(a)–(c); all of (d)–(j) hold for every such solution with ρ ∈ L²_loc(ℝ), and then ρ is bounded. No proof changes. F1, W1, W2 are the numbers of the audit.

1. **F1 (Remark 10.2; equation in the sense of distributions on ℝ×ℝ³).** Step 4 of Proposition 7.3 gives the equation on ℝ×{ξ ≠ 0}. Add: "Let Ψ ∈ C_c^∞(ℝ×ℝ³) and test with Ψχ₀(ξ/ε), χ₀ = 0 near 0, χ₀ = 1 for |ξ| ≥ 1. No derivative in ξ occurs, and ξf, Q⁺(f,f), ν(f)f are in L^∞(ℝ;L¹(ℝ³)) by (g), (h); let ε → 0."
2. **W1 (Section 13).** Read "f > 0 almost everywhere".
3. **W2 (Section 13).** The constants R₂, R₃, c₉ and C₁₄ depend on (j,P,E), so on the Mach number; only C_s in (d) and c₄, C in (g) do not.
4. **Remark of the blind reconstruction.** (f) is trivial: E = ∫ξ|v|²f dv ≤ ∫|v|³f dv.
