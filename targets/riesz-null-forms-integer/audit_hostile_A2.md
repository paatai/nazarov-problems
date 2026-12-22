Curated by Paata Ivanisvili

# Hostile audit A of `constructor_A2.md` (target `riesz-null-forms-integer`; the three-point method cannot cover all pairs)

VERSION: FINAL, 04:17 PT, 22 December 2026 (first version 03:12 PT). Audited: `constructor_A2.md` (md5 7dfffb7b1eceac96108353e47723d468), `code_A2/certificates_dual.json` (md5 20401bce971a51a179da05790d29e12f), `code_A2/verify_dual.py` (md5 b8a2643716f92cc37bc203e6ced155dc). [A] = `constructor_A.md` of this target (audited in `audit_hostile_A.md`), [I] = `targets/riesz-square-function/constructor_A.md`.
No `blind_*` file of this target was opened. Scripts and outputs of this audit: `code_audit_A/aud4_dual.*`, `aud5_pairing.*`, `aud6_parseval.*`, `aud7_dual_lp.*`.

---

# 0. Verdicts

| Claim | Verdict |
|---|---|
| Lemma 1 (transforms of the test functions) | **VALID** |
| Lemma 2 (pairing), Lemma 3 (Parseval with signs) | **VALID** |
| Theorem 4 (i) non-positivity, (ii) rigidity | **VALID** |
| Formulas (4.1)–(4.4) | **VALID** |
| Table 3: strict dual certificates for (31,91), (61,97), (101,202) | **VALID**; verified by my own exact program, by a different subdivision |
| Theorem 5 (propagation) | **VALID** |
| Theorem 6 | **VALID** |
| Section 6, item 4 (further pairs) | numerical remark; confirmed by my own programme for (25,97), (41,89) and for d−s = 28 at s = 201, not for (21,121) (Section 5) |
| Novelty | new as far as I can tell |

I found no gap. The result is about the method (positive semi-definite three-point kernels), not about the problems; the text says this.

# 1. Fixes (all minor, wording only)

- **F1.** Lemma 2, second paragraph of the proof: the gauge N is supposed to be positive, but it is used with N = |y|², which vanishes for y = 0. "Positive outside a null set of Σ" is enough; the computation is the same.
- **F2.** Theorem 4(ii): for d = 2 the pair (ℝ×SO(2), SO(1)) has the spherical functions e^{iτt+ilθ}; use O(d) instead of SO(d), or say d ≥ 3. (Irrelevant for Table 3.)
- **F3.** Section 1, last paragraph: "it cannot give them when both are large" is right, but there is a region where nothing is known about the method; see Section 5. Say so.

# 2. The text line by line

**Lemma 1.** On the cylinder P^{−a₁}Q^{−a₂}R^{−a₃} = e^{(a₂−a₁)t}(2cosh t−C)^{−a₃}. Integrability at (0,e): 2a₃ < δ < d = dim G. At infinity: a₃−|a₂−a₁| = δ−2max(a₁,a₂) > 0. This is the only place where a_j < δ/2 is needed for ψ ∈ L¹.
Exchange of sum and integral: for fixed t ≠ 0 the binomial series converges uniformly in |C| ≤ 2; after Funk–Hecke all terms are ≥ 0 and their sum is ∫_S m P_l dσ ≤ ∫_S m dσ, which is integrable in t. So Fubini–Tonelli applies to the series times e^{−iτt}. Correct also for l = 0, where Re p = u₁−½ > 0.
Beta integral: ∫e^{zt}(2cosh t)^{−ν}dt = ½B((ν+z)/2,(ν−z)/2), z = α−iτ. Arguments: (ν+α−iτ)/2 = x_l+u₁+k−iη and (ν−α+iτ)/2 = x_l+u₂+k+iη. Gauss: r−p−q = d/2−a₃ > 0; r−p = x_l+Δ−u₁+iη; r−q = x_l+Δ−u₂−iη. All recomputed. The division by 2 or 6 for equal exponents is right.

**Lemma 2.** Homogeneity −2s−2δ = −2d in (y,z) ∈ ℝ^{2d}. On the unit sphere Σ at most one of |y|, |z|, |y−z| is small, and there |BΦ| ≤ C(small side)^{−s−2max a_j} with s+2max a_j < d, the codimension of the singular set in Σ. So BΦ ∈ L¹(Σ); collinear triangles do not matter, since B is continuous on 𝒯. (For T one uses that the middle side is ≥ M/2.) The use of polar coordinates (Tonelli for |BΦ|, then Fubini) is correct, and ⟨BΦ⟩ does not depend on the gauge.
(y,z) ↦ (−y,z−y) has determinant (−1)^d and exchanges Q and R; (y,z) ↦ (z,y) exchanges P and Q. With N = P+Q+R both preserve the integral. So 3⟨BΦ⟩ = c_B⟨p_sΦ⟩ = 3c_B⟨TΦ⟩. The vertex sum in (A1) is B(P,Q,R)+B(P,R,Q)+B(Q,R,P), as used.
Cylinder: BΦ dydz = βψ (dp/p)(dq/q)dσdσ′, ∫g(p²)dp/p = ½∫g(v)dv/v = 1. T ↔ C/2 = P₁(ω·e). So (3.1) holds with the constant 1.

**Lemma 3.** The regularization is only on the side of G: ψ∗k_ε has the absolutely and uniformly convergent expansion (|ψ̂_l| ≤ ‖ψ‖₁, Gaussian factor), β ∈ L¹(G), so Fubini is legitimate. The right side increases to (3.2) because all products b̂_lψ̂_l are ≥ 0; this is where the signs are used, and no decay of b̂_lψ̂_l is needed.
The left side: ∫β(ψ∗k_ε) = ∫(β∗k_ε)ψ, since β ∈ L¹, ψ ∈ L¹ and k_ε is bounded and symmetric. Majorant near the coinciding points y = z: |β| ≤ Cβ* with β* = (1+r^{1−s})e^{−|t|}. I checked β*∗k_ε ≤ C₁β* for 0 < ε ≤ 1: in {r(g′) ≥ r(g)/2} trivially; in {r(g′) < r(g)/2} the Gaussian bound gives r^{1−s}(r²/ε)^{d/2}e^{−r²/(20ε)}; for r(g) ≥ 1 the singular part contributes at most Ce^{−r(g)²/40}; e^{−|t|}∗k_ε ≤ 2e^εe^{−|t|}. The upper bound for the heat kernel of ℝ×S^{d−1} is standard. β*|ψ| ∈ L¹: s−1+2max a_j < d. So dominated convergence applies.

**Theorem 4(i).** ΣN(l)∫b̂_lψ̂_l = 0 with non-negative continuous terms, so b̂_lψ̂_l ≡ 0 for every l, against (D1) and b_l(τ₀) > 0. By (A3) of [A] every positive pair has such a kernel. Correct. (It is the case T = Φ of the criterion in Section 7.1 of `audit_hostile_A.md`: |S_a| ≤ C(16A²)^{−δ/2}, A the area, because a lies in the convex hull of (δ/2,δ/2,0) and its permutations and 16A² ≤ 4PQ, 4QR, 4RP.)

**Theorem 4(ii).** Substitution y = x+e^tω, h = e^{(d−s)t}ρ: correct. Now β is only bounded for |t| ≥ 1 and O(r^{−s}) at (0,e), s < d. The form is absolutely convergent for h ∈ L¹∩L^∞, because β ∈ L¹+L^∞; so cut-off of h∗k_{ε/2} is legitimate. Zonal kernels commute whenever the integrals converge absolutely (there is an isometry of G exchanging two given points). So β_ε is continuous, bounded, positive definite (real test functions suffice, since β is real and symmetric), and Bochner's theorem gives finite positive measures ν_l^ε with Σ_lν_l^ε(ℝ) = β_ε(0,e). Uniqueness gives ν_l^ε = e^{−ελ_l}ν_l.
∫β_εψ = Σ_l∫ψ̂_le^{−ελ_l}dν_l: Fubini with ψ ∈ L¹ and Σν_l^ε(ℝ) < ∞; ψ̂_l is even in τ. The limit ε → 0: monotone on the right; on the left the majorant β* = 1+r^{−s}, β*∗k_ε ≤ C₁β* (as above, with s < d) and β*|ψ| ∈ L¹ because s+2max a_j < d. Here the strict inequality a_j < δ/2 is needed a second time.
So ν_l is carried by the zeros of ψ̂_l: ν_l = 0 for l ≠ 1, ν₁ = mδ₀. Then β = mC/2, B = mT, m = c_B. Correct.

**Section 4.** (4.1)–(4.3) recomputed: (x_l+u+iη)(x_l+h−u−iη) = X_l+u(h−u)+e+iη(h−2u); ρ(n+1)/ρ(n) = 1/((h−2u₀−n)(2u₀+n−1)); ε_t = ½,1,1 with Rot(t) of 3, 3, 1 elements reproduces (2.1) with its divisors 1, 2, 6. The prefactor is positive: 1 < 2u₀ < Δ, x_l+u_m ≥ u_m−½ > 0, x_l+Δ−u_m > 0. For l = 0, X_0 = −(d−1)/4 < 0; this value is treated separately in both programs.

**Theorem 5(i).** Contraposition of Theorem 3 of [A]. The conditions s₀ > 1, s₀ < d₀, j = s−s₀ ≥ 1, j ≤ d−d₀ hold (so the missing hypothesis F1 of `audit_hostile_A.md` does no harm). Only steps j ≥ 1 in s are possible; the statement says so.

**Theorem 5(ii), the change of dimension.**
Case s = s₀: test functions ρ(y)ε^{−(d−d₀)}χ(t/ε); |B_0(Y,Z)| ≤ C(1+|y−z|^{−s}) on the support, integrable because s < d₀; B is continuous on 𝒯. Correct. (A1) and the size bound do not depend on the dimension.
Case j = s−s₀ ≥ 1:
 (a) Lemma 3.2 of [A] with A = E = s needs s > j, true. I recomputed I_jT_s = π^jΓ(H₀)²Γ(H)^{−2}T_{s₀} for integers j (the term t·t′ integrates to 0).
 (b) The density relative to dtdt′ on ℝ^{j′}×ℝ^{j′} is ω = (2|t||t′|)^{−(j′−j)}(1−ξ²)^{−(j′−j)/2}, a power series in ξ² with positive coefficients; for each power a finite sum Σg_i(t)g_i(t′) with |g_i(t)g_i(t′)| ≤ C_iω. ∬I_j|B||f||f| < ∞ because s₀ < d₀. So the terms are absolutely convergent and the sum over the powers converges monotonically under the majorant. Each term is the limit N → ∞ of the form of B at fg_i1_{1/N<|t|<N}, a bounded function with compact support in ℝ^d∖{0}, hence ≥ 0 (approximation in L² by smooth functions; |B_0| is a Schur kernel on compact sets). The step for j = 1, first a restriction to dimension d₀+1, is necessary and correct.
 (c) ∬T_{s₀}ff = |∫y|y|^{−s₀−1}f|²: correct.
 (d) The formula for ∬B_0ρρ with the measures ν_l follows from the form of β_ε at h and ε → 0 (monotone on the right); it extends to bounded ρ with compact support, because mollifications form a Cauchy sequence in the L² space of the right side. h(y) is harmonic of degree l on ℝ^d, so one spherical harmonic can be singled out. The transform of fg₀ is ∫φ(r)r^{d₀−1−s₀−iτ}dr times a constant times Γ(j/2)Γ((s+l−j+iτ)/2)/Γ((s+l+iτ)/2), which has no zeros (recomputed). Fatou's lemma gives the claim. All degrees l occur since d₀ ≥ 2. Correct.

**Theorem 6.** Follows. For real s ≥ 62 one uses j = s−61 ≥ 1.

# 3. The certificates: own exact program

`aud4_dual.py` was written from Lemma 1, (4.1) and (4.4). It reads only s, d, sh, κ_t. It multiplies out Re(conj(G_a)G_b)/|G_m|² for all pairs, checks P(0,0) = 0, checks l = 0, …, 3 by Sturm sequences (l = 1: P(0,e)/e), and proves P > 0 for all real X ≥ X_4, e ≥ 0, including the leading form at infinity, with exact Bernstein coefficients on a triangle with bisection. All arithmetic is in integers and rationals.

| (s,d) | coefficients | degree of P | P(0,0) = 0 | l = 0..3 | X ≥ X_4 | P against the Gamma functions of Lemma 1 |
|---|---|---|---|---|---|---|
| (31,91) | 48 | 21 | yes | > 0 | > 0 (1587 triangles) | relative difference < 10⁻¹⁰⁰ at 10 points |
| (61,97) | 27 | 15 | yes | > 0 | > 0 (4835 triangles) | < 10⁻¹⁰⁰ |
| (101,202) | 7 | 6 | yes | > 0 | > 0 (51 triangles) | < 10⁻¹⁰⁰ |

I also read `code_A2/verify_dual.py`: the substitution X = (x₀+x₁y)/(1+y), the test "all coefficients ≥ 0, constant term > 0" and the covering by boxes prove what the text says.

# 4. Numerical tests of the analytic part (evidence only)

- *Lemma 1* (`aud5_pairing.py`): direct quadrature on the cylinder against the formula, three triples of exponents, five (l,τ) each: relative differences 10⁻¹⁶ to 10⁻⁴ (the largest for oscillating integrands with a₃ small).
- *Lemma 2:* ∫βψ dG against 2(s−1)ψ̂₁(0) for the kernel of [I], (s,d) = (3,6), (3,7), (2.5,6), (4.3,9), (5,9): relative differences ≤ 10⁻⁹.
- *Lemma 3 with (3.1)* (`aud6_parseval.py`): lim_{ε→0} of the regularized sum over l and τ against 2π|S|c_Bψ̂₁(0), for the kernel of [I] and for the form of order 5 of [A]: relative differences 2·10⁻⁶, 1·10⁻⁸, 7·10⁻⁸, 1·10⁻⁷, 1·10⁻⁷.
- *Table 3 directly from the definition* (`aud5_pairing.py`, last part): ψ̂_l(τ) of the three certificates by quadrature of Φ on the cylinder in dimension d = 91, 97, 202, for (l,τ) = (0,0), (1,0), (1,1), (2,½), (3,2), (6,0). ψ̂₁(0) vanishes (10⁻¹⁵ of the sum of the absolute values of the terms), the other values are positive and agree with (4.3) to 3–7 digits, although 5 to 11 digits cancel.
- *Consistency with [A]:* at pairs that are positive by [A] my own linear programme finds no dual certificate (Section 5).

# 5. What the method can and cannot do

| Pairs (s,d) | Status of the method |
|---|---|
| s ≤ 13; or d ≤ 50; or d−s ≤ 3; or in one of the 14 rectangles of [A] (all with d ≤ 57) | positive ([A], audited) |
| s ≥ 62 and d−s ≥ 36; s ≥ 32 and d−s ≥ 60; also s = 31, d ≥ 91 and s = 61, d ≥ 97 | not positive; only the trivial decomposition |
| the other pairs with d ≥ 51: s ≥ 62, 3 < d−s < 36; 32 ≤ s < 62, 3 < d−s < 60; 13 < s < 32, d−s > 3 | not known (infinitely many) |

*Numerical indications* (`aud7_dual_lp.py`: my own linear programme with the ansatz 4.1, high-precision orthonormalization, constraints on about 3700 points (l,τ), test on about 7400 other points with l ≤ 10⁵; not a proof):

| (s,d) | d−s | smallest index | margin of the programme | minimum on the test points |
|---|---|---|---|---|
| (25,97) | 72 | −7 | 1.6·10⁻⁶ | +5·10⁻⁷ |
| (31,91) | 60 | −7 | 8.4·10⁻⁵ | +3.3·10⁻⁵ |
| (41,89) | 48 | −6 | 2.1·10⁻⁴ | +8.8·10⁻⁵ |
| (61,97) | 36 | −5 | 2.6·10⁻⁵ | +9.4·10⁻⁶ |
| (201,233) | 32 | −4 | 3.5·10⁻⁵ | +1.9·10⁻⁵ |
| (201,229) | 28 | −4 | 4.3·10⁻⁶ | +2.1·10⁻⁶ |
| (21,81), (41,77) | 60, 36 | −7, −5 | 0 | none found (as in the text) |
| (21,121), (21,241) | 100, 220 | −7 | 0 | none found (the text reports one for (21,121); indices below −7 may be needed) |
| (13,61), (13,121), (15,56), (21,53), (37,53), (43,57), all positive by [A] | | −3 to −6 | 0 | none, as it must be |

This agrees with Section 6, items 3 and 4 of the text, except for (21,121), which I cannot confirm.

So the undecided region is probably smaller than the table says; more exact certificates would settle more pairs.

*Are the hypotheses of the rigidity theorem natural?*
- *Size.* |B| ≤ C(Mμ)^{−s} is the size of T itself. For an AD-regular measure of dimension s the integral of |y−z|^{−s} already diverges logarithmically, so kernels with a stronger singularity are of no use.
- *Homogeneity and invariance* (remark of the auditor, not needed): for the pairs of Table 3 they are no restriction. Let B_x(y,z) be measurable, symmetric in y,z, |B_x(y,z)| ≤ C(Mμ)^{−s}, positive semi-definite for every x, with vertex sum p_s. The group of similarities of ℝ^d is amenable; an invariant mean of λ^{2s}B_{gx}(gy,gz), λ the ratio of g, is a kernel as in Theorem 4(ii) (measurable instead of continuous, which changes nothing in the proof). So the mean is T. Hence an inequality ∬B_xρρ ≥ c·S_x(ρ) for all x and ρ, S a non-negative quadratic form invariant under similarities, is possible only if S_x(ρ) is a multiple of |∫K(x−y)ρ(y)dy|².
- What remains possible for these pairs: forms that depend on four or more points, kernels that depend on the measure, or a different method. The problems themselves are not touched.

# 6. Novelty

**NEW AS FAR AS I CAN TELL.** Known: Farag (Publ. Mat. 43, 1999, for integers m ≥ 2; Pacific J. Math. 196, 2000, for real m > 1) proved that no symmetrization of the Riesz kernels of order m is a non-negative function of the points. That is a statement about the sign of a function of three points; Theorems 4–6 are about decompositions into positive semi-definite kernels, which do exist for s ≤ 13 or d ≤ 50. The form of the argument (a symmetric function of the triangle that is positive definite for each vertex, orthogonal to p_s) is the usual duality for three-point bounds (Bachoc–Vallentin 2008, Cohn–Woo 2012); a credit line is recommended.

# 7. Accepted wording for the sheets (one sentence)

*N041* (there $\mathsf M$, $\mathsf m$ are the largest and the smallest of $p,q,r$): "The method cannot cover all of these pairs: if $s\ge62$ and $d-s\ge36$, or $s\ge32$ and $d-s\ge60$, then every continuous kernel that is homogeneous, invariant under rotations about $x$, of size at most $C(\mathsf M\mathsf m)^{-s}$ and non-negative as a quadratic form in $(y,z)$, and that has the same sum over the three vertices as a multiple of $K(x-y)\cdot K(x-z)$, is itself a multiple of $K(x-y)\cdot K(x-z)$."
*N045, N050, N056, N037* (with their notation): "The method cannot cover all of these pairs: if $s\ge62$ and $d-s\ge36$, or $s\ge32$ and $d-s\ge60$, then the only non-negative form of this kind is the trivial one, $|R^s\mu(x)|^2$ up to a factor (problem N041)."
Not accepted without this explanation: "for large $s$ and large codimension the problem is out of reach" or any sentence that suggests evidence against the conjectures. The LaTeX paragraph in Section 9 of the text is correct, but longer than needed.
