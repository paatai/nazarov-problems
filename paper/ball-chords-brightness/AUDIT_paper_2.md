Curated by Paata Ivanisvili

# Paper audit 2 of `paper/ball-chords-brightness/main.tex`

**Object:** `main.tex` md5 c1174dfedaac8f312f9aaa8522ca4f62 (15 pages), 22 December 2026. First version of this report: 09:44 PT; final version: 10:04 PT.
I did not open the report or the code folder of the other auditor. I read STATUS.md and the `AUDIT.md` of the target. (I did not take part in the constructions, audits or blind reconstructions of this target.)

**Verdict: ACCEPT WITH FIXES. FATAL 0, MAJOR 0, MINOR 9.** All statements are correct as printed and all proofs are complete.

## 1. Statements

| Statement | State before | Result of this audit |
|---|---|---|
| Theorem 1.1 (chords, ℝ³) | checked twice | correct; Sections 2–4 and 6 checked line by line |
| Theorem 1.2 (sections, d = 3,…,6 and case (b)) | checked twice (blind reconstruction of A2 closed at 09:21 PT) | correct; Sections 2–5 checked line by line |
| Corollary 1.3 | follows from Theorem 1.1 and [MM96, Theorem 3] | correct |
| Theorem 1.4 (k-dimensional sections near a ball) | checked twice | correct; Section 7 |
| Theorem 1.5 (infinitesimal version) | checked twice | correct; Section 8 |
| **Remark 7.1** (k = (d−1)/2, d odd) | not checked before | **proof complete and correct** (Section 2 below) |
| **Remark 8.1** (even φ) | not checked before | **proof complete and correct** |
| Section 9, numerical remark on d ≥ 7 | numerical | confirmed: for d = 7 the bounds of Section 5 miss a contradiction by 0.4 % (relative to 2ϱ−2, at η ≈ 0.497), for d = 8 by 30 % |

The paper claims nothing beyond the sheet and `AUDIT.md`, except for the two remarks.

## 2. What I derived again

- *Lemma 2.1.* (a) semiconcavity of ρ^p from the gauge function, semiconvexity from (2.1). (b) Cauchy's formula and injectivity of the cosine transform. (c), (d) The change of variables (2.6) for Borel sets, N⁻¹(null) null, a single preimage for almost every normal, both fundamental forms. (2.5) and (2.7) also tested for explicit bodies in dimensions 3, 4, 5 with the Jacobian of the Gauss map (relative error 2·10⁻¹⁰).
- *Lemma 2.2, 2.3.* a+bκ² = 2κ; the maximum over x ≥ −1 of n+x−nq(1+x)^{(n+1)/n} is n−1+Q/(n+1)^{n+1}; maximum principle for Q ≤ 1.
- *Section 3.* γ₂,…,γ₅; Talenti's argument (derivative of a monotone function, coarea formula); Lemma 3.2: symmetrisation at ±θ, Ψ, Jensen, log(2−e^{−y}) ≤ y/(1+y).
- *Lemma 4.1.* Choice of θ in a set of positive measure; h_L(ν₁)^p = 2−A; the use of Lemma 2.3 at θ ∈ Ω; (4.2).
- *Lemma 5.1.* The tangent plane at (m,1), the exponents of t, the cancellation of the constant terms, m^nκ²−m^{n+1}κ(κ+η) = −m^{n+1}ηκ(1−kκ), the identity for M, x ≤ (2/n)δ/(k(1+κ)). Also tested at 48 000 random parameter values (n = 2,…,11).
- *Lemma 5.2.* Case 1: χ′ > 0 and the factorisation (3k−1)(−k³+11k²+9k−3); Case 2: n ≥ 6, the functions Y₅, Y₄, Y₃ and the case n = 2 with all numbers.
- *Sections 5.3, 5.4.* All coefficients of the table, the comparison of G₁ and G₂, Lemma 5.3 (projections along e and orthogonal to e), the table of f_n.
- *Section 6.* Lemma 6.1; the claim (6.2); the quadratic form and the closed formula (6.3); Lemma 6.2 (a(w₂−w₁) = J); facts (i)–(iv); the table.
- *Section 7.* Expansion of ρ_K^n+ρ_L^n, monotonicity of Φ in x (1+p ≤ n is used), Taylor polynomials with the right signs, the minimum over α, 2p > n.
- *Remark 7.1.* From (3.3) with c = η: {F > τ} has at most the measure of {ηψ > τ} in the half-sphere; so ∫_ΩF ≤ ½λ_nηω, and ∫_ΩF² ≤ η∫_ΩF, ∫_Ω|∇F|² ≤ nη∫_ΩF give the factor λ_n in (7.2). λ_n < 1: equality in Poincaré's inequality would give nψ = −Δψ = n, but ψ = 0 on the boundary. The lower bound uses only 1+p ≤ n, m ≤ 3 and the signs of the binomial coefficients of (1−α)^m+(1+α)^m, which hold for m = 2. It includes n = 2, p = 1 (λ₂ = 4 log 2−2 = 0.77…). For chords in ℝ⁴ the two constants are 6 (lower) and 9λ₃ = 6.75 (upper); so the last sentence of the remark is right.
- *Section 8.* The distribution ∇²G_u+G_uI, Bochner's formula, Y, the two bounds for the constant; (8.1) tested numerically for d = 3, 4.

**Independent test of the main contradiction** (`check_bounds.py`, floating point): the right side of (4.1) was minimised over all (a,x) allowed by (4.2), without Lemmas 5.1, 5.2, 6.2 and the table. The minimum exceeds the upper bound of 2ϱ for all Q; the smallest excess relative to (upper bound − 2) is 75 %, 6.7 %, 71 %, 35 % for n = 2, 3, 4, 5 and 20 % for chords. (For n = 3 the value 6.7 % occurs at Q ≈ 66, where only 2ϱ ≤ 4 is used.)
**Table of Section 6.3** (`check_table.py`, interval arithmetic on a subdivision, without the monotonicity statements): all lines confirmed. The two scripts of the paper run without failure.

## 3. Literature and credit

Compared with the texts: the two quotations and Questions 10, 11, 13 of the survey [RYZ12] (Section 7); Problem 1 and the last sentence of [ANRY23]; [MM96, Theorem 3]; [PC70, Theorem 4]; [NRZ13, Theorem 1] (d = 4), [NRZ14, Theorem 1] (d ≥ 3); [RY13, Corollary 2.3]; Theorem 7 of [AAJM26]; the companion paper [Iv] (no mirror hyperplane; second-order formula). All are quoted correctly. Bibliographic data of all entries with a DOI agree with the publisher's records; the volume of [RYZ12] and the paper [Hug08] have the years 2013 and 2009.
[MM96, Proposition 1] also contains the statement that is credited to [PC70, Theorem 4] (fix 3).
Two searches (constant brightness and equichordal point; intersection body and projection body both balls) found no earlier answer to Question 13 and no earlier version of Theorem 1.2.
*Not checked:* the texts of Bonnesen–Fenchel, Gardner's book, Nakajima 1926, Talenti 1976.

## 4. Issues (all MINOR; `code_audit2/fixes.diff`)

| No. | Place | Old → new |
|---|---|---|
| 1 | macro `\vr` | the constant ϱ and the radial function ρ look alike; both occur in the formula in the proof of Lemma 6.1(a). New symbol Γ (one line) |
| 2 | Section 1.2 | "As far as we know, these results are new." → "These results are new as far as we can tell." (house style) |
| 3 | Section 1.3 | constant width and an equichordal point: add "see also [MM96, Proposition 1]" |
| 4 | Section 1.3 | "So Theorem 1.2 is a property of the ball." → "So the analogue of Theorem 1.2 for two arbitrary bodies is false." |
| 5 | table in Section 5.3 | 273.4 → 273.3 (the entry is 273.287, rounded up) |
| 6 | Section 6.3 (i) | "R is increasing": the proof needs J(Q,a_Q) > 0; add the value 0.318… at Q = 4.9 |
| 7 | Section 7, p = n | say how Theorem 1.2(b) is applied: (1−ε)B satisfies the condition for small ε |
| 8 | label [Hug08] | [Hug09] (year of the volume) |
| 9 | label [RYZ12] | [RYZ13] (year of the volume; the companion paper uses this label) |

House style: author line, pdfauthor, acknowledgment sentence as required; no other names, companies or addresses. Clean build before and after the fixes (three runs, no warnings, no overfull lines, 15 pages).

## 5. Optional addition: Theorem 1.2 for d = 7 without the additional hypothesis (`code_audit2/optional_d7.diff`)

*To be used only after a second check.* The diff is made against `main.tex` with `fixes.diff` applied (also `code/constants.py`); it compiles without warnings (16 pages). Section 9 of the paper says that for d = 7 the two bounds miss a contradiction by a small margin. The number λ_n of Remark 7.1 closes this gap.
1. *Better upper bound* (new Lemma 3.3): {F > τ} has at most the measure of {ηψ > τ} in the half-sphere, so ∫_ΩΨ(F) ≤ ½ωΨ(λ_nη), and 2ϱ−2 ≤ η log(2−e^{−nλ_nη}). For n = 6: γ₆ = (6/5)log 2+9/10, λ₆ = (12/5)log 2−47/50 = 0.7235….
2. *Condition (5.2)* for n = 6 with k₁ = k₀: Y₆(η) > 1.9 > (7/6)² for η ≥ η₆ (concavity on [η₆,½], tangent of log(η/(1−η)) on [½,1)).
3. *Final inequality* e^{−6γ₆η}((1−η)^{−6}−1−6η) > η log(2−e^{−6λ₆η}) for 0 < η ≤ 6/7: one tangent line at η = 0.3 for η ≤ 0.4, and one at η = ½ for η ≥ 0.4 (both by convexity; the smallest quotient of the two sides is 1.048).
4. *Case 7q < 1:* r₀ > 1/10 by Lemma 5.3, and D(Q−7) > 2 for all Q ≥ 7⁶.
So Theorem 1.2(a) holds for 3 ≤ d ≤ 7, and the hypothesis on the inner ball is needed only for d ≥ 8. `check_d7.py` confirms all numbers, checks inequality 3 in interval arithmetic on (0,6/7], and minimises the right side of (4.1) directly (excess 4.8 %). According to `AUDIT.md`, Section 6, the case d = 7 was also obtained in the blind reconstruction of A2 by a different, computer-assisted method. The two proofs are independent; I have not read that file.

For d = 8 the same argument fails (quotient 0.72).

**Observation on all d ≥ 8 (not a proof).** Instead of the supremum Q one can integrate. Let η(ν) = 1−h_K(ν)s_K(ν)^{−1/n}. The changes of variables ν = N(θ) and ν = Ñ(θ) in ∫s_K χ(η)h_K^{−m}dσ give, together with the pointwise inequality behind (4.1), a relation in which deep points of Ω have a small weight. For small deviations and χ(η) = η³ the two sides differ by the factor (n+3)/3, which grows with n. Numerical tests of the pointwise inequality for n ≤ 20 are positive. This suggests that the hypothesis in (b) can be removed for all d. It needs a separate constructor.
