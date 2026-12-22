Curated by Paata Ivanisvili

# N010 — blind reconstruction A

22 December 2026, PT. Work began 05:38. Until 06:10 only `blind_statements_A.md` (md5 78b63279ae86365cc5e15ed94c16bc1f) was read; the state of this file at that time has the md5 210654573d74e7d92dddf958c1a75df8 (level 1). At 06:10 the file `blind_hints_A.md` (md5 eeb09d35edbdd42de92198ca89cc5bf3; routes without proofs) was opened. The proofs marked "level 2" use its routes; all details are written here.

## 0. Verdicts

| Statement | Verdict | Level | Remark |
|---|---|---|---|
| S1 | **VALID** | 1 | Section 1 |
| S2 | **VALID** | 2 | Section 4 |
| S3 | **VALID** | 2 | Section 4.6 |
| S4 (a) | **VALID** (with C = 5) | 1 | Section 2 |
| S4 (b) | **VALID** | 2 | from S3; the counting is level 1 (Section 2) |
| S5 | **VALID** | 2 | from S2; the reduction is level 1 (Section 3) |
| S6 (a) | **VALID** | 1 | Section 5 |
| S6 (b) | **VALID** | 2 | Section 5 |
| S6 (c), (d) | **VALID** | 2 | from (a) and (b); the reduction is level 1 (Section 5) |
| S7, c·Int ≤ A ≤ C | **VALID** | 1 | Section 6 |
| S7, C ≤ C log(d+1)·A | **VALID** | 2 | Section 6.2 |
| S8 | **NOT RECONSTRUCTED** | 2 (hint read) | Section 7: only the deduction S8 ⇒ sharpness of log(d+1) in S7, which needs a bound on the size of Z |
| S9 | **NOT RECONSTRUCTED** | 2 (hint read) | Section 8.3: (b) follows from (a); (a) is proved for T bounded in L^∞ by 2^{D/32}, hence (b) for sets of measure ≥ 2^{−D/16}; unbounded functions are missing |
| S10 | **VALID** | 2 | Section 8.2 |

## Conventions

⟨·,·⟩ is linear in the first argument. For z ∈ 𝔻 let k_z(ζ) = (1−z̄ζ)^{-1}; so ⟨f, k_z v⟩_{H²(ℂ^d)} = ⟨f(z), v⟩ and ‖k_z v‖² = |v|²/(1−|z|²). For an arc I with centre ζ_I let z_I = (1−|I|)ζ_I. All arcs have length measured by m, so |I| ≤ 1.

(dμ f,f) is defined on compact subsets K of 𝔻 by approximating a continuous f : K → H uniformly by simple functions with values in finite-dimensional subspaces; for f ≥ 0 scalar and F continuous, (dμ hF, hF) = |h|²(dμ F,F) on K, hence on 𝔻 by monotone convergence. If dim H = ∞, "countably additive" is understood weakly, so (μ(·)x,x) is a finite positive measure for every x, and ‖(μ(E)x,x)‖ ≤ ‖μ(𝔻)‖‖x‖².

## 1. S1

**Upper bound.** Let F : 𝔻 → H be analytic with ‖F(z)‖ ≤ 1, and let I be an arc. Let k = (1−|z_I|²)^{1/2} k_{z_I}, so ‖k‖_{H²} = 1 (if |I| = 1, then z_I = 0 and k = 1). For z = ρe^{iφ} ∈ Q_I and ζ_I = e^{iφ₀} we have |φ−φ₀| ≤ π|I| and ρ ≥ 1−|I|, so
|1 − z̄_I z| ≤ (1 − (1−|I|)²) + |φ−φ₀| ≤ 2|I| + π|I| ≤ 6|I|, and 1−|z_I|² = |I|(2−|I|) ≥ |I|.
Hence |k(z)|² ≥ 1/(36|I|) on Q_I. The function kF is in H²(H) and ‖kF‖ ≤ ‖k‖ = 1 (on 𝕋 we have ‖F‖ ≤ 1 a.e.). So
∫_{Q_I}(dμ F,F) ≤ 36|I| ∫_𝔻 |k|²(dμ F,F) = 36|I| ∫(dμ kF, kF) ≤ 36|I| C(μ).
This holds for every F with ‖F‖_∞ ≤ 1, in particular for those with ‖F‖ = 1 a.e. on 𝕋.

**Lower bound.** Let f ∈ H²(H), ‖f‖ = 1, f ≢ 0. For a unit vector e with ⟨f,e⟩ ≢ 0, log|⟨f,e⟩| ∈ L¹(𝕋), so log‖f‖ ∈ L¹(𝕋) (log‖f‖ ≥ log|⟨f,e⟩| and log⁺‖f‖ ≤ ‖f‖). Let h be the scalar outer function with |h| = ‖f‖ a.e. on 𝕋; then ‖h‖_{H²} = 1. For every unit e and z ∈ 𝔻, log|⟨f(z),e⟩| ≤ P[log|⟨f,e⟩|](z) ≤ P[log‖f‖](z) = log|h(z)|. Taking the supremum over e gives ‖f(z)‖ ≤ |h(z)|. So F = f/h is analytic (h has no zeros), ‖F(z)‖ ≤ 1 for all z, and ‖F(ζ)‖ = ‖f(ζ)‖/|h(ζ)| = 1 a.e. on 𝕋 (radial limits of f ∈ H²(H) exist a.e. in norm). Let ν = (dμ F,F), a finite positive measure (ν(𝔻) ≤ ‖μ(𝔻)‖). By the scalar Carleson embedding theorem
∫(dμ f,f) = ∫|h|² dν ≤ C sup_I ν(Q_I)/|I| · ‖h‖²_{H²} = C sup_I |I|^{-1}∫_{Q_I}(dμ F,F).
Taking the supremum over f, C(μ) ≤ C sup_F sup_I |I|^{-1}∫_{Q_I}(dμ F,F), where F ranges over functions with ‖F(z)‖ ≤ 1 and ‖F‖ = 1 a.e. on 𝕋. This proves both forms.

**The form with Φ.** For Φ analytic with values in the contractions and a unit x, F = Φx is analytic with ‖F(z)‖ ≤ 1, and Int(Φ^*μΦ) = sup_I sup_{|x|=1} |I|^{-1}∫_{Q_I}(dμ Φx,Φx). Conversely every F with ‖F(z)‖ ≤ 1 is Φe for Φ(z)y = ⟨y,e⟩F(z), a contraction. So the two suprema coincide. **S1 is VALID.**

Remark. This gives a sanity check of S2: S1 says that inner functions F suffice as test functions; S4 (b) says that inner functions of low McMillan degree do not.

## 2. S4

**(a).** Let r = 1−e^{−d}, f = Σa_nz^n, Σ|a_n|² ≤ 1, a_n ∈ ℂ^d. For |z| ≤ r and M ≥ 0
|Σ_{n>M}a_nz^n| ≤ r^{M+1}(1−r)^{−1/2} = e^{d/2}r^{M+1} ≤ e^{d/2}exp(−(M+1)e^{−d}).
Let M = ⌈e^d(d/2+log 4d)⌉; then the tail is at most 1/(4d), and M+1 ≤ 2de^d for d ≥ 2. For polynomials p = Σ_{n≤M}a_nz^n and q = Σ_{n≤M}b_nz^n we have sup_{|z|≤r}|p−q| ≤ (M+1)^{1/2}‖a−b‖. The unit ball of ℂ^{d(M+1)} = ℝ^D, D = 2d(M+1), has a ρ-net of at most (1+2/ρ)^D points inside it, ρ = (4d(M+1)^{1/2})^{−1}. So the unit ball of H²(ℂ^d) is contained in the union of (1+8d(M+1)^{1/2})^{2d(M+1)} balls of radius 1/(2d) with polynomial centres. The logarithm of this number is at most 4d²e^d·log(1+12d^{3/2}e^{d/2}) ≤ 4d²e^d·3d = 12d³e^d ≤ exp(5d) for d ≥ 2. **S4 (a) is VALID** (with C = 5).

**(b), from S3.** Let k ≤ exp(d^{1−ε}) and r = 1−e^{−d}. Products of contractions satisfy ‖ΠA_i−ΠA_i'‖ ≤ Σ‖A_i−A_i'‖, so it is enough to approximate each factor on |z| ≤ r with error at most 1/(2dk).
- *Rational inner functions of McMillan degree j ≤ k* are Θ = UΠ_{i≤m}(I−P_i+b_{a_i}P_i), m ≤ j, with U unitary, P_i = v_iv_i^* of rank one and b_a(z) = (z−a)/(1−āz), a ∈ 𝔻 (Potapov's factorization). *Proof.* det Θ is a finite Blaschke product; let m be its number of zeros in 𝔻. It has m poles, and the McMillan degree is the sum over the poles of the largest pole order among the minors of Θ; so m ≤ j. If m = 0, then Θ^{−1} = (det Θ)^{−1}adj Θ is analytic and bounded in 𝔻 and equals Θ^* on 𝕋, so ‖Θ(z)‖ ≤ 1 and ‖Θ(z)^{−1}‖ ≤ 1, Θ(z) is unitary for z ∈ 𝔻, and 0 = ∂∂̄‖Θx‖² = ‖Θ'x‖² shows that Θ is constant. If m ≥ 1, choose a ∈ 𝔻 and a unit vector v with Θ(a)v = 0, and let P = vv^*, B = I−P+b_aP. Then ΘB^{−1} = Θ(I−P)+b_a^{−1}ΘP is rational without poles in the closed disc and unitary on 𝕋, so it is inner, and its determinant det Θ/b_a has m−1 zeros. Induction gives the factorization. ∎ We have ‖vv^*−v'v'^*‖ ≤ 2|v−v'|. If 1−|a| ≤ δ, then |b_a(z)+a| = |z|(1−|a|²)/|1−āz| ≤ 2δe^d for |z| ≤ r; so for δ = e^{−d}/(16dk) the factor is within 1/(8dk) of the constant I−P−aP. For |a| ≤ 1−δ the function a ↦ b_a(z) has Lipschitz constant ≤ 3δ^{−2} for |z| ≤ r (the derivatives in a and ā are at most δ^{−1} and 2δ^{−2}). So each factor has a net of at most exp(C(d log(dk)+d)) elements with error ≤ 1/(2dk), U has a net of (Cd)^{2d²} elements, x one of (Cd)^{2d}. The logarithm of the number of products (all j ≤ k) is at most Ck(d log(dk)+d)+Cd²log d ≤ exp(d^{1−ε/2}) for d ≥ d₀(ε).
- *Products z^{N_1}⋯z^{N_k}x.* z^N = Σ_n z^nE_n with the spectral projections E_n. On |z| ≤ r we have |z^n| ≤ exp(−ne^{−d}) ≤ 1/(16dk) for n > M' = ⌈e^d log(16dk)⌉. So z^N is within 1/(16dk) of VD(z)V^*, V unitary, D(z) = diag(z^{l(1)},…,z^{l(d)}), l(i) ∈ {0,…,M'}∪{∞}, z^∞ = 0. Since ‖VDV^*−V'DV'^*‖ ≤ 2‖V−V'‖ for contractions D, one factor has a net of (Cdk)^{2d²}(M'+2)^d elements with error ≤ 1/(8dk). The logarithm for all k factors and x is at most Ck d²(log(dk)+d) ≤ exp(d^{1−ε/2}) for d ≥ d₀(ε).
In both cases the family 𝓕, as a set of contraction-valued functions ℂ → ℂ^d, satisfies the hypothesis of S3 with N = 1 and ε/2 in place of ε. The conclusion of S3 for N = 1 is exactly ∫|h|²(dμ F,F) ≤ ‖h‖² for F ∈ 𝓕, h ∈ H², and C(μ) ≥ c_{ε/2}(log d/log 2)². With S3 (Section 4.6), **S4 (b) is VALID.**

## 3. S5, from S2

Let ε be as in S5. For i with d_i large, add to P_{H_i}T the constant functions x, x ∈ H_i, |x| ≤ 1. They are covered by (1+2d_i)^{2d_i} balls of radius 1/d_i, so the enlarged set T_i satisfies the hypothesis of S2 with ε/2 if d_i ≥ d₀(ε). S2 gives μ_i on H_i with ∫(dμ_i g,g) ≤ 1 for g ∈ T_i and C(μ_i) ≥ c log²d_i. The constants give ‖μ_i(𝔻)‖ ≤ 1. Choose i_1 < i_2 < ⋯ with c log²d_{i_k} ≥ 4^k and let μ = Σ_k2^{−k}μ_{i_k}, where μ_{i_k} acts on H_{i_k} and is zero on its complement. Since the H_i are orthogonal, ‖μ(E)‖ = sup_k2^{−k}‖μ_{i_k}(E)‖ ≤ 1/2, and (μ(·)x,x) = Σ_k2^{−k}(μ_{i_k}(·)P_{i_k}x,P_{i_k}x) is countably additive. For f ∈ T, ∫(dμ f,f) = Σ_k2^{−k}∫(dμ_{i_k}P_{i_k}f,P_{i_k}f) ≤ 1, and C(μ) ≥ 2^{−k}C(μ_{i_k}) ≥ 2^k for all k. So C(μ) = ∞. With S2 (Section 4), **S5 is VALID.**

## 4. S2 (level 2) and S3

### 4.1 Reduction to finitely many functions
Let μ be supported in {|z| ≤ 1−e^{−d}} and let T be covered by N balls of radius 1/d in the metric of S2. In every ball that meets T choose a point of T; let T₀ be the set of these points, |T₀| ≤ N. For f ∈ T there is g ∈ T₀ with |f−g| ≤ 2/d on supp μ. Since (Ah,h) ≤ tr(A)|h|² for A ≥ 0,
(∫(dμ f,f))^{1/2} ≤ (∫(dμ g,g))^{1/2} + (2/d)(tr μ(𝔻))^{1/2}.  (4.1)
For small d (d < d₀(ε)) take μ = vv^*δ₀, |v| = 1: then ∫(dμ f,f) = |⟨f(0),v⟩|² ≤ ‖f‖² ≤ 1 for all f in the unit ball of L², and C(μ) = 1 ≥ c_ε log²d if c_ε ≤ log^{−2}d₀. So let d ≥ d₀(ε), with d₀(ε) large enough for all statements "for d large" below.

### 4.2 The construction
Let n = ⌊d^{ε/8}⌋ and L = ⌈exp(d^{1−ε/2})⌉. For j = 0,1,…,n divide 𝕋 into L^j arcs of length L^{−j} ("level j"), so that every partition refines the previous one; let K_j(J) be the arc of level j that contains an arc J of a finer level. For every arc K of a level j ∈ {1,…,n} let u_K be a random vector in ℂ^d with independent coordinates of law N_ℂ(0,1/d) (density ∝ exp(−d|t|²)), all u_K independent. Let n_j = ⌈L^{j+1/2}⌉ and θ = (8n log L/d)^{1/2} ≤ 4d^{−3ε/16}.

*The good event 𝒢:* (i) ½ ≤ |u_K|² ≤ 2 for all K; (ii) |⟨u_K,u_{K'}⟩| ≤ θ for K ≠ K'. Since d|u_K|² is a sum of d independent exponential variables, (i) fails with probability at most 3L^n·2e^{−0.09d}, and n log L = O(d^{1−3ε/8}) = o(d). Given u_{K'} with |u_{K'}|² ≤ 2, ⟨u_K,u_{K'}⟩ has law N_ℂ(0,|u_{K'}|²/d), so (ii) fails with probability at most 9L^{2n}exp(−dθ²/2) = 9L^{−2n}. So P(𝒢) → 1 as d → ∞. On 𝒢 the Gram matrix of any n of the vectors has norm at most 2+nθ ≤ 3 for d large.

*Atoms.* For an arc J of level l ∈ {2,…,n} with centre ζ_J let z_J = (1−L^{−l})ζ_J (so z_J ∈ Q_J) and R_J : ℂ^d → ℂ,
R_Jy = Σ_{1≤j<l}(l−j)^{−1} ζ̄_J^{n_j}⟨y,u_{K_j(J)}⟩ (level 0 carries no vector).
J is *good* if dist(ζ_J,∂K_j(J)) ≥ L^{−j−1/4} for all 1 ≤ j < l (distances in normalized arc length). For each j the bad arcs of level l make up a fraction at most 4L^{−1/4}; so the good arcs of level l have total length at least 1−4nL^{−1/4}. Let
μ = Σ_{l=2}^nΣ_{J good, level l}|J|R_J^*R_Jδ_{z_J}.
It is a finite sum of rank-one point masses, and 1−|z_J| ≥ L^{−n} ≥ exp(−n(d^{1−ε/2}+1)) ≥ e^{−d} for d large. On 𝒢, |R_J|² ≤ (Σ_j(l−j)^{−1}√2)² ≤ 2H_n² (H_n the harmonic number), so tr μ(𝔻) ≤ 2nH_n² and, by (4.1), it is enough to bound ∫(dμ g,g) for g ∈ T₀.

### 4.3 Lower bound for C(μ) on 𝒢
Let 𝒥_j be a Jackson kernel of degree at most n_j/2: a trigonometric polynomial, 𝒥_j ≥ 0, ∫𝒥_j = 1, ∫_{|θ|>t}𝒥_j ≤ C(n_jt)^{−3}. Let v_j = 𝒥_j * Σ_{K of level j}1_Ku_K, so |v_j| ≤ √2, and f_j = z^{n_j}v_j, an analytic polynomial with frequencies in [n_j/2, 3n_j/2]; these intervals are disjoint for different j. Let F* = n^{−1/2}Σ_{j=1}^nf_j. Then ‖F*‖² = n^{−1}Σ_j‖v_j‖² ≤ n^{−1}Σ_jL^{−j}Σ_K|u_K|² ≤ 2.
Let J be good, of level l. For 1 ≤ i < l, by Bernstein's inequality for polynomials of degree ≤ 2L^{i+1/2}, |f_i(z_J)−f_i(ζ_J)| ≤ L^{−l}·2L^{i+1/2}·√2 ≤ 3L^{i+1/2−l}; and |v_i(ζ_J)−u_{K_i(J)}| ≤ 2√2·C(n_iL^{−i−1/4})^{−3} ≤ CL^{−3/4}. For i ≥ l, |f_i(z_J)| ≤ (n_i+1)√2·(1−L^{−l})^{n_i/2} ≤ 4L^{n+1}exp(−½L^{1/2}). So
F*(z_J) = n^{−1/2}(Σ_{1≤i<l}ζ_J^{n_i}u_{K_i(J)} + e_J), |e_J| ≤ C(L^{−1/2}+nL^{−3/4}) → 0.
Hence R_JF*(z_J) = n^{−1/2}Σ_{j<l}(l−j)^{−1}[|u_{K_j}|² + Σ_{i<l,i≠j}ζ_J^{n_i−n_j}⟨u_{K_i},u_{K_j}⟩ + ζ̄_J^{n_j}⟨e_J,u_{K_j}⟩], and |R_JF*(z_J)| ≥ n^{−1/2}(½H_{l−1} − nH_nθ − 2H_n|e_J|) ≥ ¼n^{−1/2}H_{l−1} for d large, because nH_nθ ≤ Cd^{−ε/16}log d. So
∫(dμ F*,F*) ≥ (1−4nL^{−1/4})(16n)^{−1}Σ_{l=2}^nH_{l−1}² ≥ c log²n, and C(μ) ≥ (c/2)log²n.
The point is that F* supplies the phases ζ^{n_j} that R_J removes, so that the full triangular part Σ_{j<l}1/(l−j) of the Hilbert matrix appears.

### 4.4 One bounded function and one box
Let F be the Poisson integral of a function on 𝕋 with |F| ≤ 1, *fixed, that is, independent of the vectors u_K*, and let I be an arc of level k ∈ {0,…,n}.

**Claim.** On 𝒢, with probability at least 1−exp(−cdL²/n) (over the u_K), S := Σ_{J⊂I, J good, level l≥max(k,2)}|J||R_JF(z_J)|² ≤ C₂|I|, with C₂ absolute.

*Decomposition.* For J ⊂ I of level l write R_JF(z_J) = p_J+q_J+r_J, where p_J contains the terms with j < k (past), q_J those with j ∈ {k,k+1} (present), and r_J those with j ≥ k+2 (future). Then |R_JF(z_J)|² ≤ 3(|p_J|²+|q_J|²+|r_J|²).

*A matrix that dominates all levels.* Since F is a Poisson integral, |⟨F(z),y⟩|² ≤ ∫P_z|⟨F,y⟩|²dm, that is, F(z)F(z)^* ≤ ∫P_zFF^*dm. So for l ≥ k
G_l := Σ_{J⊂I, level l}|J|F(z_J)F(z_J)^* ≤ ∫W_lFF^*dm, W_l = Σ_{J⊂I, level l}|J|P_{z_J}.
With h = L^{−l}, P_{z_J}(ζ) ≤ Ch/(h²+|ζ−ζ_J|²). Comparing the sum over J with an integral, W_l(ζ) ≤ C, and W_l(ζ) ≤ C|I|h/dist(ζ,I)² ≤ C|I|²/dist(ζ,I)² if dist(ζ,I) ≥ |I|. So W_l ≤ W := C(1+dist(ζ,I)/|I|)^{−2}, with the same C for all l ≥ k. Hence G_l ≤ G := ∫WFF^*dm for all l ≥ k, and tr G ≤ ∫W|F|²dm ≤ C|I|. The matrix G depends only on F and I.

*Past* (1 ≤ j < k). For J ⊂ I, K_j(J) = K_j(I); let u_j = u_{K_j(I)}. Since ζ_J, ζ_I ∈ I, the phase ζ_J^{n_j} differs from ζ_I^{n_j} by at most 2πn_j|I| ≤ 13L^{j+1/2−k}. So p_J = ⟨F(z_J),w_l⟩+e'_J with w_l = Σ_{1≤j<k}(l−j)^{−1}ζ_I^{n_j}u_j and |e'_J| ≤ CL^{−1/2}, and
Σ_{J level l}|J||⟨F(z_J),w_l⟩|² = w_l^*G_lw_l ≤ |G^{1/2}w_l|² = |Σ_{1≤j<k}(l−j)^{−1}ζ_I^{n_j}G^{1/2}u_j|².
The matrix [1/(l−j)]_{l≥k, j<k}, that is [1/(p+q−1)]_{p,q≥1} with p = l−k+1, q = k−j, is a corner of the Hilbert matrix, so its norm on ℓ² (and on ℓ²(ℂ^d)) is at most π. Summing over l,
Σ_{l≥k}w_l^*G_lw_l ≤ π²Σ_{j<k}|G^{1/2}u_j|² = π²tr(GΣ_{j<k}u_ju_j^*) ≤ π²‖Σ_{j<k}u_ju_j^*‖tr G ≤ C|I| on 𝒢.
The errors e'_J contribute at most Cn|I|/L. So Σ|J||p_J|² ≤ C|I|: *no probability is used.*

*Present.* For l ≥ k+1 the term with j = k is at most (l−k)^{−2}|⟨F(z_J),u_I⟩|² in square, and Σ_{J level l}|J||⟨F(z_J),u_I⟩|² = u_I^*G_lu_I ≤ |u_I|²tr G ≤ C|I|. For l ≥ k+2 and an arc K' ⊂ I of level k+1, Σ_{J⊂K', level l}|J||⟨F(z_J),u_{K'}⟩|² ≤ |u_{K'}|²Σ_{J⊂K'}|J||F(z_J)|² ≤ 2|K'|. The factors (l−k)^{−2} and (l−k−1)^{−2} are summable over l, so Σ|J||q_J|² ≤ C|I| on 𝒢.

*Future.* X := Σ|J||r_J|² is a nonnegative quadratic form in the independent Gaussian vectors u_K, K ⊂ I of levels ≥ k+2; write u_K = d^{−1/2}g_K. For arbitrary vectors w_K,
Σ_J|J||Σ_{j≥k+2}(l−j)^{−1}ζ̄_J^{n_j}⟨F(z_J),w_{K_j(J)}⟩|² ≤ (π²/6)Σ_{K level ≥k+2}|w_K|²Σ_{J⊂K}|J||F(z_J)|² ≤ (π²/6)nL^{−2}|I|Σ|w_K|²,
because Σ_{J⊂K}|J| ≤ n|K| and |K| ≤ L^{−2}|I|. So X = d^{−1}⟨Bg,g⟩ with B ≥ 0, ‖B‖ ≤ 2nL^{−2}|I|, and EX = d^{−1}tr B = d^{−1}Σ_J|J|Σ_{j≥k+2}(l−j)^{−2}|F(z_J)|² ≤ 2n|I|/d ≤ |I| for d large. If λ_i are the eigenvalues of B and γ_i are independent with law N_ℂ(0,1), then E exp(t|γ|²) = (1−t)^{−1} ≤ exp(1.4t) for 0 ≤ t ≤ ½. So for λ = 2‖B‖, P(⟨Bg,g⟩ ≥ 2tr B+s) ≤ exp(1.4tr B/λ−(2tr B+s)/λ) ≤ e^{−s/λ}, and
P(X ≥ 2EX+|I|) ≤ exp(−d|I|/(2‖B‖)) ≤ exp(−dL²/(4n)).  (4.2)
*This is the only place where the independence of F and the vectors is used, and the factor L² comes from the fact that I contains L² arcs of level k+2.* The claim follows. ∎

### 4.5 End of the proof of S2
Let f ∈ T₀ (chosen before the vectors u_K). Write f = f_++f_−, f_+ ∈ H²(ℂ^d), f_− = conj(g), g ∈ H²(ℂ^d), ‖f_+‖²+‖g‖² = ‖f‖² ≤ 1. As in Section 1, f_+ = hF with h outer, |h| = |f_+| on 𝕋, and |F| ≤ 1 on 𝔻; g = h'G in the same way. The functions F and Ḡ are Poisson integrals of bounded functions, and (dμ f_−,f_−) = |h'|²(dμ Ḡ,Ḡ). So
∫(dμ f,f) ≤ 2∫|h|²(dμ F,F)+2∫|h'|²(dμ Ḡ,Ḡ).
By the scalar Carleson theorem it is enough to bound the Carleson constants of (dμ F,F) and (dμ Ḡ,Ḡ). Let I be any arc, |I| ≥ L^{−n} (otherwise Q_I contains no atom), and choose k with L^{−k} ≤ |I| < L^{−k+1} (k = 0 if |I| = 1). If z_J ∈ Q_I, J of level l, then L^{−l} ≤ |I| gives l ≥ k, and z_J ∈ Q_K for the arc K ⊃ J of level k. The arcs of level k that meet I have total length ≤ 3|I|. So it suffices to have the estimate of 4.4 for all arcs I of the levels 0,…,n and for the at most 2N functions F, Ḡ. By (4.2) this fails, on 𝒢, with probability at most 2N·2L^n·exp(−dL²/(4n)) (there are at most 2L^n arcs of the levels 0,…,n). Since log N ≤ exp(d^{1−ε}), n log L ≤ d, and dL²/(4n) ≥ L² ≥ exp(2d^{1−ε/2}), this tends to 0. Hence for d ≥ d₀(ε) there is a realization on 𝒢 with ∫(dμ f,f) ≤ C₁ for all f ∈ T₀, C₁ absolute, and with C(μ) ≥ c log²n. By (4.1), ∫(dμ f,f)^{1/2} ≤ C₁^{1/2}+(2/d)(2nH_n²)^{1/2} ≤ (2C₁)^{1/2} for f ∈ T, d large. So μ/(2C₁) has the properties of S2, with C(μ/(2C₁)) ≥ c log²n ≥ c_ε log²d because log n ≥ (ε/16)log d. **S2 is VALID.** (c_ε is of order ε² here.)

### 4.6 S3
Let 𝒯₀ ⊂ 𝒯 be the set of chosen points as in 4.1 (|𝒯₀| ≤ N₀ := exp(exp(d^{1−ε}))), and let 𝒩 be a ¼-net of the unit sphere of ℂ^N, |𝒩| ≤ 9^{2N} ≤ 9^{2d}. For Θ ∈ 𝒯₀ and y ∈ 𝒩, F = Θy is analytic with |F| ≤ 1. So the estimate of 4.4 holds for all these functions and all arcs of the levels 0,…,n with probability → 1 on 𝒢 (the union bound has at most N₀9^{2d}3L^n terms). For B ≥ 0 on ℂ^N we have ‖B‖ ≤ 2max_{y∈𝒩}(By,y): if (By₀,y₀) = ‖B‖ and |y−y₀| ≤ ¼, then (By,y)^{1/2} ≥ ‖B‖^{1/2}−‖B‖^{1/2}/4. Hence, as in 4.5, Int(Θ^*μΘ) ≤ C₃ for Θ ∈ 𝒯₀, and by the theorem that may be used, C(Θ^*μΘ) ≤ C·C₃log²(N+1). For Θ ∈ 𝒯 let Θ₀ ∈ 𝒯₀ with ‖Δ(z)‖ ≤ 2/d on supp μ, Δ = Θ−Θ₀. Then ∫(dμ Δg,Δg) ≤ (4/d²)∫|g|²d(tr μ) ≤ (4/d²)C·sup_I tr μ(Q_I)/|I|·‖g‖², and tr μ(Q_I) ≤ 2H_n²·3(n+1)|I|. So C(Θ^*μΘ)^{1/2} ≤ (CC₃)^{1/2}log(N+1)+o(1) for all Θ ∈ 𝒯. Therefore μ' = μ/(C₄log²(N+1)) satisfies ∫(dμ' Θg,Θg) ≤ ‖g‖² for all Θ ∈ 𝒯, g ∈ H²(ℂ^N), and C(μ') ≥ c log²n/(C₄log²(N+1)) ≥ c_ε(log d/log(N+1))². For small d use a point mass at 0 as in 4.1 (|Θ(0)g(0)| ≤ ‖g‖). **S3 is VALID.**

## 5. S6

**(a).** Fix the orthonormal basis that defines μ̄. For f ∈ H²(H) let f^♮(z) = conjugate of f(z̄), coordinatewise. If f = Σa_nz^n, then f^♮ = Σā_nz^n, so f ↦ f^♮ is a conjugate-linear isometry of H²(H) onto itself. For A ≥ 0 and u ∈ H, (Aū,ū) is the complex conjugate of (Āu,u), and both are real; so (Aū,ū) = (Āu,u). Hence
∫(dμ^∨ f,f) = ∫(dμ(w) f(w̄), f(w̄)) = ∫(dμ̄ f^♮, f^♮),
and the suprema over the unit ball agree. **S6 (a) is VALID.**

**(b) (level 2).** Let d ≥ 2, q = 16, n_j = q^j (1 ≤ j ≤ d), and for 2 ≤ l ≤ d let ρ_l = 1−q^{−(l−1/2)}. Let
μ = Σ_{l=2}^dσ_l, σ_l on the circle |z| = ρ_l, dσ_l(ρ_lζ) = R_l(ζ)^*R_l(ζ)dm(ζ), R_l(ζ)y = Σ_{j<l}(l−j)^{−1}ζ̄^{n_j}y_j (y ∈ ℂ^d).
Then μ(𝔻) is diagonal with the entries Σ_{l>j}(l−j)^{−2} ≤ π²/6, because ∫ζ^{n_i−n_j}dm = 0 for i ≠ j.
*Lower bound for C(μ).* Let f = d^{−1/2}Σ_jz^{n_j}e_j, ‖f‖ = 1. Then R_l(ζ)f(ρ_lζ) = d^{−1/2}Σ_{j<l}(l−j)^{−1}ρ_l^{n_j}, and ρ_l^{n_j} ≥ 1−n_j(1−ρ_l) ≥ 1−q^{−1/2} ≥ ¾ for j < l. So ∫(dμ f,f) ≥ (9/16)d^{−1}Σ_{l=2}^dH_{l−1}² ≥ c log²d.
*Upper bound for C(μ̄).* μ̄ = Σσ̄_l with R̄_l(ζ)y = Σ_{j<l}(l−j)^{−1}ζ^{n_j}y_j. Let f = (f_j) ∈ H²(ℂ^d), f_j = Σ_ma_{j,m}z^m. The coefficient of ζ^s in R̄_l(ζ)f(ρ_lζ) is Σ_{j<l, n_j≤s}(l−j)^{−1}ρ_l^{s−n_j}b_j, where b_j = b_j^{(s)} = a_{j,s−n_j}. So
∫(dμ̄ f,f) = Σ_sΣ_l|Σ_{j<l, n_j≤s}(l−j)^{−1}ρ_l^{s−n_j}b_j^{(s)}|².
Fix s, and let k be the largest index with n_k ≤ s (if s < q, all terms are zero).
- If l ≤ k, then j ≤ k−1, so s−n_j ≥ n_k−n_{k−1} ≥ n_k/2 and ρ_l^{s−n_j} ≤ exp(−½q^{k−l+1/2}). These l contribute at most Σ_{l≤k}2exp(−q^{k−l+1/2})|b|² ≤ C|b|², |b|² = Σ_j|b_j|².
- If l > k, then all j ≤ k are allowed, and ρ_l^{s−n_j} = ρ_l^s·ρ_l^{−n_j}, where ρ_l^s ≤ 1 does not depend on j. Since n_j(1−ρ_l) ≤ q^{j−l+1/2} ≤ q^{−1/2}, |ρ_l^{−n_j}−1| ≤ 4q^{j−l+1/2}. The matrix [1/(l−j)]_{l>k≥j} is a corner of the Hilbert matrix, with norm ≤ π; the matrix [(l−j)^{−1}4q^{−(l−j)+1/2}]_{l>j} has row and column sums ≤ 8q^{−1/2}, so its norm is ≤ 2. So these l contribute at most C|b|².
Summing over s, ∫(dμ̄ f,f) ≤ CΣ_sΣ_j|a_{j,s−n_j}|² ≤ C‖f‖². So C(μ̄) ≤ C. For conjugate phases only corners of the Hilbert matrix occur, for the phases of μ its full triangular part. **S6 (b) is VALID.**

**(c).** Let μ₀ be the measure of (b): C(μ̄₀) ≤ C₀ and C(μ₀) ≥ c₀log²d. If S(μ̄) = S(μ), then c₀log²d ≤ C(μ₀) ≤ L·S(μ₀) = L·S(μ̄₀) ≤ L·C(μ̄₀) ≤ LC₀. If S(μ^∨) = S(μ), then S(μ₀) = S(μ₀^∨) ≤ C(μ₀^∨) = C(μ̄₀) ≤ C₀ by (a), with the same conclusion.

**(d).** Let d_k = 2^{2^k}, let μ_k be the measure of (b) for d_k, and let μ = ⊕_kμ_k on ⊕_kℂ^{d_k}; μ̄ is formed with the union of the bases. Then ‖μ(E)‖ ≤ sup_k‖μ_k(𝔻)‖ ≤ π²/6 (μ_k(𝔻) is diagonal, see (b)), and μ is weakly countably additive. For f = ⊕f_k, ∫(dμ̄ f,f) = Σ_k∫(dμ̄_kf_k,f_k) ≤ C₀‖f‖², so C(μ̄) ≤ C₀. And C(μ) ≥ C(μ_k) ≥ c₀log²d_k → ∞. C(μ^∨) = C(μ̄) by (a).
**S6 (c) and (d) are VALID.**

## 6. S7

### 6.1 c·Int ≤ A ≤ C
J_μ^* is the adjoint of J_μ: ⟨J_μf,g⟩_{L²(μ)} = ∫⟨f(z),μ(dz)g(z)⟩ = ⟨f,∫k_z μ(dz)g(z)⟩_{H²}. So ‖J_μ^*‖² = ‖J_μ‖² = C(μ), and
‖J_μ^*(1_{Q_I}x)‖² ≤ C(μ)‖1_{Q_I}x‖²_{L²(μ)} = C(μ)(μ(Q_I)x,x), that is, A(μ) ≤ C(μ).
**c·Int ≤ A.** Let |x| = 1, h = k_{z_I}x. Then ⟨h,J_μ^*(1_{Q_I}x)⟩ = ⟨J_μh,1_{Q_I}x⟩_{L²(μ)} = ∫_{Q_I}k_{z_I}(z)(dμ(z)x,x), and (dμ x,x) ≥ 0. For z ∈ Q_I, Re(1−z̄_Iz) ≥ |I| and |1−z̄_Iz| ≤ 6|I| (Section 1); so Re k_{z_I}(z) = Re(1−z̄_Iz)/|1−z̄_Iz|² ≥ 1/(36|I|). Hence (μ(Q_I)x,x)/(36|I|) ≤ ‖h‖‖J_μ^*(1_{Q_I}x)‖ ≤ |I|^{−1/2}(A(μ)(μ(Q_I)x,x))^{1/2}, that is, (μ(Q_I)x,x) ≤ 36²|I|A(μ). So Int(μ) ≤ 1296·A(μ).

### 6.2 C(μ) ≤ C log(d+1)·A(μ) (level 2)
Notation: L(z) = log(1/|z|), dA = dxdy/π, ∂ = ∂_z, ∂̄ = ∂_{z̄}, G(z,w) = log|(1−w̄z)/(z−w)|. Tools: Green's formula φ(0) = ∫_𝕋φdm − 2∫∂∂̄φ·L dA for φ ∈ W^{2,p}(𝔻), p > 2; ⟨g,h⟩_{H²} − ⟨g(0),h(0)⟩ = 2∫⟨∂g,∂h⟩L dA; ∂∂̄G(·,w)dA = −½δ_w. Let A(μ) < ∞, N ≥ 3 and ν = μ|_{|z|<1−2^{−N}}. We show C(ν) ≤ C log(d+1)A(μ); then N → ∞ gives the claim by monotone convergence.

**Step 0 (smoothing).** For a finite M_d-valued measure ν' with compact support in 𝔻 write ν' = Ndτ, τ = tr ν', and let D(z) = {|w−z| < (1−|z|)/4}, ν̃' = m̃'dA, m̃'(w) = ∫1_{D(z)}(w)|D(z)|^{−1}N(z)dτ(z). For f ∈ H²(ℂ^d), |N(z)^{1/2}f|² is subharmonic, so
∫(dν' f,f) ≤ ∫(dν̃' f,f). (6.1)
For h ∈ H² the mean value property gives ∫⟨dν̃'x,h⟩ = ∫⟨dν'x,h⟩, that is, J_{ν̃'}^*x = J_{ν'}^*x. Moreover ν̃'(𝔻) = ν'(𝔻), and ‖m̃'(w)‖ ≤ C Int(ν')/(1−|w|) for |w| ≥ ½, ‖m̃'(w)‖ ≤ C‖ν'(𝔻)‖ for |w| ≤ ½ (6.2), because the z with w ∈ D(z) lie in one box of size C(1−|w|) and |D(z)| ≥ c(1−|w|)².

**Step 1 (potential).** Let M' = 2∫G(·,w)m̃'(w)L(w)^{−1}dA(w). Then M' ≥ 0, M' ∈ W^{2,p}, M' = 0 on 𝕋, and −∂∂̄M' = m̃'/L, that is, dν̃' = −(∂∂̄M')L dA. We have ‖M'‖_∞ ≤ C Int(ν') (6.3): for |w−z| ≥ (1−|z|)/8, G(z,w) ≤ C(1−|z|²)(1−|w|²)|1−w̄z|^{−2} and (1−|w|²)/L(w) ≤ 2, so this part is at most C‖∫(1−|z|²)|1−w̄z|^{−2}dν̃'(w)‖ ≤ C Int(ν') (sum over the boxes of size 2^k(1−|z|)); for |w−z| < (1−|z|)/8 we use (6.2) and ∫G(z,w)dA(w) ≤ C(1−|z|)². Also ‖∂M'‖ is bounded, since |∂_zG(z,w)| = (1−|w|²)/(2|1−w̄z||z−w|).

**Step 2 (quadratic form).** Let M be the potential of ν and f a polynomial. For φ = (Mf,f), ∂∂̄φ = f^*(∂∂̄M)f+(∂f)^*M∂f+2Re f^*(∂̄M)∂f, and (∂̄M)^* = ∂M. Green's formula gives
∫(dν̃ f,f) = ∫(∂f)^*M∂f L dA + 2Re∫⟨∂f,(∂M)f⟩L dA + ½φ(0) ≤ C Int(ν)‖f‖² + √2‖f‖(∫(dκ f,f))^{1/2}, κ := (∂M)^*(∂M)L dA, (6.4)
because ∫|∂f|²L dA ≤ ½‖f‖² and φ(0) ≤ C Int(ν)|f(0)|².

**Step 3: Int(κ) ≤ C·A(μ)·Int(μ).**
*(a) Analytic part.* Let P be the orthogonal projection of L²(L dA;ℂ^d) onto its analytic functions. *For compactly supported ν' with potential M' and x ∈ ℂ^d, P((∂M')x) = 2∂J_{ν'}^*x; so ‖P((∂M')x)‖² ≤ 2‖J_{ν'}^*x‖².* Let h be a polynomial with h(0) = 0 and φ = h^*M'x. Then φ = 0 on 𝕋 and at 0, and ∂∂̄φ = h^*(∂∂̄M')x+(∂h)^*(∂M')x. So
∫⟨(∂M')x,∂h⟩L dA = −∫h^*(∂∂̄M')xL dA = ∫⟨dν̃'x,h⟩ = ⟨J_{ν'}^*x,h⟩ = 2∫⟨∂J_{ν'}^*x,∂h⟩L dA.
The functions ∂h are all polynomials, which are dense in the analytic functions of L²(L dA). The last inequality is ∫|∂g|²L dA ≤ ½‖g‖².
*(b) The rest.* *‖(∂M')x−P((∂M')x)‖² ≤ C Int(ν')(ν'(𝔻)x,x).* The function u₀ = (I−P)((∂M')x) is the solution of ∂̄u = g := −m̃'x/L of least norm in L²(L dA). On Ω = 𝔻∖{0} let φ = −log L; then e^{−φ} = L and φ_{zz̄} = ¼Δφ = 1/(4|z|²L²) > 0. By Lemma H below there is u with ∂̄u = g on Ω and ∫|u|²L dA ≤ ∫|g|²L/φ_{zz̄}dA = 4∫|g|²|z|²L³dA = 4∫|m̃'x|²|z|²L dA. Since u ∈ L²_loc(𝔻), the equation holds on 𝔻 (a point is removable). By (6.2) and |m̃'x|² ≤ ‖m̃'‖(m̃'x,x), the last integral is at most C Int(ν')∫(m̃'x,x)dA = C Int(ν')(ν'(𝔻)x,x).
*Lemma H (Hörmander's estimate in one variable).* Let Ω ⊂ ℂ be open, φ ∈ C²(Ω) with c = φ_{zz̄} > 0, and g ∈ L²_loc(Ω) with B = ∫|g|²e^{−φ}/c dλ < ∞. Then there is u with ∂̄u = g in 𝒟'(Ω) and ∫|u|²e^{−φ}dλ ≤ B. *Proof.* For α ∈ C_c^∞(Ω) let Dα = ∂̄α and D^*α = −∂α+(∂φ)α, the formal adjoint in L²(e^{−φ}dλ). Then DD^*α−D^*Dα = φ_{zz̄}α, so ‖D^*α‖² = ‖Dα‖²+∫c|α|²e^{−φ} ≥ ∫c|α|²e^{−φ}, and |∫gᾱe^{−φ}| ≤ B^{1/2}‖D^*α‖. The functional D^*α ↦ ∫gᾱe^{−φ} extends with norm ≤ B^{1/2}; by Riesz there is u with ‖u‖² ≤ B and ∫u·conj(D^*α)e^{−φ} = ∫gᾱe^{−φ} for all α, which is ∂̄u = g in 𝒟'(Ω). ∎
*(c) Truncated boxes.* *Let E be an arc that is a union of dyadic arcs D_i of length δ = 2^{−N}, or E = 𝕋. Then ‖J_μ^*(1_{Q_E∩{|z|<1−δ}}x)‖² ≤ C·A(μ)(μ(Q_E)x,x) (for E = 𝕋 replace Q_E by 𝔻).* Since Q_E∩{|z| ≥ 1−δ} = ∪Q_{D_i}, it is enough to show ‖Σφ_i‖² ≤ C·A(μ)Σa_i, φ_i = J_μ^*(1_{Q_{D_i}}x), a_i = (μ(Q_{D_i})x,x). We have ‖φ_i‖² ≤ A(μ)a_i. Let ζ_i be the centre of D_i, b_i = μ(Q_{D_i})x; |b_i|² ≤ ‖μ(Q_{D_i})‖a_i ≤ Int(μ)δa_i. Let i−i' denote the cyclic difference. For |i−i'| ≤ 8 use |⟨φ_i,φ_{i'}⟩| ≤ ½A(μ)(a_i+a_{i'}). For |i−i'| ≥ 9, ⟨φ_i,φ_{i'}⟩ = ∬_{Q_{D_i}×Q_{D_{i'}}}(1−z̄w)^{−1}⟨dμ(z)x,dμ(w)x⟩. Write z = ζ_i+α, w = ζ_{i'}+β, |α|,|β| ≤ 5δ (δ ≤ ⅛); then 1−z̄w = (1−ζ̄_iζ_{i'})−(ᾱζ_{i'}+ζ̄_iβ+ᾱβ), |1−ζ̄_iζ_{i'}| = 2|sin(π(i−i')δ)| ≥ 4|i−i'|δ, |ᾱζ_{i'}+ζ̄_iβ+ᾱβ| ≤ 17δ, and the geometric series in the second bracket is a sum of products p(z)q(w) with Σ sup|p|sup|q| ≤ Σ_{m≥1}|1−ζ̄_iζ_{i'}|^{−m−1}(17δ)^m ≤ C/(δ(i−i')²) for the terms m ≥ 1. For scalar p, |∫_Ep dμ x| ≤ sup|p|·(‖μ(E)‖(μ(E)x,x))^{1/2}. So
⟨φ_i,φ_{i'}⟩ = (1−ζ̄_iζ_{i'})^{−1}⟨b_i,b_{i'}⟩+E_{ii'}, |E_{ii'}| ≤ C(i−i')^{−2}Int(μ)(a_ia_{i'})^{1/2},
and Σ|E_{ii'}| ≤ C Int(μ)Σa_i. On ℤ/M, M = 2^N = 1/δ, the matrix [(1−ζ̄_iζ_{i'})^{−1}]_{i≠i'} is a convolution operator with the multipliers Σ_{n=1}^{M−1}ω^{nm}/(1−ω^n), ω = e^{2πi/M}, which equal (M−1)/2 for m = 0 and m−(M+1)/2 for 1 ≤ m < M, so its norm is at most M; the diagonals |i−i'| ≤ 8 have entries ≤ M/(4|i−i'|) and total norm ≤ CM. So the first part contributes at most CMΣ|b_i|² ≤ C Int(μ)Σa_i. Finally Int(μ) ≤ 1296A(μ).
*(d) Boxes.* Let I be a dyadic arc with 2^{−N} ≤ |I| ≤ ⅛, and I^* the union of I and its three dyadic neighbours of the same length on each side; |I^*| = 7|I|. Let ν_in = ν|_{Q_{I^*}}, ν_out = ν−ν_in, with potentials M_in+M_out = M.
By (a), (b) and (c) with E = I^*, ∫_𝔻|(∂M_in)x|²L dA ≤ 2‖J_μ^*(1_{Q_{I^*}∩{|z|<1−2^{−N}}}x)‖²+C Int(μ)(μ(Q_{I^*})x,x) ≤ C·A(μ)Int(μ)|I||x|².
For z ∈ Q_I and w' ∉ Q_{I^*} we have |w'−z| ≥ 6|I| (w' has another argument, or |w'| < 1−7|I|), so |w−z| ≥ 4|I| for w ∈ D(w'), and |∂_zG(z,w)|/L(w) ≤ |z−w|^{−2}. Hence ‖∂M_out(z)‖ ≤ C‖∫|z−w|^{−2}dν̃_out(w)‖ ≤ CΣ_{k≥1}(2^k|I|)^{−2}·Int(μ)2^k|I| ≤ C Int(μ)/|I|, and ∫_{Q_I}‖∂M_out‖²L dA ≤ C Int(μ)²|I|, because ∫_{Q_I}L dA ≤ |I|³ (L(z) ≤ (1−|z|)/|z|). So ‖κ(Q_I)‖ ≤ C·A(μ)Int(μ)|I|.
If |I| ≤ 2^{−N−1}, then every point of supp ν̃ (where 1−|w| ≥ ¾2^{−N}) has distance ≥ ¼2^{−N} from Q_I; the same estimate gives ‖∂M‖ ≤ C2^NInt(μ) on Q_I and ‖κ(Q_I)‖ ≤ C Int(μ)²|I|. For |I| > ⅛ use (a), (b), (c) for ν and E = 𝕋: ‖κ(𝔻)‖ ≤ C·A(μ)Int(μ). A general arc is covered by two dyadic arcs of length ≤ 2|I|. So Int(κ) ≤ C·A(μ)Int(μ).

**Step 4.** The theorem that may be used gives C(κ) ≤ C log²(d+1)Int(κ) ≤ C log²(d+1)A(μ)Int(μ). By (6.4), (6.1) and Int(μ) ≤ 1296A(μ), for every polynomial f
∫(dν f,f) ≤ ∫(dν̃ f,f) ≤ C(Int(μ)+log(d+1)(A(μ)Int(μ))^{1/2})‖f‖² ≤ C log(d+1)A(μ)‖f‖².
So C(ν) ≤ C log(d+1)A(μ) for all N. **S7 is VALID.**

**S8 gives the sharpness.** Let Z = Z(d,ε) be the set of S8 and n = |Z|. When I runs through all arcs, Q_I∩Z changes only when an end point of I passes the argument of a point of Z or |I| passes 1−|z|, z ∈ Z. So there are at most C(n+1)³ sets Q_I∩Z. For g = 1_{Q_I∩Z}x, |x| = 1, choose y from a net of the unit sphere of ℂ^d and c ∈ ℂ with |x−cy| ≤ |cy|/d; the net has (Cd)^{2d} elements. So the family {1_{Q_I∩Z}x} satisfies the hypothesis on 𝒢 if C(n+1)³(Cd)^{2d} ≤ exp(exp(d^{1−ε})), for example if n ≤ exp(exp(d^{1−ε})/4) and d ≥ d₀(ε). The measure of S8 (with T = ∅) then has A(μ) ≤ 1 and C(μ) ≥ c_εlog d. (S8 does not state a bound for |Z|; this is needed here.)


## 7. S8 (NOT RECONSTRUCTED)
What is proved: the deduction "S8 implies that the factor log(d+1) in S7 is sharp" (end of Section 6). It needs in addition a bound such as |Z| ≤ exp(exp(d^{1−ε})/4). S8 does not state one, although some bound is needed: every g ∈ 𝒢 has the same zero set as its g_i, so s is at least the number of distinct nonempty sets Q_I∩Z.
What is not proved: the measure of S8 itself. The construction of the hint (the vectors of Section 4 with one row R_{J,p}y = 2^{−p}Σ_{2^p≤l−j<2^{p+1}}ζ̄_J^{n_j}⟨y,u_{K_j(J)}⟩ for each dyadic scale p, plus a small multiple of the identity) gives, in outline as in 4.3, |R_{J,p}F*(z_J)| ≥ cn^{−1/2} for each of the ⌊log₂(l−1)⌋ scales and hence C(μ) ≥ c log n. I did not write the bound ∫(dμ f,f) ≤ 1 on T and the adjoint test ‖J_μ^*g‖² ≤ ∫(dμ g,g) on 𝒢 (stopping arcs for the averages of |g|², comparison with the Hilbert matrix). **S8 is NOT RECONSTRUCTED.**

## 8. The bidisc: S9 and S10

### 8.1 A tree of conditions (level 2)
Identify 𝕋 with [0,1) by x ↦ e^{2πix}, so that m becomes Lebesgue measure; for an arc I with centre ζ_I let z_I = (1−|I|)ζ_I. Let 𝒯 be the complete binary tree of depth n; its non-root vertices are ordered by *left-first* preorder, v ↦ a(v) ∈ {1,…,M}, and by *right-first* preorder, v ↦ b(v) ∈ {1,…,M}, M = 2^{n+1}−2. If v is an ancestor of w, then a(v) < a(w) and b(v) < b(w). If v and w are incomparable and v lies to the left of w, then a(v) < a(w) and b(v) > b(w).

Let x = 0.x_1x_2… and y = 0.y_1y_2… be binary expansions. The vertex v is *open* at (x,y) if x_{a(v)}⊕y_{b(v)} = 0. For a leaf ℓ (depth n) let R_ℓ be the set of (x,y) for which all vertices of the path from depth 1 to ℓ are open. The path uses only the digits x_i, i ≤ a(ℓ), and y_i, i ≤ b(ℓ), so R_ℓ is a union of dyadic rectangles I×J with |I| = 2^{−a(ℓ)}, |J| = 2^{−b(ℓ)}, the *cells* of ℓ. Let
ν₀ = Σ_ℓΣ_{cells I×J of ℓ}|I||J|δ_{(z_I,z_J)}.
Since the maps v ↦ a(v), b(v) are injective, the variables x_{a(v)}⊕y_{b(v)} are independent fair bits for uniform (x,y). So |R_ℓ| = 2^{−n}, ν₀(𝔻²) = 1, and U := ∪_ℓR_ℓ has the measure q_n of survival to depth n in the critical binary branching process: q_0 = 1, q_{k+1} = 1−(1−q_k/2)² = q_k−q_k²/4, so 1/q_{k+1} ≥ 1/q_k+¼ and |U| = q_n ≤ 4/(n+4).

**Lemma 8.1 (rectangles).** ν₀(Q_{I₀}×Q_{J₀}) ≤ 16|I₀||J₀| for all arcs I₀, J₀.
*Proof.* First let I₀, J₀ be dyadic, |I₀| = 2^{−A}, |J₀| = 2^{−B}, 0 ≤ A,B ≤ M (for larger A or B no atom lies in the box). A cell I×J of ℓ gives an atom in Q_{I₀}×Q_{J₀} if and only if I ⊂ I₀, J ⊂ J₀, that is, a(ℓ) ≥ A, b(ℓ) ≥ B and I×J ⊂ I₀×J₀; call such leaves *contributing*. So ν₀(Q_{I₀}×Q_{J₀}) = |I₀||J₀|Σ_{ℓ contributing}P(R_ℓ | I₀×J₀), where P(·|I₀×J₀) means that the first A digits of x and the first B digits of y are fixed. A vertex v is *determined* if a(v) ≤ A and b(v) ≤ B. The other bits are still fair and independent. Let u, u' be the vertices with a(u) = A, b(u') = B (if A = 0 or B = 0, no vertex is determined; put w* = root). We claim that there is a vertex w* such that the determined vertices are exactly w* and its ancestors, and all contributing leaves are descendants of w* (or w* itself); or there are no contributing leaves. Then a contributing ℓ survives, given the fixed digits, with probability at most 2^{−(n−depth w*)}, there are at most 2^{n−depth w*} of them, and the sum is at most 1.
A vertex v is determined iff v ⪯_L u and v ⪯_R u', and ℓ contributes iff ℓ ⪰_L u and ℓ ⪰_R u', where ⪯_L, ⪯_R are the two preorders. From the two rules above: if u = u', the determined vertices are u and its ancestors, and a contributing leaf is a descendant of u: w* = u. If u is an ancestor of u', a vertex to the left of u is to the left of u', and so not determined; the determined vertices are u and its ancestors, and a leaf ℓ ⪰_L u that is not a descendant of u lies to the right of u and hence of u', so it does not contribute: w* = u. The case that u' is an ancestor of u is symmetric. If u and u' are incomparable and u lies to the left of u', let w be their last common ancestor: a determined vertex is an ancestor of u or to the left of u, and an ancestor of u' or to the right of u', so it is w or an ancestor of w; and a contributing leaf is a descendant of w: w* = w. If u lies to the right of u', a contributing leaf would have to be u or a descendant of u or to the right of u, and u' or a descendant of u' or to the left of u': there is none. This proves the claim, and the bound 1 for dyadic rectangles. (`code_blind_A/check_s10_tree.py` computes the maximum exactly for n ≤ 5: it is 1.)
An arbitrary arc is contained in the union of two dyadic arcs of length ≤ 2|I₀| (or is 𝕋), so in general the bound is 16. ∎

**Lemma 8.2 (embedding).** Let ρ(z,w) = (z,w̄) and ν_s = ν₀+ρ_*ν₀. Then ν_s(Q_{I₀}×Q_{J₀}) ≤ 32|I₀||J₀| for all arcs, and C₂(ν_s) ≥ c₂n.
*Proof.* The first statement follows from Lemma 8.1, because ρ maps Q_{I₀}×Q_{J₀} to Q_{I₀}×Q_{J̄₀}. Let f = 1_U. If I×J ⊂ U, then P[f](z_I,z_J) ≥ P_{z_I}(I)P_{z_J}(J) ≥ c₁², because |1−(1−h)e^{iθ}|² ≤ h²+θ² ≤ 11h² for |θ| ≤ πh gives P_{z_I}(I) ≥ 1/11 for |I| ≤ ½ (and P_0(𝕋) = 1). So ∫|P[f]|²dν₀ ≥ c₁⁴. On the other hand, split the Fourier series of f into the four parts with m ≥ 0, k ≥ 0; m ≥ 0, k < 0; m < 0, k ≥ 0; m < 0, k < 0. Their Poisson integrals are g₁(z,w), g₂(z,w̄), conj g₃(z,w̄) and conj g₄(z,w) with g_i ∈ H²(𝔻²), Σ‖g_i‖² = ‖f‖². So ∫|P[f]|²dν₀ ≤ 4C₂(ν_s)‖f‖² = 4C₂(ν_s)|U|, and C₂(ν_s) ≥ c₁⁴/(4|U|) ≥ c₁⁴n/16. ∎

### 8.2 S10
For D ≤ 16 let ν = δ_{(0,0)}: ‖J_ν^*1_{Q_I×Q_J}‖² is 1 if |I| = |J| = 1 and 0 otherwise, that is, ≤ ν(Q_I×Q_J), and C₂(ν) = 1. Let D > 16 and n = ⌊log₂D⌋−2 ≥ 2. All cells of 8.1 have side lengths ≥ 2^{−M} ≥ 2^{−2^{n+1}} ≥ e^{−D}, so ν_s lives on {|z|,|w| ≤ 1−e^{−D}}. Let K = C₂(ν_s); K < ∞ because ν_s is a finite sum of point masses in 𝔻², and K ≥ c₂n. Let λ be the normalized Lebesgue measure on the torus |z| = |w| = 1−e^{−D}, and
ν = n^{1/2}K^{−1}ν_s+λ.
Then C₂(ν) ≥ n^{1/2}K^{−1}C₂(ν_s) = n^{1/2} ≥ c(log D)^{1/2}. For a finite measure ν' we have ‖J_{ν'}^*1_R‖² ≤ C₂(ν')ν'(R), and C₂(λ) ≤ 1. Let R = Q_I×Q_J. If |I| < e^{−D} or |J| < e^{−D}, R does not meet the support of ν, and both sides are 0. Otherwise λ(R) = |I||J|, and by Lemma 8.2
‖J_ν^*1_R‖² ≤ 2nK^{−2}·K·ν_s(R)+2λ(R) ≤ 64(n/K)|I||J|+2λ(R) ≤ Cλ(R) ≤ Cν(R).
**S10 is VALID.** (The construction is deterministic; only the first moment of the number of surviving leaves in a rectangle is needed.)

### 8.3 S9 (NOT RECONSTRUCTED; proved: (a) for uniformly bounded T, (b) for sets that are not too small)
**(b) follows from (a).** Let 𝒰 be as in (b) and T = {1_U|U|^{−1/2} : U ∈ 𝒰} (the empty set may be dropped). T has at most exp(exp(D^{1−ε})) elements, so it is covered by that many balls of any radius. If z = (1−h)ζ ∈ Q_{I'} (ζ ∈ I', h ≤ |I'| < 1), then I' contains an arc of angle π|I'| ≥ πh that starts at ζ, and on it P_z(e^{iθ}) ≥ h/(h²+θ²) (θ the angle from ζ), because 1−|z|² ≥ h and |e^{iθ}−z|² = h²+2(1−h)(1−cos θ) ≤ h²+θ²; so P_z(I') ≥ (2π)^{−1}arctan π > 1/5 (and P_z(𝕋) = 1). Hence P[1_U] ≥ P_z(I')P_w(J') > 1/25 on Q_{I'}×Q_{J'} for I'×J' ⊂ U, the measure ν of (a) satisfies ν(S(U))/(625|U|) ≤ ∫|P[1_U|U|^{−1/2}]|²dν ≤ 1, and ν/625 has the properties of (b), with C₂ ≥ c_ε log D/625.

**Random conditions.** Let D > 16, n = ⌊log₂D⌋−2 and the tree, a, b as in 8.1. For every non-root vertex v and all words s ∈ {0,1}^{a(v)−1}, t ∈ {0,1}^{b(v)−1} let ξ(v;s;t) be independent fair bits, and call v *open* at (x,y) if β_v := x_{a(v)}⊕y_{b(v)}⊕ξ(v;x_1…x_{a(v)−1};y_1…y_{b(v)−1}) = 0. Define R_ℓ, cells and ν₀ as in 8.1 (now ν₀ is random). *For every realization and all A, B ≥ 0: given the first A digits of x and the first B digits of y, the bits β_v of the vertices with a(v) > A or b(v) > B are independent and fair.* Indeed, given in addition all digits of y, the β_v with a(v) > A, taken in decreasing order of a(v), each contain a free digit x_{a(v)} that the others do not contain; the β_v with a(v) ≤ A and b(v) > B are functions of x_1…x_A and y, and given x_1…x_A, y_1…y_B they are independent and fair by the same argument in decreasing order of b(v). Hence, for every realization, |R_ℓ| = 2^{−n}, ν₀(𝔻²) = 1, |U| = q_n, and the proofs of Lemmas 8.1 and 8.2 apply word for word: C₂(ν₀+ρ_*ν₀) ≥ c₂n.

**Lemma 8.3 (one bounded function).** There is an absolute constant C₀ such that for every f ∈ L^∞(𝕋²) with ‖f‖₂ ≤ 1 and ‖f‖_∞ ≤ B,
P(∫|P[f]|²dν₀ > 2C₀) ≤ exp(−C₀2^{2^n}/(4nB²)).
*Proof.* For a cell Q = I×J let w(Q) = |Q||P[f](z_Q)|², and X = ∫|P[f]|²dν₀ = Σ_ℓΣ_{Q cell of ℓ}w(Q)Π_{v∈path(ℓ)}1[v open on Q]; here "v open on Q" makes sense because Q fixes x_i, i ≤ a(ℓ), and y_i, i ≤ b(ℓ). Let 𝓕_k be generated by the bits ξ(v;·;·) with depth(v) ≤ k, and X_k = E[X|𝓕_k], so X_n = X. For a vertex u of depth k and a cell P of u (a dyadic rectangle of size 2^{−a(u)}×2^{−b(u)}) let 𝓛(u,P) = Σ_{ℓ⪰u}Σ_{Q cell of ℓ, Q⊂P}w(Q), the sum over the leaves below u (or u itself). Since distinct vertices use distinct bits,
X_k = Σ_{depth u = k}Σ_{P cell of u, P⊂R_u}2^{−(n−k)}𝓛(u,P),
with R_u the set where all vertices from depth 1 to u are open (R_root = 𝕋²).
*Mean.* X_0 = 2^{−n}Σ_ℓΣ_Q w(Q) ≤ C₀: for a fixed size 2^{−a}×2^{−b}, |P_{z_I}g| ≤ C inf_I Mg for g ∈ L²(𝕋) (M the maximal function) gives Σ_{|I|=2^{−a}}|I||P_{z_I}g|² ≤ C‖g‖², and applying this in x for fixed z_J and then in y gives Σ_{Q}w(Q) ≤ C₀‖f‖².
*Increments.* For u of depth k ≥ 1 with parent p, a *block* of u is a dyadic rectangle P̂ of size 2^{−a(u)+1}×2^{−b(u)+1}; it contains four cells P_{ij} of u (x_{a(u)} = i, y_{b(u)} = j), u is open on P_{00}, P_{11} if ξ(u;P̂) = 0 and on P_{01}, P_{10} otherwise, and P̂ ⊂ R_p or P̂∩R_p = ∅ (a(p) < a(u), b(p) < b(u)). Since 𝓛(p,P') is the sum of 𝓛(u,P) over the two children u and their cells P ⊂ P',
X_{k−1} = Σ_{depth u = k}Σ_{P̂⊂R_p}2^{−(n−k)}·½Σ_{i,j}𝓛(u,P_{ij}), so d_k := X_k−X_{k−1} = Σ_{depth u = k}Σ_{P̂⊂R_p}σ(u,P̂)c(u,P̂),
σ(u,P̂) = (−1)^{ξ(u;P̂)}, c(u,P̂) = 2^{−(n−k)−1}(𝓛(u,P_{00})+𝓛(u,P_{11})−𝓛(u,P_{01})−𝓛(u,P_{10})).
Given 𝓕_{k−1} the signs are independent Rademacher variables and the coefficients are fixed, so E[e^{λd_k}|𝓕_{k−1}] ≤ e^{λ²V_k/2}, V_k = Σc(u,P̂)²1[P̂⊂R_p]. Let Λ(u,P̂) = 2^{−(n−k)}Σ_{ij}𝓛(u,P_{ij}). Then |c| ≤ ½Λ, Σ_{u,P̂⊂R_p}Λ(u,P̂) = 2X_{k−1}, and Λ(u,P̂) ≤ |P̂|B² because the cells of one leaf in P̂ are disjoint and w(Q) ≤ |Q|B². For a vertex of depth k, a(u)+b(u) = M+k+2−2^{n−k+1} ≥ 2^n+1 (ancestors precede u in both orders, every other vertex not below u precedes it in exactly one), so |P̂| = 2^{2−a(u)−b(u)} ≤ 2^{1−2^n} and V_k ≤ max|c|·Σ|c| ≤ ½max Λ·X_{k−1} ≤ 2^{−2^n}B²X_{k−1}.
*Stopping.* Let G_k = 1[X_j ≤ 2C₀ for all j < k] and Z = Σ_{k≤n}G_kd_k. Then G_kV_k ≤ λ₀ := 2C₀2^{−2^n}B², and E e^{λZ} ≤ e^{λ²nλ₀/2}. If X > 2C₀, let k* be the first k with X_k > 2C₀; then k* ≥ 1, G_k = 1 for k ≤ k* and 0 afterwards, so Z = X_{k*}−X_0 > C₀. Hence P(X > 2C₀) ≤ e^{−λC₀+λ²nλ₀/2} = exp(−C₀²/(2nλ₀)) for λ = C₀/(nλ₀), which is the claim. ∎

**Consequence.** *S9(a) holds for every T as in (a) with in addition ‖f‖_∞ ≤ 2^{D/32} for all f ∈ T, and S9(b) holds for every 𝒰 as in (b) with |U| ≥ 2^{−D/16} for all U ∈ 𝒰.* For D ≤ D₀(ε) take ν = δ_{(0,0)}; then ∫|P[f]|²dν = |∫f|² ≤ 1 and C₂(ν) = 1. Otherwise choose f_1,…,f_N ∈ T, N ≤ exp(exp(D^{1−ε})), one in each ball of the cover that meets T; every f ∈ T has sup|P[f]−P[f_i]| ≤ 2 on {|z|,|w| ≤ 1−e^{−D}} ⊃ supp ν₀ for some i. Apply Lemma 8.3 to the 2N functions f_i and f_i(x,−y) (the second ones for ρ_*ν₀): since 2^{2^n} ≥ 2^{D/8} and B² ≤ 2^{D/16}, the probability that one of them fails is at most 2N·exp(−C₀2^{D/16}/(4log₂D)) < 1 for D ≥ D₀(ε). For a good realization, (∫|P[f]|²d(ν₀+ρ_*ν₀))^{1/2} ≤ 2(2C₀)^{1/2}+4 for f ∈ T, and ν = (ν₀+ρ_*ν₀)/(2(2C₀)^{1/2}+4)² has ∫|P[f]|²dν ≤ 1 on T and C₂(ν) ≥ c n ≥ c log D. The statement for (b) follows with T = {1_U|U|^{−1/2}} as above.
**Missing.** Unbounded f, that is, sets U of measure < 2^{−D/16}. Then a block can carry a fixed part of ‖f‖², and the increments of the martingale are not small. The hint proposes to set the conditions of such heavy blocks to "true". I could not complete this. With the simple rule "a block is heavy if it carries at least η of ‖f‖²" the replacement can raise the mean too much: let n be even, S a dyadic square with |S| = 4^t times the area of a leaf cell (all leaf cells have area 2^{−(M+n)}), 4^{−t} ≥ η, and f = |S|^{−1/2}1_S. The leaves whose cells lie in S are those with a(ℓ) in an interval of length 2t (there are at least 2t/n−1 of them), every block on their paths that meets their cells carries at least 4^{−t} of ‖f‖², so all their conditions on S become "true", and the forced mean is at least c times their number. For this f, however, the dyadic model Σ_ℓΣ_{Q⊂R_ℓ}|Q||avg_Qf|² is at most 3 for every realization (by the conditional independence above, as in Lemma 8.1). So the heavy blocks need a finer treatment; I did not find it. **S9 is NOT RECONSTRUCTED.**

## 9. Code
`code_blind_A/check_s10_tree.py` computes, for the trees of depth n ≤ 5, the largest mass of ν₀ in a box over a dyadic rectangle exactly (it is |I||J|), and |U| = q_n. The proofs do not use the computation.

## 10. Literature
The growth of the constant with the dimension (used here only as the theorem that may be used without proof) is published: F. Nazarov, S. Treil, A. Volberg, Counterexample to the infinite-dimensional Carleson embedding theorem, C. R. Acad. Sci. Paris Sér. I Math. 325 (1997); N. H. Katz, Matrix valued paraproducts, J. Fourier Anal. Appl. 3 (1997); M. Goldberg, Asymptotic properties of the vector Carleson embedding theorem, Proc. Amer. Math. Soc. (2001; doi 10.1090/S0002-9939-01-06109-3); F. Nazarov, G. Pisier, S. Treil, A. Volberg, Sharp estimates in vector Carleson imbedding theorem and for vector paraproducts, J. Reine Angew. Math. 542 (2002). For the bidisc: L. Carleson, A counterexample for measures bounded on H^p for the bi-disc, Mittag-Leffler Report 7 (1974); S.-Y. A. Chang, Carleson measure on the bi-disc, Ann. of Math. (2) 109 (1979), 613–620. In two short searches (after the proofs were written) I found no paper that contains one of the statements S1–S10; this is not an exhaustive search. The volume and page numbers above are from memory, except for the doi and for Chang's paper.

**Disclosure.** At 07:06 PT, one of these searches (on Carleson measures on the bidisc) returned in its automatic summary one sentence without a link in the list, described as "a 2026 result": measures built from Carleson's rectangles can be Carleson for H² while the open set condition fails with a constant of order 1/n. It may come from a public copy of this repository. I did not open its source, stopped the search on the bidisc, and changed nothing in this report because of it (Sections 8.1–8.3 were complete before this search).
