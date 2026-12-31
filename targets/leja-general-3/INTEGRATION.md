Curated by Paata Ivanisvili

# INTEGRATION: target leja-general-3 (problem N162), 30 December 2026, 04:09 PT

N162 stays **partial**; literature_status stays PARTIALLY SOLVED; no count changes. Publish `with_B2/problems`, `with_B2/paper` and `targets/`. (`without_B2/` is the older version and is superseded; `work/` contains building parts. Neither is for the repository.)

## State of the checks

| On the sheet, item (b) | Hostile audit | Blind reconstruction |
|---|---|---|
| (1) outer boundary in a finite union of line segments (all polygons, letter T, crosses, polygonal graphs) | VALID WITH FIXES, built in | PROVED: main claim **level 2**, operator level 1. (Polygons without branch points: also level 1) |
| (2) outer boundary in disjoint C^{1,a} curves and arcs | VALID | PROVED, level 1 |
| (3) all uniformly perfect, uniformly disconnected K | VALID WITH FIXES | PROVED, level 1 |
| (i) curved C^4 edges in (1), marked "hostile audit only" | VALID WITH FIXES, built in | **none**: the blind statements exclude curved sides |
| (ii) Key Lemma (Corollary 6 of the paper), marked "not independently checked" | none | none |

The paper states its Theorem 1 for C^4 graphs, because its proof is written for them; STATUS.md tells the paper auditors that curved edges and Corollary 6 need their special attention. After two positive paper audits the marks (i) and (ii) on the sheet can be removed.

## (a) problems.yaml, entry N162

Take `with_B2/N162_fields.yaml`: our_status, papers, short_title, keywords change. `target` stays leja-general-2, because the audit record of the results (1), (2) of the old text is there. No other field changes.

## (b) catalog/openness/E2_approx_fourier.md, one line at the end of the block P129-Q1

- 2026-12-30, __:__ PT (project result, `targets/leja-general-3/AUDIT.md`): status word unchanged, PARTIALLY SOLVED. Polynomial growth of Λ_n for all τ-Leja sequences, 0 < τ ≤ 1, with x_j on the outer boundary F for j ≥ 1 (automatic for τ = 1), if (1) F is contained in a finite union of line segments, for instance for an L-shaped polygon, the letter T and every polygonal graph, or (2) F is contained in a finite union of disjoint C^{1,α} curves and arcs, in both cases with a Hölder continuous Green function; and (3) for all uniformly perfect and uniformly disconnected K, that is, all quasiconformal images of the middle-third Cantor set. Hostile audit (VALID or VALID WITH FIXES) and blind reconstruction for each case, of level 2 for the main claim in (1), of level 1 for (2) and (3). Method: hitting distributions of Markov processes as reference measures. With one check only: (1) for plane graphs with C^4 edges and without cusps. Open: general uniformly perfect K, already quasicircles, Lipschitz graphs and cusps. The lines above that call re-entrant corners and the letter T open are older.

## (c) catalog/recheck/LOG.md, one entry

- 2026-12-30, __:__ PT: **N162 (stays partial): polynomial Lebesgue constants for Leja points on all finite unions of segments, on C^(1,α) curves and on Cantor sets.** `targets/leja-general-3/`. *Checks:* hostile audit and blind reconstruction for each of the three cases; for the main claim on unions of segments the blind reconstruction is of level 2 (the reader received the statements of the key lemmas, without proofs), for the others of level 1. *New paper:* `leja-graphs-cantor` (30 pages, draft, two paper audits pending). *Settled:* the L-shaped polygon and the letter T, which the sheet named as the simplest open cases. *Fewer checks, marked on the sheet:* curved C^4 edges (hostile audit only); the Key Lemma of the source on curves and Cantor sets (not independently checked). *Open:* polynomial growth for general uniformly perfect K, already for quasicircles and cusps.

## (d) PROGRESS.md, one line

- 2026-12-30 __:__ PT — **N162 (stays partial): Leja points on every finite union of line segments (all polygons, the letter T), on C^(1,α) curves and on all quasiconformal Cantor sets have polynomial Lebesgue constants.** New substitute for the Key Lemma: hitting distributions of Markov processes for which log|Z_t − X| is a supermartingale for all X. Hostile audits and blind reconstructions (level 2 for the segments, level 1 for the rest). Paper `leja-graphs-cantor`, draft; package `integration/n162B`.

## (e) STATE.md, one clause for the list of new partial results of the fourth run

`targets/leja-general-3` (N162): polynomial growth of the Lebesgue constants of Leja points for all finite unions of segments, C^(1,α) curves and all uniformly perfect, uniformly disconnected sets; paper `leja-graphs-cantor`, draft (two paper audits pending). The list "Partial, still open in part" does not change.

## (f) Dated notes in earlier papers (proposal; not carried out)

`paper/leja-planar-sets`, open question (a): polygons with a re-entrant corner and the letter T are settled in `leja-graphs-cantor`. `paper/leja-complex`, Problems 10.2 and 10.3: wait until Corollary 6 has been checked.

## (g) Paper audits

Two auditors who did not write a hostile audit of this target. First points: STATUS.md of the paper.

## (h) Open points

- The remark of the hostile auditor that C^{1,1} edges are enough in (1) is not used.
- The blind report of B2 contains a simpler explicit operator for straight edges (its Section 1). It could replace a part of Section 5 in a later version, if curved edges are not needed.
- Sheet base: md5 f03953336da0d26beb7b1bf37b708bc2, commit 93936b192 of the branch (fetched for reading at 30 December 2026, 04:09 PT); the entry N162 of problems.yaml is the one from which the fields file was made.


---

# Second part: texts B5 and B6 (30 December 2026, PT)

Record: `AUDIT.md`, Sections 8 to 12. No label and no count changes through this part. Nothing from it is in a paper.

## State of the checks

| On the sheet | Hostile audit | Blind reconstruction |
|---|---|---|
| (b), paragraph "Points on all segments, small gaps" | VALID WITH FIXES, carried out | PROVED, **level 2** |
| (h), paragraph "The size of I_tau in the plane, and a limit of the method" | VALID (for greedy chains and weights) | PROVED, level 1 (for greedy chains and weights). The form with I_tau was written by the integrator and has no other reader |
| (j), criterion "no crowds" | VALID WITH FIXES, carried out (one real gap in the audited text) | PROVED, level 1, by another argument |
| (j), chain inequality; circle, tau = 1 | VALID | PROVED, level 1 |
| (j), tau-Leja sequence of the circle with crowds | found by the hostile auditor | no; read by the integrator |

The letter (i) is left out on the sheet, because (i), (ii) are used for parts of other results.

## Where the texts go

- `problems.yaml`, N162: one passage in `our_status` and three keywords. `target`, `papers`, `progress`, `result`, `literature_status` do not change.
- `catalog/openness/E2_approx_fourier.md`, block P129-Q1: one new last line. `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`: one entry each.
- Dated notes in `paper/leja-graphs-cantor/STATUS.md`, `paper/leja-complex/STATUS.md`, `paper/leja-doubling/STATUS.md`.

## Open points

1. The translation of Theorems 2 and 3 of B5 into bounds for I_tau (`constructor_B5_v2.md`, Section 7) needs one more reader before it goes into a paper. The same holds for Propositions X and Y in the hostile report on B6.
2. For quasicircles and tau = 1: does every Leja sequence have no crowds? For all tau: an average version with an almost linear dependence on the crowd constant.
3. A paper: Theorem 1 of B5 fits into a later version of `leja-graphs-cantor`; the rest would be a short paper on the Key Lemma in the plane.

---

# Third part: the text B7, an upper bound for all compact sets (30 December 2026, PT)

Record: `AUDIT.md`, Sections 13 to 17. No label and no count changes. N162 stays solved, the answer is no; the size of the growth is a question of our own.

## State of the checks

| On the sheet | Hostile audit | Blind reconstruction |
|---|---|---|
| "The best known upper bound", first part (all infinite compact sets) | VALID, with log(2 + L_N log N) in place of log(2 + log N) | PROVED, level 1, in the form of the sheet |
| the same, second part (uniformly perfect sets, exp(C log^3 n loglog n)) | VALID | PROVED, level 1 |
| result (c), last sentence (the window estimate with the new error) | no | no; `paper/leja-all-compact-sets`, Corollary 2(iv), one reader |

The version of the proof in the paper joins the two proofs and has one reader so far. The two paper audits should read it completely.

## Where the texts go

- `problems.yaml`, N162: five passages in `our_status`, the end of `short_title`, one more paper, one keyword. `target`, `progress`, `result`, `literature_status` do not change.
- `catalog/openness/E2_approx_fourier.md`, block P129-Q1: one new last line. `catalog/recheck/LOG.md`, `PROGRESS.md`: one entry each. `STATE.md`: the paragraph N162, and the list of drafts.
- `../leja-general-2/AUDIT_U.md` ("What stays open", no. 2) and `../leja-general-2/AUDIT.md` (Corollary 5): one dated sentence each.
- Dated notes in the final papers that name exp(C log^4 n) as the best bound: `leja-superpolynomial-uniformly-perfect` (Sections 1.3 and 9.2(b)), `leja-planar-sets` (after Corollary 5), `leja-graphs-cantor` (Section 1.5(a)).

## Open points

1. The true order of the growth for uniformly perfect sets. Is the factor log(1/delta_n) needed for general compact sets?
2. Connected sets: constructor B works on them. The criterion of the text B6 is not in the new paper and stays available for that work.

---

# Fourth and fifth part: the texts B8 (upper bound with log^2 n) and B9 (connected sets) (30 December 2026, PT)

Record: `AUDIT.md`, Sections 18 to 23. No label and no count changes. N162 stays solved, the answer is no.

## State of the checks

| On the sheet | Hostile audit | Blind reconstruction |
|---|---|---|
| "Connected sets", part (1): one continuum, one infinite tau_0-quasi Leja sequence, tau_0 = e^{-6} | VALID, five small remarks, carried out | PROVED, level 1, by another construction |
| "Connected sets", part (2): closed Jordan domains with analytic boundary, finite sequences | VALID | PROVED, level 1 |
| "The best known upper bound", bound for w_n'(x_k) and the bounds for uniformly perfect sets | VALID, five cosmetic remarks, carried out | PROVED, level 2 |
| the same, bound for Lambda_n without assumptions on K | short consequence, by the hostile auditor | - ; read by the integrator |
| the same, continua: the constant depends only on tau | yes, in the report on B9 | - ; read by the integrator |
| "Capacity zero" | a slightly weaker form | - ; one line from the theorem of `paper/leja-all-compact-sets` |

## Where the texts go

- Sheet N162: 15 replacements, among them the new subsection "Connected sets" and the new theorem on the upper bound; two of them are the texts D1 and D2 of the merge of `paper/leja-all-compact-sets`.
- `problems.yaml`, N162: `short_title`, `keywords` and passages in `our_status`. `target`, `papers`, `progress`, `result`, `literature_status` do not change.
- `catalog/openness/E2_approx_fourier.md`, block P129-Q1: one new last line. `catalog/recheck/LOG.md`, `PROGRESS.md`: one entry each. `STATE.md`: the paragraph N162.
- `../leja-general-2/AUDIT_U.md`, "What stays open", nos. 1 and 2, and `../leja-general-2/AUDIT.md`, last line: dated notes.
- Dated notes in `STATUS.md` of `paper/leja-all-compact-sets` and of `paper/leja-superpolynomial-uniformly-perfect`. The final papers themselves are not changed.

## Open points

1. Connected sets: tau = 1 and e^{-6} < tau < 1; quasicircles, closed quasidiscs, Lipschitz graphs, curves with cusps, for every tau. (Note of 30 December 2026: tau = 1 and e^{-6} < tau < 1 are settled for a suitable first point, sixth part below.)
2. The largest possible growth, for uniformly perfect sets and for continua: between "faster than every power for infinitely many n" and exp(C log^2 n (1+loglog n)^7). No lower bound with a rate is known.
3. Papers: B9 is suitable for a paper on connected sets, B8 for a short paper on the upper bound (it uses the exact chain of `paper/leja-all-compact-sets`).

---

# Sixth part: the text B10 (connected sets, Leja sequences with tau = 1) (30 December 2026, PT)

Record: `AUDIT.md`, Sections 24 to 27. No label and no count changes. N162 stays solved, the answer is no.

## State of the checks

| On the sheet | Hostile audit | Blind reconstruction |
|---|---|---|
| "Connected sets", part (1): one continuum, one first point, all Leja sequences | VALID, six cosmetic remarks, carried out | PROVED, level 1, by another construction |
| part (2): finite version | VALID | PROVED, level 1 |
| the computer-assisted inequality (F2), 2 <= s <= 60 | certified with ball arithmetic by the auditor; run again by the integrator | replaced by another argument with numerically computed constants |
| part (3): closed Jordan domains, tau <= e^{-6} (text B9) | fifth part | fifth part |

## Where the texts go

- Sheet N162: 6 replacements: head (two), "What remains in the literature", the whole subsection "Connected sets", open question 1, audit records.
- `problems.yaml`, N162: `short_title`, one keyword and two passages in `our_status`. `target`, `papers`, `progress`, `result`, `literature_status` do not change.
- `catalog/openness/E2_approx_fourier.md`, block P129-Q1: one new last line. `catalog/recheck/LOG.md`, `PROGRESS.md`: one entry each. `STATE.md`: the paragraph N162.
- `../leja-general-2/AUDIT_U.md` (vote; "What stays open", no. 1) and `../leja-general-2/AUDIT.md` (last line): dated notes. Dated notes in `STATUS.md` of four papers.
- `constructor_B9_v2.md`: dated correction on the range of Lemma 11 (`AUDIT.md`, Section 26).

## Open points

1. A continuum for which every first point is bad. Quasicircles, closed quasidiscs, Lipschitz graphs, curves with cusps, for every tau. A rate from below.
2. A paper on connected sets from B9 and B10. The program for (F2) has to be part of it.

---

# Seventh part: the text B12 with Lemmas 1 to 3 of B11 (a lower bound with a rate) (30 December 2026, PT)

Record: `AUDIT.md`, Sections 28 to 30. No label and no count changes. Sheet N162: nine replacements (head, open list, new paragraph "A rate", text after the theorem on the upper bound, open question 2, audit records). `problems.yaml`: two passages in `our_status`, one keyword. One line in `catalog/openness/E2_approx_fourier.md`, one entry each in `catalog/recheck/LOG.md` and `PROGRESS.md`, `STATE.md`, a dated note in `../leja-general-2/AUDIT_U.md`. Blind reconstruction: level 1, a second proof without the computer-assisted inequality.

---

# Eighth part: the text B13 (continua of bounded turning) (30 December 2026, PT)

Record: `AUDIT.md`, Sections 31 and 32. No label and no count changes. Sheet N162: five replacements (open list, new paragraph "Bounded turning", open question 1, audit records, one reference). `problems.yaml`: two passages in `our_status`, two keywords. One line in `catalog/openness/E2_approx_fourier.md`, one entry each in `catalog/recheck/LOG.md` and `PROGRESS.md`, `STATE.md`. Blind reconstruction: level 1.

---

# Ninth part: the texts B14 (first points) and B15 (closed quasidiscs) (30 December 2026, PT)

Record: `AUDIT.md`, Sections 33 to 35; completions: `CHANGES.md`. No label and no count changes. N162 stays solved, the answer is no.

- Sheet N162: ten replacements: head, text after the theorem on connected sets, list of open points, two new paragraphs "First points" and "Closed quasidiscs", one sentence in "Bounded turning", open questions 1 and 2, audit records.
- `problems.yaml`, N162: `short_title`, one keyword and three passages in `our_status`. `target`, `papers`, `progress`, `result`, `literature_status` do not change.
- `catalog/openness/E2_approx_fourier.md`, block P129-Q1: one new last line. `catalog/recheck/LOG.md`, `PROGRESS.md`: one entry each. `STATE.md`: the paragraph N162. `../leja-general-2/AUDIT_U.md`, "What stays open", no. 1: a dated note.
- Not taken over: the supplement of the constructor on the condition "no crowds" for quasidiscs (no audit).

Open points: all first points of one continuum; polynomial growth for each single quasidisc; a paper on connected sets.
