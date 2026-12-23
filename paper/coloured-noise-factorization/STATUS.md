Curated by Paata Ivanisvili

# STATUS — paper/coloured-noise-factorization

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

22 December 2026, 05:32 PT.

- Title: "The factorization formula for Brownian polymers in random fields correlated in time". 21 pages, `amsart`, 31 references.
- Problem N215 (Hurth–Khanin–Navarro Lameda–Nazarov 2023, Section 1, remark 2). Target `factorization-coloured-noise`; Section 10: target `polymer-uniqueness-weak-disorder` (remark on L¹).

| File | md5 |
|---|---|
| `main.tex` (869 lines) | 93fd4180e389a2727be71b1db433a4fd |
| `main.pdf` (21 pages) | 3038590165b078d9726c857665335984 |
| `AUDIT_paper_1.md` (fatal 0, major 1, minor 15) | 5af24aba1751114fabe1bc10407522fe |
| `AUDIT_paper_2.md` (fatal 0, major 2, minor 5) | 221a58b81146e949123b51f01b5d1d9a |
| `code_audit1/fixes.diff` | 127ea98c30c5eba0392738002c12311c |
| `code_audit2/fixes.diff` | 98c213d4a3f99648740265ac753eb5b5 |

Both audits read draft 1 (`main.tex` 8176290b698af727b9c4374359c55021), derived every step again, and report that all proofs are complete and correct. The major points are two missing references and one sentence of the introduction that claimed more than the paper proves.

Compilation: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes. Creator and Producer of the PDF are empty. No auxiliary files here.

## Theorems and their checks

"Both" means: hostile audit and blind reconstruction of the target, both VALID, with complete proofs of their own. In addition both paper audits checked every line of the table.

| Paper | Source | Checked before the paper audits by |
|---|---|---|
| Theorem 1 (mean, local limit theorem) | B Sections 3.1–3.5; C Section 4 | both |
| Theorem 2, existence and rate T^(−γ/2) | B Sections 4, 5; C Section 5.2 | both |
| Theorem 2, continuity in the tilt, exponent ϑ = min{γ,1} | B Lemma 7 | B; line by line by the auditor (H Section 11, E6) |
| Theorem 3 (a), exponent ϑ/2; (b) with exponent ϑ | B Sections 6, 7 | B; line by line by the auditor (H Section 11, E6). The weaker exponents of C: both |
| Lemmas 3.1–3.4 (expansion and bounds), all three classes | B Sections 2, 10; C, C2 use another expansion | both |
| Proposition 9.1 (conditions for (F3)) | B Section 9; C Lemma 1 | both |
| Proposition 9.2 (class (M)) | B Section 11; C2 Section 1 | both |
| Proposition 9.3 (a), (b) (drift; no heat kernel) | H; sheet N215, remarks (i), (ii); E5 | constructor's errata and auditor |
| Proposition 9.3 (c) (no Gaussian kernel beyond T^(3/4)) | B Section 8; C Section 7.1 with E2 | both |
| Theorem 4 (failure in L¹) | R | R2 (VALID, step by step), and the recorder of N215 |
| Remark 10.1 (lattice model), renewal argument written out here | R2 Section 2 | recorder of N215 |

| Short | File | md5 |
|---|---|---|
| C | `targets/factorization-coloured-noise/constructor_A.md` (with errata E1–E6) | eaac0ce51b9a8615466fec991429bdb4 |
| C2 | `constructor_A2.md` there (class M) | 344fc597c47ae6d9879806c65708d341 |
| H | `audit_hostile_A.md` there | 696bfacb4f966343679d174a8c216f0d |
| B | `blind_reconstruction_A.md` there | 1406e9579c168961640f010c529cf1e8 |
|  | `AUDIT.md` there | e89de8af2dcc2d937f3ec628adb5a33a |
| R | `targets/polymer-uniqueness-weak-disorder/remark_L1_failure.md` | 03fd53f126d9137d914575757110327c |
| R2 | `second_check_remark_L1.md` there | a3d31a373458786ee460216ebdb57e97 |

## Applied fixes

All 16 points of audit 1 and all 7 points of audit 2; texts in `REVISIONS.md`.

**Deviations from the audits (wording only).**
1. Five points were found by both audits (1-7 = M1, 1-9 = m2, 1-11 = M2, 1-13 = m4, 1-14 = m1); one wording each. For 1-9, 1-11 and 1-14 it is that of audit 1 (with "only" added in 1-11), for 1-7 and 1-13 that of audit 2.
2. m5: "in the middle of the blocks of G_i between I_L and I_R" instead of "in the middle of these blocks".
3. Three small changes that no audit asked for: Section 1.6 says "we do not treat the case β = β_{L²}" instead of "is open" (see the next section); one more credit to Mukherjee, Shamov and Zeitouni in Section 10; the corrigendum of [MV20].

## Not in the paper: optional additions of the audits

Both audits wrote additions with complete proofs. **None of them has had a second check, so none is in the paper.**

| Statement | Where |
|---|---|
| The limits of Theorem 2 are positive almost surely | `code_audit1/optional.diff`, Proposition 6.2 (zero–one law by mixing in time); `code_audit2/optional_additions.diff`, Proposition 6.2 (decorrelation in space). Two different proofs, found independently |
| For m ≠ 0 the formula without tilts is false at y = x | audit 1: Proposition 9.3(d), for the fields ξ_w; audit 2: Proposition 8.1, for all fields that are not constant, and also: the range o(t−s) of Theorem 3 is optimal |
| Model (1.9) with β = β_{L²} < β_c: the L¹ formula holds for d ≥ 4 and is false for d = 3 | audit 1: Proposition 10.1 |

The first diff applies after `code_audit1/fixes.diff`, the second one after `code_audit2/fixes.diff`; neither applies to the final text without changes.

## References

- Not seen in the original by any auditor: Sinai, Finner, Betz–Spohn, Birkner–Sun, Berger–Toninelli, Ioffe–Velenik, Mukherjee 2022. Finner's inequality is proved in the paper. The abstracts of Betz–Spohn, Ioffe–Velenik and Mukherjee 2022 were read during the merge; what the paper says about the others agrees with later papers that were opened.
- Kifer 1997: the theorem number and the diffusive scale are quoted through Hurth–Khanin–Navarro Lameda–Nazarov. The abstract on the publisher's page (opened today) says that the potential is a white noise with spatial parameters; so the noise is independent on disjoint time intervals, as the paper says.
- Boldrighini–Minlos–Pellegrinotti 2002: only the abstract is known; the paper says so.
- [Sh26] (Theorems 1.3 and 1.5) and [Che24] (Theorems 2.4 and 2.5) are unrefereed preprints; their statements were read, their proofs were not checked. The paper only reports what they state.

## Corrections elsewhere (tested on copies; both applied on 22 December 2026, 19:35 PT)

Both files are in `patches_elsewhere/`, for `patch -p1` in the folder of the file.

1. **Sheet N215**, `sheet_N215_credits.diff` (md5 02eecc725ce1467e20efcd552cc3dde6), for `problem.tex` 57b6f9e44b0635cea463ff54533ee773. Six replacements: Gerolla–Hairer–Li (2026) in "Previous results", in "What is open in the literature" and in the credit of the Gaussian part; Junk (2025) as the first factorization beyond the L² region; Gu–Ryzhik–Zeitouni have a central limit theorem, too; two references. The status words do not change. Result: 14 pages, no overfull lines.
2. **`paper/continuous-factorization`**, version 1.4, `continuous-factorization_v1.4.diff` (md5 20b2f0163c8347579b5af6a1bc50c411), for `main.tex` 4b742d05d1cfae74d302b3421038d34f (version 1.3). Nine replacements: the six that draft 1 of this file listed (this paper is cited in place of the problem sheet, Theorem 3 and Theorem 4), and three that audit 1 asks for in its Section 7 (Gerolla–Hairer–Li is cited, and "the polynomial rates for 3/4 ≤ σ < 1" are no longer called new without a restriction). The date in the version line has to be the date of the change. Result: 12 pages, no warnings.
