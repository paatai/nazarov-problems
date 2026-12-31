Curated by Paata Ivanisvili

# STATUS: paper/abn-exponent-two-intervals

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied).**

"The exponent in the Amrein–Berthier–Nazarov inequality for two intervals against an arbitrary set". **Version 1.0**, 04:48 PT, 31 December 2026. Problem N131 (stays PARTIAL: the paper proves the exponent π if one of the two sets consists of at most two intervals; the question for all pairs of sets is open). Target `targets/abn-exponent-4`, part E (case (a) of the sheet).

| | |
|---|---|
| Pages | 17, `amsart` |
| `main.tex` | md5 `6021daf99bd5e3623039e449a0d68321` |
| `main.pdf` | md5 `bbdef3f623b4063ed09382a4778651dc` (contains a time stamp, changes with every build) |
| `AUDIT_paper_1.md` | md5 `12ce6c7e36658237fa01a68c9111c9c7` (programs in `code_audit1/`) |
| `AUDIT_paper_2.md` | md5 `7606360d09a85659bf8e3aa3d79c1ece` (programs in `code_audit2/`) |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no errors, no undefined references, no overfull boxes.

## The two paper audits
Both auditors read version 0.21 (md5 36ded7e64548f58e32abcaa5cb68e94f) line by line and derived every step again; Audit 1 had in addition two helpers, one for Sections 2 to 4 and one for Sections 5 to 7 with the program, who worked independently of each other. No fatal and no major point. All statements are true as printed.

| | Audit 1 | Audit 2 |
|---|---|---|
| Verdict | ACCEPT WITH FIXES: 3 minor and 8 cosmetic corrections, 4 optional changes | ACCEPT WITH FIXES: 1 cosmetic correction, 3 optional changes |
| Certificate | `code/cert_FI.py` read and run again: same numbers of boxes | read and run again; **own certificate** `code_audit2/own_cert.cpp` with an own interval arithmetic (no FLINT), other variables, the same numbers D: all inequalities proved; with wrong constants it fails |
| Tests | 60 000 random points of the final inequality (smallest relative margin about 0.047), 4000 random unions for Theorems 1.3 and 4.8, 260 random pairs for the exponents | 4000 random sets with 2 to 6 components, 400 000 points for Lemma 4.6, the function u_Σ from elliptic integrals, exponents of five pairs with 45 digits |

## Fixes and additions since version 0.21
| Place | Change | Source |
|---|---|---|
| Proof of Lemma 4.2 | why the derivative of θ exists; no circle with Lemma 4.1(c) | Audit 1, 1 |
| Proof of Lemma 2.5 | the full reason for the uniform convergence | Audit 1, 2 |
| Proof of Lemma 6.3 | the case m = k, in which one sentence was false; the proof was not affected | Audit 1, 3; Audit 2, F1 |
| Section 2.2; proofs of Lemmas 4.1(b), 6.2 and of Proposition 5.5(C) (two places) | short reasons, m(G) is the maximum over ℝ | Audit 1, 4, 5, 8, 9, 10 |
| Lemma 4.5, Proposition 5.2 | P does not touch M; the intervals I_i meet E (true in all applications) | Audit 1, 6, 7 |
| Proposition 6.4 | description of the program: factors and summands | Audit 1, 11 |
| Begin of Section 4 | credit: Kargaev and Korotyaev (1995) compared lengths of the components and heights of the slits before; new reference [KK] | Audit 2, O1 |
| After Theorems 1.1 and 1.2, Lemma 4.1(a) | the constant is not explicit; the better bound of the sheet is printed, with the reason why it is better; the branch of the square root is named | Audit 1, optional 1 to 3 |

Six of these places (the last two rows and Lemma 6.3) were also checked by a third reader; two more exact wordings of his are in the text. *Not taken (optional):* the margin 0.047 in the text (Audit 1, 4; it is in the table above); a proof by hand of the second inequality in (6.4) (Audit 2, O2; the program proves it); a sentence on the second certificate in the text (Audit 2, O3; it is in the table above).

In the copies of the programs and of the two helper reports (`code_audit1/second_reader_A`, `second_reader_B`) the names of local folders were removed; nothing else was changed.

## Results, and where the written proof comes from
1. Theorem 1.1: for every ε > 0 one constant C_ε with C(E,Σ) ≤ C_ε e^{(π+ε)|E||Σ|} if one of the sets is a union of at most two intervals and the other one is any measurable set of finite measure. The printed proof is the one of the blind reader of case (a): `targets/abn-exponent-4/E_two_intervals/blind_reconstruction_E1.md` (md5 73f652902ad82186c1ee6ea91bacc9ba), parts C1 to C6. A different proof with another certificate is in `constructor_A.md` in the same folder, with two hostile audits.
2. Theorem 1.2: explicit exponent for two intervals at distance g; the model is `targets/abn-exponent-4/D_bound/BOUND_FINAL_D.md`, Section 4. The sheet N131 has better bounds of this kind; the paper says so.
3. Theorems 1.3 and 4.8: several maxima of the Martin function of a finite union are controlled together by its measure.
4. Quoted from `paper/abn-short-intervals` (final): Lemma 2.1, Theorems 1.3(c), 1.4, 1.5, Lemma 5.1(b).

**Computer-assisted part:** Lemma 6.1 for 1/10 ≤ q ≤ 1/2 and Proposition 6.4, two inequalities between elementary functions of two variables, in ball arithmetic: `code/cert_FI.py` (needs python-flint, less than one second), output `code/cert_FI_output.txt`. Everything else is by hand.

## What stays open
The exponent π for all pairs of measurable sets; by the sheet N131 it is enough to know it for pairs of finite unions of intervals in which both sets have at least three components.

## Not checked
The proofs of the quoted theorems of the final papers `abn-short-intervals`, `abn-constant`, `abn-two-intervals` were not read again in these audits, only their statements. Some references were compared only with registries or quotations (listed in the reports).

## Checks before the paper audits
Two internal hostile readings of version 0.1 (Sections 1 to 4; Sections 5 to 7 and the program): no fatal and no major error, 27 small points, all carried out in version 0.21; one of the readers wrote an own certificate for both inequalities. Numerical tests: `code/check_geometry.py` (2000 random sets), `code/check_FI.py` (20 000 random points).
