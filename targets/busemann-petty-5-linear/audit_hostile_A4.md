Curated by Paata Ivanisvili

# Hostile audit A4 — `targets/busemann-petty-5-linear/constructor_A4.md` (problem N112, dimensions 9, 10, 11)

**Status: final, 15:53 PT, 22 December 2026.** Dimension 12 (part A5) is in `audit_hostile_A5.md`.
**Audited version:** md5 `131109257012d2b8af9584d3fd33230b`, equal to `MAIN_READY_A4.txt`; the md5 values of all programs, certificates and outputs listed there were checked as well. The theory (Lemma 1, Propositions 2 and 3, conditions (S), (P), (P″)) is that of part A3: `audit_hostile_A3.md`.
**Not read:** `blind_statements_A3.md`, `blind_hints_A3.md`, `blind_statements_A4.md`, any blind report on A3 or A4. (I have read `blind_reconstruction_A2.md`, for the record of n = 6.)

## 1. Verdicts

| Claim | Verdict |
|---|---|
| **Theorem 1″** (n = 9, 10, 11: every solution is an ellipsoid; computer-assisted) | **VALID.** All 226 + 113 + 114 certificates and the covering are confirmed by my own programs |
| **Section 1 (b)** (the test of (S) for all degrees l > L) | **VALID** for every n ≥ 3 |
| **Remark in Section 3.4** (log c ≤ 9(Σλ_lν_l²‖p_l‖²)^{1/2}) | **VALID** for every n ≥ 3; not used in the theorem |
| Rest of Section 3 | numerical evidence and heuristics, labelled so; not audited |

Fixes: text only (Section 5).

## 2. The difference to part A3

**Section 1 (b).** M_l = A_l+λ_lB_l is only another way to write M_l. For even l > L: |ν_l| ≤ |ν_L|, 0 ≤ ν_l² ≤ ν_L² and λ_l ≥ λ_L, for every n ≥ 3. If B_l > 0 and A_l+λ_LB_l > 0 for all values of ν_l, ν_l² in these intervals, then M_l = (A_l+λ_LB_l)+(λ_l−λ_L)B_l > 0. This is correct. The code agrees with the text: ν_L is the enclosure that was computed at l = L, λ_L is an integer, hence exact, and in A_l+λ_LB_l the interval for ν_l is used once, with the factor σ+λ_Lτ.

**Section 1 (a).** The new candidate (θ = 0, θ₂ > 0) only changes the choice of the numbers θ, θ₂ ≥ 0. (P) allows every choice, so this has no influence on the rigour. It is needed: my verifier of part A3, which did not have such a candidate, failed on all certificates for n = 10 near h = R. The reason was only its choice of θ, θ₂; with a similar candidate all certificates pass.

`diff` of `verify3.cpp` and `verify4.cpp` shows no other change.

**Remark in Section 3.4.** E log ρ ≤ 0 and E log b ≤ 0 (Jensen), so E log(h/ρ) ≥ log c. In isotropic position R/r ≤ √6. For 0 ≤ d ≤ log √6 one has d ≤ 1.515(1−e^{−d}). Further D ≤ s ≤ (yz)^{1/2}, y ≤ 5, z ≤ (R/c)²|∇b|² ≤ 6|∇b|² (because r ≤ 1 ≤ c). The constant is 1.515·√30 = 8.3 ≤ 9. Correct.

## 3. The computer part

**Reproduction.** `verify4.cpp` reproduces `verify_n9.txt`, `verify_n10.txt`, `verify_n11.txt` byte by byte.

**Own verifier (`code_audit_A4/verify_certs4.py`)**, no common code and no common arithmetic with `verify4.cpp`: that of part A3 with more candidates for θ, θ₂ and with another test of (S) for odd n. *n = 10:* exact rational polynomials in l, all degrees. *n = 9, 11:* every even l ≤ L (L ≤ 256) in ball arithmetic; for l > L a concavity argument: if η ≤ Zλ_L, then B and A+λ_LB are concave functions of ν, so it is enough to test them at the two points ν = ±|ν_L|. This is independent of the interval replacement in Section 1 (b), and it is sharper.

**Own covering (`code_audit_A4/verify_cover4.py`)**: that of part A2 with one more elementary reason for an empty box, Eρ^{n+2} ≤ R³. Without it one box for n = 11, with v₀ ≈ R, was not decided. Only certificates that my verifier has accepted are used.

| n | certificates verified | with c₁ = 1 | boxes for (P) | boxes in the covering | certificates needed | result |
|---|---|---|---|---|---|---|
| 9 | 226 of 226 | 3 | 37 004 | 40 732 | 186 | all covered |
| 10 | 113 of 113 | 2 | 23 499 | 36 520 | 105 | all covered |
| 11 | 114 of 114 | 2 | 29 499 | 47 542 | 107 | all covered |

**Outward rounding for larger powers (`code_audit_A4/test_rounding.cpp`, `test_rounding.py`).** The functions of `verify4.cpp` are called at random points and boxes, and their results are compared with exact rational values:
- powers x^a, a = −24,…,46, with derivatives (28 000 intervals for each n; relative width at points at most 1.2·10⁻¹⁴);
- ν_l up to l = 70 000;
- both functions of (P) with all first derivatives, and the final upper bounds of `verifyBox`: 16 308 exact evaluations for the certificates of n = 9, 10, 11 and 9108 for those of n = 5, 7, 8.

No violation. Control: with rounding to nearest in the same program the test finds more than 10⁵ violations, so it is sensitive enough.

**The step in `check_cover.py` that is not directed** (fix 2 of the audit of A2): with `vmax*(1+1e-14)` the program gives outputs that are identical to `cover_n9.txt`, `cover_n10.txt`, `cover_n11.txt`. My covering does not have this step.

**Tests of my verifier.** For n = 11 eight certificates were changed in 13 ways (`check_mutations4.txt`): a wrong sign of σ or τ, Z·1.3, T¹·0.5, R·1.08 and r·0.92 are always rejected.

## 4. Floating-point tests (evidence only)

`check_A4.txt`: the exact supremum of Ψ over all (y,z,s), without θ and θ₂, at 10⁴ random points per certificate: for c₁ > 1 at most −1.6·10⁻⁶, −7.1·10⁻⁶, −8.9·10⁻⁶ (n = 9, 10, 11); near the ball at most −0.037, −0.068, −0.055 times (ρ−1)²+(b−1)²+(c−1)². EΨ > 0 for 7 isotropic bodies of revolution that are not solutions and all certificates; smallest values 7.5·10⁻⁷, 8.3·10⁻⁷, 3.4·10⁻⁷. The polynomial forms in my verifier agree with the definitions at 5423 random points (`check_translation3.txt`).

## 5. Fixes (text only)

1. Say "computer-assisted" in the theorem itself.
2. `check_cover.py`: directed rounding of `vmax`, as in the audits of A2 and A3.

## 6. Novelty and wording

New as far as I can tell; the searches of today (reports A and A2) gave no result for all bodies in a fixed dimension n ≥ 3.

> **Theorem (computer-assisted).** Let 5 ≤ n ≤ 11. Every origin-symmetric convex body K ⊂ ℝⁿ satisfying (1) is an ellipsoid. No smoothness, further symmetry or closeness to an ellipsoid is assumed.

This is the wording for the parts A2, A3 and A4 together. With the theorem for n ≥ n₀ the problem is open for n = 3, 4 and 12 ≤ n < n₀; the status stays "partial". Section 3 of A4 (why the method stops near n = 12) may be mentioned only as numerical evidence.
