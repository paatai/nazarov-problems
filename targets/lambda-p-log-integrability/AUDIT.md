Curated by Paata Ivanisvili

# AUDIT — target `lambda-p-log-integrability` (N127; fourteenth pass)

Origin: `targets/FOURTEENTH_PASS_BRIEF.md`, area E (Λ(p)-sets and log-integrability of 1/|f|).

## Constructor A (bc-3a4b76da; delivered 13:37 PT)
`constructor_A.md` md5 982c6ab3a53153e9356b23691affb3b3, 434 lines; `code_A/` (evidence only).

**STATUS: PROVED** (constructor): reductions and necessary conditions. The conjecture itself stays open. Not verified yet.

**Theorems.** 1: finite sets can be glued to one infinite set with control of both constants; so each direction of the conjecture is equivalent to a uniform statement for
finite sets. 2: the log-integrability property for some p > 2 implies the Λ(2) property, which links one direction with the open Λ(2)-set problem. 3: arithmetic necessary
conditions (progressions, Hilbert cubes). 4: the implication fails for general orthonormal systems. 5: a random test family for the direction "log-integrability implies Λ(q)".

**Launched about 14:10 PT:** hostile audit A (bc-2a20c78f), due 15:25 PT; blind A at level 1 (bc-b2c23f29; claims C1–C7 in `blind_statements_A.md`), due 15:30 PT.

## Blind reconstruction A, level 1 (bc-b2c23f29; 14:35 PT; `blind_reconstruction_A.md`, md5 738a601a73d2c211fd08a50389d2d7bd)
**C1–C5 VALID with complete independent proofs; C6 VALID as a conditional statement; C7 (literature) valid as far as searches show, with three qualifications.** The route for C1 differs from the constructor's: an independent model with random phases, a small-ball
bound, Hoeffding's inequality and the largest block, and then a replacement of the blocks one at a time with a factor 1 − η inside the logarithm; one gluing serves all p > 2 because Nazarov's form of Turán's lemma has the sharp exponent.
- **Qualifications for the sheet.** (i) For λ_p alone the gluing is standard (it is how Bourgain's Theorem 2 follows from his Theorem 1); only the K_p half and "one gluing for all p" are new. (ii) The qualitative form of the cube bound follows from C3(a) and Miheev / Hare (Theorem 1.2);
  only the explicit bound is new. (iii) C6 has a precedent: Hare 1988, Proposition 4.1 (random sets without parallelepipeds that are not Λ(p) for p > 8/3); by C4(a) those sets have K_p = ∞, so they do not test direction (ii).
- Small improvements, not needed: C4(a) with (πe²K_p|P|/2)^{2/p}; the factor 8 in C4(b) can be 1 for p ≥ 4; the restriction p > 4 in C6 is not used.
- Disclosure: a web search result showed the project's public README row for N127 ("no progress yet"), nothing about the claims.
