Curated by Paata Ivanisvili

# Hostile audit A2: Problem 8 of Busemann and Petty in ℝ⁵ (N113)

Audited: `constructor_A2.md`, md5 58cf19c72d809974d9a1db47a2c362f4 (called [A2]), with `code_A2/p8_n.py` (7dac88ae13d726f94cde91e817e1ac77), `code_A2/verify_n5.py` (de1d52f75ed9a4d8d2d502238acd8e49), `code_A2/p8_n5_certificates.json` (b4985e84ab4342300f3ec0798110c95a), and the statements of `constructor_A.md` ([A]) that it uses. No blind file of this target was opened. I am the author of `audit_hostile_A.md` (n = 4) and the recorder of N113. Tuesday 22 December 2026, 13:33–13:49 PT. FINAL VERSION.

## 0. Verdict

| Claim | Verdict |
|---|---|
| Proposition 2 (all n ≥ 3) | **VALID** |
| Facts (F1)–(F7), taken from [A], in the form used for n = 5 | **VALID** |
| Lemmas 6, 7, 8 (all n) | **VALID** |
| Section 5 (reduction to a law on an interval, cells; all n) and Section 6 (near the ball; n ≥ 4) | **VALID** |
| The computation for n = 5 (region λ ≤ 1.01, 200 cells, 31 bounds for N, 3 empty intervals of λ) | **VALID**; every certificate was proved again by an own program |
| **Theorem B₅**, equality only for the ball | **VALID** |
| **Theorem A₅** (Problem 8 in ℝ⁵) | **VALID** |

No gap was found. The fixes in Section 6 concern wording.

## 1. The points of attack

**(1) Proposition 2.** φ(y) = a^{n+1}(1−y)+(1−y^{−n})/n is concave with maximum at 1/a, and φ(1/a) = G(a); so (2.1) is right and Γ(a,·) does not increase. dS_K = nκ_nV·(a^{n+1}/A)dσ with A = E a^{n+1}, because S_K(S^{n−1}) = nκ_nV; hence N = V·E[h a^{n+1}]/A and E[x a^{n+1}] = (v/V)A. The Blaschke–Santaló inequality gives E x^{−n} ≤ 1, and Γ(a,x) ≥ φ(x) gives A(1−v/V) ≤ E Γ − (1−E x^{−n})/n ≤ e. **A−e > 0 always:** Γ ≤ G and A−E G(a) = ((n+1)/n)E a^n−1/n ≥ 1. And e ≥ A(1−v/V) ≥ 0 by the isoperimetric inequality, so e/(A−e) ≤ e. Test: for ellipsoids in any position (they are solutions) E x^{−n} = 1, and the inequality holds (n = 3, 4, 5, 8).
(e ≥ 0 is a statement about solutions. For general bodies E Γ may be negative; see Section 4.)

**(2) Lemma 6.** ∫g = 1, ∫x²g = q² hold with H = χ(τ)q, g₀ = φ(τ)/q. If h < H, the function d is concave on [0,h], d(0) ≥ 0, so {d ≥ 0} is an interval that starts at 0; beyond h one has f = 0 < g on (h,H) also for τ = 1. One change of sign from + to −, and ∫x²(f−g) < 0: contradiction. A jump of f at ±h (faces orthogonal to u) does no harm. *Step function in the code:* index i is used only if a·s ≥ (upper bound of φ(τ_i)/φ_B), and then the lower bound of χ(τ_i) is returned; for a in a box [a₁,a₂] the value at a₁·s_min is used. So all roundings go in the safe direction, and the monotonicity of φ and χ is not even needed. In the cell q/N^{1/n} ≥ (λ_a/(n+2))^{1/2}N_b^{−1/n} and s ≥ max(1,√λ_a/N_b). (Near the double cone φ(1)−φ(τ) is of the order (1−τ)⁵. A rounding error 10^{−12} in the wrong direction would change χ by 10^{−2}. I therefore checked this place with one-sided interval bounds.)

**(3) Lemma 7, (4.1).** The lemma is right, because a, h and ρ are taken at the same u. The two programs of the constructor prove (4.1) in double precision on boxes in a, with monotonicity in x. I proved it again in interval arithmetic, **for all a in [Y_n/s_max, min(M_n, M_nN₁/√λ_a)] and all x > 0**, for each of the 165 pairs (cell, table): bisection in a; in x by the monotonicity of Γ(a,·); for 0 ≤ ξ ≤ 0.02 by the inequality

C'(a−1)²−Γ(a,1+ξ) ≥ ξ²·min{3(1−3/C')−7ξ, (C'−3)/(1+ξ)²} (n = 5, all a > 0),

which I derived by hand: for a(1+ξ) ≥ 1 from a⁶ ≥ 1+6(a−1) and (1+ξ)^{−5} ≥ 1−5ξ+15ξ²−35ξ³, minimising over a; for a(1+ξ) ≤ 1 from G(a) ≤ 3(a−1)² for a ≤ 1.

**(4) Lemma 8.** I_p^β are continuous in β, Φ(1) = 1/√12, Φ(0) = n/(2(n+1)(n+2))^{1/2}, which are exactly the bounds in (F5); so β exists. g has the same mass, second moment and value at 0 as f. On [0,βH'] f ≤ g because f ≤ f(0). If h ≥ H', there is one change of sign from − to +, which is impossible unless f = g; also for β = 1. If h < H', the pattern is −, +, −. The comparison with α+βx² gives "≤" for p > 2 and "≥" for 0 < p < 2. b_p is the right normalisation, and E a = 1 turns the bound that is linear in a·s into a bound with s. In the cell l ≥ 0, so s_max is the right end; for p = 1 the constant A−l·s_max is positive (0.97), which is needed for the use of λ_a.

**(5) Section 6.** (a) Z_2(1) = d₂ = 14 and |Z_2| ≤ d₂; Q̂_2 = −(Q_f)_2, because Q_2 = 0. (b) The gradients of ω̂ and ω_f have disjoint supports. ω_f vanishes outside {ρ > x₀}, a set of measure ≤ B_σ; Faber–Krahn applies. I derived the transformed radial equation again: the constant is −p(2p+1)/3 = −(n−1)(n−2)/6. The bound is very sharp: for β = 0.3 the first eigenvalue of the cap in S⁴ is 161.13, and the bound is 161.13. (c) ω is a concave function of y; so W₁ ≥ 0, ω_f ≤ (ω'(1)/m)y_f, and (Eω̂)² = (E W₁)² ≤ b₁E W₁. (d) R is self-adjoint, R² has the kernel c_n/sin θ, and 1/sin θ ≤ 1/sin β₀+(1/sin θ−1/sin β₀)₊ gives κ_f, with the factor 2 for the two poles. (e) log(1+E Γ) ≤ E Γ. F and F' vanish at x = 1, since k = k' = 0. Every one of these estimates was also tested separately for 62 convex bodies and five split levels (`region6.py`): no violation.

**(6) The cells.** The λ-intervals of the certificates cover [1,7/3] without a gap; for each of them N runs from 1 to a bound that is certified for the whole λ-interval; the cells in N cover this range. The sign of the multipliers is right: E H_j ≤ 0 and η_j ≥ 0 give E f ≤ m₀ if f ≤ m₀+m₁y+Ση_jH_j on the whole range. The upper end λ_b is used for "≤" (p > 2) and the lower end λ_a for "≥" (p = 1). The additional function C'U−T in step (v) has mean ≤ 0 by step (iii). In (v) the chord bound is needed only on [D₁,D_T], which contains D; log(1+w) is defined, since 1+w ≥ V/v > 0.

**(7) Facts from [A] for n = 5.** r² = 3λ/7, R² = 3λ, q² = λ/7, λ ≤ 7/3; M_5 = 8/(3√3) = 1.53960, Y_5 = 0.81468; eigenvalues k(k+3), so 4(n+2) = 28 and 2n+8 = 18; ν_2 = 1/4, ν_4 = 1/8; ω'(x)² = r₀x²/(r₀+x); c_p with e_p = 3/((p+1)(p+3)), for example c_4 = 3/2. The proofs in [A] are for all n; I had checked them in the audit of n = 4 and compared each statement again.

## 2. Own verification of the computation

`code_audit_A2/verify5.cpp` (own code; `convert5.py` only copies the numbers). Double precision intervals with outward rounding after every operation, second order Taylor forms, bisection; constants from closed formulas. It proves: the constants of Lemma 8 for all β ∈ [0,1]; (4.1) for all a and x; the certificates for N₁, b, b', T, D₁, F on the whole interval of ρ; D₁ > D_T; the chord inequality at both ends; all parts of Section 6 with own values of Λ and κ_f; the covering of all (λ,N).

Result (`verify5.txt`): **235 of 235 entries proved** (68 cells with F, 96 with D₁ > D_T, 39 empty, 31 bounds for N, region I); smallest lower bound of E F: 8.85·10^{−6}; 74468 intervals in x, 7.9·10⁶ in a; 5 s.

Region I: Λ ≥ 160.6, κ_f ≤ 0.00952, ϑ ≥ 0.99622; (F−¼(x−1)²)''/2 ≥ 0.62 on [0.96,1.04]; F > ¼(x−1)² on the rest of [0.65465,1.74069].

*Test of the verifier* (`mutate5.py`): 15 certificates that were changed by 1–20 per cent in the wrong direction are all rejected, and a missing λ-interval is reported.
*The programs of the constructor* were run again in a copy: `verify_n5.py` gives the same output; `p8_n.py` gives the same table. The certificate file of a new run differs in later digits (at most 1.1·10^{−6}, from the linear programming solver).

## 3. Lemmas for single densities

`lemmas5.py`: 20000 random even densities with concave fourth root (single densities, not only means over u): Lemma 6 and Lemma 8 for p = 1, 3, 4, 6, 8, 12 hold, with equality in the extremal cases. C_4 at Φ = φ_B is 1.215, as stated.

## 4. Attack with bodies

`attack5.py`: 200 bodies of revolution in ℝ⁵ and 60 each for n = 3, 4, 6, 7, in isotropic position. (F5), Lemma 6, Lemma 8, Lemma 7 with the numbers of the cell in which the body lies, and Theorem B₅ hold without exception. **E Γ(a,h/N^{1/n}) is negative for every body that I tried**; the largest value of E Γ/(V/v−1) in ten maximisations is −0.07 (it must be < 1). So Theorem B₅ has a very large margin, and there is no sign of a counterexample.

## 5. Novelty

Theorem A₅, Theorem B₅ and Proposition 2 are **new as far as I can tell**. The searches of the same day for Problem 8 cover every dimension (`targets/volume-product-intersection-body/AUDIT.md`, Section 5; `audit_hostile_A.md`, Section 4); seven more arXiv queries at 13:45 PT gave nothing. Known before: the local theorem (Alfonseca, Nazarov, Ryabogin, Yaskin 2021); in this project n = 3, n = 4, n ≥ n₀, and bodies with the symmetry O(p)×O(q). With Theorem A₅ Problem 8 is answered for n = 3, 4, 5 and n ≥ n₀; open: 6 ≤ n < n₀, for bodies without symmetries.
Classical ingredients: Blaschke–Santaló, Brunn–Minkowski, isoperimetric and Faber–Krahn inequality; comparison of marginals by changes of sign; Hensley's bounds for the central section (contained in (F5)).

## 6. Fixes (all minor; no step of the proof changes)

- **F1 (Section 6 (b)).** The bound of Λ needs p = (n−2)/2 ≥ 1, that is n ≥ 4; for n = 3 the sign of p²−p is negative. The file says "p ≥ 1", but the header says that all lemmas are for general n. Write "n ≥ 4" there.
- **F2 (Section 1 or 2).** Say that E Γ may be negative for a body that is not a solution. Then Theorem B₅ is the isoperimetric inequality for this body. In Section 5 (v) add: 1+w ≥ V/v > 0, so log(1+w) is defined.
- **F3 (Section 7, (2)).** (4.1) is verified there in double precision with margins. This is sound, but it is the only part of the proof that is not in interval arithmetic. Refer to `code_audit_A2/verify5.cpp`, which proves (4.1) in interval arithmetic for all a and x.
- **F4 (output `p8_n5.txt`).** "E F >= 1.00000" is a marker: in these λ-intervals every cell is empty or ends in step (iv). Explain it.
- **F5 (certificate file).** A new run of `p8_n.py` gives multipliers that differ in later digits, so another md5. Say that the stored file is the certificate.
- **F6 (proposed sheet text).** On the sheet σ is not normalised; use the mean over S⁴. "essentially at most C'∫(a−1)²" should be: at most C'∫(a−1)² minus a non-negative function of ρ_K.

## 7. Remarks

- *Where the proof loses.* To second order at the ball, with a = 1+α and h/N^{1/n} = 1+ξ, one has Γ = ((n+1)/2)·(α²−(α+ξ)₊²). Lemma 7 keeps α² and only a part of the negative term. Since E α = 0 and E ξ ≥ 0 (Urysohn's inequality E h ≥ N^{1/n}), α+ξ has a mean ≥ 0, so its positive part cannot be small if α+ξ is not small. This fits the observation in Section 4 that E Γ is negative for all tested bodies (n = 3,…,7), and it may be of use for n ≥ 6. E Γ is not negative for every small perturbation of the ball: for narrow dents it is positive to second order, but then at most 10^{−3} times the energy in the tested cases (`second_order.py`). So a much weaker form of the isoperimetric deficit would be enough.
- The statements in Section 8 of [A2] on n = 6 and n ≥ 7 are floating point observations; they are marked as such and were not checked.

## 8. Accepted wording for the sheet

"Let K ⊂ ℝ⁵ be an origin-symmetric convex body whose surface area measure has the density C·vol₄(K∩θ^⊥)⁶ with respect to the Lebesgue measure on S⁴, with a constant C > 0. Then K is an ellipsoid. No smoothness and no closeness to an ellipsoid is assumed. The proof is computer-assisted: it ends with finitely many inequalities between explicit functions of one variable (one region near the ball and 200 cells for two parameters), which are proved in interval arithmetic. The problem stays open for 6 ≤ n < n₀, for bodies without symmetries."

## 9. Files

`code_audit_A2/`: `verify5.cpp`, `convert5.py`, `verify5.txt` (own proof of the computation); `mutate5.py`, `mutate5.txt`; `lemmas5.py`, `lemmas5.txt`; `region6.py`, `region6.txt`; `attack5.py`, `attack5.txt`; `second_order.py`, `second_order.txt`. Run: `python3 convert5.py ../code_A2/p8_n5_certificates.json > c5.txt; g++ -O2 -std=c++17 -frounding-math -ffp-contract=off -o verify5 verify5.cpp; ./verify5 < c5.txt`.
