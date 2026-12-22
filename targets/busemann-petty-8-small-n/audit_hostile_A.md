Curated by Paata Ivanisvili

# Hostile audit A: Problem 8 of Busemann and Petty in ℝ⁴ (N113)

Audited: `constructor_A.md`, md5 f05faaf7c57d12653b9513a79c62e834, with `code_A/p8_n4.py` (b1e26310df06b54ad71a7f3aa8b02382), `code_A/verify_n4.py` (762ca61baf2c87ecccb73434782a3934), `code_A/p8_n4_certificates.json` (41d92b433351bce90df4748396765a5a); statements: `blind_statements_A.md` (662b46981b4144406f7fd9837f4cdf35). The hints and other blind files of this target were not opened. Tuesday 22 December 2026, 11:35–12:05 PT. FINAL VERSION.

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

Result (`verify.txt`): **all 25 cells proved (region I, 21 cells, 3 empty cells), λ ∈ [1,2], smallest m = 0.00061; 2948 intervals, 0.02 s.** The two programs of the constructor were run again in a copy: same output, same certificate file.

*Test of the verifier* (`mutate.py`): nine damaged versions of the certificates (m too large, bounds too small, a multiplier removed, a gap between two cells) are all rejected.

## 3. Attack with bodies (floating point, evidence only)

- `attack.py`: bodies with the symmetry O(n−1), n = 3, 4, 5, 6, 8, 150 bodies each (also very flat and very long ones), put into isotropic position. Each inequality of Lemmas 2–5 was tested separately: no violation; equality r = min h for cylinders, as it must be.
- `attack2.py`: 150 bodies of ℝ⁴ with the symmetry O(2)×O(2): no violation.
- *Theorem B.* Minimisation of the quotient of log V − ¾log Eρ⁴ and J over such bodies (20 runs): the smallest values are 11.38 and 11.69. At the ball the quotient is 35/3 for harmonics of degree 4 and 49 for degree 6. So there is no sign of a counterexample; the inequality has a margin of a factor 11.

## 4. Novelty

- *Theorem A, Theorem B:* **new as far as I can tell.** The priority search for Problem 8 of the same day (`targets/volume-product-intersection-body/AUDIT.md`, Section 5: arXiv, zbMATH, Semantic Scholar, OpenCitations, DataCite, Crossref, HAL, MathOverflow, web) covers every dimension. I added 13 arXiv queries (among them "eighth Busemann-Petty", "Busemann-Petty problems", "intersection body" with "curvature function", "central sections" with "surface area measure", "Minkowski problem" with "intersection body", "affine isoperimetric" with "intersection bodies") and looked at the works that cite the paper of 2021 (Semantic Scholar, 8 items). The only general result is the local theorem of Alfonseca, Nazarov, Ryabogin and Yaskin (2021). Two recent papers on Minkowski problems with section measures (arXiv:2611.34157, arXiv:2603.05144) prove existence for prescribed measures and do not mention the problem.
- *Proposition 1* is **known**: for the curvature function f_K = C·A_K^{n+1} it is the affine isoperimetric inequality Ω(K)^{n+1} ≤ n^{n+1}κ_n²|K|^{n−1}, Ω(K) = ∫f_K^{n/(n+1)}du = C^{n/(n+1)}∫A_K^n du (Blaschke, Santaló, Petty). The proof by Hölder's inequality and the Blaschke–Santaló inequality is the usual one.
- *Isotropic position:* that ρ_K^{n+2} then has no harmonic part of degree 2 is used by Alfonseca, Nazarov, Ryabogin and Yaskin (arXiv:2101.08384) for bodies near the ball; for a position without harmonics of degree 2 see also Fish, Nazarov, Ryabogin and Zvavitch (2011).
- Lemma 1 (b) is Hensley's theorem (1980) in substance.

## 5. Fixes (all minor; no step of the proof changes)

- **F1 (credit).** Name Proposition 1 as the affine isoperimetric inequality (Section 2 and the list of theorems used); the same correction was made for n = 3.
- **F2 (credit).** Name the source of the isotropic position in this problem (Section 4 above).
- **F3 (Proposition 6 (i)).** The inequality F ≥ ½(x−1)² is verified on [r(1),R(1.02)] = [0.70710…,1.59687…], not on the slightly larger interval [0.7071,1.5970]. Write "on [r(1),R(1.02)] ⊂ [0.7071,1.5970]".
- **F4 (Lemma 1).** After "f−g is ≤ 0 on [0,s₁), ≥ 0 on [s₁,s₂], ≤ 0 on (s₂,∞)" add: "if {d ≥ 0} has at most one point, then f ≤ g, so f = g almost everywhere".
- **F5 (header).** "24 one-dimensional cells": with the region 1 ≤ λ ≤ 1.02 there are 25.

## 6. Remarks

- *Far points in L¹.* The estimate ‖(g₁+g₂)_2‖ ≤ ‖g₁‖ + d₂^{1/2}·E|g₂|, d₂ = (n−1)(n+2)/2, stands only in `SKETCH.md` and is not used here. It is correct (norm of the reproducing kernel of the harmonics of degree 2).
- *n = 5.* I confirm in floating point that the pointwise inequality fails at far points: at x = R(1) = √3 one has 28ω² ≈ 9.1, but C_*ν_4²y² ≈ 10.8 and the volume term is ≈ 3.7. The file claims nothing for n ≥ 5.
- *A theorem that may help for n ≥ 5.* The isoperimetric problem on real projective space ℝP^m, that is, for antipodally symmetric sets on S^m, is solved in every dimension: the minimizers are tubes around projective subspaces (C. Viana, arXiv:1907.09445). It gives sharp lower bounds of the surface area by the law of ρ.

## 7. Accepted wording for the sheet

"Let K ⊂ ℝ⁴ be an origin-symmetric convex body whose surface area measure has the density C·vol₃(K∩θ^⊥)⁵ with respect to the Lebesgue measure on S³, with a constant C > 0. Then K is an ellipsoid. No smoothness and no closeness to an ellipsoid is assumed. This follows from the affine isoperimetric inequality and from a new inequality: S(K)⁴(∫A_K⁴)⁵ ≥ 256π⁴|K|³(∫A_K⁵)⁴ for every origin-symmetric convex body K ⊂ ℝ⁴ in isotropic position, with equality only for balls. The proof is computer-assisted: it ends with finitely many inequalities between explicit functions of one variable, which are proved in interval arithmetic. The problem stays open for n ≥ 5, for bodies without symmetries."

## 8. Files

`code_audit_A/`: `verify.cpp`, `convert.py`, `verify.txt` (own proof of Proposition 6); `mutate.py`, `mutate.txt`; `attack.py`, `attack.txt`, `attack2.py`, `attack2.txt`.
