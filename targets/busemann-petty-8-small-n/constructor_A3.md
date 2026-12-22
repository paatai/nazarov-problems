Curated by Paata Ivanisvili

# N113: the eighth Busemann–Petty problem has a positive answer in ℝ⁶

**Target:** busemann-petty-8-small-n. **Constructor pass A, part 3.** 22 December 2026, started 13:10 PT. Continues `constructor_A.md` (n = 4, called [A]) and `constructor_A2.md` (n = 5, called [A2]) of this folder. Lemmas of [A] and [A2] that are used here are stated there for all n ≥ 3; they are quoted in Section 3.

**STATUS: PROVED for n = 6** (all origin-symmetric convex bodies in ℝ⁶, no smoothness, no closeness to the ball), with a finite computation, checked a second time by an independent program in interval arithmetic. For n = 6 the method of [A2] is not enough. New: (1) a *master inequality* for solutions with free functions (Proposition 3); it contains Proposition 2 of [A2] and removes most of the loss at steep points of the boundary; (2) in the energy the inradius is replaced by a radius close to that of the ball of the same volume (Lemma 10); (3) the parts of degree 2 of functions with rare large values are bounded linearly in these values (Lemma 11); (4) a large value of ρ on a small set forces a large support function on a much larger set (Lemma 12). All lemmas are stated for general n. **Not claimed:** anything for n ≥ 7 (Section 8), anything on Problem 5.

## 1. Claim

*Notation* as in [A2]: K ⊂ ℝⁿ is an origin-symmetric convex body, A_K(u) = |K∩u^⊥|, S_K the surface area measure, S(K) its total mass, du = nκ_nσ the Lebesgue measure on S^{n−1}, E the mean with respect to σ; ρ, h the radial and the support function; f_k the part of degree k of f, H_k the space of harmonics of degree k; R f(u) the mean of f over S^{n−1}∩u^⊥. K is normalised by a dilation:

(1.1)  Eρ^{n−1} = 1; a = A_K/κ_{n−1} = R(ρ^{n−1}), t = a−1, V = S(K)/(nκ_n), N = Eρⁿ = |K|/κ_n, v = N^{(n−1)/n}, s₀ = N^{1/n}, x = h/s₀.

So E a = 1, E t = 0. For almost every w ∈ S^{n−1} let ν(w) be the outer normal at the boundary point ρ(w)w, and α(w) the angle between w and ν(w). Then

(1.2)  sec α = (1+|∇log ρ|²)^{1/2}, h(ν(w)) = ρ(w)cos α(w), and S_K is the image of the measure nκ_nρ^{n−1}sec α dσ under ν.

> **Theorem A₆.** Let K ⊂ ℝ⁶ be an origin-symmetric convex body whose surface area measure is absolutely continuous with respect to du and has the density C·A_K(u)⁷ for almost every u ∈ S⁵, C > 0 a constant. Then K is an ellipsoid.
>
> **Proposition 3 (master inequality, all n ≥ 3).** Let K satisfy (1.1) and dS_K = C·A_K^{n+1}du. Let M be a bounded function of a, and P ≥ 0, γ bounded functions of x such that for almost every u, with a = a(u), x = x(u),
>  (H) a^{n+1}(1−x+P(x)) + (1−x^{−n})/n ≤ M(a) − γ(x).
> Then 1+E Ψ ≤ v·(1+E M(a)−E γ(x)), where Ψ = ρ^{n−1}(sec α−1) + ρ^{n−1}sec α·P(ρ cos α/s₀).

The hypothesis of Theorem A₆ is invariant under linear maps ([A], Section 2). So we may assume that K is isotropic, and it is enough to show: **(1.3) an isotropic K ⊂ ℝ⁶ with (1.1) and dS_K = C·A_K⁷du is the unit ball.**

## 2. Proof of Proposition 3

Let A = E a^{n+1}. Then dS_K = nκ_nV(a^{n+1}/A)dσ. As in [A2], Section 2: N = (1/(nκ_n))∫h dS_K = V·E[h a^{n+1}]/A, so X := E[x a^{n+1}] = (v/V)A; and E x^{−n} ≤ 1 by the Blaschke–Santaló inequality.

(i) *X ≥ 1.* By the inequality of the arithmetic and geometric means a^{n+1}x+x^{−n}/n ≥ ((n+1)/n)aⁿ, so X ≥ ((n+1)/n)E aⁿ−1/n ≥ 1, because E aⁿ ≥ (E a)ⁿ = 1.
(ii) *X ≤ A,* since V ≥ v by the isoperimetric inequality.
(iii) Let π = E[a^{n+1}P(x)]/A ≥ 0 and e = E M(a)−E γ(x). The mean of (H) is A−X+πA+(1−E x^{−n})/n ≤ e, so e₀ := A(1+π)−X ≤ e. By (ii) e₀ ≥ 0, and by (i) V(1+π)/v = A(1+π)/X = 1+e₀/X ≤ 1+e₀ ≤ 1+e.
(iv) By (1.2) V = E[ρ^{n−1}sec α], and Vπ = (1/(nκ_n))∫P(h/s₀)dS_K = E[ρ^{n−1}sec α·P(ρ cos α/s₀)]. With Eρ^{n−1} = 1: V(1+π) = 1+E Ψ. ∎

*Remark.* P = 0, M−γ = Γ gives Proposition 2 of [A2]. Near a = x = 1 the left side of (H) with P = 0 has room for x < 1, and P uses it: where the boundary is steep, h(ν) = ρ cos α is small and P is large.

## 3. Facts from [A] and [A2] for isotropic K with (1.1)

Let λ = Eρ^{n+2}/Eρⁿ, s = √λ/N, q² = λ/(n+2), r = √3·q, R = ((n+1)λ/2)^{1/2}, y(x) = x^{n−1}−1, Q(x) = x^{n+2}−1, d₂ = dim H₂ = (n−1)(n+2)/2, ν₂ = 1/(n−1), ν₄ = 3/((n−1)(n+1)).

(F1) E y(ρ) = 0 and Q(ρ)₂ = 0. (F2) r ≤ h, r ≤ ρ ≤ R. (F3) 1 ≤ N ≤ √λ, so s ≥ 1; 1 ≤ λ ≤ (n+2)/3.
(F4) Eρ^{n+p} ≤ c_pλ^{p/2}N for p > 2, Eρ^{n+1} ≥ c₁λ^{1/2}N; and the same with c_p replaced by the constants A_p+l_ps (p > 2), A₁−l₁s of [A2, Lemma 8], l_p ≥ 0.
(F5) Y_n/s ≤ a ≤ M_n/s. (For n = 6: Y₆ = 0.80159…, M₆ = 1.57429….) (F6) h(u) ≥ q·χ_*(a(u)s), χ_* ≥ √3 the nondecreasing step function of [A2, Lemma 6].
(F7) E t² ≤ ν₄²E y² + (ν₂²−ν₄²)‖y₂‖², y = y(ρ) ([A, Lemma 5]).
(F8) The eigenvalues of −Δ on even functions are 0, 2n, 4(n+2), …; so for an even Lipschitz function f, E|∇f|² ≥ 4(n+2)(E f²−(E f)²) − (2n+8)‖f₂‖².

## 4. Three lemmas

**Lemma 10 (effective inradius).** *Let P ≥ 0 be nonincreasing, 0 < s_a ≤ s₀, 0 < r ≤ min h, r₁ > 0, k(x) = r₁/(r₁+x), ω'(x)² = k(x)x^{n−3}, ω(1) = 0, and*
 g(x) = min{ s−1−k(x)(s²−1)+s·P(x/(s_as)) : 1 ≤ s ≤ max(1,x/r) }.
*Then Ψ ≥ |∇ω(ρ)|²+ρ^{n−1}g(ρ) almost everywhere.*
*Proof.* Let s = sec α = ρ/h(ν) ∈ [1,ρ/r]. By (1.2) |∇ω(ρ)|² = ω'(ρ)²ρ²(s²−1) = k(ρ)ρ^{n−1}(s²−1), and P(ρ/(s₀s)) ≥ P(ρ/(s_as)). ∎
With P = 0 one needs r₁ ≤ r to have g ≥ 0. Here r₁ = 0.8·s_a or 0.9·s_a, and g is small and negative for ρ > s₀, positive for ρ < s₀.

**Lemma 11 (parts of degree 2).** *Let g ∈ L²(S^{n−1}), ‖g₂‖ ≤ S, F = d₂^{1/2}S, and L_S(z) = z² for |z| ≤ F, L_S(z) = 2F|z|−F² for |z| ≥ F. Then ‖g₂‖² ≤ E L_S(g).*
*Proof.* f = g₂ satisfies |f| ≤ d₂^{1/2}‖f‖ ≤ F on S^{n−1} (reproducing kernel of H₂), and ‖f‖² = 2E[g f]−E f² ≤ E sup{2gτ−τ² : |τ| ≤ F} = E L_S(g). ∎
*Use.* By (F1), for all real c, k: ω(ρ)₂ = g₂ for g = ω−cQ−k, and y₂ = g₂ for g = y−cQ−k. First S² ≥ E g², then S is improved: S_{new}² ≥ E L_S(g). So rare large values of ρ enter linearly.

**Lemma 12 (broad effect).** *For μ ∈ [0,1] let β(μ) be the radius of a geodesic ball of measure μ in S^{n−1}, and Λ(μ,θ) the measure of the ball with radius min(π,β(μ)+θ). Let 0 < y < X, σ{ρ > X} ≤ μ̄, μ̄ > 0. Then σ{h ≥ y} ≥ (Λ(μ̄,θ)/μ̄)·σ{ρ > X}, θ = arccos(y/X).*
*Proof.* If ρ(w) > X and the angle between u and w is at most θ, then h(u) ≥ ρ(w)⟨u,w⟩ ≥ X cos θ = y. So by Lévy's isoperimetric inequality σ{h ≥ y} ≥ Λ(μ,θ), μ = σ{ρ > X}. For fixed θ, Λ is concave in μ, because ∂Λ/∂μ = (sin(β+θ)/sin β)^{n−2} decreases in β as long as β+θ ≤ π, and Λ = 1 afterwards. As Λ(0,θ) ≥ 0, Λ(μ,θ) ≥ (μ/μ̄)Λ(μ̄,θ). ∎
*Use.* Let γ be the step function γ₀+Σ_iδ_i1{x ≥ y_i}, δ_i ≥ 0, and s₀ ≤ s_b. For X_j > s_by_i let Λ_ij = Λ(μ̄_j,arccos(s_by_i/X_j)), σ{ρ > X_j} ≤ μ̄_j. If w_ij ≥ 0 and Σ_{j≥0}w_ij ≤ δ_i, then, as h ≥ ρ,
(4.1)  E γ(h/s₀) ≥ γ₀+E Br(ρ), Br(x) = Σ_iΣ_{j≥1}w_ij(Λ_ij/μ̄_j)1{x > X_j}+Σ_iw_i0 1{x ≥ s_by_i}.

## 5. The cells with λ ≥ 1.003

Let K be as in (1.3), λ ∈ [λ_a,λ_b], N ∈ [N_a,N_b], s_a = N_a^{1/n}, s_b = N_b^{1/n}. The distribution of ρ(w) lives on [r₀,R₀] = [r(λ_a),R(λ_b)]; E y(ρ) = 0 and E H(ρ) ≤ 0 for the functions

(5.1)  x^{n+2}−λ_bxⁿ, λ_axⁿ−x^{n+2}, xⁿ−N_b, N_a−xⁿ, x^{n+p}−c_pλ_b^{p/2}xⁿ (p = 3, 4, 6, 8, 12, 20, 40), c₁λ_a^{1/2}xⁿ−x^{n+1},
and the same with A_p+l_ps_max (p = 3, 4, 6, 8, 12) and A₁−l₁s_max, s_max = √λ_b/N_a.

**Certificates:** if f ≤ m₀+m₁y+Σ_jη_jH_j on [r₀,R₀], η_j ≥ 0, then E f(ρ) ≤ m₀. If m₁y+Σ_jη_jH_j > 0 on [r₀,R₀], no body belongs to the cell (it is *empty*). For each cell the following is done; every mean is bounded by a certificate.

(i) N ≤ N₁; 0 ≤ b' ≤ −Eω ≤ b. As (Eω)² ≤ (b+b')(−Eω)−bb', (F8) and Lemma 10 give E Ψ ≥ E W(ρ) − (2n+8)‖ω₂‖², W = 4(n+2)(ω²+(b+b')ω+bb')+x^{n−1}g.
(ii) *Tables.* M(a) = δ+βt+C″t² with numbers δ, C″ ≥ 0, β ∈ ℝ. **β costs nothing, since E t = 0:** E M(a) = δ+C″E t². Let Ĥ(a) = (λ_a/(n+2))^{1/2}s_b^{−1}χ_*(a·s_min) ≤ x, s_min = max(1,√λ_a/N_b). γ is a step function with steps at 1+j/50, γ_j = γ(1+j/50), constant equal to γ₀ on (0,1.02), with
 a^{n+1}(1−x')+(1−x'^{−n})/n ≤ M(a)−γ_j for all x' ≥ max(Ĥ(a),1+j/50) (for j = 0: x' ≥ Ĥ(a)) and all a in the interval (F5).
 P is a nonincreasing step function on [r₀/s_b,1), P = 0 on [1,∞), with P(x) ≤ (M(a)−γ₀−(1−x^{−n})/n)·a^{−n−1}−(1−x) for all such a with Ĥ(a) ≤ x. So (H) holds.
(iii) Numbers S_ω, S_y as in Lemma 11 for ω−cQ−k and y−c'Q−k'.
(iv) By (F7) and Lemma 11, E M(a)−E γ(x) ≤ T, where T is an upper bound for the mean of δ+C″[ν₄²y²+(ν₂²−ν₄²)L_{S_y}(y−c'Q−k')]−γ₋, and γ₋ is *either* the function γ(x/s_b) (as h ≥ ρ; "plain") *or* γ₀+Br (Lemma 12; "broad"). By Proposition 3, with D := E Ψ,
(5.2)  log(1+D) ≤ ((n−1)/n)log N₁+log(1+T) =: L, D ≤ D_T := e^L−1.
(v) D₁ ≥ 0 with E[W−(2n+8)L_{S_ω}(ω−cQ−k)] ≥ D₁. **If D₁ > D_T, the cell is finished.**
(vi) Otherwise let ϑ = (L−log(1+D₁))/(D_T−D₁) and α₀ = log(1+D₁)−ϑD₁; then log(1+D) ≥ α₀+ϑD on [D₁,D_T]. With tangents of the logarithm at N₀ and at 1+w₀, (5.2) (with N, E M−E γ in place of N₁, T) implies E F(ρ) ≤ 0 for
(5.3)  F = α₀+ϑ[W−(2n+8)L_{S_ω}(ω−cQ−k)] − ((n−1)/n)(log N₀−1+xⁿ/N₀) − log(1+w₀)
   + (1+w₀)^{−1}{w₀−δ−C″[ν₄²y²+(ν₂²−ν₄²)L_{S_y}(y−c'Q−k')]+γ₋}.
 *A certificate for E F > 0 finishes the cell.* (In the broad case the weights w_ij in (iv) and (vi) may differ.)

**Result for n = 6.** The set 1.003 ≤ λ ≤ 8/3 is divided into 55 intervals. For λ ≥ 2.4305 there is no body (4 intervals, one certificate each). In the other 51 intervals N is divided into about six parts, which gives 313 cells: 3 are empty, 202 are finished in step (v) (56 of them with the broad effect), and 108 in step (vi) (96 with the broad effect), with E F ≥ 0.00019 in all of them. The broad effect is needed only for some of the cells, those with the smaller values of N. For λ ≈ 1.5 the majorant M has C″ between 1.1 and 3.0 and β between 0.05 and 0.32, instead of C' ≈ 5.5 in the inequality M = C't² of [A2]; for λ ≥ 1.68 often C″ = 0, and M is affine. So there is no isotropic solution with λ ≥ 1.003.

## 6. The cell 1 ≤ λ ≤ 1.003

This is Section 6 of [A2], which is written for all n. By Proposition 2 of [A2] a solution satisfies V/v−1 ≤ E Γ(a,h/N^{1/n}), i.e. (5.1) of [A2]. For n = 6 take λ₁ = 1.003, x₀ = 1.3, ε = 0.34, ε' = 0.29, c = 0.033, c' = 0.374. The constants are C' = 8.7183, γ(1+ξ) = 2.011ξ²/(1+5.9ξ), B_Q = 0.0048, B_y = 0.00104, B_σ = 0.0015, Λ ≥ 126, κ_f = 0.0066, ϑ ≥ 0.9938, and the function (6.1) of [A2] satisfies
  F(x) ≥ ¼(x−1)² for all x ∈ [r(1),R(1.003)] = [0.6123…,1.8737…].
So E(ρ−1)² = 0 and K is the unit ball. Together with Section 5 (no solution with λ ≥ 1.003) this proves (1.3) and Theorem A₆. ∎

(The explicit local theorem of `targets/volume-product-global/constructor_A5.md` is not needed.)

## 7. The computation

1. `code_A3/p8_n6.py 6 1.003 2.666666666666667 .0004 records.json` (output `p8_n6.txt`). Linear programming in floating point proposes c, k, c', k', δ, β, C″, m₁, η_j, w_ij. Then the inequalities are checked on a partition of [r₀,R₀] into about 9000 intervals, refined at all jumps and at the end points, with second-order Taylor bounds in double precision and explicit error terms (10⁻¹² relative to the sum of the absolute values of all terms).
2. `code_A3/region_n6.py` (output `region_n6.txt`): Section 6, with the routine of [A2] (ball arithmetic).
3. *Second verification*, `code_A3/verify_n6.py` (output `verify_n6.txt`). It shares no code with 1 and 2. It reads the cells, the parameters c, k, c', k', δ, β, C″, N₀, w₀, ϑ and the multipliers, and computes **every** bound again (N₁, b, b', S_ω, S_y, μ̄_j, T, D₁, D_T, F): numpy interval arithmetic with outward rounding, mean value forms, bisection; the tables χ_*, γ, P, g, A_p, l_p, Λ on other grids; closed formulas for ω and for the measure of caps. It also checks that the cells cover all λ ∈ [1.003,8/3] and all N. Result: 368 of 368 records verified, the covering is complete (234 s; the first program needs 665 s). The cell λ ≤ 1.003 is checked in the same way by `verify_region_n6.py` (output `verify_region_n6.txt`): own bounds for N₁, b, B_Q, B_y, B_σ, Λ, κ_f, ϑ, own table (4.1), and F ≥ ¼(x−1)².

*Sanity checks.* (1) `check_prop3.py`: spheroids in ℝ⁶ that are not in isotropic position satisfy the hypothesis of Proposition 3. For six of them and three functions P the inequality was tested numerically, with M defined by equality in (H); it holds, and near the ball it is almost an equality (1.001870 ≤ 1.001876 for the ratio 1.1 of the axes). (2) *Changed certificates.* In a sample of three cells of type (vi) the second program rejects every certificate in which C″, a multiplier, m₁, λ_b, N_b or c is changed by 1–30 per cent in the wrong direction, δ = 0, the broad effect is left out or Lévy's bound is halved, d₂ is doubled, or ν₄² is enlarged by 20 per cent; the same for the multipliers, λ_b and N_b in three cells of type (v) and for two empty cells. (3) Cells that contain the ball (λ = 1) do not close, as it must be (three such cells were tried).

## 8. How far the method reaches

For n = 7 the same program does not close: E F ≥ −0.01 … −0.06 (λ = 1.2, 1.5), for n = 8 about −0.1. The loss is in M: for λ = 1.2, C″ is about 9 (n = 7) and 14 (n = 8), against (n+1)/2 for small t, because of values a ≈ 1.3–1.5. These occur only on tiny sets, and the bound E t² ≤ ν₄²E y²+… does not see this. What is needed for n ≥ 7: a bound for E t² or for large values of t that uses that a^{−1} is a norm, or that t = R y with R smoothing. `SKETCH.md` contains a proposal without linear programming for all n, based on Proposition 3 and on the Beckner inequality for even functions of Dolbeault, Esteban and Loss.

## 9. Literature and credit

*Used:* the Blaschke–Santaló, the isoperimetric and the Brunn–Minkowski inequality, Lévy's isoperimetric inequality on the sphere, the spectrum of the Laplacian, the Funk–Hecke formula, for Section 6 also the Faber–Krahn inequality on the sphere (as in [A2]); [A], [A2]. The idea to use a second test function of h besides h itself appears independently, for P(x) = (1−x)²/(2x), in `targets/busemann-petty-8-dim-n/constructor_A.md` (L₂ form of the criterion). *Before this file:* n = 3 (this repository), n = 4 ([A]), n = 5 ([A2]; second proof in `busemann-petty-8-dim-n`), n ≥ n₀ with a non-explicit n₀ (`targets/volume-product-global/constructor_A2.md`), neighbourhoods of the ball (Alfonseca, Nazarov, Ryabogin, Yaskin 2021; explicit in `volume-product-global/constructor_A5.md`), bodies with the symmetry O(p)×O(q). *Verdict for Theorem A₆ and Proposition 3:* NEW AS FAR AS WE CAN TELL. *Open:* Problem 8 for 7 ≤ n < n₀.

## 10. What an auditor should attack hardest

1. Proposition 3: (iii) (the signs of e₀ and X ≥ 1), and (iv) (absolute continuity of S_K is used). 2. (H) from the tables: x ≥ Ĥ(a) and x ≥ r₀/s_b; P nonincreasing; γ = γ₀ below 1.02. 3. Lemma 10: the range of s, and that k decreases in x. 4. Lemma 11: S must be proved for the same function g; the iteration. 5. Lemma 12 and (4.1): μ̄_j are upper bounds, the concavity of Λ, Σ_jw_ij ≤ δ_i. 6. Section 5 (vi): the chord on [D₁,D_T] and the constants in (5.3). 7. That the cells cover everything, and Section 6 for n = 6.

## 11. Proposed sheet text (LaTeX), for N113

```latex
\item[] \emph{Dimension six.} \emph{If $K\subset\R^6$ is an origin-symmetric convex body satisfying (2), then $K$ is an ellipsoid.} No smoothness is assumed; the proof uses a finite computation in interval arithmetic.
\emph{Idea of the proof.} Normalize $\int\varrho_K^{n-1}d\sigma=1$ and let $a=|K\cap u^\perp|/\kappa_{n-1}$, $N=|K|/\kappa_n$, $x=h_KN^{-1/n}$. If $dS_K=C\,|K\cap u^\perp|^{n+1}du$ and
$a^{n+1}(1-x+P(x))+(1-x^{-n})/n\le M(a)-\gamma(x)$ with functions $P\ge0$, $M$, $\gamma$, then the Blaschke--Santal\'o and the isoperimetric inequality give
\[
1+\int\varrho_K^{n-1}\Big(\sec\alpha-1+\sec\alpha\,P\big(\varrho_KN^{-1/n}\cos\alpha\big)\Big)d\sigma\le N^{(n-1)/n}\Big(1+\int(M(a)-\gamma(x))\,d\sigma\Big),
\]
$\alpha$ the angle between the radius and the normal. In isotropic position a large section forces a large width, so $M$ can be a quadratic polynomial with small coefficients; its linear term does not matter because $\int a\,d\sigma=1$.
The left side is bounded from below by the Dirichlet energy of an explicit function of $\varrho_K$. The parts of degree $2$ are controlled by the isotropy and by $|f|\le d_2^{1/2}\|f\|_2$ for harmonics of degree $2$, and a large value of
$\varrho_K$ on a small set forces $h_K$ to be large on a much larger set (L\'evy's inequality). What remains is a linear program for the distribution of $\varrho_K$, solved by dual certificates in one variable.
```
