Curated by Paata Ivanisvili

# Blind reconstruction A2 (level 1) — `blind_statements_A2.md` (md5 7f08dbf75aeb9a038a15ce20b80f3e7b)

22 December 2026, from 11:17 PT; first complete version 12:05 PT, final version 12:31 PT.

Read: the statement file and the common rules, nothing else of the target folder. Level 1; the hints were not opened.

## 0. Verdicts

| Claim | Verdict | Where |
|---|---|---|
| **3** (all d ≥ 3; "Theorem" on the exact solution) | **VALID**, complete own proof | Sections 1–4 |
| **4** (3 ≤ d ≤ 6) | **VALID**, complete own proof; d = 3 by a maximum principle, d = 4, 5, 6 by an identity | Section 5 |
| **1** (3 ≤ d ≤ 6) | **VALID** (from 3 and 4) | Section 6 |
| **2** (d = 3) | **VALID** (from 1) | Section 6 |
| **5** (2 ≤ k ≤ 5) | **VALID** (from 3 and 4 with d = k+1) | Section 6 |
| Question (c): Claim 4 for all d? | NOT DECIDED; numerically yes for even d ≤ 24, up to S = 0.99 | Sections 7, 8 |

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

Here and below S stays in a compact subinterval of (0,1), and g in a bounded set. Hence for small ε there is exactly one critical point T(ε,S) in a fixed interval, it is smooth in (ε,S), and T(0,S) = C𝔼g(St). By the Brunn–Minkowski inequality A(u,·)^{1/(d−1)} is concave where A > 0, so a critical point is a global maximum: M_K(u) = κ_{d−1}−ε²G(ε,S,T(ε,S)). Put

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

**3.4. Tame functions.** From now on g = g_0+χu, where χ ∈ C^∞(ℝ), χ = 0 on (−∞,S_0″/4], χ = 1 on [S_0″/2,∞), and u ∈ H^∞(ℝ) has a small norm |u|_{r_0}. A family of functions a_u, smooth on a fixed compact box of variables that contain ε ∈ [0,ε_0], is called *tame* if |a_u|_s ≤ C_s(1+|u|_{s+r}) for all s ≥ 0, with r and C_s independent of u. If r_0 is large, sums, products, compositions with fixed smooth functions and with each other, integrals over parameters, derivatives, and solutions of implicit equations a(x,y(x)) = 0 with ∂_ya ≥ c > 0 are tame again; this follows from the chain rule and the interpolation inequalities |a|_i ≤ C|a|_0^{1−i/s}|a|_s^{i/s} (Hamilton, Bull. AMS 7 (1982), Part II). If a_u is tame and vanishes at ε = 0, then a_u/ε = ∫_0^1(∂_εa_u)(λε,·)dλ is tame, too. *All functions of Sections 1–3 are obtained from g and ε by finitely many such operations.* So they are tame: H, F, Ψ, T(ε,S), 𝒩_ε(g)(S), ξ_±(ε,S), the inverse function S(z) of z = ξ₊(S), σ(z) = ξ₋(S(z)), and

e(z) = (z−σ(z))/ε, a_0 ≤ e ≤ A_0.

**3.5. Reduction to a second kind equation.** Let φ ∈ C^∞[S_0,S_1]. Extend it by a bounded linear operator (Seeley) to φ̃ ∈ C_c^∞((S_0′,S_1′)), |φ̃|_s ≤ C_s|φ|_s. We solve (3.4) with φ̃ for all S ∈ [S_0″,S_1″], with β = 0 on [0,z_0], z_0 = (S_0″+S_0′)/2. For small ε the variable z = ξ₊(S) covers [z_0,z_1], z_1 = (S_1′+S_1″)/2; for z ≤ z_0 both sides of (3.4) vanish.

N₊ = (ξ₊−ξ)n₊ and N₋ = (ξ₋−ξ)n₋ with tame functions n_± that are positive for ξ ≤ z_1 (at ε = 0: S+ξ). So (3.4) has the form

∫_0^z(z−ξ)^{α−1}k₊(z,ξ)β(ξ)dξ−∫_0^{σ(z)}(σ(z)−ξ)^{α−1}k₋(z,ξ)[ωβ−Jβ](ξ)dξ = εc̃(z)φ̃(S(z)), Jβ(ξ) = ξ∫_0^ξω′βη^{−1}dη,  (3.5)

k_± = n_±^{α−1}q_± tame, k₊ > 0, and k₊ = k₋ at ε = 0.

**Lemma 2.** *Let 𝔅 = ∂_z^nI^{n−α}, n = ⌈α⌉, where I^0 = id and I^{1/2}F(z) = π^{−1/2}∫_{−∞}^z(z−y)^{−1/2}F(y)dy. For f vanishing on (−∞,z_0] and F(z) = ∫^{σ(z)}(σ(z)−ξ)^{α−1}k(z,ξ)f(ξ)dξ,*

𝔅F(z) = Γ(α)σ′(z)^αk(z,σ(z))f(σ(z))+∫^{σ(z)}k*(z,ξ)f(ξ)dξ,

*where k* is smooth, linear in k, and tame if k and σ are tame. If F vanishes for z ≤ z_0 and 𝔅F = 0, then F = 0.*

*Proof.* If α is an integer, differentiate α times. If α = n−½, then σ(y)−ξ = (y−σ^{−1}(ξ))e₁(y,ξ) with a smooth e₁ > 0, and with y = σ^{−1}(ξ)+λ(z−σ^{−1}(ξ))

I^{1/2}F(z) = ∫^{σ(z)}(z−σ^{−1}(ξ))^{n−1}k̂(z,ξ)f(ξ)dξ, k̂ = π^{−1/2}∫_0^1(1−λ)^{−1/2}λ^{α−1}(e₁^{α−1}k)(y,ξ)dλ.

This kernel is smooth. Differentiate n times; the boundary term is (n−1)!k̂(z,σ(z))σ′(z)f(σ(z)), and e₁ = σ′ on the diagonal, B(½,α) = √π Γ(α)/Γ(n). For the last statement: I^{n−α}F is a polynomial that vanishes for z ≤ z_0, so it is 0, and I^{1/2}I^{1/2}F = ∫F. ∎

Apply 𝔅 to (3.5) and divide by a₊(z) = Γ(α)k₊(z,z) > 0. The terms with J have kernels with the factor ε, because ω′ = O(ε); the coefficient of β(σ(z)) divided by a₊ is 1+O(ε); and k₊*−k₋* = O(ε), where k₋* belongs to k₋ω. We split ∫_0^zk₊*β at σ(z) and get

**β(z) = (1+εm(z))β(z−εe(z))+ε∫_0^{z−εe(z)}K₁(z,ξ)β(ξ)dξ−∫_{z−εe(z)}^zK₂(z,ξ)β(ξ)dξ+εΘ(z), z ≤ z_1,**  (3.6)

with tame m, e, K₁, K₂ and Θ = 𝔅[c̃·φ̃∘S]/a₊, Θ = 0 for z ≤ z_0. Conversely, by the last statement of Lemma 2 a solution of (3.6) solves (3.5).

**Lemma 3.** *Let |m|, |e|, |K₁|, |K₂| ≤ Λ and e ≥ a_0 > 0. There is ε_* = ε_*(Λ,a_0,z_1−z_0) such that for 0 < ε ≤ ε_* equation (3.6) has exactly one continuous solution on (−∞,z_1] that vanishes for z ≤ z_0. It is C^∞, and for all s*

|β|_s ≤ C_s(|Θ|_s+(1+𝒜_{s+1})|Θ|_0), 𝒜_s = |m|_s+|e|_s+|K₁|_s+|K₂|_s,

*where C_s depends on s, Λ, a_0, z_1−z_0 and on a bound of 𝒜_2, but not on ε.*

*Proof.* Let ‖β‖_γ = sup e^{−γz}|β(z)|, and let ℛβ be the right side of (3.6) without Θ. Since |β(z−εe)| ≤ e^{γz}e^{−γa_0ε}‖β‖_γ, ∫^z e^{γξ}dξ ≤ e^{γz}/γ, and the last integral has a length of at most Λε,

‖ℛβ‖_γ ≤ [(1+Λε)e^{−γa_0ε}+εΛ/γ+Λ²ε]‖β‖_γ.

Let λ = γa_0−Λ. The first term is at most e^{−λε} ≤ 1−min(½λε,½). Take γ ≥ 1 so large that λ ≥ 4(Λ+Λ²), and ε_* ≤ 1/(4(Λ+Λ²)). Then ‖ℛ‖_γ ≤ 1−c_1ε with c_1 = Λ+Λ² (we may assume Λ ≥ 1). So the solution exists, is unique, and ‖β‖_γ ≤ c_1^{−1}‖Θ‖_γ: the factor ε cancels.

*Derivatives.* Write the integrals with the variable y = z−ξ and differentiate s times. The terms with β^{(s)} are

(1+εm)(1−εe′)^sβ^{(s)}(z−εe)+ε∫K₁β^{(s)}dξ−∫_{z−εe}^zK₂β^{(s)}dξ.

All other terms contain β^{(j)} with j ≤ s−1 and have a factor ε: it comes from εm, from a derivative of order ≥ 2 of εe, from a boundary term with εe′, from ε∫, or from the length of the last interval. They are products of derivatives of the coefficients and of β^{(j)}. By the interpolation inequalities and Young's inequality they are at most ε(ϑ|β|_s+C_{s,ϑ}(1+𝒜_{s+1})|β|_0) for every ϑ > 0. As before, now with (1+Λε)(1+C_sε)e^{−γa_0ε} ≤ e^{−(γa_0−Λ−C_s)ε}, we choose γ = γ_s so large that the terms with β^{(s)} have a norm of at most (1−c_1ε)‖β^{(s)}‖_γ; **ε_* need not be changed**. Then we choose ϑ small in terms of γ_s and get the estimate, first for β ∈ C^s.

*Existence in C^s.* On the space of all β ∈ C^s(−∞,z_1] that vanish for z ≤ z_0, take the norm ‖β^{(s)}‖_{γ_s}+L‖β‖_γ. By the estimates ℛ is a contraction for this norm if L = L(ε,s) is large. So the solution belongs to C^s for every s. ∎

**3.6. The right inverse.** Let β be the solution of (3.6), χ₃ ∈ C^∞ a cut-off function with χ₃ = 1 on (−∞,S_1′] and χ₃ = 0 on [z_1,∞); for small ε we have ξ_±(S) < S_1′ if S ≤ S_1. Let f be the function that belongs to χ₃β by Section 3.2. It vanishes on [0,z_0] and is constant for ξ ≥ z_1. We extend it by this constant, multiply by a fixed cut-off function that is 1 on [0,2] and has compact support, and call the result ψ_ε(u)φ ∈ C_c^∞(ℝ). Since χ = 1 on its support,

(d/dλ)𝒩_ε(g_0+χ(u+λψ_ε(u)φ))|_{λ=0} = φ on [S_0,S_1], |ψ_ε(u)φ|_s ≤ C_s(|φ|_{s+r}+|u|_{s+r}|φ|_r),  (3.7)

for all s, with r and C_s independent of ε ∈ (0,ε_*] and of u with |u|_{r_0} ≤ δ_0. (For Θ and for f use the product estimates |ab|_s ≤ C_s(|a|_s|b|_0+|a|_0|b|_s).)

## 4. Proof of Claim 3

**Theorem (X. Saint Raymond, *A simple Nash–Moser implicit function theorem*, L'Enseignement Math. 35 (1989), 217–226).** *Let Φ: H^∞(ℝⁿ) → H^∞(Ω), Ω ⊂ ℝⁿ open, with the norms |·|_s of H^s(ℝⁿ) and ‖·‖_s of H^s(Ω). Suppose that there are u_0 ∈ H^∞(ℝⁿ), an integer D_0 > 0, δ > 0 and constants C_1, C_2, (C_s)_{s≥D_0} such that for all u with |u−u_0|_{3D_0} < δ and all v, w: ‖Φ(u)‖_s ≤ C_s(1+|u|_{s+D_0}) (s ≥ D_0), ‖Φ′(u)v‖_{2D_0} ≤ C_1|v|_{3D_0}, ‖Φ″(u)(v,w)‖_{2D_0} ≤ C_2|v|_{3D_0}|w|_{3D_0}, and that there is ψ(u): H^∞(Ω) → H^∞(ℝⁿ) with Φ′(u)ψ(u)φ = φ and |ψ(u)φ|_s ≤ C_s(‖φ‖_{s+D_0}+|u|_{s+D_0}‖φ‖_{2D_0}) for s ≥ D_0. If ‖Φ(u_0)‖_{2D_0} is sufficiently small with respect to some upper bound of 1/δ, |u_0|_D and (C_s)_{s≤D}, D = 16D_0²+43D_0+24, then there is u ∈ H^∞(ℝⁿ) with Φ(u) = 0 in Ω.*

Let n = 1, Ω = (S_0,S_1), u_0 = 0 and let k be given. Take D_0 larger than 2r+r_0+k+10. Let θ ∈ C_c^∞(ℝ) with θ = 1 on [0,1] and θ = 0 on [2,∞), and ũ = θ(|u|²_{3D_0}/δ²)u; so |ũ|_{3D_0} ≤ 2δ for all u, and ũ = u if |u|_{3D_0} < δ. We take δ so small that |ũ|_{r_0} ≤ δ_0 always, and

Φ_ε(u) = 𝒩_ε(g_0+χũ)−1 on Ω.

This map is defined on all of H^∞(ℝ). *The hypotheses hold for |u|_{3D_0} < δ with constants that do not depend on ε ∈ (0,ε_*].* The first one says that 𝒩_ε is tame; the passage between C^s and H^s costs one derivative. For the second and third one apply the tame estimates to g_0+χ(u+λ₁v+λ₂w) with λ₁, λ₂ ∈ [−1,1] as additional variables, for |v|, |w| ≤ 1 in the norm of H^{3D_0}, and use that Φ′(u)v and Φ″(u)(v,w) are linear and bilinear. The right inverse is (3.7). Finally ‖Φ_ε(0)‖_{2D_0} = ‖𝒩_ε(g_0)−1‖_{2D_0} ≤ Cε by Section 2. So there is ε_1 > 0 such that for every ε ∈ (0,ε_1] there is u with 𝒩_ε(g_0+χũ) = 1 on [S_0,S_1].

Let g = g_0+χũ and K = K(ε,g) as in Lemma 1. Then P_K ≡ κ_{d−1}, M_K(u) = κ_{d−1}−½|S^{d−2}|ε² if S_0 ≤ √(1−⟨u,e⟩²) ≤ S_1 by (2.3), ∂K is C^∞ with positive curvature, and |h−1|_k ≤ C_kε, because |g|_{k+2} is bounded by a constant that does not depend on ε. Since k is arbitrary, h_K ∈ 𝒲 for small ε. **This proves Claim 3 for all d ≥ 3.** ∎

## 5. Proof of Claim 4 (3 ≤ d ≤ 6)

We write functions of S ∈ (0,1) as functions of s = ln S; a dot is d/ds. Let Af(S) = 𝔼f(St) = ∫_0^∞f(s−r)ϱ(r)dr, ϱ(r) = c_de^{−r}(1−e^{−2r})^{α−1}, a probability density. AS^q = λ(q)S^q with λ(q) = 𝔼t^q = Γ(α+½)Γ((q+1)/2)/(Γ(½)Γ(q/2+α+½)). α = ½, 1, 3/2, 2 for d = 3, 4, 5, 6.

**5.1. The inverse of A.** With π(r) = e^{−2r}(1−e^{−2r})^{−3/2}, Π(r) = (3/2)π(r)e^{−2r}/(1−e^{−2r}) ≥ 0 and c = ½+∫_0^∞rπ dr, for smooth m that is constant near s = −∞ or grows at most like a power of |s|:

- α = ½: A^{−1}m = m+∫_0^∞(m(s)−m(s−r))π(r)dr;
- α = 1: A^{−1}m = m+ṁ;
- α = 3/2: A^{−1}m = m+cṁ+∫_0^∞(m(s−r)−m(s)+rṁ(s))Π(r)dr;
- α = 2: A^{−1}m = m+(4/3)ṁ+(1/3)m̈.

*Proof.* Both sides are convolutions with distributions on [0,∞), so it is enough to compare them on m = e^{qs}, q ≥ 0. For α = 1, 2 we have 1/λ(q) = q+1 and (q+1)(q+3)/3. For α = ½ put w = e^{−2r}: 1+½∫_0^1(1−w^{q/2})(1−w)^{−3/2}dw = −½B(q/2+1,−½) = √πΓ(q/2+1)/Γ((q+1)/2) = 1/λ(q). For α = 3/2 we have 1/λ_{3/2}(q) = (1+q/2)/λ_{1/2}(q), so A^{−1}_{3/2} = (1+½d/ds)A^{−1}_{1/2}. With Δ(r) = m(s)−m(s−r) and ṁ(s−r) = Δ′(r) an integration by parts gives A^{−1}_{3/2}m = m+½ṁ+∫Δπ dr+½∫(rṁ−Δ)(−π′)dr = m+cṁ+∫(rṁ−Δ)(−½π′−π)dr, and −½π′−π = Π. ∎

**5.2. An identity.** Let g be given, m = Ag, V = Var g(St) = A(g²)−m², φ = g−m. Then g² = A^{−1}(V+m²) and g = A^{−1}m, so

**φ² = A^{−1}V+Γ(m), Γ(m) = A^{−1}(m²)−2mA^{−1}m+m²**  (5.1)

and by 5.1, with Δ(r) = m(s)−m(s−r),

Γ(m) = −∫Δ²π dr (α = ½), 0 (α = 1), ∫Δ²Π dr (α = 3/2), (2/3)ṁ² (α = 2).

So **Γ ≥ 0 for d = 4, 5, 6.** Conversely, if φ > 0 and (5.1) holds for m with φ = A^{−1}m−m, then g = m+φ has Var g(St) = V. The target is V_*(S) = (1−S²)^{−1} = ΣS^{2j}, and

W := A^{−1}V_* = Σ_{j≥0}S^{2j}/λ(2j) ≥ 1, Ẇ = Σ2jS^{2j}/λ(2j) > 0 on (0,1).

**5.3. A solution near 0.** Let a = (Var ln t)^{−1/2} and g_*(S) = a ln S+Σ_{j≥1}c_jS^{2j}. Then Var g_*(St) = V_* is the recursion

2a·Cov(ln t,t^{2j})c_j = 1−Σ_{i+k=j; i,k≥1}c_ic_kCov(t^{2i},t^{2k}).

Cov(ln t,t^{2j})/λ(2j) = (ln λ)′(2j)−(ln λ)′(0) increases in j and is positive, since ln λ is strictly convex; Cov(t^{2i},t^{2k}) ≤ λ(2j); and 1/λ(2j) ≤ C(1+j)^α. So |c_j| ≤ C(j^α+Σ|c_i||c_k|), and the majorant series y = C(Σj^αx^j+y²) converges for small x. Hence g_* is a solution on some interval (0,S_*), S_* < S_0, and there ġ_* > 0 if S_* is small.

**5.4. A start that is constant near 0.** For small η > 0 let g_η = g_* on [η,S_*) and ġ_η(S) = ζ(S/η)ġ_*(S), where ζ is a smooth nondecreasing function, ζ = 0 on [0,½], ζ > 0 on (½,1], ζ = 1 on [1,∞). So g_η is smooth and nondecreasing, constant on (0,η/2], and 0 ≤ ġ_η ≤ C. Put S_a = S_*/4, S_b = S_*/2. Changing g_* on (0,η) changes A(g) and A(g²) at S ≥ S_a/2 only by ∫_0^η(…)(1−x²/S²)^{α−1}dx/S = O(η ln²η), together with all derivatives in S. Let V_η = Var g_η(St), let κ be a smooth cut-off function with κ = 1 for S ≤ S_b and κ = 0 for S ≥ ¾S_*, and

V^η = V_*+κ(V_η−V_*), W^η = A^{−1}V^η.

Then V^η = V_* for S ≥ ¾S_*, V^η = V_η for S ≤ S_b. Let S_1 < S_2 < 1. As η → 0, W^η → W in C^1[S_a,S_2]: on [S_a/2,S_2] the function κ(V_η−V_*) is small in C^4; for x < S_a/2 it is bounded, since V_η(x) ≤ 𝔼(g_η(x)−g_η(xt))² ≤ C𝔼(ln t)², it tends to 0 pointwise, and its weight in A^{−1} at S ≥ S_a (and in the derivative) is at most Cx dx. So for small η

W^η ≥ ½ and Ẇ^η > 0 on [S_a,S_2].

A^{−1} uses only the past; so for S ≤ S_b the function g_η satisfies (5.1) with W^η, and φ_η = g_η−Ag_η > 0 for S ≥ S_a, because g_η is nondecreasing and not constant there.

**5.5. Continuation.** We look for φ on (−∞,s₂], s₂ = ln S_2, with φ = φ_η for s ≤ s_b = ln S_b and

φ = (W^η+Γ(m))^{1/2}, m = m_0+∫_0^∞κ_0(r)φ(s−r)dr, κ_0 = Σ_{n≥1}ϱ^{*n}.  (5.2)

(m = A(m+φ) means m = ΣAⁿφ up to the constant m_0 = m(−∞).) κ_0 is continuous on (0,∞), bounded on [1,∞), with κ_0(r) = O(r^{α−1}), κ_0′(r) = O(r^{α−2}) at 0.

*Local solutions.* As long as W^η+Γ(m) stays above a positive constant, (5.2) is a Volterra equation with a contraction on short intervals [s_c,s_c+ℓ] in C^0: if δφ is supported there, then |Δδm(r)| ≤ C‖δφ‖min(r^{1/2},ℓ^{1/2}) for α = ½ and ≤ C‖δφ‖rℓ^{1/2} for α = 3/2; so |δΓ| ≤ C‖δφ‖ℓ^{1/2}(1+ln(1/ℓ)). For α = 1 the equation is explicit, for α = 2 it is the ordinary differential equation m̈ = −4ṁ+3(W^η+(2/3)ṁ²)^{1/2}. *Smoothness.* If φ ∈ C^{k,θ}, then m gains α derivatives and Γ(m) is in C^{k,θ+0.49}: for an increment h the differences of Δ are at most C·min(h,r)^{θ′} if the function is in C^{θ′}, and one splits the integral over r at r = h. As φ is bounded below, φ gains 0.49 derivatives in each step. So φ ∈ C^∞ on the whole interval of existence; at s_b nothing happens, since (5.1) holds on both sides.

*No breakdown for α = 1, 3/2, 2.* Γ ≥ 0, so φ² ≥ W^η ≥ ½. If Φ(s) = sup_{s′≤s}φ, then for α > 1 we have |ṁ| ≤ ∫|κ_0′(r)|Φ(s−r)dr and Γ(m) ≤ C sup_{s′≤s}|ṁ|², because ∫r²Π dr < ∞. So Φ(s) ≤ C+C∫|κ_0′(r)|Φ(s−r)dr, and by Gronwall's inequality φ is bounded on bounded intervals.

*No breakdown for α = ½ (d = 3): a maximum principle.* Now φ² ≤ W^η, and we need a lower bound. **Claim: ṁ > 0 on (ln(η/2),s_max), where s_max is the end of the interval of existence.** For s ≤ s_b this holds because g_η is nondecreasing. Let s_1 be the first zero of ṁ after that. We have φ = ∫Δπ dr and φ²+∫Δ²π dr = W^η. Differentiate:

2∫_0^∞(φ(s)+Δ(r))(ṁ(s)−ṁ(s−r))π(r)dr = Ẇ^η(s).

At s = s_1: m increases on (−∞,s_1], so Δ ≥ 0 and φ > 0; and ṁ(s_1)−ṁ(s_1−r) = −ṁ(s_1−r) ≤ 0. So the left side is ≤ 0, but Ẇ^η(s_1) > 0. This contradiction proves the claim. Hence for s_b ≤ s < s_max

φ(s) = ∫Δπ dr ≥ (m(s_b)−m(s_b−1))∫_{s−s_b+1}^{s−s_b+2}π(r)dr ≥ c > 0,

and the solution can be continued to s₂.

So in all four cases there is g = m+φ ∈ C^∞((0,S_2]), constant near 0, with Var g(St) = V^η on (0,S_2] and g(S)−𝔼g(St) = φ(S) > 0 on [S_a,S_2]. Since ¾S_* < S_0 and S_1 < S_2, any smooth extension of g|_{[0,S_1]} to [0,1] is a function g_0 as in Claim 3. **This proves Claim 4.** ∎

## 6. Claims 1, 2 and 5

**Claim 1.** Let S_0 = √(1−a_1²), S_1 = √(1−a_0²), and let g_0 be the function of Claim 4. Claim 3 gives ε_1 > 0, depending on 𝒲. Let δ = ½|S^{d−2}|ε_1². For c_1 ∈ (κ_{d−1}−δ,κ_{d−1}) take ε with ½|S^{d−2}|ε² = κ_{d−1}−c_1. K is not a ball, since M_K < P_K for some directions. ∎

**Claim 2.** Let d = 3, choose a_0 and 1−a_1 so small that 4π(a_0+1−a_1) < δ, and take K from Claim 1, c_2 = κ_2 = π. The set {a_0 ≤ |⟨u,e⟩| ≤ a_1} is compact, and its complement has the measure 4π(a_0+1−a_1). ∎

**Claim 5.** Let d = k+1 ∈ {3,…,6}, and let h be the profile of the support function of the body from Claim 1 for a_0, a_1. The function h(⟨v,e⟩) on S^{n−1} is the support function of a body of revolution K ⊂ ℝⁿ with C^∞ boundary of positive curvature (Lemma 1: the eigenvalues are ρ₁ and p). Let H be a k-dimensional subspace and E ⊃ H a (k+1)-dimensional subspace with e ∈ E. K|E has the support function h(⟨v,e⟩), v ∈ E, so it is a copy of the body in ℝ^d. K is symmetric with respect to E; hence K|E = K∩E.

*Projections.* K|H = (K|E)|H, and its volume is κ_k =: c_2. *Sections.* For x = x_E+y, y ⊥ E, the projection to E maps K∩(H+x) isometrically into (K|E)∩(H+x_E) = K∩(H+x_E). So the maximum over x is attained for x ∈ E and is equal to M_{K∩E}(u), where u ∈ E is a unit vector orthogonal to H. Since sin∠(e,H) = |⟨e,u⟩|, it is c_1 if a_0 ≤ sin∠(e,H) ≤ a_1. ∎

## 7. Answers to the questions

(a) All five claims are true. (b) See Section 9. (c) **Not decided by a proof.** The restriction d ≤ 6 comes from the positivity of Γ: for α > 2 the operator A^{−1}−1 has an order above 2, and Γ is no longer a positive form. Numerically the solution g ~ a ln S of 5.3 for even d ≤ 24 exists up to S = 0.99 without a breakdown, g and m increase, and φ² ≥ W along it (Section 8). So I expect that the answer is yes for all d. By Section 4 this would give Claims 1 and 5 without the restriction on d and k.

## 8. Numerical tests (`code_blind_A2/`; evidence only, no part of a proof)

- `geometry.py`: for d = 3, 4, 5, 6 and ε = 0.04, 0.02 the quotient of κ_{d−1}−M_K and its leading term in (2.3) is 1.000–1.002, and the quotient of ξ₊−ξ₋ and its leading term in (3.1) is 0.99–1.02. `variation_refined.py`: formula (3.2) against difference quotients, 4–5 digits.
- `linear_theory.py` (d = 4): for the function f of Section 3.2 we get ḣ/ε = β on (0,1) up to 3·10^{−12}, and ḣ(−ξ)/ε = −β up to the expected relative error O(ε); the derivative of 𝒩_ε agrees with (3.4), where (3.3) is used, up to one unit of the last printed digit (10^{−6}; the values are of the size 10^{−3}).
- `exact_solution.py` (d = 4, ε = 0.005, 0.01, 0.02, S ∈ [0.4,0.6]): Newton's method with the right inverse of Section 3 and with smoothing. One step makes |𝒩_ε(g)−1| about ten times smaller (from 5·10^{−5}, 2·10^{−4}, 8·10^{−4} to 6·10^{−6}, 1·10^{−5}, 6·10^{−5}); then the error stays at the level of the noise and of the fixed smoothing. g changes by at most 0.004. Without smoothing the corrections are useless, because f contains two derivatives of the solution of (3.6); with the other sign in Section 3.3 the forward solution breaks down.
- `claim4_check.py`: the kernels π, Π and the identity (5.1) for α = ½, 3/2 (errors below 10^{−22}); for d = 3 the forward solution up to S = 0.99: m increases, φ ≥ 0.80. `claim4_even.py`: every even d from 6 to 24 up to S = 0.99, φ²/W ≥ 1 (for d ≥ 20 the solver gave overflow warnings in its difference approximation of the Jacobian). `series.py`: the coefficients c_j of 5.3; for every tested d ≥ 5 (5 to 10, 12, 15, 20, 30, 60, 200) some of them are negative, so positivity of the coefficients is not a way to Claim 4.

## 9. Literature (question (b))

Searched on 22 December 2026, 12:10–12:12 and 12:29–12:30 PT, after the proofs were written down (four web searches). **I know no source that contains Claim 1 or Claim 2 for d = 3, and I found none. One point could not be cleared up; see the fourth item.**

- F. Nazarov, D. Ryabogin, A. Zvavitch, *Non-uniqueness of convex bodies with prescribed volumes of sections and projections*, arXiv:1112.3976: Bonnesen asked in 1929 whether P_K and M_K determine K ⊂ ℝ³; "in any dimension d ≥ 3, it is not even known whether the conditions M_K ≡ c_1, P_K ≡ c_2 are incompatible for c_1 < c_2". Theorem 2 there: for even d ≥ 4 there are two essentially different bodies of revolution with equal M_K, equal P_K and equal central sections; it does not say that these functions are constant.
- M. A. Alfonseca, F. Nazarov, D. Ryabogin, V. Yaskin, *Analysis and geometry near the unit ball: proofs, counterexamples, and open questions* (2023; read in the authors' copy). Problem 1: is there a body K ⊂ ℝ³, not a ball, with constant M_K and constant P_K? Problem 2: are there two bodies in ℝ³ with equal M_K and equal P_K that do not differ by a rigid motion? Both are credited to Bonnesen, and "We do not know the answer to any of these questions even in a small neighborhood of the unit ball." Claims 1 and 2 are an approximate version of a positive answer to Problem 1 near the ball. They do not answer it, because the directions near the axis and near the equator are excluded.
- If M_K and P_K are equal to the same constant, then K is a ball; the survey of D. Ryabogin, V. Yaskin and A. Zvavitch, *Harmonic analysis and uniqueness questions in convex geometry* (after Question 10), mentions a proof of Nazarov. This explains the condition c_1 < c_2.
- **Not cleared up.** The report of the BIRS workshop 26w5574, *Applications of Harmonic Analysis to Convex Geometry* (26 April – 1 May 2026), says in its overview that the interaction of harmonic analysis and convex geometry "has led to the resolution of numerous long-standing problems, including the Busemann–Petty problem, the Klee and Bonnesen problems", and gives no statement and no reference. This may mean only the even dimensions (Theorem 2 quoted above). It may also mean a newer result for d = 3, which I did not find. A body K ⊂ ℝ³, not a ball, with constant M_K and constant P_K would contain Claim 2. **So the present status of Problem 1 has to be clarified before Claim 2 is called new.**
- F. Nazarov, D. Ryabogin, A. Zvavitch, *An asymmetric convex body with maximal sections of constant volume*, arXiv:1201.0393 (J. Amer. Math. Soc. 27 (2014)): for every d ≥ 3 there is a body of revolution, not a ball, with constant M_K. The theorem says nothing about P_K.
- Lemma 1 is known in substance: bodies of constant brightness come from odd perturbations of the surface area measure, and for bodies of revolution the equation is linear in p^{d−1} and can be solved explicitly. This is done, for one cubic b, in A. Zvavitch, arXiv:2608.29505, Lemma 4.1.

*Disclosures.* (1) The source of the imported theorem was looked up at 11:48–11:50 PT, before the proofs were written; the queries named only that theorem. The site of the journal refused a download. I read the statement in the text of the article that the search tool returned, where the first of the three estimates is garbled; I took it from a later article that repeats the hypotheses (Bull. Korean Math. Soc. 40 (2003), no. 2, 289 ff.). I did not read the proof. (2) No search showed text from a copy of this repository. (3) Of the sources in this section I read only the passages quoted here and, in arXiv:2608.29505, Lemma 4.1 with its proof. (4) At 12:31 PT, after the last change of the mathematical text, a `git status` of this folder showed me the names of other files in it. I opened none of them.
