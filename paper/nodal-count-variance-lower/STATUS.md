Curated by Paata Ivanisvili

**22 December 2026, 19:35 PT: a note on open questions (3) and (4).** A dated note after question (4) in Section 1.5: the quotient R⁻³ Var N(R; F_a) has a finite limit, and under the hypothesis of Theorem 6(a) the limit is positive and the count is asymptotically normal (`paper/nodal-variance-stationary`, Corollary 6). New reference [13]; the later references have moved by one. No theorem, proof or number of a statement changed. The new sentences were not read by the paper auditors. Exact old and new text: `REVISIONS.md`. `main.tex` md5 `e8d924bd7191f164062c62b275a4846b`, `main.pdf` md5 `b14433121b1c5faa2e8657da365a8b2d`, 21 pages. The text before (commit 807d3bcb): `main.tex` md5 `44aec3703c3846aab39f7dd8218ed8f2`, `main.pdf` md5 `1f08940d1b95b27e12248f5bf81bc08b`. Other md5 sums and page numbers in this file are older.

# STATUS — paper/nodal-count-variance-lower

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

- **Title:** Lower bounds for the variance of the number of nodal components of Gaussian fields. **Pages:** 21, `amsart`, 21 references. **Date:** 22 December 2026, 04:25 PT.
- **Problems:** N096 (Theorems 1 and 3), N225 (Theorems 2, 4, 6, 7, Corollary 5), N094 (Theorem 3). **Target:** `targets/nodal-variance-lower`, parts D, E, F, G; all results are recorded as VERIFIED in its `AUDIT.md` (hostile audit and blind reconstruction, or an independent second proof, for each part).
- **Paper audits:** `AUDIT_paper_1.md` 178a04313489d5197d46389bf0044b15 (ACCEPT WITH FIXES, 0 fatal, 0 major, 15 minor); `AUDIT_paper_2.md` 908e261858e480fa9c18353c21fbebda (ACCEPT WITH FIXES, 0 fatal, 0 major, 8 minor). Both read all of draft 1, `main.tex` d226b42da80ddc5e5eb450777a8ee399, and found all proofs complete and correct.
- **Changes against draft 1:** `REVISIONS.md` 04221ee691e721e889e28464cf303582 (all 23 points, with the text that was used). Optional additions: `SECOND_CHECK_optional.md` a13ebccded08bf0c93d364f15e152a24.
- **Compilation:** three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no warnings, no undefined references, no overfull or underfull boxes; auxiliary files removed.

| File | md5 |
|---|---|
| `main.tex` | 44aec3703c3846aab39f7dd8218ed8f2 |
| `main.pdf` | 1f08940d1b95b27e12248f5bf81bc08b (changes with every build) |
| `code/density.py` | 2076221994b075073c8d94f02957ec09 |
| `code/density.txt` | 24d620ee2cec2c5762989d015d2e7f88 |

## Deviations from the audits

None in the fixes. Where both audits treat the same point, one text is used: audit 1 for the plane wave at the level 0, for the two quoted positivity theorems, for the method of Nazarov and Sodin and for the numbers Δ_e; audit 2 for Lemma 7.5. The optional remark of audit 1 on dimension one is replaced by the citation of a theorem of Slud (1994), which contains it.

## Statements and their sources

| Paper | Target | Proof used here |
|---|---|---|
| Theorem 1, Var N(f_n) ≥ cn | part E, Theorem G | Section 6, case (B) |
| Theorem 2, random plane wave, ≥ cR (discs; squares: Remark 6.1) | part E, Theorem G′ | Section 6, case (P) |
| Theorem 3, regular and symmetric regular ensembles, ≥ cL²/(1+Q_L) | part G, Theorem I | Section 6, cases (A), (B) |
| Theorem 4, non-singular spectral measure, ≥ cR^d | part F, Theorem H | Section 4 |
| Corollary 5, σ² > 0 (Question 1 of Beliaev–McAuley–Muirhead 2025, d ≥ 2) | Corollary H1 | Section 1 |
| Theorem 6, non-isotropic plane waves, ≥ cR³ | part D, Theorem D and addition A1 of the audit | Section 7 |
| Theorem 7, isotropic wave, conditional | part D, Theorem E | Section 7 |

Source reports (md5): `constructor_A4.md` fec1cba40f0c972cd85db62d7dd8f383, `constructor_A5.md` 8cdffc291e66365c5fb512289183b631, `constructor_A6.md` 9c156b87093b5e411728e4cdbdb99a17, `constructor_A7.md` 52cbcc8c99c247337b3eee6e2cf74cae, `blind_reconstruction_B.md` 176d087260ad7e3db07623c79e461834, `blind_reconstruction_D.md` 0924385bccceadf9cadd6f8794d7ec06, `blind_reconstruction_F.md` 0edaf4e367c1d6c382db6a4e1129138b, `blind_reconstruction_G.md` f6e477ee5c46f783dfee028fd8d916a5, `audit_hostile_D.md` 8fe1d642679864b1faf9662ec47280fb, `audit_hostile_E.md` bf93e94ba85342861dbdc0429ed9d08a, `audit_hostile_F.md` 5b0618e73078bade9f4280dbd9033389, `second_reading_C2_extension.md` 256212bfc48f04b3b9a6cc61f94303ca.

## Deviations from the reports

1. *One inequality for all cases.* Theorems 1–4 are deduced from Proposition 3.2 (fixed function h, positive operator B), which is Proposition 2 of `blind_reconstruction_F.md`. Changes: the bound for the sum of ⟨Bv_p, v_p⟩ by Jensen's inequality; no auxiliary noise on the path; the antipodal symmetry is built in (map ι, factor m₀); the loops are oriented such that in all cases a component is born when the critical value increases; the averaging over h is stated once (Proposition 3.3).
2. *C² instead of C³ sample paths in Theorem 4* (the target has C³). The extension is Section 7 of `audit_hostile_F.md`, checked in `second_reading_C2_extension.md` (VALID). In the paper it is proved in Lemma 2.2 (Step 3), Lemma 2.3 and Lemma 4.1; both paper auditors found the proof complete and correct. It fits Sodin's Theorem 1, whose moment condition gives exactly C² paths.
3. *Lemma 2.2* treats all dimensions, level and excursion sets, balls, cubes and the sphere at once.
4. *Not in the reports:* Remark 6.1 (isotropic planar fields with decaying covariance); both paper auditors: correct.
5. *Left out:* Theorem F of part D (contained in Theorem 4), the components of bounded diameter (Theorem 1.3 (c) of the companion paper), the older bound with the logarithm.

## Links

- The companion paper on upper bounds, `paper/nodal-count-variance-upper`, is quoted with its title, Theorem 1.1 (exponent 5/2) and Theorem 1.3 (components of bounded size). Compared with its `main.tex` 6b700d58831568fd246594c4b835825b. If these numbers or the title change, change them here.
- The numbers in Section 1.5 (2) are Monte Carlo values (`code/`), marked as evidence. No proof depends on them.
