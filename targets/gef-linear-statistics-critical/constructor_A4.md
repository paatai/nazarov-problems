Curated by Paata Ivanisvili

# N078, t ≍ r: exactly when the rate function has a linear part, and smoothness of p on (−2/π,0)

Third addition to `constructor_A.md` (unchanged), after `constructor_A2.md` and `constructor_A3.md`. Constructor A, 22 December 2026 (Pacific time). Notation and numbering continue those files; "Section n" without a file name means a section of `constructor_A.md`.

**Status: PROVED (awaiting audit).** Theorem 10, Corollary 11, Theorem 12, Corollary 13. Used from the earlier files: Theorem 1, Lemmas 1, 3, Proposition 7(a), (4.1), (6.2), (6.3); Theorem 4(a); Lemma 18(a) and Theorem 7 with their proofs. *Black box:* Hörmander's L² theorem for ∂̄ on ℂ^n.

*What this settles.* `constructor_A2.md` left a gap between the sufficient and the necessary condition for κ_c < ∞. The gap is closed: the logarithmic integral decides.

---

## 1. Claims

> **Theorem 10.** There is an absolute constant C with p'_±(s) ≥ −C(1+log(1/(1+πs/2))) for −2/π < s < 0. (By Theorem 7, p'_±(s) ≤ ½log(1+πs/2).)
>
> **Corollary 11 (sharp criterion).** Let h satisfy condition (A) of Theorem 6. Then κ_c < ∞ if and only if
>  ∫_{Δh<−A_+/2}log(A_+/(A_++Δh))dA < ∞.
> If this holds, J_+(κ) = 4κ/A_+−P_+(4/A_+) for κ ≥ κ_c, and J_+'(κ) < 4/A_+ for κ < κ_c. If it does not hold, J_+'(κ) < 4/A_+ for every κ > 0. In particular κ_c < ∞ if there are α > 0 and C with |{−Δh ≥ A_+−x}| ≤ Cx^α for small x > 0; for example, if h ∈ C²_0 and −Δh is real-analytic in a neighbourhood of the set where it attains its maximum and this set has area 0.
>
> **Theorem 12.** p is continuously differentiable on (−2/π,0), and p' is locally Lipschitz there.
>
> **Corollary 13.** Let h satisfy (A) and let |{Δh = c}| = 0 for every c > 0. Then J_+ is strictly convex on (0,κ_c). So J_+ is C¹ on (0,∞), strictly convex on (0,κ_c) and, if κ_c < ∞, affine on [κ_c,∞).

*Idea of Theorem 10.* −p'(s) is the mean depth d of a typical point under the tilted law of slope s. The mean of |F̂|² under this law is τ = 1+πs/2 (Theorem 7). So d can be much larger than log(1/τ) only if |F̂|² is carried by rare peaks of relative height ≫ log(1/τ). The tilted law has a plurisubharmonic potential, and for functions invariant under multiplication by e^{iφ} Hörmander's theorem is a variance inequality of Brascamp–Lieb type. It shows that relative heights at distance R have exponential moments of size R^C, as for a two-dimensional free field, and that peaks are present in every disc of radius τ^{−3}.

## 2. The variance inequality
**Lemma 22.** Let V ∈ C²(ℂ^n) be real, V(e^{iφ}ζ) = V(ζ), (V_{jk̄}) ≥ c_0·1 with c_0 > 0, V_{jk̄} = ∂²V/∂ζ_j∂ζ̄_k, and let ν be the probability with density proportional to e^{−V}. Let f ∈ C¹(ℂ^n) ∩ L²(ν) be real, f(e^{iφ}ζ) = f(ζ). Then
 Var_ν(f) ≤ E_νS, S(ζ) = sup_{v∈ℂ^n}{2ReΣ_jv_j∂f/∂ζ_j−Σ_{j,k}V_{jk̄}v_jv̄_k}.
*Proof.* S is the square of the length of ∂̄f in the metric (V_{jk̄})^{−1}. Let E_νS < ∞. By Hörmander's theorem (L. Hörmander, Acta Math. 113 (1965) 89–152; in this form J.-P. Demailly, Ann. Sci. École Norm. Sup. 15 (1982) 457–511) there is u with ∂̄u = ∂̄f and E_ν|u|² ≤ E_νS. Then f−u is holomorphic and in L²(ν). Let Π be the orthogonal projection of L²(ν) onto its closed subspace of holomorphic functions. ν and f are invariant under ζ ↦ e^{iφ}ζ, so Πf is an invariant entire function on ℂ^n, hence a constant, namely E_νf. Since f−Πf is the element of least norm in f+{holomorphic functions}, Var_ν(f) = E_ν|f−Πf|² ≤ E_ν|u|². ∎

(For V = |ζ|², f = |ζ|², n = 1 there is equality: both sides are 1.)

## 3. Application to log|F|
Fix ε ∈ (0,1]. For a bounded Borel function β_* ≥ 0 with bounded support let Q = Q_{β_*} be the law with density proportional to exp(−∫β_*ψ_ε(F̂)dA) with respect to P. For a polynomial v put v̂ = ve^{−|z|²/2}, and let
 r = r_v = F̂‾v̂/(|F̂|²+ε²), ρ = ε²/(2(|F̂|²+ε²)²), θ_ε = |F̂|²/(|F̂|²+ε²), 𝒟F̂ = (F'−z̄F)e^{−|z|²/2}, dm = (½Δψ_ε(F̂)+θ_ε)dA.
A direct computation (with r = F̄v/(|F|²+ε²e^{|z|²})) gives
 (3.1) ∂̄r = 2ρv̂(𝒟F̂)‾, dm = 2ρ|𝒟F̂|²dA ≥ 0, |r| ≤ |v̂|e^{−ψ_ε(F̂)}, |r| ≤ |v̂|/(2ε).
(As ε → 0, m tends to π times the counting measure of the zeros of F.)

In this section F may be replaced by its Taylor polynomial with n terms, F_n = Σ_{k<n}ζ_kz^k/√k!. Since ψ_ε ≥ log ε, the densities are bounded uniformly in n, and all expectations below converge as n → ∞; so it is enough to prove the bounds for F_n, and we do not distinguish F_n and F. The law Q on ℂ^n has density proportional to e^{−V}, V(ζ) = |ζ|²+∫β_*ψ_ε(F̂)dA, V ∈ C^∞. With v = Σv_kz^k/√k! we have |v|² = π^{−1}∫|v̂|²dA and
 (3.2) ΣV_{jk̄}v_jv̄_k = π^{−1}∫|v̂|²dA+∫β_*ρ|v̂|²dA, 2ReΣv_j∂_j∫wψ_ε(F̂)dA = Re∫wr dA.
So Lemma 22 applies to all f = ∫wψ_ε(F̂)dA, w real, bounded, with bounded support.

**Lemma 23.** (a) Let ψ : ℂ → ℂ be Lipschitz with compact support, w = −∂̄ψ real-valued, and β_* ≥ β_− > 0 on supp ψ. Then Var_Q(∫wψ_ε(F̂)dA) ≤ (2β_−)^{−1}E_Q∫|ψ|²dm.
(b) Let R_1 > 0, N = π^{−1}∫_{D(0,R_1)}|F̂|²dA, f = log(1+N). Then log E_Qexp(λ(f−E_Qf)) ≤ λ² for all λ ≤ ½. Consequently P_Q{f ≤ E_Qf−y} ≤ e^{−y²/4} for y ≥ 0, and E_Qf ≥ 2log E_Q√(1+N)−½.
*Proof.* (a) By (3.1) and integration by parts Re∫wr = Re∫ψ∂̄r = Re∫2ρψv̂(𝒟F̂)‾ ≤ 2(∫β_*ρ|v̂|²)^{1/2}(∫β_−^{−1}ρ|𝒟F̂|²|ψ|²)^{1/2}. So S ≤ β_−^{−1}∫ρ|𝒟F̂|²|ψ|²dA = (2β_−)^{−1}∫|ψ|²dm. (b) N = ⟨Tζ,ζ⟩ with a Hermitian matrix T, 0 ≤ T ≤ 1. The complex Hessian of f is ≥ 0 and ≤ T/(1+N) ≤ 1, and |∂̄f|² = |Tζ|²/(1+N)² ≤ N/(1+N)² ≤ 1. For t ≤ ½ let Q_t be the law with density proportional to e^{tf} with respect to Q; its potential V−tf has complex Hessian ≥ 1−max(t,0) ≥ ½. By Lemma 22 Var_{Q_t}(f) ≤ 2. As d²/dt² log E_Qe^{tf} = Var_{Q_t}(f), the first claim follows. Take λ = −y/2, and λ = ½. ∎

## 4. Monotonicity and bulk limits
**Lemma 24.** Let 0 ≤ w ≤ w' be bounded Borel functions with bounded supports, z ∈ ℂ, a ≥ 0 bounded Borel with bounded support. Then
(i) E_{Q_{w'}}ψ_ε(F̂(z)) ≤ E_{Q_w}ψ_ε(F̂(z)); (ii) E_{Q_{w'}}|F̂(z)|² ≤ E_{Q_w}|F̂(z)|² ≤ 1;
(iii) E_{Q_{w'}}exp(−∫aψ_ε(F̂)dA) ≥ E_{Q_w}exp(−∫aψ_ε(F̂)dA); (iv) E_{Q_w}Φ ≤ E_PΦ for every plurisubharmonic function Φ ≥ 0 of finitely many of the variables F̂(z), z ∈ ℂ, and ζ_k, k ≥ 0, and for Φ = N².
*Proof.* (iii) is Lemma 18(a) for ψ_ε instead of ψ_0, which is what is proved in Section 2 of `constructor_A3.md` before the limit ε ↓ 0. (i) follows from (iii) by differentiation at a = 0. (ii) In the notation of that section let V_0 = F̂(z) be one of the variables, with weight 0. E_{Q_w}|V_0|² = ∫(Γ_u)_{00}ϱ_w(u)du, and (Γ_u)_{00} is non-increasing in each u_i, since ∂_{u_i}(Γ_u)_{00} = −|(Γ_u)_{0i}|². So its derivative in w_i is ½Cov_{ϱ_w}((Γ_u)_{00},log u_i) ≤ 0 by the FKG inequality. (iv) Q_w is a mixture of the laws P_u (Section 2 of `constructor_A3.md`; the variables of Φ are added to V with weight 0). For fixed u the vector V under P has the law of V'+Y, V' with the law P_u, Y independent, with a law invariant under e^{iφ}; so EΦ(V') ≤ EΦ(V). N² is a limit of such functions. ∎

Let 1/π ≤ β < 2/π, τ = 1−πβ/2 ∈ (0,½]. For bounded open D let Q^D = Q_{β1_D}, η^D(z) = E_{Q^D}ψ_ε(F̂(z)), V^D(z) = E_{Q^D}|F̂(z)|². The law of |F̂| is invariant under translations. By Lemma 24(i),(ii), η^{D(0,x)}(0) and V^{D(0,x)}(0) are non-increasing in x; let η_∞ ≥ log ε and V_∞ be their limits. If D(z,x) ⊂ D ⊂ D(z,y), then η^{D(0,y)}(0) ≤ η^D(z) ≤ η^{D(0,x)}(0), and the same for V. Hence
 (4.2) η^D(z) ≥ η_∞ and V^D(z) ≥ V_∞ for all D and z; η^D(z) → η_∞ as dist(z,ℂ∖D) → ∞.
In the notation of Section 6 of `constructor_A3.md`, for D = D(0,ϱ), (b_ϱ^ε)'(−β) = |D|^{−1}∫_Dη^DdA+γ/2 → η_∞+γ/2.
For R ≥ 1 let w_R(ξ) = (4/(πR²))(1−|ξ|²/R²)_+³. Then w_R ∈ C², ∫w_R = 1, sup w_R = 4/(πR²), ∫_{|ξ|<x}w_R = 1−(1−x²/R²)_+⁴. Let f_R(z) = ∫w_R(ξ−z)ψ_ε(F̂(ξ))dA(ξ).

**Lemma 25.** With absolute constants C: (i) V_∞ ≥ τ. (ii) −η_∞ ≤ C/τ. (iii) Let D = D(0,ϱ), |z| < ϱ, R ≥ 1. Then E_{Q^D}exp(−¼τR²f_R(z)) ≤ e^{CR²}. If τR² ≥ 1, E_{Q^D}(f_R(z))_−² ≤ C/τ².
*Proof.* (i) Let s = −β in Section 6 of `constructor_A3.md`. For a > 0, ψ_ε(e^av) ≤ a+ψ_ε(v), so for s < 0 the term with ν is not needed in (6.6) with s' = s, and 0 ≥ a(s+2n/|D|)−(e^{2a}−1)y−|s|(e^a−1)ω/(2ε). Let ϱ → ∞, then a → 0: liminf y ≥ τ/π, where |D|y = E_{Q^D}Σ_{k<n}|ζ_k|² = π^{−1}∫_ℂE_{Q^D}|F̂_<|²dA. By Lemma 24(iv), E_{Q^D}|F̂_<(z)|² ≤ E_P|F̂_<(z)|² = P{Poisson(|z|²) < n}, so the part |z| ≥ ϱ contributes to ∫_ℂ at most πn−π∫_0^{ϱ²}P{Poisson(x) < n}dx = o(ϱ²). On D, |F̂_<|² ≤ (1+δ)|F̂|²+(1+δ^{−1})|F̂_≥|² and E_{Q^D}∫_D|F̂_≥|²dA → 0 (as in (6.5)). So liminf_{ϱ→∞}|D|^{−1}∫_DV^DdA ≥ τ. Since V^D(z) ≤ V^{D(0,x)}(0) if dist(z,ℂ∖D) ≥ x, and V^D ≤ 1, V^{D(0,x)}(0) ≥ τ for every x.
(ii) By convexity (b_ϱ^ε)'(−β) ≥ (b_ϱ^ε(−β)−b_ϱ^ε(−2/π))/((2/π)τ). As ϱ → ∞, b_ϱ^ε(−β) → p_ε(−β) ≥ −βm_1, b_ϱ^ε(−2/π) → p_ε(−2/π) ≤ p(−2/π) ≤ C by (4.1) and Theorem 4(a).
(iii) Let a_z = ¼τR²w_R(·−z) ≤ τ/π. For ϱ' > R put j(ϱ') = log E_{Q^{D(0,ϱ')}}exp(−∫a_0ψ_ε(F̂)dA). By Lemma 24(iii) and translation invariance, the left side of the claim is ≤ e^{j(2ϱ)} (if 2ϱ ≤ R enlarge the disc). Choose M ≥ cϱ'²/R² points z_i ∈ D(0,ϱ') with mutual distances ≥ 2R. With D' = D(0,2ϱ') ⊃ D(z_i,ϱ'), Lemma 24(iii), applied to the successive addition of a_{z_1},a_{z_2},…, gives
 M·j(ϱ') ≤ Σ_ilog E_{Q_{β1_{D'}+a_{z_1}+…+a_{z_{i−1}}}}exp(−∫a_{z_i}ψ_ε(F̂)) = log(E exp(−∫(β1_{D'}+Σa_{z_i})ψ_ε(F̂))/E exp(−β∫_{D'}ψ_ε(F̂))).
Here β1_{D'}+Σa_{z_i} ≤ β'1_{D'}, β' = β+τ/π = (2/π)(1−τ/2). By Jensen's inequality and Lemma 24(iii) with w = 0 the numerator is ≤ e^{Cϱ'²}E exp(−β'∫_Kψ_ε(F̂)), K a square of side 4ϱ' that contains D', and this is ≤ exp(Cϱ'²+|K|p(−β')) ≤ e^{Cϱ'²} by (4.1) and Theorem 4(a); the denominator is ≥ e^{−Cϱ'²}. So j(ϱ') ≤ CR². By Markov's inequality P_{Q^D}{−f_R(z) ≥ y} ≤ exp(CR²−¼τR²y), which gives the last claim. ∎

## 5. Proof of Theorem 10
Let 0 < τ ≤ τ_0, τ_0 a small absolute constant, D = D(0,ϱ), Q = Q^D. We show
 (5.1) η_∞ ≥ −C log(1/τ)−C, C absolute (independent of ε).

**Step 1 (relative heights).** *For fixed ε, β and R ≥ 8 and all sufficiently large ϱ: E_Q[|F̂(z)|²e^{−2f_R(z)}] ≤ CR^C for |z| ≤ R.*
Let w = w_4(·−z)−w_R(·−z), f_w = ∫wψ_ε(F̂)dA = f_4(z)−f_R(z), x = |ζ−z|, M(x) = ∫_{|ξ|<x}(w_4−w_R)dA = (1−x²/R²)_+⁴−(1−x²/16)_+⁴, ψ(ζ) = −M(x)/(π(ζ−z)). Then ∂̄ψ = −w, ψ ∈ C², ψ = 0 for x ≥ R, 0 ≤ M ≤ min(1,Cx²), |∇ψ| ≤ C. Let G = |ψ|² = M²/(π²x²) ∈ C². ∫G dA = (2/π)∫_0^RM²x^{−1}dx ≤ C+log R.
For t ∈ [0,2] let Q_t be the law with density proportional to e^{tf_w} with respect to Q. It is Q_{β_t}, β_t = β1_D−tw, and β_t ≥ β−2/(4π) ≥ 1/(2π) on D. Let η_t(ζ) = E_{Q_t}ψ_ε(F̂(ζ)) and
 A_t = E_{Q_t}∫G dm = ½∫ΔG·η_tdA+∫G·E_{Q_t}θ_εdA.
By Lemma 23(a), Var_{Q_t}(f_w) ≤ πA_t. Let Ψ = ∫ΔG·ψ_ε(F̂)dA. Since ΔG = −∂̄(−4∂G), −4∂G is Lipschitz with support in {x ≤ R}, and |4∂G|² ≤ 64|∇ψ|²|ψ|² ≤ C_1G, Lemma 23(a) also gives Var_{Q_t}(Ψ) ≤ πC_1A_t. Now d/dt∫ΔG·η_tdA = Cov_{Q_t}(Ψ,f_w), so
 A_t ≤ ∫G dA+½∫ΔG·η_0dA+½π√C_1∫_0^tA_{t'}dt'.
As ∫ΔG dA = 0, ∫ΔG·η_0 = ∫ΔG·(η^D−η_∞)dA → 0 as ϱ → ∞, by (4.2). By Gronwall's inequality A_t ≤ C(1+log R) for t ∈ [0,2] and large ϱ. Therefore
 log E_Qe^{2f_w} = 2E_Qf_w+∫_0^2(2−t)Var_{Q_t}(f_w)dt ≤ 2∫w(η^D−η_∞)dA+C(1+log R) ≤ C(1+log R) for large ϱ.
Finally, by subharmonicity of log|F|², log|F̂(z)|² ≤ ∫w_4(ξ−z)(log|F̂(ξ)|²+|ξ−z|²)dA(ξ) ≤ 2f_4(z)+16.

**Step 2 (peaks).** *Let R_1 = τ^{−3} and N = π^{−1}∫_{D(0,R_1)}|F̂|²dA. Then P_Q{N < 1} ≤ τ^8 if ϱ > R_1.*
By (4.2) and Lemma 25(i) E_QN ≥ τR_1². By Lemma 24(iv) E_QN² ≤ E_PN² ≤ R_1⁴+R_1² ≤ 2R_1⁴. By Hölder's inequality E_Q√N ≥ (E_QN)^{3/2}(E_QN²)^{−1/2} ≥ τ^{3/2}R_1/√2 = τ^{−3/2}/√2. By Lemma 23(b), f = log(1+N) has E_Qf ≥ 3log(1/τ)−2, and P_Q{N < 1} = P_Q{f < log 2} ≤ exp(−¼(3log(1/τ)−3)²) ≤ τ^8.

**Step 3 (comparison of centres).** Let R = τ^{−8}. For |z| ≤ R_1, |f_R(z)−f_R(0)| ≤ CR_1R^{−3}∫_{D(0,2R)}|ψ_ε(F̂)|dA. As ψ_ε(v) ≤ |v|, E_Q|ψ_ε(F̂(ζ))| = 2E_Q(ψ_ε(F̂(ζ)))_+−η^D(ζ) ≤ 2−η_∞ ≤ C/τ by (4.2) and Lemma 25(ii). So E_Qsup_{|z|≤R_1}|f_R(z)−f_R(0)| ≤ CR_1/(Rτ) = Cτ⁴.

**Step 4 (conclusion).** By Step 1, E_Q∫_{D(0,R_1)}|F̂(z)|²e^{−2f_R(z)}dA ≤ τ^{−C_2} for large ϱ. Let 𝓔 be the event that N ≥ 1, that this integral is ≤ τ^{−C_2−4}, and that the supremum in Step 3 is ≤ 1. Then P_Q(𝓔^c) ≤ Cτ⁴. On 𝓔
 π ≤ ∫_{D(0,R_1)}|F̂|²dA ≤ τ^{−C_2−4}e^{2f_R(0)+2}, so f_R(0) ≥ −C log(1/τ).
By Lemma 25(iii) and the Cauchy–Schwarz inequality E_Q(f_R(0))_− ≤ C log(1/τ)+(C/τ²)^{1/2}(Cτ⁴)^{1/2} ≤ C log(1/τ)+C. Hence ∫w_Rη^DdA = E_Qf_R(0) ≥ −C log(1/τ)−C; let ϱ → ∞ and use (4.2). This is (5.1).

**Step 5 (ε → 0).** By Lemma 24(i) η_∞ is non-increasing in β, so η_∞ ≥ −C(1+log(1/τ)) for all τ ∈ (0,½]. For −2/π < s_1 < s_2 ≤ −1/π, p_ε(s_1)−p_ε(s_2) = −lim_{ϱ→∞}∫_{s_1}^{s_2}(b_ϱ^ε)'(s)ds ≤ C∫_{s_1}^{s_2}(1+log(1/(1+πs/2)))ds. By (6.3) the same holds for p. So −p'_±(s) ≤ C(1+log(1/(1+πs/2))) for −2/π < s < −1/π, and for −1/π ≤ s < 0 we have |p'_±(s)| ≤ |p'_−(−1/π)| ≤ C by convexity and p' ≤ 0. ∎

## 6. Proof of Corollary 11
Let g = Δh, θ_1 = 4/A_+, v = A_++g ≥ 0. By Section 11, κ_c = ∫(g/2π)m dA with (g/2π)m ≥ 0, m = lim_{θ↑θ_1}m_θ^−. On {g ≥ 0} the integrand is ≤ C g(1+log(2+g)) with C = C(h) (p'_±(s) ≤ C(1+log(2+s)) for s ≥ 0, since p is convex and p(s) ≤ C(1+χ(s)) by Lemma 20), hence integrable. On {g < 0}, 1+(π/2)(θ_1g/2π) = v/A_+; so by Theorems 7 and 10
 ½log(A_+/v) ≤ |m| ≤ C(1+log(A_+/v)).
Since |g| ≤ A_+ on {g < 0}, and log(A_+/v) ≤ log 2 where −A_+/2 ≤ g < 0, κ_c < ∞ if and only if ∫_{g<−A_+/2}log(A_+/v)dA < ∞. The statements on J_+ are Corollary 8(a) and Theorem 3(a) (whose proof uses only that P_+ is convex). If |{v ≤ x}| ≤ Cx^α for x ≤ x_0, then ∫_{v≤x_0}log(1/v)dA = ∫|{v ≤ min(x_0,e^{−y})}|dy < ∞ (integral over y > 0, x_0 ≤ 1), and log(1/v) is bounded on {v > x_0}. *Example.* K = {v = 0} is compact, v is real-analytic near K, |K| = 0. By Łojasiewicz's inequality v ≥ c·dist(·,K)^m near K, and K is a compact analytic set of dimension ≤ 1, so |{dist(·,K) < δ}| ≤ Cδ. Hence |{v ≤ x}| ≤ Cx^{1/m} for small x. ∎

## 7. Proof of Theorem 12 and Corollary 13
Let I ⊂ (−2/π,0) be a compact interval; constants C(I) depend on I only. Let s = −β ∈ I, τ = 1−πβ/2, D = D(0,ϱ), Q = Q^D (Lemma 24 and Lemma 25(iii), with their proofs, hold for all 0 < β < 2/π), X = ∫_Dψ_ε(F̂)dA. We show
 (7.1) (b_ϱ^ε)''(s) = |D|^{−1}Var_Q(X) ≤ C(I)+C(I,ε)/ϱ.
Then second differences of b_ϱ^ε with step x are ≤ (C(I)+C(I,ε)/ϱ)x²; let ϱ → ∞, then ε → 0: p(s+x)+p(s−x)−2p(s) ≤ C(I)x² on I. A convex function with this property is C^{1,1} on I.
By Lemma 22 and (3.2) Var_Q(X) ≤ E_QS, S = sup_v{Re∫_Dr dA−π^{−1}∫|v̂|²dA−β∫_Dρ|v̂|²dA}. Let R = R(I) ≥ 4 be fixed below, D_− = D(0,ϱ−2R), λ = 1_D−∫_{D_−}w_R(·−z)dA(z). Then 0 ≤ λ ≤ 1, and λ = 0 outside a set of area ≤ 6πRϱ.

*Good circles.* Let z ∈ D_−, U(ξ) = ψ_ε(F̂(z+ξ))+½|ξ|². e^{2U} = |F_z|²+ε²e^{|ξ|²}, F_z(ξ) = F(z+ξ)e^{−ξz̄−|z|²/2}, is a sum of squares of moduli of entire functions, so U is subharmonic. Let M_* = max_{|ξ|≤6R}U, v_* = M_*−U ≥ 0, I_* = ∫w_Rv_*dA ≤ M_*−f_R(z), μ = (1/2π)ΔU ≥ 0. In D(0,6R), v_* = ∫g(·,a)dμ(a)+h_0, g the Green function, h_0 ≥ 0 harmonic. There is ξ_0 ∈ D(0,R) with v_*(ξ_0) ≤ I_*. As in the proof of Lemma 14 (Harnack's inequality), for |ξ| ≤ 2R
 v_*(ξ) ≤ CI_*+B(|ξ|), B(x) = ∫_{|a|<4R}log(12R/|x−|a||)dμ(a), μ(D(0,4R)) ≤ CI_*, ∫_R^{2R}B(x)dx ≤ CRI_*.
So the set 𝒢_z = {x ∈ [R,2R] : B(x) ≤ C_0I_*} has measure ≥ R/2 for a suitable absolute C_0. Since f_R(z) ≤ ∫w_RU ≤ M_*, for |ξ| ∈ 𝒢_z
 −ψ_ε(F̂(z+ξ)) = v_*(ξ)−M_*+½|ξ|² ≤ C((M_*)_++(f_R(z))_−+R²).
Let κ_z(ξ') = 1{|ξ'−z| ∈ 𝒢_z}/(2π|ξ'−z||𝒢_z|); ∫κ_z = 1, κ_z ≤ 1/(πR²). Then
 K_z := ∫κ_z²e^{−2ψ_ε(F̂)}dA ≤ (πR²)^{−1}exp(C_*((M_*)_++(f_R(z))_−+R²)), C_* absolute.
Choose R with τR² ≥ 8C_* for all s ∈ I. By the Cauchy–Schwarz inequality, Lemma 25(iii) (E_Qe^{−2C_*f_R(z)} ≤ (E_Qe^{−¼τR²f_R(z)})^{8C_*/(τR²)} ≤ C(I)), M_* ≤ log(1+max_{D(z,6R)}|F̂|)+18R², subharmonicity and Lemma 24(iv) (E_Q|F̂(ξ)|^q ≤ E_P|F̂(ξ)|^q), E_QK_z ≤ C(I) for all z ∈ D_−.

*Estimate of S.* Let ψ_z(ζ) = −(π(ζ−z))^{−1}∫_{|ξ'−z|<|ζ−z|}(w_R(ξ'−z)−κ_z(ξ'))dA(ξ'). ψ_z is Lipschitz, ∂̄ψ_z = −(w_R(·−z)−κ_z), ψ_z = 0 for |ζ−z| ≥ 2R, |ψ_z(ζ)| ≤ 1/(π|ζ−z|). Hence
 ∫_Dr dA = ∫_{D_−}(∫κ_zr dA)dA(z)+∫(∫_{D_−}ψ_zdA(z))∂̄r dA+∫λr dA.
By (3.1): |∫κ_zr| ≤ K_z^{1/2}(∫_{D(z,2R)}|v̂|²)^{1/2}, so the first term is ≤ (∫_{D_−}K_zdA(z))^{1/2}(4πR²∫|v̂|²)^{1/2}. |∫_{D_−}ψ_z(ζ)dA(z)| ≤ 4R, so the second is ≤ 2(β∫_Dρ|v̂|²)^{1/2}(8R²β^{−1}m(D))^{1/2}. The third is ≤ (6πRϱ)^{1/2}(2ε)^{−1}(∫|v̂|²)^{1/2}. Therefore
 S ≤ C R²∫_{D_−}K_zdA(z)+8R²β^{−1}m(D)+CRϱ/ε².
Let χ_1 ∈ C²_0, 1_D ≤ χ_1 ≤ 1, χ_1 = 0 off D(0,ϱ+1), ∫|Δχ_1| ≤ Cϱ. E_Qm(D) ≤ ½∫η^DΔχ_1dA+∫χ_1dA ≤ C_εϱ+π(ϱ+1)². Take expectations: (7.1). ∎

*Proof of Corollary 13.* For θ ∈ (0,4/A_+), D^+P_+(θ)−D^−P_+(θ) = ∫(|g|/2π)(p'_+−p'_−)(θg/2π)dA. On {g < 0} the integrand is 0 by Theorem 12. On {g > 0} it is 0 unless θg/2π belongs to the at most countable set where p is not differentiable, and this happens on a null set. So P_+ is differentiable on (0,4/A_+). If κ_1 < κ_2 < κ_c, the maximum points satisfy P_+'(θ(κ_i)) = κ_i, so θ(κ_1) ≠ θ(κ_2), and J_+' = θ(·) (Corollary 8(a)) is strictly increasing on (0,κ_c). ∎

## 8. Remarks and checks
1. *Numerical check of Lemma 22 and Lemma 23* (evidence only, `code_A/check_variance_bound.py`; 14 coefficients, D = D(0,3), β = 0.45, ε = 0.25): for a radial neutral weight Var f = 0.051 ≤ E S = 0.061 ≤ 0.265 (the bound of Lemma 23(a)); for f = log(1+N), Var f = 0.094 ≤ E|∂̄f|² = 0.135 ≤ 1.
2. *Expected truth.* p'(s) = ½log(1+πs/2)+O(1) near −2/π. We only need the order.
3. For s > 0 the potential |ζ|²−s∫ψ_ε(F̂) is not plurisubharmonic, and Lemma 22 does not apply. Differentiability of p on (0,∞) is open; by Corollary 13 it does not matter for J_+ unless Δh is constant on a set of positive measure.
4. *Consequence for the picture.* For h ∈ C²_0 with real-analytic Δh near its minimum set and without positive level sets of positive area, J_+ has exactly two regimes: strictly convex up to κ_c (spread deviation), affine beyond κ_c (spread deviation κ_c plus one well), with a C¹ junction.

## 9. Literature
Lemma 22: the argument (minimal solution of a ∂̄-equation, and invariance under e^{iφ}) is the one by which B. Berndtsson (Math. Ann. 312 (1998) 785–792) and D. Cordero-Erausquin (Math. Z. 249 (2005) 401–410) treat the complex form of Prékopa's theorem. For the Gaussian measure see also F. Barthe, D. Cordero-Erausquin, *A Gaussian correlation inequality for plurisubharmonic functions*, Ann. Inst. H. Poincaré Probab. Stat. (2025), arXiv:2207.03847. Height functions above a wall: entropic repulsion for the free field (Bricmont–El Mellouki–Fröhlich 1986, Bolthausen–Deuschel–Zeitouni 1995); not used. No statement of this kind for zeros of random analytic functions was found (searches of `constructor_A.md`, Section 14, and two web searches on 22 December 2026). *Verdict:* NEW AS FAR AS WE CAN TELL.

## 10. Steps an auditor should attack hardest
1. Lemma 22: that f−Πf is the minimal solution, and the invariance argument.
2. (3.1): ∂̄r and the identity for dm (in particular the term θ_ε).
3. Step 1: Lemma 23(a) for the weight ΔG, and the Gronwall argument; that A_t uses only the deterministic function G.
4. Lemma 25(iii): the packing argument and the direction of monotonicity.
5. Step 4: the orders τ⁴ and τ^{−2}; independence of ε.
6. Theorem 12: measurability of 𝒢_z is harmless; κ_z depends on F but not on v.

## Errata after the audit (22 December 2026)
Hostile audit (`audit_hostile_A4.md`) and blind reconstruction (`blind_reconstruction_A.md`, statements D): all statements VALID; no proof changes. The audited text is the one above.
- **H1.** Head of the file, list of the results that are used: add Lemma 20, Corollary 8(a), Section 11 of `constructor_A.md`, and the argument with Harnack's inequality in the proof of Lemma 14.
- **H2.** Corollary 11, example: the condition "and this set has area 0" is automatic and can be dropped. If −Δh = A_+ on a set of positive area and Δh is real-analytic near the compact set K = {−Δh = A_+}, then −Δh = A_+ on a component of that neighbourhood; this component would lie in K and be open and closed in ℂ.
- **H3.** Proof of Theorem 12: when F is replaced by its Taylor polynomials F_n, use (f_R)_− ≤ log(1/ε). So the bound for E_QK_z passes to the limit n → ∞ for fixed ε and ϱ.
- **H4.** Lemma 22: e^{−V} is integrable, because V−c_0|ζ|² is plurisubharmonic and invariant under ζ ↦ e^{iφ}ζ, hence at least its value at 0.
- **Addition of the reconstruction** (its Section 7, Proposition 3; read line by line by the recorder, no gap): p(s) ≥ (log 2π−γ)/π−Cτ(1+log(1/τ)) for −2/π < s < 0, τ = 1+πs/2. With the upper bound of its Section 3 this gives the exact value **p(−2/π) = (log 2π−γ)/π = 0.40128…**, and with convexity a short proof of Theorem 10. Its proof of Theorem 12 (bound of the density of F̂(z) at 0 under the tilted law, then Lemma 22 for f = ∫Ū and an integration by parts) is also shorter than Section 7 above.
- **Expected truth** (Section 8, item 2) is still not proved: only the order log(1/τ) of p′ is known.
