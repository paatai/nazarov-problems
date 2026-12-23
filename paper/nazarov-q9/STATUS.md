Curated by Paata Ivanisvili

## Version 1.1 (23:26 PT, 21 December 2026): one credit added; the paper stays FINAL

Lai and Liu (arXiv:2612.26394, Theorem 1.1) are cited: a logarithmic lower bound for the lacunary spherical maximal operator. Reference [5] added; the later references are renumbered. The acknowledgment is the sentence prescribed for new versions, and the version line is printed on the first page. No theorem, proof, number or other sentence changed. The new passage was not seen by the two paper audits. Exact text: `REVISIONS.md`, section "Version 1.1".
19 pages. `main.tex` md5 `d300a4481eb1e1de9d0b29732da1e764`, `main.pdf` md5 `b11080b44f10114ac8bf8221eef3f6c2`. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.

# STATUS — paper/nazarov-q9

(History; confirmed later, see below) **Status: revisions applied, awaiting confirmation by both auditors.**

Both paper audits returned PASS WITH MINOR REVISIONS:
- `AUDIT_paper_1.md`: two cosmetic items;
- `AUDIT_paper_2.md`: R1, a presentation item, plus optional O1–O5.

All items, the optional ones included, are applied. `REVISIONS.md` lists each request with the exact change and its new line numbers.

| version | `main.tex` md5 | lines | `main.pdf` md5 | pages |
|---|---|---|---|---|
| audited (commits 8096516 to 370cc33) | `21ca60d2…` | 740 | `48748d40…` | 19 |
| revised | `5340fcebc5a77008be3348b6044c13bc` | 749 | `93e2e278314b8f10c37bba979933fc46` | 19 |

`main.tex` / `main.pdf` (19 pages), author line "Curated by Paata Ivanisvili":
"The fancy maximal function is not of weak type (1,1): an answer to a question of F. Nazarov".

The paper quotes Nazarov's Problem 9 ("Fancy maximal function") verbatim from his undated web page *Unsolved problems* (University of Wisconsin–Madison). It cites the archived copy of 2008-08-28; the copies of 2006-09-02, 2008-08-28 and 2010-06-16 are identical. The answer is negative. Novelty: "We are not aware of earlier work on Nazarov's question" (literature searches in `targets/nazarov-q9/audit_hostile.md` §9).

Verification record: `targets/nazarov-q9/AUDIT.md`.
- The main construction is verified.
- Section 8 got hostile VALID WITH FIXES and blind VALID.
- The additions got hostile VALID and blind VALID: Theorem D(ii), Remark 5.2, Section 6, Proposition 7.1 and Corollary 5.1.
- The fixes requested by these audits are applied (see below).

## Contents

1. **Introduction.**
   - The verbatim problem and its interpretation. `C(K)` is the best constant with at most `K` nonzero functions; the answer is positive iff `sup_K C(K) < ∞`.
   - The easy cases: equal `λ_k` (Melas's constant `C_HL`); equal `f_k`; `Σ M_HL f_k`.
   - Theorems A–D. Theorem C has three parts:
     - (i) `C(K) ≥ 1.9e-8 ln K − 1e-5`, so `C(K)` is of order `log K`;
     - (ii) the span constant is `≥ 1.56e-8 log₂log₂Λ − 5.5e-7`, so it is of order `log log Λ`;
     - (iii) the `ln ln K` bounds of the two constructions.
   - The mechanism, relation to other work, and organization.
2. **Preliminaries.** Configurations, the reduction lemma, dyadic notation, and Lemma 2.2 (transfer `M ≥ S/2`).
3. **Upper bounds.**
   - Lemma 3.1 (summation): `1 + (4/3) ln 4K`.
   - Proof of Theorem B: (i) `C(K) ≤ C_HL(1 + (4/3) ln 4K)`; (ii) span `[λ, Λλ]` gives `2C(⌊log₂Λ⌋ + 1)`.
4. **Proof of Theorem A** (main construction).
   - Parameters; (4.1) `T + 1 ≤ 2^{6m+29}`; conditional laws; (4.6)–(4.7).
   - Lemma 4.1 is Berry–Esseen, stated exactly, with van Beek's `C₀ ≤ 0.7975`. Lemma 4.2 is Kolmogorov's maximal inequality.
   - Lemma 4.3: local lower bound. Lemma 4.4: one phase, with `γ = 3e-4` and `q₀ = 1/450`.
   - Remark 4.5: the threshold `c* = 0.82233…` for `C₀`.
   - Lemma 4.6: runs of good phases; then the proof.
5. **Consequences.**
   - Corollary 5.1: `C(K) ≥ 6.1e-6 ln ln K − 1e-4` for all `K ≥ 2`. Its right-hand side is positive only for `log₂K > 1.9e7`.
   - Theorem D(i): `λ_t = 2^{-qt}`.
   - Theorem D(ii): general criterion, covering `λ_k = k` and `λ_k = ϑ^{±k}` for every `ϑ > 1`.
   - Theorem D(iii): `L^p(ℓ¹) → L^{p,∞}` fails for all `p ∈ [1, ∞]`.
   - The `ln ln log₂Λ` span bound of Theorem C(iii).
   - Remark 5.2: higher dimensions (balls and cubes).
6. **Second construction** (stopping time, no limit theorems).
   - Lemmas 6.1 and 6.2.
   - Theorem 6.3: measure `≥ 3/4`.
   - Corollary 6.4: `C(K) ≥ (3/344) ln ln K − 0.03`; then the proof of Theorem C(iii).
7. **Dichotomy.**
   - Proposition 7.1: `ω(λ + λ') ≤ ω(λ) ω(λ')`. Either `ω(λ₁) < 1` for some `λ₁ > 0` (then exponential tails and bounded averages), or `ω ≡ 1`; the latter holds.
   - Corollary 7.2: with `K` labels, `ω_K(λ) ≤ 2·2^{-λ/λ_K}`, `λ_K = 2 + (8/3) ln 4K`.
8. **The order of growth of `C(K)`.**
   - Theorem 8.1 uses the terminal diagonal: `|{M ≥ 3.75e-6 m}| ≥ 1/40`. Hence `C(K) ≥ 1.9e-8 ln K − 1e-5` and `C(K) ≍ log K`.
   - Step 2 gives `P(Ω_k) ≥ 0.0534`.
   - Corollary 8.2: `1.56e-8 log₂log₂Λ − 5.5e-7 ≤ C_span(Λ) ≤ 2C_HL(1 + (4/3) ln(4⌊log₂Λ⌋ + 4))`.
   - The proof of Theorem C(i) and (ii).
   - A remark with the toy numerics.
9. **Verification of constants and numerical experiments.** Evidence only. The text says exactly what each checker checks.
10. **Open questions.**
    - Does `lim C(K)/ln K` exist?
    - Which sequences `(λ_k)` give a finite constant, for example `2^{-2^k}`?
    - How does `C_d(K)` depend on `d` and `K`?

The acknowledgments section contains exactly the required one-line sentence and is the last text before the bibliography. No company, lab or software-agent names appear anywhere else in the paper, in this file or in `code/`.

## Fixes applied before the paper audits

From `targets/nazarov-q9/audit_hostile_F1.md` (the audit's Lemmas 3.1 and 3.2 are the paper's Lemmas 4.3 and 4.4):
- **R1, Step 1.** The text now uses the computation in the proof of Lemma 4.4(i), not Lemma 4.4's statement.
  - Lemma 4.4's statement assumes an `F_{J_k}`-measurable diagonal, which `a*` is not.
  - The computation is pointwise and valid for every integer offset. It is now written out: `π_j ≥ 1/(33.06 n_k)` on each of the `ηn_k + 1` levels, so the sum is `≥ η/33.06 > γ`.
- **F-1, Step 2.** The variance bracket is `Var Ξ_k ∈ [0.99, 0.99 + 1/15] n_k²`.
- **F-2, Step 2.** The window length is bounded by `1/√(0.99 + 1/15) > 0.972816`, so the Gaussian mass is `≥ 0.972816·φ(1.8326) ≥ 0.0723879`.
  - Then `P(E_k) ≥ 0.0723879 − 0.000802 ≥ 0.07158`.
  - With the length rounded down to `0.97281`, the product is `0.07238788 < 0.0723879`. This is why the paper used `0.972816`.
  - Superseded by O2 of paper audit 2: the chain is now `> 0.97`, `≥ 0.0721`, `≥ 0.0712`, `P(Ω_k) ≥ 0.0534`.
- **F-3, Step 4.** The chain is `C(K) ≥ 9.375e-8 log₂K/7 ≥ 1.339e-8 log₂K ≥ 1.93e-8 ln K`.
- **Span bound.** Corollary 8.2 now states `C_span(Λ) ≥ 1.56e-8 log₂log₂Λ − 5.5e-7` for `Λ ≥ 2`.
  - The proof is the audit's, with `m = ⌊(log₂log₂Λ − 29)/6⌋`.
  - This bound replaces `1.9e-8 ln ln Λ − 1e-5`.

From `targets/nazarov-q9/audit_hostile_additions.md`, item 6:
- **F-a.** Proposition 7.1(a) has `λ₁ > 0`. The proof notes that (a) holds whenever (b) fails, since `ω` is nonincreasing, and derives `ω(λ) ≤ ω(λ₁)^{⌊λ/λ₁⌋}`.
- **F-b.** Question 10.3 asks how `C_d(K)` depends on `d` and `K`.
- **F-c.** §1.2(b) names "every estimate `L^p(ℓ¹) → L^{p,∞}`, `1 ≤ p ≤ ∞`", and Theorem D is titled "other sequences, `L^p` estimates".
- **F-d.** §9 says what the brute-force check of the cascade program used: `N = 8` with the text's weights, and `N = 10` with the weights multiplied by 0.5 and by 2 (4000-point Monte Carlo, agreement within 0.012).
- **F-e.** The remark after Corollary 5.1 now says that the right-hand side is positive only for `log₂K > 1.9·10⁷`. The exact threshold is `1.90001e7`, checked in `code/verify_constants_extra.py`.

Removed scaffolding:
- The switch for Section 8, all toggle markers and comments, and the alternative form of open question 10.1 are deleted. Section 8 is a permanent part of the paper.
- Internal labels are renamed `sec:order`, `thm:order` and `cor:orderspan`.
- The abstract now states `c ln K − C' ≤ C(K) ≤ C_HL(1 + (4/3) ln 4K)` directly.

Earlier fixes from the audits, incorporated before this round:
- (4.6): only `√0.99 > 0.994` is claimed (`√0.99 = 0.994987…`).
- Lemma 4.4(iii) needs a Berry–Esseen constant `C₀ < c* = 0.82233…` (it fails at `C₀ = 1`).
  - The paper uses van Beek's `C₀ ≤ 0.7975` and does not claim that any `C₀ ≤ 1` suffices (Remark 4.5).
  - The original checker's line "C0<=1 suffices" concerns Lemma 4.3 only; this is stated in the paper and in `code/README.txt`.
- Theorem D(ii), padding fix: indices `k_t` with `t > T₀` get `f = 0`.

## Code (`code/`, see `code/README.txt`)

- **Constant checkers.** All three were re-run after the revisions, and all report `ALL OK`:
  - `verify_constants.py`: copied unchanged from `targets/nazarov-q9/code_A/`; 371 checks, output unchanged. Its old labels are mapped to the paper's numbering in `README.txt`.
  - `verify_constants_extra.py`: Sections 4–6, the Corollary 5.1 threshold, and the comparison of the two bounds in Theorem C(iii); 37 checks.
  - `verify_constants_F1.py`: Section 8 and Corollary 8.2; 23 checks. They include the Step 2 chain `0.97`, `0.0721`, `0.0712`, `0.0534` and a grid test of the span bound. It also prints the exact `P(E_k) = 0.19–0.25` at the real parameters for m = 1, 2.
  - Outputs: `verify_constants_out.txt`, `verify_constants_extra_out.txt`, `verify_constants_F1_out.txt`.
- **Experiments** (evidence only):
  - `terminal_toy.py` (m = 3–6): re-run, now printing the total mean with six decimals (1.014507, 1.331977, 1.655045, 1.988501);
  - `block_mc.py`, and the new `block_exact.py`: exact probabilities 0.01513, 0.03027, 0.06065 of the §9 toy events;
  - `cascade_mc.py` with `check_mc.py`; in the revision only its docstring formula changed;
  - `dyadic_lp.py` with `search2.py` and `search3.py`.
- **Re-runs.**
  - The toy and cascade re-runs agree with the recorded runs.
  - The LP search is heuristic, and its re-runs gave slightly larger best ratios: 1.704 against 1.691 recorded for D = 6, and 1.755 against 1.748 for D = 8.
  - The paper therefore says "about 1.70, 1.76, 1.80".
- **Hygiene.** All files are under 1 MB, outputs are `.txt`, and there are no `.npy` files.

## Build

Three pdflatex runs of the revised paper gave no warnings, no undefined references and no overfull or underfull boxes. The pdftotext output has no "??", and every revised passage was read in it. `latexmk -c` was then run. The PDF has 19 pages.

## Coordinator note (06:21 PT) — resolved

The audits it mentions have returned, and every listed item was verified (`targets/nazarov-q9/AUDIT.md`). Nothing was removed.
- Paper audit 1: PASS WITH MINOR REVISIONS (2026-12-06 07:34 PT; no mathematical error; 2 cosmetic items: l. 643 '1.02' → '1.01'; l. 123
  'W_k ≈ 8^k' → 'W_k = (3k+1)2^{3k+1}'; the tight 0.972816 step confirmed, and the conclusion P(ℰ_k) ≥ 0.07158 also holds with 0.97281).
  Paper audit 2: PASS WITH MINOR REVISIONS (R1: state the order-log K and order-log log Λ bounds among the main theorems; optional O1–O5).
  Both audits' items are applied (`REVISIONS.md`); (History) awaiting confirmation by both auditors.
- Paper audit 1 re-review: **PASS** (2026-12-06 08:15 PT; all 18 changed passages correct; P(Ω_k) ≥ 0.0534 chain and downstream constants
  checked; checkers reproduce). Paper audit 2 re-review: **PASS** (2026-12-06 08:17 PT).
- Status: **FINAL** (passed two independent paper audits).
