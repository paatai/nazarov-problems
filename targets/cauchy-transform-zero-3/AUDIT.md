Curated by Paata Ivanisvili

# AUDIT: targets/cauchy-transform-zero-3 (problem N054)

29 December 2026, 11:53 PM PT, integrator. Both checks are finished; all claims are **verified**.

**Subject.** All finite complex measures ν in the plane, atoms allowed, with C(ν) = 0 |ν|-almost everywhere. A criterion through the square of the Cauchy transform; approximation with the same large atoms; masses of purely atomic solutions; sets; uniqueness.

| text | md5 |
|---|---|
| constructor_A.md (version 1, 11:15 PM PT) | 9e79c1aa2faeb55956be047d0c26e6de |
| errata_A.md (11:17 PM PT) | 07aa4c2141d64481ee3bcf69b3c35861 |
| audit_hostile_A.md (11:33 to 11:42 PM PT) | 2a9a4d62fe68929205238bb734e2f67c |
| blind_reconstruction_A.md (11:34 to 11:50 PM PT, level 1) | 2fef49f5aae2d4f1aae96630d4188141 |

## Verdicts, claim by claim

| claim | hostile audit | blind reconstruction | on the sheet |
|---|---|---|---|
| Theorem 1 (criterion (Q1), (Q2)) | VALID | PROVED; "if" needs no structure theorem | (I)(a) |
| Theorem 2 (approximation, same large atoms) | VALID | PROVED, with an absolute constant C in place of 14 | (I)(b) |
| Theorem 3 (masses) | VALID; (b), sufficiency, is O'Neil's | PROVED; (a) by a different proof (atoms placed one after the other) | (I)(c) |
| Theorem 4 (sets) | VALID, own numerical test of (b) | PROVED | (I)(d) |
| Theorem 5 (uniqueness) | VALID; for a non-empty family and a purely unrectifiable set it repeats the equation | PROVED; wording, see below | (I)(d), only the two statements on the set alone |

## Items of the hostile audit

No fatal and no major issue, no mathematical fix.

| item | content | carried out |
|---|---|---|
| 1 | errata E1 to E3; the masses in O'Neil's Theorem 8.1.1 are real by definition, so there is no conflict with the exception (1,1,ω,ω²) | sheet, "Novelty and credit for (I)" |
| 2 | sentence of Melnikov, Poltoratski and Volberg on infinite discrete measures | sheet, the same paragraph |
| 3 | compare their Theorem 3.1 | sheet, the same paragraph |
| 4 | A is the area measure | sheet: the approximate limit is defined with the area |
| 5 | (Q2) is the equation at the atom; for purely atomic measures the criterion adds nothing | sheet, (I)(a) and the final section |
| 6 | pointwise form of (Q1) ⇒ equation | sheet, (I)(a) |

## Correction of a wording (blind reader)

Theorem 5: a solution is by definition not 0, so "every solution … is 0" has to read "there is no solution …". The file `constructor_A.md` is kept as it was audited. The sheet does not have this phrase: it says "the equation forces ν = 0". No statement was found false, and no statement was changed.

## What kind of characterization it is

(Q1) is a local condition on (𝒞ν)²: near almost every point 𝒞ν takes two opposite values. For a density on a curve this is close to the equation, because C(ν) is the mean of the two boundary values. Its content is that no structure of ν is assumed; finite density, rectifiability and the principal value are conclusions. (Q2) is the equation at the atom. The hostile auditor writes: "the second sentence is answered for complex measures; the first one is answered only in the sense of a criterion."

## Vote on the status (30 December 2026)

Three readers were asked whether N054 is solved. They read the sources first, then the sheet in two versions (`vote/problem_P.pdf`, `vote/problem_S.pdf`). **Result: 2 to 1 for "partial".** N054 stays partial.

| reader | vote | certainty | report | md5 |
|---|---|---|---|---|
| A | solved, in the sense of a criterion | about 60 to 40 | `catalog/recheck/panel_N054_A2.md` | 11ed12ecbb5d5c8a1536a2fada4ad14c |
| B | partial | about 70 to 30 | `catalog/recheck/panel_N054_B2.md` | cd7f67523f795ed998adc4c56a1c38c8 |
| C | partial | about 65 to 35 | `catalog/recheck/panel_N054_C2.md` | cdebd1b71b1acf62411a87a6335c9954 |

*Reason of the majority.* The criteria test a given measure. They do not tell which measures there are. For a density on a rectifiable set (S) says that the linear term of the potential vanishes, and this is the equation; at the atoms (K) and (Q2) are the equation times a constant. Where the source and Melnikov, Poltoratski and Volberg have an answer (p. 297, p. 306 of their paper), it tells which measures there are.

*Reason of reader A.* There is an "if and only if" for every finite measure, without a hypothesis, and the sources name no form of the answer.

*What would change the vote.* B: for finite unions of disjoint real-analytic arcs, a condition on the arcs that decides whether they carry a positive solution, together with the solutions. C: a condition that decides which "folded combs" belong to positive solutions, or a theorem that excludes such a description in a precise class.

*Built into the sheet after the vote:* the status sentence (models: B and C); part (G) says for densities what part (I) says (C, remark 2); "free data" is explained by pp. 297 and 306 (C, remark 3; both pages compared with the journal version); the first open case (B); the class with an integrable maximal function is not described on the sheet (A, condition 2). The six votes of 22 December 2026 (`panel_N054_1.md` to `_3.md`, `panel_4.md` to `panel_6.md`) were "partial".

## Paper

`paper/pv-cauchy-complex-atoms`, version 2, 10 pages, final, passed two independent paper audits (30 December 2026): Theorems 1, 3, 4, 5 with complete proofs. Theorem 2 is not in the paper, because its proof depends on the approximation theorem of `targets/pv-cauchy-measures-3`, which is in no paper. For Theorem 1 (two steps of the direction "(Q1) ⇒ equation"), Theorem 3(a), the four masses in Theorem 3(c), and Theorem 4(b) the paper prints the proofs of the blind reader. The hostile auditor checked the constructor's proofs. So these printed proofs have been read by their author and by the integrator only; the paper auditors should begin there.

**Added on 2026-12-30, 15:27 PT.** The criterion of this folder (Theorem 1, the square of the Cauchy transform) is used in the proof of a theorem that describes all finite complex measures with C(ν) = 0 |ν|-almost everywhere: Theorem 2 of the sheet N054 (`targets/cauchy-transform-zero-8/AUDIT.md`, `targets/cauchy-transform-zero-9/AUDIT.md`; for measures with atoms the equation itself remains at every atom). For the label of N054 see the end of `targets/cauchy-transform-zero-8/AUDIT.md`.

**Added on 2026-12-30, 22:55 PT.** N054 is solved since 30 December 2026, 22:17 PT, as an open-ended question, for all finite measures, positive or complex; the label with its limits and all votes are at the end of `targets/cauchy-transform-zero-12/AUDIT.md`. The statements on the label above describe the state at their time.

**Added on 2026-12-31, 06:30 PT.** N054 is partial again, see the end of `targets/cauchy-transform-zero-12/AUDIT.md`. No theorem has changed.
