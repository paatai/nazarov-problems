Curated by Paata Ivanisvili

# N084(b), smooth metrics: the logarithmic bound fails, the true order is a power of the eigenvalue

Written 14:10 PT, Tuesday 29 December 2026. Two constructors work on this target:
- **A = Part I (profiles)**, file `constructor_A.md`;
- **B = Part II (realization)**, file `constructor_B.md`.
The interface between the parts is Section 3. If one of you needs a change of the interface, write it at the top of your file under "Interface changes" and look at the other file from time to time.

## 0. The question and what is known
Sheet: `problems/N084-optimal-lower-bound-for-vol-u-0-in-terms-of-doub/problem.tex`, part (b). Source: Nazarov, Polterovich, Sodin, Section 7.4: "It would be interesting to extend Theorem 1.4 and to explore the local asymmetry of the sign distribution for eigenfunctions on higher-dimensional manifolds."
For an eigenfunction f of a closed manifold (M^n,g), eigenvalue λ, and a ball D with {f>0} ∩ ½D nonempty, put σ(D) = Vol({f>0} ∩ D)/Vol(D).
- n = 2, smooth metrics: σ ≥ c/log λ up to a loglog factor (the source, Theorem 1.4).
- n ≥ 2, real-analytic metrics: σ ≥ a (log λ)^{1−n}, sharp (our `targets/positivity-volume-analytic/`).
- n ≥ 3, smooth metrics: σ ≥ c λ^{−(n−1)/2} (Mangoubi). A better power, λ^{−(n−2)/4} up to logarithms, is in `targets/centres-revolution-positivity/constructor_A.md`, part C (in check; do not read the audit_* and blind_* files there).
- `targets/local-asymmetry-smooth/NOTE.md`: earlier remarks (condition (3) and the staircase).

## 1. Target
**Theorem B (aim).** Let n ≥ 3. Every C^∞ neighbourhood of the round metric on S^n contains a smooth metric g such that there are c > 0, eigenfunctions f_j with eigenvalues λ_j → ∞ and metric balls D_j centred at zeros of f_j with
 Vol({f_j > 0} ∩ D_j) ≤ λ_j^{−c} Vol(D_j).
**Theorem A (safe first version).** The same with a ratio that is o((log λ_j)^{1−n}); or at least: for every ε > 0 there is a smooth metric (close to the round one) with ratio < ε for infinitely many λ_j in balls of the scale λ_j^{−1/2} ("fixed profile, finitely many generations").
Consequence: for smooth metrics in dimension n ≥ 3 the bound of the analytic case is false, and the optimal bound is a power of λ, in contrast with dimension 2.
First finish the finite version completely, then the power version. Dimension n = 3 first, but write the profile part for all n ≥ 3 if this costs little.

## 2. Mechanism
Model: Δu = 0 (the zero-order term is negligible at the scale λ^{−1/2}), u = e^{Hφ} times oscillation, H large. Complex waves e^{HS}, ∇S·∇S = 0, S″(∇S)=0, whose modulus touches e^{Hφ} from below, exist at a point with a = ∇φ ≠ 0 exactly if
 **(J)** Hess φ(a,a) + |a|² Hess φ(v,v) > 0 for some unit vector v ⊥ a
(take ∇S = a + i|a|v). If (J) holds strictly on a compact set, a random sum of such waves has size e^{Hφ} everywhere, solves the equation up to O(H^{−D}) relative error, does not vanish together with its gradient, and becomes an exact solution after a C^k-small change of the metric. This is the method of the two manuscripts of Section 6.
In dimension 2 condition (J) says Δφ > 0. In dimension n ≥ 3 it allows more:
- **Islands.** φ may have compact sublevel components {φ < c}: near a wave that grows in the direction x₁ there can be a pocket where the envelope is lower than on its whole boundary. In the pocket I replace the wave by the single-signed function u = −e^{Hc} v₀, where v₀ > 0 is a positive solution of the full equation (it exists since the pocket is small). Then u < 0 in the whole pocket, apart from a boundary layer of thickness H^{−1+}.
- Repeating this on all scales the pockets fill the ball up to a set of relative volume λ^{−c}; a ball centred at a zero of f outside the pockets is the example.

## 3. Global profile and the interface between the parts
**Global profile.** On S^n ⊂ ℝ^{n+1} put r = |x₁+ix₂|, Σ = {r=0} (codimension 2), w_N = Re (x₁+ix₂)^N, λ = N(N+n−1), envelope N log r. Inside the tube {r<t} I use the envelope N F(r) with
 F(r) = log t + (κ₁/ε₁)((r/t)^{ε₁} − 1), 0 < κ₁, ε₁ < 1.
Then F ≥ log r for r ≤ t and F ≤ log r for r ≥ t near t (so w_N takes over outside), and F″+F′/r = κ₁ε₁ t^{−ε₁} r^{ε₁−2} > 0: the strict form of (J) holds in the plane normal to Σ with a relative margin ε₁, for all 0<r<t, also for metrics that are C²-close to the round one. For the full equation (J) reads Hess φ(a,a)+(1+|a|²)Hess φ(v,v) > 0; here |a| = F′ ≥ κ₁/t is large.
At the scale 1/N at a point x_* ∈ Σ, in coordinates y = N exp^{−1}(x) = (y′,y″), y′ ∈ ℝ², the envelope is const + H|y′|^{ε₁}, H ≈ N^{1−ε₁} κ₁/(ε₁t^{ε₁}). The first island is the tube {|y′|<r₀} along Σ (r₀ a small constant), where u = −e^{Hc}v₀, v₀>0.
**Stratified profile (output of Part I, input of Part II).** Let Q₀ = {r₀ < |y′| < 1, |y″| < 1} (or finitely many cubes that cover {r₀<|y′|<1/2, |y″|<1/2} up to a small set). For every τ ∈ (0,1) there are, with constants independent of τ:
 (a) finitely many disjoint compact sets I_i ⊂ Q₀ (islands) of diameter ≤ r₀ with smooth boundary, levels c_i, and finitely many disjoint small closed balls or ellipsoids E_k (saddle sets); Ω = Q₀ minus their union;
 (b) a function φ, smooth in Ω and in a neighbourhood of ∂I_i and ∂E_k, equal to |y′|^{ε₁} near ∂Q₀; a scale function ρ on Ω, τ ≤ ρ ≤ 1, |ρ(x)−ρ(y)| ≤ |x−y|/10; A = |∇φ| satisfies τ^{1/100} ≤ A ≤ τ^{−1/100} away from the saddle sets, and A ≥ τ² everywhere in Ω;
 (c) |∇^kφ| ≤ C_k A ρ^{1−k} on Ω for all k, and (J) with margin: Hess φ(ν,ν)+Hess φ(v,v) ≥ c₀A/ρ for some unit v ⊥ ν = ∇φ/A, at every point of Ω;
 (d) ∂I_i is a component of the level set {φ=c_i}, φ > c_i just outside, φ < c_i just inside, and (b), (c) hold in the c₀ρ-neighbourhood of ∂I_i;
 (e) near E_k = E(p_k): φ has a nondegenerate critical point p_k of index 1, φ = φ(p_k) + ½q_k(x−p_k) + higher order terms, eigenvalues −A₂ < 0 < A₃ ≤ … ≤ A₁ with A₁ > A₂ (all comparable, relative gap ≥ c₀), the radius of E_k is ≥ τ;
 (f) the volume of Ω ∪ ⋃E_k inside {|y′|<1/2, |y″|<1/2} is at most C τ^{c}.
The finite version (Theorem A) is: τ fixed, volume in (f) < ε.
**At a saddle** use the exact harmonic function u_c = Re exp(iθ + H(c + ½A(z₂+iz₁)²)), z₁ the direction of −A₂, z₂ that of A₁, A₂ < A < A₁: its envelope is φ_c = c + ½A(z₂²−z₁²) with c = φ(p)+δ₀, and φ − φ_c = ½(A−A₂)z₁² + ½(A₁−A)z₂² + ½ΣA_jz_j² − δ₀ is negative near p and positive outside an ellipsoid of size √δ₀; for θ = 0 the function does not vanish together with its gradient.
Part II needs H τ^{C} ≥ H^{1/2}, so τ = N^{−b} with a small b, and (f) gives N^{−bc}.

## 4. Part I: plan (constructor A)
**One step.** Unit cube, φ ≈ affine with ∇φ ≈ e₁ (after scaling), |Hess φ| ≤ h₀ (small), an old direction ξ₀ = e₃ ⊥ e₁ with φ_νν+φ_ξ₀ξ₀ ≥ β. Quality κ = β/h₀ ≤ 1. Take the ridge normal e₂ ⊥ e₁, e₃ and add p with ridges x₂ ∈ wℤ, where p = 0:
 p = −½C₁x₂(w−x₂) − 2πΣ_j m_j(x″) G(x₁−x_1^{(j)}, x₂) for 0<x₂<w (and the same in the other strips), G the Green function of the strip, poles at the centres (jw, w/2), spacing w, x″ = (x₃,…,x_n), m_j ≤ m a one-peaked bump of length R′ ≥ 10w in x″.
 - *Cells.* With v the unit vector in the (x₁,x₂)-plane orthogonal to ν the sum in (J) is Δ₂φ plus small terms from the x″-dependence, so it is ≥ C₁−2h₀−small > 0 for C₁ = 10h₀. The slope a at the ridges is about πm/w + C₁w/2; take C₁w ≤ 0.1a. So the new quality in the cells is an absolute constant κ_*.
 - *Ridges.* The concave corner is smoothed on the width σw, σ ~ a. There I use the old direction e₃: one needs βw ≥ C(aσ + a² + a³/σ), that is w = Ca²/β; with a ≤ cκ this is ≤ cκ. The new quality on the ridge zone is ≥ cκ², its volume fraction ≤ Cκ.
   (Quick numerical check of one step, w = 1, a ≈ 0.1, σ = 0.05: the sum is positive for β = 0.05 and fails near the ridge for β = 0.02, as the formula predicts.)
 - *Switching on.* First the uniform part, −½χC₁x₂(w−x₂) with a cut-off χ on the scale 1: there the old direction works everywhere (the terms are C₁³w²/σ-small). Then the poles, only where χ = 1; far from the poles the Green function decays like e^{−πd/w} and can be cut off.
 - *Islands.* Near a pole φ has in each plane x″ = const a saddle at distance ≈ m below the pole. The saddle value −m+m log(m/w)+… is smallest at the peak of m_j, so the 3-dimensional critical point has index 1 and the component of {φ<c} at the pole (c a little below the saddle value) is compact, with volume fraction ≥ c a². Replace the point mass by a radial mass distribution with M(s) = m(s/w)^{ε₂} so that the condition holds with a constant relative margin near the pole and up to the tips of the island.
 - *New Whitney cubes.* Cover the rest by cubes of size ≤ small constant times the local scale (distance to islands, critical points, ridges, the boundary of the unit cube), and repeat with the new directions. The constants C_k in (c) do not grow, since the new second and higher derivatives dominate at the new scale. Near a critical point the condition is invariant under scaling; the cubes shrink towards it down to the scale τ.
**Iteration.** Potential V = Σ (volume)·κ^{−ε} (κ replaced by min(κ,κ_*)). One step: cells get κ_*, the ridge zone (fraction ≤ Cκ) gets cκ², islands disappear (fraction ≥ cκ²). For ε small V contracts by a fixed factor 1−c₃ (for κ<κ_*/2 the gain comes from the cells, for κ ≈ κ_* from the islands; the loss is Cκ·ε·log(1/κ)·κ^{−ε}). The same with a factor ρ^{−ε′} controls the set where the scale has dropped below τ: E ρ_J^{−ε′} ≤ C^J. After J = c₄ log(1/τ) steps the volume that is not in islands is ≤ τ^c, and A changed by at most τ^{±1/100}.
**To do.** A complete proof of (a)–(f): first with a fixed number of steps, then uniformly in τ. Prove the one-step lemma as a separate statement with explicit dependence of the constants. A clean alternative that shortens the proof is welcome (for example another function p, or ridges replaced by something with a constant quality).

## 5. Part II: plan (constructor B)
Input: Section 3 with τ = N^{−b} (first with τ fixed). Output: Theorem B (first Theorem A).
1. *Setting.* Fix a neighbourhood of the round metric g_* in C^∞; all metrics g considered are equal to g_* for r ≥ R₀ and C²-close to it. For fixed g and N → ∞ the metric N²exp^*g near x_* ∈ Σ converges to the Euclidean one with all derivatives, at the rate N^{−2} (compare with the margin c₀A/ρ: τ = N^{−b} with b small is enough).
2. *Packets.* At every point z of the region where the envelope is used (tube 1/N ≲ r < t+ outside the stratified profile, and Ω inside it) take a complex wave e^{HS}V with |e^{HS}| ≤ e^{Hφ}, tangent at z, of width (ρ/(HA))^{1/2} ≪ ρ, with residual O(N^{−D}) relative to e^{Hφ}. Finitely many Taylor terms of S and V suffice. In the tube the local scale is ρ ~ r, the number of oscillations per scale is N F′(r) r ≥ cN^{1−ε₁}.
3. *Sum.* u = w_N·(cut-off) + Gaussian random combination of packets on a net + island functions −e^{Hc_i}v_i χ_i + saddle functions u_{c,k}χ_k. The cut-off χ_i lives where φ > c_i+δ′, so its error is negligible against the wave; the packets are cut off inside I_i where φ < c_i−δ′. v_i > 0: positive solution of the complete equation in a neighbourhood of I_i (small diameter, or a thin tube around Σ for the first island).
4. *No common zeros.* With W = the maximum of the envelopes used at a point: |u| + |∇u|/(local frequency) ≥ N^{−B}W with positive probability, B independent of D (small-ball estimate for Gaussian vectors; a deterministic shift does not hurt).
5. *Sign.* On I_i outside the layer {φ > c_i − (B′ log N)/H} one has u < 0. The layers have total volume ≤ N^{−1+ε₁}τ^{−C}. So {u>0} has relative volume ≤ Cτ^c + N^{−1/2} in the ball D of radius ~1/(4N) centred at a zero of u with |y′| slightly larger than r₀; D is contained in {|y′|<1/2, |y″|<1/2}.
6. *Exact eigenfunction.* From 4 and the residual O(N^{−D}): there is a metric g′ with ‖g′−g‖_{C^k} ≤ N^{−D/2}, g′ = g where w_N is exact, and a positive smooth factor v, close to 1, such that vu is an exact eigenfunction for g′ (signs are kept).
7. *One metric for infinitely many λ_j.* Make the eigenvalue simple by a further small change of the metric, then the property "Vol({f>0}∩D)<λ^{−c}Vol(D), D centred at a transversal zero of f" is stable under small smooth changes. Iterate with N_{j+1} ≫ N_j and take the limit.

## 6. Sources (local copies, pdf and txt, in /home/ubuntu/work/n084/)
- **[A1]** "Smooth counterexamples to Yau's nodal upper bound in dimensions three and four", 23 September 2026, DOI 10.83295/duty-da3s. Profiles on S³: Section 2, Prop. 2.2, 2.6; phase Hessians and packets: Lemmas 3.1, 3.2; no common zeros: Lemma 3.4; exact metric: Lemmas 4.1–4.3, Prop. 4.4; simplicity: Lemma 5.1, Prop. 5.2; persistence and one metric: Lemma 6.1, Prop. 6.2.
- **[A2]** "Power-law violations of Yau's nodal upper bound", 23 September 2026, DOI 10.83295/pfjx-26d3. Many scales, log k generations: Section 3; packets uniformly in the scales: Lemma 4.1, 4.2, Prop. 4.3, Lemma 4.4; quantitative jets: Lemma 5.1, 5.2; correction: 5.3–5.5.
- Two checks of these manuscripts by this project (both VALID, lemma by lemma): `catalog/recheck/deep_check_N086_A.md`, `deep_check_N086_B3.md`.
Credit both manuscripts for the method (envelopes with the strict Hessian inequality, Gaussian sums of packets, exact correction of the metric). New here: islands, saddles, the iteration that exhausts the volume, and the conclusion about signs. Do not name companies or products; name the manuscripts by title and DOI. A lemma that is quoted must be quoted with its exact hypotheses, and it must apply in dimension n; otherwise prove it. A self-contained proof is preferred.

## 7. Rules and times
- `targets/NINETEENTH_PASS_BRIEF.md` (files, report format) and `targets/ROLES.md` (role "Constructor"). Theory first, minimal numerics (the machine is loaded): at most one core.
- Save a skeleton within 30 minutes; write in pieces below 6,000 characters; save after each piece.
- Finite version complete: 02:00 PT, Wednesday 30 December. Power version: 10:00 PT, Wednesday 30 December. Final message then (or earlier).
- At the end also `blind_statements_A.md` / `blind_statements_B.md`: Setting and Claims only, self-contained, without hints about the proof.
- If a step of the plan is wrong, say so at once at the top of your file, and repair it or give the obstruction. The plan above is a heuristic of 29 December and has not been checked by anybody.
