Curated by Paata Ivanisvili

# AUDIT — target `bellman-equation-solvability` (N012; seventeenth pass; 21 December 2026, PT)

## Constructor A
`constructor_A.md` (md5 f63d01f05211c063f54fc7f3c01c2dcf at 16:27 PT). `code_A/` is evidence, unless the report says otherwise.

When the interpreted Bellman equation of Nazarov, Treil and Volberg is necessary and sufficient for the estimate that it encodes.

**Launched 16:25 PT:** hostile audit A (bc-2a78473f) and blind reconstruction A at level 1 (bc-f976493b; claims in `blind_statements_A.md`), due 17:40 PT. Nothing is recorded before both have passed.

## Verdict (21 December 2026, 17:11 PT): VERIFIED
- Hostile audit A (`audit_hostile_A.md`, md5 edfd989292930c0de45e6b6063cfdc26): Theorems A–D VALID or VALID WITH FIXES; no fatal error. Fixes F1 (a test function that is only C^1), F2 (wording of (P3)), F3 (the answer: a solution need not give the estimate, and B need not be a solution), F4–F7 (closed domain in C(d), Burkholder, misprint in (3.11), credits) are in the sheet text.
- Blind reconstruction A (level 1; `blind_reconstruction_A.md`, md5 1ca372b1f5fbda24aef1ef7f12bcbea6): all claims VALID with own complete proofs; no statement needs a correction.
- `constructor_A.md` (md5 f63d01f05211c063f54fc7f3c01c2dcf) is unchanged and is to be read with the fixes of Section 8 of the audit.
- Checked once only, therefore not on the sheet: Proposition N of the audit (solvability of the equation whenever the estimate holds and all internal moves are admissible).
Recorded on the sheet N012 and in `problems.yaml` (solved, for the interpretation proposed in the source) at 17:11 PT.
