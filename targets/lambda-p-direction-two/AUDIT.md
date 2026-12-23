Curated by Paata Ivanisvili

# AUDIT — target `lambda-p-direction-two` (N127, direction (ii); fifteenth pass; 21 December 2026, PT)

## Constructor A (fifteenth pass; delivered 15:03 PT)
`constructor_A.md` (md5 e1aec1e07ada287697f533c7310b0286 at 15:55 PT); `code_A/` (evidence, unless the report says otherwise).

For every q > 4 there is a set Λ of positive integers that satisfies the uniform log-integrability condition for every exponent but is not a Λ(q)-set. So direction (ii) of the conjecture is false for every p > 4. Tool: a power small-ball estimate for polynomials whose frequencies are pairwise far apart in the Hamming distance, uniform in the dimension.

**Launched 15:20–15:30 PT:** hostile audit A (bc-afce8acd) and blind reconstruction A at level 1 (bc-e4d3df10; claims in `blind_statements_A.md`). Nothing is recorded before both have passed.

## Hostile audit A (bc-afce8acd; 16:01 PT; `audit_hostile_A.md`, md5 6e1962f953dd4aff436d91d6ed45a398)
**All claims VALID**: the small-ball estimate that does not depend on the dimension, the refutation of direction (ii) for every p > 4, and the lower bound for the loss. Only wording and credits to fix: Hajela 1986, Rudin 1960, Nazarov 1993. Sheet text: `code_audit_A/n127_sheet.diff`.

## Blind reconstruction A, level 1 (bc-e4d3df10)
P1–P3 are proved in the report; the literature part is still open (16:04 PT). Nothing is recorded before the final report.

## Blind reconstruction A, level 1, final (bc-e4d3df10; 16:08 PT; `blind_reconstruction_A.md`, md5 90eb13c744f00646289c92d24c51d6ab)
**P1–P3 VALID, each with a complete own proof and no correction of the statements.** P4: nothing in print contains or implies P1 or P2.

## Coordinator's verdict (16:12 PT)
**VERIFIED.** Recorded on N127 as item (6): direction (ii) of the conjecture is false for every p > 4. The sheet also gets item (7), from the target `havin-log-integrability`: in direction (i) the loss of ε is necessary, for every p > 2. Direction (i) itself and direction (ii) for exponents between 2 and 4 stay open, so the problem stays half-filled.

## One Λ(4)-set for all q > 4: hostile audit S and blind reconstruction S
Source of the claim: Appendix A of `paper/log-integrability-spectra/AUDIT_paper_2.md`.
- **Hostile audit S** (bc-d2658fa5; `audit_hostile_S.md`, md5 4b881bd7963a5f5d9a48f9b9b63e6182; corrected proof with all details in `supplement_S.md`, md5 709ddf14cd14e2ae251cec6606ea7243): VALID WITH FIXES, 0 fatal, 0 major, 5 minor. The main estimate has two routes: a direct one, and Theorem 5.2(b) of Demeter, Jung and Ryou (Mathematika 71 (2025), e70026).
- **Blind reconstruction S** (bc-ebe1abb5; `blind_reconstruction_S.md`, md5 6d768834927e208f60b344b472e705d3). **Level 1** (statement only): NOT RECONSTRUCTED; the missing step is a small-ball estimate for the blocks that does not degenerate when the alphabet grows. **Level 2** (the statement of Lemma F on random subsets of the cube given, no proof): VALID; the parts (ii), (iii) of the lemma are proved,
  part (i) is taken from the published theorem, whose hypotheses are checked.

## Coordinator's verdict (17:59 PT)
**VERIFIED, level 2.** I read the proof in `supplement_S.md` line by line and found no gap. Recorded on N127 as item (6)(d) and in `paper/log-integrability-spectra`, Section 1.7, item (4) (as a remark). Not claimed: a bound for the number of representations R(Λ).
