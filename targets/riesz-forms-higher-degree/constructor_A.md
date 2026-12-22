Curated by Paata Ivanisvili

# Limits of polynomial identities for the s-Riesz transform (N037, N041, N045, N050, N056)

Constructor A. Tuesday 22 December 2026, started 02:53 PT; this version: see `MAIN_READY.txt`.

**Status: OBSTRUCTIONS (Theorems 1, 2, 3), all proved. The five problems are not solved here for any new pair (s,d).**

1. *Three points (Theorem 1).* For s ≥ 62, d−s ≥ 36, and for s ≥ 32, d−s ≥ 60, there is a "pseudo-random measure of degree three": symmetric functions ρ_1, ρ_2, ρ_3 ≥ 0 with the positive definiteness and the growth of the first three correlation functions of a random measure with μ(B(x,r)) ≤ Λr^s (Definition 1), for which the truncated Riesz transforms have
   bounded mean square, uniformly in the truncations, while the density μ(B(x,r))/r^s oscillates by a fixed amount at every scale. So the oscillation of the density cannot be bounded by the Riesz transform with a proof of degree three (Definition 2: sums of squares, non-negative kernels, the growth condition and weights, with at most three points of μ in each term).
2. *k points (Theorem 2).* The "s-plane" continued to real s has k-point correlation functions c_k·vol_{k−1}(x_1,…,x_k)^{−(d−s)}. For k < s+2 (and d−s ≥ ⌊k/2⌋−1) they form a pseudo-random measure of degree k with exactly constant density and zero Riesz transform. So for s > 3, d−s ≥ 1, no proof with at most five points gives the Wolff energy bound directly.
3. *A non-negative remainder never helps (Theorem 3).* For every pair 1 < s < d: if c·p_s (the three-point kernel of |R^sμ|²) is a sum over the three vertices of positive semi-definite kernels plus a kernel N ≥ 0, then N = 0. In the range of 1. also c = 0, by [A2].
4. *Relation to a known theorem.* For non-integer s the Wolff energy is comparable with the energy of the density differences θ(x,2r)−θ(x,r), for every Radon measure: Chousionis, Prat and Tolsa [CPT16, Theorem 1.1] (this answered a question of Nazarov; N222 of the collection). Hence for non-integer s the Mateu–Prat–Verdera conjecture for (s,d) is equivalent to the control of the density oscillation by the Riesz transform. By 1.
   this last step has no proof of degree three for large s and d−s, and by 2. the inequality of [CPT16], in the form (6.1), has no proof of degree k < s+2 (if d−s ≥ ⌊k/2⌋−1); their proof is not algebraic (compactness, real-analytic varieties).

*Correction.* A version of this file of 05:16 PT contained, as a "quantitative Marstrand theorem", a weaker form of the theorem of [CPT16] and called it new. That was wrong. The theorem is now quoted.

**Not claimed:** anything about the truth of N037, N041, N045, N050, N056 for the open pairs; the existence of a pseudo-random measure of degree ≥ 4 with oscillating density and bounded Riesz transforms (open, Section 7); anything about three-point kernels whose quadratic form is non-negative for positive measures only and which are not the sum of a positive semi-definite and a non-negative kernel (Section 7).

**References used as black boxes.** [I] = `targets/riesz-square-function/constructor_A.md`; [A] = `targets/riesz-null-forms-integer/constructor_A.md`, [A2] = `constructor_A2.md` of the same folder; all three have passed audit and blind reconstruction (`AUDIT.md` of the two folders). Theorem 1 uses the exact certificates of [A2, Table 3] with [A2, Lemma 1]; Theorem 3(ii) uses [A2, Theorem 5(ii)];
Theorem 2 and Theorem 3(i) use none of them. For k ≥ 6 points only: the binomial series for symmetric matrices [FK94, Ch. XI–XIII; Mui82, Ch. 7]. Section 6 uses [CPT16] and [MPV05].

---

# 1. Claims

**1.1. Notation.** d ≥ 2 is an integer, 0 < s < d real, δ = d−s, K(u) = u|u|^{−s−1}, S = S^{d−1}. For a measure μ: θ(x,r) = μ(B(x,r))/r^s (open balls); μ has *growth* Λ if θ ≤ Λ everywhere. For 0 < ε < R:
 R_{ε,R}μ(x) = ∫_{ε<|x−y|<R}K(x−y)dμ(y), W_{ε,R}(μ) = ∫∫_ε^Rθ(x,r)²(dr/r)dμ(x), D_{ε,R}(μ) = ∫∫_ε^R|θ(x,2r)−θ(x,r)|²(dr/r)dμ(x);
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
> Consequently 𝔼_ρ[W_{ε,R}] = Λ²log(R/ε), while 𝔼_ρ[F] = 0 for every F(μ) = ∫R_{ε,R}μ(x)·G(x,μ)dμ(x), G a functional of degree ≤ k−2, and 𝔼_ρ[D_{ε,R}] = 0. So for every A > 0, every functional Θ of degree ≤ k−3 and all 0 < ε′ < R′ the inequality
>  (∗∗) W_{ε,R}(μ) ≤ A(∫|R_{ε′,R′}μ(x)|²(1+Θ(x,μ))dμ(x) + D_{ε′,R′}(μ) + μ(R^d)) for measures μ with growth Λ
> has no proof of degree k if log(R/ε) > A/Λ².
>
> **Theorem 3 (homogeneous identities).** Let 1 < s < d. Put p_s(x,y,z) = K(x−y)·K(x−z)+K(y−x)·K(y−z)+K(z−x)·K(z−y). Let c ≥ 0 and suppose c·p_s(x,y,z) = B_x(y,z)+B_y(x,z)+B_z(x,y)+N(x,y,z) for all triples of distinct points, where B_x(y,z) = B(|x−y|²,|x−z|²,|y−z|²) = B_x(z,y) and N (symmetric in the three points) are continuous functions of the three
> distances, homogeneous of degree −2s in the distances, bounded by C·max^{−s−1}·min^{1−s} (max and min of the three distances), N ≥ 0, and ∬B_x(y,z)f(y)f(z)dydz ≥ 0 for real f ∈ C_c^∞(R^d∖{x}).
> (i) Then N = 0. (ii) If (s,d) is as in Theorem 1, then c = 0 and B = 0.

(For B = 0, (i) says that p_s takes negative values. This is elementary and known: at three collinear points with distances 1, 1, 2 one has p_s = 2^{1−s}−1 < 0; see [Far99, proof of Theorem 2], where the general case of L^k norms is treated for integers s ≥ 2.)

**1.4. Ledger.**

| # | Claim | Tag |
|---|---|---|
| 1 | Lemma 1 (testing a proof of degree k), Lemma 2 (volume functions) | [proved]; Lemma 2(c) for m ≥ 3 (k ≥ 6) uses [FK94] |
| 2 | Theorem 2 | [proved]; self-contained for k ≤ 5 |
| 3 | Theorem 1 | [proved], given a strict dual certificate; the three certificates are from [A2] (exact computation there) |
| 4 | Theorem 3(i) | [proved], self-contained; (ii) with [A2, Theorem 5(ii)] |
| 5 | Section 6 (consequences for the conjecture) | immediate consequences of [CPT16] and [MPV05]; not claimed as new |
| 6 | Section 8 | [numerical], not used |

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
The functional ∫|R_{ε′,R′}μ|²(1+Θ)dμ is of this form. The kernel of |θ(x,2r)−θ(x,r)|² is h(y−x)h(z−x), h = (2r)^{−s}1_{B(0,2r)}−r^{−s}1_{B(0,r)}, and ∫h(z)ρ_3(0,y,z)dz = (Λ−Λ)ρ_2(0,y) = 0; so 𝔼_ρ[D_{ε′,R′}] = 0. If (∗∗) had a proof of degree k, Lemma 1 would give 0 ≤ A−Λ²log(R/ε). ∎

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
Hence 𝔼_ρ[D_{ε,R}] = c_1log(R/ε), c_1 = g(2) > 0. (Every other factor λ > 1, or an average over λ, gives the same.)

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
*Density.* θ(0,λr)−θ(0,r) has, after integration in t, the function q(y) = ∫_0^∞[(λr)^{−s}1_{|y|²+u²<λ²r²}−r^{−s}1_{|y|²+u²<r²}]u^{j−1}du = |y|^{−s_0}χ_λ(log(|y|/r)). Here ∫χ_λdt = ∫_0^∞q(a)a^{s_0−1}da is a constant times (λr)^{−s}(λr)^s−r^{−s}r^s = 0, χ_λ ≢ 0, and χ_λ ∈ L¹∩L² is bounded (q is bounded with bounded support, s_0 > 0). By (4.5), 𝔼_ρ|θ(0,λr)−θ(0,r)|² = (Λ_λj)²η(|S|/2π)∫|χ̂_λ|²ψ̂_0dτ > 0, independent of r. With λ = 2: 𝔼_ρ[D_{ε,R}] = c_1log(R/ε), c_1 > 0.

**4.5. Conclusion.** This proves the first part. If (∗) had a proof of degree three, Lemma 1 would give 0 ≤ A(C_1+1)−c_1log(R/ε). (61,97) gives s ≥ 62, d−s ≥ 36; (31,91) gives s ≥ 32, d−s ≥ 60. ∎

---

# 5. Proof of Theorem 3

Theorems 1 and 2 are about bounded kernels of bounded range. Theorem 3 is about the scale-invariant identities used in [I], [A], [A2].

**5.1. Pairing.** Functions of the squared distances (P,Q,R) = (|x−y|²,|x−z|²,|y−z|²) of degree −d define functions F̃(y,z) (x = 0), homogeneous of degree −2d on R^{2d}. If F̃ ∈ L¹(Σ), Σ the unit sphere of R^{2d}, put ⟨F⟩ = ∫_ΣF̃dσ_Σ. (P1) If n > 0 is continuous on R^{2d}∖{0}, homogeneous of degree 2, and ∫_0^∞g(ϱ)dϱ/ϱ = 2, g ≥ 0, then ⟨F⟩ = ∬F̃(y,z)g(n(y,z))dydz (polar coordinates). (P2) ⟨F∘π⟩ = ⟨F⟩ for permutations π of (P,Q,R)
(the maps (y,z) ↦ (z,y), (−y,z−y) have determinant ±1). (P3) With G = R×S^{d−1}, f(t,C) = F(e^t,e^{−t},2cosh t−C): ⟨F⟩ = |S|∫_Gf(t,2ω·e)dtdσ(ω) (take n = |y|²; [A2, proof of Lemma 2]).
Write β for the function of a kernel B on G. The bound in Theorem 3 gives |β(t,C)| ≤ C(1+(2cosh t−C)^{(1−s)/2}) for |t| ≤ 1 and |β| ≤ Ce^{−|t|} for |t| ≥ 1 ([A, (2.4)]). p_s satisfies the same bound: if |x−y| is the smallest distance, |K(x−y)·(K(x−z)−K(y−z))| ≤ C min^{1−s}max^{−s−1} and |K(z−x)·K(z−y)| ≤ C max^{−2s}, s > 1. On G, V_3 = (1−C²/4)^{1/2}, independent of t.

**Lemma 3.** *Let 1 < s < d.* (a) *If B satisfies the bound, BV_3^{−δ} ∈ L¹(Σ); if also ∬B_xff ≥ 0 as in Theorem 3, ⟨BV_3^{−δ}⟩ ≥ 0.* (b) *⟨p_sV_3^{−δ}⟩ = 0.*
*Proof.* (a) ∫_S(1−(ω·e)²)^{−δ/2}dσ = const∫_{−1}^1(1−c²)^{(s−3)/2}dc < ∞, so the part |t| ≥ 1 converges. For |t| ≤ 1 and w = 1−ω·e near 0, 2cosh t−2ω·e ≥ c(t²+w); with 0 < α < min(1,s−1), (t²+w)^{(1−s)/2} ≤ |t|^{−α}w^{(1−s+α)/2}, and the density of V_3^{−δ}dσ is ≤ Cw^{(s−3)/2}dw; the product is integrable, since (1−s+α)/2+(s−3)/2 = −1+α/2. Near ω·e = −1, β is bounded.
Positivity: for f ∈ C_c^∞(R^d∖{0}), h(t,ω) = e^{δt}f(e^tω), ∬B_0ff = ∬β(t−t′,2ω·ω′)h h′; as β ∈ L¹(G), this form is ≥ 0 on L²(G). Take h = 1_{[0,T]}(t)ω^μ for the multi-indices |μ| = 2k, multiply by the multinomial coefficients, sum, divide by T and let T → ∞: ∫_Gβ(t,2ω·e)(ω·e)^{2k}dtdσ ≥ 0. Since (1−c²)^{−δ/2} = Σ_k((δ/2)_k/k!)c^{2k} with non-negative coefficients, dominated convergence gives the claim.
(b) Integrability: (a). Let T = K(x−y)·K(x−z), on G it is C/2. For ε > 0 let w_ε = (min(P,Q,R)/max(P,Q,R))^{ε/2}, symmetric, of degree 0, 0 < w_ε ≤ 1, w_ε → 1. For t ≤ −1, P = e^t is the smallest side (Q ≥ e, R ≥ (e^{1/2}−e^{−1/2})² > e^{−1}) and R/Q = 1−Ce^t+e^{2t}; so w_ε = e^{−ε|t|}min(1,Q/R)^{ε/2} and |w_ε−e^{−ε|t|}| ≤ C′εe^{−|t|} for |t| ≥ 1. Hence TV_3^{−δ}w_ε ∈ L¹(Σ), and by (P2) and dominated convergence
⟨p_sV_3^{−δ}⟩ = lim_{ε→0}⟨p_sV_3^{−δ}w_ε⟩ = 3lim_{ε→0}⟨TV_3^{−δ}w_ε⟩. For fixed t the integral of (C/2)(1−C²/4)^{−δ/2} over S is 0 (odd). So the part |t| ≥ 1 of ⟨TV_3^{−δ}w_ε⟩ is O(ε), and the part |t| ≤ 1 tends to 0 by dominated convergence. ∎

**5.2. Proof of Theorem 3.** (i) Multiply the identity by V_3^{−δ}, which is symmetric, and integrate. By (P2) and Lemma 3(b), 0 = c⟨p_sV_3^{−δ}⟩ = 3⟨BV_3^{−δ}⟩+⟨NV_3^{−δ}⟩. (NV_3^{−δ} ∈ L¹(Σ) by the first part of Lemma 3(a), which uses only the bound.) Both terms are ≥ 0, by Lemma 3(a) and because N ≥ 0. So ⟨NV_3^{−δ}⟩ = 0, and N = 0, because N is continuous and V_3^{−δ} > 0 on non-degenerate triangles, which are dense.
(ii) By (i), B is positive semi-definite, its vertex sum is c·p_s, and |B| ≤ C·max^{−s−1}min^{1−s} ≤ C(max·min)^{−s}. By [A2, Theorem 5(ii)], B is a multiple of K(x−y)·K(x−z). This kernel is of size |x−y|^{−s} as y → x with z fixed, while B is O(|x−y|^{1−s}). So B = 0, c·p_s = 0 and c = 0. ∎

*Remark.* The proof of (i) also gives ⟨BV_3^{−δ}⟩ = 0: the multipliers of B of even degree l vanish at the frequency τ = 0, for every pair (s,d).

---

# 6. The density oscillation: a known theorem and its consequences

**Theorem [CPT16, Theorem 1.1].** *Let 0 < s < d, s not an integer. There is C = C(d,s) with C^{−1}W(μ) ≤ D(μ) ≤ CW(μ) for every Radon measure μ on R^d.* The local form [CPT16, Proposition 2.1] is: there are δ_1 ∈ (0,1) and c > 0 with ∫_{δ_1r_0}^{r_0/δ_1}∫_{B(x_0,r_0/δ_1)}|θ(x,2r)−θ(x,r)|²dμ(x)dr/r ≥ c·θ(x_0,r_0)²μ(B(x_0,r_0)) for all balls. Summing over balls of comparable size with bounded overlap, one gets
 (6.1) W_{ε,R}(μ) ≤ C·D_{c′ε,R/c′}(μ) for all 0 < ε < R and all μ, C and c′ > 0 depending only on d and s.

**Consequences** (immediate; not claimed as new). Let 0 < s < d, s not an integer.
(a) *(6.1) is a true inequality, but it has no proof of degree k if 3 ≤ k < s+2 and d−s ≥ ⌊k/2⌋−1, for any constants C, c′ and any ε < R.* By Theorem 2 and Lemma 1: 𝔼_ρ[C·D_{c′ε,R/c′}−W_{ε,R}] = −Λ²log(R/ε) < 0.
(b) *For a non-atomic μ with growth of degree s the Wolff energy condition "W(μ|_Q) ≤ Cμ(Q) for all cubes Q" is equivalent to the density condition "D(μ|_Q) ≤ C′μ(Q) for all cubes Q".* So the Mateu–Prat–Verdera conjecture for (s,d) (if μ is non-atomic and R^s_μ is bounded on L²(μ), then the Wolff energy condition holds) is equivalent to: for every non-atomic μ, R^s_μ is bounded on L²(μ) if and only if μ has growth and satisfies the density condition.
 (The Wolff energy condition implies the boundedness [MPV05; JN19, Appendix A]; boundedness for non-atomic μ implies growth [I, 6.5].)
(c) *If for each Λ there is A with (∗) for all finite non-atomic measures of growth Λ and all 0 < ε < R, then the conjecture holds for (s,d).* Indeed, let R^s_μ be bounded on L²(μ), μ non-atomic. Then μ has growth Λ and ∫_Q|R_{ε,R}(μ|_Q)|²dμ ≤ C_Rμ(Q), because R_{ε,R} is a difference of two truncations. By (∗) for μ|_Q, D_{ε,R}(μ|_Q) ≤ A(C_R+1)μ(Q); let ε → 0, R → ∞ and use (b).

For s = 1 in the plane Tolsa proved that growth and the density condition are together equivalent to the boundedness of the Cauchy transform [Tol17, Theorem 1.3].

---

# 7. What this means for the three ideas, and what stays open

**(1) Forms of higher degree.** For the Wolff energy itself: excluded for k < s+2 points, d−s ≥ ⌊k/2⌋−1 (Theorem 2). Five-point forms ∫|R^sμ|²Θdμ, ∫|R^sμ|⁴dμ can therefore give the Wolff bound directly only for s ≤ 3, which is already covered. The way out is the one of [I]: control the oscillation, and use a non-algebraic step ([CPT16], or the compactness argument of [I]) at the end.
For the density oscillation: excluded for three points (Theorem 1), open for four and more points. What would be needed is a family (ρ_1,…,ρ_k), k ≥ 4, as in Definition 1 with the two expectations of Theorem 1. For k = 4 one has to find a symmetric ρ_4 ≥ 0 for the given ρ_3 such that ρ_4 is positive semi-definite in two points for every position of the two others (after subtraction of ρ_3⊗ρ_3/ρ_2), positive semi-definite as a kernel on pairs, and compatible with the growth condition (S′).
The obvious candidates, products of V_4^{−δ} with 1+(small sum of the corrections of Theorem 1 over the four triples), do not obviously satisfy the first condition. So a dual object for five-point forms is neither excluded nor constructed here. [open]

**(2) Growth condition, stopping time, near-maximal density.** At degree three the growth condition and weights that depend on the density do not help (Theorem 1). Used non-algebraically, a compactness argument gives everything for non-integer s except the control of the density oscillation by the Riesz transform; this is the theorem of [CPT16]. What remains for all open pairs of N041 and N045 is one implication:
 *if R^s_μ is bounded on L²(μ), s not an integer, then D(μ|_Q) ≤ Cμ(Q) for all cubes Q.*
It is equivalent to the conjecture (Section 6(b)). For s = 1 it is known, through the curvature of measures.

**(3) Ascent.** A good pair (s_0,d_0) cannot produce a three-point identity with positive semi-definite kernels for (s,d) in the range of Theorem 1, not even with a non-negative remainder (Theorem 3). For product measures ν×H^j the (s+j)-Riesz transform is c·R^sν; this is descent only.

**Three-point kernels that are not covered.** Let us call B_x copositive if ∬B_x(y,z)dμ(y)dμ(z) ≥ 0 for all positive measures μ. Every sum of a positive semi-definite and a non-negative kernel is copositive, but not conversely. A decomposition of c·p_s into copositive kernels which are not such sums is a three-point argument that Theorems 1 and 3 do not exclude. [open]

**Certificates cannot have ψ̂_0 ≡ 0** [sketch, not used]. The part of degree l = 0 of a dual certificate is never zero: otherwise, for fixed x, y, the mean of Φ_c(x,y,y+v) over |v| = r is 0 for all r. The leading term k(v/|v|)|v|^{−λ} of the singularity at v = 0 then has mean zero over the sphere, and so has its Fourier transform k̃(ζ/|ζ|)|ζ|^{λ−d}; but k̃ ≥ 0, since the multipliers are ≥ 0 at high frequencies. So k = 0. This shows why the oscillation of the density is the quantity that three-point forms lose.

---

# 8. Numerics [numerical; not used in the proofs]

1. *Expectations of Theorem 1 by direct quadrature* (`code_A/check_pairings.py`), without the Gamma-function formulas: for the three certificates ∫k_1 is zero up to 7·10⁻⁶ relative to ∫|k_1|; the mean square of R_{ε,R} (normalized by ∫|k_1|) is 0.066, 0.093, 0.056 and does not change between log(R/ε) = 2 and 40; the mean square of θ(2r)−θ(r) is positive, about 0.016, 0.015, 0.009 in the same normalization, for each scale r.
2. *Lemma 3(b)* (`code_A/check_lemma3.py`): on the cylinder the integral of p_sV_3^{−δ} reduces to ∫∫p_s(t,φ)sin^{s−2}φ dφdt, without d; for s = 1.5, 2, 2.5, 4, 7.3, 13 it is zero up to 2·10⁻⁶ relative to the integral of the absolute value (the size of the truncation errors), while a wrong power of sin φ gives 0.09 to 0.72.
3. *Lemma 2(c), five points* (`code_A/check_planes.py`): for random pairs of 2-planes in R⁴ the kernel det(I−zC^TC)^{−δ/2} is positive semi-definite for δ = 1, 1.5, 2.6 and has negative eigenvalues for δ = 0.3, 0.7. So the condition δ ≥ m−1 is needed for m = 2.
4. *What the certificates look like:* they are not pointwise non-negative (`code_A/sign_cert.py`; relative minima −4.8·10⁻⁵, −8.9·10⁻⁶, −9.1·10⁻³ at nearly collinear triangles); this is why the term V_3^{−δ} is added. ψ̂_0 has its maximum at τ ≈ 7.5, 5.7, 9.4 for (31,91), (61,97), (101,202) and is below 0.3 percent of it at τ = 30 (`code_A/check_pairings.py`): the density oscillates with a period of about 0.65 to 1.1 in log r.
5. *Remark on the test pairs of the task.* (25.5,51) is covered by [A, Theorem 1(d) and Table 2] (pair (27,53)). At (15,100) the linear programme with the null forms of [A] (class K = 0) has a negative optimal margin on the grid, with and without the conditions at l = 0; active degrees are l = 1, 3, 7, 20. So in that family the loss is not only at l = 0.

---

# 9. Literature and credit

- *Read for this file:* [I], [A], [A2] (project files); CPT16 (V. Chousionis, L. Prat, X. Tolsa, *Square functions of fractional homogeneity and Wolff potentials*, Int. Math. Res. Not. IMRN 2016, no. 8, 2295–2319, DOI 10.1093/imrn/rnv202, arXiv:1410.5272v2, Sections 1 and 2); Tol17 (X. Tolsa, *Rectifiable measures, square functions involving densities, and the Cauchy transform*, Mem. Amer. Math. Soc. 245 (2017), no. 1158, arXiv:1408.6979, Theorems 1.1, 1.3);
 Far99 (H. M. Farag, *The Riesz kernels do not give rise to higher dimensional analogues of the Menger–Melnikov curvature*, Publ. Mat. 43 (1999), 251–260, abstract and main theorem); JN19 (B. Jaye, F. Nazarov, *Reflectionless measures for Calderón–Zygmund operators II*, arXiv:1507.08329v1, as quoted in [I]).
- *Quoted:* FK94 (J. Faraut, A. Korányi, *Analysis on symmetric cones*, Oxford 1994); Mui82 (R. J. Muirhead, *Aspects of multivariate statistical theory*, Wiley 1982); MPV05 as in [I].
- *Searches* (22 December 2026, 05:40 PT, web): density oscillation and Wolff energy for non-integer s (found: CPT16); three-point identities, sums of squares and dual certificates for Riesz transforms (found: Farag 1999 and 2000 on non-negative three-point functions; nothing on positive semi-definite kernels or on correlation functions); powers of simplex volumes as kernels, correlation functions of random flats for real dimension (found: D. Bilyk and co-authors on k-input
 kernels with powers of volumes on the sphere, P. Gressman, arXiv:0911.1283, on integrals with negative powers of simplex volumes; nothing equivalent to Lemma 2(c) with Theorem 2). These are three web searches, not a systematic review.
- *Verdict.* Theorem 1: new as far as I can tell; it extends the obstruction of [A2] from identities with positive semi-definite kernels to all proofs of degree three, including non-negative kernels and growth; the new point is the domination of the certificates by V_3^{−(d−s)} (4.1). Theorem 2: new as a statement about proofs; the volume functions are the classical correlation functions of random planes, and the positivity for real parameters is the known positivity of the binomial kernel for symmetric
 matrices. Theorem 3(i): new as far as I can tell for B ≠ 0; for B = 0 it is elementary (compare [Far99]). Section 6: known.
- *Credit.* The dual certificates are from [A2]. That the correlation functions of s-planes continue to real s, and that the multipliers of admissible kernels of even degree vanish at τ = 0, was observed in notes of the three-point worker (21 and 22 December 2026).

---

# 10. What an auditor should attack hardest

1. Definition 1 against Definition 2: every admissible term must be tested by (G), (S), (S′); Lemma 1, comparison of kernels for f ≥ 0 and invariance of 𝔼_ρ under permutations.
2. Lemma 2(c): the Gaussian formula for α = ½, the connection coefficients for α ≥ ½ (m = 2), the case i = 0; for m ≥ 3 the quotation.
3. Section 3: (S) for mixed degrees l ≠ l′ by constancy of the density.
4. (4.1): |Φ_c| ≤ C_0V_3^{−δ_0} needs only a_j ≤ δ_0/2; positivity of the form of Φ_c for q that do not vanish near 0.
5. (4.3): the bound for χ of bounded variation; this is the only place where ψ̂_1(0) = 0 is used.
6. 4.3 and 4.4: Blaschke–Petkantschin for pairs, the choice of d_1 and j′, (S) for products, the function χ in the product case.
7. Lemma 3(b): the regularization w_ε. Theorem 3(i) rests on this lemma alone.
8. The scope of Definition 2: it does not contain copositive kernels in general (Section 7).

---

# 11. Proposed sheet text (LaTeX)

For N041, in "Previous results" (N045, N056: by reference to N041), if the sheet does not have it:

```latex
\item \emph{Density differences.} Chousionis, Prat and Tolsa \cite[Theorem~1.1]{CPT16} proved for all non-integer $s\in(0,d)$ and all Radon measures that $\int\!\int_0^\infty\bigl(\frac{\mu(B(x,r))}{r^s}\bigr)^2\frac{dr}r\,d\mu(x)$ is comparable with
$\int\!\int_0^\infty\bigl|\frac{\mu(B(x,r))}{r^s}-\frac{\mu(B(x,2r))}{(2r)^s}\bigr|^2\frac{dr}r\,d\mu(x)$; this answered a question of Nazarov. So the conjecture says that the Riesz transform controls the oscillation of the density.
```

For N041, in "What remains", in place of the sentence in brackets "(Kernels whose form is non-negative only for positive measures are not excluded.)"; the other four sheets refer to N041:

```latex
Positivity of the measure helps only in a limited way. For every pair $1<s<d$: if a multiple of the sum of $K(x-y)\cdot K(x-z)$ over the three vertices is written as a sum over the vertices of positive semi-definite kernels plus a non-negative function $N(x,y,z)$, all of the size $C\,\mathsf M^{-s-1}\mathsf m^{1-s}$, then $N=0$. (For $B_x=0$ this is
elementary; compare Farag \cite{Far99}.) Moreover, for $s\ge62$, $d-s\ge36$ (and for $s\ge32$, $d-s\ge60$) the growth condition and weights do not help either: there are functions $\rho_2(x,y)$, $\rho_3(x,y,z)\ge0$ with the symmetry, the positive definiteness about every point and the growth of the correlation functions of a random measure with $\mu(B(x,r))\le\Lambda r^s$, for which the truncated Riesz
transforms have bounded mean square, while the density oscillates by a fixed amount at every scale. Not excluded are three-point kernels whose quadratic form is non-negative for positive measures only and which are not the sum of a positive semi-definite and a non-negative kernel, and arguments with four or more points. For the energy $\int\!\int\theta^2\,\frac{dr}r\,d\mu$ itself, without a
compactness argument, no such proof with $k<s+2$ points exists (if $d-s\ge\lfloor k/2\rfloor-1$): the functions $\operatorname{vol}(x_1,\dots,x_k)^{-(d-s)}$, the correlation functions of an ``$s$-plane'' continued to real $s$, have constant density and no Riesz force.
```

Bibliography additions: V.~Chousionis, L.~Prat, X.~Tolsa, \emph{Square functions of fractional homogeneity and Wolff potentials}, Int.\ Math.\ Res.\ Not.\ IMRN \textbf{2016}, no.~8, 2295--2319, DOI 10.1093/imrn/rnv202, arXiv:1410.5272; H.~M.~Farag as on sheet N037.

---

# Errata after the audit (22 December 2026)

From `audit_hostile_A.md`, Section 5, and `blind_reconstruction_A.md`. The audited text has md5 665db3966a4f5d0c0fff640996122454; only this section was added. No proof changes.
1. **(G1) Scope.** "Proof of degree k" means exactly the terms (a)–(d) of Definition 2. Two kinds of three-point terms that are trivially ≥ 0 for measures with growth Λ are not among them: products of two growth deficits, and (e2) ∫_{R^d}(∫q(y−a)dμ(y))²(Λr^s−μ(B(a,r)))da, a square times the growth deficit at a point a that need not belong to the support. In the Status, in Section 7 and in Section 11 read "no proof of the kind (a)–(d)" instead of "no proof with at most three (five, k) points". For k = 3 and 0 < d−s < 1 the functions of Theorem 2 violate (e2), for every normalization; there Theorem 2 says nothing about proofs that use (e2).
2. **(G2) Closure.** Integrals over parameters, and limits F_n → F with ∫|H_n−H|(0,x′)ρ_j(0,x′)dx′ → 0 for every ρ as in Definition 1, belong to Definition 2. With them the class contains the known three-point proofs (s ≤ 1; the positive pairs, with smooth density averages).
3. **(G3) Smooth averages.** In Theorem 1 θ(x,2r)−θ(x,r) may be replaced by r^{−s}∫φ(|y−x|/r)dμ(y) for every bounded φ ≢ 0 of bounded support with ∫_0^∞φ(t)t^{s−1}dt = 0; the proof is the same. For positive pairs this version has a proof of degree three.
4. **(G4) Theorem 3(i).** The hypothesis c ≥ 0, the symmetry of N and the bound for N are not needed, and a multiple of K(x−y)·K(x−z) may be added to B_x.
5. **(G5) Theorem 2, Lemma 2(c).** Instead of d−s ≥ ⌊k/2⌋−1 it is enough that d−s is an integer (then the functions belong to genuine random planes). The condition cannot be omitted: for k = 4, d = 3, 0 < d−s < 1 the condition (S) fails (blind reconstruction, 3.7).
6. **Theorem 1.** ψ̂_0 > 0 can be weakened to k_0 ≢ 0 (blind reconstruction, 4.8).
7. **(G6) Credit.** Definitions 1 and 2 are the usual duality between truncated moment sequences and sums of squares (J. B. Lasserre, SIAM J. Optim. 11 (2001), 796–817; for point configurations D. de Laat, F. Vallentin, Math. Program. 151 (2015), 529–553). The admissible exponents for det(I−CᵀC)^{−α} form the Wallach set.
8. **Section 11.** The text for the sheets is replaced by `SHEET_TEXT.tex`.
