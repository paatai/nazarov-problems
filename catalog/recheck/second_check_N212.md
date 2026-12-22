Curated by Paata Ivanisvili

# Second check: N212 (Weissler's conjecture on the Hamming cube, p < q)

Independent second check of the literature solution, done Dec 21, 2026 (evening, Pacific time), read-only for git. Papers, TeX sources and scripts were kept in `/tmp`. The verdict was written before the first check (`sweep2_G.md`) and the openness files were read; the comparison is in Section 7.

**Disclosure.** P. Ivanisvili, the curator of this project, is a co-author of the paper checked here (and of the source of the question). For this reason nothing was taken from the authors: every identity was recomputed by hand and tested independently at 40 digits, the ranges quoted from older literature were proved again (Section 5), and I looked for a counterexample directly.

## 1. Verdict

**N212: SOLVED** (unrefereed preprint; complete proof verified line by line). For 1 ≤ p ≤ q < ∞ and z ∈ ℂ, T_z is bounded from L^p to L^q of {−1,1}ⁿ uniformly in n if and only if |p−2−z²(q−2)| ≤ p−q|z|², and then it is a contraction. The new ranges 2 < p < q < 3 and 3/2 < p < q < 2 are proved, together with all of 2 < p ≤ q < ∞ and 1 < p ≤ q < 2. No gap was found and no correction is needed. The paper contains no computer-assisted step.

## 2. Source

- Yi C. Huang, P. Ivanisvili, *The missing two-point inequality in Weissler's conjecture*, arXiv:2607.19769, v1 Jul 22, 2026, v2 Sep 18, 2026 (arXiv dates). TeX sources of both versions read. Preprint, unrefereed, no journal reference (Dec 21, 2026). Automated assistance disclosed by the authors.
- v1 proved p < q only and used the diagonal theorem of Ivanisvili–Nazarov as an input. v2, checked here, lets the exponent move in both directions along the flow; it is self-contained and contains p = q.

## 3. Match with the sheet

**Quoted (v2).** With Ω_{p,q} := {z ∈ ℂ : |p−2−z²(q−2)| ≤ p−q|z|²}:

> **Theorem 1.1.** Let 2 < p ≤ q < ∞ and let z ∈ Ω_{p,q}. Then ((|a+zb|^q+|a−zb|^q)/2)^{1/q} ≤ ((|a+b|^p+|a−b|^p)/2)^{1/p} holds for every a, b ∈ ℂ.

Step 5 of the paper (duality) gives the same for 1 < p ≤ q < 2. The condition is (1.2) of the sheet and the inequality is (1.3), with complex a, b and constant 1.

| Part of the conjecture | Where it is proved | Checked |
| --- | --- | --- |
| Reduction of the cube to two points; "finite implies contractive" | Ivanisvili–Nazarov, Lemma 2.1 (tensor powers; Minkowski, uses p ≤ q) | yes |
| Necessity of (1.2) | second order expansion at w = 0, Ivanisvili–Nazarov, Section 2.2 | yes, recomputed; also numerically: z = 1.001·(boundary point) violates (1.3) in 300 of 300 random cases |
| p = 1 | trivial (5.1 below) | yes |
| 1 < p ≤ 2 ≤ q < ∞ | Weissler 1979 (Theorem 2′, by his Proposition 5); short proof in 5.2 below | yes, proved again |
| 2 < p ≤ q < ∞ | **Theorem 1.1** | yes |
| 1 < p ≤ q < 2 | **Step 5** | yes |

These ranges exhaust 1 ≤ p ≤ q < ∞, so nothing of N212 stays open. I opened Weissler's 1979 paper (text version): his Theorem 2′ has the same condition, formula (1.7), and excludes exactly 2 < p ≤ q < 3 and 3/2 < p ≤ q < 2. Because of 5.1 and 5.2 the conclusion does not even depend on it.

## 4. The proof, item by item

Notation: D_s = diag(s−1,1), M_z = multiplication by z on ℝ², P = p−1, Q = q−1, τ_R = ½ log R, H_s(w) = log of the L^s norm of 1+wx on the two-point space.

| Item | Verdict | What was checked |
| --- | --- | --- |
| Lemma 2.1: z ∈ Ω_{p,q} ⇔ M_zᵀD_qM_z ⪯ D_p | VALID | H = D_p−M_zᵀD_qM_z multiplied out; tr H = p−q\|z\|², (H₁₁−H₂₂)+2iH₁₂ = p−2−(q−2)z̄²; H ⪰ 0 iff the trace is at least the modulus |
| det H = P−Aρ²+Qρ⁴, A = (PQ+1)sin²θ+(P+Q)cos²θ | VALID | expanded; A/(2√(PQ)) = ch τ_P ch τ_Q − sh τ_P sh τ_Q cos 2θ checked at θ = 0, π/2 (both sides are affine in cos 2θ) |
| Lemma 2.2: one boundary point per direction, smaller root | VALID | D_p−ρ²B_θ is strictly decreasing in ρ²; A ≥ 2√(PQ), equality only for P = Q, sin θ = 0 |
| X_s(c,β,κ) and the first order expansion | VALID | −(AᵀD_s+D_sA+diag(κ,0)) = X_s multiplied out |
| H_s ∈ C¹ in (s,w), also at w = ±1 | VALID | \|u\|^s is C¹ in (s,u) for s > 1 |
| Lemma 2.5: L(x) = x tanh x − log cosh x satisfies L ≤ 1−sech x, 2L cosh x ≥ x², 2L ≥ tanh²x | VALID | the three derivatives recomputed; cosh x−1 = sinh x tanh(x/2) |
| Lemma 2.6 (a): 1−ch(rx)/ch x ≥ (1−r²)L(x) | VALID | ch(rx) ≤ 1+r²(ch x−1) from the power series |
| Lemma 2.6 (b): 2r²L(x)ch(rx)ch x ≥ sh²(rx) | VALID | h(y) = sh²y/(y²ch y): h′/h = N(y)/(y sh y ch y), N = y(2+sh²y)−2 sh y ch y, N′ = y sh y ch y(2−3 tanh y/y), so h decreases and then increases, and its maximum on [0,x] is at an end point; the end point bounds are Lemma 2.5 |
| Strip formulas, w = tanh(a+iϑ): H_s = s⁻¹log ch(sa) − log\|ch(a+iϑ)\|; w̄G_s = ½(1−ch((s−2)a+2iϑ)/ch(sa)); E, R, I | VALID | derived again (with ∂a/∂w̄ = 1/(2(1−w̄²))); against numerical derivatives of H_s: error < 10⁻⁴⁰ for 400 random (s,w) |
| det K_s = ((1−r)²/(64r²))·𝒬(γ), 𝒬(γ) = 4r²L(1−(1−r²)L−Cγ)−S²(1−γ²), r = (s−2)/s, γ = cos 2ϑ | VALID | recomputed; error < 10⁻⁴⁰ |
| **Lemma 2.4**: K_s(w) ⪰ 0 | VALID | the vertex γ_* = 2r²L ch(rx)ch x/sh²(rx) is ≥ 1 by 2.6 (b), so 𝒬 ≥ 𝒬(1) = 4r²L(1−C−(1−r²)L) ≥ 0 by 2.6 (a); K₁₁ > 0 for a ≠ 0; a = 0: K = diag(0, (1−γ)/4); w = ±1 by continuity |
| **Theorem 2.3**: derivative = −tr(K_sX_s) ≤ 0 | VALID | derivative = κE − (c/2)R + βI, using D_{δw}H = Re(G_s·conj(δw)); equals −tr(KX); error < 10⁻⁴⁰ numerically |
| **Proposition 2.7**: z_σ(m) covers the boundary in the first quadrant | VALID | ch τ_R = B ch χ_R, sh τ_R cos φ_R = m ch χ_R, sh τ_R sin φ_R = sh χ_R give Qy+P/y = A(θ_σ); smaller root since y ≤ √(P/Q); angles run through [0,φ_Q/2] and [φ_Q/2,π/2] by continuity |
| The flow: τ = arcosh(B ch t), R = e^{2τ}, s = R+1, μ | VALID | τ′ = v, κ = 2Rv, c = 1+v, β = m/(2 sh²τ), (s−2)β = √R m/sh τ, det X = R(1−v²)−Rm²/sh²τ = 0, \|v\| < 1; end points R = P, Q and μ = 1, z_σ(m); s > 2 throughout (R > 1). Tested on 300 random parameter sets, error < 10⁻³⁷ |
| Step 4: integration; a = 0; m → 0; symmetries z → −z, z̄; interior | VALID | T_{−z}f(x) = T_zf(−x); \|a+z̄b\| = \|ā+z b̄\|; for 0 < r < 1, T_r averages f(x) and f(−x), so it contracts L^q |
| **Theorem 1.1** | VALID | |
| **Step 5**: duality | VALID | z ∈ Ω_{p,q} ⇔ ‖D_q^{1/2}M_zD_p^{−1/2}‖ ≤ 1 ⇔ z̄ ∈ Ω_{q′,p′}, since D_{s′} = D_s^{−1}; T_z* = T_{z̄} |

The step that carries the proof is Lemma 2.4. It says that the first order (quadratic) condition X ⪰ 0 controls the full nonlinear norm. I see no hidden assumption in it. The same computation gives K_s ⪰ 0 also for 1 < s < 2 (only |r| enters, and the numerical test covers this range), which agrees with the duality step.

## 5. The remaining ranges, proved here so that the record is complete

**5.1 p = 1.** H₁₁ = −(q−1)x²−y² ≥ 0 forces z = 0 if q > 1, and z ∈ [−1,1] if q = 1. In both cases T_z is a contraction by Jensen's inequality.

**5.2 1 < p ≤ 2 ≤ q < ∞** (the idea of Beckner's Lemma 1; Weissler's own proof is his Proposition 5). Let w = u+iv and let E be the mean over ε = ±1; then |1+εw|² = (1+εu)²+v². Minkowski's inequality in L^{q/2}, its reverse for nonnegative functions in L^{p/2}, and the real two-point inequality (Bonami) give

(E|1+εω|^q)^{2/q} ≤ 1+(q−1)(Re ω)²+(Im ω)² for all ω ∈ ℂ, and (E|1+εw|^p)^{2/p} ≥ 1+(p−1)u²+v².

Take ω = zw. By Lemma 2.1, (q−1)(Re zw)²+(Im zw)² ≤ (p−1)u²+v², and (1.3) follows. The real inequality for 1 < p ≤ 2 and |u| ≤ 1: E|1+εu|^p ≥ 1+(p(p−1)/2)u² ≥ (1+(p−1)u²)^{p/2}, since all binomial coefficients C(p,2k) are ≥ 0 and by Bernoulli's inequality; |u| > 1 follows from the homogeneity u → 1/u; q ≥ 2 follows by duality.

## 6. Attempts to refute; provenance and reception

- *Direct minimization* of log‖1+wx‖_p − log‖1+zwx‖_q over w ∈ ℂ (grid 10⁻² ≤ |w| ≤ 10² and local descent) for 9000 random triples (p, q, z), z on the boundary of Ω_{p,q}: 2 < p ≤ q < 3; p = q; large q; 1 < p ≤ q < 2; p ≤ 2 ≤ q; p, q very close to 2. The minimum is 0 up to rounding (worst −10⁻¹⁵) and occurs only as w → 0 or for the identity.
- *Dense check* of Lemma 2.6 and of 𝒬 ≥ 0 at 50 digits for 10⁻⁴ ≤ x ≤ 10², r from 10⁻⁴ to 1−10⁻⁴: always positive.
- *Limiting cases.* m → 0 gives z = √((p−1)/(q−1)) (Bonami–Beckner) and z = i/√(q−1); p = q gives the lens of Ivanisvili–Nazarov. Weissler's remark after his Proposition 8 that a monotonicity in the angle (his Proposition 7) fails for every 2 < q < 3 is not contradicted: the flow changes the exponent and the multiplier together and does not compare the two sides angle by angle.
- *Objections.* A machine review of v1, found online, claims wrong conjugations in G_s, w̄G_s and T_z*. The TeX sources of v1 and of v2 contain the conjugation bars, and the formulas are correct (table above), so the objection is unfounded. No other objection, no withdrawal, no erratum was found (searches of Dec 21, 2026).
- *Later work.* D. Wu, arXiv:2611.00835, describes the paper as giving "a proof by the flow method for 2<p≤q<∞, and obtained 1<p≤q<2 by duality". D. Wu, arXiv:2612.29479, announces another proof for all indices by a different method; I read only its introduction and its proof for p ≤ 2 ≤ q, so I do not count it as evidence. No formalization was found.

## 7. Comparison with the first check

First check: `sweep2_G.md`, block N212 (proposal SOLVED). Read after the text above was written.

- *Verdict:* the same. The list of formulas checked there (matrix form, strip formula, determinant with vertex ≥ 1, the two hyperbolic inequalities, flow with det X = 0, coverage of the boundary, interior, duality) agrees with Section 4; no formula differs. Its numerical scan for 2 < p ≤ q < 3 also found no violation.
- *Where this check goes further:* the ranges p = 1 and p ≤ 2 ≤ q are proved here instead of quoted, Weissler's Theorem 2′ was opened and its condition and exclusions compared, necessity and tensorization were recomputed, the identities were tested at 40 digits, and the online objection to v1 is answered.
- *Conflict of interest:* the first check asked that the second check be done by somebody other than the curator. This was the case, and no information from the authors was used beyond the public paper.

## 8. Proposed text for the sheet

*Literature status: SOLVED (preprint, checked twice in this project; the curator is a co-author).* Huang and Ivanisvili [HI, Theorem 1.1 and Step 5] prove (1.3) for all 2 < p ≤ q < ∞ and, by duality, for all 1 < p ≤ q < 2 under condition (1.2). With the case p ≤ 2 ≤ q (Weissler 1979) and the trivial case p = 1 this is the full conjecture. Proof: (1.2) means M_zᵀD_qM_z ⪯ D_p with D_s = diag(s−1,1). Each boundary point z is the end of an explicit path (s(t), μ(t)) from (p,1) to (q,z) along which log‖1+μ(t)wx‖_{s(t)} is nonincreasing for every w, because its derivative is −tr(KX) with two positive semidefinite 2×2 matrices. The proof is short and uses no computer; the preprint is unrefereed; automated assistance disclosed by the authors. Two independent checks found it complete (`catalog/recheck/second_check_N212.md`).

- [HI] Yi C. Huang, P. Ivanisvili, *The missing two-point inequality in Weissler's conjecture*, arXiv:2607.19769v2 (2026), unrefereed.
- [W79] F. B. Weissler, *Two-point inequalities, the Hermite semigroup, and the Gauss–Weierstrass semigroup*, J. Funct. Anal. 32 (1979), 102–121.
