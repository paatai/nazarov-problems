Curated by Paata Ivanisvili

# N096, variance text: hostile audit

**Started 29 December 2026, 23:05 PT; this version 23:16 PT.** Text: older_texts/n096_variance_text.md, md5 64a87a1786a50cd61ddd936d2e2e2f13. One automated reader. No other report on this text was read.

## Verdicts

| Statement | Verdict |
|---|---|
| Theorem 1 (four-arm probability at a zero saddle ≤ CR^{−a}; sphere and plane wave) | VALID WITH FIXES: the repairs R1–R5 of the text are necessary and correct; F1, F2 below close the two points that the text calls "not written out" |
| Theorem 2 (Var N(f_n) ≥ cn^{1+κ}; Var N(R;F) ≥ cR^{1+κ}) | VALID, given Theorem 1 (with R4(γ),(δ),(ε), R5) |
| Theorem 3 (Var N(f_n) ≥ c_εn^{2−ε}/max_L Lπ₄(L)) | VALID, no use of Theorem 1; one sentence missing (F3) |
| Remark "without a rate" (Var N(f_n)/n → ∞ from π₄ → 0 alone) | VALID in outline; not needed |
| "What remains open", last sentence | sketch, not checked, must not go on a sheet |

**Is it stronger than the sheet?** Yes. Sheet N096, Theorem 1, and sheet N225, (11), have the exponent 1; the new exponent is 1+κ with some κ > 0 that is not explicit and very small (κ < a/5, a < c₀/8, c₀ the constant of N091 (2)). The first paragraph of the text says this correctly. It does not reach the conjectured order n^{2−o(1)}, and it says nothing on regular ensembles.

**Novelty.** Not found elsewhere (search of today; arXiv has only n^σ, Nazarov–Sodin 2020). Theorem 1 is a quantitative version of the theorem of B. Chen (public text, 26 December 2026): he has no rate, no variance bound, no sphere. New are the splitting f = αu+δv, which makes his proof shorter, the use of the arc bound of N091, and Theorems 2, 3 with the identity (I).

## Fixes (complete text)

**F1 (two close points on the sphere; for (U2), (U3), R1, R4(δ)).** The densities h^{−5} and h^{−8} are computed in the plane. Add: "For the sphere use geodesic normal coordinates of the scaled sphere at the first point. The divided differences are integrals of derivatives of f along the segment, for instance [f₁(y)−f₁(x)−hf₁₁(x)]/h² = ∫₀¹(1−t)f₁₁₁(x+the₁)dt. So their covariance matrix is an integral of derivatives of order ≤ 8 of the covariance kernel, and it converges, uniformly for 0 ≤ h ≤ 1, to the matrix of the plane wave, as the kernels converge in C^8 on compact sets. The matrix of the plane wave depends continuously on h ∈ [0,1] and is invertible for every h: for h > 0 because jets at different points are independent, for h = 0 because 1, cos, sin, cos², cos·sin, cos³, cos²·sin, cos⁴ are independent on the circle. So for n ≥ n₀ it is uniformly invertible. For n < n₀ Theorem 1 is trivial, since R ≤ κ₀n₀."

**F2 (integration by parts with jumps, part 7).** Add: "Fix u ∈ 𝒰. ℋ has finite dimension. On {θ̃ > 0} the function F_p^J is locally constant outside the hypersurfaces {s_y = 0}, y ∈ S, and the set T of all v for which f restricted to ∂D_R has a double zero. Ds_y = P_{y} ≠ 0, so the first ones are smooth. T is the union over z ∈ ∂D_R of affine spaces of codimension 2; it is a smooth hypersurface near every v for which there is only one such z and f″(z) ≠ 0, and the other points of T, like the intersections of two of the hypersurfaces, have codimension 2. So the Gauss–Green formula for piecewise smooth functions holds, and δ₀(s_y)|P_y| is the surface measure. There are no tangencies at ∂U°_{p′}, because on {θ > 0} the set {f = 0} crosses ∂U°_{p′} transversally in four points."

**F3 (Theorem 3).** Add: "If δn < 1, the claim is weaker than Var N(f_n) ≥ cn (sheet, Theorem 1). For the types that are not decided in B(x,κ₀n) use Step 4 with all q: C(π₄(κ₀n)δn)^{1/2} ≤ C(δ·max_L Lπ₄(L)/κ₀)^{1/2} = Cn^{−ε/2}. The q with D ≤ 1 cost Cδ at each of the O(log n) scales."

**F4 (arcs; shortens R2).** (7.3) of the file `blind_reconstruction_A.md` of N091 is E M_R² ≤ CR^{2−2c} for arcs on the sphere, 1 ≤ R ≤ κ₀n, proved and read twice. A nodal arc that crosses D_R∖D_{R/2} contains an arc of span R/2 that starts in D_R; so the mean number of crossing arcs is ≤ CR^{1−c} directly, and c₀ = c (not c/400). R2 is also correct.

**F5 (credit).** Add Hutchcroft, arXiv:1808.08940 (exploration of clusters; Chen names it as his source) and, for the identity (I), Beliaev–Muirhead–Rivera, arXiv:1811.08169 (covariance formulas with pivotal saddles). In a final text R1, R3, R4(α),(β) have to be merged into the proof: S is defined with 4Mδ, and θ controls v on D_{2R+1}.

## Steps checked

| Step | What I checked | Result |
|---|---|---|
| (I) | (H_{m−1}φ)′ = −H_mφ; Jacobian δP(x,q)det∇²f(x); double count of x, −x for n odd and even | correct |
| Step 2 | E Z² (pairs D^{1−m/2}, m ≥ 5; antipodal pairs, w_{−q} = −w_q for odd n); u(q(x))/δ = −g(x)+O(δ); g independent of f | correct; c₁ ≠ 0 |
| Step 3 | near points Cδ + Cδ∫D^{1/2}dD; far points: a = part of angular order ≤ C₀Y, E[H_{m−1}(a+b) given a] = θ^{m−1}H_{m−1}(a/θ); the Palm condition contains only orders ≤ 2 | correct: δY^{9/2}+δY^{1/2} |
| Step 4 | Wick expansion given the 2-jet of v at x; sums over q, q′ | correct: (π₄(Y)δn)^{1/2} |
| Steps 5, 6 | exponents; δn < 1; last scale | correct with F3 |
| Plane wave | jumps at the circle, components near it; type decided in B(x,Y) changes the count by ±1 | correct |
| Theorem 1, part 1 | (U2): R^{2.02}λ^{−2}·λ⁹; (U3): ∫h^{−2}(a+h)²·a·min(a,h³)dh ≤ Ca² | correct |
| Part 2 | which intervals are joined; k ≤ 1+number of crossing arcs | correct |
| Part 3 | colours: 4(0,½,¾)−(0,1,1) = (0,1,2); maximum over all sets T; relative entropy; log 2−H ≤ m² log 2 | correct (also 300 random graphs) |
| Part 6, (F1)–(F4) | rank-one formulas, own derivation | correct (also 1500 random matrices) |
| Part 7, (a)–(d) | all exponents; only the upper bound N ≤ Cc₂δR² is needed at the end | correct |
| Part 8, (i)–(iii) | conjugation by B; fraction = x/(1+x)³·min(d,G)/m², x = md | correct (random matrices) |
| R1 | order 2+2+4 = 8 of the divided differences; cost R^{−2.08+8ζ}; Palm density of A is A³dA | correct |

## The three points that decide the validity

1. **Independence in Step 2 and Part 5.** (f,g) is an orthogonal image of (u,v), so f and g are independent also under the Palm law of f at x. At a zero saddle u(x) = −δg(x). So "x comes from a near-critical saddle of u" is, up to o(1), an event of g alone, and it does not disturb the four-arm event of f. This is what makes the main terms c₁ and π₄(2R) appear with the right constant.
2. **Bias of the signs.** The proof needs E𝔇 ≪ N. For given Γ and all other signs, σ_p is moved by the field V_p; the change of the other near-critical values is ⟨P_y,V_p⟩, at most 1/R at s_y = 0. The cost is the divergence of V_p. Its worst term is the height term, and it is ≤ CQ only because the sum over p of ⟨P_y,h_p⟩² has the factor (1+m_yd_y)^{−2}. I derived it again; with S fixed by u no further terms appear.
3. **The arc bound.** k/N = R^{1−c₀}/R^{1−c₀/2} → 0 needs a power saving over the length bound R. It is a proved result of this project (N091), also on the sphere. Without it one gets only Chen's π₄ → 0.

## Conclusion

(1) *Question of the sheet.* Goal (b), a lower bound n^σ with a larger σ, is improved from σ = 1 to σ = 1+κ. The conjectured order n^{2+o(1)} stays open; Theorem 3 reduces its lower half to a four-arm exponent ≥ 1.
(2) *Novelty and credit.* See above. Before it goes on a sheet: one clean text in which the repairs are merged, and a blind reconstruction of Theorem 1; the proof is a patchwork of notes now, and Chen's text, on whose method it rests, is not refereed.
(3) *Not checked:* the proof of the arc bound itself (audited earlier), the sketches named above, no numerics on the statements.
