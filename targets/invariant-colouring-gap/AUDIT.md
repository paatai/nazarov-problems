Curated by Paata Ivanisvili

# AUDIT — target `invariant-colouring-gap` (N194; fourteenth pass, fixed target)

Origin: `targets/FOURTEENTH_PASS_BRIEF.md` (question of Lyons and Schramm; Lyons–Nazarov, arXiv:0911.0092, Section 5).

## Constructor A (bc-bb55455f; delivered 13:31 PT, credits corrected 13:36 PT)
`constructor_A.md` md5 a144020b93d47bd3399a3f94dfc3d1d9, 671 lines (version 1: 3d93acda…; only credits and literature changed); `code_A/` (evidence only).

**STATUS: PROVED** (constructor), complete negative answer in a strong form.

**Theorems.** 1: F_2 with sixteen generators, χ = 3, χ_inv = 4. 2: on F_2 the pairs (χ, χ_inv) of finite symmetric generating sets are exactly (2, 2) and all (k, K) with
3 ≤ k ≤ K. 3: the same for all finitely generated groups that map onto F_2; bounded χ and unbounded χ_inv for all groups that contain F_2. 4: an infinite generating set of
F_2 with χ = 3 that is a set of measurable recurrence (Bergelson–McCutcheon, Question 4.3 C). 5: periodic colourings (Problem 4.9 of arXiv:2411.01951). 6: all
finitely generated non-amenable groups, with finitely many orbits. A: F_N × ℤ^n, χ_inv = 2^n. B: ⟨a, b | a^5 = b^m⟩, χ = 3, χ_inv = 5.

**Launched 13:38 PT:** hostile audit A (bc-517a3cb9), blind A at level 1 (bc-282ee91a; claims C1–C8 in `blind_statements_A.md`), both due 14:50 PT.

## Hostile audit A (bc-517a3cb9; delivered 14:04 PT): VALID WITH FIXES
`audit_hostile_A.md` md5 26ba460144ea0a05355dc90b5b1a5222, 170 lines; `code_audit_A/`. No fatal error and no gap: Theorems 1–6, A, B and Propositions 7–9 are valid. F1: all groups
are countable (one sentence). F2: Question 10.5 of Aldous and Lyons is already negative for c = χ = 3 by Ferudun's preprint; new is every c ≥ 3; the planar case c = 4 is not
touched. F3: conventions of Bergelson and McCutcheon (T_1 need not be the identity); their Question 4.3 C is answered. F4: Theorem 6, Steps 1–2 are the "paradoxical subshift" of
Barbieri, Sablik and Salo (arXiv:2104.05141). F5, F6: wording of the sheet text. F7, F8: cosmetic. The auditor checked Ferudun's proof line by line and found it correct.
Independent programs test the colourings on about 2.3 million edges.

## Blind reconstruction A, level 1 (bc-282ee91a; delivered 14:05 PT): VALID
`blind_reconstruction_A.md` md5 525de235c691cd5226da669b10de077e, 372 lines; `code_blind_A/` (evidence only). C1–C7 proved with own proofs, C8 (literature) confirmed with two citations
to add (both are on the sheet). No correction to the statements. Same principle for the lower bounds (a pigeonhole argument along a line, Poincaré recurrence for the infinite set) and
the tree of cosets for the upper bounds; own arguments for the rigid decoration (C5), the encoding of a 2-to-1 map by 3-colourings (C6) and the finite pictures (C7).

## Verdict (coordinator, 2026-12-21 14:20 PT): VERIFIED
Both checks passed on the constructor's file (md5 a144020b…). Recorded on the N194 sheet with the audit's patch, which contains the fixes F1–F6. The answer to the question of Lyons and Schramm
is negative. The first negative answer (one group with torsion, χ = 3, χ_inv = 4) is due to Ferudun's unrefereed preprint; the result here is independent of it and stronger, and the sheet says so.
F7 and F8 concern only wording and script labels in the constructor's file, which stays as delivered.

## Blind reconstruction B, level 1, for the statements added to the paper (bc-46bf8aa4; 15:58 PT)
**VALID, with own complete proofs.** Precisions: Aut(G) = Γ and exactly K colours; the invariance of the algebra must stay in the statement on paradoxical rules. The second hostile audit is still running (16:05 PT); nothing is added to the paper before it ends.

## Hostile audit B, for the statements added to the paper (bc-c14fa449; 16:10 PT; `audit_hostile_B.md`)
**VALID:** the proposition on periodic colourings of Cayley graphs and the corollary on paradoxical rules (question of Simon and Tomkowicz), with one convention made explicit (the action is free outside a null set). One proposed open question had a short answer and was replaced.
A further observation of the auditor (F_2 itself works for 3 ≤ k ≤ K, `code_audit_B/insertion1_F2.tex`) has one check only and is not used.

## Coordinator's verdict (16:22 PT)
**VERIFIED** (hostile audit B and blind reconstruction B). Both statements are in the final version of `paper/invariant-colouring-gap` (Proposition 6.1 and Corollary 9.3); the sheet of N194 mentions them and credits Simon and Tomkowicz.

## Status of N194 since 22 December 2026 (02:12 PT)
N194 is recorded as **solved in the literature** (preprint): A. Ferudun, version 1.0 of 12 October 2026, Theorem 1. A second reader has read the complete proof line by line, independently of hostile audit A: no gap, and the example answers the printed question completely (`catalog/recheck/deep_check_N194_B.md`).
The verdicts above are unchanged. The theorems of this target stay on the sheet as a stronger result of this project (new as far as we can tell); they no longer count as the solution of N194. The paper needs no change: it already gives the first negative answer to Ferudun.
