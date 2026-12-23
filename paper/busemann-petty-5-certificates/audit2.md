Curated by Paata Ivanisvili

# Paper audit 2: `busemann-petty-5-certificates`

Audited: `main.tex` md5 7a879324af5a36b1ac83247a089d0d07 (12 pages), 22 December 2026, started 16:03 PT. First version 16:25 PT, **final version 16:31 PT**. The files of the other audit were not opened before the final version.

## 1. Verdict

**ACCEPT WITH FIXES. FATAL 0, MAJOR 0, MINOR 9** (exact text in `code_audit2/changes.md`; the same as a tested patch in `code_audit2/fixes.diff`). Every statement was read line by line, from the end to the beginning, and every step was derived again. No gap in a proof.

The certificates were verified a third time for **all** dimensions 5 ≤ n ≤ 12, with own programs that were written from the text of the paper and the format in `README.txt` before the programs of the paper were opened. Result: Propositions 5.1 and 5.2 hold for each n (Section 3).

## 2. Statement by statement

| statement | verdict | remark |
|---|---|---|
| Section 2.2, normalization | correct | (P5) enters only as h = c/b with b = 𝓡(ρ^{n−1}); this is an identity for all u |
| Lemma 2.1 | correct | Jensen, Hölder with exponents 2/3 and 1/3, Blaschke–Santaló recomputed |
| Lemma 2.2 | correct | both comparisons and both monotonicities; formula for V_♭ recomputed with Beta integrals |
| Lemma 2.3 | correct | I does not depend on u; the last statement uses min h ≤ 1 |
| Lemma 3.1 | correct | H(ρ) recomputed, also for d = ρ; needs only differentiability almost everywhere |
| Lemma 3.2 | correct | averaging over rotations: strong continuity of rotations in H¹ |
| Proposition 3.3 | correct | tested numerically: equality for the truncated ball (Remark 3.4) up to 10⁻¹⁵, n = 3, 5, 12; ≥ 0 for ellipsoids and double cones |
| Lemma 3.5 | correct | tested with random T⁰, T¹, σ, τ, η, Z and a zonal ρ: both sides agree to 12 digits, n = 3, 5, 12 |
| Proposition 4.1 | correct | see 4 (b) |
| Proposition 4.2, condition (P′) | proof correct; wording of the statement: fix m4 | see 4 (b) |
| **Proposition 4.3** (only one reader before) | **proof complete and correct** | see 4 (a) |
| Propositions 5.1, 5.2 | correct for all n, 5 ≤ n ≤ 12 | own programs, Section 3 |
| (E1), (E2) | correct; fix m2 | see 4 (d) |
| Section 5.6 | methods correct; fix m1 | see 4 (e) |
| Remark 5.3 | correct | checked also in the files: every certificate near the ball has a term with m_j = 1, ζ_j > 0; more than half of the elements of each list have no term with ζ_j |
| Remark 5.4 | labelled as numerical evidence; fix m3 | compared with the source files |
| Tables 1, 2 | correct | compared with all 32 output files by a script; fix m5 (rounding, layout) |

## 3. Own verification of the certificates

- **(S)**, `own_S.py`: exact arithmetic. Degrees l ≤ L one by one with leading minors. For l > L the matrix λ_l⁻¹M_l is affine in (ν_l, ν_l²) and affine in 1/λ_l; so it is enough to test the 8 vertices of the box [−|ν_L|,|ν_L|] × [0,ν_L²] × [0,1/λ_L]. (Neither of the two methods of the paper.)
- **(P), (P′)**, `own_P.cpp`: intervals of binary64 numbers, rounded to nearest and then widened; own rule for θ, θ′; for (P′) the set 𝓝 of the paper with δ = 2^{−k}; the second derivative of Φ₀(ρ,0,c) with intervals.
- **Covering**, `own_cover.cpp`: adaptive, in the region of Section 5.6, with (E1) and (E2) only. For V_♯ the closed form V_♯ = Σ(k+1)(k+2)x^k / ((n+1)(n+2)Σx^k), x = 1−s, 0 ≤ k < n.

| n | (S) | (P), (P′) | boxes | largest accepted bound | cells of the covering | sets needed | result |
|---|---|---|---|---|---|---|---|
| 5 | 150 of 150 | 150 of 150 | 590 458 | −1.2·10⁻¹³ | 21 174 | 148 | all covered |
| 6 | 124 of 124 | 124 of 124 | 70 430 | −1.6·10⁻¹⁰ | 23 016 | 119 | all covered |
| 7 | 152 of 152 | 152 of 152 | 66 675 | −3.8·10⁻⁹ | 28 087 | 146 | all covered |
| 8 | 204 of 204 | 204 of 204 | 84 782 | −4.6·10⁻⁹ | 33 178 | 167 | all covered |
| 9 | 226 of 226 | 226 of 226 | 164 973 | −1.7·10⁻⁹ | 38 097 | 187 | all covered |
| 10 | 113 of 113 | 113 of 113 | 72 047 | −2.5·10⁻⁸ | 32 584 | 105 | all covered |
| 11 | 114 of 114 | 114 of 114 | 119 092 | −5.3·10⁻⁹ | 35 020 | 107 | all covered |
| 12 | 128 of 128 | 128 of 128 | 232 785 | −4.9·10⁻⁹ | 39 014 | 122 | all covered |

For n = 6 this includes the two new certificates near the ball, which had been checked by the writer only. The matrices in the files are exactly symmetric, and all t_j are smaller than R, so the end point ρ = R needs no special treatment. The format in `README.txt` is sufficient to write a verifier.

*Test of the own programs* (`test_mutations.py`): every 12th element of the lists for n = 12 and n = 7, changed in seven ways. A change of the sign of σ or τ, Z·1.3 and T¹/2 are always rejected; R·1.08, r·0.92 and a smaller η are rejected in 68 of 72 cases. (The other four may be true certificates; the unchanged sets are accepted.)

**Programs of the paper.** `verify.cpp` was compiled and run for all n: the eight outputs are identical with the stored ones. `second_verify.py` and `second_cover.py` were run for n = 5 and n = 12: identical outputs, except for the running times. `cover.py` was run for n = 12: identical output.

## 4. The points of attack

**(a) Proposition 4.3.** aᵀM′_l a recomputed: aᵀT⁰a = 1, λ_l aᵀT¹a = ζλ_l/2, 2ν_l(aᵀe)(σᵀa) = 2m_l, 2λ_lν_l(aᵀe)(τᵀa) = nζλ_l m_l, (ην_l²−Zλ_lν_l²)(aᵀe)² = (9/10)m_l²−ζ²λ_l m_l². For even l ≥ 4 the most negative m_l is m₆ = −15/((n+1)(n+3)) ≥ −5/8, and 1+2m+(9/10)m² increases for m > −10/9; so 13/128 is right. The order of the choices (ζ, N, δ) is right: the threshold in l for "large l" does not depend on N, because NP ≥ 0. P is positive definite on {x₁ = 0} and on {x₀ = 0}, because a₀, a₁ ≠ 0; a₂, a₃ may be 0. At ρ = c = 1, D = 0: Φ₁ = −ζ/2, Φ₂ = −(n−1)ζ, ∂Φ₀/∂D = (n−1)ζ; θ = (n−1)ζ+ε gives −ζ/2+ε²/(4ζ²) < 0. Second order: x²(1−2+9/10)+xx′(2−9/5−6/5+1)+x′²(9/10−1) = −(x²+x′²)/10. The final choice of r, R, c₂ puts the whole domain of (P) into 𝓝. Numerical test with explicit numbers for n = 3, 4, 5, 8, 13 and for (a₂,a₃) = (−3,12) and (0,0), degrees up to 6000 (`test_prop43.py`): all conditions hold, second derivative −1/5 times the identity. The sentence on the theorem of [ANRY21] is also right: B ⊂ TK ⊂ (1+ε)B gives second moments between those of B and (1+ε)^{n+2} times these.

**(b) Propositions 4.1 and 4.2.** EΨ ≥ 0 uses (g₀)₀ = 0 (normalization), (g₁)₂ = 0 (isotropic position) and nothing else for l = 0, 2. ω_j ≥ 0 has the right direction: the square is at least the square of its part of degree 2, where α_j and β_j drop out. All signs in (4.1) are right: s ≥ D, z ≤ B, (Φ₂+θ)s ≤ |Φ₂+θ|(yz)^{1/2}. In (P′) one θ for the whole set 𝓝 is needed only for the inequality ∂Φ₀/∂D < θ along the segment from (ρ,0,c) to (ρ,D,c), which stays in 𝓝. Equality forces ρ = 1 almost everywhere, and the points outside 𝓝 then form a null set.

**(c) No smoothness.** Used are: ρ and h are Lipschitz; h and 1/ρ are differentiable almost everywhere on the sphere (convexity); b = c/h is therefore Lipschitz, and b−1 = 𝓡g₀ holds everywhere, so the coefficients of b−1 are ν_l times those of g₀; the inequality Δ(1/ρ)+(n−1)/ρ ≥ 0 is used only in the weak form of Lemma 3.2. Nothing else about (P5) is used, and no regularity of the boundary.

**(d) The covering argument.** I′ ≤ I ≤ I″, and the bounds r₀, R₀ use the monotonicity in the right direction (V_♯ at I″, V_♭ at I′). (E1): each of the four cases contradicts Lemma 2.1(b) or 2.3. (E2): with signs (A₁, B₁, +, −) there are at most three sign changes; C₁ > 0 is also needed for C₁v ≤ C₁v″. The region of Section 5.6 contains all parameters. Only R₀ has to be replaced by a slightly larger number (m2). The division of the range of c uses all end points c₁, c₂, so a cell never needs two certificates.

**(e) The text against the programs.** Sections 5.2–5.4 describe `verify.cpp` and `cover.py` correctly: tail of (S), nodes, one-sided values at t_j, mean value form, δ = 2^{−i}·0.016, step 0.003, step 0.04 beyond the last c₂. Section 5.6 describes `second_verify.py` and `second_cover.py` correctly up to m1.

**(f) What is open.** n = 3, n = 4 and 13 ≤ n < n₀: right. One phrase says too much (m6).

## 5. Issues

| | place | issue |
|---|---|---|
| m1 | 5.6 | for n = 8, 9, 10 the second verification uses a longer set 𝓝 in the direction of c (1 ≤ c ≤ 1.004, δ = 2⁻⁹ or 2⁻⁸); the text must say it |
| m2 | 5.4, 5.6 | in (E2) the zero of q is at a number R₁ slightly larger than R₀ in both programs |
| m3 | Remark 5.4 | n = 4: "about half as long" is not what was found (0.39): "less than half" |
| m4 | Proposition 4.2 | "the unit ball is the only …" is wrong if 1 is not in [r,R]: "every … is the unit ball" |
| m5 | Tables 1, 2 | "rounded upwards"; the first row touches the rule, the caption touches the last row |
| m6 | 1.5 | "bodies with symmetries" → invariant under O(p)×O(q) |
| m7 | 1.4 | "every convex body" → with the origin in its interior |
| m8 | proof of Proposition 4.3 | the letter m is used for the exponent m₁ and for m_l = (n−1)ν_l; new name p_l |
| m9 | 1.3 | credit: the infinitesimal version of Problem 5 by Alfonseca, Ryabogin, Stancu and Yaskin (2025, Section 4) is missing; the companion paper on Problem 8 cites it |

## 6. Literature

Compared with the sources: the quotation of Problem 5 (Math. Scand. 4 (1956), p. 91); the sentence of Milman, Shabelman and Yehudayoff in Section 9.2, with Lutwak's Problem 12.6; the theorem of Alfonseca, Nazarov, Ryabogin and Yaskin; Theorems A and H, Theorem 2, and the theorems for n ≥ n₀ and for n = 3, 4 in the companion papers; items (x) and (xiii) of the sheet N112. All citations are right; one is missing (m9). A short search in the arXiv listing of November and December 2026 for "Busemann-Petty" gave two papers, on other questions.
The paper on Problem 8 for n = 5, 6 is still a draft; so the citation of the sheet N113 is right at present.
