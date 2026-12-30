Curated by Paata Ivanisvili

**30 December 2026, 05:42 PT: later preprints.** Abstract, and Section "What remains open": dated note that Problem 8 (S. Shao, arXiv:2612.41857) is answered positively in every dimension n ≥ 3 by an unrefereed preprint (sheets N112, N113). One reference added; no theorem and no proof changed. `main.tex` md5 787b19695ff67ff4dc8530457eae05da (before: ba77ecb406bc16c2a42f2ff437a29dbf), `main.pdf` 19 pages.

**29 December 2026, 18:40 PT: the repository of the texts of A. Vázquez is no longer public.** The words "(no longer public on 29 December 2026)" were added to the entries [Vaz1], [Vaz2] of the bibliography. No theorem, proof or number of a statement changed, and the new words were not read by the paper auditors. `main.tex` md5 `ba77ecb406bc16c2a42f2ff437a29dbf`, `main.pdf` md5 `4d5b8d658b0d95e0c5fb1c25eab87439`, 19 pages. Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no errors, no undefined references, no overfull boxes. The text before: `main.tex` md5 `c1d824ec9bba8685cc1ae128e4aa1d2a`, `main.pdf` md5 `1c926ffcf31db66b6a77ac010d53da9a`. Other md5 sums in this file are older.

**22 December 2026, 16:51 PT: credit to earlier texts.** Section 1.2, one sentence: for all large n and for bodies with symmetries positive answers had been stated before in unrefereed texts of A. Vázquez (14 December 2026; not checked by this project). New references [Vaz1], [Vaz2]. The theorems of this paper are not touched. No theorem, proof or number of a statement changed; not read by the paper auditors. `main.tex` md5 c1d824ec9bba8685cc1ae128e4aa1d2a, `main.pdf` md5 1c926ffcf31db66b6a77ac010d53da9a, 19 pages (other md5 sums in this file belong to earlier versions).

# STATUS: paper/busemann-petty-8-dimensions-five-six

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

Final since 16:37 PT, 22 December 2026. The results are recorded (N113, n = 5 and n = 6; hostile audits VALID, blind reconstructions at level 1), so the text has no provisos.

- Title: *The eighth Busemann–Petty problem in dimensions five and six*
- 19 pages, `amsart`; no warnings, no overfull boxes.
- `main.tex` md5 8f570c84e02437fab5b5eb0063975c80
- `main.pdf` md5 9db3cab2e179e9b5970f87d3146378fb
- Audited version of both audits: `main.tex` md5 87e212088f2806bc0555cbfaa93e617a.
- Paper audit 1: `audit1.md` md5 8aa5de596b0416c1c44ba3fb69ba1563 (0 fatal, 0 major, 14 minor). Paper audit 2: `audit2.md` md5 b2000c153ab6eee07861b7436e4f8be6 (0 fatal, 0 major, 7 minor). All changes: `REVISIONS.md`.
- Deviations from the audits: none in content; three choices of wording and rounding, listed at the end of `REVISIONS.md`.
- State of Problem 8 in the paper: yes for n = 3, 4 (companion), n = 5, 6 (this paper), n ≥ n₀ (companion); open for 7 ≤ n < n₀.
- Targets: `busemann-petty-8-small-n` (parts A2, A3; second proof for n = 6: the blind reconstruction of A3), `volume-product-global` (part A5, Theorem 10), `busemann-petty-8-dim-n` (part A, only Remark 2.2(b)). Problem N113.

## Sources

| file | md5 |
|---|---|
| `targets/busemann-petty-8-small-n/constructor_A2.md` | 40676a8040e244cf8e757c2d3b7e1b64 |
| `targets/busemann-petty-8-small-n/audit_hostile_A2.md` | d4a0dcac7277d0283205418b07445a7f |
| `targets/busemann-petty-8-small-n/blind_reconstruction_A2.md` | 485341d6f96a7f74ef94c6a53792c5e9 |
| `targets/busemann-petty-8-small-n/constructor_A3.md` | 4ecdb1df347fccd8f0dc783a60d84775 |
| `targets/busemann-petty-8-small-n/audit_hostile_A3.md` | 185a90984747dcd70f0f0b5cd5de1fb1 |
| `targets/busemann-petty-8-small-n/blind_reconstruction_A3.md` | 0ee7aaeefcad4c9f3694bbe0432c1464 |
| `targets/busemann-petty-8-dim-n/constructor_A.md` | 35125281e27f10d5ffb8474f46b57d11 |
| `targets/busemann-petty-8-dim-n/audit_hostile_A.md` | baa22c1591a9eb14b4cf29d98173cde1 |
| `targets/volume-product-global/constructor_A5.md` | 55299b61e14e60e5d4e90fbc900db048 |
| `targets/volume-product-global/audit_hostile_A5.md` | 7fabce14239ab886c6df0ea13c5d6932 |
| `targets/volume-product-global/blind_reconstruction_A5.md` | 4c69d0db3b0886916c3b9fff0e72de81 |

## Statements, sources, checks

| Statement of the paper | Source | Checks |
|---|---|---|
| Theorem 1, n = 5 | small-n, A2 | hostile audit VALID (fixes F1–F6), blind reconstruction level 1, recorded |
| Theorem 1, n = 6 | small-n, A3 | hostile audit VALID (fixes F1–F6), blind reconstruction level 1 by another route, recorded |
| Section 7.5 (second proof for n = 6: test function 1/h, L₂ form, 105 cells) | small-n, blind reconstruction A3, Sections 2–9 | complete proof in the text. Readers: its author, the writer of this paper and both paper auditors, who found it complete and correct; all 105 cells were confirmed with programs written from the text by the writer and by both auditors. The hostile auditor of A3 has not read it. Theorem 1 does not depend on it |
| Theorem 2 (explicit neighbourhoods) | volume-product-global, blind reconstruction A5, Theorems A and B | the statement with the slightly smaller numbers of Theorem 10 of A5 has three checks (constructor, hostile audit, blind). **The proof in the paper is the one of the blind report, and it gives the larger numbers η_n, ε_n of the paper; this proof has four readers (its author, the writer of this paper and both paper auditors, line by line: complete and correct).** All numbers in Section 8 were recomputed for 3 ≤ n ≤ 20000 |
| Proposition 2.1 (master inequality) | A3, Proposition 3; contains A2, Proposition 2 | hostile audits A2, A3; blind A2, A3 |
| Remark 2.2(b) (L₂ form) | dim-n, A, Proposition 1 | here a special case of Proposition 2.1, complete proof in two lines. The source has one reader (hostile audit VALID, no blind reconstruction). Nothing else of that file is used |
| Linear invariance (Section 2.3) | busemann-petty-8, Lemma 2.3; ANRY21, Section 2 | short proof in the text |
| Lemma 3.1 | A2, Lemmas 3, 5, 6; A3 (F1)–(F7) | audits and blind reports A2, A3 |
| Lemma 3.2 | A2, Lemmas 4, 8 | audits and blind reports A2, A3 |
| Lemma 4.1 | A3, Lemma 10 | hostile audit A3 (the blind report A3 does not need it) |
| Lemma 4.2 | A3, Lemma 11 | hostile audit A3 (the blind report A3 uses another estimate) |
| Lemma 4.3 and (4.6) | A3, Lemma 12 | hostile audit A3; blind A3, Lemma 8 |
| Proposition 5.1, criteria (E1)–(E3) | A3, Section 5; A2, Section 5 is the case P = 0, r₁ = r₀, S = ∞, δ = β = 0 | hostile audits A2, A3 |
| Lemmas 6.1, 6.2, Proposition 6.3 | A2, Section 6 | hostile audits A2, A3 (for n = 6), blind A2 |
| Lemma 6.4 | inequalities used in the verifying programs | proof in the text; the hostile auditor used the same inequalities, the writer derived them again |
| Section 7, n = 5 | `code/verify5.cpp` (everything in interval arithmetic) and `code/verify_n5.py` | both programs were run again in this folder's version: ALL PROVED, 235 of 235 entries |
| Section 7, n = 6 | `code/verify6.cpp`, `code/region6.cpp` (everything in interval arithmetic) and `code/verify_n6.py`, `code/verify_region_n6.py` | run again: ALL PROVED, 368 of 368 records; REGION PROVED |
| Section 7.5, computation | `code/second_n6.py` (ball arithmetic, 200 bits) and `code/second_n6.cpp` (interval arithmetic, no common code) | run again: ALL VERIFIED (both), 105 cells |
| Remark 7.1 (example of a certificate) | last record for n = 6, rounded | the inequality has a margin of 0.08; checked numerically and by hand at the end points |

*Check of the text against the certificates (writer).* The formulas of the paper (Sections 3–6 and 7.5) were programmed again directly from the text, in floating point, without using the verifying programs: `code_check_writer/` (evidence that text and programs agree, not part of the proof). For n = 5 all 203 cells are confirmed (39 by (E1), 96 by (E2), 68 by (E3)). For n = 6 the 310 cells excluded by (E2) or (E3) were compared with the output of `verify6.cpp`: the same criterion applies in each of them (204 and 106), N₁, b, b′, T, D_T and the bound for E F agree within 2·10⁻⁴, S_ω and S_y within 1.2·10⁻³ and D₁ within 0.6 per cent; only in the 15 cells with λ ≥ 2.28 are the differences for S_ω, S_y, D₁ larger (D₁: 6 per cent), because there these bounds are square roots of numbers near 0. For the second proof all 105 cells are confirmed. With the rounded numbers of Table 1 the function F of Proposition 6.3 satisfies F ≥ ¼(x−1)² with room (factor 0.57 instead of 0).

## Fixes of the audits that are in the text

- A2: F1 (Lemma 6.1 is stated for n ≥ 4), F2 (nothing is claimed for bodies that are not solutions; Remark 2.2), F3 (1+E U > 0, Proposition 5.1(a)), F4–F6 (the proof refers to the program in which also (5.7) and (6.2) are proved in interval arithmetic, and to the stored certificate file).
- A3: F1 (energy plus E ρ^{n−1}g(ρ); normalised mean), F2 (2.4306), F3 (1+E U > 0), F4 (the proof refers to `verify6.cpp` and `region6.cpp`), F5 (Borel functions; inequality (4.2) instead of a minimum), F6 (r₁ = max(r₀, 0.8 s_a)).

## Deviations from the reports

1. One framework for both dimensions: Proposition 2.1 with a general majorant e, Proposition 5.1 with all parameters; n = 5 is a special case.
2. The numbers in Table 2 for n = 6 are those of `verify6.cpp` (204 and 106 cells; the report counts 202 and 108, because in two cells with a certificate for F the sharper bounds already give D₁ > D_T).
3. Lemma 6.1 is proved by a direct substitution instead of the comparison of eigenvalue equations.
4. Theorem 2: proof and numbers from the blind report, see above.
5. The reason why the program does not settle n = 7 is not discussed; the paper only says that the linear programs were not sufficient in experiments.

## Programs and certificates

| file | bytes | md5 |
|---|---|---|
| `code/README.txt` | 2190 | 162b9b1773c586b44b36feb1fec3f7c8 |
| `code/convert5.py` | 1327 | 60064ff3af68156ad0bec525dca4fa11 |
| `code/convert6.py` | 1853 | e7b174bd7596baa95412236f6b7b7d81 |
| `code/convert_region6.py` | 477 | 3bba8268a5c1428bae0e064e976c0091 |
| `code/convert_second_n6.py` | 931 | 8255b66a62a968c0d68c9671246d174a |
| `code/p8_n5_certificates.json` | 491165 | b4985e84ab4342300f3ec0798110c95a |
| `code/p8_n6_certificates.json` | 1514909 | f639076dedeff55bc6f844c8a628c87b |
| `code/region6.cpp` | 6428 | b79b92f251d07ec4606463a06fc9757c |
| `code/region6.txt` | 578 | ece8e63f7b223e819d9af85ee383b451 |
| `code/region_n6.json` | 1462 | 169662395d62000dbf5dc377c0541775 |
| `code/search_n5.py` | 28632 | 93b148ddb6acb785fc6994cf917430ce |
| `code/search_n6.py` | 24517 | a4c415976658db97d763375839bea2c6 |
| `code/search_region_n6.py` | 653 | b11a08187f73281308324b5837add1c5 |
| `code/second_n6.cpp` | 16487 | 253b37b5dff50c9b37bdd60e7ee61114 |
| `code/second_n6.py` | 16461 | bf10374cbdf6c193a50aa857c1b25da5 |
| `code/second_n6.txt` | 476 | f60e202eed108cae9323b4e733968a49 |
| `code/second_n6_certificates.json` | 247654 | 4cb8aa2b9ebcc22396cd3152cde83d12 |
| `code/second_n6_cpp.txt` | 328 | 57d320e48dc8e6620bd2b2a99c190296 |
| `code/verify5.cpp` | 18402 | 0e65298213026e29eb5ed66020e5af71 |
| `code/verify5.txt` | 690 | 028bf75fd86a67975f5dbc7cf26b2880 |
| `code/verify6.cpp` | 21625 | f6e54c206e1acc2ae4bedf5d770d639a |
| `code/verify6.txt` | 50995 | 180e634e5ed0448871c049f59dcb44c6 |
| `code/verify_n5.py` | 18199 | 881aa5cbef1ffecbc2a3f3310ae74b50 |
| `code/verify_n5.txt` | 264 | 2a2997d30175468b04d8c863aa8498d0 |
| `code/verify_n6.py` | 17409 | eb1807581d742387c4abc998bc168920 |
| `code/verify_n6.txt` | 207 | 3b104f39a9c82aac18f0110ebec7f513 |
| `code/verify_region_n6.py` | 6261 | 02528b04415c05f569879e3e878a047b |
| `code/verify_region_n6.txt` | 311 | 0204874e3be43d0beeeb9a4cd81651a3 |

The programs `verify5.cpp`, `verify6.cpp`, `region6.cpp`, `convert*.py`, `verify_*.py`, `search_*.py`, `second_n6.*` are copies from `code_audit_A2`, `code_audit_A3`, `code_A2`, `code_A3`, `code_blind_A3` of `targets/busemann-petty-8-small-n`; only comments, file names and printed labels were changed (numbers of the paper instead of the numbers of the reports), and, after paper audit 1, the test of the covering in `verify5.cpp` and `verify_n5.py`, which is now strict (outputs unchanged). Both auditors ran all programs again. No file is larger than 2 MB.

## What a referee should check first

1. Proposition 2.1: the signs of e₀ and X ≥ 1; the use of the absolute continuity of S_K.
2. Lemma 3.2: the order of the signs of f_u−g, and that A+l·s is linear in s because E a = 1.
3. Proposition 5.1(c): the chord on [max(D₁,0), D_T], and that the constants c, k, S_ω belong to the same function ω.
4. Proposition 6.3: (6.4), and the far parts of Q, y, ω.
5. Section 7.2(4): how (5.7) is proved for all (v,x).
6. Section 7.5: (7.2), the splitting in degree two, and (7.4).
7. Section 8, Step 3: the constant 0.63.

## Open points

- `paper/busemann-petty-8` and `paper/busemann-petty-high-dimensions` still say that Problem 8 is open for 6 ≤ n < n₀ and cite the sheet N113 for n = 5. They should now say 7 ≤ n < n₀ and cite this paper (not done in this merge).
