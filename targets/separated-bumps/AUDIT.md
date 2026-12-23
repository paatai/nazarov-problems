Curated by Paata Ivanisvili

# AUDIT — target `separated-bumps` (N020, N021; 21–22 December 2026, PT)

**Questions.** F. Nazarov, A. Reznikov, A. Volberg, arXiv:1306.2653v4. N020 (Section 1.2): if Φ is convex and increasing with ∫^∞dt/Φ(t) < ∞, do the two one-sided conditions sup ‖u‖_{Φ,Q}⟨v⟩_Q < ∞ and sup ⟨u⟩_Q‖v‖_{Φ,Q} < ∞ imply ‖T(fu)‖_{L²(v)} ≤ C‖f‖_{L²(u)} for every Calderón–Zygmund operator T? N021 (Section 3): can the restriction ∫^∞ε(t)dt/t < ∞ in their Theorem 3.1 be removed?

> **CORRECTION (22 December 2026, 01:00 PT).** The first version of this file said that the first complete proof for all Φ and all p is ours. This is wrong. M. Pavlov, *Entropy Packing and the Separated Orlicz Bump Conjecture* (Zenodo, version 1.0, public since 20 December 2026, unrefereed, DOI 10.5281/zenodo.25449018), Theorem 1.1, proves it for all Young functions and all 1 < p < ∞, one day before `constructor_A.md` was finished. His proof was read line by line by two independent readers, no gap: `catalog/recheck/deep_check_N020_N021_A.md` and `deep_check_N020_N021_B.md` (01:39 PT). So N020 and N021 are SOLVED (preprint) in the literature. The mathematics below is not affected; the credit is corrected. Cause: the literature searches of the first check and of the hostile audit did not cover Zenodo. The same wrong statement stands in `audit_hostile_A.md` (Sections 0, 5.3 and 9); that report is final and was not edited.

## Verdict (22 December 2026, 00:02 PT): VERIFIED — the answers to both questions are yes
Both checks have passed. Final form of the result (sheet N020, Theorem): for 1 < p < ∞ and convex Φ_1, Φ_2 with ∫^∞(t/Φ_1)^{p−1}dt/t < ∞ and ∫^∞(t/Φ_2)^{p′−1}dt/t < ∞, the two separated conditions give the strong type (p,p) bound for every Calderón–Zygmund operator (Theorems 1 and 2 of `constructor_A.md`), and the second condition alone gives the weak type (p,p) bound (Theorem 3).

**Whose theorem it is.** The first complete proof is due to M. Pavlov (20 December 2026, see above). The theorem for a class of doubling Φ, p = 2, and an outline of the general case are due to Y. Zhou, arXiv:2610.35949v2 (8 November 2026, unrefereed). Complete proof there: p = 2, doubling Φ with Φ(t)/(t log t) increasing for large t (Theorem 2.5, Remark 7.2). Stated and outlined there: all Φ, all p (Section 8). Not there: a weak type statement.

## Files
| File | md5 | Remark |
|---|---|---|
| `constructor_A.md` | 921c8fd713edf7754d0ffd481501bc64 (audited); c1b95b68a908ce6ef1d558b813627d87 (now) | since the audit only Section 15, "Errata after the audit", was added |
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
- All Young functions, all 1 < p < ∞, strong type: Pavlov, 20 December 2026.
- New as far as we can tell: the short proof. The weak type bound from one condition for all Φ is not stated in these preprints, but it also follows from Pavlov's Theorem 1.2 and Theorem 1.8 of Lacey–Sawyer–Uriarte-Tuero (`audit_hostile_A2.md`, C1).
- False: K. Li's strengthening of the conjecture (Wu, arXiv:2612.24322, 15 December 2026, unrefereed).

## What stays open
Nothing in N020 and N021. The bumps ‖u^{1/p′}‖_{A,Q} with a general Young function A (Conjecture 1 of Cruz-Uribe–Reznikov–Volberg in full generality) are also settled by Pavlov's theorem.

## Sentences elsewhere that called the conjecture open
Corrected since (22 December 2026): the sheets N018 and N022, `paper/bellman-bump/main.tex`, `paper/mini-observations/main.tex`. Generated or older lists (`OPEN_STATUS.md`, `REPORT.md`, `README.md`, `catalog/papers/P087.md` with assessments of 6 December) are updated by scripts or are records of their date.

## Extension (part A2): VERIFIED (22 December 2026, 03:40 PT)
**Files.** `constructor_A2.md` (audited version md5 3ee03e490d83e73cba629ecc74571124; now with "Errata after the audit", see Section 7 there), `audit_hostile_A2.md` (md5 eb867d221bfc1d348ba49fdeabc42bbf, 02:13 PT), `blind_statements_A2.md` (md5 0002c6036851663700709e9e8c68ca33), `blind_reconstruction_A2.md` (version used for the record: md5 05b8a177eacf126d21d3723af6f7ac2f, 03:29 PT; final version: md5 95b6c78dd4f3f0604cd42ac8063ae113, 04:12 PT, the same proofs of the claims, with additions in Sections 1.1 and 8–11). `code_A2/`, `code_audit_A2/`, `code_blind_A2/`: numerical evidence only.

| Claim | Hostile audit A2 | Blind reconstruction A2 (level 1) | Credit |
|---|---|---|---|
| Theorem A: strong and weak type for every nondecreasing Φ with the integral condition; constants linear in the integrals | VALID (conventions M1, M2) | VALID, no correction | strong type and linear constant for Young functions: Pavlov (priority, also for the idea of the entropy); weak type for Young functions: follows from his Theorem 1.2; other Φ: new in form |
| Corollary A′: Conjectures 1 and 2 of Cruz-Uribe–Reznikov–Volberg for all Young functions | VALID | VALID, no correction | Conjecture 1: Pavlov; Conjecture 2: follows from his Theorem 1.2 |
| Theorem B: separated entropy bumps, first power of the penalty, all 1 < p < ∞, strong and weak type | VALID (convention M1) | VALID, no correction | p = 2: Zhou; penalty constant on [1,H], all p: Cen, arXiv:2611.22097, Lemma 2.3; the rest new as far as we can tell |
| Theorem C: bumps that depend on the averages (Lerner's conjecture (6.4)), strong and weak type | VALID; second, shorter proof (R1) | VALID, no correction; again a shorter proof | new as far as we can tell; case α = 0 of Rahm's Conjecture 2.1 |
| Section 4: the factors 1+I_i have the right order | VALID WITH FIXES (M3, M4) | not in the statements; the final version has an own proof for a class of growth functions (its Section 8.2) | example: Treil–Volberg, Section 9; the quantitative form is ours. Also read line by line by both paper auditors: VALID |
| Rahm's conjecture is false for fractional sparse operators of positive order (R2 of the hostile audit) | found there | not in the statements | **the weights are known**: a dyadic version of those of Y. Sawano, S. Sugano and H. Tanaka, J. Math. Anal. Appl. 449 (2017), 456–463 (see also H. Tanaka, RIMS Kôkyûroku 2041 (2017), 134–143, Proposition 2.4), who disproved the Muckenhoupt–Wheeden conjectures for fractional integrals; analogue for Orlicz bumps: Z. He, WRS-P003052 (4 December 2026, unrefereed), who names them. New as far as we can tell: the conclusion about Rahm's conjecture. Three independent checks: recorder, both paper auditors |

*The two proofs are different.* Constructor: principal cubes, classes by the size of ⟨u⟩_Q^{p−1}⟨v⟩_Q, labels, an entropy bound for the Carleson constant of the crossing cubes. Blind reconstruction: groups by the running maximum of the averages, generations inside a group, and a bound for the number of jumps of the proportion of one level of u (Jensen's inequality for −log of the proportion). Both give the same linear dependence on the integrals.

*Third reading.* The recorder is the author of `constructor_A2.md`; he is not a check of that file. He read the hostile audit and the blind reconstruction completely and recomputed the latter line by line: 1.2–1.4, Theorem 2 with (2.1)–(2.5), 3.1–3.5 with Lemma 3 (a)–(c), and the verification of (H) in Sections 4 and 6, Sections 5 and 7. No gap.

The fixes M1–M5 and the credits C1–C6 of the hostile audit are listed in Section 7 of `constructor_A2.md` and are applied on the sheets and in the paper.

Paper: `paper/separated-bumps/main.tex`, version 1.0, FINAL (22 December 2026, 04:43 PT; 15 pages; both paper audits: ACCEPT WITH FIXES, all fixes applied; version 1.1 of 20:32 PT only adds a reference to `paper/bumps-for-measures`), contains the extension with complete proofs and in its Section 6 the verified proof for Young functions. See its STATUS.md and REVISIONS.md. The credit to Sawano, Sugano and Tanaka was missing in the hostile audit A2, in draft 2 and in this file; both paper auditors found it.

## Recorded
Sheets N020 and N021, 22 December 2026, 00:02 PT; credit and status text corrected at 01:00 PT; status SOLVED (preprint) at 01:38 PT; credit of the weak type bound corrected at 03:05 PT; extension (part A2) recorded at 03:40 PT; link to the final paper, credit for the weights of the fractional example and the year of Lerner's remark corrected at 04:45 PT. Paper: `paper/separated-bumps/`, final.
