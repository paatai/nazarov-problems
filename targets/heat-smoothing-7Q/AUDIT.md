Curated by Paata Ivanisvili

# AUDIT: target `heat-smoothing-7Q` (problem N213; Gauss space, all exponents p > 2, one logarithm; 30 December 2026, PT)

**Subject.** Heat smoothing for tail functions (Mendel–Naor): is ‖P_tf‖_p ≤ exp(−c_p·d·t)‖f‖_p if f has no terms of degree less than d? Here: Gauss space ℝⁿ, Ornstein–Uhlenbeck semigroup, p > 2, all n.

## Verdict (30 December 2026): VERIFIED (hostile audit and blind reconstruction passed); the status of N213 stays PARTIAL
**New main result:** for every p ≥ 2 there is c_p > 0, independent of the dimension, with ‖P_tf‖_p ≤ exp(−c_p·d·t/log(ed))‖f‖_p for all t ≥ 0, and with log(e/t) in place of log(ed) for 0 < t ≤ 1. New for p > 4 (before: d/(log d)², Cortooms).
**Range:** 2 ≤ p < ∞. Nothing is claimed for 1 < p < 2; for these p the conjecture is false, also in Gauss space (Heilman–Ivanisvili).
**Not answered:** the rate c_p·d for any p > 2; the cube for p > 4 (there d/(log d)² stays the best rate). The sheet asks about the cube.

| Statement of the text | Hostile audit | Blind reconstruction (level 1) | Paper `heat-smoothing-iterated-averages` | Sheet |
|---|---|---|---|---|
| Theorem Q1 (a), (b), (c) | VALID | PROVED, other method | Theorem 1.1 | (x) |
| Theorem Q2 (iterated averages) | VALID | PROVED, other method | Theorem 1.2 | (x), main tool |
| Theorem Q3 (composition identity) | VALID (identity) | PROVED | Theorem 7.1 | mentioned with the paper |
| Q3, last sentence (outer averages) | VALID WITH FIX: only for the cube and 0 ≤ c ≤ 1; false in general | – | Corollary 7.2 | – |
| Propositions 1–4, Lemmas 1–3 | VALID | – (not needed there) | Section 3, Theorem 4.1 | proof in brief |
| Proposition 1 on the cube | VALID, tested by computer | – | not printed (one sentence in Section 1.4) | – |
| "one average allows only exponents ≤ 2" | true; proof by the auditor | – | Proposition 6.1 | (x) |

The two proofs of Q1 and Q2 are different. The text computes the second derivative with averages over a Markov chain and Bochner's formula and compares with the behaviour for t → ∞. The blind reader uses derivatives with a spatial drift, lower bounds for the Hessian of log P_Rh, and hypercontractivity.

## Files
| File | md5 | Content |
|---|---|---|
| `constructor_Q.md` | text above the line of the notes: 8ca7cf70fa088dd3856c127dcbccd3ac | audited text; seven dated notes of the integrator at the end |
| `blind_statements_Q.md` | 65ba98f59d69db0890ddd61256b1f02a | statements for the blind reader |
| `audit_hostile_Q.md` | f934b780680ecbd1a4d6fd8ad42aea37 | hostile audit, 02:38–03:02 PT |
| `blind_reconstruction_Q.md` | 0c83593a7a115b152b182e42365ad950 | blind reconstruction, 02:57–04:39 PT |
| `log_Q.md`, `MAIN_READY.txt` | – | log and claim of the constructor |
| `code_Q/`, `code_audit_Q/`, `code_blind_Q/` | – | programs of the constructor (only those for the audited text), of the auditor and of the blind reader; numerical tests, no part of the proofs |
| `code_integrator/` | – | own tests of the printed formulas: Propositions 3.1 and 3.4 with m = 2 against finite differences (6 to 8 digits), inequality (4.1) for q = 3, 5 (smallest quotient 1.89) |
| `INTEGRATION.md` | – | texts for `problems.yaml` and the records |

Not in this folder: `notes_Q.md`, `FOR_A_and_others.md` and the programs on the last logarithm (unfinished work, not audited).

## Points of the hostile audit and where they were carried out
| Issue | Carried out |
|---|---|
| 1: last sentence of Q3 false in general | Corollary 7.2 with the correct hypothesis; the counterexample (star graph) is stated after it, recomputed by the integrator (−0.455); note 1 |
| 2: proof of the regularity | Lemma 2.1; note 2 |
| 3: two-point bounds for vectors | (5.3) with proof; the lower bound is not needed; note 3 |
| 4: exponents above 2 for one average | Proposition 6.1; note 4 |
| 5: credit to Wu–Yu and Cortooms | Sections 1.2, 1.3, 5.2 of the paper; (x) and credits of the sheet; note 5. The integrator opened both sources |
| 6: choice of m, endpoint of the segment, all of L^p | Section 4, Section 5.1, Remark 5.1; note 6 |
| 7: heuristic remarks | left out; note 7 |

## What the paper changes against the audited text
1. The inequality at one time (inequality (★) in D2 of the audit) is a theorem of its own (Theorem 4.1). Part (a) follows by integration over the whole segment t + T = const. The text chose one good starting point on it. This step is by the integrator; both paper auditors derived it again (30 December 2026) and found it correct.
2. Parts (b), (c): proof of the blind reader; (b) follows from (c). Theorem 7.1: proof of the blind reader.
3. For q = 2 (p = 4) the paper takes m = 0 (the text takes m = 1).
4. Credit added for d = 1 (Heilman–Mossel–Oleszkiewicz, Cattiaux–Guillin–Roberto).
5. As third reader the integrator recomputed all steps of the printed proofs and found no error in the text beyond the issues of the audit.

## Recorded

30 December 2026, 06:15 PT. Published in commit a9da112c1 (05:51 PT). Entered: `problems.yaml` (N213; its target is this folder now), `catalog/openness/G_prob_comb.md` (P125-Q2), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. N213 stays **partial**, literature status PARTIALLY SOLVED; no count changed.

30 December 2026, 08:17 PT. In Gauss space the rate c_p·d/log(ed) of this target is superseded: the full rate d/(p − 1) holds for every p ≥ 2 (`targets/heat-smoothing-7W/AUDIT.md`, sheet N213, item (xii)). The convexity theorem for iterated averages is not concerned.
