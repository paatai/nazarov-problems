Curated by Paata Ivanisvili

# N158 (local smoothing for the wave equation): line by line check of the 2026 manuscript, reader C

Source: *Local smoothing for the Euclidean wave equation*, 59 pp., dated 25 October 2026, manuscript without named human authors (public repository, one version, commit of 26 October 2026). PDF md5 `ffb6141b33c0e7f4514c40a347f3f976`. TeX md5: `introduction` 9fd3abb5…, `current` e1c90fd3…, `calculus` 7b93e9fb…, `energy` c8237afc…, `barrier` 376beecf…, `propagation` 547d54d7…, `transfer` 635cbdf1…, `dirichlet` edb6421e….
First version of this report: 23:33 PT, December 21, 2026; revised later (see the end). The files `second_check_N158*` and `deep_check_N158_B.md` were not opened.

## 1. Verdict

**The proof of Theorem 1.2 (critical annular estimate) and of Theorem 1.1 (local smoothing) is complete and correct: VALID.** I read and re-derived Sections 2–7 (through the proof of Theorem 1.1) and Appendix A. That is everything these two theorems use; the manuscript says so itself, and I found no hidden reference to Sections 8–12 or Appendices B–E. Those parts (consequences, sharpness, angular refinements, pencils) were **not** read and are not covered by the verdict.
No gap was found. Section 6 lists five places where I added a sentence. No computer formalization and no numerical computation is used as an argument. The numerical tests in Section 5 are evidence only.

**Answer to the sheet.** Theorem 1.1 is Sogge's conjecture in the form of the sheet for all d ≥ 2 and all 2d/(d−1) < q < ∞ (Section 3). The endpoint α = α(q) is not addressed (N219).

## 2. Table

Notation of the manuscript: n = space dimension, d = n−1, p_c = 2n/(n−1), h = 1/N, s = |τ|, a = Kh, σ = s/h; ℂ_𝐤 = {a+𝐤b}. H = quaternionic Hessian in the slots 1, 𝐢, 𝐣; C(A) = cofactor.

| Statement | Verdict | What I recomputed |
|---|---|---|
| (2.1)–(2.4), null coordinates, first order system | VALID | t = (T+b)/√2, s₀ = (b−T)/√2 give −∂_T²+Δ = 2∂_t∂_{s₀}+Δ_x. Phase X·ξ−T\|ξ\| = κ(s₀+v·x−\|v\|²t/2), κ = (ξ_b+\|ξ\|)/√2, v = ξ_x/κ, because (ξ_b−\|ξ\|)/√2 = −\|ξ_x\|²/(2κ); \|ξ\| = κ(1+\|v\|²/2)/√2. −wᵗC(p)w = κ\|w′−vw₀\|², kernel spanned by (1,v). Flux of a state is a null vector: q^T = \|q^X\| = (w₀²+\|w′\|²/2)/√2. e^{p·q} = exp(−κ\|ζ−vR\|²/2). |
| Lemma 2.1, (2.5) (conserved tensor) | VALID | D_{ℓa}(𝖷^μ−iq^μ) = −i∂_{w_{ℓa}}q^μ+i(C^μw_ℓ)_a = 0. So D_{ℓa}Ḡ = 0 and ∂_{w_{ℓa}}G = iV_{ℓa}G. Div 𝒵_ℓ = 2iΣ_μw_ℓᵗC^μ∂_μG = 2iw_ℓᵗ𝒫G = 0. ∇_{𝒵_ℓ}𝒵̄_m = −iδ_{ℓm}Σ_μ(GᵗC^μḠ)∂_μ is purely imaginary because C^μ is symmetric. Hence Re Div(𝒵⊗𝒵̄) = 0. |
| Quaternionic form (2.6)–(2.8), push-forward by Θ | VALID | Rows ē_αχ_μ represent χχ*. Multiplication by c ∈ ℂ_𝐤 on the auxiliary pair sends (G,𝐤G) to (c̄G,𝐤c̄G); −𝐢c𝐢 = c̄; −𝐤𝐢 = −𝐣. So ω_μ = zᵗC^μz/2+c^μη gives exactly the rows −𝐢Q, −𝐣Q. The second derivative term B^{IL}∂_I∂_LΘ vanishes: the two diagonal state blocks of B are equal, the mixed block is 0, and Re/Im of a holomorphic quadratic map satisfy ∂_{w₁a}∂_{w₁b}+∂_{w₂a}∂_{w₂b} = 0. |
| (2.9)–(2.13), chart, polarization, tangency | VALID | Θ(R,ζ,η) = (R²,Rζ,η−ζ·ζ/2), complex determinant 2R^{d+1}, J = 4\|R\|^{2d+2}. ME(v) = 2R(1,(v+W)/2,−W·v/2). ℓ(w)V^v = −(w−W)·(w−v)/2, so (∂Φ)V^v = 0 with ∂Φ = ℓ(W) = (−W·W/2,W,1); (∂W)V^v = (v−W)/(2Y). |
| Proposition 2.2 (wave current) | VALID | 2R/√J = (R/\|R\|)y^{−d/2}, \|ζ−vR\|² = y\|W−v\|². Right multiplication of all rows by one unit quaternion does not change the Gram matrix; g𝐢g⁻¹ = g²𝐢 = e𝐢, so the formula depends on Y only and is smooth on Y ≠ 0. V_T = (V_t−V_{s₀})/√2 = (1+W·v/2)/√2. |
| (2.15), time component | VALID | V_T = b₀+𝐤b₁ with b₀, b₁ real; the two parts of χ_T lie in the orthogonal planes gℂ_𝐢g⁻¹ and 𝐤gℂ_𝐢g⁻¹. So A⁰_{TT} = \|S₀u\|²+\|S₁u\|². Σ\|c\| ≤ Ch^{−n/2}‖f‖₂ on the torus. |
| Lemma 3.1 (Hessian calculus) | VALID | Diagonal entries: e_αē_β+e_βē_α = 0 for α ≠ β. ξξᵗ ↦ gg*. Product rule. For functions of P ∈ ℂ_𝐤^m: H_{ab} = 4∂_{P̄_a}∂_{P_b}u, G_a = 2(∂_{P̄_a}u)𝐢, H(Σ\|F_ν\|²) = 4J*J, G(ρ∘F) = 2J*(∂_{F̄}ρ)𝐢. Covariance H(u∘U) = U*(H(u)∘U)U in four slots. |
| Lemma 3.2 (Moore determinant, cofactor) | VALID | v*C(A)v = det(A\|_{v^⊥}) and det(A+tvv*) = det A+t v*C(A)v first for A > 0, then by polynomiality; Schur complement; C(A) kills the image of a singular A ≥ 0. |
| Lemma 3.3 (cofactor divergence in 3 slots) | VALID | Polarize; for rank one arguments g_jg_j* (m−1 of them) the polarized cofactor Q satisfies g_j*Q = 0; test with exponentials: row divergence = (Σg_j)*Q = 0; the constant coefficient symbol vanishes identically. Also confirmed symbolically for m = 2, 3 with random polynomials. |
| (3.10), (3.13), (3.14), Green's formula, boundary restriction | VALID | A:H(u) = A^ℝ:D²u = Div(A^ℝ∇u). If u = ρr then H(u) = ρH(r)+G(ρ)G(r)*+G(r)G(ρ)* on r = 0; the cross terms vanish on ν^⊥. |
| (4.1)–(4.4), Lemma 4.1 (fibres) | VALID | Φ = Y(1+W·W/2)−√2τ gives (4.2). F = (W/w₀,10Q) is holomorphic in (τ,P,Z), r = \|F\|²−1, H(r) = 4J*J, G(r) = 2J*F𝐢; J is n×(n+1) of rank n. Its null line is ⊥ G(r) and lies in ker H(\|Φ\|²), because the last row of J is 10∂Φ/a. dP∧dZ = √2aY^d(1+W·W/2)^{−1}dW∧dQ. ‖J_fib⁻¹‖ ≤ Cs. GG* ≤ H_fib(r) from \|F\| ≤ 1. ∂_ZΦ = (1−W·W/2)/√2. |
| (4.5)–(4.7), regularized current, density ceiling | VALID | ∂Φ does not depend on X, so averaging in X and the factor g(Q) keep tangency and conservation. C(H(r)) ≥ 0 has image ker H(r), entry (T,T) equal to det H_fib(r) > 0, and A:H(\|Φ\|²) = 0. ‖A⁰‖ ≤ Ch^{−n−2d} from (κ/y)^{d/2} ≤ Ch^{−d}. |
| (4.8), fibre potential | VALID | Theorem A.1 with B₀ = λ\|Φ\|², H_fib(B₀) of rank one, hence of determinant 0 < λμ (n ≥ 2), μ > 0 on the closed fibre; u ≤ 0. |
| (4.9)–(4.10), Schur splitting | VALID | A:H(u) = A:H(B₀+u) = A:Σ+μσ₀ and det H(B₀+u) = λμσ₀. |
| Proposition 4.2 (energy balance) | VALID | See 4.1 below. Tested numerically (Section 5). |
| Variation formulas, Lemma 4.3 | VALID | det((1−θ)B+θD) = θⁿdet D+(1−θ)θ^{n−1}C(D):B for rank B = 1; ∫₀¹(1−θ)θ^{n−1} = 1/(n(n+1)); n det D = C(D):B+C(D):H(u). So 𝓕 = (n−1)/(n+1)·X₀+(λn(n+1))^{−1}∫G(u)*C(D_u)G(u), and 𝓕 ≤ nX₀/(n+1). |
| Proposition 5.1 (fixed fibre) | VALID | See 4.2 below. |
| Lemma 6.1 (thin cylinder) | VALID | See 4.3 below. |
| Remark 6.2 | VALID | Δ[(1−cos T)p] = p cos T, Δg = p, L ≥ g. (Not needed.) |
| Proposition 6.3 (one cap on the torus) | VALID | ∫_b³s log(s/b)V ds = C∫₁^{3/b}t^{−1}log t·e^{−cbt/h}dt with b/h = 2K, uniformly in h. The normalization ‖f‖₂ = 1 is removed at the end by homogeneity. |
| Theorem 1.2 (removal of the period) | VALID | Kernel bound C_Mh^M(1+\|X\|)^{−M} for \|X\| ≥ 3, T ∈ [1,2] (phase gradient ≥ \|X\|−2 ≥ \|X\|/3). For X ∈ Q, Y ∉ 10Q: \|X−Y\| ≥ 4.5. Periodization on the torus of side 100: \|X−Y+100k\| ≥ 94.5\|k\|, coordinate by coordinate. Sum over unit cubes. |
| (7.3) and Theorem 1.1 | VALID | Section 3. |
| Theorem A.1 (Dirichlet problem) | VALID | See 4.4 below. |

## 3. From Theorem 1.2 to the conjecture of the sheet

*Statements compared.* Sheet (from Heo–Nazarov–Seeger, Acta Math. 206 (2011), §1): "Sogge raised the question whether the averaged inequality (1.2) could hold with a gain of almost 1/q derivatives compared to the fixed time estimate, i.e., with α > α(q) = d(1/2−1/q)−1/2, in the best possible range q > 2d/(d−1)". Theorem 1.1: "For n ≥ 2, 2 ≤ p < ∞ and ε > 0, ‖U(T)f‖_{L^p(ℝⁿ×I)} ≤ C_{n,p,ε}‖J^{s₊(p)+ε}f‖_{L^p(ℝⁿ)}. At p = 2 one can take ε = 0", with U(T) = e^{−iT|D|}, I = [1,2], J = (1−Δ)^{1/2}, s₊(p) = max{0,(n−1)/2−n/p}. With n = d, p = q: (d−1)/2−d/q = α(q), which is positive exactly for q > 2d/(d−1). Complex conjugation gives e^{+iT|D|}. So the theorem answers the question for every d ≥ 2, every q in the range, every α > α(q).

*Deduction, written out.* Let d ≥ 2, q_c = 2d/(d−1), P_N = φ(D/N) with φ ∈ C_c^∞(ℝ^d∖{0}), N ≥ 2. All norms on the left are over [1,2]×ℝ^d.
(1) ‖UP_Nf‖_{q_c} ≤ C(log(2+N))^{2/q_c}‖f‖_{q_c} (Theorem 1.2). (2) ‖UP_Nf‖₂ ≤ ‖φ‖_∞‖f‖₂ (Plancherel for each T).
(3) ‖UP_Nf‖_∞ ≤ CN^{(d−1)/2}‖f‖_∞. Divide the annulus into O(N^{(d−1)/2}) sectors of angle cN^{−1/2} about directions θ, with a smooth partition of unity. In a sector put ξ = N(ρθ+N^{−1/2}z), z ⊥ θ. Then T|ξ| = TNρ+T|z|²/((ρ²+|z|²/N)^{1/2}+ρ). The first term is a translation. The second one has bounded derivatives on the support, and the cutoff has bounded derivatives in (ρ,z). So the kernel of each piece has L¹ norm ≤ C.
(4) *Interpolation* (Riesz–Thorin). For q ≥ q_c write 1/q = (1−θ)/q_c, θ = 1−q_c/q. The power of N is θ(d−1)/2 = (d−1)/2−(d−1)q_c/(2q) = (d−1)/2−d/q = α(q), and the logarithm has the power (1−θ)2/q_c = 2/q. For 2 ≤ q ≤ q_c write 1/q = (1−θ)/2+θ/q_c, θ = d(1−2/q): no power of N, logarithm to the power 2θ/q_c = (d−1)(1−2/q). So

‖UP_Nf‖_q ≤ CN^{s₊(q)}(log(2+N))^{β(q)}‖f‖_q, β(q) = min{(d−1)(1−2/q),2/q}, 2 ≤ q ≤ ∞.

(5) *Dyadic sum.* Let 1 = χ₀(ξ)+Σ_{j≥1}φ(2^{−j}ξ), let φ̃ ∈ C_c^∞(ℝ^d∖{0}) be 1 on supp φ, and α = s₊(q)+ε. Then P_{2^j}f = P_{2^j}M_j(2^{−jα}J^αf), where M_j has the symbol φ̃(2^{−j}ξ)(2^{−2j}+|2^{−j}ξ|²)^{−α/2}, a bounded family of C_c^∞ functions of 2^{−j}ξ. So the kernels of M_j are bounded in L¹, and

Σ_{j≥1}‖UP_{2^j}f‖_q ≤ CΣ_{j≥1}2^{−jε}(1+j)^{β(q)}‖J^αf‖_q ≤ C_ε‖J^αf‖_q.

(6) *Low frequencies.* m_T(ξ) = χ₀(ξ)e^{−iT|ξ|}(1+|ξ|²)^{−α/2} satisfies |∂^γm_T(ξ)| ≤ C_γ|ξ|^{−|γ|}, uniformly in T ∈ [1,2]; use the Mihlin–Hörmander theorem (1 < q < ∞). This proves the conjecture for the interval [1,2]. For another compact interval use the scaling argument of [HNS, §10], valid for α ≥ 0. ∎

## 4. The four key steps in detail

**4.1 Energy balance (Prop. 4.2).** Test with η(z), z = (T,τ), on the *total* domain Ω = {r < 0}. H_{TT}(η) = Δ_zη is the only entry of H(η). For M with conserved columns and u = 0 on r = 0, Green's formula gives ∫uM_{TT}Δη = ∫ηM:H(u)−∫_{r=0}η(ν*Mν)∂_𝐧u; the terms with ∇η carry a factor u.
(i) M = A: ν*Aν = ν*A_wν, since the regularizer has image ⊥ G(r). With u = ρr, ρ ≥ 0, ∂_𝐧u = ρ|∇r|, dS = |∇r|δ(r)dzdζ, the boundary term is ∫ηρG(r)*A_wG(r)δ(r). Hence ΔX₀ = 𝓑−∫A:Σ−λ^{−1}∫det H(B₀+u).
(ii) M_θ = C(H(B₀+θu)): (M_θ)_{TT} = det D_{θu}. On r = 0 the compression of H(B₀+θu) to ν^⊥ is (H(B₀)+θρH(r))|_{ν^⊥}. The null vector of H(r) lies in ν^⊥ and in ker H(B₀), so this form is singular and ν*M_θν = det(…|_{ν^⊥}) = 0, for every θ and whatever the sign of the full Hessian is. Integration in θ and det H(B₀) = 0 give ΔE_z(u) = λ^{−1}∫det H(B₀+u). The sum is the claim. Smoothness in z comes from the fixed ellipsoid in (W,Q) and the parameter assertion of Theorem A.1.

**4.2 Fixed fibre (Prop. 5.1).** *Upper bound.* The symbols on η = hξ have derivatives ≤ C(hs)^{−d/2}σ^m e^{−Ψ}, Ψ = κy|W−v|²/2; kernels are ≤ C(…)J_h, J_h∗J_h ≤ CJ_h, J_h ≤ (Ds/h)ⁿJ_{Ds}, (hs)^{−d} = s^{−2d}σ^d. On the part of the wall where g(Q) ≠ 0: |Q| ≤ 1/20, so |W| ≥ (√3/2)w₀, |v| < w₀/3 and Ψ ≥ c₀σ with c₀ independent of γ. The regularizer is absorbed: P_*^d ≥ c_Dh^{M−n}‖g_T‖₂² = c_Dh^{n+4} and 50n−2 ≥ n+4. H_fib(rP_*) ≥ (1−C/D)P_*R uses R ≥ cs^{−2} and GG* ≤ R. Barrier v_* = C₁σ^{m₁}rP_*: det(B+αI) ≥ βα^d with β ≈ λ; so λ cancels in λμ, and 0 ≤ u/r ≤ C₁σ^{m₁}P_*. Then 𝓕 ≤ Ca²σ^m∫P_*^{d+1} ≤ Ca²σ^m‖g_T‖^{p_c}, by Young with exponent n/d. In the flux only G(|W|²/w₀²) = O(1/s) survives, because A_wG(|Φ|²) = 0: Δ𝓕 ≤ C(a/s)²σ^me^{−c₀σ}‖g_T‖^{p_c}.
*Lower bound.* For |W| ≤ γ, |Q| ≤ 1/400 the ball of radius h stays in g = 1 if K ≥ C/γ. Inverse of S₀: Ψ ≤ Cγ²σ, so μ ≥ m_X = c_γ(hs)^{−d}σ^{−m}e^{−C₂γ²σ}|g_T(X)|² in the ball. v_b = εm_X^{1/d}(l²−h²), H_fib(l²) = 6I. det(B+αI) = (β+α)α^d ≤ λm_X for α = 6εm_X^{1/d} ≤ 6ελ (ceiling). So −u ≥ εh²m_X^{1/d} at the centre and ∫(−u)μ ≥ c_γa²s^{2d}h²(hs)^{−n}σ^{−m}e^{−C₃γ²σ}‖g_T‖^{p_c}; h²s^{2d}(hs)^{−n} = σ^{n−2} since 2d−n = n−2, and 1+1/d = n/d = p_c/2.
*Order of constants:* c₀, C₃ depend on n and the annulus only; then γ with C₃γ² < c₀/2; then K(γ); then h < 1/(4K). All estimates are uniform for 2a ≤ s ≤ 3, T ∈ ℝ.

**4.3 Cylinder (Lemma 6.1).** With x = log(s/b) the radial equation is u_{xx} = Pu, P = s²(V+κ²) ≥ 0. ψ(x) = x+∫₀^x(x−z)Pψ dz and z(x−z)/x ≤ min(z,A−z) give x ≤ ψ ≤ Cx, C = exp(M+Cκ²). The bound is symmetric under x ↦ A−x. *Outward:* m(s) = ∫₀³sin(πT/3)H dT satisfies m″+m′/s ≤ (V+π²/9)m, as the boundary terms (π/3)(H(0)+H(3)) ≥ 0 have the good sign; so m(s) ≥ cm(b)log(3/s)/log(3/b). *Fixed region:* H(x)cos(√(M+1)v) is superharmonic in ℝ⁴; mean value inequality and a finite chain of balls. *Back:* barrier c m(b)D^{−1}cos(πT/2)u(|τ|) on |T| < 1, b < |τ| < 1. Total loss D^{−2}log(r/b). The constants depend on M only.

**4.4 Dirichlet problem (Theorem A.1).** A fourth periodic coordinate is added. Path g_t from u = r; both ends exceed det H(B₀); br ≤ u ≤ b′r by comparison; gradient and one-sided interior bound of D²ψ by the maximum principle (concavity of log det), using Lr ≥ cS, S = tr Q^{−1} ≥ c₀. Boundary: double tangential derivatives αD²r. *Mixed:* A = vν*−νv*−ν(ν*v)ν* is skew because Re ν*v = 0, Aν = v, and X = (e+Ax)·∇ satisfies Xr = O(|x|²) on the boundary: ∂_w(Xr)(0) = D²r(w,e)−|∇r|⟨w,v⟩ = 0. L(Xψ) = X log g_t since X generates quaternionic unitary motions. Barrier C₁|x|²−C₂r with H(|x|²) = 8I. *Double normal:* Q|_{ν^⊥} ≥ b′H(r)|_{ν^⊥} ≥ cI, Schur complement. In four slots every νe_α, α ≠ 0, is a tangential direction; that is why the extra slot is needed. Then Evans–Krylov, Schauder; the solution does not depend on the added variables by uniqueness; smooth dependence on parameters by the implicit function theorem after transport to a fixed domain.

## 5. Numerical tests (evidence only; own programs)

* *Conserved current:* n = 2, 3, 4, four random modes, 50 digits: relative column divergence < 2·10^{−28} (difference quotients with step 10^{−14}), |(∂Φ)χ| < 10^{−50}.
* *Cofactor divergence:* symbolic, m = 2, 3, three slots, random polynomials of degree ≤ 4: identically zero.
* *Both identities behind Prop. 4.2, with moving fibres:* n = 2, w₀ = 1/2, a/10 replaced by 3/10, λ = 3, z = (T,τ) = (0.4;0.8,0.5), an arbitrary v = ρr with ρ depending on all nine real variables (no equation is imposed; the identities do not need one), three waves with ξ = (0,3), (1,3), (−1,4). Laplacian in z by an eighth order difference scheme, fibre integrals by Gauss and trapezoidal rules (840 000 nodes). (ii): Δ_zE_z(v) = −952.173828, λ^{−1}∫det H(B₀+v) = −952.173833, relative difference 5·10^{−9}. (i): Δ_z∫(−v)A_{TT} = 23.52636492, boundary term minus ∫A:H(v) = 16.89477873+6.63158614 = 23.52636486, relative difference 3·10^{−9}. (With 508 000 nodes the differences are 3·10^{−7} and 2·10^{−7}, for two difference steps; so they come from the quadrature and decrease.) So there is no missing wall term.

## 6. Places where I added a sentence (no gap)

1. *Boundary C^{2,α} estimate on a flat quotient.* The cited Theorem 17.26′ of Gilbarg–Trudinger is stated for bounded domains in ℝⁿ. Its proof is local: near a boundary point flatten the boundary; the tangential derivatives h = D_ku solve a^{ij}D_{ij}h = f_k with bounded measurable coefficients, so D_{in}u is Hölder on the flat part by Theorem 9.31; D_{nn}u follows from the equation; combine with the interior Theorem 17.14. So it applies in a finite cover.
2. *Linear problem, method of continuity from Δ to L.* For L_t = (1−t)Δ+tL one has L_tr ≥ c > 0, so |w| ≤ C‖L_tw‖_∞|r|; with the Schauder estimates this gives solvability for all t.
3. *Lemma 6.1:* V is only continuous; then the radial solutions are C², which is enough for the maximum principle.
4. *Prop. 4.2:* the integrations by parts take place on the total domain in (z,ζ); this needs u smooth jointly in (z,ζ) up to r = 0. The parameter assertion of Theorem A.1 (values in every C^{k,α}) gives it.
5. *Section 7:* |X−Y+100k| ≥ 94.5|k| holds for the Euclidean norm because it holds in each coordinate.

## 7. Weakest points, and why they hold

1. **No wall term for the cofactor in the energy balance.** The full Hessian has no sign and the fibres move. It holds because r is the squared norm of a map holomorphic also in τ: the null line of H(r) is orthogonal to G(r) and lies in ker H(|Φ|²). Checked by hand and numerically.
2. **The current is conserved although the waves are summed before squaring.** This is Lemma 2.1; it uses constant symmetric coefficients. (For variable coefficients the estimate is false in general, in agreement with the role of this lemma.)
3. **Exponential gain at the wall against exponential loss in the interior.** The two exponents are c₀σ and C₃γ²σ; c₀ does not depend on γ, and K is chosen after γ.
4. **One rank-one direction in the background.** The exponent 1/d (not 1/n) needs m_X^{1/d} ≤ λ, and in the upper bound λ has to cancel. Both are verified; λ = h^{−30n} enters no final constant.
5. **Uniformity in h of the scalar lemma.** The only h-dependent quantity is ∫s log(s/b)V ds, which is bounded because b/h = 2K is fixed.

*Attempts to refute.* (a) Focusing data: (log N)^{1/p_c} is a lower bound for the constant in Theorem 1.2; the exponent 2/p_c is compatible. (b) Knapp data: no loss, compatible. (c) d = 2: Theorem 1.2 is the L⁴ estimate of Guth–Wang–Zhang with a logarithmic loss; random signs give a Córdoba type bound for planks with (log N)², larger than the known lower bounds. (d) Kakeya: the bush shows that one logarithm is necessary; the manuscript has more. (e) If the transverse form in −wᵗC(p)w were indefinite, the weights would not be Gaussians and the argument would stop; so it does not prove false statements for hyperbolic cones. (f) With one auxiliary time variable instead of two, the harmonic measure of the thin set is polynomially small and only a power loss would result; the logarithm comes from the plane.

## 8. Cited theorems

| Citation | Where used | Opened? hypotheses |
|---|---|---|
| Gilbarg–Trudinger, Theorems 6.14, 6.19 | linear Dirichlet problem in App. A | The pages of 6.14 and 6.19 were missing in the electronic copy (OCR text) that I could open. The same book, Theorem 8.14, repeats their content ("previously obtained in Chapter 6 (see Theorems 6.14 and 6.19)"): L strictly elliptic with C^∞(Ω̄) coefficients, c ≤ 0, ∂Ω ∈ C^∞: unique solution u ∈ C^∞(Ω̄) for smooth data. Theorem 6.6 (global Schauder estimate on C^{2,α} domains) was read. Hypotheses hold (no zero order term, smooth coefficients at a smooth solution); transfer to the flat quotient: Section 6.2. |
| Gilbarg–Trudinger, Theorem 17.14 | interior Evans–Krylov | Opened: "Let u ∈ C⁴(Ω) satisfy F[u] = 0 in Ω where F ∈ C²(Γ), F is elliptic with respect to u and satisfies (i)′ and (ii)′. Then for any Ω′ ⊂⊂ Ω we have the estimate [D²u]_{α;Ω′} ≤ C where α depends only on n, λ and Λ, and C depends in addition on \|u\|_{2;Ω}, dist(Ω′,∂Ω) and the first and second derivatives of F other than F_rr." (i)′, (ii)′: uniform ellipticity and concavity in r on the range of D²u. Satisfied by F = log det 𝓗(M)−log g_t on the compact convex set 𝒦. |
| Gilbarg–Trudinger, Theorem 17.26′ | boundary estimate | Opened: "Let Ω be a bounded domain in ℝⁿ with boundary ∂Ω ∈ C³ and let φ ∈ C³(Ω̄). Suppose that u ∈ C³(Ω̄)∩C⁴(Ω) satisfies F[u] = 0 in Ω, u = φ on ∂Ω, where F ∈ C²(Γ), F is elliptic with respect to u and satisfies (i)′, (ii)′. Then we have the estimate \|u\|_{2,α;Ω} ≤ C where α depends only on n, λ and Λ and C depends in addition on \|u\|_{2;Ω} and the first and second derivatives of F other than F_rr." Uses Theorem 9.31 (opened). See Section 6.1. |
| Evans, CPAM 35 (1982); Krylov, Izv. 46 (1982), 47 (1983) | same estimates | Evans: not accessible (subscription). Krylov 1983: only the abstract was read (C^{2+α} estimates on the boundary for uniformly elliptic equations, concavity not needed there). The statements used are the two theorems above, which the book proves completely. |
| Caffarelli–Nirenberg–Spruck, CPAM 37 (1984), Section 2 | method for mixed derivatives | Opened: (2.6) L(x_iu_k−x_ku_i) = (x_i∂_k−x_k∂_i)log ψ and the barrier argument for u_{αn}. Used as a model only; the proof is written out in App. A. |
| Grafakos, *Classical Fourier Analysis* (2014), Theorem 1.3.4 | interpolation | Opened: linear operators between L^p spaces of two σ-finite measure spaces, 1 ≤ p₀,p₁,q₀,q₁ ≤ ∞, norm ≤ M₀^{1−θ}M₁^θ. Applies with X = ℝⁿ, Y = I×ℝⁿ. |
| Grafakos, Theorem 6.2.7 | low frequencies, (6) above | Opened: \|∂^γm\| ≤ C_γ\|ξ\|^{−\|γ\|} for \|γ\| ≤ [n/2]+1 suffices, 1 < p < ∞. Theorem 6.1.2 (Littlewood–Paley) is needed only for Corollary 7.1, not for Theorem 1.1. |
| Mörters–Peres, Theorem 3.18 | interpretation in Section 6 | Opened: exit probabilities from an annulus, d = 2: (log R−log\|x\|)/(log R−log r). Not used in the proof. |
| Alesker, arXiv:math/0104209, Theorems 1.1.8, 1.1.9 | conventions for the Moore determinant | Opened: det(ᴿA) = P(A)⁴, P(Id) = 1, P homogeneous of degree m; det(C*AC) = det A·det(C*C). Agrees with "product of the m eigenvalues". |
| Alesker (2013), Zhu (2016), Baouendi–Treves (1982), Friedrichs (1954), Mabuchi, Aubin, Serre, Wan, Åhag et al. | context | Not opened. Nothing is taken from them without proof: the facts on the cofactor and the slice energy are proved in the manuscript and were re-derived here. |

## 9. Provenance and reception

Manuscript without named human authors; automated production is disclosed by the source. Not refereed. Only one version (commit of 26 October 2026); no erratum, withdrawal or objection was found (searches of December 21, 2026: web, arXiv, public status trackers). An earlier manuscript of the same source (24 September 2026) treats d = 3, q = 3 by another method. A computer formalization of the main statements is reported by the source, and one of the sharper annular estimate (13 November 2026) by a third party; neither was replayed here and neither is used.
Human accounts: X. Wang, expository paper, arXiv:2611.30274v2 (24 November 2026); A. Cohen, note of 3 December 2026 on his web page, which presents the same mechanism (Monge–Ampère energy of a conserved positive matrix field, superharmonic in the parameter) in a shorter form for the Kakeya maximal function; L. Guth, comment on a public commentary page (December 2026), a first impression without an assessment of correctness. Papers of F. Temur and X. Lai and several others use the result. No named expert has published a complete verification.

## 10. Proposed text for the sheet

```latex
\textbf{Literature status:} SOLVED (preprint of October 2026; proof read line by line by independent checkers of this project, no gap found).
\item \emph{Full range, all dimensions.} The manuscript \cite{LS26} (59~pp., 25~October 2026, no named human authors, not refereed) proves: for $d\ge2$, $2\le q<\infty$, $\varepsilon>0$ one has $\|e^{-it\sqrt{-\Delta}}f\|_{L^q(\R^d\times[1,2])}\le C\|f\|_{L^q_{\alpha}}$ with $\alpha=\max\{0,\frac{d-1}2-\frac dq\}+\varepsilon$. For $q>\frac{2d}{d-1}$ this is Sogge's conjecture. The proof reduces to the critical estimate at $q_c=\frac{2d}{d-1}$ for frequencies $\sim N$ with the loss $(\log N)^{2/q_c}$. It uses a conserved positive matrix field built from the wave continued to imaginary space-time points, and an energy defined by a quaternionic Monge--Amp\`ere equation, which is almost superharmonic in time and two auxiliary variables. Expositions: \cite{Wa2}, \cite{Co26}. The endpoint $\alpha=\alpha(q)$ is not covered (N219).
\bibitem{LS26} \emph{Local smoothing for the Euclidean wave equation}, manuscript without named human authors, 25~October 2026, 59~pp.
\bibitem{Wa2} X.~Wang, expository account of the proof, arXiv:2611.30274v2 (2026).
\bibitem{Co26} A.~Cohen, outline of the argument for the Kakeya maximal function, note, 3~December 2026.
```

(The first line presupposes that the other reader of this round agrees.)

---
Last revision: 00:16 PT, December 22, 2026 (numbers of Section 5, equation numbers, access to the cited papers).
