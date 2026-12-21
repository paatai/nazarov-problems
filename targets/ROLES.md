# Attack protocol (hard-math-attack) and role instructions

Repository root: `/workspace` in the first run; `/agent/repos/nazarov-problems` in the continuation run (from Dec 20, 2026). Each target lives in `targets/<slug>/`. **Subagents never run git write commands**; they write only
inside their own target folder, in the file(s) named in their task.

## Continuation run (from Dec 20, 2026): changes to the rules below
- Disclosure sentence: every NEW PDF (paper or problem sheet with new progress) states that the proof was generated using Grok Bot
  using Grok Build. In papers, the unnumbered Acknowledgments subsection reads exactly: "The proofs in this paper were generated using
  Grok Bot using Grok Build." (This replaces the earlier acknowledgment sentence for new papers and new versions.)
- Everything else below is unchanged: hostile audit + blind reconstruction before anything counts as proved; author line exactly
  "Curated by Paata Ivanisvili"; no constant chasing; no company names or company e-mail addresses in any file.

## Files of a target
- `NOTE.md` — the locked note, maintained by the coordinator: precise statement with citation, known results with exact exponents,
  case split, forbidden/false routes, and a claim ledger in which every claim is tagged
  **[proved]** (with pointer to a written proof), **[conditional on X]**, **[numerical]** (evidence only, never proof), or **[failed]**.
- `constructor_A.md`, `constructor_B.md` — independent first-pass attacks (different mechanisms; no reading of each other's file on the
  first pass).
- `killer.md` — attempts to refute crucial lemmas / proposed statements (counterexamples, sharpness examples, sanity checks).
- `computation.md` (+ `code/`) — numerics testing lemmas or conjectural inequalities. Numerics are evidence, not proof.
- `literature.md` — novelty check of every partial result we might claim: is it already known (search citing works, arXiv, surveys)?
- `AUDIT.md` — hostile audit(s) and blind reconstruction(s), each with a verdict VALID / INVALID / VALID WITH FIXES, the version of the
  claim audited, and the list of issues.

## Standards (from the brief)
Nothing is "proved" until (a) a hostile auditor tries to break it and (b) an independent fresh agent does a blind reconstruction
from the original hypotheses only, and both rate it VALID. Both are recorded in `AUDIT.md`. Check every cited theorem's exact
hypotheses. Never overclaim. Replace "can't prove it" with the smallest concrete missing lemma, and attack that.

## Role prompts (summaries; the coordinator expands them in each task message)
**Constructor (A or B).** Attack the precise statement in `NOTE.md` with the mechanism assigned (A and B get genuinely different
mechanisms). Produce either a complete rigorous proof / counterexample, or a partial result that is genuinely new, or the smallest
concrete missing lemma together with evidence for and against it. Write full proofs (every inequality justified, constants tracked,
cited theorems stated with hypotheses). Tag every claim [proved]/[conditional]/[numerical]/[failed]. Do not read the other
constructor's file on the first pass.

**Killer.** Try to break the crucial lemmas and the proposed statements: search for counterexamples (analytic and numerical),
degenerate cases, hidden quantifier problems, wrong constants. Report each lemma as SURVIVES (with what was tried) or KILLED (with the
counterexample, verified).

**Computation.** Write and run code (Python with numpy/scipy/mpmath/sympy; install what you need with pip) to test lemmas, find
extremizers, estimate constants or exponents. Save code in `code/` and results in `computation.md`. Report precision and what the
numerics do and do not show.

**Literature.** For each claimed partial result decide whether it is already known (citing works via OpenAlex
`filter=cites:<Wid>`, arXiv search, WebSearch, surveys). Report KNOWN (citation) / NEW AS FAR AS WE CAN TELL (searches done).

**Hostile auditor.** You are a skeptical referee whose goal is to find a fatal error. Read the claimed result and proof line by line.
Check every inequality, every limit interchange, every cited theorem's hypotheses, every quantifier, every constant. Try special
cases and numerics. Verdict: VALID / VALID WITH FIXES (list the fixes, all must be minor and fully specified) / INVALID (state the
gap precisely). Append to `AUDIT.md`.

**Blind reconstructor.** You receive only the original hypotheses and the claimed conclusion (level 1); if level 1 fails you may
be given the statements of the key lemmas without proofs (level 2) — record the level. Reconstruct a complete proof independently,
then compare with the written proof. Verdict: VALID (independent reconstruction succeeded and agrees) / INVALID (found a problem) /
INCONCLUSIVE (could not reconstruct). Append to `AUDIT.md`.

## Owner directive on constants (2026-12-10 04:40 PT)
Do not chase explicit constants and do not spend compute on them. No new runs to improve, re-derive or interval-certify constants unless a constant is essential to
the truth of a main result (for example an absorption inequality or a certificate without which the theorem is not proved). Qualitative statements with any
constant are enough; existing verified constants may be quoted as they are. Put the effort into the main open problems and into the audits and blind
reconstructions that main results require.

## Writing rule
Never write company names (technology companies, AI labs, their products or email domains) in any file. Refer to such works neutrally, e.g. "an unrefereed 2026 preprint". Author line on any paper or note (`\author`, PDF `pdfauthor` metadata, README/REPORT 'by' lines, and citations of the project's own papers): exactly "Curated by Paata Ivanisvili" — no affiliation, address or e-mail. (Citations of published works that Paata Ivanisvili co-authored keep their normal form.) In `amsart` write `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` so the class does not capitalize it, and set `pdfauthor={Curated by Paata Ivanisvili}`.

Exception (owner directive): every paper ends with an unnumbered Acknowledgments subsection containing exactly the sentence "This work was done with Grok Bot and Cursor agents." (once), and the README intro reads "A public collection of open problems found in Fedor Nazarov's papers, assembled by Grok Bot." These two sentences are the only permitted mentions of such names.

## Repository hygiene
Do not save third-party paper sources (arXiv TeX/PDF downloads) inside the repository except under data/src/ or data/pdf/ (git-ignored); put them in /tmp. Keep data files small (< 1 MB each); do not save large .npy/.npz arrays.
