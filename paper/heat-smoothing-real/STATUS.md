# STATUS — paper/heat-smoothing-real

Status: **FINAL (version 1; 2026-12-09 13:18 PT). Version 1, revision 1 passed both paper audits: audit 1 (`AUDIT_paper_1.md`) PASS WITH FIXES → confirmation PASS; audit 2 (`AUDIT_paper_2.md`) PASS WITH FIXES → confirmation PASS (sections "Confirmation round (revision 1)").** Paper 92.

Earlier status: **Version 1, revision 1** (2026-12-09). Both paper audits (`AUDIT_paper_1.md`, `AUDIT_paper_2.md`, committed in
766b7067) returned PASS WITH FIXES. Every required fix of both audits is applied (fix table below). `main.tex` md5
`4309da2201f54557b8a723c7a3421dbd`, `main.pdf` md5 `23337c18be0017a456bccc5ff2af17f8`, **12 pp.** Version 1 as audited:
`main.tex` `bda048eb512a15b5e18fb8c919a0be66`, `main.pdf` `bdb9bd7a570f423acd84c8682859f123`. Not committed: the writer ran no
git commands that write. The audit files and `code_audit1/`, `code_audit2/` were not touched.

- Title: *The heat smoothing conjecture on the Hamming cube: equivalent forms, top tails and narrow spectra*
- Problem: N213. The heat smoothing conjecture of Mendel–Naor, real case: ‖e^{−tΔ}f‖_p ≤ Ce^{−cdt}‖f‖_p for real f in the tail
  space of level d, 1 < p < ∞ (Ivanisvili–Nazarov, IMRN 2022, §1.3, quoted verbatim in §1.1). The conjecture is **not** solved
  (AUDIT.md: PARTIAL, modest). The paper proves Theorem A, Lemma B, Theorem C, Corollary D, Theorems E and F, Proposition G
  (certified bounds at p = 6), and states Problem 1.3 (‖Δg‖_p ≤ (1−c)n‖g‖_p for deg g ≤ εn) as the smallest open case.
  The numerics of §9 are presented as evidence only.
- Author line `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` and `pdfauthor={Curated by Paata Ivanisvili}` (unchanged).
  The acknowledgment is exactly "This work was done with Grok Bot and Cursor agents." (unchanged). There are no affiliations,
  addresses or e-mail addresses. A grep of `main.tex` and the new code files for company and product names, e-mail patterns,
  `\address`, `\email`, `\thanks` and URLs finds only the acknowledgment line.

## Revision 1: fix table

Locations use the paper's numbering. "R" items are required, "S" (audit 1) and "O" (audit 2) items optional.

| audit | item | location | done |
|---|---|---|---|
| 1, 2 | R1: the d = 1 result of [HMO17] is Theorem 1.2 | §1.2, "[HMO17, Theorem 1.2] settled d = 1" | yes, as written |
| 1 | R1b: [HMO17] pages and numbering note | bibliography, [HMO17]: "no. 7, 4843–4863; arXiv:1406.7855. (Numbering of the arXiv version.)" | yes, as written |
| 1, 2 | R2: (1.1) for all p > 1 is [EI20, Theorem 11], whose proof uses [IN22]; [IN22, Cor. 1.1] is only the weaker form | §1.2, the sentences around (1.1) | yes, merged (note 1) |
| 1 | R3: "better constants" in Remark 3.1 is false for 1.9495 < p < 2.0532 | Remark 3.1, last four sentences | yes, restated exactly (note 2) |
| 1 | R4a: Table 1 caption, one quantile convention | Table 1, caption | yes, as written (note 3) |
| 1 | R4b–R4h: Table 1, last column | Table 1, all seven rows | yes, as written (note 3) |
| 2 | R3: ‡ on the min-comparison and on B_p(1) = 1 | §5, after the proof of Theorem E | yes, as written |
| 2 | R4: † on Proposition 7.1 | §7, Proposition 7.1 | yes, as written |
| 1, 2 | legend of †, ∗, ‡ consistent with the marks | §1.5, last paragraph | yes (note 4) |
| 1 | S1: proof of φ_p > ω_p | Remark 3.2 | yes (‡) |
| 1 | S2: three angles named `\phi`, `\varphi`, `\varphi_p` | Remarks 3.1, 3.2 | yes: contour half-angle `\psi`, circular variable `\xi`, `\varphi_p` kept |
| 1 | S3: the modulus δ is independent of n | Remark 4.1 | yes (‡; dyadic embedding of L^p(Ω_n; X) into L^p([0,1]; X)) |
| 1 | S4: "0.1n" holds at d = 0.32n | §9, first item | yes, with the medians 0.07n to 0.10n from `table1_quantiles.txt` |
| 1 | S5: the window 1/d ≪ t ≪ 1 comes from (1.1), not Theorem A | §7, end of the barrier paragraph | yes, as suggested |
| 1 | S6: real X in [EI20, Thms 1, 4] via Lemma 2.4 | §1.2, after the Chebyshev sentence | yes |
| 1 | S7: issues and pages | bibliography: MN14, EI23, DDF25, Vol24 | yes, except the Zh23 DOI (note 5) |
| 1 | S8: assert exact division in `int_krawtchouk` | `code/exact_p6_check.py` | not applied (note 6) |
| 1, 2 | S9, O8: layout | §10, file list | partly: `\raggedright` group instead of `sloppypar`, no underfull lines left; the 1.15pt overfull vbox on page 1 remains (cosmetic) |
| 2 | O1: "up to a constant factor" | abstract | yes, as written |
| 2 | O2: bibliography completions | HMO17, Vol24, EI23, DDF25, MN14, EI20 (no. 1-2), Day41 (no. 6) | yes, as written |
| 2 | O3: [MN14, Theorem 5.6] for the form of Pisier's theorem | Remark 3.3 | yes |
| 2 | O4: IVX24 sentence | §1.4, after Problem 1.3 | yes, as written |
| 2 | O5: caption of the mass column | Table 1, caption | superseded by audit 1's R4 (note 3) |
| 2 | O6: the standard facts of §2 are not marked | §1.5, legend | yes, as written |
| 2 | O7: status of the ‡ items | §1.5, legend; item table below | yes (note 4) |

Notes.

1. R2 uses audit 1's sentence with "for every p > 1" and audit 2's parenthetical on [IN22, Cor. 1.1]: "Eskenazis and Ivanisvili
   [EI20, Theorem 11] proved, for every p > 1 and complex f ∈ T^n_d, the bound with constant one (1.1), where for
   p ∈ (3/2, 2) ∪ (2, 3) the proof uses the complex hypercontractivity theorem of Ivanisvili and Nazarov [IN22] (the first arXiv
   version of [EI20] excluded these p; [IN22, Corollary 1.1] is the weaker form quoted above)." Every other citation was checked.
   §1.1 cites [IN22, Corollary 1.1] for the weaker bound c_1e^{−c_2 d min{t, t^{β_p}}} (correct, kept); [IN22, §1.3] (the
   quotation) and [IN22, Corollary 1.3] (for (1.2)) are correct; §7 uses (1.1) without attribution. No passage attributes (1.1)
   to [IN22] any more.
2. R3: the crossover was recomputed (mpmath, 30 digits). κ_p/κ_p′ = 2 ln2 cos(ω_p/2) equals 1 at
   ω* = 2 arccos(1/(2 ln 2)) = 1.5301006042…, that is, at p_− = 1.9494931141… and p_+ = p_−′ = 2.0531935252…, as in
   `code_audit1/kappa_crossover.txt`. The new text says: the constant 2 is smaller than C_p′ ≥ e; the rate κ_p is larger exactly
   for p < 1.94949… and p > 2.05319… ‡ (κ_6 = 0.173 against κ_6′ = 0.129); the rates are equal at these two values; between them
   the contour rate is larger (p = 2: 0.3466 against 0.3536), and neither bound implies the other. This replaces audit 1's
   suggested "unless 1.94 < p < 2.06", because the revision asked for an exact statement.
3. R4: the quantiles were recomputed independently with `code/table1_quantiles.py` (new; output `table1_quantiles.txt`). F_0 is
   regenerated as in the certificate (fresh `default_rng(11)` per cell). The 5%, 50% and 95% quantiles of the mass on j < n/2
   and the shares 0.4932–0.5014 agree exactly with audit 1's `table1_mass_quantiles.txt`. The total-mass quantiles agree with
   audit 2's values in O5. All seven rows now use one convention, the central 90% of the mass on j < n/2 (audit 1's main
   option). The column header reads "mass at j ≈" (was "|x| ≈"), to match the caption.
4. Legend (§1.5): † = hostile audit only, ∗ = blind reconstruction only, ‡ = new in this write-up (neither verification pass
   saw them; each was checked in, or taken from, the audits of this paper); unmarked = both passes; the standard facts of §2 are
   not marked; the certificate was rerun and confirmed by both paper audits with independent exact checkers. After revision 1
   the marks are: † on Proposition G, Remark 3.3, Remark 4.1, Proposition 5.1(ii), Proposition 7.1 and β_p ≤ K_p; ∗ on
   Proposition 5.1(iii); ‡ on the six-digit bounds (§1.3, Table 1), the crossover (Remark 3.1), the proof of φ_p > ω_p and κ_p
   (Remark 3.2), the dyadic-embedding sentence (Remark 4.1), the min-comparison and B_p(1) = 1 (§5), the Krawtchouk check (§8)
   and the two new files (§10). The ‡ marks were kept rather than removed (O7), because they record novelty relative to the
   verification passes; the legend now records the audit status.
5. Zh23 DOI not added: no other entry carries a DOI, and Crossref has no volume or page data for Zh23. The entry stays
   "Proc. Amer. Math. Soc. 151 (2023); arXiv:2205.12833" (volume confirmed by audit 1).
6. S8 not applied: `exact_p6_check.py` is the certified script. Both paper audits verified its md5
   (`5aa97980d9ec5c3e76d159fea44e7059`) and reran it, and an added `assert` would change the file. Exact division in the
   recurrence is confirmed by `check_int_krawtchouk.py` (n ≤ 60), by audit 1's independent series computation for every certified
   cell, and by audit 2's exact-division assertions in all cells.

## Files and checksums

| file | md5 | notes |
|---|---|---|
| `main.tex` | `4309da2201f54557b8a723c7a3421dbd` | amsart, 530 lines |
| `main.pdf` | `23337c18be0017a456bccc5ff2af17f8` | **12 pages** |
| `STATUS.md` | | this file |
| `code/` | full list at the end | 47 text files (16 `.py`, 20 `.txt`, 10 `.json`/`.jsonl`, 1 `.md`), 227 KB of content, largest 37 KB |

- Build: pdfTeX 3.141592653-2.6-1.40.25 (TeX Live 2023/Debian), four passes in the fresh directory `/tmp/hsr-build-r1c`; only
  `main.pdf` was copied back. No LaTeX or hyperref warnings, no undefined references or citations, no "??" in the PDF.
  **No overfull `\hbox`, no underfull `\hbox`.** One overfull `\vbox` of 1.15pt on page 1 (title page, while `\output` is
  active), cosmetic.
- PDF metadata: Title as above (ASCII), Author "Curated by Paata Ivanisvili"; Creator, Producer, Subject, Keywords empty.
  The PDF md5 changes with every build (creation date); the value above is that of the copied file.
- No PDF, download or build product is in `code/`; build files stayed in `/tmp/hsr-build*`, reruns in `/tmp/hsr-work` and
  `/tmp/hsr-rev1`.

## Contents (paper numbering)

- §1.1: the question, verbatim from IN22 §1.3; IN22 Cor. 1.1 (the weaker bound); the forms (C2), (C1), (W). §1.2: known results
  (Meyer/MN14, EI20 Thm 11 = (1.1) for all p > 1 with the IN22 history, IN22 Cor. 1.3 (1.2), HMO17 Thm 1.2, EI20 Thms 1, 4, 10
  with Lemma 2.4 for real X, DDF25 Prop. 1.8, Volberg, Zhang, EI23, IVX24 at p = 1). §1.3: Theorem A, Lemma B, Theorem C,
  Corollary D, Theorem E, Theorem F, Proposition G †. §1.4: Problem 1.3. §1.5: credits, novelty and verification (hostile
  fixes, blind reconstruction, marks legend).
- §2: (F1)–(F5); Lemma 2.1 (reflection), Lemma 2.2 (derivative test), Lemma 2.3 (Duhamel), Lemma 2.4 (vector-valued Chebyshev).
- §3: proof of Theorem A (Stein sector, Cauchy formula, halving time, submultiplicativity); Remark 3.1 (contour argument with
  the complexification step M1; comparison of the two rates, crossover at p = 1.94949… and 2.05319… ‡); Remark 3.2
  (Liskevich–Perelmuter sector, proof of φ_p > ω_p ‡, κ_p = ln2·√(p−1)/p ‡); Remark 3.3 † (K-convex X, Pisier's theorem in the
  form of [MN14, Thm 5.6]).
- §4: proofs of Lemma B, Theorem C, Corollary D; §4.3 symmetric functions and juntas (M4); Remark 4.1 † (uniformly convex
  L^p(X), δ independent of n ‡); Remark 4.2 (d = o(n) open).
- §5: proof of Theorem E; min-comparison ‡ and B_p(1) = 1 ‡; Proposition 5.1 ((i) both, (ii) †, (iii) ∗) on the L^∞ Bernstein
  constant; numerical k_min.
- §6: proof of Theorem F. §7: Proposition 7.1 † (large times), β_p ≤ K_p †, Proposition 7.2 (barrier); the window 1/d ≪ t ≪ 1
  via (1.1).
- §8: the certificate (integer Krawtchouk polynomials, exact projection, exact sixth-power sums), Table 1 (last column: 5%–95%
  quantiles of the L^6 mass on j < n/2); p = 1.25 numerical.
- §9: numerical evidence (labelled), Problems 9.1, 9.2. §10: computations (each file, its source pass, usage).

## Numbering map (paper ↔ verification passes)

| paper | constructor A | blind reconstruction A (statements R1–R9) | hostile audit A | proof followed |
|---|---|---|---|---|
| Theorem A | Thm 0.3 | R1 (contour, Gaussian average) | Thm 0.3: VALID WITH FIXES (M1, M2); own proof | hostile's Stein sector + Cauchy proof (C = 2) |
| Remark 3.1 | Thm 0.3 (proof, constants C_p′, κ_p′) | R1 | M1 (complexification) | constructor + M1; crossover ‡ (paper audit 1, R3) |
| Remark 3.2 | remark after Thm 0.3 (LP angle) | R1 (`r1_sector_constants`) | §M1 notes | closed form ‡; φ_p > ω_p ‡ (paper audit 1, S1) |
| Remark 3.3 † | sentence after Thm 0.3 | — | M1 ("fine in substance") | written here from hostile's remark; [MN14, Thm 5.6] (paper audit 2, O3) |
| Lemma 2.1 | Lemma 3.1 | used in R4–R6 | VALID | — |
| Lemma 2.2 | Lemma 0.1 | — | — | constructor |
| Lemma 2.3 | §0 ((C2) ⇒ (W)) | — | — | standard |
| Lemma 2.4 | via EI Thms 1, 4 | (F4) of R6/R7 (Lagrange interpolation) | — | blind |
| Lemma B | Lemma 3.8 | R2 | VALID | same in both |
| Theorem C | Thm 3.9 | R3 | VALID | blind (Lemma B on f, then (F5) on n − Δ) |
| Corollary D | Cor 3.10 | R3 (exact constant) | VALID WITH FIXES (M3, M4) | blind's constant; M3 chain; (B) ⇒ (C1) constructor |
| §4.3 juntas | Cor 3.10 ("inside juntas"), Cor 3.6 | — | M4 | hostile's fix |
| Remark 4.1 † | Remark 3.10(5) | — | VALID | constructor; δ independent of n ‡ (paper audit 1, S3) |
| Theorem E(a) | Thm 3.2 | R4 | VALID | constructor; min-comparison ‡ |
| Theorem E(b) | Thm 3.3 | R5 | VALID | constructor; B_p(1) = 1 remark ‡ |
| Theorem E(c) | Thm 3.4 | R6 | VALID | constructor with Lemma 2.4 |
| Proposition 5.1 | Remark 3.4′ | R8 ((iii): = n for k ≥ k_*) | VALID WITH FIXES (M5) | (ii) hostile M5(a), (iii) blind |
| Theorem F | Thm 3.5 | R7 | VALID | same in both, with Lemma 2.4 |
| Proposition 7.1 † | Prop 2.1, Cor 2.2 | — | VALID | constructor |
| β_p ≤ K_p † (§7) | Prop 2.3 | — | VALID (`checks_A` §8) | constructor |
| Proposition 7.2 | §2 barrier | R9 (every ρ > √(p−1)) | VALID | blind |
| Proposition G †, Table 1 | §5 (mpmath floating point, 0.31n + 40 digits) | — | §4 exact certificates, M6 | hostile's certificate; six-digit bounds ‡; mass column recomputed (paper audit 1, R4) |
| paragraph after Problem 1.3 | Cor 3.7 (conditional) | — | VALID | constructor; IVX24 wording (paper audit 2, O4) |
| Problems 1.3, 9.1, 9.2 | NOTE "smallest missing lemma", Lemma 0.2, §6 | — | — | — |
| §9 numerics | §5, §6 (failed routes) | — | M5(b), M6 labels | constructor's data |

## Hostile-audit fixes (`audit_hostile_A.md`, version 1)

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

Marks in the paper: † = checked by the hostile audit only; ∗ = checked by the blind reconstruction only; ‡ = new in the paper
(neither verification pass saw it), checked in or taken from the paper audits; unmarked = both.

| item | status |
|---|---|
| Theorem A (statement; proof is the hostile's, the blind proved it by the contour), Lemma B, Theorem C, Corollary D, Theorems E and F, Lemma 2.1, Proposition 5.1(i), Proposition 7.2, Remark 3.1 (apart from the crossover) | **both** |
| Proposition G and Table 1 (hostile's bounds 0.46898, 0.42594, 0.39774, 0.37914, 0.3673, 10/26), Remark 3.3 (K-convex), Remark 4.1 (uniformly convex), Proposition 5.1(ii), Proposition 7.1, β_p ≤ K_p | **hostile-only** † |
| Proposition 5.1(iii) (B_∞ = n for k ≥ k_*(n)), the k_min LP values | **blind-only** ∗ |
| six-digit bounds of Table 1 and Proposition G (0.36722, 0.361404, …; from `rerun_exact_p6_sixdigit.txt`); κ_p = ln2·√(p−1)/p (Remark 3.2); `check_int_krawtchouk.py`; B_p(1) = 1 remark after Thm E; the comparison ‖e^{−tΔ}f‖ ≤ min{1, K_p^{min(d,n−d)}e^{−dt}} | **new in the paper** ‡; all checked by paper audit 2 (O7); the six-digit bounds, κ_p and the Krawtchouk check also by paper audit 1 |
| crossover p = 1.94949…, 2.05319… (Remark 3.1); proof of φ_p > ω_p (Remark 3.2); δ independent of n (Remark 4.1); Table 1 mass column and `table1_quantiles.py` | **new in revision 1** ‡, taken from paper audit 1 (R3, S1, S3, R4) and recomputed or re-derived here; the revised wording itself is not yet audited |

## Flagged items (revision 1)

1. R3 is restated with the exact crossover points (note 2), not with audit 1's "unless 1.94 < p < 2.06".
2. R2 merges both audits' wordings (note 1).
3. S8 not applied (note 6); Zh23 DOI not added (note 5).
4. New code: `table1_quantiles.py` and its output, listed in §10 with ‡. The other 45 files of `code/` are byte-identical to
   version 1 (md5s below checked).
5. The ‡ statements new in revision 1 (crossover, proof of φ_p > ω_p, δ independent of n, Table 1 mass column) come from audit 1
   and were recomputed or re-derived here, but their final wording has not been audited.
6. Cosmetic: overfull `\vbox` 1.15pt on page 1 (unchanged from version 1).

## Flagged items of version 1: resolution

1. The task named `code_hostile_A/exact_p6_poincare.py`; no such file exists. The Poincaré-quotient certificate is
   `exact_p6_check.py` with cells suffixed `:P`; its stored output is `exact_p6_poincare.txt`. (Unchanged.)
2. Certificate trust chain (candidates regenerated deterministically, then certified exactly): both paper audits reran the
   certificate with identical results and confirmed it with independent exact checkers.
3. ‡ Six-digit bounds (0.36722 in (a), 0.361404 in (b), six-digit bounds for all seven cells): confirmed by both paper audits.
4. ‡ `check_int_krawtchouk.py`: confirmed (audit 2: brute force for n ≤ 10 and exact-division assertions in all cells; audit 1:
   independent series computation for every certified cell).
5. Bibliography written partly from memory: resolved. Audit 1 checked all 18 entries (authors, titles, journals, volumes, years,
   arXiv numbers) against Crossref, OpenAlex, Semantic Scholar, MathSciNet and the arXiv sources; audit 2 checked titles,
   journals, volumes and years against Crossref (`code_audit2/crossref_bib_check.txt`, which also confirms the EI23, Day41 and
   Pis82 titles). Issue and page data were added (S7, O2). Pazy Thm 2.6.13 is confirmed by an independent citation; Thm 2.5.2
   is the standard characterization of analytic semigroups (audit 2; book not opened).
6. Remark 3.2: "φ_p > ω_p for p ≠ 2" is now proved in the paper (S1).
7. Theorem A is unmarked (both passes established the statement), but the proof in the paper is the hostile's; the blind's
   proof is the contour argument of Remark 3.1 (with a Gaussian average for the complexification). (Unchanged.)
8. Corollary D: the implication (B) ⇒ (W), (C1) with c′ = c = c_B is the constructor's argument (reflection); the blind
   proved the equivalence with possibly different constants. The (W) ⇒ (C1) constant is the blind's. (Unchanged.)
9. Remark 3.3 † (Pisier's theorem): audit 2 (O3) identifies the form used, uniform in n with a fixed sector and bound M, as
   [MN14, Theorem 5.6]; the paper now cites it next to [Pis82].
10. Changes to copied code: `exact_p6_check.py` imports from its own directory (`sys.path.insert(0, os.path.dirname(...))`,
    was an absolute path to `code_A`). `README.md` of `code_A` is copied as `README_code_A.md`. Outputs `.out` were renamed
    `.txt`. `scan_sym.py` (superseded by `sym_u.py`) was not copied. The stored `checks_A_part1.txt` contains a traceback with an
    absolute path (kept verbatim; part 2 is the rerun of sections 6–10 after the crash). (Unchanged.)
11. The stored `exact_p6_check.txt` uses older field names (`float_W_over_d`, `exact_W_over_d`, `rigorous_R_less_than_bound`);
    the rerun uses the current ones. Values are identical (checked field by field). (Unchanged.)
12. `rerun_checks_A.txt`: identical to `checks_A_part1.txt` + `checks_A_part2.txt` except (i) the traceback, (ii) section 9, two
    values of a randomized local maximization (n = 8, d = 6: 1.03235 → 1.03058 at p = 1.5, 1.09186 → 1.09530 at p = 4; bounds
    2 and 3), because the stored output was produced in two runs with different random streams. (Unchanged.)
13. The numerics of §9 were not rerun; their stored outputs are included. The "0.1n" location of the extremal mass is now
    computed from the certificate candidates (`table1_quantiles.txt`: median of the mass on j < n/2 at 0.070n, 0.085n, 0.092n,
    0.098n, 0.101n for d = 0.32n, n = 100, …, 1600), and §9 states it for d = 0.32n (S4).
14. Credits paragraph (§1.5) summarizes the searches of `constructor_A.md` §7 and `audit_hostile_A.md` §8 ("through December
    2026"). Novelty claims follow the hostile's table: Theorem A known in substance (Pazy), Lemma B/Theorem C/Corollary D/Remark
    4.1, Proposition 5.1 (hostile: Remark 3.4′), Theorems E, F (statements) and Proposition G new as far as we can tell;
    Lemma 2.1 standard; §7 known or known in substance. (Unchanged.)
15. Cosmetic: overfull `\vbox` 1.15pt on page 1 (unchanged); the underfull lines of §10 are gone (S9, O8).

## Reruns

Version 1 (all in `/tmp/hsr-work`, single thread, `nice -n 10`; outputs compared with the stored ones):

- `exact_p6_check.py` on the five W cells with the hostile's bounds: identical values (field names differ), real 1m58.6s →
  `rerun_exact_p6_check.txt`.
- `exact_p6_check.py` on the two P cells with 5/13: identical apart from timing → `rerun_exact_p6_poincare.txt`.
- `exact_p6_check.py` with six-digit bounds on all seven cells: all true, real 2m27s → `rerun_exact_p6_sixdigit.txt` (new).
- `checks_A.py`: see flagged item 12 of version 1 → `rerun_checks_A.txt`.
- Blind scripts `r1_sector_constants.py`, `r2_r4_cube_checks.py`, `r6_r7_chebyshev_checks.py`, `r8_linf_bernstein_lp.py`,
  `r8_threshold.py`: byte-identical to the stored outputs apart from the appended timing lines (rerun copies not stored).
- `check_int_krawtchouk.py` (new): 0 mismatches, 0 failures.
- Not rerun (stored outputs included): `verify_sym.py` (the hostile reran it: `rerun_verify_sym.txt`), `test_basis.py` (hostile:
  `rerun_test_basis.txt`), `scan_general.py` (hostile, n = 3…6: `rerun_scan_general_n3_6.*`), `sym_bernstein.py`, `nl_test.py`,
  `sym_u.py` optimizations (`symu_n*.json`).

Revision 1 (in `/tmp/hsr-rev1`, single thread, `nice -n 10`):

- `table1_quantiles.py` (new) on the seven cells of Table 1: real 2m11s → `code/table1_quantiles.txt`; identical to
  `code_audit1/table1_mass_quantiles.txt` (lower-half quantiles and shares).
- Crossover of Remark 3.1 by bisection in mpmath (30 digits): p_− = 1.9494931141…, p_+ = 2.0531935252… (not stored; matches
  `code_audit1/kappa_crossover.txt`).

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
| `paper/heat-smoothing-real/AUDIT_paper_1.md` (revision 1) | `867a03d07c625013b2185ca0bb5bf2e4` |
| `paper/heat-smoothing-real/AUDIT_paper_2.md` (revision 1) | `87ee35f8e612ba68750767243ef7b173` |
| `code_audit1/kappa_crossover.txt`, `code_audit1/table1_mass_quantiles.txt` | `e22f656c2819dec2a906250428ecf062`, `fc7b85b94565a0b2dc99618e103452cf` |
| `code_audit2/crossref_bib_check.txt`, `code_audit2/mass_quantiles_check.txt` | `66f5693cb53d54b75836d0bb0eb350a0`, `4f15b0c1b77c07b253bec92b796f4087` |

House style follows the final papers in `paper/` (amsart, lettered main results, (†)/(∗)/(‡) marks, computations section).

## Code checksums (`code/`, md5) and origin

Origin: [C] `code_A/` (constructor), [H] `code_hostile_A/` (hostile audit), [B] `code_blind_A/` (blind reconstruction),
[W] written or run for this paper, [W1] written or run for revision 1.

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
15346debf5635fdfb245f4ff02a5e677  table1_quantiles.py              [W1]
29d4328284326a483b4af53913b82196  table1_quantiles.txt             [W1]
bcb5b13e8830ca83f85c70880745690b  test_basis.py                    [C]
3e2e3d2d48495d43af32acb40269835f  verify_cells.jsonl               [C]
d61bd221ede6220b40715b491dd692d9  verify_sym.py                    [C]
```
