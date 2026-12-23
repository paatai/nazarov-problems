Curated by Paata Ivanisvili

# AUDIT — target `poincare-cube-lp-2` (N207; 22 December 2026, PT)

**Question.** P. Ivanisvili, F. Nazarov, A. Volberg, *Square functions and the Hamming cube: duality*, Discrete Analysis 2018, Paper No. 1, Section 3.5.1: the best constants c_p (in c_p(E|f|^p − |E f|^p) ≤ E|∇f|^p) and T_p (in T_pE|f − E f|^p ≤ E|∇f|^p) on the discrete cube are unknown for p ∈ [1,2).

## Verdict (22 December 2026, 01:26 PT): VERIFIED — N207 stays partial
For all 1 ≤ p ≤ 4/3, all n and all real f on {−1,1}^n: E|f|^p − |E f|^p ≤ (π/2)^{(4−3p)/2} E|∇f|^p. So (2/π)^{(4−3p)/2} ≤ c_p ≤ T_p ≤ 1, with the exact values √(2/π) at p = 1 and 1 at p = 4/3, and c_p, T_p → √(2/π) as p ↓ 1.
Together with the target `cube-poincare-duality` (c_p = T_p = 1 for 4/3 ≤ p ≤ 2) and N206 (p = 1) the two constants are known exactly for p = 1 and for 4/3 ≤ p ≤ 2. **Both are open for every p with 1 < p < 4/3.** This target gives no new exact value; it gives a complete proof of the lower bound, which was on the sheet before only as a corollary of two preprints.

## Verdict table
| Statement (`constructor_A.md`) | Hostile audit A | Blind reconstruction A (level 1) | Proofs now on file |
|---|---|---|---|
| Theorem 1: max\|Tg\| ≤ √(π/2) max\|g\|, g real | VALID | VALID (Section 1) | two write-ups of the same method |
| Theorem 2: \|E g\|⁴ + E\|Tg\|⁴ ≤ E g⁴, g real | VALID (certificate checked with new code) | VALID (Section 3), with a different certificate | two different certificates here; a third one in `cube-poincare-duality` (its blind reconstruction, level 2) |
| Proposition 4.1: \|E g\|^q + (2/π)^{(q−4)/2}E\|Tg\|^q ≤ E\|g\|^q, q ≥ 4 | VALID | VALID ((2.1) there) | two proofs: truncation (Marcinkiewicz); Riesz–Thorin for scalar components |
| Theorem 3: the inequality for 1 ≤ p ≤ 4/3 | VALID | VALID (Section 2) | duality as in `cube-poincare-duality` |
| c_1 = T_1 = √(2/π), c_{4/3} = T_{4/3} = 1, limits as p ↓ 1 | VALID | VALID (Section 2, Step 3) | same argument |

- **Hostile audit A:** 21 December 2026, 23:33–23:54 PT; no mathematical gap; fixes F1–F3 (editorial).
- **Blind reconstruction A:** 21 December 2026, 23:25 PT – 22 December 2026, 01:27 PT; level 1 (from `blind_statements_A.md` only); no correction to the statements.
- **Third reading** by the recorder (the author of the blind reconstruction), 01:27–01:32 PT: `constructor_A.md` and `audit_hostile_A.md` were read completely; no error found.

## Do the statements agree?
Yes. `blind_statements_A.md` and Section 1 of `constructor_A.md` have the same setting, the same Theorems 1–3 with the same constants and the same scope (real-valued functions, all n). Differences, none of them mathematical:
1. The blind statements name only c_p → √(2/π) as p ↓ 1; the constructor states it for c_p and T_p. The reconstruction proves both.
2. Proposition 4.1 is not among the blind statements; the reconstruction found and proved the same inequality.
3. Certificates for Theorem 2: constructor: 16F(g) − (d/dt)F(P_tg)|_{t=0} is a sum of squares, ten matrices of size ≤ 4, polynomial identity in seven variables. Reconstruction: 12F(g) − (d/dt)F(P_tg)|_{t=0} is a sum of squares, six matrices of sizes 2, 7, 6, 2, 3, 3, reduced to the finite case n = 5 (1768 coefficients). Here F(g) = E g⁴ − (E g)⁴ − E|Tg|⁴.

## Files
| File | md5 | Remark |
|---|---|---|
| `constructor_A.md` | 95976eac8cf6c833acd508580ac44843 (audited); 1a9de121fe6dbac78ff131cc606b5318 (now) | since the audit only the last section, "Errata after the audit", was added |
| `audit_hostile_A.md` | 95129172ed18416c1a603e9baaca7baf | |
| `blind_statements_A.md` | 3397a329814fe71bb901bf69c14d6036 | |
| `blind_reconstruction_A.md` | fd7ec1e3b28f1469a177907fdc8b0ee2 | |
| `code_A/certificate_data.py`, `verify_polynomials.py` | 571167e13d50fb121c5739d540429ed2, d2781901b1192b00b939302fe9978758 | part of the constructor's proof of Theorem 2 |
| `code_blind_A/verify_theorem2.py` | 920bb122d31a0565802aa5d7df5fc642 | part of the second proof of Theorem 2, and of the proof printed on the sheet |

The other files in `code_A/`, `code_audit_A/`, `code_blind_A/` are checks and are not used in a proof.

## Fixes of the audit
F1 (status of the earlier corollary), F2 (credits for Theorem 1), F3 (sheet text): applied on the sheet; F1 and F2 are listed as errata at the end of `constructor_A.md`.

## Known and new
- **Known:** Theorem 1 and the value at p = 1: T. S. Tomar (preprint, 21 October 2026; Theorem 1.1 and Appendix A of version 4, DOI 10.5281/zenodo.24644680; first public proof) and, independently, B.-X. Han and Y.-H. Wang (arXiv:2611.09620, 6 November 2026; Proposition 3.2, Example 3.3, Theorem 5.2, Corollary 6.1). Both are not refereed. The proofs here use their method. The reconstruction was written before these papers were read (the title of the second one, with the words "Fourier positivity", is in the statements file); it is not new.
- **Known in this project:** Theorem 2 (target `cube-poincare-duality`).
- **New as far as we can tell:** the combination, that is, Theorem 3 for 1 < p < 4/3. It was derived on 21 December 2026 as a corollary (`catalog/recheck/sweep2_G.md`); this target is its first complete proof. Two literature searches (audit, 21 December; reconstruction, 22 December) found no bound for 1 < p < 4/3 other than the published ones listed on the sheet.

## Open
The exact values of c_p and of T_p for every p with 1 < p < 4/3; whether c_p = T_p there; where the constants become 1 (T_p < 1 for p ≤ 1.1122; numerical experiments suggest c_p = 1 for p ≥ 1.12, in which case the lower bound is not sharp for 1.12 ≤ p < 4/3).

## Recorded
Sheet N207, item (5), 22 December 2026, 01:32 PT; it replaces the former items (5) and (6). The sheet prints complete proofs of Theorem 1 and Theorem 2 (the second certificate). The six matrices were read back from the LaTeX source of the sheet, compared with the verified ones, and the exact check for n = 5 was run with them. The wording of the new sheet text has been read only by the recorder.
