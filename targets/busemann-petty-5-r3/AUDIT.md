Curated by Paata Ivanisvili

# AUDIT — target `busemann-petty-5-r3` (N112, the fifth Busemann–Petty problem in ℝ³; 22 December 2026, PT)

**This file has two parts.** Part 1: `constructor_A.md` (sheet N112, item (xii)). Part 2, at the end: `constructor_A2.md` and `constructor_A3.md` (sheet N112, item (xiv)).

# Part 1: `constructor_A.md`

**What it is.** Four statements about all solutions K = −K ⊂ ℝ³ of h_K(u)·|K∩u^⊥| = C (all unit vectors u). No closeness to an ellipsoid and no symmetry is assumed; smoothness only in A. **The problem itself stays open in ℝ³** (and for 3 ≤ n < n₀). Earlier verified results on N112: `targets/volume-product-global`, `targets/busemann-petty-5-8`, `targets/busemann-petty-8-revolution`, `targets/busemann-petty-5-reductions`, `targets/volume-product-intersection-body` (an `AUDIT.md` in each).

## Claims

Notation: S_K is the surface area measure, f_K its density if it has one, F_K = (π/C)²f_Kh_K⁴; F_K = 1 for ellipsoids.

- **A.** If S_K is absolutely continuous and F_K ≤ 3/2 almost everywhere, then K is an ellipsoid. For a C² boundary: Gauss curvature at least 2/3 of the value for ellipsoids.
- **B1.** min_u h_K(u)|K∩u^⊥| ≤ ((2+(n−1)√(n+2))/(2(n+1)))·|K| for every origin-symmetric convex body K ⊂ ℝⁿ, n ≥ 2. **B2.** ¾|K| ≤ C < ((1+√5)/4)|K|. **B3.** 𝓔 ⊂ K ⊂ 1.285·𝓔 for an ellipsoid 𝓔.
- **C.** If K is not an ellipsoid, the group {T ∈ GL(3): TK = K} is finite, of order at most an absolute constant N₀ (not computed).
- **D.** Necessary conditions: D1 I(K°) ⊂ ΠK° ⊂ (π²/C)K and C²|K°| ≤ π²|K|; D2 the mean of F_K for the cone measure of K° is at least 1; D3 ∬|⟨u,v⟩|dS_KdS_K ≥ ½S_K(S²)².

## Files

| File | md5 |
|---|---|
| `constructor_A.md`, as audited | 2fd9d770433d27508d1224dfbc47c053 |
| `constructor_A.md` with the section "Errata after the audit" | dcfd3ec68648d87152321526641d29f0 |
| `audit_hostile_A.md` | 54a08245e190ee333308802a41dac3a7 |
| `blind_statements_A.md` | 45229a4e784a4751b24f06c1c77bd87e |
| `blind_reconstruction_A.md` | 481428b4683246e24bddaf8276c80118 |
| `NOTE.md` (what is missing for a full proof; not audited) | 926c4f2de24d77363198d455d2a76393 |

`code_A/`, `code_audit_A/`, `code_blind_A/` are evidence. `code_record/sheet_constants.py` checks the numbers that are printed on the sheet, in exact arithmetic.

## Checks

| Check | Time (PT) | A | B1, B2, B3 | C | D |
|---|---|---|---|---|---|
| Hostile audit (`audit_hostile_A.md`) | 12:33 | VALID | VALID; credit of Lemma 2 corrected | VALID, given its two inputs | VALID WITH FIXES (case of equality in D1, one reason) |
| Blind reconstruction, level 1 (`blind_reconstruction_A.md`; the hints were not opened) | 13:16 | PROVED, different proof | PROVED | PROVED | PROVED |

- **Two proofs of A.** The constructor's proof works in the isotropic position of K, uses ∫⟨∇X,∇Y⟩ ≤ 0 (X = C/(πh_K), Y = ρ_K²) and needs only the factor 1.285 (or 1.3) from B3. The blind proof begins with the position in which S_K is isotropic, uses ∫_Kh_{ΠK} ≤ C² and B2 to show that K is close to a ball, moves to the position in which ρ_K² has no harmonics of degree 2, and ends with a numerical verification of an elementary inequality in three parameters (204270 boxes, large margin). It does not use ∫⟨∇X,∇Y⟩ ≤ 0.
- The recorder is the hostile auditor. He opened the blind report only after his own report was frozen. He then read the blind proof of A (Lemmas 2–6) line by line, compared the program with the text, and ran `checks.py`, `claimA.py` and `claimA_second.py` again in a copy (same output). No gap was found. Section 6.5 of the blind report (one more proof of ∫_Kh_{ΠK} ≤ C²) was not checked line by line; the two proofs in `targets/busemann-petty-5-reductions` are.
- **Inputs.** The theorem on bodies of revolution (sheet, item (viii)): proof read again by the auditor for n = 3. Fei's inequality (sheet, item (x)(d)): our second proof read again by the auditor. The local theorem of Alfonseca, Nazarov, Ryabogin and Yaskin (2021): statement compared with the paper, proof not checked by us. Only C uses the local theorem.
- **Additions of the blind report:** D3 holds without the hypothesis that S_K is isotropic; the argument for B3 gives 1.2840 (the sheet keeps 1.285, the number that is used in the proof of A; no attempt was made to optimize it).
- **Remark of the auditor** (one check only, not on the sheet): B1 is strict for every K ⊂ ℝ³.

## Fixes

| Fix | Where applied |
|---|---|
| D1, case of equality: the printed condition is false for ellipsoids that are not balls | errata 1 |
| D1, inclusion I(K°) ⊂ ΠK°: the printed reason is not sufficient (the blind report gives the same short reason) | errata 2 |
| Lemma 2: credit to Bukh and Cox (2020), and to the calculation of König and Tomczak-Jaegermann (1994) for measures on the sphere; not to König, Lewis and Lin | errata 3; sheet, item (xii), proof of (a), and references |
| D1 (volume inequality) and D2 follow from known results | errata 4 |
| D2 and one sentence need that S_K is absolutely continuous | errata 5 |
| Item number, "it is enough that" for C² boundaries | sheet, item (xii) |

## What is on the sheet N112

Item (xii): B2, B3 and B1 as (a), A as (b), C as (c), each with a complete proof (that of the constructor, with the fixes). Items (x)(c), (x)(d), the paragraphs on open points and credits, and the head refer to it. Proposition D and `NOTE.md` are not on the sheet.

## Known and new

- **Known:** Lemma 2 (above); the position of smallest surface area (Petty 1961); the lower bound C ≥ ¾|K| (Fei 2026, unrefereed; proof checked, second proof on file); the pointwise inequality ⟨∇h_K,∇ρ_K⟩ ≥ ρ_K(h_K−ρ_K) is a direct consequence of polarity; it and its integrated form for solutions are in `paper/busemann-petty-high-dimensions`, Proposition `prop:nec`, for every n ≥ 3.
- **New as far as we can tell:** A; B1 as an inequality for h_K(u)|K∩u^⊥|, and so the upper bound in B2; the constant in B3; C; the inclusion ΠK° ⊂ (π²/C)K; D3. Searches: constructor, auditor (12:19–12:33 PT; arXiv, Crossref, web) and blind reader (after his proofs were saved; arXiv).
- B1 is an upper bound for a maximin problem that Martini, Mustafaev and Zarbaliev (2025) call "a challenging open problem". Theorem 4 of Martini and Mustafaev (Colloq. Math. 123 (2011)) would be stronger, but it is false for d = 3 (sheet, item (ix)).

## What stays open

The fifth Busemann–Petty problem in ℝ³: it is equivalent to C ≤ ¾|K| for all solutions, and we know C < 0.8091|K|. The value of N₀. The best constants in A and B3. The largest value of min_uh_K(u)|K∩u^⊥|/|K| in ℝ³: it lies between 0.75019 (item (ix)) and 0.80902 (B1). `NOTE.md` lists three inequalities, each of which would settle the problem; they are supported by numerical tests only.

## Earlier papers

No statement in `paper/busemann-petty-5`, `paper/busemann-petty-revolution`, `paper/busemann-petty-8` or `paper/busemann-petty-high-dimensions` becomes outdated by this target (searched for the constants 0.886, 1.3, 0.75019 and for the maximin problem).

## Verdict (22 December 2026, 13:45 PT): VERIFIED

Recorded on the sheet N112 (partial result, status unchanged) as item (xii). Not contained in a paper.

---

# Part 2: `constructor_A2.md` and `constructor_A3.md` (22 December 2026, 15:06 PT)

The status of the problem does not change: Problem 5 in ℝ³, and inequality (I) below for arbitrary bodies, stay open.

## 2.1. Results on record

Notation: 𝔼 is the mean over the unit sphere, h = h_K, ρ = ρ_K, A_K(u) = h_K(u)|K∩u^⊥|, w = log A_K; ν and ν° are the normalized cone measures of K (as a measure on normals) and of K°.

- **Theorem E.** For every convex body K ⊂ ℝ³ with 0 in its interior (not necessarily symmetric or smooth): 𝔼log(h/ρ) ≤ 𝔼|∇log h|², 𝔼log(h/ρ) ≤ 𝔼|∇log ρ|², and 𝔼|∇log ρ|² ≤ 2𝔼[(1+|∇log h|²)^(3/2) − 1]; the last one also with an additional term for every smooth test function Λ. The first and the third are equalities for the unit ball without a cap, the second for the convex hull of the unit ball and a point.
- **Theorem G.** For every n ≥ 3 there is ε_n > 0 (not computed) such that (I) 𝔼_ν°w ≥ 𝔼_νw, with equality only for ellipsoids, for all origin-symmetric convex bodies K with 𝓔 ⊂ K ⊂ (1+ε_n)𝓔 for an ellipsoid 𝓔. No smoothness is assumed.
- **Corollary.** Let K be such a body. If A_K is constant, or if dν = F(A_K)dν° with a nondecreasing function F ≥ 0, then K is an ellipsoid.
- **Theorem F** (n = 3: a solution of Problem 5 with 𝓔 ⊂ K ⊂ 1.001·𝓔 is an ellipsoid). Correct, but not a new result: item (xiii) of the sheet has the larger number 1.0012. On the sheet it is mentioned only as a second proof for n = 3, "with a number of the same size"; see 2.5.

## 2.2. Evidence

| statement | proofs | checks |
|---|---|---|
| Theorem E | two, written independently, with the same exact identities | hostile audit VALID; blind reconstruction (level 1) VALID |
| equality cases in E | two: auditor (finitely many disjoint caps), blind reader (one cap) | closed formulas, `code_record/sheet_xiv.py` |
| Proposition F′, Theorem F | two, with different estimates and a different proof of the position | hostile audit VALID; blind reconstruction (level 1) VALID |
| Theorem G, Corollary | two, different in the critical step (2.4) | hostile audit VALID; blind reconstruction (level 1) VALID |
| Theorem F with 1.0019 (2.5) | **one** (blind report, remarks in Sections 3 and 4) | **one** (recorder: line by line; constants in exact arithmetic) |
| lower bound in (I) (2.6) | **one** (auditor) | **none** beyond the auditor; the blind report has a related bound |

- Hostile audits: 14:18–14:38 PT. Blind reconstruction: 14:18–14:42 PT, all proofs on file at 14:30, the hints were not opened. The recorder is the hostile auditor; he opened the blind report after his reports were frozen, read all its proofs line by line and found no gap.
- *Disclosure of the blind reader:* he had written `paper/busemann-petty-high-dimensions` and knew `volume-product-global` (parts A, A2, A3) and `busemann-petty-5-linear`, and he was allowed to read `constructor_A.md`. He did not know the parts A4, A5 or any text on Theorems E, F, G.
- The outputs of `check_constants.py` and `check_identities.py` (`code_blind_A2/`) were reproduced.

## 2.3. Files

| file | md5 |
|---|---|
| `constructor_A2.md` | 052d65a8f1f750fc8ab90f44599e4aad |
| `constructor_A3.md` | f28874828603883890c1c2a9f52fa967 |
| `audit_hostile_A2.md` | 1ea0a68c3fb90959d739cefbafd2c214 |
| `audit_hostile_A3.md` | 4eb4cf4c1a357e73a20c5a89e3191fc1 |
| `blind_statements_A2.md` | b20e34b0abf5afb711e172d15f7d71e6 |
| `blind_statements_A3.md` | 083bec2845563cd476887649402fffb8 |
| `blind_hints_A2.md` | 9339b682984a681f241429b4c7f12fd2 |
| `blind_hints_A3.md` | 5daa7973709ac05a7b203a47a5ba0d4c |
| `blind_reconstruction_A2.md` | 64fd8f667b2f196514f025157456c3e3 |
| `NOTE_I.md` | 12184a8e6ac749e28a7492bb6791f66a |

The two constructor files are unchanged. The corrections are listed in 2.7. `code_A2/`, `code_audit_A2/`, `code_audit_A3/`, `code_blind_A2/` are evidence; `code_A2/check_theorem_F.py` belongs to the first proof of Theorem F, `code_blind_A2/check_constants.py` to the second one. `NOTE_I.md` (numerical report) was not audited.

## 2.4. The two proofs of Theorem G

Both expand 𝔼_ν°w−𝔼_νw to second order. The quadratic form is Σ(1+m_k)(k(k+n−2)−2n)‖φ_k‖² with φ = log ρ and m_k ≥ −5/8 for k ≥ 4. The difficulty is the mean of a(u(θ))−a(θ), where a = log|K∩u^⊥| and u(θ) is the normal at the boundary point in the direction θ: for a polytope u(θ) takes finitely many values.
- *First proof:* position (log ρ)₂ = 0; points θ_s on the arc from θ to u(θ), with a density ≤ (2/(1−s))^(n−1); semiconcavity of a on the last part of the arc.
- *Second proof:* position (ρ^(n−1))₂ = 0; the points of the outer parallel surfaces ∂(K+sB) above the same boundary point, projected to the sphere (the nearest point map is a contraction, so their density is ≤ C(1+s)^(n−1)); from there to u(θ) the convexity of the polar body of IK.

## 2.5. Theorem F and the explicit neighbourhood for n = 3

| source | position: max ρ/min ρ | distance |
|---|---|---|
| `constructor_A2.md`, Proposition F′, Theorem F | e^0.00295 = 1.00295 | 1.001 |
| `volume-product-global/constructor_A4.md`, Theorem 6 (sheet, item (xiii)) | 1.0036 | 1.0013 (the sheet states 1+1/(90n²) = 1.0012) |
| `blind_reconstruction_A2.md`, remarks in Sections 3 and 4 | e^0.00515 = 1.00516 | **1.0019** |

So the statement in `audit_hostile_A2.md` that Theorem F is superseded is right for the number 1.001 of the constructor, but the second proof of Theorem F gives more than item (xiii) for n = 3. The number 1.0019 is not on the sheet, because it has one proof and one check.

## 2.6. Consequences noted by the auditor (not checked by a second reader, not on the sheet)

For K near ellipsoids 𝔼_ν°w−𝔼_νw ≥ (1/(16n))·log(κ_n²/(|K||K°|)); so c₁ ≤ A_K ≤ c₂ implies log(κ_n²/(|K||K°|)) ≤ 16n·log(c₂/c₁) (`audit_hostile_A3.md`, Section 4). The blind report has 𝔼_ν°w−𝔼_νw ≥ (1/8)𝔼|∇log ρ|² in the position (ρ^(n−1))₂ = 0.

## 2.7. Corrections to the constructor files

*`constructor_A2.md`.*
1. "The open range is now 1.001 to 1.285": replace 1.001 by the larger numbers in 2.5. Theorem F is a second proof, not the first explicit neighbourhood.
2. "With exact remainder terms" (Theorem E): the formulas (1.4), (1.5) are proved for smooth bodies with positive curvature; for other bodies only the inequalities are claimed.
3. The constant 1 in (b) is attained (equality cases in 2.1), not only approached. That the quotient 𝔼log(h/ρ)/𝔼|∇log ρ|² tends to (n−1)/2 for the convex hull of the ball and two points and to 1/n for the ball without two small caps was already in `volume-product-intersection-body/blind_reconstruction_A2.md`, Section 11.
4. Literature for the functional 𝔼log(h/ρ): A. V. Kolesnikov, Mosc. Math. J. 20 (2020), 67–91, in place of the general reference to Oliker.
5. Section 5, Remark 2: "`NOTE_I.md`, Section 1" should be Section 2.

*`constructor_A3.md`.*
6. "New … the fact that one inequality gives both results" is not right: sheet N112, item (xi)(a) (`volume-product-intersection-body/constructor_A2.md`, Theorem 1 and Corollary 2) is such an inequality. New are (I) and the Corollary for every nondecreasing F.
7. Credit for the method: moving along the arc from θ to u(θ) with a bound for the density of the interpolated map, and a one-sided bound for the second derivative at the end of the arc, is the method of `volume-product-intersection-body/constructor_A2.md`, Lemma 3; the position is Lemma 4 there.
8. Remark 4: for Problems 5 and 8 explicit neighbourhoods are known for every n ≥ 3 (`volume-product-global`, parts A4 and A5; sheets N112, item (xiii), and N113, item (iii)). For these two problems the Corollary is weaker.
9. Notation: S is a matrix in 1.2 and the sphere elsewhere; ε has two meanings (1.2, 1.3); "η smaller than a constant depending on n" belongs before the claim in Lemma 3 (ii).

## 2.8. Known and new

- **Known:** the local theorems for Problems 5 and 8 (Alfonseca, Nazarov, Ryabogin and Yaskin 2021); log h and log ρ as potentials of a transport problem on the sphere (Kolesnikov 2020).
- **New as far as we can tell:** Theorem E; Theorem G; the Corollary for general F. Searches: auditor 14:25–14:29 PT, blind reader 14:38–14:40 PT (arXiv, web); short searches, not systematic ones. The logarithmic Minkowski inequality does not give (I): together with Jensen's inequality it bounds both sides of (I) from the same side.

## 2.9. What stays open

(I) for arbitrary origin-symmetric convex bodies; if it holds in ℝⁿ with equality only for ellipsoids, Problems 5 and 8 have a positive answer in ℝⁿ. It held in all numerical tests in ℝ³, also for bodies far from ellipsoids. An explicit ε_n in Theorem G.

## 2.10. Earlier papers

No statement in the papers on Problems 5 and 8 becomes outdated by Part 2.

## 2.11. Verdict (22 December 2026): VERIFIED

Recorded on the sheet N112 as item (xiv) at 15:08 PT; status unchanged (partial). The sheet has complete proofs for the inequalities of Theorem E without test function and an outline for Theorem G. Not contained in a paper. The sheet N113 was not changed.

## Dated note, 2026-12-30 05:37 PT
Problem 5 of Busemann and Petty is solved in the literature for every n ≥ 3: S. Shao, arXiv:2612.41854v1 (submitted on 24 December 2026, 23:00 PT; unrefereed; computer-assisted), Theorem 1.1. Two readers of this project checked the proof independently, repaired one wrong constant (90 ≤ n ≤ 164) and, because the data of the computer tests are not public, the project proved n = 3, 4 and n ≥ 14 again with own certificates (`catalog/recheck/deep_check_N112_A.md`, `catalog/recheck/deep_check_N112_B.md`, `catalog/recheck/code_deep_check_N112_A/`). In ℝ³ every solution is an ellipsoid, so the statements of this record about solutions (curvature, the constant C, symmetries) are contained in that result; they are earlier (22 December), with other proofs. The inequalities for all convex bodies in ℝ³ are not contained in it. N112 is now listed as solved in the literature.
