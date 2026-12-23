Curated by Paata Ivanisvili

# Blind reconstruction A (level 1) — target `ginibre-lattice-matching`, problem N063, part (iii), Ginibre process

Started 17:40 PT; first complete version (all proofs) 17:49 PT, md5 132e94805883250afb609ee5092779e1; second pass (every step re-derived line by line; measurability details in Section 7, numerics, credits added; no step of the argument changed) finished 17:55 PT. **FINAL.** Monday 21 December 2026.
Files read: the brief `blind_statements_A.md`, `/tmp/work/supp/RULES_SUPP.md`, `targets/ROLES.md`, the sheet N063 (in part) and the verified report `targets/weakly-correlated-lattice/constructor_A.md` (below: **[WCL]**). Nothing else in the repository was opened (one listing of the target folder at 17:40 PT showed only the brief).
The literature (Section 12) was consulted only after the first complete version was on disk; no step of the proofs comes from it.

## 0. Verdicts

| Claim | Verdict | Where |
|---|---|---|
| **G1** invariant perfect matching of √π ℤ² and 𝒢 with tails Ce^{−cR⁴} | **VALID** (complete proof) | Sections 3–8 |
| **G2** transportation of (1/π)m to 𝒢 with tails Ce^{−cR⁴}; optimality of R⁴ in G1, G2 | **VALID** (complete proof) | Section 9 |
| **G3** P{\|X_ψ−EX_ψ\| ≥ s} ≤ Ce^{−cs²} | **VALID** (complete proof) | Section 2 |

**Idea in six lines.** (1) *New probabilistic input (G3):* for the tilted law e^{tX_ψ}dP the variance of X_ψ is Σ_j‖(I−P_t)(ψu_j)‖², where u_j is an orthonormal basis of a weighted Fock space with weight e^{−|z|²+tψ}; as long as
|t| ≤ 2ℓ² this weight is uniformly strictly subharmonic, and Hörmander's L² estimate for ∂̄ bounds the variance by C∫|∇ψ|² ≤ C. So log E e^{t(X_ψ−EX_ψ)} ≤ Ct² for |t| ≤ 2ℓ², and Chernoff gives e^{−cs²} for s ≤ Cℓ²; for larger s one
counts points. (2) The electric field S(z) = Σ1/(z−a) − z̄ of 𝒢 exists, is an equivariant function of 𝒢, and its average over the scale ε has Gaussian tails with variance 1/ε² (G3 on dyadic annuli). (3) So the flux of S through the sides of the cells
is a real flow on ℤ² with divergence #(𝒢∩Q_λ)−1, which is ≪ L² per contour on the scale L outside an event of probability e^{−cL⁴}. (4) As in [WCL, Sections 4–6] an adaptive partition into blocks gives a *fractional* perfect matching with displacement ≤ 14ℛ(λ),
P{ℛ(λ)>t} ≤ Ce^{−ct⁴}. (5) Hall's theorem gives a perfect matching. (6) Averaging over the shifts of Λ and compactness give an invariant one.

**Notation.** D(p,r) is the closed disc, m Lebesgue measure on ℂ, Q = [−√π/2,√π/2)², Q_λ = λ+Q (area π), 𝔾 = ∪∂Q_λ; μ~ν: nearest neighbours in Λ. n(λ) = #(𝒢∩Q_λ), n[B] = #(𝒢∩B). C, c > 0 are absolute constants that may change from line to line;
C_κ, c_κ depend on κ only.

## 1. Elementary facts on 𝒢

Let φ_k(z) = z^k(πk!)^{−1/2}e^{−|z|²/2}, k ≥ 0. They are orthonormal in L²(ℂ,m), and K(z,w) = Σ_kφ_k(z)\overline{φ_k(w)}.

(1.1) The correlation functions are ρ_n(x) = det(K(x_i,x_j))_{i,j≤n} ≤ ∏K(x_i,x_i) = π^{−n} (Hadamard). So for bounded measurable g with bounded support B, E∏_{a∈𝒢}(1+|g(a)|) ≤ exp(‖g‖_∞m(B)/π) < ∞ and, by Fubini,
E∏_{a∈𝒢}(1+g(a)) = Σ_{n≥0}(1/n!)∫∏g(x_i)det(K(x_i,x_j))dm^n.
If K is replaced by K_N = Σ_{k<N}φ_kφ̄_k, the series equals det(δ_{jk}+∫gφ_jφ̄_kdm)_{0≤j,k<N} (Cauchy–Binet/Andréief), and by dominated convergence (det K_N(x_i,x_j) ≤ π^{−n} too) these determinants converge to the left side as N → ∞.

(1.2) n[D(p,r)] has the law of a sum of independent Bernoulli variables with parameters p_k = P{Γ_k ≤ r²}, k = 1,2,…, where Γ_k has the density t^{k−1}e^{−t}/(k−1)!. *Proof.* By translation invariance p = 0. The φ_k are orthogonal in L²(D(0,r)) and
∫_{D(0,r)}|φ_{k−1}|²dm = p_k. By (1.1) with g = u1_{D(0,r)}: E(1+u)^{n[D(0,r)]} = ∏_k(1+up_k) for all real u. ∎ We have p_k ≤ r^{2k}/k! (since e^{−t} ≤ 1).

(1.3) *Overcrowding.* If m > 0 and m ≥ 30r², then P{n[D(p,r)] ≥ m} ≤ 5e^{−3m²/16}.
*Proof.* x = r², θ = m/4, K₀ = ⌈max(θ,e²x)⌉. As e²x ≤ m/4, K₀−1 ≤ m/4. For k ≥ K₀: p_k ≤ x^k/k! ≤ (ex/k)^k ≤ e^{−k}. Hence E e^{θn} = ∏(1+(e^θ−1)p_k) ≤ ∏_{1≤k<K₀}e^θ·∏_{k≥K₀}(1+e^{θ−k}) ≤ e^{θm/4}exp(Σ_{j≥0}e^{−j}) ≤ 5e^{θm/4}.
Markov: P ≤ 5e^{−θm+θm/4} = 5e^{−3m²/16}. ∎

(1.4) *Holes.* P{n[D(p,r)] = 0} ≥ c e^{−e²r⁴} for r > 0. *Proof.* The probability is ∏_k(1−p_k). With x = r²: for k ≥ e²x, 1−p_k ≥ 1−e^{−k} (see the proof of (1.3)); there are at most e²x integers k with 1 ≤ k < e²x, and for them 1−p_k = P{Γ_k>x} ≥ P{Γ_1>x} = e^{−x}. So the product is at least
e^{−e²x²}∏_{k≥1}(1−e^{−k}). ∎

## 2. Proof of G3

Let ψ be real, C², supported in the disc D = D(p,ℓ), |ψ| ≤ 1, ℓ²|Δψ| ≤ 1. Put Φ(t) = log E e^{tX_ψ}, t ∈ ℝ.

**Proposition 2.1.** 0 ≤ Φ''(t) ≤ e^{3/2}/2 < 9/4 for |t| ≤ 2ℓ².

*Step 1: a formula for Φ''.* Let H be the closed span of the φ_k in L²(ℂ,m), that is the Fock space {fe^{−|z|²/2} ∈ L² : f entire}. Let H_N = span(φ_0,…,φ_{N−1}), H_{N,t} = e^{tψ/2}H_N, H_t = e^{tψ/2}H. As e^{tψ/2} is bounded from above and below, H_t is
a closed subspace of L², and ∪_NH_{N,t} is dense in it. With Q := |z|²−tψ (Q ∈ C²),
H_t = {u = fe^{−Q/2} : f entire, u ∈ L²(ℂ,m)}.
Let P_{N,t}, P_t be the orthogonal projections of L²(ℂ,m) onto H_{N,t}, H_t. By (1.1) with 1+g = e^{tψ}, Φ(t) = lim_NΦ_N(t), Φ_N(t) = log det A_N(t), A_N(t) = (∫e^{tψ}φ̄_jφ_kdm)_{j,k<N}. The determinants are entire functions of t, bounded locally uniformly in t ∈ ℂ and in N
(by exp(sup|e^{tψ}−1|·ℓ²)), and they converge for every t ∈ ℂ to E e^{tX_ψ}, which is positive for real t. By Vitali's theorem the derivatives converge too, so Φ''(t) = limΦ_N''(t) for real t. Next
Φ_N'' = Tr(A_N^{−1}A_N'')−Tr(A_N^{−1}A_N'A_N^{−1}A_N'). Let 𝒱: ℂ^N → H_{N,t}, 𝒱x = Σ_jx_je^{tψ/2}φ_j. Then A_N = 𝒱*𝒱, A_N' = 𝒱*ψ𝒱, A_N'' = 𝒱*ψ²𝒱. If u_1,…,u_N is an orthonormal basis of H_{N,t} and 𝒰x = Σx_ju_j, then 𝒱 = 𝒰B with an invertible matrix B, and
A_N^{−1}A_N' = B^{−1}(𝒰*ψ𝒰)B, A_N^{−1}A_N'' = B^{−1}(𝒰*ψ²𝒰)B. Hence
Φ_N''(t) = Σ_j∫ψ²|u_j|² − Σ_{j,k}|∫ψu_jū_k|² = ∫ψ(z)²P_{N,t}(z,z)dm(z) − ∬ψ(z)ψ(w)|P_{N,t}(z,w)|²dm(z)dm(w).

*Step 2: bound for the kernel.* Let |t| ≤ 2ℓ². Then ΔQ = 4−tΔψ and

(2.1) 2 ≤ ΔQ ≤ 6 on ℂ.

For entire f and z ∈ ℂ, log|f(w)|²−Q(w)+(3/2)|w−z|² is subharmonic in w by (2.1) (Δ|w|² = 4), so its exponential is subharmonic, and |f(z)|²e^{−Q(z)} ≤ π^{−1}∫_{D(z,1)}|f|²e^{−Q}e^{3/2}dm. Hence |u(z)|² ≤ π^{−1}e^{3/2}‖u‖² for u ∈ H_t. So H_t has a reproducing kernel P_t(z,w), and

(2.2) P_t(z,z) = sup{|u(z)|² : u∈H_t, ‖u‖ ≤ 1} ≤ e^{3/2}/π.

For fixed w, P_{N,t}(·,w) = P_{N,t}[P_t(·,w)] → P_t(·,w) in L² as N → ∞, and the norms are ≤ (e^{3/2}/π)^{1/2}; in particular P_{N,t}(w,w) = ‖P_{N,t}(·,w)‖² → P_t(w,w). So by dominated convergence (all integrals are over D, D×D) we get, with an orthonormal basis (u_j)_{j≥1} of H_t,

(2.3) Φ''(t) = ∫ψ²P_t(z,z)dm − ∬ψ(z)ψ(w)|P_t(z,w)|²dmdm = Σ_j(‖ψu_j‖²−‖P_t(ψu_j)‖²) = Σ_j‖(I−P_t)(ψu_j)‖².

(The second equality: Σ_j‖P_tψu_j‖² = Σ_{j,k}|∫ψu_jū_k|², expand and sum over j and k; absolute convergence by Σ_j|u_j(z)u_j(w)| ≤ (P_t(z,z)P_t(w,w))^{1/2}.)

*Step 3: Hörmander's estimate.*

**Lemma 2.2** (Hörmander; dimension one). Let Q ∈ C²(ℂ) be real, ΔQ > 0, and let g ∈ L²_loc(ℂ) with G² := ∫|g|²(4/ΔQ)e^{−Q}dm < ∞. Then there is V with ∂̄V = g in the sense of distributions and ∫|V|²e^{−Q}dm ≤ G².
*Proof (for completeness).* Write ∂ = ∂/∂z, ∂̄ = ∂/∂z̄, so ∂∂̄ = Δ/4. For α ∈ C_c²(ℂ) let δα = −e^Q∂(e^{−Q}α) = −∂α+α∂Q; then ∫(∂̄β)ᾱe^{−Q} = ∫β\overline{δα}e^{−Q} for β ∈ C¹. As ∂̄δα = δ(∂̄α)+α∂∂̄Q (here δ(∂̄α) := −∂∂̄α+∂̄α∂Q), integration by parts gives
∫|δα|²e^{−Q} = ∫(∂̄δα)ᾱe^{−Q} = ∫(ΔQ/4)|α|²e^{−Q}+∫|∂̄α|²e^{−Q} ≥ ∫(ΔQ/4)|α|²e^{−Q}. By Cauchy–Schwarz |∫gᾱe^{−Q}|² ≤ G²∫(ΔQ/4)|α|²e^{−Q} ≤ G²∫|δα|²e^{−Q}. So δα ↦ ∫ḡαe^{−Q} is a well-defined linear functional of norm ≤ G on the subspace {δα} of L²(e^{−Q}dm), and by the
Riesz theorem there is V, ∫|V|²e^{−Q} ≤ G², with ∫V\overline{δα}e^{−Q} = ∫gᾱe^{−Q} for all α ∈ C_c². The left side is −∫V∂̄(ᾱe^{−Q}), and ᾱe^{−Q} runs through all of C_c²(ℂ); so ∂̄V = g. ∎

Let u = fe^{−Q/2} ∈ H_t. Apply Lemma 2.2 to g = f∂̄ψ = ∂̄(ψf): there is V with ∂̄(ψf−V) = 0 and ∫|V|²e^{−Q} ≤ ∫|f|²|∂̄ψ|²(4/ΔQ)e^{−Q}. By Weyl's lemma ψf−V is entire, and (ψf−V)e^{−Q/2} ∈ L², so it is in H_t. Hence
‖(I−P_t)(ψu)‖² ≤ ‖ψu−(ψf−V)e^{−Q/2}‖² = ∫|V|²e^{−Q} ≤ ∫|u|²|∂̄ψ|²(4/ΔQ)dm ≤ ½∫|u|²|∇ψ|²dm, because |∂̄ψ|² = |∇ψ|²/4 for real ψ and ΔQ ≥ 2. Summing over u = u_j, (2.3) and (2.2) give
0 ≤ Φ''(t) ≤ ½∫P_t(z,z)|∇ψ|²dm ≤ (e^{3/2}/2π)∫|∇ψ|²dm = (e^{3/2}/2π)∫(−ψΔψ)dm ≤ (e^{3/2}/2π)·πℓ²·ℓ^{−2} = e^{3/2}/2. ∎

**Proof of G3.** Φ(0) = 0, Φ'(0) = EX_ψ, so E e^{t(X_ψ−EX_ψ)} ≤ e^{9t²/8} for |t| ≤ 2ℓ².
*(a) 0 ≤ s ≤ 4.5ℓ².* With |t| = 4s/9 ≤ 2ℓ², P{|X_ψ−EX_ψ| ≥ s} ≤ 2exp(−4s²/9+2s²/9) = 2e^{−2s²/9}.
*(b) 4.5ℓ² ≤ s ≤ 40ℓ².* By (a) with 4.5ℓ² in place of s, P ≤ 2exp(−(2/9)(4.5ℓ²)²) ≤ 2exp(−(2/9)(4.5/40)²s²).
*(c) s ≥ 40ℓ², s > 0.* |X_ψ−EX_ψ| ≤ n[D]+E n[D] = n[D]+ℓ². So the event implies n[D] ≥ s−ℓ² =: m, m ≥ 39ℓ² and m ≥ (39/40)s; by (1.3) P ≤ 5e^{−3m²/16} ≤ 5e^{−s²/6}. ∎

(2.4) *Consequence.* If ψ is a complex C² function supported in a disc of radius ℓ with |ψ| ≤ A, ℓ²|Δψ| ≤ A, then P{|X_ψ−EX_ψ| ≥ As} ≤ Ce^{−cs²} for s ≥ 0, and E|X_ψ−EX_ψ|² ≤ CA². (Real and imaginary parts; integrate the tail.)

**Remark 2.3 (second derivation of G3, by citation; not used).** R. Berman [Be, Theorem 1.1, case of the Riemann sphere, where all error terms vanish] proved for the spherical ensemble with N points log E exp(−Σ_i(φ(x_i)−∫φ)) ≤ (N/(N+1))·½‖dφ‖², ‖dφ‖² = (1/4π)∫|∇φ|². In the coordinate ζ = √N z the kernel of the spherical
ensemble is π^{−1}(1+ζω̄/N)^{N−1}((1+|ζ|²/N)(1+|ω|²/N))^{−(N+1)/2}, which converges locally uniformly to K(ζ,ω) and is ≤ π^{−1} on the diagonal; the Dirichlet integral is invariant under dilations. So by (1.1) and dominated convergence
E e^{t(X_ψ−EX_ψ)} ≤ exp((t²/8π)∫|∇ψ|²dm) for all t∈ℝ, ψ∈C_c^∞(ℂ) real, hence P{|X_ψ−EX_ψ| ≥ s} ≤ 2exp(−2πs²/∫|∇ψ|²) (≤ 2e^{−2s²} under the hypotheses of G3, by smoothing). This agrees with Proposition 2.1 at t = 0, where the proof gives Φ''(0) ≤ (1/4π)∫|∇ψ|².

## 3. The electric field of 𝒢

Fix a radial χ ∈ C_c^∞(ℂ), 0 ≤ χ ≤ 1, χ = 1 on D(0,1), χ = 0 off D(0,2). R_k = 2^k, k ∈ ℤ. For a configuration ω (a locally finite subset of ℂ) put
S_k[ω](z) = Σ_{a∈ω}χ(a/R_k)/(z−a) − z̄; S_k = S_k[𝒢].

(3.1) ES_k(z) = 0 for |z| ≤ R_k. (Newton: π^{−1}∫χ(w/R_k)/(z−w)dm(w) = (πz)^{−1}∫_{|w|<|z|}dm = z̄.)

**Lemma 3.1.** Almost surely S(z) := lim_{k→∞}S_k(z) exists for all z ∉ 𝒢; for k ≥ 1 the function S−S_k extends to a holomorphic function on the interior of D(0,R_k/4), and sup_{D(0,r)}|S−S_k| → 0 (k → ∞) for each r. So S(z)+z̄ is meromorphic in ℂ, its poles are simple, they are the points of 𝒢, and the residues are 1.
Moreover, for each fixed v ∈ ℂ, almost surely S[𝒢−v](z) = S[𝒢](z+v) for all z ∉ 𝒢−v.

*Proof.* For |z| ≤ R_k/2, D_k(z) := S_{k+1}(z)−S_k(z) = X_ψ with ψ(w) = [χ(w/R_{k+1})−χ(w/R_k)]/(z−w), which is supported in R_k ≤ |w| ≤ 4R_k; so |ψ| ≤ 2/R_k, |Δψ| ≤ C/R_k³, and EX_ψ = 0 by (3.1). By (2.4) with ℓ = 4R_k, E|D_k(z)|² ≤ C/R_k². D_k is holomorphic in |z| < R_k, so
sup_{D(0,R_k/4)}|D_k|² ≤ (16/πR_k²)∫_{D(0,R_k/2)}|D_k|²dm, and E sup_{D(0,R_k/4)}|D_k| ≤ C/R_k. This is summable over k ≥ 1, which gives the first part.
Let v, z be fixed and R_k ≥ 4(|z|+|v|). Then S_k[𝒢−v](z)−S_k[𝒢](z+v) = X_ψ+v̄ with ψ(w) = [χ((w−v)/R_k)−χ(w/R_k)]/(z+v−w), supported in R_k/2 ≤ |w| ≤ 3R_k, |ψ| ≤ C|v|/R_k², |Δψ| ≤ C|v|/R_k⁴. The left side has mean 0 by (3.1) (𝒢−v has the law of 𝒢). By (2.4) its second moment is ≤ C|v|²/R_k⁴; this is
summable, so the left side tends to 0 a.s. Use this for z in a countable dense set, and continuity off 𝒢−v. ∎

*Smoothing.* Let ρ ≥ 0 be a radial C^∞ function supported in D(0,1), ∫ρdm = 1, ρ_ε = ε^{−2}ρ(·/ε), S_ε := S*ρ_ε (S is locally integrable). Put k_ε(ζ) = ∫ρ_ε(y)(ζ−y)^{−1}dm(y) = ζ^{−1}∫_{|y|<|ζ|}ρ_εdm (Newton). So k_ε(ζ) = ε^{−1}k_1(ζ/ε), k_1 is smooth, k_1(ζ) = 1/ζ for |ζ| ≥ 1.

**Lemma 3.2.** (a) P{|S_ε(z)| ≥ s} ≤ Ce^{−cε²s²} for all z ∈ ℂ, ε > 0, s ≥ 0. (b) |S(z)−S_ε(z)| ≤ Σ_{a∈𝒢,|a−z|<ε}|z−a|^{−1} for z ∉ 𝒢.

*Proof.* (a) By Lemma 3.1 (with v = z) S_ε(z) has the law of S_ε(0). We may assume εs ≥ 1. Since S_k → S uniformly on D(0,ε) in the sense of Lemma 3.1, S_ε(0) = lim_k(S_k*ρ_ε)(0) = lim_kΣ_{a∈𝒢}χ(a/R_k)k_ε(−a) (the term z̄ has average 0). Let j_0 ∈ ℤ, ε ≤ R_{j_0} < 2ε, and
ψ_0(w) = χ(w/R_{j_0})k_ε(−w), ψ_j(w) = [χ(w/R_{j_0+j})−χ(w/R_{j_0+j−1})]k_ε(−w), j ≥ 1. Then S_ε(0) = Σ_{j≥0}X_{ψ_j} a.s. As k_ε(e^{iα}w) = e^{−iα}k_ε(w), EX_{ψ_j} = π^{−1}∫ψ_jdm = 0. ψ_j is supported in D(0,2^{j+2}ε), |ψ_j| ≤ C/(2^jε), |Δψ_j| ≤ C/(2^jε)³
(for j ≥ 1, |w| ≥ ε on the support and k_ε(−w) = −1/w). By (2.4) with A = C/(2^jε): P{|X_{ψ_j}| ≥ ¼2^{−j/2}s} ≤ C exp(−c(2^{−j/2}s·2^jε)²) = C exp(−c2^jε²s²). As ¼Σ_j2^{−j/2} < 1, P{|S_ε(0)| ≥ s} ≤ Σ_jC exp(−c2^jε²s²) ≤ C'e^{−cε²s²} because εs ≥ 1.
(b) Near D(z,ε) we have S(ζ) = Σ_{|a|<R}(ζ−a)^{−1}−ζ̄+h(ζ) with h holomorphic in |ζ| < R, R > |z|+ε. The radial average ρ_ε does not change h and ζ̄. So S(z)−S_ε(z) = Σ_{|a|<R}[(z−a)^{−1}−k_ε(z−a)], and ζ^{−1}−k_ε(ζ) = ζ^{−1}∫_{|y|≥|ζ|}ρ_εdm is 0 for |ζ| ≥ ε and at most |ζ|^{−1} in modulus. ∎

## 4. The flow

Almost surely 𝒢∩𝔾 = ∅. For λ ~ μ let [v_1,v_2] be the common side of Q_λ, Q_μ, positively oriented as a part of ∂Q_λ, and
f(λ→μ) := (1/2π)Im∫_{[v_1,v_2]}S(z)dz (the flux of the electric field through the side).
Then f is real, f(μ→λ) = −f(λ→μ), and by the residue theorem (∮_{∂Q_λ}z̄dz = 2i·area = 2πi)

(4.1) Σ_{μ~λ}f(λ→μ) = (1/2π)Im(2πi n(λ)−2πi) = n(λ)−1.

By Lemma 3.1, a.s. for all v ∈ Λ the flow of 𝒢−v is (λ→μ) ↦ f(λ+v→μ+v). Put w(μ) = Σ_{ν~μ}|f(μ→ν)|.

**Lemma 4.1.** Almost surely w(μ) ≤ C(1+n[D(μ,10)]+∫_{D(μ,10)}|S|dm) for all μ ∈ Λ.
*Proof.* In |z−μ| < 10: S(z) = Σ_{|a−μ|<10}(z−a)^{−1}−\overline{(z−μ)}+g(z) with g holomorphic. For a side of Q_μ: |Im∫dz/(z−a)| ≤ π (increment of an argument along a segment that does not contain a); |∫\overline{(z−μ)}dz| ≤ C; and for z on the side, |z−μ| < 2, the mean value property gives
|g(z)| ≤ (9π)^{−1}∫_{D(μ,5)}|g|dm ≤ C(∫_{D(μ,5)}|S|dm+Σ_{|a−μ|<10}∫_{D(μ,5)}|z−a|^{−1}dm+1), where the integrals in the sum are ≤ 10π. ∎

**Lemma 4.2 (the flow is small on large scales).** For every κ ∈ (0,1] there are C_κ, c_κ > 0 with P{Σ_{μ∈Λ,|μ−λ|≤L}w(μ) > κL³} ≤ C_κe^{−c_κL⁴} for all λ ∈ Λ, L ≥ 1.
*Proof.* By equivariance λ = 0. Let L ≥ 10 (for L < 10 enlarge C_κ), η ∈ (0,1], ε = ηL, and consider the events
E_1 = {n[D(0,3L)] ≤ 270L²}, E_2 = {∫_{D(0,2L)}|S_ε|dm ≤ ηL³}.
By (1.3), P(E_1^c) ≤ 5e^{−cL⁴}. Let c_1 be the constant c in Lemma 3.2(a) and c_2 = c_1/2; then E exp(c_2ε²|S_ε(z)|²) ≤ C for every z. With 𝒜 := (4πL²)^{−1}∫_{D(0,2L)}|S_ε|dm Jensen's inequality for the convex increasing function x ↦ exp(c_2ε²x²), x ≥ 0, gives E exp(c_2ε²𝒜²) ≤ C, so
P(E_2^c) = P{𝒜 > ηL/4π} ≤ C exp(−c_2ε²η²L²/16π²) = C exp(−c_3η⁴L⁴). (No supremum over z is needed, so no logarithm appears.)
On E_1∩E_2, by Lemma 3.2(b), ∫_{D(0,2L)}|S|dm ≤ ηL³+Σ_{a∈𝒢∩D(0,3L)}∫_{|z−a|<ε}|z−a|^{−1}dm(z) ≤ ηL³+270L²·2πηL ≤ CηL³. The discs D(μ,10), |μ| ≤ L, lie in D(0,2L) and have bounded multiplicity, so Lemma 4.1 gives Σ_{|μ|≤L}w(μ) ≤ C_4(L²+ηL³) with an absolute C_4.
Take η = min(1,κ/(2C_4)); for L ≥ 2C_4/κ the sum is ≤ κL³; for smaller L enlarge C_κ. ∎

## 5. The scale function (as in [WCL, Section 4])

Let κ_0 ∈ (0,1] be the absolute constant fixed in (6.6), 𝓛 = {2^j : j ≥ 5}, Bad(μ,L) = {Σ_{|μ'−μ|≤L}w(μ') > κ_0L³}, and for z ∈ ℂ
(5.1) ℛ(z) = sup({32}∪{2L−|z−μ|/100 : μ∈Λ, L∈𝓛, Bad(μ,L)}).

(5.2) ℛ ≥ 32; |ℛ(z)−ℛ(z')| ≤ |z−z'|/100 (if finite); if L∈𝓛 and L > ℛ(λ)/2, then Bad(λ,L) does not hold (otherwise ℛ(λ) ≥ 2L).

(5.3) P{ℛ(λ) > t} ≤ Ce^{−ct⁴}, t ≥ 0. *Proof.* Let t ≥ 32. ℛ(λ) > t implies Bad(μ,L) for some μ, L with 2L > t+|λ−μ|/100; so L > t/2 and |λ−μ| < 200L. By Lemma 4.2 with κ = κ_0 the probability is ≤ Σ_{L∈𝓛,L>t/2}CL²e^{−cL⁴} ≤ Ce^{−c't⁴}. For t < 32 enlarge C. ∎

So a.s. ℛ < ∞ on ℂ. ℛ is an equivariant function of 𝒢: a.s. ℛ_{𝒢−v}(λ) = ℛ_𝒢(λ+v) for all λ, v ∈ Λ.

## 6. A perfect matching for a fixed configuration

**Proposition 6.1 (deterministic).** Let Z ⊂ ℂ be locally finite, Z∩𝔾 = ∅, n(λ) = #(Z∩Q_λ), let f be a real antisymmetric function on the oriented edges of Λ with (4.1), w(μ) = Σ_{ν~μ}|f(μ→ν)|, and suppose that the function ℛ of (5.1) is finite. Then there is a bijection b: Λ → Z with |b(λ)−λ| ≤ 14ℛ(λ) for all λ ∈ Λ.

*Proof.* The construction is that of [WCL, Sections 5, 6] with two changes: f is real (no rounding; we only need a fractional matching), and since no invariance is required here, the i.i.d. labels are replaced by a fixed enumeration λ_1,λ_2,… of Λ. I repeat all steps.

**6.1. Net.** For λ ≠ μ write λ ≈ μ if |λ−μ| ≤ ½max(ℛ(λ),ℛ(μ)). By (5.2) max(ℛ(λ),ℛ(μ)) ≤ min(ℛ(λ),ℛ(μ))+|λ−μ|/100, so λ ≈ μ implies |λ−μ| ≤ min(ℛ(λ),ℛ(μ)). Go through λ_1,λ_2,… and put λ_i into 𝒩 if and only if no λ_j ∈ 𝒩 with j < i satisfies λ_j ≈ λ_i. Then

(6.1) the discs D(c,ℛ(c)/4), c∈𝒩, are pairwise disjoint (|c−c'| > ½max(ℛ(c),ℛ(c')) ≥ ¼(ℛ(c)+ℛ(c')));
(6.2) for every λ∈Λ there is c∈𝒩 with |λ−c| ≤ ℛ(c).

**6.2. Good radii.** For finite A ⊂ Λ let W(A) = Σ_{μ∈A,ν∉A,μ~ν}|f(μ→ν)|. Let c∈𝒩, R = ℛ(c), A_t = Λ∩D(c,t). For an edge {μ,ν} the set of the t with exactly one end point in A_t is an interval of length ≤ √π; so ∫_0^{2R}W(A_t)dt ≤ √πΣ_{|μ−c|≤2R}w(μ). Let L be the smallest element of 𝓛 with L ≥ 2R. As 2R ≥ 64, L < 4R;
as L > R/2, Bad(c,L) does not hold. So ∫_0^{2R}W(A_t)dt ≤ √πκ_0(4R)³ ≤ 114κ_0R³, and there are s(c)∈[R,2R], t(c)∈[R/8,R/4] with W(A_{s(c)}) ≤ 114κ_0R², W(A_{t(c)}) ≤ 912κ_0R². Put A(c) = Λ∩D(c,s(c)), a(c) = Λ∩D(c,t(c)). Then

(6.3) W(A(c)), W(a(c)) ≤ 912κ_0ℛ(c)²; the sets a(c), c∈𝒩, are pairwise disjoint; ∪_cA(c) = Λ.

**6.3. Blocks.** If λ∈A(c), then |λ−c| ≤ 2ℛ(c) ≤ 2ℛ(λ)+|λ−c|/50, so |λ−c| ≤ 2.1ℛ(λ): only finitely many c∈𝒩 have λ∈A(c). The *owner* of λ is the unique c∈𝒩 with λ∈a(c), if there is one; otherwise it is the c∈𝒩 with λ∈A(c) which comes first in the enumeration. B(c) := {λ : c is the owner of λ}. The blocks B(c), c∈𝒩, form a partition of Λ, and

(6.4) Λ∩D(c,ℛ(c)/8) ⊂ a(c) ⊂ B(c) ⊂ A(c) ⊂ D(c,2ℛ(c)).

(6.5) Call c, c'∈𝒩 *near* if |c−c'| ≤ 2ℛ(c)+2ℛ(c')+2. Then ℛ(c') ≤ 2ℛ(c), ℛ(c) ≤ 2ℛ(c'), and for given c there are at most 3136 near c' (c included). *Proof.* ℛ(c') ≤ ℛ(c)+|c−c'|/100 gives 0.98ℛ(c') ≤ 1.02ℛ(c)+0.02, so ℛ(c') ≤ 2ℛ(c). The discs D(c',ℛ(c)/8) ⊂ D(c',ℛ(c')/4) are disjoint by (6.1) and lie in
D(c,7ℛ(c)), since 2ℛ(c)+2ℛ(c')+2+ℛ(c)/8 ≤ 7ℛ(c). Compare areas: 56² = 3136. ∎

(6.6) W(B(c)) ≤ ½|B(c)| for all c∈𝒩, if κ_0 is a suitable absolute constant. *Proof.* Let μ∈B(c), ν∉B(c), μ~ν. The owner of a point is determined by the family of those sets A(c'), a(c') that contain it. So some A(c') or a(c') contains exactly one of μ, ν. One of μ, ν is then in D(c',2ℛ(c')), and |μ−c| ≤ 2ℛ(c), |μ−ν| < 2; so c' is near c.
By (6.3), (6.5), W(B(c)) ≤ Σ_{c' near c}(W(A(c'))+W(a(c'))) ≤ 3136·2·912κ_0(2ℛ(c))² =: C_6κ_0ℛ(c)². On the other hand, for ϱ = ℛ(c)/8 ≥ 4 the cells Q_λ, λ∈Λ∩D(c,ϱ), cover D(c,ϱ−√(π/2)), so |B(c)| ≥ (ϱ−√(π/2))² ≥ ϱ²/4 = ℛ(c)²/256. Take κ_0 = min(1,1/(512C_6)); C_6 does not depend on κ_0. ∎

**6.4. The fractional matching.** For a block B let n(B) = Σ_{μ∈B}n(μ). For c ≠ c' in 𝒩 let G(c→c') = Σ_{μ∈B(c),ν∈B(c'),μ~ν}f(μ→ν); G is antisymmetric. Summing (4.1) over B(c) (the edges inside B(c) cancel) we get

(6.7) Σ_{c'}G(c→c') = n(B(c))−|B(c)|, Σ_{c'}|G(c→c')| ≤ W(B(c)) ≤ ½|B(c)|.

Let q(c,c') = G(c→c')^+ for c ≠ c', and q(c,c) = n(B(c))−Σ_{c'≠c}G(c→c')^+ = |B(c)|−Σ_{c'≠c}G(c→c')^- ≥ ½|B(c)| > 0. In particular n(B(c)) > 0. All q are ≥ 0, Σ_{c'}q(c,c') = n(B(c)), and
Σ_cq(c,c') = n(B(c'))−Σ_{c≠c'}G(c'→c)^++Σ_{c≠c'}G(c'→c)^- = n(B(c'))−Σ_{c≠c'}G(c'→c) = |B(c')|.
For λ∈B(c) and a∈Z in a cell of the block B(c') put p(λ,a) = q(c',c)/(n(B(c'))|B(c)|) ≥ 0. Then
Σ_{a∈Z}p(λ,a) = Σ_{c'}q(c',c)/|B(c)| = 1 for every λ, and Σ_{λ∈Λ}p(λ,a) = Σ_cq(c',c)/n(B(c')) = 1 for every a.

(6.8) If p(λ,a) > 0, then |λ−a| ≤ 14ℛ(λ). *Proof.* Let λ∈B(c), a∈Q_μ, μ∈B(c'). If c' ≠ c then G(c'→c) > 0, so there are neighbours μ'∈B(c'), λ'∈B(c), and |c−c'| ≤ 2ℛ(c)+2ℛ(c')+√π, so c, c' are near. In both cases ℛ(c') ≤ 2ℛ(c) and
|λ−a| ≤ |λ−c|+|c−c'|+|c'−μ|+√(π/2) ≤ 4ℛ(c)+4ℛ(c')+4 ≤ 13ℛ(c). Finally ℛ(c) ≤ ℛ(λ)+2ℛ(c)/100, so ℛ(c) ≤ 1.03ℛ(λ). ∎

**6.5. Hall's theorem.** Let 𝔤 be the bipartite graph with the classes Λ and Z in which λ and a are joined if |λ−a| ≤ 14ℛ(λ). Every λ has finite degree because Z is locally finite. If a∈Q_{λ'} is joined with λ, then |λ−a| ≤ 14ℛ(λ')+0.14|λ−λ'| ≤ 14ℛ(λ')+0.14|λ−a|+1, so |λ−a| ≤ 17ℛ(λ')+2: every a has finite degree. For a finite set A ⊂ Λ with set of
neighbours N(A) ⊂ Z: |A| = Σ_{λ∈A}Σ_{a∈N(A)}p(λ,a) ≤ Σ_{a∈N(A)}Σ_{λ∈Λ}p(λ,a) = |N(A)|, and in the same way |N(B)| ≥ |B| for finite B ⊂ Z. By the marriage theorem for infinite graphs with finite degrees (M. Hall) there are injective maps i: Λ → Z and j: Z → Λ along edges of 𝔤. The proof of the Schröder–Bernstein theorem gives a bijection b: Λ → Z
such that for each λ either b(λ) = i(λ) or j(b(λ)) = λ: put b = i on ∪_{n≥0}(j∘i)^n(Λ∖j(Z)) and b = j^{−1} elsewhere. So b is along edges of 𝔤. ∎

## 7. An invariant matching

Let 𝖷 be the (standard Borel) space of locally finite subsets of ℂ and 𝐏 the law of 𝒢; θ_vω = ω−v. Let 𝖷_{00} be the set of the ω∈𝖷 with: ω∩𝔾 = ∅; Σ_{k≥1}sup_{D(0,R_k/4)}|S_{k+1}[ω]−S_k[ω]| < ∞ (so S[ω] is defined); S[ω−v](z) = S[ω](z+v) for all v∈Λ and all z in a countable dense set
(in particular S[ω−v] is defined); ℛ_ω(0) < ∞, where f = f_ω and ℛ_ω are computed from S[ω] as in Sections 4, 5. These are countably many Borel conditions, and they hold 𝐏-a.s. by Sections 3–5. The set 𝖷_0 := ∩_{v∈Λ}θ_v^{−1}𝖷_{00} is Borel, invariant under the θ_v, v∈Λ, and 𝐏(𝖷_0) = 1. For ω∈𝖷_0:
(4.1) holds, ℛ_ω < ∞, f_{θ_vω}(λ→μ) = f_ω(λ+v→μ+v), hence ℛ_{θ_vω}(λ) = ℛ_ω(λ+v) for v, λ∈Λ. For ω∈𝖷_0 let
F_λ(ω) = {x∈ℂ : λ+x∈ω, |x| ≤ 14ℛ_ω(λ)} (a finite set), 𝔅(ω) = {η∈ℂ^Λ : λ ↦ λ+η_λ is a bijection of Λ onto ω, η_λ∈F_λ(ω) for all λ}.

(7.1) 𝔅(ω) ≠ ∅ (Proposition 6.1). 𝔅(ω) is a closed subset of the compact space ∏_λF_λ(ω): let η^{(n)}∈𝔅(ω), η^{(n)} → η; as the F_λ(ω) are finite, η^{(n)}_λ = η_λ for n ≥ n(λ); so λ ↦ λ+η_λ is injective, with values in ω. Let a∈ω. The set of the λ with |λ−a| ≤ 14ℛ_ω(λ) is finite (6.5), so for infinitely many n the point a is the image of one and the same λ
under λ+η^{(n)}_λ, and then a = λ+η_λ.
(7.2) Equivariance: for v∈Λ and T_vη := (η_{λ+v})_λ we have F_λ(θ_vω) = F_{λ+v}(ω) and 𝔅(θ_vω) = T_v𝔅(ω). (If λ ↦ λ+η_λ is a bijection onto ω, then λ ↦ λ+η_{λ+v} = (λ+v)+η_{λ+v}−v is a bijection onto ω−v.)

*Coding.* Order F_λ(ω) by the lexicographic order of (Re x, Im x), and let r_λ(ω,η)∈{1,2,…} be the rank of η_λ in F_λ(ω). For given ω, η is determined by the family of ranks. For finite A ⊂ Λ and i∈ℕ^A let Cyl(A,i) = {(ω,η) : r_λ(ω,η) = i_λ, λ∈A}, and let Ext(A,i) ⊂ 𝖷_0 be the set of the ω for which some η∈𝔅(ω) has r_λ(ω,η) = i_λ, λ∈A.
*Ext(A,i) is measurable:* for finite A' ⊃ A call a choice of ranks on A' (r_λ ≤ #F_λ(ω), λ∈A') admissible if it extends i, if the points λ+η_λ, λ∈A', are distinct, and if every a∈ω with {λ : a−λ∈F_λ(ω)} ⊂ A' is one of them. The existence of an admissible choice on A' is a measurable condition on ω, and ω∈Ext(A,i) if and only if it holds for every finite A' ⊃ A:
restrictions of admissible choices to smaller sets A'' ⊃ A are admissible, so by compactness (an inverse system of non-empty finite sets) there is a choice of ranks on Λ all of whose restrictions are admissible, and this is an element of 𝔅(ω).

*A measurable selection.* Let λ_1,λ_2,… be the enumeration of Λ and define r_1, r_2, … inductively: r_{n+1} is the smallest j with ω∈Ext({λ_1,…,λ_{n+1}},(r_1,…,r_n,j)). These are measurable functions of ω, and by compactness of 𝔅(ω) the η⁰(ω) with the ranks r_n at λ_n, n ≥ 1, belongs to 𝔅(ω).

*Averaging.* Let ϖ_0 be the law of (𝒢,η⁰(𝒢)), Θ_v(ω,η) = (θ_vω,T_vη), Λ_n = {√π(k+il) : |k|,|l| ≤ n} and ϖ_n = |Λ_n|^{−1}Σ_{v∈Λ_n}(Θ_v)_*ϖ_0. By (7.2) and the invariance of 𝐏, ϖ_n has first marginal 𝐏 and is carried by {(ω,η) : η∈𝔅(ω)}. For each (A,i) there is a measurable function κ_n(·;A,i): 𝖷_0 → [0,1] with
ϖ_n(Cyl(A,i)∩(E×ℂ^Λ)) = ∫_Eκ_n(ω;A,i)d𝐏(ω) for all Borel E. There are countably many pairs (A,i), and L¹(𝐏) is separable; so for a subsequence n' all the κ_{n'}(·;A,i) converge to functions κ(·;A,i) in the weak-* topology of L^∞(𝐏). We have for 𝐏-a.e. ω and all (A,i), λ∉A:
κ(ω;∅) = 1; κ(ω;A,i) = Σ_{j}κ(ω;A∪{λ},(i,j)), where only the j ≤ #F_λ(ω) contribute (use test functions supported in {#F_λ ≤ k}, k = 1,2,…: there the sums are finite); κ(ω;A,i) = 0 if ω∉Ext(A,i) (since κ_n has this property). By Kolmogorov's theorem κ(ω;·) defines for a.e. ω a probability measure κ(ω,dη) on ∏_λF_λ(ω), and it is carried by 𝔅(ω),
because the complement of the closed set 𝔅(ω) in this product is the union of the (countably many) cylinders with ω∉Ext(A,i) (compactness). Let ϖ = 𝐏(dω)κ(ω,dη).
*Invariance.* Let h(ω,η) = 1_E(ω)1_{Cyl(A,i)}(ω,η). By (7.2) r_λ(Θ_v(ω,η)) = r_{λ+v}(ω,η), so h∘Θ_v = 1_{θ_v^{−1}E}·1_{Cyl(A+v,i(·−v))} is a function of the same kind; hence ∫hdϖ_{n'} → ∫hdϖ and ∫h∘Θ_vdϖ_{n'} → ∫h∘Θ_vdϖ. As Θ_vΘ_u = Θ_{u+v}, |∫hdϖ_n−∫h∘Θ_vdϖ_n| ≤ |Λ_nΔ(Λ_n+v)|/|Λ_n| → 0, so ∫hdϖ = ∫h∘Θ_vdϖ. These sets E∩Cyl(A,i) (with ∅) form a
π-system that generates the σ-field of 𝖷_0×ℂ^Λ restricted to {(ω,η) : η_λ∈F_λ(ω) ∀λ}. So ϖ is invariant under all Θ_v, v∈Λ.

## 8. Proof of G1

Let (𝒢,ξ) have the law ϖ of Section 7. ξ = (ξ_λ)_{λ∈Λ} is invariant in law under the shifts of Λ (even jointly with 𝒢); almost surely λ ↦ λ+ξ_λ is a bijection of Λ onto 𝒢; and |ξ_λ| ≤ 14ℛ_𝒢(λ), so by (5.3) P{|ξ_λ| > R} ≤ P{ℛ(λ) > R/14} ≤ Ce^{−cR⁴} for all R ≥ 0. ∎

## 9. Proof of G2 and optimality

Put T(z) = λ+ξ_λ for z∈Q_λ. T maps ℂ into 𝒢, and T^{−1}(a) = Q_{b^{−1}(a)} has area π for each a∈𝒢; so T transports (1/π)m to Σ_{a∈𝒢}δ_a. |T(z)−z| ≤ |ξ_λ|+√(π/2), so for R ≥ 3: P{|T(z)−z| > R} ≤ P{|ξ_λ| > R/2} ≤ Ce^{−cR⁴}, uniformly in z; for 1 ≤ R ≤ 3 enlarge C. ∎
(If U is uniform on Q and independent of (𝒢,ξ), then the pair (𝒢+U, z ↦ T(z−U)+U) is invariant in law under all translations of ℂ.)

*Optimality.* Let b be any random bijection of Λ onto a point set 𝒢' with the law of 𝒢, or T any transportation of (1/π)m to such a set. If 𝒢'∩D(λ,R) = ∅, then |b(λ)−λ| > R; if 𝒢'∩D(z,R) = ∅, then |T(z)−z| > R. By (1.4) both probabilities are at least ce^{−e²R⁴}. So in G1 and G2 the exponent R⁴ cannot be replaced by a function φ(R) with φ(R)/R⁴ → ∞. ∎

## 10. Imported theorems and where their hypotheses are checked

1. *Determinantal processes* (definition by ρ_n = det K(x_i,x_j); only (1.1) is used). Hadamard's inequality for positive semidefinite matrices; Cauchy–Binet (Andréief) identity.
2. *Hörmander's theorem in dimension one*: proved here (Lemma 2.2), for Q∈C², ΔQ > 0; in our case Q = |z|²−tψ∈C² and 2 ≤ ΔQ ≤ 6. Weyl's lemma for ∂̄.
3. *Vitali's convergence theorem* for the entire functions det A_N(t) (locally uniformly bounded, pointwise convergent).
4. *M. Hall's marriage theorem*: a bipartite graph with countable classes X, Y in which every x∈X has finite degree and |N(A)| ≥ |A| for all finite A ⊂ X has an injective map X → Y along edges. Checked in 6.5 for both classes.
5. *Banach–Alaoglu* in L^∞(𝐏) = L¹(𝐏)*, L¹(𝐏) separable (𝖷 is standard Borel); Kolmogorov's extension theorem on a product of finite sets.
6. From [WCL] only the construction of Sections 4–6 is used, and it is repeated here with proofs; none of its probabilistic statements about the Gaussian entire function is used.

## 11. Numerical sanity checks (evidence only; `code_blind_A/`)

(a) `check_g3.py`: ψ(z) = (1−|z|²/ℓ²)³/12 (so ℓ²|Δψ| ≤ 1), ℓ = ½,1,2,4,8,16, t = 0, ±ℓ², ±2ℓ². Here Φ'' is an explicit sum of variances. In all 30 cases Φ''(t) ≤ ∫P_t(z,z)|∇ψ|²/ΔQ dm (the bound of Step 3); for ℓ = 16, t = 0: 0.002067 ≤ 0.002083 = (1/4π)∫|∇ψ|². The largest value of πP_t(z,z) is 1.50 (bound: e^{3/2} = 4.48).
(b) `check_flow.py`: eigenvalues of N×N Ginibre matrices, N = 400, 900, 1600, cells in |z| ≤ 0.6√N: (4.1) and the antisymmetry hold up to 10^{−14}; mean |f| = 0.26, max |f| = 1.15; Σ_{|μ|≤L}w(μ)/L³ decreases like 1/L (0.35, 0.13, 0.087, 0.063, 0.051 for L = 4, 8, 12, 16, 20), as Lemma 4.2 requires.
(c) `check_flow.py`, second part: (Φ(t)−tΦ'(0))/(t²/2) ≤ (1/4π)∫|∇ψ|² for ℓ = 1, 3, 6 and |t| = 2ℓ², 20ℓ², 200ℓ² (Remark 2.3).

## 12. Novelty and credits

- **G1, G2.** The question is posed in [NS10, Section 2.1] and again in [ESY26, Section 4.2] (source opened): "Can one construct a translation invariant perfect matching which achieves this hole probability as a tail upper bound? We are not aware of any results in this direction in the literature."
  An unrefereed manuscript of 15 December 2026, *Signed flux and invariant matchings at the scale of holes* (DOI 10.5281/zenodo.25225186; according to the sheet N063 the repository removed the record on 18 December 2026), claims the same statement for the Ginibre process. I saw only its abstract and a search excerpt, after the first complete version was written; according to the abstract it
  uses fluxes through faces of adaptive cubes and disc counts for the Ginibre points. So the bare statement G1 should not be announced as new without mentioning it; verdict: **no published or accepted proof found; claimed in that manuscript**. The mechanism here (smooth linear statistics, G3, instead of disc counts; electric field averaged on the scale ηL) was found independently.
- **G3.** *Known up to a routine limit*: it follows from Berman's inequality for the spherical ensemble (Remark 2.3), with better constants and for all t. The method of Section 2 (second derivative of log E e^{tX_ψ} and Hörmander's L² estimate) is the one used by Berman, who attributes the underlying convexity result to Berndtsson; our version is a direct proof on ℂ.
  The variance asymptotics (1/4π)∫|∇ψ|² are due to Rider and Virág (for the planar process: *Complex determinantal processes and H¹ noise*, Electron. J. Probab. 12 (2007), 1238–1257; bibliographic data from the list of Osada–Shirai, not opened).
- **Existence of the field S**: H. Osada proved the conditional convergence of Σ1/(z−a) and both formulas (centred at z, and centred at 0 with the drift −z̄) for the Ginibre process (*Infinite-dimensional stochastic differential equations related to random matrices*, Probab. Theory Related Fields 153 (2012), 471–509; quoted from Osada–Shirai, not opened). Lemma 3.1 is self-contained.
- **Sections 4–8**: flux of the field as a flow with divergence n(λ)−1, blocks which export at most half of their points: [WCL]; existence by the marriage theorem and invariance by averaging: Sodin–Tsirelson, *Random complex zeroes II* (as quoted in [WCL]); adaptive partitions: [ESY26].
- (1.2) is Kostlan's theorem in the form of independent Bernoulli variables (Hough–Krishnapur–Peres–Virág); proved here.

References opened: [Be] R. J. Berman, *Sharp asymptotics for Toeplitz determinants, fluctuations and the Gaussian free field on a Riemann surface*, arXiv:1106.4902 (Theorem 1.1, Corollary 1.2, Section 2.1); see also R. J. Berman, *Sharp deviation inequalities for the 2D Coulomb gas and quantum Hall states, I*, arXiv:1906.08529 (Theorem 1.2: sub-Gaussian bound for planar ensembles with an additive error;
the error vanishes for the spherical ensemble). [ESY26] D. Elboim, Y. Spinka, O. Yakir, *Optimal matchings of randomly perturbed lattices*, arXiv:2506.16873. B. Rider, B. Virág, *The noise in the circular law and the Gaussian free field*, arXiv:math/0606663. H. Osada, T. Shirai, *Absolute continuity and singularity of Palm measures of the Ginibre point process*, Probab. Theory Related Fields (2015) (Section 2, formulas (2.4) and the next one).
[NS10] F. Nazarov, M. Sodin, *Random complex zeroes and random nodal lines*, arXiv:1003.4237 (as quoted in the sheet).

## 13. What an auditor should check first

1. (2.3): the projection P_t is onto the *whole* weighted Fock space H_t (all entire f), not onto polynomials of bounded degree; this is why the limit N → ∞ is taken before Hörmander's estimate is applied. For finite N the estimate ‖(I−P_{N,t})(ψu)‖ ≤ ‖V‖ would not follow, because ψf−V need not be a polynomial.
2. The range |t| ≤ 2ℓ² is what is needed: s ≈ ℓ² corresponds to deviations of the order of the number of points, where the probability is e^{−cℓ⁴}.
3. Lemma 4.2: E exp(c_2ε²|S_ε(z)|²) ≤ C uniformly in z and ε, and Jensen's inequality for the average over D(0,2L).
4. Section 6: κ_0 is fixed after C_6; the constants in Lemma 4.2 depend on κ_0 only. No invariance is used in Section 6, only that ℛ is an equivariant function of 𝒢.
5. Section 7: 𝔅(ω) is compact because every point of ω has finitely many admissible partners; the limit is taken in the weak-* topology with test functions 1_E(ω)·(cylinder in the ranks), so no topology on 𝖷 is needed.

**New compared with [WCL]:** Sections 2 and 3 and Lemma 4.2 (they replace the potential log|F|−|z|²/2 of the Gaussian entire function and its small-ball estimates), the fractional matching with Hall's theorem (it replaces the integer flow obtained from arg(F/σ)), and Section 7 (it replaces the i.i.d. labels and [WCL, Lemma 7.1]).

**Not claimed:** that ξ is a function of 𝒢, any decorrelation, any value of the constants.
