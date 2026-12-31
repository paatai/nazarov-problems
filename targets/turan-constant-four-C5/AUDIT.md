Curated by Paata Ivanisvili

# N129, closing gaps without symmetry, capacity of E in place of its measure: fifth text of constructor C: record of the checks

**Main results.** Λ is a list of n = m+1 ≥ 2 real numbers with spread S. Let 0 < c ≤ 1 be a number such that no nonzero sum of n exponentials has more than m zeros in an open disc of radius cm/(2S). Theorem Q of `../turan-constant-four-T` (Theorem 4.1 of `paper/turan-canonical-mean`) gives such an absolute c.
**S3 (Theorem 1.4).** If S|I| ≤ 0.64 cm, then sup_I|p| ≤ n(49/60)^{1/2}(4|I|/|E|)^m sup_E|p| for all measurable E ⊂ I. The gaps of E are closed as for symmetric lists; it is enough that a phase is smaller than π/2 (S1, Theorem 1.1).
**S6 (Theorem 5.1).** If S|I| ≤ 0.44 cm, then sup_I|p| ≤ Cn(|I|/cap E)^m max_E|p| for all compact E ⊂ I with cap E > 0, also for sets of measure 0.
**Capacity, stronger form (hostile report, Section 4, Additions 1 to 3).** For spread at most κm/|I| with a small absolute κ, and for lists with all gaps at most 0.65/|I|: sup_I|p| ≤ (|I|/cap E)^m exp(∫log|p| dμ_E), without a factor.
**The constant 4 for all lists is not proved here.** Labels: N129 partial, N125 solved, both unchanged.

| File | md5 | Time (30 December 2026, PT) |
|---|---|---|
| `constructor_C5_audited.md` (text that both readers had) | ce032afa81901361b7ae4e87e68d09f5 | 11:09 |
| `constructor_C5.md` (corrected copy, F1 to F7) | 570e47b287e6559fc19cb5786c71cc62 | 11:55 |
| `addendum_C5.md` (not part of the two checks) | 4c0275f7b20ac7766ed7f69371032266 | 11:13 |
| `blind_statements_C5.md` | b282217b69b4840ef5e4e603b57faceb | 10:59 |
| `audit_hostile_C5.md` | 1911790488915d211727da6f1af890fd | 11:10–11:27 |
| `blind_reconstruction_C5.md` | 4468998b999a23452eb28d9d418381f1 | 11:10–11:25 |

## Claims and verdicts

| Claim | Hostile audit | Blind reconstruction |
|---|---|---|
| S1 (Theorem 1.1), closing gaps under a phase condition | VALID for n ≥ 2 (F1) | PROVED, level 1 (all gaps at once, with Fekete points) |
| S2 (Lemma 1.2), from Goluzin's inequality | VALID | PROVED, level 1, also for complex points |
| S3 (Theorem 1.4) | VALID (F1, F2) | PROVED, level 1, with the same 0.64 |
| S4 (Theorem 2.1), quotients for a symmetric list | VALID WITH FIXES (F3) | PROVED, level 1; simple zeros of q at T are a hypothesis |
| S5 (Theorem 3.1), Bessel mixtures; Corollary 3.2 | VALID (F4, F6) | PROVED, level 1; Corollary 3.2 was not in the statements |
| S7 (Lemma 5.2), all zeros at one point | VALID | PROVED, level 1; C = 1 for n ≥ N₀ |
| **S6 (Theorem 5.1), capacity** | VALID; the factor n is superfluous (Addition 1) | PROVED, level 1; C = 1 for n ≥ N₀ |
| Additions 1 to 3 of the hostile report | complete proofs by the auditor | not seen |
| Section 4 of the text (numerical) | not claimed as proved | – |

## What the integrator checked

1. The text and both reports were read completely. All seven statements agree in the two reports.
2. **Additions 2 and 3 of the hostile report.** Derived again, in a shorter way: Proposition 5.5(a) of `paper/turan-canonical-mean` says |q(x)| ≥ |q(b)| ∏|x−t_k| for all x, b ∈ [0,1] if q has m zeros t_k in [0,1], for both kinds of lists. Lemma 2.5 there needs only that the measure has a continuous potential, so it can be used for the equilibrium measure of a finite union of intervals. With Frostman's theorem the inequality follows for these sets, and by decreasing sequences for all compact sets of positive capacity. Correct. These two statements have two readers (the auditor and the integrator) and no blind proof. Addition 1 is correct, too.
3. **The addendum (Proposition A.1): read line by line, correct.** Checked: the derivative of K_E(x*,x*) (Gram matrix; numerically to 1e-11); M does not decrease, because x* stays in the interval [0, a₁+τ] and M is continuous; the merger of two components; the set stays in (0, L]; the polynomial bound for the last interval and its monotonicity; measurable sets by approximation; the part of I on one side of a maximum point, where L may be smaller than |I|. *One simplification:* the hypothesis for −Λ is superfluous. For real x the space for −Λ consists of the complex conjugates of the functions in H_Λ, so |K_E| is the same for both lists. The hypothesis (END) itself is **not proved**. Own test (`code_integration/check_end.py`, 260 random lists and sets, m ≤ 4): (END) holds for S|I| ≤ 2.5m and fails in at least one case with 5m; the conclusion holds in all cases. The proposition has two readers (constructor and integrator) and no other check; the sheet says so.

## Corrections (carried out in `constructor_C5.md`, marked there)

F1: n ≥ 2 in Theorems 1.1 and 1.4. F2: which branch of the logarithm. F3: hypothesis (i) in the last part of Theorem 2.1. F4: which measure in Corollary 3.2. F5: the exact interval theorem is used in Theorem Q as a crude bound. F6: three cosmetic points. F7: credits (Bernstein and Walsh; Yomdin; Friedland and Yomdin; Carnicer, Mainar and Peña). Nothing was changed in a proof apart from these additions.

**A numerical remark in Section 4.4 (entered 31 December 2026, 14:51 PT).** The text says that for s = S|hull E|/m ≤ 2 the inequality (UB) failed in the tests only in the case (A) of 4.1. One run, m = 40 and s = 2, ended after the text was finished. In it (UB) fails also for two atoms with random zeros and SL/m = 2.55, with the quotient 1.72 for both λ. So the sentence is right for SL/m ≤ 2, not for S|hull E|/m ≤ 2. The other values of this run are (UB′) .846, (IR) −.363, (IR-2) −.039, in line with the text. (UB) is only a proposed inequality, which the same section shows to be false in general; no proof uses Section 4.

## What this means for N129

No new class of lists is settled: small spread was known without a factor (Theorem S). New are the capacity in place of the measure, which covers sets of measure 0; a way to close gaps for lists that are not symmetric; and the relation between the range of S|I| and the zero count in discs. The range κm < S|I| < Km stays open for general lists. For larger spread the addendum says what would be sufficient.

*Names in the text.* [C] is `../turan-measurable-all-ratios/constructor_C.md`; [C2], [C3], [C4] are `constructor_C2b.md`, `constructor_C3.md`, `constructor_C4.md` in `../turan-constant-four-C2`, `-C3`, `-C4`; [P] is `../turan-constant-four-P/constructor_P.md`; [P2] is `../turan-constant-four-T/constructor_T.md`. `code_constructor/`, `code_audit/`, `code_integration/`: programs, no part of a proof.

## Sheet and paper

Sheet N129: Section 3.3 (theorem on the capacity), Section 3.4 (the addendum), Section 3.5 (short proof, table, statement (5)). No paper yet. The text does not fit into the draft of Section 12 of `paper/turan-measurable-progressions`, because it uses the tools of Sections 2, 4 and 5 of `paper/turan-canonical-mean`; there the theorem on the capacity could be a short addition to Section 5 in a later version.

## Recorded

30 December 2026, 12:08 PT. This folder was published in commit 9d58c9e2c (12:03 PT). Entered: `problems.yaml` (N129), `catalog/openness/E1_uncertainty.md` (P004-Q5), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. N129 stays **partial**, literature status STILL OPEN; no count changed.
