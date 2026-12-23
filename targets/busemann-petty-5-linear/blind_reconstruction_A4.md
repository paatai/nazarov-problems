Curated by Paata Ivanisvili

# Blind reconstruction A4: target `busemann-petty-5-linear`, parts A4 and A5 (Problem 5 of Busemann and Petty in dimensions 9, 10, 11 and 12)

**Log (Pacific time, 22 December 2026).** 15:37 `blind_statements_A4.md` read (md5 0f28b995a778034e77cb085797948354). 15:50 `blind_statements_A5.md` read (md5 e9cbb17786e8806014d668d8a010dcaf). The hints `blind_hints_A3.md`, which also apply here, had been opened at 15:39 for n = 5; so everything is at level 2. 16:20 I displayed the parameters (c₁,c₂,r,R) of the given certificates for n = 12, not the multipliers. I saw that they do not reach large values of r near c = 1, and this led me to the inequality (1.2) below. No given number is used. `constructor_A2.md`, `constructor_A3.md`, `constructor_A4.md`, the programs of the constructor and the audits were not opened (of `verify3.cpp`, `verify4.cpp` only the heads).

## 0. Verdicts

| Statement | Verdict | Level |
|---|---|---|
| **Theorem 1″** (n = 9, 10, 11) | **VALID: proved**, computer-assisted, with my own certificates, my own verification and my own covering for all three dimensions | 2 |
| **Theorem 1‴** (n = 12) | **VALID: proved**, computer-assisted, with my own certificates, my own verification and my own covering | 2 |

| Dimension | Own certificates | Own verification | Covering | Complete at (PT) |
|---|---|---|---|---|
| 9 | yes: 1 corner, 1 strip, 241 slabs | yes, no failure | exact, no uncovered cell | 16:13 |
| 10 | yes: 1 corner, 3 strips, 249 bands | yes, no failure | exact, no uncovered cell | 16:21 |
| 11 | yes: 1 corner, 1 strip, 266 bands | yes, no failure | exact, no uncovered cell | 16:26 |
| 12 | yes: 1 corner, 1 strip, 350 bands | yes, no failure | exact, no uncovered cell | 16:27 |

The given numbers `certs_nN.txt` are not needed in any dimension.

## 1. The criterion

Notation and proofs as in Section 3 of `blind_reconstruction_A3.md`: normalized solutions, c, v₀, w₀, o = w₀/v₀³, the bounds r² = oA(c,v₀), R² = oB(c,v₀) with A and B increasing in c and v₀, the integrand I with the terms of Lemma 1, slabs, bands, strips, the corner near the ball. Two changes (1.1, 1.2) and one supplement (1.3).

**1.1. The bound for the gradient of h.** For almost every u ∈ S the point h(u)(u+∇log h(u)) belongs to K, so z = |∇log h|² ≤ R²/h²−1. (This bound is part of Proposition 2 of the statements.) So for all numbers σ, θ ≥ 0
 (1.1) I ≤ U_{σ,θ} = I₀+θ(R²/h²−1)−σD+(ρ²/r²−1)·(Y+(S−σ)²/(4(|γ|b²+θ)))₊.
*Proof.* Add θ(R²/h²−1−z) ≥ 0 to I and repeat the elimination with |γ|b²+θ instead of |γ|b². ∎
This is used for the bands in dimensions 10, 11, 12 (θ = 0 for n = 9 and for the first bands). It is important: for n = 12, c = 1.1, r = 0.78, R = 1.46 the best margin in my search is negative without it and clearly positive with it.

**1.2. An upper bound for w₀.** *For every normalized solution*
 (1.2) w₀ ≤ (R²+Rr+r²)v₀−Rr(R+r).
*Proof.* μ = ρ^{n−1}dσ is a probability measure on S with ∫ρdμ = v₀ and ∫ρ³dμ = w₀. By convexity ρ³ ≤ r³+(R²+Rr+r²)(ρ−r) for r ≤ ρ ≤ R. ∎
With a² ≤ A, b² ≥ B, r² = oa², R² = ob² (the right side of (1.2) decreases in r and increases in R) this says √o ≤ [(a²+ab+b²)v₀−v₀³]/(ab(a+b)). For small c this excludes a large part of the region r < 1. For example, for n = 12, c = 1.04, v₀ = 1: o ≤ 1.30 instead of o ≤ 1.96. It is used only in the covering for n = 11 and n = 12; in the region that it excludes I had found no bands.

**1.3. A supplement to 3.2 and 3.3 of the report on part A3.** The extreme values of r and R on a set of parameters are taken at a corner of a cell, and the pair (c,v₀) at that corner need not belong to a solution. For A no change is needed. For B the number q = q*c/v₀ is replaced by min(q,g_n), and v₀ by min(v₀,2q*c). The result is still an upper bound for R²/o on the cell, because ½ ≤ q ≤ g_n for every solution and T₋ decreases. All slabs satisfy q ≥ ½ (checked by the covering program).

**1.4. The matrices for all k.** For k ≤ 40 by exact elimination. For k ≥ 42: E_k|λ_k| decreases in k for every n ≥ 7, because the quotient of consecutive values is < 1 exactly if (n−6)(k²+nk) > 2n. So the argument of the report on part A2 applies with E_k|λ_k| ∈ [0,E₄₂|λ₄₂|].

**1.5. Near the ball.** The corner of 3.5 in the report on part A3 (B positive definite, terms of Lemma 1, constant σ = σ₀ near the ball) is used for all these n. In each of these dimensions one certificate reaches c ≤ 1.01, w₀ ≤ 1.08.

## 2. The computation

*Programs:* those of `code_blind_A3/` without changes (`drive5.py`, `slabs.py`, `bands.py` for the search; `verify3.py`, `ival.py` for the verification in interval arithmetic; `bands.py cover` for the covering in exact arithmetic). Every certificate is verified with a margin of 10⁻⁹ in the parameters.

| n | A priori ranges | Corner; strips | Slabs or bands (powers) | Cells of the verification | Cells of the covering |
|---|---|---|---|---|---|
| 9 | c < 1.45, w₀ < 5.35 | c ≤ 1.01, w₀ ≤ 1.08; [1.01,1.03], w₀ ≤ 1.15 | 241 slabs (8, 11, −7, 22: 240; 8, 11, −4: 1) | 660 851 | 680 in (c,v₀) |
| 10 | c < 1.48, w₀ < 5.8 | c ≤ 1.01, w₀ ≤ 1.08; [1.01,1.02], [1.02,1.03], [1.01,1.03], w₀ ≤ 1.12, 1.14, 1.14 | 249 bands (9, 12, −4, 6: 149; 9, 12, −8, 25: 99; 9, 12, −8, 12: 1) | 1 018 841 | 1255 |
| 11 | c < 1.51, w₀ < 6.25 | c ≤ 1.01, w₀ ≤ 1.08; [1.01,1.02], w₀ ≤ 1.10 | 266 bands (10, 13, −4, 6, 27: 234; three other sets: 32) | 1 390 789 | 1802 |
| 12 | c < 1.52, w₀ < 6.6 | c ≤ 1.01, w₀ ≤ 1.08; [1.01,1.02], w₀ ≤ 1.10 | 350 bands (11, 14, −4, 6: 246; 11, 14, −4, 6, 30: 89; two other sets: 15) | 1 580 529 | 2166 |

In each cell of the covering the certificates contain explicit intervals of o, and their union contains all o ≥ 1 with r < 1 (and (1.2) for n = 11, 12). The coverings for n = 9 and n = 10 are complete without (1.2).

*Files* (`code_blind_A4/`): `n9/`, `n10/`, `n11/`, `n12/` (certificates), `verify_n*.txt`, `cover_n*.txt`, `test_direct_n*.txt`, `test_identity.py`, `negative_controls.py` and their outputs. To repeat a run in `code_blind_A3/`: `python3 bands.py verify 9 ../code_blind_A4/n9 2` and `python3 bands.py cover 9 ../code_blind_A4/n9 1.45 5.35 nochord` (without `nochord` for n = 11, 12).

*Tests* (evidence only). The identity for the mean of I: for zonal functions and random multipliers both sides agree to 12 digits for n = 9, 10, 11, 12. The integrand itself, written down without the elimination of y, z, s and without the other programs, at random admissible numbers: 166 749, 159 450, 186 449, 264 725 points for n = 9, 10, 11, 12; the largest values are −2.5·10⁻³, −1.1·10⁻³, −1.9·10⁻³, −5.6·10⁻⁴. Negative controls (`negative_controls.py`): changed certificates are rejected, and without some of the certificates the covering program reports gaps.

md5 of the certificates: `slabs_n9.txt` 5b8fea33023bfe1e242d231862e8573d, `bands_n10.txt` 62c788afe62e3164593ef165452f3416, `bands_n11.txt` 1dd0789cd8c328af51270fb0035c1411, `bands_n12.txt` 1dae269e48101ab6ddec0e077c70471f; corners 14d0e8319b7d3b4ee40886bb1587c934, 9942ce999d4ef554e7370989ce988b0f, 5440bc752d5098907c18f8bfaeca14de, eeea579b1139523d811eb34f91ffbdc1; strips 99dcb214fd7dc3169bf9445f68fdb99d, 698126cafb1258d6e5e81c38d74ae9d6, fa1ae91563be62faa1c84d7e13d09680, becf5d6ad08f851ff834258accb4de2c (n = 9, 10, 11, 12).

## 3. Proof of the theorems

As in Section 5 of the report on part A3. Let K ⊂ ℝⁿ satisfy the hypothesis; assume the position and normalization there. The numbers (c,v₀,w₀) lie in the a priori ranges and satisfy r ≤ 1 and (1.2), so they belong to a certificate. In a strip, slab or band the mean of I is ≥ 0 while I < 0 almost everywhere, which is impossible. So the parameters belong to the corner, and there K is a ball. The original body is an ellipsoid. ∎

## 4. Remarks

1. *Where the hypotheses are used, imported theorems, limits:* as in the reports on parts A2 and A3.
2. *What comes from the hints or the statements:* the pairs (a,κ) in Lemma 1, the first choice of the powers, the bound for z. *Own:* slabs, bands and the way they are covered, (1.2), all numbers.
3. *Other dimensions.* The programs take n as a parameter. I have not run n ≥ 13, n = 4 or n = 3. For n = 4 the products E_k|λ_k| grow like k; the matrix condition of 3.4 (part A3) still makes sense, but I have no certificates.
4. *Literature:* the search at 16:21 PT (arXiv interface; see the report on part A3) found nothing on Problem 5 in a fixed dimension.
