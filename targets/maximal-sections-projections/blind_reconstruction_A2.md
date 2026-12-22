Curated by Paata Ivanisvili

# Blind reconstruction A2 (level 1) — `blind_statements_A2.md` (md5 7f08dbf75aeb9a038a15ce20b80f3e7b)

22 December 2026, from 11:17 PT; @@STATUS@@

Read: the statement file and the common rules, nothing else of the target folder. Level 1; the hints were not opened.

## 0. Verdicts

| Claim | Verdict | Where |
|---|---|---|
| **3** (all d ≥ 3; "Theorem" on the exact solution) | **VALID**, complete own proof | Sections 1–4 |
| **4** (3 ≤ d ≤ 6) | **VALID**, complete own proof; d = 3 by a maximum principle, d = 4, 5, 6 by an identity | Section 5 |
| **1** (3 ≤ d ≤ 6) | **VALID** (3 and 4) | Section 6 |
| **2** (d = 3) | **VALID** (1) | Section 6 |
| **5** (2 ≤ k ≤ 5) | **VALID** (3 and 4 with d = k+1) | Section 6 |

No correction of a statement is needed. One theorem is imported: the implicit function theorem of X. Saint Raymond (Section 4).

**Route.** (1) For bodies of revolution P_K ≡ κ_{d−1} can be solved exactly: one free function g. (2) κ_{d−1}−M_K is ½|S^{d−2}|ε²(1−S²)·Var g(St)+O(ε³), with a representation that is smooth up to ε = 0. (3) The linearized equation compares the two ends of a section, at the normals ξ₊(S) and −ξ₋(S), with ξ₊−ξ₋ = 2ε(1−S²)(𝔼g(St)−g(S))+O(ε²). This is a difference equation with a step of order ε. It has a right inverse with bounds that do not depend on ε, because the step is a contraction with the factor 1−cε in a norm with the weight e^{−γz}. (4) Nash–Moser with constants uniform in ε. (5) For Claim 4 an identity for (g(S)−𝔼g(St))².

**Notation.** α = (d−2)/2; t has the density c_d(1−t²)^{α−1} on [0,1]; 𝔼 and Var refer to t. S ∈ (0,1), C = √(1−S²). For a body of revolution M_K(u) and P_K(u) depend only on S = √(1−⟨u,e⟩²), and we may take ⟨u,e⟩ = C > 0. |·|_s is the norm of C^s.

## 1. Constant brightness, solved exactly

Let g ∈ C^∞[0,1] be constant near 0 and ε > 0 small. For ξ ∈ [−1,1] put

b(ξ) = −(d−1)ε∫_0^ξ η·(d/dη)g(|η|) dη, p = (1+b)^{1/(d−1)}, h(ξ) = 1+εg(0)ξ−ξ∫_0^ξ (p(η)−1)η^{−2}dη.

b is smooth, **odd**, and 0 near 0; so p = 1 near 0 and h is smooth. One checks h−ξh′ = p, h″ = −p′/ξ, and h′ = εg(|ξ|)+O(ε²).

**Lemma 1.** *For small ε the function v ↦ h(⟨v,e⟩) on S^{d−1} is the support function of a convex body of revolution K = K(ε,g) with C^∞ boundary of positive curvature, and P_K ≡ κ_{d−1}.*

*Proof.* The eigenvalues of ∇²h+h on T_vS^{d−1} are ρ₁ = (1−ξ²)h″−ξh′+h (meridian) and p (d−2 times). Both are close to 1. The density of the surface area measure is
F = ρ₁p^{d−2} = p^{d−1}−(1−ξ²)p^{d−2}p′/ξ = 1+b−(1−ξ²)b′/((d−1)ξ).
Since b is odd, F−1 is odd. So P_K(u) = ½∫|⟨u,v⟩|F dv = ½∫|⟨u,v⟩|dv = κ_{d−1}. ∎

The point of ∂K with the normal v = ξe+√(1−ξ²)ω, ω ∈ S^{d−2} ⊂ e^⊥, is X(ξ)e+r(ξ)ω with X = ξh+(1−ξ²)h′, r = √(1−ξ²)p, and X′ = ρ₁, r′ = −ξρ₁/√(1−ξ²).

## 2. The defect P−M

Let A(u,τ) = vol_{d−1}(K∩{⟨x,u⟩=τ}) and x(v) the point with normal v. By the divergence theorem for the constant field u, A(u,τ) = ∫_{⟨x(v),u⟩>τ}⟨v,u⟩F dv and P_K(u) = ∫_{⟨v,u⟩>0}⟨v,u⟩F dv. Write v = cosψ θ+sinψ u, θ ∈ Σ = S^{d−1}∩u^⊥. The function ψ ↦ ⟨x(v),u⟩ is strictly increasing, because its derivative is cosψ⟨∇²h_K(v)∂_ψv,∂_ψv⟩. Let ψ_τ(θ) be the place where it equals τ. Then

P_K(u)−A(u,τ) = ∫_Σ dθ ∫_0^{ψ_τ(θ)} sinψ cos^{d−2}ψ F(v)dψ ≥ 0.  (2.1)

Put τ = εT, ψ_τ = εΨ, h = 1+εH. With ξ = ⟨v,e⟩ the equation for Ψ is

sin(εΨ)/ε + H(ξ)sin(εΨ)+H′(ξ)(C−ξ sin(εΨ)) = T, ξ = cos(εΨ)⟨θ,e⟩+C sin(εΨ),  (2.2)

and (2.1) becomes ε²G(ε,S,T), G = ∫_Σ Ψ²∫_0^1 λ·[sin(εΨλ)/(εΨλ)]·cos^{d−2}(εΨλ)F dλ dθ. H, F, Ψ and G are smooth in all variables **including ε at ε = 0**: (p−1)/ε is a smooth function of ε and b/ε, and the derivative of (2.2) in Ψ is 1+O(ε). At ε = 0 we have H′ = g(|ξ|), Ψ = T−Cg(|⟨θ,e⟩|), F = 1. Moreover ⟨θ,e⟩ = Ss, where |s| has the law of t under dθ/|S^{d−2}|. So

G(0,S,T) = ½|S^{d−2}|·𝔼(T−Cg(St))², ∂_T²G(0,S,T) = |S^{d−2}|.

Hence for small ε there is exactly one critical point T(ε,S) in a fixed interval, it is smooth in (ε,S), and T(0,S) = C𝔼g(St). By the Brunn–Minkowski inequality A(u,·)^{1/(d−1)} is concave where A > 0, so a critical point is a global maximum: M_K(u) = κ_{d−1}−ε²G(ε,S,T(ε,S)). Put

**𝒩_ε(g)(S) = 2|S^{d−2}|^{−1}G(ε,S,T(ε,S)), 𝒩_0(g)(S) = (1−S²)Var g(St).**  (2.3)

So M_K = κ_{d−1}−½|S^{d−2}|ε² at S if and only if 𝒩_ε(g)(S) = 1. For g = g_0 as in Claim 3 we have 𝒩_0(g_0) = 1 on [S_0,S_1], hence |𝒩_ε(g_0)−1|_{C^s[S_0,S_1]} ≤ C_sε for every s.

## 3. The linearized equation and its right inverse

**3.1. The ends of a section.** Let τ = εT(ε,S). The line Cx+Sy = τ in the plane of e and u cuts the meridian curve at the normals ξ₊(S) > 0 (where CX−Sr = τ) and −ξ₋(S) < 0 (where CX+Sr = τ). At ε = 0 both ξ_± are S. Put N(ξ,S) = S²r(ξ)²−(τ−CX(ξ))²; it is positive exactly on (−ξ₋,ξ₊), and at ε = 0 it is S²−ξ².

*Shift.* At ε = 0, ξ = S, the function CX−Sr−εT has the ξ-derivative 1/C and the ε-derivative C(SH+C²g)−SC(H−Sg)−T = Cg(S)−T. In the same way for the other end: ξ-derivative −1/C, ε-derivative Cg(S)−T. So ∂_εξ₊ = C(T−Cg(S)) = −∂_εξ₋ at ε = 0, and

ξ₊(S)−ξ₋(S) = 2ε(1−S²)(𝔼g(St)−g(S))+O(ε²).  (3.1)

**3.2. The derivative.** Let f ∈ C^∞[0,1], f = 0 near 0, and let a dot be the derivative at λ = 0 for g+λf. The boundary of K moves with the normal velocity ḣ(v), and the relative boundary of the section with the velocity ḣ(v)/|v|u^⊥| in its hyperplane. By the envelope theorem Ṁ is the derivative of A at the fixed maximal hyperplane. In the coordinates ξ and ω this is

Ṁ = |S^{d−3}|S^{3−d}∫_{−ξ₋}^{ξ₊} N^{α−1} p ρ₁ ḣ dξ (|S^0| = 2 for d = 3).  (3.2)

(The section is a body of revolution in its hyperplane with the coordinate (X−Cτ)/S along its axis of symmetry and the radius r√(1−q²), q = (τ−CX)/(Sr); there dσ/|v|u^⊥| = |S^{d−3}|(r√(1−q²))^{d−3}·dy/(√(1−ξ²)√(1−q²)), dy = ρ₁dξ/S, and r²(1−q²) = N/S².)

*The two halves are coupled by constant brightness.* ḃ is odd and p^{d−2}ṗ = ḃ/(d−1). Put ω = (p(ξ)/p(−ξ))^{d−2} = 1+O(ε) and β = ḣ/ε on (0,1). From (ḣ/ξ)′ = −ṗ/ξ² we get for ξ > 0

ḣ(−ξ) = ε(−ω(ξ)β(ξ)+ξ∫_0^ξ ω′(η)β(η)η^{−1}dη).  (3.3)

*Conversely,* every β ∈ C^∞(0,1] that vanishes near 0 comes from f(ξ) = −∫_0^ξ η^{−1}[p^{d−2}(β−ηβ′)]′dη; if β = 0 on [0,z_0], then f = 0 there.

So 𝒩_ε′(g)f = φ at S if and only if, with q_±(ξ) = (pρ₁)(±ξ), N_±(ξ) = N(±ξ,S) and c(S) = −½|S^{d−2}||S^{d−3}|^{−1}S^{d−3},

∫_0^{ξ₊}N₊^{α−1}q₊β dξ − ∫_0^{ξ₋}N₋^{α−1}q₋(ωβ−ξ∫_0^ξω′βη^{−1}dη)dξ = ε c φ.  (3.4)

The values of φ on [S_0,S_1] depend only on β on [0,max ξ_±].

**3.3. Assumption on the sign.** g_0(S)−𝔼g_0(St) has no zero on [S_0,S_1]. The hypothesis of Claim 3 also holds for −g_0. So we may assume 𝔼g_0(St)−g_0(S) > 0 on [S_0,S_1], and then also on a larger interval [S_0″,S_1″] ⊂ (0,1). Choose S_0″ < S_0′ < S_0 and S_1 < S_1′ < S_1″, and let g be so close to g_0 that the difference stays bounded below by a positive constant. By (3.1) ξ₋ ≤ ξ₊−a_0ε for S ∈ [S_0″,S_1″] and small ε, with some a_0 > 0.
