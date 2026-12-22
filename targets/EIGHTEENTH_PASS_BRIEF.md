Curated by Paata Ivanisvili

# Second 24-hour run: rules for constructors (from 19:00 PT, Monday 21 December, to 19:00 PT, Tuesday 22 December 2026)

## What this run is for
The goal is to **finish problems**: turn an open or half sheet into a full answer (proof, counterexample, or a complete characterization that settles the question as it was asked in the source). A partial result counts only if a
specialist would call it a real step. In earlier passes most time went into small extensions; here you have more time (see your task), so use it for thinking.

How the best results came about: read the verbatim question and the paragraph "Open" of the sheet, then ask with fresh eyes
1. Is there a **counterexample mechanism** that earlier attempts did not use (non-normality and pseudospectra, large multiplicity, lacunary or multi-scale constructions, random constructions, gluing, tensor powers, Baire category)?
2. Is there a **different function space, scale or normalization** in which the standard argument simply works?
3. Is the question, as it is asked, **weaker** than what earlier attempts tried to prove?
4. Is the answer a **short combination of two known theorems** from different fields?
Spend the first 30–60 minutes on at least three genuinely different ideas, test each on the simplest nontrivial case, and write down why each fails or survives. Only then fix the target.

## What counts
1. The statement answers the question of the sheet, or removes one of the items under "Open".
2. Complete proof, or a finite computation made rigorous (exact or interval arithmetic, script saved and rerunnable).
3. Not already in the literature. Check first (the sheet's "Previous results", arXiv full texts, web search, OpenAlex/Crossref citations of the source and of the key papers). If it is known, report the exact citation: a solution in the literature is also a
   useful result of your work.

Not allowed: improving numerical constants, unless the question is exactly about the sharp value; problems for which the sheet records an unrefereed claim of a full solution, unless your result is independent of that claim and still new if the claim is right.

## Files and rules
- Create **one new folder** `targets/<slug>/` (or use the folder named in your task) and write only there: `constructor_A.md` (the report) and, if needed, `code_A/`. No other file in the repository may be changed.
- No git write commands. Third-party papers and downloads go to /tmp, never into the repository.
- Do not read any `blind_*` or `audit_*` file of a target that is still under review.
- First line of every file: "Curated by Paata Ivanisvili". No names of technology companies, AI labs or AI products, no e-mail addresses.
- At most 2 cores, `nice -n 10`. Times in Pacific time (`TZ=America/Los_Angeles date`).
- Read `targets/ROLES.md`, role "Constructor".
- Save early and often. Do not edit the report after your final message, unless asked.

## Report format (`constructor_A.md`)
1. Title, problem id, times, and a status line: PROVED / PARTIAL / OBSTRUCTION, with one paragraph that says exactly what is proved, for which hypotheses, and what is not claimed.
2. A box **"Claims"**: the exact self-contained statements with all definitions and hypotheses, in a form from which a statements-only brief for a blind reconstructor can be copied.
3. Claim ledger: every claim tagged [proved], [conditional on X], [numerical] or [failed].
4. Complete proofs. Every inequality justified; every cited theorem stated with its exact hypotheses, a precise location (theorem number, version read), and a check that they hold here.
5. How the result bears on the question of the sheet, and what stays open.
6. Literature: what was read, what was searched, verdict KNOWN / NEW AS FAR AS WE CAN TELL for each claim, and fair credit for the method.
7. The steps an auditor should attack hardest.
8. Proposed sheet text in LaTeX (statement, proof in brief, novelty and credit, what remains, bibliography entries with checked data).

If nothing works, deliver an OBSTRUCTION report: the ideas tried, the precise point where each fails, the smallest missing lemma, and evidence for and against it. Do not overclaim.

## Final message
Under 40 lines: status, the exact claims, the main idea in three sentences, the weakest step, the literature verdict, and the md5 of the report.
