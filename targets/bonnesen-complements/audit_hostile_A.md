Curated by Paata Ivanisvili

# N109, complements: hostile audit A

**Object:** `targets/bonnesen-complements/constructor_A.md`, md5 cd422922d22f4d7330a6902b01553231.
**Time:** started 22 December 2026, 02:46 PT; first complete version 03:25 PT; second reading and final version 03:28 PT. No `blind_*` file of this target was opened. **Code:** `code_audit_A/`.
[CSP] = `targets/constant-sections-projections/constructor_A.md`. I read its statements, Section 1, and Sections 2, 5, 6, because Theorem 2 here quotes Section 6. Its Theorem 1 has been recorded as verified (two hostile audits, blind reconstruction; its `AUDIT.md`, 02:53 PT), so the word "conditional" can go.

## 1. Verdicts

| Claim | Verdict | Depends on |
|---|---|---|
| Theorem 1 (all k, 1 ≤ k ≤ d−1) | **VALID** | k = 1: elementary; odd k ≥ 3: [NRZ13, Theorem 2] alone; even k: [CSP, Theorem 1] |
| Theorem 2 (families near the ball, d ≠ 4) | **VALID**; already on the sheet ("no two of them congruent") | [CSP, Section 6] |
| Theorem 3 (equality to infinite order at the equator; real-analytic bodies) | **VALID** | nothing |
| Remark after Theorem 3 (one body of revolution, both boundaries real-analytic) | **VALID** | Theorem D of `paper/bonnesen-klee-uniqueness` |
| Lemma 4.1, Theorem 4 | **VALID** | nothing |
| Corollary of Theorem 4 | **VALID as stated**; it is misquoted in the summary and in the sheet text (F1) | Theorem 4 |

No gap in any proof. The fixes concern sentences outside the proofs.

## 2. Fixes

**F1 (required, overstatement).** The Corollary of Theorem 4 gives equality *to infinite order in ε*. Three places say more: the status paragraph ("in particular none in smooth one-parameter families that start at the ball"), `MAIN_READY.txt`, claim 4, and the proposed sheet text, (c) ("In particular there are no non-trivial pairs in smooth one-parameter families through the ball"). This does not follow. If a(ε,·) is flat at ε = 0 and not zero, for instance of the size of e^{−1/ε²} with frequency e^{1/ε} in y, then ‖a‖_k/‖a‖₀ is unbounded and Theorem 4 says nothing.
*Replace by:* "In a one-parameter family of such pairs that is smooth in (ε,y) and starts at the ball, K₂(ε) agrees with K₁(ε) or with −K₁(ε) to infinite order at ε = 0; if the family is real-analytic in ε, then K₂(ε) = ±K₁(ε), with one sign, for all small ε."

**F2 (required for the sheet).** In (c) "close to the ball" needs its quantifiers: for every sequence (C_k) there is a neighbourhood of the ball (in C^{r₁}, r₁ = r₁(d)) that depends on (C_k).

**F3 (required, credit).** The ledger makes k ≥ 4 conditional on [CSP]. For odd k ≥ 3 the bodies of revolution of [NRZ13, Theorem 2] in ℝ^{k+1} (k+1 even) suffice. So exactly the even k use [CSP], and for odd k the statement is the theorem of Nazarov, Ryabogin and Zvavitch plus the elementary reduction. "Essentially different" is not defined in [NRZ13]; I checked that their f_+ and f_− are not congruent (f_+ ≠ f_−, and f_+(ξ) = f_−(−ξ) fails on the cap). The sheet should also say that the pair depends on k.

**F4 (recommended).** Two sentences are not proved: Section 0, "by Theorem 4 the same class of pairs cannot have equal central sections", and Section 5, "The method of [CSP] cannot give one: …". Theorem 4 needs closeness to the ball that depends on (C_k), and [CSP] gives no bounds that are uniform in its ε. For the pairs of [CSP] themselves the statement is true, by the simple argument in R1 below. Replace the two sentences by R1 or delete them.

**F5 (minor).** Lemma 4.1: if f(0) ≠ 0, the set in the definition of y_f is empty. Put y_f = sup{y ∈ [0,1] : f = 0 on [0,y)}. Theorem 3, "the smoothness class is sharp": say "C^∞ cannot be replaced by real-analytic".

**Remarks (mine, optional; one check only).**
*R1. The pairs of [CSP] have different central sections.* Let H₁ = 1+εa be as in [CSP, Proposition 5.2]. As ε → 0, a′(y) → −β_*(y²/y₀²), and β_*(1) = −3488/25575 for d = 3, β_*(1) = 3D(D+2)(D³+8D²+22D+45)/[(D−1)(D+3)(D+7)(D²+6D+15)(D²+7D+15)] > 0 for d ≥ 5, D = d−1. So for y₀ close to 1 (which [CSP] allows) and small ε, a′ has no zero on [y₀,1]. For t ∈ [y₀,1) let n_+(t), −n_−(t) be the latitudes of the outer normals of K₁ at the boundary points in the directions of latitude t and −t. Then n_+(t)−n_−(t) = −2ε(1−t²)(a′(t)+O(ε)) ≠ 0. Let ζ ≢ 0 and y₁ = sup{y : ζ = 0 on [y₀,y]} < 1. Say n_+ < n_− (the other case is symmetric), and let n_−(t₁) = y₁. For t slightly larger than t₁ we have n_+(t) < y₁ < n_−(t). In the directions of latitude t both bodies have the same boundary point, because H_ζ = H₁ on [−y₁,y₁]. If the central sections agree, then the even parts of ρ^{d−1} agree (injectivity of the spherical Radon transform), so the bodies also have the same boundary points in the directions of latitude −t. Hence H_ζ = H₁ on an interval (−y₁−η,−y₁), so ζ = 0 on (y₁,y₁+η), a contradiction. The same argument with K(c) in place of K₁ shows that any two members of the family have different central sections. (`central_sections_of_pairs.py`)
*R2. d = 4 in Theorem 2.* The exclusion is right for the method of [CSP]. In ℝ⁴ the construction of [NRZ13] gives a large family too, but not a curve. Take the meridian f = f_o+Σσ_n(φ_n(ξ)−φ_n(−ξ))+ψ(ξ) with infinitely many bumps φ_n with disjoint supports in (0,1), Σφ_n smooth and small, a cap ψ outside, and signs σ_n = ±1. A change of signs is a rearrangement, so f keeps its distribution function, and M depends only on that ([NRZ13, Theorem 3]). The unordered pairs {h(u),h(−u)} and {ρ(u),ρ(−u)} do not change either, so P and A stay the same. Different sign sequences give non-congruent bodies. So in every C^∞ neighbourhood of the ball of ℝ⁴ there are uncountably many pairwise non-congruent bodies with the same A, M and P.
*R3.* The conclusion K₂ = σK₁+be of Theorem 3 holds, with the same proof, if H₁, H₂ belong to a quasi-analytic Denjoy–Carleman class on every compact subinterval of (−1,1): the difference H₂(y)−H₁(σy)−by lies in the class and is flat at 0.

## 3. Theorem 1 and Theorem 2, line by line

* k = 1. The largest chord length in the direction v is ρ_{K−K}(v), the width is h_{K−K}(v). A non-spherical body of constant width 2 and the unit ball have K−K = 2B. ✓
* k ≥ 2. F ⊃ H, F ∋ e, dim F = k+1 exists for every H (F = H+ℝe if e ∉ H, any F ⊃ H if e ∈ H). For w ∈ F, z ⊥ F, w+z ∈ K we have ⟨w+z,e⟩ = ⟨w,e⟩ and |w_⊥|²+|z|² ≤ r², so K|F = K∩F, K|H = (K∩F)|H, and K∩(H+x_F+z) ⊂ z+((K∩F)∩(H+x_F)). So the maximum over all translates is attained in F, where H is a hyperplane. No position of H is special. ✓ K∩F has the meridian of K, and k+1 ≥ 3, so it is a body of revolution in the sense of [CSP], [NRZ13]. ✓
* Non-congruence. A body of revolution that is not a ball has only one axis (for d ≥ 3 the stabilizers of two different axes through the centroid generate a group that is transitive on spheres). So an isometry between the rotated bodies is an isometry of the meridians and gives an isometry of K₁′, K₂′. If one of the bodies is a ball, the other is not. ✓
* Test by brute force (`reduction_k.py`): one asymmetric body in ℝ⁴, ℝ⁵, ℝ⁶; k = 2, 3, 4; random H, H ∋ e, H ⊥ e. The volume of the section was maximized over all translations x ∈ H^⊥ (up to 3 parameters) with sections computed from the radial function in H+x. It agrees with the hyperplane function in ℝ^{k+1} to 2·10⁻¹⁴ (k = 2), 2·10⁻⁸ (k = 3) and 2·10⁻⁶ (k = 4, coarse quadrature on S³). The projections agree to 10⁻¹⁰ (`projection_k.py`; k = 2, 3; d = 4, 5, 6). `nrz_pair_k3.py`: for a pair of [NRZ13] with d′ = 4, M₃ agrees to 10⁻¹⁵, while M₂ and M₄ differ by 10⁻⁷: one pair does not serve all k.
* Theorem 2: the argument with H^{(c′)}(y) = H^{(c)}(±y)+ty on [−y₀,y₀] is correct; the numbers c = (I^{m+1}ζ_c)(1) separate the functions. ✓

## 4. Theorem 3, line by line

* (1.1), (1.2): derived again by hand. N_y = −2xypq+2(1−x)(τ−X)q, the bracket is 2xpqG. (1.2) is used for small x, outside the range x ≥ 1/8 of [CSP, Lemma 1.5]; the computation needs only simple zeros of N, which hold in the variables of Step 1. ✓
* (1.3): the cosine transform is injective on even continuous functions, so f₁−f₂ is odd; the operator Θ ↦ Θ−(1−y²)Θ′/((d−1)y) preserves parity (Θ′(0) = 0); the homogeneous solutions are C(1−y²)^{−(d−1)/2}. ✓ (1.4): ∂_Pg > 0 on the convex set P > 0, w ≥ 0; Γ is smooth and even; for the ball Γ = (d−2)/2. ✓
* Step 0: after a translation H_i′(0) = 0, so i, j ≥ 1. If a or b is flat, (1−2n)c_{2n} = 0 gives e₁−e₂ flat. Otherwise e₁−e₂ = O(y^{2i+2j+2}). ✓
* Step 1: the powers of r cancel (1−d+2m+1 = 0). With H = e+λr^{1−2i}a+μr^{1−2j}b the functions p(rt), Z are smooth and even in r; at r = 0, Ñ = R²−(ς−Z)² and the integral is constant. ✓ For the actual bodies the positivity set of Ñ is an interval, because the section is convex; so the local integral is the volume. ✓
* Step 2: the terms with Z₂ cancel after integration by parts. With t = v−ξ/Q+ξξ′/Q²+O(3): −RQt² contributes −(R/Q)(ξ²+2vξξ′), −4Rη(t) contributes +(2R/Q)vξξ′ (from η′ = tξ′/2), and 2vξ−4η = 2ω, ω′ = ξ. So (3.2) is right. ✓ (The term ∫(R²−Y²)^{m−1}ω(Y/Q)dY vanishes by parity; the text does not say it.)
* Step 3: the maximum at ς = ⟨ξ⟩ gives −(R/Q)W₀·Var(ξ); (3.3) follows; the covariance of two strictly increasing functions of |t| is positive. ✓
* Step 4: t → −t gives the symmetry (ς,λ,μ) → −(ς,λ,μ), so the difference is odd in λ and in μ, and equals 2λμ(∂_λ∂_μ𝔪(0)+o(1)). ✓
* Step 5: λ = ±r^{2i−1}/2, μ = r^{2j−1}/2 tend to 0. The even part G = e₁−e contributes O(r^{2i+2j+2}). A critical point with positive volume is the global maximum (Brunn–Minkowski). ✓
* Step 6: real-analytic boundary with positive curvature gives real-analytic h_K, so H_i is real-analytic on (−1,1). ✓
* Test (`equator_exact.py`, 50 digits): pairs with *exactly* equal projections, that is, e₁ from (1.3) by Newton's method for power series; R ≠ 1, Q ≠ R, a and b not monomials, both signs; d = 3, …, 7, eleven cases (i,j). The quotient (M₁−M₂)/r^{2i+2j}, extrapolated to r = 0, agrees with (3.3) to 10⁻⁸ (nine cases), 5·10⁻⁸ and 9·10⁻⁷. The order of e₁−e₂ is exactly 2i+2j+2. (The test in `code_A/` had e₁ = e₂ and R = 1.) For d = 4 the same numbers come out, to 10⁻⁴⁷, from the closed formula of [NRZ13, Theorem 3], which does not use (1.1) (`equator_d4_closed.py`).
* Consistency: the pairs of [NRZ13] and [CSP] coincide near the equator, as they must.

## 5. Theorem 4, line by line

* (F1): for ϱ > α, Jf(ϱ) = ∫₀^α f(y)(ϱ²−y²)^{m−1}dy is real-analytic; at infinity all moments ∫f y^{2n} vanish because no binomial coefficient of m−1 ∉ ℕ₀ is zero. ✓ (F2): I^mφ = −Γ(m)^{−1}G on (α²,β²), G real-analytic for t > α² and bounded near α² (α > 0), so φ = −Γ(m)^{−1}(d/dt)^nI^{n−m}G is real-analytic for t > α². ✓
* Main argument: (i) uses y_f ≤ y_g; (ii) uses that {f ≠ 0} and {g ≠ 0} would both be open and dense in an interval with Jf = Jg = 0; (iii) uses uniqueness for Abel's equation. For the maximal interval (α,β) ∋ ϱ₀ with Jf = 0, every (β,β+η) meets the open set W_f, on which f = 0; so f is flat at β, and by (F2) f = 0 on (α,β), against (i). ✓ The lemma uses f, g ∈ C^∞ and m−1 ∉ ℤ. It is false for even d (d = 4: two bumps with disjoint supports and mean 0), in agreement with [NRZ13].
* Limits: K₂ → −K₂ exchanges a and b and keeps A, M, P; normalized a_n, b_n are bounded in every C^k; e₁−e₂ = O(α_nβ_n) in C^{r₂}, with one derivative lost in solving g−yg′ = F. ✓ (4.2): S(e₂+o) is even in o, so S(e₂+o₁)−S(e₂+o₂) is a double integral of D²S[o_s,a_n]; the error is o(1)·‖o_s‖‖a_n‖ ≤ o(α_nβ_n), because α_n ≤ β_n. ✓ The neighbourhood in which S is C² may depend on u, x, since the sequence tends to the ball. ✓
* Central sections: ρ = 1+f−|∇f|²/2+…, with the full spherical gradient, |∇f|² = (1−y²)f′². Hence (4.3), by injectivity of the spherical Radon transform. ✓ (4.4) checked by hand and symbolically; solutions Cy(1−y²)^{−d/2}. ✓
* Maximal sections: N for the ball, ∂_τDA₁(x,0)[G] = 2mκx^{(3−d)/2}(1−x)∫(x−y²)₊^{m−1}G′, and the second derivative of a maximum. Subtracting (4.2) for A_H(x,0) and for the maximum leaves J(a*′)·J(b*′) = 0 on (0,1). ✓ Then Lemma 4.1 applies to a*′, b*′, and an odd function with zero derivative is 0. ✓
* Test (`second_order.py`, 45 digits; d = 3, …, 7; x = 0.35, 0.8): S(H₁)−S(H₂) for H₁ = 1+ε(a+b)/2+ε²e, H₂ = 1+ε(b−a)/2, with volumes computed from the geometry, agrees with the second-order formulas for A and for M−A to 10 digits; with e from (4.1) the projections agree up to O(ε⁴).
* Test against known examples: for the pairs of [NRZ13], d = 4, the limits are a* ∝ √(1−y²)(φ(y)−φ(−y)), b* ∝ √(1−y²)(ψ(y)−ψ(−y)). They have disjoint supports, so a*′b*′ = 0, and J(a*′)J(b*′) = a*(ϱ)b*(ϱ) = 0. So the necessary conditions found here hold for the known examples in even dimension.
* Corollary: a non-flat smooth family is ε^μ(a⁰+O(ε)) in C^∞[−1,1]; the bounds hold for ε < ε(k), and the proof of Theorem 4 uses them only for n ≥ n(k). ✓

## 6. Literature and novelty

Read: [NRZ13] (arXiv:1112.3976), Gardner–Ryabogin–Yaskin–Zvavitch (arXiv:1101.3364), Ryabogin–Yaskin (arXiv:1201.0544), the survey of Ryabogin, Yaskin and Zvavitch on uniqueness questions, Section 6 of the survey [ANRY23], Problems 8.8 and 8.9 in Gardner's update of 14 September 2026. Citations of [NRZ13] and [GRYZ12] in OpenAlex; searches in arXiv, on the server Hexagon and on the web (22 December 2026).
* **Known:** k = 1 (classical: both functions depend only on the difference body; [BF87]). k = d−1 for even d [NRZ13]. For central sections and projections alone, all k at the same time: Ryabogin–Yaskin (2013, Theorem 2.4 for sections), who credit Gardner–Volčič (1994) and Goodey–Schneider–Weil (1997) for the construction and for projections (I did not read these two). There the unordered pairs {h(u),h(−u)} and {ρ(u),ρ(−u)} coincide. None of the papers that I read treats maximal k-sections with 1 < k < d−1.
* **Theorem 1:** odd k is a direct consequence of [NRZ13]; even k follows from [CSP] in the same way. New as far as we can tell for even k, 2 ≤ k ≤ d−1; the step from ℝ^{k+1} to ℝ^d is elementary.
* **Theorem 3, Theorem 4, Lemma 4.1:** new as far as we can tell. No uniqueness theorem for analytic bodies from M and P, and no result on the three functions in odd dimension, was found.

## 7. Wording accepted for the sheet

(a) Let d ≥ 3 and 1 ≤ k ≤ d−1. There are non-congruent convex bodies K₁, K₂ ⊂ ℝ^d with max_x vol_k(K₁∩(H+x)) = max_x vol_k(K₂∩(H+x)) and vol_k(K₁|H) = vol_k(K₂|H) for every k-dimensional subspace H. The pair depends on k. For k = 1 take a ball and a body of constant width. For k ≥ 2 rotate the meridians of a pair of bodies of revolution in ℝ^{k+1}: for a body of revolution with axis ℝe the two numbers at H are those of its section by any (k+1)-dimensional subspace that contains H and e. For odd k the examples of [NRZ13] suffice; for even k the theorem above is needed.

(b) **Theorem.** Let d ≥ 3, let K₁, K₂ ⊂ ℝ^d be bodies of revolution about ℝe with C^∞ boundaries of positive curvature, h_{K_i}(v) = H_i(⟨v,e⟩). If P_{K₁} ≡ P_{K₂}, and M_{K₁} = M_{K₂} near e, then for one sign σ and some b ∈ ℝ the function H₂(y)−H₁(σy)−by vanishes to infinite order at y = 0. In particular K₂ = σK₁+be if both boundaries are real-analytic. With (iii) below: if K₁ is a body of revolution, both boundaries are real-analytic with positive curvature, and M_{K₁} ≡ M_{K₂}, P_{K₁} ≡ P_{K₂}, then K₁ and K₂ are congruent. So in the first theorem C^∞ cannot be replaced by real-analytic.

(c) **Theorem.** Let d ≥ 3 be odd, and let C₀, C₁, … be positive numbers. There is a neighbourhood of the unit ball, which depends on these numbers, with the following property. Let K₁, K₂ be bodies of revolution about ℝe in this neighbourhood, with C^∞ support functions H_i(⟨v,e⟩), and let a, b be the difference and the sum of the odd parts of H₁, H₂. If ‖a‖_{C^k} ≤ C_k‖a‖_{C⁰} and ‖b‖_{C^k} ≤ C_k‖b‖_{C⁰} for all k, and A_{K₁} ≡ A_{K₂}, M_{K₁} ≡ M_{K₂}, P_{K₁} ≡ P_{K₂}, then K₂ = K₁ or K₂ = −K₁. Consequently, in a one-parameter family of such pairs that is smooth in the parameter and starts at the ball, K₂ agrees with K₁ or with −K₁ to infinite order. (For even d this is false: [NRZ13].)

Open after this: for odd d, three equal functions in general; pairs with real-analytic boundaries of which neither is a body of revolution.

STATUS: FINAL (22 December 2026, 03:28 PT). All claims VALID. Required: F1, F2, F3 (wording, quantifiers, credit).
