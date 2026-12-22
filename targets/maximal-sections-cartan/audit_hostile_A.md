Curated by Paata Ivanisvili

# N110: hostile audit A of `constructor_A.md` (bodies with the symmetry of Cartan's cubic)

Object: `targets/maximal-sections-cartan/constructor_A.md`, md5 832951492ca7398cd0c36d4324e37073, Theorems 1–3 and Corollary 4. Tuesday 22 December 2026, from 12:03 PT (end: last line). The second report `constructor_A2.md` (Theorem 5, Corollary 6) is audited in `audit_hostile_A2.md`; the text for the sheet is there, too.
I read the text line by line and re-derived every step by hand. The programs in `code_audit_A/` are my own and are evidence only, except the exact arithmetic for Lemma 6. Of the `blind_*` files I opened only `blind_statements_A.md`, which the task names; its statements agree with the claims.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Theorem 1 (V_φ constant, φ odd, invariant, C^{1,1} ⟹ φ = 0; m = 1, 2, 4, 8) | **VALID** |
| Theorem 2 (ℓ_m(P_K−A_K) = 0 for all invariant convex bodies with C² boundary of positive curvature) | **VALID** |
| Theorem 3 (uniqueness near the ball in the class) | **VALID WITH FIX** F1 (a range of exponents is stated too narrowly in Section 6 and used at its end point in Section 7; the proof given there covers it) |
| Corollary 4 (groups with an orbit of codimension ≤ 1) | **VALID** (through Theorem 3); all such groups are covered, by the theorems of Münzner and Cartan; the list of Hsiang and Lawson is not needed |
| Lemmas 1–6, Proposition 3 | **VALID** |
| Section 12 (text for the sheet) | **VALID WITH FIX** F3 |

No gap was found that needs a new idea. Not audited: the remarks on higher cohomogeneity in Section 8 and the numerical part of Section 9 (no claim depends on them; the linear equation for m = 2 in Section 9 is correct for φ = U_j(F), j ≤ 7).

## 2. Setting, multipliers

- *(C1), (C2).* tr u_θ² = 1, √6 tr u_θ³ = cos 3θ, ν(u_θ) = u_{θ+π/2} ∈ D. Σ_k m cot(θ−kπ/3) = 3m cot 3θ; in s this is Gegenbauer's operator with parameter m/2. −Δ H_j = 3j(3j+n−1)H_j with n = 3m+1. Correct.
- *(2.1).* From (Δ+n)|⟨u,·⟩| = 2ℋ^{n−1}|_{C_u} and P_k′ = (r_k/n)P_{k−1}^{[d+2]}. Checked by hand and against the recursion of the Legendre polynomials in exact arithmetic (k ≤ 121, all m).
- *(2.3).* For fixed θ the mean of ⟨u,∇φ⟩² over u ∈ C_θ is |∇φ|²/n. c_1 = 9(m+1)/n−9/n² > 0, and c_j increases. Correct.
- *(3.1).* The distributional Hessian of |⟨u,·⟩| on S^n; Fubini. The evenness of B is not needed. Correct.

## 3. The functional ℓ_m, Lemmas 1 and 2, Proposition 3

- *The test function.* f_1 = cos(θ−π/6) is even, f_1″+f_1 = 0 on the open chamber, (Δ+n)f_1 = 3m sin(2θ+π/6)/sin 3θ. Correct.
- *Boundary terms at the focal sets (Lemma 1).* f_1′ = ±½ at the focal sets, so f_1 has a conical singularity there and |∇²f_1| ~ 1/dist. The focal sets have codimension m+1 ≥ 2, so this is integrable, also for m = 1. A cut-off at distance ε costs O(ε^m). There is no jump part, because a set of codimension ≥ 2 carries none. P_r commutes with the rotation fields X_{ab}, so the second derivatives converge in L¹. Correct.
- *Lemma 2.* I repeated both summations. The quotient of consecutive terms in K_i is (k−2i)(k+λ)(k+1−p−i)/((k+1)(k+p′−i)(k+1−λ−2i)), and 1+a+b−c−N = 1−λ−2i because p+p′ = 2λ+1; so Saalschütz's formula applies, and (E2)/(E3) = (E1). Correct. Independent checks: (E1) in exact arithmetic for i ≤ 12; the statement of Lemma 2 itself for i ≤ 5 with ĉ_k and ⟨f_1,H_{2i}⟩ computed by quadrature from their definitions (relative error below 10^{−26}).
- *Proposition 3.* χ_r is smooth because of r^{6i}, 𝒞χ_r = P_rf_1, and φ′² is bounded; Lemma 1 gives the limit. Correct. Checked by quadrature for random φ without any multiplier: |ℓ_m(Ψ)| ≤ 10^{−8} of the sum of the absolute values of the terms.
- *ℓ_m for functions that are not polynomials.* |ℓ_m(Ĥ_{2i})| ~ i^m from (E1), so ℓ_m is continuous on H^t_inv for t > m+½. The formulas (1.1) agree with it on polynomials and are continuous there: near s = 0 the functions are in H^t(−½,½) as functions of s, which gives C^m, and C^{1,α} for m = 1. For m = 1 one also needs continuity on [0,1], that is t > 2. See F1.

## 4. Lemmas 4–6 and Theorem 1

- *Lemma 4.* |λ_{3j}| ~ j^{1−3m/2}, so φ ∈ H² gives m_φ ∈ H^{3m/2+1}, and this exponent is larger than n/2 = (3m+1)/2: an algebra. Correct.
- *Lemma 5.* Correct (exact arithmetic for j ≤ 29).
- *Lemma 6.* m = 1: Cauchy–Schwarz in L²(s^{−2}ds) and Lemma 5; first term 3/7; the bound of the tail is correct. m = 2: −ℓ_2(m_φ²) = 2m_φ′(0)²; first term 2/5. m = 4, 8: I recomputed all numbers with an own program in exact arithmetic (Gegenbauer polynomials by recursion, norms from moments), including the proof that j³g_{j,i}² decreases (no zero of the polynomials on [J,∞)): Θ_4 ≤ 0.4577, Θ_8 ≤ 0.4279. Correct. Only Θ_m < 1 is needed.
- *Theorem 1.* With Ψ = v+m_φ² the series converges absolutely, so its Abel limit 0 is its sum: v = −ℓ_m(m_φ²) ≤ Θ_mv. Correct. The regularity C^{1,1} enters through φ ∈ H²; solutions with an unbounded gradient (such as θ^{0.7} at the focal sets, which numerical experiments suggest) are not excluded, and this is not claimed.

## 5. Theorem 2

- *Position and normal.* h is even in θ at both ends of [0,π/3] (Weyl reflections), so h′ = 0 there; the polar angle has the derivative h(h+h″)/(h²+h′²) > 0, because h+h″ is a radius of curvature. So the boundary point and its normal lie in the same open chamber, except on a null set. Correct. (For spectral convex sets this is the classical simultaneous ordering of eigenvalues.)
- *(6.1), (6.2).* On the chamber f_1 is ⟨x,q⟩ and its gradient in ℝ^d is q. ∇f_1 is bounded and has integrable derivatives; the cone over the focal sets has codimension ≥ 2. The divergence theorem holds, and Δf_1 = |x|^{−1}(Δ_S+n)f_1. Correct.
- *(6.3), (6.4).* I checked all constants. A_K, P_K ∈ H^t_inv with t = 2+3m/2. Correct.
- *Second derivation (mine).* For every even f = ∫|⟨v,·⟩|dμ(v): ∫f dS_K − ∫_KΔf dx = 2∫(P_K−A_K)dμ, because ∫|⟨v,·⟩|dS_K = 2P_K(v) and Δ|⟨v,·⟩| = 2ℋ^n|_{v^⊥}. The left side vanishes for f = f_1, and Lemma 2 says that the inverse cosine transform of f_1 is a positive multiple of ℓ_m.
- *Constant P_K, M_K.* ℓ_m(1) = 1; at F(u) = 0 the section function is even, so M_K = A_K there. Correct.

## 6. Theorem 3

- *(a).* P_K(u) = ∫max_yZ; Z″ = −1+O(δ) near 0 uses only C²-closeness. ℛ_u[(w−τ)²] = V_Φ+(β−τ)², and the error terms are bounded by Cδ∫β² ≤ CδI. Correct.
- *(b), m = 1.* N = ½ϰ(1+O(δ))β² for all u; then Lemma 6. Here ∫_0^1β²s^{−2}ds = −ℓ_1(β²) is used for β² ∈ H^{5/2}; see F1.
- *(b), m ≥ 2.* The implicit function theorem gives t(s) = β(s)η(s) with η−1 small in C^m, and N = ½ϰβ²(1+e). Since β(0) = 0, each term of ℓ_m(β²e) contains two derivatives of β at 0 of orders between 1 and m−1, and these are bounded by (CI)^{1/2}. Correct.
- *Conclusion.* (1−Cδ)I ≤ (Θ_m+Cδ)I. Correct.

## 7. Corollary 4

If Γ has an orbit of codimension ≤ 1 in S^{d−1}, d ≥ 3, so has its identity component Γ_0, because orbits of Γ are finite unions of orbits of Γ_0.
1. *Codimension 0:* the orbit is open and closed, so Γ_0 is transitive and h_K is constant.
2. *Codimension 1:* principal orbits of Γ_0 are connected isoparametric hypersurfaces, the parallel hypersurfaces are orbits, too, and all level sets of the Cartan–Münzner polynomial F are connected. So orbits are level sets of F, deg F = g ∈ {1,2,3,4,6}. *g even:* F(−x) = F(x), K = −K, Aleksandrov. *g = 1:* body of revolution, mirror argument, for all convex bodies. *g = 3:* Cartan's theorem gives the four cubics.

**So the claim is proved for all groups with cohomogeneity ≤ 1**; reducible, non-maximal and disconnected groups are included. Cross-check with the list for g = 4 (SO(2)×SO(k), U(2)×U(k), Sp(2)×Sp(k), U(5), Spin(10)·U(1), SO(5)) and g = 6 (SO(4) on ℝ⁸, G_2 on ℝ¹⁴): there −x lies in the orbit of x. In dimensions 8 and 14 both types g = 3 and g = 6 occur; closeness to the ball is used only for g = 3. δ does not depend on Γ, because the isometry that carries F to the standard cubic preserves the norm.

## 8. The points of attack named in the task

1. *ℓ_m for functions that are not polynomials:* Section 3, and F1. 2. *Test function, divergence theorem on a chamber:* Section 5; verified for bodies without smoothness, see Section 9. 3. *Boundary terms at the focal sets:* codimension ≥ 2, Section 3. 4. *Spectral estimate:* confirmed in exact arithmetic; Θ_1 = 0.71, the others are below ½. 5. *Classification of groups:* Section 7. 6. *Random invariant bodies:* Section 9.

## 9. Tests (evidence only; `code_audit_A/`, see `README.md`)

- (6.2) for bodies without smoothness, all four m: {λ_max ≤ 1} and {λ_max−λ_min ≤ 1} in 27 or more digits; hulls of one orbit in 9 digits, where the left side is the derivative of Vol(K+εL). Control: the wrong pairing with n f_1 in place of (Δ+n)f_1 fails.
- (6.4) for random bodies with radii of curvature between 0.24 and 2.3, P_K and A_K computed by direct quadrature on the sphere or on the fibres: zero within the accuracy, 10^{−14} to 10^{−5}, while P_K−A_K is up to 0.17.
- Section 7: for h_K = 1+εF the quotient of −ℓ_m(M_K−A_K) and ∫(P_K−M_K)dσ is 0.4286, 0.4285, 0.4275 for ε = 0.001, 0.01, 0.03 and m = 1 (predicted limit 3/7), and 0.4000 for m = 2 (predicted 2/5).
- *Far from the ball.* By Theorem 2 a counterexample in the class needs this quotient to be 1. A random search over about 220 bodies in ℝ⁵ with radii of curvature ≥ 0.05 found at most 0.466. This suggests that the class contains no counterexample at all; it is not a proof.

## 10. Literature and novelty

Searched on 22 December 2026: web (four searches: symmetric bodies with isoparametric or cohomogeneity one symmetry, maximal sections with projections, mixed volumes of spectral bodies), arXiv listing (eight queries), the works listed on the sheet. Related, without overlap: V. Gichev, arXiv:0909.0379 (convex hulls of orbits of polar representations; the citation in Section 10 is correct); L. Biliotti, A. Ghigi, P. Heinzner, arXiv:1411.6041 (faces of invariant convex sets in polar representations); A. S. Lewis, *Convex analysis on Cartan subspaces*, Nonlinear Anal. 42 (2000), 813–820, and R. Sanyal, J. Saunderson, *Spectral polyhedra*, Forum Math. Sigma 13 (2025), e30 (support functions and volumes of spectral convex sets). None treats P_K together with M_K or A_K.
**Verdict:** Theorems 1–3 and Corollary 4 are new as far as I can tell. The tools (isoparametric geometry, cosine and Radon transforms, divergence theorem) are standard.

## 11. Required fixes

- **F1 (Section 6, end).** The formulas (1.1) for ℓ_1 are claimed on H^t_inv only for t > 5/2, but Section 7(b) uses them for β² ∈ H^{5/2}. Replace "t > 5/2 if m = 1" by "t > 2 if m = 1". The proof given there works: H^t(−½,½) ⊂ C^{1,α} for t > 3/2, and H^t(S⁴) ⊂ C⁰ for t > 2. (Lemma 8 of `constructor_A2.md` states it correctly.)
- **F2 (after Lemma 6, numerical remark, not used).** The best constant for m = 1 is 0.4770, not 0.475 (values for J = 41, 101, 201, 401, 801: 0.47676, 0.47697, 0.47700, 0.47701, 0.47701). The other three are confirmed.
- **F3 (Section 12).** The constant 0.71 is for d = 5 only; for d = 8, 14, 26 it is below ½, and the relation there contains derivatives of M_K−A_K at s = 0. Text: `audit_hostile_A2.md`, Section 8.
- **F4 (references).** That g ∈ {1,2,3,4,6} is in Part II of Münzner's paper (Math. Ann. 256 (1981), 215–232).

First version 12:18 PT; this version @@TIME@@ PT, 22 December 2026.
