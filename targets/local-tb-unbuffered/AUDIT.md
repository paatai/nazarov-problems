Curated by Paata Ivanisvili

# AUDIT — target `local-tb-unbuffered` (N049; 21–22 December 2026, PT)

Problem N049: Hofmann's local Tb problem without buffering (Hytönen–Nazarov, Adv. Math. 372 (2020), 107306; "HN" below, numbers of arXiv version 2). `σ = 1/p + 1/q`.

## Verdict (22 December 2026, 05:37 PT): VERIFIED — solved
For `d <= 2` the buffer is not needed, for all `p, q ∈ (1,∞)`. For `d >= 3` it can be dropped if and only if `σ <= d/(d-1)`. (Systems on the dyadic cubes, as in the source.)
The positive half was recorded on 21 December 2026, 23:47 PT, as a partial result.

**Update, 22 December 2026, 06:19 PT** (report C is final since 06:07 PT). The bound for the truncations `T_δ`, uniform in `δ`, is now reconstructed independently in the whole range `σ <= d/(d-1)` (all `p, q` if `d <= 2`), not only for `σ <= 1`. The restriction is removed from the sheet and from the index. The status does not change. Comparison of the proofs: section "The truncations" below.

## The question and the reading that is used
*On the sheet (precise restatement):* "Let `p,q ∈ (1,∞)` with `1/p+1/q > 1`. Suppose `T` has a (not necessarily buffered) `(p,q')`-accretive system and `T*` has a `(q,p')`-accretive system. Is `T` bounded on `L^2(R^d)`, with norm controlled by the implied constants? (No antisymmetry of `K` is assumed.)"
*In the source:* "The question then became whether these testing conditions for the model case also suffice for genuine singular integral operators" (HN, p. 2); "Whether one can remove the word 'buffered' from Theorem 2.9 for general exponents remains open" (arXiv version 1, Remark 2.10).

- *Reading used:* a question for each dimension and each pair `(p,q)`. This is the literal wording of the restatement, and the stronger of the two possible readings. Every pair is decided:

| d | exponents | is the buffer superfluous? | part |
|---|---|---|---|
| 1, 2 | all | yes | (a) |
| >= 3 | `σ <= d/(d-1)`, endpoint included | yes | (a) |
| >= 3 | `σ > d/(d-1)` | no | (b) |

- *Weaker reading* ("does it hold for all exponents at once?"): yes for `d <= 2`, no for `d >= 3`. The status would be the same.
- "Solved" and not "disproved", because the answer is yes for `d <= 2` and in a part of the range for `d >= 3`. Not "partial", because no pair is left open.
- **The range `1 + 1/d < σ <= 1 + 1/(d-1)` is not open.** `blind_statements_A.md` contains the positive theorem only for `σ <= 1 + 1/d`, an older and weaker form, and `blind_reconstruction_C.md` (Section 1) quotes it in this form. The theorem up to `d/(d-1)` is Theorem 1 of `constructor_A2.md` and Theorem 2 of `blind_reconstruction_A.md` (found there independently); both checks are VALID, and the complete proof is on the sheet. The final version of report C has a further proof of its own up to `d/(d-1)` (Section 11, Theorem D(a)).

## Statements and checks

| Statement | Source of the proof | Hostile audit | Independent reconstruction |
|---|---|---|---|
| (a) `σ <= d/(d-1)` or `d <= 2`; `K` bounded qualitatively | `constructor_A2.md`, Theorem 1; `blind_reconstruction_A.md`, Theorem 2 (two different proofs) | A: VALID, given HN Theorem 2.13 | A (level 1): VALID, given HN Theorem 2.10; C (Section 11, Theorem D(a)): own proof, given HN Theorem 2.13 |
| The same for truncations `T_δ`, uniformly in `δ` | `constructor_A2.md`, Section 3 | A: VALID; both paper audits: correct (proof of the paper) | C (Section 11, Theorem D(b)): own proof in the whole range, given HN Theorem 2.13. (B, Proposition 2: for `σ <= 1` only) |
| (b) Counterexample, dyadic cubes, `p, q < 2` | `blind_reconstruction_A.md`, Theorem 3 | B: VALID | B (Claim A): VALID; C (Claim A): VALID |
| (b) Counterexample, dyadic cubes, all `p, q` | Theorem 4 there | B: VALID | C (Claim B): VALID. (B: for `d = 3` only, where it is Claim A) |
| (b) One operator that is not bounded, with a kernel of modulus at most 1, dyadic cubes | `audit_hostile_B.md`, Section 7 | both paper audits: correct | B, Proposition 3: own proof, for every pair for which the counterexample exists |
| Counterexample with test functions on **all cubes** at once, `p, q < 2` | `blind_reconstruction_A.md`, Theorem 5 | B: VALID WITH FIXES (one sentence on uniformity); both paper audits: correct | C (Claim C, Section 10): VALID, by a different construction. (B: not reconstructed) |
| The same for `max(p,q) >= 2` (`d >= 4`): **two complete readings, no independent reconstruction; not part of the verified result** | `blind_reconstruction_C.md`, Theorem C (Section 10) | no hostile audit; two complete readings, no error found: by the author of the audits A and B, and by the reader of status audit 3 (`catalog/recheck/status_audit_3.md`, N049) | none |
| `(s,s)`-systems do not suffice for `s < 2`, any `d`, all cubes | by-product of `blind_reconstruction_A.md`, 6.5 | B: VALID | B, Corollary in Section 2: VALID |
| Proposition 4 of `constructor_A2.md` (no cut-off works for `σ > d/(d-1)`) | | A: VALID | superseded by (b); not on the sheet |
| Proposition B'' of `constructor_A.md`, first version (unbounded kernel, `T` bounded a priori) | | A: INVALID as proved | withdrawn, not recorded |

**All cubes and dyadic cubes.** (a) needs test functions on dyadic cubes only, so it holds a fortiori if they are given on all cubes. (b) is claimed for test functions on the dyadic cubes for all `p, q`, and on all cubes for `p, q < 2` (for `d = 3` this is always the case).

**All cubes for `max(p,q) >= 2` (`d >= 4`): two readings, not counted as verified.** Theorem C in Section 10 of `blind_reconstruction_C.md` covers all `p, q`. The recorder of 05:37 PT read the proof line by line (version of 05:32 PT), tested its algebra and the geometry of the cut rays with his own program, and found no error. The final version differs from this one in Section 10 by three clarifications (which of `p, q` is below 2; why `i_Q <= M-2`; the mean values in 10.6 (iii)); the constructions and the estimates are the same. Reader C is the author of this proof, so his own re-reading is not a check. A second reader, who had no part in this target before, read the final version line by line, with everything on which it rests, and tested the flux identity and Lemma 3 with his own programs (`catalog/recheck/status_audit_3.md`, N049; 06:18 and 06:26 PT): VALID, no correction needed. There is still no independent reconstruction; therefore it is not counted, and the sheet and the index say so. With it, the answer to the problem is the same for systems on all cubes, for every pair `(p,q)`. (Updated on 22 December 2026, 21:50 PT.)

## Files
| File | md5 | Remarks |
|---|---|---|
| `constructor_A.md` | cdf8877ea580b37123f5d97253779aa7 | with "Errata after the audit" |
| `constructor_A2.md` | 007022e6a748b0c914a58fe91845d3ba | with "Errata after the audit" |
| `audit_hostile_A.md` | 03d97d99536834e0e3c827c2f67aed86 | 21 December, 23:17 PT; positive half |
| `blind_reconstruction_A.md` | 4b6edbdc6081495ea58dc784b9ca9d44 | final version, 22 December, 00:30 PT; Sections 1–3 positive half, Sections 4–6 counterexample |
| `audit_hostile_B.md` | 46bde2dcb3656f3f00f129a3f5e641d9 | 22 December, 01:11 PT; counterexample |
| `blind_reconstruction_B.md` | 04fde8e9dde64ad73da04d39fe9419f1 | version 3, 22 December, 04:46 PT |
| `blind_reconstruction_C.md` | edaf373caa6a019765c1ce4b09cb19d4 | **final version, 22 December, 06:07 PT.** Earlier versions: fbac85e0eb6bc15c6e029c442d2ab87c (05:32 PT, the version read for the record of 05:37 PT), 3cf0784db35a426bd927bd769e3e2e9f (05:48 PT). In Sections 1–10 the final version differs from the one of 05:32 PT only in the head and in Section 0, in one letter of the notation (Section 5) and in the three clarifications in Section 10 named above; Section 11 is new, Section 12 (literature) is added |
| `blind_statements_A.md`, `blind_statements_B.md` | 50b44ad6daad877acf38352183a87c35, 7572db825036268adc57eee138b1d724 | statements for the readers |
| `blind_hints_B.md`, `blind_hints_B2.md` | af5f4ce5a9eb62055ea0a3ffee7cca59, d43c7380f66c7d4a9f8325401c403296 | hints of level 2 |

`code_A/`, `code_audit_A/`, `code_audit_B/`, `code_blind_A/`, `code_blind_B/`, `code_blind_C/` are evidence only; no statement depends on them.

## The checks of the counterexample
- **Author.** The counterexample was found by the blind reader of the positive half; so for (b) and for the statement on all cubes he is the author, and reader B, reader C and audit B are the checks.
- **Reader B (level 2, first hints at 01:34 PT).** Claim A by a different walk between two ends and one direction per exit. Proposition 3 (one operator). He had seen the audit file of 21 December before the task and knew the positive range, but nothing about the counterexample.
- **Reader C (level 2).** One hour without hints; `blind_hints_B.md` at 03:38 PT, `blind_hints_B2.md` at 04:06 PT (statements of the main steps, no proofs). Known from the hints: the walk with two companions, the chains, the exit condition, and for all exponents the remark on extra steps and on the difference `hA - gB`. All proofs are his own. Different from the original: nothing leaves `Q_0` (absorption at the last exit); the additional steps stand at the beginning of every visit, with variance `π^(2θ)`, `1/p' < θ < 1/q`; the exit kernel contains an extra ball that carries the difference `hA - gB`. For all cubes (no hints): fluxes sorted by pairs of levels, and "gates".
- **Reader C, truncations (question D).** The hints contain nothing on it. The statement sheet gave it as an open question together with the range `σ <= d/(d-1)`; the reader knew the positive theorem only for `σ <= 1 + 1/d` (`blind_statements_A.md`). First result (05:03 PT): `σ <= 1`. Theorem D was found at 06:02–06:05 PT, after his literature search of 05:52–05:58 PT, in which he read the published Cotlar inequality without buffer (Martikainen–Mourgoglou–Tolsa, Theorem 3.1, with its proof). He had not opened `constructor_A.md`, `constructor_A2.md`, the audits, the sheet or the paper.
- **Recorder of 05:37 PT.** The author of the audits A and B; so this is not a further independent check. He read Sections 3–10 of `blind_reconstruction_C.md` line by line and found no error. Own tests: the nine compatibility conditions of the exit kernel and the horizontal fluxes (symbolic), the moment bounds of Lemma 3 (uniform in the length of the walk inside the window for `θ`, lost outside), the flux identity (10.2) and the ray kernels of Section 10 (random finite models, defects of size 10⁻¹⁴).

## The truncations: comparison of the proofs (22 December 2026, 06:10–06:19 PT)
*Statement.* `K` standard, not necessarily bounded, `δ > 0`; `T_δ` has a `(p,q')`-accretive system and `(T_δ)*` a `(q,p')`-accretive system, not buffered, dyadic cubes, constant `C_1`; `σ <= d/(d-1)` if `d >= 3`. Then `||T_δ|| <= C(d, α, p, q, C_K, C_1)`. All three proofs below treat each `δ` separately and use the systems for this `δ` only, so "for every `δ`" and "for one `δ`" are the same statement. The endpoint `σ = d/(d-1)` is included in all of them.

| | `constructor_A2.md` (Lemma 3, Proposition 2, Section 3) | report C (Lemmas 4 and 5, Theorem D) | paper (Section 2; from `blind_reconstruction_A.md`) |
|---|---|---|---|
| What is changed | `β_R` is multiplied by a Lipschitz function `η` | `b_S` is restricted to a set `G` | `b_Q` is multiplied by a product `φ_1(x_1)…φ_d(x_d)` and becomes buffered |
| Bad places | cubes `P` in which the p-th power of `b¹` plus the q-th power of `b²` has a large mass compared with `ℓ(P)` | cubes in which the interaction of the two functions at the scale of the cube is large | slabs `x_j ∈ O_j` in which one function is concentrated |
| Why they are few | disjoint triples (covering lemma) | `∫ (Mb¹ · Mb²)^((d-1)/d) <= C` | maximal theorem on lines |
| The rest | level sets of `F`; at the endpoint a factor `ω` gives the sum over the scales | two geometric series under the same integral | fractional integral of order one in `R^(d-1)` |
| Then | Cotlar inequality without buffer for `T_δ`, levels `ε >= 8√d δ`; crude bound below | the same for all `ε >= δ` at once | buffered systems for `T_δ`, Cotlar inequality of HN |
| Last step | HN Theorem 2.13 for the smooth truncation | the same | the same |

*Result.* All three are correct. `constructor_A2.md` and report C have the same main idea, found independently: a distance to the boundary in which the bad cubes cost nothing. The selection of the bad cubes and all estimates are different. The proof of the paper is of another kind.

*One addition to report C, Section 11.* The proof of HN Theorem 2.13 assumes that the operator is bounded on `L^2`, without a bound (HN, Remark 3.3); for `T` with a bounded kernel, and for the smooth truncations, this is not clear a priori, and report C does not mention it. The remark in Section 3 of `constructor_A2.md` (in the paper: Remark 2.3) closes this: cut the kernel off smoothly at the distance `N`; the maximal truncations at most double, the constants do not depend on `N`, and `N → ∞`. With `v > 1` (possible, since `min(p,q,p',q') > 1`) Lemma 2.15 of HN is not needed.

*Who checked.* These comparisons are by reader C, now as recorder. For the proofs of the constructor and of the paper this is one more line-by-line reading by somebody who had not seen them before; for his own Section 11 it is not an independent check. The statement itself has the hostile audit A, both paper audits, and an independent proof. `code_blind_C/good_cut.py` tests Lemma 4 on a grid in the plane (evidence only): two touching spikes with `p = q = 1.1` cost 35.4 with a cut-off that depends on the distance to the boundary only, and 0.04 with the cut of the lemma.

## Fixes
- Audit A, Section 7: all done (sheet; errata of `constructor_A.md` and `constructor_A2.md`).
- Audit B, Section 9: fixes 4 (every `α ∈ (0,1]`) and 6 (limits of the counterexample) are on the sheet; fixes 1, 2, 3, 5 are explanations for `blind_reconstruction_A.md`; they are given in full in the audit, count as errata of that file, and are included in the paper.
- Readers B and C ask for no correction of a statement.
- Report C, Section 11: the addition on the a priori finiteness of the norm (section above). The report itself is not changed.

## Known and new
- *Known without buffer:* `σ <= 1` (Auscher–Yang; Auscher–Routin; Lacey–Vähäkangas); `p, q ∈ (1,2]`, `σ < 1 + 1/(d max(p,q))` (Martikainen–Mourgoglou–Tolsa for antisymmetric kernels; Merlo–Mourgoglou–Puliatti, arXiv:2610.40135, unrefereed, in general). For `d = 1` the latter is all `p, q <= 2`.
- *Black boxes:* HN Theorems 2.10 and 2.13, for the positive half only. The counterexample is self-contained.
- *New as far as we can tell:* the rest. Auscher and Routin expected a failure for exponents close to 1; this is right for `d >= 3` and wrong for `d <= 2`. No counterexample was found in the literature.

## Open variants (not part of the question)
For `d >= 3`, `σ > d/(d-1)`: the same test functions for all truncations `T_ε` at once (Martikainen–Mourgoglou–Tolsa, Theorem 4.6; Merlo–Mourgoglou–Puliatti, Corollary 1.5; our example violates this hypothesis); antisymmetric kernels; for `max(p,q) >= 2` (`d >= 4`) test functions on all cubes (proof with one check, see above).

## Recorded
Sheet N049 (`problem.tex`, `problem.pdf`), status solved; one line in `catalog/openness/B_riesz.md` (P085-Q1); note and table of checks in `paper/local-tb-unbuffered/STATUS.md`. The paper itself ("The local Tb theorem without buffer: the sharp range of exponents", final) is unchanged.

*Update of 06:19 PT:* sheet N049 (sentence on truncations, dyadic and all cubes, "What remains"; PDF rebuilt); `our_status` in the index; dated notes in `paper/local-tb-unbuffered/STATUS.md` and `REVISIONS.md`. The text of the paper is unchanged: its Theorem 1(b) has always been stated in the whole range, its Theorem 2 has the case of all cubes for `p, q < 2`, and the case `max(p,q) >= 2` with all cubes stays in its list of cases that are not treated.
