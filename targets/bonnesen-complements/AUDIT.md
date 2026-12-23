Curated by Paata Ivanisvili

# AUDIT — target `bonnesen-complements` (N109, complements; 22 December 2026, PT)

## 1. Object

| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | cd422922d22f4d7330a6902b01553231 as audited; 4fc48090c03c1b451c3db7c02d48e660 with the appended errata | Theorems 1–4, Lemma 4.1, Corollary, proofs |
| `audit_hostile_A.md` | 4036b263326971cfa72e6be34058ba6a | hostile audit; code in `code_audit_A/` |
| `blind_statements_A.md` | 74e4c74072da2055cffe90cfb87f2d7f | statements given to the blind reconstructor (level 1) |
| `blind_reconstruction_A.md` | d9c235c06e99f24291ab335266798286 | own complete proofs of all statements; code in `code_blind_A/` |

Working notes: `SKETCH.md`, `MAIN_READY.txt` (claim 4 there is worded too strongly, see F1). [CSP] = `targets/constant-sections-projections`, verified 02:53 PT.

Claims (M maximal sections, P projections, A central sections by hyperplanes):
1. For d ≥ 3 and 1 ≤ k ≤ d−1 there are non-congruent convex bodies in ℝ^d with equal volumes of maximal k-dimensional sections and of projections on k-dimensional subspaces, for every k-dimensional subspace.
2. For d ≥ 3, d ≠ 4, every C^∞ neighbourhood of the ball contains a one-parameter family of pairwise non-congruent smooth bodies of revolution with the same M and P.
3. Two C^∞ bodies of revolution about ℝe with positive curvature, equal P, and equal M near e satisfy H₂(y) = H₁(σy)+by to infinite order at the equator y = 0. If both boundaries are real-analytic, then K₂ = σK₁+be.
4. Let d be odd. For every sequence (C_k) there is a neighbourhood of the ball in which two bodies of revolution about ℝe with equal A, M, P and with ‖a‖_{C^k} ≤ C_k‖a‖_{C⁰}, ‖b‖_{C^k} ≤ C_k‖b‖_{C⁰} (a, b: difference and sum of the odd parts) satisfy K₂ = ±K₁. Corollary: in families that are smooth in (ε,y) and start at the ball, equality up to the sign to infinite order in ε.

## 2. Checks

| Check | Time (PT) | Result |
|---|---|---|
| Hostile audit A | 02:46–03:28 | all claims VALID; no gap; three required fixes of wording and credit (F1–F3) |
| Blind reconstruction A, level 1 | first version 03:17, final 03:28 | all claims VALID; own complete proofs; no correction of the statements |
| Third reading, when recording | 03:29–03:33 | the blind proof was read line by line; no gap |

**The two proofs.** *Claim 3:* the constructor multiplies the leading terms of a and b by parameters and expands the maximal section at the equator once; the blind proof uses the slope of the normal as the variable, Lagrange's formula for the sections, and an induction over the odd orders (first |α₁| = |α₂| at the first odd order, then the higher orders one by one). Both end with the same covariance of two even powers. *Claim 4:* the same second-order equations; the blind proof uses a three-parameter family of bodies instead of derivatives in function spaces, gives r₁ = 8 for every odd d, and has another proof of the lemma on Abel integrals. *Claim 1:* the same reduction to dimension k+1.

**Computations** (evidence, not part of the proofs). Audit: k-sections and projections computed directly in ℝ⁴, ℝ⁵, ℝ⁶ against the body in ℝ^{k+1}; the leading coefficient of claim 3 for eleven pairs with exactly equal projections, d = 3, …, 7 (relative error 10⁻⁸ in nine cases, at most 10⁻⁶), for d = 4 also from a closed formula; the second-order formulas of claim 4 to 10 digits, d = 3, …, 7. Blind reconstruction: the coefficients of claim 3 in rational arithmetic; central differences for claim 4; six planes in ℝ⁴ for claim 1.

## 3. Fixes

| Fix | Content | State |
|---|---|---|
| F1 | "no non-trivial pairs in smooth one-parameter families through the ball" is not what the Corollary says; equality only to infinite order in the parameter | errata E1; sheet |
| F2 | "close to the ball" depends on (C_k) | errata E2; sheet |
| F3 | claim 1 for odd k ≥ 3 needs only Nazarov–Ryabogin–Zvavitch 2013; only even k needs [CSP]; the pair depends on k | errata E3; sheet |
| F4 | two sentences on the pairs of [CSP] and central sections are not proved in the text | errata E4; not on the sheet |
| F5 | definition of y_f; meaning of "sharp" | errata E5 |

**Remarks with one check only (audit A, Section 2; not on the sheet).** R1: two different members of the family of [CSP] never have equal central sections if y₀ is close to 1 (proof of ten lines). R2: in ℝ⁴ the construction of Nazarov, Ryabogin and Zvavitch gives uncountably many pairwise non-congruent bodies with the same A, M, P in every neighbourhood of the ball. R3: claim 3 for quasi-analytic classes.

## 4. Known and new

* **Known:** d = 2, and k = 1 in all dimensions (bodies of constant width, classical); hyperplanes in even dimension, with equal A in addition (Nazarov–Ryabogin–Zvavitch, Mathematika 59 (2013), Theorem 2); equal A and P in every dimension, also for lower-dimensional sections and projections (Ryabogin–Yaskin 2013, who credit Gardner–Volčič 1994 and Goodey–Schneider–Weil 1997).
* **Consequences of known results:** claim 1 for odd k ≥ 3.
* **New as far as we can tell:** claim 1 for even k; claims 3 and 4. Claim 2 is part of the theorem recorded for [CSP].
* Literature status of N109 unchanged: STILL OPEN for odd d.

## 5. Open

1. For odd d: non-congruent bodies with equal A, M and P. By claim 4, bodies of revolution near the ball can have this property only with stronger and stronger oscillations.
2. Pairs with real-analytic boundaries of which neither is a body of revolution. (If one of them is a body of revolution and both boundaries are real-analytic with positive curvature, the bodies are congruent: claim 3 and Theorem D of `paper/bonnesen-klee-uniqueness`.)
3. Constant M and constant P (N110).

Recorded 22 December 2026, 03:33 PT: sheet N109 (part "Complements", head, open points, credits), `catalog/openness/D_convex.md`, dated notes at P137-Q2, P137-Q9 and P073-Q1 in `catalog/papers/P137.md`, `catalog/papers/P073.md` and `CATALOG.md`, index entry, `PROGRESS.md`.
