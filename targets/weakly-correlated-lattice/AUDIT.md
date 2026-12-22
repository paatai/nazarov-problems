Curated by Paata Ivanisvili

# AUDIT — target `weakly-correlated-lattice` (N073; seventeenth pass; 21 December 2026, PT)

## Constructor A
`constructor_A.md` (md5 e73c20b04341b478b2a5130182895169 at 16:27 PT). `code_A/` is evidence, unless the report says otherwise.

The zeros of the Gaussian entire function as a weakly correlated perturbation of the lattice.

**Launched 16:17 PT:** hostile audit A (bc-ad4fc0ca) and blind reconstruction A at level 1 (bc-1207709a; claims in `blind_statements_A.md`), due 17:25–17:30 PT. Nothing is recorded before both have passed.

## Verdict (21 December 2026, 17:10 PT): VERIFIED
- Hostile audit A (`audit_hostile_A.md`, md5 2ed986415758c39550b967e5588a6bf4): Theorems 1–4 VALID; F1–F3 make definitions precise, F4–F6 correct credits and wording; no argument changes. It recommends "solved, for explicit notions of weak correlation" for N073 and covers the by-product for N063 (i), (ii).
- Blind reconstruction A (level 1; `blind_reconstruction_A.md`, md5 a9b0f4c250f1b26031cd9eefcf265876): P1–P3 and P3′ VALID with own complete proofs (Voronoi cells of a greedy net instead of blocks; a comparison of Kac–Rice densities instead of the shift of the noise). The statements were strengthened during the work by a message with the new forms of the claims (statements only).
- `constructor_A.md` (md5 now c78b898eaefadae11a1eb1de34b78774): new Section 15 with F1–F6.
- Known: the estimate of Theorem 4; the invariant matching with tail exp(−cR⁴) was claimed in an unrefereed manuscript of 15 December 2026 that was removed from its repository.
Recorded on the sheets N073 (solved) and N063 (partial: parts (i), (ii)) at 17:10 PT.

## Credit (22 December 2026, 02:12 PT): the tail alone was obtained first elsewhere
Z. He, *Signed flux and invariant matchings at the scale of holes*, unrefereed manuscript, version 1.0, 15 December 2026, DOI 10.5281/zenodo.25225186, Theorem 1.1: a translation-invariant matching of the lattice with the zeros, tails C exp(-cR^4), without a statement on correlations. Two readers of this project checked its proof independently (`catalog/recheck/sweep3_A.md`, Section 1.1; `catalog/recheck/deep_check_N063_B.md`), in a copy that lacks about one page of standard estimates, which they supplied. The repository removed the record on 18 December 2026 and names no mathematical reason.
- N063 is therefore recorded as solved in the literature. N073 stays solved here: the quasi-local dependence on independent labels and the decay of correlations (Theorems 1(c) and 2) are not in the manuscript.
- The construction of this target was found later (21 December) and is different: the flow is integer-valued, and Hall's theorem is not used. The word "claimed" above describes the state of 21 December.
- Paper `paper/gef-zeros-weakly-correlated-lattice`: credits changed (revision 1, see its `STATUS.md`).
