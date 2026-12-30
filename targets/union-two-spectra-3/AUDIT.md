Curated by Paata Ivanisvili

# AUDIT: target `union-two-spectra-3` (problem N132; 29 December 2026, PT)

**Subject.** Nazarov (1993, Section 3.4) asks whether the constant C(E,Λ) in Zygmund's inequality can be bounded in terms of μ(E) if Λ = Λ_1∪Λ_2 and R(Λ_1), R(Λ_2) ≤ R. Known before: yes for μ(E) > 1/2 and for several special classes. Let M(k) be the number of representations k = a−b, a∈Λ_1, b∈Λ_2.

## Verdict (29 December 2026, 20:15 PT): VERIFIED (hostile audit and blind reconstruction passed)
The question itself stays **open for general pairs and μ(E) ≤ 1/2**; the status of N132 stays partial.

| Claim (numbers of `constructor_A.md`) | Hostile audit A | Blind reconstruction (level 1) |
|---|---|---|
| Theorem 1: bound for all E of positive measure if the k < 0 with M(k) > R lie in at most D dyadic intervals; version for J sets; cases (a)–(e) | VALID | S1 PROVED (other proof) |
| Theorem 2: bound for μ(E) > 1/3 **if min{M(k),M(−k)} ≤ R for all k ≥ 1** | VALID | S2 PROVED |
| Proposition 3 (two moments, all pairs) | VALID | S3 PROVED (error linear in ε) |
| Propositions 4, 5 (structure of bad families) | VALID | S4, S10 PROVED |
| Lemma A | VALID, but its hypothesis is false for every R | S5 PROVED, void by S6(a) |
| Proposition B (a), (b) | VALID (exact integers, p ≤ 71 all pairs, p = 173, 251 block by block) | S6 PROVED (shorter proof, 1/32) |
| Propositions C, D | VALID | S7, S8 PROVED |
| Lemma E (equivalent form) | VALID | S9 PROVED |
| Proposed sheet text, Section 6 items 1, 2 | VALID WITH FIXES (W1–W3) | – |

**A misreading to avoid.** The threshold 1/3 is not a statement about all pairs. For general pairs Proposition 3 gives only μ(E) ≤ 1/3+(8/9)Re∫g²+o(1), and |∫g²| can be as large as 1/4+o(1). The last sentence of the blind reconstruction ("all μ(E) ≤ 1/3 … is not proved or refuted here") does not say that (1/3,1/2] is settled for all pairs. The sheet and the paper state the range separately for each class of pairs.

## Files
| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | bb04d89b0716c67e99ab6e51ac805822 | audited text |
| `blind_statements_A.md` | fb841a0b6d3aabe6e3aaf0de13077716 | statements given to the blind reader (same as `n132_blind_statements.md`) |
| `audit_hostile_A.md` | 60408244d5793c13407d99ee465a5939 | hostile audit (`n132_audit_hostile_A.md`), finished 20:14 PT; programs `code_audit_A/` |
| `blind_reconstruction_A.md` | e65ebb6050fb643c8104aaab32da276a | blind reconstruction, level 1, finished 19:30 PT |

## Fixes of the hostile audit and where they were carried out
| Fix | Carried out |
|---|---|
| W1: "the count cannot follow from the arithmetic of the pair alone" claims too much | sheet, item (xix): only the statement "all \|ĝ(r)\| small ⟹ ‖g‖ small" is false, "other arithmetic statements are not excluded"; the paper does not use the old sentence |
| W2: conclusion about χ_E drawn from multipliers Φ | sheet, item (xix): only multipliers with values in [0,1]; paper: Theorem 8.1 for multipliers, Proposition 8.3 for indicator functions with its own proof |
| W3: "nonzero" differences in the case δL ≤ \|k\| ≤ L | sheet, item (xvi)(c); paper, Corollary 1.2(c) |
| C1: Lemma A has a false hypothesis | left out of sheet and paper |
| C2: disjoint sets Λ^{(j)} | "disjoint union" in sheet and paper |
| C3: fewer than D intervals | paper, proof of Lemma 4.2 (W = 1 if there are no negative frequencies) |
| C4, C5 | wording of the sheet ("What remains open") and of the paper (Sections 1.5, 6) |
| C6: Lemma P instead of P1, Theorem 1.7 | paper, Lemma 2.2, used for all results |

## Deviations of the paper from the audited text
1. **Reduction (Lemma 2.2):** proof of the blind reader (jump of a dimension function), shorter than Steps 1–3 of `zygmund-union-large-sets`, Section 2.2. The two proofs are independent of each other.
2. **Lemma J** is Lemmas 4.1 and 4.2, with quantifiers in place of sequences. The blind reader's Theorem U is a third version of this step (Fejér kernels continued into the disc, a bound for μ{|h| ≤ κ}).
3. **Proposition B:** proof of the blind reader. The multiplier in (b) comes from the function g of (a). The pair is separated (every a > every b), so Theorem 1 applies to it; this is said in Remark 8.2 and on the sheet.
4. **Proposition C:** the argument with the two smallest elements (blind reader), without the condition |V_i| = |U_i| = |K|^{1/2}.
5. **Lemma E:** (P) only for m ≤ 1/2; this is enough.
6. **Not in the paper:** Lemma A; Proposition D (proved, not used); the explicit bound for separated spectra in 2.3 of the audit (no work on constants).

## Statements that have not passed two checks
Proposition 8.3 (indicator functions), Remark 8.2 and the stronger form of Proposition 8.4 were written by the auditor or the integrator. They are marked in `paper/zygmund-union-few-scales/STATUS.md` for the paper audit. **Note of 29 December 2026, 21:46 PT:** both paper auditors have checked them since. The last sentence of Remark 8.2 was false as printed in the draft (an assumption on the mean value and the norm was missing); it is corrected in version 1.1. The rest is valid. The sheet uses only the remark that the pairs in (xix) can be chosen separated, which can be read off from the construction.

## Independence
The integrator is the hostile auditor A. The integration brief asks for a third reader who took no part in the checks. So the paper has at this moment two independent readers (audit A, blind reconstruction), not three. Two independent paper audits are needed before it is called final. **Note of 29 December 2026, 21:46 PT:** both have been made (ACCEPT WITH FIXES, all fixes applied); the paper is final. All checks were made by automated readers.

## Known and new
Known: the count of bad directions by Hilbert–Schmidt norms and the expansion step (Nazarov 1993); Jensen's inequality for semibounded spectra, theorem on two constants, Fejér kernel; the parabola as a B_2-set (Erdős, Turán). Closest older result: J. J. F. Fournier, J. Math. Anal. Appl. 42 (1973), 255–270, Theorem 6 (Hadamard gaps, the first frequencies are excluded in dependence on E; read in a scan with gaps). K. E. Hare, Colloq. Math. 56 (1988): the constants depend on the set E itself.
New as far as we can tell: Theorems 1 and 2, also for Λ_1 ⊂ ℕ, Λ_2 ⊂ −ℕ; Propositions 3–5; Propositions B and C.

## Where it is published
Sheet N132, items (xvi)–(xix) and "What remains open"; `paper/zygmund-union-few-scales` (version 1.1, 15 pages, final, two independent paper audits, commit f7dabc9fd; at the time of this record a draft of 14 pages).
