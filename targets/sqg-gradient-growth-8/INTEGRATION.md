Curated by Paata Ivanisvili

# INTEGRATION, N165, target sqg-gradient-growth-8 (what an exponent above 1 needs)

30 December 2026, 09:35 PT. Base: commit 6063bcad3 (the sheet, the paper and the openness file are unchanged since be0969b2f). N165 stays partial; no count changes. The texts for the records are in `records/` and `yaml/` of the package, with the places in `DONE.txt`.

## (a) problems.yaml, entry N165
*our_status:* one new passage before "Open:" (program `yaml/apply_fields.py`). *keywords:* "compression of level lines" added. Unchanged: short_title, progress and result (partial), literature_status, target (`sqg-gradient-growth-7`, because the bound for G comes from there), papers, status_refs.

## (b) Sheet N165
New subsection "Exponents above 1: what is needed, and what is missing" with Theorems C, D and E. Changed: the remark on the exponent 1 after Theorem A, the third open question, the line "Our progress", the list of the audit records, two references (Constantin–Fefferman 1993; Ju 2006; data from Crossref). 11 pages (before: 9). Theorem A, A′ and B are unchanged.

| sheet | constructor_A.md |
|---|---|
| Theorem C, consequence | Theorem D, Corollary, Theorem D′ |
| Theorem D | Theorem B |
| Theorem E | Theorem H |

## (c) Other files
`catalog/openness/F_operators_pde.md` (block P039-Q2, one line), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md` (two lines after the entry of `sqg-gradient-growth`), `targets/sqg-gradient-growth-7/INTEGRATION.md` (dated note), `paper/sqg-gradient-growth-2` (dated note in Remark 8.1 and in `STATUS.md`; `main.pdf` has to be built again, 13 pages). The first paper, `paper/sqg-gradient-growth`, needs no note: it does not speak about exponents above 1.

## (d) What is missing for an exponent above 1 (precise form)
1. A solution of the kind of Theorem H with a part that is not odd along the wall, so that Θ ≥ κ^μ, μ < β < 2/3 (strain κ^(−β)), on the fluid that arrives at the saddle O on the wall.
2. Condition (i) of Theorem D for this solution during the time log(1/κ)/S: near O the flow has to stay close to a saddle although the symmetry is broken, and the thickness of the front must not change too fast along the wall.
3. Known in this direction: the steady collision states have no exponentially growing modes (Theorem S, linearized equation without dissipation; existence only for the symmetric state).

## (e) What could not be done, and what to know
- All theorems of the sheet have both checks. Theorem H: level 2, and two lemmas on the steady flow (7.1, 7.2 of the earlier text) were used by the blind reader as given; they have no independent proof (`AUDIT.md`).
- The earlier text `uses_sqg-gradient-growth-6_constructor_A.md` contains other theorems that nobody has checked independently. Only Lemmas 7.1, 7.2, 7.4 and formula (7.6) are used and checked.
- The stronger form of Theorem H for every β < 1 is a separate package, if its checks are positive.
- No paper. If one is wanted: Theorems D, D′ and B are short, and their proofs are complete here; Theorem H needs also the four places of the earlier text, or the proof of the blind reader, which needs only two of them.
- The programs in `code_A/` (constructor) and `code_hostile/` (auditor) are copied; the integrator did not run them. They are illustrations and tests, not parts of proofs.
