Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): eigenfunctions of metrics close to the round metric on S²

Read: the common rules and, in the repository, only `blind_statements_A.md` (md5 8874dcb0e9b0b6bec55b9613664c3ae7). The hints were **not** opened. The statements file allows the lemmas of a paper on small potentials; the task forbids that paper, so nothing from it is used. The record is in Section 11.

## 0. Verdicts

| Claim | Verdict | Proof |
|---|---|---|
| Theorem 1 | **VALID** | Theorem A + Section 2 |
| Theorem 2 (a) | **VALID** | Theorem A + Section 2 |
| Theorem 2 (b) | **VALID** | (a) + Section 9 |
| Theorem 3 | **VALID** | Theorem A + Section 3 |
| Theorem 5 | **VALID** | Theorem A (ii) |

No correction of the statements is needed. In Theorem 3 the number s_0 depends on d_1, d_2, d_3 **and δ**, as the order of the quantifiers says.

**Route.** (1) Averaging: the geodesic flow of e^{2εf}g_0 is, up to O(ε^m), integrable; its tori are unions of great circles C_ζ, ζ in a level curve Γ of F = f̄. (2) An eigenfunction on such a torus is, near a point x, a sum of waves, one for every point of Γ∩C_x, and the squared amplitude of the wave is proportional to 1/|∂_sF|, the derivative of F along C_x. If there are exactly two waves and their amplitudes are different, then the nodal lines are long: there are O(λ/R) nodal domains for every R. If the amplitudes were equal (as for quadratic f), there would be ≈ λ of them. (3) f is chosen so that this holds for most curves Γ and most x. (4) KAM theory gives the tori, a symbol calculus gives quasimodes, and the parameter t (or ε) separates the quasi-eigenvalues for almost every value; a counting argument then shows that most eigenvalues come in pairs that belong to one torus and its reflection.

## 1. Notation and the criterion

**1.1.** S = S², A(x,ξ) = |ξ|_{g_0} on T*S∖0, Φ_s its flow (period 2π), α = ξdx, G_g(x,ξ) = |ξ|_g. So G_{e^{2εf}g_0} = e^{−εf}A. {·,·} is the Poisson bracket and X_H the Hamiltonian field; X_Hb = {H,b}. σ(x,ξ) = (x,−ξ) and −T = σ(T) for T ⊂ T*S. For (x,ξ) ≠ 0 let ζ = x×ξ/|ξ| ∈ S; the fibres of ζ on {A = 1} are the lifted oriented great circles C_ζ, and ζ∘σ = −ζ. 𝕋² = (ℝ/2πℤ)². Areas on S are taken with respect to g_0 unless stated otherwise.

**1.2 Admissible levels.** Let f ∈ C^∞(S) be even and F = f̄ ∈ C^∞(S); F is even. Let 𝒞 ⊂ ℝ be a finite union of disjoint compact intervals 𝒞_l of positive length. 𝒞 is *admissible* if

(A1) dF ≠ 0 on F^{−1}(𝒞), and F^{−1}(c) = Γ_c ∪ (−Γ_c) for c ∈ 𝒞, with a simple closed curve Γ_c, Γ_c ∩ (−Γ_c) = ∅;
(A2) a″(c) ≠ 0 on 𝒞, where a(c) = |D_c|/2π and D_c is the component of S∖Γ_c that does not contain −Γ_c.

F^{−1}(𝒞_l) has two components U_l and −U_l (annuli), and we choose Γ_c ⊂ U_l for c ∈ 𝒞_l. D_c and −D_c are disjoint, so 0 < a < 1. |a′(c)| = (2π)^{−1}∫_{Γ_c}|∇F|^{−1}dℓ > 0. Both conditions also hold on a slightly larger union 𝒞′ of intervals. We have Σ_l|a(𝒞_l)| = Σ_l|U_l|/2π = |F^{−1}(𝒞)|/4π.

**1.3 Domination.** For x ∈ S let ∂_s be the derivative along C_x (arc length). For η, τ_0 > 0 let X_c(η,τ_0) be the set of all x ∈ S such that |F−c| + |∂_sF| ≥ τ_0 on C_x, C_x∩Γ_c consists of two points ζ_1, ζ_2, and |∂_sF(ζ_2)| ≥ (1+η)²|∂_sF(ζ_1)| for one of the two orders.

**Theorem A.** *There is an absolute constant C_* with the following property. Let f be even and smooth, F = f̄, 𝒞 admissible, 𝒞_d ⊂ 𝒞 a finite union of compact intervals of positive length, and let η, τ_0, δ_2 > 0 be such that |S∖X_c(η,τ_0)| < δ_2 for all c ∈ 𝒞_d. Let κ_1 = 1 − |F^{−1}(𝒞)|/4π, ν = |F^{−1}(𝒞_d)|/4π, and ς_0 > 0. Then there are ε_0 > 0 and, for 0 < ε < ε_0, open sets 𝒲_ε ⊂ ℳ with e^{2εf}g_0 ∈ 𝒲_ε, such that for every g ∈ 𝒲_ε there is t_g > 0 so that for almost every t ∈ (−t_g,t_g) and g_t = e^{2tf}g:*

(i) liminf_{X→∞}𝔭_{δ′}(g_t;X) ≥ ν − 2κ_1 − ς_0 for δ′ = C_*δ_2;
(ii) *there is a set 𝖬 ⊂ ℕ of lower density ≥ 1 − 3κ_1 − ς_0 that has the property stated in Theorem 5 (for g_t instead of g_ε).*

**1.4 Theorem A ⇒ Theorems 1, 2(a), 5.** In Section 2 we construct, for given δ, an even polynomial f with κ_1 ≤ δ/10, ν ≥ 1−δ/10, C_*δ_2 ≤ δ/2. Take ς_0 = δ/10 and 𝒲 = ∪_{0<ε<ε_0}𝒲_ε. This is Theorem 2(a), even with δ/2-poor eigenvalues and the bound 1 − δ/2. For Theorem 1 apply it to g = g_ε = e^{2εf}g_0: e^{2tf}g_ε = g_{ε+t}. So almost every point of the interval (ε−t_{g_ε}, ε+t_{g_ε}) has the property, and countably many of these intervals cover (0,ε_0). In the same way (ii) gives Theorem 5.
