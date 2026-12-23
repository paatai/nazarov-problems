Curated by Paata Ivanisvili

# AUDIT — target `strong-ap0-infinite` (N002; fourteenth pass)

Origin: `targets/FOURTEENTH_PASS_BRIEF.md`, area B (the strong (A_{p,0}) condition of Nazarov and Treil in infinite dimensions).

## Constructor A (bc-3f80af9b; delivered 13:35 PT)
`constructor_A.md` md5 8836070a76681d64c2949ae80bb2d1e5, 477 lines; `code_A/` (evidence only).

**STATUS: PROVED** (constructor). Verified later, see the closing note. The question on the sheet is not sharply posed; the auditor decides whether this is an answer or a partial result.

**Theorems.** 1: for dim E = ∞ the strong (A_{p,0}) condition is equivalent to several dimension-free statements and gives a dimension-free part of the A_∞ theory. 2: it does
not give the imbedding theorem of the source: over N dyadic generations the constant grows like N^{β+o(1)}, β = (2/π)arccos(1/C), and like N^β, β = (2/π)arccos(Q^{−1/2}), under
the A_2 condition with constant Q; both exponents are sharp. 3: the sharp exponent for unconditional constants of bases of Hilbert spaces. 4: power growth in the dimension for
the Hilbert transform with matrix weights.

**Launched about 14:10 PT:** hostile audit A (bc-f544138d), due 15:35 PT; blind A at level 1 (bc-c2d94ef2; claims C1–C7 in `blind_statements_A.md`), due 15:40 PT.

## Verdicts and closing note (15:39 PT)
- **Hostile audit A** (bc-f544138d; `audit_hostile_A.md`, md5 79d7b043ee4c58e7277e6d0441c45928): no fatal error, no mathematical change; five fixes that concern credits and one normalisation, all built into `code_audit_A/n002_sheet.diff`. Status recommended: answer, not partial.
- **Blind reconstruction A** (bc-c2d94ef2, level 1; `blind_reconstruction_A.md`, md5 2bb898e238fa6465b131cd9cf02bda7d): C1–C7 VALID by other methods (a kernel that vanishes exactly at the critical exponent for the bases; stopped processes for the strong condition). One part, §3.6 (the sharp exponent under the strong (A_{2,0}) condition alone),
  is written in condensed form; the constructor's complete proof of that step was checked line by line by the hostile audit. Two precisions on the literature: the critical number for bases of exponentials is in Kalton–Le Merdy (2002) and the growth for power weights in Ansorena (2023); both are now credited on the sheet.

**STATUS: VERIFIED** (hostile audit and level-1 blind reconstruction). Recorded on the N002 sheet as an answer: the question was not posed precisely, and both precise versions of the sheet are answered.
