Curated by Paata Ivanisvili

# Blind reconstruction A2: target `busemann-petty-5-linear`, part A2 (Problem 5 of Busemann and Petty in ℝ⁶)

**Log (Pacific time, 22 December 2026).** 14:17 start; `blind_statements_A2.md` (md5 994535086a28d2c640e75083fa1f2c86) and the allowed files. 14:41 Proposition 2 proved; for Theorem 1 I had the isotropic position, the parameters c, v₀, w₀ and the flux inequality, and I had found numerically that these alone are not enough. **14:42:49 `blind_hints_A2.md` opened (md5 a3240ef64e51fb8af8fa993ed5b0ac30): Theorem 1 is at level 2.** 15:22 all computations for n = 6 verified.
*Disclosure.* At 15:16, before this report was written, I displayed `blind_statements_A3.md`, which should be read only after part A2. At that time the criterion, the search program and the verifiers below existed; nothing from that file is used here. `constructor_A2.md`, `code_A2/`, the sketches and the audits were not opened.

## 0. Verdicts

| Statement | Verdict | Level |
|---|---|---|
| **Theorem 1** (n = 6) | **VALID: proved**, computer-assisted (287 boxes, 5 strips and 1 corner, own search and own interval arithmetic) | 2 |
| **Proposition 2** | **VALID: proved** | 1 |

No correction of the statements. What I took from the hints: the bound (2.5)(c) for h, the inequality (2.5)(b), the use of the gradient forms of several powers of ρ, and that the corner near the ball needs a separate certificate. Different from the hints: other powers of ρ, one-sided certificates near the ball that do not need the values v₀, w₀ and reach up to c = 1.02, and the check of the corner by Taylor's formula.

## 1. Proposition 2

Let g = 1/ρ = ‖·‖_K on S = S^{n−1}. The gauge is convex and homogeneous of degree 1 on ℝⁿ, so its distributional Laplacian is a nonnegative measure. For the restriction g this says Δg+(n−1)g ≥ 0 on S in the sense of distributions:
 (1.1) (n−1)E[ψg] ≥ E⟨∇ψ,∇g⟩ for every Lipschitz function ψ ≥ 0 on S.
Take ψ = (t−ρ)₊ = (t−1/g)₊. It is Lipschitz, because g is Lipschitz and bounded from below by a positive number. Almost everywhere ∇ψ = 1_{ρ<t}g^{−2}∇g, and g^{−2}|∇g|² = |∇log ρ|². As ψg = (t−ρ)₊/ρ, (1.1) is the assertion. ∎

## 2. Solutions: normalization and a priori bounds

Let n ≥ 3 (n = 6 below). E_k = k(k+n−2); f_k is the part of f of degree k; Rf(u) is the mean of f over S∩u^⊥, and (Rf)_k = λ_kf_k with λ_k = 0 for odd k and λ_k = (−1)^{k/2}·1·3⋯(k−1)/((n−1)(n+1)⋯(n+k−3)) for even k. For n = 6: |λ_k| = 3/((k+1)(k+3)) and E_k|λ_k| = 3−3|λ_k|.

**2.1. Position.** The hypothesis is invariant under linear maps. So let ∫_Kx⊗x dx be a multiple of the identity and, after a dilation, Eρ^{n−1} = 1. Put p = ρ^{n−1}, b = Rp. Since |K∩u^⊥| = κ_{n−1}b(u),
 (2.1) h = c/b with a constant c > 0, Ep = Eb = 1.
Put v₀ = Eρⁿ, w₀ = Eρ^{n+2}. The function ρ^{n+2} has no part of degree 2, because ∫_Kx⊗x dx is a multiple of E[ρ^{n+2}w⊗w]. Let X be uniformly distributed in K.

**2.2. The numbers c, v₀, w₀.** By Hölder's inequality v₀ ≥ 1 and w₀ ≥ v₀³. By the Blaschke–Santaló inequality Eρⁿ·Eh^{−n} ≤ 1, and Eh^{−n} = c^{−n}Ebⁿ ≥ c^{−n}. So
 (2.2) 1 ≤ v₀ ≤ cⁿ, v₀³ ≤ w₀, c ≥ 1.
The number q = h(u)|K∩u^⊥|/|K| = q*c/v₀, q* = κ_{n−1}/κ_n (= 16/(5π) for n = 6), is the value at 0 of the density g_u of ⟨X,u⟩/h(u) on [−1,1]. This density is even, and by the Brunn–Minkowski inequality g_u^{1/(n−1)} is concave; so it is non-increasing on [0,1] and q ≥ ½. By Theorem B (B1) of `busemann-petty-5-r3/constructor_A.md`, applied to a solution,
 (2.3) ½ ≤ q ≤ g_n = (2+(n−1)√(n+2))/(2(n+1)).

**2.3. Bounds for h.** For q ∈ [½,g_n] let T₊(q) and T₋(q) be the integrals 2∫₀¹s²f(s)^{n−1}ds for the two functions f with 2∫₀¹f^{n−1} = 1, f(0)^{n−1} = q that are, respectively, linear on [0,1], and constant on [0,1−δ] and linear on [1−δ,1] with f(1) = 0. Then for all u
 (2.4) T₋(q) ≤ E⟨X,u⟩²/h(u)² ≤ T₊(q), so r ≤ h ≤ R with r² = w₀/((n+2)v₀T₊(q)), R² = w₀/((n+2)v₀T₋(q)).
Indeed g_u^{1/(n−1)} minus the first function is concave and vanishes at 0, so it changes its sign at most once, from + to −; g_u^{1/(n−1)} minus the second function is ≤ 0 on [0,1−δ], concave on [1−δ,1] and ≥ 0 at 1, so it changes its sign at most once, from − to +. The integrals of g_u and of the extremal densities agree, hence the second moments are ordered as in (2.4). Moreover E⟨X,u⟩² does not depend on u, so it is E|X|²/n = w₀/((n+2)v₀). Both T₊ and T₋ decrease in q by the same argument. As min ρ = min h and max ρ = max h, also r ≤ ρ ≤ R. Since Eρ^{n−1} = 1, r ≤ 1. With r as a function r(c,v₀,w₀): it increases in c and w₀ and decreases in v₀ (v₀T₊(q*c/v₀) increases in v₀); the same holds for R.
Explicitly, with J_i(β) = ∫₀^βx^i(1−x)^{n−1}dx: q = β/(2J₀), T₊ = J₂/(β²J₀); and with δ = (n/(n−1))(1−1/(2q)): T₋ = 2q[(1−δ)³/3+δ(1/n−2δ/(n+1)+δ²/(n+2))].

**2.4. Pointwise bounds.** At almost every u ∈ S let y = |∇log ρ|², z = |∇log h|², s = ⟨∇log ρ,∇log h⟩, D = 1−ρ/h ∈ [0,1).
 (2.5) (a) s ≥ D, s² ≤ yz; (b) y ≤ ρ²/r²−1; (c) hρ ≤ r²+((ρ²−r²)(R²−r²))^{1/2}.
(a) is Proposition 2 of `constructor_A.md`. (b) Let N be the outer normal at ρ(u)u; then ⟨u,N⟩ = (1+y)^{−1/2}, so r ≤ h(N) = ρ(u)(1+y)^{−1/2}. (c) Let cos α = ⟨u,N⟩; by (b) cos α ≥ r/ρ. Every x ∈ K satisfies |x| ≤ R and η = ⟨x,N⟩ ≤ ρcos α, so ⟨x,u⟩ ≤ ηcos α+sin α(R²−η²)^{1/2}. The right side increases in η for η ≤ Rcos α, so h(u) ≤ F(α) = ρcos²α+sin α·Q, Q = (R²−ρ²cos²α)^{1/2}. As F′(α) = cos α(Q−ρsin α)²/Q ≥ 0, the largest value is attained for cos α = r/ρ; this is (c).

## 3. Certificates

**3.1. The criterion.** Fix integers q₁ = n−1, q₂ = n+2, q₃, …, q_m, and let g₁ = ρ^{q₁}−1, g₂ = ρ^{q₂}−w₀, g_i = ρ^{q_i}−1 (i ≥ 3), ġ_i = q_iρ^{q_i}; so ∇g_i = ġ_i∇log ρ. *Multipliers:* symmetric m×m matrices A, B; vectors d, e ∈ ℝ^m; numbers β, γ ≤ 0, ℓ₁, …, ℓ₄; pairs (t_j,k_j) with k_j ≥ 0. Put
 I = gᵀAg+y·ġᵀBġ+(b−1)dᵀg−b s·eᵀġ+β(b−1)²+γb²z+ℓ₁(ρ^{n−1}−1)+ℓ₂(b−1)+ℓ₃(ρ^{n+2}−w₀)+ℓ₄(ρⁿ−v₀)+Σ_jk_j[(n−1)(t_j−ρ)₊/ρ−y1_{ρ<t_j}].
Since ∇b = −b∇log h and (b−1)_k = λ_kp_k for k ≥ 1, the mean of I is
 (3.1) E I = Σ_{k even}E[g_kᵀM_kg_k]+Σ_jk_j{(n−1)E[(t_j−ρ)₊/ρ]−E[y1_{ρ<t_j}]},
 M₀ = A, M_k = A+E_kB+½λ_k(ε₁dᵀ+dε₁ᵀ)+½E_kλ_k(ε₁eᵀ+eε₁ᵀ)+(β+γE_k)λ_k²ε₁ε₁ᵀ (k ≥ 2), ε₁ = (1,0,…,0)ᵀ.
(All functions are Lipschitz and even. The identity was tested numerically for zonal functions and random multipliers, n = 4, …, 8: `test_identity.py`.)

**Lemma 3.1.** *Suppose that (M) M_k > 0 for k = 4, 6, 8, …, that M₂ > 0 after deletion of the index 2, that A > 0 after deletion of the indices 1, 2; and (U) I < 0 for all numbers ρ, h, y, z, s that satisfy (2.5) and r ≤ ρ ≤ h ≤ R, where b = c/h. Then there is no solution with these numbers c, v₀, w₀.*
*Proof.* (g₂)₂ = 0, and g₁, g₂ have mean 0. So by (M) and Proposition 2 all terms in (3.1) are ≥ 0. This contradicts (U). ∎

**3.2. Elimination of y, z, s.** Let I₀ be the part of I without y, z, s, and Y = ġᵀBġ−Σ_{t_j>ρ}k_j, S = b·eᵀġ. If γ < 0, then for every σ ≥ 0
 (3.2) I ≤ U_σ := I₀−σD+(ρ²/r²−1)·(Y+(S−σ)²/(4|γ|b²))₊.
Indeed −sS ≤ −σD+|S−σ||s| by (2.5)(a), and |S−σ||s|−|γ|b²z ≤ y(S−σ)²/(4|γ|b²), because s² ≤ yz; then use (2.5)(b). If γ = 0 and S ≥ 0, (3.2) holds with σ = S and without the fraction. So (U) follows if for every (ρ,h) some σ ≥ 0 gives U_σ < 0.

**3.3. Boxes.** One set of multipliers is used for a box c₁ ≤ c ≤ c₂, v₁ ≤ v₀ ≤ v₂, w₁ ≤ w₀ ≤ w₂. By 2.3 we may take r = r(c₁,v₂,w₁) and R = R(c₂,v₁,w₂). The number v₀ occurs only in −ℓ₄v₀ ≤ max(−ℓ₄v₁,−ℓ₄v₂).

**3.4. One-sided certificates (small c).** Here g₂ = ρ^{n+2}−1, and ℓ₃(ρ^{n+2}−1), ℓ₄(ρⁿ−1) with ℓ₃, ℓ₄ ≥ 0 replace the terms with w₀ and v₀; the means of these two terms are ≥ 0, because w₀, v₀ ≥ 1. The mean of g₂ is not known any more, so now A > 0 is needed after deletion of the index 1 only. Moreover γ = 0, all t_j < 1, S > 0 on [r,R], and B = NᵀCN with C > 0, where the rows of N span the orthogonal complement of (q₁,…,q_m). So one set of multipliers serves for all v₀ and for all w₀ ∈ [1,w_m], with r = r(1,v₂,1), R = R(c₂,1,w_m), v₂ = min(c₂ⁿ,w_m^{1/3}).
 *Strips* c₁ ≤ c ≤ c₂ with c₁ > 1: (U) is checked as before.
 *The corner* 1 ≤ c ≤ c₀, 1 ≤ w₀ ≤ w_m. In the coordinates ρ, D, c [h = ρ/(1−D), b = c(1−D)/ρ] the function U = I₀−SD+(ρ²/r²−1)Y₊ vanishes at (1,0,1). (ġ(1) = (q_i) is in the kernel of B, and t_j < 1.) With ℓ₂ = (n−1)ℓ₁+(n+2)ℓ₃+nℓ₄ also ∂_ρU = 0 there. *If U < 0 at all other points of the domain, then a solution with these parameters is a ball:* E I ≥ 0 and I ≤ U ≤ 0 give U = 0, hence ρ = 1, almost everywhere. Near (1,0,1), U = ∂_DU(1,0,1)·D+ℓ₂(c−1)+½ζᵀHζ with ζ = (ρ−1,D,c−1) and a value H of the Hessian on the segment. So it is enough that ∂_DU(1,0,1) < 0, ℓ₂ < 0, H_ρρ < 0, and that the mixed terms are dominated: |H_ρcx(c−1)| ≤ ½θ₁x²+H_ρc²(c−1)²/(2θ₁), and the same for H_ρD, with θ₁+θ₂ < |H_ρρ|; the terms with D², (c−1)², D(c−1) are bounded by the linear ones in a small neighbourhood.

**3.5. The matrices for all k.** For k ≤ 40 the matrices are rational, and positivity is checked by exact elimination. For k ≥ 42 =: k₁ and n = 6: |λ_k| ≤ |λ_{k₁}|, E_k|λ_k| ∈ [3−3|λ_{k₁}|,3], B ≥ 0. So M_k ≥ A+E_{k₁}B+½λ(…)+½μ(…)−(|β|λ_{k₁}²+3|γ||λ_{k₁}|)ε₁ε₁ᵀ with λ = λ_k, μ = E_kλ_k of the same sign. The right side is affine in (λ,μ), and it is positive definite at the 2·4 corners of the two rectangles.

## 4. The computation

*Programs* (`code_blind_A2/`, all written for this report): `search.py` (semidefinite programming, not part of the proof), `ival.py` (interval arithmetic, outward rounding after every operation, with first and second derivatives), `verify.py` (boxes), `verify_near.py` (corner and strips), `cover.py` (covering, exact rational arithmetic).

- *Condition (U).* The domain in the plane (ρ,D) is divided into cells. On each cell σ is a constant, and U_σ is bounded by the mean value formula in ρ, D, c, w₀ with interval enclosures of the derivatives. Cells outside (2.5)(c) are dropped; the others are divided until the bound is negative. The numbers r, R are replaced by rational lower and upper bounds, from exact values of J₀, J₂ and 3.14159265358979 < π < 3.14159265358980.
- *A priori ranges.* r ≤ 1 and (2.3) give c < 1.36: r² ≥ v₀²/((n+2)T₊(q)) = (q*c)²/((n+2)q²T₊(q)), and q²T₊(q) = J₂/(4J₀³) increases with β, because β²J₀ ≥ 3J₂. And w₀ = E[ρ³ρ^{n−1}] ≤ R³ ≤ (R/r)³ < 3.9.
- *Results.*

| Part | Parameters | Certificates | Verified |
|---|---|---|---|
| corner | 1 ≤ c ≤ 1.0025, w₀ ≤ 1.03 | 1 (powers 5, 8, −8, 14) | yes, 5280 cells |
| strips | 1.0025 ≤ c ≤ 1.008, w₀ ≤ 1.03; 1.008 ≤ c ≤ 1.02, w₀ ≤ 1.047 | 5 (the same powers) | yes, 108 intervals in c, 275 115 cells |
| boxes | the rest of 1 ≤ c ≤ 1.36, w₀ ≤ 3.9 | 287 (powers 5, 8, −4: 282; 5, 8, −3, 12: 3; 5, 8, −8, 14: 2) | yes, 195 492 cells |
| covering | all (c,v₀,w₀) with (2.2), (2.3), r < 1 | 1276 cells in (c,w₀) | no uncovered cell |

The verification takes about one minute on two cores. Every box is verified with an additional margin of 10⁻⁹ in c, v₀, w₀, and the covering uses this margin. Files: `certs_n6.json` (md5 e54a867d05f497be0706ad2e9380c81b), `near_n6.json` (44d9bdaef3d3c0c33b24978a55e2e802), `strips_n6.json` (1355522953580e36aa16aceac2865692); outputs `verify_n6.txt`, `verify_near_n6.txt`, `cover_n6.txt`.

## 5. Proof of Theorem 1

Let K ⊂ ℝ⁶ satisfy the hypothesis. By 2.1 we may assume the position and the normalization there. By Section 2 and the a priori ranges, (c,v₀,w₀) is a point of the region that is covered in Section 4. If it lies in a box or in a strip, Lemma 3.1 (in the version of 3.4 for the strips) gives a contradiction. So it lies in the corner, and by 3.4 K is a ball. The original body is a linear image of a ball. ∎

## 6. Remarks

1. *Where the hypotheses are used.* The equation: (2.1), (2.3), the constancy of q, and b = Rp. Convexity: Proposition 2, (2.4), (2.5). Symmetry: central sections, ρ and h even.
2. *Imported theorems:* Brunn–Minkowski, Blaschke–Santaló, Theorem B (B1) of `busemann-petty-5-r3` (its proof is elementary; I proved the same inequality in the blind reconstruction of that target), Proposition 2 of `constructor_A.md`, the multipliers of the spherical Radon transform.
3. *Is the statement trivial?* No. The ball is a solution, so there is no strict certificate at (c,v₀,w₀) = (1,1,1); this is why the corner needs its own argument. In the plane the statement is false (Radon curves).
4. *Other dimensions.* The programs work for every n ≥ 6 without changes. The runs for n = 7 and n = 8 are reported in `blind_reconstruction_A3.md`. For n ≤ 5 the numbers E_k|λ_k| are unbounded, and the one-sided certificates of 3.4 need an additional inequality.
5. *Limits.* The proof depends on the correct rounding of the basic operations in double precision and on the programs named above. They were not compared with the constructor's programs.
6. *Literature.* No new search for this report. The searches of the same day (arXiv interface, 13:10 and 13:46 PT) returned for Problem 5 only the local theorem of Alfonseca, Nazarov, Ryabogin and Yaskin (arXiv:2101.08384); no result for a fixed dimension without symmetry was found. No text from a public copy of this repository was seen.
