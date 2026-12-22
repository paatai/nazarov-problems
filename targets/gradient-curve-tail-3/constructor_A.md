Curated by Paata Ivanisvili

# N064: the tail of the length of the gradient curve to the sink has order exp(−R^{3/2+o(1)})

Target `gradient-curve-tail-3`. Constructor A. Started Monday 21 December 2026, 21:54 PT; this version 23:15 PT.

**Status: PROVED (awaiting hostile audit and blind reconstruction).** For the length ℓ_z of the gradient curve from z to its sink, P{ℓ_z > R} ≤ exp(−cR^{3/2}/log R) for large R. With the project's verified lower bound P{ℓ_z > R} ≥ exp(−26R^{3/2}(log R)^{1/4}) this gives −log P{ℓ_z > R} = R^{3/2+o(1)}, more precisely c R^{3/2}/log R ≤ −log P{ℓ_z > R} ≤ 26 R^{3/2}(log R)^{1/4} for large R. The order is determined up to the factor (log R)^{5/4}; the exact power of log R is not claimed. The proof of the upper bound does not use the target `gradient-curve-tail-2` (exponent 4/3); two ideas are common (the Cauchy–Schwarz step and the use of the curve of slowest points on level lines).

---

## 1. Claims

> **Notation.** ξ_0, ξ_1, … independent standard complex Gaussian variables (density π^{−1}e^{−|u|²}); f(z) = Σξ_kz^k/√k!; U = log|f|−½|z|². Γ_z is the trajectory of dZ/dτ = −∇U(Z), Z(0) = z. Almost surely it ends at a zero a_z of f after a time τ_z < ∞; ℓ_z is its length. The laws of ℓ_z, τ_z do not depend on z. Λ(R) = −log P{ℓ_z > R}.
>
> **Theorem 1.** There are absolute constants c > 0, R_0 such that P{ℓ_z > R} ≤ exp(−cR^{3/2}/log R) for all R ≥ R_0 and z ∈ ℂ.
>
> **Corollary 2.** Λ(R) = R^{3/2+o(1)} as R → ∞; in fact cR^{3/2}/log R ≤ Λ(R) ≤ 26R^{3/2}(log R)^{1/4} for R ≥ R_0'.

The upper bound for Λ in Corollary 2 is the project's verified Theorem D of `paper/gradient-curve-tail/main.tex`; only Theorem 1 is new here.

## 2. Claim ledger
| Claim | Tag |
|---|---|
| Theorem 1 | [proved], §§3–8 |
| Corollary 2 | [proved] from Theorem 1 and the verified Theorem D of the paper `gradient-curve-tail` |
| Whether Λ(R) ≍ R^{3/2}(log R)^{θ} for some θ ∈ [−1,¼] | not claimed |

## 3. Facts and notation
[NSV] = F. Nazarov, M. Sodin, A. Volberg, Geom. Funct. Anal. 17 (2007) 887–935 (numbers of arXiv:math/0510654v3). C, c > 0 are absolute constants that may change; R is large. For w ∈ ℤ[i], S_w = {w+x+iy : −½ ≤ x,y < ½}. D(z,r) is the open disc. Connected subsets of ℤ[i] refer to the graph in which w ≠ w' are adjacent if |Re(w−w')|, |Im(w−w')| ≤ 1.

**(F1)** For z ∈ ℂ let T_zf(ζ) = f(z+ζ)e^{−ζz̄−|z|²/2} = Σ_kξ_k(z)ζ^k/√k!. For fixed z the ξ_k(z) are independent standard complex Gaussian ([NSV], Lemma 2.6), and U(z+ζ) = log|T_zf(ζ)|−½|ζ|² ([NSV], Lemma 2.4). In particular |ξ_0(z)| = |f(z)|e^{−|z|²/2} = e^{U(z)}. We may take z = 0 in Theorem 1.
**(F2)** Almost surely: every basin has area π and is bounded by finitely many gradient curves, the basins cover ℂ up to a null set, 0 lies in a basin ([NSV], Theorem 1.2); f ≢ 0 and sup_z|f(z)|e^{−|z|²/2}/(1+|z|) < ∞.
**(F3)** ([NSV], Theorem 1.4) For s ≥ 1 the probability that a gradient curve joins ∂Q(0,s) to ∂Q(0,2s) is ≤ Ce^{−cs}; Q(0,s) is the square with centre 0 and side 2s.
**(F4)** P{τ_0 > t} = e^{−2t}, t ≥ 0. (Stated in [NSV], §12.2; proved in the paper `gradient-curve-tail`, Theorem B(a), from Liouville's theorem and mass transport.)
**(F5)** If w_1,…,w_n ∈ ℤ[i] have mutual distances ≥ 10, then P{|ξ_0(w_j)| ≤ a, j ≤ n} ≤ 2^na^{2n}: the covariances of the ξ_0(w_j) have modulus e^{−|w_i−w_j|²/2}, the off-diagonal row sums of the covariance matrix are ≤ ½, its determinant is ≥ 2^{−n} by Gershgorin's theorem, and the density is ≤ (2/π)^n.
**(F6)** The number of connected sets of n points of ℤ[i] that contain a given point is ≤ 8^{2n} ≤ e^{5n}.
**(F7)** (Crofton and Bézout) If p ≢ 0 is a real polynomial in (x,y) of degree ≤ k and D is a closed disc of radius r, then ℋ¹({p = 0}∩D) ≤ πkr. (By the Cauchy–Crofton formula 2ℋ¹ = ∫_0^π∫_ℝ#({p=0}∩D∩L_{θ,s})ds dθ, the number of points is ≤ k for almost every line and vanishes unless s lies in an interval of length 2r.)

**The smoothed potential.** For z ∈ ℂ put
 ρ(z) = Σ_k2^{−k}|ξ_k(z)|², ρ*(z) = Σ_k(2/3)^k|ξ_k(z)|², V(z) = ½log ρ(z).
By orthogonality of monomials, for 0 < q < 1, Σ_kq^k|ξ_k(z)|² = (πq)^{−1}∫|T_zf(ζ)|²e^{−|ζ|²/q}dm(ζ); in particular
 (3.1) ρ(z) = (2/π)∫|T_zf(ζ)|²e^{−2|ζ|²}dm(ζ), ρ*(z) = (3/2π)∫|T_zf(ζ)|²e^{−3|ζ|²/2}dm(ζ) = (3/2π)∫e^{2U(z+ζ)−|ζ|²/2}dm(ζ).
By (F2) these are finite, positive and real-analytic in z. Since the term k = 0 is present,
 (3.2) U ≤ V ≤ ½log ρ*.

## 4. Three deterministic lemmas on V
In this section f is a fixed entire function as in (F2), b > 0, and Ω_b is an open disc on which ρ* ≤ e^{2b}. By (3.2), V ≤ b on Ω_b; put ϱ(z) = (b−V(z))^{1/2}.

**Lemma 1.** |∇V|² ≤ 4(b−V) on Ω_b. Hence ϱ is 1-Lipschitz on Ω_b.
*Proof.* From the definition, T_{z+h}f(ζ) = e^{i Im(hz̄)}T_zf(ζ+h)e^{−ζh̄−|h|²/2}. Comparing Taylor coefficients, ξ_k(z+h) = e^{i Im(hz̄)}(ξ_k+h√(k+1)ξ_{k+1}−h̄√kξ_{k−1})+O(|h|²) with ξ_k = ξ_k(z). So the derivative of ρ at z in the direction h is
 2Re Σ_k2^{−k}ξ̄_k(h√(k+1)ξ_{k+1}−h̄√kξ_{k−1}) = Re(hΣ_k2^{−k}√(k+1)ξ̄_kξ_{k+1}),
where we shifted the index in the second sum and took a complex conjugate inside Re. By Cauchy–Schwarz |∇ρ| ≤ ρ^{1/2}(2Σ_kk2^{−k}|ξ_k|²)^{1/2}, i.e. |∇V|² = |∇ρ|²/(4ρ²) ≤ ½𝒩 with 𝒩 = Σk2^{−k}|ξ_k|²/ρ. By Jensen's inequality for the weights 2^{−k}|ξ_k|²/ρ, (4/3)^𝒩 ≤ Σ_k(4/3)^k2^{−k}|ξ_k|²/ρ = ρ*/ρ ≤ e^{2(b−V)}, so 𝒩 ≤ 2(b−V)/log(4/3) ≤ 7(b−V). This proves the inequality. For ε > 0, |∇(b+ε−V)^{1/2}| ≤ 1; let ε → 0. ∎
(The interchange of sum and derivative is justified by (3.1) and (F2).)

**Lemma 2 (zeros).** Let z_0 ∈ Ω_b, s_0 ≥ max(4,ϱ(z_0)) and D(z_0,18s_0) ⊂ Ω_b. Then f has at most 120s_0² zeros in D(z_0,3s_0), counted with multiplicity.
*Proof.* Let t = 2s_0+2. For |ζ| ≥ t, e^{−2|ζ|²} ≤ e^{−t²/2}e^{−3|ζ|²/2}, so by (3.1) the part |ζ| ≥ t of the first integral in (3.1), z = z_0, contributes at most (4/3)e^{−t²/2}ρ*(z_0) ≤ (4/3)e^{−2−2ϱ(z_0)²+2b} = (4/3)e^{−2}ρ(z_0) < ½ρ(z_0), because e^{2b−2ϱ(z_0)²} = e^{2V(z_0)} = ρ(z_0). So the part |ζ| < t contributes more than ½ρ(z_0), and since (2/π)∫e^{−|ζ|²}dm = 2 there is ζ_1, |ζ_1| < t, with e^{2U(z_0+ζ_1)} = |T_{z_0}f(ζ_1)|²e^{−|ζ_1|²} ≥ ¼ρ(z_0). Put z_1 = z_0+ζ_1; then U(z_1) ≥ V(z_0)−log 2. Let s = 3s_0+t ≤ 5.5s_0. By Jensen's formula for T_{z_1}f and U ≤ b on D(z_1,es) ⊂ D(z_0,17.5s_0), the number of zeros in D(z_0,3s_0) ⊂ D(z_1,s) is at most
 max_{|ζ|=es}log|T_{z_1}f(ζ)|−log|T_{z_1}f(0)| ≤ b+½e²s²−V(z_0)+log 2 ≤ s_0²+112s_0²+1 ≤ 120s_0². ∎

**Lemma 3 (many visited cells or zeros force a large deep region).** Let 𝒲 ⊂ ℤ[i] be finite, ϱ_0 ≥ 10, and suppose that for every w ∈ 𝒲, ϱ(w) ≥ ϱ_0 and D(w,18ϱ(w)) ⊂ Ω_b. Let n_w be the number of zeros of f in D̄(w,4) and G = ⋃_{w∈𝒲}D(w,½ϱ(w)). Then |G| ≥ c Σ_{w∈𝒲}(1+n_w), and V ≤ b−¼ϱ_0² on G.
*Proof.* The second statement follows from Lemma 1: ϱ ≥ ½ϱ(w) on D(w,½ϱ(w)). The discs D(w,½) are disjoint and lie in G, so |𝒲| ≤ C|G|. By the finite Vitali covering lemma there are w_1,…,w_k ∈ 𝒲 such that the discs D(w_i,½ϱ(w_i)) are disjoint and G ⊂ ⋃_iD(w_i,(3/2)ϱ(w_i)). As D̄(w,4) ⊂ G for w ∈ 𝒲, Lemma 2 with s_0 = ϱ(w_i) shows that the number of zeros in ⋃_{w∈𝒲}D̄(w,4) is ≤ Σ_i120ϱ(w_i)² ≤ C Σ_i|D(w_i,½ϱ(w_i))| ≤ C|G|. A point belongs to at most 81 of the discs D̄(w,4), w ∈ ℤ[i]; so Σ_{w∈𝒲}n_w ≤ C|G|. ∎

**Lemma 4 (from a deep curve to V).** There are c_1 ∈ (0,1) and M_0 such that the following holds for M ≥ M_0. Let w ∈ Ω_b with 0 < b ≤ c_1M, and let E ⊂ D̄(w,3) be a compact connected set with diam E ≥ ½ on which U ≤ −M. Then b−V(w) ≥ c_1M/log M.
*Proof.* Let g = T_wf. By Cauchy–Schwarz |g(ζ)| ≤ ρ*(w)^{1/2}(Σ(3/2)^k|ζ|^{2k}/k!)^{1/2} = ρ*(w)^{1/2}e^{3|ζ|²/4} ≤ e^{b+27} for |ζ| ≤ 6. On E' = E−w ⊂ D̄(0,3), log|g| = U+½|ζ|² ≤ −M+5. The capacity of E' is ≥ ¼diam E' ≥ 1/8, and its equilibrium measure μ satisfies ∫log(1/|ζ−x|)dμ(x) ≤ log 8 for all ζ (T. Ransford, *Potential Theory in the Complex Plane*, Theorems 5.3.2(a) and 3.3.4). Let G_6(ζ,x) = log(|36−ζx̄|/(6|ζ−x|)) be the Green function of D(0,6) and p(ζ) = ∫G_6(ζ,x)dμ(x). For |ζ| < 6, |x| ≤ 3: |36−ζx̄| ≤ 54, so p ≤ P_0 := log 72. For |ζ| ≤ 1, |x| ≤ 3: G_6 ≥ log(33/24) =: p_0 > 0, so p ≥ p_0. The function log|g|−(b+27)+(M−5+b+27)p/P_0 is subharmonic in D(0,6)∖E', bounded above, and has upper limits ≤ 0 on ∂D(0,6) (where p → 0) and on ∂E' (where p ≤ P_0). By the maximum principle log|g| ≤ b+27−(M+b+22)p_0/P_0 on D̄(0,1) (on E' this is trivial). So |g| ≤ e^{−2c_0M} on D̄(0,1) with c_0 = p_0/(8P_0), if c_1 ≤ c_0 and M ≥ M_0. By Cauchy's estimates |ξ_k(w)| ≤ √k!e^{−2c_0M}. Let k_0 = ⌊c_0M/log M⌋. For k ≤ k_0, √k! ≤ k_0^{k_0/2} ≤ e^{c_0M/2}, so Σ_{k≤k_0}2^{−k}|ξ_k(w)|² ≤ 2e^{−3c_0M}. For k > k_0, 2^{−k} ≤ (3/4)^{k_0}(2/3)^k, so Σ_{k>k_0}2^{−k}|ξ_k(w)|² ≤ (3/4)^{k_0}ρ*(w) ≤ e^{2b−k_0/4}. Hence ρ(w) ≤ 2e^{−3c_0M}+e^{2b−k_0/4} ≤ 3e^{2b−k_0/4} and b−V(w) ≥ k_0/8−1 ≥ c_1M/log M, if c_1 is small and M_0 is large. ∎

## 5. The length of a gradient curve in a unit disc

**Lemma 5 (rational potentials).** Let b_1,…,b_n ∈ ℂ, let Q be a polynomial of degree ≤ N, N ≥ 1, let c ∈ ℝ and
 W_0(ζ) = Σ_{j≤n}log|ζ−b_j|+Re∫_0^ζQ+c−½|ζ|², P_b(ζ) = Π_j(ζ−b_j), δ = n+N+1.
Let 𝔤 = |∇W_0|² and J = 𝔤_xW_{0,y}−𝔤_yW_{0,x}. Then J̃ = |P_b|⁶J is a real polynomial of degree ≤ 6δ. Suppose that J̃ ≢ 0. Let D̄ = D̄(0,1), κ ∈ (0,1), and for v ∈ ℝ let
 μ(v) = min{|∇W_0(ζ)| : ζ ∈ D̄, W_0(ζ) = v} (= ∞ if there is no such ζ), F(v) = min(1/κ,1/μ(v)).
Then ∫_ℝF dv ≤ Cδ, and outside a finite set F coincides with a function F̃ ≥ 0 of total variation ≤ Cδ³/κ.
*Proof.* *(a) Degrees.* W_{0,x}−iW_{0,y} = P_b'/P_b+Q−ζ̄ = A P̄_b/|P_b|² with A = P_b'+QP_b−ζ̄P_b of degree ≤ δ. So W_{0,x}, W_{0,y} are polynomials of degree ≤ 2δ divided by |P_b|², 𝔤 = |A|²/|P_b|², and the first derivatives of 𝔤 are polynomials of degree ≤ 4δ divided by |P_b|⁴. Hence deg J̃ ≤ 6δ.
*(b) The minimum.* Let {ζ ∈ D̄ : W_0(ζ) = v} be non-empty; it is compact, since W_0 → −∞ at the b_j. The set {∇W_0 = 0} is semialgebraic, so it has finitely many connected components, and W_0 is constant on each of them. So for all v outside a finite set, ∇W_0 ≠ 0 on {W_0 = v}, and this set is a smooth curve in D(0,1). If the minimum μ(v) is attained at an interior point ζ_v of D̄, then the derivative of 𝔤 along the curve vanishes there, i.e. J(ζ_v) = 0. So ζ_v ∈ Y := ({J̃ = 0}∩D̄)∪∂D̄. By (F7), ℋ¹(Y) ≤ 6πδ+2π.
*(c) The integral.* By the coarea formula for W_0 on the 1-rectifiable set Y' = {ζ ∈ Y : ζ ≠ b_j, ∇W_0(ζ) ≠ 0},
 ∫_ℝΣ_{ζ∈Y',W_0(ζ)=v}|∇W_0(ζ)|^{−1}dv = ∫_{Y'}|∂_{tan}W_0||∇W_0|^{−1}dℋ¹ ≤ ℋ¹(Y) ≤ Cδ.
For almost every v with μ(v) < ∞, 1/μ(v) is one of the terms of the sum. So ∫F ≤ Cδ.
*(d) The variation.* Let p be the square-free part of J̃. Let q_1 = |P_b|²(p_xW_{0,y}−p_yW_{0,x}) and q_2 = |P_b|⁴(p_x𝔤_y−p_y𝔤_x), polynomials of degree ≤ Cδ. At a regular point of {p = 0} that is not one of the b_j, q_1 = 0 (q_2 = 0) if and only if the derivative of W_0 (of 𝔤) along {p = 0} vanishes. Let Z be the set consisting of the singular points of {p = 0}, the b_j, the isolated points of {p = 0}∩∂D̄, and, for i = 1,2 and every irreducible factor p' of p that does not divide q_i, the points with p' = q_i = 0. By Bézout's theorem #Z ≤ Cδ². ({p=0}∩D(0,1))∖Z is a union of finitely many connected real-analytic 1-manifolds, on each of which W_0 is constant or strictly monotone and 𝔤 is constant or strictly monotone. Those that are closed curves have constant W_0. Every other one has both ends in Z, and at most Cδ branches of {p = 0} start at a point of Z; so there are at most Cδ³ of these arcs. The circle ∂D̄ is treated in the same way: the derivatives of W_0 and 𝔤 with respect to the angle are quotients of trigonometric polynomials of degree ≤ Cδ, so ∂D̄ minus ≤ Cδ points consists of arcs with the same properties. Let γ_1,…,γ_K, K ≤ Cδ³, be all these arcs on which W_0 is strictly monotone, W_0(γ_i) = (v_i^−,v_i^+), and let β_i(v) be the value of |∇W_0| at the point of γ_i where W_0 = v, a monotone or constant function on (v_i^−,v_i^+). Put F_i = min(1/κ,1/β_i) on (v_i^−,v_i^+), F_i = 0 elsewhere, and F̃ = max_iF_i. The total variation of F_i is ≤ 2/κ, and Var(max(φ,ψ)) ≤ Var φ+Var ψ, so Var F̃ ≤ 2K/κ ≤ Cδ³/κ. By (b), F(v) = F̃(v) unless v is one of the exceptional values in (b), or a value of W_0 at a point of Z or of the finitely many excluded points of ∂D̄, or the value on an arc or closed curve on which W_0 is constant. These are finitely many values. ∎

**Lemma 6 (genericity).** For given b_1,…,b_n and N ≥ 1, the set of coefficient vectors of Q ∈ ℂ^{N+1} with J̃ ≡ 0 has empty interior.
*Proof.* The coefficients of J̃ as a polynomial in (x,y) are real polynomials in the real and imaginary parts of the coefficients of Q; so the set is real algebraic, and it is enough to find one Q outside it. Fix ζ_0 ∉ {b_j}, and let Q(ζ) = α+β(ζ−ζ_0) with β = ½−(P_b'/P_b)'(ζ_0) and α = ζ̄_0−(P_b'/P_b)(ζ_0). With L_0 = P_b'/P_b+Q we have ∇W_0 = conj(L_0)−ζ, L_0(ζ_0) = ζ̄_0 and L_0'(ζ_0) = ½. So ζ_0 is a critical point of W_0, and its Hessian H, which has the eigenvalues −1±|L_0'(ζ_0)|, equals diag(−½,−3/2) in suitable orthonormal coordinates (s,t) centred at ζ_0. Near ζ_0, ∇W_0 = H(s,t)+O(s²+t²) and ∇𝔤 = 2(Hess W_0)∇W_0 = 2H²(s,t)+O(s²+t²), so |J| = 2|det(H²(s,t),H(s,t))|+O(|(s,t)|³) = (3/2)|st|+O(|(s,t)|³), which is not identically 0. ∎

**Lemma 7 (length in a unit disc).** There are C and R_1 such that the following holds for R ≥ R_1. Let w ∈ ℂ, g = T_wf, |g| ≤ e^R on D(0,6) and |g(0)| ≥ e^{−R²}. Let n_w be the number of zeros of f in D̄(w,4). Let Γ be a piece of a gradient curve of U that does not contain critical points or zeros of f. Then
 ℋ¹({z ∈ Γ∩D(w,1) : |∇U(z)| ≥ R^{−3}}) ≤ C(n_w+log R).
*Proof.* Let b_1,…,b_n (n = n_w) be the zeros of g in D̄(0,4) and g = P_bk. By Jensen's formula n log(6/4) ≤ R+R², so n ≤ 5R². On |ζ| = 6 (approached from inside) |P_b| ≥ 2^n, so |k| ≤ e^R on D(0,6) by the maximum principle, and |k(0)| ≥ e^{−R²}4^{−n} ≥ e^{−8R²}. k has no zeros in D̄(0,4). So R−log|k| is a non-negative harmonic function on D(0,4) with value ≤ 9R² at 0; by Harnack's inequality it is ≤ 63R² on D̄(0,3), and |∇log|k|| ≤ 126R² there. Hence k'/k = Σ_jh_jζ^j with |h_j| ≤ 126R²3^{−j}. Let η = R^{−30}. With N = ⌈C_1log R⌉, C_1 a large absolute constant, |k'/k−Σ_{j≤N}h_jζ^j| ≤ 63R²3^{−N} ≤ η/4 on D̄(0,1). By Lemma 6 there is a polynomial Q of degree ≤ N with |k'/k−Q| ≤ η/2 on D̄(0,1) for which J̃ ≢ 0. Let W_0 be as in Lemma 5 with this Q and c = log|k(0)|, and W(ζ) = U(w+ζ) = log|P_b|+log|k|−½|ζ|². The terms log|P_b| cancel, so on D̄(0,1)
 (5.1) |W−W_0| = |Re∫_0^ζ(k'/k−Q)| ≤ η, |∇W−∇W_0| = |k'/k−Q| ≤ η.
U is strictly decreasing along Γ. Parametrize Γ by u = U: z(u), u ∈ I, an interval; dz/du = ∇U/|∇U|². Let κ = R^{−3} and I_w = {u ∈ I : z(u) ∈ D(w,1), |∇U(z(u))| ≥ κ}. The length in question is ∫_{I_w}du/|∇U(z(u))|. For u ∈ I_w let ζ = z(u)−w and v(u) = W_0(ζ). By (5.1), |v(u)−u| ≤ η and |∇W_0(ζ)| ≤ |∇U(z(u))|+η ≤ 2|∇U(z(u))|; therefore, with F, μ from Lemma 5 for this κ,
 1/|∇U(z(u))| ≤ min(1/κ,2/μ(v(u))) ≤ 2F(v(u)).
The function v(·) is real-analytic near I_w and v'(u) = ∇W_0(ζ)·∇U(z(u))/|∇U(z(u))|² ≥ 1−η/κ ≥ ½ on I_w. So I_w∩v^{−1}(finite set) is countable, and F(v(u)) = F̃(v(u)) for almost every u ∈ I_w. Hence
 ∫_{I_w}du/|∇U(z(u))| ≤ 2∫_ℝsup_{|v−u|≤η}F̃(v)du ≤ 2∫_ℝF̃ du+4η Var F̃,
because sup_{|v−u|≤η}F̃(v) ≤ F̃(u)+Var(F̃;[u−η,u+η]) and ∫_ℝVar(F̃;[u−η,u+η])du ≤ 2η Var F̃. By Lemma 5 with δ = n+N+1 ≤ 6R² this is ≤ Cδ+CR^{−30}δ³R³ ≤ C(n_w+log R). ∎

*Remark.* The idea of controlling lengths of gradient trajectories by the set where |∇W| is minimal on the level lines is due to D. D'Acunto and K. Kurdyka. The approximation (5.1) is uniform up to the zeros because the singular terms are kept exactly; this is why no lower bound for the distances between zeros is needed. The exponential factor of g, which can be as large as e^{CR²}, does not enter the degree.

## 6. The probability of a large deep region

**Lemma 8.** There are absolute constants C, c, m_0 such that for m ≥ m_0, A ≥ 1 and r ≥ 1 the following event has probability ≤ C r²e^{−cmA}: there is a connected set 𝒢 ⊂ ℤ[i] with |𝒢| ≥ A and 𝒢∩D(0,r) ≠ ∅ such that |ξ_0(w)| ≤ e^{−m} for all w ∈ 𝒢.
*Proof.* Let A' = ⌈A⌉. 𝒢 contains a connected set of exactly A' points one of which lies in D(0,r) (remove leaves of a spanning tree). By (F6) there are ≤ Cr²e^{5A'} such sets. Let 𝒢' be one of them. One of the 100 classes of ℤ[i] mod 10ℤ[i] contains at least A'/100 of its points, and by (F5) the event has for this 𝒢' probability ≤ 2^{A'}e^{−2mA'/100}. So the probability is ≤ Cr²exp((6−m/50)A') ≤ Cr²e^{−mA/100} for m ≥ 600. ∎

**Lemma 9.** Let G be a connected open set, b > 0, m > 0 and suppose that b−V ≥ 16m on G, m ≥ 1, b ≤ m, and that ρ* ≤ e^{2b} on a disc that contains the 1-neighbourhood of G. Then 𝒢 = {w ∈ ℤ[i] : S_w∩G ≠ ∅} is connected, |𝒢| ≥ |G|, and |ξ_0(w)| ≤ e^{−m} for w ∈ 𝒢.
*Proof.* The first statement holds because G is connected and open (if 𝒢 = 𝒢_1⊔𝒢_2 without adjacent pairs, the closed unions of the cells of 𝒢_1 and 𝒢_2 are disjoint and G would be the union of two disjoint non-empty relatively closed sets), the second because the cells are disjoint with area 1. Let w ∈ 𝒢, z ∈ S_w∩G. By Lemma 1, ϱ(w) ≥ ϱ(z)−1 ≥ 4√m−1 ≥ 3√m, so by (3.2) log|ξ_0(w)| = U(w) ≤ V(w) ≤ b−9m ≤ −m. ∎

## 7. The good event
Let R be large and
 M = R^{1/2}log R, b = c_2M/log M, c_2 = c_1/100, with c_1 from Lemma 4; Ω_b = D(0,R³).
Let 𝒴 be the event that (F2) holds and
 (E1) no gradient curve joins ∂Q(0,R²/4) to ∂Q(0,R²/2);
 (E2) τ_0 ≤ R²;
 (E3) ρ* ≤ e^{2b} on D(0,R³);
 (E4) |ξ_0(w)| ≥ e^{−R²} for all w ∈ ℤ[i]∩D(0,R³).

**Lemma 10.** P(𝒴^c) ≤ e^{−cR²}.
*Proof.* (E1): (F3). (E2): (F4). (E4): ≤ CR⁶ points, each with probability ≤ e^{−2R²}. (E3): let |z−w| ≤ 1, w ∈ ℤ[i]. In (3.1) substitute x = z+ζ; since |x−w| ≤ |ζ|+1, |ζ|² ≥ ½|x−w|²−1, so ρ*(z) ≤ (3/2π)e^{1/2}∫e^{2U(x)−|x−w|²/4}dm(x) = (6/5)e^{1/2}Σ_k(4/5)^k|ξ_k(w)|² (the formula before (3.1) with q = 4/5, in which e^{−|ζ|²/q} = e^{−|ζ|²−|ζ|²/4}). Call the last sum ρ**(w). E e^{ρ**(w)/2} = Π_k(1−½(4/5)^k)^{−1} < ∞, so P{ρ** (w) > x} ≤ Ce^{−x/2}. If (E3) fails, then ρ**(w) ≥ ½e^{2b} for some w ∈ ℤ[i] with |w| ≤ R³+1; this has probability ≤ CR⁶exp(−¼e^{2b}) ≤ e^{−R²}, since b ≥ (log R)². ∎

## 8. Proof of Theorem 1
By (F1) let z = 0. Let ℓ_0 > R and let 𝒴 hold. By (E1), Γ_0 ⊂ Q(0,R²/2) ⊂ D(0,R²): otherwise Γ_0 would contain an arc joining the two squares in (E1). Γ_0 contains no critical point. U decreases strictly along Γ_0. Let Γ_+ be the part of Γ_0 with U > −M and Γ' the rest, a connected piece which ends at the zero a = a_0. One of them has length > R/2 or ≥ R/2.

**Case 1: length(Γ_+) ≥ R/2.** Along Γ_0, dU/dτ = −|∇U|². By the Cauchy–Schwarz inequality, length(Γ_+)² ≤ τ_0∫_{Γ_+}|∇U|²dτ ≤ τ_0(U(0)+M) ≤ 2Mτ_0, as U(0) ≤ b ≤ M by (3.2) and (E3). So τ_0 ≥ R²/(8M), which has probability ≤ e^{−R²/(4M)} by (F4).

**Case 2: length(Γ') > R/2.** *The length is controlled by cells and zeros.* The part of Γ' with |∇U| ≤ R^{−3} has length ∫1{|∇U| ≤ R^{−3}}|∇U|dτ ≤ R^{−3}τ_0 ≤ 1 by (E2). Let 𝒲 = {w ∈ ℤ[i] : D(w,1)∩Γ' ≠ ∅}; the discs D(w,1) cover ℂ, and 𝒲 ⊂ D(0,R²+1). For w ∈ 𝒲, as in the proof of Lemma 4, |T_wf| ≤ e^{b+27} ≤ e^R on D(0,6), and |T_wf(0)| ≥ e^{−R²} by (E4). So Lemma 7 applies and
 (8.1) R/2 ≤ 1+CΣ_{w∈𝒲}(n_w+log R), hence Σ_{w∈𝒲}(n_w+1) ≥ cR/log R.

*Case 2a: diam Γ' ≥ 1.* Let w ∈ 𝒲. The closure of Γ' is a compact connected set of diameter ≥ 1 that meets D(w,1), and U ≤ −M on it. If it is contained in D̄(w,3), let E be this closure; if not, let E be the connected component of its intersection with D̄(w,3) that contains a point of D(w,1); this component reaches ∂D(w,3) (boundary bumping), so diam E ≥ 2. By Lemma 4, for every w ∈ 𝒲
 ϱ(w)² = b−V(w) ≥ c_1M/log M =: 64m.
We have m → ∞ and b = 64c_2m/c_1 ≤ m as c_2 = c_1/100. By (E4) and (3.2) V(w) ≥ log|ξ_0(w)| ≥ −R², so ϱ(w) ≤ 2R and D(w,18ϱ(w)) ⊂ Ω_b. By Lemma 3 with ϱ_0 = 8√m, the set G = ⋃_{w∈𝒲}D(w,½ϱ(w)) satisfies |G| ≥ cΣ_{w∈𝒲}(1+n_w) ≥ c'R/log R and b−V ≥ ¼·64m = 16m on G. G is connected, because it contains the connected set Γ' and each of the discs meets Γ'. By Lemma 9 there is a connected 𝒢 ⊂ ℤ[i] with |𝒢| ≥ c'R/log R, |ξ_0(w)| ≤ e^{−m} on 𝒢, and 𝒢∩D(0,R³) ≠ ∅. By Lemma 8 this has probability ≤ CR⁶exp(−c m R/log R) ≤ exp(−c''MR/(log R)²), because m ≥ cM/log R.

*Case 2b: diam Γ' < 1.* Then |𝒲| ≤ 25, and by (8.1) there is w ∈ 𝒲 with n_w ≥ c_3R. As above ϱ(w) ≤ 2R. By Lemma 2 with s_0 = max(4,ϱ(w)), c_3R ≤ n_w ≤ 120max(16,ϱ(w)²), so ϱ(w)² ≥ c_4R =: 64m'. On G' = D(w,½ϱ(w)) we have b−V ≥ 16m' by Lemma 1; moreover |G'| ≥ cR and b ≤ m'. By Lemmas 9 and 8 this has probability ≤ CR⁶e^{−cR²}.

**Conclusion.** P{ℓ_0 > R} ≤ e^{−cR²}+e^{−R²/(4M)}+exp(−c''MR/(log R)²)+CR⁶e^{−cR²}. With M = R^{1/2}log R both main exponents are of order R^{3/2}/log R. This proves Theorem 1. ∎

**Corollary 2** follows from Theorem 1 and from Theorem D of `paper/gradient-curve-tail/main.tex`: P{ℓ_z > R} ≥ exp(−26R^{3/2}(log R)^{1/4}) for R ≥ 5·10^{11}. ∎

## 9. Edge cases and sanity checks
1. *U(0) ≤ −M:* then Γ_+ is empty and Γ' = Γ_0. *Γ_0 near its sink:* u = U → −∞ on Γ_0 near a; the integral ∫F̃ in Lemma 7 covers these values, because the estimate ∫F ≤ Cδ holds on all of ℝ.
2. *Clusters of zeros at tiny distances* are allowed: Lemma 7 keeps the terms log|ζ−b_j| exactly, and Lemma 2 counts zeros with multiplicity.
3. *Consistency with the lower bound.* On the event of Theorem D of the paper (a crest along a spiral of length ≈ 2R, turns 2√(log R) apart, U falling linearly to about −√(R/√log R)) one has n_w = O(1) for the visited cells, |G| ≍ R√(log R)·(…): the present estimate gives probability ≤ exp(−cR^{3/2}/(log R)^C), no contradiction.
4. *One deep cell.* For the cluster g(ζ) = e^{−M}ζ^k, k ≈ 2M/log M, one has U ≤ −M near w but V(w) ≈ −cM/log M; so the loss of log M in Lemma 4 is real, and Lemma 3 is consistent (k zeros, |G| ≍ ϱ(w)² ≍ M/log M).
5. *Ridges.* For g = e^{ζ²/2+pζ} (no zeros; ∇U = p̄+ζ̄−ζ) J̃ may vanish identically or nearly so; Lemma 6 perturbs Q, and the bound of Lemma 5 does not depend on the size of J̃.
6. *Numerics* (`code_A/check_lemmas.py`, evidence only): in 40 random samples the ratio |∇V|²/(3.5(b−V)) with b = ½log ρ*(z) was ≤ 0.88 (Lemma 1 requires ≤ 1); formula (3.1) holds to 12 digits; gradient curves of random rational potentials with up to 40 poles had length ≤ 2.3 in the unit disc (Lemma 7 allows C(n_w+log R)).

## 10. Match with the sheet
Question 12.2 of [NSV]: "Find the order of decay of the tails P{ℓ_z > R} as R → ∞." **Answer up to a power of log R:** cR^{3/2}/log R ≤ −log P{ℓ_z > R} ≤ 26R^{3/2}(log R)^{1/4} for large R. The sheet asks for "a function φ with ce^{−Cφ(R)} ≤ P{ℓ_z > R} ≤ Ce^{−cφ(R)}, e.g."; this is achieved for the exponent 3/2 but not for the logarithmic factor. The sheet names as missing "a packing statement for the turns of a gradient curve in a deep sublevel set of U and a large-deviation bound for keeping U ≤ −M on a region of large area": Lemma 7 with Lemma 3 replaces the first (a curve may pass a cell at most C(n_w+log R) times, and the zeros n_w are paid for by the area of the deep region around them), and Lemmas 8, 9 give the second.
*Stays open:* the power of log R. The present proof loses log R in Lemma 7 (degree of the approximation of k'/k) and log M in Lemma 4 (clusters of zeros); the known construction loses (log R)^{1/4} (distance between the turns).

## 11. Literature and novelty
*Read:* [NSV] in full; the project's papers `gradient-curve-tail`, `basin-tails`, `gef-basins`; the constructor file of the target `gradient-curve-tail-2`; D. D'Acunto, K. Kurdyka, *Bounds for gradient trajectories and geodesic diameter of real algebraic sets*, Bull. London Math. Soc. 38 (2006) 951–965, DOI 10.1112/s0024609306018911 (idea of Lemma 5; quoted from the project's sweep). *Searches* on this question were made for the project on 6 and 21 December 2026 (OpenAlex, arXiv, web: lengths of steepest descent lines on random surfaces, gravitational allocation, critical points of Gaussian entire functions; the works citing [NSV]); no result on ℓ_z was found.
*Verdict:* Theorem 1: NEW AS FAR AS WE CAN TELL. *Credit:* the Cauchy–Schwarz step is the length and area estimate of [NSV], §8, in the form of the project's paper; the balance of the costs R²/M (time) and RM (depth) was predicted in that paper, §"The remaining gap", and in the project's literature sweep (lead 1); the slowest points on level lines are from D'Acunto–Kurdyka. New are the use of the smoothed potential V with |∇V|² ≤ 4(b−V), the zero count of Lemma 3, and the local length bound of Lemma 7 with exact singular terms.

## 12. Steps an auditor should attack hardest
1. Lemma 5(d): the count of arcs, the total variation of a maximum of monotone pieces, the finite exceptional set; case that {p=0} contains the unit circle.
2. Lemma 7: the inequality ∫_{I_w}du/|∇U| ≤ 2∫sup_{|v−u|≤η}F̃; the claim that only values v within η of u occur although Γ may enter D(w,1) many times (it holds because U is injective on Γ).
3. Lemma 6: J̃ ≢ 0 for a generic Q with the b_j fixed.
4. Lemma 1: derivative of the coefficients ξ_k(z), index shift, Jensen's inequality.
5. Lemma 3: Vitali covering with discs of different radii; only ϱ(w) ≥ 10 and Lemma 2 are used.
6. Lemma 4: boundary values in the maximum principle; the loss M/log M.
7. Lemma 10, (E3): the comparison of ρ* with ρ** at a lattice point.
8. Case 2b (very short diameter): all cells with n_w ≥ c_3R are excluded by Lemma 2 and Lemma 8.

## 13. Proposed sheet text
```latex
\textbf{The order of decay up to logarithms (third pass).} There are absolute constants $c>0$ and $R_0$ such that
\[
\mathbb P\{\ell_z>R\}\le\exp\Bigl(-\frac{c\,R^{3/2}}{\log R}\Bigr)\qquad(R\ge R_0).
\]
With the lower bound of item (iii) this gives $cR^{3/2}/\log R\le\Lambda(R)\le26R^{3/2}(\log R)^{1/4}$ for large $R$, so
$\Lambda(R)=R^{3/2+o(1)}$; the power of $\log R$ is open.

\emph{Proof in brief.} Let $M=R^{1/2}\log R$. If the part of the curve on which $U>-M$ is longer than $R/2$, then by the Cauchy--Schwarz
inequality the travel time is at least $R^2/(8M)$, which has probability $e^{-R^2/(4M)}$. Otherwise a piece $\Gamma'$ of length $R/2$ lies in
$\{U\le-M\}$. In a unit disc with $n$ zeros of $f$ nearby, the length of $\Gamma'$ is at most $C(n+\log R)$: up to an error $R^{-30}$, $\nabla U$
is there the gradient of a potential with $n$ logarithmic poles and a polynomial part of degree $C\log R$, and the length of a gradient curve is at
most the length of the algebraic curve on which the gradient is minimal along the level lines (an idea of D'Acunto and Kurdyka), which is bounded by
Crofton's formula and B\'ezout's theorem. So the visited unit discs and the zeros in them number at least $cR/\log R$. Let $T_zf=\sum\xi_k(z)\zeta^k/\sqrt{k!}$
be the translate of $f$, and $V(z)=\frac12\log\sum_k2^{-k}|\xi_k(z)|^2\ge U(z)$. Then $|\nabla V|^2\le4(b-V)$ if $f$ is not large, $b=o(M)$; so
$\sqrt{b-V}$ is Lipschitz, a disc of radius comparable to $\sqrt{b-V(z)}$ around $z$ is deep as well, and by Jensen's formula it contains at most a constant times
its area of zeros. Hence $V\le-cM/\log M$ on a connected region of area at least $cR/\log R$, which has probability at most
$\exp(-cMR/(\log R)^2)$ by a union bound over lattice animals.
```

## Errata after the audit
Added 21 December 2026, 23:10 PT, by the recorder. The text above is unchanged; no step of the proof is changed. Numbering as in `audit_hostile_A.md`.

**T1 (Sections 5 and 11, credit).** The method of Lemma 5 is that of D. D'Acunto, K. Kurdyka, *Bounding the length of gradient trajectories*, Ann. Polon. Math. 127 (2021), 13–50, DOI 10.4064/ap200527-3-6. The article of 2006 treats linear projections restricted to algebraic sets.

**T2 (Section 8, Case 2b).** The bound n_w ≥ c_3R follows from the first form of (8.1), R/2 ≤ 1+CΣ_{w∈𝒲}(n_w+log R), because |𝒲| ≤ 25; the second form is not enough.

**T3 (header).** The file was written at 22:47 PT, not at 23:20 PT.
