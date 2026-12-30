Curated by Paata Ivanisvili

# STATUS: paper/cube-poincare-duality

**Status: FINAL** (21 December 2026, 16:27 PT). The paper passed two independent paper audits, both with the verdict ACCEPT WITH FIXES; this version contains
the fixes of both. The target `targets/cube-poincare-duality/` passed its hostile audit and its blind reconstruction (levels 1 and 2).

- Title: *The sharp L^p Poincaré inequality on the Hamming cube for 4/3 ≤ p ≤ 2*. Problems N207 and N205.
- 18 pages, 21 references.
- Current version: 1.1, revision 1 (1.1: two status sentences on the case p = 1; revision 1: range of a quoted theorem; see the last two sections and `REVISIONS.md`).

| file | md5 |
|---|---|
| `main.tex` (version 1.1, revision 1) | `699eee180f7f7712f8ab770455bf6029` |
| `main.pdf` (version 1.1, revision 1) | `46b7d0d5ceb095db788c5c0064bd7056` |
| `main.tex` (version 1.1) | `86074e1c28e175bbfbba13ecfbab112a` |
| `main.pdf` (version 1.1) | `8e1dddab3ad93f8a41ccfc5f9b4c77f0` |
| `main.tex` of version 1, read by the third reader | `ee3e41d0c9aabb0e2875fb313ef89fb1` |
| `main.pdf` of version 1 | `629b7584faa71b2f3a925ca68a99fbfa` |
| `main.tex` of draft 1, the audited version | `8d922ee8f3515b0ea9e0be4a94f80827` |

Build: pdfTeX (TeX Live 2023), three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in this folder: 0 errors, 0 warnings, no undefined references,
no overfull or underfull boxes; auxiliary files removed. The PDF contains a time stamp, so its md5 changes with every build. No git write command was run.

## Paper audits

| audit | file (md5) | verdict | issues |
|---|---|---|---|
| 1 | `AUDIT_paper_1.md` (`07b764db1c40270e9067d25d8a7260d7`) | ACCEPT WITH FIXES | FATAL 0, MAJOR 1 (credit), MINOR 7 |
| 2 | `AUDIT_paper_2.md` (`bbd7dd44b96832f2aaecf793b8ca8859`) | ACCEPT WITH FIXES | FATAL 0, MAJOR 1 (credit), MINOR 8 |

**Applied:** all fixes of both audits: credits to Ben Efraim–Lust-Piquard and Hytönen–Naor (Sections 1.5, 6.3, 7.1) and to Naor–Schechtman; T_{≥2} for the operator T_2; equality in (1.2); the constant of
Durcik–Ivanisvili–Roos; wording and sources. Also the stronger Proposition 1.3(b), now for c_p and T_p with full proof, and the case q = 4 of the stronger form as a question (Section 9.1).

**Not followed literally:** Fix 7 of audit 1 asked for the folder of the numerical programs in Section 9.2. The paper does not name working files, so it says only that the evidence is floating-point. The programs
are in `targets/cube-poincare-duality/code_A/`. For the same reason the list of three programs in Section 3.4 was replaced by a description of the checks without file names.
Where the audits overlap: the credit in Section 1.5 combines both texts; in Lemma 3.3, Step 1, the wording of audit 2 was used; the proof of Proposition 1.3(b) uses no extra letter (audit 2 used κ, which has another meaning).

**Checked for this version:** both credits, INV18 (§§1, 2.2, 3.1, 3.5.1), ILHV, ZY, HW and IV17 (14) in the sources; the two new bibliography entries in Crossref; the program of Appendix A,
extracted from the final `main.tex`, ends with `[1419, 260, 36]`; floating-point searches for the new (7.1) (n ≤ 4, q = 5, 6, 8, 12) and for the question in Section 9.1 (n ≤ 5, 1850 starts) gave the maximum 1.

## Sources (read only)

| file | md5 |
|---|---|
| `targets/ROLES.md` | `7b20597746d6e3b58cd6d8d06b7ad008` |
| `targets/cube-poincare-duality/constructor_A.md` (main source, "C" below) | `11c33c8732dd24d3b0c6e5860403ca6a` |
| `targets/cube-poincare-duality/audit_hostile_A.md` ("H" below) | `6e93869d2fa3a5a2004dc88405dc2180` |
| `targets/cube-poincare-duality/code_audit_A/constructor_A_fixes.diff` (F1–F6) | `8d4ff0c16b7a926a5bf040513364721a` |
| `targets/cube-poincare-duality/code_A/verify_quartic_certificate.py` | `e68075974298e8bebe8441b406042bd3` |
| `targets/cube-poincare-duality/code_A/verify_symbolic.py` | `12150e78538fe95bac0e4e20a953b3f4` |
| `targets/cube-poincare-duality/code_audit_A/certificate_independent.py` | `d3236107bae38e25bfa8b11affc39a28` |
| `paper/poincare-cube-lp/main.tex` (companion paper, "P" below) | `84c5f4da5ee824143f629105b27450b4` |

Also read: the sheets of N207 and N205, `n207_sheet.diff`, `n205_sheet.diff`, and the stored outputs of the scripts.

## Map: numbered statements of the paper and their sources

"new" means: not in the sources in this form. Both paper audits found every numbered statement correct and every proof complete.

| paper | source | remarks |
|---|---|---|
| Theorem 1 | C, Theorem B (§2, proof §5) | H: VALID |
| Corollary 1.1, and the answers to (Q1), (Q2) after it | C, Corollary C (§2, §5), ledger D, §6 | H: VALID. (Q1), (Q2) are the questions of P, §1.1. Answer to P, Problem 1.10: H, §7 item 1 |
| Theorem 2 | C, Theorem A (§2, proof §4) | H: VALID |
| Theorem 3 | C, Theorem Q (§2, proof §3) | H: VALID WITH FIXES (F1), F1 applied |
| Theorem 4 | C, Theorem H (§8) | H: VALID |
| Corollary 1.2 | C, §6 "Gaussian corollary", with F3 and F4 | H: VALID WITH FIXES, both applied |
| Proposition 1.3(a) | C, ledger E' and §6; P, Theorem C(a) | H: VALID given P, Theorem C(a) |
| Proposition 1.3(b) and (7.1) | H, §7 item 3 (for T_p); the form for c_p: both paper audits | complete proof in §7.2; also verified in `targets/cube-poincare-even-exponents/` (Theorem 2) |
| Lemma 2.1 | C, (2.1) | stated for Hilbert-valued functions, as used in C, §8 |
| (3.1)–(3.4) | C, (3.1)–(3.2) | |
| Table 1, (V1)–(V3), the ten matrices, (3.5) | C, §3.2 | matrices compared by a script with the printed program and by H with C |
| Lemma 3.1, Table 2 | C, §3.2 (pivots) | the integer leading minors are new (exact computation) |
| Lemma 3.2 | C, proof of Lemma 3.1(a), where the fact is used without proof | the short proof is new |
| Lemma 3.3 | C, Lemma 3.1, with F1 | Step 1 is written out in more detail |
| (3.9)–(3.11), proof of Theorem 3 | C, (3.4) and §3.3 | (3.11) is the monotonicity argument of C in integrated form |
| Remark 3.4 | (a) H, §4 item 1; (d) C, §9 item 3 | (b) a test for n = 1 and (c) an illustration are new; both checked in exact arithmetic |
| Lemma 4.1 | C, Lemma 4.1 | stated for (L², L^{q₁}), q₁ > 2, instead of q₁ = 4; see C, §9 item 2, and H, §3 ("Section 9") |
| Lemma 7.1 | C, Lemma 8.2(b), first part | separated, because Section 7 also uses it |
| Remark 7.2 | H, §7 item 3 (statement only); last paragraph: audit 2, Fix 3 | the proof of the comparison with s_{p'}^p is new; checked by both paper audits |
| Lemma 8.1 | C, Lemma 8.1 | |
| Lemma 8.2 | C, Lemma 8.2 | uses Lemma 7.1 |
| Lemma 8.3 | C, Lemma 8.3 | other notation (f_z, b_0) |
| Lemma 8.4 | C, Lemma 8.4 | |
| Remark 8.5 | H, §7 item 2 | |
| Section 6.2 | F3, F5; P, Corollary H | |
| Section 6.3 | C, §6 "Why the ceiling…"; P, Proposition E | added: the sharp constant for the martingale field is 1/s_q (INV18, §1); the average over all orders is credited to Hytönen–Naor, §3, and gives the constant 1/s_q for Tg (audit 2, Fix 1) |
| Section 9.1 | C, §9 item 1; the question for q = 4: audit 2, Fix 9 | recomputed exactly |
| Section 9.2, Problem 9.2 | C, §9 item 2; H, §3 ("Section 9") | numerical evidence is marked as such |
| Problem 9.1 | C, §6 | |
| Problem 9.3 | C, §9 item 4; H, §7 item 2 | |
| Appendix A | new | compact version of the computation of `verify_quartic_certificate.py` |

## Fixes of the hostile audit of the target

F1 applied (Lemma 3.3, Step 1). F2 applied (§1.2: p = 1 is claimed in unrefereed preprints; no "first exact values" claim). F3 applied (§6.2). F4 applied
with a full density proof (§6.1, Step 2). F5 applied (§1.5, §6.2). F6 applied (§1.5). F7 concerns the sheets only.

## Deviations from the sources

1. Theorems B, A, Q, H of C are Theorems 1, 2, 3, 4 of the paper.
2. Notation: symmetric difference ⊕ instead of +; |A∩B| = r, o(i) = ℓ(i), Tg = h, vectors φ = **y**, sums Φ = **z**, ℓ_r = Λ_λ.
3. The Gaussian corollary is proved first for C_c^∞ functions and then by density, so no uniform integrability is needed.
4. Added sentences without a source in C or H, all elementary: κ_{4/3} ≥ s_4 = (3−√6)^{1/2} = 0.741… is the old bound at p = 4/3; the Riesz–Thorin theorem does not apply
   directly (§1.5); for p = 2 equality holds exactly for affine f (§5).
5. Numerical evidence is limited to §9.1 (the question for q = 4), §9.2, §9.3 and one sentence in §1.3, and is marked as evidence. The dimensions of the runs are given exactly (10, 40, 100, 200 for weight functions).
6. Not in the paper: the audit history, the tables of numerics, the sheet texts.

## Remarks on the sources and on citations

- No mathematical error was found in C or H beyond F1–F6.
- IV17 (Anal. PDE 10 (2017)): "Corollary 3" is the numbering of the **published** version (checked there). In arXiv:1606.08500v3 the number 3 belongs to another statement.
- IV20 (Rev. Mat. Iberoam. 36 (2020)): "(12)" is the numbering of the **arXiv** version; the published version was not accessible. The title is "Poincaré inequality 3/2 on the Hamming cube".
- BELP08: the published author name is "Ben Efraim", without a hyphen.
- The preprint record 10.5281/zenodo.23524863 now shows the date 28 November 2026 (the sheet of N207 has 21 October 2026).
- All 20 external references were compared with Crossref, arXiv or DataCite records. The quotations from INV17, INV18, DIR and ZY were compared with the texts.

## Checks made for draft 1 (scripts in `/tmp`, not part of the repository)

- The program of Appendix A was extracted from `main.tex` and, separately, copied from the text of `main.pdf`. Both copies run and end with `[1419, 260, 36]`.
  Thirteen single changes of matrix or table entries were all detected by it.
- The printed matrices and the printed Table 1 (read from the LaTeX source) agree with the program; Table 1 was compared on 1240 random pairs of sets.
- With the functions of Appendix A, (3.6) holds for all quadruples of subsets of {1,…,n}, n ≤ 5 (this also tests the independence of names in Step 1).
- (3.10) and Remark 3.4(c) were compared with the definitions in exact arithmetic, n ≤ 3; Remark 3.4(b), Table 2, the numbers 792 and 35, and Section 9.1 were recomputed exactly.
- The constants of Section 8 and of Remark 7.2 were recomputed in floating point.
- Random tests (n ≤ 7) of Theorems 1, 2, 4, of (7.1), of Proposition 1.3(b) and of Lemma 7.1 found no violation (evidence only).

## Third reader (after the merge; 21 December 2026, 17:51 PT)

A reader who had not written, audited or merged the paper read the final version completely and compared it with the audited draft, the two audits and the verified reports (`CONFIRM.md`, md5 bc0b147a405e4bab63a7413339f22233). Verdict: **CONFIRMED**. Corrections applied: none.

## Version 1.1 (status of the case p = 1)

- 2026-12-21 22:45 PT: **Version 1.1 (two sentences only).** §1.2 and Remark 7.2 said that T₁ = √(2/π), and the bound √(π/2) for ‖Tg‖_∞/‖g‖_∞, are claimed in unrefereed preprints. The proof has been checked
  since by two readers of this project (sheet N206). The two sentences now say so, name Tomar first, and state the consequence c_p ≥ (2/π)^((4−3p)/2) without "would". No theorem, proof or number changed;
  no new reference. Exact old and new text: `REVISIONS.md`. `main.tex` md5 86074e1c28e175bbfbba13ecfbab112a, `main.pdf` 18 pages, md5 8e1dddab3ad93f8a41ccfc5f9b4c77f0; clean log. The paper stays FINAL.

## Version 1.1, revision 1 (range of a quoted theorem; no theorem changed)

- 2026-12-22 09:16 PT: **one passage of §1.2.** The paper quoted Theorem 1.10 of Durcik–Ivanisvili–Roos (‖∇f‖_p ≥ ‖f − 𝔼f‖_p for f with values in {0,1} and all p ≥ 1.00114). For p ≥ 5 this inequality is false (indicator function
  of one point of {−1,1}²). The passage now states it for 1 ≤ p ≤ 2, with the reason, and names the range in which the quoted statement fails. This is a remark on the literature; no result of the paper uses it. No theorem, proof or number of the paper
  changed; no new reference. **The new sentences were not read by the paper auditors.** Exact old and new text: `REVISIONS.md`. Origin: `catalog/recheck/sheetcheck_f.md`, Section 3, item 9; checked a second time.
  `main.tex` md5 699eee180f7f7712f8ab770455bf6029, `main.pdf` 18 pages, md5 46b7d0d5ceb095db788c5c0064bd7056; clean log. The paper stays FINAL.

## Later result (not in the paper)

- 2026-12-30 14:37 PT: Proposition 1.3(a) says T_p < 1 for 1 ≤ p ≤ 1.1122. Now T_p < 1 for every p in [1, p*), where p* is the only number in (1,2) for which the best constant Λ(p) for odd functions of one Gaussian variable is 1, and 1.115575 < p* ≤ 1.11558. So the number p_c of Section 1 satisfies p_c ≥ p*. Sheet N207, item (4); `targets/poincare-cube-lp-3/AUDIT.md`. The paper is unchanged.
