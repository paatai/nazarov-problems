Curated by Paata Ivanisvili

# N060, statements of n060_R5_blind_statements.md: blind reconstruction (level 1)

Statements: EX/blind_inputs/n060_R5_blind_statements.md, md5 69af7d387a480563aa7d661e0a775154. Started: Wednesday 30 December 2026, 1:47 AM PT; finished: 1:56 AM PT. Not opened: targets/reflectionless-full-description, audits, papers on reflectionless products.

| Statement | Status |
|---|---|
| M1 | **PROVED: true** (Theorem 1), with equality everywhere on supp μ |
| M2 | **ANSWERED, PROVED**: exactly c·m_d and c·((x−x_0)·e)_+^{(s−d+1)/2}dx (Theorem 2; quoted: local estimates for A_2-weights, uniform boundary Harnack principle) |
| M3 | **PROVED: no** in all three cases (Theorem 3) |

Notation: α = d+1−s ∈ (1,2), so u(x) = |x|^{−(d−α)} is the Riesz kernel of (−Δ)^{α/2}; β = s−d+1 = 2−α. For R > 0 let μ_R = μ|B_R and U^ν = u*ν.

## 0. The potential V

For |y| > 2|x|, |y| > 1 the integrand of V is O(|x|²|y|^{−1−s}). So for every R ≥ 1, V = U^{μ_{2R}} + h_R in B_R with h_R ∈ C^∞(B_R). Hence V is defined everywhere with values in (−∞,∞], it is lower semicontinuous, V ∈ L¹_loc(dx), and V ∈ L¹_loc(μ), because μ is diffuse.

**(0.1)** *If V ≥ l almost everywhere with a continuous function l, then V ≥ l everywhere.* For ν ≥ 0 and all x, U^ν(x) = lim_{r→0} ∫U^ν(x+y)dγ_r(y), where γ_r is the harmonic measure of B_r for the α-stable process started at 0 (Landkof, Foundations of modern potential theory, Ch. I.6); γ_r is a probability measure, absolutely continuous, carried by {|y| > r}, and γ_r(|y| > δ) → 0 for every δ > 0. Let x ∈ B_R, δ small. As U^{μ_{2R}} ≥ 0 and U^{μ_{2R}} ≥ l−h_R almost everywhere in B_R, U^{μ_{2R}}(x) ≥ lim ∫_{|y|<δ}(l−h_R)(x+y)dγ_r = l(x)−h_R(x).

## 1. M1 is true

**Theorem 1.** μ is a local minimizer if and only if there is an affine function l with V ≥ l on R^d and V = l on supp μ (everywhere, not only up to null sets).

*Proof.* *If.* Let η be admissible. Then η^− ≤ μ, so V = l η^−-almost everywhere, and ∫l dη = 0. Hence ∫V dη = ∫(V−l)dη^+ ≥ 0. Moreover ∬u dηdη ≥ 0 for signed measures of finite energy with compact support, since u is positive definite.
*Only if.* For μ = 0 we have V = 0; take l = 0. Let μ ≠ 0. If η is admissible, then tη is admissible for 0 < t ≤ 1; divide by t and let t → 0: ∫V dη ≥ 0. Let M_+ be the cone of all measures ρ_1 ≥ 0 with compact support, finite energy and ∫|V|dρ_1 < ∞, and M_− the cone of all ρ_2 ≥ 0 with compact support and ρ_2 ≤ Cμ for some C. By Section 0, M_− ⊂ M_+, and M_+ contains all bounded densities with compact support. For ρ = ρ_1−ρ_2 let Tρ = (∫dρ,∫x dρ) ∈ R^{1+d}. The set Γ = {(T(ρ_1−ρ_2),∫V d(ρ_1−ρ_2)+r): ρ_1 ∈ M_+, ρ_2 ∈ M_−, r ≥ 0} is a convex cone in R^{1+d}×R, and (0,z) ∈ Γ implies z ≥ 0 (scale so that ρ_2 ≤ μ). The projection of Γ to R^{1+d} is everything: fix ρ_2 ∈ M_−, ρ_2 ≠ 0, with mass m_2 and centre x_2; given (a,b), take λρ_2 with λ so large that m_1 = λm_2+a > 0, and for ρ_1 a multiple of Lebesgue measure on a ball with the centre (b+λm_2x_2)/m_1 and mass m_1. So z_0(τ) = inf{z: (τ,z) ∈ Γ} is a finite convex function on R^{1+d}, positively homogeneous, with z_0(0) = 0. It has a linear minorant (a_0,b_0). With l(x) = a_0+b_0·x this means ∫(V−l)dρ_1 ≥ ∫(V−l)dρ_2 for all ρ_1 ∈ M_+, ρ_2 ∈ M_−. For ρ_2 = 0 we get V ≥ l almost everywhere, hence everywhere by (0.1). For ρ_1 = 0 we get ∫(V−l)dρ_2 ≤ 0, so V = l μ-almost everywhere. Finally let x ∈ supp μ. There are x_n → x with V(x_n) = l(x_n), and by lower semicontinuity V(x) ≤ liminf V(x_n) = l(x). ∎

## 2. M2: all local minimizers

**Theorem 2.** The local minimizers μ ≠ 0 are exactly the measures c·m_d and c·((x−x_0)·e)_+^{β/2}dx, c > 0, x_0 ∈ R^d, |e| = 1 (β/2 = (s−d+1)/2).

Let μ ≠ 0 be a local minimizer, l as in Theorem 1, W = V−l ≥ 0. A translation changes V only by an affine function; so let 0 ∈ supp μ. Let ε(R) = ∫(R+|x|)^{−1−s}dμ(x). Then ε(R) → 0 for R → ∞, and μ(B_{2R}) ≤ CR^{s+1}ε(R).

**Extension.** a = 1−α ∈ (−1,0), X = (x,y) ∈ R^{d+1}, L_aF = div(|y|^a∇F). The function |X|^{1−s} = |X|^{−(d−1+a)} satisfies L_a|X|^{1−s} = −c_aδ_0, c_a > 0. Let W~(X) = ∫[|X−(x',0)|^{1−s} − 1_{|x'|>1}(u(x')−∇u(x')·x)]dμ(x') − l(x). It is even in y, W~(·,0) = W, W~(x,y) ↑ W(x) up to an additive smooth part for y → 0, W~ ∈ H¹_loc(|y|^adX) because μ has locally finite energy, and
(2.1)  ∫|y|^a∇W~·∇ζ dX = c_a∫ζ(x,0)dμ(x) for all ζ ∈ H¹(|y|^a) with compact support.
Recall that W = 0 on supp μ and W ≥ 0. (This is the thin obstacle problem for L_a.)

**Step 1: |W~| ≤ CR²ε(R) in the mean over B_R ⊂ R^{d+1}.** For |X| ≤ R write W~ = q_R+A_R, where q_R(X) = ∫_{|x'|≤2R}|X−(x',0)|^{1−s}dμ + ∫_{|x'|>2R}[|X−(x',0)|^{1−s}−u(x')+∇u(x')·x]dμ, and A_R is affine in x. The second integral is at most CR²ε(R) in modulus. The first is ≥ 0, and its means over balls of radius ≈ R in R^{d+1} (weight |y|^a) and in {y = 0} are at most CR^{1−s}μ(B_{2R}) ≤ CR²ε(R). Since W ≥ 0, A_R ≥ −q_R(·,0); taking means over balls of radius R/4 we get A_R ≥ −CR²ε(R) on {|x| ≤ R/2}. Since W(0) = 0, A_R(0) = −q_R(0) ≤ CR²ε(R). As A_R(x) = 2A_R(0)−A_R(−x), |A_R| ≤ CR²ε(R) for |x| ≤ R/2, hence for |x| ≤ R. This proves the claim.
The functions W~^+ and W~^− are subsolutions of L_a: use (2.1) with ζ = ηφ'(W~), and W = 0 μ-almost everywhere, resp. L_aW~ ≤ 0. So by the local estimates for the A_2-weight |y|^a (Fabes, Kenig, Serapioni 1982) sup_{B_R}|W~| ≤ CR²ε(2R).

**Step 2: W is convex.** Let h ∈ R^d×{0}, |h| ≤ R/16, D_hF = (F(·+h)−F)/|h|, D_h²F = (F(·+h)+F(·−h)−2F)/|h|². *(a)* Let η be a cut-off, η = 1 on B_{7R/8}. Test (2.1) with ζ = D_{−h}(η²D_hW~), D_{−h}F = (F(·−h)−F)/|h|. The left side is ∫|y|^a∇D_hW~·∇(η²D_hW~). On supp μ, W = 0, and ζ = −[η²(x−h)W(x−h)+η²(x)W(x+h)]/|h|² ≤ 0. So the left side is ≤ 0, and ∫η²|∇D_hW~|²|y|^a ≤ C∫|∇η|²|D_hW~|²|y|^a. With ζ = η²W~ in (2.1) the right side is 0, and we get Caccioppoli's inequality for W~. Together ∫_{B_{3R/4}}|D_h²W~|²|y|^a ≤ CR^{−4}∫_{B_R}W~²|y|^a. *(b)* (D_h²W~)^− is a subsolution of L_a in B_{3R/4}: where D_h²W < 0 on {y = 0}, 2W > W(·+h)+W(·−h) ≥ 0, so W > 0 and this point is not in supp μ; hence only the positive measures μ(·±h) contribute if D_h²(2.1) is tested with ζφ'(D_h²W~), ζ ≥ 0, φ convex, φ' ≤ 0, φ' = 0 on [−ε',∞). By (a), (b), the local estimates and Step 1
D_h²W~ ≥ −CR^{−2}sup_{B_R}|W~| ≥ −Cε(2R) on B_{R/2}.
R → ∞ gives D_h²W~ ≥ 0 for all h. So W~(·,y) is convex for y ≠ 0, and by monotone convergence W is convex, with values in [0,∞), and continuous.

**Step 3: the recession cone has interior points.** Λ = {W = 0} is closed and convex, 0 ∈ Λ, supp μ ⊂ Λ. Let Σ ⊂ Λ be its recession cone (the largest closed convex cone with Λ+Σ ⊂ Λ). Suppose that int Σ = ∅. Then Σ lies in a hyperplane e^⊥, |e| = 1. If x_n ∈ Λ, |x_n| → ∞, then all limit points of x_n/|x_n| are in Σ. So for every δ > 0 there is R_δ with |x·e| ≤ δ|x| for x ∈ Λ, |x| ≥ R_δ. Let χ ∈ C_c^∞(R^d) be radial, nonincreasing in |x|, ∫χ = 1, and u*χ = f(|·|), k = ∂_e²(u*χ). f is strictly decreasing, and ∂_e²(u*χ)(0) = −d^{−1}∫∇u·∇χ < 0. So k(z) = f'(|z|)/|z| < 0 for z ⊥ e, z ≠ 0, and k(0) < 0. For |z| → ∞, k(z) = (s−1)|z|^{−1−s}[(s+1)(z·e)²/|z|²−1]+O(|z|^{−3−s}). Therefore there are δ_0, c_0 > 0 with k(z) ≤ −c_0(1+|z|)^{−1−s} whenever |z·e| ≤ δ_0(1+|z|). With χ_R = R^{−d}χ(·/R) the convexity of W gives
0 ≤ ∫W∂_e²χ_R dx = R^{−1−s}∫k(x'/R)dμ(x')
(the renormalizing terms and l are affine). For large R every x' ∈ supp μ satisfies |x'·e| ≤ δ_0(R+|x'|). So the right side is at most −c_0∫(R+|x'|)^{−1−s}dμ(x') < 0. This contradiction shows int Σ ≠ ∅.

**Step 4: Λ = R^d or a half-space.** Let c_u be the constant with (−Δ)^{α/2}u = c_uδ_0. For φ ∈ C_c^∞ and h ∈ R^d, ∫D_h²V(−Δ)^{α/2}φ dx = c_u∫D_h²φ dμ, and ∫∂_eV(−Δ)^{α/2}φ dx = −c_u∫∂_eφ dμ (Fubini: (−Δ)^{α/2}φ = O(|x|^{−d−α}), d+α > 1+s, α > 1). *If Λ = R^d*, then V = l, ∫D_h²φ dμ = 0 for all φ, h, so μ has an affine density. It is ≥ 0, so μ = c·m_d.
*Let D = R^d∖Λ ≠ ∅.* For e ∈ Σ the function τ ↦ W(x+τe) is convex and does not increase. Choose linearly independent e_1,…,e_d ∈ int Σ, v_i = −∂_{e_i}W ≥ 0. These functions are locally bounded, 0 almost everywhere in Λ, integrable against (1+|x|)^{−d−α} (W is convex and o(|x|²), so ∇W = o(|x|)), and (−Δ)^{α/2}v_i = 0 in D. If v_i vanished at a point of D, it would vanish identically, W would be constant in the direction e_i, and as x+τe_i ∈ Σ ⊂ Λ for large τ, W = 0. So v_i > 0 in D. The uniform boundary Harnack principle for α-harmonic functions in open sets (Bogdan, Kulczycki, Kwaśnicki, Probab. Theory Relat. Fields 140 (2008), Theorem 1; for Lipschitz domains Bogdan 1997) gives a constant C = C(d,α) with
f_1(x)f_2(x') ≤ Cf_1(x')f_2(x) for x,x' ∈ D∩B_R, all R > 0,
for all f_1,f_2 ≥ 0 that are locally bounded, 0 almost everywhere on Λ and α-harmonic in D (they are regular α-harmonic in D∩B_{2R}, because the process leaves this Lipschitz set by a jump). So f_1/f_2 is bounded above and below on D. Let κ = inf_D f_1/f_2; apply the inequality to f_1−κf_2 and f_2: sup_D(f_1−κf_2)/f_2 ≤ C·0. Hence f_1 = κf_2: *such functions are unique up to a factor.* So v_i = κ_iv_1, ∇W = v_1ξ with a constant vector ξ, W depends only on x·e, e = ±ξ/|ξ|, and since int Σ ≠ ∅, Λ = {x·e ≤ c_0} for one choice of the sign. The function ((x·e−c_0)_+)^{α/2} is also of this kind. So ∂_eW = κ((x·e−c_0)_+)^{α/2}, W = κ'((x·e−c_0)_+)^{1+α/2}, κ' > 0.
*The measure.* With t = x·e−c_0: (−Δ)^{α/2}t_+^{α/2} = −c|t|^{−α/2}1_{t<0} in the sense of distributions, c > 0. So ∂_eμ = −c'|t|^{−α/2}1_{t<0}, and μ is invariant in the directions ⊥ e. As supp μ ⊂ {t ≤ 0}, μ = c''(t_−)^{1−α/2}dx, and 1−α/2 = β/2.

**Step 5: these measures are local minimizers.** Both have restricted growth (β/2 < β). *m_d:* D_h²V = ∫D_h²u dz = 0, so V is affine; use Theorem 1. *μ = t_+^{β/2}dx, t = (x−x_0)·e:* let W_0 = κ(t_−)^{1+α/2} with κ > 0 such that (−Δ)^{α/2}∂_eW_0 = c_u∂_eμ (Step 4 with −e). All first derivatives F of V−W_0 are integrable against (1+|x|)^{−d−α} and satisfy (−Δ)^{α/2}F = 0 in R^d (for directions ⊥ e both ∂μ and ∂W_0 vanish); so they are polynomials of degree ≤ 1, and V−W_0 is a polynomial of degree ≤ 2. The means over B_R of all second derivatives of V tend to 0 for R → ∞ (they are ∫∂²(u*χ_R)dμ = O(ε(R))), and so do those of W_0, because ∂_e²W_0 = O(|t|^{α/2−1}). So V = W_0+l with an affine l, V ≥ l, and V = l exactly on {t ≥ 0} = supp μ. By Theorem 1 μ is a local minimizer. ∎

## 3. M3: no

**Theorem 3.** A hyperplane with its surface measure, equally spaced parallel hyperplanes (with any weights), and every measure Σw_jω_{r_j} on concentric spheres (diffuse, with restricted growth) are not local minimizers.

*Proof.* By Theorem 2 every local minimizer ≠ 0 is absolutely continuous. *Direct reason:* near a point x of one of these hypersurfaces with density w > 0 one has V = V(x)−cw·dist^{1−β}+O(dist), c > 0, on a normal line, since the potential of a smooth hypersurface with the kernel |x|^{1−s}, d−1 < s < d, has a cusp-like maximum there. So V < l near supp μ if V = l on supp μ, and the condition of Theorem 1 fails: the energy decreases if a piece of the surface is split into two parallel pieces. ∎

*Remark.* Every local minimizer μ for which V is continuous is reflectionless: for f ∈ Lip_0, ∫f dμ = 0, and a fixed vector v let η_τ = (id+τfv)_#μ−μ; then ∫dη_τ = 0, ∫x dη_τ = 0, and η_τ is admissible for small τ of both signs. So the derivative of the energy at τ = 0, a multiple of ⟨R(fμ),1⟩_μ·v, is 0. The converse is false by Theorem 3: single and equally spaced hyperplanes are reflectionless (listed in the source), and so are suitable families of concentric spheres.
