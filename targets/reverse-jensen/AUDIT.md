Curated by Paata Ivanisvili

# AUDIT — target `reverse-jensen` (N174; seventeenth pass; 21 December 2026, PT)

## Constructor A
`constructor_A.md` (md5 63b746a5ef9836388625b5710d4a3920 at 16:27 PT). `code_A/` is evidence, unless the report says otherwise.

A probabilistic proof of the reverse Jensen inequality for conditioned processes with a quasi-metric Green function.

**Launched 16:17 PT:** hostile audit A (bc-2563ec70) and blind reconstruction A at level 1 (bc-784c020f; claims in `blind_statements_A.md`), due 17:25–17:30 PT. Nothing is recorded before both have passed.

## Hostile audit A (bc-2563ec70; 16:37 PT; `audit_hostile_A.md`, md5 e60165e21192de4ae31d2fec3bf081fe)
**VALID; no error in any proof.** Six small fixes: F1 class of processes and reference for the Doob transform, F2 meaning of "conditioned to hit y" when {y} is not polar, F3 wording, F4 credits (Bogdan–Hansen–Jakubowski 2013 and Bogdan–Jakubowski–Sydor 2012 for a monotone scale; Cranston–McConnell 1983), F5 search record, F6 text of the sheet.
Judgement on the question: SOLVED, with the sense of "probabilistic" stated.

## Blind reconstruction A, level 1 (bc-784c020f; 16:37 PT; `blind_reconstruction_A.md`, md5 5dbf2cb153c2afb42d619e4b5e03a706)
**P1–P4 VALID, with complete independent proofs by a different method** (Hölder's inequality deletes every N-th shell; after that each block of shells costs one factor; the supermartingale is a geometric mean of martingales). P5: no probabilistic proof of (1.10) found in print; correction: the symmetric case of P1 with an exact kernel is Theorem 3.1 of the source, proved there analytically.

## Coordinator's verdict (16:40 PT)
**VERIFIED** (hostile audit and blind reconstruction both passed). F1–F5 are applied to `constructor_A.md` (new md5 88477f00588ba6116b7629acde209674; the audited version had md5 63b746a5ef9836388625b5710d4a3920); F6 is the text of the sheet. Recorded on N174 as solved, in the sense of a supermartingale argument.
The earlier target `targets/conditional-gauge-proof/` is superseded.
