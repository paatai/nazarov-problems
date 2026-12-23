Curated by Paata Ivanisvili

# Hostile audit B — Theorem B⁺ of `blind_reconstruction_A.md`, Sections 1, 3, 4 (problem N165)

Audited file: `blind_reconstruction_A.md`, md5 4081885132ca66df2ba10932818ca40c. Audit started 23:28 PT, finished 23:49 PT, 21 December 2026.
Section 2 of that file (Theorem A) and Section 5 (a second proof with the exponent 1/4) are not part of this audit. Code: `code_audit_B/`.

## 0. Verdicts

| claim | verdict |
|---|---|
| Lemma 1.1 (Θ is almost transported) | **VALID** |
| 3.1–3.2 (symmetry class, stability for all times, ψ(O,t) ≥ 0.8) | **VALID** |
| Lemma 3.1 (winding identity), 3.4 (region B, (3.6)) | **VALID** |
| 3.5 (covering, crossings, separation, (3.7)) | **VALID** |
| Proposition 3.2; **Theorem B⁺ on 𝕋²**: G_𝕋(M) ≥ c(M/log M)^{1/2} for M ≥ M₀ | **VALID** |
| Proposition 4.1 (transfer to the plane); **Theorem B⁺ on ℝ²** | **VALID** |

No fix is required for the mathematics. Section 3 lists remarks for a written version, Section 4 the credits that are necessary.

## 1. Line-by-line check

**1.1, (1.2).** θ = κ^{−1}Θ(x,t/κ) multiplies every term by κ^{−2}. In (1.2) the three regions give (1/4π)·2πδ‖∇²f‖, (1/4π)·2·2πlog(1/δ)‖∇f‖ and (1/4π)·4·2π‖f‖: correct.

**Lemma 1.1.** ∂_tΘ_δ+u·∇Θ_δ = −κΛΘ_δ+∫φ_δ(z)(u(x)−u(x−z))·∇Θ(x−z)dz: correct. ‖∇u‖_{L⁴} ≤ C‖∇Θ‖_{L⁴} ≤ CG on 𝕋², Morrey with the exponent 1/2, so ‖r_δ‖_∞ ≤ CG²δ^{1/2}. ‖ΛΘ_δ‖_∞ ≤ C(G+G log(1/δ)+1) ≤ CG log(1/δ) because G ≥ 1, δ ≤ 1/2. The a priori bound G is used on all of [0,T]; in 3.6 this is exactly the second alternative. The logarithm comes from Λ acting on a Lipschitz function; δ = T^{−10} makes the other two terms negligible. Correct.

**Symmetry class.** {ψ∘R,Θ∘R} = det(R){ψ,Θ}∘R for affine isometries R. The three maps have determinants 1, 1, −1, which matches the signs in (S1)–(S3); invariance by uniqueness. (S3) gives mean 0, (S2) gives k₁ even, so |k| = 1 only for (0,±1), and (S1) leaves cos x₂. The datum satisfies (S1)–(S3). Correct.

**Stability.** I′ = −2κ⟨Θ,ΛΘ⟩, H′ = −2κ‖Θ‖² (⟨{ψ,Θ},ψ⟩ = ½∫{ψ²,Θ} = 0), so E′ = −2κ(2π)²Σ(|k|−1)|c_k|² ≤ 0: E is monotone also with dissipation, for all times. ½‖Θ^⊥‖² ≤ E(t) ≤ E(0) ≤ ‖Θ₀^⊥‖² ≤ ‖Θ₀−cos x₂‖² ≤ 4πρ (two slits of width ≤ 2ρ per period, ∫cos² = π). Correct.
*A(t):* A(0) ≥ 1−2ρ/π; H(t) ≤ 2π²A²+½‖Θ^⊥‖², H(t) ≥ 2π²A(0)²−4π²κt; hence A² ≥ 1−6ρ/π−2κt ≥ 0.804 for ρ, κt ≤ 1/20. A cannot change sign, since A² > 0 on the interval. |A| ≤ 1 from I(t) ≤ I(0) ≤ 2π². *ψ(O,t):* ‖Λ^{−1}Θ^⊥‖_∞ ≤ C‖Θ^⊥‖_{L⁴} ≤ Cρ^{1/4} by interpolation with ‖Θ^⊥‖_∞ ≤ 2. Correct; the constant does not depend on ρ or κ.

**Invariant strip, stagnation points.** ψ = 0 on x₂ = ±π/2 by (S3) (at −π/2 modulo 2π); O, P₁, P₂ are zeros of u by (S1), (S2). Correct.

**Winding identity.** sin(z/2) vanishes in the cylinder S only at O; g is 2π-periodic, α is defined modulo π (x₁ ↦ x₁+2π changes the sign of sin(z/2)), ∇α = ∇^⊥g is single valued; the index at O is 1 (α increases by 2π on a small circle), which is compatible with "modulo π". ∫_S∇ψ·∇g: the cylinder has no lateral boundary, ψ = 0 kills both boundary circles, the circle around O gives −2πψ(O,t) (g = log|x|+O(|x|²)). |∇g| ≤ C/|x| ∈ L^{3/2}, so Fubini is allowed. Sign checked with ψ = cos x₂. Correct.

**Region B.** |S| = 2π², |N_i| = (π−2ρ)², |B| ≤ 8πρ. 1/4+2/3+1/12 = 1, and |Φ_s(B)| = |B|. C₁ does not depend on ρ, so ρ can be fixed after C₁; v = ½ sin ρ is then absolute. 2π·0.8T−0.6πT = πT and |N₁∪N₂| ≤ 2π² give (3.6). Correct.

**Covering.** Re sin(z/2) = sin(x₁/2)cosh(x₂/2), so α ≡ π/2 (mod π) exactly on L, and α₀ ∈ (−π/2,π/2) is continuous on the simply connected set S∖(L∪{O}); α₀(P_i) = 0. X̂ is a covering with fibre ℤ, the disjoint union of the sheets E_m and the lines ℓ_m; the lifted flow is a homeomorphism, because O is fixed and trajectories from a neighbourhood of a point x ≠ O stay away from O on [0,T]. *Crossings:* N does not meet L∪{O}, so N̂_m ⊂ E_m is connected; its image contains (P,πm), since Δ_Tα(P) = 0, and a point with a ≤ π/2+πm−T/(2π). For 1 ≤ m ≤ T/(2π²) the value π/2 lies between. The images are disjoint, so the J points z_m ∈ L are distinct.
*Separation:* on the segment in ℓ_0 between ẑ_m and ẑ_{m′}, m < m′, the continuous function b = a∘Φ̂_T^{−1} goes from a value < π/2+πm to a value > −π/2+πm′ ≥ π/2+πm; where it equals π/2+πm the preimage lies in ℓ_m, i.e. over L, where Θ₀ = 0. This holds for *any* two of the points on the same half, in particular for neighbours in position. *Degenerate cases:* a point z_m at an end of L^± (x₂ = ±π/2) is impossible, since Θ = 0 there and Θ(z_m,T) ≥ 3v/2, and it would do no harm; the point O is never on the segments, because the halves are treated separately; the pigeonhole principle gives ≥ J/2 points on one half. Correct.
*(3.7):* each gap contributes ≥ 2v to the variation (the text uses v), the segment has length π/2, J ≥ T/(2π²)−1; (2v/π)(T/(4π²)−3/2) ≥ vT/(4π³) for T ≥ 12π². Correct.

**3.6, order of constants.** ρ → C₁, v → c₂ (small compared with v, κT²log T·10 = 10c₂) → T₁. κT ≤ 1/20 holds. In the first alternative sup‖∇Θ‖_∞ > T. ‖∇Θ₀‖_∞ ≤ C₀ absolute. *Every M:* T²log T = c₂M has a solution T ≥ T₁ for M ≥ M₀, ‖κ^{−1}Θ₀‖_∞ ≤ 1/κ = M, log T ≤ log M. Correct. (The datum is smooth, periodic, of mean 0, and the ratio is that of the definition of G.)

**Section 4.** *Step 1:* the equation for d and the H^N estimate are right (‖Θ(s)‖_{H^{N+1}} is finite for each fixed s; local uniformity, then compactness of [0,1]). *Step 2:* ∇χ_R = O(1/(|x|log R)) on R ≤ |x| ≤ R², so ‖∇χ_R‖_2² ≤ C/log R → 0: this cut-off makes the estimate work in L² without oscillation arguments. *Step 3:* the amplitude, not the solution, is cut off, which is necessary because the equation is nonlinear in the amplitude. |m(ξ+k)−m(k)| ≤ 2|ξ| for m = |ξ| and m = iξ^⊥/|ξ|, |k| ≥ 1; by Plancherel the error on each mode is ≤ 2‖∇g_k‖_2, and Σ(1+|k|)^{−4} < ∞. F = r₂·∇a+u[Θ]·r₃+r₁: checked. *Step 4:* the L² energy estimate uses only div u[θ^R] = 0, ⟨v,Λv⟩ ≥ 0, ‖u[v]‖_2 ≤ ‖v‖_2, ‖∇a‖_∞ ≤ C′. *Step 5:* a.e. convergence of functions with Lipschitz constants ≤ G_ℝ(M)(‖∇θ₀‖_∞+M‖∇χ_R‖_∞); B(0,10) contains a period cell. ‖χ_Rθ₀‖_∞ ≤ M, datum in C_c^∞. Correct.
Consequence (also correct): G_𝕋(M) ≤ G_ℝ(2M). So the upper bound e^{CM} on the torus follows directly from the published theorem on the plane.
(In Appendix B.7 of `audit_hostile_A.md` I had proved a similar lemma with a cut-off at scale R and L⁴ norms; the proof here is simpler.)

**Attempts to break the theorem.** (a) Does the stability need κt ≤ 1/20? Only the lower bound for A does; T ≪ 1/κ. (b) Is there a hidden use of a bound for ∇u in L^∞? No; the flow is smooth for each κ, and no quantitative bound for it is used. (c) Could most of the winding be carried by B near O, where |∇α| is unbounded? No: Hölder's inequality bounds it for every set of measure |B|. (d) Could Φ_T(N) wind without crossing L? No: a changes by more than π. (e) Consistency with Theorem A and with Appendix B of audit A (a power of M by another method): yes.

## 2. Numerics (evidence only; `code_audit_B/`, results in `output.txt`)

*Topological part* (`winding_flow.py`): two prescribed divergence-free flows in the symmetry class (not SQG solutions), T = 30 and 60, 4608 particles. A = number of alternations of Θ₀∘Φ_T^{−1} on {x₁ = 0} between ≥ 2v and 0, on each half (the same on both); the proof, applied with the computed J = ⌊−min_NΔ_Tα/π⌋, gives A ≥ J−2 on one half.

| flow | T | −∫_SΔ_Tα | 2π∫ψ(O,t)dt | J | J−2 | A |
|---|---|---|---|---|---|---|
| steady | 30 | 245.060 | 245.044 | 11 | 9 | 19 |
| steady | 60 | 490.088 | 490.088 | 23 | 21 | 37 |
| unsteady | 30 | 191.569 | 190.993 | 6 | 4 | 168 |
| unsteady | 60 | 383.999 | 382.449 | 9 | 7 | 316 |

The identity holds up to 0.4 % (quadrature with few particles near the singularity). The unsteady flow is chaotic, so there A only shows that the bound is not violated.

*Stability* (`sqg_sym.py`): critical SQG in the symmetry class, 192×384 points, slits of half-width 0.5, κ = 10^{−3}, t ≤ 40. At all 21 output times E = I−H decreases (2.172 → 0.457), ‖Θ^⊥‖² ≤ 2E (3.29 → 0.53, bound (3.3): 8.83), A(t) stays in [0.760, 0.782], ψ(O,t) in [0.478, 0.786].

*Not tested:* the growth of the gradient itself. The filaments are not resolved after t ≈ 4 on this grid, and up to t = 40 the lower bound (3.7) is trivial (T₀ = 12π²). The growth claim rests on the proof only. (The blind reader's runs, `code_blind_A/runs.txt`, go to t ≈ 12 and 14 and end when the grid is exhausted; they too test the identity and the stability, not (3.7).)

## 3. Remarks for a written version (optional)

1. In 3.5 say that the separation argument is applied to two points that are neighbours in position, not in the index m.
2. In (3.7) the variation is ≥ 2v per gap; harmless.
3. State in 3.4 that C₁ does not depend on ρ.
4. Mention that the exponent 1/2 is the natural limit of linear winding with viscosity κ (κT² ≲ 1); nothing suggests that it is the true growth of G.

## 4. Novelty and credits

*What is known.*
- **Critical equation:** no published lower bound for G. From the estimates in the proof of Guo–Luo (IMRN 2026, rnag108; β = 1, (3.28) with q = ∞ and (4.12)) one gets G → ∞ on both domains without a rate (F1 of audit A). The same follows by a limiting argument from the ill-posedness of the inviscid equation in W^{1,∞}: I.-J. Jeong, J. Kim, Anal. PDE 17 (2024), 133–170, Remark 4.3 (journal version). Neither paper states it. No text with a rate was found (searches of 21 December in audit A; the additional ones below).
  *Unrefereed claims.* L. Silvestre, *Formation of singularities for the surface quasi-geostrophic equation*, preliminary version, December 2026 (see N169), claims a finite-time singularity for the inviscid equation on 𝕋². If correct, it also gives G_𝕋 → ∞, without a rate: the text contains nothing on the dissipative equation and no rate of blow-up (text search for both, 23:48 PT).
- **Inviscid equation, linear growth of the gradient:** T. Drivas, T. Elgindi, I.-J. Jeong, *Twisting in Hamiltonian flows and perfect fluids*, Invent. Math. 238 (2024), 331–370, DOI 10.1007/s00222-024-01285-x, Theorem 3.10. In the correction appended to arXiv:2305.09582v3 (2 December 2026, not refereed) the authors say that some general statements of the published paper (Theorem 1.1 there) are false, and they give a new proof near sin x₂: Theorem A.8 (total winding around a point x* = −∫ψ(x*,t)dt + a boundary term) and Theorem A.9 (there are smooth data, L²-close to sin x₂, with blow-up or ‖∇ω(t)‖_{L¹} ≥ c₀t for all t ≥ 0).
  **The geometry of Section 3 is that of Theorem A.9**: a datum that vanishes near the two vertical lines and equals a positive constant on a curve enclosing almost half of the strip, symmetries that fix the points x* and the centres of the two halves, L² stability of the shear in the symmetry class, winding around x* computed from the stream function, intersections with a line through x* that alternate. A text on B⁺ must say this at the beginning. Section 3 does not depend on that proof: the identity on the cylinder has no boundary term, and the step from winding to alternating intersections, which is brief there, is complete here and gives a number.
- **Euler equation, the origin of the method:** N. S. Nadirashvili, Funct. Anal. Appl. 25 (1991), 220–221 (wandering solutions; the authors above write that their mechanism "is greatly influenced by the work of Nadirashvili"); H. Koch, Math. Ann. 323 (2002), 491–523; A. Morgulis, A. Shnirelman, V. Yudovich, Comm. Partial Differential Equations 33 (2008), 943–968 (loss of smoothness near stable flows); V. I. Yudovich, Chaos 10 (2000), 705–719. (The name is Morgulis, not Margulis.) S. A. Denisov, Discrete Contin. Dyn. Syst. 23 (2009), 755–764 (superlinear growth for Euler).
- **Stable shear and two quadratic invariants for SQG:** A. Kiselev, F. Nazarov, *A simple energy pump for the surface quasi-geostrophic equation*, Abel Symposia 7 (2012), 175–179 (large finite growth of H^s norms, s ≥ 11). S. He, A. Kiselev, Duke Math. J. 170 (2021), 1027–1041 (sup_{t≤T}‖∇²ω‖_∞ ≥ e^{γT}, inviscid).

*What is new, as far as I can tell:* the lower bound c(M/log M)^{1/2} for the critical equation (hence that G grows at least like a power of M), on both domains; the use of the winding mechanism in the presence of dissipation: monotonicity of I−H, Lemma 1.1, the choice κT²log T ≪ 1; Proposition 4.1 in this form. *Additional searches (21 December, 23:41–23:44 PT):* arXiv, abstracts containing "quasi-geostrophic" (672 papers) or "SQG" together with: growth; gradient and growth; gradient and lower bound; dissipative and growth; critical and sharp; vanishing viscosity; shear; modulus of continuity (between 0 and 12 papers each; titles read). None states a lower bound for the growth of the gradient with critical dissipation. Bibliographic data of all works named here checked with their DOI. Read in the original: arXiv:2305.09582v3 (Section 3.3.3, Appendix A), arXiv:1106.4591, arXiv:1903.07485. I did not read the papers of Nadirashvili, Koch, Morgulis–Shnirelman–Yudovich, Yudovich and Denisov; what is said about them is taken from the texts that cite them.

*Upper bound (known):* C. Miao, L. Xue, J. Differential Equations 252 (2012), 792–818, Theorem 1.1 with α = 1, on ℝ²; on 𝕋² from Section 3 of M. Dabkowski, A. Kiselev, L. Silvestre, V. Vicol, Anal. PDE 7 (2014), 43–72, with m(r) = c/r, or from the plane by Proposition 4.1.

## 5. Wording accepted for the sheet

> **Theorem.** There are absolute constants c, C, M₀ > 0 such that for all M ≥ M₀, on 𝕋² and on ℝ²,
>  c(M/log M)^{1/2} ≤ G(M) ≤ C e^{CM}.
> The upper bound is known: Miao–Xue (2012), Theorem 1.1 with α = 1, on ℝ²; on 𝕋² it follows from Dabkowski–Kiselev–Silvestre–Vicol (2014), Section 3, or from the plane, since G_𝕋(M) ≤ G_ℝ(2M). So the double exponential in (1.2) is not sharp. The lower bound is new as far as we can tell; so G grows at least like M^a for every a < 1/2. The proof makes the winding mechanism of Drivas, Elgindi and Jeong for the inviscid equation (which goes back to Nadirashvili for the Euler equations) quantitative in the presence of critical dissipation. That G is unbounded, without a rate, also follows from the estimates of Guo and Luo (2026).
> *Open:* the true growth of G(M); in particular, whether G(M) is bounded by a power of M.

The earlier statements on the sheet (G(M) > 1 for M > 32/3 with an explicit rate; G(M) = 1 for small M) stay; the conditional statement "G_𝕋(M) → ∞" is contained in the theorem and should be removed.
