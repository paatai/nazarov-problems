# Status — paper/lpp-weights

- Target: targets/lpp-weights (P121-Q2). Problem quoted verbatim from H. Duminil-Copin, H. Kesten, F. Nazarov, Y. Peres,
  V. Sidoravicius, "On the number of maximal paths in directed last-passage percolation", Ann. Probab. 48 (2020), no. 5,
  2176–2188; arXiv:1801.05777 (TeX data/src/P121/exponentially-many-paths-finite5.tex, line 290), Section 1, p. 2:
  "Similarly, the argument may extend to countable sets Θ, and even to unbounded random variables under some mild moment
  assumptions."
- Paper: main.tex / main.pdf (21 pp., pdflatex, three passes, no warnings), "Exponentially many maximal paths in directed
  last-passage percolation with countable or unbounded weights", author line "Curated by Paata Ivanisvili".

## Contents

| Item | Where | Status |
|---|---|---|
| Theorem A: d ≥ 2, purely atomic non-degenerate law, E e^{t\|ω_0\|} < ∞ ⇒ (T1) and (T2) | §§3–7 | verified (targets/lpp-weights/AUDIT.md), fixes F-1 to F-4 applied |
| Case I (sup Θ not an atom): surgery Lemma 4.2 + Lemma 5.1, no DKNPS Lemmas 9/10/12 | §§4–5 | verified |
| Case II (max Θ an atom): DKNPS Lemmas 9, 10, 12 adapted; gap replaced by chain bound | §6 | verified |
| Proposition B: E\|ω_0\| < ∞ and E e^{tω^+} = ∞ ∀t ⇒ (T1), (T2) fail (unique maximal path w.p. e^{−o(n)}) | §8 | verified |
| Corollary 1.1 (iff, under a light lower tail) | §1 | one-line proof from A and B |
| Where DKNPS uses finiteness of Θ, items (U1)–(U7), and the radius R+2 (Remark 4.4) | §1.4, §4 | written in full |
| Proposition B without E\|ω_0\| < ∞ | Remark 8.1(2) | NOT claimed; mentioned only as "seems to hold" |
| Open: is the lower exponential moment needed? Missing lemma (M): ≥ κ‖x‖ turns w.p. ≥ 1 − e^{−κ‖x‖} | §10 | open |
| Open: polynomial moments without a rate; laws with a continuous part | §10 | open |
| Numerics, d = 2 (evidence only) | §9 | code/ |

Fixes from targets/lpp-weights/audit_hostile.md: F-1 (Prop 3.1, |S°| = ℓ ≥ β′n), F-2 (Lemma 5.1, s* > −K), F-3 (Lemma 4.2,
hypothesis of the map principle stated explicitly), F-4 (§6, V defined with R := 1).

## Code (code/, all files < 1 MB)

- count_paths.py → counts_output.txt (Table 1; d = 2, x = (n/2, n/2), B = 4000, seed 2026) and validate_output.txt
  (brute-force check on 2100 small boxes, 0 mismatches).
- surgery_check.py → surgery_output.txt (Table 2; exact check of Claim 4.3: 0 violations in 30000 instances; the three
  broken variants are caught).
- propB_mechanism.py → propB_output.txt (Table 3; staircase unique in 980/980 trials; −ln(LB_n)/n → 0 for the laws without
  exponential moment).
- RUNS.txt: exact invocations of the stored outputs (surgery_check.py: seed 2026, N_PER_LAW 5000 for none and boxR, 2000
  for nog3 and sep2, 6-process pool; count_paths.py: B = 4000, seed 2026, validate seed 7; propB_mechanism.py: seed 20261206).

## Status

- Status: **revisions applied, awaiting confirmation by both auditors**.
- Paper audit 1: PASS WITH MINOR REVISIONS (2026-12-06 09:54 PT; R1 restrict '(M) ⇒ (T2) for every purely atomic law' to laws with
  E e^{t₀ω₀⁺} < ∞ and say where the lower moment enters; R2 'the only change' is wrong — the gap is replaced in both parts of Lemma 6.2).
  Paper audit 2: PASS WITH MINOR REVISIONS (AUDIT_paper_2.md; item 1 'weights of order n' needs ∫_0^∞ P(ω₀⁺ > s)^{1/d} ds < ∞,
  otherwise order n^d; item 2 'a single large weight' omits the d − 1 staircase corners; item 3 = R1).
- Revisions: all required items (R1, R2; items 1–3) and the optional suggestions O2, O3, O4 and those of audit 2 applied;
  O1 not applied (publisher's text not checkable). Request, exact change and new line numbers for each item: REVISIONS.md.
  Audited main.tex md5 8e9b6cd179862f61f95ba8fb16872d4b (20 pp.); revised main.tex md5 c480fb802a4800d0100c69cc351f6b09,
  main.pdf md5 5e9dd9872235a6c22e9b7775f91e1f6d (21 pp.). No theorem, proof, constant or rate changed.
- Paper audit 1 re-review: PASS WITH MINOR REVISIONS (R3: one sentence at l. 102), applied verbatim 10:21 PT; per the auditor this makes the
  verdict PASS with no further review. Paper audit 2 re-review: **PASS**, and round 2 on the R3 sentence: **PASS** (10:26 PT).
- Status: **FINAL** (passed two independent paper audits).
