Curated by Paata Ivanisvili

# Statements to be proved (N214, the whole weak disorder phase)

**Setting.** d ≥ 3. φ : R^d → [0,∞) is bounded, measurable, with compact support, R(x) = ∫φ(x+w)φ(w)dw. W is space-time white noise on R×R^d. p_t(x) = (2πt)^{−d/2}e^{−|x|²/(2t)}. For s < t, x, y ∈ R^d and β ≥ 0 let X be a Brownian bridge from x (at time s) to y (at time t), independent of W, and

 𝒵^{y,t}_{x,s} = E_X exp( β∫_s^t∫φ(X_r−w)W(dr,dw) − ½β²R(0)(t−s) ),  Z^{y,t}_{x,s} = p_{t−s}(y−x)𝒵^{y,t}_{x,s}.

For a Brownian motion with drift a ∈ R^d that starts at (z,s), respectively ends at (w,t), let Z^{+,τ}_{z,s,a}, Z^{−,τ}_{w,t,a} be the corresponding partition functions on [s,s+τ], respectively [t−τ,t] (positions z+a(r−s)+B_{r−s}, respectively w−a(t−r)+B_{t−r}, at time r; same exponential, with ½β²R(0)τ). Let Z_T(β) = Z^{+,T}_{0,0,0}, a non-negative martingale in T with mean 1, and

 β_c := sup{β ≥ 0 : the family (Z_T(β))_{T≥0} is uniformly integrable} ∈ (0,∞].

**Theorem A (moments).** Let β > 0 be such that (Z_T(β))_T is uniformly integrable, and p*(β) := sup{p ≥ 1 : sup_TE Z_T(β)^p < ∞}. Then p*(β) ≥ 1+2/d. If 0 < β < β_c, then p*(β) > 1+2/d.

**Theorem B.** Let 0 ≤ β < β_c. Then there are p ∈ (1,2], θ ∈ (0,1] and finite constants C, C_q (q < ∞) such that for all s < t, T = t−s, z, w, a ∈ R^d, τ > 0:
(W1) E(𝒵^{w,t}_{z,s})^p ≤ C;
(W2) if T ≥ 16: E|𝒵^{w,t}_{z,s}−Z^{+,√T}_{z,s,a}Z^{−,√T}_{w,t,a}| ≤ C(T^{−θ}+|a−(w−z)/T|^θ);
(W3) E(𝒵^{w,t}_{z,s})^{−q}, E(Z^{+,τ}_{z,s,a})^{−q}, E(Z^{−,τ}_{w,t,a})^{−q} ≤ C_q for all q < ∞.

**Theorem C.** Let 0 ≤ β < β_c. Then all assertions (0)–(vii) of the theorem in `blind_statements_A2.md` hold for this β (there they are stated for β² < β²_{L²}). In particular there is one event of probability one on which, for every realisation ω in it and for every b ∈ R^d, there is up to a positive factor exactly one function u : R^d×R → (0,∞), Borel in space, with u(y,t) = ∫u(x,s)Z^{y,t}_{x,s}(ω)dx for all s < t, y, and −ln u(x,0) = b·x+o(|x|) as |x| → ∞.

(It is allowed to use Theorem 6(a) of the second part: (W1)–(W3) for some β imply the assertions (0)–(vii) for this β.)
