Curated by Paata Ivanisvili

# Lemma: B ≥ √15/4 > 29/30 in the transport inequality, and a sharper form (version 2)

Version 2 of LEMMA_29_30.md, with the additions T1 (approximation), T2 (position), T3 (the family Q) of HOSTILE_transport.md. Statement and constants are unchanged. References "5.5", "6.x" are to `PROOF_n14_n40.md`.

**Setting.** γ = standard Gaussian law on Rⁿ, h = entropy, μ = even log-concave law with covariance Id, e = e(μ) := (h(γ) − h(μ))/n ≥ 0. B(μ) := sup E X·Z/n over all couplings of X ~ μ, Z ~ γ. For a solution K in covariance position the inequalities 5.5 and `t2` use the law μ of X′ = R₁ϱ(θ)θ/s; its density is proportional to exp(−s²|x|²_K/2), its covariance is Id by (N1), and e = log(sC^{1/n}) (6.3). Used before: B ≥ 1 − .35e.

Lines (α_i, β_i), i = 1, …, 5: (2.248888, .01164), (1.4593433, .049138), (1.1307598, .074723), (.6137284, .12409), (0, 1/5).
g(δ) := min_i (α_iδ + β_i), ψ(δ) := δ + ½ log(1 + g(δ)/3) for δ ≥ 0. g is nondecreasing, so ψ is continuous and strictly increasing, and ψ(δ) − δ does not decrease. Let δ*(e) be the solution of ψ(δ) = e if e ≥ ψ(0), and δ*(e) := 0 if e < ψ(0). δ* is continuous and nondecreasing.

**Lemma.**
0. B ≥ exp(δ*(e) − e).
1. B ≥ √15/4 = .96824… > 29/30.
2. If δ₀ ≥ 0 and ψ(δ₀) ≤ e, then B ≥ exp(δ₀ − e).
3. (Boxes) If s ≥ u, C ≤ H, δ₀ ≥ 0 and ψ(δ₀) ≤ log u + (log H)/n, then sB ≥ H^{−1/n} exp(δ₀).
4. (Same, other form) Let E = log u + (log H)/n and 0 < b < 1. If b²(1 + (α_i(E + log b) + β_i)/3) ≤ 1 for one i, then sB ≥ ub.

**Proof.** *Reduction to good laws (T1).* Let μ_k be the approximations of 6.4, normalized to covariance Id; they are good, e(μ_k) → e(μ) and B(μ_k) → B(μ) (B is continuous for the distance W₂). δ* is continuous. So it is enough to prove 0 and 1 for good μ. Statement 2 follows from 0: ψ(δ₀) ≤ e gives δ₀ ≤ δ*(e). Now let μ be good.

*Position (T2).* Take w(x) = x in Lemma 6.1, so H(x) = x − 1. The proof of 6.2(a) uses of H only that it is concave, that H(x) < 0 for small x, and that H(x) ≥ c₁x − c₂ with c₁ > 0. So there is D > 0 such that the Brenier map T of γ onto D#μ satisfies E H(τ) = 0, i.e. E τ = Id, where τ = DT. D#μ is good again, so T is smooth and τ, τ⁻¹ are bounded. Put V = E|τ − Id|², Δ = −E log det τ = E tr(τ − Id − log τ) ≥ 0, δ = Δ/n, S = Cov T(Z) = D² (because Cov μ = Id).

*V ≤ n/5.* Lemma 6.1 with w(x) = x, G(x) = x²/3: 2V ≤ E tr τ²/3 = (n + V)/3.

*The family Q (T3).* Let w ≥ 0 be continuous and nondecreasing on [0,∞), H(x) = ∫₁ˣ w(u)du/u, F(x) = ∫₀ˣ w², k real, 0 ≤ c < 1, t = x − 1 and
Q(x) := 2H² − 2(H − kt)²/(1 + ct) − F/x.
Then E tr Q(τ) ≤ 0. Indeed, let J := H(τ) − k(τ − Id) and W := Id + c(τ − Id) = (1 − c)Id + cτ > 0. As E τ = Id, we have E J = E H(τ) and E W = Id. The block matrices (J²W⁻¹, J; J, W) are ≥ 0, so is their mean, and therefore (E H(τ))² = (E J)² ≤ E J²W⁻¹. Lemma 6.1 says 2E tr H(τ)² − 2 tr (E H(τ))² ≤ E tr (F/x)(τ). Insert the bound of (E H(τ))².

*V ≤ α_iΔ + β_i n, i ≤ 4.* For each line there are functions w_j, piecewise linear with w_j(0) = 0 and slopes ≥ 0, and numbers k_j, c_j ∈ [0,1), b_j ≥ 0, γ_i (file `vlines.json`) such that for all x > 0
α_i(t − log x) + β_i + γ_it + Σ_j b_jQ_j(x) ≥ t².
Insert τ and take E tr: E tr(τ − Id) = 0 and E tr Q_j(τ) ≤ 0 give V ≤ α_iΔ + β_in. The scalar inequality is proved by three independent programs: `vlemma.py`, `vlines2.py` (ball arithmetic) and `hostile_transport_code/scalar_lines.py` (integer interval arithmetic). Together: V ≤ n g(δ).

*Covariance.* T is odd, and its part of Hermite degree 1 is (E τ)Z = Z. So N := T(Z) − Z has only degrees ≥ 3, S = Id + E NNᵀ, and tr S − n = E|N|² ≤ V/3 ≤ n g(δ)/3 (spectral gap 3).

*Coupling.* X := S^{−1/2}T(Z) = D⁻¹T(Z) has the law μ, and E X·Z = tr(S^{−1/2} E τ) = tr S^{−1/2}. So B ≥ tr S^{−1/2}/n.

(1) x^{−1/2} is convex, so B ≥ (tr S/n)^{−1/2} ≥ (1 + 1/15)^{−1/2} = √15/4, and 15/16 > (29/30)².

(0) h(D#μ) = h(μ) + ½ log det S and h(D#μ) = h(γ) − Δ. So e = δ + (log det S)/(2n) ≤ δ + ½ log(tr S/n) ≤ ψ(δ). If e ≥ ψ(0), this gives δ ≥ δ*(e); if e < ψ(0), then δ ≥ 0 = δ*(e). By the arithmetic-geometric mean inequality B ≥ (det S)^{−1/(2n)} = exp(δ − e) ≥ exp(δ*(e) − e).

(3) Let E = log u + (log H)/n and t = (log H − log C)/n ≥ 0. Then e = log(sC^{1/n}) ≥ E − t. If δ₀ − t > 0, then ψ(δ₀ − t) ≤ ψ(δ₀) − t ≤ E − t ≤ e, because ψ(x) − x does not decrease; so δ*(e) ≥ δ₀ − t. If δ₀ − t ≤ 0, this is trivial. By 0
sB ≥ s exp(δ*(e) − e) = C^{−1/n}exp(δ*(e)) ≥ C^{−1/n}exp(δ₀ − t) = H^{−1/n}exp(δ₀).

(4) Put δ₀ = E + log b. If δ₀ ≥ 0, the condition says ½ log(1 + (α_iδ₀ + β_i)/3) ≤ −log b, so ψ(δ₀) ≤ δ₀ − log b = E, and (3) gives sB ≥ H^{−1/n}exp(E + log b) = ub. If δ₀ < 0, then by 0 sB ≥ C^{−1/n}exp(δ*(e)) ≥ C^{−1/n} ≥ H^{−1/n} = u exp(−E) > ub. ∎

**Values.**

| e | .03 | .05 | .08 | .10 | .12 | .14 | .15 | ≥ .16 |
|---|---|---|---|---|---|---|---|---|
| new | .9905 | .9852 | .9784 | .9747 | .9716 | .9696 | .9687 | .9682 |
| 1 − .35e | .9895 | .9825 | .9720 | .9650 | .9580 | .9510 | .9475 | .9440 |

Below e ≈ .02 the old bound is as good; the programs take the larger one. The old bound is used in the form sB ≥ u(1 − .35E); this needs e ≤ 1.8, which is true for all boxes. Tests: for eleven even one-dimensional laws exp(−|x|^p) the bound is below the true value (`test_lemma.py`).

**In the programs.** Checker 1 (`rig.sB_low`) uses 3 with one line ψ_i ≥ ψ in the place of ψ; checker 2 (`verify2_cov.sB2`) uses 4. Both need an upper end of E, both round the result down, and both prove the four lines before they use them (final versions, `checkers_final/`).
