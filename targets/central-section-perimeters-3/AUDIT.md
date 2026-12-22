Curated by Paata Ivanisvili

# AUDIT — target `central-section-perimeters-3` (N114, the local question; two-body version for N115; 22 December 2026, PT)

## Verdict (22 December 2026, 07:16 PT): VERIFIED — the local form of N114 is answered; N114 stays partial
Definitions: K ⊂ ℝ³ is an origin-symmetric convex body, ρ_K its radial function, per_K(u) the perimeter of K ∩ u^⊥, B the closed unit ball.

- **Theorem 1.** There is an absolute ε₀ > 0 such that every K with (1−ε₀)rB ⊂ K ⊂ (1+ε₀)rB for some r > 0 and with constant per_K is a ball. No smoothness is assumed.
- **Theorem 2.** There are absolute ε₀ > 0 and C such that, if ρ₁ ∈ C², ‖ρ₁−1‖_{C²} ≤ ε₀ and (1−ε₀)B ⊂ K₂ ⊂ (1+ε₀)B, then C⁻¹‖E‖_{H^{1/2}} ≤ ‖ρ₂−ρ₁‖_{L²} ≤ C‖E‖_{H^{1/2}} with E = per_{K₂} − per_{K₁}. So equal perimeters imply K₁ = K₂.
- **Corollary 3.** (a) Among the origin-symmetric convex bodies with constant per_K the balls form an open and closed set in the Hausdorff metric. (b) For n ≥ 3: K ⊂ ℝⁿ close to a ball, all sections by two-dimensional subspaces of the same perimeter ⇒ K is a ball.
- **Remark (sharpness).** The second inequality of Theorem 2 fails if K₁, too, is only Hausdorff-close to B: K₁ = B without two opposite caps, K₂ = K₁ with flat cones of height h on the two facets; ‖ρ₂−ρ₁‖_{L²} ≥ ch, ‖E‖_{H^{1/2}} ≤ C′h².

Theorem 1 answers Problem 3 of the survey of Alfonseca, Nazarov, Ryabogin and Yaskin (2023) in the form that the survey asks for explicitly: "We do not know the answer to any of these questions even in a small neighborhood of the unit ball" (closeness: Hausdorff distance, §2 there). The global question is open.

## Files
| File | md5 | State |
|---|---|---|
| `constructor_A.md` | `77900d5167c947e8f8303915b5237be0` | the version that was checked (06:19 PT) |
| `constructor_A.md` | `3b5b9991b2bfef90619ac99d6c858a21` | now: the same text and the section "Errata after the audit" |
| `blind_statements_A.md` | `d791bd025abfea352dae9de446c05834` | statements given to the blind reader |
| `audit_hostile_A.md` | `543f95c0a554b6d9393b426c4ed73403` | final, 06:47 PT |
| `blind_reconstruction_A.md` | `f7e728df28882db8900fd0ca0b8b2a3d` | final, 06:47 PT |

Programs (evidence only): `code_A/checks.py`, `code_audit_A/`, `code_blind_A/`. (`code_A/energy_*` belongs to later work.)

## Checks
| Claim | Constructor | Hostile audit A (06:47 PT) | Blind reconstruction A, level 1 (06:47 PT) |
|---|---|---|---|
| Theorem 1 | proof | VALID | VALID, own complete proof |
| Theorem 2 with the extra hypothesis ‖E‖_{C⁴} ≤ ε₀, second inequality | proof | VALID | VALID, own complete proof |
| Corollary 3 | proof | VALID | VALID (part (b); part (a) was not among the statements) |

| Claim | Author | Second reader |
|---|---|---|
| **Theorem 2 as stated above** (no hypothesis on ‖E‖_{C⁴}, two-sided estimate) | the blind reader (`blind_reconstruction_A.md`, Theorem 2′, Sections 1–8) | the author of the hostile audit, who is also the recorder; read line by line, 07:05–07:15 PT: **VALID** |
| **Remark (sharpness)** | the blind reader (Section 10) | the same: **VALID** |

So these two statements have one author and one reader; Theorem 1 and the weaker form of Theorem 2 have two independent proofs.

**What the second reader checked in the proof of Theorem 2′.**
1. Lemma 1: p″ + p ≥ 0 for p = 1/ρ₂ on great circles; |∇ρ₂| ≤ C√ε₀; (f∘γ)″ ≤ 2.
2. Lemma 2: the identification of the unit tangent bundle with SO(3); β²_{l,m} = π⁻¹q((l−|m|)/2)q((l+|m|)/2), rederived with the duplication formula; (l−|m|+2)(1+|m|) ≥ l+2; only even l; summation over m. Own computation for l ≤ 120: β_{l,m} ≤ (1+|m|)^{1/4}(1+l)^{−1/2} and β_{l,0} ≥ 0.80(1+l)^{−1/2}.
3. Lemma 3: the decomposition ½∇f⊗∇f = ag + sym∇ω, the two commutation formulas on S², the passage to Lipschitz f in W^{1,4}. Own test through the Funk transform: error 7·10⁻¹² (size 170).
4. Lemma 4: Taylor's formula, integration by parts with ρ₁ ∈ C², the bounds of the fibre derivatives of a and Q, invariance under τ ↦ −τ.
5. Lemma 5 (Jörgens' theorem for generalised solutions): correct. The sheet uses Lemma 6.1 of `constructor_A.md` instead (Alexandrov's theorem and superharmonic functions), which gives the same conclusion from the same hypotheses.
6. Lemma 6: (a) a sector of directions at the distance |∇f(x)|/8 to |∇f(x)|/4; (b) the scaling of all terms of the weak equation, the convergence, the contradiction at 0. K₁, K₂ and the point vary with k, so ε(δ), k(δ) depend on δ only.
7. Section 8: order of the constants δ → k(δ), ε(δ) → C₄ → ε₀; no circle.
8. Section 10: straight lines are extremals of the length, so the linear term vanishes over the facets. Own program: for ε = 0.02, ‖ρ₂−ρ₁‖₂/h → 0.2073 and ‖E‖_{H^{1/2}}/h² → 22.99, as in the report.

Programs of this reading: `code_audit_A/check_thm2prime.py`, `third_pass.py` (with outputs).

**The two proofs of Theorem 1.** Common: convexity gives |∇f|² ≤ C·(maximal function of f), and a blow-up leads to det D²Φ = 1 on the plane. Different: the constructor tests an exact identity with bump functions, and the nonlocal term is controlled by the decay of the kernel |⟨x,u⟩|⁻⁴ of the inverse cosine transform; the blind reader uses the function H with RH = ½∫(∂_τf)² and (Δ+2)H = |∇f|² − det∇²f, so that no kernel estimate is needed.

**Disclosures of the blind reader** (Section 14 of the report): the sheets N114 and N115 were read at 06:41 PT, after the first version with all proofs (06:31 PT). Two file names of the target folder were seen in lists of modified files (`MAIN_READY.txt`; at 06:47 PT, when the report was complete, `audit_hostile_A.md`); neither file was opened, and no hints were used.

## Fixes (hostile audit, Section 5)
F1 (credit to Alfonseca–Nazarov–Ryabogin–Yaskin, Adv. Math. 390 (2021), Section 6), F2 (the bound for k = 0 in Section 9.2), F3 (odd Taylor terms in Lemma 5.2(b)), F4 (wording of Corollary 3(a)), F5 (the rotation J in coordinates), F6 (sheet text), F7 (reference to a missing file). All are listed as E1–E7 at the end of `constructor_A.md`; no argument changes. The blind reader asked for no correction.

## Known and new
- *Known.* C¹ star bodies of revolution (Howard, Nazarov, Ryabogin, Zvavitch); analytic deformations of the ball (Rusu 2008); polytopes among themselves (Yaskin 2010); C²-close to the ball, and the failure without convexity (this project, `targets/central-section-perimeters`). Method: convexity with the maximal function near the ball (Alfonseca, Nazarov, Ryabogin, Yaskin 2021); blow-up with a Liouville theorem; Jörgens' theorem.
- *New as far as we can tell.* Theorems 1 and 2, Corollary 3, the remark. Searches of 22 December 2026: hostile audit (arXiv 20 queries and all titles of 17–22 December in five categories; works citing four papers; full-text and web searches), blind reader (arXiv, web).

## What stays open
1. N114 for bodies that are not close to a ball.
2. An explicit ε₀ (both proofs use compactness).
3. Uniqueness for two convex bodies that are both close to B in the Hausdorff metric only. By the remark it cannot follow from an estimate of the form of Theorem 2.

## Record
Sheet N114 (6 pages): new head line, restatement, item "Local version", Theorems 1 and 2 with proof, second proof of Theorem 1 (idea), credits, earlier results shortened, open part. Sheet N115 (5 pages): one sentence with a reference; the clause on bodies near the ball in the head line and items (1), (2) of "What remains open" adapted. `constructor_A.md`: errata. `catalog/openness/D_convex.md`: one line each in the blocks P137-Q3 and P137-Q4. Index entries prepared for N114 and N115.

## Out of date in earlier texts (not changed)
- `paper/central-section-perimeters/main.tex` (md5 `af30f4f6…`): l. 57 ("the second one remains open"), l. 88 (last sentence), l. 617 ("and so must the missing lemma"), ll. 632–662 (the existence question near the ball is answered, so the "missing lemma" (ML) holds; **the inequality (ML-X), l. 645 ff., is false** for pairs that are both only Hausdorff-close, by the remark above), l. 679 ("remains open").
- `paper/section-perimeters-nonuniqueness/main.tex` (md5 `d90d9ed5…`): l. 105 ("For convex bodies that are close to the ball only in the Hausdorff metric the uniqueness question remains open": now only if both are), l. 124 ("It remains open": the answer is positive also for bodies close to a ball in the Hausdorff metric).
