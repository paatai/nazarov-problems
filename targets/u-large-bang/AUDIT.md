Curated by Paata Ivanisvili

# AUDIT — target `u-large-bang` (N139; fifteenth pass; 21 December 2026, PT)

## Constructor A
`constructor_A.md` (md5 b84c93bce3a3559f533b77277f118119 at 15:55 PT); `code_A/` (evidence, unless the report says otherwise).

U(𝕋) is large for Bessel systems with boundedly many functions per spectral block and for systems that are uniformly minimal in L^q, q < 2.

**Launched 15:20–15:30 PT:** hostile audit A (bc-9bca942c) and blind reconstruction A at level 1 (bc-976e7336; claims in `blind_statements_A.md`). Nothing is recorded before both have passed.

## Blind reconstruction A, level 1 (bc-976e7336; finished 15:50 PT; `blind_reconstruction_A.md`, md5 6506fed9c094143f9a95f01bce1f3400)
**P1–P4 VALID, each with a complete independent proof; P5 (novelty) VALID as far as the reconstructor can tell, "modest".** The iteration chooses one amplitude for a whole group so that both signs are good; the signs stay free and give the L^p bound. Remarks: the bound n on the size of the groups is redundant; Theorem B is contained in Theorem A;
in Corollary C the condition q < 2 is essential. An orthonormal example from conference matrices shows that the three theorems do not settle the problem (this example has not been audited and is not on the sheet).

## Hostile audit A (bc-9bca942c; 15:56 PT; `audit_hostile_A.md`, md5 f7bfc0fb672bdd5f80633a23f04b4bac)
**The theorems are correct; no gap.** Fixes F1–F5: the condition (B) was missing in Remark 3.3; for lacunary blocks with a common large Fourier coefficient the result is contained in Kislyakov (1988), which covers two of the examples; citations and wording. The auditor's shorter proof (S1, one amplitude for a group) is the same as the reconstructor's.

## Coordinator's verdict (15:58 PT)
**VERIFIED.** Recorded on N139 as a partial result (half), with the auditor's text (its optional sentences were left out). Open: Bessel systems with unboundedly many functions with overlapping spectra; even for finite systems no bound that depends only on β is known.
