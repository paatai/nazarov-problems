Curated by Paata Ivanisvili

# STATUS: `paper/a1-weak-type-definability`

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)**

"The best constant in the weighted weak-type inequality has no formula". **Version 1.0**, built 30 December 2026, 20:24 PT. This file: 30 December 2026, 20:24 PT. Problem N027, the question about the constant C(Q), for dyadic martingale transforms on the line (d = 1).

| | |
|---|---|
| Pages | 37, 15 references, `amsart` |
| `main.tex` | md5 `9ab126a66ca3d0fe39c4f5cf505fca86` |
| `main.pdf` | md5 `a6768b0fb7f45e8b06b520c99a1eb09d` (changes with every build) |
| `AUDIT_paper_1.md` | md5 `5bb9e12fc5e5881c98af2b78e880cb2d`; ACCEPT WITH FIXES (5 minor, 1 cosmetic); programs in `code_audit1/` (in the report: `n027_AUDIT_paper_def_1_code`). The files `upper_outer_v2.cpp`, `upper_inner_v2.cpp`, `logs_v2/` there are intermediate versions; the official programs and logs are those in `certificates/` |
| `AUDIT_paper_2.md` | md5 `a2349ef989a20fccecb1194b8d61bb64`; ACCEPT WITH FIXES (5 minor, 1 cosmetic); no program files, two patches in its appendix |
| `certificates/` | the four programs, the data file `h64.bin` (10.7 MB), all logs, `README.md` with all commands |
| Target | `targets/a1-weak-type-definability/`, version 2 of 30 December 2026, 17:00 PT |
| Build | three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no errors, no warnings, no overfull boxes |

## What is proved, and with what help

- **Theorem 1.1** (C(Q) near Q = 1 is not definable in any o-minimal expansion of the real field, and its germ is in no Hardy field) and **Theorem 1.2** (asymptotics with a periodic function P) are proved. Theorem 1.2 uses no computer. Theorem 1.1 needs Theorem 1.3.
- **Theorem 1.3** (P(log₂ 5/4) ≥ 1.26918, P(log₂ 7/4) ≤ 1.26915) is **computer-assisted**. The first number: directed rounding everywhere. The second number: 80-bit numbers with a slack that is larger than the rounding errors (g, g′, μ: below 10⁻¹⁷p; tested with 2·10⁻¹⁷p), 113 bits for the matrix B and for the certificate of the contact set, directed rounding for the limit problem. The programs assume that the processor follows the standard for floating point numbers and that the logarithms of the libraries are accurate.
- Nothing is proved about single values C(Q), about large Q, or about d ≥ 2.
- Both paper auditors derived all proofs again and repeated all runs. In the proofs they found one wrong sentence (Lemma 5.11, the error term for p = 0; its only use was right). In the certificate of the second number they found formal gaps at the levels 10⁻¹⁷p and 5·10⁻¹¹; the new programs close them, and the bound does not change.
- Independent checks of the parts before the paper was written: `n027_def_L_blind_reconstruction.md` (lower bound, the implication, the first number: PROVED, level 1) and `n027_def_U_blind_reconstruction.md` (upper bound for a majorant: PROVED, level 1; second number: PROVED at level 2 with an own majorant and own programs, value 1.269143, **in double precision, without interval arithmetic**). So the rigorous proof of the second number is the one in `certificates/`; the blind check confirms it independently.
- The merge was made by paper auditor 1. All readers and auditors were automated.

## Final runs of the new programs (30 December 2026, PT)

| Program | Time | Result |
|---|---|---|
| `upper_outer.cpp`, function Φ, all levels | 19:48 to 20:23 | 1220346125 conditions (6.12), 517212554 rectangles in (E), 50 pairs left to F, **0 violations**, smallest slack 3.4·10⁻¹⁵p. Contact set: smallest margin 1.49·10⁻¹⁶ (pairs with their own λ: 2.43·10⁻¹⁷); at t_* and at the eight points −8.70·10⁻¹⁸ before the change of W; largest change of W: 4.34·10⁻¹⁸p there, and 9.37·10⁻¹⁹p for W ≥ Φ |
| `upper_outer.cpp`, function F, levels 1 to 738 | 19:53 to 20:23 | 1189431269 conditions, **0 violations** |
| `upper_outer.cpp`, function F, next to (1,1), 320 levels per octave | 19:48 to 19:53 | 9505 conditions, **0 violations** |
| `upper_inner.cpp`, b = 7/4 | 19:48 to 19:50 | G₀(2⁻¹¹) ≤ 0.3460788321, P(log₂ 7/4) ≤ **1.26914523** (the paper says 1.26915) |

The first two runs went on at the same time on 8 cores; so their times are longer than those in `certificates/README.md`. Test of the certificate of the contact set: if one value of a level function is changed by 10⁻¹⁶p, the program reports a violation.

## Fixes (exact texts in `REVISIONS.md`)

| Fix | Where (number of the change in `REVISIONS.md`) | Report |
|---|---|---|
| F1: Lemma 5.11, error term for p = 0 | Lemma 5.11, its proof, proof of Lemma 5.16 (6, 7, 8) | 1, issue 1; 2, issue 3 |
| F2: W at t_* and at the eight points | Section 6.7, "Contact" (13); `upper_outer.cpp` | 1, issue 2; 2, issue 4(a) |
| F3: pairs with λ closer to 1 | Section 6.7, "Contact" (14); `upper_outer.cpp` | 2, issue 4(b) |
| F4: right measure of the rounding errors in (6.12) | Section 6.7, "Result" (15, 16); `upper_outer.cpp` | 1, issue 3 |
| F5: hypotheses of Lemma 6.7 | Lemma 6.7, its proof, Section 6.7, "The limit problem" (9, 10, 11, 17); `upper_inner.cpp` | 1, issue 4 |
| F6: (6.17) at the beginning of the steps | `upper_inner.cpp` (the text was right) | 2, issue 5 |
| F7: `h64.bin`, quick test, log of an older program | `certificates/` | 1, issue 5; 2, issue 6 |
| F8: credits for the lower bounds | Section 1.5 (2) | 1, issue 6; 2, issue 1 |
| F9: numerical values without error bounds | Section 1.2, Remark 4.4, Section 7.2 (1, 4, 19) | 2, issue 2 |
| F10: three small precisions | jump with z₊ = z₋, criterion of Section 5.1, β₁ (3, 5, 12) | 2, optional 1 and 2; 1, optional 1 |
| F11: one sentence on the independent check | Remark 6.9 (18) | order of the coordinator |

Different texts for one place: in F1 the condition of audit 1, |k(u)| ≤ ℓ^C A(u), was taken, because then all terms with k(u) contain the factor A(u); in F2 and F3 the texts were joined; in F8 the longer text (audit 1) was taken. The patch `repairW` of audit 2 was not copied literally: the function `cert` does the same, with explicit limits.

**Two small points found during the merge** (in neither report; no number changes). (M1) W ≥ Φ, that is, the condition of Lemma 6.3(b), was also true up to rounding only (error about 9.37·10⁻¹⁹ p); the program now raises W there, too. (M2) If m_i ≡ 0, the program uses (1−λ)ω in place of ω in the last term of (6.7) for W. This is right, and the text now says it.

**Not applied:** optional items 3 and 4 of audit 1 (more tests mentioned in Remark 6.9; a sentence on the value 1.26914 of the majorant without error bounds): not needed. Optional item 3 of audit 2 concerns another paper: in `paper/a1-weak-type-exact` the open question on Q ↦ C(Q) is answered by this paper; a sentence with a reference could be added there. The sheet of N027 was not part of the audits and is not changed here.

## Records of the earlier versions

| Version | md5 of `main.tex` | Remarks |
|---|---|---|
| Copy for the paper audits, 30 December 2026, 16:25 PT, 37 pages | `4a938b22511df498bfd294b378610353` | read by both auditors |
| Version 2, frozen 30 December 2026, 17:00 PT, 37 pages | `ef1f6640e0644cd26a3ef2bc3f678135` | base of the merge; differs from the copy above in one sentence of Section 6.7, "Result" |

Checks of the target before the paper (exchange folder):

| File | md5 | Result |
|---|---|---|
| `n027_def_L_audit_hostile.md` | `fcbf851561b9e35be5b13d6c1e0a7412` | lower bound, both numbers, conclusion: VALID, some texts WITH FIXES |
| `n027_def_U_audit_hostile.md` | `3ef611a6a511c2fc491f13ba2514c8f2` | upper bound: VALID WITH FIXES |
| `n027_def_L_blind_reconstruction.md` | `e5ec9286266043fabb9b934a5d5933f2` | PROVED (level 1) |
| `n027_def_U_blind_reconstruction.md` | `b3062d22a42cf4b056afe890e438bc4f` | PROVED (level 1; the second number at level 2, double precision) |
