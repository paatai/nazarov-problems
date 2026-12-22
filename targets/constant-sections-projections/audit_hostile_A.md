Curated by Paata Ivanisvili

# N109, Bonnesen's question in odd dimensions: hostile audit A

**Object:** `constructor_A.md`, final version, md5 8da2001cc291b891cc2573ad4fc3e2e9 (01:32 PT). I started with the version of 01:18 PT (md5 26fd757adc9717f3f3f0d9590afe06c9) and compared the two line by line: only wording, details in (T1)–(T3), the interval J in Section 3, a more explicit Step 4 in Section 4, numerics, literature and the sheet text were changed. The mathematics is the same.
**Started:** 22 December 2026, 01:23 PT. Not opened: every `blind_*` file, `audit_hostile_B.md`, `code_audit_B/`, `code_blind_A/`. **Code:** `code_audit_A/` (own code).

STATUS: FINISHED, 22 December 2026, 02:45 PT.

## 0. Verdicts

| Claim | Verdict |
|---|---|
| Lemmas 1.1–1.3, 1.5 | VALID (re-derived) |
| Lemma 1.4 (smooth dependence, maximal section for all u with x ≥ 1/8) | VALID |
| Lemmas 2.1–2.3, condition (C) | VALID |
| Lemmas 3.1, 3.2 (reduction to the functional equation, identities at x = 1) | VALID; also checked numerically to 10 digits against the derivative of the true maximal section function |
| Proposition 4.1 (functional equation, tame estimate, flatness) | VALID |
| Lemma 5.1, formulas (5.1)–(5.3) | VALID; re-derived; σ₃ = 184/25575 and the formula for d = 5,…,59 confirmed in exact arithmetic |
| Proposition 5.2 (the body K₁, condition (A4)) | VALID; (A4) also checked numerically |
| Section 6 (Nash–Moser, non-congruence), **Theorem 1**, Corollary | **VALID** |
| **Theorem 2** (zero divisors of B) | **VALID**; confirmed numerically |
| Novelty | NEW AS FAR AS WE CAN TELL (Section 9; the sentence in the workshop report refers to the known even-dimensional results) |

No mathematical fix is required. Recommended changes of the text and of the sheet are listed in Section 10.

---

## 1. Section 1 of the text (point 1 of the task)

* **1.1–1.3.** Re-derived. ∇h(v) = Hv + H'(e − yv) gives axial coordinate X = yH + (1−y²)H' and radius √(1−y²)·p; X' = q, p' = −yH'', ((1−y²)p²)' = −2ypq. In Lemma 1.3 the slice at height X is a ball of radius r in e^⊥, the plane meets it at distance |t − sX|/√x from its centre, the volume element is dX/√x; with t = sτ this gives N/x and the exponent (1−d)/2. For d = 3 the closed curve of the section is (a,b) = ((X − st)/√x, ±√(N/x)), and ∮b da is the stated integral; this is a second derivation.
* **Lemma 1.2.** f = p^{d−2}q = Θ − (1−y²)Θ'/((d−1)y) with Θ = p^{d−1}. The operator preserves parity, so the odd part of Θ is invisible to Cauchy's formula. The identity is exact. *Check without surface area measures* (`projections.py`): P_K(u) = ½∫(H² − (dH/dα)²)dα over the shadow, y = √x cos α. For a perturbation with max|ζ| = 2·10⁻² (not a solution for M) the halves y > 0 and y < 0 change by up to 2.5·10⁻⁴, and P_{K₂} − P_{K₁} is 0 or ±2·10⁻¹⁹ at seven directions. For u ⊥ e also M = P and M is unchanged.
* **Lemma 1.4.** (1.2) and (1.4) re-derived. The delicate points:
 (a) *m = ½, m−1 = −½.* N = (y₊ − y)Q₊ with Q₊ > 0 smooth, and y = θy₊ turns ∫₀^{y₊}N^jG into y₊^{j+1}∫₀¹(1−θ)^jQ₊^jG dθ, which is smooth in (x,τ) for every j > −1. So A_H and D_H are smooth up to x = 1 and x = 1/8 for d = 3 and for all d ≥ 5. Differentiation of A_H under the integral is legitimate because N^{m−1} is uniformly integrable (|∂_yN| ≥ ¼ at the ends).
 (b) *x = 1.* The implicit function theorem at y₊ = 1 needs values of H beyond 1; the linear extension provides them, and N_H(x,τ,±1) ≤ 0 with equality only at x = 1 keeps y± ≤ 1. A_H(1,τ) does not depend on τ, and M(u) = A_H(1,·) for u ⊥ e by the mirror symmetry.
 (c) *All u with x ≥ 1/8.* ∂_τA_H = −2mκ(1−x)x^{(1−d)/2}D_H, D_H has one zero, and V^{1/(d−1)} is concave (Brunn–Minkowski), so the critical value is the maximum. Correct.
 (d) *Tameness.* (T1)–(T3) are standard; (T3) (tame dependence of a simple zero) follows from the formula for its derivative and interpolation.
* **Lemma 1.5.** Re-derived: the bracket qδN − ∂_yN δX equals 2xpq[(1−y²)(G−yG') + y(yG + (1−y²)G')] = 2xpqG. *Numerics:* the resulting derivative of the true maximal section function, for random flat ζ-directions, agrees with central differences of M (new maximal plane found each time) to 9 digits.

## 2. Section 2 of the text (point 2)

* **Lemma 2.1.** p_H = −y²(H/y)' gives (2.1) and G_η(±y) = ∓y∫η/((d−1)p(±t)^{d−2}t²)dt, with the signs of the text.
* **Lemma 2.2.** *1/8 ≤ x ≤ x₀:* by (C) and monotonicity the interval of integration for K₀ lies in [−y₀,y₀], where H_ζ = H₁; by Lemma 1.4(ii) for H_ζ it is the whole interval for H_ζ too; so D_{H_ζ}(x,τ₀(x)) = 0, τ_ζ = τ₀, M unchanged. *x < 1/8:* the normals at the boundary of the maximal section satisfy |⟨v,e⟩| ≤ |⟨v,u⟩| + √x < ½ < y₀, so both bodies have the same boundary near this section, the two section functions coincide near t, and a local maximum of a function with concave (d−1)-th root is global. Both arguments are exact, not perturbative. Correct.
* So M_{K_ζ} = M_{K₁} on the sphere is equivalent to one scalar equation on [x₀,1], and 𝓜(ζ) is exactly flat at x₀ and exactly 0 at x = 1 (there by Lemma 1.2). The target space 𝓕 is the right one. *An approximate identity here would have destroyed the argument; I looked for one and found none.*

## 3. Section 3 of the text (point 3)

I re-derived the linearization in my own order. For y > 0: G_η = −y∫_{y₀}^y…, and exchanging the integrals gives −Γ(m+1)^{−1}∫k₊(x,t)(y₊−t)^mη(t)dt; for y < 0 the sign is +. With E = I^{m+1}η and Lemma 3.1 this is (3.4), and (3.3) follows after division by −k₊. Lemma 3.1: writing k(λ,Y−u) = Σκ_ju^j, the kernel is ϰ̂(u) = Σ_{j≥0}κ_{j+1}Γ(j+α+1)/(Γ(j+1)Γ(α))·u^j, which agrees with the formula of the text and gives ϰ(Y,Y) = −α∂_tk.

*Kernel identities at x = 1.* For u ⊥ e the section is the projection, so A_{H_ζ}(1,·) does not depend on ζ at all; its derivative vanishes for every η ∈ 𝓔 and every y₀ ∈ (½,1). Testing with E supported inside (y₀,1) gives (L₁+L₂)(1,t) = 0, then ν(1) = 1. Exact.

*Flat contact at y₀.* For x ≤ x₀ all objects are those of ζ = 0, and they are smooth functions of x on [1/8,1]; so T_ζ and T₀ have the same Taylor series at y₀, in particular T_ζ(y₀) = y₀ and T_ζ'(y₀) = 1 **for every ζ**, and ν_ζ(y₀) = ν₀(y₀). This is what makes the class 𝔓_δ of Proposition 4.1 stable under the nonlinear iteration. Correct.

*Numerics* (`functional_eq.py check`): T, ν, L₁, L₂ computed from (3.1)–(3.2) for a body with ε = 0.02: at z = 1, ν − 1 = −2·10⁻¹⁸ and max|L₁+L₂| = 10⁻¹⁴ (max|L₁| = 9.2). For a random flat direction the right side of (3.4), times 2mκ = 2, agrees with Lemma 2.3 at six values of z with relative errors at most 4·10⁻¹¹. So signs, constants and Volterra kernels in (3.3) are right.

## 4. Proposition 4.1 (point 4)

Checked line by line.
* *Step 0.* T − T₀ = (z−y₀)²(1−z)g with ‖g‖₀ ≤ C‖T−T₀‖_{C³}, because T(y₀), T'(y₀), T(1) are fixed. (4.2) is uniform. In (4.3) L = L₁+L₂ for t < z, which is O(1−z) by (A3), and L = L₁ on an interval of length T(z)−z = O(1−z). So Q is continuous up to z = 1 with Q(1) = T'(1)^{1/2} < 1.
* *Step 1.* With E = c + g the constant c drops out at z = 1 because ν(1) = 1, (L₁+L₂)(1,·) = 0 and f(1) = 0. The map is a contraction in the norm sup|g|(1−z)^{−1/2}. The exponent ½ only has to be positive.
* *Steps 2–3.* w_k = (T')^k/ν is < 1 at y₀ (as T'(y₀) = 1 < ν(y₀)) and at 1 for k ≥ 1 (as T'(1) < 1); orbits spend a bounded number of steps elsewhere. So all derivatives converge. For k = 0, where w₀(1) = 1, the products are bounded because Σ|ν(T^iz) − 1| converges geometrically. Correct. This is the point where T'(y₀) = 1 (double zero) is needed: if T'(y₀) were > 1, (T')^k/ν would exceed 1 at y₀ for large k and E would have finite smoothness only.
* *Step 4.* Weights: const·(ν^{-1})^{(i)}E^{(l)}∘T·ΠT^{(i_j)} with i + Σ(i_j − 1) = k − l. By interpolation the coefficient is ≤ C[𝔭]_{k−l+1}, and (l,k−l+1) lies between (k−1,2) and (0,k+1). So ‖E‖_k ≤ C(‖f‖_k + ‖E‖_{k−1} + [𝔭]_{k+1}‖E‖₀ + [𝔭]_k‖f‖₀): the parameters enter with one derivative more than E, linearly in the high norm. Tame.
* *Step 5.* (1 − ν(y₀))E^{(k)}(y₀) = 0 for every k. Correct.

## 5. Lemma 5.1, σ_d, Proposition 5.2 (points 5 and 6)

* **(5.1).** S(x,z) = z(1−x)(τ₁ − A(z)) (recomputed; the terms xa cancel because z² = x), τ₁ = Ā(√x) from the mixed derivative of A, so y± = z ± ε(1−z²)(Ā−A) and T = z − 2ε(1−z²)(A−Ā).
* **(5.2).** At y₊ the bracket xyp + (1−x)(X−τ) is z(1 + ε(a − zA)) (recomputed). The coefficient of a − zA in log k₊ is 2(m−1) + 1 − (d−3) = 0, the coefficient of (1−z²)A' is (m−1) + 1 = m. So ν = 1 − 2ε(1−z²)(mA' + (A−Ā)/z).
* **Signs.** With A = −β, β − β̄ = δ_*: T − z = 2ε(1−z²)δ_* ≥ 0 and ν(y₀) − 1 = 2ε(1−y₀²)·m·β'(at y₀) > 0 iff σ_d > 0. If σ_d were negative, neither the choice a nor −a would work (−a exchanges T with T^{-1} and ν with 1/ν), so the sign is essential.
* **(5.3) exactly** (`exact_and_zero_divisor.py`, rational arithmetic): δ_* = w⁴ − (14/5)w³ + (13/5)w² − (4/5)w, σ₃ = 184/25575 > 0. For d = 3 the profile w(w−1)²(w−θ) has σ > 0 iff θ > 0.6021…, so θ = 4/5 is allowed and θ = 0 is not (−112/5115). The formula for d ≥ 5 is exact for d = 5,…,59; since both sides are rational functions of D of degree below 20, this proves it for all d. Positivity for D = d−1 ≥ 4 is visible from the factors. For d = 4, c_j = 1/(2j+1), so β̄_*' = δ_*/(2w) and σ = 0 for every profile, as the text says.
* **(A4), order of the choices.** c_*, σ_d, C₁, C₂ depend only on d and the profile (C₂ uniformly in s ∈ [½,1], since ℓ is smooth in all parameters at ε = 0). Then ρ₀, then h = 1−y₀, then ε. In (5.7) the term ¼X̂ wins near z = 1, where n, and the right side, tend to 0; n wins near y₀, where X̂ vanishes to second order. I checked (5.6), (5.7) and the passage from (5.7) to Q < 1; the factor 2C₁(1−z) ≤ ¼ is used correctly.
 *Numerically* (`functional_eq.py Q`, profile of the text, ε = 10⁻⁶, L₁+L₂ from the definitions) (1−Q(z))/ε is positive at ten points of I for each h = 0.3, 0.1, 0.03, 0.01, 0.001; its minimum is 1.0·10⁻², 3.0·10⁻³, 8.8·10⁻⁴, 1.5·10⁻⁴, 1.6·10⁻⁶. So (A4) holds with room, and not only for absurdly small h.
* **Exact double zero.** The Jacobian of (X(y₀), X'(y₀)) in (μ,λ) at ε = 0 is triangular with entries ∂_λX = 2(1−y₀²)(1−c₁)y₀² and ∂_μX' = −4(1−y₀²)δ_*''(1)/y₀, both non-zero (δ_*''(1) = 2/5 for d = 3, 2 for d ≥ 5). So the double zero is exact for every small ε. I solved the same two equations numerically at ε = 0.02: T(y₀) − y₀ = 8·10⁻¹⁸, T'(y₀) − 1 = 5·10⁻¹⁴.

## 6. Nash–Moser and the end of the proof (point 7)

I compared the citations with the text of Hamilton's paper: II.1.3.6 (C^∞ of a compact manifold is tame), II.1.3.8 (functions on a manifold with boundary that vanish on the boundary with all derivatives form a tame space; this is the space 𝓔), II.2.2.1–2.2.2 (interpolation), II.2.2.6, II.2.3.3, II.2.3.5 (composition, inversion), II.3.1.1 (continuous and tame families of inverses are smooth tame), III.1.1.1 (inverse function theorem: DP(f)h = k has a unique solution for **all** f in U and all k, and the family of inverses is smooth tame). Numbers and hypotheses are quoted correctly.

* 𝓔 is a tame direct summand of C^∞(torus) by the projection described in the text (subtract the Seeley extension of the left part). 𝓕 is the same type of space with one more linear condition f(1) = 0, split off by a flat function with value 1 at x = 1.
* Φ(ζ) = (𝓜(ζ), (I^{m+1}ζ)(1)) maps the open set U ⊂ 𝓔 into 𝓕 × ℝ, and both spaces are tame; DΦ(ζ) is bijective for every ζ ∈ U by Lemma 3.2 and Proposition 4.1 because 𝔭_ζ ∈ 𝔓_δ. The inverse loses a fixed number of derivatives and is tame; continuity by compactness and uniqueness is correct.
* So Φ^{-1}(0,c) = ζ_c exists for small c, and ζ_c ≠ 0 for c ≠ 0.
* *Non-congruence.* K₂ is not a ball since H₂ = H₁ on [−y₀,y₀]. The two axes must coincide, otherwise K₂ would be invariant under a group that is transitive on spheres about the centroid. Then H₂(y) = H₁(±y) + by; on [−y₀,y₀] the sign + gives b = 0 and ζ_c = 0, the sign − gives a' constant on [0,y₀]. Both are impossible. Reflections and point reflections are included, so the pair is not of the trivial type (K,−K).

## 7. Theorem 2

Re-derived: ∂_ua = sA on C_u, B(a,b)(u) = 4s²∫₀^ϱ(A − Ā(ϱ))b'(y)(ϱ²−y²)^{−1/2}dy, then (7.1) with γ(w₀) = σ₃/(2w₀) > 0. The solution 𝖾g exists because ∫_{w₀}^r𝖾 ≤ Cδ𝖾. Correct. *Numerics* (`exact_and_zero_divisor.py`): for the polynomial of the text and y₀ = 0.7 the operator b' ↦ covariance, on odd b that are flat at |y| = y₀, has one singular value that decreases like 5·10⁻⁶, 3·10⁻⁸, 3·10⁻¹⁰, 3·10⁻¹¹ for 12, 20, 28, 40 unknowns; for the kernel element the covariance is 10⁻¹² to 10⁻¹⁴ of the integral of the absolute value.
No conflict with earlier results of this collection: uniqueness was proved for spherical polynomials and for zonal functions that are analytic away from the axis; b is neither.

## 8. Independent numerical experiment for d = 3 (point 8)

Unlike the constructor's experiment, mine uses the situation of the theorem: an *exact double zero* of T(z) − z and a ζ that is *flat* at y₀. y₀ = 0.7, H₁ = 1 + 0.02a with a of degree 11 (profile found by linear programming, so that the flat factor is exp(−0.081/(y−y₀)) and not exp(−0.006/(y−y₀)); min q = 0.80). ζ = D^{3/2}(E₀P), E₀ the leading exponential, P a polynomial in a logarithmic variable. M_{K₁}, M_{K₂} are computed directly from the geometry (planar area, new maximal plane for each body, no use of Lemma 1.5 or of the functional equation) in 113-bit arithmetic (`quad.cpp`); the linearization is only used to find the Newton steps (`pair.py`, `pair_quad.py`).

* *The kernel exists and is one-dimensional.* For the linearised operator (rows weighted relatively to E₀) the smallest singular value decreases with the number of unknowns, 3·10⁻², 1·10⁻³, 5·10⁻⁵, 2·10⁻⁶, 2·10⁻⁷, 3·10⁻⁸ for 12, 18, 24, 30, 36, 42 unknowns, while the ratio of the second smallest to the smallest grows from 8 to 1500.
* *Newton's method* for a solution with max|ζ| = 10⁻⁸ (E(1) = 1.6·10⁻¹⁰). Largest |M_{K₂} − M_{K₁}| at the collocation directions:

| basis functions | kernel element alone | Newton step 1 | 2 | 3 |
|---|---|---|---|---|
| 42 | 5.96·10⁻¹⁸ | 2.8·10⁻²¹ | | |
| 56 | 5.96·10⁻¹⁸ | 1.9·10⁻²¹ | 1.1·10⁻²¹ | 8.5·10⁻²² |

* *At 14 other directions* with x between x₀ and 1 (56 functions) |M_{K₂} − M_{K₁}| ≤ 7.3·10⁻²², and exactly 0 at x = 1. For comparison: the cap y > 0 alone changes M by up to 3.5·10⁻¹⁰, and the same ζ multiplied by ½ (not a solution) gives up to 1.5·10⁻¹⁸. So the two caps compensate to a relative accuracy of 2·10⁻¹², and the defect is 7000 times smaller than the quadratic term. The remaining defect is a discretisation error: it depends on the number and the scaling of the basis functions (with 44 functions and another weighting 6.9·10⁻²¹).
* *Meaning.* The equation is solvable at second and higher order in the amplitude, with the maximal planes of K₂ and all nonlinear terms included. If the identity were only approximately true, or if there were an obstruction at second order, the defect could not be pushed below 6·10⁻¹⁸. With larger amplitudes (max|ζ| = 10⁻⁵ at this ε) Newton's method does not converge from the kernel element, because the second-order correction is then larger than the kernel element; this is consistent with the theorem, which gives solutions only for small c.

## 9. Literature and novelty (point 9 and the coordinator's note)

* *Does it answer the source?* Yes. Bonnesen's question in [NRZ13] and Problem 2 of [ANRY23]: two convex bodies in ℝ³ with M_{K₁} ≡ M_{K₂}, P_{K₁} ≡ P_{K₂} that are not congruent. Isometries include reflections, so the statement is stronger than "rigid motion". It also covers "even in a small neighborhood of the unit ball".
* *The sentence of the workshop report 26w5574 (Banff, April 26 – May 1, 2026).* The overview lists "the Klee and Bonnesen problems" among problems resolved with the help of harmonic analysis. The report has 18 talks and 20 references; none of them concerns maximal sections, and Bonnesen is not mentioned again. Three of the five organizers are authors of the papers that solved Klee's problems and the even-dimensional Bonnesen problem ([GRYZ12], [NRZ13], [NRZ14]), and their survey [ANRY23] uses the same words ("an old question of Bonnesen and Klee in even dimensions"). Decisive: R. J. Gardner's update of 14 September 2026, *after* the workshop, puts Problem 8.9(i) (Bonnesen's uniqueness question) and 8.8 (Klee's questions) in the list "Solved", while its report on 8.9 says that [NRZ13] gives "a strong negative answer to part (i) of this problem when n ≥ 4 is even" and that parts (ii) and (iii) appear to be open. So "solved" is the customary way to refer to the even-dimensional counterexamples. **I found no solution in odd dimensions, and no solution of the version with constant M and P.** N109 (odd d) is not a literature solution.
* *Other searches.* arXiv: Bonnesen/sections, maximal sections, inner section function, brightness function, non-uniqueness/convex bodies, sections and projections, bodies of revolution; all papers since mid-2022 by the authors of the source papers; the October 2026 preprint arXiv:2610.10229 on section functions (does not mention Bonnesen's question). Three web searches. Nothing.
* **Novelty verdict:** Theorem 1 for odd d and Theorem 2 are NEW AS FAR AS WE CAN TELL. For even d ≥ 6 Theorem 1 is weaker than [NRZ13] (which also has equal central sections). The method (normal latitudes at the two ends of the maximal section, functional equation with a parabolic fixed point, Nash–Moser) is new for this problem as far as I can tell.

## 10. Recommended changes (none is mathematical)

* **R1.** Section 10 of the text and the sheet: replace "we read this as a reference to [NRZ13], [NRZ14]" by the evidence of Section 9 (Gardner's list "Solved: … 8.8, 8.9(i)" together with the detailed report "n ≥ 4 even").
* **R2.** Sheet: say explicitly that for even d the result (with central sections in addition) is due to Nazarov–Ryabogin–Zvavitch, so that the new cases are odd d.
* **R3.** Sheet N109: the items "Literature status: STILL OPEN", "Best known now: … nothing is known in odd d ≥ 3", "Still open: the uniqueness question itself …", "The smallest missing step: B has no zero divisors …" become false. Items (i)–(iii) of "Our progress" stay true; (i) should say that it fails for smooth functions (Theorem 2).
* **R4.** The earlier paper `paper/bonnesen-klee-uniqueness/` states Lemma U and Lemma U_m as open and discusses their consequences. Lemma U is false by Theorem 2 (also with one polynomial factor), so Proposition "formal uniqueness", case (b), has a false hypothesis. The paper needs a note or a new version.

**Accepted wording for the sheet:** the theorem and the text of Section 12 of the report, with R2, and with "Our progress" changed according to the outcome of the audits. "C^∞", "bodies of revolution" and "up to isometries" must stay. Not to be claimed: equal central sections for odd d, real-analytic K₂, explicit bodies, N110.
