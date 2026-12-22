Curated by Paata Ivanisvili

# AUDIT — target `square-function-sio-direct` (N058; 22 December 2026, PT)

Problem: N058, the question after Theorem 1.3 of B. Jaye, F. Nazarov, X. Tolsa, Adv. Math. 339 (2018), 60–112 (arXiv:1612.04754, Section 1.4): a proof of (iii) => (ii), or of (ii) => (i), that does not go through the energy conditions (iv). Here (i) = all singular integrals with smooth odd s-dimensional kernels are bounded in L^2(mu); (ii) = those with kernels x|x|^{-s-1} psi(|x|); (iii) = the square function S_mu is bounded; (iv) = Wolff energy (s not an integer), growth and Jones energy (s an integer).

## Verdict (22 December 2026, 03:40 PT): VERIFIED — partial
The question is answered for 0 < s <= 1, in every dimension d >= 2: there are direct proofs of (iii) => (i), hence of (iii) => (ii), and of (ii) => (i). For 1 < s < d it is open. N058: partial (before: no progress).

| Statement | Hostile audit A (22 December, 02:30 PT) | Blind reconstruction A (level 1; first complete version 03:12 PT, final 03:23 PT) |
|---|---|---|
| Theorem 1 (a), growth, 0 < s <= 1 | VALID | VALID, own proof (for every s > 0) |
| Theorem 1 (b), testing on cubes, and Theorem 2, 0 < s < 1, one derivative of the kernel | VALID | VALID, own complete proof |
| Theorem 1 (b) and Theorem 2, s = 1, M(d) derivatives | VALID | VALID, own complete proof |
| Theorem 3, s = 1: the Riesz transform bounds all odd kernels | VALID | VALID, own complete proof |
| Theorem 1 (c), by the T1 theorem | VALID, better reference (F6) | VALID, with the T1 theorem of Nazarov, Treil and Volberg (Acta Math. 2003, Theorem 0.1) |
| "The question is answered for 0 < s <= 1" | VALID WITH FIXES (F1, F2, F4) | the same, with the same reservation for s < 1 (Section 2, Disclosure) |

## Files
| File | md5 | Remarks |
|---|---|---|
| `constructor_A.md` | 2a324db27e595aea3e5e5bb5518179c6 | audited version fb9292ea41215b405debbfa1c20e5274; after that only the section "Errata after the audit" was added |
| `audit_hostile_A.md` | 2a44c26cbf3bb28371443baea74c8c32 | final, 02:30 PT |
| `blind_statements_A.md` | c45e17e8239aa6d292107f8812117d23 | level 1: definitions and statements only |
| `blind_reconstruction_A.md` | 388daf5fec81eddcf0975921b639318b | final, 03:23 PT; the file with hints was not opened |
| `code_A/`, `code_audit_A/`, `code_blind_A/` | | numerical checks; no proof depends on them |

Not part of this record: `constructor_A2.md` (s > 1; no implication of the source is proved there; not audited), `LEAD_null_forms.md`, `NOTE.md`, `SKETCH*.md`.

## The checks
- **Hostile audit A.** Every inequality derived again by hand; truncations, order of the constants, the use of the T1 theorem without a doubling condition, the reading of the conditions (i)–(iv) in the source. No estimate, constant or hypothesis had to be changed. Seven fixes of wording, credits and references.
- **Blind reconstruction A.** All claims proved from the statements alone, by a different route. No correction of a statement was needed.
- **Third reading** of the second proof: see below. The reader is the recorder; he also wrote the hostile audit. So he is independent of the author of the second proof, but not of the audit.

## How the two proofs differ
1. *s < 1.* Both compare the symmetrized kernels with L^{-2s}, L the longest side. To make the square function control a form with a positive symmetrization, the first proof inserts a positive definite factor h(eps log(p/q)) into the Riesz form (Plancherel in log|x-y|) and the second one averages the profile of the square function over dilations with the weight u^{-eta}, eta small.
2. *s = 1, basic square functions.* First proof: an explicit positive form with vertex sum c^2 (Menger curvature); its Mellin multipliers are positive in all dimensions. Second proof: the scale derivative of t^{-d-2} int (G_t*nu)(G_{t/A}*nu)^2 dw, which for collinear triples is a quadratic form in derivatives along the line; the deviation for other triples is quadratic in the angles.
3. *s = 1, interaction of scales.* First proof: antisymmetry in the finer scale and a null form on the line, found by a multiplier. Second proof: the coarse kernel is integrated over the finer scales, developed in a Fourier series, and the last term is written with a second primitive as a sum of products of two derivatives.
4. *From the square function to the Riesz transform, s = 1.* First proof: absorption with 1 - h(eps log(p/q)) = O(eps^2). Second proof: averaging over dilations in [1,A]; the curvature gets the factor log A, the other terms do not grow.

## Third reading of the second proof (22 December 2026, finished 03:30 PT)
Object: `blind_reconstruction_A.md`, final version (md5 above), all sections; for s = 1 every step once, line by line. **No gap and no error.**

| Step | What was checked | Result |
|---|---|---|
| Section 2 (s < 1) | constants independent of eta; the two terms at the short side; (2.2); the triples with a side <= delta | correct |
| 4.1–4.3 | the error terms of the truncations; the normalization of the averaged directions cancels exactly, so no lower bound for the density is used | correct |
| 4.4 (no first order terms) | the reflection that fixes e; the signs in (ii): both projections of X and of Y onto e and e' can be taken with the same signs | correct |
| 5.1, 5.2 | the identity for collinear triples (two integrations by parts), the exponents 4A^2/(2+4A^2), 4A^4/(2+4A^2) >= 2/3, the choice of the base point for each of the three terms; first A = 1, then A >= 1 by absorption; the values on lines | correct |
| 6.1–6.3 | the decomposition into Gaussians with vanishing moments; the loss A^N against 2^{-l p_0}; the logarithmic gain by passing to the scale r^{1/2} | correct |
| 7.1 | flattening with error sin^2; Fourier series; telescoping of the non-null part; F1 + F2 on lines, where the undifferentiated factor belongs to the base point | correct |
| 8.1–8.3 | \|S\| <= C m^2 kappa^2 for the sum over the vertices; decay m^{-2d} of the coefficients | correct |
| 9.1–9.4 | the weight log A - w_A; the bound of the second term does not depend on A; the finiteness of c_delta before the absorption | correct |

## Fixes required by the audit (its Section 6)
| No. | Fix | Where it is done |
|---|---|---|
| F1 | s < 1: the integral of L^{-2s} is comparable to the Wolff energy; so the proof is at the same time a short proof of (iii) => (iv) => (i) | sheet ("In which sense this answers the question"); errata 1 |
| F2 | the s-Riesz transform alone was known to imply (i) for s < 1 (Mateu–Prat–Verdera 2005) and for s = 1, d = 2 (Tolsa 2004; without the Jones energy) | sheet (previous results; credits); errata 2 |
| F3 | s = 1, d >= 3: "no reference found" instead of "follows from known results" | sheet; errata 3 |
| F4 | psi is smooth on the open half-line | sheet (restatement); errata 4 |
| F5 | credit: Tolsa, Mem. Amer. Math. Soc. 245 (2017), Theorem 1.3 | sheet; errata 5 |
| F6 | references for the T1 theorem | sheet; errata 6 |
| F7 | the question is in Section 1.4 of the arXiv version | sheet; errata 7 |

All fixes are applied.

## Known and new
- **Known:** the equivalence of (i)–(iv) (Jaye–Nazarov–Tolsa with Mateu–Prat–Verdera and Girela-Sarrión). (ii) => (i) from the Riesz kernel alone for s < 1 (Mateu–Prat–Verdera, through the Wolff energy) and for s = 1, d = 2 (Tolsa 2004, corona decomposition). Symmetrization (Melnikov, Verdera), Prat's inequality, the bound of all odd kernels by L^{-2s}. For s = 1 and homogeneous kernels a simple argument (Verdera, reported by Tolsa).
- **Only a new proof:** (ii) => (i) for s < 1 and for s = 1, d = 2.
- **New as far as we can tell:** the direct proof of (iii) => (i) for 0 < s <= 1; Theorem 3 without a corona decomposition for general odd kernels, and its statement for d >= 3; the positive form with vertex sum c^2 and its expansion in all dimensions; the null form on the line.

## Literature (last check 22 December 2026, 03:24–03:30 PT)
Titles of all works that Semantic Scholar lists as citing Tolsa 2004 (10), Chousionis–Prat–Tolsa 2016 (2), Mayboroda–Volberg 2009 (17 and 11), Jaye–Nazarov 2016 (1), Tolsa 2017 (38) and Girela-Sarrión 2019 (13); arXiv searches (Chousionis, Prat, Mateu; symmetrization; square functions); five web searches, one of them with the words of the question. During the audit: the 8 works listed there as citing [JNT18]. No direct proof, and no later discussion of the question.
Read again for this check: Mayboroda–Volberg (arXiv:0906.2664, 0906.2666: finite square function almost everywhere, conclusion on rectifiability, through Lipschitz graphs and through densities; not an implication between L^2 bounds); Chousionis–Prat–Tolsa (arXiv:1410.5272: Wolff energy, Riesz transform for s < 1 and square function of densities); Jaye–Nazarov–Tolsa, Sections 1.1–1.6. No text from a copy of this repository appeared in the results.

## What remains open
1 < s < d: (iii) => (ii) and (ii) => (i) without the energies. The symmetrized Riesz kernel is not positive there. `constructor_A2.md` contains an obstruction to the method of the case s < 1 for every s in (1,d); it has not been checked independently and is mentioned on the sheet only with this status.

## Record
Recorded on 22 December 2026, 03:42 PT: sheet N058 (partial), one line in `catalog/openness/B_riesz.md` (block P110-Q3). The literature status stays UNCLEAR (question of method). No paper.
