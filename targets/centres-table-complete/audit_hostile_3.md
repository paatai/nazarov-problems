Curated by Paata Ivanisvili

# N121, higher dimensions: hostile audit 3 (HIGHER_2.md and HIGHER_1.md)

Started 29 December 2026, 23:13 PT; finished 30 December 2026, 00:30 PT.

**Versions.** Read first: HIGHER_2.md md5 9a392d87… (23:08 PT), HIGHER_1.md md5 6a7f99ce… (23:07 PT). At the end: **HIGHER_2.md md5 e144cb0bacad8f89b16e67189dcc2f27** (READY, 23:39 PT; I checked every change; the four programs partA_* are unchanged) and **HIGHER_1.md md5 c6d7d3669cd2d36dd403e59ab2c49c72** (23:18 PT, no READY line; every change checked; program cert_N121_d3_sb_iv.cpp still md5 168ec0fd24adf1fb0c90d8993b517850).

## Verdict
| Theorem | Verdict |
|---|---|
| HIGHER_2, Theorem A: d = 3, \|c(K)−o(K)\| < w̄/2 | **VALID** (computer-assisted; all four program statements checked, (B), (C), (4.7), (5.8) proved again by my own programs) |
| HIGHER_2, Theorem B: d ≥ 12, \|c(∂K)−o(K)\| < ((d−2)/(2dγ_d))w̄ | **VALID** |
| HIGHER_1, Theorem A: d = 3, \|s(K)−c(∂K)\| < w̄/3 | **VALID WITH FIXES.** The theory is correct. The program in `code/` did not finish in my run, and it can finish only by luck (issue 1). With a repair of one line the whole range is proved, and an independent program confirms it. Section 3 has to be written (text in issue 2). *Both fixes are done in version 3 of HIGHER_1.md; the verdict is now VALID, see addendum H* |
| HIGHER_1, Theorem B: d ≥ 6, \|s(K)−c(∂K)\| < ((d−2)/(2dγ_d))w̄ | **VALID** |

## 1. Issues
**1. (HIGHER_1, Theorem A; to be fixed, necessary.)** The program divides the last T-interval [T₁,1] too. There T̂ = T₁, and the bound of Proposition 4 becomes negative for T₁ → 1 (section F). So for some boxes that the program can create no parameters exist (P is false), and it divides them again and again. Whether such boxes occur depends on the random search; in my run they did. *Fix,* in the function `solve` of `cert_N121_d3_sb_iv.cpp`: replace

`int bi=0,mn=min(min(b.n[0],b.n[1]),min(b.n[2],b.n[3])); for(int i=0;i<4;i++){ if(b.n[i]>mn+3)continue;`

by

`int bi=0,mn=min(min(b.n[0],b.n[1]),b.T2>=1?b.n[3]:min(b.n[2],b.n[3])); for(int i=0;i<4;i++){ if((i==2&&b.T2>=1)||b.n[i]>mn+3)continue;`

The repaired file is `n121_audit3_code/cert_N121_d3_sb_iv_repaired.cpp` (md5 82f77fc8faef26d46e9763ba666092d2). Its run over the whole range (30 December, 00:17–00:28 PT, one thread): 3242802 start boxes, 730333 boxes, open boxes 0, "PROVED (interval arithmetic)".

**2. (HIGHER_1; to be fixed.)** Section 3 is missing. Text:

> ## 3. The computer part of Part A: verification of Statement (C)
> **3.1. What is computed.** The function `LBI` of `code/cert_N121_d3_sb_iv.cpp` computes a lower bound for the four numbers 𝓗(ζ,μ) of (2.15). r₀, r₁, r₂, Λ(y) and ∫₀^yΛ have closed forms; they follow from ∫₀^c(z₂−x)/(1−x)dx = c+(1−z₂)ln(1−c), c = min(y,z₂), and ∫₀^c ln(1−x)dx = −(1−c)ln(1−c)−c. μ₁ is replaced by a lower bound; this is allowed, because 𝓗(ζ,·) is concave.
>
> *The function q.* Λ is convex on [0,T̂], since Λ′ = λ(x−ζ)−½m₂ρ̂(x)−ε̂(z₂−x)⁺ does not decrease. Let y_s ∈ [0,T̂] be a number found by the program, and let L_s be an upper bound of Λ(y_s) and, if y_s < T̂, also of the mean value of Λ on [y_s,T̂]. Put x(y) = max(Λ(y),L_s) for y < y_s, x(y) = L_s for y ≥ y_s, and q = max(θ+x/σ,−κ₁). For every y_s the following holds. (i) (2.14): ∫₀^yx ≥ ∫₀^yΛ is clear for y ≤ y_s. On [y_s,T̂] the convex function Λ−L_s is ≤ 0 at y_s; so it changes its sign at most once, from − to +. Hence D(y) = ∫_{y_s}^y(L_s−Λ) first increases and then decreases, and D(y_s) = 0, D(T̂) ≥ 0 give D ≥ 0. (ii) q is convex and does not increase, because {y < y_s: Λ(y) > L_s} is an initial interval on which Λ decreases.
>
> *The means of 𝖤.* [0,T̂] is divided into 24 intervals and 0 ≤ ω ≤ π into 8 (c_ω = cos ω). On a cell s(y,ω) ≤ s*, the value at the largest y and the smallest c. Let B = −0.2279 and E⁺(q) = sup{e(β)+qβ: β ≥ B}. If s* ≤ 0.2279, then 𝖤(q,s) ≤ E⁺(q). If s* > 0.2279, then
>  (3.1) 𝖤(q,s) ≤ max{E⁺(q), e(−s*)−qs*}+6·10^{−15},
> and the last summand is needed only for q in an interval J of length 3·10^{−10} at q = −0.27508…. *Proof.* F(β) = e(β)+qβ is convex on [−s*,β_*] and concave on [β_*,∞), and B−β_* < 2.2·10^{−5}. If F′(B) ≥ 0, F increases on [β_*,B]; if F′(β_*) ≤ 0, F decreases on [−s*,B]; in both cases F ≤ max(F(−s*),F(B)) on [−s*,B]. Otherwise F ≤ F(B)+(e′(β_*)−e′(B))(B−β_*) on [β_*,B], and the product is < 6·10^{−15}. ∎
> E⁺ is convex, and for q ≥ −E₀ it does not decrease (its derivative is the maximum point β ≥ 0). If q(y)+ξc ≥ −E₀ on the cell and e(−s*)−qs* ≤ E⁺(q) at the smallest value of q(y)+ξc, then 𝖤 ≤ E⁺ on the cell, (y,c) ↦ E⁺(q(y)+ξc) is convex in y and in c, and the mean over the cell is at most the mean of the values at the corners, with the weights given by the mean of cos ω. In the other cells the larger one of the bounds at the two extreme values of q is used. E⁺ is tabulated at 40001 nodes of [−3,π/6] by upper bounds (concavity of e on [B,∞)); between the nodes the chord is used. A value outside of [−3,π/6] rejects the box; this tests q+ξ ≤ π/6 and −κ₀+ξ ≤ π/6. *The summand in (3.1) is covered:* J lies in one cell of the table, at 0.32 of its length, where the chord exceeds E⁺ by 1.2·10^{−7}; if q ∈ J and q−d, d ≥ 0, is the smallest value of q in the cell, then the table value at q−d is at least E⁺(q)+0.2279d+1.2·10^{−7}(1−d/(2.8·10^{−5}))⁺ > E⁺(q)+10^{−7}.
>
> *The loss term (case A).* As q does not increase and |Λ′| ≤ L := λ+½m₂(1+4z₂)+ε̂z₂, sup_{[T₁,T₂]}(σq−σθ−Λ)⁺ ≤ (σq(T₁)−σθ−Λ(T₂)+L(T₂−T₁))⁺.
>
> **3.2. Arithmetic.** Intervals of double numbers. After every operation the ends are moved outwards by the relative amount 2.3·10^{−16}, after √, atan, log, sin, cos by 2·10^{−15} (assumption: the errors of the C library are smaller). An operation without a finite result rejects the box. `LBI` tests (H1)–(H3) and all hypotheses on the box and on the nodes.
>
> **3.3. The cover.** Start grid: 365 intervals for m from 10^{−6} to 1.6 (ratio 1.04), 10 for a in [0,4.9], 44 for T in [0,1], the last one [0.972…,1], 7 for z in [1/6,1/3+0.05585]; more nodes for m < 10^{−3}. Boxes with (E1) or (E2) are left out. For every other box parameters are searched; the box is accepted if `LBI` > 0. Otherwise it is halved in m, a, T or z, and both halves are treated. *A box with T₂ = 1 is never halved in T:* there T̂ = T₁, and the bound gets worse for T₁ → 1.
>
> **3.4. The run.** 30 December 2026, one thread, 11 minutes: 3242802 start boxes, 730333 accepted boxes, "open boxes 0", "PROVED (interval arithmetic)". A program of another reader with own arithmetic, own table for E⁺ and finer cells confirmed from the list of boxes that they cover 𝒟 and that the four numbers are ≥ 0.001·m₂² for each accepted box. So Statement (C) holds.

**3. (HIGHER_1, cosmetic.)** Title line, status paragraph and 2.7 ("the state of this computation"): adapt after issues 1, 2.

**4. (HIGHER_2, Program 4; settled in the final version.)** The bound for \|S\| depends on the branch r, so γ_min can differ between the four corners. I did not notice this in my first reading. The argument added in 10.3 (h) is correct: (1,1) is always one of the four points, and F−(cost) is concave. My own program uses one bound for all corners.

**5. (HIGHER_2, credit.)** Section 1.3 needs references. *Text:* "J. Linhart, Kantenlängensumme, mittlere Breite und Umkugelradius konvexer Polytope, Arch. Math. (Basel) 29 (1977), 558–560. Another stability version is Theorem 1.4 in K. J. Böröczky, D. Hug, A reverse Minkowski-type inequality, Proc. Amer. Math. Soc. 148 (2020), 4907–4922; it has unspecified constants. We need the explicit form of Lemma 1.6."

## 2. The points that I attacked hardest
- **Which inequality for which section functional.** Both Theorems B: \|∂K^y\|^{1/(d−1)} is concave (Brunn–Minkowski for the surface area in ℝ^d), \|∂K_y\|^{1/(d−2)} is concave (the same in ℝ^{d−1}); isoperimetric inequality and r(L) ≤ w̄(L)/2 in ℝ^{d−1}. HIGHER_2 A: only \|K_s\|^{1/2} in the plane. HIGHER_1 A: the perimeter is linear in the support function (plane), monotone mixed volumes, isoperimetric inequality in the plane. There is no reduction to bodies of revolution; the exponents and dimensions are right everywhere.
- **Smallest ball.** Used only through 0 ∈ conv{p_j}. In HIGHER_2 B one contact point enters in 2.3 and all of them, with weights, in 1.6, 1.7. In HIGHER_2 A three of them are chosen by Carathéodory; they may coincide; no symmetry is assumed.
- **All d ≥ 12 and all d ≥ 6.** d = 12, 13 and d = 6, 7 with numbers; for larger d every quantity is monotone (k, c₁, ϑ increase; e₀, ξ(1), A decrease). I derived the monotonicity again and evaluated all d < 400 with intervals.
- **Strictness, sharpness.** M(K) > R(K) for bodies with interior points; all contradictions are strict; cones give the constants. For d = 3 the remark 2.9 (Theorem B of HIGHER_2 is false there) is correct to first order.
- **Programs.** Each one proves exactly the statement quoted, on the whole range; the exception is issue 1.

## 3. Decisive points, own derivation
**(a) Loss of surface near the bottom (both Theorems B).** With τ = −ν_u/\|ν′\| the coarea formula gives H^{d−1}(∂K∩{0<x_u<h}) = ∫₀^h∫_{∂K_z}√(1+τ²), and the divergence theorem for the constant field u gives v(h)−v(0) = ∫₀^h∫_{∂K_z}τ. So S−\|∂K^h\| = ∫₀^h∫_{∂K_z}(√(1+τ²)−τ). The top point p₁ gives τ ≥ ⟨a,ω⟩−r/(1−z); the function √(1+τ²)−τ decreases with a derivative in (−2,0), ∫ω = 0 and ∫r = (d−1)v. This is (1.4) and (2.12).
**(b) HIGHER_2 A, the ends.** T_R is (1−γ_R)y−μ_R(y+η)⁺+max(Γ,s₂−y). For y > −η and θ = γ_R+μ_R ≤ 1 the weights θ, 1−θ in the maximum cancel y. For θ > 1 only −(θ−1)y remains, y ≤ √(1−s₂²). This gives (9.1); (C) needs nothing else about the ends.
**(c) HIGHER_1 A, Proposition 4.** (2.1) says z = ⅓+E∫e(b′)−(π/6)φ(0). Subtract σ times this identity from Ψ and minimise over the slopes at each height. On [0,T̂] φ′ ≥ 0 decreases, so any q with ∫₀^y(σq−σθ−Λ) ≥ 0 may be used; on [T̂,1] φ is a line plus hats, and a hat with the peak P costs at most 3α²/(2λV(P−T̂)). The reason for issue 1: for T̂ → 1 this cost forces α ≈ 0 and so ξ ≈ 0.75·V → 0; but for large a the bound is positive only because of the gain ½σξa₁ (at (m,a,z) = (0.1772,3.62,0.3598), T₁ = 0.97: optimum 0.33, without ξ −0.26).

## A. HIGHER_2.md, Theorem B (d ≥ 12), line by line
| Step | What I checked | Result |
|---|---|---|
| 0.3 (F1)–(F6) | exponents and dimension of each use: (F2) in ℝ^d for \|∂K^y\|^{1/(d−1)}, in ℝ^{d−1} for \|∂K_y\|^{1/(d−2)}; (F3), (F4) in ℝ^{d−1} | correct |
| Lemma 1.1, 1.2 | contact points (T = ∅ included), averaging | correct |
| Lemma 1.3 | (1.1) in all four cases, weights λ_iλ_j/s, b = 0, s = 0; random test 2·10⁵ cases | correct |
| Lemma 1.4, 1.5 | closed form against quadrature (10⁻¹⁰); table recomputed with intervals: smallest sum 0.0201 | correct |
| Lemma 1.6, 1.7 | K′ = conv(K∪{z}); no symmetry of the contact points is used | correct |
| 2.1–2.2 | signs, W ≥ 2−β−ε, (2.3) with a = 0 | correct |
| 2.3 | Gaussian representation; one contact point for t > 0, the section for t < 0; (2.4) | correct |
| 2.4 | concavity of \|∂K^y\|^{1/n}, D(s_0) ≥ 0, (2.6) with A_d = 1−7.8824/d | correct |
| 2.5 | semicontinuity of ϱ, n·v ≤ pϱ, ϱ ≤ b̄, coarea, (2.9), (2.10) | correct |
| 2.6 | (2.12), (2.13) derived again; the axis x⁰x¹ may be oblique | correct |
| 2.7 | (2.14), (2.15); d = 12, 13 with intervals; monotonicity for all d ≥ 13 (and 13 ≤ d < 400 directly) | correct |
| 2.8, 2.9 | cones; first order for d = 3 | correct |

## B. HIGHER_2.md, Theorem A (d = 3), line by line
| Step | What I checked | Result |
|---|---|---|
| 4 (c), Lemma 4.2 | form 𝓑, cases A and B, \|z\| < 1, the point p_1 = −w/\|w\| that is omitted, null overlaps | correct |
| 4.2, Steps 1–3 | direction set, β_1, 1−2s² > 0, compression by τ/τ_1, claim on T (rays meeting or not) | correct |
| 4.2, Step 4 | (4.4), G′ recomputed, χ_*, G(β_max), (4.6), (4.7), (2), (3) | correct |
| Program 1 | exactly (4.7); s = 12/5−3cos a runs through [−3/5,3/5]; a comparison counts only for the whole ball | correct, run: PROVED, 6000 pieces |
| Lemma 5.1 | (5.1)–(5.3): Σλ_jw_j⊗w_j ≤ I (trace Σλ_j(1+τ_j) ≤ 1), p_j = v allowed | correct |
| Lemma 5.2 | q_j = bv−p_j/3 ∈ K, W monotone, factor ⅛ of the plane mean, p_j = ±v, growth condition | correct |
| 5.3 | (Φ) for ϕ_1 in all cases, A(τ;ρ), c_0 = 1−ρ, four ranges of τ | correct |
| Lemma 5.3, table (5.9), (5.11), (5.12) | first/second region, α_β, all coefficients, primitives, both Lipschitz bounds | correct |
| Program 2 | Part 1 = the four lines of (5.8); Part 2 = (5.10) for ρ from 1.002504 to 1.1205 without gaps, (5.7) tested, nan never accepted | correct, run: ALL PROVED, margin 0.00014 |
| 6 | three points by Carathéodory in a face; ⟨p_i,e⟩ ≥ 0; C > 0; (6.1)–(6.5); perimeter/4 = mean width of a plane set | correct |
| 7 | r(s), Brunn–Minkowski for \|K_s\|^{1/2} only, \|K_s\| ≤ 3\|K\|/\|I\|, Lemma 7.1 with ends, m_t, (7.2) | correct |
| 8 | octants, projection F, graph length, Γ_1, Γ_2, duality (8.4), (8.5) | correct |
| 9 | (9.1), (9.2) in three cases, (9.4), Lemma 9.1, adjustment of G for S < 0 | correct |
| 10.1, 10.3 (a)–(h) | reflection s → −s for S < 0; concavity in (γ_L,γ_R); removal of s_1, s_2; (10.3); region; skip rules | correct (final version; for (h) see issue 4) |
| 11 | cones: ¼ : ½ | correct |
| Program 3 | outward rounding, weights of the hat functions in x³, SKIP rule with decreasing G_*, S = ½ in a box with γ_min = 0.7, ranges S ≤ 0.72, 0.53 ≤ G, t ∈ [−1,1] | proves exactly (B); run: PROVED, 5091 boxes |
| Program 4 | every line: SKIP 1–6, largest \|S\| for both signs, four corners, root = 0 only for γ_R = γ_min and r ≥ 0.6, all four combinations of the maxima, mean value form only if x_1², x_2² > 0 (and ρ_1+ρ_2 > 0 for r = ν), ranges of the four variables | proves exactly (C) (for the corners see issue 4); run of the unchanged program: PROVED, 218082 boxes |

## C. HIGHER_1.md, Theorem B (d ≥ 6), line by line
| Step | What I checked | Result |
|---|---|---|
| 0.2, 0.4 (F1)–(F4) | cones; Gaussian form; s(K)_u < 1; (0.3)–(0.6): signs of τ, ω, continuity of v | correct |
| 0.5 (Q1)–(Q5) | statements; (Q2) used in ℝ^d for \|∂K^y\|^{1/(d−1)} and in ℝ^{d−1} for p^{1/(d−2)}; (Q3), (Q4) in ℝ^{d−1} | correct |
| 1.1 | K̃ = ½(K+K*) only for s and w̄; ψ ≥ 0 and its monotonicity; t > 0 needs κ ≥ √(2/π), true for d ≥ 6; (1.2) | correct |
| 1.2, 1.3 | (1.3), D(h) ≥ 0; (1.4) derived again | correct |
| 1.4, 1.5 | M ≤ T/ϑ, h = M < 1, (1.7), (1.8) | correct |
| 1.6 | A < 2d/(d−2); closed forms for d = 6, 7; monotonicity in n for all d ≥ 7 | correct |
(Program 4 of HIGHER_2 finished at 23:21 PT: "(C) … PROVED, 218082 boxes, 0 failures, 0 undefined values". `h1_theoremB_numbers.py`: bracket > d/n and κ > √(2/π) for all 6 ≤ d < 400, as in 1.6; d = 4, 5 as in 0.3.)

## D. HIGHER_1.md, Theorem A (d = 3), line by line
| Step | What I checked | Result |
|---|---|---|
| 2.0 | e, e′, e″, (e1)–(e4) recomputed | correct |
| 2.1 | (2.1): density ½cos χ, k(t), ∫k = −π/6, Ẽ′ = e′ | correct |
| 2.2 | C_λ = {x: x+λD ⊂ B} (D the horizontal unit disc), so h is its support function; (2.2)–(2.4); z ≤ ⅓ used only for F_{C_λ} | correct |
| 2.3 | Steiner points of the end sections, (2.5), ε̃′ ∈ [0,ε₀], v(0) cancels, (2.6)–(2.8), (I) | correct |
| 2.4 | (2.9): c > 1/6, bounds for m and a; (2.10)–(2.13) | correct |
| Lemmas 1–3 | superposition of hats, ∫wH_P ≤ ∫w(1−y)/V, conventions 0·∞ = 0, three cases of Lemma 3 (b) | correct |
| 2.6, Prop. 4 | worst values z₂, a₂, m₂ in every term; range of μ in cases A, B; loss term with Δ; Lemma 3 with s₂ = πm₂/V; −σκ₀φ(1) absorbed by (a); w non-increasing; α; factor D | correct |
| 2.7 | range 𝒟 from (2.9); (E1), (E2) follow from (2.9), (2.17) | correct |
| 2.8 | γ = ψ/6; (2.18), (2.19); (ii) ψ < 96m; (iii) T < ½ | correct (J₀ = 0.05040, R = 0.59498 at the end point; `higher1_constants.py` run: 48 inequalities) |
| 2.9 | Steps 1–6 recomputed: (2.20)–(2.25), I₂ = 1/18+31π/1152, first bracket 0.05148, C = 10.95, α ≤ 2.943m | correct |
| 2.10 | λ < 1 only if z ≤ ⅓; conclusion, given Statement (C) | correct, conditional on (C) |
| Program cert_N121_d3_sb_iv.cpp | LBI term by term against (2.15): Λ, ∫Λ, r₂, r₁, r₀, ε̂, Δ, μ₁, D, loss term with a Lipschitz bound, q convex and non-increasing for *every* ys (so (2.14) holds), chord bound in y and ω, table for E⁺, values outside the table reject the box; start grid covers 𝒟; both halves are always treated; (E1), (E2) with room | LBI is a lower bound of min 𝓗; for the table see (3.1) in issue 2; for the subdivision issue 1 |

## E. Own programs (folder n121_audit3_code)
- `h2_theoremB_numbers.py`, `h1_theoremB_numbers.py`: numbers of both Theorems B with intervals, all d up to 399 directly.
- `own_h2_BC.cpp`: **(B) and (C) of HIGHER_2 proved again** by own code: (B) 4832 boxes, (C) 263574 boxes, no failure (own arithmetic; in (C) true maxima σ, X, Γ instead of branches).
- `h2_sections45.py`: (4.7) and the four lines of (5.8) proved again; (Φ) for ϕ_1, ϕ_2 on 3·10⁵ random points; direct quadrature for (5.10): margins 0.005–0.025.
- `test_d3_polytopes.py`: 20550 polytopes with a search: largest |c−o|/w̄ = 0.4903, |s−c(∂K)|/w̄ = 0.3212.
- `own_h1_check.cpp`: **Statement (C) of HIGHER_1 confirmed** from the logged boxes (section F).
- `test_h2_prop41.py`: search for bodies with large |c−o|/R in ℝ³: 0.5818 with 400 sphere points (0.573 with 150), always below 3/5.
- `test_theoremsB_profiles.py`: search over concave profiles, 4 ≤ d ≤ 24: largest quotient/constant 0.998 (thin cones), no violation.
- `test_h2_chain.py` (276 polytopes): 3/5, (5.3), (6.1), (6.5), Lemma 7.1, (7.2), (8.5), (9.4); `test_h1_chain.py` (780 polytopes): (2.1), S(c−z) ≥ 2π𝒜_λ, Proposition 4 in 652 random boxes (52 in case B): no violation.

## F. The run that the status note of HIGHER_1.md calls incomplete (found about 23:55 PT)
I started the unchanged program (md5 168ec0fd…, one thread, whole range) at 23:27 PT. It passed start box 2918538 of 3242802 (m ≈ 0.026) after about 8 minutes with no failure, and did not reach start box 3080679 (m ≈ 0.21) in the next 20 minutes. I stopped it and ran the 54 m-intervals of this range one by one: 53 of them finish in at most 8 s; m ∈ [0.17631,0.18336] did not finish in 200 s. A copy that prints the deep boxes shows the place: start box a ∈ [3,4.9], T ∈ [0.972,1], z ∈ [0.355,0.3892], depth ≥ 20, T ∈ [0.981,0.983]. **Reason: the program halves T also in the last interval [T₁,1].** There T̂ = T₁ (case B), and the bound of Proposition 4 gets worse for T₁ → 1. At (m,a,z) = (0.1772,3.62,0.3598) the best value of min 𝓗/m² (optimised over all parameters) is +0.33 for T ∈ [0.97,1], +0.007 for [0.99,1], −0.065 for [0.995,1]; the same for boxes with T₁ < T₂ < 1 near 1 (case A: +0.013 at 0.99, −0.062 at 0.995). So after some halvings of T no parameters exist, and the subdivision never ends. A run of this version can end only by luck.
**Repair (one line in `solve`):** never halve T if T₂ = 1. With it this interval is proved in 6 s (3518 boxes, 0 open).
**Full runs of the repaired program** (one thread; 23:57–00:09 PT with a log of all boxes, 00:17–00:28 PT the repaired file itself, the same numbers): m from 10⁻⁶ to 1.6, 3242802 start boxes, **730333 boxes, open boxes 0, rejections 0, PROVED**.
**Independent check** (`own_h1_check.cpp`, own arithmetic, own table for E⁺, own cells and loss term; reads only the list of boxes and parameters): start boxes cover 𝒟; the leaves tile every start box (0 exceptions); all 2560460 excluded leaves contradict (2.9) or (2.17); all 730333 accepted leaves have 𝓗 ≥ 0.00104·m₂² > 0. **Statement (C) is confirmed.**

## G. Closing paragraphs
**Bearing on the sheet, what stays open.** With these texts (HIGHER_1 with the repair) the entries c(K), o and s(K), c(∂K) relative to the mean width are settled for d = 3 (constants ½ and ⅓; for c(K), o the sheet already has d ≥ 4, so this entry is now complete for all d ≥ 2), c(∂K), o for d ≥ 12 and s(K), c(∂K) for d ≥ 6; in all cases the constant is not attained. Open for these two pairs relative to the mean width: s(K), c(∂K) for d = 4, 5 and c(∂K), o for 3 ≤ d ≤ 11. In my searches over bodies of revolution the quotient stayed below the same constant for 4 ≤ d ≤ 11, too. For c(∂K), o in d = 3 the constant is larger than ⅓; its value is not known to me.

**Novelty and credit.** A short search (29–30 December 2026) found no earlier result on these pairs relative to the mean width in dimension ≥ 3. To be cited: Croft–Falconer–Guy, Problem A25; Linhart 1977 and Böröczky–Hug 2020 (issue 5); for c(K), c(∂K) relative to the width Myroshnychenko–Ryabogin–Tatarko–Yaskin (arXiv 2611.11635).

## H. Addendum, 30 December 2026, 01:59 PT: issues 1 and 2 are settled
The author has published version 3 of HIGHER_1.md (01:46 PT, md5 ece8fbcb26feeb6bd1ee303f00ad5d7a; program md5 409aefb51e5de90b919705446b1ee068).
- *Issue 1 (the run does not end):* the search has better start values and an emergency exit. The output file has 17 parts; they abut and cover 10⁻⁶ ≤ m ≤ 1.6; 743945 boxes, 0 open, 0 rejections. I repeated five parts with this source (296705 boxes): all numbers agree. `LBI` and the interval routines are those that I audited.
- *Issue 2 (Section 3 is missing):* Section 3 is written (3.1–3.10). I compared it with my own derivation and with the source: correct.
- My second program confirms Statement (C) independently for a run over the whole range (`targets/centres-all-dimensions/HIGHER_1_repair.md`, part C).

**HIGHER_1, Theorem A (d = 3): VALID (computer-assisted).** The remarks "open for d = 4, 5" in section G are outdated: these cases are proved in constructor_A.md (audit: n121_d5_audit_hostile.md).
