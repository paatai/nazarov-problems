Curated by Paata Ivanisvili.

# Target `beurling-sharp` (N148, second request of the source)

Claim: a quantitative form of Beurling's theorem that is two-sided for every regular sequence, contains a quantitative form of Theorem A of the source (very lacunary classes), and has the order of Theorem B of part I (Nazarov–Sodin–Volberg) for regular quasianalytic sequences. It continues `targets/beurling-constructive`, whose two checks both named this gap.

- Statements for the blind reconstruction: `blind_statements_A.md` (level 1: statements only).
- Proofs: `constructor_A.md`.
- Status: under review. Nothing from this folder is on the sheet before a hostile audit and a blind reconstruction have passed.

## Verdict (21 December 2026, 17:21 PT): BOTH CHECKS PASSED

- Hostile audit: `audit_hostile_A.md` (md5 a5f70ad1d972394ea3cd90bc27bf89ef) of `constructor_A.md` (md5 4e77d7081b645e1c95d400187c09113a). No mathematical error; fixes F1–F7 on wording and credits.
- Blind reconstruction, level 1 (statements only): `blind_reconstruction_A.md` (md5 d74e8c26194eb257cdfe351f44e3ffcc). Q1–Q4 proved independently. Q5: valid; it adds that the upper bound for regular sequences follows from Theorem B of part I and Bernstein's inequality. This is said on the sheet.
- Label: solved in the following sense. A constructive proof for all sequences; a quantitative version for all sequences that contains Theorem A of the source with a rate and has the order of Theorem B of part I for regular sequences; two-sided for regular sequences up to the value of a constant, and for level sets of measure π for all sequences. The source does not define "sharp form". For irregular sequences and small level sets no matching lower bound is claimed, and the sheet says so.
- Not on the sheet: the statements S1, S2 in Section 6 of the audit (very lacunary sequences); they have one check only.
