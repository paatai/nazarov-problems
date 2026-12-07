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

