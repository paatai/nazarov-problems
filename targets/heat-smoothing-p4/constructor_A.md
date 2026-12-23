Curated by Paata Ivanisvili

# constructor_A — N213 for p > 2: a one-variable reduction in Gauss space, a norming form of the conjecture, and an exact obstruction

Problem: N213 (heat smoothing conjecture of Mendel and Naor), exponents p > 2. Started 22 December 2026, 04:20 PT; this version 05:55 PT.

**STATUS: OBSTRUCTION / PARTIAL. The conjecture is neither proved nor disproved, on the cube or in Gauss space, for any p > 2.**
What is new here:
1. *Numerical observation* (Section 7). In Gauss space, for p = 2.5, 3, 4, 6, the best constant for tail functions with Hermite degrees in [d, D] is the same in dimension 1 and in dimensions 2 (and 3, p = 4), to machine precision, in every case tested. For p = 4/3 it is not
   (the value in the plane is larger), in agreement with the known failure of the conjecture for 1 < p < 2.
2. *Theorem 1 (proved, conditional).* If this reduction to one variable is true for some p > 2, then the heat smoothing conjecture holds in Gauss space for this p, in every dimension, with constant one in front. (The one-variable case is a theorem of Eskenazis and Ivanisvili.)
3. *Theorem 2 (proved).* A norming form of the conjecture on the cube: signed powers sgn(g)|g|^{2/p} of polynomials of degree <= k stay away from the tail space T_{Ck}.
4. *Proposition 3 (proved, exact example).* The most natural proof of the reduction, projection of f onto one direction, fails at p = 4: for f(x,y) = y(6 − x² − y²) every projection has a larger ratio than f.
Not claimed: the reduction itself; anything on the cube beyond Theorem 2; that the Gaussian case implies the cube case (the converse implication is known).

---------------------------------------------------------------------------------------------------------------------------

## 1. Claims

**Notation.** γ_m = standard Gaussian measure on R^m, h_n normalized Hermite polynomials (E h_n(X)² = 1), He_n the monic ones, h_α(x) = ∏h_{α_i}(x_i). L = −Δ + x·∇, so L h_α = |α|h_α; S_t = e^{−tL} (a contraction semigroup on every L^p(γ_m)). P_{[d,D]}(R^m) = span{h_α : d ≤ |α| ≤ D}, real coefficients unless said otherwise.
A *Gaussian tail of level d* is f ∈ L^p(γ_m), p ≥ 2, with E f h_α = 0 for |α| < d.
Cube: Ω_n = {−1,1}^n with the uniform measure, N w_S = |S|w_S, T_ρw_S = ρ^{|S|}w_S, 𝒫_k = functions of degree ≤ k, T_D = functions without terms of degree < D (T_D = {0} for D > n). M_β(t) = sgn(t)|t|^β.
(HS_p) on the cube: there is c > 0 with E|f|^{p−2}f Nf ≥ c D E|f|^p for all n ≥ D ≥ 1, f ∈ T_D on Ω_n; equivalently ‖T_ρf‖_p ≤ ρ^{cD}‖f‖_p for these f and 0 < ρ ≤ 1 (differentiate ‖T_{e^{−t}}f‖_p^p in t).

**(1D_p)** For all m ≥ 1, 1 ≤ d ≤ D and t > 0: sup{‖S_tf‖_p/‖f‖_p : 0 ≠ f ∈ P_{[d,D]}(R^m)} = sup{‖S_tf‖_p/‖f‖_p : 0 ≠ f ∈ P_{[d,D]}(R)}.   [open; numerical evidence in Section 7]

> **Theorem 1.** Let p > 2 and suppose that (1D_p) holds. Then there is c_p > 0, depending only on p, such that ‖S_tf‖_p ≤ e^{−c_pdt}‖f‖_p for all m ≥ 1, d ≥ 1, t ≥ 0 and all real Gaussian tails f of level d on R^m.
>
> **Theorem 2.** For every p > 2, (HS_p) holds if and only if (N_p): there are c ∈ (0,1] and C ≥ 1 such that for all n ≥ 1, k ≥ 0, all real g ∈ 𝒫_k on Ω_n and all integers D ≥ max(1, Ck): dist_{L^p}(M_{2/p}(g), T_D) ≥ c‖g‖_2^{2/p}.
> If (HS_p) holds with constant c_0, one can take c = 5/9 and C = 2^{3p−1}(ln 8)/c_0; conversely (N_p) gives (HS_p) with constant 4(p−1)c^p/(p²(c^p + 2^{p−2})C).
>
> **Proposition 3.** Let f(x,y) = y(6 − x² − y²) = 2He_1(y) − He_3(y) − He_2(x)He_1(y), so f ∈ P_{[1,3]}(R²). Then E f³Lf/E f⁴ = 49/15. For every θ the conditional expectation E[f(X,Y) | X cosθ + Y sinθ = t] equals sinθ(5t − t³), and for sinθ ≠ 0 its ratio E(·)³L(·)/E(·)⁴ is 89/27 > 49/15.
> So for p = 4 there is a tail function in the plane whose ratio is smaller than that of each of its one-dimensional projections.
>
> **Proposition 4 (identities).** (a) For real f on Ω_n: E f³Nf = (3/4)E f²N(f²) + Σ_iE(D_if)⁴, D_if = (f − f(x^{(i)}))/2; and E f²Γ(f) ≤ E f³Nf ≤ 3E f²Γ(f), Γ(f) = Σ_i(D_if)². (b) For a polynomial f on R^m and p ≥ 2: E|f|^{p−2}f Lf = (4(p−1)/p²)E|∇M_{p/2}(f)|²; for p = 4 this is (3/4)E|∇(f²)|².

## 2. Ledger
| Claim | Tag |
|---|---|
| Theorem 1 | [proved], conditional on (1D_p); uses one published theorem (Section 3, box) and Stein's theorem |
| Theorem 2, Propositions 3, 4 | [proved] |
| (1D_p) for p ≥ 2; its failure for p = 4/3 | [numerical]; open |
| heat smoothing conjecture for p > 2 (cube or Gauss space) | open |

---------------------------------------------------------------------------------------------------------------------------

## 3. Proof of Theorem 1

**Published results used.**
(EI) A. Eskenazis, P. Ivanisvili, Sharp growth of the Ornstein–Uhlenbeck operator on Gaussian tail spaces, arXiv:2011.01359, Corollary 2: for 1 < p < ∞ there is T_p < ∞ such that d‖g‖_{L^p(γ_1)} ≤ T_p‖Lg‖_{L^p(γ_1)} for every d ≥ 1 and every polynomial g : R → C with E g(X)X^j = 0 for j < d.
(St) E. M. Stein, Topics in Harmonic Analysis Related to the Littlewood–Paley Theory, Ch. III, Theorem 1: a symmetric contraction semigroup (S_t) on all L^p, 1 ≤ p ≤ ∞, extends for 1 < p < ∞ to a holomorphic family S_z on the sector |arg z| < ω_p := (π/2)(1 − |2/p − 1|), bounded on L^p on closed subsectors.
(S_t is such a semigroup on L^p(γ_1), complex-valued functions.)

*Step 1 (one variable, decay with constant 2).* Let V = P_{[d,D]}(R) with complex coefficients; S_tV ⊂ V. Let ω = ω_p/2 and M_p = sup{‖S_z‖_{p→p} : |arg z| ≤ ω} < ∞ (St). For t > 0 the disc |z − t| ≤ t sinω lies in the sector |arg z| ≤ ω, and Cauchy's formula for S'_t = −LS_t gives
‖LS_t‖_{p→p} ≤ K_p/t, K_p = M_p/sinω. For g ∈ V, (EI) applied to S_tg ∈ V gives (d/T_p)‖S_tg‖_p ≤ ‖LS_tg‖_p ≤ (K_p/t)‖g‖_p. So ‖S_tg‖_p ≤ (K_pT_p/(dt))‖g‖_p, and this is ≤ ½‖g‖_p for t ≥ t_0 := 2K_pT_p/d. Writing t = jt_0 + s, 0 ≤ s < t_0,
and using that S_s is a contraction and maps V into V, ‖S_tg‖_p ≤ 2^{−j}‖g‖_p ≤ 2·2^{−t/t_0}‖g‖_p = 2e^{−c_pdt}‖g‖_p for all t ≥ 0, with c_p := (ln 2)/(2K_pT_p). The constant does not depend on D.

*Step 2 (all dimensions, constant 2).* By (1D_p) and Step 1, ‖S_tf‖_p ≤ 2e^{−c_pdt}‖f‖_p for every real f ∈ P_{[d,D]}(R^m), every m, every D ≥ d and t ≥ 0.

*Step 3 (constant 1, tensor powers).* Let f ∈ P_{[d,D]}(R^m) be real and f_k(x_1,…,x_k) = f(x_1)⋯f(x_k), x_i ∈ R^m. Then f_k ∈ P_{[kd,kD]}(R^{km}), S_tf_k = (S_tf)(x_1)⋯(S_tf)(x_k), and ‖f_k‖_p = ‖f‖_p^k, ‖S_tf_k‖_p = ‖S_tf‖_p^k. Step 2 for f_k at level kd gives ‖S_tf‖_p^k ≤ 2e^{−c_pkdt}‖f‖_p^k. Take k-th roots and let k → ∞.

*Step 4 (all tails).* Let f ∈ L^p(γ_m) be a real tail of level d. Polynomials are dense in L^p(γ_m); let q_j → f in L^p with real polynomials q_j. The projection Π q = Σ_{|α|<d}(E qh_α)h_α is bounded on L^p, since h_α ∈ L^{p'}; so q_j − Πq_j → f − Πf = f. These are real polynomials without terms of degree < d,
Step 3 applies to them, and S_t is a contraction; hence ‖S_tf‖_p ≤ e^{−c_pdt}‖f‖_p. ∎

*Remarks.* (1) In (EI) complex-valued polynomials are allowed; in Steps 2–4 only real ones are used. (2) (1D_p) cannot hold for 1 < p < 2: it would give the conclusion of Theorem 1 for these p, but the conjecture fails in Gauss space for 1 < p < 2 (Heilman–Ivanisvili, note of 18 November 2026, Theorem 2).
(3) The cube conjecture implies the Gaussian one by the central limit theorem; the converse is not known. So Theorem 1 concerns the Gaussian case only.

## 4. Proof of Theorem 2

**Lemma 4.1.** For 0 < β ≤ 1 and real a, b: |M_β(a) − M_β(b)| ≤ 2^{1−β}|a − b|^β. *Proof.* If a ≥ b ≥ 0: a^β ≤ b^β + (a − b)^β. If a > 0 > b: a^β + |b|^β ≤ 2^{1−β}(a + |b|)^β by concavity. The other cases follow by symmetry. ∎
For β = 2/p this gives |M_{2/p}(a) − M_{2/p}(b)|^p ≤ 2^{p−2}|a − b|².   (4.1)

**(HS_p) ⟹ (N_p).** Let g ∈ 𝒫_k. If k = 0, u = M_{2/p}(g) is constant, and for f ∈ T_D, D ≥ 1: ‖u − f‖_p ≥ |E(u − f)| = |u| = ‖g‖_2^{2/p}. Let k ≥ 1; by homogeneity ‖g‖_2 = 1, so ‖u‖_p = 1. If D > n, T_D = {0} and the distance is 1. Let D ≤ n, f ∈ T_D, δ = ‖u − f‖_p, ρ = e^{−t}, and let (X,Y) be ρ-correlated uniform points, so that T_ρu(x) = E[u(Y)|X = x].
By Jensen's inequality and (4.1), ‖u − T_ρu‖_p^p ≤ E|u(X) − u(Y)|^p ≤ 2^{p−2}E(g(X) − g(Y))² = 2^{p−1}Σ_S(1 − ρ^{|S|})ĝ(S)² ≤ 2^{p−1}kt. Hence
1 = ‖u‖_p ≤ ‖u − T_ρu‖_p + ‖T_ρ(u − f)‖_p + ‖T_ρf‖_p ≤ (2^{p−1}kt)^{1/p} + δ + e^{−c_0Dt}(1 + δ).
Take t = 2^{1−3p}/k: the first term is 1/4. If D ≥ Ck with C = 2^{3p−1}(ln 8)/c_0, then c_0Dt ≥ ln 8, and 1 ≤ 1/4 + δ + (1 + δ)/8, i.e. δ ≥ 5/9. ∎

**(N_p) ⟹ (HS_p).** Let f ∈ T_d on Ω_n, 1 ≤ d ≤ n, ‖f‖_p = 1, H = M_{p/2}(f), 𝓔 = E HNH; so E H² = 1 and f = M_{2/p}(H). Let k = ⌈d/C⌉ − 1 ≥ 0, so Ck < d ≤ C(k+1), and let g be the part of H of degree ≤ k. Then ε := ‖H − g‖_2² ≤ 𝓔/(k+1), since E HNH ≥ (k+1)Σ_{|S|>k}Ĥ(S)².
Let D = max(1, ⌈Ck⌉). As d is an integer ≥ 1 with d > Ck, d ≥ D, so f ∈ T_D. By (4.1), ‖f − M_{2/p}(g)‖_p ≤ (2^{p−2}ε)^{1/p}; by (N_p) the left side is ≥ c‖g‖_2^{2/p} ≥ c(1 − ε)^{1/p}. So c^p(1 − ε) ≤ 2^{p−2}ε, i.e. ε ≥ ε_0 := c^p/(c^p + 2^{p−2}), and 𝓔 ≥ ε_0(k+1) ≥ ε_0d/C.
The two-point inequality (M_{p−1}(s) − M_{p−1}(t))(s − t) ≥ (4(p−1)/p²)(M_{p/2}(s) − M_{p/2}(t))² (Cauchy–Schwarz for ∫|r|^{p/2−1}dr) gives E|f|^{p−2}f Nf ≥ (4(p−1)/p²)𝓔 ≥ (4(p−1)ε_0/(p²C))d. ∎

*Remark.* (N_p) follows at once from the approximation property (P_p) of the sheet: if ‖M_{2−2/p}(g) − Q‖_{p'} ≤ ¼ with deg Q ≤ Ck, ‖g‖_2 = 1, then for f ∈ T_{Ck+1}: ‖u − f‖_p‖Q‖_{p'} ≥ E Q(u − f) = E Qu ≥ E M_{2−2/p}(g)u − ¼ = ¾. So (N_p) looks weaker, but it is equivalent to the conjecture.

## 5. Proof of Proposition 3

*Projection.* Let U = X cosθ + Y sinθ. By the addition formula He_n(U) = Σ_a binom(n,a)cos^aθ sin^{n−a}θ He_a(X)He_{n−a}(Y), E He_a(X)He_b(Y)He_n(U) = a!b!binom(n,a)cos^aθ sin^bθ = n!cos^aθ sin^bθ if n = a + b, and 0 otherwise. As the He_n(U)/√(n!) are an orthonormal basis of the functions of U,
E[He_a(X)He_b(Y) | U = t] = cos^aθ sin^bθ He_{a+b}(t). For f = 2He_1(y) − He_3(y) − He_2(x)He_1(y) this gives 2sinθ t − (sin³θ + cos²θ sinθ)(t³ − 3t) = sinθ(5t − t³). (Check: 2y − (y³ − 3y) − (x² − 1)y = y(6 − x² − y²).)
*Ratio of f.* Lf = 2y − 3(y³ − 3y + x²y − y) = y(14 − 3r²), r² = x² + y². In polar coordinates E y⁴φ(r²) = (3/8)E r⁴φ(r²) = (3/2)E s²φ(2s) with s = r²/2 exponential of mean 1, E s^j = j!. Hence
E f⁴ = (3/2)E s²(6 − 2s)⁴ = 24E s²(3 − s)⁴ = 24(162 − 648 + 1296 − 1440 + 720) = 2160,
E f³Lf = (3/2)E s²(6 − 2s)³(14 − 6s) = 24E s²(3 − s)³(7 − 3s) = 24E s²(189 − 270s + 144s² − 34s³ + 3s⁴) = 24(378 − 1620 + 3456 − 4080 + 2160) = 7056,
and 7056/2160 = 49/15.
*Ratio of the projections.* For g = 5t − t³, Lg = 2t − 3(t³ − 3t) = 11t − 3t³, and with E t^{2j} = (2j − 1)!!:
E g⁴ = E t⁴(5 − t²)⁴ = 625·3 − 500·15 + 150·105 − 20·945 + 10395 = 1620,
E g³Lg = E t⁴(5 − t²)³(11 − 3t²) = E(1375t⁴ − 1200t⁶ + 390t⁸ − 56t¹⁰ + 3t¹²) = 4125 − 18000 + 40950 − 52920 + 31185 = 5340.
So the ratio is 5340/1620 = 89/27, and 89/27 − 49/15 = (445 − 441)/135 = 4/135 > 0. ∎
(`code_A/projection_exact.py` checks this example with exact integers and Sturm's theorem, and finds others, also for p = 2.)

## 6. Proof of Proposition 4
(a) For real a, b: (a³ − b³)(a − b) = (a − b)²(a² + ab + b²) = (3/4)(a² − b²)² + (1/4)(a − b)⁴. With a = f(x), b = f(x^{(i)}), and E u Nv = ¼Σ_iE(u − u(x^{(i)}))(v − v(x^{(i)})), summing over i gives the identity. Also (a − b)²(a² + b²)/2 ≤ (a − b)²(a² + ab + b²) ≤ (3/2)(a − b)²(a² + b²), and ¼Σ_iE(f − f(x^{(i)}))²(f² + f(x^{(i)})²)/2 = E f²Γ(f) by symmetry.
(b) For p = 2 this is E f Lf = E|∇f|². For p > 2, M_{p−1}(f) is C¹ with gradient (p − 1)|f|^{p−2}∇f, and integration by parts in Gauss space gives E M_{p−1}(f)Lf = E∇M_{p−1}(f)·∇f = (p − 1)E|f|^{p−2}|∇f|², while ∇M_{p/2}(f) = (p/2)|f|^{p/2−1}∇f. For p = 4, M_2(f) = f|f| and |∇(f|f|)|² = 4f²|∇f|² = |∇(f²)|². ∎

## 7. Numerical evidence (not a proof)
Exact Gauss–Hermite quadrature for even p, 200–400 nodes per variable otherwise; L-BFGS in coefficients rescaled by the L^p size of the Hermite functions; several starts, including random ones and the one-variable optimizer embedded in the plane. Scripts in `code_A/`.

*Infimum of R(f) = E|f|^{p−2}f Lf/(d E|f|^p), Hermite degrees in [d, D]:*
| p | dim | (d,D) | one variable | dimension 2 or 3 |
|---|---|---|---|---|
| 4 | 2 | (1,3), (2,14), (4,20), (8,28) | 0.922259, 0.797688, 0.731738, 0.665479 | equal (6 digits) |
| 4 | 3 | (2,8) | 0.819762 | equal |
| 6 | 2 | (3,13) | 0.615713 | equal |
One variable, p = 4, larger spaces: d = 1, 2, 4, 8, 16 give 0.834, 0.796, 0.729, 0.665, 0.617 (D = 3d + 16), decreasing; by the preprint of B. Cortooms (Hexagon 2612.03357, Theorem 5) no constant above 2/p = 1/2 is possible as d → ∞.

*Supremum of log(‖e^{−t(L−d)}f‖_p/‖f‖_p), this is (1D_p) itself:* p = 4 for (d,D,t) = (2,8,.05), (2,8,.3), (3,9,.1), (4,12,.02), (4,12,.2): plane minus one variable ≤ 2·10^{−16}. The same for p = 3 with (2,6,.2), (1,5,.3) and p = 2.5 with (1,4,.3).
For p = 4/3 and (2,6,.2): one variable 0.0623, plane 0.0645 (200 and 400 nodes agree to about 2·10^{−4}); so (1D_{4/3}) fails, as it must (Section 3, Remark 2).

*On small cubes* (all functions, p = 4, local search) the minimum of R was 0.867 (n = 3, d = 1), 0.839 (6,1), 0.842 (6,2), 0.883 (6,3), 0.842 (8,4): never below the one-variable Gaussian value for the same d.

*What fails.* (i) Projection on a direction: Proposition 3; in random tests with few rotation modes about 5 of 2800 functions violate it at p = 4. (ii) Reduction of every level multiplier: the four-fold correlations E f_af_bf_cf_e of chaos components f_n in the plane, divided by the one-variable values E h_ah_bh_ch_e, are not always moments of a positive measure
(levels {1, 3}: smallest normalized eigenvalue of the moment matrix −0.20). So a proof of (1D_4) has to use the semigroup, not only the levels.

*Limits of the evidence.* The searches are local and the dimensions and degrees are small. The failure for p < 2 in the literature needs high dimension; a failure of (1D_p) for some p > 2 in higher dimension is not excluded by these tests.

## 8. Bearing on the question
- N213 for p > 2 is not settled. The Gaussian case follows from (1D_p) (Theorem 1). For the cube the conjecture is equivalent to (N_p).
- (1D_p) would show that the one-variable extremal problem decides Gauss space. For p = 4 its limiting constant would be at most 1/2 (Cortooms' upper bound).
- Smallest missing step for the Gaussian case: a proof of (1D_p) for one p > 2, or a counterexample in higher dimension. A proof cannot go through one-dimensional projections of f (Proposition 3) and has to fail for p < 2.

## 9. Literature
Read or searched: sheet N213; the target heat-smoothing-p-above-2; B. Cortooms, Hexagon 2612.03357 (Sections 1–7); A. Eskenazis, P. Ivanisvili, arXiv:2011.01359 (abstract, introduction, Corollary 2); F. Chen, S. Chewi, J. Lu, M. S. Zhang, Sharp Gaussian divergence and Bernstein–Markov inequalities, arXiv:2609.32851 (Theorems 1.1, 1.2, Section 4: dimension-free Bernstein–Markov
inequality in Gauss space for p ≥ 2, proved with complex Gaussian rotations; it concerns low degree, not tails); Heilman–Ivanisvili 2026 (as described on the sheet). Web queries on Gaussian tail spaces in several variables and heat smoothing for p > 2: no work on a reduction to one variable and no proof of the Gaussian case for p > 2 in dimension ≥ 2 found.
Verdict: Theorem 1 with (1D_p), Theorem 2 and Proposition 3: NEW AS FAR AS WE CAN TELL. Proposition 4 is routine. The one-variable theorem is due to Eskenazis and Ivanisvili; the tensor power trick is standard in this problem; the approximation property (P_p), of which (N_p) is a dual form, comes from the earlier target and from the argument of Cortooms.

## 10. Steps an auditor should attack hardest
1. Theorem 1, Step 1: (EI) is used for S_tg ∈ V, and the constant does not depend on D; Step 2 uses (1D_p) for every t, not only for t → 0.
2. Theorem 1, Step 3: the tensor power raises the dimension and the degrees, so (1D_p) must hold for all m and D.
3. Theorem 2: the cases k = 0 and D > n, and the choice D = max(1, ⌈Ck⌉) ≤ d.
4. Proposition 3: the conditional expectation formula and the four integrals.

## 11. Proposed sheet text (LaTeX, for "Our progress" of N213)
```latex
\item[(viii)] \emph{Gauss space, $p>2$: a reduction to one variable (open), and what it would give.} For $1\le d\le D$ let $V_m$ be the span of the Hermite polynomials on $\R^m$ of degrees between $d$ and $D$. In all numerical tests ($p=2.5,3,4,6$; $m=2$, and $m=3$ for $p=4$) the supremum of $\|e^{-tL}f\|_p/\|f\|_p$ over $f\in V_m$ was the same as over $V_1$; for $p=\frac43$ it was larger for $m=2$, in accordance with the failure of the conjecture for $1<p<2$. If this equality holds for some $p>2$, all $m$, $d$, $D$ and $t$, then the heat smoothing conjecture is true for this $p$ in Gauss space, in every dimension: the one-variable theorem \cite[Corollary~2]{EI2} gives $\|e^{-tL}g\|_p\le2e^{-c_pdt}\|g\|_p$ on $V_1$, hence on every $V_m$, and tensor powers remove the factor $2$. The equality cannot be proved by projecting $f$ onto directions: for $f(x,y)=y(6-x^2-y^2)$ and $p=4$ one has $\E f^3Lf/\E f^4=\frac{49}{15}$, while every projection $\E[f\,|\,X\cos\theta+Y\sin\theta=t]=\sin\theta\,(5t-t^3)$ has the quotient $\frac{89}{27}$.
\item[(ix)] \emph{Norming form.} On the cube the conjecture for $p>2$ is equivalent to: there are $c>0$ and $C$ such that for all $n$, $k$ and all $g$ of degree at most $k$ the function $\operatorname{sgn}(g)|g|^{2/p}$ has $L^p$ distance at least $c\|g\|_2^{2/p}$ from the tail functions of level $D\ge\max(1,Ck)$.
```

---------------------------------------------------------------------------------------------------------------------------

## Errata after the audit (22 December 2026)

The text above is unchanged (md5 6152e95cdb9cd64dd094e443388b18d1). Every proof is correct. But the hypothesis of Theorem 1 is false, so this theorem must not be quoted in the form of Section 1. Sources: `audit_hostile_A.md`, `blind_reconstruction_A.md`; summary in `AUDIT.md`.

- **E1 ((1D_p); status paragraph, items 1 and 2; Sections 1, 2, 7, 8, 10).** (1D_p) is **false for every p > 2**. Exact example for p = 4, d = 4, D = 6, m = 2: f(x) = 248 − 272|x|² + 43|x|⁴ − |x|⁶ has the Hermite degrees 4 and 6 and E f³Lf/E f⁴ = 8728812/2564777 = 3.4033…, while E g³Lg > 3.41·E g⁴ for all g ≠ 0 of one variable with degrees 4, 5, 6. For all p > 2, with D = d+2: `blind_reconstruction_A.md`, Theorem 11. The values in the tables of Section 7 are right, but all tests used windows [d, D] with D/d ≥ 3; they do not support (1D_p). In the ledger the line "(1D_p) for p ≥ 2 … open" has to be read as "false for p > 2".
- **E2 (Theorem 1, correct form).** For p > 2 the following are equivalent: (a) heat smoothing in Gauss space in all dimensions, with constant one in front; (b) there is ε > 0 such that for all m, d ≤ D, t > 0 the supremum of ‖S_tf‖_p/‖f‖_p over P_{[d,D]}(R^m) is at most the supremum of ‖S_{εt}f‖_p/‖f‖_p over P_{[d,D]}(R). So the comparison with one variable is only another form of the question. If there is no upper bound D for the degree, equality with ε = 1 is not excluded (open); it would give (a).
- **E3 (Section 7, p = 4/3; Section 3, Remark 2).** The difference 0.0645 against 0.0623 comes from the short window [2,6]. For [2,10] and [2,14] line and plane agree to five digits, although for 1 < p < 2 the equality without an upper bound for the degree is false. So such tests do not see the failure.
- **E4 (Section 8).** The items "The Gaussian case follows from (1D_p)", "(1D_p) would show …" and "Smallest missing step …" are void.
- **E5 (Section 11).** The proposed texts (viii) and (ix) were not used. Theorem 2 is on the sheet as item (vii)(e), the correct form of Theorem 1 and the examples as item (viii)(a).
- **E6 (Theorem 2).** With the method of `blind_reconstruction_A.md`, Section 5, one can take c = 3/4 with the same C, or c = 5/9 with C = 17/c_0 for every p > 2.
- **E7 (literature).** On one level of the Hermite expansion: for even p the quotient ‖f‖_p/‖f‖_2 is largest for functions of one variable (S. Janson, *Gaussian Hilbert Spaces*, 1997, who asked for the other p); for p < 2 and large degrees this is false (L. Larsson-Cohn, Ark. Mat. 40 (2002), 133–144).
