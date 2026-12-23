Curated by Paata Ivanisvili

# Hostile audit A6 — `targets/busemann-petty-5-linear/constructor_A6.md` (problem N112, dimension 13)

**Status: final, 16:51 PT, 22 December 2026 (started 16:40 PT).**
**Audited version:** md5 `95985a7c76dc94fd19f52dfe8077a87a`, equal to `MAIN_READY_A6.txt`; the md5 values of all files listed there were checked as well (except the two blind files, which were not opened).
**Not read:** `blind_statements_A6.md`, `blind_hints_A6.md`, any blind report on A6. (The blind reports on A2–A5 are known to me from the records of n = 5, …, 12.)

## 1. Verdicts

| Claim | Verdict |
|---|---|
| **Theorem 1⁗** (n = 13: every solution is an ellipsoid; computer-assisted) | **VALID.** All 237 certificates and the covering are confirmed by my own programs |
| **Lemma 2** (positivity on spheres of every radius, every n ≥ 3) | **VALID** |
| **Proposition 2′** (certificates with the new terms, every n ≥ 3) | **VALID** |
| The bounds for P_l(cos θ) in Section 3 (all l > L) | **VALID** |
| `verify6.cpp`, `check_cover6.py` | correct, except for one small defect: eight printed numbers are not read back exactly (Section 3). It does not affect the result |
| Section 4 (n ≥ 14, n → ∞) | evidence and heuristics, labelled so; not audited |

Fixes: one line of code and two of text (Section 5).

## 2. The hand-written part

**Relation (a).** v₀ = Eρⁿ and E_W = (1+w)v₀³ = Eρ^{n+2} are the definitions in A2, Section 1, for the body in the position used there and with Eρ^{n−1} = 1. So E[κ₀−m₃ρⁿ−m₅ρ^{n+2}] = κ₀−m₃v₀−m₅E_W ≥ 0. No sign of m₃, m₅, κ₀ is needed. Correct.

**Lemma 2.**
- *Sign:* a > 0 and 0 < r ≤ min ρ give ρ^a−r^a ≥ 0 and p−r^{n−1} ≥ 0; T_θ is a mean, so it preserves "≥ 0".
- *Normalization:* T_θ multiplies the harmonics of degree l by P_l(cos θ) with P_l(1) = 1 (Funk–Hecke), in particular P₀ = 1.
- *Degree 0:* the parts of degree 0 are E[ρ^a−r^a] and Ep−r^{n−1} = 1−r^{n−1}; this is the only place where Eρ^{n−1} = 1 is used. For l ≥ 1 the constants r^a, 1, r^{n−1} do not contribute, so the parts are g_l and p_l.
- *Convergence:* g, p ∈ L² and |P_l| ≤ 1. Odd degrees vanish.

**Proposition 2′.** The new terms contain no gradient, so K_y, K_s and the elimination of y, z, s in (P) do not change. By (a) and Lemma 2 their mean is at least −ΣqΣ_{l≥2}P_l(t)E[(g_i)_lp_l], and this is the mean of −Σ(q/2)P_l(t)G_lᵀ(ee_iᵀ+e_ieᵀ)G_l. The factor ½ is right, also for i = 0. The degree 0 is contained in the constant terms of Φ, so T⁰ does not change. In degree 2 the terms with i = 1 vanish, and the row and column 1 are removed anyway. The number r in the new terms is that of the certificate; it is used only for bodies with r ≤ min h = min ρ. Correct.

**Near the ball.** Certificates with c₁ = 1 have no new terms (`structure` rejects them otherwise), so Proposition 3 of A3 applies without change.

**All degrees.**
- *l ≤ L:* the formula for P_l(cos θ) as a mean of cos((l−2k)θ) with the weights a_ka_{l−k}, α = (n−2)/2, follows from the generating function. Correct.
- *l > L:* the Laplace integral has the density proportional to (1−x²)^{α−1}, α−1 = (n−4)/2. Correct. |cos θ+ix sin θ| ≤ 1, so B_l decreases in l, and the moments are (½)_k/((n−1)/2)_k. Correct. So |P_l(t)| ≤ B_L for every l ≥ L, and the test of A4, Section 1 (b), applies with the new terms in A_l.

## 3. The computer part

**The programs.** I read all changes against `verify4.cpp` and `check_cover5.py`. Correct: the new terms in Φ and their derivative (only in ρ), the sign and the factor ½ in M_l, i = 0, the case l = 2, the bound B_L in the test of the high degrees, the structure test (q ≥ 0, a_i > 0, |t| < 1, no new terms if c₁ = 1), denominators (all positive), array ranges (l ≤ 1024), and in the covering the largest value of m₃v₀+m₅E on a cell for every sign of m₃, m₅. `verify6.cpp` reproduces `verify_n13.txt` byte by byte.

**The defect.** `verify6.cpp` prints m₃, m₅, κ₀ while the rounding mode is still "upward". With 17 digits this is not always inverse to reading. For 8 of the 711 numbers `check_cover6.py` reads a neighbour of the number that was verified (one unit in the last place; 4 times m₃, once m₅, 3 times κ₀). So the condition m₃v₀+m₅E ≤ κ₀ is checked with slightly different numbers. The numbers c₁, c₂, r, R are read back exactly, here and in all outputs of A2–A5 (checked for all 1448 certificates). I ran `check_cover6.py` again in a copy in which all seven numbers are taken from the certificate file: the output is identical to `cover_n13.txt` (789 609 cells, 402 855 of them empty by the moment inequality, all covered). My own covering takes all numbers from the certificate file.

**Own verifier (`code_audit_A6/verify_certs6.py`)**, no common code with `verify6.cpp`: that of the audit of A4, with the new terms as exact Laurent polynomials. P_l(t) for l ≤ L comes from the three term recurrence with at least 2000 bits. For l > L the condition is tested at the 2·2^m vertices (ν = ±|ν_L|, and the extreme values of the sums of the new terms for each index i); this is enough, because the matrices are concave in ν and affine in these sums.

**Own covering (`code_audit_A6/verify_cover6.py`)**: adaptive, with the additional condition m₃v₀+m₅(1+w)v₀³ ≤ κ₀ on the whole box.

| n | certificates verified | with c₁ = 1 | with terms (i,t,q) | boxes for (P) | boxes in the covering | certificates needed | result |
|---|---|---|---|---|---|---|---|
| 13 | 237 of 237 | 2 | 111 | 96 586 | 75 516 | 228 | all covered, also for 1 ≤ c ≤ 1.004 |

**Outward rounding (`test_rounding6.txt`).** Enclosures of P_l(t) for l ≤ 1024 at the 179 values of t in the certificates and five more, and the bound B(l) against |P_j(t)| for all even j from l to 2048: 5704 values. The two functions of (P) with the new terms, their gradients and the final bounds: 6399 exact rational evaluations. No violation.

**Tests of my verifier (`check_mutations6.txt`).** Ten certificates with new terms were changed in 9 ways. Without the terms (i,t,q), with q·1.5, with other values of t, with a wrong sign of τ, with R·1.05 or r·0.95 all ten are rejected. Without the certificates near the ball, or without the 111 certificates with new terms, the covering fails. So Lemma 2 is really needed.

## 4. Floating-point tests (evidence only, `check_A6.txt`)

- *Lemma 2:* 7 bodies of revolution, n = 5 and 13, five values of θ, three exponents. The mean of (ρ^a−r^a)T_θ(p−r^{n−1}), computed by direct integration, is positive and agrees with the expansion in Gegenbauer polynomials up to 7·10⁻⁵ (truncation at degree 160).
- *Pointwise inequality:* the exact supremum of Ψ over all (y,z,s) at 10⁴ random points per certificate is at most −8.4·10⁻⁶ for c₁ > 1, and near the ball at most −0.076((ρ−1)²+(b−1)²+(c−1)²).
- *Mean of Ψ:* positive for all 766 pairs of an isotropic body of revolution (not a solution) and a certificate whose conditions on r, v₀ and E_W the body satisfies.
- The polynomial forms in my verifier agree with the definitions at 1534 random points.

## 5. Fixes

1. `verify6.cpp`: call `fesetround(FE_TONEAREST)` before the line with the numbers is printed, or let `check_cover6.py` read m₃, m₅, κ₀ from the certificate file. The result does not change.
2. Say "computer-assisted" in the theorem itself.
3. Section 3, table: "with terms (i,t,q): 111, all for c ≥ 1.18" is correct; add that 112 certificates have m₃, m₅ ≠ 0.

## 6. Novelty and wording

New as far as I can tell. The searches of today gave no result for all bodies in a fixed dimension n ≥ 3. The public repository of A. Vázquez (texts of 14 December 2026, unrefereed; my earlier searches had missed it) contains proposed proofs of Problem 5 for n ≥ n₀ and for bodies with block symmetries. I read its overview and the statements in its files on Problems 3 and 5–7: nothing on Problem 5 for all bodies in a fixed dimension. So the word "new" in `audit_hostile_A.md`, Section 6, for the theorem with n ≥ n₀ is outdated.

> **Theorem (computer-assisted).** Let 5 ≤ n ≤ 13. Every origin-symmetric convex body K ⊂ ℝⁿ satisfying (1) is an ellipsoid. No smoothness, further symmetry or closeness to an ellipsoid is assumed.

This is the wording for the parts A2–A6 together. With the theorem for n ≥ n₀ the problem is open for n = 3, 4 and 14 ≤ n < n₀; the status stays "partial".
