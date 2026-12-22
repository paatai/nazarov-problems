Curated by Paata Ivanisvili

# AUDIT — target `riesz-wolff-separated` (N041, N045 and N056; sixteenth pass; 21 December 2026, PT)

## Constructor A
`constructor_A.md` (md5 98cbbd21ef80bab3c63e7e4924ac9a89 at 15:55 PT); `code_A/` (evidence, unless the report says otherwise).

Boundedness of the s-Riesz transform implies the Wolff energy bound for measures on Cantor-type sets with large branching, for every 0 < s < d.

**Launched 15:20–15:30 PT:** hostile audit A (bc-e0aa010a) and blind reconstruction A at level 1 (bc-1738b200; claims in `blind_statements_A.md`). Nothing is recorded before both have passed.

## Hostile audit A (bc-e0aa010a; 15:54 PT; `audit_hostile_A.md`, md5 7f1f1445de5565915154d8b3ace3cd34)
**No gap in the proofs.** Fixes F1–F5: a wrong inequality in the examples (constants only) and the credits; the result is new only for 1 < s < d − 1, because outside this range it follows from known theorems. Three supplements with proofs: S1, the bound with μ(Q) in place of μ(3Q), which is exactly the inequality of the conjecture; S2, a proof of the
one-cell estimate without compactness; S3, examples with displaced cubes. Assessment: modest partial progress on N041 and N045; only a remark on N056.

## Blind reconstruction A, level 1 (bc-1738b200; 15:54 PT; `blind_reconstruction_A.md`, md5 f0361e001d16545cd9b15f5737b5fbb6)
**P1–P3 VALID, with complete independent proofs** (testing against the functions x − x_P, a second proof by quasi-orthogonality); the bound is proved with μ(Q), and for every Borel set in place of the cube, which confirms S1; the one-cell estimate is proved by symmetrization, without compactness (compare S2). **P4 (novelty) needs a correction:** symmetric Cantor sets with
the natural measure were treated by Mateu–Tolsa, Tolsa and Eiderman–Volberg for all 0 < s < d. The sheets say so.

## Coordinator's verdict (15:58 PT)
**VERIFIED.** Recorded on N041 and N045 as partial results (half, called modest on the sheets), with the bound in terms of μ(Q). The displaced cubes of S3 were checked by hand by the coordinator (gaps at least ℓ/(2m), diameters at most ℓ/(16m)). N056 stays "No progress yet" with a remark.

## Final versions of the two checks (entry of 16:22 PT)
`audit_hostile_A.md` md5 effc6d165aef081ae72f93e50a738198; `blind_reconstruction_A.md` md5 d3c16415c92894c015c85299fe59cbaf. Only wording and references changed after the verdict; the verdicts are the same. The sheet N045 now also names Section 5 of the audit as a source of the proofs.
