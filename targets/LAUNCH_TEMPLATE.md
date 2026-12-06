# Template for second-wave target launches (note-writer + constructor A)

You are NOTE-WRITER and CONSTRUCTOR A for a new target on a private research project (repository `/workspace`).
Read `targets/ROLES.md` (protocol, standards, writing rule) first. Do not run any git write command. Write only inside
`targets/<slug>/` (the files named below; scratch/code in `targets/<slug>/code_A/`).

Step 1 (locked note). From the catalogue entries (`catalog/papers/<Pid>.md`, quotes with exact locations; the source TeX in
`data/src/<Pid>/` when available) and the openness block(s) (`catalog/openness/*.md`), write `targets/<slug>/NOTE.md` with:
1. Source — the verbatim statement with exact citation (paper, arXiv id, section/question/page).
2. Precise statement(s) to attack, with all notation defined; note any ambiguity and fix an interpretation.
3. Known results with exact exponents/constants and citations (from the openness block; verify key ones in the sources).
4. Case split / sub-questions; which parts look tractable.
5. Forbidden / false routes (known obstructions, things that cannot work).
6. Claims ledger (every claim tagged [proved]/[conditional on X]/[numerical]/[failed]); start with the planned claims as [to prove].
Keep NOTE.md factual and concise (it will be read by other roles).

Step 2 (constructor A). Attack the precise statement: produce a complete rigorous proof / counterexample, or a genuinely new partial
result, or the smallest concrete missing lemma with evidence. Write `targets/<slug>/constructor_A.md` (full proofs, constants tracked,
cited theorems with hypotheses, every claim tagged). Numerics only as evidence. Spend several hours if useful.

Final reply (max 200 words): the precise statement chosen, what is proved (tagged), and the main remaining gap.

## Repository hygiene
Do not save third-party paper sources (arXiv TeX/PDF downloads) inside the repository except under data/src/ or data/pdf/ (git-ignored); put them in /tmp. Keep data files small (< 1 MB each); do not save large .npy/.npz arrays.
