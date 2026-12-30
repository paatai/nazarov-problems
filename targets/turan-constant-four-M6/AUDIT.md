Curated by Paata Ivanisvili

# N129, lists inside a progression with a large step, and additional frequencies (Theorems M6 and M7 of line M): record of the checks

**Theorem M6.** Let D > 0, let m₁ < … < m_n be arbitrary integers, p(x) = Σ_j a_j e^{i(c₀+Dm_j)x}, and let E ⊂ I be measurable, |E| > 0. (a) If D|I| ≥ 2.8, then sup_ℝ|p| ≤ (4|I|/|E|)^{n−1} exp((1/|E|)∫_E log|p|) ≤ (4|I|/|E|)^{n−1} sup_E|p|. If D|I| ≥ π, then 4e^{−0.11} is possible in place of 4. (b) The same with the additional factor e^{−n/20} for lists of n ≥ n₀ elements with spread ≤ s₀n/|I|, all but κ_*n of which are different elements of a progression with D|I| ≥ π, if |E| ≥ δ₀|I|. (c) If D|I| = 2π, then 2 is possible in place of 4. **Theorem M7.** The inequality for a list remains true, with a controlled loss, if m arbitrary frequencies are added; so o(n) additional frequencies do not matter if the spread is O(n/|I|). **The question for general lists stays open.** Label of N129: partial.

| File | md5 | Time (30 December 2026, PT) |
|---|---|---|
| `constructor_M6.md` (complete text of line M; here Sections 1, 6, 9B, 9C are used) | ce7fa7ebe5322b20965c41ab28557a65 | 06:57 |
| `blind_statements_M6.md`, `blind_level2_M6.md` | 2d7a74f3f36ffe80e728738295346320, d46f930efd1c5eaa2f639e5ea705897c | 06:57 |
| `audit_hostile_M6.md` | 425063fcd84510b940f7cfb55047a1a4 | 06:59–07:38 |
| `blind_reconstruction_M6.md` | af5e13ba4ece2ce3eb37928ade276314 | 06:59–07:18 |

## Claims and verdicts

| Claim | Hostile audit | Blind reconstruction |
|---|---|---|
| M6 (a), constant 4 for D\|I\| ≥ 2.8 | VALID | PROVED, level 1 |
| M6 (a), constant 4e^{−0.11} for D\|I\| ≥ π | VALID WITH FIXES (F1) | PROVED, level 1 |
| M6 (b) | VALID WITH FIXES (F1) | PROVED, level 1 (n₀ = 650) |
| M6 (c), constant 2 | VALID | PROVED, level 1 |
| M7 | VALID | PROVED, level 1 (C₁ = 64) |
| (a) and (c) with Σ\|a_j\| in place of sup_ℝ\|p\| | proved in the report, Section 6 | proved in the report, Section 3 |

The other theorems of the text (W, M1–M5) have their own checks and are in the paper `paper/turan-constant-four-lists`; see `../turan-constant-four-M/AUDIT.md`. The integrator read Sections 9B, 9C and both reports, and made small tests (`code_integration/check_m6.py`): no counterexample; for n = 2 and E = I the constant is 4.0000 at D|I| = 2.7937, so 2.8 is almost the best possible number for the inequality with the geometric mean.

## Corrections (`constructor_M6.md` is not changed)

**F1 (Lemma 9B.3, third clause; one false number, the statement is true).** The text says "r(π/4) ≤ π²/288 + π⁴/128000 < 0.0351 < log π − 1.11". But log π − 1.11 = 0.03473, and the sum is 0.03503. Replace the sentence by: "Let G = 0.915965… be Catalan's constant. From ∫₀^{π/4} log(2 sin t) dt = −G/2 we get a(π/4) = log 2 + 2G/π. Since log(π/y) − a(y) = log π − 1 − r(y) and r is increasing, for 0 < y ≤ π/4: log(π/y) − a(y) ≥ log 4 − a(π/4) = log 2 − 2G/π > 0.69314 − 0.58313 = 0.11001 > 0.11." This number is used only for the constant 4e^{−0.11} in (a) and for (b).
**F2 (Lemma 6.1, Section 9C).** State Lemma 6.1 with the spread S and the midpoint c of the list Λ, for all q ∈ H_Λ; the proof is the same. In Section 9C put w = C₁(S+n)ρ log(e/ρ)/(ηδ).
**F3.** (a) and (c) do not depend on other results of the project; (b) uses M7, Lemma 6.1 and the lemma of Turán for intervals. "(T4)" is the inequality with the constant 4 and a factor e^{o(n)}. The program `trig_check.py` tests an older version, and `lattice_check.py` calls the theorem M8.

## Credits (missing in the text; they are on the sheet)

1. *Case E = I = one period of (c).* S. Akhtari and J. D. Vaaler, Lower bounds for Mahler measure that depend on the number of monomials, Int. J. Number Theory 15 (2019), no. 7, 1425–1436, arXiv:1810.12413, Theorem 1.1, with the same induction. The inequality for one step is there due to de Bruijn and Springer (1947) and Mahler (1961).
2. *Moving the zeros to the circle by the maximum principle, for the arc length.* I. E. Pritsker, Inequalities for integral norms of polynomials via multipliers, Springer Optim. Appl. 117 (2017), 83–103, proof of Corollary 1.
3. *The scheme.* Differentiation after division by the first or the last exponential: F. L. Nazarov 1993, proof of Theorem 1.4 (constant 16e/π for a full period and subsets E of the circle, for Σ|a_j|). The form with the geometric mean over E for all frequencies, with an unspecified constant: O. Friedland, arXiv:2606.24823, Theorem 1.2.

New as far as the hostile auditor and the integrator could see (short searches, 30 December 2026): the exact mean cost of one step for an arbitrary set E, and with it the constant 2 for subsets E of one period and the constant 4 for steps at least 2.8/|I|.

## The sheet

N129, Section 3.3: item (f), and the last sentence of the theorem (additional frequencies). Paper: Section 11 of `paper/turan-measurable-progressions`, version 2, final.

## Recorded

30 December 2026, 08:48 PT. This folder was published in commit e40882a0c (08:42 PT). Entered: `problems.yaml` (N129; its target stays `turan-exact-l2`), `catalog/openness/E1_uncertainty.md` (P004-Q5), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. N129 stays **partial**, literature status STILL OPEN; no count changed.
