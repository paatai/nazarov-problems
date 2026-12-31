Curated by Paata Ivanisvili

# N179, part (b): the log γ in the delay t₁ of Theorem 6.2 can be removed

Constructor A, 31 December 2026. Status: complete proof; hostile audit of 31 December 2026: valid, with two fixes of one line each (F1, F2), which the integrator carried out in this file at 06:04 PT (`AUDIT.md` has the old and the new text; md5 of the audited text: 5d5a33ee2cd8fa26e25abacb51f2115e). For all data, not only radial ones. Source [KNRY]: A. Kiselev, F. Nazarov, L. Ryzhik, Y. Yao, *Chemotaxis and reactions in biology*, J. Eur. Math. Soc. 25 (2023), 2641–2696; numbers of arXiv:2004.06441. The chain of steps is that of `SKETCH_lead.md`; every step was derived again here.

## 0. Setting, the source, the theorem

γ > 8, r = |x|, x ∈ ℝ², and ((4.11) of [KNRY])
 H = (γ/8)(1−log 2) for r < 1/√2, H = (γ/4)(log r+1−r²) for 1/√2 ≤ r < 1, H = −(γ/4)log r for r ≥ 1.
So H′ = 0, (γ/4)(1/r−2r), −γ/(4r) in the three zones; H ∈ C^{1,1}, |∇H| ≤ γ/4, H is nonincreasing in r, H(1) = 0, ΔH = −γ for 1/√2 < r < 1 and ΔH = 0 elsewhere. μ = e^H dx, m = μ(ℝ²). f solves (5.3): ∂_t f−Δf−∇H·∇f = 0, f(·,0) = f₀; f̄ = m^{−1}∫f₀dμ; (5.4): Z(t) = ∫(f(·,t)−f̄)²dμ; (6.14): Z^σ = σe^{−H(0)}‖f₀e^H‖₁² = σe^{−H(0)}‖f₀‖²_{L¹(μ)}, σ ∈ (0,1).

*[KNRY], word for word.* "**Theorem 6.2.** Let f(x,t) be the solution to (5.3) with initial condition f₀ ∈ L^∞(ℝ²)∩L²(e^H), and let Z(t) and Z^σ be given as in (5.4) and (6.14) respectively. Let t₁ := C(1+log σ^{−1}+log γ), where C is a sufficiently large universal constant. Then for all t ≥ t₁, we have
 Z(t) ≤ max{Z^σ, (cγ(t−t₁))^{−(γ−8)/8}‖f₀‖²_∞}. (6.15)"
"**Remark 6.3.** The appearance of log γ in the definition of t₁ is likely not optimal. […] In the context of convergence to equilibrium estimates, this extra correction comes from the γ² factor in Z₁ and Z₂, which is due to the γ factor in our L^∞ estimate of ρ in Theorem 3.1 […]. We can not show this and settle here for the log γ correction that in most situations is not very significant."
The source takes γ large ("γ ≫ 1"); c, C are universal.

> **Theorem.** There are absolute constants γ₀, C, c > 0 such that for all γ ≥ γ₀, σ ∈ (0,1), f₀ ∈ L^∞(ℝ²) (real, signed) and t₁ = C(1+log σ^{−1})
>  (1) Z(t) ≤ max{Z^σ, (cγ(t−t₁))^{−(γ−8)/8}‖f₀‖²_∞} for all t > t₁.

(For γ in a bounded range in which Theorem 6.2 holds, log γ is bounded and nothing is to be shown.) "Absolute" means: independent of γ, σ, f₀, t. C₀, C₂, … are absolute. F = ‖f₀‖_∞, M = ‖f₀‖_{L¹(μ)}, ‖·‖ = norm of L²(μ).

**Reduction to σ > 1/γ.** Let C_*, c_* be the constants of Theorem 6.2. If σ ≤ 1/γ, then log γ ≤ log σ^{−1}, so C_*(1+log σ^{−1}+log γ) ≤ 2C_*(1+log σ^{−1}). For fixed t the right side of (6.15) becomes larger if t₁ is made larger (t−t₁ becomes smaller and the exponent is negative), and also if c is made smaller. So (1) holds with every C ≥ 2C_* and every c ≤ c_*. **From now on σ > 1/γ.**

## 1. Standard facts

L = Δ+∇H·∇. X is the diffusion dX = √2dB+∇H(X)du; ∇H is bounded and Lipschitz, so X is a conservative strong Markov process with a positive continuous transition density. P_tg(x) = E_xg(X_t) is symmetric in L²(μ) and a contraction in every L^p(μ); f(·,t) = P_tf₀. q_t(x,y) = q_t(y,x) is the kernel with respect to μ, p_t(x,y) = q_t(x,y)e^{H(y)} the density with respect to dy.
 (1.1) e^{H(0)}π/2 = μ(|x|<1/√2) ≤ m; μ(|x|>R) = (8π/(γ−8))R^{−(γ−8)/4} for R ≥ 1.
 (1.2) p_t(x,y) ≤ C₀γ for all x, y, t ≥ 1 ([KNRY], Theorem 3.1, d = 2: ‖ρ(·,t)‖_∞ ≤ C max{t^{−1},γ}‖ρ(·,0)‖₁ if ΔΦ ≥ −γ; for ρ(·,0) take bounded densities that converge to the point mass at x).
Hence q_t(z,x) = q_t(x,z) = p_t(x,z)e^{−H(z)} ≤ C₀γe^{−H(z)} for t ≥ 1.
Put r₀ = (4/5)^{1/2} = 0.894… Then H(0) = 0.03835…γ, H(r₀) = (γ/4)(½log(4/5)+1/5) = 0.02210…γ, and
 (1.3) 2H(r₀)−H(0) = 0.005857…γ ≥ γ/200, H(r₀) ≥ γ/200.

## 2. The reflected process in the unit disc

D = {|x|<1}. On (0,1) H′ is ≤ 0 and nonincreasing; so H is concave and nonincreasing in r, and x ↦ H(x) is concave on D. Let X^N be the diffusion with the same drift in the closed disc with normal reflection, P^N_t its semigroup, symmetric in L²(D,μ), with the Dirichlet form ∫_D|∇g|²dμ, and q^N_t its kernel with respect to μ|_D.

**Lemma 1.** For all x, y ∈ D: (a) ‖q^N_t(y,·)‖²_{L²(D,μ)} ≤ e^{2/t}/μ(D) (t > 0); (b) q^N_t(x,y) ≤ e⁴/μ(D) for t ≥ 1; (c) ‖q^N_t(y,·)−1/μ(D)‖²_{L²(D,μ)} ≤ C₂e^{−H(0)}e^{−4t} for t ≥ 1.
*Proof.* (a) *Harnack inequality (F.-Y. Wang):* for bounded measurable g
 (2.1) (P^N_tg(y))² ≤ P^N_tg²(x)·exp(|x−y|²/(2t)).
Proof by coupling. Let X start at x, dX = √2dB+∇H(X)du−n(X)dℓ, n the outer normal, ℓ the local time at ∂D. Let Y start at y and solve dY = √2dB+∇H(Y)du+(|x−y|/t)(X−Y)/|X−Y|du−n(Y)dℓ′ up to the first time θ with X = Y; Y = X after θ. The noises cancel in X−Y; ⟨X−Y,∇H(X)−∇H(Y)⟩ ≤ 0 because H is concave; ⟨X−Y,n(X)⟩ ≥ 0 and ⟨X−Y,n(Y)⟩ ≤ 0 on the boundary because D is convex. So d|X−Y| ≤ −(|x−y|/t)du for u < θ; hence θ ≤ t and X_t = Y_t. Put h = (|x−y|/(√2t))(X−Y)/|X−Y|1_{u<θ}, so ∫₀^t|h|²du ≤ |x−y|²/(2t), and ϱ = exp(−∫₀^t h·dB−½∫₀^t|h|²du). By Girsanov's theorem Y is under ϱP the reflected diffusion from y. So P^N_tg(y) = E[ϱg(Y_t)] = E[ϱg(X_t)] ≤ (Eϱ²)^{1/2}(P^N_tg²(x))^{1/2}, and Eϱ² = E[exp(−2∫h·dB−2∫|h|²)exp(∫|h|²)] ≤ exp(|x−y|²/(2t)).
Now |x−y| ≤ 2. Integrate (2.1) over x ∈ D with respect to μ: μ(D)(P^N_tg(y))² ≤ e^{2/t}∫_Dg²dμ. This is (a) (and shows that the kernel exists for every y).
(b) q^N_t(x,y) = ∫q^N_{t/2}(x,·)q^N_{t/2}(y,·)dμ ≤ e^{4/t}/μ(D).
(c) The weight e^H is log-concave on the convex set D of diameter 2, so the spectral gap of −L with Neumann conditions is at least π²/4 (Payne–Weinberger; for log-concave weights see for example Bakry–Qian 2000, Ferone–Nitsch–Trombetti 2012). [A smaller absolute gap, which is also enough (then 4 in e^{−4t} is replaced by a smaller absolute number here, in (K) and in 5.2, and C₁ becomes larger), follows from the coupling itself: for t = 2, P^N_2g(y)−P^N_2g(x) = E[(ϱ−1)(g(X₂)−k)] for every constant k, so its modulus is ≤ ½(Eϱ²−1)^{1/2}osc g ≤ ½(e−1)^{1/2}osc g < 0.66 osc g.] By (a) with t = ½ the left side is ≤ e^{−(π²/2)(t−1/2)}e⁴/μ(D), and μ(D) ≥ (π/2)e^{H(0)}. ∎

## 3. Comparison for starting points |z| ≤ r₀

S = inf{u : |X_u| ≥ 1}; X and X^N, started at z ∈ D, are the same process up to S.

**Lemma 2 (exit).** For |z| ≤ r₀, τ ≥ 0, γ ≥ 10: P_z(S ≤ τ) ≤ 2γ(1+τ)e^{−H(r₀)}.
*Proof.* Let w be radial on the closed disc, w(0) = 0, w′(r) = e^{−H(r)}r^{−1}∫₀^r ϱe^{H(ϱ)}dϱ. Then Lw = 1, w is increasing, and by Itô's formula w(1)P_z(S ≤ τ) ≤ E_zw(X_{τ∧S}) ≤ w(z)+τ ≤ w(r₀)+τ. *Upper bound:* w′(r) ≤ e^{H(0)−H(r₀)}r/2 for r ≤ r₀, so w(r₀) ≤ e^{H(0)−H(r₀)}/5. *Lower bound:* for r ≥ 1/√2 the inner integral is ≥ e^{H(0)}/4, and H(r) ≤ (γ/4)(1−r), since H(1) = 0 and −H′ = (γ/4)(2r−1/r) ≤ γ/4 on [1/√2,1]. So w(1) ≥ ¼e^{H(0)}∫_{1/√2}^1e^{−γ(1−r)/4}dr ≥ e^{H(0)}/(2γ) for γ ≥ 10. Hence P_z(S ≤ τ) ≤ 2γ(e^{−H(r₀)}/5+τe^{−H(0)}), and H(0) ≥ H(r₀). ∎

**Lemma 3.** For γ ≥ γ₁ (absolute), |z| ≤ r₀ and τ ≥ 1
 (K) ‖q_τ(z,·)−1/m‖² ≤ C₃e^{−H(0)}(e^{−4τ}+e^{−γ/300}).
*Proof.* Let first 1 ≤ τ ≤ γ. Let q^D_τ(z,·) be the density (always with respect to μ) of X_τ on {S > τ}, r_τ = q_τ(z,·)−q^D_τ(z,·) ≥ 0 that of X_τ on {S ≤ τ}, and r^N_τ = q^N_τ(z,·)−q^D_τ(z,·) ≥ 0 that of X^N_τ on {S ≤ τ}. Both have the integral P_z(S ≤ τ). By (1.2), as H(z) ≥ H(r₀), r_τ ≤ q_τ(z,·) ≤ C₀γe^{−H(r₀)}; so by Lemma 2 and (1.3)
 ‖r_τ‖² ≤ C₀γe^{−H(r₀)}·2γ(1+τ)e^{−H(r₀)} ≤ 2C₀γ²(1+γ)e^{−γ/200}e^{−H(0)}.
By Lemma 1(b) ‖r^N_τ‖² ≤ (e⁴/μ(D))·2γ(1+τ)e^{−H(r₀)} ≤ C₄γ(1+γ)e^{−γ/200}e^{−H(0)}. Now
 q_τ(z,·)−1/m = [q^N_τ(z,·)−1/μ(D)]1_D+[r_τ−r^N_τ1_D]+[(1/μ(D)−1/m)1_D−(1/m)1_{ℝ²∖D}].
With κ = μ(ℝ²∖D) = 8π/(γ−8) the square of the norm of the last bracket is κ²/(m²μ(D))+κ/m² = κ/(mμ(D)) ≤ (4/π²)κe^{−2H(0)}. Add the three parts, with Lemma 1(c) for the first one; for large γ this is (K) for 1 ≤ τ ≤ γ, with ½C₃ in place of C₃. For τ > γ: q_τ(z,·)−1/m = P_{τ−γ}(q_γ(z,·)−1/m). So the left side is at most its value at τ = γ, which is at most ½C₃e^{−H(0)}(e^{−4γ}+e^{−γ/300}) ≤ C₃e^{−H(0)}e^{−γ/300}. ∎

## 4. The time to reach the disc |x| ≤ r₀

T = inf{u ≥ 0 : |X_u| ≤ r₀}, ν = 3γ/40.

**Lemma 4.** For |y| > r₀ and u > 0: P_y(T > u) ≤ min{1,(e|y|²/(4νu))^ν}.
*Proof.* For r ≥ r₀: −rH′ = (γ/4)(2r²−1) ≥ (γ/4)(3/5) if r < 1, and −rH′ = γ/4 if r ≥ 1; so rH′(r) ≤ −3γ/20 = −2ν. Let G(a) = Γ(ν)^{−1}∫₀^a g^{ν−1}e^{−g}dg and Ψ(y,u) = G(|y|²/(4u)). With a = r²/(4u), G″ = G′((ν−1)/a−1):
 LΨ = (a/u)G″(a)+(G′(a)/u)(1+rH′/2) ≤ (G′(a)/u)(ν−1−a+1−ν) = −(a/u)G′(a) = ∂_uΨ on {|y| > r₀}.
So for fixed u₀ the bounded process Ψ(X_{u∧T},u₀−u∧T), 0 ≤ u < u₀, is a supermartingale. For u → u₀ it tends to 1 on {T > u₀}, because |X_u| ≥ r₀ there. Hence P_y(T > u₀) ≤ Ψ(y,u₀) ≤ a^ν/Γ(ν+1) ≤ (ea/ν)^ν, a = |y|²/(4u₀). ∎

## 5. Proof of the theorem for σ > 1/γ

c = 1/100 (a smaller c makes (1) weaker), C₁ ≥ 2 absolute, chosen in 5.2; t₁ = C₁(1+log σ^{−1}), s = t−t₁ > 0, 𝒮 = (γs/100)^{−(γ−8)/8}F². Put R = max{1,(γs)^{1/2}}, f_far = f₀1_{|x|>R}, f_near = f₀1_{|x|≤R}, and write ḡ = m^{−1}∫g dμ. We show
 (5.1) Z(t)^{1/2} ≤ ¼(Z^σ)^{1/2}+¼𝒮^{1/2}; this gives (1).

**5.1. Far part.** ‖P_tf_far−f̄_far‖² ≤ ‖f_far‖² ≤ F²μ(|x|>R) = F²(8π/(γ−8))(R²)^{−(γ−8)/8} ≤ (8π/(γ−8))(γs)^{−(γ−8)/8}F², as R² ≥ γs.

**5.2. Near part, paths with T ≤ s+1.** By the symmetry of q_t and the strong Markov property at T, for a.e. x
 P_tf_near(x) = ∫f_near(y)q_t(y,x)dμ(y) = ∫f_near(y)E_y[1_{T≤s+1}q_{t−T}(X_T,x)+1_{T>s+1}q_{t₁−1}(X_{s+1},x)]dμ(y).
(For |y| ≤ r₀ we have T = 0, X_T = y; otherwise |X_T| = r₀.) Let 𝒜(x) = ∫f_near(y)E_y[1_{T≤s+1}(q_{t−T}(X_T,x)−1/m)]dμ(y). Here t−T ≥ t₁−1 ≥ 1 and |X_T| ≤ r₀. By Minkowski's inequality and (K)
 ‖𝒜‖² ≤ M²C₃e^{−H(0)}(e^{4−4t₁}+e^{−γ/300}).
As e^{−4t₁} ≤ e^{−4C₁}σ^{4C₁} ≤ e^{−4C₁}σ, we can choose C₁ such that C₃e^{4−4t₁} ≤ σ/32; and C₃e^{−γ/300} ≤ 1/(32γ) < σ/32 for large γ. *This is the only place where σ > 1/γ is used.* So ‖𝒜‖ ≤ ¼(σe^{−H(0)})^{1/2}M = ¼(Z^σ)^{1/2}.

**5.3. Near part, paths with T > s+1.** Let Q_ug(y) = E_y[g(X_u);T > u], the semigroup of X killed in {|x| ≤ r₀}; it is symmetric in L²(μ). Put b = Q_{s+1}f_near. The second part of P_tf_near(x) is ∫f_near·Q_{s+1}[q_{t₁−1}(·,x)]dμ = ∫b(z)q_{t₁−1}(z,x)dμ(z) = P_{t₁−1}b(x), and ∫b dμ = ∫f_near·Q_{s+1}1 dμ = ∫f_near(y)P_y(T>s+1)dμ(y). Therefore
 P_tf_near−f̄_near = 𝒜+P_{t₁−1}b−b̄, ‖P_{t₁−1}b−b̄‖ ≤ ‖b‖.
Moreover b = 0 on {|y| ≤ r₀} and |b(y)| ≤ F·P_y(T > s+1) for all other y. So ‖b‖² ≤ F²(I+II+III), the integrals of P_y(T>s+1)²dμ(y) over |y| > R, 1 < |y| ≤ R, r₀ < |y| ≤ 1.
- I ≤ μ(|y|>R) ≤ (8π/(γ−8))(γs)^{−(γ−8)/8}, as in 5.1.
- II (only if γs > 1, R² = γs). By Lemma 4 with u = s, e/(4νs) = 10e/(3γs), 2ν = 3γ/20 and 4ν−γ/4 = γ/20:
 II ≤ 2π(10e/(3γs))^{3γ/20}∫_1^Rϱ^{γ/20+1}dϱ ≤ 2π(10e/3)^{3γ/20}(γs)^{−3γ/20}(γs)^{γ/40+1} = 2π(10e/3)^{3γ/20}(γs)^{−(γ−8)/8},
 because −3γ/20+γ/40+1 = −γ/8+1.
- III: μ has here a density ≤ e^{H(r₀)}. By Lemma 4 with u = s+1, |y| ≤ 1, and since γ(s+1) ≥ 1 and 3γ/20 ≥ (γ−8)/8:
 III ≤ πe^{H(r₀)}(10e/3)^{3γ/20}(γ(s+1))^{−3γ/20} ≤ πe^{H(r₀)}(10e/3)^{3γ/20}(γs)^{−(γ−8)/8}.
Now (10e/3)^{3/20} = e^{0.3306}, H(r₀) ≤ 0.0222γ. So for γ ≥ 16
 I+II+III ≤ 4πe^{0.353γ}(γs)^{−(γ−8)/8}, while 𝒮 = 100^{(γ−8)/8}(γs)^{−(γ−8)/8}F² ≥ (1/100)e^{0.575γ}(γs)^{−(γ−8)/8}F².
Hence ‖b‖² ≤ 400πe^{−0.222γ}𝒮 ≤ 𝒮/64 for large γ; also the square of the norm in 5.1 is ≤ 𝒮/64. So
 Z(t)^{1/2} = ‖P_tf₀−f̄‖ ≤ ‖𝒜‖+‖b‖+‖f_far‖ ≤ ¼(Z^σ)^{1/2}+⅛𝒮^{1/2}+⅛𝒮^{1/2}. This is (5.1). ∎

The constants of the theorem: C = max{C₁,2C_*}, c = min{1/100,c_*}; γ₀ is the maximum of the threshold of Theorem 6.2 (the source takes γ large and gives no number), of γ₁ in Lemma 3, and of the thresholds for "large γ" in 5.2 and 5.3.

## 6. Remarks

1. **Consequences in the source.** *Theorem 6.4* is Theorem 6.2 for f = ρe^{−H} ("Applying Theorem 6.2 to f = ρe^{−H}, we get an analog of (6.15)"); so it holds with t₁ = C(1+log σ^{−1}), and so does the time t₂ = t₁+Cγ^{−1}(…)^{16/(γ−8)} there. *Theorem 6.7* (L¹ control, t₃ = C(t₁+γ^{−1}(‖ρ₀e^{−H}‖_∞/(σ‖ρ₀‖₁))^{8/(γ−8)})): I read its proof. t₁ enters only through (6.15) and (6.16) at the time t₃/3, for ρ, for the dual solution f and for ζ₁; besides it uses Proposition 6.5, Lemmas 6.6 and 6.8 and the decrease of L¹ norms, in which t₁ and log γ do not occur. So it holds with the new t₁, that is, with the delay C(1+log σ^{−1}). The bound ‖ρ(·,t)‖_∞ ≤ Cγ‖ρ₀‖₁ (Theorem 3.1) is used in Section 6 only for (6.8), (6.9), that is, in the proof of Theorem 6.2; it is not used in the proofs of 6.4 and 6.7. Section 8 of the source uses Theorem 6.7 through t₃ (its (6.20)); what follows there for the half-time I did not check.
2. **Why the false bound is not needed.** ‖ρ(·,t)‖_∞ ≤ C‖ρ₀‖₁ (t ≥ 1) fails for data that come from outside and arrive at the same time. Here the smoothing is used only after the arrival, for starting points |z| ≤ r₀; there (K) holds without γ. The factor γ of (1.2) appears only together with the exit probability, where e^{−γ/200} absorbs it.
3. **What is used:** [KNRY], Theorem 3.1 and (only for σ ≤ 1/γ) Theorem 6.2; existence and uniqueness for (reflected) stochastic equations with Lipschitz drift in a convex domain (Tanaka 1979), Girsanov, the strong Markov property, the Payne–Weinberger inequality for log-concave weights (or the bracket in Lemma 1(c)).
4. **Points to attack.** (i) Lemma 1(a): coupling with reflection. (ii) Lemma 3: q_τ(z,x) is estimated at the *starting* point z. (iii) The choice of r₀: Lemma 3 needs 2H(r₀) > H(0), and III needs 2ν = (γ/4)(2r₀²−1) ≥ (γ−8)/8, for which r₀² ≥ 3/4 is enough; both hold for r₀² = 4/5. (In II the exponent is −(γ−8)/8 for every ν > γ/16.) (iv) 5.3, II: exponents. (v) 5.3: |b| ≤ F·P_y(T>s+1) also for |y| > R.
5. *Numbers checked by a program:* (1.3); w(r₀)e^{H(r₀)−H(0)} ≤ 0.02 and γe^{−H(0)}w(1) between 1.07 and 1.43 for γ = 200, 1000, 3000 (needed: ≤ 0.2 and ≥ 0.5); the rates −0.245 (II) and −0.223 (III).
