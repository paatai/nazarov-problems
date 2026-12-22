Curated by Paata Ivanisvili

# Limits of polynomial identities for the s-Riesz transform, and a quantitative form of Marstrand's theorem (N037, N041, N045, N050, N056)

Constructor A. Tuesday 22 December 2026, started 02:53 PT; this version: see `MAIN_READY.txt`.

**Status: OBSTRUCTIONS (Theorems 1, 2, 3) and a REFORMULATION valid for all pairs (Theorem 4, Corollary 5). All proved. The five problems are not solved here for any new pair (s,d).**

1. *Three points are not enough, whatever side information is used (Theorem 1).* For s ≥ 62, d−s ≥ 36, and for s ≥ 32, d−s ≥ 60, there is a "pseudo-random measure of degree three": symmetric functions ρ_1, ρ_2, ρ_3 ≥ 0 that satisfy all inequalities which positivity, sums of squares and the growth condition μ(B(x,r)) ≤ Λr^s impose on the first three correlation functions of a random measure
   (Definition 1), for which the truncated Riesz transforms have bounded mean square, uniformly in the truncations, while the density μ(B(x,r))/r^s oscillates by a fixed amount at every scale. So no argument that uses at most three points of μ, the positivity of μ, the growth condition, sums of squares and weights can bound the oscillation of the density by the Riesz transform.
2. *For the Wolff energy itself no fixed number of points is enough (Theorem 2).* The "s-plane" continued to real s has k-point correlation functions c_k·vol_{k−1}(x_1,…,x_k)^{−(d−s)}. For k < s+2 (and d−s ≥ ⌊k/2⌋−1) they form a pseudo-random measure of degree k with exactly constant density and zero Riesz transform. So for s > 3, d−s ≥ 1, no argument with at most five points proves the Wolff energy bound directly;
   for a proof something non-algebraic is needed that distinguishes integer and non-integer s.
3. *That non-algebraic step can be isolated (Theorem 4, Corollary 5).* For every non-integer s ∈ (0,d) the Wolff energy is comparable, up to the usual error Λ²μ(R^d), with the energy of the density oscillation. This is a quantitative form of Marstrand's theorem. Hence for non-integer s the Mateu–Prat–Verdera conjecture for (s,d) says exactly: the s-Riesz transform of μ is bounded on L²(μ)
   if and only if μ has growth and the oscillation of its density satisfies a Carleson condition. By 1., this last implication has no three-point proof for large s and d−s.

**Not claimed:** anything about the truth of N037, N041, N045, N050, N056 for the open pairs; the existence of a pseudo-random measure of degree ≥ 4 with oscillating density and bounded Riesz transforms (open, Section 7).

**References used as black boxes.** [I] = `targets/riesz-square-function/constructor_A.md` (passed audit and blind reconstruction). [A] = `targets/riesz-null-forms-integer/constructor_A.md`, [A2] = `constructor_A2.md` of the same folder: Theorem 1 uses only the exact certificates of [A2, Table 3] with [A2, Lemma 1]; Theorem 3 uses [A, Section 3] and [A2, Sections 3, 4.3]; Theorems 2, 4 and Corollary 5 use neither.
Marstrand's theorem [Mar64; Mat95, Theorem 14.10]. For k ≥ 6 points only: the binomial series for symmetric matrices [FK94, Ch. XI–XIII; Mui82, Ch. 7].

---

# 1. Claims

**1.1. Notation.** d ≥ 2 is an integer, 0 < s < d real, δ = d−s, K(u) = u|u|^{−s−1}, S = S^{d−1}. For a measure μ: θ(x,r) = μ(B(x,r))/r^s (open balls); μ has *growth* Λ if θ ≤ Λ everywhere. For 0 < ε < R:
 R_{ε,R}μ(x) = ∫_{ε<|x−y|<R}K(x−y)dμ(y), W_{ε,R}(μ) = ∫∫_ε^Rθ(x,r)²(dr/r)dμ(x), D_{ε,R}(μ) = ∫∫_ε^R∫_1^2|θ(x,λr)−θ(x,r)|²dλ(dr/r)dμ(x);
W = W_{0,∞}, D = D_{0,∞}. V_1 = 1 and V_j(x_1,…,x_j) = |(x_2−x_1)∧…∧(x_j−x_1)| = (j−1)!·vol_{j−1}(conv{x_1,…,x_j}).

**1.2. Definitions.** A *kernel with j points* is a bounded Borel function H on (R^d)^j, invariant under translations, with H(0,x′) = 0 for |x′| large (x′ = (x_2,…,x_j)); for j = 1 it is a constant. H(μ) = ∫H dμ^j. A *functional of degree l* is G(x,μ) = G_0+Σ_{j=1}^l∫G_j(y_1−x,…,y_j−x)dμ^j(y) with bounded Borel functions G_j of bounded support, with values in R or R^d; for instance R_{ε,R}μ(x) has degree 1. ∫G(x,μ)dμ(x) is then a sum of kernels with at most l+1 points.

> **Definition 1.** A *pseudo-random measure* of order s, degree k ≥ 3 and growth Λ is a family ρ = (ρ_1,…,ρ_k): ρ_1 = 1; ρ_j ≥ 0 is a symmetric, translation invariant Borel function on (R^d)^j, ρ_j(0,·) is locally integrable, and
> (G) ∫_{B(w,r)}ρ_{j+1}(x_1,…,x_j,y)dy ≤ Λr^sρ_j(x_1,…,x_j) for 1 ≤ j ≤ k−1, all w ∈ R^d, r > 0 and a.e. (x_1,…,x_j);
> (S) Σ_{l,l′=0}^m∬q_l(A)q_{l′}(B)ρ_{i+l+l′}(u,A,B)dAdB ≥ 0 for i ≥ 0, m ≥ 1, i+2m ≤ k, a.e. u ∈ (R^d)^i and all bounded Borel functions q_l on (R^d)^l with bounded support (q_0 a constant; q_0 = 0 if i = 0; A ∈ (R^d)^l, B ∈ (R^d)^{l′});
> (S′) the same with ρ_{i+l+l′}(u,A,B) replaced by Λr^sρ_{i+l+l′}(u,A,B)−∫_{B(u_1,r)}ρ_{i+l+l′+1}(u,A,B,y)dy, for i ≥ 1, i+2m+1 ≤ k, r > 0.
> For a kernel H with j ≤ k points, 𝔼_ρ[H] := ∫H(0,x′)ρ_j(0,x′)dx′.

(If μ is a stationary random measure with intensity one, growth Λ and correlation functions ρ_j, all this holds and 𝔼_ρ[H] is the expectation of H(μ) per unit volume; (S) is E[q²|u] ≥ 0. A random n-plane, moved by all translations, is an example with s = n.)

> **Definition 2.** Let F = Σ_{j≤k}F_j be a sum of kernels with at most k points. The inequality "F(μ) ≥ 0 for measures with growth Λ" *has a proof of degree k* if for all measures μ = f dx, f ≥ 0 bounded with compact support, F(μ) is a finite sum of terms of the following kinds, with kernels that do not depend on f:
> (a) N(μ), where N ≥ 0 is a kernel with at most k points;
> (b) ∫N(x_1,…,x_j)(Λr^s−μ(B(x_1+v,r)))dμ^j, where N ≥ 0 is a kernel with j ≤ k−1 points, v ∈ R^d, r > 0;
> (c) ∫φ(u)(Σ_{l=0}^m∫q_l(u,A)dμ^l(A))²dμ^i(u), i, m ≥ 1, i+2m ≤ k, φ ≥ 0, and the same with the factor Λr^s−μ(B(u_1,r)) if i+2m+1 ≤ k (φ, q_l translation invariant, bounded, φ(0,u′) = 0 and q_l(0,u′,A) = 0 for large arguments);
> (d) ∫_{R^d}(Σ_{l=1}^m∫q_l(A−a)dμ^l(A))²da, m ≥ 1, 2m ≤ k (q_l bounded with bounded support, A−a = (a_1−a,…,a_l−a)).

**1.3. Results.** *Dual certificates* ([A2]). Let 1 < s_0 < d_0 with d_0 an integer, δ_0 = d_0−s_0. For a = (a_1,a_2,a_3) with a_j ∈ (0,δ_0/2), a_1+a_2+a_3 = δ_0, let S_a(P,Q,R) be the sum of P^{−a_{π1}}Q^{−a_{π2}}R^{−a_{π3}} over the distinct permutations. A strict dual certificate for (s_0,d_0) is a finite sum Φ_c = Σ_aκ_aS_a with
ψ̂_l(τ) ≥ 0 for all l ≥ 0, τ ∈ R, ψ̂_1(0) = 0, and ψ̂_l(τ) > 0 for (l,τ) ≠ (1,0), where ψ̂_l(τ) = ∫_Rk_l(t)e^{−iτt}dt, k_l(t) = ∫_{S^{d_0−1}}Φ_c(e^t,e^{−t},2cosh t−2ω·e)P_l(ω·e)dσ(ω), P_l the Gegenbauer polynomial for R^{d_0} with P_l(1) = 1.
By [A2, Theorem 6], (31,91), (61,97) and (101,202) have strict dual certificates (exact arithmetic).

> **Theorem 1 (three points).** Let (s_0,d_0) have a strict dual certificate. Let d be an integer and s real, with s = s_0, d ≥ d_0, or with s ≥ s_0+1, d−s ≥ d_0−s_0. For every Λ > 0 there are a pseudo-random measure ρ of order s, degree 3 and growth Λ in R^d and constants C_1 < ∞, c_1 > 0 such that for all 0 < ε < R
>  𝔼_ρ[∫|R_{ε,R}μ|²dμ] ≤ C_1, 𝔼_ρ[D_{ε,R}] = c_1log(R/ε).
> Consequently, for A > 0 and log(R/ε) > A(1+C_1)/c_1 the inequality
>  (∗) D_{ε,R}(μ) ≤ A(∫|R_{ε,R}μ|²dμ + μ(R^d)) for measures μ with growth Λ
> has no proof of degree three. This holds for all s ≥ 62 with d−s ≥ 36 and for all s ≥ 32 with d−s ≥ 60.
>
> **Theorem 2 (k points).** Let k ≥ 3, s > k−2 and d−s ≥ ⌊k/2⌋−1. For every Λ > 0 there is a pseudo-random measure ρ of order s, degree k and growth Λ in R^d, ρ_j = γ_jV_j^{−(d−s)}, such that for 1 ≤ j ≤ k−1, a.e. (x_1,…,x_j), all r > 0 and 0 < ε < R
>  ∫_{B(x_1,r)}ρ_{j+1}(x_1,…,x_j,y)dy = Λr^sρ_j(x_1,…,x_j), ∫_{ε<|x_1−y|<R}K(x_1−y)ρ_{j+1}(x_1,…,x_j,y)dy = 0.
> Consequently 𝔼_ρ[W_{ε,R}] = Λ²log(R/ε), while 𝔼_ρ[F] = 0 for every F(μ) = ∫R_{ε,R}μ(x)·G(x,μ)dμ(x), G a functional of degree ≤ k−2; and for every A > 0 and every functional Θ of degree ≤ k−3 the inequality W_{ε,R}(μ) ≤ A(∫|R_{ε,R}μ(x)|²(1+Θ(x,μ))dμ(x) + μ(R^d)) for measures with growth Λ has no proof of degree k if log(R/ε) > A/Λ².
>
> **Theorem 3 (homogeneous identities).** Let (s_0,d_0), (s,d) be as in Theorem 1. Put p_s(x,y,z) = K(x−y)·K(x−z)+K(y−x)·K(y−z)+K(z−x)·K(z−y). Let c ≥ 0 and suppose c·p_s(x,y,z) = B_x(y,z)+B_y(x,z)+B_z(x,y)+N(x,y,z) for all triples of distinct points, where B_x(y,z) = B(|x−y|²,|x−z|²,|y−z|²) = B_x(z,y) and N (symmetric in the three points) are continuous functions of the three
> distances, homogeneous of degree −2s in the distances, bounded by C·max^{−s−1}·min^{1−s} (max and min of the three distances), N ≥ 0, and ∬B_x(y,z)f(y)f(z)dydz ≥ 0 for real f ∈ C_c^∞(R^d∖{x}). Then c = 0.
>
> **Theorem 4 (quantitative Marstrand theorem).** Let 0 < s < d and let s be not an integer. There is a constant C = C(d,s) with W(μ) ≤ C(D(μ) + Λ²μ(R^d)) for every finite measure μ with growth Λ. (Always D(μ) ≤ 4W(μ).)
>
> **Corollary 5.** Let 0 < s < d, s not an integer.
> (a) Let μ be non-atomic with growth of degree s. The Wolff energy condition "W(μ|_Q) ≤ Cμ(Q) for all cubes Q" is equivalent to the density condition "D(μ|_Q) ≤ C′μ(Q) for all cubes Q"; in this case all s-dimensional Calderón–Zygmund operators are bounded on L²(μ).
> (b) The Mateu–Prat–Verdera conjecture for (s,d) (if μ is non-atomic and R^s_μ is bounded on L²(μ), then the Wolff energy condition holds) is equivalent to: for every non-atomic μ, R^s_μ is bounded on L²(μ) if and only if μ has growth and satisfies the density condition.
> (c) If for each Λ there is A with (∗) for all finite non-atomic measures of growth Λ and all 0 < ε < R, then the Mateu–Prat–Verdera conjecture holds for (s,d).

**1.4. Ledger.**

| # | Claim | Tag |
|---|---|---|
| 1 | Lemma 1 (testing a proof of degree k), Lemma 2 (volume functions) | [proved]; Lemma 2(c) for m ≥ 3 (k ≥ 6) uses [FK94] |
| 2 | Theorem 2 | [proved]; self-contained for k ≤ 5 |
| 3 | Theorem 1 | [proved], given a strict dual certificate; the three certificates are from [A2] (exact computation there) |
| 4 | Theorem 3 | [proved], with [A, Section 3], [A2, Lemma 3 and Section 4.3] |
| 5 | Theorem 4 | [proved], black box: Marstrand's theorem |
| 6 | Corollary 5 | [proved]; the sufficiency of the Wolff energy condition is known [MPV05; JN19, Appendix A] |
| 7 | Section 8 | [numerical], not used |

---

# 2. Two lemmas

**Lemma 1.** *If "F(μ) ≥ 0 for measures with growth Λ" has a proof of degree k, then 𝔼_ρ[F] ≥ 0 for every pseudo-random measure ρ of degree k and growth Λ.*

*Proof.* Both sides of the identity in Definition 2 are polynomials in f. Replace f by Σ_pt_pf_p, t_p ≥ 0, and compare coefficients: for each j the symmetrizations of the two j-point kernels agree a.e. 𝔼_ρ of a j-point kernel depends only on its symmetrization: for a permutation π, H∘π and H have the same 𝔼_ρ, because ρ_j is symmetric and the change of variables x′ → (x_p−x_{π(1)})_p (with x_1 = 0) has determinant ±1.
So it is enough to see that each term has 𝔼_ρ ≥ 0. (a): ρ_j ≥ 0. (b): 𝔼_ρ = ∫N(0,x′)[Λr^sρ_j(0,x′)−∫_{B(v,r)}ρ_{j+1}(0,x′,y)dy]dx′ ≥ 0 by (G). (c): 𝔼_ρ is the integral over u′ of φ(0,u′) times the form in (S), or (S′), with u = (0,u′). (d): the kernel ∫q_l(A−a)q_{l′}(B−a)da, evaluated with a_1 = 0 and integrated against ρ_{l+l′}, gives
∬q_l(A)q_{l′}(B)ρ_{l+l′}(A,B)dAdB over all of (R^d)^{l+l′}, by translation invariance; so 𝔼_ρ is the form in (S) with i = 0. All integrals converge absolutely, since the kernels are bounded with bounded support and ρ_j(0,·) is locally integrable. ∎
(The same proof works for integrals of such terms with respect to a parameter, if the integrals against ρ_j converge absolutely.)

**Lemma 2 (volume functions).** *Let 0 < s < d, δ = d−s.*
(a) *V_{j+1}(x_1,…,x_j,y) = V_j(x_1,…,x_j)·dist(y,H), H = the affine hull of x_1,…,x_j.*
(b) *Let 1 ≤ j < s+1 and let H be an affine subspace of dimension j−1. Then ∫_{B(w,r)}dist(y,H)^{−δ}dy ≤ c_jr^s for all w, r, with equality if w ∈ H; 0 < c_j < ∞ depends on d, s, j.*
(c) *Let m ≥ 1, i ≥ 0, i+2m ≤ d+1 and δ ≥ m−1. For a.e. u ∈ (R^d)^i the kernel (A,B) ↦ V_{i+2m}(u,A,B)^{−δ} on (R^d)^m×(R^d)^m is positive semi-definite: ∬V_{i+2m}(u,A,B)^{−δ}q(A)q(B)dAdB ≥ 0 for all bounded q with bounded support for which the integral converges absolutely.*

*Proof.* (a) is clear. (b) Write y = (h,v), h ∈ H, v ∈ H^⊥, dim H^⊥ = d−j+1. For fixed h the slice of B(w,r) is a ball in H^⊥; ∫|v|^{−δ}dv over a ball of given radius is largest if the center is 0. So w ∈ H is the worst case, and then the integral is r^{d−δ}∫_{|h|²+|v|²<1}|v|^{−δ}dhdv, finite because δ < d−j+1.
(c) *Linear version.* Let E be a Euclidean space, dim E ≥ 2m, and for A = (a_1,…,a_m), B = (b_1,…,b_m) in E^m put |A| = |a_1∧…∧a_m| and |A∧B| = |a_1∧…∧a_m∧b_1∧…∧b_m|. We show that |A∧B|^{−δ} is a positive semi-definite kernel (on the independent families, where it is a monotone limit of finite kernels). Let U_A be an isometry R^m → span A, similarly U_B, and C = U_A^TU_B. Then |A∧B|² = |A|²|B|²det(I−C^TC).
The factors |A|^{−δ}, |B|^{−δ} do no harm, and det(I−C^TC)^{−δ/2} is the increasing limit as z ↑ 1 of κ_z(A,B) = det(I−zC^TC)^{−δ/2}, 0 < z < 1. So let us show that κ_z is positive semi-definite. Put α = δ/2 ≥ (m−1)/2 and expand det(I−zC^TC)^{−α} = Σ_nz^nZ_n^{(α)}(A,B).
 *m = 1:* C is a number, C² = ⟨U_A,U_B⟩², and Z_n^{(α)} = ((α)_n/n!)⟨U_A,U_B⟩^{2n} is positive semi-definite.
 *α = ½, any m:* the Gaussian integral over R^m×R^m gives det(I−zC^TC)^{−1/2} = π^{−m}∬exp(−|g|²−|h|²+2√z⟨U_Ah,U_Bg⟩)dgdh. Odd powers of √z vanish, so Z_n^{(1/2)}(A,B) = π^{−m}(4^n/(2n)!)∬e^{−|g|²−|h|²}⟨U_Ah,U_Bg⟩^{2n}dgdh = (4^n/(2n)!)⟨τ_A,τ_B⟩ with the tensors τ_A = π^{−m/2}∫e^{−|h|²}(U_Ah)^{⊗2n}dh. So it is positive semi-definite.
 *m = 2, α ≥ ½:* with x = tr C^TC, y = (det C)², det(I−zC^TC) = 1−zx+z²y, so Z_n^{(α)} = y^{n/2}C_n^{(α)}(x/(2√y)) (Gegenbauer polynomials, generating function (1−2hξ+h²)^{−α}). For α ≥ ½ one has C_n^{(α)} = Σ_{p≤n/2}c_{n,p}C_{n−2p}^{(1/2)} with c_{n,p} ≥ 0 [DLMF, 18.18.16]. Hence Z_n^{(α)} = Σ_pc_{n,p}y^pZ_{n−2p}^{(1/2)}.
Here y = ⟨u_1∧u_2,v_1∧v_2⟩² for orthonormal bases of the two planes, a positive semi-definite kernel, and products and sums of positive semi-definite kernels are positive semi-definite.
 *m ≥ 3, α ≥ (m−1)/2:* det(I−zX)^{−α} = Σ_κz^{|κ|}((α)_κ/|κ|!)C_κ(X) over partitions κ with at most m parts, C_κ = zonal polynomials, (α)_κ = Π_{p=1}^m(α−(p−1)/2)_{κ_p} ≥ 0. With the projections Π_A = U_AU_A^T, Π_B we have C_κ(C^TC) = C_κ(Π_AΠ_B), and (X,Y) ↦ C_κ(XY) is, up to a positive factor, the reproducing kernel of the irreducible subspace with index κ in the space of
homogeneous polynomials on the symmetric matrices (with the scalar product ⟨p,q⟩ = p(∂)q, whose reproducing kernels are tr(XY)^n/n! = Σ_{|κ|=n}C_κ(XY)/n!); so it is positive semi-definite [FK94, Ch. XI–XIII; Mui82, Ch. 7].
 *i ≥ 1:* let E be the orthogonal complement of span(u_p−u_1), dim E = d−i+1 ≥ 2m, and P the projection onto E. Then V_{i+2m}(u,A,B) = V_i(u)|A′∧B′| with a′_p = P(a_p−u_1), b′_p = P(b_p−u_1).
 *i = 0:* for M > 0 and x ∈ R^d let x̂ = (M,x) ∈ R^{d+1}. The components of x̂_1∧…∧x̂_{2m} with the first basis vector form M times a vector of length V_{2m}(x_1,…,x_{2m}), so |x̂_1∧…∧x̂_{2m}|² = M²V_{2m}²+|x_1∧…∧x_{2m}|². Hence (M^{−1}|Â∧B̂|)^{−δ} increases to V_{2m}(A,B)^{−δ} as M → ∞, and the linear version applies in R^{d+1}, d+1 ≥ 2m. ∎

---

# 3. Proof of Theorem 2

Let γ_1 = 1, γ_{j+1} = Λγ_j/c_j (1 ≤ j ≤ k−1; k−1 < s+1) and ρ_j = γ_jV_j^{−δ}. These functions are positive, symmetric and translation invariant. By Lemma 2(a), (b), ∫_{B(w,r)}ρ_{j+1}(x_1,…,x_j,y)dy ≤ Λr^sρ_j(x_1,…,x_j), with equality if w is one of the points x_p. This is (G) and the first identity of the theorem; by induction ρ_j(0,·) is locally integrable.
*Riesz transform.* The reflection y ↦ 2x_1−y preserves dist(y,H), because x_1 ∈ H, and changes the sign of K(x_1−y). So the second integral, which converges absolutely, is 0.
*(S).* Here i+2m ≤ k < s+2 < d+2, so i+2m ≤ d+1, and δ ≥ ⌊k/2⌋−1 ≥ m−1. Let b_x(y) = Λ^{−1}1_{B(x,1)}(y). By constancy of the density ∫b_x(y)ρ_{j+1}(x_1,…,x_j,y)dy = ρ_j(x_1,…,x_j) if x is one of the x_p, j ≤ k−1. For l < m let q̃_l(A) = q_l(a_1,…,a_l)b_x(a_{l+1})…b_x(a_m) with x = u_1 if i ≥ 1, x = a_1 if i = 0 (then l ≥ 1), and q̃_m = q_m.
Integrating out the additional variables one after the other, we get ∬q̃_l(A)q̃_{l′}(B)ρ_{i+2m}(u,A,B)dAdB = ∬q_lq_{l′}ρ_{i+l+l′}(u,A,B)dAdB. So the form in (S) is ∬q̃(A)q̃(B)ρ_{i+2m}(u,A,B)dAdB, q̃ = Σ_lq̃_l, which is ≥ 0 by Lemma 2(c).
*(S′).* The expression is identically 0, by constancy of the density at u_1.
*Consequences.* The kernel of W_{ε,R} is ∫_ε^Rr^{−2s−1}1_{|x−y|<r}1_{|x−z|<r}dr, so 𝔼_ρ[W_{ε,R}] = ∫_ε^Rr^{−2s−1}(Λr^s)²dr = Λ²log(R/ε). If F(μ) = ∫R_{ε,R}μ(x)·G(x,μ)dμ(x), F is a sum of kernels K(x_1−y)1_{ε<|x_1−y|<R}·G_{j−1}(x_2−x_1,…,x_j−x_1) with j+1 ≤ k points, and 𝔼_ρ[F] = 0 by integration in y.
The functional ∫|R_{ε,R}μ|²(1+Θ)dμ is of this form. If the inequality in the theorem had a proof of degree k, Lemma 1 would give 0 ≤ A−Λ²log(R/ε). ∎

---

# 4. Proof of Theorem 1

If ρ is a pseudo-random measure of growth Λ′ and λ > 0, then (λ^{j−1}ρ_j)_j is one of growth λΛ′ (this is μ → λμ), and 𝔼 of three-point kernels is multiplied by λ². So it is enough to construct ρ with some growth constant.

**4.1. The pair (s_0,d_0).** Let ρ^{pl} be the object of Theorem 2 for k = 3, order s_0, in R^{d_0} (s_0 > 1), with constants γ_2, γ_3 and growth 1. Let C_0 = Σ_a|κ_a|·#(permutations of a), 0 < η ≤ γ_3/C_0, and
 ρ_1 = 1, ρ_2 = γ_2|x−y|^{−δ_0}, ρ_3 = γ_3V_3^{−δ_0}+ηΦ_c(|x−y|²,|x−z|²,|y−z|²).
V_3 is at most the product of any two of the three distances. Hence, with α_j = δ_0/2−a_j ≥ 0, Σα_j = δ_0/2, V_3^{δ_0} ≤ (QR)^{α_1}(PR)^{α_2}(PQ)^{α_3} = P^{a_1}Q^{a_2}R^{a_3}, since α_2+α_3 = δ_0−a_2−a_3 = a_1 etc. (P, Q, R the squared distances). So |Φ_c| ≤ C_0V_3^{−δ_0} and
 (4.1) 0 ≤ ρ_3 ≤ 2γ_3V_3^{−δ_0} = 2ρ_3^{pl}.
So (G) holds with constant 2. (S) for i = 0, m = 1 holds because ρ_2 = ρ_2^{pl}. (S) for i = 1, m = 1: the form of ρ is the form of ρ^{pl} plus η∬q(y)q(z)Φ_c(0,y,z)dydz. Let G = R×S^{d_0−1}, g(t,ω) = e^{s_0t}q(e^tω) ∈ L²(G). With y = e^tω, z = e^{t′}ω′: Φ_c(0,y,z) = e^{−δ_0(t+t′)}ψ_c(t−t′,2ω·ω′), ψ_c(t,C) = Φ_c(e^t,e^{−t},2cosh t−C), and dydz = e^{d_0(t+t′)}dtdt′dσdσ′. So the integral is
∬_{G×G}g(t,ω)g(t′,ω′)ψ_c(t−t′,2ω·ω′). Since ψ_c ∈ L¹(G) and its multipliers ψ̂_l are ≥ 0, it is ≥ 0. (S′) is empty for k = 3. So ρ is a pseudo-random measure of degree 3.

**4.2. Expectations.** Each monomial of Φ_c gives on G the function e^{(a_2−a_1)t}(2cosh t−C)^{−a_3}; since 2a_3 < δ_0 < d_0−1, its integral over the sphere is bounded, and it is O(e^{−β|t|}) for |t| ≥ 1 with β = δ_0−2max a_j > 0. So |k_0(t)|+|k_1(t)| ≤ C_2e^{−β|t|}. Let χ be a bounded Borel function in L²(R)∩L¹(R) and q(y) = |y|^{−s_0}χ(log|y|). As in 4.1,
 (4.2) ∬q(y)q(z)Φ_c(0,y,z)dydz = |S|∬χ(t)χ(t′)k_0(t−t′)dtdt′ = (|S|/2π)∫|χ̂(τ)|²ψ̂_0(τ)dτ,
 (4.3) ∬q(y)q(z)(ŷ·ẑ)Φ_c(0,y,z)dydz = |S|∬χ(t)χ(t′)k_1(t−t′)dtdt′ = −(|S|/2)∬|χ(t)−χ(t′)|²k_1(t−t′)dtdt′ (ŷ = y/|y|),
the last step because ∫k_1 = ψ̂_1(0) = 0. If |χ| ≤ M and χ has total variation ≤ M′, then ∫|χ(t+h)−χ(t)|²dt ≤ 2MM′|h|, so (4.3) is at most |S|MM′∫|h||k_1(h)|dh in absolute value.
*Riesz transform.* The part ρ_3^{pl} contributes 0 by Theorem 2. For the part ηΦ_c take χ = 1_{(log ε,log R)}, M = 1, M′ = 2: 𝔼_ρ[∫|R_{ε,R}μ|²dμ] ≤ C_1 := 2η|S|∫|h||k_1(h)|dh.
*Density.* θ(0,λr)−θ(0,r) = ∫q dμ with q(y) = |y|^{−s_0}χ_λ(log(|y|/r)), χ_λ(t) = e^{s_0t}(λ^{−s_0}1_{t<log λ}−1_{t<0}). The part ρ_3^{pl} contributes (1−1)² = 0, by constancy of its density. So 𝔼_ρ|θ(0,λr)−θ(0,r)|² = η(|S|/2π)∫|χ̂_λ|²ψ̂_0dτ =: g(λ), independent of r, and g(λ) > 0 for λ > 1, because ψ̂_0 > 0 and χ_λ ≢ 0.
Hence 𝔼_ρ[D_{ε,R}] = c_1log(R/ε), c_1 = ∫_1^2g(λ)dλ > 0.

**4.3. Larger d.** Let d_1 > d_0, L_0 = R^{d_0} ⊂ R^{d_1}, dg the normalized Haar measure of O(d_1). For Borel f ≥ 0 on (R^{d_1})^i, i = 1, 2, polar coordinates and the Blaschke–Petkantschin formula give ∫_{O(d_1)}∫_{L_0^i}f(gy)dydg = b_i∫f(y)V_{i+1}(0,y)^{−(d_1−d_0)}dy with constants b_i > 0. For ρ from 4.1 put ρ_1^{(1)} = 1, ρ_2^{(1)} = b_1ρ_2V_2^{−(d_1−d_0)},
ρ_3^{(1)} = b_2ρ_3V_3^{−(d_1−d_0)} (ρ_2, ρ_3 as functions of the distances). Then for kernels H in R^{d_1} with at most three points
 (4.4) 𝔼_{ρ^{(1)}}[H] = ∫_{O(d_1)}𝔼_ρ[(H∘g)|_{L_0}]dg.
In the same way the form in (S), i = 1, for q is the average over g of the form of ρ for q∘g|_{L_0}; so it is ≥ 0. For i = 0, ρ_2^{(1)} = const·|x−y|^{−(d_1−s_0)} is positive definite. By (4.1), 0 ≤ ρ_3^{(1)} ≤ const·V_3^{−(d_1−s_0)}, and Lemma 2(b) for (s_0,d_1) gives (G) with some constant. So ρ^{(1)} is a pseudo-random measure of order s_0 and degree 3 in R^{d_1}.
By (4.4), kernels that are invariant under rotations have the same expectation as in 4.2. So 4.2 holds for ρ^{(1)}, and more generally, for ρ as well as for ρ^{(1)} and for q(y) = |y|^{−s_0}χ(log|y|) with χ as in 4.2,
 (4.5) ∬q(y)q(z)(ŷ·ẑ)ρ_3(0,y,z)dydz = η·(4.3); ∬q(y)q(z)ρ_3(0,y,z)dydz = η·(4.2) if ∫χdt = 0.
Indeed ρ_3^{pl} contributes 0 to the first integral (it is even in z) and (s_0∫χdt)² to the second one, by constancy of the density.

**4.4. Larger s.** Let s ≥ s_0+1, d−s ≥ d_0−s_0, j = s−s_0. If j is an integer, let d_1 = d−j ≥ d_0 and j′ = j; if not, let d_1 = d_0 and j′ = d−d_0 > j > 1. Let ρ^{(1)} be the object of 4.1 or 4.3 for (s_0,d_1). In R^{j′} let λ_1 = λ_2 = λ_3 = 1 (Lebesgue measure) if j′ = j, and otherwise let (λ_1,λ_2,λ_3) be the object of Theorem 2 for k = 3 and order j ∈ (1,j′). In both cases λ satisfies (S), (G),
λ_3(0,t,−t′) = λ_3(0,t,t′), and it has constant density: ∫_{|t|<r}λ_2(0,t)dt = Λ_λr^j, ∫_{|t′|<r}λ_3(0,t,t′)dt′ = Λ_λr^jλ_2(0,t). For x_p = (y_p,t_p) ∈ R^{d_1}×R^{j′} = R^d put
 ρ_i(x_1,…,x_i) = ρ_i^{(1)}(y_1,…,y_i)·λ_i(t_1,…,t_i), i = 1, 2, 3.
*(G)* holds, since B((w,w′),r) ⊂ B(w,r)×B(w′,r) and s_0+j = s. *(S), i = 0:* a product of two positive definite functions. *(S), i = 1:* for q = Σ_{n=1}^Nf_n(y)g_n(t) the form is Σ_{n,n′=0}^Nc_nc_{n′}α_{nn′}β_{nn′}, c_0 = q_0, c_n = 1 for n ≥ 1, where α_{nn′} = ∬f_nf_{n′}ρ_3^{(1)}(0,y,z)dydz, α_{0n} = ∫f_nρ_2^{(1)}(0,y)dy, α_{00} = 1, and β the same for g_n, λ.
Both matrices are positive semi-definite by (S), so their entrywise product is, too. General q are limits of such sums (uniformly bounded, a.e., in a fixed ball), and ρ_2, ρ_3 are locally integrable.
*Riesz transform.* K(x)·K(x̃) = (y·ỹ+t·t̃)(|x||x̃|)^{−s−1}, x = (y,t), x̃ = (ỹ,t̃). The part with t·t̃ has expectation 0, because λ_3(0,t,−t̃) = λ_3(0,t,t̃). For radial functions, ∬f(|t|)f′(|t̃|)λ_3(0,t,t̃)dtdt̃ = (Λ_λj)²∫_0^∞f u^{j−1}du∫_0^∞f′u^{j−1}du. So 𝔼_ρ[∫|R_{ε,R}μ|²dμ] = (Λ_λj)²∬q(y)q(ỹ)(ŷ·ŷ̃)ρ_3^{(1)}(0,y,ỹ)dydỹ with q(y) = |y|∫_0^∞1_{ε²<|y|²+u²<R²}(|y|²+u²)^{−(s+1)/2}u^{j−1}du = |y|^{−s_0}χ(log|y|),
χ(log a) = h(√(R²/a²−1))−h(√(ε²/a²−1)), h(v) = ∫_0^v(1+w²)^{−(s+1)/2}w^{j−1}dw (√ of a negative number is replaced by 0). Both terms decrease in a from h(∞) < ∞ to 0. So 0 ≤ χ ≤ h(∞), the total variation is at most 2h(∞), and χ(log a) ≤ C(a/ε)^{s_0+1} for a < ε, χ = 0 for a ≥ R. By (4.5) and 4.2 the expectation is at most C_1 := 2(Λ_λj h(∞))²η|S|∫|h′||k_1(h′)|dh′.
*Density.* θ(0,λr)−θ(0,r) has, after integration in t, the function q(y) = ∫_0^∞[(λr)^{−s}1_{|y|²+u²<λ²r²}−r^{−s}1_{|y|²+u²<r²}]u^{j−1}du = |y|^{−s_0}χ_λ(log(|y|/r)). Here ∫χ_λdt = ∫_0^∞q(a)a^{s_0−1}da is a constant times (λr)^{−s}(λr)^s−r^{−s}r^s = 0, χ_λ ≢ 0, and χ_λ ∈ L¹∩L² is bounded (q is bounded with bounded support, s_0 > 0). By (4.5), 𝔼_ρ|θ(0,λr)−θ(0,r)|² = (Λ_λj)²η(|S|/2π)∫|χ̂_λ|²ψ̂_0dτ > 0, independent of r. So 𝔼_ρ[D_{ε,R}] = c_1log(R/ε), c_1 > 0.

**4.5. Conclusion.** This proves the first part. If (∗) had a proof of degree three, Lemma 1 would give 0 ≤ A(C_1+1)−c_1log(R/ε). (61,97) gives s ≥ 62, d−s ≥ 36; (31,91) gives s ≥ 32, d−s ≥ 60. ∎

---

# 5. Proof of Theorem 3

Theorem 1 is about bounded kernels of bounded range. Theorem 3 is the version for the scale-invariant identities used in [I], [A], [A2]; for N = 0 it is contained in [A2, Theorem 5].

**5.1. Pairing.** Functions of the squared distances (P,Q,R) = (|x−y|²,|x−z|²,|y−z|²) of degree −d define functions F̃(y,z) (x = 0), homogeneous of degree −2d on R^{2d}. If F̃ ∈ L¹(Σ), Σ the unit sphere of R^{2d}, put ⟨F⟩ = ∫_ΣF̃dσ_Σ. (P1) If n > 0 is continuous on R^{2d}∖{0}, homogeneous of degree 2, and ∫_0^∞g(ϱ)dϱ/ϱ = 2, g ≥ 0, then ⟨F⟩ = ∬F̃(y,z)g(n(y,z))dydz (polar coordinates). (P2) ⟨F∘π⟩ = ⟨F⟩ for permutations π of (P,Q,R)
(the maps (y,z) ↦ (z,y), (−y,z−y) have determinant ±1). (P3) With G = R×S^{d−1}, f(t,C) = F(e^t,e^{−t},2cosh t−C): ⟨F⟩ = |S|∫_Gf(t,2ω·e)dtdσ(ω) (take n = |y|²; [A2, proof of Lemma 2]).
Write β for the function of a kernel B on G. The bound in Theorem 3 gives |β(t,C)| ≤ C(1+(2cosh t−C)^{(1−s)/2}) for |t| ≤ 1 and |β| ≤ Ce^{−|t|} for |t| ≥ 1 ([A, (2.4)]). p_s satisfies the same bound: if |x−y| is the smallest distance, |K(x−y)·(K(x−z)−K(y−z))| ≤ C min^{1−s}max^{−s−1} and |K(z−x)·K(z−y)| ≤ C max^{−2s}, s > 1. On G, V_3 = (1−C²/4)^{1/2}, independent of t.

**Lemma 3.** *Let 1 < s < d.* (a) *If B satisfies the bound, BV_3^{−δ} ∈ L¹(Σ); if also ∬B_xff ≥ 0 as in Theorem 3, ⟨BV_3^{−δ}⟩ ≥ 0.* (b) *⟨p_sV_3^{−δ}⟩ = 0.*
*Proof.* (a) ∫_S(1−(ω·e)²)^{−δ/2}dσ = const∫_{−1}^1(1−c²)^{(s−3)/2}dc < ∞, so the part |t| ≥ 1 converges. For |t| ≤ 1 and w = 1−ω·e near 0, 2cosh t−2ω·e ≥ c(t²+w); with 0 < α < min(1,s−1), (t²+w)^{(1−s)/2} ≤ |t|^{−α}w^{(1−s+α)/2}, and the density of V_3^{−δ}dσ is ≤ Cw^{(s−3)/2}dw; the product is integrable, since (1−s+α)/2+(s−3)/2 = −1+α/2. Near ω·e = −1, β is bounded.
Positivity: for f ∈ C_c^∞(R^d∖{0}), h(t,ω) = e^{δt}f(e^tω), ∬B_0ff = ∬β(t−t′,2ω·ω′)h h′; as β ∈ L¹(G), this form is ≥ 0 on L²(G). Take h = 1_{[0,T]}(t)ω^μ for the multi-indices |μ| = 2k, multiply by the multinomial coefficients, sum, divide by T and let T → ∞: ∫_Gβ(t,2ω·e)(ω·e)^{2k}dtdσ ≥ 0. Since (1−c²)^{−δ/2} = Σ_k((δ/2)_k/k!)c^{2k} with non-negative coefficients, dominated convergence gives the claim.
(b) Integrability: (a). Let T = K(x−y)·K(x−z), on G it is C/2. For ε > 0 let w_ε = (min(P,Q,R)/max(P,Q,R))^{ε/2}, symmetric, of degree 0, 0 < w_ε ≤ 1, w_ε → 1. For t ≤ −1, P = e^t is the smallest side (Q ≥ e, R ≥ (e^{1/2}−e^{−1/2})² > e^{−1}) and R/Q = 1−Ce^t+e^{2t}; so w_ε = e^{−ε|t|}min(1,Q/R)^{ε/2} and |w_ε−e^{−ε|t|}| ≤ C′εe^{−|t|} for |t| ≥ 1. Hence TV_3^{−δ}w_ε ∈ L¹(Σ), and by (P2) and dominated convergence
⟨p_sV_3^{−δ}⟩ = lim_{ε→0}⟨p_sV_3^{−δ}w_ε⟩ = 3lim_{ε→0}⟨TV_3^{−δ}w_ε⟩. For fixed t the integral of (C/2)(1−C²/4)^{−δ/2} over S is 0 (odd). So the part |t| ≥ 1 of ⟨TV_3^{−δ}w_ε⟩ is O(ε), and the part |t| ≤ 1 tends to 0 by dominated convergence. ∎

**5.2. Reduction to (s_0,d_0).** *s = s_0, d ≥ d_0:* the identity, the bound and N ≥ 0 do not involve d; positivity of B in R^d implies positivity in R^{d_0} ([A2, Section 4.3, proof of (ii), first case]). *s ≥ s_0+1:* apply the fibre integration I_j, j = s−s_0, of [A, Section 3], with j′ = d−d_0 ≥ j. By [A, (3.4)] I_jp_s = κ_1p_{s_0}, κ_1 > 0; I_j commutes with permutations; I_jB, I_jN satisfy the bound for s_0 ([A, Lemma 3.2], exponents s+1, s−1; s−1 > j);
I_jB is positive in R^{d_0} ([A, proof of Lemma 3.4]); I_jN ≥ 0, because I_j integrates against a non-negative density. So it is enough to treat (s_0,d_0).

**5.3. The pair (s_0,d_0).** Let Φ = V_3^{−δ_0}+εΦ_c, 0 < ε < 1/C_0; by 4.1, 0 < (1−εC_0)V_3^{−δ_0} ≤ Φ ≤ 2V_3^{−δ_0} on non-degenerate triangles, and Φ is symmetric. Multiply the identity by Φ and integrate; by (P2)
 c⟨p_sΦ⟩ = 3⟨BV_3^{−δ_0}⟩+3ε⟨BΦ_c⟩+⟨NΦ⟩.
Left side: ⟨p_sV_3^{−δ_0}⟩ = 0 by Lemma 3(b), and ⟨p_sΦ_c⟩ = 3⟨TΦ_c⟩ = 3|S|ψ̂_1(0) = 0 ([A2, Lemma 2]; TΦ_c ∈ L¹(Σ) because a_j < δ_0/2). Right side: the first term is ≥ 0 by Lemma 3(a), the second equals (3ε/2π)Σ_lN(l)∫b̂_lψ̂_ldτ ≥ 0 ([A2, Lemma 3]; b̂_l ≥ 0 are the multipliers of β), the third is ≥ 0. So all three are 0. N = 0, since NΦ ≥ 0 is continuous and Φ > 0;
b̂_l(τ) = 0 for (l,τ) ≠ (1,0), hence β = 0 and B = 0. So c·p_s = 0 and c = 0. ∎

---

# 6. Theorem 4 and Corollary 5

**Lemma 4 (rigidity).** *Let ν ≠ 0 be a measure, finite on bounded sets, such that for every y ∈ supp ν and r > 0, θ_ν(y,2r) = θ_ν(y,3r) = θ_ν(y,r). Then s is an integer.*
*Proof.* For fixed y, g(r) = θ_ν(y,r) is left-continuous (open balls) and g(2^a3^br) = g(r) for integers a, b; {2^a3^b} is dense in (0,∞). For r < r′ choose h_n = 2^{a_n}3^{b_n} < r′/r, h_n → r′/r; then g(r) = g(h_nr) → g(r′). So ν(B(y,r)) = c_yr^s, and c_y > 0. For y, y′ ∈ supp ν, c_yr^s ≤ c_{y′}(r+|y−y′|)^s; r → ∞ gives c_y = c_{y′}. So the s-density of ν exists and is positive and finite ν-a.e., and s is an integer by Marstrand's theorem. ∎

**6.1. Smoothed densities.** Let 0 ≤ φ_1 ≤ φ_2 ≤ … be non-increasing functions in C_c^∞([0,1)), equal to 1 near 0, φ_n ↑ 1_{[0,1)}. For a measure ν let θ_n^ν(y,t) = t^{−s}∫φ_n(|z−y|/t)dν(z), λ_1 = 2, λ_2 = 3, Δ_{n,p}^ν(y,t) = θ_n^ν(y,λ_pt)−θ_n^ν(y,t). By the layer-cake formula θ_n^ν(y,t) = ∫_0^1(−φ_n′(u))u^sθ_ν(y,tu)du.

**Lemma 5 (compactness).** *Let s be not an integer and A ≥ 1. There are N ≥ 1, η > 0, depending only on d, s, A, such that for every measure ν with ν(B(0,1)) = 1 and ν(B(0,R)) ≤ AR^{s+1/2} for R ≥ 1:* Σ_{n≤N}Σ_{p≤2}∫_{B(0,N)}∫_{1/N}^N|Δ_{n,p}^ν(y,t)|²(dt/t)dν(y) ≥ η.
*Proof.* Otherwise for each N there is ν_N with these properties and the sum < 1/N. A subsequence converges weakly to ν, and ν(closed unit ball) ≥ 1. For fixed n, p, Δ_{n,p}^{ν_N} → Δ_{n,p}^ν uniformly on compact sets of (y,t) ∈ R^d×(0,∞), because the functions z ↦ φ_n(|z−y|/t) form a compact set in C_c. So ∫χ∫_{1/R}^R|Δ_{n,p}^ν|²(dt/t)dν = 0 for χ ∈ C_c, χ ≥ 0, R > 1, and by continuity Δ_{n,p}^ν(y,t) = 0 for y ∈ supp ν, t > 0.
With n → ∞, θ_ν(y,2t) = θ_ν(y,3t) = θ_ν(y,t). By Lemma 4 s is an integer, a contradiction. ∎

**6.2. D controls the smoothed differences.** For y ∈ supp μ let f(τ) = θ(y,e^τ), ω_y(a) = ∫_R|f(τ+a)−f(τ)|²dτ ∈ [0,∞], E_y = ∫_0^∞∫_1^2|θ(y,λr)−θ(y,r)|²dλdr/r ≥ ∫_0^{log 2}ω_y(a)da. Then ω_y(a) ≤ C(1+|a|)²E_y: ω_y(a+b)^{1/2} ≤ ω_y(a)^{1/2}+ω_y(b)^{1/2} and ω_y(−a) = ω_y(a). For 0 ≤ a ≤ ½log 2 average ω_y(a)^{1/2} ≤ ω_y(b)^{1/2}+ω_y(b−a)^{1/2} over b ∈ [½log 2,log 2]; for larger a use steps ≤ ½log 2.
By the layer-cake formula |Δ_{n,p}^μ(y,t)|² ≤ C_n∫_0^1|θ(y,λ_ptu)−θ(y,tu)|²du, hence
 (6.1) ∫∫_0^∞|Δ_{n,p}^μ(y,t)|²(dt/t)dμ(y) ≤ C_n∫ω_y(log λ_p)dμ(y) ≤ C_nD(μ).

**6.3. Proof of Theorem 4.** (The scheme of [I, 6.4]; only one kind of bad pair is needed.) D ≤ 4W because |a−b|² ≤ 2a²+2b² and dr/r is invariant. Let Λ = 1. For 0 < δ_0 < 1, W_{δ_0} = ∫∫_{δ_0}^∞θ²(dr/r)dμ < ∞ (θ ≤ min(1,μ(R^d)r^{−s})). Let A_0 ≥ 1. A pair (x,r), x ∈ supp μ, r ≥ δ_0, is *bad* if θ(x,t) > A_0(t/r)^{1/2}θ(x,r) for some t ≥ r, otherwise *good*.
*Bad pairs.* θ(x,t′) ≥ 2^{−s}θ(x,t) for t′ ∈ [t,2t], so θ(x,r)² ≤ A_0^{−2}(r/t)θ(x,t)² ≤ CA_0^{−2}∫_r^∞(r/t′)θ(x,t′)²dt′/t′. Integrating, ∫∫_{bad}θ² ≤ C_1A_0^{−2}W_{δ_0}. Fix A_0 = A_0(d,s) with C_1A_0^{−2} ≤ ½.
*Good pairs.* Let N, η be from Lemma 5 for A = A_0. Let (x,r) be good, r ≥ Nδ_0, ν(F) = μ(x+rF)/μ(B(x,r)). Then ν(B(0,1)) = 1, ν(B(0,R)) = R^sθ(x,Rr)/θ(x,r) ≤ A_0R^{s+1/2} for R ≥ 1, and Δ_{n,p}^ν(y,t) = Δ_{n,p}^μ(x+ry,rt)/θ(x,r). So
 ηθ(x,r)² ≤ μ(B(x,r))^{−1}∫_{B(x,Nr)}∫_{r/N}^{Nr}Σ_{n≤N,p≤2}|Δ_{n,p}^μ(y,t)|²(dt/t)dμ(y).
Integrate over the good pairs with r ≥ Nδ_0 with respect to (dr/r)dμ(x). ∫_{B(y,Nr)}dμ(x)/μ(B(x,r)) ≤ C(d)N^d (cover B(y,Nr) by C(d)N^d balls of radius r/2), and ∫_{t/N}^{Nt}dr/r = 2log N. With (6.1) the result is ≤ CD(μ).
*Remaining pairs,* δ_0 ≤ r ≤ Nδ_0: θ ≤ 1, contribution ≤ (log N)μ(R^d). So W_{δ_0} ≤ ½W_{δ_0}+(log N)μ(R^d)+CD(μ), with constants depending only on d and s. As W_{δ_0} < ∞, W_{δ_0} ≤ 2(log N)μ(R^d)+2CD(μ). Let δ_0 → 0. ∎

**6.4. Proof of Corollary 5.** (a) Apply Theorem 4 and D ≤ 4W to μ|_Q. The Wolff energy condition implies the boundedness of the operators [MPV05; JN19, Appendix A]. (b) Boundedness of R^s_μ for non-atomic μ implies growth ([I, 6.5]). If the conjecture holds for (s,d), then boundedness implies growth and the Wolff energy condition, hence the density condition by (a); conversely growth and the density condition imply boundedness by (a). If the equivalence holds, boundedness implies growth and the density condition, hence the Wolff energy condition by (a).
(c) Let R^s_μ be bounded on L²(μ), μ non-atomic; then μ has growth Λ, and ‖R_{ε,R}μ|_Q‖²_{L²(μ|_Q)} ≤ C_Rμ(Q) for all ε, R, because R_{ε,R} is a difference of two truncations. (∗) for μ|_Q gives D_{ε,R}(μ|_Q) ≤ A(C_R+1)μ(Q). Let ε → 0, R → ∞ and use (a). ∎

**6.5. Remarks.** (1) *The dyadic difference alone* (λ = 2) is not covered: in the limit one gets log-periodic densities, and we do not know an analogue of Marstrand's theorem for them. (2) *Integer s = n:* D = 0 and W = ∞ for H^n on an n-plane, so Theorem 4 fails; this is also what Theorem 2 expresses for integer s. For n = 1 in the plane Tolsa proved that growth and the dyadic density condition are equivalent to the boundedness of the Cauchy transform.
(3) So the criterion "growth and Carleson condition for the density oscillation" characterizes the boundedness of the Riesz transform for s = 1 in the plane, for 0 < s < 1 ([MPV05]), for d−1 < s < d ([JNRT20]) and for the non-integer pairs of [I] and [A]. The Mateu–Prat–Verdera conjecture says that it does so for all non-integer s.

---

# 7. What this means for the three ideas, and what stays open

**(1) Forms of higher degree.** For the Wolff energy itself: excluded for k < s+2 points, d−s ≥ ⌊k/2⌋−1 (Theorem 2). Five-point forms ∫|R^sμ|²Θdμ, ∫|R^sμ|⁴dμ can therefore give the Wolff bound directly only for s ≤ 3, which is already covered. The way out is the one of [I]: control the oscillation, and use a non-algebraic step (here Theorem 4) at the end.
For the density oscillation: excluded for three points (Theorem 1), open for four and more points. What would be needed is a family (ρ_1,…,ρ_k), k ≥ 4, as in Definition 1 with the two expectations of Theorem 1. For k = 4 one has to find a symmetric ρ_4 ≥ 0 for the given ρ_3 such that ρ_4 is positive semi-definite in two points for every position of the two others (after subtraction of ρ_3⊗ρ_3/ρ_2), positive semi-definite as a kernel on pairs, and compatible with the growth condition (S′).
The obvious candidates, products of V_4^{−δ} with 1+(small sum of the corrections of Theorem 1 over the four triples), do not obviously satisfy the first condition. So a dual object for five-point forms is neither excluded nor constructed here. [open]

**(2) Growth condition, stopping time, near-maximal density.** At degree three the growth condition and weights that depend on the density do not help (Theorem 1). Used non-algebraically they give Theorem 4, i.e. everything for non-integer s except the control of the density oscillation by the Riesz transform. What remains for all open pairs of N041 and N045 is one implication between scalar quantities:
 *if R^s_μ is bounded on L²(μ), s not an integer, then D(μ|_Q) ≤ Cμ(Q) for all cubes Q.*
It is equivalent to the conjecture (Corollary 5(b)). For s = 1 it is known, through the curvature of measures.

**(3) Ascent.** A good pair (s_0,d_0) cannot produce a three-point proof for (s,d) in the range of Theorem 1, not even with a non-negative remainder (Theorem 3). For product measures ν×H^j the (s+j)-Riesz transform is c·R^sν; this is descent only.

**Certificates cannot have ψ̂_0 ≡ 0** [sketch, not used]. The part of degree l = 0 of a dual certificate is never zero: otherwise, for fixed x, y, the mean of Φ_c(x,y,y+v) over |v| = r is 0 for all r. The leading term k(v/|v|)|v|^{−λ} of the singularity at v = 0 then has mean zero over the sphere, and so has its Fourier transform k̃(ζ/|ζ|)|ζ|^{λ−d}; but k̃ ≥ 0, since the multipliers are ≥ 0 at high frequencies. So k = 0. This shows why the oscillation of the density is the quantity that three-point forms lose.

---

# 8. Numerics [numerical; not used in the proofs]

1. *Expectations of Theorem 1 by direct quadrature* (`code_A/check_pairings.py`), without the Gamma-function formulas: for the three certificates ∫k_1 is zero up to 7·10⁻⁶ relative to ∫|k_1|; the mean square of R_{ε,R} (normalized by ∫|k_1|) is 0.066, 0.093, 0.056 and does not change between log(R/ε) = 2 and 40; the mean square of θ(λr)−θ(r) is positive, about 0.02, 0.017, 0.010 for λ = 1.5 in the same normalization, for each scale r.
2. *Lemma 2(c), five points* (`code_A/check_planes.py`): for random pairs of 2-planes in R⁴ the kernel det(I−zC^TC)^{−δ/2} is positive semi-definite for δ = 1, 1.5, 2.6 and has negative eigenvalues for δ = 0.3, 0.7. So the condition δ ≥ m−1 is needed for m = 2.
3. *Theorem 4 on self-similar measures on the line* (`code_A/check_osc.py`): W/D per period between 20 and 280 for seven examples with 0.3 ≤ s ≤ 0.97, growing as s approaches 1.
4. *What the certificates look like:* they are not pointwise non-negative (`code_A/sign_cert.py`; relative minima −4.8·10⁻⁵, −8.9·10⁻⁶, −9.1·10⁻³ at nearly collinear triangles); this is why the term V_3^{−δ} is added. ψ̂_0 has its maximum at τ ≈ 7.5, 5.7, 9.4 for (31,91), (61,97), (101,202) and is below 0.3 percent of it at τ = 30 (`code_A/check_pairings.py`): the density oscillates with a period of about 0.65 to 1.1 in log r.
5. *Remark on the test pairs of the task.* (25.5,51) is covered by [A, Theorem 1(d) and Table 2] (pair (27,53)). At (15,100) the linear programme with the null forms of [A] (class K = 0) has a negative optimal margin on the grid, with and without the conditions at l = 0; active degrees are l = 1, 3, 7, 20. So in that family the loss is not only at l = 0.

---

# 9. Literature and credit

- *Read for this file:* [I], [A], [A2] (project files); JN19 (B. Jaye, F. Nazarov, *Reflectionless measures for Calderón–Zygmund operators II*, arXiv:1507.08329v1, introduction, 1.2 and Appendix A as quoted in [I]); Tol17 (X. Tolsa, *Rectifiable measures, square functions involving densities, and the Cauchy transform*, Mem. Amer. Math. Soc. 245 (2017), no. 1158, arXiv:1408.6979, Theorems 1.1, 1.3); TT15 (X. Tolsa, T. Toro, *Rectifiability via a square function and Preiss' theorem*, IMRN 2015, no. 13, 4638–4662, arXiv:1402.2799, Theorem 1.1).
- *Quoted:* Mar64 (J. M. Marstrand, *The (φ,s) regular subsets of n-space*, Trans. Amer. Math. Soc. 113 (1964), 369–392); Mat95 (P. Mattila, *Geometry of sets and measures in Euclidean spaces*, Theorem 14.10); FK94 (J. Faraut, A. Korányi, *Analysis on symmetric cones*, Oxford 1994); Mui82 (R. J. Muirhead, *Aspects of multivariate statistical theory*, Wiley 1982); MPV05, JNRT20 as in [I].
- *Searches* (22 December 2026, arXiv and web): density oscillation, density square functions and Wolff energy, Marstrand and square functions, non-integer dimension: nothing equivalent to Theorem 4 or Corollary 5 found. Pseudo-moments or sums-of-squares lower bounds for Riesz transforms, correlation functions of planes of real dimension: nothing found.
- *Verdict.* Theorem 1: new; it extends the obstruction of [A2] from identities with positive semi-definite kernels to all arguments of degree three, including positivity and growth; the new point is the domination of the certificates by V_3^{−(d−s)} (4.1). Theorem 2: new as a statement about proofs; the volume functions are the classical correlation functions of random planes, and the positivity for real parameters is the known positivity of the binomial kernel for symmetric matrices. Theorem 3: extends [A2, Theorem 5]. Theorem 4: new as far as we can tell for measures with growth; the scheme is that of [I, 6.4] (after Jaye–Nazarov and Jaye–Nazarov–Reguera–Tolsa).
- *Credit.* The dual certificates are from [A2]. That the correlation functions of s-planes continue to real s was observed in a note of the three-point worker (22 December 2026).

---

# 10. What an auditor should attack hardest

1. Definition 1 against Definition 2: every admissible term must be tested by (G), (S), (S′); Lemma 1, comparison of kernels for f ≥ 0 and invariance of 𝔼_ρ under permutations.
2. Lemma 2(c): the Gaussian formula for α = ½, the connection coefficients for α ≥ ½ (m = 2), the case i = 0; for m ≥ 3 the quotation.
3. Section 3: (S) for mixed degrees l ≠ l′ by constancy of the density.
4. (4.1): |Φ_c| ≤ C_0V_3^{−δ_0} needs only a_j ≤ δ_0/2; positivity of the form of Φ_c for q that do not vanish near 0.
5. (4.3): the bound for χ of bounded variation; this is the only place where ψ̂_1(0) = 0 is used.
6. 4.3 and 4.4: Blaschke–Petkantschin for pairs, the choice of d_1 and j′, (S) for products, the function χ in the product case.
7. Lemma 3(b): the regularization w_ε.
8. Lemma 5: weak convergence with only an upper growth bound; 6.2 with ω_y possibly infinite; 6.3: absorption and the dependence of the constants.

---

# 11. Proposed sheet text (LaTeX)

For N041 (N045 and N056 analogous), in "Our progress", after the results for good pairs:

```latex
\smallskip\noindent\emph{Density oscillation.} Let $0<s<d$ be not an integer, let $\mu$ be a finite measure with $\mu(B(x,r))\le\Lambda r^s$, and put $\theta(x,r)=\mu(B(x,r))/r^s$. Then
\[
\int\!\!\int_0^\infty\theta(x,r)^2\,\frac{dr}r\,d\mu(x)\ \le\ C(d,s)\Bigl(\int\!\!\int_0^\infty\!\!\int_1^2|\theta(x,\lambda r)-\theta(x,r)|^2\,d\lambda\,\frac{dr}r\,d\mu(x)+\Lambda^2\mu(\mathbb R^d)\Bigr).
\]
This is a quantitative form of Marstrand's theorem: if the density oscillates little at all scales near a point where it is almost maximal, a limit measure has constant $s$-density at every point of its support, and $s$ is an integer. Hence for non-integer $s$ the conjecture is equivalent to the following criterion: $R^s_\mu$ is bounded on $L^2(\mu)$
if and only if $\mu$ has growth of degree $s$ and the density oscillation of $\mu|_Q$ (the first term on the right) is at most $C\mu(Q)$ for every cube $Q$. For $s=1$ in the plane, with the factor $2$ in place of the average over $\lambda$, this criterion is a theorem of Tolsa \cite{Tol17}.
```

Common to N037, N041, N045, N050, N056:

```latex
\smallskip\noindent\emph{Limits of the method.} For $s\ge62$, $d-s\ge36$ (and for $s\ge32$, $d-s\ge60$) no argument with at most three points of $\mu$ can bound the oscillation of the density by the Riesz transform, even if it uses that $\mu\ge0$, the growth condition, all sums of squares and weights: there are functions $\rho_2(x,y)$, $\rho_3(x,y,z)\ge0$ that satisfy all
inequalities which positivity, sums of squares and growth impose on the correlation functions of a random measure, for which the truncated Riesz transforms have bounded mean square, while the density oscillates by a fixed amount at every scale. For the energy $\int\!\int\theta^2\,\frac{dr}r\,d\mu$ itself no argument with $k<s+2$ points is sufficient (if $d-s\ge\lfloor k/2\rfloor-1$): the functions
$\operatorname{vol}(x_1,\dots,x_k)^{-(d-s)}$, the correlation functions of an ``$s$-plane'' continued to real $s$, have constant density and no Riesz force.
```

Bibliography addition: X.~Tolsa, \emph{Rectifiable measures, square functions involving densities, and the Cauchy transform}, Mem.\ Amer.\ Math.\ Soc.\ \textbf{245} (2017), no.~1158, DOI 10.1090/memo/1158, arXiv:1408.6979.
