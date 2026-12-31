Curated by Paata Ivanisvili

# Hostile audit of n017 B9 (N017): one Riesz transform, p = 2: the two local tests alone, all pairs of measures

**Verdict: Theorem B20 is VALID**, given [B3] v2 (Theorem B9 and its proof; my audit: valid after F1, F2, which are inserted; its blind reconstruction is still running) and [B7], B7.4 (audited today: VALID). Lemma 1 and Proposition 2 are correct. No gap. Only cosmetic points.

Text audited: n017_B9_audit_version/constructor_B9.md, md5 a598e57ce11ccb14b7c18a6384b9e5a8. Used: constructor_B3_v2.md, md5 1d14db3f…, constructor_B7.md, md5 8df9a24d…, constructor_S.md (Lemmas 1–3), md5 cc35427a…. Automated reader. Started Wed Dec 30, 12:36 PT 2026; finished: see the last line.

## 0. Claims and verdicts

| Claim | Verdict |
|---|---|
| **Theorem B20** (one Riesz transform, all pairs, common atoms allowed: local tests on 1_R(α+βx_i) alone) | **VALID**, given [B3] v2 |
| **Lemma 1** (𝒜₁ ≤ C𝒯_loc; one of the two tests is enough) | **VALID**; explicit: 𝒜₁² ≤ 2n^Nc₀^{−2}𝒯_loc² |
| **Proposition 2** ([B3], Theorem B9, with the one-scale constant 𝒜₁; with local tests) | **VALID** |
| "in [B3] 𝒜 is used only for pairs of points of one cube, except in (4.1)" | TRUE (table in Section 2) |
| proposed LaTeX | correct; compiled |

## 1. Lemma 1, own derivation

Fix G and b ≥ 2√nℓ(G). H_G = span{1_G, y₁1_G} ⊂ L²(σ), dim ≤ 2, orthonormal basis (q_j). For fixed x ∈ G the function L_x(y) = x₁−y₁ lies in H_G; so for the linear functional f ↦ T_{a,b}f(x) on H_G
  Σ_j|T_{a,b}q_j(x)|² ≥ |T_{a,b}L_x(x)|²/‖L_x‖²_{L²(σ|_G)},
and T_{a,b}L_x(x) = ∫_Gχ(|x−y|/a)(x₁−y₁)²K dσ has an integrand ≥ 0: *no cancellation*, because the kernel at x and the test function have the same sign. K ≥ c₀(√nℓ(G))^{−N} on G×G. Integration over x ∈ G costs at most two LOCAL tests of T. For a ↓ 0 the integrals increase to ∫_{G∖{x}}L_x²dσ = Φ(x)² (the point y = x contributes 0, also if it is a common atom). Points with Φ(x) = 0 contribute 0 to both sides. So ∫_GΦ²dw ≤ 2c₀^{−2}(√nℓ(G))^{2N}𝒯_loc². Correct. The dual test is not needed; the truncations with large b are admitted, since (0.1) is assumed for all a < b. (This replaces, for the diagonal part, Steps 1, 2 of [B], Theorem B1(ii), which need the output far from the cube.)

## 2. Where [B3] v2 uses 𝒜 (all occurrences of 𝒜, (A), (4.1), m̂_P)

| Place in [B3] v2 | Pairs of points in | With 𝒜₁ |
|---|---|---|
| B3.0, ‖T_{a,b}−T_{(a,b)}‖ | a cube of side Cρ for each ρ = 2^ja, 2^jb | ✓ |
| 1.1, ‖T‖ < ∞ | a cube of side C(1+D); (1+D)^{−A₁+N} | ✓ |
| 2.2 (I), D > 8√ns; 2.3 | one cube G* for each scale 2^q | ✓ |
| 3.5, Lemma 5.1, (K1), (K2) | no 𝒜 (only W_S, w_S) | ✓ |
| **(4.1)** | P×A for ALL A ⊇ P: tail | changed: N″ |
| Lemma 4.1, (a), (c), (d) of 4.2 | only through (4.1), (F1)–(F3) | ✓ |
| 4.2 (b) | S×P ⊂ P×P | ✓ |
| 6.1 | P×P (W_P ≤ 4w_P) | ✓ |
| 6.4: w(P)𝔢(P), c_{P,P′} | P×P | ✓ |
| 7.1 (a), (b) | R×R, P×P | ✓ |
| Lemma 7.1, Case 1, second alternative | R_I×R_I | ✓ |
| B7.4: separated sets, far pairs | one cube of side C_κs, C2^qs | ✓ |

m̂_P occurs only in Section B3.4. So the statement of the text is true.

*The new exponent N″ = N+1.* (4.1): ∫_P∫_A(x₁−y₁)²dσdw ≤ ∫_A∫_A ≤ 2^{2Nd}ℓ(P)^{2N}, times 2^{−2N″d}: Σ_d2^{−2d} < ∞ ✓ (with N″ = N the sum diverges; this is why the tail was needed before). (F1)–(F3): in the proofs of [S], Lemmas 1–3, a weight λ ∈ (0,1) in place of 4^{−n} changes 2^{−n} to 2ⁿλ in Σ_CV(C) and in 𝒵_{j+1} ≥ 2ⁿλ𝒱_j, on both sides of the telescoping sum; in Lemma 2 one needs only Σ_{A⊆A′}ℓ(A)/ℓ(A′) ≤ 2; (3.6) holds for every m̂_P ≥ σ̂(P) ✓. Lemma 4.1: ΣN_C ≤ (Σ_t2^{(n−2N″)(i′−t)}+2^{(n−2N″)i′})m̂_P ≤ 3m̂_P ✓. (4.4): 2N₁−1 ≥ 2N+3 = 2N″+1, because N₁ = N+3−γ′(N+N₀+3) ≥ N+2 ✓. The three uses of (4.4) in 4.2(c) ((F1) via ≤ m̂_S, (F2), the first estimate) need exactly the exponent 2N″+1 ✓.

## 3. Attack points; examples

- *Common point masses.* They enter nowhere: (x₁−y₁)² = 0 on the diagonal; in B7.4 the local test on a cell contains its atoms, separated sets have positive distance, errors are bounded by ‖T‖. [B3] itself allows them.
- *Truncations.* The local tests pass to T_{(a,b)} with the constant 𝒯_loc+C𝒜₁ ≤ C𝒯_loc ✓.
- *n = 1:* tests on 1_R, (x−c)1_R for the Hilbert transform; weaker than the known theorem (indicators; Hytönen), consistent; 𝒜₁ is finite there also for common atoms, although A₂ fails.
- *Is a size condition hidden somewhere?* For σ, w on one hyperplane x₁ = const everything is 0 ✓. For the pair of the sheet, Theorem 2(iii) (A₂ = ∞, N < ∞) 𝒜₁ is finite ✓.
- *Numerically* (check_b20; n = 2, R₁, all squares spanned by pairs of points, masses by hill climbing, 8 to 32 points, disjoint sets and two thirds common points): ‖T‖²/(local tests) ≤ 1.71 without any size condition, no growth; 𝒜₁²/𝒯_loc² ≤ 4.6 (Lemma 1 gives ≤ 16).

## 4. Issues (all cosmetic)

**M1.** Lemma 1: "0 < a < 1" → "a > 0"; add "(for Φ(x) = 0 nothing is to be shown; the point y = x contributes 0)" and the explicit constant "𝒜₁² ≤ 2n^Nc₀^{−2}𝒯_{loc}²".

**M2.** Proposition 2: replace "Their proofs use only that 2ⁿ4^{−N″} ≤ 1, and that 2N″+1 > 2N″" by: "In their proofs 4^{−n} may be replaced by any λ ∈ (0,2^{−n}]; the number 2^{−n} becomes 2ⁿλ, and in Lemma 2 the exponent must exceed the one in m̂_P by 1."

**M3.** Theorem B20 depends on [B3] v2; as long as its blind reconstruction is not finished, the ledger should say so.

**M4 (credit).** Add under B9.0: "For the vector of Riesz transforms the two local tests on indicators suffice (arXiv:2612.32079, unrefereed). For a single Riesz transform we know no earlier result for arbitrary measures."

## 5. Optional remark (mine, not audited)

**R1.** *The trick of Lemma 1 works for every kernel P(x,y)K(x,y) with K > 0.* Let P(x,y) = Σ_{j≤r}a_j(x)b_j(y) be real, P(x,x) = 0, K ≥ c₀|x−y|^{−n−m}. Then for all cubes G
  ∫_G∫_GP(x,y)²dσ(y)dw(x) ≤ rc₀^{−2}(√nℓ(G))^{2n+2m}𝒯²,
𝒯 the constant of the local test of T_{a,b} on the functions 1_GΣ_jc_jb_j, c_j ∈ ℝ. *Proof.* As in Lemma 1 with L_x(y) = P(x,y) ∈ span{b_j}. ∎ So for all higher Riesz transforms with K = |x−y|^{−n−m} the one-scale form of 𝒜_P follows from local tests on polynomials of degree ≤ m (in [B] output on ℝⁿ was used).

## 6. The question of the sheet; not checked

**Sheet.** With B20 the example "one Riesz transform" of the open item is settled for p = 2 in final form: all n, all pairs of measures, two test functions per cube (both needed for n ≥ 2, by B11), output on the cube, no size condition; and, unlike B17(b) and B19, with constants that could be made explicit, since no compactness is used. Open: p ≠ 2 with fixed test functions; other P with tests of low degree; kernels whose zeros do not come from a polynomial factor.

**Not checked.** [B3] v2 again as a whole (only the changes against the version I audited, and this time every use of 𝒜); [S] beyond Lemmas 1–3; the preprints beyond their statements. The numerical test has no proof value.

## 7. Log
- 12:36 PT. Skeleton saved.
- Between 12:36 and 12:38 PT. Text read; Lemma 1 derived; list of all lines of B3 v2 with 𝒜, (A), (4.1), m̂_P made by a program and compared with the list in the text: complete.
- 12:39 PT. Exponent N″ in (4.1), (4.4), Lemma 4.1, (F1)–(F3) checked; check_b20.py; LaTeX compiled; report written and read once more.
- Finished Wed Dec 30, 12:39 PT 2026.
