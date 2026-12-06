# STATUS — paper/nazarov-q9

**Status: awaiting two independent paper audits; F1 section pending its checks.**

`main.tex` / `main.pdf` (19 pages; 17 pages with F1 removed), sole author Paata Ivanisvili:
"The fancy maximal function is not of weak type (1,1): an answer to a question of F. Nazarov".

The paper quotes Nazarov's Problem 9 ("Fancy maximal function") verbatim from his undated web page *Unsolved problems* (University of Wisconsin–Madison). It cites the archived copy of 2008-08-28; the copies of 2006-09-02, 2008-08-28 and 2010-06-16 are identical. The answer is negative. Novelty: "We are not aware of earlier work on Nazarov's question" (literature searches in `targets/nazarov-q9/audit_hostile.md` §9).

## Contents

1. **Introduction.**
   - The verbatim problem and its interpretation. `C(K)` is the best constant with at most `K` nonzero functions; the answer is positive iff `sup_K C(K) < ∞`.
   - The easy cases: equal `λ_k` (Melas's constant `C_HL`); equal `f_k`; `Σ M_HL f_k`.
   - Theorems A–D, the mechanism, relation to other work, and organization.
2. **Preliminaries.** Configurations, the reduction lemma, dyadic notation, and Lemma 2.2 (transfer `M ≥ S/2`).
3. **Upper bounds.**
   - Lemma 3.1 (summation): `1 + (4/3) ln 4K`.
   - Proof of Theorem B: (i) `C(K) ≤ C_HL(1 + (4/3) ln 4K)`; (ii) span `[λ, Λλ]` gives `2C(⌊log₂Λ⌋ + 1)`.
4. **Proof of Theorem A** (main construction).
   - Parameters; (4.1) `T + 1 ≤ 2^{6m+29}`; conditional laws; (4.6)–(4.7).
   - Lemma 4.1: Berry–Esseen, stated exactly, with van Beek's `C₀ ≤ 0.7975`.
   - Lemma 4.2: Kolmogorov's maximal inequality, stated exactly.
   - Lemma 4.3: local lower bound (binomial local bound plus Berry–Esseen).
   - Lemma 4.4: one phase, with `γ = 3e-4` and `q₀ = 1/450`.
   - Remark 4.5: the threshold `c* = 0.82233…` for `C₀`.
   - Lemma 4.6: runs of good phases; then the proof.
5. **Consequences.**
   - Corollary 5.1: `C(K) ≥ 6.1e-6 ln ln K − 1e-4` for all `K ≥ 2`.
   - Theorem D(i): `λ_t = 2^{-qt}`.
   - Theorem D(ii): general criterion, covering `λ_k = k` and `λ_k = ϑ^{±k}` for every `ϑ > 1`.
   - Theorem D(iii): bounded data, `L^p(ℓ¹) → L^{p,∞}` fails for all `p ∈ [1, ∞]`.
   - Span lower bound of Theorem C.
   - Remark 5.2: higher dimensions (balls and cubes).
6. **Second construction** (stopping time, no limit theorems).
   - Lemmas 6.1 and 6.2.
   - Theorem 6.3: measure `≥ 3/4`.
   - Corollary 6.4: `C(K) ≥ (3/344) ln ln K − 0.03`.
7. **Dichotomy.**
   - Proposition 7.1: `ω(λ + λ') ≤ ω(λ) ω(λ')`; either exponential tails and bounded averages, or `ω ≡ 1`. The latter holds.
   - Corollary 7.2: with `K` labels, `ω_K(λ) ≤ 2·2^{-λ/λ_K}`, `λ_K = 2 + (8/3) ln 4K`.
8. **[F1]** The order of growth of `C(K)`.
   - Theorem 8.1: the terminal diagonal; `|{M ≥ 3.75e-6 m}| ≥ 1/40`, so `C(K) ≥ 1.9e-8 ln K − 1e-5` and `C(K) ≍ log K`.
   - Corollary 8.2: span constant `≍ log log Λ`.
   - A remark with the toy numerics.
9. **Verification of constants and numerical experiments.** Evidence only. The text says exactly what each checker checks.
10. **Open questions.**
    - The order of `C(K)`: with F1, the value of `lim C(K)/ln K`; without F1, `log log K` versus `log K`.
    - Which sequences `(λ_k)` give a finite constant, for example `2^{-2^k}`.
    - The dependence on the dimension `d`.

The acknowledgments section contains exactly the required one-line sentence and is the last text before the bibliography. No company, lab or software-agent names appear anywhere else in the paper, in this file or in `code/`.

## F1 (Section 8): how to remove it

`main.tex` has the switch `\newif\ifFone \Fonetrue` near the top. Setting `\Fonefalse` removes:
- the last sentence of the abstract;
- one paragraph in §1.2, one sentence in §1.4 and one in §1.5;
- Section 8;
- the F1 checker sentence in the numerics section.

It also switches the first open question to the form "order of `C(K)`: `log log K` versus `log K`". Every such passage is wrapped in `\ifFone … \fi` and marked `F1 BEGIN/END`, and no reference to Section 8 lies outside them. A `\Fonefalse` build was tested: 17 pages, no warnings, no undefined references, and the numbering shifts automatically. `main.pdf` is built with `\Fonetrue`.

**For the F1 auditors.** `audit_hostile.md` §6 rounds the Gaussian mass up to 0.072388. The true value is 0.97281·φ(1.8326) = 0.0723879, so the paper uses 0.072387. The conclusion `P(E_k) ≥ 0.072387 − 0.000802 ≥ 0.07158` is unchanged; see `code/verify_constants_F1_out.txt`. The exact `P(E_k)` at the real parameters (m = 1, 2) is 0.19–0.25.

## Fixes from the audits, incorporated

- (4.6): only `√0.99 > 0.994` is claimed (`√0.99 = 0.994987…`).
- Lemma 4.4(iii) needs a Berry–Esseen constant `C₀ < c* = 0.82233…` (it fails at `C₀ = 1`). The paper uses van Beek's `C₀ ≤ 0.7975` and does not claim that any `C₀ ≤ 1` suffices (Remark 4.5). The original checker's line "C0<=1 suffices" concerns Lemma 4.3 only; this is stated in the paper and in `code/README.txt`.
- Theorem D(ii), padding fix: indices `k_t` with `t > T₀` get `f = 0`.

## Additions by the paper writer, to be checked by the paper auditors

- **Theorem D(ii) with a ratio factor `θ ≥ 1`.** Its proof is Theorem D(i) plus `A(f,x,h) ≥ (h'/h) A(f,x,h')`. It covers `λ_k = ϑ^{-k}` and `ϑ^{k}` for every `ϑ > 1`, so lacunary ratios that are not powers of 2 are covered.
- **Remark 5.2 (`R^d`).** `F_t = E_t × [0,1)^{d-1}` and dyadic cubes inside balls `B(x, √d 2^{-j})` give `M_d ≥ S(x₁)/(ω_d d^{d/2})`, and `2^{-d}` for cubes. The qualitative negative answer holds in every dimension; the dependence on `d` is not studied (open question 10.3).
- **Proposition 7.1** is stated as `ω(λ + λ') ≤ ω(λ) ω(λ')`, sharper than the audited `ω(s + 1 + t) ≤ ω(s) ω(t)`. The stopping level `J*` is included in `S_Q`, and `V_{J*−1} ≤ λ` by minimality.
- **Explicit constants:**
  - `C' = 1e-4` in Corollary 5.1, with the small-`K` cases;
  - `λ_K = 2 + (8/3) ln 4K` in Corollary 7.2;
  - Theorem C's span bound, `(3/344) ln ln log₂ Λ − 0.03` for `Λ ≥ 4`.
- The second construction (Section 6) comes from `blind_reconstruction.md`. It was checked within the blind reconstruction and again here, with all constants in `verify_constants_extra.py`, but it has had no separate hostile audit.

## Code (`code/`, see `code/README.txt`)

- **Constant checkers** (all report `ALL OK`):
  - `verify_constants.py`: copied unchanged from `targets/nazarov-q9/code_A/`; 371 checks. Its old labels are mapped to the paper's numbering in `README.txt`.
  - `verify_constants_extra.py`: Sections 4–6.
  - `verify_constants_F1.py`: Section 8.
- **Experiments** (evidence only):
  - `terminal_toy.py` (m = 3–6);
  - `block_mc.py`;
  - `cascade_mc.py` with `check_mc.py`;
  - `dyadic_lp.py` with `search2.py` and `search3.py`.
- **Re-runs.** The toy and cascade re-runs agree with the recorded runs. The LP search is heuristic, and its re-runs gave slightly larger best ratios: D = 6 gave 1.704 against 1.691 recorded, and D = 8 gave 1.755 against 1.748. The paper therefore says "about 1.70, 1.76, 1.80".
- **Hygiene.** All files are under 1 MB, outputs are `.txt`, and there are no `.npy` files.

## Build

Three pdflatex runs: no warnings, no undefined references, no overfull boxes. The auxiliary files have been removed.

## Coordinator note (06:21 PT)
The draft contains material beyond the verified record: Theorem D(ii) (approximate geometric progressions, λ_k = ϑ^{±k}), Remark 5.2 (ℝ^d),
Section 6 (second construction, measure ≥ 3/4; Cor. 6.4), Proposition 7.1 (sharpened submultiplicativity), explicit constants in Cor. 5.1.
A hostile audit (`targets/nazarov-q9/audit_hostile_additions.md`) and a blind reconstruction (`blind_reconstruction_additions.md`) of these
items are running, as is the hostile audit of F1. Paper audits start after these return; unverified items will be removed.
