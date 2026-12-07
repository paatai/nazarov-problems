# Paper audit 1 — paper/centers-mean-width

**Status: DONE (2026-12-07, finished 19:10 UTC by the machine clock). Verdict: PASS WITH MINOR REVISIONS (required R1–R3,
optional O1–O8).** Audited version: `main.tex` md5 303a5e5b47353d2ece54295897500d4a, `main.pdf` md5
62f705d4b325b4028dbcdb87172316ef (both as recorded in `STATUS.md`). Scratch: `/tmp/cmw_audit1/` (outside the repository).
No git write command was run; nothing in the repository other than this file was written; `AUDIT_paper_2.md` was not read.

Summary. Every theorem, proposition, lemma and corollary was checked line by line and is correct; nothing exceeds the
verified list, and every use of the unrefereed preprint is labelled conditional in the statement itself. All 11 statements
beyond the verified list are valid. The build, the metadata and the numerics are clean. Three small corrections are required:
an overstated sentence in the abstract about bodies of revolution (R1), a missing "likely folklore" caveat for Lemma 4.1 (R2),
and a wrong attribution of the characterization of the Steiner point together with an imprecise pinpoint in the book of
Schneider (R3).

## Duty 1 — scope, conditional labels, proofs

### Scope
Compared with the verified list (`NOTE.md` with its fixes, `audit_hostile.md` §§3–5, `AUDIT.md`):
- Theorem 1.1: S_d = (d−1)/d for every d ≥ 2, strict, not attained, approached by the wedges W_n. The refined form uses the
  widths of the sections; (a) uses T = sup of the smallest maximizers τ(ω) (the constructor's T_S); (b) holds for every
  maximizer. This is exactly the coordinator's conclusion, and Remark 4.4(a) records that the support-function version fails.
- Theorem 1.2: (i) B_2 = 1/2, strict, not attained, b_1 ≥ T/2 in the plane; (ii) (2d−3)/(2d−2) ≤ B_d ≤ 1; (iii) conditional,
  with "≤" for the supremum and B_3 ≤ 5/3 − √(2/3) = 0.8501701…; (iv) conditional on Problem 6.4 (the reduction; the lemma
  is stated as open). All on the list.
- Theorem 1.3 (bodies of revolution, constant 1/2, sharp along the axis): on the list. The abstract overstates it (R1).
- Theorem 1.4: (i) unconditional lower bound D_d/γ_d; (ii) unconditional for d = 2, conditional on (H′_d) for d ≥ 3;
  M_2 = π/12, M_3 = 2D_3 conditionally; (iii) unconditional bounds of order √d. On the list.
- Theorems A, B, C are cited results (A published; B is the preprint's Theorem 1.1, used only through (H_d), (H′_d); C
  classical, with a proof).
- All lemmas, corollaries and propositions are proof steps of these results or items B1–B8, A1–A5 of the ledger. The
  remarks and the text passages that go beyond the ledger are exactly the 11 items of `STATUS.md` (Duty 2).
No statement exceeds the verified list plus these 11 items.

### Conditional labels
Every statement that uses (H_d) or (H′_d) for some d ≥ 3 carries the label in the statement:
- Theorem 1.2(iii): "(Conditional on (H_d).)".
- Theorem 1.4(ii): "(Conditional on (H′_d) if d ≥ 3; unconditional for d = 2.)", and "conditionally on (H′_3), M_3 = …".
- Proposition 7.4(a), (b): "(Lower bound unconditional; upper bound conditional on (H′_d) if d ≥ 3.)"; (c) "(Unconditional.)".
- Text: after Theorem 1.2 ("under (H_3)"); after Theorem 1.4 and after its proof ("Conditionally on (H′_d) for all d ≥ 3");
  §8 ("equals M_d under (H′_d)"); §9, items 1 and 2; the abstract ("for d ≥ 3 the upper bound is conditional on a recent
  preprint …; under this condition the sharp constant in R^3 is 2 − (2/3)√6").
- No unconditional statement uses Theorem B: Theorem 1.4(i) rests on Proposition 7.3 (own computation), 1.4(iii) on
  Theorem C and Lemma 7.1, Theorem 1.2(ii) on Propositions 3.4 and 6.3. The facts quoted from [MTY] (published) are the
  sharpness of D_d for the projection inequality, D_d increasing, and lim D_d = 0.2016….

### Proofs (checked line by line)
- Lemma 2.1 (equivariance): correct, including ∫u_iu_j dσ = δ_ij/d.
- Lemma 2.2 (mean support point): a.e. differentiability (homogeneity: the non-differentiability set is a cone, so its trace
  on the sphere is null); mollification, h_ε → h uniformly and ∇h_ε → ∇h in L^1(B); divergence theorem; polar coordinates
  with ∇h(rθ) = ∇h(θ). Correct.
- Lemma 2.3 (a)–(c), Lemma 2.4 (i)–(iv), the polar formula (2.1) and its d = 2 form: correct. In 2.4(i) both ball
  constructions give centres at height t; in (iii) the upper semicontinuity and the end-point argument are right.
- Theorem 3.1: the identity h_K(v) = max φ, the maximizer property of X(v), the sign of φ′ through cot θ_t = −G′_ω(t), the
  two indicator inequalities off a countable set, the sandwich (3.2), the equality of the two ψ-integrals (both equal
  W(θ_t)), Tonelli, and Borel measurability (one-sided derivatives as limits of continuous difference quotients). Correct.
- Corollary 3.2 and the triangle check: both give 3/4; the normal cones have measures 1/4, 3/8, 3/8. Correct.
- Lemma 3.3 (antipodal pairing) and Proposition 3.4: t ≤ τ(ω) on E by Lemma 2.3(b), μ(E) ≤ T, strictness from Ψ < 1 on E
  and from T > 0 when μ(E) = 0. Correct.
- Lemma 4.1: segment bound ℓ ≤ |q − p|, Fubini over P_{e⊥}K, vol(M + [0, re]) = vol M + r vol_{n−1}(P_{e⊥}M), the inclusion
  (1−λ)K + λL ⊇ λp + (1−λ)K + [0, λ|q−p|e], scaling of the projection; n = 1 with the counting measure; equality for the
  cube and the edge [0, e_1]. Correct.
- Corollary 4.2 and Proposition 4.3: ∫_0^τ t(τ−t)^{d−2} = τ^d/(d(d−1)), ∫_0^τ (τ−t)^{d−2} = τ^{d−1}/(d−1); the
  Chebyshev-type step is valid (the product (m(t) − m(τ/d))(τ−t)^{d−2} = A(t) − m(τ/d)(τ−t)^{d−2} is bounded). Correct.
- Remark 4.4(a): K_t = (1−t)B + tp, c_1 = 1/(d+1) < 1/d. (b): A(t) = 2κ_{d−2}(1−t)^{d−2}(n² + nt). Correct.
- §5.1 (upper bound with strictness) and Lemma 5.1: |θ_1| + |θ_y| ≤ √2 < 2, so β(θ) > 0 when |θ_d| > 2/n; the centroid
  limit 1/d; for d = 2, s_1(W_n) = 1/2 + arctan(n)/π. Correct.
- §5.3 (bodies of revolution): sections are balls (every orthogonal map of e⊥ extends); T = τ_0, T⁺ = τ_1; c_1 ≥ τ_1/2 by the
  Chebyshev step; strictness in both cases; s and c on the axis; w_K(u) ≥ |u_1|. Truncated cones F_n: s_1 → 1, c_1 → 1/2.
  Correct.
- Lemma 6.1: the decomposition of ∂Q, the 1-Lipschitz projection onto {x_1 = τ}, b_1 > 0. Correct.
- Lemma 6.2: see Duty 2, item 2.
- Theorem 1.2(i): b_1 ≥ T/2 via Lemmas 6.1 and 6.2 and scaling (factor T²); strictness; the trapezoid value
  b_1(W_n) = (2n² + 2n + √(1+n²))/(4n² + 2n + 2√(1+n²)) → 1/2. Correct.
- Proposition 6.3: β(θ) = θ_1 − n|θ_y| + n²|θ_d| > 0 when |θ_d| > (n+1)/n²; the three boundary pieces (area element
  √(1+R²)(R(1−t))^{d−3}, H^{d−3}(S^{d−3}) = (d−2)κ_{d−2}, including d = 3; the cone volume κR^{d−2}/(d−1) and moment
  κR^{d−2}/(d(d−1))); the limits 2 and 1/(d−1). Correct.
- Theorem 1.2(ii), (iii): correct; 5/3 − √(2/3) = 0.85017009…
- Proposition 6.5: Q′ = T^{−1}Q has T(Q′) = 1 because the maximum of w_ω over [0, T] is its global maximum, first attained
  at τ(ω); Lemma 6.1 with β = T/(2(d−1)); the case T = 0. Correct.
- Lemma 7.1: strictness of w̄ > γ_d diam (equality would force h_K = h_S); the density of u_1; γ_d = 2c_d/(d−1); the
  Cauchy–Schwarz and log-convexity bounds (Duty 2, item 7). Correct.
- Lemma 7.2: I_0 = 1/2, I_1 = (1+λ)/6, I_2 = (1+2λ)/12, f_3 = 1 − 1/(2μ) − μ/3, maximum at μ = √(3/2). Correct.
- Proposition 7.3: c(K_ε) by Fubini (|K_ε| = 2^n ε^{n+2} I_1, moments 2^n ε^{n+2} I_2 and 2^{n−1} ε^{n+4} I_2); boundary pieces
  and the error bounds (Duty 2, item 8). Correct, also for d = 2 (the triangle).
- Proof of Theorem C: concavity of φ by Brunn–Minkowski, the comparison cone g, the sign argument, the value w/(d+1).
  Correct.
- Theorem 1.4 (i)–(iii) and the limit √(π/2)·lim D_d ≈ 0.2527: correct.
- Proposition 7.4: (a), (b) with the dominated-convergence majorants |u_1|^p (−1 < p < 0), (1+2δ_1)^p (p > 0),
  |log|u_1|| + log(1+2δ_1) (p = 0); (c) the thin cones C_ε (c_1 = d/(d+1), c_1(∂C_ε) as stated, both on the axis), w_min ≤ 2ε,
  r ≤ ε, V_k → 0 for k ≥ 2, w_p → 0 for p ≤ −1 by monotone convergence. Correct.
- Proposition 7.5: (a) 1/12 ÷ 1/2 = 1/6; (b) the profile of D_ε, ∫tr²/∫r² = (2β+1)/4 and ∫tr/∫r = (1+β)/3, difference
  (2β−1)/12; (c); (d) T_ε = K_ε with d = 3, λ = 0, f_3(ℓ_0) = 1/6, and the tetrahedron bound (Duty 2, item 9); (e).
  Correct.

Minor points (optional changes O2–O4 below): T is called the "largest peak time" (line 155, title of Proposition 3.4),
although it is defined as a supremum; for d = 2, Theorem 1.4(ii) is called a "restatement" of the perimeter bound, which it
sharpens to a strict inequality; the letter κ is used for a scalar in the proof of Theorem C, and t̄ denotes a sum in
Proposition 7.5(d).

**Verdict: PASS** (no mathematical error; scope and labels correct).

## Duty 2 — the 11 statements beyond the verified list (blind checks)

| # | Statement | My check | Verdict |
|---|---|---|---|
| 1 | Remark 3.5: s_1 ≤ 1/2 + (1/2)∫τ dσ_⊥; measurability of τ; equality with (1+T)/2 for d = 2; the example conv(B_r ∪ (e_1 + [−e_2, e_2])) | By Lemma 2.3(a), (b) the ω-section of E is (0, τ(ω)) up to a countable set, so its length is τ(ω); Tonelli gives measurability (τ is the section measure of a Borel set) and μ(E) = ∫τ. For d = 2, τ(e_2) = τ(−e_2) = T. Example: K_t = (1−t)B_r + t[−e_2, e_2], w_ω(t) = 2(1−t)r + 2t\|ω_2\| is affine, so τ(ω) = 1 if \|ω_2\| > r and 0 otherwise; T = 1 and ∫τ = σ_⊥(\|ω_2\| > r) → 0 as r → 1 (d ≥ 3). K is a normalized convex body. | VALID |
| 2 | Lemma 6.2, the new proof | ρ ∈ L^1 (total length of the two graphs), f′ ∈ L^1 with ∫f′ = f(1) − f(0) (f nondecreasing, continuous, locally Lipschitz); χ = ρ − f′ = (√(1+G′²) − G′) + (√(1+g′²) + g′) is nondecreasing and finite at 1/2, so ∫(t−1/2)χ = ∫(t−1/2)(χ(t) − χ(1/2)) ≥ 0; the boundary identity with the vertical sides (f(1) − f(0))/2; the algebra gives ∫t f′ ≥ 0. Area formula on [ε, 1−ε] plus monotone convergence is fine. | VALID |
| 3 | Closed forms for d = 3: (5.2), c_1(W_n) = (2n+1)/(6n+2); s_1(V_n) and b_1(V_n) | With g(θ) = a\|sin θ\| − τ\|cos θ\| = R sin(θ − φ), R = √(1+a²) when τ = 1 (in general R = √(a²+τ²)), the antiderivative −arcsin(R cos ψ/√(1+R²)) gives s_1 = 1/2 + (1/π)[arcsin(a/√(1+a²+τ²)) − arcsin(τ/√(1+a²+τ²))]; W_n: a = n, τ = 1, giving (5.2) (n = 10: s_1 − c_1 = 0.58500); V_n: a = n², τ = n. The hint (antiderivative of r cos θ/√(1+r² cos² θ)) differentiates correctly. c_1(W_n) = (n/6 + 1/12)/(n/2 + 1/6). b_1(V_n): pieces with κ_1 = 2: base 4n⁴, lateral 2√(1+n²)(2n³+n²), facets 2n√(1+n⁴); moments 2√(1+n²)(n³ + 2n²/3) and (2/3)n√(1+n⁴). All agree with the paper. | VALID |
| 4 | Remark 4.4(c): c_1 ≥ max{T⁺/d, 1/(d+1)} | Proposition 4.3 and Theorem C for a normalized body (min = 0, w = 1). | VALID |
| 5 | After Theorem 1.2: the bound of (iii) is ≥ 1 for d ≥ 6 | (d−1)/d + D_d ≥ 5/6 + 1/6 = 1 by Lemma 7.2(a). Values for d = 4, 5 (0.9393…, 0.9923…) confirmed by exact root isolation of the derivative of f_d(ℓ_λ) (`/tmp/cmw_audit1/code/check_D45.py`: D_4 = 0.18934567 at λ = 0.30897, D_5 = 0.19233237 at λ = 0.35478). | VALID |
| 6 | After Problem 6.4: T(K) = 1 iff for all 0 ≤ s < r < 1 some width of K_r exceeds that of K_s | "⇒": pick ω with τ(ω) > r; w_ω is strictly increasing on [0, τ(ω)]. "⇐" (contrapositive): if T < 1, take s = T, r ∈ (T, 1); every w_ω is nonincreasing on [τ(ω), 1] ⊇ [T, 1]. | VALID |
| 7 | Lemma 7.1: √(2/(πd)) < γ_d < 1/√d; outer bounds √d/6, √(πd/2) | Γ(x+½)² < xΓ(x)² with x = d/2 gives γ_d > √(2/(πd)); Γ(x+1)² < (x+½)Γ(x+½)² gives γ_d < √(2/(πd))·√((d+1)/d); Cauchy–Schwarz (strict) gives γ_d < 1/√d. Then 1/(6γ_d) > √d/6 and d/((d+1)γ_d) < (d/(d+1))√(πd/2) < √(πd/2). | VALID |
| 8 | Proposition 7.3, the explicit error bounds | 0 ≤ E_1 ≤ E_0 (J_2 ≤ J_1, ρ constant since ℓ is affine) and 0 < I_1 ≤ I_0 give \|I_0E_1 − I_1E_0\| ≤ I_0E_0; denominator ≥ 2I_0² since α ≥ 2; E_0 ≤ ε² + nε/√2 since ℓ ≤ 1, ρ ≤ √2, J_1 ≤ 1/2. Distance from (t, y, z) to (t, 0, 0) is ≤ √(nε² + ε⁴) = δ_ε, hence h_S ≤ h_{K_ε} ≤ h_S + δ_ε, the width sandwich, diam ≤ 1 + 2δ_ε, 1/2 ≤ R ≤ 1/2 + δ_ε. | VALID |
| 9 | Proposition 7.5(d), the tetrahedron bound | c(T) = V/4, c(F_i) = (V − v_i)/3, c(∂T) = (V − Σμ_iv_i)/3, so ⟨c(T) − c(∂T), u⟩ = −t̄/12 + (1/3)Σμ_it_i with t̄ = Σt_i; Σa_in_i = 0 gives a_i ≤ Σ_{k≠i}a_k, i.e. μ_i ≤ 1/2; the extreme points of {μ ∈ [0, 1/2]⁴ : Σμ_i = 1} have two entries 1/2, which gives the range of Σμ_it_i and the bound (t_(3) + t_(4) − t_(1) − t_(2))/12 ≤ w_T(u)/6; q(T) < 1/3 by (7.1) with γ_3 = 1/2. | VALID |
| 10 | §9, Problem 1: b_1 ≥ θ whenever T = 1 (θ ∈ (0, 1/2]) ⇒ b_1 ≥ θT and B_d ≤ 1 − θ | The proof of Proposition 6.5 with 1/(2(d−1)) replaced by θ gives b_1 ≥ θT; then s_1 − b_1 ≤ 1/2 + T(1/2 − θ) ≤ 1 − θ (this uses θ ≤ 1/2). By Proposition 6.3 the hypothesis can only hold for θ ≤ 1/(2(d−1)) (optional O5). | VALID |
| 11 | Remark 6.6(b): area density ∫_{S⊥} √(1 + (∂_t h_{K_t}(ν))²) dS_{K_t}(ν) | For smooth K the outer normal at the lateral point of height t with section normal ν is proportional to ν − a e_1, a = ∂_t h_{K_t}(ν); the tangential gradient of x_1 on ∂K has length 1/√(1+a²), so by the coarea formula dH^{d−1} = √(1+a²) dH^{d−2} dt, and dH^{d−2} on ∂K_t pushed to the normals is dS_{K_t}. In the plane this is ρ = √(1+G′²) + √(1+g′²). ∂_t h_{K_t}(ν) is nonincreasing by concavity. A correctly labelled heuristic; no change needed. | VALID |

**Verdict: PASS** (11 of 11 VALID; no fix needed).

## Duty 3 — citations

Sources used (all downloads in `/tmp/cmw_audit1/`): the TeX of [NRY] in `data/src/P139/` and its arXiv PDF; the TeX of
[MRTY] (arXiv:2611.11635v1); the open-access PDF of [Sh66]; the front matter of both editions of [Sch] and the publisher's
preview of Chapter 1 of the 2nd edition; a scanned text of the 1st edition (Notes for §3.4); Schneider's 1974 paper
"Equivariant endomorphisms of the space of convex bodies" (Trans. Amer. Math. Soc.); the zbMATH Open and JFM records; the
Crossref metadata; the 2005 survey "Affine diameters of convex bodies" (Expo. Math.); several independent quotations of
Rockafellar's Theorem 25.5.

| Ref. | Bibliographic data | Cited statement / pinpoint | Verdict |
|---|---|---|---|
| [CFG] | Springer 1991, Problem Books in Math.: as in the bibliographies of [NRY] and [MRTY] | only inside the verbatim quotation of [NRY] | OK |
| [Eg] | Compositio Math. 21 (1969), 125–136: Zbl 0179.27401 | planar centroid–circumcentre bound (through the [NRY] quotation; §9 item 4) | OK |
| [Ga] | Bull. AMS (N.S.) 39 (2002), no. 3, 355–405: Zbl 1019.26008 (Crossref lists 355–406, the printed range is 355–405) | Brunn–Minkowski inequality (general reference) | OK |
| [Gr] | Proc. Sympos. Pure Math. 7, AMS 1963, 233–270: Zbl 0142.20503 | "see also [Gr]" for Theorem C. The text was not accessible; the 2005 survey states that Grünbaum's survey treats the critical ratio (Minkowski's measure of symmetry), which is the subject of Theorem C. Generic and safe | OK (text not seen) |
| [KLS] | DCG 13 (1995), no. 3–4, 541–559 (Crossref) | "[MRTY] uses KLS localization": confirmed in the [MRTY] TeX | OK |
| [MRTY] | arXiv:2611.11635v1 (8 Nov 2026), unrefereed: as stated | Theorem 1.1 (width and diameter forms, optimality), §1 (D_n of [MTY], increasing, D_2 = 1/6, D_3 = 1 − √(2/3), limit 0.2016…), §4 (sharpness by thin flat bodies): all confirmed in the TeX | OK |
| [MTY] | Math. Ann. 390 (2024), no. 1, 1155–1169 (Crossref, DOI 10.1007/s00208-023-02783-8) | quoted through [MRTY, §1], as the paper says | OK |
| [NRY] | DCG 73 (2025), no. 4, 1016–1036; arXiv:2305.15646 (Crossref) | both quotations verbatim (§1, p. 1; §7, p. 18 of the arXiv version); Theorem A (§§1–2, thin isosceles triangles); "suspected that D_d is sharp" (§7) | OK |
| [Ra] | S.-B. Akad. Wiss. Wien 125 (1916), 241–258: JFM 46.0412.01 (JFM spells the title "Begriffes"; "Begriffs" is a common variant) | the 2005 survey states that Minkowski (d = 2, 3) and Radon in this paper (all d) proved that every hyperplane through the centroid divides the distance between the two parallel supporting hyperplanes in ratio at least 1/d, which is Theorem C. Original not read | OK |
| [Ro] | Princeton Univ. Press 1970 (Princeton Math. Series 28): Zbl 0193.18401 | Theorem 25.5 (p. 246): for a proper convex f on R^n the differentiability set is dense in int dom f with null complement, and ∇f is continuous on it. Matches the use in Lemma 2.2 | OK |
| [Sch] | 2nd expanded ed., EMA 151, CUP 2014: Zbl 1287.52001 | Corollary 1.7.3 (2nd ed.) is exactly "h_K is differentiable at u iff F(K, u) is one point x; then x = ∇h_K(u)": OK. Section 1.7 ("Functions representing convex sets") defines s(K) (1.31) and proves Minkowski additivity and rigid-motion equivariance, and refers to §5.4 for the curvature centroid ("formula (5.99) for r = n"); §5.4 is "Moment vectors, curvature centroids, Minkowski tensors": OK. Section 4.2 is "Steiner formula and support measures", where the intrinsic volumes are introduced (page not seen; their continuity is standard): OK. But the continuity of s (stated in §1.8 of the 1st ed.) and the characterization theorem (Theorem 3.4.2 of the 1st ed., in the section "Additive maps", which is §3.3 of the 2nd ed.) are not in §§1.7 or 5.4, so "see [Sch, Sections 1.7 and 5.4] for these facts" is inaccurate | FIX (R3) |
| [Sch71] | Israel J. Math. 9 (1971), 241–249 (Crossref, DOI 10.1007/BF02771589) | abstract: an additive, proper-motion-equivariant, continuous map from the convex bodies of E^d to E^d is the Steiner point. Supports the characterization | OK |
| [Sc] | Quart. J. Math. Oxford (2) 40 (1989), no. 157, 111–117: Zbl 0671.52001 | as for [Eg] | OK |
| [Sh66] | Canad. J. Math. 18 (1966), 1294–1300 (DOI 10.4153/CJM-1966-128-4; read) | The paper cites it for the characterization by the three properties. In fact it proves an Euler-type identity for the Steiner points of the faces of a polytope, and, as Lemma (4), formula (5), the vertex formula s(P) = Σ_j v_j ψ(F_j^0, P) (ψ the external angle, i.e. σ(N(P, v))). The characterization is due to Shephard, J. London Math. Soc. 43 (1968), 439–444, for d = 2, and to [Sch71] for d ≥ 3 (Schneider's book, Notes for §3.4 of the 1st ed.; Schneider 1974: "proved, for d = 2, by Shephard [1968], and for general d by Schneider [1971]") | FIX (R3) |

**Verdict: PASS after R3.** The seven references written from memory are bibliographically correct. Rockafellar's Theorem
25.5, Schneider's Corollary 1.7.3 and his §§1.7, 4.2 and 5.4 are confirmed. [Gr] and [Ra] are confirmed through a survey that
cites them for the stated fact. The one substantive error is the attribution of the characterization to [Sh66], together with
the "these facts" pinpoint.

## Duty 4 — fixes F1–F3 of `audit_hostile.md`, novelty
- F1 (surface area only for d ≥ 3): applied in Proposition 7.4(c) ("for d ≥ 3, none in terms of the surface area"), in the
  remark after it (for d = 2 the perimeter bound of [NRY] holds and is sharp, so the restriction is necessary), and in the
  last sentence of §1.5. OK.
- F2 ("≤" for the supremum): Theorem 1.2(iii) states the strict inequality for each body and "B_d ≤ (d−1)/d + D_d",
  "B_3 ≤ 5/3 − √(2/3) = 0.8501701…"; the remark after the proof explains that strictness for each body gives only "≤", and
  that B_d < (d−1)/d + D_d is unknown (repeated in §9). "B_3 < 0.85017" occurs nowhere. OK.
- F3 (numerics): §8 lists 0.5850020, 0.6584288, 0.6658427, 0.6665843, 0.6666584, 0.6666658 and 0.6738765, 0.7423838,
  0.7492384, 0.7499238, 0.7499924, 0.7499992, in agreement with the corrected values and with the output (Duty 5). The
  optional remark of `audit_hostile.md` (Theorem 1.3 for every direction) is applied, and so is the optional closed form
  (5.2). OK.
- Novelty: "as far as we can tell" is used throughout, and §§1.3 and 1.6 agree with `audit_hostile.md` §4 (Theorem 1.4 and
  Proposition 7.4 described as immediate consequences of known results, (7.1) classical, Proposition 7.5 elementary, Theorem
  1.2(iii) "follows at once"). One inconsistency: §4 of `audit_hostile.md` rates Lemma B5 (= Lemma 4.1) "new as far as we can
  tell; likely folklore", while §1.6 lists Lemma 4.1 among the new results without the caveat. The row for Lemma 4.1 in
  `STATUS.md` has the same omission → R2.

**Verdict: PASS after R2.**

## Duty 5 — numerics
- `code/numerics.py` was copied to `/tmp/cmw_audit1/code/` (the script writes `numerics_output.txt` next to itself, so it
  must not be run in place by an auditor) and run there single-threaded (seed 2026): about one minute.
- The new `numerics_output.txt` is **byte-identical** to the committed `code/numerics_output.txt`.
- Every number in §8 of the paper was compared with the output: the table of D_d and D_d/γ_d (d = 2, 3, 4, 5, 10, 20, 100,
  200), 0.2016193, 0.2526923, 0.2516, 0.2521; the wedge values 0.5850020, …, 0.6666658 and 0.6738765, …, 0.7499992; the
  agreement "within 10^{-15}" (output 8.88e-16); the polygon figures 8·10^{-12}, 0.0006, 0.0251, 0.0049, 0.296, 0.217; the
  polytope figures 2·10^{-12}, 0.046, 0.098, 0.214; the MLB figures 1500, 763, 0.329, 0.250001. All agree (correctly
  rounded). The sample descriptions in §8 (3–11 points for polygons, 5–12 for polytopes, scales e^{±3}, 12 Nelder–Mead
  starts, rectangles parametrized by log side lengths, two angles and an offset) match the code. The values D_4 + 3/4 =
  0.9393457… and D_5 + 4/5 = 0.9923324… quoted after Theorem 1.2 also agree with the output, and with an exact computation
  (Duty 2, item 5).
- The claim in §8 that T and T^+ of a polytope are computed exactly is justified: on a slab between consecutive vertex
  levels the section is the Minkowski combination of the two end sections, so each width is affine there (it is both
  concave, by Lemma 2.4, and a maximum of affine functions).
- Cosmetic only (no change needed): the docstring says "about one minute", `STATUS.md` says "about 38 s"; line 357 of the
  script (`m_rhs = … = 1.0` followed by `m_rhs = 0.0`) is harmless.
- **Verdict: PASS.**

## Duty 6 — build, PDF, metadata, names
- Three `pdflatex` passes on a scratch copy (`/tmp/cmw_audit1/build/`): exit code 0 each time; `main.log` of the third pass
  has no `LaTeX Warning`, no `Package … Warning`, no undefined reference or citation, no `Overfull`/`Underfull` box, no
  "Rerun" request (the only matches of "warning"/"rerun" are the package banners of `infwarerr` and `rerunfilecheck`).
  Output: 18 pages, 476 723 bytes.
- Committed PDF versus rebuilt PDF: same size; `pdftotext -layout` of both is identical; `cmp` finds 64 differing bytes,
  all in the creation/modification dates and the document ID. So the committed PDF matches the source.
- Metadata of the committed PDF (`pdfinfo`): Title = the paper title, Author = "Curated by Paata Ivanisvili", Creator and
  Producer empty, no XMP stream; `strings` finds no TeX-engine banner (`\pdfsuppressptexinfo=-1` works).
- Author line: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, no affiliation, address or e-mail; it is printed as
  "Curated by Paata Ivanisvili" on p. 1 and in the even running heads.
- The required acknowledgement sentence (worded exactly as specified in the audit task) is present, under
  `\subsection*{Acknowledgments}` (the convention of the other papers in `paper/`), and is the last text before
  `\begin{thebibliography}`. A case-insensitive scan of `main.tex` and of the PDF text for company, laboratory, product,
  agent and software names, e-mail signs and code-hosting references finds nothing else.
- **Verdict: PASS.**

## Duty 7 — writing quality
The paper is written in precise, plain mathematical English. Statements are self-contained; conditional results are
labelled where they are stated; "as far as we can tell" is used consistently; the numerics are presented as evidence only.
Points to fix or consider:
- Overclaim in the abstract: "For bodies of revolution the sharp constant for the Steiner point and the centroid is 1/2 in
  every direction." Theorem 1.3 proves the bound for every direction but sharpness only for the direction of the axis. For
  directions orthogonal to the axis the left-hand side is 0 for every body of revolution, since s(K) and c(K) lie on the
  axis (proof of Theorem 1.3). So read direction by direction, the sentence is false → R1.
- The abstract speaks of "the conjecture that (2d−3)/(2d−2) is the right value"; the paper states no conjecture, only
  Problem 6.4 → O1.
- O2–O5 as listed in Duty 1 and Duty 2.

**Verdict: PASS after R1.**

## Required changes (exact replacement text)

**R1 (abstract, `main.tex` line 48).** Replace
`For bodies of revolution the sharp constant for the Steiner point and the centroid is $\frac12$ in every direction.`
by
`For bodies of revolution, $|\ip{s(K)-c(K)}u|<\frac12w_K(u)$ for every direction $u$, and the constant $\frac12$ is sharp for the direction of the axis.`

**R2 (§1.6, `main.tex` line 216).** Replace
`As far as we can tell, the following results are new: Theorem~\ref{thm:main}, parts (i), (ii) and (iv) of Theorem~\ref{thm:boundary}, Theorem~\ref{thm:revolution}, the formula of Theorem~\ref{thm:section}, Lemma~\ref{lem:minkowski} and the reduction in Proposition~\ref{prop:reduction}.`
by
`As far as we can tell, the following results are new: Theorem~\ref{thm:main}, parts (i), (ii) and (iv) of Theorem~\ref{thm:boundary}, Theorem~\ref{thm:revolution}, the formula of Theorem~\ref{thm:section} and the reduction in Proposition~\ref{prop:reduction}. Lemma~\ref{lem:minkowski} is an elementary estimate of Brunn--Minkowski type; we have not found it in the literature, but it may well be known.`
In `STATUS.md`, row "Lemma 4.1, Cor. 4.2", replace "NEW as far as we can tell" by "new as far as we can tell; likely
folklore".

**R3 (§1.2, `main.tex` line 81, and the bibliography).** Replace
`For a polytope $P$ this gives $s(P)=\sum_v\sigma(N(P,v))\,v$, the sum over the vertices $v$ of $P$, where $N(P,v)$ is the set of outer unit normals of $P$ at $v$. The Steiner point is continuous in the Hausdorff metric, Minkowski additive and equivariant under rigid motions, and it is characterized by these three properties \cite{Sh66,Sch71}; see \cite[Sections~1.7 and~5.4]{Sch} for these facts and for its interpretation as a curvature centroid.`
by
`For a polytope $P$ this gives $s(P)=\sum_v\sigma(N(P,v))\,v$, the sum over the vertices $v$ of $P$, where $N(P,v)$ is the set of outer unit normals of $P$ at $v$ (see \cite[formula~(5)]{Sh66}). The Steiner point is continuous in the Hausdorff metric, Minkowski additive and equivariant under rigid motions, and it is characterized by these three properties \cite{Sh68,Sch71}; see \cite[Section~1.7]{Sch} for the definition, the additivity and the equivariance, and \cite[Section~5.4]{Sch} for its interpretation as a curvature centroid.`
and add after `\bibitem{Sh66}…`:
```
\bibitem{Sh68}
G.~C. Shephard, \emph{A uniqueness theorem for the Steiner point of a convex region}, J. London Math. Soc. \textbf{43} (1968), 439--444.
```
(data checked against Crossref, Schneider's book and Schneider 1974). Update the reference list of `STATUS.md` (15 items;
[Sh66], [Sh68], [Sch71], [Sch], [Ro], [Ra], [Gr], [Ga] checked as in Duty 3). Rebuild the PDF afterwards (three passes,
same metadata).

Test: R1–R3 were applied verbatim to a scratch copy (`/tmp/cmw_audit1/build_fix/`, script
`/tmp/cmw_audit1/code/apply_fixes.py`). Three `pdflatex` passes give exit code 0, no warning, no undefined reference, no
over- or underfull box, 18 pages, and unchanged metadata (Author "Curated by Paata Ivanisvili", empty Creator and Producer).

## Optional changes
- **O1 (abstract).** "we reduce the conjecture that $\frac{2d-3}{2d-2}$ is the right value to an inequality for boundary
  centroids" → "we reduce the question whether $\frac{2d-3}{2d-2}$ is the right value to an inequality for boundary
  centroids".
- **O2 (line 155; title of Proposition 3.4).** "So $T$ is the largest peak time of the widths of the cross-sections" → "So
  $T$ is the supremum of the peak times of the widths of the cross-sections"; title "the Steiner point and the largest peak
  time" → "the Steiner point and the peak times". (T is defined as a supremum; τ is only shown to be measurable, and the
  supremum is not shown to be attained, although it is for polytopes.)
- **O3 (line 212).** "For $d=2$, (ii) is a restatement of the perimeter bound of Theorem~\ref{thm:NRY}" → "For $d=2$, (ii)
  is the perimeter bound of Theorem~\ref{thm:NRY}, with strict inequality,".
- **O4 (notation).** In the proof of Theorem C (line 711) write $g(s)=a(w-s)$ with $a>0$, instead of κ (which also denotes
  the volume κ_k of the unit ball, and κ_{d−2} in the proof of Proposition 6.3). In Proposition 7.5(d) (lines 774–775) write
  e.g. $t_\Sigma=\sum_it_i$ instead of $\bar t$ (a bar suggests an average).
- **O5 (§9, item 1).** After "then the proof of Proposition~\ref{prop:reduction} gives $b_1\ge\theta T$ for every normalized
  body and $B_d\le1-\theta$" add "(by Proposition~\ref{prop:wedgeB}, only $\theta\le\frac1{2(d-1)}$ can occur)".
- **O6 (after Theorem 1.2 and §9).** "numerically" / "by the numerical values of $D_4$ and $D_5$" could say that the
  maximizers of $f_d(\ell_\lambda)$ are roots of explicit polynomials in λ, so the values are exact up to rounding (I
  confirmed 3/4 + D_4 = 0.9393457… and 4/5 + D_5 = 0.9923324… by exact root isolation).
- **O7 ([Ra]).** The JFM record spells the title "Über eine Erweiterung des Begriffes der konvexen Funktionen mit einer
  Anwendung auf die Theorie der konvexen Körper"; the current spelling is a common variant, so the change is optional.
- **O8 (`STATUS.md`).** "about 38 s" against "about one minute" in the script's docstring (cosmetic).

## Final verdict
**PASS WITH MINOR REVISIONS** — required R1 (abstract: bodies of revolution are sharp only along the axis), R2 (Lemma 4.1:
"may well be known"), R3 (characterization of the Steiner point: cite Shephard 1968 and Schneider 1971, not Shephard 1966;
fix the pinpoint in Schneider's book; add the [Sh68] entry); optional O1–O8.

## Re-review (round 1)
Audited: `main.tex` md5 9533aa7797033bf5b4ed049f94cb81bc and `main.pdf` md5 d36da2c1c73c5c8b0f3c8ac5d0af05c8, compared with the
pre-round source `/tmp/cmw_before_rev.tex` (md5 303a5e5b47353d2ece54295897500d4a). The diff consists of 11 changed lines (48,
81, 157, 213, 216, 356, 377, 706, 772, 774, 785) and 3 added lines (the [Sh68] entry). All of them are listed in Round 1 of
`REVISIONS.md`; nothing else changed. Scratch: `/tmp/cmw_audit1/build_r1/`.

Inserted text:
- Abstract: my R1 verbatim, and my O1 ("the question whether"). Correct.
- §1.2: my R3 verbatim, with the [Sh68] entry as proposed. I re-checked [Sh66, formula (5)] against the source: Lemma (4),
  formula (5) is the vertex formula s(P) = Σ_j v_j ψ(F_j^0, P), with ψ the external angle, i.e. σ(N(P, v)). Correct.
- §1.6: my R2 verbatim, with "parts (i) and (iv) and the lower bound in (ii) of Theorem 1.2". Correct: the upper bound
  B_d ≤ 1 is the trivial one, and the sentence agrees with §4 of `audit_hostile.md`.
- Line 157 and the title of Proposition 3.4 ("supremum of the peak times"; "the peak times"). Remark 3.5 ("involves the
  supremum of the peak times over all directions, not their average"). Correct: Proposition 4.3 gives c_1 ≥ T/d, and no
  averaged centroid bound is available.
- Line 213 ("the perimeter bound of Theorem A in strict form"). Correct: Theorem 1.4(ii) with M_2 = π/12 gives
  |c(∂K) − c(K)| < perimeter/12, while Theorem A gives ≤.
- Proof of Proposition 7.3 ("the latter tends to |f_d(ℓ)|, and |f_d(ℓ)| = f_d(ℓ) because I_1² ≤ I_0I_2 by the
  Cauchy–Schwarz inequality"). Correct: ⟨c(K_ε), e_1⟩ = I_2/I_1 and ⟨c(∂K_ε), e_1⟩ → I_1/I_0, so the limit is |f_d(ℓ)|;
  f_d(ℓ) = (I_0I_2 − I_1²)/(I_0I_1) ≥ 0 by Cauchy–Schwarz applied to ℓ^{(d−2)/2} and tℓ^{(d−2)/2}.
- Proposition 7.5(d): t_Σ is used both in the definition and in the display, and no t̄ is left. Line 785 ("the bodies that
  approach the supremum in Theorem 1.4") is correct, since the supremum is not attained.

Build and PDF:
- Three `pdflatex` passes on a scratch copy all exit with code 0. The log has no warning, no undefined reference or
  citation, no over- or underfull box and no rerun request. The output has 18 pages.
- The committed PDF has the same size as the rebuild (477 367 bytes) and identical `pdftotext -layout` output. All 62
  differing bytes lie inside the CreationDate, ModDate and ID entries, so the committed PDF matches the source.
- Metadata: Author "Curated by Paata Ivanisvili", empty Creator and Producer, no XMP stream, no TeX-engine banner. The title
  is unchanged.
- Unchanged: the author line (line 38), the `\hypersetup` line (line 5), and the acknowledgment sentence (lines 817–818),
  which is still the last text before the bibliography.

**Verdict (round 1): PASS.**
