Curated by Paata Ivanisvili

# Hostile audit A3: constant projections, and constant maximal sections outside a set of small measure, in every dimension (N110)

**Object:** `constructor_A3.md`, md5 afbfba82b80d17f11e43f0edf3699b66 (105 lines); statements `blind_statements_A3.md`, md5 fadb015d61549e5ea2d67001f5ef7c96 (the same statements). Used as verified: `constructor_A2.md` (md5 4e6fb612d4a3fa2815ff8188c901de4b, unchanged) and `supplement_A2.md`; their audit is `audit_hostile_A2.md`. Tuesday 22 December 2026, PT: start 12:07, first version 12:24, FINAL 12:37. Of the `blind_*` files I opened only the statements. My programs and outputs: `code_audit_A3/`.

Notation as in the reports: M_K(u) largest section, P_K(u) projection, κ = κ_{d−1}, γ = ½|S^{d−2}|, S = √(1−⟨u,e⟩²), q = 1/(1−S²), θ = S d/dS, ρ_d(t) = c_d(1−t²)^{(d−4)/2}, 𝒜_d the average with this density, W = g − 𝒜_dg.

## 1. Verdicts

| Claim | Validity | Novelty, as far as I can tell |
|---|---|---|
| Proposition 10 (Theorem 2 of the second report for finitely many intervals, all d ≥ 3) | **VALID** | new, technical |
| Lemma 11 (d ≥ 7: solution of Var g(St) = 1/(1−S²) on finitely many intervals that fill [S₀,S₁] up to a small length) | **VALID** | new, technical |
| Theorem 4 (d ≥ 3: smooth bodies of revolution, not balls, near the ball, P_K ≡ κ, M_K = c₁ outside a set of measure < δ, for every c₁ in an interval (κ−δ′,κ)) | **VALID** | new for d ≥ 7 |
| Theorem 5 (sections and projections of every dimension k, 2 ≤ k < n, in ℝⁿ) | **VALID** | new for k ≥ 6; elementary corollary of Theorem 4 |
| Text for the sheet (Section 6 of the report) | needs changes (R1, R2) | – |

I found no gap. No fix concerns a statement or a step of a proof, except one missing half-sentence (R3). **N110 stays PARTIAL; the bodies are bodies of revolution, so this is not a step towards a counterexample.**

**A stronger statement with a shorter proof (Section 6; mine, one reader so far).** For every d ≥ 7 (in fact for every d ≥ 4) the quadratic term in the second-order equation has a *positive kernel*. So the solution with W > 0 on all of (0,1) exists in every dimension. Hence Theorem 1 of the second report holds for all d ≥ 3, with the good directions {a₀ ≤ |⟨u,e⟩| ≤ a₁}, and its Theorem 3 for all 2 ≤ k < n. This contains Theorems 4 and 5 and makes Section 3 of the report unnecessary. I recommend a second reader for Section 6 before the record is made.

## 2. Required fixes (all minor)

- **R1 (wording).** "On almost all directions" (title) means "outside a set of positive, arbitrarily small measure". On the sheet use the longer form (as R2 of `audit_hostile_A2.md`).
- **R2 (sheet).** The proposed sentence refers to a text of the second report that was replaced by the accepted text in `audit_hostile_A2.md`, Section 7. See Section 7 below.
- **R3 (Lemma 11, Step 1).** The bound |Γ| ≤ C(Y+h^{1/2}) uses a bound for |g⁰| that does not depend on h. So say: "as long as Y ≤ 1 *and |Γ[g⁰]| ≤ ½*". Since the conclusion is |Γ| ≤ C′h^{1/2}, the usual continuity argument closes. (In Step 2 the condition Δ ≤ 1 does this.)
- **R4 (Section 1 and introduction).** "For d ≥ 7 we do not know this" (a solution for which W has no zero) is outdated if Section 6 is confirmed.

## 3. The points named in the task

1. **Density and variance equation for d ≥ 7.** θ𝒜_{d−2i}g = r_i(𝒜_{d−2i−2}g − 𝒜_{d−2i}g), r_i = d−3−2i, reduces everything to 𝒜₃ or 𝒜₄. I checked (3.1), the form (3.2) of 𝒫, both definitions of Γ, the identity ℬ_dVar g = W² − Γ and the second formula for Γ in (c) in exact rational arithmetic for d = 7,…,16 (`algebra_check.py`). For g with jumps, (3.3) follows by approximation: the averages converge locally uniformly, also 𝒜₃, whose density is integrable, and Γ is bounded by CM²; for odd d the bracket is O(M²|log τ|), which is integrable against 𝔨′. Correct.
2. **Changes of sign (Lemma 11).** *Step 1.* The choice of Q⁰ is right: on (0,σ] it is defined by g⁰, and to the right it contains the correction ℬ_d[ζe_σ], so that 𝒜_dQ⁰ = q on [S₀,S₁′] although the past is not a solution. The bounds O(h^{1/2}) hold for 𝒜₃ (last intervals near t = 1), O(h/S) for the other averages; ∫min(|log τ|,Y²)𝔨′dτ ≤ CY; the weakly singular Gronwall inequality has constants that do not depend on h. *Step 2.* The order h, then κ′, then κ is respected; the number n of jumps is fixed before κ′. For odd d the claim Q_j − Q⁰ = o(1) needs Θ = o(1) uniformly on the left and o(1) in C¹ near the point; both are proved. The identity Q⁰ = ℬ_dq⁰ to the right of σ holds although Q⁰ has jumps on (0,σ), because Q⁰ is smooth near the point (approximate Q⁰ by smooth functions that are equal to it there). V_d(g) = q_j follows from the injectivity of ℬ_d. Correct.
3. **"Transversality" on finitely many intervals (Proposition 10).** The equation is solved from left to right, one interval after the other. The right side f − ℒ_εE^{(j−1)} is bounded uniformly in ε, because ℒ_ε is an average of ∂_ε𝒥_ε; this is the point where a division by ε could hurt, and it does not. E_j starts in the neighbourhood of I_j where |W₀| ≥ c, so the lag has a fixed direction there; between the intervals nothing has to be solved. E_j does not change the equation on earlier intervals, since y(±ε;x) ≤ S_i⁺+δ₀ < S_j⁻−2δ₀. For W₀ < 0 the roles of ±ε are exchanged. A composition of finitely many tame maps with constants uniform in ε is tame with uniform constants; ‖f‖_r instead of ‖f‖₀ is allowed in the supplement ((3) there has ‖f‖_{2ℓ}), and the supplement never smooths on Ω, so Ω may be a finite union of intervals. Correct.
4. **Order of the quantifiers.** S₀, S₁, δ₁, then g₀ and the I_j, then 𝒟: they depend on d and δ only. Then the neighbourhood 𝒲 determines ε₀, that is, δ′; and every c₁ ∈ (κ−δ′,κ) corresponds to one ε = (2(κ−c₁)/|S^{d−2}|)^{1/2} < ε₀. So 𝒟 is chosen before c₁ (and even before 𝒲). Correct.
5. **Smoothness at the axis and at the equator.** The support function is H(⟨v,e⟩) with H ∈ C^∞[−1,1], so it is smooth on the sphere, also at ±e; w = 0 near y = 0, so H is smooth across the equator. p_H, q_H → 1. Correct.
6. **From hyperplanes to k-dimensional subspaces.** d = k+1; |⟨u,e⟩| = sin∠(e,H) and √(1−⟨u,e⟩²) = cos∠(e,H); cos²∠(e,H) has a Beta distribution with parameters k/2, (n−k)/2, so its law is absolutely continuous for all 2 ≤ k < n, and a set of small length in (0,1) has small probability. The proof of Theorem 3 of the second report applies to every H. Correct.
7. **Example with d = 7:** Section 5.

## 4. Other steps

| Step | What I checked | Result |
|---|---|---|
| 𝒜_dℬ_dh = h for h vanishing near 0 | from ℬ_d𝒜_d = id and injectivity | correct |
| (c), continuation | contraction in the supremum norm; ∫min(abs log τ, √η)𝔨′dτ = O(η^{1/4}); jumps of s do not matter | correct |
| (c), smoothness | x_i, i < β, gain 3/2 derivatives, ℬ loses ½; the last term is a finite superposition of x_β; contributions of distant jumps are smooth | correct |
| (3.6) | ℬ_d[ζe_σ] = 0 up to 3σ/2; q⁰ = q−(1−ζ)e_σ | correct |
| (3.7) and the inequality for Δ | bilinearity of the difference of Γ, dyadic decomposition, kernel (S−z)^{−3/4} | correct |
| Theorem 4 for d ≤ 6 | Theorem 1 of the second report | correct |
| Theorem 4, measure | the image of the surface measure under S has the density const·S^{d−2}(1−S²)^{−1/2} | correct |
| K is not a ball | M_K ≠ P_K on 𝒟 | correct |

## 5. Numerical evidence (no proof uses it)

* `step1_d7.py`: Step 1 of Lemma 11 for d = 7, exactly as in the text (S₀ = 0.4, S₁′ = 0.9, σ = 0.2, h = σ/N). For N = 4, 8, 16, 32: sup|𝒜₃g⁰| = 4.2, 3.1, 2.3, 1.6 (the predicted rate h^{1/2}); sup|Γ| = 1.3, 0.22, 0.036, 0.006; sup|Q⁰−a²| = 1.7, 0.43, 0.11, 0.025; min W² = 0.34, 1.30, 1.28, 1.27. The claim 𝒱₇(g⁰) = q on [0.4,0.9] holds up to 3·10^{−5} (discretization).
* `example_d7.py` (output `example_d7.txt`): d = 7, g constant on [0,0.1], W > 0 on [0.32,0.45], W < 0 on [0.53,0.62], W > 0 on [0.70,0.78]; the variance equation holds there up to 3·10^{−7}. For the bodies K_{ε,w₀} let r = (κ₆−M_K)/(γε²) − 1:

| ε | max abs r on the three intervals, before the correction | after two Newton steps, at 15 other S | max abs(w−w₀) | 12th singular value of the derivative |
|---|---|---|---|---|
| 0.002 | 6.7·10^{−5} | 1.6·10^{−7} | 3.0·10^{−2} | 2.43·10^{−3} |
| 0.001 | 1.7·10^{−5} | 5.6·10^{−8} | 7.0·10^{−3} | 2.45·10^{−3} |
| 0.0005 | 4.2·10^{−6} | 4.3·10^{−8} | 1.7·10^{−3} | 2.46·10^{−3} |

  So r and the correction are O(ε²), and the right inverse does not deteriorate as ε → 0. P_K, computed from the area measure, is constant up to 6·10^{−15}; min q_H = 0.50, 0.75, 0.87; no other translate gives a larger section (scan of |τ−τ_K| ≤ 0.03; there the sixth root of the volume is concave, as the Brunn–Minkowski theorem says).
* The same program with the argument `one` (output `example_d7_one.txt`): **one** interval [0.30,0.80] with W > 0 (W²/ℬ₇q ≥ 1.14), as Section 6 predicts; r goes from 5·10^{−6} to 3·10^{−8} for ε = 0.001, and the 12th singular value is 4.8, 5.0, 5.1·10^{−3} for ε = 0.004, 0.002, 0.001.

## 6. A stronger version: W > 0 in every dimension (mine; needs a second reader)

> **Theorem A.** Let d ≥ 3, e ∈ S^{d−1}, 0 < a₀ < a₁ < 1, and let 𝒲 be a neighbourhood of 1 in C^∞(S^{d−1}). For every c₁ < κ_{d−1} close enough to κ_{d−1} there is a convex body of revolution K ⊂ ℝ^d with the axis ℝe and C^∞ boundary of positive curvature, not a ball, with h_K ∈ 𝒲, P_K = κ_{d−1} on S^{d−1} and M_K(u) = c₁ whenever a₀ ≤ |⟨u,e⟩| ≤ a₁. Consequently Theorem 3 of the second report holds for all 2 ≤ k < n.

For d ≤ 6 this is the second report. By its Theorem 2 it is enough to find, for d ≥ 7 and 0 < S₀ < S₁ < 1, a function g₀ ∈ C^∞[0,1], constant near 0, with Var g₀(St) = q(S) and W₀ > 0 on [S₀,S₁].

**Notation.** ρ = ρ_d as an even function on [−1,1]; ρ′ ≤ 0 on [0,1]; P(α) = ∫₀^αρ; p_α = 1−α². For α, β ∈ [0,1] and u = αβ+√(p_αp_β)cos ψ let F(α,β) = π^{−1}∫₀^πρ(u)dψ, H(α,β) = π^{−1}∫₀^π(−ρ′(u))sin²ψ dψ, r(α,β) = F+(β/α)p_αH. For a function g let G = θg, x = 𝒜_dg.

> **Lemma K.** Let d ≥ 7. (i) H ≥ 0, and 0 ≤ F ≤ r ≤ C_d on (0,1)². (ii) If g is smooth on (0,b] and constant near 0, then for S ≤ b
> ½θℬ_dVar g(St) = W(S)G(S) − R(S),  R(S) = ∫₀¹∫₀¹G(Sα)G(Sβ)r(α,β)dαdβ,  W(S) = ∫₀¹G(Sα)P(α)dα/α.
> (iii) If G ≥ 0 on (0,S], then W ≥ 𝒜₄G and 0 ≤ R ≤ C_dW·𝒜₄G at S, where 𝒜₄G(S) = ∫₀¹G(Sα)dα.

*Proof of (i).* Let Δ_s = 1−α²−β²−s²+2αβs = p_αp_β−(s−αβ)². With s = u(ψ): F = π^{−1}∫_{−1}^1ρ(s)(Δ_s)_+^{−1/2}ds. Integrating by parts in ψ, and using (αβ−s)Δ_s^{−1/2} = d√Δ_s/ds,

 p_αp_βH = π^{−1}∫_{−1}^1ρ(s)(αβ−s)(Δ_s)_+^{−1/2}ds = π^{−1}∫₀¹(−ρ′(s))[√(Δ_s)_+ − √(Δ_{−s})_+]ds ≥ 0,  (6.1)

because Δ_s − Δ_{−s} = 4αβs ≥ 0. *Upper bound.* F ≤ max ρ. Let η = −ρ′ (odd, bounded, |η′| ≤ C(1−u²)^{−1/2}), a = αβ, b = √(p_αp_β)|cos ψ|; a+b ≤ 1. The arguments ψ and π−ψ together give η(b+a)−η(b−a). If a ≥ ¼, then H ≤ max η ≤ Ca. Let a < ¼. If √(p_αp_β) ≤ ½, then a+b ≤ ¾ and H ≤ Ca. If √(p_αp_β) > ½, then 1−(a+b) ≥ ½(1−|cos ψ|) ≥ ¼sin²ψ, so |η(b+a)−η(b−a)| ≤ Ca/sin ψ, and again H ≤ Ca. So (β/α)p_αH ≤ Cβ². ∎

*Proof of (ii).* **Step 1.** For y ∈ ℝ^{d−1} and even f, 𝒜_df(|y|) is the mean of f(⟨y,ω⟩) over ω ∈ S^{d−2}. So 𝒜_d[cos(s·)](|y|)·𝒜_d[cos(t·)](|y|) = 𝔼e^{i⟨y,sω+tω′⟩} with independent ω, ω′. The law of sω+tω′ is invariant under rotations, |sω+tω′|² = s²+t²+2stu, and u = ⟨ω,ω′⟩ has the density ½ρ on [−1,1]. Hence the product is 𝒜_dk with k(S) = 𝔼cos(S|se₁+te₂|), where e₁, e₂ ∈ S² are unit vectors with ⟨e₁,e₂⟩ = u (the classical product formula for Bessel functions). For ζ uniform on S² the mean of cos(S⟨ζ,se₁+te₂⟩) is sin(S𝓁)/(S𝓁), 𝓁 = |se₁+te₂|, and (1+θ) maps this to cos(S𝓁). As the law of u is symmetric, the products of sines drop out, and k = (1+θ)𝔼cos(Ss⟨ζ,e₁⟩)cos(St⟨ζ,e₂⟩). If e₁, e₂ were independent and uniform, then α = ⟨ζ,e₁⟩ and β = ⟨ζ,e₂⟩ would be independent and uniform on [−1,1], with ⟨e₁,e₂⟩ = αβ+√(p_αp_β)cos ψ, ψ uniform; the law of u is taken into account by the factor ρ(⟨e₁,e₂⟩). So (|α|,|β|) has the density F on [0,1]². Therefore

 𝒜_df·𝒜_dh = 𝒜_d[(1+θ)T[f,h]],  T[f,h](S) = ∫₀¹∫₀¹f(Sα)h(Sβ)F(α,β)dαdβ,  (6.2)

for f = cos(s·), h = cos(t·); comparing coefficients of s^{2i}t^{2j}, for all even polynomials; by approximation of f, h together with θf, θh, for all smooth functions that are constant near 0. Also ∫₀¹F(α,β)dα = 1.

**Step 2.** By (6.2) ℬ_d[x²] = (1+θ)T[g,g], so ℬ_dVar g = g²−(1+θ)T[g,g]. As T is symmetric, ½θℬ_dVar g = gG−(1+θ)T[g,G].

**Step 3.** Let U(α,β) = ∫₀^αF(a,β)da. Then U(1,β) = 1, U(α,1) = P(α), because F(α,1) = ρ(α), and ∂_βU = p_αH. For the last formula: U = π^{−1}∫_{−1}^1ρ(s)arcsin((α−βs)/√(p_β(1−s²)))ds, with arcsin continued by ±π/2 (the other end point gives an odd function of s); the derivative of the arcsine in β is (αβ−s)p_β^{−1}Δ_s^{−1/2} if Δ_s > 0 and 0 otherwise; now use (6.1).

**Step 4.** Insert g(Sα) = g(S)−∫_α¹G(Sa)da/a into T[g,G]: T[g,G] = g·𝒜₄G−Θ, Θ(S) = ∬G(Sa)G(Sβ)N(a,β)dadβ, N = U/a. We have (1+θ)(g𝒜₄G) = gG+G𝒜₄G. In the variables y = Sa, z = Sβ one finds (1+θ)Θ = G(S)∫₀¹G(Sβ)[N(1,β)+N(β,1)]dβ − ∬G(Sa)G(Sβ)[∂_a(aN)+β∂_βN]dadβ. Here N(1,β) = 1, N(β,1) = P(β)/β, ∂_a(aN) = F and β∂_βN = (β/a)p_aH. Moreover W = ∫₀¹ρ(t)∫_t¹G(Sa)(da/a)dt = ∫₀¹G(Sa)P(a)da/a. So (1+θ)Θ = G𝒜₄G+GW−R, and ½θℬ_dVar g = gG−gG−G𝒜₄G+G𝒜₄G+GW−R. ∎

*Proof of (iii).* P is concave on [0,1] with P(0) = 0, P(1) = 1, so P(α) ≥ α and W ≥ 𝒜₄G. By (i) R ≤ C_d(𝒜₄G)². ∎

(For d = 4: F = 1, H = 0, R = (𝒜₄G)²; for d = 3 the corresponding formula is (6.4) of the second report.)

**The equation.** Let 𝒬 be smooth. For W > 0 the equation ½θℬ_dVar g = ½θ𝒬 is the Volterra equation

 G = (½θ𝒬+R[G])/W[G]  (6.3)

with bounded kernels: R(S) = S^{−2}∫₀^S∫₀^SG(y)G(z)r(y/S,z/S)dydz, W(S) = ∫₀^SG(z)P(z/S)dz/z. A bounded continuous solution on (0,b] with W(b) > 0 can be continued to the right in a unique way (contraction). *If G ≥ 0, G ≢ 0 on the past and θ𝒬 > 0, then the continuation is positive*, because the right side is positive (W > 0, R ≥ 0 on the past, and the part of G beyond b contributes little near b). *A priori bound:* let G ≥ 0 solve (6.3) on [b₀,b), with G ≢ 0 on (0,b₀], θ𝒬 bounded. Then W(S) ≥ ∫₀^{b₀}G(z)P(z/b)dz/z =: c > 0, and by (iii) G ≤ θ𝒬/(2c)+C_dS^{−1}∫₀^SG dz; so G is bounded on [b₀,b), hence W, R, G extend continuously to b, and the solution can be continued beyond b < 1. *Smoothness:* by the proof of (ii) R = ℬ_d[xv]−xG = ℬ_d[(x−c)v](S), c = x(S), v = 𝒜_dG. As in (3.2), ∏_{i<β}(1+θ/r_i)[(x−c)v] = (x−c)v_β+Π, v_i = 𝒜_{d−2i}G, with a quadratic form Π in v₀,…,v_{β−1}. So for odd d R = ℬΠ+∫₀¹(x(S)−x(Sτ))v_β(Sτ)𝔨′(τ)dτ, for even d R is a quadratic form in v₀,…,v_β; as in Section 6(b) of the second report R and W gain almost half a derivative, and G is smooth.

> **Lemma 7′.** Let d ≥ 7. The function g_* of Lemma 6 of the second report extends to a smooth function on (0,1) with Var g_*(St) = q, θg_* > 0 and W_* > 0.

*Proof.* The formula (ii) holds for g_* on (0,s₀): apply it to the functions g_ϱ of Lemma 8 there and let ϱ → 0 (the estimates are in the next proof). So G_* = θg_* > 0 solves (6.3) with 𝒬 = q₂ = ℬ_dq = ΣS^{2n}/μ_{2n}, θq₂ > 0. By the remarks above it extends to (0,1) as a positive smooth solution, with W_* > 0. Then θ(ℬ_dVar g_*−q₂) = 0 on (0,1) and Var g_* = q near 0; so ℬ_d(Var g_*−q) = 0, and Var g_* = q by injectivity. ∎

> **Lemma 8′.** Let d ≥ 7, 0 < S₀ < S₁ < 1. There is g₀ ∈ C^∞[0,1], constant near 0, with Var g₀(St) = q(S) and W₀ > 0 on [S₀,S₁].

*Proof.* Let S₁ < S₁′ < 1, and let σ, ζ, G_ϱ = χ₀(z/ϱ)G_*, g_ϱ, q_ϱ = (1−ζ)Var g_ϱ+ζq, Q_ϱ = ℬ_dq_ϱ be as in Lemma 8 of the second report. For 4ϱ ≤ S ≤ S₁′ the function Var g_ϱ−q and its θ-derivatives are O((ϱ/S)|log ϱ|), since g_ϱ−g_* is constant for z ≥ 2ϱ and the density is smooth at t = 0; for S ≤ 4ϱ they are O(1), since |g_ϱ(St)−g_ϱ(S)| ≤ C|log t| and the functions θ^jg_ϱ, j ≥ 1, are bounded. So θQ_ϱ → θq₂ > 0 uniformly on [σ,S₁′] (for odd d by (6.2) of the second report and 𝔨(τ) ≤ τ²(1−τ²)^{−1/2}). Fix ϱ with θQ_ϱ > 0 on [σ,S₁′]. On (0,3σ/2] we have q_ϱ = Var g_ϱ, so by (ii) G_ϱ ≥ 0 solves (6.3) with 𝒬 = Q_ϱ. Continue it to a solution G ≥ 0 on (0,S₁′]; it exists by the a priori bound, it is smooth, and W > 0 on [σ,S₁′]. For g = ∫G dz/z we have θ(ℬ_dVar g−Q_ϱ) = 0 to the right of σ and Var g = q_ϱ on (0,3σ/2]; so Var g = q_ϱ on (0,S₁′], and this is q on [S₀,S₁′]. Let g₀ be a smooth function with g₀ = g on [0,S₁]. ∎

**Checks of Section 6.** `positive_kernel.py`: for even d = 6,…,20 the symmetrized kernel r agrees at random points, up to rounding errors, with the polynomial that one gets from the algebra (3.1) with exact coefficients; for d = 5,…,13 all moments ∬α^aβ^br agree with ½[(1/a+1/b)μ_aμ_b/μ_{a+b}−μ_a/a−μ_b/b], μ_a = 𝔼t^a, up to 10^{−11} (d = 5: 4·10^{−8}); this is the identity (ii) for powers. (6.1) and the bounds in (i) were tested as well. `global_solution.py`: (ii) holds for the power series of g_* with an error 10^{−12}–10^{−16} (d = 6,…,14); the solution of (6.3) for d = 7, 8, 9, 11, 14, 20 on (0,0.9] has G ≥ 0.91, W²/ℬ_dq ≥ 1.005, and its variance is 1/(1−S²) up to an error that decreases by the factor 4 when the step is halved. `example_d7_one.txt`: bodies in ℝ⁷ (Section 5).

## 7. Accepted text for the sheet

**If Section 6 is confirmed by a second reader (recommended):** the accepted text of `audit_hostile_A2.md`, Section 7, with these changes: "3 ≤ d ≤ 6" becomes "d ≥ 3" (head and item (iv)); "2 ≤ k ≤ 5, the same holds in ℝⁿ for every n > k" becomes "2 ≤ k ≤ n−1, the same holds in ℝⁿ"; the sentence "For hyperplane sections in ℝ^d, d ≥ 7, we have no such result" and the corresponding open point are deleted; in the idea of the proof the sentence "For d = 3 it can be written as …, for d = 4, 5, 6 as …" becomes

```latex
It can be written as $W(S)\,Sg'(S)=(\text{a sum of terms that are positive as long as }g'>0)$: after inversion of the average, the quadratic term is an integral of $g'(S\alpha)g'(S\beta)$ against a positive kernel (for $d\ge4$ by the
product formula for Bessel functions); so there is a solution with $W>0$ for $0<S<1$,
```

**If only this report is recorded:** keep item (iv) for 3 ≤ d ≤ 6 and replace the sentence on d ≥ 7 by

```latex
For $d\ge7$ we have the same with a less explicit set of directions: for every $\delta>0$ there are a closed set $\mathcal D\subset S^{d-1}$, invariant under the rotations about $\R e$, whose complement has measure less than $\delta$, and, for every
$c_1<c_2$ close enough to $c_2$, a body of revolution $K$ as above with $P_K\equiv c_2$ on $S^{d-1}$ and $M_K=c_1$ on $\mathcal D$. Hence for all $2\le k\le n-1$ there are bodies in $\R^n$, not balls, all of whose projections on $k$-dimensional subspaces $H$
have the volume $c_2$, while the largest section parallel to $H$ has the volume $c_1<c_2$ for all $H$ outside a set of arbitrarily small measure in the Grassmannian.
```

## 8. Novelty, files read, limits

*Novelty.* The searches for the second report (this morning) and two more searches at 12:32 PT found nothing on the two conditions on a part of the sphere, in any dimension. Nearest: Nazarov, Ryabogin and Zvavitch 2013, 2014 (M_K constant, all d ≥ 3; P_K not constant) and Haddad and Ryabogin, arXiv:2605.00299. The product formula used in Section 6 is classical (for instance arXiv:1202.5165, (1.1)); I found the formula of Lemma K nowhere.

*Read completely:* `constructor_A3.md`, `blind_statements_A3.md`, `constructor_A2.md`, `supplement_A2.md`, `audit_hostile_A2.md`, `AUDIT.md`. *Not opened:* `blind_hints_*`, `blind_reconstruction_*`, sketches. *Not repeated:* the audit of the second report; its Theorem 2 and Lemmas 3, 4, 6 are used as verified. The numerical examples are not interval arithmetic.
