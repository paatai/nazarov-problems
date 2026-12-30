Curated by Paata Ivanisvili

# N213, constructor W: heat smoothing in flat and Gauss space with the full linear rate d/(p−1); the constant 1/(p−1) is best possible in flat space

Problem: N213 (heat smoothing for tail spaces). Folder `targets/heat-smoothing-7W/`. Written 30 December 2026, from 05:55 PT.
**Corrected version, 30 December 2026, 07:57 PT:** the audited text (md5 e42d52d71356839223a26f50383e9117) with the changes of Issues 1 to 8 of `audit_hostile_W.md`, Section 2. No statement of a theorem was changed.

**Status: PARTIAL for N213 (which asks for the cube), COMPLETE for flat and Gauss space; hostile audit VALID, two blind reconstructions PROVED at level 1 (see AUDIT.md).**
Proved below: for every p ≥ 2 and every n the rate d/(p−1) on the torus, on ℝⁿ and in Gauss space, without logarithm. NOT claimed: the cube.

## 1. Claims
> **Theorem W1 (torus).** Let p ≥ 2, n ≥ 1, d ≥ 0, and let f: 𝕋ⁿ → ℂ be a trigonometric polynomial with f̂(m) = 0 for |m|² < d (|m| = Euclidean length of m ∈ ℤⁿ). Then
>  (a) Re∫|f|^{p−2} f̄ (−Δf) ≥ (d/(p−1)) ∫|f|^p;   (b) ‖e^{tΔ}f‖_p ≤ e^{−dt/(p−1)}‖f‖_p for all t ≥ 0.
>
> **Corollary W2 (Gauss space).** Let γ be the standard Gaussian measure on ℝⁿ, N the number operator (N H_α = |α|H_α), f a finite sum of Hermite polynomials of degrees ≥ d (complex coefficients). Then Re∫|f|^{p−2}f̄ Nf dγ ≥ (d/(p−1))∫|f|^p dγ and ‖e^{−tN}f‖_p ≤ e^{−dt/(p−1)}‖f‖_p for all t ≥ 0, p ≥ 2.
> The same holds on ℝⁿ for Schwartz functions with spectrum in {|ξ|² ≥ d} (proof at the end of Section 8).
>
> **Theorem W3 (convexity of the dual Bargmann norm).** Let 1 < p′ < 2, f a trigonometric polynomial on 𝕋ⁿ, f ≠ 0. For σ > 0 let N*_σ(f) be the supremum of |∫fK| over all entire functions K on ℂⁿ, 2πℤⁿ-periodic, with ∫∫|K(y+iη)|^{p′}γ_σ(η)dydη ≤ 1, γ_σ = density of N(0,σ·Id). Then σ ↦ log N*_σ(f) is convex on (0,∞).

(b) follows from (a): (d/dt)‖f_t‖_p^p = −p Re∫|f_t|^{p−2}f̄_t(−Δf_t), and f_t = e^{tΔ}f satisfies the same spectral condition. For p = 2 everything is orthogonality. From now on p > 2.

## 2. Notation
p′ = p/(p−1) ∈ (1,2), s = p′/2 ∈ (½,1), a = p/2 = s/(2s−1) > 1. X = (ℂ/2πℤ)ⁿ, ζ = y+iη, ∂_j = ∂/∂ζ_j, ∂̄_j = ∂/∂ζ̄_j; dy is the normalised measure on 𝕋ⁿ, dλ = dy dη.
On holomorphic functions ∂_j = ∂_{y_j}. γ_σ(η) = (2πσ)^{−n/2}e^{−|η|²/2σ}. Ω_R = {ζ ∈ X: |η| < R}, 0 < R ≤ ∞, Ω_∞ = X. 𝒪 = holomorphic functions.
For K ∈ 𝒪(Ω_R): N_{σ,R}(K) = (∫_{Ω_R}|K|^{p′}γ_σ dλ)^{1/p′}. For f as in W1: <f,K> = ∫_{𝕋ⁿ}f(y)K(y)dy (bilinear), N*_{σ,R}(f) = sup{|<f,K>|: K ∈ 𝒪(Ω_R), N_{σ,R}(K) ≤ 1}. N*_σ := N*_{σ,∞}.
Facts used all the time: (F1) a set {K: N_{σ,R}(K) ≤ 1} is locally uniformly bounded (sub-mean value property of |K|^{p′}), hence a normal family; by Fatou limits stay in the set, and <f,·> is continuous under locally uniform convergence. So the supremum is attained, and 0 < N* < ∞.
(F2) G_2 := |η|²/σ²−n/σ. Then ∂_σγ_σ = ½G_2γ_σ = ½Δ_ηγ_σ and ∂_σ²γ_σ/γ_σ = ¼G_2²−|η|²/σ³+n/(2σ²).

## 3. The two ends of σ
Let f be as in W1, f ≠ 0, ‖f‖_p = 1, Φ := f̄|f|^{p−2} (continuous, ‖Φ‖_{p′} = 1, ∫fΦ = 1), k := Re∫Φ(−Δf).
> **Lemma 1.** N*_σ(f) ≤ 1 for all σ > 0.
*Proof.* Let K ∈ 𝒪(X), M(η) = ∫|K(y+iη)|^{p′}dy. |K|^{p′} is subharmonic on ℝ^{2n}; integrating the sub-mean value inequality over y gives that M is subharmonic on ℝⁿ. γ_σ is radial, so ∫Mγ_σdη ≥ M(0). By Hölder |<f,K>| ≤ ‖f‖_pM(0)^{1/p′} ≤ N_{σ,∞}(K). ∎

> **Lemma 2.** N*_σ(f) ≥ Re∫Φ e^{aσΔ}f = 1−(p/2)kσ+O_f(σ²) for σ → 0.
*Proof.* Let K_σ(ζ) = Σ_mΦ̂(m)e^{−aσ|m|²}e^{im·ζ}, the holomorphic extension of e^{aσΔ}Φ. As <f,K_σ> = ∫Φe^{aσΔ}f, it is enough to show N_{σ,∞}(K_σ) ≤ 1.
(i) *Monotonicity.* For ε > 0 let ψ(U) = (U+ε)^s−ε^s and J(σ) = ∫ψ(|K_σ|²)γ_σdλ. By |K_σ(y+iη)| ≤ e^{|η|²/4aσ}‖Φ‖_∞ (heat kernel at a complex point) and 2s/(4a) = (2s−1)/2 < ½, 2/(4a) = 1/p < ½ all integrals converge, also after differentiation (the derivatives of K_σ have the same bound with polynomial factors), locally uniformly in σ > 0.
 Write K = K_σ, U = |K|², |∂K|² = Σ|∂_jK|². Since ∂_σK = aΣ∂_j²K, ∂_σγ_σ = ½Δ_ηγ_σ, ∫Δ_y(…)dy = 0 and Δ_y+Δ_η = 4Σ∂_j∂̄_j:
   J′ = 2a Re∫ψ′K̄Σ∂_j²K γ_σ + 2∫Σ∂_j∂̄_jψ(|K|²)γ_σ,    ∂_j∂̄_jψ(|K|²) = (ψ′+Uψ″)|∂_jK|².
 Integration by parts in y_j (γ_σ does not depend on y, ∂_{y_j}K = ∂_jK, ∂_{y_j}K̄ = conj(∂_jK)): ∫ψ′K̄∂_j²Kγ_σ = −∫[(ψ′+Uψ″)|∂_jK|²+ψ″K̄²(∂_jK)²]γ_σ. As ψ″ < 0:
   J′ ≤ 2∫{(ψ′+Uψ″)−a(ψ′+Uψ″−U|ψ″|)}|∂K|²γ_σ = 2s∫(U+ε)^{s−2}{(sU+ε)−a((2s−1)U+ε)}|∂K|²γ_σ = 2s∫(U+ε)^{s−2}(1−a)ε|∂K|²γ_σ ≤ 0,
 because a(2s−1) = s and a > 1. Letting ε → 0: σ ↦ ∫|K_σ|^{p′}γ_σdλ is non-increasing.
(ii) *Limit σ → 0.* With η = √σu: K_σ(y+i√σu) = ∫(4πa)^{−n/2}e^{−(r+iu)·(r+iu)/4a}Φ(y−√σr)dr → Φ(y), because ∫(4πa)^{−n/2}e^{−(r+iu)²/4a}dr = 1 and Φ is uniformly continuous; and |K_σ(y+i√σu)| ≤ e^{|u|²/4a}‖Φ‖_∞.
 By dominated convergence ∫|K_σ|^{p′}γ_σdλ → ∫∫|Φ(y)|^{p′}γ_1(u)dydu = 1. So N_{σ,∞}(K_σ) ≤ 1 for all σ > 0. The expansion is clear, since f is a trigonometric polynomial and a = p/2. ∎

> **Lemma 3.** If f̂(m) = 0 for |m|² < d, then N*_σ(f) ≤ C_f e^{−(p′/2)dσ}, C_f = Σ|f̂(m)|.
*Proof.* Let K = Σa_me^{im·ζ} ∈ 𝒪(X), N_{σ,∞}(K) ≤ 1. For every η: |a_m|e^{−m·η} = |∫K(y+iη)e^{−im·y}dy| ≤ (∫|K(y+iη)|^{p′}dy)^{1/p′}. Raise to the power p′ and integrate against γ_σ: |a_m|^{p′}e^{p′²|m|²σ/2} ≤ 1. So |<f,K>| = |Σf̂(−m)a_m| ≤ Σ_{|m|²≥d}|f̂(−m)|e^{−p′|m|²σ/2}. ∎

## 4. Second variation along a first order holomorphic extension
Fix 2 < R < ∞, σ > 0, K_0 ∈ 𝒪(Ω_R) with ∫_{Ω_R}|K_0|^{2s}γ_σdλ = 1. Put ρ = |K_0|^{2s}γ_σ, ⟨F⟩ = ∫_{Ω_R}Fρ dλ. Let K_1 ∈ 𝒪(Ω_R) with ∫_{Ω_R}|K_1|²|K_0|^{2s−2}γ_σdλ < ∞ and g = K_1/K_0 (defined a.e.; ⟨|g|²⟩ < ∞). For z = x+iτ, |z| < σ, let E(z) = ∫_{Ω_R}|K_0+zK_1|^{2s}γ_{σ+x}dλ.
> **Lemma 4.** (1/2π)∫_0^{2π}log E(re^{iθ})dθ = r²Λ+o(r²) for r → 0, where, with Var F = ⟨|F|²⟩−|⟨F⟩|²,
>   Λ = Λ(K_1) = Var(sg+¼G_2) − ⟨|η|²⟩/(4σ³) + n/(8σ²).
*Proof.* E(z) is finite, because ∫|K_1|^{2s}γ_σ ≤ (∫|K_1|²|K_0|^{2s−2}γ_σ)^s(∫|K_0|^{2s}γ_σ)^{1−s} on Ω_R; the zero set of K_0 has measure 0. For w ∈ ℂ: ||1+w|^{2s}−1−2s Re w| ≤ C_s|w|² (1 < 2s < 2; Taylor for |w| ≤ ½, trivial for |w| > ½). For t ≥ 0 let H(t) = (1/2π)∫|1+te^{iθ}|^{2s}dθ−1; then |H(t)| ≤ C_st² and H(t)/t² → s² for t → 0. On Ω_R (η bounded), by (F2),
 γ_{σ+x}/γ_σ = 1+½xG_2+½x²G̃+O(|x|³), G̃ = ¼G_2²−|η|²/σ³+n/(2σ²), uniformly. Hence, with ℓ(z) = 2Re(z c), c = ⟨sg+¼G_2⟩ (note x = Re z), E(z) = 1+ℓ(z)+O(r²) and
 E(z) = 1+ℓ(z)+⟨|1+zg|^{2s}−1−2sRe(zg)⟩+⟨2sRe(zg)·½xG_2⟩+½x²⟨G̃⟩+O(r³(1+⟨|g|²⟩)).
 Mean over θ: ⟨H(r|g|)⟩ = r²s²⟨|g|²⟩+o(r²) (dominated convergence); the mean of x·Re(zg) is ½r²Re g; the mean of x² is ½r². So the mean of E−1 is r²{s²⟨|g|²⟩+½sRe⟨gG_2⟩+¼⟨G̃⟩}+o(r²) = r²{⟨|sg+¼G_2|²⟩−⟨|η|²⟩/(4σ³)+n/(8σ²)}+o(r²).
 Finally log E = (E−1)−½ℓ²+O(r³), and the mean of ℓ² is 2r²|c|². ∎

## 5. The key lemma (∂̄-estimate with the gradient term)
> **Lemma 5.** For every n, s and every compact interval I ⊂ (0,∞) there is C such that for all σ ∈ I, R > 2 and K_0 as in Section 4 with m := ∫_{R−1<|η|<R}|K_0|^{2s}γ_σdλ ≤ ¼ there is K_1 as in Section 4 with Λ(K_1) ≤ C√m.

*Proof.* **5.1 Reduction.** We look for w ∈ 𝒪(Ω_R) with
     ∫_{Ω_R}| |η|²K_0−w |² |K_0|^{2s−2}γ_σdλ ≤ 4σ⟨|η|²⟩−2nσ²+C√m.                         (5.1)
 Then take K_1 = −w/(4sσ²): sg+¼G_2 = (|η|²−w/K_0)/(4σ²)−n/(4σ), so Var(sg+¼G_2) ≤ (1/16σ⁴)·(left side of (5.1)), and Λ(K_1) ≤ C√m/(16σ⁴). (|η|² is bounded on Ω_R, so K_1 has finite norm.)

**5.2 Regularisation.** Let R−½ < R′ < R, Ω′ = Ω_{R′}, 0 < ε < 1, c := 1/(4σ),
     φ = φ_ε = (1−s)log(|K_0|²+ε)+|η|²/(2σ)+(n/2)log(2πσ),   e^{−φ} = (|K_0|²+ε)^{s−1}γ_σ.
 φ is smooth on the closure of Ω′, log(|K_0|²+ε) is plurisubharmonic and ∂_j∂̄_k|η|² = ½δ_jk; so φ_{jk̄} := ∂_j∂̄_kφ satisfies (φ_{jk̄}) ≥ c·Id. ‖·‖ and <·,·> (linear in the first argument) are the norm and the scalar product of L²(Ω′,e^{−φ}dλ), also for (0,1)-forms β = Σβ_jdζ̄_j, |β|² = Σ|β_j|².
 Ω′ is a relatively compact domain in the Stein manifold X with smooth strongly pseudoconvex boundary (defining function |η|²−R′²).
 Let u = u_{ε,R′} be the solution of minimal norm of ∂̄u = α, α := ∂̄(|η|²K_0) = K_0Σ_j iη_jdζ̄_j (∂̄_jη_j = i/2). So |η|²K_0−u is holomorphic, and
     ‖u‖² = sup{2Re<α,β>−‖∂̄*β‖² : β ∈ Dom ∂̄*, ∂̄β = 0} ≤ sup{2Re<α,β>−‖∂̄β‖²−‖∂̄*β‖² : β ∈ C^∞(closure of Ω′)∩Dom ∂̄*};   (5.2)
 the first equality because ∂̄* maps Dom ∂̄*∩ker ∂̄ onto (ker ∂̄)^⊥ (closed range, (φ_{jk̄}) ≥ c), the last step by Hörmander's density lemma (such β are dense in Dom ∂̄∩Dom ∂̄* for the graph norm).
 Sources for the density lemma and for the identity in 5.3: L. Hörmander, Acta Math. 113 (1965), 89–152; S.-C. Chen, M.-C. Shaw, *Partial differential equations in several complex variables*, Lemma 4.3.2 and Proposition 4.3.1. The statements are local and the metric is flat, so they hold in (ℂ/2πℤ)ⁿ. For n = 1 β vanishes on the boundary and there is no boundary term.

**5.3 Bochner–Kodaira–Morrey.** For β ∈ C^∞(closure of Ω′)∩Dom ∂̄* (X is flat; the boundary integral of the Levi form of |η|²−R′² is ≥ 0):
     ‖∂̄β‖²+‖∂̄*β‖² ≥ Σ_{j,k}‖∂̄_kβ_j‖²+Σ_{j,k}∫φ_{jk̄}β_jβ̄_ke^{−φ} ≥ Σ_{j,k}‖∂̄_kβ_j‖²+c‖β‖².
 Put β = c^{−1}α+β′. Then 2Re<α,β>−c‖β‖² = c^{−1}‖α‖²−c‖β′‖². Since ∂̄_kα_j = i(i/2)δ_jkK_0 = −½δ_jkK_0 and c^{−1} = 4σ, ∂̄_jβ_j = ∂̄_jβ′_j−2σK_0. Dropping the terms with k ≠ j,
     2Re<α,β>−‖∂̄β‖²−‖∂̄*β‖² ≤ 4σ‖α‖²−4nσ²‖K_0‖²+Σ_jQ_j(β′_j),   Q_j(b) := 4σRe<∂̄_jb,K_0>−‖∂̄_jb‖²−c‖b‖².                     (5.3)
 (This is where the usual Hörmander estimate, which gives only 4σ‖α‖², is improved.)

**5.4 The bound for Q_j.** Let χ = χ(η) be smooth, 0 ≤ χ ≤ 1, χ = 1 for |η| ≤ R−1, χ = 0 for |η| ≥ R−½, |∇χ| ≤ 3. Then |∂̄_jχ| = ½|∂_{η_j}χ|. Put h := χK_0 (compact support in Ω′) and let 0 < θ ≤ ½.
 First, 4σRe<∂̄_jb,(1−χ)K_0> ≤ θ‖∂̄_jb‖²+(4σ²/θ)‖(1−χ)K_0‖². Let T be the closed operator b ↦ ∂̄_jb in L²(Ω′,e^{−φ}) with maximal domain. h ∈ Dom T*, T*h = −e^φ∂_j(he^{−φ}), and <∂̄_jb,h> = <b,T*h>. So
   Q_j(b) ≤ (4σ²/θ)‖(1−χ)K_0‖²+sup_b{4σRe<b,T*h>−(1−θ)‖Tb‖²−c‖b‖²} = (4σ²/θ)‖(1−χ)K_0‖²+4σ²<T*h,((1−θ)T*T+c)^{−1}T*h>.
 With the self-adjoint operator A = TT* ≥ 0: <T*h,((1−θ)T*T+c)^{−1}T*h> = <h,A((1−θ)A+c)^{−1}h> ≤ (1−θ)^{−1}<h,A(A+c)^{−1}h> ≤ (1−θ)^{−1}‖h‖²·τ_j/(τ_j+c),  τ_j := ‖T*h‖²/‖h‖²,
 by Jensen's inequality for the concave function t/(t+c) and the spectral measure of h (h ∈ Dom A^{1/2} = Dom T*).
 As h has compact support, [∂̄_j,T*] = φ_{jj̄} gives ‖T*h‖² = ∫φ_{jj̄}|h|²e^{−φ}+‖∂̄_jh‖² = c‖h‖²+δ_j(ε)+‖(∂̄_jχ)K_0‖²,
     δ_j(ε) := (1−s)∫∂_j∂̄_jlog(|K_0|²+ε)|h|²e^{−φ} = (1−s)∫χ²·ε|∂_jK_0|²|K_0|²(|K_0|²+ε)^{s−3}γ_σdλ.
 **The zeros of K_0 do not contribute:** δ_j(ε) → 0 for ε → 0. Indeed the integrand tends to 0 where K_0 ≠ 0 and is at most |∂_jK_0|²|K_0|^{2s−2} on the compact set supp χ; this function is locally integrable, because s²|∂_jK_0|²|K_0|^{2s−2} is the density of the absolutely continuous part of the positive measure ∂_j∂̄_j|K_0|^{2s}.
 For τ ≥ c: τ/(τ+c) ≤ ½+(τ−c)/(4c) = ½+σ(τ−c). Hence, for every b,
     Q_j(b) ≤ (4σ²/θ)‖(1−χ)K_0‖²+(4σ²/(1−θ))[½‖h‖²+σδ_j(ε)+σ‖(∂̄_jχ)K_0‖²].                         (5.4)

**5.5 Conclusion of the proof of Lemma 5.** ‖α‖² ≤ ⟨|η|²⟩ and ‖h‖² ≤ 1, ‖(1−χ)K_0‖² ≤ m, Σ_j‖(∂̄_jχ)K_0‖² ≤ (9/4)m, because (|K_0|²+ε)^{s−1} ≤ |K_0|^{2s−2}; and ‖K_0‖² → ∫_{Ω′}|K_0|^{2s}γ_σdλ for ε → 0, which tends to 1 for R′ → R. Insert (5.4) with θ = √m (θ → 0 if m = 0) into (5.3), (5.2):
     ‖u_{ε,R′}‖² ≤ 4σ⟨|η|²⟩−4nσ²‖K_0‖²+4nσ²m/θ+(2nσ²)/(1−θ)+(4σ³/(1−θ))(Σδ_j(ε)+(9/4)m) ≤ 4σ⟨|η|²⟩−2nσ²+C√m+o(1),
 where o(1) → 0 if first ε → 0 and then R′ → R; choose ε = ε(R′) such that this error is ≤ R−R′, and one sequence R′ → R. On a compact set Q ⊂ Ω_R the weights (|K_0|²+ε)^{s−1}γ_σ are ≥ c_Q > 0; so along a sequence u_{ε,R′} → u weakly in L²_loc(Ω_R), ∂̄u = ∂̄(|η|²K_0), w := |η|²K_0−u ∈ 𝒪(Ω_R).
 For fixed Q and ε_0: ∫_Q|u|²(|K_0|²+ε_0)^{s−1}γ_σ ≤ liminf∫_Q|u_{ε,R′}|²(|K_0|²+ε_0)^{s−1}γ_σ ≤ liminf‖u_{ε,R′}‖² ≤ 4σ⟨|η|²⟩−2nσ²+C√m. Let ε_0 → 0, Q ↑ Ω_R: this is (5.1). ∎

## 6. Proof of Theorem W3
Let I = [σ_1,σ_2] ⊂ (0,∞), f ≠ 0 a trigonometric polynomial, ϕ_R := log N*_{·,R}(f), ϕ := ϕ_∞.
**6.1 Continuity.** For R < ∞ and σ, σ̃ ∈ I the quotient γ_σ̃/γ_σ is 1+O_R(|σ−σ̃|) on Ω_R; so ϕ_R is Lipschitz on I.
**6.2 R → ∞.** Restriction to Ω_R gives N*_{σ,R} ≥ N*_σ, and N*_{σ,R} decreases in R. Let σ_j → σ in I, R_j → ∞ and let K_j be extremal for N*_{σ_j,R_j}(f). By (F1) a subsequence converges locally uniformly to K ∈ 𝒪(X), and <f,K> = lim N*_{σ_j,R_j}(f). Moreover liminf N*_{σ_j}(f) ≥ N*_σ(f):
 trigonometric polynomials K̃ are dense in the space with norm N_{σ,∞} (Fejér means in y), and N_{σ_j,∞}(K̃) → N_{σ,∞}(K̃) for them. By Fatou N_{σ,∞}(K) ≤ 1. Hence N*_σ(f) ≥ <f,K> ≥ N*_σ(f): so N*_{σ_j,R_j}(f) → N*_σ(f). In particular ϕ_R → ϕ pointwise on I.
 *No mass near the boundary* (the extremal function is unique up to a unimodular factor, since p′ > 1; the proof works for any choice): let m_R(σ) be the mass of |K|^{p′}γ_σ in R−1 < |η| < R for an extremal K of N*_{σ,R}(f). Then sup_{σ∈I}m_R(σ) → 0. Otherwise there are σ_j → σ, R_j → ∞ and extremals K_j with mass ≥ δ > 0 there; for fixed Q = Ω_{R_0} the mass of K_j in Q is ≤ 1−δ, so N_{σ,∞}(K)^{p′} ≤ 1−δ for the limit K, while <f,K> = N*_σ(f) > 0. This contradicts the definition of N*_σ(f).
**6.3 Convexity.** Let R be large, σ_0 an interior point of I, K_0 an extremal of N*_{σ_0,R}(f) (N_{σ_0,R}(K_0) = 1), m = m_R(σ_0) ≤ ¼, K_1 from Lemma 5, K_z = K_0+zK_1. For small |z|: <f,K_z> = <f,K_0>+z<f,K_1> ≠ 0, and
     ϕ_R(σ_0+Re z) ≥ log|<f,K_z>| − (1/p′)log E(z).
 Average over |z| = r: the first term is harmonic; by Lemmas 4 and 5
     (1/2π)∫ϕ_R(σ_0+r cosθ)dθ ≥ ϕ_R(σ_0) − (C/p′)√m_R(σ_0)·r² − o(r²).
 Let B_R := (4C/p′)·sup_I m_R^{1/2}+1/R and ψ_R(σ) := ϕ_R(σ)+B_Rσ². The mean of (σ_0+r cosθ)² is σ_0²+r²/2, so liminf_{r→0}r^{−2}[mean of ψ_R(σ_0+r cosθ) − ψ_R(σ_0)] > 0 at every interior point σ_0 of I.
 A continuous function on I with this property is convex: otherwise ψ_R minus some affine function has, on some subinterval, an interior maximum point, and there the bracket is ≤ 0.
 B_R → 0 for R → ∞ (6.2), so ϕ = lim ψ_R is convex on I. I was arbitrary. ∎

## 7. Proof of Theorem W1
Let ‖f‖_p = 1, k = Re∫|f|^{p−2}f̄(−Δf). By Theorem W3 ϕ(σ) = log N*_σ(f) is convex on (0,∞). By Lemma 1 ϕ ≤ 0; by Lemma 2 ϕ(σ) ≥ −(p/2)kσ+O_f(σ²), σ → 0. So ϕ(0+) = 0, ϕ′(0+) ≥ −(p/2)k and by convexity ϕ(σ) ≥ −(p/2)kσ for ALL σ > 0.
Lemma 3: ϕ(σ) ≤ log C_f−(p′/2)dσ. Divide by σ and let σ → ∞: (p′/2)d ≤ (p/2)k, i.e. k ≥ (p′/p)d = d/(p−1). ∎

## 8. Proof of Corollary W2
Let ξ_{ji} = √2cosθ_{ji} (1 ≤ j ≤ n, 1 ≤ i ≤ M) on the torus 𝕋^{nM}: independent, bounded, mean 0, variance 1. For k ≤ M put h_k^M(θ_j) = M^{−k/2}k!Σ_{i_1<…<i_k}ξ_{ji_1}⋯ξ_{ji_k}. By Newton's identities h_k^M is a fixed polynomial in the normalised power sums M^{−l/2}Σ_iξ_{ji}^l, l ≤ k;
 for M → ∞ the first one tends in law to a standard Gaussian G_j, the second one to 1, the others to 0, with all moments bounded. So (h_k^M(θ_j))_{j,k} → (H_k(G_j))_{j,k} in law, with convergence of all moments (H_k monic).
 For f = Σc_α∏_jH_{α_j}(x_j), |α| ≥ d, put F_M = Σc_α∏_jh^M_{α_j}(θ_j). Every term is a sum of products of |α| cosines of DIFFERENT variables, so its frequencies m satisfy |m|² = |α| ≥ d and −ΔF_M = Σ|α|c_α∏_jh^M_{α_j}. Theorem W1(a) for F_M and M → ∞ give the corollary (|F_M|^{p−2}F̄_M(−ΔF_M) is uniformly integrable). ∎

*Functions on ℝⁿ.* Let f be a Schwartz function whose spectrum is compact and contained in {|ξ|² ≥ d}. For L > 0 let f_L(y) = Σ_{k∈ℤⁿ}f(L(y+2πk)). Its Fourier coefficients are, up to a constant factor, L^{−n}f̂(m/L). So f_L is a trigonometric polynomial with frequencies |m|² ≥ dL². Theorem W1(a) for f_L, divided by L², gives (a) for f in the limit L → ∞ (Riemann sums). For a general Schwartz function with spectrum in {|ξ|² ≥ d} cut off the spectrum smoothly for large |ξ| and pass to the limit. (b) follows as on the torus. ∎

## 9. Remarks
1. The constant 1/(p−1) is best possible in flat space (all n together); a complete proof is in `audit_hostile_W.md`, Section 3.3. In Gauss space the best constant lies in [1/(p−1), 2/p]; the upper bound is Theorem 5 of B. Cortooms, *Almost linear heat smoothing on the Hamming cube for exponents at least two*, preprint 2612.03357v2 (17 December 2026), whose example is on the Gaussian line. For p → ∞ both numbers tend to 0, as they must.
2. Where p > 2 is used: s = p′/2 < 1 makes (1−s)log|K_0|² plurisubharmonic. For p = 2 (s = 1) N*_σ(f) = ‖e^{σΔ}f‖_2, and (5.1) is an equality without the error term.
3. Why no logarithm: the weight |K_0|^{2s−2} is built from the extremal function itself, and the current of its zeros is multiplied by |K_0|^{2s} = 0 (Section 5.4). For any other weight one gets the deficit E tr𝓥/(4σ) of notes_P 37–38 and one logarithm.
4. The method is static and dual: no functional of P_tf, no window T, no selection of points; f enters only linearly.
5. Relation to known results: the step from the L²-weighted estimate to exponents p′ < 2 is the infinitesimal form of the iteration of Berndtsson–Păun for L^{p}-extension, 0 < p ≤ 2; the use of ∂̄-estimates for convexity goes back to Berndtsson's theorem on the curvature of direct images.
6. Credits (hostile audit, Section 5). *Flat space with a constant that depends on n:* F. Planchon, C. R. Acad. Sci. Paris 330 (2000), 21–23; R. Danchin, Comm. PDE 26 (2001), 1183–1233, Lemma A.5; D. Li, Math. Res. Lett. 20 (2013), 933–945. *Interpolation on a proper subspace* is not available in general; for the tails it would give the rate 2d/p in flat space, which is false for p > 2 (Remark 1). (The audit quotes for this a remark in P. Cattiaux, A. Guillin, C. Roberto, Electron. Commun. Probab. 15 (2010), 270–280; the integrator did not find it in the versions on arXiv and HAL.) *Lemma 2* is a flat relative of complex hypercontractivity (Weissler, Epperson; S. Janson, J. Funct. Anal. 151 (1997), 270–280). *Convexity:* B. Berndtsson, Ann. of Math. 169 (2009), 531–560; B. Berndtsson, M. Păun, Duke Math. J. 145 (2008), 341–378; for rotation invariant Gaussian weights S. Janson, J. Peetre, R. Rochberg, Rev. Mat. Iberoam. 3 (1987), 61–138. *Section 8* follows S. Heilman, P. Ivanisvili, arXiv:2612.36345, Section 2.

## 10. Numerical checks
`lem1.py`: n = 1, p = 3, 4, σ = .05, .2, .6, random K_0 of degree 3 with up to 6 zeros in |η| < 2√σ: min over K_1 of Λ is between −1.73 and −0.055 (never positive). `dc4.py`: log N*_σ(f) for n = 1, about 150 random f, p = 2.5, 3, 4, 6, 12: second differences ≥ 0 up to the error of the solver.
`lem2.py`: n = 2, p = 3, 4, σ = .1, .3, random K_0 (9 frequencies, not a product): min_{K_1}Var(sg+¼G_2) is smaller than ⟨|η|²⟩/4σ³−n/8σ² in all 12 cases, by 0.08 to 0.24 (values about 5 to 36).
