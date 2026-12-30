Curated by Paata Ivanisvili

# AUDIT — target `riesz-all-dimensions` (constructor A, two texts; problems N041, N045, N050, N055, N060, also N052; 29 December 2026, PT)

**Subject.** The pairs (s,d) that are open in N041 and N045 (d ≥ 58, s > 14, d−s > 14). Text A studies reflectionless measures; text A2 studies the force at one scale and the frequency of light balls. Both say that they do not settle an open pair.

## Verdict (29 December 2026): VERIFIED (hostile audit and blind reconstruction passed for both texts); see the two exceptions under "Statements in the paper that go beyond the reconstructed ones"

**Text A** (`constructor_A.md`)
1. **Theorem 1.** If a reflectionless measure with ν(B(x,r)) ≤ r^s is light in a ball, compared with the far masses, then most of its mass in a smaller ball lies near an affine subspace of dimension at most s+1.
2. **Theorem 2.** An exact identity for finite sets and Gaussian weights. **Theorem 5.** Entropy identities for scale invariant random measures.
3. **Theorem 3.** A homogeneous reflectionless measure with growth whose maximal Gaussian density is attained at the vertex is flat, and s is an integer.
4. **Theorem 4.** On N ≥ 2 mutually orthogonal k-planes the measure |x|^{s−k}ℋ^k is reflectionless for exactly one s in (k,k+1). For k = 1, N = 2: s = 1.42505….
5. **Theorem 6.** N045 follows if there is no nonzero reflectionless measure with maximal density at (0,1), property (MD).

**Text A2** (`constructor_A2.md`)
6. **Theorem 1.** A unimodular random measure ν without force at the scale 1 has liminf 2 log e(ρ)/log ρ ≥ ⌈s₁⌉, where e(ρ) is the mean Gaussian density at the scale ρ^{1/2} and s₁ is its dimension at the scale 1; if the lower limit is at most s₁, then ν is flat.
7. **Corollary 2.** A lower bound for the force at one scale for finite measures, s not an integer, if the growth bound holds at all larger scales and the dimension at this scale is at least s−δ.
8. **Theorem 3.** For s not an integer and bounded R^s light balls have a positive frequency near small dense balls around almost every point.

## Files

| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | 4870bcea350fcec02e2f9127efd9755a | text A |
| `blind_statements_A.md` | 71f43a460ed27055b64c36cd09a88504 | statements of A |
| `audit_hostile_A.md` (exchange: `n041_audit_hostile_A.md`) | b109713f422b59614ff5e230d206943c | hostile audit of A |
| `blind_reconstruction_A.md` (`n041_blind_reconstruction.md`) | 1997592c4c37cf03c03c4721f114bfb7 | blind reconstruction of A |
| `constructor_A2.md` | 0478c683dfdf18344d68a26203097711 | text A2 |
| `blind_statements_A2.md` | 89f384c66fade8e1c8f96f0111e585bf | statements of A2 |
| `audit_hostile_A2.md` (`n041A2_audit_hostile.md`) | 7a665bceb49e21bf47c5bca50b42ef49 | hostile audit of A2 |
| `blind_reconstruction_A2.md` (`n041A2_blind_reconstruction.md`) | a9e2eed1762e2aec3ffb8e60bdbd1243 | blind reconstruction of A2 |

Constructor B (`riesz-all-dimensions-2/one_scale_rigidity.md`, md5 e7e2a191981378adf27ae0116920c3fd) has an independent proof of a version of item 6 ("Theorem R"); the question is due to B. `CPLUS_AND_T_FALSE.md` (md5 2e95b6994e53fc53a542a91e1616bc08): counterexamples to two auxiliary inequalities; not used in the sheets and in the paper.

## Checks

- **A, hostile audit** (finished about 19:59 PT): Theorems 1–6 VALID or VALID WITH FIXES (F1–F11, K1–K7), no fatal error. **A, blind reconstruction** (level 1, finished about 19:42 PT): all six theorems PROVED.
- **A2, hostile audit** (20:21 to 20:33 PT): Theorem 1, Corollary 2, Theorem 3 and the lemmas VALID; fixes F1–F6. **A2, blind reconstruction** (level 1, 20:21 to 20:35 PT): all PROVED, with other proofs (Theorem 1 without entropy; Theorem 3 with smooth weights).
- **Third reading** by the integrator (20:40 to 21:00 PT): the common form of Theorem 1 (Section 3 of the audit of A2), the packing form of Theorem 3 (F5 there) and the companion for integers s were derived again, line by line, when the paper was written. No error was found.
- All checks were made by automated readers. Numerical tests are evidence only.

## Fixes of the audits, and where they were carried out

(`paper` = `paper/reflectionless-all-dimensions/main.tex`)

| Fix | Content | Carried out |
|---|---|---|
| A, F1 | Theorem 3 covers only a maximum at the vertex | paper, Theorem 1.6(a) and the text after it; the sheets do not claim more |
| A, F2 | integrability in Theorem 5(b) | Theorem 5 is not used |
| A, F3, F5, F10 | (MD) is equivalent to the non-existence of *all* nice reflectionless measures ≠ 0, so Theorem 6 is Theorem 1.1 of Jaye–Nazarov, arXiv:1309.6661 | not in the paper; sheet N045 cites [JN13] and says that the maximum of the density can be had by compactness |
| A, F4 | measures with ℋ^s(supp μ) < ∞ | as in [JN13]; nothing to do |
| A, F6, F9 | sketches in Section 5 of A | not used |
| A, F7 | (y₁)₊^β ℋ^j is reflectionless; the growth bound is needed at small and at large scales | paper, Section 7.4; sheet N045 |
| A, F8, K1 | order of the constants in Theorem 1; closed balls | paper, Theorem 1.5 |
| A, F11 | credit inside the project (`paper/reflectionless-growth`, Theorem C); the example for N060 | paper, Remark 7.1; sheet N060, item (34) |
| A, K3–K6 | principal values at infinity, limits | paper, Sections 7.2 and 7.3 |
| A2, F1 | equality in (a) does not mean that ν is flat | paper, Remark 9.7 |
| A2, F2 | the growth bound at large scales is needed for every s (lattices) | paper, Remark 9.7; sheets N041, N050 |
| A2, F3 | credits: Jaye–Nazarov–Tolsa, Li–Tam, Benjamini et al., Lee, Mecke, Last–Thorisson; Pigati for text A | paper, Sections 1.2, 1.3 and 7.2. Cheeger–Colding–Minicozzi was not added (equality case; not needed) |
| A2, F4 | cosmetic | paper, Section 8 |
| A2, F5 | packing form of Theorem 3 | paper, Theorem 1.7; sheet N041 |
| A2, F6 | text for the sheets | sheets N041 and N045: 0 < ε₀ ≤ 1, "small", "lattices", Vihtilä's theorem as the qualitative form |
| A2, F7 | which part needs the Gaussian kernel | not added |

## Statements in the paper that go beyond the reconstructed ones

1. **Theorem 1.7(a), (b)** (packing form): proof by the auditor, checked by the integrator; no blind reconstruction. The pointwise form (c) has passed both checks.
2. **Proposition 9.1** (common form of Theorem 1 of A2 and Theorem R of B: the growth exponent is at least the dimension of the span of the support, and s₁ is at most its mean): proof by the auditor from B and A2, checked by the integrator. The statements (a), (b) of A2 have passed both checks. Remarks 9.6 and 9.7: the same status as Proposition 9.1.
3. **Theorem 1.6(b), products** with Lebesgue measure, and item (34) of N060 for d ≥ 3: addition of the integrator; short proof, one reader.

## Known and new

Known: Vihtilä's theorem and the compactness method (Jaye–Nazarov); the growth of measures without force at all scales (Jaye–Nazarov–Tolsa, Lemma 4.4, after Mattila–Preiss); the entropy method (Benjamini, Duminil-Copin, Kozma, Yadin); the half-space solutions of the obstacle problem. New as far as we can tell (short search): Theorems 1, 3, 4 of A; Theorem 1 and Corollary 2 of A2; the explicit statement of Theorem 3 of A2 (minor).

## Status of the problems

All stay partial; no new pair (s,d) or (n,d) is settled. N041: two inequalities for all pairs with s not an integer. N045: restrictions on counterexamples. N050: a flatness statement at one scale. N055: one sentence on light balls. N060: items (34) and (35). N058 is not concerned.
