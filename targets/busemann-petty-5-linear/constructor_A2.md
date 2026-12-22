Curated by Paata Ivanisvili

# Problem 5 of Busemann and Petty in dimension six (problem N112), part A2

Constructor A, target `busemann-petty-5-linear`. Tuesday 22 December 2026, started 12:00 PT. Independent of the file `constructor_A.md` (n ≥ n₀), except for Proposition 2 there, whose short proof is repeated.

**Status: PROVED WITH COMPUTER ASSISTANCE (interval arithmetic) for n = 6. The reduction to finitely many inequalities (Sections 1–6, for every n) is proved by hand; the inequalities are verified by the programs of Section 7, for n = 6 only. Not yet audited.**

> **Theorem 1.** Let K = −K ⊂ ℝ⁶ be a convex body such that h_K(u)·|K∩u^⊥| = C for all u ∈ S⁵, with a constant C. Then K is an ellipsoid.
>
> **Proposition 2 (every convex body, every n ≥ 2).** Let 0 be in the interior of K, ρ its radial function, y = |∇log ρ|² on S^{n−1}. For every t > 0: (n−1)·E[(t−ρ)₊/ρ] ≥ E[y; ρ < t]. For a ball from which disjoint caps are cut off this is an equality for all t up to the radius.
>
> **Proposition 3 (certificates).** If numbers with the properties (S) and (P) of Section 5 exist for an interval [c₁,c₂] and two radii r < R, then there is no solution in the normalization of Section 1 with parameter c ∈ [c₁,c₂] and r ≤ h ≤ R. If they have the properties (S), (P′) of Section 6, the only such solution is the unit ball.

**Idea.** On the sphere let D = 1−ρ/h. We know ⟨∇log ρ,∇log h⟩ ≥ D, and |∇log ρ| is bounded in the mean by Proposition 2: this is the new ingredient. For a solution 1/h is the Radon transform of p = ρ^{n−1}, hence very smooth, so |∇log h| is small in the mean, by the size of p−1. So D is small in the mean, and ρ ≈ h ≈ const. In fixed dimension all constants matter; the best combination of these facts is a semidefinite programme. We take its (approximate) solutions as multipliers and verify the resulting inequalities rigorously.

---

# 1. Normalization

S = S^{n−1}, E = mean over S, ∇ = gradient on S, Rf(u) = mean of f over S∩u^⊥, κ_m = volume of the unit ball of ℝ^m, λ_l = l(l+n−2). R multiplies spherical harmonics of even degree l by ν_l = (−1)^{l/2}∏_{j=1}^{l/2}(2j−1)/(n−3+2j), odd degrees by 0. f_l is the part of degree l of f.

Let K be a solution. Linear images of K are solutions. We choose the linear image for which 𝔼⟨X,u⟩² = τ² does not depend on u ∈ S (X uniform in K), and then a dilation with Eρ^{n−1} = 1. Put

 p = ρ^{n−1}, b = Rp, W = ρ^{n+2}, v₀ = Eρⁿ, EW = (1+w)v₀³.

As |K∩u^⊥| = κ_{n−1}Rp(u), the equation is h = c/b with a constant c. Then:

(1.1) Ep = Eb = 1. (1.2) W₂ = 0, because ∫_K x⊗x dx = (n+2)^{−1}∫_S ρ^{n+2}u⊗u du is a multiple of the identity. (1.3) τ² = EW/((n+2)v₀) = (1+w)v₀²/(n+2). (1.4) 1 ≤ v₀ ≤ cⁿ, w ≥ 0, c ≥ 1, min h ≤ 1, max h ≥ c.

*Proof of (1.4).* v₀ ≥ 1 by Jensen's inequality, w ≥ 0 by Hölder's inequality (v₀ ≤ (Ep)^{2/3}(EW)^{1/3}). By the inequality of Blaschke and Santaló E h^{−n}·Eρⁿ ≤ 1, so 1 = (Eb)ⁿ ≤ Ebⁿ = cⁿEh^{−n} ≤ cⁿ/v₀. Hence c ≥ 1. min h = min ρ ≤ 1 because Ep = 1, and max h = c/min b ≥ c because Eb = 1. ∎

# 2. A priori bounds

**Lemma 2.1.** *Let g: [0,1] → [0,1] be concave and nonincreasing, g(0) = 1, I = ∫₀¹g^{n−1}, V = I^{−1}∫₀¹t²g^{n−1}dt. Then 1/n ≤ I ≤ 1 and V_♭(I) ≤ V ≤ V_♯(I). Here V_♯(I) is the value of V for the function 1−st with the same I, and V_♭(I) the value for the function that is 1 on [0,a] and linear on [a,1] with value 0 at 1, with the same I. Both are nondecreasing in I.*

*Proof.* g ≥ 1−t gives I ≥ 1/n. Let g₁ = 1−st have the same I. g−g₁ is concave and 0 at t = 0, so it is ≥ 0 on some [0,t₀] and ≤ 0 on [t₀,1]; the integral of g^{n−1}−g₁^{n−1} is 0, so ∫(t²−t₀²)(g^{n−1}−g₁^{n−1}) ≤ 0, that is V ≤ V_♯(I). Let g₂ be the second function. g−g₂ is ≤ 0 on [0,a], concave on [a,1] and ≥ 0 at 1, so it changes its sign at most once, from − to +, and V ≥ V_♭(I). Monotonicity: for s < s′ the quotient ((1−st)/(1−s′t))^{n−1} is increasing in t, and for a < a′ the quotient of the two functions of the second family is nondecreasing in t; so the mean of t² is monotone. ∎

Let f_u be the density of ⟨X,u⟩; it lives on [−h(u),h(u)], is even, and f_u^{1/(n−1)} is concave there (Brunn). By the equation f_u(0)h(u) = |K∩u^⊥|h(u)/|K| = χ := κ_{n−1}c/(κ_nv₀) for all u. Lemma 2.1 for g(t) = (f_u(h(u)t)/f_u(0))^{1/(n−1)}, for which I = 1/(2χ) and V = τ²/h(u)², gives for all u

 (2.1) (1+w)v₀²/((n+2)V_♯(I)) ≤ h(u)² ≤ (1+w)v₀²/((n+2)V_♭(I)), I = κ_nv₀/(2κ_{n−1}c).

# 3. The pointwise inequalities

Let 0 < r ≤ min h and R ≥ max h (then r ≤ ρ ≤ h ≤ R). Put φ = log ρ, ψ = log h, y = |∇φ|², z = |∇ψ|², s = ⟨∇φ,∇ψ⟩, D = 1−ρ/h. At almost every v ∈ S:

 (3.1) s ≥ D, s² ≤ yz; (3.2) y ≤ A² := ρ²/r²−1; (3.3) h ≤ H(ρ) := r²/ρ+((1−r²/ρ²)(R²−r²))^{1/2}.

*Proof.* Let h and ‖·‖_K be differentiable at v; X = h v+∇h ∈ K and ξ = ρ^{−1}v+∇(1/ρ) = ρ^{−1}(v−∇φ) ∈ K° are their gradients in ℝⁿ. ⟨X,ξ⟩ ≤ 1 means (h/ρ)(1−s) ≤ 1, which is (3.1). ξ = N/h(N), where N is the outer normal of K at the boundary point ρ(v)v; so ρ^{−2}(1+y) = h(N)^{−2} ≤ r^{−2}: (3.2). Finally K lies in the ball RB and in the half-space ⟨x,N⟩ ≤ d := h(N), with cos∠(v,N) = d/ρ and r ≤ d ≤ ρ. If ϑ = arccos(d/R) and α = arccos(d/ρ) ≤ ϑ, the maximum of ⟨x,v⟩ over this set is R cos(ϑ−α), and ϑ−α is nondecreasing in d, because −(R²−d²)^{−1/2}+(ρ²−d²)^{−1/2} ≥ 0. So h(v) ≤ R cos(ϑ−α) at d = r, which is H(ρ). ∎

**Proof of Proposition 2.** The function ‖x‖_K is convex and homogeneous of degree 1. Hence q = 1/ρ satisfies Δq+(n−1)q ≥ 0 on S in the sense of distributions, that is, (n−1)E[Fq]−E⟨∇F,∇q⟩ ≥ 0 for all Lipschitz functions F ≥ 0. Take F = (t−ρ)₊. Then −⟨∇F,∇q⟩ = −1_{ρ<t}|∇ρ|²ρ^{−2} = −1_{ρ<t}y. If caps are cut off from a ball of radius r₁, q is linear in each cap, F with t ≤ r₁ vanishes outside of the caps, and there is equality. ∎

# 4. The spectral side

Let a₀ = n−1, a₁ = n+2, a₂, a₃ integers, g_i = ρ^{a_i}−1, ġ_i = a_iρ^{a_i}, g = (g₀,…,g₃), ġ = (ġ₀,…,ġ₃); so ∇g_i = ġ_i∇φ, g₀ = p−1, g₁ = W−1. As b = c/h, ∇b = −b∇ψ. Let e = (1,0,0,0)ᵀ.

**Lemma 4.1.** *Let T⁰, T¹ be symmetric 4×4 matrices, σ, τ ∈ ℝ⁴, η, Z ∈ ℝ. The mean of*

 gᵀT⁰g+y·ġᵀT¹ġ+2(b−1)σᵀg−2bs·τᵀġ+η(b−1)²−Zb²z

*is Σ_{l even}Σ_kG_{l,k}ᵀM_lG_{l,k}, where G_{l,k} is the vector of the coefficients of g with respect to an orthonormal basis (Y_{l,k})_k of the harmonics of degree l, and for l ≥ 2*

 M_l = T⁰+λ_lT¹+ν_l(eσᵀ+σeᵀ)+λ_lν_l(eτᵀ+τeᵀ)+(ην_l²−Zλ_lν_l²)eeᵀ, *while M₀ = T⁰.*

*Proof.* All functions are even and Lipschitz, b−1 has the coefficients ν_l(G_{l,k})₀, and E⟨∇f,∇f′⟩ = Σλ_l⟨f_l,f′_l⟩. −2bs τᵀġ = 2⟨∇b,∇(τᵀg)⟩, b²z = |∇b|². ∎

By (1.1) and (1.2), (G_{0,k})₀ = 0 and (G_{2,k})₁ = 0.

# 5. Certificates

*Data:* c₁ ≤ c₂; 0 < r < R; T⁰, T¹, σ, τ, η, Z > 0 as in Lemma 4.1; affine functions μ₁(c), μ₂(c); finitely many numbers ω_j ≥ 0, α_j, κ_j; finitely many nodes t_j with weights k_j ≥ 0. For ρ ∈ [r,R], h ∈ [ρ,H(ρ)], c ∈ [c₁,c₂] put b = c/h, D = 1−ρ/h, A² = ρ²/r²−1 and

 Φ = gᵀT⁰g+2(b−1)σᵀg+η(b−1)²+Σ_jω_j(g₀−α_jg₁+κ_j)²−μ₁(c)g₀−μ₂(c)(b−1)+((n−1)/ρ)Σ_jk_j(t_j−ρ)₊,
 K_y = ġᵀT¹ġ−Σ_{t_j>ρ}k_j, K_s = −2bτᵀġ.

(At ρ = t_j both one-sided values of K_y are considered.)

**(S)** The matrices M_l, l = 4,6,8,…, are positive definite; M₂+(Σω_j)eeᵀ is positive definite after removal of row and column 1; T⁰ is positive definite after removal of row and column 0.

**(P)** For all such ρ, h, c there is θ ≥ 0 with Φ−θD < 0 and Φ−θD+A²·(K_y+(K_s+θ)²/(4Zb²)) < 0.

**Proof of Proposition 3, first part.** Let K be a solution as in Section 1 with c ∈ [c₁,c₂], r ≤ h ≤ R. Consider the function on S

 Ψ = Φ+K_y y+K_s s−Zb²z.

*(i) EΨ ≥ 0.* The terms with μ₁, μ₂ have mean 0 by (1.1). The terms with k_j have mean Σk_jE[(n−1)(t_j−ρ)₊/ρ−1_{ρ<t_j}y] ≥ 0 by Proposition 2 (∇ρ = 0 almost everywhere on {ρ = t_j}). E(g₀−α_jg₁+κ_j)² ≥ ‖p₂‖² = Σ_k(G_{2,k})₀², because W₂ = 0. The other terms are those of Lemma 4.1. So by (S), and by (G_{0,k})₀ = 0, (G_{2,k})₁ = 0, EΨ ≥ Σ_{l≥4}(…)+(degree 2 with Σω_j added)+(degree 0) ≥ 0.

*(ii) Ψ < 0 almost everywhere.* By (3.1), for every θ ≥ 0
 K_y y+K_s s−Zb²z ≤ K_y y+(K_s+θ)s−θD−Zb²z ≤ y(K_y+(K_s+θ)²/(4Zb²))−θD,
because (K_s+θ)s ≤ |K_s+θ|(yz)^{1/2} ≤ y(K_s+θ)²/(4Zb²)+Zb²z. As 0 ≤ y ≤ A², Ψ ≤ Φ−θD+max{0, A²(K_y+(K_s+θ)²/(4Zb²))}, and (P) applies: ρ ∈ [r,R], h ∈ [ρ,H(ρ)] by Section 3. (i) and (ii) contradict each other. ∎

# 6. Near the ball

For the ball Ψ = 0, so (P) is impossible for c = 1. We use certificates with c₁ = 1, T¹ = 0, μ₁(1) = μ₂(1) = 0, κ_j = 0, and for a number δ > 0 with t_j ≤ 1−δ for all j the condition

**(P′)** (P) holds outside of the box N = {|ρ−1| ≤ δ, 0 ≤ D ≤ δ, 0 ≤ c−1 ≤ δ}. In N, as functions of (ρ,D,c) (h = ρ/(1−D), b = c(1−D)/ρ): K_s < 0; ∂_D(Φ+K_sD) < 0; and the Hessian of (ρ,c) ↦ Φ|_{D=0} is negative definite.

**Proof of Proposition 3, second part.** In N there are no terms with k_j, so K_y = 0, and (ii) with θ = −K_s > 0 gives Ψ ≤ Φ+K_sD ≤ Φ|_{D=0}. At ρ = 1, D = 0, c = 1 all g_i and b−1 vanish, and so do μ₁, μ₂; hence Φ|_{D=0} vanishes there together with its first derivatives. So Φ|_{D=0} ≤ 0 in N, and Ψ ≤ 0 with equality only for ρ = 1, D = 0, c = 1. Outside of N, Ψ < 0. As EΨ ≥ 0 by (i), ρ = h = 1 almost everywhere, and K is the unit ball. ∎

# 7. The verification

**7.1. (S) for infinitely many degrees.** The programme checks l ≤ L (L = 3000, for the certificates of Section 6 L = 400) one by one. For l > L: |ν_l| decreases and λ_l increases. If T¹ ≠ 0, M_l/λ_l is T¹ plus terms with the factors 1/λ_l, ν_l/λ_l, ν_l, ν_l²/λ_l, ν_l²; these factors are replaced by intervals that contain them for all l > L. If T¹ = 0: |λ_lν_l| ≤ Λ, where Λ = 3 for n = 6, because λ_l|ν_l| = 3l(l+4)/((l+1)(l+3)), and Λ = λ_L|ν_L| for n ≥ 7, because then λ_{l+2}|ν_{l+2}|/(λ_l|ν_l|) = (l+2)(l+n)(l+1)/(l(l+n−2)(l+n−1)) < 1 for l ≥ 2. M_l is affine in the number λ_lν_l, so it is enough to take λ_lν_l = ±Λ and intervals for ν_l, ν_l², λ_lν_l². Positive definiteness is checked by elimination in interval arithmetic.

**7.2. (P) and (P′).** In the variables (ρ,D,c) the domain is r ≤ ρ ≤ R, 0 ≤ D ≤ 1−ρ/H(ρ), c₁ ≤ c ≤ c₂. It is divided at the nodes t_j and then adaptively into boxes. In each box θ is a constant, and the two functions of (P) are bounded by the mean value theorem, with interval enclosures of the first derivatives (automatic differentiation). δ is found by halving. Arithmetic: IEEE double precision with directed rounding (`verify.cpp`). The multipliers are the double precision numbers printed in the file `certs_n6.txt` (124 blocks, exponents a = (5,8,−3,12)); how they were found (`search.py`) is irrelevant for the proof.

**7.3. The parameters.** For a solution (c,v₀,w) satisfy (1.4), and (2.1) gives r and R. So c ≤ R/r·min h ≤ max(V_♯/V_♭)^{1/2}. Moreover v₀ ≤ ((n+2)/3)^{1/2}, because V_♯ ≤ 1/3 and min h ≤ 1; and for given v₀, w is bounded by (2.1) and min h ≤ 1. The set of (v₀,w) is divided into cells of size 0.003. For each interval [c₁,c₂] and each cell, (2.1) and the monotonicity in Lemma 2.1 give r, R for the whole cell. The cell is empty if r > 1 or R < c₁, by (1.4). It is also empty if (1+w)v₀³ > A+B+Cv₀, where A+Bx^{n−1}+Cxⁿ−x^{n+2} is the function of this form with a double zero at some ξ < R and a zero at R: by the rule of Descartes it has no other positive zeros, so it is ≥ 0 on (0,R], and its mean at x = ρ is A+B+Cv₀−EW. All other cells are covered by a verified certificate for an interval that contains [c₁,c₂] and with r_cert ≤ r, R_cert ≥ R (a certificate for r_cert, R_cert applies to all solutions with r_cert ≤ h ≤ R_cert). This is done by `check_cover.py` in interval arithmetic.

**7.4. Result.**

| n | certificates | of these near the ball (c₁ = 1) | boxes in 7.2 | cells in 7.3 | of these empty by the rule of Descartes | result |
|---|---|---|---|---|---|---|
| 6 | 124 | 2, for 1 ≤ c ≤ 1.008 | 57 695 | 156 062 | 64 002 | all verified, all cells covered |

Here max(V_♯/V_♭)^{1/2} ≤ 1.58757. Outputs: `verify_n6.txt`, `cover_n6.txt`. The largest upper bound for the functions in (P) over all boxes is −4·10⁻¹² (boxes close to the ball); directed rounding is used throughout. Commands: `g++ -O2 -frounding-math -ffp-contract=off -o verify verify.cpp; ./verify < certs_n6.txt > verify_n6.txt; python3 check_cover.py verify_n6.txt` (less than one second, and about one minute).

So a solution in the normalization of Section 1 is the unit ball, and Theorem 1 follows. ∎

# 8. Remarks and checks

1. *Where the equation is used:* h = c/b, b = Rp; it enters in (2.1) and in Lemma 4.1. *Where convexity is used:* Sections 2 and 3, Proposition 2.
2. *The plane.* For n = 2 there are non-elliptic solutions (Radon curves). There |ν_l| = 1, the term −Zλ_lν_l² is not compatible with (S), and no certificate exists.
3. *Other dimensions (numerical evidence only, nothing is claimed).* Sections 1–7 and the programs are written for all n ≥ 6. For n = 7, 8, 10 the semidefinite programme had solutions with room to spare at all 15 parameter points tried in each dimension (the admissible R was larger than the needed one by at least 0.05), and the first certificates for n = 7 are verified; the complete run for n = 7 is not finished. For n ≤ 5 the certificates of Section 6 need a change, because λ_l|ν_l| is not bounded. For n = 5 certificates of Section 5 exist at all points tried with c ≥ 1.01, but near the ball the best modified programme so far has a slightly negative margin. For n = 4 it is clearly negative there. For n = 3 the term −Zλ_lν_l² is unbounded, and another idea is needed.
4. *Floating-point checks* (`code_A2/check_ingredients.py`, `code_A2/check_certificates.py`): for three bodies of revolution in ℝ⁶ and ℝ⁷, (3.1), Proposition 2 (with equality for the ball with two caps cut off), the series for Rp against a direct integration, and E⟨∇p,∇b⟩ = Σλ_lν_l‖p_l‖². With an independent implementation of Ψ and M_l: the matrices in (S) are positive for l ≤ 2000 (smallest eigenvalue 3·10⁻⁶ after scaling to unit diagonal); Ψ < 0 at 4000 random points (ρ,h,c) per certificate with 36 choices of (y,z,s) each (largest value −1.1·10⁻⁷); near the ball Ψ ≤ −0.019((ρ−1)²+(b−1)²+(c−1)²) at 8·10⁵ random points per certificate; and EΨ > 0 for six isotropic convex bodies of revolution in ℝ⁶, which are not solutions (part (i) of the proof does not use the equation), for all 124 certificates.
5. *A consequence of Proposition 2 for small amplitude, all n ≥ 11.* If ρ and h are uniformly close to 1, then in first order (n−1)E(log h−log ρ)+Es ≥ Ey (test function h−ρ), E(log h−log ρ) ≤ Es, and Es ≤ (n−1)|ν₆|Ey if there is no degree 2. So 1 ≤ n(n−1)|ν₆| = 15n/((n+1)(n+3)), which is false for n ≥ 11. This is a sketch and is not used.

# 9. Credit, novelty, literature

The question is from Busemann and Petty (Math. Scand. 4 (1956), 88–94). The local theorem (bodies close to a ball, n ≥ 3) is due to Alfonseca, Nazarov, Ryabogin and Yaskin (Adv. Math. 390 (2021), 107920); it is not used here, Section 6 treats an explicit neighbourhood. The use of f_u(0)h(u) = const with Hensley's bound is in the sheet, item (x)(c); (2.1) is the sharp form. The choice of a position that controls degree 2, and the emphasis on ν₄, ν₆, come from the coordinator's note `/tmp/coord/N112_linear.md`. New as far as I can tell: Proposition 2 in this use, the certificates, Theorem 1.

# 10. What an auditor should attack hardest

1. Section 5 (i): the mean of the terms with k_j and ω_j; that (G_{2,k})₁ = 0 needs the isotropic position, and that c, v₀, w are those of this position.
2. Lemma 2.1 and the direction of the monotonicity used for whole cells in 7.3.
3. (3.3), and that h ∈ [ρ,H(ρ)] with r_cert ≤ min h, R_cert ≥ max h (H is monotone in r and R).
4. 7.1: the tail l > L, in particular Λ.
5. The programs: an independent implementation of (S) and (P) for the numbers in `certs_n6.txt`, and an independent covering of the (c,v₀,w)-domain.

# Errata after the audit (22 December 2026, 15:33 PT)

The text above is unchanged (md5 ee9d4c6e8a2413e950cd8a688840c312). No step of the proof changes.

1. Theorem 1 is computer-assisted; read "Theorem 1 (computer-assisted)".
2. Section 8, item 2 (the plane): the reason given there is wrong, because T¹ can compensate the term −Zλ_lν_l². Correct: Radon curves are solutions, so by Proposition 3 there is no certificate for their parameters.
3. `code_A2/check_cover.py`: `vmax=float((C2**n).b)` rounds to nearest, so vmax can be smaller than c₂ⁿ by one unit in the last place. Read `vmax=float((C2**n).b)*(1+1e-14)`. The audit ran the program with this change: same output (156 062 cells, all covered).
4. Section 9: the file in /tmp is a working note of this project; it is not a reference.
