Curated by Paata Ivanisvili

# AUDIT — target `bergman-angular-mass-2` (N062; 21–22 December 2026, PT)

The question (Marshall–Smith 1999; Nazarov–Sodin 2004, Section 1): does ∫_{f⁻¹(S)}|f|dA ≥ κ(α)∫_𝔻|f|dA hold for every sector S of opening α and every analytic f in the unit disc with f(0) = 0, without univalence? **Answer: yes, for every α.** The first pass (`targets/bergman-angular-mass/AUDIT.md`) had this only for sectors of half-angle above 83.70°.

## Files
| File | md5 | Time |
|---|---|---|
| `constructor_A.md` (audited version) | 98323cd9d5dea122d06702be29531e0d | 21:23 PT, 21 Dec |
| `constructor_A.md` (with Section 14, errata) | c626b9304a56593724f6d386258a52b4 | 00:19 PT, 22 Dec |
| `constructor_A2.md` (additions, corrected after the audit) | 881eda470691f54600fbd6818f74dd96 | 22:47 PT, 21 Dec |
| `blind_statements_A.md` (its reference for Krushkal is wrong, see E5) | 6f3feaf7061566018c356f67e867fce4 | 21:15 PT, 21 Dec |
| `blind_reconstruction_A.md` | 435de9d77d2e1f5eb9f029ea15719d59 | 22:30 PT, 21 Dec |
| `audit_hostile_A.md` | 77f2232136709439400aa71765d3bb84 | 23:46 PT, 21 Dec |

`code_audit_A/`, `code_blind_A/`: evidence only.

## Verdict (22 December 2026, 00:14 PT): VERIFIED
- **Blind reconstruction A, level 1 (22:30 PT, 21 Dec): VALID**, all claims (Theorems 1, 2(a), 2(b), Corollary 3), from the statements alone, with complete own proofs. The step that excludes the escape of mass to the circle is different: a local inequality with an error term, averaged over all hyperbolic discs, in place of the count of bad boxes; subordination in place of Kolmogorov's inequality; other functions in (b), 1 − ((1+rz)/(1−rz))^α. It answers "yes" to the question whether Theorem 1 settles the sheet.
- **Hostile audit A (23:46 PT, 21 Dec): VALID**, all claims, equality in (b) included; VALID WITH FIXES for the sections on credits, literature and sheet text (seven fixes). A second proof of Lemma 1(i). No counterexample: explicit families, optimized polynomials up to degree 64, functions with infinitely many separated scales; the threshold of Theorem 2 is visible for p = 2 and for β = −1/2.
- **Third reading** (at the recording; the recorder is the hostile auditor, who opened the blind reconstruction only after the audit was final): the complete blind reconstruction read line by line, no gap, same statements. The proof on the sheet is a third variant (the average is taken over the affine maps of the half-plane, where it is an exact change of variables, as in the draft of the paper). It was checked line by line by the recorder and by both auditors of the paper.

## Fixes (all applied: Section 14 of `constructor_A.md`, E1–E7, and the sheet)
E1 credit for Theorem 2(b), p ≥ 1. E2 known cases of Theorem 2(a), open questions of the literature that it answers. E3 a hypothesis in the short proof. E4 class of functions in the weighted inequality. E5 references for the theorem on extremal dilatations (Hamilton; Krushkal, Siberian Math. J. 10 (1969), for constant modulus). E6 the printed text of Marshall and Smith has κ = k·f̄/|f|. E7 notation.
**Complement 1** (stronger Corollary 3: the essential range of κ contains the circle {|w| = ‖κ‖_∞}) has two independent proofs, by the hostile auditor (`audit_hostile_A.md`, Section 5) and by the second auditor of the paper, who had not seen that report; it is on the sheet. **Complement 2** (δ(ε) ≤ 24ε² for ε ≤ 1/8) is due to the second auditor of the paper and was checked by the recorder; the first auditor has an independent proof of the order ε².

## What is known and what is new
Known: the inequality for univalent f (Marshall–Smith; with weights and powers Ramos Fernández and Pérez-González for p ≤ 1, β ≥ 0 and for p ≥ 1, β > 2p−1); some angle below π/2 for all f if p = 1 (Marshall–Smith for β = 0; Pérez-González and Ramos Fernández 2006 for β > −1); functions with |f′(0)| ≥ c‖f‖; the failure in Theorem 2(b) for p ≥ 1 (Pérez-González and Ramos Fernández 2004, without details);
the equivalence of Theorem 1 with the conjecture of Ortel and Smith (Marshall–Smith, sketch). The tools are classical.
**Corrected on 22 December 2026, 17:03 PT (see the last section): Theorem 1 for integrable f, Theorem 2 and the conjecture of Ortel and Smith were proved before us by A. Vázquez Velasco.** The verdict of 00:14 PT was: new as far as we can tell (three independent searches): Theorem 1, Theorem 2(a) outside these cases, Corollary 3. The question was stated as open in 1999, 2004, 2007, 2009 and 2011.

## What stays open
Nothing in the question. No explicit lower bound for δ(ε) if ε ≤ 83.69°, no order of the best constant as ε → 0, no other domains.
**Not recorded, unchecked:** δ(ε) ≥ cε^37 for 0 < ε ≤ 1 with an absolute constant c > 0, by a second proof of Theorem 1 (first auditor of the paper, `paper/bergman-angular-mass-sectors/code_audit1/optional_b.diff`). The recorder read this proof once, line by line, and found no error; there was no independent check, and none is planned (explicit exponents are not a goal here).

## Paper
`paper/bergman-angular-mass-sectors` (version 1.1 of 22 December 2026, 02:04 PT, 9 pages; final, both paper audits: ACCEPT WITH FIXES, all fixes applied). It contains complete proofs of Theorems 1 and 2 and of Corollary 3 in the strong form (Complement 1), Complement 2, the inequality in the half-plane ("if and only if") and Theorem 2(a) for functions of infinite norm. `STATUS.md` there says who proved and who checked each addition.

## Outdated sentences in an earlier paper
`paper/bergman-angular-mass/main.tex` (md5 d374b9de67ecdb06faa28a6a0439b1d4): line 48 (abstract: "the question remains open for every ε ≤ 83.69°", "do not decide whether δ(ε) vanishes"), line 159 (state of the literature), line 340 ("The Question remains open for ε ≤ ε_C"), lines 354–358 (the half-plane problem: its answer is yes, by Theorem 1 and Proposition (b) there; "A positive answer would not obviously suffice for the Question"), and the comments on the numerical experiments that call the question undecided.
Its explicit constants for wide sectors are not contained in the new result. These sentences were corrected in version 1.1 of that paper (22 December 2026, 01:34 PT; its `REVISIONS.md`).

Recorded on the sheet N062 (solved) at 00:14 PT, 22 December 2026.

## An earlier proof in the literature (note of 22 December 2026, 17:03 PT)
A. Vázquez Velasco, public repository https://github.com/aadrianvv/kiwi-math-slopdrop, not refereed, automated assistance disclosed by the author:
1. *The Ortel–Smith angular mass conjecture for the Bergman space*, 18 December 2026, 05:47:15 PT, commit 28440f42b0;
2. *The sharp angular threshold in every power-weighted Bergman space*, 18 December 2026, 05:48:09 PT, commit c87e2f54e3.

Found by `catalog/recheck/sweep5_B.md`, Section 3.1. Two readers read both texts completely, independently of each other: no gap (`catalog/recheck/deep_check_N062_A.md`, `catalog/recheck/deep_check_N062_B.md`). Our proof is of 21 December 2026, 21:23 PT. **The priority is his, also for the conjecture of Ortel and Smith.** The checks of our proof are not affected.

| Statement of this target | In his texts? |
|---|---|
| Theorem 1, f integrable | yes, text 1, (1) |
| Theorem 1, infinite norm | no (a short supplement) |
| Theorem 2(a), all p > 0, β > −1, the condition p(2−2ε/π) < 2+β | yes, text 2, (1) and (2) |
| Theorem 2(b), failure otherwise, also at equality, for univalent functions that are holomorphic across the circle | yes, text 2, Section 3, with the functions −z(1−rz)^{−(2+β)/p} |
| Corollary 3, the arguments of κ are dense (conjecture of Ortel and Smith) | yes, text 1, Section 1, by the equivalence of Marshall and Smith |
| Complement 1: the essential range contains the circle {\|w\| = ‖κ‖_∞} | no |
| Complement 2: δ(ε) ≤ 24ε² for ε ≤ 1/8 | no |
| Paper: half-plane, Theorem 2(a) for infinite norm | no |
| First pass (9 December 2026): explicit constants for ε > 83.70° | no |

*Comparison.* The plan is the same: a power of −f has positive real part if f omits the sector; normal families; a sum over all scales near the circle; normal families at the end. The details are different: he uses Harnack's inequality, harmonic measure and dyadic rows of boxes; `constructor_A.md` uses Kolmogorov's inequality and a count of bad boxes; the proof on the sheet uses subordination and an average over the affine maps of a half-plane. Our searches of 21 December (`constructor_A.md`, Section 11) had not found his texts.

Recorded on the sheet N062 as solved in the literature at 17:03 PT, 22 December 2026.
