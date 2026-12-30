Curated by Paata Ivanisvili

# Blind reconstruction, N213, statements STAR (S1 to S8): averages over single coordinates on the cube

| statement | verdict | level |
|---|---|---|
| S1 (two-sided bound by E<f*,Nf>) | PROVED | 1 |
| S2 ((S_c) gives heat decay e^{-cdt/p}) | PROVED | 1 |
| S3 (homogeneous f) | PROVED | 1 |
| S4 ((S_c) iff F_f(sigma) <= (1-sigma)^{cd}) | PROVED | 1 |
| S5 (the constant C can be removed) | PROVED | 1 |
| S6 (interpolation of tail spaces gives (S_c)) | PROVED (as an implication) | 1 |
| S7 (exponential decay in d for fixed sigma) | PROVED, explicit gamma | 1 |
| S8 (n = 2, mean zero) | PROVED | 1 |

Input: only blind_inputs/n213_STAR.md (md5 a5414158cb1ba1e12d44154eb41f2b86). Nothing else on N213 was opened for this task, and nothing from my earlier reports is used. Started: 30 December 2026, 14:46 Pacific.

## 0. Plan

- S1: N = sum of (I - E_j); for each pair of neighbours this is an inequality for two complex numbers. S2, S3: from S1.
- S4: (1-sigma)F' = expectation of the sum over j of |E_j E_A f|^p - |E_A f|^p (norms), and E_A maps T_d(n) into itself.
- S5: tensor powers. S6: interpolate the operator f -> (E_A f)_A between L^2 (norm (1-sigma)^{d/2} on the tail space) and L^q (norm 1); then S5, S4.
- S7: replace E_A w_S by u^{|S|}E_A w_S with complex u; this is a contraction of L^p for all u in a complex neighbourhood of [0,1]; then the Schwarz lemma with a zero of order d at u = 0.
- S8: comparison of the L^p and L^2 norms.

## 1. S1, S2, S3

z* = |z|^{p−2}z for z ∈ ℂ (0* = 0). |z|^p is C¹ and convex, with derivative w ↦ p⟨z*,w⟩. E_j is self-adjoint, E_jw_S = 1_{j∉S}w_S, so N = Σ_j(I−E_j), and E_j, N and e^{−tN} map T_d(n) into itself.

**1.1. Lemma.** Let p ≥ 2, u, v ∈ ℂ, m = (u+v)/2. Then |m|^p ≤ ⟨(u*+v*)/2, m⟩.
Proof. For m = 0 it is trivial. Both sides are homogeneous of degree p and invariant under a common rotation, so let m = 1, u = 1+z, v = 1−z, s = Re z ≥ 0 (otherwise exchange u and v). Then |u| ≥ 1+s, |v| ≥ |1−s|, |u| ≥ |v|, and we have to show R := |u|^{p−2}(1+s)+|v|^{p−2}(1−s) ≥ 2.
If s ≥ 1: R ≥ |u|^{p−2}((1+s)−(s−1)) = 2|u|^{p−2} ≥ 2. If 0 ≤ s < 1: R ≥ (1+s)^{p−1}+(1−s)^{p−1} ≥ 2, because r ↦ r^{p−1} is convex on [0,∞). ∎

**1.2. S1.** As N = Σ_j(I−E_j), E⟨f*,Nf⟩ = Σ_j(‖f‖^p−E⟨f*,E_jf⟩). So it is enough to show for every j
(1.1) E⟨f*,f−E_jf⟩ ≤ ‖f‖^p−‖E_jf‖^p ≤ p E⟨f*,f−E_jf⟩.
*Left:* it says ‖E_jf‖^p ≤ E⟨f*,E_jf⟩. Average over the pairs {x, x with x_j reversed}: with the values u, v of f on the pair, E_jf = m on both points and the average of ⟨f*,E_jf⟩ is ⟨(u*+v*)/2, m⟩. Use 1.1.
*Right:* convexity gives |E_jf|^p ≥ |f|^p+p⟨f*,E_jf−f⟩ at every point. Take the mean. **S1 is proved.** ∎
(For p = 2 the left inequality is an equality.)

**1.3. S2.** Let f ∈ T_d(n), f_t = e^{−tN}f ∈ T_d(n), G(t) = ‖f_t‖^p. By the right half of S1 and (S_c)
G′(t) = −pE⟨f_t*,Nf_t⟩ ≤ −Σ_j(‖f_t‖^p−‖E_jf_t‖^p) ≤ −cd G(t).
So G(t) ≤ e^{−cdt}G(0), i.e. ‖e^{−tN}f‖ ≤ e^{−cdt/p}‖f‖. **S2 is proved.** ∎

**1.4. S3.** If f is homogeneous of degree m, then Nf = mf and E⟨f*,Nf⟩ = m‖f‖^p. The left half of S1 gives Σ_j‖E_jf‖^p ≤ (n−m)‖f‖^p.
Let in addition f take only the values ±1. Then E_jf takes only the values −1, 0, 1, so |E_jf|^p = |E_jf|² and by Parseval Σ_j‖E_jf‖^p = Σ_jΣ_{S∌j}|f̂(S)|² = Σ_S(n−|S|)|f̂(S)|² = (n−m)E|f|² = n−m = (n−m)‖f‖^p. **S3 is proved.** ∎

## 2. S4, S5, S6

E_Aw_S = 1_{S∩A=∅}w_S, so E_A maps T_d(n) into itself. F_f(σ) = Σ_Aσ^{|A|}(1−σ)^{n−|A|}‖E_Af‖^p is a polynomial in σ, F_f(0) = ‖f‖^p. Convention 0⁰ = 1 (it matters only for σ = 1, cd = 0).

**2.1. Derivative.** For σ ∈ [0,1): (2.1) (1−σ)F_f′(σ) = 𝔼_AΣ_j(‖E_jE_Af‖^p−‖E_Af‖^p).
Proof. Give the coordinate j its own probability σ_j. The expectation is affine in σ_j, with derivative 𝔼[‖E_{A∪j}f‖^p−‖E_{A∖j}f‖^p]. This difference depends only on A∖j, which is independent of the event j ∉ A, and on this event A∖j = A; so its expectation is (1−σ_j)^{−1}𝔼[1_{j∉A}(‖E_jE_Af‖^p−‖E_Af‖^p)]. For j ∈ A one has E_jE_Af = E_Af, so the indicator may be dropped. Sum over j at σ_j = σ. ∎

**2.2. S4.** (⇒) Let (S_c) hold on T_d(n), f ∈ T_d(n). Apply (S_c) to E_Af ∈ T_d(n) in (2.1): (1−σ)F_f′ ≤ −cdF_f on [0,1). So ((1−σ)^{−cd}F_f)′ = (1−σ)^{−cd−1}((1−σ)F_f′+cdF_f) ≤ 0, hence F_f(σ) ≤ (1−σ)^{cd}‖f‖^p on [0,1). For σ = 1 use continuity if d > 0; if d = 0 the claim is |f̂(∅)| ≤ ‖f‖.
(⇐) Both sides of F_f(σ) ≤ (1−σ)^{cd}‖f‖^p are equal at σ = 0. So F_f′(0) ≤ −cd‖f‖^p, and by (2.1) at σ = 0 (A = ∅) this is Σ_j(‖E_jf‖^p−‖f‖^p) ≤ −cd‖f‖^p, i.e. (S_c). **S4 is proved.** ∎

**2.3. S5.** Let f ∈ T_d(n), k ≥ 1, g(x¹,…,x^k) = Π_if(x^i) on {−1,1}^{nk}. The Fourier support of g consists of unions S_1∪…∪S_k of sets in the k blocks with f̂(S_i) ≠ 0, so g ∈ T_{kd}(nk). A random set A ⊂ {1,…,nk} is the union of k independent sets A_i in the blocks, E_Ag = Π_iE_{A_i}f(x^i) and ‖E_Ag‖^p = Π_i‖E_{A_i}f‖^p. So F_g(σ) = F_f(σ)^k, ‖g‖^p = ‖f‖^{pk}. The hypothesis for g (with nk, kd) gives F_f(σ)^k ≤ C(1−σ)^{ckd}‖f‖^{pk}. Take k-th roots and let k → ∞. **S5 is proved.** ∎

**2.4. S6.** Fix n, d, σ ∈ [0,1]. Let Ω be the finite probability space of A and Rf = (E_Af)_A, a function on Ω×{−1,1}ⁿ. Then ‖Rf‖_{L^s}^s = 𝔼_A‖E_Af‖_s^s (s < ∞). On T_d(n):
‖Rf‖₂² = Σ_S|f̂(S)|²P(S∩A = ∅) = Σ_S(1−σ)^{|S|}|f̂(S)|² ≤ (1−σ)^d‖f‖₂², ‖Rf‖_{L^q} ≤ ‖f‖_{L^q} (also for q = ∞), since each E_A is a contraction.
Complex interpolation of R between the couples ((T_d(n),L²),(T_d(n),L^q)) and (L²(Ω×{−1,1}ⁿ), L^q(Ω×{−1,1}ⁿ)); the second couple interpolates to L^p with equal norms (Riesz–Thorin, 1/p = (1−θ)/2+θ/q). So, with ‖f‖_θ the interpolation norm of the hypothesis,
F_f(σ)^{1/p} = ‖Rf‖_{L^p} ≤ (1−σ)^{(1−θ)d/2}·1^θ·‖f‖_θ ≤ K(1−σ)^{(1−θ)d/2}‖f‖_{L^p}, i.e. F_f(σ) ≤ K^p(1−σ)^{cd}‖f‖^p with c = p(1−θ)/2.
From 1/p−1/q = (1−θ)(1/2−1/q): 1−θ = 2(q−p)/(p(q−2)), so c = (q−p)/(q−2) > 0; for q = ∞, 1−θ = 2/p and c = 1. This holds for all n, d, f, σ with the same K^p and c. By S5 it holds with 1 instead of K^p, and by S4 (⇐) (S_c) holds for all n, d. **S6 is proved** (as an implication; whether its hypothesis is ever satisfied is not discussed here). ∎

## 3. S7

Fix p ≥ 2, σ ∈ (0,1). Put κ = 2p(p−1)5^{(p−2)/2} ≥ 4, **ε = σ/κ < 1/4**, D = {u ∈ ℂ : dist(u,[0,1]) ≤ ε}.

**3.1. One coordinate.** For a, b, u ∈ ℂ let h(u) = ½(|a+ub|^p+|a−ub|^p). Then
(3.1) (1−σ)h(u)+σ|a|^p ≤ h(1) for all a, b ∈ ℂ and all u ∈ D.
Proof. Let R² = |a|²+|b|².
(i) By Jensen h(1) ≥ (½|a+b|²+½|a−b|²)^{p/2} = R^p, and R^p−|a|^p ≥ R^{p−2}(R²−|a|²). So h(1) ≥ |a|^p+R^{p−2}|b|².
(ii) On ℝ, h is convex and even, so h(u₀) ≤ h(1) for u₀ ∈ [0,1].
(iii) If |u|, |u₀| ≤ 2, then |h(u)−h(u₀)| ≤ κ|u−u₀|R^{p−2}|b|². Indeed, for u_τ on the segment from u₀ to u, (d/dτ)h(u_τ) = (p/2)⟨(a+u_τb)*−(a−u_τb)*, (u−u₀)b⟩. The derivative of z ↦ z* has norm ≤ (p−1)|z|^{p−2}, |u_τb| ≤ 2|b| and |a|+2|b| ≤ √5R, so the first vector has length ≤ 4|b|(p−1)(√5R)^{p−2}.
For u ∈ D choose u₀ ∈ [0,1] with |u−u₀| ≤ ε. Then (1−σ)h(u)+σ|a|^p ≤ (1−σ)h(u₀)+κεR^{p−2}|b|²+σ|a|^p ≤ (1−σ)h(1)+σ(R^{p−2}|b|²+|a|^p) ≤ h(1). ∎

**3.2. All coordinates.** Let ω_1,…,ω_n be independent, P(ω_j = 1) = σ, A = {j : ω_j = 1}, Ω = {0,1}ⁿ with the law of ω, and for u ∈ ℂ
(R_uf)(ω,x) = Σ_Su^{|S|}1_{S∩A=∅}f̂(S)w_S(x).
R_u is the tensor product of n copies of V_u: L^p({−1,1}) → L^p({0,1}×{−1,1}), V_u(a+bx) = a+ubx for ω = 0 and = a for ω = 1. (3.1) says ‖V_u(a+bx)‖ ≤ ‖a+bx‖ for u ∈ D. Apply V_u in one coordinate after the other, the other variables being fixed (Fubini): ‖R_uf‖_{L^p(Ω×{−1,1}ⁿ)} ≤ ‖f‖ for u ∈ D. Moreover R_1f = (E_Af)_A, so ‖R_1f‖^p = F_f(σ).

**3.3. A map of the unit disc 𝔻 into D.** Let W = (1+ε/2)^{1/2}, r = tanh(πW/ε), w(ζ) = (ε/2π)log((1+rζ)/(1−rζ)), Ψ = w², ζ₁ = tanh(π/ε)/tanh(πW/ε) ∈ (0,1). Then Ψ is holomorphic in 𝔻 with a double zero at 0, Ψ(ζ₁) = 1 and Ψ(𝔻) ⊂ D.
Proof. (1+rζ)/(1−rζ) has positive real part, so |Im w| < ε/4; and |Re w| ≤ (ε/2π)log((1+r)/(1−r)) = (ε/π)artanh r = W. w(ζ₁) = (ε/π)artanh(tanh(π/ε)) = 1. Let w = ξ+iη, t = min(ξ²,1) ∈ [0,1]. Then Re Ψ−t = (ξ²−t)−η² ∈ [−ε²/16, ε/2] and |Im Ψ| = 2|ξη| ≤ Wε/2, so |Ψ−t|² ≤ ε²(1+W²)/4 < ε² (W² ≤ 9/8). ∎

**3.4. End.** Let d ≥ 1, f ∈ T_d(n), and let k be a function on Ω×{−1,1}ⁿ of norm 1 in L^{p/(p−1)}. g(u) = 𝔼_ωE[k·R_uf] is a polynomial in u divisible by u^d, and |g| ≤ ‖f‖ on D by 3.2. So g∘Ψ is holomorphic in 𝔻, bounded by ‖f‖, with a zero of order ≥ 2d at 0. By the Schwarz lemma |g(1)| = |g(Ψ(ζ₁))| ≤ ζ₁^{2d}‖f‖. Supremum over k: ‖R_1f‖ ≤ ζ₁^{2d}‖f‖, that is
**F_f(σ) ≤ e^{−γd}‖f‖^p, γ = 2p log(1/ζ₁) = 2p log(tanh(πW/ε)/tanh(π/ε)) > 0,** and γ depends only on p and σ. For d = 0 the claim is ‖E_Af‖ ≤ ‖f‖. **S7 is proved.** ∎
(This γ is explicit but extremely small, of order e^{−2π/ε}; a better one is in 3.5.)

**3.5. Addition: a better γ (a power of σ).** Let B be the set of all u ∈ ℂ with ‖V_u‖ ≤ 1, i.e. (3.1) holds for all a, b. As V_u is affine in u, B is convex, and 3.2 holds for all u ∈ B. Let ρ² = 2^{2−p/2}/(p(p−1)) ≤ 1.
(a) {|u−1| ≤ ε} ⊂ B by 3.1. (b) {|u| ≤ ρ} ⊂ B: as in (iii), (d/dτ)h(τu) ≤ p(p−1)τ|u|²|b|²(|a|+|b|)^{p−2} for |u| ≤ 1, and |a|+|b| ≤ √2R, so h(u) ≤ |a|^p+½p(p−1)2^{(p−2)/2}|u|²R^{p−2}|b|² ≤ |a|^p+R^{p−2}|b|² ≤ h(1) by (i).
(c) Let ρ_1 = ρ/2, tan ω = ρ/2, m(u) = (1+ε−u)/(ρ_1+u), L = {u : |arg m(u)| < ω}. Then L ⊂ B. Let u = x+iy ∈ L, y ≥ 0. The angles of the triangle −ρ_1, 1+ε, u at its two real vertices have sum < ω, so −ρ_1 < x < 1+ε, y ≤ (x+ρ_1)tan ω and y ≤ (1+ε−x)tan ω, tan ω ≤ ½. If x ≤ 0, then |u|² ≤ ρ_1²+ρ_1²/4 < ρ². If x ≥ 1, then with v = x−1 ∈ [0,ε), |u−1|² ≤ v²+(ε−v)² ≤ ε². If 0 ≤ x ≤ 1, then y ≤ (1−x)ρ/2+ερ/2 ≤ (1−x)ρ+xε (affine in x, true at x = 0 and x = 1), so u lies in the convex hull of the discs in (a) and (b). The case y < 0 is symmetric.
(d) With a_p = π/(2ω), m^{a_p} maps L conformally onto the right half-plane, so φ = (m(0)^{a_p}−m^{a_p})/(m(0)^{a_p}+m^{a_p}) maps L conformally onto 𝔻, φ(0) = 0, φ(1) = (1−δ)/(1+δ), δ = (m(1)/m(0))^{a_p} = (ερ_1/((1+ε)(1+ρ_1)))^{a_p}. The Schwarz lemma for g∘φ^{−1} gives as in 3.4
**F_f(σ) ≤ e^{−γd}‖f‖^p with γ = p log((1+δ)/(1−δ)) ≥ 2pδ ≥ 2p(c_pσ)^{a_p}, c_p = ρ/(4κ), a_p = π/(2arctan(ρ/2)).** ∎
(By differentiation at σ = 0, a bound with γ ≥ cσ for small σ would give (S_c); the exponent here is a_p > 1, so this is not obtained.)

## 4. S8

Let f = αx_1+βx_2+δx_1x_2 with α, β, δ ∈ ℂ (mean zero, n = 2). Then E_1f = βx_2, E_2f = αx_1, and as p/2 ≥ 1,
‖E_1f‖^p+‖E_2f‖^p = |β|^p+|α|^p ≤ (|α|²+|β|²)^{p/2} ≤ (|α|²+|β|²+|δ|²)^{p/2} = (E|f|²)^{p/2} ≤ E|f|^p = ‖f‖^p. **S8 is proved.** ∎
(This is (S_1) on T_1(2).)

## 5. Remarks

**What is proved.** S1–S8 as stated, for complex-valued f, with the constants as stated; no gap known to me. S6 is an implication: its hypothesis (interpolation of the tail spaces with a constant K independent of n and d) is neither proved nor refuted here. S7 gives no information on (S_c), because the γ found here is not of order σ for σ → 0.
**What is not proved.** (S_c) itself for any p > 2 and c > 0 (it is not claimed in the statements; only the cases S3 and S8).
**By-product of S1.** If ‖e^{−tN}f‖ ≤ e^{−κdt}‖f‖ for all f ∈ T_d(n) and t ≥ 0, then (S_κ) holds on T_d(n): differentiate at t = 0 to get E⟨f*,Nf⟩ ≥ κd‖f‖^p and use the left half of S1. With S2: heat decay with rate κd ⇒ (S_κ) ⇒ heat decay with rate κd/p. So for fixed p the existence of some c > 0 with (S_c) for all n, d is equivalent to the existence of some κ > 0 with heat decay for all n, d.
**Standard facts used without proof.** Jensen, Parseval, Fubini, the Schwarz lemma, Riesz–Thorin (complex interpolation of L² and L^q on a finite probability space gives L^p with equal norms). No paper was used.
**Numerical checks (not part of the proofs).** S1 on 40000 random complex f (n ≤ 4), S3 on 4000 random homogeneous f (n ≤ 5) and on f = (x_1x_2+x_2x_3+x_3x_4−x_4x_1)/2 (values ±1, equality), S8 on 30000 random f, the one-coordinate inequality of S7 on 200000 random points of D and 300000 of L, formula (2.1) and the tensor identity of 2.3 on one example each: no violation.
Finished: 30 December 2026, 14:49 Pacific.
