Curated by Paata Ivanisvili

# Hostile audit A: N203, small retention probability and the deck problem

Audited: `constructor_A.md`, md5 c66a919478dbc7ad42f15cec105aec75. 22 December 2026, from 04:05 PT. No `blind_*` file was opened.

STATUS: FIRST VERSION, saved 04:20 PT. Final version follows.

**Preliminary verdicts.** Theorem 1, Corollaries 1 and 2: VALID. Theorem 2: VALID (part (b) given Theorem 4 of Dudik and Schulman, whose statement was compared with the original). Theorem 3, Corollary 3: VALID as stated; it is one inequality (large deck threshold gives many traces) read in two ways, not an equivalence.
All proofs re-derived line by line; no gap. Own exact computations for n <= 16 agree.

**Preliminary novelty.** The mechanism of both halves is known; the statements were not found. For fixed q nothing new; recommendation: keep the status, add the result as a remark.
