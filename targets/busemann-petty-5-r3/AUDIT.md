Curated by Paata Ivanisvili

# AUDIT — target `busemann-petty-5-r3` (N112, the fifth Busemann–Petty problem in ℝ³; 22 December 2026, PT)

**What it is.** Four statements about all solutions K = −K ⊂ ℝ³ of h_K(u)·|K∩u^⊥| = C (all unit vectors u). No smoothness of the whole class, no closeness to an ellipsoid and no symmetry is assumed. **The problem itself stays open in ℝ³** (and for 3 ≤ n < n₀). Earlier verified results on N112: `targets/volume-product-global`, `targets/busemann-petty-5-8`, `targets/busemann-petty-8-revolution`, `targets/busemann-petty-5-reductions`, `targets/volume-product-intersection-body` (an `AUDIT.md` in each).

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
