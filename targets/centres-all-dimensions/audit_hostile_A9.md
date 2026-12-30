Curated by Paata Ivanisvili

# N121: hostile audit of A9, Section 8 (Theorem 8) and Section 9 (Theorem 9)

Audited text: `EX/n121_A9_audit_version.md` (md5 48054fffaff5c2bbb653c78f2adf1c61), Sections 8 and 9, and what they use of Sections 1 to 7 (these are identical to the text T67, md5 a7a76fe9, that I audited before).
Started 06:06 PT, December 30, 2026. The report of the blind reader was not opened.

STATUS: finished, 06:43 PT, December 30, 2026.

## 0. Verdicts

| statement | verdict | reason |
|---|---|---|
| Theorem 8(a): A_2 < A_3 < …, A_d → 1, attainment, cap | **VALID** | every step checked, also the flat case N = V and dim V = 1 |
| Theorem 8(b): Ā_d > Ā_2 for d ≥ 3 | **VALID** | planar body quoted correctly; derivative .1013 > 0, confirmed numerically |
| Theorem 8(c): A′_d ≥ ½A_d > 1/(2π) | **VALID** | follows from (a) |
| Lemma 9.1 | **VALID** | sign and factors checked; approximation to be stated (G3) |
| Proposition 9.2 | **VALID** | reflection, (9.3), concavity in the second moments, bounds A and D checked; sharp examples |
| Theorem 9 (all d ≥ 8), strict and best possible | **VALID** | reduction to d = 8 correct, contains d → ∞; region and boundary covered; the inequality in four variables verified again by an own program with outward rounding |

No theorem or lemma is false and there is no gap. The program of the text works in double precision with a margin of 10⁻⁷; this is not a formal proof, but its logic is correct and its result is confirmed rigorously (Section 7.1). Changes of the text: Section 8.

## 1. Theorem 8(a): attainment, the cap, strict monotonicity

**Verdict: VALID.** The proof is complete. I tried to break every step:

| step | what I checked | result |
|---|---|---|
| convention | s, o, R and M do not depend on the dimension of the space (M = √(π/2)·E h_K(G), s = E h_K(G)G); so A_d ≤ A_{d+1} | ok |
| attainment | {K ⊂ B: 0 ∈ conv(K∩∂B)} is compact; s is continuous. A maximal set may be flat a priori; Step 3 excludes this for d ≥ 2, so the maximum is attained by a convex body | ok |
| A_d → 1 | A_d ≥ E_d(α)−1 → cosα for fixed α (Section 4, (iv)); A_d ≤ σ_d < 1 | ok |
| (8.1) | K ⊂ K′ ⊂ B keeps the contact set P, so o = 0, R = 1, and s(K′)·e ≤ \|s(K′)\| ≤ A_D | ok, sign correct |
| Step 1 | h_{K′}−h_K = (G_e−h_K(G))₊ vanishes for G_e ≤ 0 because h_K ≥ 0; it is positive near e if e ∉ K | ok |
| N ⊥ P | w·p ≤ h_K(w) = 0 and Σλ_p w·p = 0 with all λ_p > 0. P has to be chosen with positive weights (the text says it only in passing, G1) | ok |
| Step 2 | h_K(u) ≥ r\|u″\|−\|u_e\| because every point has a height in [−1,1]; for y in the cap y·u ≤ sinδ\|u″\|−cosδ\|u_e\| if u_e ≤ 0; r−tanδ > sinδ. The set {y·G > h_K(G)} is open, not empty, and lies in {G_e > 0} | ok |
| Step 3, mean K̄ | s(gK) = g s(K) = A_De because e ⊥ V; P ⊂ gK; K̄ ⊂ B. So K̄ is maximal | ok |
| N ≠ V | h_{K̄} > 0 on e^⊥∖{0}: if w ∉ V, all g^{−1}w are outside V ⊃ N; if w ∈ V, the sphere through w is not contained in N, and h_K∘g^{−1} is continuous and ≥ 0 | ok, also for dim V = 1 |
| \|x\| = 1, x ∈ K̄ ⇒ x ∈ K | 1 ≤ h_{K̄}(x) = ∫h_{gK}(x)dμ ≤ 1, so h_{gK}(x) = 1, x ∈ gK for almost all g; sets of full measure are dense, K is closed | ok |
| N = V | K ⊂ V^⊥ is maximal in ℝ^d, d = D−dim V; there the cone N is {0}; d ≥ 2 since A_D ≥ 1/π > 0 | ok |
| lifted cap K_τ | (Δ_τ)₊/τ → (G_f)₊ where Ĝ/\|Ĝ\| ∈ C_δ, and there G_e > 0; for G_e < 0 the inequality max_{C_δ}x·G < h_K(G) is strict if Ĝ is not parallel to e; the majorant \|G_f\|+\|Ĝ\| is right because 0 ≤ (1−cosτ)\|m\| ≤ τ\|Ĝ\| | ok, contradiction to (8.1) |
| A_{D−1} < A_D | a maximal set of ℝ^{D−1} would be maximal in ℝ^D and flat, but every maximal set contains a cap of S^{D−1}, which spans ℝ^D. For D = 2: A_1 = 0 | ok |

Test: for the half-disc (planar maximum, s = 1/π) the lifted arc of half-length .4 gives s = .32253, .32719, .33617 for τ = .05, .1, .2 (> .31831), as the proof predicts.

*Own addition (optional, G2).* The bound σ_d can be improved without work: the proof of Lemma 3.1 with z = o = 0 (τ = 0) gives |s−o| ≤ R·max_{0≤α≤π/2}E′_d(α). For d = 3 this maximum is (3+√5)/8 = .6545, better than σ_3 = .8927.

## 2. Theorem 8(b), (c), numerical values

**Verdict: VALID.**

- *The planar facts* are quoted correctly from the paper "centres-of-convex-bodies" (Theorem on s, o for d = 2): |s−o| ≤ R/π and ≤ diam/(2π), equality only for half-discs; |s−o| ≤ ϰw̄, ϰ = .194512…, equality only for the hull of ±p and the arc α₀ ≤ θ ≤ π−α₀, α₀ = .293771… So Ā_2 = 4ϰ/π = .24766, λ = .3104 < .32, and the body used in (b) is the right one.
- *(b).* F(K_τ) = E[(Δ_τ)₊(G_e−λ)] because F(K) = 0. The support point is on the arc exactly for the angles ≤ T′ = π/2−α₀/2. In polar coordinates of Ĝ: E|Ĝ|cos = √(π/2)·2sinT′/(2π). The limit is .10132 > 0. My quadrature on S² gives F(K_τ)/τ = .0974 (τ = .02), .0909 (τ = .05), and |s|/M = .25514 for τ = .2. G_f and Ĝ are independent, so the product formula is correct. Ā_d ≤ Ā_{d+1} gives the statement for all d ≥ 3.
- *(c).* diam K ≤ 2R and (a). Correct.
- *Numerical values.* With an own program (Fourier family for the boundary of the cap, Gauss–Legendre quadrature) I find A_3 ≥ .4062 and Ā_3 ≥ .2783. This agrees with the text (.406, .278). They are floating point values, as the text says.
- *Interpretation.* "The optimal bodies are neither polytopes nor … contained in a hyperplane" is proved for R only (part (a)); for the mean width and the diameter nothing is shown about the optimal bodies. The text says "for R", so it is correct.

## 3. Theorem 9: Lemma 9.1 and the two upper bounds for |b|

**VALID.**

- *What is used from Section 6.1* (checked in my report on T67, Section 3): q = (z−p̄)/n ∈ K, |e_{p̄}| ≤ μ = dQ ≤ γ_dM, p̄·v = min τ_j, M > 1. These hold for every d ≥ 3; d = 10, 11 is not used there. (9.1) follows: M ≤ ρ ≤ ζ+ϑM gives ζ > 1−ϑ and ρ ≤ ζ/(1−ϑ).
- *Lemma 9.1.* D(uX₀) = u·Id+X₀⊗∇u with X₀ = x−p̄, ∇u = −x; so div_ν X = nu−x·X₀+(x·ν)(X₀·ν). Mean value = E[H X·ν] ≥ 0 because X₀·ν ≥ 0 (p̄ ∈ K). With |x|² = 1−2u: (n+2)E u ≥ 1−b·p̄−E[(x·ν)(X₀·ν)], and 0 ≤ x·ν ≤ 1, E[X₀·ν] = d|K|/S = μ. Correct sign, correct factor d+1.
- |b|² = 1−2E u−E|x−b|² ≤ 1−2E u−μ², since μ = E[(x−b)·ν] ≤ E|x−b|. d b·p̄ = z·p̄+e_{p̄}·p̄ ≤ −(d−2)ζt+μ. Correct.
- *General K:* "by approximation" is enough, but the way matters, because u ≥ 0 is needed on the approximating bodies: take smooth K_i with K ⊂ K_i ⊂ (1+1/i)B and u_i = ½((1+1/i)²−|x|²); p̄ ∈ K ⊂ K_i (G3).

## 4. Theorem 9: Proposition 9.2

**VALID.** Every line was derived again.

| point | what I checked | result |
|---|---|---|
| (9.2), reflection | G* = τv−G′ has the law of G and the same τ; h_K(G)+h_K(−G) is even; so M = √(π/2)E[…; τ > 0] with the two halves | ok |
| \|a_j−δ\| ≤ S/2+c_j | from −β−c_j ≤ a_j ≤ β*+c_j, δ = ½(β*−β) | ok |
| (9.3) | weights λ_j(1−κτ_j) ≥ 0 with sum 1; c̄ = −κθτ; S/2+c̄ ≥ (t−κθ)τ ≥ 0 because θ ≤ t; so the root may be taken | ok |
| trace and variance | tr C = 1−θ+κs₃−κ²m², Var′(c) = (θ−κs₃−κ²θ²)τ²; s₃ ≥ θ(y−t) from Σλ_j(τ_j+t)(τ_j−y)² ≥ 0 (the terms give s₃−θy+θt) | ok |
| sign of V_κ | V_κ = θ(1−κy)(1+κt) ≥ 0 (not in the text; it is needed for "the second term is larger for τ < x*√B" and follows also from V_κτ² ≥ Var′(c)) | ok |
| concavity in the second moments | ψ′(B) = ½∫_0^{x*}(1−V_κx²)^{−1/2}ϕ(√B x)dx: the boundary terms cancel, because the two functions agree at x*√B; decreasing in B. C ↦ Eψ(G′·CG′) is concave, since G′·CG′ is linear in C; the extreme points of {C ≥ 0, tr C = s} are s f⊗f; by rotation all give the same value; ψ is increasing, so tr C ≥ R_κ² may be used (for R_κ² < 0 the bound is t/2 and trivial) | ok |
| polar coordinates | √(π/2)·√(π/2)·(1/2π)·2∫_0^{π/2} = ½∫_0^{π/2} | ok |
| bound A | s+s* = 2cτ, κ = 0, tr T′ = 1−θ, sin²−θ = (1−θ)sin²−θcos² | ok |
| bound D | Schur complement T′ ≥ m₁⊗m₁/θ; α ≥ yτ+(m/t)g₁ with the weights λ_j(1+τ_j/t); q′ = −p̄′/n; the part of p̄′·G′ orthogonal to u₁ is removed by Jensen, conditionally on (τ,g₁); \|p̄′\|² ≤ 1−t² | ok |
| m ≤ t√(1−y²) | the point Σλ_j(1+τ_j/t)p_j = yv+m₁/t lies in B | ok |
| t = 0 | J₀ = ½, A = ½√(1+c²) | ok; value attained by conv{p,−p,cv} |

*Test.* The proof uses n only through q′ = −p̄′/n. So the proposition can be tested in the plane, where M is a quarter of the perimeter: 560 random configurations with n = 2, 7, 1000 and 75 local minimisations of M−bound. No violation; the smallest value is 0 (to 10⁻⁶), reached for t → 1, y → 0, c = 1 (the square conv{±p,±v} with a weight tending to 0 at −v). So the proposition is sharp there too.

## 5. Theorem 9: Section 9.3 (t ≤ .9), reduction to d = 8, the check

**VALID.** The check is a computation in double precision with a margin 10⁻⁷; its logic is correct. I replaced it by an independent one with outward rounding, so the result does not depend on it any more.

**5.1. Reduction to d = 8, limit d → ∞.**
- For fixed (c,t,y,h) only √(1−t²)/n in D depends on d; so the left side increases with d. c > t because ζ > .95 > t, so ζ = c+(c−t)/(d−2) decreases.
- N_d²: (d/(d−2))² has the derivative −4d/(d−2)³; X_d increases (derivative (μ+t(c+t))/d² ≥ 0) and X_d ≤ 1−μ+ct ≤ 1.9−μ. The bracket 2/(d+1)+d(d−2)/(2(d+1)²) is exactly ½+3/(2(d+1)²), so ≤ .5186 for d ≥ 8. 1−μ²−.5186(1.9−μ) is concave in μ and .0147, .0621 at the ends 0, .4. So the right side of (9.5) decreases in d for every real d ≥ 8.
- The region {c₀(t) ≤ c ≤ 1} of d = 8 contains the region of every d > 8. So d = 8 implies all d ≥ 8, without a limit argument. Test: 3000 random points with d = 8, 9, 12, 30, 1000, no violation of the monotonicity; the smallest reserve found in the region t ≤ .9 grows from .005 (d = 8, at t = .9, c = 1) over .018 (d = 9) to about .13 (d = 10⁶).

**5.2. Is the region covered, and its boundary?** Yes. The boxes are closed, neighbours have the same end points, t runs from 0 to .9, y and h over [0,1], c from c₀ (left end of the t-interval) to 1.
- *y → 0* (θ → 0, m²/θ → ∞): the box uses the lower bound of m²/θ at the upper end of y. Correct. *y = 1*: m = 0. Correct.
- *t = 0:* D is not defined there and (9.4) is stated for t = 0 too. The program would use max(A,D) also on boxes that contain t = 0. I repeated it with A alone on these boxes: the same 73 320 boxes are verified. So the slice t = 0 is covered; the text should say it (G4). My own program treats t = 0 separately (reserve ≥ .0182).

**5.3. The constructor's program.** Read completely. Lower bound of R_κ², upper bound of V_κ, the bounds in A and D, the sign of m/t−√(1−t²)/n, the upper bound of the right side (400 cells in μ, vertex μ = 1/8), c₀, γ_8 rounded up: all correct. A new run gives the printed numbers.

## 6. Theorem 9: Section 9.4 (t ≥ .9), sharpness, equality

**VALID.** All numbers were recomputed in ball arithmetic (`hand_T9.py`); every inequality of the text is true, also for all 8 ≤ d ≤ 200, and the monotonicity statements that give all d ≥ 8 are correct.

- *(9.6), .9 ≤ t ≤ .9875:* c+(c−t)₊/(d−2)+2ε/(d−2) is an upper bound of ζ+2ε/(d−2) also if c < t, and it decreases in d. Verified for d = 8 (Section 7), up to t = .988.
- *(9.6), t ≥ .9875:* the inequality M−ζ ≥ .1035s/(1+s)−ε/(d−2) of the proof of Lemma 6.2 holds for every d ≥ 3. |q′|/|q| ≤ √(1−t²)/(nc), nc = (d−2)ζ+t ≥ d−2−γ_d+t ≥ 6.696. φ/√(2ε) ≥ .8504, s ≥ .6005√ε, .1035s/(1+s) ≥ .0581√ε, and .058√ε ≥ .5ε because √ε ≤ .1119. The margins are small but the inequalities are true. φ ≤ .182. My corrections F1, F2 of the T67 audit do not matter here.
- *(1)* M ≥ ½+½(1−y)+kb̄(y) and M ≤ 1+(ε+μ)/(d−2), ε ≤ μ/2, μ ≤ (d/n)ϱ. k_8 = 8/5 exactly; σ(1.3) = .58482; ϱ ≤ .6680. Correct.
- *(2), (3)* ∫Φⁿ ≥ 2/d+𝒢 is [H, 2.4] with W = 2; z·e = (d−2)ζt because v·e = t; d𝒢 ≤ (d−2)ε+3μ ≤ ½(d+4)μ; (d+4)/(2n) ≤ .8572. Correct.
- *(4)* h ≥ .8225, A₀ ≤ 1.0483, 2ϱσ(1.3)/(2−1.3ϱ) ≤ .6944, 1−fⁿ ≤ .0718ϱ, 𝒢 ≥ 1.0637ϱ. This contradicts 𝒢 ≤ .8572ϱ, since ϱ > 0. For larger d: h, (1.3·.951n−.144)/d increase, (3d/(2n(d−2))+.65)σ(1.3)^{n−1} = kσ(1.3)ⁿ decreases. Correct.

**Equality.** The assumption was M ≤ ρ, not M < ρ; it is refuted for every convex body. So the inequality is strict and there is no case of equality. Sets without interior points have no centroid of the boundary in this sense.

**"Best possible".** Thin cones give the limit (d−2)/(2dγ_d) for every d ≥ 3 [H, 2.8]. For the cone with base radius η and height 2 the first order is |b−o|/M = ((d−2)/d)(1+(1/(d−2)−k)η+O(η²)), k = √(π/8)E|G′|; for d = 8: 1/6−1.6 < 0. My quadrature for d = 8 gives .73931, .71841 for η = .01, .03 (limit .75), and among bodies of revolution with 6 free radii between base and apex the cone was the best one found. So the supremum is approached from below, in agreement with the theorem.

**Remarks 9.5.** d = 7: reserve −.023 for t → 0 and between −.005 and −.015 for t ≥ .2; agrees with the text. The number 1.159 (linear method, t = 0, c = 1) belongs to d = 8; I get 1.1584 on refined grids. For n = 1000 the linear method gives 1.2067, almost the same as 1.2071 (G6).

## 7. Independent computations

Programs and outputs: `EX/n121_A9_audit_code/`.

**7.1. The inequality in four variables (proof level).** `verify_T9.cpp`, own program, own method, every floating point operation rounded outwards.

- *Method.* V_κ = θ(1−κy)(1+κt) ≥ 0, so √(R²sin²φ−Vcos²φ) is concave in φ where it is positive (its second derivative has the sign of R²cos2φ−(R²+V)cos⁴φ ≤ −R²sin⁴φ). On each of 128 cells the integral of the maximum is at least the largest of the single integrals: cos and sin are integrated exactly, the root by the trapezoidal rule. The constructor's program uses lower Riemann sums with 720 cells.
- *Boxes.* The minimum of R_κ² over a box is taken at the largest t and h and then exactly in y (convex quadratic polynomial), the maximum of V_κ = t(1+κt)·y(1−κy) also exactly. κ ∈ {0,1/8,…,1}. The maximum over μ on the right side is found from the crossing point of ζ+μ/6 and N(μ) and confirmed by a sign check.

| region | boxes verified | open | smallest proved excess |
|---|---|---|---|
| t = 0 (4000 intervals of c) | 4000 | 0 | 1.8·10⁻² |
| 0 ≤ t ≤ .9 | 11 725 | 0 | 6.7·10⁻⁷ |
| .9 ≤ t ≤ .988 | 4 541 | 0 | 2.0·10⁻⁶ |

The excess is small only because the division stops when the inequality is proved. Both inequalities are also verified with .003 added to the right sides. Floating point minimisation gives the true reserves: about .005 at t = .9, c = 1 for t ≤ .9, and about .012 for .9 ≤ t ≤ .9875.
- *Tests of the verifier* (`cmp_T9.py`): its tables are correct enclosures (ball arithmetic); at 400 random points its bounds are on the right side of a quadrature of the definitions in the text and differ by at most 1.4·10⁻⁴; on 500 random boxes its bounds hold at 11 000 points of the boxes (`boxtest.py`); with .0075 or .02 added to the right sides it fails, as it must. No optimisation (-O0): same result.

**7.2. Hand numbers (proof level).** `hand_T9.py`.

**7.3. Tests, not proofs.** `t8.py` (Theorem 8), `t92.py` (Proposition 9.2 in the plane), `t9body.py` (bodies of revolution; Proposition 9.2 for 1500 contact sets in ℝ³ with n = 7: M−bound ≥ .036; Lemma 9.1 for 600 polytopes), `dtest.py`, `reserve9.py`. One search of mine was useless at first (the family contained no flat base, so no thin cones); I replaced it.

## 8. Issues and complete fixes

There is no gap and no false theorem or lemma in Sections 8 and 9; one sentence about the program (G7) and one remark (G6) are inaccurate. The following changes make the text complete or more precise. G4 and G7 should be made; the others are small or optional.

**G1 (Section 8, Conventions).** *Replace* "let P⊂K∩∂B be a finite set with 0∈conv P" *by* "let P⊂K∩∂B be a finite set and λ_p>0 (p∈P) numbers with Σλ_p=1, Σλ_pp=0". Step "N⊥P" needs positive weights.

**G2 (Section 8, optional; own addition).** *Better upper bound:* A_d ≤ max_{0≤α≤π/2}E′_d(α), with the function E′_d(α) of Section 3. *Proof.* Let z=o=0, R=1 in part (R) of the proof of Lemma 3.1, so τ=0. There h_K(u)u_e ≤ h_{K₀}(u)u_e is shown for the rotational mean of K, with K₀=conv(C_α∪{0}) and some α∈[0,π/2]; hence |s| ≤ s(K₀)·e = E′_d(α). ∎ For d=3, E′_3(α)=(3+cos2α+2sin2α)/8, so A_3 ≤ (3+√5)/8 = .6545 instead of σ_3 = .8927.

**G3 (Lemma 9.1, "by approximation for all K").** *Add:* "take smooth K_i with K⊂K_i⊂(1+1/i)B, K_i→K, and u_i=½((1+1/i)²−|x|²) ≥ 0 on K_i; p̄∈K_i; the surface measures together with the normals converge weakly."

**G4 (Section 9.3, (9.4) for t=0).** D is not defined for t=0. *Add to (9.4):* "(for t=0 read A instead of max(A,D))", *and to the verification:* "On the boxes that contain t=0 only A is used." In thm9_check.cpp this is the change up = (ta==0 ? A : max(A,D)). (Tested: the same boxes are verified. In closed form the left side at t=0 is ½(1+√(1+c²)), which exceeds the right side of (9.5) by at least .018.)

**G5 (Proposition 9.2, before ψ).** *Add:* "Here V_κ=θ(1−κy)(1+κt)≥0." With V_κ ≥ 0 the two terms cross at most once (x*=∞ is allowed); this is used in the formula for ψ′.

**G6 (Remark 9.5.1).** *Replace* "(1.159 instead of 1.207 for c=1)" *by* "(for d=8 and c=1: about 1.158 instead of 1.207)". For d→∞ the difference seems to disappear (numerical observation), so the sentence is not true for all d.

**G7 (Section 9.3, Verification).** The sentence "All integrands are maxima of functions that increase in sinφ, decrease in cosφ, or conversely" is not correct for κθcosφ+√(…). *Replace by:* "Each integrand is a maximum of sums of terms that are monotone in φ; on a cell each term is replaced by its smaller end value, and the parameters by their worst values in the box." *Add:* "An independent program with outward rounding and a trapezoidal rule (11 725 and 4 541 boxes) confirms both inequalities, even with .003 added to the right sides."

**G8 (Section 8, text after Theorem 8).** "nor limits of cones" is unclear; better: "nor segments (the limits of thin cones)".

**G9 (structure).** Theorem 9 contains Theorem 6 and Theorem B of [H]. If only Theorem 9 is kept, the following parts are still needed: Lemma 4.1, Section 6.1 up to (6.4), the proof of Lemma 6.2 up to M−ζ ≥ .1035s/(1+s)−ε/(d−2), the notation of 6.4, and from [H] Lemmas 1.1, 1.3 to 1.6, Sections 2.4, 2.5, (2.12), 2.8. The linear programming part 6.2 and its certificates are no longer needed.

## 9. Consequences for the sheet

**Does it answer the question of the sheet, and what stays open?** *Pair c(∂K), o, mean width:* yes for all d ≥ 8: the sharp constant is (d−2)/(2dγ_d), not attained. With my earlier audit this replaces "d ≥ 10". For d = 3 this value is wrong (the supremum is larger), for 4 ≤ d ≤ 7 the question is open; the method of Section 9 misses d = 7 by about .02. *Pair s, o:* no exact constant for d ≥ 3. What is proved: A_d (for R) is attained, by bodies with interior points that contain a cap of the sphere; A_2 < A_3 < …, A_d → 1; the planar constants for R, diameter and mean width are all exceeded for every d ≥ 3. So the entries for d = 2 cannot be copied to higher dimensions, and no closed value is known. Numerically A_3 ≥ .406, Ā_3 ≥ .278; proved is 1/π < A_3 ≤ .6545 (with G2). Strict monotonicity for the diameter and for the mean width is not shown (only the comparison with d = 2).

**Novelty and credit (short search, December 30, 2026).** I found no earlier result on |s−o| or |c(∂K)−o| in dimension d ≥ 3. Durocher and Kirkpatrick (Internat. J. Comput. Geom. Appl. 2006) study the Steiner point as a substitute for the circumcentre, but they estimate the distance of s from the points of K (constant 1.1153 in the plane), not |s−o|. To be cited further: Linhart and Böröczky–Hug (arXiv:1909.00782) for M ≥ R, Schneider's book for the inequalities between quermassintegrals. As far as I can see new are the symmetrisation argument with the cone N in Theorem 8 and, in Theorem 9, the reflection in the axis v combined with the concavity in the second moments. The field u(x)(x−p̄) comes from the second text on b, o relative to R, as the text says.

**Not checked.** Sections 1 to 5 and 7 as a whole; what Sections 8 and 9 use of them was checked (Lemma 4.1, the invariance in 3.2, the first inequality of Theorem 4(b), Theorem 4(d) for s, o and R; from Section 6: 6.1, the proof of Lemma 6.2, the steps of 6.4). Further not checked: the proof of the planar theorem of the paper (only its statement was compared); the numerical values for A_3 and Ā_3 are floating point values.
