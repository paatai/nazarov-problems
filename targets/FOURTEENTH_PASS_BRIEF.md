Curated by Paata Ivanisvili

# Fourteenth pass: fresh constructors by area (launched about 12:50 PT, Monday 21 December 2026)

## Why this pass
The passes since midnight worked almost only on the nodal block, on sheets that were already half. Most of the 74 open sheets were
screened by planners as "research-level" and never attacked. This pass gives them to fresh constructors, one per area, who choose
their own target after a short triage. The goal is a **definite, checkable result**: a full answer, a counterexample, a theorem in a
natural special case, a sharp equivalence, or a correction of the question that is then settled. A small complete theorem is worth more
than an ambitious attempt with a gap.

## Timetable (Pacific Time)
- Triage: at most 20 minutes. Read the sheets of your list (statement, previous results, what remains), pick one target, and write the
  choice with the reason into your folder. You may switch once if the first choice fails quickly.
- Report complete by 14:20; hard deadline 14:45. The checks (a fresh hostile audit and a blind reconstruction) need about 75 minutes,
  and nothing can be recorded after 17:30.
- Save early: create the report file as soon as the target is chosen, and extend it as you go.

## What counts as a good target
1. The statement is on the sheet, or it is a clear step towards it that a specialist would accept as progress.
2. You can see the whole proof, or a finite computation that can be made rigorous, within the time.
3. It is not already in the literature. Check first: the sheet's "Previous results", then a real search (arXiv listing and full texts,
   web search, OpenAlex/Crossref citations of the source). Say exactly what you searched. If it is known, say so and move on.
4. Red sheets (no progress yet) are preferred over half sheets, and a complete answer over a partial one.

Not allowed: N032, N038, N063, N086, N122, N169, N186, N197, N200, N201, N213; any explicit-constant chasing (improving a numerical
constant is not a target unless the question is exactly about its sharp value); any problem for which the sheet records an unrefereed
claim of a full solution, unless your result is independent of that claim and still new if the claim is right.

## Files and rules
- Create **one new folder** `targets/<slug>/` (short descriptive slug that does not exist yet) and write only there:
  `constructor_A.md` (the report) and, if needed, `code_A/`. No other file in the repository may be changed.
- No git write commands. Third-party papers and downloads go to /tmp, never into the repository.
- You may read everything in the repository except the files `blind_statements_A.md`, `blind_reconstruction_A.md` and `code_blind_A/` of
  targets that are still under review (`dini-threshold`, `highlevel-variance-order`, `bandlimited-upper-tail`).
- First line of every file: "Curated by Paata Ivanisvili". No names of technology companies, AI labs or AI products, no e-mail addresses.
- Numerics are evidence, not proof (at most 2 cores, `nice -n 10`), unless they are made rigorous (exact arithmetic or intervals, with the
  script saved and rerunnable).
- Read `targets/ROLES.md`, role "Constructor".

## Report format (`constructor_A.md`)
1. Title, problem id, times (PT, from `TZ=America/Los_Angeles date`), and a status line: PROVED / PARTIAL / OBSTRUCTION, with one paragraph
   that says exactly what is proved, for which hypotheses, and what is not claimed.
2. Claim ledger: every claim tagged [proved], [conditional on X], [numerical] or [failed].
3. Setting and precise statements, self-contained.
4. Complete proofs. Every inequality justified; every cited theorem stated with its exact hypotheses, a precise location (theorem
   number, version read), and a check that they hold here. No "clearly", no "standard" without a reference or a proof.
5. How the result bears on the question of the sheet, and what stays open.
6. Literature: what was read, what was searched, verdict KNOWN / NEW AS FAR AS WE CAN TELL for each claim, and fair credit for the method.
7. The steps an auditor should attack hardest.
8. Proposed sheet text: exact LaTeX for the N-sheet (statement, proof in brief, novelty and credit, what remains, bibliography entries with
   checked data).

If nothing works, deliver an OBSTRUCTION report: the most promising route, the precise missing lemma, evidence for and against it, and what
was ruled out. That is useful too; do not overclaim.

## Areas
- A: N155 and N156 (Bernstein's problem for |x|^p), dedicated constructor.
- B: weighted inequalities, Bellman functions, dyadic analysis (N002, N010, N012, N013, N016, N019, N021, N026, N027, N028; half: N029,
  N033, N034).
- C: Riesz transforms, rectifiability, reflectionless measures (N037, N040, N041, N045, N046, N049, N050, N054, N056, N058; half: N047,
  N051, N052, N053, N055, N060).
- D: convex and geometric analysis (N106, N113, N118; half: N104, N105, N108, N109, N110, N112, N114, N115, N116, N121, N123).
- E: uncertainty principles, lacunary series, large systems, approximation theory (N127, N128, N139, N148, N149, N150, N153, N157, N160; half:
  N125, N129–N134, N138, N141, N142, N144, N145, N147, N151, N161, N162, N223, N233, N234).
- F: probability, combinatorics, Hamming cube, self-similar measures (N188, N189, N190, N193, N194, N199, N202, N203, N206, N207, N212,
  N214; half: N187, N191, N196, N205, N210, N215, N218, N230, N235).
- G: random analytic functions, eigenfunctions, unique continuation, evolution equations (N073, N081, N084, N088, N091, N093, N097, N098,
  N164, N174, N183, N227; half: N062, N064, N066–N069, N076, N078, N080, N082, N083, N089, N099, N100, N165, N181).
