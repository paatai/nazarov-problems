Curated by Paata Ivanisvili

# Remark — between the L² threshold and the critical value the factorization formula with the two infinite limits fails in L¹

Written 02:50 PT, 22 December 2026. Status: proved below; not checked by a second reader. It concerns problem N215 (Gaussian noise that is white in time) and the statement recorded there for β < β_c with factors on finite time windows.

## Setting

d ≥ 3; p_t(z) = (2πt)^{−d/2}e^{−|z|²/(2t)}. W is a Gaussian white noise on ℝ×ℝ^d (time × space) with expectation ⟨·⟩; φ ≥ 0 is bounded, measurable, with compact support, not a.e. zero; ξ(r,x) = ∫φ(x−w)W(r,dw); R(x) = ∫φ(x+w)φ(w)dw, a bounded continuous function with compact support, R ≥ 0, R(0) > 0. β > 0.

For the law P of a continuous random path X on a bounded interval I (independent of W) put F_P = E^P exp(β∫_Iξ(r,X_r)dr−½β²R(0)|I|). Then ⟨F_P⟩ = 1 and, for two such laws on the same interval,

 (1) ⟨F_PF_{P′}⟩ = E^{P⊗P′}exp(β²∫_IR(X_r−X′_r)dr).

- 𝒵^{y,t}_{x,s} = F for the Brownian bridge from (x,s) to (y,t): the normalized point-to-point function, Z^{y,t}_{x,s} = p_{t−s}(y−x)𝒵^{y,t}_{x,s}.
- Z^T_{x,s} = F for the Brownian motion from x on [s,T]; Z^{y,t}_S = F for the Brownian motion that ends at y, on [S,t].

(Z^T_{x,s})_{T>s} and (Z^{y,t}_S)_{S<t} are non-negative martingales with mean 1; Z^∞_{x,s}, Z^{y,t}_{−∞} are their almost sure limits. β_c = sup{β ≥ 0: (Z^T_{0,0})_{T>0} is uniformly integrable}. (These β form an interval: Z^T_{0,0} at a coupling β < β′ is the image of Z^T_{0,0} at β′ under a Mehler operator, that is, an average over measure preserving maps; so ⟨G(Z^T_{0,0})⟩ at β is at most its value at β′ for convex G, and one uses the criterion of de la Vallée-Poussin.) β_{L²} = sup{β ≥ 0: sup_T⟨(Z^T_{0,0})²⟩ < ∞}; by (1), ⟨(Z^T_{0,0})²⟩ = E₀exp(β²∫_0^TR(X_r)dr), where X is a Brownian motion with covariance matrix 2I (generator Δ). So β_{L²} ≤ β_c. The error of the factorization formula is δ^{y,t}_{x,s} = 𝒵^{y,t}_{x,s}−Z^∞_{x,s}Z^{y,t}_{−∞}.

## Statement

**Proposition.** Let β_{L²} < β < β_c. There are λ₁ = λ₁(β) > 0 and c > 0 such that for all x, y ∈ ℝ^d and t−s ≥ 1

 (2) ⟨Z^∞_{x,s}Z^{y,t}_{−∞}⟩ ≥ c(t−s)^{−d/2}exp(λ₁(t−s)−(|y−x|+1)²/(t−s)).

Hence ⟨|δ^{y,t}_{x,s}|⟩ ≥ (right side of (2))−1. For every a < √λ₁ it tends to ∞ as t−s → ∞, exponentially fast and uniformly for |y−x| ≤ a(t−s). In particular the factorization formula with the two infinite limits, ⟨|δ^{y,t}_{x,s}|⟩ → 0, is false for every such β, for all displacements |y−x| ≤ a(t−s).

*What is true for these β* (`constructor_A3.md`, (W2)): the formula holds in L¹ with a polynomial rate if the two limits are replaced by partition functions on time windows of length √(t−s); and δ^{y,t}_{x,s} → 0 in probability for |y−x| ≤ (t−s)^σ, σ < 1. So the product of the limits is close to 𝒵^{y,t}_{x,s} with high probability, but it is not uniformly integrable: both limits see the same noise in the whole interval (s,t).

*For β < β_{L²}* the formula holds in L¹ (N215). The case β = β_{L²} is not treated here. We do not claim that the interval (β_{L²},β_c) is non-empty for this model. For polymers on ℤ^d, d ≥ 3, in an i.i.d. environment it is: the exponent p*(β) = sup{p: sup_nE(W_n^β)^p < ∞} is a continuous bijection from (0,β_c] to [1+2/d,∞) (Junk–Lacoin, arXiv:2612.34815, Proposition 1.1), and 1+2/d < 2.

## Proof

By translation invariance let s = 0, x = 0; γ := β².

**Step 1: reduction to the interval (0,t).** Let 𝒢 be the σ-field of the noise in (0,t). Z^∞_{0,0} is a function of the noise in (0,∞), Z^{y,t}_{−∞} one of the noise in (−∞,t). The noises in (−∞,0), (0,t), (t,∞) are independent, so the two limits are conditionally independent given 𝒢. As β < β_c, the martingales are uniformly integrable (for the backward one by time reversal), hence E[Z^∞_{0,0}|𝒢] = Z^t_{0,0}, E[Z^{y,t}_{−∞}|𝒢] = Z^{y,t}_0. All variables are non-negative, so ⟨Z^∞_{0,0}Z^{y,t}_{−∞}⟩ = ⟨Z^t_{0,0}Z^{y,t}_0⟩. By (1)

 (3) ⟨Z^∞_{0,0}Z^{y,t}_{−∞}⟩ = E exp(γ∫_0^tR(X_r−Y_r)dr),

with independent X, a Brownian motion with X_0 = 0, and Y, a Brownian motion run backwards from Y_t = y.

**Step 2: a formula for (3).** Let q_t(a,b) be the kernel of e^{tH}, H = Δ+γR on L²(ℝ^d); by the Feynman–Kac formula q_t(a,b) = p_{2t}(b−a)E exp(γ∫_0^tR(D_r)dr), where D is the bridge from a to b of a Brownian motion with covariance 2I. The joint density of (Y_0,X_t) at (w,x′) is p_t(y−w)p_t(x′); given these values X and Y are independent Brownian bridges from 0 to x′ and from w to y, so D = X−Y is the bridge (covariance 2I) from −w to x′−y. As p_t(e)p_t(e′) = p_{2t}(e−e′)p_{t/2}((e+e′)/2), with e = x′, e′ = y−w and the substitution a = −w, b = x′−y we obtain

 (4) ⟨Z^∞_{0,0}Z^{y,t}_{−∞}⟩ = ∫∫p_{t/2}(y+(a+b)/2)q_t(a,b)da db.

**Step 3: H has a positive eigenvalue.** Let λ₁ = sup spec H. *Claim: λ₁ > 0.* Suppose that λ₁ ≤ 0. Then γ∫R|f|² ≤ ∫|∇f|² for all f ∈ C_c^∞(ℝ^d). Let g be the kernel of G = (−Δ)^{−1} (g(z) = c_d|z|^{2−d}) and T = √R G√R, a symmetric operator on L²(ℝ^d), bounded since R is bounded with compact support. For u ∈ L² and f = G√Ru we have ∫|∇f|² = ⟨u,Tu⟩ and by the inequality (which extends to such f by density in the homogeneous Sobolev space) γ‖Tu‖² = γ∫R|f|² ≤ ⟨u,Tu⟩ ≤ ‖u‖‖Tu‖; so ‖T‖ ≤ 1/γ. Choose γ′ with β²_{L²} < γ′ < γ. By Tonelli's theorem and the Markov property
 E_0exp(γ′∫_0^∞R(X_r)dr) = Σ_{k≥0}γ′^k((GR)^k1)(0), and (GR)^k1 = G√R·T^{k−1}√R for k ≥ 1.
Let k₀ be so large that the function v = √R·(GR)^{k₀}g is in L² ((GR)^{k₀}g: apply GR k₀ times to g; each application of G to a function with compact support raises the integrability exponent p < d/2 to p′ with 1/p′ = 1/p−2/d, and gives a locally bounded function if p > d/2; g is locally in L^p for p < d/(d−2)). We have ((GR)^k1)(0) = ⟨√Rg,T^{k−1}√R⟩ and T^{k₀}√Rg = v; all kernels are non-negative, so by Tonelli's theorem k₀ of the factors T can be moved to the left side: ((GR)^k1)(0) = ⟨v,T^{k−k₀−1}√R⟩ ≤ ‖v‖‖T‖^{k−k₀−1}‖√R‖ for k ≥ k₀+1. The finitely many terms with k ≤ k₀ are finite. As γ′‖T‖ ≤ γ′/γ < 1, the series converges. So sup_T⟨(Z^T_{0,0})²⟩ < ∞ at the coupling √γ′ > β_{L²}, a contradiction. This proves the claim.
R is bounded with compact support, so γR is a relatively compact perturbation of Δ and the essential spectrum of H is (−∞,0]. Hence λ₁ > 0 is an eigenvalue. Since q_t > 0, the operator e^{tH} improves positivity, and there is a normalized eigenfunction ψ ∈ L² with ψ > 0 almost everywhere.

**Step 4: conclusion.** Let f be the indicator function of the unit ball B(0,1). By the spectral theorem ⟨f,e^{tH}f⟩ ≥ e^{λ₁t}⟨f,ψ⟩², and ⟨f,ψ⟩ > 0. For |a|, |b| ≤ 1 we have |y+(a+b)/2| ≤ |y|+1 and p_{t/2}(y+(a+b)/2) ≥ (πt)^{−d/2}e^{−(|y|+1)²/t}. Restrict the integral in (4) to |a|, |b| ≤ 1:
 ⟨Z^∞_{0,0}Z^{y,t}_{−∞}⟩ ≥ (πt)^{−d/2}e^{−(|y|+1)²/t}⟨f,e^{tH}f⟩ ≥ (πt)^{−d/2}⟨f,ψ⟩²e^{λ₁t−(|y|+1)²/t},
which is (2). Finally ⟨|δ^{y,t}_{0,0}|⟩ ≥ ⟨Z^∞_{0,0}Z^{y,t}_{−∞}⟩−⟨𝒵^{y,t}_{0,0}⟩ = ⟨Z^∞_{0,0}Z^{y,t}_{−∞}⟩−1. (If the mean of the product is infinite, there is nothing to prove.) For |y| ≤ at, a < √λ₁, the exponent is at least (λ₁−a²)t−2a−1/t. ∎

## Consequence for the sheet N215 (proposal, after a second reading)

In the paragraph after the theorem for β < β_c replace "We do not claim this in L¹ outside the L² region: for the Poisson environment [Sh26] claims that the L¹ form with the two infinite limits fails at some points of weak disorder." by: "In L¹ this is false for β_{L²} < β < β_c: there the mean of Z^∞_{x,s}Z^{y,t}_{−∞} grows exponentially in t−s, because it equals the second moment E exp(β²∫_s^tR(X_r−Y_r)dr) for a forward and a backward Brownian motion, while the mean of Z^{y,t}_{x,s}/p_{t−s}(y−x) is 1. For the Poisson environment such a failure at some points of weak disorder is claimed in [Sh26]."

Points for the reader to check: conditional independence and uniform integrability in Step 1; formula (4), in particular the Jacobian and the argument of p_{t/2}; the inequality ‖T‖ ≤ 1/γ and the terms with small k in Step 3.
