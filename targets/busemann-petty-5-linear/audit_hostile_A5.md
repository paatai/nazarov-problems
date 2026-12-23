Curated by Paata Ivanisvili

# Hostile audit A5 — `targets/busemann-petty-5-linear/constructor_A5.md` (problem N112, dimension 12)

**Status: final, 15:52 PT, 22 December 2026 (started 15:49 PT).**
**Audited version:** md5 `8c44184913a7e5593639cd4a8cc2593b`, equal to `MAIN_READY_A5.txt`; the md5 values of all files listed there were checked as well.
**Not read:** `blind_statements_A5.md` and the other blind files on A3–A5.

## 1. Verdict

| Claim | Verdict |
|---|---|
| **Theorem 1‴** (n = 12: every solution is an ellipsoid; computer-assisted) | **VALID.** All 128 certificates and the covering are confirmed by my own programs |

Nothing in the theory is new: Lemma 1 and Propositions 2 and 3 are those of A3 (`audit_hostile_A3.md`), the test for the high degrees is that of A4, Section 1 (b) (`audit_hostile_A4.md`), and Sections 1–4 of A2 hold for all n ≥ 3 (`audit_hostile_A2.md`).

## 2. The programs of the author

`verify4.cpp` is unchanged (same md5 as in A4); it reproduces `verify_n12.txt` byte by byte. `check_cover5.py` differs from `code_A2/check_cover.py` in two comment lines and in one line of code: `vmax=float((C2**n).b)*(1+1e-14)`. This is the correction that the audit of A2 asked for (fix 2), and it is correct.

## 3. Own verification

Programs of the audit of A4 without any change (`code_audit_A4/verify_certs4.py`: exact rational polynomials in l for (S), all degrees; Bernstein and Taylor bounds in ball arithmetic for (P); exact division for (P″). `code_audit_A4/verify_cover4.py`: adaptive covering). Outputs in `code_audit_A5/`.

| n | certificates verified | with c₁ = 1 | boxes for (P) | boxes in the covering | certificates needed | result |
|---|---|---|---|---|---|---|
| 12 | 128 of 128 | 2 | 47 771 | 51 300 | 122 | all covered |

**Outward rounding of `verify4.cpp` for these certificates** (`test_rounding.txt`; exponents up to 20, powers up to 46): 28 000 powers, ν_l up to l = 70 000, and 4608 exact rational evaluations of the two functions of (P) with their gradients and of the final bounds: no violation.

**Tests** (evidence only).
- 9 certificates changed in 13 ways (`check_mutations4.txt`): a wrong sign of σ or τ, Z·1.3, T¹·0.5, R·1.08 and r·0.92 are always rejected.
- My polynomial forms agree with the definitions at 1529 random points.
- The exact supremum of Ψ over all (y,z,s), without θ and θ₂, at 10⁴ random points per certificate is at most −1.0·10⁻⁵ for c₁ > 1, and near the ball at most −0.068((ρ−1)²+(b−1)²+(c−1)²). EΨ > 0 for 7 isotropic bodies of revolution that are not solutions and all certificates (smallest value 1.5·10⁻⁷). (`check_A5.txt`.)

## 4. Fixes

One, text only: say "computer-assisted" in the theorem itself.

## 5. Wording

> **Theorem (computer-assisted).** Let 5 ≤ n ≤ 12. Every origin-symmetric convex body K ⊂ ℝⁿ satisfying (1) is an ellipsoid. No smoothness, further symmetry or closeness to an ellipsoid is assumed.

This is the wording for the parts A2–A5 together. With the theorem for n ≥ n₀ the problem is open for n = 3, 4 and 13 ≤ n < n₀; the status stays "partial". Novelty: as in the reports A2–A4; no new search was made for n = 12.
