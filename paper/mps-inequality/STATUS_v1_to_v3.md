Curated by Paata Ivanisvili

# Status — paper/mps-inequality

**FINAL (version 3; 2026-12-09 09:14 PT). Version 3, revision 2 passed both paper audits: audit 1 (`AUDIT_paper_1_v3.md`) PASS WITH FIXES → revision 1 PASS → revision 2 PASS; audit 2 (`AUDIT_paper_2_v3.md`) PASS WITH FIXES → revision 1 FAIL (one point) → revision 2 PASS. `main.tex` md5 2295cd4fda7e8f4e21ef5a9d6232027d, `main.pdf` md5 ffcef49c0013d6266697cf208cc2abb1, 25 pp. Version 3, revision 1 — awaiting confirmation by both paper auditors (2026-12-09 09:05 PT, coordinator: merged both audits' required fixes and the code patch; `main.tex` md5 660a188a35c4644ea7ba749ef1f70f49, `main.pdf` md5 90f3fd73ded31c02b77b1a2d9be3afbd, 25 pp.; see REVISIONS.md). History: Version 3: draft (awaiting two paper audits)** (2026-12-09). `main.tex` md5 `bd1c0749388303e61019a762d4ab8ed1` (1004 lines);
`main.pdf` md5 `899a7bed5df4c89738b546a7c994ba01`, **25 pp.** (version 2: 17 pp.).

Version 2 (17 pp.) is FINAL; its record is kept below under "Version 2 (FINAL) — history". Version 1 (10 pp.) is FINAL; its record
is under "Version 1 (FINAL) — history".

## Version 3 (draft, 2026-12-09)

- Target: mps-inequality (P007-Q1, problem N138). Nazarov's question (C(1) > 0?) **remains open**; N138 stays PARTIAL. Version 3 adds
  the results of the third round (`targets/mps-inequality/AUDIT.md`, "Coordinator's verdict, third round"):
  - Theorem G: if Λ is 1-separated and ‖λ_k − λ_i‖ ≤ κ log(k/i) for all i < k, with 0 ≤ κ ≤ 10⁻³, then ∫_I|f| ≥ W(a)/66.46;
  - Theorem H: every κ-slowly twisted set of consecutive elements is protected, with the constant 272.68;
  - Corollary I: W(a) ≤ 272.68(b+1)∫_I|f|, where b is the number of fast gaps, ‖λ_{l+1} − λ_l‖ > 10⁻³ log(1 + 1/l); so a negative
    answer needs unboundedly many fast gaps.
- **Constants used: the blind reconstruction's**, verified in this pass:
  - the values are c_G(10⁻³) ≥ 1/66.46, c_G(5·10⁻³) ≥ 1/105.81, C_H(10⁻³) ≤ 272.68 and C_H(5·10⁻³) ≤ 335.09; the method works
    for κ < κ₀ = 0.03360…;
  - the blind's proof (its Lemmas 2.1 and 2.2, Corollary 2.3, Proposition 3.1(a)–(e), Lemma 4.1 and §5) was rechecked by hand against the
    exact statements of version 2 (Lemmas 6.1–6.6, Proposition 6.7) and written out as §7;
  - the new script `code/twisted_sets/constants_check.py` recomputes in interval arithmetic the four constants (66.4565…, 105.8046…,
    272.6702…, 335.0844…), κ₀, the two integrals in the proof of Lemma 7.4, and the quadrature check of its first part;
  - Remark 7.7 states the constructor's constants, as recomputed by the hostile audit (1/c_G = 166.8134…, C_H = 583.6509…, valid for
    κ < 0.0106), rounded in the safe direction: 1/166.82 and 583.66. The coordinator's record writes 1/166.8 and 583.65, which
    are not valid as bounds.
- Build: three pdflatex passes in `/tmp/mps_v3/build`, outside the repository; only `main.pdf` was copied here, so this directory
  has no auxiliary files.
  - The final build has no warnings, no undefined references or citations, and no overfull or underfull boxes, so there is nothing
    over 5pt to report.
  - The first build had three overfull boxes: 111.8pt in Remark 7.6, 9.5pt in Remark 7.7 and 55.9pt in the display for A_γ in
    Remark 7.10. Rewording the script paths and splitting the display removed them.
  - pdfinfo: title unchanged, Author "Curated by Paata Ivanisvili", Creator and Producer empty.
- Unchanged from version 2: the title, `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, `pdfauthor` and the acknowledgment
  the prescribed acknowledgment sentence. A grep of `main.tex` and the new `code/` directories for company names,
  e-mail addresses and affiliations finds only the required acknowledgment.
- Version 2 files: `main.tex` md5 `736429ecf718872713c5643731b850d6`, `main.pdf` md5 `aabd031aa76fe5f45c1aa4cced803544`, as in git
  `HEAD`. No git writes in this pass.

### Sources (md5 at the time of writing)
- `targets/ROLES.md` `29591905c29f7e8ce274ec770f358e29`.
- `targets/mps-inequality/AUDIT.md` `6293bf9e4fc3ce9c7e80dcdf355dc5b5` (third round; coordinator's verdict, third round).
- `constructor_C.md` `e94c4c275486b1eb0349747654a0128d` (scripts in `code_C/`).
- `audit_hostile_C.md` `07723a5bf1390b3efedd00468eaad172` (fixes F1–F10; scripts in `code_hostile_C/`).
- `blind_reconstruction_C.md` `4ce149e0a9f6cc60501cd151a2b7f015`, from `blind_statements_C.md` `35d0bce7e12af48dfc9b693adf1a07fb`
  (scripts in `code_blind_C/`).
- Literature: no new references. For the discussion after Question 9.3, [JS] §2.2 (Ingham's example, Proposition 2.4, where the
  shift tends to ½) was rechecked in the local copy of arXiv:2311.17714v1.

### What changed from version 2
- Abstract: a new passage on slowly drifting fractional parts (Theorem G with 1/66.46, Theorem H with 272.68, and the fast gaps of
  Corollary I). The numerical sentence now covers N ≤ 512 (best ρ from about 0.43 to about 0.23; no counterexample).
- §1:
  - the introduction points to §1.4;
  - one sentence was added at the end of §1.3 (Corollary I sharpens Corollary E);
  - **new §1.4 "Slowly twisted sets"**: the definition (H_κ) and a sufficient condition, Theorems G and H, Corollary I and the proof
    idea;
  - §1.5 "Further results" (old §1.4) mentions the searches up to N = 512;
  - §1.6 "Credits and novelty" (old §1.5) has a new paragraph on G, H and I;
  - §1.7 "Verification" (old §1.6) has a new paragraph on the third pass (hostile audit and blind reconstruction).
- §§2–6: unchanged.
- **New §7 "Slowly twisted sets"**:
  - §7.1 notation, Φ(s, δ);
  - §7.2 Lemmas 7.1–7.4;
  - §7.3 Proposition 7.5(a)–(e);
  - §7.4 proofs of Theorems G and H and of Corollary I;
  - Remarks 7.6–7.11 (constants; the audited proof; the class of sets; the cutoffs; the endpoint model, heuristic; numerical checks).
- §8 (numerics) is the old §7:
  - the introduction names the new `code/` directories and says which values are rounded up;
  - **new §8.6 "Larger searches"**: Table 4, the dilation mechanism, the fits, further families and the dyadic twist ½. It closes
    with "None of the searches produced a counterexample."
- §9 (questions) is the old §8:
  - the discussions after Questions 9.1 and 9.2 mention Theorem G and Corollary I and the dyadic-½ numbers;
  - **new Question 9.3** (an L¹ junction estimate at jump ½), followed by two paragraphs of discussion: what it would give
    (heuristic), and the Hilbert-type Gram block and its degeneration at β = ½;
  - the discussion after Question 9.5 notes that the Table 4 sets are 1.21-separated;
  - the discussion after Question 9.6 adds the Corollary I bound H_N/(272.68(b+1)).
- Bibliography unchanged (12 items).

### Numbering changes
- Unchanged: equations (1.1)–(1.3), every numbered item of §§2–6, and Tables 1–3. The hypothesis of §1.4 is tagged (H_κ) and does
  not shift equation numbers.
- §1.4 is new; old §§1.4–1.6 → §§1.5–1.7. §7 is new; old §7 → §8 (8.1–8.5, plus the new 8.6); old §8 → §9.
- Questions: old 8.1, 8.2 → 9.1, 9.2; 9.3 is new; old 8.3, 8.4, 8.5 → 9.4, 9.5, 9.6. Table 4 is new.
- Lettered results: G, H and I keep the names of the third-round record. The letter F is skipped (`\setcounter{lthm}{6}`).
- Constructor C → paper:
  - §3 (Theorem G, Steps 1–3) and §4 (Theorem H) → the audited proof, summarized in Remark 7.7;
  - §3 remarks → Remark 7.8 (with F2 and F3);
  - Lemma M (§6) → Remark 7.10 (with F4 and F5);
  - §2 → §8.6;
  - §7 (the missing lemma) → Question 9.3 and the discussion after it;
  - §5 (Propositions 5.1–5.3) → not included.
- Blind reconstruction C → paper:
  - Lemma 2.1 → Lemma 7.1;
  - Lemma 2.2 → Lemma 7.2;
  - Corollary 2.3 → Lemma 7.3;
  - Lemma 4.1 → Lemma 7.4;
  - Proposition 3.1(a)–(e) → Proposition 7.5(a)–(e);
  - R1–R3 → §7.4;
  - §5.4 → Remark 7.6;
  - §6 → Remarks 7.9 and 7.11.

### Item table (third pass)
Categories:
- **both**: checked line by line by the hostile audit, in the constructor's version, and also obtained independently by the blind
  reconstruction;
- **hostile-only**: checked by the hostile audit, with no counterpart in the blind reconstruction;
- **blind-only**: appears only in the blind reconstruction. These items were rechecked in this pass by hand, and the constants in
  interval arithmetic, but no audit has seen them;
- **new in the paper**: written for version 3; neither check saw it in this form.

| Item (version 3) | Content | Category | Basis |
|---|---|---|---|
| Thm. G (§1.4; proof §7.4) | (H_κ) with κ ≤ 10⁻³ ⇒ ∫_I\|f\| ≥ W(a)/66.46; c_G(5·10⁻³) ≥ 1/105.81 | both (statement); blind-only (constants) | constructor 1/166.82 (hostile: 1/166.8134); blind R1 |
| Thm. H (§1.4; proof §7.4) | slowly twisted segments protected, 272.68 (335.09 at 5·10⁻³) | both (statement); blind-only (constants) | constructor 583.66 (hostile: 583.6509); blind R2 |
| Cor. I (§1.4; proof §7.4) | W(a) ≤ 272.68(b+1)∫_I\|f\|; ≥ 1/(272.68ρ) − 1 fast gaps when a ≠ 0 | both | blind R3 (with a ≠ 0); constructor Cor. I |
| (H_κ) and its sufficient condition (§1.4) | ‖λ_{l+1} − λ_l‖ ≤ κ log(1 + 1/l) | both | constructor §3; blind R3 (fast gaps) |
| Lemma 7.1 | lift of a dyadic block, \|τ_γ\| ≤ ½κ log 2 | blind-only | blind Lemma 2.1 |
| Lemma 7.2 | L² bound e^{πδ} for perturbed integers (upper half of Paley–Wiener) | blind-only | blind Lemma 2.2 |
| Lemma 7.3 | twisted pieces: ‖f_j‖_∞ ≤ 1, ‖f_j‖₂ ≤ A 2^{−j/2} with A = 2^{πκ/2} | both (pieces); blind-only (factor A) | constructor: √2 via Lemma 6.2 |
| Lemma 7.4 | twist-leakage sum Ψ_ε(y) ≤ S(ε) | blind-only | blind Lemma 4.1; constructor's cruder 7 + 2 log 2 + 12L + 4L² is hostile-checked |
| Prop. 7.5(a)–(c) | global twisted dual: sup E_η, ‖g_jφ_j − 1‖₂ ≤ β2^{−j/2}, relative error ρ₀ through the factor sin π(λ−μ) and the cutoffs | both (construction and mechanism); blind-only (constants) | constructor §3; blind Prop. 3.1 |
| Prop. 7.5(d)–(e) | upward leakage L_up(ε), downward leakage L′_down = 0.8420 + 2κ_Mβ | both | constructor §4; blind Prop. 3.1(d)–(e) |
| Rem. 7.6 | parameters, κ₀ = 0.03360, limits 1/55.63 and 260.07, κ = 10⁻² values, Ingham refinement of Cor. I | blind-only (values); new in the paper (refinement) | `constants_blind_C.py`, `constants_check.py` |
| Rem. 7.7 | the audited proof and its constants, κ < 0.0106 | hostile-only | `constants_iv.py`, `kappa_max.py` |
| Rem. 7.8 | the class n_j + κ log j; not Δ-separated uniformly; easy cases excluded; not equidistributed in natural density | hostile-only (F2, F3); new in the paper (wording) | constructor §3 remarks |
| Rem. 7.9 | why the cutoffs: growth without them | blind-only (numerics) | `growth_alt.py` |
| Rem. 7.10 | endpoint model: (i)–(v) and A_γ exact and proved; interpretation heuristic; F'' sign change, τ = 1 example; Mellin probe | hostile-only (statements; F4, F5); new in the paper (proofs as written, F'' check) | constructor Lemma M; `lemmaM_small_facts.py`, `constants_check.py`, `mellin_C.py` |
| Rem. 7.11 | dual-function checks (blind code and independent code) | blind-only and hostile-only (numerics); new in the paper (ratio 0.25 against the paper's ρ₀) | `dual_twisted_check.py`, `twist_sums_check.py`, `dual_indep.py`, `dual_indep_ratios.py` |
| §8.6, Table 4 | free optima N = 192–512 and integer references, ratios 0.561–0.549 | hostile-only (reproduced); new in the paper (stored configurations, rounding up) | `free_check.py`; `verify_free.py`, `int_refs.py` |
| §8.6, text | dilation mechanism; fits 0.486, 0.417, 0.393; families; dyadic twist ½ (0.890 … 0.964) | hostile-only (F7, F8) | constructor logs; `fft_opt.py`; `fit_free.py` |
| Question 9.3 and discussion | L¹ junction estimate at jump ½; Hilbert-type Gram block, norm → \|sin πβ\| (0.761 at M = 2048); Neumann-series heuristic | new in the paper (formulation); hostile-only (Gram value) | constructor §7 (missing lemma); `gram_junction.py` |
| §1.4 proof idea, §1.6 novelty paragraph, §1.7 third-pass paragraph, added sentences in §§1.3, 9.1, 9.2, 9.5, 9.6 | summaries and direct consequences | new in the paper | hostile §6 (novelty) |

### Hostile-audit fixes (F1–F10)
- F1 (cross-references): the paper cites its own numbering throughout (Lemmas 6.1–6.6, Proposition 6.7, (1.2)), checked against
  the compiled version 3. The constructor's "Lemma 2.x" are 6.x here.
- F2 (equidistribution): removed. Remark 7.8 says that about half of the fractional parts lie in an arc of length 2κ log 2, and
  that κ log j is dense modulo 1, equidistributed for the logarithmic weights but not in natural density.
- F3: Remark 7.8 says "not Δ-separated for any Δ > 1 independent of N (smallest gap 1 + O(κ/N))".
- F4: Remark 7.10 says that numerically F'' > 0 for x < 0.2156… and F'' < 0 for x > 0.2156…. So for τ > 0.4312… the point τ/2 is a
  local maximum. For τ = 1: minimum 3.436… near γ = −0.37 and 1.37; value 3.624… at ½.
- F5: Remark 7.10 says "For the model sets λ_j = j + κ log j … 1-separation is exactly κ ≥ 0".
- F6: concerns the constructor's §5, which is not included; not applicable.
- F7: the dyadic twist ½ values are the hostile's: ratios 0.890, 0.911, 0.923, 0.942, 0.955, 0.964 for m = 5…10 (ρ = 0.46465 …
  0.39983 from `fft_opt_dyad.txt`).
- F8: "within 0.1% of the uniform dilation by G" (§8.6).
- F9: concerns the constructor's ρ₀ = 0.5920, which the paper does not quote; not applicable.
- F10 (NaN starts of `mellin_C.py` for c = −1): cosmetic. The script was copied unchanged, the NaN starts are discarded, and no
  quoted number is affected.

### code/ (new in version 3)
All files are text, each < 1 MB; there are no JSON files and no `__pycache__`. Copies are byte-identical to the originals in
`targets/mps-inequality/` (checked with `cmp`).
- `twisted_sets/`:
  - from `code_blind_C/`: `constants_blind_C.py`/`.txt`, `dual_twisted_check.py`/`.txt`, `growth_alt.py`/`.txt` and
    `twist_sums_check.py`/`.txt`;
  - new: `constants_check.py` → `constants_check.txt` (interval check of the four constants, κ₀, the Lemma 7.4 integrals, and the F''
    and τ = 1 values of Remark 7.10; rerun after its docstring was renumbered);
  - new: `dual_indep_ratios.py` → `dual_indep_ratios.txt` (the ratios of `dual_indep.txt` to the paper's ρ₀: at most 0.2492, and
    0.1109 against the audited bound).
- `twisted_sets_indep/` (from `code_hostile_C/`): `constants_iv.py`/`.txt`, `kappa_max.py`/`.txt`, `dual_indep.py`/`.txt`,
  `dual_indep_summary.txt` and `lemmaM_small_facts.py`/`.txt`.
- `large_search/`:
  - from `code_C/`: `ccore.py`, `dense_C.py`, `fam_C.py`, `mellin_C.py`, `gram_junction.py`/`.txt`, `log_free.txt`,
    `log_bgap1.10.txt`, `log_bgap1.25.txt`, `log_bgap1.50.txt`, `log_dense.txt`, `log_dyadic.txt`, `log_equal8.txt`,
    `log_equal32.txt`, `log_inter.txt`, `log_kadec.txt`, `log_mellin.txt` and `log_sturm.txt`;
  - from `code_hostile_C/`: `fft_opt.py`, `fft_opt_int.txt`, `fft_opt_int2.txt`, `fft_opt_dyad.txt` and `free_check.py`/`.txt`;
  - new: `export_free.py` → `configs/free_N{192,256,384,512}.txt` (the free optima, from the constructor's `out_free.json`);
  - new: `int_refs.py` → `int_refs.txt` and `configs/int_N{192,256,384,512}.txt` (integer references 0.45046, 0.44292, 0.43341,
    0.42735);
  - new: `verify_free.py` → `verify_free.txt` (recomputes Table 4 from `configs/` with `../core.py`, at 10 and 20 nodes per panel,
    with exact separation checks, rounded up; rerun from the repository tree in this pass and identical);
  - new: `fit_free.py` → `fit_free.txt` (the fits of §8.6; it reproduces the constructor's `fit_free.txt`, which had no script).
- Files not shipped, which some scripts read:
  - `dense_C.py` (mode "free") reads `../code_A/cont_N128.json`; the same N = 128 configuration is `code/configs/mps_N128.txt`;
  - `free_check.py` reads `../code_C/out_free.json` (the same sets are `large_search/configs/free_N*.txt`) and `fft_int.json`;
  - the `dyad` mode of `fft_opt.py` reads `fft_int.json`, which its `int` mode writes;
  - `dense_C.py`, `fam_C.py` and `mellin_C.py` write `out_*.json`.

### Flagged items (for the paper audits)
1. §7 follows the blind reconstruction, which no audit has checked. Lemmas 7.1, 7.2 and 7.4, the factor A in Lemma 7.3 and the
   constants 66.46, 105.81, 272.68 and 335.09 are blind-only. They were rechecked in this pass, by hand and in interval arithmetic.
   The hostile audit checked the constructor's proof, which has the same dual functions and the constants of Remark 7.7. §7 should
   be checked line by line.
2. Lemma 7.2 is described as "the upper half of the classical perturbation argument of Paley and Wiener" without a reference.
3. The letter F is skipped (Theorems A–E, then G, H, I), to keep the names of the third-round record.
4. Constructor §0, item 1, says that "in every family without free global dilation, the ratio increases with N". Its own logs
   contradict this: runs of 8 give 0.978, 0.895, 0.910, 0.882, 0.893, 0.840 for N = 16…512 (`log_equal8.txt`), and interleaved
   runs of length 4 give 0.876, 0.862, 0.853, 0.849 (`log_inter.txt`). The hostile audit did not flag it. The paper does not use
   it, and says instead that "in some of these families the ratio decreases with N over the range tested, but slowly".
5. §8.6 values outside Table 4 are not rounded up and have no stored configurations; they come from the constructor's and the
   hostile's logs. This covers the families, the dyadic twist ½, the fits and the N = 128 ratio 0.568 from Table 1 (which the
   hostile did not re-evaluate). Remark 7.10's Mellin values, 0.95 and 0.07, also come from logs. The numerics introduction says
   which values are rounded up.
6. The JSON inputs listed above under "Files not shipped" are not stored, so `dense_C.py` and `free_check.py` do not run as
   shipped.
7. Question 9.3 is a new formulation of the constructor's missing lemma. Its sufficiency for Question 9.2 is heuristic, and so is
   the statement that a Neumann-series correction is exactly critical at β = ½. Both are labelled as heuristic.
8. Remark 7.10: the interpretation is heuristic and labelled so, and the sign pattern of F'' is numerical (one sign change on
   [−20, 60]).
9. Novelty ("new as far as we can tell") rests on the hostile audit's literature search (`audit_hostile_C.md` §6) and on the
   coordinator's verdict.
10. Remark 7.11 originally reported the hostile's ratio 0.111 against the constructor's cruder ρ₀. It now gives 0.25 against the
    paper's ρ₀, computed in this pass by `dual_indep_ratios.py` from the stored `dual_indep.txt`.
11. The page count grows from 17 to 25.

## Version 2 (FINAL) — history
Section numbers in this part are those of version 2: its §7 is §8 of version 3, its §8 is §9, and its Questions 8.1–8.5 are
Questions 9.1, 9.2, 9.4, 9.5 and 9.6. The status line of version 2, as it stood before version 3 was started:

**FINAL (version 2; 2026-12-09 03:52 PT).** Version 2, revision 1 passed both paper audits: audit 1 (`AUDIT_paper_1_v2.md`) PASS WITH FIXES → confirmation PASS (fixes reproduce the file byte for byte); audit 2 (`AUDIT_paper_2_v2.md`) PASS WITH FIXES → confirmation PASS. `main.tex` md5 736429ecf718872713c5643731b850d6, `main.pdf` md5 aabd031aa76fe5f45c1aa4cced803544, 17 pp. History: Version 2: draft (awaiting two paper audits)**

- Target: mps-inequality (P007-Q1, problem N138). Nazarov's question (C(1) > 0?) **remains open**. Version 2 adds the results of
  the second pass (`targets/mps-inequality/AUDIT.md`, "Coordinator's verdict, second pass"): the inequality holds on two-block sets
  (Theorem A, ρ ≥ 1/313.5, which answers Question 7.1 of version 1), every lattice run is protected (Theorem D, C = 260.1), and
  sets with k maximal lattice runs have ρ ≥ 1/(260.1k) (Corollary E), so a negative answer needs unboundedly many non-integer gaps.
- Files: `main.tex` md5 `0e6caafc60fda57d8b89a33fc7591a1d` (734 lines); `main.pdf` md5 `5be0c04d8a39c399b49a85a20d490799`,
  **17 pp.** (version 1: 10 pp.).
- Build: three pdflatex passes in a scratch directory outside the repository, then only `main.pdf` copied here, so there are no
  auxiliary files in this directory. No warnings, no undefined references or citations, no overfull or underfull boxes (nothing
  over 5pt to report). pdfinfo: title unchanged, Author "Curated by Paata Ivanisvili", Creator and Producer empty.
- Unchanged from version 1: title, the author line `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, `pdfauthor`, and the
  acknowledgment the prescribed acknowledgment sentence. A grep of `main.tex` and the new `code/` directories for
  company names, e-mail addresses and affiliations finds only the required acknowledgment.
- Version 1 files: `main.tex` md5 `c1c8eb5f45b4dc19e2fb50c9286ef958`, `main.pdf` md5 `7cf3615c487f5c86db55fbdd19374bc8`, as in git
  `HEAD` (commit 724d6d11). The text diff of version 1 against version 2 was made on the TeX sources only.

### Sources (md5 at the time of writing)
- `targets/mps-inequality/AUDIT.md` `c32e867f082ca8c4bb5015c02f30d2a5` (second-pass verdict).
- `constructor_B.md` `28cf2adb36c07c40fee668156ff006f9` (statements and proofs; scripts in `code_B/`).
- `audit_hostile_B.md` `f71f26e637a71a5d95d54c3eb1f40fb1` (hostile audit; fixes m1–m9; scripts in `code_hostile_B/`).
- `blind_reconstruction_B.md` `da90a16de98d7050a48cf112585b6e49`, from `blind_statements_B.md` `fb699a1fa735ab1c5ce71a5e1d811f34`
  (blind reconstruction; `code_blind_B/constants.py`).
- Literature checked for version 2, with local copies in `/tmp` only: the survey arXiv:2311.17714v1, §3.3 (Theorem 3.9, Lemma 3.11
  proved via Lemmas 3.12–3.17, the functions g_j in Lemma 3.15, and the factor 3 used for κ in the proof of Lemma 3.11(2));
  Jaming–Kellay–Saba–Wang arXiv:2409.07093v1, §1, Theorem 1.4 and the paragraph after it (Ingham 1950 at the critical length,
  constant ½).

### What changed from version 1
- Abstract: rewritten, with the new results first; the observations of version 1 follow.
- §1:
  - the introduction says what is and what is not proved;
  - Notation adds e_λ, a_λ, R(λ);
  - §1.2 states Ingham's (1.2) as the critical case T = 1/γ, A₁ = ½, of [In2] (T > 1/γ is [In1]), cited as [JKSW, §1], Theorem 1.4
    and the paragraph after it;
  - new §1.3 "Main results" (lattice runs, Theorem A, the explicit answer to Question 7.1, Theorem D, Corollary E, the proof idea);
  - §1.4 "Further results" is the old "Results" subsection, with Prop. 1.1, Thm. 1.2 and Rem. 1.3 unchanged;
  - new §1.5 "Credits and novelty" ("as far as we can tell … new") and new §1.6 "Verification" (first pass; second pass with a
    hostile audit and a blind reconstruction).
- §§2–5: unchanged, except one added sentence at the end of Remark 4.5 (Theorem A applies to Ingham's sets).
- New §6 "Two blocks and protected lattice runs": §6.1 Hardy-space notation; §6.2 Lemmas 6.1–6.6; §6.3 Proposition 6.7 (the dual
  function of one run); §6.4 Theorems B and C, and the proofs of Theorems A–D and Corollary E; Remarks 6.8–6.11.
- §7 (numerics) is the old §6; one sentence of §7.5 now cites Theorem A.
- §8 (questions) is the old §7. Question 7.1 is removed and answered explicitly in the first paragraph. New Questions 8.1
  (uniformity in the number of runs, via C^{(k)}), 8.2 (dyadic twists, the first open case), 8.3 ((a) interleaved sets in
  Z ∪ (Z+θ), (b) bounded gaps). Questions 8.4 and 8.5 are the old 7.2 and 7.3; the discussion after 8.5 adds the k-run bound.
- Bibliography: [MV] (Montgomery–Vaughan, Hilbert's inequality, 1974) added; 12 items.

### Numbering changes
- Unchanged: equations (1.1)–(1.3) (the two-block display in §1.3 is unnumbered, so (1.3) is still the bound of Theorem 1.2(b)),
  Prop. 1.1, Thm. 1.2, Rem. 1.3, every numbered item of §§2–5, and Tables 1–3.
- §1.3 is now "Main results"; the old §1.3 is §1.4. §1.5 and §1.6 are new.
- Old §6 → §7 (7.1–7.5); old §7 → §8. Old Questions 7.2 and 7.3 → 8.4 and 8.5.
- Lettered results use their own counter: Theorems A and D and Corollary E are stated in §1.3; Theorems B and C are stated in §6.4.
- Constructor's numbering → paper:
  - Lemma R / Corollary R′ → Lemma 6.3; Lemmas 2.1, 2.2, 2.4, 2.5, 2.6 → Lemmas 6.1, 6.2, 6.4, 6.5, 6.6;
  - Theorems B(a)–(c), C(a)–(c) and the leakage bounds in the proof of D → Proposition 6.7(a)–(d);
  - the letters A–E are kept.

### Item table (second pass)
Categories:
- **both**: verified line by line by the hostile audit and also obtained independently by the blind reconstruction;
- **hostile-only**: verified by the hostile audit, with no counterpart in the blind reconstruction (which used other arguments or
  constants);
- **blind-only**: appears only in the blind reconstruction; reported in Remark 6.10 and not used in the proofs;
- **new in the paper**: written for version 2; neither check saw it in this form.

| Item (version 2) | Content | Category | Basis |
|---|---|---|---|
| Thm. A (§1.3, proof §6.4) | two blocks in cosets of Z: W(a) ≤ 313.5 ∫_I\|f\|, uniformly; answers Question 7.1 of version 1 | both | constructor Thm. A; blind: 1/1008 by a direct argument, 1/1916 from its Theorem D |
| Thm. D (§1.3, proof §6.4) | every lattice run is protected, C = 260.1 | both | blind: C = 958 |
| Cor. E (§1.3, proof §6.4) | k runs ⇒ ρ ≥ 1/(260.1k); ρ → 0 needs unboundedly many non-integer gaps | both | blind: 1/(958k) |
| Thm. B (§6.4) | bottom run, C = 251.6 | both (statement); hostile-only (constant) | blind bottom block: 916.80 |
| Thm. C (§6.4) | top run, C = 61.94 | both (statement); hostile-only (constant) | blind top block: 90.46; fix m1 |
| Lemma 6.1 | Ingham absorption | both | constructor 2.1; blind step 1 |
| Lemma 6.3 | contour identity; the summed bound with the factor \|sin πθ\| | both | constructor R and R′ (slit contour); blind Lemma 4 (Taylor coefficients and Fubini), whose proof the paper follows |
| Lemma 6.4 | MPS dual pieces with rank weights, κ = 2 + √2 | both | constructor 2.4; blind Prop. 6; construction credited to [JS, §3.3] |
| Lemma 6.2 | Bessel bound, constant 2 | hostile-only (statement); new in the paper (proof) | constructor: Selberg majorant; paper: [MV]; blind proves 1 + π instead |
| Lemma 6.5 | endpoint cutoffs v_δ | hostile-only | constructor 2.5 |
| Lemma 6.6 | bounds for J(K, δ) | hostile-only | constructor 2.6 |
| Prop. 6.7(a)–(d), (6.1) | one-run dual: sup bound, coefficient error, upward leakage L_up(ε), downward leakage L_down | hostile-only (content); new in the paper (packaging) | constructor B(a)–(c), C(a)–(c), D |
| constants 251.6, 61.94, 260.1, 313.5 | optimized parameters | hostile-only | `protected_runs/constants.py`, `protected_runs_indep/checks_elementary.py` |
| Rem. 6.8 | refinements, including the min with 2 log(1 + m_i/ℓ_i) | hostile-only | constructor Cor. E |
| Rem. 6.9 | why the cutoffs: log growth without them (F1), numerical and heuristic; asymmetry; θ → 0 | hostile-only (numerics reproduced) | fixes m5, m6, m7 |
| Rem. 6.10 | independent proof: 1008 and 958, Bessel 1 + π, outer endpoint factor, near/far split of the upward leakage | blind-only | constants recomputed by `two_block_direct/constants.py` |
| Rem. 6.11 | numerical checks; random against alternating phases | hostile-only | fix m4; scripts in `code/` |
| survey remark after Lemma 6.4 | the survey uses the factor 3 where κ = 3.414… | hostile-only | checked in the arXiv text |
| §6.1 | Hardy-space notation; \|exp(−ψ^♮)\| ≤ 1 via the Poisson integral and Fatou's theorem | new in the paper | standard ([Du, Chapter 1]); implements fix m9 |
| (1.2) | Ingham at T = 1/γ with A₁ = ½ | cited | [In2]; [JKSW, §1, Thm. 1.4 and the paragraph after it] |
| §1.3 proof idea, §1.5, §1.6, the added sentences in Rem. 4.5 and §7.5 | summaries and direct consequences of Theorem A | new in the paper | — |
| Questions 8.1–8.3 | C^{(k)}, dyadic twists, interleaved and bounded-gap classes, with discussion | new in the paper (formulations) | constructor §1, §8 (F4) and §9 (ML-B1, ML-B2) |

### Hostile-audit fixes
- m1: C_C = 61.94 in Theorem C and Remark 6.8; the proof of Theorem C gives 61.9352…; the proof of Theorem A uses 251.553 + 61.936.
- m2: every use of Ingham's inequality in §6 cites the paper's (1.2).
- m3: the introduction of §6 says which inequalities for non-harmonic sums are used: (1.2) at the critical length, and the upper
  L² bound (Lemma 6.2). The lower L² inequality fails at this length [In1] and is not used. §1.2 gives the exact reference.
- m4: Remark 6.11 states that the dual-function computations used random phases. It adds the alternating-phase values: upward
  leakage 2.82, against the bound 23.51; downward leakage 0.495, against 1.623; the T₀ term within 4% of its bound. It also gives
  sup 6.46 for u ≡ 1.
- m5: F1 (Remark 6.9) is described as numerical and heuristic, "We have no proof of this".
- m6: "This asymmetry seems necessary for this method" (Remark 6.9).
- m7: Remark 6.9: only the upward leakage, and the T₀ part of the downward leakage, carry the factor \|sin πθ\|; the D part need not
  vanish.
- m8: concerns the constructor's description of arXiv 2610.31956, which the paper does not cite; not applicable.
- m9: no continuity on the closed disc is claimed (|g_j| ≤ 1 from the Poisson integral, §6.1); Proposition 6.7 has 0 ≤ ε ≤ 1;
  §1.3 says "at most one non-integer gap"; "and conjugation" dropped; the Lemma R check figure is not quoted.

### code/ (new in version 2)
Copies of the scripts cited in §6, each with its stored output. They are byte-identical to the originals in
`targets/mps-inequality/`, and every rerun in this pass reproduced its output byte for byte.
- `protected_runs/` (from `code_B/`):
  - `constants.py` → `constants.txt` (C_B, C_C, C_D and the parameters);
  - `dual_check.py` → `dual_check.txt` (the dual functions on a grid, random phases);
  - `leak_growth.py` → `leak_growth.txt` (Remark 6.9: leakage without and with cutoffs);
  - `bounds_check.py` → `bounds_check.txt` (Remark 6.11: the J-sum and the Hilbert sum).
- `protected_runs_indep/` (from `code_hostile_B/`, independently written):
  - `checks_elementary.py` → `checks_elementary.txt` (constants, Lemma 6.6, the J-sum grid, the Hilbert sum, the eigenvalue check);
  - `dual_indep.py` → `dual_indep.txt` and `dual_indep_C.py` → `dual_indep_C.txt` (dual functions with random, alternating and
    constant phases).
- `two_block_direct/` (from `code_blind_B/`):
  - `constants.py` → `constants.txt` (Remark 6.10: 916.80, 90.46, 1/1008, 958). The output was generated in this pass, because the
    blind reconstruction stored none.

### Flagged items (for the paper audits)
1. Lemma 6.2: the proof via the Montgomery–Vaughan inequality is new in the paper. The audits checked the constructor's proof via
   Selberg's majorant and an eigenvalue computation. [MV] is cited without a theorem number (its main theorem), and its
   bibliographic data were not rechecked against the journal.
2. Proposition 6.7 (the packaging of the constructor's B(a)–(c), C(a)–(c) and the leakage bounds of D) and the Hardy-space paragraph
   of §6.1 are new text. The proof of Lemma 6.3 follows the blind reconstruction rather than the audited slit-contour proof.
3. The reference numbering is that of arXiv v1, checked in the arXiv text; the published versions were not compared:
   - [JKSW] "Theorem 1.4 and the paragraph after it" (arXiv:2409.07093v1);
   - [JS] §3.3, Lemma 3.11, Lemmas 3.12–3.17, Lemma 3.15 (arXiv:2311.17714v1).
4. The paper notes that the survey uses the factor 3 in place of κ = 3.414…, which affects only a numerical constant there.
5. The formulations of Questions 8.1–8.3, and the expectation stated after Question 8.1 (pairings of order 1 at every junction), are
   new in the paper; the expectation is labelled as such.
6. [Du, Chapter 1] is cited for the Poisson integral and Fatou's theorem; the chapter was not checked against the book.
7. The blind reconstruction's scripts `check_dual.py`, `check_ratios.py` and `check_tail.py` have no stored outputs and are neither
   cited nor copied.
8. The page count grows from 10 to 17. The two-block display in §1.3 is unnumbered so that (1.3) keeps its meaning.
9. `protected_runs/bounds_check.txt`, part (b) (the Hilbert sum), prints a tail bound that is too small: at a = 10⁴ it prints 2e-6,
   while the omitted tail is about a/(π s_max) ≈ 8e-4. Its partial sum 0.52277 is therefore consistent with the 0.523408 (tail
   ≤ 1.6e-4) of `checks_elementary.txt`. The paper cites `bounds_check.py` only for part (a), the J-sum, and states 0.5234 as a lower
   bound for the double sum (Remark 6.11).

## Version 1 (FINAL) — history
Section numbers in this part are those of version 1 (its §6 is §7 of version 2, its §7 is §8). `REVISIONS.md` is the revision log
of version 1.

- Target: mps-inequality (P007-Q1). Nazarov's question is whether the McGehee–Pigno–Smith inequality for 1-separated real frequencies
  holds on an interval of length exactly 1 (Algebra i Analiz 7 (1995), no. 2, 106–120; draft `data/pdf/arch_smith.tex`, lines 73–93).
  **The question remains open**; the paper says so in the abstract, in §1 and in §7.
- Paper: `main.tex` / `main.pdf`, **10 pp.**, "On a question of Nazarov about the McGehee–Pigno–Smith inequality at the critical
  length", author line "Curated by Paata Ivanisvili". Three pdflatex passes, with no warnings and no undefined references; auxiliary files removed with
  `latexmk -c`.
- Revisions after the two paper audits (`AUDIT_paper_1.md`, `AUDIT_paper_2.md`): see `REVISIONS.md`.

### Contents and status of the results
| Item | Statement | Status |
|---|---|---|
| Prop. 1.1 (§2) | C_N(1) ≥ 1/(2H_N), credited to Ingham (1950); C_N non-increasing in N; C_N and C non-decreasing and right-continuous in Δ; C(Δ) ≤ C_Z; C(1) = lim_{Δ↓1} c(Δ) | verified (P1 in `targets/mps-inequality/AUDIT.md`) |
| Remark 2.1 | each C_N is Lipschitz: C_N(Δ) ≤ C_N(Δ′) ≤ (Δ/Δ′)C_N(Δ) + N(1 − Δ/Δ′) ≤ C_N(Δ) + N(Δ′ − Δ); left-continuity of C open | new (replaces the false remark on jumps); proof in the remark, as in audit 1, R1 |
| Thm. 1.2 (§3) | C(Δ) ≤ (4/π²)(1 − 1/(2m)) for Δ < 2m, so C(Δ) ≤ 2/π² on [1, 2); explicit bound (1.3) for the progression with step 2 − 2/log N; L_N(Δ) ≤ (2/π²) log N + (1/π) log log N + O(1) on [1, 2) | verified (P2), with the wording fix that 4/π² is only the Dirichlet kernel's ratio (Remark 3.3) |
| Thm. 4.3 (§4) | Nazarov's diagonal-dominance step fails at Δ = 1 on two blocks with a non-integer shift: (a) uniformly over measures with ‖μ‖ ≤ B, hence over windows with ‖φ‖_∞ ≤ B; (b) for every fixed measure; (c) windows that work exist for each finite Λ, but their norms are unbounded. Lemma 4.2 (endpoint lemma), Remarks 4.4–4.5 | verified (P3) |
| Prop. 5.2 (§5) | C_Z ≤ 1/π (explicitly H_N/S_N ≤ (1 + log N)/(π log(N+1) − 8) for N ≥ 13), and C(Δ) ≤ (2m−1)/(2mπ) for Δ < 2m, in particular C(Δ) ≤ 1/(2π) on [1, 2); explicit family P_N = G_N² (Lemma 5.1) | verified (`targets/mps-inequality/AUDIT.md`, `check_hardy_bound.md`; both paper audits) |
| Remark 1.3 | lattices, (1+η)-separated sets, small perturbations | folklore (P4), stated as well known, no claim |
| §6 | numerics: Table 1 (MPS ratio, N ≤ 128), the Δ-profile for N = 32, Table 2 (Littlewood case, N ≤ 256), the structured families, Table 3 (DD margins) | evidence only; every value of ρ or ∫_I\|f\| is attained by a stored configuration, hence an upper bound, and is rounded up in the last digit |
| §7 | Questions 7.1–7.3 | — |

### code/
All files are < 1 MB; every output is `.txt`.
- `core.py`: quadrature of ∫_I|f| (including `breakpoints` and `l1norm_graded`: Gauss–Legendre on panels graded geometrically toward
  the local minima of |f|), the alternating cone program for the coefficients, and separation checks.
- `search.py` → `search_small.txt`, `search_large.txt`: multi-start search, N ≤ 64.
- `continuation.py` → `continuation.txt`: continuation in N, N = 48 … 128.
- `delta_profile.py` → `delta_profile_N32.txt`, `configs/delta_N32_D*.txt`: §6.3, 17 values of Δ in [1, 4]; the best configuration for
  each Δ is stored.
- `littlewood.py` → `littlewood.txt`: Table 2.
- `families.py` → `fam_*.txt`: the r_N values of §6.5 for the three standard starts.
- `two_block.py` → `two_block.txt`, `configs/twoblock_N*.txt`: §6.5, the two-block sets Λ_{N/2}^{1/2} with random-phase starts
  (r_16 ≤ 0.9506, r_32 ≤ 0.9585, r_64 ≤ 0.9634, r_128 ≤ 0.9670).
- `dd_margin.py` → `dd_margin.txt`: Table 3.
- `check_constants.py` → `check_constants.txt`: the constants of Lemmas 3.1–3.2 and of (1.3), checked for N = 8 … 65536.
- `hardy_family.py` → `hardy_family.txt`: Lemma 5.1 (closed form against quadrature) and the numbers in Remark 5.3.
- `integer_coeffs.py` → `configs/int_N*.txt`: the fourth column of Table 1.
- `export_configs.py` → `configs/mps_N*.txt`, `configs/lw_N*.txt`: plain-text copies of the best configurations, converted from the JSON
  output of the searches (the JSON files are not stored).
- `verify_tables.py` → `verify_tables.txt`: recomputes Tables 1–2, the §6.3 values and the two-block values of §6.5 from `configs/`
  with `l1norm_graded` at 10 and 20 nodes per panel (agreement within 1e-12), checks separation exactly on the decimal frequencies,
  and prints every upper bound rounded up.

### References
Eleven items, with bibliographic data checked. [Na] now carries the published English title ("On a proof of the Littlewood conjecture
by McGehee, Pigno and Smith", St. Petersburg Math. J. 7 (1996), no. 2, 265–275); the title of the posted TeX file is given in the
provenance note. [Du] now names the publisher (Academic Press). Ingham's 1950 inequality ∫_I|f| ≥ ½ max|a_j| is cited in the
formulation of Jaming–Kellay–Saba–Wang §1, because the publisher's copy of the original showed its formulas only as images. The bound
of [JKS] is quoted with their weights 1/(j+1), which gives C(Δ) ≥ 1/244 in the paper's normalization.

### Status
revisions applied, awaiting confirmation by both auditors.

- Paper audit 1: PASS WITH MINOR REVISIONS (R1–R6). Paper audit 2: PASS WITH MINOR REVISIONS (R1–R4). Both verify §5.
- All required items of both audits, and the optional items S1, S2/O2, S3/O5, S4, S5, S6, S7 and O4, are applied; see `REVISIONS.md`.
- The Hardy switch is removed; §5 is part of the paper.
- Paper audit 1 re-review: PASS WITH MINOR REVISIONS (two table entries rounded up) → round 2 **PASS** (2026-12-06 09:00 PT). Paper audit 2 re-review: **PASS** (2026-12-06 09:04 PT; checked the current version incl. the table rounding fix).
- Status: **FINAL** (passed two independent paper audits).
