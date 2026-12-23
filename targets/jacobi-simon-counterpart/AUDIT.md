Curated by Paata Ivanisvili

# AUDIT — target `jacobi-simon-counterpart` (N149; fifteenth pass; 21 December 2026, PT)

## Constructor A
`constructor_A.md` (md5 07c879ecbf486530619fbbb2c9e431ed at 15:55 PT); `code_A/` (evidence, unless the report says otherwise).

A Jacobi counterpart of Simon's higher-order Szegő conjecture: characterization for weights whose zeros are at most double; counterexamples for multiplicity at least 4; the circle with all multiplicities 1.

**Launched 15:20–15:30 PT:** hostile audit A (bc-07b3320e) and blind reconstruction A at level 1 (bc-1a70b6c6; claims in `blind_statements_A.md`). Nothing is recorded before both have passed.

## Hostile audit A (bc-07b3320e; 15:57 PT; `audit_hostile_A.md`, md5 f59edea02d1f238884b9e4a4172ee819)
**Theorems 1–5 and all auxiliary statements VALID; no proof step needed repair.** The fixes concern credits (Kupin 2004 for A = (4 − x²)², Laptev–Naboko–Safronov, Safronov 2004, Golinskii–Zlatoš, Lukic 2016) and the sheet, which also needs a new problem statement because the case A = U_l² is Theorem 6.4 of the source. One sentence of the proposed
sheet text (the meaning of the quadratic correction in terms of the Geronimus relations) has only one check and is left out.

## Blind reconstruction A, level 1 (bc-1a70b6c6; 16:26 PT; `blind_reconstruction_A.md`, md5 1f14db79fd3dad10cb115a683d8a1f99)
**P1–P5 VALID, with complete independent proofs; P6 (literature) with corrections.** Precisions: A ≥ 0 must hold on all of ℝ (even multiplicity at ±2); for x_0 = 0 the phase of the wave must not be a multiple of π; the case A = (4 − x²)² is Kupin's theorem of 2004. The sheet already has all three. The preprint arXiv:2601.12332, which claimed the circle conjecture for all multiplicities, was withdrawn by its author.

## Coordinator's verdict (16:29 PT)
**VERIFIED.** N149 is recorded as partial; the literature status changes from UNCLEAR to PARTIALLY SOLVED (A = U_l²: Theorem 6.4 of the source; A = (4 − x²)²: Kupin 2004), and the sheet has a new precise problem statement.
