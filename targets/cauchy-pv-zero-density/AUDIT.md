Curated by Paata Ivanisvili

# AUDIT — target `cauchy-pv-zero-density` (N054; fourteenth pass)

Origin: `targets/FOURTEENTH_PASS_BRIEF.md`, area C (measures with vanishing principal-value Cauchy transform).

## Constructor A (bc-5201a2e0; delivered 13:42 PT)
`constructor_A.md` md5 aa9c4303c6a252d5848c6f7918e52070, 553 lines; `code_A/` (evidence only).

**STATUS: PROVED** (constructor), a partial answer (positive measures; complex measures under extra hypotheses). Not verified yet.

**Theorems.** 1: a finite positive measure gives mass zero to the set of points of zero linear density at which the principal value exists and equals a given holomorphic
function. 2: a finite positive measure without atoms whose principal-value Cauchy transform vanishes almost everywhere is carried by countably many rectifiable curves and is
absolutely continuous with respect to arc length (uses Tolsa, GAFA 2007). 3: a characterization by one-sided gradients of the potential. 4 and 5: complex measures with
locally holomorphic phase, and all complex solutions with a finite exceptional set. Open: a full characterization for complex measures.

**Launched about 14:10 PT:** hostile audit A (bc-b7fd207c), due 15:25 PT; blind A at level 1 (bc-3d8e4c73; claims C1–C7 in `blind_statements_A.md`), due 15:30 PT.

## Hostile audit A (bc-b7fd207c; 14:41 PT; `audit_hostile_A.md`, md5 b994522e88b066dfa6e517729691eb3e)
**VALID WITH FIXES; no mathematical error.** All statements are correct as written and all proofs close. The fixes F1–F6 change credits and wording: the log identity and the strategy of Theorem 1 go back to Carleson (1985) and to Jones and Wolff (1988) on harmonic measure; for the part of μ that is
absolutely continuous with respect to area, Theorem 1 was known (Tolsa–Verdera; Melnikov–Poltoratski–Volberg, Corollary 4.4). New as far as the auditor can tell: the lower bound for arbitrary positive densities, Theorem 1 for the singular part, Theorem 2 without a density hypothesis.

## Blind reconstruction A, level 1 (bc-3d8e4c73; 14:41 PT; `blind_reconstruction_A.md`, md5 107307c0c015efc8c5e070b59448898d)
**C1–C6 VALID, with complete independent proofs; C7 VALID with one attribution** (the uniqueness of the positive measure for a given right-hand side is Proposition 5.23 of Martínez-Finkelshtein and Rakhmanov; the sheet already says so). The entropy inequality is proved in a different way
(divergence identity, coarea formula and Hopf's Umlaufsatz, no Morse assumption), and the localization uses a gluing step instead of sweeping.

## Coordinator's verdict (14:42 PT)
**VERIFIED** (hostile audit and blind reconstruction both passed). F1–F5 are applied to `constructor_A.md` (new md5 32fdf1b942c64ac393d86deef7dde046; the audited version is in the git history); F6 is the auditor's sheet patch, applied. Recorded on N054 as a partial result (half): positive solutions without atoms are carried by
countably many rectifiable curves and are absolutely continuous with respect to arc length. Open: general complex measures; an intrinsic description of the rectifiable solutions. Paper: `paper/cauchy-pv-zero-density/` (final since 21 December 2026, 16:38 PT).

**Addendum (14:44 PT).** Final version of `audit_hostile_A.md` (only its closing lines changed): md5 642deb08adfc64c5052d9ea81507506a.

## Extension to complex measures: second check and verdict (16:38 PT)
**The claims** (`blind_statements_B.md`): R, the localized Radó theorem; A, uniqueness at points of zero linear density for all complex measures; B, rectifiability for complex measures of finite upper linear density. They were found in the blind reconstruction A (its Section 9).
- **Hostile checks:** paper audit 1 (`paper/cauchy-pv-zero-density/AUDIT_paper_1.md`): R, A and B VALID. Paper audit 2: R and A checked line by line, no gap.
- **Blind reconstruction B, level 1** (bc-a77103d0; `blind_reconstruction_B.md`, md5 14e8cbff7aead173f239a7193c43bd77): **R, A and B VALID**, with own complete proofs; nothing found in print. "Without atoms" is redundant in B.

**VERIFIED.** Recorded on N054, which stays partial. Consequence: no solution, complex or positive, has dimension greater than one; Melnikov, Poltoratski and Volberg had left this open (p. 291 of their paper). Open: complex solutions without atoms and with infinite upper density; an intrinsic description of the rectifiable solutions.

**Paper** `paper/cauchy-pv-zero-density`: FINAL (20 pages), now for all complex measures. The two paper audits passed with fixes, all applied. The new Section 6 and the proof of Theorem 5 were read once more after the merge.

**Added on 2026-12-30, 15:27 PT.** The complex solutions, which this file lists as open, are described now: Theorem 2 of the sheet N054 (`targets/cauchy-transform-zero-8/AUDIT.md`, `targets/cauchy-transform-zero-9/AUDIT.md`; for measures with atoms the equation itself remains at every atom); their structure (a density on a rectifiable set and point masses) was completed in `targets/pv-cauchy-measures-2`.

**Added on 2026-12-30, 22:55 PT.** N054 is solved since 30 December 2026, 22:17 PT, as an open-ended question, for all finite measures, positive or complex; the label with its limits and all votes are at the end of `targets/cauchy-transform-zero-12/AUDIT.md`. The statements on the label above describe the state at their time.

**Added on 2026-12-31, 06:30 PT.** N054 is partial again, see the end of `targets/cauchy-transform-zero-12/AUDIT.md`. No theorem has changed.
