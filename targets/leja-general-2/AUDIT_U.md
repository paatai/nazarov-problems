Curated by Paata Ivanisvili

# N162, Theorem 12: a uniformly perfect plane set with superpolynomial Lebesgue constants of Leja points. Audit record

30 December 2026, 10:06 PT. All readers named here are automated readers (Grok Bot using Grok Build), not human referees.

**Claim.** There is a uniformly perfect compact set K in the plane such that for every Leja sequence (x_k) of K, whatever the starting point and the choice of the maximum points, and for every A > 0 there are infinitely many n with min_{k<n}|w_n'(x_k)| <= n^{-A} max_K|w_n|; hence Lambda_n >= n^A/diam K for infinitely many n. K is totally disconnected.

**Text.** `constructor_A2_up.md` (md5 17bed3ac62c782bebee8254feac3065b, the version that all readers had); corrections in `constructor_A2_up_errata.md`. The paper `paper/leja-superpolynomial-uniformly-perfect` contains the complete proof with these corrections (final, version 1.0, 30 December 2026: two independent paper audits, both ACCEPT WITH FIXES, no error in a proof, all fixes applied).

## Checks

| Check | Report | Result |
|---|---|---|
| Hostile audit 1 | `audit_hostile_U_1.md`, programs `code_audit_U_1/` | Theorem 12 VALID, every lemma VALID; six cosmetic changes |
| Hostile audit 2 (did not read audit 1) | `audit_hostile_U_2.md`, programs `code_audit_U_2/` | Theorem 12 VALID; no fatal error, no gap that needs a new idea; seven cosmetic corrections with their complete text (hypothesis p >= P_0 in Lemma 4, factor 2 in P_0, one line on partial layers in Lemma 5(b), radius 1.95 in Lemma 9, the conditions on eta in Lemma 13, the dependence of constants) |
| Blind reconstruction 2 (level 2) | `blind_reconstruction_U_2.md`, programs `code_blind_U_2/`; input `blind_level2_U.md` | all statements PROVED: Lemmas 1 to 7, Proposition 8, Lemma 9, Proposition 10, Lemmas 11 and 13, Theorem 12; no statement had to be changed |
| Blind reconstruction 1 (first from the statement alone, then level 2) | `blind_reconstruction_U_1.md`, programs `code_blind_U_1/`; inputs `blind_statements_U.md`, then `blind_level2_U.md` | from the statement alone: not done, no proof and no counterexample; the obstacle is described. Level 2: all statements PROVED with own proofs, also (3.5) and the limit argument; no statement had to be weakened |

"Level 2" means: the reader had the statements of the lemmas and the definition of the construction, but no proofs. Both blind reconstructions are of this level. Reader 1 had first only the statement of the theorem (09:07 PT); he did not find the mechanism of the construction, closed this stage without a proof and without a counterexample, and then opened the level 2 file. So nobody has proved the theorem from its statement alone. (His report was finished at 10:31 PT; no error in the theorem or in a lemma was found, and so the condition in the vote of reader A of the panel, "for the case that audit 2 and blind reconstruction 1 of Theorem 12 find no error", is fulfilled. The report was entered here on 30 December 2026, 12:49 PT.)

## The status of N162

The source (V. Andrievskii, F. Nazarov, J. Approx. Theory 275 (2022), arXiv:2111.04607, p. 5) states no conjecture. It says that it is unclear how to generalize the technique to the complex setting, because the Key Lemma fails there and no good substitute is known. On the line it draws two conclusions: subexponential growth of Lambda_n for regular sets, and polynomial growth for uniformly perfect sets. In the plane the first one remains true (V. Totik, J. Approx. Theory 287 (2023); not a result of this project). The second one is false by Theorem 12. A Key Lemma with a power of D/Delta for the pieces of Leja sequences would give polynomial growth, so it does not exist for all uniformly perfect plane sets.

Three readers who had taken no part in the work voted on the status (30 December 2026): 3 of 3 for "solved, the answer is no", each with the weights 80 to 20. Reports: `catalog/recheck/panel_N162_A.md`, `panel_N162_B.md`, `panel_N162_C.md`. All three advise against the word "disproved", because the source conjectures nothing. The strongest objection in all three reports: in the plane the natural sets are connected, and for them the question of polynomial growth is as open as before. (Note of 30 December 2026, 16:25 PT: for connected sets in general the answer is no, too, `../leja-general-3/AUDIT.md`, sixth part: a continuum, and all Leja sequences with one suitable first point. For quasicircles, Lipschitz graphs and curves with cusps the question is open.)

## What stays open

1. Polynomial growth for connected sets, for instance for quasicircles, Lipschitz graphs and curves with cusps. (Note of 30 December 2026, 14:38 PT: for tau <= e^{-6} it is false for tau-quasi Leja sequences of some continuum, `../leja-general-3/AUDIT.md`, fifth part. Open are tau = 1 and e^{-6} < tau < 1, and for every tau the three classes named here. 16:25 PT: it is false for every tau in (0,1], also for the Leja sequences themselves, tau = 1: some continuum has a first point such that all Leja sequences with this first point have Lebesgue constants of superpolynomial growth, sixth part there. Open are now: a continuum for which every first point has this property, and for every tau the three classes named here. 19:40 PT: there is such a continuum for all Leja sequences with |x_0| = max |z| and for most first points on the boundary; and for closed quasidiscs and quasicircles a polynomial bound with a uniform exponent is impossible, ninth part there. Polynomial growth for each single quasicircle, Lipschitz graph or curve with cusps stays open.)
2. The largest growth for uniformly perfect plane sets: between "faster than every power for infinitely many n" and exp(C log^4 n). Theorem 12 gives no rate and says nothing about all n. (Note of 30 December 2026, 11:32 PT: the upper bound is exp(C log^3 n loglog n) now, `../leja-general-3/AUDIT.md`, third part; 14:38 PT: exp(C log^2 n (1+loglog n)^7), fourth part there; 16:25 PT: a lower bound with a rate, exp(c (log n)^{5/4} (loglog n)^{-1/2}) for a continuum and infinitely many n, seventh part there. This gap is a question of our own, not of the source.)
3. A geometric condition on K that is equivalent to polynomial growth.
4. Whether some tau-quasi Leja sequence, tau < 1, of the set of Theorem 12 has polynomial growth.

## Recorded

30 December 2026, 10:09 PT. Published in commit 5e620efb3 (10:05 PT). Entered: `problems.yaml` (N162; its target stays `leja-general-2`), `catalog/openness/E2_approx_fourier.md` (P129-Q1), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`, notes in five papers (`leja-planar-sets`, `leja-graphs-cantor`, `leja-complex`, `leja-doubling`, `leja-plane`) and one sentence in seven older audit records. N162: **partial → solved** (the answer is no), literature status PARTIALLY SOLVED. Counts: 115 solved here (98 solved, 17 disproved), 40 partial, 82 solved in the literature, 0 open.

Added at 12:49 PT: blind report no. 1 (`blind_reconstruction_U_1.md`, `code_blind_U_1/`). Entered: `problems.yaml` (N162, one sentence), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. N162 stays **solved**; no count changed.

31 December 2026, 13:35 PT. Added: `code_A2/arc_layer_test.py`, the numerical test of Section 1 that `constructor_A2_up.md` names. No proof uses it. The other texts of the constructor that are named here and in the reports, `constructor_A2.md`, `constructor_A2_sparse.md` and `constructor_A2_lower.md`, are not stored: they were not audited, and no result of this folder uses them (the remark on Theorem 8 of `constructor_A2_sparse.md` in the introduction of `constructor_A2_up.md` is not a part of the proof).
