Curated by Paata Ivanisvili

# AUDIT — target `constant-maximal-sections-2` (problem N110; 29 December 2026, PT)

**Subject.** Bonnesen's question (Problem 1 of the survey of Alfonseca, Nazarov, Ryabogin and Yaskin, 2023; Nazarov, Ryabogin and Zvavitch 2013): is a convex body in ℝ^d, d ≥ 3, with constant maximal sections M_K and constant projections P_K a ball? Known near the ball before this target, for d = 3: the second-order equation V_φ = const, and rigidity for support functions of bounded degree (target `bonnesen-constant-sections`).

## Verdict (29 December 2026, 19:55 PT): VERIFIED (hostile audit and blind reconstruction passed); the question of the source stays OPEN

Notation: Q_ρ = {z ∈ ℂ^d : z·z = 1, |Im z| < sinh ρ}, a complex neighbourhood of the sphere.

1. **Theorem 1.** For every d ≥ 3 there is ρ_d < ∞ such that every odd function that is holomorphic on Q_{ρ_d} and has constant V_φ is linear. No bound for φ.
2. **Theorem 2.** For every d ≥ 3 there are ρ_d < ∞, ε_d > 0 such that a convex body with h_K = 1 + f, f holomorphic and |f| ≤ ε_d on Q_{ρ_d}, is a ball if M_K and P_K are constant on some non-empty open set of directions.
3. **Theorem 3.** For every ρ > 0: if Theorem 1 holds on Q_ρ, then Theorem 2 holds on Q_ρ with some ε(ρ,d) > 0.
4. **Corollary 4.** For ρ > ρ_d and A < ∞ the ball has a Hausdorff neighbourhood without counterexamples in the class |h_K| ≤ A on Q_ρ.

Checked by the hostile audit only: Proposition 7 (growth of solutions), Corollary 8 (families through the ball), Proposition 10 (waves of high frequency in the plane) of `constructor_A.md`; Remarks 1 to 3 of `constructor_A2.md`.

**Not proved, and not claimed:** smooth bodies near the ball; real-analytic bodies with a small complex neighbourhood; bodies far from the ball. ρ_d and ε_d are not computed.

## Files

| File | md5 | Content |
|---|---|---|
| `constructor_A2.md` | ef82d5b1f1b9dacd9549f57eb3e56340 | main text, all d ≥ 3 |
| `constructor_A.md` | 75437e1d10c08623625aa26ba4c185ac | d = 3; Propositions 7, 10, Corollary 8 |
| `blind_statements_A2.md` | 00320b99eb31a296b19c3f20637de985 | statements for the blind reader |
| `audit_hostile_A.md` | 8986d780306c55a17a2bfcbbe70e1420 | hostile audit of both texts (in the shared folder: `n110_audit_hostile_A.md`), programs `n110_audit_code/` |
| `blind_reconstruction_A.md` | 20983b514dcb19dce8979752bf59cf94 (final version, 20:14 PT) | blind reconstruction, level 1 (in the shared folder: `n110_blind_reconstruction.md`), programs `n110_blind_code/` |

## Checks

- **Hostile audit** (19:12 to 19:42 PT): Theorems 1 to 3, Corollary 4, all lemmas, Remarks 1 and 3 VALID; also Theorems A, B, C, Propositions 7, 10 and Corollary 8 of `constructor_A.md`. Every step was derived again; the order of the constants is written out. Eleven test programs, among them: the second-order identity at real and complex directions for d = 3, 4, 5; the Laplace estimates for d = 3, 4, 5 with non-Gaussian profiles; exact formulas for ellipsoids (all d) and cubic harmonics (all d, Cartan's cubics included); the analytic continuation of the true maximum M_K for a body that is not a ball.
- **Blind reconstruction** (level 1, statements only; 19:12 to 20:14 PT): all four statements PROVED, no hypothesis added, by a different method: weighted supremum norms on Q_ρ and compactness; for Theorem 1 a quadratic functional of holomorphic functions on the disc; for Theorem 3 a blow-up at the boundary of Q_ρ. A second reader of that report found one formal gap (Section 12), which was repaired there. Theorem 1 holds also for complex-valued functions (both checks).
- Tests are evidence only; no proof depends on them. All checks were made by automated readers.

## Fixes of the audit, and where they were carried out

| Fix | Content | Where |
|---|---|---|
| F1 | Lemma 7(c) of A2: c₂ so small that s₀ ≤ δ/64 | not needed in the paper: Section 6.3 follows the blind reconstruction (Lemma 6.7) |
| F2 | proof of Lemma 2 of A2: two meanings of κ₀ | paper, Lemma 3.5 (h and h_j) |
| F3 | second-order formula for d > 3 in the class C³ | paper, Proposition 6.15: all d ≥ 3, class C², relative error |

`constructor_A2.md` and `constructor_A.md` were not changed; the fixes are in the paper only.

**Corrections.** (1) Theorem 1 is stated in the paper for complex-valued functions. (2) The hostile audit cites the introduction of Gardner, Ryabogin, Yaskin and Zvavitch (arXiv:1101.3364) for "Problem 8.9(ii)"; the passage is in Section 4. Sheet and paper have the right place. (3) The short statement "the analytic category is settled" would be wrong: Lemma V is proved for functions that are holomorphic on one fixed large neighbourhood Q_{ρ_d}, not for all real-analytic functions.

## Proofs in the paper that differ from the audited text

1. Decay of the components (Lemma 2.7) and the formula for P_K − A_K (Lemma 6.7): from the blind reconstruction, because they are shorter and give cleaner error terms.
2. The bound for the inverse of Δ + n on even functions (Lemma 6.4) uses Lemma 2.7 in place of the heat kernel.
3. New and seen by one author only: Proposition 6.15, Remark 6.17, part (c) of Lemma 2.7. The paper auditors should begin there. **Note of 29 December 2026, 21:47 PT:** both paper auditors have checked these three statements: VALID. The paper is final (commit e7e36a16d).

**Independence.** The integrator is the reader who made the hostile audit. The integration is therefore not a third independent reading.

## Known and new

New as far as we can tell (searches of 29 December 2026): Theorems 1 to 3 and Corollary 4. No earlier rigidity theorem for the pair (M_K, P_K) in an infinite-dimensional neighbourhood of the ball was found. Gardner's update of 14 September 2026 (p. 37) says that parts (ii) and (iii) of Problem 8.9 "appear to be open"; part (ii) is the question. The method is that of Wiman and Valiron (survey of Hayman 1974), with the maximum modulus in place of the power series (Macintyre 1938; Bergweiler, Rippon and Stallard 2008).

## Status of N110

`partial`, unchanged. The question is open for smooth bodies near the ball, for real-analytic bodies with a small complex neighbourhood, and for bodies far from the ball.
