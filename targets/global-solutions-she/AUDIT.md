Curated by Paata Ivanisvili

# AUDIT — target `global-solutions-she` (N214; sixteenth pass; 21 December 2026, PT)

## Constructor A
`constructor_A.md` (md5 210ea7c227a7c591c051ee8f3390dbb5 at 15:55 PT); `code_A/` (evidence, unless the report says otherwise).

Existence, uniqueness and attraction of global solutions of the stochastic heat equation in dimension d ≥ 3 for every average velocity, in the L² region, with convergence in probability.

**Launched 15:20–15:30 PT:** hostile audit A (bc-aec2ad9f) and blind reconstruction A at level 1 (bc-f9368290; claims in `blind_statements_A.md`). Nothing is recorded before both have passed.

## Blind reconstruction A, level 1 (bc-f9368290; 15:52 PT; `blind_reconstruction_A.md`, md5 180d9d8f55ae0eef1b45e8569723048c at the time of this entry)
**All five claims VALID, with complete independent proofs.** Credits that the sheet must give: existence of the global solutions is known (Kifer 1997; Comets–Cosco–Mukherjee 2020; Li 2026), special cases of the attraction for b = 0, and the strategy for weak disorder; the local limit hypothesis is in print only for the lattice.

## Hostile audit A (bc-aec2ad9f; first complete version 15:54 PT; `audit_hostile_A.md`, md5 481b1fb68176c3d069fccf27dd9cca54 at the time of this entry)
**Theorems 1, 2, 3 VALID; no fatal error.** Fixes F1–F11: the scope of the uniqueness statement (solutions that do not anticipate the noise, null set depending on the solution), credits, wording. The auditor adds four statements S1–S4 with proofs. The most important one is S3: almost sure attraction as t → ∞ fails for some sublinear data. They need a second check.

**Launched 15:57 PT:** check of S1–S4 by the reconstructor (`blind_statements_A2.md`, due 16:55 PT). The theorems are recorded together with what this check supports.

## Check of the supplements S1–S4 (bc-f9368290; 16:10 PT; section "Addition S1–S4" of `blind_reconstruction_A.md`, md5 7ff9f4ffdc9ebf8fac7c133d2f590d34)
**S1–S4 VALID.** Each has a complete own proof written before the auditor's proofs were opened; the auditor's proofs are correct. Two changes of wording: in S1 the constant c may depend on the whole noise; in S2 the comparison with the conditions of Li (arXiv:2611.08355) needs other equation numbers (the sheet now only says that Li uses conditions of this kind).

## Coordinator's verdict (16:20 PT)
**VERIFIED.** N214 is recorded as partial, with the supplements S1–S4 and with a note in the restatement of the conjecture that almost sure attraction as t → ∞ fails for some data of sublinear growth.
