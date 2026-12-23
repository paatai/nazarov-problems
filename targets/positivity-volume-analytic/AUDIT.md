Curated by Paata Ivanisvili

# AUDIT — target `positivity-volume-analytic` (N084 and N227; sixteenth pass; 21 December 2026, PT)

## Constructor A
`constructor_A.md` (md5 ae44d50b8dc8032cd8b16cd833dbe4e1 at 15:55 PT); `code_A/` (evidence, unless the report says otherwise).

The positivity set of an eigenfunction on a compact real-analytic manifold of dimension n ≥ 3 fills at least a(log λ)^(1−n) of every ball in which it comes near the centre, and the order is sharp; the same for harmonic functions; exact order (log N)^(−2) for harmonic polynomials in R³.

**Launched 15:20–15:30 PT:** hostile audit A (bc-f8362370) and blind reconstruction A at level 1 (bc-9a12cb7d; claims in `blind_statements_A.md`). Nothing is recorded before both have passed.

## Hostile audit A (bc-f8362370; final 16:06 PT; `audit_hostile_A.md`, md5 b9db4a65d192065be7cd8ef11e573f93)
**All statements VALID.** Corrections F1–F5 are minor (constants in the text, one reference, wording). Priority for the harmonic case (the bound and the example): Zhehui Wang, arXiv:2609.11444 v2 (22 September 2026, unrefereed), Theorem 1.6 and Proposition 6.6. New as far as we can tell: the bound for eigenfunctions on real-analytic manifolds (Theorem 1). The application to harmonic polynomials (N227) is immediate from that preprint if it is right, and is not stated there.

## Blind reconstruction A, level 1 (bc-9a12cb7d; `blind_reconstruction_A.md`, md5 f81f34b45130090f051ffb74dde6a3b4)
**P1–P5 VALID, with independent complete proofs** (plurisubharmonic functions in place of the constructor's argument).

## Coordinator's verdict (16:12 PT)
**VERIFIED.** N084 is recorded as partial (part (a) solved; part (b) solved for real-analytic metrics; open for other smooth metrics). N227 is recorded as solved. The credit to the preprint of Wang is on both sheets.

## Status of N227 and N084 since 22 December 2026 (02:39 PT)
The preprint of Z. Wang, arXiv:2609.11444v2, Theorem 1.6 and Proposition 6.6, was read completely by two readers, independently (`catalog/recheck/deep_check_N227_A.md`, `catalog/recheck/deep_check_N227_B.md`): no gap except one quoted estimate (Donnelly–Fefferman, Proposition 5.11) that is used for more general cubes than printed; both reports repair this completely.
So **N227 is recorded as solved in the literature (preprint)**, and N084 as partially solved in the literature: part (a) by Wang, part (b) not treated there. The verdicts above are unchanged. The proof of this target stays on both sheets as our own proof by the same scheme. Not in the preprint: the application to harmonic polynomials with its exact order, and the theorem on eigenfunctions (N084 stays partial because of it).

*Supplement (02:57 PT).* The proof of constructor A was written with the outline of Wang's preprint at hand. The proof in `blind_reconstruction_A.md` was written before the preprint was opened, by a different method (Lemma 7 there, flatness of traces of subharmonic functions, takes the place of the logarithmic gradient, and shells of equal width take the place of frequency layers). Reader B of the preprint has checked it line by line for harmonic functions and polynomials (Lemmas 3–7, Propositions 8 and 9 and Theorem L in the Euclidean case, Sections 7.1, 7.3 and 8.1): **VALID**. Lemmas 1, 2 and 10 for variable coefficients and Sections 7.2 and 8.2 were not checked again. The sheet N227 describes both proofs.
