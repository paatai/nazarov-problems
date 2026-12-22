Curated by Paata Ivanisvili

# Statements for a blind reconstruction (target riesz-forms-higher-degree)

Definitions, hypotheses and conclusions only. Do not open `constructor_A.md`, `SKETCH.md`, `blind_hints_A.md` or `NOTE_*` before you have finished.

## 0. Notation

d ≥ 2 is an integer, 0 < s < d is real, δ = d−s, K(u) = u|u|^{−s−1} on R^d∖{0}. Balls B(x,r) are open. For a measure μ on R^d (non-negative, Borel, finite on bounded sets) θ(x,r) = μ(B(x,r))/r^s; μ has *growth* Λ if θ(x,r) ≤ Λ for all x ∈ R^d, r > 0. For 0 < ε < R and finite μ
 R_{ε,R}μ(x) = ∫_{ε<|x−y|<R}K(x−y)dμ(y),
 W_{ε,R}(μ) = ∫∫_ε^Rθ(x,r)²(dr/r)dμ(x), D_{ε,R}(μ) = ∫∫_ε^R∫_1^2|θ(x,λr)−θ(x,r)|²dλ(dr/r)dμ(x), W = W_{0,∞}, D = D_{0,∞}.
V_1 = 1, V_j(x_1,…,x_j) = |(x_2−x_1)∧…∧(x_j−x_1)| (the volume of the parallelepiped spanned by the differences).

A *kernel with j points* is a bounded Borel function H on (R^d)^j, invariant under translations, with H(0,x′) = 0 for |x′| large, x′ = (x_2,…,x_j); for j = 1 it is a constant. H(μ) = ∫H dμ^j. A *functional of degree l* is G(x,μ) = G_0+Σ_{j=1}^l∫G_j(y_1−x,…,y_j−x)dμ^j(y) with bounded Borel G_j of bounded support, values in R or R^d.

**Definition 1.** A *pseudo-random measure* of order s, degree k ≥ 3, growth Λ is a family (ρ_1,…,ρ_k): ρ_1 = 1; each ρ_j ≥ 0 is a symmetric, translation invariant Borel function on (R^d)^j with ρ_j(0,·) locally integrable, and
(G) ∫_{B(w,r)}ρ_{j+1}(x_1,…,x_j,y)dy ≤ Λr^sρ_j(x_1,…,x_j) for 1 ≤ j ≤ k−1, w ∈ R^d, r > 0, a.e. (x_1,…,x_j);
(S) Σ_{l,l′=0}^m∬q_l(A)q_{l′}(B)ρ_{i+l+l′}(u,A,B)dAdB ≥ 0 for i ≥ 0, m ≥ 1, i+2m ≤ k, a.e. u ∈ (R^d)^i, and all bounded Borel functions q_l on (R^d)^l with bounded support (q_0 a constant; q_0 = 0 if i = 0);
(S′) the same with ρ_{i+l+l′}(u,A,B) replaced by Λr^sρ_{i+l+l′}(u,A,B)−∫_{B(u_1,r)}ρ_{i+l+l′+1}(u,A,B,y)dy, for i ≥ 1, i+2m+1 ≤ k, r > 0.
For a kernel H with j ≤ k points, 𝔼_ρ[H] = ∫H(0,x′)ρ_j(0,x′)dx′; 𝔼_ρ is extended linearly to sums of kernels.

**Definition 2.** Let F be a sum of kernels with at most k points. "F(μ) ≥ 0 for measures with growth Λ" *has a proof of degree k* if for all μ = f dx, f ≥ 0 bounded with compact support, F(μ) is a finite sum of terms of these kinds (the kernels do not depend on f):
(a) N(μ), N ≥ 0 a kernel with at most k points;
(b) ∫N(x_1,…,x_j)(Λr^s−μ(B(x_1+v,r)))dμ^j, N ≥ 0 a kernel with j ≤ k−1 points, v ∈ R^d, r > 0;
(c) ∫φ(u)(Σ_{l=0}^m∫q_l(u,A)dμ^l(A))²dμ^i(u), i, m ≥ 1, i+2m ≤ k, φ ≥ 0, and the same with the additional factor Λr^s−μ(B(u_1,r)) if i+2m+1 ≤ k (φ, q_l translation invariant and bounded, φ(0,u′) and q_l(0,u′,A) vanish for large arguments);
(d) ∫_{R^d}(Σ_{l=1}^m∫q_l(A−a)dμ^l(A))²da, m ≥ 1, 2m ≤ k (q_l bounded with bounded support, A−a = (a_1−a,…,a_l−a)).

## 1. Statements

**R1.** (Testing.) If "F(μ) ≥ 0 for measures with growth Λ" has a proof of degree k, then 𝔼_ρ[F] ≥ 0 for every pseudo-random measure ρ of degree k and growth Λ.

**R2.** (k points.) Let k ≥ 3, k−2 < s < d, d−s ≥ ⌊k/2⌋−1. For every Λ > 0 there are constants γ_j > 0 such that ρ_j = γ_jV_j^{−(d−s)}, 1 ≤ j ≤ k, is a pseudo-random measure of order s, degree k and growth Λ, and for 1 ≤ j ≤ k−1, a.e. (x_1,…,x_j), r > 0, 0 < ε < R
 ∫_{B(x_1,r)}ρ_{j+1}(x_1,…,x_j,y)dy = Λr^sρ_j(x_1,…,x_j), ∫_{ε<|x_1−y|<R}K(x_1−y)ρ_{j+1}(x_1,…,x_j,y)dy = 0.
Consequently, for every A > 0 and every functional Θ of degree ≤ k−3 the inequality W_{ε,R}(μ) ≤ A(∫|R_{ε,R}μ(x)|²(1+Θ(x,μ))dμ(x)+μ(R^d)) for measures with growth Λ has no proof of degree k if log(R/ε) > A/Λ².
(You may treat only k ≤ 5; for k ≥ 6 you may quote facts on symmetric matrices and zonal polynomials.)

**R3.** (Three points.) *Hypothesis.* Let d_0 be an integer, 1 < s_0 < d_0, δ_0 = d_0−s_0. Let Φ(P,Q,R) be a finite real linear combination of monomials P^{−a_1}Q^{−a_2}R^{−a_3} with a_j ∈ (0,δ_0/2), a_1+a_2+a_3 = δ_0, symmetric in (P,Q,R). For l ≥ 0 let P_l be the Gegenbauer polynomial for R^{d_0} with P_l(1) = 1,
k_l(t) = ∫_{S^{d_0−1}}Φ(e^t,e^{−t},2cosh t−2ω·e)P_l(ω·e)dσ(ω) (e a fixed unit vector), and suppose that the Fourier transforms k̂_l(τ) are ≥ 0 for all l and τ, k̂_1(0) = 0, k̂_0(τ) > 0 for all τ. (Such Φ exist for (s_0,d_0) = (31,91), (61,97), (101,202); take this for granted.)
*Conclusion.* Let d be an integer and s real with s = s_0, d ≥ d_0, or with s ≥ s_0+1 and d−s ≥ d_0−s_0. For every Λ > 0 there are a pseudo-random measure ρ of order s, degree 3 and growth Λ in R^d and constants C_1 < ∞, c_1 > 0 with
 𝔼_ρ[∫|R_{ε,R}μ|²dμ] ≤ C_1 and 𝔼_ρ[D_{ε,R}] = c_1log(R/ε) for all 0 < ε < R.
Consequently, for A > 0 and log(R/ε) > A(1+C_1)/c_1 the inequality D_{ε,R}(μ) ≤ A(∫|R_{ε,R}μ|²dμ+μ(R^d)) for measures with growth Λ has no proof of degree three.

**R4.** (Homogeneous identities; the pair (s_0,d_0) itself.) Let (s,d) = (s_0,d_0) and Φ be as in R3, and suppose moreover k̂_l(τ) > 0 for (l,τ) ≠ (1,0). Let p_s(x,y,z) = K(x−y)·K(x−z)+K(y−x)·K(y−z)+K(z−x)·K(z−y), c ≥ 0, and c·p_s(x,y,z) = B_x(y,z)+B_y(x,z)+B_z(x,y)+N(x,y,z) for all triples of distinct points, where B_x(y,z) = B(|x−y|²,|x−z|²,|y−z|²) = B_x(z,y) and N are continuous functions of the distances, homogeneous
of degree −2s in the distances, bounded by C·max^{−s−1}min^{1−s} (max, min of the three distances), N symmetric and ≥ 0, and ∬B_x(y,z)f(y)f(z)dydz ≥ 0 for all real f ∈ C_c^∞(R^d∖{x}). Then c = 0 and B = N = 0.

**R5.** (Quantitative Marstrand theorem.) Let 0 < s < d, s not an integer. There is C = C(d,s) such that W(μ) ≤ C(D(μ)+Λ²μ(R^d)) for every finite measure μ with growth Λ. Always D(μ) ≤ 4W(μ).

**R6.** Let 0 < s < d, s not an integer. You may use: (i) if μ has growth and W(μ|_Q) ≤ Cμ(Q) for all cubes Q, then all s-dimensional Calderón–Zygmund operators, in particular R^s_μ, are bounded on L²(μ); (ii) if μ is non-atomic and the truncated s-Riesz transforms are uniformly bounded on L²(μ), then μ has growth of degree s.
(a) For non-atomic μ with growth, "W(μ|_Q) ≤ Cμ(Q) for all cubes Q" is equivalent to "D(μ|_Q) ≤ C′μ(Q) for all cubes Q".
(b) The statement "for every non-atomic μ, boundedness of R^s_μ on L²(μ) implies W(μ|_Q) ≤ Cμ(Q) for all Q" is equivalent to "for every non-atomic μ, R^s_μ is bounded on L²(μ) if and only if μ has growth and D(μ|_Q) ≤ Cμ(Q) for all Q".
(c) If for each Λ there is A such that D_{ε,R}(μ) ≤ A(∫|R_{ε,R}μ|²dμ+μ(R^d)) for all finite non-atomic μ of growth Λ and all 0 < ε < R, then the first statement in (b) holds.

## 2. What to report

For each statement: VALID / NOT RECONSTRUCTED / FALSE, with a complete proof of your own or the exact place where it fails, and any hypothesis that you found superfluous or missing.
