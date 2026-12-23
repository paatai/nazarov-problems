Curated by Paata Ivanisvili

# AUDIT — target `havin-log-integrability` (N128; sixteenth pass; 21 December 2026, PT)

## Constructor A (delivered 15:00 PT)
`constructor_A.md` (md5 93f84b24ab7dd072f8275785729f1b64 at 15:55 PT); `code_A/` (evidence, unless the report says otherwise).

Havin's question whether log(1+x) is allowed for all spectra of Zygmund type has a negative answer, even for sets with all nonzero differences distinct and smooth functions. Consequences for cyclic vectors of the bilateral shift and for part (i) of the conjecture in N127 (even exponents).

**Launched 15:20–15:30 PT:** hostile audit A (bc-166b8dbf) and blind reconstruction A at level 1 (bc-14068ebe; claims in `blind_statements_A.md`). Nothing is recorded before both have passed.

## Hostile audit A (bc-166b8dbf; 15:51 PT; `audit_hostile_A.md`, md5 2c18b9b3811dee3dc8d69f7bbd9dd735 at the time of this entry)
**All theorems VALID; no error in the proofs.** Fixes F1–F4 are editorial. The auditor adds the extension E1 from even p to every real p > 2 (Section 7 of the audit); the reconstructor checks it as an additional claim (`blind_statements_A2.md`, sent 15:53 PT, due 16:55 PT).

## Hostile audit A (bc-166b8dbf; `audit_hostile_A.md`, md5 2c18b9b3811dee3dc8d69f7bbd9dd735)
**Theorems 1–4 VALID.** Wording and credits only. Section 7 adds the strengthening E1: part (2) of the results for every real p > 2 instead of even p.

## Blind reconstruction A, level 1 (bc-14068ebe; `blind_reconstruction_A.md`, md5 a305255c57bf3de79c0a0bb722b56778)
**P1–P4 VALID, each with a complete independent proof** (blocks on sets with distinct differences, deep zeros by duality). P5: not found in print. **E1 VALID**, proved independently at level 1 (Bourgain's theorem in its existence form, a random affine map modulo a prime, an inequality of Remez type); afterwards the auditor's proof of E1 was checked and is correct. So E1 has two proofs.
Not accessible: the book of Havin and Jöricke (1994); this is said on the sheet.

## Coordinator's verdict (16:12 PT)
**VERIFIED.** N128 is recorded as solved (negative answer to the second half of Havin's question). E1 is used on N128 and on N127.
