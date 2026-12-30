Curated by Paata Ivanisvili

# N129, all lists of real frequencies: third text of constructor C (absolute constant 9; mixtures): record of the checks

**Theorem 5.** For every n ≥ 1, every sum p of n exponentials with real frequencies (repetitions allowed), every bounded interval I and every measurable E ⊂ I with |E| > 0: sup_I|p| ≤ (9|I|/|E|)^{n−1} exp((1/|E|)∫_E log|p|) ≤ (9|I|/|E|)^{n−1} sup_E|p|. **Theorem 4** is the improved theorem on mixtures of lists, Theorem 3 is on runs of a progression, Theorem 1 on gaps at most 0.65/|I| with any base point, Lemma 2 on a few changes of a list. **The constant 4 for all lists is not proved here.** Label of N129: partial.

**Which proof gives which constant.** The proof in `constructor_C3.md` gives **9**. The hostile auditor checked it line by line and computed all its numbers again with his own program. The blind reconstruction has another proof of the same kind and gives **20** (19.1). So the sheet prints 9 and says that this value has one proof with a hostile audit, and that the blind reconstruction gives 20.

| File | md5 | Time (30 December 2026, PT) |
|---|---|---|
| `constructor_C3.md` (audited text) | 89993c4977e9698914aa4023a967def5 | 06:22 |
| `blind_statements_C3.md` | d6ee81c7cf5ec62a128939963a7ad58d | 06:22 |
| `audit_hostile_C3.md` | aff17d0604f9a64253ae24cd523d605b | 06:23–06:42 |
| `blind_reconstruction_C3.md` | 81e4096adde37125f12e018f9252f69c | 06:24–06:51 |

## Claims and verdicts

| Claim | Hostile audit | Blind reconstruction |
|---|---|---|
| **Theorem 5** (Claim 1) | VALID with 9 | PROVED with 20 in place of 9, level 1 |
| Theorem 1 (i) (Claim 2), gaps at most 0.65 | VALID | PROVED, level 1; the same proof works for gaps at most 0.95 |
| Lemma 3 (Claim 3) | VALID | PROVED, level 1, with a smaller L |
| Section 5, the canonical mean is not sufficient (Claim 4) | VALID | PROVED, level 1 |
| Lemma 2, Theorem 3 | VALID | not in the blind statements |
| **Theorem 4** (mixtures) | VALID WITH FIXES (F1, below) | not in the blind statements |
| Errata to the texts 1 and 2 | VALID | — |

The form of Theorem 4 without changes of the list and without the property (P) is Theorem E of the second text; it has both checks (`../turan-constant-four-C2`). The integrator read the text and both reports, ran `code_constructor/const9_check.py` again and tested the inequality (6.8) with direct quadrature: the largest value is 2.1813, allowed are 2.1922 (`code_integration/direct_68.py`). This is a test, not a proof.

## Corrections (`constructor_C3.md` is not changed)

**F1 (proof of Theorem 4; must be read with the text).** Add before "QED": "Choice of the constants. |E₁| ≥ δ₀/2. Let η be the number of Lemma 2 for s₀ = K₀, δ₀/2 and ε; it does not depend on κ₀. Choose first ρ and then κ₀ so small that κ₀ ≤ ηε, κ₀ log(8/δ₀) ≤ ε, that the error in [C2], D1, for k ≤ κ₀n and S ≤ K₀n is ≤ ηεn, that κ₀ is at most the number κ of Theorem 3 for s₁ = K₀, δ₀/2 and ηε in place of ε, and that [C2], D2, can be used for the list B_J. Since n′ = |B_J|+2κ₀n ≥ εn, we get |B_J∖B′| ≤ ηn′, |B′| ≤ n′ and D_E(g;b) ≤ n′ log(4/|E|)+ηn′ on H_{B′} in all three cases (G), (F), (P). (If B′ has at most one element, D_E(g;b) = 0 on H_{B′}.) At last κ₁(q) is chosen by D2 for every q, and then n₀, depending on q_max."
**F2 (Theorem 5, Step 1).** The level h_*(t) can jump. Use the left derivative of G; at a maximum it is ≥ 0. If G(t_k) ≥ sup G − ε and t_k is small, then G(t) ≥ G(t_k)+ε log(t_k/t) for t < t_k.
**F3 (Theorem 5, Step 4).** Reference for the product formula: B. Ya. Levin, Lectures on Entire Functions, Lecture 17.
**F4 (credit).** Before: 316 (Nazarov 1993, Theorem 1.5); for integer frequencies and a full period Nazarov has 16e/π, even for the sum of the |c_j| (Theorem 1.4 there; printed on the sheet in Section 2). The form with the geometric mean over E, for complex exponents and with an unspecified absolute constant, is in O. Friedland, arXiv:2606.24823, Theorem 1.2. The first constant of this project was 21 (`../turan-measurable-all-ratios`, paper `turan-measurable-gaps`).
**F5 (Theorem 3).** The multiplicity of the zero X = 0 is exactly Σa_g − k(k−1)/2.

*Status line of the text.* It says "unaudited"; this was the status before the checks. *Section 7 of the text* lists open cases. Lists inside one progression with step at least 2.8/|I| are settled later by Theorem M6 (`../turan-constant-four-M6`), small sets by Theorem T (`../turan-constant-four-T`), and the pairs {5j, 5j+ε} with |I| = 1 by the fourth text (`../turan-constant-four-C4`).
*Names in the text.* [C1] is `../turan-measurable-all-ratios`; [C2] = `constructor_C2.md` is the file `../turan-constant-four-C2/constructor_C2b.md`; [M] is `../turan-constant-four-M/constructor_M2.md`, now also `../turan-constant-four-M6/constructor_M6.md`; `code_C2/` is here `code_constructor/`.

## The sheet

N129, Section 3.2, item (b) (Theorem 5); Section 3.3, item (k) (Theorem 4 with F1, together with Theorem T for small sets). Paper: `paper/turan-canonical-mean`, version 1.0, final (Theorem 5: Section 7; Lemma 2, Theorems 3 and 4: Section 8); both paper auditors have derived these proofs.

## Recorded

30 December 2026, 08:48 PT. This folder was published in commit e40882a0c (08:42 PT). Entered: `problems.yaml` (N129; its target stays `turan-exact-l2`), `catalog/openness/E1_uncertainty.md` (P004-Q5), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. N129 stays **partial**, literature status STILL OPEN; no count changed.
