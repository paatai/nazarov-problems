Curated by Paata Ivanisvili

# Hostile audit A: Problem 8 of Busemann and Petty in ℝ⁴ (N113)

Audited: `constructor_A.md`, md5 f05faaf7c57d12653b9513a79c62e834, with `code_A/p8_n4.py` (b1e26310df06b54ad71a7f3aa8b02382), `code_A/verify_n4.py` (762ca61baf2c87ecccb73434782a3934), `code_A/p8_n4_certificates.json` (41d92b433351bce90df4748396765a5a); statements: `blind_statements_A.md` (662b46981b4144406f7fd9837f4cdf35). The hints and other blind files of this target were not opened. Tuesday 22 December 2026, started 11:35 PT. FIRST VERSION.

## 0. Verdict

| Claim | Verdict |
|---|---|
| Proposition 1, linear invariance (all n ≥ 3) | **VALID**; known (affine isoperimetric inequality), credit missing |
| Lemmas 1–5 and the reduction in Section 6 (all n ≥ 3) | **VALID** |
| Proposition 6 (the computation, n = 4) | **VALID**; proved again by an own verifier |
| Theorem B (n = 4), with equality only for balls | **VALID** |
| Theorem A (n = 4) | **VALID** |

No gap was found. All fixes concern credits and wording (Section 5).

## 1. The proof, line by line

**Proposition 1.** Hölder with (n+1)/n and n+1: ∫A^n ≤ (∫hA^{n+1})^{n/(n+1)}(∫h^{−n})^{1/(n+1)}, ∫h^{−n} = n|K°|. The direction and the constant n^{n+1}κ_n² are right; for the ball there is equality. Linear invariance: the integrand is homogeneous of degree −n; the constant becomes C|det T|^{1−n}. The identity holds for all convex M, and differences of support functions are dense in C(S^{n−1}), so it is an identity of measures. Nothing is assumed about smoothness.

**Lemma 1.** All sign patterns were checked. If H > H₀, then {d ≥ 0}∩[0,H₀] is an interval that ends at H₀, f > 0 = g on (H₀,H), so f − g has one change of sign from − to + (or none, which contradicts ∫(f−g) = 0), and ∫s²(f−g) > 0. If H ≤ H₀, d is concave on [0,H]; s₁ = 0 gives ∫s²(f−g) < 0 unless f = g. So d(0) < 0, and the pattern is −, +, −; the function s^p − α − βs², which vanishes at s₁ and s₂, has the right signs because s^p is convex (p > 2) or concave (p < 2) as a function of s². The concavity of f^{1/(n−1)} for the marginals of K is the Brunn–Minkowski theorem; log-concavity is not used.

**Lemma 2.** (a) q² = λ/(n+2) by taking the trace. (b) H₀² = (n+1)λ/2; min ρ = min h. (c) Both inequalities by Jensen for the probability measure ρ^{n−1}σ; λ ≤ (n+2)/3 because r ≤ min ρ ≤ 1. (d) ∫|s|^pg = R^p·p!n!/(n+p)!, and the mean over u of |⟨x,u⟩|^p is e_p|x|^p. The constants for n = 4 were computed again from exact values: e_{2m} = Cat_m/4^m, e_1 = 4/(3π), e_3 = 8/(15π). (e) f_u(0) = A_K(u)/|K| ≤ n/(2R).

**Lemma 3.** The point is that sec α = ρ(w)/h(u) with the support function at the *normal* u, and h ≥ r ≥ r₀ everywhere. For a general convex body ρ is Lipschitz, the normal is unique at almost every boundary point, and S(K) = ∫ρ^{n−1}sec α dw holds without smoothness. ω'(x)² = r₀x^{n−3}/(r₀+x) gives |∇ω(ρ)|² = ρ^{n−1}(sec α − 1)(1+sec α)/(1+ρ/r₀).

**Lemma 4.** Eigenvalues k(k+n−2): 0, 2n, 4(n+2); 4(n+2) − 2n = 2n+8. Q(ρ) = ρ^{n+2} − 1 has no part of degree 2. ω is a concave function of x^{n−1}, because ω'(x)/x^{n−2} decreases; so Eω(ρ) ≤ ω(1) = 0.

**Lemma 5.** G(x) = x^{n+1} − ((n+1)/n)x^n + 1/n = (x−1)²(1/n)Σ_{j≤n}jx^{j−1}. With α = (E a^n)^{1/n} ≥ 1: E G(a) − G(α) = E a^{n+1} − α^{n+1}, because the terms with a^n cancel; so J ≤ E G(a)/α^{n+1} ≤ E G(a). |ν_k| decreases, ν_2 = −1/(n−1), ν_4 = 3/((n−1)(n+1)).

**Section 6.** Every direction was checked. (6.1) gives log(1+D) ≤ T, hence D ≤ e^T − 1 and log(1+D) ≥ c_*D by concavity (D ≥ 0 by Lemma 3). −(Eω)² ≥ B·Eω because 0 ≤ −Eω ≤ B. ((n−1)/n)log Eρ^n ≤ ((n−1)/n)(Eρ^n−1) = E[(n−1)(ρ^n−1) − n(ρ^{n−1}−1)]/n. So (6.1) implies E F(ρ) ≤ 0. In (6.3) the end λ_b is used for "≤" and λ_a for "≥"; the range [r(λ_a),R(λ_b)] contains [r(λ),R(λ)]; r₀ = r(λ_a) ≤ r(λ); a_* and C_* increase with N₁ and decrease with λ.

*Is a certificate a proof for measures?* Yes. The inequality f ≤ m₀ + m₁y + Ση_jH_j is proved for every x of the whole interval [r(λ_a),R(λ_b)], not only on a grid, so it can be integrated against the law of ρ, whatever this law is. The linear program and its grid are not part of the proof.

*Is the range of λ covered?* Yes: [1,1.02], then 21 + 3 closed intervals with common end points (the same floating point numbers) up to 2 = (n+2)/3. λ = 1 only for the ball.

*Equality only for balls.* For λ ≤ 1.02: k = k' = 0, and Bω is replaced by −BW with W = (ω'(1)/(n−1))y − ω, E W = −Eω. Then ω², (ω−cQ)², y², (y−c'Q)², the volume term and W vanish to second order at 1; F ≥ ½(x−1)² on the whole range (far points included) gives E(ρ−1)² ≤ 0. For λ ≥ 1.02 E F(ρ) > 0 contradicts (6.1) also in the case of equality in Theorem B. So equality in Theorem B implies that K is a ball.

## 2. Own verification of the computation

`code_audit_A/verify.cpp` (own code; input: only the multipliers, by `convert.py`). Interval arithmetic in double precision with outward rounding after every operation; ω with arsinh; bisection with second order Taylor forms; the constants c_p from the exact values of e_p. Region I: F(1) = F'(1) = 0 (algebra), (F−½(x−1)²)''/2 ≥ 0.50 on [0.95,1.05], and F > ½(x−1)² on the rest of the range.

Result (`verify.txt`): **all 25 cells proved, λ ∈ [1,2], smallest m = 0.00061; 2948 intervals, 0.02 s.** The two programs of the constructor were run again in a copy: same output, same certificate file.

*Test of the verifier* (`mutate.py`): nine damaged versions of the certificates (m too large, bounds too small, a multiplier removed, a gap between two cells) are all rejected.

## 3. Attack with bodies (floating point, evidence only)

- `attack.py`: bodies with the symmetry O(n−1), n = 3, 4, 5, 6, 8, 150 bodies each (also very flat and very long ones), put into isotropic position. Each inequality of Lemmas 2–5 was tested separately: no violation; equality r = min h for cylinders, as it must be.
- `attack2.py`: 150 bodies of ℝ⁴ with the symmetry O(2)×O(2): no violation.
- *Theorem B.* Minimisation of the quotient of log V − ¾log Eρ⁴ and J over such bodies (20 runs): the smallest values are 11.38 and 11.69. At the ball the quotient is 35/3 for harmonics of degree 4 and 49 for degree 6. So there is no sign of a counterexample; the inequality has a margin of a factor 11.

## 4. Novelty

To be completed.

## 5. Fixes

To be completed.
