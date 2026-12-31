Curated by Paata Ivanisvili

# AUDIT — target `turan-sharp-constant` (problem N129; checks of 29 December 2026, record of 31 December 2026)

This folder was checked on 29 December 2026 but was not put into the repository, although other texts name it. It is here since 31 December 2026, 13:33 PT. **Nothing on the sheet N129 and in the papers depends on it:** `../turan-exact-l2`, checked on the same day, has a stronger theorem with a short proof that does not use this text.

## Verdict: VERIFIED (hostile audit: VALID WITH FIXES; blind reconstruction, level 1: every claim VALID)

Let ρ(r) = 2r − 1 + 2√(r² − r). C is an absolute constant, J ⊂ I are intervals, r = |I|/|J|, and p is a sum of n ≥ 2 exponentials.

| Claim of `constructor_A.md` | Hostile audit | Blind reconstruction |
|---|---|---|
| Theorem 1 (real frequencies): ½ρ(r)^(n−1) ≤ T_(n−1)(2r−1) ≤ M_n(r) ≤ C n^C ρ(r)^(n−1), where M_n(r) is the best constant in sup_I abs(p) ≤ M sup_J abs(p) | VALID | VALID, with C n^7 |
| Theorem 2 (complex frequencies): (a) one-sided form, if Im λ_j ≥ 0; (b) the bound of Theorem 1 with the additional factor e^(abs(I) max abs(Im λ_j)) | VALID | VALID, with C n^7 |
| Corollary 3: lim A_n = 4 for the constant A_n of the sheet; M_n(r)^(1/(n−1)) → ρ(r) for every fixed r > 1 | VALID | VALID |
| Corollary 4 (a bound of Halász, 1983): abs(f(0)) ≤ C n^C e^(2n√a) max over [a, a+1] of abs(f), for f(x) = Σ b_j e^(μ_j x), Re μ_j ≥ 0, 0 < a ≤ 1; the 2 in the exponent is best possible | VALID WITH FIXES (C1, wording) | VALID; "best possible" uniformly in 0 < a ≤ 1 |

The two proofs are different. The constructor solves a ∂̄-equation with a weight that is a sum of translates of one subharmonic function. The blind reader builds an entire function with zeros at the frequencies and uses a contour integral.

## What the later theorem gives

`../turan-exact-l2/constructor_A.md`, Theorem 3 and Corollary 4; paper `paper/turan-exact-l2`: Turán's inequality with the constant 4 for every n and without a factor that grows with n; sup_I abs(p) ≤ n ρ(r)^(n−1) sup_J abs(p); the bound of Halász with n e^(2(n−1)√a), for all a > 0.

## Corrections of the hostile audit

`constructor_A.md` is the audited text and was not changed. It is to be read with Section 5 of `audit_hostile_A.md`:

- **C1** (Corollary 4): the 6 in the bound 30n²e^(6n√a) of Halász can be replaced by 2 if the factor 30n² is replaced by C n^C. The bound 30n²e^(2n√a) is not proved here.
- **C2** (Remark 2, not used): the last sentence of the remark does not follow. That M_n(r) ≤ T_(n−1)(2r−1) is false in general does not show that a factor in front of ρ(r)^(n−1) is needed.
- **C3 to C6:** notation; credits to G. Kós (Acta Math. Hungar. 119 (2008), for Lemma 4(ii)) and R. Zhang (arXiv:2607.10501v2); two sentences made clearer.

## Files

| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | 4852aee22f8672ac0a22bbf9bdcab0a1 | the audited text |
| `blind_statements_A.md` | 4ab2379b1821c2bbb516fba48f0a04a6 | statements given to the blind reader |
| `audit_hostile_A.md` | 32d44a111cbf6311d901f86026bc5f99 | hostile audit, 29 December, 10:21 AM to 12:33 PM PT |
| `blind_reconstruction_A.md` | 87978dc933a68082e83f4cda2f1e7c7a | blind reconstruction, 29 December, 10:21 AM to 11:10 AM PT |
| `MAIN_READY.txt` | 65bce17bfabeab8d3097a094e82a4921 | note of the constructor |
| `code_A/`, `code_audit_A/`, `code_blind_A/` | – | numerical tests; no proof uses them |

One other text calls itself conditional on the check of this one: `../turan-measurable-sharp-B/constructor_B.md` (Theorem 3, Lemma 8, Corollary 9). It was not checked itself and is not used (`../turan-constant-four-M/AUDIT.md`).

The label of N129 (**partial**) does not depend on this record.
