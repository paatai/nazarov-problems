Curated by Paata Ivanisvili

# N129, O1: blind reconstruction (level 1)

Started 29 December 2026, 23:09 PT. Finished 29 December 2026, 23:45 PT.
Only the file `blind_inputs/n129_O1_statement.md` was opened on this subject.

| Claim | Result |
|---|---|
| 1 | PROVED (own proof: Green functions and polarization, Section 5) |
| 2 | PROVED (the quoted theorem for L = d is also proved, Section 6) |
| 3 | PROVED |
| 4 | PROVED |

## 1. Notation and reductions

Rescaling t -> ht we assume h = 1, d = 2π. Then |p| has the period 2π, and πβ/(2d) = β/4. T_N increases on [1,∞), T_N(x) = cosh(N arccosh x) for x ≥ 1. "Arc" means arc of 𝕋 = ℝ/2πℤ. If sup_E |p| = 0 and |E| > 0, then p = 0, because a function p ≠ 0 of 𝒫 has finitely many zeros in every bounded interval. So C_N(L,β) is the supremum of sup_I|p| over all p, I, E with sup_E|p| = 1.

**The extremal function.** For 0 < b ≤ 2π put q_b(y) = T_N( sin(y/2)/sin(b/4) ). T_N has the parity of N, so q_b(y) is a combination of e^{iky/2}, k ≡ N mod 2, |k| ≤ N, that is q_b(y) = e^{-iNy/2}P(e^{iy}) with deg P ≤ N. So q_b ∈ 𝒫. On J_b = [-b/2, b/2] we have |sin(y/2)| ≤ sin(b/4), so |q_b| ≤ 1 there, with equality at y = b/2. (1.1)

**Theorem TY** (quoted; the case L = d). If p ∈ 𝒫, F ⊂ 𝕋 is measurable, 0 < |F| ≤ 2π and |p| ≤ 1 on F, then |p| ≤ T_N(1/sin(|F|/4)) everywhere. (In the source |F| = 2π - s, 0 < s < 2π, and 1/cos(s/4) = 1/sin(|F|/4). For |F| = 2π it is trivial by continuity.)

## 2. Claim 2: proof

Let L ≤ 2π, β ≤ 2L - 2π. *Upper bound.* E ⊂ I is (mod 2π, up to one point) a subset of 𝕋 of measure β; use Theorem TY. This bound holds for all L ≤ 2π. *Lower bound.* Take I = [-β/2, L-β/2], E = J_β ⊂ I, p = q_β. Since L - β/2 ≥ π, the point π belongs to I, and |q_β(π)| = T_N(1/sin(β/4)). ∎

## 3. Claim 3: proof

Let L > 2π, K = ⌈L/2π⌉ ≥ 2, r = L - 2π(K-1), so 0 < r ≤ 2π. Let I = [0,L] (the general case is a translation). A point θ ∈ [0,2π) has n(θ) = K preimages in [0,L) if θ < r, and K-1 preimages if θ ≥ r. For E ⊂ I let F ⊂ 𝕋 be its projection; it is measurable, |p| has the same supremum on E and on F, and sup_I|p| = max|p|, because L ≥ 2π. With m = |F|
β = |E| ≤ ∫_F n ≤ Φ(m) := K min(m,r) + (K-1)(m-r)^+. (3.1)
Φ is continuous and strictly increasing, Φ(2π) = L ≥ β. Its inverse at β is β/K if β ≤ Kr, and r + (β-Kr)/(K-1) = (β-r)/(K-1) if β ≥ Kr. The inequality β/K ≥ (β-r)/(K-1) is equivalent to β ≤ Kr. So
Φ^{-1}(β) = max{ β/K, (β-r)/(K-1) } = 2πx, (3.2)
since β - r = 2π(K-1) - (L-β). In particular 0 < x ≤ 1. By (3.1) m ≥ 2πx, and Theorem TY gives sup_I|p| ≤ T_N(1/sin(m/4)) sup_E|p| ≤ T_N(1/sin(πx/2)) sup_E|p|.

*Sharpness.* Let F = [0, 2πx] and E = I ∩ (F + 2πℤ). If 2πx ≤ r, then |E| = K·2πx = β (here β ≤ Kr); if 2πx > r, then |E| = Kr + (K-1)(2πx-r) = β. The function p(y) = q_{2πx}(y - πx) has |p| ≤ 1 on E, with equality at some points, and |p(π+πx)| = T_N(1/sin(πx/2)); a translate of this point by a multiple of 2π lies in I. ∎

## 4. Claim 4: proof (uses Claims 1-3)

All arguments of T_N below are ≥ 1 and T_N increases there. We use that sin x/x decreases on (0, π/2], and so sin φ ≥ 2φ/π for 0 ≤ φ ≤ π/2.

(A) L ≤ 2π, β ≥ 2L-2π. With a = (2L-β)/4, b = β/4 we have 0 < b ≤ a ≤ π/2, so sin a/sin b ≤ a/b = 2L/β - 1.
(B) L ≤ 2π, β ≤ 2L-2π. Then sin(β/4) ≥ β/(2π), and 2L/β - 1 ≥ (2π+β)/β - 1 = 2π/β ≥ 1/sin(β/4).
(C) L > 2π. Since sin(πx/2) ≥ x, it is enough to show x(2L-β) ≥ β. Put A = 2π(K-1) ≥ 2π, L = A + r, y = L - β ≥ 0. If β ≤ 2L - 2πK, use x ≥ β/(2πK): x(2L-β) ≥ β(2L-β)/(2πK) ≥ β. If β > 2L - 2πK, then y < 2πK - L = 2π - r, and x ≥ (β-r)/A = (A-y)/A. As 2L-β = A+r+y and β = A+r-y,
(A-y)(A+r+y) - A(A+r-y) = y(A-r-y) ≥ 0, because r + y < 2π ≤ A.
So x(2L-β) ≥ β in both cases. The last sentence of the claim is the case L = |I|, β = |E|. ∎

## 5. Claim 1: proof

**5.1. Lower bound and parameters.** Let L ≤ 2π, β ≥ 2L-2π. Take I = [-β/2, L-β/2], E = J_β, p = q_β. By (1.1) sup_E|p| = 1, and L-β/2 ≤ π gives |p(L-β/2)| = T_N( sin((2L-β)/4)/sin(β/4) ). Put
u = 2π - L ≥ 0, s = L - β ≥ 0. Then β = 2π-u-s, the hypothesis is **s ≤ u**, and the claimed constant is T_N(f(u,s)) with
f(u,s) = cos((u-s)/4)/cos((u+s)/4) = (1+κ)/(1-κ), κ = tan(s/4)·tan(u/4) ∈ [0,1). (5.1)
So f increases in s. If s = 0, then |I∖E| = 0, both sides are 1 and nothing is to be proved; this contains L = 2π. **From now on 0 < s ≤ u, so L < 2π.** We must show sup_I|p| ≤ T_N(f(u,s)) if |p| ≤ 1 on E.

**5.2. Green functions.** We identify y ∈ 𝕋 with e^{iy}. An *admissible* set F is a finite union of closed arcs of positive length, F ≠ ∅, 𝕋; then O = 𝕋∖F is a finite union of open arcs, and F has no isolated points. Let g_F = ½(G(·,0)+G(·,∞)), G the Green function of ℂ̂∖F. It is continuous on ℂ∖{0}, zero on F, positive and harmonic on ℂ∖(F∪{0}), and g_F(ζ) - ½|log|ζ|| is bounded near 0 and near ∞ (every point of F is regular). By the maximum principle these properties determine g_F, and F ⊂ F' implies g_{F'} ≤ g_F. Being ≥ 0 and harmonic where it is positive, g_F is subharmonic on ℂ∖{0}.

**Lemma 1.** Let R(y) = Σ_{k=0}^N c_k e^{i(k-N/2)y} be real for real y and |R| ≤ 1 on F. Then |R(t)| ≤ cosh(N g_F(t)) for all real t.
*Proof.* Let Γ(w) = log|w+√(w²-1)| ≥ 0 (branch with modulus ≥ 1): it is continuous and subharmonic on ℂ, zero exactly on [-1,1], even, and Γ(w) ≤ log(2|w|+1). For complex z let h(e^{iz}) = Γ(R(z)); this is well defined since R(z+2π) = (-1)^N R(z). h is subharmonic on ℂ∖{0}, zero on F, and h(ζ) ≤ (N/2)|log|ζ|| + O(1) near 0 and ∞, because |R(z)| ≤ C e^{N|Im z|/2}. So h - N g_F is subharmonic outside F∪{0} and bounded above (0 and ∞ are removable), with boundary values 0 on F; hence h ≤ N g_F. If |R(t)| > 1, then h = arccosh|R(t)|. ∎

**Lemma 2.** For 0 < b < 2π and b/2 ≤ |y| ≤ π: cosh g_{J_b}(e^{iy}) = |sin(y/2)|/sin(b/4).
*Proof.* Let c(z) = sin(z/2)/sin(b/4). Γ(c(z)) is a function of ζ = e^{iz}, harmonic where c(z) ∉ [-1,1]. If c(z) ∈ [-1,1], then sin(z/2) is real with modulus < 1, so z is real and |z| ≤ b/2 mod 2π. Near 0 and ∞ it is ½|log|ζ|| + O(1). So it is g_{J_b}. ∎

**5.3. Polarization.** Let θ ∈ ℝ, let ℓ be the line through 0 and e^{iθ}, σ the reflection in ℓ (on 𝕋: σ(x) = 2θ-x), and
H⁺, H⁻ the open half-planes with H⁺∩𝕋 = (θ-π,θ), H⁻∩𝕋 = (θ,θ+π).
For an admissible F with O = 𝕋∖F define O^σ by
O^σ∩H⁺ = (O∪σO)∩H⁺, O^σ∩H⁻ = (O∩σO)∩H⁻, O^σ∩ℓ = O∩ℓ; F^σ = 𝕋∖O^σ. (5.2)
Call θ *generic* for F if θ, θ+π ∉ ∂O and ∂O∩σ(∂O) = ∅; all but finitely many θ (mod 2π) are generic.

**Lemma 3.** Let θ be generic for F. (a) F^σ is admissible, |F^σ| = |F|, and O^σ has as many component arcs as O.
(b) For t ∈ H⁺∩O^σ: g_{F^σ}(t) ≥ g_F(t), with equality only if O^σ = O.
(c) For t ∈ H⁻ with σt ∈ O^σ: g_{F^σ}(σt) ≥ g_F(t), with equality only if O^σ = σO.

*Proof.* (a) The pair of values of the indicator function of O^σ at x, σx is a permutation of the pair of values of that of O; this gives the measures. Let p ∈ ∂O. Near σp the function 1_O is constant, = c. If c = 0, then of the two functions max(1_O,1_O∘σ), min(1_O,1_O∘σ) only the first one jumps at the pair {p,σp}; if c = 1, only the second one. At θ and θ+π nothing jumps. So 1_{O^σ} has exactly one jump for each p ∈ ∂O and no others: ∂O^σ and ∂O have the same number of points, and O^σ, F^σ are finite unions of arcs of positive length. As 0 < |F^σ| < 2π, F^σ is admissible.

(b), (c) Write g = g_F, ĝ = g_{F^σ}. By (5.2)
F^σ∩H⁺ = F∩σF∩H⁺, F^σ∩H⁻ = (F∪σF)∩H⁻, F^σ∩ℓ = F∩ℓ. (5.3)
Consider v₁ = ĝ - g, v₂ = ĝ - g∘σ, v₃ = ĝ + ĝ∘σ - g - g∘σ. The logarithmic terms cancel, so these functions extend continuously to Ĉ and are harmonic near 0 and ∞. On ℓ: v₁ = v₂ = v₃/2. Let m = min_ℓ v₁ (ℓ with 0, ∞ is compact). **Claim: m ≥ 0.** Suppose m < 0.
(i) v₁ ≥ m and v₂ ≥ m on H⁺. Indeed on H⁺∖F^σ ĝ is harmonic and g, g∘σ are subharmonic, so v₁, v₂ are superharmonic there; on F^σ∩H⁺ ⊂ F∩σF all terms vanish; on ℓ v₁ = v₂ ≥ m. Use the minimum principle.
(ii) v₃ ≥ 2m on H⁺. In H⁺∖(F∪σF) v₃ is harmonic. On ℓ v₃ = 2v₁ ≥ 2m. At ζ ∈ H⁺∩F∩σF all terms vanish. If ζ ∈ H⁺∩(F∖σF), then g(ζ) = 0, and σζ ∈ σF∩H⁻ ⊂ F^σ, so ĝ(σζ) = 0 and v₃(ζ) = v₂(ζ) ≥ m. If ζ ∈ H⁺∩(σF∖F), then g(σζ) = 0, and σζ ∈ F∩H⁻ ⊂ F^σ, so v₃(ζ) = v₁(ζ) ≥ m. Use the minimum principle.
Since v₃∘σ = v₃, v₃ ≥ 2m on Ĉ. Let v₁(ζ₀) = m, ζ₀ ∈ ℓ. Then ζ₀ ∉ F∪σF, since v₁ = 0 on F∩ℓ = σF∩ℓ. So v₃ is harmonic near ζ₀ and has its minimum 2m over Ĉ there; hence v₃ = 2m on the component of Ĉ∖(F∪σF) that contains ζ₀, and by continuity at a point of F∪σF in the boundary of this component. But at points of F∪σF we have v₃ ≥ m > 2m (by (i), (ii) and symmetry; v₃ = 0 on ℓ∩F). This contradiction proves m ≥ 0.

Now the argument of (i) with 0 instead of m gives v₁, v₂ ≥ 0 on H⁺, that is ĝ(ζ) ≥ max(g(ζ), g(σζ)) for ζ ∈ H⁺: the inequalities in (b), (c).
*Equality.* Let t ∈ H⁺∩O^σ (in (c) replace t by σt). Then H⁺∩𝕋 ⊄ F^σ, so H⁺∖F^σ is connected. If v₁(t) = 0, then the superharmonic function v₁ ≥ 0 vanishes on H⁺∖F^σ. A point ζ ∈ H⁺∩(F∖σF) would give 0 = g(ζ) = ĝ(ζ) > 0. So F∩H⁺ ⊂ σF, and by (5.3) F^σ∩H⁺ = F∩H⁺ and F^σ∩H⁻ = F∩H⁻, that is O^σ = O. If v₂(t) = 0, then in the same way σF∩H⁺ ⊂ F, and (5.3) gives F^σ = σF, that is O^σ = σO. ∎

**5.4. The extremal problem.** Fix 0 < s ≤ u with u+s < 2π and an integer M ≥ 1; L = 2π-u, β = 2π-u-s. Let 𝒦 be the set of all triples (O,G,t) such that O = 𝕋∖F, F admissible, O has at most M components, |O| = u+s, G ⊂ O is an open arc of length u, and t ∈ 𝕋∖G. Put γ(O,t) = g_F(t), S = sup_𝒦 γ. Rotations and reflections of 𝕋 act on 𝒦 and preserve γ.
*Example:* O₀ = (-u,s), G₀ = (-u,0), t₀ = 0. Here F is the arc of length β with the centre π + (s-u)/2, and Lemma 2 gives cosh γ(O₀,0) = sin(π/2-(u-s)/4)/sin(π/2-(u+s)/4) = f(u,s). So S ≥ arccosh f(u,s) > 0.

**Lemma 4.** S is attained.
*Proof.* Let γ(O_n,t_n) → S, (O_n,G_n,t_n) ∈ 𝒦. For a subsequence F_n is a union of a fixed number m ≤ M of disjoint arcs [a_i^n, a_i^n+l_i^n], Σ_i l_i^n = β, and a_i^n → a_i, l_i^n → l_i ≥ 0, G_n → G (an open arc of length u), t_n → t. Let F be the union of the arcs A_i = [a_i,a_i+l_i] with l_i > 0. Their interiors are disjoint, so |F| = β; F is admissible, and O = 𝕋∖F has at most M components. If G met F, then G would contain an interior point of F, and G_n∩F_n ≠ ∅ for large n; so G ⊂ O. Also t ∉ G. So (O,G,t) ∈ 𝒦.
For small δ > 0 let F_δ be the union of the arcs [a_i+δ, a_i+l_i-δ], l_i > 0. For large n F_δ ⊂ F_n, so γ(O_n,t_n) ≤ g_{F_δ}(t_n) → g_{F_δ}(t). Hence S ≤ g_{F_δ}(t) for all small δ. For δ ↓ 0 the functions g_{F_δ} decrease to a function g₀ ≥ g_F, harmonic outside F∪{0} (Harnack). At an interior point of an arc A_i, 0 ≤ g₀ ≤ g_{F_δ} shows that g₀ is continuous with the value 0. So g₀ - g_F is bounded and harmonic outside F, with boundary value 0 at all but finitely many points of F; by the extended maximum principle g₀ = g_F outside F. If t ∉ F, then S ≤ g_F(t) = γ(O,t), and we are done. If t ∈ A_i, then by Lemma 2 cosh g_{F_δ}(t) ≤ sin(l_i/4)/sin((l_i-2δ)/4) → 1, so S ≤ 0, a contradiction. ∎

**Lemma 5.** S = arccosh f(u,s).
*Proof.* Let (O,G,t) be a triple with γ(O,t) = S. As S > 0, t ∈ O.
*Step 1: we may assume that t is an end point of G.* Suppose it is not. Let G = (-u,0) = (L,2π) mod 2π; then 0 < t < L, and by the reflection x → L-x we may assume t ≤ L/2. Let θ ∈ (t/2,t) be generic. Then 0 < θ < L/2 < π and 0 < t-θ < π, so t ∈ H⁻, σt = 2θ-t ∈ (0,θ) ⊂ H⁺∖G, and σt ∈ σO∩H⁺ ⊂ O^σ.
G ⊂ O^σ: for x ∈ G∖H⁻ this is clear from (5.2). If x ∈ G∩H⁻, write L < x < 2π, x < θ+π. Then σx = 2θ-x satisfies 2θ-x < 2θ-L < 0 and 2θ-x > θ-π > x-2π > L-2π = -u. So σx ∈ G ⊂ O, and x ∈ O∩σO.
By Lemma 3(a) (O^σ,G,σt) ∈ 𝒦. By Lemma 3(c) and the maximality of S equality holds, so O^σ = σO. Hence σG = (2θ,2θ+u) ⊂ O. The union of these arcs over all generic θ ∈ (t/2,t) is (t,2t+u), and 2t+u ≤ 2π. So G' = (t,t+u) ⊂ O, and (O,G',t) is a triple with the required property.
*Step 2: O = O₀.* Let now t = 0, G = (-u,0). Since 0 ∈ O, there is a largest b > 0 with (0,b) ⊂ O; (-u,b) ⊂ O gives b ≤ s. Suppose b < s. Then b ∈ F, and [b,b+ε] ⊂ F for some ε > 0. As |O∖(-u,b)| = s-b > 0, there is a point x ∈ O with b+ε < x < L. Choose a generic θ with
(x+b)/2 < θ < min{ (x+b+ε)/2, (L+b)/2 }. (5.4)
Then θ < x; θ < (2π-u+b)/2 < π because b < s ≤ u; so 0 ∈ H⁺; 0 < x-θ < (x-b)/2 < π, so x ∈ H⁻; and σx = 2θ-x ∈ (b,b+ε) ⊂ F.
G ⊂ O^σ: again let x' ∈ G∩H⁻, L < x' < θ+π. Then σx' = 2θ-x' < 2θ-L < b and σx' > θ-π > x'-2π > -u. So σx' ∈ (-u,b) ⊂ O and x' ∈ O∩σO.
So (O^σ,G,0) ∈ 𝒦, 0 ∈ O∩H⁺ ⊂ O^σ, and Lemma 3(b) with the maximality gives O^σ = O. But x ∈ O∩H⁻ = O^σ∩H⁻ ⊂ σO, so σx ∈ O, a contradiction. Hence b = s, (-u,s) ⊂ O, and since |O| = u+s and F has no isolated points, O = (-u,s) = O₀. ∎
(The condition s ≤ u is used in Step 2: it gives θ < π.)

**5.5. End of the proof of Claim 1.** Let 0 < s ≤ u, I = [0,L] ⊂ 𝕋 (L < 2π), E ⊂ I measurable, |E| = β, p ∈ 𝒫 with |p| ≤ 1 on E, and let t ∈ I be a point where |p| is maximal on I. We may assume |p(t)| > 1. Write |p(y)| = |P(e^{iy})| and p₁(y) = c e^{-iNy/2}P(e^{iy}) = Σ_{k=0}^N c_k e^{i(k-N/2)y} with |c| = 1 such that p₁(t) = |p(t)|. For real y put
R(y) = Re p₁(y) = ½ Σ_k (c_k + \bar c_{N-k}) e^{i(k-N/2)y}.
R is as in Lemma 1, |R| ≤ |p|, R(t) = |p(t)| > 1. The set {y ∈ I : |R(y)| ≤ 1} contains E. R is not constant (R(t) > 1, |R| ≤ 1 on E), so this set is a finite union of closed arcs and points. Let F be the union of its arcs of positive length: |F| ≥ β > 0, F ⊂ I, F is admissible, t ∉ F. Let O = 𝕋∖F, G = 𝕋∖I; G ⊂ O is an open arc of length u, t ∉ G, |O| = u + s' with s' = L - |F| ≤ s. If s' = 0, then F = I ∋ t, impossible. So 0 < s' ≤ s ≤ u, and Lemma 5 (with s' and with M = the number of components of O) and the monotonicity of f in s give g_F(t) ≤ arccosh f(u,s') ≤ arccosh f(u,s). By Lemma 1
|p(t)| = R(t) ≤ cosh(N g_F(t)) ≤ cosh(N arccosh f(u,s)) = T_N(f(u,s)). ∎

The proof of Lemma 5 also shows: for 0 < s ≤ u the only sets E for which equality is possible are, up to null sets, the intervals of length β at one end of I, and then the maximum is at the other end of I.

## 6. Own proof of Theorem TY (the case L = d), so that nothing has to be quoted

Let 0 < s < 2π and let 𝒦' be the set of pairs (O,t), O = 𝕋∖F, F admissible, O with at most M components, |O| = s, t ∈ 𝕋. The proof of Lemma 4 (without G) shows that S' = sup γ(O,t) is attained; S' > 0. Let (O,t) be a maximal pair; then t ∈ O, and we may take t = 0. Let (-a,b) be the component of O that contains 0; by a reflection b ≤ a. (If O is one arc of length s, this is O itself.) Suppose O ⊄ [-b,b]. Then there are x ∈ O with b < x < 2π-b and ε > 0 with [b,b+ε] ⊂ F; so x > b+ε. Take a generic θ with (x+b)/2 < θ < min{(x+b+ε)/2, π}; this is possible because x+b < 2π. As in Step 2, 0 ∈ H⁺∩O, x ∈ H⁻, σx ∈ (b,b+ε) ⊂ F. By Lemma 3(a) (O^σ,0) ∈ 𝒦', and Lemma 3(b) gives O^σ = O. Then x ∈ O∩H⁻ ⊂ σO, a contradiction. So O = (-b,b), s = 2b, F is an arc of length 2π-s with the centre π, and Lemma 2 gives cosh S' = 1/sin((2π-s)/4) = 1/cos(s/4). As in 5.5 (with I = 𝕋) we get: if |p| ≤ 1 on a measurable set of measure ≥ 2π-s, then |p| ≤ T_N(1/cos(s/4)). ∎

## 7. Borderline cases

- **β = 2L-d** (s = u): both formulas give 1/cos(u/2), since β/4 = π/2 - u/2. Lemma 5 contains s = u.
- **L < d/2:** then 2L-d < 0, Claim 2 is empty and Claim 1 holds for all β ∈ (0,L].
- **L = d:** Claim 1 contains only β = d (C = 1), Claim 2 is Theorem TY.
- **L ↓ d in Claim 3:** K = 2 and x → max{β/(2d), β/d} = β/d, so the constant is continuous at L = d.
- **L = Kd:** here ⌈L/d⌉ = K, r = d, and β ≤ L = Kr, so x = β/L and C_N = T_N(1/sin(πβ/(2L))). From the right (K+1 instead of K, r → 0) the second term gives the same limit.
- **β → L:** f(u,s) → 1 and x → 1, so C_N(L,β) → 1 = C_N(L,L).
- **N = 1:** T_1(x) = x; nothing in the proofs needs N ≥ 2. The extremal function is sin(y/2)/sin(β/4).
- In all cases the smallest constant is attained by the functions, intervals and sets given in Sections 2, 3 and 5.1.

## 8. Numerical tests (not part of the proofs; programs in `n129_O1_blind_code/`)

- `lp.py`: for N = 1,2,3,4 and 700 random sets each (1 to 3 gaps, random L ≤ d and β) the maximum of |p| at 7 points of every gap was computed by linear programming. The largest quotient by the constant of Claims 1, 2 is 1.0000, 1.0006, 1.0009, 1.0021 (the excess is the error of the grid with 60 points per interval), and it occurs for an interval E at one end of I and the point at the other end.
- `green.py` (explicit formula for the Green function of up to 5 arcs): Lemma 2: error 10^-9; Lemma 3: 17,897 random tests, smallest value of g_{F^σ}(t^σ) - g_F(t) is -3·10^-8 (rounding); Lemma 5: 10,209 random tests, largest value of g_F(t) - arccosh f(u,s) is 2·10^-8.
- `claims34.py`: Claim 3 for N = 1,2,3, 150 random sets with d < L < 3d: largest quotient 0.998; the sharp configuration gives 1.000 (error below 10^-3, grid). Claim 4 on 161,600 pairs (L,β): 2L/β - 1 - f ≥ 0. The transitions of Section 7 are continuous.

## 9. What was used

Standard potential theory in the plane (Green functions of regular domains, maximum principle also with finitely many exceptional boundary points, Harnack's theorem) and Jordan's inequality. Polarization is a known tool for Green functions; the version that is needed is proved completely in Lemma 3. Theorem TY is quoted from the input file, but Section 6 proves it, so no published theorem on polynomials is needed. The inequality of Remez for algebraic polynomials was not used. All four proofs are complete.
