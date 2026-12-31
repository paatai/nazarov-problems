Curated by Paata Ivanisvili

# AUDIT: target cauchy-transform-zero-6 (problem N054, can all positive solutions be listed?)

**Setting.** 𝓢 is the set of all finite positive measures ν ≠ 0 without atoms with C(ν) = 0 ν-almost everywhere. The topology of 𝓢 is that of part (B) of the sheet: small motions of the plane and total variation. *Typical* means: for all ν in a dense G_δ subset. *Natural* data of a solution are data that do not change under a conformal map off a full continuum that carries no charge and on which the potential is constant.

**What is claimed.** (1) A dense set of solutions is listed, with unique parameters, by the end points and the masses of countably many disjoint arcs, which are chosen one after the other. (2) A typical solution has the whole plane as support (for solutions in a disc B: the closed disc), and no arc on which its density is bounded from below. (3) The folded comb with its gluing rule does not determine the solution: one and the same comb belongs to a solution ν_N for every full plane continuum N, and ν_N determines N; this happens in every neighbourhood of every solution. (4) For locally finite foldings with constant levels the comb with the gluing, together with the embedding of the glued surface, is a list; the comb alone determines the solution if and only if the complement of the embedded surface is removable (class N_D). (5) So no natural map separates the solutions up to z ↦ az+b, not even in one non-empty open set.

## Files

| file | md5 | what |
|---|---|---|
| constructor_A.md | d7c54028f539991e60976732fe53a38c | statements, scope (Section 0.1), proofs, as audited; `code_A/` |
| blind_statements_A.md | 365a04ccde311bc08eff04d214e33236 | input of the blind reader |
| audit_hostile.md | f0aa75f3357791a04ffc825fbeae114e | 03:07 to 03:37 PT, 30 December 2026; `code_audit/` |
| blind_reconstruction.md | a0b66a14fba04bdf4a7970d94030d59f | 03:08 to 03:26 PT, level 1 (from the statements alone) |

## Verdicts, claim by claim

| claim | hostile audit | blind reconstruction |
|---|---|---|
| Lemma 1 (𝓢 is completely metrizable) | VALID | PROVED |
| Lemmas 2, 3, 4 (new small arc; surgery; general position) | VALID | own versions (Lemmas A, E, D) |
| Theorem 1 (a), (b), (c) | VALID | PROVED |
| Theorem 2 (a), (b) | VALID | PROVED |
| Theorem 3 (a), (b) | VALID, second proofs of the two deciding points | PROVED |
| Theorem 4 (a), (c) | VALID (F2: "forest" in place of "tree") | PROVED |
| Theorem 4 (b) | VALID WITH FIXES (F3) | first clause PROVED; last clause false as stated, corrected clause PROVED |
| Theorem 5 (a), (b) | VALID WITH FIXES (F1: the examples of natural data) | PROVED |
| Section 0.1 (scope) | VALID WITH FIXES (F4: one sentence) | – |

**All claims have both checks,** Theorem 4(b) with the corrected last clause. Both readers found the same error there, with the same example (a slit that is glued to itself).

## Corrections (all carried out in part (M) of the sheet; the text `constructor_A.md` is the text as audited and does not have them)

| no. | place in constructor_A.md | correction | on the sheet |
|---|---|---|---|
| F1 | Theorem 5, list of natural data | the levels are natural up to one additive constant only; pairs of lines are natural if they end at the same *regular* point of the support (a point near which the support lies on an analytic arc). Counterexample to the first wording: the comb of Theorem 3 with K₀ symmetric, N a segment and N′ a disc. The proof uses Claim R of the audit: no regular point lies on N | (M)(d) |
| F2 | Section 6, Theorem 4 | "plane forest" (finitely or infinitely many trees), not "plane tree" | (M)(e) |
| F3 = blind reader | Theorem 4(b), last clause; Remark 1 | a different embedding with the same measure can only come from a rotation v ↦ v + v₀ that preserves H and the pairs *for almost every v*; "no symmetry for every v" is not enough (a slit that is glued to itself is invisible in the surface). Remark 1 (list without repetitions) holds if such slits are excluded | (M)(e) |
| F4 | Section 0.1 | Theorem 5(a) is a statement on the map ν ↦ D(ν), not on single solutions: a solution with finitely many arcs is determined by its plane tree, and these solutions are dense, too | paragraph after (M) |
| C1 | Section 6 | H is not −∞ on an interval | (M)(e) |
| C2 | proof of Theorem 4(a) | why the functions decrease on N: near ∞ all of them agree up to one constant | paper |
| C3 | proof of Theorem 2 | no theorem of Gołąb is needed; the condition ν(closed disc) ≥ r/k at all points of a continuum is closed | paper |
| C4 | remark on the line | Theorem 1 with real points gives supports equal to R | not used |
| C5 | wording | δ_n < 1/n belongs to the statement of Theorem 1(c); Theorem 6 of Ahlfors and Beurling is the reference for N_D | (M)(a), (e) |

**A stronger definition of "natural" (O1 of the audit), used on the sheet.** In ν ~ ν′ it is also asked that the potential is not smaller near N than on N. The measures of Theorem 3 have this property by construction, so Theorem 5(a) and its proof do not change, and more maps are natural. The audit proves that then almost no line of steepest descent ends on N. This proposition has one reader besides its author (the integrator); the sheet does not use it.

**O2 of the audit (not used at first; used since 30 December 2026, 06:00 PT, see the note at the end).** The auditor also has a proof that a typical solution has no hidden continuum of this kind. So for typical solutions the reason for Theorem 5(a) is absent. This has not been checked by a second reader; see `second_reader_O2.md` for the statement. The sheet only says that it is not known whether natural data determine a typical solution.

## What it means for the problem

A list by the comb alone is impossible for all positive solutions without atoms: one comb can belong to as many solutions as there are full plane continua, up to translations, and this happens near every solution. A list has to contain an embedding, or something that replaces it; for locally finite foldings (M)(e) is a list of this kind. Not excluded: lists in which one item belongs to several solutions; tests for a given measure; data that determine typical solutions. The label is not changed by this target; it is decided by a panel.

## Literature

Short searches of the constructor, of the auditor and of the integrator on 30 December 2026 found no statement of (1) to (5) for this equation. Precedents of the mechanism in (3): Hamilton (1991), Section 5; Leung (1996); Bishop (2007, 2014); Ivrii, Lin, Rohde and Sygal (2023); for (4) Ahlfors and Beurling (1950). They are credited on the sheet.

## Paper

`paper/pv-cauchy-gluing` (in preparation; draft with complete proofs, the corrections built in).

## Recorded

30 December 2026, 04:29 PT. Published in commit 467cfd55d (04:21 PT). Entered: `problems.yaml` (N054; its target is this folder now), `catalog/openness/B_riesz.md`, `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. N054 stays **partial** (last vote on version 2 of the sheet, 3 of 3; no vote on version 3 yet), literature status STILL OPEN; no count changed. *(Added later on the same day: three of three readers voted for "solved, as an open-ended question, for finite positive measures" on version 3 of the sheet, see `targets/cauchy-transform-zero-7/AUDIT.md`.)*

**Added on 30 December 2026, 06:15 PT: O2 of the audit is used now.** Both auditors of `paper/pv-cauchy-gluing` checked the proof that a typical solution has no hidden continuum, and each has an own proof; a third reader checked the printed one. It is Theorem 1.2(c) of version 1.1 of the paper (final, commit babe29bbb), and it is in (M)(b) of the sheet. So natural data, in the abstract sense, separate the typical solutions in 𝓢(B); explicit data of this kind are not known.

**Added on 30 December 2026, 10:27 PT.** N054 is partial again: the review of pull request #9 set the label back, because the problem includes complex measures; see the end of `targets/cauchy-transform-zero-7/AUDIT.md`.

**Added on 2026-12-30, 15:27 PT.** The complex measures are described now, too: Theorem 2 of the sheet N054 (`targets/cauchy-transform-zero-8/AUDIT.md`, `targets/cauchy-transform-zero-9/AUDIT.md`; for measures with atoms the equation itself remains at every atom). The question at the end of part (M) of the sheet, whether the comb of a typical positive solution has only one embedding, is answered: yes (Theorem B3+ in `targets/cauchy-transform-zero-9`). For the label of N054 see the end of `targets/cauchy-transform-zero-8/AUDIT.md`.

**Added on 2026-12-30, 22:55 PT.** N054 is solved since 30 December 2026, 22:17 PT, as an open-ended question, for all finite measures, positive or complex; the label with its limits and all votes are at the end of `targets/cauchy-transform-zero-12/AUDIT.md`. The statements on the label above describe the state at their time.

**Added on 2026-12-31, 00:07 PT.** Explicit data of the kind that this file calls unknown are known now: the folded comb of a solution, up to a rotation and an additive constant. It is natural in the sense of Definition 1.6 of `paper/pv-cauchy-gluing` (proof: `NOTE_natural_comb.md` in that folder, checked by one more reader; commit 80ec0e5d4), and for a typical solution in 𝓢(B) it determines the measure up to maps z ↦ az+b (Theorem 1.3(b) of `paper/planar-flat-surface-embeddings`).

**Added on 2026-12-31, 06:30 PT.** N054 is partial again, see the end of `targets/cauchy-transform-zero-12/AUDIT.md`. No theorem has changed.
