Curated by Paata Ivanisvili

# N213, heat smoothing: Gauss statements 1-3 and Line V statements S1-S5, blind reconstruction

Started: 30 December 2026, 11:57 PT. Read: blind_inputs/n213_GAUSS_blind_statements.md (md5 e8a3a4dafbf18e9f3f1565d9677c8fd0), blind_inputs/n213_V_blind_statements.md (md5 93c3fb5d0be5407afb008a991acb0834), briefs/CHECK_BRIEF.md. (From an earlier task of the same day I knew the statement files N, N2 and the sheet N213; they are not used here.)

| statement | verdict | level | section |
|---|---|---|---|
| Gauss, Statement 1 (constant 2d/p, complex functions) | PROVED (uses Statement 2) | 1 | G1-G3 |
| Gauss, Statement 2 (log-convexity of N*_sigma) | PROVED | 1 | G4 |
| Gauss, Statement 3 (Hilbert space values) | PROVED (from Statement 1) | 1 | G3 |
| V, S1 (four-point inequality, equality case) | PROVED; equality iff g(x)g(xij) = g(xi)g(xj) | 1 | V1 |
| V, S2 (flip generators) | PROVED | 1 | V2 |
| V, S3 (log-convexity of norms and of Theta_r) | PROVED (both forms) | 1 | V3 |
| V, S4 (scalar maximizers give the heat smoothing bound) | PROVED (both inequalities) | 1 | V4 |
| V, S5 (failure of log-convexity for signed phi) | PROVED (from the theorem that may be used) | 1 | V5 |

# Part G. Gauss space

Notation. r = p′ in (1,2), 1/p+1/r = 1, b = 1−r/2 in (0,1/2). κ = e^{2σ} > 1, so 1+2τ = κ, 2(1+τ) = κ+1, 2τ = κ−1. ∂_j, ∂̄_j = derivatives in z_j, z̄_j on ℂⁿ, λ = Lebesgue measure, B_R = {|z| < R}. Z = X+W, where X is standard Gaussian in ℝⁿ and W = √τ(X′+iY) is independent of X (X′, Y standard Gaussian); Z has the law ν_σ. W is rotation invariant in each coordinate, E|W_j|² = 2τ = κ−1. A_σ = entire functions K with ‖K‖_σ := (∫|K|^r dν_σ)^{1/r} < ∞. Λ(K) = ∫fK dγ.

Plan. (1) A contraction lemma: e^{−tN} : L^r(γ) → A_{σ(t)} with e^{2σ(t)} = 1+(2/p)(e^{2t}−1). (2) So ‖e^{−tN}f‖_p ≤ N*_{σ(t)}(f). (3) log N*_σ(f) is convex (Statement 2), ≤ log‖f‖_p, and ≤ C−dσ for large σ; so N*_σ(f) ≤ e^{−dσ}‖f‖_p. (4) Statement 3 by averaging over Gaussian functionals. Statement 2 is proved with ∂̄-methods (Section G4).

## G1. Elementary facts on A_σ

(G1.1) *Density.* dν_σ = e^{−φ_σ}dλ with φ_σ(z) = Σ_j [x_j²/(κ+1) + y_j²/(κ−1)] + (n/2)log(κ²−1) + n log π.

(G1.2) *Pointwise bound.* Let J ⊂ (0,∞) be compact, 2 ≤ R ≤ ∞, σ in J, K holomorphic in B_R, |z| ≤ R/2. The mean value inequality for |K|^r on the ball B(z,1) ⊂ B_R gives |K(z)|^r ≤ C_J sup_{B(z,1)}e^{φ_σ} ∫_{B_R}|K|^r dν_σ. For real x, |x| ≤ R/2, this is |K(x)| ≤ C_J exp((|x|+1)²/(r(κ+1))) (∫_{B_R}|K|^rdν_σ)^{1/r}. As r > 1 and κ+1 > 2, we get |K(x)|e^{−|x|²/2} ≤ C_J′e^{−c_J|x|²}(∫_{B_R}|K|^rdν_σ)^{1/r} with c_J > 0. So Λ(K) and ∫KH_α dγ converge absolutely for K in A_σ, and N*_σ(f) < ∞. N*_σ(f) > 0 for f ≠ 0 (take for K the polynomial with K = f̄ on ℝⁿ).

(G1.3) *Mean values.* For K in A_σ: E|K(X)|^r ≤ E|K(X+W)|^r = ‖K‖_σ^r, because |K|^r is plurisubharmonic and W is rotation invariant. So |Λ(K)| ≤ ‖f‖_p‖K‖_{L^r(γ)} ≤ ‖f‖_p‖K‖_σ, that is
  N*_σ(f) ≤ ‖f‖_{L^p(γ)} for all σ > 0.

(G1.4) *Decay.* For K in A_σ and x in ℝⁿ with E|K(x+W)|(1+|W^α|) < ∞ (almost all x) the expansion of K at x on the tori |W_j| = ρ_j gives E K(x+W)W̄^α = (∂^αK(x)/α!) E|W^α|² = (2τ)^{|α|}∂^αK(x). Integration by parts (∫KH_αdγ = ∫∂^αK dγ; derivatives of K have bounds as in (G1.2) by Cauchy's formula) and Hoelder's inequality give
  |∫KH_α dγ| = (2τ)^{−|α|}|E K(X+W)W̄^α| ≤ (2τ)^{−|α|}‖K‖_σ‖W^α‖_{L^p} = c_{α,p}(2τ)^{−|α|/2}‖K‖_σ.
So if f is a combination of H_α with |α| ≥ d, then N*_σ(f) ≤ C_f e^{−dσ} for σ ≥ 1 (2τ = e^{2σ}−1).

## G2. The contraction lemma

**Lemma G2.** Let 1 < r ≤ 2, 1/p+1/r = 1, t ≥ 0, 1+2τ(t) = e^{2σ(t)} = 1+(2/p)(e^{2t}−1). For every polynomial g on ℝⁿ (complex coefficients), extended to ℂⁿ: ‖e^{−tN}g‖_{L^r(ν_{σ(t)})} ≤ ‖g‖_{L^r(γ)}.
Proof. Let u(t,z) = (e^{−tN}g)(z), a polynomial in z with coefficients smooth in t; ∂_tu = Σ_j(∂_j²u − z_j∂_ju). Let ε > 0, F(w) = (|w|²+ε²)^{r/2}, G = F∘u, Ψ(t) = ∫G dν_{σ(t)} (for t = 0: ν_0 = γ on ℝⁿ). Then d/dτ ∫H dν = 2Σ_j∫∂_j∂̄_jH dν for smooth H of polynomial growth, and Gaussian integration by parts for z_j = x_j+iy_j (variances 1+τ, τ; ∂_{x} = ∂+∂̄, ∂_{y} = i(∂−∂̄)) gives E z_j∂_jG = E[(1+τ)(∂_j²+∂_j∂̄_j)G − τ(∂_j²−∂_j∂̄_j)G] = E[∂_j²G + (1+2τ)∂_j∂̄_jG]. Moreover ∂_tG = 2Re F_w∂_tu = 2Re Σ_j[∂_j²G − F_{ww}(∂_ju)² − z_j∂_jG] and ∂_j∂̄_jG = F_{ww̄}|∂_ju|². Hence
  Ψ′(t) = −2(1+2τ−τ′) E Σ_jF_{ww̄}|∂_ju|² − 2Re E Σ_jF_{ww}(∂_ju)².
Here F_{ww̄} = (r/2)(|w|²+ε²)^{r/2−2}((r/2)|w|²+ε²), |F_{ww}| = (r/2)(1−r/2)(|w|²+ε²)^{r/2−2}|w|², so |F_{ww}| ≤ (2/r−1)F_{ww̄}. Since τ(t) = (e^{2t}−1)/p satisfies τ′ = 2τ+2/p = 1+2τ−(2/r−1), we get Ψ′ ≤ 0. So Ψ(t) ≤ Ψ(0), and ε → 0 gives the lemma. ∎

## G3. Statements 1 and 3 (with Statement 2, proved in G4)

**Proof of Statement 1.** For p = 2 both claims are clear by orthogonality. Let p > 2, f ≠ 0 a finite combination of H_α, |α| ≥ d.
*Semigroup.* Polynomials are dense in L^r(γ). For a polynomial g with ‖g‖_{L^r(γ)} ≤ 1 and t > 0 the function K = e^{−tN}g is entire with ‖K‖_{σ(t)} ≤ 1 (Lemma G2), and ∫(e^{−tN}f)g dγ = ∫f e^{−tN}g dγ = Λ(K). So ‖e^{−tN}f‖_p ≤ N*_{σ(t)}(f).
By Statement 2 the function σ ↦ log N*_σ(f)+dσ is convex on (0,∞); by (G1.4) it is bounded above on [1,∞); so it is non-increasing. By (G1.3), for 0 < σ′ < σ: N*_σ(f)e^{dσ} ≤ N*_{σ′}(f)e^{dσ′} ≤ ‖f‖_pe^{dσ′}; σ′ → 0 gives N*_σ(f) ≤ e^{−dσ}‖f‖_p. Therefore
  ‖e^{−tN}f‖_p ≤ (1+(2/p)(e^{2t}−1))^{−d/2}‖f‖_p ≤ e^{−2dt/p}‖f‖_p,          (G3.1)
the last step by concavity of the logarithm: log(1−2/p+(2/p)e^{2t}) ≥ (2/p)·2t.
*Differential form.* h(t) = ∫|e^{−tN}f|^pdγ is differentiable at t = 0 (p ≥ 2, f a polynomial) with h′(0) = −p Re∫|f|^{p−2}f̄Nf dγ, and h(t) ≤ e^{−2dt}h(0) with equality at t = 0. So h′(0) ≤ −2d h(0), which is Re∫|f|^{p−2}f̄Nf dγ ≥ (2d/p)∫|f|^pdγ. **Statement 1 is proved.** ∎

**Proof of Statement 3.** Let f = Σf_αH_α (finite, |α| ≥ d) have coefficients in a Hilbert space 𝓗; we may assume 𝓗 = 𝕂^m, 𝕂 = ℝ or ℂ. Let ω be a standard Gaussian vector in 𝓗 (independent coordinates, rotation invariant). For v in 𝓗: E_ω|⟨v,ω⟩|^p = c|v|^p, c = c(p,𝕂) > 0. For fixed ω the scalar function f_ω = ⟨f,ω⟩ is a combination of H_α with |α| ≥ d and e^{−tN}f_ω = ⟨e^{−tN}f,ω⟩. So by Statement 1 and Fubini
  c∫|e^{−tN}f|^pdγ = E_ω∫|e^{−tN}f_ω|^pdγ ≤ e^{−2dt}E_ω∫|f_ω|^pdγ = c e^{−2dt}∫|f|^pdγ.
The differential form Re∫|f|^{p−2}⟨Nf,f⟩dγ ≥ (2d/p)∫|f|^pdγ follows as before by differentiation at t = 0. **Statement 3 is proved.** ∎

## G4. Statement 2

### G4.1 Reduction to balls
For 2 ≤ R < ∞ let A(R) = {K holomorphic in B_R, ∫_{B_R}|K|^rdλ < ∞}, ‖K‖_{σ,R} = (∫_{B_R}|K|^rdν_σ)^{1/r} (for all σ > 0 equivalent norms on A(R)), Λ_R(K) = ∫_{|x|≤R/2}fK dγ, M_R(σ) = sup{|Λ_R(K)| : K in A(R), ‖K‖_{σ,R} ≤ 1}.

**Lemma G4.1.** (a) M_R(σ) is attained, positive and continuous in σ. (b) M_R(σ) → N*_σ(f) as R → ∞, for every σ > 0. (c) Let J ⊂ (0,∞) be compact and t_R = sup ∫_{B_R∖B_{R/2}}|K|^rdν_σ over all σ in J and all K in A(R) with ‖K‖_{σ,R} = 1, |Λ_R(K)| = M_R(σ). Then t_R → 0 as R → ∞.
Proof. (a) A sequence K_j in the unit ball is locally bounded in B_R; a subsequence converges locally uniformly to some K, ‖K‖_{σ,R} ≤ 1 by Fatou, Λ_R(K_j) → Λ_R(K). So the supremum is attained. It is positive: otherwise ∫_{|x|≤R/2}fK dγ = 0 for all polynomials K, so f = 0. For σ′ → σ the densities e^{−φ_{σ′}}/e^{−φ_σ} → 1 uniformly on B_R; this gives continuity.
(b), (c) *Upper semicontinuity of the problem.* Let R_j → ∞, σ_j → σ > 0, K_j in A(R_j), ‖K_j‖_{σ_j,R_j} = 1, |Λ_{R_j}(K_j)| = M_{R_j}(σ_j). After passing to a subsequence K_j → K_* locally uniformly on ℂⁿ, ‖K_*‖_σ ≤ 1 by Fatou, and Λ_{R_j}(K_j) → Λ(K_*) by the bound (G1.2) and dominated convergence.
*Lower bound.* If K is in A_{σ′} for some σ′ > σ, then ‖K‖_{σ_j,R_j} → ‖K‖_σ (dominated convergence, since e^{−φ_{σ_j}} ≤ Ce^{−φ_{σ′}} for large j) and Λ_{R_j}(K) → Λ(K), so liminf M_{R_j}(σ_j) ≥ |Λ(K)|/‖K‖_σ. If K is only in A_σ, let 0 < ϱ < 1 and K_ϱ(z) = K(ϱz). As φ_σ(w/ϱ) ≥ φ_σ(w), and φ_{σ′}(w/ϱ) ≥ φ_σ(w)−C for σ′ > σ close to σ (depending on ϱ), we get ‖K_ϱ‖_σ^r ≤ ϱ^{−2n}‖K‖_σ^r and K_ϱ in A_{σ′}; and Λ(K_ϱ) → Λ(K) as ϱ → 1 by (G1.2). So liminf M_{R_j}(σ_j) ≥ |Λ(K)|/‖K‖_σ for all K ≠ 0 in A_σ.
Together: N*_σ(f) ≤ liminf M_{R_j}(σ_j) = |Λ(K_*)| ≤ N*_σ(f)‖K_*‖_σ ≤ N*_σ(f). So M_{R_j}(σ_j) → N*_σ(f) and ‖K_*‖_σ = 1. This proves (b) (every sequence has such a subsequence). If (c) fails, we can choose R_j, σ_j in J, K_j as above with ∫_{B_{R_j}∖B_{R_j/2}}|K_j|^rdν_{σ_j} ≥ c > 0; then ∫_{B_L}|K_*|^rdν_σ = lim∫_{B_L}|K_j|^rdν_{σ_j} ≤ 1−c for every L, so ‖K_*‖_σ^r ≤ 1−c, a contradiction. ∎

### G4.2 The L² estimate
Fix σ, φ = φ_σ, a = κ/(κ²−1), θ = −∂_σφ_σ, θ̇ = −∂_σ²φ_σ (so ∂_σe^{−φ} = θe^{−φ}, ∂_σ²e^{−φ} = (θ²+θ̇)e^{−φ}). Direct computation:
  ∂_jφ = (κz̄_j−z_j)/(κ²−1), ∂̄_k∂_jφ = aδ_{jk};  θ = 2κ(Σ_j|∂_jφ|²−na), ∂̄_jθ = 2a(κ∂̄_jφ−∂_jφ), ∂̄_k∂̄_jθ = −4a²δ_{jk};
  −θ̇ = (1/a)Σ_j|∂̄_jθ|² − 8na².          (G4.1)
[Check of the last line: both sides are Σ_j(4κ(κ−1)x_j²/(κ+1)³+4κ(κ+1)y_j²/(κ−1)³) − 8nκ²/(κ²−1)², because κ∂̄_jφ−∂_jφ = ((κ−1)²x_j+i(κ+1)²y_j)/(κ²−1) and (log(κ²−1))″ = −16a² in σ.]

**Proposition G4.2.** Let 2 ≤ R < ∞, 0 ≠ K in A(R). There is h holomorphic in B_R with
  ∫_{B_R}|θK−h|²|K|^{r−2}dν_σ ≤ −∫_{B_R}θ̇|K|^rdν_σ + C_σ∫_{B_R∖B_{R/2}}|K|^rdν_σ,
where C_σ depends on n, σ only and is bounded for σ in compact subsets of (0,∞).
Proof. *Step 1 (smooth weights).* Let 3R/4 < R′ < R, Ω = B_{R′}, ε > 0, ψ = b log(|K|²+ε²), Φ = φ+ψ, all smooth on a neighbourhood of Ω̄; e^{−Φ} = (|K|²+ε²)^{−b}e^{−φ}. ψ is plurisubharmonic, ψ_{jj̄} = bε²|∂_jK|²/(|K|²+ε²)². Norms and scalar products in this step are those of L²(Ω,e^{−Φ}dλ), for functions and for (0,1)-forms α = Σα_jdz̄_j, and ∂̄* is the adjoint of ∂̄. Let g = K∂̄θ = ΣK∂̄_jθ dz̄_j; ∂̄g = 0. We claim: for all α in Dom ∂̄ ∩ Dom ∂̄*
  2Re⟨α,g⟩ − ‖∂̄*α‖² − ‖∂̄α‖² ≤ C_ε := ∫_Ω[−θ̇|K|² + (8na²(1−χ)²+4a|∂̄χ|²)|K|² + 4aχ²|K|²Σ_jψ_{jj̄}]e^{−Φ}dλ,          (G4.2)
where χ: ℂⁿ → [0,1] is smooth, χ = 1 on B_{R/2}, χ = 0 outside B_{3R/4}, |∂̄χ|² = Σ|∂̄_jχ|² ≤ C.
By the density theorem for the ball (Hoermander; Chen–Shaw, Partial Differential Equations in Several Complex Variables, Lemma 4.3.2) it suffices to take α of class C¹ on Ω̄ in Dom ∂̄*. The Kohn–Morrey–Hoermander formula (ibid., Prop. 4.3.1) says
  ‖∂̄α‖²+‖∂̄*α‖² = Σ_{jk}‖∂̄_kα_j‖² + ∫_ΩΣ_{jk}Φ_{jk̄}α_jᾱ_ke^{−Φ} + (boundary term, ≥ 0 for the ball) ≥ ∫_Ω(a|α|²+Σ_j|∂̄_jα_j|²)e^{−Φ},
since Φ_{jk̄} = aδ_{jk}+ψ_{jk̄} and (ψ_{jk̄}) ≥ 0. Put δ_j = α_j−K∂̄_jθ/a. By (G4.1) ∂̄_jα_j = ∂̄_jδ_j−4aK and a|α|²−2Re Σα_j·conj(K∂̄_jθ) = a|δ|²−|K|²Σ|∂̄_jθ|²/a. So the left side of (G4.2) is at most
  ∫_Ω|K|²Σ_j|∂̄_jθ|²/a e^{−Φ} − ∫_ΩΣ_j(a|δ_j|²+|∂̄_jδ_j−4aK|²)e^{−Φ}.          (G4.3)
For complex X, ζ: |X|² ≥ −2Re Xζ̄−|ζ|². With X = ∂̄_jδ_j−4aK, ζ = 2aχK:
  |∂̄_jδ_j−4aK|² ≥ −4aχRe(∂̄_jδ_jK̄)+(16χ−4χ²)a²|K|².
Integration by parts (χ has compact support in Ω): ∫χ∂̄_jδ_jK̄e^{−Φ} = ∫δ_jȲ_je^{−Φ} with Y_j = −∂_j(χK)+χK∂_jΦ, and a|δ_j|²−4aRe δ_jȲ_j ≥ −4a|Y_j|². By the commutation rule for smooth compactly supported functions,
  Σ_j‖Y_j‖² = Σ_j‖∂̄_j(χK)‖²+∫Σ_jΦ_{jj̄}|χK|²e^{−Φ} = ∫(|∂̄χ|²+naχ²+χ²Σψ_{jj̄})|K|²e^{−Φ}.
So the second integral in (G4.3) is ≥ ∫[(16χ−8χ²)na² − 4a|∂̄χ|² − 4aχ²Σψ_{jj̄}]|K|²e^{−Φ}, and 16χ−8χ² = 8−8(1−χ)². With −θ̇ = Σ|∂̄_jθ|²/a−8na² we obtain (G4.2).
*Step 2 (solution of ∂̄v = g).* Taking λα, λ > 0 and a phase, in (G4.2) gives |⟨α,g⟩|² ≤ C_ε‖∂̄*α‖² for α in Dom ∂̄*∩Ker ∂̄. For general α in Dom ∂̄* write α = α₁+α₂, α₁ in Ker ∂̄, α₂ ⟂ Ker ∂̄; then ∂̄*α₂ = 0, ⟨α₂,g⟩ = 0, so the inequality holds for all α in Dom ∂̄*. By the Riesz theorem there is v_ε with ⟨α,g⟩ = ⟨∂̄*α,v_ε⟩ for all α in Dom ∂̄*, ‖v_ε‖² ≤ C_ε. So ∂̄v_ε = g in Ω.
*Step 3 (ε → 0, R′ → R).* The function |K|^{r−2}|∂_jK|² is locally integrable: ∂_j∂̄_j(|K|²+ε²)^{r/2} ≥ (r²/4)(|K|²+ε²)^{r/2−1}|∂_jK|²; integrate against a cutoff function and use Fatou. The last term of C_ε is at most 4ab∫χ²|∂K|²|K|^{r−2}·[ε²|K|²/(|K|²+ε²)²]e^{−φ}; the bracket is ≤ 1/4 and tends to 0, so this term tends to 0. Hence limsup C_ε ≤ C(R′) := −∫_Ωθ̇|K|^rdν_σ + C_σ∫_{B_R∖B_{R/2}}|K|^rdν_σ. For ε ≤ ε₀, ∫_Ω|v_ε|²(|K|²+ε₀²)^{−b}e^{−φ} ≤ C_ε. So a sequence v_ε converges weakly in L²(Ω) to some v, ∂̄v = K∂̄θ, ∫_Ω|v|²(|K|²+ε₀²)^{−b}e^{−φ} ≤ C(R′) for all ε₀, and by monotone convergence ∫_Ω|v|²|K|^{r−2}dν_σ ≤ C(R′). In the same way (θ̇ is bounded on B_R) a weak limit for R′ → R gives v on B_R with ∂̄v = K∂̄θ and ∫_{B_R}|v|²|K|^{r−2}dν_σ ≤ C(R). The function h = θK−v satisfies ∂̄h = 0. ∎

### G4.3 Second variation and end of the proof
Let J ⊂ (0,∞) be a compact interval, R ≥ 2, C_J = sup_{σ∈J}C_σ, ε_R = C_Jt_R/(4r) → 0 (Lemma G4.1(c)). *Claim:* for every σ₀ in the interior of J, with s = σ₀+ρe^{iω},
  liminf_{ρ→0} ρ^{−2}[(1/2π)∫_0^{2π}log M_R(Re s)dω − log M_R(σ₀)] ≥ −ε_R.          (G4.4)
Let K₀ be extremal: ‖K₀‖_{σ₀,R} = 1, |Λ_R(K₀)| = M_R(σ₀). Take h from Proposition G4.2 for K = K₀, σ = σ₀, and K_s = K₀−(s−σ₀)h/r. By Hoelder ∫_{B_R}|h|^r ≤ (∫|h|²|K₀|^{r−2})^{r/2}(∫|K₀|^r)^{1−r/2}, and θ is bounded on B_R; so h and K_s are in A(R). Let I(s) = ∫_{B_R}|K_s|^rdν_{Re s}. Then log M_R(Re s) ≥ log|Λ_R(K_s)|−(1/r)log I(s). The function s ↦ Λ_R(K_s) is affine, so the mean of log|Λ_R(K_s)| over the circle is ≥ log M_R(σ₀). By Jensen the mean of log I(s) is ≤ log(mean of I(s)).
*Mean of I.* Write h₁ = −h/r. On B_R, uniformly, e^{−φ_{σ₀+ρcosω}} = e^{−φ_{σ₀}}[1+ρcosω θ+(ρ²/2)cos²ω(θ²+θ̇)+O(ρ³)]. Where K₀ ≠ 0, |K₀+ζh₁|^r = |K₀|^r+rRe(|K₀|^{r−2}K̄₀h₁ζ)+e(ζ), where |e(ζ)| ≤ C_r|K₀|^{r−2}|h₁|²|ζ|², and the mean of e over |ζ| = ρ is (r²/4)|K₀|^{r−2}|h₁|²ρ²+o(ρ²). The functions |K₀|^r, |K₀|^{r−1}|h|, |K₀|^{r−2}|h|² are integrable on B_R. By dominated convergence the mean of I(s) is 1+ρ²I₂+o(ρ²),
  I₂ = ∫_{B_R}[¼|K₀|^{r−2}|h|² − ½θRe(|K₀|^{r−2}K̄₀h) + ¼(θ²+θ̇)|K₀|^r]dν_{σ₀} = ¼∫_{B_R}(|θK₀−h|²|K₀|^{r−2}+θ̇|K₀|^r)dν_{σ₀} ≤ ¼C_Jt_R.
So the mean of log M_R(Re s) is ≥ log M_R(σ₀)−ε_Rρ²−o(ρ²), which is (G4.4).
*Convexity.* Let η > 0 and U(σ) = log M_R(σ)+2(ε_R+η)σ². The mean of (Re s)² over the circle is σ₀²+ρ²/2, so by (G4.4) the mean of U(Re s) is > U(σ₀) for small ρ > 0. If U were not convex on J, there would be σ₁ < σ₂ in J and an affine function l with U ≤ l at σ₁, σ₂ and max_{[σ₁,σ₂]}(U−l) > 0, attained at an interior point σ₀ (U is continuous); then U(Re s)−l(Re s) ≤ U(σ₀)−l(σ₀) near σ₀, and the mean of U(Re s) is ≤ U(σ₀), a contradiction. So log M_R+2(ε_R+η)σ² is convex on J. Let η → 0 and then R → ∞: by Lemma G4.1(b) log N*_σ(f) is a pointwise limit of convex functions on J. As J is arbitrary, **Statement 2 is proved.** ∎

*Remarks.* (1) p′ > 1 is used only for the convergence of Λ(K) in (G1.2); p′ < 2 is used for ψ = b log(|K|²+ε²) with b > 0. For p′ = 2, N*_σ(f) = ‖e^{−σN}f‖₂. (2) Numerical checks. (a) The inequality of Proposition G4.2 for n = 1 on the whole plane (K with up to 3 zeros, r = 1.05, 1.3, 1.7, σ = 0.2, 0.7, projection on polynomials of degree ≤ 30): left side ≤ right side in all 30 cases, equality for K = 1. (b) log N*_σ(f) for n = 1, r = 1.1 and 1.5, f = H₁, H₁+0.7H₃, 0.5+H₂+0.3H₃, σ = 0.15,…,1.5 (convex minimization over polynomials of degree ≤ 14): all second differences are positive.

# Part V. The discrete cube

Notation. ⟨u,v⟩ = E uv. For B ⊂ {1,…,n}, B ≠ ∅: D_Bu = (u−s_Bu)/2, an orthogonal projection in L²(μ); 𝒩 = Σ_Bc_BD_B; N = Σ_jD_{B={j}} is a flip generator. e^{s𝒩} is defined for all real s; R_t (t ≥ 0) has a non-negative kernel, because e^{−tc(1−s_B)/2} = e^{−tc/2}(cosh(tc/2)+sinh(tc/2)s_B); R_t1 = 1.

## V1. S1

Let a, b, c, d be the values of g at x, xi, xj, xij, and h(ρ) = ρ^m−mρ+m−1. h ≥ 0 on (0,∞) (Bernoulli), with equality only at ρ = 1.
**Claim.** The sum in S1 equals
  ¼[(a^{m−1}+d^{m−1}) ad h(bc/ad) + (b^{m−1}+c^{m−1}) bc h(ad/bc)].          (V1.1)
Proof. The points form the 4-cycle x – xi – xij – xj – x. If v is the value at a point and p, q are the values at its two neighbours, 4 times the term of this point is
  (v^m−p^m)(v^m−q^m)v^{1−m} + ((m−1)/2)[(v−p)(v^m−q^m)+(v−q)(v^m−p^m)] − m v^{m−1}(v−p)(v−q)
  = ((m+1)/2)[v^m(p+q)−v(p^m+q^m)] + p^mq^mv^{1−m} + ((m−1)/2)(pq^m+qp^m) − m v^{m−1}pq
(the coefficient of v^{m+1} is 1+(m−1)−m = 0). In the sum over the cycle the first bracket cancels: an edge with values u, v contributes (v^mu−vu^m)+(u^mv−uv^m) = 0. a and d have the neighbours b, c; b and c have the neighbours a, d. So 4·(sum) is
  [b^mc^m(a^{1−m}+d^{1−m}) + (m−1)bc(b^{m−1}+c^{m−1}) − m bc(a^{m−1}+d^{m−1})] + [the same with (a,d) and (b,c) exchanged].
Use a^{1−m}+d^{1−m} = (a^{m−1}+d^{m−1})(ad)^{1−m} and collect the factors of a^{m−1}+d^{m−1}: with ρ = bc/ad they are b^mc^m(ad)^{1−m} − m bc + (m−1)ad = ad(ρ^m−mρ+m−1). The factor of b^{m−1}+c^{m−1} is bc h(1/ρ) in the same way. ∎
So the sum is ≥ 0, **with equality exactly when g(x)g(xij) = g(xi)g(xj)**, that is, when g is a product u(i-coordinate)·v(j-coordinate) on the four points. **S1 is proved.** ∎

## V2. S2

Put m = q−1 > 1, so G = g^m, w = g^{m−1}, (q−2)/2 = (m−1)/2. The expression in S2 is Σ_{B,B′}c_Bc_{B′}T(B,B′),
  T(B,B′) = E[D_BG D_{B′}G/g^{m−1} + ((m−1)/2)(D_BgD_{B′}G+D_{B′}gD_BG) − m g^{m−1}D_BgD_{B′}g].
(B = ∅ gives 0.) If B ≠ B′ are non-empty, s_B and s_{B′} are commuting involutions, they act freely, s_Bs_{B′} = s_{BΔB′} ≠ 1; X splits into orbits of four points and S1 gives T(B,B′) ≥ 0. If B = B′, X splits into pairs with values a, b; the contribution of a pair to 2^nT(B,B) is one half of the sum in S1 for the cycle with the values x: a, xi: b, xj: b, xij: a (every point of the pair appears twice, with both neighbours equal to the other value). So T(B,B) ≥ 0. As c_B ≥ 0, **S2 is proved.** ∎

**Corollary V2.** Let g > 0, E g^q = 1, dP = g^qdμ, 𝒩G = Gα, 𝒩g = gβ. Then E_Pα = E_Pβ =: e, and for α′ = α−e, β′ = β−e:
  (i) E_P[α′²+(q−2)α′β′−(q−1)β′²] ≥ 0;   (ii) E_P[α′²+(q−1)α′β′] ≥ 0.
Proof. E_Pα = ⟨g,𝒩G⟩ = ⟨𝒩g,G⟩ = E_Pβ. S2 divided out is E_P[α²+(q−2)αβ−(q−1)β²] ≥ 0; the terms with e² cancel (1+(q−2)−(q−1) = 0) and the mixed terms vanish. This is (i). (ii) is clear if κ := −E_Pα′β′ ≤ 0. Let κ > 0, x² = E_Pα′² > 0; by Cauchy–Schwarz E_Pβ′² ≥ κ²/x², so (i) gives x²−(q−2)κ−(q−1)κ²/x² ≥ 0, i.e. (x²−(q−1)κ)(x²+κ) ≥ 0, so x² ≥ (q−1)κ. ∎

## V3. S3

**Criterion (C).** Let u be continuous on (0,∞) and suppose that for each t₀ > 0 there is a C² function m near t₀ with m ≤ u, m(t₀) = u(t₀), m″(t₀) ≥ 0. Then u is convex. *Proof.* Otherwise there are t₁ < t₂ and an affine l with u ≤ l at t₁, t₂ and u > l somewhere between. For small ε > 0 the function u−l+ε(t−t₁)(t−t₂) has its maximum M over [t₁,t₂] at an interior point t₀. Then m ≤ u ≤ l+M−ε(t−t₁)(t−t₂) near t₀ with equality at t₀, so m″(t₀) ≤ −2ε, a contradiction. ∎

**Lemma V3 (duality).** Let r > 1, q = 2r/(r−1) (> 2), S ≠ 0 positive semidefinite. Then Θ_r(S) = max E⟨Sg,g⟩/‖|g|‖_q² over functions g ≠ 0 on X with values in ℓ²; the minimum in the definition of Θ_r is attained. If S has a non-negative kernel, the maximum is attained by a scalar g ≥ 0.
Proof. Let c be the supremum. For g = (g_k): E⟨Sg,g⟩ = Tr Sρ, ρ = Σ|g_k⟩⟨g_k|, and |g|² = ρ_d := diagonal of ρ (normalized so that Tr M_wρ = E wρ_d); every positive semidefinite ρ arises so with at most 2ⁿ components. So c = max{Tr Sρ : ρ ≥ 0, ‖ρ_d‖_{r′} ≤ 1} (q/2 = r′; compactness). If S ≤ M_w, then Tr Sρ ≤ E wρ_d ≤ ‖w‖_r‖ρ_d‖_{r′}; so c ≤ Θ_r(S). Conversely consider Tr(M_w−S)ρ on {w ≥ 0, ‖w‖_r ≤ c} × {ρ ≥ 0, ‖ρ_d‖_{r′} ≤ 1}, compact convex sets, affine in each variable. For fixed ρ the maximum over w is c‖ρ_d‖_{r′}−Tr Sρ ≥ 0. By the minimax theorem there is one w with Tr(M_w−S)ρ ≥ 0 for all ρ, so S ≤ M_w and ‖w‖_r ≤ c. For a non-negative kernel, E⟨Sg,g⟩ ≤ E⟨S|g|,|g|⟩. ∎

**Lemma V4 (the norm along the backward flow).** Let g > 0, E g^q = 1, P, α′, β′, e as in Corollary V2 for 𝒩, λ > 0, ξ a function with E_Pξ = 0, and g_s = e^{λs𝒩}(g+sgξ). Then
  (d²/ds²) log‖g_s‖_q² at s = 0 equals 2[2λE_Pα′ξ + λ²E_Pα′β′ + (q−1)E_P(ξ+λβ′)²].
Proof. With a = gξ: g_s = g+s(a+λ𝒩g)+s²(λ𝒩a+½λ²𝒩²g)+O(s³), so
  E g_s^q = 1+sqλe+s²[qλ⟨𝒩G,a⟩+½qλ²⟨𝒩G,𝒩g⟩+½q(q−1)E w(a+λ𝒩g)²]+O(s³)
(first order: ⟨G,a⟩ = E_Pξ = 0). So the second derivative of (2/q)log E g_s^q is 4λE_Pαξ+2λ²E_Pαβ+2(q−1)E_P(ξ+λβ)²−2qλ²e². Insert α = α′+e, β = β′+e: the terms with e² are 2λ²+2(q−1)λ²−2qλ² = 0. ∎

**Proof of S3.** Let 𝖡 ≠ 0 be positive semidefinite with non-negative kernel, r > 1, q = 2r/(r−1). For ε > 0 let 𝖡_ε = 𝖡+ε1⊗1 ((1⊗1)u = E u) and S(t) = R_t𝖡_εR_t = R_t𝖡R_t+ε1⊗1, A(t) = Θ_r(S(t)). By Lemma V3, A is continuous and Θ_r(R_t𝖡R_t) ≤ A(t) ≤ Θ_r(R_t𝖡R_t)+ε. Moreover R_t𝖡R_t ≠ 0 (R_t is invertible). So it suffices to show that log A is convex on (0,∞) for every ε > 0; then ε → 0, and t = 0 is included by continuity.
Fix t₀ > 0, S = S(t₀), A = A(t₀), and a scalar maximizer g ≥ 0, ‖g‖_q = 1. It maximizes ⟨Sg,g⟩/‖g‖_q² among all real functions, so Sg = Ag^{q−1}. S has a positive kernel, so Sg > 0 and g > 0. Let E_Pξ = 0, a = gξ, g_s = e^{s𝒩}(g+sa). Then R_{t₀+s}g_s = R_{t₀}(g+sa), hence
  ⟨S(t₀+s)g_s,g_s⟩ = ⟨S(g+sa),g+sa⟩ = A+2sA⟨G,a⟩+s²⟨Sa,a⟩ ≥ A.
So log A(t₀+s) ≥ m(s) := log A−log‖g_s‖_q², with equality at s = 0. Take ξ = −β′−α′/(q−1). By Lemma V4 (λ = 1)
  m″(0) = −2E_P[−2α′β′−2α′²/(q−1)+α′β′+α′²/(q−1)] = (2/(q−1))E_P[α′²+(q−1)α′β′] ≥ 0
by Corollary V2(ii). By (C) log A is convex. This is the general statement. For F ≥ 0, F ≠ 0, q > 2 take 𝖡 = M_F, r = q/(q−2): since |R_tg| ≤ R_t|g|, ‖R_t : L^q(μ) → L²(Fdμ)‖² = max E g R_tM_FR_tg/‖g‖_q² = Θ_r(R_tM_FR_t). **S3 is proved.** ∎

## V4. S4

Let q = 2p/(p−2), T_σ = P_σM_fP_{λσ}, S_σ = T_σ*T_σ (this is the S of the statement), Θ(σ) = sup E⟨S_σg,g⟩/‖|g|‖_q² over vector valued g, σ ≥ 0. Θ is continuous on [0,∞) and positive.

*Step 1: log Θ is convex on [0,∞).* Let σ₀ > 0, g > 0 the scalar maximizer from the hypothesis, ‖g‖_q = 1, A = Θ(σ₀), S = S_{σ₀}, T = A^{−1/2}T_{σ₀}, G = g^{q−1}, w = g^{q−2}. As above Sg = AG. The maximality among vector valued functions gives more: for real a and small ε,
  A+ε²⟨Sa,a⟩ = E⟨S(g,εa),(g,εa)⟩ ≤ A‖(g²+ε²a²)^{1/2}‖_q² = A(1+ε²E wa²+O(ε⁴)), so ⟨Sa,a⟩ ≤ A E wa², i.e. ‖Ta‖₂² ≤ E wa².          (V4.1)
Let v = Tg. Then ‖v‖₂ = 1 and ⟨Ta,v⟩ = ⟨Sa,g⟩/A = ⟨a,G⟩. Use Corollary V2 and Lemma V4 for 𝒩 = N. Let E_Pξ = 0, a = gξ, g_s = e^{λsN}(g+sa). Then ⟨Ta,v⟩ = 0, ‖Ta‖₂² ≤ E_Pξ², and T_{σ₀+s}g_s = e^{−sN}T_{σ₀}(g+sa) = A^{1/2}e^{−sN}(v+sTa). So E⟨S_{σ₀+s}g_s,g_s⟩ = Aℓ(s) with
  ℓ(s) = ⟨e^{−2sN}(v+sTa),v+sTa⟩ = 1−2s⟨Nv,v⟩+s²[2‖Nv‖²−4⟨Nv,Ta⟩+‖Ta‖²]+O(s³).
Write Nv = ⟨Nv,v⟩v+y, y ⟂ v. Then (log ℓ)″(0) = 4‖y‖²−8⟨y,Ta⟩+2‖Ta‖² = 4‖y−Ta‖²−2‖Ta‖² ≥ −2E_Pξ². So log Θ(σ₀+s) ≥ m(s) := log A+log ℓ(s)−log‖g_s‖_q², equality at s = 0, and by Lemma V4
  −½m″(0) ≤ E_Pξ²+2λE_Pα′ξ+λ²E_Pα′β′+(q−1)E_P(ξ+λβ′)² = qE_Pξ²+2λE_Pξ(α′+(q−1)β′)+λ²E_P[α′β′+(q−1)β′²].
For ξ = −(λ/q)(α′+(q−1)β′) the right side is −(λ²/q)E_P[(α′+(q−1)β′)²−qα′β′−q(q−1)β′²] = −(λ²/q)E_P[α′²+(q−2)α′β′−(q−1)β′²] ≤ 0 by Corollary V2(i). So m″(0) ≥ 0, and (C) applies.

*Step 2: decay.* ⟨T_σw_A,w_C⟩ = e^{−λσ|A|−σ|C|}f̂(AΔC) is 0 unless |A|+|C| ≥ |AΔC| ≥ d. As λ ≥ 1, all matrix elements are ≤ C_fe^{−dσ}, so Θ(σ) ≤ ‖T_σ‖²_{2→2} ≤ C_f′e^{−2dσ} (‖·‖₂ ≤ ‖·‖_q). So log Θ(σ)+2dσ is convex and bounded above on [0,∞), hence non-increasing: Θ(σ) ≤ e^{−2dσ}Θ(0).

*Step 3: derivative at 0.* S₀ = M_{f²}, and (q/2)′ = p/2; so Θ(0) = ‖f²‖_{p/2}, attained at g₀ = |f|^{(p−2)/2}. Therefore E⟨S_σg₀,g₀⟩ ≤ Θ(σ)‖g₀‖_q² ≤ e^{−2dσ}Θ(0)‖g₀‖_q² = e^{−2dσ}E⟨S₀g₀,g₀⟩ = e^{−2dσ}E|f|^p, with equality at σ = 0. The left side is ‖P_σ(fP_{λσ}g₀)‖₂² with derivative −2⟨fg₀,N(fg₀)⟩−2λ⟨f²g₀,Ng₀⟩ at 0; fg₀ = R, f²g₀ = |f|^{(p+2)/2}. So
  E R NR + λE|f|^{(p+2)/2}N|f|^{(p−2)/2} ≥ d E|f|^p.          (V4.2)

*Step 4: the second inequality.* E uNv = ¼Σ_jE(u(x)−u(x^j))(v(x)−v(x^j)). For real a, b let ϕ(u) = |u|^{p/2}sgn u, ψ(u) = |u|^{p−2}u; ψ′ = (4(p−1)/p²)ϕ′², so by Cauchy–Schwarz (ϕ(a)−ϕ(b))² ≤ (p²/(4(p−1)))(a−b)(ψ(a)−ψ(b)). With A = |a|, B = |b|: (A^{(p+2)/2}−B^{(p+2)/2})(A^{(p−2)/2}−B^{(p−2)/2}) = A^p+B^p−(AB)^{(p−2)/2}(A²+B²) ≤ (A^{p/2}−B^{p/2})² ≤ (ϕ(a)−ϕ(b))². So both terms on the left of (V4.2) (the second one without λ) are ≤ (p²/(4(p−1)))E|f|^{p−2}fNf, and E|f|^{p−2}fNf ≥ (4(p−1)/(p²(1+λ))) d E|f|^p. **S4 is proved.** ∎

## V5. S5

(V5.1) For r = q/(q−2), q′ = q/(q−1) and u on X: Θ_r(|u⟩⟨u|) = ‖u‖_{q′}². Indeed |u⟩⟨u| ≤ M_w means (E ug)² ≤ E wg² for all g, i.e. E u²/w ≤ 1 (u = 0 where w = 0). Then by Hoelder ‖u‖_{q′}^{q′} = E(u²/w)^{q′/2}w^{q′/2} ≤ (E w^{q′/(2−q′)})^{1−q′/2} = ‖w‖_r^{q′/2}·1, since q′/(2−q′) = r and r(1−q′/2) = q′/2. So ‖w‖_r ≥ ‖u‖_{q′}²; equality holds for w = ‖u‖_{q′}^{q′}|u|^{2−q′}.
Let q > 2, s = q′ in (1,2). By the theorem of Heilman and Ivanisvili (δ = 1/2) there are n, D (≥ 1, as in the cited theorem) and φ ≠ 0 with φ̂(S) = 0 for |S| < D and ‖Nφ‖_s ≤ ½D‖φ‖_s. Suppose that u(σ) = ½log Θ_r(|P_σφ⟩⟨P_σφ|) = log‖P_σφ‖_s is convex on (0,∞), so on [0,∞). Since ‖P_σφ‖_s ≤ ‖P_σφ‖₂ ≤ e^{−Dσ}‖φ‖₂, the convex function u(σ)+Dσ is bounded above, so it is non-increasing and u′(0) ≤ −D. But |x|^s is C¹, so u′(0) = −E|φ|^{s−1}sgn(φ)Nφ/E|φ|^s ≥ −‖Nφ‖_s/‖φ‖_s ≥ −D/2, a contradiction. **S5 is proved.** ∎

# Summary

*Main ideas.* Gauss space: N*_σ interpolates between ‖f‖_p (σ → 0) and O(e^{−dσ}) (σ → ∞), it is log-convex, and e^{−tN} maps L^{p′}(γ) contractively into A_{σ(t)} with σ(t) ≥ 2t/p. The log-convexity is an L² estimate for ∂̄v = K∂̄θ with the weight |K|^{p′−2}ν_σ, K the extremal function; the loss −8na² from the normalization of ν_σ is recovered from the usually neglected term Σ‖∂̄_jα_j‖² in the Kohn–Morrey–Hoermander formula, tested against 2aK. Cube: S1 is an identity with two Bernoulli terms; S2 is S1 summed over pairs of flips; S3 and S4 follow from S2 by moving the maximizer g along e^{λs𝒩}(g+sgξ) with an explicit ξ. In S4 the hypothesis (scalar maximizer among vector valued functions) is used only to get S ≤ A·M_w.

*Points that decide the validity.* (1) Step 1 of Proposition G4.2 (completing the square; cutoff error without growing factors). (2) Lemma G4.1(c) (no mass of the extremals escapes to infinity). (3) Corollary V2(ii) and the choice of ξ in S3, S4.

*External results.* Kohn–Morrey–Hoermander formula and density theorem on a ball (textbook); minimax theorem; Hoelder, Bernoulli; the theorem of Heilman and Ivanisvili only in S5.

*Numerical checks (cube, only as a safeguard).* The identity (V1.1), S2 (3000 random cases, n = 3), and log-convexity in S3 and for S_σ with positive f (60 random cases each, n = 3): no violation.

*Not checked.* The theorem of Heilman and Ivanisvili is taken as given. Novelty was not examined. No level 2 information was requested or used. No statement was found false.

Finished: 30 December 2026, 12:36 PT.
