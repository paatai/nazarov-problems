Curated by Paata Ivanisvili

# WORKING NOTES (not a report, not for audit yet): exact leading asymptotics of C(Q), N027 (b)

**Saved:** 22 December 2026, 00:20 PT. Separate from the finished report `constructor_A.md`.

**Aim:** lim_{Q→∞} C(Q)/(Q log Q) = θ* = 4/(8−e) = 0.7573…, for one- and two-sided level sets, ε_J = ±1 or |ε_J| ≤ 1.

**Lower bound (plan).** K = C(Q), k = K/Q; v(x,y,σ) = V(x,y,σQ,1)/Q, V = sup(w{ψ≥1}−K∫|φ|w); α(y) = v(0,y,1); u = v−σα(y).
−k|x|−1/Q ≤ u ≤ 0. Average over y ∈ [η,1−η], put x = e^{−L}, average over L. Limit: concave G on (0,1), θ ≤ liminf k/log Q,
G(σ) ≥ ½Σ(1±ξ)[G(σ±D)−θ log(1±ξ)]+D|ξ| and (overshoot of w = Qm) G(σ) ≥ G(σ−D)−θ log 2+D.
Equivalent: N = e^{(G−σ)/θ} and M = N e^{2σ/θ} are concave, 2N(σ) ≥ N(σ′) for σ′ < σ. Then
N(θ/2) ≥ (e/2)N(θ), N(1) ≤ N(θ)(2−1/θ), N(1) ≥ ½N(θ/2): so 2−1/θ ≥ e/4, θ ≥ 4/(8−e).

**Upper bound (plan).** For θ > θ*: B_1 = min{w, KF+Qm·v(f,1−λ,w/(Qm))}, K = θQ log Q+CQ,
v = α(y)(σ−(c+bσ²)/Q)+ρ(x)G(σ)−Ψ(x), α a smoothed |y|, ρ a smoothed |x|, Ψ ≈ κ|x|+θ|x|log(Q|x|), G the extremal profile with a small margin.
Checks to write: concavity on segments with |dy| ≤ |dx| for σ ≤ 1+ω_0; monotonicity in m; overshoots σ_+ ≥ 1+ω_0.
