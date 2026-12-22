Curated by Paata Ivanisvili

# AUDIT — target `separated-bumps` (N020, N021; 21–22 December 2026, PT)

**Questions.** F. Nazarov, A. Reznikov, A. Volberg, arXiv:1306.2653v4. N020 (Section 1.2): if Φ is convex and increasing with ∫^∞dt/Φ(t) < ∞, do the two one-sided conditions sup ‖u‖_{Φ,Q}⟨v⟩_Q < ∞ and sup ⟨u⟩_Q‖v‖_{Φ,Q} < ∞ imply ‖T(fu)‖_{L²(v)} ≤ C‖f‖_{L²(u)} for every Calderón–Zygmund operator T? N021 (Section 3): can the restriction ∫^∞ε(t)dt/t < ∞ in their Theorem 3.1 be removed?

## Verdict (22 December 2026, 00:02 PT): VERIFIED — both problems are solved, the answers are yes
Both checks have passed. Final form of the result (sheet N020, Theorem): for 1 < p < ∞ and convex Φ_1, Φ_2 with ∫^∞(t/Φ_1)^{p−1}dt/t < ∞ and ∫^∞(t/Φ_2)^{p′−1}dt/t < ∞, the two separated conditions give the strong type (p,p) bound for every Calderón–Zygmund operator (Theorems 1 and 2 of `constructor_A.md`), and the second condition alone gives the weak type (p,p) bound (Theorem 3).

**Whose theorem it is.** The theorem and the first proof belong to Y. Zhou, arXiv:2610.35949v2 (8 November 2026, unrefereed). Complete proof there: p = 2, doubling Φ with Φ(t)/(t log t) increasing for large t (Theorem 2.5, Remark 7.2). Stated and outlined there: all Φ, all p (Section 8). Not there: a weak type statement.

## Files
| File | md5 | Remark |
|---|---|---|
| `constructor_A.md` | 921c8fd713edf7754d0ffd481501bc64 (audited); f17cf494e10df373e8ad7779308276c4 (now) | since the audit only Section 15, "Errata after the audit", was added |
| `blind_statements_A.md` | 4e00fd225c99c499cb1ab2647706c7f2 | statements given to the blind reconstruction (Theorems 1–3) |
| `audit_hostile_A.md` | becdc742b25967b380d0f49ee967856a | 23:44 PT, 21 December |
| `blind_reconstruction_A.md` | cb220607b2a994f38af3f341a006fb3d | 23:13 PT, 21 December |

`code_A/`, `code_audit_A/`, `code_blind_A/` are numerical evidence and are not used in any proof.

## Checks
- **Hostile audit A** (21:46–23:44 PT). Theorems 1, 2, 3 VALID, every lemma VALID; five fixes, all of them credits, references and wording. It contains also the second check of Zhou's preprint (Section 5: complete proof VALID, with two small repairs; outline correct but not a complete proof) and an analysis of the older arguments (Section 3).
- **Blind reconstruction A** (level 1, from the statements only; 21:47–23:13 PT). Theorems 1, 2, 3 VALID with own complete proofs, no correction of the statements. The proof is different and shorter: principal cubes, decomposition by the size of ⟨u⟩_Q^{p−1}⟨v⟩_Q, and a "no return" lemma, instead of a good-λ inequality with a concave potential.
- **Third reading** by the recorder, who is the author of the hostile audit and had not seen the blind reconstruction before (23:44 PT 21 December – 00:02 PT 22 December): Facts 1 and 2, Lemmas A, B, C, Propositions 1 and 2 and Sections 3 and 4 of the blind reconstruction read line by line, no gap. The proof on the sheet N020 combines both: the ratio κ_Q with its superadditivity and the packing estimate from the constructor's report, the decomposition and the "no return" lemma from the blind reconstruction. With the superadditive ratio the lemma becomes shorter. The combined proof was written out and checked line by line.

## What was checked twice and what once
| Statement | Checks |
|---|---|
| Sheet N020, Theorem (a), (b) | two independent proofs, third reading |
| Sheet N020: no return for the ratio κ_Q (Step 5) | proof of the blind reconstruction, applied to the constructor's κ_Q; written by the recorder |
| Zhou's Theorem 2.5 and Remark 7.2 | two readers |
| Sheet N021: exact answer | consequence of the theorem; both reports |
| Sheet N021: for t log t(log log t)^{1+σ}, 0 < σ ≤ 1, the hypotheses of Theorem 3.1 cannot be satisfied | **one check** (recorder; five lines, Cauchy–Schwarz) |
| Condition ∫^∞dt/Φ < ∞ cannot be weakened | Treil–Volberg, Section 9; own example in the blind reconstruction, 5.2 |
| `audit_hostile_A.md`: Proposition A (packing alone loses a logarithm), example 5.4 (a doubling regular bump Φ that is not covered by Zhou's class, not even through a smaller function) | **one check**; not on the sheets |

## Fixes
F1–F5 of `audit_hostile_A.md`, Section 1: applied on the sheets and listed as errata in Section 15 of `constructor_A.md`.

## Known and new
- Known: log bumps and loglog bumps with a large exponent (Cruz-Uribe–Reznikov–Volberg 2014); separated entropy bumps with the square of the penalty (Treil–Volberg 2016); bounds with an additional penalty (Lacey 2016, Lacey–Spencer 2015, K. Li 2017, Rahm–Spencer 2018, Lerner 2022); the source under its ε-condition. The theorem for p = 2 and a class of doubling Φ: Zhou 2026, with the first power of the entropy penalty.
- New as far as we can tell: the first complete proof for all Φ and all 1 < p < ∞; the weak type bound from one condition for all Φ; the short proof.
- False: K. Li's strengthening of the conjecture (Wu, arXiv:2612.24322, 15 December 2026, unrefereed).

## What stays open
Nothing in N020 and N021. Related: (i) bumps ‖u^{1/p′}‖_{A,Q} with a Young function A for which A(t^{1/p′}) is not equivalent to a convex function (Conjectures 1 and 2 of Cruz-Uribe–Reznikov–Volberg in full generality); (ii) the best dependence of the constants on Φ.

## Outdated sentences elsewhere (not changed)
- `problems/N018-*/problem.tex`: lines 72–73 ("open in the refereed literature; an unrefereed 2026 preprint claims a proof for a class of Φ").
- `problems/N022-*/problem.tex`: line 79 ("The claimed proof …", "If that claim is right …"), line 110 ("Nothing is claimed about the one-sided bump conjecture itself").
- `paper/bellman-bump/main.tex`: line 57 (last three sentences: "The conjecture is open in the refereed literature …", "we have not checked it"); lines 113 and 575 are correct, but could refer to the result.
- `paper/mini-observations/main.tex`: lines 232–240 ("It is open in the refereed literature …", "we have not checked it").
- Generated or older lists: `OPEN_STATUS.md`, `REPORT.md` (line 189), `README.md`, `catalog/papers/P087.md` (P087-Q1, Q2: assessments of 6 December).

## Extension, NOT YET VERIFIED (22 December 2026, 00:25 PT)
`constructor_A2.md` (md5 30f3b097226ca25be29c3d98ad9ca34f), statements for a blind reconstruction in `blind_statements_A2.md` (md5 0002c6036851663700709e9e8c68ca33). It claims: (1) the theorem for every nondecreasing function Φ with the same integral condition, hence Conjectures 1 and 2 of Cruz-Uribe–Reznikov–Volberg for all Young functions (point (i) above); (2) constants that are linear in the integral, and this is optimal (point (ii) above); (3) separated entropy bumps with the first power of the penalty for all 1 < p < ∞; (4) Lerner's conjecture (6.4) on bumps that depend on the averages. All of this follows from one principle for sparse sums, whose new part is an entropy estimate (Lemma 3 there). **Read only by its author, who is the recorder.** It is not on the sheets and not in the index. It needs a hostile audit and a blind reconstruction.

The paper draft `paper/separated-bumps/main.tex` contains this extension with complete proofs, and in its Section 6 the verified proof for Young functions. See its STATUS.md.

## Recorded
Sheets N020 and N021 (solved), 22 December 2026, 00:02 PT. A paper is in preparation: `paper/separated-bumps/`.
