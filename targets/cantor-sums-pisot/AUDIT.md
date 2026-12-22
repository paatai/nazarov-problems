Curated by Paata Ivanisvili

# AUDIT — target `cantor-sums-pisot` (N190(b); seventeenth pass; 21 December 2026, PT)

## Constructor A
`constructor_A.md` (md5 a79b4edfca34d87e90c154733be5cac3 at 16:27 PT). `code_A/` is evidence, unless the report says otherwise.

Sums C_a + λC_b of central Cantor sets when 1/a and 1/b are Pisot numbers that are not both integers.

**Launched 16:17 PT:** hostile audit A (bc-f5ae8899) and blind reconstruction A at level 1 (bc-bf4711fb; claims in `blind_statements_A.md`), due 17:25–17:30 PT. Nothing is recorded before both have passed.

## Verdict (21 December 2026, 17:08 PT): VERIFIED (partial result on part (b))
- Hostile audit A (`audit_hostile_A.md`, md5 13a3bc67dc65f16e4f63b6bada662c7f): every lemma, theorem and corollary VALID; no step fails; fixes F1–F7 concern credits and the sheet text. Integer bases (Branch; the anonymous preprint 2612.02339, Theorem 3.2) and Theorem 5 (Newhouse; Astels) are known; the pairs that are not both integers are new as far as we can tell.
- Blind reconstruction A (level 1; `blind_reconstruction_A.md`, md5 a6aa68777693df2de64bc4f5c737611f): P1–P5 VALID with own complete proofs; no correction of the statements.
- `constructor_A.md` (md5 now 88f95288014825bf50e4115a508610f6): new Section 12 with the corrected credits; no proof changed.
- Checked once only, therefore not on the sheet: the three facts of Section 5 of the audit (the criterion cannot be improved for (1+√2, q); dichotomy for the null set; λ = 1 is out of reach of the method) and the numerical count of pairs.
Recorded on the sheet N190 and in `problems.yaml` (partial) at 17:08 PT.
