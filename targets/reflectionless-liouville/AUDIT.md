Curated by Paata Ivanisvili

# AUDIT — target `reflectionless-liouville` (N052 and N051; seventeenth pass; 21 December 2026, PT)

## Constructor A
`constructor_A.md` (md5 24edb823d33b20fa39773432b8f725f8 at 16:27 PT).

AD-regular reflectionless measures for the s-Riesz transform whose support stays within bounded distance of a plane are flat.

**Launched 16:25 PT:** hostile audit A (bc-1592fb5d) and blind reconstruction A at level 1 (bc-fa9a17ed; claims in `blind_statements_A.md`), due 17:40 PT. Nothing is recorded before both have passed.

## Verdict (21 December 2026, 17:14 PT): Theorems A and B VERIFIED; Theorem C known
- Hostile audit A (`audit_hostile_A.md`, md5 f7f581bd8c6711085188ccc328b3f399): Theorems A, B, C VALID; no step fails; a half-page proof of Theorem A (Section 4) replaces the two imported theorems and is on the sheet.
- Blind reconstruction A (level 1; `blind_reconstruction_A.md`, md5 ba1ff300e7d805d6f89d4a3699f6c348): P1, P2, P3 VALID with own complete proofs. Finding on the literature: P3 (non-integer s) is not new, since for s-AD-regular measures it follows from Jaye–Nazarov I, Lemma 7.1, and Vihtilä 1996, Theorem 5 (both quotations were checked by the coordinator in the sources). It is on the sheet under "Previous results" only.
- `constructor_A.md` (md5 24edb823d33b20fa39773432b8f725f8) is unchanged.
- Not on the sheet yet: the half-space theorem and the removal of the projection hypothesis (Section 5 of the audit, with an independent proof in `code_audit_A/supplement_blind_proof.md`); hostile audit B of these statements was started at 17:13 PT.
Recorded on the sheets N052 (item (4)) and N051 and in `problems.yaml` (partial, as before) at 17:14 PT.

## Verdict (2026-12-21 17:45 PT): the half-space theorem is VERIFIED

Statement: let μ ≠ 0 be n-AD-regular and reflectionless for the n-Riesz transform in R^d, 1 ≤ n ≤ d−1. If a linear function is bounded below on supp μ, it is constant on supp μ. So the closed convex hull of supp μ is an affine subspace V, and either dim V = n and μ = c·H^n on V, or dim V ≥ n+1.

- Proof 1: Section 5 of `audit_hostile_A.md` (md5 f7f581bd8c6711085188ccc328b3f399). Proof 2, independent, found from the statements alone (`code_audit_A/supplement_statements.md`): `code_audit_A/supplement_blind_proof.md` (md5 fab6ca299815ae953c5abfb4a7ea73c3).
- Hostile audit B of both proofs (`audit_hostile_B.md`, md5 4832bf52f72562c500024bfb21c7ea7a): Proposition 4, Theorem S, Lemma H, the statement on the convex hull and the alternative for dim V are VALID in both proofs. The statement for non-integer s is void, because no such measures exist (Jaye–Nazarov I with Vihtilä); it was deleted.
- Recorded on the sheets N052 (item (4), which now contains the earlier statement on slabs) and N051. Both stay partial. The removal of the projection hypothesis, announced above, is part of this theorem.
- Known before: the case n = 1 (Jaye–Nazarov classification, with an L² bound), and the effect of a half-space at a contact point (Vihtilä 1996; Cao 2026).
