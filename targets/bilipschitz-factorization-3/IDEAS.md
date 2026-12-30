Curated by Paata Ivanisvili

# N082, one F against all positive solutions φ: notes of the coordinator (29 December 2026)

All statements here are heuristic unless marked [checked]. Notation of the sheet: u = F/φ, div(φ²∇u) = 0, f = 2u_z (complex gradient), Part A of the sheet = the theorem (A1) with a domain G, a conformal map ϕ of a half-plane onto G, 2(u_z∘ϕ)ϕ' = F_0e^g, log ϕ' = −iMg.

## 1. Why the proof of (A1) is not robust in φ
- At a place of size δ the flux deficiency to be forced is ≈ δ|a|, a = ∇log φ at the place. An L-bi-Lipschitz map can change the flux by a relative amount C(L)/M. So one needs M ≥ C(L)/(δ|a|), and on the pieces of ∂G with inward gradient |∇u| ≈ e^{−cM} ("plateaus" of u, with u ≠ 0 there).
- If φ is replaced by φ', then ∇(F/φ') = (φ/φ')∇u + u∇(φ/φ'), and the second term has the size |u||a−a'|. The plateau survives only if |a−a'| ≤ e^{−cM}.
- So a place of size δ excludes only a set of gradients a of measure e^{−C(L)/δ}. There are at most δ^{−2} disjoint places of size δ, so finitely many disjoint places cannot exclude all φ (gluing by the Runge theorem fails). [checked: the count]
- For ‖q‖ = λ → 0 with L = 1 + Mλ the obstruction IS robust as long as e^{−cM} ≫ λ, that is, up to L = 1 + cλ log(1/λ): this is (A3) with M up to c log(1/λ).
- No escape through plateaus with u = 0 (double zeros of F): if the interior value is ≠ 0, the critical points between the plateaus have non-zero level.

## 2. Two possible answers

**(P) Positive: for every F a generic φ works.** For fixed F and a random positive solution φ (finite-dimensional random family with a bounded density for the vector ∇log φ(z) at each z): P(|∇(F/φ)(z)| ≤ r|F(z)|) ≤ Cr² for every z. So for almost every φ the plateaus of u = F/φ at the level r are small at every place and every scale (relative area ≤ r in every disc of radius d as soon as r ≤ d³). Needed: a quantitative linear theorem, "if |log|f|| ≤ Λ on most of the discs in the sense of harmonic measure, then the problem 4Re ∂_z(V_z̄ f) = ρ, |ρ| ≤ |f|, has a solution with strain ≤ C(1+Λ)" (dual form: ∫|f||Ψ| ≤ CΛ(∫|fΨ_z − Θ_zz| + ∫|ΔΘ|) for real Ψ, Θ), then a nonlinear continuation: path (F_t, φ_t), flow of V_t. If (P) is right, then L = 1 + Cλ log(1/λ) should be the optimal order for small λ, and this statement (upper bound) would already be new. First step: prove the linear theorem for f = e^g without zeros and |Re g| ≤ Λ; then with zeros.

**(N) Negative: a universal F.** In the plane of the values m = f/u (≈ gradient of log|F|), Brownian motion in the disc is mapped to a planar Brownian motion; run until |m| = e^{cM} it visits the e^{−cM}-neighbourhood of EVERY given point a of the unit disc with a probability bounded below. So one F may have plateaus for all a at the same time. What is needed: for every a a domain G_a whose boundary consists of level curves of u_a with |∇u_a| ≤ e^{−cM} (inward) or ≤ e^{+cM} (outward), without critical points of u_a inside. The domain is determined by a: with ζ_a = ∫f_a^{1−1/(1+iM)}dz, G_a = {Im ζ_a > 0}. For a one-parameter family of a on a segment one can order the plateaus so that f_a ≠ 0 (sector condition); the full two-dimensional family needs a new idea (universal covering of the plane minus a net of points?). Also possible: use that only φ's from a compact set of real-analytic data occur (the vectors ∇log φ(z_k) at many places are not independent).

## 3. Order of work
1. Decide the linear theorem in (P) in the simplest case (f = e^g, |Re g| ≤ Λ). If it is true, continue with (P).
2. State what follows for the source question: "It remains unclear to us whether h can be chosen to be C¹-smooth (or Lipschitz) with controlled differential: ‖dh‖, ‖dh^{−1}‖ ≤ C(‖q‖)"; there φ is "a positive function φ" with two-sided bounds.
