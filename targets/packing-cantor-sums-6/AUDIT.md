Curated by Paata Ivanisvili

# AUDIT — target `packing-cantor-sums-6` (problem N191; 30 December 2026, PT)

**Subject.** Does C_a + C_b have positive packing measure in the dimension s = d_a + d_b < 1 if log a/log b is irrational? For a given pair, item (13) of the sheet reduces this to near-coincidences U ≈ λ_{jk}V. This target asks which of them can be *exact*, and whether exact ones can be an obstacle.

## Verdict: VERIFIED. N191 stays PARTIAL; the printed question is not decided, and positivity is not proved for any new pair.

| Part 1 (`constructor_1.md`) | Hostile audit (07:02 PT on) | Blind (07:01–07:07 PT) |
|---|---|---|
| Lemma U: for each t at most B(t+2) exact coincidences with t non-zero digits, uniformly in a, b, λ (Evertse, Schlickewei, Schmidt) | VALID | PROVED, level 1 |
| 3.1 all-ones overlap; 3.4 integer bases: none | VALID WITH FIX (max(i,1); J, K ≥ 0) | PROVED, level 1 |
| Lemma 4.1, Proposition G' (every irrational ratio) | VALID | PROVED, level 1 (s < 1 is needed) |
| Corollaries G', G'' | VALID | PROVED, level 1 (Claims 6, 6') |
| Claim 7: infinitely many λ with an exact partner | VALID | PROVED, level 1 |
| Corollary G* (added by the hostile auditor) | own proof | checked by the integrator |

| Part 2 (`constructor_2.md`) | Hostile audit (07:32 PT on) | Blind (07:11–07:14 PT) |
|---|---|---|
| Claims 1–4: Proposition V (valuations) | VALID | PROVED, level 1 |
| Claims 5, 6: Proposition W, Remark 3.1 (units) | VALID | PROVED, level 1 |
| Claim 7: finitely many levels can be left out of the criterion | VALID in this form; "do not affect positivity" NOT PROVED | PROVED, level 1, in this form |
| Exactly one of a, b algebraic: no exact coincidence; Proposition F; every λ > 0 (added by the hostile auditor) | own proofs | checked by the integrator |

**The corrected Claim 7.** If exact coincidences occur at finitely many levels, these levels can be left out of the sufficient criterion. Positivity follows only if the remaining near-coincidences, none of them exact, are bounded on average. Those that an exact coincidence produces at other levels are among them.

## Fixes
All fixes concern wording or a missing "J, K ≥ 0"; no proof of a used statement was changed. Lists: end of `constructor_1.md` (issues 1–7), end of `constructor_2.md` (issues 1–4). On the sheet: new item (14) and three sentences under "Still open"; items (1)–(13) are unchanged.

## Files
| File | md5 | Content |
|---|---|---|
| `constructor_1_audited.md`, `constructor_2_audited.md` | bab2e03c72535e291d78836584c613be, 68720242cff0361407448eaee5f1cd8c | audited texts |
| `constructor_1.md`, `constructor_2.md` | e4402f291a387bff7c585f7ff2e5fb1c, e6582f955e76e03ed932d642995e160b | version 2, with the fixes |
| `audit_hostile_1.md`, `audit_hostile_2.md` | 848b7beb54915731fb6d4a9a071aa788, ed62b8b44e4d22bdcdc4dfa2d90508d5 | hostile audits |
| `blind_statements_1.md`, `blind_statements_2.md` | 8fbf6d849b4cb0064cced1d81de3fe04, e8171b02a908efb897e7b89b40973248 | statements for the blind reader |
| `blind_reconstruction_1.md`, `blind_reconstruction_2.md` | e836fae8915f445877c37b85baffe421, 734ec54a4c1d8d9c8bf68f98fc6164fe | blind reconstructions |
| `log.md`, `code/exact_search.py` | | log and search program (evidence only) |

**Not in the folder:** the constructor's notes on medium complexity (not audited). **Open:** bounds on average for the near-coincidences that are not exact; whether a pair with irrational ratio can have exact coincidences at infinitely many levels (open for instance for units with a conjugate of absolute value in [1/2, 2]).

## Recorded

30 December 2026, 08:17 PT. Published in commit 1ac1b56f1 (08:10 PT). Entered: `problems.yaml` (N191, one sentence; its target stays `packing-cantor-sums-5`), `catalog/openness/G_prob_comb.md`, `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`, and a dated note in `paper/packing-cantor-sums-exceptional`. N191 stays **partial**, literature status STILL OPEN; no count changed.
