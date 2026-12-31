Curated by Paata Ivanisvili

# N179 (b), removal of log γ in the delay t₁: hostile audit of constructor_A_frozen.md

**Verdict: VALID WITH FIXES.** The theorem and every lemma are right; I found no gap. Two fixes, one line each, neither touches the proof:
* **F1** (Lemma 3, last sentence). For τ > γ the value at τ = γ gives C₃e^{−H(0)}(e^{−4γ}+e^{−γ/300}) ≤ 2C₃e^{−H(0)}e^{−γ/300}. So (K) holds for all τ ≥ 1 with 2C₃ in place of C₃. Say this.
* **F2** (Theorem). Say what γ₀ is: the maximum of the threshold of Theorem 6.2 (the source only says "γ large"), of γ₁ in Lemma 3, and of the thresholds in 5.2 and 5.3.

Optional: **O1.** The direct proof works for all σ ≥ 32C₃e^{−γ/300}, not only for σ > 1/γ (5.2 needs only C₃e^{−γ/300} ≤ σ/32). So Theorem 6.2 is needed only for exponentially small σ. **O2.** Consequence for Theorem 1.1, see Section 5.

31 December 2026, 05:51 to 06:00 PT. Audited: the frozen copy, md5 5d5a33ee2cd8fa26e25abacb51f2115e. I had read a draft of it at 05:54, before the freeze. The blind reconstruction was not opened. Level: every line derived again by hand; own numerical tests.

## 1. Statement against the source (TeX file of arXiv:2004.06441, compiled)
* H is (4.11) = (5.2): continuous, H′ = 0 at 1/√2 and −γ/4 at 1 from both sides, so C^{1,1}; ΔH = −γ on the annulus, 0 elsewhere.
* Theorem 6.2: f₀ ∈ L^∞∩L²(e^H), no sign condition; Z^σ = σe^{−H(0)}‖f₀e^H‖₁²; t₁ = C(1+log σ^{−1}+log γ); exponent −(γ−8)/8; factor ‖f₀‖²_∞. Agrees. At t = t₁ the right side is +∞, so "t ≥ t₁" and "t > t₁" are the same. "σ sufficiently small" stands only in the text before (6.14); Theorem 6.7 uses all σ ∈ (0,1).
* Remark 6.3 is quoted correctly. Theorem 3.1 with d = 2 is C max{1/t, γ}; its hypotheses hold for Φ = H.
* All numbers quoted in the text are right: (4.11), (5.3), (5.4), (6.8), (6.9), (6.14), (6.15), (6.16), (6.20), Theorems 3.1, 6.2, 6.4, 6.7, Proposition 6.5, Lemmas 6.6, 6.8.

## 2. Numbers of the sketch
H(0) = 0.0383566γ, H(r₀) = 0.0221071γ, 2H(r₀)−H(0) = 0.0058575γ. Drift of |X|²: 4+2rH′ ≤ 4−4ν, ν = 3γ/40; T₀ = |y|²/(4G_ν) in law (own simulation for ν = 2 agrees). 2ν−γ/40 = γ/8 and 4ν−γ/4 = γ/20 exactly. μ(|x|>R) = 8πR^{−(γ−8)/4}/(γ−8). Wang's factor for the generator Δ+∇H·∇ is exp(|x−y|²/(2t)) (equality for the free heat kernel, variance 2t); diameter 2 gives e^{2/t}. Gap ≥ π²/4. All right.

## 3. The frozen text, line by line
| Place | What I checked | Result |
|---|---|---|
| Reduction | σ ≤ 1/γ gives t₁(6.2) ≤ 2C_*(1+log σ^{−1}); right side of (6.15) grows with t₁ and with 1/c | right |
| (1.1) to (1.3) | integrals; symmetry q_t(z,x) = p_t(x,z)e^{−H(z)}, so the bound is at the starting point z | right |
| Lemma 1(a) | H concave on D (H′ ≤ 0, nonincreasing); noises cancel; both boundary terms have the good sign because D is convex; distance ≤ \|x−y\|(1−u/t), so θ ≤ t; h is bounded, so ϱ is a martingale; ∫\|h\|² ≤ \|x−y\|²/(2t); Eϱ² | right, also the roles of x and y |
| Lemma 1(b), (c) | e^{4/t}; mean-zero part decays with 2·π²/4 = 4.93 > 4; bracket: Eϱ² ≤ e for t = 2, factor ½(e−1)^{1/2} = 0.655 | right |
| Lemma 2 | Lw = 1, w ∈ C²; w(r₀) ≤ e^{H(0)−H(r₀)}r₀²/4; H ≤ (γ/4)(1−r); 1−e^{−0.0732γ} ≥ ½ for γ ≥ 10 | right |
| Lemma 3 | decomposition on D and off D; ‖r‖² ≤ sup r·∫r; last bracket κ/(mμ(D)); γ³e^{−γ/200} against e^{−γ/300}; monotone in τ | right, with F1 |
| Lemma 4 | LΨ = (a/u)G″+(G′/u)(1+rH′/2); G″ = G′((ν−1)/a−1); LΨ ≤ ∂_uΨ; limit 1 on {T > u₀}; Γ(ν+1) ≥ (ν/e)^ν | right |
| 5.1 | (R²)^{−p} ≤ (γs)^{−p} in both cases R = 1, R² = γs | right |
| 5.2 | remaining time t−T ≥ t₁−1 ≥ 1, so (K) applies; σ^{4C₁} ≤ σ; mean of the part T ≤ s+1 | right |
| 5.3 | killed semigroup symmetric; second part = P_{t₁−1}b; the constants add up to b̄ exactly; \|b\| ≤ F·P_y(T>s+1) for all y | right |
| I, II, III | exponents exact; γ(s+1) ≥ 1; e^{0.3306γ}, e^{0.353γ} against 100^{γ/8} = e^{0.5757γ}; factor 4π for γ ≥ 16 | right |
| End | ¼+⅛+⅛, so Z^{1/2} ≤ ½ max^{1/2}; C = max{C₁,2C_*}, c = min{1/100,c_*} | right |
| Remarks | 6.4 and 6.7 use 6.2 as a black box (read line by line); r₀² ≥ 3/4 is enough in III; numbers of item 5 | right |

## 4. Attempts to break the theorem
* *Small s:* for γs ≤ 100 one has 𝒮 ≥ F², and I, II, III stay below 𝒮/64 uniformly as s → 0, because III uses s+1.
* *Kernels near t = 0:* never used; both remaining times are ≥ t₁−1 ≥ 1.
* *σ near 1/γ and near 1:* t₁ ≥ C₁ ≥ 2 always; the only condition is C₃e^{−γ/300} ≤ σ/32.
* *Signed data, far data:* only |f₀| ≤ F and ∫|f₀|dμ = M enter; |y| > R is estimated by the mass alone.
* *Uniformity in γ, numerically:* e^{H(0)}‖q_τ(z,·)−1/m‖² at |z| = r₀, τ = ½: 3.1e-3, 2.7e-3, 2.4e-3 for γ = 3000, 9000, 30000 (24 angular modes, scheme that keeps relative accuracy). No growth.
* *Lemma 1(a), numerically:* μ(D)‖q^N_t(y,·)‖² at |y| = 0.3, 0.9, 0.999, t = 0.05 to 1, γ = 400, 3000: at most 3.95, far below e^{2/t}. γ = 30000: the same for |y| = 0.3, 0.9; |y| = 0.999 overflows.
* *Lemma 4, numerically* with the true H, γ = 100, 400, 2000, |y| < 40: the bound is never exceeded.
* *The theorem, numerically:* data 1 on shells and balls, angular modes 0 and 1, t₁ = 2(1+log σ^{−1}), c = 1/100, γ = 400, 1000, 3000: Z(t)/right side ≤ e^{−26}, and the worst ratio does not grow with γ. (Shell 4 < |x| < 4.4 at γ = 3000 underflows; no statement.)

## 5. Consequences (read once, by me only)
Section 8 of the source uses t₃ only as a number (Proposition 8.1, then τ_C ≤ t₃+1), and no other log γ occurs there. So with the new t₁ the half-time bound (1.7) of Theorem 1.1 becomes τ_C ≲ L²/γ+1 instead of L²/γ+log γ. The remark after Theorem 7.3 announces such a bound (extra time ~1) by another argument, without details; this should be credited.

## 6. Not checked
Theorems 3.1 and 6.2 of the source, the Payne–Weinberger inequality for log-concave weights, existence for reflected equations and Girsanov's theorem are quoted. Novelty was not searched.
