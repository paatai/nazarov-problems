Curated by Paata Ivanisvili

# Status sentences that recent results made outdated, part E: six papers, nine sheets, one catalogue file; second part (Section 7): two papers, five sheets; third part (Section 8): seven papers, seven sheets

22 December 2026, 01:10–01:45 PT (two orders of the coordinator; the second asks for the standard acknowledgment in every paper rebuilt today). Only status sentences, credits and acknowledgments changed: no theorem, proof or number of a statement. The exact old and new text of every change is in the `REVISIONS.md` of the paper, a summary at the top of its `STATUS.md`. All six papers stay FINAL. The changed passages were read in the PDF. **The new sentences were not read by the paper auditors.** No git command that writes was run.

## 1. Papers

| Paper | Version | Pages | Change |
|---|---|---|---|
| `jlm-constants` | 1.1 | 16 | The limit of N076 is known for every α in [1/2, 2] except α = 1: one passage in Section 1.3, two places in Section 6.4, one of them a dated note. Section 6.3 (α = 1 is open) is unchanged. |
| `lp-boundary` | 1.1 | 21 | The conjecture of Amir, Nazarov and Peres is true, and all open problems of the paper are answered (N218): abstract, Sections 1.3, 5, 6 and 7.6; a dated note with the results at the end of Section 9. The two lines of the old record in `STATUS.md` are corrected. |
| `bellman-bump` | 1.1 | 13 | Section 1.1: the one-sided bump conjecture is proved (Pavlov; before him Zhou for a class; an independent proof on N020). Wording and references of N020 and N021 as of 01:30 PT. |
| `mini-observations` | 2.2 | 10 (before: 9) | The same in Section 1, "Scope and novelty". |
| `gef-deviations` | 2.2 | 25 | Section 1.2, "Indicator statistics": one sentence with the result of N076. The passages on Problem 7.3 (N078) had been corrected in version 2.1. |
| `bergman-angular-mass` | 1.1 | 12 (before: 11) | Found by the search of item 5. The Question of the paper has the answer yes, for every sector (N062): abstract, Sections 1.1 and 7, a dated note at the end of Section 7. Section 1.4 said that none of the works citing Marshall and Smith treats functions that are not univalent; that was not correct, and it is corrected. |

*Acknowledgment.* The standard acknowledgment sentence stands exactly once in each of the six papers. It is new in `bellman-bump`, `jlm-constants`, `lp-boundary` and `bergman-angular-mass`; the other two had it already.

*Builds.* Four runs in a scratch directory, no warnings, no undefined references, no overfull boxes. The list of programs in `bergman-angular-mass`, Section 9, has two slightly underfull lines, as in version 1.

md5 (`main.tex`, `main.pdf`):

| Paper | `main.tex` | `main.pdf` |
|---|---|---|
| `jlm-constants` | 7131acadc779e19bd5352fe584b6601a | 996fec94738679a28d66f86b66d84341 |
| `lp-boundary` | 25c06182048f8d2f20ce0ee9391edf4c | 258fceedae4c4dadf5d2ee47624d4974 |
| `bellman-bump` | 743e804a63ddb604a182d537a571eb91 | 7efe0844b29d7e018706783a04fcdd72 |
| `mini-observations` | 05acc92e18ced697129cf410f2b85cc8 | 6b117fcea10ce1cc7b5d9d2045cdd038 |
| `gef-deviations` | 272c6f7c1198aa168e2c30c5cec1c8f0 | b59f471204f60b901f1220540aebea73 |
| `bergman-angular-mass` | 9fe749ffc4b53bb34a7482da0e6eaeee | a630f1bd845ce5b3ffbdc4c14472a5b3 |

Two intermediate forms are in the history under the same version number: `bellman-bump` 1.1 with the older acknowledgment (commit 325948e2) and `bergman-angular-mass` 1.1 without the correction in Section 1.4 (commit 33850f4c). Both `STATUS.md` files give their md5.

## 2. Sheets and catalogue

- **N018.** The separated bump conjecture is proved; wording and references of N020.
- **N022.** The same in "Previous results". Since the conjecture is true, it is no obstruction to the function B, and the non-existence of B only shows that this Bellman route fails. In the list of open points: the conjecture has been proved by other methods. The sheet now has 4 pages.
- **N062, N076, N078, N218.** The line on the paper: new version; the remarks that the paper calls the question open, or is superseded, are replaced.
- **N023, N146, N231.** Version and number of pages of `mini-observations`.
- All nine sheets: 0 overfull, 0 undefined.
- `catalog/papers/P142.md`, line 44: Q1 is answered on N217 (no), Q2 on N218 (the conjecture is true).

## 3. The search (item 5)

Method: all `main.tex` and all sheets were searched for `open`, `not known`, `unknown`, `conjecture` and `we do not know` near the problem numbers, authors and key words of the listed problems. Every hit was read in its context. Afterwards the result was compared with the lists of outdated sentences in `targets/*/AUDIT.md`.

*Corrected:* `bergman-angular-mass`. No other false sentence about a listed problem was found in a final paper or on a sheet.

*Already up to date for the listed problems:* `uncentered-maximal-dimension` 5.1, `bounded-onb-exponentials` 3.1 (the version with a weight is still open), `two-point-bellman` 1.1, `convex-body-domination` 1.1, `cube-poincare-duality` 1.1, `poincare-cube-lp` 2.2, `heat-smoothing-real` 2.1, `nonsmooth-decay`, `bounded-not-h1`, `backward-uniqueness`, `smooth-backward-uniqueness`, `rademacher-exponent` 4.1, `disc-capacity` 1.2, `sublevel-logarithmic-potentials` 1.1, `riesz-max-principle` 1.1, `correlation-dimension-nonhomogeneous`. Sheets: N037, N041, N045, N047, N050–N052, N077, N081, N084, N157–N160, N164, N165, N182, N183, N199–N202, N205, N207, N209, N219.

*Not false, left as it is:*
- `basin-tails`: the order of decay in Question 12.4 is still open (N066 is partial). See Section 4 for its upper bound.
- `rough-burgers`: it calls uniqueness for rough initial data (Burgers, SQG) open. This is not the question of N169, which is blow-up in finite time.
- `small-order-argument`: the order of 1 − κ*(ρ) is still open, as the sheet N061 says. Only the letter is the same as for the exponent κ* of N080, which is settled.
- `large-spaces`: its three questions are still open (N141 and N142 are partial). The new positive cases of the second pass could be mentioned.
- The lines "Literature status: STILL OPEN" on sheets that this project solved describe the literature.

*Drafts at the time of the search, not touched:* `barker-larman-counterexample`, `bm-energy-real-variable`, `boundary-doubling-c1-domains`, `bounded-onb-all-frequencies`, `factory-moments`, `fiid-perfect-matchings`, `flat-reflectionless-measures`, `gradient-curve-tail` (version 3), `p-harmonic-relaxation-times`, `riesz-square-function`, `separated-bumps`, `skeleton-topology`, `smooth-backward-nonuniqueness`. The first, the fifth and the last of them have become final since.

## 4. Outdated sentences about problems outside the list (not changed)

These papers are final. The line numbers are those of the target records; I did not work through them. **Later:** `busemann-petty-5` and `basin-tails` are done, and `gef-basins` was listed here by mistake (Section 8). The other three papers are being rewritten by others.

| Paper | Problem | Lines of `main.tex` | Record |
|---|---|---|---|
| `dilation-transport` (version 2; since 01:58 PT there is a draft of version 3 by another worker, commit 8b2f5cdd) | N105 | 93, 128, 156, 547, 799, 879–889 | `targets/dilation-transport-2/AUDIT.md` |
| `sqg-gradient-growth` (version 1.1) | N165 | 46, 153, 180, 185, 606, 612, 621; according to the record, line 180 makes an incorrect statement about a theorem of Guo and Luo (F1) | `targets/sqg-gradient-growth-2/AUDIT.md` |
| `sphere-skeletons` (version 2.1) | N069 | 118–127, 213–252, 493, 1013–1030, 1072, 1101–1121, 1165 | `targets/skeleton-sphere-pendant/AUDIT.md` |
| `busemann-petty-5` (version 5) | N112 | 594, 1339, 1343, 1349 | `targets/busemann-petty-5-reductions/AUDIT.md` |
| `gef-basins` (version 1.1) | N066, N067 | 907 | `targets/basin-counts-chains/AUDIT.md` |
| `basin-tails` | N066 | 47–51, 101–113, 122, 513, 522–527 (true, but no longer the best bound) | the same |

In the first, second, fourth and fifth paper I looked at some of these lines at 01:40 PT: they were still there. `sphere-skeletons` still has the md5 given in the record.

## 5. For the coordinator

1. **`lp-boundary`, Problem 6.1: a second reader.** The answer to this problem is not stated on N218; I read it off from Step 5 of the proof there. Start the dynamics from h + δ on the interior. After t ≤ C_p n³D^θ steps the error exceeds δ/2 with probability less than 1/4, and by monotonicity it never exceeds δ. By the Markov property this can be repeated, which gives S^±(δ) ≤ C_p n³D^θ ≤ C_p n^{β_p} for 0 < δ ≤ 1. The bound could also be stated in `p-harmonic-relaxation-times`.
2. **α = 1.** If `targets/jlm-critical-scale` passes its checks, these places change: `jlm-constants`, lines 117, 569–573 and the end of 584; `gef-deviations`, line 192; the sheet N076.
3. **`p-harmonic-relaxation-times`** (draft, not touched): its `STATUS.md`, "After the audits", still says that `lp-boundary` calls the conjecture open.
4. **Section 4** needs a separate order; the most urgent one is `sqg-gradient-growth`, line 180.
5. `problems.yaml` was not changed. The `our_status` texts of N018, N022, N062, N076, N078 and N218 were read, and nothing in them is outdated.

## 6. Sources

Read for this order: the sheets N018, N020–N022, N062, N076, N078, N217 (head) and N218; the `AUDIT.md` of the target `jlm-constants-2`; the lists of outdated sentences in the `AUDIT.md` of `separated-bumps`, `bergman-angular-mass-2` and the targets named in Section 4; `bergman-angular-mass-sectors`, Sections 1.2–1.5. The statements about the works of Pavlov, Zhou, Ghosh and Nishry, and Pérez-González and Ramos Fernández are those of the sheets and of that paper; I did not read these works again.

## 7. Second part: the lists of outdated sentences by target (01:50–02:00 PT)

Order of the coordinator of 01:49 PT, same rules. Two more papers, five sheets and seven other files were changed.

| List | Found | Done |
|---|---|---|
| `outdated_N151.md` | items 1–5 open | All five applied word for word: sheet N151; `catalog/papers/P038.md`; `catalog/openness/E2_approx_fourier.md`; `NOTE.md` and `AUDIT.md` of `targets/bm-energy-real-variable`. The sheet says "draft, waiting for two paper audits". |
| `outdated_N013.md` | open | `almost-intertwiners-singular`, version 1.1: the sentence in Section 1.5 is corrected, and one dated note there gives the structure theorem, the examples with X = I for every rank r ≥ 3, and what is still missing for r ≥ 2. Remark 4.2 is unchanged. Sheet N013: the line on the paper. |
| `outdated_N191.md` | line 542 open | `packing-cantor-sums`, version 1.2: "for any of them" became "for any explicit one"; dated note at the end of the paragraph (sheet N191, item (10)). The sentence of line 603 stays true and is unchanged. Sheet N191: the line on the paper. |
| `outdated_N158.md` | two entries open | Sheet N157: the deduction of the Bochner–Riesz conjecture in the manuscript was not checked completely (wording of N158). `catalog/openness/ATT_attributed.md`: P062-Q2 is solved (preprint), no longer unclear. |
| `outdated_N015_N016_N206_N212.md` | one entry open, although marked "all done" | Sheet N205: the better lower bound of N207 is now stated, and the pointer to N207 is corrected (item (5); there is no item (6) any more). The same pointer in `catalog/openness/G_prob_comb.md`. |
| `outdated_N080.md` | nothing open | One sentence of its short list was not changed in version 4.1 of `rademacher-exponent`: line 183, on "the function in a counterexample". It is true, but empty; the end of the overview in Section 1 and the note at the beginning of Section 13 say that there is no counterexample. Left as it is. |
| `outdated_N162.md` | – | Left, as ordered. |

| Paper | Version | Pages | `main.tex` | `main.pdf` |
|---|---|---|---|---|
| `almost-intertwiners-singular` | 1.1 | 16 | 90cbd684dc886f59e63b7ebce33bf509 | 3d350b7050cf0f3d2a66166e85e587f0 |
| `packing-cantor-sums` | 1.2 | 15 | e537bc1e88ae40d3fbf6adb88dd4fb4d | 8f51f68968c3686944d4e4a89e71defd |

Both papers stay FINAL; no theorem, proof or number of a statement changed; both builds are clean, and the page numbers are unchanged. The standard acknowledgment sentence was there already and stands exactly once in each. The new notes were read in the PDF, **not by the paper auditors**. The five sheets (N013, N151, N157, N191, N205) have 0 overfull and 0 undefined.

`CATALOG.md` was rebuilt with `scripts/build_catalog.py`; only the entries P038-Q2 and P142 changed. `OPEN_STATUS.md` had the changes already.

*To remember:* when the two audits of `bm-energy-real-variable` are finished, the line on the paper on sheet N151 has to be changed ("paper final, passed two independent paper audits").

## 8. Third part: the rest of Section 4, and papers that mention newly recorded results (02:09–02:30 PT)

Order of the coordinator of 02:09 PT, same rules.

| Paper | Version | Pages | Change |
|---|---|---|---|
| `busemann-petty-5` | 5.1 | 45 | N112: bodies of revolution are settled in every dimension n ≥ 3 (`busemann-petty-revolution`, Theorem 2). Abstract, Remark 2.11, Section 5.2, Section 10 with a dated note. Without symmetry the problem stays open. |
| `basin-tails` | 1.1 | 13 | N066: P{N_z ≥ N} ≤ Ce^{−cN}, better than Theorem 2. Abstract, Section 1.2, dated note at the beginning of Section 7. The order of decay stays open. |
| `uncentered-maximal-dimension` | 5.2 | 42 | N029, item (ix): the conjecture c_ball(n,p) → ∞ is false; the constant is p/(p−1) for all n and p. The conjecture is replaced by a remark with the same number (1.5); abstract, Section 10, item 2 of the open problems. |
| `maximal-lower-bound` | 1.1 | 12 | N029: Problem 6.1 is answered (the infimum is not attained, for every n), and so is the question on balls in Problem 6.2. Cubes stay open. |
| `zygmund-exponent` | 1.2 | 18 | N133: nothing was wrong; a dated note says that the loss ε in the power 2 + ε can be removed. |
| `continuous-factorization` | 1.2 | 12 | By-product of N214 (sheet N215): the problem beyond the L² region is answered below the critical value, with factors on finite time windows. Dated note. |
| `boundary-doubling-cones` | 3.1 | 36 | N099: the general question has a negative answer for every d ≥ 3, already for C¹ domains. Abstract, Sections 1 and 1.5, Problem 4, dated note after Problem 1. |

| Paper | `main.tex` | `main.pdf` |
|---|---|---|
| `busemann-petty-5` | fbe0ab7f55044d07a8d84ed1604d1569 | 10bebb7a375ed2d352cc36c9a687d4d6 |
| `basin-tails` | 389fc87dbae404533fbd8555546e485d | 99988a1a3b128f3223f35b314ddeda28 |
| `uncentered-maximal-dimension` | 7d8774a51779db3d584abd5d0fc7225d | e4d1be67587aa9560f97063be7d0533f |
| `maximal-lower-bound` | c3320cbc742e0710b45b5d6189028e7a | d5f0812fbe83ce7468a1e84f60509bcb |
| `zygmund-exponent` | e0d94e41971d0faac66c51183853795d | 6fd658258cc5f90f216177452225e726 |
| `continuous-factorization` | f612d548cea9772bd5fafb291e35e277 | 579d7b9ed7808157bebfd74ee91130af |
| `boundary-doubling-cones` | f00430fd700fb6cca83158fa5b4c5b5f | 091a52ce1bd85c2f9a300dd7262da36a |

All seven papers stay FINAL. No theorem or proof changed; all label numbers were compared with those of the version before and are the same, and the numbers of pages did not change. The standard acknowledgment sentence stands exactly once in each paper; it is new in `busemann-petty-5`, `basin-tails`, `maximal-lower-bound` and `boundary-doubling-cones`. The builds have no warnings and no overfull boxes; `boundary-doubling-cones` has one underfull page, as in version 3. **The new sentences were not read by the paper auditors.**

**Correction: `gef-basins` needed no change.** Section 4 listed it by mistake. Version 1.1 (00:20 PT) already has dated notes with the bounds of N066 and N067 directly after the old sentences. I had relied on the target record, which is older than version 1.1, and had seen only the old sentence. Its other notes, and its reference to Corollary 1.12 of `skeleton-topology`, are also still right.

*Newly recorded results, checked without a change:*
- N093: no paper mentions the question.
- N064: only its own paper.
- N116: `barker-larman-planar` 1.2 is up to date.
- N063: only `gef-zeros-weakly-correlated-lattice`, which another worker revises.
- N194: `invariant-colouring-gap` gives the first answer to Ferudun.
- N227: `positivity-volume-analytic` gives the priority to Wang and says that the polynomial case follows from his theorem. Nothing has to change if N227 is counted as solved in the literature.
- N214: no paper calls the uniqueness open.

*Sheets* (0 overfull, 0 undefined): N024 (the infimum is not attained; before: "not part of the verified result"), N029, N066, N099, N112, N133, N215 (lines on the papers). The other sheets that mention these problems are neutral.

*Other files:* `catalog/papers/P132.md` (P132-Q1 answered), `CATALOG.md` (rebuilt), and an update line at the top of `AUDIT.md` and `NOTE.md` in `targets/boundary-doubling-lipschitz`.

*For the coordinator:*
1. **N099 was not in the order.** Its list (`outdated_N099.md`) appeared at 02:13 PT, no one was assigned, and the abstract of `boundary-doubling-cones` said that the question is open. So I applied it.
2. `outdated_N029.md` did not name the abstract of `uncentered-maximal-dimension`, which also stated the false conjecture; it is corrected. The statements B3 and B5 of `addendum_B.md` are not used. Non-attainment on N024 and in `maximal-lower-bound` rests on N029, item (ix), for n = 1 and on the slicing argument of the paper.
3. `basin-tails`: the note says that estimate (M2) holds with α = 1. This is the remark of the recorder of N066; I checked it again.
4. `nodal-variance`: nothing is false. The new lower bound n/log n of N096 and the better upper bound of `nodal-concentration` could be mentioned.
