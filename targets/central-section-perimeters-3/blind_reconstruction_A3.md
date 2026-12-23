Curated by Paata Ivanisvili

# Blind reconstruction, level 1, of `blind_statements_A3.md` (N114): Theorem 7 and Corollary 8

Statements file: md5 7375c587adbbbc304a613f5d60f74069. Tuesday 22 December 2026, started 08:01 PT, first version 08:13 PT, final version 08:58 PT.
Opened: the statements file (and, for the previous task, `blind_statements_A2.md`), the rules, my own files. Nothing else in the target folder. The proofs were written before any search in the literature for this part (Section 9).

## 1. Verdicts

| Statement | Verdict |
|---|---|
| **Theorem 7** (constant surface area of central hyperplane sections, K close to a ball ⇒ K is a ball), all n ≥ 3 | **VALID.** Complete proof, Sections 2–6. It covers all n at once and does not use the local theorem for n = 3 |
| **Corollary 8** (sections of dimension i, 2 ≤ i < n) | **VALID.** Reduction to Theorem 7 in dimension i+1, Section 7 |

No correction of the statements is needed. The proofs use no computation.

**Route.** Let ρ be the radial function of K and z = log ρ. Convexity gives ∇²z ≤ 1+|∇z|² (a one-sided bound), and closeness to the ball gives only |z| ≲ ε, |∇z| ≲ √ε. The equation "surface area = constant" is tested with the function g on S^{n−1} whose cosine transform is (a mollification of) z itself. The terms that are linear and quadratic in ∇z then become *local* expressions in z, ∇z, ∇²z, because ∫_{S∩x^⊥}g(u)u⊗u du is the Hessian of the cosine transform. The sum of these terms is at most
(n−2)·[−1+(n−1)/(2n)+½+o(1)]·∫|∇z|² = −((n−2)/(2n)−o(1))∫|∇z|²:
−1 from the linear term, (n−1)/(2n) from the lower-order term and the spectral gap 2n of even functions, ½ from the quadratic term and convexity. The terms of order ≥ 4 in ∇z are nonlocal. They are o(1)∫|∇z|² by one integration by parts, a logarithmic bound for singular integrals, and convexity. So ∇z = 0.

## 2. Notation and preliminary estimates

S = S^{n−1}, S_x = S∩x^⊥ (a sphere of dimension n−2 with its surface measure; arc length for n = 3), du, dx: surface measure on S. ∇, ∇², Δ are the spherical gradient, Hessian and Laplacian; D is the derivative in ℝⁿ. C, c > 0 denote constants that depend only on n. All functions on S that occur are even.

Let K be as in Theorem 7 with ε ≤ 1/10. We may take r = 1 and then multiply K by a constant so that ∫_S z = 0 for z := log ρ_K. Then |z| ≤ log((1+ε)/(1−ε)) ≤ 3ε. Let N = 1/ρ_K = ‖·‖_K, G := ess sup|∇z| and E² := ∫_S|∇z|²dx. We have to show E = 0. **Assume E > 0.**

**(2.1)** G ≤ 3√ε. At a point where ρ is differentiable the supporting hyperplane of K has the distance ρ(1+|∇z|²)^{−1/2} from 0. This is at least the inradius. So 1+|∇z|² ≤ ((1+ε)/(1−ε))². Hence also E ≤ CG ≤ C√ε.

**(2.2)** For every unit speed geodesic γ of S: (z∘γ)″ ≤ 1+G² (as distributions). Indeed ν = N∘γ satisfies ν″+ν ≥ 0, because N is convex and 1-homogeneous on the plane of γ, and z∘γ = −log ν gives (z∘γ)″ = −ν″/ν+(ν′/ν)² ≤ 1+G².

**Lemma 1.** (a) G² ≤ C·E^{2/(n+1)}.
(b) Let K′ be a smooth origin-symmetric convex body, z′ = log ρ_{K′} and |∇z′| ≤ 1. Then ∫_S|∇²z′| ≤ C and ∫_S|∇z′|³|∇²z′| ≤ C∫_S|∇z′|³.
(c) ∫_S|h^{−1}∇z(hx)−∇z(x)|dx ≤ C‖h−1‖ for h ∈ SO(n).

*Proof.* (a) Take x₀ with |∇z(x₀)| ≥ G/2 and the geodesic γ from x₀ in the direction −∇z(x₀). By (2.2), z(γ(t)) ≤ z(x₀)−Gt/2+t². With t = G/4 we get 2‖z‖_∞ ≥ G²/16. Next let |z(x₁)| = m = ‖z‖_∞. As z has the Lipschitz constant G ≤ 1, |z| ≥ m/2 on the ball of radius m/2 about x₁, so ∫z² ≥ c·m^{n+1}. Finally z is even with mean 0, and the smallest positive eigenvalue of −Δ on even functions is 2n; so ∫z² ≤ E²/(2n). Together G² ≤ 32m ≤ CE^{2/(n+1)}.
(b) By (2.2) for z′, Π := 2·id−∇²z′ ≥ 0, and |∇²z′| ≤ tr Π+C. We have ∫tr Π = 2(n−1)|S|, and by the divergence theorem
∫|∇z′|³tr Π = 2(n−1)∫|∇z′|³−∫|∇z′|³Δz′ = 2(n−1)∫|∇z′|³+3∫|∇z′|·∇²z′(∇z′,∇z′) ≤ (2(n−1)+6)∫|∇z′|³.
(c) For smooth z′ as in (b) write h = e^X, |X| ≤ C‖h−1‖. The derivative of s ↦ e^{−sX}∇z′(e^{sX}x) is at most C|X|(|∇z′|+|∇²z′|)(e^{sX}x); integrate and use (b). In general let K_k → K be smooth origin-symmetric convex bodies. Then z_k → z uniformly and ∇z_k → ∇z almost everywhere, boundedly (convergence of gradients of convex functions). ∎

**Lemma 2 (weights in the cosine transform).** For even g, m ∈ C^∞(S) put
(𝒞_m g)(x) = ½∫_S|⟨x,u⟩|m(u)g(u)du, x ∈ ℝⁿ∖0, and 𝒞 = 𝒞_1.
Let A = sup_S|D(𝒞g)| and L = sup_S|D²(𝒞g)|. Then with some k = k(n)
sup_S|D(𝒞_m g)| ≤ C‖m‖_{C^k(S)}·A(1+log⁺(L/A)).

*Proof.* f := D(𝒞g)(x) = ½∫sgn⟨x,u⟩u g(u)du is odd and homogeneous of degree 0, |f| ≤ A, |Df(y)| ≤ L/|y|. Let m̄ be the mean of m. There is an even Ω ∈ C^∞(S) with ∫Ω = 0, ‖Ω‖_{C¹} ≤ C‖m‖_{C^k} and
(2.3) −∫_SΩ(ω)log|⟨ω,u⟩|dω = m(u)−m̄ (u ∈ S),
because the operator on the left multiplies the spherical harmonics of even degree j ≥ 2 by the numbers (−1)^{j/2}π^{n/2}Γ(j/2)/Γ((n+j)/2) (Funk–Hecke), which are not 0 and decay like j^{−n/2}. Let 𝓀(y) = Ω(y/|y|)|y|^{−n}. We claim, for x ∈ S,
(2.4) D(𝒞_m g)(x) = m̄f(x)+lim_{a→0,b→∞}∫_{a<|y|<b}𝓀(y)f(x−y)dy.
By linearity it suffices to replace f(x) by sgn⟨x,u⟩ for fixed u with t = ⟨x,u⟩ ≠ 0. In polar coordinates y = sω, with c = ⟨ω,u⟩, and because Ω is even, the integral is
½∫Ω(ω)∫_a^b[sgn(t−sc)+sgn(t+sc)]ds/s dω = sgn(t)∫Ω(ω)log⁺(min(b,|t/c|)/a)dω.
It is bounded by C‖Ω‖_∞ uniformly in a, b, t (use ∫Ω = 0 if a < |t|), and it tends to −sgn(t)∫Ω(ω)log|c|dω = sgn(t)(m(u)−m̄). Integration against ½u g(u)du and dominated convergence give (2.4).
*Bound for the integral in (2.4).* Let 0 < s ≤ ½. (i) |y| < s: as ∫_{a<|y|<s}𝓀 = 0, the part is ≤ C‖Ω‖_∞∫_{|y|<s}|y|^{−n}·2L|y|dy ≤ C‖Ω‖_∞Ls. (ii) s < |y| < 3: ≤ C‖Ω‖_∞A log(3/s). (iii) 3 < |y| < b: put y′ = x−y. Replacing the domain 3 < |x−y′| < b by 3 < |y′| < b costs at most C‖Ω‖_∞A. Since 𝓀 is even and f is odd, ∫_{3<|y′|<b}𝓀(y′)f(y′)dy′ = 0, and |𝓀(x−y′)−𝓀(y′)| ≤ C‖Ω‖_{C¹}|y′|^{−n−1}; so this part is ≤ C‖Ω‖_{C¹}A. With s = ½min(1,A/L) we get the lemma. ∎

## 3. The identity

Let g ∈ C^∞(S) be even with ∫g = 0, and let ζ̃ = 𝒞g on ℝⁿ∖0, ζ = ζ̃|_S. As D²|⟨·,u⟩| = 2δ(⟨·,u⟩)u⊗u, we have for x ∈ S
(3.1) D²ζ̃(x) = ∫_{S_x}g(u)u⊗u du. On x^⊥ this is ∇²ζ+ζ·id, and its trace is Δζ+(n−1)ζ = ∫_{S_x}g du.

The boundary of K∩u^⊥ has the area S(u) = ∫_{S_u}e^{(n−2)z}(1+|∇_uz|²)^{1/2}dx, where ∇_uz is the gradient of the restriction of z to S_u. For almost all u, and almost all x ∈ S_u, z is differentiable at x and ∇_uz = ∇z−⟨∇z,u⟩u. Now suppose that S(u) = S₀ for all u. By Fubini on {(x,u): x ⊥ u},
0 = S₀∫g = ∫_S S(u)g(u)du = ∫_S e^{(n−2)z(x)}∫_{S_x}g(u)(1+|∇z(x)|²−⟨∇z(x),u⟩²)^{1/2}du dx.
Write (1+t)^{1/2} = 1+t/2+r(t). By (3.1),
**(3.2)** 0 = ∫e^{(n−2)z}[Δζ+(n−1)ζ] + ½∫e^{(n−2)z}[|∇z|²Δζ−∇²ζ(∇z,∇z)+(n−2)ζ|∇z|²] + Q,
Q := ∫_S e^{(n−2)z(x)}∫_{S_x}g(u)·r(|∇z(x)|²−⟨∇z(x),u⟩²)du dx.

(Checked numerically from the definitions, for n = 3 to ten digits and for n = 4 to the accuracy of the quadrature: `code_blind_A3/`.)

## 4. The test function

For small δ > 0 let χ_δ ≥ 0 be a smooth function on SO(n) with support in {‖h−1‖ ≤ δ}, ∫χ_δ = 1 and ∫|∇χ_δ| ≤ C/δ. Put ζ(x) = ∫z(hx)χ_δ(h)dh. Then ζ ∈ C^∞(S) is even, ∫ζ = 0, |ζ| ≤ 3ε, ‖ζ‖₂ ≤ ‖z‖₂, ‖∇ζ‖₂ ≤ E, and:

(4.1) |∇ζ| ≤ G and |ζ| ≤ πG.
(4.2) ∇²ζ ≤ (1+G²)id. For a geodesic γ, t ↦ z(hγ(t))−(1+G²)t²/2 is concave for every h by (2.2), and so is the average over h.
(4.3) |∇²ζ| ≤ CG/δ. (Write ∇ζ(e^{sX}x) = ∫e^{sX}h^{−1}∇z(hx)χ_δ(he^{−sX})dh and differentiate in s.)
(4.4) ‖∇ζ−∇z‖₂² ≤ 2G∫_S∫|h^{−1}∇z(hx)−∇z(x)|χ_δ(h)dh dx ≤ CGδ, by Lemma 1(c).

We choose δ = c₀E²/G with c₀ = c₀(n) so small that (4.4) gives
(4.5) ‖∇ζ−∇z‖₂ ≤ E/(8n).
(δ ≤ CG is small. As G ≤ 1, log(1/δ) ≤ C+2log(1/E).)

The cosine transform is a bijection of the even functions in C^∞(S) (its multipliers on even degrees are not 0 and decay polynomially). So there is an even g ∈ C^∞(S) with 𝒞g = ζ on S. By (3.1), |S^{n−2}|∫g = ∫(Δζ+(n−1)ζ) = 0. So (3.2) holds with this g.

## 5. The term Q

**Lemma 3.** |Q| ≤ C·G²(1+log(1/E))·E².

*Proof.* For p ∈ ℝⁿ, |p| ≤ ½, let m_p(u) = r(|p|²−⟨p,u⟩²) and Z(x,p) = (𝒞_{m_p}g)(x). As r(t) = t²s(t) with s analytic in |t| < 1,
‖m_p‖_{C^k(S)} ≤ C|p|⁴, ‖∂_{p_i}m_p‖_{C^k(S)} ≤ C|p|³.
On S we have |Dζ̃| ≤ |ζ|+|∇ζ| ≤ CG and |D²ζ̃| ≤ |∇²ζ|+|ζ| ≤ CG/δ. The function A ↦ A(1+log⁺(L/A)) is nondecreasing. So Lemma 2 gives for x ∈ S, with Λ := G(1+log(1/δ)),
(5.1) |Z(x,p)|+|∇_xZ(x,p)| ≤ C|p|⁴Λ, |∇_x∂_{p_i}Z(x,p)| ≤ C|p|³Λ
(Z = ⟨x,D_xZ⟩ by homogeneity). By (3.1) with m_pg in place of g, ∫_{S_x}g m_p du = (Δ_xZ+(n−1)Z)(x,p). Hence
Q = ∫_S e^{(n−2)z(x)}(Δ_xZ+(n−1)Z)(x,∇z(x))dx.

*Smooth bodies.* Let K′ be a smooth origin-symmetric convex body, z′ = log ρ_{K′}, |∇z′| ≤ 2G ≤ ½, and let Q′ be the integral Q with z′ in place of z (and the same g). We integrate the divergence of the vector field e^{(n−2)z′(x)}(∇_xZ)(x,∇z′(x)) over S:
0 = ∫_S e^{(n−2)z′}[(n−2)⟨∇z′,∇_xZ⟩+Δ_xZ+Σ_i⟨∇_x∂_{p_i}Z,∇(∇z′)_i⟩], where Z and its derivatives are taken at (x,∇z′(x)).
Here (∇z′)_i are the coordinates of ∇z′(x) ∈ ℝⁿ, and |∇(∇z′)_i| ≤ |∇²z′|+|∇z′|. With (5.1) and Lemma 1(b),
|Q′| ≤ CΛ∫(|∇z′|⁴+|∇z′|³|∇²z′|) ≤ CΛ∫|∇z′|³ ≤ CΛG∫|∇z′|².

*The body K.* Let K_k → K be smooth origin-symmetric convex bodies. Then z_k → z uniformly, ∇z_k → ∇z almost everywhere, and limsup sup|∇z_k| ≤ G: if x_k → x and DN_k(x_k) → y, then y is a subgradient of N at x, so y is a convex combination of limits of gradients of N at points near x. So |∇z_k| ≤ 2G for large k. As g is fixed, Q′ → Q by dominated convergence, and |Q| ≤ CΛGE². Finally Λ ≤ CG(1+log(1/E)). ∎

## 6. End of the proof of Theorem 7

We estimate the terms in (3.2); o(1) denotes quantities that tend to 0 for ε → 0, depending only on n and ε. Recall |z|, |ζ| ≤ 3ε, G ≤ 3√ε, E ≤ C√ε.

1. ∫e^{(n−2)z}Δζ = −(n−2)∫e^{(n−2)z}⟨∇z,∇ζ⟩ ≤ −(n−2)(1−1/(8n)−o(1))E², because ∫⟨∇z,∇ζ⟩ ≥ E²−E‖∇ζ−∇z‖₂ and by (4.5).
2. (n−1)∫e^{(n−2)z}ζ = (n−1)∫(e^{(n−2)z}−1)ζ ≤ (n−1)(n−2)(1+o(1))‖z‖₂‖ζ‖₂ ≤ (n−2)·((n−1)/(2n))(1+o(1))E². (Spectral gap 2n for even functions with mean 0.)
3. Let e = ∇z/|∇z|. Then |∇z|²Δζ−∇²ζ(∇z,∇z) = |∇z|²·tr(∇²ζ restricted to e^⊥∩x^⊥) ≤ (n−2)(1+G²)|∇z|² by (4.2). So the second integral in (3.2) is at most (n−2)(½+o(1))E²; the term with ζ|∇z|² is at most o(1)E².
4. |Q| ≤ o(1)E² by Lemma 3 and Lemma 1(a), since G²(1+log(1/E)) ≤ CE^{2/(n+1)}(1+log(1/E)) → 0.

Therefore
0 ≤ (n−2)E²[−1+1/(8n)+(n−1)/(2n)+½+o(1)] = (n−2)E²[−3/(8n)+o(1)].
For ε < ε_n the bracket is negative, a contradiction to E > 0. So E = 0, z is constant, and K is a ball. ∎

## 7. Proof of Corollary 8

Let ε_{n,i} = ε_{i+1} with ε_m from Theorem 7 in dimension m = i+1 ≥ 3. Let L be a linear subspace of dimension i+1. K∩L is an origin-symmetric convex body in L ≅ ℝ^{i+1} with (1−ε_{i+1})r(B∩L) ⊂ K∩L ⊂ (1+ε_{i+1})r(B∩L), and its sections by the hyperplanes of L through 0 are sections of K of dimension i; they have the same surface area. By Theorem 7, K∩L is a ball, with centre 0 because of the symmetry. Any two points of S^{n−1} lie in a common L, so ρ_K is constant. ∎

## 8. Remarks

1. *Where the hypotheses enter.* Convexity: (2.1), (2.2) and through it (4.2), Lemma 1 and the estimate of Q. The upper bound (4.2) is the decisive point. Symmetry: with the eigenvalue n−1 of general functions in place of 2n the bracket in Section 6 would be −1+1+½ > 0. This is natural, because the linear part of S(u) does not see the odd part of z.
2. *The limit problem (heuristic).* On the scale √ε the equation becomes σ₂(D²ψ) = const for ψ(y) = |y|²/2−f(y) on ℝ^{n−1}, where εf is the perturbation; for n = 3 this is the Monge–Ampère equation det D²ψ = 1. For periodic f the proof above is the computation (n−2)∫|∇f|² = ½∫(Δf·|∇f|²−D²f(∇f,∇f)) ≤ ½(n−2)∫|∇f|², where D²f ≤ id is convexity. This explains why convexity is needed and why non-convex star bodies can be counterexamples: weak solutions of det D²ψ = 1 without convexity are very flexible (M. Lewicka, M. R. Pakzad, Anal. PDE 10 (2017), no. 3).
3. *n = 3.* This is also a proof of the local theorem (Theorem 1 of the first part) that was permitted for Theorem 5 in `blind_statements_A2.md`. So Theorems 4 and 5 there do not depend on it as an assumption.
4. *Size of the margin.* The bracket is −1/(2n) before the choice of the mollification. It does not depend on ε; only the error terms do.

## 9. Literature (searched after the proofs were written down, about 08:35 PT)

- A. Rusu (thesis, *Determining starlike bodies by their curvature integrals*): her Conjecture 2 is the global form of Theorem 7 and Corollary 8 for convex bodies. She proves it for one-parameter analytic deformations of the ball in C¹, for star bodies, all n and all dimensions of the sections.
- The survey of M. A. Alfonseca, F. Nazarov, D. Ryabogin and V. Yaskin, *Analysis and geometry near the unit ball*, lists the case n = 3 (Problem 3) and says that the answer is not known even in a small neighbourhood of the unit ball. R. J. Gardner's update of 14 September 2026 lists Problem 7.6 as open in all its versions.
- V. Yaskin (2010): two origin-symmetric polytopes, all n. R. Howard, F. Nazarov, D. Ryabogin, A. Zvavitch: C¹ star bodies of revolution. D. Ryabogin, V. Yaskin (arXiv:1201.0544): no uniqueness without symmetry.
- Local results of a similar kind for other functionals of sections: M. A. Alfonseca, F. Nazarov, D. Ryabogin and V. Yaskin, arXiv:2101.08384 (fifth and eighth Busemann–Petty problems near the ball).

I found no local theorem for surface areas of central sections. So Theorem 7 and Corollary 8 are new as far as this short search can tell. No result from a copy of this repository appeared or was opened.

## 10. Files

`code_blind_A3/identity_check.py`, `identity_check.txt`: floating-point check of (3.2) for n = 3 and three sizes of z. `identity_check_n4.py`, `identity_check_n4.txt`: (3.1) and (3.2) for n = 4. Evidence only; the proofs use no computation. The other files of `code_blind_A3/` belong to `NOTE_B_general.md`.
