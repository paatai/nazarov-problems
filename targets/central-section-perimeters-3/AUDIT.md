Curated by Paata Ivanisvili

# AUDIT — target `central-section-perimeters-3` (N114; 22 December 2026, PT)

**State (22 December 2026, 08:26 PT): parts 1, 2 and 3 are VERIFIED (hostile audit and blind reconstruction, level 1, both positive for every part). N114 stays partial: the question for a general convex body that is not close to a ball is open.**

| Part | Constructor | Content | On the sheet N114 |
|---|---|---|---|
| 1 | `constructor_A.md` | local theorem in ℝ³; stability for two bodies | Theorems 1 (n = 3) and 2 |
| 2 | `constructor_A2.md` | polars of zonoids and a neighbourhood of this class, ℝ³ | Theorem 3 |
| 3 | `constructor_A3.md` | local theorem in ℝⁿ, n ≥ 3 | Theorem 1 |

Parts 2 and 3 come first in this file; the record of part 1 (07:16 PT) follows unchanged.

---

# Parts 2 and 3 (recorded 22 December 2026, 08:26 PT)

## Statements
K is an origin-symmetric convex body, B the unit ball, per_K(u) the perimeter of K ∩ u^⊥ (n = 3), avg the mean over S², D = avg|∇log ρ_K|².

- **Theorem 4.** K ⊂ ℝ³, K° a zonoid (equivalently, K is the unit ball of a three-dimensional subspace of L¹), per_K constant ⇒ K is a ball.
- **Theorem 5.** There is ε′ > 0 such that K = B whenever per_K ≡ 2π and the Hausdorff distance of K from some body of this class is at most ε′.
- **Proposition 6** (criterion). per_K ≡ 2π and avg(1/ρ_K) ≥ 1 + ½D ⇒ K = B.
- **Theorem 7.** For every n ≥ 3 there is ε_n > 0 such that every K ⊂ ℝⁿ with (1−ε_n)rB ⊂ K ⊂ (1+ε_n)rB for some r > 0, all of whose sections by hyperplanes through the origin have the same surface area, is a ball.
- **Corollary 8.** The same for the sections by i-dimensional subspaces, 2 ≤ i < n, with ε_{n,i} > 0.

Numbering here as in the constructor files. On the sheet: Theorem 7 with Corollary 8 is Theorem 1 (it contains the local theorem of part 1), Theorems 4 and 5 are Theorem 3.

## Files
| File | md5 | State |
|---|---|---|
| `constructor_A2.md` | `2252f4d93381babaf41609a6eb102e4a` | the version that was checked |
| `constructor_A2.md` | `0700fc6b44fe0fea3b83e20836d9dfe1` | now: the same text and "Errata after the audit" |
| `constructor_A3.md` | `449a548f910592f13e1a6649931f8254` | the version that was checked |
| `constructor_A3.md` | `0f0f5eaab37f317e7d46c997faa4d016` | now: the same text and "Errata after the audit" |
| `blind_statements_A2.md` | `d3c1938ee084281f0371f64464ad101f` | statements given to the blind reader |
| `blind_statements_A3.md` | `7375c587adbbbc304a613f5d60f74069` | statements given to the blind reader |
| `audit_hostile_A2.md` | `ac5c40a8a4af4a7eb538a8042d477649` | final, 08:14 PT |
| `audit_hostile_A3.md` | `a396639a219a67aba760001297dfbba5` | final, 08:14 PT |
| `blind_reconstruction_A2.md` | `3ea8c85ab437320169b375112de6e8a6` | final, 08:01 PT |
| `blind_reconstruction_A3.md` | `2d4b2211c3dca4fde170c564f0d89b58` | proofs complete, 08:13 PT (the version of the record and of the third reading) |
| `blind_reconstruction_A3.md` | `473feff39cbbf9b3fff4b47ab2fbd00c` | final, 08:35 PT: section on literature and a check for n = 4 added, proofs unchanged |

Programs: `code_A/verify_theorem4.py` (md5 `ef5f7e3c8bf00cbe0a935b9529eee849`; rigorous, used in the constructor's proof of Theorem 4), `code_audit_A2/verify_own.py` (rigorous, own program of the auditor for the same inequalities), `code_blind_A2/rigorous.py` (rigorous; replaced by the proof by hand below). Evidence only: the other files of `code_audit_A2/`, `code_audit_A3/`, `code_blind_A2/`, `code_blind_A3/`.

## Checks
| Claim | Constructor | Hostile audit (08:14 PT) | Blind reconstruction, level 1 |
|---|---|---|---|
| Theorem 4 | proof, computer-assisted | VALID | VALID, own complete proof (08:01 PT) |
| Theorem 5 | proof | VALID | VALID, own complete proof |
| Proposition 6 | proof | VALID | VALID, own complete proof |
| Theorem 7 | proof | VALID | VALID, own complete proof, all n ≥ 3 at once (08:13 PT) |
| Corollary 8 | proof | VALID | VALID |

*Disclosures of the blind reader.* Opened: the statement files, the rules and own files; nothing else in the target folder. No hints were used (level 1).

**The two proofs of Theorem 4.** In both, the generating measure ν ≥ 0 of ‖·‖_K is the test measure; for zonoids this gives avg(1/ρ) ≥ 1 + ½D. The opposite inequality, for every K with per_K ≡ 2π, is proved in two ways.
- Constructor: a pointwise inequality on S² with three parameters; it is reduced to three inequalities for explicit functions of one or two variables on compact sets, which are proved by interval arithmetic.
- Blind reader: a planar inequality for each section M, per(M°) ≤ 2π + ∮(h′/h)²dθ if per(M) = 2π and h_M ≥ 0.57, then the mean over all sections. One inequality in one real variable is needed. **The sheet has this proof.**

**The two proofs of Theorem 7.** Constructor: the test function 𝒞⁻¹(1/ρ), an exact formula for (Δ+n−1) of the remainder with 2×2 minors of the Hessian, and a bound of R⁻¹ up to a logarithm. Blind reader: the test function 𝒞⁻¹ of a mollification of log ρ, weights in the cosine transform, and the mollification length c·avg|∇log ρ|²/sup|∇log ρ|². The sheet has the constructor's proof.

## Third reading of the blind proofs (by the author of the hostile audits, 08:14–08:19 PT, line by line): VALID
1. `blind_reconstruction_A2.md`, Lemma 1 (0.57B ⊂ K ⊂ (π/2)B): the disc cut by a strip has the perimeter 4R(α + cos α); two points of length R over orthogonal directions, |⟨p₁,p₂⟩| ≤ r²; g(α) = √2α + (√2−1)cos α − √(1+sin²α) is increasing and g(0.54) = −0.00548 < 0, so α > 0.54 and r > 0.5778.
2. Lemma 2 (planar inequality): Wirtinger's inequality for the period π; the difference of the two sides is 2μ² + μB(v) + P(v) with B = 6v − 7(e^v−1), P = 4v² − 2(e^v−1) − (e^{−2v}−1); so 8P > B² is needed for log 0.57 ≤ v ≤ log(π/2), v ≠ 0.
3. ∮(h′/h)²dθ = ∮(N′/N)²dφ: both are ∫_{∂M}ds/h − 2π. Mean over u: ∫∫N = 2π∫N, ∫∫(∂_τw)² = π∫|∇w|².
4. `blind_reconstruction_A3.md`: normalisation, Lemmas 1–3, the choice δ = c₀E²/G, the final coefficient −3/(8n) + o(1).

**Proof by hand of 8P > B²** (replaces the program `rigorous.py`; written by the third reader, so it has one author; the program is an independent confirmation).
- v = −s, 0 < s ≤ s₀ = −log 0.57 = 0.56212. P/s² = 1 − Σ_{k≥3}(2^k + 2(−1)^k)s^{k−2}/k! is decreasing; B/s = −6 + 7(1−e^{−s})/s is decreasing from 1 to −0.64526. For s ≤ ¼: 8P/s² ≥ 5.59 > 1 ≥ (B/s)². For ¼ ≤ s ≤ s₀: 8P/s² ≥ 1.1656 > 0.4164 ≥ (B/s)².
- 0 < v ≤ v₁ = log(π/2) = 0.45159. |B|/v = 1 + 7Σ_{k≥2}v^{k−1}/k! is convex, from 1 to 2.848. P/v² = 1 + v − ¾v² + ¼v³ − (11/120)v⁴ + …; from ¼v³ on the terms alternate and decrease in modulus (quotients at most 0.37v), so 8P/v² ≥ 8 + 8v − 6v². The function √(8 + 8v − 6v²) is concave, from 2.828 to 3.223. A concave function that is larger than a convex one at both ends is larger in between.

## Fixes demanded by the audits
All are listed in the errata of the constructor files; no theorem and no step of a proof changes.
- Part 2: F1 (positivity of 𝒯 for all convex bodies, which was labelled open with numerical support, is false), F2 (sufficiency of 𝒯(K) ≥ −cD was stated without proof), F3 (print the parameters of a formula), F4 (a remark needs the hypothesis "K° is a zonoid"; elementary form of Proposition 6), F5 (examples; reference for ℓ_p ⊂ L¹), F6 (polar projection bodies).
- Part 3: G1 (independence of the local theorem for n = 3), G2 (formula of Section 7, item 2), G3 (Lemma 2 for even m), G4 (a trace in (5.1)), G5 (numerical values, sign of 𝒯).

## Remarks with one reader only (not on the sheet)
𝒯(K) denotes the difference that has to be nonnegative in the method of part 2 (`constructor_A2.md`, Section 6; for per_K ≡ 2π, 𝒯(K) ≥ 0 is equivalent to the hypothesis of Proposition 6).
1. 𝒯(K₀) = 0 if K₀ is the ball with finitely many disjoint pairs of opposite caps cut off, and **𝒯 takes negative values near such bodies**. Example: K₀ = B ∩ [−c,c]³, and in K_ε the unit sphere is replaced by the surface 1 + ε(x₁⁴+x₂⁴+x₃⁴−3/5). The derivative of 𝒯(K_ε) at ε = 0 is 1.6358·10⁻² for c = 0.75 and 3.3213·10⁻² for c = 0.72; at ε = −0.01 the values of 𝒯 are −9.5·10⁻⁵ and −2.56·10⁻⁴, the latter equal to −3.1·10⁻⁵·8πD. These bodies do not have constant section perimeters. So the inequality of Proposition 6 does not hold for all convex bodies, and the open case needs the equation once more. (`audit_hostile_A2.md`, Section 5; `code_audit_A2/negative_T.py`.)
2. If per_K ≡ 2π and 𝒯(K) ≥ −(8π/200)D, then K = B (`code_audit_A2/verify_variant.py`, rigorous). So a lower bound of this form for all convex bodies would answer N114.

## Known and new
- *Known.* The generating measure of the polar body as test measure (Busemann–Petty problem and its variants); the classes "polar of a zonoid", "unit ball of a subspace of L¹", "polar projection body" are equal (Minkowski, Bolker, Koldobsky); analytic deformations of the ball in all dimensions (Rusu 2008, Theorem 7), who also conjectured the global statement for all n and i (thesis, Conjecture 2); Theorem 7 and Corollary 8 confirm this conjecture near the ball; origin-symmetric polytopes among themselves in ℝⁿ (Yaskin 2010).
- *New as far as we can tell.* Theorems 4, 5, 7, Proposition 6, Corollary 8. Searches of 22 December 2026 in both hostile audits.

## What stays open
1. N114 for a convex body that is neither close to a ball nor close to the polar of a zonoid. For per_K ≡ 2π exactly the inequality avg(1/ρ_K) ≥ 1 + ½D is missing.
2. The same question in ℝⁿ, n ≥ 4, not close to a ball.
3. Uniqueness for two convex bodies in ℝ³ that are both close to B in the Hausdorff metric only.

## Record
Sheet N114 (8 pages): new head line; Section 3 with a summary, Theorem 1 (all dimensions; contains the former Theorem 1), Theorem 2 (unchanged), Theorem 3 (global), proofs, credits, earlier results, open part; two references added. The former remark "a second proof of Theorem 1" is left out, since Theorem 1 now has a proof of its own. `constructor_A2.md`, `constructor_A3.md`: errata. `catalog/openness/D_convex.md`: one line in the block P137-Q3. Index entry prepared for N114. Sheet N115: no change needed (it refers to Theorem 2 of the sheet N114, whose number is unchanged).

---

# Part 1 (recorded 22 December 2026, 07:16 PT): the local question; two-body version for N115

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
