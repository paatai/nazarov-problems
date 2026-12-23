Curated by Paata Ivanisvili

# Independent reading 3: Sections 1.5 and 9 (complements) of `paper/bonnesen-counterexample`

22 December 2026, 05:22–05:38 PT. Text read: `main.tex` md5 cc2110650223f7510a40534371220230 (26 pages, FINAL).

**Verdict: ACCEPT WITH FIXES. Fatal 0, major 0, minor 7.** All statements of Section 1.5 and all proofs of Section 9 are correct and complete; the seven points concern wording, one missing reference and notation. They are applied (`code_audit3/fixes.diff`, tested; new `main.tex` md5 14e473a34598260af85bf7d28d8c3361, 26 pages, no warnings). No theorem and no number of a statement, equation or section changed; in the proofs only two letters are different (points 6, 7) and one reference is added (point 5).

**Independence.** Every step was derived from the printed text before any other file of the folder was opened. `STATUS.md` and `REVISIONS.md` were read after that, for the merge. Not read: `AUDIT_paper_1.md`, `AUDIT_paper_2.md`, `SECOND_CHECK_optional.md`, `code_second_check/`, the target folders (of `code_audit2/fixes.diff` only the first three lines, for the format). Of Sections 2–8 I checked again what Section 9 uses: formulas (2.1)–(2.3), Lemmas 2.1, 2.2, 2.3 and 2.5, and the last paragraph of Section 7 (the axis of a body of revolution that is not a ball).

## Result for each statement

| Statement | Proof |
|---|---|
| Theorem 3 (k-dimensional sections and projections, 1 ≤ k ≤ d−1) | complete and correct |
| Lemma 9.1 (inverse of g ↦ g − yg′; even parts of bodies with the same projections) | complete and correct |
| Theorem 4, first part (equality to infinite order at the equator) | complete and correct |
| Theorem 4, second part (real-analytic boundaries) | complete and correct |
| Consequence in Section 1.5 and in the abstract (only one body is a body of revolution) | correct, by Theorem 4 and Theorem D of [Iv]; the condition d ≥ 3 was not written (points 1, 2) |
| Lemma 9.2, Lemma 9.3 (Abel integrals, d odd), and the counterexample for even d after Lemma 9.3 | complete and correct |
| Theorem 5 (equal A, M and P, d odd, near the ball) | complete and correct |
| Corollary 2 (smooth families) | complete and correct |

## What was derived again

**Theorem 3.** k = 1: chords and widths depend only on K − K; 1 + ε⟨v,e⟩³ gives K₂ − K₂ = 2B. For 2 ≤ k ≤ d−1 and n = k+1 ≤ d a subspace W ⊃ V, e of dimension n exists; the reflection in W gives K|W = K ∩ W; projection to W translates K ∩ (V+ξ) into K ∩ W, so both k-dimensional functions are those of the body in ℝⁿ. n ≠ 4: Theorem 1 (n ≥ 3); n = 4: [NRZ13, Theorem 2]. Non-congruence: the argument of Section 7 works for every d ≥ 3 (at a point outside the plane of two different axes the two tangent hyperplanes of the parallels are different).

**Lemma 9.1.** (g/y)′ = −g♮/y²; the formula for g; loss of two derivatives; the orders at 0. (ii): the even part Θ of p₁^{d−1} − p₂^{d−1} satisfies ((1−y²)^{(d−1)/2}Θ)′ = 0, so Θ = 0; the quotient at (1,0) is (d−2)/2.

**Theorem 4.** Normalization and the case that a or b is flat; the orders 2i+1, 2j+1 ≥ 3 and 2n = 2i+2j+2 of g; the powers of r in (9.4)–(9.7) and the smoothness in r²; Σ is constant for r = 0; ∂Ψ/∂r² at r = 0; the cancellation of Z₂; the change of variables t = w − ξ/q₀ + ξξ′/q₀² + O(3); the cancellation of wξξ′; (9.9); the maximum over ς; the covariance (9.10); the symmetry (ς,λ,μ) ↦ −(ς,λ,μ); (9.11); the error O(r^{2n−2}) from ν; Brunn's theorem. The difference is M_{K₁}(u) − M_{K₂}(u) = ½ r^{2i+2j}(γ + o(1)), γ ≠ 0.

**Lemmas 9.2, 9.3.** The half-integral order is used twice: all binomial coefficients of m−1 are different from 0 in (ii), and ℐ^{1/2} turns the order into the integer n = (d−1)/2 in (iii). In Lemma 9.3 I checked the steps (1)–(4) one by one, also for y_f = y_g = 0 and for an interval (α,β) that begins at y_g.

**Theorem 5.** r₁ does not depend on x; r = r₁ + 3 is what Lemma 9.1 needs for convergence in C^{r₁}; the exchange of a and b; (9.13), where only α ≤ β is used for the remainder; the radial function up to third order; (9.14); the equation y(1−y²)w′ = (1+(d−1)y²)w and its unbounded solution; D²ℬ − D²𝒜 = −ℒ⊗ℒ/∂_τ²S₁; (9.16).

**Corollary 2.** Taylor's formula in ε with k ≥ 1, the constants C_j, and flatness of E₁ − E₂.

## Minor points (all applied)

1. *Abstract.* The last sentence did not say d ≥ 3. For d = 2 it is false: a disc and a planar body of the same constant width with a real-analytic boundary, h = 1 + ε cos 3θ, have the same two functions. Now: "two convex bodies in ℝ^d, d ≥ 3, with …".
2. *Section 1.5, the consequence of Theorem 4.* The same condition added.
3. *Section 1.5, k = 1.* "a ball and a body of constant width" → "a ball and another body of the same constant width".
4. *Section 1.5, after Corollary 2.* "must oscillate more and more" was not explained and the smoothness was not said. Now: for a sequence of pairs with H₁, H₂ → 1 in C^∞, for some k one of the quotients ‖a‖_k/‖a‖₀, ‖b‖_k/‖b‖₀ is unbounded. (This follows from Theorem 5 with C_k = supremum of the quotients.)
5. *Section 9, first paragraph, and before (9.7).* That a smooth even function of ϱ is a smooth function of ϱ² (Whitney, Duke Math. J. 10 (1943), 159–160) is used for H ∈ C^∞[−1,1] at the poles and for the smoothness in (r²,t). It is now said and cited: new entry [Whi43].
6. *Lemma 9.1(ii).* The letter Γ was a function there and the gamma function in Lemma 9.2. The function is now Ω.
7. *Section 9.3, Conclusion.* i was the index of the body and an exponent in the same lines. The body is now called K.

## Cited theorems

- [NRZ13, Theorem 2] (arXiv 1112.3976 read): d ≥ 4 even, two "essentially different" bodies of revolution with equal A, M, P; both are obtained by rotation about the x₁-axis (Section 4 there), so "a common axis" is right.
- [RY13, Section 2] (arXiv 1201.0544 read): Theorem 2.4 with i = k for the sections through the origin and Proposition 2.5 for the projections, for one pair and all k. The sentence in Section 1.5 is right.
- [Iv, Theorem D] (`paper/bonnesen-klee-uniqueness`, md5 7149d44e35441fc9b539800573f48d48, statement read): for d ≥ 4, and for d = 3 if K₂ is strictly convex, a translate of K₂ is a body of revolution about the same axis. This is what Sections 1.4(c) and 1.5 use. Its proof was not read again.
- [Gro96, Section 3.4]: the title of this section is "Some Integral Transformations and the Funk–Hecke Theorem" (table of contents of the book); that the multipliers of even degree of the cosine transform and of the integrals over great subspheres are not 0 was compared with lecture notes of R. Schneider. The book itself was not seen.

## Consistency with the rest of the paper

Abstract (after point 1), the paragraph after Theorem 1, Section 1.4(c), questions (1) and (2) of Section 1.7 and Section 1.8 agree with the statements of Section 1.5. The bodies of [NRZ13] agree with Theorem 4: their two profiles coincide near the equator, and the boundaries are not real-analytic.

Novelty ("as far as we know"): two searches on 22 December 2026 (web, arXiv) found no earlier version of Theorem 3 for even k, of Theorem 4 or of Theorem 5. Near miss: *On determination of convex bodies by their section functions*, arXiv:2610.10229 (October 2026), on parallel section functions at given distances; no maximal sections, no projections.

## Numerical and symbolic controls (`code_audit3/`; not used in any proof)

- `check_theorem4.py`: pairs of profiles with exactly equal projections, d = 3, 4, 5 and (i,j) = (1,1), (1,2); M computed from the volume formula of Lemma 2.3 only. The quotient of M_{K₁} − M_{K₂} by ½γr^{2i+2j} tends to 1 with an error of order r², for example 1.0057, 1.0017, 1.0005 for r = 0.2, 0.1, 0.05 (d = 3).
- `check_theorem5.py`: D𝒜, D²𝒜 and D²ℬ at the ball by differences, d = 3, 5, 7 and x = 0.35, 0.8; relative errors below 2·10⁻¹².
- `check_algebra.py`: the identities behind (9.1), (9.9), (9.14) and the differential equation for w.

## Outside this folder (not changed)

The condition d ≥ 3 of point 1 is also not written in two sentences of sheet N109 (`problem.tex`, line 49, "A body of revolution with a real-analytic boundary …", and line 209, "With (iii) below this gives …") and in point (1) of the complements in its index text. The theorem on the sheet has it. Adding "in ℝ^d, d ≥ 3" is enough.
