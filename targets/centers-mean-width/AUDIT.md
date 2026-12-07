# AUDIT — target centers-mean-width (P139-Q3, problem N121)

## Claims under audit (constructor A, finished 2026-12-07 09:11 PT; `constructor_A.md`)
- B6: S_d := sup ⟨s(K) − c(K), u⟩/w_K(u) = (d−1)/d for every d ≥ 2 (Steiner point vs centroid, width normalization), not attained; wedges extremal.
- B1 (Steiner cross-section formula), B2 (S_2 = B_2 = 1/2), B3 (wedge lower bounds), B4 (bodies of revolution: 1/2), B5 (volume lemma),
  B7 ((2d−3)/(2d−2) ≤ B_d ≤ 1; B_3 < 0.8502 conditional on MRTY), B8 (B_d reduced to the open lemma MLB).
- A1–A5: mean width — M_d = D_d/γ_d (upper bound conditional on MRTY Thm 1.1, an unrefereed preprint), M_3 = 2 − (2/3)√6; M_d ≍ √d unconditionally;
  other sizes; explicit families in ℝ³ (thin cones give only 1/6).

## Launched (2026-12-07 09:11 PT)
- Hostile audit (all claims + literature): bc-b286eed6… → `audit_hostile.md`.
- Blind reconstruction A, level 1 (`blind_statements_A.md`: A1 = B2, A2 = B6, A3 = B3 + B7 unconditional part, A4 = B4): bc-eaf5ff6b… → `blind_reconstruction_A.md`.
- Blind reconstruction B, level 1 (`blind_statements_B.md`: B1 = A1, B2 = A2, B3 = A3, B4 = A5): bc-ac17bfa1… → `blind_reconstruction_B.md`.

## Blind reconstruction B, level 1 (bc-ac17bfa1…, `blind_reconstruction_B.md`), finished 2026-12-07 09:28 PT — recorded by the coordinator
From `blind_statements_B.md` only, own proofs. **All four claims VALID**; B1, B3, B4 do not use the unrefereed diameter bound, and in B2 only the
upper bound does:
- B1 (A1): K contains a segment of length diam K; width is monotone under inclusion; a unit segment has mean width γ_d; strict for bodies.
- B2 (A2): lower bound (unconditional) via bodies {0 ≤ t ≤ 1, ‖y‖_∞ ≤ εℓ(t), 0 ≤ z ≤ ε²t}: centroid t = I₂/I₁, boundary centroid → I₁/I₀, mean width →
  γ_d; upper bound from the diameter bound plus strict B1 (non-attainment); D₃ = 1 − √(2/3), M₃ = 2 − (2/3)√6; d ≥ 3 conditional on the unrefereed
  preprint; d = 2 follows from the refereed planar result (M₂ = π/12).
- B3 (A3): ℓ ≡ 1 gives 1/6; c(∂K) ∈ K and Minkowski–Radon give (d/(d+1)) diam, then B1; γ_d ≍ d^{−1/2}.
- B4 (A5): cones, double cones (base at β), and the specific tetrahedra conv{(0,±ε,0),(1,0,0),(1,0,ε²)} give 1/6, |2β−1|/6, 1/3; other thin
  tetrahedra give 1/6 or 0; every tetrahedron satisfies |⟨c − c(∂T),u⟩| ≤ w_T(u)/6, so 1/3 is the supremum over tetrahedra (wording fix: "thin
  tetrahedra give 1/3" holds only for the specific family).

## Blind reconstruction A, level 1 (bc-eaf5ff6b…, `blind_reconstruction_A.md`), finished 2026-12-07 09:43 PT — recorded by the coordinator
From `blind_statements_A.md` only, own proofs. **All four claims VALID** (A1 = B2, A2 = B6 with the refined form, A3 = B3 + unconditional B7,
A4 = B4, even strict):
- Shared Lemma 1 (antipodal pairing of support points): x(θ)₁ + x(−θ)₁ ≤ 1 + T, hence ⟨s,u⟩ ≤ (1+T)/2.
- A2: Lemma 2a — A(t)/(τ−t)^{d−2} is nondecreasing on [0,τ) for **every** maximizer τ of a section width t ↦ w_{K_t}(v) (Minkowski sum with a
  segment of K_τ realizing the width; each chord of K_s parallel to that segment has v-extent ≤ w_{K_s}(v)); then ⟨c,u⟩ ≥ T/d by Chebyshev;
  strictness from s ∈ int K; wedges conv({0}×B^{d−2}×[0,n²], {1}×{0}×[−n,n²+n]) give (d−1)/d.
- A1: the s–c part is A2 with d = 2; c(∂K) via a Crofton formula and a shear, reduced to a chord lemma (concavity of a projection length); tall
  trapezoids are sharp. A3: upper bound trivial; wedges with base radius n, slope n², length n³ give (2d−3)/(2d−2). A4 (strict): section
  volumes increase up to the peak; frusta are sharp.
Coordinator's check of the caveat (§8.1 of the blind file): the refined form is false if T is read with support functions h_{K_t}(v) (oblique
cones), true with widths. `constructor_A.md` uses widths (w_t(ω) = G_ω(t) + G_{−ω}(t)), so no conflict. Definitions of T differ: the constructor
takes T_S = sup of the *smallest* width maximizers, the blind file T_L = sup of the *largest* (T_S ≤ T_L). Hence the centroid half c₁ ≥ T/d is
verified in the stronger form with T_L (Lemma 2a holds for every maximizer); the Steiner half is blind-verified with T_L, while the constructor's
stronger s₁ ≤ (1+T_S)/2 (Lemma B1'' + (P1)) awaits the hostile verdict. The main claim S_d = (d−1)/d follows from either pair.
Status: A1–A4 (= B2, B3/B7 unconditional, B4, B6) and B1–B4 of blind B (= A1, A2, A3, A5) blind-verified; hostile audit (bc-b286eed6…) running.

## Hostile audit (all claims + literature; bc-b286eed6…, `audit_hostile.md`), finished 2026-12-07 09:48 PT — recorded by the coordinator
**No fatal error.** VALID: A1, A2, A3, A5, B1 (cross-section formula confirmed to 7e-14 with closed-form arc integrals), B2, B3, B4 (the bound
holds for every direction), B5, B6 (key argument and strictness checked; adversarial searches never broke the refined bounds — best gap found
0.654 < 2/3), B8 (as a reduction; MLB open, a flat-limit search found nothing below 1/4). VALID WITH FIXES: A4 (F1: "surface area^{1/(d−1)}"
only for d ≥ 3; for d = 2 the sharp perimeter/12 bound of NRY holds), B7 (F2: only B_d ≤ (d−1)/d + D_d for the supremum; B_3 ≤ 0.8501701 < 0.8502,
not "< 0.85017"); F3 cosmetic numerics in B3. MRTY = arXiv:2611.11635 (v1 only, unrefereed); every use of its Thm 1.1 is correctly tagged
conditional (A2(ii), A3 limit, A4(a),(b) upper bounds: diameter form; B7: width form); its localization step should be checked by a referee.
Literature: A1 classical; A2–A4 immediate corollaries of known results; B1–B6 and B8 new as far as we can tell (B7 a new conditional
corollary). Not read in full: Grünbaum 1963, Schneider's notes, Bose–Roy 1935.

## Coordinator's conclusion (2026-12-07 09:48 PT)
- **VERIFIED (hostile + blind):** B6 — sup ⟨s(K) − c(K), u⟩/w_K(u) = (d−1)/d for every d ≥ 2, not attained, wedges extremal (blind A, A2); B2 —
  S_2 = B_2 = 1/2 (blind A, A1); B3 + unconditional B7 — (2d−3)/(2d−2) ≤ B_d ≤ 1 (blind A, A3); B4 — bodies of revolution 1/2 (blind A, A4);
  mean width (blind B): A1 (|c − c_∂| < (D_d/γ_d)·mean width ⇐ diameter bound), A2 lower bound M_d ≥ D_d/γ_d unconditional, M_d = D_d/γ_d and
  M_3 = 2 − (2/3)√6 conditional on MRTY Thm 1.1 for d ≥ 3 (d = 2: π/12, known), A3 M_d ≍ √d unconditional, A5 explicit families.
- Hostile-only (immediate corollaries / conditional): A4 (with F1), B7 (with F2), B1, B5, B8 (reduction).
- **N121: PARTIAL** — the question asks for sharp constants for all natural size functionals and pairs of centres; settled here: the pair
  (Steiner point, centroid) with width normalization in every dimension, (Steiner point, boundary centroid) in the plane, and the mean-width
  constant (conditional on an unrefereed preprint for d ≥ 3). Open: B_d for d ≥ 3 (reduced to MLB), unconditional M_d for d ≥ 3, other pairs.

