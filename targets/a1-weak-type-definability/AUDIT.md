Curated by Paata Ivanisvili

# AUDIT — target `a1-weak-type-definability` (N027: the constant C(Q) has no formula of the usual kind; 30 December 2026, PT)

**Question.** F. Nazarov, A. Reznikov, V. Vasyunin, A. Volberg (arXiv:1612.03958, Section 3.2) want to find the Bellman function B_Q of the weighted weak-type problem for dyadic martingale transforms "as it was done in the unweighted case, and then to find the constant we are interested in", C(Q). For B_Q it was proved before that no formula of the usual kind exists (sheet N027, Theorem 11). The third status panel on N027 (`catalog/recheck/panel_N027_A.md`, `_B.md`, `_C.md`) named the corresponding statement for C(Q) as missing.

**Main Theorem.** *Let d = 1 (dyadic intervals; multipliers ±1 or |ε_J| ≤ 1). For every ε > 0 the function Q ↦ C(Q) on (1,1+ε) is not definable in any o-minimal expansion of the real field.* (Sheet, Theorem 12(a).)

**Structure of the proof.** κ = 1−1/Q, δ = κ log₂(1/δ), Λ = log₂(1/δ), T = (6(C(Q)−2Q)/(Qκ²))^{1/2}; P is the value of a limit problem that depends on Λ mod 1 only. (1) liminf (T−Λ−P(Λ)) ≥ 0; (2) limsup (T−Λ−P[π](Λ)) ≤ 0 for every admissible majorant π of the outer datum; (3), (4) two certified numbers; (5) Miller's dichotomy.

## Verdict (20:38 PT)

| Part | Statement | Text | Hostile audit | Blind reconstruction |
|---|---|---|---|---|
| 0 | the outer function h; y ≥ uv+κh; upper comparison | `constructor_E.md` 1; `constructor_S.md` 1, 2 | VALID | PROVED, level 1 |
| 1 | Theorem L (lower bound) | `constructor_E.md` 0–4 | VALID | PROVED, level 1, with another comparison function |
| 2 | Theorem U (upper bound) | `constructor_S.md` 1–8 | VALID WITH FIXES (I1, I2, I4, I6) | PROVED, level 1, with a shorter construction |
| 3 | first number: liminf (T−Λ) ≥ 1.26918 for Λ ≡ log₂(5/4) | `constructor_E.md` 5; `code_E/outgen.cpp`, `certlow.cpp`; final proof: the paper, Section 4, with `lower_outer.cpp`, `lower_inner.cpp` (directed rounding) | VALID; runs repeated; own program with directed rounding: 1.2691876 | PROVED, level 1, with own programs (1.26918; double precision with margins) |
| 4 | second number: limsup (T−Λ) ≤ 1.26915 for Λ ≡ log₂(7/4) | `upper_certificate_E.md`, `VERIFY_S.md`; `code_E/verE.cpp`, `certup.cpp`, `code_A/verify_full_S.cpp`; final proof: the paper, Section 6, with `upper_outer.cpp`, `upper_inner.cpp` (controlled rounding) | VALID WITH FIXES (C1–C5, C7); runs repeated; own strict certificate: 1.2691453. **Later the constructors found gaps in it that the audit had not noticed (X1 to X8 below) and closed them. The final proof is in the paper; two paper audits: accepted with fixes (N1 to N6 below), all carried out, all computations repeated** | tools PROVED, level 1; the number: level 1: NOT DECIDED (own program for the limit problem, no own certificate for the outer function); level 2, with own programs and with a function of his own, found by an iteration that starts from the table of the constructors: PROVED, P(log₂(7/4)) ≤ 1.269143 (double precision, no interval arithmetic). Not reproduced by him, and not needed: the value 1.26914 for the first function of the constructors, see below |
| 4′ | second certificate: ≤ 1.26911 | `upper_certificate_P.md`; `code_P/` | text VALID WITH FIXES (C6), runs not repeated by the auditor | not asked |
| 5 | two phases with different limits ⇒ not definable | `constructor_E.md` 6 | VALID; Miller's theorem compared with the source | PROVED, level 1 |
| **Main Theorem** | 0 to 5 together | | **VALID** (parts of two auditors; then the paper: two auditors) | complete: level 1, for the number in part 4 level 2 |
| extra | sharp form T = Λ+P(Λ)+o(1) (sheet, Theorem 12(b)); not needed for the Main Theorem | `constructor_S.md` 9 | VALID WITH FIXES (I8); in the paper VALID (two auditors) | not done (one proof; read by a second constructor and by three auditors) |

No fatal issue. The two auditors of the working texts did not read each other's report; the auditor of part 2 did not check parts 3 and 4, and the auditor of parts 1, 3, 4, 5 used only the statement of part 2. The two paper auditors worked independently of each other too, and checked all parts. Their reports are `AUDIT_paper_1.md` and `AUDIT_paper_2.md` in the folder of the paper.

**Paper:** Curated by Paata Ivanisvili, *The best constant in the weighted weak-type inequality has no formula*, `paper/a1-weak-type-definability/main.pdf`, version 1.0, 37 pp.; paper final, passed two independent paper audits; the two numbers are computer-assisted. The final programs, their logs and the table `h64.bin` are in `paper/a1-weak-type-definability/certificates/`.

**What the blind reader did not reproduce** (L2.1 of his report). For the first function of the constructors (Φ in `VERIFY_S.md`, before the admixture; it is called F̃ in his input, which left the numbers V(u) open) his program gave 1.26917 in place of 1.26914. He does not need this value, because he certified another function. The integrator's test explains the difference: the program cuts off ρ at 2¹⁰, and so its values are too large, by about 1.4·10⁻⁴ in six tests; this is the safe side; with ρ up to 2²², as in the programs of the constructors, it gives 1.26911 for this function, 1.269144 for the final function Φ, and 1.26901 for the function of the blind reader. Paper audit 1 found with its own program 1.26911, too. Table: `code_integrator/blind_level2/RESULTS.md`.

**Computer-assisted** are only the two numbers. They differ by 3·10⁻⁵ (strict values of the auditor: 4.2·10⁻⁵); computed values without error bounds, from five different programs, are 1.2692 to 1.2694 and 1.2689 to 1.2691; their difference is 3.1·10⁻⁴ in all of them.

## Issues and where they are carried out

Audit of part 2 (`n027_def_U_audit_hostile.md`, Section 6), "I"; audit of parts 1, 3, 4, 5 (`n027_def_L_audit_hostile.md`, Section 4), "C". All are carried out in version 2; times and authors: `CHANGES_v2.md`.

| No. | Issue | Place |
|---|---|---|
| I1 (to be fixed) | march, first front: the transition at s = 1−x₁ did not fit | `constructor_S.md`, Section 6, "Slopes" (ii) |
| I2 (to be fixed) | case u ≤ 0 of Lemma 8, Step 3; also used in Proposition 13: a wrong sentence, a too weak bound for large \|v\| | `constructor_S.md`, Lemma 8, Proposition 13 |
| I3 (cosmetic) | concavity across the diagonal in Lemma 10 | `constructor_S.md`, Lemma 10 |
| I4 (to be added) | the constant is the same for multipliers ±1 and in [−1,1] (sheet N026) | `constructor_S.md`, Section 0 |
| I5 (to be fixed) | a missing hypothesis in Lemma X; the lemma is not used in the final chain | `LEMMA_exact_growth_S.md` |
| I6 (to be added) | the class of admissible data allows finitely many jumps in t | `constructor_S.md`, Section 3 or 8 |
| I7 (cosmetic) | convergence of a differentiated sum in Lemma 5(f) | `constructor_S.md`, Lemma 5(f) |
| I8 (to be fixed) | sharp form: a term was missing in 9.6 | `constructor_S.md`, 9.6 |
| C1 (to be fixed) | the paragraph "Rounding" was not a proof. New: a strict certificate for (1−ε)F+εF₂ with an explicit strict supersolution F₂; value 1.2691453 | `VERIFY_S.md`, "Rounding"; `upper_certificate_E.md`, 6.3 |
| C2, C3, C4, C5 (to be fixed) | one clause in Proposition 1(b); interpolation between the levels; convexity in ρ is used, not tested; the tail near t = 0 | `upper_certificate_E.md`, Propositions 1, 2, Sections 5.3, 5.4 |
| C6 (to be fixed) | two constants in the second certificate | `upper_certificate_P.md`, Sections 1, 5 |
| C7 (to be fixed) | a step of the program (row u = 1) was missing in the text | `VERIFY_S.md`, after (1) |
| C8 (files) | files missing in the copy that was audited; commands | this folder, `data/`, `REPRODUCE.md` |
| C9 (sheet) | "formulas of the usual kind": one o-minimal structure for the whole list | sheet, after Theorem 12 (Rolin, Servi, Speissegger 2024; Speissegger 1999) |
| C10, C11 (cosmetic) | "0 violations" up to a tolerance; no subdivision needed | `VERIFY_S.md`, `upper_certificate_E.md` 6.1 |

Found after the audits by the constructors, X1 to X8 in the final proof of the second number (it goes back to the auditor's programs with controlled rounding, `audit_code_L/own_rigor.cpp`, `own_upper.cpp`), X9 in the sharp form. None of these points is in the two reports on the working texts. X3 to X7 were real gaps, in the text or in the programs. Each repair was read by the other constructor, and the complete proof with all repairs was then checked by the two paper auditors, see the last table. The final programs are in the folder of the paper, `paper/a1-weak-type-definability/certificates/` (`upper_outer.cpp`, `upper_inner.cpp`); no digit changed. Details: `CHANGES_v2.md`.

| No. | Point | Repair | State |
|---|---|---|---|
| X1 | last cell next to u = 1: a value was replaced by a larger one without a reason | additional test | full runs, 0 violations |
| X2 | the closure of the contact sets was not tested | additional test | full runs, 0 violations |
| X3 | exact growth: two different level functions were used at the two ends of one cell | one level function for both ends, one more condition | full run (version 5 of the program): 1.22·10⁹ conditions, 0 violations, smallest slack 3.4·10⁻¹⁵p |
| X4 | the barrier did not have the exact scaling that the induction to small levels needs | another barrier | full run (version 5 of the program): 1.22·10⁹ conditions, 0 violations, smallest slack 3.4·10⁻¹⁵p |
| X5 | limit problem from above: the values of η above the top octave were not covered | more octaves, a test, one sentence in the proof | run finished, same digits: 1.26914523 |
| X6 | exceptional pairs of the check must not be used for the scaling | additional tests | full run (version 5 of the program): 1.22·10⁹ conditions, 0 violations, smallest slack 3.4·10⁻¹⁵p |
| X7 | the program has finitely many nodes, the text had infinitely many; with the function ϑ of the text the inequality was false for extremely small v₋ (the program was right) | the text is changed: another function near the axes, new proof that the level functions are ≥ Φ there | in the paper, Section 6 |
| X8 | comparison of the contact function with the level functions also between the nodes | additional test | version 5 of the program: full run, margin 2.8·10⁻³p |
| X9 | sharp form only (sheet, Theorem 12(b)), `constructor_S.md` 9.5: "q_ρ = q+O(l^C Λ^{−1/2})" is not true in the transition of length q₀ next to the front; there is an additional error between −C·q₀ and 0 | harmless: it is the same for all ρ, so it cancels in the differences of levels; elsewhere only the upper bound is used, or there is a reserve l⁻⁶. In `constructor_S.md` the sentence is not changed | correct in the paper, Section 5.7 |

**Note of 30 December 2026: points of the two paper audits that concern this folder.** The complete proof is now a paper: Curated by Paata Ivanisvili, *The best constant in the weighted weak-type inequality has no formula*, `paper/a1-weak-type-definability/main.pdf`, version 1.0, 37 pp.; paper final, passed two independent paper audits; the two numbers are computer-assisted. Both paper audits (`AUDIT_paper_1.md`, `AUDIT_paper_2.md` there) said "accept with fixes": nothing fatal, nothing major. All fixes are carried out in version 1.0 and in the programs of its folder `certificates/`; the numbers stay. The working texts and the older programs in the present folder (`upper_certificate_E.md`, `VERIFY_S.md`, `code_A/`, `code_E/`) are not changed. For the second number, use the proof and the programs of the paper.

| No. | Point | How it is closed in the paper |
|---|---|---|
| N1 | "The error of one evaluation of the pair condition is < 10⁻¹⁷p" is true for g, g′ and μ, but not for (√g+√g′)² | the program tests the condition with g, g′ smaller and μ larger by 2·10⁻¹⁷p, before the roots; complete runs for Φ and F: 0 violations (the integrator had found the same with 10⁻¹⁷p) |
| N2 | the contact function W at t\* and at the eight points where V changes: there is no margin for the rounding, the slope condition fails there by up to 9·10⁻¹⁸p | the program raises W there (all changes together are below 8·10⁻¹⁸p); then the condition holds at all nodes, checked with 113 bits |
| N3 | pairs whose level is closer than 10⁻⁵ to a computed level: the condition for W was not evaluated with their own weight λ | it is evaluated for every λ that is used: smallest margin 2.43·10⁻¹⁷p |
| N4 | `upper_inner.cpp` checks the differential inequality only at the end of each step; at the beginning it is missed on 2696 of the 15886 steps, by at most 7.3·10⁻⁹ | the new program checks both ends of every step; the cost is about 5·10⁻¹¹ in G₀, that is 3·10⁻¹⁰ in P, and the value is again 1.26914523 (this run was repeated by the integrator: `code_integrator/strict/upper_inner_final.log`) |
| N5 | the lemma on the limit problem from above: small jumps of the functions G at the ends of the steps, monotonicity in ρ on whole steps | the lemma allows the jumps, which go in the good direction; the program tests the monotonicity on every step |
| N6 | Lemma 5.11 of the paper (expansion of L_u), last sentence: for p = 0 the error term O(κδA(u)ℓ^CΛ⁻¹+δ⁴) with the factor A(u) needs the hypothesis \|k(u)\| ≤ ℓ^C A(u) | the hypothesis is added; at the only place where the sentence is used it is true. In this folder nothing has to be changed: the corresponding formula (4.2) in `constructor_S.md` has the error term O(κδℓ^CΛ⁻¹) without this factor |

## The label

The problem N027 stays **partial**. Fourth vote, 30 December 2026, 14:47 to 14:48 PT, after the Main Theorem: three of three for half, closely (60:40, 55:45, 55:45; `catalog/recheck/panel_N027_v4_A.md`, `_B.md`, `_C.md`). In the third round the same readers had named the Main Theorem as sufficient for "solved". Their reason now: "no formula of the usual kind" does not mean "cannot be found". B\*_Q has no such formula either and is found by a recursion for one function of one variable (sheet, Theorem 1); for d = 1 such an answer is neither known nor excluded. Missing are, for d = 1 and every Q > 1, an equation or a recursion for C(Q) without B_Q, or an explicit description of B_Q (pieces, optimal jumps).

Remarks of the readers, all carried out on the sheet: the term that oscillates is the coefficient of L = log₂(1/(Q−1)), not the next term after the leading one; page 1 says that formulas with a periodic function of log(Q−1) are not excluded; the open question is definability of C on intervals (Q₁, Q₂) with Q₁ > 1, not a closed form of C(2); the words "calculated exactly" from arXiv:2204.01336 stand next to Theorem 11; the state of the check of the second number is given openly.

## What the integrator has checked

* **Read:** both hostile audits; of the blind reports the verdicts, the statements and the summaries; `constructor_E.md`, Sections 0 to 4 and 6; the statements and the structure of `constructor_S.md`. These proofs were not derived again by the integrator.
* **The final proof of the second number** (Section 6 of the paper, in the version of 17:00 PT, before the two paper audits) and its two programs: read completely, line by line; the computation was repeated with additional, stricter tests: no failure, the same digits. The four remarks of this reading (`code_integrator/strict/READING.md`) were also found by the paper auditors (N1 to N3). The gap N4 in `upper_inner.cpp` was overlooked in this reading. Of version 1.0 the integrator has read the list of the changes and repeated the run of `upper_inner.cpp` (P ≤ 1.26914523); the runs of the new `upper_outer.cpp` he has not repeated.
* **The level 2 proof of the blind reader:** Sections 0 and 5L2 of his report read (the proofs were not derived again); his check and his program for the limit problem repeated, with the same results; the reason of the difference 1.26917 / 1.26914 found by a test: `code_integrator/blind_level2/RESULTS.md`.
* **Computations repeated** from the data files (`h64.bin`, now in the folder of the paper; `gT128.bin`, packed in `data/`), with the commands of `REPRODUCE.md`, on another machine (`code_integrator/`): first certificate (`h64.bin`): `verE` 1,187,236,174 cases, 0 violations; `verify_full_S` with PLAIN=1 1,194,870,485 jumps, 0 violations; with exact growth 1,226,086,219 jumps, 0 violations except the 30 pairs that are treated in `VERIFY_S.md`; `certup` 1.2691382. First number: `outgen` gave a table with the same sha256 sum, `certlow` (fine run) 1.2691877 before the loss of 0.000004. Second certificate (`gT128.bin`): `outT` 3.04·10⁸ conditions; it reports 30347 defects of rounding size (relative size at most 3.1·10⁻¹²) and no larger one; `lpT` 1.2691062; `testreal` 1.08·10⁸ jumps, smallest slack −5·10⁻¹⁵. All counts and digits are those of the constructors. "Zero violations" is meant up to rounding for both certificates; a strict version (margins that absorb the rounding) exists only for the first one.
* **Sources:** the abstracts of Miller (Proc. AMS 122 (1994)) and of Rolin, Servi, Speissegger (arXiv:2203.15047) and their bibliographic data.

## Files

| File | md5 | audited version |
|---|---|---|
| `MAIN_READY_v2.txt` | c47a2086d91cceb9460b966ef58b590b |  |
| `constructor_E.md` | f213ec98051cfa958d887a1919de5f48 | 5dc5631b9e288733663f8be4e15a904e |
| `constructor_S.md` | 9e4d98aabe2b7218450c5a8a8577cdfe | e86363fec6552b72c44839cf6d7cdc71 |
| `upper_certificate_E.md` | c13387f097495a1e190232d0952df706 | 5426d9cc0855fc90723e0a2511aa84c1 |
| `VERIFY_S.md` | 65d03ad0510175c196a34ac4c0c92d9b | 579baadb7de7e8f6c81bc0ac48d9b606 |
| `upper_certificate_P.md` | 98d55cacf91d7469be2c76b1064ce46f | 33c08fd7… |
| `constructor_P.md` | 0f46cc3e464a81c4b9e10d3b06b2357a |  |
| `LEMMA_exact_growth_S.md` | 83dba12f410d098d9a910c3cef05c9a9 | d724f72c75820174592c02afaa8036d0 |
| `REPRODUCE.md` | d6260c394d95107e72720d473656ac3e |  |
| `CHANGES_v2.md` | 51985b86deb69250caacf1cccb79138b |  |
| `n027_def_U_audit_hostile.md` | 3ef611a6a511c2fc491f13ba2514c8f2 |  |
| `n027_def_L_audit_hostile.md` | fcbf851561b9e35be5b13d6c1e0a7412 |  |
| `n027_def_L_blind_reconstruction.md` | e5ec9286266043fabb9b934a5d5933f2 |  |
| `n027_def_U_blind_reconstruction.md` | b3062d22a42cf4b056afe890e438bc4f |  |
| `data/gT128.packed.xz` | f3b52bc3b4ae4ae2f363f33428e812d1 |  |
| `data/h96.packed.xz` | 9ba39bcad3d738dbb14aa751e4eb106b |  |
| `data/data.py` | ccc040de288f05c191d137c6c32120c6 |  |

The reports use the names of the exchange folder: `n027_def_U_audit_code` is `audit_code_U` here, `n027_def_L_audit_hostile_code` is `audit_code_L`, `n027_def_L_blind_code` is `blind_code_L`, `n027_def_U_code` is `blind_code_U`. The frozen copies `n027_def_audit_version`, `n027_def_final_version` are not in the repository.

## Recorded

30 December 2026, 20:52 PT. Published at 20:48 PT in commit ee4f65703. Entered: `problems.yaml` (N027; its target stays `a1-weak-type-exact`), `catalog/openness/A2_weights.md` (P109-Q2), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`, and a dated note in the final paper `a1-weak-type-exact` (version 1.01). N027 stays **partial**, literature status STILL OPEN; no count changed.
