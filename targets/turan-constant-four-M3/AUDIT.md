Curated by Paata Ivanisvili

# N129, two conditional results for lists of medium spread: text M3: record of the checks

**Both main results are conditional. No new case of the constant 4 is claimed.** Λ is a list of n = m+1 real numbers with spread S, I = [0,1], w_E the canonical measure of a finite union E of intervals, D(p) = log|p(b)| − ∫log|p| dw_E. (T4) is the inequality sup_I|p| ≤ (4|I|/|E|)^{n−1} sup_E|p|.
**Theorem 1 (criterion with phases).** Let b = 0, max E = 1, and let V_m be the maximum of D(p) − m log(4/|E|) over all p with m+1 frequencies in [0,S]. If the quotients h_k that belong to a maximizer with the zeros t_k satisfy cos arg h_k(x) ≥ t_k cos⁺ arg h_k(0) for all k and x ∈ E, for one removed frequency λ, then V_m ≤ max(0, V_{m−1}). *The condition is proved only for m = 1 and S ≤ π.*
**Theorem 2 (stability).** Z(s₁): for some κ₀ > 0 and all large m no p ≠ 0 with m+1 complex frequencies at distance at most κ₀m from [0,s₁m] has more than m zeros at distance less than κ₀ from [0,1]. If Z(s₁) is true, then D(p) ≤ m(log(4/|E|) + ε) for S ≤ s₁m, |E| ≥ δ₀, all b ∈ [0,1] and m ≥ n₀(ε,δ₀). So (T4) holds with a factor e^{εn}. *Z(s₁) is known only for small s₁, and it is false for s₁ ≥ 1.*
Labels: N129 partial, N125 solved, both unchanged.

| File | md5 | Time (30 December 2026, PT) |
|---|---|---|
| `constructor_M3_audited.md` (text of the hostile audit; the blind reader had only the statements) | 180826aaf330334bb6a371dc3e1143e4 | 11:33 |
| `constructor_M3.md` (corrected copy, F1 to F6) | 052ebfc415af88f56fb88c0ff4ead7ee | 12:11 |
| `blind_statements_M3.md` | d1e49d5756b1abafa4f01d1488d42267 | 11:26 |
| `audit_hostile_M3.md` | e3f9e1984fb2d651ad214e6d10d39f07 | 11:42–11:58 |
| `blind_reconstruction_M3.md` | 2e555c72faef3a2b477f064b4394cd31 | 11:42–11:49 |

## Claims and verdicts

| Claim | Hostile audit | Blind reconstruction |
|---|---|---|
| Lemma 1 (exact formulas), (1.3) | VALID; (1.3) is already in text C5 (F5) | PROVED, level 1 |
| **Theorem 1 (criterion)** | VALID; one maximal state with (Ph) is enough (F3) | PROVED, level 1, even V_m ≤ V_{m−1} |
| Remark (2), supremum over b ≤ min E | VALID WITH FIXES (F2) | not in the statements |
| Lemma 2 | false as printed if g is constant; corrected form VALID (F1) | PROVED for non-constant g, level 1 |
| Lemma 3 | VALID | PROVED, level 1 |
| **Theorem 2 (stability)** | VALID, conditional on Z(s₁) | PROVED, level 1 (bounds for the mixed derivatives in place of Harnack's inequality) |
| Example with a Bessel zero (Z(s₁) fails) | VALID, also for s₁ = 1 (F6) | PROVED, level 1 |
| Theorem 2′ (hostile report, Section 4): error C(m log(m/|E|))^{1/2} in place of εm | proof by the auditor | not seen |
| Section 4 (numerical), Section 6 (plans) | not checked | – |

## What the integrator checked

1. The text and both reports were read completely, and the proofs of Lemmas 1 to 3 and of Theorems 1 and 2 were derived again. No gap found. The two proofs of Theorem 2 are different.
2. The addition in F2 and Theorem 2′ of the hostile report were derived again: correct. They have two readers. They are not on the sheet.
3. The input of Theorem 2, a maximizer with m zeros in E for every real b, is Lemma 2.5 of `paper/turan-canonical-mean`; the step to few different frequencies is Lemma 8.1 there.
4. Own test of the condition on the phases (`code_integration/check_phases.py`, random lists, sets and zeros, m ≤ 12, 120 digits): no violation in 467 cases with S ≤ 1.6m, one violation in 152 cases with 1.6m < S ≤ 2m. This agrees with the tests of the constructor and of the hostile auditor. It is no proof.

## Corrections (carried out in `constructor_M3.md`, marked there)

F1: Lemma 2 needs a function g that is not constant, for example α ≠ β and I(Λ₀;T₀) ≠ 0. Counterexample to the printed form: Λ₀ = {0, 2π}, T₀ = {0,1}. The lemma is not used in the two theorems. F2: compactness in b. F3: a convention if h_k(b) = 0; one maximal state is enough. F4: a simpler reference and a superfluous step. F5: credit to text C5 for (1.3). F6: Z(1) is false.

## What this means for N129

Nothing is settled that was open. For s₁ < 4κ_*, where κ_* is the constant of Theorem 4.1 of `paper/turan-canonical-mean`, Z(s₁) is known; there text C5 (Theorem 1.4) covers S ≤ 0.64·4κ_*m with the factor n, so Theorem 2 adds only a small range with a constant that is not explicit. We do not count this as a new case. The use of the theorems is another one: for S ≤ s₁m, s₁ < 1, the constant 4 follows from a count of zeros alone. The next question is therefore whether Z(s₁) is true for every s₁ < 1.

*Names in the text.* See the line "Notation" of the corrected copy. `code_constructor/` contains the programs of this text; only a search path was changed in them. The hostile auditor kept no programs.

## Sheet and paper

Sheet N129: Section 3.4, "Conditional results", (2) and (3), and the table in Section 3.5. No paper. N125: no change.

## Recorded

30 December 2026, 12:20 PT. This folder was published in commit bfcfabe86 (12:14 PT). Entered: `problems.yaml` (N129), `catalog/openness/E1_uncertainty.md` (P004-Q5), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. N129 stays **partial**, literature status STILL OPEN; no count changed.
