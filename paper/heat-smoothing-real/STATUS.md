# STATUS — paper/heat-smoothing-real

Status: **Version 1: draft (awaiting two paper audits)** (2026-12-09). `main.tex` md5 `bda048eb512a15b5e18fb8c919a0be66`,
`main.pdf` md5 `bdb9bd7a570f423acd84c8682859f123`, **12 pp.** Not committed: the writer ran no git commands that write.

- Title: *The heat smoothing conjecture on the Hamming cube: equivalent forms, top tails and narrow spectra*
- Problem: N213. The heat smoothing conjecture of Mendel–Naor, real case: ‖e^{−tΔ}f‖_p ≤ Ce^{−cdt}‖f‖_p for real f in the tail
  space of level d, 1 < p < ∞ (Ivanisvili–Nazarov, IMRN 2022, §1.3, quoted verbatim in §1.1). The conjecture is **not** solved
  (AUDIT.md: PARTIAL, modest). The paper proves Theorem A, Lemma B, Theorem C, Corollary D, Theorems E and F, Proposition G
  (certified bounds at p = 6), and states Problem 1.3 (‖Δg‖_p ≤ (1−c)n‖g‖_p for deg g ≤ εn) as the smallest open case.
  The numerics of §9 are presented as evidence only.
- Author line `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` and `pdfauthor={Curated by Paata Ivanisvili}`. The
  acknowledgment is exactly "This work was done with Grok Bot and Cursor agents." There are no affiliations, addresses or e-mail
  addresses. A grep of `main.tex` and `code/` for company and product names, e-mail patterns, `\address`, `\email` and `\thanks`
  finds only the acknowledgment line. There are no URLs.

## Files and checksums

| file | md5 | notes |
|---|---|---|
| `main.tex` | `bda048eb512a15b5e18fb8c919a0be66` | amsart, 529 lines |
| `main.pdf` | `bdb9bd7a570f423acd84c8682859f123` | **12 pages** |
| `STATUS.md` | | this file |
| `code/` | full list at the end | 45 text files (15 `.py`, 19 `.txt`, 10 `.json`/`.jsonl`, 1 `.md`), 328 KB in total, largest 37 KB |

- Build: pdfTeX 3.141592653-2.6-1.40.25 (TeX Live 2023/Debian), four passes in `/tmp/hsr-build`. No LaTeX or hyperref
  warnings, no undefined references or citations. **No overfull `\hbox`.** One overfull `\vbox` of 1.15pt on page 1 (title page,
  while `\output` is active), cosmetic. Seven underfull `\hbox`es in the `sloppypar` file list of §10, cosmetic.
- PDF metadata: Title as above (ASCII), Author "Curated by Paata Ivanisvili"; Creator, Producer, Subject, Keywords empty.
  The PDF md5 changes with every build (creation date); the value above is that of the copied file.
- No PDF, download or build product is in `code/`; build files stayed in `/tmp/hsr-build`, reruns in `/tmp/hsr-work`.

## Contents (paper numbering)

- §1.1: the question, verbatim from IN22 §1.3; the forms (C2), (C1), (W). §1.2: known results (Meyer/MN14, EI20 (1.1), IN22
  Cor. 1.1 and Cor. 1.3 (1.2), HMO17, EI20 Thms 1, 4, 10, DDF25 Prop. 1.8, Volberg, Zhang, EI23, IVX24 at p = 1).
  §1.3: Theorem A, Lemma B, Theorem C, Corollary D, Theorem E, Theorem F, Proposition G †. §1.4: Problem 1.3.
  §1.5: credits, novelty and verification (hostile fixes, blind reconstruction, marks).
- §2: (F1)–(F5); Lemma 2.1 (reflection), Lemma 2.2 (derivative test), Lemma 2.3 (Duhamel), Lemma 2.4 (vector-valued Chebyshev).
- §3: proof of Theorem A (Stein sector, Cauchy formula, halving time, submultiplicativity); Remark 3.1 (contour argument with
  the complexification step M1); Remark 3.2 (Liskevich–Perelmuter sector, κ_p = ln2·√(p−1)/p ‡); Remark 3.3 † (K-convex X).
- §4: proofs of Lemma B, Theorem C, Corollary D; §4.3 symmetric functions and juntas (M4); Remark 4.1 † (uniformly convex
  L^p(X)); Remark 4.2 (d = o(n) open).
- §5: proof of Theorem E; Proposition 5.1 ((i) both, (ii) †, (iii) ∗) on the L^∞ Bernstein constant; numerical k_min.
- §6: proof of Theorem F. §7: Proposition 7.1 (large times), β_p ≤ K_p †, Proposition 7.2 (barrier).
- §8: the certificate (integer Krawtchouk polynomials, exact projection, exact sixth-power sums), Table 1; p = 1.25 numerical.
- §9: numerical evidence (labelled), Problems 9.1, 9.2. §10: computations (each file, its source pass, usage).

## Numbering map (paper ↔ verification passes)

| paper | constructor A | blind reconstruction A (statements R1–R9) | hostile audit A | proof followed |
|---|---|---|---|---|
| Theorem A | Thm 0.3 | R1 (contour, Gaussian average) | Thm 0.3: VALID WITH FIXES (M1, M2); own proof | hostile's Stein sector + Cauchy proof (C = 2) |
| Remark 3.1 | Thm 0.3 (proof, constants C_p′, κ_p′) | R1 | M1 (complexification) | constructor + M1 |
| Remark 3.2 | remark after Thm 0.3 (LP angle) | R1 (`r1_sector_constants`) | §M1 notes | closed form ‡ |
| Remark 3.3 † | sentence after Thm 0.3 | — | M1 ("fine in substance") | written here from hostile's remark |
| Lemma 2.1 | Lemma 3.1 | used in R4–R6 | VALID | — |
| Lemma 2.2 | Lemma 0.1 | — | — | constructor |
| Lemma 2.3 | §0 ((C2) ⇒ (W)) | — | — | standard |
| Lemma 2.4 | via EI Thms 1, 4 | (F4) of R6/R7 (Lagrange interpolation) | — | blind |
| Lemma B | Lemma 3.8 | R2 | VALID | same in both |
| Theorem C | Thm 3.9 | R3 | VALID | blind (Lemma B on f, then (F5) on n − Δ) |
| Corollary D | Cor 3.10 | R3 (exact constant) | VALID WITH FIXES (M3, M4) | blind's constant; M3 chain; (B) ⇒ (C1) constructor |
| §4.3 juntas | Cor 3.10 ("inside juntas"), Cor 3.6 | — | M4 | hostile's fix |
| Remark 4.1 † | Remark 3.10(5) | — | VALID | constructor |
| Theorem E(a) | Thm 3.2 | R4 | VALID | constructor |
| Theorem E(b) | Thm 3.3 | R5 | VALID | constructor; B_p(1) = 1 remark |
| Theorem E(c) | Thm 3.4 | R6 | VALID | constructor with Lemma 2.4 |
| Proposition 5.1 | Remark 3.4′ | R8 ((iii): = n for k ≥ k_*) | VALID WITH FIXES (M5) | (ii) hostile M5(a), (iii) blind |
| Theorem F | Thm 3.5 | R7 | VALID | same in both, with Lemma 2.4 |
| Proposition 7.1 | Prop 2.1, Cor 2.2 | — | VALID | constructor |
| β_p ≤ K_p † (§7) | Prop 2.3 | — | VALID (`checks_A` §8) | constructor |
| Proposition 7.2 | §2 barrier | R9 (every ρ > √(p−1)) | VALID | blind |
| Proposition G †, Table 1 | §5 (mpmath floating point, 0.31n + 40 digits) | — | §4 exact certificates, M6 | hostile's certificate; six-digit bounds ‡ |
| paragraph after Problem 1.3 | Cor 3.7 (conditional) | — | VALID | constructor |
| Problems 1.3, 9.1, 9.2 | NOTE "smallest missing lemma", Lemma 0.2, §6 | — | — | — |
| §9 numerics | §5, §6 (failed routes) | — | M5(b), M6 labels | constructor's data |

## Hostile-audit fixes (`audit_hostile_A.md`)

| fix | where in the paper | done |
|---|---|---|
| M1: (W) is for real f; the contour proof needs (W) on the complexification | Theorem A proved by the hostile's Stein-sector + Cauchy argument (uses (W) on real functions only); contour proof kept as Remark 3.1 with the circular-average complexification (γ_p) | yes |
| M2: notation clash θ_p | Stein's angle is ω_p throughout; EI's angle appears only as φ_p = (π/2)(2 − α_p) in Remark 3.2; θ is the proportion | yes |
| M3: false intermediate inequality in Cor 3.10 | proof of Corollary D: λ ≥ a^r/(rn^{r−1}) = (c′^r/r)(d/n)^{r−1}d ≥ (c′^rθ^{r−1}/r)d, plus the blind's exact constant | yes |
| M4: "inside juntas" | §4.3: symmetric functions via permutation invariance; juntas on {−1,1}^J with n → m and w_[n] → w_J | yes |
| M5(a): small-k half of B_∞ ≍ min{k², n} | Proposition 5.1(ii), with the Taylor/Rolle argument | yes |
| M5(b): numerical sentence in a proved remark; heuristic claim | §5 after Prop. 5.1: "Numerically …", "at most 0.72n", "is a heuristic consequence"; §1.3 after Thm E "no such obstruction is visible numerically" | yes |
| M6(a): "certified" only for exact computations | Proposition G and §8 only; §9 says "evidence only", "local optimizations", "upper bounds for the true infima" | yes |
| M6(b): unjustified 10^{−288}·2^{O(n)} error bound | removed; §8 explains that the L² projection is unbounded on L^6 by an exponential factor (40-digit failure, ratio 0.994d) | yes |
| M6(c): n = 400 row rounded down | Table 1 prints 0.397732 (rounded up; certified) and lists the hostile's 0.39774 | yes |

## Item table

Marks in the paper: † = checked by the hostile audit only; ∗ = checked by the blind reconstruction only; ‡ = new in the paper,
awaiting audit; unmarked = both.

| item | status |
|---|---|
| Theorem A (statement; proof is the hostile's, the blind proved it by the contour), Lemma B, Theorem C, Corollary D, Theorems E and F, Lemma 2.1, Proposition 5.1(i), Proposition 7.2, Remark 3.1 | **both** |
| Proposition G and Table 1 (hostile's bounds 0.46898, 0.42594, 0.39774, 0.37914, 0.3673, 10/26), Remark 3.3 (K-convex), Remark 4.1 (uniformly convex), Proposition 5.1(ii), β_p ≤ K_p | **hostile-only** † |
| Proposition 5.1(iii) (B_∞ = n for k ≥ k_*(n)), the k_min LP values | **blind-only** ∗ |
| six-digit bounds of Table 1 and Proposition G (0.36722, 0.361404, …; from `rerun_exact_p6_sixdigit.txt`); κ_p = ln2·√(p−1)/p (Remark 3.2); `check_int_krawtchouk.py`; B_p(1) = 1 remark after Thm E; the comparison ‖e^{−tΔ}f‖ ≤ min{1, K_p^{min(d,n−d)}e^{−dt}} | **new in the paper** ‡ |

## Flagged items (for the paper audits)

1. The task named `code_hostile_A/exact_p6_poincare.py`; no such file exists. The Poincaré-quotient certificate is
   `exact_p6_check.py` with cells suffixed `:P`; its stored output is `exact_p6_poincare.txt`.
2. Certificate trust chain: the certified vectors are not stored; `exact_p6_check.py` regenerates them deterministically
   (L-BFGS-B, seed 11) and then certifies exactly. Validity does not depend on reproducibility (Steps 3–4 of §8 are exact and
   assert tail-space membership), but a different numpy/scipy version could produce different candidates. The rerun here
   reproduced the stored values exactly.
3. ‡ Six-digit bounds: Proposition G states 0.36722 (a) and 0.361404 (b), and Table 1 lists six-digit bounds for all seven cells.
   These come from our rerun `rerun_exact_p6_sixdigit.txt` (all `rigorous_less_than_bound: true`). The hostile certified only
   0.3673 and 10/26. AUDIT.md writes "≤ 0.367219"; the exact value is 0.3672192082…, so that is rounded down and was not used.
4. ‡ `check_int_krawtchouk.py` (new): the integer Krawtchouk recurrence matches the explicit sum for n ≤ 60 and satisfies exact
   orthogonality for n ∈ {50, 200}, m, l < 40. The certificate itself asserts tail-space membership exactly, so this check is
   supplementary.
5. Bibliography written partly from memory (no network in this run): titles of EI23 ("Sharp growth of the Ornstein–Uhlenbeck
   operator on Gaussian tail spaces"), DDF25, HMO17, Zh23, Pis82; the Day41 reference for uniform convexity of L^p(X); Pazy theorem
   numbers (taken from the hostile audit). Venue/volume data confirmed by the sources: IN22, EI20, LP95, Cl36, St56, St70, Bonami,
   Beckner, MN14 (vol. 119), DDF25 (Studia 280), EI23 (Israel J. Math. 253), Vol24 (JMAA 2024), Zh23 (PAMS 2023), IVX24.
   Page and article numbers that could not be confirmed were dropped.
6. Remark 3.2 ‡: the LP sector gives κ_p = (ln 2/2) sin φ_p = ln2·√(p−1)/p (0.258 at p = 6). sin φ_p = 2√(p−1)/p is
   elementary; "φ_p > ω_p for p ≠ 2" was checked numerically by the blind (`r1_sector_constants.txt`), not proved in the paper.
7. Theorem A is unmarked (both passes established the statement), but the proof in the paper is the hostile's; the blind's
   proof is the contour argument of Remark 3.1 (with a Gaussian average for the complexification).
8. Corollary D: the implication (B) ⇒ (W), (C1) with c′ = c = c_B is the constructor's argument (reflection); the blind
   proved the equivalence with possibly different constants. The (W) ⇒ (C1) constant is the blind's.
9. Remark 3.3 † (K-convex targets via Pisier's theorem) is written here from one sentence of the hostile audit
   ("fine in substance"); the paraphrase of Pisier's theorem (bounded holomorphic extension to a sector, uniformly in n) should be
   checked against Pis82.
10. Changes to copied code: `exact_p6_check.py` now imports from its own directory (`sys.path.insert(0, os.path.dirname(...))`,
    was an absolute path to `code_A`). `README.md` of `code_A` is copied as `README_code_A.md`. Outputs `.out` were renamed
    `.txt`. `scan_sym.py` (superseded by `sym_u.py`) was not copied. The stored `checks_A_part1.txt` contains a traceback with an
    absolute path (kept verbatim; part 2 is the rerun of sections 6–10 after the crash).
11. The stored `exact_p6_check.txt` uses older field names (`float_W_over_d`, `exact_W_over_d`, `rigorous_R_less_than_bound`);
    the rerun uses the current ones. Values are identical (checked field by field).
12. `rerun_checks_A.txt`: identical to `checks_A_part1.txt` + `checks_A_part2.txt` except (i) the traceback, (ii) section 9, two
    values of a randomized local maximization (n = 8, d = 6: 1.03235 → 1.03058 at p = 1.5, 1.09186 → 1.09530 at p = 4; bounds
    2 and 3), because the stored output was produced in two runs with different random streams.
13. The numerics of §9 (general scans n ≤ 12, symmetric optimizations to n = 1600, Bernstein constants, Stroock–Varopoulos
    fractions, window values) were not rerun; their stored outputs are included. The "0.1n" location of the extremal mass is read
    from the quantiles in `verify_cells.jsonl` (constructor wrote ≈ 0.08n).
14. Credits paragraph (§1.5) summarizes the searches of `constructor_A.md` §7 and `audit_hostile_A.md` §8 ("through December
    2026"). Novelty claims follow the hostile's table: Theorem A known in substance (Pazy), Lemma B/Theorem C/Corollary D/Remark
    4.1, Proposition 5.1 (hostile: Remark 3.4′), Theorems E, F (statements) and Proposition G new as far as we can tell;
    Lemma 2.1 standard; §7 known or known in substance.
15. Cosmetic: overfull `\vbox` 1.15pt on page 1.

## Reruns (all in `/tmp/hsr-work`, single thread, `nice -n 10`; outputs compared with the stored ones)

- `exact_p6_check.py` on the five W cells with the hostile's bounds: identical values (field names differ), real 1m58.6s →
  `rerun_exact_p6_check.txt`.
- `exact_p6_check.py` on the two P cells with 5/13: identical apart from timing → `rerun_exact_p6_poincare.txt`.
- `exact_p6_check.py` with six-digit bounds on all seven cells: all true, real 2m27s → `rerun_exact_p6_sixdigit.txt` (new).
- `checks_A.py`: see flagged item 12 → `rerun_checks_A.txt`.
- Blind scripts `r1_sector_constants.py`, `r2_r4_cube_checks.py`, `r6_r7_chebyshev_checks.py`, `r8_linf_bernstein_lp.py`,
  `r8_threshold.py`: byte-identical to the stored outputs apart from the appended timing lines (rerun copies not stored).
- `check_int_krawtchouk.py` (new): 0 mismatches, 0 failures.
- Not rerun (stored outputs included): `verify_sym.py` (the hostile reran it: `rerun_verify_sym.txt`), `test_basis.py` (hostile:
  `rerun_test_basis.txt`), `scan_general.py` (hostile, n = 3…6: `rerun_scan_general_n3_6.*`), `sym_bernstein.py`, `nl_test.py`,
  `sym_u.py` optimizations (`symu_n*.json`).

## Sources read

| file | md5 |
|---|---|
| `targets/ROLES.md` | `29591905c29f7e8ce274ec770f358e29` |
| `targets/heat-smoothing-real/AUDIT.md` | `232be46bc941bd9a23d98d9981fa7e8e` |
| `targets/heat-smoothing-real/NOTE.md` | `a956ba3fbfe3a7177bfbe10bd6872f41` |
| `targets/heat-smoothing-real/constructor_A.md` | `b75572535dbf6db42820b0aba5214e47` |
| `targets/heat-smoothing-real/audit_hostile_A.md` | `22872a29860fbc24a040cb741e7a5e37` |
| `targets/heat-smoothing-real/blind_reconstruction_A.md` | `b52ab7c737844f635383e7016e5486f9` |
| `targets/heat-smoothing-real/blind_statements_A.md` | `a45246127e5a4b81fa4788efb4dfb16d` |
| `problems/N213-heat-smoothing-conjecture-mendel-naor-real-value/problem.tex` | `680217fcbf8036a5e4b12468d446b030` |
| `paper/poincare-cube-lp/main.tex`, `STATUS.md` (format) | `9495575877e7d4d8e362222d6af3d6a2`, `65d785d054cb7ba175626373de5be491` |
| `paper/bergman-angular-mass/main.tex`, `STATUS.md` (format) | `d374b9de67ecdb06faa28a6a0439b1d4`, `767d90931ee5bad818bdd616fa4ef7bc` |

House style follows the final papers in `paper/` (amsart, lettered main results, (†)/(∗)/(‡) marks, computations section).

## Code checksums (`code/`, md5) and origin

Origin: [C] `code_A/` (constructor), [H] `code_hostile_A/` (hostile audit), [B] `code_blind_A/` (blind reconstruction),
[W] written or run for this paper.

```
98afda065f83306cae7ad9ca00fc8637  check_int_krawtchouk.py          [W]
4a76f5faa9ec39b169d3d997776b13f9  check_int_krawtchouk.txt         [W]
136198c5ac8eb6282354513e6b7adfb7  checks_A_part1.txt               [H]
8634df4e0f30fd240174760de6520b93  checks_A_part2.txt               [H]
a8e7cb0d327e70e4107564c48b73760b  checks_A.py                      [H]
5aa97980d9ec5c3e76d159fea44e7059  exact_p6_check.py                [H, import path changed]
d8a2661da3d60cf916246f71ade5a8d9  exact_p6_check.txt               [H]
f8fd2d262ccaf100b647d7e5541d858f  exact_p6_check_v1_40digits.txt   [H]
6811915687742bf2a76c80a92e511ccf  exact_p6_poincare.txt            [H]
eb631ee70963746263c5f18fa42f9905  gen_scan_n10.json                [C]
cf39b88d7bbdc8946d476d3390a8655a  gen_scan_n11_12.json             [C]
91fef70e79dcdc4fce48d07c4545b9ba  hs_common.py                     [C]
fc33263b7bd205e468308edca9b1d991  nl_test_n200.jsonl               [C]
88fedcdaab7ad884e5ab030268cbe23e  nl_test.py                       [C]
74a5ab8352e44d292713f10510da79d0  novelty_arxiv_queries.txt        [H]
81943617e445de95c45ad50479ed8dee  r1_sector_constants.py           [B]
9f2977e636d83987d65ef0f56ed0dba3  r1_sector_constants.txt          [B]
3dffa2fbc2c6f096523ee71edbbf9820  r2_r4_cube_checks.py             [B]
de369f77c999e4527b004de901efaa7e  r2_r4_cube_checks.txt            [B]
6f69ccd6afd9f623f31b26af6a6b8d5e  r6_r7_chebyshev_checks.py        [B]
9af1b2f3ad2ad7a4b1894cc6dcf16988  r6_r7_chebyshev_checks.txt       [B]
f5459da5eccf05ecda11402012ee4a24  r8_linf_bernstein_lp.py          [B]
4d76af17ecd9168a419e1184ea1437ac  r8_linf_bernstein_lp.txt         [B]
5ac590fdd99339f7fd06152969bc9969  r8_threshold.py                  [B]
58eb149d46f031245ace01babd93ef5e  r8_threshold.txt                 [B]
93dd7d3281a26544ca375d185963ae92  README_code_A.md                 [C, renamed from README.md]
a07e69c8a0729c3ea4d82559a5a2da6b  rerun_checks_A.txt               [W]
03d467f2642f0e76b2b27de75775d334  rerun_exact_p6_check.txt         [W]
2bf0426617813546d4dc2d65feb15ae9  rerun_exact_p6_poincare.txt      [W]
4884cc0ae286702a3cbf22e8375343d0  rerun_exact_p6_sixdigit.txt      [W]
bf24b84b84d568dfa1e70c752043c823  rerun_scan_general_n3_6.json     [H]
d5a95a83bb66cb4b2f446c6e57819c87  rerun_scan_general_n3_6.txt      [H]
eba02fe5eda3f10ee14ee1b7f16f71c5  rerun_test_basis.txt             [H]
96b1590427c8484700d3c01fa97eb2aa  rerun_verify_sym.txt             [H]
6a00a6d2b13a33af66994982c15cd0cd  scan_general.py                  [C]
99cdf9bbe550f96b1fb0f90754983b3f  sym_bernstein.jsonl              [C]
438aee2352569408fe377c6032d26234  sym_bernstein.py                 [C]
cc59e5698fd1349874eebf41ee525649  symu_n100.json                   [C]
f2e9d8a8275a2024412abb5667af3b63  symu_n200.json                   [C]
48c58de8f2f08090013ad6ae5ac39bae  symu_n400.json                   [C]
93ff8415a40828cf5cafb67f5c50f327  symu_n800.json                   [C]
eab5c82ea92caca80685a2396109c432  sym_u.py                         [C]
bcb5b13e8830ca83f85c70880745690b  test_basis.py                    [C]
3e2e3d2d48495d43af32acb40269835f  verify_cells.jsonl               [C]
d61bd221ede6220b40715b491dd692d9  verify_sym.py                    [C]
```
