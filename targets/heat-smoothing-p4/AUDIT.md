Curated by Paata Ivanisvili

# AUDIT — target `heat-smoothing-p4` (N213, heat smoothing conjecture of Mendel and Naor, real functions, exponents p > 2; 22 December 2026, PT)

**Question.** Is there for every p > 2 a constant c > 0 with ‖e^{−tΔ}f‖_p ≤ e^{−cdt}‖f‖_p for all n ≥ d ≥ 1, t ≥ 0 and all real f on {−1,1}^n whose Walsh spectrum lies in {|S| ≥ d}? The analogue in Gauss space, with L = −Δ + x·∇ on R^m and Hermite degrees ≥ d, follows from the statement on the cube; it is open, too, for p > 2 and m ≥ 2. *(Added on 30 December 2026: the analogue in Gauss space is proved since for every p ≥ 2, see `targets/heat-smoothing-7W/AUDIT.md`.)*

## Verdict (22 December 2026, 07:15 PT): VERIFIED (two parts, valid with fixes, all applied). The conjecture is not settled for any p > 2, on the cube or in Gauss space; N213 stays **partial**, literature status PARTIALLY SOLVED

M_β(t) = sgn(t)|t|^β; T_D = tails of level D on the cube; V_{d,D}(R^m) = polynomials on R^m with Hermite degrees in [d, D].

**Part A (`constructor_A.md`)**
- **Theorem 2.** On the cube the conjecture for p is equivalent to a norming form: dist_{L^p}(M_{2/p}(g), T_D) ≥ c‖g‖_2^{2/p} for all g of degree ≤ k and D ≥ max(1, Ck). Constants: c = 5/9, C = 2^{3p−1}(ln 8)/c_0 in one direction, c_0 = 4(p−1)c^p/(p²(c^p + 2^{p−2})C) in the other.
- **Theorem 1 is replaced.** It was conditional on (1D_p): for every window [d, D] and every t > 0 the supremum of ‖e^{−tL}f‖_p/‖f‖_p is the same in all dimensions. **(1D_p) is false for every p > 2.** What is true and recorded: (i) the Gaussian statement is equivalent to the comparison A_m(d,D;t) ≤ A_1(d,D;εt) with some ε > 0; (ii) ε = 1 is impossible for every p > 2; exact example for p = 4, d = 4, D = 6, m = 2.

**Part A2 (`constructor_A2.md`), p = 4, Gauss space**
- **Theorem 3.** A criterion for E f³Lf ≥ λE f⁴ on V_{d,D}(R^m) that does not depend on m: a finite system of linear equations, one for each isomorphism class of multigraphs on four vertices, for positive semidefinite matrices.
- **Theorem 1.** E f³Lf ≥ λE f⁴ and ‖e^{−tL}f‖_4 ≤ e^{−λt}‖f‖_4 on V_{d,D}(R^m) for all m, for (d,D;λ) = (1,3;0.92), (1,5;0.89), (2,4;1.76), (2,6;1.68), (3,5;2.57), (3,7;2.43), (4,6;3.36), (5,7;4.10). Computer-assisted, exact rational certificates.
- **Proposition 2.** One-variable upper bounds; every λ is within 4% of the best constant, in every dimension.
- **The best constants are not the same in all dimensions:** for (4,6) more than 3.41 for m = 1 and at most 3.4034 for m = 2.

**Why "partial".** Theorem 2 and part (i) are reformulations. Theorem 1 of A2 concerns eight finite windows; nothing follows for tails without an upper bound for the degree, and nothing for the cube.

## Files

| File | md5 | Time (PT) |
|---|---|---|
| `constructor_A.md` (audited version) | 6152e95cdb9cd64dd094e443388b18d1 | 05:40 |
| `constructor_A.md` (now, with "Errata after the audit") | 7ca978debdcbc133721e9eb9e3753821 | 07:10 |
| `constructor_A2.md` (audited version) | 1347ed0afe1c5d90ca412a5f5a781bc3 | 06:09 |
| `constructor_A2.md` (now, with "Errata after the audit") | 276fa5ce8c781ca8a6952c80cb90f8a2 | 07:10 |
| `audit_hostile_A.md` | e78536d08d6b3042ee1536b89c74d663 | 06:47 |
| `audit_hostile_A2.md` | 290213ac54f1fd9993368f77d66373f3 | 06:48 |
| `blind_statements_A.md` | d2b31ac19eb6a55e4fb99e008f38b1e1 | 05:41 |
| `blind_statements_A2.md` | cd0bb9bcb2138383d261931a66bc6c8d | 06:10 |
| `blind_reconstruction_A.md` | cf27b5561eb3863bb4acfc0b52a76617 | 06:27 |
| `blind_reconstruction_A2.md` | 42fb607f864b8e5089131b0d6706c460 | 06:57 |

Certificates: `code_A/cert_d_D.json` (md5 in `audit_hostile_A2.md`, Section 7) and a second, independent set in `code_blind_A2/`. To repeat the exact part of the proof: `code_audit_A2/check_own.py code_A/cert_*.json` (seven seconds) or `code_blind_A2/verify.py cert_*.json` (one second). All other programs are evidence only. `ADDENDUM_A2.md` and the new part of `SKETCH.md` were **not** reviewed.

## Checks

1. **Hostile audit A** (05:46–06:47 PT). Theorem 2, Propositions 3 and 4: VALID. Theorem 1: valid implication with a false hypothesis; own exact counterexample for p = 4 (window [4,6]) and p = 6 (window [2,4]), found before the blind report was opened. Proposed sheet texts (viii), (ix): not accepted.
2. **Blind reconstruction A** (level 1; 05:47–06:27 PT). The same verdicts, with own proofs; own exact counterexample for p = 4; proof that (1D_p) is false for every p > 2 (Theorem 11: Laplace's method for Laguerre polynomials, D = d+2, m proportional to d); the repaired form (Theorem 1′).
3. **Cross-check** (audit A, Section 7): the example of the blind report recomputed in exact arithmetic; Theorem 11 and Theorem 1′ read line by line, all formulas derived again, limits confirmed numerically.
4. **Hostile audit A2** (06:30–06:48 PT). Theorems 1 and 3, Proposition 2: VALID. All eight certificates verified in exact arithmetic with own code; the positivity of the kernels is proved there without representation theory. Fixes F1–F3 (wording).
5. **Blind reconstruction A2** (level 1; 06:28–06:57 PT). VALID, with own certificates in other coordinates (sl_2 projections of polynomials in two groups of variables).
6. **Third reading** (07:05–07:15 PT) by the recorder, who is the author of both hostile audits. Both blind reports were read completely. `verify.py` and `refute_1D4.py` were run again. The example on the sheet, f = 248 − 272|x|² + 43|x|⁴ − |x|⁶, was integrated once more directly in the plane. No error was found.

## Fixes

| Fix | From | Applied |
|---|---|---|
| (1D_p) is false; Theorem 1 replaced by the equivalence and the examples; "supported by numerical tests" deleted | audit A, blind A | errata E1–E5 of `constructor_A.md`; sheet, (viii)(a) |
| the difference at p = 4/3 comes from a short window | audit A | errata E3 |
| missing references (Janson; Larsson-Cohn) | audit A | errata E7; sheet, credits |
| F1: maxima of the semidefinite program | audit A2 | errata E1 of `constructor_A2.md` |
| F2: the best constants depend on the dimension | audit A2, blind A2 | errata E2; sheet, (viii)(c) |
| F3: nothing for tails, nothing for the cube | audit A2 | errata E3; sheet, (viii)(c) |

## What was checked twice and what once

| Statement | Hostile audit | Blind reconstruction | On the sheet |
|---|---|---|---|
| Theorem 2 with its constants | VALID | VALID, own proof | (vii)(e), with proof |
| Theorem 1′ (equivalence) | VALID | proved | (viii)(a), with proof |
| the example for p = 4, [4,6] | exact recomputation | exact | (viii)(a) |
| (1D_p) is false for every p > 2 | line by line, numerical check | proved | (viii)(a), main ideas |
| criterion (A2, Theorem 3) | VALID | VALID, other coordinates | (viii)(b) |
| eight windows (A2, Theorem 1) | VALID, exact | VALID, own certificates | (viii)(c) |
| upper bounds r (A2, Proposition 2) | VALID, exact | VALID, exact | (viii)(c), rounded up |
| best constants for [4,6] differ for m = 1 and m = 2 | exact | exact | (viii)(c) |
| Propositions 3, 4 | VALID | VALID | no (routine, or contained in the examples) |
| Theorem 2 with c = 3/4, or with C = 17/c_0 | third reading | proved | no |
| a constant in front does not matter within one invariant space; one Gaussian variable with constant one (blind A, Propositions 8, 9) | third reading, line by line, correct | proved | no |
| the windows (d, d+2), d = 3, 5, 6, 7, 8: best constants differ (blind A2, 5.1) | numerical only, d = 3, 5, 6, 8 | exact | no |
| the difference grows like d^{1/2} (blind A2, Proposition 5) | not checked | proved | no |
| example for p = 6, window [2,4] | exact | numerical | no |
| in (vii)(c) of the sheet one value η < 1 is enough | proved | not covered | no |
| equality of all dimensions for d = 1 without an upper degree (Borell's inequality) | remark | remark for small t | no |

## Numerical evidence (not proofs)

- Short windows (D/d small): functions of several variables, mostly radial ones, give smaller quotients than functions of one variable; for p = 4 the loss is at most about 2% for d ≤ 10. Wide windows (for p = 4 about D ≥ 3d − 2) and no upper bound for the degree: one variable is best in all tests (p = 2.4, 3, 4, 6). Such tests have no power: they give the same picture for p = 3/2 and 4/3, where equality without an upper bound for the degree is false.
- The semidefinite program for p = 4: the largest λ is within 0.1% of the one-variable constant for (2,8), (3,9), and equal to it up to the accuracy of the solver for (2,10), (3,11), (4,12). For D = d+2 it is about 0.79·d at d = 26. So λ ≥ cd for all windows is plausible. It is open, and it would imply the Gaussian statement for p = 4.

## Known, new, open

- **Known:** one Gaussian variable, and analytic polynomials on C^m in all dimensions (Eskenazis, Ivanisvili); (C1) on the cube up to a factor (log d)² (Cortooms, preprint); failure for 1 < p < 2, also in Gauss space (Heilman, Ivanisvili, preprint); no rate above (2/p + o(1))d (Cortooms).
- **New as far as we can tell** (sixteen arXiv listings and web searches, 22 December 2026): Theorem 2, the examples against (1D_p), the criterion for this question and the eight windows. Theorem 1′ is elementary.
- **Open:** the conjecture for every p > 2; its Gaussian analogue in dimension m ≥ 2 (proved since, see the note above); certificates with λ ≥ cd for all windows (p = 4); whether the suprema for m ≥ 2 and m = 1 are equal if there is no upper bound for the degree.

## Recorded

Sheet N213, items (vii)(e) and (viii), head, "Previous results" (analytic polynomials; what remains open), "Still open", "Credits", references; openness file; progress log; index entry: 22 December 2026, 07:15 PT. The paper `paper/heat-smoothing-real` (version 2.1) does not contain these results; none of its statements is outdated by them.
