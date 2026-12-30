Curated by Paata Ivanisvili

# STATUS: paper/reflectionless-all-dimensions

Status: DRAFT, paper audit pending

- Title: "Reflectionless measures for Riesz transforms in all dimensions: a virial inequality for positive measures, Wolff energy and growth". Version 1 (draft), 29 December 2026, 21:03 PT, 29 pages, `amsart`, 25 references. No code: no proof uses a computation.
- Problems: N041, N045, N050, N055, N060 (all stay partial). It also concerns N052. No new pair (s,d) of N041, N045 or N050 is settled.
- Targets: `targets/riesz-all-dimensions-3/` (constructor C), `targets/riesz-all-dimensions/` (constructors A and A2).

| file | md5 |
|---|---|
| `main.tex` (1394 lines) | cf87ff32ddaf8a6b7f750aca744bbc0c |
| `main.pdf` (29 pages) | 338f87f5aab3c1648ddc777b9dab57ad |

Build: two runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory: no errors, no undefined references, no overfull boxes. The md5 of the PDF changes with every build. No git command that writes was run.

## What is new (as far as we can tell)

1. Theorem 1.1: a nonzero reflectionless measure has infinite Wolff energy; all 1 < s < d, no upper density bound (for d−1 < s < d and for nice measures there is no nonzero one, known).
2. Theorem 1.2: growth along a sequence of radii with an exponent larger than s/2, for all s > 2 and all d. New are the s in a part of 8 < s < d−7, d ≥ 23. Question 10.4 of Jaye and Nazarov as printed (all large R) stays open.
3. Theorem 1.3(b): coercivity of the virial form on positive measures for κ = (s+1)/2, s ≥ 7, in all dimensions. Part (a) for κ ≤ 4 (signed measures) has a new short proof; the constants do not depend on d.
4. Theorem 1.4: failure of the Wolff energy bound gives a random reflectionless measure with the weight (density)².
5. Theorem 1.5 (light parts are nearly flat) and Theorem 1.6 (cones; orthogonal planes).
6. Theorem 1.7: dense balls with few light balls satisfy a packing condition (s not an integer). Known method and known main ingredient (Vihtilä); the statement was not found in the literature. Minor.
7. Theorem 1.8 and Corollary 1.9: the force at one scale.

## Sources

| file | md5 |
|---|---|
| `targets/riesz-all-dimensions-3/constructor_C.md`, version 1 (audited) / 2 / 3 | 46b67c5984487c3c15a1c8483a12514a / 36d6f606947c04d24ca1c3929f95f02a / dbf21b72f3127dd09f64ef05f7c801c9 |
| hostile audit of C, `n041C_audit_hostile.md` | b8bb63912db0751893615525d609de7b |
| blind reconstruction of C, `n041C_blind_reconstruction.md` | 9153fb5f3eff695f03cb0ee3c055cd63 (first used in the version 12155784857b05646ef34ba0fb317b8d) |
| `targets/riesz-all-dimensions/constructor_A.md` | 4870bcea350fcec02e2f9127efd9755a |
| hostile audit of A, `n041_audit_hostile_A.md` | b109713f422b59614ff5e230d206943c |
| blind reconstruction of A, `n041_blind_reconstruction.md` | 1997592c4c37cf03c03c4721f114bfb7 |
| `targets/riesz-all-dimensions/constructor_A2.md` | 0478c683dfdf18344d68a26203097711 |
| hostile audit of A2, `n041A2_audit_hostile.md` | 7a665bceb49e21bf47c5bca50b42ef49 |
| blind reconstruction of A2, `n041A2_blind_reconstruction.md` | a9e2eed1762e2aec3ffb8e60bdbd1243 |
| constructor B, `one_scale_rigidity.md` (Theorem R) | e7e2a191981378adf27ae0116920c3fd |

## Map, and who checked what

"Audit" = hostile audit, "blind" = blind reconstruction, "integrator" = the author of this draft. The integrator was the hostile auditor of text C. So for the parts from C he is not an independent third reader; for A and A2 he is.

| Result | Source of the proof in the paper | Checks before the paper |
|---|---|---|
| Lemmas 2.1, 2.2 | C, Section 2, and blind C (Lemma B1, D1); JN II, Lemma 10.1 | audit, blind |
| Lemma 3.1, Theorem 1.3(a) | C, Section 3 | audit; blind (other proof) |
| Lemma 3.3 | blind C (Lemma C1), simplified by the integrator: product formula for the Gamma function in place of digamma estimates, direct computation at y = 0 | blind; audit for the constructor's version (other kernel) |
| Lemma 3.4, Theorem 1.3(b) without computer | integrator (constant η(s) not explicit); blind C, Part G, has another computer-free proof | integrator only; the statement: audit, blind |
| Remark 3.5 (range up to κ ≤ s/2+1) | blind C, Proposition G1 | integrator |
| Corollary 3.6, Lemma 3.7 (regularized fields) | blind C (A5, B1) | blind; the constructor's version: audit |
| Theorem 1.1, s > 3 | C with the simplifications of blind C | audit, blind |
| Theorem 1.1, s ≤ 3 | blind C (B2), with the kernel and the positivity from [SF]; strong convergence replaces fix F1 of the audit | blind; audit for the constructor's version |
| Theorem 1.2 | C, version 2, Section 4.6; rewritten with E(R) = ∫_{B(0,R)} U dμ | audit (with version 2); blind for g < min{4, s−1} (2 < s < 7) and g < G*_s, (s+1)/2 ≤ G*_s ≤ s/2+1 (s ≥ 7). **The larger exponents for s > 5 have one check only** |
| Theorem 1.4 | blind C (Part E) | audit, blind; W = ∞ for all s by Theorem 1.1 |
| Theorem 1.5 | A, Theorem 1 (fixes F8, K1) | audit, blind |
| Theorem 1.6(a) | A, Theorem 3 (with F1, K6 and the auditor's remark on ∇F(0,1)) | audit, blind |
| Theorem 1.6(b) | A, Theorem 4; the products ν_s ⊗ m_j are an addition of the integrator | audit, blind; the products: integrator only |
| Section 7.4 | A with F7 | audit |
| Lemma 8.1 | standard, integrator | – |
| Lemma 8.2 (Vihtilä) | A2, Lemma 5 | audit, blind (other proof) |
| Theorem 1.7(a), (b) | audit of A2, F5 (packing form); the Riesz system estimate is proved directly | the auditor and the integrator; **not reconstructed blindly** |
| Theorem 1.7(c) | A2, Theorem 3, derived from (a) | audit, blind |
| Theorem 1.8, Proposition 9.1 | audit of A2, Section 3 (common form): Step 2 of constructor B, Lemma 4 of A2; Lemma 9.4 in the form of the blind reader | (a), (b) as in A2: audit, blind (other proof). The common form: the auditor and the integrator |
| Corollary 1.9 | A2, Corollary 2 | audit, blind |
| Remark 9.6 (integer s) | audit of A2, Section 3 | the auditor and the integrator |
| Remark 9.7 (lattices) | audit of A2, F1 and F2 | the auditor and the integrator |

## Points that a paper auditor should attack

1. Lemma 3.3: the claim that positivity follows coefficient by coefficient in powers of t; the reduction to y = 0; the polynomial P(u).
2. Lemma 3.4: the choice of ε and η for small and for large w.
3. Theorem 1.2: the recursion (5.6) for the upper exponent of E, its fixed point, and the lower bound with the energy tensor (Lemma 5.2); the exponents for 5 < s < 7 and s ≥ 7.
4. Theorem 1.1 for s ≤ 3: the use of [SF, Theorem 1.2, Corollary 1.3(a), (5.10)], and the choice of g with the moment conditions (4.4).
5. Lemma 6.3 (Bessel inequality (6.5)) and the passage to the limit of the pairing.
6. Theorem 1.7: independence of the constants from the norm of R; the count of the points x_{k',i'} in the proof of (8.4); limits of closed balls.
7. Theorem 1.8: finiteness of the entropies in Lemma 9.2; Lemma 9.3 (one step, mean ergodic theorem, no central limit theorem); Lemma 9.4 for vectors a(ν) that depend on ν.
8. The comparison with the literature in Section 1.3, above all the pairs that were known before for Theorem 1.2, and [JNT, Lemma 4.4], [LT], [BDKY] for Theorem 1.8.
9. The numbers of theorems in the companion papers [SF], [SFR], [Gr], [RP], [RM].

## Not in the paper

Theorems 2, 5, 6 of constructor A (exact identities for random measures; (MD), which by F10 is equivalent to the non-existence of nice reflectionless measures); the heuristic parts of A, A2 and C; the integrator's own unaudited remark on growth for all large R (Section 10 of the audit of C); the counterexamples of constructor B to two auxiliary inequalities.
