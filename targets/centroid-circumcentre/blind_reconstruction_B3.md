Curated by Paata Ivanisvili

# Blind reconstruction B3: centroid and circumcentre, all convex bodies (Theorem 10 of `blind_statements_A3.md`)

Tuesday 22 December 2026. First version 09:47 PT (reduction only). Proof for d = 3 complete 10:19 PT. Final version: see the last line.

**Level 1.** Opened in this folder: `blind_statements_A3.md` (md5 3ee21e0bba592671a0ebd35cb7a62baf) and `blind_statements_A.md` (md5 6db7d333b80d4f7e52764ce3dd5b26fb), nothing else. The hints file was not opened (I looked once at its date). `blind_statements_A2.md` was not opened; Theorem 7 is not used.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| **d = 3:** \|g(K)−o(K)\| < c_3 R(K) for every convex body K ⊂ ℝ³ | **VALID.** Own complete proof, computer-assisted (interval arithmetic). Black box: Theorem 3 of `blind_statements_A.md`, only for contact points in a plane through o orthogonal to g−o. |
| **d ≥ 4:** the same with c_d | **NOT RECONSTRUCTED.** The reduction (Section 2) holds for every d. The exact field is constructed for d = 3 only. No sign of a counterexample. |
| c_d cannot be lowered | not reconstructed here; it is Theorem 3 of `blind_statements_A.md` |

No correction to the statement.

**Route.** S = Σλ_j p_j⊗p_j maps the ball into conv P. This turns the claim for all K, all P and all g−o into one pointwise matrix inequality for a vector field on a half disc, in which only the number α = Σλ_j⟨p_j,v⟩² enters. For d = 3 there are two explicit piecewise polynomial fields, one for α ≤ 3/25 (exactly sharp at α = 0) and one for α ≥ 3/25.

## 2. Reduction (every d ≥ 2)

R = 1, o = 0, B = B(0,1), H = v^⊥. For a unit vector v write t = ⟨x,v⟩, x = tv + ρu, u ∈ H, |u| = 1, ρ ≥ 0. Let 0 < γ < d/(d+1), h = (d+1)γ/d. Let P = {p_1,…,p_m} ⊂ K∩∂B, λ_j > 0, Σλ_j = 1, Σλ_jp_j = 0 (such P exist), and
 S = Σλ_j p_j⊗p_j, α = ⟨v,Sv⟩ = Σλ_j⟨p_j,v⟩² ∈ [0,1]. So S ≥ 0 and tr S = 1.

**Lemma 1.** Sξ ∈ conv P for |ξ| ≤ 1.
*Proof.* The numbers λ_j(1+⟨ξ,p_j⟩) are ≥ 0 with sum 1, and Σλ_j(1+⟨ξ,p_j⟩)p_j = Sξ. ∎

**Proposition 2.** Let ψ: B → ℝ^d be Lipschitz, η = (d−1)ψ + (x·∇)ψ, 𝒩 = Sym Dψ + ((h−t)/(d+1)) I, ν = tr(S𝒩). If |η| ≤ ν − ε almost everywhere in B with a constant ε ≥ 0, then ∫_K(t−γ)dx ≤ −dε|K|, that is, ⟨g(K),v⟩ ≤ γ − dε.
*Proof.* Let W = Sη − (ν−ε)x. Since ∂_iη_j = (d + x·∇)∂_iψ_j as distributions, div(Sη) = (d + x·∇)tr(S Dψ). Moreover div(νx) = (d + x·∇)ν = (d + x·∇)tr(S Dψ) + γ − t. So div W = t − γ + dε. Where ν > ε, W = (ν−ε)(y−x) with y = Sη/(ν−ε) ∈ conv P ⊂ K by Lemma 1; elsewhere W = 0. Let j be the gauge of K with respect to an interior point and χ = min(1,(1−j)/δ) on K. In the layer 1−δ < j < 1 convexity gives ⟨∇j(x),y−x⟩ ≤ j(y)−j(x) ≤ δ, so ⟨∇χ,W⟩ ≥ −‖ν‖_∞. The layer has measure O(δ), and χ vanishes on ∂K, so ∫χ(t−γ+dε)dx = −∫⟨∇χ,W⟩dx ≤ O(δ). Let δ → 0. ∎

**Corollary 3.** Let α₁ ∈ (0,1). Suppose that for almost every x ∈ B there is β = β(x) ≥ 0 with
 (A) 𝒩 + β(v⊗v − α₁I) ≥ |η| I, respectively (B) 𝒩 − β(v⊗v − α₁I) ≥ |η| I.
Then ν ≥ |η| for all S with α ≤ α₁, respectively α ≥ α₁.
*Proof.* Take the trace with S; tr(S(v⊗v−α₁I)) = α − α₁. ∎

The field does not depend on K, P or S. For ψ = ψ₁(ρ,t)u + ψ₂(ρ,t)v the matrix 𝒩 has in the basis u, v, u^⊥ the entries
 𝒩_uu = ∂_ρψ₁ + (h−t)/(d+1), 𝒩_vv = ∂_tψ₂ + (h−t)/(d+1), 𝒩_uv = ½(∂_tψ₁+∂_ρψ₂), 𝒩_⊥ = ψ₁/ρ + (h−t)/(d+1),
and η = η₁u + η₂v. So (A) and (B) are inequalities on the half disc D = {ρ ≥ 0, ρ²+t² ≤ 1}. I write y for ρ.

## 3. The number h and the tight curve (d = 3)

γ = c_3, h = 4c_3/3 = 0.79611…, cos φ_c = h, ϱ = sin φ_c, m = (1−ϱ)/h, so that (1−mh)² + h² = 1.

**Lemma 4.** The equation for c_3 is equivalent to ∫_0^{φ_c} cos φ(cos φ−h)dφ = h³/6.
*Proof.* Put J = ∫_h^1 t²(1−t²)^{−1/2}dt. Integration by parts gives ∫_h^1 t²√(1−t²)dt = (J−h³ϱ)/4, and ∫_h^1 t√(1−t²)dt = ϱ³/3. So the equation ∫_h^1(t−3h/4)t√(1−t²)dt = h³/24 reads J − h³ϱ − hϱ³ = h³/6, that is, J − hϱ = h³/6. ∎

For α = 0 the inequality cannot be strict everywhere, because c_3 is sharp. It is tight on Γ = the arc {r = 1, 0 ≤ φ ≤ φ_c} (φ the angle with v) and the chord {y + mt = 1, 0 ≤ t ≤ h} from (ϱ,h) to the contact point (1,0). There the field must have the following values and first derivatives, and the fields below have them:
- on the chord ψ₁ = h/8 − t/12, ∂_yψ₁ = 0, ψ₂ = −1/24, ∂_yψ₂ = 1/12, ∂_tψ₂ = m/12; hence 𝒩_uu = |η| = (h−t)/4, 𝒩_uv = 0, 𝒩_vv − |η| = m/12 > 0;
- on the arc ψ_i = Ψ_i(φ), ∂_rψ_i = −2ψ_i; hence η = 0, 𝒩_uu = 𝒩_uv = 0. Here
 Ψ₁ = (φ/2 + sin φ cos φ/2 − h sin φ)/(4cos²φ), Ψ₂ = (C₀ + φ tan φ/4 − h/(2cos φ) + sin²φ/8 + h cos φ/4)/cos²φ, with Ψ₂(φ_c) = −1/24; by Lemma 4, Ψ₁(φ_c) = h/24.

## 4. Certificate A: the field for 0 ≤ α ≤ α₁ = 3/25

The coefficients of the polynomials a, b (degrees 5, 4), a_I, b_I (4, 3) and l₁, l₂ (3, 3) are in `code_blind_B3/certA.json` (the doubles nearest to the printed decimals; `al1`, `be1`, `alI`, `beI`, `L1`, `L2`). b₀ = −1/8 − b(1,1).

- **t ≥ 0, φ ≥ φ_c.** s = y + mt, θ = t/(hs) ∈ [0,1]:
 ψ₁ = (h/8 − t/12)(3s²−2s³) + s(1−s)²a(s,θ), ψ₂ = −1/8 + s/12 + (1−s)²(b₀ + s b(s,θ)).
- **φ ≤ φ_c.** r = |x|, z = φ/φ_c, E = 5r²−4r³, Q₀ = (1−r)²(1+2r):
 ψ₁ = Ψ₁(φ)E + r(1−r)²[z(a(r,1) + hr/6) + (1−z²)z a_I(r,z²)],
 ψ₂ = Ψ₂(φ)E + (b₀−1/8)Q₀ + r(1−r)²[z²(b(r,1) − 2b₀ + 1/12) + (1−z²)b_I(r,z²)].
- **t ≤ 0.** ψ₁ = ψ₁(y,0) + ty[(1−y−t)l₁(y,t) − 1/12], ψ₂ = ψ₂(y,0) + t l₂(y,t).

The three formulas agree on the common boundaries (φ = φ_c, where θ = 1, s = r; and t = 0). In each region ψ is C¹ with bounded gradient, and ψ₁ = O(ρ) at the axis. So ψ is Lipschitz on B.

**Proposition 5.** For this field (A) holds in D with α₁ = 3/25. Off Γ it holds strictly for a suitable β. On Γ, 𝒩_vv > |η|.

*Exact zero factors.* The inequality degenerates only on Γ, and the degenerate factors can be divided out. With η = η₁u + η₂v:
- t ≥ 0, φ ≥ φ_c, δ = 1−s: 𝒩_uu − η₁ = δ²c, 𝒩_uv = δn, η₂ = δz with polynomials c, n, z in (s,θ). So (A) follows if there are τ, β' ≥ 0 with τ(2η₁+δ²τ) ≥ z², X = c − τ − α₁β' > 0, Y = 𝒩_vv − η₁ − δ²τ + (1−α₁)δ²β' > 0, XY > n², 𝒩_⊥ − η₁ − δ²τ − α₁δ²β' > 0. (Then η₁+δ²τ ≥ |η|, and β = δ²β'.) At the corner (ϱ,h), η₁ and z vanish; there I use the charts δ = λμ and μ = λδ, μ = 1−θ, and divide the first inequality by μ (by δ).
- φ ≤ φ_c, δ = 1−r: 𝒩_uu, 𝒩_uv and η are divisible by δ. The conditions are τ ≥ |η|/δ, X = 𝒩_uu/δ − τ − α₁β' > 0, Y = 𝒩_vv − δτ + (1−α₁)δβ' > 0, XY > δ(𝒩_uv/δ)², and 𝒩_⊥/δ − τ − α₁β' > 0. For the last one: 𝒩_⊥ = (E/r)Λ + δ(polynomial expression), Λ = Ψ₁/sin φ + (h−cos φ)/4.
 *Lemma 6: Λ ≥ 0 on [0,φ_c].* Let λ = Λ sin φ. Then λ(0) = 0 and λ' = (cos φ−h)sin²φ/(4cos φ) + sin²φ/4 + 2tan φ Ψ₁ ≥ 0, since Ψ₁ ≥ 0. ∎
- t ≤ 0: tight only at (1,0). There 𝒩_uu − η₁ is a form of degree 2, and 𝒩_uv, η₂ are forms of degree 1, in δ = 1−y and μ = −t with polynomial coefficients. Charts δ = λμ, μ = λδ.

*Verification.* `verify_A.py` covers the eight charts by boxes; a box that fails is divided into four (337,188 boxes tested in all, depth at most 9). In every box an affine τ and a constant β' are chosen in floating point (any choice is allowed), and the strict inequalities are proved with interval arithmetic: outward rounding after every operation, mean value form in both variables, h enclosed by a sign change in arb with 100 bits (width 4·10⁻¹⁵), Ψ₁, Ψ₂ and their derivatives enclosed in arb. Boxes outside the ball are discarded only if this is certified. Result: ALL VERIFIED. The lens between chord and arc lies in its chart because λ ≤ hm(1+m²) = 0.49198 < 1/2.

*Check of the algebra.* `check_formulas.py` codes ψ from the definition above in 40-digit arithmetic, differentiates it numerically in (y,t) and compares with the divided quantities in all charts: differences below 5·10⁻¹⁵; continuity at the interfaces below 10⁻⁴¹; the identities on Γ below 10⁻²⁴.

## 5. Certificate B: the field for α ≥ α₁ = 3/25

Here there is room. η₁ and η₂ are polynomials of degree 5 (21 coefficients, `certB.json`); ψ is obtained by dividing the homogeneous part of degree n by n+2.

**Proposition 7.** With γ = c_3 and α₁ = 3/25 this field satisfies (B) in D, strictly, for a suitable β ≥ 0.
*Verification.* `verify_B.py`, same interval code, 10,524 boxes tested: ALL VERIFIED.

## 6. Proof of Theorem 10 for d = 3

Let K ⊂ ℝ³ be a convex body, o = 0, R = 1, g = g(K) ≠ 0, v = g/|g|. Choose P and λ as in Section 2.

*α = 0.* Then ⟨p_j,v⟩ = 0 for all j, and Theorem 3 of `blind_statements_A.md` with σ = 0 gives |g| = ⟨g,v⟩ < c_3 (strict, since d ≥ 3).

*0 < α ≤ 3/25.* Take field A. The function f = tr(S𝒩) − |η| is continuous on each of the compact charts (in the coordinates (s,θ), (r,φ), (y,t) and the direction u). It is positive: off Γ the matrix 𝒩 + β(v⊗v−α₁I) − |η|I is positive definite, and f ≥ its trace with S. On Γ, 𝒩_uv = 0, 𝒩_uu = |η|, 𝒩_⊥ ≥ |η|, so f ≥ α(𝒩_vv−|η|) > 0. Hence f ≥ ε for some ε > 0 (it may depend on S), and Proposition 2 gives |g| = ⟨g,v⟩ ≤ c_3 − 3ε < c_3.

*α ≥ 3/25.* The same with field B. ∎

## 7. Remarks

1. *Where the sharp constant enters.* The data on Γ in Section 3 are forced by α = 0, so field A is exact there. For α > 0 the second-order terms decide. On the chord let 2A = ∂²_yψ₁ ≤ 0. The necessary condition for one field and all small α is a Riccati inequality for A. It has a solution with factor 1.8 to spare for d = 3.
2. *Why two fields.* One field for all α gives, numerically, only 0.59715 for d = 3 (degree 11).
3. *d ≥ 4.* The method applies, but a field that is independent of α cannot be exact. By (1) the value a = −A at the corner has to be at least 0.100 for d = 4, whereas the inequality for α = 0 forces a ≤ hϱ/(2(d+1)(1−ϱ)) = 0.089 (for d = 3: 0.130 and 0.1525). These numbers are floating point. So one needs a field that is affine in α near α = 0. I have not constructed it. Numerically, one polynomial field of degree 11 gives 0.68997 for d = 4 (c_4 = 0.68964).
4. *Not used:* Theorem 7 (diam K = 2R). In the two-point case P = {±q} I computed the optimal constant as a function of a = ⟨q,v⟩ in floating point: about c_d − Ca² with C = 0.112, 0.107, 0.100 for d = 3, 4, 5, always below c_d.

## 8. Tests

`side_checks.py`: random bodies in ℝ³ with balanced contact points, largest |g−o| = 0.515. Thin wedges near the extremal family with opening 0.05 and 0.01: 0.596337 and 0.597052, below c_3 = 0.597083. No counterexample.

## 9. Literature

Searched 10:21–10:23 PT, after the proof was written down: four web searches, six arXiv queries (titles and abstracts), Crossref. (OpenAlex did not answer.) No result showed text from this project.
- Plane: H. G. Eggleston, Compositio Math. 21 (1969), 125–136 (the sharp bound relative to the diameter); Yu. G. Dutkevich, Mat. Zametki 19 (1976), 161–164, and P. R. Scott, Quart. J. Math. Oxford (2) 40 (1989), 111–117 (the constant 0.42787… relative to R). I saw abstracts and data only.
- M. Baronti, E. Casini, P. L. Papini, Geom. Dedicata 68 (1997), 157–168: the same question for the centroid of finite point sets in normed spaces; it cites the planar results.
- I found no statement on this distance for convex bodies in dimension d ≥ 3. *Verdict:* new for d = 3 as far as I can tell; the search was short.

## 10. Files

`code_blind_B3/`: `certA.json` (md5 bbf95d51f646ec462a1e76a736f13d20), `certB.json` (671b67d9e117732314fb90078f9262c2), `iv.py`, `verify_A.py/.out`, `verify_B.py/.out` (the proof; about one minute, numpy and python-flint), `check_formulas.py/.out`, `side_checks.py/.out` (evidence). The fields were found by convex optimization; the search is not part of the proof.

Final version: 22 December 2026, 10:23 PT.
