Curated by Paata Ivanisvili

# AUDIT — target `square-function-sio-direct` (N058; Part 3 also N037, N041, N045, N050, N056; 22 December 2026, PT)

Problem: N058, the question after Theorem 1.3 of B. Jaye, F. Nazarov, X. Tolsa, Adv. Math. 339 (2018), 60–112 (arXiv:1612.04754, Section 1.4): a proof of (iii) => (ii), or of (ii) => (i), that does not go through the energy conditions (iv). Here (i) = all singular integrals with smooth odd s-dimensional kernels are bounded in L^2(mu); (ii) = those with kernels x|x|^{-s-1} psi(|x|); (iii) = the square function S_mu is bounded; (iv) = Wolff energy (s not an integer), growth and Jones energy (s an integer).

**Later result (22 December 2026, 09:30 PT).** The range of positive pairs is larger now: min(s,d−s) ≤ 14 in every dimension, all real s for d ≤ 57, all integers s for d ≤ 59 (`targets/riesz-null-forms-integer/AUDIT.md`, Part 2). Sheet N058 shows it. The ranges below are those of the time of each part.

## Verdict (22 December 2026, updated 07:27 PT): VERIFIED — partial
There are direct proofs of (iii) => (i), hence of (iii) => (ii), and of (ii) => (i),
- for 0 < s <= 1 in every dimension d >= 2 (Part 1),
- for 1 < s < d if the pair (s,d) is *positive* in the sense of `targets/riesz-null-forms-integer/AUDIT.md` (Part 2): every real 1 < s <= 13 and every d > s; every s in (1,d) if d <= 50; d-s <= 3; the 14 further families in Theorem 1(d) of that file. By the duality s <-> d-s (Part 3) also: every real s > 1 with d-s <= 13; every s in (1,d) if d = 51; the families of the 14 dual pairs.

Together: every s in (0,d) if d <= 51 (every integer s if d <= 53); in every dimension s <= 13 and s >= d-13. In (ii) => (i) the s-Riesz transform alone suffices. Open: the other pairs with d >= 52, s > 13, d-s > 13. The source fixes an arbitrary s in (0,d), so N058 stays partial.

Part 4 (07:27 PT) adds a new proof of a known theorem: for every s that is not an integer, in every dimension, (iii) => (iv) without compactness. It goes through the Wolff energy, that is, through (iv). So it is not a direct proof in the sense of the question, and neither the status nor the open range changes.

Part 3 has the same consequences for N037, N041, N045, N050, N056: `targets/riesz-null-forms-integer/AUDIT.md` records what holds for every positive pair, and Part 3 adds the new pairs.

---

# Part 1: 0 < s <= 1 (verified 22 December 2026, 03:40 PT)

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
| `blind_reconstruction_A.md` | 9e851169d26e81d038c8041572481c2f | proofs final 03:23 PT; the file with hints was not opened. The version read for this record had md5 388daf5fec81eddcf0975921b639318b; after it only the descriptions of the numerical checks and the literature paragraph were changed (03:42 PT) |
| `code_A/`, `code_audit_A/`, `code_blind_A/` | | numerical checks; no proof depends on them |

Not part of Part 1: `constructor_A2.md`, `constructor_A3.md` (s > 1, see Part 2), `LEAD_null_forms.md`, `NOTE.md`, `SKETCH*.md`. Point 9 of the errata in `constructor_A.md` ("has not been audited", "proves no implication of the source for s > 1") speaks of an earlier version of `constructor_A2.md` and is outdated: Part 2 has the implications (iii) => (i) and (ii) => (i) for positive pairs, with both checks. (Note of 22 December 2026, 21:22 PT.)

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

## Record of Part 1
Recorded on 22 December 2026, 03:42 PT. Paper: `paper/square-function-direct` (0 < s <= 1; final 05:53 PT, two paper audits). It does not treat s > 1.

---

# Part 2: 1 < s < d, positive pairs (verified 22 December 2026, 06:37 PT)

| Statement | Hostile audits A2 (05:24 PT) and A3 (05:38 PT) | Blind reconstruction A2 (level 1; first complete version 06:15 PT, final 06:17 PT) |
|---|---|---|
| Theorem I (a), (b): for a positive pair the Riesz transform, and the square function, bound all odd kernels of class C^M (inequalities (C), (D) of the sheet) | VALID | VALID, own complete proof |
| Corollary J: (iii) => (i) and (ii) => (i) for positive pairs | VALID | VALID |
| Theorem B: for every 1 < s < d no homogeneous form that the square function controls at every point has a symmetrization >= c L^(-2s) (Proposition of the sheet) | VALID; the summary of the constructor claimed more (F4) | VALID, own proof |
| Theorem A' (criterion for forms at one scale: two integrals vanish) | VALID WITH FIXES (F5, F7) | sufficiency proved in another way (Propositions 5.2, 5.4, Lemma 5.3) |
| Theorem G, Corollary H (good pairs, kernels of homogeneous type; superseded by Theorem I) | VALID WITH FIXES | VALID, as a consequence of Theorem I |

## Files of Part 2
| File | md5 | Remarks |
|---|---|---|
| `constructor_A2.md` | 2e1548fb33d2f1392f440d4670acc257 | audited version 266623ee0c39c1dd0711210fda02c67c; after that only "Errata after the audit" was added. Used for the record: Sections 2, 3, Lemma 4.3, Sections 5, 7 |
| `constructor_A3.md` | a0a61009566bd5a29dd9b5e2069775c4 | audited version cf552e0b485d4b4bfc28c54c2c46a543; after that only "Errata after the audit" was added. Supersedes 8.5–8.8 and Lemma D of A2 |
| `audit_hostile_A2.md`, `audit_hostile_A3.md` | b60560d4814b84e329f92b6ee7580203, bbd672d5061c0a747c4785fd541d31f2 | final |
| `blind_statements_A2.md`, `blind_statements_A3.md` | 46c3d0b1a4f28eaf48c3b3a6c13a3b2d, 150e9436f8e869a94f3f507b03955488 | level 1: definitions and statements only |
| `blind_reconstruction_A2.md` | af2e63ca60914a9e81f9fea8fdb7bc46 | statements of A2 and A3; no file with hints was opened |
| `code_A2/`, `code_A3/`, `code_audit_A2/`, `code_audit_A3/`, `code_blind_A2/` | | exact checks of the algebraic identities; the rest is numerical evidence |

*Input from other targets:* the explicit kernel and its multipliers for all 1 < s < d (`targets/riesz-square-function/`, Theorem 2) and the list of positive pairs (`targets/riesz-null-forms-integer/`, Theorem 1; for pairs that are not good it rests on finite exact computations). Both are verified there. Neither uses energies, planes or compactness.
Not part of Part 2: `constructor_A4.md` (duality s <-> d-s, see Part 3) and `constructor_A5.md` (s not an integer, see Part 4).

## Independence
The author of the blind reconstruction had read the paper for 0 < s <= 1. The general plan (averages with cancellation, two scales, absorption) comes from there. The new points for s > 1 (which forms at one scale are harmless; both factors moved to a common scale) were found without help. The auditor, the third reader and the recorder are the same person.

## How the two proofs for s > 1 differ
1. *One scale.* First proof: two identities of order 4 and 5 in the algebra of the three vector fields, found by linear algebra and verified in exact arithmetic; then a divergence equation on the space of shapes, up to the collinear triangles. Second proof: one identity for any u, v with [u,v] = u-v, proved in three lines; then two elementary integrations with compactly supported functions.
2. *Two scales.* First proof: Taylor's formula of high order in the ratio of the scales; every term is a product of two averages, which are moved to a common scale one after the other. Second proof: only the first step of Taylor's formula; then an expansion in zonal polynomials and an explicit splitting into four parts. The vanishing of a third integral, with log|x-z|, makes the parts at both ends harmless.
3. *Theorem B.* First proof: explicit measures that look like an s-plane from one point (Fourier series on the circle, then products with lines). Second proof: random densities, exponentials of Gaussian polynomials on the sphere.

## Third reading of the second proof (22 December 2026, 06:33–06:37 PT)
Object: `blind_reconstruction_A2.md`, all sections, every step once. **No gap and no error.** The identities (5.1) and (5.3) were verified again as identities of differential operators in exact arithmetic (`code_audit_A3/aud8_third_reading.py`).

| Step | What was checked | Result |
|---|---|---|
| Section 2 | growth of the test measures uniformly in R; covariance e^(C_k); the region 1 < P+Q+R < e | correct |
| 3.1, 3.2 | the size of the explicit form for each shortest side; uniform multipliers by adding a small multiple; Corollaries H, J | correct |
| Section 4 | Fatou's lemma for the truncated measure; triples with a side <= delta; discrete scales | correct |
| 5.2–5.4 | the ideal argument; the field with divergence M-bar; the bookkeeping of the two moments; the inverse of 1-4E_s^2 | correct |
| Section 6 | the vertices y, z, where the third side may be small (factor 2^(-is)); the tails at other scales | correct |
| Section 7 | cos(theta_z) = (q-p gamma)/r; the three integrals (7.2); the splitting (1)–(5) and I_0 = I_1 = 0 for each leftover form | correct |
| Section 8 | one radial factor for all harmonics of a degree; the absorption | correct |

## Fixes required by the audits
| No. | Fix | Where it is done |
|---|---|---|
| A2: F1–F9 | supports, windows, exceptional values, scope of Theorem B, converse in Theorem A', wording | errata of `constructor_A2.md`; F4 also on the sheet (the Proposition is stated for homogeneous forms) |
| A3: G1–G5 | inputs, exceptional values, where positivity is used, complex kernels, wording and credit | errata of `constructor_A3.md`; G3 and G5 also on the sheet |

**One check only, not on the sheet:** Theorem B for forms that are not homogeneous (audit A2, Section 5); every good pair is positive, also the exceptional ones (audit A3, Section 5).

## Known and new (s > 1)
- **Known:** (iii) => (i) through (iv) (Jaye–Nazarov–Tolsa with Mateu–Prat–Verdera and Girela-Sarrión). The Riesz transform alone implies (i) for s = d-1 (Dąbrowski–Tolsa, Mem. Amer. Math. Soc. 321 (2026), no. 1634, Corollary 1.4) and for d-1 < s < d (Jaye–Nazarov–Reguera–Tolsa 2020), and for AD-regular measures and integers s through uniform rectifiability (N046). For the other positive pairs it also follows, through (iv), from the records for N041 and N050.
- **New as far as we can tell:** the direct proofs; the inequalities (C), (D); the criterion for forms at one scale and its identities; Theorem B.

## Literature (22 December 2026, 05:12–05:21 and 05:34–05:37 PT)
Titles of the works that Semantic Scholar lists as citing Jaye–Nazarov–Tolsa 2018 (8), Jaye–Nazarov–Reguera–Tolsa 2020 (11), Girela-Sarrión 2019 (13), Chousionis–Prat–Tolsa 2016 (2); 22 arXiv queries; four web searches; Crossref; abstracts of the recent papers that came up. No direct proof for s > 1 and nothing like Theorem B. The literature status stays UNCLEAR (question of method).

## What remains open
(After Part 3.) The pairs with d >= 52, s > 13, d-s > 13 that are not known to be positive. There the control of the averages with cancellation by the Riesz transform, or by the square function, is missing; everything else in the proof holds for all 1 < s < d. For s >= 62, d-s >= 36 and for s >= 32, d-s >= 60 no pair is positive. This is a limit of the method, not evidence against direct proofs.

## Record
Recorded on 22 December 2026, 06:37 PT: sheet N058 (partial, larger range), one line in `catalog/openness/B_riesz.md` (block P110-Q3). On the sheet the range is set by the macros `\provedrange`, `\openrange`; three comments mark the places for a further part (duality).

---

# Part 3: the duality s <-> d-s for positive pairs (verified 22 December 2026, 06:50 PT)

New positive pairs for N037, N041, N045, N050, N056 and N058.

| Statement | Hostile audit A4 (06:42 PT) | Blind reconstruction A4 (level 1; 06:27 PT) |
|---|---|---|
| Theorem 1: let 1 < kappa < d-1, s = d-kappa, and let (kappa,d) be positive with a kernel that is a finite sum of monomials P^a Q^b R^c. Then (s,d) is positive; a kernel is the Fourier transform of the given one in the two variables y-x, z-x; its multipliers are pi^d 2^(2s) \|Gamma((l+s+i tau)/2)/Gamma((l+kappa+i tau)/2)\|^2 times the given ones | VALID (F1–F3: wording) | VALID, own complete proof |
| Corollary 2: (s,d) is positive for all real s > 1 and integers d with 0 < d-s <= 13 | VALID | VALID, own proof |
| Corollary 3: the duals (d_1-s_1,d_1) of the 14 pairs of Table 2 of `riesz-null-forms-integer`; all real 1 < s < d if d <= 51, all integers if d <= 53 | VALID (F4), own program for the finite check | not part of the statements; follows from Theorem 1, Theorem 3 of `riesz-null-forms-integer` and a finite check, which the third reader repeated |
| Consequences for the six problems | VALID WITH FIXES (F5–F9: wording) | not part of the statements |

## Files of Part 3
| File | md5 | Remarks |
|---|---|---|
| `constructor_A4.md` | caabc5e097375345534ccf6f65ebf4ef | audited version dc5ae677a14710a52c5f63b6ac2ae6ca; after that only "Errata after the audit" was added |
| `audit_hostile_A4.md` | 4d1a5263a0d0cfb385afa0444b02623f | final |
| `blind_statements_A4.md` | 70a56e4a031aa2e41f7602a94f088ff7 | level 1: definitions and statements only |
| `blind_reconstruction_A4.md` | 806a0d1c8ef39f7dad91da3d8c87e9b7 | no other file of the target was opened |
| `code_A4/`, `code_audit_A4/`, `code_blind_A4/` | | `coverage.py`, `aud1_coverage.py`: the finite check of Corollary 3 (integers and rational end points, two programs); everything else is numerical evidence |

*Input:* the form of order 13 and the 14 forms of Table 2 (`targets/riesz-null-forms-integer/`, exact computations, verified there), and Theorems 2 and 3 there (consequences of positivity; change of dimension). Their proofs use a kernel only through the conditions (A1)–(A3), so they apply to the Fourier transforms, which in general are not finite sums of monomials.
`constructor_A4.md`, Section 5, Remark 3 (a weaker condition for N058, linear programming) is a sketch and is not recorded.

## The checks
- **Hostile audit A4.** Every step again by hand: cancellation of the low exponents near degenerate triangles, convergence, absence of measures on the diagonals, both changes of variables, the multipliers, tau = 0, integers. Exact test for a family with real exponents: the explicit kernel of `targets/riesz-square-function/` for the order kappa goes to a multiple of the one for the order d-kappa, with the constant of Theorem 1. The sum over the vertices was computed from the multipliers alone, with the absolute constant, in nine cases, among them the new pairs (41,56) and (32,53): relative error at most 10^(-45).
- **Blind reconstruction A4.** The same idea (Fourier transform in both variables), found from the statement alone; own proofs, other normalization. Additional results: an explicit positive kernel of order 3 for every d >= 5, B_3 = (P+Q)S/(4P^2Q^2R^2) - 1/(PQR) with S = 16 area^2, so that the range d-s <= 3 follows from the duality too; the duality is an involution.
- **Third reading** of the blind reconstruction (22 December 2026, 06:41–06:46 PT; the reader is the auditor and the recorder): all sections once, no gap. The identity (A1) for B_3 was verified symbolically and its multipliers (7.2) by direct quadrature for six triples (d,l,tau).

## Fixes required by the audit
| No. | Fix | Where it is done |
|---|---|---|
| F1–F4 | tempered distribution; formula (2.1) for complex exponents and l = 0; hypotheses of Theorem 1; integer exponents in Table 2 | errata 1–4 of `constructor_A4.md` |
| F5 | n >= 2, s > 1 in the consequences | errata 5; the sheets state the ranges |
| F6 | not all pairs with s > 13, d-s > 13, d >= 52 are open | errata 6; all six sheets (macro `\openrange`) |
| F7 | the kernels of the new pairs are Fourier transforms, not rational functions | errata 7; sheets N041 (step (delta)) and N037 |
| F8, F9 | text for N058 | sheet N058 |

Not claimed: that the set of settled pairs is invariant under s <-> d-s (for non-integer s the known rules give (39.5,54) but not (14.5,54)). **One check only, not on the sheets:** the class of kernels with the derivative bounds of Step 1 is closed under the duality; possible further non-integer pairs for d >= 52 (audit, Section 7).

## Known and new
- **Known:** the Fourier transform of |xi|^(-a) Y(xi/|xi|); Plancherel's theorem on the cylinder; that the Fourier transform of a translation invariant kernel of three points is again one (star integrals). For AD-regular measures and integers s the statements N037 and N050 follow, for all pairs, from the preprint of 2026 on N046.
- **New as far as we can tell:** the duality for kernels with (A1)–(A3), Corollaries 2 and 3, and their consequences for N037, N041, N045, N050, N056 (new pairs with 1 < s < d-1); for N058 the direct proofs.
- *Search:* 22 December 2026, 06:33–06:36 PT: nine arXiv queries, Crossref, zbMATH, two web searches; three web queries of the author of the blind reconstruction. Nothing on a duality of this kind.

## What remains open
s > 13, d-s > 13, d >= 52 (d >= 54 for integers; the first open integers are d = 54, 20 <= s <= 34), except for some further pairs with d <= 57. For s >= 62, d-s >= 36 and for s >= 32, d-s >= 60 no pair is positive, so the method ends there (`targets/riesz-null-forms-integer/AUDIT.md`; see also `targets/riesz-forms-higher-degree/AUDIT.md`). This is no evidence against the statements.

## Record of Part 3
Recorded on 22 December 2026, 06:50 PT: sheets N037, N041, N045, N050, N056, N058 (all partial, larger range); one line in each of the six blocks of `catalog/openness/B_riesz.md`. The five sheets N037, N041, N045, N050, N056 also got the text of `targets/riesz-forms-higher-degree/SHEET_TEXT.tex` (complete on N041, a short version with a reference to N041 on the other four). Paper `paper/riesz-square-function`: no theorem changes; the sentences on the larger range in the abstract, in Section 1.8 and in its STATUS can be updated.

---

# Part 4: s not an integer, every dimension: (iii) => (iv) without compactness (verified 22 December 2026, 07:27 PT)

A known theorem with a new proof. No change of the status of N058 and none of the open range.

| Statement | Hostile audit A5 (final 07:15 PT) | Blind reconstruction A5 (level 1; final 07:11 PT) |
|---|---|---|
| Theorem K: for 0 < s < d, s not an integer, and every finite measure nu with growth Lambda, int int_0^infty (nu(B(x,t))/t^s)^2 dt/t dnu(x) <= C(d,s,phi) (int S_nu^2 dnu + Lambda^2 nu(R^d)) | VALID | VALID, own complete proof by a different route |
| Corollary L (a): the same bound for int \|T_(K,delta) nu\|^2 dnu, for all odd K with \|K\| <= \|u\|^(-s), \|grad K\| <= \|u\|^(-s-1) | VALID | VALID, own proof |
| Corollary L (b): if S_mu is bounded on L^2(mu) with norm N, then (iv) holds with the constant C N^2, and these operators are bounded with norm <= C N | VALID (add "locally finite") | VALID; the exact form of the T1 theorem is supplied |
| Credit; meaning for N058; sheet text | VALID WITH FIXES (K1-K6) | not part of the statements |

## Files of Part 4
| File | md5 | Remarks |
|---|---|---|
| `constructor_A5.md` | 2acdc3cb2967325891db2a7430ef11c9 | audited version 0f88cce21c0b36e630a6e317fb546969; after that only "Errata after the audit" was added |
| `audit_hostile_A5.md` | 1d8d18b118c3f09389e9e3d5b131d8c0 | final |
| `blind_statements_A5.md` | 480963df5013eaab17eba3d0efa4bc4b | level 1: definitions and statements only. It describes the cited T1 theorem inexactly (see "Third reading", last line) |
| `blind_reconstruction_A5.md` | 80228ecfb6c9f3329c0edb34966879fd | no other file of the target and no hints were opened |
| `code_A5/`, `code_audit_A5/`, `code_blind_A5/` | | numerical evidence; no proof depends on it |

`MAIN_READY_A5.txt` is the hand-over file of the author; its sentence on what is open is withdrawn (K3).

## The checks
- **Hostile audit A5.** Every step again by hand: the averages with polynomial tails, the exponent d+1 in the lemma on points of fast growth, the order of the constants, the count of the exceptional scales, the three kinds of beginnings of a run. Own programs: the identities; the bookkeeping of the runs on 60000 random and adversarial sequences (no violation, with equality in one estimate); measures on which almost all scales are quiet (the quotient of the two sides does not grow).
- **Blind reconstruction A5.** The same basic fact, found from the statement alone, in a different and shorter proof. Growth of mu for every s > 0 and the hypotheses of the T1 theorem are derived in full.
- **Third reading** of the blind reconstruction (22 December 2026, 07:21-07:24 PT; the reader is the auditor and the recorder; he had no part in Parts 1-3): all sections, every step once. **No gap and no error.**

| Step | What was checked | Result |
|---|---|---|
| (1.1)-(1.3), doubling scales | derivative of the vector average; covering by balls of radius r/2; the density grows by the factor 10 at scales that are not doubling | correct |
| Lemma 1 | second derivatives of the kernel; only nu(B(x,4 tau)) enters, and tau is doubling; W is invariant under I-B | correct |
| Lemma 2 | the largest u with the linear lower bound; c/2 <= 1/2; short intervals | correct |
| Section 3 | case beta: a window of scales around tau and the radii 2^i t; case alpha_1: the exponent (j-1)/2-s >= 2; case alpha_2: 2T <= rho < 4T, the count of dimensions, the exponent with J | correct |
| Lemmas 3, 4 | the number of balls is at most C_lambda kappa^(-n) with C_lambda independent of kappa; choice of the points x_Q; bounded overlap | correct |
| Section 5 | order lambda, kappa, epsilon; the growth enters only at the lower end of the scales | correct |
| Section 6 | symmetrization over the three points; both terms at the shortest side | correct |
| Section 7 | growth for every s > 0; weak boundedness and the BMO condition of Tolsa, Adv. Math. 164 (2001), Theorem 1.3, from testing on cubes, growth and oddness | correct |

## How the two proofs differ
Both use that a direction in which nu extends near x at a small scale is, where the square function is small, almost an eigenvector with eigenvalue 1 of a second moment matrix at larger scales.
1. *Scales.* First proof: the number of large eigenvalues at all scales, a monotone integer; the scales split into boundedly many runs on which the density decays or grows geometrically. Second proof: only the number n of eigenvalues near 1 at the first doubling scale above a large multiple of t.
2. *Low dimension, n < s.* First proof: decay of the density in t at the point x itself. Second proof: a covering count in the ball B(x,2t); at most points of the ball the density is larger at a smaller scale.
3. *Fast growth.* First proof: a maximal function and a lemma of weak type. Second proof: scales that are not doubling are absorbed at once.

## Fixes required by the audit
| No. | Fix | Where it is done |
|---|---|---|
| K1 | the estimate is known, even without the last term: Jaye-Nazarov-Tolsa, Theorem 3.1 with (2.3) | sheet (Theorem 4, "Meaning"); errata 1 |
| K2 | credit to Ruiz de Villa-Tolsa 2010, Mayboroda-Volberg 2009 and to Lemma 8.1 of the source | sheet (Theorem 4, "Credits", new reference); errata 2 |
| K3 | the proof goes through (iv): the question stays open for integers and non-integers in the same range | sheet (head, overview, "Meaning"); errata 3; `NOTE.md` |
| K4 | "computable constants" | errata 4; not on the sheet |
| K5 | small points and references | errata 5 |
| K6 | sheet text | sheet, with the second proof added |

The fixes were also given to the author of the paper (final since 22 December 2026, 09:53 PT): `paper/square-function-riesz-all-odd-kernels/NOTES_FROM_AUDIT_A5.md`.

## Known and new
- **Known:** the theorem, in a stronger form (Jaye-Nazarov-Tolsa, Theorem 3.1; by contradiction, with weak limits); (iv) => (i) (Mateu-Prat-Verdera; Jaye-Nazarov, arXiv:1507.08329, Appendix A); the formula of Mattila and Preiss; the trace argument at one scale for measures with positive and finite upper density (Ruiz de Villa-Tolsa, Mayboroda-Volberg); domination from above (source, Lemma 8.1).
- **New as far as we can tell:** the two proofs without compactness, that is, the comparison of the scales through the number of large eigenvalues without a condition on the density.

## Literature (22 December 2026, 07:03-07:11 PT)
Read: the source, Sections 1-8; arXiv:0812.2421, 0906.2666, 1604.02014 (structure), 1507.08329 (Appendix A). Titles of the works that Semantic Scholar lists as citing the source (8) and three related papers (1, 17, 11); seven arXiv queries; three web searches. A short search of the author of the blind reconstruction. No proof of (iii) => (iv) without compactness was found.

**One check only, not on the sheet:** the constant must tend to infinity when s approaches an integer, at least like 1/dist(s,Z), and with a small change in the first proof it is at most a power of 1/dist(s,Z) (audit, Section 2); the last term of the estimate can be removed at the end of the proof (audit, Section 3).

## What remains open
As in Part 3.

## Record of Part 4
Recorded on 22 December 2026, 07:27 PT: sheet N058 (Theorem 4 with two ideas of proof and credits; one new reference; status, literature status and the macros for the range unchanged), one line in `catalog/openness/B_riesz.md` (block P110-Q3).
